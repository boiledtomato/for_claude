# Microsoft Learn — Microsoft Entra / ID ガバナンス (PIM・アクセスレビュー等) (part 4)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 56

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-powershell-migration"} -->
## Azure リソースの PIM PowerShell 移行ガイダンス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-powershell-migration
- Summary: 次のドキュメントでは、Privileged Identity Management (PIM) PowerShell の移行に関するガイダンスを提供します。

### 概要

次の表では、新しい Azure PowerShell モジュールで新しい PowerShell コマンドレットを使用する方法に関するガイダンスを示します。

### Azure PowerShell モジュールの新しいコマンドレット

| 古い AzureADPreview cmd | 新しい Az cmd と同等 | 説明 |
| --- | --- | --- |
| Get-AzureADMSPrivilegedResource | [Get-AzResource](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/get-azresource) | リソースを取得する |
| Get-AzureADMSPrivilegedRoleDefinition | [Get-AzRoleDefinition](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/get-azroledefinition) | ロール定義を取得する |
| Get-AzureADMSPrivilegedRoleSetting | [Get-AzRoleManagementPolicy](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/get-azrolemanagementpolicy) | リソース スコープの指定されたロール管理ポリシーを取得する |
| Set-AzureADMSPrivilegedRoleSetting | [Update-AzRoleManagementPolicy](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/update-azrolemanagementpolicy) | ロール管理ポリシーに対して定義されたルールを更新する |
| Open-AzureADMSPrivilegedRoleAssignmentRequest | [New-AzRoleAssignmentScheduleRequest](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azroleassignmentschedulerequest) | 割り当て要求に使用されますロールの割り当てスケジュール要求を作成する |
| Open-AzureADMSPrivilegedRoleAssignmentRequest | [New-AzRoleEligibilityScheduleRequest](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azroleeligibilityschedulerequest) | 適格性要求に使用されますロール資格スケジュールのリクエストを作成する |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles"} -->
## PIM で Azure リソース ロールをアクティブ化する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles
- Summary: Microsoft Entra Privileged Identity Management (PIM) を使用して対象のAzure リソース ロールをアクティブ化し、Azureリソースを管理する方法について説明します。

Microsoft Entra Privileged Identity Management (PIM) を使用して、Azure リソースの有資格ロール メンバーが将来の日付と時刻のアクティブ化をスケジュールできるようにします。 また、管理者が設定した最大値の範囲内で、特定のアクティブ化の期間を選択することもできます。

この記事の対象者は、Privileged Identity Management で自分の Azure リソース ロールをアクティブ化する必要のあるメンバーです。

Note

エージェントとエージェント ID は、プレビュー段階で、対象となるAzureリソース ロールの割り当てを受け取ってアクティブ化できます。 このプレビュー機能を利用するには、**Microsoft 365 E7** のライセンス プランが必要です。 機能は変更される可能性があり、ライセンス要件はまだ発表されていません。 [エージェント プレビューの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles#eligible-assignments-for-agents-preview)を参照してください。 アクティブ化については、[「エージェント ID API のアクティブ化 (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=api#activate-an-agent-identity-with-azure-resource-manager-api-preview)を参照してください。

Azure ロール割り当てをアクティブ化するために使用する方法を選択します。

Important

ロールがアクティブ化されると、そのロールのアクティブな割り当てが Microsoft Entra によって一時的に追加されます。 Microsoft Entra PIM は、アクティブな割り当てを数秒以内に作成します (ユーザーをロールに割り当てます)。 無効化 (手動またはアクティブ化時間の有効期限による) が発生した場合、Microsoft Entra PIM はアクティブな割り当てを同様に数秒以内に削除します。

アプリケーションは、ユーザーが持つロールに基づいてアクセスを提供する場合があります。 状況によっては、ロールがユーザーに割り当てられたり削除されたりしたことがアプリケーション アクセスにすぐに反映されない場合があります。 ユーザーがロールを持っていないという事実をアプリケーションが以前にキャッシュした場合、ユーザーがアプリケーションに再度アクセスしようとすると、アクセスが提供されない可能性があります。 同様に、ユーザーがロールを持っているという事実をアプリケーションが以前にキャッシュした場合、ロールが非アクティブ化されても、ユーザーは引き続きアクセスできます。 特定の状況は、アプリケーションのアーキテクチャによって異なります。 一部のアプリケーションでは、サインアウトして再度サインインすると、アクセスの追加または削除に役立つ場合があります。

::: zone pivot="entra-admin-center"

### Microsoft Entra 管理センターでロールをアクティブ化する

Azure リソース ロールをアクティブ化する必要がある場合は、Privileged Identity Management の **[自分のロール]** ナビゲーション オプションを使用してアクティブ化を要求できます。

Note

PIM は、Microsoft Entra ID および Azure リソース ロール向けに、Azure モバイル アプリ (iOS | Android) で利用可能になりました。 適格な割り当てを簡単にアクティブ化したり、有効期限が近づいている割り当ての更新を要求したり、保留中の要求の状態を確認したりできます。 [Azure モバイル アプリを使用してロールをアクティブ化する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=azure-mobile-app#activate-pim-roles-using-the-azure-mobile-app)

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**マイ ロール**を参照します。

    [Image: アクティブ化できるロールを示す [自分のロール] ページのスクリーンショット。]
3. **Azureリソース**を選択すると、対象となるAzure リソース ロールの一覧が表示されます。

    [Image: [自分のロール] - Azure リソース ロール ページのスクリーンショット。]
4. **Azure リソース ロール**の一覧で、アクティブ化するロールを見つけます。

    [Image: Azure リソース ロール - マイ eligible roles の一覧のスクリーンショット。]
5. **[アクティブ化] を**選択して [アクティブ化] ページを開きます。

    [Image: スコープ、開始時刻、期間、理由を含む、開いている [アクティブ化] ウィンドウのスクリーンショット。]
6. お使いのロールで多要素認証が必要な場合は、 **[続行する前に ID を確認してください]** をクリックします。 認証する必要があるのは、セッションごとに 1 回だけです。
7. **[ID を確認]** を選択し、指示に従って追加のセキュリティ確認を提供します。

    [Image: PIN コードなどのセキュリティ確認を行う画面のスクリーンショット。]
8. 必要なリソースへのアクセスのみを要求することをお勧めします。 スコープを縮小して指定する場合。

    1. **[範囲]** タブに移動します。
    2. [ **スコープの選択** ] をクリックしてスコープを選択します。

        [Image: [アクティブ化 - 課金閲覧者] ウィンドウの [スコープ] タブのスクリーンショット。[スコープの選択] ボタンと、[選択したリソース] の下に一覧表示されている管理グループが表示されています。これは、ユーザーがクリックしてアクティブ化要求のスコープを開始する場所を識別するのに役立ちます。]
    3. 指定されたドロップダウンを使用して、検索の範囲を特定のリソースに設定します。
    4. より狭いスコープのリソースは、アクティブ化前に **[選択したリソース]** に表示され、指定されたグリッドから選択する必要があります。 ドロップダウン選択では、縮小されたスコープは定義されません。

        [Image: グリッドで管理グループが選択された状態で、アクティブ化のスコープを設定するプロセスを示すスクリーンショット。この画像は、アクティブ化に進む前に正しいリソースが選択されていることを確認する方法を示しています。]

        Note

        利用資格が管理グループ レベルの場合、ドロップダウンには直接のすべての子リソース (管理グループとサブスクリプション) が表示されます。 表示されたグリッドから管理グループまたはサブスクリプションを選択するか、適切な管理グループまたはサブスクリプションを選択して検索をさらに絞り込むことができます。

        [Image: スコープを指定する [アクティブ化 - リソース フィルター] ウィンドウのスクリーンショット。]
9. 必要に応じて、カスタムのアクティブ化開始時刻を指定します。 メンバーは、選択した時刻より後にアクティブになります。
10. **[理由]** ボックスに、アクティブ化要求の理由を入力します。
11. 省略可能: 管理者が対象 [ロールのポリシーで \[最小限の特権ロールのアクティブ化を許可](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#allow-least-privilege-role-activation) ] を有効にしている場合は、[ **ロール** ] タブを選択します。[ **ロール** ] ドロップダウンで、タスクに十分なアクセス許可を持つ、使用可能な低い特権ロールを選択します。

    的確なロールのポリシーでは、ユーザーがより権限の低いロールを選択した場合を含め、承認、認証、正当性確認、アクティブ化の最大期間が規定されています。

    [Image: [Microsoft Entra 管理センターアクティブ化] ウィンドウの [ロール] タブのスクリーンショット。ロールを手動で選択するための [ロール] ドロップダウンが表示されています。]
12. 省略可能: Microsoft Security Copilotの推奨事項を要求するには、[**アクティブ化**] タブを選択し、[**理由**] ボックスでタスクの説明を確認します。 **Copilot はより低い特権のロールを推奨できます**を選択します。

    このオプションでは、**最小特権ロールのアクティブ化を許可**を有効にし、テナント内のMicrosoft Security Copilotにアクセスできるようにする必要があります。 既定のSecurity Copilot ワークスペースは、Microsoft Entra統合で利用可能であり、それにアクセスできる必要があります。 推奨事項では、セキュリティ コンピューティング ユニット (SCU) が使用されます。 **[最小特権ロールのアクティブ化を許可する]** が有効になっている場合は、Copilotを使わずに手動でロールを選択できます。

    [Image: [理由] ボックスが表示された [アクティブ化] タブのスクリーンショット。Copilotは、低い特権のロール ボタンを推奨できます。]

    推奨されるロールと、実行するタスクへの適合性を確認します。 これを使用するには、[ **推奨されるロールに切り替える**] を選択します。 Copilotは、適格なロールの割り当てを作成したり、ユーザーに代わってロールをアクティブ化したりすることはありません。 対象となるロールのポリシー要件は引き続き適用されます。

    [Image: [推奨されるロールに切り替える] ボタンと別の [アクティブ化] ボタンを使用したCopilotロールの推奨事項のスクリーンショット。]
13. **アクティブ化**を選択します。

    Note

    アクティブ化するために [ロールに承認が必要](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow) な場合は、要求が承認待ちであることを通知する通知がブラウザーの右上隅に表示されます。

::: zone-end

::: zone pivot="azure-portal"

### Azure ポータルでロールをアクティブ化する

Privileged Identity Managementロールのアクティブ化は、Azure ポータル内の課金およびAccess Control (AD) 拡張機能に統合されます。 サブスクリプション (課金) と Access Control (AD) へのショートカットを使用すると、これらのブレードから直接 PIM ロールをアクティブ化できます。

[サブスクリプション] ブレードで、水平方向のコマンド メニューの [対象となるサブスクリプションの表示] を選択して、対象、アクティブ、期限切れの割り当てを確認します。 そこから、同じウィンドウで適格な割り当てをアクティブ化できます。

[Image: [サブスクリプション] ページの対象となるサブスクリプションの表示のスクリーンショット。]

[Image: [Cost Management: Integration Service] ページの対象となるサブスクリプションの表示のスクリーンショット。]

リソースのアクセス制御 (IAM) で、[アクセスの表示] を選択して、現在アクティブなロールと対象となるロールの割り当てを表示し、直接アクティブ化できるようになりました。

[Image: [測定] ページの現在のロールの割り当てのスクリーンショット。]

PIM 機能を異なるAzure ポータル ブレードに統合することで、この新機能を使用すると、サブスクリプションとリソースをより簡単に表示または編集するための一時的なアクセスを取得できます。

::: zone-end

::: zone pivot="entra-admin-center"

### 要求の状態を表示する

保留中のアクティブ化要求の状態を表示することができます。

1. Microsoft Entra Privileged Identity Managementを開きます。
2. **[個人の要求]** を選択して、Microsoft Entra ロールおよび Azure リソース ロール要求の一覧を表示します。

    [Image: 保留中の要求が表示された Azure リソース ページの [自分の要求] のスクリーンショット。]
3. 右にスクロールして [ **要求の状態]** 列を表示します。

### 保留中の要求をキャンセルする

承認が必要なロールのアクティブ化を必要としない場合は、いつでも保留中の要求を取り消すことができます。

1. Microsoft Entra Privileged Identity Managementを開きます。
2. **[My requests](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/個人の要求)** を選択します。
3. キャンセルするロールについては、**キャンセル** リンクを選択します。

    [キャンセル] を選択すると、要求は取り消されます。 ロールをもう一度アクティブ化するには、アクティブ化の新しい要求を送信する必要があります。

    [Image: [キャンセル] アクションが強調表示されている [要求] リストのスクリーンショット。]

::: zone-end

::: zone pivot="my-access"

### マイ アクセス ポータルで Azure リソース ロールの割り当てをアクティブ化する (プレビュー)

[マイ アクセス ポータル](https://aka.ms/pim/roles)の **[マイ アクセス]** にある [**[ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)**] を使用して、対象となるAzureリソース ロールの割り当てをアクティブ化します。

My Access ポータルでの Azure リソース ロール割り当てのアクティブ化はプレビュー段階です。 アクティブ化では、既存の適格なロール割り当てを使用して、サインインしている ID に一時的なアクセス権を付与します。

1. 対象となるロールの割り当てがあるテナントの [マイ アクセス ポータル](https://myaccess.microsoft.com) にサインインします。
2. [**マイ アクセス**] で、[[**ロール**](https://aka.ms/pim/roles)] を選択し、[**Azure ロール**] を選択します。
3. ロールの割り当てを見つけて、[ **アクティブ化**] を選択します。

    [Image: 対象となるロールの割り当てとそのアクティブ化アクションを示す [マイ アクセス Azure ロール] のスクリーンショット。]
4. ロールの割り当て、開始時刻、期間を確認します。 完了する必要があるタスクの説明を **[理由]** に入力します。

    [Image: ロールの詳細、理由、カスタマイズ アクションを示す [ロールのアクティブ化] ダイアログのスクリーンショット。]
5. 省略可能: 管理者が、対象となるロールのポリシーで [\[最小限の特権のロールのアクティブ化を許可\]](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#allow-least-privilege-role-activation) を有効にしている場合は、**[カスタマイズ]** を選択します。 [ **ロール** ] ドロップダウンから、タスクに対して十分なアクセス許可を持つ、使用可能な低い特権ロールを選択します。

    的確なロールのポリシーでは、ユーザーがより権限の低いロールを選択した場合を含め、承認、認証、正当性確認、アクティブ化の最大期間が規定されています。

    [Image: カスタマイズされた [ロールのアクティブ化] ダイアログのスクリーンショット。[ロール] ドロップダウンが開き、使用可能な代替ロールが表示されています。]
6. 省略可能: Microsoft Security Copilot の推奨事項を要求するには、「ロールの推奨事項を取得する」の手順を実行してから、最後のアクティブ化手順に戻ってください。
7. 選択したロール割り当てとロールのアクティブ化の詳細を確認し、対象ロールのポリシーで要求される要件を満たして、**アクティブ化** を選択し、ロール割り当てのアクティブ化要求を送信します。

    承認が必要な場合は、ロールを使用する前に承認されるまで待機してください。

### Microsoft Security Copilot でロールの推奨を取得する

Microsoft Security Copilot は、アクティブ化の正当化理由に基づいて、利用可能な、より低い特権レベルの Azure リソース ロールを推奨できます。 対象となるロールの割り当てが作成されたり、ユーザーに代わってロールがアクティブ化されたりすることはありません。

この手順には、**最小特権のロールのアクティブ化を許可する** が有効になっていることと、テナントで Microsoft Security Copilot にアクセスできることが必要です。 既定のSecurity Copilot ワークスペースは、Microsoft Entra統合で利用可能であり、それにアクセスできる必要があります。 推奨事項では、セキュリティ コンピューティング ユニット (SCU) が使用されます。 これらのワークスペースの要件が満たされていない場合、推奨事項コントロールは表示されません。 [ **最小特権ロールのアクティブ化を許可する** ] が有効になっている場合でも、ロールを手動で選択できます。

1. [マイ アクセス ポータル](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)で Azure リソース ロールのアクティブ化ダイアログを開き、タスクを説明する**理由**を入力します。
2. **[最小特権ロールの提案]** で、**[提案]** を選択します。
3. 推奨されるロールを確認します。 **[提案の適用]** を選択して使用するか、現在の選択を維持するには **[無視]** を選択します。

    [Image: [提案の適用] アクションと [無視] アクションを含む仮想マシン ユーザー ログインを示すCopilot ロールの推奨事項のスクリーンショット。]

    [Image: アクティブ化要求を送信する前に仮想マシン ユーザー ログインが選択されている [ロールのアクティブ化] ダイアログのスクリーンショット。]

[マイ アクセス ポータルで Azure リソース ロールをアクティブ化する] の最後の手順に戻り、ロール割り当てのアクティブ化要求を送信します。

### マイ アクセスで保留中の要求を表示および取り消す

保留中のロールの割り当てのアクティブ化要求が不要になった場合は、マイ アクセス ポータルでキャンセルします。

1. [**マイ アクセス**] で、[[**ロール**](https://aka.ms/pim/roles)] を選択し、[**Azure ロール**] を選択します。
2. [ **割り当ての状態** ] ドロップダウンで、[ **保留中**] を選択します。
3. 不要になった要求を見つけて、**[キャンセル]** を選択します。

::: zone-end

::: zone pivot="api"

### Azure Resource Manager API を使用してロールをアクティブ化する

Privileged Identity Management では、[PIM ARM API リファレンス](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-eligibility-schedule-requests)に記載されているように、Azure リソース ロールを管理するための Azure Resource Manager API コマンドがサポートされています。 PIM API を使用するために必要なアクセス許可については、「 [Privileged Identity Management API について」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)参照してください。

対象となるAzureロールの割り当てをアクティブ化し、アクティブ化されたアクセス権を取得するには、[ロールの割り当てスケジュール要求 - REST API を使用](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-assignment-schedule-requests/create?tabs=HTTP)して新しい要求を作成し、セキュリティ プリンシパル、ロール定義、requestType = SelfActivate、スコープを指定します。 この API を呼び出すには、スコープに対する資格のあるロールの割り当てが必要です。

GUID ツールを使用して、ロール割り当て ID 用の一意の識別子を生成します。 識別子の形式は 00000000-0000-0000-0000-000000000000 です。

PUT 要求内の {roleAssignmentScheduleRequestName} を、ロール割り当ての GUID 識別子に置き換えます。

Azure リソース管理の対象となるロールの詳細については、[PIM ARM API のチュートリアル](https://learn.microsoft.com/ja-jp/rest/api/authorization/privileged-role-assignment-rest-sample?source=docs#activate-an-eligible-role-assignment)を参照してください。

これは、Azure ロールの適格な割り当てをアクティブ化するためのサンプル HTTP 要求です。

#### Request

```HTTP
PUT https://management.azure.com/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleAssignmentScheduleRequests/{roleAssignmentScheduleRequestName}?api-version=2020-10-01
```

#### リクエスト本文

```JSON
{ 
"properties": { 
  "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222", 
  "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608", 
  "requestType": "SelfActivate", 
  "linkedRoleEligibilityScheduleId": "b1477448-2cc6-4ceb-93b4-54a202a89413", 
  "scheduleInfo": { 
      "startDateTime": "2020-09-09T21:35:27.91Z", 
      "expiration": { 
          "type": "AfterDuration", 
          "endDateTime": null, 
          "duration": "PT8H" 
      } 
  }, 
  "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'", 
  "conditionVersion": "1.0" 
} 
} 
```

#### Response

状態コード: 201

```HTTP
{ 
  "properties": { 
    "targetRoleAssignmentScheduleId": "c9e264ff-3133-4776-a81a-ebc7c33c8ec6", 
    "targetRoleAssignmentScheduleInstanceId": null, 
    "scope": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e", 
    "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608", 
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222", 
    "principalType": "User", 
    "requestType": "SelfActivate", 
    "status": "Provisioned", 
    "approvalId": null, 
    "scheduleInfo": { 
      "startDateTime": "2020-09-09T21:35:27.91Z", 
      "expiration": { 
        "type": "AfterDuration", 
        "endDateTime": null, 
        "duration": "PT8H" 
      } 
    }, 
    "ticketInfo": { 
      "ticketNumber": null, 
      "ticketSystem": null 
    }, 
    "justification": null, 
    "requestorId": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea", 
    "createdOn": "2020-09-09T21:35:27.91Z", 
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'", 
    "conditionVersion": "1.0", 
    "expandedProperties": { 
      "scope": { 
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e", 
        "displayName": "Pay-As-You-Go", 
        "type": "subscription" 
      }, 
      "roleDefinition": { 
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608", 
        "displayName": "Contributor", 
        "type": "BuiltInRole" 
      }, 
      "principal": { 
        "id": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea", 
        "displayName": "User Account", 
        "email": "user@my-tenant.com", 
        "type": "User" 
      } 
    } 
  }, 
  "name": "fea7a502-9a96-4806-a26f-eee560e52045", 
  "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/RoleAssignmentScheduleRequests/fea7a502-9a96-4806-a26f-eee560e52045", 
  "type": "Microsoft.Authorization/RoleAssignmentScheduleRequests" 
} 
```

### Azure Resource Manager API でエージェント ID をアクティブ化する (プレビュー)

Azure Resource Manager API を使用して、エージェント ID の適格な Azure リソース ロールの割り当てをアクティブ化します。 エージェント ID には、E7 ライセンスと既存の適格な割り当てが必要です。

次の例では、アクセス トークンが既に `$TOKEN` で利用可能であることを前提としています。

1. 対象となる割り当ての次の値を収集します。

    - 割り当てスコープ。
    - エージェント識別オブジェクト ID。
    - ロール定義 ID。
    - 適格性スケジュール ID。
2. `{new-guid}`の一意の GUID を生成します。 Bash で `uuidgen` を使用するか、 `[guid]::NewGuid()`を使用して PowerShell で GUID を生成します。
3. 例の中かっこで挟まれたプレースホルダーを自分の割り当て値に置き換えます。 Bash で curl コマンドを実行して、割り当てスコープで `PUT` 要求を `roleAssignmentScheduleRequests` に送信します。 この例に示すように、すべてのプロパティ名に camelCase を使用します。

    要求では、 `SelfActivate`を使用し、既存の適格性スケジュールへのリンクを使用し、 `PT10M`を使用して 10 分間のアクティブ化を要求します。 この例の期間は、製品の既定値または最大値ではありません。

    ```bash
    curl --request PUT \
      --url "https://management.azure.com/{scope}/providers/Microsoft.Authorization/roleAssignmentScheduleRequests/{new-guid}?api-version=2020-10-01" \
      --header "Authorization: Bearer $TOKEN" \
      --header "Content-Type: application/json" \
      --data '{
        "properties": {
          "principalId": "{sp-object-id}",
          "roleDefinitionId": "{scope}/providers/Microsoft.Authorization/roleDefinitions/{role-definition-id}",
          "requestType": "SelfActivate",
          "linkedRoleEligibilityScheduleId": "{eligibility-schedule-guid}",
          "justification": "Testing PIM SP activation",
          "scheduleInfo": {
            "startDateTime": null,
            "expiration": { "duration": "PT10M", "type": "AfterDuration" }
          },
          "ticketInfo": { "ticketNumber": "", "ticketSystem": "" }
        }
      }'
    ```
4. 応答を確認します。 `Provisioned` の `status` 値により、アクティブ化を確認できます。 申請を送信しただけで、有効化の完了として扱わないでください。

::: zone-end

::: zone pivot="azure-mobile-app"

### Azure モバイル アプリを使用して PIM ロールをアクティブ化する

PIM は、iOS と Android の両方で、Microsoft Entra ID および Azure リソース ロールのモバイル アプリで利用できるようになりました。

1. 対象となるMicrosoft Entraロールの割り当てをアクティブにするには、まず Azure モバイル アプリ ([iOS](https://apps.apple.com/us/app/microsoft-azure/id1219013620) | [Android](https://play.google.com/store/apps/details?id=com.microsoft.azure)) をダウンロードします。 Privileged Identity Management の &gt;[自分のロール]&gt; [Microsoft Entra ロール] から **[モバイルで開く]** を選択して、アプリをダウンロードすることもできます。

    [Image: モバイル アプリをダウンロードする方法を示すスクリーンショット。]
2. Azure mobile app を開いてサインインします。 [Privileged Identity Management] カードをクリックし、[**マイ Azure リソース ロール**] を選択して、対象となるロールとアクティブなロールの割り当てを表示します。

    [Image: Privileged Identity Management とユーザーのロールを示すモバイル アプリのスクリーンショット。]
3. ロールの割り当てを選択し、ロールの割り当ての詳細で [ **アクション] &gt; [アクティブ化** ] をクリックします。 アクティブ化の手順を完了し、必要な詳細情報を入力してから、下部にある**アクティブ化**をクリックします。

    [Image: 検証プロセスが完了したことを示すモバイル アプリのスクリーンショット。画像には[アクティブ化]ボタンが表示されます。]
4. [マイ Azure リソース ロール] で、アクティブ化要求とロールの割り当ての状態を表示します。

    [Image: アクティブ化が進行中のメッセージを示すモバイル アプリのスクリーンショット。]

::: zone-end

### ロールの割り当てを非アクティブ化する

ロールの割り当てが有効化されると、PIM ポータルで、ロールの割り当てに対する **Deactivate** オプションが表示されます。 また、アクティブ化後 5 分以内にロールの割り当てを非アクティブ化することはできません。

Azure Resource Manager API を使用してアクティブなロールの割り当てを非アクティブにするには、`properties.requestType`が `SelfDeactivate` に設定されたロールの割り当てスケジュール要求を作成します。 要求の形式と認可の詳細については、「[ロールの割り当てスケジュール要求 - 作成](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-assignment-schedule-requests/create)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow"} -->
## PIM で Azure リソース ロールの要求を承認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールに対する要求を承認または拒否する方法について説明します。

### 概要

Microsoft Entra Privileged Identity Management (PIM) を使用すると、アクティブ化の承認が必要となるようにロールを構成し、委任された承認者として Microsoft Entra 組織からユーザーまたはグループを選択することができます。 特権ロール管理者のワークロードを削減するには、ロールごとに 2 人以上の承認者を選択します。 代理承認者は、要求を承認するまでに 24 時間あります。 要求が 24 時間以内に承認されない場合、対象ユーザーは新しい要求を再送信する必要があります。 24 時間の承認時間枠は構成できません。

Azure リソース ロールの要求を承認または拒否するには、この記事の手順に従ってください。

### 保留中の要求を表示する

Azure リソース ロール要求が、代理承認者であるあなたの承認を待っている状態になると、あなたに電子メール通知が届きます。 これらの保留中の要求は、Privileged Identity Management で表示できます。

::: zone pivot="portal"

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**&gt;**要求を承認する**。

    **[ロールのアクティブ化に関する要求]** セクションに、承認が保留中の要求の一覧が表示されます。

### 要求の承認

1. 承認する要求を見つけて選択します。 承認または拒否のページが表示されます。
2. **[理由]** ボックスに、業務上の正当な理由を入力します。
3. **[承認]** を選択します。 承認の Azure 通知を受け取ります。

::: zone-end

::: zone pivot="api"

### Microsoft Azure Resource Manager API を使用して保留中の要求を承認する

注

**延長要求と更新**要求の承認は、現在、Microsoft ARM API ではサポートされていません。

#### 承認が必要なステップの ID を取得する

ロールの割り当てを承認するすべてのステージの詳細を取得するには、[Role Assignment Approval Step - Get By ID](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-assignment-approval-step/get-by-id?tabs=HTTP) REST API を使用できます。

##### HTTP 要求

```HTTP
GET https://management.azure.com/providers/Microsoft.Authorization/roleAssignmentApprovals/{approvalId}/stages/{stageId}?api-version=2021-01-01-preview
```

#### アクティブ化要求の手順を承認する

アクティブ化要求ステップを承認するには、次の API 呼び出しを行います。

##### HTTP 要求

```HTTP
PATCH https://management.azure.com/providers/Microsoft.Authorization/roleAssignmentApprovals/{approvalId}/stages/{stageId}?api-version=2021-01-01-preview
{ 
    "reviewResult": "Approve", // or "Deny"
    "justification": "Trusted User" 
} 
```

##### HTTP 応答

PATCH の呼び出しに成功すると、空の応答が生成されます。

詳細については、「 [ロールの割り当ての承認を使用して REST API を使用して PIM ロールのアクティブ化要求を承認する](https://learn.microsoft.com/ja-jp/rest/api/authorization/privileged-approval-sample)」を参照してください。

::: zone-end

::: zone pivot="portal"

### 要求を拒否する

1. 拒否する要求を見つけて選択します。 承認または拒否のページが表示されます。
2. **[理由]** ボックスに、業務上の正当な理由を入力します。
3. **[拒否]** を選択します。 拒否すると同時に通知が表示されます。

::: zone-end

### ワークフロー通知

ワークフロー通知に関するいくつかの情報を次に示します。

- 役割に関する要求のレビューが保留中の場合、承認者にはメールで通知が送られます。 電子メール通知には、承認者が承認または拒否できる、要求への直接リンクが含まれています。
- 要求は、承認または拒否した最初の承認者によって解決されます。
- 承認者が要求に応答すると、すべての承認者にその動作が通知されます。
- リソース管理者には、承認されたユーザーがそのロール内でアクティブになると通知されます。

注

承認されたユーザーをアクティブにしてはならないと考えるリソース管理者は、Privileged Identity Management でアクティブなロールの割り当てを削除できます。 リソース管理者は、承認者でない限り保留中の要求の通知を受け取りませんが、Privileged Identity Management で保留中の要求を表示することで、すべてのユーザーの保留中の要求を表示および取り消すことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles"} -->
## Privileged Identity Management で Azure リソース ロールを割り当てる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールを割り当てる方法について説明します。

### 概要

Microsoft Entra Privileged Identity Management (PIM) を使用すると、組み込みの Azure リソース ロールと次のような (ただし、これらに限定されない) カスタム ロール を管理できます:

- オーナー
- ユーザーアクセス管理者
- 投稿者
- セキュリティ管理者
- セキュリティマネージャー

注

所有者またはユーザー アクセス管理者のサブスクリプション ロールに割り当てられているグループのユーザーまたはメンバー、および Microsoft Entra ID でサブスクリプション管理を有効にする Microsoft Entra グローバル管理者には、既定でリソース管理者のアクセス許可があります。 これらの管理者は、ロールの割り当て、ロール設定の構成、Azure リソース用 Privileged Identity Management を使用したアクセスの確認ができます。 リソース管理者のアクセス許可がないユーザーは、リソース用 Privileged Identity Management を管理できません。 [Azure 組み込みロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)の一覧を表示します。

Privileged Identity Management では、組み込み Azure ロールとカスタム Azure ロールの両方がサポートされます。 Azure カスタム ロールの詳細については、Azure カスタム [ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/custom-roles)に関するページを参照してください。

注

エージェントとエージェント ID は、プレビュー段階で、対象となるAzureリソース ロールの割り当てを受け取ってアクティブ化できます。 これには、プレビューを利用するための **Microsoft 365 E7** ライセンス プランが必要です。 機能は変更される可能性があり、ライセンス要件はまだ発表されていません。

### ロールの割り当て条件

Azure 属性ベースのアクセス制御 (Azure ABAC) 条件を使用して、対象となる Azure リソース ロールの割り当てでアクセス許可を制限します。 担当者は、アクセス許可を使用する前に、適格な割り当てをアクティブにする必要があります。 PIM では、きめ細かいリソース条件と、期限付きの割り当て、承認ワークフロー、監査証跡が組み合わせられます。

注

ロールが割り当てられている場合、割り当ては次のようになります。

- 5 分未満の期間は割り当てることができません。
- 割り当てられてから 5 分以内に削除することはできません。

現時点では、次の組み込みロールに条件を追加できます。

- [Storage Blob データ共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-contributor)
- [ストレージ BLOB データ所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-owner)
- [ストレージブロブデータリーダー](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-reader)

詳細については、「 [Azure 属性ベースのアクセス制御 (Azure ABAC)とは](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/conditions-overview)」を参照してください。

::: zone pivot="portal"

### ロールを割り当てる

ユーザー、グループ、エージェント、またはエージェント ID に Azure リソース ロールを割り当てるには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくともユーザー アクセス管理者としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. 管理する **リソースの種類** を選択します。 **[管理グループ**] ドロップダウンまたは [**サブスクリプション**] ドロップダウンから開始し、必要に応じて [**リソース グループ**] または [**リソース**] をさらに選択します。 管理するリソースの **[選択** ] を選択して、その概要ページを開きます。

    [Image: Azure リソースを選択する方法を示すスクリーンショット。]
4. [ **管理**] で [ **ロール** ] を選択すると、Azure リソースのロールの一覧が表示されます。
5. [ **割り当ての追加]** を選択して、[ **割り当ての追加] ウィンドウを** 開きます。

    [Image: Azure リソース ロールのスクリーンショット。]
6. 割り当てる **ロール** を選択します。
7. [ **メンバーが選択されていない** ] リンクを選択して、[ **メンバーまたはグループの選択** ] ウィンドウを開きます。

    [Image: 新しい割り当てウィンドウのスクリーンショット。]
8. ロールに割り当てるユーザー、グループ、エージェント、またはエージェント ID を選択し、**選択** を選択します。

    [Image: メンバーまたはグループ ペインを選択する方法を示すスクリーンショット。]
9. [ **設定** ] タブの [ **割り当ての種類** ] の一覧で、[ **対象]** または [ **アクティブ**] を選択します。

    [Image: [割り当ての追加] 設定ウィンドウのスクリーンショット。]

    Azure リソース向けの Microsoft Entra PIM には、以下の 2 つの異なる割り当ての種類があります。

    - **[対象]** 割り当ての場合、ロールを使用する前にメンバーがロールをアクティブにする必要があります。 ロールの設定によっては、アクティブ化に多要素認証 (MFA)、業務上の正当な理由、または指定された承認者からの承認が必要になる場合があります。
    - **アクティブな** 割り当てでは、メンバーが使用前にロールをアクティブ化する必要はありません。 アクティブに指定されたメンバーは、使用可能な特権を持っています。 この種類の割り当ては、Microsoft Entra PIM を使用していないお客様にも利用できます。
10. 特定の割り当て期間を指定するには、開始日時と終了日時を変更します。
11. ロールが条件を持つそのロールへの割り当てを許可するアクションで定義されている場合は、[ **条件の追加]** を選択して、割り当ての一部であるプリンシパル ユーザーとリソース属性に基づいて条件を追加できます。

    [Image: 新しい割り当て条件ペインのスクリーンショット。]

    条件は式ビルダーで入力できます。

    [Image: 式から作成された新しい割り当て条件のスクリーンショット。]
12. 完了したら、[ **割り当て**] を選択します。
13. 新しいロールの割り当てが作成されると、状態通知が表示されます。

    [Image: 新しい割り当て通知のスクリーンショット。]

### アクティブなロールの割り当てを有資格ロールの割り当てに変換する (プレビュー)

[割り当て (プレビュー)] ブレードを使用して、選択したアクティブな Azure リソース ロールの割り当てを、対象となるロールの割り当てに変更します。

拡張Azureロールの割り当ての変換はプレビュー段階です。 永続的なアクティブおよび期限付きのアクティブなAzure リソース ロールの割り当てを、対象となるロールの割り当てに変換できます。

Azure リソースの既存の PIM ライセンスは、ユーザーとグループに変更されずに適用されます。 エージェントとエージェント ID の適格な割り当てには、E7 ライセンスが必要です。 [PIM のライセンス要件を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#privileged-identity-management)参照してください。

ロールの割り当てを管理するための既存のアクセス許可が適用されます。管理するスコープで **所有者** または **ユーザー アクセス管理者** ロールが必要です。

ロールの割り当ての変換が有効になると、有効なロールの割り当てがアクティブなロールの割り当てを置き換えます。 ユーザーは、適格なロール割り当てをアクティブ化する必要があります。 対象となるロールの割り当ての **開始時刻** と **終了時刻** は、各ロールのアクティブ化の期間ではなく、ユーザーがアクティブ化を要求できるタイミングを定義します。 ロールのアクティブ化期間は、 [ロールのアクティブ化設定に](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#activation-maximum-duration)従います。

1. [Azure portal](https://portal.azure.com) にサインインする
2. **Privileged Identity Management** を開き、**Azure リソース** を選択し、管理する Azure スコープを選択します。
3. **割り当て (プレビュー)**、**アクティブな割り当て** の順に選択します。
4. 変更するロールの割り当てを選択し、**[割り当ての管理]** を選択します。

    [Image: ロールの割り当てが選択され、[割り当ての管理] アクションが使用可能な [アクティブな割り当て] のスクリーンショット。]
5. [ **割り当ての更新]** の [ **ターゲット割り当ての種類**] で、[ **適格 (推奨)]** を選択します。
6. **割り当て期間** で **期限付き** を選択し、**開始時刻** と **終了時刻** を指定します。

    [Image: [有資格] と [期限付き] が選択され、資格の開始時刻と終了時刻が表示されている [割り当ての更新] のスクリーンショット。]
7. **保存** を選択します。
8. **資格のある割り当てを**確認して、ロールの割り当ての種類と期間を確認します。

セットアップ後、ユーザーは[マイ アクセスで対象の Azure リソース ロールの割り当てをアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#activate-an-azure-resource-role-in-my-access)できます。

::: zone-end

::: zone pivot="api"

### Azure Resource Manager API を使用してロールを割り当てる

Privileged Identity Management では、PIM Azure Resource Manager API リファレンスに記載されているように、Azure リソース ロールを管理するための [Azure Resource Manager](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-eligibility-schedule-requests) (ARM) API コマンドがサポートされています。 PIM API を使用するために必要なアクセス許可については、「 [Privileged Identity Management API について」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)参照してください。

次の例は、Azure のロールに資格のある割り当てを作成するためのサンプルの HTTP 要求です。

#### 依頼

```HTTP
PUT https://management.azure.com/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleEligibilityScheduleRequests/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e?api-version=2020-10-01-preview
```

#### 要求本文

```JSON
{
  "properties": {
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
    "requestType": "AdminAssign",
    "scheduleInfo": {
      "startDateTime": "2022-07-05T21:00:00.91Z",
      "expiration": {
        "type": "AfterDuration",
        "endDateTime": null,
        "duration": "P365D"
      }
    },
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'",
    "conditionVersion": "1.0"
  }
}
```

注

`duration` フィールド (この例では`P365D`値) は、365 日後に有効な割り当ての有効期限を設定します。 永続的な適格性を設定するには、ターゲット スコープのロール管理ポリシーを、それを許可するように構成します。

#### [応答]

状態コード: 201

```HTTP
{
  "properties": {
    "targetRoleEligibilityScheduleId": "b1477448-2cc6-4ceb-93b4-54a202a89413",
    "targetRoleEligibilityScheduleInstanceId": null,
    "scope": "/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
    "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "principalType": "User",
    "requestType": "AdminAssign",
    "status": "Provisioned",
    "approvalId": null,
    "scheduleInfo": {
      "startDateTime": "2022-07-05T21:00:00.91Z",
      "expiration": {
        "type": "AfterDuration",
        "endDateTime": null,
        "duration": "P365D"
      }
    },
    "ticketInfo": {
      "ticketNumber": null,
      "ticketSystem": null
    },
    "justification": null,
    "requestorId": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea",
    "createdOn": "2022-07-05T21:00:45.91Z",
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'",
    "conditionVersion": "1.0",
    "expandedProperties": {
      "scope": {
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "displayName": "Pay-As-You-Go",
        "type": "subscription"
      },
      "roleDefinition": {
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
        "displayName": "Contributor",
        "type": "BuiltInRole"
      },
      "principal": {
        "id": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea",
        "displayName": "User Account",
        "email": "user@my-tenant.com",
        "type": "User"
      }
    }
  },
  "name": "64caffb6-55c0-4deb-a585-68e948ea1ad6",
  "id": "/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/RoleEligibilityScheduleRequests64caffb6-55c0-4deb-a585-68e948ea1ad6",
  "type": "Microsoft.Authorization/RoleEligibilityScheduleRequests"
}
```

::: zone-end

::: zone pivot="portal"

### 既存のロールの割り当てを更新または削除する

既存のロールの割り当てを更新または削除するには、次の手順に従います。

1. **Microsoft Entra Privileged Identity Management を**開きます。
2. **Azure リソース**を選択します。
3. 管理する **リソースの種類** を選択します。 **[管理グループ**] ドロップダウンまたは [**サブスクリプション**] ドロップダウンから開始し、必要に応じて [**リソース グループ**] または [**リソース**] をさらに選択します。 管理するリソースの **[選択** ] を選択して、その概要ページを開きます。

    [Image: 更新する Azure リソースを選択する方法を示すスクリーンショット。]
4. [ **管理**] で、[ **ロール** ] を選択して Azure リソースのロールを一覧表示します。 次のスクリーンショットは、Azure Storage アカウントのロールの一覧です。 更新または削除するロールを選択します。

    [Image: Azure Storage アカウントのロールを示すスクリーンショット。]
5. [対象ロール] タブまたは [**アクティブな**ロール] タブで**ロール**の割り当てを見つけます。

    [Image: スクリーンショットは、ロールの割り当てを更新または削除する方法を示しています。]
6. 条件を追加または更新して Azure リソース のアクセスを絞り込むには、ロールの割り当ての **[条件**] 列で **[追加**] または [**表示/編集]** を選択します。
7. **[式の追加]** または **[削除] を選択**して式を更新します。 [ **条件の追加]** を選択して、新しい条件をロールに追加することもできます。

    [Image: ロールの割り当ての属性を更新または削除する方法を示すスクリーンショット。]

    ロールの割り当ての拡張については、「 [Privileged Identity Management」の「Azure リソース ロールの拡張または更新」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)参照してください。

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-configure-alerts"} -->
## Privileged Identity Management で Azure ロールに対するセキュリティ アラートを構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-alerts
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールに対するセキュリティの警告を構成する方法を説明します。

### 概要

Microsoft Entra ID の組織内で疑わしいアクティビティや危険なアクティビティが行われると、Privileged Identity Management (PIM) によりアラートが生成されます。 アラートがトリガーされると、[アラート] ページに表示されます。

注

Privileged Identity Management の 1 つのイベントで、複数の受信者 (担当者、承認者、管理者) 宛の電子メール通知を生成できます。 1 つのイベントごとに送信される通知の最大数は 1,000 です。 受信者の数が 1,000 人を超える場合は、最初の 1,000 人の受信者のみが電子メール通知を受信します。 この制限により、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。

[Image: アラート、リスク レベル、および数を一覧表示するページのスクリーンショット。]

### アラートを確認する

アラートを選択して、アラートをトリガーしたユーザーまたはロールの他に解決策のガイダンスを示すレポートを表示します。

[Image: 最終スキャン時刻、説明、軽減手順、タイプ、重大度、セキュリティへの影響、および次回の防止方法を示すアラート レポートのスクリーンショット。]

### 警告

| アラート: | 重大度 | トリガー | 推奨 |
| --- | --- | --- | --- |
| **リソースに割り当てられている所有者が多すぎます** | ミディアム | 所有者ロールを持っているユーザーが多すぎます。 | リストに表示されているユーザーを見直して、数人のユーザーに低い特権ロールを再割り当てします。 |
| **リソースに割り当てられている永続的な所有者が多すぎます** | ミディアム | ロールに永続的に割り当てられているユーザーが多すぎます。 | リストに表示されているユーザーを見直して、数人のユーザーにロールを使用するにはアクティブ化が必要であるように再割り当てします。 |
| **重複したロールが作成されました** | ミディアム | 複数のロールが同じ条件を持っています。 | これらのロールのいずれかのみを使用します。 |
| **ロールが Privileged Identity Management の外部に割り当てられている** | 高い | ロールが、Azure IAM リソースまたは Azure Resource Manager API を使用して直接管理されています。 | リスト内のユーザーを確認し、Privileged Identity Management の外部で割り当てられた特権ロールから、これらのユーザーを削除します。 |

注

**Privileged Identity Management アラートの外部でロールが割り当てられている**場合は、重複する通知が発生する可能性があります。 これらの重複は、主に、通知が再び送信される潜在的なライブ サイト インシデントに関連している可能性があります。

#### 重大度

- **高**: ポリシー違反のため直ちに対処が必要です。
- **中**: 早急の対処は必要ありませんが、ポリシー違反の可能性が通知されています。
- **低**: 早急な対処は必要ありませんが、望ましいポリシー変更が提案されています。

### セキュリティ アラート設定の構成

次の手順に従って、Privileged Identity Management で Azure ロールに対するセキュリティ アラートを構成します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。 サブスクリプション &gt;**Alerts**&gt;**Setting** を選択します。 ダッシュボードに [Privileged Identity Management] タイルを追加する方法については、「[Privileged Identity Management の使用開始](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-getting-started)」を参照してください。

    [Image: [設定] が強調表示されている [アラート] ページのスクリーンショット。]
3. さまざまなアラートの設定を環境に合わせてカスタマイズし、自社のセキュリティ目標に合致させます。

    [Image: アラートの設定のスクリーンショット。]

注

"ロールは Privileged Identity Management の外部で割り当てられています" アラートは、Azure サブスクリプション用に作成されたロールの割り当てに対してトリガーされ、管理グループ、リソース グループ、またはリソース スコープでのロールの割り当てにはトリガーされません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings"} -->
## PIM で Azure リソース ロールの設定を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings
- Summary: アクティブ化とロール割り当ての要件を管理するために、Microsoft Entra Privileged Identity Management (PIM) で Azure リソース ロールの設定を構成する方法について説明します。

### 概要

Microsoft Entra の一部である Microsoft Entra ID の Privileged Identity Management (PIM) では、ロール設定によりロールの割り当てプロパティが定義されます。 これらのプロパティには、多要素認証とアクティブ化の承認要件、割り当ての最大期間、通知設定が含まれます。 この記事では、ロール設定を構成し、承認ワークフローを設定して、特権を昇格させる要求を承認または拒否できるユーザーを指定する方法を説明します。

リソースの PIM ロール設定を管理するには、所有者またはユーザー アクセス管理者ロールが必要です。 ロールの設定は、ロールごとおよびリソースごとに定義されます。 同じロールに対するすべての割り当ては、同じロール設定に従います。 あるロールのロール設定は、別のロールのロール設定とは独立しています。 あるリソースのロール設定は、別のリソースのロール設定とは独立しています。 たとえば、**サブスクリプション**など、上位レベルで構成されたロール設定は、**リソース グループ**などの下位レベルには継承されません。

PIM ロールの設定は、PIM ポリシーとも呼ばれます。

### ロールの設定を開く

Azure リソース ロールの設定を開くには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。 管理するリソースの種類を選択できます。 [管理グループ] ドロップダウンまたは [サブスクリプション] ドロップダウンから開始し、**[リソース グループ]** または **[リソース]** を必要に応じて選択します。

    [Image: Privileged Identity Management で検出されたAzureリソースの一覧を示すスクリーンショット。]
3. PIM ロール設定を構成する必要があるリソースを選択します。
4. **[設定]** を選択します。 選択したリソースの PIM ポリシーの一覧を表示します。

    [Image: 選択したリソースの PIM ポリシーの一覧を示すスクリーンショット。]
5. 構成するロールまたはポリシーを選択します。
6. **[編集]** を選んでロール設定を更新します。
7. **[更新]** を選択します。

### ロールの設定

このセクションでは、ロール設定のオプションについて説明します。

#### アクティブ化の最大期間

**[アクティブ化の最大期間]** スライダーを使用して、ロールの割り当てのアクティブ化要求が、有効期限が切れるまでアクティブなままである最大時間 (時間単位) を設定します。 1 から 24 時間の範囲の値を指定できます。

#### 最小特権ロールのアクティブ化を許可する (プレビュー)

**最小特権ロールのアクティブ化を許可**すると、資格のあるユーザーは、使用可能な低い特権Azureリソース ロールを選択できます。 低い特権ロールのアクセス許可は、ユーザーが対象とするロールのアクセス許可のサブセットである必要があります。 ユーザーが対象となるロールのポリシーでこの設定を構成します。

的確なロールのポリシーは、ユーザーがより権限の低いロールを選択した場合であっても、承認、認証、正当性確認、アクティブ化の最大期間を規定します。 選択したロールのポリシーは、このアクティブ化のこれらのコントロールを置き換えません。

たとえば、リソース グループの **共同作成者** の資格を持つユーザーは、そのスコープで **閲覧者** を選択できます。 共同作成者ポリシーで承認、認証、正当な理由が必要であり、アクティブ化が 2 時間に制限されている場合でも、これらのコントロールは閲覧者のアクティブ化に適用されます。

1. ユーザーが対象となる Azure リソース ロールの ロール設定を開き、[**編集**] を選択します。
2. [ **アクティブ化** ] タブで、[ **最小特権ロールのアクティブ化を許可する**] を選択します。
3. 残りのアクティブ化コントロールを確認し、[ **更新** ] を選択してポリシーを保存します。

[Image: [最小特権ロールのアクティブ化を許可する] が有効になっているAzure リソース ロールの [アクティブ化] タブのスクリーンショット。]

[マイ アクセス ポータル](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)では、ユーザーは[低い特権ロールを選択](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#activate-an-azure-resource-role-in-my-access)できます。 手動選択では、Microsoft Security Copilotは必要ありません。 ユーザー Security Copilot使用できる場合は、アクティブ化要求を送信する前に、必要に応じてロールの推奨事項を要求できます。

#### アクティブ化の際に多要素認証を要求する

ロールの資格を持つユーザーに対して、アクティブにする前に Microsoft Entra ID の多要素認証機能を使うことで、自分が誰であるかを証明するように要求することができます。 多要素認証は、データやアプリケーションへのアクセスを保護するのに役立ちます。 第 2 の形式の認証を使用して、別のセキュリティのレイヤーが提供されます。

ユーザーは、強力な資格情報で認証を行った場合、またはこのセッションで以前に多要素認証を提供した場合には、多要素認証を求められないことがあります。

アクティブ化の際にユーザーが認証を提供することを必須にすることが目的である場合は、[\[On activation, require Microsoft Entra 条件付きアクセス authentication context\] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-azure-ad-conditional-access-authentication-context) を [\[認証強度\]](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strengths) と一緒に使用できます。 これらのオプションでは、ユーザーはアクティブ化の際に、マシンへのサインインに使用した方法とは異なる方法を使用して認証する必要があります。

たとえば、ユーザーが Windows Hello for Business を使ってマシンにサインインする場合は、**[On activation, require Microsoft Entra 条件付きアクセス authentication context] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)** と **[認証強度]** を使って、ロールのアクティブ化時に Microsoft Authenticator を使ってパスワードレス サインインを行うように、ユーザーに要求できます。

この例では、ユーザーは Microsoft Authenticator によるパスワードレス サインインを 1 回提供した後は、このセッションでの次のアクティブ化は別の認証なしで行うことができます。 Microsoft Authenticator でのパスワードレス サインインは、既にトークンの一部になっています。

すべてのユーザーに対して Microsoft Entra ID の多要素認証機能を有効にします。 詳細については、「[Microsoft Entra 多要素認証の展開を計画する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)」を参照してください。

#### アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する

ロールの資格を持つユーザーに条件付きアクセス ポリシーの要件を満たすことを要求できます。 たとえば、認証強度を通じて適用される特定の認証方法を使用すること、Intune 準拠デバイスからロールを昇格させること、使用条件に準拠することなどをユーザーに要求できます。

この要件を適用するには、条件付きアクセス認証コンテキストを作成します。

1. この認証コンテキストの要件を適用する条件付きアクセス ポリシーを構成します。
2. ロールの PIM 設定で認証コンテキストを構成します。

    [Image: [ロール設定 Attestation Reader の編集] ページを示すスクリーンショット。]

PIM 設定で **[On activation, require Microsoft Entra 条件付きアクセス authentication context] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)** が構成されている場合、条件付きアクセス ポリシーは、ユーザーがアクセス要件を満たすために満たす必要がある条件を定義します。

つまり、条件付きアクセス管理者やセキュリティ管理者など、条件付きアクセス ポリシーを管理するアクセス許可を持つセキュリティ プリンシパルは、要件の変更や削除を行ったり、資格を持つユーザーがロールをアクティブ化するのをブロックしたりすることができます。 条件付きアクセス ポリシーを管理できるセキュリティ プリンシパルは、高度な特権を持つと見なし、それに応じて保護する必要があります。

PIM 設定で認証コンテキストを構成する前に、認証コンテキストの条件付きアクセス ポリシーを作成して有効にすることをお勧めします。 PIM 設定で構成された認証コンテキストを対象とする条件付きアクセス ポリシーがテナント内に存在しない場合、[\[On activation, require multifactor authentication\] (アクティブ化の際に、多要素認証を要求する)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#on-activation-require-multifactor-authentication) 設定が設定されるため、PIM ロールのアクティブ化時に、バックアップ保護メカニズムとして Microsoft Entra ID の多要素認証機能が必要になります。

このバックアップ保護メカニズムは、構成ミスによって、条件付きアクセス ポリシーの作成前に PIM 設定が更新された場合にのみ、保護するように設計されています。 条件付きアクセス ポリシーがオフになっている、レポート専用モードになっている、または資格を持つユーザーがポリシーから除外されている場合、このバックアップ保護メカニズムはトリガーされません。

すべてのロールのアクティブ化に再認証を適用するには、**セッション制御**の下でサインイン頻度を **[毎回**] に設定して、認証コンテキストを対象とする条件付きアクセス ポリシーを構成します。 これにより、ユーザーは、アクティブなセッションを持っていても、特権ロールをアクティブ化するたびに再認証する必要があります。

[Image: Microsoft Entra 条件付きアクセス認証コンテキスト オプションが選択されている [ロール設定の編集] ページを示すスクリーンショット。]

ユーザーが 1 つのロールのアクティブ化を再認証すると、10 分のウィンドウが適用されます。 ユーザーがこのウィンドウ内で別の有資格ロールをアクティブ化した場合、再認証を求めるメッセージは表示されません。 10 分間の期間は、Microsoft Entra ロール、Azure リソース ロール、グループの PIM に適用されます。

ユーザーが認証コンテキストで構成された有資格ロールをアクティブ化すると、"条件付きアクセス ポリシーが有効になっており、追加の検証が必要になる場合があります。 クリックして続行します。"その後、ユーザーは、条件付きアクセス ポリシーで定義されている再認証を完了するようにリダイレクトされます。

[Image: 追加の検証を必要とする条件付きアクセス ポリシー バナーが表示された [ロールのアクティブ化] ページを示すスクリーンショット。]

**[On activation, require Microsoft Entra 条件付きアクセス authentication context] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)** 設定では、ユーザーがロールをアクティブにするときに満たす必要がある認証コンテキスト要件を定義します。 ロールがアクティブ化された後、ユーザーはアクセス許可を使用するために別のブラウズ セッション、デバイス、または場所を使用できます。

たとえば、ユーザーは Intune 準拠デバイスを使用してロールをアクティブ化できます。 ロールがアクティブ化された後、Intune 非準拠の別のデバイスから同じユーザー アカウントにサインインし、そこから以前にアクティブ化されたロールを使用できます。

このような状況を防ぐために、条件付きアクセス ポリシーのスコープを設定して、資格を持つユーザーに特定の要件を直接適用できます。 たとえば、特定のロールの資格を持つユーザーに対して、常に Intune 準拠のデバイスを使用するように要求できます。

条件付きアクセス認証コンテキストの詳細については、「[条件付きアクセス: クラウド アプリ、アクション、認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#authentication-context)」を参照してください。

#### アクティブ化の正当な理由を要求する

ユーザーが資格のある割り当てをアクティブにするときに、業務上の正当な理由を入力するように要求できます。

#### アクティブ化時にチケット情報を要求する

ユーザーが資格のある割り当てをアクティブにするときに、サポート チケット番号を入力するように要求できます。 このオプションは情報のみのフィールドです。 チケット システムの情報との相関関係は適用されません。

#### アクティブ化の承認を必須にする

適格な割り当てのアクティブ化には承認を要求できます。 承認者はロールを持っている必要はありません。 このオプションを使用する場合は、1 人以上の承認者を選択する必要があります。 少なくとも 2 人の承認者を選択することをお勧めします。 既定の承認者はいません。

承認の詳細については、「[Privileged Identity Management で Microsoft Entra ロールに対する要求を承認または拒否する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow)」を参照してください。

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

グローバル管理者と特権ロール管理者は、指定された終了日を持つすべての割り当てを更新できます。 これに対し､ユーザーは[ロールの割り当てを延長または更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)セルフサービス要求を開始することができます｡

#### アクティブな割り当てに多要素認証を要求する

管理者が (資格のある割り当てではなく) アクティブな割り当てを作成するときに、多要素認証を行うように要求できます。 ユーザーがロールの割り当てを使うときは、ロールが割り当てられた時点からロール内で既にアクティブになっているため、Privileged Identity Management で多要素認証を強制することはできません。

管理者は、強力な資格情報で認証を行った場合、またはこのセッションで以前に多要素認証を提供した場合には、多要素認証を求められないことがあります。

#### 現在の割り当ての正当化を求める

ユーザーが (資格のある割り当てではなく) アクティブな割り当てを作成するときに、業務上の正当な理由を入力するように要求できます。

**[ロールの設定]** ページの **[通知]** タブで、Privileged Identity Management によって、通知を受信するユーザーとユーザーが受信する通知をきめ細かく制御できます。

- **メールをオフにする**: 既定の受信者チェックボックスをオフにして他の受信者を削除することで、特定のメールをオフにすることができます。
- **指定したメール アドレスにメールを制限する**: 既定の受信者に送信されるメールをオフにするには、既定の受信者のチェック ボックスをオフにします。 その後で、受信者として他のメール アドレスを追加できます。 複数のメール アドレスを追加する場合は、セミコロン (;) で区切ります。
- **既定の受信者と他の受信者の両方にメールを送信する**: 既定の受信者と別の受信者の両方にメールを送信できます。 既定の受信者のチェック ボックスをオンにし、他の受信者のメール アドレスを追加します。
- **重要なメールのみ**: メールの種類ごとに、重要なメールのみを受信するチェック ボックスをオンにできます。 メールで即時のアクションが求められている場合にのみ、指定された受信者に、Privileged Identity Management によって引き続きメールが送信されます。 たとえば、ユーザーにロールの割り当てを延長するよう求めるメールはトリガーされません。 管理者に延長要求の承認を要求するメールはトリガーされます。

注

Privileged Identity Management の 1 つのイベントで、複数の受信者 (担当者、承認者、管理者) 宛の電子メール通知を生成できます。 1 つのイベントごとに送信できる通知の最大数は 1000 です。 受信者の数が 1000 を超える場合は、最初の 1000 人の受信者のみが電子メール通知を受け取ります。 これにより、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-discover-resources"} -->
## Privileged Identity Management で Azure リソース ロールを割り当てる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-discover-resources
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールを割り当てる方法について説明します。

### 概要

Microsoft Entra Privileged Identity Management (PIM) を使用すると、組み込みの Azure リソース ロールと次のような (ただし、これらに限定されない) カスタム ロール を管理できます:

- オーナー
- ユーザーアクセス管理者
- 投稿者
- セキュリティ管理者
- セキュリティマネージャー

注

所有者またはユーザー アクセス管理者のサブスクリプション ロールに割り当てられているグループのユーザーまたはメンバー、および Microsoft Entra ID でサブスクリプション管理を有効にする Microsoft Entra グローバル管理者には、既定でリソース管理者のアクセス許可があります。 これらの管理者は、ロールの割り当て、ロール設定の構成、Azure リソース用 Privileged Identity Management を使用したアクセスの確認ができます。 リソース管理者のアクセス許可がないユーザーは、リソース用 Privileged Identity Management を管理できません。 [Azure 組み込みロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)の一覧を表示します。

Privileged Identity Management では、組み込み Azure ロールとカスタム Azure ロールの両方がサポートされます。 Azure カスタム ロールの詳細については、Azure カスタム [ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/custom-roles)に関するページを参照してください。

注

エージェントとエージェント ID は、プレビュー段階で、対象となるAzureリソース ロールの割り当てを受け取ってアクティブ化できます。 これには、プレビューを利用するための **Microsoft 365 E7** ライセンス プランが必要です。 機能は変更される可能性があり、ライセンス要件はまだ発表されていません。

### ロールの割り当て条件

Azure 属性ベースのアクセス制御 (Azure ABAC) 条件を使用して、対象となる Azure リソース ロールの割り当てでアクセス許可を制限します。 担当者は、アクセス許可を使用する前に、適格な割り当てをアクティブにする必要があります。 PIM では、きめ細かいリソース条件と、期限付きの割り当て、承認ワークフロー、監査証跡が組み合わせられます。

注

ロールが割り当てられている場合、割り当ては次のようになります。

- 5 分未満の期間は割り当てることができません。
- 割り当てられてから 5 分以内に削除することはできません。

現時点では、次の組み込みロールに条件を追加できます。

- [Storage Blob データ共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-contributor)
- [ストレージ BLOB データ所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-owner)
- [ストレージブロブデータリーダー](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#storage-blob-data-reader)

詳細については、「 [Azure 属性ベースのアクセス制御 (Azure ABAC)とは](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/conditions-overview)」を参照してください。

::: zone pivot="portal"

### ロールを割り当てる

ユーザー、グループ、エージェント、またはエージェント ID に Azure リソース ロールを割り当てるには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくともユーザー アクセス管理者としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. 管理する **リソースの種類** を選択します。 **[管理グループ**] ドロップダウンまたは [**サブスクリプション**] ドロップダウンから開始し、必要に応じて [**リソース グループ**] または [**リソース**] をさらに選択します。 管理するリソースの **[選択** ] を選択して、その概要ページを開きます。

    [Image: Azure リソースを選択する方法を示すスクリーンショット。]
4. [ **管理**] で [ **ロール** ] を選択すると、Azure リソースのロールの一覧が表示されます。
5. [ **割り当ての追加]** を選択して、[ **割り当ての追加] ウィンドウを** 開きます。

    [Image: Azure リソース ロールのスクリーンショット。]
6. 割り当てる **ロール** を選択します。
7. [ **メンバーが選択されていない** ] リンクを選択して、[ **メンバーまたはグループの選択** ] ウィンドウを開きます。

    [Image: 新しい割り当てウィンドウのスクリーンショット。]
8. ロールに割り当てるユーザー、グループ、エージェント、またはエージェント ID を選択し、**選択** を選択します。

    [Image: メンバーまたはグループ ペインを選択する方法を示すスクリーンショット。]
9. [ **設定** ] タブの [ **割り当ての種類** ] の一覧で、[ **対象]** または [ **アクティブ**] を選択します。

    [Image: [割り当ての追加] 設定ウィンドウのスクリーンショット。]

    Azure リソース向けの Microsoft Entra PIM には、以下の 2 つの異なる割り当ての種類があります。

    - **[対象]** 割り当ての場合、ロールを使用する前にメンバーがロールをアクティブにする必要があります。 ロールの設定によっては、アクティブ化に多要素認証 (MFA)、業務上の正当な理由、または指定された承認者からの承認が必要になる場合があります。
    - **アクティブな** 割り当てでは、メンバーが使用前にロールをアクティブ化する必要はありません。 アクティブに指定されたメンバーは、使用可能な特権を持っています。 この種類の割り当ては、Microsoft Entra PIM を使用していないお客様にも利用できます。
10. 特定の割り当て期間を指定するには、開始日時と終了日時を変更します。
11. ロールが条件を持つそのロールへの割り当てを許可するアクションで定義されている場合は、[ **条件の追加]** を選択して、割り当ての一部であるプリンシパル ユーザーとリソース属性に基づいて条件を追加できます。

    [Image: 新しい割り当て条件ペインのスクリーンショット。]

    条件は式ビルダーで入力できます。

    [Image: 式から作成された新しい割り当て条件のスクリーンショット。]
12. 完了したら、[ **割り当て**] を選択します。
13. 新しいロールの割り当てが作成されると、状態通知が表示されます。

    [Image: 新しい割り当て通知のスクリーンショット。]

### アクティブなロールの割り当てを有資格ロールの割り当てに変換する (プレビュー)

[割り当て (プレビュー)] ブレードを使用して、選択したアクティブな Azure リソース ロールの割り当てを、対象となるロールの割り当てに変更します。

拡張Azureロールの割り当ての変換はプレビュー段階です。 永続的なアクティブおよび期限付きのアクティブなAzure リソース ロールの割り当てを、対象となるロールの割り当てに変換できます。

Azure リソースの既存の PIM ライセンスは、ユーザーとグループに変更されずに適用されます。 エージェントとエージェント ID の適格な割り当てには、E7 ライセンスが必要です。 [PIM のライセンス要件を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#privileged-identity-management)参照してください。

ロールの割り当てを管理するための既存のアクセス許可が適用されます。管理するスコープで **所有者** または **ユーザー アクセス管理者** ロールが必要です。

ロールの割り当ての変換が有効になると、有効なロールの割り当てがアクティブなロールの割り当てを置き換えます。 ユーザーは、適格なロール割り当てをアクティブ化する必要があります。 対象となるロールの割り当ての **開始時刻** と **終了時刻** は、各ロールのアクティブ化の期間ではなく、ユーザーがアクティブ化を要求できるタイミングを定義します。 ロールのアクティブ化期間は、 [ロールのアクティブ化設定に](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#activation-maximum-duration)従います。

1. [Azure portal](https://portal.azure.com) にサインインする
2. **Privileged Identity Management** を開き、**Azure リソース** を選択し、管理する Azure スコープを選択します。
3. **割り当て (プレビュー)**、**アクティブな割り当て** の順に選択します。
4. 変更するロールの割り当てを選択し、**[割り当ての管理]** を選択します。

    [Image: ロールの割り当てが選択され、[割り当ての管理] アクションが使用可能な [アクティブな割り当て] のスクリーンショット。]
5. [ **割り当ての更新]** の [ **ターゲット割り当ての種類**] で、[ **適格 (推奨)]** を選択します。
6. **割り当て期間** で **期限付き** を選択し、**開始時刻** と **終了時刻** を指定します。

    [Image: [有資格] と [期限付き] が選択され、資格の開始時刻と終了時刻が表示されている [割り当ての更新] のスクリーンショット。]
7. **保存** を選択します。
8. **資格のある割り当てを**確認して、ロールの割り当ての種類と期間を確認します。

セットアップ後、ユーザーは[マイ アクセスで対象の Azure リソース ロールの割り当てをアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#activate-an-azure-resource-role-in-my-access)できます。

::: zone-end

::: zone pivot="api"

### Azure Resource Manager API を使用してロールを割り当てる

Privileged Identity Management では、PIM Azure Resource Manager API リファレンスに記載されているように、Azure リソース ロールを管理するための [Azure Resource Manager](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-eligibility-schedule-requests) (ARM) API コマンドがサポートされています。 PIM API を使用するために必要なアクセス許可については、「 [Privileged Identity Management API について」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)参照してください。

次の例は、Azure のロールに資格のある割り当てを作成するためのサンプルの HTTP 要求です。

#### 依頼

```HTTP
PUT https://management.azure.com/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleEligibilityScheduleRequests/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e?api-version=2020-10-01-preview
```

#### 要求本文

```JSON
{
  "properties": {
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
    "requestType": "AdminAssign",
    "scheduleInfo": {
      "startDateTime": "2022-07-05T21:00:00.91Z",
      "expiration": {
        "type": "AfterDuration",
        "endDateTime": null,
        "duration": "P365D"
      }
    },
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'",
    "conditionVersion": "1.0"
  }
}
```

注

`duration` フィールド (この例では`P365D`値) は、365 日後に有効な割り当ての有効期限を設定します。 永続的な適格性を設定するには、ターゲット スコープのロール管理ポリシーを、それを許可するように構成します。

#### [応答]

状態コード: 201

```HTTP
{
  "properties": {
    "targetRoleEligibilityScheduleId": "b1477448-2cc6-4ceb-93b4-54a202a89413",
    "targetRoleEligibilityScheduleInstanceId": null,
    "scope": "/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
    "roleDefinitionId": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "principalType": "User",
    "requestType": "AdminAssign",
    "status": "Provisioned",
    "approvalId": null,
    "scheduleInfo": {
      "startDateTime": "2022-07-05T21:00:00.91Z",
      "expiration": {
        "type": "AfterDuration",
        "endDateTime": null,
        "duration": "P365D"
      }
    },
    "ticketInfo": {
      "ticketNumber": null,
      "ticketSystem": null
    },
    "justification": null,
    "requestorId": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea",
    "createdOn": "2022-07-05T21:00:45.91Z",
    "condition": "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:ContainerName] StringEqualsIgnoreCase 'foo_storage_container'",
    "conditionVersion": "1.0",
    "expandedProperties": {
      "scope": {
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "displayName": "Pay-As-You-Go",
        "type": "subscription"
      },
      "roleDefinition": {
        "id": "/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/roleDefinitions/c8d4ff99-41c3-41a8-9f60-21dfdad59608",
        "displayName": "Contributor",
        "type": "BuiltInRole"
      },
      "principal": {
        "id": "a3bb8764-cb92-4276-9d2a-ca1e895e55ea",
        "displayName": "User Account",
        "email": "user@my-tenant.com",
        "type": "User"
      }
    }
  },
  "name": "64caffb6-55c0-4deb-a585-68e948ea1ad6",
  "id": "/providers/Microsoft.Subscription/subscriptions/aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e/providers/Microsoft.Authorization/RoleEligibilityScheduleRequests64caffb6-55c0-4deb-a585-68e948ea1ad6",
  "type": "Microsoft.Authorization/RoleEligibilityScheduleRequests"
}
```

::: zone-end

::: zone pivot="portal"

### 既存のロールの割り当てを更新または削除する

既存のロールの割り当てを更新または削除するには、次の手順に従います。

1. **Microsoft Entra Privileged Identity Management を**開きます。
2. **Azure リソース**を選択します。
3. 管理する **リソースの種類** を選択します。 **[管理グループ**] ドロップダウンまたは [**サブスクリプション**] ドロップダウンから開始し、必要に応じて [**リソース グループ**] または [**リソース**] をさらに選択します。 管理するリソースの **[選択** ] を選択して、その概要ページを開きます。

    [Image: 更新する Azure リソースを選択する方法を示すスクリーンショット。]
4. [ **管理**] で、[ **ロール** ] を選択して Azure リソースのロールを一覧表示します。 次のスクリーンショットは、Azure Storage アカウントのロールの一覧です。 更新または削除するロールを選択します。

    [Image: Azure Storage アカウントのロールを示すスクリーンショット。]
5. [対象ロール] タブまたは [**アクティブな**ロール] タブで**ロール**の割り当てを見つけます。

    [Image: スクリーンショットは、ロールの割り当てを更新または削除する方法を示しています。]
6. 条件を追加または更新して Azure リソース のアクセスを絞り込むには、ロールの割り当ての **[条件**] 列で **[追加**] または [**表示/編集]** を選択します。
7. **[式の追加]** または **[削除] を選択**して式を更新します。 [ **条件の追加]** を選択して、新しい条件をロールに追加することもできます。

    [Image: ロールの割り当ての属性を更新または削除する方法を示すスクリーンショット。]

    ロールの割り当ての拡張については、「 [Privileged Identity Management」の「Azure リソース ロールの拡張または更新」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)参照してください。

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-overview-dashboards"} -->
## PIM でのアクセス レビュー用のリソース ダッシュボード - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-overview-dashboards
- Summary: Microsoft Entra Privileged Identity Management (PIM) でアクセス レビューを実行するためにリソース ダッシュボードを使用する方法を説明します。

### 概要

Privileged Identity Management (PIM) でアクセス レビューを実行するためにリソース ダッシュボードを使用できます。 Microsoft Entra の一部である Microsoft Entra ID の [管理者ビュー] ダッシュボードには、次の 3 つの主要なコンポーネントがあります。

- リソース ロールのアクティブ化のグラフィカル表現。
- 割り当ての種類別のロールの割り当ての分布を表示するグラフ。
- 新しいロールの割り当てに関する情報を含むデータ領域。

[Image: グラフが表示された [管理者ビュー] のスクリーンショット。]

[Image: データの一覧が表示された [管理者ビュー] ダッシュボードのスクリーンショット。]

過去 7 日間のリソース ロールのアクティブ化がグラフィカルに表示されています。 このデータは、選択したリソースが対象となっていて、特に一般的なロール (所有者、共同作成者、ユーザー アクセス管理者) と、組み合わせられたすべてのロールのアクティブ化を表示しています。

アクティブ化のグラフの片側には 2 つのグラフがあり、ユーザーとグループの両方のロール割り当ての分布が割り当ての種類ごとに表示されています。 グラフのスライスを選択すると、値が割合 (またはその逆) に変更されます。

グラフの下には、過去 30 日間の新しいロール割り当てが行われたユーザーとグループの数と、合計の割り当て数の降順で並べ替えられたロールが一覧表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend"} -->
## PIM で Azure リソース ロールの割り当てを更新する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールの割り当てを延長または更新する方法について説明します。

### 概要

Microsoft Entra Privileged Identity Management (PIM) は、Azure リソースのアクセスと割り当てのライフサイクルを管理するための制御を提供します。 管理者は、開始時刻と終了日時のプロパティを使用してロールを割り当てることができます。 割り当てが終了すると、Privileged Identity Management は、影響を受けるユーザーまたはグループに電子メール通知を送信します。 また、リソースの管理者に電子メール通知を送信して、適切なアクセスが維持されるようにします。 アクセスが延長されていない場合でも、割り当てが更新され、有効期限が切れた状態で最大 30 日間表示される場合があります。

### 誰が延長および更新できますか？

ロールの割り当てを延長または更新できるのは、リソースの管理者だけです。 影響を受けるユーザーまたはグループは、有効期限が近づいているロールの拡張と、既に期限切れのロールの更新を要求できます。

### 通知はいつ送信されますか?

Privileged Identity Management は、有効期限が切れる 14 日以内および 1 日前に期限切れになる管理者および影響を受けるロールのユーザーまたはグループに電子メール通知を送信します。 割り当てが正式に期限切れになると、追加の電子メールが送信されます。

管理者は、ロールの期限が近づいているか、既に期限切れのユーザーまたはグループが延長または更新を要求したときに通知を受け取ります。 特定の管理者が要求を解決すると、他のすべての管理者に解決の決定 (承認または拒否) が通知されます。 その後、要求しているユーザーまたはグループに決定が通知されます。

### ロールの割り当てを拡張する

次の手順では、ロールの割り当ての延長または更新を要求、解決、または管理するプロセスについて説明します。

#### 自分で期限切れの割り当てを延長する

ロールに割り当てられたユーザーは、期限切れのロールの割り当てを、リソースの [自分のロール ] ページの [有資格] タブまたは [アクティブな] タブ、および Privileged Identity Management ポータルの最上位レベルの [自分のロール] ページから直接延長できます。 ポータルでは、ユーザーは、今後 14 日以内に期限切れになる対象ロールまたはアクティブ (割り当て済み) ロールの延長を要求できます。

[Image: [アクション] 列を持つ対象ロールが一覧表示されている [自分のロール] ページのスクリーンショット。]

割り当ての終了日時が 14 日以内になると、Microsoft Entra 管理センターで **[延長** ] へのリンクがアクティブになります。 次の例では、現在の日付が 3 月 27 日であるとします。

手記

ロールに割り当てられたグループの場合は、割り当てを継承している 1 人のユーザーがグループの割り当てを延長できないように、**[延長]** リンクが利用できなくなっています。

[Image: アクティブ化または拡張へのリンクを含むアクション列のスクリーンショット。]

このロールの割り当ての延長を要求するには、[ **延長** ] を選択して要求フォームを開きます。

[Image: [ロールの割り当ての延長] ウィンドウの [理由] ボックスのスクリーンショット。]

元の割り当てに関する情報を表示するには、**割り当ての詳細**を展開します。 延長要求の理由を入力し、**[延長]** を選択します。

手記

拡張機能が必要な理由と、拡張機能を付与する必要がある期間 (この情報がある場合) の詳細を含めます。

[Image: [割り当ての詳細] が展開されている [ロールの割り当ての延長] ペインのスクリーンショット。]

リソース管理者は、しばらくすると、拡張機能の要求を確認することを要求する電子メール通知を受け取ります。 延長要求が既に送信されている場合は、ポータルに Azure 通知が表示されます。

[Image: 保留中のロールの割り当て拡張機能が既に存在することを説明する通知のスクリーンショット。]

**保留中の要求** ページに移動して、要求の状態を表示するか、キャンセルします。

[Image: Azure リソースのスクリーンショット - 保留中の要求とキャンセルへのリンクが一覧表示された [保留中の要求] ページ。]

#### 管理者が承認した拡張機能

ユーザーまたはグループがロールの割り当てを延長する要求を送信すると、リソース管理者は、元の割り当ての詳細と要求の理由を含む電子メール通知を受け取ります。 通知には、管理者が承認または拒否するための要求への直接リンクが含まれています。

管理者は、電子メールからのリンクに従うだけでなく、Privileged Identity Management 管理ポータルに移動し、左側のウィンドウで [要求の承認] を選択することで **、要求を承認** または拒否できます。

[Image: Azure リソースのスクリーンショット - 承認または拒否する要求とリンクを一覧表示する [要求の承認] ページ。]

管理者が **[承認** ] または **[拒否**] を選択すると、要求の詳細と、監査ログの業務上の正当な理由を提供するフィールドが表示されます。

[Image: 要求者の理由、割り当ての種類、開始時刻、終了時刻、理由を含むロールの割り当て要求の承認のスクリーンショット。]

ロールの割り当てを延長する要求を承認する場合、リソース管理者は新しい開始日、終了日、割り当ての種類を選択できます。 管理者が特定のタスクを完了するために制限付きアクセスを提供する場合は、割り当ての種類を変更することが必要になる場合があります (たとえば、1 日)。 この例では、管理者は割り当てを **Eligible** から **Active**に変更できます。 つまり、アクティブ化を要求することなく、要求者へのアクセスを提供できます。

#### 管理者が開始した拡張機能

ロールに割り当てられたユーザーがロールの割り当ての拡張機能を要求しない場合、管理者はユーザーに代わって割り当てを延長できます。 ロールの割り当ての管理拡張機能では承認は必要ありませんが、通知はロールの延長後に他のすべての管理者に送信されます。

ロールの割り当てを拡張するには、Privileged Identity Management のリソース ロールまたは割り当てビューを参照します。 拡張機能を必要とする割り当てを見つけます。 次に、[アクション] 列の **[延長]** を選択します。

[Image: Azure リソースの [割り当て] ページに、対象となるロールと拡張するリンクが一覧表示されているスクリーンショット。]

### ロールの割り当てを更新する

概念的には拡張機能を要求するプロセスと似ていますが、期限切れのロールの割り当てを更新するプロセスは異なります。 次の手順を使用すると、割り当てと管理者は、必要に応じて期限切れのロールへのアクセスを更新できます。

#### 自己更新

リソースにアクセスできなくなったユーザーは、最大 30 日間の期限切れの割り当て履歴にアクセスできます。 これを行うには、左側のウィンドウで **[マイ ロール** ] を参照し、[Azure リソース ロール] セクションの [ **期限切れのロール** ] タブを選択します。

[Image: [自分のロール] ページの [期限切れのロール] タブのスクリーンショット。]

表示されるロールの一覧は、既定で **対象ロール**です。 ドロップダウン メニューを使用して、割り当てられた有資格ロールとアクティブ割り当てロールを切り替えます。

一覧のロールの割り当ての更新を要求するには、**更新** アクションを選択します。 次に、要求の理由を指定します。 リソース管理者が承認または拒否を決定するのに役立つ他のコンテキストや業務上の正当な理由に加えて、期間を提供すると便利です。

[Image: [理由] ボックスが表示されている [ロールの割り当ての更新] ウィンドウのスクリーンショット。]

要求が送信されると、リソース管理者にロールの割り当てを更新する保留中の要求が通知されます。

#### 管理者が承認する

リソース管理者は、電子メール通知のリンクから更新要求にアクセスするか、Microsoft Entra 管理センターから Privileged Identity Management にアクセスし、左側のウィンドウから **[要求の承認** ] を選択することでアクセスできます。

[Image: Azure リソースのスクリーンショット - 承認または拒否する要求とリンクを一覧表示する [要求の承認] ページ。]

管理者が **[承認]** または **[拒否]** を選択すると、要求の詳細が、監査ログ用の業務上の正当な理由を入力するフィールドと共に表示されます。

[Image: 要求者の理由、割り当ての種類、開始時刻、終了時刻、理由を含むロールの割り当て要求の承認のスクリーンショット。]

ロールの割り当てを更新する要求を承認する場合、リソース管理者は新しい開始日、終了日、割り当ての種類を入力する必要があります。

#### 管理者による更新

リソース管理者は、リソースの左側のナビゲーション メニューの **メンバー** タブから、期限切れのロールの割り当てを更新できます。 リソース管理者は、リソース ロールの [期限切れのロール] タブから **、期限切れの** ロールの割り当てを更新することもできます。

期限切れになったすべてのロールの割り当ての一覧を表示するには、[メンバー] 画面で、[期限切れのロール]選択します。

[Image: Azure リソースのスクリーンショット - 更新するリンクを含む期限切れのロールを一覧表示する [メンバー] ページ。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-roles"} -->
## Privileged Identity Management で管理できないロール - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-roles
- Summary: Microsoft Entra Privileged Identity Management (PIM) で管理できないロールについて説明します。

### 概要

Microsoft Entra ID の Privileged Identity Management (PIM) を使って、すべての [Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)とすべての [Azure ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)に対する Just-In-Time 割り当てを管理できます。 Azure ロールには、管理グループ、サブスクリプション、リソース グループ、リソースに関連付けられている組み込みロールとカスタム ロールが含まれます。 ただし、管理できないロールがいくつかあります。 この記事では、Privileged Identity Management で管理できないロールについて説明します。

### 従来のサブスクリプション管理者ロール

Privileged Identity Management では、次のクラシック サブスクリプション管理者ロールを管理することはできません。

- アカウント管理者
- サービス管理者
- 共同管理者

従来のサブスクリプション管理者ロールについて詳しくは、[Azure ロール、Microsoft Entra ロール、従来のサブスクリプション管理者ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/rbac-and-directory-admin-roles)に関する記事を参照してください。

### Microsoft 365 管理者ロールについて

PIM では、Exchange 管理者や SharePoint 管理者など、Microsoft Entra ロールと管理者ポータル エクスペリエンスのすべての Microsoft 365 ロールがサポートされますが、PIM は Exchange RBAC または SharePoint RBAC 内の特定のロールをサポートしていません。 これらの Microsoft 365 サービスの詳細については、[Microsoft 365 の管理者ロール](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/about-admin-roles)に関するページをご覧ください。

注意

Microsoft Entra 参加済みデバイスローカル管理者ロールのアクティブ化の遅延については、「[Microsoft Entra 参加済みデバイスでローカル管理者グループを管理する方法](https://learn.microsoft.com/ja-jp/entra/identity/devices/assign-local-admin#manage-the-microsoft-entra-joined-device-local-administrator-role)」を参照してください。

注意

PIM for Groups ではなく [Microsoft Entra ロールに PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user) を使用して、SharePoint、Exchange、または Microsoft Purview ポータルへの Just-In-Time アクセスを提供します。 詳細については、[グループの Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups#make-a-group-of-users-eligible-for-a-microsoft-entra-role)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-security-wizard"} -->
## Privileged Identity Management での Microsoft Entra ロールの検出と分析情報 (プレビュー) (以前のセキュリティ ウィザード) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-security-wizard
- Summary: 検出と分析情報 (以前のセキュリティ ウィザード) を使用すると、永続的な Microsoft Entra ロールの割り当てを Privileged Identity Management を使用した Just-In-Time 割り当てに変換できます。

### 概要

Microsoft Entra ID で Privileged Identity Management (PIM) を使用して組織内のロールの割り当てを管理する場合は、[ **検出と分析情報 (プレビュー)]** ページを使用して作業を開始できます。 この機能によって、組織内の特権ロールに割り当てられているユーザーと、PIM を使用して永続的なロールの割り当てを Just-In-Time 割り当てにすばやく変更する方法が示されます。 **探索と分析情報 (プレビュー)** では、永続的な特権ロールの割り当てを表示または変更できます。 これは分析ツールであり、アクション ツールです。

### 検出と洞察 (プレビュー)

組織で Privileged Identity Management の使用を開始する前に、すべてのロールの割り当てが永続になります。 ユーザーは特権を必要としない場合でも、常に割り当てられたロールに含まれます。 以前のセキュリティウィザードに代わる [Discovery and insights (preview)](検出と分析情報 (プレビュー)) には、特権ロールの一覧と、それらのロールに現在存在しているユーザーの数が表示されます。 1 人または複数のロールの割り当てに不慣れな場合、割り当てられたユーザーについて詳しく知るために、ロールの割り当てリストを表示できます。

✔️ Microsoft では、グローバル [管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) ロールが永続的に割り当てられている 2 つのクラウド専用緊急アクセス アカウントを組織に付与することをお勧めします。 このようなアカウントは高い特権を持っており、特定のユーザーには割り当てられません。 アカウントは、通常のアカウントを使用できない緊急時、または他のすべての管理者が誤ってロックアウトされてしまう"ブレークグラス"シナリオに限定されます。これらのアカウントは、[緊急アクセスアカウントの推奨事項](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)に従って作成する必要があります。

また、ユーザーに Microsoft アカウント (つまり、Skype、Outlook.com などの Microsoft サービスへのサインインに使用するアカウント) がある場合は、ロールの割り当ても永続的に維持してください。 ロールの割り当てをアクティブ化するために Microsoft アカウントを持つユーザーに多要素認証が必要な場合、ユーザーはロックアウトされます。

### [Discovery and insights (preview)](検出と分析情報 (プレビュー)) を開く

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**&gt;**Microsoft Entra ロール**&gt;**ディスカバリーと分析情報 (プレビュー)** にアクセスします。
3. ページを開くと、検出プロセスが開始され、関連するロールの割り当てが検索されます。

    [Image: Microsoft Entra ロールの検出と分析情報ページを示すスクリーンショット。]
4. [ **グローバル管理者の削減**] を選択します。

    [Image: [全体管理者の削減] アクションが選択された [検出と分析情報 (プレビュー)] を示すスクリーンショット。]
5. グローバル管理者ロールの割り当ての一覧を確認します。

    [Image: すべてのグローバル管理者を示す [ロール] ウィンドウを示すスクリーンショット。]
6. [ **次へ** ] を選択して、対象にするユーザーまたはグループ **を選択し** 、[対象にする] または **[割り当ての削除**] を選択します。

    [Image: ロールの対象にするメンバーを選択するオプションを含む、メンバーを対象ページに変換する方法を示すスクリーンショット。]
7. 必要に応じて、すべてのグローバル管理者が自分のアクセス権を確認する必要があります。

    [Image: [アクセス レビュー] セクションを示す [全体管理者] ページを示すスクリーンショット。]
8. これらの変更のいずれかを選択すると、Azure の通知が表示されます。
9. 他の特権ロールと**サービス プリンシパル ロールの**割り当てに対して上記の手順を繰り返すには、[**永続的なアクセスを排除**する] または [サービス プリンシパルの確認] を選択します。 サービス プリンシパルのロールの割り当てでは、ロールの割り当てのみを削除できます。

    [Image: 永続的なアクセスを排除し、サービス プリンシパルを確認するための追加の洞察オプションを示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-troubleshoot"} -->
## Privileged Identity Management で拒否されたリソース アクセスのトラブルシューティング - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-troubleshoot
- Summary: Microsoft Entra Privileged Identity Management (PIM) でロールに関するシステム エラーのトラブルシューティング方法を説明します。

### 概要

Microsoft Entra ID の Privileged Identity Management (PIM) で問題が発生している場合は、この記事に記載されている情報がこれらの問題の解決に役立ちます。

### Azure リソースへのアクセスが拒否されました

#### 問題

Azure リソースのアクティブな所有者またはユーザー アクセス管理者は、Privileged Identity Management 内で自分のリソースを見ることはできますが、資格のある割り当てを行ったり、リソース概要ページからロールの割り当ての一覧を表示したりするといったアクションを実行することはできません。 これらのアクションを実行すると、承認エラーが発生します。

#### 原因

この問題は、PIM サービス プリンシパルのユーザー アクセス管理者ロールが、誤ってサブスクリプションから削除された場合に発生する可能性があります。 Privileged Identity Management サービスが Azure リソースにアクセスするには、MS-PIM サービス プリンシパルに常に [ユーザー アクセス管理者ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#user-access-administrator) が割り当てられている必要があります。

#### 解決方法

サブスクリプション レベルで Privileged Identity Management サービス プリンシパル名 (MS-PIM) にユーザー アクセス管理者ロールを割り当てます。 この割り当てにより、Privileged Identity Management サービスは Azure リソースにアクセスできます。 要件に応じて、管理グループ レベルまたはサブスクリプション レベルでロールを割り当てます。 サービス プリンシパルの詳細については、「 [アプリケーションをロールに割り当てる」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-service-principal-portal#assign-a-role-to-the-application)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/privileged-identity-management-custom-extensions"} -->
## PIM ロールのアクティブ化用にカスタム拡張機能を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/privileged-identity-management-custom-extensions
- Summary: カスタム ビジネス ロジックをロールアクティブ化ワークフローに統合するために、Microsoft Entra Privileged Identity Management (PIM) でカスタム拡張機能を構成する方法について説明します。

Microsoft Entra Privileged Identity Management (PIM) のカスタム拡張機能を使用すると、組織はカスタム ビジネス ロジックをロールのアクティブ化プロセスに統合できます。 これらの拡張機能は、PIM がポリシー評価中に呼び出す REST API として実装されます。 カスタム拡張機能はアクティブ化要求を評価し、アクティブ化を許可するか拒否するかを示す決定を PIM に返します。

カスタム拡張機能を使用して以下を行います。

- 内部システムに対してチケット番号を検証します。
- 雇用状態やロールの適格性など、HR ベースのアクセス規則を適用します。
- コンプライアンス ワークフローまたは監査システムを統合します。
- ビジネス コンテキストに基づいて動的承認ロジックを適用します。
- 手動承認後、PIM が割り当てをプロビジョニングする前に、非同期検証を実行します。
- アクティブ化中に、コスト センターやプロジェクト コードなどの追加のビジネス コンテキストを収集します。

カスタム拡張機能では、グループの PIM、Microsoft Entra ロールの PIM、Azure リソースの PIM がサポートされます。

[Image: アクティブ化要求からポリシー評価、カスタム拡張機能 API、および外部サービスまでの PIM カスタム拡張機能アーキテクチャ フローを示す図。]

### ライセンス要件

PIM でカスタム拡張機能を使用するには、アクティブなMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイート ライセンスが必要です。 Microsoft Entra ID P2 だけでは、PIM カスタム拡張機能は含まれません。 詳細については、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。

### 前提条件

- 少なくとも **特権ロール管理者** ロールが割り当てられていること。
- HTTP POST 要求を受け入れ、PIM が想定する形式で評価応答を返す REST API エンドポイント。 API は任意の言語で構築でき、任意のプラットフォームでホストできます。
- PIM とカスタム拡張機能エンドポイント間の通信をセキュリティで保護するためのMicrosoft Entra ID アプリケーション登録。
- 操作に応じて必要な、次の委任された Microsoft Graph のアクセス許可:

    | Operation | 権限（最小特権） |
    | --- | --- |
    | カスタム拡張機能を作成または更新する | `PrivilegedAccess-CustomExt.ReadWrite.All` |
    | カスタム拡張機能を取得または一覧表示する | `PrivilegedAccess-CustomExt.Read.All` |

### カスタム拡張機能のしくみ

ユーザーがロールのアクティブ化要求を送信すると、PIM:

1. 要求に適用されるロール管理ポリシーを評価します。
2. カスタム拡張機能が該当するポリシー ステージ用に構成されている場合に、顧客がホストする REST エンドポイントを呼び出します。
3. 拡張機能がアクティブ化を評価するために必要な要求情報を送信します。
4. 拡張機能が顧客定義のビジネス ロジックを適用し、結果を返すのを待ちます。
5. 監査と追跡可能性のために操作を記録します。
6. 拡張機能の種類と返された結果に基づいて、要求を続行し、拒否し、自動承認し、または延期します。

### 手順 1 - カスタム拡張機能エンドポイントを構築する

PIM からの HTTP POST 要求を受け入れる REST API を構築します。 ロールのアクティブ化中、PIM は、アクティブ化を評価するために必要な情報を含む要求ペイロードをエンドポイントに送信します。 API は要求を評価し、アクティブ化を承認、自動承認、または拒否するかどうかを示す応答を返します。

PIM が送信する要求モデルは、リソースの種類 (Microsoft Entra グループ、Microsoft Entra ロール、またはリソースAzureによって異なります。 次のセクションでは、使用されているリソースの種類に基づく例を示します。

#### グループの PIM の要求モデル

グループの PIM の要求モデルでは、PIM は `privilegedAccessGroupAssignmentScheduleRequest` オブジェクトを送信します。 完全なスキーマについては、「 [assignmentScheduleRequest の作成](https://learn.microsoft.com/ja-jp/graph/api/privilegedaccessgroup-post-assignmentschedulerequests)」を参照してください。

```json
{
  "@odata.type": "#microsoft.graph.privilegedAccessGroupAssignmentScheduleRequest",
  "id": "String (identifier)",
  "status": "String",
  "action": "String",
  "justification": "String",
  "principalId": "String",
  "accessId": "String",
  "groupId": "String",
  "scheduleInfo": {
    "@odata.type": "microsoft.graph.requestSchedule"
  },
  "ticketInfo": {
    "@odata.type": "microsoft.graph.ticketInfo"
  }
}
```

#### Microsoft Entra ロール向け PIM の申請モデル

Microsoft Entra ロールの PIM の要求モデルでは、PIM は `unifiedRoleAssignmentScheduleRequest` オブジェクトを送信します。 完全なスキーマについては、「 [roleAssignmentScheduleRequests の作成](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-post-roleassignmentschedulerequests)」を参照してください。

```json
{
  "@odata.type": "#microsoft.graph.unifiedRoleAssignmentScheduleRequest",
  "id": "String (identifier)",
  "status": "String",
  "action": "String",
  "principalId": "String",
  "roleDefinitionId": "String",
  "directoryScopeId": "String",
  "justification": "String",
  "scheduleInfo": {
    "@odata.type": "microsoft.graph.requestSchedule"
  },
  "ticketInfo": {
    "@odata.type": "microsoft.graph.ticketInfo"
  }
}
```

#### Azure リソースの PIM の要求モデル

AZURE リソースの PIM の要求モデルでは、PIM はロール割り当てスケジュール要求オブジェクトを送信します。 完全なスキーマについては、「 [ロールの割り当てスケジュール要求 - 作成」](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-assignment-schedule-requests/create)を参照してください。

```json
{
  "properties": {
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "principalType": "User",
    "requestType": "SelfActivate",
    "roleDefinitionId": "/subscriptions/{subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/{roleDefinitionId}",
    "scope": "/subscriptions/{subscriptionId}",
    "justification": "String",
    "scheduleInfo": {
      "startDateTime": "2020-09-09T21:35:27.91Z",
      "expiration": {
        "type": "AfterDuration",
        "duration": "PT8H"
      }
    },
    "ticketInfo": {
      "ticketNumber": "String",
      "ticketSystem": "String"
    }
  }
}
```

#### 応答モデル

カスタム拡張機能は、アクティブ化要求を評価した後、評価結果とサポートの詳細を含む PIM への応答を返す必要があります。

| フィールド | タイプ | Description |
| --- | --- | --- |
| `evaluationId` | String | 評価用のカスタム拡張機能によって生成される一意の識別子。 この値は、追跡可能性のために PIM 監査に記録されます。 |
| `evaluationOutcome` | String | 評価の結果。 事前承認延長機能では、`Approved`、`AutoApproved`、および`Denied` がサポートされます。 承認後拡張機能では、`approved`、`denied`、および`deferred`がサポートされます。 |
| `reason` | List&lt;String&gt; | 評価結果を説明するメッセージ。 これらのメッセージは、要求が拒否されたときに UI に表示されます。 |

次の例は、各結果の有効な応答ペイロードを示しています。

**承認済み**: すべての検証チェックに合格し、通常の PIM ワークフローに従ってアクティベーションが進められます:

```json
{
  "evaluationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
  "evaluationOutcome": "Approved",
  "reason": ["Valid request"]
}
```

**AutoApproved**: 要求は自動承認の条件を満たし、アクティブ化は手動の PIM 承認を必要とせずに続行されます。

```json
{
  "evaluationId": "bbbb1111-cc22-3333-44dd-555555eeeeee",
  "evaluationOutcome": "AutoApproved",
  "reason": ["High severity incident for on-call engineer, bypass manual approval"]
}
```

**拒否**: 1 つ以上の検証チェックが失敗し、PIM によってアクティブ化がブロックされます。

```json
{
  "evaluationId": "cccc2222-dd33-4444-55ee-666666ffffff",
  "evaluationOutcome": "Denied",
  "reason": ["Requestor has not cleared Cloud Screening"]
}
```

**遅延**: 承認後の延長には、決定を下すためにより多くの時間が必要です。 PIM は、拡張機能が `/updateRequest`を呼び出すまで要求を一時停止します。

```json
{
  "evaluationId": "dddd3333-ee44-5555-66ff-777777aaaaaa",
  "evaluationOutcome": "deferred",
  "reason": ["Waiting for the change advisory board decision"]
}
```

### 手順 2 - Microsoft Entra IDを使用してカスタム拡張機能サービスをセキュリティで保護する

Microsoft Entra ID アプリケーションを登録し、トークン検証を構成することで、PIM とカスタム拡張機能 REST API 間の通信をセキュリティで保護します。

#### 手順 2.A - カスタム拡張機能サービスのMicrosoft Entra ID アプリケーションを登録する

カスタム拡張機能サービスは、Microsoft Entra ID アプリケーションによってサポートされている必要があります。 PIM では、このアプリ登録を使用してカスタム拡張機能エンドポイントに対する認証を行い、API のアクセス トークンを要求します。 Microsoft Entra ID アプリケーションを登録するには、次の手順に従います。

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. **Identity**&gt;**アプリケーション**&gt;**アプリの登録** に移動します。
3. **新規登録**を選択します。
4. わかりやすいアプリケーション名 (例: `Contoso PIM Custom Extension API`) を入力します。
5. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。
6. このサービス間の登録には、リダイレクト URI は必要ありません。
7. **登録**を選択します。

##### アプリケーション ID URI を構成する

アプリが作成されたら、アプリケーション ID URI を構成します。 アプリケーション ID URI のホスト名は、カスタム拡張機能エンドポイント URL のホスト名と一致する必要があります。

1. アプリの登録を開き、[ **API の公開]** に移動します。
2. [**アプリケーション ID URI**] の横にある **[設定**] を選択します。
3. API を表す値を入力します。 URI は、アプリ登録のアプリケーション (クライアント) ID で終わる必要があります。 たとえば、カスタム拡張機能エンドポイントが `https://api.contoso.com/webhooks/entra-role-assignments` で、アプリケーション (クライアント) ID が `00001111-aaaa-2222-bbbb-3333cccc4444` の場合、アプリケーション ID URI を次のように設定します: `api://api.contoso.com/00001111-aaaa-2222-bbbb-3333cccc4444`
4. **保存**を選びます。 [Image: PIM カスタム拡張機能 API を保護するアプリ登録のスクリーンショット。]

アプリケーション ID URI を保存します。 PIM でカスタム拡張機能を構成するときに、この値を `resourceId` として指定します。

#### 手順 2.B - カスタム拡張機能への要求が PIM から送信されていることを確認する

PIM は、カスタム拡張機能 REST API を呼び出すと、Microsoft Entra IDによって発行されたベアラー トークンを含む HTTP Authorization ヘッダーを送信します。 API に次のトークン検証チェックを実装します。

- **アプリケーション要求の呼び出し** - `appid` 要求 (V1 トークンの場合) または `azp` 要求 (V2 トークンの場合) に `00001111-aaaa-2222-bbbb-3333cccc4444`値が含まれていることを検証します。 この値は、呼び出し元としてMicrosoft Entra Privileged Identity Managementを識別します。
- **audience クレーム** - `aud` クレームに、アプリ登録用に構成したアプリケーション ID URI が含まれていることを検証します。
- **発行者のクレーム** - `iss` のクレームに、ご利用のテナント用の Microsoft Entra 発行者 URL (`https://login.microsoftonline.com/{tenantId}/v2.0`) が含まれていることを確認してください

### 手順 3 - PIM にカスタム拡張機能をオンボードする

PIM がロールのアクティブ化要求中にエンドポイントを呼び出すことができるように、テナントにカスタム拡張機能を作成します。 拡張機能を作成するときは、エンドポイント PIM 呼び出し、そのエンドポイントのセキュリティ保護に使用されるMicrosoft Entra ID リソース、および拡張機能が適用される PIM リソースの種類を定義します。

#### 委任されたMicrosoft Graphアクセス許可が必要です

`PrivilegedAccess-CustomExt.ReadWrite.All`を使用して、カスタム拡張機能を作成または更新します。 `PrivilegedAccess-CustomExt.Read.All`を使用して、カスタム拡張機能の読み取りまたは一覧表示を行います。

#### Microsoft Graphを使用してカスタム拡張機能を作成する

カスタム拡張機能を作成するために、MICROSOFT Graph API `beta` エンドポイントに POST 要求を送信します。

```http
POST https://graph.microsoft.com/beta/identityGovernance/privilegedAccess/customExtensions
Content-Type: application/json
```

次の例では、グループの PIM 用のカスタム拡張機能を作成します。

```json
{
  "@odata.type": "#microsoft.graph.roleManagementCustomCalloutExtension",
  "displayName": "Role Assignment Ticket Validation",
  "description": "Validates ticket info provided by requestor against ServiceNow",
  "type": "postApproval",
  "endpointConfiguration": {
    "@odata.type": "#microsoft.graph.httpRequestEndpoint",
    "targetUrl": "https://api.contoso.com/webhooks/entra-role-assignments"
  },
  "clientConfiguration": {
    "@odata.type": "#microsoft.graph.customExtensionClientConfiguration",
    "timeoutInMilliseconds": 10000,
    "maximumRetries": 3
  },
  "authenticationConfiguration": {
    "@odata.type": "#microsoft.graph.azureAdTokenAuthentication",
    "resourceId": "api://api.contoso.com/a0a0a0a0-bbbb-cccc-dddd-e1e1e1e1e1e1"
  },
  "resourceType": "entraGroups",
  "customAttributes": [
    "costCenter",
    "projectCode"
  ]
}
```

Note

そのコード スニペットのリソース ID には、使用する独自の ID を入力します。

次の表では、カスタム拡張 API モデルのキー フィールドについて説明します。

| フィールド | タイプ | Description |
| --- | --- | --- |
| `id` | String | カスタム拡張機能に割り当てられた一意の識別子。 |
| `displayName` | String | 管理エクスペリエンスに表示されるカスタム拡張機能のフレンドリ名。 |
| `description` | String | カスタム拡張機能の機能の説明。 |
| `type` | String | PIM が拡張機能を呼び出す段階。 有効値は `preApproval` または `postApproval` です。 |
| `endpointConfiguration` | Object | PIM が呼び出す HTTP エンドポイントの構成。 |
| `endpointConfiguration.@odata.type` | String | エンドポイント構成の種類。 `#microsoft.graph.httpRequestEndpoint` を使用してください。 |
| `endpointConfiguration.targetUrl` | String | カスタム拡張機能呼び出しを受信する HTTPS エンドポイント。 |
| `clientConfiguration` | Object | エンドポイントへの呼び出しのタイムアウトと再試行の構成。 |
| `clientConfiguration.@odata.type` | String | クライアント構成の種類。 `#microsoft.graph.customExtensionClientConfiguration` を使用してください。 |
| `clientConfiguration.timeoutInMilliseconds` | Integer | PIM がエンドポイントの応答を待機する最大時間。 |
| `clientConfiguration.maximumRetries` | Integer | 呼び出しが失敗した場合の再試行の最大数。 |
| `authenticationConfiguration` | Object | エンドポイントの Microsoft Entra 認証構成。 |
| `authenticationConfiguration.@odata.type` | String | 認証構成の種類。 `#microsoft.graph.azureAdTokenAuthentication` を使用してください。 |
| `authenticationConfiguration.resourceId` | String | エンドポイントをセキュリティで保護するMicrosoft Entra アプリのアプリケーション ID URI。 |
| `resourceType` | String | 拡張機能が適用される PIM プロバイダーを識別します。 |
| `customAttributes` | 文字列コレクション | ロールのアクティブ化中に追加情報を収集し、拡張機能要求に含めるオプションの属性名。 |

応答が成功すると、作成されたカスタム拡張オブジェクトを含む HTTP `201 Created` 状態コードが返されます。

#### UI のウォークスルー

Microsoft Entra 管理センターを使用してカスタム拡張機能を作成することもできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **Identity governance**&gt;**Privileged Identity Management**&gt;**Custom Extensions** に移動します。
3. [ **カスタム拡張機能の作成] を選択します**。
4. [ **基本** ] タブで、名前と説明を入力し、リソースの種類を選択します。
5. カスタム拡張機能の種類として、**事前承認** または **承認後** を選択します。 postapproval 拡張機能は、手動承認の後、PIM が割り当てをプロビジョニングする直前に実行されます。

    [Image: 新しい PIM カスタム拡張機能の [基本] タブのスクリーンショット。事前承認拡張機能と事後承認拡張機能の種類が含まれます。]
6. [ **エンドポイントの構成** ] タブで、カスタム拡張機能エンドポイントのターゲット URL、タイムアウト、および最大再試行回数を入力します。

    [Image: PIM カスタム拡張機能のエンドポイント構成のスクリーンショット。]
7. [ **API 認証** ] タブで、カスタム拡張機能エンドポイントをセキュリティで保護するアプリケーション登録を選択します。

    [Image: PIM カスタム拡張機能の API 認証構成のスクリーンショット。]
8. [ **カスタム属性** ] タブで、アクティブ化時にユーザーが入力する必要がある追加の属性の名前を追加します。 詳細については、「 カスタム属性」を参照してください。

    [Image: PIM カスタム拡張機能のカスタム属性構成のスクリーンショット。]
9. [ **確認と作成** ] タブで、構成を確認し、[ **作成**] を選択します。

    [Image: 新しい PIM カスタム拡張機能のレビュー ページのスクリーンショット。]

カスタム拡張機能が作成されると、 **カスタム拡張機能** の一覧に表示されます。

[Image: 作成後にPrivileged Identity Managementで使用できるカスタム拡張機能の一覧。]

### 手順 4 - カスタム拡張機能を PIM ロール設定にリンクする

カスタム拡張機能を導入したら、アクティブ化時に PIM がその拡張機能を呼び出す必要がある各ロールのロール設定に関連付けます。 グループのロール設定を更新するには、そのグループの所有者ロールが必要です。

#### グループロール設定の PIM へのリンク

カスタム拡張機能をグループ ロールにリンクするには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Identity governance**&gt;**Privileged Identity Management** に移動します。
3. **[グループ] を選択します**。
4. ターゲット グループを選択し、ロール管理エクスペリエンスを開きます。
5. [ **設定] を** 選択して、グループで使用可能なロールを表示します。

    [Image: グループ ロールの設定のスクリーンショット。]
6. **所有者**や**メンバー**など、構成するロールを選択し、ロールの設定を開きます。
7. **[編集]** を選択します。
8. **有効化するには事前承認済みのカスタム拡張機能を要求**または**有効化するには事後承認済みのカスタム拡張機能を要求**を選択します。
9. このロールにリンクするカスタム拡張機能を選択します。
10. 拡張機能を呼び出し、拒否または呼び出しの失敗を強制せずに結果を記録するには、 **監査モード**を有効にします。

    [Image: 事前承認のカスタム拡張機能が選択されているグループ ロール設定のスクリーンショット。]
11. [ **保存] を** 選択して、更新されたロール設定を適用します。

保存すると、ロール設定の詳細ページで、カスタム拡張機能がリンクされていることを確認します。

[Image: カスタム拡張機能のロール設定の詳細のスクリーンショット。]

同様のプロセスに従って、カスタム拡張機能をAzureリソース ロールとMicrosoft Entra ディレクトリ ロールにリンクできます。

### 手順 5 - ロールのアクティブ化フローを確認する

構成が完了したら、ロールをアクティブ化し、PIM が API に要求を送信し、決定を強制することを確認することで、カスタム拡張機能が期待どおりに動作することを確認します。

1. ロールの対象となるユーザーとして [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Privileged Identity Management** に移動し、カスタム拡張機能が構成されているロールをアクティブにします。
3. 必要な根拠、チケット情報、およびカスタム属性を指定します。

    [Image: チケット情報とカスタム属性を使用してロールをアクティブ化するスクリーンショット。]
4. アクティブ化要求を送信します。
5. API エンドポイントが PIM から POST 要求を受信することを確認します。
6. PIM がカスタム拡張機能によって返される決定を強制していることを確認します。

    - **承認済み**: アクティブ化は、他の承認手順を含め、通常の PIM ワークフローを通じて続行されます。
    - **AutoApproved**: アクティブ化は、手動の PIM 承認を必要とせずに続行されます。
    - **拒否**: アクティブ化はブロックされ、API 応答に含まれる理由メッセージが PIM UI に表示されます。

    次の例は、チケット情報を検証したカスタム拡張機能によって拒否されたアクティブ化を示しています。

    [Image: カスタム拡張機能がチケット番号を拒否したため、PIM のアクティブ化が拒否されたことを示すスクリーンショット。]

### 承認前および承認後の延長

承認前および承認後の拡張機能はブロッキングゲートですが、アクティブ化ワークフローの異なるポイントで実行されます。

| 能力 | `preApproval` | `postApproval` |
| --- | --- | --- |
| 実行箇所 | 手動承認前 | 手動承認後、割り当てのプロビジョニングの直前 |
| サポート対象の結果 | `Approved`、`Denied`、`AutoApproved` | `approved`、`denied`、`deferred` |
| 手動承認をスキップする | はい、`AutoApproved` を使用します | いいえ、手動承認は既に完了しています |
| 遅延評価 | No | はい、`/updateRequest`を通じて可能です。 |
| ブロック | 手動による承認とプロビジョニング | 割り当てのプロビジョニング |
| 一般的なシナリオ | コンプライアンスの事前審査、リスク評価、早期拒否、条件付き自動承認 | IT サービス管理の検証、セキュリティ スキャン、外部承認、非同期処理 |

PIM 承認者が申請を確認する前に、事前承認延長機能を使用して申請を評価します。 組み込みの PIM 承認ステージの後、PIM が割り当てをプロビジョニングする前にカスタム ロジックを実行する必要がある場合は、postapproval 拡張機能を使用します。

Note

承認後の延長機能は、ロールのアクティブ化後に実行されません。 手動承認後、ロールの割り当てがプロビジョニングされる前に実行されます。

#### 各拡張機能タイプの使い分け

事前承認延長機能を使用して、次の操作を行います:

- 人間の承認者が要求を確認する前に、コンプライアンスまたはリスク チェックを実行します。
- 定義された条件を満たすリスクの低い要求を自動承認します。
- 外部データに基づいて要求を早期に拒否します。
- 明確に有効または無効な要求をフィルター処理することで、承認者のワークロードを減らします。

承認後延長機能を使用して、次の処理を行います。

- PIM 承認後に別のカスタム承認ワークフローを実行します。
- アクセスを付与する前に、IT サービス管理チケットを確認してください。
- セキュリティ スキャンまたはその他の実行時間の長いプロセスを実行します。
- 決定を延期し、最終的な結果で後で PIM を実行します。

#### 承認後の遅延評価を完了する

事後承認延長機能は、決定に時間が必要な場合に `deferred` を返すことができます。 PIM は要求を `PostApprovalExtensionPendingEvaluation` 状態にし、ロールの割り当てをプロビジョニングしません。 非同期プロセスが完了すると、拡張機能は元のアクティブ化要求に対して `/updateRequest` を呼び出し、最終的な `approved` または `denied` の決定を渡します。

拡張機能は、拡張機能用に構成されたのと同じMicrosoft Entraアプリ登録を使用して、コールバック API に対して認証する必要があります。 PIM は、呼び出し元のアプリケーション ID が登録済みアプリケーションと一致することを確認します。 コールバックは再び `deferred` を返すことはできません。

遅延フローは次のように動作します。

1. PIM は、手動承認後に承認後延長機能を呼び出します。
2. 拡張機能は、より多くの時間を必要とするため、 `deferred` を返します。
3. PIM は要求を `PostApprovalExtensionPendingEvaluation` に送信します。
4. 拡張機能は、非同期で行われる検証または承認のプロセスを完了します。
5. 拡張機能は、プロバイダー固有の `/updateRequest` エンドポイントを `approved` または `denied`で呼び出します。
6. PIM はコールバックを検証し、割り当てをプロビジョニングまたは拒否します。

##### Microsoft Entra ロール

以下を使用してください。

```http
POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignmentScheduleRequests/{requestId}/updateRequest
Content-Type: application/json
```

```json
{
  "evaluationOutcome": "approved",
  "evaluationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
  "reason": "The external compliance system approved the request."
}
```

##### グループ向け PIM

以下を使用してください。

```http
POST https://graph.microsoft.com/beta/identityGovernance/privilegedAccess/group/assignmentScheduleRequests/{requestId}/updateRequest
Content-Type: application/json
```

```json
{
  "evaluationOutcome": "denied",
  "evaluationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
  "reason": "The external compliance system denied the request."
}
```

##### Azureのリソース

以下を使用してください。

```http
POST https://management.azure.com/{scope}/providers/Microsoft.Authorization/roleAssignmentScheduleRequests/{requestId}/updateRequest?api-version=2020-10-01
Content-Type: application/json
```

```json
{
  "evaluationOutcome": "denied",
  "evaluationId": "aaaa0000-bb11-2222-33cc-444444dddddd",
  "reason": [
    "The change advisory board rejected ticket CHANGE-9921."
  ]
}
```

##### コールバック エンドポイントの概要

| Provider | エンドポイント |
| --- | --- |
| Microsoft Entra ロール | `POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignmentScheduleRequests/{requestId}/updateRequest` |
| グループ向け PIM | `POST https://graph.microsoft.com/beta/identityGovernance/privilegedAccess/group/assignmentScheduleRequests/{requestId}/updateRequest` |
| Azureのリソース | `POST https://management.azure.com/{scope}/providers/Microsoft.Authorization/roleAssignmentScheduleRequests/{requestId}/updateRequest?api-version=2020-10-01` |

コールバック要求本文では、次のプロパティがサポートされています。

| Property | Required | Description |
| --- | --- | --- |
| `evaluationOutcome` | Yes | 最終的な結果。 `approved`または`denied`を使用します；コールバックは`deferred`を返すことはできません。 |
| `evaluationId` | Yes | 元の拡張機能の応答の相関 ID |
| `reason` | No | 決定の理由（人が読める形式） Azure Resource Managerは文字列コレクションを受け入れます。Microsoft Graphは文字列を受け入れます。 |
| `scheduleInfo` | No | Microsoft Graph のみ。 承認済みリクエストのオプションの更新済みアクティブ化スケジュール。 |

返された HTTP 状態に基づいてコールバックの失敗を処理します。

| HTTP 状態 | 原因 |
| --- | --- |
| `400 Bad Request` | 要求がコールバックを待機していないか、コールバックの結果が `approved` または `denied`ではありません。 |
| `401 Unauthorized` | 呼び出し元のアプリケーションが、カスタム拡張機能に登録されているアプリと一致しません。 |
| `404 Not Found` | 要求 ID が存在しません。 |

### カスタム属性

カスタム属性は、アクティブ化中に追加のキーと値のコンテキストを収集し、拡張要求に含めます。 コスト センター、プロジェクト コード、業務上の正当な理由カテゴリ、外部システムの識別子など、標準要求の一部ではない情報が拡張機能に必要な場合は、カスタム属性を使用します。

拡張機能を作成するときに属性名を追加します。 アクティブ化中に、ユーザーは対応する値を入力します。 PIM は、プロバイダー固有の形式で値を送信します。

#### Azureのリソース

Azure リソース ロールの場合、PIM は`customAttributes`配列を送信します。

```json
{
  "customAttributes": [
    {
      "attributeName": "costCenter",
      "attributeValue": "CC-4521"
    },
    {
      "attributeName": "projectCode",
      "attributeValue": "PROJ-ALPHA"
    }
  ]
}
```

#### Microsoft Entra ロール

Microsoft Entra ロールの場合、PIM は JSON でエンコードされた`customData`文字列を送信します。

```json
{
  "customData": "{\"costCenter\":\"CC-4521\",\"projectCode\":\"PROJ-ALPHA\"}"
}
```

#### グループ向け PIM

グループの PIM の場合、PIM は JSON でエンコードされた `customData` 文字列も送信します。

```json
{
  "customData": "{\"costCenter\":\"CC-4521\",\"approverGroup\":\"finance-approvers\"}"
}
```

| Provider | フィールド | Format |
| --- | --- | --- |
| Azureのリソース | `customAttributes` | `attributeName`オブジェクトと`attributeValue` オブジェクトの配列。 |
| Microsoft Entra ロール | `customData` | JSON でエンコードされた文字列。 |
| グループ向け PIM | `customData` | JSON でエンコードされた文字列。 |

クエリ、ワークフロー、またはアクセス判定で使用する前に、API のカスタム属性の名前と値を検証します。

### クイック リファレンス

#### 拡張型の意思決定マトリックス

| Scenario | `preApproval` | `postApproval` |
| --- | --- | --- |
| 承認者による承認前のコンプライアンス チェック | 最適 | 適用なし |
| リスクの低いリクエストを自動承認する | 最適 | サポートしていません |
| 外部データに基づいてブロックする | Supported | Supported |
| PIM 承認後のカスタム承認 | 適用なし | 最適 |
| コールバックを使用した非同期処理 | サポートしていません | 最適 |
| プロビジョニング前のセキュリティ スキャン | 適用なし | 最適 |

#### 評価結果のクイック リファレンス

| 結果 | `preApproval`効果 | `postApproval`効果 | コールバック効果 |
| --- | --- | --- | --- |
| `Approved` / `approved` | 手動承認に進みます。 | プロビジョニングを続行します。 | 保留中の要求を解決し、ロールをプロビジョニングします。 |
| `Denied` / `denied` | 要求を拒否します。 | 要求を拒否します。 | 保留中の要求を解決し、拒否します。 |
| `deferred` | サポートされていません。 | 一時停止して `/updateRequest` を待機します。 | サポートされていません。コールバックは再度遅延実行することはできません。 |
| `AutoApproved` | 手動承認をスキップします。 | サポートされていません。 | サポートされていません。 |

#### Postapproval 要求の状態遷移

次の表は、承認後の評価結果とコールバックの決定に基づいて要求の状態がどのように遷移するかを示しています。

| 段階 | 結果 | 新しいステータス | 次のステップ |
| --- | --- | --- | --- |
| 承認後延長 | `approved` | 許可済み | PIM は割り当てを設定します。 |
| 承認後延長 | `denied` | 拒否する | 要求は終了します。 |
| 承認後延長 | `deferred` | `PostApprovalExtensionPendingEvaluation` | PIM は `/updateRequest`を待っています。 |
| コールバック | `approved` | `PostApprovalExtensionAdminApproved` | PIM は割り当てを設定します。 |
| コールバック | `denied` | `PostApprovalExtensionAdminDenied` | 要求は終了します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/reconciliation-overview"} -->
## 調整の概要 - Microsoft Entra ID ガバナンス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/reconciliation-overview
- Summary: Microsoft Entra ID ガバナンスの調整によって、アクセスドリフトの可視性、適用、および修復がどのように提供されるかについて説明します。

調整は、アプリケーション、グループ、およびディレクトリへのアクセスをガバナンス ポリシーに合わせて維持するのに役立つ ID ガバナンス機能です。

Microsoft Entra ID ガバナンスでは、[アクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define)は、アクセス パッケージとエンタイトルメント管理の割り当てを通じてリソースにアクセスする必要があるユーザーを定義します。 管理者がユーザーをグループに直接割り当てたり、アプリケーション所有者がローカル アカウントを作成したり、スクリプトでディレクトリのアクセス許可を変更したりすると、これらのポリシーの外部で変更が発生する可能性があります。 照合により、管理者はアクセスの整合性が取れていない箇所を把握し、強制適用が可能な場合はドリフトを防止し、アクセスを再びガバナンス下に置く方法を判断できます。

### アクセスのドリフト

アクセス ドリフトは、管理されたアクセス ポリシーと実際のリソース割り当ての間の相違です。 時間の経過と同時に、管理されていない変更によって、ユーザーが不要になったアクセス権を保持したり、ポリシー承認なしでアクセス許可を持ったりするギャップが生じる可能性があります。

通常、アクセス ドリフトは次のパターンによって発生します。

- **アンマネージド リソースの割り当て**: ユーザーは、関連付けられたアクセス パッケージの割り当てまたは承認プロセスなしで、グループまたはエンタープライズ アプリケーションに直接追加されます。
- **リソースの割り当てがない**: ユーザーはアクティブなアクセス パッケージの割り当てを持っていますが、対応するグループ メンバーシップまたはアプリケーションの割り当てが削除されたか、適用に失敗しました。
- **孤立アカウントとローカル アカウント**: ターゲット アプリケーションまたはディレクトリにアカウントが存在し、Microsoft Entra IDに対応する ID または割り当てがありません。

未対応の誤差により、ガバナンス制御が損なわれ、コンプライアンス監査が複雑になり、組織のリソース全体のセキュリティ リスクが高まる可能性があります。

### 調整機能

調整機能を使用すると、2 つの質問に答えるのに役立ちます。アクセスが調整外である場所と、アクセスをアラインメントに戻す方法です。

- **可視性** 機能は、ガバナンス ポリシーと一致しないアクセスを検出して監視するのに役立ちます。
- **強制と修復** の機能は、未承認の変更を防いだり、発生後の誤差を修正したりして、アクセスを調整し続けるのに役立ちます。

これらのカテゴリは常にシーケンシャルとは限りません。適切なアプローチは、組織やリソースによって異なる場合があります。 組織では、可視性を使用して、多くのリソース間の既存のドリフトを把握し、適用を使用して機密性の高いリソースのドリフトを防ぎ、ソースでドリフトを防ぐことができない場合は修復を使用できます。

### 可視化機能

可視性機能は、実際のアクセスが管理されたアクセスと一致しない場所を示します。 可視性機能を使用して、アンマネージド アクセス、不足している割り当て、ガバナンス ポリシーとリソースの状態間の誤差を見つけます。

#### ターゲット アプリケーションでのアカウント検出

アカウント検出では、ターゲット アプリケーションが評価され、Microsoft Entra IDプロビジョニングの前または外部で作成された既存のユーザー アカウントが検索されます。 検出プロセスはターゲット システムをスキャンし、アカウントを次の 3 つのカテゴリに分類します。

- **ローカル アカウント**: Microsoft Entra IDで一致する ID を持たないターゲット アプリケーション内のアカウント。
- **未割り当てユーザー**: 現在アプリケーションに割り当てられていないMicrosoft Entra ID ユーザーと一致するアカウント。
- **割り当てられたユーザー**: プロビジョニング サービスによって割り当てられ、管理されているMicrosoft Entra ID ユーザーと一致するアカウント。

検出されたアカウントを分類すると、管理者は管理されていないアカウントをガバナンス ワークフローにオンボードしたり、古いアクセスを削除したりできます。 アカウント検出の構成の詳細については、アカウント検出を使用 [したターゲット アプリケーションでの ID の検出に関する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery)ページを参照してください。

#### アクセス パッケージのドリフトの検出

アクセス パッケージの誤差検出では、ディレクトリ オブジェクトの現在の状態に対してエンタイトルメント管理ポリシーが評価されます。 このレポートでは、次のようなグループとエンタープライズ アプリケーション間の不一致が示されます。

- 対応するアクセス パッケージの割り当てがないメンバーを含む Microsoft Entra グループ
- 対応するアクセス パッケージの割り当てがないアプリケーション ロールが割り当てられているアプリケーション。
- 想定されるグループ メンバーシップまたはアプリケーションの割り当てが見つからないアクティブなアクセス パッケージの割り当て。

管理者は、Microsoft Entra 管理センターの誤差の概要を確認したり、テナント全体の分析のために詳細なレポートをエクスポートしたりできます。 誤差レポートを確認する方法については、「 [エンタイトルメント管理でレポートとログを表示](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reports#view-access-package-drift)する」を参照してください。

### 強制と修復の機能

適用と修復の機能は、実際のアクセスをガバナンス ポリシーに合わせて維持するのに役立ちます。 これらの機能は、次の 2 つの方法で機能します。

- ドリフトが発生する前に、**予防的な実施**によって未承認の変更がブロックまたは監査されます。
- **修正修復** は、直接防止が利用できないシステムでドリフトが検出された後に、管理されたアクセスを復元するのに役立ちます。

#### Active Directory グループの強制適用

Active Directory グループの適用により、Microsoft Entra Cloud Sync を介して同期されたオンプレミス グループの予防的調整が提供されます。変更が発生した後にドリフトを検出する代わりに、グループの強制によって、ドメイン コントローラー レベルでの書き込み操作が制限されます。

グループの強制適用が設定されている場合:

- Active Directory ドメイン コントローラーは、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) の書き込み操作をポリシー セキュリティ識別子 (SID) に対して検証します。
- マークされたグループに対する未承認の変更は、強制モードでブロックされるか、監査モードでログに記録されます。
- 指定されたグループへの変更は、Microsoft Entra プロビジョニング サービスから行う必要があります。

直接変更を防止することで、保護されたオンプレミス グループのずれを防止できます。 構成要件については、「[Microsoft Entra Cloud Sync でActive Directoryグループの適用を構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-ad-group-enforcement)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/reprocess-workflow"} -->
## ライフサイクル ワークフローを使用してワークフロー実行を再処理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/reprocess-workflow
- Summary: この記事では、ライフサイクル ワークフローを使用してワークフロー実行を再処理する方法について説明します

ワークフローの再処理は、ライフサイクル ワークフローを使用して作成されたワークフローを再度実行して、ワークフローが意図したとおりに動作することを保証する機能です。 これは、何らかの理由で失敗した実行を処理する場合に便利です。 この記事では、Microsoft Entra 管理センターを使用してワークフローを再処理する手順について説明します。これにより、ユーザーまたは特定の実行のワークフロー実行をすばやく効率的に管理できます。

### Microsoft Entra 管理センターを使用してワークフローを再処理する

Microsoft Entra 管理センターを使用してワークフローを再処理するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. ワークフロー一覧画面で、再処理するワークフローを選択します。
4. ワークフローの概要ページで、[ **ワークフロー履歴**] を選択します。
5. ワークフロー履歴画面で、[ **ユーザー** ] タブが自動的に開き、ワークフローによって処理されたユーザーの一覧が表示されます。
6. ユーザーのワークフローを再処理するには、ワークフローを再処理するユーザーを選択し、[ **再処理**] を選択します。 [Image: ワークフローの再処理のスクリーンショット。]

    注

    一度に最大 10 人のユーザーを再処理できます。
7. 実行に基づいてワークフローを再処理する場合は、[ **実行** ] タブを選択します。
8. [ **実行** ] タブには、ワークフロー実行の完全な一覧が表示されます。 再処理する実行を選択し、[ **再処理**] を選択します。

    注

    一度に再処理できる実行は 1 つだけです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/review-recommendations-access-reviews"} -->
## アクセス レビューのためのレビューの推奨事項 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews
- Summary: Microsoft Entra アクセス レビューで、レビューの推奨事項を使ってグループ メンバーのアクセスをレビューする方法について説明します。

ユーザーのアクセスをレビューし、アクセス レビューを実行する意思決定者は、システム ベースの推奨事項を使用して、それらのアクセスを続行するか、またはそのリソースへのアクセスを拒否するかどうかの決定に役立てることができます。 レビューの推奨事項を使用する方法の詳細については、[意思決定ヘルパーの有効化](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#next-settings)に関するページを参照してください。

### 前提条件

ユーザーからグループへの所属に関する推奨事項を使用してレビューを作成するには、Microsoft Entra ID ガバナンス ライセンスが必要です。

詳細については、「[License requirements ライセンスの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview#license-requirements)」を参照してください。

### 非アクティブなユーザーに関する推奨事項

ユーザーが過去 30 日以内にテナントにサインインしていない場合、そのユーザーは "非アクティブ" と見なされます。 この動作は、アプリケーションの割り当てのレビュー用に調整されます。これにより、テナント全体ではなく、アプリ内の各ユーザーの最後のアクティビティが確認されます。 アクセス レビューで非アクティブなユーザーの推奨事項が有効になっている場合、レビューが開始されると各ユーザーの最後のサインイン日が評価され、30 日以内にサインインしていないユーザーには拒否の推奨アクションが与えられます。 さらに、これらの意思決定ヘルパーが有効になっている場合、レビュー担当者は、レビュー対象のすべてのユーザーの最後のサインイン日付を確認できます。 このサインイン日付と結果として得られるレコメンデーションはレビューが開始されたときに決定され、レビューの進行中は更新されません。

### ユーザー対グループの所属

より簡単で正確なレビュー エクスペリエンスにより、IT 管理者とレビュー担当者は情報に基づいてより多くの意思決定を行うことができます。 この Machine Learning ベースのレコメンデーションを利用すると、アクセス レビューを自動化するための扉が開き、インテリジェントな自動化を実現でき、アクセス権の構成証明の労力が軽減されます。

ユーザーからグループへの所属は、組織のレポート構造で同様の特性を共有する 2 人以上のユーザーとして定義されます。

この推奨では、組織の報告構造の類似性に基づき、グループ内の他のユーザーとのユーザーの関係を検出します。 推奨事項は、グループ内の残りのユーザーからのユーザーの平均距離を計算することによって計算されるスコアリング メカニズムに依存します。 その組織図に基づいて、他のすべてのグループ メンバーから離れているユーザーは、グループ内で "所属度が低い" と見なされます。

アクセス レビューの作成者がこの意思決定ヘルパーを有効にしている場合、レビュー担当者はグループ アクセス レビューのユーザー対グループの所属に関するレコメンデーションを受信できます。

注

この機能はディレクトリ内のユーザーに対してのみ使用できます。 ユーザーにはマネージャー属性が必要であり、ユーザーからグループへの所属が機能するための組織階層の一部である必要があります。

ユーザー数が 600 を超えるグループはサポートされていません。

次の図には、化粧品会社における組織のレポート構造の例が含まれています。

[Image: アクセス レビューの組織例グラフのスクリーンショット。]

この例の画像のレポート構造に基づいて、グループ内の他のユーザーから統計的に有意な距離にあるユーザーは、グループ アクセス レビューのレビュー担当者によってユーザーからグループへの所属の推奨事項が選択された場合、システムによって "*拒否*" の推奨事項を受け取ります。

たとえば、パーソナルケア部門で働いている Phil は、すべて化粧品部門で働いている Debby、Irwin、Emily と共にあるグループにいます。 このグループは*フレッシュスキン*と呼ばれます。 "フレッシュスキン" グループのアクセスレビューが実行された場合、報告構造や他のメンバーからの距離に基づいて、Phil は所属の度合いが低いとされます。 システムは、グループ アクセス レビューで **[拒否]** の推奨事項を作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/review-your-access"} -->
## アクセス レビューでグループおよびアプリに対する自分のアクセスをレビューする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/review-your-access
- Summary: グループまたはアプリケーションに対する自分のアクセスをアクセス レビューでレビューする方法について説明します。

企業でアクセス レビューという機能を使用して、Microsoft Entra ID およびその他の Microsoft Online Services 内のグループまたはアプリケーションへのアクセスを管理する方法が、Microsoft Entra ID により簡素化されます。

この記事では、グループまたはアプリケーションに対する自分のアクセスをレビューする方法を説明します。

### マイ アプリを使用して自分のアクセスを確認する

アクセス レビューを実行する最初の手順は、アクセス レビューを見つけて開くことです。

重要

メールの受信に遅延が発生する可能性があり、場合によっては最大 24 時間かかる場合があります。 すべてのメールを確実に受信するため、azure-noreply@microsoft.com を信頼できる宛先のリストに追加してください。

1. アクセス レビューを実行するように求める Microsoft からのメールを見つけます。 グループに対する自分のアクセスをレビューするためのメールの例を次に示します。

    [Image: グループに対する自分のアクセスをレビューするための Microsoft からのメールの例]
2. **[アクセスのレビュー]** リンクを選択して、アクセス レビューを開きます。

メールが届いていない場合は、次の手順に従って、保留中のアクセス レビューを見つけることができます。

1. https://myapps.microsoft.com から、マイ アプリ ポータルにサインインします。

    [Image: アクセス許可があるアプリの一覧を示すマイ アプリ ポータル]
2. ページの右上隅で、ユーザー記号を選択すると、自分の名前と既定の組織が表示されます。 複数の組織が一覧表示されている場合は、アクセス レビューの依頼元の組織を選択してください。
3. ページの右側で、**[アクセス レビュー]** タイルを選択して、保留中のアクセス レビューの一覧を確認します。

    このタイルが表示されない場合は、その組織に対して実施するアクセス レビューがないので、現時点で必要な対応はありません。

    [Image: アプリとグループについての保留中のアクセス レビューの一覧]
4. 実行するアクセス レビューの **[レビューの開始]** リンクを選びます。

#### アクセス レビューを実行する

アクセス レビューを開いたら、自分のアクセスを確認できます。

1. 自分のアクセスをレビューし、アクセスが引き続き必要かどうかを判断します。

    他のユーザーのアクセスをレビューするように要求した場合は、ページの外観が異なります。 詳細については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。

    [Image: 開いているアクセス レビューのスクリーンショット。グループへのアクセスが引き続き必要かどうか確認しています。]
2. **[はい]** を選択してご自分のアクセスを維持するか、 **[いいえ]** を選択してご自分のアクセスを削除します。
3. **[はい]** を選択する場合は、**[理由]** ボックスに正当性を指定する必要がある場合があります。

    [Image: グループへのアクセスが引き続き必要かどうか確認するアクセス レビューの完了後のスクリーンショット。[はい] が選択されています。]
4. **[Submit](https://learn.microsoft.com/ja-jp/entra/id-governance/送信)** をクリックします。

    選択内容が送信され、マイ アプリ ポータルに戻ります。

    ご自分の応答内容を変更する場合は、アクセス レビュー ページをもう一度開き、ご自分の応答内容を更新します。 応答は、アクセス レビューが終了するまではいつでも変更できます。

    注

    アクセスが不要になったことを指定した場合、すぐには削除されません。 レビューが終了したとき、または管理者がレビューを停止すると、削除されます。

### マイ アクセスを使用して自分のアクセス権をレビューする (新機能)

マイ アクセスの更新されたユーザー インターフェイスでの新しいエクスペリエンスは、以下のいくつかの方法でお試しいただけます。

#### マイ アプリ ポータル

1. https://myapps.microsoft.com から、マイ アプリ ポータルにサインインします。

    [Image: アクセス許可があるアプリの一覧を示すマイ アプリ ポータル]
2. **[アクセス レビュー]** タイルを選んで、保留中のアクセス レビューの一覧を表示します。

    注

    **[アクセス レビュー]** タイルが表示されない場合は、その組織に対して実施するアクセス レビューがないので、現時点で必要な対応はありません。
3. ページ上部のバナーにある **[試してみる]** を選択して新しいマイ アクセス エクスペリエンスに移動します。

    [Image: プレビュー期間中に表示される、新しいエクスペリエンスが利用可能であることを示すバナーと、アプリとグループに対して保留中になっているアクセス レビューの一覧]
4. 次に「**アクセス レビューを実行する**」セクションに移ります。

#### Email

重要

メールの受信に遅延が発生する可能性があり、場合によっては最大 24 時間かかる場合があります。 すべてのメールを確実に受信するため、azure-noreply@microsoft.com を信頼できる宛先のリストに追加してください。

1. アクセス レビューを実行するように求める Microsoft からのメールを見つけます。 電子メール メッセージの例は次のとおりです。

[Image: グループに対するアクセスをレビューするための Microsoft からのメールの例]

1. **[アクセスのレビュー]** リンクを選択して、アクセス レビューを開きます。
2. 次に「**アクセス レビューを実行する**」セクションに移ります。

注

レビューの開始をクリックすると **[マイ アプリ]** に移動する場合は、「**マイ アプリ ポータル**」というタイトルのセクションに記載されている手順のようにします。

#### マイ アクセスから直接

お使いのブラウザーを使用してマイ アクセスを開くと、保留中のご自分のアクセス レビューを表示することもできます。

1. https://myaccess.microsoft.com/ からマイ アクセスにサインインします。
2. 左側のバーのメニューから **[アクセス レビュー]** を選択すると、割り当てられている保留中のアクセス レビューの一覧が表示されます。

    [Image: メニューの [アクセス レビュー]]

#### アクセス レビューを実行する

1. [グループとアプリ] の下に次が表示されます。

    - **[名前]** : アクセス レビューの名前。
    - **[期限]** : レビューの期限。 この日付を過ぎると、拒否されたユーザーはレビュー対象のグループまたはアプリから削除される可能性があります。
    - **[リソース]** : レビュー中のリソースの名前。
    - **[進行状況]** : このアクセス レビューに関わるユーザーの合計数に対する、レビューされたユーザー数。
2. アクセス レビューの名前を選択して開始します。

    [Image: アプリとグループについての保留中のアクセス レビューの一覧]
3. 自分のアクセスをレビューし、アクセスが引き続き必要かどうかを判断します。

    他のユーザーのアクセスをレビューするように要求した場合は、ページの外観が異なります。 詳細については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。

    [Image: グループへのアクセスが引き続き必要かどうかを確認する、開かれたアクセス レビュー]
4. **[はい]** を選択してご自分のアクセスを維持するか、 **[いいえ]** を選択してご自分のアクセスを削除します。
5. **[はい]** を選択する場合は、**[理由]** ボックスに正当性を指定する必要がある場合があります。

    [Image: グループへのアクセスが引き続き必要かどうかを確認する、完了したアクセス レビュー]
6. **[Submit](https://learn.microsoft.com/ja-jp/entra/id-governance/送信)** をクリックします。

    選択内容が送信され、マイ アクセス ページに戻ります。

    ご自分の応答内容を変更する場合は、アクセス レビュー ページをもう一度開き、ご自分の応答内容を更新します。 応答は、アクセス レビューが終了するまではいつでも変更できます。

    注

    アクセスが不要になったことを指定した場合、すぐには削除されません。 レビューが終了したとき、または管理者がレビューを停止すると、削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/sap"} -->
## SAP アプリケーションへのアクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/sap
- Summary: SAP SuccessFactors の ID を Microsoft Entra ID に取り込み、SAP ERP Central Component (ECC)、SAP S/4HANA、その他の SAP アプリケーションへのアクセスをプロビジョニングする方法を学習します。

SAP ソフトウェアとサービスは、組織にとって人事や ERP などの重要な機能を実行する可能性があります。 同時に、組織はさまざまな Azure サービス、Microsoft 365、Microsoft Entra ID ガバナンスでアプリケーションへのアクセスを管理することについて、Microsoft に依存しています。 この記事では、Identity Governance を使用して SAP アプリケーション全体の ID を管理する方法について説明します。

[Image: SAP 統合の図。]

### SAP Identity Management からの移行

これまで SAP ID 管理 (IDM) を使ってきた場合は、ID 管理シナリオを SAP IDM から Microsoft Entra に移行できます。 詳しくは、「[ID 管理シナリオの SAP IDM から Microsoft Entra への移行](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/migrate-from-sap-idm)」をご覧ください。

### HR から ID を Microsoft Entra ID に取り込む

チュートリアル「[SAP ソース アプリケーションとターゲット アプリケーションを使用したユーザー プロビジョニングのために Microsoft Entra のデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target)」では、SAP SuccessFactors など、組織内の worker の一覧に対する権限を持つソースと Microsoft Entra を接続する方法について説明しています。 また、Microsoft Entra を使用してこれらの worker の ID を設定する方法についても説明しています。 その後、Microsoft Entra を使用して、SAP ECC や SAP S/4HANA などの 1 つ以上の SAP アプリケーションにサインインするためのアクセス権を worker に提供する方法について説明しています。

#### SuccessFactors

SAP SuccessFactors を使用しているお客様は、ネイティブ コネクタを使用して、[SuccessFactors から Microsoft Entra ID に](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-cloud-only-tutorial)、または [SuccessFactors からオンプレミスの Active Directory に](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial) ID を簡単に取り込むことができます。 このコネクタは次のシナリオをサポートします。

- **新入社員の雇用**: 新しい従業員が SuccessFactors に追加されると、Microsoft Entra ID でユーザー アカウントが自動的に作成され、必要に応じて Microsoft 365 および [Microsoft Entra ID がサポートするその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning) でも自動的に作成されます。 このプロセスには、SuccessFactors へのメール アドレスの書き戻しが含まれます。
- **従業員の属性とプロファイルの更新**: SuccessFactors で従業員レコード (名前、タイトル、マネージャーなど) が更新されると、従業員のユーザー アカウントはMicrosoft Entra IDで自動的に更新され、必要に応じてMicrosoft 365や、Microsoft Entra IDがサポートするその他の SaaS アプリケーションも更新されます。
- **従業員の退職**: SuccessFactors で従業員が退職すると、従業員のユーザー アカウントは、Microsoft Entra IDで自動的に無効になり、必要に応じて、Microsoft Entra IDがサポートするMicrosoft 365およびその他の SaaS アプリケーションが無効になります。
- **従業員の再雇用**: SuccessFactors で従業員が再雇用されると、従業員の古いアカウントを自動的に再アクティブ化または再プロビジョニングして (ユーザーの好みに応じて)、Microsoft Entra ID で、必要に応じて Microsoft 365 や Microsoft Entra ID でサポートされるその他の SaaS アプリケーションでも利用できるようになります。

[Microsoft Entra ID から SAP SuccessFactors に書き戻す](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-writeback-tutorial)こともできます。

#### SAP HCM

SAP Human Capital Management (HCM) を引き続き使用している場合でも、Microsoft Entra ID に ID を取り込むことができます。 SAP Integration Suite を使用すると、SAP HCM と SAP SuccessFactors の間で雇用者のリストを同期できます。 そこから、前述のネイティブ プロビジョニング統合を使用して、ID を Microsoft Entra ID に直接取り込んだり、Active Directory Domain Services にプロビジョニングしたりできます。

[Image: SAP HR 統合の図。]

SAP HCM を持ち、SuccessFactors がない組織のその他の統合オプションについては、「 [SAP 人事管理 (HCM) から Microsoft Entra ID へのユーザーのプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hcm-microsoft-entra-identity-provisioning)」に記載されています。

### SAP アプリケーションへのアクセスを提供する

SAP アプリケーションへのアクセスを管理できるようにするネイティブ プロビジョニング統合に加えて、Microsoft Entra ID ではそれらのアプリケーションとの充実した統合セットがサポートされています。

#### SSO を有効にする

SAP アプリケーションのプロビジョニングを設定すると同時に、それらのアプリケーションとの SSO を有効にできます。 Microsoft Entra ID は、SAP アプリケーションの ID プロバイダーおよび認証機関として機能することができます。 Microsoft Entra ID は、[SAML または OAuth を使用して SAP NetWeaver](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-netweaver-tutorial) と統合できます。 SAP SaaS と最新のアプリについては、[SAP Cloud Identity Services を介して SAP アプリケーションの企業 ID プロバイダーとして Microsoft Entra ID を構成する方法を確認してください](https://help.sap.com/docs/IDENTITY_AUTHENTICATION/6d6d63354d1242d185ab4830fc04feb1/058c7b14209f4f2d8de039da4330a1c1.html)。

Microsoft Entra ID からシングル サインオンを構成する方法の詳細については、次のドキュメントとチュートリアルを参照してください。

- [SAP Cloud Identity Services](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-identity-authentication-tutorial)
- [SAP SuccessFactors](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/successfactors-tutorial)
- [SAP Analytics Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sapboc-tutorial)
- [SAP Fiori](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-fiori-tutorial)
- [SAP Ariba](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ariba-tutorial)
- [SAP Concur 出張および経費](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/concur-travel-and-expense-tutorial)
- [SAPビジネステクノロジープラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-tutorial)
- [SAP Business ByDesign](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sapbusinessbydesign-tutorial)
- [SAP HANA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saphana-tutorial)
- [SAP Cloud for Customer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-customer-cloud-tutorial)
- [SAP Fieldglass](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fieldglass-tutorial)

次のブログ投稿と SAP リソースも参照してください。

- SAP GUI MFA と Microsoft Entra の [統合と SAP Secure Login Service](https://community.sap.com/t5/technology-blogs-by-members/sap-gui-mfa-with-microsoft-entra-part-i-integration-with-sap-secure-login/ba-p/13605383) の [統合、および Microsoft Entra Private Access との統合](https://community.sap.com/t5/technology-blogs-by-members/sap-gui-mfa-with-microsoft-entra-part-ii-integration-with-microsoft-entra/ba-p/13691141)
- [SAP BTP へのアクセスの管理](https://community.sap.com/t5/technology-blogs-by-members/identity-and-access-management-with-microsoft-entra-part-i-managing-access/ba-p/13873276)
- [パブリックおよび内部 SAP URL の SAML シングル サインオンのAzure Application Gatewayセットアップ](https://blogs.sap.com/2020/12/10/sap-on-azure-single-sign-on-configuration-using-saml-and-azure-active-directory-for-public-and-internal-urls/)
- [Microsoft Entra Domain Services と Kerberos を使用したシングル サインオン](https://blogs.sap.com/2018/08/03/your-sap-on-azure-part-8-single-sign-on-using-azure-ad-domain-services/)

SAP の AI アシスタントである Joule は、複数の接続された SAP アプリケーションで機能します。 SAP Cloud Identity Services で Joule を有効にする方法の詳細については、[「Joule の ID とアクセス管理」](https://help.sap.com/docs/cloud-identity-services/cloud-identity-services/identity-and-access-management-for-joule)を参照してください。

#### 最新の SAP アプリケーションに ID をプロビジョニングする

ユーザーが Microsoft Entra ID に追加されたら、アクセスする必要があるさまざまな SaaS およびオンプレミスの SAP アプリケーションにアカウントをプロビジョニングできます。 SAP Cloud Identity Services がサポートする SAP アプリケーションの場合は、Microsoft Entra ID の [SAP Cloud Identity Services](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial) エンタープライズ アプリケーションを使用して、Microsoft Entra から SAP Cloud Identity Services にユーザーとグループをプロビジョニングできます。 すべての ID を SAP Cloud Identity Services に取り込んだ後は、SAP Cloud Identity Services - Identity Provisioning を使用して、必要に応じてそこから SAP アプリケーションにアカウントをプロビジョニングできます。

[Image: SAP アプリケーション、SAP Cloud Identity Services、および Microsoft Entra 間の SSO とプロビジョニング フローのアーキテクチャの図。]

別のオプションとして、 [SAP Cloud Identity Services - Identity Provisioning 統合を](https://help.sap.com/docs/IDENTITY_PROVISIONING/f48e822d6d484fa5ade7dda78b64d9f5/f2b2df8a273642a1bf801e99ecc4a043.html) 使用して、Microsoft Entra ID から [SAP Cloud Identity Services 統合アプリケーション](https://help.sap.com/docs/IDENTITY_PROVISIONING/f48e822d6d484fa5ade7dda78b64d9f5/ab3f641552464c79b94d10b9205fd721.html)に ID を直接エクスポートできます。 SAP Cloud Identity Services - Identity Provisioning を使用してユーザーをこれらのアプリケーションに取り込む場合、これらのアプリケーションのすべてのプロビジョニング構成は SAP で直接管理されます。 Microsoft Entra ID のエンタープライズ アプリケーションを引き続き使用して SSO を管理し、[Microsoft Entra ID をコーポレート ID プロバイダーとして](https://help.sap.com/docs/IDENTITY_AUTHENTICATION/6d6d63354d1242d185ab4830fc04feb1/058c7b14209f4f2d8de039da4330a1c1.html)使用することができます。

#### オンプレミスの SAP システムに ID をプロビジョニングする

Microsoft Entra ID にユーザーを作成したら、Microsoft Entra ID から SAP Cloud Identity Services または SAP ECC にそれらのユーザーをプロビジョニングして、ユーザーが SAP アプリケーションにサインインできるようにします。 [`SAP S/4HANA On-Premise`](https://help.sap.com/docs/identity-provisioning/identity-provisioning/target-sap-s-4hana-on-premise) を持っている場合なら、Microsoft Entra ID から SAP Cloud Identity Directory にユーザーをプロビジョニングします。 その後、SAP Cloud Identity Services は、SAP Cloud Identity Directory 内の Microsoft Entra ID から生成されたユーザーを、SAP クラウド コネクタを介して SAP S/4HANA On-Premise のダウンストリーム SAP アプリケーションにプロビジョニングします。

SAP R/3 および SAP ERP Central Component (SAP ECC) などのアプリケーションから SAP S/4HANA にまだ移行していない場合は、引き続き Microsoft Entra プロビジョニング サービスを使用してユーザー アカウントをプロビジョニングできます。 SAP R/3 および SAP ECC 内では、ユーザーの作成、更新、削除に必要な Business Application Programming Interfaces (BAPI) を公開します。 その後、軽量の Microsoft Entra プロビジョニング エージェントと [Web サービス コネクタ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector) を使用して、 [SAP ECC などのアプリにユーザーをプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure)できます。

[Image: SAP ECC と SAP S/4HANA オンプレミスへのプロビジョニングの図。]

また、Microsoft Entra ID を使用して、Active Directory や、SAP Cloud Identity Services でプロビジョニングがサポートされていない他のオンプレミス システムに worker をプロビジョニングすることもできます。

#### SAP IAG 経由でアクセスを割り当てる

SAP Cloud Identity Services を通じてプロビジョニングされたグループ メンバーシップを使用してユーザーをロールに割り当てるだけでなく、Microsoft Entra エンタイトルメント管理を SAP Cloud Identity Access Governance (IAG) と統合することもできます。 この統合により、SAP IAG ビジネス ロールをエンタイトルメント管理カタログのリソースとして追加できるため、Microsoft Entra アクセス パッケージを介して SAP アプリケーションへのアクセス権をユーザーに付与できます。 その後、Microsoft Entra の承認に基づいて、SAP IAG およびダウンストリーム SAP アプリケーションでのロールの割り当てを自動化できます。

詳細については、[Microsoft Entra SAP IAG integration](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration) を参照してください。

### カスタム ワークフローをトリガーする

新しい従業員が組織で採用されると、ユーザー プロビジョニング以外の追加タスクのために、SAP オンプレミス システム内でワークフローをトリガーする必要がある場合があります。 [Microsoft Entra ライフサイクル ワークフロー Logic Apps の拡張性](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)を使用するか、[Microsoft Entra エンタイトルメント管理 Logic Apps の拡張性](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration)と [Azure Logic Apps の SAP コネクタ](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-using-sap-connector)を使用すると、新しい従業員の雇用時に SAP でカスタム アクションをトリガーできます。

### 職務の分離をチェックする

Microsoft Entra の[エンタイトルメント管理](https://techcommunity.microsoft.com/t5/azure-active-directory-identity/ensure-compliance-using-separation-of-duties-checks-in-access/ba-p/2466939)で、職務の分離チェックを使用すると、お客様が過剰なアクセス権を取得できないようにすることができます。

- 管理者とアクセス マネージャーは、既に他のアクセス パッケージに割り当てられているユーザー、または要求されたアクセスと互換性のない他のグループのメンバーであるユーザーが、追加のアクセス パッケージを要求できないようにします。
- SAP アプリで重要な規制要件を扱う企業は、単一で整合性の確保されたビューをアクセス制御に導入できます。 その後、Microsoft Entra 統合アプリケーションと共に、財務アプリケーション、その他ビジネス クリティカルなアプリケーションの全体で、職務の分離チェックを適用できます。
- [SAP アクセス ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration)、[Pathlock](https://pathlock.com/applications/microsoft-entra-id-governance/) や他のパートナー製品への Microsoft Entra 統合により、お客様は Microsoft Entra ID ガバナンス のアクセス パッケージを使用して、それらの製品で実行されている追加のリスクおよびきめ細かい職務の分離チェックを活用できます。

### その他のガイダンス

Microsoft Entra ID との SAP 統合の詳細については、次のドキュメントを参照してください。

- [SAP Cloud Identity ServicesとMicrosoft Entra IDによる安全なアクセス](https://learn.microsoft.com/ja-jp/entra/fundamentals/scenario-azure-first-sap-identity-integration)
- [SAPワークロードセキュリティ - Microsoft Azure Well-Architectedフレームワーク](https://learn.microsoft.com/ja-jp/azure/architecture/framework/sap/security)
- [SAP アプリケーション向けの Microsoft Entra のデプロイのためのサービスと統合パートナー](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/migrate-from-sap-idm#services-and-integration-partners-for-deploying-microsoft-entra-with-sap-applications)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/automate-identity-lifecycle"} -->
## Azure AD Identity Governance を使用して ID ライフサイクル管理を自動化する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/automate-identity-lifecycle
- Summary: Azure AD Identity Governance の ID ライフサイクル管理の概要について説明します。

以下のドキュメントでは、Microsoft Entra ID ガバナンスを使用して [ID ライフサイクル プロセスを自動化](https://youtu.be/NxSu3JEsxmY?si=PELWAnpdI4iAMfki)する方法の概要を説明します。

### Active Directory からの自動インバウンド プロビジョニング

Active Directory から Microsoft Entra ID へのプロビジョニングは、次のいずれかを使って、いくつかの異なる方法で実現できます。

- [Microsoft Entra クラウド同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)
- [Microsoft Entra Connect 同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect-v2)
- これらの HR システムで新しい ID が作成されたときにプロビジョニングをトリガーする [Microsoft Identity Manager](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016)。

### 組織の HR ソースからの自動インバウンド プロビジョニング

人事主導のプロビジョニングは、人事システムに基づいてデジタル ID を作成するプロセスです。 人事システムが、新しく作成されるデジタル ID の SOA (Start of Authority) として、多くの場合、さまざまなプロビジョニング プロセスの開始点となります。 これらの HR システムは、オンプレミスでもクラウド ベースでもかまいません。

従業員、ベンダー、臨時労働者の ID ライフサイクルを管理するために、[Microsoft Entra ユーザー プロビジョニング サービス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)は、クラウドベースの人事 (HR) アプリケーションとの統合を提供しています。

Microsoft のオンプレミス HR プロビジョニング ソリューションでは [Microsoft Identity Manager](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016) が使われており、これらの HR システムで新しい ID が作成されるとプロビジョニングがトリガーされます。 MIM を使用すると、オンプレミスの人事システムから Active Directory または Microsoft Entra ID にユーザーをプロビジョニングすることができます。 [ディレクトリ間のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/what-is-inter-directory-provisioning)を使用することで、Active Directory に既に存在するユーザーを Microsoft Entra ID に自動的に作成して保持できます。

#### 有効な人事シナリオ

Microsoft Entra ユーザー プロビジョニング サービスを使用すると、次に示す人事ベースの ID ライフサイクル管理シナリオを自動化できます。

- **新しい従業員の採用:** クラウド人事アプリに従業員を追加すると、Active Directory と Microsoft Entra ID にユーザーが自動的に作成されます。 ユーザー アカウントの追加には、メール アドレスとユーザー名の属性をクラウド人事アプリに書き戻すオプションが含まれています。
- **従業員の属性とプロファイルの更新:** クラウド人事アプリで名前、役職、上司などの従業員レコードが更新されると、そのユーザー アカウントが Active Directory と Microsoft Entra ID で自動的に更新されます。
- **従業員の退職:** クラウド人事アプリで従業員が退職すると、そのユーザー アカウントが Active Directory および Microsoft Entra ID で自動的に無効になります。
- **従業員の再雇用:** クラウド人事アプリで従業員が再雇用されると、その古いアカウントが自動的に再アクティブ化されるか、Active Directory および Microsoft Entra ID に再プロビジョニングされます。

詳しくは、[HR 主導のプロビジョニングの概要](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision)および[Microsoft Entra のユーザー プロビジョニングに対するクラウド HR アプリケーションの計画](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision)に関する記事をご覧ください。

### ライフサイクル ワークフローでの自動ワークフロー タスク

- [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)は、特定の重要なイベント (新しい従業員が組織で仕事を開始するようにスケジュールされる前や、組織に所属する時間中に状態が変わるとき、組織を離れるときなど) で実行されるワークフロー タスクを自動化します。 たとえば、新しいユーザーのマネージャーに一時アクセス パスを記載したメールを送信したり、そのユーザーの業務初日にウェルカム メールを送信するようにワークフローを構成することができます。

### エンタイトルメント管理での自動割り当てポリシー

- [エンタイトルメント管理での自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)は、ユーザーの属性変更に基づいて、ユーザーのグループ メンバーシップ、アプリケーション ロール、SharePoint サイトの役割を追加および削除します。 [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios)と [Privileged Identity Management](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) を使用して、要求に応じてグループ、Teams、Microsoft Entra の役割、Azure リソース の役割、SharePoint Online サイトにユーザーを割り当てることもできます。

### オンプレミス アプリとその他のディレクトリへの自動プロビジョニング

- ユーザーが Microsoft Entra ID で適切にグループ メンバーシップとアプリの役割が割り当てられると、[ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/id-governance/what-is-provisioning)により、SCIM、LDAP、SQL を介して数百のクラウドおよびオンプレミス アプリケーションに接続するコネクタを使用して、他のアプリケーションのユーザー アカウントを作成、更新、削除できます。

### ゲスト ユーザーのライフサイクル権限の自動割り当て

- ゲスト ライフサイクルでは、ユーザーが組織のリソースへのアクセスを要求できる他の組織を[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)で指定できます。 これらのユーザーの要求のいずれかが承認されると、そのユーザーはエンタイトルメント管理によって組織のディレクトリに [B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) ゲストとして自動的に追加され、適切なアクセスが割り当てられます。 またエンタイトルメント管理では、アクセス権の有効期限が切れたり取り消されたりすると、B2B ゲスト ユーザーが組織のディレクトリから自動的に削除されます。

### ユーザーとゲストの自動繰り返しレビュー

- [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)では、組織のディレクトリに既に存在する既存のゲストの定期的なレビューが自動化され、そのユーザーにアクセスが不要になると、そのユーザーが組織のディレクトリから削除されます。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/deploy-sap-netweaver"} -->
## SAP NetWeaver AS ABAP 7 をデプロイする

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/deploy-sap-netweaver
- Summary: この記事では、テスト用に SAP ECC を使用してラボ環境を設定する方法について説明します。

このドキュメントでは、テスト用に SAP ECC を使用してラボ環境を設定する方法について説明します。

### SAP Cloud Appliance Library からの ASE テスト環境への SAP NetWeaver AS ABAP 7.51 のデプロイ

1. SAP Cloud Appliance Library: https://cal.sap.com/に移動します。
2. SAP CAL で自分用のアカウントを作成し、SAP Cloud Appliance Library にログインします。 https://calstatic.hana.ondemand.com/res/docEN/042bb15ad2324c3c9b7974dbde389640.html
3. [アプリケーション テンプレート - SAP Cloud Appliance Library](https://cal.sap.com/console/tenant_QMOV0I8VZP4H#/applianceTemplates) ページに移動します
4. **7.51** アプライアンス テンプレートを検索し、[アプライアンスの作成] ボタンをクリックして、**SAP NetWeaver AS ABAP 7.51 SP02 on ASE** アプライアンスを作成します。

[Image: SAP アプライアンス テンプレートのスクリーンショット。]

1. [新しいアカウントの作成] を選択します。 **Standard Authorization for Authorization**の種類を使用するには、次のアクセス許可が必要です。標準の承認には、アプライアンスを作成および管理するためのアクセス許可が含まれます。 SAP Cloud Appliance Library にアクセス許可を付与する Microsoft Azure ユーザーが必要とするロールは次のとおりです。

- オプション 1: サブスクリプションの管理者。つまり、ユーザーはロール所有者を持ち、scope/subscriptions/ にアクセスできます。
- オプション 2: Microsoft Azure ユーザーは共同作成者とユーザー アクセス管理者のロールを持ち、スコープ /subscriptions/ にアクセスできます。 Azure Active Directory アカウントの全体管理者のロールを持っている必要があります。 承認の種類として **アプリケーションによる承認**を使用するには、Azure AD テナントにアプリケーションを手動で登録し、サブスクリプションに共同作成者ロールを付与する必要があります。 アプリケーションの登録を作成し、サブスクリプションの対応するアプリケーションに共同作成者ロールを割り当てる必要があります。 このガイドでは、**Authorization with Application**を使用します。

1. [接続のテスト] ボタンをクリックします。 アプライアンスの名前を入力し、SAP インスタンスにアクセスするためのマスター パスワードを選択します。 [作成] をクリックして Azure AD テナントにリソースをプロビジョニングする
2. アプライアンスにアクセスするために必要な秘密キーをダウンロードして保存します。

[Image: 秘密キーの生成のスクリーンショット。]

1. SAP CAL によって、サブスクリプションへのリソースのプロビジョニングとアクティブ化が開始されます。 完了するまでに最大数時間かかる場合があります。
2. 次の手順では、SAP GUI にログオンし、開発者ライセンスを取得し、パッケージを保存して SAP インスタンス (Web サービスの発行など) を更新できるようにインストールします。 SAP Cloud Appliance Library でアプライアンスを作成すると、システムにログオンするのに十分な一時ライセンス キーが SAP システムによって生成されます。 最初の手順として、システムを使用する前に、コミュニティ Wiki ページの「Minisap ライセンス キーを要求してインストールする方法」で説明されているように、Minisap ライセンスをインストールする必要があります。

Minisap ライセンスをインストールすると、インストール番号が INITIAL から DEMOSYSTEM に変更されます。 ユーザー DEVELOPER およびインストール番号 DEMOSYSTEM の開発者アクセス キーは、既にシステム内にあり、顧客の名前範囲 (Z\*、Y\*) で開発を開始できます。

### SAP ECC 7.51 コネクタの Web サービスの公開

Web サービス構成ツールは、WSDL (Web サービス記述言語) を介して Web サービスを検出し、提供するサービス、エンドポイント、および操作 (BAPI) を取得します。 サービス、エンドポイント、および操作 (BAPI) は、Microsoft Identity Manager (MIM) 2016 を使用して SAP サーバーにアクセスし、ID を操作するために Web サービス コネクタによって使用されます。

Web サービスを検出するには、SAP ECC 7.51 で Web サービスを公開する必要があります。 この記事では、SAP ECC 7.51 ワークベンチから Web サービスを公開するプロセスについて説明します。

SAP ECC 7 にログインし、トランザクション コード SE80 を使用して ABAP ワークベンチを入力します。 これにより、オブジェクト ナビゲーター画面が開きます。この画面で、パッケージ、機能グループの表示、BSP プログラムなどさまざまな SAP アプリケーション コンポーネントを維持します。

Web サービス構成ツールで利用される Web サービスを作成するには、まず、すべてのオブジェクトが異なるシステム間を簡単に移動できるようにパッケージを作成する必要があります。

1. ドロップダウンから [パッケージ] を選択し、新しいパッケージに名前を付けて Enter キーを押します。 オブジェクトがシステムで使用できない場合は、次の画面が表示されます。 [はい] をクリックしてパッケージの作成を続行します。

[Image: パック作成のスクリーンショット。]

1. **[パッケージの作成]** 画面で必要な詳細を入力し、[作成] ボタンをクリックします。 アプリケーション コンポーネントを指定できます。 このアクションにより、作成されたオブジェクトのスコープは、指定されたアプリケーション (ABAP、MM、PS、LW などの SAP モジュール) のみに制限されます。 注: オブジェクトをグローバルにするアプリケーション コンポーネントは指定しないことをお勧めします。

[Image: パッケージ作成のスクリーンショット。]

1. システムは、転送要求の入力を求めます。 [要求] の横にあるボタンをクリックして、新しい転送要求を生成します。

[Image: 要求プロンプトのスクリーンショット。]

1. 新しいローカル要求を作成します。

[Image: Workbench 要求のスクリーンショット。]

1. 要求名 (NPL\*) をダブルクリックして選択します。

[Image: URL のスクリーンショット。]

1. ワークベンチ要求が選択されたら、[作成] ボタンをクリックしてパッケージを作成します。

[Image: 要求の作成のスクリーンショット。]

1. パッケージが作成されたら、[オブジェクト名] で Web サービスの作成を開始するには、[パッケージ名] を右クリックし、[作成] -&gt; [エンタープライズ サービス] を選択します。

[Image: オブジェクト ナビゲーターのスクリーンショット。]

1. オブジェクトの種類を選択する画面が表示されます。 オブジェクトの種類として [サービス プロバイダー] を選択し、[続行] をクリックします。

[Image: オブジェクトの種類の作成のスクリーンショット。]

1. [サービス プロバイダーの種類] 画面で、[既存の ABAP オブジェクト (隅から隅まで)] を選択し、[続行] キーを押します。 隅から隅まででは、既存のアプリケーションを使用してバックエンドから開始し、特定の機能に対してサービスを有効にします。 これは、実装から始めて、インターフェイスに向かって移動することを意味します。

[Image: [サービス プロバイダーの種類] のスクリーンショット。]

1. 選択した [オブジェクトの種類] の [サービス定義] の名前と説明を指定します。 [続行] をクリックします。

[Image: サービス定義のスクリーンショット。]

1. [エンドポイントの種類] 画面で、[関数グループ] を選択し、[続行] を押します。 MIM の [Web サービス] 構成ツールには、選択したすべての BAPI に対して 1 つの URL が必要であるため、[関数グループ] を選択する必要があります。

[Image: エンドポイントの種類のスクリーンショット。]

1. [エンドポイントの関数グループ] 画面で、必要な [関数グループ] の名前を選択し、[続行] を押します。 この例で選択した関数グループは既に定義されており、ユーザーに関連する BAPI がカプセル化されています。

[Image: エンドポイントの関数グループのスクリーンショット。]

1. [関数グループ] 画面で、必要なすべての BAPI を選択し、関数グループに含まれていない BAPI を追加します。 [続行] をクリックします。 この例では、SU\_USER 関数グループのすべての BAPI が選択されています。 プロジェクトで使用する BAPI について SAP 管理者に問い合わせてください。

[Image: 関数グループのスクリーンショット。]

基本的なユーザー管理シナリオを実装するには、次に公開する BAPI の一覧を制限することができます。

- BAPI\_USER\_GETLIST
- BAPI\_USER\_GETDETAILS
- BAPI\_USER\_CREATE1
- BAPI\_USER\_DELETE
- BAPI\_USER\_CHANGE

1. **[サービスの構成]** 画面で、[セキュリティ設定] のプロファイルを選択します。 選択のために SAP によって定義されるプロファイルは 4 つあります。 要件に応じて 1 つのプロファイルを選択します。

- 証明書とトランスポート保証を使用した認証
- ユーザーとパスワードを使用した認証、トランスポート保証なし
- ユーザーとパスワード、トランスポート保証を使用した認証
- 認証なし、トランスポート保証なし

1. この例では、ユーザーとパスワードを使用した認証と、トランスポート保証なし (HTTP なし) オプションを使用します。 [続行] をクリックします。

[Image: サービスの構成のスクリーンショット。]

1. [トランスポート] 画面で、[要求/タスク名] の横にあるアイコンをクリックし、[ローカル ワークベンチ] 要求を選択します。 [続行] をクリックします。

[Image: トランスポートのスクリーンショット。]

1. **[終了]** 画面で、[完了] ボタンをクリックします。

[Image: [完了] 画面のスクリーンショット。]

1. Web サービスが作成されたら、サービス定義のプロファイル設定を変更する必要があります。 [構成] タブで、ステートフル通信のプロパティを選択し、ステートフル プロファイルをアクティブにします。 ツール バーの [保存] ボタン (ディスケット アイコン) をクリックします。

[Image: プロファイル変更のスクリーンショット。]

1. リポジトリ ブラウザーで ZSAPCONNECTORWS パッケージを展開し、ZSAPCONNECTORWEBSERVICE サービス定義を右クリックして、[アクティブ化] を選択します。

[Image: ZSAPCONNECTORWEBSERVICE サービス定義のスクリーンショット。]

### SOA Manager を使用した Web サービスの構成

Web サービスを構成するには、次の手順に従います。

1. トランザクション SOAMANAGER を開きます。 [技術管理] タブに移動し、[SAP クライアント設定] をクリックします。

[Image: [技術管理] のスクリーンショット。]

1. Web サービス ナビゲーター トレイを展開し、SAP サーバーのホスト名とポート番号を入力します。 [保存] をクリックします。

[Image: ホストとポートのスクリーンショット。]

1. [戻る] をクリックし、[サービス管理] タブに移動します。[Web サービス構成] リンクを選択します。

[Image: Web サービス構成のスクリーンショット。]

1. [オブジェクト名] 入力フィールドに「ZSAPCONNECTORWEBSERVICE」と入力し、[検索] をクリックします。

[Image: 検索結果のスクリーンショット。]

1. ZSAPCONNECTORWEBSERVICE サービス定義をクリックして選択します。
2. [構成] タブで [サービスの作成] ボタンをクリックします。

[Image: 構成作成サービスのスクリーンショット。]

1. [サービス定義の新しいバインドの構成] ページで、サービス名、新しいバインド名を入力し、[次へ] をクリックします。

[Image: サービス定義のバインドのスクリーンショット。]

1. [プロバイダーのセキュリティ] ページで、[トランスポート チャネル認証] の [ユーザー ID / パスワード] を選択し、[次へ] をクリックします。

[Image: サービス定義構成のバインドのスクリーンショット。]

1. [SOAP プロトコル] ページで、すべての設定をデフォルトのままにして、[次へ] をクリックします。

[Image: SOAP プロトコル ページのスクリーンショット。]

1. [操作の設定] ページで、[完了] をクリックします。

[Image: 操作設定の完了画面のスクリーンショット。]

1. サービスが作成されたら、Web ページ アイコンをクリックして WSDL 生成パラメーターを開きます。

[Image: WSDL パラメーターのスクリーンショット。]

WSDL フレーバーを次のように構成します。

- WSP バージョン: ポリシーなし
- SOAP バージョン: SOAP 1.1
- SOAP スタイル: ドキュメント
- WSDL セクション: AllInOne

1. WSDL フレーバーをクリックして SOAP 1.1 として保存します。 限定

[Image: [保存] のスクリーンショット。]

1. [WSDL 生成] セクションでサービスの WSDL URL を見つけて、そのリンクをコピーします。 例: `http://vhcalnplci.dummy.nodomain:8000/sap/bc/srt/wsdl/flv\_10002A1011D1/bndg\_url/sap/bc/srt/rfc/sap/zsapconnectorwebservice/001/zsapconnectorws/zsapconnectorws?sapclient\=001`

[Image: WSDL URL のスクリーンショット。]

### SAP ECC 7.51 コネクタの Web サービスのアクティブ化

1. SAP ECC 7 にログインし、トランザクション コード SICF を使用して ABAP ワークベンチを入力します。 階層の種類をサービスとしてメンションし、[実行] ボタンをクリックします。

[Image: 階層の種類のスクリーンショット。]

1. **[サービスの定義]** ページで、ZSAPCONNECTORWS サービス名を入力し、[適用] をクリックします。
2. ZSAPCONNECTORWS サービスを選択し、[サービスのアクティブ化] を選択します。

[Image: サービスのアクティブ化のスクリーンショット。]

1. ICF サービスのアクティブ化を確認します。 [はい] をクリックします。

[Image: 確認のスクリーンショット。]

1. **[サービスの定義]** ページで、WSDL サービス名を入力し、[適用] をクリックします。 両方の WSDL サービスのサービスをアクティブ化することを選択します。

[Image: アクティブなサービスのスクリーンショット。]

1. Web サービス コネクタ テンプレートを構成する前に、お気に入りの SOAP クライアント ツールを使用してデプロイされた Web サービスをテストし、適切なデータが返されることを確認する

### MIM または ECMA2Host マシンから Web サービスに接続する

1. SAP Web サービス エンドポイントをインターネットに発行しないようにするには、SAP デモ ラボ ネットワークと MIM または ECMA2Host マシンの間にピアリングを設定します。 この設定により、内部 IP アドレスで Web サービスにアクセスできるようになります。
2. MIM または ECMA2Host マシン上の hosts ファイルに SAP ホスト名と IP アドレスを追加します。
3. ブラウザーから MIM または ECMA2Host マシンで WSDL URL を開き、SAP Web サービスへの接続を確認します。

次のステップでは、この SOAP エンドポイントと公開された BAPI を使用して SAP ECC ユーザーを管理するための [Web サービス コネクタ テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/sap-template) を作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/entitlement-management-private-access"} -->
## Entra Suite シナリオ: エンタイトルメント管理での Entra プライベート アクセスの使用

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/entitlement-management-private-access
- Summary: プライベート アクセスでエンタイトルメント管理を使用する方法について説明します

Microsoft Entra Suite には、最新のリモート作業シナリオでオンプレミスおよびレガシ アプリケーションにアクセスできるユーザーを管理する堅牢なソリューションをデプロイする機能が用意されています。 Microsoft Entra Private Access を使用すると、ユーザーがオンプレミスであるかリモートでアクセスしているかに関係なく、ユーザーがプライベート ネットワーク上の既存の Web アプリ、レガシ アプリ、その他のリソースに安全に接続する方法を最新化できます。 エンタイトルメント管理を使用すると、組織はアクセス要求ワークフロー、アクセス割り当て、レビュー、有効期限を自動化することで、ID とアクセスのライフサイクルを大規模に管理できます。

クラウド アプリ、プロビジョニングまたはフェデレーションをサポートするオンプレミス アプリ、またはセキュリティ グループと同様に、Microsoft Entra Private Access 経由の接続用に構成されたアプリをエンタイトルメント管理に統合できるため、組織はさまざまな種類のリソース間で一貫したガバナンス プロセスを維持できます。

[Image: プライベート アクセスの概念図。]

従来、Entra アプリケーション プロキシは、VPN を必要とせずに、オンプレミスの Web ベースのアプリケーションに安全なリモート アクセスを提供するために使用されてきました。 リモートで作業しているユーザーは、従来は MSSQL、SSH、RDP などのプロトコルに VPN を必要とする Web ベース以外のアプリへのアクセスが必要な場合があります。 これには、次の 2 つの重要な問題があります。

- ほとんどの VPN は、ネットワーク全体にアクセスできます
- 一部の VPN は、従来、クライアントを持つすべてのユーザーにアクセス権を付与し、ユーザーのアクセスの承認された必要性を確認しません。

### 一般的なシナリオ

次のシナリオは、プライベート ネットワーク上のアプリケーションにアクセスできるユーザーを管理することで、Microsoft Entra Suite が環境の最新化にどのように役立つかを示しています。

#### シナリオ 1: 非 Active Directory 統合アプリケーションの VPN 置換

Entra ID Governance では、オンプレミス アプリにアクセスする必要があるユーザーを確立できます。これにより、ユーザーはオンプレミスにいないときに Entra Private Access を介してアプリに安全にアクセスできます。

多くの組織には、プライベート ネットワーク上にアプリケーションがあり、割り当てられたユーザーが組織のネットワークにいる間にそれらのアプリにアクセスできます。 Microsoft Entra のプロビジョニング コネクタを通じて、Entra ID Governance は、LDAP ディレクトリや SQL データベースなどのほとんどのオンプレミス システムでのユーザー アカウントの作成を調整できます。 ​

シナリオに応じて、実際のアプリケーションを表す 2 つまたは 3 つのオブジェクトが Entra に存在します。

- そのアプリケーションのエンドポイントへの Entra プライベート アクセス接続を表すアプリケーション オブジェクトがあります。
- アプリケーションが ID プロバイダーとして Microsoft Entra ディレクトリにフェデレーションされている場合は、SAML、OAuth、OpenID Connect の使用など、アプリケーションのエンドポイントに対するユーザーの認証を表すアプリケーション オブジェクトが存在します。
- アプリケーションでオンプレミスのプロビジョニング エージェント コネクタを使用して LDAP、SQL、PowerShell、SOAP、または REST 経由でプロビジョニングする場合は、そのプロビジョニング統合を表すアプリケーション オブジェクトが存在します。
- アプリケーションで Microsoft Entra によって作成された Active Directory グループが使用されている場合 (以下のシナリオ 3 を参照)、グループが存在します

[Image: シナリオ 1 の概念図。]

関連するアプリケーションのリソースをアクセス パッケージに含めると、ユーザーがパッケージを要求して承認されると、各アプリでアプリ ロールの割り当てを受け取ります。 これにより、アプリにプロビジョニングされ (必要な場合)、Microsoft Entra が要求に応じてアプリのユーザーのフェデレーション トークンを発行し、ユーザーは Entra Private Access を使用してアプリに接続できるようになります。 ユーザーのアクセス パッケージの割り当てが終了すると、そのアカウントがアプリから削除され、アプリに接続する機能も取り消されます。

[Image: VPN の置き換えによるシナリオ 1 の概念図。]

#### シナリオ 2: オンプレミスの Active Directory 統合アプリケーションの VPN 置換

多くの場合、組織は、クラウドとオンプレミスの両方に ID が存在するハイブリッド ユーザー向けに、AD 統合アプリケーションへのセキュリティで保護されたアクセスを可能にする課題に直面しています。 Entra Private Access、エンタイトルメント管理、グループライトバックを利用することで、組織はハイブリッド ユーザーに対して AD 統合オンプレミス アプリへの管理アクセスを実装できます。

Entra のグループは、Entra グループメンバーシップをオンプレミスの AD グループと同期するグループライトバック用に構成されています。 ユーザーは、Entra セキュリティ グループを含む Entra 内のアクセス パッケージの要求を送信することで、プロセスを開始します。 要求が承認されると、ユーザーにアクセス パッケージが割り当てられ、グループに追加されます。

グループの書き戻しによって、ユーザーの Entra グループ メンバーシップは、対応するオンプレミス AD グループに反映されます。 この同期により、オンプレミスの AD グループのメンバーシップは、Entra で行われた変更に従って常に最新の状態に保たれます。 さらに、オンプレミスの AD グループは、ターゲットのオンプレミス アプリケーションへのアクセスを提供するように構成されます。 グループ メンバーシップは、ユーザーがオンプレミス リソースに安全に接続できる条件を定義するプライベート アクセス スコープ ポリシーで構成されています。

ユーザーのアクセスがプロビジョニングされたので、Entra Private Access を使用してオンプレミス アプリケーションに安全に接続できるようになりました。

[Image: シナリオ 2 の概念図。]

#### シナリオ 3: 切断されたアプリの VPN 置換

組織には、プロビジョニング プロトコルや Kerberos や SAML などの先進認証プロトコルをサポートしていないレガシ アプリケーションがある場合があります。 これらのシナリオでは、組織はユーザーをアプリに手動でプロビジョニングし、アプリを依存関係と Entra Private Access プロキシと共に別のネットワーク セグメント (VLAN) に配置できます。 これにより、オンプレミスでもユーザーがアプリに接続できなくなります。

その後、ユーザーは保護されたアプリへのアクセスを要求できます。 承認されると、Entra ID Governance は、アプリ所有者が従業員 [にそのシステム](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-ticketed-provisioning)のアカウントを手動で付与するためのサービス チケット (ServiceNow など) を開きます。 その後、Entra ID ガバナンスは、ユーザーを Entra 内のアプリの表現に割り当てます。

従業員が PC からアプリに接続すると、Entra Private Access は自動的に PC から保護されたアプリへの接続を安全にトンネルします。

アクセスの割り当てが期限切れになると、Entra ID Governance は同様に、アプリ所有者が自分のアカウントを手動で削除するための別のチケットを開き、そのアプリケーションに接続するユーザーの機能を削除します。

[Image: シナリオ 3 の概念図。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/govern-guest-lifecycle-new-project"} -->
## Azure Active Directory Identity Governance によるビジネス パートナーと外部ユーザー向けの新しいガバナンス シナリオを計画する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project
- Summary: 新しいビジネスパートナーや外部ユーザーとのシナリオを始めるための概要を説明します。

::: zone pivot="identity-governance-guest-overview"

### 概要: ビジネス パートナーと外部ユーザーのシナリオの概要

通常、すべてのビジネス プロセスでは、ある時点で、パートナー、請負業者、またはベンダーとの連携が必要になります。 この連携を容易にするために、ビジネス パートナーと外部ユーザーにあなたの組織へのアクセス権が必要となる場合があります。 パートナー、ベンダー、外部ユーザーに関わるビジネス計画には、組織とパートナー間の効果的なコラボレーション、統合、および目標の調整を可能にするテクノロジ ソリューションの設計と実装が含まれます。

Microsoft では、組織との関係に基づいて、次のペルソナを定義しています。

- **従業員。** 組織のフルタイム従業員、パートタイム従業員、または請負業者。
- **ビジネス パートナー。** 企業とビジネス関係を持つ組織。 これらの組織には、共通の目標を達成するために企業と協力するサプライヤー、ベンダー、コンサルタント、戦略的提携先などが含まれます。
- **外部ユーザー。** ビジネス パートナーやコンシューマーなど、組織外部のユーザー。

#### ビジネス プロセスおよびビジネス パートナーと外部ユーザーのシナリオの例

ゲスト シナリオまたは外部アクセス シナリオは、ビジネス パートナーまたは外部ユーザーが組織のリソースと対話する特定のユース ケースであり、組織の Microsoft Entra テナントの 1 つで表現する必要があります。 これらのシナリオは、ビジネス プロセスのほとんどすべての側面に及びます。

次の各ビジネス プロセスと、パートナー計画とやり取りがどのように行われるのかを例として考えてみましょう。 次の表は、これらのプロセスの詳細と、ビジネス パートナーおよび外部ユーザーが関与するシナリオの例を示しています。

| ビジネス プロセス | 定義 | ビジネス パートナーと外部ユーザーの例 |
| --- | --- | --- |
| ビジネス プロセス管理 | 組織のワークフローと運用を改善するための体系的なアプローチ。 | 信用スコアリング機関と提携してローン承認プロセスを効率化する金融サービス会社。 |
| 統合ビジネス計画 | 組織の戦略目標、運用計画、財務予測を調整し、意思決定のための一貫性のある統一されたフレームワークを作成するための総合的なアプローチ。 | 小売企業は、統合された計画プラットフォームを通じて売上予測と在庫レベルをサプライヤーと共有します。 |
| 顧客関係管理 | 組織と顧客とのやり取りを管理するための戦略的なアプローチとシステム。 | ディーラーとのやり取りを調整、サポート、最適化する自動車会社。 |
| サプライ チェーン オーケストレーション | 調達から配送までのすべての段階で効率性、可視性、応答性を確保するためのすべてのサプライ チェーン プロセスの協調管理。 | サプライ チェーンを持ち、サプライヤーやベンダーと連携する必要がある会社。 |
| ビジネス パートナー アカウントのライフサイクル | 組織とその外部ビジネス パートナー間の関係とやり取りを管理するエンド ツー エンドのプロセス。 | ソフトウェア ベンダーと提携して製品の提供を強化するテクノロジ企業。 |
| 他の組織との B2B コラボレーション | 共有リソース、情報、取り組みを通じて共通の目標を達成するための、2 社以上の企業間の戦略的パートナーシップ。 | ベーカリーと提携して双方のビジネスのサービスを強化する地元のコーヒー ショップ。 |

シナリオを理解することは、適切なアクセス制御を設計し、外部の個人との円滑なコラボレーションを確保するのに役立ちます。

### ビジネス パートナーと外部ユーザー向けの新しいガバナンス シナリオの領域

新しいビジネス パートナーと外部ユーザー ソリューションの領域には、通常、次のようなものがあります。 これらは次のとおりです。

[Image: リソースへのアクセスを管理する概念図。]

- [ビジネス要件を把握する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project?pivots=identity-governance-guest-discover) - 外部 ID の現在のライフサイクルとガバナンス プロセスを特定します。 この演習は、適用可能なシナリオ、実現可能性、スコープを決定するのに役立ちます。
- [セキュリティ態勢を決定する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project?pivots=identity-governance-guest-secur) - シナリオごとに組織のセキュリティとコラボレーションのニーズを評価します。
- [ビジネスパートナーと外部ユーザーのオンボーディング](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project?pivots=identity-governance-guest-onboard) - ゲストまたは外部 ID に関するオンボーディングは、組織のシステムにこれらの ID を設定するプロセスです。
- [ビジネスパートナーと外部ユーザーのオフボーディング](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project?pivots=identity-governance-guest-offboard) - ゲストまたは外部 ID に関するオンボーディングは、組織のシステムからこれらの ID を削除するプロセスです。

### ライセンス要件

以下の機能の一部を使用するには、Azure Active Directory Identity Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Azure Active Directory Identity Governance のライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。

::: zone-end

::: zone pivot="identity-governance-guest-discover"

### 検出: ビジネス パートナーと外部ユーザーの現在のライフサイクルとガバナンス プロセスを特定する

外部 ID の現在のライフサイクルとガバナンス プロセスを特定します。 この演習は、適用可能なシナリオ、実現可能性、スコープを決定するのに役立ちます。

[Microsoft Entra ID ガバナンスによる従業員とゲストのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)ことについて、外部 ID に重点を置いて確認する。 ここで説明するプロセスは、ゲスト ユーザー、サプライヤー、その他の外部ユーザーが共同作業を行ったりリソースにアクセスしたりするためにも必要になります。 このドキュメントでは、ガバナンス プロセスを検出するために実行できるアクションについて説明します。

ビジネス パートナーと外部ユーザーのガバナンス シナリオではエンタイトルメント管理が使用されるため、「[エンタイトルメント管理の一般的なシナリオ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios)」も確認する必要があります。 これは、ユーザーのロールに基づくエンタイトルメント管理の一般的なシナリオを提供します。 ソリューションを計画する際にはこれらを考慮する必要があります。

現在の状態を評価する際に考慮すべきその他の領域のガイドとして、次の表を使用することもできます。

| プロセス | 説明 |
| --- | --- |
| 外部コラボレーションを開始するのは誰かを決定する | 一般的に、外部コラボレーションを求めるユーザーは、使用するアプリケーションと、アクセスの終了時期がわかっています。 そのため、外部ユーザーの招待、アクセス パッケージの作成、アクセス レビューの完了を委任されたアクセス許可を持つユーザーを決定します。 |
| ビジネス パートナーと外部ユーザーを列挙する | 外部ユーザーは、パートナーが管理する資格情報をもつ Microsoft Entra B2B ユーザーであることも、ローカルにプロビジョニングされた資格情報をもつ外部ユーザーであることもあります。 通常、これらのユーザーの UserType は Guest です。 |
| メール ドメインと companyName プロパティを検出する | 外部ユーザーのメール アドレスのドメイン名によって外部の組織を特定できます。 |
| 許可リスト、ブロックリスト、エンタイトルメント管理を使用する | 許可リストまたはブロックリストを使用して、組織とのテナント レベルでのコラボレーション、またはブロックを有効にします。 |
| 外部ユーザー アクセスを決定する | 外部ユーザーと組織のインベントリを使用して、これらのユーザーに付与するアクセス権を決定します。 |
| アプリケーションのアクセス許可を列挙する | 外部アクセスを認識できるように、機密性の高いアプリへのアクセスを調査します。 |
| 非公式の共有を検出する | メールとネットワーク プランが有効になっている場合、メールや許可されていないサービスとしてのソフトウェア (SaaS) アプリ経由で共有されているコンテンツを調査できます。 |

詳細については、「[組織内での外部コラボレーションの現在の状態を検出する](https://learn.microsoft.com/ja-jp/entra/architecture/2-secure-access-current-state)」を参照してください

#### 例 - 現在のライフサイクルとガバナンス プロセスを特定する

あなたは活気のあるテクノロジ企業 Contoso の IT 管理者であり、コンサルタント、ベンダー、パートナーなどの外部のビジネス ユーザーを効率的かつ安全にオンボーディングするという課題にたびたび直面しています。 現在のオンボーディング プロセスは断片化され、一貫性がないため、セキュリティの脆弱性と非効率性につながっています。 これに取り組むために、あなたは主な要件を特定し、Microsoft Entra をどのように活用できるかを理解するための検出フェーズに着手します。

[Image: 組織の概念図。]

主な要件には、次のようなものがあります。

- 独自のアクセス レベルを必要とするさまざまな部門による多様なゲスト オンボーディングのニーズ。
- ゲスト ユーザーが自分のタスクを実行するために必要な最小限の特権を持っていることを確認することは重要であり、機密データを保護するために堅牢な条件付きアクセス ポリシーと多要素認証が必要です。
- IT 管理者と外部ユーザーの両方にとってシームレスで使いやすいオンボーディング プロセス。 外部ユーザーは、不要な遅延なしに、必要なリソースにすばやく簡単にアクセスできる必要があります。
- Microsoft Teams や SharePoint などの既存のコラボレーション ツールとの統合、およびセルフサービス サインアップ (SSSU) のオプション
- ゲスト ユーザーのアクティビティを定期的に監視し、アクセスの有効期限を設定し、定期的なアクセス レビューによってゲスト アクセスが長期にわたって適切な状態を維持するようにすることで、ゲストを管理する機能。 詳細については、「[Microsoft Entra ID Governance を使用して従業員とゲストのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)」および「[組織内での外部コラボレーションの現在の状態を検出する](https://learn.microsoft.com/ja-jp/entra/architecture/2-secure-access-current-state)」を参照してください

これらの重要な要件を念頭に置いて、考慮すべき 2 つの点を次に示します。

- 外部ユーザーをテナントにオンボードする
- 外部ユーザーにリソースへのアクセスを許可する

ビジネス ケースに応じて、さまざまなオプションがあります。 外部ユーザーのオンボーディングと使用可能なオプションについて詳しく見ていきましょう。

### 次のステップ

::: zone-end

::: zone pivot="identity-governance-guest-secure"

### セキュリティ態勢: ビジネス パートナーと外部ユーザーのセキュリティ態勢を決定する

外部アクセスのガバナンスを検討するときは、組織のセキュリティとコラボレーションのニーズをシナリオ別に評価します。 まずは、エンド ユーザーの日常的なコラボレーションに対する IT チームの制御レベルから始めることができます。 規制が非常に厳しい業界の組織では、IT チームによる管理がより多く必要になる場合があります。

次に例を示します。

- 防衛関連の請負業者には、外部ユーザー、そのアクセス権、アクセス権の削除を明確に特定して文書化する要件がある場合があります。
- コンサルティング機関は、特定の機能を使用して、エンド ユーザーが共同作業を行う外部ユーザーを特定できるようすることができます。
- 銀行の契約社員は、ソフトウェア会社の契約社員よりも多くの制御を必要とする場合があります

[Image: IT チームの完全な制御からエンド ユーザーのセルフサービスまでの範囲を示す棒グラフ。]

注

コラボレーションに対する管理を厳しくすると、IT 予算の増加、生産性の低下、ビジネス成果の遅延につながる可能性があります。 公式のコラボレーション チャネルが煩わしいと認識されると、エンド ユーザーは公式チャネルを回避する傾向があります。 たとえば、エンド ユーザーがセキュリティで保護されていないドキュメントを電子メールで送信したりします。

#### シナリオベースの計画

IT チームは、パートナーにアクセス権を委任して、従業員がパートナーと共同作業できるようにすることができます。 このような委任は、知的財産を保護するための十分なセキュリティを維持しながら行われる場合があります。

従業員とビジネス パートナーのリソースへのアクセスを評価するのに役立つ組織のシナリオをまとめ、評価します。 金融機関には、アカウント情報などのリソースへの従業員のアクセスを制限するコンプライアンス標準がある場合があります。 逆に、同じ機関で、マーケティング キャンペーンなどのプロジェクトに対して、委任されたパートナー アクセスを有効にできます。

[Image: パートナーのセルフサービスへのアクセスを管理する IT チームのバランスの図。]

##### シナリオに関する考慮事項

次のリストを使用して、アクセス制御のレベルを測定します。

- 情報の機密性と、その露出に関連するリスク
- 他のエンド ユーザーに関する情報へのパートナー アクセス
- セキュリティ侵害の被害コストと、一元管理の負担やエンドユーザーの不便との兼ね合い

組織ではまずコンプライアンス目標を達成するために厳しい管理を徹底し、その後、必要に応じて一部の管理をエンドユーザーへ委任していくことができます。 組織内には同時に複数のアクセス管理モデルが存在する場合があります。

#### アーキテクチャに関する考慮事項

適切なセキュリティ アーキテクチャ設計は、セキュリティで保護されたビジネス パートナーと外部ユーザーのシナリオを確保するうえで不可欠な要素です。 セキュリティ プランのドラフトを作成する際には、さまざまな種類の推奨アーキテクチャについて理解しておく必要があります。 Microsoft Identity Governance を使用する推奨アーキテクチャは次のとおりです。

- [従業員とコラボレーション重視のアーキテクチャに関する考慮事項](https://learn.microsoft.com/ja-jp/entra/architecture/external-identity-deployment-architectures#workforce-and-collaboration-oriented-architecture) - 従業員が外部組織のビジネス パートナーと共同作業できるようになります。
- [ビジネス パートナーの分離アクセス](https://learn.microsoft.com/ja-jp/entra/architecture/external-identity-deployment-architectures#isolated-access-for-business-partners) - 外部ユーザーを組織のテナントから分離します

##### 推奨ドキュメント

最後に、次のドキュメントを確認してください。 このドキュメントを確認すると、ビジネス パートナーや外部のユーザー シナリオで使用できるセキュリティ プランを考案して作成できます。

- [Microsoft Entra を使用した Microsoft Entra 外部 ID デプロイ アーキテクチャ](https://learn.microsoft.com/ja-jp/entra/architecture/external-identity-deployment-architectures)
- [セキュリティで保護された外部コラボレーション](https://learn.microsoft.com/ja-jp/entra/architecture/1-secure-access-posture)
- [Microsoft Entra B2B コラボレーションのデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/architecture/secure-external-access-resources)。

### 次のステップ

::: zone-end

::: zone pivot="identity-governance-guest-onboard"

### オンボード: ビジネスパートナーと外部ユーザーのオンボーディング

ビジネス パートナーと外部ユーザーのオンボーディングは、ID およびアクセス管理の重要な側面であり、組織内のセキュリティ、コンプライアンス、運用効率を維持するのに役立ちます。 ビジネス パートナーと外部ユーザーのオンボーディングは、次のように分類できます。

- 外部パートナーを追加するためのオンボーディング プロセスを開発する。
- 外部ユーザーをシステムに追加するためのオンボーディング プロセスを開発する。

#### ビジネス パートナーのオンボーディング プロセス

次の項目は、組織のビジネス パートナーをオンボードする際に考慮すべき一般的な手順の一覧です。

- ビジネス パートナーとの共同作業の開始日を決定します。
- 具体的な開始日時を関連するすべての部門に通知します。
- ビジネス パートナーによるすべてのシステム (ポータル、ツール、API) へのアクセスの開始を調整します
- パートナーのリンクされたアカウントが追加され、ロールと割り当てが承認されます

#### 外部ユーザーのオンボーディング プロセス

次の項目は、組織の外部ユーザーをオンボードする際に考慮すべき一般的な手順の一覧です。

- 開始日を決定します。
- 個々のユーザー アクセスをシステムに追加するよう IT 部門に通知します。 これは、アクセス パッケージと自己要求を使用して自動化できます。
- 実行したオンボーディング手順を記録します。
- 人事、IT、および関連するすべての部門から最終承認を得て、オンボーディングに関するすべての側面が完了していることを確認します。

### エンタイトルメント管理を使用してオンボーディングを容易にする

エンタイトルメント管理では、カタログ、アクセス パッケージ、およびポリシーを使用して、次の処理を行います。

- リソースにアクセスできるユーザーを制御する
- ユーザーに自動的にアクセス権を付与する
- ユーザーのアクセス権を削除する
- アクセス パッケージを作成する権限を、管理者以外の担当者に委任できます。
- 接続先の組織を選択して、その組織のユーザーがアクセス権を要求できるようにすることができます。

詳細については、「[エンタイトルメント管理とは](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)」を参照してください

#### カタログ、アクセス パッケージ、ポリシー

エンタイトルメント管理では、アクセス パッケージに複数のポリシーを設定でき、各ポリシーでは、ユーザーがアクセス パッケージへの割り当てを取得する方法と、その期間を設定します。 エンタイトルメント管理では、ビジネス パートナーと外部ユーザーをオンボードし、そのアクセス権とアカウントをテナントに追加するように構成できます。

一般的なアクセス パッケージには、次の処理が含まれます。

- パッケージに関連付けられているすべてのリソースへのアクセス権を追加する
- 必要なすべてのグループにユーザーを追加する
- ゲスト ユーザー ディレクトリにアカウントを追加する
- コンプライアンスのために監査ログを使用する
- オンボーディングが成功したことを確認する通知を送信する

カタログは、リソースとアクセス パッケージのコンテナーです。 関連するリソースとアクセス パッケージをグループ化したい場合は、カタログを作成できます。 たとえば、Contoso などの別の組織と取引する組織用に、ビジネス パートナー カタログを作成できます。 このカタログ内で、アクセス パッケージを作成できます。 アクセス パッケージを使用すると、リソースとポリシーを 1 回だけ設定して、アクセス パッケージの存続期間中にアクセスを自動的に管理できます。 これらのアクセス パッケージは、Contoso 内のさまざまな外部ユーザーとパートナー、および Contoso 組織全体に合わせて調整できます。 たとえば、Contoso ベンダー用、Contoso 請負業者用、Contoso 組織用のアクセス パッケージを用意することができます。 詳細については、「[エンタイトルメント管理でリソースのカタログを作成して管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)」を参照してください

アクセス パッケージを使用すると、リソースとポリシーを 1 回だけ設定して、アクセス パッケージの存続期間中にアクセスを自動的に管理できます。 すべてのアクセス パッケージは、カタログという名前のコンテナーに配置する必要があります。 アクセス パッケージを使うと、カタログにある複数のリソースのロールにアクセスを割り当てることができます。 すべてのアクセス パッケージには、それらにユーザーを割り当てるためのポリシーが少なくとも 1 つ必要です。 詳細については、「[エンタイトルメント管理でアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」を参照してください

ポリシーは、アクセス パッケージを要求できるユーザーを指定するほか、承認とライフサイクルの設定、またはアクセスを自動的に割り当てる方法も指定します。

詳細については、「[エンタイトルメント管理を使用し、外部ユーザーをオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard-external-user)」を参照してください

##### ビジネス パートナーと外部ユーザーにオンボーディング アクセスを提供する

エンタイトルメント管理を使用すると、指定した組織のユーザーがアクセス パッケージをセルフサービスで使用できるようにするポリシーを定義できます。 そのポリシーには、承認が必要かどうか、アクセス レビューが必要かどうか、およびそのアクセスの有効期限が含まれます。

詳細については、「[エンタイトルメント管理で外部ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users)」を参照してください

具体的な例については、「[チュートリアル - 承認プロセスを通じて Microsoft Entra ID に外部ユーザーをオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard-external-user)」を参照してください

#### ライフサイクル ワークフローを使用してオンボーディング タスクを支援する

ライフサイクル ワークフローは Identity Governance 機能です。組織はこれを使用して、次の 3 つの基本的なライフサイクル プロセスを自動化することで、Microsoft Entra ユーザーを管理できます:

- **参加者**: 個人がアクセスを必要とする範囲に入るとき。 たとえば、会社や組織に参加する新入社員です。
- **異動者**: 個人が組織内の境界間を移動するとき。 この移動には、より多くのアクセスまたは認可が必要になる場合があります。 たとえば、マーケティングに所属していたユーザーが、営業組織のメンバーになった場合などです。
- **退職者**: 個人がアクセスを必要とする範囲から外れるとき。 この移動には、アクセスの削除が必要になる場合があります。 たとえば、退職する従業員や解雇された従業員などです。

ワークフローには、ライフサイクルの遷移に合わせてユーザーに対して自動的に実行される特定のプロセスが含まれています。 ワークフローは、[タスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)と[実行条件](https://learn.microsoft.com/ja-jp/entra/id-governance/understanding-lifecycle-workflows#understanding-lifecycle-workflows)で構成されています。

ビジネス パートナーと外部ユーザーが作業を開始できるようにするタスクの多くは、ライフサイクル ワークフローを使用して自動化できます。 詳しくは、「[ライフサイクル ワークフローとは](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)」を参照してください

これらのタスクやその他のタスクを自動化する方法の詳細については、「[従業員とゲストのオンボーディング タスクを自動化する](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-onboard-custom-workflow-portal)」を参照してください

#### 直接割り当てを使用して追加リソースを反復処理する

ゲスト ユーザーに割り当てる必要がある追加要件があるかもしれません。 これは、アクセス パッケージとエンタイトルメント管理を使用して実行できます。

たとえば、通常のユーザーに割り当てられているアクセス パッケージがあり、同様のパッケージをゲスト ユーザーにも割り当てたい場合があります。 エンタイトルメント管理を使用すると、ゲスト ユーザーをこれらのアクセス パッケージに割り当てることができます。 「[エンタイトルメント管理でアクセス パッケージの割り当てを表示、追加、削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)」を参照してください

既存のパッケージに触れずに新しいパッケージを作成し、そのパッケージにゲスト ユーザーを割り当てることができます。 詳細については、以下を参照してください。

- [アクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)
- [エンタイトルメント管理でアクセス パッケージの自動割り当てポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)
- [エンタイトルメント管理でアクセス パッケージのライフサイクル設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy)

以下のセクションでは、ゲスト ユーザーをオンボードするさまざまな方法の例を示します

#### 例 - エンタイトルメント管理を使用したユーザーのプロビジョニング

IT 管理者として、Fabrikam の外部コンサルタントをオンボードして共同作業する必要があるプロジェクトを特定しました。 アクセス管理、承認ワークフロー、ライフサイクル管理を自動化することが重要です。 Microsoft Entra のエンタイトルメント管理を使用して、複数のリソース (グループ、アプリケーション、SharePoint サイトなど) をバンドルできるアクセス パッケージを作成し、アクセス権が付与される前に適切な個人がアクセス要求を確認して承認することを保証する承認ワークフローを含めて、アクセスの期間を設定します。

コンサルタントに招待を送信すると、コンサルタントはアクセス パッケージを受け入れるためのリンクが記載されたメールを受信します。 コンサルタントの一人である John は、リンクをたどり、ID を検証し、数分以内に必要なリソースにアクセスできるようになります。 オンボーディング プロセスはスムーズかつ安全で、コンサルタントはすぐに共同作業を開始できます。 プロジェクトは遅延なく開始され、Contoso と Fabrikam 間の生産的なパートナーシップが確保されます。

[Image: エンタイトルメント管理を使用した招待の概念図。]

詳細については、以下を参照してください:

- [エンタイトルメント管理を使用し、外部ユーザーをオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard)
- [エンタイトルメント管理でアクセス パッケージの自動割り当てポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)
- [チュートリアル - 承認プロセスを通じて Microsoft Entra ID に外部ユーザーをオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard-external-user)
- [Microsoft Entra の展開シナリオ - 従業員やゲストのオンボーディング、ID、すべてのアプリを対象としたアクセス ライフサイクル ガバナンス](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-scenario-workforce-guest)

#### 例 - エンド ユーザー主導のコラボレーション

別の設計プロジェクトでは、設計チームのマネージャーから IT 管理者であるあなたに、Global Solutions の John Doe を共同作業に加えるよう依頼がありました。 主な目的は、ユーザーをディレクトリに招待し、ディレクトリに参加させて共同作業を行うことです。 外部ユーザーの John のメール アドレスを使用して、彼をゲスト ユーザーとして招待します。 メールによる招待はシンプルかつ柔軟性があり、Gmail や Microsoft アカウントなどのソーシャル ID など、さまざまなドメインや ID プロバイダーのユーザーを招待できます。 John は自分の資格情報を使用して安全にサインインすることで、パスワードのメンテナンスやアカウントのライフサイクル管理が不要になり、オンボーディング プロセスが簡素化されます。

[Image: B2B を使用した招待の概念図。]

詳細については、「[Microsoft Entra 管理センターで B2B コラボレーション ユーザーを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)」および「[外部コラボレーションの設定を構成する](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)」を参照してください

#### 例 - 直接割り当てを使用して追加リソースを反復処理する

IT 管理者としてあなたは、アクセス要求をバイパスし、特定のユーザーをアクセス パッケージに直接割り当てて、外部チームに即時アクセスを許可する必要があります。 アクセス パッケージに最初のアクセス パッケージ割り当てポリシーを作成します。 アクセス パッケージのポリシーを確認し、外部ユーザーを直接追加することが許可されていることを確認します。

すべての準備が整ったところで、Emma は割り当てのタブに移動しました。彼女は外部チーム メンバーのメール アドレスを入力し、正しくリストされていることを確認しました。 最終確認した後、彼女は [割り当て] ボタンをクリックしました。

ほぼ即座に、外部パートナーは招待を受け取りました。 彼らはシームレスにディレクトリに参加し、遅延なく必要なリソースにアクセスできるようになりました。 この効率的な設定により、両チームはすぐに共同作業を開始できるようになり、生産的で革新的な環境が構築されました。 詳細については、以下を参照してください。

- [アクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)
- [エンタイトルメント管理でアクセス パッケージの自動割り当てポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)
- [エンタイトルメント管理でアクセス パッケージのライフサイクル設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy)

### 次のステップ

::: zone-end

::: zone pivot="identity-governance-guest-offboard"

### オフボード: ビジネス パートナーと外部ユーザーの効率的なオフボーディング。

ビジネス パートナーと外部ユーザーのオフボーディングは、ID およびアクセス管理の重要な側面であり、組織内のセキュリティ、コンプライアンス、運用効率を維持するのに役立ちます。 ビジネス パートナーと外部ユーザーのオフボーディングは、次のように分類できます。

- 外部パートナーを削除するためのオフボーディング プロセスを開発する。
- システムから外部ユーザーを削除するためのオフボーディング プロセスを開発する。

#### ビジネスパートナーの契約終了手続き

次の項目は、組織のビジネス パートナーをオフボードする際に考慮すべき一般的な手順の一覧です。

- ビジネス パートナーとの共同作業の終了日を決定します。
- 具体的な終了日時を関連するすべての部門に通知します。
- ビジネス パートナーによるすべてのシステム (ポータル、ツール、API) へのアクセスの終了を調整します
- パートナーのリンクされたアカウントが削除され、ロールと割り当てが取り消されます
- パートナーと共有しているデータを確認し、保持する必要があるデータや安全に削除する必要があるデータを判断します。
- パートナーのシステムから専有データや機密データを収集します
- データの削除が実行され、コンプライアンスが確保されていることを確認します。

#### 外部ユーザーのオフボーディング プロセス

次の項目は、組織の外部ユーザーをオフボードする際に考慮すべき一般的な手順の一覧です。

- 終了日を決定します。
- 保留中の成果物またはタスクが完了していることを確認します。
- 個々のユーザー アクセスをシステムから削除するよう IT 部門に通知します。 これは、アクセス パッケージを使用して自動化できます。
- 外部ユーザーが所有するデータが転送または返却されたことを確認します。
- 外部ユーザー固有のすべてのアカウントが無効になっており、同じ組織の他のユーザーに影響がないことを確認します。
- 実行したオフボーディング手順を記録します。
- 人事、IT、および関連するすべての部門から最終承認を得て、オフボーディングに関するすべての側面が完了していることを確認します。

#### エンタイトルメント管理を使用してオフボーディングを容易にする

エンタイトルメント管理では、アクセス パッケージに複数のポリシーを設定でき、各ポリシーでは、ユーザーがアクセス パッケージへの割り当てを取得する方法と、その期間を設定します。 エンタイトルメント管理では、ゲスト ユーザーの最後のアクセス パッケージ割り当ての有効期限が切れたときにゲスト ユーザーを自動的にオフボードし、テナントからアクセス権とゲスト ユーザー アカウントを削除するように構成できます。

アクセス パッケージの有効期限が切れたときに、オフボーディング プロセスには次の処理が含まれている必要があります。

- 有効期限切れのパッケージに関連付けられたすべてのリソースへのアクセスを取り消す
- メンバーになっているグループからユーザーを削除する
- ゲスト ユーザー ディレクトリからアカウントを削除する
- コンプライアンスのために監査ログを使用する
- オフボーディングが成功したことを確認する通知を送信する

詳細については、「[エンタイトルメント管理で外部ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users)」を参照してください

### ライフサイクル ワークフローを使用してオフボーディング タスクを支援する

ライフサイクル ワークフローは ID ガバナンス機能です。組織はこれを使用して、いくつかの基本的なライフサイクル プロセスを自動化することで、Microsoft Entra ユーザーを管理できます。

ワークフローには、ライフサイクルの遷移に合わせてユーザーに対して自動的に実行される特定のプロセスが含まれています。 ワークフローは、[タスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)と[実行条件](https://learn.microsoft.com/ja-jp/entra/id-governance/understanding-lifecycle-workflows#understanding-lifecycle-workflows)で構成されています。

詳細については、「[従業員の在籍最終日の後のオフボーディング タスクを Microsoft Entra 管理センターで自動化する](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-scheduled-leaver-portal)」を参照してください

#### 例 - ゲスト アカウントのオフボーディング

John は、アクセス パッケージの有効期限が切れたゲストです。 システムはそのパッケージにリンクされているすべてのリソースへの John のアクセス権を取り消します。 John は所属しているすべてのグループから削除されます。 最後のアクティブ パッケージの有効期限が切れると、John のアカウントはゲスト ユーザー ディレクトリから削除されます。

詳細については、「[アクセス レビューを使用してユーザーとゲスト ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-access-review)」および「[従業員の在籍最終日の後のオフボーディング タスクを Microsoft Entra 管理センターで自動化する](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-scheduled-leaver-portal)」を参照してください

### 次のステップ

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/govern-the-employee-lifecycle"} -->
## Microsoft Entra ID ガバナンス を使用して従業員のライフサイクルを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle
- Summary: ID ライフサイクル管理の概要と、従業員のライフサイクルを管理する目的について説明します。

Identity Governance により、組織は、生産性（例として、従業員が組織に加わったときに必要なリソースにどのくらい速くアクセスできるか）のバランスを達成するのに役立ちます。 *セキュリティ* (従業員の雇用形態の変更などによって、時間の経過に伴いアクセス権をどのように変更すべきか) とのバランスを取ることができます。

### ID ライフサイクル管理

**アイデンティティ ライフサイクル管理** はアイデンティティ ガバナンスの基盤であり、大規模に効果的なガバナンスを実現するには、アプリケーション向けのアイデンティティ ライフサイクル管理インフラストラクチャを最新化する必要があります。 ID ライフサイクル管理が目指すのは、組織に属する個人のデジタル ID ライフサイクル プロセス全体の自動化と管理です。

[Image: プロビジョニングにおける、Microsoft Entraと他のソースおよびターゲットとの関係性の図。]

### デジタル ID とは

デジタル ID は、1 つ以上のコンピューティング リソース (オペレーティング システムやアプリケーションなど) によって使用されるエンティティに関する情報です。 これらのエンティティは、人や組織、アプリケーション、デバイスを表す場合があります。 この ID は通常、それに関連付けられている属性 (名前や識別子など) とプロパティ (アクセス管理に使用されるロールなど) によって記述されます。 これらの属性は、システムで、だれが何にアクセスできるかや、だれがそのリソースの使用を許可されているかなどの判定を行うときに役立ちます。

### デジタル ID のライフサイクル管理

デジタル ID の管理は複雑な作業です。デジタルな表現に、対応する実世界の物事 (組織の従業員としての人と組織との関係など) を関連付けるとなればなおさらです。 小規模な組織では、ID を必要とする個人のデジタル表現を維持することは、手動のプロセスになる可能性があります。 たとえば、だれかが採用されたり、請負業者が到着したりしたときは、IT スペシャリストがそのアカウントをディレクトリ内に作成し、必要なアクセス権を割り当てることができます。 一方、中規模および大規模な組織では、自動化を使用することで、スケーリングの効果を高め、ID を正確に管理することができます。

組織で ID ライフサイクル管理を確立するためのプロセスでは、通常、次のステップに従います。

1. 記録システム (組織が信頼できるとして扱うデータ ソース) が既に存在するかどうかを判定します。 たとえば、組織に Workday や SuccessFactors などの人事システムがある場合、そのシステムが、従業員とそのプロパティ (従業員の名前や部署など) の一部の最新リストを提供する際の正式なものになります。 また、Exchange Online などのメール システムは、追加属性である従業員のメール アドレスに対して正式なものになったりします。
2. これらの記録システムを Microsoft Entra ID と接続し、Microsoft Entra ID の既存のユーザーとレコードのシステムの間の不整合を解決します。 たとえば、Microsoft Entra ID には、今は組織に所属していない元従業員のユーザー アカウントなど、現在使用されていないデータが設定されている可能性があります。
3. Microsoft Entra ID に適切なユーザーが割り当てられたら、アプリケーションで使用される 1 つ以上のディレクトリとデータベースに Microsoft Entra ID を接続し、それらのディレクトリと Microsoft Entra ID の記録データ システムのコピーとの間の不整合を解決します。 たとえば、過去に切断されたアプリケーションのディレクトリに、元従業員のアカウントなどの古いデータが存在する場合があります。
4. 記録システムが存在しない場合に、どのようなプロセスを使用すれば信頼できる情報を提供できるかを確認します。 たとえば、ビジターのデジタル ID が存在するが、組織にはビジターのためのデータベースがない場合は、ビジターのデジタル ID がいつ必要なくなるかを判定するための代わりの方法を見つけることが必要になる可能性があります。
5. 更新が必要なディレクトリまたはデータベースのそれぞれに対し、記録システムや他のプロセスから変更が Microsoft Entra ID を介してレプリケートされるようにします。

### 従業員や組織と関係がある個人を表現するための ID ライフサイクル管理

従業員や、組織との関係を持つその他の個人 (請負業者や学生など) のための ID ライフサイクル管理を計画する場合、多くの組織は "入社、異動、退社" を次のプロセスとしてモデル化します。

- 参加 - 個人がアクセス権が必要なスコープに入ると、用途ごとに ID が必要となるため、デジタル ID がまだ利用できない場合は、新たに作成する必要があります
- 移動 - 個人が境界を越えて移動するとき、新たなアクセスの認可をその個人のデジタル ID に追加したり、そこから削除したりする必要があります
- 離脱 - 個人がアクセス権が必要なスコープから離脱すると、アクセス権を削除する必要があり、その後は監査やフォレンジクス以外の用途では、その ID は不要になります

たとえば、新しい従業員が組織に参加していて、その従業員が組織に所属したことがない場合、その従業員には、Microsoft Entra ID のユーザー アカウントとして表される新しいデジタル ID が必要です。 このアカウントの作成が "入社" プロセスに該当します。これは、新しい従業員の始業日時を指定できる記録システム (Workday など) があれば、自動化することができます。 その後、組織内で、ある従業員が営業からマーケティングに異動することになったとしましょう。これは "異動" プロセスに該当します。 この異動では、営業組織で持っていた (必要なくなった) アクセス権の削除と、マーケティング組織内の (新しく必要になった) アクセス権の付与が必要になります。

アカウントのプロビジョニングは、ID 検証と資格情報の登録とは別です。 従業員のオンボードの場合、ライフサイクル ワークフローの本人確認テンプレート (プレビュー) では、採用前の本人確認や新入社員の資格情報の登録がサポートされています。 構成設定と登録の制約については、[「本人確認を使用したユーザーのオンボード (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification)を参照してください。 この従業員ジャーニーをゲスト アカウントに適用する前に、ゲストの利用資格を個別に確認してください。

### ゲストのための ID ライフサイクル管理

パートナー、サプライヤー、その他のゲストが共同作業を行ったり、リソースにアクセスしたりできるようにするために、追加の ID にも同様のプロセスが必要です。 Microsoft Entra エンタイトルメント管理では、組織のリソースへのアクセス権を必要とする組織外のユーザーと共同作業を行うために必要なライフサイクル管理が、Microsoft Entra 外部 ID 企業間 (B2B) を利用して実現されます。 Microsoft Entra B2B では、外部ユーザーは自分のホーム ディレクトリまたは ID プロバイダーに対して認証を行いますが、組織のディレクトリに表示されます。 組織のディレクトリに表示されることにより、ユーザーにリソースへのアクセスを割り当てることができます。 組織に属していない個人は、エンタイトルメント管理を通じてアクセス権をリクエストし、必要に応じて自分のデジタル ID を作成することができます。 ユーザーがアクセス権を失ったとき、それらのデジタル ID は自動的に削除されます。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/identity-governance-use-cases"} -->
## Microsoft Entra ID ガバナンスのユース ケース

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/identity-governance-use-cases
- Summary: この記事では、Microsoft Entra ID ガバナンスのユース ケースについて説明します。

Microsoft Entra ID ガバナンスを使うと、セキュリティや従業員の生産性に対す組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 このバランスを実現するには、ID ガバナンスに関する以下のユース ケースを考慮する必要があります。

### Microsoft Entra ID ガバナンスのユース ケース:

典型的な ID ガバナンスのユース ケースは次のとおりです。

- **[従業員、ゲスト、パートナーのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)** - 従業員のライフサイクルの管理、または **ID ライフサイクル管理**は、Identity Governance の基盤です。効果的なガバナンスを大規模に行うためには、アプリケーションの ID ライフサイクル管理インフラストラクチャの最新化が必要です。 パートナー、サプライヤー、その他のゲストが共同作業を行ったり、リソースにアクセスしたりできるようにするために、追加の ID にも同様のプロセスが必要です。
- **[アプリケーションへのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)** - - 組織には、ユーザーの ID の作成時にそのユーザー用に最初にプロビジョニングしたアクセス権を上回るアクセス権を管理するプロセスが必要です。 さらに、企業組織では、アクセス ポリシーと管理を継続的に開発し適用できるように、効率的なスケールが可能でなければなりません。 アプリケーションに固有のアクセス権を管理するための組織のコントロールです。

これらのユース ケースは、組織内のセキュリティ、コンプライアンス、効率的なユーザー管理を維持する上での ID ガバナンスの広さと重要性を示しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/least-privileged"} -->
## Microsoft Entra ID ガバナンス での最小限の特権について

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/least-privileged
- Summary: この記事では、最小限の特権の概念と、それが Microsoft Entra ID ガバナンス とどのように関連しているかについて説明します。

ID ガバナンス戦略を採用する前に対処する必要がある 1 つの概念は、最小特権 (POLP) の原則です。 最小権限とは、IDガバナンスにおける原則の1つであり、人間のユーザー、アプリケーション、エージェントを含むIDに対して、それぞれの職務の遂行に必要な最小限のレベルのアクセス権と権限のみを付与することを指します。 この考え方は、ユーザー、エージェント、またはアプリケーションが作業を完了できるようにアクセス権を制限するだけでなく、攻撃者によって悪用されたり、セキュリティ侵害につながる可能性のある不要な特権を最小限に抑えたりすることです。

Microsoft Entra ID ガバナンス に関しては、最小限の特権の原則を適用すると、セキュリティの強化とリスクの軽減に役立ちます。 このアプローチにより、ID には、ロールと責任に関連するリソース、データ、アクションにのみアクセス権が付与され、それ以上のアクセス権は付与されません。

### 最小限の特権の原則の主要な概念

- **必要なリソースへのアクセスのみ:** ユーザー、アプリケーション、エージェントには、タスクを実行する真のニーズがある場合にのみ、情報とリソースへのアクセス権が付与されます。 これにより、機密データへの不正アクセスを防ぎ、セキュリティ侵害の潜在的な影響を最小限に抑えます。 従業員とビジネス ゲストの場合、ユーザー プロビジョニングを自動化することで、不要なアクセス権の付与を減らすことができます。 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)は、組織が基本的なライフサイクル プロセスを自動化してMicrosoft Entra ユーザーを管理できるようにする ID ガバナンス機能です。
- **Role-Based Access Control (RBAC):** アクセス権は、ユーザーの特定のロールまたはジョブ機能に基づいて決定されます。 各ロールには、その責任を果たすために必要な最小限のアクセス許可が割り当てられます。 [Microsoft Entra のロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview) は Microsoft Entra リソースへのアクセスを管理し、エンタイトルメント管理を使用して、独自およびサード パーティのアプリケーション向けのロール アプローチを実装できます。
- **Just-In-Time 特権:** アクセス権は、必要な期間だけ付与され、不要になった場合は取り消されます。 これにより、攻撃者が過剰な特権を悪用する機会が減ります。 [Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) は、組織内の重要なリソースへのアクセスを管理、制御、監視し、Just-In-Time アクセスを提供できる、Microsoft Entra IDのサービスです。
- **定期的な監査とレビュー:** ユーザーが付与されたアクセス権を引き続き要求できるように、ユーザー アクセスとアクセス許可の定期的なレビューが行われます。 これは、最小限の特権の原則からの逸脱を特定して修正するのに役立ちます。 Microsoft Entraの一部[であるMicrosoft Entra IDのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)により、組織はグループ メンバーシップ、エンタープライズ アプリケーションへのアクセス、ロールの割り当て、アプリケーションから取り込まれるアクセス許可を効率的に管理できます。 ユーザーのアクセスを定期的にレビューし、適切なユーザーのみが継続的なアクセス権を持っていることを確認できます。
- **既定の拒否:** 既定の方法はアクセスを拒否することであり、アクセスは承認された目的でのみ明示的に付与されます。 これは、不要な特権が付与される可能性がある "既定の許可" アプローチとは対照的です。
- **委任:**[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview) は、組織がアクセス要求ワークフロー、アクセス割り当て、レビュー、有効期限を自動化することで、ID とアクセスのライフサイクルを大規模に管理できるようにする ID ガバナンス機能です。 これには、マネージャー、スポンサー、リソース所有者など、関連する意思決定者に承認タスクとレビュー タスクを割り当てることが含まれます。管理者は、サブジェクトの職務またはタスクが変更されたときにアクセスが不要になったタイミングを確認できます。

最小限の特権の原則に従うことで、組織はセキュリティの問題のリスクを軽減し、アクセス制御がビジネス ニーズに合っていることを確認できます。

### Identity Governance の機能で管理するための最小特権ロール

Identity Governance で管理タスクを実行するには、最小特権ロールを使用するのがベスト プラクティスです。 必要に応じて Microsoft Entra PIM を使用してロールをアクティブ化し、これらのタスクを実行することをお勧めします。 Identity Governance の機能を構成するための最小特権[ディレクトリ ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)を次に示します。

| 特徴量 | 最小特権役割 |
| --- | --- |
| 特権管理 | アイデンティティ ガバナンス管理者 |
| アクセスレビュー | ユーザー管理者 (特権ロール管理者を必要とする Azure または Microsoft Entra ロールのアクセス レビューを除く) |
| ライフサイクル ワークフロー | ライフサイクル ワークフロー管理者 |
| Privileged Identity Management | 特権ロール管理者 |
| 使用条件 | セキュリティ管理者または条件付きアクセス管理者 |

注

エンタイトルメント管理の最小特権ロールは、ユーザー管理者ロールから Identity Governance 管理者ロールに変更されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/migrate-from-sap-idm"} -->
## ID 管理シナリオの SAP IDM から Microsoft Entra への移行

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/migrate-from-sap-idm
- Summary: 以前は SAP IDM を使用していた組織向けに、SAP SuccessFactors やその他のソースから ID を Microsoft Entra ID に取り込み、それらの ID をプロビジョニングし、SAP ECC、SAP S/4HANA、その他の SAP および SAP 以外のアプリケーションへのアクセスを付与するための詳細な手順について説明します。

ビジネス アプリケーションに加えて、SAP は、[SAP Cloud Identity Services](https://pages.community.sap.com/topics/cloud-identity-services) や [SAP Identity Management](https://pages.community.sap.com/topics/identity-management) (SAP IDM) など、さまざまな ID およびアクセス管理テクノロジを提供し、お客様が SAP アプリケーション内で ID を維持できるようにしています。 組織がオンプレミスにデプロイする SAP IDM では、SAP R/3 デプロイ用に ID およびアクセス管理を以前から提供しています。 SAP は、[SAP Identity Management のメンテナンスを終了します](https://community.sap.com/t5/technology-blogs-by-sap/preparing-for-sap-identity-management-s-end-of-maintenance-in-2027/ba-p/13596101)。 SAP Identity Management を使用していた組織向けに、[Microsoft](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/microsoft-and-sap-collaborate-to-modernize-identity-for-sap/ba-p/4056600) と [SAP](https://community.sap.com/t5/technology-blogs-by-sap/update-on-the-sap-identity-management-migration-to-microsoft-entra/ba-p/13742820) は共同で、それらの組織が ID 管理シナリオを SAP Identity Management から Microsoft Entra に移行するためのガイダンスを開発しています。

ID の最新化は、組織のセキュリティ体制を改善し、ユーザーとリソースを ID の脅威から保護するための重要かつ不可欠なステップです。 これは、ユーザー エクスペリエンスの向上や運用効率の最適化など、より強力なセキュリティ体制を超えた大きな利点を提供できる戦略的投資です。 多くの組織の管理者は、ID およびアクセス管理のシナリオの中心を完全にクラウドに移行することに関心を示しました。 オンプレミス環境がなくなった組織もあれば、クラウドでホストされる ID およびアクセス管理を、残りのオンプレミスのアプリケーション、ディレクトリ、データベースと統合する組織もあります。 ID サービスのクラウドへの変換の詳細については、「[クラウドへの変革の体制](https://learn.microsoft.com/ja-jp/entra/architecture/road-to-the-cloud-posture)」と「[クラウドへの移行](https://learn.microsoft.com/ja-jp/entra/architecture/road-to-the-cloud-migrate)」を参照してください。

Microsoft Entra が提供するユニバーサル クラウドホスト型 ID プラットフォームでは、ユーザー、パートナー、顧客に対し、任意のプラットフォームやデバイスからクラウドやオンプレミスのアプリケーションにアクセスして共同作業を行うための 1 つの ID が提供されます。 このドキュメントでは、ID およびアクセス管理 (IAM) シナリオを SAP Identity Management から Microsoft Entra クラウドホスト型サービスに移行するための移行オプションとアプローチに関するガイダンスを提供します。このドキュメントは、新しいシナリオが移行可能になると随時更新されます。

### Microsoft Entra とそのSAP 成果物統合の概要

Microsoft Entra は、Microsoft Entra ID (旧称 Azure Active Directory) や Microsoft Entra ID ガバナンス などの製品ファミリです。 [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/fundamentals/whatis)は、従業員とゲストがリソースへのアクセスに使用できるクラウドベースの ID およびアクセス管理サービスです。 強力な認証と安全なアダプティブ アクセスを提供し、オンプレミスのレガシ アプリと数千のサービスとしてのソフトウェア (SaaS) アプリケーションの両方と統合し、シームレスなエンドユーザー エクスペリエンスを提供します。 [Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview)には、ユーザーがアクセスする必要があるアプリでユーザー ID を自動的に確立し、ジョブの状態またはロールの変更に応じてユーザー ID を更新および削除するための追加機能が用意されています。

Microsoft Entra は、Microsoft Entra 管理センター、myapps ポータル、myaccess ポータルなどのユーザー インターフェイスを提供し、ID 管理操作と委任されたエンド ユーザーのセルフサービス用の REST API を提供します。 Microsoft Entra ID には、SuccessFactors、SAP ERP Central Component (SAP ECC) の統合が含まれており、SAP Cloud Identity Services を介して、S/4HANA やその他の多くの SAP アプリケーションへのプロビジョニングとシングル サインオンを提供できます。 こうした統合の詳細については、「[SAP アプリケーションへのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/sap)」を参照してください。 Microsoft Entra には、SAML、SCIM、SOAP、OpenID Connect などの標準プロトコルも実装されており、シングル サインオンやプロビジョニング用に他の多くのアプリケーションと直接統合できます。 Microsoft Entra には、[Microsoft Entra Connect クラウド同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)や、Microsoft Entra クラウド サービスを組織のオンプレミスのアプリケーション、ディレクトリ、データベースに接続するための[プロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-provisioning-agent)を含むエージェントもあります。

次の図は、ユーザー プロビジョニングとシングル サインオンのトポロジの例を示したものです。 このトポロジでは、作業者は SuccessFactors で表され、Windows Server Active Directory ドメイン、Microsoft Entra、SAP ECC、SAP クラウド アプリケーションにアカウントがある必要があります。 この例では、Windows Server AD ドメインを持つ組織について説明します。ただし、Windows Server AD は必須ではありません。

[Image: 関連するMicrosoftおよび SAP テクノロジとその統合のエンドツーエンドの幅を示す図。]

### ID 管理シナリオの Microsoft Entra への移行の計画

SAP IDM の導入以来、ID およびアクセス管理のランドスケープは新しいアプリケーションと新しいビジネスの優先順位で進化しているため、IAM のユース ケースに対処するために推奨されるアプローチは、多くの場合、SAP IDM 用に以前に実装された組織とは異なるものになります。 そのため、組織はシナリオ移行の段階的なアプローチを計画する必要があります。 たとえば、ある組織では、エンドユーザーのセルフサービス パスワード リセット シナリオを 1 つの手順として移行し、それが完了したらプロビジョニング シナリオを移動するように優先順位を付ける場合があります。 別の例として、組織は最初に、既存の ID 管理システムや運用テナントと並行して動作する別のステージング テナントに Microsoft Entra 機能を展開し、ステージング テナントから運用テナントに 1 つずつシナリオの構成を導入し、そのシナリオを既存の ID 管理システムから使用停止にすることを選択できます。 組織がシナリオの移動を選択する順序は、IT の全体的な優先順位と、トレーニング更新プログラムを必要とするエンド ユーザーやアプリケーション所有者など、他の利害関係者への影響によって異なります。 組織は、ID 管理の外部にある他のシナリオをオンプレミスの SAP テクノロジから SuccessFactors、S/4HANA、またはその他のクラウド サービスに移行するなど、他の IT 最新化と共に IAM シナリオの移行を構成することもできます。 また、この機会を利用して、古い統合、アクセス権またはロールのクリーンアップや削除、また必要に応じて統合を行うこともできます。

移行の計画を開始する方法:

- IAM 最新化戦略で、現在の IAM ユース ケースと計画されている IAM ユース ケースを特定します。
- これらのユース ケースの要件を分析し、それらの要件を Microsoft Entra サービスの機能と一致させます。
- 移行をサポートするための新しい Microsoft Entra 機能を実装するための期間と利害関係者を決定します。
- シングル サインオン、ID ライフサイクル、アクセス ライフサイクル制御を Microsoft Entra に移行するためのアプリケーションのカットオーバー プロセスを決定します。

SAP IDM の移行には、既存の SAP アプリケーションとの統合が含まれる可能性が高くなります。アプリケーション オンボードのシーケンスを決定する方法と、アプリケーションを Microsoft Entra と統合する方法については、[SAP ソースとターゲットとの統合](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#plan-the-integrations-with-sap-sources-and-targets)に関するガイダンスを確認してください。

### SAP アプリケーションを使用して Microsoft Entra をデプロイするためのサービスと統合パートナー

パートナーは、SAP S/4HANA などの SAP アプリケーションを使用した Microsoft Entra の計画とデプロイを提供し、組織を支援することもできます。 お客様は、Microsoft Solution Partner ファインダーに記載されているパートナーと協働することも、次の表に示すこれらのサービスおよび統合パートナーから選択することもできます。 説明とリンクされているページは、パートナー自身によって提供されています。 説明を使用して、SAP アプリケーションを使った Microsoft Entra のデプロイを行うために連絡するパートナーを特定し、詳細情報を確認できます。

| 名前 | 説明 |
| --- | --- |
| [アクセンチュアとアバナード](https://www.avanade.com/en/blogs/techs-and-specs/security/sap-to-entra-migration) | "アクセンチュアとアバナードは、Microsoft Security と SAP Services のグローバル リーダーです。 Microsoft と SAP の独自のスキルを組み合わせることで、SAP IdM から Microsoft Entra ID への移行を理解し、適切に計画するのに役立ちます。 アバナードとアクセンチュアは、デリバリー資産と専門知識を活用して、移行プロジェクトを加速し、リスクを押さえながら目標を達成するお手伝いをします。 アクセンチュアは、大規模なグローバル企業を支援する独自の立場をもち、移行の過程で中堅企業と大企業の両方をサポートしてきたアバナードの深い経験がこれを補完しています。 私たちの豊富な知識と経験は、Microsoft Entra ID への投資を最大化しながら、SAP IdM を置き換えるお客様の取り組みを加速するのに役立ちます。" |
| [ARMIS](https://www.armisgroup.com/services-operations/it-services/security-and-identity/identity) | 「20 年以上のデジタル変革の経験を持つ ARMIS は、グローバルなテクノロジ ソリューションを提供し、信頼できる Microsoft パートナーです。 Microsoft は、セキュリティ、データ&AI、ビジネス アプリケーションを専門とし、セキュリティと ID ガバナンスを強化するために Microsoft Entra スイート を使用して、効率性と持続可能な成長を強化する革新的なソリューションを提供します。" |
| [Campana & Schott](https://www.campana-schott.com/de/en/services/cyber-security/identity-access-management) | Campana & Schott は、ヨーロッパと米国に 600 人以上の従業員を持つ国際的な管理およびテクノロジ コンサルタントです。私たちは、30 年以上にわたるプロジェクト管理や変革の経験と、Microsoft のテクノロジ、IT 戦略、IT 組織に関する深い専門知識を組み合わせています。 Microsoft Cloud の Microsoft ソリューション パートナーとして、Microsoft 365、SaaS アプリケーション、および従来のオンプレミス アプリケーションに最新のセキュリティを提供しています。" |
| [DXC Technology](https://dxc.com/us/en/offerings/security/digital-identity#microsoft-entra) | "DXCテクノロジーは、グローバル企業によるミッションクリティカルなシステムと運用の実行、IT の最新化、データ アーキテクチャの最適化、パブリック、プライベート、ハイブリッド クラウド全体のセキュリティとスケーラビリティの確保に役立ちます。 30 年以上にわたる Microsoft および SAP とのグローバルな戦略的パートナーシップにより、DXC は業界をまたいで SAP IDM の実装に関する豊富な経験を持っています。" |
| [Wipro傘下のEdgile](https://edgile.com/information-security/microsoft-entra-id-governance/) | "Wipro 企業である Edgile は、 25 年にわたって蓄積されてきた専門知識を SAP と Microsoft 365 の両方で活用し、大切なお客様のために ID およびアクセス管理 (IDM) をシームレスに移行します。 Microsoft Entra Launch Partner および SAP Global Strategic Services Partner (GSSP) として、IAM の最新化と変更管理の分野で際立っています。 Edgile と Wipro の専門家のチームは、独自のアプローチを採用し、お客様のクラウド ID とセキュリティの変革を成功させます。" |
| [IB ソリューション](https://www.ibsolution.com/en/cyber-security/identity-and-access-management/sap-identity-management/sap-idm-end-of-maintenance-2027) | "IBSolution は、20 年以上の実績を持つ、世界中で最も経験豊富な SAP ID 管理コンサルティング会社の 1 つです。 戦略的アプローチと事前パッケージ化されたソリューションで、SAP IdM から SAP の最も推奨される IdM の後継者である Microsoft Entra ID ガバナンス へ移行するお客様をサポートしています。" |
| [IBM コンサルティング](https://www.ibm.com/services/identity-access-management) | "IBM Consulting は、Microsoft Security および SAP トランスフォーメーション サービスにおけるグローバル リーダーです。 私たちは、お客様の SAP IdM の Microsoft Entra ID への移行のサポートを行っています。 大規模なグローバル企業のお客様のサポートにおける私たちの知識と経験は、サイバーセキュリティ、AI、SAP サービスに関する深い専門知識と組み合わされることで、重要なビジネス サービスと機能の中断を最小限に抑えながらシームレスな移行作業を行う上での助けとなります。" |
| [KPMG](https://aka.ms/KPMGEntraIDGov) | 「KPMG と Microsoft は、包括的な ID ガバナンスの提案を提供することで、アライアンスをさらに強化します。 Microsoft Entra の高度なツールと KPMG Powered Enterprise の組み合わせにより、ID ガバナンスの複雑さに巧みに対処することで、機能的な変革を推進することが可能となります。 この相乗効果により、デジタル機能を加速させ、運用効率を向上させ、セキュリティを強化し、コンプライアンスを確保することができます。」 |
| [ObjektKultur](https://objektkultur.de/technologie/microsoft-entra/) | "Objektkultur は、長年の Microsoft パートナーとして、革新的な IT ソリューションのコンサルティング、開発、運用を通じてビジネス プロセスをデジタル化します。 Microsoft Technologies 内での ID およびアクセス管理ソリューションの実装とアプリケーションの統合に関する深い経験を持つ私たちは、段階的に廃止される SAP IDM から堅牢な Microsoft Entra へシームレスにお客様を導き、クラウド上での安全で管理され、合理化された ID およびアクセス管理を保証します。" |
| [Patecco](https://www.patecco.com) | "PATECCOは、最新の技術に基づくID およびアクセス管理ソリューションの開発、サポート、実装を専門とするドイツの IT コンサルティング会社です。 IAM に関する高度な専門知識と業界リーダーとのパートナーシップにより、銀行、保険、製薬、エネルギー、化学、ユーティリティなど、さまざまなセクターのお客様に合わせたサービスを提供しています。" |
| [Protiviti](https://www.protiviti.com/us-en/microsoft-consulting-solutions) | "Microsoft AI クラウド ソリューション パートナーおよび SAP Gold パートナーとして、Protiviti の Microsoft ソリューションと SAP ソリューションに関する専門知識は、業界でも類を見ないものです。 強力なパートナーシップを組み合わせることで、一元化された ID 管理とロール ガバナンスのための包括的なソリューションのセットをお客様に提供できます。" |
| [PwC](https://www.pwc.com/us/en/technology/alliances/microsoft/cybersecurity.html) | "PwC の ID およびアクセス管理サービスは、SAP IDM にデプロイされている既存の機能を評価し、Microsoft Entra ID ガバナンスを使用して目標とする将来の状態やビジョンの戦略化や計画を支援することで、すべての機能フェーズで役立ちます。 PwC は、稼働後に管理サービスとして環境をサポートおよび運用することもできます。" |
| [SAP](https://www.sap.com/services-support.html) | "SAP IDM の設計と実装における豊富な経験を持つ私たちの SAP コンサルティング チームは、SAP IDM から Microsoft Entra への移行における包括的な専門知識を提供します。 SAP 開発への強力で直接的なつながりにより、私たちはお客様の要件を実現し、革新的なアイデアを実装することができます。 Microsoft Entra との統合における私たちの経験は、私たちがカスタマイズされたソリューションを提供することを可能にします。 さらに、私たちは SAP Cloud Identity Services の取り扱いと、SAP の SAP 以外のクラウド製品との統合に関するベスト プラクティスを熟知しています。 是非、私たちの専門知識を信頼し、私たちの SAP コンサルティング チームにお客様の Microsoft Entra ID への移行のサポートをお任せください。" |
| [SITS](https://sits.com/en/microsoft/ms-iam-modernization) | "DACH リージョンをリードするサイバーセキュリティ プロバイダーである SITS は、最上位レベルのコンサルティング、エンジニアリング、クラウド テクノロジ、マネージド サービスでお客様をサポートしています。 セキュリティ、モダン ワーク、Azure インフラストラクチャの Microsoft ソリューション パートナーとして、セキュリティ、コンプライアンス、ID、プライバシーに関するコンサルティング、実装、サポート、マネージド サービスをお客様に提供しています。" |
| [Traxion](https://www.traxion.com/ms-iam-modernization) | "SITS グループに所属する Traxion は、BeNeLux リージョンでビジネスを展開しています。 Traxionは、160 人の従業員と 24 年以上にわたって蓄積された専門知識を持つ IT セキュリティ企業で、ID 管理ソリューションを専門としています。 Microsoft パートナーとして、最上位レベルの IAM アドバイザリ、実装、サポート サービスを提供し、強力で長期的なクライアント関係を確保しています。" |
| [TrustSis](https://trustsis.com/en/contact/) | "TrustSis は、ブラジルに拠点を置く Microsoft および SAP Gold パートナーであり、Microsoft Entra と SAP ソリューションの統合に関する比類のない専門知識を提供します。 アクセス管理、セキュリティ、内部制御、リスク軽減、職務の分離 (SoD) に特化した TrustSis は、すべての移行がセキュリティで保護され、効率的であることを保証します。 SAP IDM の豊富な経験により、TrustSis は、セキュリティ対策を強化しながら、オペレーショナル エクセレンスを維持する戦略的移行を保証します。 |

### 各 SAP IDM シナリオの移行ガイダンス

以下の各セクションでは、各 SAP IDM シナリオを Microsoft Entra に移行する方法についてのガイダンスへのリンクを示します。 組織がデプロイした SAP IDM シナリオによっては、すべてのセクションが各組織に関連しているわけではありません。

両製品の機能が進化を続けるにつれて、Microsoft Entra と SAP Access Control (SAP AC) および SAP Cloud Identity Access Governance (SAP IAG) の統合など、より多くの移行と新しいシナリオが可能になるため、更新については、この記事、Microsoft Entra 製品ドキュメント、および対応する SAP 製品ドキュメントを必ず定期的に確認してください。

| SAP IDM のシナリオ | Microsoft Entra のガイダンス |
| --- | --- |
| SAP IDM ID ストア | ID ストアを Microsoft Entra ID テナントに移行し、既存の IAM データを Microsoft Entra ID テナントに移行する |
| SAP IDM でのユーザー管理 | ユーザー管理シナリオを移行する |
| SAP SuccessFactors とその他の HR ソース | SAP HR ソースとの統合 |
| アプリケーションでのシングル サインオン用の ID のプロビジョニング | SAP システムへのプロビジョニング、SAP 以外のシステムへのプロビジョニング、および 認証とシングル サインオンの移行 |
| エンド ユーザーのセルフサービス | エンド ユーザーのセルフサービスを移行する |
| ロールの割り当てとアクセスの割り当て | アクセス ライフサイクル管理シナリオを移行する |
| レポート | レポートにMicrosoft Entraを使用する |
| ID フェデレーション | 組織の境界を越えた ID 情報交換の移行 |
| ディレクトリ サーバー | ディレクトリ サービスを必要とするアプリケーションを移行する |
| 拡張機能 | 統合インターフェイスを使用してMicrosoft Entraを拡張する |

#### Microsoft Entra ID テナントへの ID ストアの移行

SAP IDM では、ID ストアは、ユーザー、グループ、監査証跡などの ID 情報のリポジトリです。 Microsoft Entra では、"テナント" は Microsoft Entra ID のインスタンスです。ここには、ユーザー、グループ、デバイスなどの組織オブジェクトを含む、1 つの組織に関する情報があります。 テナントには、ディレクトリに登録されているアプリケーションなどのリソースのアクセス ポリシーとコンプライアンス ポリシーも含まれています。 テナントによって提供される主な機能には、ID 認証とリソース アクセス管理が含まれます。 テナントには特権的な組織データが含まれ、他のテナントから安全に分離されています。 さらに、テナントは、特定のリージョンまたはクラウドで組織のデータが永続化され、処理されるように構成できます。これにより、組織では、データ所在地と処理に関するコンプライアンス要件を満たすためのメカニズムとしてテナントを使用できます。

Microsoft 365、Microsoft Azure、またはその他の Microsoft オンライン サービスを持つ組織には、これらのサービスの基になる Microsoft Entra ID テナントが既に存在します。 さらに、組織には、特定のアプリケーションを持ち、それらのアプリケーションに適用対象の [PCI-DSS](https://learn.microsoft.com/ja-jp/entra/standards) などの[標準を満たすように構成された](https://learn.microsoft.com/ja-jp/entra/standards/pci-dss-guidance)テナントなど、追加のテナントを持つ場合があります。 既存のテナントが適切かどうかを判断する方法の詳細については、「[マルチ テナントでのリソースの分離](https://learn.microsoft.com/ja-jp/entra/architecture/secure-multiple-tenants)」を参照してください。 組織にまだテナントがない場合は、「[Microsoft Entra 展開プラン](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)」を確認します。

シナリオを Microsoft Entra テナントに移行する前に、次のステップ バイ ステップ ガイダンスを確認する必要があります。

- [アプリケーションへのアクセスに関するユーザーの前提条件とその他の制約を使用して組織のポリシーを定義する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#define-the-organizations-policy-with-user-prerequisites-and-other-constraints-for-access-to-an-application)
- [プロビジョニングと認証のトポロジを決定します](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#decide-on-the-provisioning-and-authentication-topology)。 SAP IDM の「[ID ライフサイクル管理](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/4773a9ae1296411a9d5c24873a8d418c/687dff86043f49e2982ba7942808e0f6.html)」と同様に、1 つの Microsoft Entra ID テナントは、プロビジョニングとシングル サインオンのために複数のクラウドやオンプレミス アプリケーションに接続できます。
- 使用する機能に対して適切な [Microsoft Entra ライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#features-by-license)がそのテナントに存在するかなど、そのテナントで組織の前提条件が満たされていることを確認します。

#### Microsoft Entra ID テナントへの既存の IAM データの移行

SAP IDM では、ID ストアは、`MX_PERSON`、`MX_ROLE`、`MX_PRIVILEGE` などのエントリの種類で ID データを表します。

- Microsoft Entra ID テナントでは、人は [User](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users) として表されます。 Microsoft Entra ID にまだ含まれていない既存のユーザーがいる場合は、Microsoft Entra ID にユーザーを取り込むことができます。 まず、既存のユーザーに、Microsoft Entra ID スキーマに含まれていない属性がある場合は、追加の属性の[拡張属性を使用して Microsoft Entra ユーザー スキーマを拡張](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#update-the-microsoft-entra-id-user-schema)します。 次に、アップロードを実行して、CSV ファイルなどのソースから [Microsoft Entra ID でユーザーを一括作成](https://learn.microsoft.com/ja-jp/entra/identity/users/users-bulk-add)します。 次に、[それらの新しいユーザーに資格情報を発行](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#distribute-credentials-to-newly-created-microsoft-entra-users-or-windows-server-ad-users)して、Microsoft Entra ID に対して認証できるようにします。
- ビジネス ロールは、Microsoft Entra ID ガバナンス では、[エンタイトルメント管理アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)として表せます。 [組織のロール モデルを Microsoft Entra ID ガバナンス に移行してアプリケーションへのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles)ことで、各ビジネス ロールに対してアクセス パッケージを作ることができます。 移行プロセスを自動化するには、[PowerShell を使用してアクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)できます。
- ターゲット システムの特権または技術ロールは、承認に Microsoft Entra ID データを使用する方法に関するターゲット システム必要条件に応じて、Microsoft Entra でアプリ ロールまたはセキュリティ グループとして表せます。 詳細は、「[アプリケーションを Microsoft Entra ID と統合し、レビューされたアクセスのベースラインを確立する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)」を参照してください。
- 動的グループには、Microsoft Entra 内で別個の表現形式が複数あります。 Microsoft Entra では、[Microsoft Entra ID 動的メンバーシップ グループ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule)、または[アクセス パッケージの自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)が設定された Microsoft Entra ID ガバナンス エンタイトルメント管理のどちらかを使用して、コスト センター属性の特定の値を持つすべてのユーザーなど、ユーザーのコレクションを自動的に管理できます。 PowerShell コマンドレットを使用すると、動的メンバーシップ グループの作成または[自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-a-policy-to-the-access-packages-for-auto-assignment)の一括作成ができます。

#### ユーザー管理のシナリオの移行

管理者は、Microsoft Entra 管理センター、Microsoft Graph API、PowerShell を使用して、ユーザーの作成、ユーザーのサインインのブロック、グループへのユーザーの追加、ユーザーの削除など、日常的な ID 管理アクティビティを簡単に実行できます。

大規模な運用を有効にするために、組織は Microsoft Entra を使用して ID ライフサイクル プロセスを自動化できます。

[Image: プロビジョニングにおける、Microsoft Entraと他のソースおよびターゲットとの関係性の図。]

Microsoft Entra ID と Microsoft Entra ID Govenance では、次の機能を使用して ID ライフサイクル プロセスを自動化できます。

- [組織の人事ソースからの受信プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision)では、Workday と SuccessFactors からワーカー情報を取得し、Active DirectoryとMicrosoft Entra IDの両方でユーザー ID を自動的に維持します。
- [ディレクトリ間のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/what-is-inter-directory-provisioning)を使用することで、Active Directory に既に存在するユーザーを Microsoft Entra ID に自動的に作成して保持できます。
- Microsoft Entra ID ガバナンス の[ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)は、組織の中での状態の変更や離職に際して、新しい従業員が組織で働き始める前など、特定の重要なイベントで実行されるワークフロー タスクを自動化できます。 たとえば、新しいユーザーのマネージャーに一時アクセス パスを記載した Email を送信したり、そのユーザーの初日にウェルカム メールを送信するようなワークフローを構成することができます。
- ユーザーの属性の変更に基づいて、ユーザーの動的メンバーシップ グループ、アプリケーション ロール、およびSharePoint サイトロールを追加および削除するための[エンタイトルメント管理の自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)。 また、[アクセス ライフサイクル管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios)のセクションに示されているように、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)と Privileged Identity Management を使用すれば、リクエストに応じて、グループやチーム、Microsoft Entra ロール、Azure リソース ロール、SharePoint Online サイトにユーザーを割り当てることができます。
- ユーザーが Microsoft Entra ID で適切に動的メンバーシップ グループとアプリのロールが割り当てられると、[ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/id-governance/what-is-provisioning)により、SCIM、LDAP、SQL を介して数百のクラウドおよびオンプレミス アプリケーションに接続するコネクタを使用して、他のアプリケーションのユーザー アカウントを作成、更新、削除できます。
- ゲスト ライフサイクルでは、ユーザーが組織のリソースへのアクセスを要求できる他の組織を[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)で指定できます。 それらのユーザーのいずれかの要求が承認されると、エンタイトルメント管理によって、そのユーザーは組織のディレクトリに [B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) ゲストとして自動的に追加され、適切なアクセス権が割り当てられます。 またエンタイトルメント管理では、アクセス権の有効期限が切れたり取り消されたりすると、B2B ゲスト ユーザーが組織のディレクトリから自動的に削除されます。
- [アクセス レビューでは、](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview) 組織のディレクトリに既に存在する既存のゲストの定期的なレビューが自動化され、アクセスが不要になったときに、それらのユーザーが組織のディレクトリから削除されます。

別の IAM 製品から移行する場合、Microsoft Entra での IAM 概念の実装は、他の IAM 製品でのこれらの概念の実装とは異なる場合があることに注意してください。 たとえば、組織は、新しい従業員のオンボードなどのライフサイクル イベントのビジネス プロセスを表現し、一部の IAM 製品ではワークフロー基盤内のワークフローを通じてそのプロセスを実装していました。 これに対し、Microsoft Entra には多くの自動化手順が組み込まれているため、ほとんどの ID 管理自動化アクティビティにワークフローを定義する必要はありません。 たとえば、SuccessFactors などのレコードの人事システムで新しいワーカーが検出されると、Windows Server AD と Microsoft Entra ID でその新しいワーカー のユーザー アカウントを自動的に作成し、アプリケーションにプロビジョニングし、グループに追加して適切なライセンスを割り当てるよう Microsoft Entra を構成できます。 同様に、アクセス要求の承認処理では、ワークフローを定義する必要はありません。 Microsoft Entra では、ワークフローは次の状況でのみ必要です。

- ワークフローは、ワーカーの参加/移動/脱退プロセスで使用でき、Microsoft Entra ライフサイクル ワークフローに[組み込みのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)で使用できます。 たとえば、管理者は、新しいワーカーの一時アクセス パスを使用してメールを送信するタスクを含むワークフローを定義できます。 管理者はまた、参加、移動、および脱退のワークフロー中に、[ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)から Azure Logic Apps にコールアウトを追加することもできます。
- ワークフローは、アクセス要求とアクセス割り当てプロセスのステップの追加にも使用できます。 Microsoft Entra のエンタイトルメント管理では、複数段階の承認、職務の分離の確認、有効期限の手順が既に実装されています。 管理者は、アクセス パッケージの割り当て要求の処理、割り当ての付与、Azure Logic Apps ワークフローへの割り当ての削除中に、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) からのコールアウトを定義できます。

#### SAP HR ソースとの統合

SAP SuccessFactors を持つ組織は、SAP IDM を使用して SAP SuccessFactors から [従業員データを取り込む](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/4773a9ae1296411a9d5c24873a8d418c/4c54e007ab414f7da3854952cad00221.html) 可能性があります。 SAP SuccessFactors を使用している組織は、Microsoft Entra ID コネクタを使用して、[SuccessFactors から Microsoft Entra ID に](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-cloud-only-tutorial)、または [SuccessFactors からオンプレミスの Active Directory に](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial) 従業員の ID を簡単に移行して取り込めます。 このコネクタは次のシナリオをサポートします。

- **新入社員の雇用**: 新しい従業員が SuccessFactors に追加されると、Microsoft Entra ID でユーザー アカウントが自動的に作成され、必要に応じて Microsoft 365 および [Microsoft Entra ID がサポートするその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning) でも自動的に作成されます。
- **従業員の属性とプロファイルの更新**: SuccessFactors で従業員レコード (名前、タイトル、マネージャーなど) が更新されると、従業員のユーザー アカウントはMicrosoft Entra IDで自動的に更新され、必要に応じてMicrosoft 365や、Microsoft Entra IDがサポートするその他の SaaS アプリケーションも更新されます。
- **従業員の退職**: SuccessFactors で従業員が退職すると、従業員のユーザー アカウントは、Microsoft Entra IDで自動的に無効になり、必要に応じて、Microsoft Entra IDがサポートするMicrosoft 365およびその他の SaaS アプリケーションが無効になります。
- **従業員の再雇用**: SuccessFactors で従業員が再雇用されると、従業員の古いアカウントを自動的に再アクティブ化または再プロビジョニングして (ユーザーの好みに応じて)、Microsoft Entra ID で、必要に応じて Microsoft 365 や Microsoft Entra ID でサポートされるその他の SaaS アプリケーションでも利用できるようになります。

[Microsoft Entra ID から SAP SuccessFactors プロパティに書き戻す](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-writeback-tutorial)こともできます (メール アドレスなど)。

[Image: 作業者に関するデータをMicrosoft Entra IDに取り込むことに関連するMicrosoftおよび SAP テクノロジを示す図。]

Windows Server AD または Microsoft Entra ID で適切な資格情報を使用して新しいユーザーを設定するなど、ソースとしての SAP SuccessFactors を使用した ID ライフサイクルに関する詳細なガイダンスについては、「[SAP ソース アプリケーションとターゲット アプリケーションを使用したユーザー プロビジョニングのために Microsoft Entra のデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target)」を参照してください。

また、一部の組織では SAP IDM を使用して、[SAP Human Capital Management (HCM)](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/d376345fb4e94928a70036ddf91d690b/490d22699aff42519eb6b328c7f44e24.html) から読み取りを行いました。 SAP SuccessFactors と SAP Human Capital Management (HCM) の両方を使用している組織も、Microsoft Entra ID に ID を取り込むことができます。 SAP Integration Suite を使用すると、SAP HCM と SAP SuccessFactors の間で雇用者のリストを同期できます。 そこから、前述のネイティブ プロビジョニング統合を使用して、ID を Microsoft Entra ID に直接取り込んだり、Active Directory Domain Services にプロビジョニングしたりできます。

[Image: SAP HR 統合の図。]

SAP HCM を持ち、SuccessFactors がない組織のその他の統合オプションについては、「 [SAP 人事管理 (HCM) から Microsoft Entra ID へのユーザーのプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hcm-microsoft-entra-identity-provisioning)」に記載されています。

SuccessFactors または SAP HCM 以外のレコード ソースの他のシステムがある場合は、Microsoft Entra の[インバウンドのプロビジョニング API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-concepts) を使用して、そのレコード システムからワーカーを Windows Server または Microsoft Entra ID のユーザーとして取り込めます。

[Image: API ワークフローのシナリオを示す図。]

#### SAP システムへのプロビジョニング

SAP IDM を使用するほとんどの組織は、SAP ECC、SAP IAS、SAP S/4HANA、またはその他の SAP アプリケーションにユーザーをプロビジョニングするために SAP IDM を使用します。 Microsoft Entra には、SAP ECC、SAP Cloud Identity Services、SAP SuccessFactors へのコネクタがあります。 SAP S/4HANA またはその他のアプリケーションへのプロビジョニングでは、ユーザーはまず Microsoft Entra ID に存在する必要があります。 Microsoft Entra ID にユーザーを作成したら、Microsoft Entra ID から SAP Cloud Identity Services または SAP ECC にそれらのユーザーをプロビジョニングして、ユーザーが SAP アプリケーションにサインインできるようにします。 その後、SAP Cloud Identity Services は、SAP Cloud Identity Directory 内の Microsoft Entra ID から送信されたユーザーを、SAP クラウド コネクタ、AS ABAP などを介して [`SAP S/4HANA Cloud`](https://help.sap.com/docs/identity-provisioning/identity-provisioning/target-sap-s-4hana-cloud) や [`SAP S/4HANA On-premise`](https://help.sap.com/docs/identity-provisioning/identity-provisioning/target-sap-s-4hana-on-premise) を含むダウンストリーム SAP アプリケーションにプロビジョニングします。

[Image: Microsoft Entra IDからの ID のプロビジョニングに関連するMicrosoftおよび SAP テクノロジを示す図。]

SAP アプリケーションをターゲットとする ID ライフサイクルの詳細なガイダンスについては、「[SAP ソース アプリケーションとターゲット アプリケーションを使用したユーザー ID プロビジョニングのために Microsoft Entra のデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target)」を参照してください。

- SAP Cloud Identity Services と統合された SAP アプリケーションへのユーザーのプロビジョニングを準備するには、SAP Cloud Identity Services にそれらのアプリケーションに必要なスキーマ マッピングがあることを確認し、[Microsoft Entra ID から SAP Cloud Identity Services にユーザーをプロビジョニングします](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#provision-users-to-sap-cloud-identity-services)。 SAP Cloud Identity Services はその後、必要に応じてダウンストリーム SAP アプリケーションにユーザーをプロビジョニングします。 その後、SuccessFactors からの HR 受信を使用して、従業員の参加、移動、脱退時に Microsoft Entra ID のユーザーの一覧を最新の状態に保つことができます。 テナントが Microsoft Entra ID ガバナンス のライセンスを持つ場合は、Microsoft Entra ID で SAP Cloud Identity Services に対する[アプリケーション ロールの割り当ての変更を自動化](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#assign-users-the-necessary-application-access-rights-in-microsoft-entra)できます。 プロビジョニング前に職務の分離やその他のコンプライアンス チェックを実行する方法の詳細については、「アクセス ライフサイクル管理シナリオの移行」を参照してください。
- SAP ECC にユーザーをプロビジョニングする方法のガイダンスについては、[SAP ECC に必要なビジネス API (BAPI) を Microsoft Entra による ID 管理に使用する準備ができている](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#confirm-that-necessary-bapis-for-sap-ecc-are-ready-for-use-by-microsoft-entra)ことを確認してから、Microsoft Entra ID から [SAP ECC にユーザーをプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-sap-user-source-and-target#provision-users-to-sap-ecc)します。
- SAP SuccessFactor ワーカー レコードの更新方法に関するガイダンスについては、「[Microsoft Entra ID から SAP SuccessFactors に書き戻す](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-writeback-tutorial)」を参照してください。
- データ ソースとして Windows Server Active Directory とともに SAP NetWeaver AS for Java を使用している場合は、Microsoft Entra の SuccessFactors 受信を使用して、[Windows Server AD 内のユーザーを自動的に作成および更新できます](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial)。
- SAP NetWeaver AS for Java を使用しており、別の LDAP ディレクトリをデータ ソースとしている場合は、[ユーザーを LDAP ディレクトリにプロビジョニングするように、Microsoft Entra ID を構成](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)できます。

SAP アプリケーションのユーザーのプロビジョニングを設定すると、それらのアプリケーションとのシングル サインオンを有効にする必要があります。 Microsoft Entra ID は、SAP アプリケーションの ID プロバイダーおよび認証機関として機能することができます。 Microsoft Entra ID は、[SAML または OAuth を使用して SAP NetWeaver](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-netweaver-tutorial) と統合できます。 SAP SaaS や最新のアプリにシングル サインオンを構成する方法の詳細は、「[SSO の有効化](https://learn.microsoft.com/ja-jp/entra/id-governance/sap#enable-sso)」を参照してください。 また、アクセス ライフサイクル管理シナリオを SAP IDM から Microsoft Entra に移行することもできます。

#### SAP 以外のシステムへのプロビジョニング

組織では、SAP IDM を使用して、Windows Server AD やその他のデータベース、ディレクトリ、アプリケーションなど、[SAP 以外のシステム](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/d376345fb4e94928a70036ddf91d690b/2f8af286449c4453a8514ba598938581.html)にユーザーをプロビジョニングすることもできます。 これらのシナリオを Microsoft Entra ID に移行して、Microsoft Entra ID でそれらのユーザーのコピーを各リポジトリにプロビジョニングすることができます。

- Windows Server AD を使用している組織では、組織は SAP IDM を SAP R/3 に導入するために[ユーザーとグループのソース](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/4773a9ae1296411a9d5c24873a8d418c/a42a2432a1a143ceb1d5f3809bf1e82f.html)として Windows Server AD を使用している場合があります。 [Microsoft Entra Connect Sync または Microsoft Entra Cloud Sync](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/common-scenarios#supported-sync-scenarios) を使用して、Windows Server AD のユーザーとグループを Microsoft Entra ID に取り込むことができます。 さらに、Microsoft Entra SuccessFactors 受信を使用すれば、[Windows Server AD でユーザーを自動的に作成および更新したり](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial)、AD ベースのアプリケーションで使用される[AD のグループのメンバーシップを管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback)したりできます。 Exchange Online メールボックスは、[グループベースのライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true)を使用して、ライセンスの割り当てからユーザーに対して自動的に作成できます。
- 他のディレクトリに依存するアプリケーションを使用する組織の場合は、OpenLDAP、Microsoft Active Directory Lightweight Directory Services、389 Directory Server、Apache Directory Server、IBM Tivoli DS、Isode Directory、NetIQ eDirectory、Novell eDirectory、Open DJ、Open DS、Oracle (以前の Sun ONE) Directory Server Enterprise Edition、RadiantOne Virtual Directory Server (VDS) など、[LDAP ディレクトリにユーザーをプロビジョニングするように Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) を構成できます。 Microsoft Entra ID のユーザーの属性をそれらのディレクトリ内のユーザーの属性にマップし、必要に応じて初期パスワードを設定できます。
- SQL データベースに依存するアプリケーションを持つ組織の場合は、データベースの ODBC ドライバーを介して [SQL データベース にユーザーをプロビジョニングするように Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure)を構成できます。 サポートされるデータベースには、Microsoft SQL Server、Azure SQL、IBM DB2 9.x、IBM DB2 10.x、IBM DB2 11.5、Oracle 10g および 11g、Oracle 12c および 18c、MySQL 5.x、MySQL 8.x、Postgres が含まれます。 Microsoft Entra ID のユーザーの属性を、それらのデータベースのテーブル列またはストアド プロシージャ パラメーターにマップできます。 SAP HANA については、SAP Cloud Identity Services の「[SAP HANA Dデータベース コネクタ (ベータ)](https://help.sap.com/docs/identity-provisioning/identity-provisioning/sap-hana-database-beta)」を参照してください。
- SAP IDM によってプロビジョニングされ、Microsoft Entra ID にはまだ存在せず、SAP SuccessFactors やその他の HR ソースのワーカーと関連付けることができない既存のユーザーが AD 以外のディレクトリまたはデータベースに存在する場合、それらのユーザーを Microsoft Entra ID に取り込む方法に関するガイダンスについては、「[アプリケーションの既存のユーザーを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users)」を参照してください。
- Microsoft Entra には、何百もの SaaS アプリケーションとの組み込みのプロビジョニング統合があります。プロビジョニングをサポートするアプリケーションの完全な一覧については、「[Microsoft Entra ID ガバナンス統合](https://learn.microsoft.com/ja-jp/entra/id-governance/apps)」を参照してください。 また、Microsoft パートナーは、追加の特殊なアプリケーションとの[パートナー主導の統合](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/partner-driven-integrations)も提供します。
- 他の社内開発アプリケーションの場合、Microsoft Entra は、[SCIM](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups)を介してクラウド アプリケーションにプロビジョニングできます。また、[SCIM](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)、[SOAP または REST](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector)、[PowerShell](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-powershell-connector)、または [ECMA API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-custom-connector)を実装するパートナー提供コネクタを介して、オンプレミス アプリケーションにプロビジョニングできます。 以前に SAP IDM からのプロビジョニングに SPML を使用していた場合は、新しい SCIM プロトコルをサポートするようにアプリケーションを更新することをお勧めします。
- プロビジョニング インターフェイスのないアプリケーションの場合は、Microsoft Entra ID ガバナンス 機能を使用して、[ServiceNow チケットの作成を自動化](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-ticketed-provisioning)して、ユーザーが割り当てられたり、アクセス パッケージにアクセスできなくなったりしたときに、アプリケーション所有者にチケットを割り当てることを検討してください。

#### 認証とシングル サインオンの移行

Microsoft Entra ID はセキュリティ トークン サービスとして機能し、ユーザーは多要素認証とパスワードレス認証を使用して [Microsoft Entra ID に対して認証を行い](https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication)、すべてのアプリケーションにシングル サインオンできます。 Microsoft Entra ID のシングル サインオンでは、[SAML](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-sso)、[OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-oidc-sso)、[Kerberos](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/how-to-configure-sso) などの標準プロトコルが使用されます。 SAP BTP 上の SAP クラウド アプリケーションまたはアプリケーションへのシングル サインオンの詳細については、 [Microsoft Entra と SAP Cloud Identity Services のシングル サインオンの統合を](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-identity-authentication-tutorial)参照してください。

ユーザーに対して Windows Server AD などの既存の ID プロバイダーを持つ組織は、Microsoft Entra ID が既存の ID プロバイダーに依存するようにハイブリッド ID 認証を構成できます。 統合パターンの詳細については、「[Microsoft Entra ハイブリッド ID ソリューションの適切な認証方法を選択する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn)」をご覧ください。

オンプレミスの SAP システムがある場合は、Microsoft Entra Private Access のグローバル セキュア アクセス クライアントを使用して、組織のユーザーがそれらのシステムに接続する方法を最新化できます。 グローバル セキュア アクセス クライアントがインストールされている場合、リモートの作業者がこれらのリソースにアクセスするために VPN を使用する必要はありません。 クライアントは、それらを必要なリソースへバックグラウンドでシームレスに接続します。 詳細については、「[Microsoft Entra プライベート アクセス](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-private-access)」に関する記事を参照してください。

#### エンド ユーザー セルフサービスの移行

組織は、SAP IDM の[ログオン ヘルプ](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/d376345fb4e94928a70036ddf91d690b/d0faf50c76ef43f8808165ad855bc8c6.html)を使用して、エンド ユーザーが Windows Server AD パスワードをリセットできるようにしている可能性があります。

Microsoft Entra セルフサービス パスワード リセット (SSPR) を使用すると、管理者やヘルプ デスクが関与することなく、ユーザーが自分でパスワードを変更したり、リセットしたりできます。 Microsoft Entra SSPR を構成したら、[ユーザーのサインイン時に登録を求める](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks#require-users-to-register-when-they-sign-in)ことができます。 そうすると、ユーザーはアカウントがロックされた場合やパスワードを忘れた場合でも、画面の指示に従って自分自身のブロックを解除して、作業に戻ることができます。 ユーザーがクラウドで SSPR を使用してパスワードを変更またはリセットすると、更新されたパスワードをオンプレミスの AD DS 環境に書き戻すこともできます。 SSPR の動作の詳細については、「[Microsoft Entra のセルフサービス パスワード リセット](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks)」を参照してください。 Microsoft Entra ID と Windows Server AD に加えて、他のオンプレミス システムにパスワード変更を送信する必要がある場合は、Microsoft Identity Manager (MIM) を使用したパスワード変更通知サービス (PCNS) のようなツールを使用することで実行できます。 このシナリオについては、「[MIM パスワード変更通知サービスを展開する](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/deploying-mim-password-change-notification-service-on-domain-controller)」をご覧ください。

Microsoft Entra では、[グループ管理](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-self-service-management)、セルフサービス アクセス要求、承認、レビューのためのエンド ユーザーのセルフサービスもサポートされています。 Microsoft Entra ID ガバナンス を使用したセルフサービス アクセス管理の詳細については、「アクセス ライフサイクル管理」の次のセクションを参照してください。

#### アクセス ライフサイクル管理シナリオの移行

組織は、SAP IDM と SAP アクセス ガバナンスを統合して、アクセスの承認、リスク評価、職務チェックの分離、およびその他の操作を行う場合があります。

Microsoft Entra には、組織が ID およびアクセス管理のシナリオをクラウドに導入できるようにするための複数のアクセス ライフサイクル管理テクノロジが含まれています。 テクノロジの選択は、組織のアプリケーション要件と Microsoft Entra ライセンスによって異なります。

- **Microsoft Entra ID セキュリティ グループ管理によるアクセス管理。** 従来の Windows Server AD ベースのアプリケーションでは、認可のためにセキュリティ グループのメンバーシップを確認する必要がありました。 Microsoft Entra では、SAML 要求、プロビジョニング、または [Windows Server AD へのグループの書き込み](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-write-back-portal)により、アプリケーションで動的メンバーシップ グループを使用できます。 OpenID Connect to SAP Cloud Identity Services で要求として送信されたグループ メンバーシップを使用して、SAP [BTP アプリケーションへのアクセスを管理](https://community.sap.com/t5/technology-blogs-by-members/identity-and-access-management-with-microsoft-entra-part-i-managing-access/ba-p/13873276) できます。 Microsoft Entra から SAP Cloud Identity Services にグループをプロビジョニングすることもできます。その後、SAP Cloud Identity Services は、それらのグループをロールとして他の SAP アプリケーションにプロビジョニングできます。

    Microsoft Entra では、管理者は[動的メンバーシップ グループの管理](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-bulk-import-members)、[動的メンバーシップ グループのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)の作成、および[セルフサービス グループ管理](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-self-service-management)の有効化ができます。 セルフサービスを使用すると、グループ所有者は、メンバーシップ要求の承認または拒否、および動的メンバーシップ グループの制御の委任ができます。 また、[グループに対して](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups) Privileged Identity Management (PIM) を使用すると、グループ内の Just-In-Time メンバーシップまたはグループの Just-In-Time 所有権を管理できます。
- **[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)アクセス パッケージを使用したアクセス管理.**. エンタイトルメント管理は、アクセス要求と承認のワークフロー、アクセス割り当て、レビュー、および期限切れ処理を自動化することで、ID とアクセスのライフサイクルを組織が大規模に管理できるようにする、ID ガバナンス機能です。 エンタイトルメント管理は、グループやアプリケーション ロールの割り当てを使用するアプリケーション、または Azure Logic Apps 用のコネクタを持つアプリケーションへのきめ細かいアクセス割り当てに使用できます。

    エンタイトルメント管理を使用すると、組織は、アクセス パッケージと呼ばれる標準化されたアクセス権のコレクションを使用して、複数のリソースにわたってユーザーにアクセスを割り当てる方法に関するプラクティスを実装できます。 各アクセス パッケージは、グループへのメンバーシップ、アプリケーション ロールへの割り当て、または SharePoint Online サイトのメンバーシップを付与します。 アクセス パッケージを使用してビジネス ロールを表すことができます。ビジネス ロールには、1 つ以上のアプリケーションにわたって技術的なロールまたは特権が組み込まれています。 エンタイトルメント管理を構成すれば、ユーザーが自分の部署やコスト センターなどのユーザー プロパティに基づいてアクセス パッケージの割り当てを自動的に受け取るようにすることができます。 また、ユーザーの参加と脱退時に割り当てを追加または削除するようにライフサイクル ワークフローを構成することもできます。 管理者は、アクセス パッケージへの割り当てをユーザーに要求することもできます。また、ユーザーは自分でアクセス パッケージを持つよう要求することもできます。 ユーザーが要求できるアクセス パッケージは、ユーザーのセキュリティ動的メンバーシップ グループによって決まります。 ユーザーは、すぐに必要なアクセスを要求したり、以後にアクセスを要求したり、時間または日の制限時間を指定したりできます。また、質問への回答を含めたり、追加の属性の値を指定したりもできます。 リクエストは、自動承認されるように設定することも、マネージャー、ロールの所有者、またはその他の承認者による複数段階の承認を経るように設定することもできます。承認者が対応できない場合や応答しない場合は、エスカレーション先の承認者に回付されます。 承認されると、要求者にはアクセス権が割り当てられたことが通知されます。 アクセス パッケージへの割り当ては時間制限付きである場合があり、管理者、リソース所有者、またはその他の承認者が、ユーザーの継続的なアクセスの必要性を定期的に再認定または構成証明し直すように、定期的なアクセス レビューを構成できます。 ロール モデルで表される承認ポリシーをエンタイトルメント管理に移行する方法の詳細については、「[組織のロール モデルを移行する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles)」を参照してください。 移行プロセスを自動化するには、[PowerShell を使用してアクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)できます。

    [Image: エンタイトルメント管理の概要図]
- **SAP IAG と統合されたエンタイトルメント管理によるアクセス管理**。 SAP Cloud Identity Services を通じてプロビジョニングされたグループ メンバーシップを使用してユーザーをロールに割り当てるだけでなく、Microsoft Entra エンタイトルメント管理を SAP Cloud Identity Access Governance (IAG) と統合することもできます。 この統合により、SAP IAG ビジネス ロールをエンタイトルメント管理カタログのリソースとして追加できるため、Microsoft Entra アクセス パッケージを介して SAP アプリケーションへのアクセス権をユーザーに付与できます。 その後、Microsoft Entra の承認に基づいて、SAP IAG およびダウンストリーム SAP アプリケーションでのロールの割り当てを自動化できます。 詳細については、[SAP IAG 統合Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration)参照してください。
- **エンタイトルメント管理と外部 GRC 製品によるアクセス管理。**[Pathlock](https://pathlock.com/applications/microsoft-entra-id-governance/) および他のパートナー製品への Microsoft Entra 統合により、お客様は、Microsoft Entra ID ガバナンスのアクセス パッケージを使用して、これらの製品に適用される追加のリスクときめ細かな職務分離チェックを利用できます。

#### レポート用の Microsoft Entra の使用

Microsoft Entra には、監査ログ、サインイン ログ、プロビジョニングログのデータに基づいて Azure Monitor に表示されるレポートやワークブックが搭載されています。 Microsoft Entra で使用できるレポート オプションは次のとおりです。

- 管理センターの Microsoft Entra 組み込みのレポートには、サインイン データをアプリケーション中心に表示する [使用状況レポートと分析情報レポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-usage-insights-report?tabs=microsoft-entra-admin-center) が含まれます。 これらのレポートを使用して、[通常とは異なるアカウントの作成と削除や、通常とは異なるアカウント使用状況を監視できます](https://learn.microsoft.com/ja-jp/entra/architecture/security-operations-user-accounts)。
- Microsoft Entra 管理センターからデータをエクスポートして、独自のレポートの生成に使用できます。 たとえば、[ユーザーとその属性の一覧のダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/users/users-bulk-download)や、Microsoft Entra 管理センターからの[ログのダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-download-logs)ができます ([プロビジョニング ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-analyze-provisioning-logs)など)。
- Microsoft Graph にクエリを実行して、レポートで使用するデータを取得できます。 たとえば、[Microsoft Entra ID で非アクティブなユーザー アカウントの一覧を取得](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-manage-inactive-user-accounts)できます。
- Microsoft Graph API の上にある PowerShell コマンドレットを使用して、レポートに適したコンテンツをエクスポートおよび再構築できます。 たとえば、Microsoft Entra エンタイトルメント管理を使用している場合、[PowerShell 内のアクセス パッケージへの割り当ての一覧](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#view-assignments-with-powershell)を取得できます。
- ユーザーやグループなどのオブジェクトのコレクションを Microsoft Entra から Azure Data Explorer にエクスポートできます。 詳細については、「[Microsoft Entra ID のデータを使用して Azure Data Explorer (ADX) でレポートをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-adx-and-entra-id)」を参照してください。
- アラートを取得し、Azure Monitor に送信された監査、サインイン、プロビジョニング ログに関するブック、カスタム クエリ、レポートを使用できます。 たとえば、Microsoft Entra 管理センターまたは PowerShell を使用して [Azure Monitor でログをアーカイブし、エンタイトルメント管理に関するレポートを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)できます。 監査ログには、Microsoft Entra でオブジェクトを作成したユーザーおよび変更したユーザーの詳細が含まれます。 Azure Monitor には、[長期的な期間のデータ保持](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/data-retention-archive)のオプションも用意されています。

#### 組織の境界を越えた ID 情報の交換の移行

組織によっては、SAP IDM [ID フェデレーション](https://help.sap.com/docs/SAP_IDENTITY_MANAGEMENT/d376345fb4e94928a70036ddf91d690b/5674c5a6cf30402390df5abbfded5195.html)を使用して、会社の境界を越えてユーザーに関する ID 情報を交換している場合があります。

Microsoft Entra には、[マルチテナントの組織](https://learn.microsoft.com/ja-jp/entra/identity/multi-tenant-organizations/overview)向けの機能があり、これを使用すると、複数の Microsoft Entra ID テナントがあるテナントが 1 つのテナントからユーザーをまとめて、別のテナントでアプリケーションにアクセスしたり、共同作業を行ったりできるようになります。 次の図は、マルチテナント組織のテナント間同期機能を使用して、あるテナントのユーザーが組織内の別のテナントのアプリケーションに自動的にアクセスできるようにする方法を示しています。

[Image: 複数のテナントのユーザーの同期を示す図。]

Microsoft Entra 外部 ID には、従業員がビジネス パートナー組織やゲストと安全に連携し、会社のアプリケーションを共有することができる、[B2B コラボレーション機能](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)が含まれています。 ゲスト ユーザーは、各自の職場、学校、またはソーシャルの ID を使用して、アプリとサービスにサインインします。 独自の Microsoft Entra ID テナントを持ち、そこでユーザーを認証しているビジネス パートナー組織の場合は、[テナント間アクセス設定を構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)できます。 また、Microsoft Entra テナントを持たず、代わりに独自の ID プロバイダーを持つビジネス パートナー組織の場合は、[ゲスト ユーザー向けとして SAML/WS-Fed ID プロバイダーとのフェデレーション](https://learn.microsoft.com/ja-jp/entra/external-id/direct-federation)を構成できます。 Microsoft Entra エンタイトルメント管理を使用すると、ゲストをテナントに取り込む前に承認を使用してアクセス パッケージを構成し、アクセス レビュー中に継続的なアクセスが拒否されたときにゲストを自動的に削除することで、[外部ユーザーの ID およびアクセス管理ライフサイクル](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users)を管理できます。

[Image: 外部ユーザーのライフサイクルを示す図]

#### ディレクトリ サービスが必要なアプリケーションを移行する

一部の組織では、アプリケーションでの ID の読み取りと書き込み呼び出しのために、ディレクトリ サービスとして SAP IDM を使用していることがあります。 Microsoft Entra ID は、最新のアプリケーションに対しディレクトリ サービスを提供します。アプリケーションは、ユーザー、グループ、その他の ID 情報を照会および更新するための呼び出しを、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/overview) を介して行なえます。

ユーザーまたはグループを読み取るために、LDAP インターフェイスが引き続き必要なアプリケーションに対しては、いくつかのオプションが Microsoft Entra で用意されています。

- [Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/overview)は、クラウド内のアプリケーションと VM に ID サービスを提供し、ドメイン参加やセキュリティで保護された LDAP などの操作のために従来の AD DS 環境と互換性があります。 Domain Services では、ID 情報が Microsoft Entra ID からレプリケートされるため、クラウド専用の Microsoft Entra テナントや、オンプレミスの AD DS 環境と同期される Microsoft Entra テナントとも連携します。
- Microsoft Entra を使用して、[SuccessFactors からのワーカーをオンプレミスの Active Directory に](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial)追加している場合、アプリケーションは、その Windows Server Active Directory からユーザーを読み取ることができます。 アプリケーションで動的メンバーシップ グループも必要な場合には、Microsoft Entra 内の対応するグループから Windows Server AD グループを生成できます。 詳細情報については、「[Microsoft Entra クラウド同期を使ったグループ書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/group-writeback-cloud-sync)」を参照してください。
- これまで、別の LDAP ディレクトリを使用してきた組織であれば、[その LDAP ディレクトリにユーザーをプロビジョニングするように Microsoft Entra ID を構成](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)できます。

#### 統合インターフェイスを介した Microsoft Entra の拡張

Microsoft Entra には、次のような、サービス全体の統合と拡張のための複数のインターフェイスが含まれています。

- アプリケーションは、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/overview) を介して Microsoft Entra を呼び出して、ID 情報、構成とポリシーのクエリと更新、ログ、状態、レポートの取得を行えます。
- 管理者は、[SCIM](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)、[SOAP または REST](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector)、および [ECMA API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-custom-connector)を使用して、アプリケーションへのプロビジョニングを構成できます。
- 管理者は、[受信プロビジョニング API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-configure-app) を使用して、他のレコード ソース システムからワーカー レコードを取り込み、Windows Server AD と Microsoft Entra ID にユーザー更新プログラムを提供できます。
- Microsoft Entra ID ガバナンス を持つテナントの管理者は、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration)と[ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)からカスタム Azure Logic Apps の呼び出しを構成することもできます。 これにより、ユーザーのオンボード、オフボード、アクセス要求と割り当てのプロセスをカスタマイズできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-active-directory-to-entra-cloud-sync"} -->
## オンプレミスからのプロビジョニングと Entra Connect クラウド同期を使用してクラウド ユーザーとグループを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-active-directory-to-entra-cloud-sync
- Summary: この記事は、クラウド同期を使用してユーザーとグループをプロビジョニングする方法に関するチュートリアルです。

**シナリオ:** Microsoft Entra クラウド同期を使用して Active Directory からプロビジョニングされたクラウド ユーザーとグループを管理します。

### 前提条件

#### Microsoft Entra 管理センターで

- Microsoft では、組織に、[グローバル管理者の](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) ロールが永続的に割り当てられている 2 つのクラウド専用緊急アクセス アカウントを持っていることをお勧めします。 これらのアカウントは高い特権を持ち、特定の個人には割り当てられません。 これらのアカウントは、通常のアカウントを使用できない、または他のすべての管理者が誤ってロックアウトされたといったような、緊急または "ブレーク グラス" のシナリオに限定されます。これらのアカウントは、[緊急アクセス アカウントに関する推奨事項](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)に従って作成する必要があります。
- Microsoft Entra テナントに 1 つ以上の[カスタム ドメイン名](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)を追加します。 ユーザーは、このドメイン名のいずれかを使用してサインインできます。

#### オンプレミスの環境の場合

1. 4 GB 以上の RAM と .NET 4.7.1 以降のランタイムを搭載した、Windows Server 2016 以降が稼働するドメイン参加済みホスト サーバーを探す
2. サーバーと Microsoft Entra ID の間にファイアウォールがある場合は、次の項目を構成します:

    - エージェントが次のポートを介して Microsoft Entra ID に "送信" 要求を行うことができるようにします。

        | ポート番号 | 用途 |
        | --- | --- |
        | **80** | TLS/SSL 証明書を検証する際に証明書失効リスト (CRL) をダウンロードします |
        | **443** | サービスを使用したすべての送信方向の通信を処理する |
        | **8080** (省略可能) | ポート 443 が使用できない場合、エージェントは、ポート 8080 経由で 10 分おきにその状態をレポートします。 この状態はポータルに表示されます。 |

        ご利用のファイアウォールが送信元ユーザーに応じて規則を適用している場合は、ネットワーク サービスとして実行されている Windows サービスを送信元とするトラフィックに対してこれらのポートを開放します。
    - ファイアウォールまたはプロキシで安全なサフィックスの指定が許可されている場合は、**\*.msappproxy.net** および **\*.servicebus.windows.net** への接続を追加します。 そうでない場合は、毎週更新される [Azure データセンターの IP 範囲](https://www.microsoft.com/download/details.aspx?id=41653)へのアクセスを許可します。
    - エージェントは、初期登録のために **login.windows.net** と **login.microsoftonline.com** にアクセスする必要があります。 これらの URL にもファイアウォールを開きます。
    - 証明書の検証のために、URL **mscrl.microsoft.com:80**、**crl.microsoft.com:80**、**ocsp.msocsp.com:80**、**www.microsoft.com:80** のブロックを解除します。 他の Microsoft 製品でこれらの URL を証明書の検証に使用しているため、URL のブロックを既に解除している可能性があります。

### Microsoft Entra プロビジョニング エージェントをインストールする

[AD と Azure の基本的な環境](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/tutorial-basic-ad-azure)に関するチュートリアルを使用している場合、これは DC1 になります。 エージェントをインストールするには、これらの手順に従います。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. 左側のウィンドウで、[ **Entra Connect**] を選択し、[ **クラウド同期**] を選択します。

    [Image: [作業の開始] 画面を示すスクリーンショット。]
3. 左側のウィンドウで、[エージェント] を選択 **します**。
4. [ **オンプレミス エージェントのダウンロード**] を選択し、[ **同意する]** を選択してダウンロードします。

    [Image: エージェントのダウンロードを示すスクリーンショット。]
5. Microsoft Entra Connect プロビジョニング エージェント パッケージをダウンロードしたら、ダウンロード フォルダーから *AADConnectProvisioningAgentSetup.exe* インストール ファイルを実行します。
6. 開いた画面で、[ **ライセンス条項に同意** する] チェック ボックスをオンにし、[ **インストール**] を選択します。

    [Image: Microsoft Entra Provisioning Agent Package のライセンス条項を示すスクリーンショット。]
7. インストールが完了すると、構成ウィザードが開きます。 **[次へ]** を選択して構成を開始します。

    [Image: ようこそ画面を示すスクリーンショット。]
8. 少なくとも [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) ロールを持つアカウントでサインインします。 Internet Explorer のセキュリティ強化が有効になっている場合は、サインインがブロックされます。 その場合は、インストールを閉じ、 [Internet Explorer のセキュリティ強化を無効に](https://learn.microsoft.com/ja-jp/troubleshoot/developer/browsers/security-privacy/enhanced-security-configuration-faq)して、Microsoft Entra Provisioning Agent パッケージのインストールを再起動します。

    [Image: [Microsoft Entra ID の接続] 画面を示すスクリーンショット。]
9. **[サービス アカウントの構成]** 画面で、グループ管理サービス アカウント (gMSA) を選択します。 このアカウントはエージェント サービスの実行に使用されます。 マネージド サービス アカウントが別のエージェントによってドメインに既に構成されていて、2 つ目のエージェントをインストールしている場合は、[ **gMSA の作成**] を選択します。 システムは既存のアカウントを検出し、gMSA アカウントを使用するために新しいエージェントに必要なアクセス許可を追加します。 メッセージが表示されたら、次の 2 つのオプションのいずれかを選択します。

    - **gMSA の作成**: エージェントが **provAgentgMSA$** マネージド サービス アカウントを作成できるようにします。 グループ管理サービス アカウント ( `CONTOSO\provAgentgMSA$` など) は、ホスト サーバーが参加したのと同じ Active Directory ドメインに作成されます。 このオプションを使用するには、Active Directory ドメイン管理者の資格情報を入力します (推奨)。
    - **カスタム gMSA の使用**: このタスク用に手動で作成したマネージド サービス アカウントの名前を指定します。

    [Image: グループの管理対象サービス アカウントを構成する方法を示すスクリーンショット。]
10. 続けるには、 **[次へ]** を選択します。
11. **[Active Directory の接続]** 画面で、ドメイン名が **[構成済みドメイン]** の下に表示される場合は、次の手順に進みます。 それ以外の場合は、Active Directory ドメイン名を入力し、[ **ディレクトリの追加]** を選択します。

    [Image: 構成済みのドメインを示すスクリーンショット。]
12. Active Directory ドメイン管理者アカウントでサインインします。 ドメイン管理者アカウントには、有効期限が切れたパスワードがあってはなりません。 エージェントのインストール中にパスワードの有効期限が切れている場合や変更された場合は、新しい資格情報を使用してエージェントを再構成します。 この操作によってオンプレミス ディレクトリが追加されます。 [ **OK] を**選択し、[ **次へ** ] を選択して続行します。
13. **[次へ]** を選択して続行します。
14. **[構成の完了]** 画面で、 **[確認]** を選択します。 この操作によって、エージェントが登録されて再起動されます。

    [Image: 完了画面を示すスクリーンショット。]
15. 操作が完了すると、エージェントの構成が正常に検証されたことを示す通知が表示されます。 **[終了]** を選択します。 まだ最初の画面が表示される場合は、[ **閉じる**] を選択します。

### エエージェントのインストールを確認する

エージェントの検証は、Azure portal と、エージェントを実行するローカル サーバーで行われます。

#### Azure portal でエージェントを確認する

Microsoft Entra ID によってエージェントが登録されていることを確認するには、次の手順に従います。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **[Entra Connect**] を選択し、[**クラウド同期**] を選択します。

    [Image: [作業の開始] 画面を示すスクリーンショット。]
3. [ **クラウド同期** ] ページで、[ **エージェント** ] をクリックして、インストールしたエージェントを表示します。 エージェントが表示され、状態が **アクティブ**であることを確認します。

#### ローカル サーバー上のエージェントを確認する

エージェントが実行されていることを確認するには、次の手順に従います。

1. 管理者アカウントでサーバーにサインインします。
2. **[サービス**] に移動します。 *Start/Run/Services.msc* を使用してアクセスすることもできます。
3. [ **サービス**] で、 **Microsoft Azure AD Connect エージェント アップデーター** と **Microsoft Azure AD Connect プロビジョニング エージェント** が存在し、状態が **[実行中**] であることを確認します。

    [Image: Windows サービスを示すスクリーンショット。]

#### プロビジョニング エージェントのバージョンを確認する

実行中のエージェントのバージョンを確認するには、次の手順に従います。

1. *C:\Program Files\Microsoft Azure AD Connect プロビジョニング エージェントに*移動します。
2. *AADConnectProvisioningAgent.exe* を右クリックし、[プロパティ] を選択**します**。
3. [ **詳細** ] タブを選択します。製品バージョンの横にバージョン番号が表示されます。

### Microsoft Entra クラウド同期を構成する

プロビジョニングを構成して開始するには、次の手順に従います。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **Entra ID**&gt;、**Entra Connect**&gt;、そして**Cloud 同期**にアクセスします。

    Microsoft Entra Connect Cloud Sync のホームページを示すスクリーンショット。

1. **新しい構成**&gt;**AD から Microsoft Entra ID 同期**を選択します。
2. 同期するドメインを選択し、[ **作成**] を選択します。

Microsoft Entra Cloud Sync を構成する方法の詳細については、「 [Microsoft Entra ID への Active Directory のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure)」を参照してください。

### ユーザーが作成され、同期が実行されていることを確認する

ここで、同期範囲内にあるオンプレミス ディレクトリに存在していたユーザーが同期され、現在は Microsoft Entra テナントに存在することを確認します。 この同期操作が完了するまで数時間かかることがあります。 ユーザーが同期されていることを確認するには、次の手順に従います。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. テナントに新しいユーザーが表示されることを確認する

### いずれかのユーザーでサインインをテストする

1. https://myapps.microsoft.com に移動します
2. テナントで作成されたユーザー アカウントを使用してサインインします。 user@domain.onmicrosoft.com の形式を使用してサインインする必要があります。 ユーザーがオンプレミスでのサインインに使用するのと同じパスワードを使用します。

[Image: サインインしているユーザーのマイ アプリ ポータルを示すスクリーンショット。]

これで Microsoft Entra クラウド同期を使用してハイブリッド ID 環境が正常に構成されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-active-directory-to-entra-connect-sync"} -->
## オンプレミスと Entra Connect Sync からのプロビジョニングを使用してクラウド ユーザーとグループを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-active-directory-to-entra-connect-sync
- Summary: この記事では、接続同期を使用してユーザーとグループをプロビジョニングする方法に関するチュートリアルです。

**シナリオ：** Microsoft Entra Connect 同期を使用して、Active Directory からプロビジョニングされたクラウド ユーザーとグループを管理します。

### [前提条件]

- [Hyper-V](https://learn.microsoft.com/ja-jp/windows-server/virtualization/hyper-v/hyper-v-technology-overview) がインストールされているコンピューター。 [windows 10 または Windows Server 2016](https://learn.microsoft.com/ja-jp/virtualization/hyper-v-on-windows/about/supported-guest-os) コンピューターに Hyper-V をインストールすることをお勧めします。
- Azure サブスクリプション。 Azure サブスクリプションをお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) を作成してください。
- [外部ネットワーク アダプター](https://learn.microsoft.com/ja-jp/virtualization/hyper-v-on-windows/quick-start/connect-to-network)。仮想マシンがインターネットに接続できるようにします。
- Windows Server 2016 のコピー。

注

このチュートリアルでは、PowerShell スクリプトを使用して、チュートリアル環境をすばやく作成します。 各スクリプトでは、そのスクリプトの先頭で宣言された変数が使用されます。 変数は環境に合わせて変更してください。

このチュートリアルのスクリプトでは、Microsoft Entra Connect をインストールする前に、一般的な Windows Server Active Directory (Windows Server AD) 環境を作成します。 スクリプトは、関連するチュートリアルでも使用されます。

このチュートリアルで使用する PowerShell スクリプトは、 [GitHub](https://github.com/billmath/tutorial-phs) で入手できます。

### 仮想マシンを作成する

ハイブリッド ID 環境を作成するための最初のタスクは、オンプレミスのWindows Server AD サーバーとして使用する仮想マシンを作成することです。

注

ホスト コンピューターにおいて PowerShell でスクリプトを実行したことがない場合は、スクリプトを実行する前に、管理者として Windows PowerShell ISE 開き、`Set-ExecutionPolicy remotesigned` を実行します。 [ **実行ポリシーの変更** ] ダイアログで、[ **はい**] を選択します。

仮想マシンを作成するには:

1. Windows PowerShell ISE を管理者として開きます。
2. 次のスクリプトを実行します。

    ```powershell
    #Declare variables
    $VMName = 'DC1'
    $Switch = 'External'
    $InstallMedia = 'D:\ISO\en_windows_server_2016_updated_feb_2018_x64_dvd_11636692.iso'
    $Path = 'D:\VM'
    $VHDPath = 'D:\VM\DC1\DC1.vhdx'
    $VHDSize = '64424509440'
    
    #Create a new virtual machine
    New-VM -Name $VMName -MemoryStartupBytes 16GB -BootDevice VHD -Path $Path -NewVHDPath $VHDPath -NewVHDSizeBytes $VHDSize  -Generation 2 -Switch $Switch  
    
    #Set the memory to be non-dynamic
    Set-VMMemory $VMName -DynamicMemoryEnabled $false
    
    #Add a DVD drive to the virtual machine
    Add-VMDvdDrive -VMName $VMName -ControllerNumber 0 -ControllerLocation 1 -Path $InstallMedia
    
    #Mount installation media
    $DVDDrive = Get-VMDvdDrive -VMName $VMName
    
    #Configure the virtual machine to boot from the DVD
    Set-VMFirmware -VMName $VMName -FirstBootDevice $DVDDrive 
    ```

### オペレーティング システムをインストールする

仮想マシンの作成を完了するには、オペレーティング システムをインストールします。

1. Hyper-V マネージャーで、仮想マシンをダブルクリックします。
2. **[スタート] を選択します**。
3. プロンプトで、任意のキーを押して CD または DVD から起動します。
4. Windows Server のスタート ウィンドウで、言語を選択し、[ **次へ**] を選択します。
5. [ **今すぐインストール]** を選択します。
6. ライセンス キーを入力し、[ **次へ**] を選択します。
7. [ **ライセンス条項に同意する** ] チェック ボックスをオンにし、[ **次へ**] を選択します。
8. [ **カスタム: Windows のみをインストールする (詳細)]**を選択します。
9. [ **次へ**] を選択します。
10. インストールが完了したら、仮想マシンを再起動します。 サインインし、[Windows Update] をオンにします。 更新プログラムをインストールして、VM が完全に最新であることを確認します。

### Windows Server AD の前提条件をインストールする

Windows Server ADをインストールする前に、前提条件をインストールするスクリプトを実行します。

1. Windows PowerShell ISE を管理者として開きます。
2. `Set-ExecutionPolicy remotesigned` を実行します。 **[実行ポリシーの変更**] ダイアログで、[**はい] を [すべて] に**選択します。
3. 次のスクリプトを実行します。

    ```powershell
    #Declare variables
    $ipaddress = "10.0.1.117" 
    $ipprefix = "24" 
    $ipgw = "10.0.1.1" 
    $ipdns = "10.0.1.117"
    $ipdns2 = "4.2.2.2" 
    $ipif = (Get-NetAdapter).ifIndex 
    $featureLogPath = "c:\poshlog\featurelog.txt" 
    $newname = "DC1"
    $addsTools = "RSAT-AD-Tools" 
    
    #Set a static IP address
    New-NetIPAddress -IPAddress $ipaddress -PrefixLength $ipprefix -InterfaceIndex $ipif -DefaultGateway $ipgw 
    
    # Set the DNS servers
    Set-DnsClientServerAddress -InterfaceIndex $ipif -ServerAddresses ($ipdns, $ipdns2)
    
    #Rename the computer 
    Rename-Computer -NewName $newname -force 
    
    #Install features 
    New-Item $featureLogPath -ItemType file -Force 
    Add-WindowsFeature $addsTools 
    Get-WindowsFeature | Where installed >>$featureLogPath 
    
    #Restart the computer 
    Restart-Computer
    ```

### Windows Server AD 環境を作成する

次に、環境を作成するために Active Directory Domain Services をインストールして構成します。

1. Windows PowerShell ISE を管理者として開きます。
2. 次のスクリプトを実行します。

    ```powershell
    #Declare variables
    $DatabasePath = "c:\windows\NTDS"
    $DomainMode = "WinThreshold"
    $DomainName = "contoso.com"
    $DomainNetBIOSName = "CONTOSO"
    $ForestMode = "WinThreshold"
    $LogPath = "c:\windows\NTDS"
    $SysVolPath = "c:\windows\SYSVOL"
    $featureLogPath = "c:\poshlog\featurelog.txt" 
    $Password = "Pass1w0rd"
    $SecureString = ConvertTo-SecureString $Password -AsPlainText -Force
    
    #Install Active Directory Domain Services, DNS, and Group Policy Management Console 
    start-job -Name addFeature -ScriptBlock { 
    Add-WindowsFeature -Name "ad-domain-services" -IncludeAllSubFeature -IncludeManagementTools 
    Add-WindowsFeature -Name "dns" -IncludeAllSubFeature -IncludeManagementTools 
    Add-WindowsFeature -Name "gpmc" -IncludeAllSubFeature -IncludeManagementTools } 
    Wait-Job -Name addFeature 
    Get-WindowsFeature | Where installed >>$featureLogPath
    
    #Create a new Windows Server AD forest
    Install-ADDSForest -CreateDnsDelegation:$false -DatabasePath $DatabasePath -DomainMode $DomainMode -DomainName $DomainName -SafeModeAdministratorPassword $SecureString -DomainNetbiosName $DomainNetBIOSName -ForestMode $ForestMode -InstallDns:$true -LogPath $LogPath -NoRebootOnCompletion:$false -SysvolPath $SysVolPath -Force:$true
    ```

### Windows Server AD ユーザーを作成する

次に、テスト用のユーザー アカウントを作成します。 オンプレミスの Active Directory 環境でこのアカウントを作成します。 その後、アカウントは Microsoft Entra ID に同期されます。

1. Windows PowerShell ISE を管理者として開きます。
2. 次のスクリプトを実行します。

    ```powershell
    #Declare variables
    $Givenname = "Allie"
    $Surname = "McCray"
    $Displayname = "Allie McCray"
    $Name = "amccray"
    $Password = "Pass1w0rd"
    $Identity = "CN=ammccray,CN=Users,DC=contoso,DC=com"
    $SecureString = ConvertTo-SecureString $Password -AsPlainText -Force
    
    #Create the user
    New-ADUser -Name $Name -GivenName $Givenname -Surname $Surname -DisplayName $Displayname -AccountPassword $SecureString
    
    #Set the password to never expire
    Set-ADUser -Identity $Identity -PasswordNeverExpires $true -ChangePasswordAtLogon $false -Enabled $true
    ```

### Microsoft Entra テナントを作成する

お持ちでない場合は、「 [Microsoft Entra ID で新しいテナントを作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/create-new-tenant) する」の記事の手順に従って、新しいテナントを作成します。

### Microsoft Entra ID でハイブリッド ID 管理者を作成する

次のタスクは、ハイブリッド ID 管理者アカウントを作成することです。 このアカウントは、Microsoft Entra Connect のインストール中に Microsoft Entra Connector アカウントを作成するために使用されます。 Microsoft Entra Connector アカウントは、Microsoft Entra ID に情報を書き込むために使用されます。

ハイブリッド ID 管理者アカウントを作成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Users** を参照する
3. [**新しいユーザー**] を選択&gt;**新しいユーザーを作成します**。
4. [ **新しいユーザーの作成** ] ウィンドウで、新しいユーザーの **表示名** と **ユーザー プリンシパル名**を入力します。 テナントのハイブリッド ID 管理者アカウントを作成しているところです。 一時パスワードを表示およびコピーできます。
    1. [ **割り当て]** で [ **ロールの追加]** を選択し、[ **ハイブリッド ID 管理者] を選択します**。
5. 次に、[ **確認と作成**&gt;**作成**] を選択します。
6. 新しい Web ブラウザー ウィンドウで、新しいハイブリッド ID 管理者アカウントと一時パスワードを使用して `myapps.microsoft.com` にサインインします。

### Microsoft Entra Connect をダウンロードしてインストールする

ここで、Microsoft Entra Connect をダウンロードしてインストールします。 インストール後、高速インストールを使用します。

1. [Microsoft Entra Connect](https://www.microsoft.com/download/details.aspx?id=47594) をダウンロードします。
2. *AzureADConnect.msi* に移動し、ダブルクリックしてインストール ファイルを開きます。
3. [ **ようこそ**] で、チェックボックスをオンにしてライセンス条項に同意し、[続行] を選択 **します**。
4. **[高速設定]** で、[**高速設定を使用**] を選択します。
5. [ **Microsoft Entra ID への接続] で、Microsoft Entra ID** のハイブリッド ID 管理者アカウントのユーザー名とパスワードを入力します。 [ **次へ**] を選択します。
6. [ **AD DS への接続**] で、エンタープライズ管理者アカウントのユーザー名とパスワードを入力します。 [ **次へ**] を選択します。
7. [ **構成の準備完了]** で、[インストール] を選択 **します**。
8. インストールが完了したら、[終了] を選択 **します**。
9. 次に、Synchronization Service Manager または同期規則エディターを使用する前に、サインアウトしてから、もう一度サインインします。

### ポータルでユーザーを確認する

次に、オンプレミスの Active Directory テナント内のユーザーが同期され、Microsoft Entra テナントに存在することを確認します。 このセクションが完了するまでに数時間かかることがあります。

ユーザーが同期されていることを確認するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** を参照する
3. テナントに新しいユーザーが表示されていることを確認します。

    [Image: ユーザーが Microsoft Entra ID で同期されたことを確認するスクリーンショット。]

### ユーザー アカウントでサインインして同期をテスト

Windows Server AD テナントのユーザーが Microsoft Entra テナントと同期されていることをテストするには、次のいずれかのユーザーとしてサインインします。

1. https://myapps.microsoft.com にアクセスします。
2. 新しいテナントで作成されたユーザー アカウントを使用してサインインします。

    ユーザー名には、`user@domain.onmicrosoft.com` という形式を使用します。 ユーザーがオンプレミスの Active Directory へのサインインに使用するのと同じパスワードを使用します。

ハイブリッド ID 環境を正常に設定できました。これは、Azure で提供されるものをテストしたり習熟したりするために使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-entra-to-active-directory-groups"} -->
## Microsoft Entra Cloud Sync を使用してオンプレミスの Active Directory ベースのアプリ (Kerberos) を管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-entra-to-active-directory-groups
- Summary: この記事は、ユーザーとグループを Microsoft Entra ID から Active Directory にプロビジョニングし、Microsoft Entra ID で管理する方法に関するチュートリアルです。

**シナリオ:**クラウドからプロビジョニングされ、クラウドで管理されるActive Directory グループを使用して、オンプレミス アプリケーションを管理します。 Microsoft Entra クラウド同期を使用すると、Microsoft Entra ID ガバナンスの機能を利用してアクセス関連の要求を制御および修復しながら、AD でのアプリケーションの割り当てを完全に管理できます。

重要

Microsoft Entra Connect Sync でのグループ ライトバック v2 のプレビューは非推奨となり、サポートされなくなりました。

Microsoft Entra Cloud Sync を使用して、クラウド セキュリティ グループをオンプレミスの Active Directory Domain Services (AD DS) にプロビジョニングできます。

Microsoft Entra Connect Sync でグループ ライトバック v2 を使用する場合は、同期クライアントを Microsoft Entra Cloud Sync に移動する必要があります。Microsoft Entra Cloud Sync に移行する資格があるかどうかを確認するには、ユーザー同期ウィザードを使用します。

ウィザードで推奨されているように Microsoft Cloud Sync を使用できない場合は、Microsoft Entra Connect Sync と並行して Microsoft Entra Cloud Sync を実行できます。その場合は、Microsoft Entra Cloud Sync を実行して、クラウド セキュリティ グループをオンプレミスの AD DS にプロビジョニングするだけです。

MICROSOFT 365 グループを AD DS にプロビジョニングする場合は、グループ ライトバック v1 を引き続き使用できます。

### 前提条件

このシナリオを実装するには、次の前提条件が必要です。

- 少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)ロールを持つ Microsoft Entra アカウント。
- Windows Server 2016 オペレーティング システム以降のオンプレミス Active Directory Domain Services (AD DS) 環境。

    - AD DS スキーマ属性 *msDS-ExternalDirectoryObjectId に*必要です。
- ビルド バージョンが [1.1.1367.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/reference-version-history#1113700) 以降のプロビジョニング エージェント。

    注

    サービス アカウントへのアクセス許可は、クリーン インストール中にのみ割り当てられます。 以前のバージョンからアップグレードする場合は、PowerShell を使用して手動でアクセス許可を割り当てます。

    ```powershell
    $credential = Get-Credential
    
    Set-AAD DSCloudSyncPermissions -PermissionType UserGroupCreateDelete -TargetDomain "FQDN of domain" -TargetDomainCredential $credential
    ```

    すべての子孫グループとユーザーのすべてのプロパティの読み取り、書き込み、作成、および削除を許可していることを確認します。

    これらのアクセス許可は、 [既定では、Microsoft Entra プロビジョニング エージェント gMSA PowerShell コマンドレット](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-gmsa-cmdlets#grant-permissions-to-a-specific-domain)によって AdminSDHolder オブジェクトに適用されません。
- プロビジョニング エージェントは、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 用のポート TCP/389 およびグローバル カタログ用 TCP/3268 上の 1 つ以上のドメイン コントローラーと通信できる必要があります。

    - 無効なメンバーシップ参照をフィルターで除外するための、グローバル カタログ検索に必要です。
- ビルド バージョンが [2.2.8.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#2280) 以降の Microsoft Entra Connect。

    - Microsoft Entra Connect を使用して同期されるオンプレミスのユーザー メンバーシップをサポートするために必要です。
    - `AD DS:user:objectGUID`を`Microsoft Entra ID:user:onPremisesObjectIdentifier`に同期するために必要です。

詳細については、「 [クラウド同期でサポートされるグループとスケールの制限」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites?tabs=public-cloud#supported-groups-and-scale-limits)。

### サポートされるグループ

このシナリオでは、以下のグループのみがサポートされます。

- クラウドで作成されたセキュリティ グループまたはソース オブ オーソリティ (SOA) で変換されたセキュリティ グループのみがサポートされます。
- 割り当てられたメンバーシップ グループまたは動的メンバーシップ グループ。
- オンプレミスの同期されたユーザーまたはクラウドで作成されたセキュリティ グループが含まれます。
- クラウドで作成されたセキュリティ グループのメンバーであるオンプレミス同期ユーザーは、同じドメインまたは同じフォレストの他のドメインから取得できます
- クラウドで作成されたセキュリティ グループは[ユニバーサル グループ スコープ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/understand-security-groups#group-scope)を使用して AD DS に書き戻されるため、フォレストはユニバーサル グループをサポートする必要があります
- メンバー数は 50,000 人以下
- 参照グループにおいて、直接の子グループはそれぞれ1つのメンバーとしてカウントされます。

### グループを AD DS にプロビジョニングする際の考慮事項

グループ SOA を変換した後でグループを AD DS にプロビジョニングし直す場合は、元の組織単位 (OU) にプロビジョニングし直します。 この方法により、Microsoft Entra Cloud Sync は、変換されたグループを AD DS に既に存在するグループと同じものとして認識します。

Cloud Sync は、両方のグループが同じセキュリティ識別子 (SID) を共有しているため、変換されたグループを認識します。 グループを別の OU にプロビジョニングすると、同じ SID が維持され、Microsoft Entra Cloud Sync によって既存のグループが更新されますが、アクセス制御リストに問題が発生する可能性があります。 アクセス許可は常にコンテナー間で正常に転送されるとは限りません。明示的なアクセス許可のみがグループでプロビジョニングされます。 OU に適用された元の OU またはグループ ポリシー オブジェクトのアクセス許可から継承されたアクセス許可は、グループでプロビジョニングされません。

SOA を変換する前に、次の推奨手順を検討してください。

1. 可能であれば、SOA を特定の組織単位に変換する予定のグループを移動します。 グループを移動できない場合は、グループの SOA を変換する前に、各グループの OU パスを元の OU パスに設定します。 元の OU パスを設定する方法の詳細については、「[Microsoft Entra IDからActive Directoryにユーザーとグループをプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)」を参照してください。
2. SOA を変更します。
3. グループを AD DS にプロビジョニングする場合は、「[Microsoft Entra ID から Active Directory にユーザーとグループをプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)」の説明に従って属性マッピングを設定します。
4. 他のグループのプロビジョニングを有効にする前に、最初にオンデマンド プロビジョニングを実行します。

AD DS にプロビジョニングされるグループのターゲットの場所を構成する方法の詳細については、「 [ターゲット コンテナーの構成」](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory#configure-the-target-container)を参照してください。

### Group SOA を使用してオンプレミスの AD DS ベースのアプリを管理する

このシナリオでは、AD DS ドメイン内のグループがアプリケーションによって使用されている場合、グループの SOA を Microsoft Entra に変換できます。 その後、エンタイトルメント管理やアクセス レビューなど、Microsoft Entra で行われたグループにメンバーシップの変更をプロビジョニングし、Microsoft Entra Cloud Sync を使用して AD DS に戻すことができます。このモデルでは、アプリを変更したり、新しいグループを作成したりする必要はありません。

[Image: Group Source of Authority への切り替えの概念図のスクリーンショット。]

アプリケーションで Group SOA オプションを使用するには、次の手順を使用します。

#### アプリケーションを作成して SOA を変換する

1. Microsoft Entra 管理センターを使用して、AD DS ベースのアプリケーションを表す Microsoft Entra ID でアプリケーションを作成し、ユーザー割り当てを要求するようにアプリケーションを構成します。
2. 変換する予定の AD DS グループが既に Microsoft Entra に同期されていること、および AD DS グループのメンバーシップがユーザーのみであり、必要に応じて Microsoft Entra にも同期される他のグループであることを確認します。 グループまたはグループのメンバーが Microsoft Entra で表されていない場合、グループの SOA を変換することはできません。
3. SOA を既存の同期されたクラウド グループに変換します。
4. SOA を変換した後、 [グループ プロビジョニングを AD DS に](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory) 使用して、このグループに対する後続の変更を AD DS にプロビジョニングします。 グループ プロビジョニングが有効になると、Microsoft Entra Cloud Sync は、変換されたグループが既に AD DS にあるグループと同じグループであることを認識します。これは、両方のグループに同じセキュリティ識別子 (SID) があるためです。 変換されたクラウド グループを AD DS にプロビジョニングすると、新しい AD DS グループを作成する代わりに、既存の AD DS グループが更新されます。

#### SOA 変換されたグループのメンバーシップを管理するように Microsoft Entra 機能を構成する

1. [アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)を作成します。 前の手順のアプリケーションとセキュリティ グループを、アクセス パッケージのリソースとして追加します。 アクセス パッケージで直接割り当てポリシーを構成します。
2. [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)で、AD DS ベースのアプリへのアクセスを必要とする同期されたユーザーをアクセス パッケージに割り当てます。
3. Microsoft Entra Cloud Sync が次の同期を完了するまで待ちます。 Active Directory ユーザーとコンピューターを使用して、正しいユーザーがグループのメンバーとして存在することを確認します。
4. AD DS ドメイン監視で、プロビジョニング エージェントを実行する [gMSA アカウント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#group-managed-service-accounts) のみを許可し、新しい AD DS グループの [メンバーシップを変更する承認](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-security-group-management) を許可します。

詳細については、「 [クラウド優先体制の採用: グループの権限ソースをクラウドに変換する (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/concept-source-of-authority-overview)を参照してください。

### 新しくプロビジョニングされたクラウド セキュリティ グループを使用してオンプレミスの AD DS を管理する

このシナリオでは、クラウド同期グループ プロビジョニングによって作成された新しいグループの SID、名前、または識別名を確認するようにアプリケーションを更新します。 このシナリオは次の場合に適用されます。

- 初めて AD DS ドメインに接続される新しいアプリケーションのデプロイ。
- アプリケーションにアクセスするユーザーの新しいコーホート。
- アプリケーションの最新化のために、既存の AD DS グループへの依存を削減する。

`Domain Admins` グループのメンバーシップを現在チェックしているアプリケーションは、新しく作成された AD DS グループも確認するために更新する必要があります。

次のセクションの手順に従って、新しいグループを使用するようにアプリケーションを構成します。

#### アプリケーションとグループを作成する

1. Microsoft Entra 管理センターを使用して、AD DS ベースのアプリケーションを表す Microsoft Entra ID でアプリケーションを作成し、ユーザーの割り当てを要求するようにアプリケーションを構成します。
2. Microsoft Entra ID で新しいセキュリティ グループを作成します。
3. [AD DS へのグループ プロビジョニングを](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)使用して、このグループを AD DS にプロビジョニングします。
4. Active Directory ユーザーとコンピューターを起動し、生成された新しい AD DS グループが AD DS ドメインに作成されるまで待ちます。 存在する場合は、新しい AD DS グループの識別名、ドメイン、アカウント名、および SID を記録します。

#### 新しいグループを使用するようにアプリケーションを構成する

1. アプリケーションが LDAP 経由で AD DS を使用する場合は、新しい AD DS グループの識別名を使用してアプリケーションを構成します。 アプリケーションで Kerberos 経由で AD DS を使用する場合は、SID または新しい AD DS グループのドメインとアカウント名を使用してアプリケーションを構成します。
2. [アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)を作成します。 前の手順のアプリケーションとセキュリティ グループを、アクセス パッケージのリソースとして追加します。 アクセス パッケージで直接割り当てポリシーを構成します。
3. [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)で、AD DS ベースのアプリへのアクセスを必要とする同期されたユーザーをアクセス パッケージに割り当てます。
4. 新しい AD DS グループが新しいメンバーで更新されるまで待ちます。 Active Directory ユーザーとコンピューターを使用して、正しいユーザーがグループのメンバーとして存在することを確認します。
5. AD DS ドメインの監視で、プロビジョニング エージェント[の承認](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#group-managed-service-accounts)を実行する [gMSA アカウント](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-security-group-management)のみを許可して、新しい AD DS グループのメンバーシップを変更します。

この新しいアクセス パッケージを使用して、AD DS アプリケーションへのアクセスを管理できるようになりました。

### 既存のグループ オプションを構成する

このシナリオ オプションでは、既存のグループの入れ子になったグループ メンバーとして新しい AD DS セキュリティ グループを追加します。 このシナリオは、特定のグループ アカウント名、SID、または識別名にハードコーディングされた依存関係があるアプリケーションのデプロイに適用できます。

そのグループをアプリケーションの既存の AD DS グループに入れ子にすると、次のことが可能になります。

- ガバナンス機能によって割り当てられ、アプリにアクセスして適切な Kerberos チケットを持つ Microsoft Entra ユーザー。 このチケットには、既存のグループの SID が含まれています。 ネスティングは、AD DS グループのネスティング規則によって許可されています。

アプリが LDAP を使用し、入れ子になったグループ メンバーシップに従っている場合、Microsoft Entra ユーザーが自分のメンバーシップの 1 つとして既存のグループを持っていることがわかります。

#### 既存のグループの適格性を判断する

1. Active Directory ユーザーとコンピューターを起動し、アプリケーションで使用されている既存の AD DS グループの識別名、種類、スコープを記録します。
2. 既存のグループが `Domain Admins`、 `Domain Guests`、 `Domain Users`、 `Enterprise Admins`、 `Enterprise Key Admins`、 `Group Policy Creation Owners`、 `Key Admins`、 `Protected Users`、または `Schema Admins`されている場合は、上記のように新しいグループを使用するようにアプリケーションを変更する必要があります。これらのグループはクラウド同期では使用できないためです。
3. グループがグローバル スコープを持つ場合は、ユニバーサル スコープを持つようにグループを変更します。 グローバル グループは、ユニバーサル グループをメンバーとして持つことはできません。

#### アプリケーションとグループを作成する

1. Microsoft Entra 管理センターで、AD DS ベースのアプリケーションを表す Microsoft Entra ID でアプリケーションを作成し、ユーザーの割り当てを要求するようにアプリケーションを構成します。
2. Microsoft Entra ID で新しいセキュリティ グループを作成します。
3. [AD DS へのグループ プロビジョニングを](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)使用して、このグループを AD DS にプロビジョニングします。
4. Active Directory ユーザーとコンピューターを起動し、生成された新しい AD DS グループが AD DS ドメインに作成されるまで待ちます。 存在する場合は、新しい AD DS グループの識別名、ドメイン、アカウント名、および SID を記録します。

#### 新しいグループを使用するようにアプリケーションを構成する

1. Active Directory ユーザーとコンピューターを使用して、新しい AD DS グループを既存の AD DS グループのメンバーとして追加します。
2. [アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)を作成します。 上記の「アプリケーション **とグループの作成** 」セクションの説明に従って、手順 1 のアプリケーションと手順 3 のセキュリティ グループをアクセス パッケージのリソースとして追加します。 アクセス パッケージで直接割り当てポリシーを構成します。
3. [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)で、AD DS ベースのアプリへのアクセスを必要とする同期されたユーザーを、引き続きアクセスが必要な既存の AD DS グループのユーザー メンバーを含むアクセス パッケージに割り当てます。
4. 新しい AD DS グループが新しいメンバーで更新されるまで待ちます。 Active Directory ユーザーとコンピューターを使用して、正しいユーザーがグループのメンバーとして存在することを確認します。
5. Active Directory ユーザーとコンピューターを使用して、新しい AD DS グループとは別に、既存のメンバーを既存の AD DS グループから削除します。
6. AD DS ドメインの監視で、プロビジョニング エージェント[の承認](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#group-managed-service-accounts)を実行する [gMSA アカウント](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-security-group-management)のみを許可して、新しい AD DS グループのメンバーシップを変更します。

その後、新しいアクセス パッケージを使用して、AD DS アプリケーションへのアクセスを管理できます。

### アプリ アクセスのトラブルシューティング

ドメインに参加しているデバイスにサインインする新しい AD DS グループのユーザーが、新しい AD DS グループ メンバーシップを含まないドメイン コントローラーからのチケットを持っている可能性があります。 Cloud Sync がユーザーを新しい AD DS グループにプロビジョニングする前に、チケットが発行される場合があります。 ユーザーは、アプリケーションへのアクセスにチケットを使用できません。 チケットの有効期限が切れるのを待ち、新しいチケットが発行されるまで待つ必要があります。 または、チケットを消去してサインアウトしてから、ドメインにサインインし直す必要があります。 詳細については、 [klist](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/klist) を参照してください。

### 既存の Microsoft Entra Connect グループ書き戻し「v2」をご利用のお客様

Microsoft Entra Connect グループ ライトバック v2 を使用する場合は、Cloud Sync グループ プロビジョニングを利用する前に、AD DS への Cloud Sync プロビジョニングに移行する必要があります。 詳細については、「 [Microsoft Entra Connect Sync グループ ライトバック V2 を Microsoft Entra Cloud Sync に移行する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/migrate-group-writeback)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-ldap"} -->
## オンプレミス LDAP ベースのアプリへのプロビジョニングを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-ldap
- Summary: このドキュメントでは、ユーザーをオンプレミスの LDAP ディレクトリにプロビジョニングするために Microsoft Entra ID を構成する方法について説明します。

このドキュメントでは、ユーザーを Microsoft Entra ID から LDAP ディレクトリに自動的にプロビジョニングおよびプロビジョニング解除するために実行する必要がある手順について説明します。 このドキュメントでは、LDAP ディレクトリの例として AD LDS にユーザーをプロビジョニングする方法を説明しますが、プロビジョニングは、サポート対象 (以降のセクションで説明) のあらゆる LDAP ディレクトリ サーバーに対して行うことができます。 このソリューションを使用した Active Directory Domain Services へのユーザーのプロビジョニングはサポートされていません。

このサービスが実行する内容、しくみ、よく寄せられる質問の重要な詳細については、[Microsoft Entra ID による SaaS アプリへのユーザー プロビジョニングとプロビジョニング解除の自動化](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)および[オンプレミス アプリケーション プロビジョニング アーキテクチャ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture)に関する記事を参照してください。 次のビデオでは、オンプレミス プロビジョニングの概要を紹介しています。

### LDAP ディレクトリにユーザーをプロビジョニングするための前提条件

#### オンプレミスの前提条件

- ディレクトリ サーバーを使用してユーザーにクエリを実行するアプリケーション。
- Active Directory Domain Services 以外のターゲット ディレクトリ。ユーザーを作成、更新、削除できます。 たとえば、Active Directory Lightweight Services (AD LDS) などです。 このディレクトリ インスタンスは、ユーザーを Microsoft Entra ID にプロビジョニングするのにも使用されるディレクトリにはしないでください。両方のシナリオが存在すると、Microsoft Entra Connect でループが作成される可能性があるためです。
- プロビジョニング エージェントをホストするための RAM が 3 GB 以上のコンピューター。 このコンピューターには、Windows Server 2016 以降のバージョンの Windows Server、ターゲット ディレクトリへの接続、および login.microsoftonline.com、[その他の Microsoft Online Services](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)、[Azure](https://learn.microsoft.com/ja-jp/azure/azure-portal/azure-portal-safelist-urls?tabs=public-cloud) ドメインへの送信接続が必要です。 1 つの例は、Azure IaaS でホストされているか、またはプロキシの背後にある Windows Server 2016 仮想マシンです。
- .NET Framework 4.7.2 をインストールする必要があります。
- 省略可能: 必須ではありませんが、[Windows Server 用の Microsoft Edge](https://www.microsoft.com/en-us/edge?r=1) をダウンロードし、Internet Explorer の代わりに使用することをおすすめします。

##### サポートされている LDAP ディレクトリ サーバー

コネクタは、さまざまな手法に基づいて LDAP サーバーを検出し、識別します。 コネクタでは、ルート DSE、ベンダー名、バージョンを使用し、スキーマを調べて LDAP サーバーに存在している既知の一意のオブジェクトと属性を見つけます。

- OpenLDAP
- Microsoft Active Directory ライトウェイト ディレクトリ サービス (AD LDS)
- 389 Directory Server
- Apache Directory Server
- IBM Tivoli DS
- Isode Directory
- NetIQ eDirectory
- Novell eDirectory
- Open DJ
- Open DS
- Oracle (以前は Sun ONE) Directory Server Enterprise Edition
- RadiantOne Virtual Directory Server (VDS)

詳細については、「[汎用 LDAP コネクタ リファレンス](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/reference/microsoft-identity-manager-2016-connector-genericldap)」を参照してください。

#### クラウドの要件

- Microsoft Entra ID P1 あるいは Premium P2 (または EMS E3 または E5) を使用する、Microsoft Entra テナント。

    この機能を使用するには、Microsoft Entra ID P1 ライセンスが必要です。 自分の要件に適したライセンスを探すには、「[一般提供されている Microsoft Entra ID の機能の比較](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」を参照してください。
- プロビジョニング エージェントを構成するためのハイブリッド ID 管理者ロールと、Azure portal でプロビジョニングを構成するためのアプリケーション管理者またはクラウド アプリケーション管理者ロール。
- LDAP ディレクトリにプロビジョニングされる Microsoft Entra ユーザーには、ディレクトリ サーバー スキーマで必要となる各ユーザーに固有の属性が既に設定されている必要があります。 たとえば、POSIX ワークロードをサポートするために、ディレクトリ サーバーで各ユーザーがユーザー ID 番号として 10000 から 30000 までの一意の番号を持つ必要がある場合は、ユーザーの既存の属性からその番号を生成するか、Microsoft Entra スキーマを拡張し、LDAP ベースのアプリケーションのスコープ内のユーザーにその属性を設定する必要があります。 追加のディレクトリ拡張機能を作成する方法については、「[Graph 拡張機能](https://learn.microsoft.com/ja-jp/graph/extensibility-overview?tabs=http#directory-azure-ad-extensions)」を参照してください。

#### 推奨事項と制限事項

次の箇条書きは、より多くの推奨事項と制限事項です。

- クラウド同期とオンプレミス アプリのプロビジョニングに同じエージェントを使用することはできません。 クラウド同期には別のエージェントを使用し、もう 1 つはオンプレミス アプリのプロビジョニングに使用をお勧めします。
- 現時点AD LDS、ユーザーをパスワードでプロビジョニングすることはできません。 そのため、AD LDS のパスワード ポリシーを無効にするか、ユーザーを無効状態でプロビジョニングする必要があります。
- 他のディレクトリ サーバーの場合、初期のランダムなパスワードを設定できますが、Microsoft Entra ユーザーのパスワードをディレクトリ サーバーにプロビジョニングすることはできません。
- Microsoft Entra ID から Active Directory Domains Services へのユーザーのプロビジョニングはサポートされていません。
- LDAP から Microsoft Entra ID へのユーザーのプロビジョニングはサポートされていません。
- ディレクトリ サーバーへのグループとユーザー メンバーシップのプロビジョニングはサポートされていません。

### 実行プロファイルの選択

ディレクトリ サーバーと対話するようにコネクタの構成を作成する場合は、まず、コネクタがディレクトリのスキーマを読み取るように構成し、そのスキーマを Microsoft Entra ID のスキーマにマップしてから、実行プロファイルを介してコネクタが継続的に使用するアプローチを構成します。 構成する各実行プロファイルは、ディレクトリ サーバーからデータをインポートまたはエクスポートするためにコネクタが LDAP 要求を生成する方法を指定します。 コネクタを既存のディレクトリ サーバーにデプロイする前に、組織内のディレクトリ サーバー オペレーターと、そのディレクトリ サーバーで行なわれる操作のパターンについて話し合う必要があります。

- 構成が完了すると、プロビジョニング サービスが開始する際、**完全インポート**実行プロファイルで構成された相互作用が自動的に実行されます。 この実行プロファイルでは、コネクタは、LDAP 検索操作を使用して、ディレクトリからのユーザーのすべてのレコードを読み取ります。 この実行プロファイルは、後で Microsoft Entra ID がユーザーに変更を加える必要がある場合に、そのユーザーに対して新しいオブジェクトを作成するのではなく、ディレクトリ内のそのユーザーの既存のオブジェクトを更新することが必要になります。
- 新しいユーザーをアプリケーションに割り当てる場合や既存のユーザーを更新する場合など、Microsoft Entra ID で変更が行われるたびに、プロビジョニング サービスによって、**エクスポート**実行プロファイルで LDAP 相互作用が実行されます。 **エクスポート**実行プロファイルでは、ディレクトリの内容を Microsoft Entra ID と同期させるために、Microsoft Entra ID によって LDAP 要求が発行され、ディレクトリ内のオブジェクトに対する追加、変更、削除、または名前の変更が行われます。
- ディレクトリでサポートされている場合は、必要に応じて**差分インポート**実行プロファイルを構成することもできます。 この実行プロファイルでは、前回の完全インポート、または差分インポート以降に Microsoft Entra ID 以外のディレクトリで行われた変更が Microsoft Entra ID によって読み取られます。 差分インポートをサポートするようにディレクトリが構成されていない可能性があるため、この実行プロファイルはオプションです。 たとえば、組織が OpenLDAP を使用している場合、OpenLDAP はアクセス ログ オーバーレイ機能を有効にしてデプロイされている必要があります。

### Microsoft Entra LDAP コネクタがディレクトリ サーバーとどのように対話するかを決定する

コネクタを既存のディレクトリ サーバーにデプロイする前に、ディレクトリ サーバーとの統合方法について、組織内のディレクトリ サーバー オペレーターと話し合う必要があります。 収集する情報には、ネットワーク情報 (ディレクトリ サーバーへの接続方法、コネクタがディレクトリ サーバーに対して自身を認証する方法、ユーザーをモデル化するためにディレクトリ サーバーで選択されているスキーマ、名前付けコンテキストのベース識別名とディレクトリ階層ルール、ディレクトリ サーバー内のユーザーを Microsoft Entra ID のユーザーに関連付ける方法、およびユーザーが Microsoft Entra ID でスコープから外れる場合の動作) が含まれます。 このコネクタをデプロイするには、ディレクトリ サーバーの構成の変更と Microsoft Entra ID の構成の変更が必要になる場合があります。 運用環境での Microsoft Entra ID とサードパーティのディレクトリ サーバーの統合を伴うデプロイの場合、この統合のための支援、ガイダンス、サポートのために、お客様がディレクトリ サーバー ベンダーまたはデプロイ パートナーと協働することをお勧めします。 この記事では、AD LDS と OpenLDAP の 2 つのディレクトリについて、次のサンプル値を使用します。

| 構成設定 | 値が設定されている場所 | 値の例 |
| --- | --- | --- |
| ディレクトリ サーバーのホスト名 | 構成ウィザードの **[接続]** ページ | `APP3` |
| ディレクトリ サーバーのポート番号 | 構成ウィザードの **[接続]** ページ | 636。LDAP over SSL/TLS (LDAPS) の場合は、ポート 636 を使用します。 `Start TLS` の場合は、ポート 389 を使用します。 |
| ディレクトリ サーバーに自身を識別するためのコネクタのアカウント | 構成ウィザードの **[接続]** ページ | AD LDS の場合は `CN=svcAccountLDAP,CN=ServiceAccounts,CN=App,DC=contoso,DC=lab`、OpenLDAP の場合は `cn=admin,dc=contoso,dc=lab` |
| コネクタがディレクトリ サーバーに対して自身を認証するためのパスワード | 構成ウィザードの **[接続]** ページ |  |
| ディレクトリ サーバー内のユーザーの構造型オブジェクト クラス | 構成ウィザードの **[オブジェクトの種類]** ページ | AD LDS の場合は `User`、OpenLDAP の場合は `inetOrgPerson` |
| ディレクトリ サーバー内のユーザーの補助オブジェクト クラス | Azure portal の **[プロビジョニング]** ページの属性マッピング | POSIX スキーマを指定した OpenLDAP の場合は、`posixAccount` および `shadowAccount` |
| 新しいユーザーに設定する属性 | 構成ウィザードの **[属性の選択]** ページと Azure portal の **[プロビジョニング]** ページの属性マッピング | AD LDS の場合は `msDS-UserAccountDisabled`、`userPrincipalName`、`displayName`、OpenLDAP の場合は `cn`、`gidNumber`、`homeDirectory`、`mail`、`objectClass`、`sn`、`uid`、`uidNumber`、`userPassword` |
| ディレクトリ サーバーに必要な名前付け階層 | Azure portal の **[プロビジョニング]** ページの属性マッピング | 新しく作成したユーザーの DN を、AD LDS の場合は `CN=CloudUsers,CN=App,DC=Contoso,DC=lab`、OpenLDAP の場合は `DC=Contoso,DC=lab` の直下に設定します |
| Microsoft Entra ID とディレクトリ サーバー間でユーザーを関連付けするための属性 | Azure portal の **[プロビジョニング]** ページの属性マッピング | AD LDS の場合、この例は最初は空のディレクトリまたは OpenLDAP (`mail`) 用であるため、構成されていません |
| ユーザーが Microsoft Entra ID でスコープから外れる場合のプロビジョニング解除の動作 | 構成ウィザードの **[プロビジョニング解除]** ページ | ディレクトリ サーバーからユーザーを削除します |

ディレクトリ サーバーのネットワーク アドレスは、ホスト名と TCP ポート番号 (通常はポート 389 または 636) です。 ディレクトリ サーバーが同じ Windows サーバー上のコネクタと併置されている場合またはネットワーク レベルのセキュリティを使用している場合を除き、コネクタからディレクトリ サーバーへのネットワーク接続は SSL または TLS を使用して保護する必要があります。 コネクタでは、ポート 389 でのディレクトリ サーバーへの接続と、セッション内での TLS の有効化に Start TLS を使用することがサポートされています。 このコネクタでは、LDAPS - LDAP over TLS でのポート 636 上のディレクトリ サーバーへの接続もサポートされています。

ディレクトリ サーバーに認証を行うためのコネクタの識別済みのアカウントが、ディレクトリ サーバーで既に構成されている必要があります。 このアカウントは通常、識別名で識別され、関連付けられたパスワードまたはクライアント証明書を持ちます。 接続されたディレクトリ内のオブジェクトに対してインポートおよびエクスポート操作を実行するには、そのディレクトリのアクセス制御モデル内で十分なアクセス許可がコネクタのアカウントになければなりません。 コネクタは、エクスポートするためには**書き込み**アクセス許可を、インポートするためには**読み取り**アクセス許可を備えている必要があります。 アクセス許可は、ターゲット ディレクトリ自体の管理エクスペリエンス内で構成されます。

ディレクトリ スキーマでは、ディレクトリ内の実際のエンティティを表すオブジェクト クラスと属性を指定します。 コネクタでは、`inetOrgPerson` などの構造型オブジェクト クラスで表されるユーザーと、省略可能な追加の補助オブジェクト クラスがサポートされます。 コネクタがディレクトリ サーバーにユーザーをプロビジョニングできるようにするには、Azure portal の構成時に、Microsoft Entra スキーマからすべての必須属性へのマッピングを定義します。 これには、構造型オブジェクト クラスの必須属性、その構造型オブジェクト クラスのスーパークラス、補助オブジェクト クラスの必須属性が含まれます。 さらに、これらのクラスの省略可能な属性の一部へのマッピングも構成する場合もあります。 たとえば、OpenLDAP ディレクトリ サーバーでは、新しいユーザーが次の例のような属性を持つオブジェクトが必要になる場合があります。

```
dn: cn=bsimon,dc=Contoso,dc=lab
objectClass: inetOrgPerson
objectClass: posixAccount
objectClass: shadowAccount
cn: bsimon
gidNumber: 10000
homeDirectory: /home/bsimon
sn: simon
uid: bsimon
uidNumber: 10011
mail: bsimon@contoso.com
userPassword: initial-password
```

ディレクトリ サーバーによって実装されるディレクトリ階層ルールでは、各ユーザーのオブジェクトがどのように相互に関連し、ディレクトリ内の既存のオブジェクトと関連するかを記述します。 ほとんどのデプロイでは、組織はディレクトリ サーバーにフラット階層を設定することを選択しました。そこでは、各ユーザーの各オブジェクトが共通のベース オブジェクトのすぐ下に配置されています。 たとえば、ディレクトリ サーバー内の名前付けコンテキストのベース識別名が`dc=contoso,dc=com` である場合、新しいユーザーは `cn=alice,dc=contoso,dc=com` のような識別名を持つことになります。 ただし、一部の組織には、より複雑なディレクトリ階層がある場合があります。その場合は、コネクタの識別名マッピングを指定するときにそのルールを実装する必要があります。 たとえば、ディレクトリ サーバーでは、ユーザーが部門別の組織単位に属することが想定される場合があるため、新しいユーザーには `cn=alice,ou=London,dc=contoso,dc=com` のような識別名が付けられます。 コネクタでは組織単位の中間オブジェクトが作成されないため、ディレクトリ サーバー ルール階層で想定される中間オブジェクトは、ディレクトリ サーバーに既に存在している必要があります。

次に、Microsoft Entra ユーザーに対応するディレクトリ サーバー内のユーザーが既に存在するかどうかをコネクタが判断する方法に関するルールを定義する必要があります。 すべての LDAP ディレクトリには、ディレクトリ サーバー内のオブジェクトごとに一意の識別名がありますが、多くの場合、Microsoft Entra ID のユーザーには識別名が存在しません。 その代わり、組織のディレクトリ サーバー スキーマに、`mail` や `employeeId` などの異なる属性があり、それが Microsoft Entra ID のユーザーにも存在する場合があります。 その場合、コネクタが新しいユーザーをディレクトリ サーバーにプロビジョニングする際に、コネクタで、その属性の特定の値を持つユーザーがそのディレクトリに既に存在するかどうかを検索し、存在しない場合にのみディレクトリ サーバーに新しいユーザーを作成できます。

既存のユーザーを更新または削除するだけでなく、LDAP ディレクトリに新しいユーザーを作成するシナリオの場合は、そのディレクトリ サーバーを使用するアプリケーションが認証を処理する方法も決定する必要があります。 推奨される方法は、アプリケーションが SAML、OAuth、OpenID Connect などのフェデレーションまたは SSO プロトコルを使用して Microsoft Entra ID に対する認証を行い、属性についてはディレクトリ サーバーにのみ依存することです。 従来、LDAP ディレクトリは、パスワードを確認してユーザーを認証するためにアプリケーションで使用されていましたが、このユース ケースは、多要素認証やユーザーが既に認証されている場合には不可能です。 一部のアプリケーションでは、ユーザーの SSH 公開キーや証明書をディレクトリから照会することができますが、これはユーザーが既にそれらの形式の資格情報を持っている場合に適しています。 ただし、ディレクトリ サーバーに依存するアプリケーションが最新の認証プロトコルやより強力な資格情報をサポートしていない場合、Microsoft Entra ID はユーザーの Microsoft Entra パスワードのプロビジョニングをサポートしないため、ディレクトリに新しいユーザーを作成する際にアプリケーション固有のパスワードを設定する必要があります。

最後に、プロビジョニング解除の動作に同意する必要があります。 コネクタが構成されており、Microsoft Entra ID 内のユーザーとディレクトリ内のユーザーの間にリンクが Microsoft Entra ID で確立されている場合は、ディレクトリに既に存在するユーザーであっても新しいユーザーであっても、Microsoft Entra ID で属性の変更を Microsoft Entra ユーザーからディレクトリにプロビジョニングできます。 Microsoft Entra ID でアプリケーションに割り当てられているユーザーが削除された場合、Microsoft Entra ID は削除操作をディレクトリ サーバーに送信します。 また、ユーザーがアプリケーションを使用できるスコープから外れる場合に、Microsoft Entra ID にディレクトリ サーバー内のオブジェクトを更新させることもできます。 この動作は、ディレクトリ サーバーを使用するアプリケーションによって異なります。OpenLDAP などの多くのディレクトリに、ユーザーのアカウントが無効であることを示す既定の方法がない場合があるためです。

### LDAP ディレクトリを準備する

ディレクトリ サーバーがまだなく、この機能を試したい場合は、[Microsoft Entra ID からプロビジョニングするための Active Directory Lightweight Directory Services の準備](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-prepare-directory)に関するページに、テスト AD LDS 環境を作成する方法が示されています。 既に別のディレクトリ サーバーがデプロイされている場合は、その記事をスキップして、ECMA Connector Host のインストールと構成を続行できます。

### Microsoft Entra Connect プロビジョニング エージェントをインストールして構成する

プロビジョニング エージェントを既にダウンロードし、別のオンプレミス アプリケーション用に構成している場合は、次のセクションに進んでください。

1. Azure portal にサインインします。
2. **[エンタープライズ アプリケーション]** に移動し、**[新規アプリケーション]** を選択します。
3. **オンプレミスの ECMA アプリ** アプリケーションを検索し、アプリに名前を付けて、**[作成]** を選択してテナントに追加します。
4. メニューから、アプリケーションの **[プロビジョニング]** ページに移動します。
5. **[Get started](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/作業を開始する)** を選択します。
6. **[プロビジョニング]** ページで、モードを **[自動]** に変更します。

[Image: [自動] を選択しているスクリーンショット。]

1. **[オンプレミス接続]** で、**[ダウンロードしてインストール]** を選択し、**[条項に同意してダウンロード]** を選択します。

[Image: エージェントのダウンロード場所のスクリーンショット。]

1. ポータルをそのままにして、プロビジョニング エージェント インストーラーを開き、サービス使用条件に同意して、**[インストール]** を選択します。
2. Microsoft Entra プロビジョニング エージェント構成ウィザードを待ってから、**[次へ]** を選択します。
3. **[拡張機能を選択]** ステップで、**[オンプレミス アプリケーションのプロビジョニング]** を選択し、**[次へ]** を選択します。
4. プロビジョニング エージェントは、オペレーティング システムの Web ブラウザーを使用して、Microsoft Entra ID (および場合によっては組織の ID プロバイダー) に対する認証を行うためのポップアップ ウィンドウを表示します。 Windows Server 上のブラウザーとして Internet Explorer を使用している場合、JavaScript を正しく実行できるように、ブラウザーの信頼済みサイト リストに Microsoft Web サイトを追加することが必要な場合があります。
5. 承認を求められたら、Microsoft Entra 管理者の資格情報を入力します。 ユーザーは、少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)ロールを持っている必要があります。
6. **[Confirm]** を選択して設定を確認します。 インストールが成功したら、**[終了]** を選択し、プロビジョニング エージェント パッケージ インストーラーも閉じます。

### オンプレミスの ECMA アプリを構成する

1. ポータルに戻り、**[オンプレミス接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択します。

    [Image: エージェントを選択して割り当てる方法を示すスクリーンショット。]
2. このブラウザー ウィンドウを開いたままにして、構成ウィザードを使用して構成の次の手順を完了します。

### Microsoft Entra ECMA コネクタ ホストの証明書を構成する

1. プロビジョニング エージェントがインストールされている Windows Server で、スタート メニューから Microsoft ECMA2Host 構成ウィザードを右クリックし、管理者として実行します。 ウィザードで必要な Windows イベント ログを作成するには、Windows 管理者として実行する必要があります。
2. このウィザードを初めて実行する場合は、ECMA Connector Host 構成の開始後に証明書の作成を求められます。 既定のポート **8585** のままにし、**[証明書の生成]** を選択して証明書を生成します。 自動生成された証明書は、信頼ルートの一部として自己署名されます。 SAN はホスト名と一致します。 [Image: 設定の構成を示すスクリーンショット。]
3. **[保存]** を選択します。

注意

新しい証明書を生成することを選択した場合は、証明書の有効期限を記録した後、構成ウィザードに戻り、有効期限が切れる前に証明書を生成し直すようにしてください。

### 汎用 LDAP コネクタを構成する

選択するオプションによっては、ウィザードの一部の画面を使用できない場合があり、情報も多少異なる可能性があります。 この構成例では、AD LDS の場合は **User** オブジェクト クラスを、OpenLDAP の場合は **inetOrgPerson** オブジェクト クラスを使用してユーザーをプロビジョニングします。 次の情報を使用して構成を進めます。

1. コネクタに対する Microsoft Entra ID の認証のために使用するシークレット トークンを生成します。 これは、アプリケーションごとに最小 12 文字で、一意である必要があります。 シークレット ジェネレーターがまだない場合は、次のような PowerShell コマンドを使用して、ランダムな文字列の例を生成できます。

    ```powershell
    -join (((48..90) + (96..122)) * 16 | Get-Random -Count 16 | % {[char]$_})
    ```
2. まだ実行していない場合は、スタート メニューから Microsoft ECMA2Host 構成ウィザードを起動します。
3. **[新しいコネクタ]** を選択します。 [Image: 新しいコネクタの選択を示すスクリーンショット。]
4. **[プロパティ]** ページでは、画像の下にある表に指定される値をボックスに入力し、 **[次へ]** を選択します。 [Image: プロパティの入力を示すスクリーンショット。]

    | プロパティ | 値 |
    | --- | --- |
    | 名前 | コネクタに対して選択した名前。これは、環境内のすべてのコネクタで一意である必要があります。 たとえば、`LDAP` のようにします。 |
    | AutoSync タイマー (分) | 120 |
    | シークレット トークン | ここにシークレット トークンを入力します。 12 文字以上である必要があります。 |
    | 拡張 DLL | 汎用 LDAP コネクタの場合、**Microsoft.IAM.Connector.GenericLdap.dll** を選択します。 |
5. **[接続]** ページで、ECMA Connector Host がディレクトリ サーバーと通信する方法を構成し、いくつかの構成オプションを設定します。 画像の下にある表に指定される値をボックスに入力し、[**次へ**] を選択します。 **[次へ]** を選択すると、コネクタによって、ディレクトリ サーバーへの構成のクエリが実行されます。 [Image: [接続性] ページを示すスクリーンショット。]

    | プロパティ | 内容 |
    | --- | --- |
    | Host | LDAP サーバーが配置されているホスト名。 このサンプルでは、ホスト名の例として `APP3` を使用します。 |
    | Port | TCP ポート番号。 ディレクトリ サーバーが LDAP over SSL 用に構成されている場合は、ポート 636 を使用します。 `Start TLS` の場合、またはネットワーク レベルのセキュリティを使用している場合は、ポート 389 を使用します。 |
    | [接続タイムアウト] | 180 |
    | バインド | このプロパティでは、コネクタがディレクトリ サーバーに対して認証する方法を指定します。 `Basic` の設定、または `SSL` もしくは `TLS` の設定でクライアント証明書が構成されていない場合、コネクタは LDAP シンプル バインドを送信して、識別名とパスワードで認証します。 `SSL` または `TLS` の設定でクライアント証明書を指定すると、コネクタは LDAP SASL `EXTERNAL` バインドを送信して、クライアント証明書による認証を行います。 |
    | [ユーザー名] | ECMA コネクタがディレクトリ サーバーに対して自身を認証する方法。 この AD LDS のサンプルでは、ユーザー名の例は `CN=svcAccount,CN=ServiceAccounts,CN=App,DC=contoso,DC=lab` で、OpenLDAP の場合は `cn=admin,dc=contoso,dc=lab` です。 |
    | Password | ECMA コネクタがディレクトリ サーバーに対して自身を認証するユーザーのパスワード。 |
    | 領域/ドメイン | この設定は、ユーザーの領域/ドメインを指定するために [バインド] オプションとして `Kerberos` を選択した場合にのみ必要です。 |
    | Certificate | このセクションの設定は、[バインド] オプションとして `SSL` または `TLS` を選択した場合にのみ使用されます。 |
    | 属性の別名 | RFC4522 構文を使用してスキーマに属性を定義する場合は、 [属性の別名] テキスト ボックスを使用します。 スキーマの検出中にこれらの属性を検出することはできないため、コネクタがそれらの属性を識別できるようにサポートが必要です。 たとえば、ディレクトリ サーバーが `userCertificate;binary` を発行せず、その属性をプロビジョニングする場合、userCertificate 属性をバイナリ属性として正しく識別するには、属性エイリアス ボックスに `userCertificate;binary` を入力する必要があります。 スキーマにない特別な属性を必要としない場合は、空白のままにすることができます。 |
    | 操作属性を含める | `Include operational attributes in schema` チェック ボックスを選択して、ディレクトリ サーバーで作成された属性も含めます。 これには、オブジェクトの作成日時および最終更新日時などの属性が含まれます。 |
    | 拡張可能な属性を含める | ディレクトリ サーバーで拡張可能オブジェクト (RFC4512/4.3) が使用されている場合は、`Include extensible attributes in schema` チェック ボックスをオンにします。 このオプションを有効にすると、すべてのオブジェクトですべての属性を使用できます。 このオプションを選択すると、スキーマの規模が非常に大きくなります。接続先のディレクトリがこの機能を使用していない限り、このオプションは非選択のままにしておくことをお勧めします。 |
    | 手動アンカーの選択を許可する | オフのままにします。 |

    Note

    接続しようとして問題が発生し、**[グローバル]** ページに進めない場合は、AD LDS または他のディレクトリ サーバーのサービス アカウントが有効であることを確認します。
6. **[グローバル]** ページで、必要に応じて、差分変更ログの識別名およびその他の LDAP 機能を構成します。 このページには、LDAP サーバーから提供された情報があらかじめ設定されています。 表示されている値を確認し、**[次へ]** を選択します。

    | プロパティ | 説明 |
    | --- | --- |
    | サポートされている SASL 機構 | 上部のセクションには、SASL メカニズムの一覧など、サーバー自体によって提供される情報が表示されます。 |
    | サーバー証明書の詳細 | `SSL` または `TLS` が指定されている場合は、ディレクトリ サーバーから返された証明書がウィザードに表示されます。 発行者、件名、拇印が正しいディレクトリ サーバーのものであることを確認します。 |
    | 見つかった必須機能 | コネクタでは、必須のコントロールがルート DSE に存在していることも確認されます。 該当するコントロールが一覧表示されていない場合は、警告が表示されます。 LDAP ディレクトリの中には、一部の機能しかルート DSE に一覧表示しないものがあります。このため、警告が存在する場合でも、コネクタは問題なく動作する場合があります。 |
    | サポートされるコントロール | **[Supported Controls (サポートされるコントロール)]** チェック ボックスでは、特定の操作の動作を制御します。 |
    | 差分インポート | 変更ログ DN は差分変更ログで使用される名前付けコンテキストです (たとえば、 **cn=changelog**)。 差分インポートを実行するには、この値を指定する必要があります。 |
    | パスワード属性 | ディレクトリ サーバーが異なるパスワード属性やパスワード ハッシュをサポートしている場合は、パスワードの変更先を指定することができます。 |
    | パーティション名 | 追加のパーティションの一覧に加えて、自動的に検出されない名前空間を追加することもできます。 たとえばこの設定は、複数のサーバーが 1 つの論理クラスターを構成していて、すべて同時にインポートする必要がある場合などに使用することができます。 Active Directory では 1 つのフォレスト内に複数のドメインを保持することができますが、ドメインはすべて 1 つのスキーマを共有します。それと同じことを、このボックスに追加の名前空間を入力することでシミュレートできます。 それぞれの名前空間は、さまざまなサーバーからインポートすることができ、**[Configure Partitions and Hierarchies (パーティションと階層の構成)]** ページで追加の構成を行うことができます。 |
7. [パーティション] **ページで** 、既定値のままにして [次へ] を **選択します**。
8. **[実行プロファイル]** ページで、**[エクスポート]** チェック ボックスと **[フル インポート]** チェック ボックスの両方がオンになっていることを確認します。 **[次へ]** を選択します。 [Image: [実行プロファイル] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | エクスポート | LDAP ディレクトリ サーバーにデータをエクスポートする実行プロファイル。 この実行プロファイルは必須です。 |
    | フル インポート | 前に指定した LDAP ソースからすべてのデータをインポートする実行プロファイル。 この実行プロファイルは必須です。 |
    | 差分インポート | 最後のフルまたは差分のインポート以降の LDAP からの変更のみをインポートする実行プロファイル。 ディレクトリ サーバーが必要な要件を満たしていることを確認した場合にのみ、この実行プロファイルを有効にします。 詳細については、「[汎用 LDAP コネクタ リファレンス](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/reference/microsoft-identity-manager-2016-connector-genericldap)」を参照してください。 |
9. **[エクスポート]** ページで、既定値を変更せずに **[次へ]** をクリックします。
10. **[フル インポート]** ページで、既定値を変更せずに **[次へ]** をクリックします。
11. **[差分インポート]** ページが表示されている場合は、既定値を変更せずに **[次へ]** をクリックします。
12. **[オブジェクトの種類]** ページで、ボックスに入力し、 **[次へ]** を選択します。

    | プロパティ | 説明 |
    | --- | --- |
    | ターゲット オブジェクト | この値は、LDAP ディレクトリ サーバー内のユーザーの構造型オブジェクト クラスです。 たとえば、OpenLDAP の場合は `inetOrgPerson`、AD LDS の場合は `User` です。 このフィールドには補助オブジェクト クラスを指定しないでください。 ディレクトリ サーバーに補助オブジェクト クラスが必要な場合は、Azure portal の属性マッピングを使用して構成されます。 |
    | アンカー | この属性の値は、ターゲット ディレクトリ内のオブジェクトごとに一意である必要があります。 Microsoft Entra プロビジョニング サービスでは、初期サイクル後、この属性を使用して ECMA コネクタ ホストに対してクエリを実行します。 AD LDS の場合は `ObjectGUID` を使用します。他のディレクトリ サーバーの場合は、次の表を参照してください。 識別名は `-dn-` として選択される場合があることに注意してください。 OpenLDAP スキーマの `uid` 属性など、複数値の属性をアンカーとして使用することはできません。 |
    | クエリ属性 | この属性は、AD LDS がディレクトリ サーバーの場合は `objectGUID`、OpenLDAP の場合は `_distinguishedName` など、Anchor と同じである必要があります。 |
    | DN | ターゲット オブジェクトの distinguishedName。 `-dn-` を保持します。 |
    | 自動生成 | unchecked |

    使用する LDAP サーバーとアンカーの一覧を次の表に示します。

    | ディレクトリ | アンカー |
    | --- | --- |
    | Microsoft AD LDS および AD GC | objectGUID。 `ObjectGUID` をアンカーとして使用するには、エージェント バージョン 1.1.846.0 またはそれ以降を使用している必要があります。 |
    | 389 Directory Server | dn |
    | Apache Directory | dn |
    | IBM Tivoli DS | dn |
    | Isode Directory | dn |
    | Novell/NetIQ eDirectory | GUID |
    | Open DJ/DS | dn |
    | Open LDAP | dn |
    | Oracle ODSEE | dn |
    | RadiantOne VDS | dn |
    | Sun One Directory Server | dn |
13. ECMA ホストでは、ターゲット ディレクトリでサポートされる属性を検出します。 Microsoft Entra ID に公開する属性を選択できます。 プロビジョニングのために、これらの属性を Azure portal で構成できます。 **[属性の選択]** ページで、必須属性として必要な属性、または Microsoft Entra ID からプロビジョニングする属性をすべてドロップダウン リストに 1 つずつ追加します。 [Image: [属性の選択] ページを示すスクリーンショット。]**[属性]** ドロップダウン リストには、ターゲット ディレクトリで検出され、構成ウィザードの以前の **[属性の選択]** ページでは選択 "*されなかった*" 属性が示されます。

    `Treat as single value` チェック ボックスが `objectClass` 属性でオフになっていること、`userPassword` が設定されている場合は、`userPassword` の属性で選択不可かチェックされていることを確認します。

    inetOrgPerson スキーマで OpenLDAP を使用している場合は、次の属性の可視性を構成してください。

    | 属性 | 1 つの値として扱う |
    | --- | --- |
    | cn | Y |
    | mail | Y |
    | objectClass |  |
    | sn | Y |
    | userPassword | Y |

    POSIX スキーマで OpenLDAP を使用している場合は、次の属性の可視性を構成してください。

    | 属性 | 1 つの値として扱う |
    | --- | --- |
    | \_distinguishedName |  |
    | -dn- |  |
    | export\_password |  |
    | cn | Y |
    | gidNumber |  |
    | homeDirectory |  |
    | mail | Y |
    | objectClass |  |
    | sn | Y |
    | uid | Y |
    | uidNumber |  |
    | userPassword | Y |

    関連するすべての属性が追加されたら、**[次へ]** を選択します。
14. **[プロビジョニング解除]** ページでは、ユーザーがアプリケーションの範囲外になったときに Microsoft Entra ID にディレクトリからユーザーを削除させるかどうかを指定することができます。 その場合は、**[フローの無効化]** で **[削除]** を選択し、**[フローの削除]** で **[削除]** を選択します。 `Set attribute value` が選択されている場合は、前のページで選択した属性を [プロビジョニング解除] ページで選択することはできません。

注意

**[Set attribute value](Set 属性値)**を使用すると、ブール値のみが許可されることに注意してください。

1. **[完了]** を選択します。

### ECMA2Host サービスが実行されていて、ディレクトリ サーバーから読み込めることを確認する

次の手順に従って、コネクタ ホストが起動し、既存のユーザーがディレクトリ サーバーからコネクタ ホストに読み込まれたことを確認します。

1. Microsoft Entra ECMA コネクタ ホストを実行しているサーバーで、**[開始]** を選択します。
2. **[実行]** を必要に応じて選択し、ボックスに「**services.msc**」と入力します。
3. **サービス** リストで、**Microsoft ECMA2Host** が確実に存在し、実行中であるようにします。 実行されていない場合は、**[開始]** を選択します。 [Image: サービスが稼働中であることを示すスクリーンショット。]
4. 最近サービスを開始し、ディレクトリ サーバーに多数のユーザー オブジェクトがある場合は、コネクタがディレクトリ サーバーとの接続を確立するまで数分待ってください。
5. Microsoft Entra ECMA コネクタ ホストを実行しているサーバーで、PowerShell を起動します。
6. ECMA ホストがインストールされたフォルダー (`C:\Program Files\Microsoft ECMA2Host` など) に移動します。
7. サブディレクトリ `Troubleshooting` に変更します。
8. 次の例に示すように、そのディレクトリでスクリプト `TestECMA2HostConnection.ps1` を実行し、引数としてコネクタ名と `ObjectTypePath` 値 `cache` を指定します。 コネクタ ホストが TCP ポート 8585 でリッスンしていない場合は、`-Port` 引数の指定も必要になる場合があります。 メッセージが表示されたら、そのコネクタ用に構成されたシークレット トークンを入力します。

    ```
    PS C:\Program Files\Microsoft ECMA2Host\Troubleshooting> $cout = .\TestECMA2HostConnection.ps1 -ConnectorName LDAP -ObjectTypePath cache; $cout.length -gt 9
    Supply values for the following parameters:
    SecretToken: ************
    ```
9. スクリプトにエラーまたは警告メッセージが表示される場合は、サービスが実行されていることを確認し、コネクタ名とシークレット トークンが構成ウィザードで構成した値と一致していることを確認します。
10. スクリプトに出力 `False` が表示される場合、コネクタは既存のユーザーのソース ディレクトリ サーバー内のエントリを認識していません。 これが新しいディレクトリ サーバーのインストールである場合、この動作は予期されたものであり、次のセクションに進むことができます。
11. ただし、ディレクトリ サーバーに既に 1 人以上のユーザーが含まれているにもかかわらず、スクリプトは `False` を表示している場合、この状態はコネクタがディレクトリ サーバーから読み取れなかったことを示します。 プロビジョニングを試みた場合、Microsoft Entra ID でそのソース ディレクトリ内のユーザーと Microsoft Entra ID のユーザーが正しくマッチングされない可能性があります。 コネクタ ホストが既存のディレクトリ サーバーからのオブジェクトの読み取りを完了するまで数分待ってから、スクリプトを再実行します。 出力が引き続き `False` である場合は、コネクタの構成とディレクトリ サーバーのアクセス許可によってコネクタが既存のユーザーを読み取れるようにしていることを確認します。

### Microsoft Entra ID からコネクタ ホストへの接続をテストする

1. ポータルでアプリケーションのプロビジョニングを構成していた Web ブラウザー ウィンドウに戻ります。

    Note

    ウィンドウがタイムアウトした場合は、エージェントを再選択する必要があります。

    1. Azure portal にサインインします。
    2. **[エンタープライズ アプリケーション]** の **[On-premises ECMA app](オンプレミス ECMA アプリ)** アプリケーションに移動します。
    3. **[プロビジョニング]** をクリックします。
    4. **[概要]** が表示された場合は、モードを **[自動]** に変更し、**[オンプレミス接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択して 10 分間待ちます。 それ以外の場合は、**[プロビジョニングの編集]** に移動します。
2. **[管理者資格情報]** セクションで、次の URL を入力します。 `connectorName` の部分を ECMA ホスト上のコネクタの名前 (`LDAP` など) に置き換えます。 ECMA ホストの証明機関の証明書を提供した場合は、`localhost` を ECMA ホストがインストールされているサーバーのホスト名に置き換えます。

    | プロパティ | 値 |
    | --- | --- |
    | テナントの URL | https://localhost:8585/ecma2host\_connectorName/scim |
3. コネクタの作成時に定義した**シークレット トークン**の値を入力します。

    Note

    アプリケーションにエージェントを割り当てたばかりの場合は、登録が完了するまで 10 分間お待ちください。 登録が完了するまで、接続テストは機能しません。 サーバーでプロビジョニング エージェントを再起動してエージェントの登録を強制的に完了すると、登録プロセスを高速化することができます。 サーバーに移動して、Windows 検索バーで**サービス**を検索し、**Microsoft Entra Connect プロビジョニング エージェント** サービスを見つけたら、サービスを右クリックして再起動します。
4. **[接続のテスト]** をクリックし、1 分待ちます。
5. 接続テストが成功し、指定された資格情報が認可されてプロビジョニングが有効になったことが示されたら、**[保存]** を選択します[Image: エージェントのテストを示すスクリーンショット。]。

### Microsoft Entra スキーマを拡張する (省略可能)

ディレクトリ サーバーで、ユーザーの既定の Microsoft Entra スキーマに含まれていない追加の属性が必要な場合は、プロビジョニング時に、定数から、他の Microsoft Entra 属性から変換された式から、または Microsoft Entra スキーマを拡張することで、これらの属性の値を指定するように構成できます。

ユーザーに OpenLDAP POSIX スキーマの場合の `uidNumber` のような属性があることがディレクトリ サーバーによって要求され、その属性がユーザーの Microsoft Entra スキーマにまだ含まれておらず、ユーザーごとに一意である必要がある場合は、[式](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data)を介してユーザーの他の属性からその属性を生成するか、[ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping)を使用してその属性を拡張機能として追加する必要があります。

ユーザーが Active Directory Domain Services で生成され、そのディレクトリに属性がある場合は、Microsoft Entra Connect または Microsoft Entra Connect クラウド同期を使用して、その属性を Active Directory Domain Services から Microsoft Entra ID に同期して、他のシステムへのプロビジョニングに使用できるように構成できます。

ユーザーが Microsoft Entra ID で生成された場合、ユーザーに格納する必要がある新しい属性ごとに、[ディレクトリ拡張機能を定義する](https://learn.microsoft.com/ja-jp/graph/extensibility-overview?tabs=http#define-the-directory-extension)必要があります。 次に、プロビジョニングする予定の [Microsoft Entra ユーザーを更新して](https://learn.microsoft.com/ja-jp/graph/extensibility-overview?tabs=http#update-or-delete-directory-extensions)、各ユーザーにこれらの属性の値を付与します。

### 属性マッピングを構成する

このセクションでは、Microsoft Entra ユーザーの属性と、ECMA ホスト構成ウィザードで以前に選択した属性との間のマッピングを構成します。 後でコネクタがディレクトリ サーバーにオブジェクトを作成すると、Microsoft Entra ユーザーの属性がコネクタを介してディレクトリ サーバーに送信され、その新しいオブジェクトの一部になります。

1. Microsoft Entra 管理センターの **[エンタープライズ アプリケーション]** で、**[オンプレミス ECMA アプリ]** アプリケーションを選んでから、**[プロビジョニング]** ページを選びます。
2. **[プロビジョニングの編集]** を選択します。
3. **[マッピング]** を展開し、**[Microsoft Entra ユーザーのプロビジョニング]** を選びます。 このアプリケーションの属性マッピングを初めて構成した場合、プレースホルダーのマッピングは 1 つだけ存在します。
4. ディレクトリ サーバーのスキーマが Microsoft Entra ID で使用可能であることを確認するには、**[詳細オプションの表示]** チェック ボックスをオンにして、**[ScimOnPremises の属性リストの編集]** を選択します。 構成ウィザードで選択したすべての属性が一覧表示されていることを確認します。 そうでない場合は、スキーマが更新されるまで数分待ってから、ナビゲーション行で **[属性マッピング]** を選択し、**[ScimOnPremises の属性リストの編集]** をもう一度選択してページを再読み込みします。 属性が一覧表示されたら、このページをキャンセルしてマッピングの一覧に戻ります。
5. ディレクトリ内のすべてのユーザーが一意の識別名を持っている必要があります。 属性マッピングを使用して、コネクタで識別名を構築する方法を指定できます。 **[新しいマッピングの追加]** を選択します。 次の例にある値を使用してマッピングを作成し、式内の識別名を、組織単位またはターゲット ディレクトリ内の他のコンテナーの識別名と一致するように変更します。

    - マッピングの種類: 式
    - 式 (AD LDS へのプロビジョニングの場合): `Join("", "CN=", Word([userPrincipalName], 1, "@"), ",CN=CloudUsers,CN=App,DC=Contoso,DC=lab")`
    - 式 (OpenLDAP へのプロビジョニングの場合): `Join("", "CN=", Word([userPrincipalName], 1, "@"), ",DC=Contoso,DC=lab")`
    - ターゲット属性: `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:-dn-`
    - このマッピングを適用する: オブジェクトの作成時のみ
6. ディレクトリ サーバーで `objectClass` 属性に複数の構造型オブジェクト クラス値または補助オブジェクト クラス値を指定する必要がある場合は、その属性にマッピングを追加します。 AD LDS へのプロビジョニングのこの例では `objectClass` のマッピングは必要ありませんが、他のディレクトリ サーバーや他のスキーマでは必要な場合があります。 `objectClass` のマッピングを追加するには、**[新しいマッピングの追加]** を選択します。 次の例にある値を使用してマッピングを作成し、式のオブジェクト クラス名をターゲット ディレクトリ スキーマの名前と一致するように変更します。

    - マッピングの種類: 式
    - 式 (inetOrgPerson スキーマをプロビジョニングする場合): `Split("inetOrgPerson",",")`
    - 式 (POSIX スキーマをプロビジョニングする場合): `Split("inetOrgPerson,posixAccount,shadowAccount",",")`
    - ターゲット属性: `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:objectClass`
    - このマッピングを適用する: オブジェクトの作成時のみ
7. AD LDS にプロビジョニングしていて、**userPrincipalName** から **PLACEHOLDER** へのマッピングがある場合は、そのマッピングをクリックして編集します。 次の値を使用してマッピングを更新します。

    - マッピングの種類: 直接
    - 基になる属性: `userPrincipalName`
    - ターゲット属性: `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:userPrincipalName`
    - 照合の優先順位: 1
    - このマッピングを適用する: オブジェクトの作成時のみ
8. AD LDS にプロビジョニングする場合は、**isSoftDeleted** のマッピングを追加します。 **[新しいマッピングの追加]** を選択します。 次の値を使用してマッピングを作成します。

    - マッピングの種類: 直接
    - 基になる属性: `isSoftDeleted`
    - ターゲット属性: `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:msDS-UserAccountDisabled`
9. 次の表のディレクトリ サーバーの各マッピングについて、**[新しいマッピングの追加]** を選択し、基になる属性とターゲット属性を指定します。 既存のユーザーを含む既存のディレクトリにプロビジョニングしている場合は、共通する属性のマッピングを編集して、**[この属性を使用してオブジェクトを照合する]** をその属性に設定する必要があります。 属性マッピングの詳細については、[こちら](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/customize-application-attributes#understanding-attribute-mapping-properties)を参照してください。

    AD LDS の場合:

    | マッピングの種類 | ソース属性 | ターゲット属性 |
    | --- | --- | --- |
    | 直接 | `displayName` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:displayName` |

    OpenLDAP の場合:

    | マッピングの種類 | ソース属性 | ターゲット属性 |
    | --- | --- | --- |
    | 直接 | `displayName` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:cn` |
    | 直接 | `surname` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:sn` |
    | 直接 | `userPrincipalName` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:mail` |

    POSIX スキーマを使用する OpenLDAP の場合は、`gidNumber`、`homeDirectory`、`uid` および `uidNumber` の属性も指定する必要があります。 各ユーザーには、一意の `uid` と一意の `uidNumber` が必要です。 通常、`homeDirectory` はユーザーの userID から派生した式で設定されます。 たとえば、ユーザーの `uid` がユーザー プリンシパル名から派生した式で生成される場合、そのユーザーのホーム ディレクトリの値は、ユーザー プリンシパル名から派生した同様の式で生成される可能性があります。 また、ユース ケースによっては、すべてのユーザーを同じグループに含める場合があるため、定数から `gidNumber` を割り当てます。

    | マッピングの種類 | ソース属性 | ターゲット属性 |
    | --- | --- | --- |
    | Expression | `ToLower(Word([userPrincipalName], 1, "@"), )` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:uid` |
    | 直接 | (ディレクトリに固有の属性) | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:uidNumber` |
    | Expression | `Join("/", "/home", ToLower(Word([userPrincipalName], 1, "@"), ))` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:homeDirectory` |
    | 定数 | `10000` | `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:gidNumber` |
10. AD LDS 以外のディレクトリにプロビジョニングする場合は、ユーザーの初期ランダム パスワードを設定する `urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:userPassword` にマッピングを追加します。 AD LDS の場合、**userPassword** 向けのマッピングはありません。
11. **[保存]** を選択します。

### アプリケーションにプロビジョニングされたユーザーが Microsoft Entra ID に必須の属性を持っていることを確認する

LDAP ディレクトリに既存のユーザー アカウントを持つユーザーがいる場合は、Microsoft Entra ユーザー表現に照合に必要な属性があることを確認する必要があります。

LDAP ディレクトリに新しいユーザーを作成する予定がある場合は、それらのユーザーの Microsoft Entra 表現に、ターゲット ディレクトリのユーザー スキーマに必要なソース属性があることを確認する必要があります。

[Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)を使用して、必要な属性のユーザー チェックを自動化できます。

たとえば、プロビジョニングでユーザーに `DisplayName`、`surname`、`extension_656b1c479a814b1789844e76b2f459c3_MyNewProperty` の 3 つの属性が必要だとします。 `Get-MgUser` コマンドレットを使用して各ユーザーを取得し、必要な属性が存在するかどうかは確認できます。 Graph v1.0 `Get-MgUser` コマンドレットでは、返すプロパティの 1 つとして要求で属性が指定されていない限り、既定ではユーザーのディレクトリ拡張属性は返されません。

```powershell
$userPrincipalNames = (
 "alice@contoso.com",
 "bob@contoso.com",
 "carol@contoso.com" )

$requiredBaseAttributes = ("DisplayName","surname")
$requiredExtensionAttributes = ("extension_656b1c479a814b1789844e76b2f459c3_MyNewProperty")

$select = "id"
foreach ($a in $requiredExtensionAttributes) { $select += ","; $select += $a;}
foreach ($a in $requiredBaseAttributes) { $select += ","; $select += $a;}

foreach ($un in $userPrincipalNames) {
   $nu = Get-MgUser -UserId $un -Property $select -ErrorAction Stop
   foreach ($a in $requiredBaseAttributes) { if ($nu.$a -eq $null) { write-output "$un missing $a"} }
   foreach ($a in $requiredExtensionAttributes) { if ($nu.AdditionalProperties.ContainsKey($a) -eq $false) { write-output "$un missing $a" } }
}
```

### LDAP ディレクトリから既存のユーザーを収集する

Active Directory などの多くの LDAP ディレクトリには、ユーザーの一覧を出力するコマンドが含まれています。

1. そのディレクトリ内のユーザーのうちのどれだけが、アプリケーションのユーザーとしてのスコープ内に存在するかを識別します。 この選択は、アプリケーションの構成によって異なります。 一部のアプリケーションでは、LDAP ディレクトリに存在するすべてのユーザーが有効なユーザーとなります。 他のアプリケーションでは、ユーザーが特定の属性を持っているか、またはそのディレクトリ内のグループのメンバーであることが必要な場合もあります。
2. LDAP ディレクトリからそのユーザーのサブセットを取得するコマンドを実行します。 その出力には、Microsoft Entra ID との照合に使用されるユーザーの属性が必ず含まれるようにしてください。 これらの属性の例には、従業員 ID、アカウント名、電子メール アドレスなどがあります。

    たとえば、Windows で AD LDS `csvde` プログラムを使用して次のコマンドを実行すると、ディレクトリ内のすべてのユーザーの `userPrincipalName` 属性を含む CSV ファイルが現在のディレクトリ内に生成されます。

    ```powershell
    $out_filename = ".\users.csv"
    csvde -f $out_filename -l userPrincipalName,cn -r "(objectclass=person)"
    ```
3. 必要に応じて、ユーザーの一覧を含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。
4. これで、アプリケーションから取得されたすべてのユーザーのリストが用意できたので、アプリケーションのデータ ストアのユーザーを Microsoft Entra ID 内のユーザーと照合します。 先に進む前に、[ソース システムとターゲット システム内のユーザーの照合](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/customize-application-attributes#matching-users-in-the-source-and-target--systems)に関する情報を確認します。

#### Microsoft Entra ID でユーザーの ID を取得する

このセクションでは、[Microsoft Graph PowerShell](https://www.powershellgallery.com/packages/Microsoft.Graph) コマンドレットを使用して Microsoft Entra ID を操作する方法を示します。

このシナリオのために組織でこれらのコマンドレットを初めて使用する場合は、テナントで Microsoft Graph PowerShell を使用できるように、グローバル管理者ロールである必要があります。 以降の操作では、次のような低い特権のロールを使用できます。

- ユーザー管理者、新しいユーザーの作成が予測される場合。
- アプリケーション管理者または [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)、アプリケーション ロールの割り当ての管理だけを行う場合。

1. PowerShell を開きます。
2. [Microsoft Graph PowerShell モジュール](https://www.powershellgallery.com/packages/Microsoft.Graph)がまだインストールされていない場合は、次のコマンドを使用して `Microsoft.Graph.Users` モジュールなどをインストールします。

    ```powershell
    Install-Module Microsoft.Graph
    ```

    これらのモジュールが既にインストールされている場合は、最新バージョンを使用していることを確認します。

    ```powershell
    Update-Module microsoft.graph.users,microsoft.graph.identity.governance,microsoft.graph.applications
    ```
3. Microsoft Entra ID に接続します。

    ```powershell
    $msg = Connect-MgGraph -ContextScope Process -Scopes "User.ReadWrite.All,Application.ReadWrite.All,AppRoleAssignment.ReadWrite.All,EntitlementManagement.ReadWrite.All"
    ```
4. このコマンドを初めて使用する場合は、Microsoft Graph コマンド ライン ツールにこれらのアクセス許可を付与することを許可する必要があります。
5. アプリケーションのデータ ストアから取得したユーザーの一覧を、PowerShell セッションに読み込みます。 ユーザーの一覧の形式が CSV ファイルであった場合は、PowerShell コマンドレット `Import-Csv` を使用し、引数として前のセクションのファイルの名前を指定できます。

    たとえば、SAP Cloud Identity Services から取得したファイル名が *Users-exported-from-sap.csv* で、現在のディレクトリにある場合は、次のコマンドを入力します。

    ```powershell
    $filename = ".\Users-exported-from-sap.csv"
    $dbusers = Import-Csv -Path $filename -Encoding UTF8
    ```

    別の例として、データベースまたはディレクトリを使用している場合、ファイル名が *users.csv* で、現在のディレクトリにある場合は、次のコマンドを入力します:

    ```powershell
    $filename = ".\users.csv"
    $dbusers = Import-Csv -Path $filename -Encoding UTF8
    ```
6. Microsoft Entra ID 内のユーザーの属性に一致する *users.csv* ファイルの列を選択します。

    SAP Cloud Identity Services を使用している場合、既定のマッピングは、Microsoft Entra ID 属性が `userPrincipalName` の SAP SCIM 属性 `userName` です:

    ```powershell
    $db_match_column_name = "userName"
    $azuread_match_attr_name = "userPrincipalName"
    ```

    別の例として、データベースやディレクトリを使用している場合、`EMail` という列の値が Microsoft Entra の属性 `userPrincipalName` と同じ値であるデータベース内のユーザーがいる場合があります:

    ```powershell
    $db_match_column_name = "EMail"
    $azuread_match_attr_name = "userPrincipalName"
    ```
7. Microsoft Entra ID でこれらのユーザーの ID を取得します。

    次の PowerShell スクリプトでは、前に指定された `$dbusers`、`$db_match_column_name`、`$azuread_match_attr_name` の各値を使用します。 これは、Microsoft Entra ID にクエリを実行して、ソース ファイル内の各レコードに一致する値の属性を持つユーザーを見つけます。 ソース SAP Cloud Identity Services、データベース、またはディレクトリから取得したファイルに多数のユーザーが存在する場合、このスクリプトが完了するまでに数分かかる場合があります。 この値を持つ属性が Microsoft Entra ID に存在せず、`contains` などのフィルター式を使用する必要がある場合は、このスクリプトと後の手順 11 のスクリプトを、別のフィルター式を使用するようにカスタマイズする必要があります。

    ```powershell
    $dbu_not_queried_list = @()
    $dbu_not_matched_list = @()
    $dbu_match_ambiguous_list = @()
    $dbu_query_failed_list = @()
    $azuread_match_id_list = @()
    $azuread_not_enabled_list = @()
    $dbu_values = @()
    $dbu_duplicate_list = @()
    
    foreach ($dbu in $dbusers) { 
       if ($null -ne $dbu.$db_match_column_name -and $dbu.$db_match_column_name.Length -gt 0) { 
          $val = $dbu.$db_match_column_name
          $escval = $val -replace "'","''"
          if ($dbu_values -contains $escval) { $dbu_duplicate_list += $dbu; continue } else { $dbu_values += $escval }
          $filter = $azuread_match_attr_name + " eq '" + $escval + "'"
          try {
             $ul = @(Get-MgUser -Filter $filter -All -Property Id,accountEnabled -ErrorAction Stop)
             if ($ul.length -eq 0) { $dbu_not_matched_list += $dbu; } elseif ($ul.length -gt 1) {$dbu_match_ambiguous_list += $dbu } else {
                $id = $ul[0].id; 
                $azuread_match_id_list += $id;
                if ($ul[0].accountEnabled -eq $false) {$azuread_not_enabled_list += $id }
             } 
          } catch { $dbu_query_failed_list += $dbu } 
        } else { $dbu_not_queried_list += $dbu }
    }
    
    ```
8. 前のクエリの結果を表示します。 エラーまたは一致が見つからないために、SAP Cloud Identity Services、データベース、またはディレクトリのいずれかのユーザーが Microsoft Entra ID に配置できなかったかどうかを確認します。

    次の PowerShell スクリプトでは、見つからなかったレコードの数を表示します。

    ```powershell
    $dbu_not_queried_count = $dbu_not_queried_list.Count
    if ($dbu_not_queried_count -ne 0) {
      Write-Error "Unable to query for $dbu_not_queried_count records as rows lacked values for $db_match_column_name."
    }
    $dbu_duplicate_count = $dbu_duplicate_list.Count
    if ($dbu_duplicate_count -ne 0) {
      Write-Error "Unable to locate Microsoft Entra ID users for $dbu_duplicate_count rows as multiple rows have the same value"
    }
    $dbu_not_matched_count = $dbu_not_matched_list.Count
    if ($dbu_not_matched_count -ne 0) {
      Write-Error "Unable to locate $dbu_not_matched_count records in Microsoft Entra ID by querying for $db_match_column_name values in $azuread_match_attr_name."
    }
    $dbu_match_ambiguous_count = $dbu_match_ambiguous_list.Count
    if ($dbu_match_ambiguous_count -ne 0) {
      Write-Error "Unable to locate $dbu_match_ambiguous_count records in Microsoft Entra ID as attribute match ambiguous."
    }
    $dbu_query_failed_count = $dbu_query_failed_list.Count
    if ($dbu_query_failed_count -ne 0) {
      Write-Error "Unable to locate $dbu_query_failed_count records in Microsoft Entra ID as queries returned errors."
    }
    $azuread_not_enabled_count = $azuread_not_enabled_list.Count
    if ($azuread_not_enabled_count -ne 0) {
     Write-Error "$azuread_not_enabled_count users in Microsoft Entra ID are blocked from sign-in."
    }
    if ($dbu_not_queried_count -ne 0 -or $dbu_duplicate_count -ne 0 -or $dbu_not_matched_count -ne 0 -or $dbu_match_ambiguous_count -ne 0 -or $dbu_query_failed_count -ne 0 -or $azuread_not_enabled_count) {
     Write-Output "You will need to resolve those issues before access of all existing users can be reviewed."
    }
    $azuread_match_count = $azuread_match_id_list.Count
    Write-Output "Users corresponding to $azuread_match_count records were located in Microsoft Entra ID." 
    ```
9. このスクリプトは、完了時に、データ ソースのいずれかのレコードが Microsoft Entra ID に見つからなかった場合はエラーを示します。 アプリケーションのデータ ストアのユーザーのレコードのうち Microsoft Entra ID 内のユーザーとして見つからなかったものがある場合は、どのレコードが一致しなかったのかとその理由を調査する必要があります。

    たとえば、ユーザーのメールアドレスと userPrincipalName が Microsoft Entra ID で変更されたのに、アプリケーションのデータ ソースでそれに対応する `mail` プロパティが更新されていない可能性があります。 または、ユーザーは既に組織を離れているが、まだアプリケーションのデータ ソースに存在する可能性があります。 あるいは、アプリケーションのデータ ソースに、Microsoft Entra ID 内のどの特定のユーザーにも対応していないベンダーまたはスーパー管理者アカウントが存在する可能性もあります。
10. Microsoft Entra ID で見つけられなかったか、またはアクティブかつサインインできる状態でなかったユーザーが存在したが、そのアクセスをレビューしたり、その属性を SAP Cloud Identity Services、データベース、またはディレクトリで更新したい場合は、アプリケーションまたは照合ルールを更新するか、そのユーザー用の Microsoft Entra ユーザーを更新する必要があります。 どの変更を行うかの詳細については、「[Microsoft Entra ID のユーザーと一致しなかったアプリケーションのマッピングとユーザー アカウントを管理する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-application-unmatched-users)」を参照してください。

    Microsoft Entra ID でユーザーを作成するオプションを選択した場合、次のいずれかを使用してユーザーを一括で作成できます。

    - CSV ファイル (「[Microsoft Entra 管理センターでのユーザーの一括作成](https://learn.microsoft.com/ja-jp/entra/identity/users/users-bulk-add)」で説明されています)
    - [New-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/new-mguser?view=graph-powershell-1.0#examples&preserve-view=true) コマンドレット

    これらの新しいユーザーに、Microsoft Entra ID が後でアプリケーション内の既存のユーザーと一致するために必要な属性と、Microsoft Entra ID で必要な属性 (`userPrincipalName`、`mailNickname`、`displayName` を含む) が設定されていることを確認します。 `userPrincipalName` は、ディレクトリ内のすべてのユーザー間で一意である必要があります。

    たとえば、`EMail` という名前の列の値が Microsoft Entra のユーザー プリンシパル名として使用したい値であり、列 `Alias` の値に Microsoft Entra ID のメール ニックネームが含まれ、列 `Full name` の値にユーザーの表示名が含まれているようなユーザーが、データベースに存在する場合があります。

    ```powershell
    $db_display_name_column_name = "Full name"
    $db_user_principal_name_column_name = "Email"
    $db_mail_nickname_column_name = "Alias"
    ```

    そのような場合、このスクリプトを使用して、SAP Cloud Identity Services、データベース、またはディレクトリにある Microsoft Entra ID のユーザと一致しなかったユーザに対して Microsoft Entra ユーザを作成できます。 組織で必要な Microsoft Entra 属性をさらに追加するため、または `$azuread_match_attr_name` が `mailNickname` でも `userPrincipalName` でもない場合にその Microsoft Entra 属性を指定するために、このスクリプトの変更が必要になる場合があることに注意してください。

    ```powershell
    $dbu_missing_columns_list = @()
    $dbu_creation_failed_list = @()
    foreach ($dbu in $dbu_not_matched_list) {
       if (($null -ne $dbu.$db_display_name_column_name -and $dbu.$db_display_name_column_name.Length -gt 0) -and
           ($null -ne $dbu.$db_user_principal_name_column_name -and $dbu.$db_user_principal_name_column_name.Length -gt 0) -and
           ($null -ne $dbu.$db_mail_nickname_column_name -and $dbu.$db_mail_nickname_column_name.Length -gt 0)) {
          $params = @{
             accountEnabled = $false
             displayName = $dbu.$db_display_name_column_name
             mailNickname = $dbu.$db_mail_nickname_column_name
             userPrincipalName = $dbu.$db_user_principal_name_column_name
             passwordProfile = @{
               Password = -join (((48..90) + (96..122)) * 16 | Get-Random -Count 16 | % {[char]$_})
             }
          }
          try {
            New-MgUser -BodyParameter $params
          } catch { $dbu_creation_failed_list += $dbu; throw }
       } else {
          $dbu_missing_columns_list += $dbu
       }
    }
    ```
11. 不足しているすべてのユーザーを Microsoft Entra ID に追加したら、手順 7 のスクリプトをもう一度実行します。 次に、手順 8 のスクリプトを実行します。 エラーが報告されていないことを確認します。

    ```powershell
    $dbu_not_queried_list = @()
    $dbu_not_matched_list = @()
    $dbu_match_ambiguous_list = @()
    $dbu_query_failed_list = @()
    $azuread_match_id_list = @()
    $azuread_not_enabled_list = @()
    $dbu_values = @()
    $dbu_duplicate_list = @()
    
    foreach ($dbu in $dbusers) { 
       if ($null -ne $dbu.$db_match_column_name -and $dbu.$db_match_column_name.Length -gt 0) { 
          $val = $dbu.$db_match_column_name
          $escval = $val -replace "'","''"
          if ($dbu_values -contains $escval) { $dbu_duplicate_list += $dbu; continue } else { $dbu_values += $escval }
          $filter = $azuread_match_attr_name + " eq '" + $escval + "'"
          try {
             $ul = @(Get-MgUser -Filter $filter -All -Property Id,accountEnabled -ErrorAction Stop)
             if ($ul.length -eq 0) { $dbu_not_matched_list += $dbu; } elseif ($ul.length -gt 1) {$dbu_match_ambiguous_list += $dbu } else {
                $id = $ul[0].id; 
                $azuread_match_id_list += $id;
                if ($ul[0].accountEnabled -eq $false) {$azuread_not_enabled_list += $id }
             } 
          } catch { $dbu_query_failed_list += $dbu } 
        } else { $dbu_not_queried_list += $dbu }
    }
    
    $dbu_not_queried_count = $dbu_not_queried_list.Count
    if ($dbu_not_queried_count -ne 0) {
      Write-Error "Unable to query for $dbu_not_queried_count records as rows lacked values for $db_match_column_name."
    }
    $dbu_duplicate_count = $dbu_duplicate_list.Count
    if ($dbu_duplicate_count -ne 0) {
      Write-Error "Unable to locate Microsoft Entra ID users for $dbu_duplicate_count rows as multiple rows have the same value"
    }
    $dbu_not_matched_count = $dbu_not_matched_list.Count
    if ($dbu_not_matched_count -ne 0) {
      Write-Error "Unable to locate $dbu_not_matched_count records in Microsoft Entra ID by querying for $db_match_column_name values in $azuread_match_attr_name."
    }
    $dbu_match_ambiguous_count = $dbu_match_ambiguous_list.Count
    if ($dbu_match_ambiguous_count -ne 0) {
      Write-Error "Unable to locate $dbu_match_ambiguous_count records in Microsoft Entra ID as attribute match ambiguous."
    }
    $dbu_query_failed_count = $dbu_query_failed_list.Count
    if ($dbu_query_failed_count -ne 0) {
      Write-Error "Unable to locate $dbu_query_failed_count records in Microsoft Entra ID as queries returned errors."
    }
    $azuread_not_enabled_count = $azuread_not_enabled_list.Count
    if ($azuread_not_enabled_count -ne 0) {
     Write-Warning "$azuread_not_enabled_count users in Microsoft Entra ID are blocked from sign-in."
    }
    if ($dbu_not_queried_count -ne 0 -or $dbu_duplicate_count -ne 0 -or $dbu_not_matched_count -ne 0 -or $dbu_match_ambiguous_count -ne 0 -or $dbu_query_failed_count -ne 0 -or $azuread_not_enabled_count -ne 0) {
     Write-Output "You will need to resolve those issues before access of all existing users can be reviewed."
    }
    $azuread_match_count = $azuread_match_id_list.Count
    Write-Output "Users corresponding to $azuread_match_count records were located in Microsoft Entra ID." 
    ```

### アプリケーションにユーザーを割り当てる

これで Microsoft Entra ECMA コネクタ ホストが Microsoft Entra ID と通信するようになり、属性マッピングが構成されたので、プロビジョニングのスコープに含めるユーザーの構成に進むことができます。

重要

このセクションでは、ハイブリッド ID の管理者ロールを使用してサインインしている場合、一度サインアウトし、少なくともこのセクションのアプリ管理者ロールを持つアカウントでサインインする必要があります。 ハイブリッド ID の管理者の役割には、ユーザーをアプリケーションに割り当てるためのアクセス許可がありません。

LDAP ディレクトリに既存のユーザーが存在する場合は、Microsoft Entra ID でそれらの既存のユーザーに対するアプリケーション ロールの割り当てを作成する必要があります。 `New-MgServicePrincipalAppRoleAssignedTo` を使用してアプリケーション ロールの割り当てを一括作成する方法の詳細については、「[Microsoft Entra ID のアプリケーションの既存のユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users)」に関する記事をご覧ください。

それ以外の場合、LDAP ディレクトリが空の場合は、Microsoft Entra ID から必要な属性を持ち、アプリケーションのディレクトリ サーバーにプロビジョニングされるテスト ユーザーを選択します。

1. 選択したユーザーに、ディレクトリ サーバー スキーマの必須属性にマップされるすべてのプロパティがあることを確認します。
2. Azure portal で、 **[エンタープライズ アプリケーション]** を選択します。
3. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
4. 左側のウィンドウの **[管理]** で、 **[ユーザーとグループ]** を選択します。
5. **[Add user/group](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/ユーザーまたはグループの追加)** を選択します。 [Image: ユーザーの追加を示すスクリーンショット。]
6. **[ユーザー]** で **[選択なし]** を選択します。 [Image: [選択なし] を示すスクリーンショット。]
7. 右側からユーザーを選択し、**[選択]** ボタン選択します。[Image: [ユーザーの選択] を示すスクリーンショット。]
8. **[割り当て]** を選択します。 [Image: ユーザーの割り当てを示すスクリーンショット。]

### プロビジョニングをテストする

属性がマップされ、初期ユーザーが割り当てられたので、ユーザーの 1 人でオンデマンド プロビジョニングをテストできます。

1. Microsoft Entra ECMA コネクタ ホストを実行しているサーバーで、**[開始]** を選択します。
2. **「run」** と入力し、ボックスに **「services.msc」** と入力します。
3. **[サービス]** の一覧で、**Microsoft Entra Connect プロビジョニング エージェント** サービスと **Microsoft ECMA2Host** サービスの両方が実行されていることを確認します。 そうでない場合は、 **[開始]** を選択します。
4. Azure portal で、 **[エンタープライズ アプリケーション]** を選択します。
5. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
6. 左側で **プロビジョニング** を選択します。
7. **[Provision on demand] (オンデマンドでプロビジョニングする)** を選択します。
8. テスト ユーザーのものを検索し、 **[プロビジョニング]** を選択します。 [Image: オンデマンド プロビジョニングのテストを示すスクリーンショット。]
9. 数秒後に、**ターゲット システムでユーザーが正常に作成されました**というメッセージが表示され、ユーザー属性の一覧が表示されます。 そうではなくエラーが表示される場合は、プロビジョニング エラーのトラブルシューティングに関する記事を参照してください。

### ユーザーのプロビジョニングを開始する

オンデマンド プロビジョニングのテストが成功したら、残りのユーザーを追加します。

1. Azure portal で、アプリケーションを選択します。
2. 左側のウィンドウの **[管理]** で、 **[ユーザーとグループ]** を選択します。
3. すべてのユーザーがアプリケーション ロールに割り当てられていることを確認します。
4. プロビジョニング構成ページに戻ります。
5. スコープが割り当て済みのユーザーとグループだけに設定されるようにし、プロビジョニングの状態を **[オン]** に変更して **[保存]** を選択します。
6. プロビジョニングが開始されるまで数分待機します。 最大 40 分かかる場合があります。 次のセクションで説明するように、プロビジョニング ジョブが完了した後に、

### プロビジョニング エラーのトラブルシューティング

エラーが表示された場合は、**[プロビジョニング ログの表示]** を選択します。 [状態] が **[失敗]** になっている行をログで確認し、その行をクリックします。

エラー メッセージが**ユーザーを作成できませんでした**である場合は、ディレクトリ スキーマの要件に照らして表示される属性を確認します。

詳細については、**[トラブルシューティングと推奨事項]** タブに移動します。

トラブルシューティングのエラー メッセージに objectClass 値が `invalid per syntax` であると記載されている場合は、`objectClass` 属性にマップされるプロビジョニング属性に、ディレクトリ サーバーに認識されるオブジェクト クラス名のみが含まれていることを確認します。

その他のエラーについては、「[オンプレミス アプリケーションのプロビジョニングのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ecma-troubleshoot)」を参照してください。

このアプリケーションへのプロビジョニングを一時停止する場合は、プロビジョニング構成ページでプロビジョニングの状態を **[オフ]** に変更し、**[保存]** を選択します。 これにより、プロビジョニング サービスは今後実行されなくなります。

### ユーザーが正常にプロビジョニングされたことを確認する

待機した後、ディレクトリ サーバーを確認して、ユーザーがプロビジョニング中であることを確認します。 ディレクトリ サーバーに対して実行するクエリは、ディレクトリ サーバーが提供するコマンドによって異なります。

AD LDS を確認する方法を次の手順で示します。

1. サーバー マネージャーを開き、左で AD LDS を選択します。
2. インスタンスを右クリックしAD LDSポップアップldp.exeを選択します。 [Image: Ldp ツールの場所のスクリーンショット。]
3. ldp.exe の上部にある [**接続**] を選択し、 **Connect**] をクリックします。
4. Enter the following information and click **OK**.
    - サーバー: APP3
    - ポートは 80 にします。
    - [SSL] ボックスにチェックを入れます[Image: ユーザーを確認するための Ldp 接続を示すスクリーンショット。]
5. 上部の [ **接続** ] で [ **バインド**] を選択します。
6. 既定値をそのまま使用し、**[Ok]** をクリックします。
7. 上部にある [**表示**と**ツリー** ] を選択します。
8. [BaseDN] に「 **CN = App, dc = contoso, dc = lab** 」と入力し、[ **OK]**をクリックします。
9. 左側の [DN] を展開し、[ **cn = CloudUsers, cn = App, dc = contoso, dc = lab**] をクリックします。 Microsoft Entra ID からプロビジョニングされたユーザーが表示されます。 [Image: ユーザーの Ldp バインドを示すスクリーンショット。]

次の手順は、OpenLDAP を確認する方法を示しています。

1. OpenLDAP があるシステムで、コマンド シェルを含むターミナル ウィンドウを開きます。
2. コマンド `ldapsearch -D "cn=admin,dc=contoso,dc=lab" -W -s sub -b dc=contoso,dc=lab -LLL (objectclass=inetOrgPerson)` を入力します
3. 結果の LDIF に、Microsoft Entra ID からプロビジョニングされたユーザーが含まれていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-microsoft-identity-manager-to-active-directory"} -->
## Microsoft Identity Manager を使用して Active Directory にプロビジョニングされたオンプレミス ユーザーを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-microsoft-identity-manager-to-active-directory
- Summary: この記事は、MIM を使用して Active Directory にユーザーとグループをプロビジョニングする方法に関するチュートリアルです。

**シナリオ:** Microsoft Identity Manager を使用して Active Directory にプロビジョニングされたオンプレミス ユーザーを管理します。

[Image: MIM プロビジョニングを表す概念図。]

Microsoft Entra ID シナリオの範囲に含まれないユーザーとグループの統合シナリオがある場合は、[Microsoft Identity Manager](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016) の使用を検討してください。 Microsoft Identity Manager 2016 の[サポート終了日](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016#support-update-for-microsoft-entra-id-p1-or-p2-customers)は 2029 年 1 月 9 日であることに注意してください。

Microsoft Identity Manager を使って Active Directory にユーザーをプロビジョニングする方法について詳しくは、「[AD DS にユーザーをプロビジョニングする方法](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/mim-how-provision-users-adds)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-microsoft-identity-manager-to-entra"} -->
## Microsoft Identity Manager を使用してオンプレミスから Microsoft Entra ID にプロビジョニングされたクラウド ユーザーを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-microsoft-identity-manager-to-entra
- Summary: この記事は、MIM を使用してオンプレミスからクラウドにユーザーとグループをプロビジョニングする方法に関するチュートリアルです。

**シナリオ:** Microsoft Identity Manager を使用してオンプレミスから Microsoft Entra ID にプロビジョニングされたクラウド ユーザーを管理します。

[Image: MIM プロビジョニングを表す概念図。]

Microsoft Entra Connect クラウド同期または Microsoft Entra Connect 同期の対象ではないユーザーとグループに対する統合のシナリオがある場合は、[Microsoft Identity Manager](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016) と [Microsoft Graph 用の Microsoft Identity Manager コネクタ](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016-connector-graph)の使用を検討する必要があります。 このコネクタは、[Microsoft Graph API v1.0](https://learn.microsoft.com/ja-jp/graph/overview) およびベータ版を介して Microsoft Entra ID と通信します。 Microsoft Identity Manager 2016 の[サポート](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/microsoft-identity-manager-2016#support-update-for-microsoft-entra-id-p1-or-p2-customers)の終了は、2029 年 1 月 9 日です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-sap"} -->
## NetWeaver AS ABAP 7.0 以降を使用したオンプレミスの SAP ERP Central Component (SAP ECC、旧称 SAP R/3) へのクラウド ユーザーのプロビジョニングを管理します。

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-sap
- Summary: このドキュメントでは、NetWeaver AS ABAP 7.0 以降を使用して、SAP ERP Central Component (SAP ECC、旧称 SAP R/3) にユーザーをプロビジョニングする方法について説明します。

次のドキュメントには、NetWeaver 7.0 以降を使用して、Microsoft Entra ID から SAP ERP Central Component (SAP ECC、旧称 SAP R/3) にユーザーをプロビジョニングする方法を示す構成とチュートリアル情報があります。 SAP R/3 などの他のバージョンを使用している場合でも、[ダウンロード センター](https://www.microsoft.com/download/details.aspx?id=51495)で提供されているガイドを参照として使用して、独自のテンプレートをビルドし、プロビジョニングを構成できます。

次のビデオでは、プロビジョニング エージェントを使用したオンプレミス プロビジョニングの概要について説明します。

### サポートされる機能

- SAP ECC でユーザーを作成します。
- アクセスが不要になったユーザーを SAP ECC で削除します。
- Microsoft Entra ID と SAP ECC の間でユーザー属性の同期を維持します。

### 対象範囲外

- ローカル アクティビティ グループ、ロール、プロファイルなど、他の種類のオブジェクトのプロビジョニングはサポートされていません。 グループ メンバーシップのプロビジョニングは、プロビジョニング エージェントではなく [SAP Cloud Identity Services を使用してユーザーとグループをプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial) することで可能です。
- パスワード操作はサポートされません。 パスワード管理が必要な場合は、Microsoft Identity Manager を使用して AD から SAP ECC にパスワードを同期します。

### NetWeaver AS ABAP 7.51 を使用して SAP ECC にプロビジョニングするための前提条件

#### オンプレミスの前提条件

プロビジョニング エージェントを実行するコンピューターには、次のものが必要です。

- 少なくとも 3 GB の RAM。
- Windows Server 2016 以降のバージョンの Windows Server。
- SAP ECC NetWeaver AS ABAP 7.51 を使用したシステムへの接続
- login.microsoftonline.com、[その他の Microsoft Online Services](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)、[Azure](https://learn.microsoft.com/ja-jp/azure/azure-portal/azure-portal-safelist-urls) ドメインへの送信接続。 1 つの例は、Azure IaaS でホストされているか、またはプロキシの背後にある Windows Server 2016 仮想マシンです。
- .NET Framework 4.7.2

#### クラウドの要件

- Microsoft Entra ID P1 あるいは Premium P2 (または EMS E3 または E5) を使用する、Microsoft Entra テナント。

    この機能を使用するには、Microsoft Entra ID P1 ライセンスが必要です。 自分の要件に適したライセンスを探すには、「[一般提供されている Microsoft Entra ID の機能の比較](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」を参照してください。
- プロビジョニング エージェントを構成するためのハイブリッド ID 管理者ロールと、Microsoft Entra 管理センターでプロビジョニングを構成するためのアプリケーション管理者またはクラウド アプリケーション管理者ロール。
- SAP ECC にプロビジョニングされる Microsoft Entra ユーザーには、SAP ECC で必要な属性が既に設定されている必要があります。

### 1.Microsoft Entra Connect プロビジョニング エージェントをインストールして構成する

プロビジョニング エージェントを既にダウンロードし、別のオンプレミス アプリケーション用に構成している場合は、次のセクションに進んでください。

1. Microsoft Entra 管理センターにサインインします。
2. **[エンタープライズ アプリケーション]** に移動し、**[新規アプリケーション]** を選択します。
3. **オンプレミスの ECMA アプリ** アプリケーションを検索し、アプリに名前を付けて、**[作成]** を選択してテナントに追加します。
4. メニューから、アプリケーションの **[プロビジョニング]** ページに移動します。
5. **[Get started](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/作業を開始する)** を選択します。
6. **[プロビジョニング]** ページで、モードを **[自動]** に変更します。

[Image: [自動] を選択しているスクリーンショット。]

1. **[オンプレミス接続]** で、**[ダウンロードしてインストール]** を選択し、**[条項に同意してダウンロード]** を選択します。
2. ポータルから移動してプロビジョニング エージェント インストーラーを実行し、サービス使用条件に同意して、**[インストール]** を選びます。
3. Microsoft Entra プロビジョニング エージェント構成ウィザードを待ってから、**[次へ]** を選択します。
4. **[拡張機能を選択]** ステップで、**[オンプレミス アプリケーションのプロビジョニング]** を選択し、**[次へ]** を選択します。
5. プロビジョニング エージェントは、オペレーティング システムの Web ブラウザーを使用して、Microsoft Entra ID (および場合によっては組織の ID プロバイダー) に対する認証を行うためのポップアップ ウィンドウを表示します。 Windows Server でブラウザーとして Internet Explorer を使用している場合は、JavaScript を正しく実行できるように、ブラウザーの信頼済みサイト リストに Microsoft Web サイトを追加する必要がある場合があります。
6. 承認を求められたら、Microsoft Entra 管理者の資格情報を入力します。 ユーザーは、少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)ロールを持っている必要があります。
7. **[Confirm]** を選択して設定を確認します。 インストールが成功したら、**[終了]** を選択し、プロビジョニング エージェント パッケージ インストーラーも閉じます。

### 2.必要な SAP API を公開する

ユーザーの作成、更新、削除に必要な API を SAP ECC NetWeaver 7.51 で公開します。 [SAP NetWeaver AS ABAP 7.51 のデプロイ](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/deploy-sap-netweaver)ドキュメントでは、必要な API を公開する方法について説明します。

### 3.Web サービス コネクタのテンプレートを作成する

MIM の既存の Web サービス コネクタからの移行ではない場合、ECMA ホスト用の Web サービス コネクタのテンプレートを作成する必要があります。 MIM からの Web サービス コネクタのテンプレートが既にある場合は、次のセクションに進みます。

テンプレートを構築するためのリファレンスとして、[ECMA2Host 用 SAP ECC 7.51 Web サービス コネクタ テンプレートの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/sap-template)ドキュメントを使用できます。 [Connectors for Microsoft Identity Manager 2016](https://www.microsoft.com/download/details.aspx?id=51495) では、参照用にテンプレート `sapecc.wsconfig` も提供されています。 運用環境にデプロイする前に、特定の環境のニーズに合わせてテンプレートをカスタマイズする必要があります。 **ServiceName**、**EndpointName**、**OperationName** が正しいことを確認します。

### 4. オンプレミスの ECMA アプリを構成する

1. ポータルの **[オンプレミスの接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択します。

    [Image: エージェントを選択して割り当てる方法を示すスクリーンショット。]
2. このブラウザー ウィンドウを開いたままにして、構成ウィザードを使用して構成の次の手順を完了します。

### 5.Microsoft Entra ECMA コネクタ ホストの証明書を構成する

1. プロビジョニング エージェントがインストールされている Windows Server で、スタート メニューから **Microsoft ECMA2Host 構成ウィザード**を右クリックし、管理者として実行します。 ウィザードで必要な Windows イベント ログを作成するには、Windows 管理者として実行する必要があります。
2. このウィザードを初めて実行する場合は、ECMA Connector Host 構成の開始後に証明書の作成を求められます。 既定のポート **8585** のままにし、**[証明書の生成]** を選択して証明書を生成します。 自動生成された証明書は、信頼ルートの一部として自己署名されます。 証明書の SAN はホスト名と一致します。

    [Image: 設定の構成を示すスクリーンショット。]
3. **[保存]** を選択します。

### 6.汎用 Web サービス コネクタを構成する

このセクションでは、SAP ECC のコネクタ構成を作成します。

SAP ECC への接続の構成は、ウィザードを使用して行います。 選択するオプションによっては、ウィザードの一部の画面を使用できない場合があり、情報も多少異なる可能性があります。 次の情報を使用して構成を進めます。

#### 6.1 プロビジョニング エージェントを SAP ECC に接続する

Microsoft Entra プロビジョニング エージェントを SAP ECC に接続するには、次の手順に従います。

1. Web サービス コネクタのテンプレート ファイル `sapecc.wsconfig` を `C:\Program Files\Microsoft ECMA2Host\Service\ECMA` フォルダーにコピーします。
2. コネクタに対する Microsoft Entra ID の認証のために使用するシークレット トークンを生成します。 これは、アプリケーションごとに最小 12 文字で、一意である必要があります。
3. まだ実行していない場合は、Windows スタート メニューから **Microsoft ECMA2Host 構成ウィザード**を起動します。
4. **[新しいコネクタ]** を選択します。

    [Image: 新しいコネクタの選択を示すスクリーンショット。]
5. **[プロパティ]** ページでは、画像の下にある表に指定される値をボックスに入力し、 **[次へ]** を選択します。

    [Image: プロパティの入力を示すスクリーンショット。]

    | プロパティ | 値 |
    | --- | --- |
    | 名前 | コネクタに対して選択した名前。これは、環境内のすべてのコネクタで一意である必要があります。 たとえば、SAP インスタンスが 1 つしかない場合は、`SAPECC7` です。 |
    | AutoSync タイマー (分) | 120 |
    | シークレット トークン | このコネクタ用に生成したシークレット トークンを入力します。 キーは 12 文字以上である必要があります。 |
    | 拡張 DLL | Web サービス コネクタで、**[Microsoft.IdentityManagement.MA.WebServices.dll]** を選択します。 |
6. **[接続性]** ページでは、画像の下にある表に指定される値をボックスに入力し、 **[次へ]** を選択します。

    [Image: [接続性] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | Web サービス プロジェクト | SAP ECC テンプレート名 (`sapecc`) です。 |
    | Host | SAP ECC SOAP エンドポイントのホスト名 (例: `vhcalnplci.dummy.nodomain` |
    | ポート | SAP ECC SOAP エンドポイント ポート (例: `8000` |
7. **[機能]** ページでは、下にある表に指定される値をボックスに入力し、**[次へ]** を選択します。

    | プロパティ | 値 |
    | --- | --- |
    | 識別名の様式 | ジェネリック |
    | エクスポートの種類 | ObjectReplace |
    | データの正規化 | None |
    | オブジェクト確認 | 標準 |
    | インポートの有効化 | オン |
    | デルタ インポートの有効化 | オフ |
    | エクスポートの有効化 | オン |
    | 完全エクスポートの有効化 | オフ |
    | 最初のパスのエクスポート パスワードの有効化 | オン |
    | 最初のエクスポート パスに参照値なし | オフ |
    | オブジェクトの名前変更の有効化 | オフ |
    | 置換として削除/追加 | オフ |

Note

Web サービス コネクタ テンプレート `sapecc.wsconfig` が Web サービス構成ツールで編集用に開かれている場合は、エラーが発生します。

1. **[グローバル]** ページでは、画像の下にある表に指定される値をボックスに入力し、**[次へ]** を選択します。

    | プロパティ | 値 |
    | --- | --- |
    | ClientCredentialType | Basic |
    | ユーザー名 | SAP ECC テンプレートで使用される BAPI に対する呼び出しを行う権限を持つアカウントのユーザー名。 |
    | Password | 指定したユーザー名のパスワード。 |
    | 接続をテスト | テンプレートにテスト接続ワークフローが実装されていない場合はオフ |
2. **[パーティション]** ページで **[次へ]** を選択します。
3. **[プロファイルの実行]** ページで **[エクスポート]** チェックボックスを選択したままにします。 **[フル インポート]** チェックボックスを選択して、 **[次へ]** を選択します。 **エクスポート**実行プロファイルは、ECMA コネクタ ホストが Microsoft Entra ID から SAP ECC に変更を送信し、レコードの挿入、更新、削除を行う必要がある場合に使用されます。 **完全インポート**実行プロファイルは、ECMA コネクタ ホスト サービスの開始時に、SAP ECC の現在のコンテンツを読み取るために使用されます。

    | プロパティ | 値 |
    | --- | --- |
    | エクスポート | データを SAP ECC インスタンスにエクスポートする実行プロファイル。 この実行プロファイルは必須です。 |
    | フル インポート | 前に指定した SAP ECC インスタンスからすべてのデータをインポートする実行プロファイル。 |
    | 差分インポート | 最後のフルまたは差分インポート以降の SAP ECC インスタンスからの変更のみをインポートする実行プロファイル。 |
4. **[オブジェクトの種類]** ページで、ボックスに入力し、 **[次へ]** を選択します。 個々のボックスのガイダンスについては、画像の下にある表を参照してください。

    - **アンカー**: この属性の値は、ターゲット システム内のオブジェクトごとに一意である必要があります。 Microsoft Entra プロビジョニング サービスでは、初期サイクル後、この属性を使用して ECMA コネクタ ホストに対してクエリを実行します。 この値は、Web サービス コネクタ テンプレートで定義されます。
    - **DN**: ほとんどの場合、Autogenerated オプションを選択する必要があります。 オフになっている場合は、`CN = anchorValue, Object = objectType` という形式で DN が格納されている Microsoft Entra ID の属性に、DN 属性がマップされるようにします。 アンカーと DN の詳細については、「[アンカー属性と識別名について](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture#about-anchor-attributes-and-distinguished-names)」を参照してください。

        | プロパティ | 値 |
        | --- | --- |
        | ターゲット オブジェクト | `User` |
        | アンカー | `userName` |
        | DN | `userName` |
        | 自動生成 | オン |
5. ECMA コネクタ ホストにより、SAP ECC がサポートする属性が検出されます。 次に、検出された属性のうち、Microsoft Entra ID に公開する属性を選択できます。 プロビジョニングのために、これらの属性を Microsoft Entra 管理センターで構成できます。 **[属性の選択]** ページで、ドロップダウン リストのすべての属性を 1 つずつ追加します。 **[属性]** ドロップダウン リストには、SAP ECC で検出され、以前の *[属性の選択]* ページでは選択**されなかった**属性が示されます。 関連するすべての属性が追加されたら、**[次へ]** を選択します。

    [Image: [属性の選択] ページを示すスクリーンショット。]
6. **[プロビジョニング解除]** ページの **[フローを無効化]** で **[削除]** を選択します。 前のページで選択した属性を [プロビジョニング解除] ページで選択することはできません。 **[完了]** を選択します。

Note

**[Set attribute value](Set 属性値)**を使用すると、ブール値のみが許可されることに注意してください。

**[プロビジョニング解除]** ページの [フローを無効化] で [なし] を選択します。 **expirationTime** プロパティを使用して、ユーザー アカウントの状態を制御します。 [フローの削除] で、SAP ユーザーを削除しない場合は [なし] を選択し、削除する場合は [削除] を選択します。 **[完了]** を選択します。

### 7. ECMA2Host サービスが実行されていることを確認する

1. Microsoft Entra ECMA コネクタ ホストを実行しているサーバーで、**[開始]** を選択します。
2. **「run」** と入力し、ボックスに **「services.msc」** と入力します。
3. **サービス** リストで、**Microsoft ECMA2Host** が確実に存在し、実行中であるようにします。 そうでない場合は、 **[開始]** を選択します。

    [Image: サービスが稼働中であることを示すスクリーンショット。]
4. 最近サービスを開始し、SAP ECC に多数のユーザー オブジェクトがある場合は、コネクタが SAP ECC との接続を確立するまで数分待ってください。

### 8.Microsoft Entra 管理センターでアプリケーション接続を構成する

1. アプリケーション プロビジョニングを構成していた Web ブラウザー ウィンドウに戻ります。

    Note

    ウィンドウがタイムアウトした場合は、エージェントを再選択する必要があります。

    1. Microsoft Entra 管理センターにサインインします。
    2. **[エンタープライズ アプリケーション]** の **[On-premises ECMA app](オンプレミス ECMA アプリ)** アプリケーションに移動します。
    3. **[プロビジョニング]** を選択します。
    4. **[作業の開始]** を選択して、モードを **[自動]** に変更し、**[オンプレミス接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択します。 それ以外の場合は、**[プロビジョニングの編集]** に移動します。
2. **[管理者資格情報]** セクションで、次の URL を入力します。 `{connectorName}` の部分を ECMA コネクタ ホスト上のコネクタの名前 (**SAPECC7** など) に置き換えます。 コネクタ名は大文字と小文字が区別され、ウィザードで構成したのと同じ大文字と小文字の区別にする必要があります。 `localhost` をマシンのホスト名に置き換えることもできます。

    | プロパティ | 値 |
    | --- | --- |
    | テナントの URL | `https://localhost:8585/ecma2host_SAPECC7/scim` |
3. コネクタの作成時に定義した**シークレット トークン**の値を入力します。

    Note

    アプリケーションにエージェントを割り当てたばかりの場合は、登録が完了するまで 10 分間お待ちください。 登録が完了するまで、接続テストは機能しません。 サーバーでプロビジョニング エージェントを再起動してエージェントの登録を強制的に完了すると、登録プロセスを高速化することができます。 サーバーに移動して、Windows 検索バーで**サービス**を検索し、**Microsoft Entra Connect プロビジョニング エージェント サービス**を見つけたら、サービスを右クリックして再起動します。
4. **[接続のテスト]** をクリックし、1 分待ちます。
5. 接続テストが成功し、指定された資格情報が認証されてプロビジョニングが有効になったことが示されたら、**[保存]** を選択します。

    [Image: エージェントのテストを示すスクリーンショット。]

### 9. 属性マッピングを構成する

次に、Microsoft Entra ID のユーザーの表現と、SAP ECC のユーザーの表現との間で、属性をマップします。

Microsoft Entra 管理センターを使用して、Microsoft Entra ユーザーの属性と、ECMA ホスト構成ウィザードで前に選んだ属性との間のマッピングを構成します。

1. Microsoft Entra スキーマに、SAP ECC によって必要とされる属性が含まれていることを確認します。 ユーザーに属性があることが要求され、その属性がユーザーの Microsoft Entra スキーマにまだ含まれていない場合は、[ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping)を使用して、その属性を拡張機能として追加する必要があります。
2. Microsoft Entra 管理センターの **[エンタープライズ アプリケーション]** で、**[オンプレミスの ECMA アプリ]** アプリケーション、**[プロビジョニング]** ページの順に選択します。
3. **[プロビジョニングの編集]** を選択し、10 秒待ちます。
4. **[マッピング]** を展開し、**[Microsoft Entra ユーザーのプロビジョニング]** を選びます。 このアプリケーションの属性マッピングを初めて構成した場合、プレースホルダーのマッピングは 1 つだけ存在します。

    [Image: ユーザーのプロビジョニングを示すスクリーンショット。]
5. SAP ECC のスキーマが Microsoft Entra ID で使用可能であることを確認するには、**[詳細オプションの表示]** チェック ボックスをオンにし、**[ScimOnPremises の属性リストの編集]** を選択します。 構成ウィザードで選択したすべての属性が一覧表示されていることを確認します。 そうでない場合は、スキーマが更新されるまで数分待ってから、ページを再読み込みします。 属性が一覧表示されたら、このページをキャンセルしてマッピングの一覧に戻ります。
6. ここで、**userPrincipalName** PLACEHOLDER のマッピングをクリックします。 このマッピングは、オンプレミス プロビジョニングを初めて構成するときに既定で追加されます。

[Image: プレースホルダーのスクリーンショット。]

次のものと一致するように値を変更します。

| マッピングの種類 | ソース属性 | ターゲット属性 |
| --- | --- | --- |
| 直接 | userPrincipalName | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:userName |

1. ここで **[新しいマッピングの追加]** を選択し、マッピングごとに次の手順を繰り返します。
2. 次の表のマッピングごとにソース属性とターゲット属性を指定します。

    | Microsoft Entra 属性 | ScimOnPremises 属性 | 照合の優先順位 | このマッピングを適用する |
    | --- | --- | --- | --- |
    | `ToUpper(Word([userPrincipalName], 1, "@"), )` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:userName | 1 | オブジェクトの作成中のみ |
    | `Redact("Pass@w0rd1")` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:export\_password |  | オブジェクトの作成中のみ |
    | `city` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:city |  | 常時 |
    | `companyName` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:company |  | 常時 |
    | `department` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:department |  | 常時 |
    | `mail` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:email |  | 常時 |
    | `Switch([IsSoftDeleted], , "False", "9999-12-31", "True", "1990-01-01")` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:expirationTime |  | 常時 |
    | `givenName` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:firstName |  | 常時 |
    | `surname` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:lastName |  | 常時 |
    | `telephoneNumber` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:telephoneNumber |  | 常時 |
    | `jobTitle` | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:jobTitle |  | 常時 |
3. マッピングをすべて追加したら、**[保存]** を選択します。

### 10。アプリケーションにユーザーを割り当てる

これで Microsoft Entra ECMA コネクタ ホストが Microsoft Entra ID と通信するようになり、属性マッピングが構成されたので、プロビジョニングのスコープに含めるユーザーの構成に進むことができます。

重要

ハイブリッド ID 管理者ロールを使用してサインインした場合は、少なくともこのセクションのアプリケーション管理者ロールを持つアカウントでサインアウトしてサインインする必要があります。 ハイブリッド ID の管理者の役割には、ユーザーをアプリケーションに割り当てるためのアクセス許可がありません。

SAP ECC に既存のユーザーが存在する場合は、それらの既存のユーザー向けのアプリケーション ロールの割り当てを作成する必要があります。 アプリケーション ロールの割り当てを一括で作成する方法について詳しくは、[Microsoft Entra ID でのアプリケーションの既存ユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users)に関する記事をご覧ください。

それ以外の場合、アプリケーションの現在のユーザーが存在しなければ、アプリケーションがプロビジョニングされるテスト ユーザーを Microsoft Entra から選択します。

1. 選択したユーザーに、SAP ECC スキーマの必須属性にマップされるすべてのプロパティがあることを確認します。
2. Microsoft Entra 管理センターで **[エンタープライズ アプリケーション]** を選びます。
3. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
4. 左側のウィンドウの **[管理]** で、 **[ユーザーとグループ]** を選択します。
5. **[Add user/group](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/ユーザーまたはグループの追加)** を選択します。

    [Image: ユーザーの追加を示すスクリーンショット。]
6. **[ユーザー]** で **[選択なし]** を選択します。

    [Image: [選択なし] を示すスクリーンショット。]
7. 右側からユーザーを選択し、 **[選択]** ボタンを選択します。

    [Image: [ユーザーの選択] を示すスクリーンショット。]
8. **[割り当て]** を選択します。

    [Image: ユーザーの割り当てを示すスクリーンショット。]

### 11. プロビジョニングをテストする

属性がマップされ、ユーザーが割り当てられたので、ユーザーの 1 人でオンデマンド プロビジョニングをテストできます。

1. Microsoft Entra 管理センターで **[エンタープライズ アプリケーション]** を選びます。
2. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
3. 左側で **プロビジョニング** を選択します。
4. **[Provision on demand] (オンデマンドでプロビジョニングする)** を選択します。
5. テスト ユーザーのものを検索し、 **[プロビジョニング]** を選択します。

    [Image: プロビジョニングのテストを示すスクリーンショット。]
6. 数秒後に、**ターゲット システムでユーザーが正常に作成されました**というメッセージが表示され、ユーザー属性の一覧が表示されます。

### 12. ユーザーのプロビジョニングを開始する

1. オンデマンド プロビジョニングが成功したら、プロビジョニングの構成ページに戻ります。 スコープが割り当てられたユーザーとグループのみに確実に設定されているようにし、プロビジョニングを [**オン]** にして、 **[保存]** を選択します。

    [Image: プロビジョニングの開始を示すスクリーンショット。]
2. プロビジョニング サービスが開始されるまで最大 40 分待機します。 プロビジョニング ジョブが完了した後、テストが終了している場合は、次のセクションで説明されているように、プロビジョニングの状態を **[オフ]** に変更し、**[保存]** を選択できます。 これにより、プロビジョニング サービスは今後実行されなくなります。

### プロビジョニング エラーのトラブルシューティング

エラーが表示された場合は、**[プロビジョニング ログの表示]** を選択します。 [状態] が **[失敗**] になっている行をログで探し、その行を選択します。

詳細については、**[トラブルシューティングと推奨事項]** タブに移動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-sql"} -->
## ECMA コネクタ ホストを使用した、クラウド ユーザーのオンプレミスの SQL ベースのアプリケーションへのプロビジョニングを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-sql
- Summary: このドキュメントでは、ECMA コネクタ ホストを使用して SQL ベースのアプリケーションにプロビジョニングすることで、オンプレミスの使用を管理する方法について説明します

次のドキュメントでは、汎用 SQL コネクタと Extensible Connectivity (ECMA) ホストを SQL Server と共に使用する方法を示す構成およびチュートリアル情報を示します。

このドキュメントでは、ユーザーを Microsoft Entra ID から SQL データベースに自動的にプロビジョニングおよびプロビジョニング解除するために実行する必要がある手順について説明します。

このサービスが実行する内容、しくみ、よく寄せられる質問の重要な詳細については、[Microsoft Entra ID による SaaS アプリへのユーザー プロビジョニングとプロビジョニング解除の自動化](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)および[オンプレミス アプリケーション プロビジョニング アーキテクチャ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture)に関する記事を確認してください。

次のビデオでは、オンプレミス プロビジョニングの概要を紹介しています。

### SQL Database にプロビジョニングするための前提条件

#### オンプレミスの前提条件

アプリケーションは SQL データベースに依存します。このデータベースでは、ユーザーのレコードを作成、更新、および削除できます。 プロビジョニング エージェントを実行するコンピューターには、次のものが必要です。

- Windows Server 2016 以降のバージョン。
- ターゲット データベース システムへの接続、および login.microsoftonline.com、[その他の Microsoft Online Services](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)、[Azure](https://learn.microsoft.com/ja-jp/azure/azure-portal/azure-portal-safelist-urls) ドメインへの送信接続。 1 つの例は、Azure IaaS でホストされているか、またはプロキシの背後にある Windows Server 2016 仮想マシンです。
- 少なくとも 3 GB の RAM。
- .NET Framework 4.7.2。
- SQL データベース用の ODBC ドライバー。

アプリケーションのデータベースへの接続の構成は、ウィザードを使用して行います。 選択するオプションによっては、ウィザードの一部の画面を使用できない場合があり、情報も多少異なる可能性があります。 次の情報を使用して構成を進めます。

##### サポートされるデータベース

- Microsoft SQL Server と Azure SQL
- IBM DB2 9.x
- IBM DB2 10.x
- IBM DB2 11.5
- Oracle 10g および 11g
- Oracle 12c および 18c
- MySQL 5.x
- MySQL 8.x
- Postgres

#### クラウドの要件

- Microsoft Entra ID P1 あるいは Premium P2 (または EMS E3 または E5) を使用する、Microsoft Entra テナント。

    この機能を使用するには、Microsoft Entra ID P1 ライセンスが必要です。 自分の要件に適したライセンスを探すには、「[一般提供されている Microsoft Entra ID の機能の比較](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」を参照してください。
- プロビジョニング エージェントを構成するためのハイブリッド ID 管理者ロールと、Azure portal でプロビジョニングを構成するためのアプリケーション管理者またはクラウド アプリケーション管理者ロール。
- データベースにプロビジョニングされる Microsoft Entra ユーザーには、データベース スキーマで必要とされ、データベース自体によって生成されない属性が既に設定されている必要があります。

### サンプル データベースの準備

この記事では、アプリケーションのリレーショナル データベースと対話するように Microsoft Entra SQL コネクタを構成します。 通常、アプリケーションは、ユーザーごとに 1 行ずつある SQL データベース内のテーブルで、アクセスを管理します。 既にデータベースとアプリケーションがある場合は、次のセクションに進みます。

適切なテーブルを持つデータベースがまだない場合は、デモンストレーション用に、Microsoft Entra による使用を許可したテーブルを作成する必要があります。 SQL Server を使用している場合は、「付録 A」に記載されている SQL スクリプトを実行します。このスクリプトは、1つのテーブル `Employees` を含む、CONTOSO という名前のサンプル データベースを作成します。 これは、ユーザーをプロビジョニングするデータベース テーブルです。

| [テーブル列] | source |
| --- | --- |
| ContosoLogin | Microsoft Entra ユーザー プリンシパル名 |
| FirstName | Microsoft Entra 名 |
| 姓 | Microsoft Entra 姓 |
| Email | Exchange Online 電子メールアドレス |
| InternalGUID | データベース自体によって生成されます |
| AzureID | Microsoft Entra オブジェクト ID |
| textID | Microsoft Entra ID メール ニックネーム |

### Microsoft Entra AD SQL コネクタがデータベースとどのように対話するかを決定する

SQL インスタンスに、データベースのテーブル内のデータを更新する権限を持つユーザー アカウントが存在する必要があります。 SQL データベースが他のユーザーによって管理されている場合は、そのユーザーに連絡して、データベースに対する認証に Microsoft Entra ID で使用するアカウント名とパスワードを入手してください。 SQL インスタンスが別のコンピューターにインストールされている場合は、SQL データベースでエージェント コンピューター上の ODBC ドライバーからの受信接続を許可する必要もあります。

アプリケーションに既存のデータベースが既にある場合、Microsoft Entra ID がそのデータベースと対話する方法を決定する必要があります。これは、テーブルとビューを直接操作する方法、データベース内に既に存在するストアド プロシージャを使用する方法、クエリと更新用に指定する SQL ステートメントを使用する方法です。 この設定は、より複雑なアプリケーションが、そのデータベースに他の補助テーブルを持ち、何千人ものユーザーを持つテーブルのページングを必要としたり、暗号化、ハッシュ化、妥当性チェックなどの追加のデータ処理を実行するストアド プロシージャを Microsoft Entra ID が呼び出す必要があったりする可能性があるからです。

アプリケーションのデータベースと対話するようにコネクタの構成を作成する場合は、まず、コネクタ ホストがデータベースのスキーマを読み取る方法についてのアプローチを構成してから、次に実行プロファイルを介してコネクタが継続的に使用するアプローチを構成します。 各実行プロファイルでは、コネクタが SQL ステートメントを生成する方法を指定します。 実行プロファイルの選択と実行プロファイル内のメソッドは、データベース エンジンがサポートする内容とアプリケーションで必要とされるものによって異なります。

- 構成が完了すると、プロビジョニング サービスが開始する際、**完全インポート**実行プロファイルで構成された相互作用が自動的に実行されます。 この実行プロファイルでは、コネクタは、通常 **SELECT** ステートメントを使用して、アプリケーションのデータベースからのユーザーのすべてのレコードを読み取ります。 この実行プロファイルは、後で＠ユーザーの Microsoft Entra ID に変更を加える必要がある場合に、そのユーザーに対して新しいレコードを作成するのではなく、データベース内のそのユーザーの既存のレコードを更新することを認識するために必要になります。
- 新しいユーザーをアプリケーションに割り当てる場合や既存のユーザーを更新する場合など、Microsoft Entra ID で変更が行われるたびに、プロビジョニング サービスは、SQL データベース相互作用によって構成された**エクスポート**実行プロファイルを実行します。 **エクスポート**実行プロファイルでは、データベースの内容を Microsoft Entra ID と同期させるために、Microsoft Entra ID が SQL ステートメントを発行してデータベースのレコードを挿入、更新、および削除します。
- データベースでサポートされている場合は、必要に応じて **差分インポート**実行プロファイルを構成することもできます。 この実行プロファイルでは、前回の完全インポート、または差分インポート以降に Microsoft Entra ID 以外のデータベースで行われた変更が Microsoft Entra ID によって読み取られます。 この実行プロファイルは、変更を読み取ることができるようにデータベースを構造化する必要があるため、省略可能です。

コネクタの各実行プロファイルの構成では、Microsoft Entra コネクタがテーブルまたはビューに対して独自の SQL ステートメントを生成するか、ストアド プロシージャを呼び出すか、または指定したカスタム SQL クエリを使用するかどうかを指定します。 通常は、コネクタ内のすべての実行プロファイルに同じ方法を使用します。

- 実行プロファイルのテーブルまたはビューメソッドを選択すると、Microsoft Entra コネクタによって、データベース内のテーブルまたはビューと対話するために必要な SQL ステートメント、*SELECT*、*INSERT*、*UPDATE*、および *DELETE* が生成されます。 この方法は、データベースに 1 つのテーブル、または既存の行数が少ない更新可能なビューがある場合に、最も簡単なアプローチです。
- ストアド プロシージャのメソッドを選択した場合、データベースには、ユーザーのページの読み取り、ユーザーの追加、ユーザーの更新、ユーザーの削除という 4 つのストアド プロシージャが必要になります。Microsoft Entra コネクタは、呼び出すストアド プロシージャの名前とパラメーターを使用して構成することになります。 この方法では、SQL データベースにより多くの構成が必要となります。通常は、アプリケーションで、ユーザーに対する変更ごとまたは大規模な結果セットをページングするため追加の処理が必要な場合にのみ必要になります。
- SQL クエリ メソッドを選択した場合は、実行プロファイルの実行時にコネクタが発行する特定の SQL ステートメントを入力します。 コネクタは、SQL ステートメントにコネクタが入力するパラメーター (インポート時の結果セットのページング、エクスポート中に作成される新しいユーザーの属性を設定するなど) を使用して構成します。

この記事では、`Employees`と**フル インポート**の実行プロファイルで、サンプル データベースのテーブル と対話するためにテーブル メソッドを使用する方法について説明します。 ストアド プロシージャまたは SQL クエリ メソッドの構成の詳細情報と具体的な要件については、「[汎用 SQL 構成ガイド](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/reference/microsoft-identity-manager-2016-connector-genericsql)」を参照してください。

### アプリケーションのデータベース スキーマで一意の識別子を選択する

ほとんどのアプリケーションは、アプリケーションのユーザーごとに一意の識別子を持ちます。 既存のデータベース テーブルにプロビジョニングする場合は、各ユーザーの値を持つそのテーブルのカラムを特定する必要があり、その値は一意であり、変更されることはありません。 この列は**アンカー**となり、Microsoft Entra ID が既存の行を識別して更新や削除ができるようにするために使用します。 アンカーの詳細については、「[アンカー属性と識別名について](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture#about-anchor-attributes-and-distinguished-names)」を参照してください。

アプリケーションのデータベースが既に存在していて、その中にユーザーが存在し、Microsoft Entra ID でそれらのユーザーを最新に保ちたい場合は、アプリケーションのデータベースと Microsoft Entra のスキーマの間で同じ各ユーザーの識別子を用意する必要があります。 たとえば、Microsoft Entra ID でアプリケーションにユーザーを割り当て、そのユーザーが既にそのデータベースに存在する場合、Microsoft Entra ID でそのユーザーに変更を加えると、新しい行が追加されるのではなく、そのユーザーの既存の行が更新されます。 Microsoft Entra ID は、そのユーザーのアプリケーションの内部識別子を保存しない可能性が高いので、データベースの**クエリ**に使用する別の列を選択することになります。 この列の値には、アプリケーションのスコープ内にある各ユーザーの Microsoft Entra ID に存在するユーザー プリンシパル名、メールアドレス、従業員 ID、またはその他の識別子を指定することができます。 アプリケーションが使用するユーザー識別子が、ユーザーの Microsoft Entra 表現に格納されている属性でない場合は、Microsoft Entra ユーザー スキーマを拡張して拡張属性を指定してデータベースからその属性を設定する必要はありません。 [PowerShell](https://learn.microsoft.com/ja-jp/powershell/azure/active-directory/using-extension-attributes-sample) を使用して Microsoft Entra スキーマを拡張し、拡張値を設定できます。

### Microsoft Entra ID 内の属性をデータベース スキーマにマップする

Microsoft Entra ID 内のユーザーとデータベース内のレコードの間にリンクが Microsoft Entra ID で確立されている場合は、データベースに既に存在するユーザーであっても新しいユーザーであっても、Microsoft Entra ID で属性の変更を Microsoft Entra ユーザーからデータベースにプロビジョニングできます。 一意の識別子に加え、データベースを調べて他に必要なプロパティがあるかどうかを特定します。 存在する場合は、データベースにプロビジョニングされるユーザーに、必要なプロパティにマップできる属性があることを確認します。

[プロビジョニング解除](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-provisioning-works#deprovisioning)の動作を構成することもできます。 Microsoft Entra ID でアプリケーションに割り当てられているユーザーが削除された場合、Microsoft Entra ID は削除操作をディレクトリ サーバーに送信します。 また、ユーザーがアプリケーションを使用できるスコープから外れる場合に、Microsoft Entra ID にデータベースを更新させることもできます。 ユーザーがアプリから割り当て解除されたか、Microsoft Entra ID で論理的に削除されたか、またはサインインがブロックされた場合は、Microsoft Entra ID が属性の変更を送信するように構成できます。 既存のデータベース テーブルにプロビジョニングする場合は、そのテーブルの列を **isSoftDeleted** にマップできます。 ユーザーがスコープから外れると、Microsoft Entra ID によってそのユーザーの値が **True** に設定されます。

### 1. ODBC ドライバーをインストールする

プロビジョニング エージェントをインストールする Windows Server には、ターゲット データベース用の ODBC ドライバーが必要です。 SQL Server または Azure SQL データベースに接続する予定がある場合は、[ODBC driver for SQL Server (x64)](https://learn.microsoft.com/ja-jp/sql/connect/odbc/download-odbc-driver-for-sql-server) をダウンロードし、Windows サーバーにインストールする必要があります。 他の SQL データベースについては、ODBC ドライバーのインストール方法について独立系ソフトウェア ベンダーによるガイダンスを参照してください。

### 2. DSN 接続ファイルを作成する

Generic SQL コネクタでは、SQL エンドポイントに接続するためにデータソース名 (DSN) のファイルが必要です。 最初に、ODBC 接続情報を含むファイルを作成する必要があります。

1. サーバー上で ODBC 管理ユーティリティを起動します。 64 ビット版を使用します。

    [Image: ODBC 管理を示すスクリーンショット。]
2. **[ファイル DSN]** タブを選択し、 **[追加]** を選択します。

    [Image: [ファイル DSN] タブを示すスクリーンショット。]
3. SQL Server または Azure SQL を使用している場合は、[**SQL Server Native Client 11.0**] を選択し、[**次へ**] を選択します。 別のデータベースを使用している場合は、その ODBC ドライバーを選択します。

    [Image: ネイティブ クライアントの選択を示すスクリーンショット。]
4. ファイルに **GenericSQL** などの名前を付け、 **[次へ]** を選択します。 [Image: コネクタの名前を示すスクリーンショット。]
5. **[完了]** を選択します。

    [Image: 終了を示すスクリーンショット。]
6. ここで接続を構成します。 次の手順は、使用している ODBC ドライバーによって異なります。 この図では、ドライバーを使って SQL Server に接続していることが想定されています。 SQL Server が別のサーバー コンピューターにある場合は、サーバーの名前を入力します。 次に、 **[次へ]** を選択します。

    [Image: サーバー名の入力を示すスクリーンショット。]
7. この手順を実行しているユーザーがデータベースに接続するためのアクセス許可を持っている場合は、Windows 認証を選択したままにします。 SQL Server 管理者が SQL ローカル アカウントを必要とする場合は、代わりにそれらの資格情報を指定します。 **[次へ]** を選択します。

    [Image: Windows 認証を示すスクリーンショット。]
8. データベースの名前を入力します。このサンプルでは、**CONTOSO** になります。

    [Image: データベース名の入力を示すスクリーンショット。]
9. この画面はすべて既定値のままにし、 **[完了]** を選択します。

    [Image: 完了の選択を示すスクリーンショット。]
10. 問題なく動作することを確認するには、 **[データ ソースのテスト]** を選択します。

    [Image: テスト データ ソースを示すスクリーンショット。]
11. テストの成功を確認します。

    [Image: 成功を示すスクリーンショット。]
12. **[OK]** を 2 回選びます。 ODBC データ ソース アドミニストレーターを閉じます。 既定では、DSN 接続ファイルは **Documents** フォルダーに保存されます。

    注意

    SQL コネクタでは、DSN 接続ファイルが UTF-8 でエンコードされることを想定しています。 ファイルが UTF-8 でエンコードされていない場合は、メモ帳を使用して UTF-8 エンコードでファイルを保存します。

### 3.Microsoft Entra Connect のプロビジョニング エージェントをインストールして構成する

プロビジョニング エージェントを既にダウンロードし、別のオンプレミス アプリケーション用に構成している場合は、次のセクションに進んでください。

1. Azure portal にサインインします。
2. **[エンタープライズ アプリケーション]** に移動し、**[新規アプリケーション]** を選択します。
3. **オンプレミスの ECMA アプリ** アプリケーションを検索し、アプリに名前を付けて、**[作成]** を選択してテナントに追加します。
4. メニューから、アプリケーションの **[プロビジョニング]** ページに移動します。
5. **[Get started](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/作業を開始する)** を選択します。
6. **[プロビジョニング]** ページで、モードを **[自動]** に変更します。

[Image: [自動] を選択しているスクリーンショット。]

1. **[オンプレミス接続]** で、**[ダウンロードしてインストール]** を選択し、**[条項に同意してダウンロード]** を選択します。

[Image: エージェントのダウンロード場所のスクリーンショット。]

1. ポータルから移動してプロビジョニング エージェント インストーラーを実行し、サービス使用条件に同意して、**[インストール]** を選びます。
2. Microsoft Entra プロビジョニング エージェント構成ウィザードを待ってから、**[次へ]** を選択します。
3. **[拡張機能を選択]** ステップで、**[オンプレミス アプリケーションのプロビジョニング]** を選択し、**[次へ]** を選択します。
4. プロビジョニング エージェントは、オペレーティング システムの Web ブラウザーを使用して、Microsoft Entra ID (および場合によっては組織の ID プロバイダー) に対する認証を行うためのポップアップ ウィンドウを表示します。 Windows Server でブラウザーとして Internet Explorer を使用している場合は、JavaScript を正しく実行できるように、ブラウザーの信頼済みサイト リストに Microsoft Web サイトを追加する必要がある場合があります。
5. 承認を求められたら、Microsoft Entra 管理者の資格情報を入力します。 ユーザーは、少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)ロールを持っている必要があります。
6. **[Confirm]** を選択して設定を確認します。 インストールが成功したら、**[終了]** を選択し、プロビジョニング エージェント パッケージ インストーラーも閉じます。

### 4. オンプレミスの ECMA アプリを構成する

1. ポータルに戻り、**[オンプレミス接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択します。

    [Image: エージェントを選択して割り当てる方法を示すスクリーンショット。]
2. このブラウザー ウィンドウを開いたままにして、構成ウィザードを使用して構成の次の手順を完了します。

### 5.Microsoft Entra ECMA コネクタ ホストの証明書を構成する

1. プロビジョニング エージェントがインストールされている Windows Server で、スタート メニューから **Microsoft ECMA2Host 構成ウィザード**を右クリックし、管理者として実行します。 ウィザードで必要な Windows イベント ログを作成するには、Windows 管理者として実行する必要があります。
2. このウィザードを初めて実行する場合は、ECMA Connector Host 構成の開始後に証明書の作成を求められます。 既定のポート **8585** のままにし、**[証明書の生成]** を選択して証明書を生成します。 自動生成された証明書は、信頼ルートの一部として自己署名されます。 証明書の SAN はホスト名と一致します。

    [Image: 設定の構成を示すスクリーンショット。]
3. **[保存]** を選択します。

注意

新しい証明書を生成することを選択した場合は、証明書の有効期限を記録した後、構成ウィザードに戻り、有効期限が切れる前に証明書を生成し直すようにしてください。

### 6. 汎用 SQL コネクタを作成する

このセクションでは、データベースのコネクタ構成を作成します。

#### 6.1 SQL 接続を構成する

汎用 SQL コネクタを作成するには、以下の手順に従ってください。

1. コネクタに対する Microsoft Entra ID の認証のために使用するシークレット トークンを生成します。 これは、アプリケーションごとに最小 12 文字で、一意である必要があります。
2. まだ実行していない場合は、Windows スタート メニューから **Microsoft ECMA2Host 構成ウィザード**を起動します。
3. **[新しいコネクタ]** を選択します。
4. [**プロパティ]** ページで、次の表で指定した値をボックスに入力し、[次へ] を選択します。

    | プロパティ | 値 |
    | --- | --- |
    | 名前 | コネクタに対して選択した名前。これは、環境内のすべてのコネクタで一意である必要があります。 たとえば、SQL データベースが 1 つしかない場合は、`SQL` とします。 |
    | AutoSync タイマー (分) | 120 |
    | シークレット トークン | このコネクタ用に生成したシークレット トークンを入力します。 キーは 12 文字以上である必要があります。 |
    | 拡張 DLL | Generic SQL コネクタの場合、**Microsoft.IAM.Connector.GenericSql.dll** を選択します。 |
5. [**接続**] ページで、次の表で指定した値をボックスに入力し、[次 ] を選択します。

    | プロパティ | 説明 |
    | --- | --- |
    | DSN ファイル | SQL インスタンスに接続するために使用される、前の手順で作成したデータ ソース名ファイル。 |
    | [ユーザー名] | SQL インスタンスのテーブルを更新する権限を持つアカウントのユーザー名。 ターゲット データベースが SQL Server であり、Windows 認証を使用している場合は、ユーザー名は、スタンドアロン サーバーの場合は hostname\sqladminaccount、ドメイン メンバー サーバーの場合は domain\sqladminaccount の形式にする必要があります。 他のデータベースの場合、ユーザー名はデータベース内のローカル アカウントになります。 |
    | Password | 指定したユーザー名のパスワード。 |
    | DN is Anchor (DN はアンカー) | お使いの環境でこれらの設定が必要であるとわかっている場合を除いて、 **[DN is Anchor](DN はアンカー)** および **[エクスポートの種類: オブジェクトの置換]** チェックボックスを選択しないでください。 |

#### 6.2 データベースからスキーマを取得する

資格情報を提供すると、ECMA コネクタ ホストはデータベースのスキーマを取得する準備が整います。 SQL 接続の構成を続けます。

1. **[スキーマ 1]** ページで、オブジェクトの種類の一覧を指定します。 このサンプルでは、オブジェクトの種類は `User` の 1 つです。 画像の下にある表に指定される値をボックスに入力し、[**次へ**] を選択します。

    [Image: [スキーマ 1] ページを示すスクリーンショット。]

    | プロパティ | 値 |
    | --- | --- |
    | オブジェクトの種類の検出方法 | 固定値 |
    | 固定値のリスト/テーブル/ビュー/SP | ユーザー |
2. **[次へ]** を選択すると、`User` オブジェクトの種類を構成するための次のページが自動的に表示されます。 [**スキーマ 2**] ページで、データベースでのユーザーの表示方法を指定します。 このサンプルでは、`Employees` という名前の 1 つの SQL テーブルです。 画像の下にある表に指定される値をボックスに入力し、[**次へ**] を選択します。

    [Image: [スキーマ 2] ページを示すスクリーンショット。]

    | プロパティ | 値 |
    | --- | --- |
    | ユーザー: 属性の検出 | テーブル |
    | ユーザー: テーブル/ビュー/SP | データベース内のテーブルの名前 (`Employees` など) |

    注意

    エラーが発生した場合は、データベース構成を調べて、**[接続]** ページで指定したユーザーがデータベースのスキーマへの読み取りアクセス権を持っていることを確認します。
3. **[次へ]** を選ぶと次のページが自動的に表示され、前に指定したテーブル (この例では `Employees` テーブル) で、ユーザーの `Anchor` および `DN` として使う列を選択できます。 これらの列には、データベース内で一意の識別子が含まれます。 同じ列でも異なる列でもかまいませんが、このデータベースに既に存在する行で、これらの列の値が一意であることを確認してください。 **[スキーマ 3]** ページでは、画像の下にある表に指定される値をボックスに入力し、 **[次へ]** を選択します。

    [Image: [スキーマ 3] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | [:User] に [アンカー] を選択します | アンカーとして使うデータベース テーブルの列 (`User:ContosoLogin` など) |
    | ユーザーの DN 属性を選択してください | DN 属性として使うデータベースの列 (`AzureID` など) |
4. **[次へ]** を選択すると、`Employee` テーブルの各列のデータ型と、コネクタがそれらをインポート、またはエクスポートする必要があるかどうかを確認するための次のページが自動的に表示されます。 **[スキーマ 4]** ページでは、既定値のままにし、 **[次へ]** を選択します。

    [Image: [スキーマ 4] ページを示すスクリーンショット。]
5. **[グローバル]** ページで、ボックスに入力し、 **[次へ]** を選択します。 個々のボックスのガイダンスについては、画像の下にある表を参照してください。

    [Image: [グローバル] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | Delta Strategy (デルタ戦略) | IBM DB2 の場合は、`None` を選びます |
    | ウォーター マーク クエリ | IBM DB2 の場合は、「`SELECT CURRENT TIMESTAMP FROM SYSIBM.SYSDUMMY1;`」と入力します |
    | データ ソースの日付と時刻の形式 | SQL Server の場合は `yyyy-MM-dd HH:mm:ss`、IBM DB2 の場合は `YYYY-MM-DD` |
6. **[パーティション]** ページで **[次へ]** を選択します。

    [Image: [パーティション] ページを示すスクリーンショット。]

#### 6.3 実行プロファイルを構成する

次に、**エクスポート**と**完全インポート**の実行プロファイルを構成します。 **エクスポート**実行プロファイルは、ECMA コネクタ ホストが Azure AD からデータベースに変更を送信し、レコードの挿入、更新、削除を行う必要がある場合に使用されます。 **完全インポート**実行プロファイルは、ECMA コネクタ ホスト サービスの開始時に、データベースの現在のコンテンツを読み取るために使用されます。 このサンプルでは、ECMA コネクタ ホストが必要な SQL ステートメントを生成するように、両方の実行プロファイルでテーブル メソッドを使用します。

SQL 接続の構成を続けます。

1. **[プロファイルの実行]** ページで **[エクスポート]** チェックボックスを選択したままにします。 **[フル インポート]** チェックボックスを選択して、 **[次へ]** を選択します。

    [Image: [実行プロファイル] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | エクスポート | データを SQL にエクスポートする実行プロファイル。 この実行プロファイルは必須です。 |
    | フル インポート | 前に指定した SQL ソースからすべてのデータをインポートする実行プロファイル。 |
    | 差分インポート | 最後のフルまたは差分インポート以降の SQL からの変更のみをインポートする実行プロファイル。 |
2. **[次へ]** を選択すると、**[エクスポート]** 実行プロファイルのメソッドを構成するための次のページが自動的に表示されます。 **[エクスポート]** ページで、ボックスに入力し、 **[次へ]** を選択します。 個々のボックスのガイダンスについては、画像の下にある表を参照してください。

    [Image: [エクスポート] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | 操作方法 | テーブル |
    | テーブル/ビュー/SP | [スキーマ 2] タブで構成されているのと同じテーブル (`Employees` など) |
3. **[フル インポート]** ページで、ボックスに入力し、 **[次へ]** を選択します。 個々のボックスのガイダンスについては、画像の下にある表を参照してください。

    [Image: [フル インポート] ページを示すスクリーンショット。]

    | プロパティ | 説明 |
    | --- | --- |
    | 操作方法 | テーブル |
    | テーブル/ビュー/SP | [スキーマ 2] タブで構成されているのと同じテーブル (`Employees` など) |

#### 6.4 Microsoft Entra ID で属性がどのように表示されるかを構成する

SQL 接続設定の最後の手順で、Microsoft Entra ID で属性がどのように表示されるかを構成します。

1. **[オブジェクトの種類]** ページで、ボックスに入力し、 **[次へ]** を選択します。 個々のボックスのガイダンスについては、画像の下にある表を参照してください。

    - **アンカー**: この属性の値は、ターゲット データベース内のオブジェクトごとに一意である必要があります。 Microsoft Entra プロビジョニング サービスでは、初期サイクル後、この属性を使用して ECMA コネクタ ホストに対してクエリを実行します。 このアンカー値は、先に **[スキーマ 3]** ページで構成したアンカー列と同じにする必要があります。
    - **クエリ属性**: この属性はアンカーと同じである必要があります。
    - **DN**: ほとんどの場合、**Autogenerated** オプションを選択する必要があります。 オフになっている場合は、`CN = anchorValue, Object = objectType` という形式で DN が格納されている Microsoft Entra ID の属性に、DN 属性がマップされるようにします。 アンカーと DN の詳細については、「[アンカー属性と識別名について](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture#about-anchor-attributes-and-distinguished-names)」を参照してください。

    | プロパティ | 説明 |
    | --- | --- |
    | ターゲット オブジェクト | ユーザー |
    | アンカー | [スキーマ 3] タブで構成されている列 (`ContosoLogin` など) |
    | クエリ属性 | アンカーと同じ列 (`ContosoLogin` など) |
    | DN | [スキーマ 3] タブで構成されているのと同じ列 (`ContosoLogin` など) |
    | 自動生成 | オン |
2. ECMA コネクタ ホストにより、ターゲット データベースがサポートする属性が検出されます。 Microsoft Entra ID に公開する属性を選択できます。 プロビジョニングのために、これらの属性を Azure portal で構成できます。 **[属性の選択]** ページで、ドロップダウン リストのすべての属性を 1 つずつ追加します。

**[属性]** ドロップダウン リストには、ターゲット データベースで検出され、先ほどの *[属性の選択]* ページでは選択 "されなかった" 属性が示されます。 関連するすべての属性が追加されたら、**[次へ]** を選択します。

[Image: 属性ドロップダウン リストのスクリーンショット。]

1. **[プロビジョニング解除]** ページの **[フローを無効化]** で **[削除]** を選択します。 前のページで選択した属性を [プロビジョニング解除] ページで選択することはできません。 **[完了]** を選択します。

注意

**[Set attribute value](Set 属性値)**を使用すると、ブール値のみが許可されることに注意してください。

[Image: プロビジョニング解除のページを示すスクリーンショット。]

### 7. ECMA2Host サービスが実行されていることを確認する

1. Microsoft Entra ECMA コネクタ ホストを実行しているサーバーで、**[開始]** を選択します。
2. **「run」** と入力し、ボックスに **「services.msc」** と入力します。
3. **サービス** リストで、**Microsoft ECMA2Host** が確実に存在し、実行中であるようにします。 そうでない場合は、 **[開始]** を選択します。

    [Image: サービスが稼働中であることを示すスクリーンショット。]

新しいデータベース、または空でユーザーがいないデータベースに接続している場合は、次のセクションに進んでください。 それ以外の場合は、次の手順に従って、コネクタがデータベースから既存のユーザーを識別したことを確認してください。

1. 最近サービスを開始し、データベースに多数のユーザー オブジェクトがある場合は、コネクタがデータベースとの接続を確立するまで数分待ってください。

### 8. Azure portal でアプリケーション接続を構成する

1. アプリケーション プロビジョニングを構成していた Web ブラウザー ウィンドウに戻ります。

    注意

    ウィンドウがタイムアウトした場合は、エージェントを再選択する必要があります。

    1. Azure portal にサインインします。
    2. **[エンタープライズ アプリケーション]** の **[On-premises ECMA app](オンプレミス ECMA アプリ)** アプリケーションに移動します。
    3. **[プロビジョニング]** を選択します。
    4. **[作業の開始]** が表示された場合は、モードを **[自動]** に変更し、**[オンプレミス接続]** セクションで、デプロイしたエージェントを選択し、**[エージェントの割り当て]** を選択します。 それ以外の場合は、**[プロビジョニングの編集]** に移動します。
2. **[管理者資格情報]** セクションで、次の URL を入力します。 `{connectorName}` の部分を ECMA コネクタ ホスト上のコネクタの名前 (**SQL** など) に置き換えます。 コネクタ名は大文字と小文字が区別され、ウィザードで構成したのと同じ大文字と小文字の区別にする必要があります。 `localhost` をマシンのホスト名に置き換えることもできます。

    | プロパティ | 値 |
    | --- | --- |
    | テナントの URL | `https://localhost:8585/ecma2host_{connectorName}/scim` |
3. コネクタの作成時に定義した**シークレット トークン**の値を入力します。

    注意

    アプリケーションにエージェントを割り当てたばかりの場合は、登録が完了するまで 10 分間お待ちください。 登録が完了するまで、接続テストは機能しません。 サーバーでプロビジョニング エージェントを再起動してエージェントの登録を強制的に完了すると、登録プロセスを高速化することができます。 サーバーに移動して、Windows 検索バーで**サービス**を検索し、**Microsoft Entra Connect プロビジョニング エージェント サービス**を見つけたら、サービスを右クリックして再起動します。
4. **[接続のテスト]** をクリックし、1 分待ちます。

    [Image: エージェントの割り当てを示すスクリーンショット。]
5. 接続テストが成功し、指定された資格情報が認証されてプロビジョニングが有効になったことが示されたら、**[保存]** を選択します。

    [Image: エージェントのテストを示すスクリーンショット。]

### 9. 属性マッピングを構成する

次に、Microsoft Entra ID のユーザーの表現と、オンプレミス アプリケーションの SQL データベースのユーザーの表現との間で属性をマップする必要があります。

Azure portal を使って、Microsoft Entra ユーザーの属性と、ECMA ホスト構成ウィザードで前に選んだ属性との間の、マッピングを構成します。

1. Microsoft Entra スキーマに、データベースによって必要とされる属性が含まれていることを確認します。 ユーザーに `uidNumber` などの属性があることがデータベースによって要求され、その属性がユーザーの Microsoft Entra スキーマにまだ含まれていない場合は、[ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping)を使用して、その属性を拡張機能として追加する必要があります。
2. Microsoft Entra 管理センターの **[エンタープライズ アプリケーション]** で、**[オンプレミス ECMA アプリ]** アプリケーションを選んでから、**[プロビジョニング]** ページを選びます。
3. **[プロビジョニングの編集]** を選択し、10 秒待ちます。
4. **[マッピング]** を展開し、**[Microsoft Entra ID ユーザーをプロビジョニングする]** マッピングを選びます。 このアプリケーションの属性マッピングを初めて構成する場合、これがプレースホルダーとして存在する唯一のマッピングになります。

    [Image: ユーザーのプロビジョニングを示すスクリーンショット。]
5. データベースのスキーマが Microsoft Entra ID で使用可能であることを確認するには、**[詳細オプションの表示]** チェック ボックスをオンにし、**[ScimOnPremises の属性リストの編集]** を選択します。 構成ウィザードで選択したすべての属性が一覧表示されていることを確認します。 そうでない場合は、スキーマが更新されるまで数分待ってから、ページを再読み込みします。 属性が一覧表示されたら、このページを閉じてマッピング一覧に戻ります。
6. ここで、**userPrincipalName** PLACEHOLDER のマッピングをクリックします。 このマッピングは、オンプレミス プロビジョニングを初めて構成するときに既定で追加されます。

[Image: プレースホルダーのスクリーンショット。] 属性の値を次のように変更します。

| マッピングの種類 | ソース属性 | ターゲット属性 |
| --- | --- | --- |
| 直接 | userPrincipalName | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:ContosoLogin |

[Image: 値の変更のスクリーンショット。]

1. ここで **[新しいマッピングの追加]** を選択し、マッピングごとに次の手順を繰り返します。

    [Image: 新しいマッピングの追加を示すスクリーンショット。]
2. 次の表のマッピングごとにソース属性とターゲット属性を指定します。

    [Image: マッピングの保存を示すスクリーンショット。]

    | マッピングの種類 | ソース属性 | ターゲット属性 |
    | --- | --- | --- |
    | 直接 | userPrincipalName | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:ContosoLogin |
    | 直接 | objectId | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:AzureID |
    | 直接 | メール | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:Email |
    | 直接 | givenName | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:FirstName |
    | 直接 | surname | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:LastName |
    | 直接 | mailNickname | urn:ietf:params:scim:schemas:extension:ECMA2Host:2.0:User:textID |
3. マッピングをすべて追加したら、**[保存]** を選択します。

### 10. アプリケーションにユーザーを割り当てる

これで Microsoft Entra ECMA コネクタ ホストが Microsoft Entra ID と通信するようになり、属性マッピングが構成されたので、プロビジョニングのスコープに含めるユーザーの構成に進むことができます。

重要

ハイブリッド ID 管理者ロールを使用してサインインした場合は、少なくともこのセクションのアプリケーション管理者ロールを持つアカウントでサインアウトしてサインインする必要があります。 ハイブリッド ID の管理者の役割には、ユーザーをアプリケーションに割り当てるためのアクセス許可がありません。

SQL データベースに既存のユーザーが存在する場合は、それらの既存のユーザー向けのアプリケーション ロールの割り当てを作成する必要があります。 アプリケーション ロールの割り当てを一括で作成する方法について詳しくは、[Microsoft Entra ID でのアプリケーションの既存ユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users)に関する記事をご覧ください。

それ以外の場合、アプリケーションの現在のユーザーが存在しなければ、アプリケーションがプロビジョニングされるテスト ユーザーを Microsoft Entra から選択します。

1. データベース スキーマの必須属性にマップされるすべてのプロパティをユーザーが持っていることを確認します。
2. Azure portal で、 **[エンタープライズ アプリケーション]** を選択します。
3. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
4. 左側のウィンドウの **[管理]** で、 **[ユーザーとグループ]** を選択します。
5. **[Add user/group](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/ユーザーまたはグループの追加)** を選択します。

    [Image: ユーザーの追加を示すスクリーンショット。]
6. **[ユーザー]** で **[選択なし]** を選択します。

    [Image: [選択なし] を示すスクリーンショット。]
7. 右側からユーザーを選択し、 **[選択]** ボタンを選択します。

    [Image: [ユーザーの選択] を示すスクリーンショット。]
8. **[割り当て]** を選択します。

    [Image: ユーザーの割り当てを示すスクリーンショット。]

### 11. プロビジョニングをテストする

属性がマップされ、ユーザーが割り当てられたので、ユーザーの 1 人でオンデマンド プロビジョニングをテストできます。

1. Azure portal で、 **[エンタープライズ アプリケーション]** を選択します。
2. **[オンプレミスの ECMA アプリ]** アプリケーションを選択します。
3. 左側で **プロビジョニング** を選択します。
4. **[Provision on demand] (オンデマンドでプロビジョニングする)** を選択します。
5. テスト ユーザーのものを検索し、 **[プロビジョニング]** を選択します。

    [Image: プロビジョニングのテストを示すスクリーンショット。]
6. 数秒後に、**ターゲット システムでユーザーが正常に作成されました**というメッセージが表示され、ユーザー属性の一覧が表示されます。

### 12. ユーザーのプロビジョニングを開始する

1. オンデマンド プロビジョニングが成功したら、プロビジョニングの構成ページに戻ります。 スコープが割り当てられたユーザーとグループのみに確実に設定されているようにし、プロビジョニングを [**オン]** にして、 **[保存]** を選択します。

    [Image: プロビジョニングの開始を示すスクリーンショット。]
2. プロビジョニングが開始されるまで数分待機します。 最大 40 分かかる場合があります。 プロビジョニング ジョブが完了した後、テストが終了している場合は、次のセクションで説明されているように、プロビジョニングの状態を **[オフ]** に変更し、**[保存]** を選択できます。 これにより、プロビジョニング サービスは今後実行されなくなります。

### プロビジョニング エラーのトラブルシューティング

エラーが表示された場合は、**[プロビジョニング ログの表示]** を選択します。 [状態] が **[失敗]** になっている行をログで確認し、その行を選択します。

エラー メッセージが**ユーザーを作成できませんでした**である場合は、データベース スキーマの要件に照らして表示される属性を確認します。

詳細については、**[トラブルシューティングと推奨事項]** タブに移動します。ODBC ドライバーがメッセージを返した場合は、ここに表示される場合があります。 たとえば、メッセージ `ERROR [23000] [Microsoft][ODBC SQL Server Driver][SQL Server]Cannot insert the value NULL into column 'FirstName', table 'CONTOSO.dbo.Employees'; column does not allow nulls.` は ODBC ドライバーのエラーです。 この場合、`column does not allow nulls` は、データベース内の `FirstName` 列は必須ですが、プロビジョニングされるユーザーに `givenName` 属性がないため、ユーザーをプロビジョニングできなかったことを示している可能性があります。

### ユーザーが正常にプロビジョニングされたことを確認する

待機した後、SQL データベースを確認して、ユーザーがプロビジョニングされているのを確認します。

[Image: ユーザーがプロビジョニングされていることを確認するスクリーンショット。]

### Azure BLOB ストレージ アカウントにデータを取得/アップロードする方法については、

SQL Server を使用している場合は、次の SQL スクリプトを使用して、サンプル データベースを作成できます。

```SQL
---Creating the Database---------
Create Database CONTOSO
Go
-------Using the Database-----------
Use [CONTOSO]
Go
-------------------------------------

/****** Object:  Table [dbo].[Employees]    Script Date: 1/6/2020 7:18:19 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[Employees](
	[ContosoLogin] [nvarchar](128) NULL,
	[FirstName] [nvarchar](50) NOT NULL,
	[LastName] [nvarchar](50) NOT NULL,
	[Email] [nvarchar](128) NULL,
	[InternalGUID] [uniqueidentifier] NULL,
	[AzureID] [uniqueidentifier] NULL,
	[textID] [nvarchar](128) NULL
) ON [PRIMARY]
GO

ALTER TABLE [dbo].[Employees] ADD  CONSTRAINT [DF_Employees_InternalGUID]  DEFAULT (newid()) FOR [InternalGUID]
GO

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-workday-to-active-directory"} -->
## Workday からプロビジョニングされた、Workday での管理対象であるオンプレミスの Active Directory ユーザーを管理します。

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-workday-to-active-directory
- Summary: この記事は、Workday を使用してユーザーとグループを AD にプロビジョニングする方法に関するチュートリアルです。

**シナリオ：** シナリオ: Workday からプロビジョニングされ、Workday で管理されているオンプレミスの Active Directory ユーザーを管理します。

### 概要

[Microsoft Entra ユーザー プロビジョニング サービス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)は、ユーザー アカウントをプロビジョニングするために [Workday Human Resources API](https://community.workday.com/sites/default/files/file-hosting/productionapi/Human_Resources/v21.1/Get_Workers.html) と統合されます。 Microsoft Entra のユーザー プロビジョニング サービスでサポートされている Workday ユーザー プロビジョニング ワークフローは、次の人事管理および ID ライフサイクル管理シナリオを自動化します。

- **新しい従業員の雇用** - 新しい従業員が Workday に追加されると、Active Directory、Microsoft Entra ID、および必要に応じて Microsoft 365 および [Microsoft Entra ID でサポートされているその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)にユーザー アカウントが自動的に作成され、IT が管理する連絡先情報が Workday に書き戻されます。
- **従業員属性とプロファイルの更新** - Workday で従業員レコード (名前、タイトル、マネージャーなど) が更新されると、ユーザー アカウントは Active Directory、Microsoft Entra ID、および必要に応じて Microsoft 365 および [Microsoft Entra ID でサポートされるその他の SaaS アプリケーションで](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)自動的に更新されます。
- **従業員の退職** - Workday で従業員が退職すると、Active Directory、Microsoft Entra ID、および必要に応じて Microsoft 365 および [Microsoft Entra ID でサポートされているその他の SaaS アプリケーションで](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)、ユーザー アカウントが自動的に無効になります。
- **従業員の再雇用** - Workday で従業員が再雇用されると、古いアカウントを Active Directory、Microsoft Entra ID、および必要に応じて Microsoft 365 および [Microsoft Entra ID でサポートされるその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)に自動的に再アクティブ化または再プロビジョニングできます (ユーザー設定に応じて)。

#### 新着情報

このセクションでは、最新の Workday 統合の機能強化について説明します。 包括的な更新プログラム、計画された変更、アーカイブの一覧については、「[Microsoft Entra ID の新機能](https://learn.microsoft.com/ja-jp/entra/fundamentals/whats-new)」を参照してください。

- **2020 年 10 月 - Workday のオンデマンド プロビジョニングが有効になりました。**[オンデマンド プロビジョニングを](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provision-on-demand)使用すると、Workday で特定のユーザー プロファイルのエンド ツー エンド プロビジョニングをテストして、属性マッピングと式ロジックを確認できるようになりました。
- **2020 年 5 月 - Workday に電話番号を書き戻す機能:** メールとユーザー名に加えて、Microsoft Entra ID から Workday に職場の電話番号と携帯電話番号を書き戻すようになりました。 詳細については、 [ライトバック アプリのチュートリアル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-writeback-tutorial)を参照してください。
- **2020 年 4 月 - Workday Web Services (WWS) API の最新バージョンのサポート:** Workday では、3 月と 9 月に年 2 回、ビジネス目標の達成と従業員の需要の変化に役立つ機能豊富な更新プログラムを提供しています。 Workday が提供する新機能を活用していただくため、使用する WWS API バージョンを接続 URL で直接指定できます。 Workday API バージョンを指定する方法の詳細については、 Workday 接続の構成に関するセクションを参照してください。

#### このユーザー プロビジョニング ソリューションは誰にとって最適ですか？

この Workday ユーザー プロビジョニング ソリューションは、次のお客様に最適です。

- Workday ユーザー プロビジョニング用に事前に構築されたクラウドベースのソリューションを求めている組織
- Workday から Active Directory、または Microsoft Entra ID への直接ユーザー プロビジョニングを必要とする組織
- Workday HCM モジュールから取得したデータを使用してユーザーをプロビジョニングする必要がある組織 ( [Get_Workers](https://community.workday.com/sites/default/files/file-hosting/productionapi/Human_Resources/v21.1/Get_Workers.html)を参照)
- Workday HCM モジュールで検出された変更のみに基づき、ユーザーを追加、移動、削除する必要がある組織は、1つ以上の Active Directory フォレスト、ドメイン、OUに同期を行います。([Get_Workers](https://community.workday.com/sites/default/files/file-hosting/productionapi/Human_Resources/v21.1/Get_Workers.html)を参照)
- 電子メールに Microsoft 365 を使用している組織

### ソリューションのアーキテクチャ

このセクションでは、一般的なハイブリッド環境に向けた、エンド ツー エンドのユーザー プロビジョニング ソリューションのアーキテクチャについて説明します。 2 つの関連するフローがあります。

- **権限のある HR データ フロー – Workday からオンプレミス Active Directory へ:** このフローでは、新規採用、転送、退職などの worker イベントが最初にクラウド Workday HR テナントで発生し、次にイベント データが Microsoft Entra ID とプロビジョニング エージェントを介してオンプレミスの Active Directory に流れます。 イベントによっては、AD での作成/更新/有効化/無効化の操作に至る可能性があります。
- **ライトバック フロー – オンプレミスの Active Directory から Workday へ:** Active Directory でアカウントの作成が完了すると、Microsoft Entra Connect を介して Microsoft Entra ID と同期され、メール、ユーザー名、電話番号などの情報を Workday に書き戻すことができます。

[Image: 概要の概念図。]

#### エンド ツー エンドのユーザー データ フロー

1. 人事チームは、Workday HCM で社員のトランザクション (参加者/異動者/休暇者または新規雇用/移動/退職) を実行します
2. Microsoft Entra プロビジョニング サービスは、Workday HR からの、スケジュールされた ID の同期を実行し、オンプレミスの Active Directory との同期のために処理する必要がある変更を識別します。
3. Microsoft Entra プロビジョニング サービスは、AD アカウントの作成/更新/有効化/無効化の操作を含む要求ペイロードを使用して、オンプレミスの Microsoft Entra Connect プロビジョニング エージェントを呼び出します。
4. Microsoft Entra Connect プロビジョニング エージェントは、サービス アカウントを使用して AD アカウントのデータを追加/更新します。
5. Microsoft Entra Connect (AD の同期エンジン) は、デルタ同期を実行して AD 内の更新をプルします。
6. Active Directory の更新は、Microsoft Entra ID と同期されます。
7. [Workday Writeback](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-writeback-tutorial) アプリが構成されている場合、電子メール、ユーザー名、電話番号などの属性が Workday に書き戻されます。

### 展開計画の策定

Workday から Active Directory へのユーザー プロビジョニングを構成するには、次のようなさまざまな側面をカバーする膨大な計画が必要です。

- Microsoft Entra Connect プロビジョニング エージェントの設定
- デプロイする Workday から AD へのユーザー プロビジョニング アプリの数
- 一致する正しい識別子、属性マッピング、変換、スコープ フィルターの選択

包括的なガイドラインと推奨されるベスト プラクティスについては、 [クラウド人事デプロイ計画](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision) を参照してください。

### Workday の統合システム ユーザーの構成

すべての Workday プロビジョニング コネクタに共通する要件は、Workday Human Resources API に接続するために、Workday 統合システム ユーザーの資格情報を必要とすることです。 このセクションでは、Workday で統合システムのユーザーを作成する方法について説明します。次のセクションがあります。

- 統合システム・ユーザーの作成
- 統合セキュリティ グループの作成
- ドメイン セキュリティ ポリシーのアクセス許可の構成
- ビジネス プロセス セキュリティ ポリシーのアクセス許可の構成
- セキュリティ ポリシーの変更のアクティブ化

注

この手順を省略し、代わりに Workday 管理者アカウントをシステム統合アカウントとして使用することもできます。 これはデモでは問題なく動作するかもしれませんが、本番環境での展開にはお勧めできません。

#### 統合システム ユーザーの作成

**統合システム ユーザーを作成するには:**

1. 管理者アカウントを使用して Workday テナントにサインインします。 **Workday アプリケーション**で、検索ボックスに「ユーザーの作成」と入力し、[**統合システム ユーザーの作成**] をクリックします。

[Image: ユーザーの作成のスクリーンショット。]
2. 新しい **統合システム・ユーザー** のユーザー名とパスワードを指定して、「統合システム・ユーザーの作成」タスクを完了します。

    - [ **次のサインイン時に新しいパスワードを要求する** ] オプションはオフのままにします。このユーザーはプログラムでログオンしているためです。
    - ユーザーのセッションが途中でタイムアウトするのを防ぐ、セッション **タイムアウト分** の既定値は 0 のままにします。
    - 統合システムのパスワードを持つユーザーが Workday にログインできないようにするセキュリティレイヤーが追加されているため、[ **UI セッションを許可しない** ] オプションを選択します。

[Image: 統合システム ユーザーの作成のスクリーンショット。]

#### 統合セキュリティ グループの作成

この手順では、Workday 内に、制約のない、または制約付きの統合システム セキュリティ グループを作成し、このグループに、前の手順で作成した統合システム ユーザーを割り当てます。

**セキュリティ グループを作成するには:**

1. 検索ボックスに「セキュリティ グループの作成」と入力し、[ **セキュリティ グループの作成**] をクリックします。

[Image: 検索ボックスに入力された]
2. **[セキュリティ グループの作成**] タスクを完了します。

    - Workday のセキュリティ グループには次の 2 種類があります。

        - **制約なし：** セキュリティ グループのすべてのメンバーは、セキュリティ グループによって保護されたデータインスタンスすべてにアクセスできます。
        - **制約：** すべてのセキュリティ グループ メンバーは、セキュリティ グループがアクセスできるデータ インスタンス (行) のサブセットにコンテキスト アクセスできます。
    - 統合に適したセキュリティ グループの種類を選択するには、Workday 統合パートナーに確認してください。
    - グループの種類がわかったら、[テナントされたセキュリティ グループの種類] ドロップダウンから [**統合システム セキュリティ グループ (制約なし)]** または **[統合システム セキュリティ グループ (制約あり)]** を選択します。

[Image: CreateSecurity グループのスクリーンショット。]
3. セキュリティ グループの作成が成功した後、セキュリティ グループにメンバーを割り当てることができるページが表示されます。 前の手順で作成した新しい統合システム ユーザーをこのセキュリティ グループに追加します。 "制約付き" セキュリティ グループを使用する場合は、適切な組織の範囲を選択する必要があります。

[Image: [セキュリティ グループの編集] のスクリーンショット。]

#### ドメイン セキュリティ ポリシーのアクセス許可の構成

この手順では、セキュリティ グループに、社員データについての "ドメイン セキュリティ" ポリシーのアクセス許可を付与します。

**ドメイン セキュリティ ポリシーのアクセス許可を構成するには:**

1. 検索ボックスに **「セキュリティ グループのメンバーシップとアクセス」** と入力し、レポート リンクをクリックします。

[Image: Search セキュリティ グループ メンバーシップのスクリーンショット。]
2. 前の手順で作成したセキュリティ グループを検索して選択します。

[Image: [セキュリティ グループの選択] のスクリーンショット。]
3. グループ名の横にある省略記号 (`...`) をクリックし、メニューの [**セキュリティ グループ] &gt; [セキュリティ グループのドメインアクセス許可の維持**] を選択します

[Image: [ドメインアクセス権の維持]のスクリーンショット。]
4. [**統合のアクセス許可]** で、**Put アクセスを許可するドメイン セキュリティ ポリシー**の一覧に次のドメインを追加します

    - *外部アカウントの設定*
    - *ワーカー データ: パブリック ワーカー レポート*
    - *個人データ: 職場の連絡先情報* (Microsoft Entra ID から Workday に連絡先データを書き戻す場合に必要)
    - *Workday アカウント* (Microsoft Entra ID から Workday にユーザー名/UPN を書き戻す場合に必要)
5. [**統合のアクセス許可]** で、アクセスを許可する**ドメイン セキュリティ ポリシー**の一覧に次のドメインを追加します

    - *ワーカー データ: 労働者*
    - *ワーカーデータ: すべての役職*
    - *ワーカー データ: 現在のスタッフ情報*
    - *労働者データ: 労働者プロフィールの役職*
    - *ワーカーデータ: 有資格ワーカー* (省略可能 - プロビジョニングのためにワーカーの資格データを取得する場合に追加)
    - *Worker データ: スキルとエクスペリエンス* (省略可能 - プロビジョニング用の worker スキル データを取得するためにこれを追加)
6. 以上の手順が完了すると、次のようなアクセス許可画面が表示されます。

[Image: すべてのドメインセキュリティのアクセス許可のスクリーンショット。]
7. 次の画面で [ **OK] を** クリックし **、[完了]** をクリックして構成を完了します。

#### ビジネス プロセス セキュリティ ポリシーのアクセス許可の構成

この手順では、セキュリティ グループに、社員データについての "ビジネス プロセス セキュリティ" ポリシーのアクセス許可を付与します。

注

この手順は、Workday Writeback アプリのコネクタを設定するためにのみ必要です。

**ビジネス プロセス セキュリティ ポリシーのアクセス許可を構成するには:**

1. 検索ボックスに **「業務プロセス ポリシー** 」と入力し、[ **ビジネス プロセス セキュリティ ポリシーの編集** ] タスクのリンクをクリックします。

[Image: 検索ボックスに [ビジネス プロセス ポリシー] と [ビジネス プロセス セキュリティ ポリシーの編集 - タスク] が選択されていることを示すスクリーンショット。]
2. [ **業務プロセスの種類** ] ボックスで、[ *連絡先* ] を検索し、[ **Work Contact Change** Business Process] を選択し、[OK] をクリック **します**。

[Image: [ビジネス プロセス のセキュリティ ポリシーの編集] ページと、[ビジネス プロセスの種類] メニューで選択された [Work Contact Change](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/勤務先の連絡先の変更) を示すスクリーンショット。]
3. [ **ビジネス プロセス セキュリティ ポリシーの編集** ] ページで、[ **仕事用連絡先情報の変更 (Web サービス)]** セクションまでスクロールします。
4. 新しい統合システム セキュリティ グループを選択し、Web サービス要求を開始できるセキュリティ グループの一覧に追加します。

[Image: ビジネス プロセス セキュリティ ポリシーのスクリーンショット。]
5. **[完了]**をクリックします。

#### セキュリティ ポリシーの変更のアクティブ化

**セキュリティ ポリシーの変更をアクティブにするには:**

1. 検索ボックスに「アクティブ化」と入力し、[保留中の **セキュリティ ポリシーの変更をアクティブ化**する] リンクをクリックします。

[Image: アクティベートのスクリーンショット。]
2. 監査目的でコメントを入力して、[保留中のセキュリティ ポリシー変更のアクティブ化] タスクを開始し、[OK] をクリック **します**。
3. 次の画面で[ **確認**]チェックボックスをオンにしてタスクを完了し、[ **OK]**をクリックします。

[Image: [保留中のセキュリティのアクティブ化] のスクリーンショット。]

### プロビジョニング エージェントのインストールの前提条件

次のセクションに進む前に [、プロビジョニング エージェントのインストールの前提条件](https://learn.microsoft.com/ja-jp/azure/active-directory/cloud-sync/how-to-prerequisites) を確認します。

### Workday から Active Directory へのユーザー プロビジョニングの構成

このセクションでは、Workday から、統合の範囲内にある各 Active Directory ドメインへのユーザー アカウントのプロビジョニングの手順について説明します。

- プロビジョニング コネクタ アプリを追加し、プロビジョニング エージェントをダウンロードする
- オンプレミスのプロビジョニング エージェントをインストールして構成する
- Workday と Active Directory への接続を構成する
- 属性マッピングの構成
- ユーザー プロビジョニングを有効にして起動する

#### パート 1: プロビジョニング コネクタ アプリを追加し、プロビジョニング エージェントをダウンロードする

**Workday から Active Directory へのプロビジョニングを構成するには:**

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**エンタープライズ アプリ**&gt;**新しいアプリケーション**に移動します。
3. **Workday から Active Directory へのユーザー プロビジョニングを**検索し、ギャラリーからそのアプリを追加します。
4. アプリが追加され、アプリの詳細画面が表示されたら、[ **プロビジョニング**] を選択します。
5. **[プロビジョニング** **モード**] を **[自動**] に変更します。
6. 表示された情報バナーをクリックして、プロビジョニング エージェントをダウンロードします。

[Image: エージェントのダウンロードのスクリーンショット。]

#### パート 2: オンプレミス プロビジョニング エージェントのインストールと構成

オンプレミスの Active Directory にプロビジョニングするには、目的の Active Directory ドメインへのネットワーク アクセスを備えたドメイン参加済みのサーバーに、プロビジョニング エージェントがインストールされている必要があります。

ダウンロードしたエージェント インストーラーをサーバー ホストに転送し、「[**エージェントのインストール**」セクションに](https://learn.microsoft.com/ja-jp/azure/active-directory/cloud-sync/how-to-install)記載されている手順に従ってエージェントの構成を完了します。

#### パート 3: プロビジョニング アプリで Workday と Active Directory への接続を構成する

この手順では、Workday および Active Directory との接続を確立します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **パート 1** で作成した &gt;&gt; Workday to Active Directory ユーザー プロビジョニング アプリを参照します。
3. 次のように、[ **管理者資格情報]** セクションに入力します。

    - **Workday ユーザー名** – テナント ドメイン名が追加された Workday 統合システム アカウントのユーザー名を入力します。 次のようになります: **username@tenant\_name**
    - **Workday パスワード –** Workday 統合システム アカウントのパスワードを入力します
    - **Workday Web Services API URL –** テナントの Workday Web サービス エンドポイントの URL を入力します。 URL によって、コネクタで使用される Workday Web Services API のバージョンが決まります。

        | URL 形式 | 使用される WWS API のバージョン | XPATH の変更が必要 |
        | --- | --- | --- |
        | https://####.workday.com/ccx/service/tenantName | v21.1 | いいえ |
        | https://####.workday.com/ccx/service/tenantName/Human\_Resources | v21.1 | いいえ |
        | https://####.workday.com/ccx/service/tenantName/Human\_Resources/v##.# | v##.# | はい |

        注

        URL にバージョン情報が指定されていない場合、アプリでは Workday Web Services (WWS) v21.1 が使用され、アプリに付属している既定の XPATH API 式の変更は必要ありません。 特定の WWS API バージョンを使用するには、URL の中にバージョン番号を指定します  例: `https://wd3-impl-services1.workday.com/ccx/service/contoso4/Human_Resources/v34.0` WWS API v30.0 以降を使用している場合は、プロビジョニング ジョブを有効にする前に、[&gt;] セクションと [&gt;] セクションを参照する Workday の属性リストの編集で **XPATH API 式**を更新してください。
    - **Active Directory フォレスト -** エージェントに登録されている Active Directory ドメインの "名前" です。 ドロップダウンを使用して、プロビジョニングのターゲット ドメインを選択します。 通常、この値は次のような文字列です: *contoso.com*
    - **Active Directory コンテナー -** エージェントが既定でユーザー アカウントを作成するコンテナー DN を入力します。 例: *OU=Standard Users,OU=Users,DC=contoso,DC=test*

        注

        この設定は、 *parentDistinguishedName* 属性が属性マッピングで構成されていない場合にのみ、ユーザー アカウントの作成で有効になります。 この設定は、ユーザーの検索や更新の操作には使用されません。 ドメインのサブツリー全体が、検索操作の範囲内になります。
    - **通知メール –** メール アドレスを入力し、[失敗した場合にメールを送信する] チェック ボックスをオンにします。

        注

        プロビジョニング ジョブが [検疫](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-quarantine-status) 状態になった場合、Microsoft Entra プロビジョニング サービスは電子メール通知を送信します。
    - [ **テスト接続** ] ボタンをクリックします。 接続テストが成功した場合は、上部にある **[保存** ] ボタンをクリックします。 失敗する場合は、エージェントのセットアップで構成された Workday 資格情報と AD 資格情報が有効であることを再確認します。
    - 資格情報が正常に保存されると、[**マッピング**] セクションに既定のマッピングの **[Synchronize Workday Workers to On Premises Active Directory]\(Workday Workers をオンプレミス Active Directory に同期**する\) が表示されます

#### パート 4:属性マッピングの構成

このセクションでは、ユーザー データが Workday から Active Directory に移動する方法を構成します。

1. [ **マッピング**] の [プロビジョニング] タブで、[ **Workday Worker をオンプレミス Active Directory に同期**する] をクリックします。
2. [ **ソース オブジェクト スコープ]** フィールドでは、属性ベースのフィルターのセットを定義することで、AD へのプロビジョニングのスコープに含める Workday のユーザー セットを選択できます。 既定のスコープは、"Workday のすべてのユーザー" です。 フィルターの例:

    - 例: 1000000 から 2000000 (2000000 を除く) までの Worker ID を持つユーザーにスコープを設定

        - 属性:WorkerID
        - 演算子:REGEX Match
        - 値:(1[0-9][0-9][0-9][0-9][0-9][0-9])
    - 例:臨時社員ではなく、従業員のみ

        - 属性:社員ID
        - 演算子: NULL ではない

    ヒント

    初めてプロビジョニング アプリを構成するときは、属性マッピングと式をテストして検証し、目的の結果が得られていることを確認する必要があります。 Microsoft では、[ソース オブジェクト スコープ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts)と**オンデマンド プロビジョニング**で[スコープ フィルターを](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provision-on-demand)使用して、Workday のいくつかのテスト ユーザーとマッピングをテストすることをお勧めします。 マッピングが機能していることを確認したら、フィルターを削除するか、徐々に拡張してより多くのユーザーを含めることができます。

注意事項

プロビジョニング エンジンの既定の動作では、スコープ外に出るユーザーが無効化または削除されます。 これはご使用の Workday と AD の統合には望ましくない場合があります。 この既定の動作をオーバーライドするには、[記事「スコープ外のユーザー アカウントの削除をスキップする](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/skip-out-of-scope-deletions)」を参照してください
3. [ **ターゲット オブジェクト アクション]** フィールドでは、Active Directory で実行されるアクションをグローバルにフィルター処理できます。 **作成** と **更新** が最も一般的です。
4. [ **属性マッピング** ] セクションでは、個々の Workday 属性を Active Directory 属性にマップする方法を定義できます。
5. 既存の属性マッピングをクリックして更新するか、画面の下部にある [ **新しいマッピングの追加** ] をクリックして新しいマッピングを追加します。 個々の属性マッピングは、次のプロパティをサポートしています。

    - **マッピングの種類**

        - **Direct** – Workday 属性の値を AD 属性に書き込みますが、変更はありません。
        - **定数** - 静的な定数文字列値を AD 属性に書き込む
        - **式** – 1 つ以上の Workday 属性に基づいて、AD 属性にカスタム値を書き込みます。 [詳細については、式に関するこの記事を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data)。
    - **ソース属性** - Workday のユーザー属性。 探している属性が存在しない場合は、 Workday ユーザー属性の一覧のカスタマイズを参照してください。
    - **既定値** – 省略可能。 ソース属性に空の値がある場合、マッピングではこの値が代わりに書き込まれます。 最も一般的な構成では、これを空白のままにします。
    - **ターゲット属性** – Active Directory のユーザー属性。
    - **この属性を使用してオブジェクトを照合** します。このマッピングを使用して、Workday と Active Directory の間でユーザーを一意に識別する必要があるかどうか。 この値は、通常、Workday の Worker ID フィールドで設定され、通常は Active Directory の従業員 ID 属性のいずれかにマップされます。
    - **一致する優先順位** – 複数の一致する属性を設定できます。 複数の場合は、このフィールドで定義された順序で評価されます。 1 件でも一致が見つかると、一致する属性の評価はそれ以上行われません。
    - **このマッピングを適用する**

        - **常に** – ユーザー作成アクションと更新アクションの両方にこのマッピングを適用する
        - **作成時のみ** - ユーザー作成アクションにのみこのマッピングを適用する
6. マッピングを保存するには、[Attribute-Mapping] セクションの上部にある [ **保存** ] をクリックします。

[Image: [保存] アクションが選択されている [属性マッピング] ページを示すスクリーンショット。]

##### Workday と Active Directory との間の属性マッピングの例と、一般的に使用される式を次に示します

- *parentDistinguishedName* 属性にマップされる式は、1 つ以上の Workday ソース属性に基づいてユーザーを別の OU にプロビジョニングするために使用されます。 この例では、所在する市区町村に基づいて、異なる OU にユーザーを配置しています。
- Active Directory の *userPrincipalName* 属性は、重複除去関数 [SelectUniqueValue](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#selectuniquevalue) を使用して生成されます。この関数は、ターゲット AD ドメインに生成された値が存在するかどうかをチェックし、一意の場合にのみ設定します。
- [ここに式の記述に関するドキュメントがあります](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data)。 このセクションでは、特殊文字を削除する方法の例についても紹介しています。

| WORKDAY 属性 | ACTIVE DIRECTORY 属性 | ID 一致の有無 | 作成/更新 |
| --- | --- | --- | --- |
| **WorkerID** | 従業員ID | **はい** | 作成時のみ書き込まれる |
| **PreferredNameData** | cn |  | 作成時にのみ書き込まれる |
| **SelectUniqueValue( Join("@", Join("." , [FirstName], [LastName]), "contoso.com"), Join("@", Join(".", Mid([FirstName], 1, 1), [LastName]), "contoso.com"), Join("@", Join(".", Mid([FirstName], 1, 2), [LastName]), "contoso.com"))** | ユーザープリンシパル名 |  | 作成時のみ書き込まれる |
| `Replace(Mid(Replace([UserID], , "([\\/\\\\\\[\\]\\:\\;\\|\\=\\,\\+\\*\\?\\<\\>])", , "", , ), 1, 20), , "(\\.)*$", , "", , )` | sAMAccountName (ユーザーログオン名) |  | 作成時のみ書き込まれる |
| `**Switch([Active], , "0", "真", "1", "偽")**` | アカウントが無効化されました |  | 作成 + 更新 |
| **FirstName** | givenName |  | 作成 + 更新 |
| **LastName** | エスエヌ |  | 作成 + 更新 |
| **PreferredNameData** | 表示名 |  | 作成 + 更新 |
| **会社** | 会社 |  | 作成 + 更新 |
| **監督組織** | 部署 |  | 作成 + 更新 |
| **ManagerReference** | マネージャー |  | 作成 + 更新 |
| **BusinessTitle** | タイトル |  | 作成＋更新 |
| **AddressLineData** | 住所 |  | 作成 + 更新 |
| **自治体** | l |  | 作成 + 更新 |
| **CountryReferenceTwoLetter** | 会社 |  | 作成 + 更新 |
| **CountryReferenceTwoLetter** | c |  | 作成＋更新 |
| **CountryRegionReference** | 聖 |  | 作成 + 更新 |
| **WorkSpaceReference** | 物理配送オフィス名 |  | 作成 + 更新 |
| **PostalCode** | 郵便番号 |  | 作成 + 更新 |
| **主な仕事用電話** | 電話番号 |  | 作成 + 更新 |
| **ファックス** | ファクシミリ電話番号 |  | 作成 + 更新 |
| **モバイル** | モバイル |  | 作成 + 更新 |
| **LocalReference** | 優先言語 |  | 作成 + 更新 |
| **Switch([市区町村], "OU=Default Users,DC=contoso,DC=com", "Dallas", "OU=Dallas,OU=Users,DC=contoso,DC=com", "Austin", "OU=Austin,OU=Users,DC=contoso,DC=com", "Seattle", "OU=Seattle,OU=Users,DC=contoso,DC=com", "London", "OU=London,OU=Users,DC=contoso,DC=com")** | 親ディスティングイッシュド・ネーム |  | 作成 + 更新 |

属性マッピングの構成が完了したら、オンデマンド プロビジョニングを使用して 1 人のユーザーのプロビジョニング [を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provision-on-demand) テストし、 ユーザー プロビジョニング サービスを有効にして起動できます。

### ユーザー プロビジョニングの有効化と起動

Workday プロビジョニング アプリの構成が完了し、オンデマンド プロビジョニングを使用して 1 人のユーザーのプロビジョニング [を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provision-on-demand)確認したら、プロビジョニング サービスを有効にすることができます。

ヒント

既定では、プロビジョニング サービスを有効にすると、スコープ内のすべてのユーザーに対してプロビジョニング操作が開始されます。 マッピングのエラーまたは Workday データの問題がある場合、プロビジョニング ジョブが失敗し、検疫状態になる可能性があります。 これを回避するには、ベスト プラクティスとして、すべてのユーザーの完全同期を起動する前に、**オンデマンド プロビジョニング**を使用して、ソース [オブジェクト スコープ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provision-on-demand) フィルターを構成し、少数のテスト ユーザーで属性マッピングをテストすることをお勧めします。 マッピングが機能し、目的の結果が得られていることを確認したら、フィルターを削除するか、徐々に拡張してより多くのユーザーを含めることができます。

1. [ **プロビジョニング** ] ブレードに移動し、[ **プロビジョニングの開始**] をクリックします。
2. この操作により初期同期が開始されます。これに要する時間は Workday テナントのユーザー数に応じて変わります。 進行状況バーをチェックして、同期サイクルの進行状況を追跡できます。
3. いつでも、Microsoft Entra 管理センターの [ **プロビジョニング** ] タブで、プロビジョニング サービスが実行したアクションを確認します。 プロビジョニング ログには、Workday から読み込まれたユーザーや、その後 Active Directory に追加または更新されたユーザーなど、プロビジョニング サービスによって実行された個々の同期イベントがすべて表示されます。 プロビジョニング ログを確認してプロビジョニング エラーを修正する方法の手順については、トラブルシューティングに関するセクションを参照してください。
4. 初期同期が完了すると、次に示すように、[ **プロビジョニング** ] タブに監査概要レポートが書き込まれます。

[Image: プロビジョニングの進行状況バーのスクリーンショット]

### よくあるご質問 (FAQ)

- **ソリューション機能に関する質問**

    - Workday から新入社員を処理する場合、ソリューションで Active Directory の新しいユーザー アカウントのパスワードはどのように設定されますか?
    - プロビジョニング操作が完了した後の電子メール通知の送信は、ソリューションでサポートされていますか?
    - ソリューションは、Microsoft Entra クラウドまたはプロビジョニング エージェント レイヤーで Workday ユーザー プロファイルをキャッシュしますか?
    - このソリューションでは、ユーザーへのオンプレミス AD グループの割り当てをサポートしていますか?
    - ソリューションで Workday worker プロファイルのクエリと更新に使用される Workday API はどれですか?
    - 2 つの Microsoft Entra テナントで Workday HCM テナントを構成できますか?
    - Workday と Microsoft Entra の統合に関連する機能強化を提案したり、新機能を要求したりするにはどうすればよいですか?
- **プロビジョニング エージェントに関する質問**

    - プロビジョニング エージェントの GA バージョンは何ですか?
    - プロビジョニング エージェントのバージョンを確認する方法
    - Microsoft はプロビジョニング エージェントの更新プログラムを自動的にプッシュしますか?
    - Microsoft Entra Connect を実行している同じサーバーにプロビジョニング エージェントをインストールできますか?
    - 送信 HTTP 通信にプロキシ サーバーを使用するようにプロビジョニング エージェントを構成するにはどうすればよいですか?
    - プロビジョニング エージェントが Microsoft Entra テナントと通信でき、ファイアウォールがエージェントに必要なポートをブロックしないようにするにはどうすればよいですか?
    - プロビジョニング エージェントに関連付けられているドメインを登録解除するにはどうすればよいですか?
    - プロビジョニング エージェントをアンインストールする方法
- **Workday から AD への属性マッピングと構成に関する質問**

    - Workday Provisioning 属性マッピングとスキーマの作業コピーをバックアップまたはエクスポートするにはどうすればよいですか?
    - Workday と Active Directory にカスタム属性があります。 カスタム属性と連携するようにソリューションを構成するにはどうすればよいですか。
    - Workday から Active Directory にユーザーの写真をプロビジョニングできますか?
    - 一般使用に対するユーザーの同意に基づいて Workday の携帯電話番号を同期するにはどうすればよいですか?
    - ユーザーの部署/国/市区町村の属性に基づいて AD の表示名を書式設定し、地域の差異を処理するにはどうすればよいですか?
    - SelectUniqueValue を使用して samAccountName 属性の一意の値を生成するにはどうすればよいですか?
    - 分音記号を含む文字を削除し、通常の英語のアルファベットに変換するにはどうすればよいですか?

#### ソリューションの機能に関する質問

##### Workday の新規採用者を処理するときに、ソリューションは Active Directory の新規ユーザー アカウントのパスワードをどのように設定しますか。

オンプレミス プロビジョニング エージェントで、新しい AD アカウントの作成要求を受け取ると、AD サーバーによって定義されたパスワードの複雑さの要件を満たすように設計された複雑なランダム パスワードが自動的に生成され、それがユーザー オブジェクトに設定されます。 このパスワードはどこにも記録されません。

##### ソリューションは、プロビジョニング操作の完了後にメール通知を送信することをサポートしていますか。

いいえ。プロビジョニング操作の完了後のメール通知送信は、現在のリリースではサポートされていません。

##### ソリューションでは、Microsoft Entra クラウドまたはプロビジョニング エージェント レイヤーに Workday ユーザープロファイルがキャッシュされますか。

いいえ。このソリューションではユーザー プロファイルのキャッシュが保持されません。 Microsoft Entra プロビジョニング サービスは単なるデータ プロセッサとして機能し、Workday からデータを読み取り、ターゲット Active Directory または Microsoft Entra に書き込みます。 ユーザーのプライバシーとデータ保持に関する詳細については、「 個人データの管理 」セクションを参照してください。

##### ソリューションは、オンプレミスの AD グループをユーザーに割り当てることをサポートしていますか。

この機能は現在サポートされていません。 推奨される回避策は、Microsoft Graph API エンドポイントにクエリを実行して [ログ データをプロビジョニング](https://learn.microsoft.com/ja-jp/graph/api/resources/azure-ad-auditlog-overview) し、グループの割り当てなどのシナリオをトリガーするために使用する PowerShell スクリプトをデプロイすることです。 この PowerShell スクリプトは、タスク スケジューラにアタッチして、プロビジョニング エージェントを実行している同じボックスにデプロイできます。

##### Workday の従業員プロファイルのクエリと更新にこのソリューションが使用する Workday API はどれですか。

現在、このソリューションは次の Workday API を使用しています。

- [**管理者資格情報]** セクションで使用される **Workday Web サービス API URL** 形式によって、Get\_Workersに使用される API のバージョンが決まります

    - URL の形式が https://####.workday.com/ccx/service/tenantName の場合は、API v21.1 が使用されます。
    - URL の形式が https://####.workday.com/ccx/service/tenantName/Human\_Resources の場合は、API v21.1 が使用されます。
    - URL 形式が https://####.workday.com/ccx/service/tenantName/Human\_Resources/v##.# の場合は、指定された API バージョンが使用されます。 (例: v34.0 が指定されると、これが使用されます)。
- Workday メール書き戻し機能は Change\_Work\_Contact\_Information (v30.0) を使用します
- Workday ユーザー名書き戻し機能は Update\_Workday\_Account (v31.2) を使用します

##### Workday HCM テナントは、2 つの Microsoft Entra テナントと一緒に構成できますか。

はい。この構成はサポートされています。 このシナリオを構成する手順の概要を次に示します。

- プロビジョニング エージェント 1 をデプロイし、Microsoft Entra テナント 1 に登録します。
- プロビジョニング エージェント 2 をデプロイし、Microsoft Entra テナント 2 に登録します。
- 各プロビジョニング エージェントが管理する "子ドメイン" に基づいて、各エージェントとドメインを構成します。 1 つのエージェントで複数のドメインを処理できます。
- Microsoft Entra 管理センターで、各テナントの Workday to AD User Provisioning アプリを設定し、それぞれのドメインと共に構成します。

##### Workday と Microsoft Entra の統合に関連した改善を提案したり、新しい機能を依頼したりするにはどうすればよいですか。

今後のリリースや機能強化の方向性を決める上でお客様のフィードバックはとても貴重です。 Microsoft [Entra ID のフィードバック フォーラム](https://feedback.azure.com/d365community/forum/22920db1-ad25-ec11-b6e6-000d3a4f0789)で、すべてのフィードバックを歓迎し、アイデアや改善の提案を送信することをお勧めします。 Workday 統合に関連する特定のフィードバックについては、 *カテゴリ SaaS アプリケーション* を選択し、Workday キーワードを使用して検索し、 *Workday* に関連する既存のフィードバックを見つけます。

[Image: UserVoice Workday のスクリーンショット。]

新しいアイデアを提案するときは、他のユーザーが既に同様の機能を提案しているかどうかを確認してください。 その場合は、機能や機能強化のリクエストに賛成を投票することができます。 また、特定のユース ケースについてコメントを残してアイデアを支持していることを示し、その機能がお客様にとってどのように価値があるかを示すこともできます。

#### プロビジョニング エージェントに関する質問

##### プロビジョニング エージェントのGAバージョンは何ですか。

プロビジョニング エージェントの最新の GA バージョンについては、 [Microsoft Entra Connect プロビジョニング エージェントのバージョン リリース履歴](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provisioning-agent-release-version-history) を参照してください。

##### プロビジョニング エージェントのバージョンを確認する方法を教えてください。

1. プロビジョニング エージェントがインストールされている Windows サーバーにサインインします。
2. **[コントロール パネル**]&gt;**[プログラムのインストールを取り消す]または[プログラムの変更**]メニューに移動します。
3. **Microsoft Entra Connect プロビジョニング エージェント**のエントリに対応するバージョンを探します。

##### Microsoft からプロビジョニング エージェントの更新プログラムは自動的にプッシュされますか。

はい。Windows サービス Microsoft **Entra Connect Agent Updater** が稼働している場合、Microsoft はプロビジョニング エージェントを自動的に更新します。

##### Microsoft Entra Connect を実行しているのと同じサーバーにプロビジョニング エージェントをインストールできますか。

はい、Microsoft Entra Connect を実行しているのと同じサーバーにプロビジョニング エージェントをインストールすることができます。

##### 構成時に、プロビジョニング エージェントでは Microsoft Entra 管理者の資格情報が求められます。 エージェントは資格情報をサーバー上にローカル保存しますか。

構成時に、プロビジョニング エージェントでは、Microsoft Entra テナントに接続するときにのみ、Microsoft Entra 管理者の資格情報が求められます。 資格情報は、サーバーのローカルには保存されません。 ただし、ローカルの Windows パスワード コンテナー内の *オンプレミス Active Directory ドメイン* への接続に使用される資格情報は保持されます。

##### 送信 HTTP 通信にプロキシ サーバーを使用するようにプロビジョニング エージェントを構成するにはどうすればよいですか。

プロビジョニング エージェントは送信プロキシの使用をサポートしています。 エージェント  **構成ファイルC:\Program Files\Microsoft Azure AD Connect Provisioning Agent\AADConnectProvisioningAgent.exe.config**を編集して構成できます。終了 `</configuration>` タグの直前のファイルの末尾に、次の行を追加します。 変数 [proxy-server] と [proxy-port] をお客様のプロキシ サーバー名とポート値に置き換えてください。

```xml
    <system.net>
          <defaultProxy enabled="true" useDefaultCredentials="true">
             <proxy
                usesystemdefault="true"
                proxyaddress="http://[proxy-server]:[proxy-port]"
                bypassonlocal="true"
             />
         </defaultProxy>
    </system.net>
```

##### プロビジョニング エージェントが Microsoft Entra テナントと通信できること、ファイアウォールがエージェントに必要なポートをブロックしていないことを確認するにはどうすればよいですか。

[必要なすべてのポート](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-connectors)が開いているかどうかを確認することもできます。

##### 1 つのプロビジョニング エージェントを複数の AD ドメインをプロビジョニングするように構成できますか。

はい。1 つのプロビジョニング エージェントは、そのエージェントから各ドメイン コントローラーへの通信経路がある限り、複数の AD ドメインを処理するように構成できます。 高可用性を確保し、フェールオーバーをサポートするために、同じ AD ドメインのセットにサービスを提供する 3 つのプロビジョニング エージェントのグループを設定することをお勧めします。

##### プロビジョニング エージェントに関連付けられているドメインの登録を解除するにはどうすればよいですか。

\*、Microsoft Entra テナントの*ID を*取得します。

- プロビジョニング エージェントを実行している Windows サーバーにサインインします。
- Windows 管理者として PowerShell を開きます。
- 登録スクリプトを含むディレクトリに移動し、[tenant ID] パラメーターをお客様のテナント ID の値に置き換えて、次のコマンドを実行します。

    ```powershell
    cd "C:\Program Files\Microsoft Azure AD Connect Provisioning Agent\RegistrationPowershell\Modules\PSModulesFolder"
    Import-Module "C:\Program Files\Microsoft Azure AD Connect Provisioning Agent\RegistrationPowershell\Modules\PSModulesFolder\MicrosoftEntraPrivateNetworkConnectorPSModule.psd1"
    Get-PublishedResources -TenantId "[tenant ID]"
    ```
- 表示されるエージェントの一覧から、`id` が AD ドメイン名と等しいリソースの  フィールドの値をコピーします。
- このコマンドに ID 値を貼り付けて、PowerShell でコマンドを実行します。

    ```powershell
    Remove-PublishedResource -ResourceId "[resource ID]" -TenantId "[tenant ID]"
    ```
- Agent configuration (エージェントの構成) ウィザードを再実行します。
- 以前にこのドメインに割り当てられていた他のエージェントがある場合は、すべて再構成する必要があります。

##### プロビジョニング エージェントをアンインストールするにはどうすればよいですか。

- プロビジョニング エージェントがインストールされている Windows サーバーにサインインします。
- **[コントロール パネル**] に移動&gt;**プログラムメニューのインストールまたは変更を**行う
- 次のプログラムをアンインストールします。
    - Microsoft Entra Connect プロビジョニング エージェント
    - Microsoft Entra Connect エージェント アップデーター
    - Microsoft Entra Connect プロビジョニング エージェント パッケージ

#### Workday から AD への属性マッピングと構成に関する質問

##### Workday プロビジョニング属性マッピングとスキーマの作業用コピーをバックアップまたはエクスポートするにはどうすればよいですか。

Microsoft Graph API を使用して、Workday のユーザー プロビジョニング構成をエクスポートできます。 詳細については、「 Workday ユーザー プロビジョニング属性マッピング構成のエクスポートとインポート 」セクションの手順を参照してください。

##### Workday と Active Directory にカスタム属性があります。 カスタム属性と連携するようにソリューションを構成するにはどうすればよいですか。

このソリューションは、カスタムの Workday 属性と Active Directory 属性をサポートしています。 カスタム属性をマッピング スキーマに追加するには、[ **属性マッピング** ] ブレードを開き、下にスクロールして [ **詳細オプションの表示**] セクションを展開します。

[Image: 属性リストの編集のスクリーンショット。]

カスタム Workday 属性を追加するには、 *Workday の [属性リストの編集]* オプションを選択し、カスタム AD 属性を追加するには、[ *オンプレミス Active Directory] の [属性リストの編集]* オプションを選択します。

関連項目:

- Workday ユーザー属性の一覧のカスタマイズ

##### Workday の変更に基づいて AD 内の属性のみを更新し、新しい AD アカウントを作成しないようにソリューションを構成するにはどうすればよいですか。

この構成は、次に示すように、[**属性マッピング**] ブレードで**ターゲット オブジェクト アクション**を設定することで実現できます。

[Image: Update アクションのスクリーンショット。]

Workday から AD 方向の更新操作のみを実行するには、[更新] チェックボックスをオンにします。

##### ユーザーの写真を Workday から Active Directory にプロビジョニングできますか。

現在、このソリューションでは、Active Directory での *thumbnailPhoto* や *jpegPhoto* などのバイナリ属性の設定はサポートされていません。

##### パブリック使用に関するユーザーの同意に基づいて Workday の携帯電話番号を同期するにはどうすればよいですか。

- Workday Provisioning アプリの [プロビジョニング] ブレードに移動します。
- [属性マッピング] をクリックします
- [ **マッピング**] で、[ **Workday Worker をオンプレミス Active Directory に同期** する] (または **[Workday Worker を Microsoft Entra ID に同期**する] を選択します)。
- [属性マッピング] ページで、下にスクロールして [詳細オプションの表示] チェックボックスをオンにします。 **Workday の [属性リストの編集] を**クリックします
- 開いたブレードで「Mobile」属性を見つけて行をクリックし、**API 式**を編集できるようにします。[Image: Mobile GDPR のスクリーンショット。]
- **API 式**を次の新しい式に置き換えます。この式は、Workday で "Public Usage Flag" が "True" に設定されている場合にのみ、職場の携帯電話番号を取得します。

    ```
     wd:Worker/wd:Worker_Data/wd:Personal_Data/wd:Contact_Data/wd:Phone_Data[translate(string(wd:Phone_Device_Type_Reference/@wd:Descriptor),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ')='MOBILE' and translate(string(wd:Usage_Data/wd:Type_Data/wd:Type_Reference/@wd:Descriptor),'abcdefghijklmnopqrstuvwxyz','ABCDEFGHIJKLMNOPQRSTUVWXYZ')='WORK' and string(wd:Usage_Data/@wd:Public)='1']/@wd:Formatted_Phone
    ```
- 属性リストを保存します。
- 属性マッピングを保存します。
- 現在の状態を消去して、完全な同期を再開します。

##### ユーザーの部署/国/市区町村の属性に基づいて AD の表示名の書式を設定し、地域の差異を処理するにはどうすればよいですか。

ユーザーの部署と国/地域に関する情報も提供されるように、AD で *displayName* 属性を構成することは一般的な要件です。 たとえば、John Smith が米国のマーケティング部門で働いている場合、 *displayName* を *Smith、John (Marketing-US)* として表示できます。

CN *または* *displayName* を構築するためのこのような要件を処理して、会社、部署、市区町村、国/地域などの属性を含める方法を次に示します。

- 各 Workday 属性は、基になる XPATH API 式を使用して取得されます。これは、 **属性マッピング -&gt; 詳細セクション -&gt; Workday の属性リストの編集**で構成できます。 Workday *PreferredFirstName*、 *PreferredLastName*、 *Company* 属性、 *SupervisoryOrganization* 属性の既定の XPATH API 式を次に示します。

    | Workday 属性 | API XPATH 式 |
    | --- | --- |
    | 優先使用名 | wd:Worker/wd:Worker\_Data/wd:Personal\_Data/wd:Name\_Data/wd:Preferred\_Name\_Data/wd:Name\_Detail\_Data/wd:First\_Name/text() |
    | 希望の苗字 | wd:Worker/wd:Worker\_Data/wd:Personal\_Data/wd:Name\_Data/wd:Preferred\_Name\_Data/wd:Name\_Detail\_Data/wd:Last\_Name/text() |
    | 会社 | wd:Worker/wd:Worker\_Data/wd:Organization\_Data/wd:Worker\_Organization\_Data[wd:Organization\_Data/wd:Organization\_Type\_Reference/wd:ID[@wd:type='Organization\_Type\_ID']='Company']/wd:Organization\_Reference/@wd:Descriptor |
    | 監督組織 | wd:Worker/wd:Worker\_Data/wd:Organization\_Data/wd:Worker\_Organization\_Data/wd:Organization\_Data[wd:Organization\_Type\_Reference/wd:ID[@wd:type='Organization\_Type\_ID']='Supervisory']/wd:Organization\_Name/text() |

    上記の API 式がお客様の Workday テナント構成で有効であることをお客様の Workday チームに確認してください。 必要に応じて、 Workday ユーザー属性の一覧のカスタマイズセクションの説明に従って編集できます。
- 同様に、Workday に存在する国/地域情報は、次の XPATH を使用して取得されます: *wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Reference*

    Workday 属性リスト セクションで使用できる国/地域関連の属性が 5 つあります。

    | Workday 属性 | API XPATH 式 |
    | --- | --- |
    | CountryReference | wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Reference/wd:ID[@wd:type='ISO\_3166-1\_Alpha-3\_Code']/text() |
    | カントリーリファレンスフレンドリー | wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Reference/@wd:Descriptor |
    | 国参照数値 | wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Reference/wd:ID[@wd:type='ISO\_3166-1\_Numeric-3\_Code']/text() |
    | 国リファレンス2文字 | wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Reference/wd:ID[@wd:type='ISO\_3166-1\_Alpha-2\_Code']/text() |
    | 国地域リファレンス | wd:Worker/wd:Worker\_Data/wd:Employment\_Data/wd:Position\_Data/wd:Business\_Site\_Summary\_Data/wd:Address\_Data/wd:Country\_Region\_Reference/@wd:Descriptor |

    上の API 式がお客様の Workday テナント構成で有効であることをお客様の Workday チームに確認してください。 必要に応じて、 Workday ユーザー属性の一覧のカスタマイズセクションの説明に従って編集できます。
- 正しい属性マッピング式を構築するには、どの Workday 属性が "正式に" ユーザーの姓、名、国/地域、部署を表すかを特定します。 属性がそれぞれ *PreferredFirstName*、 *PreferredLastName*、 *CountryReferenceTwoLetter* 、 *SupervisoryOrganization* であるとします。 これを使用して、次のように AD *displayName* 属性の式を作成し *、Smith、John (Marketing-US)* などの表示名を取得できます。

    ```
     Append(Join(", ",[PreferredLastName],[PreferredFirstName]), Join(""," (",[SupervisoryOrganization],"-",[CountryReferenceTwoLetter],")"))
    ```

    適切な式を作成したら、[属性マッピング] テーブルを編集し、 *displayName* 属性マッピングを次のように変更します。 [Image: DisplayName マッピングのスクリーンショット。]
- 上記の例を拡張して、Workday から取得した都市名を短縮形の値に変換し、それを使用して *Smith、John (CHI)、* *Doe、Jane (NYC)* などの表示名を作成すると、この結果は、Workday *市区町村*属性を決定変数として使用して実現できます。

    ```
    Switch
    (
      [Municipality],
      Join(", ", [PreferredLastName], [PreferredFirstName]),  
           "Chicago", Append(Join(", ",[PreferredLastName], [PreferredFirstName]), "(CHI)"),
           "New York", Append(Join(", ",[PreferredLastName], [PreferredFirstName]), "(NYC)"),
           "Phoenix", Append(Join(", ",[PreferredLastName], [PreferredFirstName]), "(PHX)")
    )
    ```

    関連項目:

    - [Switch 関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#switch)
    - [結合関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#join)
    - [Append 関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#append)

##### SelectUniqueValue を使用して samAccountName 属性の一意の値を生成する方法を教えてください。

たとえば、Workday の *FirstName* 属性と *LastName* 属性の組み合わせを使用して*、samAccountName* 属性の一意の値を生成するとします。 以下の式を基にして始めることができます。

```
SelectUniqueValue(
    Replace(Mid(Replace(NormalizeDiacritics(StripSpaces(Join("",  Mid([FirstName],1,1), [LastName]))), , "([\\/\\\\\\[\\]\\:\\;\\|\\=\\,\\+\\*\\?\\<\\>])", , "", , ), 1, 20), , "(\\.)*$", , "", , ),
    Replace(Mid(Replace(NormalizeDiacritics(StripSpaces(Join("",  Mid([FirstName],1,2), [LastName]))), , "([\\/\\\\\\[\\]\\:\\;\\|\\=\\,\\+\\*\\?\\<\\>])", , "", , ), 1, 20), , "(\\.)*$", , "", , ),
    Replace(Mid(Replace(NormalizeDiacritics(StripSpaces(Join("",  Mid([FirstName],1,3), [LastName]))), , "([\\/\\\\\\[\\]\\:\\;\\|\\=\\,\\+\\*\\?\\<\\>])", , "", , ), 1, 20), , "(\\.)*$", , "", , )
)
```

上の式は次のように機能します。ユーザーが John Smith の場合は、まず JSmith の生成が試行され、JSmith が既に存在する場合は JoSmith が生成され、それが存在する場合は JohSmith が生成されます。 また、この式により、生成される値が *samAccountName* に関連付けられている長さの制限と特殊文字の制限を満たしていることも保証されます。

関連項目:

- [Mid 関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#mid)
- [Replace 関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#replace)
- [SelectUniqueValue 関数の構文](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#selectuniquevalue)

##### 分音記号を使用する文字を削除し、通常の英語のアルファベットに変換するにはどうすればよいですか。

[NormalizeDiacritics](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#normalizediacritics) 関数を使用して、ユーザーの電子メール アドレスまたは CN 値を構築しながら、ユーザーの名と姓の特殊文字を削除します。

### トラブルシューティングのヒント

このセクションでは、Microsoft Entra プロビジョニング ログと Windows Server イベント ビューアー ログを使用して、Workday 統合に関するプロビジョニングの問題を解決する方法について、具体的なガイダンスを提供します。 これは、「[チュートリアル: 自動ユーザー アカウント プロビジョニングに関するレポート](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/check-status-user-account-provisioning)」でキャプチャした一般的なトラブルシューティング手順と概念に基づいています

このセクションでは、トラブルシューティングの次の側面について説明しています。

- イベント ビューアー ログを出力するようにプロビジョニング エージェントを構成する
- エージェントのトラブルシューティングのための Windows イベント ビューアーの設定
- サービスのトラブルシューティングのための Microsoft Entra 管理センターのプロビジョニング ログの設定
- AD ユーザー アカウントの作成操作のログについて
- Manager の更新操作のログについて
- 一般的に発生するエラーの解決

#### イベント ビューアー ログを出力するようにプロビジョニング エージェントを構成する

1. プロビジョニング エージェントがデプロイされている Windows Server マシンにサインインします。
2. **サービス Microsoft Entra Connect プロビジョニング エージェントを停止します**。
3. 元の構成ファイルのコピーを作成  *します:C:\Program Files\Microsoft Azure AD Connect Provisioning Agent\AADConnectProvisioningAgent.exe.config*。
4. 既存の `<system.diagnostics>` セクションを以下の内容に置き換えます。

    - リスナー構成 **etw** は EventViewer ログにメッセージを出力します
    - リスナー構成 **textWriterListener** は、トレース メッセージをファイル *ProvAgentTrace.log*に送信します。 高度なトラブルシューティングを行う場合のみ、textWriterListener に関連した行をコメント解除してください。

    ```xml
      <system.diagnostics>
          <sources>
          <source name="AAD Connect Provisioning Agent">
              <listeners>
              <add name="console"/>
              <add name="etw"/>
              <!-- <add name="textWriterListener"/> -->
              </listeners>
          </source>
          </sources>
          <sharedListeners>
          <add name="console" type="System.Diagnostics.ConsoleTraceListener" initializeData="false"/>
          <add name="etw" type="System.Diagnostics.EventLogTraceListener" initializeData="Azure AD Connect Provisioning Agent">
              <filter type="System.Diagnostics.EventTypeFilter" initializeData="All"/>
          </add>
          <!-- <add name="textWriterListener" type="System.Diagnostics.TextWriterTraceListener" initializeData="C:/ProgramData/Microsoft/Azure AD Connect Provisioning Agent/Trace/ProvAgentTrace.log"/> -->
          </sharedListeners>
      </system.diagnostics>
    
    ```
5. **サービス Microsoft Entra Connect プロビジョニング エージェントを開始します**。

#### エージェントのトラブルシューティングのための Windows イベント ビューアーの設定

1. プロビジョニング エージェントがデプロイされている Windows Server マシンにサインインします。
2. **Windows Server イベント ビューアー** デスクトップ アプリを開きます。
3. **[Windows ログ &gt; アプリケーション] を選択します**。
4. 次に示すようにフィルター "-5" を指定して、ソース**の Microsoft Entra Connect プロビジョニング エージェント**でログに記録されたすべてのイベントを表示し、イベント ID が "5" のイベントを除外するには、[**現在のログのフィルター]...** オプションを使用します。

    注

    イベント ID 5 でキャプチャされるのは Microsoft Entra クラウド サービスに対するエージェントのブートストラップ メッセージであるため、ログ ファイルを分析する間はフィルターで除外します。

    [Image: Windows イベント ビューアーのスクリーンショット。]
5. [ **OK] を** クリックし、結果ビューを **日付と時刻** の列で並べ替えます。

#### サービスのトラブルシューティングのための Microsoft Entra 管理センター プロビジョニング ログの設定

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)を起動し、Workday **プロビジョニング** アプリケーションの [プロビジョニング] セクションに移動します。
2. [プロビジョニング ログ] ページの **[列** ] ボタンを使用して、ビューに次の列 (日付、アクティビティ、状態、状態の理由) のみを表示します。 この構成にすることで、トラブルシューティングに関連するデータのみに確実に集中できます。

    [Image: プロビジョニング ログ列のスクリーンショット。]
3. **[ターゲット**] および **[日付範囲]** クエリ パラメーターを使用して、ビューをフィルター処理します。

    - **Target** クエリ パラメーターを Workday worker オブジェクトの "Worker ID" または "Employee ID" に設定します。
    - **日付範囲**を、プロビジョニングに関するエラーや問題を調査する適切な期間に設定します。

    [Image: プロビジョニング ログ フィルターのスクリーンショット。]

#### AD ユーザー アカウントの作成操作のログの概要

Workday の新入社員が検出されると (たとえば、Employee ID *21023* とします)、Microsoft Entra プロビジョニング サービスは、ワーカーの新しい AD ユーザー アカウントの作成を試み、プロセスで次に説明するように 4 つのプロビジョニング ログ レコードを作成します。

[Image: プロビジョニング ログの作成操作のスクリーンショット。]

プロビジョニング ログ レコードのいずれかをクリックすると、[ **アクティビティの詳細]** ページが開きます。 各ログ レコードの種類に対して [ **アクティビティの詳細]** ページが表示される内容を次に示します。

- **Workday インポート** レコード: このログ レコードには、Workday からフェッチされたワーカー情報が表示されます。 ログ レコードの *[追加の詳細]* セクションの情報を使用して、Workday からのデータのフェッチに関する問題のトラブルシューティングを行います。 レコードの例を、各フィールドの解釈方法についてのポインターと共に次に示します。

    ```JSON
    ErrorCode : None  // Use the error code captured here to troubleshoot Workday issues
    EventName : EntryImportAdd // For full sync, value is "EntryImportAdd" and for delta sync, value is "EntryImport"
    JoiningProperty : 21023 // Value of the Workday attribute that serves as the Matching ID (usually the Worker ID or Employee ID field)
    SourceAnchor : a071861412de4c2486eb10e5ae0834c3 // set to the WorkdayID (WID) associated with the record
    ```
- **AD インポート** レコード: このログ レコードには、AD からフェッチされたアカウントの情報が表示されます。 最初のユーザー作成時には AD アカウントがないため、アクティビティの [状態の理由] は、その照合 ID 属性値を持つアカウントが Active Directory に見つからなかったことを示します。 ログ レコードの *[追加の詳細]* セクションの情報を使用して、Workday からのデータのフェッチに関する問題のトラブルシューティングを行います。 レコードの例を、各フィールドの解釈方法についてのポインターと共に次に示します。

    ```JSON
    ErrorCode : None // Use the error code captured here to troubleshoot Workday issues
    EventName : EntryImportObjectNotFound // Implies that object wasn't found in AD
    JoiningProperty : 21023 // Value of the Workday attribute that serves as the Matching ID
    ```

    この AD インポート操作に対応する Provisioning Agent ログ レコードを検索するには、Windows イベント ビューアーのログを開き、[ **検索...]** メニュー オプションを使用して、照合 ID/結合プロパティの属性値 (この場合 *は 21023*) を含むログ エントリを検索します。

    [Image: [検索] のスクリーンショット。]

    *イベント ID = 9* のエントリを探します。このエントリには、エージェントが AD アカウントを取得するために使用する LDAP 検索フィルターが用意されています。 これが一意のユーザー エントリを取得するための適切な検索フィルターであるかどうかを確認できます。

    *イベント ID = 2* の直後のレコードは、検索操作の結果と、結果が返されたかどうかをキャプチャします。
- **同期規則アクション** レコード: このログ レコードには、属性マッピング ルールと構成されたスコープ フィルターの結果と、受信 Workday イベントを処理するために実行されるプロビジョニング アクションが表示されます。 ログ レコードの *[追加の詳細]* セクションの情報を使用して、同期アクションに関する問題のトラブルシューティングを行います。 レコードの例を、各フィールドの解釈方法についてのポインターと共に次に示します。

    ```JSON
    ErrorCode : None // Use the error code captured here to troubleshoot sync issues
    EventName : EntrySynchronizationAdd // Implies that the object is added
    JoiningProperty : 21023 // Value of the Workday attribute that serves as the Matching ID
    SourceAnchor : a071861412de4c2486eb10e5ae0834c3 // set to the WorkdayID (WID) associated with the profile in Workday
    ```

    属性マッピング式に問題がある場合、または受信 Workday データに問題がある場合 (たとえば、必須の属性値が空または null)、この段階で、失敗の詳細を示す ErrorCode を使用して失敗を確認します。
- **AD エクスポート** レコード: このログ レコードには、AD アカウントの作成操作の結果と、プロセスで設定された属性値が表示されます。 アカウント作成操作に関する問題をトラブルシューティングするには、ログ レコードの *[追加の詳細]* セクションの情報を使用します。 レコードの例を、各フィールドの解釈方法についてのポインターと共に次に示します。 [追加の詳細] セクションで、"EventName" は "EntryExportAdd" に設定され、"JoiningProperty" は [Matching ID](照合 ID) 属性の値に設定され、"SourceAnchor" はそのレコードに関連付けられた WorkdayID (WID) に設定され、"TargetAnchor" は新しく作成されたユーザーの AD の "ObjectGuid" 属性の値に設定されます。

    ```JSON
    ErrorCode : None // Use the error code captured here to troubleshoot AD account creation issues
    EventName : EntryExportAdd // Implies that object is created
    JoiningProperty : 21023 // Value of the Workday attribute that serves as the Matching ID
    SourceAnchor : a071861412de4c2486eb10e5ae0834c3 // set to the WorkdayID (WID) associated with the profile in Workday
    TargetAnchor : aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb // set to the value of the AD "objectGuid" attribute of the new user
    ```

    この AD エクスポート操作に対応するプロビジョニング エージェントのログ レコードを検索するには、Windows イベント ビューアーのログを開き、[ **検索...]** メニュー オプションを使用して、照合 ID/結合プロパティの属性値 (この場合 *は 21023*) を含むログ エントリを検索します。

    *イベント ID = 2* のエクスポート操作のタイムスタンプに対応する HTTP POST レコードを探します。 このレコードには、プロビジョニング サービスからプロビジョニング エージェントに送信された属性値が含まれます。

    [Image: [プロビジョニング エージェント] ログの]

    上記のイベントの直後に、AD アカウント作成操作の応答をキャプチャする別のイベントがあるはずです。 このイベントは、AD で作成された新しい objectGuid を返し、それがプロビジョニング サービスの TargetAnchor 属性として設定されます。

    [Image: AD で作成された objectGuid が強調表示された [プロビジョニング エージェント] ログを示すスクリーンショット。]

#### マネージャーの更新操作のログの概要

manager 属性は AD の参照属性です。 プロビジョニング サービスでは、ユーザー作成操作の一環として manager 属性は設定されません。 代わりに、ユーザーの AD アカウントが作成された後、 *更新* 操作の一部としてマネージャー属性が設定されます。 上記の例を展開すると、Workday で従業員 ID "21451" を持つ新入社員がアクティブになり、新入社員のマネージャー (*21023*) に既に AD アカウントがあるとします。 このシナリオでは、ユーザー 21451 のプロビジョニング ログを検索すると、5 つのエントリが表示されます。

[Image: Manager Update のスクリーンショット。]

最初の 4 つのレコードは、ユーザー作成操作の一部として調べたものと似ています。 5 つ目のレコードは、manager 属性の更新に関連付けられたエクスポートです。 ログ レコードには、マネージャーの *objectGuid* 属性を使用して実行される AD アカウント マネージャーの更新操作の結果が表示されます。

```JSON
// Modified Properties
Name : manager
New Value : "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb" // objectGuid of the user 21023

// Additional Details
ErrorCode : None // Use the error code captured here to troubleshoot AD account creation issues
EventName : EntryExportUpdate // Implies that object is created
JoiningProperty : 21451 // Value of the Workday attribute that serves as the Matching ID
SourceAnchor : 9603bf594b9901693f307815bf21870a // WorkdayID of the user
TargetAnchor : 43b668e7-1d73-401c-a00a-fed14d31a1a8 // objectGuid of the user 21451

```

#### よく発生するエラーの解決

このセクションでは、Workday ユーザーのプロビジョニングでよく見られるエラーとその解決方法について説明します。 エラーは次のように分類されます。

- プロビジョニング エージェントのエラー
- 接続エラー
- AD ユーザー アカウントの作成エラー
- AD ユーザー アカウントの更新エラー

##### プロビジョニング エージェントのエラー

| # | エラーのシナリオ | 考えられる原因 | 推奨される解決方法 |
| --- | --- | --- | --- |
| 1. | サービス *'Microsoft Entra Connect Provisioning Agent' (AADConnectProvisioningAgent) の起動に失敗しました。プロビジョニング エージェントのインストール中にエラー メッセージが表示されました。システムを起動するための十分な特権があることを確認します。* | 通常、このエラーはプロビジョニング エージェントをドメイン コントローラーにインストールしようとしたときに、グループ ポリシーがサービスの開始を妨げた場合に発生します。 前のバージョンのエージェントを実行していて、それを新しいインストールの開始前にアンインストールしなかった場合にもこれが表示されます。 | DC 以外のサーバーにプロビジョニング エージェントをインストールします。 新しいエージェントをインストールする前に、必ず以前のバージョンのエージェントをアンインストールします。 |
| 2. | Windows サービス 'Microsoft Entra Connect プロビジョニング エージェント' は *開始* 状態であり、 *実行中* の状態には切り替わりません。 | エージェント ウィザードは、インストールの一環として、サーバーにローカル アカウント (**NT Service\AADConnectProvisioningAgent**) を作成します。これは、サービスの開始に使用されるログオン アカウントです。 Windows サーバー上のセキュリティ ポリシーにより、ローカル アカウントでサービスを実行できない場合は、このエラーが発生します。 | *サービス コンソール*を開きます。 Windows サービスの 'Microsoft Entra Connect Provisioning Agent' を右クリックし、ログオン タブでサービスを実行するドメイン管理者のアカウントを指定します。 サービスを再起動します。 |
| 3. | *Active Directory の接続*手順で AD ドメインを使用してプロビジョニング エージェントを構成する場合、ウィザードで AD スキーマを読み込もうとする時間が長く、最終的にタイムアウトになります。 | 通常、このエラーは、ファイアウォールの問題のためにウィザードから AD ドメイン コントローラー サーバーに接続できない場合に表示されます。 | [Active Directory の接続] ウィザード画面で、AD ドメインの資格情報を入力するときに、[Select domain controller priority] (ドメイン コントローラーの優先順位の選択) というオプションがあります。 このオプションは、エージェント サーバーと同じサイト内にあるドメイン コントローラーを選択し、通信をブロックするファイアウォール規則がないようにするために使用します。 |

##### 接続エラー

プロビジョニング サービスが Workday または Active Directory に接続できない場合は、プロビジョニングが検疫状態になる可能性があります。 次の表を使用して、接続の問題を解決します。

| # | エラーのシナリオ | 考えられる原因 | 推奨される解決方法 |
| --- | --- | --- | --- |
| 1. | [ **接続のテスト**] をクリックすると、エラー メッセージが表示されます。 *Active Directory への接続中にエラーが発生しました。オンプレミスのプロビジョニング エージェントが実行されており、正しい Active Directory ドメインで構成されていることを確認してください。* | 通常、このエラーは、プロビジョニング エージェントが実行されていないか、Microsoft Entra ID とプロビジョニング エージェントとの間の通信をブロックしているファイアウォールがある場合に発生します。 ドメインがエージェント ウィザードで構成されていない場合にもこのエラーが表示されることがあります。 | Windows サーバーで *Services* コンソールを開き、エージェントが実行されていることを確認します。 プロビジョニング エージェント ウィザードを開き、正しいドメインがエージェントに登録されていることを確認します。 |
| 2. | プロビジョニング ジョブが金曜から土曜日にかけての週末に保留状態になり、同期にエラーがあるというメール通知を受け取ります。 | このエラーの一般的な原因の 1 つは、スケジュールされている Workday のダウンタイムです。 Workday の実装テナントを使用する場合、Workday には、週末にかけて (通常は金曜日の夜から土曜日の朝まで) スケジュールされた実装テナントのダウンタイムがあり、その期間中は Workday に接続できないため、Workday プロビジョニング アプリが検疫状態になる可能性があります。 Workday 実装テナントがオンラインに戻ると、通常の状態に戻ります。 ごくまれに、テナントの更新により統合システム ユーザーのパスワードが変更された場合、またはアカウントがロックまたは期限切れの状態にある場合にも、このエラーが表示されることがあります。 | Workday 管理者または統合パートナーに連絡して、ダウンタイム期間中に Workday がアラート メッセージを無視するようにダウンタイムをスケジュールし、Workday インスタンスがオンラインに戻ったら可用性を確認します。 |

##### AD ユーザー アカウントの作成エラー

| # | エラーのシナリオ | 考えられる原因 | 推奨される解決方法 |
| --- | --- | --- | --- |
| 1. | プロビジョニング ログでのエクスポート操作の失敗と、*エラー: OperationsError-SvcErr: 操作エラーが発生しました。ディレクトリ サービスに対する上位参照が構成されていません。このため、ディレクトリ サービスは、このフォレスト外のオブジェクトへの参照を発行できません。* | このエラーは、通常、 *Active Directory コンテナー* OU が正しく設定されていない場合、または *parentDistinguishedName* に使用される式マッピングに問題がある場合に表示されます。 | *Active Directory コンテナー* OU パラメーターに入力ミスがないか確認します。 属性マッピングで *parentDistinguishedName を* 使用している場合は、常に AD ドメイン内の既知のコンテナーに評価されることを確認します。 プロビジョニング ログで *Export* イベントを調べて、生成された値を確認します。 |
| 2. | プロビジョニングログにおけるエクスポート操作の失敗のエラーコード: *SystemForCrossDomainIdentityManagementBadResponse* およびメッセージ *エラー: ConstraintViolation-AtrErr: リクエストの値が無効です。属性の値が許容範囲にありませんでした。\nエラーの詳細: CONSTRAINT\_ATT\_TYPE - 会社*。 | このエラーは *会社* の属性に固有のものですが、 *CN* などの他の属性でもこのエラーが表示される場合があります。 このエラーは、AD で適用されたスキーマ制約が原因で発生します。 既定では、AD の *company* や *CN* などの属性の上限は 64 文字です。 Workday に由来する値が 64 文字を超える場合は、このエラー メッセージが表示されます。 | プロビジョニング ログの *Export* イベントを調べて、エラー メッセージで報告された属性の値を確認します。 [Mid](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data#mid) 関数を使用して Workday からの値を切り捨てるか、長さの制約が類似していない AD 属性へのマッピングを変更することを検討してください。 |

##### AD ユーザー アカウントの更新エラー

AD ユーザー アカウントの更新プロセス中に、プロビジョニング サービスでは Workday と AD の両方から情報が読み取られ、属性マッピング規則を実行して、変更を反映する必要があるかどうかを判断します。 それに応じて更新イベントがトリガーされます。 これらの手順のいずれかで障害が発生した場合は、プロビジョニング ログに記録されます。 次の表を使用して、一般的な更新エラーを解決します。

| # | エラーのシナリオ | 考えられる原因 | 推奨される解決方法 |
| --- | --- | --- | --- |
| 1. | *EventName = EntrySynchronizationError および ErrorCode = EndpointUnavailable* というメッセージを含むプロビジョニング ログの同期規則アクションの失敗。 | このエラーは、オンプレミスのプロビジョニング エージェントで処理エラーが発生したために、プロビジョニング サービスで Active Directory からユーザー プロファイル データを取得できない場合に発生します。 | プロビジョニング エージェントのイベント ビューアー ログで、読み取り操作に関する問題を示すエラー イベントを確認します (イベント ID 2 でフィルター)。 |
| 2. | AD の特定のユーザーについて、AD の manager 属性が更新されません。 | このエラーで最も可能性が高い原因は、スコープ規則を使用していて、ユーザーのマネージャーがスコープに含まれていないことです。 マネージャーの照合 ID 属性 (EmployeeID など) がターゲット AD ドメインに見つからないか、正しい値に設定されていない場合も、この問題が発生する可能性があります。 | スコープ フィルターを確認し、スコープ内にマネージャー ユーザーを追加します。 AD 内のマネージャーのプロファイルを調べて、照合 ID 属性の値があることを確認してください。 |

### 構成の管理

このセクションでは、Workday 主導のユーザー プロビジョニング構成をさらに拡張、カスタマイズ、および管理する方法について説明します。 次のトピックについて説明します。

- Workday ユーザー属性の一覧のカスタマイズ
- 構成のエクスポートとインポート

#### Workday のユーザー属性リストをカスタマイズする

Active Directory と Microsoft Entra ID の Workday プロビジョニング アプリにはどちらも、Workday のユーザー属性の選択元となる既定のリストが含まれています。 ただしこれらのリストに、すべてが含まれているわけではありません。 Workday は、想定されるさまざまなユーザー属性を数多くサポートしていますが、それらのユーザー属性には、標準の属性と特定の Workday テナントに固有の属性とがあります。

Microsoft Entra プロビジョニング サービスでは、リストまたは Workday 属性をカスタマイズして、人事 API の [Get_Workers](https://community.workday.com/sites/default/files/file-hosting/productionapi/Human_Resources/v21.1/Get_Workers.html) 操作で公開されるすべての属性を含めることができます。

この変更を行うには、 [Workday Studio](https://community.workday.com/studio-download) を使用して、使用する属性を表す XPath 式を抽出し、高度な属性エディターを使用してプロビジョニング構成に追加する必要があります。

**Workday ユーザー属性の XPath 式を取得するには:**

1. [Workday Studio](https://community.workday.com/studio-download) をダウンロードしてインストールします。 インストーラーにアクセスするには、Workday コミュニティ アカウントが必要です。
2. Workday **Web Services ディレクトリ**から、使用する予定の WWS API バージョンに固有の Workday [Human_Resources](https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html) WSDL ファイルをダウンロードします
3. Workday Studio を起動します。
4. コマンド バーから、 **Workday &gt; Test Web Service in Tester オプションを** 選択します。
5. [ **外部]** を選択し、手順 2 でダウンロードしたHuman\_Resources WSDL ファイルを選択します。

    [Image: Workday Studio で開いている]
6. **[場所**] フィールドを`https://IMPL-CC.workday.com/ccx/service/TENANT/Human_Resources`に設定しますが、"IMPL-CC" を実際のインスタンスの種類に置き換え、"TENANT" を実際のテナント名に置き換えます。
7. **操作**を**Get\_Workers**に設定する
8. [要求/応答] ウィンドウの下にある小さな **構成** リンクをクリックして、Workday の資格情報を設定します。 **[認証**] をオンにし、Workday 統合システム アカウントのユーザー名とパスワードを入力します。 必ずユーザー名をname@tenantとして書式設定し、 **WS-Security UsernameToken** オプションを選択したままにします。 [Image: [ユーザー名] と [パスワード] が入力され、[WS-Security ユーザー名トークン] が選択されている [セキュリティ] タブを示すスクリーンショット。]
9. [ **OK] を選択します**。
10. [ **要求** ] ウィンドウで、下の XML を貼り付けます。 **Employee\_ID**を Workday テナントの実際のユーザーの従業員 ID に設定します。 **wd:version** を、使用する予定の WWS のバージョンに設定します。 抽出対象となる属性が設定されているユーザーを選択します。

    ```xml
    <?xml version="1.0" encoding="UTF-8"?>
    <env:Envelope xmlns:env="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="https://www.w3.org/2001/XMLSchema">
      <env:Body>
        <wd:Get_Workers_Request xmlns:wd="urn:com.workday/bsvc" wd:version="v21.1">
          <wd:Request_References wd:Skip_Non_Existing_Instances="true">
            <wd:Worker_Reference>
              <wd:ID wd:type="Employee_ID">21008</wd:ID>
            </wd:Worker_Reference>
          </wd:Request_References>
          <wd:Response_Group>
            <wd:Include_Reference>true</wd:Include_Reference>
            <wd:Include_Personal_Information>true</wd:Include_Personal_Information>
            <wd:Include_Employment_Information>true</wd:Include_Employment_Information>
            <wd:Include_Management_Chain_Data>true</wd:Include_Management_Chain_Data>
            <wd:Include_Organizations>true</wd:Include_Organizations>
            <wd:Include_Reference>true</wd:Include_Reference>
            <wd:Include_Transaction_Log_Data>true</wd:Include_Transaction_Log_Data>
            <wd:Include_Photo>true</wd:Include_Photo>
            <wd:Include_User_Account>true</wd:Include_User_Account>
          <wd:Include_Roles>true</wd:Include_Roles>
          </wd:Response_Group>
        </wd:Get_Workers_Request>
      </env:Body>
    </env:Envelope>
    ```
11. [ **要求の送信** ] (緑色の矢印) をクリックしてコマンドを実行します。 成功した場合は、応答ウィンドウに **応答** が表示されます。 エラーではなく、入力したユーザー ID のデータが応答に含まれていることを確認します。
12. 成功した場合は、[ **応答** ] ウィンドウから XML をコピーし、XML ファイルとして保存します。
13. Workday Studio のコマンド バーで、[ **ファイル] &gt; [ファイルを開く]** を選択し、保存した XML ファイルを開きます。 この操作で、Workday Studio の XML エディターにファイルが開きます。

14. ファイル ツリーで、 **/env: Envelope &gt; env: Body &gt; wd:Get\_Workers\_Response &gt; wd:Response\_Data &gt; wd: Worker** 内を移動して、ユーザーのデータを検索します。
15. **wd: Worker** で、追加する属性を見つけて選択します。
16. 選択した属性の XPath 式を **[ドキュメント パス** ] フィールドからコピーします。
17. コピーした式から **/env:Envelope/env:Body/wd:Get\_Workers\_Response/wd:Response\_Data/** プレフィックスを削除します。
18. コピーした式の最後の項目がノード (例: "/wd: Birth\_Date") の場合は、式の末尾に **/text()** を追加します。 最後の項目が属性 (例: "/@wd: type") の場合、これは不要です。
19. 最終的には、`wd:Worker/wd:Worker_Data/wd:Personal_Data/wd:Birth_Date/text()` のようになっている必要があります。 この値は、コピーして Microsoft Entra 管理センターに入力する値です。

**カスタム Workday ユーザー属性をプロビジョニング構成に追加するには:**

1. このチュートリアルで前述したように、 [Microsoft Entra 管理センター](https://entra.microsoft.com)を起動し、Workday プロビジョニング アプリケーションの [プロビジョニング] セクションに移動します。
2. **[プロビジョニングの状態]** を **[オフ**] に設定し、[**保存]** を選択します。 このステップにより、準備が整ったときにだけ変更が適用されるようにできます。
3. [ **マッピング**] で、[ **Workday Worker をオンプレミス Active Directory に同期** する] (または **[Workday Worker を Microsoft Entra ID に同期**する] を選択します)。
4. 次の画面の一番下までスクロールし、[ **詳細オプションの表示**] を選択します。
5. **Workday の [属性リストの編集] を選択します**。
6. 属性リストの一番下にある入力フィールドまでスクロールします。
7. [ **名前]** に、属性の表示名を入力します。
8. [ **種類]** で、属性に適切に対応する型を選択します (**文字列** が最も一般的です)。
9. **[API 式]** に、Workday Studio からコピーした XPath 式を入力します。 例: `wd:Worker/wd:Worker_Data/wd:Personal_Data/wd:Birth_Date/text()`
10. [ **属性の追加] を選択します**。

    [Image: Workday Studio のスクリーンショット。]
11. 上の **[保存]** を選択し、ダイアログボックスで **[はい** ] を選択します。 [属性マッピング] 画面がまだ開いている場合は閉じてください。
12. メインの [ **プロビジョニング** ] タブに戻り、[ **Workday Worker をオンプレミスの Active Directory に同期** する ( または **Worker を Microsoft Entra ID に同期**する)] をもう一度選択します。
13. [ **新しいマッピングの追加] を**選択します。
14. これで、新しい属性が **ソース属性** の一覧に表示されます。
15. 必要に応じて新しい属性のマッピングを追加します。
16. 完了したら、**[プロビジョニングの状態]**を**[オン]**に戻して保存してください。

#### 構成のエクスポートとインポート

[プロビジョニング構成のエクスポートとインポートに関する記事を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/export-import-provisioning-configuration)参照してください

### 個人データの管理

Active Directory 用の Workday プロビジョニング ソリューションでは、オンプレミスの Windows サーバー上にプロビジョニング エージェントをインストールする必要があります。このエージェントでは、Workday から AD への属性マッピングに応じて個人データを含む可能性があるログが Windows イベント ログに作成されます。 ユーザーのプライバシー義務を遵守するために、イベント ログを消去する Windows のスケジュールされたタスクを設定することで、48 時間を超えてイベント ログにデータが保持されないようにすることができます。

Microsoft Entra プロビジョニング サービスは、GDPR 分類の **データ プロセッサ** カテゴリに分類されます。 このサービスは、データ プロセッサ パイプラインとして、重要なパートナーやエンド コンシューマーにデータ処理サービスを提供するものです。 Microsoft Entra プロビジョニング サービスは、ユーザー データを生成せず、収集する個人データをどれにするか、およびその用途について、独立した制御はありません。 Microsoft Entra ID プロビジョニング サービスでのデータの取得、集計、分析、およびレポートは、既存のエンタープライズ データに基づいて行われます。

注

個人データの表示または削除の詳細については、GDPR サイトに [対する Windows データ主体の要求](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/gdpr-dsr-windows) に関する Microsoft のガイダンスを確認してください。 GDPR に関する一般的な情報については、 [Microsoft セキュリティ センターの GDPR セクション](https://www.microsoft.com/trust-center/privacy/gdpr-overview) と [Service Trust ポータルの GDPR セクションを参照](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted)してください。

データ保持に関しては、Microsoft Entra プロビジョニング サービスでは 30 日を超えてレポートの生成、分析の実行、または分析情報の提供を行いません。 そのため Microsoft Entra プロビジョニング サービスでは、いかなるデータも 30 日間を超えて格納、処理、保持されることはありません。 この設計は、GDPR の規制、Microsoft のプライバシー コンプライアンス規則、および Microsoft Entra ID のデータ リテンション ポリシーに準拠したものです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/provision-workday-to-entra"} -->
## Workday からプロビジョニングされた、Workday での管理対象クラウド ユーザーを管理します。

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/provision-workday-to-entra
- Summary: この記事は、Workday からユーザーとグループをプロビジョニングし、Workday で管理する方法に関するチュートリアルです。

**シナリオ:** シナリオ: Workday からプロビジョニングされた、Workday での管理対象クラウド ユーザーを管理します。

### 概要

ユーザー アカウントをプロビジョニングするために、[Microsoft Entra ユーザー プロビジョニング サービス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)を [Workday Human Resources API](https://community.workday.com/sites/default/files/file-hosting/productionapi/Human_Resources/v21.1/Get_Workers.html) と統合します。 Microsoft Entra のユーザー プロビジョニング サービスでサポートされている Workday ユーザー プロビジョニング ワークフローは、次の人事管理および ID ライフサイクル管理シナリオを自動化します。

- **新しい従業員の雇用** - Workday に新しい従業員が追加されると、Microsoft Entra ID と、必要に応じて Microsoft 365 や [Microsoft Entra ID によってサポートされているその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)でユーザー アカウントが自動的に作成され、メール アドレスが Workday に書き戻されます。
- **従業員の属性とプロファイルの更新** - Workday で従業員レコード (名前、職名、マネージャーなど) が更新されると、Microsoft Entra ID と、必要に応じて Microsoft 365 や [Microsoft Entra ID によってサポートされているその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)でユーザー アカウントが自動的に更新されます。
- **従業員の退職** - Workday で従業員が退職状態になると、Microsoft Entra ID と、必要に応じて Microsoft 365 や [Microsoft Entra ID によってサポートされているその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)でユーザー アカウントが自動的に無効になります。
- **従業員の再雇用** - Workday で従業員が再雇用されると、Microsoft Entra ID と、必要に応じて Microsoft 365 や [Microsoft Entra ID によってサポートされているその他の SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)に以前のアカウントが (設定に応じて) 自動的に再アクティブ化または再プロビジョニングされます。

#### このユーザー プロビジョニング ソリューションが最適な人は誰ですか？

この Workday から Microsoft Entra へのユーザー プロビジョニング ソリューションは、次の場合に最適です。

- Workday ユーザー プロビジョニング用に事前に構築されたクラウドベースのソリューションを求めている組織
- Workday から Microsoft Entra ID への直接ユーザー プロビジョニングを必要とする組織
- Workday から取得したデータを使用してユーザーをプロビジョニングする必要がある組織
- 電子メールに Microsoft 365 を使用している組織

### ソリューションのアーキテクチャ

このセクションでは、クラウド専用のユーザーに向けた、エンド ツー エンドのユーザー プロビジョニング ソリューションのアーキテクチャについて説明します。 2 つの関連するフローがあります。

- **権限がある人事データのフロー - Workday から Microsoft Entra ID へ:** このフローでは、最初に社員イベント (新規雇用、異動、退職など) が Workday で発生し、イベント データはその後、Microsoft Entra ID に移動します。 イベントによっては、Microsoft Entra ID での作成、更新、有効化、無効化の操作に至る可能性があります。
- **書き戻しフロー – オンプレミスの Active Directory から Workday へ:** Active Directory でアカウントの作成が完了すると、Microsoft Entra Connect を介して Microsoft Entra ID との同期が行われ、メール、ユーザー名、電話番号などの情報を Workday に書き戻すことができます。

    [Image: ワークデーのプロビジョニングの概念図]

#### エンド ツー エンドのユーザー データ フロー

1. HR チームは、Workday Employee Central で雇用者トランザクション (現職者/異動者/退職者または新規雇用/異動/退職) を実行します。
2. Microsoft Entra プロビジョニング サービスは、Workday EC からの、スケジュールされた ID の同期を実行し、オンプレミスの Active Directory との同期のために処理する必要がある変更を識別します。
3. Microsoft Entra ID プロビジョニング サービスは、変更を特定し、Microsoft Entra ID のユーザーに対して作成、更新、有効化、無効化の操作を呼び出します。
4. [Workday Writeback](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-writeback-tutorial) アプリが構成されている場合は、メール、ユーザー名、電話番号などの属性が Microsoft Entra ID から取得されます。
5. Microsoft Entra プロビジョニング サービスによって、メール、ユーザー名、および電話番号が Workday に設定されます。

### デプロイメントの計画立案

Workday から Microsoft Entra ID へのクラウド人事駆動型のユーザー プロビジョニングを構成するには、次のようなさまざまな側面をカバーするかなりの計画が必要です。

- 一致する ID の決定
- 属性マッピング
- 属性の変換
- スコープ フィルター

これらのトピックに関する包括的なガイドラインについては、[クラウド人事デプロイ計画](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision)に関するページを参照してください。

### Workday の統合システム ユーザーの構成

Workday 統合システム ユーザー アカウントとワーカー データを取得するためのアクセス許可の作成については、[統合システム ユーザーの構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#configure-integration-system-user-in-workday)に関するセクションを参照してください。

### Workday から Microsoft Entra ID へのユーザー プロビジョニングを構成する

以下のセクションでは、クラウドのみのデプロイで Workday から Microsoft Entra ID へのユーザー プロビジョニングを構成する手順について説明します。

- Microsoft Entra プロビジョニング コネクタ アプリケーションの追加と Workday への接続の作成
- Workday と Microsoft Entra の属性マッピングを構成する
- ユーザー プロビジョニングの有効化と起動

#### パート 1: Microsoft Entra プロビジョニング コネクタ アプリケーションの追加と Workday への接続の作成

**クラウド専用ユーザーの Workday から Microsoft Entra へのプロビジョニングを構成するには、次のようにします。**

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. **Entra ID**&gt;の**Enterprise apps**&gt;に移動し、**新しいアプリケーション**を選択します。
3. **[Workday to Microsoft Entra user Provisioning] (Workday から Microsoft Entra へのユーザー プロビジョニング)** を探し、ギャラリーからそのアプリを追加します。
4. アプリが追加され、アプリの詳細画面が表示されたら、 **[プロビジョニング]** を選択します。
5. **[プロビジョニング** **モード]** を **[自動]** に変更します。
6. 以下のように **[管理者の資格情報]** セクションを完了します。

    - **Workday ユーザー名** – Workday 統合システム アカウントのユーザー名にテナント ドメイン名を追加して入力します。 このようになります。username@contoso4
    - **Workday パスワード** - Workday 統合システム アカウントのパスワードを入力します
    - **Workday Web Services API URL** - テナントの Workday Web サービス エンドポイントへの URL を入力します。 URL によって、コネクタで使用される Workday Web Services API のバージョンが決まります。

        | URL 形式 | 使用される WWS API のバージョン | XPATH の変更が必要 |
        | --- | --- | --- |
        | https://####.workday.com/ccx/service/tenantName | v21.1 | いいえ |
        | https://####.workday.com/ccx/service/tenantName/Human\_Resources | v21.1 | いいえ |
        | https://####.workday.com/ccx/service/tenantName/Human\_Resources/v##.# | v##.# | はい |

        メモ

        URL にバージョン情報が指定されていない場合、アプリでは Workday Web Services (WWS) v21.1 が使用され、アプリに付属している既定の XPATH API 式の変更は必要ありません。 特定の WWS API バージョンを使用するには、URL の中にバージョン番号を指定します  例: `https://wd3-impl-services1.workday.com/ccx/service/contoso4/Human_Resources/v34.0` WWS API v30.0 以降を使用する場合は、プロビジョニング ジョブを有効にする前に、「**構成の管理**」セクションおよび &gt;を参照して、[\[属性マッピング\] -&gt; \[詳細オプション\] - \[Workday の属性リストの編集\]](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#managing-your-configuration) の下にある [\[XPATH API 式\]](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/workday-attribute-reference#xpath-values-for-workday-web-services-wws-api-v30) を更新してください。
    - **メール通知** - メール アドレスを入力し、[send email if failure occurs](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/失敗した場合にメールを送信する) チェックボックスをオンにします。
    - **[接続のテスト]** ボタンをクリックします。
    - 接続テストが成功した場合、上部の **[保存]** ボタンをクリックします。 失敗した場合は、Workday URL と資格情報が Workday で有効であることを再度確認します。

#### パート 2: Workday と Microsoft Entra の属性マッピングを構成する

このセクションでは、クラウド専用のユーザーについて、Workday から Microsoft Entra ID へのユーザー データの移動方法を構成します。

1. **[マッピング]** の [プロビジョニング] タブで、**[Microsoft Entra ID に対するワーカーの同期]** をクリックします。
2. **[ソース オブジェクト スコープ]** フィールドでは、属性ベースのフィルター セットを定義して、Microsoft Entra ID へのプロビジョニングの対象にする Workday のユーザー セットを選択できます。 既定のスコープは、"Workday のすべてのユーザー" です。 フィルターの例:

    - 例: 1000000 から 2000000 までの Worker ID を持つユーザーにスコープを設定

        - 属性:従業員ID
        - 演算子:REGEXマッチ
        - 値: (1[0-9][0-9][0-9][0-9][0-9][0-9])
    - 例:正規従業員ではなく、臨時社員のみ

        - 属性: ContingentID
        - 演算子: IS NOT NULL
3. **[対象オブジェクトのアクション]** フィールドでは、Microsoft Entra ID で実行されるアクションをグローバルにフィルター処理できます。 **作成**と**更新**が最も一般的です。
4. **[属性マッピング]** セクションでは、個別の Workday 属性を Active Directory の属性にマッピングする方法を定義できます。
5. 既存の属性マッピングをクリックして更新するか、または画面の下部にある **[新しいマッピングの追加]** をクリックして、新しいマッピングを追加します。 個々の属性マッピングは、次のプロパティをサポートしています。

    - **マッピングの種類**

        - **ダイレクト** - 変更なしで Workday 属性の値を AD 属性に書き込みます
        - **定数** - 静的な定数文字列の値を AD 属性に書き込みます
        - **式** – 1 つ以上の Workday 属性に基づいて、AD 属性にカスタム値を書き込むことができます。 [詳細については、式に関するこの記事を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data)。
    - **ソース属性** - Workday のユーザー属性。 探している属性が存在しない場合は、「[Workday のユーザー属性リストをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#customizing-the-list-of-workday-user-attributes)」を参照してください。
    - **既定値** – 省略可能。 ソース属性に空の値がある場合、マッピングではこの値が代わりに書き込まれます。 最も一般的な構成では、これを空白のままにします。
    - **ターゲット属性** – Microsoft Entra ID のユーザー属性。
    - **この属性を使用してオブジェクトを照合する** - この属性を使用して、Workday と Microsoft Entra ID 間でユーザーを一意に識別するかどうかを示します。 この値は、通常、Workday の Worker ID フィールドで設定され、一般的に Microsoft Entra ID の従業員 ID 属性 (新規) または拡張属性にマッピングされます。
    - **照合の優先順位** - 一致させる属性を複数設定できます。 複数の場合は、このフィールドで定義された順序で評価されます。 1 件でも一致が見つかると、一致する属性の評価はそれ以上行われません。
    - **このマッピングを適用する**

        - **常に** - このマッピングをユーザーの作成と更新の両方のアクションに適用します
        - **作成中のみ** - このマッピングをユーザーの作成アクションのみに適用します
6. マッピングを保存するには、[属性マッピング] セクションの上部にある **[保存]** をクリックします。

### ユーザー プロビジョニングの有効化と起動

Workday プロビジョニング アプリの構成が完了したら、プロビジョニング サービスを有効にすることができます。

ヒント

既定では、プロビジョニング サービスを有効にすると、スコープ内のすべてのユーザーに対してプロビジョニング操作が開始されます。 マッピングのエラーまたは Workday データの問題がある場合、プロビジョニング ジョブが失敗し、検疫状態になる可能性があります。 これを避けるために、ベスト プラクティスとして、すべてのユーザーの完全同期を開始する前に、**[ソース オブジェクト スコープ]** フィルターを構成し、少数のテスト ユーザーで属性マッピングをテストすることをお勧めします。 マッピングが機能し、目的の結果が得られていることを確認したら、フィルターを削除するか、徐々に拡張してより多くのユーザーを含めることができます。

1. **[プロビジョニング]** タブで、 **[プロビジョニングの状態]** を **[ON]** に設定します。
2. **[保存]** をクリックします。
3. この操作により初期同期が開始されます。これに要する時間は Workday テナントのユーザー数に応じて変わります。 進行状況バーをチェックして、同期サイクルの進行状況を追跡できます。
4. 好きなときに、Microsoft Entra 管理センターの **[プロビジョニング]** タブをチェックして、プロビジョニング サービスで実行されたアクションを確認します。 プロビジョニング ログには、Workday から読み込まれたユーザーや、その後 Microsoft Entra ID に追加または更新されたユーザーなど、プロビジョニング サービスによって実行された個々の同期イベントがすべて表示されます。
5. 最初の同期が完了すると、次に示すように、 **[プロビジョニング]** タブに監査概要レポートが書き込まれます。

[Image: プロビジョニングの進捗状況バーのスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/scenarios/sap-template"} -->
## ECMA2Host 用 SAP ECC 7 テンプレートの作成

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/sap-template
- Summary: この記事では、SAP ECC ユーザーを管理するための Web サービス ECMA コネクタ用のテンプレートを作成する方法について説明します。

このガイドでは、SAP ECC ユーザーを管理するための Web サービス Extensibility Connectivity Management Agent (ECMA) コネクタ用のテンプレートを作成するプロセスについて説明します。

### 制限事項と前提

このテンプレートでは、ユーザーを管理する方法を示します。 ECMA2Host は現在、複数値参照をサポートしていないため、Local Activity Groups、Roles、Profiles などの他のオブジェクトの種類については、このガイドでは説明しません。 パスワード操作も、このガイドの範囲外です。

このガイドでは、公開されている BAPI 関数の呼び出しに使用される SAP 内のサービス アカウントの作成については説明しません。 開発者事前に作成されたデモ アカウントが、この記事で説明する BAPI へのアクセス許可を付与するプロファイル RFC\_ALL と共に使用されることを前提としています。

Web サービス構成ツールでは、既定で SAP で公開されている WSP ポリシーとエンドポイントごとの複数のバインドの機能はサポートされていません。 SOAP 1.1 のみの WSDL と、ポリシーなしのオールインワン ドキュメント スタイル バインドが必要です。

このテンプレートで使用される SAP ECC BAPI 関数:

- BAPI\_USER\_GETLIST - このシステムに接続されているすべてのユーザーの一覧を取得します。
- BAPI\_USER\_GETDETAIL - 特定のユーザーの詳細を取得します。
- BAPI\_USER\_CREATE1 - ユーザーを作成します。
- BAPI\_USER\_DELETE - ユーザーを削除します。
- BAPI\_USER\_CHANGE - ユーザーを更新します。

このガイドのすべての SAP ユーザー プロパティは、単一値のプロパティとして扱われます。

使用されるプログラミング言語は Visual Basic です。

### Web サービス エンドポイントの定義とスキーマの作成

インポート ワークフローやエクスポート ワークフローを設計する前に、テンプレートを作成し、SOAP インターフェイス経由で公開される SAP BAPI 関数を使用してエンドポイントを定義する必要があります。 次に、ECMA2 オブジェクトのスキーマを作成し、そのプロパティをこのテンプレートで使用できます。

1. "C:\Program Files\Microsoft ECMA2Host\Web サービス構成ツール" フォルダーから、Web サービス構成ツールを起動 **wsconfigTool.exe**
2. File-New メニューの [Create new SOAP Project]\(新しい SOAP プロジェクトの作成\) を選択します

[Image: SOAP プロジェクトの作成のスクリーンショット。]

1. [SOAP プロジェクト] を選択し、[新しい Web サービスの追加] を選択します。

[Image: 新しい Web サービスの追加のスクリーンショット。]

1. Web サービスに「SAPECC」という名前を付け、発行された WSDL をダウンロードするための URL を指定し、名前空間として「SAPECC」と入力します。 Web サービス名は、テンプレート内でこの Web サービスを他の Web サービスと区別するのに役立ちます。 名前空間は、クラスの生成に使用される Microsoft .NET 名前空間の名前を定義します。 SAP 管理者の指示がない限り、基本認証モードを選択します。 [次へ] を選択します。

[Image: Web サービスの名前付けのスクリーンショット。]

1. SAP ECC エンドポイントに接続するための資格情報を指定します。 [次へ] を選択します。
2. エンドポイントと操作ページで、BAPI が表示されていることを確認し、[完了] を選択します。

Note

複数のエンドポイントが表示される場合は、SOAP 1.2 と SOAP 1.1 の両方のバインドが有効になります。 これにより、コネクタが失敗します。 SOAMANAGER でバインド定義を変更し、1 つだけ保持します。 次に、Web サービスを追加し直します。

[Image: BAPI のスクリーンショット。]

1. プロジェクトを C:\Program Files\Microsoft ECMA2Host\Service\ECMA フォルダーに保存します。
2. [オブジェクトタイプ]タブを選択し、ユーザオブジェクトタイプを追加することを選択します。 [OK] を選択します。
3. [オブジェクトの種類] タブを展開し、[ユーザーの種類の定義] を選択します。

[Image: オブジェクトの種類のスクリーンショット。]

1. スキーマに次の属性を追加し、アンカーとして userName を選択します。

[Image: 属性の追加のスクリーンショット。]

1. プロジェクトを保存します。

| 名前 | タイプ | アンカー |
| --- | --- | --- |
| city | 文字列 |  |
| 会社 | 文字列 |  |
| 部署 | 文字列 |  |
| メール | 文字列 |  |
| expirationTime | 文字列 |  |
| firstName | 文字列 |  |
| lastName | 文字列 |  |
| middleName | 文字列 |  |
| telephoneNumber | 文字列 |  |
| jobTitle | 文字列 |  |
| userName | 文字列 | checked |

### フル インポート ワークフローの作成

インポート ワークフローは、ECMA2Host では省略可能ですが、既存の SAP ユーザーを ECMA2Host メモリ内キャッシュにインポートし、プロビジョニング中に重複するユーザーが作成されないようにすることができます。

インポート ワークフローを作成しない場合、コネクタはエクスポート専用モードで動作し、ECMA2Host は常にユーザー の作成操作 発行します(既存のユーザーに対しても)。 これにより、エクスポート ワークフローで重複が処理されない限り、標準 SAP BAPI を使用すると、エラーや重複が発生する可能性があります。

SAP ECC には、前回の読み取り以降に行われた変更を読み取るための組み込みメカニズムは用意されていません。

そのため、フル インポート ワークフローのみを実装しています。 パフォーマンス上の理由から差分インポートを実装する必要がある場合は、SAP 管理者に BAPI の一覧を確認し、SOAP Web サービスとして公開してください。 次に、説明されている次のアプローチと、前回成功した実行のタイムスタンプを含む customData プロパティを使用して、差分インポート ワークフローを実装します。

SAP ECC には、プロパティを持つユーザーの一覧を取得するための BAPI 関数がいくつか用意されています。

- BAPI\_USER\_GETLIST - このシステムに接続されているすべてのユーザーの一覧を取得します。
- BAPI\_USER\_GETDETAIL - 特定のユーザーの詳細を取得します。

このテンプレートで SAP ECC から既存のユーザーを取得するには、これら 2 つの BAPI のみが使用されます。

1. [オブジェクトの種類] -&gt; [ユーザー] -&gt; [インポート] -&gt; [フル インポート] ワークフローに移動し、右側の Sequence アクティビティを [ワークフロー デザイナー] ウィンドウにドラッグ アンド ドロップします。
2. 左下にある [変数] ボタンを見つけて選択し、このシーケンス内で定義されている変数の一覧を展開します。
3. 次の変数を追加します。 SAP WSDL から生成された変数型を選択するには、[Browse for Types] を選択し、生成された  を展開してから、SAPECC 名前空間を展開します。

| 名前 | 変数の種類 | Scope | 既定値 |
| --- | --- | --- | --- |
| selRangeTable | SAPECC.TABLE\_OF\_BAPIUSSRGE | シークエンス | 新しい TABLE\_OF\_BAPIUSSRGE が {.item = new BAPIUSSRGE(){new BAPIUSSRGE}} を使用して作成されます。 |
| getListRetTable | SAPECC.TABLE\_OF\_BAPIRET2 | シークエンス | 新しいTABLE\_OF\_BAPIRET2 |
| PageSize | Int32 | シークエンス | 200 |
| returnedSize | Int32 | シークエンス |  |
| usersTable | SAPECC.TABLE\_OF\_BAPIUSNAME | シークエンス | new TABLE\_OF\_BAPIUSNAME() |

[Image: フル インポート操作ワークフローのスクリーンショット。]

1. ツールボックスから、シーケンス アクティビティ内の 4 つの Assign アクティビティをドラッグ アンド ドロップし、次の値を設定します。

```
selRangeTable.item(0).PARAMETER = "USERNAME"
selRangeTable.item(0).SIGN = "I" selRangeTable.item(0).OPTION = "GT" selRangeTable.item(0).LOW = ""
```

これらのパラメーターは、BAPI\_USER\_GETLIST 関数の呼び出しと改ページ位置の自動修正の実装に使用されます。

[Image: フル インポート ワークフローのスクリーンショット。]

1. 改ページ位置の自動修正を実装するには、最後の Assign 操作の後に、ツールボックスから、Sequence アクティビティ内の DoWhile アクティビティをドラッグ アンド ドロップします。
2. 右側のウィンドウで [プロパティ] タブに切り替え、DoWhile にこの条件を入力します

- サイクル: `returnedSize = pageSize`

[Image: [returnedsize] 画面のスクリーンショット。]

1. 変数を選択し、既定値が 0 の DoWhile サイクル内に int32 型の currentPageNumber プロパティを追加します。

[Image: dowhile 画面のスクリーンショット。]

1. 省略可能な手順: Delta インポート ワークフローを実装する予定の場合は、DoWhile サイクルの後に、ツールボックスから Assign アクティビティを Sequence アクティビティにドラッグ アンド ドロップします。 次の値を設定します:

- `customData(schemaType.Name + "_lastImportTime") = DateTimeOffset.UtcNow.Ticks.ToString()` これにより、最後の完全インポートが実行された日付と時刻が保存され、このタイムスタンプは後で Delta Import ワークフローで使用できます。

[Image: customdata 画面のスクリーンショット。]

1. ツールボックスから、DoWhile アクティビティ内の Sequence アクティビティをドラッグ アンド ドロップします。 その Sequence アクティビティに WebServiceCall アクティビティをドラッグ アンド ドロップし、SAPECC サービス名、ZSAPCONNECTORWS エンドポイント、BAPI\_USER\_GETLIST 操作を選択します。

[Image: dowhile シーケンスのスクリーンショット。]

1. [引数] ボタンを選択して、次のように Web サービス呼び出しのパラメーターを定義します。

| 名前 | 方向 | タイプ | 値 |
| --- | --- | --- | --- |
| MAX\_ROWS | In | Int32 | PageSize |
| MAX\_ROWSSpecified | In | ブール値 | True |
| RETURN | /アウトの選択 | TABLE\_OF\_BAPIRET2 | getListRetTable |
| SELECTION\_EXP | /アウトの選択 | TABLE\_OF\_BAPIUSSEXP |  |
| SELECTION\_RANGE | /アウトの選択 | TABLE\_OF\_BAPIUSSRGE | selRangeTable |
| USERLIST | /アウトの選択 | TABLE\_OF\_BAPIUSNAME | usersTable |
| WITH\_USERNAME | In | String |  |
| ROWS | Out | Int32 | returnedSize |

1. [OK] を選択します。 警告記号が表示されなくなります。 usersTable 変数に格納されているユーザーの一覧。 SAP は 1 回の応答でユーザーの完全なリストを返さないため、ページの切り替え中に改ページ位置の自動修正を実装し、この関数を複数回呼び出す必要があります。 その後、インポートされたすべてのユーザーについて、別の呼び出しを行って、そのユーザーの詳細を取得する必要があります。 つまり、ユーザー数が 1,000 人でページ サイズが 200 のランドスケープの場合、Web サービス コネクタは 5 回の呼び出しを行ってユーザーのリストを取得し、1,000 回の個別呼び出しを行ってユーザーの詳細を取得します。 パフォーマンスを向上させるには、SAP チームに、すべての用途とそのプロパティを一覧表示するカスタム BAPI プログラムを開発するよう依頼します。 これにより、1,000 個の個別の呼び出しを行う必要が回避され、その BAPI 関数が SOAP WS エンドポイント経由で公開されます。
2. ツールボックスから、WebServiceCall アクティビティの後に DoWhile アクティビティ内の IF アクティビティをドラッグ アンド ドロップします。 空ではない応答とエラーがないことを確認するには、次の条件を指定します: `IsNothing(getListRetTable.item) OrElse getListRetTable.item.Count(Function(errItem) errItem.TYPE.Equals("E") = True) = 0`
3. ツールボックスから、Throw アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップして、インポートに失敗した場合にエラーをスローします。 [プロパティ] タブに切り替え、Throw アクティビティの Exception プロパティに次の式を入力します: `New Exception(getListRetTable.item.First(Function(retItem) retItem.TYPE.Equals("E")).MESSAGE)`

[Image: Exception プロパティのスクリーンショット。]

1. インポートされたユーザーのリストを処理するには、ForEachWithBodyFactory アクティビティをツールボックスから IF アクティビティの Then ブランチにドラッグ アンド ドロップします。 [プロパティ] タブに切り替えて、TypeArgument として SAPECC.BAPIUSNAME を選択します。 [...] ボタンを選択し、values プロパティに次の式を入力します: `if(usersTable.item,Enumerable.Empty(of BAPIUSNAME)())`

[Image: IF アクティビティのスクリーンショット。]

1. ツールボックスから、ForEach アクティビティ内の Sequence アクティビティをドラッグ アンド ドロップします。 このシーケンス アクティビティ ウィンドウをアクティブにして、[変数] ボタンを選択し、次の変数を定義します。

| 名前 | 変数の種類 | Scope | 既定値 |
| --- | --- | --- | --- |
| 会社 | SAPECC.BAPIUSCOMP | シークエンス | new BAPIUSCOMP() |
| address | SAPECC.BAPIADDR3 | シークエンス | new BAPIADDR3() |
| defaults | SAPECC.BAPIDEFAUL | シークエンス | new BAPIDEFAUL() |
| logondata | SAPECC.BAPILOGOND | シークエンス | new BAPILOGOND() |
| getDetailRetTable | SAPECC.TABLE\_OF\_BAPIRET2 | シークエンス | new TABLE\_OF\_BAPIRET2() |

IF アクティビティは次のように表示されます。

[Image: Foreach を含む IF アクティビティのスクリーンショット。]

1. CreateCSEntryChangeScope アクティビティを Sequence アクティビティにドラッグ アンド ドロップします。 DN プロパティに、schemaType.Name & の項目を入力します。USERNAME。 [CreateAnchorAttribute AnchorValue] フィールドに、item.username と入力します。

[Image: CreateCSEntryChangeScope のスクリーンショット。]

1. 各ユーザーの詳細を取得するには、ツールボックスから、CreateAnchorAttribute アクティビティの直前の Sequence アクティビティに WebServiceCall アクティビティをドラッグ アンド ドロップします。 SAPECC サービス名、ZSAPCONNECTORWS エンドポイント、BAPI\_USER\_GET\_DETAIL 操作を選択します。 [引数] ボタンを選択して、次のように Web サービス呼び出しのパラメーターを定義します。

| 名前 | 方向 | タイプ | 値 |
| --- | --- | --- | --- |
| RETURN | /アウトの選択 | TABLE\_OF\_BAPIRET2 | getDetailRetTable |
| USERNAME | In | String | item.username |
| 住所 | Out | BAPIADDR3 | address |
| COMPANY | Out | BAPIUSCOMP | 会社 |
| DEFAULTS | Out | BAPIUSDEFAUL | defaults |
| LOGONDATA | Out | BAPILOGOND | logonData |
| WITH\_USERNAME | In | String |  |
| ROWS | Out | Int32 | returnedSize |

1. [OK] を選択します。 警告記号が表示されなくなります。 ユーザーの詳細は、上記に一覧表示された変数に格納されます。 IF アクティビティは次のように表示されます。

[Image: パラメーターのスクリーンショット。]

1. BAPI\_USER\_GET\_DETAIL 操作の結果を確認するには、ツールボックスから、IF アクティビティをドラッグ アンド ドロップし、WebServiceCall アクティビティと CreateAnchorAttribute アクティビティの間にある Sequence アクティビティに配置します。 次の条件を入力します: `IsNothing(getDetailRetTable.item) OrElse getDetailRetTable.item.Count(Function(errItem) errItem.TYPE.Equals("E") = True) = 0`

見つからないユーザーの詳細は致命的なイベントとして扱われる必要はないため、このエラーを表示し、他のユーザーの処理を続行できます。 Sequence アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップします。 新しい Sequence アクティビティに Log アクティビティを追加します。 [プロパティ] タブに切り替え、レベル プロパティを [高] に、[タグ] を [追跡] に変更します。 LogText プロパティに次を入力します: `string.Join("\n", getDetailRetTable.item.Select (Function(item) item.MESSAGE ))`

1. Sequence アクティビティを IF アクティビティの Then ブランチにドラッグ アンド ドロップします。 既存の CreateAnchorAttribute アクティビティを、IF アクティビティの Then ブランチ内の Sequence アクティビティにドラッグ アンド ドロップします。 ForEach アクティビティは次のように表示されます。

[Image: ForEach のスクリーンショット。]

1. city、company、department、email などのユーザーの各プロパティについては、CreateAnchorAttribute アクティビティの後に IF アクティビティを追加し、`Not string.IsNullOrEmpty(address.city)` などの条件を入力し、その IF アクティビティの Then ブランチに CreateAttributeChange アクティビティを追加して、空ではない値を確認します。

[Image: CreateAttributeChange のスクリーンショット。]

たとえば、次のマッピング テーブルを使用して、すべてのユーザー プロパティに CreateAttributeChange アクティビティを追加します。

| ECMA User プロパティ | SAP プロパティ |
| --- | --- |
| city | address.city |
| 部署 | address.department |
| 会社 | company.company |
| メール | address.e\_mail |
| firstName | address.firstName |
| lastName | address.lastName |
| middleName | address.middleName |
| jobTitle | address.function |
| expirationTime | logonData.GLTGB |
| telephoneNumber | address.TEL1\_NUMBR |

1. 最後に、SetImportStatusCode アクティビティを最後の CreateAttributeChange アクティビティの後に追加します。 Then ブランチで ErrorCode を Success に設定します。 もう 1 つの SetImportStatus コード アクティビティを Else ブランチに追加し、ErrorCode を ImportErrorCustomContinueRun に設定します。

[Image: SetImportStatusCode のスクリーンショット。]

1. DoWhile サイクルが次のようになるように、ForEach アクティビティ内の Sequence アクティビティを折りたたみます。

[Image: DoWhile サイクルのスクリーンショット。]

1. ユーザーの次のページを取得するには、`selRangeTable.item(0).LOW` プロパティを更新します。 IF アクティビティを DoWhile 内の Sequence アクティビティにドラッグ アンド ドロップします。 既存の IF アクティビティの後に配置します。 条件として、returnedSize&gt;0 と入力します。 IF アクティビティの Then ブランチに Assign アクティビティを追加し、`selRangeTable.item(0).LOW` を `usersTable.item(returnedSize-1).username` に設定します。

[Image: DoWhile final のスクリーンショット。]

Full Import ワークフローの定義を完了しました。

### Export Add ワークフローの作成

SAP ECC でユーザーを作成するには、BAPI\_USER\_CREATE1 プログラムを呼び出し、アカウント名と初期パスワードを含むすべてのパラメーターを指定します。 SAP 側でアカウント名を生成する必要がある場合は、SAP 管理者に相談し、新しく作成されたユーザー アカウントの userName プロパティを返すカスタム BAPI 関数を使用します。

このガイドでは、ライセンス、ローカルまたはグローバルのアクティビティ グループ、システム、またはプロファイルの割り当てについては説明していません。 SAP 管理者に相談し、必要に応じてこのワークフローを変更してください。

Exprt ワークフローに改ページ位置の自動修正を実装する必要はありません。 ワークフロー コンテキスト内で使用できる objectToExport オブジェクトは 1 つのみです。

1. [オブジェクトの種類] -&gt; [ユーザー] -&gt; [エクスポート] -&gt; [追加] ワークフローに移動し、右側のツールボックスから、Sequence アクティビティをワークフロー デザイナー ウィンドウにドラッグ アンド ドロップします。
2. 左下にある [変数] ボタンを見つけて選択し、このシーケンス内で定義されている変数の一覧を展開します。
3. 次の変数を追加します。 SAP WSDL から生成された変数型を選択するには、[Browse for Types] を選択し、生成された  を展開してから、SAPECC 名前空間を展開します。 これにより、BAPI\_USER\_CREATE1 プログラムで使用されるデータ構造が初期化されます。

| 名前 | 変数の種類 | Scope | 既定値 |
| --- | --- | --- | --- |
| address | SAPECC.BAPIADDR3 | シークエンス | new BAPIADDR3() |
| userName | String | シークエンス |  |
| パスワード | SAPECC.BAPIPWD | シークエンス | new BAPIPWD() |
| 会社 | SAPECC.BAPIUSCOMP | シークエンス | new BAPIUSCOMP() |
| defaults | SAPECC.BAPIDEFAUL | シークエンス | new BAPIDEFAUL() |
| logOnData | SAPECC.BAPILOGOND | シークエンス | new BAPILOGOND() |
| bapiret2Table | SAPECC.TABLE\_OF\_BAPIRET2 | シークエンス | new TABLE\_OF\_BAPIRET2() |

[Image: Export Add ワークフローのスクリーンショット。]

1. userName プロパティを不変 ID であるアンカーとして定義したので、エクスポート オブジェクトのアンカーのコレクションから userName 値を抽出する必要があります。 ForEachWithBodyFactory アクティビティを、ツールボックスから Sequence アクティビティにドラッグ アンド ドロップします。 **item** の変数名を **anchor** に置き換え、[プロパティ] に切り替えて、`Microsoft.MetadirectoryServices.AnchorAttribute` の TypeArgument を選択します。 [値] フィールドに「`objectToExport.AnchorAttributes`」と入力します。

[Image: Export add シーケンスのスクリーンショット。]

1. userName アンカーの文字列の値を抽出するには、ForEach アクティビティに Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ ウィンドウで、スイッチ `Microsoft.IdentityManagement.MA.WebServices.Activities.Extensions.AnchorAttributeNameWrapper` 種類を選択します。 次の式の値を入力します: New AnchorAttributeNameWrapper(anchor.Name)
2. [スイッチ] アクティビティの [新しいケース領域の追加] を選択します。 Case の値として userName を入力します。 Assign アクティビティを userName ケースの本文にドラッグ アンド ドロップし、userName 変数に anchor.Value.ToString() を割り当てます。

[Image: new case のスクリーンショット。]

1. これで、エクスポートされたオブジェクト アンカー プロパティから userName 値を抽出したので、他の SAP ユーザーの詳細を含む company、defaults、address、logon data など、他の構造を入力する必要があります。 これを行うには、属性の変更のコレクションを循環させます。
2. ForEach アクティビティを折りたたみ、既存の ForEach アクティビティの後の Sequence アクティビティに、別の ForEachWithBothFactory アクティビティをドラッグ アンド ドロップします。 **item** 変数名を **attributeChange** に置き換え、[プロパティ] に切り替えて、`Microsoft.MetadirectoryServices.AttributeChange` の TypeArgument を選択します。 [値] フィールドに「`objectToExport.AttributeChanges`」と入力します。

[Image: 新しい Sequence のスクリーンショット。]

1. ForEach アクティビティの Body に Switch アクティビティをドラッグ アンド ドロップします。
2. ポップアップ メニューで[`Microsoft.IdentityManagement.MA.WebServices.Activities.Extensions.AttributeNameWrapper`]を選択し、[OK]を選択します。
3. 次の式を入力します: New AttributeNameWrapper(attributeChange.Name) Switch アクティビティの右上隅に、スキーマで定義され、プロパティに割り当てられていない未処理の属性に関する警告アイコンが表示されます。
4. [切り替え] アクティビティの [新しいケース領域の追加] を選択し、ケース値として **を入力し、市区町村**を指定します。
5. このケースの Body に、Assign アクティビティをドラッグ アンド ドロップします。 address.city に `attributeChange.ValueChanges(0).Value.ToString()` を割り当てます。

[Image: New export とワークフローのスクリーンショット。]

1. その他の不足しているケースと割り当てを追加します。 このマッピング テーブルをガイドとして使用してください。

| ケース | 譲渡 |
| --- | --- |
| city | address.city = attributeChange.ValueChanges(0)Value.ToString() |
| 会社 | company.company = attributeChange.ValueChanges(0)Value.ToString() |
| 部署 | address.department = attributeChange.ValueChanges(0)Value.ToString() |
| メール | address.e\_mail = attributeChange.ValueChanges(0)Value.ToString() |
| expirationTime | logOnData.GLTGB = attributeChange.ValueChanges(0)Value.ToString() |
| firstname | address.firstname = attributeChange.ValueChanges(0)Value.ToString() |
| lastName | address.lastname = attributeChange.ValueChanges(0)Value.ToString() |
| middleName | address.middlename = attributeChange.ValueChanges(0)Value.ToString() |
| telephoneNumber | 住所。TEL1\_Numbr = attributeChange.ValueChanges(0)Value.ToString() |
| jobTitle | address.function = attributeChange.ValueChanges(0)Value.ToString() |
| export\_password | パスワード。BAPIPWD1 = attributeChange.ValueChanges(0)Value.ToString() |

ここでは、export\_passwordは、常にスキーマで定義され、作成されるユーザーの初期パスワードを渡すために使用できる特殊な仮想属性です。

[Image: ケースのスクリーンショット。]

1. ForEach アクティビティを折りたたみ、2 番目の ForEach アクティビティの後のシーケンス アクティビティに IF アクティビティをドラッグ アンド ドロップして、「ユーザー要求の作成」を送信する前に、ユーザーのプロパティを検証します。 空でない値は、ユーザー名、姓、初期パスワードの 3 つ以上必要です。 次の条件を入力します: `(String.IsNullOrEmpty(address.lastname) = False ) AND (String.IsNullOrEmpty(userName) = False) AND (String.IsNullOrEmpty(password.BAPIPWD1) = False)`
2. IF アクティビティの Else ブランチで、不足している内容に応じて異なるエラーをスローするため、もう 1 つの IF アクティビティを追加します。 条件値 String.IsNullOrEmpty(userName) を入力します。 `CreateCSEntryChangeResult` アクティビティを 2 番目の IF アクティビティの両方のブランチにドラッグ アンド ドロップし、`ExportErrorMissingAnchorComponent` と`ExportErrorMissingProvisioningAttribute` の ErrorCode を設定します。

[Image: 2 番目の IF アクティビティのスクリーンショット。]

1. 最初の IF アクティビティの空の Then ブランチに Sequence アクティビティをドラッグ アンド ドロップします。 Sequence アクティビティ内で WebSeviceCall アクティビティをドラッグ アンド ドロップします。 SAPECC サービス名、ZSAPCONNECTORWS エンドポイント、およびBAPI\_USER\_CREATE1 操作を選択します。 [引数] ボタンを選択して、次のように Web サービス呼び出しのパラメーターを定義します。

| 名前 | 方向 | タイプ | 値 |
| --- | --- | --- | --- |
| 住所 | In | BAPIADDR3 | address |
| COMPANY | In | BAPIUSCOMP | 会社 |
| DEFAULTS | In | BAPIDEFAUL | defaults |
| LOGONDATA | In | BAPILOGOND | logOnData |
| PASSWORD | In | BAPIPWD | パスワード |
| RETURN | In-Out | TABLE\_OF\_BAPIRET2 | bapiret2Table |
| SELF\_REGISTER | In | String | "X" |
| USERNAME | In | String | userName |

1. [OK] を選択します。 警告記号が表示されなくなります。

[Image: パラメーターの後のワークフローのスクリーンショット。]

1. ユーザー要求の作成結果を処理するには、WebServiceCall アクティビティの後の Sequence アクティビティ内で IF アクティビティをドラッグ アンド ドロップします。 次の条件を入力します: `IsNothing (bapiret2Table.item) OrElse bapiret2Table.item.Count(Function(errItem) errItem.TYPE.Equals("E") = True) <> 0`
2. エラーが発生しない場合は、エクスポート操作が正常に完了したと想定し、成功状態の CSEntryChangeResult を作成して、このオブジェクトのエクスポートが成功したことを示します。 CreateCSEntryChangeResult アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップし、成功エラー コード を選択します。
3. 省略可能: Web サービス呼び出しが、ユーザーの生成されたアカウント名を返す場合は、エクスポートされたオブジェクトのアンカー値を更新する必要があります。 これを行うには、`CreateAttrubuteChange` アクティビティ内の `CreateCSEntryChangeResult` アクティビティをドラッグ アンド ドロップし、[ユーザー名の追加] を選択します。 次に、`CreateValueChange` アクティビティ内の `CreateAttributeChange` アクティビティをドラッグ アンド ドロップし、Web サービス呼び出しアクティビティによって設定された変数名を入力します。 このガイドでは、エクスポート時に更新されない userName 変数を使用します。

[Image: 更新されたシーケンス フローのスクリーンショット。]

1. エクスポートの追加ワークフローの最後の手順は、エクスポート エラーを処理してログに記録することです。 シーケンス アクティビティを IF アクティビティの空の Then ブランチにドラッグ アンド ドロップします。
2. ログ アクティビティをシーケンス アクティビティにドラッグ アンド ドロップします。 [プロパティ] タブに切り替え、LogText の値として `bapiret2Table.item.First(Function(retItem) retItem.TYPE.Equals("E"))`.MESSAGE を入力します。 高いログレベルとトレース タグを維持します。 これにより、詳細トレースが有効になっているときに、エラー メッセージが ConnectorsLog または ECMA2Host イベント ログに記録されます。
3. Log アクティビティの後の Sequence アクティビティ内に、Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ ウィンドウで、スイッチ値の文字列型を選択します。 式 `bapiret2Table.item.First(Function(retItem) retItem.TYPE.Equals("E")).NUMBER` を入力します。
4. 既定のケースを選択し、CreateCSEntryChangeResult アクティビティをこのケースの本文にドラッグ アンド ドロップします。 ExportErrorInvalidProvisioningAttributeValue エラー コードを選択します。

[Image: ワークフローの新しい更新のスクリーンショット。]

1. [新しいケースの追加] 領域を選択し、ケース値として 224 を入力します。 `CreateCSEntryChangeResult` アクティビティをこのケースの本文にドラッグ アンド ドロップします。 `ExportErrorCustomContinueRun` エラーコードを選択します。

[Image: ワークフローの最終更新のスクリーンショット。]

エクスポート追加ワークフローの定義が完了しました。

### エクスポート削除ワークフローの作成

SAP ECC でユーザーを削除するには、BAPI\_USER\_DELETEプログラムを呼び出し、接続システムで削除するアカウント名を指定します。 このシナリオが必須かどうかを判断するには、SAP 管理者に問い合わせてください。 ほとんどの場合、SAP ECC アカウントは削除されませんが、履歴レコードを保持するために期限切れに設定されます。

このガイドでは、SAP の一般ユーザー管理システム、接続されたシステムからのユーザーのプロビジョニング解除、ライセンスの失効などに関連するシナリオについては説明しません。

Exprt ワークフローに改ページ位置の自動修正を実装する必要はありません。 ワークフロー コンテキスト内で使用できる objectToExport オブジェクトは 1 つのみです。

1. [オブジェクトの種類] -&gt; [ユーザー] -&gt; [エクスポート] -&gt; [ワークフローの削除] に移動し、右側の Sequence アクティビティをワークフロー デザイナー ウィンドウにドラッグ アンド ドロップします。
2. 左下にある [変数] ボタンを見つけて選択し、このシーケンス内で定義されている変数の一覧を展開します。
3. 次の変数を追加します。 SAP WSDL から生成された変数型を選択するには、[Browse for Types] を選択し、生成された  を展開してから、SAPECC 名前空間を展開します。 これにより、BAPI\_USER\_DELETE プログラムで使用されるデータ構造を初期化されます。

| 名前 | 変数の種類 | Scope | 既定値 |
| --- | --- | --- | --- |
| userName | String | シークエンス |  |
| bapiret2Table | SAPECC.TABLE\_OF\_BAPIRET2 | シークエンス | new TABLE\_OF\_BAPIRET2() |

1. userName プロパティを不変 ID であるアンカーとして定義したので、エクスポート オブジェクトのアンカーのコレクションから userName 値を抽出する必要があります。 ForEachWithBodyFactory アクティビティを、ツールボックスから Sequence アクティビティにドラッグ アンド ドロップします。 **item** の変数名を **anchor** に置き換え、[プロパティ] に切り替えて、`Microsoft.MetadirectoryServices.AnchorAttribute` の TypeArgument を選択します。 [値] フィールドに「`objectToExport.AnchorAttributes`」と入力します。

[Image: エクスポート削除操作ワークフローのスクリーンショット。]

1. userName アンカーの文字列の値を抽出するには、ForEach アクティビティに Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ ウィンドウで、スイッチ `Microsoft.IdentityManagement.MA.WebServices.Activities.Extensions.AnchorAttributeNameWrapper` 種類を選択します。 式の値を入力します: New `AnchorAttributeNameWrapper(anchor.Name)`。 [スイッチ] アクティビティの [新しいケース領域の追加] を選択します。 Case の値として userName を入力します。 Assign アクティビティを userName ケース本文にドラッグ アンド ドロップし、 `anchor.Value.ToString()` を userName 変数に割り当てます。
2. ForEach アクティビティの後の Sequence アクティビティ内で WebSeviceCall アクティビティをドラッグ アンド ドロップします。 SAPECC サービス名、ZSAPCONNECTORWS エンドポイント、およびBAPI\_USER\_DELETE操作を選択します。 [引数] ボタンを選択して、次のように Web サービス呼び出しのパラメーターを定義します。

| 名前 | 方向 | タイプ | 値 |
| --- | --- | --- | --- |
| RETURN | /アウトの選択 | TABLE\_OF\_BAPIRET2 | bapiret2Table |
| USERNAME | In | String | userName |

1. [OK] を選択します。 警告記号が表示されなくなります。

[Image: 更新された削除操作ワークフローのスクリーンショット。]

1. ユーザー削除のリクエストの結果を処理するには、WebServiceCall アクティビティの後の Sequence アクティビティ内に IF アクティビティをドラッグ アンド ドロップします。 次の条件を入力します: `If(bapiRet2Table.item, Enumerable.Empty(Of BAPIRET2)()).Count(Function(errItem) errItem.TYPE.Equals("E") = True) <> 0`
2. エラーが発生しない場合は、削除操作が正常に完了したと見なし、成功ステータスの`CSEntryChangeResult` を作成して、このオブジェクトのエクスポートが成功したことを示します。 `CreateCSEntryChangeResult` アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップし、成功エラー コードを選択します。

[Image: エクスポート削除ワークフローのスクリーンショット。]

1. エクスポート削除ワークフローの最後の手順は、エクスポート エラーを処理してログに記録することです。 シーケンス アクティビティを IF アクティビティの空の Then ブランチにドラッグ アンド ドロップします。
2. ログ アクティビティをシーケンス アクティビティにドラッグ アンド ドロップします。 [Properties] タブに切り替えて、LogText 値として `bapiRetTable.item.First(Function(retItem) retItem.TYPE.Equals("E")= True).MESSAGE`を入力します。 高いログレベルとトレース タグを維持します。 これにより、詳細トレースが有効な場合に、エラー メッセージが ConnectorsLog または ECMA2Host イベント ログに記録されます。
3. Log アクティビティの後の Sequence アクティビティ内に、Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ ウィンドウで、スイッチ値の文字列型を選択します。 式 `bapiret2Table.item.First(Function(retItem) retItem.TYPE.Equals("E")).NUMBER` を入力します。
4. 既定のケースを選択し、CreateCSEntryChangeResult アクティビティをこのケースの本文にドラッグ アンド ドロップします。 ExportErrorSyntaxViolation エラー コードを選択します。

[Image: エクスポート削除操作ワークフローの更新のスクリーンショット。]

1. [新しいケースの追加] 領域を選択し、ケース値として 124 を入力します。 `CreateCSEntryChangeResult` アクティビティをこのケースの本文にドラッグ アンド ドロップします。 `ExportErrorCustomContinueRun` エラーコードを選択します。

[Image: 最終的なエクスポート削除操作ワークフローのスクリーンショット。]

エクスポート削除ワークフローの定義が完了しました。

### エクスポート置換ワークフローの作成

SAP ECCでユーザーを更新するには、BAPI\_USER\_CHANGEプログラムを呼び出し、アカウント名を含む、変更のない情報を含むすべてのユーザーの詳細を含む全パラメーターを指定します。 「Replace]すべてのユーザー プロパティが提供される場合の ECMA2 エクスポート モードは、「Replace]と呼ばれます。 これに対し、AttributeUpdate のエクスポート モードでは、変更される属性のみが提供されるため、一部のユーザー プロパティが空の値で上書きされる可能性があります。 したがって、Webservice コネクタでは常にオブジェクト置換エクスポート モードが使用され、コネクタがエクスポート タイプ: 置換に構成されていることを想定しています。

エクスポート置換ワークフローは、エクスポートの追加ワークフローとほぼ同じです。 唯一の違いは、BAPI\_USER\_CHANGE プログラムに addressX や companyX などの追加パラメーターを指定する必要がある点です。 addressX の末尾にある X は、アドレスの構造に変更が含まれていることを示します。

1. [オブジェクトの種類] -&gt; [ユーザー] -&gt; [エクスポート] -&gt; [ワークフローの置換] に移動し、右側のツールボックスから Sequence アクティビティをワークフロー デザイナー ウィンドウにドラッグ アンド ドロップします。
2. 左下にある [変数] ボタンを見つけて選択し、このシーケンス内で定義されている変数の一覧を展開します。
3. 次の変数を追加します。 SAP WSDL から生成された変数型を選択するには、[Browse for Types] を選択し、生成された  を展開してから、SAPECC 名前空間を展開します。 これにより、BAPI\_USER\_CHANGE プログラムで使用されるデータ構造が初期化されます。

| 名前 | 変数の種類 | Scope | 既定値 |
| --- | --- | --- | --- |
| userName | String | シークエンス |  |
| bapiret2Table | SAPECC.TABLE\_OF\_BAPIRET2 | シークエンス | new TABLE\_OF\_BAPIRET2() |
| addressX | SAPECC.BAPIADDR3X | シークエンス | new BAPIADDR3X() |
| address | SAPECC.BAPIADDR3 | シークエンス | new BAPIADDR3() |
| companyX | SAPECC. BAPIUSCOMX | シークエンス | new BAPIUSCOMX() |
| 会社 | SAPECC.BAPIUSCOMP | シークエンス | new BAPIUSCOMP() |
| defaultsX | SAPECC.BAPIDEFAX | シークエンス | new BAPIDEFAX() |
| defaults | SAPECC.BAPIDEFAUL | シークエンス | new BAPIDEFAUL() |
| logOnDataX | SAPECC.BAPILOGONX | シークエンス | new BAPILOGONX() |
| logOnData | SAPECC.BAPILOGOND | シークエンス | new BAPILOGOND() |

エクスポート置換ワークフローは次のようになります。

[Image: 置換操作ワークフローの開始のスクリーンショット。]

1. userName プロパティを不変 ID であるアンカーとして定義したので、エクスポート オブジェクトのアンカーのコレクションから userName 値を抽出する必要があります。 ForEachWithBodyFactory アクティビティを、ツールボックスから Sequence アクティビティにドラッグ アンド ドロップします。 **item** の変数名を **anchor** に置き換え、[プロパティ] に切り替えて、`Microsoft.MetadirectoryServices.AnchorAttribute` の TypeArgument を選択します。 [値] フィールドに「`objectToExport.AnchorAttributes`」と入力します。

[Image: 操作ワークフローを置き換える更新のスクリーンショット。]

1. userName アンカーの文字列の値を抽出するには、ForEach アクティビティに Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ ウィンドウで、スイッチ `Microsoft.IdentityManagement.MA.WebServices.Activities.Extensions.AnchorAttributeNameWrapper` 種類を選択します。 式の値を入力します: New `AnchorAttributeNameWrapper(anchor.Name)`。 [スイッチ] アクティビティの [新しいケース領域の追加] を選択します。 Case の値として userName を入力します。 Assign アクティビティを userName ケース本文にドラッグ アンド ドロップし、 `anchor.Value.ToString()` を userName 変数に割り当てます。 エクスポート置換ワークフローは次のようになります。

[Image: 操作ワークフローを置き換える別の更新のスクリーンショット。]

1. これで、エクスポートされたオブジェクト アンカー プロパティから userName 値を抽出したので、他の SAP ユーザーの詳細を含む company、defaults、address、logon data など、他の構造を入力する必要があります。 これを行うには、スキーマで定義されているすべての属性のコレクションを循環します。
2. ForEach アクティビティを折りたたみ、既存の ForEach アクティビティの後の Sequence アクティビティに、別の ForEachWithBothFactory アクティビティをドラッグ アンド ドロップします。 **item**変数名を **schemaAttr** に置き換え、プロパティに切り替えて、`Microsoft.MetadirectoryServices.SchemaAttribute`の TypeArgument を選択します。 [値] フィールドに「`schemaType.Attributes`」と入力します。

[Image: 置換操作シーケンス アクティビティのスクリーンショット。]

1. シーケンス アクティビティを ForEach アクティビティの本文にドラッグ アンド ドロップします。 左下にある [変数] ボタンを見つけて選択し、このシーケンス内で定義されている変数の一覧を展開します。 次の変数を追加します: 文字列型の xValue。 Assign アクティビティを Sequence アクティビティにドラッグ アンド ドロップします。 xValue の式を割り当てる: `If(objectToExport.AttributeChanges.Contains(schemaAttr.Name), objectToExport.AttributeChanges(schemaAttr.Name).ValueChanges(0).Value.ToString(), String.Empty)` この属性のエクスポート用にステージングされた変更を抽出するか、空の文字列で初期化します。 エクスポート置換ワークフローは次のようになります。

[Image: 置換シーケンスへの更新のスクリーンショット。]

1. Assign アクティビティの後に Switch アクティビティをドラッグ アンド ドロップします。 ポップアップ メニューで[`Microsoft.IdentityManagement.MA.WebServices.Activities.Extensions.AttributeNameWrapper`]を選択し、[OK]を選択します。 次の式を入力します: New `AttributeNameWrapper(schemaAttr.Name)`。 Switch アクティビティの右上隅に、スキーマで定義され、プロパティに割り当てられていない未処理の属性に関する警告アイコンが表示されます。 [切り替え] アクティビティの [新しいケース領域の追加] を選択し、ケース値として **を入力し、市区町村**を指定します。 Sequence アクティビティをこのケースの本文にドラッグ アンド ドロップします。 Assign アクティビティをケースの本文にドラッグ アンド ドロップします。 addressX.city に "X" 値を割り当てます。 Assign アクティビティをこのケースの本文にドラッグ アンド ドロップします。 address.city に xValue を割り当てます。 エクスポート置換ワークフローは次のようになります。

[Image: Switch アクティビティのドラッグ アンド ドロップのスクリーンショット。]

10. その他の不足しているケースと割り当てを追加します。 このマッピング テーブルをガイドとして使用してください。

| ケース | 譲渡 |
| --- | --- |
| city | addressX.city = "X" address.city = xValue |
| 会社 | companyX.company = "X" company.company = xValue |
| 部署 | address.departmentX = "X" address.department = xValue |
| メール | addressX.e\_mail = "X" address.e\_mail = xValue |
| expirationTime | logOnDataX.GLTGB = "X" logOnData.GLTGB = xValue |
| firstname | addressX.firstname = "X" address.firstname = xValue |
| lastName | addressX.lastname = "X" address.lastname = xValue |
| middleName | addressX.middlename = "X" address.middlename = xValue |
| telephoneNumber | addressX.TEL1\_Numbr = "X" アドレス。TEL1\_Numbr = xValue |
| jobTitle | addressX.function = "X" address.function = xValue |

エクスポート置換ワークフローは次のようになります。

[Image: 2 番目のドラッグ アンド ドロップ スイッチ アクティビティのスクリーンショット。]

1. BAPI\_USER\_CHANGEプログラムを呼び出す前に、空でないユーザー名を確認する必要があります。 ForEach アクティビティの両方を折りたたみ、2 番目の ForEach アクティビティの後に IF アクティビティをドラッグ アンド ドロップします。 次の条件を入力します: `String.IsNullOrEmpty(userName ) = False`
2. ユーザー名が空の場合は、操作が失敗したことを示します。 `CreateCSEntryChangeResult` アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップし、`ExportErrorCustomContinueRun` エラー コードを選択します。 エクスポート置換ワークフローは次のようになります。 [Image: CreateCSEntryChangeResult アクティビティのスクリーンショット。]
3. シーケンス アクティビティを、最初の IF アクティビティの空の Then ブランチにドラッグ アンド ドロップします。 Sequence アクティビティ内で WebSeviceCall アクティビティをドラッグ アンド ドロップします。 SAPECC サービス名、ZSAPCONNECTORWS エンドポイント、およびBAPI\_USER\_CHANGE 操作を選択します。 [引数] ボタンを選択して、次のように Web サービス呼び出しのパラメーターを定義します。

| 名前 | 方向 | タイプ | 値 |
| --- | --- | --- | --- |
| 住所 | In | BAPIADDR3 | address |
| ADDRESSX | In | BAPIADDR3X | addressX |
| COMPANY | In | BAPIUSCOMP | 会社 |
| COMPANYX | In | BAPIUSCOMX | 会社 |
| DEFAULTS | In | BAPIDEFAUL | defaults |
| DEFAULTSX | In | BAPIDEFAX | defaultsX |
| LOGONDATA | In | BAPILOGOND | logOnData |
| LOGONDATAX | In | BAPILOGONX | logOnDataX |
| RETURN | /アウトの選択 | TABLE\_OF\_BAPIRET2 | bapiret2Table |
| USERNAME | In | String | userName |

1. [OK] を選択します。 警告記号が表示されなくなります。 エクスポート置換ワークフローは次のようになります。

[Image: BAPI_USER_CHANGE 操作のスクリーンショット。]

1. ユーザー要求の変更結果を処理するには、WebServiceCall アクティビティの後の Sequence アクティビティに IF アクティビティをドラッグ アンド ドロップします。 次の条件を入力します: `Not IsNothing(bapiret2Table.item) AndAlso bapiret2Table.item.Count(Function(errItem) errItem.TYPE.Equals("E") = True) <> 0`
2. エラーが発生しない場合は、エクスポート操作が正常に完了したと見なし、Success ステータスの `CSEntryChangeResult` を作成して、このオブジェクトのエクスポートが成功したことを示します。 `CreateCSEntryChangeResult` アクティビティを IF アクティビティの Else ブランチにドラッグ アンド ドロップし、成功エラー コードを選択します。
3. Sequence アクティビティを IF アクティビティの Then ブランチにドラッグ アンド ドロップします。 `string.Join("\n",bapiret2Table.item.Where(Function(retItem) retItem.TYPE.Equals("E")).Select(Function(r) r.MESSAGE))` および Error タグの LogText 値を使用して Log アクティビティを追加します。 `CreateCSEntryChangeResult` のエラー コードを使用して、Log アクティビティの後に `ExportErrorCustomContinueRun` アクティビティを追加します。 エクスポート置換ワークフローは次のようになります。

[Image: 最終的な Export Replace ワークフローのスクリーンショット。]

Export Replace ワークフローの定義を完了しました。

次の手順では、このテンプレートを使用して、[ECMA2Host Webservice コネクタ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure)を構成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/self-access-review"} -->
## アクセス レビューでリソースへのアクセスを確認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review
- Summary: アクセス レビューでリソースへの独自のアクセス権を確認する方法について説明します。

Microsoft エンタイトルメント管理により、企業がグループ、アプリケーション、および SharePoint サイトへのアクセスを管理する方法が簡略化されます。 この記事では、割り当てられたアクセス パッケージを自己レビューする方法について説明します。

### マイ アクセスを使用して自分のアクセスを確認する

グループ、アプリケーション、またはアクセス パッケージへの独自のアクセスは、2 つの方法で確認できます。

#### メールを使用する

Von Bedeutung

メールの受信に遅延が発生する可能性があり、場合によっては最大 24 時間かかる場合があります。 安全な受信者リストに azure-noreply@microsoft.com を追加して、すべてのメールを確実に受信するようにします。

1. Microsoft からのアクセス レビューを実行するように求めるメールを探します。 電子メール メッセージの例を次に示します。

    [Image: グループへのアクセスを確認するように求める Microsoft からの電子メールの例を示すスクリーンショット。]
2. [ **アクセスの確認** ] を選択して、アクセス レビューを開きます。
3. 次に「**アクセス レビューを実行する**」セクションに移ります。

#### マイ アクセスを使用する

ブラウザーを使用して **マイ アクセス**を開くことで、保留中のアクセス レビューを表示することもできます。

1. [マイ アクセス](https://myaccess.microsoft.com/)にサインインします。
2. 左側のメニューで、[ **アクセス レビュー** ] を選択すると、割り当てられている保留中のアクセス レビューの一覧が表示されます。

    [Image: メニューのアクセス レビューを示すスクリーンショット。]

### アクセス レビューを実行する

1. [ **グループとアプリ]** には、次の情報が表示されます。

    - **名前**: アクセス レビューの名前。
    - **期限**: レビューの期限。 この日付を過ぎると、拒否されたユーザーがレビュー対象のグループまたはアプリから削除される可能性があります。
    - **リソース**: レビュー中のリソースの名前。
    - **進行状況**: このアクセス レビューに参加しているユーザーの合計数からレビューされたユーザーの数。
2. 開始するには、アクセス レビューの名前を選びます。

    [Image: アプリとグループの保留中のアクセス レビューの一覧を示すスクリーンショット。]
3. アクセス権を確認し、引き続きアクセス権が必要かどうかを判断します。

    他のユーザーのアクセスをレビューするように要求した場合は、ページの外観が異なります。 詳細については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。

    [Image: グループへのアクセスがまだ必要かどうかを確認するオープン アクセス レビューを示すスクリーンショット。]
4. [ **はい** ] を選択してアクセス権を保持するか、[ **いいえ** ] を選択してアクセス権を削除します。
5. **[はい]** を選択する場合は、**[理由]** ボックスに正当性を指定する必要がある場合があります。

    [Image: [はい] を選択してグループへのアクセスを維持する方法を示すスクリーンショット。]
6. **送信**を選択します。

    選択内容が送信され、[ **マイ アクセス** ] ページに戻ります。

    返信を変更する場合は、[ **アクセス レビュー** ] ページをもう一度開き、返信を更新します。 応答内容は、アクセス レビューが終了するまでいつでも変更できます。

    注

    アクセスが必要なくなったことを示した場合でも、システムはすぐにあなたのアクセスを削除しません。 レビューが終了したとき、または管理者がレビューを停止すると、削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/services-and-integration-partners"} -->
## サービスと統合パートナー - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/services-and-integration-partners
- Summary: ID 管理 (IAM) と ID ガバナンス シナリオのデプロイと統合を支援するパートナーについて説明します。

### Microsoft Entra ID ガバナンスのサービスと統合パートナー

パートナーは、Identity Governance を含む Microsoft Entra シナリオの計画とデプロイに関して組織を支援できます。 お客様は、Microsoft Solution Partner ファインダーに記載されているパートナーと協働することも、次の表に示すサービス パートナーから選択することもできます。 説明とリンクされているページは、パートナー自身によって提供されています。 説明を使用して、連絡するパートナーを特定し、詳細情報を確認できます。

| 名前 | 説明 |
| --- | --- |
| [Edgile (Wipro 企業)](https://aka.ms/EdgileEntraIDGov) | 「Wipro 企業の Edgile は、Microsoft Entra ID ガバナンスの Microsoft ローンチ パートナーになることを大変嬉しく思います。 IGA とセキュリティに関する豊富な経験により、プロジェクトが成功することを保証します。 当社のプロジェクト アクセラレータは、お客様のリスクを軽減し、より迅速に結果を提供します。」 |
| [EY](https://aka.ms/EYEntraIDGov) | 「EY 組織は、プロフェッショナル サービスの信頼できるグローバル リーダーとして、大規模なテクノロジを活用し、迅速にイノベーションを推進することで、センターの皆さんと一緒により良い社会を作り出します。 EY-Microsoft アライアンスは、共同で Microsoft Entra を使った革新的な ID 管理ソリューションに取り組み、企業が ID を保護および管理する方法を変革し、信頼と安全が最優先される未来を創造します。」 |
| [InSpark](https://aka.ms/InSparkEntraIDGov) | 「InSpark は、オランダの Microsoft パートナーであり、完全な Microsoft クラウド ポートフォリオを活用して、お客様が無名からヒーローになるお手伝いをしています。 Microsoft Entra ID ガバナンス スタックは、当社が重視している点の 1 つです。お客様のデジタル ID とそのアクセスを安全に保護することは、今日の世界において非常に重要だと考えてるからです。」 |
| [Invoke](https://www.invokellc.com/identity-access-management) | 「Invoke の ID ソリューション体験は、評価から始まり、セキュリティとコンプライアンス リスク軽減策の提示、さらに生産性の向上によって信頼を構築します。 コスト重視の市場において、Microsoft 中心のソリューションに移行することでコスト削減を報告し、経済的評価を行います。 Microsoft Entra チームと提携することで、お客様がより多くのことを達成できるように共同で支援します。」 |
| [KPMG](https://aka.ms/KPMGEntraIDGov) | 「KPMG と Microsoft は、包括的な ID ガバナンスの提案を提供することで、アライアンスをさらに強化します。 Microsoft Entra の高度なツールと KPMG Powered Enterprise の組み合わせにより、ID ガバナンスの複雑さに巧みに対処することで、機能的な変革を推進することが可能となります。 この相乗効果により、デジタル機能を加速させ、運用効率を向上させ、セキュリティを強化し、コンプライアンスを確保することができます。」 |
| [オックスフォード コンピューター グループ](https://aka.ms/OCGEntraIDGov) | "Oxford Computer Group (OCG) には、複雑なレガシ プラットフォームからMicrosoft Entra ID ガバナンスに組織を移行した豊富な経験があります。 OCG のフィールド テスト IP はMicrosoft Entra機能を拡張して導入障壁を排除し、統合された ID データ、自動化されたワークフロー、AI 主導のアクセスの最適化、ガバナンスの可視性を実現します。 これは、組織が断片化された手動ソリューションを置き換え、自信を持ってMicrosoft Entraに移行するのに役立ちます。 |
| [PwC](https://aka.ms/PwCEntraIDGov) | 「組織は ID およびアクセス管理を使用して信頼を築き、それを持続可能に行うには、適切なテクノロジと多専門的なチームが必要になることがよくあります。 当社のチームは、ユーザー、プロセス、テクノロジの 3 つの重要な側面に焦点を当てることで、お客様と当社の専門家のネットワークと連携し、戦略から実行までの Microsoft Entra ID ガバナンスの実装を支援します。」 |

### SAP アプリケーションを使用して Microsoft Entra をデプロイするためのサービスと統合パートナー

パートナーは、SAP S/4HANA などの SAP アプリケーションを使用した Microsoft Entra の計画とデプロイを提供し、組織を支援することもできます。 詳細については、「[ID 管理シナリオを SAP IDM から Microsoft Entra に移行する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/migrate-from-sap-idm#services-and-integration-partners-for-deploying-microsoft-entra-with-sap-applications)」ガイドで、SAP アプリケーションを使用して Microsoft Entra をデプロイするためのサービスと統合パートナーの一覧を参照してください。

### パートナー主導のアプリケーションの統合

Microsoft Entra ID ガバナンスでは、何百もの [Microsoft Entra ID ガバナンスとアプリケーションの統合](https://learn.microsoft.com/ja-jp/entra/id-governance/apps)を通じて、適切なプロセスと可視性により、セキュリティと従業員の生産性に対する組織のニーズのバランスを取ることができます。 これらのアプリケーション統合は、クロスドメイン ID 管理システム (SCIM) などのプロトコルを介して、ID ライフサイクル管理を自動化するために使用されます。 SCIM をサポートするアプリケーションを使用すると、Microsoft Entra がユーザーとグループのプロビジョニング、更新、プロビジョニング解除のためにアプリケーションに変更を送信できるため、組織全体のガバナンス制御の実装が簡素化されます。

アプリケーションが SCIM をサポートしていない場合、パートナーは Microsoft Entra の出力方向のプロビジョニングとそれらのアプリケーションの間にゲートウェイを設けています。 パートナー オファリングを介して統合されたアプリケーションの一覧については、「[パートナー主導の統合](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/partner-driven-integrations)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/simulate-workflow-execution"} -->
## What-if ツールを使用してワークフローの実行をシミュレートする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/simulate-workflow-execution
- Summary: ライフサイクル ワークフローで What-if ツールを使用して、実際のユーザーに影響を与えずにワークフローの実行をシミュレートし、結果をプレビューする方法について説明します。

ライフサイクル ワークフローの What-if ツールを使用すると、ワークフローの実行をユーザーに対して実行する前に評価できます。 What-if ツールを使用すると、次のことができます。

- ワークフローの実行スコープに現在存在するユーザーを表示します。
- 現在の構成に基づいて、失敗する可能性があるワークフロー タスクをプレビューします。
- 最大 10 人のユーザーのワークフロー実行をシミュレートし、実際のユーザーに影響を与えずに結果を確認します。

What-if ツールの主な目的は、誤った構成を特定して解決し、処理を開始する前に誤ったワークフローの実行を防ぐことです。

注

属性の変更やグループ メンバーシップの変更など、変更ベースのトリガーの種類を持つワークフローは、現在サポートされていません。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### What-If ツールにアクセスする

ワークフローの What-If ツールにアクセスするには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 評価するワークフローを選択します。

    注

    属性の変更やグループ メンバーシップの変更をトリガーの種類として使用するワークフローは、What-if ツールでは現在サポートされていません。
4. [ワークフローの概要] ページで、コマンド バーから [ **What if** ] を選択します。 [Image: ワークフローの概要ページの What if ツールのスクリーンショット。]

#### スコープ内のユーザーを確認する

What-if ツール内 **で、[スコープ内のユーザー** ] タブを選択して、選択したワークフローの現在の実行スコープに含まれるユーザーの一覧を表示します。 この一覧には、ツールの実行時にワークフローの実行条件を満たすユーザーが反映されます。

#### 潜在的なタスクの失敗を確認する

What-if ツール内で、[What-if]\(What-if\)ページに一覧表示されているタスクを確認して、現在の構成に基づいて失敗する可能性のあるワークフロー タスクを確認することもできます。 [Image: what if ツール内の潜在的なタスクエラーのスクリーンショット。]

### ワークフロー実行シミュレーションを実行する

特定のユーザーのワークフロー実行をシミュレートし、結果をプレビューするには:

1. [What-if] ページで、**[スコープ内のユーザー]** タブを選択します。
2. 一覧から最大 10 人のユーザーを選択します。

    注

    [ **ワークフロー実行のシミュレート** ] ボタンは、10 人を超えるユーザーが選択されている場合は無効になります。
3. コマンド バーから [ **ワークフロー実行のシミュレート** ] を選択します。
4. シミュレーションが自動的に開始されます。 結果が使用可能になると、[ **実行シミュレーションの結果** ] タブに表示されます。 [Image: 実行シミュレーションの結果のスクリーンショット。]

    注

    ワークフロー タスクによっては、結果が表示されるまでに数秒かかる場合があります。 短時間経過しても結果が表示されない場合は、[ **最新の情報に更新** ] を選択して更新された結果を確認します。 [ **実行シミュレーション結果** ] タブは、シミュレーションを初めて実行した後にのみ表示されます。 別のシミュレーションを実行すると、結果がクリアされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance"} -->
## Microsoft Entra テナント ガバナンスに関するドキュメント - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance
- Summary: 組織全体の Microsoft Entra テナントを検出、管理、管理する方法について説明します。

Microsoft Entra テナント ガバナンスは、一元化されたポリシーとテナント間の委任された管理を使用して、組織が環境内のテナントを検出、管理、管理するのに役立ちます。

### テナント ガバナンスについて

#### 概要

- [テナント ガバナンスとは](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/overview)

### 概念

#### 概念

- [関連テナント](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/related-tenants)
- [シグナルとメトリック](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/signals-metrics)
- [ガバナンス関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)
- [ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)
- [テナント間で委任された管理権限](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/cross-tenant-delegated-administration)
- [構成管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management)

### 操作方法ガイド

#### 攻略ガイド

- [テナントの検出を有効にする](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-enable-tenant-discovery)
- [ガバナンス関係を設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-governance-relationship)
- [委任された管理と監視アクティビティを使用する](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-delegated-administration)
- [構成管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management)
- [テナントの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-tenant)

### リファレンス

#### リファレンス

- [よく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/faq)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/automatic-governance-relationships"} -->
## ガバナンス関係の自動形成 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/automatic-governance-relationships
- Summary: セキュリティで保護されたテナントの作成Microsoft Entra使用してアドオン テナントを作成するときに、テナント ガバナンスによってガバナンス関係が自動的に確立される方法について説明します。

組織内のアクセス許可を持つユーザーが、セキュリティで保護されたアドオン テナント作成機能を使用して新しいテナントを作成すると、Microsoft Entraは自動的に新しく作成されたテナントに対するガバナンス関係を自動的に確立できます。

既定 [のガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)を定義した場合、既定のポリシー テンプレートを使用して、ホーム (ガバナンス) テナントと新しく作成されたアドオン (管理) テナントの間に新しいガバナンス関係が形成されます。

既定のガバナンス ポリシー テンプレートでロールとアクセス許可が定義されていない場合、新しいアドオン テナントの作成時にガバナンス関係は確立されません。 テンプレートに対する変更は、既に確立されているガバナンス関係には影響しません。

### Microsoft Entra ID 無料の課金資産

セキュリティで保護されたアドオン テナント作成機能を使用して新しいMicrosoft Entra テナントを作成すると、課金アカウントから既存のサブスクリプションとリソース グループを選択するように求められます。 新しいテナントを作成すると、Microsoftはそのサブスクリプションとリソース グループの下に **Entra ID Free** という名前の新しい課金資産を生成し、新しく作成されたテナントにリンクします。

サブスクリプションでは、同じ課金アカウントで作成された新しいテナントを追跡し、すべての新しいテナントのインベントリを維持できます。 サブスクリプションは、テナントの所有権を証明するのにも役立ち、失った場合に管理アクセス権を回復するのに役立ちます。 詳細については、「[Microsoft Entra ID Free](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/microsoft-entra-id-free) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/configuration-baseline-templates"} -->
## 構成基準テンプレート (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-baseline-templates
- Summary: 構成基準テンプレートが、Microsoft Entra テナント ガバナンスのモニターとデプロイ全体で構成定義を標準化する方法について説明します。

構成基準テンプレートは、Microsoft Entra テナント ガバナンスの再利用可能なベースライン定義です。 構成基準テンプレートを使用して、モニターとデプロイ全体でベースライン定義を標準化します。

構成管理では、ホーム テナントと、ガバナンス関係を介して接続されている他のテナントでの操作がサポートされます。 共有テンプレートは、これらのターゲットに対して同じ承認済み構成標準を使用するのに役立ちます。

**[テンプレート]** ページでは、構成基準テンプレートとガバナンス ポリシー テンプレートが分離され、各ベースライン テンプレートのバージョンが表示されます。

### テンプレート、ベースライン、スナップショット

ベースラインは、リソースとその期待されるプロパティ値の JSON 定義です。 スナップショットは、特定の時点で実際のリソース設定をキャプチャします。 テンプレートを使用すると、モニターまたはデプロイを作成するときに、レビューされたベースラインを再利用できます。

次のワークフローを使用します。

1. 現在の設定をスナップショットとして保存するか、ベースライン JSON を作成します。
2. 設定を確認し、標準の一部にすべきでない値を削除または調整します。
3. 承認済みのベースラインをテンプレートとして保存します。
4. テンプレートを使用して、選択したテナントのモニターまたはデプロイを作成します。

テンプレート自体は、アクセス許可を付与したり、設定を単独で適用したりすることはありません。 モニターはベースラインを評価します。デプロイはそれを適用します。

Note

構成基準テンプレートは、 [ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)とは異なります。 ガバナンス ポリシー テンプレートは、ワークロード リソースの必要な構成ではなく、ガバナンス関係を介したアクセスを定義します。

### テナント間での再利用

別のテナントでテンプレートを使用する前に、テナント固有のリソース識別子、依存関係、およびワークロードの可用性を確認します。 1 つのテナントでキャプチャされたベースラインは、すべてのターゲット テナントに自動的に適しているわけではありません。

テンプレートを使用する操作は、その対象テナントにおいて必要なアクセス許可を持っている必要があります。 監視には読み取りアクセスが必要です。 展開には、影響を受ける設定を変更するためのアクセス許可が必要です。

### バージョンと承認を管理する

承認済みのテンプレート リビジョンを、制御された構成変更として扱います。

- 名前付け規則にバージョンまたはリビジョンを含めます。
- 所有者、承認日、および目的の環境を記録します。
- レビューされたベースライン JSON をバージョン 管理に格納します。
- より広範に使用する前に、ターゲット スコープが制限されたリビジョンを検証します。
- 変更されたテンプレートを採用する場合は、既存のモニターとデプロイを明示的に確認します。既存の運用を更新するためにテンプレートを編集することに依存しないでください。

テンプレートの編集を保存すると、サービスによって新しいバージョンが作成されます。 既存のモニターでは、明示的に更新するまで、選択したバージョンが引き続き使用されます。 テンプレートにリンクされたモニターの場合は、使用可能なときに**最新を適用**を使用して最新バージョンを採用し、そのパラメーター値を確認します。

このサービスでは、テンプレートに保持されるバージョンの数が制限されます。 制限により保存できない場合、エディターは、モニターが参照していない最も古いバージョンを削除して再試行しようとします。 以前のすべてのバージョンが引き続き参照されている場合は、もう一度試す前に、それらのモニターを更新または削除してください。 永続的な変更履歴については、レビューされたベースライン JSON をバージョン管理に保持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/configuration-deployments"} -->
## 構成の展開 (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-deployments
- Summary: 構成デプロイが、Microsoft Entra テナント ガバナンスのホーム テナントとガバナンス対象テナントにベースライン設定を適用する方法について説明します。

構成展開では、ベースライン定義の設定がターゲット テナントに適用されます。 「構成のデプロイ」を使用して、ベースラインで定義された構成をホームテナントまたはガバナンス対象テナントに適用します。

展開を使用して、承認された設定のロールアウト、既知の適切な構成の確立、制御された変更の適用を行います。 構成を評価するモニターとは異なり、デプロイではリソース設定を変更します。

デプロイの一覧には、各デプロイのソース テンプレート、ターゲット テナント、および状態が表示されます。

[Image: ソース テンプレート、ターゲット テナント、および状態を含む構成デプロイのスクリーンショット。]

### サポートされているリソース

構成配置でサポートされているリソースの一覧については、 [修復と applyOnce (プレビュー) に関するサポートされているリソース](https://learn.microsoft.com/ja-jp/graph/utcm-remediation-applyonce-resources)を参照してください。

### ベースラインテナントとターゲットテナント

ベースライン JSON、スナップショット、または構成基準テンプレートからデプロイを作成します。 ベースラインを適用する前に、リソースのプロパティと依存関係を確認します。

構成管理では、ホーム テナントと、ガバナンス関係を介して接続されている他のテナントでの操作がサポートされます。 管理されたテナントの場合は、アクティブな関係、委任されたアクセス、およびワークロードのアクセス許可を確認します。 リレーションシップだけでは、すべてのリソースを変更するアクセス許可は付与されません。

### 展開状況

デプロイは非同期です。 その状態とリソース レベルの結果を使用して、成否を特定します。

デプロイの一覧に **実行中** または **完了** と表示されます。 これらのライフサイクル状態では、すべてのリソースが正常に適用されたかどうかは示されません。 **デプロイ結果**で実行結果を確認し、**リソースのデプロイ失敗**を使用してエラーを検査します。

| 実行結果 | Meaning | 次のアクション |
| --- | --- | --- |
| **進行中** | デプロイにより、構成が適用されています。 | 完了するまで待ち、利用可能なリソースの結果を確認します。 |
| **成功** | 実行は正常に完了したことを報告します。 | モニターを使用してベースラインとの整合性を検証します。 |
| **部分的に成功** | 構成の変更の中には成功したものもあれば、失敗したものもありました。 | 失敗した各リソースを確認し、再試行する前にエラーを解決します。 |
| **失敗** | デプロイが正常に完了しませんでした。 | 別のデプロイを計画する前に、エラーと実際のリソースの状態を確認します。 |

失敗または部分的に成功したデプロイは、設定が変更されていないことを証明するものとして扱わないようにしてください。 再試行する前に、リソースの結果とターゲット テナントを調べます。 デプロイの失敗によって成功した変更がロールバックされるとは想定しないでください。

次の詳細ビューは、部分的に成功したデプロイとそのベースライン バージョンを示しています。

[Image: テンプレートのバージョンと部分的に成功した状態を示すデプロイの詳細のスクリーンショット。]

### デプロイ後に検証する

デプロイされたベースラインとターゲット テナントのモニターを作成または更新します。 モニターの実行が成功し、検出されたドリフトがゼロであることを確認して、監視対象の構成がベースラインと一致することを確認します。 正常な実行状態だけでは、ドリフトが検出されなかったというわけではありません。 後の監視実行では、デプロイ後に変更が検出されます。

デプロイ ウィザードの**継続的な監視**で、**はい**を選択すると、同じ構成に基づいて別の監視が作成されます。 モニターの作成に失敗した場合でも、デプロイは引き続き存在する場合があります。警告を確認し、モニターを個別に作成してください。

ワークロード固有のシステムは、リソースの状態の信頼できるソースのままです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/configuration-management"} -->
## テナント ガバナンスでの構成管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management
- Summary: Microsoft Entra テナント ガバナンスにおけるベースライン テンプレート、デプロイ、クロステナント モニター、およびドリフト検出について説明します。

Microsoft Entra テナント ガバナンスの構成管理を使用すると、現在の設定のキャプチャ、構成基準の定義、テンプレートとしてのベースラインの標準化、構成のデプロイ、およびテナントのドリフトの監視を行うことができます。

構成管理では、**ホーム テナント**と、**ガバナンス関係**を介して接続されている[他のテナント](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)での操作がサポートされます。 ホーム テナントは、操作を管理するテナントです。 他のテナントは、ターゲットとして選択した管理されたテナントです。

テナント ガバナンス Basic には、ホーム テナントとテナント間の構成管理の両方が含まれます。 テナント ガバナンス Premium は、管理されたテナント間で構成を管理するためだけに必要なわけではありません。Premium ライセンスでは、監視とスナップショットの容量が追加されます。 詳細については、[Microsoft Entra Tenant Governance のライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)を参照してください。

モニター ビューには、構成管理ナビゲーション、モニター定義、および結果とドリフトのエントリ ポイントが表示されます。

[Image: テナント ガバナンスのナビゲーションと結果とドリフト タブを含むモニターのスクリーンショット。]

注

構成管理は、一般提供されている Microsoft Graph [テナント構成管理 API に](https://learn.microsoft.com/ja-jp/graph/unified-tenant-configuration-management-concept-overview)基づいて構築されています。 これらの API は、スナップショット、ベースライン、モニター、ドリフト検出など、この記事で説明するコードとしての構成機能を提供します。

### リソース

**リソース**は、コードとしての構成で管理できるマクロ構成コンポーネントを表します。 テナント構成管理ソリューションでは、構成基準に含めることができる数百種類のリソースがサポートされています。 各リソースは、ソリューションで管理できる複数のプロパティを定義します。

たとえば、Microsoft Entra ID の条件付きアクセス ポリシーは、 `microsoft.entra.conditionalaccesspolicy` リソースによって表されます。 そのリソースは、構成基準で定義できる `ExcludedUsers`、 `IncludedGroups`、 `State` などのプロパティを公開します。 リソースの完全な一覧については、「 [テナント構成管理の概要」を](https://learn.microsoft.com/ja-jp/graph/unified-tenant-configuration-management-concept-overview)参照してください。

### ［基準］

**ベースライン**は、特定のテナントを監視またはデプロイする構成の JSON 表現です。 リソースの一覧と、関連するプロパティに対して定義された値で構成されます。 ベースラインには、特定のリソースの種類の複数のインスタンスを含めることができます。

たとえば、構成基準では、Exchange Online トランスポート ルールの複数のインスタンスを定義の一部として定義できます。 構成基準の詳細については、「 [構成基準」を](https://learn.microsoft.com/ja-jp/graph/api/resources/configurationbaseline?view=graph-rest-1.0&preserve-view=true)参照してください。

### 構成基準テンプレート (プレビュー)

**構成基準テンプレート**は、再利用可能なベースライン定義です。 構成基準テンプレートを使用して、モニターとデプロイ全体でベースライン定義を標準化します。 テンプレートを使用すると、承認済みの設定を再利用し、環境やテナント間でのセットアップを簡略化できます。

構成ベースライン テンプレートは、リソース設定を定義します。 これは、ガバナンス関係を通じたアクセスを定義するガバナンス [ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)とは異なります。

ライフサイクルとバージョン管理のガイダンスについては、「 [構成基準テンプレート」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-baseline-templates)を参照してください。

### 構成の展開 (プレビュー)

**構成展開**では、ベースライン定義の設定がターゲット テナントに適用されます。 構成デプロイを使用して、ベースライン定義の構成をホーム テナントまたは管理テナントに適用します。

デプロイメントは構成を変更します。モニターはそれを評価します。 デプロイ後、モニターを使用して、ターゲット テナントがベースラインに合っていることを確認し、後で変更を検出します。 状態とエラーの処理については、[「構成のデプロイ」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-deployments)を参照してください。

### モニター

**モニター** は、テナント構成管理ソリューションの中核です。 構成の誤差についてテナントを継続的に監視するプロセスを実行します。 各モニターは、検証するリソースを指定する JSON 構成基準を参照します。 モニター定義には、名前、説明、スケジュールの頻度、およびドリフトが検出されたときに実行するアクションを指定する構成モードも含まれます。

#### テナント間モニター (プレビュー)

モニターは、アクティブなガバナンス関係を介して接続されているホーム テナントまたは別のテナントを対象とします。 他のテナントの監視の場合は、モニターを作成する前に、必要な委任アクセス許可とワークロード アクセスを構成します。 リレーションシップだけでは、すべてのワークロードのアクセス許可が付与されるわけではありません。

ホームテナントの場合は**テナント管理**の配下にある**監視**を、ガバナンス対象テナントの場合は**その他のテナント**の配下にある**監視 (プレビュー)**を選択してください。 他テナント作成ウィザードで、ガバナンス対象のターゲットを選択します。 そのターゲット テナントのコンテキストで結果とドリフト レコードを確認します。

[Image: ターゲット テナントと実行状態列を含む管理対象テナントのモニターのスクリーンショット。]

注

統合テナント構成管理サービス プリンシパルには、関連付けられているベースラインで定義されているリソースの種類に対する読み取りアクセス許可が必要です。 この要件は、モニタージョブとスナップショット ジョブの両方に適用されます。 必要なアクセス許可を付与する方法については、「 [認証のセットアップ](https://learn.microsoft.com/ja-jp/graph/utcm-authentication-setup) 」を参照してください。

モニターの詳細については、 [configurationMonitor](https://learn.microsoft.com/ja-jp/graph/api/resources/configurationmonitor?view=graph-rest-1.0&preserve-view=true) を参照してください。

### 監視結果

モニターは、指定されたスケジュールに基づいて実行されるたびに、実行を要約した **監視結果** を生成します。 監視結果には、実行時間、リソースの評価に成功したかどうかを示す状態、検出されたドリフトの数が含まれます。

監視結果は、ホーム テナントまたは管理されたテナントでの実行を記述できます。 テナント フィルターを使用して、各ターゲット テナントの結果を区別します。

ドリフトが検出された場合、監視レポートはそれを検出したことを報告しますが、ドリフトの詳細は含まれません。 各ドリフトに関する詳細情報を取得するには、関連付けられている構成ドリフト オブジェクトに対してクエリを実行します。

結果の監視の詳細については、「 [configurationMonitoringResult」を](https://learn.microsoft.com/ja-jp/graph/api/configurationmonitoringresult-get?view=graph-rest-1.0&preserve-view=true)参照してください。

### 構成のずれ

構成基準で定義されているものとテナントの実際の設定の間に差分が存在する場合、テナント ガバナンスは **構成の誤差**を報告します。 構成ドリフトはモニターに関連付けられ、検出されたデルタに関する詳細情報が含まれます。 各ドリフト オブジェクトは、影響を受けるリソースを識別し、現在の値がベースライン定義と異なる各プロパティを一覧表示します。

ドリフト レコードは、ホーム テナントでも管理テナントでも、モニターのターゲット テナントに属します。 検出されたドリフトを修復した後、次のモニター実行では、リソースがベースラインと一致する場合、構成ドリフト オブジェクトが `fixed` として自動的にマークされます。 構成の誤差の詳細については、「 [configurationDrift](https://learn.microsoft.com/ja-jp/graph/api/resources/configurationdrift?view=graph-rest-1.0&preserve-view=true)」を参照してください。

### スナップショット ジョブ

スナップショットを生成する要求を開始すると、非同期ジョブは指定されたリソースの現在の状態を収集します。 この **スナップショット ジョブ** は、要求されたスナップショットの実際の JSON コンテンツを生成します。 ジョブが完了すると、 `succeeded` の状態と、JSON スナップショットをダウンロードできる `resourceLocation` URL が返されます。

Important

スナップショット ジョブとそれに関連付けられているスナップショットの保有期間は 7 日間で、その後は削除されます。 保持期間の有効期限が切れる前に、生成されたスナップショットをダウンロードして格納します。

生成されたスナップショット スキーマは、構成基準のスキーマと一致します。 スナップショットを使用して、ベースライン テンプレート、デプロイ、または監視を作成します。 目的の構成として使用する前に、キャプチャした値を確認します。

スナップショット ジョブの詳細については、「 [configurationSnapshotJob」](https://learn.microsoft.com/ja-jp/graph/api/resources/configurationsnapshotjob?view=graph-rest-1.0&preserve-view=true)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/cross-tenant-delegated-administration"} -->
## テナント間で委任された管理権限 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/cross-tenant-delegated-administration
- Summary: テナント間の委任された管理と、Microsoft Entraでテナントを管理するための GDAP ベースのアクセス許可モデルについて説明します。

テナント間の委任された管理は、テナント ガバナンスの機能であり、あるテナントの管理者は、ホーム テナントの資格情報を使用して別のテナントを管理できます。 管理者は、すべてのテナントでローカル アカウントや企業間 (B2B) ゲスト アカウントを必要としません。 この機能では、詳細な委任された管理者特権 (GDAP) テクノロジを使用して、テナントの境界を越えて委任された最小特権の管理とアクセスを提供します。

この記事では、テナント ガバナンスやその他のMicrosoft サービスが使用する GDAP ベースのアクセス許可モデルについて説明します。 これは、顧客、パートナー、Microsoftワークロードの中心的な参照として機能し、独自の製品とサービスを通じて委任された管理機能を公開します。

### アクセス許可モデルのしくみ

テナント間の委任された管理には、次の 2 つのアクセス許可レイヤーがあります。

- **リレーションシップ レベルのアクセス許可は** 、テナント間の委任された管理関係を確立します。
- **ワークロード固有のアクセス許可**は、個々のMicrosoft サービスが独自のロールベースのアクセス制御 (RBAC) システムを使用するときに必要になる可能性がある追加のアクセス許可です。

#### 関係ごとのアクセス許可

委任された管理者が管理テナントにアクセスできるようになる前に、管理テナントと管理テナントの間に [ガバナンス関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships) (または GDAP リレーションシップ) が確立されます。 この関係により、信頼境界が確立され、委任された管理ポリシー (管理テナントの管理者が使用できるロールとアクセス許可) が定義されます。

テナント ガバナンスでは、委任された管理ロールは [ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)で定義されます。 テンプレートは、管理が有効になっているMicrosoft Entra組み込みロールを識別し、それらのロールを管理テナントのセキュリティ グループにマップします。 リレーションシップが確立されると、管理されたテナントにリモート テナント グループ (またはグループ プロキシ) が作成されます。 各グループ プロキシは、管理テナント内のセキュリティ グループにマップされるため、管理テナントでアクセスが表されている間は、管理テナントのメンバーシップを管理します。 リレーションシップで定義されているように、これらのグループ プロキシに割り当てられるロールは GDAP ロールの割り当てです。

パートナー センターでのリレーションシップ レベルのアクセス許可の詳細については、「 [詳細な委任された管理者特権 (GDAP)」](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-introduction)を参照してください。

#### ワークロード固有のアクセス許可

Microsoftワークロードには、Microsoft Entraロールに加えて RBAC システムが含まれる場合があります。 委任された管理関係によって信頼と ID の基盤が確立されますが、管理者がそのワークロードのリソースを管理する前に、ワークロードで管理されるテナントに追加のロールの割り当てが必要になる場合があります。

リレーションシップの確立後に行うワークロード固有のロールの割り当ては、管理テナント内のセキュリティ グループにマップするリモート テナント グループ (またはグループ プロキシ) を対象とする場合があります。 このマッピングにより、管理テナントは独自のセキュリティ グループのメンバーシップを管理でき、管理されるテナントは対応するプロキシにワークロードのアクセス許可を割り当てます。 パートナーまたは管理テナントが合意した管理作業を実行するためにこれらのアクセス許可が必要な場合にのみ、リモート テナント グループに追加のワークロードアクセス許可を割り当てます。 パートナーは、リレーションシップが確立された後に、ワークロード固有のアクセス許可が顧客テナントに割り当てられる可能性があることに注意する必要があります。

### アクセス許可の種類別の予期される動作

次の表は、各アクセス許可の種類の構成と制御方法をまとめたものです。

| アクセス許可の種類 | 設定場所 | 承認または割り当てを行う人 | 制御する内容 |
| --- | --- | --- | --- |
| Microsoft Entra の組み込みロール (委任された管理関係に基づく) | ガバナンスまたは GDAP リレーションシップのセットアップ中 | 管理対象 (顧客) テナントが要求を確認し、承諾する | Microsoft Entra ロールに委任されるベースラインの管理者アクセス権 |
| Azure RBAC ロール | 管理対象の (顧客) テナントで、関係が確立された後 | 管理対象の (顧客) テナントの管理者 | Azure RBAC によって管理されるAzure リソースへのアクセス |
| Defender RBAC ロールまたは統合 RBAC ロール | 管理対象 (顧客) テナントで、関係が確立された後 | 管理対象（顧客）テナント内の管理者 | Defender または関連するワークロードへのアクセス許可 |
| セキュリティ グループのメンバーシップ | 管理元 (パートナー) テナント内 | 管理元 (パートナー) テナント | グループが表す委任アクセスを受け取るパートナー ユーザーはどれか |

Microsoft Defenderでの委任された管理の詳細については、「[マルチテナント組織のガバナンス関係を使用して委任されたアクセスを構成](https://learn.microsoft.com/ja-jp/unified-secops/governance-relationships)する」を参照してください。

### お客様に推奨されるプラクティス

#### 同意する前に、要求されたリレーションシップを確認する

テナント ガバナンスまたはパートナー センターを通じて委任された管理関係を受け入れる前に、要求を慎重に確認してください。 どのロールが含まれているかを確認し、要求を送信した組織またはテナントを認識していることを確認します。

認識できない組織またはテナントから要求が送信された場合は、それを受け入れないでください。 ガバナンス (GDAP) 要求を受け入れると、承認されたロールを通じて、管理テナントの管理者にテナントへのアクセス権を付与します。 このリレーションシップは、委任された管理ベースラインを定義し、管理テナントからテナントにアクセスできる管理者を決定します。 要求を受け入れるのは、関係を想定し、要求する組織を信頼する場合のみです。

#### 必要な場合にのみワークロード固有のアクセス許可を割り当てる

管理テナント管理者がリモート テナント グループにアクセス許可を割り当てるように求められた場合は、同意されたサービスまたは管理シナリオに割り当てが必要であることを確認します。 パートナーまたは管理テナントがそのアクセスを必要とする理由を理解していない限り、追加のAzureまたはDefenderアクセス許可を割り当てないでください。

#### 委任された管理者アクティビティを監視する

管理されたテナントのサインイン ログと監査ログを使用して、管理者のアクティビティを監視します。 管理されたテナントは、サインイン ログと監査ログで管理テナント管理者のアクティビティを追跡できます。 詳細については、「 [管理されたテナントでのテナント管理者アクティビティの管理を監視する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-monitor-governing-activity)参照してください。

#### 可能な場合は予防的なコントロールを使用する

Azureロールの割り当てについては、[Azure Policy](https://learn.microsoft.com/ja-jp/azure/governance/policy/overview)を使用して、組織がテナント管理者にこれらのアクセス許可を付与したくない場合は、リモート テナント グループへの割り当てを制限することを検討してください。

### パートナーとテナントの管理に関する推奨プラクティス

#### 必要なアクセス許可を伝える

構成に必要なワークロード固有のロールを顧客に伝えます。 明確なコミュニケーションは、顧客が意図したよりも広範なアクセスを許可する場合を回避するのに役立ちます。

#### セキュリティ グループを使用してアクセスを管理する

委任された管理ロールに名前付きセキュリティ グループを割り当て、管理 (パートナー) テナントから技術者メンバーシップを管理します。 自分のテナントのセキュリティ グループを、顧客テナントの承認済みのロールに割り当てます。 その後、その顧客を支援する技術者のみが含まれるように、そのセキュリティ グループのメンバーシップを管理します。

#### 予期しないワークロードの割り当てを監視する

AzureやDefenderロールの割り当てなど、リモート テナント グループへのワークロード固有のロールの割り当てを検出して確認するプロセスを確立します。 Log Analyticsを使用してAzureログとMicrosoft 365ログを集計することを検討[してください](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/log-analytics-overview)。 監査ログ内で Azure および Defender のロール割り当てを見つけるには、[Microsoft Defender XDR の監査](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-xdr-auditing)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/deployment-guide"} -->
## Microsoft Entra Tenant Governance をエンドツーエンドで展開する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/deployment-guide
- Summary: セットアップからテナントの検出、ガバナンス、構成の監視まで Microsoft Entra テナント ガバナンスを展開する方法について説明します

この記事では、組織全体に Microsoft Entra テナント ガバナンスを展開する方法について説明します。 デプロイは、前提条件の確認、関連するテナントの検出、ガバナンス関係の確立、委任された管理の実装、構成監視の設定の 5 つのフェーズに従います。

各フェーズは、前のフェーズに基づいています。 フェーズは順番に完了しますが、環境に適用されない場合は省略可能なフェーズをスキップします。

### 前提条件

開始する前に、環境が次の要件を満たしていることを確認します。

- テナント ガバナンスの適切なライセンスを持つ Microsoft Entra テナント。 詳細については、 [Microsoft Entra のライセンスに関するページを](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#microsoft-entra-tenant-governance)参照してください。
- テナント ガバナンス管理者またはグローバル管理者ロールを持つアカウント。
- 構成管理の場合: グローバル管理者または特権ロール管理者ロールを持つアカウント。
- セキュアなテナントを作成するには、有料の [Enterprise Agreement (EA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/understand-ea-roles) または [従量課金制](https://azure.microsoft.com/pricing/offers/ms-azr-0003p?cid=msft_learn) サブスクリプションが必要です。 [マイクロソフト オンライン サブスクリプション契約 (MOSA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts#microsoft-online-services-program) と [Microsoft 顧客契約 (MCA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts#microsoft-customer-agreement) の両方の課金アカウントがサポートされています。 また、テナント共同作成者ロールまたはサブスクリプション所有者/作成者ロールを使用して、選択したサブスクリプションに必要なAzure Resource Manager (ARM) アクセス許可も必要です。 課金アカウントの種類を特定するには、[Azure ポータルで課金アカウントを表示するを](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts)参照してください。

### フェーズ 1: 関連するテナント検出を有効にする

テナント検出は、テナントとのリレーションシップが監視可能な他の Microsoft Entra テナントを識別します。 これらの関係は、B2B コラボレーション、マルチテナント アプリケーションの使用状況、共有課金アカウントなどのシグナルに基づいています。 関連するテナントが表す内容の詳細については、「 [関連テナント」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/related-tenants)を参照してください。

#### 関連するテナントを有効にする

1. テナント ガバナンス管理者として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **テナント ガバナンス**&gt;**関連テナントを参照します**。
3. テナント検出機能の説明を確認します。
4. **[関連するテナントの検出] を選択します**。

Important

テナント検出の有効化は永続的です。 有効にすると、設定を元に戻すことはできません。

検出シグナルは、機能を有効にした後に集計を開始します。 データが反映されるまでに数日かかる場合があります。 テナント検出で使用されるシグナルとメトリックの詳細については、「テナント検出 [のシグナルとメトリック](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/signals-metrics)」を参照してください。

#### 検出されたテナントを確認して分類する

シグナルが集計されたら、関連するテナント のインベントリを確認し、各テナントを分類します。

1. **テナント ガバナンス**&gt;**関連するテナント**を参照して、完全な一覧を表示します。
2. 各テナント (B2B コラボレーション、マルチテナント アプリケーション、共有課金アカウント) の検出シグナルを確認します。
3. 初期メトリックと最近のメトリックを比較して、アクティビティが進行中か、増加しているか、休止中かを判断します。
4. 各テナントを次のいずれかのカテゴリに分類します。

    - **既知で許容可能**: 期待されるアクティビティを持つ明確に識別可能なテナント (パートナー、ベンダー、顧客)。 既知の関係性として記録します。 即時のガバナンス アクションは必要ありません。
    - **ガバナンスが必要**: 中程度または増加中のアクティビティと明確でない所有権を持つ内部的なテナント。 ガバナンス関係を調査し、確立することを検討します。
    - **潜在的に危険**: 予期しないアクティビティを持ち、明確な業務上の正当な理由がない不明なテナント。 検疫を検討してください。 詳細については、「[未承認テナントの検疫](https://learn.microsoft.com/ja-jp/entra/fundamentals/quarantine-unsanctioned-tenants)」を参照してください。

探索データの解釈に関する詳細なガイダンスについては、「 [テナント検出データの解釈](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-interpret-discovery-data)」を参照してください。

### フェーズ 2: ガバナンス ポリシー テンプレートを作成する

ガバナンス関係を確立する前に、1 つ以上のガバナンス ポリシー テンプレートを作成します。 ポリシー テンプレートは、ガバナンス関係の作成時にプロビジョニングされるアクセス許可とアプリケーションを定義します。

#### ポリシー テンプレートを作成する

1. テナント ガバナンス管理者として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **テナント ガバナンス**&gt;**Templates** に移動します。
3. [ **テンプレートの作成] を選択します**。
4. テンプレートを構成します。

    - **テナント間の委任された管理**: 割り当てる Microsoft Entra 組み込みロールを選択し、それらのロールを受け取る管理テナントのセキュリティ グループを指定します。
    - **マルチテナント アプリケーション** (省略可能): 管理されたテナントでプロビジョニングするカスタム アプリケーションを選択します。
5. テンプレートを [保存] します。

ポリシー テンプレートの更新は、既存のガバナンス関係には自動的には適用されません。 変更を適用するには、新しいガバナンス要求を送信し、管理されたテナントにそれを受け入れるようにします。 詳細については、「 [ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)」を参照してください。

#### 既定のポリシー テンプレートを構成する (省略可能)

セキュリティで保護されたアドオン テナント作成機能を使用する場合は、既定のポリシー テンプレートを構成します。 既定のテンプレートは、そのフローを通じて新しい管理テナントが作成されるときに自動的に適用されます。

1. ID `default`を使用してポリシー テンプレートを作成または更新します。
2. 新しいテナントの委任された管理ロールとアプリケーションを構成します。

既定のテンプレートが存在しない場合、セキュリティで保護されたアドオン フローを通じて作成された新しいテナントは、ガバナンス関係を自動的に取得しません。 詳細については、「 [管理されたテナントの作成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-tenant)参照してください。

### フェーズ 3: ガバナンス関係を設定する

ガバナンス関係は、管理テナントを 1 つ以上の統治されたテナントに接続します。 このプロセスは、テナントが課金アカウントを共有するかどうかによって異なります。 ガバナンス関係の背景については、「ガバナンスの [関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)」を参照してください。

#### 2 段階のハンドシェイク (請求アカウントを共有する関連テナント間)

テナント間に課金シグナルが存在する場合は、次の 2 段階のプロセスを使用します。

**手順 1: ガバナンス リクエストを送信する (管理テナント)**

1. テナント ガバナンス管理者として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **テナント ガバナンス**&gt;**管理されているテナント**を参照します。
3. [ **ガバナンス要求の送信]** を選択します。
4. 適用するターゲット テナントとポリシー テンプレートを選択します。
5. 要求を送信します。 要求は 14 日間有効です。

**手順 2: 要求を受け入れる (管理されたテナント)**

1. 管理されているテナントにテナント ガバナンス管理者としてサインインします。
2. **テナントのガバナンス**&gt;**テナントの管理**&gt;**受信要求** を参照します。
3. ポリシー テンプレートで定義されているロールとアプリケーションなど、要求の詳細を確認します。
4. **[Accept](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/承認)** を選択します。

#### 3 段階ハンドシェイク (共有請求がないテナント)

テナント間に課金シグナルが存在しない場合は、次の 3 つの手順を使用します。

**手順 1: 招待を送信する (管理されたテナント)**

1. 管理されているテナントにテナント ガバナンス管理者としてサインインします。
2. **テナント ガバナンス**&gt;**テナントの管理**&gt;**招待の送信**に関するページを参照します。
3. 将来の管理テナントに招待を送信します。 招待は 30 日間有効です。

**手順 2: ガバナンス要求を送信する (管理テナント)**

1. テナント ガバナンス&gt; で**ガバナンス**への招待を有効にします (まだ有効になっていない場合)。
2. **テナント ガバナンス**&gt;**管理されたテナント**&gt;**受け取った招待**を参照してください。
3. 招待を確認し、選択したポリシー テンプレートを使用してガバナンス要求を送信します。 要求は 14 日間有効です。

**手順 3: 要求を受け入れる (管理されたテナント)**

1. **テナントのガバナンス**&gt;**テナントの管理**&gt;**受信要求** を参照します。
2. 要求を確認して受け入れます。

#### リレーションシップを確認する

管理されたテナントが要求を受け入れた後、これらのリソースがプロビジョニングされていることを確認します。

- 両方のテナントにおけるガバナンス関係オブジェクト
- テナント間アクセス設定の更新
- GDAP ロールの割り当て (委任された管理が構成されている場合)
- マルチテナント アプリケーションのサービス プリンシパル (アプリケーション管理が構成されている場合)

完全なセットアップ手順については、「 [ガバナンス関係の設定」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-governance-relationship)参照してください。

### フェーズ 4: テナント間の委任された管理を実装する

構成された委任された管理とのガバナンス関係を確立した後、管理テナントの管理者は、ローカルアカウントまたは B2B アカウントなしで管理テナントを管理できます。 背景については、 [テナント間の委任された管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/cross-tenant-delegated-administration)に関するページを参照してください。

#### セキュリティ グループにユーザーを追加する

ガバナンス ポリシー テンプレートで指定されたセキュリティ グループへのテナント間アクセスが必要な管理者を追加します。

#### 管理されたテナントにサインインする

管理者は、管理されたテナントのドメインまたは ID を使用して、サポートされている管理ポータルにアクセスして、管理テナントにサインインします。

1. 管理ポータルの URL を開き、管理テナント識別子を追加します。次に例を示します。 `https://entra.microsoft.com/{governed-tenant-domain-or-id}`
2. ガバナンス側テナントの資格情報でサインインします。
3. 割り当てられたロールに基づいて管理タスクを実行します。

サポートされている管理ポータルには、Azure portal、Microsoft Entra 管理センター、Microsoft Intune、Exchange、SharePoint、Teams、および Microsoft 365 管理センターが含まれます。

#### 委任された管理ロールを更新する

ガバナンス関係を通じて割り当てられたロールを変更するには:

1. ガバナンス テナントのガバナンス ポリシー テンプレートを更新します。
2. 更新されたテンプレートを使用して、管理されるテナントに新しいガバナンス要求を送信します。
3. 管理されるテナントは、更新されたロールを適用する要求を確認して受け入れます。

詳細については、「 [テナント間の委任された管理の使用](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-delegated-administration) 」および「 [テナント管理者の管理アクティビティの監視」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-monitor-governing-activity)参照してください。

### フェーズ 5: 構成管理を設定する

構成管理を使用すると、目的の構成状態を定義し、テナントの誤差を監視できます。 構成の変更を検出する各テナントで監視を設定します。 背景については、「 [構成管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management)参照してください。

#### アクセス許可の設定

構成管理サービスには、テナント構成を読み取るために明示的なアクセス許可が必要です。

1. グローバル管理者または特権ロール [管理者として Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **テナント ガバナンス**&gt;**構成管理のアクセス許可**を参照します。
3. [ **アプリケーションのアクセス許可** ] タブで、監視するリソースの種類に必要な Microsoft Graph アプリケーションのアクセス許可を追加します (たとえば、条件付きアクセス ポリシーの `Policy.Read.All` )。
4. [ **Entra ロール** ] タブで、必要なロール (Teams リソースの Teams 閲覧者など) を割り当てます。
5. Exchange、セキュリティ、コンプライアンスの各リソースの場合は、それぞれのサービス管理センターでアクセス許可を割り当てます。

詳細な手順については、「 [テナント監視のアクセス許可を設定する」を参照してください](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-permissions-tenant-monitoring)。

#### 構成基準を作成する

構成基準は、目的のテナント構成状態の JSON 表現です。

1. 監視するリソースとプロパティを決定します。
2. JSON ベースラインを手動で作成するか、スナップショット API を使用して現在の構成を抽出して開始ベースラインを生成します。
3. ベースラインを編集して、適用する必要がある状態を定義します。

各ベースラインには、最大 200 個のリソース インスタンスを含めることができます。 1 日の全体的な制限は、すべてのモニターで 800 個のリソース インスタンスです。

詳細については、「 [構成管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management)参照してください。

#### モニターを作成する

1. **テナント ガバナンス**&gt;**構成管理**&gt;**Monitors** に移動します。
2. [ **モニターの作成] を選択します**。
3. [ **アクセス許可** ] ステップで、ベースライン内のリソースに必要なアクセス許可を確認して付与します。
4. **[構成基準**] ステップで、JSON ベースラインを貼り付けるか、アップロードします。 続行する前にベースラインを検証します。
5. **[確認**] ステップで、モニター名、説明、およびリソース数を確認します。
6. [ **モニターの作成] を選択します**。

モニターは 6 時間ごとに自動的に実行されます。 結果とドリフト データは、最初の実行後に使用できます。最大 6 時間かかる場合があります。

詳細については、「 [構成モニターの作成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-monitor)参照してください。

#### 結果を確認し、誤差に対処する

1. **テナント ガバナンス**&gt;**構成管理**&gt;**Monitors** に移動します。
2. [ **結果の監視** ] タブを選択して、実行の概要を表示します。
3. [ **構成ドリフト** ] タブを選択して、検出されたドリフトを表示します。
4. 各ドリフトについて、**Drifted プロパティ** の値を選択して、実際の値と予想される値の比較表示を確認します。

誤差に対処するには、ベースラインに一致するようにリソースを更新するか、許容可能な現在の状態を反映するようにベースラインを更新します。 次のモニター実行では、ドリフトが解決済みとして自動的にマークされます。

詳細については、「 [モニターの結果と構成の誤差」を参照](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-see-monitor-results)してください。

### 管理されたテナントを作成する (省略可能)

セキュリティで保護されたアドオン テナント作成機能を使用して、すぐに管理される新しいテナントを作成します。

1. 選択したサブスクリプションのテナント共同作成者ロールまたはサブスクリプション所有者/作成者ロールを使用して、[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **[Governed Workforce**] オプションを使用して新しいテナントを作成します。
3. Microsoft Entra ID Free 課金資産の Azure サブスクリプションとリソース グループを選択します。

システムはテナントを作成し、既定のポリシー テンプレートを使用してガバナンス関係を確立し、課金資産をプロビジョニングして、関連するテナント インベントリにテナントを追加します。

注

この機能を使用する前に、既定のガバナンス ポリシー テンプレートを構成する必要があります。 既定のテンプレートが存在しない場合、テナントは作成されますが、ガバナンス関係は確立されません。

詳細については、「 [管理された従業員テナントを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-tenant)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/faq"} -->
## Microsoft Entra テナント ガバナンスに関してよく寄せられる質問 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/faq
- Summary: 検出、ガバナンス関係、監視など、Microsoft Entra テナント ガバナンスに関する一般的な質問に対する回答を見つける

この記事では、Microsoft Entra テナント ガバナンスに関してよく寄せられる質問に回答します。

### 全般

#### Microsoft Graph API を使用してテナント ガバナンスを管理できますか?

はい。テナント ガバナンスを管理するために、一連の Microsoft Graph API を使用できます。 詳細については、 [Microsoft Graph API のドキュメントを参照してください](https://aka.ms/TenantGovernance/MSGraphAPI)。

#### テナント ガバナンスを使用するにはライセンスが必要ですか?

テナント ガバナンスは、無料、基本、およびプレミアムの機能を提供します。 機能ごとのライセンス要件の包括的な一覧については、 [Microsoft Entra のライセンスを](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#microsoft-entra-tenant-governance)参照してください。

#### Microsoft Entra テナント ガバナンスとマルチテナント組織機能の比較

Microsoft Entra テナント ガバナンスとマルチテナント組織機能は補完的です。 テナント ガバナンスにより、テナントの検出、テナント間の管理アクセス、テナント内の構成の監視が可能になります。 マルチテナント組織機能を使用すると、Microsoft 365 サービス内の Microsoft Entra テナント間でのエンドユーザーコラボレーションが可能になります。 組織内では、ガバナンス関係に関連するテナントの一覧は、マルチテナント組織内のテナントの一覧から独立しています。

### 関連テナント

#### 関連するすべてのテナントを所有していますか?

No. 関連するテナントは、検出されたテナントの所有権を意味するものではありません。 「関連テナント」とは、探索シグナルに基づき、テナントと過去または現在において関係があるテナントを指します。 この機能は、ID、アプリケーション、および課金システム全体に既に存在する証拠に基づいてテナント接続を表示することで、状況認識を提供します。 この認識により、組織は情報に基づいたガバナンスの決定を行うことができます。

#### テナント ガバナンスで、認識できない関連テナントが表示された場合はどうすればよいですか?

まず、テナントがコマースの課金アカウントを共有しているかどうかを確認します。 多くの場合、共有課金アカウントは、管理が必要なテナントを示します。 そのテナント内のユーザーは、課金アカウントにアクセスまたは変更するためのアクセス許可を持っているか、課金アカウントで支払われたサブスクリプションを持っている可能性があります。

また、B2B コラボレーション シグナルと、テナントと関連テナントの間のマルチテナント アプリケーションの使用状況を確認することもできます。 B2B の登録パターンとサインイン パターンによって、ユーザーが認識する対話が明らかにされる場合があります。 また、メール スキャン機能を使用して、それらの他のテナントに関する管理メールを検出することもできます。 必要に応じて、Exchange Online や Teams などの組織のコミュニケーション ツールを使用するユーザーに連絡して、リレーションシップが存在する理由を理解します。

#### 別のテナントの管理者がガバナンス要求を承認しない場合、組織を保護するにはどうすればよいですか?

別のテナントの管理者が拒否した場合、またはガバナンス要求に応答しない場合は、検疫ワークフローを実行して、関連するテナントのアクションから組織を保護します。 承認 [されていないテナントの検疫](https://learn.microsoft.com/ja-jp/entra/fundamentals/quarantine-unsanctioned-tenants) に関するページの手順に従って、他のテナントのユーザーまたはアプリケーションがリソースにアクセスできないようにします。 このアプローチにより、テナント内のデータのセキュリティとプライバシーが保護されます。

テストとして、送信 B2B ユーザー アクセスまたはコマース サービス のプロビジョニングを切断することを検討してください。 このアクションにより、他のテナントに要求の再考を求めるメッセージが表示される場合があります。

#### テナント ガバナンスは B2B 機能とどのように関連していますか?

一部のお客様は、マルチテナント管理に B2B アカウントを使用しています。 この方法では、すべてのテナントで B2B ユーザーごとにロールを割り当てる必要があります。 きめ細かい委任された管理者特権 (GDAP) は、B2B コラボレーション機能に代わることはありません。 ただし、マルチテナント管理のニーズでは、多くの場合、ガバナンス関係の GDAP アカウントを使用すると、最小限の特権のアクセス許可の割り当てと保守が容易になります。

### ガバナンス関係

#### クラウド サービス プロバイダー (CSP)、マネージド サービス プロバイダー (MSP)、またはマネージド セキュリティ サービス プロバイダー (MSSP) です。 これらの機能を使用して顧客テナントを管理できますか?

Yes. クラウド ソリューション プロバイダー (CSP)、マネージド サービス プロバイダー (MSP)、およびマネージド セキュリティ サービス プロバイダー (MSSP) は、テナント ガバナンス関係を使用して顧客テナントを管理できます。

ただし、テナント ガバナンスリレーションシップは、パートナー センターを通じて同じ 2 つのテナント間で [構成された GDAP リレーションシップ](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-introduction) と共存することはできません。 顧客テナントとのパートナー センター GDAP リレーションシップが既にある場合は、同じテナントとのテナント ガバナンス関係を作成する前に、まずそのパートナー センターのリレーションシップを削除する必要があります。

#### 管理されたテナントは独立して関係を終了できますか?

Yes. 管理されるテナントは、常にガバナンス関係を終了できます。 管理テナントの管理者は、管理されたテナントがリレーションシップを終了し、電子メール通知を受信したことを確認します。

#### テナント ガバナンスは多層リレーションシップをサポートしていますか?

はい、プレビューで。 テナントは、ダウンストリーム テナントを管理しながら、別のテナントによって管理できます。 各直接関係には、それぞれ独自の承認、アクセス許可、ライフサイクルがあります。 A が B を管理し、B が C を管理する場合でも、A が C へのアクセス権を自動的に取得することはありません。[多層ガバナンス関係を設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-multi-tier-governance)を参照してください。

#### ガバナンス リレーションシップの有効期限が切れますか？

はい、プレビューで。 必要に応じて、ガバナンス ポリシー テンプレートで有効期間を 1 ～ 730 日の範囲で設定できます。 管理されるテナントは有効期間を承認し、更新には有効期限が切れる前にその承認が必要です。 保留中の更新では、有効期限は一時停止されません。 「 [リレーションシップの有効期限と更新の管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-manage-relationship-expiration)」を参照してください。

#### 管理されたテナントに切り替えると、新たなアクセスが許可されますか?

No. プレビューの [テナントの管理] にある [Governed tenants] ビューでは、アクティブなガバナンス関係とアクティブな委任ロール グループのメンバーシップを使用してテナントを検出します。 切り替えでは既存のアクセス許可が使用され、リレーションシップやゲスト アカウントは作成されません。 [「管理されたテナント間の切り替え」を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-switch-governed-tenants)参照してください。

#### ガバナンス関係は PIM をサポートしていますか?

Yes. [グループに PIM を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups)使用すると、管理者は、リレーションシップで構成された GDAP アクセスを使用して他のテナントを管理する前に、管理テナントのグループ メンバーシップをアクティブ化できます。 管理テナントで構成され、管理テナント管理者に適用される PIM ポリシーはサポートされていません。

### 構成管理

#### 構成管理とリソース ポリシーの違い

[構成管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management) は、ベースラインからの誤差を検出します。 [リソース ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/resource-policy-overview)は、一致する Microsoft Graph リクエストを評価し、準拠していない変更をブロックできます。 既存のリソースはスキャンまたは修復されません。

機能を組み合わせて使用してドリフトを検出し、非準拠の変更の防止に役立てます。 各機能でサポートされているリソース、アクセス許可、ポリシー形式を確認します。これらは同じように使えるわけではありません。

#### 監視できる Microsoft のサービスとリソース

Microsoft テナント構成 API でサポートされている 200 を超えるリソースの種類のいずれかを監視します。 これらのリソースは、Microsoft Entra、Intune、Exchange Online、Teams、Security & Compliance (Defender および Purview) にまたがります。 サポートされているリソースの種類の完全な一覧については、テナント構成管理のドキュメント( [Entra](https://learn.microsoft.com/ja-jp/graph/utcm-entra-resources)、 [Exchange](https://learn.microsoft.com/ja-jp/graph/utcm-exchange-resources)、 [Intune](https://learn.microsoft.com/ja-jp/graph/utcm-intune-resources)、 [セキュリティとコンプライアンス](https://learn.microsoft.com/ja-jp/graph/utcm-securityandcompliance-resources)、 [Teams](https://learn.microsoft.com/ja-jp/graph/utcm-teams-resources)) を参照してください。

#### 構成基準の外観と作成方法

構成基準は、目的のテナント構成状態の宣言型 JSON 表現です。 手動で作成するか、スナップショット API を使用してテナントの現在の構成を抽出し、目的の状態に編集して開始ベースラインを生成します。

#### モニターはどのくらいの頻度で実行され、監視の頻度を制御できますか?

モニターを作成すると、それは定期的に自動的に実行されます。 既定の実行間隔は 6 時間ごとです。

#### 構成基準のサイズに制限はありますか?

監視ベースラインには、最大 200 個のリソース インスタンスを含めることができます。 1 日の全体の制限は、テナント内のすべてのモニターで 800 個のリソース インスタンスです。

#### 許可されているよりも多くのリソースを監視またはスナップショットを作成しようとするとどうなりますか?

新しいモニターまたはスナップショット ジョブは、作成時に失敗します。 たとえば、既存のモニターが既に 800 個のリソース インスタンスの完全な日次クォータを使用している場合、別のモニターを作成しようとすると、制限を超えるため失敗します。

#### 監視サービスが構成の誤差を検出した場合、どのように修正すればよいですか?

選択したツールを使用して、管理センター、PowerShell、Graph API などのリソース構成を更新します。 次にモニターを実行すると、リソースが構成基準と一致することが検出され、ドリフトがアクティブではなくなったと自動的にマークされます。

#### 同じベースラインを使用して複数のテナント間の構成を監視できますか?

同じ構成基準ファイルを再利用して、異なるテナントにモニターを作成します。 複数のテナントにモニターを作成したり、複数のテナントの構成のずれを検出したりするには、各テナントに個別にサインインし、そのテナントでタスクを実行します。

#### 複数のモニターで同じリソースに対して異なる必須状態が定義されている場合はどうなりますか?

どちらのモニターも正常に実行されますが、それぞれが独自のベースラインに対するドリフトを個別に評価します。 たとえば、モニター 1 でプロパティ A が `true` され、モニター 2 でプロパティ A が `false`されると想定されている場合、モニターは異なる結果を報告します。 実際の状態が `true`場合、モニター 2 のみがドリフトを報告します。 ベースラインの競合を回避するために、リソースごとに 1 つの必要な状態を定義します。

### セキュリティで保護されたテナントの作成

#### テナントを作成するときにサブスクリプションを選択する必要がある理由

セキュリティで保護されたアドオン テナント作成機能を使用するには、Microsoft 顧客契約 (MCA) サブスクリプションに対する所有者または共同作成者のアクセス許可が必要です。 選択したサブスクリプションは、システムが新しいテナントの Microsoft Entra ID Free 課金資産を格納する場所です。

#### Microsoft Entra ID の Free 課金資産とは

Microsoft Entra ID Free は、課金アカウント内の Microsoft Entra テナントを表す無料の課金資産です。 この資産は、テナントの商用所有権と法的所有権を示します。 Microsoft サポート チームは、これを使用してアクセスを復元したり、機密性の高い要求を安全に処理したりできます。 各課金資産は 1 つの Microsoft Entra テナントに直接関連付けられており、グローバル管理者によってテナントが削除されない限り、有効期限が切れたり削除されたりすることはありません。 詳細については、「 [Microsoft Entra ID Free」を](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/microsoft-entra-id-free)参照してください。

#### アドオン テナントはどのように管理されますか?

組織内のユーザーが、Microsoft Entra 管理センターのセキュリティで保護されたアドオン テナント作成フロー (または API を介して) を使用して新しいテナントを作成すると、システムによってガバナンス関係が自動的に作成されます。 この関係は、既定のガバナンス ポリシー テンプレートを使用して、ホーム (管理) テナントとアドオン (管理) テナントを接続します。 既定のテンプレートが定義されていない場合、リレーションシップは確立されません。

#### 管理されたテナントからアドオン テナントを作成できますか?

Yes. テナントが別のテナントによって管理されている場合でも、アドオン テナントを作成できます。 これらのアドオン テナントは、あなたのテナントによって管理されます。 多層ガバナンスでは、プレビュー段階の既存のテナントとの個別に承認されたリレーションシップもサポートされます。 [多層ガバナンス関係の設定を](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-multi-tier-governance)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/governance-policy-templates"} -->
## ガバナンス ポリシー テンプレート - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates
- Summary: ガバナンス ポリシー テンプレートと、それらを使用して Microsoft Entra のテナント間で一貫したガバナンスを適用する方法について説明します

ガバナンス ポリシー テンプレートは、テナント ガバナンス サービスの基本コンポーネントであり、組織が Microsoft Entra テナントを大規模にセキュリティで保護するのに役立ちます。 テナント間でガバナンス関係を確立する前に、リレーションシップの動作を定義するガバナンス ポリシー テンプレートを作成します。 これらのテンプレートは、異なるガバナンス 関係間で再利用可能であり、テナント間アクセスの一貫性のあるスケーラブルな管理を可能にします。

Note

ガバナンス ポリシー テンプレートは、ガバナンス関係のテナント間アクセスを定義します。 それらは[リソース ポリシー定義](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/resource-policy-concepts)ではありません。それは、Rego を使用してリソースの変更を評価します。 ガバナンス ポリシー テンプレートを作成してもリソース ポリシーの割り当ては作成されません。

### ガバナンス ポリシー テンプレートのしくみ

ガバナンス ポリシー テンプレートは、ガバナンス関係のブループリントとして機能します。 テンプレートを作成するときに、次の 3 つのアクセス領域を定義できます。

- テナント間の委任された管理ロール - 管理テナントのユーザーが管理テナントに持つ Microsoft Entra 組み込みロールを指定します。
- テナント構成のアクセス許可 - テナント構成管理のアプリケーションと委任されたアクセス許可を追加します。
- マルチテナント アプリケーション - テナント間で作成および管理するカスタム アプリケーションを選択します。

テンプレートを作成したら、それを使用して、異なるガバナンス テナントとの複数のガバナンス関係を確立し、組織全体で一貫したアクセス ポリシーを確保できます。

ガバナンス関係を作成すると、テナント ガバナンスによって、そのリレーションシップを使用してポリシー スナップショットがキャプチャされ、格納されます。 このスナップショットは、リレーションシップを確立または最後に更新した時点で適用されたロールとアクセス許可を表します。

ガバナンス ポリシー テンプレートを更新しても、そのテンプレートを使用して作成したリレーションシップは自動的に更新されません。 この設計により、管理されるテナントは常に、リレーションシップの必要なアクセス許可の変更を確認できます。 アクティブなリレーションシップにアクセス許可の更新を適用するには、要求と承認のプロセスを繰り返す必要があります。

### リレーションシップの有効期間 (プレビュー)

必要に応じて、 **リレーションシップの有効期間** を 1 ~ 730 日の整数に設定できます。 ガバナンス対象テナントは、ガバナンス要求内のアクセス許可とともに有効期間を確認します。 受け入れ時に、リレーションシップは承認済みの有効期間を格納し、その有効期限を計算します。

設定されていない有効期間では、有効期限のないリレーションシップが作成されます。 テンプレートを編集しても、アクティブなリレーションシップの有効期間は自動的に変更されません。 新しい条件を適用するには、同じテンプレート ID を使用して新しい **Initial** 要求を送信し、ガバナンス対象テナントがそれを承認する必要があります。

更新では、新しいバージョンのテンプレートではなく、リレーションシップのポリシー スナップショットに既に格納されている有効期間とアクセス許可が使用されます。 「 [リレーションシップの有効期限と更新の管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-manage-relationship-expiration)」を参照してください。

### テナント間の委任管理構成

Microsoft Entra 組み込みロールを選択し、それらを管理テナントのグループに割り当てることで、そのグループ内のどのロール (およびアクセス レベル) ユーザーが管理テナントに含まれるかを定義します。 これらのロールを使用すると、ユーザーは次のことができます。

- 管理対象のテナントに、管理者テナントの資格情報を使用してサインインします。
- そのテナントにローカルまたは企業間 (B2B) アカウントを必要とせずに、管理されたテナントを管理します。

各グループには複数のロールの割り当てを割り当てることができ、各ポリシー テンプレートには複数のグループを定義できます。 ガバナンス関係を作成すると、テナント ガバナンスによって、管理されるテナントに [詳細な委任された管理者特権 (GDAP)](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/cross-tenant-delegated-administration) ロールの割り当てが作成されます。

### テナントの構成のアクセス許可

**ポリシー テンプレートの作成**ウィザードで、オプションのテナント構成手順を使用して、**テナント構成**管理のアプリケーションと委任されたアクセス許可を追加します。

アプリケーションのアクセス許可は、スナップショットのキャプチャやモニターの実行など、アプリ専用の操作をサポートします。 委任のアクセス許可は、サインインした管理者に代わって構成の展開をサポートします。 これらの API アクセス許可は、管理者グループに割り当てられたテナント間の委任された管理ロールとは別です。 ワークロード固有の要件については、「 [構成管理サービスのアクセス許可の構成」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-permissions-tenant-monitoring)を参照してください。

### マルチテナント アプリケーションの構成

ポリシー テンプレートでカスタムのマルチテナント アプリケーションを選択することで、一元化されたアプリケーション管理を有効にすることができます。 ガバナンス関係を作成すると、テナント ガバナンスによって、管理されるテナントに同じアクセス許可を持つサービス プリンシパルが作成されます。

この機能を使用すると、中央管理テナントから大規模なカスタムマルチテナント アプリケーションを管理できます。 最小限の特権を持つアプリ アクセスを監視および維持するために、すべてのテナントに個別にアクセスする必要はありません。

たとえば、Contoso Resource Manager という名前のカスタム 基幹業務アプリを構築し、テナント全体のリソース構成の監視、レポート、自動化を担当しているとします。 ガバナンス関係を使用して、適切なプロビジョニングされたアクセス許可が同意された状態で、管理テナント全体に Contoso Resource Manager のサービス プリンシパル インスタンスを設定します。 アクセス許可を追加または削除する必要がある場合は、テナントごとに変更を加えたりアクセス許可に同意したりするのではなく、ガバナンス関係を通じて行います。

### 既定のポリシー テンプレート

既定のポリシー テンプレートは、セキュリティで保護されたテナント作成シナリオに使用される特別なテンプレートです。 新しいアドオン テナントを作成すると、テナント ガバナンスは、既定のポリシー テンプレートを使用して、親テナントとアドオン テナントの間にガバナンス関係を自動的に確立します。 このセットアップにより、新しいテナントが最初から一元化されたテナント管理の対象になります。

既定のポリシー テンプレートには、次の特性があります。

- **一意識別子**: GUID の代わりに、既定のポリシー テンプレートの ID は "default" です。
- **構成が必要**: 既定のポリシー テンプレートを使用するには、事前に構成する必要があります。

アドオン テナントの作成時に自動的に作成されたリレーションシップは、リレーションシップの有効期限から除外されます。 既定のテンプレートで有効期間を設定しても、自動的に作成されたリレーションシップの有効期間のスケジュールはそれだけでは設定されません。

### 制限事項

ガバナンス ポリシー テンプレートには、次の制限事項が適用されます。

| 制限 | Value |
| --- | --- |
| テンプレートあたりのマルチテナント アプリケーションの最大数 | 10 |
| マルチテナント アプリケーションあたりのアクセス許可の最大数 | 100 |
| テンプレートあたりのロールの割り当ての最大数 | 10 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/governance-relationships"} -->
## テナント ガバナンスにおけるガバナンス関係 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships
- Summary: ガバナンス関係と、Microsoft Entra テナント ガバナンスでテナントの一元管理を可能にする方法について説明します

ガバナンス関係により、2 つの Microsoft Entra テナント間に方向接続が確立されます。 1 つのテナント ( *管理* テナント) が別のテナント ( *管理テナント* ) を管理します。 これらの関係により、組織は一元的な場所から複数のテナントを大規模に安全に管理できます。

ガバナンス関係により、次の 4 つの主要なシナリオが可能になります。

| シナリオ | 説明 |
| --- | --- |
| テナント間で委任された管理権限 | ガバナンス関係を使用して、複数の Microsoft Entra テナント間 **で最小特権の管理アクセス** を一元化します。 管理者は、管理テナントのアカウントを使用してサインインします。 この方法により、すべての管理テナントでローカルまたは B2B 管理者アカウントを作成および管理する必要がなくなります。 |
| マルチテナント アプリケーション管理 | 管理テナントからカスタムのマルチテナント アプリケーションを管理します。 管理者は、各テナントに個別にサインインすることなく、管理されているテナント間で最小特権のアプリケーション アクセスを監視および維持できます。 この方法により、運用上のオーバーヘッドと構成の誤差が軽減されます。 |
| テナント構成の管理 | ガバナンス関係でテナント間の委任された管理を構成した場合は、この管理アクセスを使用して、テナントが組織のセキュリティとコンプライアンスの目標を継続的に満たしていることを確認します。 |
| セキュリティで保護されたテナントの作成 | 既存のテナントから新しいアドオン テナントを作成すると、テナント ガバナンスは、既定のガバナンス ポリシー テンプレートを使用して、親テナントと新しいテナントの間にガバナンス関係を自動的に確立します。 この手順により、新しく作成されたテナントが一元化された管理とガバナンスの制御下にすぐに移動され、管理されていないテナントや正しく構成されていないテナントのリスクが軽減されます。 |

### リレーションシップ ハンドシェイク

2 つの Microsoft Entra テナントは、3 ステップハンドシェイクを通じて新しいガバナンス関係を作成できます。 新しいガバナンス関係を作成したり、既存のガバナンス関係を更新したりするには、両方のテナントの管理者が、管理テナントに対して持つロールとアクセス許可を構成し、同意する必要があります。

1. 将来の統治されるテナントは、将来の統治するテナントにガバナンスの招待を送信します。
2. ガバナンスへの招待を受け取ると、将来のガバナンス テナントは、将来のガバナンス テナントにガバナンス要求を送信します (選択したガバナンス ポリシー テンプレートを使用)。
3. 将来管理されるテナントが要求を確認して受け入れると、テナントはガバナンス関係を確立します。

これらの条件を満たすテナントは、招待手順をスキップできます。

- 将来の管理テナントは、共有課金アカウントを使用したテナント検出を通じて、将来管理されるテナントを関連テナントとして識別します。
- アクティブなガバナンス関係のテナントは、招待手順をスキップしてリレーションシップを更新したり、新しいリレーションシップを作成したりすることができます。

### リレーションシップのライフサイクル

ガバナンス関係は、作成から終了まで、複数の状態を経て移動します。 次のセクションでは、要求と確立されたリレーションシップの両方の状態について説明します。

#### リクエストの状態

ガバナンスの要求は、以下の各段階を経て処理されます:

| 状態 | 説明 |
| --- | --- |
| 保留中 | 管理テナントは要求を送信し、管理されたテナントからの応答を待機します。 |
| 承認済み | 管理されたテナントが要求を受け入れ、ガバナンス関係を作成しました。 |
| 拒否 | 管理されたテナントが要求を拒否しました。 |

#### リレーションシップの状態

ガバナンス関係は、次の状態を経て進行します。

| 状態 | 説明 |
| --- | --- |
| アクティブ | 関係が確立され、運用されています。 |
| 終了が要求されました | 管理テナントは、リレーションシップの終了を要求しました。 |
| 終了 | リレーションシップは、解約または契約期間の満了により終了しました。 テナント ガバナンスは、そのリレーションシップを通じてのみ付与されたアクセス権を削除し、存続するリレーションシップまたは関係のない許可に必要なリソースを保持します。 |

#### 有効期限と更新 (プレビュー)

必要に応じて、ガバナンス ポリシー テンプレートでリレーションシップの有効期間を 1 日から 730 日まで構成できます。 管理されたテナントは、ガバナンス要求を受け入れるときに、その有効期間を確認して承認します。 有効期間が構成されていない場合、リレーションシップは自動的に期限切れになりません。

管理テナントは有効期限が切れる前に更新を要求でき、管理されるテナントはそれを承認する必要があります。 更新では、リレーションシップ ID、アクセス許可、および既存のポリシー スナップショットが保持されます。 新しい有効期限は、更新の受け入れ時刻に、アクティブなリレーションシップに格納されている有効期間を加えたものです。

保留中の更新では、有効期限は一時停止されません。 期限前に更新が承認されない場合、テナント ガバナンスはリレーションシップを終了し、その排他的アクセスを削除します。 有効期限の警告は、別のリレーションシップの状態ではありません。

セットアップ、通知、クリーンアップ動作、およびアドオン テナントの例外については、「 [リレーションシップの有効期限と更新の管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-manage-relationship-expiration)」を参照してください。

### ガバナンス モデル

テナントのペア間にガバナンス関係を設定する場合は、サポートされているこれらのモデルに注意してください。

| サポートされていますか？ | モデルの種類 | 説明 |
| --- | --- | --- |
| ✅ | 1 対多 | テナントは、複数のテナントを管理できます。 |
| ✅ | 多対一 | 複数の管理者が 1 つのテナントを管理することができます。 |
| ✅ (プレビュー) | 多層 | テナントは、ダウンストリーム テナントを管理しながら、別のテナントによって管理できます。 各直接リレーションシップには、独立した承認が必要であり、独自のアクセス許可が定義されています。 アクセスは連鎖内で下位に継承されません。 |

たとえば、A が B を管理し、B が C を管理している場合、A は C に自動的にアクセスしません。Cを管理するには、AはCと独自の直接的な関係を必要とし、Cによって承認される。各リレーションシップには、独立したポリシー スナップショットとライフサイクルがあります。

チュートリアルについては、「 [多層ガバナンスリレーションシップの設定](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-multi-tier-governance)」を参照してください。

### 管理されたテナントを切り替える (プレビュー)

**管理対象テナント** ビューは、&gt;&gt;**Manage tenants** の下にあり、アクティブなリレーションシップと適格な委任ロール グループ メンバーシップを通じて利用可能なテナントをユーザーが見つけて切り替えるのに役立ちます。 切り替えでは既存のアクセスが使用されます。新しいアクセス許可が付与されたり、B2B ゲスト アカウントが作成されたりすることはありません。

前提条件と手順については、「 [管理されたテナント間の切り替え](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-switch-governed-tenants)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-create-configuration-deployment"} -->
## 構成のデプロイを作成する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-configuration-deployment
- Summary: ホームテナントと管理テナントにベースライン構成をデプロイし、Microsoft Entraテナント ガバナンスで部分的または失敗したデプロイを処理する方法について説明します。

構成デプロイを使用して、ベースライン定義の構成をホーム テナントまたはガバナンス対象テナントに適用します。 デプロイは、ベースライン JSON、スナップショット、または構成基準テンプレートから作成できます。

### Prerequisites

- [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
- テナントには、 **テナント ガバナンス Basic** または **テナント ガバナンス Premium** のライセンスがあります。 [Microsoft Entra Tenant Governance のライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)を参照してください。
- [構成のデプロイでサポートされているリソース](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-deployments#supported-resources)と適用する設定のみを含む、確認済みのベースライン。 現在、サポートされているのは、一覧にある Microsoft Entra のリソースの種類 15 種類と Exchange のリソースの種類 8 種類のみです。
- 選択したワークロード リソースのテナント構成管理サービスと管理者ロールに付与される委任された書き込みアクセス許可。 デプロイは、サインインしている管理者に代わって実行されます。 アプリケーションのアクセス許可、サービス プリンシパルのロールの割り当て、あるいは監視用の読み取りアクセス許可だけでは不十分です。
- 別のテナントの場合は、アクティブな [ガバナンス関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)、必要な委任アクセス許可、およびターゲット テナントでのワークロードへのアクセスが必要です。

開始する前に、[Tenant Governance のライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)を確認し、[構成管理サービスのアクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-permissions-tenant-monitoring)を設定してください。

### デプロイを開始する

デプロイの作成を開始するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **[テナント ガバナンス]** を参照します。 [ **テナント管理**] で、[ホーム テナントの **構成展開** ] を選択します。 **その他のテナント** で、管理対象テナントの **構成デプロイ** を選択します。
3. **構成のデプロイ** を選択します。

[Image: デプロイ構成コマンドとターゲット テナントを含むデプロイ一覧のスクリーンショット。]

### 展開ウィザードを完了する

ベースラインテナントとターゲットテナントを構成します。

1. ガバナンス対象テナントのデプロイの場合は、**Tenants** でターゲット テナントを選択します。 この手順は、現在のテナントを使用するホーム テナントのデプロイには表示されません。
2. **[設定]** で、デプロイ名とオプションの説明を入力します。
3. **構成基準**で、ベースライン JSON をアップロードするか、スナップショットをインポートするか、構成基準テンプレートを選択します。
4. テナント固有のリソース参照、依存関係、デプロイによって変更される設定を確認します。
5. **[アクセス許可]** で、選択したワークロードとテナントの委任された書き込みアクセス許可の準備状況を確認します。 サービス プリンシパルに割り当てられたアプリケーションのアクセス許可とロールは、このチェックを満たしていません。 この手順では評価されない、サインインした管理者のワークロード ロールを個別に確認します。
6. **継続的な監視**では、プロビジョニング後に構成ドリフトを監視するかどうかを選択します。 同じ構成から別のモニターを作成する場合は **[はい]** を選択し、モニターを作成せずに展開する場合は **[いいえ]** を選択します。
7. [**確認**] で、ターゲット テナント、ベースライン、および継続的な監視の選択を確認し、[**構成のデプロイ**] を選択します。

追加の管理対象テナントに対してプロセスを繰り返し、各ターゲットについてテナント固有の値とアクセス許可を確認します。

Important

デプロイによって、選択したテナントのリソース設定が変更されます。 確認する前に、特に別のテナントからキャプチャされた設定を展開するときに、ベースラインと影響を確認します。

### デプロイの状態を確認する

デプロイの詳細を開き、更新して進行状況を追跡します。 デプロイの一覧には、デプロイ ライフサイクルの **実行中** または **完了** が表示されます。 **完了** でも、すべてのリソースが正常にデプロイされたことを意味するものではありません。 **デプロイの結果**を開いて実行結果を確認し、**リソース デプロイの失敗**を開いて失敗したリソースを調査します。

| Status | 何をすべきか |
| --- | --- |
| **進行中** | デプロイが完了するまで進行状況を追跡します。 |
| **成功** | 結果の構成をモニターで検証します。 |
| **部分的に成功** | 成功した変更を特定し、失敗したリソースのエラーを確認します。 |
| **失敗** | 別の試行の前に、エラーの詳細と実際のリソースの状態を確認してください。 |

デプロイが失敗した、または部分的に成功したとしても、変更が一切適用されなかったことを意味するわけではありません。 成功した変更がロールバックされたとは想定しないでください。

詳細ビューには、ベースライン のバージョン、ターゲット テナント、デプロイの結果が表示されます。

[Image: ターゲット テナント、ベースライン バージョン、および実行状態を示すデプロイの詳細のスクリーンショット。]

### 失敗または部分的に成功したデプロイを処理する

デプロイ エラーに対処するには、次の手順に従います。

1. デプロイの詳細を開き、失敗したリソースとそのエラーを特定します。
2. 成功したリソースを確認し、それらのターゲット テナントでの現在の状態を確認します。
3. 報告されたアクセス許可、依存関係、またはベースラインの問題を解決します。 別のテナントの場合は、ガバナンス関係と委任されたアクセスも確認します。
4. 変更を再試行する前に、現在のテナントの状態に対してベースラインを確認します。
5. ホーム テナントのデプロイが完了したら、**Redeploy** を使用して、保存されている構成を再度適用します。 管理テナント展開の場合は、構成の更新フローを使用するか、新しいデプロイを作成します。スタンドアロンの **再デプロイ** アクションは使用できません。
6. 新しい結果を確認し、モニターを使用してベースラインとの整合性を確認します。

受け入れられた構成更新プログラムは、別のデプロイの実行が完了したことを証明するわけではありません。 同じ変更をもう一度送信する前に、デプロイを再読み込みし、**デプロイの結果**を確認します。

### デプロイされた構成を確認する

デプロイ ベースラインとターゲット テナントの [構成モニター](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-monitor) を作成または更新します。 完了したモニターの実行と残りのドリフトを確認します。

**進行中の監視** で **はい** を選択した場合は、別のモニターが作成されたことを確認します。 継続的な監視を作成できなかったという警告は、デプロイを元に戻しません。 モニター エラーを解決し、必要に応じてモニターを個別に作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-create-monitor"} -->
## 構成モニターを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-monitor
- Summary: Microsoft Entra テナント ガバナンスで、ホーム テナントまたは管理されたテナントの構成モニターを作成する方法について説明します。

構成モニターは、構成基準に対してテナントを評価し、構成の誤差を報告します。 テナントが既知の適切な構成に準拠しているかどうかを追跡する場合は、モニターを使用します。

構成管理では、ホーム テナントと、ガバナンス関係を介して接続されている他のテナントでの操作がサポートされます。

### Prerequisites

- [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
- テナントには、 **テナント ガバナンス Basic** または **テナント ガバナンス Premium** のライセンスがあります。 Basic には、ホーム テナントと管理対象テナントでの監視が含まれます。Premium は、テナント間の監視のためだけに必要というわけではありません。 ライセンス要件とリソース容量については、「[Microsoft Entra Tenant Governance のライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)」を参照してください。
- モニターの構成基準に含まれるリソースの種類に対する読み取りアクセス許可があります。
- テナント構成管理サービスには、監視ベースラインに含まれるワークロードとリソースの種類に対するアクセス許可があります。 サービスのアクセス許可を割り当てるまたは削除するには、「 [構成管理サービスのアクセス許可を構成する」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-permissions-tenant-monitoring)を参照してください。
- 別のテナントを監視するために、アクティブな [ガバナンス関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships) によって、あなたのテナントが管理対象テナントに接続されます。 必要な委任されたアクセス許可を構成し、委任されたロールで、そのテナント内の選択したリソースを読み取ることができるようにします。

### モニターの作成を開始する

構成モニターの作成を開始するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **[テナント ガバナンス]** を参照します。 [ **テナント管理**] で、ホーム テナントの **Monitors** を選択します。 **その他のテナント** で、ガバナンス対象のテナントについて **監視 (プレビュー)** を選択します。
3. **新規監視**を選択します。

[Image: [新しいモニター] コマンドと [テナント ガバナンス] ナビゲーションを含むモニター一覧のスクリーンショット。]

### モニター ウィザードを完了する

ウィザードの手順を完了して、モニターを構成して作成します。

1. 管理テナント モニターの場合は、**Tenants** でターゲット テナントを選択します。 この手順は、現在のテナントを使用するホーム テナント モニターには表示されません。
2. **[設定]** で、モニター名とオプションの説明を入力します。 管理対象テナントのモニター名には、8～256文字を含める必要があり、使用できるのは英字、数字、スペースのみです。
3. **[構成基準]** で、ベースライン JSON ファイルをアップロードし、[**スナップショットからインポート]** を選択するか、構成基準テンプレートを選択します。 [ **スナップショットからインポート]** を選択した場合は、スナップショット名で検索し、スナップショットを選択して、[インポート] を選択 **します**。 ページ内エディターを使用して、構成基準を手動で作成または編集できます。
4. **[アクセス許可]** で、選択したターゲット テナントに対するサービスのアプリケーションのアクセス許可とロールの割り当てを確認します。これには、サービスに次のアクセス許可があるかどうかが含まれます。

    - Microsoft Entraまたは Intune リソースを監視するために必要なMicrosoft Graph リソースを読み取る。
    - Exchangeに対して認証し、Exchange、Defender、または Purview リソースを監視します。
    - Teams のリソースを監視するには、 **Teams 閲覧者** ロールを使用します。

    Note

    この手順は読み取り専用です。 選択したリソースでモニターを作成する権限がユーザーに付与されているかどうかは評価されません。 また、構成管理サービスに割り当てられたアクセス許可が、Exchange Online、Defender、または Purview 内でローカルに割り当てられているので、それらのサービス内のリソースを含むモニターを作成するのに十分かどうかも表示または検証されません。
5. 準備状況に不足しているアクセス許可が表示される場合は、**構成管理のアクセス許可**でそれらを構成し、準備状況を再度確認します。 別のテナントの場合は、ガバナンス関係と委任されたアクセスがアクティブであることを確認します。
6. [**確認**] で、ターゲット テナントとベースラインを確認し、概要を確認して、モニターを作成します。

モニターを作成すると、そのスケジュールに従って自動的に実行されます。 結果は、最初の実行が完了した後に利用可能です。 以前のバージョンのエクスペリエンスのホーム テナント ウィザードでは、**設定**から開始するのではなく、**構成基準**の前に **アクセス許可** が表示されます。

モニターの結果と構成の誤差を確認する方法については、 [モニターの結果の表示とモニターの管理に関するページを](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-see-monitor-results)参照してください。

### 他のテナントの監視のトラブルシューティング (プレビュー)

governed-tenant モニターの一覧には、各モニターのターゲット テナントが表示されます。

[Image: ターゲット テナントと各モニターの状態を示す管理対象テナント モニターのスクリーンショット。]

対象のテナントが利用できない場合は、ガバナンス関係とそのテナントへのアクセス権限を確認してください。 作成またはそれ以降の実行が失敗した場合は、エラー内容と、ターゲット ワークロードに対するアクセス許可の準備状況を確認します。 関係の変更、削除された同意、またはワークロード固有のロールの不足により、作成が成功した場合でも、後で実行できなくなる可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-create-snapshots"} -->
## 構成スナップショットを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-snapshots
- Summary: Microsoft Entra テナント ガバナンスでテナント構成をキャプチャし、ベースライン テンプレート、デプロイ、およびモニターにスナップショットを使用する方法について説明します。

構成スナップショットは、選択したテナント構成リソースの現在の状態をキャプチャします。 既知の適切な構成でテナントの構成ドリフトを監視するための構成基準を確立する場合、または監査証拠の構成データを収集する場合は、スナップショットを作成します。

構成基準テンプレート、デプロイ、またはモニターの開始点としてスナップショットを使用します。 **スナップショット &gt; テンプレートまたはベースライン &gt; デプロイまたはモニター**。 スナップショットは実際の設定をキャプチャしますが、必ずしも承認された設定であるとは限りません。 再利用する前に、キャプチャしたベースラインを確認して編集してください。

### Prerequisites

- [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
- テナントには、 **テナント ガバナンス Basic** または **テナント ガバナンス Premium** のライセンスがあります。 現在のライセンス要件については、「[テナント ガバナンス のライセンスMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)」を参照してください。
- テナント ガバナンス Basic には、スナップショットを作成できるリソースの数のクォータが含まれています。 テナントは、テナント ガバナンス Premium ライセンスごとにスナップショットされたリソースの追加クォータを取得します。 テナントが月単位のクォータを超えている場合、新しいスナップショットを作成することはできません。
- スナップショットに含まれるすべてのリソースの種類に対する読み取りアクセス許可があります。
- テナント構成管理サービスには、スナップショットに含まれるすべてのワークロードとリソースの種類に対するサービス承認があります。 サービスのアクセス許可を割り当てるまたは削除するには、「 [構成管理サービスのアクセス許可を構成する」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-set-up-permissions-tenant-monitoring)を参照してください。

### スナップショットの作成

構成スナップショットを作成するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **テナント ガバナンス**&gt;**スナップショット**を参照します。
3. [ **新しいスナップショット]** を選択します。
4. サービスとリソースの選択手順で、スナップショットに含めるリソースの種類を選択します。
5. **[設定]** で、文字、数字、スペースのみを使用して 8 ~ 32 文字の表示名を入力し、オプションの説明を入力します。
6. **[アクセス許可]** で、サービスに次のアクセス許可があるかどうかを確認します。

    - 必要なMicrosoft Graph リソースを読み取り、Microsoft Entraまたは Intune リソースのスナップショットを作成します。
    - Exchange、Defender、または Purview リソースのスナップショットを作成するために、Exchangeに対して認証します。
    - Teams のリソースのスナップショットを作成するには、 **Teams 閲覧者** ロールを使用します。

    Note

    この手順では、選択したリソースでスナップショットを作成する権限がユーザーに付与されているかどうかを評価しません。 また、構成管理サービスに割り当てられたアクセス許可が、Exchange Online、Defender、または Purview 内でローカルに割り当てられているので、それらのサービス内のリソースを含むスナップショットを作成するのに十分かどうかも表示または検証されません。
7. [ **確認と作成**] で概要を確認し、スナップショットを作成します。

### スナップショットの状態を確認する

スナップショットの作成は非同期です。 スナップショットが [ **未開始** ] から **[進行中] に進行します**。 スナップショットが成功、失敗、または部分的に成功するまで進行状況を確認するには、コマンド バーの **[更新** ] を選択します。 スナップショットの完了にかかる時間は、スナップショットを作成するリソースの数とほぼ比例します。

スナップショットの一覧には、各スナップショットの状態と共に作成と有効期限が表示されます。

[Image: [新しいスナップショット] コマンド、状態、作成時刻、有効期限を含むスナップショットのスクリーンショット。]

### スナップショットの詳細を表示する

完了したスナップショットの詳細を表示するには、次の手順に従います。

1. スナップショットの一覧から完了したスナップショットを開きます。
2. [ **概要** ] タブで、名前、説明、作成時刻、完了時間、有効期限、状態、および含まれるリソース数を確認します。 エラーがある場合は、このページに表示されます。 エラーを展開して詳細を表示できます。
3. [ **構成基準** ] タブで、生成された構成基準 JSON を表示またはダウンロードします。

Important

スナップショット ジョブとその生成されたスナップショットは、7 日間保持されます。 有効期限が切れる前にベースライン JSON をダウンロードして保存します (再利用する必要がある場合)。

### スナップショットをベースライン テンプレートとして使用する (プレビュー)

キャプチャした設定を再利用可能な標準に変換するには、次の手順に従います。

1. 完了したスナップショットを開き、その状態とエラーを確認します。 部分的に成功した場合は、ベースラインとして使用する前に、不足しているリソースを特定してください。
2. **構成ベースライン**で、生成された JSON をダウンロードします。
3. リソース設定を確認し、承認された構成を反映するように更新します。
4. [レビュー済みの JSON をアップロードするか、スナップショットをインポートして構成ベースライン テンプレートを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-use-configuration-baseline-templates#create-a-template)します。

スナップショットの有効期限が切れた場合にソース構成が削除されないように、承認されたベースライン バージョンをスナップショットとは別に保存します。

### スナップショットからモニターを作成する

完了したスナップショットから構成モニターを作成するには、次の手順に従います。

1. 完了したスナップショットを開きます。
2. **監視として作成** を選択します。
3. スナップショット ベースラインがインポートされた状態で、モニター作成ウィザードが開きます。 スナップショットのみのフィールド ( `@odata` メタデータやオブジェクト ID など) はベースラインから削除されます。 [「構成](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-monitor)モニターの作成」の説明に従って、モニターの名前の設定やアクセス許可の確認など、モニター作成エクスペリエンスの残りの手順に進みます。

### スナップショット ベースラインからデプロイを作成する (プレビュー)

キャプチャされた構成をターゲット テナントに適用するには、次の手順に従います。

1. 完成したスナップショットを開き、そのベースライン JSON を確認またはダウンロードします。
2. 構成の [デプロイ](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-configuration-deployment)を開始します。
3. ガバナンス関係を介して接続されているホーム テナントまたは別のテナントを選択します。
4. スナップショットをインポートするか、レビューされた JSON をアップロードするか、そこから作成されたテンプレートを使用します。
5. デプロイを作成する前に、テナント固有のリソース参照、提案された設定、アクセス許可の準備状況を確認します。

スナップショットを作成しても、ターゲット テナントは変更されません。 デプロイではベースライン設定が適用され、対応する書き込みアクセス許可が必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-create-tenant"} -->
## ガバナンスが適用されたワークフォース テナントを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-create-tenant
- Summary: 管理されたMicrosoft Entraワークフォース テナントを安全に作成し、ホーム テナントからガバナンスを確立する方法について説明します。

この記事は、既存のMicrosoft Entra テナントから管理されるアドオン テナントを作成する必要がある IT 管理者向けです。 セキュリティで保護されたアドオン テナント作成フローを使用する前に、前提条件を確認してください。

Microsoft Entra 管理センターの **[Governed Workforce]** オプションを使用してテナントを作成すると、セキュリティで保護されたアドオン テナントの作成フローが自動的に行われます。

- 新しいワークフォース テナントを作成します
- ホーム テナントに既定のガバナンス [ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)がある場合は、ホーム テナントと新しいテナントの間にガバナンス[関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)を確立します
- 選択したAzure サブスクリプションとリソース グループにMicrosoft Entra ID[無料の課金資産](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/microsoft-entra-id-free)をプロビジョニングします

この記事では、コンシューマー向けアプリの外部テナント構成の作成については説明しません。 顧客 ID とアクセス管理のシナリオについては、[顧客のMicrosoft Entra 外部 IDを参照してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/overview-customers-ciam)。

### 前提条件

管理された従業員テナントを作成する前に、次の要件を確認します。

- ホーム テナントには、少なくとも 1 つの有料のライセンスベースのMicrosoft製品 (P1 または P2、Microsoft 365、Windows Enterprise E3 Microsoft Entra IDなど) があります。 無料ライセンスと試用版ライセンスは対象外です。
- 有料の [エンタープライズ契約 (EA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/understand-ea-roles) または [従量課金制](https://azure.microsoft.com/pricing/offers/ms-azr-0003p?cid=msft_learn) サブスクリプションがあります。 [マイクロソフト オンライン サブスクリプション契約 (MOSA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts#microsoft-online-services-program) と [Microsoft 顧客契約 (MCA)](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts#microsoft-customer-agreement) の両方の課金アカウントがサポートされています。 課金アカウントの種類を特定するには、[Azure ポータルで課金アカウントを表示するを](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/view-all-accounts)参照してください。
- アカウントに [テナント作成者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#tenant-creator) ロールがあります。 このロールは、[ [**管理者以外のユーザーによるテナントの作成を制限する**](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions#restrict-member-users-default-permissions) ] 設定に関係なく必要です。
- **テナント共同作成者**ロールまたはサブスクリプション**所有者/作成者**ロールを使用して、選択したサブスクリプションに必要なAzure Resource Manager (ARM) アクセス許可を持っている。
- (省略可能)ホーム テナントには、**既定**の[ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)が構成されています。 テナント作成サービスでは、既定のテンプレート (ID: `default`) のみが使用されます。 既定のテンプレートが定義されていない場合、セキュリティで保護されたアドオン テナント作成フローでは、他のテンプレートが存在する場合でも、ガバナンス関係は確立されません。

### テナントを作成する

管理されたワークフォース テナントを作成する手順については、「**クイック スタート: Microsoft Entra ID で新しいテナントを作成**する」の「[ガバナンスされた従業員](https://learn.microsoft.com/ja-jp/entra/fundamentals/create-new-tenant)」タブを参照してください。

### テナント作成後に何が起こるか

システムがテナントを作成した後:

1. ホーム テナントに [既定のガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)がある場合は、ホーム テナントと新しいテナントの間にガバナンス関係が形成されます。 このテンプレートでは、テナント間アクセス設定、詳細な委任された管理者特権 (GDAP) の割り当て、サービス プリンシパルなど、リソースがプロビジョニングされます。
2. [Microsoft Entra ID無料課金資産](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/manage/microsoft-entra-id-free)は、選択したリソース グループの下の Azure サブスクリプションに表示されます。
3. 新しいテナントが [関連するテナント インベントリに](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/related-tenants) 表示されます。

ガバナンス関係とポリシー テンプレートの詳細については、ガバナンス [関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships) と [ガバナンス ポリシー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-policy-templates)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-delegated-administration"} -->
## テナント間の委任された管理を使用する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-delegated-administration
- Summary: テナント間の委任管理機能を使用して、管理対象テナントの資格情報で管理テナントにサインインし、管理対象テナントを管理する方法について説明します

この記事では、管理下のテナントに委任された管理者としてサインインし、委任された管理ロールを管理する方法について説明します。

テナント間の委任された管理を使用すると、管理テナントの管理者は、自分の管理テナントの資格情報を使用して、管理対象テナントにサインインし、管理を行うことができます。 この機能では、管理される各テナントにローカル アカウントまたは B2B アカウントは必要ありません。 詳細な委任された管理者特権 (GDAP) テクノロジを使用して、一元化された最小特権のテナント間アクセスを提供します。

### 前提条件

- ガバナンス ポリシー テンプレートで委任された管理が設定された、統治を行うテナントと統治されるテナントとの間のアクティブなガバナンス関係。 詳細については、 [GDAP でサポートされるワークロードに関する説明を](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-supported-workloads)参照してください。
- 管理者は、ガバナンス関係が指定する管理テナント内のセキュリティ グループに属している必要があります。

### 管理されたテナントに委任された管理者としてサインインする

ガバナンス関係がアクティブになり、GDAP ロールの割り当てが行われた後、構成されたセキュリティ グループのメンバーは、管理されたテナントにサインインできます。 アカウントが、ガバナンス ポリシー テンプレートでロールが割り当てられているガバナンス テナントのセキュリティ グループのメンバーであることを確認します。

管理されるテナントには、次の方法でサインインできます。

- **Entra ID**&gt;**概要**&gt;**テナントの管理** (プレビュー) の **管理されたテナント** ビューから。 このビューでは、アクティブなリレーションシップとアクティブな委任されたロール グループメンバーシップに基づいてテナントが検出されます。 [「管理対象テナント間の切り替え」](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-switch-governed-tenants)を参照してください。
- Microsoft Entra 管理センターの **[管理されたテナント**] ページから。
- サポートされている管理ポータルの URL を直接開きます。

#### Microsoft Entra 管理センターからサインインする

**[管理されたテナント**] ページを使用して、管理されたテナントにサインインし、開く管理ポータルを選択します。

1. 管理テナントで、**Microsoft Entra 管理センター**の [\[管理されたテナント](https://entra.microsoft.com)] ページに移動します。
2. サインインする管理対象のテナントを選択してください。
3. コマンド バーで、[ **テナントにサインイン**] を選択します。 次を示すサイド ウィンドウが開きます。

    - 管理されるテナントにサインインできるかどうか。
    - 管理対象テナントで割り当てられるロール。
4. グループ メンバーシップが Privileged Identity Management (PIM) で構成されていて、メンバーシップが対象である場合、サイド ウィンドウに **[アクティブ化**] ボタンが表示されます。 サインインする前に、有効なグループ メンバーシップをアクティブ化するには、[ **アクティブ化] を** 選択します。
5. サイド ウィンドウで、開く管理ポータルを選択します。 新しいタブが開き、認証を求められます。
6. 管理テナントの資格情報を使用してサインインし、管理されたテナントにアクセスします。

注

同じペアのテナント間に複数のアクティブなリレーションシップがある場合、サイド ウィンドウには、テナントにサインインするときに取得するすべてのロールが表示されない場合があります。 サイド ウィンドウには、選択したリレーションシップのスコープ内にあるロールのみが表示されます。

#### 管理ポータルの URL を使用してサインインする

1. サポートされている管理ポータルの URL を開き、管理されるテナントのドメインまたはテナント ID を追加します。 サポートされているポータルとワークロードの一覧については、 [GDAP でサポートされているワークロード](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-supported-workloads)に関する説明を参照してください。 例えば次が挙げられます。

    `https://entra.microsoft.com/{governed-tenant-domain-or-id}`
2. 管理テナントの資格情報を使用してサインインします。
3. サインインが成功したら、セキュリティ グループに割り当てられたロールに基づいて、管理テナントで管理タスクを実行します。

    Important

    通常のユーザーとは異なるユーザー情報が表示されます。

    - 表示名が `user_{your user object ID in the governing tenant without dashes}`として表示されます。
    - 管理対象テナントのサインイン記録と監査ログには、表示名が `{Governing tenant name} Technician` と表示されます。

### 委任された管理ロールを更新する

委任された管理者が使用できるロールを追加または変更するには、ガバナンス ポリシー テンプレートを更新し、新しいガバナンス要求を送信します。

1. ガバナンス テナントで、ガバナンス ポリシー テンプレートを更新して、Microsoft Entra 組み込みロールとセキュリティ グループの割り当てを追加または変更します。

    注

    テンプレートを更新すると、そのバージョン番号が 1 ずつインクリメントされます。
2. 更新されたポリシー テンプレートを使用して、管理されるテナントに新しいガバナンス要求を送信します。
3. 管理されるテナントの管理者は、更新されたロールを適用する要求を確認して受け入れます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/tenant-governance/how-to-enable-tenant-discovery"} -->
## テナントの検出を有効にする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/how-to-enable-tenant-discovery
- Summary: Microsoft Entra テナント ガバナンスでテナント検出を有効にして、組織全体の関連テナントを識別する方法について説明します

関連テナントは、管理者が自分のテナントと監視可能な関係を持つ他の Microsoft Entra テナントを検出するのに役立ちます。 Microsoft Entra は、B2B コラボレーション、マルチテナント アプリケーションの同意、共有課金アカウントなどのアクティビティ シグナルからこれらの関係を推測します。 関連するテナントは、所有権や管理制御を意味しません。 これは、Microsoft サービス間で観察された関連付けを示します。

関連するテナント検出を有効にした後、テナントがライセンス要件を満たしている場合は、テナントに対して有効なままになります。

### 前提条件

関連するテナントを有効にする前に、次の事項を確認してください。

- 関連するテナントを有効にするために必要なアクセス許可があります。 テナント ガバナンス管理者またはグローバル管理者の Microsoft Entra ロールを保持する必要があります。
- 適切なライセンスを持っている場合、あなたのテナントは関係のある他のテナントの対象となります。
- この設定はトグルではなく、有効にした後も有効なままであることを理解しています。

### Microsoft Entra 管理センターを使用して関連テナントを有効にする

API ではなく管理センターを使用して検出を有効にするには、このオプションを使用します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも**テナント ガバナンス管理者**としてサインインします。
2. **テナント ガバナンス**&gt;**関連するテナントを参照します**。
3. 関連するテナントを有効にする方法の説明を確認します。
4. **[関連するテナントの検出] を選択します**。

設定を有効にすると、Microsoft Entra は検出シグナルの集計を開始し、管理センターで関連するテナントを表示します。 発見データは既存のアクティビティから合成され、反映に時間がかかる場合があります。

### Microsoft Graph API を使用して関連テナントを有効にする

スクリプトまたは自動化による検出を有効にするには、このオプションを使用します。

**エンドポイント**

```http
POST /directory/tenantGovernance/settings/enableRelatedTenants
```

このアクションにより、呼び出し元のテナントの関連テナント検出が有効になります。

**重要な注意点**

- この設定は、既定で新しいテナントの `false` に設定されます。
- 設定を有効にした後、`isRelatedTenantsEnabled`は`true`に変わり、元に戻すことはできません。
<!-- /MSL-PAGE -->
