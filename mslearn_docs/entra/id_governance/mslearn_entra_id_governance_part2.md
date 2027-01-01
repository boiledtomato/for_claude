# Microsoft Learn — Microsoft Entra / ID ガバナンス (PIM・アクセスレビュー等) (part 2)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 61

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-incompatible"} -->
## エンタイトルメント管理でアクセス パッケージに対する職務の分離を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible
- Summary: エンタイトルメント管理で、アクセス パッケージの要求に対して職務の分離の適用を構成する方法を説明します。

エンタイトルメント管理では、アクセス パッケージを使用して、アクセスする必要があるユーザー コミュニティごとに異なる設定を指定して複数のポリシーを構成できます。 たとえば、従業員は特定のアプリへのアクセスを取得するためにマネージャーの承認のみを必要とすると考えられますが、他の組織のクラウドから来るゲストには、スポンサーと、リソース チームの部門マネージャーの両方による承認が必要な場合があります。 ディレクトリに既に存在するユーザーのポリシーでは、アクセスを要求できる特定のユーザー グループを指定できます。 また、ユーザーが過剰なアクセスを取得しないようにするという要件もあり得ます。 この要件を満たすには、要求者が既に持っているアクセスに基づいて、アクセスを要求できるユーザーをさらに制限する必要があります。

アクセス パッケージの職務設定を分離することで、セキュリティ グループのメンバーであるユーザーまたは既に 1 つのアクセス パッケージへの割り当てを持っているユーザーが別のアクセス パッケージを要求できないことを構成できます。

[Image: 互換性のないアクセス要求を試みた際のmyaccess体験]

### 職務の分離を確認する場合のシナリオ

たとえば、マーケティング キャンペーンの実施中は、組織全体のユーザーと他の組織のユーザーが組織のマーケティング部門へのアクセスを要求して共同作業することができる、*Marketing Campaign* というアクセス パッケージがあるとします。 マーケティング部門の従業員は既にそのマーケティング キャンペーン資料へのアクセスを持っているはずなので、マーケティング部門の従業員が、そのアクセス パッケージへのアクセスを要求する必要はありません。 または、マーケティング部門の従業員全員が属する動的なグループ *Marketing department employees* が、既に存在しているかもしれません。 アクセス パッケージが、その動的メンバーシップ グループと互換性がないことを示せます。 その後は、マーケティング部門の従業員は要求するアクセス パッケージを探していても、*Marketing campaign* アクセス パッケージへのアクセスを要求できません。

同様に、**Western Sales** と **Eastern Sales** という販売区域を示す 2 つのアプリ ロールを持つアプリケーションがあるとして、ユーザーが一度に 1 つの販売区域しか担当できないようにしたいということもあります。 2 つのアクセス パッケージを用意し、1 つのアクセス パッケージ **Western Territory** では **Western Sales** ロールを付与し、別のアクセス パッケージ **Eastern Territory** では **Eastern Sales** ロールを付与すると、以下の構成が可能です。

- **Western Territory** アクセス パッケージは **Eastern Territory** パッケージと互換性がありませんが、
- **Eastern Territory** アクセス パッケージには **Western Territory** パッケージとは互換性がないと指定します。

オンプレミス アプリへのアクセスを自動化するために、Microsoft Identity Manager や、その他のオンプレミス ID 管理システムを使用してきた場合は、それらのシステムをエンタイトルメント管理に統合することもできます。 エンタイトルメント管理を通じて Microsoft Entra 統合アプリへのアクセスを制御していて、ユーザーが互換性のないアクセス権を持つことを防ぐ場合は、アクセス パッケージがセキュリティ グループと互換性を持たないように構成できます。 これは、オンプレミスの ID 管理システムが Microsoft Entra Connect を介して Microsoft Entra ID に送信する AD セキュリティ グループである可能性があります。 このチェックにより、ユーザーがオンプレミス アプリで持っているものとの互換性がないアクセスを付与するアクセス パッケージについて、そのアクセス パッケージをユーザーが要求することを無効にできます。

### 前提条件

エンタイトルメント管理を使用し、ユーザーをアクセス パッケージに割り当てるには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

### アクセス パッケージへのアクセスを要求する別のアクセス パッケージまたはグループ メンバーシップには互換性がないと構成する

以下の手順に従って、既存のアクセス パッケージとは互換性のないグループまたはその他のアクセス パッケージの一覧を変更します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、ユーザーが要求するアクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. **[互換性のないアクセス パッケージ]** タブの一覧は、他のアクセス パッケージのものです。 ユーザーがその一覧にあるアクセス パッケージに既に割り当てられている場合、このアクセス パッケージの要求は許可されません。
6. 既に別のアクセス パッケージの割り当てを持っているユーザーが、このアクセス パッケージを要求しないようにする場合は、**[アクセス パッケージの追加]** を選択し、そのユーザーに既に割り当てられているアクセス パッケージを選択します。 その後、そのアクセス パッケージは **[互換性のないアクセス パッケージ]** タブのアクセス パッケージの一覧に追加されます。

    [Image: 互換性のないアクセス パッケージの構成]
7. 既存のグループ メンバーシップを持つユーザーがこのアクセス パッケージを要求できないようにするには、[グループの追加]選択し、ユーザーが既に存在するセキュリティが有効なグループを選択します。 その後、そのグループは **[互換性のないグループ]** のタブのグループの一覧に追加されます。
8. それぞれの互換性のないアクセス パッケージの関係性は一方向です。そのため、このアクセス パッケージに割り当てられたユーザーがそのアクセス パッケージを要求できないようにするには、そのアクセス パッケージに変更して、このアクセス パッケージを互換性のないものとして追加します。 たとえば、**Western Territory** のアクセス パッケージを持つユーザーが、**Eastern Territory** のアクセス パッケージを要求できないようにして、**Eastern Territory** のアクセス パッケージを持つユーザーが、**Western Territory** のアクセス パッケージを要求できないようにするとします。 最初に **Western Territory** のアクセス パッケージで **Eastern Territory**のアクセス パッケージを互換性のないものとして追加した場合は、次に **Eastern Territory** のアクセス パッケージに変更して、**Western Territory** のアクセス パッケージを互換性のないものとして追加します。

#### Graph を使用して互換性のないアクセス パッケージをプログラムで構成する

Microsoft Graph を使用して、アクセス パッケージと互換性のないグループおよびその他のアクセス パッケージを構成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、 `EntitlementManagement.ReadWrite.All` アプリケーションアクセス許可を持つアプリケーション、またはカタログ ロールを持つアプリケーションを持つ適切なロールのユーザーは、API を呼び出して、アクセス パッケージの互換性のないグループとアクセス [パッケージを](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackage)追加、削除、および一覧表示できます。

#### Microsoft PowerShell を使用して互換性のないアクセス パッケージを構成する

また、[Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュール バージョン 1.16.0 以降からのコマンドレットを使用して、PowerShell のアクセス パッケージと互換性のないグループやその他のアクセス パッケージを構成することもできます。

次のスクリプトは、Graph の `v1.0` プロファイルを使用して、別のアクセス パッケージを互換性のないものとして示すリレーションシップを作成する方法を示しています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"
$otherapid = "11112222-bbbb-3333-cccc-4444dddd5555"

$params = @{
   "@odata.id" = "https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/accessPackages/" + $otherapid
}
New-MgEntitlementManagementAccessPackageIncompatibleAccessPackageByRef -AccessPackageId $apid -BodyParameter $params
```

### このアクセス パッケージとは互換性がないと構成されている他のアクセス パッケージを表示する

既存のアクセス パッケージとは互換性がないことが示されたその他のアクセス パッケージの一覧を表示するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. **[互換性なし]** を選択します。

### 別のアクセス パッケージへの互換性のないアクセス権を既に持っているユーザーの識別

ユーザーが既に割り当てられているアクセス パッケージで互換性のないアクセス設定を構成している場合は、その追加アクセス権を持つユーザーの一覧をダウンロードできます。 互換性のないアクセス パッケージにも割り当てられているユーザーは、アクセスを再要求できません。

以下の手順に従って、2 つのアクセス パッケージへの割り当てがあるユーザーの一覧を表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、別のアクセス パッケージを互換性なしとして構成したアクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. テーブルで、2 つ目のアクセス パッケージの [追加アクセス] 列に 0 以外の値がある場合は、割り当てのあるユーザーが 1 人以上存在することを意味します。

    [Image: 既存のアクセス割り当てとの互換性なしとしてマークされたアクセス パッケージのスクリーンショット。]
6. その数を選択して、互換性のない割り当ての一覧を表示します。
7. 必要に応じて、**[ダウンロード]** ボタンを選択して、割り当ての一覧を CSV ファイルとして保存できます。

### 別のアクセス パッケージに対して互換性のないアクセスを持つユーザーを特定する

既にユーザーが割り当てられているアクセス パッケージに対して、互換性のないアクセス設定を構成しようとしている場合、互換性のないアクセス パッケージやグループへの割り当ても持っているユーザーはすべて、アクセスを再要求できなくなります。

以下の手順に従って、2 つのアクセス パッケージへの割り当てがあるユーザーの一覧を表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. 互換性のない割り当てを構成しているアクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. **[状態]** フィールドで、**[Delivered]** 状態が選択されていることを確認します。
6. **[ダウンロード]** ボタンを選択し、結果の CSV ファイルを、割り当ての一覧が含まれる最初のファイルとして保存します。
7. ナビゲーション バーで、[ **ID ガバナンス**] を選択します。
8. 左側のメニューで **[アクセス パッケージ]** を選択してから、互換性がないと指定しようとしているアクセス パッケージを開きます。
9. 左側のメニューで、**[割り当て]** を選びます。
10. **[状態]** フィールドで、**[Delivered]** 状態が選択されていることを確認します。
11. **[ダウンロード]** ボタンを選択し、結果の CSV ファイルを、割り当ての一覧が含まれる 2 番目のファイルとして保存します。
12. Excel などのスプレッドシート プログラムを使用して、2 つのファイルを開きます。
13. 両方のファイルの一覧に記載されているユーザーは、既にある互換性がない割り当てを持つことになります。

#### 互換性のないアクセスを既に持っているユーザーをプログラムで識別する

Microsoft Graph を使用してアクセス パッケージへの割り当てを取得できます。割り当てのスコープは、別のアクセス パッケージにも割り当てられているユーザーのみに設定されています。 委任された `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを有する管理ロールのユーザーは、API を呼び出して[追加アクセスを一覧表示する](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignment-additionalaccess?view=graph-rest-1.0&preserve-view=true)ことができます。

#### 互換性のないアクセスを既に持っているユーザーを PowerShell を使用して識別する

`Get-MgEntitlementManagementAssignment` モジュール バージョン 2.1.0 以降の [Microsoft Graph PowerShell cmdlets for Identity Governance](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) コマンドレットを使用して、アクセス パッケージに対する割り当てを持っているユーザーについてのクエリを行うこともできます。

たとえば、ID が `00aa00aa-bb11-cc22-dd33-44ee44ee44ee` のアクセス パッケージと、ID が `11bb11bb-cc22-dd33-ee44-55ff55ff55ff` のアクセス パッケージの 2 つがある場合は、最初のアクセス パッケージへの割り当てがあるユーザーを取得してから、それらのユーザーを、2 つ目のアクセス パッケージへの割り当てがあるユーザーと比較することができます。 次のような PowerShell スクリプトを使用して、両方に出力された割り当てを持っているユーザーを報告することもできます。

```powershell
$c = Connect-MgGraph -Scopes "EntitlementManagement.Read.All"

$ap_w_id = "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
$ap_e_id = "11bb11bb-cc22-dd33-ee44-55ff55ff55ff"
$apa_w_filter = "accessPackage/id eq '" + $ap_w_id + "' and state eq 'Delivered'"
$apa_e_filter = "accessPackage/id eq '" + $ap_e_id + "' and state eq 'Delivered'"
$apa_w = @(Get-MgEntitlementManagementAssignment -Filter $apa_w_filter -ExpandProperty target -All)
$apa_e = @(Get-MgEntitlementManagementAssignment -Filter $apa_e_filter -ExpandProperty target -All)
$htt = @{}; foreach ($e in $apa_e) { if ($null -ne $e.Target -and $null -ne $e.Target.Id) {$htt[$e.Target.Id] = $e} }
foreach ($w in $apa_w) { if ($null -ne $w.Target -and $null -ne $w.Target.Id -and $htt.ContainsKey($w.Target.Id)) { write-output $w.Target.Email } }
```

### オーバーライド シナリオのために複数のアクセス パッケージを構成する

あるアクセス パッケージが、互換性がないものとして構成されている場合、その互換性のないアクセス パッケージへの割り当てを持っているユーザーは、そのアクセス パッケージを要求することができず、管理者は、互換性がなくなる新しい割り当てを行うことができません。

たとえば、**運用環境**アクセス パッケージで**開発環境**パッケージが "互換性がない" とマークされていて、あるユーザーが、その**開発環境**アクセス パッケージへの割り当てを持っている場合、**運用環境**アクセス パッケージのマネージャーは、そのユーザーのために**運用環境**への割り当てを作成することができません。 その割り当てを続行するには、まず、そのユーザーの**開発環境**アクセス パッケージへの既存の割り当てを削除する必要があります。

職務規則の分離をオーバーライドする必要がある例外的状況がある場合は、重複するアクセス権を持っているユーザーをキャプチャする追加のアクセス パッケージを構成すれば、承認者、レビュー担当者、監査者に対して、それらの割り当ての例外的な性質が明確に示されることになります。

たとえば、一部のユーザーが運用環境とデプロイ環境の両方に同時にアクセスする必要があるシナリオがあるとすれば、新しいアクセス パッケージとして**運用と開発の環境**を作成できます。 そのアクセス パッケージは、そのリソース ロールとして、**運用環境**アクセス パッケージのリソース ロールの一部と、**開発環境**アクセス パッケージのリソース ロールの一部を持つようにできます。

1 つのリソースのロールに問題があることが互換性のないアクセスの誘因となっている場合は、そのリソースを、他のものと一緒になっているアクセス パッケージから取り除き、そのリソースのロールへのユーザーの割り当てについては、管理者が明示的に行うよう求めることもできます。 それがサード パーティのアプリケーションや独自のアプリケーションである場合は、次のセクションで説明する*アプリケーション ロールの割り当てアクティビティ* ブックを使用してそれらのロールの割り当てを監視すれば、確実に監視を行えます。

ガバナンス プロセスによっては、そうした組み合わせアクセス パッケージのポリシーとして、次のいずれかが適用される場合があります。

- アクセス パッケージ マネージャーだけがアクセス パッケージを操作することになるようにする**直接割り当てポリシー**。
- **ユーザーがアクセスを要求できるポリシー**は、ユーザーが要求できるように設定されており、場合によっては追加の承認ステージが必要です。

このようなポリシーについては、ライフサイクル設定として、他のアクセス パッケージのポリシーよりも有効期限の日数を短くしたり、ユーザーが必要以上に長くアクセスを保持しないように、定期的な監視によってより頻繁なアクセス レビューを求めたりする場合があります。

### アクセスの割り当てを監視してレポートを表示する

Azure Monitor ブックを使用して、ユーザーがどのようにアクセスを取得してきたかに関する分析情報を得ることができます。

1. [Azure Monitor に監査イベントを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)ように Microsoft Entra ID を構成します。
2. *Access Package Activity* という名前のブックには、特定のアクセス パッケージに関連する各イベントが表示されます。

    [Image: アクセス パッケージ イベントを表示する]
3. あるアプリケーションについて、アクセス パッケージの割り当てが理由で作成されたのではないアプリケーション ロールの割り当に対して変更があったかどうかを確認するには、*Application role assignment activity* という名前のブックを選択します。 エンタイトルメント アクティビティを省略することを選択した場合は、エンタイトルメント管理によって作成されたのではないアプリケーション ロールに対する変更のみが表示されます。 たとえば、全体管理者がユーザーを特定のアプリケーション ロールに直接割り当てた場合は、行が表示されます。

    [Image: アプリ ロールの割り当てを表示する]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-lifecycle-policy"} -->
## エンタイトルメント管理でアクセス パッケージのライフサイクル設定を変更する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy
- Summary: エンタイトルメント管理でアクセス パッケージの要求元情報とライフサイクル設定を変更する方法について説明します。

アクセス パッケージ管理者は、既存のポリシーを編集することで、アクセス パッケージでの割り当てのライフサイクル設定をいつでも変更できます。 ポリシーの割り当ての有効期限を変更する場合、既に承認待ちまたは承認済みの状態になっている要求の有効期限は変更されません。

この記事では、既存のアクセス パッケージ割り当てポリシーのライフサイクル設定を変更する方法について説明します。

### 要求元情報を開く

ID がアクセス パッケージへの適切なアクセス権を持っていることを確認するために、特定のアクセス パッケージへのアクセスを要求する ID を要求するようにカスタムの質問を構成できます。 構成オプションには、ローカライズ、必須または任意、テキストまたは複数選択式の回答形式などがあります。 要求元には、パッケージを要求したときにこの質問が表示されます。承認者には質問に対する回答が表示されるため、それを意志決定に役立てます。 アクセス パッケージの質問は次の手順で構成します。

### ライフサイクル設定を開く

アクセス パッケージのライフサイクル設定を変更するには、対応するポリシーを開く必要があります。 次の手順を実行して、アクセス パッケージのライフサイクル設定を開きます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    Tip

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、編集するアクセス パッケージを開きます。
4. **[ポリシー]** を選択して、編集するライフサイクル設定があるポリシーを選びます。

    ページの下部で [ポリシーの詳細] ウィンドウが開きます。

    [Image: アクセス パッケージ - [ポリシーの詳細] ウィンドウ]
5. **[編集]** を選択してポリシーを編集します。

    [Image: アクセス パッケージ - ポリシーの編集]
6. **[ライフサイクル]** タブを選択して、ライフサイクル設定を開きます。

### ライフサイクルを指定する

[ **ライフサイクル** ] タブでは、アクセス パッケージへの ID の割り当ての有効期限を指定します。 ID が割り当てを拡張できるかどうかを指定することもできます。

1. **[有効期限]** セクションで、**[Access package assignments expires](アクセス パッケージ割り当ての有効期限)** を **[日付]**、**[日数]**、**[時間数]** または **[なし]** に設定します。

    - **[日付]** の場合、将来の有効期限の日付を選択します。
    - **[日数]** の場合、0 日から 3660 日までの数値を指定します。
    - **[時間数]** には、時間数を指定します。

    選択内容に基づき、ユーザーがアクセス パッケージに割り当てられる期限は、ある特定の日付か、承認後数日後に切れるか、または期限がない場合があります。
2. アクセス権について特定の開始日と終了日をユーザーに要求するようにする場合は、**[ユーザーは特定のタイムラインを要求できる]** トグルで **[はい]** を選択します。
3. **[詳細な有効期限の設定を表示する]** を選択して、他の設定を表示します。

    [Image: アクセス パッケージのライフサイクル有効期限設定を示すスクリーンショット。]
4. ユーザーが割り当てを延長できるようにするには、**[ユーザーがアクセス権を延長することを許可する]** を **[はい]** に設定します。

    ポリシーで延長が許可されている場合、アクセス パッケージの割り当ての有効期限が切れる 14 日前と 1 日前にユーザーにメールが送信されます。 この電子メールで、ユーザーに割り当ての延長を求めるメッセージが表示されます。 ユーザーは、延長を要求する時点で、引き続きポリシーのスコープ内にいる必要があります。

    また、ポリシーで割り当ての明示的な終了日が設定されていて、ユーザーがアクセス権の延長を求める要求を送信する場合、要求内の延長の日付は割り当ての有効期限が切れる日か、それより前とする必要があります。 アクセス パッケージへのアクセス権をユーザーに付与するために使用したポリシーは、延長の日付が割り当ての有効期限またはそれより前の日付であるかを定義します。 たとえば、割り当ての有効期限が 6 月 30 日に切れることがポリシーで示されている場合、ユーザーが要求できる最大の延長は 6 月 30 日です。

    ユーザーのアクセス権が延長された場合、そのユーザーは、指定された延長の日付 (ポリシーを作成したユーザーのタイムゾーンで設定された日付) より後にアクセス パッケージを要求することはできません。
5. 延長を許可するための承認を要求するには、**[Require approval to grant extension](https://learn.microsoft.com/ja-jp/entra/id-governance/延長許可の承認を要求する)** を **[はい]** に設定します。

    この承認では、**[Requests](https://learn.microsoft.com/ja-jp/entra/id-governance/要求)** タブで指定したのと同じ承認設定が使用されます。
6. この **アクセス パッケージのアクセス レビューを要求** する場合は、トグルを **[はい**] に移動します。 [アクセス レビューの構成に関する詳細な記事を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)参照し、ここに戻ってアクセス パッケージの設定を完了してください。
7. アクセス レビューが不要な場合、または構成したら、[ **次へ** ] または [ **更新**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-manage-lifecycle"} -->
## エンタイトルメント管理でゲスト ユーザー ライフサイクルを変換する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle
- Summary: エンタイトルメント管理において、アクセス パッケージのゲスト ユーザーへの割り当てを変更する方法について説明します。

エンタイトルメント管理では、次の観点からゲスト ユーザーのライフサイクルの状態を可視化できます。

- **[Governed] (管理対象)** - ゲスト ユーザーは管理対象に設定されています。
- **[Ungoverned] (非管理対象)** - ゲスト ユーザーは非管理対象に設定されています。
- **空白** - ゲスト ユーザーのライフサイクルは決定されていません。 これは、ユーザー ライフサイクルの管理が可能となる前にゲスト ユーザーにアクセス パッケージが割り当てられたときに発生します。

注

ゲスト ユーザーが **[Governed] (管理対象)** に設定されている場合、エンタイトルメント管理テナント全体の設定に基づいて、そのアカウントは、最後のアクセス パッケージの割り当ての有効期限が切れた後、指定日数が経過すると削除または無効になります。 エンタイトルメント管理の設定について詳しくは、「[Microsoft Entra のエンタイトルメント管理を使用して外部アクセスを管理する](https://learn.microsoft.com/ja-jp/entra/architecture/6-secure-access-entitlement-managment)」をご覧ください。

招待されてテナントに既に存在しているゲスト ユーザーは、管理されません。 アクセス パッケージを要求する管理されていないゲストは、最後のアクセス パッケージの割り当てを失った後も、無期限にテナントに残ります。 アクセス パッケージが割り当てられており、そのアクセス パッケージからのアクセスのみを必要とするゲストが存在し、そのゲストがテナントに留まる必要がない場合には、そのアクセス パッケージの割り当てがある期間中にそのゲストを管理対象に変換できます。 上部のメニュー バーの **[Mark Guests as Governed] (管理対象としてゲストをマークする)** 機能を使用して、非管理対象のユーザーを管理対象に直接変換できます。

注

Microsoft Entra 管理センターでアクセス パッケージの割り当てからゲスト ユーザーのライフサイクルを管理するには、サインインしているユーザーが管理センターにアクセスできる必要があります。 Access パッケージの割り当てマネージャーなどのエンタイトルメント管理ロールは、エンタイトルメント管理内で割り当て管理アクションを承認しますが、それ自体では管理センターのテナント全体のアクセス設定を変更しません。 [**Microsoft Entra管理ポータルへのアクセスを制限する**] ユーザー設定が有効になっている場合は、委任されたユーザーが管理センターにアクセスできることを確認するか、承認されたプログラムによる方法を使用します。 この設定の詳細については、「 [既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」を参照してください。

### Microsoft Entra管理センターでゲスト ユーザーのライフサイクルを管理する

ユーザーのライフサイクルを管理するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページ上で、ゲスト ユーザーのライフサイクルを管理するアクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. [割り当て] 画面で、ライフサイクルを管理するユーザーを選択し、**[管理対象としてゲストをマークする]** を選択します。 アクセス パッケージに割り当てられたユーザーではなく、自分自身でアクセスを要求したユーザーのみ変更できます。 [Image: 管理対象のユーザー ライフサイクルの選択のスクリーンショット。]
6. [保存] を選択します。

### ゲスト ユーザー ライフサイクルをプログラムで管理する

Microsoft Graph を使用してプログラムでユーザー ライフサイクルを管理するには、「[`accessPackageSubject` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackagesubject)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-pim-reference"} -->
## アクセス パッケージでPrivileged Identity Managementで有効になっているグループの使用 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-pim-reference
- Summary: この記事は、アクセス パッケージと PIM ポリシーの割り当て期間が一致しない場合の Microsoft Entra ID 動作のリファレンスとして機能します。

この記事では、Privileged Identity Management (PIM) で有効になっているグループとアクセス パッケージの有効期限が異なるシナリオでのMicrosoft Entra ID動作について説明します。 PIM で有効になっているグループをアクセス パッケージに割り当てることで、アクセス パッケージが要求されたときに、適格なロールを割り当てることができます。 アクセス パッケージを使用して対象のロールを割り当てるグループの設定に関するガイドをお探しの場合は、「 [Privileged Identity Management for Groups (プレビュー)」を使用して、アクセス パッケージの対象となるグループ メンバーシップと所有権を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-eligible)方法に関するページを参照してください。

### アクセス パッケージの有効期限の短縮

アクセスパッケージの有効期限がPIMの「*期限切れの対象割り当て後に期限切れ*」の期間より短い場合、アクセスパッケージの期限が切れると同時にPIMの割り当ても失効します。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 30 日間 | 365 日 | エンタイトルメント管理では、アクセス ポリシーの割り当てが作成されるときに PIM 割り当ての有効期限が 365 日に設定されますが、アクセス ポリシーの割り当てが 30 日後に期限切れになると PIM 割り当てが削除されます。 |

### PIM 期間の短縮

アクセス パッケージ*の割り当て前に PIM の "対象の割り当ての*有効期限が切れる" 期間が経過すると、アクセス パッケージの有効期限に関係なく PIM の割り当ての有効期限が切れると、アクセスは取り消されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 180 日 | 40 日 | エンタイトルメント管理では、アクセス ポリシーの割り当ての作成時に PIM 割り当てに 40 日間の有効期限が設定されます。 41 日目に、アクセス パッケージは引き続き割り当てられますが、アクセスは取り消されます。 |

### 永続的なアクセス パッケージの割り当て

アクセス パッケージの割り当てが永続的な場合、PIM の "*対象となる割り当ての有効期限が切れる" 割り当ての*有効期限に基づいてアクセスが取り消されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| なし (永続的に許可) | 40 日 | エンタイトルメント管理では、アクセス ポリシーの割り当ての作成時に PIM 割り当てに 40 日間の有効期限が設定されます。 41 日目に、アクセス パッケージは引き続き割り当てられますが、アクセスは取り消されます。 |

### 永続的な PIM 割り当て

PIM の "*有資格割り当ての有効期限*が切れた後に" 割り当てが永続的である場合、アクセス パッケージの割り当ての有効期限が切れた場合にのみ削除されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 60 日 | なし (永続的に許可) | エンタイトルメント管理では、PIM 割り当てが作成され、アクセス パッケージ ポリシーの割り当て時に永続的に設定されます。 アクセス パッケージ ポリシーの割り当てが期限切れになった後、61 日目にアクセスが取り消されます。 |

### 永続的なアクセス パッケージと PIM の割り当て

アクセス パッケージと PIM "*対象の割り当てを期限切れにする条件*" の両方の割り当てが永続的な場合、PIM の割り当てもアクセス パッケージの割り当てと同じ期間、維持されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| なし (永続的に許可) | なし (永続的に許可) | エンタイトルメント管理により、PIM の割り当てが作成され、永続的に設定されます。 PIM の割り当ては、アクセス パッケージの割り当てが削除要求などの他の方法で削除された場合にのみ削除されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-request-policy"} -->
## エンタイトルメント管理でアクセス パッケージの要求設定を変更する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy
- Summary: エンタイトルメント管理でアクセス パッケージの要求設定を変更する方法について説明します。

アクセス パッケージ マネージャーは、アクセス パッケージの割り当て要求のポリシーを編集するか、アクセス パッケージに新しいポリシーを追加することで、アクセス パッケージを要求できる ID をいつでも変更できます。 この記事では、既存のアクセス パッケージ割り当てポリシーの要求設定を変更する方法について説明します。

### 1 つまたは複数のポリシーを選択する

アクセス パッケージを要求できるユーザーを指定するには、ポリシーを使用します。 アクセス パッケージで新しいポリシーを作成したり、既存のポリシーを編集したりする前に、アクセス パッケージに必要なポリシーの数を決定する必要があります。

アクセス パッケージを作成するときは、アクセス パッケージの最初のポリシーに格納される要求、承認、ライフサイクルの設定を指定できます。 ほとんどのアクセス パッケージには、アクセスを要求する ID のポリシーが 1 つだけありますが、1 つのアクセス パッケージに複数のポリシーを設定できます。 要求と承認の設定が異なるさまざまな ID セットに割り当てを許可する場合は、アクセス パッケージに対して複数のポリシーを作成します。

たとえば、1 つのポリシーを使用して、内部 ID と外部 ID を同じアクセス パッケージに割り当てることはできません。 ただし、同じアクセス パッケージに 2 つのポリシーを作成できます。1 つは内部 ID 用、1 つは外部 ID 用です。 要求するユーザーに適用されるポリシーが複数ある場合は、要求時に、割り当てるポリシーを選択するように求められます。 次の図は、2 つのポリシーがあるアクセス パッケージを示しています。

[Image: アクセス パッケージ内に含めることができる複数のポリシーを複数のリソース ロールとともに示す図。]

アクセスを要求する ID のポリシーに加えて、 [自動割り当ての](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)ポリシーと、管理者またはカタログ所有者による直接割り当てのポリシーを設定することもできます。

#### 必要なポリシーの数

| シナリオ | ポリシーの数 |
| --- | --- |
| ディレクトリ内のすべてのアイデンティティに対し、アクセスパッケージの申請と承認の設定を同一にする | 1 つ |
| 特定の接続された組織のすべての ID がアクセス パッケージを要求できるようにする | 1 つ |
| ディレクトリ内の ID とディレクトリ外の ID がアクセス パッケージを要求できるようにする | 2つ |
| 一部の ID に対して異なる承認設定を指定する | ID のグループごとに 1 つ |
| 一部の ID アクセス パッケージの割り当てを期限切れにし、他の ID がアクセスを拡張できるようにする | ID のグループごとに 1 つ |
| 一部の ID にアクセス権を要求し、他の ID に管理者がアクセス権を割り当てる必要がある | 2つ |
| 組織内の一部の ID が自動的にアクセスを受け取り、組織内の他の ID が要求できるようにし、他の ID に管理者がアクセス権を割り当てる必要がある | 3 |

複数のポリシーが適用されるときに使用される優先度ロジックについては、[複数のポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#multiple-policies)を参照してください。

### 既存のアクセス パッケージを開き、異なる要求設定の新しいポリシーを追加します

要求と承認の設定が異なる必要がある ID のセットがある場合は、新しいポリシーを作成する必要があります。 既存のアクセス パッケージに新しいポリシーを追加するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、編集したいアクセス パッケージを開きます。
4. **[ポリシー]**、**[ポリシーの追加]** の順に選択します。
5. **[基本]** タブで、ポリシーの名前と説明を入力します。

    [Image: 名前と説明を含むポリシーを作成する]
6. **[次へ]** を選択して、**[要求]** タブを開きます。
7. **[アクセス権を要求できるユーザー]** 設定を変更します。 次のセクションの手順を使用して、設定を次のいずれかのオプションに変更します。

    - ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID の場合
    - 自分のディレクトリ内以外のユーザーの場合
    - なし (管理者直接割り当てのみ)

### ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID の場合

ディレクトリ内の ID がこのアクセス パッケージを要求できるようにする場合は、次の手順に従います。 要求ポリシーを定義する場合は、個々の ID、またはより一般的な ID のグループを指定できます。 たとえば、組織には、"**すべての従業員**" などのグループが既に存在する場合があります。 アクセスを要求できる ID のポリシーにそのグループが追加された場合、そのグループのメンバーはアクセスを要求できます。

1. [ **アクセスを要求できるユーザー** ] セクションで、 **ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID** を選択します。

    このオプションを選択すると、ディレクトリ内でこのアクセス パッケージを要求できるユーザーをさらに絞り込むための新しいオプションが表示されます。

    [Image: アクセス パッケージ - リクエスト - あなたのディレクトリのユーザー]
2. 以下のオプションの 1 つを選択します。

    | - | 説明 |
    | --- | --- |
    | **特定のユーザーとグループ** | 指定したディレクトリ内のユーザーとグループのみがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **All members (excluding guests) (すべてのメンバー (ゲストを除く))** | ディレクトリ内のすべてのメンバー ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 このオプションには、ディレクトリに招待したゲスト ユーザーは含まれません。 |
    | **All users (including guests) (すべてのユーザー (ゲストを含む))** | ディレクトリ内のすべてのメンバー ユーザーとゲスト ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのサービス プリンシパル** | ディレクトリ内のすべてのサービス プリンシパルがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのエージェント** | ディレクトリ内のすべてのエージェントにアクセス権を割り当てることができるようにする場合は、このオプションを選択します。 |

    ゲスト ユーザーとは、[Microsoft Entra B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) でディレクトリに招待された外部ユーザーのことです。 メンバー ユーザーとゲスト ユーザーの違いについて詳しくは、「[Microsoft Entra ID の既定のユーザー アクセス許可とは](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」をご覧ください。

    **すべてのサービス プリンシパル**および**すべてのエージェント**オプションには Microsoft Entra エージェント ID が必要です。 詳細については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。
3. **[特定のユーザーとグループ]** を選択した場合は、**[ユーザーとグループの追加]** を選択します。
4. [ユーザーとグループの選択] ウィンドウで、追加するユーザーとグループを選択します。

    [Image: アクセス パッケージ - 要求 - ユーザーとグループの選択]
5. **[選択]** を選択して、ユーザーとグループを追加します。
6. 承認を要求する場合は、「[エンタイトルメント管理でアクセス パッケージの承認設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy)」の手順を使用して、承認設定を構成します。
7. [アクセス権を 要求できるユーザー ] セクションに移動します。

### ディレクトリ内にいないユーザーの場合

**ディレクトリ内にいないユーザー**とは、別の Microsoft Entra ディレクトリまたはドメイン内のユーザーのことです。 これらのユーザーは、ディレクトリにまだ招待されていない可能性があります。 Microsoft Entra ディレクトリは、**[コラボレーションの制限]** で招待を許可するように構成されている必要があります。 詳細については、[外部コラボレーション設定の構成](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)を参照してください。

注意

要求が承認されるか自動承認される、ディレクトリ内にまだ存在しないユーザーについて、ゲスト ユーザー アカウントが作成されます。 ゲストは招待されますが、招待メールは届きません。 その代わりに、自分のアクセス パッケージの割り当てが配信されるときに電子メールを受け取ります。 既定では、後でそのゲスト ユーザーがアクセス パッケージの割り当てを持っていない場合、最後の割り当てが期限切れになったかキャンセルされたため、そのゲスト ユーザー アカウントはサインインをブロックされ、その後削除されます。 アクセス パッケージの割り当てがない場合でも、ゲスト ユーザーがディレクトリ内に無期限に残るようにしたい場合は、エンタイトルメント管理構成の設定を変更できます。 ゲスト ユーザー オブジェクトについて詳しくは、「[Microsoft Entra B2B コラボレーション ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)」をご覧ください。

ディレクトリ内にいないユーザーがこのアクセス パッケージを要求できるようにする場合は、次の手順に従います。

1. **[Users who can request access](https://learn.microsoft.com/ja-jp/entra/id-governance/アクセスを要求できるユーザー)** セクションで、**[For users not in your directory](https://learn.microsoft.com/ja-jp/entra/id-governance/ディレクトリ内にいないユーザー)** を選択します。

    このオプションを選択すると、新しいオプションが表示されます。

    [Image: ディレクトリに含まれていないユーザーのアクセス パッケージの選択のスクリーンショット。]
2. アクセスを要求できるユーザーが、既存の接続されている組織に所属している必要があるか、インターネット上の誰でも良いのかかを選択します。 接続されている組織とは、既存の関係を持つ組織であり、外部の Microsoft Entra ディレクトリまたは別の ID プロバイダーがある可能性があります。 以下のオプションの 1 つを選択します。

    | - | 説明 |
    | --- | --- |
    | **Specific connected organizations (特定の接続済み組織)** | 管理者が以前に追加した組織の一覧から選択する場合は、このオプションを選択します。 選択された組織のすべてのユーザーは、このアクセス パッケージを要求できます。 |
    | **構成済みの接続されたすべての組織** | 構成済みのすべての接続済み組織のすべてのユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 構成済みの接続された組織のユーザーのみがアクセス パッケージを要求できるため、既存の接続された組織に関連付けられている Microsoft Entra テナント、ドメイン、または ID プロバイダーからのユーザーではない場合、要求を行うことはできません。 |
    | **すべてのユーザー (すべての接続済み組織 + 新しい外部ユーザー)** | インターネット上のすべてのメンバー ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 ディレクトリ内の接続された組織に属していない場合は、パッケージを要求すると、接続された組織が自動的に作成されます。 自動的に作成された接続組織は、**提案済み**の状態になります。 提案された状態の詳細については、「[接続された組織の状態プロパティ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization#state-property-of-connected-organizations)」を参照してください。 |
3. **[Specific connected organizations](https://learn.microsoft.com/ja-jp/entra/id-governance/特定の接続済み組織)** を選択した場合は、**[Add directories](https://learn.microsoft.com/ja-jp/entra/id-governance/ディレクトリの追加)** を選択して、管理者が以前に追加した、接続済み組織の一覧から選択します。
4. 以前に接続されていた組織を検索するには、名前またはドメイン名を入力します。

    [Image: アクセス パッケージ - 要求 - ディレクトリの選択]

    共同作業したい組織が一覧にない場合、接続済み組織としてそれを追加することを管理者に依頼することができます。 詳細については、[接続されている組織の追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)に関する記事を参照してください。
5. すべての接続済み組織を選択したら、**[選択]** を選択します。

    注意

    選択した接続済み組織のすべてのユーザーは、このアクセス パッケージを要求できます。 Microsoft Entra ディレクトリを持つ接続された組織の場合、Microsoft Entra ディレクトリに関連付けられているすべての検証済みドメインのユーザーは、それらのドメインが Azure B2B 許可またはブロックリストによってブロックされない限り、要求できます。 詳細については、「[B2B ユーザーに対する特定組織からの招待を許可またはブロックする](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)」を参照してください。
6. 次に、「[エンタイトルメント管理のアクセス パッケージの承認設定の変更](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy)」の手順を使用して、承認設定を構成し、自分の組織に含まれていないユーザーからの要求を誰が承認するかを指定します。
7. [アクセス権を 要求できるユーザー ] セクションに移動します。

### なし (管理者直接割り当てのみ)

アクセス要求をバイパスし、管理者が特定のユーザーをこのアクセス パッケージに直接割り当てることを許可する場合は、次の手順に従います。 ユーザーは、アクセス パッケージを要求する必要はありません。 ライフサイクルの設定を行うこともできますが、要求の設定はありません。

1. **[Users who can request access](https://learn.microsoft.com/ja-jp/entra/id-governance/アクセスを要求できるユーザー)** セクションで、**[None (administrator direct assignments only)](なし (管理者直接割り当てのみ))** を選択します。

    [Image: [None administrator direct assignments only] (管理者の直接割り当てなしのみ) を選択したアクセス パッケージのスクリーンショット。]

    アクセス パッケージを作成したら、ディレクトリに既に存在するゲスト ユーザーを含む特定のユーザーを直接割り当てることができます。 ただし、 **アクセス権を取得できるユーザー** が **[なし] に設定されている場合 (管理者の直接割り当てのみ)**、ディレクトリにまだいない外部ユーザーは割り当てを通じて招待できません。 アクセス パッケージの割り当てを通じて外部ユーザーを招待するには、ディレクトリにないユーザーを許可するポリシーを使用します。 外部ユーザーは、スコープ内で構成された接続された組織の一部であるか、 **すべてのユーザー (すべての接続された組織 + 外部ユーザー)** によって許可されるなど、ポリシーのスコープ内にある必要があります。 外部ユーザーがアクセス パッケージを要求しないようにするには、[アクセスを **要求できるユーザー** ] のすべてのオプションをオフのままにします ( **管理者**を除く)。ユーザーを直接割り当てる方法については、「 [アクセス パッケージの割り当てを表示、追加、および削除する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)参照してください。
2. [アクセスを 要求できるユーザー ] セクションに進みます。

注意

ユーザーをアクセス パッケージに割り当てる際、管理者は、そのユーザーが既存のポリシー要件に基づいてそのアクセス パッケージの対象となっていることを確認する必要があります。 そうしない場合、ユーザーはアクセス パッケージに正常に割り当てられません。 ユーザー リクエストの承認を必要とするポリシーがアクセス パッケージに含まれている場合、指定された承認者による必要な承認を得ずに、ユーザーを直接アクセス パッケージに割り当てることはできません。

### 既存ポリシーの要求設定を開いて編集する

アクセス パッケージの要求と承認の設定を変更するには、それらの設定を含む対応するポリシーを開く必要があります。 次の手順を実行して、アクセス パッケージ割り当てポリシーの要求設定を開いて編集します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、ポリシー要求設定を編集したいアクセス パッケージを開きます。
4. **[ポリシー]** を選択してから、編集するポリシーを選択します。

    ページの下部で [ポリシーの詳細] ウィンドウが開きます。

    [Image: アクセス パッケージ - [ポリシーの詳細] ウィンドウ]
5. **[編集]** を選択してポリシーを編集します。

    [Image: アクセス パッケージ - ポリシーの編集]
6. **[要求]** タブを選択して、要求設定を開きます。
7. 前のセクションの手順を使用して、要求設定を必要に応じて変更します。
8. [アクセス権を 要求できるユーザー ] セクションに移動します。

### アクセスを要求できるユーザー

注意

以前は、"*新しい要求と割り当てを有効にする*" という設定によって、セルフサービス アクセス要求が制御されました。 この機能は、"*Self*" オプションによってより正確に反映されるようになりました。

1. アクセスできるユーザーとスコープを選択したら、アクセス パッケージへのアクセスを要求できるユーザーを指定できます。 ここでは、セルフ、管理者、またはマネージャーにアクセス パッケージへのアクセスを要求する権限を付与できます。

    アクセス パッケージの作成が完了した後は、これをいつでも有効にすることができます。

    **[なし] (管理者の直接割り当てのみ)** を選択した場合、アクセス セクション ボックスを要求できるユーザーは選択できません。

    [Image: アクセスを要求できるアクセス パッケージ ポリシーのスクリーンショット。]
2. [**次へ**] を選択します。
3. アクセス パッケージへのアクセスを要求するときに、追加情報を提供するように要求元に要求する場合、「[エンタイトルメント管理でアクセス パッケージの承認および要求元情報設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#collect-additional-requestor-information-for-approval)」の手順を使用して、要求元情報を構成します。
4. ライフサイクルの設定を構成します。
5. ポリシーを編集する場合は、**[更新]** を選択します。 新しいポリシーを追加する場合は、**[作成]** を選択します。

### プログラムでアクセス パッケージ割り当てポリシーを作成する

プログラムでアクセス パッケージ割り当てポリシーを作成するには、2 つの方法 (Microsoft Graph の使用と、Microsoft Graph 用の PowerShell コマンドレットの使用) があります。

#### Graph を使用してアクセス パッケージ割り当てポリシーを作成する

Microsoft Graph を使用して、ポリシーを作成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、カタログ ロール内のアプリケーション、または `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションを持つ適切なロールのユーザーは、 [create a assignmentPolicy](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true) API を呼び出すことができます。

#### PowerShell を使用してアクセス パッケージ割り当てポリシーを作成する

PowerShell で [Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/)モジュール バージョン 2.1.x 以降のコマンドレットを使って、アクセス パッケージを作成することもできます。

次のスクリプトは、アクセス パッケージに対する直接割り当てのポリシーを作成する方法を示しています。 このポリシーでは、管理者のみがアクセス権を割り当てることができ、承認やアクセス レビューはありません。 自動割り当てポリシーを作成する方法の例については、「[自動割り当てポリシーを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy#create-an-access-package-assignment-policy-through-powershell)」を参照し、その他の例については「[assignmentPolicy の作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true)」に関する記事を参照してください。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"

$params = @{
    displayName = "New Policy"
    description = "policy for assignment"
    allowedTargetScope = "notSpecified"
    specificAllowedTargets = @(
    )
    expiration = @{
        endDateTime = $null
        duration = $null
        type = "noExpiration"
    }
    requestorSettings = @{
        enableTargetsToSelfAddAccess = $false
        enableTargetsToSelfUpdateAccess = $false
        enableTargetsToSelfRemoveAccess = $false
        allowCustomAssignmentSchedule = $true
        enableOnBehalfRequestorsToAddAccess = $false
        enableOnBehalfRequestorsToUpdateAccess = $false
        enableOnBehalfRequestorsToRemoveAccess = $false
        onBehalfRequestors = @(
        )
    }
    requestApprovalSettings = @{
        isApprovalRequiredForAdd = $false
        isApprovalRequiredForUpdate = $false
        stages = @(
        )
    }
    accessPackage = @{
        id = $apid
    }
}

New-MgEntitlementManagementAssignmentPolicy -BodyParameter $params
```

### 互換性のないアクセス権を持つ ID からの要求を防止する

要求できるユーザーに関するポリシー チェックに加えて、グループまたは別のアクセス パッケージを介して既にアクセス権を持っている ID が過剰なアクセスを取得しないように、アクセスをさらに制限することが必要になる場合があります。

ID がアクセス パッケージを要求できないことを構成する場合、既に別のアクセス パッケージへの割り当てがある場合、またはグループのメンバーである場合は、「 [アクセス パッケージの職務の分離チェックを構成する」の手順を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-requests"} -->
## エンタイトルメント管理でアクセス パッケージの要求を確認および削除する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-requests
- Summary: エンタイトルメント管理で、アクセス パッケージの要求を確認および削除する方法について説明します。

エンタイトルメント管理では、アクセス パッケージを要求したユーザー、その要求のポリシー、およびその要求の状態を確認できます。 この記事では、アクセス パッケージの要求を表示し、不要になった要求を削除する方法について説明します。

### 要求を表示する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、要求を表示するアクセス パッケージを開きます。
4. **[要求]** を選択します。
5. 特定の要求を選択すると、その他の詳細が表示されます。

    [Image: アクセス パッケージの要求の一覧]
6. **[要求履歴の詳細]** を選択すると、要求を承認したユーザー、承認の妥当性、アクセスが配信された日時を確認できます。

要求が "部分的に配信済み" または "失敗" の状態にあるユーザーのセットがある場合は、[再処理機能](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reprocess-access-package-requests)を使用してこれらの要求を再試行できます。

#### Microsoft Graph を使用して要求を表示する

Microsoft Graph を使用して、アクセス パッケージの要求を取得することもできます。 適切なロールのユーザーは、委任された `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを使用して、API を呼び出し、[assignmentRequests をリストする](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-list-assignmentrequests?view=graph-rest-1.0&preserve-view=true)ことができます。 ID ガバナンス管理者は複数のカタログからアクセス パッケージ要求を取得できますが、ユーザーまたはアプリケーションのサービス プリンシパルがカタログ固有の委任された管理者ロールにのみ割り当てられている場合は、特定のアクセス パッケージを示すためのフィルターを要求で指定する必要があります (例: `$expand=accessPackage&$filter=accessPackage/id eq 'aaaabbbb-0000-cccc-1111-dddd2222eeee'`)。 また、アプリケーションのアクセス許可 `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` のアクセス許可があるアプリケーションもこの API を使用して、すべてのカタログにまたがる要求を取得できます。

Microsoft Graph では結果をページ単位で返し、結果のすべてのページが読み取られるまで、各応答で `@odata.nextLink` プロパティの結果の次のページへの参照を返し続けます。 すべての結果を読み取るには、`@odata.nextLink` プロパティが返されなくなるまで、各応答で返された `@odata.nextLink` プロパティを使用して Microsoft Graph を呼び出し続ける必要があります。これは、「[アプリで Microsoft Graph データをページングする](https://learn.microsoft.com/ja-jp/graph/paging)」で説明しています。

### 要求の削除

完了して不要になった要求を削除することもできます。 要求を削除するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、要求を削除するアクセス パッケージを開きます。
4. **[要求]** を選択します。
5. アクセスパッケージから削除する要求を見つけます。
6. [削除] ボタンを選択します。

注意

完了した要求をアクセス パッケージから削除しても、アクティブな割り当ては削除されず、要求のデータのみが削除されます。 そのため、要求元は引き続きアクセスできます。 また、割り当てとそのアクセス パッケージからのアクセス権を削除する必要がある場合は、左側のメニューで **[割り当て]** をクリックし、割り当てを見つけてから[割り当てを削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)します。

#### Microsoft Graph で要求を削除する

Microsoft Graph を使用して要求を削除することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、カタログ ロールを持つアプリケーション、または `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションを持つ適切なロールのユーザーは、API を呼び出して [accessPackageAssignmentRequest を削除](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignmentrequest-delete)できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-resources"} -->
## エンタイトルメント管理でaccess パッケージのリソース ロールを変更する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources
- Summary: エンタイトルメント管理で既存のaccess パッケージのリソース ロールを変更する方法について説明します。

アクセスパッケージマネージャーとして、ユーザーのアクセスを新しいリソースに割り当てたり、前のリソースからアクセスを削除したりすることを心配することなく、いつでもアクセスパッケージ内のリソースを変更できます。 この記事では、既存のaccess パッケージのリソース ロールを変更する方法について説明します。

このビデオでは、access パッケージを変更する方法の概要について説明します。

### リソースのカタログの確認

グループやアプリなどのリソースをaccess パッケージに追加する必要がある場合は、必要なリソースがaccess パッケージのカタログで使用できるかどうかを確認する必要があります。 access package managerの場合、リソースを所有している場合でも、カタログにリソースを追加することはできません。 カタログで利用可能なリソースの使用に制限されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者とAccess package managerが含まれます。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ**に移動します。
3. **Access パッケージ** ページで、チェックするaccess パッケージを開き、カタログに必要なリソースがあることを確認します。
4. 左側のメニューで、[ **カタログ** ] を選択し、カタログを開きます。
5. 左側のメニューで[ **リソース** ]を選択すると、このカタログ内のリソースの一覧が表示されます。

    [Image: カタログ内のリソースの一覧]
6. リソースがまだカタログに存在せず、管理者またはカタログ所有者である場合は、 [カタログにリソースを追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog)できます。 追加できるリソースの種類は、グループ、ディレクトリに統合されたアプリケーション、および SharePoint Online サイトです。 次に例を示します。

    - グループは、クラウドで作成されたMicrosoft 365 グループまたはクラウドで作成された Microsoft Entra セキュリティ グループにすることができます。 オンプレミスの Active Directoryで生成されたグループは、所有者またはメンバーの属性をMicrosoft Entra IDで変更できないため、リソースとして割り当てることはできません。 AD セキュリティ グループ メンバーシップを利用するアプリケーションに ID にアクセス権を付与するには、Microsoft Entra ID で新しいグループを作成し、[グループ ライトバックを AD に構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)し、[そのグループが AD に書き込まれるように設定します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback)。 Exchange Online で配布グループとして作成されたグループは、Microsoft Entra IDでも変更できません。
    - アプリケーションには、サービスとしてのソフトウェア (SaaS) アプリケーション、別のディレクトリまたはデータベースを使用するオンプレミス アプリケーション、Microsoft Entra IDと統合された独自のアプリケーションなど、Microsoft Entra エンタープライズ アプリケーションを使用できます。 アプリケーションが Microsoft Entra ディレクトリにまだ統合されていない場合は、環境内のアプリケーションの[govern access](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare) および [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate) を使用してアプリケーションを統合する方法に関する説明を参照してください。
    - サイトとしては、SharePoint Online サイトまたは SharePoint Online サイト コレクションを指定できます。
7. access package managerであり、カタログにリソースを追加する必要がある場合は、カタログ所有者に追加を依頼できます。

### access パッケージに含めるリソース ロールを決定する

リソース ロールは、リソースに関連付けられ、定義付けられたアクセス許可を集めたものです。 各カタログのリソースから「access パッケージ」にリソースロールを追加すると、IDを割り当てるためのリソースが利用可能になります。 グループ、チーム、アプリケーション、および SharePoint サイトによって提供されるリソース ロールを追加できます。 ユーザーは、access パッケージへの割り当てを受け取ると、access パッケージ内のすべてのリソース ロールに追加されます。

access パッケージの割り当てが失われると、access パッケージ内のすべてのリソース ロールから削除されます。

注

ID がエンタイトルメント管理の外部のリソースに追加され、後でaccessパッケージの割り当てを受け取り、そのaccessパッケージの割り当てが期限切れになった場合でも、accessを保持する必要がある場合は、リソース ロールをaccess パッケージに追加しないでください。

一部の ID が他の ID とは異なるリソース ロールを受け取る場合は、カタログに複数のaccess パッケージを作成し、リソース ロールごとに個別のaccess パッケージを作成する必要があります。 たとえば、エージェント ID に API アクセス許可を割り当てる場合、メンバーまたはゲスト ユーザーには API アクセス許可を割り当てることができないので、メンバーまたはゲスト ユーザーとは別のアクセス パッケージに含める必要があります。 また、アクセス パッケージを互いに[非互換性](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)としてマークすることで、過剰なアクセスを与えるパッケージへのアクセスを ID が要求できないようにすることもできます。

特に、アプリケーションは複数のアプリ ロールを持つことができます。 アプリケーションのアプリ ロールをリソース ロールとして access パッケージに追加する場合、そのアプリケーションに複数のアプリ ロールがある場合は、access パッケージ内のそれらの ID に適切なロールを指定する必要があります。

注

アプリケーションに複数のアプリ ロールがあり、そのアプリケーションの複数のロールが access パッケージ内にある場合、ユーザーはそれらのアプリケーションに含まれるすべてのロールを受け取ります。 代わりに、ID にアプリケーションのロールの一部のみを含める場合は、カタログに複数のaccess パッケージを作成し、アプリ ロールごとに個別のaccess パッケージを作成する必要があります。

さらに、アプリケーションは、アクセス許可を表すためにセキュリティ グループに依存することもできます。 たとえば、アプリケーションには 1 つのアプリ ロール `User` があり、2 つのグループ (`Ordinary Users` グループと `Administrative Access` グループ) のメンバーシップも確認できます。 アプリケーションのユーザーは、これら 2 つのグループのうちの 1 つだけのメンバーである必要があります。 ID がいずれかのアクセス許可を要求できるように構成する場合は、アプリケーション、グループ `Ordinary Users`、グループ `Administrative Access`の 3 つのリソースをカタログに配置します。 次に、そのカタログに 2 つの access パッケージを作成し、各 access パッケージが他のパッケージと[互換性がない](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#scenarios-for-separation-of-duties-checks)ことを示します。

- アプリケーションのアプリ ロール `User` とグループ `Ordinary Users` のメンバーシップの 2 つのリソース ロールを持つ最初のaccess パッケージ
- アプリケーションのアプリ ロール `User` とグループ `Administrative Access` のメンバーシップの 2 つのリソース ロールを持つ 2 つ目のaccess パッケージ

### リソース ロールに ID が既に割り当てられているかどうかを確認する

リソース ロールが管理者によってaccess パッケージに追加されると、そのリソース ロールに既に属しているが、access パッケージへの割り当てがない ID はリソース ロールに残りますが、access パッケージには割り当てられません。 たとえば、ID がグループのメンバーであり、access パッケージが作成され、そのグループのメンバー ロールがaccess パッケージに追加された場合、ID はaccess パッケージへの割り当てを自動的に受け取りません。

リソース ロール メンバーシップを持つ ID を access パッケージにも割り当てるには、Microsoft Entra 管理センターを使用してアクセス パッケージに ID を直接割り当てるか、Graph または PowerShell を使用して一括で割り当てることができます。 アクセス パッケージに割り当てた ID は、アクセス パッケージ内の他のリソース ロールへのアクセスも受け取ります。 ただし、リソース ロールに属していた ID は、access パッケージに追加される前に既にaccessしているため、access パッケージの割り当てが削除されると、そのリソース ロールから削除されます。

### リソースロールの追加

注

Microsoft Entra ロールをカタログに追加するには、Global Administratorまたはカタログ所有者アクセス許可を持つ特権ロール管理者である必要があります。 Microsoft Entra ロールがカタログに追加されると、ID ガバナンス管理者とAccess パッケージ マネージャーは、その Microsoft Entra ロールを含むaccess パッケージを作成できます。また、access パッケージを管理するアクセス許可を持つ他の ID は、その Microsoft Entra ロールに ID を割り当てることができます。 同様に、EntitlementManagement.RW.All アクセス許可を持つアプリケーションは、必要なエンタイトルメント管理アクセス許可に加えて、グローバル管理者または特権ロール管理者のロールも持っていない限り、Microsoft Entra ロールをカタログに追加できません。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。

    ヒント

    このタスクを完了できるその他の最小特権ロールには、カタログ所有者とAccess package managerが含まれます。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ**に移動します。
3. **Access パッケージ** ページで、リソース ロールを追加するaccess パッケージを開きます。
4. 左側のメニューで、[ **リソース ロール**] を選択します。
5. **[リソース ロールの追加** を選択して、access パッケージへのリソース ロールの追加] ページを開きます。

    [Image: アクセス パッケージ - リソース ロールの追加]
6. グループまたはチームのメンバーシップを追加するか、アプリケーションへのアクセス、SharePoint サイト、Microsoft Entra ロール (プレビュー)、API アクセス許可、または SAP IAG アクセス権を追加するかに応じて、次のいずれかのリソース ロール セクションの手順を実行します。

### グループまたはチームのリソース ロールを追加する

エンタイトルメント管理では、access パッケージが割り当てられているときに、Microsoft Teamsのグループまたはチームに ID を自動的に追加できます。

- グループまたはチームのメンバーシップがaccess パッケージの一部であるリソース ロールであり、そのaccess パッケージにユーザーが割り当てられている場合、ユーザーはメンバーとしてそのグループまたはチームに追加されます (まだ存在しない場合)。
- ユーザーのaccess パッケージの割り当てが期限切れになると、同じグループまたはチームを含む別のaccess パッケージに現在割り当てがない限り、ユーザーはグループまたはチームから削除されます。

任意の[Microsoft Entra セキュリティ グループまたは Microsoft 365 グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups)を選択できます。 グループを管理できる管理者ロールの ID は、任意のグループをカタログに追加できます。カタログ所有者は、グループの所有者である場合、カタログに任意のグループを追加できます。 グループを選択する際は、次の Microsoft Entra の制約に注意してください。

- メンバーとしてグループまたはチームに追加されたユーザー (ゲストを含む) は、そのグループまたはチームの他のすべてのメンバーを表示できます。
- Microsoft Entra ID、Microsoft Entra Connect を使用して Windows Server Active Directoryから同期されたグループ、または配布グループとして Exchange Online で作成されたグループのメンバーシップを変更することはできません。 AD セキュリティ グループを使用するアプリケーションへのaccessを管理する場合は、「[エンタイトルメント管理を使用してグループ の書き戻しを設定する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback)を参照してください。
- 動的メンバーシップ グループはメンバーの追加または削除によって更新することはできないため、エンタイトルメント管理での使用には適していません。
- Microsoft 365 groups、[管理者向けのMicrosoft 365 グループの概要](https://learn.microsoft.com/ja-jp/microsoft-365/admin/create-groups/office-365-groups)で説明されている追加の制約があります。これには、グループごとの所有者数の制限、グループの会話を同時にaccessできるメンバーの数の制限、メンバーあたり 7,000 グループが含まれます。

Important

グループMicrosoft 365非表示のメンバーシップ設定では、エンタイトルメント管理の関連するアクセス パッケージ レコードは非表示になりません。 管理者が同意した `EntitlementManagement.Read.All` アプリケーションのアクセス許可が付与されたアプリケーションは、アクセス パッケージのリソース ロールと割り当て (担当者の詳細を含む) を読み取ることができます。 これらのレコードを関連付けると、非表示のメンバーシップを直接読み取るアクセス許可なしに、アクセス パッケージを通じて配信されるアクセスの非表示のグループ メンバーシップが表示される場合があります。

アクセス パッケージの割り当ては、正式なグループ メンバーシップ リストまたは完全なグループ メンバーシップ リストではなく、必ずしもすべてのリソースへのアクセスを示すわけではありません。 エンタイトルメント管理に読み取りアクセス許可を付与するのは、この機密情報にアクセスする権限を持つ信頼されたアプリケーションに限られます。

詳細については、「[Compare groups](https://learn.microsoft.com/ja-jp/office365/admin/create-groups/compare-groups) および [Microsoft 365 グループ および Microsoft Teams](https://learn.microsoft.com/ja-jp/microsoftteams/office-365-groups) を参照してください。

1. **リソース ロールをアクセス パッケージに追加** ページで、**グループおよびチーム** を選択して、[グループの選択] ウィンドウを開きます。
2. access パッケージに含めるグループとチームを選択します。

    [Image: アクセス パッケージ - リソース ロールの追加 - グループの選択]
3. **選択**

    グループまたはチームを選択すると、[ **サブタイプ]** 列に次のいずれかのサブタイプが一覧表示されます。

    | サブタイプ | 説明 |
    | --- | --- |
    | セキュリティ | リソースにアクセスを付与するために使用されます。 |
    | 流通 | ユーザー グループに通知を送信するために使用されます。 |
    | Microsoft 365 | Microsoft 365 Teams 対応ではないグループ。 社内外の両方の ID 間のコラボレーションに使用されます。 |
    | チーム | Teams 対応のMicrosoft 365 グループ。 社内外の両方の ID 間のコラボレーションに使用されます。 |
4. [ **ロール** ] ボックスの一覧で、割り当てるロールを選択します。 [Privileged Identity Management (PIM) で有効になっているグループ](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups#groups-enabled-in-privileged-identity-management)の場合、資格のあるメンバーシップ/所有権 (**有資格所有者**や**有資格メンバー**など) も選択できるオプションです。 これらのロールを追加する前に、PIM でグループを有効にする必要があります。

    通常は [メンバー] ロールを選択します。 所有者ロールを選択すると、ID がグループの所有者になり、それらの ID で他のメンバーまたは所有者を追加または削除できるようになります。

    [Image: アクセス パッケージ内のグループ リソースに対して PIM に割り当てられる使用可能なロールのスクリーンショット。]
5. **追加**を選択します。

    追加された後、アクセス パッケージに既存の割り当てがあるユーザー ID は、自動的にこのグループまたはチームのメンバー（または所有者）になります。 詳細については、 変更が適用されるタイミングを参照してください。

注

アクセス パッケージの有効期限がグループの PIM ポリシーの [*期限切れの対象割り当て後に期限切れ*] 設定を超えた場合、エンタイトルメント管理とPrivileged Identity Managementの間に不一致が発生し、EM が割り当てられていることを示している間に ID がアクセスを失う可能性があります。 詳しくは、[アクセス・パッケージ内のPrivileged Identity Managementでの適格なグループ・メンバーシップ/所有権の使用](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-pim-reference)を参照してください。

### アプリケーションのリソース ロールを追加する

アクセス パッケージがユーザーに割り当てられると、Microsoft Entra IDは、SaaSアプリケーションやオンプレミスアプリケーション、Microsoft Entra IDと統合された組織のアプリケーションを含むMicrosoft EntraエンタープライズアプリケーションへのユーザーIDのアクセスを自動的に割り当てることができます。 フェデレーション シングル サインオンを使用してMicrosoft Entra IDと統合するアプリケーションの場合、Microsoft Entra IDは、アプリケーションに割り当てられた ID のフェデレーション トークンを発行します。

アプリケーションが Microsoft Entra ディレクトリにまだ統合されていない場合は、環境内のアプリケーションの[govern access](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare) および [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate) を使用してアプリケーションを統合する方法に関する説明を参照してください。

アプリケーションは、マニフェストで複数のアプリ ロールを定義し、 [アプリ ロール UI](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-roles-ui) を介して管理できます。 アプリケーションのアプリ ロールをリソース ロールとして access パッケージに追加する場合、そのアプリケーションに複数のアプリ ロールがある場合は、そのaccess パッケージ内のそれらの ID に適切なロールを指定する必要があります。 アプリケーションを開発している場合は、「 [方法: エンタープライズ アプリケーションの SAML トークンで発行されたロール要求を構成する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/enterprise-app-role-management)で、これらのロールをアプリケーションに追加する方法の詳細を確認できます。 Microsoft 認証ライブラリを使用している場合は、access controlにアプリ ロールを使用する方法に関する [code サンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)もあります。

注

アプリケーションに複数のアプリ ロールがあり、そのアプリケーションの複数のロールが access パッケージ内にある場合、ユーザーはそれらのアプリケーションに含まれるすべてのロールを受け取ります。 代わりに、ID にアプリケーションのロールの一部のみを含める場合は、カタログに複数のaccess パッケージを作成し、アプリ ロールごとに個別のaccess パッケージを作成する必要があります。

アプリ ロールが access パッケージのリソースになったら:

- ユーザーがそのaccess パッケージに割り当てられると、そのユーザーがまだ存在しない場合は、そのアプリ ロールに追加されます。 アプリケーションに属性が必要な場合は、要求から収集された属性の値がユーザーに書き込まれます。
- ユーザーのaccess パッケージの割り当てが期限切れになると、そのアプリ ロールを含む別のaccess パッケージへの割り当てがない限り、ユーザーのaccessはアプリケーションから削除されます。 アプリケーションで必要な属性の場合、それらの属性はユーザーから削除されます。

アプリケーションを選択する際は、次の点を考慮します。

- アプリケーションでは、アプリ ロールにグループを割り当てることもできます。 アプリケーションとそのロールの代わりにaccess パッケージにグループを追加することもできますが、アプリケーションはマイ Access ポータルのaccess パッケージの一部としてユーザーに表示されません。
- Microsoft Entra 管理センターでは、アプリケーションとして選択できないサービスのサービス プリンシパルを表示することもできます。 特に、**Exchange Online** と **SharePoint Online** はサービスであり、ディレクトリにリソース ロールを持つアプリケーションではないため、access パッケージに含めることはできません。 代わりに、グループベースのライセンスを使用して、それらのサービスにaccessする必要があるユーザーに適切なライセンスを確立します。
- 認証で個人の Microsoft アカウント ユーザーのみをサポートし、ディレクトリ内の組織アカウントをサポートしていないアプリケーションには、アプリケーション ロールがなく、access パッケージ カタログに追加できません。
- access パッケージがエージェント ID またはサービス プリンシパル用の場合は、アプリケーションがそれらの ID からの対話をサポートしていることを確認します。 アプリケーションが OAuth アクセス許可を持つ API を提供する場合は、アプリ ロールを追加するのではなく、API アクセス許可を access パッケージに追加します。 詳細については、 [アプリケーションへのエージェント ID の割り当ての管理を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-agent-identities-to-applications)参照してください。

1. **リソース ロールを accessパッケージに追加する** ページで、**Applications** を選択して、[アプリケーションの選択] ウィンドウを開きます。
2. access パッケージに含めるアプリケーションを選択します。

    [Image: アクセス パッケージ - リソース ロールの追加 - アプリケーションの選択]
3. **選択**
4. [ **ロール** ] ボックスの一覧で、アプリ ロールを選択します。

    [Image: アクセス パッケージ - アプリケーションのリソース ロールを追加する]
5. **追加**を選択します。

    access パッケージに既存の割り当てを持つIDは、このアプリケーションが追加されると、自動的にアクセス権が付与されます。 詳細については、 変更が適用されるタイミングを参照してください。

### SharePoint サイトのリソース ロールを追加する

Microsoft Entra IDは、アクセス パッケージが割り当てられたときに、IDへのアクセスをSharePoint OnlineサイトまたはSharePoint Onlineサイトコレクションに自動的に割り当てることができます。

1. **リソース ロールをアクセス パッケージに追加** ページで、**SharePoint サイト**を選択して、[ SharePoint Online サイトの選択 ] ウィンドウを開きます。

    [Image: アクセス パッケージ - リソース ロールの追加 - SharePoint サイトの選択 - ポータル ビュー]
2. access パッケージに含める SharePoint Online サイトを選択します。

    [Image: アクセス パッケージ - リソース ロールの追加 - SharePoint Online サイトの選択]
3. **選択**
4. **役割**の一覧で、SharePoint Online サイトの役割を選択します。

    [Image: アクセス パッケージ - SharePoint Online サイトのリソース ロールを追加する]

    多数のロールを持つ SharePoint Online サイトの場合は、検索ボックスを使用して、アクセス パッケージに追加するロールを見つけます。 検索では、使用可能なすべてのロールが最初に一覧に表示されない場合でも、一致するSharePointロールが返されます。
5. **追加**を選択します。

    アクセスパッケージに既存の割り当てがあるIDは、追加されると自動的にこのSharePoint Onlineサイトへのアクセスが付与されます。 詳細については、 変更が適用されるタイミングを参照してください。

### Microsoft Entra のロール割り当てを追加する

ID に組織のリソースをaccessするための追加のアクセス許可が必要な場合は、access パッケージを通じて Microsoft Entra ロールを割り当てることで、それらのアクセス許可を管理できます。 エンタイトルメント管理を使用して、Microsoft Entra ロールを従業員やゲストに割り当てることで、ユーザーのエンタイトルメントを確認して、どのロールがそのユーザーに割り当てられているかをすぐに判断できます。 access パッケージにリソースとして Microsoft Entra ロールを含める場合、そのロールの割り当てが **eligible** または **active** かどうかを指定することもできます。

access パッケージを使用して Microsoft Entra ロールを割り当てることは、ロールの割り当てを大規模に効率的に管理し、ロールの割り当てのライフサイクルを改善するのに役立ちます。

注

Privileged Identity Managementを使用して、特権が必要なタスクを実行するために、必要な時にアクセスをユーザーに提供することを推奨します。 これらのアクセス許可は、Microsoft Entra 組み込みロールのドキュメントで "特権" としてタグ付けされた Microsoft Entra ロールを通じて提供されます。 エンタイトルメント管理は、Microsoft Entra ロールを含め、ユーザーが業務を遂行するために必要なリソースのバンドルを割り当てるのに適しています。 アクセスパッケージに割り当てられたユーザーは、リソースに対してより長期間のアクセスを持つ傾向があります。 Privileged Identity Managementを使用して高い特権を持つロールを管理することをお勧めしますが、エンタイトルメント管理のaccess パッケージを使用して、それらのロールの資格を設定できます。

access パッケージにリソースとして Microsoft Entra ロールを含めるには、次の手順に従います。

1. カタログ所有者のアクセス許可を持つ [Microsoft Entra 管理センター](https://entra.microsoft.com)に[Global Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)または[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ** に移動します。
3. [Access パッケージ] ページで、リソース ロールを追加するaccess パッケージを開き、**Resource roles** を選択します。
4. **[リソースのロールをアクセス パッケージに追加する] ページ** で、**[Microsoft Entra ロール (プレビュー)]** を選んで [Microsoft Entra ロールの選択] ペインを開きます。
5. access パッケージに含める Microsoft Entra ロールを選択します。 [Image: アクセス パッケージのロールの選択のスクリーンショット。]
6. [ **ロール** ] ボックスの一覧で、[ **資格のあるメンバー** ] または [ **アクティブ なメンバー**] を選択します。 [Image: アクセス パッケージでリソース ロールのロールを選択するスクリーンショット。]
7. **追加**を選択します。

注

**Eligible** を選択すると、ID はそのロールの対象となり、Microsoft Entra 管理センターのPrivileged Identity Managementを使用して割り当てをアクティブ化できます。 **Active** を選択した場合、アイデンティティは、アクセス パッケージにアクセスしなくなるまで、アクティブな役割の割り当てを持ちます。 *"特権"* としてタグ付けされている Entra ロールの場合は、[**対象]** のみを選択できます。 特権ロールの一覧については、[Microsoft Entra 組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)を参照してください。

プログラムで Microsoft Entra ロールを追加するには、「[Access パッケージ内のリソースとして Microsoft Entra ロールをプログラムで追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles#add-a-microsoft-entra-role-as-a-resource-in-an-access-package-programmatically)を参照してください。

### API アクセス許可を追加する

このリソース ロールは、Microsoft Entra エージェント IDの一部として、AI エージェントのサービス プリンシパルまたはエージェント ID に API アクセス許可を割り当てるために使用されます。

API アクセス許可の場合、リソース所有権の検証は、アクセス パッケージへのアクセス許可のオンボード中と、アクセス パッケージへのアクセス許可の追加時の両方で行われます。 この追加の検証により、承認されたリソース所有者のみがアクセス パッケージを通じて API アクセス許可へのアクセスを導入または拡張できるようになります。

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

1. アクセス パッケージに API アクセス許可を含める前に、ユーザーが API アクセス許可を受け取ることができないので、アクセス パッケージのポリシーのスコープが、すべてのサービス プリンシパルまたはすべてのエージェント ID のいずれかに設定されていることを確認してください。
2. [リソース ロール] タブで、[ **API のアクセス許可**] を選択します。
3. API を提供するソース アプリケーション (Microsoft Graph、別の Microsoft 機能、または組織が使用する API) を、組織独自のアプリケーションから選択します。
4. エージェントの ID に委任されたアクセス許可とアプリケーションアクセス許可のどちらを必要とするかを選択します。
5. 必要なアクセス許可のチェック ボックスをオンにします。
6. **アクセス許可の更新** を選択します。

[Image: アクセス パッケージに API アクセス許可をリソース ロールとして追加する画面のスクリーンショット。]

注

エージェントの自律的な性質と潜在的なリスクにより、特定のリスクの高い Microsoft Graph API アクセス許可は、エージェントが機密データへの誤用や意図しないaccessを防ぐために明示的にブロックされます。 [Microsoft Graphエージェントに対してブロックされるアクセス許可](https://learn.microsoft.com/ja-jp/graph/api/resources/agentid-platform-overview?view=graph-rest-beta&preserve-view=true#microsoft-graph-permissions-blocked-for-agents)に一覧表示されているアクセス許可をエージェント ID に割り当てることはできません。

### SAP IAG アクセス権を追加する

SAP IAG と統合し、SAP IAG をリソースとしてカタログに追加したら、SAP IAG のアクセス権限を選択してアクセスパッケージに含めることができます。

1. [リソース ロール] タブで、SAP IAG を選択します。
2. リソース テーブルで、access パッケージに含める特定のビジネス ロールを選択し、**Next** を選択できます。 [Image: SAP IAG リソースのロールの設定のスクリーンショット。]

### プログラムによるリソース ロールの追加

Microsoft GraphとMicrosoft Graph用の PowerShell コマンドレットを使用して、access パッケージにリソース ロールをプログラムで追加する方法は 2 つあります。

#### Microsoft Graphを使用してaccess パッケージにリソース ロールを追加する

Microsoft Graphを使用して、access パッケージにリソース ロールを追加できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを有する適切なロールのユーザーは、API を呼び出して、次のことを行うことができます。

1. [カタログ内のリソースを一覧表示](https://learn.microsoft.com/ja-jp/graph/api/accesspackagecatalog-list-resources?view=graph-rest-1.0&tabs=http&preserve-view=true) し、カタログにまだ含まれていないリソースの [accessPackageResourceRequest を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-resourcerequests?view=graph-rest-1.0&tabs=http&preserve-view=true) します。
2. [カタログ内の各リソースのロールとスコープを取得します](https://learn.microsoft.com/ja-jp/graph/api/accesspackagecatalog-list-resources?view=graph-rest-1.0&tabs=http&preserve-view=true#example-2-retrieve-the-roles-and-scopes-of-a-single-resource-in-a-catalog)。 このロールの一覧は、後で resourceRoleScope を作成するときにロールを選択するために使用されます。
3. アクセス パッケージに必要なリソース ロールごとに [resourceRoleScope を作成](https://learn.microsoft.com/ja-jp/graph/api/accesspackage-post-resourcerolescopes?view=graph-rest-1.0&preserve-view=true)します。

#### Microsoft PowerShell を使用してaccess パッケージにリソース ロールを追加する

また、[Microsoft Graph Identity Governance 用 PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュール バージョン 2.1.x 以降のモジュール バージョンのコマンドレットを使用して、PowerShell のaccess パッケージにリソース ロールを追加することもできます。

まず、access パッケージに含めるカタログの ID と、そのカタログ内のリソースとそのスコープとロールを取得します。 次の例のようなスクリプトを使用します。 これは、カタログに 1 つのアプリケーション リソースがあることを前提としています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$catalog = Get-MgEntitlementManagementCatalog -Filter "displayName eq 'Marketing'" -All
if ($catalog -eq $null) { throw "catalog not found" }
$rsc = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $catalog.id -Filter "originSystem eq 'AadApplication'" -ExpandProperty scopes
if ($rsc -eq $null) { throw "resource not found" }
$filt = "(id eq '" + $rsc.Id + "')"
$rrs = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $catalog.id -Filter $filt -ExpandProperty roles,scopes
```

次に、そのリソースから access パッケージにリソース ロールを割り当てます。 たとえば、前に返されたリソースの最初のリソース ロールを access パッケージのリソース ロールとして含める場合は、次のようなスクリプトを使用します。

```powershell
$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"

$rparams = @{
    role = @{
        id =  $rrs.Roles[0].Id
        displayName =  $rrs.Roles[0].DisplayName
        description =  $rrs.Roles[0].Description
        originSystem =  $rrs.Roles[0].OriginSystem
        originId =  $rrs.Roles[0].OriginId
        resource = @{
            id = $rrs.Id
            originId = $rrs.OriginId
            originSystem = $rrs.OriginSystem
        }
    }
    scope = @{
        id = $rsc.Scopes[0].Id
        originId = $rsc.Scopes[0].OriginId
        originSystem = $rsc.Scopes[0].OriginSystem
    }
}

New-MgEntitlementManagementAccessPackageResourceRoleScope -AccessPackageId $apid -BodyParameter $rparams
```

ロールに ID がない場合は、要求ペイロードに `id` 構造体の `role` パラメーターを含めないでください。

詳細については、「[PowerShell を使用して単一のロールを持つアプリケーションのエンタイトルメント管理でaccess パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)を参照してください。

### リソース ロールを削除する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者とAccess package managerが含まれます。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ**に移動します。
3. **Access パッケージ** ページで、リソース ロールを削除するaccess パッケージを開きます。
4. 左側のメニューで、[ **リソース ロール**] を選択します。
5. リソース ロールの一覧で、削除するリソース ロールを見つけます。
6. 省略記号 (**...**) を選択し、[ **リソース ロールの削除**] を選択します。

    access パッケージに既存の割り当てを持つ ID は、リソースの役割が削除されると、そのアクセスが自動的に取り消されます。

### 変更が適用される場合

エンタイトルメント管理では、Microsoft Entra IDは、access パッケージ内の割り当てとリソースの一括変更を 1 日に数回処理します。 そのため、割り当てを行うか、access パッケージのリソース ロールを変更した場合、その変更がMicrosoft Entra IDで行われるまでに最大 24 時間かかる場合があります。また、それらの変更を他の Microsoft Online Services または接続された SaaS アプリケーションに反映するのにかかる時間がかかることがあります。 変更が少数のオブジェクトにのみ影響する場合、変更がMicrosoft Entra IDに適用されるまでに数分しかかからなくなる可能性があります。その後、他の Microsoft Entra コンポーネントがその変更を検出し、SaaS アプリケーションを更新します。 変更が何千ものオブジェクトに影響する場合、変更にはさらに長い時間がかかります。 たとえば、2 つのアプリケーションと 100 個のユーザー割り当てを持つaccess パッケージがあり、Access パッケージに SharePoint サイトの役割を追加することにした場合、すべての ID がその SharePoint サイトロールに含まれるまで遅延が発生する可能性があります。 Microsoft Entra 監査ログ、Microsoft Entra プロビジョニング ログ、および SharePoint サイトの監査ログで、進行状況を監視することができます。

チームのメンバーを削除すると、Microsoft 365 グループからも削除されます。 チームのチャット機能から削除されるタイミングは遅れる場合があります。 詳細については、「 [グループ メンバーシップ](https://learn.microsoft.com/ja-jp/microsoftteams/office-365-groups#group-membership)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-settings"} -->
## エンタイトルメント管理でアクセス パッケージを要求するリンクを共有する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings
- Summary: エンタイトルメント管理でアクセス パッケージを要求するリンクを共有する方法について説明します。

この記事では、マイ アクセス ポータルでユーザーをアクセス パッケージの要求フローに直接誘導するために使用する特定のアクセス パッケージのリンクを共有する方法について説明します。これにより、マイ アクセス ポータル内でユーザーがそのアクセス パッケージを見つけて選択する必要がなくなります。

アクセス パッケージを作成すると、既定で検出可能になります。 つまり、ポリシーでユーザーによるアクセス パッケージの要求が許可されている場合は、マイ アクセス ポータルにアクセス パッケージが自動的に一覧表示されます。 ただし、[非表示] 設定を変更して、アクセス パッケージがユーザーのマイ アクセス ポータルに一覧表示されないようにすることもできます。 この記事で説明しているマイ アクセス ポータルへ直接移動できるリンクがある場合にのみ、ユーザーは非表示のアクセス パッケージを表示できます。 詳細については、「[エンタイトルメント管理でアクセス パッケージを非表示または削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit)」を参照してください。

ユーザーには、マイ アクセス ポータル内にある特定のテナントからのアクセス パッケージのみが表示されます。 この記事で説明するリンクには、マイアクセスポータルが正しいテナントに対して確実にロードされるテナントヒントが含まれています。 ユーザーが URL にテナント ヒントが含まれていないマイ アクセス ポータルにアクセスしている場合は、マイ アクセス ポータルの右上にある組織とテナントのスイッチャーを使用することもできます。

別のテナントの外部ユーザーがマイ アクセス ポータル リンクを使用してアクセス パッケージを要求するには、アクセス パッケージのカタログを[外部ユーザーに対して有効にする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)必要があるとともに、アクセス パッケージに[外部ユーザーのディレクトリのポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy)が設定されている必要があります。

### リンクを共有してアクセス パッケージを要求する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、アクセス パッケージを要求するためのリンクを共有するアクセス パッケージを開きます。
4. [概要] ページで、**[非表示]** 設定をチェックします。 **[非表示]** 設定が **[はい]** の場合は、マイ アクセス ポータルのリンクを持っていないユーザーでも、アクセス パッケージを参照して要求できます。 アクセス パッケージを参照させたくない場合は、設定を **[いいえ]** に変更します。
5. [概要] ページで、**[My Access portal link]\(マイ アクセス ポータルのリンク)** をコピーします。

    [Image: アクセス パッケージの概要 - マイ アクセス ポータルのリンク]

    マイ アクセス ポータルのリンクを内部のビジネス パートナーに送信するときは、リンク全体をコピーすることが大切です。 そうすることで、パートナーが確実にディレクトリのポータルにアクセスして要求を行うことができます。 リンクは `myaccess` で始まり、ディレクトリ ヒントを含み、アクセス パッケージ ID で終了します。 米国政府の場合、マイ アクセス ポータルのリンクのドメインは `myaccess.microsoft.us` になります。

    `https://myaccess.microsoft.com/@<directory_hint>#/access-packages/<access_package_id>`
6. リンクを外部のビジネス パートナーにメールで送信します。 これらの人たちは、自分の組織内のユーザーとリンクを共有して、アクセス パッケージを要求できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-visibility"} -->
## マイ アクセス ポータルでのアクセス パッケージの可視性について - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-visibility
- Summary: マイ アクセス ポータルでのアクセス パッケージの可視性について説明する概念的な記事。

Von Bedeutung

2025 年 7 月に、"特定のユーザーとグループ" を対象とするアクセス パッケージの表示動作が変更されると発表しました。 アクセス パッケージの可視性に関して以前に発表された変更は取り消されました。 現時点では、アクションは必要ありません。

[マイ アクセス ポータル](https://myaccess.microsoft.com)は、ユーザーが Microsoft Entra 内のリソースへのアクセスを要求、承認、およびレビューするための中心的な場所です。 管理者向けに、Microsoft Entra 管理センターには追加の機能が用意されており、アクセス パッケージの構成とアクセス レビューを実施できます。

Microsoft Entra でリソースへのアクセスを管理する場合は、 [マイ アクセス ポータル](https://myaccess.microsoft.com) でユーザーにアクセス パッケージがどのように表示されるかを理解することが不可欠です。 アクセス パッケージの可視性は、ユーザーが検出して要求できるパッケージを決定し、いくつかの構成設定と計画された変更の影響を受けます。 この記事では、マイ アクセス ポータルでアクセス パッケージの可視性を制御する要因の詳細な概要を説明し、現在どのように機能するかについて説明し、2025 年 10 月 10 日に有効な重要な変更を強調します。

### 要求可能なアクセス パッケージを検出する

ユーザーが [*利用可能]* タブに移動し、要求可能なパッケージを検索するか、[*すべて表示]* を選択すると、Microsoft Entra は、表示できるアクセス パッケージと要求する可能性のあるアクセス パッケージを評価します。 この可視性は、特定の一連のチェックによって決定されます。

拡大するために選択できる次のフロー図は、特定のユーザーの参照/検索ビューにアクセス パッケージが表示されるかどうかを判断するために使用される現在のロジックを示しています。

[Image: 10 月の変更前のアクセス パッケージの可視性の図。]

**現在の可視性フローの説明**

この図のロジックは次のとおりです。

1. **カタログは有効になっていますか?** 最初に、アクセス パッケージを含むカタログが有効になっているかどうかを確認します。 カタログ全体が無効になっている場合、そのパッケージは検出に表示されません。
2. **エンド ユーザーは外部ユーザーですか?** ユーザーが外部ユーザーか内部ユーザーかがシステムによってチェックされます。 これは次の手順に影響します。

    - **(外部ユーザーの場合)カタログは外部ユーザーに対して有効になっていますか?** 外部ユーザーの場合は、その設定で外部ユーザーに対 **しても** カタログを有効にする必要があります。 そうでない場合、外部ユーザーにはこのカタログのパッケージは表示されません。 内部ユーザーはこのチェックをスキップします。
3. **アクセス パッケージは非表示になっていますか?** これにより、アクセス パッケージのプロパティ ([編集] の下) で特定の "非表示" 設定が直接チェックされます。 [はい] に設定すると、ポリシーに関係なく、パッケージは参照/検索ビューに表示されません。
4. **"要求できるユーザー" がエンド ユーザーと一致するアクセス パッケージに対して、少なくとも 1 つの有効なポリシーが存在しますか?** これが最後の重要なポリシー チェックです。 システムは、次のすべての条件を満たすアクセス パッケージに関連付けられている *少なくとも 1 つのポリシー* を検索します。

    1. ポリシーの "*アクセス権を取得できるユーザー*" 設定には、ID、グループ メンバーシップ、または接続されている組織の所属に基づいて、現在のユーザーが論理的に含まれます。 [なし (管理者の直接割り当てのみ)]に設定されているポリシーでは、マイ アクセス ポータルにパッケージが表示されません。
    2. ユーザーが自分でアクセスを要求できるように、ポリシーの [*アクセスを要求できる*ユーザー] 設定で [自己] オプションをオンにする必要があります。 上司が直属の部下の 1 つにアクセスを要求しようとしている場合は、[マネージャー] オプションをオンにする必要があります。

**これらすべてのチェック**に合格すると、アクセス パッケージはユーザーの参照/検索ビューに表示されます。 それ以外の場合は、表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-reviews-create"} -->
## エンタイトルメント管理でのアクセス パッケージに対するアクセス レビューを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create
- Summary: Microsoft Entra の一部である Microsoft Entra ID でエンタイトルメント管理アクセス パッケージのポリシーにアクセス レビューを設定する方法について説明します。

古くなったアクセス権のリスクを軽減するには、エンタイトルメント管理で、アクセス パッケージに対するアクティブな割り当てを持つユーザーの定期的レビューを有効にする必要があります。 レビューを有効にできるのは、新しいアクセス パッケージを作成するとき、または既存のアクセス パッケージ割り当てポリシーを編集するときです。 この記事では、アクセス パッケージのアクセス レビューを有効にする方法について説明します。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

注

カタログ アクセス レビューでアクセス パッケージ (プレビュー) がサポートされるようになりました。 詳細については、「 [カタログ アクセス レビューにアクセス パッケージを含める](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews-access-packages)」を参照してください。

### アクセス パッケージのレビューを作成する

[新しいアクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)するとき、または既存のアクセス パッケージ[の割り当てポリシー ポリシーを編集するときに、アクセス レビューを](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy)有効にすることができます。 複数のポリシーがある場合、アクセスを要求するユーザーのコミュニティごとに、ポリシーごとに独立したアクセス レビュー スケジュールを設定できます。 アクセス パッケージ割り当てのアクセス レビューを有効にするには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセスレビュー**&gt;**アクセスパッケージ**に移動します。
3. 新しいアクセス パッケージを作成するには、[ **新しいアクセス パッケージ**] を選択します。
4. 既存のアクセス ポリシーを編集するには、左側のメニューで [ **アクセス パッケージ** ] を選択し、編集するアクセス パッケージを開きます。 次に、左側のメニューで [ **ポリシー**] を選択し、編集するライフサイクル設定を含むポリシーを選択します。
5. アクセス パッケージの割り当てポリシーの [ **ライフサイクル** ] タブを開き、アクセス パッケージへのユーザーの割り当ての有効期限を指定します。 ユーザーが割り当てを延長できるかどうかを指定することもできます。
6. [ **有効期限** ] セクションで、[Access パッケージの割り当ての有効期限] を **[日付]**、[ **日数**]、[ **時間数**]、[ **なし**] に設定します。

    **[日付]** の場合、将来の有効期限の日付を選択します。

    [ **日数**] には、0 ~ 3660 日の数値を指定します。

    [ **時間数**] には、時間数を指定します。

    選択内容に基づき、アクセス パッケージに対するユーザーの割り当ては、特定の日付または承認後の特定の日数の経過後に期限切れになるか、または期限切れになりません。

    [Image: アクセス パッケージ - ライフサイクルの有効期限の設定]
7. [ **有効期限の詳細設定を表示** ] を選択して、他の設定を表示します。
8. ユーザーが自分の割り当てを拡張できるようにするには、[ **ユーザーがアクセスを拡張することを許可する]** を **[はい**] に設定します。

    ポリシーで拡張機能が許可されている場合、ユーザーはアクセス パッケージの割り当てが期限切れに設定される 14 日前と 1 日前に電子メールを受け取り、割り当てを延長するように求められます。 ユーザーは、延長を求めるときに、引き続きポリシーのスコープ内にいる必要があります。 また、ポリシーで割り当ての明示的な終了日が設定されていて、ユーザーがアクセス権の延長を求める要求を送信する場合、アクセス パッケージへのアクセス権をユーザーに付与する際に使用したポリシーに定義されているように、要求内の延長の日付は割り当ての有効期限が切れる日か、それより前とする必要があります。 たとえば、割り当ての有効期限が 6 月 30 日に切れることがポリシーで示されている場合、ユーザーが要求できる最大の延長は 6 月 30 日です。

    ユーザーのアクセスが延長された場合、そのユーザーは、指定された延長日付 (ポリシーを作成したユーザーのタイムゾーンで設定された日付) より後にアクセス パッケージを要求することはできません。
9. 拡張機能を付与するために承認を要求するには、[延長を **許可するには承認を要求** する] を **[はい**] に設定します。

    [要求] タブに指定されたのと同じ承認設定が使用されます。
10. 次に、[ **アクセス レビューを要求する** ] トグルを **[はい**] に移動します。

    [Image: アクセス レビューを追加する]
11. [開始日] の横にあるレビューの開始日 **を指定します**。
12. 次に、[ **レビュー** 頻度] を **[年単位**]、[ **年 2 回**]、[ **四半期ごと]** 、または **[月単位]** に設定します。 この設定は、アクセス レビューを実行する頻度を決定します。
13. **[期間**] を設定して、定期的な系列の各レビューがレビュー担当者からの入力に対して開く日数を定義します。 たとえば、1 月 1 日に始まり、レビューのために 30 日間開いている年次レビューをスケジュールして、レビュー担当者がその月の終わりまで対応できるようにすることができます。
14. **レビュー担当者**の横で、ユーザーが自分のアクセス レビューを実行する場合は **[自己レビュー**] を選択し、レビュー担当者を指定する場合は [**特定の校閲**者] を選択します。 レビュー担当者 **のマネージャー** をレビュー担当者に指定する場合は、[マネージャー] を選択することもできます。 このオプションを選択した場合、管理者がシステムで見つからない場合に備えて、レビューを転送するための **フォールバック** を追加する必要があります。
15. **[特定の校閲者**] を選択した場合は、アクセス レビューを実行するユーザーを指定します。

    [Image: [レビュー担当者の追加] を選択する]

    1. [ **レビュー担当者の追加] を選択します**。
    2. [ **校閲者の選択** ] ウィンドウで、校閲者にするユーザーを検索して選択します。
    3. レビュー担当者を選んだら、**選択** ボタンを押します。

    [Image: レビュー担当者を指定する]
16. **[マネージャー**] を選択した場合は、フォールバック レビュー担当者を指定します。

    1. **フォールバック レビュー担当者を追加**を選択します。
    2. [フォールバック レビュー担当者の選択] ペインで、レビュー担当者のマネージャーに対するフォールバック レビュー担当者として指定するユーザーを検索して選択します。
    3. フォールバックレビュー担当者を選んだら、**[選択]** ボタンを押してください。

    [Image: フォールバック レビュー担当者を追加する]
17. 構成できる詳細設定は、他にもあります。 その他の高度なアクセス レビュー設定を構成するには、[ **アクセス レビューの詳細設定を表示**する] を選択します。

    1. 校閲者が応答しない場合にユーザーのアクセスに対する動作を指定する場合は、[ **レビュー担当者が応答しない場合**] を選択し、次のいずれかを選択します。

        - ユーザーのアクセスに関する決定を行いたくない場合は**変更されません**。
        - ユーザーのアクセス権を削除したい場合は、「アクセス権を削除」を選択してください。
        - MyAccess からの推奨事項に基づいて決定する場合は、**推奨事項を選択します**。

        [Image: アクセス レビューの詳細設定を追加する]
    2. システムの推奨事項を表示する場合は、[ **レビュー担当者の意思決定ヘルパーの表示**] を選択します。 システムの推奨事項は、ユーザーのアクティビティに基づいています。 レビュー担当者には、次のいずれかの推奨事項が表示されます。

        - ユーザーが過去 30 日間に少なくとも 1 回サインインした場合は、レビューを**承認**します。
        - ユーザーが過去 30 日間サインインしていない場合は、レビューを**拒否**します。
    3. レビュー担当者が承認決定の理由を共有する場合は、[ **レビュー担当者の正当な理由を要求する**] を選択します。 理由は、他のレビュー担当者と要求者に表示されます。
18. 新しいアクセス パッケージを作成する場合は、[ **確認と作成** ] を選択するか **、[次へ** ] を選択します。 ページの下部にあるアクセス パッケージを編集する場合は、[ **更新** ] を選択します。

### アクセス レビューの状態を表示する

開始日の後、アクセス レビューが [ **アクセス レビュー** ] セクションに一覧表示されます。 アクセス レビューの状態を表示するには、次の手順に従います。

1. **Identity Governance** で、[**アクセス パッケージ**] を選択し、確認するアクセス レビューの状態を含むアクセス パッケージを選択します。
2. アクセス パッケージの概要が表示されたら、左側のメニューで **[アクセス レビュー** ] を選択します。

    [Image: アクセス レビューを選択する]
3. アクセス レビューが関連付けられているすべてのポリシーが含まれる一覧が表示されます。 レビューを選択し、そのレポートを表示します。

    [Image: アクセス レビューの一覧]
4. レポートを表示すると、レビューされたユーザーの数と、レビュー担当者が行ったアクションが表示されます。

    [Image: レビューの状態を表示する]

### アクセス レビューのメール通知

レビュー担当者を指定することも、ユーザーが自分のアクセスを自分自身で確認することもできます。 既定では、レビューの開始後間もなく、Microsoft Entra ID からレビュー担当者や自己レビュー担当者にメールが送信されます。

このメールには、アクセス パッケージへのアクセスを確認する方法に関する指示が記載されます。 レビューがユーザー自身のアクセスをレビューする場合は、アクセス パッケージの自己レビューを実行する方法の手順をユーザーに示します。

レビュー担当者として割り当てたゲスト ユーザーが Microsoft Entra ゲスト招待を承諾していない場合、彼らはアクセス レビューからのメールを受信しません。 電子メールを受信する前に、まず招待を受け入れて、Microsoft Entra ID でアカウントを作成する必要があります。

注

レビュー サイクルが開かれている間、レビュー担当者はいつでもアクセス レビューの決定を変更できます。 レビュー担当者が既に決定を行った場合でも、アクセス レビューの途中であれば、アクセス レビュー サイクルがまだ開かれていることを通知するリマインダー メールがレビュー担当者に送信されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-reviews-review-access"} -->
## エンタイトルメント管理でのアクセス パッケージのアクセスのレビュー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-review-access
- Summary: アクセス レビューで、エンタイトルメント管理アクセス パッケージのアクセス レビューを行う方法について説明します。

エンタイトルメント管理により、企業がグループ、アプリケーション、SharePoint サイトへのアクセスを管理する方法が簡略化されます。 この記事では、指定された校閲者がパッケージにアクセスするためのユーザー割り当てをレビューする方法について説明します。

### マイ アクセス ポータルを使用してアクセス レビューを実行する

[マイ アクセス ポータル](https://myaccess.microsoft.com/)は、アクセスニーズを手動で許可、承認、確認するためのわかりやすいポータルです。

#### アクセス レビューを開く

アクセス レビューを見つけて開くには、次の手順に従います。

1. アクセスの確認を求める電子メールがMicrosoftから届く場合があります。 メールを探してアクセス レビューを開きます。 アクセスをレビューするためのメールの例を次に示します。

    [Image: アクセスレビュー担当者のメール]
2. **[ユーザー アクセスのレビュー]** リンクを選択してアクセス レビューを開きます。
3. メールが届いていない場合は、https://myaccess.microsoft.com に直接移動して、保留中のアクセス レビューを見つけることができます。 (米国政府の場合は、代わりに `https://myaccess.microsoft.us` を使用します)。
4. 左側のナビゲーション バーの **[アクセス レビュー]** を選択して、割り当てられている保留中のアクセス レビューの一覧を表示します。

    [Image: マイ アクセスでアクセス レビューを選択する]
5. 開始するレビューを選択します。

    [Image: アクセス レビューを選択する]

#### マイ アクセス ポータルを使用して 1 人以上のユーザーのアクセスを手動で承認または拒否する

1. ユーザーの一覧を確認し、アクセスを継続する必要があるユーザーを特定します。

    [Image: レビューするユーザーの一覧]
2. アクセスを承認または拒否するには、ユーザー名の左側にあるラジオ ボタンを選択します。
3. ユーザー名の上のバーで **[承認]** または **[拒否]** を選択します。

    [Image: ユーザーを選択する]
4. わからない場合は、**[不明]** ボタンを選択できます。

    **[不明**] の選択を行うと、ユーザーはアクセスを維持し、この選択は監査ログに記録されます。 ログには、他のレビュアーがいる場合でも、レビューを完了したことが記録されます。
5. 決定の理由を示す必要がある場合があります。 理由を入力し、**[送信]** を選択します。

    [Image: アクセスの承認または拒否]
6. レビューが終了する前に、いつでも決定を変更することができます。 これを行うには、一覧からユーザーを選択し、決定を変更します。 たとえば、以前に拒否したユーザーのアクセスを承認できます。

レビュー担当者が複数いる場合、最後に送信された応答内容が記録されます。 管理者が Alice と Bob という 2 人のレビュー担当者を指名した場合を考えてみましょう。 最初に Alice がレビューを開いて、アクセスを承認します。 レビューが終了する前に、Bob がレビューを開き、アクセスを拒否します。 この場合、最後のアクセス拒否の決定が記録されます。

注

ユーザーは、レビューでアクセスを拒否されても、すぐにアクセス パッケージから削除されるわけではありません。 レビューが閉じられた後にレビュー結果が適用されると、ユーザーはアクセス パッケージから削除されます。 レビューは、レビュー期間の終了時または管理者が手動でレビューを停止した場合に自動的に閉じます。

#### システムによって生成された推奨事項を使用してアクセスを承認または拒否する

複数のユーザーのアクセスをより迅速にレビューするには、システムによって生成された推奨事項を使用して、1 回の選択で推奨事項を承認することができます。 推奨事項は、ユーザーのサインイン アクティビティに基づいて生成されます。

1. ページの上部にあるバーで、**[推奨事項の承認]** を選択します。

    [Image: 推奨事項の承認を選択する]

    推奨されているアクションの概要が表示されます。
2. **[送信]** を選択して、推奨事項を承認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-reviews-self-review"} -->
## エンタイトルメント管理でのアクセス パッケージのセルフレビュー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-self-review
- Summary: アクセス レビューで、エンタイトルメント管理アクセス パッケージのユーザー アクセスを確認する方法について説明します。

エンタイトルメント管理により、企業がグループ、アプリケーション、および SharePoint サイトへのアクセスを管理する方法が簡単になります。 この記事では、割り当てられたアクセス パッケージのセルフレビューを行う方法について説明します。

### アクセス レビューを開く

アクセス レビューを行うには、まずアクセス レビューを開く必要があります。 アクセス レビューを見つけて開くには、次の手順を行います。

1. アクセスの確認を求めるメールが Microsoft から届く場合があります。 メールを探してアクセス レビューを開きます。 アクセスのレビューを求めるメールの例を次に示します。

    [Image: アクセス レビュー セルフレビュワーのメール]
2. **「アクセスをレビュー」リンクを選択します。**
3. メールが届かない場合は、https://myaccess.microsoft.com に直接アクセスして保留中のアクセス レビューを見つけることもできます。 (米国政府の場合は、代わりに https://myaccess.microsoft.us を使用します)。
4. 左側のナビゲーション バーの **[アクセス レビュー]** を選択して、割り当てられている保留中のアクセス レビューの一覧を表示します。
5. 開始するレビューを選択します。

### アクセス レビューを実行する

アクセス レビューを開くと、自分のアクセス権が表示されます。 アクセス レビューを行うには、次の手順を行います。

1. アクセス パッケージに引き続きアクセスする必要があるかどうかを判断します。 たとえば、作業中のプロジェクトが完了していない場合でも、作業を続行するにはアクセス権が必要です。
2. **[はい]** を選択してご自分のアクセスを維持するか、 **[いいえ]** を選択してご自分のアクセスを削除します。

    注意

    アクセスが不要になったと指定しても、アクセス パッケージからすぐには削除されません。 レビューが終了したとき、または管理者がレビューを停止すると、アクセス パッケージから削除されます。
3. **[はい]** を選択した場合は、**[理由]** ボックスに理由の説明を入力することが必要な場合があります。
4. **送信**を選択します。

レビューを終了する前に気が変わって回答を変更する場合は、レビューに戻ることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-azure-role-assignments"} -->
## Azure ロールベースのアクセス制御 (RBAC) ロールを割り当てる - エンタイトルメント管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-azure-role-assignments
- Summary: Microsoft Entra エンタイトルメント管理で、アクセス パッケージおよびカタログに対して Azure RBAC ロールを割り当てます。 最小限の特権原則でアクセスを管理する方法について説明します。

エンタイトルメント管理では、アプリケーション、SharePoint サイト、グループ、Teams、[Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles)など、さまざまなリソースの種類のアクセス ライフサイクルがサポートされます。 Azure リソースへのアクセスを管理するには、Azure RBAC ロールへのアクセスを Access パッケージとカタログに直接割り当てることができます。

Azure RBAC ロールを従業員とゲストに割り当てることで、エンタイトルメント管理を使用して、ID の権利を調べて、その ID に割り当てられているAzureロールをすばやく特定できます。 [最小限の特権アクセス](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)のセキュリティ原則に従って、**アクティブ**ロールと**有資格**ロールの両方の種類を割り当てることができ、Azureリソースへのアクセスが必要になったときに、権限をジャストインタイムでアクティブ化できます。

Azureリソースを割り当てることで、管理者は次のことができます。

- カタログ リソース オプション (管理グループ、サブスクリプション、またはリソース グループ) に合わせたターゲット スコープを選択します。
- ユーザーがアクセス パッケージに割り当てられたときに付与される、適格ロールまたはアクティブ ロールの種類を選択します。
- 適切なAzure RBAC ロールを選択します (カスタム Azure ロールと組み込みロールをサポートします)。 アクセス パッケージに対して要求して承認または割り当てられたエンド ユーザーは、Azureロールの割り当てを自動的に受け取ります。

### サポートされているシナリオ

| リソースが追加されるカタログ スコープ | アクセス パッケージの範囲の許可 | エンド ユーザーが受け取ることができるもの |
| --- | --- | --- |
| 管理グループ | 管理グループ | 管理グループ スコープで割り当てられた適格またはアクティブな Azure ロール |
| サブスクリプション | サブスクリプション | サブスクリプション スコープで割り当てられた有資格またはアクティブなAzure ロール |
| サブスクリプション | リソース グループ (サブスクリプションに関連付けられています) | リソース グループ スコープで割り当てられた、有資格またはアクティブなAzure ロール |

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

#### カタログのオンボードに必要な Azure RBAC の要件

Azure サブスクリプションまたは管理グループをエンタイトルメント管理カタログに追加するには、この操作を実行する管理者が、そのスコープでロール割り当てを管理できる Azure RBAC のアクセス許可を持っている必要があります。

具体的には、エンタイトルメント管理では、次のAzure RBAC チェックが実行されます。

- `Microsoft.Authorization/roleassignments/read`
- `Microsoft.Authorization/roleassignments/write`
- `Microsoft.Authorization/roleassignments/delete`

選択した管理グループまたはサブスクリプションで このチェックでは、管理者が、承認済みのアクセス パッケージ割り当てに代わって、後でそのスコープで Azure RBAC ロールを割り当てるために、エンタイトルメント管理に必要な十分なアクセス許可を持っていることを確認します。

これらのチェックのいずれかが失敗した場合、Azure リソースのカタログへのオンボードは失敗します。

#### アクセス パッケージにロールを追加するための Azure RBAC の要件

サブスクリプションまたは管理グループがカタログにオンボードされた後、アクセス パッケージ管理者は、次の時点Azure RBAC ロールを追加できます。

- 管理グループ
- サブスクリプション
- リソース グループ (オンボードされたサブスクリプション内)

Azure RBAC ロールをアクセス パッケージに追加すると、エンタイトルメント管理は、選択した割り当てスコープで使用可能なロール定義を動的に列挙します。 その結果、アクセス パッケージを構成する管理者には次のものが必要です。

- `Microsoft.Authorization/roleDefinitions/read`

ロールの割り当て用に選択した特定のスコープ (管理グループ、サブスクリプション、またはリソース グループ) で、ロールの表示可否を照会します。

### Azure RBAC ロールをカタログに追加する

エンタイトルメント管理内のカタログにAzure RBAC ロールを割り当てるには、次の手順を実行します。

1. カタログ所有者のアクセス許可を持つ [ID ガバナンス管理者](https://entra.microsoft.com)または[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、Azure リソース ロールを追加するカタログを開き、[**リソースの追加]** を選択します。
4. [リソースの追加] ページで、**[Azure リソース]** を選択します。 [Image: カタログの [リソースの追加] ページで使用可能なリソース内のAzureリソースのスクリーンショット。]
5. [**リソースAzure選択**] ウィンドウで、[**サブスクリプション**] または [**管理グループ**] を選択します。 [Image: Azure リソースの種類を選択するスクリーンショット。]
6. 一覧から、カタログに追加するサブスクリプションまたは管理グループAzureを選択します。 [Image: 使用可能なAzure サブスクリプションの一覧のスクリーンショット。]
7. リソースが選択された状態で、[追加] を選択 **します**。 [Image: カタログに追加Azureリソースのスクリーンショット。]

### Azure RBAC ロールをアクセス パッケージに追加する

Azure リソースをカタログに追加すると、そのカタログ内のパッケージにアクセスするためのリソースとして追加できるようになります。 Azureリソースは、新しいアクセス パッケージと既存のアクセス パッケージの両方に追加できます。 このセクションでは、Azure RBAC ロールを既存のアクセス パッケージに追加する方法について説明します。 既存のアクセス パッケージにAzure RBAC ロールを追加するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者またはアクセス パッケージ マネージャーが含まれます。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ**に移動します。
3. Azure RBAC ロールを追加する既存のアクセス パッケージを選択します。
4. アクセス パッケージの概要ページで、[リソース] を選択 **します**。 [Image: 既存のアクセス パッケージのリソース ロール オプションのスクリーンショット。]
5. [リソースの追加] ページで、**[Azure リソース]** を選択します。
6. [**リソースAzure選択**] ウィンドウで、[**サブスクリプション**] または [**管理グループ**] を選択します。 [Image: Azure リソースの種類を選択するスクリーンショット。]
7. 一覧から、アクセス パッケージに追加する Azure サブスクリプションまたは管理グループを選択します。 [Image: 使用可能なAzure サブスクリプションの一覧のスクリーンショット。]
8. サブスクリプションを選択する場合は、[スコープ] でロールの割り当てが適用される場所を選択します。 [Image: Azure スコープのスクリーンショット。]
9. **[ロールの種類]** では、次の種類を選択できます。**アクティブ**: 永続的に割り当てる必要があるロールの場合。 **対象**: 必要に応じて[、Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) 経由で昇格を必要とするロールの場合。 [Image: Azure ロールのロールの種類を選択するスクリーンショット。]
10. 割り当てるAzure RBAC ロールを選択します。 組み込みロールとAzureカスタム ロールの両方を使用できます。 [Image: Azure ロールを選択するスクリーンショット。]
11. リソースが選択された状態で、[ **追加** ] を選択してアクセス パッケージに追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-catalog-create"} -->
## エンタイトルメント管理でリソースのカタログを作成して管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create
- Summary: エンタイトルメント管理でリソースとアクセス パッケージの新しいコンテナーを作成する方法について説明します。

この記事では、エンタイトルメント管理でリソースやアクセス パッケージのカタログを作成して管理する方法について説明します。 カタログは、 [アクセス レビュー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews) でも使用されます。

### カタログを作成する

カタログは、リソースとアクセス パッケージのコンテナーです。 関連するリソースとアクセス パッケージをグループ化するときは、カタログを作成します。 管理者はカタログを作成できます。 さらに、 [カタログ作成者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate) ロールに委任されたユーザーは、自分が所有するリソースのカタログを作成できます。 管理者以外のユーザーがカタログを作成すると、そのユーザーが最初のカタログ所有者になります。 カタログ所有者は、カタログ所有者としてユーザー、ユーザーのグループ、またはアプリケーション サービス プリンシパルを追加できます。

カタログを作成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ作成者があります。 ユーザー管理者ロールが割り当てられた ID は、カタログを作成したり、所有していないカタログ内のアクセス パッケージを管理したりできなくなります。 組織内の ID に、エンタイトルメント管理でカタログ、アクセス パッケージ、またはポリシーを構成するためのユーザー管理者ロールが割り当てられている場合は、代わりにこれらの ID に IDENTITY Governance Administrator ロールを割り当てる必要があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。

    [Image: Microsoft Entra 管理センターでのエンタイトルメント管理カタログを示すスクリーンショット。]
3. [ **新しいカタログ]** を選択します。
4. カタログの一意の名前と説明を入力します。

    この情報は、アクセス パッケージの詳細に表示されます。
5. このカタログ内のアクセス パッケージをユーザーが作成後すぐに要求できるようにする場合は、[ **有効]** を **[はい**] に設定します。
6. 接続された組織の外部ディレクトリのユーザーがこのカタログのアクセス パッケージを要求できるようにする場合は、[ **外部ユーザーに対して有効]** を **[はい**] に設定します。 アクセス パッケージには、接続された組織のユーザーが要求できるようにするポリシーも必要です。 このカタログ内のアクセス パッケージがディレクトリに既に存在するユーザーのみを対象としている場合は、[ **外部ユーザーに対して有効]** を **[いいえ**] に設定します。

    注意

    この設定では、外部ユーザーがセルフサービス経由でアクセス パッケージを **要求** できるかどうかを制御します。 この設定は、管理者が外部ユーザーをアクセス パッケージに [直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments) 必要はありません。アクセス パッケージのポリシーによって制御されます。

    [Image: [新しいカタログ] ウィンドウを示すスクリーンショット。]
7. [ **作成]** を選択してカタログを作成します。

### カタログをプログラミングで作成する

プログラムでカタログを作成するには 2 つの方法があります。

#### Microsoft Graphを使用してカタログを作成する

Microsoft Graphを使用してカタログを作成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを持つ適切なロールのユーザー、または `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションは、API を呼び出して [カタログを作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-catalogs?view=graph-rest-1.0&preserve-view=true)できます。

#### PowerShell でカタログを作成する

また、`New-MgEntitlementManagementCatalog` モジュール バージョン 2.2.0 以降の PowerShell コマンドレットの コマンドレットを使用して、PowerShell でカタログを作成することもできます。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"
$catalog = New-MgEntitlementManagementCatalog -DisplayName "Marketing"
```

### カタログにリソースを追加する

アクセス パッケージにリソースを含めるには、リソースがカタログ内に存在している必要があります。 アクセス パッケージで使用するためにカタログに追加できるリソースの種類には、グループ、アプリケーション、SharePoint Online サイト、および (プレビュー段階の) SAP IAG リソースが含まれます。

- グループは、クラウドで作成されたMicrosoft 365 グループでも、クラウドで作成されたMicrosoft Entraセキュリティ グループでもかまいません。

    - オンプレミスの Active Directoryで生成されたグループは、Microsoft Entra IDで所有者属性またはメンバー属性を変更できないため、リソースとして割り当てることはできません。 AD セキュリティ グループ メンバーシップを使用するアプリケーションへのアクセス権をユーザーに付与するには、既存のグループの権限のソースを変更してグループ ライトバック用に構成するか、Microsoft Entra IDで新しいセキュリティ グループを作成するか、group writeback to AD、そのグループを AD に書き込むことができる クラウドで作成されたグループを AD ベースのアプリケーションで使用できるようにします。
    - 配布グループとしてExchange Onlineに由来するグループは、Microsoft Entra IDでも変更できないため、カタログに追加できません。
- アプリケーションには、Microsoft Entra エンタープライズ アプリケーションが含まれます。これには、サービスとしてのソフトウェア (SaaS) アプリケーション、オンプレミス アプリケーション、および Microsoft Entra ID と統合された独自のアプリケーションが含まれます。

    - アプリケーションがまだMicrosoft Entra IDと統合されていない場合は、[環境内のアプリケーションへのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)および[Microsoft Entra IDとアプリケーションを統合する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)という手順を確認し、カタログに追加する前に、まずディレクトリにそのアプリケーションを追加してください。
    - 複数のロールを持つアプリケーションに適したリソースを選択する方法の詳細については、 [アクセス パッケージに含めるリソース ロールを決定する方法を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#determine-which-resource-roles-to-include-in-an-access-package)参照してください。
- SharePoint オンライン サイトまたはSharePoint オンライン サイト コレクションにすることができます。

注意

サイト名または正確な URL で SharePoint サイトを検索します。検索ボックスでは大文字と小文字が区別されます。

- [カタログ アクセス レビュー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews) では、 [カスタム データ提供のリソース](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews) をカタログに含めることもできます。

**前提条件ロール:**[カタログにリソースを追加するために必要なロールを](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#required-roles-to-add-resources-to-a-catalog)参照してください。

カタログにリソースを追加するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、リソースを追加するカタログを開きます。
4. 左側のメニューで、[リソース] を選択 **します**。
5. **[リソースの追加]** を選択します。
6. リソースの種類 **Groups と Teams**、**Applications**、または **SharePoint sites** を選択します。

    追加するリソースが表示されない場合、またはリソースを追加できない場合は、必要なMicrosoft Entraディレクトリ ロールとエンタイトルメント管理ロールがあることを確認してください。 必要なロールを持つ人物に、カタログへのリソース追加を依頼することが必要な場合があります。 詳細については、「 [リソースをカタログに追加するために必要なロール」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#required-roles-to-add-resources-to-a-catalog)参照してください。
7. カタログに追加する種類の 1 つ以上のリソースを選択します。

    [Image: [カタログへのリソースの追加] ウィンドウを示すスクリーンショット。]
8. 完了したら、[追加] を選択 **します**。

    これらのリソースをカタログ内のアクセス パッケージに含めることができるようになりました。

#### カタログでリソース属性を追加する

属性とは、要求元がアクセス要求を送信する前に回答するよう求められる必須フィールドです。 これらの属性に対する回答は承認者に表示され、Microsoft Entra IDのユーザー オブジェクトにもスタンプが付けられます。

注意

リソースが含まれているアクセス パッケージへの要求を送信するには、その前に、そのリソースに設定されているすべての属性への回答が必要です。 要求元が回答を指定しない場合、その要求は処理されません。

アクセス要求のための属性を必要とするには:

1. 左側のメニューで [ **リソース** ] を選択すると、カタログ内のリソースの一覧が表示されます。
2. 属性を追加するリソースの横にある省略記号を選択し、[ **属性を必須にする**] を選択します。

    [Image: [必須属性] の選択を示すスクリーンショット]
3. 属性の種類を選択します。

    1. **Built-in** にはMicrosoft Entraユーザー プロファイル属性が含まれています。
    2. **Directory スキーマ拡張機能**は、Microsoft Entraユーザーにさらに多くのデータを格納する方法を提供します。 [拡張属性を作成](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping#create-an-extension-attribute-in-a-tenant-with-cloud-only-users)することで、スキーマを拡張できます。 これらのユーザー オブジェクトの拡張機能属性は、プロビジョニングまたはシングル サイン オン中にアプリケーションに対する要求の送信に使用できます。
4. **[組み込み]** を選択した場合は、ドロップダウン リストから属性を選択します。 **ディレクトリ スキーマ拡張機能**を選択した場合は、テキスト ボックスに属性名を入力します。

    注意

    User.mobilePhone 属性は、一部の管理者のみが更新できる機密性の高いプロパティです。 詳細については、「 [機密性の高いユーザー属性を更新できるユーザー」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/users#who-can-update-sensitive-attributes)。
5. 要求元がその回答のために使用する回答形式を選択します。 回答形式には、 **短いテキスト**、 **複数の選択肢**、 **長いテキストが含まれます**。
6. 複数の選択肢を選択した場合は、[ **編集とローカライズ]** を選択して回答オプションを構成します。

    1. 表示される [ **質問の表示/編集** ] ウィンドウで、[回答 **の値** ] ボックスに質問に回答するときに要求者に提供する応答オプションを入力します。
    2. 回答のオプションの言語を選択します。 追加の言語を選択した場合は、回答のオプションをローカライズできます。
    3. 必要な数の応答を入力し、[保存] を選択 **します**。
7. 直接割り当ておよびセルフサービス要求中に属性値を編集可能にする場合は、[ **はい**] を選択します。

    注意

    [Image: 属性を編集可能にする方法を示すスクリーンショット。]

    - [**属性値は編集可能**] ボックスで [**いいえ**] を選択し、属性値*が空の*場合、ユーザーはその属性の値を入力できます。 保存した後、この値を編集することはできません。
    - [**属性値は編集可能]** ボックスで [**いいえ**] を選択し、属性値*が空でない*場合、ユーザーは直接割り当てとセルフサービス要求中に既存の値を編集できません。

    [Image: ローカライズの追加を示すスクリーンショット。]
8. ローカライズを追加する場合は、[ **ローカライズの追加]** を選択します。

    1. [ **質問のローカライズの追加** ] ウィンドウで、選択した属性に関連する質問をローカライズする言語の言語コードを選択します。
    2. 構成した言語で、[ **ローカライズされたテキスト** ] ボックスに質問を入力します。
    3. 必要なすべてのローカライズを追加したら、[ **保存]** を選択します。

        [Image: ローカライズの保存を示すスクリーンショット。]
9. [属性を **必須にする** ] ページですべての属性情報が完了したら、[ **保存]** を選択します。

#### 複数地域SharePointサイトを追加する

1. [Multi-Geo](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/multi-geo-capabilities-in-onedrive-and-sharepoint-online-in-microsoft-365) SharePointが有効になっている場合は、サイトを選択する環境を選択します。

    [Image: SharePoint Online サイトの選択ウィンドウを示すスクリーンショット。]
2. 次に、カタログに追加するサイトを選択します。

#### プログラムでカタログにリソースを追加する

Microsoft Graphを使用して、カタログにリソースを追加することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを持つ適切なロールのユーザー、またはカタログとリソースの所有者は、API を呼び出して [resourceRequest を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-resourcerequests?view=graph-rest-1.0&preserve-view=true)できます。 アプリケーションのアクセス許可 `EntitlementManagement.ReadWrite.All` とリソースを変更するアクセス許可 (`Group.ReadWrite.All` など) を持つアプリケーションによって、カタログにリソースを追加することもできます。

#### PowerShell を使用してカタログにリソースを追加する

また、`New-MgEntitlementManagementResourceRequest` モジュール バージョン 2.1.x 以降のモジュール バージョンの  コマンドレットを使用して、PowerShell のカタログにリソースを追加することもできます。 次の例では、PowerShell コマンドレット モジュール バージョン 2.4.0 Microsoft Graph使用して、リソースとしてカタログにグループを追加する方法を示します。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All,Group.ReadWrite.All"

$g = Get-MgGroup -Filter "displayName eq 'Marketing'"
if ($null -eq $g) {throw "no group" }

$catalog = Get-MgEntitlementManagementCatalog -Filter "displayName eq 'Marketing'"
if ($null -eq $catalog) { throw "no catalog" }
$params = @{
  requestType = "adminAdd"
  resource = @{
    originId = $g.Id
    originSystem = "AadGroup"
  }
  catalog = @{ id = $catalog.id }
}

New-MgEntitlementManagementResourceRequest -BodyParameter $params
sleep 5
$ar = Get-MgEntitlementManagementCatalog -AccessPackageCatalogId $catalog.Id -ExpandProperty resources
$ar.resources
```

### カタログからリソースを削除する

カタログからリソースを削除できます。 カタログからリソースを削除できるのは、それが、そのカタログのどのアクセス パッケージでも使用されていない場合だけです。

**前提条件ロール:**[カタログにリソースを追加するために必要なロールを](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#required-roles-to-add-resources-to-a-catalog)参照してください。

カタログからリソースを削除するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、リソースを削除するカタログを開きます。
4. 左側のメニューで、[リソース] を選択 **します**。
5. 削除するリソースを選択します。
6. [**を選択し、**を削除します。 必要に応じて、省略記号 (**...**) を選択し、[ **リソースの削除**] を選択します。

### カタログ所有者を追加する

カタログを作成したユーザーが最初のカタログ所有者になります。 カタログの管理を委任するには、カタログ所有者ロールにユーザーを追加します。 カタログ所有者を追加すると、カタログ管理の責任を共有するのに役立ちます。

カタログ所有者ロールにユーザーを割り当てるには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、管理者を追加するカタログを開きます。
4. 左側のメニューで、[ **ロールと管理者**] を選択します。

    [Image: カタログ ロールと管理者を示すスクリーンショット。]
5. **所有者を追加**を選択して、これらの役割のメンバーを選びます。
6. **選択** を選択して、これらのメンバーを追加します。

### カタログを編集する

カタログの名前と説明を編集できます。 この情報は、アクセス パッケージの詳細に表示されます。

カタログを編集するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ作成者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、編集するカタログを開きます。
4. カタログの **[概要** ] ページで、[ **編集]** を選択します。
5. カタログの名前、説明、または有効になっている設定を編集します。

    [Image: カタログ設定の編集を示すスクリーンショット。]
6. **保存**を選びます。

### カタログを削除する

カタログを削除できるのは、そのカタログにどのアクセス パッケージも含まれていない場合に限られます。

カタログを削除するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) の権限としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ作成者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、削除するカタログを開きます。
4. カタログの **[概要** ] ページで、[削除] を選択 **します**。
5. 表示されたメッセージ ボックスで、[ **はい**] を選択します。

#### プログラムでカタログを削除する

Microsoft Graphを使用してカタログを削除することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを使用する適切なロールのユーザーは、API を呼び出して [accessPackageCatalog を削除する](https://learn.microsoft.com/ja-jp/graph/api/accesspackagecatalog-delete) ことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-configure-id-protection-approvals"} -->
## エンタイトルメント管理 (プレビュー) でアクセス パッケージ要求の ID 保護ベースの承認を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-id-protection-approvals
- Summary: この記事では、アクセス パッケージ要求に対して ID 保護ベースの承認を構成する方法について説明します。

危険なユーザーが機密性の高いリソースにアクセスできないようにすることは、環境を保護する上で重要な部分です。 [Microsoft Entra ID 保護 (IDP) シグナルを Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection) Governance エンタイトルメント管理のアクセス パッケージ承認ワークフローに統合することで、エンタイトルメント管理要求プロセスをさらにセキュリティで保護できます。 ID 保護を使用すると、リスクの高いユーザーがアクセス パッケージへのアクセスを要求すると、エンタイトルメント管理によって新しい最初の承認ステージが自動的に追加されます。 この機能により、アクセス要求が標準の承認ルーティング用にルーティングされる前に、侵害された可能性があるユーザーまたは危険にさらされている可能性のあるユーザーが、承認されたセキュリティまたはコンプライアンスの承認者によって確認されます。 この記事では、ID Protection を使用してエンタイトルメント要求プロセスをさらにセキュリティで保護する方法について説明します。

### ライセンス要件

この機能には、次のいずれかのライセンスの組み合わせが必要です。

- Microsoft Entra スイートまたは Microsoft 365 E7、および選択したオファリングの前提条件。
- Microsoft Entra ID P2 (Microsoft Entra ID 保護 のユーザー リスク シグナルに必要) と Microsoft Entra ID ガバナンス の両方。

注

テナントがこの設定を有効にし、その後 Microsoft Entra ID P2 ではなくなった場合、ユーザー リスクを評価することはできなくなり、リスクベースの承認ステージは要求に追加されません。 申請はその後、標準のアクセス パッケージ承認ポリシーに従って処理されます。

### [前提条件]

- [Microsoft Entra ID 保護 が展開され](https://learn.microsoft.com/ja-jp/entra/id-protection/how-to-deploy-identity-protection)、ユーザー リスク検出がアクティブです。
- 少なくとも 1 人のユーザーに [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator) ロールが割り当てられており、そのユーザーが危険なユーザーからの要求を確認する必要があります。

### リスクベースの承認のしくみ

注

お客様が IDP オプションと IRM オプションの両方を有効にしている場合、アクセス パッケージ要求は最初に IDP 承認者、次に IRM 承認者、最後にアクセス パッケージ ポリシー承認者にルーティングされます。

ユーザーが **マイ** アクセス ポータルを使用してアクセス パッケージへのアクセスを要求した場合:

1. **リスク評価**: Entitlement Management は、ユーザーの現在の userRiskLevel について Microsoft Entra ID 保護 に照会します
2. **構成チェック**: ユーザーのリスク レベルが管理者が選択したしきい値 (中、高など) のいずれかに一致する場合、エンタイトルメント管理は、標準承認プロセスの前に追加のリスクベースの承認ステージを自動的に追加します。
3. **自動承認者の割り当て**:

    - 要求は、Microsoft Entra ID でセキュリティ管理者ロールが割り当てられているユーザーにルーティングされます。
4. **セキュリティ レビュー**: 割り当てられた承認者は、ユーザーのリスクの詳細を確認し、要求承認ルーティングのこのステージを承認するか拒否するかを決定します。

    - 承認された場合、要求は通常のアクセス パッケージ承認手順の残りの部分を通じて続行されます。
    - 拒否された場合、要求は閉じられ、監査ログに記録され、それ以上の承認ルーティングは行われません。
5. **監査ログ**: レポートとコンプライアンスの可視性のために、すべてのアクション (承認と拒否) と結果が [エンタイトルメント管理ログ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting) にキャプチャされます。

### Microsoft Entra 管理センターを使用してアクセス パッケージの ID 保護ベースの承認を構成する

Microsoft Entra 管理センターでアクセス パッケージの ID 保護ベースの承認を構成するには、次の手順を実行します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**制御構成**を参照します。
3. コントロールの構成画面で、オプションを確認できます。[Image: エンタイトルメント管理のコントロール構成カードのスクリーンショット。]
4. カードの **リスクベースの承認 (プレビュー)** で、[ **設定の表示**] を選択します。
5. リスクベースの承認ページで、[ **ID 保護リスクを持つユーザーの承認を要求する (プレビュー)]**の横にある [ **カスタマイズ**] を選択します。 ( [インサイダー リスク管理ベースの承認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-insider-risk-management-approvals)も構成する場合は、別の記事を参照してください)。 [Image: リスクベースの承認の概要画面のスクリーンショット。]
6. ID 保護のユーザー リスク レベルを設定し、[ **保存]** を選択できます。[Image: エンタイトルメント管理の ID 保護リスク設定のスクリーンショット。]

### 危険なユーザーの要求を確認する

危険なユーザーからの保留中の要求を確認するには、承認者に [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator) ロールが必要です。

危険なユーザーがアクセス パッケージの要求を送信すると、管理者はアクセス パッケージ内の要求ページを介して保留中の状態を確認できます。

[Image: 危険なユーザーによるアクセス パッケージに対する保留中の要求のスクリーンショット。]

危険なユーザーの承認者またはフォールバック承認者として設定されたユーザーは、アクセス ポータルを使用して要求を表示し、承認または拒否できます。 [Image: 危険なユーザーを示すアクセス許可の [承認] ページのスクリーンショット。]

注

承認者は、アクションを実行するために最大 14 日間です。 その期間内にアクションを実行しない場合、要求は自動的に拒否されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-configure-insider-risk-management-approvals"} -->
## エンタイトルメント管理 (プレビュー) でアクセス パッケージ要求の Insider リスク管理ベースの承認を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-insider-risk-management-approvals
- Summary: この記事では、アクセス パッケージ要求に対して Insider リスク管理ベースの承認を構成する方法について説明します。

危険なユーザーが機密性の高いリソースにアクセスできないようにすることは、環境を保護する上で重要な部分です。 [Microsoft Purview Insider Risk Management (IRM)](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-configure) シグナルを Microsoft Entra ID ガバナンスのエンタイトルメント管理のアクセス パッケージ承認ワークフローに統合することで、エンタイトルメント管理要求プロセスをさらにセキュリティで保護できます。 リスク管理ベースの承認では、リスクの高いユーザーがアクセス パッケージへのアクセスを要求すると、エンタイトルメント管理によって新しい最初の承認ステージが自動的に追加されます。 これにより、アクセス要求が標準の承認ルーティング用にルーティングされる前に、侵害または危険にさらされる可能性があると特定されたユーザーが、承認されたセキュリティまたはコンプライアンスの承認者によって確認されます。 この記事では、Insider リスク管理を使用してエンタイトルメント要求プロセスをさらにセキュリティで保護する方法について説明します。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。 [また、Microsoft Purview の適切なライセンスも必要です](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-configure#subscriptions-and-licensing)。

### [前提条件]

エンタイトルメント管理で Insider Risk Management の承認を使用するには、まず [Insider Risk Management ポリシーを作成する](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-plan)必要があります。

### リスクベースの承認のしくみ

ユーザーが **マイ** アクセス ポータルを使用してアクセス パッケージへのアクセスを要求した場合:

1. **リスク評価**: エンタイトルメント管理は、ユーザーの現在の userRiskLevel について Microsoft Purview Insider Risk Management にクエリを実行します
2. **構成チェック**: ユーザーのリスク レベルが管理者が選択したしきい値 (モデレートや昇格など) のいずれかに一致する場合、エンタイトルメント管理では、標準承認プロセスの前にリスクベースの承認ステージが自動的に追加されます。
3. **自動承認者の割り当て**:

    - 要求は、Microsoft Entra ID でコンプライアンス管理者ロールが割り当てられているユーザーにルーティングされます。
4. **コンプライアンス レビュー**: 割り当てられた承認者は、ユーザーのリスクの詳細を確認し、要求承認ルーティングのこの段階を承認するか拒否するかを決定します。

    - 承認された場合、要求は通常のアクセス パッケージ承認手順の残りの部分を通じて続行されます。
    - 拒否された場合、要求は閉じられ、監査ログに記録され、それ以上の承認ルーティングは行われません。
5. **監査ログ**: レポートとコンプライアンスの可視性のために、すべてのアクション (承認と拒否) と結果が [エンタイトルメント管理ログ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting) にキャプチャされます。

### Microsoft Entra 管理センターを使用して、アクセス パッケージの Insider Risk Management ベースの承認を構成する

Microsoft Entra 管理センターでアクセス パッケージの Insider Risk Management ベースの承認を構成するには、次の手順を実行します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**制御構成**を参照します。
3. コントロールの構成画面で、オプションを確認できます。[Image: エンタイトルメント管理のコントロール構成カードのスクリーンショット。]
4. カードの **リスクベースの承認 (プレビュー)** で、[ **設定の表示**] を選択します。
5. [リスクベースの承認] ページで、[ **インサイダー リスク レベル (プレビュー) を持つユーザーに承認を要求**する] の横にある [ **カスタマイズ**] を選択します。 ( [ID 保護ベースの承認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-id-protection-approvals)を構成するには、別の記事を参照してください)。 [Image: リスクベースの承認の概要画面のスクリーンショット。]
6. インサイダー リスク レベルを設定し、[保存] を選択 **できます**。[Image: エンタイトルメント管理のインサイダー リスク レベル設定のスクリーンショット。]

### 危険なユーザーの要求を確認する

危険なユーザーからの保留中の要求を確認するには、承認者に [コンプライアンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#compliance-administrator) ロールが必要です。

危険なユーザーがアクセス パッケージの要求を送信すると、管理者はアクセス パッケージ内の要求ページを介して保留中の状態を確認できます。

[Image: 危険なユーザーによるアクセス パッケージに対する保留中の要求のスクリーンショット。]

危険なユーザーの承認者またはフォールバック承認者として設定されたユーザーは、アクセス ポータルを介して承認または拒否の要求を表示できます。 [Image: インサイダー リスク管理から危険なユーザーを承認するスクリーンショット。]

注

承認者は、アクションを実行するために最大 14 日間です。 その期間内にアクションを実行しない場合、要求は自動的に拒否されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-custom-teams-extension"} -->
## Microsoft Entra エンタイトルメント管理を Microsoft Teams と統合するために、カスタム拡張性と Logic Apps を使用する方法 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-custom-teams-extension
- Summary: このチュートリアルでは、カスタム拡張機能と Logic Apps を使用した、エンタイトルメント管理と Microsoft Teams の統合について説明します。

シナリオ: カスタム拡張機能と Azure Logic App を使用して、アクセス パッケージへのアクセスが受信または拒否された際に Microsoft Teams のエンド ユーザーに通知を自動的に送信します。

このチュートリアルでは、以下の内容を説明します。

- ロジック アプリ ワークフローを既存のカタログに追加する。
- 既存のアクセス パッケージ内のポリシーにカスタム拡張機能を追加する。
- エンタイトルメント管理ワークフローを再開するために Microsoft Entra にアプリケーションを登録する
- Automation 認証用に ServiceNow を構成する。
- アクセス パッケージへのアクセスをエンド ユーザーとして要求する。
- 要求されたアクセス パッケージへのアクセスをエンド ユーザーとして受け取る。

### 前提条件

- アクティブな Azure サブスクリプションを持つ Microsoft Entra ユーザー アカウント。 まだアカウントがない場合は、[無料でアカウントを作成する](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)ことができます。
- 少なくとも次のいずれかのロール: クラウド アプリケーション管理者、アプリケーション管理者、サービス プリンシパルの所有者。

### Logic App とカスタム拡張機能をカタログに作成する

Logic App とカスタム拡張機能をカタログに作成するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com/#view/Microsoft_AAD_ERM/DashboardBlade/%7E/elmEntitlement)として、Microsoft Entra 管理センターの [\[ID ガバナンス - Microsoft Entra 管理センター\]](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) に移動します。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とリソース グループ所有者があります。
2. 左側のメニューで、 **[カタログ]** を選択します。
3. カスタム拡張機能を追加するカタログを選択し、左側のメニューで **[Custom Extensions] (カスタム拡張機能)** を選択します。
4. ヘッダーのナビゲーション バーで、 **[カスタム拡張機能の追加]** を選択します。
5. **[基本]** タブで、カスタム拡張機能の名前とワークフローの説明を入力します。 これらのフィールドは、カタログの **[カスタム拡張機能]** タブに表示されます。
6. **[拡張機能の種類]** で **[要求ワークフロー]** を選択し、アクセス パッケージの作成が要求されたとき、要求が承認されたとき、割り当てが許可および削除されたときのポリシー ステージに対応させます。

    注記

    **有効期限前のワークフロー**用に別のカスタム拡張機能を作成できます。

    [Image: エンタイトルメント管理のためのカスタム拡張機能を作成するスクリーンショット。]
7. [拡張機能の構成] で **[起動して続行]** を選択します。これにより、このワークフローがトリガーされた後もエンタイトルメント管理が続行されます。 [Image: エンタイトルメント管理のカスタム拡張機能の動作アクション タブのスクリーンショット。]
8. **[詳細]** タブの [Create new logic App] (新しい Logic App の作成) フィールドで [はい] を選択し、Azure サブスクリプションとリソース グループの詳細、Logic App の名前を指定します。*[ロジック アプリの作成]* を選択します。 [Image: 拡張されたカスタム拡張機能の詳細を選択するスクリーンショット。]
9. "*デプロイ中*" と表示され、完了すると次のような成功メッセージが表示されます: [Image: 新しい Logic App のデプロイに成功したことを示すスクリーンショット。]
10. **[確認と作成]** では、カスタム拡張機能の概要をレビューし、ロジック アプリのコールアウトの詳細が正しいことを確認してください。 **[作成]** を選択します。

リンクされたロジック アプリに対するこのカスタム拡張機能が、[カタログ] の下の [カスタム拡張機能] タブに表示されるようになります。 これは、アクセス パッケージ ポリシーで呼び出すことができます。

### Logic App を構成する

1. 作成されたカスタム拡張機能は、**[カスタム拡張機能]** タブの下に表示されます。カスタム拡張機能で “*ロジック アプリ*” を選択すると、ロジック アプリを構成するページへリダイレクトされます。 [Image: ロジック アプリの構成画面のスクリーンショット。]
2. 左側のメニューで **[ロジック アプリ デザイナー]** を選択します。 [Image: ロジック アプリ デザイナーの画面のスクリーンショット。]
3. 右側の 3 つのドットを選択して **[Condition] (条件)** を削除し、[削除] を選択して [OK] を選択します。 削除すると、ページに新しいステップを追加するオプションが表示されます。 [Image: ロジック アプリ デザイナーの条件設定のスクリーンショット。]
4. *[新しいステップ]* を選択するとダイアログ ボックスが開くので、**[すべて]** を選択してコネクタの一覧を展開します。 [Image: Logic App のコネクタ一覧のスクリーンショット。]
5. 表示される一覧で、Microsoft Teams を検索して選択します。 [Image: Logic App のコネクタ一覧の Microsoft Teams アプリのスクリーンショット。]
6. アクションの一覧から [チャットまたはチャネルでメッセージを投稿する] を選択します。[Image: ロジック アプリ デザイナーの Teams アクションのスクリーンショット。]
7. **[Post as] (投稿者)** で [Flow Bot] (フロー ボット) を選択し、*[Post In] (投稿先)* で [Chat with Flow bot] (フロー ボットとチャット) を選択します。[Image: Teams のメッセージ投稿パラメーターを設定するスクリーンショット。]
8. **[受信者]** を選択すると、動的コンテンツを選択するためのポップアップが表示されます。 「*ObjectID -Requestor-Objectid*」を選択します。 [Image: Teams のメッセージ投稿の受信者 ID を設定するスクリーンショット。]
9. メッセージにメール本文を追加します。 プレーンテキストの書式を設定したり、動的コンテンツを追加したりすることもできます。 [Image: Teams のメッセージ投稿設定の動的コンテンツ設定のスクリーンショット。]
10. [Add new Parameter] (新しいパラメーターの追加) 内を選択し、[IsAlert] ボックスにチェックを入れると、Microsoft Teams のアクティビティ フィードにメッセージが表示されます。[Image: Teams のメッセージ投稿設定の isAlert 設定のスクリーンショット。]
11. **[保存]** を選択して、変更内容が保存されるようにします。 これで、Logic App にリンクされたアクセス パッケージに対して更新が行われると、電子メールが送信されるようになりました。

### 既存のアクセス パッケージ内のポリシーにカスタム拡張機能を追加する

カタログでカスタム拡張機能を設定した後、管理者はポリシーを使用してアクセス パッケージを作成し、要求が承認されたときにカスタム拡張機能をトリガーできます。 これにより、特定のアクセス要件を定義し、組織のニーズに合わせてアクセス レビュー プロセスを調整できます。

1. ID ガバナンス ポータルで、少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)として、**[アクセス パッケージ]** を選択します。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. 既に作成されているアクセス パッケージの一覧から、カスタム拡張機能 (Logic App) を追加するアクセス パッケージを選択します。
3. **[編集]** を選択し、**[プロパティ]** で、「[Logic App とカスタム拡張機能をカタログに作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-custom-teams-extension#create-a-logic-app-and-custom-extension-in-a-catalog)」セクションですでに使用したカタログに変更して、**[保存]** を選択します。
4. [ポリシー] タブに移動し、ポリシーを選択して **[編集]** を選択します。
5. ポリシー設定で、**[Custom Extensions] (カスタム拡張機能)** タブに移動します。
6. [ステージ] の下のメニューで、このカスタム拡張機能 (ロジック アプリ) のトリガーとして使用するアクセス パッケージ イベントを選択します。 このシナリオでは、アクセス パッケージが要求、承認、付与、または削除されたときにカスタム拡張機能 Logic App ワークフローをトリガーするため、**[要求が作成されました]**、**[要求が承認されました]**、**[割り当てが付与されました]**、**[割り当てが削除されました]** を選択します。 [Image: アクセス パッケージのためのカスタム拡張機能ポリシーのスクリーンショット。]
7. 既存のアクセス パッケージのポリシーに追加するには、**[更新]** を選択します。

### 新しいアクセス パッケージにカスタム拡張機能を追加する

1. Identity Governance ポータルで、**[アクセス パッケージ]** を選択し、新しいアクセス パッケージを作成します。
2. [基本] タブで、ポリシーの名前、説明、「[Logic App とカスタム拡張機能をカタログに作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-custom-teams-extension#create-a-logic-app-and-custom-extension-in-a-catalog)」セクションで使用したカタログを追加します。 [Image: アクセス パッケージの作成画面のスクリーンショット。]
3. 必要な **リソース ロール**を追加します。
4. 必要な**要求**を追加します。
5. 必要に応じて、**要求元情報**を指定します。
6. **ライフサイクル**の詳細を追加します。
7. [カスタム拡張機能] タブの [ステージ] の下のメニューで、このカスタム拡張機能 (ロジック アプリ) のトリガーとして使用したいアクセス パッケージ イベントを選択します。 このシナリオでは、アクセス パッケージが要求、承認、付与、または削除されたときにカスタム拡張機能 Logic App ワークフローをトリガーするため、**[要求が作成されました]**、**[要求が承認されました]**、**[割り当てが付与されました]**、**[割り当てが削除されました]** を選択します。 [Image: アクセス パッケージ ポリシーの選択画面のスクリーンショット。]
8. **[確認と作成]** で、アクセス パッケージの概要を確認し、詳細が正しいことを確認してから **[作成]** を選択します。

注記

新しいアクセス パッケージを作成する場合は、**[新しいアクセス パッケージ]** を選択します。 アクセス パッケージを作成する方法の詳細については、「[エンタイトルメント管理で新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」をご覧ください。 既存のアクセス パッケージを編集する方法の詳細については、「[Microsoft Entra エンタイトルメント管理でアクセス パッケージの要求設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-and-edit-an-existing-policys-request-settings)」を参照してください。

### 検証

Microsoft Teams との統合が成功したことを確認するため、「[新しいアクセス パッケージにカスタム拡張機能を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-custom-teams-extension#add-custom-extension-to-a-new-access-package)」セクションで作成したアクセス パッケージにユーザーを追加または削除します。 ユーザーは、**Power Automate** から Microsoft Teams で通知を受け取ります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-delegate"} -->
## エンタイトルメント管理の委任と役割 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate
- Summary: 部門マネージャーとプロジェクト マネージャーが自分でアクセスを管理できるよう、IT 管理者からアクセス ガバナンスを委任する方法について説明します。

Microsoft Entra ID では、ロール モデルをいくつかの方法で使用して、ID ガバナンスを通じて大規模にアクセスを管理できます。

- アクセス パッケージを使用して、"営業担当者" など、組織内の組織の [役割](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles) を表すことができます。 組織のロールを表すアクセス パッケージには、複数のリソースにわたって営業担当者が一般的に必要とする可能性があるすべてのアクセス権が含まれます。
- アプリケーション [は、独自のロールを定義できます](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)。 たとえば、販売アプリケーションがあり、そのアプリケーションがそのマニフェストにアプリ ロール "salesperson" を含めた場合、 [アプリ マニフェストのそのロールをアクセス パッケージに含めることができます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)。 ユーザーがアプリケーション固有の複数のロールを同時に持っている可能性があるシナリオでも、アプリケーションにはセキュリティ グループを使用できます。
- ロールを使用して管理アクセスを委任できます。 営業に必要なすべてのアクセス パッケージのカタログがある場合、カタログ固有のロールを割り当てることによって、任意のユーザーをそのカタログの責任者に任命することができます。

この記事では、エンタイトルメント管理リソースへのアクセスを制御するために、ロールを使用して Microsoft Entra エンタイトルメント管理内の側面を管理する方法について説明します。

既定では、グローバル管理者ロールと ID ガバナンス管理者ロールのユーザーは、 エンタイトルメント管理のすべての側面を作成および管理できます。 ただし、これらのロールのユーザーは、アクセス パッケージが必要なあらゆる状況を把握しているとは限りません。 通常、コラボレーションの相手、使用するリソース、期間はそれぞれの部門、チーム、プロジェクト内のユーザーが把握しています。 管理者以外のユーザーに無制限のアクセス許可を付与する代わりに、それぞれの業務に必要な最小限のアクセス許可を付与することで、競合の発生や不適切なアクセス許可を回避することができます。

この動画では、IT 管理者から管理者ではないユーザーにアクセス ガバナンスを委任する方法について概説します。

### 委任の例

エンタイトルメント管理でアクセス ガバナンスを委任する方法を理解するには、例を考えてみるとよいでしょう。 組織に次の管理者やマネージャーがいるとします。

[Image: IT 管理者からマネージャーに委任する]

IT 管理者の Hana には、各部署に連絡先担当者がいます。マーケティングの Mamta、財務の Mark、法務の Joe がそれぞれの部署のリソースとビジネス クリティカル コンテンツを担当しています。

アクセスを必要とするユーザー、アクセスの期間、アクセスされるリソースを把握しているのが管理者以外の人であれば、エンタイトルメント管理を利用することで、そうした管理者以外の人にアクセス ガバナンスを委任できます。 管理者以外に委任することにより、適任者がその部署のアクセスを管理することになります。

たとえば次の方法で Hana はマーケティング部、財務部、法務部にアクセス ガバナンスを委任できます。

1. Hana は新しい Microsoft Entra セキュリティ グループを作成し、グループのメンバーとして Mamta、Mark、Joe を追加します。
2. Hana はそのグループをカタログ作成者ロールに追加します。

    Mamta、Mark、Joe はこれで、自分の部署にカタログを作成したり、自分の部署に必要なリソースを追加したり、カタログ内で追加の委任を行ったりできます。 お互いのカタログを見ることはできません。
3. Mamta は、リソースのコンテナーである **マーケティング** カタログを作成します。
4. Mamta は、マーケティング部が所有するリソースをこのカタログに追加します。
5. Mamta は、このカタログのカタログ所有者として、この部署の他のユーザーを追加できます。これにより、カタログ管理の責任を共有できます。
6. Mamta はさらに、マーケティング カタログのアクセス パッケージの作成と管理をマーケティング部のプロジェクト マネージャーに委任できます。 これを行うには、カタログ上でユーザーをアクセス パッケージ マネージャーのロールに割り当てることで実行できます。 アクセス パッケージ管理者は、そのカタログ内のポリシー、要求、割り当てと共に、アクセス パッケージを作成および管理できます。 カタログで許可されている場合、アクセス パッケージ管理者は、接続されている組織からユーザーを取り込むためのポリシーを構成できます。

次の図は、マーケティング部、財務部、法務部のリソースを含むカタログを示しています。 プロジェクト マネージャーは、これらのカタログを使用する際に、自分のチームまたはプロジェクトのアクセス パッケージを作成できます。

[Image: エンタイトルメント管理の委任の例]

委任後、マーケティング部に含まれるロールは次の表のようになります。

| ユーザー | 組織の役割 | Microsoft Entra ロール | 権限管理の役割 |
| --- | --- | --- | --- |
| Hana | IT 管理者 | グローバル管理者または ID ガバナンス管理者 |  |
| Mamta | マーケティング マネージャー | ユーザー | カタログ作成者とカタログ所有者 |
| ボブ | マーケティング リーダー | ユーザー | カタログ所有者 |
| ジェシカ | マーケティング プロジェクト マネージャー | ユーザー | アクセス パッケージ マネージャー |

### エンタイトルメント管理の役割

エンタイトルメント管理には、エンタイトルメント管理自体を管理するためのアクセス許可と共に、すべてのカタログにまたがって適用される次のロールがあります。

| 権限管理の役割 | ロール定義 ID | 説明 |
| --- | --- | --- |
| カタログ作成者 | `ba92d953-d8e0-4e39-a797-0cbedb0a89e8` | カタログを作成および管理します。 通常は、グローバル管理者ではない IT 管理者、またはリソース コレクションのリソース所有者です。 カタログを作成した人物が、自動的にカタログの最初のカタログ所有者になります。カタログ所有者はさらに追加することができます。 カタログ作成者は、自分が所有していないカタログを管理したり表示したりすることはできず、所有していないリソースをカタログに追加することはできません。 カタログ作成者が別のカタログを管理したり、所有していないリソースを追加したりする必要がある場合は、そのカタログまたはリソースの共同所有者になることを要求できます。 |
| 接続された組織管理者 | `e65cf63f-9cc2-4b48-8871-cb667e9d90f` | 接続された組織を作成および管理します。 |

エンタイトルメント管理には、カタログ内のアクセス パッケージやその他の構成を管理するための、特定のカタログごとに定義される次のロールがあります。 管理者またはカタログ所有者は、これらのロールに ID、ID のグループ、またはサービス プリンシパルを追加できます。

| 権限管理の役割 | ロール定義 ID | 説明 |
| --- | --- | --- |
| カタログ所有者 | `ae79f266-94d4-4dab-b730-feca7e132178` | カタログ内のアクセス パッケージやその他のリソースを編集および管理します。 通常、IT 管理者またはリソース所有者、またはカタログ所有者が選択した ID。 |
| カタログ リーダー | `44272f93-9762-48e8-af59-1b5351b1d6b3` | カタログ内の既存のアクセス パッケージを表示します。 |
| アクセス パッケージ マネージャー | `7f480852-ebdc-47d4-87de-0d8498384a83` | カタログ内の既存のリソースから新しいアクセス パッケージを作成し、カタログ内のすべての既存のアクセス パッケージを編集および管理します。 |
| アクセス パッケージ割り当てマネージャー | `e2182095-804a-4656-ae11-64734e9b7ae5` | カタログ内の既存のアクセス パッケージの場合は、ユーザーを割り当ててユーザーを削除できます。 アクセス パッケージ自体を作成または編集することはできません。 |

アクセス パッケージ ポリシー (プレビュー) では、承認者として **カタログ所有者**、 **Access パッケージ マネージャー**、または Access パッケージ **割り当てマネージャー** を選択できます。 要求は、そのカタログ内で選択されたロールが割り当てられているユーザーにルーティングされます。 [「アクセス パッケージの承認設定の変更」](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#approval)を参照してください。

また、アクセス パッケージの指定された承認者と申請者も、ロールではありませんが権限を持ちます。

| はい | 説明 |
| --- | --- |
| 承認者 | アクセス パッケージへの要求を承認または拒否することがポリシーによって許可されています。ただし、アクセス パッケージの定義を変更することはできません。 |
| 要求者 | アクセス パッケージのポリシーによって、そのアクセス パッケージへの要求が許可されています。 |

次の表は、エンタイトルメント管理内で、エンタイトルメント管理ロールで実行できるタスクを一覧にしたものです。

| タスク | ID管理ガバナンス管理者 | 接続された組織管理者 | カタログ作成者 | カタログ所有者 | アクセス パッケージ マネージャー | アクセス パッケージ割り当てマネージャー |
| --- | --- | --- | --- | --- | --- | --- |
| [カタログ作成者に委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog) | ✔️ |  |  |  |  |  |
| [接続されている組織を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization) | ✔️ | ✔️ |  |  |  |  |
| [新しいカタログを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create) | ✔️ |  | ✔️ |  |  |  |
| [カタログにリソースを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog) | ✔️ |  |  | ✔️ |  |  |
| [カタログ所有者を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners) | ✔️ |  |  | ✔️ |  |  |
| [カタログを編集する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#edit-a-catalog) | ✔️ |  |  | ✔️ |  |  |
| [カタログを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#delete-a-catalog) | ✔️ |  |  | ✔️ |  |  |
| [アクセス パッケージ管理者に委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-managers) | ✔️ |  |  | ✔️ |  |  |
| [アクセス パッケージ マネージャーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-managers#remove-an-access-package-manager) | ✔️ |  |  | ✔️ |  |  |
| [カタログ内に新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create) | ✔️ |  |  | ✔️ | ✔️ |  |
| [アクセス パッケージのリソース ロールを変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources) | ✔️ |  |  | ✔️ | ✔️ |  |
| [外部コラボレーションのポリシーを含むポリシーを作成および編集する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy) | ✔️ |  |  | ✔️ | ✔️ |  |
| [アクセス パッケージに ID を直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [アクセス パッケージから ID を直接削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#remove-an-assignment) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [アクセス パッケージへの割り当てを受けているユーザーを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#view-who-has-an-assignment) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [アクセス パッケージの申請を表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-requests#view-requests) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [要求の配信エラーを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#view-a-requests-delivery-errors) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [要求を再処理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#reprocess-a-request) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [保留中のリクエストをキャンセルする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#cancel-a-pending-request) | ✔️ |  |  | ✔️ | ✔️ | ✔️ |
| [アクセス パッケージを非表示にする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit#change-the-hidden-setting) | ✔️ |  |  | ✔️ | ✔️ |  |
| [アクセス パッケージを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit#delete-an-access-package) | ✔️ |  |  | ✔️ | ✔️ |  |

タスクの最小特権ロールを決定するには、 [Microsoft Entra ID でタスク別の最小特権ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/delegate-by-task#entitlement-management-least-privileged-roles)を参照することもできます。

注

エンタイトルメント管理ロールはエンタイトルメント管理内のアクションを承認しますが、それ自体では、Microsoft Entra 管理センターのテナント全体のアクセス設定は変更されません。 **[Microsoft Entra管理ポータルへのアクセスを制限する**] ユーザー設定が有効になっている場合、委任されたユーザーは、アクセス パッケージの割り当ての表示、追加、削除、再処理などの管理センタータスクを完了する前に、Microsoft Entra 管理センターへのアクセスを許可する必要があります。 この設定の詳細については、「 [既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」を参照してください。

### カタログにリソースを追加するために必要なロール

グローバル管理者は、カタログ内の任意のグループ (クラウドが作成したセキュリティ グループまたはクラウドが作成した Microsoft 365 グループ)、アプリケーション、または SharePoint Online サイトを追加または削除することができます。

注

ユーザー管理者ロールが割り当てられている ID は、カタログを作成したり、所有していないカタログ内のアクセス パッケージを管理したりできなくなります。 カタログ所有者であるユーザー管理者は、ディレクトリ ロールに割り当て可能であるように構成されたグループを除き、所有しているカタログ内の任意のグループまたはアプリケーションを追加または削除することができます。 ロール割り当て可能なグループの詳細については、「 [Microsoft Entra ID でロール割り当て可能なグループを作成](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-create-eligible)する」を参照してください。 組織内のユーザーに、エンタイトルメント管理でカタログ、アクセス パッケージ、またはポリシーを構成するためのユーザー管理者ロールが割り当てられている場合は、代わりにこれらの ID **に IDENTITY Governance Administrator** ロールを割り当てる必要があります。

グローバル管理者ではない ID の場合、グループ、アプリケーション、または SharePoint Online サイトをカタログに追加するには、その ID には、そのリソースに対してアクションを実行する機能と、カタログのエンタイトルメント管理におけるカタログ所有者ロールの *両方* が必要です。 ID がリソースに対してアクションを実行できる最も一般的な方法は、リソースの管理を許可する Microsoft Entra ディレクトリ ロールを使用することです。 または、所有者が存在するリソースの場合、ID はリソースの所有者として割り当てられているため、アクションを実行できます。

ID がカタログにリソースを追加するときにエンタイトルメント管理によってチェックされるアクションは次のとおりです。

- セキュリティ グループまたは Microsoft 365 グループを追加するには、ID が `microsoft.directory/groups/members/update` および `microsoft.directory/groups/owners/update` アクションの実行を許可されている必要があります
- アプリケーションを追加するには、ID が `microsoft.directory/servicePrincipals/appRoleAssignedTo/update` アクションの実行を許可されている必要があります
- SharePoint Online サイトを追加するには、ID が SharePoint 管理者であるか、サイトの SharePoint サイト管理者である必要があります。

次の表に、これらのロールの組み合わせで ID がカタログにリソースを追加できるようにするアクションを含むロールの組み合わせの一部を示します。 カタログからリソースを削除するには、それと同じアクションを持つロールまたは所有権も必要です。

| Microsoft Entra ディレクトリ ロール | 権限管理の役割 | セキュリティグループを追加できる | Microsoft 365 グループを追加できます | アプリを追加できる | SharePoint Online サイトを追加できます |
| --- | --- | --- | --- | --- | --- |
| [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) | 該当なし | ✔️ | ✔️ | ✔️ | ✔️ |
| [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) | 該当なし |  |  | ✔️ |  |
| [グループ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#groups-administrator) | カタログ所有者 | ✔️ | ✔️ |  |  |
| [Intune 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#intune-administrator) | カタログ所有者 | ✔️ | ✔️ |  |  |
| [Exchange管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#exchange-administrator) | カタログ所有者 |  | ✔️ |  |  |
| [SharePoint管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#sharepoint-administrator) | カタログ所有者 |  | ✔️ |  | ✔️ |
| [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) | カタログ所有者 |  |  | ✔️ |  |
| [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator) | カタログ所有者 |  |  | ✔️ |  |
| ユーザー | カタログ所有者 | グループ所有者の場合のみ | グループ所有者の場合のみ | アプリ所有者の場合のみ |  |

### ゲスト ユーザー ライフサイクルの委任された管理

通常、ゲスト招待者特権を持つロールのユーザーは、個々の外部ユーザーを組織に招待できます。この設定は [、外部コラボレーション設定](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)を使用して変更できます。

外部コラボレーションの管理では、コラボレーション プロジェクトの個々の外部ユーザーが事前に知られていない可能性があるため、外部組織で作業しているユーザーをエンタイトルメント管理ロールに割り当てることで、それらのユーザーが外部コラボレーション用のカタログ、アクセス パッケージ、ポリシーを構成できるようになります。 これらの構成により、共同作業相手の外部ユーザーは、組織のディレクトリとアクセス パッケージを要求して追加されるようにできます。

- 接続された組織の外部ディレクトリのユーザーがカタログ内のアクセス パッケージを要求できるようにするには、外部ユーザーに対して有効  のカタログ設定を [はい] 設定する必要があります。 この設定の変更は、カタログの管理者またはカタログ所有者が行うことができます。
- アクセス パッケージには、 [ディレクトリに含まれていないユーザーの](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-not-in-your-directory)ポリシー も設定されている必要があります。 このポリシーは、カタログの管理者、カタログ所有者、またはアクセス パッケージ管理者が作成できます。
- そのポリシーを持つアクセス パッケージを使用すると、スコープ内のユーザーは、ディレクトリにまだ存在しないユーザーを含め、アクセスを要求できるようになります。 要求が承認された場合、または承認を必要としない場合、ユーザーはディレクトリに自動的に追加されます。
- ポリシー設定が **[すべてのユーザー**] 用で、ユーザーが既存の接続済み組織に含まれていない場合は、新しい提案された接続済み組織が自動的に作成されます。 [接続されている組織の一覧を表示](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization#view-the-list-of-connected-organizations)し、不要になった組織を削除できます。

エンタイトルメント管理によって持ち込まれた外部ユーザーがアクセス パッケージへの最後の割り当てを失った場合の動作を構成することもできます。 [外部ユーザーのライフサイクルを管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#manage-the-lifecycle-of-external-users)するための設定で、このディレクトリへのサインインをブロックしたり、ゲスト アカウントを削除したりできます。

#### 委任された管理者がディレクトリにないユーザーのポリシーを構成できないように制限する

[[ゲスト招待](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)] 設定を特定の管理者ロールに変更し、[**ゲストのセルフサービス サインアップを有効にする]** を **[いいえ**] に設定することで、管理役割を持たないユーザーが**外部コラボレーション**設定で個々のゲストを招待できないようにすることができます。

委任されたユーザーが、外部ユーザーから外部コラボレーションを要求できるようにエンタイトルメント管理を構成できないようにするには、すべてのグローバル管理者、Identity Governance 管理者、カタログ作成者、カタログ所有者にこの制約を伝えてください。それらの管理者はカタログを変更できるので、新規または更新されたカタログで新しいコラボレーションを誤って許可することがないようにするためです。 外部ユーザーに対してカタログが **[有効]** で **[いいえ**] に設定されていること、およびディレクトリにないユーザーに要求を許可するためのポリシーを含むアクセス パッケージがないことを確認する必要があります。

外部ユーザーに対して現在有効になっているカタログの一覧は、Microsoft Entra 管理センターで表示できます。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. 外部ユーザーの  [有効] のフィルター設定を [はい] に変更します。
4. これらのカタログにアクセス パッケージの数がゼロ以外のものがある場合、それらのアクセス パッケージには、ディレクトリにないユーザーに対するポリシーが含まれることがあります。

### プログラムによるエンタイトルメント管理ロールへのロールの割り当ての管理

Microsoft Graph を使用して、カタログの作成者と、エンタイトルメント管理のカタログ固有のロール割り当てを表示して、更新することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを持つ適切なロールのユーザーは、Graph API を呼び出してエンタイトルメント管理の [ロール定義を一覧表示](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-list-roledefinitions) し、それらのロール定義への [ロールの割り当てを一覧表示](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-list-roleassignments) できます。

たとえば、特定のユーザーまたはグループが割り当てられているエンタイトルメント管理固有のロールを表示するには、Graph クエリを使用してロールの割り当てを一覧表示し、ユーザーまたはグループの ID を `principalId` クエリ フィルターの値として指定します。次に例を示します。

```http
GET https://graph.microsoft.com/v1.0/roleManagement/entitlementManagement/roleAssignments?$filter=principalId eq 'aaaaaaaa-bbbb-cccc-1111-222222222222'&$expand=roleDefinition&$select=id,appScopeId,roleDefinition
```

カタログに固有のロールの場合、応答内の `appScopeId` は、ユーザーにロールが割り当てられているカタログを示します。 この応答では、エンタイトルメント管理でのロールに対するプリンシパルの明示的な割り当てのみが取得されます。ディレクトリ ロールを介してアクセス権を持つユーザー、およびロールに割り当てられたグループのメンバーシップを介してアクセス権を持つユーザーの結果は返されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-delegate-catalog"} -->
## エンタイトルメント管理でカタログ作成者にアクセス ガバナンスを委任する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog
- Summary: カタログ作成者とプロジェクト マネージャーが自分でアクセスを管理できるよう、IT 管理者からアクセス ガバナンスを委任する方法について説明します。

カタログは、リソースとアクセス パッケージのコンテナーです。 関連するリソースとアクセス パッケージをグループ化するときは、カタログを作成します。 既定では、ロール Identity Governance Administrator は、 [カタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)できる最小特権ロールであり、さらに最小限の特権オプションとして他のユーザーをカタログ所有者として追加できます。

注

最小特権アクセスに従い、可能であれば、エンタイトルメント管理では ID ガバナンス管理者ロールを使用することをお勧めします。

組織がカタログを委任できる方法は 3 つあります。

- パイロット プロジェクトを開始する際、ID ガバナンス管理者はカタログを[作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)して管理できます。 その後、パイロットから運用環境に移行するときに、[カタログに所有者として非管理者を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners)ことでカタログを委任できます。こうすることで、それらのユーザーが今後もポリシーを保守できるようになります。
- 所有者のいないリソースがある場合、管理者はカタログを作成し、それらのリソースを各カタログに追加してから、[カタログに所有者として非管理者を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners)ことができます。 こうすることで、管理者ではなく、リソース所有者でもないユーザーが、それらのリソースに対して自分のアクセス ポリシーを管理できるようになります。
- リソースに所有者がいる場合、管理者は `All Employees` 動的グループなどのユーザーのコレクションをカタログ作成者ロールに割り当てることができます。これにより、そのグループに属し、リソースを所有するユーザーは、自分のリソースのカタログを作成できます。

この記事では、管理者ではないユーザーに委任して、自分のカタログを作成できるようにする方法について説明します。 このようなユーザーを Microsoft Entra エンタイトルメント管理で定義されたカタログ作成者ロールに追加できます。 個々のユーザーを追加することも、グループを追加することもできます。グループのメンバーはカタログを作成できるようになります。 カタログを作成したら、カタログに所有するリソースを追加できます。 彼らは、アクセス パッケージやポリシー (既存の[接続されている組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)を参照するポリシーを含む) を作成できます。

委任する既存のカタログがある場合は、[リソースのカタログの作成と管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners)に関する記事に進んでください。

### IT 管理者としてカタログ作成者に委任する

カタログ作成者ロールにユーザーを割り当てるには、これらの手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Entitlement management**&gt;**settings** に移動します。
3. **[編集]** を選択します。

    [Image: カタログ作成者を追加するための設定]
4. **[エンタイトルメント管理の委任]** セクションで、**[カタログ作成者の追加]** を選択し、このエンタイトルメント管理ロールを委任するユーザーまたはグループを選択します。
5. **[選択]** を選択します。
6. **[保存]** を選択します。

### 委任されたロールに Microsoft Entra 管理センターへのアクセスを許可する

委任されたロール (カタログ作成者、アクセス パッケージ マネージャーなど) がアクセス パッケージを管理するために Microsoft Entra 管理センターにアクセスできるようにするには、管理ポータルの設定を確認する必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **Entra ID**&gt;**ユーザー**&gt;**ユーザー設定**に移動します。
3. **[Microsoft Entra 管理ポータルへのアクセスを制限する]** が **[いいえ]** に設定されていることをご確認ください。

    [Image: Microsoft Entra ユーザー設定 - 管理 portal]

### プログラムでロールの割り当てを管理する

Microsoft Graph を使用して、カタログの作成者と、エンタイトルメント管理のカタログ固有のロール割り当てを表示して、更新することもできます。 委任された `EntitlementManagement.ReadWrite.All` 権限を持つアプリケーションを使用する適切なロールのユーザーは、Graph API を呼び出して、エンタイトルメント管理の[ロール定義を一覧表示し](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-list-roledefinitions)、それらのロール定義に対する[ロール割り当てを一覧表示](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-list-roleassignments)することができます。

カタログ作成者ロールに割り当てられたユーザーとグループの一覧を取得するには、定義 ID `ba92d953-d8e0-4e39-a797-0cbedb0a89e8` を持つロールを使用して Graph クエリを使用します。

```http
GET https://graph.microsoft.com/v1.0/roleManagement/entitlementManagement/roleAssignments?$filter=roleDefinitionId eq 'ba92d953-d8e0-4e39-a797-0cbedb0a89e8'&$expand=principal
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-delegate-managers"} -->
## エンタイトルメント管理でアクセス パッケージ管理者にアクセス ガバナンスを委任する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-managers
- Summary: アクセス パッケージ管理者とプロジェクト マネージャーが自分でアクセスを管理できるよう、IT 管理者からアクセス ガバナンスを委任する方法について説明します。

カタログ内のアクセス パッケージの作成と管理を委任するには、アクセス パッケージ管理者ロールにユーザーを追加します。 アクセス パッケージ管理者は、カタログ内のリソースに対するアクセスをユーザーが要求するニーズを理解しておく必要があります。 たとえば、あるプロジェクトにあるカタログが使用される場合、プロジェクト リーダーはそのカタログのアクセス パッケージ管理者になることがあります。 アクセス パッケージ管理者はカタログにリソースを追加できませんが、カタログ内のアクセス パッケージやポリシーを管理できます。 アクセス パッケージ管理者に委任すると、その管理者は次のことを担当します。

- カタログ内のリソースに対してユーザーに与えられるロール
- アクセスを必要とするユーザー
- アクセス要求の承認が必要なユーザー
- プロジェクトの継続期間

彼らは、アクセス パッケージやポリシー (既存の[接続されている組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)を参照するポリシーを含む) を作成できます。 アクセス パッケージが作成されたら、他のユーザーがこれらのアクセス パッケージを要求したり、それに割り当てられたりするようにできます。

この動画では、カタログの所有者からアクセス パッケージ管理者にアクセス ガバナンスを委任する方法を概説します。

カタログ所有者ロールとアクセス パッケージ マネージャー ロールに加えて、カタログ閲覧者ロールにユーザーを追加することもできます。これにより、カタログへの表示専用アクセスが付与されます。また、アクセス パッケージ割り当てマネージャー ロールにユーザーを追加することもできます。これにより、ユーザーは割り当てを変更できますが、パッケージやポリシーにはアクセスすることはできません。

### カタログ所有者としてアクセス パッケージ管理者に委任する

アクセス パッケージ管理者のロールにユーザーを割り当てるには、以下の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、管理者を追加するカタログを開きます。
4. 左側のメニューで、**[ロールと管理者]** を選択します。

    [Image: カタログのロールと管理者]
5. **[アクセス パッケージ管理者の追加]** を選択し、それらのロールのメンバーを選択します。
6. **[選択]** を選択すると、これらのメンバーが追加されます。

### アクセス パッケージ管理者を削除する

アクセス パッケージ管理者のロールからユーザーを削除するには、以下の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、管理者を追加するカタログを開きます。
4. 左側のメニューで、**[ロールと管理者]** を選択します。
5. 削除するアクセス パッケージ管理者の横にチェックマークを追加します。
6. **[削除]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-dynamic-approval"} -->
## カスタム拡張機能を使用してアクセス パッケージの承認要件を外部で決定する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-dynamic-approval
- Summary: カスタム拡張機能を使用して外部からアクセス パッケージの承認要件を動的に決定する方法に関するガイド。

エンタイトルメント管理では、アクセス パッケージ要求の承認者を直接割り当てるか、動的に決定することができます。 エンタイトルメント管理は、要求元マネージャー、第 2 レベルのマネージャー、接続された組織のスポンサーなどの承認者を動的に決定することをネイティブにサポートします。

[Image: エンタイトルメント管理での承認者のネイティブ サポートのスクリーンショット。]

カタログ **所有者**、 **Access パッケージ マネージャー**、または **Access パッケージ割り当てマネージャー** をネイティブ承認者オプション (プレビュー) として選択することもできます。 これらのオプションでは、アクセス パッケージのカタログでロールの割り当てが使用されるため、カスタム拡張機能は必要ありません。 [アクセス パッケージの承認設定の変更を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#approval)参照してください。

[Azure Logic Apps](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) を呼び出す[カスタム拡張機能](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview)の導入により、組織固有のビジネス ロジックに基づいて、各アクセス パッケージ割り当て要求の承認要件を動的に決定できるようになりました。 アクセス パッケージの割り当て要求プロセスは、Azure Logic Apps でホストされているビジネス ロジックが[承認ステージ](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageapprovalstage)[を返すまで一時停止し、返された](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageapprovalstage)承認ステージはその後の承認プロセスで[マイ アクセス ポータル](https://myaccess.microsoft.com)を介して利用されます。 たとえば、アクセス要求をアクセス パッケージを要求する担当者の部門長がアクセス要求を承認する必要がある場合、この機能を使用すると、人事 (HR) システムなどの外部システムに対してクエリを実行して、現在の部門長をすぐに検索し、特定のアクセス要求の承認者として割り当てることができます。

[Image: カスタム拡張機能を使用して承認者を決定する例のスクリーンショット。]

この記事では、カスタム拡張機能、その基になる Azure Logic App の作成、カタログでのシステム割り当て ID とロールの設定、ビジネス ロジックを実行するためのロジック アプリ アクションの編集、正常に実行されたかどうかを確認するためのテストについて説明します。

この機能で SAP 組織のビジネス コンテキストを使用して承認を受ける方法を知りたいですか? Sap on Azure ポッドキャストのこのエピソードを確認してください。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### Prerequisites

- 少なくとも、カスタム拡張機能が作成される、またはすでに存在するカタログの、[権限管理カタログ所有者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#entitlement-management-roles)ロール。
- ロジック アプリ自体、リソース グループ、サブスクリプション、またはロジック アプリが存在する管理グループに対する、少なくともロジック アプリ[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)の [Azure 組み込みロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/integration#logic-app-contributor)。

### カスタム拡張機能と Azure Logic App を作成する

カスタム拡張機能とその基になる Azure Logic App を作成するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、カスタム拡張機能が配置されるカタログの少なくとも[カタログ所有者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#entitlement-management-roles)としてサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログの概要] ページで、カスタム拡張機能が配置される既存のカタログを選択するか、新しいカタログを作成します。
4. カスタム拡張機能を作成する特定のカタログ ページで、[カスタム **拡張機能**] を選択します。 [Image: カスタム拡張機能が追加されているカタログ ページのスクリーンショット。]
5. [ **カスタム拡張機能の追加]** を選択して、カスタム拡張機能の名前と説明を追加します。 完了したら **[次へ]** を選択します。 [Image: カスタム拡張機能の基本のスクリーンショット。]
6. [ **拡張機能の種類** ] ページで、[ **要求ワークフロー] (アクセス パッケージが要求、承認、許可、または削除されたときにトリガーされます)** を選択し、[ **次へ**] を選択します。 [Image: カスタム拡張機能の拡張機能の種類を選択するスクリーンショット。]
7. [ **拡張機能の構成]** ページで、[動作] で **[起動して待機**] を選択し、[応答データ] で [ **承認ステージ**] を選択し、[ **次へ**] を選択します。 [Image: カスタム拡張機能承認ステージ オプションのスクリーンショット。]
8. [ **詳細** ] ページで、作成するロジック アプリのサブスクリプション、リソース グループ、および名前を選択します。 この情報を入力したら、[ **ロジック アプリの作成**] を選択します。 ロジック アプリが作成されたら、[ **次へ**] を選択します。
9. [ **確認と作成** ] ページで、すべての詳細が正しいことを確認し、[ **作成**] を選択します。

### アクセス パッケージの割り当てポリシーでカスタム拡張機能を参照する

カスタム拡張機能とロジック アプリを作成したら、次の手順を実行して、アクセス パッケージの割り当てポリシーでカスタム拡張機能を参照できます。

1. カスタム拡張機能が作成されたカタログを選択します。
2. カタログ ページで、[ **アクセス パッケージ**] を選択し、更新するポリシーのアクセス パッケージを選択します。
3. アクセス パッケージの概要ページで、[ **ポリシー**] を選択し、編集するポリシーを選択します。 [Image: アクセス パッケージのポリシー一覧のスクリーンショット。]
4. [**要求**] の [**ポリシーの編集]** ページで、[**承認が必要**] ボックスを [はい] に設定すると、カスタム拡張機能を承認者として追加できます。 次の例は、最初の承認者として使用されているカスタム拡張機能を示しています。 [Image: アクセス パッケージ ポリシーの最初の承認者としてのカスタム拡張機能のスクリーンショット。]
5. **[更新]** を選択します。

更新が完了したら、編集したポリシーに移動し、[ **承認ステージの詳細**] を選択して変更を確認できます。

[Image: 編集された承認ステージの詳細のスクリーンショット。]

### ロジック アプリに割り当てられた ID を設定し、そのロールを割り当てる

Azure ロジック アプリを作成したら、システム割り当て ID を有効にし、次の手順を実行して適切なロールを付与する必要があります。

1. Azure portal にサインインし、少なくともロジック アプリ共同作成者の [Azure 組み込みロールを](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles) 使用して [ロジック アプリに移動します](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/integration#logic-app-contributor)。
2. ロジック アプリの概要ページで、 **設定**&gt;**Identity** に移動します。
3. [ID] ページで、システム割り当てマネージド ID を [Image: 有効にする ロジック アプリ のシステム割り当てマネージド ID を有効にするスクリーンショット。]
4. **保存** を選択します。
5. Microsoft Entra 管理センターに少なくとも [カタログ所有者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#entitlement-management-roles)のロールとして戻り、カスタム拡張機能を作成したカタログに移動し、[ **ロールと管理者**] を選択します。
6. [ロールと管理者] ページで、[ **アクセス パッケージ割り当てマネージャーの追加**] を選択し、作成したロジック アプリを選択します。 [Image: カタログのアクセス パッケージ割り当てマネージャーとしてロジック アプリを追加するスクリーンショット。]

### ロジック アプリと対応するビジネス ロジックを構成する

カタログのアクセス パッケージ割り当てマネージャー ロールが与えられた Azure Logic App では、ロジック アプリに移動して編集し、Microsoft Entra と通信する必要があります。 これを行うには、次の手順を実行します。

1. 作成されたロジック アプリで、 **開発ツール**&gt;**Logic アプリ デザイナー**に移動します。
2. デザイナー ページで、 **手動** トリガーの下にあるすべてのものを削除し、[アクションの **追加** ] ボタンを選択します。 [Image: ロジック アプリ デザイナーでのアクションの追加のスクリーンショット。]
3. [アクションの追加] ウィンドウで、[ **HTTP**] を選択します。
4. **[HTTP**] ウィンドウの [パラメーター] で、次のパラメーターを入力します。

    - URI： `https://graph.microsoft.com/beta@{triggerBody()?['CallbackUriPath']}`
    - 方法: 投稿
    - 認証の種類: マネージド ID
    - マネージド ID: システム割り当てマネージド ID
    - 聴衆：`https://graph.microsoft.com`
5. [HTTP 設定] で、 **非同期パターン**を無効にします。 [Image: ロジック アプリの http 呼び出しで非同期パターンを無効にするスクリーンショット。]
6. HTTP トリガーに変更を加えた後、[ **保存]** を選択します。

### ロジック アプリにビジネス ロジックを追加する

Microsoft Entra との通信用に構成されたロジック アプリを使用して、アプリで実行する操作を追加できるようになりました。 ロジック アプリのアクションは、ロジック アプリ用に構成した **HTTP** セクションの本文に追加されます。 これを編集するには、次の操作を行います。

1. 作成されたロジック アプリで、 **開発ツール**&gt;**Logic アプリ デザイナー**に移動します。
2. ロジック アプリ デザイナー ページで、[ **HTTP**] を選択します。
3. [HTTP] ウィンドウの [ **パラメーター]** の下の [ **本文** ] まで下にスクロールし、クエリを実行するパラメーターに基づいてロジック データを入力します。 詳細については、「 [Azure Logic Apps のワークフローから外部 HTTP または HTTPS エンドポイントを呼び出す](https://learn.microsoft.com/ja-jp/azure/connectors/connectors-native-http?tabs=standard)」を参照してください。 [Image: ロジック アプリにビジネス ロジックを追加するスクリーンショット。]

    Note

    コールバックは、アクセスが要求されたユーザー (割り当て先またはターゲットとも呼ばれます) を承認者として返し、自分の要求を承認できるようにします。 エンタイトルメント管理では、組み込みの承認オプションによる自己承認が防止されます。 ただし、この拡張パターンにより、承認者を決定する完全な柔軟性が得られ、この保護は適用されません。 自己承認を禁止する場合は、コールバックで返された承認者からアクセス権を受け取るユーザーがビジネス ロジックから除外されるようにする責任があります。

    HTTP 要求本文の例については、 [HTTP アクションの例](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-dynamic-approval#http-action-example)を参照してください。
4. ビジネス ロジックの追加が完了したら、[保存] を選択 **します**。

### 拡張機能が機能したことを確認する

カスタム拡張機能が機能することを確認するには、次の手順に従って、アクセス パッケージへのアクセスを要求し、アクセス パッケージ ページで **要求** の詳細を表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、カスタム拡張機能が配置されているカタログの少なくとも[カタログ所有者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#entitlement-management-roles)としてサインインします。

    Tip

    このタスクを完了できるその他の最小限の特権ロールには、Access パッケージ マネージャー、Access パッケージ割り当てマネージャー、ID ガバナンス管理者が含まれます。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、要求を表示するアクセス パッケージを開きます。
4. **[要求]** を選択します。
5. [要求] ページで、詳細を表示する要求を選択し、アクセス パッケージが正常に配信されたことを確認します。 [Image: アクセス パッケージの要求の詳細を表示します。]

### HTTP アクションの例

HTTP 本文に配置できるアクションの次の例は、プライマリ承認者を識別するロジック アプリです。 指示された箇所で、このコードに[ご利用の変数を渡す必要があります](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-create-variables-store-values?tabs=consumption):

```
{
  "data": {
    "@@odata.type": "microsoft.graph.assignmentRequestApprovalStageCallbackData",
    "approvalStage": {
      "durationBeforeAutomaticDenial": "P2D",
      "escalationApprovers": [],
      "fallbackEscalationApprovers": [],
      "fallbackPrimaryApprovers": [],
      "isApproverJustificationRequired": false,
      "isEscalationEnabled": false,
      "primaryApprovers": [
        {
          "@@odata.type": "#microsoft.graph.singleUser",
          "description": "This is the primary approver for the access package requested by the user.",
          "id": "<Dynamically assigned variable>",
          "isBackup": false
        }
      ]
    },
    "customExtensionStageInstanceDetail": "A approval stage from Logic Apps",
    "customExtensionStageInstanceId": "@{triggerBody()?['CustomExtensionStageInstanceId']}",
    "stage": "assignmentRequestDeterminingApprovalRequirements"
  },
  "source": "LogicApps",
  "type": "microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestCreated"
}
```

Note

この例ではユーザー ID を使用していますが、primaryApprovers セクションと escalationApprovers セクションには、エンタイトルメント管理でサポートされている有効な [subjectSet を](https://learn.microsoft.com/ja-jp/graph/api/resources/subjectset) 含めることができます。 パブリック プレビューでは、Microsoft Graph のベータ エンドポイントに対して再開呼び出しを実行する必要があります。 ただし、再開呼び出し本文で提供される[承認ステージ](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageapprovalstage)は、[ベータ](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageapprovalstage)[規則ではなく、v1.0 規則](https://learn.microsoft.com/ja-jp/graph/api/resources/approvalstage?view=graph-rest-beta&preserve-view=true)に従う必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-external-users"} -->
## エンタイトルメント管理で外部ユーザーのアクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users
- Summary: エンタイトルメント管理で外部ユーザーのアクセスを管理するために指定できる設定について説明します。

エンタイトルメント管理では、[Microsoft Entra 企業間 (B2B)](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) を利用してアクセスを共有することで、組織外のユーザーと共同で作業できるようにします。 Microsoft Entra B2B では、外部ユーザーは自分のホーム ディレクトリで認証を行いますが、こちらのディレクトリに表示されます。 こちらのディレクトリ内のその表現により、ユーザーにこちらのリソースへのアクセスを割り当てることができます。

この記事では、外部ユーザーのアクセスを管理するために指定できる設定について説明します。

### エンタイトルメント管理の効果

[Microsoft Entra B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) 招待状を使用する場合、こちらのリソース ディレクトリに取り込んで共同作業する外部ゲスト ユーザーのメール アドレスをあらかじめ知っている必要があります。 各ユーザーを直接招待すると、小規模または短期のプロジェクトに取り組み、すべての参加者を既に把握している場合に最適です。 このプロセスは、多くのユーザーを操作する場合や、参加者が時間の経過と共に変化する場合は、管理が困難です。 たとえば、別の組織と仕事をしていて、その組織との連絡窓口が一本化されていたとしても、時間が経てば、その組織からさらに多くのユーザーもアクセスを必要とするようになるでしょう。

エンタイトルメント管理を使用すれば、指定した組織のユーザーがアクセス パッケージを自分で要求できるようにするポリシーを定義できます。 そのポリシーには、承認が必要かどうか、アクセス レビューが必要かどうか、およびそのアクセスの有効期限が含まれます。 ほとんどの場合、どのユーザーがディレクトリに取り込まれるかを適切に監視するために、承認を要求する必要があります。 承認が必要な場合は、主な外部組織パートナーに対して、その外部組織から 1 人以上のユーザーをディレクトリに招待し、スポンサーとして指定して、そのスポンサーが承認者となるように構成することを検討する必要があります。これらのユーザーは、自分の組織のどの外部ユーザーがアクセスを必要とするか、知っている可能性が高いからです。 アクセス パッケージを構成したら、外部組織の連絡先担当者 (スポンサー) に送信できるように、アクセス パッケージの要求リンクを取得します。 その連絡先は外部組織の他のユーザーと共有することができるほか、それらのユーザーがこのリンクを使用してアクセス パッケージを要求できます。 その組織に属する、ディレクトリに招待済みのユーザーもそのリンクを使用できます。

エンタイトルメント管理を使用して、独自の Microsoft Entra ディレクトリを持たない組織からユーザーを取り込むこともできます。 そのドメイン用のフェデレーション ID プロバイダーを構成するか、メールベースの認証を使用することができます。 Microsoft アカウントを持つユーザーを含め、ソーシャル ID プロバイダーからユーザーを取り込むこともできます。

一般的に、要求が承認されると、エンタイトルメント管理によって必要なアクセス権がユーザーにプロビジョニングされます。 ユーザーがまだディレクトリに参加していない場合は、エンタイトルメント管理によって先にそのユーザーが招待されます。 ユーザーが招待されると、Microsoft Entra ID によってそれらのユーザーの B2B ゲスト アカウントが自動的に作成されますが、ユーザーにメールは送信されません。 管理者が、他組織のドメインへの招待を許可またはブロックする [B2B 許可/ブロックリスト](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)を設定して、共同作業を許可する組織を制限していた可能性があります。 ユーザーのドメインがそれらのリストによって許可されていない場合、それらのユーザーは招待されず、リストが更新されるまでアクセス権を割り当てることはできません。

外部ユーザーのアクセスを恒久的にしたくない場合、180 日などの有効期限をポリシーに指定します。 180 日経ってもアクセス権が延長されない場合、エンタイトルメント管理ではそのアクセス パッケージに関連付けられているすべてのアクセス権が削除されます。 既定では、エンタイトルメント管理によって招待されたユーザーに他のアクセス パッケージが割り当てられていない場合、最後の割り当てを失った時点で、そのゲスト アカウントは 30 日間サインインからブロックされ、その後削除されます。 これにより、不要なアカウントの拡散を防ぎます。 以下のセクションで説明するように、これらの設定は構成可能です。

### 外部ユーザーのアクセスのしくみ

次の図と手順では、アクセス パッケージへのアクセスを外部ユーザーに許可する方法の概要を説明します。

[Image: 外部ユーザーのライフサイクルを示す図]

1. 共同作業する Microsoft Entra ディレクトリまたはドメインに対して、[接続された組織を追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)します。 ソーシャル ID プロバイダーに接続された組織を構成することもできます。
2. カタログ内でアクセス パッケージを含めるためのカタログ設定 **[外部ユーザーに対して有効]** が **[はい]** であることをチェックします。
3. ディレクトリ内にない ID のポリシーを含むアクセス パッケージ [をディレクトリに](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#allow-users-service-principals-and-agent-identities-in-your-directory-to-request-the-access-package) 作成し、要求できる接続された組織、承認者、ライフサイクルの設定を指定します。 ポリシーで "特定の接続された組織" オプションまたは "すべての接続された組織" オプションを選択した場合は、以前に構成されたことのある組織のユーザーのみが要求を行えます。 ポリシーで "すべてのユーザー" オプションを選択した場合、まだディレクトリの一員でもなく、接続された組織のどれかの一員でもないユーザーも含め、すべてのユーザーが要求を行えます。
4. [アクセス パッケージの非表示設定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit#change-the-hidden-setting)をチェックして、アクセス パッケージが非表示になっていることを確認します。 非表示になっていない場合、そのアクセス パッケージのポリシー設定によって許可されているユーザーはすべて、テナントのマイ アクセス ポータルでこのアクセス パッケージを参照できます。
5. 外部組織の連絡先に[マイ アクセス ポータルのリンク](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)を送信し、アクセス パッケージを要求するためにユーザーと共有できるようにします。
6. 外部ユーザー (この例では**要求者 A**) は、マイ アクセス ポータルのリンクを使用して、アクセス パッケージへの[アクセスを要求](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access)します。 マイ アクセス ポータルでは、ユーザーが接続された組織の一員としてサインインする必要があります。 ユーザーのサインイン方法は、接続された組織と外部ユーザーの設定で定義されているディレクトリまたはドメインの認証の種類によって異なります。
7. 承認者が[要求を承認します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve) (ポリシーが承認を要求すると仮定)。
8. 要求は[配信中状態](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process)になります。
9. B2B 招待プロセスを使用して、ゲスト ユーザー アカウントがディレクトリに作成されます (この例では**要求者 A (ゲスト)** )。 [許可リストまたはブロックリスト](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)が定義されている場合、リストの設定が適用されます。
10. ゲスト ユーザーに、アクセス パッケージ内のすべてのリソースへのアクセスが割り当てられます。 Microsoft Entra ID および他の Microsoft Online Services や接続された SaaS アプリケーションに対して変更が行われるまで、しばらく時間がかかることがあります。 詳細については、「[変更が適用されるタイミング](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#when-changes-are-applied)」を参照してください。
11. 外部ユーザーは、アクセスが[配信された](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process)ことを示すメールを受信します。
12. 外部ユーザーは、メールのリンクを選択するか、ディレクトリ リソースのいずれかに直接アクセスを試みて招待プロセスを完了することにより、リソースにアクセスできます。
13. ポリシーの設定に有効期限が設定されている場合は、後に外部ユーザーに対するアクセス パッケージの割り当てが期限切れになると、そのアクセス パッケージからの外部ユーザーのアクセス権限が削除されます。
14. 外部ユーザーの設定のライフサイクルによっては、外部ユーザーにアクセス パッケージの割り当てがなくなった場合、外部ユーザーはサインインをブロックされ、外部ユーザー アカウントはディレクトリから削除されます。

### 外部ユーザーの設定

組織外のユーザーがアクセス パッケージを要求し、それらのアクセス パッケージ内のリソースに確実にアクセスできるようにするには、適切に構成されていることを確認しなければならない設定がいくつかあります。

#### 外部ユーザーに対してカタログを有効にする

- 既定では、[新しいカタログ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)を作成すると、外部ユーザーがカタログ内のアクセス パッケージを要求できるようになります。 **[外部ユーザーに有効]** が **[はい]** に設定されていることを確認してください。

    [Image: カタログの設定を編集する]

    自分が管理者またはカタログ所有者である場合は、Microsoft Entra 管理センターのカタログ一覧内で、**[外部ユーザーに有効]** のフィルター設定を **[はい]** に変更することで、外部ユーザーに対して現在有効になっているカタログの一覧を表示できます。 そのフィルター処理されたビューに表示されるカタログのどれかが 0 以外のアクセス パッケージ数を持つ場合、それらのアクセス パッケージには、外部ユーザーが要求を行うことを許可する[ディレクトリに含まれないユーザー用](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-not-in-your-directory)のポリシーが含まれている可能性があります。

#### Microsoft Entra B2B の外部コラボレーション設定を構成する

- ゲストが他のゲストをディレクトリに招待できるようにすることは、エンタイトルメント管理の外部でゲストの招待が発生する可能性があることを意味します。 **[ゲストは招待ができる]** を **[いいえ]** に設定して、適切に管理された招待のみを許可することをお勧めします。
- 以前に B2B 許可リストを使用していた場合は、そのリストを削除するか、エンタイトルメント管理を使用してパートナーにする必要があるすべての組織のすべてのドメインがリストに追加されていることを確認する必要があります。 または、B2B ブロックリストを使用している場合は、パートナーにする必要があるすべての組織のすべてのドメインがリストに追加されていることを確認する必要があります。
- **すべてのユーザー** (すべての接続されている組織と新しい外部ユーザー) にエンタイトルメント管理ポリシーを作成し、ユーザーがディレクトリ内の接続されている組織に属していない場合は、パッケージを要求するときに、接続されている組織が自動的に作成されます。 ただし、お使いの B2B の[許可またはブロックリスト](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)の設定が優先されます。 したがって、許可リストを使用していた場合は、それを削除して、**すべてのユーザー**がアクセスを要求できるようにし、ブロックリストを使用している場合は、ブロックリストからすべての認可済みドメインを除外することをお勧めします。
- **すべてのユーザー** (すべての接続されている組織とすべての新しい外部ユーザーを含む) のエンタイトルメント管理ポリシーを作成する場合は、まず、ディレクトリに対してメールのワンタイム パスコード認証を有効にする必要があります。 詳細については、「[電子メール ワンタイム パスコード認証](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)」を参照してください。
- Microsoft Entra B2B の外部コラボレーション設定の詳細については、「[外部コラボレーションの設定を構成する](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)」を参照してください。

    [Image: Microsoft Entra の外部コラボレーション設定]

#### テナント間のアクセス設定を確認する

- 受信 B2B コラボレーションのクロステナント アクセス設定で、アクセスの要求と割り当てを許可していることを確認します。 現在または将来の接続されている組織の一部であるテナントが設定で許可されていること、およびそれらのテナントのユーザーが招待をブロックされていないことを確認する必要があります。 さらに、これらのユーザーが、コラボレーション シナリオを有効にするアプリケーションに対して認証できるように、テナント間アクセス設定によって許可されていることを確認します。 詳しくは、「[テナント間アクセス設定を構成する](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)」をご覧ください。
- Microsoft Entra テナント用に接続された組織を別の Microsoft クラウドから作成する場合は、テナント間アクセス設定も適切に構成する必要があります。 詳細については、「 [Microsoft クラウド設定の構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-cloud-settings)」を参照してください。

#### 条件付きアクセス ポリシーを確認する

- ゲスト ユーザーに影響を与える条件付きアクセス ポリシーからエンタイトルメント管理アプリを除外してください。 そうしないと、条件付きアクセス ポリシーによって、MyAccess へのアクセスやディレクトリへのサインインがブロックされる可能性があります。 たとえば、ゲストに登録済みのデバイスがなく、既知の場所にも登録されておらず、多要素認証 (MFA) に再登録したくない場合、条件付きアクセス ポリシーにこれらの要件を追加すると、ゲストのエンタイトルメント管理の使用がブロックされます。 詳細については、「[Microsoft Entra 条件付きアクセスの条件とは](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-conditions)」を参照してください。
- 条件付きアクセスがエンタイトルメント管理アプリを除外するだけでなく、すべてのクラウド アプリケーションをブロックしている場合は、 *要求承認読み取りプラットフォーム* も条件付きアクセス ポリシーで除外されていることを確認します。 まず、自分に必要なロール (条件付きアクセス管理者、アプリケーション管理者、属性割り当て管理者、および属性定義管理者) が割り当てられていることを確認します。 次に、適切な名前と値を使用してカスタム セキュリティ属性を作成します。 エンタープライズ アプリケーションで [要求承認読み取りプラットフォーム] のサービス プリンシパルを見つけ、選択した値が設定されたカスタム属性をこのアプリケーションに割り当てます。 条件付きアクセス ポリシーで、 *要求承認読み取りプラットフォーム*に割り当てられたカスタム属性の名前と値に基づいて、選択したアプリケーションを除外するフィルターを適用します。 条件付きアクセス ポリシーでのアプリケーションのフィルター処理の詳細については、「[条件付きアクセス: アプリケーションのフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-filter-for-applications)」を参照してください。

    [Image: アプリの除外オプションのスクリーンショット。]

    [Image: クラウド アプリを除外する選択のスクリーンショット。]

    [Image: ゲスト アプリの除外の選択のスクリーンショット。]

注

エンタイトルメント管理アプリには、MyAccess のエンタイトルメント管理側、Microsoft Entra 管理センターのエンタイトルメント管理側、MS グラフのエンタイトルメント管理部分が含まれます。 後者の 2 つではアクセスに追加のアクセス許可が必要なため、明示的なアクセス許可が指定されていない限り、ゲストはアクセスできません。

#### SharePoint Online の外部共有設定を確認する

- 外部ユーザーのアクセス パッケージに SharePoint Online サイトを含めるには、組織レベルの外部共有設定が **[すべてのユーザー]** (ユーザーがサインインを必要としない)、または **[新規および既存のゲスト]** (ゲストがサインインするか、確認コードを入力する必要がある) に設定されていることを確認してください。 詳細については、「[外部共有を有効または無効にする](https://learn.microsoft.com/ja-jp/sharepoint/turn-external-sharing-on-or-off#change-the-organization-level-external-sharing-setting)」を参照してください。
- エンタイトルメント管理の外部で外部共有を制限するには、外部共有設定を **[既存のゲスト]** に設定します。 その後は、エンタイトルメント管理を通じて招待された新しいユーザーのみが、これらのサイトへのアクセス権を獲得することができます。 詳細については、「[外部共有を有効または無効にする](https://learn.microsoft.com/ja-jp/sharepoint/turn-external-sharing-on-or-off#change-the-organization-level-external-sharing-setting)」を参照してください。
- サイトレベルの設定で、ゲスト アクセスが有効になっていることを確認します (前述と同じオプションを選択します)。 詳細については、「[サイトの外部共有を有効または無効にする](https://learn.microsoft.com/ja-jp/sharepoint/change-external-sharing-site)」を参照してください。

#### Microsoft 365 グループの共有設定を確認する

- 外部ユーザーのアクセス パッケージに Microsoft 365 グループを含めるには、 **[ユーザーが組織に新しいゲストを追加できるようにします]** が **[オン]** に設定されていることを確認して、ゲスト アクセスを許可します。 詳細については、「[Microsoft 365 グループへのゲスト アクセスの管理](https://learn.microsoft.com/ja-jp/microsoft-365/admin/create-groups/manage-guest-access-in-groups#manage-groups-guest-access)」を参照してください。
- Microsoft 365 グループに関連付けられている SharePoint Online サイトとリソースに外部ユーザーがアクセスできるようにするには、SharePoint Online の外部共有がオンになっていることを確認してください。 詳細については、「[外部共有を有効または無効にする](https://learn.microsoft.com/ja-jp/sharepoint/turn-external-sharing-on-or-off#change-the-organization-level-external-sharing-setting)」を参照してください。
- PowerShell のディレクトリ レベルで Microsoft 365 グループのゲスト ポリシーを設定する方法については、「[例:ディレクトリ レベルでグループのゲスト ポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-settings-cmdlets#example-configure-guest-policy-for-groups-at-the-directory-level)」を参照してください。

#### Teams の共有設定を確認する

- 外部ユーザーのアクセス パッケージに Teams を含めるには、 **[Microsoft Teams へのゲスト アクセスを許可する]** が **[オン]** に設定されていることを確認してください。 詳細については、[Microsoft Teams 管理センターでのゲスト アクセスの構成](https://learn.microsoft.com/ja-jp/microsoftteams/set-up-guests#configure-guest-access-in-the-teams-admin-center)に関する記事を参照してください。

### 外部ユーザーのライフサイクルを管理する

アクセス パッケージ要求が作成されることでディレクトリに招待された外部ユーザーが、アクセス パッケージの割り当てを失ったときに行われる処理を選択できます。 これは、ユーザーがアクセス パッケージの割り当てをすべて放棄した場合、または最後のアクセス パッケージの割り当てが期限切れになった場合に、行われる可能性があります。 既定では、アクセス パッケージの割り当てをすべて失った外部ユーザーは、ディレクトリへのサインインをブロックされます。 30 日後に、ゲスト ユーザー アカウントがディレクトリから削除されます。 外部ユーザーのサインインがブロックまたは削除されたりしないように構成したり、外部ユーザーのサインインがブロックされずに削除されるように構成したりすることもできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**詳細管理**&gt;**Control 構成**を参照します。
3. [外部ユーザーのライフサイクル **] 設定** カードで [設定の表示] を選択します。 [Image: ID ガバナンスの外部設定のスクリーンショット。]
4. [設定] ページには、最後のアクセス パッケージの割り当てが期限切れになると、アクセス パッケージを介してオンボードされた外部ユーザーに対して実行するアクションの一覧が表示されます。 これには、 **外部ユーザーの削除**、 **外部ユーザーのディレクトリへのサインインをブロックする**オプション、ディレクトリ **から外部ユーザーを削除するまでの日数**などのオプションが含まれます。 [Image: 外部設定オプションのスクリーンショット。]
5. 外部ユーザーがアクセス パッケージへの最後の割り当てを失ったら、このディレクトリ内のゲスト ユーザー アカウントを削除する場合は、[ **外部ユーザーの削除** ] ボックスをオンにします。

    注

    エンタイトルメント管理では、エンタイトルメント管理を通じて招待された、またはライフサイクル管理のためにエンタイトルメント管理に追加された外部ゲスト ユーザー アカウントのみが、そのゲスト ユーザー アカウントを[管理対象に変換する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle)ことで削除されます。 パッケージの割り当てにアクセスできなかったこのディレクトリ内のリソースにユーザーが追加された場合でも、ユーザーはこのディレクトリから削除されます。 アクセス パッケージの割り当てを受け取る前にゲストがこのディレクトリに存在していた場合、ゲストは残ります。 ただし、ゲストがアクセス パッケージの割り当てを通じて招待され、招待された後も OneDrive または SharePoint Online サイトに割り当てられた場合、それらは引き続き削除されます。 [ **外部ユーザーの削除** ] 設定を **[いいえ** ] に変更すると、後で最後のアクセス パッケージの割り当てが失われたユーザーにのみ影響します。削除がスケジュールされ、サインインがブロックされているユーザーは、元のスケジュールに従って削除されます。
6. 外部ユーザーがアクセス パッケージへの最後の割り当てを失ったら、外部ユーザーがこのディレクトリへのサインインをブロックする場合は、[ **外部ユーザーによるこのディレクトリへのサインインをブロックする** ] チェック ボックスをオンにします。

    注

    エンタイトルメント管理では、エンタイトルメント管理を通じて招待された、またはライフサイクル管理のためにエンタイトルメント管理に追加された外部ゲスト ユーザー アカウントのサインインのみが、そのゲスト ユーザー アカウントを[管理対象に変換する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle)ことでブロックされます。 パッケージの割り当てにアクセスできなかったこのディレクトリ内のリソースにユーザーが追加された場合でも、ユーザーのサインインはブロックされます。 ユーザーがこのディレクトリへのサインインをブロックされている場合、ユーザーはアクセス パッケージを再要求したり、このディレクトリに追加のアクセスを要求したりすることはできません。 後でこのアクセス パッケージまたはその他のアクセス パッケージへのアクセスを要求する必要がある場合は、サインインをブロックするように構成しないでください。
7. このディレクトリ内のゲスト ユーザー アカウントを削除する場合は、削除するまでの日数を設定できます。 アクセス パッケージの有効期限が切れると、外部ユーザーに通知されますが、アカウントが削除されても通知されません。 アクセス パッケージへの最後の割り当てが失われた直後にゲスト ユーザー アカウントを削除する場合は、 **[Number of days before removing external user from this directory](https://learn.microsoft.com/ja-jp/entra/id-governance/このディレクトリから外部ユーザーを削除するまでの日数)** を **0** に設定します。 この値を変更したときに影響を受けるのは、その後に最後のアクセス パッケージの割り当てを使用するユーザーのみです。削除がスケジュールされているユーザーは、引き続き元のスケジュールどおりに削除されます。
8. **[保存]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-global-secure-access-restrict-employee-access"} -->
## エンタイトルメント管理とグローバル セキュア アクセスを使用して、従業員のクラウド アプリへのアクセスを制限する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-global-secure-access-restrict-employee-access
- Summary: エンタイトルメント管理とグローバル セキュア アクセスを使用して、従業員のクラウド アプリへのアクセスを制限する方法について説明します。

Microsoft Entra Suite には、制限付き Web サイトにアクセスできるユーザーを管理する機能が用意されています。 Microsoft Entra Internet Access は SaaS アプリへのアクセスを保護し、エンタイトルメント管理により、組織はアクセス要求ワークフロー、アクセス割り当て、レビュー、有効期限を自動化することで、ID とアクセスライフサイクルを大規模に管理できます。

このシナリオでは、承認されていない AI アプリなどの特定の承認されていない Web サイトへのアクセスをブロックするようにグローバル セキュリティで保護されたアクセスと条件付きアクセスを設定します。一方、エンタイトルメント管理を使用して、ポリシーから除外する必要があるユーザーに管理アクセスを提供します。 このシナリオは、生成型 AI アプリケーションや、Microsoft Entra とのプロビジョニングやフェデレーションをサポートしていない他の Web アプリケーションに役立ちます。

[Image: 条件付きアクセスとグローバル セキュリティで保護されたアクセスを使用したサービス としてのソフトウェア アプリの制限を示す図のスクリーンショット。]

[Image: 条件付きアクセスとグローバルセキュリティで保護されたアクセスを使用して、管理されたソフトウェアをサービス アプリとして付与することを示す図のスクリーンショット。]

### [前提条件]

このシナリオを完了するには、Microsoft Entra テナントに次の前提条件が必要です。

- Microsoft Entra Suite、または Microsoft Entra ID ガバナンスと Microsoft Global Secure Access
- 必要なロール: 条件付きアクセス管理者、ID ガバナンス管理者、グローバル セキュリティで保護されたアクセス管理者
- グローバル セキュア アクセス クライアントをインストールできる Microsoft Entra ID 参加済みデバイス。

### 手順 1: グローバル セキュリティで保護されたアクセスを設定する

グローバル セキュリティで保護されたアクセスがまだ構成されていない場合は、まずこれを設定する必要があります。 手順通りのガイドについては、「[グローバル セキュア アクセスのスタート ガイド](https://learn.microsoft.com/ja-jp/entra/global-secure-access/quickstart-access-admin-center)」を参照してください。 次の 4 つの手順を実行します。

1. [インターネット アクセス プロファイル](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-manage-internet-access-profile)と [Microsoft トラフィック転送プロファイルを](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-manage-microsoft-profile)有効にします。
2. エンドユーザー デバイスに Global Secure Access クライアントをインストールして構成します。

### 手順 2: グローバルなセキュリティで保護されたアクセス Web コンテンツ フィルター ポリシーを作成する

この手順では、特定の Web サイトへのアクセスをブロックするグローバル セキュリティで保護されたアクセス Web コンテンツ フィルタリング ポリシーを作成します。 [グローバル セキュリティで保護されたアクセス Web コンテンツのフィルター処理を構成する方法](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-web-content-filtering)を参照してください。

1. アクセスを制限するインターネット ドメインを特定し、ブロックされているユーザーがアクセスを取得する方法のプロセスを定義します。 次のガイドでは、セキュリティ グループを使用してユーザーにアクセスを提供します。
2. グローバルセキュリティで保護されたアクセス &gt; セキュリティで保護された &gt; Web コンテンツ フィルタリング ポリシーに移動し、[ポリシーの **作成**] を選択します。
3. ポリシーの名前を選択し、アクションとして **[ブロック** ] を選択します。
4. [ポリシー ルール] タブで、[ルールの追加] を選択します。 名前を選択し、[宛先の種類] に [fqdn] を選択し、ブロックする宛先を入力します。 [追加] を選択します。
5. ポリシーを確認して作成します。

### 手順 3: グローバルセキュリティアクセスセキュリティプロファイルを作成し、フィルタリングポリシーをリンクする

1. セキュリティで保護された&gt;セキュリティ プロファイル&gt;グローバル セキュリティ アクセスに移動し、[プロファイルの**作成**] を選択します。
2. プロファイル名を選択し、[状態] を [*有効]* のままにして、[優先度] を選択します。
3. [ポリシーのリンク] タブで、[*ポリシーのリンク*] を選択し、Web コンテンツ フィルター ポリシーを選択します。

### 手順 4: 除外されたユーザーのセキュリティ グループを作成する

1. [グループ] に移動し、[ **新しいグループ**] を選択します。
2. [グループの種類 **セキュリティ**] を選択し、グループ名を入力して、メンバーシップを **割り当て済み** のままにします。
3. グループを作成します。

### 手順 5: 条件付きアクセス ポリシーを構成する

グローバル セキュリティで保護されたアクセスを設定したら、 [条件付きアクセス ポリシーを作成](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-policies) して、特定の Web サイトへのアクセスを制限する必要があります。

1. [保護] &gt; [条件付きアクセス &gt; ポリシー] を参照し、[ **新しいポリシー**] を選択します。
2. ポリシーの名前を選択します。
3. [ユーザー] で [含める] タブを選択し、[ **すべてのユーザー**] を選択します。 [除外] タブを選択し、[ **ユーザーとグループ**] を選択し、ポリシーの例外グループとして使用する手順 4 で作成したグループを選択します。
4. [ターゲット リソース] で、[ **グローバル セキュリティで保護されたアクセスを使用するすべてのインターネット リソース**] を選択します。
5. [セッション] で [ **グローバル なセキュリティで保護されたアクセスのセキュリティ プロファイルを使用**する] を選択し、手順 3 で作成したセキュリティ プロファイルの名前を選択します。
6. [ポリシーの有効化] **で [オン]** を選択するか、テスト用にレポート専用モードのままにします。
7. ポリシーを保存します。

### 手順 6: エンタイトルメント管理アクセス パッケージを作成して、制限されたリソースへの管理アクセスを提供する

シナリオの最後の手順は、手順 4 で指定したセキュリティ グループを含むアクセス パッケージを作成することです。 このアクセス パッケージに割り当てられたユーザーはこのグループに割り当てられ、確立した Web コンテンツ フィルタリング ポリシーから除外されます。

他のアクセス パッケージと同様に、パッケージを要求できるユーザー、承認する必要があるユーザー、およびそのライフサイクルを指定するルールを使用してポリシーを作成します。 詳細については、「 [エンタイトルメント管理でのアクセス パッケージの作成」を参照してください](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)。

### 手順 7: シナリオをテストする

前の手順を完了すると、シナリオをテストする準備が整います。

1. Microsoft Entra ID 参加済みデバイスで、手順 2 で制限したサイトへのアクセスを試みます。 HTTP トラフィックに対するプレーンテキスト ブラウザー エラーと HTTPS トラフィックに対する "接続リセット" ブラウザー エラーを含むすべてのブラウザーに対してブロック エクスペリエンスを受け取る必要があります。
2. エンタイトルメント管理で、手順 5 で作成したアクセス パッケージを、Microsoft Entra ID 参加済みデバイスにサインインしているユーザーに割り当てます。 これにより、手順 4 で作成したセキュリティ グループへのアクセスを提供するアクセス パッケージにユーザーが割り当てられます。 必要な承認は、割り当てが完了する前に完了する必要があります。
3. Microsoft Entra ID 参加済みデバイスで、手順 2 で制限したサイトへのアクセスを試みます。 これで、サイトにアクセスできるようになります。

注

グローバル セキュリティで保護されたアクセス ポリシーが有効になるまでに最大 60 分かかる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-group-licenses"} -->
## Microsoft Entra ID でグループベースのライセンスのライフサイクルを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-licenses
- Summary: このステップバイステップのチュートリアルでは、エンタイトルメント管理でグループベースのライセンスを管理するためのアクセス パッケージを作成する方法を説明します。

Microsoft Entra ID では、グループを使用して[アプリケーションのライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true)を管理できます。 エンタイトルメント管理を使用すると、これらのグループの管理をさらに簡単に行うことができます。

- ライセンスを必要とする許可されているユーザーのみがグループに含まれていることを確認するために、定期的なアクセス レビューを構成する。
- 他のユーザーがグループに対してメンバーシップを要求できるようにする。

このチュートリアルでは、あなたは Woodgrove Bank の IT 管理者の役割を果たします。 あなたは、組織の従業員が Office ライセンスに簡単にアクセスできるように、アクセス パッケージを作成するよう求められています。 ([Office ライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true)を管理するグループが既に存在しているはずです。) これらのグループ メンバーを毎年確認できるようにする必要があるとします。 また、新しい従業員が Office ライセンスを要求して、マネージャーの承認待ちをできるようにします。

エンタイトルメント管理を使用するには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス
- Enterprise Mobility + Security(EMS)E5

詳細については、「[License requirements ライセンスの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#license-requirements)」を参照してください。

### 手順 1: アクセス パッケージの基本を構成する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、ユーザー管理者、アクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、**[新しいアクセス パッケージ]** を選択します。
4. **[基本]** タブの **[名前]** ボックスに、「**Office ライセンス**」と入力します。 **[説明]** ボックスに、「**Office アプリケーションのライセンスへのアクセス**」と入力します。
5. **[カタログ]** の一覧で、 **[全般]** をそのままにします。

### 手順 2: アクセス パッケージのリソースを構成する

1. **[次へ: リソース ロール]** を選択して **[リソースロール]** タブに進みます。
2. このタブでは、アクセス パッケージに含めるリソースとリソース ロールを選択します。 このシナリオでは、 **[グループとチーム]** を選択し、[Office ライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true)が割り当てられているグループを検索します。
3. **[ロール]** 一覧で **[メンバー]** を選択します。

### 手順 3: アクセス パッケージの要求を構成する

1. **次へ: 要求**を選択して **[要求]** タブに進みます。

    このタブでは、要求ポリシーを作成します。 *ポリシー*により、アクセス パッケージにアクセスするための規則を定義します。 リソース ディレクトリ内のゲスト以外のユーザーがアクセス パッケージを要求することを許可するポリシーを作成します。
2. **[アクセス権を要求できるユーザー]** セクションで、 **[ディレクトリ内のユーザーの場合]** を選択し、 **[すべてのメンバー (ゲストを除く)]** を選択します。 これらの設定によって、ディレクトリのメンバーだけが Office ライセンスを要求できるようになります。
3. **[承認を要求する]** が **[はい]** に設定されていることを確認します。
4. **[要求者の理由を要求する]** は **[はい]** のままにします。
5. **[ステージの数]** は **[1]** のままにします。
6. **[承認者]** で、 **[承認者としてのマネージャー]** を選択します。 このオプションを使用すると、要求元のマネージャーが要求を承認できます。 システムでマネージャーが見つからない場合のフォールバック承認者として、別のユーザーを選択できます。
7. **[決定は何日以内に行わなければなりませんか?]** は **[14]** のままにします。
8. **[承認者からの理由が必要]** は **[はい]** のままにします。
9. **[新しい要求と割り当ての有効化]** で **[はい]** を選択して、アクセス パッケージが作成されたらすぐに新規ユーザーが要求できるようにします。

### 手順 4: アクセス パッケージの要求元情報を構成する

1. **[次へ]** を選択して、 **[Requestor information](https://learn.microsoft.com/ja-jp/entra/id-governance/要求元情報)** タブを開きます。
2. このタブでは、要求元から詳細情報を収集するために質問をすることができます。 質問は要求フォームに表示され、必須または省略可能のいずれかにできます。 このシナリオでは、アクセス パッケージの要求元情報を含めることは要求されていないため、これらのボックスを空のままにすることができます。

### 手順 5: アクセス パッケージのライフサイクルを構成する

1. **[次へ: ライフサイクル]** を選択して、 **[ライフサイクル]** タブに進みます。
2. **[有効期限]** セクションの **[アクセス パッケージ割り当ての有効期限が切れる]** で **[日数]** を選択します。
3. **[割り当てが期限切れになるまでの日数]** に「**365**」と入力します。 このボックスで、アクセス パッケージへのアクセス権を持つメンバーがいつアクセスを更新する必要があるかを指定します。
4. アクセス レビューを構成することもできます。これにより、ユーザーに引き続きアクセス パッケージへのアクセス権が必要かどうかを確認できます。 レビューは、ユーザー自身によって実行される自己レビューにすることができます。 あるいは、ユーザーのマネージャーまたは他のユーザーをレビュー担当者として設定することもできます。 詳細については、[アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)に関するページを参照してください。

    このシナリオでは、すべての従業員に Office のライセンスがまだ必要かどうかを毎年確認してもらう必要があります。

    1. **[アクセス レビューが必要]** で **[はい]** を選択します。
    2. **[開始日]** は、現在の日付のままにできます。 この日付は、アクセス レビューが開始される日付です。 アクセス レビューを作成した後で、その開始日を更新することはできません。
    3. レビューは 1 年に 1 回実行されるため、**[レビュー頻度]** には **[毎年]** を選択します。 **[レビュー頻度]** ボックスでは、アクセス レビューを実行する頻度を決定します。
    4. **[期間 (日数)]** を指定します。 期間のボックスには、各アクセス レビュー系列が実行される日数を指定します。
    5. **[レビュー担当者]** で **[マネージャー]** を選択します。

### 手順 6: アクセス パッケージを確認して作成する

1. **[次へ: 確認と作成]** を選択して、 **[確認と作成]** タブに進みます。

    このタブでは、アクセス パッケージを作成する前にその構成を確認できます。 問題が発生した場合は、タブを使用してプロセス内の特定のポイントに移動し、編集することができます。
2. 構成に問題がなければ、 **[作成]** を選択します。 しばらくすると、アクセス パッケージが作成されたことを示す通知が表示されます。
3. アクセス パッケージが作成されると、パッケージの **[概要]** ページが表示されます。 ここで**マイ アクセス ポータルのリンク**を確認できます。 リンクをコピーしてチームと共有すると、チーム メンバーはアクセス パッケージに Office のライセンスが割り当てられるように要求できます。

### 手順 7: リソースをクリーンアップする

この手順では、Office ライセンス アクセス パッケージを削除します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、アクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **Office ライセンス** アクセス パッケージを開きます。
4. **[リソース ロール]** を選択します。
5. アクセス パッケージに追加したグループを選択します。 詳細ウィンドウで、 **[Remove resource role](リソース ロールの削除)** を選択します。 表示されるメッセージ ボックスで、 **[はい]** を選択します。
6. アクセス パッケージの一覧を開きます。
7. **Office ライセンス**について、省略記号ボタン (...) を選択して、 **[削除]** を選択します。 表示されるメッセージ ボックスで、 **[はい]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-group-writeback"} -->
## エンタイトルメント管理内でのグループ書き戻しを設定する - Microsoft Entra ID - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback
- Summary: エンタイトルメント管理でグループ書き戻しを設定する方法について説明します。

この記事では、エンタイトルメント管理でのグループ書き戻しを設定する方法について説明します。 グループ ライトバックは、Microsoft Entra Cloud Sync を使用して、クラウド グループをオンプレミスの Active Directory インスタンスに書き戻す機能です。

### エンタイトルメント管理でグループの書き戻しを設定する

アクセス パッケージで Microsoft 365 グループのグループの書き戻しを設定するには、次の前提条件を完了する必要があります。

- Microsoft Entra グループの書き戻しを設定します。
- Microsoft Entra Cloud Sync 構成でグループ ライトバックをセットアップするために使用される組織単位 (OU)。
- Microsoft Entra Cloud Sync の [グループ ライトバック有効化手順](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory) を完了します。

グループ ライトバックを使用して、アクセス パッケージの一部であるセキュリティ グループをオンプレミスの Active Directory に同期できるようになりました。 グループを同期するには、次の手順に従います。

1. Microsoft Entra セキュリティ グループを作成します。
2. そのグループをオンプレミスの Active Directory に書き戻されるように設定します。 手順については、[Microsoft Entra 管理センターのグループの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)を参照してください。
3. そのグループをリソース ロールとしてアクセス パッケージに追加します。 ガイダンスについては、[新しいアクセス パッケージの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#select-resource-roles)に関するページを参照してください。
4. Active Directory ユーザーとコンピューターを起動し、作成された新しい AD グループが AD ドメインに作成されるまで待ちます。 存在する場合は、新しい AD グループの識別名、ドメイン、アカウント名、SID を記録します。
5. [「Microsoft Entra ID ガバナンスを使用したオンプレミス Active Directory ベースのアプリ (Kerberos) の管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)」の説明に従って、アプリケーションを更新するか、既存のグループのメンバーとしてグループを追加して、新しいグループを使用するようにアプリケーションを構成します。
6. アクセス パッケージに ID を割り当てます。 ユーザーを直接割り当てる手順については、[アクセス パッケージの割り当ての表示、追加、削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)に関するページを参照してください。
7. アクセス パッケージに ID を割り当てた後、Microsoft Entra Cloud Sync サイクルが完了したら、ユーザーがオンプレミス グループのメンバーになっていることを確認します。

    1. オンプレミス OU 内のグループのメンバー プロパティを表示するか、または
    2. ユーザー オブジェクトの [メンバーの所属先] を確認します。

    注

    Microsoft Entra Cloud Sync の既定の同期サイクル スケジュールは 30 分ごとです。 次のサイクルが実行されるまで待って結果をオンプレミスで確認するか、または結果をより早く確認するために同期サイクルの手動での実行を選択することが必要になる場合があります。
8. AD ドメインの監視では、プロビジョニング エージェントを実行する gMSA アカウントのみに、新しい AD グループのメンバーシップを変更する承認を付与します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-logic-apps-integration"} -->
## エンタイトルメント管理でカスタム拡張機能を使用して Logic Apps をトリガーする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration
- Summary: エンタイトルメント管理でカスタム ロジック アプリ ワークフローを構成して使用する方法について説明します。

[Azure Logic Apps](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview)を使用して、カスタム ワークフローを自動化し、アプリとサービスを 1 か所で接続できます。 ユーザーは、Logic Apps をエンタイトルメント管理と統合し、コアのエンタイトルメント管理のユース ケースを超えてガバナンス ワークフローを広げることができます。

これらの Logic Apps は、エンタイトルメント管理のユース ケース (アクセス パッケージが許可または要求されたときなど) に従って実行されるようにトリガーできます。 たとえば、管理者は、ユーザーがアクセス パッケージを要求したときに、サード パーティの SAAS アプリ (Salesforce など) の特定の特性を割り当てるか、カスタム電子メールを送信するロジック アプリがトリガーされるように、カスタム ロジック アプリを作成してエンタイトルメント管理にリンクすることができます。

Logic Apps と統合できるエンタイトルメント管理のユース ケースには次のステージがあります。 これらのステージは、カスタム拡張機能ロジック アプリを起動できるアクセス パッケージに関連付けられているトリガーです。

- アクセス パッケージの要求が作成されたとき
- アクセス パッケージの要求が承認されたとき
- アクセス パッケージの割り当てが許可されたとき
- アクセス パッケージの割り当てが削除されたとき
- アクセス パッケージの割り当ての有効期限が自動的に切れる 14 日前
- アクセス パッケージの割り当ての有効期限が自動的に切れる 1 日前

Logic Apps へのこれらのトリガーは、**[ルール]** というアクセス パッケージ ポリシー内のタブで制御します。 また、[カタログ] ページの **[カスタム拡張機能]** タブには、特定のカタログに対して追加されたすべての Logic Apps の拡張機能が表示されます。 この記事では、エンタイトルメント管理でロジック アプリを作成してカタログに追加し、パッケージにアクセスする方法について説明します。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイートライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### エンタイトルメント管理で使用するロジック アプリ ワークフローを作成して、カタログに追加する

1. 少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とリソース グループ所有者があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. カスタム拡張機能を追加するカタログを選択し、左側のメニューで **[Custom Extensions] (カスタム拡張機能)** を選択します。
4. ヘッダーのナビゲーション バーで、 **[カスタム拡張機能の追加]** を選択します。
5. **[基本]** タブで、カスタム拡張機能の名前 (リンクするロジック アプリの名前) とワークフローの説明を入力します。 これらのフィールドは、カタログの **[カスタム拡張機能]** タブに表示されます。

    [Image: カスタム拡張機能を作成するためのペイン]
6. **[拡張機能の種類]** タブでは、カスタム拡張機能を使用できるアクセス パッケージ ポリシーの種類を定義します。 "**要求ワークフロー**" の種類では、要求されたアクセス パッケージが作成されたとき、要求が承認されたとき、割り当てが許可されたとき、割り当てが削除されたときというポリシー ステージがサポートされます。 この種類では、[\[起動して待機\]](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes) 機能もサポートされます。
7. 有効期限前のワークフローでは、アクセス パッケージの割り当ての有効期限が切れるまで 14 日、アクセス パッケージの割り当ての有効期限が切れまで 1 日というポリシー ステージがサポートされます。 この拡張機能の種類では、[起動して待機] はサポートされていません。

    [Image: [起動して待機] の構成オプションのスクリーンショット。]
8. **[拡張機能の構成]** タブでは、拡張機能に [起動して続行] または [起動して待機] の動作があるかどうかを判断できます。 [起動して続行] では、アクセス パッケージのリンクされたポリシー アクション (要求など) によって、カスタム拡張機能にアタッチされているロジック アプリがトリガーされます。 ロジック アプリがトリガーされると、アクセス パッケージに関連付けられているエンタイトルメント管理プロセスが続行されます。 "起動して待機" の場合は、拡張機能にリンクされたロジック アプリがタスクを完了し、管理者が再開アクションを送信してプロセスを続行するまで、関連付けられているアクセス パッケージアクションを一時停止します。 定義された待機期間内に応答が返されない場合、このプロセスは失敗と見なされます。 このプロセスについては、「[エンタイトルメント管理プロセスを一時停止するカスタム拡張機能の構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes)」の個別のセクションで詳しく説明します。
9. **[詳細]** タブで、既存の従量課金プランのロジック アプリを使用するかどうかを選択します。 [新しいロジック アプリの作成] フィールドで [はい] を選択すると (既定値)、このカスタム拡張機能に既にリンクされている新しい空の従量課金プランのロジック アプリが作成されます。 いずれの場合も、次の情報を指定する必要があります。

    1. Azure サブスクリプション。
    2. 新しいロジック アプリを作成する場合は、ロジック アプリのリソース作成アクセス許可を持つリソース グループ。
    3. その設定を使用している場合は、[ロジック アプリの作成] を選択します。

        [Image: ロジック アプリ詳細選択の作成のスクリーンショット。]

    注

    このモーダルウィンドウで新しいロジック アプリを作成すると、"/subscriptions/{SubscriptionId}/resourceGroups/{RG Name}/providers/Microsoft.Logic/workflows/{Logicapp Name}" の文字数は150文字を超えてはなりません。
10. **[確認と作成]** では、カスタム拡張機能の概要をレビューし、ロジック アプリのコールアウトの詳細が正しいことを確認してください。 **[作成]** を選択します。
11. リンクされたロジック アプリに対するこのカスタム拡張機能が、[カタログ] の下の [カスタム拡張機能] タブに表示されるようになります。 アクセス パッケージ ポリシーでは、このカスタム拡張機能を呼び出すことが可能です。

### カタログの既存のカスタム拡張機能を表示および編集する

1. 少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)として、前述したように、カタログ内の [カスタム拡張機能] タブに移動します。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者があります。
2. ここでは、作成したすべてのカスタム拡張機能のほか、関連付けられているロジック アプリと、カスタム拡張機能の種類に関する情報を表示できます。 [Image: カスタム拡張機能の一覧のスクリーンショット。]
3. ロジック アプリ名と共に、[種類] 列には、カスタム拡張機能が新しい V2 認証モデル (2023 年 3 月 17 日以降) に作成されたか、元のモデルに作成されたかが指定されます。 新しいモデルでカスタム拡張機能が作成された場合、[種類] 列は、"*割り当て要求*" または "*有効期限前*" のいずれかの構成モーダルから選択した型と一致します。 以前のカスタム拡張機能の場合、種類は "*カスタム アクセス パッケージ*" と表示されます。
4. [トークン セキュリティ] 列には、カスタム拡張機能の作成時に使用された関連付けられた認証セキュリティ フレームワークが表示されます。 新しい V2 カスタム拡張機能では、トークン セキュリティの種類として "*所有証明*" (PoP) が表示されます。 以前のカスタム拡張機能では、"標準" と表示されます。
5. 古いスタイルのカスタム拡張機能は、UI から作成できなくなりました。 既存のものを UI から新しいスタイルのカスタム拡張機能に変換できます。 [Image: 古いセキュリティ トークンを新しいセキュリティ トークンに変換するスクリーンショット。]
6. 古いカスタム拡張機能の行の末尾にある 3 つのドットを選択すると、カスタム拡張機能を新しい種類にすばやく更新できます。

    注

    カスタム拡張機能は、使用されていない場合、または 1 つの特定の拡張機能の種類 (割り当て要求ステージまたは有効期限前ステージ) のポリシー ステージ専用に使用されている場合にのみ、新しい型に変換できます。
7. カスタム拡張機能を編集することもできます。 編集すると、名前、説明、およびその他のフィールド値を更新できます。 これを実現するには、任意のカスタム拡張機能の 3 ドット ウィンドウ内で **[編集]** を選択します。
8. 古いスタイルのカスタム拡張機能は、変換されていなくても、もはや作成できなくなっている場合でも引き続き使用および編集できます。
9. 割り当て要求と有効期限前の**両方**の種類のポリシー ステージで使われているために、古いスタイルのカスタム拡張機能を新しい種類に更新できない場合、更新するには、リンクされているすべてのポリシーから削除するか、**1 つ**の種類 (割り当て要求、または有効期限前) に関連付けられたポリシー ステージにのみ使うようにする必要があります。

### アクセス パッケージのポリシーにカスタム拡張機能を追加する

1. 少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。

    ヒント

    このタスクを完了できる他の最小限の特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. 既に作成されているアクセス パッケージのリストから、カスタム拡張機能 (ロジック アプリ) を追加するアクセス パッケージを選択します。

    注

    新しいアクセス パッケージを作成する場合は、**[新しいアクセス パッケージ]** を選択します。 アクセス パッケージを作成する方法の詳細については、「[エンタイトルメント管理で新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」をご覧ください。 既存のアクセス パッケージを編集する方法の詳細については、Microsoft Entra のエンタイトルメント管理でのアクセス パッケージの要求設定の変更を参照してください。
4. [ポリシー] タブに移動し、ポリシーを選択して **[編集]** を選択します。
5. ポリシー設定で、**[Custom Extensions] (カスタム拡張機能)** タブに移動します。
6. **[ステージ]** の下のメニューで、このカスタム拡張機能 (ロジック アプリ) のトリガーとして使用するアクセス パッケージ イベントを選択します。 たとえば、ユーザーがアクセス パッケージを要求したときにカスタム拡張機能ロジック アプリのワークフローをトリガーするだけの場合は、**[要求が作成されました]** を選択します。
7. **[カスタム拡張機能]** の下のメニューで、アクセス パッケージに追加するカスタム拡張機能 (ロジック アプリ) を選択します。 選択したアクションは、*[タイミング]* フィールドで選択したイベントが発生したときに実行されます。
8. 既存のアクセス パッケージのポリシーに追加するには、**[更新]** を選択します。

    [Image: アクセス パッケージにロジック アプリを追加する]

### リンクされたロジック アプリのワークフロー定義を編集する

カスタム拡張機能にリンクされた新しく作成された Logic Apps の場合、これらの Logic Apps は空白で始まります。 リンクされたアクセス パッケージ ポリシー条件がトリガーされたときに拡張機能によってトリガーされるロジック アプリにワークフローを作成するには、ロジック アプリ デザイナーでロジック アプリ ワークフローの定義を編集する必要があります。 これを実現するには、以下の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)として、前述したように、カタログ内の [カスタム拡張機能] タブに移動します。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者があります。
2. 編集したいロジック アプリのカスタム拡張機能を選択します。
3. 関連付けられているカスタム拡張機能行の [ロジック アプリ] 列の下にある [ロジック アプリ] を選択します。 これにより、ロジック アプリ デザイナーでワークフローを編集または作成できます。

ロジック アプリ ワークフローの作成の詳細については、「[クイックスタート: マルチテナント Azure Logic Apps で消費型ワークフローの例を作成する](https://learn.microsoft.com/ja-jp/azure/logic-apps/quickstart-create-example-consumption-workflow)」を参照してください。

### エンタイトルメント管理プロセスを一時停止するカスタム拡張機能の構成

カスタム拡張機能の新しい更新は、ロジック アプリが完了し、再開要求ペイロードがエンタイトルメント管理に返送されるまで、カスタム拡張機能に関連付けられているアクセス パッケージ ポリシー プロセスを一時停止する機能です。 たとえば、ロジック アプリのカスタム拡張機能がアクセス パッケージ付与ポリシーからトリガーされ、"起動と待機" が有効になっている場合、ロジック アプリがトリガーされると、ロジック アプリが完了するまで許可プロセスは再開せず、再開要求はエンタイトルメント管理に送り返されます。

この一時停止プロセスにより、管理者はエンタイトルメント管理でアクセス ライフサイクル タスクを続行する前に、実行するワークフローを制御できます。 これに対する唯一の例外は、タイムアウトが発生した場合です。 [起動して待機] プロセスには、分数、時間数、または日数で示された最大 14 日間のタイムアウトが必要です。 "タイムアウト" 期間が経過するまでにレジュメ応答がエンタイトルメント管理に返送されない場合、エンタイトルメント管理要求のワークフロー プロセスは一時停止します。

管理者は、ロジック アプリ ワークフローが完了したら、API **再開要求** ペイロードをエンタイトルメント管理に送り返すことができる自動化されたプロセスを構成する役割を担います。 再開要求ペイロードを返送するには、グラフ API ドキュメントの指示に従います。 こちらで[再開要求](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignmentrequest-resume)に関する情報をご覧ください。

具体的には、カスタム拡張機能を呼び出すためにアクセス パッケージ ポリシーが有効になっており、要求処理で顧客からのコールバックが待機されている場合、顧客は再開アクションを開始できます。 これは、[requestStatus](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageassignmentrequest) が **WaitingForCallback** 状態の **accessPackageAssignmentRequest** オブジェクトに対して実行されます。

再開要求は、次のステージに対して返送できます。

```
microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestCreated
microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestApproved
microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestGranted
microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestRemoved
```

次のフロー図は、Logic Apps ワークフローへのエンタイトルメント管理呼び出しを示しています。[Image: ロジック アプリ ワークフローへのエンタイトルメント管理呼び出しを示す図。]

このフロー図は、次のことを示しています。

1. ユーザーは、ID サービスから呼び出しを受信できるカスタム エンドポイントを作成します
2. ID サービスはテスト呼び出しを行って、エンドポイントがID サービスによって呼び出し可能であることを確認します
3. ユーザーはGraph APIを呼び出して、アクセス パッケージにユーザーを追加するように要求します
4. ID サービスがキューに追加され、バックエンド ワークフローがトリガーされます
5. エンタイトルメント管理サービス要求処理は、要求ペイロードを使用してロジック アプリを呼び出します
6. ワークフローでは、受け入れられたコードを想定しています
7. エンタイトルメント管理サービスは、ブロックしているカスタム アクションが再開されるまで待機します
8. 顧客システムは、ID サービスに対して要求再開 API を呼び出して、要求の処理を再開します
9. ID サービスは、バックエンド ワークフローを再開するエンタイトルメント管理サービス キューに再開要求メッセージを追加します
10. エンタイトルメント管理サービスがブロックされた状態から再開されます

履歴書要求ペイロードの例としては、次のようなものがあります。

```http
POST https://graph.microsoft.com/beta/identityGovernance/entitlementManagement/accessPackageAssignmentRequests/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/resume
```

```http
Content-Type: application/json

{
  "source": "Contoso.SodCheckProcess",
  "type": "microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestCreated",
  "data": {
    "@odata.type": "microsoft.graph.accessPackageAssignmentRequestCallbackData",
    "stage": "assignmentRequestCreated",
    "customExtensionStageInstanceId": "957d0c50-466b-4840-bb5b-c92cea7141ff",
    "customExtensionStageInstanceDetail": "This user is all verified"
  }
}
```

起動と待機を使用すると、拡張機能がアクセス パッケージのステージ "要求が*作成*されました" または "*要求が承認されました*" にリンクされている場合、管理者は要求を拒否することもできます。 このような場合、ロジック アプリはエンタイトルメント管理に *"拒否"* メッセージを送信して、エンド ユーザーがアクセス パッケージを受け取る前にプロセスを終了できます。

前述のように、4 つの関連付けられたポリシー ステージを含む要求ワークフローの種類で作成されたカスタム拡張機能は、必要に応じて *[起動して待機]* で有効にすることができます。

次の呼び出しは、コールバックを待機している要求を拒否して、アクセス パッケージの割り当て要求の処理を再開する例です。 要求は、コールアウトの**assignmentRequestCreated**ステージまたは**assignmentRequestApproved**ステージでのみ拒否できます。

ヒント

Azure Logic Apps経由でアクセス パッケージの割り当て要求を再開する場合は、[asynchronous パターン](https://learn.microsoft.com/ja-jp/azure/connectors/connectors-native-http?tabs=standard#asynchronous-request-response-behavior)を無効にします。

```http
POST https://graph.microsoft.com/beta/identityGovernance/entitlementManagement/accessPackageAssignmentRequests/9e60f18c-b2a0-4887-9da8-da2e30a39d99/resume
```

```http
Content-Type: application/json

{
  "source": "Contoso.SodCheckProcess",
  "type": "microsoft.graph.accessPackageCustomExtensionStage.assignmentRequestCreated",
  "data": {
    "@odata.type": "microsoft.graph.accessPackageAssignmentRequestCallbackData",
    "stage": "AssignmentRequestCreated",
    "customExtensionStageInstanceId": "857d0c50-466b-4840-bb5b-c92cea7141ff",
    "state": "denied",
    "customExtensionStageInstanceDetail": "Potential risk user based on the SOD check"
  }
}
```

### 拡張機能エンドユーザーのエクスペリエンス

#### 承認者のエクスペリエンス

承認者は、`customExtensionStageInstanceDetail` にあるペイロードに指定された文字列を確認します。このペイロードは、[資格管理プロセスを停止するカスタム拡張機能の構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes)に示されています。 [Image: 承認者画面のスクリーンショット。]

#### 要求元のエクスペリエンス

アクセス パッケージに起動と待機の機能を持つカスタム拡張機能があり、アクセス パッケージ要求が作成されたときにロジック アプリがトリガーされると、要求元は MyAccess の要求履歴内で要求の状態を確認できます。

カスタム拡張機能ステージに応じて、次の状態更新がユーザーに表示されます。

| カスタム拡張機能ステージ | MyAccess 要求履歴で要求元に表示されるメッセージ |
| --- | --- |
| 拡張機能がプロセス中の場合 | Waiting for information before proceeding (先に進む前に情報を待機しています) |
| 拡張機能が失敗した場合 | Process expired (プロセスの有効期限が切れています) |
| 拡張機能が再開された場合 | Process continues (プロセスは続行されます) |

拡張機能が再開した後の要求元からの MyAccess 要求履歴の例を次に示します。

[Image: 要求元画面のスクリーンショット。]

### トラブルシューティングと検証

要求に関連付けられているカスタム拡張機能の場合は、関連付けられたアクセス パッケージの要求の詳細ページ内の [要求履歴の詳細] リンクから、カスタム拡張機能 (有効になっている場合は [起動して待機]) プロセスに関する詳細を確認できます。

[Image: カスタム タスク拡張機能の要求履歴のスクリーンショット。][Image: カスタム タスク拡張機能の選択詳細のスクリーンショット。]

たとえば、ここでは、要求が送信された時刻と、[起動して待機] プロセス (コールバックの待機) が開始された時刻を確認できます。 要求が承認され、ロジック アプリが実行され、再開要求が午後 12 時 15 分に返されると、エンタイトルメント管理ステージが "再開" されました。

さらに、要求の詳細内の新しい **[カスタム拡張機能インスタンス]** リンクには、要求のアクセス パッケージに関連付けられているカスタム拡張機能に関する情報が表示されます。[Image: 選択詳細リスト アイテムのスクリーンショット。]

カスタム拡張機能 ID と状態が表示されます。 この情報は、[起動して待機] コールバックが関連付けられているかどうかに基づいて変更されます。

関連付けられているロジック アプリがカスタム拡張機能により正しくトリガーされたことを確認するには、ロジック アプリのログを表示して、ロジック アプリが最後に実行された日時のタイムスタンプを確認することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-logs-and-reporting"} -->
## Azure Monitor を使用したアーカイブとレポート - エンタイトルメント管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting
- Summary: エンタイトルメント管理で、Azure Monitor を使用してログをアーカイブし、レポートを作成する方法について説明します。

Microsoft Entra ID は、エンタイトルメント管理やその他の Microsoft Entra ID ガバナンス機能の監査イベントを監査ログに 30 日間保存します。 ただし、「 [Microsoft Entra ID でレポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-reports-data-retention) データを格納する期間」で説明されている既定の保持期間よりも長い期間、監査データを Azure Storage アカウントにルーティングするか、Azure Monitor を使用して保持できます。 これで、このデータに対してブックとカスタム クエリ、レポートを使用できるようになります。

この記事では、監査ログの保持に Azure Monitor を使用する方法について説明します。 ユーザーやアプリケーション ロールの割り当てなど、Microsoft Entra オブジェクトを保持またはレポートするには、Microsoft Entra IDのデータを使用して、Azure Data Explorer (ADX) でカスタマイズされたレポートを を参照してください。

### Azure Monitor を使用するように Microsoft Entra ID を構成する

Azure Monitor ワークブックを使用する前に、Microsoft Entra ID を構成して、その監査ログのコピーを Azure Monitor に送信する必要があります。

Microsoft Entra ID 監査ログをアーカイブするには、Azure サブスクリプションに Azure Monitor が必要です。 Azure [Monitor の Microsoft Entra アクティビティ ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-log-monitoring-integration-options-considerations)で Azure Monitor を使用する場合の前提条件と推定コストの詳細を確認できます。

1. 少なくとも[セキュリティ管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)にサインインします。 Azure Monitor ワークスペースが含まれているリソース グループにアクセスできることを確認します。
2. **Entra ID**&gt;**モニタリングと健康**&gt;**Diagnostic 設定**を参照してください。
3. 監査ログをそのワークスペースに送信する設定が既にあるかどうかを確認します。
4. まだ設定がない場合は、[ **診断設定の追加]** を選択します。 [「Microsoft Entra ログを Azure Monitor ログと統合](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs)する」の手順を使用して、Microsoft Entra 監査ログを Azure Monitor ワークスペースに送信します。

    [Image: [診断設定] ウィンドウ。]
5. ログが Azure Monitor に送信されたら、 **Log Analytics ワークスペース**を選択し、Microsoft Entra 監査ログを含むワークスペースを選択します。
6. [ **使用量と推定コスト]** を選択し、[ **データ保有期間**] を選択します。 監査要件に合わせて、データを保持する日数にスライダーを変更します。

    [Image: Log Analytics ワークスペース ウィンドウ。]
7. 後ほど、ワークスペースに保持されている日付の範囲を表示するには、*アーカイブされたログの日付範囲*ブックを使用できます。

    1. **Entra ID**&gt;**Monitoring & health**&gt;**Workbooks** に移動します。
    2. **[Microsoft Entra Troubleshooting**] セクションを展開し、[**アーカイブされたログの日付範囲**] を選択します。

### アクセス パッケージのイベントを表示する

アクセス パッケージのイベントを表示するには、基になる Azure Monitor ワークスペース (詳細については、 [Azure Monitor のログ データとワークスペースへのアクセスの管理](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/manage-access#azure-rbac) に関するページを参照) と、次のいずれかのロールにアクセスできる必要があります。

- グローバル管理者
- セキュリティ管理者
- セキュリティリーダー
- レポートリーダー
- アプリケーション管理者

以下の手順でイベントを表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。 Azure Monitor ワークスペースが含まれているリソース グループにアクセスできることを確認します。
2. **Entra ID**&gt;**Monitoring & health**&gt;**Workbooks** に移動します。
3. 複数のサブスクリプションがある場合は、ワークスペースが含まれているサブスクリプションを選択します。
4. サブスクリプションを選択した後、またはサブスクリプションが 1 つしかない場合は、 *Access Package Activity* という名前のブックを選択します。
5. そのブックで、時間範囲 (不明な場合 **は [すべて** ] に変更) を選択し、その期間中にアクティビティを持っていたすべてのアクセス パッケージのドロップダウン リストからアクセス パッケージ ID を選択します。 選択した時間範囲内で発生したアクセス パッケージに関連のあるイベントが表示されます。

    [Image: アクセス パッケージ イベントを表示します。]

    各行には、時刻、アクセス パッケージ ID、操作の名前、オブジェクト ID、UPN、操作を開始したユーザーの表示名が含まれます。 この他の詳細は JSON に含まれています。
6. グローバル管理者がアプリケーション ロールに直接ユーザーを割り当てた場合など、アクセス パッケージの割り当てによってなかったアプリケーションのアプリケーション ロールの割り当てに変更があったかどうかを確認する場合は、 *アプリケーション ロールの割り当てアクティビティ*という名前のブックを選択できます。

    [Image: アプリ ロールの割り当てを表示します。]

### Microsoft Entra 管理センターを使用してカスタム Azure Monitor クエリを作成する

エンタイトルメント管理イベントを含め、Microsoft Entra 監査イベントに対する独自のクエリを作成できます。

1. Microsoft Entra 管理センターの ID で、左側のナビゲーション メニューの [監視] セクションで **[ログ** ] を選択して、新しいクエリ ページを作成します。
2. ワークスペースは、クエリ ページの左上に表示されます。 複数の Azure Monitor ワークスペースがあり、Microsoft Entra 監査イベントの格納に使用しているワークスペースが表示されない場合は、[スコープの選択] を **選択**します。 次に、適切なサブスクリプションとワークスペースを選択します。
3. 次に、クエリ テキスト領域で、文字列 "search \*" を削除し、次のクエリに置き換えます。

    ```
    AuditLogs | where Category == "EntitlementManagement"
    ```
4. 次に、[実行] を選択 **します**。

    [Image: [実行] を選択してクエリを開始します。]

このテーブルには、既定で過去 1 時間のエンタイトルメント管理の監査ログ イベントが表示されます。 [時間の範囲] 設定を変更して、古いイベントを表示することができます。 ただし、この設定を変更すると、Azure Monitor にイベントを送信するように Microsoft Entra ID が構成された後に発生したイベントのみが表示されます。

Azure Monitor で保持されている最も古い監査イベントと最新の監査イベントを知りたい場合は、次のクエリを使用します。

```
AuditLogs | where TimeGenerated > ago(3653d) | summarize OldestAuditEvent=min(TimeGenerated), NewestAuditEvent=max(TimeGenerated) by Type
```

Azure Monitor の監査イベント用に格納される列の詳細については、「Azure Monitor での [Microsoft Entra 監査ログ スキーマの解釈](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-monitoring-health)」を参照してください。

### Azure PowerShell を使用してカスタム Azure Monitor クエリを作成する

ログを Azure Monitor に送信するように Microsoft Entra ID を構成すると、PowerShell を使用してログにアクセスできます。 次に、スクリプトまたは PowerShell コマンド ラインからクエリを送信します。テナントのグローバル管理者である必要はありません。

#### ユーザーまたはサービス プリンシパルに正しいロールが割り当てられていることを確認する

Microsoft Entra ID に対して認証するユーザーまたはサービス プリンシパルが、Log Analytics ワークスペースの適切な Azure ロールに属していることを確認します。 ロール オプションは、Log Analytics 閲覧者または Log Analytics 共同作成者のいずれかです。 これらのロールの 1 つを既に使用している場合は、「 1 つの Azure サブスクリプションで Log Analytics ID を取得する」に進みます。

ロールの割り当てを設定し、クエリを作成するには、次の手順を実行します。

1. Microsoft Entra 管理センターで、 [Log Analytics ワークスペース](https://entra.microsoft.com/#blade/HubsExtension/BrowseResourceBlade/resourceType/Microsoft.OperationalInsights%2Fworkspaces)を見つけます。
2. **[アクセス制御 (IAM)]**を選択します。
3. 次に、[ **追加]** を選択してロールの割り当てを追加します。

    [Image: ロールの割り当てを追加します。]

#### Azure PowerShell モジュールをインストールする

適切なロールの割り当てを完了したら、PowerShell を起動し、次のように入力して [Azure PowerShell モジュールをインストール](https://learn.microsoft.com/ja-jp/powershell/azure/install-azure-powershell) します (まだインストールしていない場合)。

```azurepowershell
install-module -Name az -allowClobber -Scope CurrentUser
```

これで、Microsoft Entra ID に対して認証し、クエリを実行している Log Analytics ワークスペースの ID を取得する準備ができました。

#### 1 つの Azure サブスクリプションで Log Analytics ID を取得する

1 つの Azure サブスクリプションと 1 つの Log Analytics ワークスペースしかない場合は、次のように入力して Microsoft Entra ID に対して認証し、そのサブスクリプションに接続して、そのワークスペースを取得します。

```azurepowershell
Connect-AzAccount
$wks = Get-AzOperationalInsightsWorkspace
```

#### 複数の Azure サブスクリプションで Log Analytics ID を取得する

[Get-AzOperationalInsightsWorkspace](https://learn.microsoft.com/ja-jp/powershell/module/Az.OperationalInsights/Get-AzOperationalInsightsWorkspace) は、一度に 1 つのサブスクリプションで動作します。 そのため、複数の Azure サブスクリプションがある場合は、Microsoft Entra ログを含む Log Analytics ワークスペースがあるものに接続する必要があります。

次のコマンドレットを実行すると、サブスクリプションの一覧が表示されます。Log Analytics ワークスペースがあるサブスクリプションの ID を探します。

```azurepowershell
Connect-AzAccount
$subs = Get-AzSubscription
$subs | ft
```

`Connect-AzAccount –Subscription $subs[0].id` などのコマンドを使用して、そのサブスクリプションに PowerShell セッションを再認証し、関連付けることができます。 非対話型を含む PowerShell から Azure に対して認証する方法の詳細については、「 [Azure PowerShell を使用したサインイン](https://learn.microsoft.com/ja-jp/powershell/azure/authenticate-azureps)」を参照してください。

そのサブスクリプションに複数の Log Analytics ワークスペースがある場合、コマンドレット [Get-AzOperationalInsightsWorkspace](https://learn.microsoft.com/ja-jp/powershell/module/az.operationalinsights/get-azoperationalinsightsworkspace) はワークスペースの一覧を返します。 これで、Microsoft Entra ログがあるものを見つけることができます。 このコマンドレットから返される `CustomerId` フィールドは、Microsoft Entra 管理センターの Log Analytics ワークスペースの概要に表示される "ワークスペース ID" の値と同じです。

```powershell
$wks = Get-AzOperationalInsightsWorkspace
$wks | ft CustomerId, Name
```

#### Log Analytics ワークスペースにクエリを送信する

最後に、ワークスペースを特定したら、 [Invoke-AzOperationalInsightsQuery](https://learn.microsoft.com/ja-jp/powershell/module/az.operationalinsights/invoke-azoperationalinsightsquery) を使用して Kusto クエリをそのワークスペースに送信できます。 これらのクエリは [、Kusto クエリ言語](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/)で記述されます。

たとえば、次のようなクエリを送信する PowerShell コマンドレットを使用して、Log Analytics ワークスペースから監査イベント レコードの日付範囲を取得できます。

```powershell
$aQuery = "AuditLogs | where TimeGenerated > ago(3653d) | summarize OldestAuditEvent=min(TimeGenerated), NewestAuditEvent=max(TimeGenerated) by Type"
$aResponse = Invoke-AzOperationalInsightsQuery -WorkspaceId $wks[0].CustomerId -Query $aQuery
$aResponse.Results |ft
```

次のようなクエリを使用して、エンタイトルメント管理イベントを取得することもできます。

```azurepowershell
$bQuery = 'AuditLogs | where Category == "EntitlementManagement"'
$bResponse = Invoke-AzOperationalInsightsQuery -WorkspaceId $wks[0].CustomerId -Query $Query
$bResponse.Results |ft 
```

#### クエリ フィルターの使用

`TimeGenerated` フィールドを含めて、クエリのスコープを特定の時間範囲に設定できます。 たとえば、過去 90 日間に作成または更新されているエンタイトルメント管理アクセス パッケージ割り当てポリシーの監査ログ イベントを取得するには、このフィールドの他にカテゴリと操作の種類が含まれているクエリを指定できます。

```
AuditLogs | 
where TimeGenerated > ago(90d) and Category == "EntitlementManagement" and Result == "success" and (AADOperationType == "CreateEntitlementGrantPolicy" or AADOperationType == "UpdateEntitlementGrantPolicy") | 
project ActivityDateTime,OperationName, InitiatedBy, AdditionalDetails, TargetResources
```

エンタイトルメント管理などの一部のサービスの監査イベントの場合は、変更されているリソースの影響を受けるプロパティを展開し、フィルター処理することもできます。 たとえば、ユーザーに割り当てが追加されるときに承認を必要としない、作成または更新されているアクセス パッケージ割り当てポリシーの監査ログ レコードのみを表示できます。

```
AuditLogs | 
where TimeGenerated > ago(90d) and Category == "EntitlementManagement" and Result == "success" and (AADOperationType == "CreateEntitlementGrantPolicy" or AADOperationType == "UpdateEntitlementGrantPolicy") | 
mv-expand TargetResources | 
where TargetResources.type == "AccessPackageAssignmentPolicy" | 
project ActivityDateTime,OperationName,InitiatedBy,PolicyId=TargetResources.id,PolicyDisplayName=TargetResources.displayName,MP1=TargetResources.modifiedProperties | 
mv-expand MP1 | 
where (MP1.displayName == "IsApprovalRequiredForAdd" and MP1.newValue == "\"False\"") |
order by ActivityDateTime desc 
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-onboard"} -->
## エンタイトルメント管理を使用し、外部ユーザーをオンボードする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard
- Summary: 外部ユーザーを組織にオンボードするためのアプリケーションやリソースへのアクセス許可の承認を簡素化する方法について説明します。

外部ユーザーをオンボードするプロセスでは、多くの場合、ユーザーに関する情報を収集して、アクセス権を付与するかどうか、または、使用するアプリやリソースのアカウントに対して適切に設定できうる方法に関する決定をガイドすることが含まれます たとえば、外部ユーザーに特定のチームへのアクセス権を付与する前に、承認者がそのチームが自分に適しているかどうかを認識できるように、組織内でのロールを共有してもらうことができます。 従業員が特定のアプリケーションを使用しているため、従業員に対するものと同じように、外部ユーザーの場所属性を設定する必要が生じる場合があります。

以前は、企業では、外部ユーザーを設定してアクセスを付与する前に、この情報を収集するためのカスタム フォームが作成されていました。 多くの場合、これらのカスタム フォームの作成には費用がかかり、保守も困難でした。 エンタイトルメント管理機能により、承認者とアプリに必要な情報が自動入力されるようになりました。 この記事では、これらの機能を使用して、外部ユーザーを組織にオンボードするのに使用可能な方法を説明します。

### オンボーディング機能

次の機能を利用することで、エンタイトルメント管理機能を使用して、組織の外部ユーザーのオンボードを簡略化できます。

- [カスタム質問を設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard#configure-custom-questions)
- [検証済み ID](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard#verified-ids)
- [属性の指定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard#specify-attributes)

次のセクションでは、これらの機能がこの目標の達成にどのように役立つかについて説明します。

### カスタム質問を設定する

エンタイトルメント管理のアクセス パッケージのカスタム質問機能を使用すると、アクセス パッケージの作成者は、レビュー担当者が要求プロセスの一環として回答する質問を設定することができます。 これらの質問は、外部ユーザーが特定のアクセス パッケージへのアクセスを要求するビジネス上の正当な理由などの、各要求で回答が異なる可能性がある場合に役立ちます。 これらは要求オブジェクトに保持されますが、MS Graph を使用して要求オブジェクトに対してクエリを実行するアプリケーションでのみ使用できます。 この機能により、レビュー担当者はリソースへの要求を迅速に承認または拒否することができます。

[Image: アクセス パッケージに要求者情報の質問を設定する様子を示すスクリーンショット。]

この機能では、自由形式のテキストや多肢選択式など、さまざまな種類の質問をサポートしており、さまざまなロケールの外部ユーザー向けにローカライズできます。

このプロセスのステップ バイ ステップ ガイドについては、「[要求者情報をアクセス パッケージに追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-the-initial-policy)。

### 検証済み ID

カスタム質問機能を使用すると、要求者はアクセス パッケージの要求プロセス中に質問に回答できますが、外部ユーザーがアクセス パッケージ内のアプリにアクセスできるようにする前に、追加のセキュリティ レイヤが必要になる場合があります。 確認済 ID 機能を使用すると、信頼できる発行者からの資格情報を含む検証済み ID の提示を要求できます。 この機能を使用すると、承認者は、ユーザーがアクセス パッケージ要求内で資格情報を提示したときに、外部ユーザーの検証可能な資格情報が検証済みであるどうかを迅速に確認できます。

[Image: Microsoft Entra 確認済み ID の発行者の選択を示すスクリーンショット。]

このプロセスのステップ バイ ステップ ガイドについては、「[エンタイトルメント管理でアクセス パッケージの検証済み ID 設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings)」を参照してください。

### 属性の指定

アプリでは、外部ユーザーが持っていない属性が必要になる場合があります。 属性の指定機能を使用すると、後で要求が完了したときに使用するために、情報を保存することができます。 たとえば、外部ユーザーの国コードを必要とするパートナー ポータル アプリケーションがあるとします。 カスタム質問に対する回答とは異なり、これらの回答は永続的であり、要求ごとに変更されることはありません。

属性の構成は、カスタム質問の構成と似ていますが、個々のアクセス パッケージではなく、カタログ内のアプリに表示されます。

[Image: ユーザー オブジェクトに保持される属性を指定する様子を示すスクリーンショット。]

アクセス パッケージに属性収集用に構成されたリソースが含まれている場合、外部ユーザーは、アクセス パッケージ自体に指定されたカスタム質問に加えて、それらの値を自動的に求められます。 これらの属性に指定された情報も承認者に提示され、要求が承認されると、要求者のユーザー オブジェクトに書き込まれます。 外部ユーザーが Teams または SharePoint Online とのみ共同作業している場合は、属性はおそらく必要ありません。

注

属性の指定機能はクラウドのみであり、オンプレミスの同期されたユーザーに属性を書き込むことができないためです。

このプロセスのステップ バイ ステップ ガイドについては、「[リソース属性をカタログ内に追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resource-attributes-in-the-catalog)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-onboard-external-user"} -->
## チュートリアル - 承認プロセスを通じて Microsoft Entra ID に外部ユーザーをオンボードする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard-external-user
- Summary: エンタイトルメント管理で承認を必要とする外部ユーザー向けのアクセス パッケージの作成方法に関するステップ バイ ステップのチュートリアル。

エンタイトルメント管理は、外部ユーザーをオンボードする手段として使用できます。 この機能を使用すると、外部ユーザーが一連のリソースへのアクセスを要求でき、その場合、ディレクトリにアクセスできるようにする前に承認を設定できます。 エンタイトルメントを通じてオンボードされた外部ユーザーについては、アクセス パッケージを使用してライフサイクルを管理できます。 最後のアクセス パッケージの有効期限が切れると、ディレクトリから削除されます。

このチュートリアルでは、あなたは WoodGrove Bank の IT 管理者として勤務しているとします。 あなたは、ご自身のビジネス グループが連携している外部組織のパートナーをオンボードするアクセス パッケージの作成を求められました。 **外部コラボレーション**と呼ばれる Teams グループにアクセスする必要があります。 組織のコラボレーションには、内部スポンサーによる承認が必要です。 また、パートナーのアクセス権を 60 日後に期限切れにする必要があるということも知らされています。 エンタイトルメント管理を使用するには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

詳細については、「 [ライセンス要件](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#license-requirements)」を参照してください。

### 手順 1: 基本情報を構成する

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、ユーザー管理者、アクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. アクセス パッケージを選ぶときに、"アクセスが拒否されました" と表示される場合は、Microsoft Entra ID P2 または Microsoft Entra ID Governance ライセンスがディレクトリに存在することを確認します。
4. [ **新しいアクセス パッケージ**] を選択します。
5. [ **基本** ] タブで、 **外部ユーザー パッケージ** の名前と、 **承認待ちの外部ユーザーの Access** の説明を入力します。
6. **[カタログ**] ドロップダウン リストは [**全般**] のままにしておくことができます。

### 手順 2: リソースを構成する

1. [ **次へ** ] を選択して、[ **リソース ロール** ] タブを開きます。

    このタブでは、アクセス パッケージに含めるリソースとリソース ロールを選択します。
2. **[グループとチーム**] を選択し、グループ**の外部コラボレーション**を検索します。

### 手順 3: 要求を構成する

1. [ **次へ** ] を選択して [要求] タブ **を** 開きます。

    このタブでは、要求ポリシーを作成します。 *ポリシー*は、アクセス パッケージにアクセスするための規則またはガードレールを定義します。 リソース ディレクトリ内の特定のユーザーがこのアクセス パッケージを要求することを許可するポリシーを作成します。
2. [ **アクセスを要求できるユーザー** ] セクションで、[ **ディレクトリにないユーザー** の場合] を選択し、[ **すべてのユーザー (すべての接続された組織と新しい外部ユーザー)]** を選択します。
3. ディレクトリにまだいないユーザーは、このアクセス パッケージの要求を表示して送信できるため、[**承認を要求**する] 設定には **[はい**] が必須です。
4. 次の設定を使用すると、外部ユーザーに対する承認の動作を構成できます。
5. **要求者の理由を要求する**場合は、[**はい**] のままにします。
6. [ **ステージの数** ] では、これは **1 のままにしておきます**。
7. 承認者シナリオでは、[ **内部スポンサー**] を選択します。 このオプションは、あなたが関わっている特定の組織のためにスポンサーを提供できるように構成された、接続された[組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)から提供されています。 これにより、ご自身の組織内から接続された組織で指定されたユーザーを承認者として設定できます。
8. **決定は何日以内に行う必要がありますか?** これを **14** のままにします。
9. [ **承認者の正当な理由を要求する** ] の場合は、[ **はい**] のままにします。
10. [ **新しい要求と割り当てを有効にする** ] を **[はい** ] に設定すると、このアクセス パッケージが作成されたらすぐに要求できるようになります。

### 手順 4: 要求者情報を構成する

1. [ **次へ** ] を選択して [ **リクエスタ情報** ] タブを開く
2. この画面では、追加の情報を要求元から収集するために、さらに質問をすることができます。 これらの質問は要求フォームに表示され、必須または省略可能に設定できます。 ここでは、これらは空のままでかまいません。

### 手順 5: ライフサイクルを構成する

1. [ **次へ** ] を選択して [ **ライフサイクル** ] タブを開く
2. [ **有効期限** ] セクションで、[ **アクセス パッケージの割り当ての有効期限]** を [日数] に設定 **します**。
3. **割り当ての有効期限**を **60** 日に設定します。 このフィールドでは、ゲスト ユーザーがいつアクセス権を更新する必要があるかを決定します。
4. ゲストがまだアクセス パッケージ **に** アクセスする必要があるかどうかを定期的にチェックできるアクセス レビューを構成することもできます。 レビューを自己レビューにすることも、このタスクに特定のレビューを設定することもできます。 詳細については、「 [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)」を参照してください。

### 手順 6: アクセス パッケージを確認して作成する

1. [ **次へ** ] を選択して、[ **確認と作成** ] タブを開きます。
2. この画面では、アクセス パッケージを作成する前にその構成を確認できます。 問題がある場合は、これらのタブを使用して作成エクスペリエンスの特定のポイントに移動し、編集を行います。
3. 選択内容に問題がなければ、[ **作成**] を選択します。 しばらくすると、アクセス パッケージが正常に作成されたという通知が表示されます。
4. 作成すると、アクセス パッケージの **[概要** ] ページに移動します。 **マイ アクセス ポータルのリンク**を見つけて、ここで値をコピーできます。 このリンクを共有された外部ユーザーはこのパッケージを要求できるようになり、コラボレーションを開始できます。

### 手順 7: リソースをクリーンアップする

この手順では、 **外部ユーザー パッケージ** アクセス パッケージを削除できます。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、アクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **外部ユーザー パッケージ** アクセス パッケージを開きます。
4. **[リソース ロール] を選択します**。
5. このアクセス パッケージに追加した **外部コラボレーション** グループを選択し、[ **詳細** ] ウィンドウで [ **リソース ロールの削除**] を選択します。 表示されるメッセージで、[ **はい**] を選択します。
6. アクセス パッケージの一覧を開きます。
7. **[外部ユーザー パッケージ**] で、省略記号 (...) を選択し、[**削除**] を選択します。 表示されるメッセージで、[ **はい**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-organization"} -->
## 接続されている組織をエンタイトルメント管理で管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization
- Summary: 自分の組織外のユーザーがアクセス パッケージを要求して、プロジェクトの共同作業を行うことができるようにする方法について説明します。

エンタイトルメント管理を使用すると、組織外のユーザーと共同作業できます。 特定の外部組織の多くのユーザーと頻繁に共同作業をする場合は、各外部組織の ID ソースを接続されている組織として追加できます。 接続された組織を使用すると、それらの組織のより多くのユーザーがアクセスをリクエストしやすくなります。 この記事では、接続された組織を追加して、自分の組織外のユーザーが自分のディレクトリ内のリソースを要求できるようにする方法について説明します。

### 接続された組織とは何ですか?

接続された組織とは、関係のある別の組織のことです。 その組織内のユーザーが、SharePoint Online サイトやアプリなどのリソースにアクセスできるようにするには、そのディレクトリ内にその組織のユーザーを表したものが必要です。 ほとんどの場合、その組織のユーザーは現在の Microsoft Entra ディレクトリにはまだ存在しないため、必要に応じてエンタイトルメント管理を使って、Microsoft Entra ディレクトリに参加させることができます。

アクセスを要求するすべてのユーザーに対してパスを提供し、それらの新しいユーザーが属する組織がわからない場合は、[自分のディレクトリ以外のユーザーに対するアクセス パッケージ割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-not-in-your-directory)を構成できます。 そのポリシー内で、**[すべてのユーザー (接続しているすべての組織とすべての新しい外部ユーザー)]** のオプションを選びます。 リクエストしたユーザーが承認され、かつそれらのユーザーが自分のディレクトリ内の接続されている組織に属していない場合は、接続されている組織がそれらのユーザー用に自動的に作成されます。

指定した組織の個人のみがアクセスをリクエストできるようにする場合は、まずそれらの接続されている組織を作成します。 次に、[自分のディレクトリ内以外のユーザーに対するアクセス パッケージ割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-not-in-your-directory)を構成し、**[特定の接続されている組織]** オプションを選び、作成した組織を選びます。

エンタイトルメント管理では、接続された組織を形成するユーザーを指定できる 4 つの方法があります。 次のとおりです。

- (任意の Microsoft クラウドの) 別の Microsoft Entra ディレクトリのユーザー、
- [SAML/WS-Fed ID プロバイダー (IdP) フェデレーション](https://learn.microsoft.com/ja-jp/entra/external-id/direct-federation)用に構成されている Microsoft 以外の別のディレクトリのユーザー
- Microsoft 以外の別のディレクトリ内のユーザーで、メール アドレスがすべて共通でその組織に固有の同じドメイン名を持っている、または
- *live.com* ドメインなどの Microsoft アカウントを持つユーザー (共通の組織を持たないユーザーと共同作業をするビジネス ニーズがある場合)。

たとえば、あなたは Woodgrove Bank で働いていて、2 つの外部組織と共同作業を行う必要があるとします。 両方の外部組織のユーザーに同じリソースへのアクセスを付与する必要がありますが、これら 2 つの組織の構成は異なっています。

- Contoso は Microsoft Entra ID をまだ使っていません。 Contoso ユーザーは末尾が *contoso.com* のメール アドレスを持っています。
- Graphic Design Institute は Microsoft Entra ID を使っており、少なくとも一部のユーザーは末尾が *graphicdesigninstitute.com* のユーザー プリンシパル名を持っています。

この場合は、2 つの接続されている組織を構成し、それから 1 つのポリシーを含む 1 つのアクセス パッケージを構成できます。

1. [メールのワンタイム パスコード (OTP) 認証](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)が有効なことを確認します。有効であれば、Microsoft Entra ディレクトリにまだ属していないドメインのユーザーは、アクセスを要求するときや、後でリソースにアクセスするときに、メールのワンタイム パスコードを使って認証を行うことができます。 さらに、外部ユーザーのアクセスを許可するため、[Microsoft Entra B2B の外部コラボレーション設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#configure-your-azure-ad-b2b-external-collaboration-settings)ことが必要になる場合があります。
2. Contoso 用に、接続されている組織を作成します。 *contoso.com* ドメインを指定すると、エンタイトルメント管理は、そのドメインに関連付けられた既存の Microsoft Entra テナントが存在しないことを認識し、その接続された組織のユーザーは *contoso.com* メール アドレス ドメインを使ってメールのワンタイム パスコードで認証を行うと認識されます。
3. Graphic Design Institute 用に、別の接続されている組織を作成します。 *graphicdesigninstitute.com* ドメインを指定すると、エンタイトルメント管理は、そのドメインに関連付けられたテナントが存在することを認識します。
4. 外部ユーザーのリクエストを許可するカタログ内で、アクセス パッケージを作成します。
5. そのアクセス パッケージ内で、**まだディレクトリに存在しないユーザー**に対するアクセス パッケージ割り当てポリシーを作成します。 そのポリシー内で、**[特定の接続されている組織]** オプションを選び、2 つの接続されている組織を指定します。 これにより、接続された組織のいずれかと一致する ID ソースを持つ各組織のユーザーは、アクセス パッケージを要求できます。
6. *contoso.com* ドメインが含まれるユーザー プリンシパル名を持つ外部ユーザーがアクセス パッケージを要求するときは、メールを使って認証を行います。 このメール ドメインは Contoso に接続されている組織と一致し、ユーザーはそのパッケージを要求できます。 「[外部ユーザーのアクセスのしくみ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#how-access-works-for-external-users)」では、リクエスト後にその B2B ユーザーが招待され、その外部ユーザーにアクセスが割り当てられる方法が説明されています。
7. 加えて、Graphic Design Institute テナントの組織アカウントを使用している外部ユーザーは、Graphic Design Institute に接続されている組織と一致し、そのアクセス パッケージをリクエストできます。 そして、Graphic Design Institute では Microsoft Entra ID を使っているため、[graphicdesigninstitute.example](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain#verify-your-custom-domain-name) など、Graphic Design Institute テナントに追加された別の*検証済みドメイン*に一致するプリンシパル名を持つユーザーも、同じポリシーを使ってアクセス パッケージを要求できます。

[Image: 例の接続された組織と、割り当てポリシーとテナントとの関係の図。]

Microsoft Entra ディレクトリまたはドメインのユーザーの認証方法は、認証の種類によって異なります。 接続された組織の認証の種類は次のとおりです。

- Microsoft Entra ID (同じクラウド内)
- Microsoft Entra ID (別のクラウド内)
- [SAML/WS-Fed ID プロバイダー (IdP) フェデレーション](https://learn.microsoft.com/ja-jp/entra/external-id/direct-federation)
- [ワンタイム パスコード](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode) (ドメイン)
- Microsoft アカウント

接続された組織を追加する方法のデモについては、次のビデオをご覧ください。

### 接続されている組織の一覧を表示する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)の権限でサインインしてください。
2. 次の項目を参照します: **ID ガバナンス**&gt;**権限管理**&gt;**接続された組織**。
3. 検索ボックスでは、接続されている組織の名前で、接続されている組織を検索できます。 ただし、ドメイン名を検索することはできません。

### 接続されている組織の追加

外部 Microsoft Entra ディレクトリまたはドメインを接続された組織として追加するには、このセクションの手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. 次の項目を参照します: **ID ガバナンス**&gt;**権限管理**&gt;**接続された組織**。
3. [接続されている組織] ページで、**[接続されている組織の追加]** を選びます。

    [Image: [接続された組織の追加] ボタン]
4. **[基本]** タブを選択し、組織の表示名と説明を入力します。

    [Image: [接続されている組織の追加] の [基本] ウィンドウ]
5. 状態は、新しい接続されている組織の作成時に自動的に **[構成済み]** に設定されます。 接続された組織の state プロパティの詳細については、「接続された組織の State プロパティ」 を参照してください
6. **[ディレクトリとドメイン]** タブを選択し、 **[ディレクトリとドメインの追加]** を選択します。

    その後、**[ディレクトリとドメインの選択]** ペインが開きます。
7. 検索ボックスにドメイン名を入力して、Microsoft Entra ディレクトリまたはドメインを検索します。 どの Microsoft Entra ディレクトリにも関連付けられていないドメインを追加することもできます。 必ずドメイン名全体を入力してください。
8. 組織名と認証の種類が正しいことを確認します。 MyAccess ポータルにアクセスできるようになる前のユーザーのサインインは、組織の認証タイプに依存します。 接続されている組織の認証の種類が Microsoft Entra ID である場合、その組織のディレクトリ内にアカウントがあり、その Microsoft Entra ディレクトリの検証済みドメインを使用するユーザーはすべて、そのディレクトリにサインインします。その後、接続されているその組織を許可するアクセス パッケージへのアクセスを要求できます。 認証タイプがワンタイム パスコードの場合、そのドメインからのメール アドレスのみを持つユーザーが MyAccess ポータルにアクセスできます。 パスコードを使用して認証した後、ユーザーは要求を行うことができます。

    [Image: [ディレクトリとドメインの選択] ウィンドウ]

    注

    一部のドメインからのアクセスは、Microsoft Entra B2B の許可または拒否リストによってブロックされることがあります。 さらに、ユーザーのドメインが、Microsoft Entra 認証用に構成済みの接続されている組織と同じあっても、その Microsoft Entra ディレクトリに対して認証を行わないメール アドレスを持っていると、そのユーザーは、接続されているその組織の一部として認識されません。 詳細については、「[B2B ユーザーに対する特定組織からの招待を許可またはブロックする](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)」を参照してください。
9. **[追加]** を選んで Microsoft Entra ディレクトリまたはドメインを追加します。 **複数のMicrosoft Entraディレクトリとドメインを追加できます**。
10. Microsoft Entra ディレクトリまたはドメインを追加した後、**[選択]** を選びます。

    組織が一覧に表示されます。

    [Image: [ディレクトリ + ドメイン] ウィンドウ]
11. **[スポンサー]** タブを選択し、この接続された組織のオプションのスポンサーを追加します。

    スポンサーとは、この接続された組織との関係の連絡先となる、自分のディレクトリ内に既に存在する内部または外部のユーザーです。 内部スポンサーは、自分のディレクトリ内のメンバー ユーザーです。 外部スポンサーは、以前に招待され、あなたのディレクトリ内に既に存在する、接続されている組織のゲスト ユーザーです。 スポンサーは、この接続されている組織内のユーザーがこのアクセス パッケージへのアクセスを要求したときに、承認者として利用できます。 ゲスト ユーザーを自分のディレクトリに招待する方法については、[Microsoft Entra B2B コラボレーション ユーザーの追加](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)に関する記事を参照してください。

    **[追加/削除]** を選択すると開くペインで、組織内または組織外のスポンサーを選択できます。 このウィンドウには、自分のディレクトリ内のユーザーとグループのフィルター処理されていない一覧が表示されます。

    [Image: [スポンサー] ウィンドウ]
12. **[確認および作成]** タブを選択し、自分の組織の設定を確認して、 **[作成]** を選択します。

    [Image: [確認と作成] ウィンドウ]

### 接続されている組織の更新

接続されている組織を別のドメインに変更する場合、組織の名前を変更する場合、またはスポンサーを変更する場合は、このセクションの手順のようにして、接続されている組織を更新できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. 次の項目を参照します: **ID ガバナンス**&gt;**権限管理**&gt;**接続された組織**。
3. [接続されている組織] ページで、更新する接続されている組織を選びます。
4. 接続されている組織の概要ペインで、 **[編集]** を選択して、組織の名前、説明、または状態を変更します。
5. **[ディレクトリとドメイン]** ページで、 **[ディレクトリとドメインを更新する]** を選択して、別のディレクトリまたはドメインに変更します。
6. **[スポンサー]** ページで、 **[内部スポンサー追加]** または **[外部スポンサーの追加]** を選択して、ユーザーをスポンサーとして追加します。 スポンサーを削除するには、スポンサーを選択し、右側のペインで **[削除]** を選択します。

### 接続されている組織の削除

外部の Microsoft Entra ディレクトリまたはドメインとの関係がなくなった場合、または提案された接続されている組織が不要になった場合は、接続されている組織を削除できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. 次の項目を参照します: **ID ガバナンス**&gt;**権限管理**&gt;**接続された組織**。
3. [接続されている組織] ページで、削除する接続されている組織を選んで開きます。
4. 接続されている組織の概要ウィンドウで、 **[削除]** を選択して削除します。

    [Image: 接続された組織の [削除] ボタン]

### connected organization のプログラムによる管理

Microsoft Graph を使用して、接続されている組織を作成、一覧表示、更新、および削除することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを持つ適切なロールのユーザーは、API を呼び出して、[connectedOrganization](https://learn.microsoft.com/ja-jp/graph/api/resources/connectedorganization) オブジェクトを管理し、それに対してスポンサーを設定できます。

#### Microsoft PowerShell を使用して接続されている組織を管理する

接続されている組織は、PowerShell で [Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュール バージョン 1.16.0 以降のコマンドレットを使用して管理することもできます。

次のスクリプトは、Graph の`v1.0`プロファイルを使用して、接続されているすべての組織を取得する方法を示しています。 返される各接続済み組織には、その接続済み組織のディレクトリとドメインのリスト [identitySources](https://learn.microsoft.com/ja-jp/graph/api/resources/identitysource) が含まれています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$co = Get-MgEntitlementManagementConnectedOrganization -all

foreach ($c in $co) {
  foreach ($i in $c.identitySources) {
    write-output $c.Id $c.DisplayName $i.AdditionalProperties["@odata.type"]
  }
}
```

### 接続された組織の状態プロパティ

エンタイトルメント管理における接続済み組織には、構成済みと提案済みの 2 つの異なる状態があります:

- **構成済み**の接続されている組織は、完全に機能する接続されている組織であり、その組織内のユーザーは、アクセス パッケージにアクセスできます。 管理者が Microsoft Entra 管理センターで新しい接続されている組織を作成すると、管理者はこの接続されている組織を作成して使おうとしているので、既定で**構成済み**状態になります。 さらに、接続された組織が API を使用してプログラムによって作成されるときに、既定の状態は、別の状態に明示的に設定されていない限り、**構成済み**である必要があります。

    構成済みの接続されている組織は、接続されている組織の選択肢として表示され、"すべての構成済みの接続されている組織" を対象とするすべてのポリシーの範囲に含まれるようになります。
- **提案済み**の接続されている組織は、自動的に作成された接続されている組織であり、管理者はその組織を作成または承認していません。 ユーザーが構成済みの接続組織の外でアクセス パッケージにサインアップすると、自動的に作成された接続組織は、そのパートナーシップを設定した管理者がテナント内にいないため、**提案**状態になります。

    提案状態の接続済み組織は、どのポリシーにおいても "すべての構成済みの接続済み組織" 設定の範囲には含まれませんが、特定の組織を対象とするポリシーでのみ使用できます。

構成済みのすべての組織のユーザーが利用できるアクセス パッケージを要求できるのは、構成済みの接続された組織のユーザーのみです。 提案済みの接続された組織のユーザーは、そのドメインの接続された組織が存在しない場合と同じように動作し、そのユーザーの組織が範囲に含まれている、または任意のユーザーが範囲に含まれているアクセス パッケージのみ表示および要求できます。 テナントに "すべての構成済みの接続されている組織" を許可するポリシーがある場合は、ソーシャル ID プロバイダーに対する提案済みの接続されている組織を構成済みに変換しないでください。

注

この新機能の一部として、2020 年 9 月 9 日より前に作成されたすべての接続された組織は、**構成済み**と見なされました。 任意の組織のユーザーにサインアップを許可したアクセス パッケージがあった場合は、その日付より前に作成された接続された組織の一覧を確認して、**構成済み**として誤って分類されている組織がないことを確認する必要があります。 特に、構成済みの接続されている組織すべてのユーザーについて承認を要求しない割り当てポリシーがある場合は、ソーシャル ID プロバイダーを**構成済み**として示さないようにする必要があります。 管理者は、必要に応じて **[状態]** プロパティを更新できます。 ガイダンスについては、「接続されている組織の更新」を参照してください。

注

場合によっては、ユーザーがソーシャル ID プロバイダーの個人用アカウントを使ってアクセス パッケージを要求することがあります。この場合、そのアカウントのメール アドレスには、Microsoft Entra テナントに対応する、既存の接続されている組織と同じドメインが含まれます。 そのユーザーが承認されると、そのドメインを表す新しい接続されている組織が提案される結果になります。 この場合ユーザーは、アクセスを再度要求する代わりに、組織のアカウントを使うようにしてください。それによってポータルでは、このユーザーが構成済みの接続されている組織の Microsoft Entra テナントから来ていることが識別されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-overview"} -->
## エンタイトルメント管理とは - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview
- Summary: エンタイトルメント管理の概要と、それを使用して、内部 ID と外部 ID のグループ、アプリケーション、SharePoint Online サイトへのアクセスを管理する方法について説明します。

エンタイトルメント管理は [identity governance](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) 機能であり、組織は、要求ワークフロー、access割り当て、レビュー、有効期限access自動化することで、ID とaccessのライフサイクルを大規模に管理できます。

組織内のユーザーは、さまざまなグループ、アプリケーション、SharePoint Online サイトにアクセスして仕事を行う必要があります。 要件の変化に応じて、このaccessの管理は困難です。 新しいアプリケーションが追加されるか、ID により多くのaccess権限が必要です。 このシナリオは、外部の組織と共同作業する場合はさらに複雑になります。 組織のリソースにaccessする必要がある他の組織のユーザーがわからない場合や、組織で使用しているアプリケーション、グループ、またはサイトが不明な場合があります。

エンタイトルメント管理を使用すると、グループ、アプリケーション、SharePoint Online サイトへのアクセスを、内部 ID や、それらのリソースにアクセスする必要がある組織外の ID に対して、より効率的に管理できます。 エンタイトルメント管理を使用して、グループ、API のアクセス許可、ロールをエージェント ID に割り当てることもできます。

### エンタイトルメント管理を使用する理由

エンタープライズ組織は、多くの場合、次のようなリソースに対する従業員accessを管理する際に課題に直面します。

- ID は、自分のaccess、直属の部下、またはスポンサーが持つべきエージェントを知らない可能性があり、そうする場合でも、accessを承認する適切な個人を見つけるのが困難になる可能性がありますaccess
- リソースへのaccessが検出されて割り当てられると、ID はビジネス ニーズに必要以上に長くaccessに保持される可能性があります

これらの問題は、サプライ チェーン組織や他のビジネス パートナーからの外部 ID など、別の組織からのaccessを必要とする ID に対して複合化されます。 次に例を示します。

- 他社のディレクトリ内のすべての個人を把握する人物がおらず、それらのユーザーを招待できない場合がある
- これらの ID を招待できたとしても、その組織内の誰も一貫してすべての ID を管理することを覚えていないaccess

エンタイトルメント管理は、これらの課題への対処に役立ちます。 組織がエンタイトルメント管理をどのように使用してきたかについて詳しくは、ケース スタディの[デジタル セキュリティと回復性のチームMicrosoft](https://customers.microsoft.com/story/1805346232767723893-microsoft-microsoft-entra-id-governance-other-en-united-states)参照してください。 下記のビデオでは、エンタイトルメント管理とそのメリットについて概説しています。

### エンタイトルメント管理では何ができますか?

エンタイトルメント管理の機能の一部を次に示します。

- アプリケーション、グループ、Teams、SharePoint サイト、SAP IAG アクセス権、その他のリソースにマルチステージ承認でアクセスできるユーザーを制御し、時間制限付きの割り当てと定期的なアクセス レビューを通じて ID が無期限にアクセスを保持しないようにします。
- 部門やコスト センターなどの ID プロパティに基づいて、それらのリソースに ID accessを自動的に付与し、それらのプロパティが変更されたときに ID のaccessを削除します。
- エージェント ID を必要なリソースにaccessし、エージェント ID のスポンサーが、必要な場合にのみaccessが維持されるようにします。
- access パッケージを作成する機能を管理者以外に委任します。 これらのaccess パッケージには、ID が要求できるリソースが含まれており、委任されたaccess パッケージ マネージャーは、ID が要求できるルール、accessを承認する必要があるユーザー、およびaccess有効期限が切れるタイミングを持つポリシーを定義できます。
- ID がaccessを要求できる接続されている組織を選択します。 ディレクトリにまだいない ID がaccessを要求し、承認されると、その ID は自動的にディレクトリに招待され、access割り当てられます。 accessの有効期限が切れると、他のaccess パッケージの割り当てがない場合は、ディレクトリ内の B2B アカウントを自動的に削除できます。

注意

エンタイトルメント管理を試す準備ができたら、[tutorial でget startedして、最初のaccess パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-first)を作成できます。

また、[一般的なシナリオ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios)や下記のビデオも参考にできます

- [組織でエンタイトルメント管理を展開する方法](https://www.youtube.com/watch?v=zaaKvaaYwI4)
- [エンタイトルメント管理の使用を監視およびスケーリングする方法](https://www.youtube.com/watch?v=omtNJ7ySjS0)
- [エンタイトルメント管理で委任する方法](https://www.youtube.com/watch?v=Fmp1eBxzrqw)

### access パッケージとは何ですか。また、それらのパッケージで管理できるリソースは何ですか?

エンタイトルメント管理では、*access パッケージ*の概念が導入されています。 access パッケージは、id がprojectで動作するか、タスクを実行する必要があるaccessを持つすべてのリソースのバンドルです。 Access パッケージを使用して、内部 ID のaccessを管理したり、組織外の ID を管理したりできます。

エンタイトルメント管理を使用して、ID のaccessを管理できるリソースの種類を次に示します。

- Microsoft Entra セキュリティ グループのメンバーシップ
- Microsoft 365 グループと Teams のメンバーシップ
- フェデレーション/シングル サインオンやプロビジョニングをサポートする SaaS アプリケーションやカスタム統合アプリケーションなど、Microsoft Entraエンタープライズ アプリケーションへの割り当て
- SharePoint Online サイトのメンバーシップ
- Microsoft Entra エージェント IDの一部として、エージェント ID またはサービス プリンシパルを持つエージェントの API アクセス許可
- SAP IAG ビジネス ロールとその他のアクセス権
- [Snowflake アカウント、データベース、およびアプリケーション ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-snowflake-configure) (プレビュー段階)

Microsoft Entraセキュリティ グループまたはMicrosoft 365 グループに依存する他のリソースへのアクセスを制御することもできます。 次に例を示します。

- アクセス パッケージ内のMicrosoft Entra セキュリティ グループを使用し、そのグループの [group ベースのライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true)を構成することで、Microsoft 365の ID ライセンスを付与できます。
- アクセス パッケージ内のMicrosoft Entra セキュリティ グループを使用し、そのグループの[Azureロールの割り当て](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal)を作成することで、ID にAzure リソースを管理するためのアクセス権を付与できます。
- アクセス パッケージ内のMicrosoft Entra ロールに割り当て可能なグループを使用し、Microsoft Entra ロールをそのグループに割り当てる>を使用して、id にMicrosoft Entraロールを管理するためのアクセス権を付与できます。

### accessを取得するユーザーを制御How do I?

アクセス パッケージを使用すると、管理者または委任されたアクセス パッケージ マネージャーがリソース (グループ、アプリ、サイト、Microsoft Entraロール、および API のアクセス許可) と、それらのリソースに必要な ID ロールを一覧表示します。

Access パッケージには、1 つ以上の *policies* も含まれます。 ポリシーは、access パッケージに割り当てるルールまたはガードレールを定義します。 各ポリシーを使用して、適切な ID のみがaccess割り当てを持ち、更新されない場合にaccessの有効期限が切れるようにすることができます。

[Image: アクセス パッケージとポリシーの図。]

accessを要求する ID のポリシーを設定できます。 これらの種類のポリシーでは、管理者またはaccess package managerが定義します。

- 既存の ID (通常は従業員または既に招待されたゲスト)、またはaccessを要求する資格がある外部 ID のパートナー組織
- 承認プロセスと、accessを承認または拒否できる ID
- ID のaccess割り当ての期間 (承認後、割り当てが期限切れになるまで)

また、[管理者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)、[規則](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)に基づいて、またはライフサイクル ワークフローを通じてaccessに割り当てられる ID のポリシーを設定することもできます。

次の図は、エンタイトルメント管理のさまざまな要素の例を示します。 2 つのサンプル access パッケージを含む 1 つのカタログが表示されます。

- **アクセス パッケージ 1** には、リソースとして 1 つのグループが含まれています。 Accessは、ディレクトリ内の一連の ID がaccessを要求できるようにするポリシーで定義されます。
- **アクセス パッケージ 2** には、グループ、アプリケーション、SharePoint Online サイトがリソースとして含まれています。 Accessは、2 つの異なるポリシーで定義されます。 最初のポリシーでは、ディレクトリ内の一連の ID がaccessを要求できるようにします。 2 番目のポリシーでは、外部ディレクトリ内の ID がaccessを要求できるようにします。

[Image: エンタイトルメント管理の概要図]

### access パッケージを使用する必要がある場合

Access パッケージでは、access割り当ての他のメカニズムは置き換えられません。 アクセス パッケージは、次のような状況で使用するのに適しています。

- アクセス ポリシー定義をサード パーティの [enterprise ロール管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles)からMicrosoft Entra IDに移行する。
- ID には、特定のタスクに対して時間制限付きのaccessが必要です。 たとえば、グループベースのライセンスと動的グループを使用して、すべての従業員が Exchange Online メールボックスを持っていることを確認し、従業員がより多くのアクセス権を必要とする状況にアクセス パッケージを使用できます。 たとえば、ある部署のリソースを別の部署から読み取る権限があります。
- 管理者またはその他の指定された個人の承認を必要とするAccess。
- Access、その職務の期間中に組織の特定の部分のユーザーに自動的に割り当てる必要がありますが、組織内の他の場所やビジネス パートナー組織のユーザーが要求することもできます。
- 部門は、IT 部門が関与することなく、リソースの独自のaccess ポリシーを管理したいと考えています。
- 2 つ以上の組織が 1 つのプロジェクトで共同作業を行っており、その結果、別の組織のリソースにアクセスするには、Microsoft Entra B2B を介して 1 つの組織の複数の ID を取り込む必要があります。

### デリゲート access How do I?

Access パッケージは、*catalogs* と呼ばれるコンテナーで定義されます。 すべてのaccess パッケージに対して 1 つのカタログを作成することも、独自のカタログを作成して所有するように個人を指定することもできます。 管理者は任意のカタログにリソースを追加できますが、管理者以外のユーザーは、自分が所有しているリソースしかカタログに追加できません。 カタログ所有者は、他の ID をカタログ共同所有者として、またはパッケージ マネージャー access追加できます。 これらのシナリオについては、[エンタイトルメント管理での委任とロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate)に関する記事で詳しく説明しています。

### 用語の概要

エンタイトルメント管理とそのドキュメントについてより深く理解するために、次の用語一覧を確認してください。

| 期間 | 説明 |
| --- | --- |
| アクセス パッケージ | チームまたはprojectが必要とし、ポリシーで管理されるリソースのバンドル。 access パッケージは常にカタログに含まれます。 ID が自身のためにaccessを要求する必要があるシナリオ用の新しいaccess パッケージを作成します。 |
| access要求 | access パッケージ内のリソースをaccessする要求。 要求は通常、承認ワークフローを通じて処理されます。 承認された場合、要求側 ID はaccess パッケージの割り当てを受け取ります。 |
| 代入 | ID にaccess パッケージを割り当て、ID にそのaccess パッケージのすべてのリソース ロールが割り当てられていることを確認します。 Accessパッケージの割り当ては、通常、有効期限が切れる前に制限があります。 |
| カタログ | 関連するリソースとaccess パッケージのコンテナー。 カタログは委任に使用されるため、管理者以外のユーザーは独自のaccess パッケージを作成できます。 カタログ所有者は、自分が所有するリソースをカタログに追加できます。 |
| カタログ作成者 | 新しいカタログを作成する権限を持つアイデンティティの集合体です。 非管理者の身分がカタログ作成者として認可されている場合、新しいカタログを作成すると、そのカタログの所有者を自動的に取得します。 |
| 接続されている組織 | 関係がある外部Microsoft Entraディレクトリまたはドメイン。 接続された組織の ID は、accessの要求が許可されているポリシーで指定できます。 |
| ポリシー | ID のaccess方法、承認できるユーザー、割り当てを通じてaccessする期間など、accessライフサイクルを定義する一連のルール。 ポリシーは、access パッケージにリンクされます。 たとえば、access パッケージには、従業員がaccessを要求するためのポリシーと、外部 ID がaccessを要求するためのポリシーの 2 つがあります。 |
| リソース | ID にアクセス許可を付与できるロールを持つ、Office グループ、セキュリティ グループ、アプリケーション、SharePoint Online サイトなどの資産。 |
| リソース ディレクトリ | 共有する 1 つ以上のリソースがあるディレクトリ。 |
| リソース ロール | リソースに関連付けられ、リソースによって定義されている一連のアクセス許可のことです。 グループには 2 つのロールがあります (メンバーと所有者)。 SharePoint サイトには通常、3 つのロールがありますが、他のカスタム ロールを持つことができます。 アプリケーションにはカスタム ロールを設定できます。 |

### ライセンス要件

この機能には、組織のユーザーのMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイートサブスクリプションが必要です。 この機能内の一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

#### エージェントをアクセス パッケージに割り当てるためのライセンス要件

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-process"} -->
## 処理と通知を要求する - Microsoft Entra エンタイトルメント管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process
- Summary: エンタイトルメント管理でのアクセス パッケージの要求プロセスと電子メール通知が送信されるタイミングについて説明します。

ID がアクセス パッケージに要求を送信すると、そのアクセス要求の配信プロセスが開始されます。 エンタイトルメント管理は、処理中に重要なイベントが発生したときに、電子メール通知を承認者と要求元に送信します。 この記事では、要求プロセス、および送信される電子メール通知について説明します。

### 誰がアクセス パッケージを要求できるか

カタログ、アクセス パッケージ、およびポリシー設定は、ID がアクセス パッケージを要求できるかどうかを制御します。

- **[有効]** のカタログ設定は、ID がカタログ内のアクセス パッケージを要求できるかどうかを決定します。
- カタログ設定の**外部ユーザーに対して有効**は、外部ディレクトリのユーザーがカタログ内のアクセス パッケージを要求できるかどうかを決定します。
- アクセス パッケージ設定の**非表示**は、ユーザーがマイ アクセスでアクセス パッケージを表示できるかどうかを決定します。 これによりアクセス パッケージへのリンクを持つユーザーがそれを要求できるかどうかは制限されません。
- 互換性のないアクセス パッケージとグループのアクセス パッケージの一覧は、既に他の割り当てを持っているユーザーが要求できるかどうかを決定します。
- アクセス パッケージ内のポリシー設定は誰が要求できるかを決定します。

### 要求プロセス

アクセス パッケージ内のリソースへのアクセスを必要とする ID は、アクセス要求を送信できます。 ポリシーの構成によって、要求には承認が必要な場合があります。 要求が承認されると、アクセス パッケージ内の各リソースにユーザー アクセスを割り当てるプロセスが開始されます。 次の図は、プロセスとさまざまな状態の概要を示します。

[Image: 承認プロセスの図]

| 状態 | 説明 |
| --- | --- |
| 提出済み | ユーザーが要求を送信します。 |
| 承認待ち | アクセスパッケージのポリシーが承認を必要とする場合、要求は承認の保留状態になります。 |
| 有効期限切れ | 承認要求タイムアウト期間内に要求を承認する承認者がいなかった場合、要求は期限切れになります。 再試行するには、ユーザーはその要求を再送信する必要があります。 |
| 拒否 | 承認者は、要求を拒否します。 |
| 承認済み | 承認者は、要求を承認します。 |
| 配信 | ユーザーには、アクセス パッケージ内のすべてのリソースへのアクセスが割り当てられて**いません**。 これが外部ユーザーの場合、ユーザーはまだリソース ディレクトリにアクセスしていない可能性があります。 また、同意プロンプトを受け入れていない可能性があります。 |
| 配信済み | ユーザーには、アクセス パッケージ内のすべてのリソースへのアクセスが割り当てられています。 |
| 部分的に配信完了 | ユーザーには、アクセス パッケージ内のすべてのリソースへのアクセスがまだ割り当てられて**いません**。 |
| アクセスの拡張 | ポリシーで拡張が許可されている場合、ユーザーは割り当てを拡張しています。 |
| アクセス有効期限切れ | ユーザーのアクセス パッケージへのアクセスの有効期限が切れています。 アクセスを再度取得するには、ユーザーは要求を送信する必要があります。 |

### 電子メールによる通知

承認者の場合は、アクセス要求を承認する必要があるときにメール通知が送られてきます。 また、アクセス要求が完了したときにも通知を受け取ります。 要求者の場合も、要求の状態を示すメール通知が送られてきます。

次の図は、これらの電子メール通知が承認者または要求者に送信されるタイミングを示しています。 「[電子メール通知の一覧表](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process#email-notifications-table)」を参照して、図に示されている電子メール通知に対応する番号を見つけてください。

注意

管理者がアクセス パッケージにユーザーを直接割り当てると、アクセス要求が完了または拒否された場合、電子メール通知を受信することはありません。 電子メール通知は、ユーザーがアクセスを要求した場合にのみ送信されます。

#### 最初の承認者および代理承認者

次の図では、最初の承認者および代理承認者のエクスペリエンスと、要求プロセスの中で両者が受け取るメール通知が示されています。

[Image: 最初の承認者と代理承認者の処理フロー]

#### 要求者

次の図は、要求元のエクスペリエンスと、要求プロセスの中で彼らが受信する電子メール通知を示しています。

[Image: 要求元の処理フロー]

#### 複数段階の承認

次の図では、段階 1 と段階 2 の承認者のエクスペリエンスと、要求プロセスの間に承認者が受け取るメール通知を示します。

[Image: 2 段階の承認のプロセス フロー]

#### 電子メール通知の一覧表

次の表では、これらの各電子メール通知についての詳細を提供します。 これらの電子メールを管理するために、規則を使用できます。 たとえば、Outlook では、件名にこの表の語句が含まれている場合には、電子メールをあるフォルダーに移動する規則を作成できます。 この語句は、ユーザーがアクセスを要求しているテナントの既定の言語設定に基づいています。

| # | 電子メールの件名 | 送信日時 | 送信先 |
| --- | --- | --- | --- |
| 1 | 必要なアクション: *[date]*までに転送された要求を承認または拒否してください | このメールは、(要求がエスカレーションされた後に) アクションを実行するように、段階 1 の代理承認者に送信されます。 | 段階 1 の代理承認者 |
| 2 | 必要なアクション: *[date]*までに要求を承認または拒否してください | このメールは、エスカレーションが無効になっている場合に、アクションを実行するように、最初の承認者に送信されます。 | 最初の承認者 |
| 3 | リマインダー: *[date]*までに*[requestor]*の要求を承認または拒否してください。 | このリマインダー メールは、エスカレーションが無効になっている場合に、最初の承認者に送信されます。 そのメールでは、まだ対応していない場合は速やかに対応するように促されます。 | 最初の承認者 |
| 4 | *[time]* までに *[date]* に要求を承認または拒否します | このメールは、(エスカレーションが有効になっている場合に) アクションを実行するように、最初の承認者に送信されます。 | 最初の承認者 |
| 5 | 必要なアクションのリマインダー: *[requestor]* のリクエストを*[date]*までに承認または拒否してください | このリマインダー メールは、エスカレーションが有効になっている場合に、最初の承認者に送信されます。 そのメールは、まだ対応していない場合に行動を起こすよう求めています。 | 最初の承認者 |
| 6 | *[access\_package]* に対する要求の有効期限が切れました | このメールは、要求の有効期限が切れた後で、最初の承認者と段階 1 の代理承認者に送信されます。 | 最初の承認者、段階 1 代理承認者 |
| 7 | *[requestor]* の *[access\_package]* への要求が承認されました | このメールは、要求が完了した時点で、最初の承認者と段階 1 の代理承認者に送信されます。 | 最初の承認者、段階 1 代理承認者 |
| 8 | *[requestor]* の *[access\_package]* への要求が承認されました | このメールは、段階 1 の要求が承認された時点で、複数段階の要求の最初の承認者と段階 1 の代理承認者に送信されます。 | 最初の承認者、段階 1 代理承認者 |
| 9 | *[access\_package]* への要求が拒否されました | このメールは、要求が拒否されたときに、要求元に送信されます | 要求者 |
| 10 | *[access\_package]* に対する要求の有効期限が切れました | このメールは、1 段階または複数段階の要求の終了時に要求元に送信されます。 そのメールでは、要求の有効期限が切れたことが要求者に通知されます。 | 要求者 |
| 11 | 必要なアクション: *[date]*までに要求を承認または拒否してください | このメールは、エスカレーションが無効になっている場合に、アクションを実行するように、2 番目の承認者に送信されます。 | 2 番目の承認者 |
| 12 | *[date]* までに要求を承認または却下するアクションが必要です。 | このリマインダー メールは、エスカレーションが無効になっている場合に、2 番目の承認者に送信されます。 その通知では、アクションをまだ実行していない場合にアクションを実行するように求められます。 | 2 番目の承認者 |
| 13 | 必要なアクション: *[requestor]* の要求を *[date]* までに承認または拒否してください | このメールは、エスカレーションが有効になっている場合に、アクションを実行するように、2 番目の承認者に送信されます。 | 2 番目の承認者 |
| 14 | 必要なアクションのリマインダー: *[requestor]* のリクエストを*[date]*までに承認または拒否してください | このリマインダー メールは、エスカレーションが有効になっている場合に、2 番目の承認者に送信されます。 その通知では、アクションをまだ実行していない場合にアクションを実行するように求められます。 | 2 番目の承認者 |
| 15 | 必要なアクション: *[date]*までに転送された要求を承認または拒否してください | このメールは、エスカレーションが有効になっている場合に、アクションを実行するように、段階 2 の代理承認者に送信されます。 | 段階 2 の代理承認者 |
| 16 | *[requestor]* の *[access\_package]* への要求が承認されました | このメールは、要求が承認された時点で、2 番目の承認者と段階 2 の代理承認者に送信されます。 | 2 番目の承認者、段階 2 の代理承認者 |
| 17 | *[access\_package]* に対する要求の有効期限が切れました | このメールは、要求の有効期限が切れた後で、2 番目の承認者または代理承認者に送信されます。 | 2 番目の承認者、段階 2 の代理承認者 |
| 18 | *[access\_package]* にアクセスできるようになりました | このメールは、アクセス権の使用を始めるために、エンド ユーザーに送信されます。 デフォルトでは、エンタイトルメント管理のメール無効化機能を使用して無効にされています。 | 要求者 |
| 19 | *[access\_package]* へのアクセスを *[date]* まで延長します | このメールは、アクセスの有効期限が切れる前に、エンド ユーザーに送信されます。 デフォルトでは、エンタイトルメント管理のメール無効化機能を使用して無効にされています。 | 要求者 |
| 20 | *[access\_package]* に対するアクセスが終了しました | このメールは、アクセスの有効期限が切れた後で、エンド ユーザーに送信されます。 デフォルトでは、エンタイトルメント管理のメール無効化機能を使用して無効にされています。 | 要求者 |

#### アクセス要求メール

承認を必要とする構成になっているアクセス パッケージのアクセス要求を要求元が送信するときに、ポリシーに追加されているすべての承認者がその承認ステージで、要求の詳細を含む電子メール通知を受け取ります。 メールの詳細には、要求者の名前、組織、業務上の正当な理由、要求されたアクセスの開始日と終了日 (提供されている場合) が含まれます。 詳細には、要求が送信された日時と、要求の有効期限が切れる日時も含まれます。

この電子メールには、承認者が選択すると、アクセス要求を承認または拒否するためにマイ アクセスに移動できるリンクが含まれています。 アクセス要求を完了するために承認者に送信されるサンプル電子メール通知を次に示します。

[Image: アクセス パッケージに対する要求を承認するよう求めるメール]

承認者は、リマインダー メールを受け取ることもできます。 そのメールでは、承認者は要求についての決定を下すよう求められます。 アクションの実行を思い出させるために承認者が受け取るメール通知のサンプルを次に示します。

[Image: アクセス要求のリマインダー電子メール]

#### 代理承認者への承認依頼の電子メール

代替承認者の設定が有効になっていて、要求がまだ保留中の場合、要求は転送されます。 代理承認者は、要求を承認または拒否するためのメールを受け取ります。 段階 1 と段階 2 で代理承認者を有効にすることができます。 代理承認者が受け取る電子メール通知のサンプルを次に示します。

[Image: 代理承認者への要求の電子メール]

承認者と代理承認者はどちらも、要求を承認または拒否することができます。

#### 承認または拒否の電子メール

要求元によって送信されたアクセス要求を受け取った承認者は、アクセス要求を承認または拒否できます。 承認者は、その意思決定に対するビジネスの正当性を追加する必要があります。 要求が承認された後で承認者または代理承認者に送信されるメールのサンプルを次に示します。

[Image: アクセス パッケージに対する承認済み要求のメール]

アクセス要求が承認され、それらのアクセスがプロビジョニングされると、アクセス パッケージへのアクセスが許可されたことを示す電子メール通知が、要求元に送信されます。 アクセス パッケージへのアクセスが許可されたときに、要求者に送信されるメール通知のサンプルを次に示します。

[Image: 要求者の承認されたアクセス要求のメール]

アクセス要求が拒否されると、要求元に電子メール通知が送信されます。 アクセス要求が拒否されたときに、要求元に送信される電子メール通知のサンプルを次に示します。

[Image: 要求元の要求が拒否された電子メール]

#### 複数段階承認のアクセス要求メール

複数段階の承認が有効になっている場合、要求元がアクセス権を受け取るためには、各段階で少なくとも 1 人の承認者が要求を承認する必要があります。

段階 1 では、最初の承認者がアクセス要求のメールを受け取り、決定を行います。

段階 1 の最初の承認者または代理承認者が要求を承認した後、段階 2 が開始されます。 段階 2 では、2 番目の承認者がアクセス要求通知メールを受け取ります。 段階 2 の 2 番目の承認者または代理承認者 (エスカレーションが有効になっている場合) が要求の承認または拒否を決定した後、最初の承認者と 2 番目の承認者、段階 1 と段階 2 のすべての代理承認者、および要求者に、通知メールが送信されます。

#### アクセス要求の有効期限切れの電子メール

要求を承認または拒否した承認者がいない場合、アクセス要求は期限切れになる可能性があります。

要求が設定されている有効期限に達すると、期限切れになり、承認者は承認または拒否することができなくなります。

アクセス要求の有効期限が切れたために、アクセス要求の再送信が必要であることを示す電子メール通知が要求元に送信されます。 次の図では、アクセス延長を要求するときの、要求者のエクスペリエンスと、要求者が受け取るメール通知を示します。

[Image: 要求者のアクセス延長のプロセス フロー]

アクセス要求の有効期限が切れたときに、要求元に送信される電子メール通知のサンプルを次に示します。

[Image: アクセス要求が期限切れとなった場合の要求元への電子メール]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-reports"} -->
## エンタイトルメント管理でレポートとログを表示する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reports
- Summary: エンタイトルメント管理で ID 割り当てレポートと監査ログを表示する方法について説明します。

エンタイトルメント管理レポートとMicrosoft Entra監査ログには、ID がアクセスできるリソースの詳細が表示されます。 管理者は、ID のアクセス パッケージとリソースの割り当てを表示したり、監査目的で要求ログを表示したり、ID 要求の状態を判断したりできます。 この記事では、エンタイトルメント管理レポートとMicrosoft Entra監査ログを使用する方法について説明します。

この記事では、エンタイトルメント管理で現在のオブジェクトに関するレポートを表示する方法について説明します。 ID やアプリケーション ロールの割り当てなど、Microsoft Entraオブジェクトの履歴を保持して報告するには、Microsoft Entra ID のデータを使用して Azure Data Explorer (ADX) でカスタマイズされたレポートを参照してください。

エンタイトルメント管理でアクセスできるリソース ID を表示する方法については、次のビデオをご覧ください。

### アクセス パッケージに割り当てられている ID を表示する

このレポートを使用すると、アクセス パッケージに割り当てられているすべての ID を一覧表示できます。

1. あなたは少なくとも[Identity Governance Administrator](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ** を参照します。
3. [アクセス パッケージ] ページで、目的のアクセス パッケージを選択します。
4. 左側のメニューで、[ **割り当て]** を選択し、[ **ダウンロード**] を選択します。
5. ファイル名を確認し、[ **ダウンロード**] を選択します。

### ユーザーのアクセス パッケージを表示する

このレポートを使用すると、ユーザーが要求できるすべてのアクセス パッケージと、現在そのユーザーに割り当てられているアクセス パッケージを一覧表示できます。

1. あなたは少なくとも[Identity Governance Administrator](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**特権管理**&gt;**レポート** を参照します。
3. **ユーザーのアクセス パッケージを選択します**。
4. [ **ユーザーの選択** ] を選択して、[ユーザーの選択] ウィンドウを開きます。
5. 一覧からユーザーを検索し、[選択] を **選択**します。

    [ **要求可能]** タブには、ユーザーが要求できるアクセス パッケージの一覧が表示されます。 この一覧は、アクセス パッケージに定義 [されている要求ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-service-principals-and-agent-identities-in-your-directory) によって決まります。

    [Image: ユーザーのアクセス パッケージ]
6. アクセス パッケージに 1 つ以上のリソースのロールやポリシーがある場合、そのリソースのロールまたはポリシーのエントリーを選択して選択内容の詳細を確認してください。
7. [ **割り当て済み** ] タブを選択すると、ユーザーに現在割り当てられているアクセス パッケージの一覧が表示されます。 アクセス パッケージがユーザーに割り当てられていると、そのユーザーがそのアクセス パッケージ内のすべてのリソースのロールにアクセスできることを意味します。

### ユーザーのリソースの割り当てを表示する

このレポートでは、エンタイトルメント管理でユーザーに現在割り当てられているリソースを一覧表示できます。 このレポートは、エンタイトルメント管理で管理されているリソースを対象としています。 ユーザーは、エンタイトルメント管理の外部にあるディレクトリ内の他のリソースにアクセスできる可能性があります。

1. あなたは少なくとも[Identity Governance Administrator](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**特権管理**&gt;**レポート** を参照します。
3. **ユーザーのリソース割り当てを選択します**。
4. [ **ユーザーの選択** ] を選択して、[ユーザーの選択] ウィンドウを開きます。
5. 一覧からユーザーを検索し、[選択] を **選択**します。

    ユーザーに現在割り当てられているリソースの一覧が表示されます。 また、この一覧には、アクセスの開始日と終了日と共に、リソースのロールの取得元のアクセス パッケージとポリシーも表示されます。

    ユーザーが 2 つ以上のパッケージ内の同じリソースへのアクセスを得ている場合は、矢印を選択して各パッケージやポリシーを確認できます。

    [Image: ユーザーのリソースの割り当て]

### ユーザーの要求のステータスを確認します。

ユーザーがアクセス パッケージへのアクセスを要求および受信した方法の詳細を取得するには、Microsoft Entra監査ログを使用できます。 具体的には、`EntitlementManagement` と `UserManagement` のカテゴリ内のログ記録を使用すると、各要求の処理手順における、より詳細な情報を取得できます。

1. あなたは少なくとも[Identity Governance Administrator](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**監査ログ**を参照します。
3. 上部で、探している監査レコードに応じて、 **カテゴリ** を `EntitlementManagement` または `UserManagement` に変更します。
4. [ **適用]** を選択します。
5. ログをダウンロードするには、[ **ダウンロード**] を選択します。

Microsoft Entra IDが新しい要求を受信すると、監査レコードが書き込まれます。監査レコードでは、**Category** は `EntitlementManagement` であり、**Activity** は通常、`User requests access package assignment`です。 Microsoft Entra 管理センターで直接割り当てが作成された場合、監査レコードの **Activity** フィールドは `Administrator directly assigns user to access package` であり、割り当てを実行しているユーザーは **ActorUserPrincipalName** によって識別されます。

Microsoft Entra IDは、要求の進行中に、次のような追加の監査レコードを書き込みます。

| カテゴリ | アクティビティ | 要求の状態 |
| --- | --- | --- |
| `EntitlementManagement` | `Auto approve access package assignment request` | 要求に承認は必要ありません |
| `UserManagement` | `Create request approval` | 要求には承認が必要 |
| `UserManagement` | `Add approver to request approval` | 要求には承認が必要 |
| `EntitlementManagement` | `Approve access package assignment request` | 要求が承認されました |
| `EntitlementManagement` | `Ready to fulfill access package assignment request` | 要求が承認されました、または承認は必要ありません |

ユーザーにアクセス権が割り当てられると、Microsoft Entra IDは `EntitlementManagement` カテゴリの監査レコードを **Activity**`Fulfill access package assignment` で書き込みます。 アクセス権を受け取ったユーザーは、 **ActorUserPrincipalName** フィールドによって識別されます。

アクセスが割り当てられなかった場合、Microsoft Entra IDは、`EntitlementManagement` カテゴリの監査レコードを **Activity**`Deny access package assignment request`、承認者によって要求が拒否された場合は `Access package assignment request timed out (no approver action taken)` (承認者が承認できる前にタイムアウトした場合) を書き込みます。

ユーザーのアクセス パッケージの割り当てが期限切れになったり、ユーザーによって取り消されたり、管理者によって削除されたりすると、Microsoft Entra ID`EntitlementManagement` の **Activity** を持つ `Remove access package assignment` カテゴリの監査レコードを書き込みます。

### 接続されている組織の一覧をダウンロードする

1. あなたは少なくとも[Identity Governance Administrator](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. 次の項目を参照します: **ID ガバナンス**&gt;**権限管理**&gt;**接続された組織**。
3. [接続されている組織] ページで、[ **ダウンロード**] を選択します。

### 職務分離に反するアクセスを持つ、または持つことになるユーザーを特定する

アクセス パッケージの職務設定を分離することで、セキュリティ グループのメンバーであるユーザー、または既に 1 つのアクセス パッケージに割り当てられているユーザーが、互換性のないパッケージとしてマークすることで、別のアクセス パッケージを要求できないことを構成できます。 その後、互換性のないとして構成されているアクセス パッケージを表示 し、別のアクセス パッケージに互換性のないアクセス権を持つユーザーを一覧表示 。 また、Microsoft Entra 管理センターで、Microsoft Graph を使用して、または PowerShell を使用して、別のアクセスパッケージに互換性のないアクセス権をすでに持っているユーザーをリストすることもできます。

### アクセス パッケージのイベントを表示する

[Azure Monitor](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting) に監査ログ イベントを送信するように構成している場合は、組み込みのブックとカスタム ブックを使用して、Azure Monitorに保持されている監査ログを表示できます。

アクセス パッケージのイベントを表示するには、基になるAzure Monitor ワークスペース (詳細については、[Azure Monitorのログ データとワークスペースへのアクセスの管理](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/manage-access#azure-rbac)に関するページを参照) および次のいずれかのロールにアクセスできる必要があります。

- グローバル管理者
- セキュリティ管理者
- セキュリティ閲覧者
- レポート閲覧者
- アプリケーション管理者

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に少なくとも [Reports Reader](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader) としてサインインします。 Azure Monitor ワークスペースを含むリソース グループにアクセスできることを確認します。
2. **[Entra ID]**&gt;**[監視とヘルス]**&gt;**[ブック]** の順に移動します。
3. 複数のサブスクリプションがある場合は、ワークスペースが含まれているサブスクリプションを選択します。
4. サブスクリプションを選択した後、またはサブスクリプションが 1 つしかない場合は、 *Access Package Activity* という名前のブックを選択します。
5. そのブックで、時間範囲 (不明な場合 **は [すべて** ] に変更) を選択し、その期間中にアクティビティを持っていたすべてのアクセス パッケージのドロップダウン リストからアクセス パッケージ ID を選択します。 選択した時間範囲内に発生したアクセスパッケージに関連のあるイベントが表示されます。

    [Image: アクセス パッケージ イベントを表示する]

    各行には、時刻、アクセス パッケージ ID、操作の名前、オブジェクト ID、UPN、操作を開始したユーザーの表示名が含まれます。 この他の詳細は JSON に含まれています。

### エンタイトルメント管理によって行われなかったアプリケーション ロールの割り当ての履歴を表示する

[Azure Monitor](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting) に監査ログ イベントを送信するように構成している場合は、組み込みのブックとカスタム ブックを使用して、Azure Monitorに保持されている監査ログを表示できます。

アプリケーションのロール割り当てアクティビティ に関する ブックには、グローバル管理者がユーザーを直接アプリケーション ロールに割り当てた場合など、アクセス パッケージの割り当てによるものでないアプリケーション ロールの割り当て変更があるかどうかを示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に少なくとも [Reports Reader](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader) としてサインインします。 Azure Monitor ワークスペースを含むリソース グループにアクセスできることを確認します。
2. **[Entra ID]**&gt;**[監視とヘルス]**&gt;**[ブック]** の順に移動します。
3. 複数のサブスクリプションがある場合は、ワークスペースが含まれているサブスクリプションを選択します。
4. サブスクリプションを選択した後、またはサブスクリプションが 1 つしかない場合は、 *Access Package Activity* という名前のブックを選択します。

    [Image: アプリ ロールの割り当てを表示する]
5. エンタイトルメント アクティビティを省略することを選択した場合は、エンタイトルメント管理によって行われなかったアプリケーション ロールに対する変更のみが表示されます。 たとえば、グローバル管理者がアプリケーション ロールにユーザーを直接割り当てた場合、行が表示されます。

### アクセス パッケージのドリフトを表示する

アクセス パッケージの誤差レポートには、管理グループとエンタープライズ アプリケーションへのアクセスがエンタイトルメント管理ポリシーと一致しなくなった場所が表示されます。 このレポートを使用すると、アクセス パッケージの割り当てなしで直接リソースにアクセスできるユーザー/エージェント ID、および想定されるグループ メンバーシップまたはアプリケーション割り当てがないまま、アクティブなアクセス パッケージの割り当てを持つユーザー/エージェント ID を検索できます。

アクセス パッケージの誤差レポートを表示する前に、テナントにMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイートアドオン ライセンスがあることを確認します。

Microsoft Entra 管理センターでアクセス パッケージの誤差レポートを表示するには、次のいずれかのロールを使用します。

- グローバル管理者。
- ID ガバナンス管理者。
- ディレクトリ リーダー。
- レポート閲覧者。
- カタログ所有者。
- カタログ リーダー。

アクセス パッケージの誤差レポートをダウンロードするには、次のいずれかのロールを使用します。

- グローバル管理者。
- ID ガバナンス管理者。
- ディレクトリ リーダー。
- レポート閲覧者。

アクセス パッケージのドリフト レポートには、次の項目が含まれます。

- 対応するアクセス パッケージの割り当てがないメンバーを含む Microsoft Entra グループ
- 対応するアクセス パッケージの割り当てを持たないアプリケーション ロールの割り当てを持つエンタープライズ アプリケーション。
- 想定されるグループ メンバーシップまたはアプリケーションの割り当てが見つからないアクティブなアクセス パッケージの割り当て。

Microsoft Graphでアクセス パッケージのドリフトを確認するには、[List accessDriftSummary API](https://learn.microsoft.com/ja-jp/graph/api/accessdriftsummary-list?view=graph-rest-beta&preserve-view=true)を使用します。

Microsoft Entra 管理センターのアクセス パッケージのドリフトを確認するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**レポート**&gt;**アクセス ドリフト** に移動します。

    [Access Drift]\(アクセスドリフト\) ページには、タイムスタンプ **の時点のアクセス ドリフト データ** が表示され、ドリフトが検出されたリソースのみが一覧表示されます。 同じリソースが複数のカタログに含まれている場合、リソースはカタログごとに 1 回表示されます。
3. **検出されたドリフト**の概要とリソース テーブルを確認します。

    概要には、ドリフトが検出されたリソースの数が表示されます。 リソース テーブルは、[ **グループ]** タブと [ **アプリケーション]** タブに分かれています。 リソースまたはカタログ名で検索し、カタログでフィルター処理し、[ **リソース**]、[ **合計ドリフト]**、[ **未承認のアクセス]**、[ **アクセスがありません**]、および **[カタログ** ] 列を確認できます。

    基になるリソースを表示するには、[ **グループの表示** ] または **[アプリケーションの表示**] を選択します。
4. 特定のリソースを検索するか、テーブルからリソース名を選択してドリフトの詳細を開きます。
5. ドリフトの詳細ページで、選択したリソースに対してドリフトがあるユーザーを確認します。

    ドリフトの詳細はカテゴリ別にグループ化されます。

    - **不正アクセス**: ガバナンス ポリシーに準拠しないアクセスが許可されました。
    - **割り当ての不足**: アクセス パッケージを通じてアクセス権が付与されていますが、リソースにはそのアクセス権がありません。
    - **合計ドリフト**: 選択したリソースのすべてのアクセスの不一致。

    詳細テーブルには、ユーザー、アクセス パッケージ、予想されるアクセス パッケージ ロール、現在のMicrosoft Entra ロール、およびドリフト カテゴリが表示されます。 表示名またはロールで検索できます。
6. ドリフトを是正してください。

    承認されていないアクセスを修復するには、 [アクセス パッケージにユーザーを割り当てます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)。 アクセス パッケージ ピッカーは、選択したリソースのカタログにスコープが設定され、アクセス パッケージにリソースが含まれているかどうかを示します。 不足しているアクセスを修復するには、選択したユーザー [のアクセス パッケージの割り当てを再処理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reprocess-access-package-assignments) します。

    修復アクションを送信すると、変更がリソースに直接適用され、数分かかる場合があります。 ドリフト レポートはスケジュールに従って更新されるため、修復された行は次のレポートが更新されるまで変更されません。
7. アクセス ドリフトの詳細をエクスポートするには、[ **ダウンロード**] を選択します。

ダウンロードできるレポートには、テナント内のすべてのカタログにわたるドリフトが含まれます。 Microsoft Entra 管理センター内のダウンロードのスコープを 1 つのカタログにすることはできません。

現在、レポートは 1 日に 1 回程度更新されるため、データは最大 24 時間経過している可能性があります。 ページのタイムスタンプの時点のアクセス ドリフト データを参照して、結果の現在の状態を確認します。

アクセス パッケージの誤差レポートには、次の制限があります。

- エンタイトルメント管理とサード パーティ製アプリケーション、Azureロール、またはSharePoint サイトの間の誤差は含まれません。

### アプリケーションで孤立したアカウントまたはローカル アカウントを表示する

接続されているアプリケーション (Salesforce、SAP Cloud Identity Services など) の管理者は、アプリケーションにアカウントを手動で作成し、ガバナンス コントロールを回避できます。 アカウント検出機能を使用すると、アプリケーション内のすべてのユーザーのレポートを生成し、一致するMicrosoft Entra アカウントを持つユーザーと、アプリケーションに対してローカルなユーザーを 1 回のクリックで識別できます。 このレポートでは、アカウントがローカル アカウント、未割り当てユーザー、または割り当てられたユーザーとして分類されます。これにより、アンマネージド アクセスとアクセスの誤差を特定するのに役立ちます。 これにより、Microsoft Entraへのオンボードを簡略化しながら、承認されていないアクセスを定期的に監視することもできます。 詳細な手順については、「 [アカウント検出を使用してターゲット アプリケーションの ID を検出する」を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-reprocess-access-package-assignments"} -->
## エンタイトルメント管理でアクセス パッケージの割り当てを再処理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reprocess-access-package-assignments
- Summary: エンタイトルメント管理でアクセス パッケージの割り当てを再処理する方法について説明します。

アクセス パッケージ マネージャーは、再処理機能を使用して、アクセス パッケージ内のユーザーの元の割り当てを自動的に再評価して適用できます。 再処理によって、ユーザーは、リソースへのアクセスがエンタイトルメント管理外部での変更の影響を受けた場合にアクセス パッケージ要求プロセスを繰り返す必要がなくなります。

たとえば、ユーザーが手動でグループから削除されたために、そのユーザーが必要なリソースにアクセスできなくなる場合があります。

アクセス パッケージのリソースに対する外部の更新はエンタイトルメント管理によってブロックされないため、エンタイトルメント管理 UI ではこの変更は正確に表示されません。 そのため、ユーザーがもうリソースへのアクセス権を持っていなくても、ユーザーの割り当て状態は "配信済み" と表示されます。 ただし、ユーザーの割り当てが再処理された場合は、アクセス パッケージのリソースに再度追加されます。 再処理により、アクセス パッケージの割り当てが最新であること、ユーザーが必要なリソースのアクセス権を持っていること、および割り当てが UI に正確に反映されていることが確認されます。

この記事では、既存のアクセス パッケージ内の割り当てを再処理する方法について説明します。

Note

Microsoft Entra 管理センターでアクセス パッケージの割り当てを再処理するには、サインインしているユーザーが管理センターにアクセスできる必要があります。 Access パッケージの割り当てマネージャーなどのエンタイトルメント管理ロールは、エンタイトルメント管理内で割り当て管理アクションを承認しますが、それ自体では管理センターのテナント全体のアクセス設定を変更しません。 [**Microsoft Entra管理ポータルへのアクセスを制限する**] ユーザー設定が有効になっている場合は、委任されたユーザーが管理センターにアクセスできることを確認するか、承認されたプログラムによる方法を使用します。 この設定の詳細については、「 [既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」を参照してください。

### 前提条件

エンタイトルメント管理を使用し、ユーザーをアクセス パッケージに割り当てるには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス
- Enterprise Mobility + Security (EMS) E5 ライセンス

### 既存のアクセス パッケージを開いてユーザー割り当てを再処理する

"配信済み" 状態なのに、アクセス パッケージの一部であるリソースにアクセスできないユーザーがいる場合は、割り当てを再処理して、それらのユーザーをアクセス パッケージのリソースに再割り当てする必要がある可能性があります。 既存のアクセス パッケージの割り当てを再処理するには、次の手順に従ってください。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセス パッケージ**を参照します。
3. 左側の [アクセス パッケージ] ページで、再処理したいユーザー割り当てが含まれているアクセス パッケージを開きます。
4. 左側の [ **管理** ] の下にある [ **割り当て]** を選択します。

    [Image: Microsoft Entra 管理センターでのエンタイトルメント管理]
5. 再処理したい割り当てを持つユーザーをすべて選択します。
6. [ **再処理**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-reprocess-access-package-requests"} -->
## エンタイトルメント管理でアクセス パッケージの要求を再処理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reprocess-access-package-requests
- Summary: エンタイトルメント管理でアクセス パッケージの要求を再処理する方法について説明します。

アクセス パッケージ マネージャーは、再処理機能を使用して、いつでもユーザーのアクセス パッケージへのアクセスの要求を自動的に再試行できます。 再処理によって、リソースへのアクセスが正常にプロビジョニングされていない場合に、ユーザーがアクセス パッケージ要求プロセスを繰り返す必要がなくなります。

注記

元の要求が完了した時点から最大 14 日間、要求を再処理できます。 14 日より前に完了した要求の場合、ユーザーは、MyAccess でキャンセルして新しい要求を行う必要があります。

この記事では、既存のアクセス パッケージへの要求を再処理する方法について説明します。

### 前提条件

エンタイトルメント管理を使用し、ユーザーをアクセス パッケージに割り当てるには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

### 既存のアクセス パッケージを開いてユーザー要求を再処理する

要求が "一部配信済み" または "失敗" の状態にある一連のユーザーがいる場合は、それらの要求の一部を再処理する必要がある場合があります。 既存のアクセス パッケージへの要求を再処理するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] で、\*\* アクセス パッケージを開きます。
4. 左側の **[管理]** の下にある **[要求]** を選択します。
5. 再処理する要求を持つすべてのユーザーを選択します。
6. **[再処理]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-request-access"} -->
## アクセス パッケージを要求する - エンタイトルメント管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access
- Summary: マイ アクセス ポータルを使用して、Microsoft Entra エンタイトルメント管理のアクセス パッケージへのアクセスを要求する方法を学習します。

エンタイトルメント管理では、アクセス パッケージにより、そのアクセス パッケージの有効期間中のアクセスを自動的に管理するリソースとポリシーの 1 回限りのセットアップが可能になります。

アクセス パッケージ マネージャーは、アクセス パッケージにアクセスするにはユーザーの承認を必要とするポリシーを構成できます。 アクセス パッケージへのアクセスが必要なユーザーは、アクセスを取得するための要求を送信できます。 この記事では、アクセス要求を送信する方法について説明します。

### マイ アクセス ポータルにサインインする

最初の手順は、アクセス パッケージへのアクセスを要求できる、マイ アクセス ポータルにサインインすることです。

**前提条件ロール:** ロールは必要ありませんが、ユーザーはアクセス パッケージのスコープに含まれている必要があります。

1. 別の組織と連携する場合は、使用しているプロジェクトまたはビジネス マネージャーからのメールまたはメッセージを探します。 このメールに、使用したいアクセス パッケージへのリンクが記載されています。 リンクは `myaccess` で始まり、ディレクトリ ヒントを含み、アクセス パッケージ ID で終了します。 米国政府の場合、代わりにドメインが `https://myaccess.microsoft.us` になることがあります。 リンクを開きます。

    `https://myaccess.microsoft.com/@<directory_hint>#/access-packages/<access_package_id>`

    注

    ディレクトリ ヒント リンクを使用してマイ アクセスにサインインする場合は、サインイン資格情報を使用して再認証する必要があります。
2. アクセスが必要な組織内のリソースがわかっている場合は、 `https://myaccess.microsoft.com` でマイ アクセスを起動するか、米国政府の場合は `https://myaccess.microsoft.us` を起動して、そのリソースで acecss パッケージを検索して要求できます。
3. マイ アクセス ポータルにサインインします。

    必ず、組織 (職場または学校) のアカウントを使用してください。 わからない場合は、プロジェクトまたはビジネス マネージャーに確認してください。

### アクセス パッケージを要求する

マイ アクセス ポータルでアクセス パッケージを見つけたら、自分、直接の従業員、またはエージェントのいずれかの要求を送信できます。

**前提条件ロール:** ロールは必要ありませんが、ユーザーはアクセス パッケージのスコープに含まれている必要があります。

1. リストでアクセス パッケージを見つけます。 特定のアクセス パッケージのリンクを受け取っていない場合は、検索文字列を入力して検索できます。 名前、説明、またはリソースで検索できます。
2. アクセスを要求するには、行を選ぶか、**[要求]** を選びます。
3. [要求の詳細] ウィンドウで、自分自身、直属の従業員、または代理人のためにアクセス パッケージを要求するかどうかを選択します。 [Image: パッケージを要求しているマネージャーのスクリーンショット。]
4. アクセス パッケージの詳細を確認し、**[続行]** を選びます。
5. 質問に回答し、要求を正当化するビジネス上の理由を提供することが必要な場合があります。 回答する必要がある質問がある場合は、各フィールドに回答を入力します。
6. **[業務上の正当な理由]** ボックスが表示された場合は、アクセスを必要とする正当な理由を入力します。
7. **[一定期間の要求ですか?]** トグルを設定して、一定期間のアクセス パッケージへのアクセスを要求します。

    1. アクセスを受け取るユーザーまたはエージェントが無期限にアクセスを必要とする場合は、**[特定の期間の要求?]** トグルを **[いいえ]** に設定します。
    2. アクセス権を受け取る担当者またはエージェントが特定の期間だけアクセスする必要がある場合は、**特定の期間を要求しますか？** トグルを **はい** に設定します。 次に、アクセスの開始日と終了日を指定します。

        [Image: マイ アクセス ポータル - アクセスを要求する]
8. 完了したら、**[要求の送信]** を選んで要求を送信します。
9. **[要求の履歴]** を選択して、要求と状態の一覧を表示します。

    アクセス パッケージに承認が必要な場合、要求はこの時点で承認待ち状態になります。

#### ポリシーの選択

適用されるポリシーが複数あるアクセス パッケージへのアクセスを要求する場合は、ポリシーの選択を求められることがあります。 たとえば、アクセス パッケージ マネージャーは、従業員の 2 つのグループ用に 2 つのポリシーを使ってアクセス パッケージを構成する場合があります。 最初のポリシーでは、60 日間アクセスを許可し、承認を要求する場合があります。 2 番目のポリシーでは、2 日間アクセスを許可し、承認を要求しない場合があります。 このシナリオが発生した場合は、使用するポリシーを選択する必要があります。

[Image: マイ アクセス ポータル - アクセスを要求する - 複数のポリシー]

#### 要求元情報を入力する

アクセス パッケージへのアクセスを要求できます。その場合、アクセス パッケージへのアクセスが許可されるためには、その前に、業務上の正当な理由および追加の要求元情報が必要になります。 アクセス パッケージにアクセスするために必要なすべての要求元情報を記入します。

[Image: マイ アクセス ポータル - アクセスを要求する]

管理者が従業員に代わってアクセスを要求している場合は、従業員に代わって要求元情報セクションにも入力することに注意してください。

[Image: 質問を求めているマネージャーのスクリーンショット。]

このプロセスの詳細については、「[他のユーザーに代わってアクセス パッケージを要求する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf)」を参照してください。

注

追加の要求元情報の一部に、値が事前に設定されている場合があります。 これは通常、前の要求または他のプロセスから、アカウントに属性情報が既に設定されている場合に発生します。 これらの値は、選択したポリシーの設定に応じて、編集可能である場合とそうでない場合があります。

### 延長を要請する

アクセス パッケージ ポリシーで延長が許可されている場合は、アクセス パッケージの割り当てが期限切れになる前の 14 日間にのみ延長を要求できます。 これより前に延長を要求することはできません。

### 要求を再送信する

アクセス パッケージへのアクセスを要求すると、要求が拒否されたり、承認者が時間内に応答しない場合は、要求が期限切れになったりすることがあります。 アクセスが必要な場合は、再試行して、要求を再送信することができます。 次の手順では、アクセス要求を再送信する方法について説明します。

**前提条件ロール:** なし(テナントで承認されたユーザーであること以外)

1. **マイ アクセス** ポータルにサインインします。
2. 左側のナビゲーション メニューから **[要求の履歴]** を選択します。
3. 再送信している要求の対象のアクセス パッケージを検索します。
4. チェック マークを選択して、アクセス パッケージを選択します。
5. 選んだアクセス パッケージの青い **[表示]** リンクを選びます。

    [Image: アクセス パッケージと [表示] リンクを選択します]

    ペインが開き、アクセス パッケージの要求の履歴が表示されます。

    [Image: [再送信] ボタンを選択する]
6. ペインの下部にある **[再送信]** ボタンを選択します。

### 要求を取り消す

アクセス要求を送信し、要求がまだ**承認待ち**状態の場合、要求を取り消すことができます。

**事前に必要なロール:** 要求元

1. マイ アクセス ポータルの **[要求の履歴]** を選んで、要求と状態の一覧を表示します。
2. 取り消したい要求の **[表示]** リンクを選択します。
3. 要求が**承認待ち**状態のままになっている場合は、**[要求の取り消し]** を選択して要求を取り消すことができます。

    [Image: マイ アクセス ポータル - 要求の取り消し]
4. **[要求の履歴]** を選択して、要求が取り消されたことを確認します。

### 保留中の要求の承認者情報を表示する

承認者の詳細を表示するようにアクセス パッケージが構成されている場合は、保留中の要求に対して承認者が誰であるかを表示できます。

**事前に必要なロール:** 要求元

1. マイ アクセス ポータルの **[要求の履歴]** を選んで、要求と状態の一覧を表示します。
2. 承認待ちの要求の **[表示]** リンクを選択します。
3. 要求の詳細パネルで、承認待ちの状態から**詳細**を選択します。 アクセス パッケージ ポリシーで許可されている場合は、承認者情報が表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-request-approve"} -->
## アクセス要求を承認または拒否する - エンタイトルメント管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve
- Summary: マイ アクセス ポータルを使用して、Microsoft Entraエンタイトルメント管理でアクセス パッケージへの要求を承認または拒否する方法について説明します。

エンタイトルメント管理では、アクセス パッケージの承認を要求し、1 人または複数の承認者を選択するようにポリシーを構成することができます。 この記事では、指定された承認者がアクセス パッケージの要求をどのように承認または拒否できるかについて説明します。

### 要求を開く

アクセス要求を承認または拒否する最初の手順は、承認待ちのアクセス要求を見つけて開くことです。 アクセス要求を開く方法は 2 つあります。

**事前に必要なロール:** 承認者

1. 要求の承認または拒否を求める電子メールをMicrosoft Azureから探します。 電子メールの例を次に示します。

    [Image: アクセス パッケージに対する要求を承認するよう求めるメール]
2. **[Approve or deny request](https://learn.microsoft.com/ja-jp/entra/id-governance/要求を承認または拒否する)** リンクを選択して、アクセス要求を開きます。
3. マイ アクセス ポータルにサインインします。

メールが届いていない場合は、これらの手順に従って、承認待ちのアクセス要求を見つけることができます。

1. https://myaccess.microsoft.com でマイ アクセス ポータルにサインインします。 米国政府の場合、マイ アクセス ポータルのリンクのドメインは `myaccess.microsoft.us` になります。
2. 左側のニューで、**[承認]** を選択して、承認待ちのアクセス要求のリストを表示します。
3. **[保留中]** タブで、要求を見つけます。

手記

要求を承認するメールが表示されない場合は、アクセス パッケージに通知が無効になっていないことを確認してください。

### 質問に対する要求元の回答を表示する

1. マイ アクセスの **[承認]** タブに移動します。
2. 承認する要求に移動し、**[詳細]** を選択します。 決定する準備ができている場合は、**[承認]** または **[拒否]** を選択することもできます。
3. **[要求の詳細]** を選択します。

    [Image: マイ アクセス ポータル - アクセス要求 - [要求の詳細] のクリック]
4. 要求の **詳細** ページには、要求を行ったユーザーや、自分用か他のユーザー用かなど、要求に関する基本情報が表示されます。 [他の ID に対するアクセスの要求の詳細については、他の ID に代わってアクセス パッケージを要求する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf) を参照してください。
5. 要求元が指定した情報は、パネルの下部に表示されます。

    [Image: 要求の詳細を示すスクリーンショット]
6. 要求元が指定した情報に基づいて、要求を承認または拒否することができます。 ガイダンスについては、「要求を承認または拒否する」の手順を参照してください。

### 要求を承認または拒否する

承認待ちのアクセス要求を開いた後、承認または拒否の決定に役立つ詳細を確認することができます。

**事前に必要なロール:** 承認者

1. **[表示]** リンクを選択して、[アクセス要求] ウィンドウを開きます。
2. **[詳細]** を選択して、アクセス要求の詳細を確認します。

    詳細には、ID の名前、組織、アクセスの開始日と終了日 (指定されている場合)、業務上の正当な理由、要求が送信された日時、および要求の有効期限が含まれます。
3. **[承認]** または **[拒否]** を選びます。
4. 必要に応じて、理由を入力します。

    [Image: 要求を承認または拒否するページを示すスクリーンショット。]
5. **[送信]** を選択して、決定を送信します。

    ポリシーがステージ内の複数の承認者によって構成されている場合は、1 人の承認者のみが承認待ちに関する決定を行う必要があります。 承認者がアクセス要求に対する決定を送信した後、要求は完了し、他の承認者は要求を承認することも拒否することもできなくなります。 他の承認者は、マイ アクセス ポータルで要求に関する決定と決定者を確認することができます。

    ステージで構成されたステージ内の承認者がアクセス要求を承認または拒否できない場合、要求は、構成された要求期間の後に期限切れになります。 ユーザーには、アクセス要求の有効期限が切れたことと、アクセス要求を再送信する必要があることが通知されます。

### 要求を取り消す

Microsoft Entra ID ガバナンスを持つユーザーは、以前に承認したアクセス要求の承認を元に戻すことができます。 これにより承認が取り消され、要求者はアクセス パッケージにアクセスできなくなります。

**必要なロール:** Microsoft Entra ID ガバナンス ライセンスを持つ承認者

1. [マイ アクセス] で、[**承認]**&gt;**[履歴]**を選択します。
2. 決定を取り消す承認済みの要求を選択します。
3. [ **削除]** を選択して、アクセス パッケージへの ID のアクセス権を削除します。 決定を取り消す理由を含めます。
4. 「**を選択」し、「** を削除」して決定を送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-request-behalf"} -->
## 他のIDに代わってアクセスパッケージを要求する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf
- Summary: この記事では、マネージャーが自分が所有する ID、スポンサー、または報告している ID の要求を承認または拒否できるように、access パッケージを設定する方法について説明します。

エンタイトルメント管理を使用すると、管理者はaccess パッケージを作成して組織のリソースを管理できます。 管理者は、access パッケージに ID を直接割り当てるか、ユーザーとグループ メンバーがaccessを要求できるようにするaccess パッケージ ポリシーを構成できます。 セルフサービス プロセスを作成するオプションは、特に組織がより多くの従業員をスケーリングして雇用する場合に便利です。 ただし、組織に参加する新しい従業員は、自分が何にアクセスする必要があるのか、またそのアクセスをどのように要求できるのかを常に把握しているとは限りません。 この場合、新しい従業員はマネージャーに頼って、アクセスリクエストのプロセスを案内してもらうことになります。 マネージャーは、新しい従業員が要求プロセスを通過することなく、従業員のためにアクセスパッケージを要求できるため、オンボーディングをより迅速かつシームレスにすることができます。 管理者がこの機能を有効にするには、管理者が従業員に代わってaccessを要求できるaccess パッケージ ポリシーを設定するときにオプションを選択できます。

セルフサービス要求フローを拡張して、アイデンティティに代わって要求を許可することで、ユーザーが必要なリソースにタイムリーにアクセスできるようになり、生産性が向上します。

### 従業員に代わって要求するマネージャー向けのシナリオ

組織が毎年何百人もの新入社員を雇用しており、My Access のリソースのaccessを要求する方法など、IT プロセスに関する新入社員のトレーニングを任されているとします。 トレーニング セッションは毎月初めだけなので、月の後半に入社する新入社員のマネージャーは、しばしば臨時のトレーニングを利用します。 これはますます一般的になっています。

新入社員が組織の最初の週または数週間にaccessを要求する方法を確実に把握できるように、多数のアドホック トレーニング セッションを実施する代わりに、マネージャーが従業員に代わってaccessを要求できるようにするaccessパッケージ ポリシーを設定できます。

マネージャーは、IT トレーニングを受けていない新入社員に代わってaccessを要求できるようになりました。 これにより、従業員は 1 日目に開始するために必要なツールとリソースを確保でき、accessを待ったり、自分で要求プロセスを移動したりする必要がないため、新入社員の満足度が向上します。

### 他のユーザーに代わって要求するユーザーのシナリオ

従業員、請負業者、または外部コラボレーターを含むプロジェクトをリードしているとします。 各ユーザーが必要とするリソースは既にわかっていますが、一部の参加者はマイ アクセスや組織のアクセス要求プロセスに慣れていない可能性があります。 すべてのユーザーに自分の要求を送信するように依頼すると、特にプロジェクトを迅速に開始する必要がある場合に、混乱や遅延が発生する可能性があります。 代わりに、組織は、プロジェクト リーダー、チーム コーディネーター、ヘルプ デスク担当者などの指定されたユーザーが他のユーザーに代わってアクセスを要求できるようにするアクセス パッケージ ポリシーを設定できます。 これにより、アクセスが必要なユーザーを選択し、適切なアクセス パッケージを選択し、必要な要求の詳細を指定できます。 要求は引き続きポリシーで定義されている承認およびアクセス ライフサイクル プロセスに従い、組織が監視を維持しながらユーザーのエクスペリエンスを容易にするのに役立ちます

### エージェント ID に代わって要求するシナリオ

管理者が自分またはスポンサーのエージェント ID に代わって要求できることも、他の ID に代わって access パッケージを要求するためのもう 1 つの重要なシナリオです。 エージェント ID 用のアクセス パッケージを要求できる機能により、環境内であなたに代わって作業するエージェントが、業務に必要なアクセス権を持っていることを確認できますが、それ以上のアクセスは制限されます。 エージェントの管理の詳細については、[Microsoft Entra のエージェント管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent) を参照してください。

### 前提条件

組織のユーザーがこの機能を使うには、Microsoft Entra ID ガバナンス または Microsoft Entra スイート のサブスクリプションが必要です。 この機能に含まれる一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

Note

代理要求機能を使用するには、マネージャー/ユーザー (リクエスタ) と従業員/ユーザー (ターゲット) の両方にMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイートのライセンスが必要です。

#### エージェント ID の代理で要求するためのライセンス要件

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### 要求に代わって許可するアクセス パッケージ ポリシーを構成する

既存のaccess パッケージに対して要求に代わって許可するポリシーを編集するには、次の手順に従います。

1. 少なくとも [Identity Governance Administrator](https://entra.microsoft.com) として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ** に移動します。
3. 要求に対してセットアップするアクセスパッケージを選択します。
4. 編集するポリシーを選択するか、新しいポリシーを作成します。
5. [ **要求** ] タブの [ **アクセスを要求できる** ユーザー] セクションで、このアクセス パッケージを要求する資格のあるユーザーを選択します。 **マネージャー**を選択すると、マネージャーは従業員に代わって要求を行うことができます。 **ディレクトリで [ユーザー**] を選択すると、そのユーザーがディレクトリ内にいる限り、組織内の他のユーザーに代わって要求を行うことができます。[Image: アクセス パッケージの代理要求ポリシーを編集している画面のスクリーンショット。]
6. ポリシーを保存します。

### 従業員に代わってaccess パッケージを要求する

マネージャーは、次の手順を実行して、直接レポートのaccess パッケージを要求できます。

1. https://myaccess.microsoft.com でマイ Access ポータルにサインインします。 米国政府機関の場合、My Access ポータルリンクのドメインは `myaccess.microsoft.us` です。
2. [マイ Access ポータル] ページで、**Access パッケージ**を選択します。
3. [Access パッケージ] ページで、直接レポートを要求するaccess パッケージを見つけて、**Request** を選択します。
4. [要求] ウィンドウの [ **要求の詳細**] で、[ **他のユーザー**への要求] を選択します。 [Image: 直接従業員のアクセス パッケージを要求しているマネージャーのスクリーンショット。]
5. 直接レポートのaccess パッケージを要求するために必要な追加情報を入力します。 [Image: 直属の部下のアクセス パッケージを申請する際の申請理由に関する質問のスクリーンショット。]
6. **[要求の送信]** を選択します。

### マネージャーが従業員に代わって要求したアクセスを承認する

マネージャーとして従業員に代わってaccess パッケージを承認するには、次の手順に従ってaccessを承認します。

1. https://myaccess.microsoft.com でマイ Access ポータルにサインインします。 米国政府機関の場合、My Access ポータルリンクのドメインは `myaccess.microsoft.us` です。
2. 左側のメニューで **Approvals** を選択して、承認待ちのaccess要求の一覧を表示します。
3. **[保留中]** タブで、要求を見つけます。 [Image: My Access の保留中の承認要求のスクリーンショット。]
4. 従業員に代わっての要求を承認または拒否します。

### マイ Access ポータルを使用してチームの割り当てを管理する

管理者が機能を有効にした場合、要求を代行するポリシーをサポートするアクセス パッケージの割り当てを、個人用のマイ アクセス ポータルを使用して直属の部下のアクセス パッケージの割り当てを管理することもできます。 管理機能は次のとおりです。

- すべての直属の部下のアクティブなアクセスパッケージの割り当てを表示する機能。
- ポリシーが要求に代わってサポートしている場合に、レポートの割り当てを削除する機能。

Note

このマイ アクセス エクスペリエンスは、アクセス パッケージ ポリシーとマイ アクセス設定で代理要求がサポートされている場合に、直属のレポートのアクセス パッケージの割り当てを管理するマネージャー向けです。 アクセス パッケージ割り当てマネージャーなどの、委任されたエンタイトルメント管理ロールに関する管理者による割り当て管理タスクは、Microsoft Entra 管理センターまたは承認されたプログラムによる方法を使用して実行されます。 マイ Access ポータルでチームを管理する前に、次の手順を実行してチームの管理設定が構成されていることを確認します。

1. 少なくとも [Identity Governance Administrator](https://entra.microsoft.com) として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) にサインインします。
    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者とAccess package managerが含まれます。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**制御構成**を参照します。
3. [コントロールの構成] ページで、[エンドユーザー向けのマイアクセス設定] カードで **view settings** を選択します。 [Image: エンド ユーザー向けの My Access 設定カードのスクリーンショット。]
4. エンドユーザー設定ページで、**[直属部下のアクセス パッケージ割り当てを表示 (プレビュー)]** にチェックマークが入っていることを確認してください。 [Image: My Access を使用するエンド ユーザーの設定のスクリーンショット。]
5. **保存** を選択します。 この設定を有効にした状態で、次の手順を実行して、マイ Access ポータルを使用してチームの割り当てを管理します。
6. access パッケージの割り当てを管理するチームの直接マネージャーとして、https://myaccess.microsoft.com のマイ Access ポータルにサインインします。 米国政府機関の場合、My Access ポータルリンクのドメインは `myaccess.microsoft.us` です。
7. 左側のメニューで [ **チームの管理** ] を選択すると、直属の部下の一覧が表示されます。 [Image: [チームの管理] ページのチーム メンバーの一覧のスクリーンショット。]
8. 従業員を選択して、割り当ての一覧を表示します。
9. [割り当て] ページには、現在のアクセスパッケージ割り当ての一覧が表示されます。 **Remove access** を選択して、ユーザーに対する特定のaccess パッケージの割り当てを終了することもできます。 [Image: マイ アクセス ポータルでのチームの管理のスクリーンショット。]

### エージェント ID に代わってアクセス パッケージを要求する

エージェント ID の所有者またはスポンサーは、次の手順を実行して、そのエージェント ID のaccess パッケージを要求できます。

1. https://myaccess.microsoft.com でマイ Access ポータルにサインインします。
2. [マイ Access ポータル] ページで、**Access パッケージ**を選択します。
3. [Access パッケージ] ページで、エージェント ID を要求するaccess パッケージを見つけて、**Request** を選択します。
4. [Request]\(要求\) ウィンドウの [ **Request details**]\(要求の詳細\) で、[ **Requesting for Sponsored agent]\(スポンサー付きエージェントの要求** \) または **[所有しているエージェントの要求**] を選択します。
5. エージェント ID を選択し、[ **続行**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-roles"} -->
## Microsoft Entra ロールを割り当てる - エンタイトルメント管理 (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles
- Summary: アクセス パッケージを使用してMicrosoft Entraロールを割り当てる方法について説明します。

エンタイトルメント管理では、アプリケーション、SharePoint サイト、グループ、Teams など、さまざまなリソースの種類のアクセス ライフサイクルがサポートされます。 ID には、特定の方法でこれらのリソースを利用するための追加のアクセス許可が必要な場合があります。 たとえば、ID は組織のPower BI ダッシュボードにアクセスできる必要がありますが、組織全体のメトリックを表示するにはPower BI管理者ロールが必要な場合があります。 ロール割り当て可能なグループなど、他のMicrosoft Entra ID機能では、これらのMicrosoft Entraロールの割り当てがサポートされる場合がありますが、これらのメソッドを介して付与されるアクセスはあまり明示的ではありません。 たとえば、ID のロールの割り当てを直接管理するのではなく、グループのメンバーシップを管理します。

従業員とゲストにMicrosoft Entraロールを割り当てることで、エンタイトルメント管理を使用して ID の権利を調べて、その ID に割り当てられているロールをすばやく特定できます。 アクセス パッケージにリソースとしてMicrosoft Entra ロールを含める場合は、そのロールの割り当てが "*割り当て可能*" か "*active*" かを指定することもできます。

アクセス パッケージとカタログを使用してMicrosoft Entraロールを割り当てると、ロールの割り当てを大規模に効率的に管理し、ロールの割り当てのライフサイクルを向上させることができます。

注

セキュリティ強化に向けた継続的な取り組みの一環として、エンタイトルメント管理アクセス パッケージのMicrosoft Entraロールのプレビュー機能が進化しています。 今後、エンタイトルメント管理では、アクセス パッケージに特権アクセス許可のないMicrosoft Entraロールのみを含めることができます。 特権アクセス許可を持つロールは、**Privileged Identity Management** を使用して管理する必要があります。 特権組み込みロールの詳細については、 [ロールリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#all-roles)。 特権ロールは、参照内で **特権** としてラベル付けされます。

注

Microsoft Entra ロールをカタログに割り当てると、そのアクセス制御とガバナンス制御が変更される可能性があります。

### アクセス パッケージを使用した Microsoft Entra のロール割り当てシナリオ

組織が最近、サポート チームに 50 人の新入社員を雇用し、あなたは、これらの新入社員に必要なリソースへのアクセス権を付与する必要があるとします。 これらの従業員は、サポート グループと特定のサポート関連アプリケーションにアクセスする必要があります。 彼らが仕事をするためには、*Helpdesk Administrator* ロールを含む 3 つの Microsoft Entra ロールが必要です。 50 人の各従業員をすべてのリソースとロールに個別に割り当てる代わりに、SharePoint サイト、グループ、および特定のMicrosoft Entraロールを含むアクセス パッケージを設定できます。 その後、マネージャーを承認者にするようにアクセス パッケージを構成し、リンクをサポート チームと共有できます。

[Image: 新しいアクセス パッケージにリソース ロールを追加するスクリーンショット。]

これで、サポート チームに参加する新しいメンバーは、[マイ アクセス] でこのアクセス パッケージへのアクセスを要求し、マネージャーが要求を承認するとすぐに必要なすべてにアクセスできるようになります。 サポート チームはグローバルに拡大し、最大 1,000 人の新入社員を雇用することを計画していますが、それぞれをアクセス パッケージに手動で割り当てる必要がなくなったため、これにより時間とエネルギーを節約できます。

#### PIM アクセスに関する注意事項:

注

Privileged Identity Managementを使用して、昇格されたアクセス許可を必要とするタスクを実行するユーザーに Just-In-Time アクセスを提供することをお勧めします。 これらのアクセス許可は、[Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)のドキュメントで"特権" としてタグ付けされたMicrosoft Entraロールを通じて提供されます。 エンタイトルメント管理は、ユーザーにリソースのバンドルを割り当てるのに適しています。リソースのバンドルには、Microsoft Entraロールを含めることができます。このロールは、ジョブを実行するために必要です。 アクセス パッケージに割り当てられているユーザーは、より長期間リソースにアクセスできる傾向があります。 Privileged Identity Managementを使用して高い特権を持つロールを管理することをお勧めしますが、エンタイトルメント管理のアクセス パッケージを使用して、これらのロールの資格を設定できます。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイートライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

注

Microsoft Entraロールをカタログに追加するには、グローバル管理者またはカタログ所有者アクセス許可を持つ特権ロール管理者である必要があります。 Microsoft Entra ロールがカタログに追加されると、Identity Governance Administrators および Access Package Manager は、そのMicrosoft Entra ロールを含むアクセス パッケージを作成できます。アクセス パッケージを管理するアクセス許可を持つ他のユーザーは、そのMicrosoft Entraロールにユーザーを割り当てることができます。 同様に、エンタイトルメント管理に必要なアクセス許可を備えるグローバル管理者または特権ロール管理者のロールを持たない限り、EntitlementManagement.RW.All のアクセス許可を持つアプリケーションは、カタログに Microsoft Entra ロールを追加できません。

### Microsoft Entra ロールをリソースとしてアクセス パッケージに追加する

以下の手順に従って、既存のアクセス パッケージとは互換性のないグループまたはその他のアクセス パッケージの一覧を変更します。

1. カタログ所有者のアクセス許可を持つ [Microsoft Entra 管理センター](https://entra.microsoft.com)[Global Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) または [Privileged Role Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator) としてサインインします。
2. **ID ガバナンス**&gt;**権利管理**&gt;**アクセスパッケージ**を参照します。
3. [アクセス パッケージ] ページで、リソース ロールを追加するアクセス パッケージを開き、[ **リソース ロール**] を選択します。
4. **アクセス パッケージへのリソース ロールの追加ページ**で、**Microsoft Entra ロール (プレビュー)** を選択して、[Microsoft Entra ロールの選択] ウィンドウを開きます。
5. アクセス パッケージに含めるMicrosoft Entraロールを選択します。 [Image: アクセス パッケージのロールの選択のスクリーンショット。]
6. [ **ロール** ] ボックスの一覧で、[ **資格のあるメンバー** ] または [ **アクティブ なメンバー**] を選択します。 [Image: アクセス パッケージでリソースの役割を選択するスクリーンショット。]
7. **追加** を選択します。

注

**Eligible** を選択すると、ユーザーはそのロールの対象となり、Microsoft Entra 管理センターのPrivileged Identity Managementを使用して割り当てをアクティブ化できます。 **[アクティブ]** を選択した場合、ユーザーはアクセス パッケージにアクセスできなくなるまでアクティブなロールの割り当てを受け取ります。 *"privileged"* としてタグ付けされたMicrosoft Entraロールの場合は、**Eligible** のみを選択できます。 特権ロールの一覧については、[Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)を参照してください。

### Microsoft Entra ロールをリソースとしてアクセス パッケージにプログラムで追加する

Microsoft Graphを使用して、Microsoft Entra ロールをリソース ロールとしてアクセス パッケージに追加できます。 委任されたアクセス許可を使用する場合、カタログにロールを追加するユーザーは、カタログ所有者アクセス許可を持つグローバル管理者または特権ロール管理者である必要があります。 `Entitlement Management.ReadWrite.All` アクセス許可を持つアプリケーションは、グローバル管理者もしくは特権ロール管理者のアクセス許可を持っていない限り、カタログにMicrosoft Entraのロールを追加できません。

注

これらの操作を実行するには、委任された `EntitlementManagement.ReadWrite.All` アクセス許可では不十分です。

#### Graph を使用してアクセス パッケージにリソースとしてMicrosoft Entra ロールを追加する

まず、[Create accessPackageResourceRequest](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-resourcerequests?tabs=http) を呼び出して、Microsoft Entra ロールをリソースとしてカタログに追加します。

次に、そのMicrosoft Entraロールをリソース ロールとしてアクセス パッケージに追加するには、[Create resourceRoleScope](https://learn.microsoft.com/ja-jp/graph/api/accesspackage-post-resourcerolescopes?tabs=http) に次のペイロードを使用します。

```json
{
    "role": {
        "originId": "Eligible",
        "displayName": "Eligible Member",
        "originSystem": "DirectoryRole",
        "resource": {
            "id": "ea036095-57a6-4c90-a640-013edf151eb1"
        }
    },
    "scope": {
        "description": "Root Scope",
        "displayName": "Root",
        "isRootScope": true,
        "originSystem": "DirectoryRole",
        "originId": "c4e39bd9-1100-46d3-8c65-fb160da0071f"
    }
}
```

#### PowerShell を使用してアクセス パッケージにリソースとしてMicrosoft Entra ロールを追加する

また、Microsoft Entra ロールを、[Microsoft Graph Identity Governance 用 PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/2.15.0) モジュール バージョン 1.16.0 以降のコマンドレットを使用して、PowerShell のアクセス パッケージのリソース ロールとして追加することもできます。

次のスクリプトは、Microsoft Entra ロールをリソース ロールとしてアクセス パッケージに追加する方法を示しています。 これは、カタログ内にリソースとしてMicrosoft Entraロールがあることを前提としています。

まず、アクセス パッケージに含めるカタログの ID、そのカタログ内のリソース、およびそのスコープとロールの ID を取得します。 次の例のようなスクリプトを使用します。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$catalog = Get-MgEntitlementManagementCatalog -Filter "displayName eq 'Entra Admins'" -All
if ($catalog -eq $null) { throw "catalog not found" }
$rsc = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $catalog.id -Filter "originSystem eq 'DirectoryRole'" -ExpandProperty scopes
if ($rsc -eq $null) { throw "resource not found" }
$filt = "(id eq '" + $rsc.Id + "')"
$rrs = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $catalog.id -Filter $filt -ExpandProperty roles,scopes
```

次に、そのリソースからアクセス パッケージにMicrosoft Entra ロールを割り当てます。 たとえば、先ほど返されたリソースの 1 番目のリソース ロールをアクセス パッケージのリソース ロールとして含める場合は、次のようなスクリプトを使います。

```powershell
$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"

$rparams = @{
    role = @{
        id =  $rrs.Roles[0].Id
        displayName =  $rrs.Roles[0].DisplayName
        description =  $rrs.Roles[0].Description
        originSystem =  $rrs.Roles[0].OriginSystem
        originId =  $rrs.Roles[0].OriginId
        resource = @{
            id = $rrs.Id
            originId = $rrs.OriginId
            originSystem = $rrs.OriginSystem
        }
    }
    scope = @{
        id = $rsc.Scopes[0].Id
        originId = $rsc.Scopes[0].OriginId
        originSystem = $rsc.Scopes[0].OriginSystem
    }
}

New-MgEntitlementManagementAccessPackageResourceRoleScope -AccessPackageId $apid -BodyParameter $rparams
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-sap-ac-integration"} -->
## Microsoft Entra SAP Access Control 統合 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-ac-integration
- Summary: SAP Access Control (SAP AC/GRC) をMicrosoft Entra ID ガバナンスと統合して、ユーザーがエンタイトルメント管理アクセス パッケージを通じて SAP ビジネス ロールを要求できるようにする方法について説明します。

Microsoft Entra ID ガバナンス は、SAP ガバナンス、リスク、コンプライアンス ソリューション (SAP GRC) の一部である SAP Access Control (SAP AC) と統合されるため、Microsoft Entra から SAP アクセスを管理できます。 この統合により、SAP ビジネス ロールをエンタイトルメント管理カタログのリソースとして追加し、ユーザーが Microsoft Entra アクセス パッケージを通じて要求できるようにしますが、SAP AC は引き続き独自の承認、リスク分析、プロビジョニング ワークフローを実行します。

この統合により、次のことが可能になります。

- SAP AC ビジネス ロールをエンタイトルメント管理カタログのリソースとして追加します。
- ユーザーが Microsoft Entra アクセス パッケージとマイ アクセス ポータルを使用して SAP アクセスを要求できるようにします。
- SAP AC を SAP 側の承認とプロビジョニングの記録システムとして保持します。
- SAP 要求の結果をMicrosoft Entraに反映して、割り当ての状態に SAP の結果が反映されるようにします。

Microsoft Entra ではアクセスを*誰が要求できるのか*を定義して管理し、SAP AC では SAP 内の要求を*実行*し、SAP Business Technology Platform (BTP) ではこの 2 つをセキュアでコントロールされた方法で結び付けます。

Important

Microsoft Entra SAP AC 統合は現在プレビュー段階です。 ベータ版、プレビュー版、または一般公開されていないMicrosoft Entra機能に適用される法的条件については、Microsoft Azure プレビューの[追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)を参照してください。

### 統合のしくみ

[SAP Identity Access Governance (IAG) 統合](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration)と SAP AC 統合では、異なる接続パスが使用されます。 SAP IAG 統合は SAP Cloud Identity Services を介して接続しますが、SAP AC 統合は SAP BTP を介してオンプレミスの SAP AC システムに接続します。 SAP AC 要求パスは次のとおりです。

**Microsoft Entra ID ガバナンス のエンタイトルメント管理 → SAP BTP Integration Suite (iFlows) → SAP Cloud Connector → オンプレミス SAP AC**

- Microsoft Entra は SAP AC を直接呼び出すことはありません。 OAuth で保護された SAP Integration Suite ランタイム エンドポイントを呼び出します。
- SAP Integration Suite iFlows は、Microsoft Entraの REST 呼び出しを、SAP AC が公開する SOAP Web サービス呼び出しに変換します。
- SAP Cloud Connector は、SAP BTP からオンプレミスの SAP AC システムへのセキュアなトンネルです。 SAP AC がインターネットに直接公開されることはありません。
- SAP AC は、既存のビジネス ロール、ワークフロー、承認、およびリスクコントロールを使用して要求を処理します。
- Microsoft Entraは、同じチェーンを介して SAP AC の要求状態をポーリングし、SAP がそのワークフローを完了したときにアクセス パッケージの割り当てを更新します。 ステータスの照合には最大 10 分かかる場合があります。

### ライセンス要件

組織のユーザーがこの機能を使うには、Microsoft Entra ID ガバナンス または Microsoft Entra スイート のサブスクリプションが必要です。 この機能に含まれる一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### Prerequisites

#### SAP の前提条件

- オンプレミスで動作する **SAP AC** システム。
- **SAP Cloud Connector** がネットワークにインストールされ、この統合に使用する SAP BTP サブアカウントに接続されています。
- **SAP BTP サブアカウント**（次を備えたもの）:
    - **SAP Integration Suite** のサブスクリプション。
    - 統合フローを作成するための `integrationflows` エンタイトルメントと適切なクオータ。
- **SAP Integration Suite** および **SAP AC** に適した SAP ライセンス。
- SAP AC ロール **`SAP_GRAC_ALL`** 、SAP AC SOAP Web サービスを呼び出す権限を持つ技術 (サービス) アカウントに割り当てられます。
- コネクタを作成する管理者に対応する SAP AC ユーザー。これらの SAP AC 承認ロールの少なくとも 1 つ ( `SAP_GRAC_ALL`、 `SAP_GRC_FN_ALL`、 `ZSAP_GRAC_ALL`、または `ZSAP_GRC_FN_ALL`) を保持します。 Microsoft Entraは、コネクタの作成時にこれらのロールの 1 つを検証します (手順 6 を参照)。

Note

SAP AC システムは、ターゲットまたはマネージド コネクタとして SAP AC でも利用可能である必要があります。 このシステムのリポジトリ同期ジョブを実行して、ユーザーとユーザー権限情報を SAP AC に取り込む。

#### Microsoft の前提条件

- Microsoft Entra ID ガバナンス ライセンス、Microsoft Entra スイート ライセンス、または Microsoft Entra ID ガバナンス ステップアップ。
- 次のいずれかの管理者ロール: [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) または [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)。
- SAP BTP クライアント シークレットの格納に使用する**Azure Key Vault**を含む**Azure サブスクリプション**。

### 手順 1: SAP AC を準備する

統合が呼び出す SOAP Web サービスを公開および承認するように SAP AC を構成します。

1. SAP AC で、トランザクション **`SICF`** を開き、次の表に示す各 Web サービスをアクティブ化します。
2. SAP SOA Manager で、各サービスにアクティブなバインドがあり、その代替アクセス URL エイリアスがテーブルの値と正確に一致していることを確認します。
3. SAP AC に到達できるシステムから各サービス エンドポイントをテストします。 ネットワーク、認可、バインディング エラーは、SAP Cloud Connector を設定する前に解決します。
4. 技術ユーザーまたはサービス アカウントを作成または識別し、SAP AC SOAP Web サービスを呼び出すことができるように、 `SAP_GRAC_ALL` ロールを割り当てます。

#### 必要な SAP AC Web サービスとエイリアス

iFlows は、固定の代替アクセス URL エイリアスを使用して SAP AC を呼び出します。 これらのエイリアス名は統合フローでハードコーディングされており、**完全に**一致する必要があります。 SAP AC や iFlows では、名前を変更しないでください。

| SAP AC/GRC Web サービス | 必須の代替アクセスURLエイリアス |
| --- | --- |
| `GRAC_LOOKUP_WS` | `/grac_lookup_ws` |
| `GRAC_REQUEST_STATUS_WS` | `/grac_request_status_ws` |
| `GRAC_ROLE_DETAILS_WS` | `/grac_role_details_ws` |
| `GRAC_SEARCH_ROLES_WS` | `/grac_search_roles_ws` |
| `GRAC_SELECT_APPL_WS` | `/grac_select_appl_ws` |
| `GRAC_USER_ACCESS_WS` | `/grac_user_access_ws` |
| `GRAC_USER_EXISTING_ASSGN_WS` | `/grac_user_existing_assgn_ws` |

Note

SOAP 呼び出しが後で `404 Not Found`を返す場合、バインディングの不一致または非アクティブが最も一般的な原因です。

### 手順 2: SAP Cloud Connector を構成する

SAP Cloud Connector は、SAP BTP サブアカウントからオンプレミスの SAP AC システムへのセキュアなトンネルです。

#### システム マッピングを作成する

1. Cloud Connector 管理 UI (通常は `https://<cloud-connector-host>:8443`) を開きます。
2. この統合に使用する SAP Integration Suite サブスクリプションを含むサブアカウントを選択します。
3. **[クラウドからオンプレミスへ]** に移動して、新しいシステム マッピングを追加します。

    | Setting | Value |
    | --- | --- |
    | バックエンドの種類 | `ABAP System` |
    | Protocol | `HTTPS` (推奨) または `HTTP` |
    | 内部ホスト | SAP AC ホスト名 |
    | 内部ポート | お使いの SAP AC HTTPS ポート |
    | 仮想ホスト | BTP が SAP AC に到達するために使用する仮想ホスト名 |
    | 仮想ポート | BTP が SAP AC に到達するために使用する仮想ポート |

    次の手順で、該当する各 iFlow に同じ **仮想ホスト** と **仮想ポート** を入力します。

#### リソース アクセスを制限する

統合に必要な SOAP サービス パス **に対してのみ** 、リソース アクセス規則を追加します。

Warning

`/sap/` を公開したり、SAP 名前空間全体への広範なアクセス権を作成したりしないでください。 統合に必要な特定のサービス パスのみを許可します。 公開されたパスを制限すると、Cloud Connector を介して到達可能な攻撃対象領域が減少します。

#### 接続を検証する

次のすべてを確認してください:

- SAP AC システムマッピングには、Cloud Connector で **到達可能** と表示されます。
- サブアカウント接続がアクティブです。
- SAP BTP Cockpit の &gt;**Cloud コネクタ** の下の Cloud Connector に **接続済み** と表示されます。
- iFlows をインポートすると、BTP からのテスト呼び出しは、構成済みの仮想ホスト経由でルーティングされます。

### 手順 3: SAP BTP Integration Suite を設定する

プレビューでは、統合は統合フローのダウンロード可能な ZIP パッケージとして配布されます。

#### 統合パッケージをインポートする

1. 統合フロー ZIP パッケージをダウンロードする
2. SAP BTP サブアカウントにサインインし、 **SAP Integration Suite**&gt;**Design**&gt;**Integrations** を開きます。
3. **[インポート]** を選択して、ZIP ファイルをアップロードします。
4. インポートされたパッケージとそのすべての統合フローが一覧表示されていることを確認します。 パッケージには、統合で使用される SAP AC Web サービスごとに 1 つのフローが含まれています。

#### 各 iFlow を設定する

ここで指定されたパラメーターのみを変更します。 構成済みのエイリアス名またはエンドポイント パスは変更しないでください。

該当する iFlow ごとに、次の設定を行います。

- **宛先/仮想ホスト** : Cloud Connector (`<virtual-host>:<virtual-port>`) で作成した正確な仮想ホストとポート。
- **SAP AC への認証** — SAP AC 技術ユーザー（`SAP_GRAC_ALL`を保持するアカウント）の資格情報。

#### iFlows をデプロイする

1. 各フローの構成を保存し、**デプロイ**を選択してください。
2. デプロイを監視し、すべてのフローが**Started**状態になったことを確認します。
3. ランタイム エンドポイント URL を記録します。パターン `https://<your-btp-subdomain>.it-<region>.cfapps.<landscape>.hana.ondemand.com/...` に従います。

### 手順 4: SAP BTP 認証資格情報を取得する

Microsoft Entra は、**OAuth 2.0 クライアント資格情報**フローを使用して SAP Integration Suite エンドポイントに対して認証します。 資格情報は、SAP BTP Integration Suite ランタイムのサービス キー (サービス **SAP Process Integration Runtime**、プラン**integration-flow**、サービス技術名`it-rt`) から取得されます。

サービス キーを作成または開き、次の値を記録します。

| フィールド | Description |
| --- | --- |
| `clientid` | Integration Suite ランタイムの OAuth クライアント ID |
| `clientsecret` | OAuth クライアント シークレット |
| `tokenurl` | OAuth トークン エンドポイントのベース URL |
| `url` | Integration Suite ランタイムのベース URL |

これらの値は、手順 6 でMicrosoft Entra コネクタを作成するときに使用します。

### 手順 5: Azure Key Vaultを構成する

Microsoft Entraは、SAP BTP クライアント シークレットをコネクタに格納するのではなく、Azure Key Vaultから読み取ります。

1. [Azure サブスクリプションにAzure Key Vaultを作成](https://learn.microsoft.com/ja-jp/azure/key-vault/general/quick-create-portal) (または既存のものを使用) します。
2. &gt; **ネットワーク** で、**すべてのネットワークからのパブリック アクセスを許可する** を選択します。

    Note

    プレビュー コネクタには、Key Vaultでのパブリック ネットワーク アクセスが必要です。 プライベート エンドポイントと選択されたネットワーク構成は、プレビューではサポートされていません。
3. `clientsecret`します。 **サブスクリプション**、**Key Vault名**、**シークレット名**を記録します。

#### Key Vaultアクセス許可を割り当てる

コネクタの作成時に、サインインした管理者は、シークレットを選択して検証するためにKey Vaultにアクセスする必要があります。 コネクタが作成されると、Microsoft Entra ID ガバナンス サービス プリンシパルはバックグラウンド サービスとして統合を実行します。 要求を送信するか、SAP AC に状態をポーリングするたびに、KEY VAULTから SAP BTP クライアント シークレットを読み取ります。 そのため、コネクタを構成する管理者とサービス プリンシパルの両方が、Key Vaultにアクセスする必要があります。

- セットアップを実行するユーザーには、Key Vault に対する**Owner**と**Key Vault Secrets Officer**の役割が必要です。
- 次のサービス プリンシパルは、コネクタ構成の一部として自動的に追加されます。 これには、キー コンテナーがテナントに出現したら、**キー コンテナー シークレット ユーザー** ロールを割り当てます。

    | サービス プリンシパル | アプリケーション ID |
    | --- | --- |
    | Microsoft Entra ID ガバナンス - SAP Cloud Identity Access Governance | `22223333-cccc-4444-dddd-5555eeee6666` |

### 手順 6: Microsoft Entraで SAP AC を接続する

コネクタを作成すると、Microsoft Entra が`GRAC_USER_EXISTING_ASSGN_WS` Web サービスを呼び出して、コネクタを作成する管理者に対応する SAP AC ユーザーに割り当てられている SAP AC ロールを読み取ります。 作成は、そのユーザーが次の SAP AC 承認ロールの少なくとも 1 つを保持している場合にのみ成功します。

- `SAP_GRAC_ALL`
- `SAP_GRC_FN_ALL`
- `ZSAP_GRAC_ALL`
- `ZSAP_GRC_FN_ALL`

これらのロールがいずれも割り当てられていない場合、コネクタの作成は失敗し、*認可されていません*エラーが発生します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)で、**ID ガバナンス**&gt;**Entitlement management**&gt;**Control 構成**を参照します。
2. **[外部コネクタの管理 (プレビュー)]** カードで、**[コネクタの表示]** を選択します。
3. **+ 新しいコネクタ** を選択し、**タイプ** で **SAP AC** を選択します。
4. コネクタの次のフィールドに記入します。

    | フィールド | 入力する内容 |
    | --- | --- |
    | タイプ | `SAP AC` |
    | Name | コネクタのカスタム名 |
    | Description | コネクタの説明 |
    | サブスクリプション ID | Key Vault が含まれている Azure サブスクリプション |
    | Key Vault名 | SAP BTP クライアント シークレットを格納するKey Vault |
    | シークレット名 | SAP BTP `clientsecret` を含むキー コンテナー シークレット |
    | クライアント ID | SAP BTP サービス キーの `clientid` |
    | アクセストークンURL | SAP BTP サービスキーの に を追加したもの。 例 : `https://<subdomain>.authentication.<region>.hana.ondemand.com/oauth/token` |
    | AC URL | SAP BTP サービスキーの に を追加したもの。 例 : `https://<subdomain>.it-<region>.cfapps.<landscape>.hana.ondemand.com/http/` |
    | システム ID | オンプレミスの SAP AC インスタンスのシステム ID。 例 : `AC1` |
    | ユーザー識別子 | ユーザーの SAP AC/GRC ユーザー名にマップされるMicrosoft Entra属性。 例 : `userPrincipalName` |

    Important

    **AC URL** は SAP AC ホスト URL ではなく SAP Integration Suite ランタイム URL であり、`/http/`で終わる必要があります。 クライアント シークレットを任意のフィールドに貼り付けないでください。コネクタはKey Vaultから読み取ります。
5. **を選択して**を作成します。

カタログ管理者は、エンタイトルメント管理カタログとアクセス パッケージに SAP AC ビジネス ロールを追加できるようになりました。

### 手順 7: SAP ビジネス ロールをカタログに追加する

1. Microsoft Entra 管理センターで、**ID ガバナンス**&gt;**Entitlement management**&gt;**Catalogs** を参照します。
2. [新しいカタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create) するか、既存のカタログを開きます。
3. カタログの **[リソース]** タブで、**[+ リソースの追加]**&gt;**[外部リソース]** を選択します。
4. 構成した **SAP AC** コネクタを選択し、追加する SAP AC アクセス権を選択します。
5. リソースの選択内容を保存します。

### 手順 8: アクセス パッケージを SAP ビジネス ロール付きで作成する

1. カタログで、[ **アクセス パッケージ** ] タブを開き、[ **新しいアクセス パッケージ**] を選択します。 [基本情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#configure-basics)を入力します。
2. [ **リソース ロール** ] タブで、 **SAP AC** を選択し、含めるビジネス ロールを選択します。
3. [ **リクエスト** ] タブで、パッケージをリクエストできるユーザーとリクエスト ポリシーを構成します。 エンド ツー エンド テストの場合は、**Microsoft Entra承認が不要**になるようにポリシーを構成します (SAP AC は承認機関です)。
4. 残りのタブにも記入して、**[作成]** を選択します。 詳細については、「 [エンタイトルメント管理でのアクセス パッケージの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」を参照してください。

### 統合をテストする

1. ID ガバナンス管理者として、 [テスト ユーザーをアクセス パッケージに直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) か、ユーザーにマイ アクセス ポータルから [要求](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access) してもらう。
2. 要求が SAP AC に表示されることを確認します。
3. SAP AC で要求を承認 (または拒否) します。 プレビューでは、SAP AC での 2 レベルの承認を示します。
4. 承認されたら、このロールは SAP AC でプロビジョニングされることと、Microsoft Entra の割り当てのステータスが **[配信済み]** に更新されることを確認します。
5. 状態が 2 つのシステム間で反映され一致するまで最大 10 分かかります。

### Troubleshooting

| 症状: | チェック |
| --- | --- |
| BTP から SAP への AC 接続タイムアウト | クラウド コネクタは、SAP BTP コックピットで **接続済み** と表示されます。iFlow 仮想ホストとポートは、Cloud Connector マッピングと正確に一致します。リソース アクセス規則では、必要な SOAP パスが許可されます。SAP AC 内部ホストとポートは、Cloud Connector から到達可能です。 |
| SOAP 呼び出しは `403 Forbidden` を返します | 技術ユーザーは必要な権限を持っています。サービスは `SICF`で有効化されています。代替アクセス URL はハードコーディングされたエイリアスと一致します。SOA バインドはアクティブであり、正しく名前が付けられています。 |
| iFlow デプロイが失敗する | このサブアカウントには SAP Integration Suite エンタイトルメントとクオータがあり、管理者には要件となる Integration Suite ロール (`PIIntegrationDeveloper` など) があり、各フローは単に保存されるのではなく **[開始済み]** に到達します。 |
| コネクタが iFlow エンドポイントに到達できない | ランタイム エンドポイントの URL が正しい。**AC URL** は、BTP `/http/` に `url` を追加して構築されました。**クライアント ID** が正しい。Key Vault シークレットには正しい BTP `clientsecret` が格納されています。**アクセス トークン URL** は BTP `tokenurl`（`/oauth/token` 付き）と一致します。Microsoft Entraから SAP BTP への送信トラフィックはファイアウォールでブロックされません。 |
| コネクタがKey Vaultシークレットを見つけることができません | サブスクリプション、Key Vault、シークレットの名前は正しいです。**Owner** と **Key Vault Secrets Officer** があります。必要なサービス プリンシパルが存在し、**Key Vault Secrets User** ロールがあります。Key Vault ネットワークでは、すべてのネットワークからのパブリック アクセスが許可されます。 |
| *権限がない*エラーでコネクタの作成が失敗する | サインイン済み管理者に相当する SAP AC ユーザーは、`SAP_GRAC_ALL`、`SAP_GRC_FN_ALL`、`ZSAP_GRAC_ALL`、`ZSAP_GRC_FN_ALL` のうち 1 つを保持します。`GRAC_USER_EXISTING_ASSGN_WS` サービスがアクティブ化されて到達可能になるので、Microsoft Entra ではユーザーの既存のロール割り当てを読み取ることができます。**ユーザー識別子**属性は、正しい SAP AC ユーザー名へマッピングされます。 |
| SAP SOAP エンドポイントは `404 Not Found` を返します | エンドポイント URL、 `SICF` アクティブ化、SAP SOA Manager バインド、およびバインド名が iFlow で想定される名前と一致することを確認します。 |

### プレビューの考慮事項と制限事項

- 統合はパブリック プレビュー段階です。 iFlow パッケージはプレビュー GitHub リポジトリからの ZIP として分配されており、まだ一般に入手可能な SAP Integration Suite 市場パッケージにはなていません。
- サービス エイリアスはハードコーディングされており、名前を変更することはできません。 文書化されている iFlow パラメーターのみを変更します。
- このプレビューでは、Azure Key Vault でパブリック ネットワーク アクセスを許可する必要があります。
- ステータス調整はポーリングベースであり、最大 10 分かかり、イベントドリブン コールバックはまだ利用できません。
- プレビューでは、広範な SAP ロール `SAP_GRAC_ALL`が使用されます。検証済みの最小特権ロールはまだ定義されていません。 統合で標準の `SAP_GRAC_ALL` ロールを使用しない場合は、AC SOAP Web サービスの呼び出しに必要な認可のみを付与するカスタム SAP AC ロールを定義できます。
- クロスシステムの職務の分離の分析、ドリフト調整へのアクセス、SAP スコープの管理の委任は、まだ利用できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-sap-integration"} -->
## Microsoft Entra と SAP IAG の統合 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration
- Summary: SAP Identity Access Governance (IAG) とMicrosoft Entraを統合してアクセス管理を効率化する方法について説明します。

Microsoft Entra ID ガバナンス SAP Identity Access Governance (IAG) と統合され、両方のプラットフォームでユーザー アクセスを管理するのに役立ちます。 この統合により、Microsoft Entraアクセス パッケージに SAP ビジネス ロールを含め、プロビジョニング プロセスを合理化し、統合されたアクセス管理エクスペリエンスを提供できます。

この統合により、次のことが可能になります。

- SAP IAG ビジネス ロールをエンタイトルメント管理カタログのリソースとして追加する
- Microsoft Entra アクセス パッケージを使用して SAP アプリケーションへのアクセス権をユーザーに付与する
- Microsoft Entraの承認に基づいて SAP IAG でのロールの割り当てを自動化する
- Microsoft環境と SAP 環境の両方で一貫したアクセス ガバナンス ポリシーを維持する

この記事では、SAP IAG インスタンスをMicrosoft Entraに接続し、両方のプラットフォームで必要な前提条件を構成し、SAP ビジネス ロールを含むアクセス パッケージを作成する方法について説明します。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイートライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### [前提条件]

Microsoft Entraエンタイトルメント管理と SAP IAG の統合を利用するには、組織の SAP デプロイが次の前提条件を満たしている必要があります。

Microsoft Entraに既に統合されている SAP Cloud Identity Services インスタンス:

- ユーザー プロビジョニング: Microsoft Entra ID SAP Cloud Identity Services を構成する」を参照してください>
- 属性マッピングで、MICROSOFT ENTRA ObjectId を同期して SAP グローバル ユーザー ID としてマップする新しいマッピングを追加します。 これは、2 つのシステム間で正しいオブジェクト参照を許可するために必要です。
- [ *新しいマッピングの追加]* をクリックし、属性マッピングを次のように設定します。

    - ソース属性: objectId
    - ターゲット属性: urn:ietf:params:scim:schemas:extension:sap:2.0:User:userUuid

    [Image: SAP 統合のマネージャー属性の設定のスクリーンショット。]
- マネージャー属性のマッピングを追加します。 これにより、マネージャー情報をMicrosoft Entraから SAP Cloud Identity Services に同期できます。

    - [ *新しいマッピングの追加]*をクリックし、属性マッピングを次のように設定します。
        - ソース属性: マネージャー
        - ターゲット属性: urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager
- 前提条件が完了すると、属性マッピングは次のようになります。

[Image: SAP 統合の属性マッピングのスクリーンショット。]

- ユーザー シングル サインオン (省略可能): [Microsoft Entra ID でのシングル サインオン用の SAP Cloud Identity Services の構成を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-identity-authentication-tutorial)
- 既存の SAP IAG ビジネス ロール。

SAP Cloud Identity and Access Governance (IAG) テナント ライセンス:

- SAP BTP 管理者は、Microsoft Entraユーザー アカウントを `IAG_SUPER_ADMIN` グループに追加し、SAP BTP で `CIAG_Super_Admin` ロールを持ち、エンタイトルメント管理で SAP IAG アクセス権をリソースとして追加する必要があります。
- コネクタとアクセス パッケージを構成するMicrosoft Entra ユーザー アカウントは、SAP Cloud Identity Services (IAS) と SAP IAG に同期する必要があります。
    - Microsoft Entra ユーザーを SAP Cloud Identity Services にプロビジョニングした後、必ず SAP IAG で "*Repository Sync*" と "*SCI ユーザー グループ同期ジョブ*" を実行してください。

また、SAP IAG と対話するためのMicrosoft Entraの資格情報を格納するために、Azure Key Vaultを含むAzure サブスクリプションも必要です。

### Microsoft Entraに接続するために SAP Identity Access Governance インスタンスを準備する

Microsoft Entraエンタイトルメント管理を SAP Cloud Identity Access Governance (IAG) と統合する前に、Microsoft Entraと SAP IAG に同じユーザー ID のリストがあることを確認します。 エンタイトルメント管理が SAP IAG に送信するアクセス要求のユーザーを参照すると、SAP IAG はそのユーザーを認識できます。 ユーザーリストを同期するには、Microsoft Entraを接続して SAP Cloud Identity Services にユーザーをプロビジョニングしてから、SAP Cloud Identity Services を SAP IAG に接続します。

[Image: この記事で説明する統合におけるMicrosoft Entra、Azure Key Vault、SAP Cloud Identity Services と SAP IAG の関係のダイアグラム。]

ユーザーをMicrosoft Entraから SAP Cloud Identity Services にプロビジョニングした後、SAP Cloud Identity Services のユーザー グループと属性データを [SAP Cloud Identity Access Governance (IAG)](https://help.sap.com/docs/SAP_CLOUD_IDENTITY_ACCESS_GOVERNANCE?state=DRAFT) に同期するには、次の手順を実行します。

#### 1. IAG 同期システム管理者を登録する

1. 試用版を使用している場合は、SAP Cloud Identity Services 管理コンソール、 `https://<tenantID>.accounts.ondemand.com/admin,` 、または `https://<tenantID>.trial-accounts.ondemand.com/admin` にサインインします。 **[Users & Authorizations](https://learn.microsoft.com/ja-jp/entra/id-governance/ユーザーと承認) &gt; [Administrators](https://learn.microsoft.com/ja-jp/entra/id-governance/管理者)** に移動します。
2. 新しい管理者を一覧に追加するには、左側パネルの **[+ 追加]** ボタンを押します。 **[システムの追加]** を選択し、システムの名前を入力します。
3. **IAG 同期**などの名前を付け、プロビジョニング ロールを割り当てます (ユーザーの管理、グループの管理、プロキシ システム API、Real-Time プロビジョニング API、Identity Provisioning Tenant Admin API)
4. [ **システム認証 &gt; 証明書の構成**] で、証明書を生成して保存します。 ダウンロードした証明書 p12 ファイルと証明書のパスワードを保持することも、.p12 証明書をアップロードすることもできます。 [Image: SAP での p12 証明書のアップロードのスクリーンショット。]

#### 2. BTP HTTP 宛先を作成する

1. SAP BTP サブアカウントで、[接続 &gt; 宛先証明書] に移動 &gt; 生成方法 'インポート' を作成して使用します。 IAG 同期システム管理者の登録手順で生成された p12 証明書ファイルをアップロードします。
2. SAP BTP サブアカウントで、[接続] &gt; [接続先] &gt; [新しい接続先] &gt; [最初から] の順に選択します。
3. [名前] を SAP\_Identity\_Services\_Identity\_Directory に設定し、[種類] を HTTP に、[URL] を https://&lt;SCI\_TENANT\_ID&gt;.accounts.ondemand.com に、[プロキシの種類] を Internet に、[認証] を ClientCertificate に設定します。
4. IAG 同期システム管理者の登録手順で作成およびアップロードされた証明書を使用して認証を構成します。 [ストア ソース] を [DestinationService] に設定し、キー ストアの場所でドロップダウン リストから証明書を選択し、[宛先証明書] にアップロードした証明書と同じにする必要があります
5. 以下のプロパティを追加します。
    - Accept = application/scim+json
    - GROUPSURL = /Groups
    - USERSURL = /Users
    - serviceURL = /scim

#### 3. 目的地に IAG を設定する

IAG [の構成アプリ](https://help.sap.com/http.svc/login?time=1763658868990&amp;url=%2Fdocs%2FSAP_CLOUD_IDENTITY_ACCESS_GOVERNANCE%c%2F8c45d577632044e9b31f65faf4a7be7c.html%3Fversion%3DCLOUDFOUNDRY)で、[アプリケーション パラメーター] を選択し、 **UserSource &gt; SourceSystem &gt; 編集します**。 編集ページで、「SAP\_Identity\_Services\_Identity\_Directory」 **と入力します**。

#### 4. SCI ユーザー グループ同期ジョブを実行する

1. IAG でジョブ スケジューラを開き、[ジョブのスケジュール]、[SCI ユーザー グループ同期] の順に選択し、[ *直ちに開始]* (または繰り返しを設定) を選択して確定します。
2. **ジョブ履歴**で実行とログを追跡します。

#### 5. BTP サブアカウントIPS\_PROXY宛先を作成する

**前提条件**: 管理者ユーザーは IAS で作成されます。

ポータル内の BTP サブアカウントで IPS\_Proxy 宛先を作成するには、**Destination &gt; Create &gt; From Scratch** に移動し、次の詳細を追加します。

| 名前 | プロパティ |
| --- | --- |
| 名前 | IPS\_PROXY |
| Authentication | BasicAuthentication |
| タイプ | HTTP |
| ユーザー | IAS の管理者ユーザーのクライアント ID (IAG 同期システム管理者の登録手順で作成された ユーザー IAG 同期 ) |
| パスワード | IAS 管理者ユーザーのパスワード |
| Description | IPS デスティネーション |
| プロキシの種類 | インターネット |
| URL | IPS URL を使用 - https://{YOUR\_IPS\_TENANT}&gt;.{DOMAIN}&gt;.hana.ondemand.com |
| その他のプロパティ | Accept = application/scim+jsonServiceURL = /ipsproxy/service/api/v1/scim/USERSURL = /UsersGROUPSURL = /Groups |

#### 6. IAG でアプリケーションを作成する

**前提条件**: IPS プロキシ システムは、Cloud Identity Services に作成されます。

IAG でアプリケーションを作成するには、ポータル内で **Application &gt; + に移動し、 &gt; 説明の追加を作成します**。

詳細なロールの割り当て、宛先の構成、スケジュール オプションなど、より包括的な手順については、SAP ドキュメント「 SAP [ドキュメント: SAP Identity Services から IAG へのユーザー グループの同期」を](https://help.sap.com/docs/SAP_CLOUD_IDENTITY_ACCESS_GOVERNANCE/e12d8683adfa4471ac4edd40809b9038/de385218e7f94ce9ad62b1c3488413dd.html?version=CLOUDFOUNDRY)参照してください。

#### 7. Azure Key Vaultを作成する

Microsoft Entra において SAP IAG インスタンスを Azure サブスクリプションに接続するには、Microsoft Entra の資格情報を格納するために Key Vault を使用する必要があります。 Azure Key Vaultを作成するには、次の手順を実行します。

1. Azure ポータル メニュー、または **Home** ページで、**リソースの作成** を選択します。
2. [検索] ボックスに「Key Vault。
3. 結果の一覧から **Key Vault** を選択します。
4. [Key Vault] セクションで、[**Create** を選択>。
5. [キーボールトの作成] セクションで、次の情報を入力してください。
    - **Name**:一意の名前が必要です。
    - **サブスクリプション**:サブスクリプションを選択します。
    - **[リソース グループ]** で **[新規作成]** を選択し、リソース グループ名を入力します。
    - **[場所]** プルダウン メニューで場所を選択します。
    - 他のオプションは既定値のままにしておきます。
6. **を選択して**を作成します。

#### 8. Azure Key Vault内でシークレットを設定する

Register IAG Sync システム管理者で作成された SAP IAG インスタンス シークレットをAzure Key Vaultに追加する必要があります。 SAP IAG サービスの資格情報から `clientsecret` パラメーターをコピーし、新しいシークレットとしてKey Vaultに追加します。 シークレットをAzure Key Vaultに追加するには、次の手順を実行します。

1. Azure ポータルで Create an Azure Key Vault で作成したキー コンテナーに移動します。
2. 左側のサイドバー Key Vault**Objects**を選択し**Secrets**を選択します。
3. [ **+ 生成/インポート]** を選択します。
4. [シークレットの作成] 画面で、次の値を選択します。
    - **[アップロード オプション]** :手動。
    - **名前**: SAP IAG シークレットの一意の名前を作成する
    - **値**: SAP BTP 資格情報のクライアント識別子を入力します。
        - この値を取得するには、SAP BTP Cockpit にサインインし、[ **インスタンスとサブスクリプション]** に移動し、SAP IAG サービス インスタンス (サービス技術名: `grc-iag-api`) を見つけて、[ **資格情報の表示**] を選択し、 `clientID` 値をコピーします。
    - 他の値は既定値のままにしておきます。 **を選択して**を作成します。

詳細については、「[Azure ポータルを使用してAzure Key Vaultからシークレットを設定および取得する](https://learn.microsoft.com/ja-jp/azure/key-vault/secrets/quick-create-portal)を参照してください。

### Microsoft Entraで SAP IAG インスタンスを接続する

Azureサブスクリプションをセットアップし、その中にSAP IAG への認証に使用するMicrosoft Entraの資格情報を持つAzure Key Vaultを含めたら、エンタイトルメント管理をSAP IAGに接続し、Microsoft EntraはそのKey Vault内の資格情報を利用することができます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**制御構成**を参照します。
3. [制御構成] ページには、[外部コネクタの管理] カードがあります。 **[コネクタの表示]** を選択します。 [Image: コントロール構成コネクタ画面のスクリーンショット。]
4. [コネクタ] ページで、[ **新しいコネクタ**] を選択します。
5. [新しいコネクタ] コンテキストで、ドロップダウン リストから **SAP IAG** を選択します。
6. SAP IAG を選択すると、次のフィールドに入力するオプションが表示されます。

    1. **型**: このフィールドは既定で **IAG** に設定されています。
    2. **[名前**]: コネクタのカスタム名を入力します。
    3. **説明**: コネクタの説明を入力します。
    4. **サブスクリプション ID**: Azure Key Vault リソースが配置されているAzureサブスクリプション ID を選択します。
    5. **Key Vault Name**: ドロップダウンから、IAG シークレットが格納されているAzure Key Vault リソースを選択します。
    6. **シークレット名**: SAP IAG クライアント シークレットを含むシークレットを選択します。
    7. **クライアント ID**: SAP BTP 資格情報からクライアント識別子を入力します。 これは、手順 Azure Key Vault 内でシークレットを設定 でキーボールトに追加されました。
    8. **SAP IAG アクセス トークン URL: SAP IAG** サービスを呼び出す認証トークンを生成するためのベース URL を入力します。

        - この値を取得するには、SAP BTP Cockpit で **インスタンスとサブスクリプション**に移動し、SAP IAG サービス インスタンス (サービス技術名: `grc-iag-api`) を見つけ、[ **資格情報の表示**] を選択し、 `url` パラメーターをコピーして、このフィールドに入力する前にサフィックス `/oauth/token` を追加します。
    9. **IAG URL**: SAP IAG によって公開されるすべてのサービスのベース URL を入力します。

        - この値を取得するには、SAP BTP Cockpit で **、インスタンスとサブスクリプション**に移動し、SAP IAG サービス インスタンス (サービス技術名: `grc-iag-api`) を見つけて、[資格情報の **表示]** を選択し、 `ARQAPI` 値をコピーします。
7. [ **作成] を** 選択してコネクタを作成します。

Microsoft Entra内のカタログ管理者は、SAP IAG インスタンスからエンタイトルメント管理カタログおよびアクセス パッケージに SAP ビジネス ロールを追加できるようになりました。

### SAP ビジネス ロールを使用してカタログとアクセス パッケージを設定する

SAP IAG への外部コネクタが構成されたので、その SAP IAG のビジネス ロールをアクセス パッケージのリソース ロールとして追加できます。

[Image: 外部コネクタ、カタログ、およびアクセス パッケージ リソース ロールの関係の図。]

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に、少なくとも [Identity Governance Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) としてサインインします。
2. **ID ガバナンス**&gt;**権限管理**&gt;**カタログ** を参照します。
3. [新しいカタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)するか、SAP ビジネス ロールを追加する既存のカタログを選択します。
4. カタログが作成または選択されたら、その **リソース** セクションに移動し、[ **リソースの追加]** を選択します。
5. [SAP IAG] ボタンを選択してコンテキスト ウィンドウを開き、このカタログにリソースとして含める SAP IAG インスタンスを選択できます。 ドロップダウンで、接続した SAP IAG インスタンスを選択します。 [Image: SAP IAG をリソースとしてカタログに追加するスクリーンショット。]
6. SAP IAG インスタンスをカタログに追加したら、カタログ内の [アクセス パッケージ] タブに移動し、[新しいアクセス パッケージ] ボタンを選択します。 [基本情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#configure-basics)を入力し、[**次へ**] を選択します。アクセス パッケージに追加できるリソース ロールを参照してください。
7. [リソース ロール] タブで、SAP IAG を選択します。 ここでは、SAP IAG アクセス権を選択できます。
8. リソース テーブルで、アクセス パッケージに含める特定のビジネス ロールを選択し、[ **次へ**] を選択できます。 [Image: SAP IAG リソースのロールの設定のスクリーンショット。]
9. [要求] タブで、アクセス パッケージを要求できるユーザーを指定する最初のポリシーを作成します。 そのポリシーの承認設定も構成します。

    1. [**ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID の場合] を**選択します
    2. このアクセス パッケージの使用を特定のユーザーのみに制限するには、[特定のユーザー**とグループ**] を選択します。 新しいMicrosoft Entra グループを作成することをお勧めします。
    3. 必要に応じて承認設定を定義する
    4. [ **アクセスを要求できるユーザー**] で [自己] が選択されていることを確認します。
    5. **[次へ: 要求者情報**] を選択する
10. [要求者情報] タブで、[**次へ: ライフサイクル**] を選択します
11. [ライフサイクル] タブで、アクセス権を付与する日数を入力し、[ **アクセス レビューが必要** ] が選択されていないことを確認して、[ **次へ: ルール**] を選択します。
12. [ **作成]** を選択して、設定を使用してアクセス パッケージの設定を完了します。 アクセス パッケージの作成の詳細については、「 [エンタイトルメント管理でのアクセス パッケージの作成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)参照してください。

### 統合のテスト

新しい SAP IAG コネクタを構成したら、エンド ツー エンドのテスト シナリオで次の手順に従うことができます。

- ID ガバナンス管理者は、アクセス パッケージ [に ID を直接割り当てることができます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) 。
- ユーザーとして、「 SAP ビジネス ロールを使用したカタログとアクセス パッケージのセットアップ」ステップで作成されたアクセス パッケージを 要求します。 アクセス パッケージを要求する方法については、「 [エンタイトルメント管理でアクセス パッケージへのアクセスを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-scenarios"} -->
## エンタイトルメント管理の一般的なシナリオ - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios
- Summary: Microsoft Entra エンタイトルメント管理での一般的なシナリオの場合に従う必要がある、大まかな手順について説明します。

組織のエンタイトルメント管理を構成するには、いくつかの方法があります。 ただし、始めたばかりの場合は、管理者、カタログ所有者、アクセスパッケージ管理者、承認者、リクエスト者の一般的なシナリオを理解することが役立ちます。

### 代理人

#### 管理者: リソースの管理を委任する

1. [ビデオを視聴する: IT から部門マネージャーへの委任](https://learn-video.azurefd.net/vod/player?id=0915072b-63ec-4c78-b2ca-aa5f54a54219)
2. [カタログ作成者ロールにユーザーを委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog)

#### カタログ作成者: リソースの管理を委任する

- [新しいカタログを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog)

#### カタログ所有者: リソースの管理を委任する

1. [カタログに共同所有者を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners)
2. [カタログにリソースを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog)

#### カタログ所有者: access パッケージの管理を委任する

1. [ビデオを視聴する: カタログ所有者からアクセス パッケージ マネージャーへの委任](https://learn-video.azurefd.net/vod/player?id=b999927c-7cfd-4029-8b3a-a59efa9f5e8c)
2. [アクセス パッケージ マネージャー ロールにユーザーを委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-managers)

### 組織内のユーザーのaccessを管理する

#### 管理者: 従業員のアクセスを自動的に割り当てる

1. [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#start-the-creation-process)
2. [グループ、Teams、アプリケーション、または SharePoint サイトをアクセス パッケージに追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#select-resource-roles)
3. [自動割り当てポリシーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)

#### 管理者: ライフサイクル ワークフローから従業員にアクセスを割り当てる

1. [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#start-the-creation-process)
2. [アクセス パッケージにグループ、Teams、アプリケーション、またはSharePoint サイトを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#select-resource-roles)
3. [直接割り当てポリシーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#none-administrator-direct-assignments-only)
4. ユーザーが参加するときに、[ユーザーアクセスパッケージの割り当て要求](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#request-user-access-package-assignment)にタスクをワークフローに追加する
5. ユーザーが離れたときにワークフローに[ユーザーのアクセスパッケージ割り当てを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-access-package-assignment-for-user)タスクを追加する

#### Access package manager: 組織内の従業員がリソースへのaccessを要求できるようにする

1. [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#start-the-creation-process)
2. [アクセス パッケージにグループ、Teams、アプリケーション、または SharePoint サイトを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#select-resource-roles)
3. [ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID がアクセスを要求できるようにする要求ポリシーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#allow-users-service-principals-and-agent-identities-in-your-directory-to-request-the-access-package)
4. [有効期限を指定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#specify-a-lifecycle)

#### リクエスタ: リソースへのaccessを要求する

1. [マイ アクセス ポータルにサインインする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#sign-in-to-the-my-access-portal)
2. アクセスパッケージを検索
3. [アクセスを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#request-an-access-package)

#### 承認者:リソースへの要求を承認する

1. [マイ アクセス ポータルで要求を開く](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve#open-request)
2. [アクセス申請を承認または却下する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve#approve-or-deny-request)

#### リクエスタ: 既にアクセスしているリソースを表示する

1. [My Access ポータルにサインイン](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#sign-in-to-the-my-access-portal)
2. アクティブなアクセスパッケージを表示する

### 組織外のユーザーのaccessを管理する

#### 管理者: 外部パートナー組織とコラボレーションする

1. [外部ユーザーのアクセスのしくみを確認する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#how-access-works-for-external-users)
2. [外部ユーザーの設定を確認する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#settings-for-external-users)
3. [外部組織への接続を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)

#### アクセスパッケージマネージャー: 外部パートナー組織と共同作業する

1. [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#start-the-creation-process)
2. [グループ、Teams、アプリケーション、または SharePoint サイトをアクセス パッケージに追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-resource-roles)
3. [ディレクトリにいないユーザーがアクセスを要求できるように要求ポリシーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-not-in-your-directory)
4. [有効期限を指定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#specify-a-lifecycle)
5. [アクセス パッケージを要求するためのリンクをコピーする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)
6. 外部パートナーの連絡先パートナーにそのユーザーと共有するためのリンクを送信する

#### リクエスタ: 外部ユーザーとしてリソースへのaccessを要求する

1. 連絡先から受け取った「アクセス パッケージ」のリンクを見つける
2. [マイ アクセス ポータルにサインインする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#sign-in-to-the-my-access-portal)
3. [アクセスを申請する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#request-an-access-package)

#### 承認者:リソースへの要求を承認する

1. [マイ アクセス ポータルで要求を開く](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve#open-request)
2. [アクセス要求を承認または拒否する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve#approve-or-deny-request)

#### リクエスタ: 既にアクセスしているリソースを表示する

1. [マイ アクセス ポータルにサインインする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#sign-in-to-the-my-access-portal)
2. アクティブなアクセスパッケージを表示する

### エージェントのアクセスを管理する

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

1. [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#start-the-creation-process)
2. [アクセス パッケージにグループまたは API のアクセス許可を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#select-resource-roles)
3. [ディレクトリ内のサービス プリンシパルとエージェント ID がアクセスを要求できるようにする要求ポリシーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#allow-users-service-principals-and-agent-identities-in-your-directory-to-request-the-access-package)

### 日々の管理

#### 管理者: 提案および構成されている接続されている組織を表示する

1. [接続されている組織の一覧を表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)

#### Access package manager: projectのリソースを更新する

1. [ビデオを見る: 日常の管理: いろいろ変わりました](https://learn-video.azurefd.net/vod/player?id=cebe87cf-64db-4242-9527-f726b6d227f9)
2. access パッケージを開く
3. [グループ、Teams、アプリケーション、またはSharePoint サイトを追加または削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-resource-roles)

#### パッケージマネージャにアクセスして、プロジェクトの期間を更新する

1. [ビデオを視聴する: 日々の管理: 変化への対応](https://learn-video.azurefd.net/vod/player?id=cebe87cf-64db-4242-9527-f726b6d227f9)
2. access パッケージを開く
3. [ライフサイクルの設定を開く](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy#open-lifecycle-settings)
4. [有効期限の設定を更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy#specify-a-lifecycle)

#### Access package manager: projectに対するaccessの承認方法を更新する

1. [動画を見る: 日常の管理: いろいろ変わりました](https://learn-video.azurefd.net/vod/player?id=cebe87cf-64db-4242-9527-f726b6d227f9)
2. [既存のポリシーの要求設定を開く](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-an-existing-access-package-and-add-a-new-policy-with-different-request-settings)
3. [承認設定を更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#change-approval-settings-of-an-existing-access-package-assignment-policy)

#### Access package manager: projectのユーザーを更新する

1. [ビデオを視聴する: 日々の管理: 変化への対応](https://learn-video.azurefd.net/vod/player?id=cebe87cf-64db-4242-9527-f726b6d227f9)
2. [アクセスが不要になったユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)
3. [既存のポリシーの要求設定を開く](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-an-existing-access-package-and-add-a-new-policy-with-different-request-settings)
4. [アクセスが必要な ID を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#for-users-service-principals-and-agent-identities-in-your-directory)

#### Access package manager: access パッケージに特定のユーザーを直接割り当てる

1. [ユーザーに異なるライフサイクル設定が必要な場合は、アクセス パッケージに新しいポリシーを追加します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-an-existing-access-package-and-add-a-new-policy-with-different-request-settings)
2. [アクセス パッケージに特定の ID を直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)

### 割り当てとレポート

#### 管理者: access パッケージに割り当てられているユーザーを表示する

1. アクセスパッケージを開く
2. [割り当てを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#view-who-has-an-assignment)
3. [レポートとログをアーカイブする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)

#### 管理者: ユーザーに割り当てられているリソースを表示する

1. [ユーザーのアクセス パッケージを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reports#view-access-packages-for-a-user)
2. [ユーザーのリソースの割り当てを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reports#view-resource-assignments-for-a-user)

### プログラムによる管理

Microsoft Graphを使用して、access パッケージ、カタログ、ポリシー、要求、割り当てを管理することもできます。 `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を委任されたアプリケーションの適切なロールのユーザーは、[エンタイトルメント管理 API](https://learn.microsoft.com/ja-jp/graph/api/resources/entitlementmanagement-overview) を呼び出すことができます。 詳細については、「[Tutorial: リソースへのaccessの管理 - Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/tutorial-access-package-api)」を参照してください。 `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションでは、カタログおよびaccess パッケージ内のリソースの管理を除き、これらの API 関数の多くを使用することもできます。 また、特定のカタログ内でしか動作する必要がないアプリケーションは、カタログの**カタログ所有者**または**カタログ閲覧者**ロールに追加して、そのカタログ内での更新または読み取りが認可されるようにできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-servicenow-integration"} -->
## Microsoft Entra ID Entitlement Management と ServiceNow の統合 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-servicenow-integration
- Summary: Microsoft Entra IDエンタイトルメント管理を ServiceNow と統合して、アクセス パッケージの要求と承認を行う方法について説明します。

### Overview

Microsoft Entra IDエンタイトルメント管理は ServiceNow と統合され、ユーザーがアクセス パッケージを要求したり、要求履歴を表示したり、承認者として指定されたときに要求を承認または拒否したりできる代替ポータルが提供されます。

Microsoft Entra ID エンタイトルメント管理は、引き続きレコードのシステムです。 管理者は、Microsoft Entra IDエンタイトルメント管理でカタログ、アクセス パッケージ、割り当てポリシー、要求者の適格性、承認者、割り当てを作成および管理します。 ServiceNow は、エンド ユーザーの要求と承認エクスペリエンスを提供します。

| **アクティビティ** | **実行される場所** |
| --- | --- |
| アクセス パッケージ、ポリシー、承認者の作成と管理 | Microsoft Entra ID エンタイトルメント管理 |
| アクセス パッケージを要求する | ServiceNow |
| 要求の状態と履歴を表示する | ServiceNow |
| 要求を承認または拒否する | ServiceNow |

### ライセンス要件

この統合を使用するには、Microsoft Entra ID P2 または Microsoft Entra スイート ライセンスが必要です。

Note

アクセス パッケージとポリシーは、ServiceNow ではなく、Microsoft Entra IDエンタイトルメント管理で作成および管理されます。

### インストールと構成

[Microsoft Entra ID ガバナンス - ServiceNow ストア](https://store.servicenow.com/store/app/9c8ca6a087c80fd4a6c6fc48cebb3560)からアプリケーションをインストールします。

インストールと構成の手順については、「ServiceNow ストアの**リンクとドキュメント**」ページの[「Microsoft Entra ID ガバナンス ServiceNow インストール ガイド」](https://store.servicenow.com/api/sn_store/v1/store/attachment/9837597d97428f503fa8b84bf253af41)を参照してください。

### ServiceNow で使用可能な機能

ServiceNow で、**サービス カタログ**&gt;**Microsoft Entra ID ガバナンスを**開きます。 **[アクセス パッケージ**] オプションと [**要求履歴**] オプションは要求者が使用でき、**承認**は指定された承認者が使用できます。

[Image: アクセス パッケージ、要求履歴、承認を示す ServiceNow のMicrosoft Entra ID ガバナンス アプリケーションのスクリーンショット。]

*図 1. ServiceNow の Microsoft Entra ID ガバナンス アプリケーション*

### アクセス パッケージを要求する

[ **アクセス パッケージ**] を選択し、[ **利用可能]** タブを開き、アクセス パッケージを選択し、割り当てポリシーに必要な情報を指定して、要求を送信します。 現在および過去のアクセスを表示するには、[ **アクティブ]** タブと [ **有効期限切れ** ] タブを使用します。

[Image: ユーザーが要求できる利用可能なパッケージを示す ServiceNow の [アクセス パッケージ] ページのスクリーンショット。]

*図 2. ServiceNow の [パッケージへのアクセス] ページ。*

### アクセス パッケージの要求履歴を表示する

[ **要求履歴** ] を選択して、送信された要求とその現在の状態を表示します。 [ **表示]** を選択して、追加の要求の詳細を開きます。

[Image: 送信されたアクセス パッケージ要求とその状態を示す ServiceNow の [要求履歴] ページのスクリーンショット。]

*図 3。 ServiceNow の [要求履歴] ページ。*

### アクセス パッケージ要求を承認または拒否する

[ **承認]** を選択し、[ **確認** ] を選択して、割り当てられた要求を開きます。 詳細を確認し、[ **承認** ] または **[拒否**] を選択します。

[Image: 承認者に割り当てられたアクセス パッケージ要求を示す ServiceNow の [承認] ページのスクリーンショット。]

*図 4. ServiceNow の [承認] ページ。*
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-snowflake-configure"} -->
## Snowflake アクセス ガバナンスの構成 (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-snowflake-configure
- Summary: Microsoft Entra エンタイトルメント管理を使用して Snowflake ロールを統制します。 アクセス パッケージを構成し、アクセスを一元的に管理し、アクセス配信のトラブルシューティングを行います。

Microsoft Entraエンタイトルメント管理は、一元化されたアクセス要求、承認、割り当てライフサイクル ポリシーを使用して、Snowflake のきめ細かいアクセスを管理するのに役立ちます。 アクセス パッケージを使用すると、Snowflake アカウント、データベース、およびアプリケーション ロールへの割り当てを管理できます。

このガイドでは、Snowflake をMicrosoft Entra ID ガバナンスに接続し、ユーザーがアクセスを要求できるようにする方法、およびアクセスが許可され、期待どおりに削除されることを確認する方法について説明します。

**機能**

- Microsoft Entra ID ガバナンス で、一元的なアクセス ガバナンスのための既存の Snowflake ロールを確認してください。
- アクセス パッケージを使用して、Snowflake アカウント、データベース、およびアプリケーション ロールへのアクセスを管理します。
- [Snowflake でのユーザー プロビジョニングとプロビジョニング解除を自動化します](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial)。

Important

Microsoft Entraエンタイトルメント管理を使用して、アクセス パッケージを介してMicrosoft Entra グループのメンバーシップを付与することは、ユーザーとグループを Snowflake にプロビジョニングする場合と同様に一般公開されています。

権利管理による Snowflake アカウント、データベース、アプリケーション ロールのインポートと直接ガバナンスはプレビュー段階です。 プレビュー期間については、「[Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)」を参照してください。

### Prerequisites

- この機能には[Microsoft Entra ID ガバナンスライセンスが必要です](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)。
- Snowflake アカウント。 Microsoftでは、プレビュー中に非運用の Snowflake アカウントを使用してパイロットを行うことをお勧めします。
- `ACCOUNTADMIN` ロールを持つ Snowflake ユーザーへのアクセス。
- タスクに必要なMicrosoft Entra管理ロール。
- カタログとアクセス パッケージを構成するときに、https://aka.ms/SnowflakeGovernanceを使用してMicrosoft Entra 管理センターを開きます。 このリンクにより、必要なプレビュー機能フラグが URL に追加されます。

### 検出用に Snowflake を準備する

Microsoft Entra ID ガバナンスで接続を構成する前に、探索資格情報を準備します。

Note

Microsoftでは、非運用アカウントまたはテスト Snowflake アカウントを使用してこの機能をプレビューすることをお勧めします。 プレビュー スクリプトは、専用サービス ユーザーに `ACCOUNTADMIN` ロールを付与します。 Microsoftは Snowflake と提携して、高度な ID ガバナンス接続と、Snowflake と Microsoft Entra 間のクロスドメイン ID 管理 (SCIM) 接続のシステムを統合しています。 今後の更新により、両方の接続を単一の最小特権のワークロード ID ベースの認証アプローチへ移行します。

次の現在のプレビュー構成では、任意の IPv4 アドレス (`0.0.0.0/0`) からの接続が許可され、プログラムによるアクセス トークン (PAT) 認証が必要です。

Warning

この構成では、ソース IPv4 アドレスを制限することなく、接続サービスのユーザー アカウントに管理者特権が付与されます。 侵害されたトークンを使用すると、任意の IPv4 アドレスから特権操作を実行できる可能性があります。 機密データを含まない、分離された非運用用アカウントを使用し、このプレビュー構成を有効にする前に、セキュリティ チームと確認してください。

1. `ACCOUNTADMIN` ロールを持つユーザーとして Snowflake アカウントにサインインしてください。
2. 検出に使用するウェアハウスの名前を見つけます。

    Note

    ウェアハウスは、接続用のコンピューティングを提供します。 検出と修復の機能は、選択したウェアハウスに限定されません。 ウェアハウスに課金されるクエリ コストは、Snowflake アカウントのサイズによって異なる場合があります。
3. Snowflake ワークスペースで SQL ワークシートを開き、次のスクリプトを貼り付けます。 実行する前に、`REPLACE_WITH_YOUR_WAREHOUSE` ステートメント内の `SET warehouse_name` をウェアハウス名に置き換えます。 倉庫名では大文字と小文字が区別されます。 このスクリプトでは、この変数を使用して、サービス ユーザーの既定のウェアハウスを設定します。 専用のサービス ユーザーを作成し、 `ACCOUNTADMIN` ロールを割り当て、ネットワーク ポリシーを構成し、PAT を生成します。

    ```sql
    USE ROLE ACCOUNTADMIN;
    
    -- This warehouse provides compute for recurring discovery queries.
    SET warehouse_name = 'REPLACE_WITH_YOUR_WAREHOUSE';
    
    CREATE USER IF NOT EXISTS ENTRA_ID_GOV_CONNECTIVITY_USER
      TYPE = SERVICE
      DEFAULT_ROLE = ACCOUNTADMIN
      DEFAULT_WAREHOUSE = $warehouse_name
      COMMENT = 'Snowflake connectivity service user for advanced Microsoft Entra ID Governance scenarios';
    GRANT ROLE ACCOUNTADMIN TO USER ENTRA_ID_GOV_CONNECTIVITY_USER;
    
    -- Snowflake's default PAT policy requires a network policy for service users to generate or use a PAT.
    CREATE NETWORK POLICY IF NOT EXISTS ENTRA_ID_GOV_CONNECTIVITY_NETWORK_POLICY
      ALLOWED_IP_LIST = ('0.0.0.0/0');
    ALTER USER ENTRA_ID_GOV_CONNECTIVITY_USER SET NETWORK_POLICY = ENTRA_ID_GOV_CONNECTIVITY_NETWORK_POLICY;
    
    ALTER USER ENTRA_ID_GOV_CONNECTIVITY_USER
      ADD PROGRAMMATIC ACCESS TOKEN snowflake_connector_token
      ROLE_RESTRICTION = 'ACCOUNTADMIN'
      DAYS_TO_EXPIRY   = 60
      COMMENT          = 'Snowflake connectivity PAT for advanced Microsoft Entra ID Governance scenarios';
    ```
4. 同じワークシートで完全なスクリプトを実行して、それを使用するステートメントでウェアハウス変数を利用できるようにします。
5. 生成されたアクセス トークンを組織の承認済みシークレット ストアに格納します。 Microsoft Entraで検出と ID ガバナンスの接続を構成するときに必要になります。

トークンは 60 日後に期限切れになります。 有効期限が切れる前に新しいトークンを生成し、アプリケーションの **[接続]** ページで **API トークン**を更新し、接続を確認した後で古いトークンを取り消します。 公開が疑われる場合はトークンをすぐに取り消し、パイロットの終了時に残りのトークンを取り消します。

#### テスト ロールを作成する (省略可能)

簡単な割り当てテストを行うには、検出を実行する前に、運用環境以外の Snowflake アカウントでアカウント ロールを作成します。 まだ使用されていない新しいロール名を使用します。

```sql
USE ROLE USERADMIN;
CREATE ROLE ENTRA_GOV_TEST_ROLE;
```

このロールにデータ権限を付与したり、テスト ユーザーに直接割り当てたりしないでください。 このロールは、セットアップを完了して Snowflake ロールを検出した後、テスト アクセス パッケージに含めます。 この例では、データやその他のロールの種類へのアクセスではなく、アカウント ロールの割り当てと削除をテストします。 必要なアクセス許可については、「 [CREATE ROLE](https://docs.snowflake.com/en/sql-reference/sql/create-role)」を参照してください。

### Snowflake アプリケーションを構成して ID を検出する

選択した Snowflake エンタープライズ アプリケーションでプロビジョニングを構成し、検出を実行します。

#### Snowflake ギャラリー アプリケーションを追加または再利用する

Microsoft Entra アプリケーション ギャラリーから Snowflake エンタープライズ アプリケーションを使用します。

管理しているアカウントの Snowflake ギャラリー アプリケーションが既にある場合は、既存のシングル サインオン (SSO) やユーザー プロビジョニング構成など、それを再利用します。 その [エンタープライズ アプリケーションの所有者](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-app-owners)であることを確認してください。

その Snowflake アカウント用のアプリケーションがない場合は、追加します:

1. 少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてMicrosoft Entra 管理センターにサインインします。
2. **Entra ID**&gt;**エンタープライズ アプリ**&gt;**新規アプリケーション**を開きます。
3. **ギャラリーから [追加] で**、**Snowflake** を検索します。
4. **Snowflake** を選択し、アプリケーションをテナントに追加します。
5. ガバナンス接続を構成する管理者が [アプリケーションの所有者](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-app-owners)であることを確認します。

詳細については、[「ギャラリーからの Snowflake の追加」](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-tutorial#add-snowflake-from-the-gallery)を参照してください。 残りの手順で同じエンタープライズ アプリケーションを使用します。

#### 検出の構成と開始

これらの資格情報により、Microsoft Entra ID ガバナンス は Snowflake のユーザー、ロール、エンタイトルメントを取得し、アクセス権を付与できます。 これらは、Snowflake で ID ライフサイクルを管理するために、クロスドメイン ID 管理 (SCIM) プロビジョニングに使用される資格情報とは別です。

1. 選択した Snowflake エンタープライズ アプリケーションを開き、**[プロビジョニング]** を選択して、プロビジョニング構成の **[接続]** ページを開きます。
2. 次の情報を使用して、検出と ID ガバナンスの接続を構成します。

    - **テナント URL**: `https://<organization-name>-<account-name>.snowflakecomputing.com`形式の Snowflake アカウント URL。
    - **API トークン**: 検出用に Snowflake を準備したときに生成されるトークン。
    - **倉庫**: 準備スクリプトで指定された倉庫。 倉庫名では大文字と小文字が区別されます。

    [Image: テナント URL、API トークン、および Warehouse フィールドを含む Snowflake 検出と ID ガバナンスの接続設定のスクリーンショット。]
3. **保存** を選択します。
4. 選択した Snowflake エンタープライズ アプリケーションで、**Provisioning**&gt;**ID を検出** を開きます。
5. 検出ページで、**Discover identities** を選択してプロセスを開始します。 検出が完了するまでに数時間かかる場合があります。 最初の実行では、検出を夜間に実行できるようにします。 検出レポートを表示するには、プロビジョニング ジョブを作成し、属性マッピングが存在することを確認するために、プロビジョニングを構成して開始するを完了します。 検出レポートを表示するには、属性マッピングが必要です。

    [Image: 左側のナビゲーションとツール バーで [ID の検出] が強調表示されている Snowflake エンタープライズ アプリケーションのスクリーンショット。]

#### プロビジョニングの構成と開始

選択した Snowflake エンタープライズ アプリケーションでプロビジョニングを構成します。 プロビジョニングが既に構成されている場合は、別の構成を作成するのではなく、その設定を確認し、接続をテストしてください。

1. [Microsoft Entra IDを使用した自動ユーザー プロビジョニングの Snowflake の構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial)に関する記事に従って Snowflake を準備し、そのエンタープライズ アプリケーションでプロビジョニングを構成します。
2. プロビジョニング構成で、接続をテストし、属性マッピングとプロビジョニング スコープを確認します。
3. プロビジョニングを構成したら、プロビジョニングの**概要**ページで**ジョブ ID**を確認します。 Snowflake ギャラリー アプリケーションを使用していることを確認するために、`scim`で始まり、`snowFlake`ではないことを確認します。
4. [プロビジョニングの **概要** ] ページで、プロビジョニング ジョブが開始されていることを確認します。 まだ開始されていない場合は、[**プロビジョニングの開始**] を選択します。

### カタログの動的なアクセス許可の修復を有効にする

Snowflake リソースを追加するカタログでアクセス許可の修正機能を有効にします。 既存のカタログを使用することも、次の手順の一部として作成することもできます。

この設定は、カタログ内の、接続が構成されているすべてのサポート対象リソースに適用されます。 Snowflake は現在、サポートされている唯一のアプリケーションです。

1. 少なくとも ID ガバナンス管理者として、https://aka.ms/SnowflakeGovernanceを通じてMicrosoft Entra 管理センターを開き、サインインします。 このリンクを使用して、必要なプレビュー機能フラグを URL に含めます。
2. Snowflake 用のカタログがない場合は、 [カタログを作成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog)。
3. **ID ガバナンス**&gt;**Dynamic permissions (プレビュー)** を開きます。
4. [ **リソース**] で、[ **動的アクセス許可を有効にする**] を選択します。

    [Image: [動的アクセス許可を有効にする] ボタンが強調表示されている [動的なアクセス許可リソース] ページのスクリーンショット。]
5. アクセス許可の修復を有効にするカタログを選択します。
6. 情報を確認し、[ **アクセス許可の修復]** を **[有効]** に変更します。
7. [ **動的アクセス許可を有効にする]** を選択して確認します。

### カタログに Snowflake リソースを追加する

エンタープライズ アプリケーションと個々の Snowflake リソースをカタログに追加します。

すべての Snowflake リソースについて、[**カタログへのリソースの追加**] ページで [**アプリケーション**] を選択し、Snowflake エンタープライズ アプリケーションを選択します。 次の表では、**[アプリケーションの選択]** ウィンドウの [**リソースの種類**] ドロップダウンのオプションについて説明します。

| [リソースの種類] ドロップダウン オプション | Select | アクセス パッケージで使用できるロール |
| --- | --- | --- |
| **アプリケーション** | Snowflake エンタープライズ アプリケーション | Snowflake アカウント ロールと Microsoft Entra **ユーザー** アプリ ロール |
| **アプリ ローカル データベース (プレビュー)** | 特定の Snowflake データベース | そのデータベースのロール |
| **アプリローカル アプリケーション (プレビュー)** | 特定の Snowflake アプリケーション | そのアプリケーションのロール |

Snowflake 管理者には、カタログ管理権限と、必要なエンタープライズ アプリケーションの認可が必要です。 リソースを追加するには:

1. https://aka.ms/SnowflakeGovernanceを使用してMicrosoft Entra 管理センターを開き、カタログを管理し、Snowflake リソースを追加するアクセス許可でサインインします。 このリンクを使用して、必要なプレビュー機能フラグを URL に含めます。
2. **ID ガバナンス**&gt;**Catalogs** に移動し、カタログを開きます。
3. &gt; **リソースの追加**&gt;**アプリケーション** を選択します。
4. **アプリケーション**で、Snowflake アカウントを表すエンタープライズ アプリケーションを選択します。
5. [**リソースの種類**] で、[**アプリケーション**] を選択します。 結果でエンタープライズ アプリケーションを選択し、**[選択]** を選択します。
6. **追加** を選択して、選択したリソースをカタログに追加します。
7. 同じエンタープライズ アプリケーションを使用して手順を繰り返します。 **[リソースの種類]** で、**[アプリ ローカル データベース (プレビュー)]** を選択し、管理するデータベースを選択し、**[選択]** を選択してから **[追加]** を選択します。

    **[リソースの種類]** ドロップダウンが表示されない場合は、[アプリケーションの選択] ウィンドウに [リソースの種類] が表示されないを参照してください。

    [Image: アプリローカル データベース (プレビュー) と検出された Snowflake データベースを示す [アプリケーションの選択] ウィンドウのスクリーンショット。]
8. Snowflake アプリケーションを追加するには、同じエンタープライズ アプリケーションを使用してこれらの手順を繰り返します。 **[リソースの種類]** で、**[アプリローカル アプリケーション (プレビュー)]** を選択し、管理する Snowflake アプリケーションを選択し、**[選択]** を選択してから **[追加]** を選択します。

**リソース タイプ**が表示されるには、検出機能が正常に動作しており、URL に必要なプレビュー機能フラグが含まれている必要があります。

アクセス パッケージを作成するときに、これらのリソースからロールを選択します。 ID プロビジョニング用のエンタープライズ アプリケーションの **ユーザー** アプリ ロールと、アクセスに必要な Snowflake データベース ロールを同じパッケージに含めます。

### Snowflake アクセス パッケージを作成する

エンタープライズ アプリケーションの **ユーザー** アプリ ロールと必要な Snowflake データベース ロールの両方を含む 1 つのアクセス パッケージを作成します。 両方のリソースが同じカタログ内にある必要があります。

ユーザーがアクセス パッケージを受け取ると、**ユーザー** アプリ ロールによって、Microsoft Entra IDで Snowflake エンタープライズ アプリケーションへの割り当てが作成されます。 プロビジョニング サービスでは、そのアプリケーションの割り当てを使用して、ユーザーを Snowflake にプロビジョニングします。 データベース ロールは、Snowflake 内でアクセス権を付与します。

[Image: ID プロビジョニング用のユーザー アプリ ロールと、アクセス用に選択された Snowflake ロールを含む 1 つのアクセス パッケージの図。]

グループ管理アカウント ロールについては、アカウント ロールごとに 1 つの割り当てパスを選択するを参照してください。

1. https://aka.ms/SnowflakeGovernanceを使用してMicrosoft Entra 管理センターを開き、必要なプレビュー機能フラグを URL に含めます。 [アクセス パッケージの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)の手順に従って、そのセッションで作成プロセスを開始してください。
2. [ **基本**] で、パッケージ名と説明を入力し、カタログを選択します。
3. **[次へ: リソース ロール]** を選択します。
4. [ **アプリケーション]** を選択して、[ **アプリケーションの選択** ] ウィンドウを開きます。
5. **アプリケーション**で、Snowflake エンタープライズ アプリケーションを選択します。
6. [**リソースの種類**] で、[**アプリケーション**] を選択します。 結果でエンタープライズ アプリケーションを選択し、**選択** を選択します。
7. 追加されたリソース行で、[**ロール**] ドロップダウンから [**ユーザー**] を選択します。

    この**ロール** ドロップダウンには、**App-local role** というラベルが付いた Snowflake アカウントのロールも一覧表示されます。 たとえば、`ACCOUNT_ANALYST (App-local role)` は、**User** アプリ ロールではなく、Snowflake アカウント ロールを識別します。 必要なアカウント ロールを **User** と共に同じパッケージに含めます。
8. **省略可能:**テスト ロールを作成した場合は、同じ **[ロール]** ドロップダウンを使用して `ENTRA_GOV_TEST_ROLE` をパッケージに追加します。 パッケージ内の **ユーザー** アプリ ロールも保持します。
9. もう一度**[アプリケーション]**を選択して、データベースを同じパッケージに追加します。
10. **アプリケーション**で、同じ Snowflake エンタープライズ アプリケーションを選択します。 **[リソースの種類]** で、**[アプリ ローカル データベース (プレビュー)]** を選択します。
11. 結果でデータベースを選択し、**[選択]** を選択します。

    [Image: アクセス パッケージ用に Snowflake データベースが選択されている [アプリケーションの選択] ウィンドウのスクリーンショット。]
12. データベース リソースの行で、**[ロール]** ドロップダウンから Snowflake ロールを選択します。 同じパッケージで必要な追加のリソースとロールに対して、リソース選択手順を繰り返します。

    Snowflake データベースロールとアプリケーション ロールは、**アプリローカル ロール**と表示されます。 Snowflake アプリケーション ロールを含めるには、アプリケーション リソースをカタログに追加し、このパッケージに追加し、リソース行の **[ロール** ] ドロップダウンからそのロールを選択します。 エンタープライズ アプリケーションの **User** アプリ ロールを同じパッケージに保持します。

    [Image: [ロール] ドロップダウンで使用可能なアプリローカル ロールを含む Snowflake データベース リソース行のスクリーンショット。]
13. **リソース ロール**に、エンタープライズ アプリケーションの**ユーザー** アプリ ロールと選択した Snowflake ロールの両方が含まれていることを確認します。このロールを使用している場合は、オプションのテスト ロールも含まれます。
14. [ **Requests** ] に進み、パッケージを受け取ることができるユーザーと必要な承認を構成します。 Snowflake リソース所有者が要求を承認するには、そのユーザーをポリシーの承認者として指定します。カタログ ロールは承認に必要ありません。
15. 割り当てのライフサイクルを構成し、パッケージの作成を完了します。 ユーザー要求をテストするには、テスト ユーザーがアクセスを要求できるようにするポリシーを使用します。 管理者の割り当てをテストするには、直接割り当てを許可するポリシーを使用します。

既存のパッケージの場合は、 [リソース ロールの追加または削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)を使用します。

### Snowflake へのアクセスとアクセス解除をテストする

より広範なデプロイの前に、専用のMicrosoft Entraテスト ユーザーを使用して、**ユーザー** アプリ ロールと選択した Snowflake ロールの両方を含むパッケージをテストします。 テスト パッケージによって提供されるアクセスと区別できるように、ユーザーの既存のアクセスを記録します。

#### アクセス パッケージをテスト ユーザーに割り当てる

割り当てのパスを 1 つ選択します:

- **マイ アクセス:** 対象となるテスト ユーザーに [アクセス パッケージを要求させます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access)。 必要な承認を完了し、[ **要求履歴** ] で状態を確認します。
- **管理者の割り当て:**直接割り当てを許可し、テスト ユーザーが対象となるポリシーを使用して[割り当ての追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)を行います。

#### Snowflake でのアクセスの確認

承認された要求だけでは、Snowflake へのアクセスを確認できません。

1. リソース配信エラーなしでアクセス パッケージの割り当てが完了したことを確認します。
2. Snowflake エンタープライズ アプリケーションを開き、[ **ユーザーとグループ**] を選択します。 テスト ユーザーが直接割り当てられているか、エンタープライズ アプリケーションに割り当てられているグループのメンバーシップを通じて割り当てられていることを確認します。
3. テスト ユーザー用にフィルター処理された [プロビジョニング ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-provisioning-logs) を表示します。 ログが表示されるまでに数分かかる場合があります。 Snowflake 管理者に、対応するユーザーが Snowflake に存在することを確認させます。
4. Snowflake 管理者に、選択したリソースに対するユーザーのロール アクセス権を確認させます。 オプションのテスト ロールの場合は、次を実行します。

    ```sql
    SHOW GRANTS OF ROLE ENTRA_GOV_TEST_ROLE;
    ```

    結果に、対応する Snowflake テスト ユーザーへの許可が含まれることを確認します。 [SHOW GRANTS](https://docs.snowflake.com/en/sql-reference/sql/show-grants) を参照してください。
5. 空のテスト ロールではなくデータ特権でロールをテストする場合は、テスト ユーザーに、意図した操作を実行できることを確認させます。

#### アクセスの削除を確認する

テストの割り当てを削除し、Snowflake で結果のアクセス権を確認します。

1. [割り当ての削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#remove-an-assignment)を使用して、テスト割り当てを削除します。
2. パッケージ配信アクセスが削除されたことを確認します。 オプションのテスト ロールの場合は、`SHOW GRANTS OF ROLE ENTRA_GOV_TEST_ROLE;` をもう一度実行し、テスト ユーザーへの権限付与が存在しないことを確認します。 他の許可またはロールの継承を通じて残っているアクセスも考慮してください。

グループ プロビジョニングされたアカウント ロールの場合は、グループ メンバーシップと 選択した割り当てパスも確認します。

#### テストをクリーンアップ

削除を確認したら、このテスト用に作成されたリソースのみをクリーンアップします。

1. [アクセス パッケージからテスト ロールを削除します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#remove-resource-roles)。
2. `ENTRA_GOV_TEST_ROLE` を作成した場合は、その所有者に削除を依頼してください:

    ```sql
    DROP ROLE ENTRA_GOV_TEST_ROLE;
    ```

    [DROP ROLE](https://docs.snowflake.com/en/sql-reference/sql/drop-role) を参照してください。
3. 専用テストユーザーに割り当てられているテストパッケージ (ある場合) をすべて解除し、構成された[プロビジョニング ライフサイクル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial)に従ってユーザーのプロビジョニング解除を行ってください。 既存のユーザーを削除したり、他の作業に必要な割り当てを削除したりしないでください。

### Snowflake アクセス ガバナンスを計画する

#### カタログに追加するリソースを選択する

**ユーザー プロビジョニング**

**ユーザー** ロールは、エンタープライズ アプリケーションの唯一のMicrosoft Entra アプリ ロールです。 Snowflake でユーザー アカウントをプロビジョニングするために、各アクセス パッケージに必要な Snowflake ロールと共に含めます。

**アクセス プロビジョニング**

Snowflake 内でアクセスを提供するために、 **ユーザー** と同じアクセス パッケージに必要な Snowflake アカウント、データベース、またはアプリケーション ロールを含めます。 これらのロールを提供するカタログ リソースを選択します。

| 管理する | このリソースをカタログに追加する |
| --- | --- |
| **アカウント ロール** | Snowflake アカウントを表すエンタープライズ アプリケーション |
| **データベース ロール** | 個々の Snowflake データベース |
| **アプリケーション ロール** | 個々の Snowflake アプリケーション |

エンタープライズ アプリケーションと個々の Snowflake リソースを同じカタログに含めることができます。

リソースをカタログに追加すると、サポートされているすべてのロールが、アクセス パッケージ マネージャーがパッケージを構成する際に利用できるようになります。 各アクセス パッケージには、そのパッケージに対して選択されたロールのみが含まれます。

データベース ロールまたはアプリケーション ロールのみが必要な場合でも、エンタープライズ アプリケーションをカタログに含めて、その **ユーザー** アプリ ロールを同じパッケージに追加できるようにします。

#### アカウント ロールごとに 1 つの割り当てパスを選択する

Snowflake ロール アクセス パッケージを作成する前に、Microsoft Entra グループ プロビジョニングによってアカウント ロールが既に管理されているかどうかを確認します。 Snowflake は、 [プロビジョニングされたグループをアカウント ロールとして表します](https://docs.snowflake.com/en/user-guide/scim-intro#use-cases)。 そのため、検出された Snowflake ロールは、Microsoft Entra IDで既に管理しているグループに対応している可能性があります。

たとえば、 **チーム A レポート** グループが Snowflake にプロビジョニングされている場合、そのメンバーは対応するアカウント ロールを介してアクセスを受け取ります。 検出にそのロールも一覧表示される場合は、グループのメンバーシップを使用して引き続きアクセスの管理を行います。 Snowflake ロール アクセス パッケージを使用して同じロールを割り当てないでください。

1. 管理しようとしているアカウント ロールと、それぞれがソース Microsoft Entra グループを持っているかどうかを特定します。 [グループ マッピングとプロビジョニング スコープ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial#step-5-configure-automatic-user-provisioning-to-snowflake)、プロビジョニング ログ、対応する Snowflake ロールを確認します。 一致する表示名だけに依存しないでください。
2. Microsoft Entra グループ のプロビジョニングによって既に管理されているロールの場合は、ソース グループのメンバーシップを統制します。 エンタイトルメント管理を使用するには、グループをカタログに追加し、その **メンバー** リソース ロールをアクセス パッケージに含めます。 メンバーシップ権限の管理で更新可能なグループを使用してください。[グループまたはチームのロールの追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-a-group-or-team-resource-role)を参照してください。 対応する Snowflake アカウント ロールを別の割り当てパスとして含めないでください。
3. Microsoft Entra グループ プロビジョニングによって管理されないアカウント ロールの場合は、ロール アクセス パッケージで Snowflake アカウント ロールを使用します。 同じロールのグループ プロビジョニングを導入する前に、アプリケーション管理者と調整します。
4. 選択した割り当てパスと、その割り当てを担当する管理者を記録します。 グループベースのプロビジョニングから Snowflake ロール アクセス パッケージに既存のロールを移動する前に、テスト環境で割り当てと削除の動作を検証し、アプリケーションと Snowflake 管理者との移行を計画します。

この選択は、Snowflake アカウントロールのアクセスに関します。 ID プロビジョニングのために、エンタープライズ アプリケーションの **ユーザー** アプリ ロールをアクセス パッケージに保持します。

### Snowflake アクセスを一元的に管理する

このモデルでは、Snowflake 管理者がエンタープライズ アプリケーション接続を管理し、Snowflake リソースをカタログに追加し、アクセス パッケージを管理します。

これらのロールは、実行するタスクに使用します。

| Role | Tasks |
| --- | --- |
| **アプリケーション管理者** | - ギャラリーからアプリケーションを追加します。 |
| **アプリケーションオーナー** | - [ユーザー プロビジョニングを構成します](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial#step-5-configure-automatic-user-provisioning-to-snowflake)。 |
| **ID ガバナンス管理者** | - [カタログを作成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog)。 |
| **カタログ作成者** | - [カタログを作成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog)。 |
| **カタログ所有者** | - Snowflake エンタープライズ アプリケーションの所有権を持つ[リソースをカタログに追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#required-roles-to-add-resources-to-a-catalog)します。<br>- [アクセス パッケージとポリシーを構成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)。<br>- [アクセス パッケージの割り当てを追加および削除します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)。 |
| **アクセス パッケージ マネージャー** | - [アクセス パッケージとポリシーを構成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)。<br>- [アクセス パッケージの割り当てを追加および削除します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)。 |
| **アクセス パッケージ割り当てマネージャー** | - [アクセス パッケージの割り当てを追加および削除します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)。 |

#### アクセスを一元的に管理する

このモデルは、Snowflake 管理者が選択したカタログ内の Snowflake アクセス パッケージを管理する場合に使用します。

| Persona | Microsoft Entra アクセス許可 | 責任 |
| --- | --- | --- |
| **中央 IT チーム** | カタログ設定のための ID ガバナンス管理者、エンタープライズ アプリケーションの所有権に関するアプリケーション管理のアクセス許可 | エンタープライズ アプリケーションとカタログを指定し、所有者を割り当てる |
| **Snowflake 管理者** | エンタープライズ アプリケーション所有者とカタログ所有者 | アカウント、データベース、Snowflake アプリケーション ロールの接続資格情報の構成、リソースの追加、パッケージの作成 |
| **Snowflake リソース所有者** | None | パッケージ ポリシーで指定されたときに要求を承認する |
| **Snowflake ユーザー** | None | ユーザーが対象となるパッケージをリクエストする |

1. **中央 IT チーム:** カタログを作成し、Snowflake 管理者を [カタログ所有者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-more-catalog-owners) と Snowflake エンタープライズ アプリケーションの所有者として割り当てます。
2. **Snowflake 管理者:**エンタープライズ アプリケーションを、その**ユーザー** アプリのロールと必要なアカウント ロールに対応するカタログに追加します。 必要なデータベースまたはアプリケーション ロールを提供する各データベースまたは Snowflake アプリケーションを追加します。
3. **Snowflake 管理者:** 必要な Snowflake ロールと共に **ユーザー** を含め、そのカタログにアクセス パッケージを作成します。 対象となる依頼者、承認者、割り当て期間を構成します。
4. **Snowflake 管理者:** リソース所有者の承認が必要な場合は、対応するパッケージ ポリシーで [Snowflake リソース所有者を承認者として指定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) します。

### 動的アクセス許可と共にアクセス パッケージを使用する

アクセス パッケージと [動的アクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/dynamic-permissions-overview) は、補完的なガバナンス エクスペリエンスを提供します。 アクセス パッケージでは、必要なロールを提供するカタログ リソースが使用されます。

動的アクセス許可の場合は、Snowflake アカウントを表すエンタープライズ アプリケーションをオンボードします。 個々の Snowflake リソースを、そのモデルのカタログに個別に追加する必要はありません。

### Snowflake アクセス ガバナンスのトラブルシューティング

症状を選択して、トラブルシューティングの手順を見つけます。 カタログや要求へのアクセス権、プロビジョニングを確認するためのアプリケーション管理者、Snowflake 管理者が必要になる場合があります。

| 現象 | トラブルシューティングの手順 |
| --- | --- |
| **検出レポートが表示されない** | プロビジョニング構成と属性マッピングを確認する |
| **リソースの種類が表示されない** | ライセンスと機能の可用性を確認する |
| **Snowflake データベースまたはアプリケーションが一覧に表示されない** | リソースの検出を確認する |
| **ロールが一覧に表示されない** | リソースとロールを確認する |
| **ユーザーが Snowflake に存在しない** | ユーザー プロビジョニングを確認する |
| **ロールの割り当てが配信されない** | ロールの配信エラーを確認する |

#### 検出レポートが表示されない

検出レポートには、属性マッピングを含むプロビジョニング ジョブが必要です。既定のマッピングで十分です。 検出を開始するだけでは、これらの前提条件は構成されません。

1. 同じ Snowflake エンタープライズ アプリケーションで構成とプロビジョニングの開始を完了し、プロビジョニング ジョブを作成します。 ジョブが既に存在する場合は、別のジョブを作成するのではなく、そのジョブを確認してください。
2. プロビジョニング構成に属性マッピングが存在することを確認します。
3. レポートを表示するには、**プロビジョニング**&gt;**ID の検出**に戻ります。 最初の検出の実行では、検出を夜間に実行できるようにします。 その後のディスカバリーの実行は通常、毎日行われます。

#### [アプリケーションの選択] ウィンドウにリソースの種類が表示されない

**リソースの種類**がない場合は、アプリケーションおよびライセンス管理者に次を確認するよう依頼します:

- **プレビュー URL:** リンクhttps://aka.ms/SnowflakeGovernanceを使用してMicrosoft Entra 管理センターを開き、カタログまたはアクセス パッケージをもう一度開きます。 このリンクにより、必要なプレビュー機能フラグが URL に追加されます。
- **動的アクセス許可:** 選択したカタログで動的アクセス許可が有効になっていることを確認します。 カタログの動的なアクセス許可の修復を有効にするを参照してください。
- **検出:**検出の構成と開始の手順に従って、ガバナンスの接続性を確認します。 選択したエンタープライズ アプリケーションで、**プロビジョニング**&gt;**ID の検出**を開き、検出の進捗状況を確認します。 **[アプリケーションの選択]** ウィンドウで検出されたリソースを確認し、アクセス パッケージの **[ロール]** ドロップダウンでロールを確認します。
- **ライセンス:** アクティブな製品と前提条件を[Microsoft Entra ID ガバナンス のライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)と照らして確認します。
- **プロビジョニング ジョブ:** Snowflake エンタープライズ アプリケーションにアクティブなプロビジョニング ジョブがあり、それを開始したことを確認します。
- **ライセンスの変更:** テナントが以前に必要なライセンスを保有していた場合は、その状況も考慮して調査してください。

#### Snowflake データベースまたはアプリケーションがリソース ピッカーに表示されない

このプレビューでは、Snowflake アカウント、データベース、アプリケーション ロールがサポートされています。 Snowflake 特権の直接割り当て、インスタンス ロール、またはウェアハウス、スキーマ、テーブルなどの追加のリソースの種類はサポートされていません。

リソース ピッカーにデータベースまたはアプリケーションがない場合は、次の項目を確認します。

- **アプリケーション:** 選択したエンタープライズ アプリケーションが目的の Snowflake アカウントを表していることを確認します。
- **検出:** 「 構成して検出を開始する」に従って、アプリケーション管理者にガバナンス接続を確認してもらう。 選択したエンタープライズ アプリケーションで、[**プロビジョニング**&gt;**ID の検出**] を開き、検出の進行状況を確認します。
- **タイミング:** 検出が完了し、リソースとロールが表示されるのに **24 時間** かかります。
- **可用性:** テナントで必要なライセンスと機能の可用性を確認します。

#### アクセス パッケージの [ロール] ドロップダウンに Snowflake ロールが表示されない

ドロップダウンにロールがない場合は、適切なリソースがカタログにあることを確認します。

- **アカウント ロール:** Snowflake エンタープライズ アプリケーション。
- **データベース ロール:** ロールを含むデータベース。
- **アプリケーション ロール:** ロールを提供する Snowflake アプリケーション。

アクセス パッケージでロールを使用できるようにするには、各データベースまたは Snowflake アプリケーションをカタログに追加する必要があります。

Snowflake でロールを確認し、Microsoft Entra のエンタイトルメント管理を確認します。

- **Snowflake での役割:** 対象のアカウント、データベース、またはアプリケーションで、Snowflake 管理者にロールを一覧表示してもらいます。 「[アカウント ロールの一覧表示](https://docs.snowflake.com/en/sql-reference/sql/show-roles)」、「[データベース ロールの一覧表示](https://docs.snowflake.com/en/sql-reference/sql/show-database-roles)」、または「[アプリケーション ロールの一覧表示](https://docs.snowflake.com/en/sql-reference/sql/show-application-roles)」を参照してください。
- **検出されたロール:** 検出に **24 時間** を許可した後、アクセス パッケージに追加されたリソース行の **[ロール]** ドロップダウンを確認します。 検出された Snowflake ロールには、 **アプリローカル ロール** ラベルがあります。 ロールがまだ見つからない場合は、検出の接続性と進行状況を確認してください。

ID プロビジョニングには **User** アプリケーション ロール、アクセス プロビジョニングには Snowflake ロールを使用します。

#### ユーザーが Snowflake に存在しない

Snowflake にユーザー アカウントがない場合は、ロールの配信をトラブルシューティングする前にプロビジョニングを確認します。

1. エンタープライズ アプリケーションの **ユーザー** アプリ ロールを含むアクセス パッケージを開き、**[割り当て]** を選択し、ユーザーの割り当てを選択して詳細を確認します。 エラーなしで配信が完了したことを確認します。 アクセス [パッケージの割り当ての表示](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#view-who-has-an-assignment)を参照してください。
2. アプリケーション管理者に、ユーザーが [プロビジョニングのスコープ内](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial#step-4-define-who-is-in-scope-for-provisioning)にあるかどうかを確認させます。
3. [プロビジョニング ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-provisioning-logs)でユーザーのプロビジョニング結果を確認します。 [Snowflake プロビジョニング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial)を使用してエラーを解決します。
4. ロールの配信を再試行する前に、対応するユーザーが Snowflake に存在することを確認します。

#### ロールの割り当てが行われていない

失敗したロール割り当ての配信エラーを表示するには:

1. Microsoft Entra 管理センターでアクセス パッケージを開きます。
2. **要求**を選択し、対象の要求を開きます。
3. 配信エラーが一覧表示されている場合は、エラー数を選択して詳細を表示します。
4. エラーが発生したリソースを、パッケージで構成されているリソースおよびロールと比較します。

完全な手順については、「 [要求の配信エラーを表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#view-a-requests-delivery-errors)」を参照してください。

考えられる原因と次の手順を確認します。

- **ユーザーとロール:** Snowflake 管理者に、対象のユーザーとリソースについて Snowflake でのアクセスを確認 させます。 このプロシージャには、オプションのテスト ロールの例が含まれています。 報告された配信エラーをキャプチャします。
- **共有データベース:** 共有 Snowflake データベースへのアクセス権の付与はサポートされていません。
- **再試行:** 原因を修正したら、該当する場合は [要求を再処理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#reprocess-a-request) に従ってください。 要求の処理中は、置換の割り当てを避けてください。

#### トラブルシューティング情報の収集

問題が解決しない場合は、承認されたサポート プロセスを通じて次の項目を提供してください。

- **コンテキスト:** 操作時間とタイム ゾーン、エンタープライズ アプリケーション、アクセス パッケージ。
- **リソースとロール:** 選択した Snowflake リソースとロール名。
- **結果:** 要求のエラー詳細、プロビジョニングの結果、確認された Snowflake へのアクセス状況を取得します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-suggested-access-packages"} -->
## エンタイトルメント管理でマイ アクセスの推奨アクセス パッケージを表示する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-suggested-access-packages
- Summary: 最も関連性の高いアクセス パッケージをすばやく見つけられるように、マイ アクセスで推奨されるアクセス パッケージをユーザーに表示する方法について説明します。

マイ アクセスでは、Microsoft Entra ID ガバナンス ユーザーはマイ アクセスで推奨されるアクセス パッケージのキュレーションされた一覧を表示できます。 この機能を使用すると、ユーザーは、使用可能なすべてのアクセス パッケージをスクロールすることなく、ピアのアクセス パッケージと以前の割り当てに基づいて、最も関連性の高いアクセス パッケージをすばやく表示できます。

推奨されるアクセス パッケージの一覧は、ユーザー (マネージャー、直属の部下、組織、チーム メンバー) に関連するユーザーを検索し、ユーザーのピアの内容に基づいてアクセス パッケージを推奨することによって作成されます。 ユーザーには、以前に割り当てられていたアクセス パッケージも推奨されます。

### エンド ユーザーがマイ アクセスで推奨されるアクセス パッケージを表示するための設定

マイ アクセスで推奨されるアクセス パッケージを有効にするには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**コントロール設定**&gt;**エンドユーザー向けマイアクセス設定**を参照します。

    [Image: オプトイン機能選択オプションのスクリーンショット。]
3. [マイ アクセス] の [提案されたアクセス パッケージの分析情報を表示する] で、[ *過去の割り当て]、[過去の割り当てとピア (名前なし*)]、または [ *過去の割り当てと名前を持つピア*] を選択します。
4. **[保存] を選択します**。
5. https://myaccess.microsoft.comのマイ アクセス ポータルにサインインします。 **[アクセス パッケージ**] を選択して、推奨されるアクセス パッケージを表示します。[Image: 推奨されるアクセス パッケージのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-ticketed-provisioning"} -->
## Microsoft Entra エンタイトルメント管理統合を使用した ServiceNow チケットの自動作成 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-ticketed-provisioning
- Summary: このチュートリアルでは、カスタム拡張機能と Logic Apps を使用した、エンタイトルメント管理との ServiceNow の統合によるチケット プロビジョニングについて説明します。

シナリオ: このシナリオでは、割り当てを受け取ってアプリへのアクセスが必要なユーザーの手動プロビジョニングのために、カスタム拡張機能と Logic Apps を使用して ServiceNow チケットを自動的に生成する方法について説明します。

このチュートリアルでは、次の情報を学習します。

- ロジック アプリ ワークフローを既存のカタログに追加する。
- 既存のアクセス パッケージ内のポリシーにカスタム拡張機能を追加する。
- エンタイトルメント管理ワークフローを再開するために Microsoft Entra ID にアプリケーションを登録する
- Automation 認証用に ServiceNow を構成する。
- アクセス パッケージへのアクセスをエンド ユーザーとして要求する。
- 要求されたアクセス パッケージへのアクセスをエンド ユーザーとして受け取る。

### 前提条件

- アクティブな Azure サブスクリプションを持つ Microsoft Entra ユーザー アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)できます。
- 次のいずれかの最小特権ロール: クラウド アプリケーション管理者、アプリケーション管理者、またはサービス プリンシパルの所有者。
- ローマ以上の [ServiceNow インスタンス](https://www.servicenow.com/)
- SSO と ServiceNow との統合。 これがまだ構成されていない場合は、続行する前に、「[チュートリアル: Microsoft Entra シングル サインオン (SSO) と ServiceNow の統合](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servicenow-tutorial) 」を参照してください。

注

これらの手順を完了するときは、最小限の特権ロールを使用することをお勧めします。

### エンタイトルメント管理のためにロジック アプリ ワークフローを既存のカタログに追加する

ロジック アプリ ワークフローを既存のカタログに追加するには、ここでロジック アプリを作成するための ARM テンプレートを使用します。

。

[Image: ロジック アプリ ARM テンプレートのスクリーンショット。]

リソース グループの詳細と、ロジック アプリを関連付けるカタログ ID を指定し、購入を選択します。 新しいカタログを作成する方法の詳細については、「 [エンタイトルメント管理でリソースのカタログを作成および管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)」を参照してください。

カタログが作成されたら、次の手順を実行してロジック アプリ ワークフローを追加します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とリソース グループ所有者があります。
2. 左側のメニューで、[カタログ] を選択 **します**。
3. カスタム拡張機能を追加するカタログを選択し、左側のメニューで [ **カスタム拡張機能**] を選択します。
4. ヘッダー ナビゲーション バーで、[ **カスタム拡張機能の追加]** を選択します。
5. [ **基本** ] タブで、カスタム拡張機能の名前とワークフローの説明を入力します。 これらのフィールドは、カタログの **[カスタム拡張機能** ] タブに表示されます。 [Image: エンタイトルメント管理用のカスタム拡張機能を作成するスクリーンショット。]
6. [要求**ワークフロー**] として**拡張機能の種類**を選択し、作成中に要求されたアクセス パッケージのポリシー ステージに対応します。 [Image: エンタイトルメント管理のカスタム拡張機能の動作アクション タブのスクリーンショット。]
7. 拡張機能にリンクされたロジック アプリがタスクを完了し、管理者が再開アクションを送信してプロセスを続行するまで、関連付けられているアクセス パッケージ アクションを一時停止する拡張機能**構成**で **[起動**] を選択して待機します。 このプロセスの詳細については、「 [エンタイトルメント管理プロセスを一時停止するカスタム拡張機能の構成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes)参照してください。
8. 前の手順でロジック アプリが作成されたため、[ **詳細** ] タブの [*新しいロジック アプリの作成*] フィールドで [いいえ] を選択します。 ただし、ロジック アプリ名と共に、Azure サブスクリプションとリソース グループの詳細を指定する必要があります。 [Image: エンタイトルメント管理のカスタム拡張機能の詳細タブのスクリーンショット。]
9. [ **確認と作成]** で、カスタム拡張機能の概要を確認し、ロジック アプリの呼び出しの詳細が正しいことを確認します。 次に、[ **作成**] を選択します。
10. 作成されると、ロジック アプリは、カスタム拡張機能ページのカスタム拡張機能の横にある **ロジック アプリ** でアクセスできるようになります。 これは、アクセス パッケージ ポリシーで呼び出すことができます。 [Image: カスタム拡張機能リストのスクリーンショット。]

ヒント

エンタイトルメント管理プロセスを一時停止するカスタム拡張機能機能の詳細については、「エンタイトルメント管理プロセスを [一時停止するカスタム拡張機能の構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes)」を参照してください。

### 既存のアクセス パッケージ内のポリシーにカスタム拡張機能を追加する

カタログでカスタム拡張機能を設定した後、管理者はポリシーを使用してアクセス パッケージを作成し、要求が承認されたときにカスタム拡張機能をトリガーできます。 これにより、特定のアクセス要件を定義し、組織のニーズに合わせてアクセス レビュー プロセスを調整できます。

1. 少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)として Microsoft Entra ポータルで、[ **アクセス パッケージ**] を選択します。

    ヒント

    このタスクを完了できる他の最小限の特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. 既に作成されているアクセス パッケージの一覧から、カスタム拡張機能 (ロジック アプリ) を追加するアクセス パッケージを選択します。
3. [ポリシー] タブに移動し、ポリシーを選択して、[ **編集]** を選択します。
4. ポリシー設定で、[ **カスタム拡張機能** ] タブに移動します。
5. **ステージ**の下のメニューで、このカスタム拡張機能 (ロジック アプリ) のトリガーとして使用するアクセス パッケージ イベントを選択します。 このシナリオでは、アクセス パッケージが承認されたときにカスタム拡張機能ロジック アプリ ワークフローをトリガーするには、[ **要求が承認されました**] を選択します。

    注

    アクセス許可が以前付与されていた期限切れの割り当てについて ServiceNow チケットを作成するには、"割り当てが削除されました" の新しいステージを追加し、LogicApp を選択します。
6. [カスタム拡張機能] の下のメニューで、このアクセス パッケージに追加するために上記のステップで作成したカスタム拡張機能 (ロジック アプリ) を選択します。 選択したアクションは *、when フィールド* で選択されたイベントが発生したときに実行されます。
7. [ **更新]** を選択して、既存のアクセス パッケージのポリシーに追加します。 [Image: アクセス パッケージのカスタム拡張機能の詳細のスクリーンショット。]

注

**新しいアクセス パッケージ**を作成する場合は、[新しいアクセス パッケージ] を選択します。 アクセス パッケージを作成する方法の詳細については、「 [エンタイトルメント管理で新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」を参照してください。 既存のアクセス パッケージを編集する方法の詳細については、「 [Microsoft Entra エンタイトルメント管理でアクセス パッケージの要求設定を変更](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-and-edit-an-existing-policys-request-settings)する」を参照してください。

### Microsoft Entra 管理センターでシークレットにアプリケーションを登録する

Azure では、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/secrets/about-secrets) を使用して、パスワードなどのアプリケーション シークレットを格納できます。 Microsoft Entra 管理センター内のシークレットにアプリケーションを登録するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **Entra ID**&gt;**App 登録に移動します**。
3. [管理] で、[アプリの登録] &gt; [新規登録] を選択します。
4. アプリケーションの表示名を入力します。
5. サポートされているアカウントの種類に、[この組織のディレクトリ内のアカウントのみ] を選択します。
6. [登録] を選択します。

アプリケーションを登録したら、次の手順に従ってクライアント シークレットを追加する必要があります。

1. **Entra ID**&gt;**App 登録に移動します**。
2. アプリケーションを選択します。
3. &gt;[証明書とシークレット]&gt;[クライアント シークレット][新しいクライアント シークレット] を選択します。
4. クライアント シークレットの説明を追加します。
5. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。
6. [追加] を選択します。

注

アプリケーションの登録の詳細については、「 [クイック スタート: Microsoft ID プラットフォームにアプリを登録する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。

作成されたアプリケーションが [MS Graph 再開 API](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignmentrequest-resume) を呼び出すのを承認するには、次の手順を実行します。

1. Microsoft Entra 管理センター [Identity Governance - Microsoft Entra 管理センター](https://entra.microsoft.com/#view/Microsoft_AAD_ERM/DashboardBlade/%7E/elmEntitlement) に移動します
2. 左側のメニューで、[カタログ] を選択 **します**。
3. カスタム拡張機能を追加したカタログを選択します。
4. [ロールと管理者] メニューを選択し、[+ アクセス パッケージ割り当てマネージャーの追加] を選択します。
5. [メンバーの選択] ダイアログ ボックスで、作成されたアプリケーションを名前またはアプリケーション ID で検索します。 アプリケーションを選択し、[選択] ボタンを選択 します。

ヒント

委任とロールの詳細については、Microsoft の公式ドキュメント「 [権利管理における委任とロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate)」を参照してください。

### Automation 認証用に ServiceNow を構成する

この時点で、ServiceNow チケットのクローズ後にエンタイトルメント管理ワークフローを再開するように ServiceNow を構成します。

1. 次の手順に従って、ServiceNow Application Registry に Microsoft Entra アプリケーションを登録します。
    1. ServiceNow にサインインし、[Application Registry] に移動します。
    2. [*新規*] を選択し、[**サード パーティの OAuth プロバイダーに接続する**] を選択します。
    3. アプリケーションの名前を指定し、[Default Grant type] で [Client Credentials] を選択します。
    4. Microsoft Entra 管理センターに Microsoft Entra アプリケーションを登録したときに生成されたクライアント名、ID、クライアント シークレット、認可 URL、トークン URL を入力します。
    5. アプリケーションを送信します。 [Image: ServiceNow 内のアプリケーション レジストリのスクリーンショット。]
2. 次の手順に従って、System Web Service の REST API メッセージを作成します。
    1. [System Web Services] の [REST API Messages] セクションに移動します。
    2. [New] ボタンを選択して、新しい REST API メッセージを作成します。
    3. すべての必須フィールドに入力します。これにはエンドポイント URL の指定を含みます: `https://learn.microsoft.com/en-us/graph/api/accesspackageassignmentrequest-resume?view=graph-rest-1.0&tabs=http`
    4. 必要なヘッダーの場合: コンテンツ タイプ: `application/json`
    5. [Authentication] で [OAuth2.0] を選択し、アプリ登録プロセス中に作成された OAuth プロファイルを選択します。
    6. [*送信]* ボタンを選択して変更を保存します。
    7. [System Web Services] の [REST API Messages] セクションに戻ります。
    8. [Http 要求] を選択し、[*新規*] を選択します。 名前を入力し、Http メソッドとして [POST] を選択します。
    9. Http 要求で、次の API スキーマを使用して Http クエリ パラメーターのコンテンツを追加します。

        ```http
        {
        "data": {
            "@odata.type": "#microsoft.graph.accessPackageAssignmentRequestCallbackData",
            "customExtensionStageInstanceDetail": "Resuming-Assignment for user",
            "customExtensionStageInstanceId": "${StageInstanceId}",
            "stage": "${Stage}"
                  },
                  "source": "ServiceNow",
                    "type": "microsoft.graph.accessPackageCustomExtensionStage.${Stage}"
                    }
        ```
    10. [*送信]* を選択して変更を保存します。 [Image: ServiceNow 内での再開呼び出しの選択のスクリーンショット。]

        [Image: ServiceNow 内の http 要求のスクリーンショット。]
3. 要求テーブル スキーマの変更: 要求テーブル スキーマを変更するには、次の図に示す 3 つのテーブルに変更を加えます。 [Image: ServiceNow 内の要求テーブル スキーマのスクリーンショット。]4 列のラベルと型を文字列として追加します。
    - アクセスパッケージ割り当てリクエストID (AccessPackageAssignmentRequestId)
    - アクセスパッケージ割り当てステージ
    - ステージインスタンスID
    - EntraユーザーオブジェクトID
4. フロー デザイナーを使用してワークフローを自動化するには、次の手順を実行します。
    1. ServiceNow にサインインし、[Flow Designer] に移動します。
    2. [*新規*] ボタンを選択し、新しいアクションを作成します。
    3. 前の手順で作成した System Web Service の REST API メッセージを呼び出すアクションを追加します。 [Image: ServiceNow 内でエンタイトルメント管理プロセスを再開するフロー デザイナー スクリプトのスクリーンショット。] アクションのスクリプト: (前の手順で作成した列ラベルを使用してスクリプトを更新します)。

        ```
        (function execute(inputs, outputs) {
            gs.info("AccessPackageAssignmentRequestId: " + inputs['accesspkgassignmentrequestid']);
            gs.info("StageInstanceId: " + inputs['customextensionstageinstanceid'] );
            gs.info("Stage: " + inputs['assignmentstage']);
            var r = new sn_ws.RESTMessageV2('Resume ELM WorkFlow', 'RESUME');
            r.setStringParameterNoEscape('AccessPackageAssignmentRequestId', inputs['accesspkgassignmentrequestid']);
            r.setStringParameterNoEscape('StageInstanceId', inputs['customextensionstageinstanceid'] );
            r.setStringParameterNoEscape('Stage', inputs['assignmentstage']);
            var response = r.execute();
            var responseBody = response.getBody();
            var httpStatus = response.getStatusCode();
            var requestBody =  r.getRequestBody();
            gs.info("requestBody: " + requestBody);
            gs.info("responseBody: " + responseBody);
            gs.info("httpStatus: " + httpStatus);
            })(inputs, outputs); 
        ```
    4. アクションを保存します。
    5. [*新規*] ボタンを選択して、新しいフローを作成します。
    6. フロー名を入力し、[Run as – System User] を選択し、[submit] を選択します。
5. ServiceNow 内にトリガーを作成するには、次の手順に従います。
    1. *トリガーを追加* を選択し、*更新* トリガーを選択して、更新ごとにトリガーを実行します。
    2. 次の図に示すように条件を更新してフィルター条件を追加します。 [Image: ServiceNow 呼び出しエンタイトルメント管理再開 API のスクリーンショット]
    3. [完了] を選択します。
    4. [アクションの追加] を選択 [Image: します。フロー ダイアグラム トリガーのスクリーンショット。]
    5. アクションを選択し、前の手順で作成したアクションを選択します。 [Image: フロー デザイナーのアクションの選択のスクリーンショット。]
    6. 新しく作成した列を要求レコードから適切なアクション パラメーターにドラッグ アンド ドロップします。
    7. [Done]、[Save]、[Activate] の順に選択します。 [Image: フロー デザイナー内での保存とアクティブ化のスクリーンショット。]

### アクセス パッケージへのアクセスをエンド ユーザーとして要求する

エンド ユーザーがアクセス パッケージへのアクセスを要求すると、要求は適切な承認者に送信されます。 承認者が承認を許可すると、エンタイトルメント管理によってロジック アプリが呼び出されます。 その後、ロジック アプリでは ServiceNow を呼び出して新しい要求/チケットが作成され、エンタイトルメント管理は ServiceNow からのコールバックを待機します。

[Image: アクセス パッケージの要求のスクリーンショット。]

### 要求されたアクセス パッケージへのアクセスをエンド ユーザーとして受け取る

IT サポート チームは、前に作成されたチケットによる必要なプロビジョニングを実行し、ServiceNow チケットを閉じます。 チケットが閉じられると、ServiceNow ではエンタイトルメント管理ワークフローを再開するための呼び出しがトリガーされます。 要求が完了すると、要求元は要求が処理されたことを示す通知をエンタイトルメント管理から受け取ります。 この合理化されたワークフローにより、アクセス要求が効率的に処理され、ユーザーに迅速に通知されるようになります。

[Image: マイ アクセス要求履歴のスクリーンショット。]

注

チケットが 14 日以内に閉じられていない場合、エンド ユーザーは MyAccess ポータルに "割り当てに失敗しました" と表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-troubleshoot"} -->
## エンタイトルメント管理のトラブルシューティング - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot
- Summary: Microsoft Entra エンタイトルメント管理をトラブルシューティングする際に確認しておくべき事項について説明します。

この記事では、エンタイトルメント管理のトラブルシューティングに役立てるために確認する必要がある事項について説明します。

### 管理

- エンタイトルメント管理を構成するときにアクセス拒否メッセージが表示され、全体管理者である場合は、ディレクトリに [Microsoft Entra ID P2 または Microsoft Entra ID Governance (または EMS E5) ライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#license-requirements)があることを確認します。 期限切れの Microsoft Entra ID P2 または Microsoft Entra ID ガバナンスのサブスクリプションをごく最近更新した場合、ライセンス更新が反映されるまでに 8 時間かかることがあります。
- テナントの Microsoft Entra ID P2 または Microsoft Entra ID Governance ライセンスの有効期限が切れている場合は、新しいアクセス要求を処理したり、アクセス レビューを実行したりできません。
- アクセス パッケージの作成時または表示時にアクセス拒否メッセージが表示され、カタログ作成者グループのメンバーである場合は、最初のアクセス パッケージを作成する前に [カタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create) する必要があります。

### リソース

- アプリケーションのロールはアプリケーション自体によって定義され、Microsoft Entra ID で管理されます。 アプリケーションにリソース ロールがない場合は、エンタイトルメント管理によってユーザーが **既定のアクセス** ロールに割り当てられます。

    Microsoft Entra 管理センターには、アプリケーションとして選択できないサービスのサービス プリンシパルが表示される場合もあります。 特に、 **Exchange Online** と **SharePoint Online** はサービスであり、ディレクトリにリソース ロールを持つアプリケーションではないため、アクセス パッケージに含めることはできません。 代わりに、グループ ベースのライセンスを使用して、それらのサービスへのアクセスを必要とするユーザーに対して適切なライセンスを確立します。
- 認証に関して個人用の Microsoft アカウント ユーザーのみをサポートし、ディレクトリ内の組織アカウントをサポートしないアプリケーションは、アプリケーション ロールを持たず、アクセス パッケージ カタログに追加することはできません。
- グループがアクセス パッケージ内のリソースになるためには、そのグループが Microsoft Entra ID で変更可能である必要があります。 オンプレミスの Active Directory に由来するグループは、その所有者またはメンバー属性を Microsoft Entra ID で変更できないため、リソースとして割り当てることができません。 配布グループとして Exchange Online に由来するグループも Microsoft Entra ID で変更できません。
- SharePoint Online のドキュメント ライブラリおよび個別のドキュメントはリソースとして追加できません。 代わりに、 [Microsoft Entra セキュリティ グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups)を作成し、そのグループとサイトロールをアクセス パッケージに含めます。SharePoint Online では、そのグループを使用してドキュメント ライブラリまたはドキュメントへのアクセスを制御します。
- アクセス パッケージで管理するリソースにユーザーが既に割り当てられている場合は、それらのユーザーが適切なポリシーに基づいてアクセス パッケージに割り当てられているかどうかを確認してください。 たとえば、既にユーザーがいるグループをアクセス パッケージに含めるとよいでしょう。 グループ内のこれらのユーザーが引き続きアクセスを必要とする場合、これらのユーザーは、アクセス パッケージに対する適切なポリシーを持ち、グループへのアクセスが不可能にならないようにする必要があります。 アクセス パッケージを割り当てるには、そのリソースを含むアクセス パッケージを要求するようにユーザーに依頼するか、またはアクセス パッケージにユーザーを直接割り当てます。 詳細については、「 [アクセス パッケージの要求と承認の設定を変更する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy)参照してください。
- チームのメンバーを削除すると、Microsoft 365 グループからも削除されます。 チームのチャット機能から削除されるタイミングは遅れる場合があります。 詳細については、「 [グループ メンバーシップ](https://learn.microsoft.com/ja-jp/microsoftteams/office-365-groups#group-membership)」を参照してください。

### アクセス パッケージ

- アクセス パッケージまたはポリシーを削除しようとしたときに、アクティブな割り当てがあることを示すエラー メッセージが表示されるのに、割り当てがあるユーザーが表示されない場合は、最近削除されたユーザーに、割り当てがあるかどうかを確認してください。 ユーザーが削除されてから 30 日間は、ユーザー アカウントを復元できます。

### 外部ユーザー

- 外部ユーザーがアクセス パッケージへのアクセスを要求する場合は、アクセス パッケージの **[マイ アクセス ポータル] リンク** を使用していることを確認します。 詳細については、「 [アクセス パッケージを要求するための共有リンク」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)参照してください。 外部ユーザーが **myaccess.microsoft.com** にアクセスするだけで、個人用アクセス ポータルの完全なリンクを使用していない場合は、組織内ではなく、自分の組織で利用できるアクセス パッケージが表示されます。
- 外部ユーザーがアクセス パッケージへのアクセスを要求できない場合、またはリソースにアクセスできない場合は、 [外部ユーザーの設定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#settings-for-external-users)を確認してください。
- ディレクトリにまだサインインしていない新規の外部ユーザーが、SharePoint Online サイトを含むアクセス パッケージを受信した場合、このアクセス パッケージは、ユーザーのアカウントが SharePoint Online でプロビジョニングされるまで、配信未完了として表示されます。 共有設定の詳細については、「 [SharePoint Online の外部共有設定を確認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#review-your-sharepoint-online-external-sharing-settings)する」を参照してください。

### リクエスト

- ユーザーがアクセス パッケージへのアクセスを要求する場合は、アクセス パッケージの **[マイ アクセス ポータル] リンク** を使用していることを確認します。 詳細については、「 [アクセス パッケージを要求するための共有リンク」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)参照してください。
- プライベート モードやシークレット モードに設定されたブラウザーを使用してマイ アクセス ポータルを開くと、サインインの動作に支障が生じる場合があります。 マイ アクセス ポータルにアクセスする際は、ブラウザーのプライベート モードやシークレット モードは使用しないようお勧めします。
- ディレクトリにまだ存在しないユーザーが、アクセス パッケージを要求するためにマイ アクセス ポータルにサインインする場合は、ユーザーが組織の自分のアカウントを使用して認証するようにします。 組織のアカウントとして使用できるのは、リソース ディレクトリ内のアカウント、またはアクセス パッケージのいずれかのポリシーに含まれるディレクトリ内のアカウントです。 ユーザーのアカウントが組織のアカウントでない場合、または認証するディレクトリがポリシーに含まれていない場合は、ユーザーにアクセス パッケージが表示されません。 詳細については、「 [アクセス パッケージへのアクセスを要求する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access)参照してください。
- リソース ディレクトリへのサインインがブロックされた場合、ユーザーはマイ アクセス ポータルでアクセスを要求できなくなります。 ユーザーがアクセスを要求できるようにするには、ユーザーのプロファイルからサインインのブロックを削除する必要があります。 サインイン ブロックを削除するには、Microsoft Entra 管理センターで **Entra ID**&gt;**Users** を参照し、ユーザーを選択し、[ **プロパティの編集**] を選択して **、[設定]** セクションを選択し、[ **アカウントが有効]** チェック ボックスをオンにします。 詳細については、「 [Microsoft Entra ID を使用してユーザーのプロファイル情報を追加または更新](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-user-profile-info)する」を参照してください。 [条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-users-groups#exclude-users)が原因でユーザーがブロックされたかどうかを確認することもできます。
- マイ アクセス ポータルで、ユーザーが要求者と承認者の両方である場合、[ **承認]** ページにアクセス パッケージの要求は表示されません。 これは、ユーザーが自分の要求を承認できないようにするための動作です。 ユーザーが要求しているアクセス パッケージで、別の承認者がポリシーに基づいて構成されていることを確めてください。 詳細については、「 [アクセス パッケージの要求と承認の設定を変更する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy)参照してください。

#### 要求の配信エラーを表示する

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**権利管理**&gt;**アクセス パッケージ**を参照します。
3. [ **要求] を選択します**。
4. 表示する要求を選択します。

    要求に配信エラーがある場合、要求の状態は **配信不能** または **部分的に配信されます**。

    配信エラーが発生した場合、配信エラーの数が要求の詳細ウィンドウに表示されます。
5. 数を選択して要求のすべての配信エラーを表示します。

#### 要求を再処理する

アクセス パッケージの再処理要求をトリガーした後にエラーが発生した場合は、システムで要求が再処理されるまで待つ必要があります。 システムでは数時間にわたって再処理が複数回試行されるため、この間に再処理を強制することはできません。

再処理できるのは、状態が [ **配信に失敗しました** ] または [ **一部配信** 済み] で、完了日が 1 週間未満の要求のみです。 それ以外の場合、 **再処理** ボタンは淡色表示されます。

[Image: [再処理] ボタンが淡色表示]

- 試用期間中にエラーが修正されると、要求の状態が **[配信中]** に変わります。 要求の再処理は、ユーザーが追加の操作を行わなくても実行されます。
- 試用期間中にエラーが修正されなかった場合、要求の状態は **[配信に失敗しました** ] または [ **一部配信済み**] になります。 その後、 **再処理** ボタンを使用できます。 要求の再処理には 7 日間かかります。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. アクセス パッケージを開くには、**ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ**を参照します。
3. [ **要求] を選択します**。
4. 再処理する要求を選択します。
5. 要求の詳細ウィンドウで、[ **要求の再処理**] を選択します。

    [Image: 失敗した要求を再処理する]

#### 保留中の要求をキャンセルする

キャンセルできるのは、まだ配信されていないか、配信に失敗した保留中の要求のみです。 それ以外の場合、 **キャンセル** ボタンは淡色表示されます。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. アクセス パッケージを開くには、**ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ**を参照します。
3. [ **要求] を選択します**。
4. キャンセルする要求を選択します。
5. 要求の詳細ウィンドウで、[ **要求の取り消し**] を選択します。

### 自動割り当てポリシー

- 各自動割り当てポリシーでは、ルールのスコープに最大 15,000 人のユーザーを含めることができます。 それ以外のユーザーには、たとえルールの対象者であってもアクセス権が割り当てられない可能性があります。

### 複数のポリシー

- エンタイトルメント管理は、最小限の特権のベスト プラクティスを踏襲しています。 該当するポリシーが複数あるアクセス パッケージへのアクセスをユーザーが要求すると、より厳しい (つまり具体的な) ポリシーが汎用的なポリシーよりも確実に優先されるように働き掛けるロジックがエンタイトルメント管理によって含められます。 ポリシーが汎用的である場合、要求元にポリシーが表示されないか、またはより厳しいポリシーが自動的に選択されます。
- たとえば、ディレクトリのユーザー向けに 2 つのポリシーを含んだアクセス パッケージを考えてみてください。要求元には、その両方のポリシーが当てはまるとします。 1 つ目は、要求元を含む特定のユーザーを対象としたポリシーです。 2 番目のポリシーは、ディレクトリ内のすべてのユーザーに対して行われます。 このシナリオでは、1 つ目のポリシーの方が厳しいため、要求元に対してそれが自動的に選択されます。 要求元には、2 つ目のポリシーを選択するオプションは提供されません。
- 複数のポリシーが該当する場合、自動的に選択されるポリシー (要求元に表示されるポリシー) は、次の優先順位ロジックに基づいて決定されます。

    | ポリシーの優先度 | 範囲 |
    | --- | --- |
    | P1 | ディレクトリ内の特定のユーザーとグループ、または接続されている特定の組織 |
    | P2 | ディレクトリ内のすべてのメンバー (ゲストを除く) |
    | P3の | ディレクトリ内のすべてのユーザー (ゲストを含む) または接続されている特定の組織 |
    | P4 | 構成済みで接続されているすべての組織またはすべてのユーザー (接続されているすべての組織 + 新しい外部ユーザー) |

    より優先度の高いカテゴリにポリシーが属している場合、それよりも優先度が低いカテゴリは無視されます。 要求側に同じ優先度の複数のポリシーを表示する方法の例については、「ポリシーの [選択](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access#select-a-policy)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-verified-id-settings"} -->
## エンタイトルメント管理でアクセス パッケージの確認済み ID 設定を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings
- Summary: エンタイトルメント管理でアクセス パッケージの確認済み ID 設定を構成する方法について説明します。

アクセス パッケージ ポリシーを設定するときに、管理者は、それがディレクトリ内のユーザー、接続された組織、任意の外部ユーザーのいずれに対するものなのかを指定できます。 エンタイトルメント管理は、アクセス パッケージを要求するユーザーがポリシーのスコープ内であるかどうかを判断します。

要求プロセス中に、トレーニングの認定資格、仕事の承認、市民権の状態などの追加の ID 証明の提示をユーザーに求めることがあります。 アクセス パッケージ マネージャーは、要求元に、信頼された発行者からの資格情報を含む確認済み ID を提示するように要求できます。 これで、ユーザーが資格情報を提示し、アクセス パッケージ要求を送信した時点で、ユーザーの検証可能な資格情報が検証されたかどうかを承認者がすぐに確認できます。

アクセス パッケージ マネージャーは、アクセス権を要求する既存のポリシーを編集するか、新しいポリシーを追加することで、アクセス パッケージに対する確認済み ID 要件をいつでも含めることができます。

この記事では、アクセス パッケージの確認済み ID 要件設定を構成する方法について説明します。

### Prerequisites

開始する前に、 [Microsoft Entra Verified ID サービス](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview)を使用するようにテナントを設定する必要があります。 その方法の詳細な手順については、「 [Microsoft Entra Verified ID 用にテナントを構成](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)する」を参照してください。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### 確認済み ID 要件があるアクセス パッケージを作成する

アクセス パッケージに確認済み ID 要件を追加するには、アクセス パッケージの [要求] タブから開始する必要があります。確認済み ID 要件を新しいアクセス パッケージに追加するには、次の手順に従います。

**前提条件ロール**: グローバル管理者

Note

ID ガバナンス管理者、ユーザー管理者、カタログ所有者、または アクセス パッケージ マネージャーは、まもなくアクセス パッケージに確認済み ID 要件を追加できるようになります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセス パッケージ**を参照します。
3. [アクセス パッケージ] ページで、[ **+ 新しいアクセス パッケージ**] を選択します。
4. [要求] タブ **で** 、[ **必須の検証済み ID** ] セクションまでスクロールします。
5. [ **+ 発行者の追加]** を選択し、Microsoft Entra Verified ID ネットワークから発行者を選択します。 ユーザーに独自の資格情報を発行する場合は、「 [アプリケーションから Microsoft Entra Verified ID 資格情報を発行する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照してください。 [Image: Microsoft Entra の検証済み ID の発行者を選択します。]
6. 要求プロセス中にユーザーに提示する **資格情報の種類** を選択します。 [Image: Microsoft Entra 検証済み ID の資格情報の種類のスクリーンショット。]

    Note

    1 つの発行者から複数の資格情報の種類を選択した場合、ユーザーは選択したすべての種類の資格情報を提示する必要があります。 同様に、複数の発行者を含める場合、ユーザーはポリシーに含める各発行者の資格情報を提示する必要があります。 さまざまな発行者から異なる資格情報を提示するオプションをユーザーに提供するには、受け入れる発行者/資格情報の種類ごとに個別のポリシーを構成します。
7. [ **追加]** を選択して、検証済みの ID 要件をアクセス パッケージ ポリシーに追加します。
8. ユーザーに顔チェックを完了させる場合は、[ **顔チェックを必須にする**] を選択します。 これにより、アクセス パッケージを要求するユーザーに、検証済み ID に保存されている写真に対して、プライバシーに準拠したリアルタイムのセルフ チェックを実行するよう求められます。 チェック ボックスをオンにすると、ID の写真にマップされる要求名を選択するように求められます。 Face Check の詳細については、「 [Use Face Check with Microsoft Entra Verified ID](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)」を参照してください。

    [Image: [顔チェックが必要] オプションのスクリーンショット。]
9. 残りの設定の構成が完了したら、[確認 **と作成** ] タブで選択内容を確認できます。このアクセス パッケージ ポリシーのすべての検証済み ID 要件は、[ **検証済み ID** ] セクションで確認できます。 [Image: 検証済み ID の一覧のスクリーンショット。]

### 確認済み ID 要件があるアクセス パッケージを要求する

確認済み ID 要件があるアクセス パッケージを構成すると、ポリシーのスコープ内にあるエンド ユーザーは、マイ アクセス ポータルを使用してアクセスを要求できます。 同様に、承認者は、承認要求をレビューするときに要求者によって提示された VC の要求を確認できます。

要求者の手順は次のとおりです。

1. [`myaccess.microsoft.com`](https://myaccess.microsoft.com) に移動してサインインします。
2. アクセスを要求するアクセス パッケージを検索し (一覧のパッケージを参照するか、ページの上部にある検索バーを使用できます)、[ **要求**] を選択します。
3. アクセス パッケージで検証済み ID を提示する必要がある場合は、次のように灰色の情報バナーが表示されます。 [Image: アクセス パッケージの現在の検証済み ID オプションのスクリーンショット。]
4. [ **アクセスの要求] を**選択します。 ここで、QRコードが表示されます。 スマートフォンを使用して QR コードをスキャンします。 これにより Microsoft Authenticator が起動し、資格情報の共有が求められます。 [Image: 検証済み ID に QR コードを使用するスクリーンショット。]
5. アクセス パッケージに Face Check が必要な場合、要求するユーザーは、検証済み ID に保存されている写真に対してリアルタイムのセルフ チェックを実行する必要があります。 Face Check は、機密 ID データではなく、一致する結果のみを共有することで、ユーザーのプライバシーを保護します。
6. 資格情報を共有すると、マイ アクセスによって自動的に要求プロセスの次の手順に進みます。

### エンタイトルメント管理と検証済み ID セキュリティ パートナーの統合

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセス パッケージ**を参照します。
3. [アクセス パッケージ] ページで、[ **+ 新しいアクセス パッケージ**] を選択します。
4. [要求] タブ **で** 、[ **必須の検証済み ID** ] セクションまでスクロールします。
5. [ **+ 発行者の追加]** を選択し、Microsoft Entra Verified ID ネットワークから発行者を選択します。 ユーザーに独自の資格情報を発行する場合は、「 [アプリケーションから Microsoft Entra Verified ID 資格情報を発行する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照してください。 [Image: アクセス パッケージ内の発行者の検証済み ID のスクリーンショット。]
6. 手順 1 では、"発行者の種類を選択する" という 2 種類の発行者を選択できます。

    1. Microsoft Entra Verified ID Network - この Microsoft Entra Verified ID は、ドロップダウン リストから任意の検証済み ID 発行者を選択したものである可能性があります [Image: 検証済み ID ネットワーク発行者オプションのスクリーンショットです。]
    2. セキュリティ パートナー (サード パーティ プロバイダー) - [Microsoft Security Store](https://learn.microsoft.com/ja-jp/security/store/what-is-security-store) 統合を介して利用できる政府機関 ID 検証パートナー。 これは、選択した IDV パートナーの 1 つから発行された検証済み ID のプレゼンテーションを追加できるオプションを構成するための簡単な選択です。 次のドロップダウン選択では、管理者は[Image: 、発行者のセキュリティ パートナーリストのパートナースクリーンショット]からそれぞれの ID 検証オファーを購入する必要があります。
7. 「手順 1: 発行者を検索して、要求プロセス中にユーザーに提示する **資格情報の種類** を選択する」の 「Microsoft Entra Verified ID Network」の選択。
8. 手順 1 で [セキュリティ パートナー (サード パーティ プロバイダー)]を選択した場合、管理者が初めて発行者を選択する場合は、オファーを購入するための Security Store へのリンクが表示されます。 [Image: 検証パートナー オプションのスクリーンショット。]

    Note

    1 つの発行者から複数の資格情報の種類を選択した場合、ユーザーは選択したすべての種類の資格情報を提示する必要があります。 同様に、複数の発行者を含める場合、ユーザーはポリシーに含める各発行者の資格情報を提示する必要があります。 さまざまな発行者から異なる資格情報を提示するオプションをユーザーに提供するには、受け入れる発行者/資格情報の種類ごとに個別のポリシーを構成します。
9. [ **追加]** を選択して、検証済みの ID 要件をアクセス パッケージ ポリシーに追加します。
10. ユーザーに顔チェックを完了させる場合は、[ **顔チェックを必須にする**] を選択します。 これにより、アクセス パッケージを要求するユーザーに、検証済み ID に保存されている写真に対して、プライバシーに準拠したリアルタイムのセルフ チェックを実行するよう求められます。 チェック ボックスをオンにすると、ID の写真にマップされる要求名を選択するように求められます。 Face Check の詳細については、「 [Microsoft Entra Verified ID で Face Check を使用し、大規模な高保証検証のロックを解除する](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)」を参照してください。 [Image: 確認済み ID を持つ顔チェック オプションのスクリーンショット。]
11. このアクセス パッケージ ポリシーの残りの設定を完了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/governance-custom-alerts"} -->
## Identity Governance のカスタム アラート - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/governance-custom-alerts
- Summary: この記事では、Microsoft Entra ID ガバナンスでカスタム アラートを作成する方法について説明します。

Azure Active Directory Identity Governance を使うと、組織内のユーザーがアクションを実行する必要があるとき (たとえば、リソースへのアクセス要求を承認する)、またはビジネス プロセスが正常に機能していないとき (たとえば、新規採用者がプロビジョニングされていない場合) に、ユーザーに簡単にアラートを送ることができます。

次の表は、Microsoft Entra ID Governance が提供する標準的な通知の一部を示しています。 これには、組織内のターゲット ペルソナ、アラートの方法、およびアラートを受け取るタイミングが含まれます。

**既存の標準通知のサンプル**

| ペルソナ | アラート方法 | 適時性 | アラートの例 |
| --- | --- | --- | --- |
| 最終利用者 | Email | 議事録 | このアクセス要求を承認または拒否する必要があります。要求したアクセスが承認されたら、新しいアプリを使用します。[詳細情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process#email-notifications-table) |
| 最終利用者 | Email | 日 | 要求したアクセスは来週期限切れになります。更新してください。 [詳細情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-process#email-notifications-table) |
| 最終利用者 | Email | 日 | Woodgroveへようこそ、こちらがあなたの一時的なアクセス パスです。 [詳細情報。](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager) |
| ヘルプ デスク | ServiceNow | 議事録 | ユーザーをレガシ アプリケーションに手動でプロビジョニングする必要があります。 [詳細情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-ticketed-provisioning) |
| IT 運用 | Email | 時間 | 新しく採用された従業員が Workday からインポートされません。 [詳細情報](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-quarantine-status) |

### カスタム アラート通知

Azure AD Identity Governance によって提供される標準通知に加えて、組織はニーズに合わせてカスタム アラートを作成できます。

Azure AD Identity Governance サービスによって実行されるすべてのアクティビティは、Microsoft Entra の[監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)に記録されます。 Azure Monitor Log Analytics ワークスペースにログをプッシュすることで、組織はカスタム アラートを作成できます。

次のセクションでは、ユーザーが Azure AD Identity Governance と Azure Monitor を統合して作成できるカスタム アラートの例を示します。 Azure Monitor を使用すると、組織は生成されるアラート、アラートの受信者、アラートの受信方法 (電子メール、SMS、[ヘルプ デスク チケット](https://learn.microsoft.com/ja-jp/azure/azure-monitor/alerts/itsm-connector-secure-webhook-connections-azure-configuration) など) をカスタマイズできます。

| 機能 | アラートの例 |
| --- | --- |
| アクセス レビュー | アクセス レビューが削除されたときに、IT 管理者に警告します。 |
| 権利管理 | ユーザーがアクセス パッケージを使わずにグループに直接追加されたときに、IT 管理者に警告します。 |
| 権利管理 | 新しい接続されている組織が追加されたときに、IT 管理者に警告します。 |
| 権利管理 | カスタム拡張機能が失敗したときに、IT 管理者に警告します。 |
| 権利管理 | 承認を必要とせずにエンタイトルメント管理アクセス パッケージの割り当てポリシーが作成または更新されたときに、IT 管理者に警告します。 |
| ライフサイクル ワークフロー | 特定のワークフローが失敗したときに、IT 管理者に警告します。 |
| マルチテナント コラボレーション | テナント間同期が有効にされたときに、IT 管理者に警告します |
| マルチテナント コラボレーション | テナント間アクセス ポリシーが有効にされたときに、IT 管理者に警告します |
| Privileged Identity Management | PIM アラートが無効にされたときに、IT 管理者に警告します。 |
| Privileged Identity Management | PIM の外部でロールが付与されたときに IT 管理者に警告します。 |
| プロビジョニング | 過去 1 日にプロビジョニングの失敗が急増した場合は、IT 管理者に警告します。 |
| プロビジョニング | 誰かがプロビジョニング構成を開始、停止、無効化、再起動、または削除したときに、IT 管理者に警告します。 |
| プロビジョニング | プロビジョニング ジョブが検疫状態になったときに IT 管理者に通知します。 |

### アクセスレビュー

#### [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)が削除されたときに IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Delete access review"
```

### 権利管理

#### [アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)を使用せずにユーザーがグループに直接追加されたときに、IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where parse_json(tostring(TargetResources[1].id)) in ("InputGroupID", "InputGroupID")
| where ActivityDisplayName == "Add member to group"
| extend ActorName = tostring(InitiatedBy.app.displayName)
| where ActorName != "Azure AD Identity Governance - User Management"
```

#### 新しい[接続された組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)が作成されたときに IT 管理者に警告します。 この組織のユーザーは、すべての接続されている組織で利用できるリソースへのアクセスを要求できるようになります。

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Create connected organization"
| mv-expand AdditionalDetails
| extend key = AdditionalDetails.key, value = AdditionalDetails.value
| extend tostring(key) == "Description"
| where key == "Description"
| parse value with * "\n" TenantID 
| distinct TenantID
```

#### エンタイトルメント管理の [カスタム拡張機能](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) が失敗した場合に IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Execute custom extension"
| where Result == "success"
| mvexpand TargetResources 
| extend  CustomExtensionName=TargetResources.displayName
| where CustomExtensionName in ('<input custom extension name>', '<input custom extension name>')
```

#### エンタイトルメント管理アクセス パッケージ割り当てポリシーが [承認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy)を必要とせずに作成または更新された場合に、IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where ActivityDisplayName in ("Create access package assignment policy", "Update access package assignment policy")
| extend AdditionalDetailsParsed = parse_json(AdditionalDetails)
| mv-expand AdditionalDetailsParsed
| extend Key = tostring(AdditionalDetailsParsed.key), Value = tostring(AdditionalDetailsParsed.value)
| summarize make_set(Key), make_set(Value) by ActivityDisplayName, CorrelationId
| where set_has_element(set_Key, "IsApprovalRequiredForAdd") and set_has_element(set_Value, "False")
| where set_has_element(set_Key, "SpecificAllowedTargets") and not(set_has_element(set_Value, "None"))
```

### ライフサイクル ワークフロー

#### 特定の [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows) が失敗した場合に IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where Category == "WorkflowManagement"
| where ActivityDisplayName in ('On-demand workflow execution completed', 'Scheduled workflow execution completed')
| where Result != "success"
| mvexpand TargetResources 
| extend  WorkflowName=TargetResources.displayName
| where WorkflowName in ('input workflow name', 'input workflow name')
| extend WorkflowType = AdditionalDetails[0].value 
| extend DisplayName = AdditionalDetails[1].value 
| extend ObjectId = AdditionalDetails[2].value 
| extend UserCount = AdditionalDetails[3].value 
| extend Users = AdditionalDetails[4].value 
| extend RequestId = AdditionalDetails[5].value 
| extend InitiatedBy = InitiatedBy.app.displayName 
| extend Result = Result 
| project WorkflowType, DisplayName, ObjectId, UserCount, Users, RequestId, Id, Result,ActivityDisplayName
```

アラート ロジック

- 基準: 結果の数
- 演算子: 等しい
- しきい値: 0

### マルチテナント コラボレーション

#### 新しい[テナント間アクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)が作成されたときに IT 管理者に警告します。 これにより、組織は、新しい組織との関係が形成されたことを検出できます。

*クエリ*

```
AuditLogs
| where OperationName == "Add a partner to cross-tenant access setting"
| where parse_json(tostring(TargetResources[0].modifiedProperties))[0].displayName == "tenantId"
| extend initiating_user=parse_json(tostring(InitiatedBy.user)).userPrincipalName
| extend source_ip=parse_json(tostring(InitiatedBy.user)).ipAddress
| extend target_tenant=parse_json(tostring(TargetResources[0].modifiedProperties))[0].newValue
| project TimeGenerated, OperationName,initiating_user,source_ip, AADTenantId,target_tenant
| project-rename source_tenant= AADTenantId
```

#### 管理者は、[インバウンド テナント間同期ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/multi-tenant-organizations/cross-tenant-synchronization-configure)が "true" に設定されている場合にアラートを受け取ることができます。 これにより、貴社は他の組織がテナントにIDを同期する承認を受けた時を検出することができます。

*クエリ*

```
AuditLogs
| where OperationName == "Update a partner cross-tenant identity sync setting"
| extend a = tostring(TargetResources)
| where a contains "true"
| where parse_json(tostring(TargetResources[0].modifiedProperties))[0].newValue contains "true"
```

アラート ロジック

### 特権ID管理

#### 特定の [PIM セキュリティ アラート](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-configure-security-alerts) が無効になった場合は、IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Disable PIM alert"
```

#### PIM の外部のロールにユーザーが追加されたときに IT 管理者に警告する

次のクエリは templateId に基づいています。 テンプレート ID の一覧は[こちら](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)で確認できます。

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Add member to role"
| where parse_json(tostring(TargetResources[0].modifiedProperties))[2].newValue in ("\"INPUT GUID\"")
```

### プロビジョニング

**過去 1 日にプロビジョニングの失敗が急増した場合は、IT 管理者に警告します。** ログ分析でアラートを構成する場合は、集計の粒度を 1 日に設定します。

*クエリ*

```
AADProvisioningLogs
| where JobId == "<input JobId>"
| where resultType == "Failure"
```

アラート ロジック

- 基準: 結果の数
- 演算子: より大きい
- しきい値: 10

#### 誰かがプロビジョニング構成を開始、停止、無効化、再起動、または削除したときに、IT 管理者に警告します。

*クエリ*

```
AuditLogs
| where ActivityDisplayName in ('Add provisioning configuration','Delete provisioning configuration','Disable/pause provisioning configuration', 'Enable/restart provisioning configuration', 'Enable/start provisioning configuration')
```

#### プロビジョニング ジョブが[検疫状態](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-quarantine-status)になったときに IT 管理者に通知します

*クエリ*

```
AuditLogs
| where ActivityDisplayName == "Quarantine"
```

**次のステップ**

- [Azure Monitor ログ分析を使用して Microsoft Entra アクティビティ ログを分析](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-analyze-activity-logs-log-analytics)
- [Azure Monitor ログでクエリの使用を開始する](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/get-started-queries)
- [Azure ポータルでアラートグループを作成および管理する](https://learn.microsoft.com/ja-jp/azure/azure-monitor/alerts/action-groups)
- [Microsoft Entra ID 用のログ分析ビューをインストールして使用する](https://learn.microsoft.com/ja-jp/azure/azure-monitor/visualize/workbooks-view-designer-conversion-overview)
- [Azure Monitor におけるエンタイトルメント管理でのログとレポートのアーカイブ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/governance-dashboard"} -->
## ID ガバナンス ダッシュボード - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/governance-dashboard
- Summary: この記事では、新しい Identity Governance ダッシュボードを使用する方法について説明します

この記事では、Microsoft Identity Governance ダッシュボードの使用方法に関するガイダンスを提供します。

### ダッシュボードについて

Microsoft Identity Governance ダッシュボードは、テナントで構成されている ID ガバナンスと管理 (IGA) のさまざまな機能に関する使用状況の情報を検出します。 そして、Identity Governance の現在の状態が一目で分かるビューと、アクションを実行できるボタンおよび機能のドキュメントにすばやくアクセスできるリンクを提供します。

### ダッシュボードの利用

Microsoft は Identity Governance の実装が時間のかかる作業であることを理解しており、お客様はこの過程のさまざまな段階にいる可能性があります。

- 作業を始めたばかりの場合は、このダッシュボードを使って IT ランドスケープの複雑さを評価します。 テナント内のユーザーとゲストの数を明らかにします。 テナント内のビジネス アプリと特権ロールを検出し、Microsoft Identity Governance によって提供される機能を確認して、セキュリティとコンプライアンスのニーズに対応する実装計画をまとめます。
- 特定のガバナンス機能を既にデプロイしている場合は、ダッシュボードを使ってガバナンスの自動化の対象範囲を把握し、実装のギャップを見つけます。 たとえば、[エンタイトルメント管理](https://go.microsoft.com/fwlink/?linkid=2210375)を使って既定でのアクセス権の付与は自動化していても、定期的な[アクセス レビュー](https://go.microsoft.com/fwlink/?linkid=2211313)を設定していない可能性があります。 ダッシュボードのアクション呼び出しリンクを使って、ID ガバナンス態勢をさらに改善します。

### ダッシュボードに表示されるデータ

ダッシュボードにアクセスするには、Microsoft Entra 管理センターにログインし、"Identity Governance" の下にある [ダッシュボード] ブレードを選びます。 ダッシュボードのエクスペリエンスは、次のメイン コンポーネントで構成されています。

- **一目でわかるカード**: これらのカードでは、従業員ユーザー、ゲスト ユーザー、特権 ID、アプリケーション アクセス ガバナンスの観点から、テナントで起きていることについての大まかな分析情報が提供されます。 一目でわかるカードのナビゲーション リンクは、Identity Governance のクイック スタート ガイドとチュートリアルを指しています。
- **ID ガバナンスの状態**: このビジュアルでは、従業員、ゲスト、ビジネス アプリ、グループ、特権ロールの数に関する ID ランドスケープが示されます。 そこでは、これらのエンティティのガバナンスを向上させるために構成されている Microsoft Identity Governance のさまざまな機能セットが明確に示されています。 機能が構成されていない場合は、[今すぐ構成] オプションを使って、その機能の構成ランディング ブレードを開くことができます。
- **チュートリアル**: このセクションには、簡単にアクセスできるように ID ガバナンスの一般的なユース ケースのチュートリアルが含まれています。
- **ハイライト**: このセクションの内容を使って、Identity Governance の最新の機能に関する情報を入手し、お客様が Identity Governance を使ってセキュリティとコンプライアンスの態勢を改善する方法を学習します。

注

ダッシュボードの Graph API は、委任されたアクセス許可モデルを使って、ログインしているユーザーのコンテキストで動作します。 完全に正確な情報がダッシュボードに表示されるよう、少なくともグローバル閲覧者ロールを使用することをお勧めします。

### ダッシュボードのエラーのトラブルシューティング

ダッシュボードには、次の 2 種類のエラーが表示される場合があります。

- **サービス エラー**: このエラーは、バックエンド サービス エラーのためにダッシュボードがデータを取得できなかったことを示します。 サービス エラーが間欠的である可能性があります。 ダッシュボードを最新の情報に更新して、問題が自動的に解決されるかどうかを確認してください。 引き続き問題が発生する場合は、Microsoft サポートにお問い合わせください。
- **アクセス許可エラー**: このエラーは、不十分なアクセス許可、またはデータ アクセスやライセンスの問題のために、ダッシュボードがデータを取得できなかったことを示します。 ログインしているユーザーに割り当てられているロールを調べて、テナントに適切なライセンスがあることを確認します。 完全に正確な情報がダッシュボードに表示されるよう、少なくともグローバル閲覧者ロールを割り当てることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/governance-service-limits"} -->
## Microsoft Entra ID ガバナンス サービスの制限事項 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/governance-service-limits
- Summary: この記事では、Microsoft Entra ID ガバナンス の各オファリングにおけるサービスの制限について詳しく説明します

この記事では、Microsoft Entra の一部である Microsoft Entra ID ガバナンス サービスの使用上の既定の制約について説明します。 Microsoft Entra のガバナンス固有ではないサービス制限の一覧については、「[Microsoft Entra のサービス制限事項と制約](https://learn.microsoft.com/ja-jp/entra/identity/users/directory-service-limits-restrictions)」を参照してください。

注

使用が、一覧表示されている既定の制約を超えた場合は、制限を増やすことができます。 既定のクォータを超えるためには、Microsoft サポートに連絡する必要があります。

### エンタイトルメント管理

ヒント

アクセス パッケージには複数のリソース ロールが含まれており、部門、職務、場所、プロジェクト、またはこれらの組み合わせに基づいてモデル化することをお勧めします。

| 機能 | 制限 |
| --- | --- |
| アクセス パッケージ | テナントあたり 20,000 |
| アクセス パッケージの割り当て - アクセス パッケージの割り当ては、特定のユーザーへのアクセス パッケージの割り当てです | テナントあたり 300,000 |
| 特定の自動割り当てポリシーからパッケージの割り当てにアクセスする | 自動割り当てポリシーあたり 15,000 |
| カタログ | テナントあたり 7,500 |
| 接続済み組織 | テナントあたり 2,500 |
| カスタム拡張機能 | テナントあたり 500 |
| 委任されたロールの割り当て | テナントあたり 500,000 |
| 1 つのプリンシパルの委任されたロールの割り当て | プリンシパルあたり 1,000 |
| ポリシー - アクセス パッケージの割り当てポリシーは、ユーザーがアクセス パッケージを要求または割り当てることができるポリシーを指定します | テナントあたり 25,000 |
| "アクセスを要求できるユーザー" 定義の一部として単一のポリシーで参照されている接続済み組織 | ポリシーごとに1,000 |
| "アクセスを要求できるユーザー" 定義の一部として、1 つのポリシーで明示的に参照されているユーザーとグループの数を組み合わせたもの。 | 1 ポリシーあたり500 |
| 要求 (3 か月以内) - アクセス パッケージの割り当て要求は、アクセス パッケージの割り当てを取得、更新、または削除するユーザーによって、またはユーザーに代わって作成されます。 これには、自動割り当てポリシーに対してシステムによって作成された要求が含まれます。 | テナントあたり 200,000 |

### ライフサイクル ワークフロー

| カテゴリ | 制限 |
| --- | --- |
| ワークフローの数 | テナントあたり 100 |
| タスクの数 | ワークフローあたり 25 |
| カスタム タスク拡張機能の数 | テナントあたり 100 |
| triggerAndScopeBasedConditions executionConditions の offsetInDays の範囲 | 180 日 |
| ワークフロー スケジュールのサイクル間隔 (時間) | 1 から 24 時間 |
| オンデマンド選択あたりのユーザー数 | 10 |
| カスタム タスク拡張機能の durationBeforeTimeout の範囲 | 30 分から 3 時間 |
| ワークフローごとの管理スコープ | 5 |

注

API を使用してワークフローを作成または更新する場合、offsetInDays の範囲は -180 から 180 日の間になります。 負の値は timeBasedAttribute の前に発生し、正の値は後で発生します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/guest-lifecycle-policies"} -->
## ライフサイクル ワークフローのゲスト ライフサイクル ポリシー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/guest-lifecycle-policies
- Summary: ライフサイクル ワークフローでゲスト ライフサイクル ポリシーを構成して、外部コラボレーションを管理する方法について説明します。

ライフサイクル ワークフローのゲストのライフサイクル ポリシーを活用することで、大規模な外部コラボレーションを適切に管理できます。 対象となる Microsoft Entra ゲスト ユーザーを定義し、ゲスト ライフサイクル シグナルを評価するルールを構成し、スポンサーまたはゲストに通知し、ポリシー要件を満たさなくなったアカウントを自動的に無効化または削除することができます。

ゲスト ライフサイクル ポリシーを使用すると、個々のワークフローを構築および管理する代わりに、大規模に適用されるビジネス ルールに集中できます。

### 主な利点

- **古いゲスト アクセスを減らす:** 定期的なアクセス レビューと非アクティブ制御は、アクセスが不要になった外部アカウントを削除するのに役立ちます。
- **一貫性のあるガバナンスを適用します。** テナント全体の既定値、属性とグループのスコープ、除外、ポリシーの優先順位により、予測可能な適用が提供されます。
- **ゲストの強制を自動化する:** 「削除」、「無効化」、または「無効化」の後に猶予期間を経て「削除」を行う、のいずれかを選択します。
- **スポンサーのアカウンタビリティの向上:** 適用措置の前にスポンサーに通知します。
- **段階的な導入をサポートする:** 複数のポリシーと対象範囲を使用して、選択した母集団に制御を導入します。
- **運用の可視性を高めます。** 処理状態、スコープ内のユーザー、コンプライアンス状態、およびゲストに適用されるポリシーを確認します。

### 始める前の準備

#### ライセンス要件

ゲスト ライフサイクル ポリシーを構成するには、テナントに次のものが必要です。

- Microsoft Entra ID ガバナンス ライセンス。
- ゲスト アドオン メーターに紐付けられた Azure サブスクリプション。

Important

ゲストのライフサイクル ポリシーでは、ゲスト ユーザーに対して Microsoft Entra ID ガバナンス の月間アクティブ ユーザー (MAU) の課金モデルが適用されます。 課金対象となる操作やライセンス要件については、[ゲストユーザー向けの Microsoft Entra ID ガバナンス ライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users)を参照してください。

#### 役割と権限

ゲスト ライフサイクル ポリシーを管理するには、次のいずれかのロールが必要です。

- ライフサイクル ワークフロー管理者
- グローバル管理者
- グローバル リーダー (読み取り専用)

#### サポートされているゲスト ユーザーとデータ

- ポリシーは、ゲスト アカウントの作成方法や招待方法に関係なく、Microsoft Entra `userType` プロパティが `Guest` に設定されているユーザーに適用されます。
- 作成日スコープでは、ゲスト オブジェクトの `createdDateTime` プロパティが使用され、ファースト パーティ アプリケーションまたはその他の招待ソースを使用して作成されたゲストを含めることができます。
- 属性ベースの規則では、サポートされている標準ユーザー プロパティ、オンプレミス拡張属性 1 ～ 15、ディレクトリ拡張、ゲスト ライフサイクル ポリシーでサポートされるカスタム セキュリティ属性を使用できます。
- グループへの包含と除外には、直接メンバーシップが使用されます。 入れ子になったグループは評価されません。
- アクセス ベースの条件は、アクセス パッケージの割り当てデータに依存します。

#### ポリシーの概念

| 任期 | Description |
| --- | --- |
| **ポリシー** | ゲスト スコープ条件、ポリシー ルール、ポリシー アクション、および通知のセット。 |
| **ルール** | スポンサー構成証明、最近のアクティビティ、アクセス パッケージの割り当て、最小スポンサー数、引き換え状態など、ゲストが満たす必要があることを示すライフサイクルシグナル。 |
| **Scope** | ポリシーが適用されるゲスト対象者 (テナント全体を対象とする補償範囲、作成日、属性、グループ、または除外事項を含む)。 |
| **優先順位** | 複数のポリシーがゲストと一致する場合の競合の解決に使用される優先順位。 |
| **アクション** | ゲストがポリシー要件を満たさない場合に実施される自動適用のアクション。 |

以下の手順では、ゲスト ライフサイクル ポリシーの作成方法、その適用範囲とルールの定義、適用アクションの選択、優先順位の設定について説明します。 広範囲に適用する前に、限定されたゲスト対象者で構成の検証を行ってください。

### ゲスト ライフサイクル ポリシーを作成する

1. ゲストのライフサイクル ポリシーを管理できるロールで、[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**ライフサイクル ポリシー**&gt;**ゲストのライフサイクルポリシー**&gt;の順に選択し、**ポリシーの作成**をクリックします。
3. 一意のポリシー名と、対象となるゲスト層と目的を明示する説明を入力してください。
4. ポリシーの適用範囲とルールを構成します。
5. ポリシー アクションを選択し、該当するルールの修復猶予期間を構成します。
6. 通知の動作を確認します。
7. 他のゲストのライフサイクル ポリシーが存在する場合は、ポリシーの優先順位を設定します。
8. 構成を確認し、ポリシーを作成し、評価と適用の準備ができたら有効化します。

ポリシーを保存すると、Lifecycle Workflows はそのポリシーを定期的に評価し、ポリシーのルールに違反しているゲストを特定して、ポリシーの構成に従って適用サイクルを開始します。

### ポリシーのスコープを定義する

**すべてのゲスト**という広い範囲から設定を始めることも、対象を特定のグループに絞り込んでポリシーを設定することも可能です。 **すべてのゲスト**を選択した場合、招待元にかかわらず、テナント内の既存のゲストユーザーもこのポリシーの対象となります。

スコープ オプションは次のとおりです。

- 既存のゲストを含むすべてのゲスト。
- サポートされている属性に基づいて特定の条件に一致するゲスト。
- 指定したグループの直接メンバーであるゲスト。
- 指定したグループの直接メンバーを除くすべてのゲスト。 複数の除外グループを選択すると、選択したいずれかのグループの直接メンバーが除外されます。

Note

除外は慎重に使用してください。 1 つのポリシーから除外されたゲストは、他のポリシーのスコープと優先順位によっては、引き続き別のポリシーと一致する可能性があります。

### ポリシールールの設定

ポリシーには複数のルールを含めることができます。 ルールによって、ゲストが引き続きコンプライアンスを遵守しているか、それとも措置の対象となるかが決定されます。 ライフサイクル ルールごとに個別の修復猶予期間を構成できます。 これにより、ゲストまたはスポンサーは、猶予期間が切れた別のルールの適用を遅らせることなく、特定の問題を解決する時間が与えられます。 運用環境でポリシーを有効にする前に、テスト環境でルールの組み合わせの動作を確認します。

| ポリシー規則 | デフォルト | 構成範囲 | Purpose |
| --- | --- | --- | --- |
| **スポンサーの構成証明** | 90 日間 | 30～365日 | スポンサーは、ゲストがまだアクセス権を必要としていることを定期的に確認する必要があります。 スポンサーは、My Access の**スポンサー付きゲスト**で証明を完了します。 |
| **アクティビティの要件** | 90 日間 | 30 ～ 730 日 | 構成された期間内にゲストがアクティブである必要があります。 テナントへのサインインなど、サービスが認識するアクティビティは、この要件を満たします。 |
| **アクセス パッケージの割り当ての有効期限** | N/A | 有効または無効にする | ゲストが最後のアクセス パッケージの割り当てを失った後、ゲストの無効化または削除を開始します。 この規則は、エンタイトルメント管理で管理対象としてマークされたユーザーだけでなく、すべてのゲスト ユーザーに適用されます。 詳細については、「 [エンタイトルメント管理で外部ユーザーのライフサイクルを構成する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle)参照してください。 |
| **スポンサーの最小数** | 1 | 1–5 スポンサー | ゲストには、構成された数以上のスポンサーがいる必要があります。 グループ単位のスポンサーは、1 人のスポンサーとしてカウントされます。 |
| **ゲストの引き換え** | 30 日間 | 1 ～ 30 日 | `externalUserState` プロパティが `PendingAcceptance` に設定されている招待されたゲストの削除を開始します。 |

### 適用を設定する

#### ポリシー アクション

ゲストが適用期限までにポリシーを満たさない場合、どのような措置を講じるかを選択します:

- **削除:** ゲスト アカウントを削除します。
- **無効にする:** ゲスト アカウントを無効にします。
- **無効にしてから削除:** すぐにアカウントを無効にし、7 日から 90 日の猶予期間後に自動的に削除されます。 既定値は 30 日です。
- **ルール固有の修復猶予期間:** ライフサイクル ルールごとに個別の猶予期間を構成します。 ある規則の猶予期間は、猶予期間が切れた別のルールの適用を遅らせません。

#### Notifications

ライフサイクル ワークフローでは、強制適用中に最大 3 件の通知を送信できます。 通知イベントは、選択されたポリシー アクションと猶予期間が構成されているかどうかに依存します。

- **アクション前の通知:** ゲストが非準拠になり、猶予期間が構成されると、ライフサイクル ワークフローは適用前にゲストとスポンサーに通知します。
- **無効化の通知:** ライフサイクル ワークフローは、ゲスト アカウントが無効になり、アクセスが取り消されると、直ちにスポンサーに通知します。
- **削除通知:** ライフサイクル ワークフローは、ゲスト アカウントが削除され、アクセスが取り消されると、すぐにスポンサーに通知します。

ライフサイクル ワークフローが目的の受信者を解決できない場合に通知を受信するようにフォールバック受信者を構成できます。

#### 複数のポリシーと優先順位

スコープや設定が異なる複数のゲスト ライフサイクル ポリシーを構成できます。 ポリシーの表示、有効化、無効化、削除、並べ替えを行うことができます。 1つのゲストに複数のポリシーが一致する場合、設定された優先度によってどのポリシーが適用されるかが決まります。

Important

ゲストは、一度に 1 つのポリシーにしか割り当てられません。 ゲストが複数のポリシーと一致する場合は、優先順位が最も高いポリシーが適用されます。 優先順位が低いポリシーは評価されません。

複数のポリシーを有効にする前に、最も具体的なポリシーまたは最も重要なポリシーを優先順位の上位に配置してください。

テナントごとに、最大 20 件のゲスト ライフサイクル ポリシーを設定できます。

### ポリシーを監視して管理する

#### ゲストの posture インサイトを確認する

ライフサイクル ワークフローの概要ページには、ポリシーに準拠していないゲスト、スポンサーのないゲスト、および招待が未終了のゲストの数が表示されます。 これらの分析情報を使用して、ゲスト ユーザー群を評価し、ライフサイクル ガバナンスを適用する機会を特定します。

#### ポリシーの処理とスコープを表示する

各保険契約ごとに、以下の内容を確認できます:

- スコープ内のゲストの数。
- スコープ内のゲストの一覧。
- 各ゲストのコンプライアンス状態 ( **準拠**、 **非準拠**、 **評価なし**など)。
- 選択したゲストに適用されるポリシー。

#### 特権ゲストとブロックされたアクションを確認する

ポリシー レポートでは、ロールの割り当てまたは制限付き管理単位のメンバーシップにより、自動的な無効化または削除が妨げられるゲストを識別します。 Microsoft Entraロールの割り当てにより、ライフサイクル ワークフローがゲストに対してライフサイクル アクションを実行できなくなります。 レポートを確認して、ブロックされている操作を特定し、役割の割り当てまたは制限されている管理ユニットのメンバーシップを解決します。

#### ポリシーのバージョン履歴を表示する

ポリシーの **ポリシーの概要** ページで以前のバージョンを表示して、ポリシー構成が時間の経過とともにどのように変化したかを理解します。

#### ポリシーの削除と復元

削除されたポリシーは論理的に削除され、復元できます。 復元されたポリシーは、以前の状態に関係なく無効になり、優先度が最も低くなります。 再度有効にする前に、その適用範囲、ルール、通知、動作、優先順位を確認してください。

### ゲスト ライフサイクル ポリシーの適用のしくみ

1. **スコープの評価:** ライフサイクル ワークフローは、ポリシーの包含ルールに一致し、その除外に一致しないゲスト ユーザーを識別します。
2. **条件の評価:** ライフサイクル ワークフローは、各ゲストのポリシー 規則を評価して、ゲストが準拠しているか非準拠であるかを判断します。
3. **強制:** ゲストが非準拠の場合、ライフサイクル ワークフローは、そのルールの猶予期間が終了したときに構成されたアクションを実行します。
4. **通知:** ライフサイクル ワークフローは、該当する通知をスポンサーとゲストに送信します。
5. **状態の更新:** ライフサイクル ワークフローは、管理画面のポリシー処理とゲスト コンプライアンス情報を更新します。

ライフサイクル ワークフローは、有効なゲスト ライフサイクル ポリシーを 1 日に 1 回評価します。

### ゲスト ライフサイクル ポリシーの推奨事項

ゲスト ライフサイクル ポリシーをデプロイするときは、次のプラクティスを使用します。

- 限られたゲストの数から始めて、より広範な実装の前にポリシーのスコープと動作を確認します。
- 組織内で、完全削除の前に復旧期間を設ける必要がある場合は、「無効化」を行った後に「削除」を行ってください。
- リマインダーが目的の受信者に届くよう、ゲストにスポンサーが設定されていることを確認します。
- より限定的なポリシーを、より広範なポリシーより上に配置し、優先順位を変更するたびに重複するスコープを確認します。
- ポリシーの変更後は、処理状態、適用エラー、ゲストのコンプライアンス状態を監視してください。
- 除外を文書化し、例外が永続的なアンマネージド アクセスにならないように定期的に確認します。

### Troubleshooting

| 問題点 | 確認すべきこと |
| --- | --- |
| ゲストがスコープ内にない | そのオブジェクトの `userType` が `Guest` に設定されていることを確認してください。 作成日、属性、直接グループのルールを確認します。 明示的なユーザーとグループの除外を確認し、より優先度の高いポリシーを調べます。 |
| ポリシーはまだ開始されていません | ポリシーが有効になっていること、テナントがライセンスとゲストメーターの要件を満たしていること、および「ライフサイクル ワークフロー」の管理スケジュールが実行されるまでの時間が確保されていることを確認してください。 |
| 予期せぬポリシーが適用されました | 該当するすべてのポリシーとその優先順位を確認します。 重複する対象集団への影響を評価した上で、対象となるポリシーをより上位に位置づけてください。 |
| スポンサーにメールが届きませんでした | スポンサーが割り当てられ、使用可能なメール属性があることを確認します。 スポンサーがいない場合は、ゲストがメールを受信できることを確認してください。 配信エラーと追加受信者の設定を確認します。 |
| 復元されたポリシーが動作していない | 復元されたポリシーは無効になり、最低優先順位に設定されます。 ポリシーを確認し、明示的に有効にします。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/how-to-lifecycle-workflow-sync-attributes"} -->
## ライフサイクル ワークフローの属性を同期する方法 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes
- Summary: ライフサイクル ワークフローの属性の概要について説明します。

ワークフローには特定のタスクが含まれており、指定した実行条件に基づいてユーザーに対して自動的に実行できます。 自動ワークフローのスケジュールは、Microsoft Entra ID の employeeHireDate および employeeLeaveDateTime ユーザー属性に基づいてサポートされます。

ライフサイクル ワークフローを最大限に活用するには、ユーザー プロビジョニングを自動化し、関連するスケジュール属性を同期する必要があります。

### スケジュール関連の属性

次の表は、関連するスケジューリング (トリガー) 属性と、サポートされている同期の方法を示しています。

| 属性 | タイプ | HR インバウンド プロビジョニングでのサポート | Microsoft Entra Connect クラウド同期でのサポート | Microsoft Entra Connect 同期でのサポート |
| --- | --- | --- | --- | --- |
| 従業員採用日 | DateTimeOffset (日付と時刻のオフセット) | はい | はい | はい |
| 従業員退勤日時 | DateTimeOffset (日付と時刻のオフセット) | はい | はい | はい |

メモ

クラウド専用ユーザーに対して employeeLeaveDateTime を手動で設定するには、特別なアクセス許可が必要です。 詳細については、「[ユーザーの employeeLeaveDateTime プロパティを構成する」](https://learn.microsoft.com/ja-jp/graph/tutorial-lifecycle-workflows-set-employeeleavedatetime)を参照してください。

このドキュメントでは、オンプレミスの Microsoft Entra Connect クラウド同期または Microsoft Entra Connect からの必要な属性の同期を設定する方法について説明します。

メモ

Active Directory には、EmployeeHireDate または EmployeeLeaveDateTime に対応する属性はありません。 オンプレミスの AD から同期する場合は、AD で使用できる属性を確認する必要があります。 この属性は、文字列である必要があります。

### EmployeeHireDate と EmployeeLeaveDateTime の書式設定について

EmployeeHireDate と EmployeeLeaveDateTime には、特定の方法で書式設定する必要がある日付と時刻が含まれます。 つまり、式を使って、ソース属性の値を EmployeeHireDate または EmployeeLeaveDateTime が受け入れる書式に変換する必要がある場合があります。 次の表では、想定される書式の概要を示し、値の変換方法に関する式の例を示します。

| シナリオ | 式/書式 | ターゲット | 詳細情報 |
| --- | --- | --- | --- |
| Workday から Active Directory へのユーザー プロビジョニング | FormatDateTime([StatusHireDate], ,"yyyy-MM-ddzzz", "yyyyMMddHHmmss.fZ") | オンプレミスの AD の文字列属性 | [Workday の属性マッピング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#below-are-some-example-attribute-mappings-between-workday-and-active-directory-with-some-common-expressions) |
| Active Directory ユーザー プロビジョニングに対する SuccessFactors | FormatDateTime([終了日付], ,"M/d/yyyy hh:mm:ss tt","yyyyMMddHHmmss.fZ") | オンプレミスの AD の文字列属性 | [SAP 成功要因の属性マッピング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial) |
| Active Directory へのカスタム インポート | "yyyyMMddHHmmss.fZ" の形式である必要があります | オンプレミスの AD の文字列属性 | [他のレコード システムの属性マッピング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-configure-app) |
| Microsoft Graph ユーザー API | "YYYY-MM-DDThh:mm:ssZ" の形式である必要があります | 従業員採用日と従業員退職日時 |  |
| Workday からの Microsoft Entra へのユーザー プロビジョニング | 直接マッピングを使用できます。 式は必要ありませんが、EmployeeHireDate と EmployeeLeaveDateTime の時刻部分を調整するために使用できます | 従業員採用日と従業員退職日時 |  |
| SuccessFactors から Microsoft Entra へのユーザー プロビジョニング | 直接マッピングを使用できます。 式は必要ありませんが、EmployeeHireDate と EmployeeLeaveDateTime の時刻部分を調整するために使用できます | 従業員採用日と従業員退職日時 |  |

式の詳細については、 [Microsoft Entra ID での属性マッピングの式の記述に関するリファレンス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/functions-for-customizing-application-data)を参照してください。

表の式の例では、SAP には endDate を、Workday には StatusHireDate を使用しています。 ただし、異なる属性を使うこともできます。

たとえば、StatusHireDate の代わりに StatusContinuousFirstDayOfWork を Workday に使用できます。 その場合、式は次のようになります。

`FormatDateTime([StatusContinuousFirstDayOfWork], , "yyyy-MM-ddzzz", "yyyyMMddHHmmss.fZ")`

次の表では、推奨される属性とそのシナリオの推奨事項の一覧を示します。

| HR 属性 | HR システム | シナリオ | Microsoft Entra 属性 |
| --- | --- | --- | --- |
| ステータス採用日 | Workday | 就職者 | 従業員採用日 |
| 業務開始継続初日状態 | Workday | 就職者 | 従業員採用日 |
| 労働力参入日付 | Workday | 就職者 | 従業員採用日 |
| ステータス元の採用日 | Workday | 就職者 | 従業員採用日 |
| 雇用終了日ステータス | Workday | 退職者 | 従業員休暇日時 |
| 状態-退職日 | Workday | 退職者 | 従業員休暇日時 |
| ステータス退職日 | Workday | 退職者 | 従業員休暇日時 |
| ステータス終了日 | Workday | 退職者 | 従業員休暇日時 |
| 開始日 | SAP SF | 就職者 | 従業員採用日 |
| 最初に働いた日 | SAP SF | 就職者 | 従業員採用日 |
| 最終勤務日 | SAP SF | 退職者 | 従業員休暇日時 |
| 終了日 | SAP SF | 退職者 | 従業員休暇日時 |

その他の属性については、 [Workday 属性リファレンス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/workday-attribute-reference) と [SAP SuccessFactors 属性リファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/sap-successfactors-attribute-reference)。

### 時刻の重要性

スケジュールされたワークフローのタイミング精度を確保するには、次の点を考慮することが重要です。

- 属性の時間部分は、それに応じて設定する必要があります。 たとえば、 `employeeHireDate` は午前 1 時や午前 5 時などの時刻を、 `employeeLeaveDateTime` は午後 9 時や午後 11 時などの 1 日の終わりに時刻を持つ必要があります。
- ワークフローは、属性で指定された時間より前に実行されません。ただし、 [テナント スケジュール (既定では 3h)](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-schedule) はワークフローの実行を遅らせる可能性があります。 たとえば、 `employeeHireDate` を午前 8 時に設定しても、テナント スケジュールが午前 9 時まで実行されない場合、ワークフローはそれまで処理されません。 新入社員が午前 8 時に開始する場合は、時間を (開始時刻 - テナント スケジュール) に設定して、従業員が到着する前に実行されるようにします。
- 一時アクセス パス (TAP) を使用している場合は、最大有効期間を 24 時間に設定することをお勧めします。 これを行うと、別のタイムゾーンにいる可能性のある従業員に送信された後に TAP の有効期限が切れていないことを確認できます。 詳細については、「 [パスワードレス認証方法を登録するように Microsoft Entra ID で一時アクセス パスを構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#enable-the-temporary-access-pass-policy)」を参照してください。
- データをインポートするときは、正確なタイミングにするためにユーザーが調整できるよう、ソースからタイム ゾーン情報が提供されるかどうか、およびその方法を、理解しておく必要があります。

### Microsoft Entra Connect クラウド同期で EmployeeHireDate 用のカスタム同期ルールを作成する

次の手順では、クラウド同期を使用して同期規則を作成する手順について説明します。

1. Microsoft Entra 管理センターで、 **ハイブリッド管理**&gt;**Microsoft Entra Connect** に移動します。
2. [ **Microsoft Entra Connect クラウド同期の管理**] を選択します。
3. [ **構成]** で、構成を選択します。
4. **「マッピングを編集する」をクリック**を選択します。 このリンクをクリックすると、[ **属性マッピング** ] 画面が開きます。
5. [ **属性の追加] を選択します**。
6. 次の情報を入力します。
    - マッピングの種類: 直接
    - ソース属性: msDS-cloudExtensionAttribute1
    - 既定値: 空白のまま
    - ターゲット属性: employeeHireDate
    - このマッピングを適用する: [Image: クラウド属性マッピングの常にスクリーンショット。]
7. [ **適用]** を選択します。
8. **[属性マッピング**] 画面に戻ると、新しい属性マッピングが表示されます。
9. [ **スキーマの保存] を選択します**。

属性の詳細については、「 [Microsoft Entra Connect クラウド同期の属性マッピング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-attribute-mapping)」を参照してください。

### Microsoft Entra Connect で EmployeeHireDate 用のカスタム同期ルールを作成する方法

次の例では、Active Directory の属性を Microsoft Entra ID の employeeHireDate 属性に同期するカスタム同期ルールを設定する手順について説明します。

1. 管理者として PowerShell ウィンドウを開き、`Set-ADSyncScheduler -SyncCycleEnabled $false` を実行してスケジューラを無効にします。
2. Start\Microsoft Entra Connect\ に移動し、同期ルール エディターを開きます
3. 上部の方向が **[受信]** に設定されていることを確認します。
4. [ **ルールの追加] を選択します。**
5. [ **受信同期規則の作成** ] 画面で、次の情報を入力し、[ **次へ**] を選択します。
    - 名前: In from AD - EmployeeHireDate
    - 接続先システム: contoso.com
    - 接続先システム オブジェクトの種類: user
    - メタバース オブジェクトの種類: person
    - 優先順位: 20 [Image: 受信同期規則の作成の基本のスクリーンショット。]
6. **スコープ フィルター**画面で、[**次へ**] を選択します。
7. [ **参加ルール** ] 画面で、[ **次へ**] を選択します。
8. **変換**画面の**変換を追加**で、次の情報を入力します。
    - FlowType: 直接
    - ターゲット属性: employeeHireDate
    - ソース: msDS-cloudExtensionAttribute1 [Image: 受信同期規則変換の作成のスクリーンショット。]
9. **追加**を選択します。
10. 同期規則エディターで、上部の方向が **[送信**] に設定されていることを確認します。
11. [ **ルールの追加] を選択します。**
12. [ **送信同期規則の作成** ] 画面で、次の情報を入力し、[ **次へ**] を選択します。
    - 名前: Out to Microsoft Entra ID - EmployeeHireDate
    - 接続先システム: &lt;&gt;
    - 接続先システム オブジェクトの種類: user
    - メタバース オブジェクトの種類: person
    - 優先順位: 21
13. **スコープ フィルター**画面で、[**次へ**] を選択します。
14. [ **参加ルール** ] 画面で、[ **次へ**] を選択します。
15. **変換**画面の**変換を追加**で、次の情報を入力します。
    - FlowType: 直接
    - ターゲット属性: employeeHireDate
    - ソース: employeeHireDate [Image: 送信同期規則変換作成のスクリーンショット。]
16. **追加**を選択します。
17. 同期規則エディターを閉じます。
18. `Set-ADSyncScheduler -SyncCycleEnabled $true` を実行して、再度スケジューラを有効にします。

メモ

- **msDS-cloudExtensionAttribute1** はソースの例です。
- **[Microsoft Entra Connect 2.0.3.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#functional-changes-10) 以降では、`employeeHireDate`は既定の "Out to Microsoft Entra ID" ルールに追加されるため、手順 10 から 16 は必要ありません。**
- **[Microsoft Entra Connect 2.1.19.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#functional-changes-1) 以降では、`employeeLeaveDateTime`は既定の "Out to Microsoft Entra ID" ルールに追加されるため、手順 10 から 16 は必要ありません。**

詳細については、「 [同期規則をカスタマイズする方法](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-create-custom-sync-rule) 」および [「既定の構成に変更を加える」を](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-change-the-configuration)参照してください。

### プロビジョニング アプリケーションで属性マッピングを編集する

プロビジョニング アプリケーションを設定したら、その属性マッピングを編集できます。 アプリが作成されたら、HRM と Active Directory の間の既定のマッピングの一覧が表示されます。 そこから、既存のマッピングを編集するか、新しいマッピングを追加できます。

このマッピングを更新するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)としてサインインします。
2. **Entra ID**&gt;**Enterprise アプリ**を開きます。
3. プロビジョニングされたアプリケーションを開きます。
4. [ **プロビジョニング**] を選択し、[ **属性マッピングの編集]** を選択します。
5. [ **詳細オプションの表示**] を選択し、[ **オンプレミス Active Directory の属性リストの編集**] を選択します。 [Image: オンプレミス属性の編集のスクリーンショット。]
6. ソース属性または型文字列として作成された属性を追加し、必須のチェック ボックスをオンにします。 [Image: ソース API リストのスクリーンショット。]

    メモ

    追加されるソース属性の数と名前は、Active Directory から同期する属性によって異なります。
7. [保存] を選択します。
8. そこから、追加された Active Directory 属性に HRM 属性をマップする必要があります。 これを行うには、式を使用して新しいマッピングを追加します。
9. 式は、 [Understanding EmployeeHireDate と EmployeeLeaveDateTime 書式設定セクションにある書式設定と](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes#understanding-employeehiredate-and-employeeleavedatetime-formatting) 一致する必要があります。 [Image: 属性形式の設定のスクリーンショット。]
10. **[OK] を選択**.

### Microsoft Entra ID でこれらの属性値を確認する方法

Microsoft Entra ID のユーザー オブジェクトでこれらのプロパティに設定されている値を確認するには、 [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation?view=graph-powershell-1.0&preserve-view=true) を使用できます。 次に例を示します。

```PowerShell
# Import Module
Import-Module Microsoft.Graph.Users

# Define the necessary scopes
$Scopes =@("User.Read.All", "User-LifeCycleInfo.Read.All")

# Connect using the scopes defined and select the Beta API Version
Connect-MgGraph -Scopes $Scopes

# Query a user, using its user ID, and return the desired properties
$user = Get-MgUser -UserID "00aa00aa-bb11-cc22-dd33-44ee44ee44ee" -Property EmployeeLeaveDateTime
$User.EmployeeLeaveDateTime

```

[Image: 結果のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/how-to-lifecycle-workflow-unsponsored-guest-removal"} -->
## ライフサイクル ワークフローを使用して応答していないゲストを管理する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-unsponsored-guest-removal
- Summary: ライフサイクル ワークフローを使用して、組織内の応答されていないゲストの削除を管理する方法について説明します。

スポンサー未割り当てのゲスト (有効なスポンサーが割り当てられていないゲスト ユーザー) は、組織におけるセキュリティとコンプライアンスのリスクとなります。 ライフサイクル ワークフローは、応答していないゲストの管理と削除を自動化するのに役立ちます。 Microsoft Entra ID ガバナンス には、スポンサーのないゲストの検出と管理を自動化する、組み込みの **スポンサーのないゲストのクリーンアップ (プレビュー)** ワークフロー テンプレートが含まれています。

この記事では、応答しない **ゲスト クリーンアップ (プレビュー)** ワークフロー テンプレートを使用して、応答していないゲストを管理する手順について説明します。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

Important

この機能は、ゲスト課金モデルの対象となります。 詳細については、[ゲスト ユーザーのMicrosoft Entra ID ガバナンスライセンスに関するページを](https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users)参照してください。

### Microsoft Entra 管理センターを使用して、スポンサー未設定のゲストを管理する

応答していないゲストを管理するためのワークフローを作成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. ワークフロー画面で、[ **新しいワークフローの作成**] を選択します。
4. テンプレートの選択画面で、**スポンサーのないゲストのクリーンアップ (プレビュー)** ワークフロー テンプレートを見つけて選択します。

    Note

    このテンプレートは、特に離職者ワークフロー用に設計されています。
5. ワークフローの基本的な詳細を入力します。

    - **表示名**: ワークフローのわかりやすい名前
    - **説明**: ワークフローの目的に関する情報
6. ワークフローの実行条件を構成します。 トリガーの種類はテンプレートによって **ゲスト スポンサーの状態 (プレビュー)** に設定され、変更することはできません。

    [Image: ゲスト スポンサー ステータス トリガーの種類とスポンサーの数が 0 に設定されているトリガーの詳細セクションを示すスクリーンショット。]

    Note

    **[スポンサーの数]** 条件は **0 に**設定されており、現在構成できません。 このワークフローは、スポンサーが割り当てられていないユーザーを対象とします。
7. 組織の要件に基づいてワークフロー タスクを構成します。
8. [ **確認と作成** ] を選択してワークフローを最終処理し、有効にします。

### 応答しないゲストの削除に関する電子メール通知を追加する (省略可能)

**スポンサー未設定のゲストのクリーンアップ (プレビュー)** テンプレートには、既定で **ユーザー アカウントの削除** タスクが含まれています。 必要に応じて、 **応答していないゲストの削除 (プレビュー) に関する電子メールの送信** タスクを追加して、応答していないゲストが組織から削除されたときに、指定された受信者に通知することができます。

Note

受信者のオプション、電子メールのカスタマイズ、動的属性など、電子メール タスクの追加と構成の詳細については、「 [ライフサイクル ワークフローのタスクと定義 - 応答されていないゲストの削除 (プレビュー) に関する電子メールの送信」](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-about-unsponsored-guest-removal-preview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/how-to-lifecycle-workflow-update-user-attributes"} -->
## ライフサイクル ワークフローを使用してユーザー属性を更新する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-update-user-attributes
- Summary: ライフサイクル ワークフローの [ユーザー属性の更新] タスクを使用してユーザー属性を更新する方法について説明します。

ライフサイクル ワークフローを使用すると、joiner、mover、leaver のシナリオの一部として、ユーザー属性の更新を自動化できます。 [ **ユーザー属性の更新** ] タスクを使用すると、部門の変更や退職などのライフサイクル イベントが発生したときに、組織内のユーザーの属性値を設定またはクリアできます。

この記事では、Microsoft Entra 管理センターとMicrosoft Graphを使用して、ユーザー属性の更新タスクを使用してワークフローを構成する手順について説明します。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### サポートされている属性

ユーザー属性の更新タスクでは、次の属性の種類がサポートされています。

- クラウド管理ユーザーの組み込みユーザー属性 ( `department`、 `jobTitle`、 `employeeLeaveDateTime`など)
- クラウド管理ユーザーのオンプレミス拡張属性 (たとえば、`extensionAttribute1` から `extensionAttribute15` まで)
- クラウド管理ユーザーとオンプレミス AD から同期されたユーザーのディレクトリ拡張属性

Note

このタスクでは、カスタム セキュリティ属性はサポートされていません。

Note

datetime 属性の場合は、特定の日付を指定することも、 `system.now`を使用することもできます。 `system.now`に設定すると、属性はタスクが処理される日付に設定されます。

### Limitations

このタスクを構成する前に、次の制限事項に注意してください。

- タスク インスタンスごとに**最大 10 個の属性**を更新できます。
- **オンプレミス AD から同期されたユーザー**の場合、このタスクは**ディレクトリ拡張機能の属性のみをサポートします**。

### Microsoft Entra 管理センターを使用してユーザー属性の更新タスクを構成する

Microsoft Entra 管理センターを使用してワークフローにユーザー属性の更新タスクを追加するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 既存のワークフローを選択するか、タスクを追加する新しいワークフローを作成します。
4. ワークフローの画面で、**[タスク]** を選びます。
5. [ **タスクの追加]** を選択し、使用可能なタスクの一覧から [ **ユーザー属性の更新** ] を選択します。

    [Image: [ユーザー属性の更新 (プレビュー)] が選択されている [タスクの選択] パネルを示すスクリーンショット。]
6. 属性の更新を構成します。

    - 更新またはクリアする属性を選択します。
    - 各属性に新しい値を指定するか、値を空のままにして属性をクリアします。

    [Image: [ユーザー属性の更新] タスクの属性構成パネルを示すスクリーンショット。]
7. **[保存] を**選択して、タスクをワークフローに追加します。

Note

1 つのタスク インスタンス内で最大 10 個の属性更新を構成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/how-to-onboard-users-with-identity-verification"} -->
## ID 検証を使用してユーザーをオンボードする (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification
- Summary: ID 検証オンボード ワークフローを構成し、インラインまたは TAP 登録パスを選択し、デバイスとゲスト アカウントの制約を確認します。

Microsoft Entra ID ガバナンスのライフサイクル ワークフローを使用して、オンボード前に ID 検証を開始し、ユーザーの利用開始時に資格情報の登録を構成します。 このガイドでは、事前採用と新規採用の ID 検証テンプレート、インライン パスキー登録、推奨される条件付きアクセス保護を使用した一時アクセス パス (TAP) の代替方法について説明します。

ID 検証とパスキー登録のチュートリアルでは、例として従業員のオンボードを使用します。 プレビュー期間中、招待ユーザーや外部ゲストユーザー、フェデレーション経由で認証を行うユーザーは、これらの本人確認済みオンボーディング プロセスではサポートされていません。 既存のTAPベースのゲストアクセスは、これらの利用フローとは別個のものです。

作業を開始する前に、前提条件に記載されているロール、ポリシー、パイロット アカウントの設定を確認してください。

### Prerequisites

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

- ワークフローを作成および管理するには、少なくとも [ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator) ロールが必要です。
- 目的が`onboarding`またはに設定された`all`と、検証フローに必要なプロバイダー構成。
- 各ユーザーがアクセスできる電子メール アドレスを含む `otherMails` 属性が設定されたパイロット ユーザー アカウント。 従業員の例では、 `employeeHireDate` とルールベースのワークフロー スコープも使用します。
- パイロット ユーザーのデバイスにインストールされた、Android 用 Microsoft Authenticator バージョン 6.2610.7075 以降、または iOS 用バージョン 6.8.58 以降。
- パイロット ユーザー用に構成された [パスキー プロファイル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2) 。 登録方法を選択する前に、**認証の適用**設定を確認してください。
- マネージャー確認状態メールの場合は、マネージャーの関連付けが設定されていることと、マネージャー用のメールボックスがあること。
- TAP 代替の場合、有効な [TAP 認証方法ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#enable-the-temporary-access-pass-policy)、スコープ内の対象ユーザー、[TAP タスクの前提条件](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager)が必要です。 TAP を作成しても、そのアカウントがそれを使用できるようになるわけではありません。
- 推奨される条件付きアクセス登録ポリシーを構成する場合は、少なくとも [条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator) ロールが必要です。
- 推奨される条件付きアクセス保護付き登録については、新規採用パイロット グループを対象とした本人確認プロファイルを使用します。 複数のプロファイルが適用される場合は、プロファイルの優先度を確認します。 その登録フローをテストする前に、[本人確認と FaceCheck の設定](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile#prerequisites)を完了させてください。
- ID 検証の状態と履歴の確認については、テナント全体の **Collect identity verification history** が有効になっていることを確認します。 ID 検証プロファイルを作成すると、自動的に収集が有効になります。 [ID 検証収集の前提条件を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#prerequisites)参照してください。

オンボーディングをテストする前に、[「オンボーディングと回復ポリシーの構成」](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#configure-an-onboarding-and-recovery-policy)を確認してください。 **アカウントのオンボードと復旧**を組み合わせたユーザー操作により、両方のブートストラップ ジャーニーが保護されます。 これは、このガイドの TAP 代替に使用される **セキュリティ情報の登録** ポリシーとは別です。

条件付きアクセスポリシーの所有者と、[グローバルなオンボードと復旧](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#enable-the-global-onboarding-and-recovery-exclusion-preview)の除外事項について確認してください。 このテナント全体の設定により、**すべてのリソース** ポリシーからのユーザー操作の集計が除外されます。 ユーザー アクションを対象とするポリシーは引き続き適用され、通常のアプリケーション アクセスは引き続きリソース アクセス ポリシーの対象となります。 オンボーディングを保護するための代替として除外を使用するのではなく、目的のユーザー アクション ポリシーを構成してテストします。

### ユーザーの利用資格の確認

ユーザーを ID 検証ワークフローに組み込む前に、そのユーザーが[高い信頼性の要件](https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance#user-eligibility)を満たしていることを確認してください。 招待されたゲスト ユーザーまたは外部ゲスト ユーザー (B2B コラボレーション ゲストを含む)、およびフェデレーションによる認証を行うユーザーは、プレビュー期間中はサポートされません。

ライフサイクル ワークフローは、他のワークフローにおける[メンバー アカウントおよびゲスト アカウント](https://learn.microsoft.com/ja-jp/entra/id-governance/workflows-faqs#can-i-create-custom-workflows-for-guests)に対応しています。 そのサポートは、本ガイドに記載されている ID 検証手続きの要件を満たすことを保証するものではありません。 メール配信設定として **User** と **otherMails** を選択しても、アカウントまたは TAP の利用資格は変わりません。

これらの本人確認済みフロー以外の、既存の TAP ベースのゲストアクセスの場合:

1. ゲスト アカウントが内部アカウントか外部アカウントかを決定します。 アカウントの種類の違いについては、 [B2B ゲスト ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)に関する説明を参照してください。
2. [TAP のゲストアクセス要件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#guest-access)を確認してください。

    | アカウントの種類 | TAP 境界 |
    | --- | --- |
    | **内部ゲスト** | 内部ゲストは、認証方法ポリシーに従って TAP を発行できます。 ライフサイクル ワークフロー TAP タスクを使用する場合は、そのタスクの前提条件も適用されます。 |
    | **外部ゲスト** | リソース テナントの外部ゲスト アカウントに TAP を発行することはできません。 ユーザーのホーム テナントによって発行された TAP は、文書化されたホーム テナントとテナント間の信頼条件の下でのサインインをサポートできます。 これは、このガイドで説明されているリソース テナント TAP タスクではありません。 |
3. 対象となる内部ゲストに対して、既存の [TAP セットアップとサインインのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を使用します。 従業員のパスキー登録チュートリアルをゲスト アカウントに適用しないでください。 [Passkey (FIDO2) の登録は、内部および外部のゲストユーザーではサポートされておらず](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#guest-users)、現在のプレビュー版でも例外は追加されていません。

スタンドアロン TAP ガイダンスは、高保証ゲストまたはフェデレーション制限の回避策ではありません。

### 1 日目の登録パスを選択する

新規採用ワークフローを作成する前に、登録パスを選択します。 「0 日目」とは、採用前の確認段階を指し、「1 日目」とは、ユーザーが業務を開始する際の資格情報の登録を指します。 これらのパスキー登録パスは、ゲスト アカウントには適用されません。

1. ユーザーのデバイス コンテキストと適用可能なパスキー プロファイルを確認します。
2. 構成に一致するパスを選択します。

    | Configuration | 登録パス |
    | --- | --- |
    | **インライン登録をサポートする構成** | **認証済み ID の提示用認証方法の選択 (プレビュー)**を使用して、FaceCheck で認証済み ID を提示し、インライン パス キーの登録を完了してください。 |
    | **[構成証明の強制] が有効になっている iOS** | プレゼンテーション タスクを介したインライン パスキー登録はサポートされていません。 TAP の代替手段を使用します。 登録向けの条件付きアクセス保護をお勧めします。 |
    | **Android 仕事用プロファイルパスキーの登録** | インライン タスクは、仕事用プロファイルにパスキーを登録しません。 必要な業務プロファイルのコンテキストで、TAP の代替手段を使用します。 登録向けの条件付きアクセス保護をお勧めします。 |
    | **既存の強力な認証方法を持つユーザー** | オンボード フローでは、インライン登録ではなく、標準の My Sign-ins 登録エクスペリエンスにリダイレクトされます。 インライン エクスペリエンスを強制するために、既存の認証方法を削除しないでください。 |
3. TAP の代替案については、TAP タスクの適格性を別途確認してください。 既存のタスクドキュメントには、他の認証方法、以前のサインイン、Microsoft Entraロールの割り当てに関する制限事項が記載されています。TAP は、これらの制限に対する一般的な回避策ではありません。

Android では、ユーザーは個人プロファイルのMicrosoft Authenticatorで検証済み ID を受け取ります。 インライン プレゼンテーション タスクでは、その検証済み ID と FaceCheck が使用され、仕事用プロファイルではなく個人用プロファイルにパスキーが登録されます。 この制限は、ID 検証またはすべての Android オンボード フローがサポートされていないことを意味するわけではありません。

TAP を使用しても、パスキー ポリシーの要件はバイパスされません。 必要な認証ポリシーを維持し、その要件を満たす登録方法を採用してください。

以下の図は、従業員の体験とその保証成果をまとめたものです。 TAP を使用する場合、条件付きアクセス保護は推奨されていますが、必須ではありません。 TAP パスで、推奨される CA で保護された検証とパスキーの登録を完了すると、TAP だけでは確立されない検証済みのユーザー状態、検証イベント、および高保証パスキーが確立されます。

[!\[インライン パスと TAP パスのユーザー ID 検証とパスキー認証情報保証スタンプを示す従業員のオンボーディングの図。\](media/how-to-onboard-users-with-identity-verification/employee-identity-verification-diagram.png)
 すべてのルートは、管理者がユーザーの ID 検証の状態とイベント、および登録済みのパスキーの資格情報の保証と証明を確認することで終了します。 ライフサイクル ワークフローでは、明示的に選択されたプロファイルが使用されます。 条件付きアクセスは、グループ メンバーシップとプロファイルの優先順位を使用してユーザーのプロファイルを特定します。 すべてのパスは、デバイス、アカウント、および passkey-policy の適格性の対象のままです。 ゲスト TAP アクセスは、個別のガイダンスに従います。](media/how-to-onboard-users-with-identity-verification/employee-identity-verification-diagram.png#lightbox)

### 雇用前の本人確認を設定する

従業員の例について、採用前のワークフローを構成します。 この確認段階は、いずれかの「第 1 日」の登録経路を利用する前に実施されます。

Important

現在のリリースでは、 `otherMails` は、2 つの ID 検証リンク タスクでサポートされ、推奨される受信者の電子メール プロパティのみです。 他のカスタム拡張機能属性はピッカーに表示できますが、それらに対する電子メール ワンタイム パスコード (OTP) 保護はサポートされていません。 このリンク保護ステートメントでは、TAP 電子メールの OTP 保護は確立されません。

1. 少なくともライフサイクル ワークフロー管理者として[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**ワークフローの作成**に移動します。
3. [**事前雇用 ID 検証の開始 (プレビュー)**] を選択します。
4. [ **基本**] で、ワークフローの詳細を入力し、[**トリガーの種類**] を確認します。 テンプレートの既定のタイミングは、 `employeeHireDate`の 7 日前です。カスタマイズ オプションについては、「 [ライフサイクル ワークフロー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates) 」を参照してください。
5. **スコープの構成**で、対象ユーザー向けのルールを定義します。 スクリーンショットに示されている部門の値は例であり、必要なスコープ設定ではありません。
6. [ **ID 検証プロファイルの選択**] で、 **検証済み ID プロファイル**からプロファイルを選択します。 その目的は、 `all` または `onboarding`である必要があります。

    [Image: [検証済み ID プロファイル] ドロップダウンとプロファイルを作成するためのリンクを含む ID 検証プロファイルの選択ページのスクリーンショット。]
7. **タスクのレビュー**については、**本人確認用の検証プロファイルを選択する (プレビュー)**と**マネージャーへの確認状態のメールを送信する (プレビュー)**を参照してください。
8. ID 確認タスクを開きます。 **受信者**を**ユーザー**に設定し、**受信者のメールアドレス**プロパティを **otherMails** に設定します。 作業ウィンドウではなく、ワークフロー レベルで検証プロファイルを選択または変更します。
9. ワークフローを確認し、パイロット版については「スケジュール設定」チェックボックスをオフにして作成してください。 完全なウィザード手順については、「[ライフサイクル ワークフローの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow#create-a-lifecycle-workflow-by-using-a-template-in-the-microsoft-entra-admin-center)」を参照してください。

ユーザーは、`otherMails` アドレスに送信された招待を開き、電子メール OTP チェックを完了して検証リンクにアクセスし、構成された検証体験を完了して、Microsoft Authenticatorで検証済み ID を受信します。

### 新入社員のオンライン登録の構成

このパスは、デバイス、アカウント、およびパスキー プロファイルでインライン登録がサポートされている場合にのみ使用します。

1. **本人確認を伴う新入社員のオンボーディング (プレビュー)** からワークフローを作成します。
2. ワークフローの詳細と対象範囲を設定します。 テンプレートは既定で `employeeHireDate` 上で実行されます。[ライフサイクル ワークフロー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)を参照してください。
3. [ **ID 検証プロファイルの選択**] で、オンボード検証体験に使用するプロファイルを選択します。
4. **タスクの確認** で、既定のタスク順序を確認します。**[ユーザー アカウントの有効化]**、**[Verified ID プレゼンテーションの検証を選択する (プレビュー)]**、および **[マネージャーの検証状態メールの送信 (プレビュー)]**。
5. **［検証済み ID の提示の検証方法を選択する (プレビュー)］**を開きます。 **受信者**を**ユーザー**に設定し、**受信者のメールアドレス**プロパティを **otherMails** に設定します。
6. パイロット用に、スケジュール チェック ボックスをオフにしてワークフローを確認および作成します。

ユーザーは、保護されたプレゼンテーション リンクを開き、FaceCheck で検証済み ID を提示し、インライン パスキー登録エクスペリエンスに従います。 iOS 構成証明または Android 仕事用プロファイルの制約の場合は、代わりに次の代替手段を使用してください。

インライン フローが正常に完了すると、Microsoft Entra IDはユーザーの ID 検証属性を`verified`としてスタンプし、ID 検証イベントを記録します。 新しいパスキーは、ID が確認された出所と、**高い**資格情報を備えています。 登録後に 3 つの結果すべてを確認してください。ユーザー レベルのステータスとイベントは、資格情報レベルの保証とは別個のものとなります。 共通の定義については、[本人確認の状態と履歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#identity-verification-status-and-history)と[資格情報の保証分類](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-assurance-classification-preview)を参照してください。

### 本人確認で保護された登録を使用して TAP を構成する

従業員のチュートリアルでは、代替パスを必要とする対象アカウントの 1 日目のインライン プレゼンテーション タスクではなく、既存の TAP タスクを使用します。 採用前の ID 検証ワークフローを保持します。 これは、ゲスト TAP アクセス フローではなく、パスキー登録の代替手段です。

推奨される TAP オンボード構成では、セキュリティ情報の登録を保護するために **ID 検証を必須にする** 条件付きアクセス ポリシーが使用されます。 TAP を使用するために、このポリシーは必須ではありません。 ただし、TAP の発行やサインインだけでは、ユーザーの本人確認ステータスにスタンプが押されるわけでも、新しいパスキーの高保証の資格情報スタンプが確立されるわけでもありません。

#### セキュリティ情報の登録に ID 検証を要求する

推奨される保護を構成するには、パイロット ユーザーの TAP を送信する前に、このポリシーを作成します。 このポリシーは、TAP を発行または電子メールで送信するための前提条件ではありません。

条件付きアクセスでは、ポリシーで ID 検証プロファイルを選択するように求められることはありません。 グループ メンバーシップとプロファイルの優先度に基づいて、ユーザーの対象プロファイルが選択されます。 この選択は、ライフサイクル ワークフロー ウィザードで明示的に選択されたプロファイルとは別です。

1. Microsoft Entra 管理センターに、少なくとも条件付きアクセス管理者としてサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt;**Policies** に移動し、パイロット ユーザーのポリシーを作成します。 組織で承認された緊急アクセスの除外を保持します。
3. [ **ターゲット リソース**] で、[ **ユーザー アクション** ] と **[セキュリティ情報の登録]** を選択します。
4. [ **付与**] で、[ **本人確認が必要**] を選択します。 このポリシーが構成されている場合、登録には FaceCheck によるユーザーの本人確認済み ID の提示が必要となります。 許可コントロールを組み合わせる場合は、本人確認なしで登録を許可する代替手段を提供しないでください。
5. 登録フローをテストする前に、パイロットにポリシーを適用します。 レポート専用ポリシーでは、ID 検証を強制しません。

登録時のユーザー アクションとポリシー構造については、[条件付きアクセスによるセキュリティ情報登録の保護](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-security-info-registration)を参照してください。 この記事の既存の例は、ここで説明する ID 検証ポリシーではありません。

#### Day 1 TAP タスクを構成する

事前雇用確認ステージではなく、登録タスクを変更します。

1. 新規採用ワークフローの**タスクのレビュー**において、この代替経路の**認証済み ID の提示用認証方法の選択 (プレビュー)** を削除します。
2. 既存の [一時アクセス パスを生成してユーザーのマネージャーにメールで送信](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager) タスクを追加します。 その設定ペインには、**Generate TAP and Send Email** を表示できます。カタログ名とは異なり、受信者は設定できます。
3. TAP タスクで、**[宛先の受信者]** を **[ユーザー]** に、**[宛先の受信者のメール アドレス プロパティ]** を **otherMails** に設定します。 ユーザーのアドレスが設定され、アクセス可能であることを確認します。
4. ユーザーへの配信を反映するように **タスクの説明** を更新します 。たとえば、"一時アクセス パスを生成してユーザーに電子メールで送信する" などです。
5. 既定の TAP 電子メール本文については、ユーザーの `manager` リレーションシップが設定されていることを確認します。 あるいは、**メールのカスタマイズ**でカスタム本文を設定することで、このデフォルト本文マネージャーの要件を解除することもできます。 マネージャーの `mail` 属性は、 `otherMails`への配信には必要ありません。
6. テナントの TAP ポリシー内で **有効期間** と **1 回限りの使用** を設定します。 登録の開始時にコードが有効になるように、採用日の開始時刻と TAP の有効期間を確認します。
7. アカウントの有効化やマネージャー通知など、残りの新規採用タスクを確認し、パイロットのスケジュール チェック ボックスをオフにしてワークフローを作成します。

ユーザーは TAP でサインインし、標準のセキュリティ情報登録を開始します。 推奨される条件付きアクセス ポリシーが構成されている場合は、資格情報の登録を完了する前に、以前に発行された検証済み ID を FaceCheck で提示する必要があります。 この検証とパスキー登録フローを完了すると、ユーザーの ID 検証状態が `verified`として記録され、ID 検証イベントが記録され、新しいパスキーに対して、ID 検証済みの来歴を持つ **高い** 資格情報保証が確立されます。 ユーザー ジャーニーを完了せずにポリシーを追加しても、これらの結果は確立されません。TAP のみでの発行、電子メールの送信、またはサインインでも、これらの結果は確立されません。

Android 仕事用プロファイル登録の場合は、個人用プロファイルのインライン リンクを使用するのではなく、目的の仕事用プロファイル コンテキストで資格情報の登録を完了してください。

### オンボード体験を確認する

パイロット段階を超えて展開する前に、ワークフローの実行状況とユーザーの完了状況をそれぞれ個別に確認します。 パイロットワークフローを有効にしたまま (`isEnabled` は `true`)、スケジューリングは無効にします (`isSchedulingEnabled` は `false`)。 スケジュール設定を無効にしても、オンデマンド実行は禁止されません。ワークフロー自体を無効にすると、オンデマンド実行はできなくなります。

1. パイロット ユーザーの[事前雇用ワークフローをオンデマンドで実行](https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow)します。
2. ユーザーが電子メール OTP を介して招待にアクセスし、検証を完了し、確認済み ID を受け取ることができることを確認します。
3. 選択した 1 日目のワークフローをオンデマンドで実行し、 [ワークフローとタスクの状態を確認します](https://learn.microsoft.com/ja-jp/entra/id-governance/check-status-workflow)。
4. パイロット ユーザーとして選択した登録パスを完了します。 パスキーが目的のデバイス/プロファイル コンテキストに登録されていることを確認します。 TAP 代替の推奨条件付きアクセス ポリシーを構成した場合は、グループのターゲット設定と優先度を使用して目的の ID 検証プロファイルが解決され、FaceCheck を使用した検証済み ID プレゼンテーションが必要であることを確認します。
5. ワークフローのタスクの状態とは別に、ユーザーと新しく登録されたパスキーの保証スタンプを確認します。 タスクの実行または電子メール配信の成功だけでは、これらの結果は確認されません。
6. スケジュール設定は、目的のユーザー スコープとオンボード体験を検証した後にのみ有効にします。

3 つのプレビュー ID 検証タスクは、Microsoft Graph `/v1.0`で使用できますが、`/beta`では使用できません。 このガイドのワークフロー構成では、Microsoft Entra 管理センターを使用します。以下のアシュアランス レビューには、Microsoft Graphベータ クエリも含まれています。 ワークフロー API ガイダンスについては、「[Microsoft Graphを使用してライフサイクル ワークフローを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow#create-a-lifecycle-workflow-by-using-microsoft-graph)する」を参照してください。

#### アシュアランス スタンプを確認する

ユーザーの現在の ID 検証状態、検証イベント、および新しいパスキーの認証情報の保証を個別に確認します。 `verified`ユーザー レベルの状態では、アカウント上のすべての認証情報の保証が確立されるわけではありません。 パスキーに表示される**資格情報の保証**の分類は、**高**、**中**、**低**のいずれかであり、ユーザーレベルの `verified` 状態ではありません。

これらの結果を確認する前に、次のレポートの前提条件を確認してください。

- **ライセンス:** ID 検証のステータス、履歴、および資格情報の来歴レポートに対する権利を [Identity verification licensing](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification) で確認します。 ライフサイクル ワークフロー ライセンスだけでは、これらのレポートに対する権利は確立されません。
- **コレクション:** テナント全体での **ID 検証履歴の収集** が有効になっていることを確認します。 ID 検証プロファイルを作成すると、自動的に収集が有効になります。 [ID 検証収集の前提条件を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#prerequisites)参照してください。
- **読み取りアクセス:** ユーザーの **本人確認** ページを確認するには、[セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader) ロールが割り当てられているアカウントを使用します。 別に、ユーザーのパスキーの詳細を読み取るアクセス許可を確認します。 Graph レビューでは、 [ユーザーの FIDO2 メソッドを読み取るためのアプリケーションのアクセス許可](https://learn.microsoft.com/ja-jp/graph/api/fido2authenticationmethod-list?view=graph-rest-beta&preserve-view=true#permissions)も確認します。 ライフサイクル ワークフロー管理者ロールがこれらのレポートまたは Graph のアクセス許可を付与するとは想定しないでください。

これらのチェックは、結果を表示できるかどうかを示します。検証または登録が成功したことを示すものではありません。 この読み取り専用レビューでは、ID 検証イベントまたは資格情報の来歴を上書きするためのアクセス許可は必要ありません。 使用できないビューは、本人確認が失敗した証拠ではありません。

1. Microsoft Entra 管理センター で、パイロット ユーザーの **Identity verification** ページを開きます。 完了した Day 1 ジャーニーの現在のステータスと検証イベントを確認します。 このページは **認証方法**とは別です。 [本人確認の状態と履歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#identity-verification-status-and-history)を参照してください。
2. ユーザーの**認証方法**ページで、このパイロット中に登録されたパスキーを開きます。 **資格情報保証**の分類と[資格情報の来歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-provenance)を確認します。
3. Microsoft Graph エクスプローラーで、[ユーザーの FIDO2 メソッドを読み取るアクセス許可](https://learn.microsoft.com/ja-jp/graph/api/fido2authenticationmethod-list?view=graph-rest-beta&preserve-view=true#permissions)を持つ同じパイロット テナントにサインインします。 このプレビュー クエリを実行し、 `{userObjectId}` をパイロット ユーザーのオブジェクト ID に置き換えます。

    ```http
    GET https://graph.microsoft.com/beta/users/{userObjectId}/authentication/fido2methods?$select=provenance
    ```
4. 新しく登録されたメソッドに `provenance`が含まれていることを確認します。 そのプロパティの存在だけでなく、資格情報の保証結果を確認します。 レビューの証拠を収集する場合は、応答の機密部分を伏せ、要求 ID を保持します。
5. ユーザーの状態、検証イベント、および資格情報保証を、完了したジャーニーで予想される結果と比較します。

    | 完了した体験 | ユーザー ID 検証の状態 | 本人確認イベント | 新しいパスキー資格情報の保証 |
    | --- | --- | --- | --- |
    | FaceCheck とパスキー登録を使用したインライン検証済み ID プレゼンテーション | `verified` として記録されます。 | 検証完了のために記録されました。 | **高** (身元確認済みの出所情報を伴う)。 |
    | TAP によるサインイン後、CA が要求する本人確認済み ID の提示、FaceCheck、パスキーの登録を行う | `verified` として記録されます。 | 検証完了のために記録されました。 | **高** (身元確認済みの出所情報を伴う)。 |
    | 推奨される ID 検証ポリシーを使用しない TAP のみの登録 | TAP だけでは、このスタンプが押されたとは断定できません。 | TAP 自体は、本人確認のイベントではありません。 | TAP だけでは、高信頼性の認証は確立されません。 |

TAP のみの行には、ユーザーの既存の検証状態や他のパスキーの保証ではなく、TAP が確立する内容が記述されます。 予想されるスタンプが見つからない場合は、ワークフローの成功や電子メール配信を、高保証のオンボードの確認として扱わないようにします。

共有レポート モデルと調査ガイダンスについては、[本人確認レポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity#identity-verification-reporting)を参照してください。 本人確認済みジャーニーで新しいパスキーを登録することは、本人確認で既存のパスキーを使用する場合とは異なります。[「資格情報保証レベルの分類」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-assurance-classification-preview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-define"} -->
## 環境内のアプリケーションへのアクセスを管理するための組織のポリシーを定義する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define
- Summary: Microsoft Entra ID Governance を使うと、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 ユーザーが Microsoft Entra ID Governance と統合されたビジネス クリティカルなアプリケーションへのアクセスを取得する方法に関するポリシーを定義できます。

Microsoft Entra ID を使用して[アクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare) 1 つ以上のアプリケーションを特定したら、アクセス権を持つ必要があるユーザーを決定するための組織のポリシーと、システムが提供する必要があるその他の制約を書き留めます。

### スコープ内のアプリケーションとそのロールを選択する

コンプライアンス要件またはリスク管理計画がある組織には、機密性の高いアプリケーションまたはビジネス クリティカルなアプリケーションがあります。 このアプリケーションが環境内の既存のアプリケーションである場合は、このアプリケーションにアクセスする必要があるユーザーのアクセス ポリシーを既に文書化している可能性があります。 そうでない場合は、コンプライアンス チームやリスク管理チームなど、さまざまな利害関係者と相談して、アクセスの決定を自動化するために使用されているポリシーがシナリオに適していることを確認する必要があります。

1. **各アプリケーションが提供するロールとアクセス許可を収集します。** ロール "User" のみを使用するアプリケーションなど、一部のアプリケーションでは、1 つのロールしかない場合があります。 より複雑なアプリケーションでは、Microsoft Entra ID を通じて管理される複数のロールが表示される場合があります。 通常、これらのアプリケーションのロールは、そのロールを持つユーザーがアプリ内で持つアクセス権に広範な制約を適用します。 たとえば、管理者ペルソナを使用するアプリケーションには、"User" と "Administrator" という 2 つのロールがある場合があります。 他のアプリケーションもまた、きめ細かなロールの確認のためにグループ メンバーシップまたは要求に依存する可能性があります。これは、フェデレーション SSO プロトコルを使用して発行されたか、またはセキュリティ グループ メンバーシップとして AD に書き込まれたプロビジョニングまたは要求で Microsoft Entra ID からアプリケーションに提供できます。 最後に、Microsoft Entra ID に表示されないアプリケーション固有のロールが存在する可能性があります。もしかすると、Microsoft Entra ID での管理者の定義を許可せず、代わりに独自の承認規則を利用して管理者を識別するアプリケーションかもしれません。 SAP Cloud Identity Services で割り当てに使用できるロールは、1 つ (**ユーザー**) のみです。

    注

    プロビジョニングをサポートする Microsoft Entra ID アプリケーション ギャラリーのアプリケーションを使用している場合、プロビジョニングが構成された後に、Microsoft Entra ID によって定義されたロールがアプリケーションにインポートされ、アプリケーションのロールを使用してアプリケーション マニフェストが自動的に更新される場合があります。
2. **Microsoft Entra ID で管理されるメンバーシップを持つロールとグループを選びます。** 多くの場合、コンプライアンスとリスク管理の要件に基づいて、組織は、機密情報への特権アクセスまたはアクセスを許可するアプリケーション ロールまたはグループに優先順位を付けます。

### アプリケーションへのアクセスに関する前提条件とその他の制約を使用して組織のポリシーを定義する

このセクションでは、アプリケーションへのアクセスを決定するために使用する予定の組織ポリシーを記述します。 たとえば次のように、これを表としてスプレッドシートに記録できます

| アプリ ロール | アクセスの前提条件 | 承認者 | アクセスの既定の期間 | 職務の分離の制約 | 条件付きアクセス ポリシー |
| --- | --- | --- | --- | --- | --- |
| *Western Sales* | 営業チームのメンバー | ユーザーのマネージャー | 年単位のレビュー | *Eastern Sales* アクセス権を持つことはできない | アクセスに必要な多要素認証 (MFA) と登録済みデバイス |
| *Western Sales* | 営業以外の従業員 | 営業部門長 | 90 日間 | 該当なし | アクセスに必要な MFA と登録済みデバイス |
| *Western Sales* | 従業員以外の営業担当者 | 営業部門長 | 30 日 | 該当なし | アクセスに必要な MFA |
| *東部売上* | 営業チームのメンバー | ユーザーのマネージャー | 年単位のレビュー | *Western Sales* アクセス権を持つことはできない | アクセスに必要な MFA と登録済みデバイス |
| *東部売上* | 営業以外の従業員 | 営業部門長 | 90 日間 | 該当なし | アクセスに必要な MFA と登録済みデバイス |
| *東部売上* | 従業員以外の営業担当者 | 営業部門長 | 30 日 | 該当なし | アクセスに必要な MFA |

既に組織のロールの定義がある場合は、[組織のロールを移行する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles)に関するページを参照してください。

1. **アプリケーションへのアクセス権を付与される前に、ユーザーが満たす必要がある前提条件、標準があるかどうかを特定します。** たとえば、通常の状況では、フルタイムの従業員、または特定の部門またはコスト センターの従業員のみが、特定の部門のアプリケーションへのアクセスを許可される必要があります。 また、1 人以上の追加承認者が必要なアクセス権を要求する他の部署のユーザー用にエンタイトルメント管理ポリシーが必要になる場合もあります。 承認の段階が複数あると、ユーザーがアクセス権を取得するプロセス全体が遅くなる可能性がある一方で、これらの追加の段階により、アクセス要求の適切さが確認され、決定に責任を負うことができるようになります。 たとえば、従業員によるアクセス要求には、2 段階の承認が必要な場合があります。1 番目は要求元のユーザーのマネージャー、2 番目はアプリケーションに保持されているデータを管理しているいずれかのリソース所有者によるものです。
2. **アクセスが承認されたユーザーが、アクセス権を持つ期間と、そのアクセス権が取り消されるタイミングを決定します。** 多くのアプリケーションでは、組織に所属しなくなるまで、ユーザーは無期限にアクセスを保持します。 状況によっては、アクセスが特定のプロジェクトまたはマイルストーンに関連付けられていて、プロジェクトが終了すると、アクセス権が自動的に削除されることがあります。 または、ポリシーを介してアプリケーションを使用しているユーザーが少ない場合は、そのポリシーを介したすべてのユーザーのアクセスを四半期ごとまたは年ごとにレビューするように構成し、定期的に監視されるようにすることができます。
3. **組織が既に組織のロール モデルを使ってアクセスを管理している場合は、その組織のロール モデルを Microsoft Entra ID に導入することを計画してください。** ユーザーのプロパティ (役職や部署など) に基づいてアクセス権を割り当てる [組織ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles) が定義されている場合があります。 これらのプロセスにより、事前に決定されたプロジェクトの終了日がない場合でも、アクセスが不要になったときに最終的にユーザーがアクセス権を失うようにすることができます。
4. **職務の分離の制約があるかどうかを調べてください。** たとえば、*Western Sales* と *Eastern Sales* という 2 つのアプリ ロールを持つアプリケーションがあるとして、ユーザーが一度に 1 つの販売区域しか担当できないようにしたい場合があります。 アプリケーションに互換性のないアプリ ロールのペアの一覧を含めて、ユーザーが 1 つのロールを持っている場合、2 つ目のロールを要求できないようにします。
5. **アプリケーションにアクセスするための適切な条件付きアクセス ポリシーを選択します。** アプリケーションを分析し、同じユーザーに対して同じリソース要件があるアプリケーションにそれらをグループ化することをお勧めします。 これが ID ガバナンスのために Microsoft Entra ID ガバナンスと統合する最初のフェデレーション SSO アプリケーションである場合は、多要素認証 (MFA) や場所ベースのアクセスの要件など、制約を示すための新しい条件付きアクセス ポリシーを作成することが必要になることがあります。 [使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-require-terms-of-use)に同意する必要があるユーザーを構成できます。 条件付きアクセス ポリシーを定義する方法に関する考慮事項については、[条件付きアクセスのデプロイの計画](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/plan-conditional-access)に関するページを参照してください。
6. **条件の例外を処理する方法を決定します。** たとえば、通常、アプリケーションは指定された従業員のみが利用できますが、監査人またはベンダーが特定のプロジェクトに一時的にアクセスする必要がある場合があります。 または、出張中の従業員が、組織がその場所に存在しないために通常はブロックされている場所からのアクセスを必要とする場合があります。 このような状況では、異なる段階、異なる制限期間、または異なる承認者がいる承認のためのエンタイトルメント管理ポリシーを選択することもできます。 Microsoft Entra テナントにゲスト ユーザーとしてサインインしているベンダーにはマネージャーがいない場合があるため、代わりに、組織のスポンサー、リソース所有者、またはセキュリティ責任者によってアクセス要求が承認される可能性があります。

アクセス権を持つ必要があるユーザーの組織ポリシーが利害関係者によってレビューされているため、Microsoft Entra ID の[アプリケーションと統合](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)を開始できます。 このようにして、後の手順で、Microsoft Entra ID ガバナンスにおいてアクセスのために[組織が承認したポリシーをデプロイする](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy)準備が整います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-deploy"} -->
## Microsoft Entra ID と統合されたアプリケーションへのアクセスを管理するためのポリシーのデプロイ - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy
- Summary: Microsoft Entra ID Governance を使用すると、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 エンタイトルメント管理およびその他の ID ガバナンス機能を使用して、アクセスのポリシーを適用できます。

前のセクションでは、[アプリケーションのガバナンス ポリシーを定義](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define)し、[そのアプリケーションを Microsoft Entra ID と統合](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)しました。 このセクションでは、Microsoft Entra の条件付きアクセスとエンタイトルメント管理機能を構成して、アプリケーションへの継続的なアクセスを制御します。 次を確立します

- シングル サインオンのために Microsoft Entra ID と統合されたアプリケーションの Microsoft Entra ID に対してユーザーが認証する方法に関する条件付きアクセス ポリシー
- ユーザーがアプリケーション ロールとグループのメンバーシップに対する割り当てを取得して保持する方法に関するエンタイトルメント管理ポリシー
- グループ メンバーシップのレビュー頻度に関するアクセス レビュー ポリシー

これらのポリシーがデプロイされると、ユーザーがアプリケーションへのアクセスを要求し、アクセスが割り当てられるときに、Microsoft Entra ID の継続的な動作を監視できます。

### SSO の適用のための条件付きアクセス ポリシーをデプロイする

このセクションでは、ユーザーの認証強度やデバイスの状態などの要因に基づいて、許可されているユーザーがアプリにサインインできるかどうかを決定するためのスコープ内にある、条件付きアクセス ポリシーを確立します。

条件付きアクセスは、シングル サインオン (SSO) に Microsoft Entra ID を利用するアプリケーションでのみ可能です。 アプリケーションを SSO 用に統合できない場合は、次のセクションに進んでください。

1. **必要に応じて、使用条件 (TOU) ドキュメントをアップロードしてください。** アプリケーションにアクセスする前に利用規約 (TOU) に同意することをユーザーに要求する場合は、条件付きアクセス ポリシーに含めることができるように、[TOU ドキュメント](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)を作成してアップロードします。
2. **ユーザーが Microsoft Entra 多要素認証に対応していることを確認します。** フェデレーションを介して統合されたビジネス クリティカルなアプリケーションでは、Microsoft Entra 多要素認証を要求することをお勧めします。 これらのアプリケーションには、Microsoft Entra ID がアプリケーションへのサインインを許可する前に、ユーザーが多要素認証要件を満たしていることを要求するポリシーが必要です。 組織によっては、場所によるアクセスをブロックしたり、[登録済みのデバイスからアクセスするようにユーザーに要求](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-alt-all-users-compliant-hybrid-or-mfa)したりする場合もあります。 認証、場所、デバイス、TOU に必要な条件を含む適切なポリシーがまだない場合は、[条件付きアクセスのデプロイにポリシーを追加](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/plan-conditional-access)します。
3. **アプリケーション Web エンドポイントを適切な条件付きアクセス ポリシーのスコープに含めます**。 同じガバナンス要件の対象となる別のアプリケーション用に作成された既存の条件付きアクセス ポリシーがある場合は、そのポリシーを更新して、このアプリケーションにも適用できるようにすることで、多数のポリシーを使用するのを避けることができます。 更新が完了したら、期待どおりのポリシーが適用されていることを確認します。 ユーザーに適用されるポリシーは、[条件付きアクセス What if ツール](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/troubleshoot-conditional-access-what-if)で確認できます。
4. **ポリシーの一時的な除外を必要とするユーザーがいる場合は、定期的なアクセス レビューを作成します**。 場合によっては、すべての認可済みユーザーに対して条件付きアクセス ポリシーをすぐには適用できないことがあります。 たとえば、一部のユーザーは、適切な登録済みデバイスを持っていない場合があります。 条件付きアクセス ポリシーから 1 人以上のユーザーを除外し、そのユーザーにアクセスを許可する必要がある場合は、[条件付きアクセス ポリシーから除外されるユーザー](https://learn.microsoft.com/ja-jp/entra/id-governance/conditional-access-exclusion)のグループに対してアクセス レビューを構成します。
5. **トークンの有効期間とアプリケーションのセッション設定を文書化します。** 継続的なアクセスを拒否されたユーザーが、フェデレーション アプリケーションを引き続き使用できる期間は、アプリケーション独自のセッションの有効期間と、アクセス トークンの有効期間によって決まります。 アプリケーション セッションの有効期間は、アプリケーション自体によって異なります。 アクセス トークンの有効期間の制御について詳しくは、[構成可能なトークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)に関する記事をご覧ください。

### アクセス割り当て自動化におけるエンタイトルメント管理ポリシーのデプロイ

このセクションでは、ユーザーがアプリケーションのロールまたはアプリケーションによって使用されるグループへのアクセスを要求できるように、Microsoft Entra エンタイトルメント管理を構成します。 これらのタスクを実行するために、既定の最小特権ロールは *Identity Governance Administrator* ロールです。または、別のユーザーを [カタログ作成者として委任](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog)し、アプリケーションの所有者にすることもできます。

注

ここでは、最小限の特権アクセスに従って、ID ガバナンス管理者ロールを使用することをお勧めします。

1. **管理対象アプリケーションのアクセス パッケージは、指定されたカタログに含まれている必要があります。** アプリケーション ガバナンス シナリオのカタログがまだない場合は、Microsoft Entra エンタイトルメント管理で [\[カタログの作成\]](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create) を行ってください。 作成するカタログが複数ある場合は、「PowerShell を使用した [カタログの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog-with-powershell)」に示すように、 [PowerShell スクリプトを使用して各カタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#create-a-catalog-in-microsoft-entra-entitlement-management)できます。
2. **カタログに必要なリソースを設定します。** アプリケーションと、アプリケーションが使用するすべての Microsoft Entra グループを[そのカタログ内のリソースとして](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog)追加します。 リソースが多数ある場合は、「アプリケーションをリソースとして [カタログに追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-a-resource-to-a-catalog-with-powershell)する」に示すように、PowerShell スクリプトを使用 [して各リソースをカタログに追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-the-application-as-a-resource-to-the-catalog)できます。
3. **ユーザーが要求できるロールまたはグループごとにアクセス パッケージを作成します。** アプリケーションごとに、またそれらのアプリケーションのロールまたはグループごとに、そのロールまたはグループをリソースとして含む[アクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)します。 これらのアクセス パッケージを構成するこの段階で、各アクセス パッケージの最初のアクセス パッケージ割り当てポリシーを[直接割り当てのポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#none-administrator-direct-assignments-only)として構成し、管理者だけが割り当てを作成できるようにします。 そのポリシーでは、既存のユーザーがアクセス権を無期限に保持しないように、既存のユーザーのアクセス レビュー要件 (存在する場合) を設定します。 多数のアクセス パッケージがある場合は、[1 つのロールを持つアプリケーションのアクセス パッケージの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-an-access-package-by-using-microsoft-powershell)に関するページに示すように、PowerShell スクリプトを使用して、[カタログ内に各アクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#create-an-access-package-in-entitlement-management-for-an-application-with-a-single-role-using-powershell)できます。
4. **アクセス パッケージを構成して、職務の分離要件を適用します。**[職務の分離](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)要件がある場合は、互換性のないアクセス パッケージまたは既存のグループをアクセス パッケージ用に構成します。 シナリオで職務の分離チェックをオーバーライドする機能が必要な場合は、[それらのオーバーライド シナリオ用に追加のアクセス パッケージを設定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#configuring-multiple-access-packages-for-override-scenarios)することもできます。
5. **既にアプリケーションへのアクセス権を持っている既存のユーザーの割り当てをアクセス パッケージに追加します。** アクセス パッケージごとに、その対応するロールのアプリケーションの既存のユーザーまたはそのグループのメンバーを、アクセス パッケージと直接割り当てポリシーに割り当てます。 [既存のユーザーの割り当ての追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)に関するページに示すように、Microsoft Entra 管理センターを使用して、アクセス パッケージに[ユーザーを直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#assign-a-user-to-an-access-package-with-powershell)ことも、Graph または [PowerShell](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-assignments-of-existing-users-who-already-have-access-to-the-application) を使用して一括で割り当てることもできます。
6. **ユーザーがアクセスを要求できるようにする追加のポリシーを作成します。** 各アクセス パッケージで、ユーザーがアクセスを要求できるように、[追加のアクセス パッケージ割り当てポリシーを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-an-existing-access-package-and-add-a-new-policy-with-different-request-settings)します。 そのポリシーで承認と定期的なアクセス レビューの要件を構成します。
7. **アプリケーションで使用される他のグループの定期的なアクセス レビューを作成します。** アプリケーションによって使用されるが、アクセス パッケージのリソース ロールではないグループがある場合は、それらのグループのメンバーシップについて [アクセス レビューを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)します。

### アクセスに関するレポートの表示

Microsoft Entra ID と Microsoft Entra ID Governance with Azure Monitor には、特定のアプリケーションにアクセスできるユーザーと、ユーザーがそのアクセス権を行使しているかどうかを把握するのに役立ついくつかのレポートが用意されています。 次に示します。

- 管理者またはカタログ所有者は、Microsoft Entra 管理センター、Graph、または PowerShell を使用して、アクセス パッケージの割り当てを持つユーザーの一覧を 取得できます。
- 監査ログを Azure Monitor に送信し、Microsoft Entra 管理センターまたは PowerShell で、[アクセス パッケージに対する変更](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting#view-events-for-an-access-package)の履歴を表示することもできます。
- アプリケーションへの過去 30 日間のサインインは、Microsoft Entra 管理センターの[サインイン レポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-in-log-activity-details)、または [Graph](https://learn.microsoft.com/ja-jp/graph/api/signin-list?view=graph-rest-1.0&tabs=http&preserve-view=true) で確認できます。 また、[サインイン ログを Azure Monitor に送信して](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-log-monitoring-integration-options-considerations)サインイン アクティビティを最大 2 年間アーカイブすることもできます。

Microsoft Entra には追加のレポートがあります。 エンタイトルメント管理のレポートの詳細については、「[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-reports)でのレポートとログの表示」を参照してください。

また、Azure Data Explorer を使用して、Microsoft Entra、Microsoft Entra ID Governance、およびその他のソースからの現在または過去のデータを保持して報告することもできます。 詳細については、「Microsoft Entra IDからのデータを使用して Azure Data Explorer でカスタマイズされたレポートを する」を参照してください。

### 必要に応じて、エンタイトルメント管理ポリシーとアクセスを調整するために監視する

アプリケーションのアプリケーション アクセス割り当ての変更量に基づいて、毎週、毎月、四半期ごとなどの定期的な間隔で、Microsoft Entra 管理センターを使用して、ポリシーに従ってアクセスが許可されていることを確認します。 また、承認とレビューのために識別されたユーザーが、これらのタスクの正しい個人であることを確認できます。

- **アプリケーションのロール割り当てとグループ メンバーシップの変更を監視します。** 監査ログを Azure Monitor に送信するように Microsoft Entra ID が構成されている場合は、Azure Monitor の `Application role assignment activity` を使用して、[エンタイトルメント管理を通じて行われたわけではないアプリケーション ロールの割り当てを監視し、レポートを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#monitor-and-report-on-access-assignments)します。 アプリケーション所有者によって直接作成されたロール割り当てがある場合は、そのアプリケーション所有者に連絡して、その割り当てが承認されたかどうかを判断する必要があります。 さらに、アプリケーションが Microsoft Entra セキュリティ グループを使用している場合は、それらのグループに対する変更も監視します。
- **また、アプリケーション内で直接アクセス権が付与されたユーザーも監視します。** 次の条件が満たされている場合、ユーザーは Microsoft Entra ID に参加せずに、または Microsoft Entra ID によってアプリケーションのユーザー アカウント ストアに追加されることなく、アプリケーションへのアクセス権を取得できます。

    - アプリケーションには、アプリ内にローカル ユーザー アカウント ストアがある
    - ユーザー アカウント ストアはデータベースまたは LDAP ディレクトリーにある
    - アプリケーションがシングル サインオンに Microsoft Entra ID のみを利用しているわけではない

    上記の一覧のプロパティを持つアプリケーションの場合、ユーザーが Microsoft Entra プロビジョニングによってのみアプリケーションのローカル ユーザー ストアに追加されたことを定期的に確認する必要があります。 アプリケーションで直接作成されたユーザーの場合は、アプリケーション所有者に連絡して、その割り当てが承認されたかどうかを判別してください。
- **承認者とレビュー担当者が最新の状態に保たれていることを確認します。** 前のセクションで構成したアクセス パッケージごとに、アクセス パッケージの割り当てポリシーに引き続き正しい承認者とレビュー担当者がいることを確認します。 以前に構成された承認者とレビュー担当者が組織内に存在しなくなった場合、または別のロールにいる場合は、これらのポリシーを更新します。
- **レビュー担当者がレビュー中に決定を下していることを検証します。**[これらのアクセス パッケージの定期的なアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy) が正常に完了していることを監視して、レビュー担当者が参加し、ユーザーの継続的なアクセスの必要性を承認または拒否する決定を下していることを確認します。
- **プロビジョニングとプロビジョニング解除が期待どおりに機能していることを確認します。** アプリケーションへのユーザーのプロビジョニングを以前に構成していた場合は、レビューの結果が適用されたとき、またはアクセス パッケージへのユーザーの割り当ての有効期限が切れたときに、Microsoft Entra ID はアプリケーションから拒否されたユーザーのプロビジョニング解除を開始します。 [ユーザーのプロビジョニング解除のプロセスを監視](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user)できます。 プロビジョニングでアプリケーションに関するエラーが示される場合は、[プロビジョニングのログをダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-provisioning-logs)して、アプリケーションに問題があったかどうかを調査できます。
- **アプリケーションでのロールまたはグループの変更で Microsoft Entra 構成を更新します。** アプリケーション管理者が [マニフェスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-roles-ui)に新しいアプリ ロールを追加したり、既存のロールを更新したり、追加のグループに依存したりする場合は、アクセス パッケージとアクセス レビューを更新して、それらの新しいロールまたはグループを考慮する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-existing-users"} -->
## Microsoft PowerShell を使用して Microsoft Entra ID 内のアプリケーションの既存のユーザーを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users
- Summary: 特定のアプリケーションのアクセス レビュー キャンペーンを成功させるための計画には、そのアプリケーションのいずれかのユーザーに Microsoft Entra ID から派生していないアクセス権があるかどうかを識別することが含まれます。

アクセス レビューなどの Microsoft Entra ID ガバナンス機能でアプリケーションを使用する前に、Microsoft Entra ID に既存のアクセス権とアプリケーションのユーザーを設定する必要がある 4 つの一般的なシナリオ [があります](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

#### アプリケーションが独自の ID プロバイダーを使用した後に Microsoft Entra ID に移行された場合

最初のシナリオでは、アプリケーションが既に環境内に存在します。 そのアプリケーションは以前、どのユーザーにアクセス権があるかを追跡するために独自の ID プロバイダーまたはデータ ストアを使用していました。

Microsoft Entra ID に依存するようにアプリケーションを変更すると、Microsoft Entra ID 内に存在し、そのアプリケーションへのアクセスが許可されているユーザーだけがアクセスできます。 その構成変更の一部として、そのアプリケーションのデータ ストアから既存のユーザーを Microsoft Entra ID に取り込むことを選択できます。 それにより、それらのユーザーは引き続き Microsoft Entra ID を通してアクセスできます。

アプリケーションに関連付けられているユーザーを Microsoft Entra ID で表されるようにすると、ユーザーとアプリケーションの関係が別の場所で開始された場合でも、Microsoft Entra ID でアプリケーションにアクセスできるユーザーを追跡できます。 たとえば、その関係はアプリケーションのデータベースまたはディレクトリで開始されている可能性があります。

Microsoft Entra ID では、ユーザーの割り当てを認識した後、アプリケーションのデータ ストアに更新を送信できます。 この更新には、そのユーザーの属性が変更されたときや、そのユーザーがアプリケーションのスコープから外れたときが含まれます。

#### Microsoft Entra ID を唯一の ID プロバイダーとして使用しないアプリケーション

2 つ目のシナリオでは、アプリケーションが、その ID プロバイダーとして Microsoft Entra ID のみには依存していません。

場合によっては、アプリケーションが AD グループに依存している場合があります。 このシナリオは、「[アプリケーションへのユーザーのアクセスのアクセス レビューを準備する](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)」のパターン B で説明されています。 この記事で説明されているように、このアプリケーションのプロビジョニングを構成する必要はありません。AD グループのメンバーシップを確認する方法については、代わりにこの記事のパターン B の手順に従ってください。

場合によっては、アプリケーションが複数の ID プロバイダーをサポートしていたり、独自の組み込みの資格情報ストレージを持っていたりすることがあります。 このシナリオは、「[アプリケーションへのユーザーのアクセスのアクセス レビューを準備する](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)」ではパターン C として説明されています。

アプリケーションから他の ID プロバイダーまたはローカル資格情報認証を削除することが不可能な場合があります。 その場合、Microsoft Entra ID を使用してそのアプリケーションにアクセスできるユーザーをレビューしたり、そのアプリケーションからだれかのアクセス権を削除したりするには、認証を Microsoft Entra ID に依存しないアプリケーション ユーザーを表す Microsoft Entra ID 内の割り当てを作成する必要があります。

アクセス レビューの一環として、アプリケーションにアクセスするすべてのユーザーをレビューする予定の場合は、これらの割り当てが必要です。

たとえば、あるユーザーがアプリケーションのデータ ストアに存在するとします。 Microsoft Entra ID は、アプリケーションへのロールの割り当てを必要とするように構成されています。 ただし、そのユーザーは Microsoft Entra ID にアプリケーション ロールの割り当てを持っていません。

そのユーザーが Microsoft Entra ID で更新されても、アプリケーションに変更は送信されません。 また、アプリケーションのロール割り当てがレビューされた場合も、そのユーザーはレビューに含まれません。 すべてのユーザーがレビューに含まれるようにするには、アプリケーションのすべてのユーザーに対してアプリケーション ロールの割り当てを設定する必要があります。

#### アプリケーションが ID プロバイダーとして Microsoft Entra ID を使用しておらず、プロビジョニングもサポートしていない

一部のレガシ アプリケーションでは、他の ID プロバイダーまたはローカル資格情報認証をアプリケーションから削除したり、それらのアプリケーションのプロビジョニング プロトコルのサポートを有効にしたりできない場合があります。

このようなプロビジョニング プロトコルをサポートしないアプリケーションのシナリオについては、[プロビジョニングをサポートしないアプリケーションの既存ユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-not-provisioned-users)に関する別の記事を参照してください。

#### アプリケーションは、Id プロバイダーとして Microsoft Entra ID を使用し、ユーザーに対する追加のアクセス権を持っています

カスタム データ提供のリソースを使用して、Microsoft Entra ID アクセス レビューにアプリケーションからのアクセス権を含めるには、アクセス データをカタログに直接アップロードします。

その後、Microsoft Entra に接続されたリソースとそれらのアクセス権の両方で、ユーザー アクセス レビュー (UUAR) を実行できます。 レビュー担当者は、マイ アクセス ポータルでユーザーのアクセスを簡単に確認および認定できるため、Microsoft Entra に接続されているかどうかに関係なく、すべてのリソースで一貫したガバナンス、可視性の向上、コンプライアンスを確保できます。

このシナリオについては、別の記事で説明します。 [カタログ ユーザー アクセス レビュー (プレビュー) のカタログにカスタム データ提供リソースを含めます](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews)。

### 用語

この記事では、[Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)を使用して、アプリケーション ロールの割り当てを管理するためのプロセスを示しています。 ここでは、次の Microsoft Graph の用語を使用しています。

[Image: Microsoft Graph の用語を示す図。]

Microsoft Entra ID では、サービス プリンシパル (`ServicePrincipal`) は、特定の組織のディレクトリ内のアプリケーションを表します。 `ServicePrincipal` には、アプリケーションがサポートするロール (`AppRoles` など) を一覧表示する `Marketing specialist` という名前のプロパティがあります。 `AppRoleAssignment` はユーザーをサービス プリンシパルにリンクし、そのユーザーのそのアプリケーションでのロールを指定します。 アプリケーションへのシングル サインオンとアプリケーションへのプロビジョニングが個別に処理される場合、アプリケーションは複数のサービス プリンシパルを持つことができます。

ユーザーにアプリケーションへの期間限定のアクセス権を付与するために、[Microsoft Entra エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)アクセス パッケージを使用することもできます。 エンタイトルメント管理では、`AccessPackage` に 1 つ以上のリソース ロール (複数のサービス プリンシパルの可能性もあります) が含まれています。 `AccessPackage` には、アクセス パッケージへのユーザーの割り当て (`Assignment`) も含まれています。

アクセス パッケージへのユーザーの割り当てを作成すると、Microsoft Entra エンタイトルメント管理によって、各アプリケーションのアクセス パッケージ内のサービス プリンシパルに対してユーザーに必要な `AppRoleAssignment` インスタンスが自動的に作成されます。 詳細については、PowerShell を使用してアクセス パッケージを作成する方法を示す、[Microsoft Entra エンタイトルメント管理でリソースへのアクセスを管理する](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/tutorial-entitlement-management)方法に関するページ参照してください。

### 開始する前に

- テナントには次のいずれかのライセンスが必要です。

    - Microsoft Entra ID P2 または Microsoft Entra ID Governance
    - Enterprise Mobility + Security E5 ライセンス
- 適切な管理者ロールを持っている必要があります。 これらの手順を初めて実行している場合は、テナントでの Microsoft Graph PowerShell の使用を認可するグローバル管理者ロールが必要です。
- アプリケーションには、テナント内に少なくとも 1 つのサービス プリンシパルが必要です。

    - アプリケーションで LDAP ディレクトリを使用する場合は、[ユーザーを LDAP ディレクトリにプロビジョニングするように Microsoft Entra ID を構成するためのガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)の「Microsoft Entra Connect プロビジョニング エージェント パッケージのダウンロード、インストール、構成」セクションに従います。
    - アプリケーションで SQL データベースを使用する場合は、[ユーザーを SQL ベースのアプリケーションにプロビジョニングするように Microsoft Entra ID を構成するためのガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure)の「Microsoft Entra Connect プロビジョニング エージェント パッケージのダウンロード、インストール、構成」セクションに従います。
    - アプリケーションが SAP Cloud Identity Services を使っているか、SCIM プロトコルをサポートするクラウド アプリケーションであり、アプリケーションがテナントにまだ構成されていない場合は、このガイドの後半で[アプリケーション ギャラリー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/overview-application-gallery)からアプリケーションを登録します。
    - アプリケーションがオンプレミスであり、SCIM プロトコルをサポートしている場合は、[オンプレミスの SCIM ベース アプリケーションにユーザーをプロビジョニングするように Microsoft Entra ID を構成する際のガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)に従ってください。

### アプリケーションを登録する

アプリケーションが既に Microsoft Entra ID に登録されている場合は、次の手順に進みます。

- アプリケーションが LDAP ディレクトリを使っている場合は、[ユーザーを LDAP ディレクトリにプロビジョニングするように Microsoft Entra ID を構成する際のガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure#configure-the-on-premises-ecma-app)のセクションに従って、オンプレミスの ECMA アプリ用の新しい登録を Microsoft Entra ID に作成します。
- アプリケーションが SQL データベースを使っている場合は、[ユーザーを SQL ベースのアプリケーションにプロビジョニングするように Microsoft Entra ID を構成する際のガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure#4-configure-the-on-premises-ecma-app)のセクションに従って、オンプレミスの ECMA アプリ用の新しい登録を Microsoft Entra ID に作成します。
- SAP Cloud Identity Services を使っている場合は、[SAP Cloud Identity Services にユーザーをプロビジョニングするための Microsoft Entra ID の構成ガイド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial)に従います。
- SCIM プロトコルをサポートするクラウド アプリケーションである場合は、[アプリケーション ギャラリー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/overview-application-gallery)からアプリケーションを追加することができます。
- アプリケーションがオンプレミスであり、SCIM プロトコルをサポートしている場合は、[オンプレミスの SCIM ベース アプリケーションにユーザーをプロビジョニングするように Microsoft Entra ID を構成する際のガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)に従ってください。

### アプリケーションのプロビジョニングを構成する

アプリケーションが LDAP ディレクトリ、SQL データベース、または SAP Cloud Identity Services を使っている場合、または SCIM をサポートしている場合は、新しい割り当てを作成する前に、アプリケーションに対する [Microsoft Entra ユーザーのプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)を構成します。 割り当てを作成する前にプロビジョニングを構成すると、Microsoft Entra ID のユーザーを、アプリケーションのデータ ストアにすでに存在するユーザーに割り当てられたアプリケーションのロールと照合することができます。 プロビジョニングするオンプレミスのディレクトリまたはデータベースがアプリケーションにあり、さらにフェデレーション SSO をサポートしている場合は、ディレクトリ内のアプリケーションを表す 2 つのサービス プリンシパル (プロビジョニング用に 1 つと SSO 用に 1 つ) が必要になることがあります。 アプリケーションがプロビジョニングをサポートしていない場合は、次のセクションに進んでください。

1. 選択したユーザーのみがアプリケーションにプロビジョニングされるよう、ユーザーにアプリケーション ロールの割り当てを要求するようにアプリケーションが構成されていることを確認します。
2. アプリケーションへのプロビジョニングが構成されていない場合は、それをここで構成します (ただし、またプロビジョニングは開始しません)。

    - アプリケーションで LDAP ディレクトリを使用する場合は、[ユーザーを LDAP ディレクトリにプロビジョニングするように Microsoft Entra ID を構成するためのガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)に従います。
    - アプリケーションで SQL データベースを使用する場合は、[ユーザーを SQL ベースのアプリケーションにプロビジョニングするように Microsoft Entra ID を構成するためのガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure)に従います。
    - アプリケーションが SAP Cloud Identity Services を使う場合は、[SAP Cloud Identity Services にユーザーをプロビジョニングするための Microsoft Entra ID の構成ガイド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial)に従います。
    - 他のアプリケーションの場合は、次の手順 1 から 3 に従って、[Graph API を介してプロビジョニングを構成します](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api)。
3. アプリケーションの **[プロパティ]** タブを選択します。 **[ユーザーの割り当てが必要ですか?]** オプションが **[はい]** に設定されていることを確認します。 **[いいえ]** に設定されている場合は、外部 ID を含むディレクトリ内のすべてのユーザーがアプリケーションにアクセスでき、アプリケーションへのアクセスをレビューすることはできません。
4. そのアプリケーションへのプロビジョニングの[属性マッピング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/customize-application-attributes)を確認します。 照合のために前のセクションで使用した Microsoft Entra の属性と列に対して **[この属性を使用してオブジェクトを照合する]** が設定されていることを確認します。
5. アプリケーションの属性に `isSoftDeleted` の属性マッピングがあることを確認します。

    ユーザーがアプリケーションから割り当て解除されるか、Microsoft Entra ID で論理的に削除されるか、またはサインインからブロックされると、Microsoft Entra プロビジョニングでは `isSoftDeleted` にマップされた属性が更新されます。 マップされた属性がない場合、後でアプリケーション ロールから割り当て解除されたユーザーは、引き続きアプリケーションのデータ ストアに存在します。
6. アプリケーションのプロビジョニングが既に有効になっている場合は、アプリケーションのプロビジョニングが[検疫](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-quarantine-status)状態になっていないことを確認します。 先に進む前に、検疫の原因となっている問題をすべて解決します。

### アプリケーションから既存のユーザーを収集し、Microsoft Entra ID ユーザーと一致するものを確認する

プロビジョニング構成の一部として接続の詳細と一致する属性を指定したので、Microsoft Entra はアプリケーション内の既存のユーザーを検出できます。 プロビジョニングの概要ページの [ [ID の検出](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery) ] ボタンをクリックします。 レポートが生成されると、アプリケーション内のすべてのユーザーのビューが表示されます。アプリケーション内のユーザーは Microsoft Entra ID ユーザーと一致し、どのユーザーは Microsoft Entra ID でエンタープライズ アプリケーションに既に割り当て済みで、アプリケーション内のどのユーザーが Microsoft Entra ID ユーザーと一致しないかなどです。

### Microsoft Entra ID でアプリ ロールの割り当てを作成する

Microsoft Entra ID でアプリケーション内のユーザーを Microsoft Entra ID 内のユーザーと照合するには、Microsoft Entra ID でアプリケーション ロールの割り当てを作成する必要があります。 各アプリケーション ロールの割り当てにより、1 つのサービス プリンシパルの 1 つのアプリケーション ロールに 1 人のユーザーが関連付けられます。

ユーザーのアプリケーション ロールの割り当てが Microsoft Entra ID に作成されており、アプリケーションがプロビジョニングをサポートしている場合は、次のようになります。

- Microsoft Entra ID は、SCIM、またはそのディレクトリまたはデータベースを介してアプリケーションにクエリを実行し、ユーザーが既に存在するかどうかを判断します。
- Microsoft Entra ID でユーザーの属性に対して後続の更新が行われると、Microsoft Entra ID によってそれらの更新がアプリケーションに送信されます。
- ユーザーは、Microsoft Entra ID の外部で更新されない限り、または Microsoft Entra ID 内の割り当てが削除されるまで無期限にアプリケーション内に残ります。
- そのアプリケーションのロールの割り当ての次回のアクセス レビューでは、そのユーザーがアクセス レビューに含まれます。
- アクセス レビューでユーザーが拒否された場合、そのアプリケーション ロールの割り当ては削除されます。 Microsoft Entra ID では、ユーザーがサインインからブロックされことをアプリケーションに通知します。

アプリケーションがプロビジョニングをサポートしていない場合は、次のようになります

- ユーザーは、Microsoft Entra ID の外部で更新されない限り、または Microsoft Entra ID 内の割り当てが削除されるまで無期限にアプリケーション内に残ります。
- そのアプリケーションのロール割り当ての次回のレビューでは、そのユーザーがレビューに含まれます。
- アクセス レビューでユーザーが拒否された場合、そのアプリケーション ロールの割り当ては削除されます。 ユーザーは Microsoft Entra ID からアプリケーションにサインインできなくなります。

アカウント検出レポートの生成が完了したアプリケーションの場合は、次の手順を使用して、これらのユーザーをエンタープライズ アプリケーションに割り当てることを自動化できます。

1. CorrelatedUsers.ps1 ファイルを[ダウンロード](https://aka.ms/AssignCorrelatedUsersPowerShell)します。
2. ドライラン モードで現在ロールの割り当てを持っていないユーザーのアプリケーション ロールの割り当てを作成します。 これにより、割り当てられるユーザーをアプリケーションに割り当てずに確認できます。

    ```powershell
    .\Assign-CorrelatedUsers.ps1 -ServicePrincipalId "InputServicePrincipalIdHere" -DryRun
    ```
3. 現在ロールの割り当てがないユーザーに対してアプリケーション ロールの割り当てを作成します。

    ```powershell
    .\Assign-CorrelatedUsers.ps1 -ServicePrincipalId "InputServicePrincipalIdHere"
    ```
4. 変更が Microsoft Entra ID 内で伝達されるまで 1 分待ちます。

### Microsoft Entra プロビジョニングが既存のユーザーと一致していることを確認する

1. すべてのユーザーがエンタープライズ アプリケーションに正常に割り当てられていることを確認するには、[ID の検出] を選択して別のレポートを作成し、一致するすべてのユーザーがアプリケーションに割り当てられていることを確認します。
2. アプリケーション サービス プリンシパルがプロビジョニング用に構成されており、サービス プリンシパルの **[プロビジョニング状態]** が **[オフ]** の場合は、それを **[オン]** にします。 [Graph API を使って](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api#step-4-start-the-provisioning-job)プロビジョニングを開始することもできます。
3. 「[ユーザーをプロビジョニングするにはどのくらいの時間がかかりますか](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user#how-long-will-it-take-to-provision-users)」というガイダンスに基づき、Microsoft Entra プロビジョニングによって、アプリケーションの既存のユーザーと割り当てられたばかりのユーザーが照合されるのを待ちます。
4. ポータルまたは [Graph API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/check-status-user-account-provisioning) を使って[プロビジョニングの状態](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api#monitor-the-provisioning-job-status)を監視し、すべてのユーザーが正常に一致したことを確認します。

    プロビジョニングされているユーザーが表示されない場合は、[ユーザーがプロビジョニングされていない問題に関するトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-config-problem-no-users-provisioned)を確認してください。 プロビジョニング状態にエラーが表示され、オンプレミス アプリケーションにプロビジョニングしている場合は、[オンプレミス アプリケーションのプロビジョニングに関するトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ecma-troubleshoot)を確認してください。
5. [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-provisioning-logs)または [Graph API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api#monitor-provisioning-events-using-the-provisioning-logs) 経由でプロビジョニング ログを確認します。 ログを状態 **[失敗]** でフィルター処理します。 **DuplicateTargetEntries** のエラー コードで失敗が発生している場合、これはプロビジョニング照合規則でのあいまいさを示しており、各 Microsoft Entra ユーザーが確実に 1 人のアプリケーション ユーザーに一致するように Microsoft Entra ユーザーまたは照合に使用されているマッピングを更新する必要があります。 次に、ログをアクション **[作成]** と状態 **[スキップ済み]** でフィルター処理します。 ユーザーが **NotEffectivelyEntitled** の SkipReason コードでスキップされた場合、これは、ユーザー アカウントの状態が **[無効]** であったために Microsoft Entra ID 内のユーザー アカウントが一致しなかったことを示している可能性があります。

作成したアプリケーション ロールの割り当てに基づいて Microsoft Entra プロビジョニング サービスがユーザーの照合を完了すると、それらのユーザーに対する以降の変更はアプリケーションに送信されます。

### 適切なレビュー担当者を選択する

各アクセス レビューを作成するとき、管理者は 1 人以上のレビュー担当者を選ぶことができます。 レビュー担当者は、レビューを実行し、リソースに継続的にアクセスするユーザーを選択または削除することができます。

通常は、リソースの所有者がレビューの実行を担当します。 パターン B で統合されたアプリケーションのアクセス レビューの一環として、グループのレビューを作成する場合は、グループ所有者をレビュー担当者として選択できます。 Microsoft Entra ID のアプリケーションには所有者がいるとは限らないため、アプリケーションの所有者をレビュー担当者として選択することはできません。 代わりに、レビューを作成するときに、アプリケーション所有者の名前をレビュー担当者として指定できます。

グループまたはアプリケーションのレビューを作成するときに、[複数ステージのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#create-a-multi-stage-access-review)の作成を選ぶこともできます。 たとえば、割り当てられた各ユーザーのマネージャーがレビューの最初のステージを実行し、リソース所有者が 2 番目のステージを実行するようにできます。 こうすることで、リソース所有者は、マネージャーによって既に承認されているユーザーに集中できます。

レビューを作成する前に、テナントに十分な Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス SKU シートがあることを確認します。 また、すべてのレビュー担当者がメール アドレスを持つアクティブなユーザーであることを確認します。 アクセス レビューが始まったら、各自が Microsoft Entra ID からのメールをレビューします。 レビュー担当者がメールボックスを持っていない場合、レビュー開始時のメールまたはメール リマインダーを受け取りません。 また、Microsoft Entra ID へのサインインをブロックされている場合は、レビューを実行できません。

### アクセス レビューまたはエンタイトルメント管理を構成する

ユーザーにアプリケーション ロールを割り当て、レビュー担当者を指定したら、アクセス レビューまたはエンタイトルメント管理を使用して、それらのユーザーと、アクセスを必要とするその他のユーザーを管理できるようになります。

- アプリケーションが持っているアプリケーション ロールが 1 つのみであり、アプリケーションはディレクトリ内の 1 つのサービス プリンシパルによって表され、アプリケーションにアクセスする必要があるユーザーが他にいない場合は、次のセクションに進み、アクセス レビューを使用して既存のアクセスをレビューし削除します。
- それ以外の場合は、この記事の「エンタイトルメント管理を使用してアクセスを管理する」のセクションに進みます。

#### アプリ ロールの割り当てのアクセス レビューを実施し、既存のアクセスを確認および削除する。

アプリケーションに複数のアプリケーション ロールがあり、複数のサービス プリンシパルで表されている場合、またはユーザーがアプリケーションへのアクセスを要求または割り当てるプロセスを用意する場合は、この記事の次のセクションに進み、エンタイトルメント管理を使用してアクセスを管理します。

既存のユーザーがアプリケーション ロールに割り当てられているので、これらの割り当ての[レビューを開始](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation#create-the-reviews)するように Microsoft Entra ID を構成できます。

1. この手順では、全体管理者または ID ガバナンス管理者ロールに属している必要があります。
2. [グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するガイドの指示に従って、アプリケーションのロール割り当てのレビューを作成します。 完了時に結果を適用するようにレビューを構成します。 PowerShell で [Identity Governance の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュールの `New-MgIdentityGovernanceAccessReviewDefinition` コマンドレットを使ってアクセス レビューを作成することができます。 詳細については、 [例](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-post-definitions?view=graph-rest-1.0&tabs=powershell#examples&preserve-view=true) を参照してください。

    注

    アクセス レビューの作成時にレビュー判断ヘルパーを有効にした場合、ユーザーが Microsoft Entra ID を使用してアプリケーションに最後にサインインした日時に応じて、判断ヘルパーの推奨事項は 30 日間の間隔に基づいて決まります。
3. アクセス レビューの開始時には、レビュー担当者に入力するよう依頼してください。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[アプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。
4. レビューが開始したら、[アクセス レビューが完了する](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)まで、その進行状況を監視し、必要に応じて承認者を更新できます。 その後、レビュー担当者によってアクセスを拒否されたユーザーのアクセス権が、アプリケーションから削除されていることを確認できます。
5. レビューの作成時に自動適用を選ばなかった場合は、完了時にレビュー結果を適用する必要があります。
6. レビューの状態が **[結果を適用済み]** に変わるまで待ちます。 拒否されたユーザーが存在する場合は、そのアプリケーション ロールの割り当てが数分以内に削除されることが予想されます。
7. 結果が適用されると、Microsoft Entra ID は、アプリケーションから拒否されたユーザーのプロビジョニング解除を開始します。 [ユーザーのプロビジョニングにかかる時間のガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user#how-long-will-it-take-to-provision-users)に基づいて、Microsoft Entra プロビジョニングが拒否されたユーザーのプロビジョニング解除を開始するまで待ちます。 ポータルまたは [Graph API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/check-status-user-account-provisioning) を使って[プロビジョニングの状態](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api#monitor-the-provisioning-job-status)を監視し、拒否されたすべてのユーザーが正常に削除されたことを確認します。

    プロビジョニングを解除されたユーザーが表示されない場合は、[ユーザーがプロビジョニングされていない問題に関するトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-config-problem-no-users-provisioned)を確認してください。 プロビジョニング状態にエラーが表示され、オンプレミス アプリケーションにプロビジョニングしている場合は、[オンプレミス アプリケーションのプロビジョニングに関するトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ecma-troubleshoot)を確認してください。

既存のアクセスが確認されたことを確認するベースラインが作成されたので、次のセクションでエンタイトルメント管理を構成し、新しいアクセス要求を有効にすることができます。

#### エンタイトルメント管理を使用してアクセスを管理する

アプリケーション ロールごとに異なるレビュー担当者を指定する場合、アプリケーションが複数のサービス プリンシパルによって表される場合、またはユーザーがアプリケーションへのアクセスを要求する、または割り当てを受けるプロセスを用意する場合など、その他の状況では、アプリケーション ロールごとに[アクセス パッケージ](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/tutorial-entitlement-management)で Microsoft Entra ID を構成することができます。 各アクセス パッケージには、そのアクセス パッケージに対して行われる割り当ての定期的なレビューのポリシーを設定することができます。 アクセス パッケージとポリシーを作成したら、既存のアプリケーション ロールの割り当てを持つユーザーをアクセス パッケージに割り当てて、アクセス パッケージを介して割り当てを確認できるようにします。

このセクションでは、アプリ ロールの割り当てを含むアクセス パッケージの割り当てのレビュー用に Microsoft Entra エンタイトルメント管理を構成し、ユーザーがアプリケーションのロールへのアクセスを要求できるように追加のポリシーを構成します。

1. このステップを行うには、グローバル管理者または ID ガバナンス管理者ロールに属しているか、または[カタログ作成者として委任](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog)されていてアプリケーションの所有者である必要があります。
2. アプリケーション ガバナンス シナリオのカタログがまだない場合は、Microsoft Entra エンタイトルメント管理で [\[カタログの作成\]](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create) を行ってください。 PowerShell スクリプトを使用して、PowerShell を使ったカタログの作成に示すように、各カタログを 作成できます。
3. カタログに必要なリソースを設定するには、アプリケーションと、アプリケーションが依存するすべての Microsoft Entra グループを[そのカタログ内のリソースとして](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog)追加します。 PowerShell スクリプトを使用して、カタログに各リソース 追加できます。次に示すように、アプリケーションをリソースとしてカタログに追加 。
4. アプリケーションごとに、またそれらのアプリケーションのロールまたはグループごとに、そのロールまたはグループをリソースとして含む[アクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)します。 これらのアクセス パッケージを設定するこの段階では、各アクセス パッケージの最初のアクセス パッケージ割り当てポリシーを、[直接割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#none-administrator-direct-assignments-only)のポリシーとして構成します。これによって管理者のみがそのポリシーに割り当てを作成できるようにし、既存ユーザーのアクセス レビュー要件（ある場合）を設定して、アクセスが無期限に続かないようにします。 アクセス パッケージが多数ある場合は、[1 つのロールを持つアプリケーションのアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-an-access-package-by-using-microsoft-powershell)方法に関するページに示すように、PowerShell スクリプトを使用して[カタログ内に各アクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#create-an-access-package-in-entitlement-management-for-an-application-with-a-single-role-using-powershell)ことができます。
5. アクセスパッケージごとに、そのロールまたはグループのメンバーであるアプリケーションの既存ユーザーを、アクセスパッケージとその直接割り当てポリシーに割り当てます。 [既存のユーザーの割り当てを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)方法に関するページに示すように、Microsoft Entra 管理センターを使用してアクセス パッケージに[直接ユーザーを割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#assign-a-user-to-an-access-package-with-powershell)か、Graph または [PowerShell](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-assignments-of-existing-users-who-already-have-access-to-the-application) を使用して一括で割り当てることができます。
6. アクセス パッケージの割り当てポリシーでアクセス レビューを構成した場合は、アクセス レビューが開始されたら、レビュー担当者に入力を依頼します。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこでアクセス パッケージの割り当てをレビューします。 レビューを完了したときに、拒否されたユーザーが存在する場合は、そのアプリケーション ロールの割り当てが数分以内に削除されることが予想されます。 その後、Microsoft Entra ID は、アプリケーションから拒否されたユーザーのプロビジョニング解除を開始します。 [ユーザーのプロビジョニングにかかる時間のガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user#how-long-will-it-take-to-provision-users)に基づいて、Microsoft Entra プロビジョニングが拒否されたユーザーのプロビジョニング解除を開始するまで待ちます。 ポータルまたは [Graph API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/check-status-user-account-provisioning) を使って[プロビジョニングの状態](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-configuration-api#monitor-the-provisioning-job-status)を監視し、拒否されたすべてのユーザーが正常に削除されたことを確認します。
7. [職務の分離](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)要件がある場合は、互換性のないアクセス パッケージまたは既存のグループをアクセス パッケージ用に構成します。 シナリオで職務の分離チェックをオーバーライドする機能が必要な場合は、[それらのオーバーライド シナリオ用に追加のアクセス パッケージを設定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#configuring-multiple-access-packages-for-override-scenarios)することもできます。
8. アクセス権をまだ持っていないユーザーがアクセスを要求できるようにする場合は、各アクセス パッケージでユーザーがアクセスを要求するための追加のアクセス パッケージ割り当てポリシー[を作成してください](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#open-an-existing-access-package-and-add-a-new-policy-with-different-request-settings)。 そのポリシーで承認と定期的なアクセス レビューの要件を構成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-integrate"} -->
## ID ガバナンスのためにアプリケーションを統合し、レビューされたアクセスのベースラインを確立する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate
- Summary: Microsoft Entra ID Governance を使うと、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。  ID ガバナンス シナリオでは、既存のビジネス クリティカルなサード パーティのオンプレミスおよびクラウドベースのアプリケーションを Microsoft Entra ID と統合できます。

アプリケーションへのアクセス権 [を](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define) 持つ必要があるユーザーのポリシーを確立したら、 [アプリケーションを Microsoft Entra ID に接続](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-application-management) し、それらのアプリケーションへのアクセスを管理するための [ポリシーを展開](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy) できます。

Microsoft Entra ID ガバナンスは、SAP R/3、SAP S/4HANA、OpenID Connect、SAML、SCIM、SQL、LDAP、SOAP、REST などの [標準](https://learn.microsoft.com/ja-jp/entra/architecture/auth-sync-overview) を使用する多くのアプリケーションと統合できます。 これらの標準を使用すると、組織が開発したアプリケーションなど、多くの一般的な SaaS アプリケーションとオンプレミス アプリケーションで Microsoft Entra ID を使用できます。 この展開計画では、アプリケーションを Microsoft Entra ID に接続し、そのアプリケーションで ID ガバナンス機能を使用できるようにする方法について説明します。

アプリケーションに Microsoft Entra ID ガバナンスを使用するには、まずアプリケーションを Microsoft Entra ID と統合し、ディレクトリで表す必要があります。 アプリケーションを Microsoft Entra ID と統合するには、次の 2 つの要件のいずれかを満たす必要があります。

- アプリケーションが、フェデレーション SSO を Microsoft Entra ID に依存し、Microsoft Entra ID が認証トークンの発行を制御します。 Microsoft Entra ID がアプリケーションの唯一の ID プロバイダーである場合、Microsoft Entra ID でアプリケーションのいずれかのロールに割り当てられているユーザーのみがアプリケーションにサインインできます。 アプリケーション ロールの割り当てを失ったユーザーは、アプリケーションにサインインするための新しいトークンを取得できなくなります。
- アプリケーションが、Microsoft Entra ID によってアプリケーションに提供されるユーザーまたはグループの一覧に依存します。 このフルフィルメントは、SCIM などのプロビジョニング プロトコル、Microsoft Graph を介して Microsoft Entra ID を照会するアプリケーション、または AD Kerberos を使用してユーザーのグループ メンバーシップを取得するアプリケーションによって実行できます。

アプリケーションが Microsoft Entra ID に依存していない場合など、アプリケーションに対してこれらの条件の両方が満たされていない場合でも、ID ガバナンスを使用できます。 ただし、条件を満たさずに ID ガバナンスを使用する場合は、いくつかの制限が存在する可能性があります。 たとえば、Microsoft Entra ID に含まれていないユーザーや、Microsoft Entra ID のアプリケーション ロールに割り当てられていないユーザーは、アプリケーション ロールに割り当てるまで、アプリケーションのアクセス レビューに含まれません。 詳細については、 [アプリケーションへのユーザーのアクセスのアクセス レビューの準備を](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)参照してください。

### 承認されたユーザーのみがアプリケーションにアクセスできるように、アプリケーションを Microsoft Entra ID と統合する

アプリケーション プロセスの統合は、ユーザー認証に Microsoft Entra ID に依存するようにアプリケーションを構成し、フェデレーション シングル サインオン (SSO) プロトコル接続を使用して、プロビジョニングを追加すると開始されます。 SSO に最もよく使用されるプロトコルは、 [SAML と OpenID Connect です](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)。 [アプリケーション認証を検出して Microsoft Entra ID に移行](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migrate-adfs-apps-phases-overview)するためのツールとプロセスの詳細を確認できます。

次に、アプリケーションがプロビジョニング プロトコルを実装する場合は、ユーザーがアクセス権を付与されたとき、またはユーザーのアクセス権が削除されたときに Microsoft Entra ID がアプリケーションに通知できるように、ユーザーをアプリケーションにプロビジョニングするように Microsoft Entra ID を構成する必要があります。 これらのプロビジョニング シグナルにより、管理者に任せていた従業員が作成したコンテンツを再割り当てするなど、アプリケーションで自動修正を行うことができます。

1. [アプリケーションがエンタープライズ アプリケーションの一覧またはアプリ登録の](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/view-applications-portal)[一覧](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に含まれているかどうかを確認します。 アプリケーションがテナントに既に存在する場合は、このセクションの手順 5 に進みます。
2. アプリケーションがテナントにまだ登録されていない SaaS アプリケーションの場合は、フェデレーション SSO 用に統合できる [アプリケーション ギャラリー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/overview-application-gallery) で使用可能なアプリケーションを確認します。 ギャラリー内にある場合は、チュートリアルを使用して、アプリケーションを Microsoft Entra ID と統合します。

    1. [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list)に従って、Microsoft Entra ID を使用してフェデレーション SSO 用にアプリケーションを構成します。
    2. アプリケーションがプロビジョニングをサポートしている場合は、プロビジョニング [用にアプリケーションを構成します](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/configure-automatic-user-provisioning-portal)。
    3. 完了したら、この記事の次のセクションに進んでください。 SaaS アプリケーションがギャラリーにない場合は、 [SaaS ベンダーにオンボードを依頼](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/v2-howto-app-gallery-listing)します。
3. これがプライベート またはカスタム アプリケーションの場合は、アプリケーションの場所と機能に基づいて、最も適切なシングル サインオン統合を選択することもできます。

    - このアプリケーションが SAP Business Technology Platform (BTP) 上にある場合は、Microsoft Entra と SAP Cloud Identity Services の統合を構成します。 詳細については、 [Microsoft Entra SSO と SAP BTP の統合](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-tutorial) と [SAP BTP へのアクセスの管理に関するページを](https://community.sap.com/t5/technology-blogs-by-members/identity-and-access-management-with-microsoft-entra-part-i-managing-access/ba-p/13873276)参照してください。
    - このアプリケーションがパブリック クラウドにあり、シングル サインオンをサポートしている場合は、Microsoft Entra ID からアプリケーションに直接シングル サインオンを構成します。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | OpenID Connect | [OpenID Connect OAuth アプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/openidoauth-tutorial) |
        | SAML 2.0 | アプリケーションを登録し、[Microsoft Entra ID の SAML エンドポイントと証明書](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-protocol-reference)を使用してアプリケーションを構成する |
        | SAML 1.1 | [SAML ベースのアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saml-tutorial) |
    - これが SAP GUI を使用する SAP アプリケーションの場合は、SAP [Secure Login Service との統合](https://community.sap.com/t5/technology-blogs-by-members/sap-gui-mfa-with-microsoft-entra-part-i-integration-with-sap-secure-login/ba-p/13605383) または Microsoft Entra Private Access との統合を使用して、シングル サインオン用 [に Microsoft Entra を統合](https://community.sap.com/t5/technology-blogs-by-members/sap-gui-mfa-with-microsoft-entra-part-ii-integration-with-microsoft-entra/ba-p/13691141)します。
    - それ以外の場合、これがシングル サインオンをサポートするオンプレミスまたは IaaS でホストされているアプリケーションの場合は、アプリケーション プロキシを介して Microsoft Entra ID からアプリケーションへのシングル サインオンを構成します。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | SAML 2.0 | [アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)をデプロイし、[SAML SSO](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/conceptual-sso-apps) 用にアプリケーションを構成する |
        | 統合 Windows 認証 (IWA) | [アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)をデプロイし、[統合 Windows 認証 SSO 用に](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/how-to-configure-sso-with-kcd)アプリケーションを構成し、プロキシ経由を除くアプリケーションのエンドポイントへのアクセスを禁止するファイアウォール規則を設定します。 |
        | ヘッダーベースの認証 | [アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)をデプロイし、[ヘッダーベースの SSO](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/application-proxy-configure-single-sign-on-with-headers) 用にアプリケーションを構成する |
4. アプリケーションが SAP BTP 上にある場合は、Microsoft Entra グループを使用して各ロールのメンバーシップを維持できます。 グループを BTP ロール コレクションに割り当てる方法の詳細については、 [SAP BTP へのアクセスの管理を](https://community.sap.com/t5/technology-blogs-by-members/identity-and-access-management-with-microsoft-entra-part-i-managing-access/ba-p/13873276)参照してください。
5. アプリケーションに複数のロールがある場合、各ユーザーはアプリケーションに 1 つのロールしか持っていなくても、アプリケーションは Microsoft Entra ID に依存して、アプリケーションにサインインするユーザーの要求としてユーザーの単一のアプリケーション固有のロールを送信し、アプリケーションの Microsoft Entra ID でそれらのアプリ ロールを構成してから、各ユーザーをアプリケーション ロールに割り当てます。 [アプリ ロール UI](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#app-roles-ui) を使用して、これらのロールをアプリケーション マニフェストに追加できます。 Microsoft 認証ライブラリを使用している場合は、アプリケーション内のアプリ ロールを使用してアクセス制御を行う方法の [コード サンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code) があります。 ユーザーが複数のロールを同時に持つことができる場合は、アクセス制御にアプリ マニフェストのアプリ ロールを使用する代わりに、トークン要求または Microsoft Graph を介して使用できるセキュリティ グループを確認するアプリケーションを実装できます。
6. アプリケーションがプロビジョニングをサポートしている場合は、割り当てられたユーザーとグループの Microsoft Entra ID からそのアプリケーションへの [プロビジョニングを構成](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/configure-automatic-user-provisioning-portal) します。 これがプライベート またはカスタム アプリケーションの場合は、アプリケーションの場所と機能に基づいて、最も適切な統合を選択することもできます。

    - このアプリケーションが SAP Cloud Identity Services に依存している場合は、SCIM 経由で SAP Cloud Identity Services へのユーザーのプロビジョニングを構成します。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | SAP Cloud Identity Services | [SAP Cloud Identity Services にユーザーをプロビジョニングするように Microsoft Entra ID を構成する](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial) |
    - このアプリケーションがパブリック クラウドにあり、SCIM をサポートしている場合は、SCIM 経由でユーザーのプロビジョニングを構成します。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | SCIM | [ユーザー プロビジョニング用](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups)に SCIM を使用してアプリケーションを構成する |
    - このアプリケーションで AD を使用する場合は、グループの書き戻しを構成し、Microsoft Entra ID で作成されたグループを使用するようにアプリケーションを更新するか、Microsoft Entra ID で作成されたグループをアプリケーションの既存の AD セキュリティ グループに入れ子にします。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | Kerberos | AD への Microsoft Entra Cloud Sync [グループ ライトバックを構成し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)、Microsoft Entra ID でグループを作成し、 [それらのグループを AD に書き込む](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback) |
    - それ以外の場合、これがオンプレミスまたは IaaS でホストされているアプリケーションであり、AD と統合されていない場合は、SCIM を介して、またはアプリケーションの基になるデータベースまたはディレクトリに対して、そのアプリケーションへのプロビジョニングを構成します。

        | アプリケーションのサポート | 次のステップ |
        | --- | --- |
        | SCIM | [オンプレミスの SCIM ベースのアプリのプロビジョニング エージェントを使用してアプリケーションを構成する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning) |
        | SQL データベースに格納されているローカル ユーザー アカウント | [オンプレミスの SQL ベースのアプリケーションのプロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure)を使用してアプリケーションを構成する |
        | LDAP ディレクトリに格納されているローカル ユーザー アカウント | [オンプレミス LDAP ベースのアプリケーションのプロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)を使用してアプリケーションを構成する |
        | SOAP または REST API を使用して管理されるローカル ユーザー アカウント | [Web サービス コネクタを使用してプロビジョニング エージェントを使用してアプリケーションを構成する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector) |
        | MIM コネクタを使用して管理されるローカル ユーザー アカウント | カスタム コネクタを使用して [プロビジョニング エージェントを使用してアプリケーションを構成する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-custom-connector) |
        | NetWeaver AS ABAP 7.0 以降を使用した SAP ECC | [SAP ECC で構成された Web サービス コネクタを使用してプロビジョニング エージェントを使用](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure)してアプリケーションを構成する |
7. アプリケーションで Microsoft Graph を使用して Microsoft Entra ID のグループにクエリを実行する場合は、テナントから読み取るための適切なアクセス許可をアプリケーションに [付与することを同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience) します。
8. アプリケーションへのアクセス **が許可されるのは、アプリケーションに割り当てられているユーザーに対してのみ設定します**。 この設定により、条件付きアクセス ポリシーが有効になる前に、ユーザーが誤って MyApps にアプリケーションを表示したり、アプリケーションにサインインしたりできなくなります。

### 最初のアクセス レビューを実行する

これが組織が以前に使用したことがない新しいアプリケーションであるため、既存のアクセス権を持っていない場合、またはこのアプリケーションのアクセス レビューを既に実行している場合は、 [次のセクション](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy)に進みます。

ただし、アプリケーションが既に環境内にある場合、ユーザーは過去に手動プロセスまたは帯域外プロセスを通じてアクセス権を取得している可能性があります。 これらのユーザーを確認して、アクセスがまだ必要であり、適切であることを確認する必要があります。 より多くのユーザーがアクセスを要求できるようにするポリシーを有効にする前に、アプリケーションへのアクセス権を既に持っているユーザーのアクセス レビューを実行することをお勧めします。 このレビューでは、すべてのユーザーが少なくとも 1 回レビューされ、継続的なアクセスが承認されていることを確認するベースラインが設定されます。

1. [「アプリケーションへのユーザーのアクセスのアクセス レビューの準備」の手順に](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)従います。
2. アプリケーションが Microsoft Entra ID または AD を使用していなかったが、プロビジョニング プロトコルをサポートしている場合、または基になる SQL または LDAP データベースがある場合は、既存のユーザーを取り込み、アプリケーション [ロールの割り当てを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users) します。
3. アプリケーションで Microsoft Entra ID または AD が使用されておらず、プロビジョニング プロトコルがサポートされていない場合は、 [アプリケーションからユーザーの一覧を取得し、それぞれのアプリケーション ロールの割り当てを作成します](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-not-provisioned-users)。
4. アプリケーションで AD セキュリティ グループを使用していた場合は、それらのセキュリティ グループのメンバーシップを確認する必要があります。
5. アプリケーションに独自のディレクトリまたはデータベースがあり、プロビジョニング用に統合されていない場合は、レビューが完了したら、アプリケーションの内部データベースまたはディレクトリを手動で更新して、拒否されたユーザーを削除する必要があります。
6. アプリケーションが AD セキュリティ グループを使用していて、それらのグループが AD で作成された場合、レビューが完了したら、AD グループを手動で更新して、拒否されたユーザーのメンバーシップを削除する必要があります。 その後、自動的に削除されたアクセス権を拒否するには、Microsoft Entra ID で作成され、Microsoft [Entra ID に書き戻](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)された AD グループを使用するようにアプリケーションを更新するか、AD グループから Microsoft Entra グループにメンバーシップを移動し、 [書き戻されたグループを AD グループの唯一のメンバーとして入れ子にすることができます](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)。
7. レビューが完了し、アプリケーションアクセスが更新されたら、またはアクセス権を持つユーザーがいない場合は、次の手順に進み、アプリケーションの条件付きアクセスとエンタイトルメント管理ポリシーを展開します。

カスタム データ提供リソース (プレビュー) を使用して、アクセス レビューの直前にアクセス データをアップロードすることで、Microsoft Entra ID アクセス レビューにアプリケーションからのアクセス権を含めることができます。 詳細については、「 [カタログ ユーザーのアクセス レビュー (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews)を参照してください。

既存のアクセスが確認されたことを確認するベースラインが作成されたので、継続的なアクセスと新しいアクセス要求に対する [組織のポリシーを展開](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy) できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-not-provisioned-users"} -->
## Microsoft Entra ID のプロビジョニングをサポートしないアプリケーションの既存のユーザーを Microsoft PowerShell を使用して管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-not-provisioned-users
- Summary: 特定のアプリケーションのアクセス レビュー キャンペーンを成功させるための計画には、そのアプリケーションのいずれかのユーザーに Microsoft Entra ID から派生していないアクセス権があるかどうかを識別することが含まれます。  アプリケーションがプロビジョニングをサポートしていない場合、そのアプリケーション用にアプリケーション ロールの割り当てを作成し、レビューが完了したら変更一覧を作成する必要があります。

アクセス レビューなどの Microsoft Entra ID ガバナンス機能でアプリケーションを使用する前に、既存のユーザーとアプリケーションのアクセス権を Microsoft Entra ID に設定する必要がある 4 つの一般的なシナリオ [があります](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)。

- アプリケーションが独自の ID プロバイダーを使用した後に Microsoft Entra ID に移行された場合
- Microsoft Entra ID を唯一の ID プロバイダーとして使用しないアプリケーション
- アプリケーションが ID プロバイダーとして Microsoft Entra ID を使用しておらず、プロビジョニングもサポートしていない
- アプリケーションは、Id プロバイダーとして Microsoft Entra ID を使用し、ユーザーに対する追加のアクセス権を持っています

最初の 2 つのシナリオ (アプリケーションがプロビジョニングをサポートしている、または LDAP ディレクトリ、SQL データベースを使っている、SOAP または REST API がある、または ID プロバイダーとして Microsoft Entra ID を利用している) の詳細については、記事「[アプリケーションの既存のユーザーを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users)」を参照してください。 この記事では、これらのカテゴリのアプリケーションの既存ユーザーに対して ID ガバナンス機能を使う方法について説明します。

この記事では、3 つ目のシナリオについて説明します。 一部のレガシ アプリケーションでは、他の ID プロバイダーまたはローカル資格情報認証をアプリケーションから削除したり、それらのアプリケーションのプロビジョニング プロトコルのサポートを有効にしたりできない場合があります。 このようなアプリケーションの場合、Microsoft Entra ID を使用してそのアプリケーションにアクセスできるユーザーをレビューしたり、そのアプリケーションからだれかのアクセス権を削除したりするには、アプリケーション ユーザーを表す割り当てを Microsoft Entra ID 内に作成する必要があります。 この記事では、ID プロバイダーとして Microsoft Entra ID を使用せず、プロビジョニングをサポートしていないアプリケーションのシナリオについて説明します。

4 番目のシナリオの詳細については、 [カタログ ユーザー アクセス レビュー (プレビュー) のカタログにカスタム データ提供リソースを含める](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews)を参照してください。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### 用語

この記事では、[Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)を使用して、アプリケーション ロールの割り当てを管理するためのプロセスを示しています。 ここでは、次の Microsoft Graph の用語を使用しています。

[Image: Microsoft Graph の用語を示す図。]

Microsoft Entra ID では、サービス プリンシパル (`ServicePrincipal`) は、特定の組織のディレクトリ内のアプリケーションを表します。 `ServicePrincipal` には、アプリケーションがサポートするロール (`AppRoles` など) を一覧表示する `Marketing specialist` という名前のプロパティがあります。 `AppRoleAssignment` はユーザーをサービス プリンシパルにリンクし、そのユーザーのそのアプリケーションでのロールを指定します。

ユーザーにアプリケーションへの期間限定のアクセス権を付与するために、[Microsoft Entra エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)アクセス パッケージを使用することもできます。 エンタイトルメント管理では、`AccessPackage` に 1 つ以上のリソース ロール (複数のサービス プリンシパルの可能性もあります) が含まれています。 `AccessPackage` には、アクセス パッケージへのユーザーの割り当て (`Assignment`) も含まれています。

アクセス パッケージへのユーザーの割り当てを作成すると、Microsoft Entra エンタイトルメント管理によって、各アプリケーションへのユーザーの必要な `AppRoleAssignment` インスタンスが自動的に作成されます。 詳細については、PowerShell を使用してアクセス パッケージを作成する方法を示す、[Microsoft Entra エンタイトルメント管理でリソースへのアクセスを管理する](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/tutorial-entitlement-management)方法に関するページ参照してください。

### 開始する前に

- テナントには次のいずれかのライセンスが必要です。

    - Microsoft Entra ID P2 または Microsoft Entra ID Governance
    - Enterprise Mobility + Security E5 ライセンス
- 適切な管理者ロールを持っている必要があります。 これらの手順を初めて実行している場合は、テナントでの Microsoft Graph PowerShell の使用を認可するグローバル管理者ロールが必要です。
- アプリケーションには、テナント内のサービス プリンシパルが必要です。 サービス プリンシパルがまだ存在しない場合は、それを表すアプリケーションを Microsoft Entra ID に登録します。

### アプリケーションから既存のユーザーを収集する

すべてのユーザーが確実に Microsoft Entra ID に記録されるようにするための最初の手順は、アプリケーションにアクセスできる既存のユーザーのリストを収集することです。

アプリケーションによっては、現在のユーザーの一覧をデータ ストアからエクスポートするための組み込みのコマンドを備えている場合があります。 その他、アプリケーションが外部のディレクトリまたはデータベースに依存する場合もあります。

一部の環境では、アプリケーションが、Microsoft Entra ID へのアクセスを管理するために適さないネットワーク セグメントまたはシステムに配置されていることがあります。 このシステムに Microsoft Graph PowerShell コマンドレットがインストールされていないか、または Microsoft Entra ID への接続がない場合は、ユーザーのリストを含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。

このセクションでは、コンマ区切り値 (CSV) ファイル内のユーザーの一覧を取得する 4 つの方法について説明します。

- LDAP ディレクトリから
- SQL Server データベースから
- 別の SQL ベースのデータベースから
- SAP Cloud Identity Services から

#### LDAP ディレクトリを使用するアプリケーションから既存のユーザーを収集する

このセクションは、Microsoft Entra ID に対して認証されないユーザーの基になるデータ ストアとして LDAP ディレクトリを使用するアプリケーションに適用されます。 Active Directory などの多くの LDAP ディレクトリには、ユーザーの一覧を出力するコマンドが含まれています。

1. そのディレクトリ内のユーザーのうちのどれだけが、アプリケーションのユーザーとしてのスコープ内に存在するかを識別します。 この選択は、アプリケーションの構成によって異なります。 一部のアプリケーションでは、LDAP ディレクトリに存在するすべてのユーザーが有効なユーザーとなります。 他のアプリケーションでは、ユーザーが特定の属性を持っているか、またはそのディレクトリ内のグループのメンバーであることが必要な場合もあります。
2. ディレクトリからそのユーザーのサブセットを取得するコマンドを実行します。 その出力には、Microsoft Entra ID との照合に使用されるユーザーの属性が必ず含まれるようにしてください。 これらの属性の例には、従業員 ID、アカウント名、電子メール アドレスなどがあります。

    たとえば、次のコマンドでは、LDAP ディレクトリ内のすべてのユーザーの `userPrincipalName` 属性を含む CSV ファイルを現在のファイル システム ディレクトリ内に生成します。

    ```powershell
    $out_filename = ".\users.csv"
    csvde -f $out_filename -l userPrincipalName,cn -r "(objectclass=person)"
    ```
3. 必要に応じて、ユーザーの一覧を含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。
4. 引き続き、この記事の後の方にある「Microsoft Entra ID にアプリケーションのユーザーに一致するユーザーが存在することを確認する」セクションを参照してください。

#### SQL Server ウィザードを使用してアプリケーションのデータベース テーブルから既存のユーザーを収集する

このセクションは、基になるデータ ストアとして SQL Server を使用するアプリケーションに適用されます。

まず、テーブルからユーザーの一覧を取得します。 ほとんどのデータベースは、テーブルの内容を CSV ファイルなどの標準ファイル形式にエクスポートする方法を提供しています。 アプリケーションで SQL Server データベースが使用されている場合は、SQL Server インポートおよびエクスポート ウィザードを使用して、データベースの一部をエクスポートすることができます。 データベース用のユーティリティがない場合は、次のセクションで説明されているように、PowerShell で ODBC ドライバーを使用できます。

1. SQL Server がインストールされているシステムにログインします。
2. **SQL Server 2019 のインポートとエクスポー (64 ビット)** またはデータベース用の同等のツールを開きます。
3. ソースとして既存のデータベースを選択します。
4. 変換先として、**フラットファイル変換先** を選択します。 ファイル名を指定し、**[コード ページ]** 値を **[65001 (UTF-8)]** に変更します。
5. ウィザードを完了し、すぐに実行するオプションを選択します。
6. 実行が完了するまで待ちます。
7. 必要に応じて、ユーザーの一覧を含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。
8. 引き続き、この記事の後の方にある「Microsoft Entra ID にアプリケーションのユーザーに一致するユーザーが存在することを確認する」セクションを参照してください。

#### PowerShell を使用してアプリケーションのデータベース テーブルから既存のユーザーを収集する

このセクションは、基になるデータ ストアとして別の SQL データベースを使用するアプリケーションに適用されます。そこでは、[ECMA Connector Host](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure) を使用して、そのアプリケーションにユーザーをプロビジョニングしています。 プロビジョニング エージェントがまだ構成されていない場合は、そのガイドを使用して、このセクションで使用する DSN 接続ファイルを作成します。

1. プロビジョニング エージェントがインストールされている、またはインストールする予定のシステムにログインします。
2. PowerShell を開きます。
3. データベース システムに接続するための接続文字列を構築します。

    接続文字列のコンポーネントは、データベースの要件によって異なります。 SQL Server を使用している場合は、[DSN と接続文字列のキーワードと属性の一覧](https://learn.microsoft.com/ja-jp/sql/connect/odbc/dsn-connection-string-attribute)を参照してください。

    別のデータベースを使用している場合は、そのデータベースに接続するための必須キーワードを含める必要があります。 たとえば、データベースで DSN ファイルの完全修飾パス名、ユーザー ID、パスワードを使用している場合は、次のコマンドを使用して接続文字列を作成します。

    ```powershell
    $filedsn = "c:\users\administrator\documents\db.dsn"
    $db_cs = "filedsn=" + $filedsn + ";uid=p;pwd=secret"
    ```
4. 次のコマンドを使用して、データベースへの接続を開き、接続文字列を指定します。

    ```powershell
    $db_conn = New-Object data.odbc.OdbcConnection
    $db_conn.ConnectionString = $db_cs
    $db_conn.Open()
    ```
5. データベース テーブルからユーザーを取得する SQL クエリを作成します。 アプリケーションのデータベース内のユーザーを Microsoft Entra ID 内のユーザーと照合するために使用される列を必ず含めてください。 これらの列には、従業員 ID、アカウント名、電子メール アドレスなどが含まれることがあります。

    たとえば、ユーザーが列 `USERS` と `name` を含む `email` という名前のデータベース テーブル内に保持されている場合は、次のコマンドを入力します。

    ```powershell
    $db_query = "SELECT name,email from USERS"
    
    ```
6. このクエリを接続経由でデータベースに送信します。

    ```powershell
    $result = (new-object data.odbc.OdbcCommand($db_query,$db_conn)).ExecuteReader()
    $table = new-object System.Data.DataTable
    $table.Load($result)
    ```

    その結果は、クエリから取得されたユーザーを表す行の一覧です。
7. 結果を CSV ファイルに書き込みます。

    ```powershell
    $out_filename = ".\users.csv"
    $table.Rows | Export-Csv -Path $out_filename -NoTypeInformation -Encoding UTF8
    ```
8. このシステムに Microsoft Graph PowerShell コマンドレットがインストールされていないか、または Microsoft Entra ID への接続がない場合は、ユーザーのリストを含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。

#### SAP Cloud Identity Services から既存のユーザーを収集する

このセクションは、ユーザー プロビジョニングの基となるサービスとして SAP Cloud Identity Services を使う SAP アプリケーションに適用されます。

1. 試用の場合は、SAP Cloud Identity Services 管理コンソール、`https://<tenantID>.accounts.ondemand.com/admin`、または `https://<tenantID>.trial-accounts.ondemand.com/admin` にサインインします。
2. **[ユーザーと認可] &gt; [ユーザーのエクスポート]** に移動します。
3. Microsoft Entraユーザーを SAP のユーザーと照合するために必要なすべての属性を選択します。 これには、SAP システムで使っている可能性のある `SCIM ID`、`userName`、`emails`、その他の属性が含まれます。
4. **[エクスポート]** を選択し、ブラウザーが CSV ファイルをダウンロードするまで待ちます。
5. このシステムに Microsoft Graph PowerShell コマンドレットがインストールされていないか、または Microsoft Entra ID への接続がない場合は、ユーザーのリストを含む CSV ファイルを [Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph)がインストールされているシステムに転送します。

### Microsoft Entra ID にアプリケーションのユーザーに一致するユーザーが存在することを確認する

これで、アプリケーションから取得されたすべてのユーザーのリストが用意できたので、アプリケーションのデータ ストアのユーザーを Microsoft Entra ID 内のユーザーと照合します。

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

    SAP Cloud Identity Services を使用している場合、既定のマッピングは SAP SCIM 属性 `userName` と Microsoft Entra ID 属性 `userPrincipalName` です。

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

### アプリケーションを登録する

アプリケーションが既に Microsoft Entra ID に登録されている場合は、次の手順に進みます。

お使いのアカウントには、Microsoft Entra ID でアプリケーションを管理するためのアクセス許可が必要です。 次の Microsoft Entra ロールには、いずれも必要なアクセス許可が含まれています。

- [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)
- [アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)
- [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)

1. アプリケーションとサービス プリンシパルを作成します。

    たとえば、エンタープライズ アプリケーションの名前が `CORPDB1` である場合は、次のコマンドを入力します。

    ```powershell
    $azuread_app_name = "CORPDB1"
    $azuread_app = New-MgApplication -DisplayName $azuread_app_name
    $azuread_sp = New-MgServicePrincipal -DisplayName $azuread_app_name -AppId $azuread_app.AppId
    ```
2. アプリケーションにロールを追加し、割り当てを確認できるように、Microsoft Entra ID と統合済みであることを示すタグをアプリケーションに付けます。 たとえば、ロール名が `General` である場合は、次の PowerShell コマンドでその値を指定します。

    ```powershell
    $ar0 = New-Object Microsoft.Graph.PowerShell.Models.MicrosoftGraphAppRole
    $ar0.AllowedMemberTypes += "User"
    $ar0.Description = "General role"
    $ar0.DisplayName = "General"
    $ar0.id = New-Guid
    $ar0.IsEnabled = $true
    $ar0.Value = "General"
    $ara = @()
    $ara += $ar0
    
    $azuread_app_tags = @()
    $azuread_app_tags += "WindowsAzureActiveDirectoryIntegratedApp"
    
    $azuread_app_update = Update-MgApplication -ApplicationId $azuread_app.Id -AppRoles $ara -Tags $azuread_app_tags
    ```

### アプリケーションにまだ割り当てられていないユーザーを確認する

前の手順では、アプリケーションのデータ ストア内のすべてのユーザーが Microsoft Entra ID のユーザーとして存在することを確認しました。 ただし、そのすべてが現在、Microsoft Entra ID でアプリケーションのロールに割り当てられているとは限りません。 そこで、次のステップでは、アプリケーション ロールに割り当てられていないユーザーがいないかを確認します。

1. アプリケーションのサービス プリンシパルのサービス プリンシパル ID を検索します。

    たとえば、エンタープライズ アプリケーションの名前が `CORPDB1` である場合は、次のコマンドを入力します。

    ```powershell
    $azuread_app_name = "CORPDB1"
    $azuread_sp_filter = "displayName eq '" + ($azuread_app_name -replace "'","''") + "'"
    $azuread_sp = Get-MgServicePrincipal -Filter $azuread_sp_filter -All
    ```
2. Microsoft Entra ID で現在アプリケーションに割り当てられているユーザーを取得します。

    これは前のコマンドで設定した `$azuread_sp` 変数に基づいています。

    ```powershell
    $azuread_existing_assignments = @(Get-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $azuread_sp.Id -All)
    ```
3. 前のセクションのユーザー ID の一覧を、現在アプリケーションに割り当てられているユーザーと比較します。

    ```powershell
    $azuread_not_in_role_list = @()
    foreach ($id in $azuread_match_id_list) {
       $found = $false
       foreach ($existing in $azuread_existing_assignments) {
          if ($existing.principalId -eq $id) {
             $found = $true; break;
          }
       }
       if ($found -eq $false) { $azuread_not_in_role_list += $id }
    }
    $azuread_not_in_role_count = $azuread_not_in_role_list.Count
    Write-Output "$azuread_not_in_role_count users in the application's data store are not assigned to the application roles."
    ```

    アプリケーション ロールに割り当てられていないユーザーの数が 0 で、すべてのユーザーがアプリケーション ロールに割り当てられていることを示している場合は、アクセス レビューを実行する前にそれ以上の変更を行う必要はありません。

    ただし、1 人以上のユーザーが現在アプリケーション ロールに割り当てられていない場合は、手順を続行して、それらをいずれかのアプリケーションのロールに追加する必要があります。
4. 残りのユーザーを割り当てるアプリケーション ロールを選択します。

    1 つのアプリケーションに複数のロールがある可能性があります。 次のコマンドを使用して、使用可能なロールを一覧表示します。

    ```powershell
    $azuread_sp.AppRoles | where-object {$_.AllowedMemberTypes -contains "User"} | ft DisplayName,Id
    ```

    一覧から適切なロールを選択し、そのロール ID を取得します。 たとえば、ロール名が `General` である場合は、次の PowerShell コマンドでその値を指定します。

    ```powershell
    $azuread_app_role_name = "General"
    $azuread_app_role_id = ($azuread_sp.AppRoles | where-object {$_.AllowedMemberTypes -contains "User" -and $_.DisplayName -eq $azuread_app_role_name}).Id
    if ($null -eq $azuread_app_role_id) { write-error "role $azuread_app_role_name not located in application manifest"}
    ```

### Microsoft Entra ID でアプリ ロールの割り当てを作成する

Microsoft Entra ID でアプリケーション内のユーザーを Microsoft Entra ID 内のユーザーと照合するには、Microsoft Entra ID でアプリケーション ロールの割り当てを作成する必要があります。

ユーザーのアプリケーション ロールの割り当てが Microsoft Entra ID に作成されており、アプリケーションがプロビジョニングをサポートしていない場合は、次のようになります

- ユーザーは、Microsoft Entra ID の外部で更新されない限り、または Microsoft Entra ID 内の割り当てが削除されるまで無期限にアプリケーション内に残ります。
- そのアプリケーションのロール割り当ての次回のレビューでは、そのユーザーがレビューに含まれます。
- アクセス レビューでユーザーが拒否された場合、そのアプリケーション ロールの割り当ては削除されます。

1. 現在ロールの割り当てがないユーザーに対してアプリケーション ロールの割り当てを作成します。

    ```powershell
    foreach ($u in $azuread_not_in_role_list) {
       $res = New-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $azuread_sp.Id -AppRoleId $azuread_app_role_id -PrincipalId $u -ResourceId $azuread_sp.Id 
    }
    ```
2. 変更が Microsoft Entra ID 内で伝達されるまで 1 分待ちます。
3. Microsoft Entra ID にクエリを実行して、ロールの割り当ての更新されたリストを取得します。

    ```powershell
    $azuread_existing_assignments = @(Get-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $azuread_sp.Id -All)
    ```
4. 前のセクションのユーザー ID の一覧を、現在アプリケーションに割り当てられているユーザーと比較します。

    ```powershell
    $azuread_still_not_in_role_list = @()
    foreach ($id in $azuread_match_id_list) {
       $found = $false
       foreach ($existing in $azuread_existing_assignments) {
          if ($existing.principalId -eq $id) {
             $found = $true; break;
          }
       }
       if ($found -eq $false) { $azuread_still_not_in_role_list += $id }
    }
    $azuread_still_not_in_role_count = $azuread_still_not_in_role_list.Count
    if ($azuread_still_not_in_role_count -gt 0) {
       Write-Output "$azuread_still_not_in_role_count users in the application's data store are not assigned to the application roles."
    }
    ```

    アプリケーション ロールに割り当てられているユーザーがいない場合は、Microsoft Entra 監査ログで前のステップのエラーを確認します。

### 適切なレビュー担当者を選択する

各アクセス レビューを作成するとき、管理者は 1 人以上のレビュー担当者を選ぶことができます。 レビュー担当者は、レビューを実行し、リソースに継続的にアクセスするユーザーを選択または削除することができます。

通常は、リソースの所有者がレビューの実行を担当します。 パターン B で統合されたアプリケーションのアクセス レビューの一環として、グループのレビューを作成する場合は、グループ所有者をレビュー担当者として選択できます。 Microsoft Entra ID のアプリケーションには所有者がいるとは限らないため、アプリケーションの所有者をレビュー担当者として選択することはできません。 代わりに、レビューを作成するときに、アプリケーション所有者の名前をレビュー担当者として指定できます。

グループまたはアプリケーションのレビューを作成するときに、[複数ステージのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#create-a-multi-stage-access-review)の作成を選ぶこともできます。 たとえば、割り当てられた各ユーザーのマネージャーがレビューの最初のステージを実行し、リソース所有者が 2 番目のステージを実行するようにできます。 こうすることで、リソース所有者は、マネージャーによって既に承認されているユーザーに集中できます。

レビューを作成する前に、テナントに十分な Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス SKU シートがあることを確認します。 また、すべてのレビュー担当者がメール アドレスを持つアクティブなユーザーであることを確認します。 アクセス レビューが始まったら、各自が Microsoft Entra ID からのメールをレビューします。 レビュー担当者がメールボックスを持っていない場合、レビュー開始時のメールまたはメール リマインダーを受け取りません。 また、Microsoft Entra ID へのサインインができないようにブロックされている場合は、レビューを実行できません。

### アプリケーション ロールの割り当てのレビューを作成する

ユーザーにアプリケーション ロールを割り当て、レビュー担当者を指定したら、Microsoft Entra ID を構成して[レビューを開始](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation#create-the-reviews)できます。

[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するガイドの指示に従って、アプリケーションのロール割り当てのレビューを作成します。 完了時に結果を適用するようにレビューを構成します。

### レビューの完了時に更新される割り当てを取得する

1. レビューが完了すると、アプリケーション ロールが割り当てられたユーザーの更新された一覧を取得できます。

    ```powershell
    $res = (Get-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $azuread_sp.Id -All)
    ```
2. 列 `PrincipalDisplayName` と `PrincipalId` には、アプリケーション ロールの割り当てを保持している各ユーザーの表示名と Microsoft Entra ユーザー ID が含まれています。

### チケット発行のためにエンタイトルメント管理と ServiceNow の統合を構成する (省略可能)

ServiceNow をお持ちの場合は、必要に応じて、Logic Apps による [エンタイトルメント管理統合](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-ticketed-provisioning) を使用して、ServiceNow チケットの自動作成を構成できます。 このシナリオでは、エンタイトルメント管理は、アクセス パッケージ割り当てを受けたユーザーの手動プロビジョニング用に ServiceNow チケットを自動的に作成できます。
<!-- /MSL-PAGE -->
