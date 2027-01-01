# Microsoft Learn — Microsoft Entra / 認証 (MFA・パスワードレス・SSPR) (part 2)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 49

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-sspr-licensing"} -->
## ライセンスセルフサービスパスワードリセット - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-licensing
- Summary: Microsoft Entra のセルフサービス パスワード リセット ライセンス要件の違いについて説明します

ユーザーがデバイスまたはアプリケーションにサインインできない場合のヘルプ デスクの呼び出しと生産性の低下を減らすために、Microsoft Entra ID のユーザー アカウントでセルフサービス パスワード リセット (SSPR) を有効にすることができます。 SSPR を構成する機能には、パスワードの変更、リセット、ロック解除、オンプレミス ディレクトリへの書き戻しが含まれます。 基本的な SSPR 機能は、Microsoft 365 Business Standard 以降およびすべての Microsoft Entra ID P1 または P2 SKU で無償で利用できます。

この記事では、セルフサービス パスワード リセットのライセンス付与と使用に関するさまざまな方法について詳しく説明します。 価格と課金の詳細については、Microsoft Entra の価格ページを参照してください。

一部のライセンスのないユーザーは技術的には SSPR にアクセスできる場合がありますが、サービスの恩恵を受ける予定のユーザーにはライセンスが必要です。

手記

一部のテナント サービスでは、現在、特定のユーザーに特典を制限することはできません。 サービス特典をライセンスを持つユーザーに制限する作業を行う必要があります。 これにより、ターゲット機能を利用できるようになると、組織のサービス中断の可能性を回避できます。

### エディションと機能を比較する

次の表は、パスワードの変更、リセット、またはオンプレミスのライトバックに関するさまざまな SSPR シナリオと、この機能を提供する SKU の概要を示しています。

| 特徴 | Microsoft Entra ID Free（無料） | Microsoft 365 Business Standard | Microsoft 365 Business Premium | Microsoft Entra ID P1 または P2 |
| --- | --- | --- | --- | --- |
| **クラウド専用のユーザー パスワード変更**Microsoft Entra ID のユーザーが自分のパスワードを知っていて、新しいものに変更する場合。 | ● | ● | ● | ● |
| **クラウドオンリー ユーザーのパスワード リセット**Microsoft Entra ID のユーザーがパスワードを忘れ、リセットする必要がある場合。 |  | ● | ● | ● |
| **オンプレミスの書き戻しを含む、ハイブリッド ユーザーのパスワードの変更またはリセット**Microsoft Entra Connect を使用してオンプレミスのディレクトリから同期された Microsoft Entra のユーザーが、パスワードを変更またはリセットし、新しいパスワードをオンプレミスに書き戻す必要がある場合。 |  |  | ● | ● |

警告

スタンドアロンの Microsoft 365 Basic および Standard ライセンス プランでは、オンプレミスのライトバックを使用した SSPR はサポートされていません。 オンプレミスの書き戻し機能には、Microsoft Entra ID P1、Premium P2、または Microsoft 365 Business Premium が必要です。

コストなどの追加のライセンス情報については、次のページを参照してください。

- [セキュリティ & コンプライアンスのための Microsoft 365 ライセンス ガイダンス](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance)
- [Microsoft Entra の価格](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)
- [Microsoft Entra の機能と能力](https://www.microsoft.com/cloud-platform/azure-active-directory-features)
- [エンタープライズ モビリティ + セキュリティ](https://www.microsoft.com/cloud-platform/enterprise-mobility-security)
- [Microsoft 365 Enterprise](https://www.microsoft.com/microsoft-365/enterprise)
- [Microsoft 365 Business](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-service-descriptions-technet-library)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-sspr-policy"} -->
## セルフサービス パスワード リセット ポリシー - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-policy
- Summary: パスワードの複雑さの要件、管理者のリセット ポリシー、パスワードの有効期限の設定など、Microsoft Entraセルフサービス パスワード リセット (SSPR) ポリシー オプションについて説明します。

Microsoft Entra ID には、パスワードの複雑さ、長さ、有効期間などの設定を定義するパスワード ポリシーがあります。 また、ユーザー名に使用できる文字と長さを定義するポリシーもあります。

セルフサービス パスワード リセット (SSPR) を使用して Microsoft Entra ID 内のパスワードを変更またはリセットする場合は、パスワード ポリシーが確認されます。 パスワードがポリシーの要件を満たしていない場合、ユーザーは再試行するように求められます。 Microsoft Entra管理者には、通常のユーザー アカウントとは異なる SSPR の使用に関するいくつかの制限があり、Microsoft Entra IDの試用版と無料版には軽微な例外があります。

この記事では、ユーザー アカウントに関連付けられたパスワード ポリシー設定と複雑さの要件について説明します。 また、PowerShell を使用してパスワードの有効期限設定を確認または設定する方法についても説明します。

### ユーザー名ポリシー

Microsoft Entra ID にサインインする必要があるユーザー アカウントはいずれも、一意のユーザー プリンシパル名 (UPN) 属性値がそのアカウントに関連付けられている必要があります。 Microsoft Entra Connect を使用して Microsoft Entra ID に同期されたオンプレミスの Active Directory ドメイン サービス環境を持つハイブリッド環境では、既定で Microsoft Entra ID UPN はオンプレミスの UPN に設定されます。

次の表は、Microsoft Entra ID に同期されているオンプレミスの Microsoft Entra ID アカウントと、Microsoft Entra ID で直接作成されたクラウド専用のユーザー アカウントの両方に適用されるユーザー名ポリシーの概要を示しています。

| プロパティ | UserPrincipalName の要件 |
| --- | --- |
| 使用できる文字 | A-Za - z0-9'。 - \_ ! #^~ |
| 使用できない文字 | ユーザー名とドメインの間以外にある '@' 文字。ピリオド文字 '.' を '@' 記号の直前に含めることはできません |
| 長さの制限 | 全体の長さは 113 文字以内にする必要があります'@' 記号の前に最大 64 文字まで可能'@' 記号の後に最大 48 文字まで可能 |

### Microsoft Entra のパスワード ポリシー

パスワード ポリシーは、Microsoft Entra ID で直接作成および管理されるすべてのユーザーおよび管理者のアカウントに適用されます。 これらのパスワード ポリシー設定の一部は変更できませんが、[Microsoft Entra のパスワード保護用のカスタム禁止パスワード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-configure-custom-password-protection)またはアカウント ロックアウト パラメーターを構成することができます。

既定では、間違ったパスワードを使用して 10 回サインインに失敗すると、アカウントはロックアウトされます。 ユーザーは 1 分間ロックされます。 さらに不正なサインインを試行すると、ロックアウト期間が長くなります。 [スマート ロックアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout)では、直近 3 つの無効なパスワード ハッシュを追跡して、同じパスワードに対するロックアウト カウンターの増分を回避します。 同じ無効なパスワードが複数回入力されても、ロックアウトされることはありません。スマート ロックアウトのしきい値と期間を定義できます。

次の Microsoft Entra パスワード ポリシー オプションが定義されています。 特に明記されていない場合、これらの設定を変更することはできません。

| プロパティ | 要件 |
| --- | --- |
| 使用できる文字 | A-Za - z0-9@ # $ % ^ & \* - \_ ! + = [ ] { } |\ : ' , . ? / ` ~ " ( ) ; &lt;&gt;空白 |
| 使用できない文字 | Unicode 文字 |
| パスワードの制限 | 8 文字以上 256 文字以下。次の 4 種類の文字のうち 3 つが必要です。- 小文字- 大文字- 数値 (0 から 9)- 記号 (上述のパスワードの制限を参照してください) |
| パスワードの有効期間 (パスワードの最大有効期間) | 既定値: **有効期限なし**。 テナントが 2021 より前に作成された場合、既定では **90** 日間の有効期限の値が設定されます。 現在のポリシーは [Get-MgDomain](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdomain) を使用して確認できます。この値は、PowerShell 用の Microsoft Graph PowerShell モジュールの [Update-MgDomain](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdomain) コマンドレットを使って構成できます。 |
| パスワードの有効期限 (パスワードを無期限にします) | 既定値: **false** (パスワードの有効期限が指定されていることを示します)。各ユーザー アカウントの値を構成するには、[Update-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/update-mguser) コマンドレットを使用します。 |
| パスワード変更履歴 | ユーザーがパスワードを変更する場合、前回のパスワードを再度使用することは*できません*。 |
| パスワード リセット履歴 | ユーザーが忘れたパスワードをリセットする場合、前回のパスワードを再度使用することが ''*できます*''。 |

Von Bedeutung

パスワード変更履歴は、パスワード ライトバックに適用されます。 クラウド内のユーザーの場合のみ、Microsoft Entra IDのパスワードのリセットにはユーザーの古いパスワードがないため、パスワードの再利用を確認したり防止したりすることはできません。

*EnforceCloudPasswordPolicyForPasswordSyncedUsers* を有効にすると、Microsoft Entra のパスワード ポリシーは、Microsoft Entra Connect を使用してオンプレミスから同期されたユーザー アカウントに対して適用されます。 さらに、ユーザーがオンプレミスでパスワードを変更して Unicode 文字を含めると、オンプレミスではパスワードの変更が成功しても、Microsoft Entra ID では成功しない可能性があります。 Microsoft Entra Connect でパスワード ハッシュ同期が有効になっている場合でも、ユーザーはクラウド リソースのアクセス トークンを受け取ることができます。 ただし、テナントが[ユーザー リスクベースのパスワード変更](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-risk-based-user)を有効にした場合、パスワードの変更は高リスクとして報告されます。

ユーザーは、パスワードをもう一度変更するように求められます。 ただし、変更に Unicode 文字が含まれている場合は、[スマート ロックアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout)も有効になっていると、ロックアウトされる可能性があります。

### リスクベースのパスワード リセット ポリシーの制限事項

[EnforceCloudPasswordPolicyForPasswordSyncedUsers](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-risk-based-user) を有効にすると、リスクが高い場合にクラウド パスワードを変更する必要があります。 ユーザーは、Microsoft Entra ID にサインインするときにパスワードを変更するように求められます。 新しいパスワードは、クラウドとオンプレミスの両方のパスワード ポリシーに準拠している必要があります。

パスワードの変更がオンプレミスの要件を満たしているがクラウドの要件を満たしていない場合、パスワード ハッシュ同期が有効になっていればパスワードの変更は成功します。 たとえば、新しいパスワードに Unicode 文字が含まれている場合、パスワードの変更はオンプレミスでは更新できますが、クラウドでは更新できません。

パスワードがクラウド パスワード要件に準拠していない場合、クラウドで更新されず、アカウントのリスクは減少しません。 ユーザーは引き続きクラウド リソースのアクセス トークンを受け取りますが、次回クラウド リソースにアクセスするときに再度パスワードを変更するように求められます。 選択したパスワードがクラウドの要件を満たしていないことを示すエラーや通知はユーザーには表示されません。

### 管理者リセット ポリシーの相違点

既定で、管理者アカウントはセルフサービスのパスワード リセットが有効になっており、強力な既定の *2 ゲート* パスワード リセット ポリシーが適用されます。 このポリシーは、ユーザーに対して定義したポリシーとは異なる場合があり、このポリシーを変更することはできません。 パスワード リセット機能は、Microsoft Entra管理者ロールが割り当てられていなくても、常にユーザーとしてテストする必要があります。

2 ゲート ポリシーでは、電子メール アドレス、認証アプリ、電話番号などの 2 つの認証データが必要となり、セキュリティの質問は禁止されます。 Office とモバイルの音声通話は、Microsoft Entra ID の試用版または無料版でも禁止されています。

SSPR 管理者ポリシーは、認証方法ポリシーに依存しません。 たとえば、認証方法ポリシーでサード パーティ製ソフトウェア トークンを無効にした場合でも、管理者アカウントはサード パーティのソフトウェア トークン アプリケーションを登録して使用できますが、SSPR の場合のみ使用できます。

2 ゲート ポリシーは次のような状況で適用されます。

- 次の管理者ロールが影響を受ける。

    | ロール A ~ D | ロール D ~ N | ロール O ~ Y |
    | --- | --- | --- |
    | アドホック ライセンス管理者 | Dynamics 365 管理者 | Office アプリ管理者 |
    | アプリケーション管理者 | Dynamics 365 Business Central 管理者 | 組織ブランド管理者 |
    | アプリケーション プロキシ サービス管理者 | Edge 管理者 | パートナー レベル 1 のサポート |
    | 攻撃のシミュレーションの管理者 | メールで確認済みのユーザー作成者 | パートナー レベル 2 のサポート |
    | 属性割り当て管理者 | Exchange 管理者 | パスワード管理者 |
    | 属性定義管理者 | Exchange 受信者管理者 | アクセス許可管理管理者 |
    | 属性ログ管理者 | 外部IDユーザーフロー管理者 | Power BI サービス管理者 |
    | 認証管理者 | 外部 ID ユーザー フロー属性管理者 | Power Platform 管理者 |
    | 認証機能拡張管理者 | 外部 ID プロバイダー管理者 | プリンター管理者 |
    | 認証ポリシー管理者 | グローバル管理者 | 特権認証管理者 |
    | Azure DevOps 管理者 | グローバルセキュリティで保護されたアクセス管理者 | 特権ロール管理者 |
    | Azure Information Protection 管理者 | グループ管理者 | 検索管理者 |
    | B2C IEF キーセット管理者 | ヘルプデスク管理者 | セキュリティ管理者 |
    | B2C IEF ポリシー管理者 | ハイブリッド ID の管理者 | サービス サポート管理者 |
    | 課金管理者 | アイデンティティガバナンス管理者 | SharePoint 管理者 |
    | Cloud App Security 管理者 | Insights 管理者 | Skype for Business 管理者 |
    | クラウド デバイス管理者 | Intune 管理者 | Teams 管理者 |
    | コンプライアンス管理者 | ナレッジ管理者 | Teams 通信管理者 |
    | コンプライアンス データ管理者 | ライセンス管理者 | Teams デバイス管理者 |
    | 条件付きアクセス管理者 | ライフサイクル ワークフロー管理者 | ユーザー管理者 |
    | カスタマーロックボックス アクセス承認者 | メールボックス管理者 | 仮想訪問管理者 |
    | デスクトップアナリティクス管理者 | Microsoft Entra 参加済みデバイスのローカル管理者 | Viva Goals 管理者 |
    | デバイス管理者 | Microsoft ハードウェア保証管理者 | ビバパルス管理者 |
    | ディレクトリ同期アカウント | Microsoft 365 移行管理者 | Windows365 管理者 |
    | ディレクトリ ライター | Modern Commerce 管理者 | ウィンドウズ アップデート デプロイ管理者 |
    | ドメイン名管理者 | ネットワーク管理者 | Yammer 管理者 |
- 評価版サブスクリプションで 30 日間が経過した

    -または-
- Microsoft Entra テナント用に、*contoso.com* のようなカスタム ドメインが構成されている

    -または-
- Microsoft Entra Connect がオンプレミスのディレクトリからの ID を同期している

テナント承認ポリシーの `AllowedToUseSspr` プロパティの値を `false` に設定することで、管理者アカウントに対する SSPR の使用を無効にすることができます。 管理者アカウントの SSPR を有効または無効にするポリシーの変更では、反映に最大で 60 分かかることがあります。

Von Bedeutung

管理者のパスワード リセット ポリシーが無効になっている場合、ユーザーのパスワード リセット ポリシーのスコープ内にある場合でも、管理者は SSPR を使用してパスワードをリセットできません。 SSPR 登録が有効になっていて、管理者がユーザーのパスワード リセット ポリシーに含まれている場合、登録を求められますが、メソッドを登録できないことを示すメッセージが表示されます。 このエクスペリエンスを回避するには、管理者のパスワード リセット ポリシーが無効になっている場合に、ユーザーのパスワード リセット ポリシーから管理者を明示的に除外します。

## [PowerShell](#tab/ms-powershell)
[Update-MgPolicyAuthorizationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/update-mgpolicyauthorizationpolicy)

```powershell
Connect-MgGraph -Scopes Policy.ReadWrite.Authorization
Update-MgPolicyAuthorizationPolicy -AllowedToUseSspr:$false
```

## [Microsoft Graph](#tab/ms-graph)
[承認ポリシーの更新](https://learn.microsoft.com/ja-jp/graph/api/authorizationpolicy-update)

```http
PATCH https://graph.microsoft.com/v1.0/policies/authorizationPolicy
{
  "allowedToUseSSPR":false
}
```

---

#### 例外

1 ゲート ポリシーには、1 つの認証データが必要です。電子メール アドレスまたは電話番号などです。 1 ゲート ポリシーは次のような状況で適用されます。

- 試用版サブスクリプションの最初の 30 日以内である

    -または-
- カスタム ドメインが構成されておらず (テナントで既定の \**.onmicrosoft.com* を使用している。これは運用環境での使用はお勧めしません)、Microsoft Entra Connect で ID を同期していない。

### パスワードの有効期限のポリシー

[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)は、[Microsoft Graph](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/) を使用して、ユーザーのパスワードを有効期限が切れないように設定できます。

また、PowerShell コマンドレットを使用すると、期限が切れない構成を削除したり、期限が切れないように設定されているユーザー パスワードを確認したりすることもできます。

このガイダンスは、Intune や Microsoft 365 などの他のプロバイダーに適用され、これらは ID およびディレクトリ サービスについては Microsoft Entra ID にも依存します。 パスワード有効期限が、ポリシーの変更できる唯一の部分です。

注

既定では、期限切れにならないように設定できるのは、Microsoft Entra Connect による同期を行っていないユーザー アカウントのパスワードのみです。 ディレクトリ同期の詳細については、「[AD と Microsoft Entra ID を接続する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization#password-expiration-policy)」を参照してください。

#### PowerShell を使用したパスワード ポリシーの設定または確認

操作を開始するには、[Microsoft Graph PowerShell モジュールをダウンロードしてインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)し、[それをお使いの Microsoft Entra テナントに接続](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph)します。

モジュールがインストールされたら、次の手順を使用して、各タスクを必要に応じて完了します。

#### パスワードの有効期限ポリシーを確認する

1. PowerShell プロンプトを開き、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph)として [Microsoft Entra テナントに接続](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)します。
2. 個々のユーザーまたはすべてのユーザーに対して、次のいずれかのコマンドを実行します。

    - 1 人のユーザーのパスワードが無期限に設定されているかどうかを確認するには、次のコマンドレットを実行します。 `<user ID>` を、確認したいユーザーのユーザー ID ( など) に置き換えます。

        ```powershell
        Get-MgUser -UserId <user ID> -Property UserPrincipalName, PasswordPolicies | Select-Object @{N="PasswordNeverExpires";E={$_.PasswordPolicies -contains "DisablePasswordExpiration"}}
        ```
    - すべてのユーザーについて**パスワードを無期限にする**設定を表示するには、次のコマンドレットを実行します。

        ```powershell
        Get-MgUser -All -Property UserPrincipalName, PasswordPolicies | Select-Object UserPrincipalName, @{N="PasswordNeverExpires";E={$_.PasswordPolicies -contains "DisablePasswordExpiration"}}
        ```

#### パスワードを期限付きに設定する

1. PowerShell プロンプトを開き、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph)として [Microsoft Entra テナントに接続](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)します。
2. 個々のユーザーまたはすべてのユーザーに対して、次のいずれかのコマンドを実行します。

    - 1 人のユーザーのパスワードを期限付きに設定するには、次のコマンドレットを実行します。 `<user ID>` を、確認したいユーザーのユーザー ID ( など) に置き換えます。

        ```powershell
        Update-MgUser -UserId <user ID> -PasswordPolicies None
        ```
    - 組織内のすべてのユーザーのパスワードを期限付きに設定するには、次のコマンドを使用します。

        ```powershell
        Get-MgUser -All | foreach $_ { Update-MgUser -UserId $_.Id -PasswordPolicies None }
        ```

#### パスワードを無期限に設定する

1. PowerShell プロンプトを開き、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph)として [Microsoft Entra テナントに接続](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)します。
2. 個々のユーザーまたはすべてのユーザーに対して、次のいずれかのコマンドを実行します。

    - 1 人のユーザーのパスワードを無期限に設定するには、次のコマンドレットを実行します。 `<user ID>` を、確認したいユーザーのユーザー ID ( など) に置き換えます。

        ```powershell
        Update-MgUser -UserId <user ID> -PasswordPolicies DisablePasswordExpiration
        ```
    - 組織内のすべてのユーザーのパスワードを無期限に設定するには、次のコマンドレットを実行します。

        ```powershell
        Get-MgUser -All | foreach $_ { Update-MgUser -UserId $_.Id -PasswordPolicies DisablePasswordExpiration }
        ```

    警告

    `-PasswordPolicies DisablePasswordExpiration` を設定したパスワードは、引き続き `LastPasswordChangeDateTime` 属性に基づいて使用時間が計測されます。 `LastPasswordChangeDateTime` 属性に基づいて、有効期限を `-PasswordPolicies None` に変更すると、90 日より古い `LastPasswordChangeDateTime` を持つすべてのパスワードは、ユーザーが次回サインインで変更する必要があります。 この変更は多数のユーザーに影響を与える可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-sspr-writeback"} -->
## セルフサービス パスワード リセットを使用したオンプレミス パスワードの書き戻し - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-writeback
- Summary: Microsoft Entra ID が オンプレミスの Active Directory から同期されたユーザーのパスワード リセットと変更を オンプレミスの Active Directory に書き戻す方法について説明します。

Microsoft Entra のセルフサービス パスワード リセット (SSPR) を使用すると、ユーザーはクラウド内の自分のパスワードをリセットできます。 オンプレミス Active Directory Domain Services (AD DS) で管理され、Microsoft Entra IDに同期されるユーザーの場合、パスワード ライトバックは、サポートされているパスワードリセットと変更をMicrosoft Entra IDから AD DS にリアルタイムで送信します。 このフローには、[Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) または [Microsoft Entra Cloud Sync](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback) を使用します。

Von Bedeutung

この概念記事では、セルフサービス パスワード リセット ライトバックのしくみについて管理者に説明します。 既にセルフサービス パスワード リセットの登録が済んでいて、自分のアカウントに戻る必要があるエンド ユーザーは、 https://aka.ms/sspr にアクセスしてください。

ユーザーが自分でパスワードをリセットする機能が IT チームによって有効にされていない場合は、ヘルプデスクに連絡して追加のサポートを依頼してください。

Microsoft Entra IDから AD にプロビジョニングされたクラウドマネージド ユーザーは、同じ Cloud Sync パスワード ライトバック コンポーネントを使用します。 そのフローのガイダンスについては、[AD にプロビジョニングされた Microsoft Entra ID ユーザーのパスワード ライトバックの構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-password-writeback)を参照してください。

Microsoft Entra IDに同期された AD マネージド ユーザーの場合、パスワード ライトバックは次のハイブリッド ID モデルでサポートされます。

- [パスワード ハッシュ同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)
- [パススルー認証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta)
- [Active Directory フェデレーション サービス (AD FS)](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management)

注

パスワード ライトバックを使用した SSPR は、[Microsoft Entra Cloud Sync](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#supported-scenarios) を使用する場合、[パスワード ハッシュ同期 (PHS) 段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback) 内のユーザーでサポートされます。Microsoft Entra Connect Sync によるパスワード ライトバックは、段階的ロールアウトのユーザーではサポートされていません。

AD から Microsoft Entra ID に同期されたユーザーの場合、パスワード ライトバックには次の機能があります。

- **オンプレミス Active Directory Domain Services (AD DS) パスワード ポリシーの適用**: ユーザーが自分のパスワードをリセットすると、そのディレクトリにコミットする前に、パスワードがオンプレミスの AD DS ポリシーを満たしていることを確認するチェック ボックスがオンになります。 このレビューには、履歴、複雑さ、有効期間、パスワード フィルター、AD DS で定義したその他のパスワード制限の確認が含まれます。
- **ゼロ遅延フィードバック**: パスワード ライトバックは同期操作です。 パスワードがポリシーを満たしていない場合、または何らかの理由でリセットまたは変更できない場合、ユーザーは直ちに通知を受け取ります。
- **アクセス パネルとMicrosoft 365からのパスワードの変更をサポート**します。フェデレーション ユーザーまたはパスワード ハッシュ同期されたユーザーが期限切れまたは期限切れでないパスワードを変更すると、それらのパスワードが AD DS に書き戻されます。
- **管理者がMicrosoft Entra 管理センターからパスワード ライトバックをサポート**します。管理者が[Microsoft Entra 管理センター](https://entra.microsoft.com)でユーザーのパスワードをリセットすると、そのユーザーがフェデレーションまたはパスワード ハッシュ同期されている場合、パスワードはオンプレミスに書き戻されます。 この機能は現在、Office 管理ポータルではサポートされていません。
- **受信ファイアウォール規則は必要ありません**。パスワード ライトバックでは、基になる通信チャネルとして Azure Service Bus リレーが使用されます。 すべての通信はポート 443 経由で送信されます。
- [Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback) または[クラウド同期](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback)を使用した**サイド バイ サイドのドメイン レベルのデプロイをサポート**し、切断されたドメイン内のユーザーを含め、ニーズに応じて異なるユーザー セットをターゲットにします。

注

パスワード ライトバック要求を処理するオンプレミスのサービス アカウントは、保護されたグループに属するユーザーのパスワードを変更できません。 管理者はクラウドでパスワードを変更できますが、パスワード ライトバックを使用して、オンプレミス ユーザーの忘れたパスワードをリセットすることはできません。 保護されたグループの詳細については、「 [AD DS の保護されたアカウントとグループ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/security-best-practices/appendix-c--protected-accounts-and-groups-in-active-directory)」を参照してください。

SSPR ライトバックの使用を開始するには、次のチュートリアルのいずれかまたは両方を完了します：

- [チュートリアル: セルフサービス パスワード リセット (SSPR) 書き戻しを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)
- [チュートリアル: Microsoft Entra Connect のクラウド同期におけるセルフサービス パスワード リセットの書き込みをオンプレミス環境に対して有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback)

### Microsoft Entra Connect とクラウド同期のサイド バイ サイドデプロイ

異なるドメインに Microsoft Entra Connect とクラウド同期をサイド バイ サイドで展開して、さまざまなユーザー セットをターゲットにすることができます。 これにより、会社の合併または分割のためにユーザーが切断されたドメインにいる場合にオプションを追加しながら、既存のユーザーがパスワードの変更を書き戻し続けるのに役立ちます。 Microsoft Entra Connect とクラウド同期は異なるドメインで構成できるため、あるドメインのユーザーは Microsoft Entra Connect を使用でき、別のドメインのユーザーはクラウド同期を使用できます。クラウド同期は、Microsoft Entra Connect の 1 つのインスタンスに依存しないため、可用性を高めることもできます。 2 つのデプロイ オプション間の機能の比較については、「 [Microsoft Entra Connect とクラウド同期の比較](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/connect-to-cloud-sync-decision-guide#comparison-between-microsoft-entra-connect-and-cloud-sync)」を参照してください。

注

Microsoft Entra Connect Cloud Sync と Microsoft Entra Connect Sync が共存し、同じドメインに対して構成されている場合、そのドメインから同期されたユーザーのすべてのパスワード ライトバック操作は Cloud Sync エージェントによって処理されます。

### パスワード ライトバックのしくみ

このセクションで説明するコネクタ スペースとメタバース参照は、Microsoft Entra Connect Sync に適用されます。

フェデレーション、パスワード ハッシュ同期 (または Microsoft Entra Connect 展開の場合はパススルー認証) 用に構成されたユーザー アカウントが、クラウド内のパスワードのリセットまたは変更を試みると、次のアクションが実行されます。

1. ユーザーが持っているパスワードの種類を確認するチェックが実行されます。 パスワードがオンプレミスで管理されている場合:

    - 書き戻しサービスが稼働しているかどうかを確認するチェックが実行されます。 その場合、ユーザーは続行できます。
    - ライトバック サービスがダウンしている場合、ユーザーは自分のパスワードを今すぐリセットできないことを通知されます。
2. 次に、ユーザーは適切な認証ゲートを渡し、[ **パスワードのリセット** ] ページに到達します。
3. ユーザーが新しいパスワードを選択し、確認します。
4. ユーザーが **[送信]** を選択すると、プレーンテキスト パスワードは、書き戻しのセットアップ プロセス中に作成された公開キーで暗号化されます。
5. 暗号化されたパスワードは、HTTPS チャネル経由でテナント固有の Service Bus Relay に送信されるペイロードに含まれます (書き戻しのセットアップ プロセス中に設定されます)。 このリレーは、オンプレミスのインストールでのみ認識されるランダムに生成されたパスワードによって保護されます。
6. メッセージがサービス バスに到達すると、パスワード リセット エンドポイントは自動的に起動し、リセット要求が保留中であることを確認します。
7. その後、サービスはクラウド アンカー属性を使用してユーザーを検索します。 この検索を成功させるには、次の条件を満たす必要があります。

    - ユーザー オブジェクトは、AD DS コネクタ スペースに存在する必要があります。
    - ユーザー オブジェクトは、対応するメタバース (MV) オブジェクトにリンクされている必要があります。
    - ユーザー オブジェクトは、対応する Microsoft Entra コネクタ オブジェクトにリンクされている必要があります。
    - AD DS コネクタ オブジェクトから MV へのリンクには、リンクに `Microsoft.InformADUserAccountEnabled.xxx` 同期規則が必要です。

    呼び出しがクラウドから着信すると、同期エンジンは **cloudAnchor** 属性を使用して Microsoft Entra コネクタ スペース オブジェクトを検索します。 次に、MV オブジェクトへのリンクに戻り、AD DS オブジェクトへのリンクに戻ります。 同じユーザーに対して複数の AD DS オブジェクト (マルチフォレスト) が存在する可能性があるため、同期エンジンは `Microsoft.InformADUserAccountEnabled.xxx` リンクに依存して正しいものを選択します。
8. ユーザー アカウントが見つかったら、適切な AD DS フォレストでパスワードを直接リセットしようとしました。
9. パスワードの設定操作が成功すると、ユーザーは自分のパスワードが変更されたと通知されます。

    注

    ユーザーのパスワード ハッシュがパスワード ハッシュ同期を使用して Microsoft Entra ID に同期されている場合、オンプレミスのパスワード ポリシーがクラウド パスワード ポリシーよりも弱い可能性があります。 この場合、オンプレミス ポリシーが適用されます。 このポリシーにより、パスワード ハッシュ同期またはフェデレーションを使用してシングル サインオンを提供する場合でも、オンプレミス ポリシーがクラウドに適用されます。
10. パスワードの設定操作が失敗した場合、エラーが発生すると、ユーザーに再試行を求められます。 次の理由により、操作が失敗する可能性があります。

    - サービスが停止しました。
    - 選択したパスワードが組織のポリシーを満たしていません。
    - ローカル AD DS 環境でユーザーが見つかりません。

    エラー メッセージは、管理者の介入なしに解決を試みることができるように、ユーザーにガイダンスを提供します。

### パスワード ライトバックのセキュリティ

パスワード書き戻しは、安全性の高いサービスです。 情報を確実に保護するために、次のように 4 層セキュリティ モデルが有効になります。

- **テナント固有の Service Bus Relay**
    - サービスを設定すると、Microsoft がアクセスできないランダムに生成された強力なパスワードによって保護されるテナント固有の Service Bus Relay が設定されます。
- **ロックダウンされた、暗号学的に強力なパスワード暗号化キー**
    - Service Bus Relay が作成されると、強力な対称キーが作成されます。このキーは、ネットワーク経由でパスワードを暗号化するために使用されます。 このキーは、ディレクトリ内の他のパスワードと同様に、クラウド内の会社のシークレット ストアにのみ存在します。これは、頻繁にロックダウンされ、監査されます。
- **業界標準のトランスポート層セキュリティ (TLS)**
    1. クラウドでパスワードのリセットまたは変更操作が行われると、プレーンテキスト パスワードは公開キーで暗号化されます。
    2. 暗号化されたパスワードは、Microsoft TLS/SSL 証明書を使用して Service Bus Relay に送信される、暗号化されたチャネル経由で送信される HTTPS メッセージに配置されます。
    3. メッセージが Service Bus に到着すると、オンプレミス のエージェントが起動し、以前に生成された強力なパスワードを使用してサービス バスに対して認証を行います。
    4. オンプレミス エージェントは、暗号化されたメッセージを取得し、秘密キーを使用して暗号化を解除します。
    5. オンプレミス エージェントは、AD DS SetPassword API を使用してパスワードの設定を試みます。 この手順により、クラウドで AD DS オンプレミスパスワード ポリシー (複雑さ、年齢、履歴、フィルターなど) を適用できます。
- **メッセージの有効期限ポリシー**
    - オンプレミスのサービスが停止しているためにメッセージが Service Bus に配置されている場合はタイムアウトになり、数分後に削除されます。 メッセージのタイムアウトと削除により、セキュリティがさらに強化されます。

#### パスワード ライトバックの暗号化の詳細

ユーザーがパスワード リセットを送信した後、リセット要求は、オンプレミス環境に到着する前にいくつかの暗号化手順を経ます。 これらの暗号化手順により、サービスの信頼性とセキュリティを最大限に高めることができます。 これらは次のように説明されています。

1. **2048 ビット RSA キーを使用したパスワード暗号化**: ユーザーがパスワードを送信してオンプレミスに書き戻した後、送信されたパスワード自体は 2048 ビット RSA キーで暗号化されます。
2. **256 ビット AES-GCM を使用したパッケージ レベルの暗号化**: パッケージ全体、パスワード、および必要なメタデータは、AES-GCM (キー サイズが 256 ビット) を使用して暗号化されます。 この暗号化により、基になる Service Bus チャネルに直接アクセスできるユーザーがコンテンツを表示または改ざんできなくなります。
3. **すべての通信は TLS/SSL 経由で行われます**。Service Busとの通信はすべて SSL/TLS チャネルで行われます。 この暗号化により、承認されていない第三者からコンテンツが保護されます。
4. **6 か月ごとに自動キー ロールオーバー**: すべてのキーは 6 か月ごと、または Microsoft Entra Connect でパスワード ライトバックが無効にされた後に再度有効になるたびにロールオーバーされます。これは、サービスのセキュリティと安全性を最大限に確保するためです。

#### パスワード ライトバックの帯域幅の使用

パスワード ライトバックは、次の状況で要求をオンプレミス エージェントに送り返すだけの低帯域幅サービスです。

- この機能が Microsoft Entra Connect を通じて有効または無効になると、2 つのメッセージが送信されます。
- サービスが実行されている限り、5 分ごとに 1 つのメッセージがサービス ハートビートとして送信されます。
- 新しいパスワードが送信されるたびに、次の 2 つのメッセージが送信されます。
    - 最初のメッセージは、操作を実行する要求です。
    - 2 番目のメッセージには操作の結果が含まれており、次の状況で送信されます。
        - ユーザーのセルフサービス パスワード リセット中に新しいパスワードが送信されるたびに。
        - ユーザーのパスワード変更操作中に新しいパスワードが送信されるたびに。
        - 管理者が開始したユーザー パスワードのリセット中に新しいパスワードが送信されるたびに (Entra 管理ポータルからのみ)。

##### メッセージ のサイズと帯域幅に関する考慮事項

前述の各メッセージのサイズは、通常 1 KB 未満です。 極端な負荷の下でも、パスワード ライトバック サービス自体は帯域幅の 1 秒あたり数キロビットを消費しています。 各メッセージは、パスワードの更新操作で必要な場合にのみリアルタイムで送信されるため、メッセージ サイズが非常に小さいため、書き戻し機能の帯域幅の使用が小さすぎて測定可能な影響を与える可能性があります。

### サポートされている書き戻し操作

Microsoft Entra IDに同期された AD マネージド ユーザーの場合、パスワードは次の状況で書き戻されます。 クラウド同期については、 [パスワード操作のサポート マトリックス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback#password-operation-support-matrix)を参照してください。

- **サポートされているエンドユーザー操作**

    - エンドユーザーが自らの意思で行う自己サービス型のパスワード変更操作。
    - エンドユーザーが行うセルフサービスによるパスワード変更操作（例: パスワードの期限切れ）。
    - エンドユーザーにより、[パスワード リセット ポータル](https://passwordreset.microsoftonline.com)から実行されたセルフサービス パスワード リセット。
- **サポート対象の管理者操作**

    - 管理者による自発的なパスワード変更。
    - 管理者によるセルフサービスでの強制的なパスワード変更操作（例: パスワードの有効期限切れ）。
    - 管理者による、[パスワード リセット ポータル](https://passwordreset.microsoftonline.com)から行われたセルフサービス パスワード リセット。
    - Microsoft Entra 管理センターから管理者が開始したエンドユーザーのパスワードのリセット。
    - 管理者が開始したエンドユーザーのパスワードリセットを [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/authenticationmethod-resetpassword) から行う。

### サポートされていない書き戻し操作

Microsoft Entra IDに同期された AD マネージド ユーザーの場合、パスワードは次のどの状況でも書き戻されません。

- **サポートされていないエンドユーザー操作**

    - PowerShell バージョン 1、バージョン 2、または Microsoft Graph API を使った、エンド ユーザーによるパスワードのリセット。
- **サポートされていない管理者操作**

    - 管理者によって開始されたエンドユーザーのパスワードリセットは、PowerShell バージョン 1 またはバージョン 2 から行います。
    - 管理者が開始したあらゆるエンドユーザーのパスワードリセットは[Microsoft 365 管理センター](https://admin.microsoft.com)から行います。
    - すべての管理者は、パスワード リセット ツールを使用して自身のパスワード ライトバック用パスワードをリセットすることはできません。

注

Active Directory (AD) で [パスワードの有効期限が切れない] オプションがユーザーに設定されている場合、Active Directory (AD) ではパスワード変更フラグが設定されないため、管理者が開始したエンドユーザーパスワードのリセット中に、次回のログオン時にパスワードの変更を強制するオプションが選択されている場合でも、ユーザーは次回のサインイン時にパスワードの変更を求められることはありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-system-preferred-authentication"} -->
## Microsoft Entra IDでのシステム優先認証 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-system-preferred-authentication
- Summary: システム優先認証で、第 1 要素認証と第 2 要素認証の両方について、最も安全なサインイン オプションをユーザーに求める方法を評価する方法について説明します。

システム優先認証では、最も安全な登録済み認証方法を使用してサインインするようにユーザーに求められます。 パスキーの場合、ユーザーがサインインに使用しているデバイスとブラウザも考慮し、ローカルで使用できるパスキーを優先します。 これは、パスワードや SMS などの安全性の低い方法を使用して認証を行うユーザーにとって重要なセキュリティ強化です。

たとえば、システム優先認証が第 1 要素サインインに適用される場合、現在のデバイスで使用できるパスワードとパスキーの両方を持つユーザーは、パスワードではなくパスキーを使用するように求められます。 パスキーを 1 つのデバイスに登録しても、ユーザーはすべてのデバイスでパスキーを使用するように求められるわけではありません。 ユーザーは引き続き、別の許可されたサインイン方法を選択できます。

システム優先認証は、Microsoft が管理する設定です。これは、3 状態のポリシー（有効、無効、または Microsoft 管理）です。 システム優先認証を有効にしない場合は、状態を **Microsoft managed** から **Disabled** に変更するか、ポリシーからユーザーとグループを除外します。

システム優先認証が有効になった後、ユーザーは既定の認証方法を設定する必要はありません。 システムは、該当する認証手順に適した方法を選択します。 パスキーの場合、初期エクスペリエンスはデバイスとブラウザーによって異なる場合があります。

### サインインにシステム優先認証を適用する方法

システム優先認証には、次の 3 つのモードがあります。

- **無効** - サインイン ロジックに変更はありません。
- **有効** - システム優先認証は第 2 要素にのみ適用されます。 既存のサインイン動作は、引き続き第 1 要素認証に適用されます。
- **Microsoft マネージド** - システム優先認証は、第 1 要素認証と第 2 要素認証の両方に適用されます。 システムは、ユーザーに登録されている資格情報を評価し、各認証手順で最も高いランクの方法を選択します。

**有効**モードと **Microsoft 管理**モードの両方で、管理者は特定のユーザーまたはグループを含めたり除外したりできます。

Tip

システム優先認証を第 1 要素認証に適用しない場合は、**Microsoft managed** から **Enabled** に切り替えます。 **Enabled** 状態は、システム優先ロジックを第 2 要素のみに適用します。

Note

システム優先認証は、デバイスではなく、ユーザーにスコープが設定されます。 管理者はユーザーまたはグループを含めるか除外しますが、特定のデバイスまたはデバイス グループに機能を割り当てることはできません。

このポリシー スコープは、ユーザーにすべてのデバイスで同じパスキー プロンプトが表示されることを意味するわけではありません。 パスキーの選択では、サインインに使用されるデバイスとブラウザーも考慮されます。

#### 既知の制限

- ターゲット グループのポリシーを変更すると、ユーザーの次のサインインに変更が反映されないことがあります。 それ以降のすべてのサインインに適用されます。
- 条件付きアクセス ポリシーは第 2 要素認証に対してのみ検証され、第 1 要素認証には適用されません。 最初に認証が行われ、次に条件付きアクセスによって承認が評価されます。 システム優先認証は、条件付きアクセス ポリシーや認証強度の要件をオーバーライドしません。

#### 現在のデバイスのパスキーの選択方法

パスキーが優先認証方法である場合、**システム優先認証では、使用可能な場合はローカル パスキーが優先されます**。 ローカル パスキーは、ユーザーが現在のデバイスの組み込み認証システム、またはそのデバイスまたはブラウザーで使用可能なパスキー プロバイダーを介してアクセスできるパスキーです。 ユーザーが別のデバイスに切り替えて使用する必要はありません。

Important

**最初のパスキー プロンプトは、制限ではなく、開始点です。** どのパスキー エクスペリエンスが最初に表示されるかに関わらず、ユーザーは、ブラウザーまたはオペレーティング システムのパスキー オプションを操作して、アクセス可能で、サポートされており、組織のポリシーで許可されている登録済みのローカル パスキーか移植可能なパスキーを使用することができます。 推奨されるパスキーを使用したり、試行が失敗するのを待つ必要はありません。 「別のパスキーまたはサインイン方法を選択する」を参照してください。

たとえば、ユーザーが Windows PC で使用できるパスキーと、自分の電話で別のパスキーを使用できる場合、ローカル パスキー エクスペリエンスは、電話の使用を要求するよりも優先されます。

**Local は、すべてのデバイスまたはブラウザーで同じプロバイダーを意味するわけではありません。** Chrome では、Google パスワード マネージャーに保存されたパスキーがローカル オプションになることがあります。 Windows では、Windows Hello for Business をローカル オプションに指定できます。 ブラウザーとオペレーティング システムによって表示される使用可能なローカル プロバイダーが決まるため、複数のローカル パスキーを持つユーザーが必ずしも最初にWindows Helloを求められるとは限りません。

正確なエクスペリエンスは、ブラウザーとオペレーティング システムのサポートによっても異なります。 デバイスまたはブラウザーを確実に識別できない場合、ブラウザーまたはオペレーティング システムは既定のパスキー エクスペリエンスを提供します。

Note

登録済みのパスキーは、使用されているデバイスで必ずしもアクセスできるわけではありません。 たとえば、同期されたパスキーはユーザーのパスキー プロバイダーで使用できる必要があり、ユーザーはそのプロバイダーまたはブラウザー プロファイルにサインインする必要がある場合があります。 パスキー プロンプトでは、一致するパスキーが存在することは保証されません。

##### デバイスに固定された移植可能なパスキー

システム優先認証には、デバイスにバインドされた非ポータブルなプラットフォーム資格情報向けのロジックが含まれます: **Windows Hello for Business**、**Windows での Microsoft Entra パスキー**、**macOS Platform SSO**。 これらの資格情報は、作成元のデバイスに残ります。 これらは他のデバイスと同期されず、クロスデバイス QR コード サインインを介して別のデバイスから使用することはできません。

システム優先認証では、オペレーティング システムを使用して、これらのプラットフォーム エクスペリエンスのいずれかを提示するかどうかを決定します。 資格情報を使用する場合も、元のデバイス上で秘密キーが必要です。

| 登録済み資格情報 | プロンプトを表示可能な場所 | 資格情報が機能する場所 |
| --- | --- | --- |
| Windows Hello for Business | Windows。 | 資格情報が作成された Windows PC のみ。 |
| [Windows での Microsoft Entra パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows) | Windows。 | パスキーが作成されたWindows PC のみ。 |
| macOS プラットフォーム SSO | macOS | 資格情報が作成された Mac のみ。 |

**これらの資格情報は、互換性のないプラットフォームでは提供されません。**

- WindowsのWindows Hello for BusinessとMicrosoft Entraパスキーは、Mac、iPhone、iPad、Android デバイス、Linux デバイスなど、Windows以外のデバイスでは提供されません。
- macOS Platform SSO は、macOS 以外のデバイスでは提供されません。

他の適用可能なパスキーが登録されていない場合、システム優先認証は、次の適用可能な登録済み認証方法で続行されます。

Note

Microsoft Entra ID はオペレーティング システムを特定できますが、プロンプトが表示される前に、現在のデバイスが資格情報の秘密キーを保持していることを確認することはできません。 そのため、ユーザーは、そのデバイスで資格情報を使用できない場合でも、互換性のあるオペレーティング システムでプロンプトを受け取る可能性があります。 一致する認証情報が利用できない場合、ユーザーは別の許可されたサインイン方法を選択する必要があります。

これらの資格情報の種類は、認証時に適用される場所も異なります。

- **Windows Hello for Businessと macOS Platform SSO:** 第 1 要素のみ。 **Microsoft マネージド**状態では、互換性のあるオペレーティング システムではパスワードの前にそれらのプラットフォーム エクスペリエンスを提供できます。 サインインを完了するには、現在のデバイスの資格情報が必要です。
- **Windows の Microsoft Entra パスキー:** この第 1 要素のみの制限の対象ではない個別の FIDO2 パスキー型。

Note

この移植できない動作は、デバイス間のサインインをサポートする電話のパスキーや、ユーザーが別のサポートされているデバイスに接続できるセキュリティ キーとは異なります。 **[別の方法でサインイン]** を選択すると、ユーザーは別の許可された方法を選択できます。これを選択しても、移植できない資格情報を別のデバイスで使用できるようになるわけではありません。

##### パスキーの選択の例

テーブルは1つの質問に答えます。**このデバイスとブラウザーでは、どのローカル パスキー エクスペリエンスが優先されますか?** 各第一要素認証の例では、次のことを前提としています。

- システムが優先する認証は **Microsoft マネージド**です。
- ユーザーは、その行に一覧表示されているパスキーのみを持っています。
- ローカル パスキーはアクセス可能で、ユーザーの認証ポリシーによって許可されます。

他の登録済みパスキー プロバイダーは、最初に表示されるローカル エクスペリエンスを変更できます。 これらの例では、 全体的な認証方法のランク付けは変更されません。

| ユーザーがサインインする場所 | アカウントに登録されているパスキー | ローカル エクスペリエンスが優先される |
| --- | --- | --- |
| WINDOWS PC、Microsoft Edge | この PC 上の Windows Hello for Business と、電話上の Microsoft Authenticator のパスキー | Authenticator パスキーを使用するために電話に切り替えるのではなく、**この PC の Windows Hello for Business**。 |
| Windows PC、Google Chrome | Chrome でアクセス可能な Google パスワード マネージャーのパスキー、またはこの PC の Windows Hello for Business | **Chrome の Google パスワード マネージャー。** Windows を使用していても、Windows Helloが常に最初に表示されるわけではありません。 |
| Mac、Google Chrome | Chrome でアクセス可能な Google パスワード マネージャーのパスキーと、Windows PC でのWindows Hello for Business | **Chrome の Google パスワード マネージャー。** Windows PC からのWindows Hello資格情報は Mac では使用されません。 |
| Mac, Google Chrome | この Mac での macOS Platform SSO。このアカウントの Google パスワード マネージャーにパスキーは保存されていません | **この Mac の macOS プラットフォーム SSO。** Chrome では、対応する Google パスワード マネージャーのパスキーがない場合に、ローカル プラットフォーム エクスペリエンスを使用できます。 |
| iOS 17以降を搭載したiPhone、Safari | この iPhone の Microsoft Authenticator 内のパスキー。Authenticator が iOS のパスキー プロバイダーとして有効になっており、Windows PC では Windows Hello for Business が有効になっているもの | **この iPhone の Authenticator パスキー。** ユーザーは iOS パスキー オプションを使用してそれを選択し、Face ID、Touch ID、またはデバイスの PIN で確認します。 Windows Hello 資格情報は iPhone では利用できません。 |

##### その他のパスキー エクスペリエンス

登録されているパスキーの種類と現在のプラットフォームがローカル パスキー エクスペリエンスに至らない場合、ユーザーは必ずしもパスワードの入力を求められるとは限りません。 その他の考えられるエクスペリエンスは次のとおりです。

- **クロスデバイス サインインをサポートする電話のパスキー:** ユーザーには、その電話でスキャンするための QR コードが表示される場合があります。
- **唯一のパスキーとしての FIDO2 セキュリティ キー:** ユーザーは、サポートされているデバイスとブラウザーでキーを挿入するか、タップするよう求められます。
- **別のオペレーティング システム向けの非ポータブルなパスキーのみ:**たとえば、ユーザーは Windows で Windows Hello for Business または Microsoft Entra パスキーを持っていますが、iPhone、Android デバイス、または Mac でサインインしています。 これらの Windows 資格情報は提供されません。 ユーザーは、代わりに、次に適用可能な登録された認証方法を求められます。

これらは個別のケースであり、フォールバック シーケンスではありません。 ユーザーが電話のパスキーとセキュリティ キーの両方を持っている場合、最初に提供されるエクスペリエンスは、デバイス、ブラウザー、パスキーの種類によって異なります。

###### 例: iPhone で Authenticator パスキーを使用してWindowsにサインインする

この例では、システムが優先する認証は **Microsoft マネージド**で、パスキーは推奨される方法です。 ユーザーの唯一のパスキーは、iPhone のMicrosoft Authenticatorにあります。 Windows PC と iPhone の両方にBluetoothとインターネット接続が必要です。

1. ユーザーは、Windows PC で Microsoft Edge でのサインインを開始します。
2. パスキーは電話上にあるため、PC は QR コードを使用したクロスデバイス パスキー エクスペリエンスを提供します。
3. ユーザーは、iPhoneの **カメラ** アプリでQRコードをスキャンします。
4. ユーザーは、iPhone で Face ID、Touch ID、またはデバイス PIN を使用して検証します。
5. Windows PC でサインインが完了します。

これは **パスキー認証**であり、Authenticator プッシュ通知ではありません。

同じユーザーが iPhone で直接サインインした場合、表に示すように、別のデバイスから QR コードをスキャンすることなく、iPhone でその Authenticator パスキーを使用できます。 詳細な手順については、「 [Authenticator でパスキーを使用してサインインする」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey-authenticator)を参照してください。

##### 別のパスキーまたはサインイン方法を選択する

推奨されるパスキーが使用可能な場合でも、ユーザーは別のパスキーを選択できます。 サインインをキャンセルしたり、推奨されるパスキーをまず試したりする必要はありません。 ブラウザーまたはオペレーティング システムのパスキー オプションを使用して、次の項目を選択できます。

- **別のローカル パスキー:** 現在のデバイスで使用できる別のパスキー プロバイダーを使用してください。
- **セキュリティ キー:** 登録済みパスキーを含んだサポートされているキーを接続またはタップします。
- **別のデバイスのパスキー:** 電話で QR コードをスキャンするなど、サポートされているデバイス間エクスペリエンスを使用します。

オプション名と使用可能な選択肢は、ブラウザーとオペレーティング システムによって異なります。 別のパスキーを選択しても、持ち運べない認証情報が元のデバイス以外で使用可能になるわけではありません。

ユーザーがパスキー プロンプトをキャンセルした場合、または試行が失敗した場合は、サインイン メソッド ピッカーに返されます。 パスキーのサインインをもう一度選択してパスキー オプションを再度開くか、表示されたら [**別の方法でサインイン**] を選択して、別の許可された登録方法を選択できます。

すべての選択肢は、組織の認証ポリシーと条件付きアクセスの要件の対象となります。

### Microsoft Entra 管理センターでシステム優先認証を有効にする

既定では、システム優先認証はすべてのユーザーに対してMicrosoft管理されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Microsoft Entra ID**&gt;**認証方法**&gt;**設定** に移動します。
3. **System 優先認証**の場合、 **Microsoft-managed**、**Enabled**、または **Disabled** を選択し、すべてのユーザーを含めるまたは除外します。 除外されるグループは、含めるグループよりも優先されます。
4. 変更が完了したら、[ **保存]** を選択します。

### Graph API を使用してシステム優先認証を有効にする

システム優先認証を事前に有効にするには、 要求 の例に示すように、スキーマ構成の 1 つのターゲット グループを選択します。

#### 認証方法機能の構成プロパティ

既定では、システム優先認証は [Microsoft によって管理されます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-default-enablement#microsoft-managed-settings)。

| 財産 | タイプ | Description |
| --- | --- | --- |
| ターゲットを除外する | featureTarget | この機能から除外される 1 つのエンティティ。 システム優先認証から除外できるグループは 1 つだけです。動的グループまたは入れ子になったグループを指定できます。 |
| includeTarget | featureTarget | この機能に含まれる 1 つのエンティティ。 システム優先認証に含めることができるグループは 1 つだけで、動的グループまたは入れ子になったグループにすることができます。 |
| 状態 | advancedConfigState | 値の例は次のとおりです。**[有効]** では、選択したグループに対してこの機能を明示的に有効にします。**[無効]** では、選択したグループに対してこの機能を明示的に無効にします。**default** では、選択したグループに対してこの機能を有効にするかどうかを Microsoft Entra ID で管理できます。 |

#### 機能ターゲット プロパティ

システム優先認証は、1 つのグループ (動的グループまたは入れ子になったグループ) に対してのみ有効にすることができます。

| 財産 | タイプ | Description |
| --- | --- | --- |
| ID | String | ターゲットとなるエンティティの ID。 |
| ターゲットタイプ | featureTargetType | グループ、ロール、管理ユニットなど、ターゲットとなるエンティティの種類。 使用可能な値は、'group'、'administrativeUnit'、'role'、'unknownFutureValue' です。 |

**systemCredentialPreferences** を有効にし、グループを含めるか除外するには、次の API エンドポイントを使用します。

```text
https://graph.microsoft.com/v1.0/policies/authenticationMethodsPolicy
```

Note

Graph Explorer で、**Policy.ReadWrite.AuthenticationMethod** のアクセス許可に同意する必要があります。

#### 依頼

次の例では、サンプル ターゲット グループを除外し、すべてのユーザーを含めます。 詳細については、「[authenticationMethodsPolicy を更新する](https://learn.microsoft.com/ja-jp/graph/api/authenticationmethodspolicy-update)」を参照してください。

```http
PATCH https://graph.microsoft.com/v1.0/policies/authenticationMethodsPolicy
Content-Type: application/json

{
    "systemCredentialPreferences": {
        "state": "enabled",
        "excludeTargets": [
            {
                "id": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
                "targetType": "group"
            }
        ],
        "includeTargets": [
            {
                "id": "all_users",
                "targetType": "group"
            }
        ]
    }
}
```

### FAQ

#### システム優先認証で最も安全な方法はどのように決定されますか?

ユーザーがサインインすると、認証プロセスによって、登録されているメソッドが確認されます。 ユーザーは、次の順序に従って、最も安全な適用可能な方法でサインインするように求められます。 パスキーの場合、「現在のデバイスで パスキーを選択する方法」の説明に従って、システムはデバイスとブラウザーも考慮します。 メソッドの順序は動的であり、セキュリティ ランドスケープが変化すると更新されます。 ユーザーはいつでもキャンセルして、別の使用可能なサインイン方法を選択できます。 特定の認証方法を必要とする条件付きアクセス ポリシーが組織にある場合、これらのポリシーはシステム優先の認証順序よりも引き続き優先されます。

**Microsoft managed** 状態の場合、システムは使用可能な資格情報を評価し、第 1 要素認証と第 2 要素認証の両方に対して最高ランクの方法を選択します。

| Rank | 資格情報 | Category | の要件を満たす |
| --- | --- | --- | --- |
| 1 | [一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) | 復元 | 1FA (1 要素認証) + MFA (多要素認証) |
| 2 | [Passkey](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)^1^ | フィッシングに対する耐性 | 1FA (1 要素認証) + MFA (多要素認証) |
| 3 | [外部多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-external-method-manage) | – | MFA |
| 4 | [証明書ベースの認証 (CBA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication) | フィッシングに対する耐性 | 1FA または 1FA + MFA |
| 5 | [Microsoft Authenticator 通知](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app) | パスワードレス | 1FA (1 要素認証) + MFA (多要素認証) |
| 6 | [時間ベースのワンタイム パスワード (TOTP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens)^2^ | — | MFA |
| 7 | [テレフォニー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-phone-options)^3^ | — | MFA |
| 8 | QRコード | 現場担当者 | 1FA |
| 9 | パスワード | — | 1FA |

^1^セキュリティ キー、Authenticator アプリでのパスキー、同期されたパスキー、Windows Hello for Business、WindowsでのMicrosoft Entraパスキー、macOS Platform SSO が含まれます。 この行は、他の認証方法に対してパスキーをランク付けします。登録されているすべてのパスキーがすべてのデバイスで使用できるわけではありません。 プラットフォームの制限については、「デバイスに紐づけられた、移植できないパスキー」を参照してください。 Windows Hello for Businessと macOS Platform SSO は、第1要素のサインインにのみ適用されます。

^2^Microsoft Authenticator、Authenticator Lite、またはサード パーティ製アプリケーションのハードウェアまたはソフトウェア TOTP が含まれます。

^3^SMS 通話と音声通話が含まれます。

Important

証明書ベースの認証 (CBA) は、CBA とシステム優先認証に関する既知の問題により、システム優先認証の順序で最後に配置されていました。 これらの問題が解決されたので、2026 年 3 月 18 日以降、証明書ベースの認証は認証順序の 3 番目の位置に移動しました。

現在のMicrosoftマネージド動作では、ユーザーは、システム優先 MFA の順序に基づいて、最初と 2 番目の両方の要素で使用可能な最適な認証方法に誘導されます。 これにより、既定ではパスワード ページが表示されなくなりますが、証明書のないデバイス上のユーザーは CBA の間すぐに失敗し、別の方法で続行するには、別 **の方法で手動で [サインイン** ] を選択する必要があります。

#### システム優先認証が NPS 拡張機能に与える影響

システム優先認証は、ネットワーク ポリシー サーバー (NPS) 拡張機能を使用してサインインするユーザーには影響しません。 これらのユーザーの、サインイン エクスペリエンスに変更はありません。

#### フェデレーション ユーザーに対するシステム優先認証のしくみ

フェデレーション ユーザーの場合、第 1 要素サインインは変更されません。 システム優先認証は最初の要素では適用されないため、フェデレーション ユーザーは引き続き外部 ID プロバイダーにルーティングされてサインインされます。 システム優先認証は、これらのユーザーの第 2 要素認証にのみ適用されます。

#### システム優先認証は第 1 要素サインインにどのように影響しますか?

**Microsoft managed** に設定すると、システムは資格情報のランク付けを第 1 要素認証と第 2 要素認証の両方に適用します。 たとえば、ユーザーが現在のデバイスで使用できるパスワードとパスキーの両方を持っている場合、パスワードではなく、第一要素でのサインイン時にパスキーを求められます。 互換性のないオペレーティング システムでは、非ポータブル プラットフォーム資格情報は提供されません。Windows の Windows Hello for Business と Microsoft Entra パスキーは Windows 以外のデバイスでは提供されず、macOS Platform SSO は macOS 以外のデバイスでは提供されません。 その他の例については、 パスキー選択の例を参照してください。 ユーザーは引き続き、許可されている他のサインイン オプションを選択できます。

**[有効]** に設定すると、資格情報のランク付けは第 2 要素認証にのみ適用されます。 第 1 要素のサインイン動作は変更されません。

#### ユーザーは引き続き別のサインイン方法を選択できますか?

Yes. システム優先認証では、最も高いランクの資格情報を持つユーザーにプロンプトが表示されますが、ユーザーはサインイン時に他の許可される方法を選択できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-telephony-providers"} -->
## SMS および音声認証用に独自のテレフォニー プロバイダーを選択する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-telephony-providers
- Summary: CYOT と BYOT のしくみ、テレフォニー プロバイダーを選択する方法、セットアップ、不正行為の防止、回復性、コストを計画する方法について説明します。

独自のテレフォニー プロバイダー (CYOT) を選択すると、組織はサポートされているテレフォニー プロバイダーを使用して、Microsoft Entra IDの SMS および音声認証を配信できます。 CYOT は、サポートされているオファリングが対象範囲、契約、およびコンプライアンスの要件を満たす場合に推奨されるオプションです。

この概要では、CYOT と Bring Your Own テレフォニー プロバイダー (BYOT) について説明します。 どちらのオプションも、Azure サブスクリプション内の統合を通じて Microsoft Entra をテレフォニー プロバイダーに接続します。購入とデプロイは異なります。

CYOT は、地理的な範囲と不正行為の保護機能についてMicrosoftによって評価されたプロバイダーと、Microsoft Security Store の購入、Azureサブスクリプションの課金、一元化されたサブスクリプション管理、およびMicrosoft Entra 管理センターでのガイド付きデプロイを組み合わせています。

Microsoft Entraは、ワンタイム パスコード (OTP) の生成や検証など、認証エクスペリエンスを引き続き管理します。 組織は、対象範囲、価格、その他の要件に基づいてプロバイダーを選択して構成しますが、プロバイダーは SMS メッセージと音声通話を配信します。

開始するには、 [管理センター (CYOT) で統合を設定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-set-up)します。

**BYOT を使用する場合:** サポートされている CYOT オファリングを通じて既存のプロバイダー契約または特定の要件に対応できない場合は、Bring Your Own テレフォニー プロバイダー (BYOT) を検討してください。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)を参照してください。

Important

Microsoftでは、SMS や音声ではなく、[パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)などのフィッシングに強い認証方法をお勧めします。 テレフォニー プロバイダーは、テレフォニー ベースの認証にビジネス、規制、または技術的な要件があるユーザー集団にのみ使用します。

### CYOT と BYOT のしくみ

SMS または音声認証が必要な場合:

1. Microsoft Entraは認証要求を開始します。
2. Microsoft Entraは、Azure サブスクリプションにデプロイされた CYOT または BYOT 統合に要求を送信します。
3. 統合によって、構成済みのテレフォニー プロバイダーに要求が送信されます。
4. テレフォニー プロバイダーは、SMS メッセージまたは音声通話をユーザーに配信します。
5. Microsoft Entra が認証フローを完了します。

ご利用のサブスクリプションにデプロイされた Azure Function は、Microsoft Entra とご利用のテレフォニー プロバイダーを連携させます。

[Image: Azure サブスクリプション内の Azure 関数を介して Microsoft Entra がテレフォニー プロバイダーに接続されることを示す簡略化された CYOT アーキテクチャ図。]

### 使用可能なテレフォニー プロバイダー

CYOT の場合は、組織のカバレッジ、価格、およびその他の要件に基づいて、サポートされているテレフォニー プロバイダーを選択します。

利用可能なプロバイダー オファーの価格とその他の商用の詳細を確認します。

- Soprano: [ユーザーごとのオファー](https://securitystore.microsoft.com/solutions/sopranodesignlimited1620113206416.soprano_entraid_per_user)または[トランザクションごとのオファー](https://securitystore.microsoft.com/solutions/sopranodesignlimited1620113206416.soprano_entraid_per_transaction) ([Microsoft Security Store](https://securitystore.microsoft.com/) 内)。
- Telesign: [Microsoft Entra 向け Telesign Verify](https://securitystore.microsoft.com/) の [Microsoft Security Store](https://securitystore.microsoft.com/solutions/telesigncorporation1779799505747.telesign-verify-cyot-azure)。
- Infobip: [Microsoft Security ストア](https://securitystore.microsoft.com/) の [Infobip オファー](https://securitystore.microsoft.com/solutions/infobipdoo.infobip_microsoft_entra)

Note

CYOT プロバイダーの可用性、カバレッジ、価格、および契約条件は異なる場合があります。 購入する前に、プロバイダーの [Microsoft Security Store](https://securitystore.microsoft.com/) 掲載情報で最新情報を確認してください。 Marketplace での購入の可用性は、テレフォニーカバレッジとは別です。

BYOT の場合は、プロバイダーのすぐにデプロイできる統合パッケージとセットアップ手順を取得し、チャネルのサポート、カバレッジ、商用用語をプロバイダーと直接確認します。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)を参照してください。

### 自分の責任を理解する

CYOT または BYOT では、組織はサブスクリプションとテレフォニー プロバイダー アカウントにデプロイされたAzure リソースを所有しているため、実行方法を完全に制御できます。 CYOT は管理センターでガイド付きデプロイを使用します。BYOT では、プロバイダーが公開している統合パッケージと API のセットアップ手順を使用します。 チームはそこからAzure関数とプロバイダー アカウントを管理します。

| Owner | Responsibilities |
| --- | --- |
| Microsoft | Microsoft Entra の認証とエンドポイントへのハンドオフ。 |
| Customer | 統合の展開と運用、テレフォニー プロバイダー アカウントの管理、不正対策の構成。 |
| テレフォニー プロバイダー | SMS と音声配信、および不正行為の制御を提供します。 |

### CYOT を使い始める

大まかに言うと、CYOT の設定には次の作業が含まれます。

1. **通信プロバイダーと契約します。**[Microsoft Security ストア](https://securitystore.microsoft.com/)で利用可能なプロバイダー オファーを確認し、組織の要件を満たすオファーを購入してください。
2. **プロバイダー統合を設定します。** Azure サブスクリプションに統合をデプロイし、それをプロバイダーに接続します。
3. **SMS または音声プロファイルを作成します。** プロバイダー経由で SMS または音声認証をルーティングします。
4. **評価する。** ユーザーが影響を受けないように、Microsoftが引き続きメッセージを配信している間に統合を検証します。
5. **ロールアウトします。** 各段階で検証して、トラフィックをプロバイダーに徐々に移動します。

詳細な手順については、[Microsoft Entra 管理センターで独自のテレフォニー プロバイダーを使用して SMS と音声を設定する方法に関する記事を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-set-up)。

### BYOT の概要

プロバイダーのすぐにデプロイできる統合パッケージを取得し、プロバイダーと直接アカウントを設定します。 Azure サブスクリプションに統合をデプロイし、プロバイダーの承認を完了し、API を使用して認証方法ポリシーを構成します。 プロバイダーへのトラフィックの切り替えを段階的に進める前に、統合を評価します。 評価とロールアウトを通じて、既存の本番環境の SMS と音声の接続先を維持します。

詳細な手順については、「 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)」を参照してください。

### デプロイを計画する

本番環境の認証トラフィックを CYOT または BYOT に移行する前に、組織の要件に基づいて不正利用対策、回復性、コストを考慮してください。

#### 電話詐欺を防ぐ

テレフォニー プロバイダーと協力して、組織のトラフィックとリスクの要件に適した不正行為の防止、宛先、使用状況、支出の制御を構成します。

[「独自のテレフォニー プロバイダーを使用する場合のテレフォニー詐欺の防止」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-fraud-protection)を参照してください。

#### 回復性の計画

CYOT または BYOT 統合で使用されるAzure リソースとテレフォニー プロバイダーの可用性と復旧を計画します。

追加の可用性要件を持つ組織は、リージョン間の回復性を実装し、必要に応じてプロバイダーの冗長性を構成できます。

[独自のテレフォニー プロバイダーを使用する場合の回復性を計画する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-reliability)を参照してください。

#### コストを理解する

CYOT と BYOT には、次の 2 つの異なるカテゴリのコストが含まれる場合があります。

- 選択したプロバイダーを介した SMS と音声配信のテレフォニー プロバイダーのコスト。
- Azure関数とサブスクリプションにデプロイされたサポート リソースの Azure のコスト。

本番環境での認証トラフィックを CYOT または BYOT を使用するように切り替える前に、両方を確認します。

CYOT の場合、プロバイダーの料金は、Microsoft Security ストアで購入したオファーに従います。 BYOT の場合、料金はプロバイダーと直接合意した条件に従います。

[「テレフォニー プロバイダーとAzure のホスティング コストの見積もり」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/telephony-providers-faq#how-much-does-choose-your-own-telephony-provider-cost)を参照してください。

### CYOT のトラブルシューティング

SMS または音声の問題を診断するには、問題が認証と構成Microsoft Entra、CYOT または BYOT の統合、テレフォニー プロバイダーの配信のいずれにあるかを特定します。

診断ガイダンスとサポートを受ける場所については、[独自のテレフォニー プロバイダーを使用した SMS と音声のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-troubleshoot#monitor-and-troubleshoot-your-own-telephony-provider)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concept-telephony-risk-based-captcha"} -->
## テレフォニーベースのサインイン向けのリスクベースのボット対策確認 (CAPTCHA) - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-telephony-risk-based-captcha
- Summary: Microsoft Entra ID が SMS メッセージを送信したり、テレフォニー ベースのサインインの音声通話を発信したりする前に、リスクベースのボット対策検証について確認します。

Microsoft Entra IDでは、セーフガードを使用して、テレフォニー ベースのサインインの自動不正使用を軽減します。 場合によっては、Microsoft がサインインのための SMS メッセージを送信したり、音声通話を発信したりする前に、ユーザーが CAPTCHA などのリスクベースのボット対策検証手順を完了するよう求められる場合があります。 このセーフガードは、国際収益シェア詐欺 (IRSF) などのテレフォニー詐欺から保護するのに役立ちます。

テレフォニー詐欺の詳細と、Microsoftが不正行為の影響を制限する方法については、「[テレフォニー詐欺リスクについて理解する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-telephony-fraud)」を参照してください。

### アンチボット検証とは

この CAPTCHA エクスペリエンスのプロバイダーは Arkose Labs です。 認証フロー中に、ダイアログでチャレンジが開きます。 この対話は、Microsoft が SMS メッセージを送信したり音声通話を行ったりする前に、その要求が人によって行われていることを確認するのに役立ちます。

エクスペリエンスはリスクベースであり、クライアントの動作シグナルを使用するため、すべてのユーザーまたは認証の試行が影響を受けるわけではありません。 Microsoftでは、ボット対策の検証がいつ表示されるかを決定するリスク基準や実装の詳細は公開されません。

### どのようなユーザー体験か

アンチボット検証が必要な場合、ユーザーは Microsoft が SMS メッセージを送信するか、音声通話を発信する前に検証手順を完了する必要があります。 ユーザーが検証手順を完了できない場合は、もう一度試すか、別の使用可能な認証方法を使用する必要があります。 CAPTCHA ダイアログが読み込まれない場合は、組織で Arkose Labs ドメインを許可することが必要になる場合があります。 詳細については、「ネットワーク要件」を参照してください。

ヘルプ デスク チームは、次のことを伝えるべきです。

- SMS と音声認証は、このセーフガードによって削除されません。
- ユーザーは、SMS メッセージまたは音声通話を受信する前に、ボット対策の検証手順を完了する必要がある場合があります。
- 検証手順が読み込まれない場合、問題はネットワークまたはファイアウォールの制限に関連している可能性があります。 詳細については、「ネットワーク要件」を参照してください。
- ユーザーは、可能であれば、別の使用可能なテレフォニー以外の認証方法を使用する必要があります。 テレフォニー以外の方法は安全性が高く、このセーフガードの対象ではなく、ユーザー エクスペリエンスが向上する可能性があります。

### ネットワークの要件

アンチボット検証は、認証フロー中に読み込まれるリソースに依存する場合があります。 組織で制限付きファイアウォール、プロキシ、または Web フィルターを使用している場合、必要なエンドポイントが許可されていない場合、ユーザーが検証の完了をブロックされる可能性があります。

認証中に Arkose Labs 検証チャレンジの読み込みと完了を許可するには、ファイアウォール、プロキシ、セキュア Web ゲートウェイを構成して、ユーザーのデバイスから次への TCP ポート 443 経由のアウトバウンド HTTPS トラフィックを許可します。

- `*.arkoselabs.com`
- `arkoselabs.com`

ルールがすべてのサブドメインを対象とするように、製品のワイルドカード ドメインまたは完全修飾ドメイン名 (FQDN) 許可リスト構文を使用します。 一部の製品は、ワイルドカード エントリではベース ドメインに一致しないため、両方のドメインを追加します。

また、次の点も確認してください。

- DNS フィルタリングポリシーと Web コンテンツ/カテゴリフィルタリングポリシーがこれらのドメインをブロックせず、許可ルールがカテゴリベースのブロックよりも優先されることを確認してください。
- これらのドメインは TLS/SSL 検査 (HTTPS 復号化) から除外されるため、チャレンジの読み込みや検証が妨げられることがあります。

### ユーザーとヘルプ デスク向けの準備をする

リスクベースのアンチボット検証を準備するには:

- 一部の SMS および音声認証の試行では、Microsoft が SMS メッセージを送信したり音声通話を発信したりする前に、ボット対策の確認が必要になる場合があることをユーザーに伝えます。
- リスクベースのセーフガードが適用されるときに検証手順が必要であることをヘルプ デスク チームが認識していることを確認します。
- 検証エクスペリエンスが読み込まれない場合は、ネットワーク要件を確認します。
- パスキーなど、可能な場合はフィッシングに強い認証方法を登録して使用するようユーザーに勧めます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/concepts-azure-multi-factor-authentication-prompts-session-lifetime"} -->
## Microsoft Entra 多要素認証のプロンプトとセッションの有効期間 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/concepts-azure-multi-factor-authentication-prompts-session-lifetime
- Summary: Microsoft Entra 多要素認証での再認証プロンプトの推奨構成と、セッションの有効期間の適用方法について説明します。

Microsoft Entra ID には、ユーザーが再認証を必要とする頻度を決定する複数の設定があります。 この再認証には、パスワード、Fast IDentity Online (FIDO)、パスワードレス Microsoft Authenticator など、第 1 要素のみが関係するものがあります。 または、多要素認証 (MFA) が求められる場合もあります。 これらの再認証の設定は、必要に応じて、独自の環境と目的のユーザー エクスペリエンスに合わせて構成することができます。

ユーザー サインインの頻度に関する Microsoft Entra ID の既定の構成は、90 日間のローリング ウィンドウです。 ユーザーに資格情報を求めることはしばしば目的にかなっているように思われますが、不足の結果に終わる可能性があります。 考えることなしに資格情報を入力するようにユーザーが訓練されている場合、悪意のある資格情報プロンプトに情報を意図せず渡してしまうことがあります。

ユーザーに再度サインインを求めないというのは、危険だと思われるかもしれません。 ただし、IT ポリシーの違反があれば、セッションは取り消されます。 たとえば、パスワードの変更、非準拠のデバイス、アカウントの無効化操作などがあります。 また、[Microsoft Graph PowerShell を使用して明示的にユーザーのセッションを取り消す](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users.actions/revoke-mgusersigninsession)こともできます。

この記事では、推奨される構成と、さまざまな設定のしくみと相互作用について説明します。

### 推奨設定

適切な頻度でサインインするように要求することで、セキュリティと使いやすさのバランスをユーザーに付与するには、次の構成をお勧めします。

- Microsoft Entra ID P1 または P2 を持っている場合:
    - [マネージド デバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/overview)または[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) を使用して、アプリケーション間でシングル サインオン (SSO) を有効にします。
    - 再認証が必要な場合は、Microsoft Entra 条件付きアクセスの[サインイン頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime)ポリシーを使用します。
    - アンマネージド デバイスからサインインするユーザーやモバイル デバイスのシナリオでは、永続的ブラウザー セッションは望ましくない場合があります。 または、条件付きアクセスを使用して、**サインイン頻度**ポリシーで永続的ブラウザー セッションを有効にすることもできます。 サインイン リスクに基づいて、期間を適切な時間に制限すると、リスクの低いユーザーほどセッション継続時間が長くなります。
- Microsoft 365 Apps ライセンスまたは Microsoft Entra ID Free ライセンスを持っている場合:
    - [マネージド デバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/overview)または [シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) を使用して、アプリケーション間で SSO を有効にします。
    - **[サインインしたままにするオプションを表示する]** オプションを有効のままにして、ユーザーがサインイン時に **[サインインの状態を維持しますか?]** に同意するようガイドします。
- モバイル デバイス シナリオの場合、ユーザーが Microsoft Authenticator アプリを必ず使用するようにします。 このアプリは他の Microsoft Entra ID フェデレーション アプリへのブローカーとして使用され、デバイスの認証プロンプトを減らします。

この調査では、ほとんどのテナントに対してこれらの設定が適切であることが示されています。 これらの **[多要素認証を記憶する]** や **[サインインしたままにするオプションを表示する]** などの設定の組み合わせによっては、ユーザーが認証を頻繁に行うように求めるメッセージが表示される可能性があります。 通常の再認証プロンプトでは、ユーザーの生産性が低下し、攻撃に対して脆弱になる可能性があります。

### Microsoft Entra セッションの有効期間を構成する

ユーザーの認証プロンプトの頻度を最適化するには、Microsoft Entra セッションの有効期間を構成します。 ビジネスおよびユーザーのニーズを理解し、環境に最適なバランスを提供する設定を構成してください。

#### セッション有効期間のポリシー

セッションの有効期間が設定されていない場合、ブラウザー セッションに永続的な Cookie はありません。 ユーザーがブラウザーを閉じて開くたびに、再認証を求めるプロンプトが表示されます。 Office クライアントでは、既定の期間は 90 日のローリング ウィンドウです。 この既定の Office 構成では、ユーザーが自分のパスワードをリセットした場合、またはセッションで非アクティブな状態が 90 日を超えた場合、ユーザーは必要な第 1 要素と第 2 要素を使用して再認証を行う必要があります。

Microsoft Entra ID の ID がないデバイスでは、ユーザー向けに複数の MFA プロンプトが表示される場合があります。 各アプリケーションに他のクライアント アプリと共有されていない独自の OAuth 更新トークンがあると、複数のプロンプトが表示されます。 このシナリオでは、MFA を使用して OAuth 更新トークンを検証するよう各アプリケーションから要求されるため、MFA によって複数回プロンプトが表示されます。

Microsoft Entra ID では、セッションの有効期間に関する最も制限の厳しいポリシーによって、ユーザーが再認証を必要とするタイミングが決まります。 次の両方の設定を有効にするシナリオについて考えてみましょう。

- **[サインインしたままにするオプションを表示する]**。永続的なブラウザー Cookie が使用されます。
- **[多要素認証を記憶する]**。14 日間、値が保持されます。

この例では、ユーザーは 14 日ごとに再認証する必要があります。 この動作は、**[サインインしたままにするオプションを表示する]** 自体でブラウザーでユーザーに再認証を要求としない場合でも、最も制限の厳しいポリシーに従います。

#### マネージド デバイス

Microsoft Entra 参加または Microsoft Entra ハイブリッド参加を使用して Microsoft Entra ID に参加しているデバイスは、アプリケーション間で SSO を使用するために、[プライマリ更新トークン (PRT)](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-primary-refresh-token) を受け取ります。

この PRT を使用すると、ユーザーはデバイスに一度サインインすることができ、IT スタッフはデバイスがセキュリティとコンプライアンスの基準を満たしているかどうかを確認できます。 アプリまたはシナリオによっては、参加しているデバイスでより頻繁にサインインするようにユーザーに求める必要がある場合は、条件付きアクセスの[サインイン頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime)ポリシーを使用できます。

#### サインインしたままにするオプション

ユーザーが、サインイン中に **[サインインの状態を維持しますか?]** プロンプト オプションで **[はい]** を選択した場合、永続的な Cookie がブラウザーに設定されます。 この永続的な Cookie は、第 1 要素と第 2 要素を記憶し、ブラウザーでの認証要求にのみ適用されます。

[Image: サインインしたままの状態を続けるよう求めるメッセージの例のスクリーンショット]

Microsoft Entra ID P1 または P2 ライセンスをお持ちの場合は、**[永続ブラウザー セッション]** に条件付きアクセス ポリシーを使うことをお勧めします。 このポリシーは、**[サインインしたままにするオプションを表示する]** の設定を上書きして、ユーザー エクスペリエンスを向上させます。 Microsoft Entra ID P1 または P2 ライセンスをお持ちでない場合は、ユーザーに対して **[サインインしたままにするオプションを表示する]** 設定を有効にすることをお勧めします。

ユーザーがサインインの状態を維持するためのオプションの構成の詳細については、[\[サインインの状態を維持しますか?\] プロンプトの管理に関する記事](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-stay-signed-in-prompt)を参照してください。

#### 多要素認証を記憶するオプション

**[多要素認証を記憶する]** 設定では、1 日から 365 日までの間の値を設定できます。 ユーザーがサインイン時に **[今後 X 日間はこのメッセージを表示しない]** オプションを選択すると、永続的 Cookie がブラウザーに設定されます。

[Image: サインイン要求の承認を求めるメッセージの例のスクリーンショット]

この設定によって Web アプリの認証回数が減りますが、Office クライアントなどの最新の認証クライアントで認証回数が増えます。 これらのクライアントでは、通常、パスワードのリセットまたは 90 日の非アクティブな状態の経過後にのみメッセージが表示されます。 ただし、この値を 90 日間より短く設定すると Office クライアントの既定 MFA プロンプトが短縮され、再認証の頻度が増加します。 この設定を **[サインインしたままにするオプションを表示する]** または条件付きアクセス ポリシーと組み合わせて使用すると、認証要求回数が増える場合があります。

**[多要素認証を記憶する]** を使用し、Microsoft Entra ID P1 ライセンスまたは P2 ライセンスをお持ちの場合には、これらの設定を条件付きアクセスの**サインイン頻度**に移行することを検討してください。 それ以外の場合は、代わりに **[サインインしたままにするオプションを表示する]** を使用することを検討してください。

詳細については、「[多要素認証を記憶する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings#remember-multi-factor-authentication)」を参照してください。

#### 条件付きアクセスを使用した認証セッション管理

管理者は **[サインインの頻度]** ポリシーを使用して、クライアントとブラウザーの両方の第 1 要素と第 2 要素の両方に適用されるサインインの頻度を選択できます。 認証セッションを制限する必要があるシナリオでは、マネージド デバイスの使用と共にこれらの設定を使用することをお勧めします。 たとえば、重要なビジネス アプリケーションの認証セッションを制限しなければならないことがあります。

**[永続的ブラウザー セッション]** では、ユーザーはブラウザー ウィンドウを閉じてから再度開いた後でもサインインした状態を維持できます。 **[サインインしたままにするオプションを表示する]** 設定と同様に、これによりブラウザーに永続的な Cookie が設定されます。 ただし、これは管理者が構成するため、ユーザーが **[サインインの状態を維持しますか?]** オプションで **[はい]** を選択する必要はありません。 そのため、ユーザー エクスペリエンスが向上します。 **[サインインしたままにするオプションを表示する]** オプションを使用する場合には、代わりに **[永続的ブラウザー セッション]** ポリシーを有効にすることをお勧めします。

詳細については、「[適応型セッション有効期間ポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime)」をご覧ください。

#### 構成可能なトークンの有効期間

**[構成可能なトークンの有効期間]** 設定を使用すると、Microsoft Entra ID が発行したトークンの有効期間を構成できます。 **条件付きアクセスを使用した認証セッション管理**がこのポリシーに置き換わります。 現在、**構成可能なトークンの有効期間**を使用している場合は、条件付きアクセス ポリシーへの移行を開始することをお勧めします。

### テナント構成を確認する

さまざまな設定のしくみと推奨される構成を理解したので、次はテナントの構成を確認します。 最初に、サインイン ログを参照して、サインイン時にどのセッションの有効期間ポリシーが適用されたかを把握することができます。

各サインイン ログで、 **[認証の詳細]** タブに移動して、 **[セッションの有効期間ポリシーが適用されました]** を確認します。 詳細については、[サインイン ログ アクティビティの詳細についての学習](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-in-log-activity-details)に関する記事を参照してください。

[Image: [認証の詳細] のスクリーンショット。]

**[サインインしたままにするオプションを表示する]** オプションを構成するか見直すには、次の操作を実行します。

重要

Microsoft は、アクセス許可が最も少ないロールを使用することを推奨しています。 このプラクティスは、組織のセキュリティを強化するのに役立ちます。 グローバル管理者は、緊急シナリオに限定する必要がある、または既存のロールを使用できない場合に、高い特権を持つロールです。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **Entra ID**&gt;**Custom Branding** に移動します。 ロケールごとに **[サインインしたままにするオプションを表示する]** を選択します。
3. **[はい]** を選択し、**[保存]** を選択します。

信頼されたデバイスで多要素認証を記憶するには、次の操作を実行します。

1. [認証ポリシー管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**多要素認証**に移動します。
3. **[構成]** で、 **[追加のクラウドベースの MFA 設定]** を選択します。
4. **[多要素認証サービス設定]** ペインで、**[多要素認証を記憶する]** 設定までスクロールして、チェックボックスを選択します。

サインインの頻度と永続的なブラウザー セッションに条件付きアクセス ポリシーを構成するには、次の操作を実行します。

1. [条件付きアクセス管理者](https://entra.microsoft.com)以上として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. **Entra ID**&gt;**Conditional Access** に移動します。
3. この記事で推奨しているセッション管理オプションを使用して、ポリシーを構成します。

トークンの有効期間を確認するには、[Microsoft Graph PowerShell を使用して Microsoft Entra ポリシーのクエリを実行します](https://learn.microsoft.com/ja-jp/entra/identity-platform/configure-token-lifetimes)。 使用しているすべてのポリシーを無効にします。

テナントで複数の設定が有効になっている場合は、使用可能なライセンスに基づいて設定を更新することをお勧めします。 たとえば、Microsoft Entra ID P1 ライセンスあるいは P2 ライセンスをお持ちの場合は、**[サインインの頻度]** および **[永続的ブラウザー セッション]** の条件付きアクセス ポリシーのみを使用する必要があります。 Microsoft 365 Apps ライセンスまたは Microsoft Entra ID Free ライセンスをお持ちの場合は、**[サインインしたままにするオプションを表示する]** の構成を使用する必要があります。

構成可能なトークンの有効期間が有効になっている場合、この機能はすぐに削除されることに注意してください。 条件付きアクセス ポリシーへの移行を計画します。

ライセンスに基づく推奨事項を次の表に示します。

| カテゴリ | Microsoft 365 Apps または Microsoft Entra ID Free | Microsoft Entra ID P1 または P2 |
| --- | --- | --- |
| SSO | [Microsoft Entra 参加](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)、[Microsoft Entra ハイブリッド参加](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-hybrid-join)、またはアンマネージド デバイス向けの[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) | Microsoft Entra 参加または Microsoft Entra ハイブリッド参加 |
| 再認証の設定 | **サインインしたままにする表示オプション**。 | サインインの頻度と永続的なブラウザー セッションの条件付きアクセス ポリシー |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos"} -->
## Microsoft Entra Kerberos を使用してクラウド専用 ID のオンプレミス リソース アクセスを構成する (プレビュー) - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos
- Summary: クラウド専用ユーザーとエージェント ユーザーが Kerberos で保護されたオンプレミス リソースにアクセスできるように、Microsoft Entra Kerberos を構成する方法について説明します。

Microsoft Entra Kerberos は Kerberos サービス チケットを発行できます。これにより、クラウド専用 Microsoft Entra ユーザーまたはエージェント ユーザーが Kerberos で保護されたオンプレミスのアプリケーションまたはリソースに対して認証を行うことができます。 リソースはチケットを検証し、チケットの特権属性証明書 (PAC) のセキュリティ識別子 (SID) を使用して、既存のWindowsアクセス制御モデルを使用してアクセスを承認します。

この記事では、*クラウド専用ユーザー*とは、ホーム テナントがリソースのチケットを発行するように構成されたMicrosoft Entra テナントであり、対応する Active Directory Domain Services (AD DS) ユーザー アカウントを持たないユーザーを指します。 エージェント ユーザーは、 エージェント ユーザー サポートで個別に説明されています。

この記事では、B2B ゲスト ID をサポート対象として規定していません。 ゲスト アクセスには、サポートされているクライアント、認証フロー、チケット発行、およびリソース承認のシナリオ固有の確認が必要です。

この記事では、次の構成で概念実証環境を構成する方法について説明します。

- Microsoft Entra に参加している Windows クライアント。
- AD DS ドメイン。
- Kerberos で保護されたリソースをホストする、AD DS に参加している Windows Server。
- リソースを表すMicrosoft Entra アプリケーションの登録。
- グループと Kerberos キーの同期のための Microsoft Entra Cloud Sync。
- クライアントとリソース間のネットワーク接続。

この手順では、サーバー メッセージ ブロック (SMB) ファイル共有を例として使用します。 サーバー名、サービス プリンシパル名 (SPN)、ポート、アクセス許可の例を、ご使用のリソースの値に置き換えます。 たとえば、SMB リソースでは、 `cifs` サービス クラスと TCP ポート 445 が使用されます。別のアプリケーションでは、独自のサービス クラスとネットワーク要件が使用されます。

Important

この機能はプレビュー中です。 テナントとターゲット リソースがこのプレビューをサポートしていることを確認し、運用環境のリソースに使用する前にテスト環境で構成を検証します。 リソースは、チケット PAC 内の SID を使用した Kerberos 認証と承認をサポートする必要があります。これらの手順では、パスワードまたは別の AD DS ユーザー アカウントを必要とするアプリケーションは有効になりません。

### 認証フローを理解する

Microsoft Entra ID は、ID を認証し、対象サービスに対する Kerberos サービス チケットを発行します。 アプリケーション サーバーは、ローカル サービス キーを使用してチケットの暗号化を解除し、検証します。

認証、承認、およびネットワーク接続は別です。

- **認証**: Microsoft Entra ID は、ターゲット サービスに関連付けられているキー マテリアルで暗号化された Kerberos サービス チケットを発行します。 ターゲット サービスは、ローカル キーを使用してチケットの暗号化を解除し、検証します。
- **認可**: 有効なチケットは自動的にアクセス権を付与しません。 ターゲット サービスは、PAC のユーザー SID とグループ SID を使用して、共有と NTFS アクセス制御リスト (ACL) を評価します。
- **ネットワーク接続**: クライアントとサーバー間の接続は、チケット発行パスとは無関係です。 名前解決とリソースへの TCP 接続を提供する、Microsoft Entra Private Accessなど、サポートされている任意のネットワーク接続を使用できます。

[Image: Microsoft Entra IDから Kerberos サービス チケットを取得し、それを使用してオンプレミスの SMB サーバーにアクセスするクラウド専用 ID を示す図。]

認証フローは次のように動作します。

1. クラウド専用 ID を持つユーザーは、Microsoft Entra に参加している Windows デバイスにサインインします。
2. Windowsは、Microsoft Entra IDからプライマリ更新トークン (PRT) とクラウド チケット付与チケット (クラウド TGT) を取得します。
3. ユーザーは、 `\\WS1.contoso.com\share`などの SMB ファイル共有を開きます。
4. Windows Kerberos クライアントは、クラウド TGT を使用して、 などの SMB サービス プリンシパル名 (SPN) のサービス チケットを要求します。
5. Microsoft Entra ID SPN に関連付けられているリソース アプリケーションを検索し、そのチケット構成と同期されたサービス キーを読み取ります。
6. Microsoft Entra IDは、構成されたユーザー SID とグループ SID を解決し、PAC を構築します。
7. Microsoft Entra IDは、SMB サービスの AES-256 Kerberos サービス チケットを発行します。
8. Windows TCP 445 経由で SMB サーバーに接続し、単純で保護された GSSAPI ネゴシエーション メカニズム (SPNEGO) Kerberos 要求でチケットを送信します。
9. SMB サーバーはチケットの暗号化を解除し、要求を検証し、PAC を読み取ります。
10. 必要に応じて、SMB サーバーはドメインのセキュア チャネルを使用して、PAC 検証のためにドメイン コントローラーに問い合わせます。 この接続は、クライアントからサーバーへの SMB パスとは別です。
11. Windows PAC 内の SID からアクセス トークンを構築します。 SMB サーバーは、共有 ACL と NTFS ACL を SID と比較します。
12. SMB サーバーは、ACL 評価に基づいてアクセスを許可または拒否します。
13. Windowsは、有効期限が切れるまでキャッシュされたサービス チケットを再利用します。

Microsoft Entra Private Accessを使用する場合、Global Secure Access クライアントは、プライベート アクセス トンネルを介して SMB 接続をルーティングします。 プライベート ネットワーク コネクタは接続を受信し、TCP 445 トラフィックを SMB サーバーに転送します。 Kerberos 認証フローでは、Microsoft Entra Private Accessは必要ありません。

### エージェント ユーザー サポート

Microsoft Entra Kerberos では、Microsoft Entra Kerberos を使用するように構成された Kerberos で保護されたリソースにエージェント ユーザーがアクセスする場合、そのユーザーをサポートしています。

エージェント ユーザーはMicrosoft Entra IDで管理され、Active Directory Domain Services (AD DS) に対応するユーザー アカウントがありません。 これらの ID では、完全な AD TGT を取得するために AD DS ユーザー アカウントを必要とする従来の AD DS Kerberos のフローは利用できません。

代わりに、エージェント ユーザーはクラウド TGT を使用して、Microsoft Entra Kerberos を使用するように構成されたリソースの Kerberos サービス チケットを Microsoft Entra ID から要求できます。

エージェント ユーザーの場合は、Windows 365 for Agents でサポートされているエージェント ユーザー セッション フローを使用して、Windows セッションを確立します。 エージェント ユーザー セッションは、サポートされているエージェント ユーザー認証フローを通じて確立され、Kerberos で保護されたリソースへアクセスする前に PRT とクラウド TGT を取得する必要があります。 エージェント ユーザー セッションを確立するための代替手段として、人間ユーザーによるパスワード サインインはサポートされていません。

Important

エージェント ユーザー アクセスはプレビュー シナリオであり、サポートされているエージェント ユーザー環境と認証フローが必要です。 Microsoft Entra Kerberos アクセスをテストする前に、該当する Agent User と Windows 365 for Agents のプレビュー前提条件を完了し、Agent User の Windows セッションを開始します。 エージェント ユーザー認証フローの代わりに、人間のユーザーのパスワード サインインを使用しないでください。

認証フローは次のとおりです。

1. エージェント ユーザーは、サポートされているエージェント ユーザー認証フローを通じてWindows セッションを確立します。 詳細については、「オンプレミスのアプリケーションとリソースにアクセスするためのクラウド PC の設定」を参照してください。
2. セッション確立の一環として、Microsoft Entra IDは、後続のMicrosoft Entra Kerberos 認証のためにWindows クライアントによって使用される PRT とクラウド TGT を発行します。
3. エージェント ユーザーが Kerberos Microsoft Entra使用するように構成されたリソースにアクセスすると、Windowsはクラウド TGT を使用してターゲット サービスのサービス チケットを要求します。
4. Microsoft Entra IDは、ターゲット サービスに関連付けられているキー マテリアルを使用して Kerberos サービス チケットを発行します。
5. クライアントは、ターゲット リソースにサービス チケットを提示します。
6. ターゲット リソースは、対応するサービス キーを使用してチケットの暗号化を解除し、検証します。
7. 認証後、ターゲット リソースはチケット内の認証情報 (特権属性証明書 (PAC) の適用可能なセキュリティ識別子 (SID) を含む) を使用して、アクセスが許可されているかどうかを判断します。

オンプレミス リソースの場合は、Microsoft Entra Kerberos を使用するようにリソースを構成する必要があります。 これには、ターゲット サービスが検証できるサービス チケットを発行するために必要な情報とキー マテリアルを Microsoft Entra ID が持つようにリソースを構成することが含まれます。

Important

エージェント ユーザーのサポートは、他のユーザーの Kerberos ルーティング動作を変更しません。 ターゲット リソースに関連付けられている Kerberos 領域によって、チケット フローが決まります。 Kerberos Microsoft Entra使用するように構成されたリソースでは、Microsoft Entra Kerberos チケット フローが使用されますが、AD DS 領域に関連付けられているリソースでは従来の AD DS Kerberos フローが引き続き使用されます。

詳細については、「 [Kerberos チケット フローの選択方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#how-the-kerberos-ticket-flow-is-selected)」を参照してください。

Kerberos チケットの発行とターゲット リソースへのネットワーク接続は別々です。 クライアントには、ターゲット リソースのネットワーク接続と名前解決が必要です。 Microsoft Entra Private Accessを使用する場合、グローバル セキュリティで保護されたアクセス クライアントは、オンプレミス リソースへのネットワーク パスを提供できます。

### Prerequisites

開始する前に、次の内容があることを確認します。

- このMicrosoft Entra Kerberos プレビューにアクセスできるMicrosoft Entra テナント。
- サポートされている Microsoft Entra 参加済みの Windows クライアント。 [クラウド専用 ID のサポートされているWindowsバージョン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#supported-windows-versions-for-cloud-only-identities)を確認し、ターゲット ワークロードとエージェント実行環境の要件を確認します。
- ドメイン ネーム システム (DNS) 解決が動作するオンプレミスの AD DS ドメイン。
- AD DS に参加し、Kerberos で保護されたリソースをホストするWindows サーバー。
- サービスを実行する AD DS アカウントに登録されている一意の SPN。 SMB ファイル共有の場合、SPN の例は `cifs/WS1.contoso.com` です。
- AD DS のリソース オブジェクトにアクセスできる Microsoft Entra Cloud Sync プロビジョニング エージェント。
- AD DS セキュリティ グループを作成または再利用し、リソースへのアクセス権を付与するアクセス許可。
- クライアントからリソースへのサポートされているネットワーク経路。
- Microsoft Entra Kerberos の信頼、リソース アプリケーション、および権限のグループ ソースを構成するための管理アクセス。 開始する前に、リンクされた構成記事のロールとアクセス許可の要件を確認してください。
- PowerShell の例で使用する Active Directory と Microsoft Graph の PowerShell モジュール。
- Kerberos キー同期を構成する管理者には、次の Microsoft Graph アクセス許可があります:

    - `Synchronization.Read.All`。
    - `Synchronization.ReadWrite.All`。
    - `Application.ReadWrite.All`。
    - `Directory.ReadWrite.All`。

各タスクに適した管理者アカウントとMicrosoft Graphアクセス許可を使用します。 グループ検証では `Group.Read.All`が使用され、キー検証では `Application.Read.All`が使用されます。 グループの権限ソースの転送には、「[グループの権限ソースの構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/how-to-group-source-of-authority-configure#prerequisites)」で説明されている追加のアクセス許可要件があります。

Note

リソース サーバーは AD DS に参加している必要があります。 Microsoft Entra 参加または Microsoft Entra ハイブリッド参加する必要はありません。

### 手順 1: オンプレミスのアプリケーションとリソースにアクセスするようにクラウド PC を設定する

多くの組織は、プライベート ネットワークに残っているアプリケーションとデータに依存しています。 エージェントは、オンプレミスのファイル共有上のファイルにアクセスしたり、内部アプリケーションを操作したり、API を提供しないレガシ アプリケーションでタスクを完了したりする必要がある場合があります。

Windows 365 for Agents は、エージェントがこの作業を実行できるマネージド クラウド PC を提供します。 サポートされているオンプレミス リソースへのアクセスを構成し、エージェントが使用できるリソースを制御できます。 タスクがブラウザーまたはデスクトップ アプリケーションとの対話を必要とする場合、エージェントはクラウド PC からアプリケーションのユーザー インターフェイスを使用できます。

エージェントのワークロードの場合は、次の手順を実行してください。 サポートされている既存のWindows クライアントでクラウド専用の人間ユーザーのアクセスを構成する場合は、手順 2 に進みます。

1. エージェントが使用できる Windows 365 for Agents クラウド PC プールを設定します。 課金を構成し、クラウド PC のプロビジョニング ポリシーを作成します。 前提条件とセットアップ手順については、「エージェントの[Windows 365のプロビジョニング ポリシーを作成する](https://learn.microsoft.com/ja-jp/windows-365/agents/create-provisioning-policy-agents)」を参照してください。
2. クラウド PC が Microsoft Entra に参加していて、前提条件の Windows バージョンの要件を満たしていることを確認します。

プライベート ネットワーク パスを構成し、Microsoft Entra Private Access を使用する場合は、手順 6 で Global Secure Access client をインストールします。 Kerberos アクセスをテストする前に、「エージェント ユーザー サポート」で説明されているサポート対象のエージェント ユーザー認証フローを使用して、エージェント ユーザーの Windows セッションを確立してください。

#### クラウド PC のセットアップのトラブルシューティング

クラウド PC の問題については、「[Windows 365のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows-365/enterprise/troubleshooting)」を参照してください。 エージェント プールのプロビジョニングの失敗または警告については、[Agents のプロビジョニング エラーに関する Windows 365 のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-365/windows-365-agents-pool-errors)を参照してください。

これらの記事では、クラウド PC 環境について説明します。 Microsoft Entra Private Access ネットワーク パスにはネットワーク接続のトラブルシューティングを、チケット取得には[Microsoft Entra Kerberos のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-microsoft-entra-kerberos)を使用します。

### 手順 2: オンプレミス環境を準備する

Kerberos で保護されたリソースとその SPN を識別して、Microsoft Entra Kerberos 用に既存のオンプレミス アプリケーションを準備します。 アクセスの承認に使用する AD DS セキュリティ グループを構成し、手順 3 で説明されているように、そのグループをアプリケーションの既存のアクセス制御リスト (ACL) に適用します。

#### Microsoft Entra Kerberos 信頼を構成する

AD DS ドメイン向けの Microsoft Entra Kerberos 信頼を構成します。 この構成により、AD DS が Kerberos キー配布センター (KDC) としての Microsoft Entra ID を信頼する受信信頼関係が確立されます。

手順については、「[Microsoft Entra Kerberos 信頼を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-microsoft-entra-kerberos-trust)」を参照してください。

#### Kerberos で保護されたリソースを構成する

1. リソース サーバーが AD DS ドメインに参加していることを確認します。
2. Kerberos 認証とその既存の SID ベースの承認メカニズムを使用するようにアプリケーションまたはリソースを構成します。
3. クライアントから DNS を使用してサーバーの完全修飾ドメイン名 (FQDN) を解決できることを確認します。
4. サービスを実行する AD DS アカウントを特定し、そのアカウントにその SPN を登録します。 SMB ファイル共有の場合、次の例では、`cifs/WS1.contoso.com` コンピューター アカウントに `WS1` を登録します。

    ```console
    setspn -S cifs/WS1.contoso.com WS1
    ```
5. サービス アカウントに登録されている SPN を確認します。 SMB の例:

    ```console
    setspn -L WS1
    ```

Important

各 SPN は、Kerberos で保護されたサービスを実行するアカウントを一意に識別する必要があります。 SPN が重複しているか正しくないと、Kerberos 認証が失敗する可能性があります。

詳細については、「[サービス プリンシパル名](https://learn.microsoft.com/ja-jp/windows/win32/ad/service-principal-names)」および「[SPN を構成する方法](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/how-to-configure-spn?tabs=add%2Caduc)」を参照してください。

### 手順 3: 認可グループを構成する

AD DS セキュリティ グループを使用してオンプレミス アプリケーションにアクセスし、グループをMicrosoft Entra IDに同期します。 グループの管理を Microsoft Entra ID に移行すると、クラウドのみのユーザーとエージェント ユーザーがメンバーになり、グループの既存のオンプレミス SID を維持できます。 アプリケーションは、これらの ID が Microsoft Entra Kerberos を介してリソースにアクセスする場合でも、既存のグループと SID ベースの承認モデルを引き続き使用できます。

#### グループを作成して同期する

1. リソースへのアクセスを許可する既存の AD DS セキュリティ グループを特定するか、作成します。 例:

    ```powershell
    New-ADGroup `
        -Name "Kerberos resource users" `
        -SamAccountName "KerberosResourceUsers" `
        -GroupCategory Security `
        -GroupScope Global
    ```
2. 既存のアクセス制御メカニズムを使用して、セキュリティ グループにアクセス許可を与えるようにオンプレミスのアプリケーションまたはリソースを構成します。 アクセスに必要なアクセス許可をグループに付与します。

    たとえば、SMB ファイル共有の場合は、共有と NTFS ACL にグループを追加します。 別の Kerberos で保護されたアプリケーションの場合は、アプリケーションの既存のグループまたは SID ベースの認可ポリシーでグループを構成します。
3. Microsoft Entra Cloud Sync を構成して、グループをMicrosoft Entra IDにプロビジョニングします。 詳細については、「[Microsoft Entra Cloud Sync を構成する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure)」を参照してください。
4. 同期が完了するまで待ちます。
5. 同期されたグループにクラウド SID とオンプレミス SID の両方があることを確認します。

    ```powershell
    Connect-MgGraph -Scopes "Group.Read.All"
    
    Get-MgGroup `
        -Filter "displayName eq 'Kerberos resource users'" `
        -Property Id,DisplayName,SecurityEnabled,SecurityIdentifier,OnPremisesSecurityIdentifier,OnPremisesSyncEnabled |
        Format-List
    ```

    `OnPremisesSyncEnabled`が`True`されていること、および`SecurityIdentifier`と`OnPremisesSecurityIdentifier`に値が含まれていることを確認します。 クエリが同じ表示名を持つ複数のグループを返す場合は、目的のグループをオブジェクト ID で識別します。 権限の付与元を転送する前に、その ID と `OnPremisesSecurityIdentifier` を記録します。

#### グループの管理元を移行する

既定では、同期されたグループのメンバーシップは AD DS で管理されるため、クラウド専用の ID を Microsoft Entra ID に直接追加することはできません。 グループのソース オブ オーソリティを Microsoft Entra ID に移行し、オンプレミスの SID を維持したまま、クラウドでそのメンバーシップを管理できるようにします。

1. [テスト グループのソース オブ オーソリティを変換する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/how-to-group-source-of-authority-configure#convert-soa-for-a-test-group)に従い、`isCloudManaged` が `true` であることを確認します。
2. グループへのアクセスを必要とするクラウド専用ユーザーまたはエージェント ユーザーを追加します。
3. グループの `OnPremisesSecurityIdentifier` が転送前に記録した値と一致することを確認します。
4. オンプレミスのアプリケーションまたはリソースが、承認のためにセキュリティ グループのオンプレミス SID を引き続き参照していることを確認します。 このチェックにより、既存の SID ベースのアクセス制御構成が維持されます。

    たとえば、SMB ファイル共有の場合、共有アクセス許可と NTFS ACL の両方で、グループがオンプレミス SID によって引き続き表されていることを確認します。

### 手順 4: オンプレミス リソース向けに Microsoft Entra Kerberos を構成する

Microsoft Entra構成では、既存のオンプレミス Kerberos アプリケーションのクラウド表現が作成され、アプリケーションの SPN に関連付けられます。 手順 5 では、リソースの Kerberos キーをMicrosoft Entra IDに同期して、オンプレミス サーバーが復号化できるサービス チケットを KDC が発行できるようにします。

チケット PAC に、アプリケーションの既存のWindows承認モデルで必要なセキュリティ グループ SID が含まれるように、グループ クレームを構成します。 クラウド専用ユーザーまたはエージェント ユーザーは、アプリケーションが既存の AD DS グループと ACL に基づく認可モデルを引き続き使用しながら、Microsoft Entra Kerberos を介して認証できます。

#### リソース アプリケーションを作成する

Kerberos で保護されたオンプレミス リソースを表すアプリケーション登録を作成します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. **新規登録**を選択します。
4. リソース アプリケーションの名前を入力し、[ **登録**] を選択します。
5. アプリケーション (クライアント) ID とオブジェクト ID を記録します。
6. アプリケーション マニフェストを開き、 `api.requestedAccessTokenVersion` を `2` に設定して、マニフェストを保存します。
7. **API を公開する** を選択します。
8. [アプリケーション ID URI] の横にある **[追加]** を選びます。
9. アプリケーション (クライアント) ID とリソース SPN を含むアプリケーション ID URI を入力します。 SMB の例:

    ```text
    api://{application-client-id}/cifs/WS1.contoso.com
    ```
10. アプリケーション ID URI を保存します。
11. リソース アプリケーションの `tags` コレクションを更新して、アプリケーションをリソース SPN に関連付けます。 次のいずれかのオプションを使用します。

    - **Microsoft Entra 管理センター**: アプリケーション マニフェストを開き、`KerberosSync:<SPN>`値を`tags` コレクションに追加します。 SMB の例:

        ```json
        "tags": [
          "KerberosSync:cifs/WS1.contoso.com"
        ]
        ```
    - **Microsoft Graph PowerShell**: `Application.ReadWrite.All`アクセス許可を使用して接続し、リソース アプリケーションを取得し、そのタグを更新します。

        ```powershell
        Connect-MgGraph -Scopes "Application.ReadWrite.All"
        
        $app = Get-MgApplication -Filter "displayName eq 'My Application'"
        
        if (@($app).Count -ne 1) {
            throw "Expected exactly one resource application. Retrieve it by its application registration object ID."
        }
        
        Update-MgApplication `
            -ApplicationId $app.Id `
            -Tags @("Tag1", "Tag2", "KerberosSync:<SPN>")
        ```

        `My Application`をリソース アプリケーションの表示名に置き換え、`<SPN>`をリソース SPN (`cifs/WS1.contoso.com` など) に置き換えます。 表示名が一意でない場合は、代わりに `Get-MgApplication -ApplicationId "<application-registration-object-id>"` を使用してアプリケーションを取得します。

        `-Tags` パラメーターは、アプリケーションの既存のタグを置き換えます。 `Tag1`と`Tag2`を、環境内で必要な他のアプリケーション タグの完全なセットに置き換えます。 他のタグが必要ない場合は、 `KerberosSync:<SPN>` 値のみを含めます。

    Warning

    リソース サービス プリンシパルごとに個別の `KerberosSync:<SPN>` タグを 1 つだけ構成します。 現在のキー同期実装では、別の個別の `KerberosSync:` タグが存在する場合、サービス プリンシパルは照合対象から除外されます。 これにより、構成を保存できる場合でも、後続のキー更新を防ぐことができます。

    CIFS や MSSQLSvc などの個別のキー同期マッピングには、個別のリソース アプリケーションと対応するサービス プリンシパルを使用します。
12. マニフェストを更新した場合は、変更を保存してください。 Microsoft Graph PowerShell の更新では、別の保存は必要ありません。

アプリケーション ID URI と `KerberosSync` タグの SPN は、リソースに登録されている SPN と正確に一致している必要があります。

対応するエンタープライズ アプリケーションの**オブジェクト ID を** **Entra ID**&gt;**Enterprise アプリケーション**に記録します。 この ID は、手順 5 でキー検証用のリソース サービス プリンシパルを識別します。 アプリケーション登録のオブジェクト ID ではありません。

#### グループ SID クレームを構成する

Microsoft Entra Kerberos サービス チケットに必要なグループ SID を含めるように、リソース アプリケーションを構成します。

手順については、「[Microsoft Entra Kerberos チケットのオプションのグループ SID 要求を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-optional-group-claims-kerberos)」を参照してください。

既存の AD DS グループ SID を使用してアクセスを承認するリソースの場合:

1. `hybrid_group_onpremises_sids` の `groups` 要求の `additionalProperties` に `optionalClaims.kerberosTicket` を含めます。 このセレクターは、グループの元のオンプレミス SID を要求します。
2. 可能な場合は `ApplicationGroup` を使用し、リソースのエンタープライズ アプリケーションに承認グループを割り当てます。 このスコープでは、ID が属している割り当てられたグループのみが対象となります。
3. リソースで必要な場合にのみ、他の SID カテゴリを要求します。 クラウド グループ SID は、リソースの既存の ACL 内のオンプレミス SID の代わりではありません。

グループ スコープを制限すると、チケット サイズが小さくなり、最小特権の原則に従います。

### 手順 5: リソース Kerberos キーを同期する

オンプレミスのリソース サーバーが復号できるチケットを発行できるように、Microsoft Entra ID リソースの Kerberos サービス キーが必要です。 AD 間 Kerberos キー同期プロセスでは Microsoft Entra、Microsoft Entra Cloud Sync プロビジョニング エージェントを使用して、リソース SPN を所有する AD DS アカウントから対応するMicrosoft Entra リソースにキーを同期します。

#### リソースが対象であることを確認する

1. サービスを実行する AD DS アカウントに登録されている SPN を確認します。 SMB の例:

    ```console
    setspn -L WS1
    ```
2. AD DS アカウントがキー同期スコープの対象であるかどうかを確認します。 そのスコープで `RestrictedKrbHost` SPN を持つアカウントが除外されている場合は、アカウントでこれらの SPN を確認します。 SMB の例では、ワークロードがそれらに依存していない場合にのみ、次の SPN を削除します。

    ```console
    setspn -D RestrictedKrbHost/WS1 WS1
    setspn -D RestrictedKrbHost/WS1.contoso.com WS1
    ```
3. リソースの AD DS オブジェクトが重要なシステム オブジェクト (`isCriticalSystemObject = TRUE`) としてマークされていないことを確認します。

Caution

ワークロードが依存していないこと、およびキー同期スコープで削除が必要であることを確認した場合にのみ、SPN を削除します。 アカウントを同期の対象にするためだけに、必要な SPN を削除しないでください。

#### 同期構成の作成

次の例では、Microsoft Graph ベータ エンドポイントを使用します。 必要なアクセス許可を持つMicrosoft Graphアクセス トークンを使用して要求を送信します。 中かっこ内のすべての値とサンプル ドメインを環境の値に置き換えます。

ここで作成したプロビジョニング アプリケーションは、キーの同期を管理します。 これは、手順 4 で作成したリソース アプリケーションとは別です。

1. AD から Microsoft Entra Kerberos プロビジョニング アプリケーションをインスタンス化します。

    ```http
    POST https://graph.microsoft.com/beta/applicationTemplates/4617df1a-9dec-4a66-9a3b-61677870ec5c/instantiate
    Content-Type: application/json
    
    {
      "displayName": "Active Directory to Microsoft Entra ID Kerberos Provisioning"
    }
    ```
2. 応答からの `servicePrincipal.id` を `{servicePrincipalId}`として記録します。 もう一度取得する必要がある場合は、次を使用します。

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals?$filter=displayName eq 'Active Directory to Microsoft Entra ID Kerberos Provisioning'
    ```

    複数の結果の表示名が同じである場合は、インスタンス化要求が作成したサービス プリンシパルを使用します。
3. 同期ジョブを作成します。

    ```http
    POST https://graph.microsoft.com/beta/servicePrincipals/{servicePrincipalId}/synchronization/jobs
    Content-Type: application/json
    
    {
      "templateId": "AS2AADApplicationKerberosKeysSynchronization"
    }
    ```

    返されたジョブ `id` を `{jobId}`として記録します。
4. AD DS ドメイン情報を追加します。

    ```http
    PUT https://graph.microsoft.com/beta/servicePrincipals/{servicePrincipalId}/synchronization/secrets
    Content-Type: application/json
    
    {
      "value": [
        {
          "key": "Domain",
          "value": "{\"domain\":\"contoso.com\"}"
        }
      ]
    }
    ```
5. 同期ジョブを開始する:

    ```http
    POST https://graph.microsoft.com/beta/servicePrincipals/{servicePrincipalId}/synchronization/jobs/{jobId}/start
    ```
6. AD DS レプリケーションと次のプロビジョニング サイクルのために時間を置いてください。 プロビジョニング エージェント:

    1. 構成された SPN を所有する対象の AD DS オブジェクトを識別します。
    2. SPN と `KerberosSync:{SPN}` タグを使用して、オブジェクトをMicrosoft Entra アプリケーションに関連付けます。
    3. 対応するリソースの Kerberos キーを同期します。

#### キーの同期を確認する

アクセスをテストする前に、同期ジョブの状態とプロビジョニング ログを確認してください。

```http
GET https://graph.microsoft.com/beta/servicePrincipals/{servicePrincipalId}/synchronization/jobs/{jobId}
```

プロビジョニング エラーを解決します。 開始されたジョブだけでは、リソース キーが同期されたことは確認されません。

Microsoft Graph PowerShell を使用して、リソース サービス プリンシパルのキー資格情報を調べます。 プロビジョニング アプリケーションのサービス プリンシパル ID ではなく、手順 4 で記録したエンタープライズ アプリケーションのオブジェクト ID を使用します。

```powershell
Connect-MgGraph -Scopes "Application.Read.All"

(Get-MgServicePrincipal `
    -ServicePrincipalId "{resource-service-principal-object-id}" `
    -Property Id,AppId,DisplayName,KeyCredentials).KeyCredentials |
    Select-Object DisplayName,Type,Usage,CustomKeyIdentifier,StartDateTime,EndDateTime
```

`KeyCredentials` コレクションに同期されたリソース キーが含まれていることを確認します。 このコレクションには他の資格情報も含まれる可能性があるため、空でないコレクションだけでは不十分です。 プロビジョニング ログとアクセス テストを使用して、同期とチケットの暗号化解除を確認します。

### 手順 6: ネットワーク接続の構成

クライアントがオンプレミスのアプリケーションまたはリソースに安全にアクセスし、名前解決できることを確認します。 Microsoft Entra Private Accessを使用する場合は、プライベート リソースにトラフィックをルーティングするために必要なコネクタとアプリケーション セグメントを構成します。

たとえば、SMB ファイル共有の場合は、TCP 445 上のファイル サーバーへの接続を確保し、その FQDN ( `\\WS1.contoso.com\share` など) を使用してリソースにアクセスします。 別のアプリケーションの場合は、アプリケーションに必要なポートを許可します。

Microsoft Entra Private Accessを使用する場合:

1. プライベート アクセス トラフィック転送プロファイルを有効にします。 詳細については、「 [プライベート アクセス トラフィック転送プロファイルの管理」を](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-manage-private-access-profile)参照してください。
2. コネクタ グループを作成し、プライベート ネットワーク コネクタをインストールして、コネクタがアクティブであることを確認します。
3. リソースの FQDN と必要なポートを指定したアプリケーション セグメントを持つ Quick Access アプリケーションを構成します。 SMB ファイル共有では、ファイル サーバーと TCP ポート 445 を指定します。 詳細については、「 [クイック アクセスの構成」を](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-quick-access)参照してください。
4. 必要なユーザーまたはグループをクイック アクセス アプリケーションに割り当てます。 この割り当てはネットワーク アクセスを制御し、手順 4 で Kerberos リソース アプリケーションに承認グループを割り当てるのとは別です。
5. [Windows のグローバル セキュア アクセス クライアント](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-install-windows-client)をインストールし、プライベート アクセスがアクティブであることを確認します。 リンクされた記事のライセンスとクライアントの前提条件を確認します。

クライアントからの接続を確認します。 SMB の例:

```powershell
Test-NetConnection -ComputerName WS1.contoso.com -Port 445
```

`TcpTestSucceeded` が `True` であることを確認します。 名前解決に失敗した場合は、DNS 構成を確認してください。 Microsoft Entra Private Access については、「[プライベート DNS 構成](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-quick-access#add-private-dns-suffixes)」を参照してください。

Microsoft Entra Private Accessはネットワーク パスを提供します。Kerberos の信頼、キーの同期、または承認の構成は置き換えられません。

#### ネットワーク接続のトラブルシューティング

Microsoft Entra Private Accessでネットワーク接続の問題が発生した場合は、次の現象に一致する記事を使用してください。

- Microsoft Entra プライベート ネットワーク コネクタをインストールまたは構成できない場合は、「[Microsoft Entra プライベート ネットワーク コネクタのインストールに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/global-secure-access/troubleshoot-connectors)」を参照してください。 この記事では、インストール、登録、接続、証明書、コネクタの機能について説明します。
- コネクタが構成されていても、ユーザーがオンプレミス リソースにアクセスできない場合は、「 [アプリケーション アクセスのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/global-secure-access/troubleshoot-app-access)」を参照してください。 この記事では、アプリケーション トラフィック、接続要件、DNS 解決、Microsoft Entra Private Access のリソース アクセスの失敗について説明します。

### 手順 7: Windows クライアントを構成する

オンプレミス アプリケーションにアクセスするときに、Microsoft Entra Kerberos チケットを取得して使用するようにWindows クライアントを構成します。 必要な Kerberos クライアント ポリシーを有効にし、リソースと領域の検出を構成し、クライアントがターゲット アプリケーションの Kerberos サービス チケットを取得できることを確認します。

たとえば、SMB ファイル共有の場合は、FQDN を使用してサーバーにアクセスし、 `klist` を使用して、 `cifs/<server-FQDN>` Kerberos サービス チケットが発行されたことを確認します。

#### Cloud Kerberos チケットの取得を有効にする

マネージド デバイスの場合は、Microsoft Intune または **[グループ ポリシー設定のログオン時に Azure AD Kerberos チケット付与チケットの取得を許可する]** を使用して、[CloudKerberosTicketRetrievalEnabled](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-kerberos#cloudkerberosticketretrievalenabled) を有効にしてください。

テスト デバイスの場合は、管理者特権のコマンド プロンプトから次のコマンドを実行します。

```console
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Lsa\Kerberos\Parameters" /v CloudKerberosTicketRetrievalEnabled /t REG_DWORD /d 1 /f
```

サインアウトしてから再度サインインするか、デバイスを再起動します。

#### Kerberos 領域マッピングを構成して確認する

 &gt;  &gt;  &gt;  &gt; [Define host name-to-Kerberos realm mappings](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-admx-kerberos#hosttorealm)、または Microsoft Intune `KERBEROS.MICROSOFTONLINE.COM`を使用して、リソース ホスト名を レルムにマップします。

SMB の例では、領域として `KERBEROS.MICROSOFTONLINE.COM` を構成し、ホスト名として `WS1.contoso.com` を設定します。 関係のないサービスの要求をリダイレクトできるドメイン全体のマッピングよりも、特定のリソース ホストのマッピングを優先します。

構成されたマッピングを調べるには、次のコマンドを使用します。

```console
reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\domain_realm" /s
```

詳細については、[レルムマッピング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#realm-mapping)を参照してください。

[Kerberos チケットを取得するためのクライアントの構成に関するセクション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-microsoft-entra-kerberos-trust#configure-clients-to-retrieve-kerberos-tickets)で説明されている KDC プロキシ構成も適用します。 プロキシ マッピングでMicrosoft Entraテナント ID を使用します。

### アクセスをテストする

1. Microsoft Entra に参加しているクライアントで、認可グループのメンバーであるクラウド専用ユーザーまたはエージェント ユーザーのセッションを開始します。 その ID に対してサポートされているWindowsサインイン フローを使用します。
2. デバイスに PRT があることを確認します。

    ```console
    dsregcmd /status
    ```

    `AzureAdPrt`が`YES`されていることを確認します。
3. テスト セッションで、既存の Kerberos チケットをクリアします:

    ```console
    klist purge
    ```

    キャッシュされたチケットをクリアすると、既存の認証済み接続が中断される可能性があります。 アクティブな運用セッションではなく、テスト セッションを使用します。
4. サインインしている ID を確認してください：

    ```console
    whoami /upn
    ```
5. SPN に関連付けられている FQDN を使用して、オンプレミスのアプリケーションまたはリソースにアクセスします。 SMB ファイル共有の場合:

    ```console
    net use \\WS1.contoso.com\share
    ```
6. Kerberos チケット キャッシュを確認します：

    ```console
    klist
    ```
7. ターゲット リソース SPN のチケットが存在し、チケットで AES-256 暗号化が使用されていることを確認します。 SMB の例では、SPN は `cifs/WS1.contoso.com` です。
8. グループのリソースアクセス許可によって許可される操作を実行し、成功したことを確認します。 SMB ファイル共有の場合は、構成された読み取りまたは書き込み操作をテストします。
9. リソースへのアクセスが承認されていないテスト ID でテストを繰り返し、アクセスが拒否されたことを確認します。 アクセスを許可する可能性のあるその他のグループまたはアクセス許可も考慮してください。

### 認可の検証

リソースの認可ログを使用して、予想されるグループ SID がアクセスの決定に使用されていることを確認します。

Windows リソース サーバーの場合は、管理者特権のコマンド プロンプトから次のコマンドを実行して、ログオンとグループ メンバーシップの監査を正常に有効にします。

```console
auditpol /set /subcategory:"Logon" /success:enable
auditpol /set /subcategory:"Group Membership" /success:enable
auditpol /get /subcategory:"Logon"
auditpol /get /subcategory:"Group Membership"
```

ID ユーザーがリソースにアクセスしたら、サーバー上の Windows セキュリティ イベント 4627 を確認し、ログオン ID を使用してイベント 4624 と関連付けます。 グループ メンバーシップ データに承認グループのオンプレミス SID が含まれていることを確認します。 イベント 4627 は、完全なチケット PAC ではなく、グループ メンバーシップを記録します。

SMB ファイル共有の場合は、同じ SID に共有 ACL と NTFS ACL の両方で必要なアクセス許可があることを確認します。

### Troubleshoot

詳細な診断ワークフローについては、「[Microsoft Entra Kerberos のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-microsoft-entra-kerberos)」を参照してください。 Cloud PC またはネットワークの問題については、Cloud PC のセットアップのトラブルシューティングまたはネットワーク接続のトラブルシューティングを参照してください。

| 現象 | 原因またはアクション |
| --- | --- |
| クライアントはクラウド TGT を受け取りません。 | デバイスが Microsoft Entra に参加しており、`AzureAdPrt` が `YES`、`CloudKerberosTicketRetrievalEnabled` が有効になっていることを確認します。 |
| リソース SPN のサービス チケットは発行されません。 | アプリケーション ID URI、 `KerberosSync` タグ、および AD DS SPN が一致することを確認します。 ホストから領域へのマッピングとテナント固有の KDC プロキシ構成を確認します。 |
| リソース サーバーはチケットを復号できません。 | プロビジョニング ログを確認し、SPN を所有する AD DS アカウントの現在のキーが同期されたことを確認します。 リソース サービス プリンシパルの `keyCredentials` を確認し、同期後に新しいチケットを要求します。 |
| チケットは発行されますが、アクセスは拒否されます。 | `hybrid_group_onpremises_sids`が構成され、`ApplicationGroup`を使用するときにグループが割り当てられ、想定されるオンプレミス グループ SID が PAC 内にあることを確認します。 リソースの承認ポリシーが同じ SID を参照していることを確認します。 SMB の場合は、共有 ACL と NTFS ACL の両方を確認します。 |
| このグループには、クラウドのみの ID は含まれません。 | グループの管理元が Microsoft Entra ID に移管されたこと、および ID がグループの直接メンバーまたはサポート対象メンバーであることを確認します。 |
| クライアントがリソース サーバーに到達できません。 | DNS 解決と、アプリケーションの必要なポートへの接続を確認します。 SMB の場合は、TCP 445 を確認します。 Microsoft Entra Private Accessを使用する場合は、トラフィック プロファイル、アプリケーション セグメント、コネクタ、クライアントの状態を確認します。 |
| サービス チケットでは、予期しない暗号化の種類が使用されます。 | 現在のリソース キーが同期されたことを確認し、チケット キャッシュをクリアした後に新しいチケットを要求してください。 |

### セキュリティ ガイダンス

- 非運用リソースと制限付きセキュリティ グループを使用して構成をテストします。
- `ApplicationGroup`を使用し、リソースに必要なグループのみを割り当てます。
- プロビジョニング ジョブを構成および管理する管理者にのみ、同期アクセス許可を付与します。
- Cloud Sync プロビジョニング エージェントを保護し、そのプロビジョニング ログを監視します。
- 一意の SPN を使用し、重複する SPN 登録を監視します。
- リソースの承認ポリシーに最小特権のアクセス許可を適用します。 SMB の場合は、共有アクセス許可と NTFS アクセス許可の両方を構成します。
- デプロイ中Microsoft Entraサインイン ログとWindowsセキュリティ イベントを監視します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/configure-microsoft-entra-kerberos-trust"} -->
## Microsoft Entra Kerberos の信頼を構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-microsoft-entra-kerberos-trust
- Summary: Microsoft Entra ID と Active Directory Domain Services 間の Microsoft Entra Kerberos 信頼を構成および管理する方法について説明します。

Microsoft Entra Kerberos トラストでは、Microsoft Entra Kerberos レルム `KERBEROS.MICROSOFTONLINE.COM` 用にオンプレミスの Active Directory ドメイン サービス (AD DS) に信頼済みドメイン オブジェクト (TDO) を作成することで、受信側のトラストに基づくフローが構成されます。 AD DS ドメインの観点からは、この信頼関係は「インバウンド」です。つまり、Microsoft Entra ID は、このレルムに対して AD が発行したクロス レルム参照チケットを信頼しています。 AD 認証クライアントは、これらの紹介チケットを使用して、Azure FilesやAzure SQL Managed InstanceなどのリソースのMicrosoft Entra IDから Kerberos サービス チケットを取得できます。

この記事では、信頼されたドメイン オブジェクトを作成する方法、Kerberos チケットを取得するようにクライアントを構成する方法、Kerberos キーをローテーションする方法、および信頼構成を削除する方法について説明します。

Note

信頼されたドメイン オブジェクトは、Windows Hello for Business のクラウド Kerberos 信頼、またはオンプレミス リソースへのパスワードレス セキュリティ キー (FIDO2) サインインには必要ありません。 これらのシナリオでは、Microsoft Entra Kerberos サーバーオブジェクトのみが必要であり、これは `-SetupCloudTrust` パラメーターを指定せずに `Set-AzureADKerberosServer` を使用して作成します。 詳細については、「 [オンプレミス リソースへのパスワードレス セキュリティ キーのサインインを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises)」を参照してください。

### Prerequisites

この記事の手順を完了するには、以下が必要です。

- Active Directoryに参加している、サポート対象のWindowsクライアント。 ドメインには、Windows Server 2012 以降の機能レベルが必要です。
- ドメインの Domain Admins グループのメンバーであるか、フォレストの Enterprise Admins グループのメンバーであるオンプレミスの Active Directory管理者アカウント。
- Microsoft Entraグローバル管理者アカウント。
- オンプレミスの AD DS とMicrosoft Entra IDの間で同期されるハイブリッド ID。

### Microsoft Entra Kerberos 信頼されたドメイン オブジェクトの作成と構成

Microsoft Entra Kerberos Trusted Domain Object を作成して構成するには、[Azure AD ハイブリッド認証管理](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement/) PowerShell モジュールを使用します。

#### 信頼ドメインオブジェクトをMicrosoft Entra IDで登録してください

Azure AD ハイブリッド認証管理 PowerShell モジュールを使用して、AD DS ドメインに信頼されたドメイン オブジェクトを作成し、信頼情報をMicrosoft Entra IDに登録します。 これにより、AD DS ドメインの観点から受信方向の信頼関係が作成され、Microsoft Entra ID がオンプレミスの AD DS を信頼できるようになります。

信頼されたドメイン オブジェクトを設定する必要があるのは、ドメインごとに 1 回だけです。 ドメインに対してこのオブジェクトを既に設定している場合は、このセクションをスキップして、Kerberos チケットを取得するためのクライアントの構成に進んでください。

##### Azure AD ハイブリッド認証管理 PowerShell モジュールをインストールする

1. **管理者として実行** オプションを使用して、Windows PowerShell セッションを開始します。
2. 次のスクリプトを使用して、Azure AD ハイブリッド認証管理 PowerShell モジュールをインストールします。 スクリプトは次のようになります。

    1. 通信に対して TLS 1.2 を有効にします。
    2. NuGet パッケージ プロバイダーをインストールします。
    3. PSGallery リポジトリがまだ登録されていない場合は、それを登録します。
    4. PSGallery を信頼できるリポジトリとして構成します。
    5. PowerShellGet モジュールをインストールします。
    6. Azure AD ハイブリッド認証管理 PowerShell モジュールをインストールします。

    Azure AD ハイブリッド認証管理 PowerShell モジュールを使用して、Microsoft Entra Kerberos を構成します。 インストール要件およびバージョン要件については、「[AzureADHybridAuthenticationManagement モジュールのインストール](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#install-the-azureadhybridauthenticationmanagement-module)」を参照してください。

    ```powershell
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    
    Install-PackageProvider -Name NuGet -Force
    
    if (@(Get-PSRepository | Where-Object { $_.Name -eq "PSGallery" }).Count -eq 0) {
        Register-PSRepository -Default
    }
    
    Set-PSRepository -Name "PSGallery" -InstallationPolicy Trusted
    
    Install-Module -Name PowerShellGet -Force
    
    Install-Module -Name AzureADHybridAuthenticationManagement -AllowClobber
    ```

##### 信頼されたドメイン オブジェクトを作成する

1. **管理者として実行** オプションを使用して、Windows PowerShell セッションを開始します。
2. 共通のパラメーターを設定します。 スクリプトを実行する前にカスタマイズします。

    1. `$domain`パラメーターをオンプレミスの Active Directory ドメイン名に設定します。
    2. `Get-Credential` によって求められたら、オンプレミスの Active Directory 管理者アカウントの資格情報を入力します。 アカウントは、「 前提条件」で説明されているアクセス許可を満たしている必要があります。
    3. `$cloudUserName` パラメーターを、Microsoft Entraグローバル管理者アカウントのユーザー プリンシパル名に設定します。

    Note

    オンプレミスの Active Directoryアクセスに現在のWindows サインイン アカウントを使用するには、`$domainCred`に資格情報を割り当てないで、この記事の PowerShell コマンドから `-DomainCredential` パラメーターを省略してください。

    ```powershell
    $domain = "your on-premises domain name, for example contoso.com"
    $domainCred = Get-Credential
    $cloudUserName = "Microsoft Entra ID user principal name, for example admin@contoso.onmicrosoft.com"
    ```
3. 現在の Kerberos ドメイン設定を確認してください:

    ```powershell
    Get-AzureADKerberosServer -Domain $domain `
        -DomainCredential $domainCred `
        -UserPrincipalName $cloudUserName
    ```

    Microsoft Entra Kerberos コマンドを初めて呼び出すと、Microsoft Entra IDアクセスを求められます。 Microsoft Entra グローバル管理者アカウントのパスワードを入力します。 組織で、Microsoft Entra 多要素認証やスマート カードなど、別の最新の認証方法を使用している場合は、サインインの手順に従います。

    Microsoft Entra Kerberos が構成されていない場合、[Get-AzureADKerberosServer コマンドレット](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#view-and-verify-the-microsoft-entra-kerberos-server)は空の情報を表示します。

    ```output
    ID                  :
    UserAccount         :
    ComputerAccount     :
    DisplayName         :
    DomainDnsName       :
    KeyVersion          :
    KeyUpdatedOn        :
    KeyUpdatedFrom      :
    CloudDisplayName    :
    CloudDomainDnsName  :
    CloudId             :
    CloudKeyVersion     :
    CloudKeyUpdatedOn   :
    CloudTrustDisplay   :
    ```

    ドメインが既に FIDO2 セキュリティ キー認証をサポートしている場合、コマンドレットは Microsoft Entra のサービス アカウント情報を表示します。 `CloudTrustDisplay` フィールドは空です。

    ```output
    ID                  : XXXXX
    UserAccount         : CN=krbtgt-AzureAD, CN=Users, DC=contoso, DC=com
    ComputerAccount     : CN=AzureADKerberos, OU=Domain Controllers, DC=contoso, DC=com
    DisplayName         : XXXXXX_XXXXX
    DomainDnsName       : contoso.com
    KeyVersion          : 53325
    KeyUpdatedOn        : 2/24/2024 9:03:15 AM
    KeyUpdatedFrom      : ds-aad-auth-dem.contoso.com
    CloudDisplayName    : XXXXXX_XXXXX
    CloudDomainDnsName  : contoso.com
    CloudId             : XXXXX
    CloudKeyVersion     : 53325
    CloudKeyUpdatedOn   : 2/24/2024 9:03:15 AM
    CloudTrustDisplay   :
    ```
4. 信頼されたドメイン オブジェクトを追加してください。

    `-SetupCloudTrust` パラメーターを指定して [Set-AzureADKerberosServer コマンドレット](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#create-a-kerberos-server-object)を実行します。 Microsoft Entra サービス アカウントが存在しない場合、このコマンドはそれを作成します。 このコマンドは、Microsoft Entra サービス アカウントが使用可能な場合にのみ、信頼されたドメイン オブジェクトを作成します。

    ```powershell
    Set-AzureADKerberosServer -Domain $domain `
        -UserPrincipalName $cloudUserName `
        -DomainCredential $domainCred `
        -SetupCloudTrust
    ```

    Note

    マルチドメイン フォレストでは、次の手順に従って、子ドメインでコマンドを実行する際に *LsaCreateTrustedDomainEx 0x549* エラーが発生しないようにします。

    1. `-SetupCloudTrust` パラメーターを使用して、ルート ドメインでコマンドを実行します。
    2. 子ドメインで、`-SetupCloudTrust` パラメーターを指定せずに同じコマンドを実行します。

    信頼されたドメイン オブジェクトを作成したら、`Get-AzureADKerberosServer` コマンドレットを使用して、更新された Kerberos 設定を確認してください。 `Set-AzureADKerberosServer` パラメーターを使用して `-SetupCloudTrust` コマンドレットが正常に完了すると、`CloudTrustDisplay` フィールドは `Microsoft.AzureAD.Kdc.Service.TrustDisplay` を返します。

    ```output
    ID                  : XXXXX
    UserAccount         : CN=krbtgt-AzureAD, CN=Users, DC=contoso, DC=com
    ComputerAccount     : CN=AzureADKerberos, OU=Domain Controllers, DC=contoso, DC=com
    DisplayName         : XXXXXX_XXXXX
    DomainDnsName       : contoso.com
    KeyVersion          : 53325
    KeyUpdatedOn        : 2/24/2024 9:03:15 AM
    KeyUpdatedFrom      : ds-aad-auth-dem.contoso.com
    CloudDisplayName    : XXXXXX_XXXXX
    CloudDomainDnsName  : contoso.com
    CloudId             : XXXXX
    CloudKeyVersion     : 53325
    CloudKeyUpdatedOn   : 2/24/2024 9:03:15 AM
    CloudTrustDisplay   : Microsoft.AzureAD.Kdc.Service.TrustDisplay
    ```

    Note

    Azure ソブリン クラウドでは、既定で `TopLevelNames` に設定されている `windows.net` プロパティを設定する必要があります。 一部のソブリン クラウド サービスでは、Azure Government の場合は `usgovcloudapi.net` など、別の最上位ドメイン名が使用されます。 信頼されたドメイン オブジェクトを必要な最上位ドメイン名に設定してください:

    ```powershell
    Set-AzureADKerberosServer -Domain $domain `
        -DomainCredential $domainCred `
        -UserPrincipalName $cloudUserName `
        -SetupCloudTrust `
        -TopLevelNames "usgovcloudapi.net,windows.net"
    ```

    設定を確認します。

    ```powershell
    Get-AzureADKerberosServer -Domain $domain `
        -DomainCredential $domainCred `
        -UserPrincipalName $cloudUserName |
        Select-Object -ExpandProperty CloudTrustDisplay
    ```

### Kerberos チケットを取得するようにクライアントを構成する

[Microsoft Entra テナント ID を](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-find-tenant)特定し、グループ ポリシーを使用して、Microsoft Entra Kerberos チケットを取得する必要があるすべてのクライアントを構成します。

**管理用テンプレート\System\Kerberos\Kerberos クライアントの KDC プロキシ サーバーを指定する** を **有効** に設定します。

1. 「**管理用テンプレート\システム\KERBEROS\Kerberos クライアントのKDC プロキシ サーバーの指定**」ポリシー設定を編集します。
2. **[有効]** を選択します。
3. **オプション** で、**表示...** を選択します。
4. 次の表に示す KDC プロキシ サーバー マッピングを定義します。 `your_Microsoft_Entra_tenant_ID` を実際のテナント ID に置き換えます。 `https`後と終了`/`の前のスペースを値に含めます。

    | 値の名称 | Value |
    | --- | --- |
    | KERBEROS.MICROSOFTONLINE.COM | &lt;https login.microsoftonline.com:443:`your_Microsoft_Entra_tenant_ID`/kerberos /&gt; |
5. **OK** を選択して、[**コンテンツの表示**] ダイアログを閉じます。
6. [**Kerberos クライアントの KDC プロキシ サーバーの指定**] ダイアログで [**適用**] を選択します。

### Kerberos キーをローテーションする

Microsoft Entra Kerberos では、オンプレミスの AD DS とMicrosoft Entra IDの間で共有 Kerberos サーバー キーが使用されます。 キーは、Microsoft Entra IDによって発行されたチケット許可チケット (TGT) を暗号化して保護します。 これは、オンプレミス Active Directory 内の専用の Microsoft Entra Kerberos サーバー オブジェクトに格納され、Microsoft Entra ID に安全に発行されます。 このオブジェクトは論理であり、物理サーバーではなく、Kerberos 信頼の読み取り専用ドメイン コントローラー (RODC) のように機能します。

Microsoft Entra サービス アカウントと信頼されたドメイン オブジェクトのキーを定期的にローテーションします。 通常の回転:

- 暗号化マテリアルの有効期間を制限します。
- キーが侵害された場合のリスクを軽減します。
- 標準的な Kerberos およびActive Directoryセキュリティプラクティスに準拠します。

Microsoft では、固定のローテーション間隔を義務付けていません。 Microsoft Entra Kerberos サーバー キーを、他のActive Directory Kerberos (`krbtgt`) キーと同じスケジュールで、スケジュールされたセキュリティ メンテナンス期間中、および資格情報の侵害の疑いがある直後にローテーションします。

#### キーのローテーションのしくみ

Microsoft Entra Kerberos では、ローテーション中のサービス中断を回避するためにデュアルキー モデルを使用します。

- **主キー**: 新しく発行されたすべての Kerberos チケットを暗号化します。
- **セカンダリ キー**: 既存のチケットをその有効期限が切れるまで検証できるように、前のキーを保持します。

キーをローテーションすると、新しいキーが主キーになり、前の主キーがセカンダリ キーになります。 Microsoft Entra ID は、新しい Kerberos チケットに主キーを使用し、セカンダリ キーによって保護されたチケットを引き続き受け入れます。 このプロセスは、ユーザー アクセスを中断しません。

#### キーを回転する

キーをローテーションするには、 `Set-AzureADKerberosServer` コマンドレットを使用します。 コマンド:

- 新しい Kerberos サーバー キーを生成します。
- オンプレミスの Active Directory Kerberos サーバー オブジェクトにキーを格納します。
- キーをMicrosoft Entra IDに安全に発行します。
- 両方の環境のキー バージョンを更新します。

```powershell
Set-AzureADKerberosServer -Domain $domain `
    -DomainCredential $domainCred `
    -UserPrincipalName $cloudUserName `
    -SetupCloudTrust `
    -RotateServerKey
```

Warning

他のツールでは`krbtgt`キーをローテーションできますが、Microsoft Entra Kerberos サーバーには `Set-AzureADKerberosServer` コマンドレットを使用する必要があります。 このコマンドレットにより、オンプレミスの Active DirectoryとMicrosoft Entra IDの両方でキーが更新されます。

キーをローテーションした後、変更されたキーが Kerberos KDC サーバー間で反映されるまで数時間かかります。 このキー分散のタイミングにより、キーを 24 時間以内に 1 回ローテーションすることができます。

Important

古いキーを完全に廃止するには、元のプライマリ キーとセカンダリ キーおよびそれらのチケットの有効期限が切れた後、ローテーションを 2 回実行します。

#### -Force パラメーターを使用する

信頼されたドメイン オブジェクトを作成した直後など、24 時間以内にキーをもう一度ローテーションする必要がある場合は、`-Force` パラメーターを追加してください。

```powershell
Set-AzureADKerberosServer -Domain $domain `
    -DomainCredential $domainCred `
    -UserPrincipalName $cloudUserName `
    -SetupCloudTrust `
    -RotateServerKey `
    -Force
```

`-Force` パラメーターは、セキュリティ制御を維持しながら、確認プロンプトなしで Kerberos サーバー構成を適用または更新します。 次の場合に使用します。

- 24 時間以内にもう一度キーをローテーションする必要があります。
- コマンドを再実行して、構成を修復または整合させます。
- Kerberos のセットアップやキーの管理を自動化します。
- 構成の試行が部分的に完了した場合や失敗した場合に復旧します。
- 手動で確認することなく、環境間で一貫した状態を確保する必要があります。

### 信頼されたドメイン オブジェクトを削除する

信頼されたドメイン オブジェクトを削除:

```powershell
Remove-AzureADKerberosServerTrustedDomainObject -Domain $domain `
    -DomainCredential $domainCred `
    -UserPrincipalName $cloudUserName
```

このコマンドは、信頼されたドメイン オブジェクトのみを削除します。 ドメインで FIDO2 セキュリティ キー認証がサポートされている場合は、その認証サービスに必要なMicrosoft Entra サービス アカウントを維持しながら、オブジェクトを削除できます。

### すべての Kerberos 設定を削除する

Microsoft Entra サービス アカウントと信頼されたドメイン オブジェクトの両方を削除します。

```powershell
Remove-AzureADKerberosServer -Domain $domain `
    -DomainCredential $domainCred `
    -UserPrincipalName $cloudUserName
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/configure-optional-group-claims-kerberos"} -->
## Microsoft Entra Kerberos チケットの省略可能なグループ SID クレームを構成する (プレビュー) - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-optional-group-claims-kerberos
- Summary: Microsoft Entra Kerberos サービス チケットに含まれるグループ SID カテゴリとグループ メンバーシップ スコープを選択する方法について説明します。

Microsoft Entra Kerberos サービス チケットには、特権属性証明書 (PAC) にグループ セキュリティ識別子 (SID) を含めることができます。 リソースはこれらの SID を使用して、ファイル、アプリケーション、およびその他の Kerberos によって保護されたリソースへのアクセスを許可できます。

Kerberos チケットでは、最大 1,010 のグループ SID がサポートされます。 ユーザーの実効グループ メンバーシップがこの制限を超える場合、Microsoft Entra ID はサービス チケットを発行できません。 リソースに必要な SID カテゴリとグループ メンバーシップのみを含むように、オプションのグループ SID クレームを構成します。

Important

`kerberosTicket` オプションの要求は、Kerberos チケットにのみ適用されます。 ただし、`groupMembershipClaims` はアプリケーション全体の設定であり、ID、アクセス、SAML トークンのグループ クレームに影響を与える可能性があります。 この設定を変更する前に、既存のトークンの利用先を確認してください。

### Prerequisites

省略可能なグループ SID クレームを構成するには、次のものが必要です。

- Microsoft Entra Kerberos がワークロードに対して有効になっているMicrosoft Entra テナント。
- Kerberos で保護されたリソースを表すアプリケーション登録。
- クラウド アプリケーション管理者やアプリケーション管理者など、アプリケーションの登録を更新できるロール。 アプリケーション所有者は、管理モデルとMicrosoft Graphアクセス許可で許可されている場合に、アプリケーションを更新することもできます。
- 選択した `groupMembershipClaims` 値に基づいて、アプリケーションに割り当てられたグループまたは使用可能なグループです。

プレビュー期間中は、Microsoft Entra 管理センター エクスペリエンスとMicrosoft Graph スキーマが異なる時間に使用できるようになる場合があります。 **トークンの構成** に **Kerberos** セクションが表示されない場合は、Microsoft Graph ベータ エンドポイントを使用してください。

### グループ SID の選択のしくみ

構成は2つの部分から成り立っています。

- `groupMembershipClaims` は、どのグループ メンバーシップをオプションの Kerberos グループ SID カテゴリに使用できるかを制御します。
- `optionalClaims.kerberosTicket`は、Microsoft Entra ID が PAC に追加する SID 表現を選択します。

SID カテゴリとその PAC の場所は、個別の概念です。 Microsoft Entra ID は、ユーザーの ID の種類と SID 権限に基づいて PAC の格納場所を決定します。 アプリケーションは SID カテゴリを選択します。アプリケーションはPAC フィールドを直接選択しません。

#### グループ メンバーシップ スコープを選択する

`groupMembershipClaims`を使用して、オプションの SID カテゴリについて考慮されるグループ メンバーシップを制御します。

| 値 | オプションのグループ メンバーシップを考慮 |
| --- | --- |
| `None` | 省略可能なグループ メンバーシップはありません。 |
| `SecurityGroup` | セキュリティが有効なグループ |
| `All` | セキュリティ グループ、ディレクトリ ロール、配布リスト。 |
| `ApplicationGroup` | アプリケーションに割り当てられているグループのみ。 |
| `DirectoryRole` | 単独で使用する場合、オプションのグループ SID はありません。 |

可能な場合は `ApplicationGroup` を使用します。 この値は、アプリケーションで考慮されるメンバーシップを制限し、1,010 グループ SID の制限を超える可能性を減らすのに役立ちます。 詳細については、「 [アプリケーションへのユーザーとグループの割り当てを管理する」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal?pivots=portal)参照してください。

Important

ハイブリッド ユーザーの場合、ユーザーの基本オンプレミス グループ SID は、通常の Kerberos PAC 動作の一部です。 `kerberosTicket` の省略可能な要求と `groupMembershipClaims` は、オプションの SID カテゴリの適用範囲を指定します。ハイブリッド ユーザーの基本のオンプレミス グループ メンバーシップは削除されません。

クライアント アプリケーションとリソース アプリケーションの両方で Kerberos グループ SID 要求が構成されている場合、Microsoft Entra ID は、両方のアプリケーションから選択したカテゴリと対象グループを結合します。

#### グループ SID カテゴリを選択する

`groups`要求を`optionalClaims.kerberosTicket`に追加し、`additionalProperties`で次の正確な大文字と小文字を区別する 1 つ以上の値を使用します。

| Selector | グループ SID が選択済み | PAC の動作 |
| --- | --- | --- |
| `hybrid_group_onpremises_sids` | Microsoft Entra IDに同期されるグループの元のオンプレミス SID (`S-1-5-21-...`)。 | クラウド専用ユーザーの場合、SID は `ExtraSids`に追加されます。 ハイブリッド ユーザーの場合、元のオンプレミス グループ SID は、通常の PAC グループ処理を通じて既に含まれています。 |
| `hybrid_group_cloud_sids` | オンプレミスの SID を持つ同期済みグループのMicrosoft Entra クラウド SID (`S-1-12-1-...`)。 | SID が `ExtraSids`に追加されます。 ハイブリッド ユーザーの場合、ユーザーのクラウド SID も `ExtraSids` で最初に追加されます。 |
| `cloud_only_group_sids` | オンプレミス SID を持たないグループのMicrosoft Entra クラウド SID (`S-1-12-1-...`)。 | SID が `ExtraSids` に追加されます。 ハイブリッド ユーザーの場合、ユーザーのクラウド SID も `ExtraSids` で最初に追加されます。 |

クラウドのみのユーザーの場合、ユーザーのクラウド SID は必須であり、`ExtraSids` の最初のエントリのままです。 選択したグループ SID カテゴリがそれに従います。

Important

前述の表にある正式なセレクター名のみを使用してください。 プレリリース名 `hybrid_group_sids` と `onpremises_group_sids` はサポートされていません。

### アプリケーションの構成

## [Microsoft Entra 管理センター](#tab/entra-admin-center)
1. アプリケーションを更新できる管理者として[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. Kerberos で保護されたリソースのアプリケーション登録を選択します。
4. [ **管理**] で、[ **トークンの構成**] を選択します。
5. **[グループ要求の追加]** を選択するか、既存の `groups` 要求を編集します。
6. グループ メンバーシップ スコープを選択:

    - **セキュリティ グループ**
    - **すべてのグループ**
    - **アプリケーションに割り当てられているグループ**
7. **Kerberos** を展開し、1 つ以上の SID カテゴリを選択します。

    - **ハイブリッド グループのオンプレミス SID**
    - **ハイブリッド グループ クラウド SID**
    - **クラウド専用グループ SIDs**
8. **保存** を選択します。

[Image: Kerberos グループ SID カテゴリ オプションを含む [グループ要求の編集] ウィンドウのスクリーンショット。]

構成を保存すると、`groups` 要求が **Kerberos** トークンの種類で表示されます。

[Image: Kerberos トークンの種類のグループ要求を示すトークン構成のスクリーンショット。]

## [Microsoft Graph](#tab/microsoft-graph)
プレビュー期間中は、Microsoft Graph ベータ エンドポイントを使用します。

1. 現在のアプリケーション構成を読み取ります。 `{applicationObjectId}` を、アプリケーション (クライアント) ID ではなく、アプリケーション登録のオブジェクト ID に置き換えます。

    ```http
    GET https://graph.microsoft.com/beta/applications/{applicationObjectId}?$select=id,appId,displayName,groupMembershipClaims,optionalClaims
    ```
2. 既存の `idToken`、`accessToken`、`saml2Token` のオプション要求コレクションを保持します。 `optionalClaims`複合プロパティを更新すると、要求で指定されたコレクションを置き換えることができます。
3. `PATCH`要求を送信します。 次の例では、オプションのグループ SID 評価をアプリケーションに割り当てられたグループに制限し、サポートされている 3 つの SID カテゴリをすべて要求します。

    ```http
    PATCH https://graph.microsoft.com/beta/applications/{applicationObjectId}
    Content-Type: application/json
    
    {
      "groupMembershipClaims": "ApplicationGroup",
      "optionalClaims": {
        "idToken": [],
        "accessToken": [],
        "saml2Token": [],
        "kerberosTicket": [
          {
            "name": "groups",
            "source": null,
            "essential": false,
            "additionalProperties": [
              "hybrid_group_onpremises_sids",
              "hybrid_group_cloud_sids",
              "cloud_only_group_sids"
            ]
          }
        ]
      }
    }
    ```

    空のトークン コレクションを、アプリケーションが既に省略可能な要求を持っている場合に `GET` 要求によって返される既存の値に置き換えます。
4. 正常に更新されると、 `204 No Content`が返されます。 構成が保存されたことを確認するには、アプリケーションをもう一度開きます。

    ```http
    GET https://graph.microsoft.com/beta/applications/{applicationObjectId}?$select=id,appId,displayName,groupMembershipClaims,optionalClaims
    ```

---

### 構成の例

次の例では、 `kerberosTicket` コレクションのみを示します。 完全な `optionalClaims` プロパティを更新するときに、アプリケーションの他のオプション クレーム コレクションを保持します。

#### クラウド専用グループにクラウド SID を含める

```json
"kerberosTicket": [
  {
    "name": "groups",
    "source": null,
    "essential": false,
    "additionalProperties": [
      "cloud_only_group_sids"
    ]
  }
]
```

#### 同期されたグループの両方の SID 表現を含める

```json
"kerberosTicket": [
  {
    "name": "groups",
    "source": null,
    "essential": false,
    "additionalProperties": [
      "hybrid_group_onpremises_sids",
      "hybrid_group_cloud_sids"
    ]
  }
]
```

#### サポートされているすべてのオプションのグループ SID カテゴリを含める

```json
"kerberosTicket": [
  {
    "name": "groups",
    "source": null,
    "essential": false,
    "additionalProperties": [
      "hybrid_group_onpremises_sids",
      "hybrid_group_cloud_sids",
      "cloud_only_group_sids"
    ]
  }
]
```

### アプリケーションにグループを割り当てる

`groupMembershipClaims`を `ApplicationGroup` に設定した場合は、必要な各グループをエンタープライズ アプリケーションに割り当てます。

1. Microsoft Entra 管理センターで、**Entra ID**&gt;**エンタープライズ アプリケーション**を参照します。
2. アプリケーション登録に対応するエンタープライズ アプリケーションを選択します。
3. [ **管理**] で、[ **ユーザーとグループ**] を選択します。
4. [ **ユーザー/グループの追加]** を選択し、必要なグループを選択して、[ **割り当て**] を選択します。

ユーザーがメンバーになっている割り当てられたグループのみが、オプションの Kerberos グループ SID カテゴリの対象となります。

### 構成を確認する

1. アプリケーション オブジェクトを読み取り、`name` に、`groups` が `optionalClaims.kerberosTicket` であるクレームが含まれていることを確認します。
2. 各 `additionalProperties` 値で、サポートされている正確なスペルと大文字と小文字が使用されていることを確認します。
3. `groupMembershipClaims`が意図したスコープと一致していることを確認してください。
4. `ApplicationGroup`を使用する場合は、必要なグループがエンタープライズ アプリケーションに割り当てられていることを確認します。
5. テスト環境に適した場合はキャッシュされたチケットをクリアし、リソースの新しい Kerberos サービス チケットを要求します。
6. アクセスが成功し、予想される SID がチケットまたはリソース側の認可評価に存在することを検証します。
7. ハイブリッド ユーザー、クラウド専用ユーザー、同期されたグループ、クラウド専用グループなど、アプリケーションがサポートする各 ID トポロジをテストします。
8. チケットの発行またはアクセスに失敗した場合は、Microsoft Entraサインイン ログとリソース側の Kerberos イベントを確認します。

### レガシ アプリケーション タグから移行する

一部のプレビュー アプリケーションでは、 `kdc_enable_cloud_group_sids` アプリケーション タグを使用してクラウド グループ SID をオプトインします。 `kerberosTicket`省略可能な要求は、このタグを明示的なアプリケーション ごとのグループ スコープと SID カテゴリの選択に置き換えます。

移行するには:

1. 同等の `kerberosTicket` オプション クレームを追加するときに、レガシー タグを保持します。
2. アプリケーション構成を読み取り、オプション クレームが保存されたことを確認します。
3. 代表的なユーザーとグループを使用して、サービス チケットの発行とリソースへの認可をテストします。
4. オプション クレームの構成がデプロイされ、エンドツーエンドで検証された後でのみ、レガシ タグを削除してください。

Important

オプションの要求がターゲット環境で保存、読み取り、検証されるまで、動作するレガシ構成を削除しないでください。

### Troubleshoot

| 現象 | 原因または対処 |
| --- | --- |
| **Kerberos** セクションは、**トークン構成**には表示されません。 | プレビュー管理センターのエクスペリエンスは、テナントでは使用できません。 Microsoft Graph ベータ エンドポイントを使用します。 |
| `kerberosTicket` が無効なプロパティとして報告されるか、保存されたコレクションが空です。 | 管理インターフェイスで使用されるMicrosoft Graphまたはアプリケーション マニフェスト スキーマは、その環境ではプレビュー プロパティをサポートしていません。 サポートされているベータ エンドポイントを使用し、機能の可用性を確認します。 |
| `groups` 要求は無視されます。 | `optionalClaims.kerberosTicket`内にあることを確認します。 Kerberos グループ SID セレクターは、`idToken`、`accessToken`、または `saml2Token`では適用されません。 |
| セレクターは無視されます。 | 正確な正準値 (`hybrid_group_onpremises_sids`、`hybrid_group_cloud_sids`、`cloud_only_group_sids`) を使用します。 |
| オプションのグループ SID は含まれません。 | `groupMembershipClaims`、グループの割り当て、ユーザー メンバーシップ、選択した SID カテゴリを確認します。 `name`値は`groups`する必要があります。 |
| 割り当てられたグループがありません。 | `groupMembershipClaims`が`ApplicationGroup`の場合は、グループがエンタープライズ アプリケーションに割り当てられていることを確認します。 |
| 狭いオプション スコープが構成されている場合、ハイブリッド オンプレミス グループ SID は引き続き存在します。 | ハイブリッド ユーザーは、基本のオンプレミス PAC グループ メンバーシップを保持します。 オプションの要求は、追加の SID カテゴリを対象に含め、基本グループ プロジェクションを削除しません。 |
| 多数のグループ メンバーシップを持つユーザーに対してチケットの発行が失敗する。 | Kerberos チケットでは、最大 1,010 個のグループ SID がサポートされます。 `ApplicationGroup`を使用してスコープを減らし、リソースに必要なグループのみを割り当てます。 |
| サインイン ログにエラー `140011` (`KerberosUsersGroupNumberExceeded`) が表示されます。 | 有効な PAC グループ SID の数が 1,010 を超えました。 Microsoft Entra IDは Kerberos フィールドが長すぎるエラーを返し、サービス チケットを発行しません。 |
| サインインは成功しますが、リソース アクセスは失敗します。 | Kerberos サービス チケットの発行は、ユーザーがリソースにアクセスするときに発生します。 TGS 要求のサインイン ログ エントリと、リソースの Kerberos および承認ログを確認します。 |

### セキュリティと運用に関するガイダンス

- リソースに必要な SID カテゴリのみを要求します。 追加の承認データにより、チケット サイズが増加します。
- 予測可能な最小限の特権を持つグループ スコープを作成するには、 `ApplicationGroup` を使用します。
- リソースに必要なグループのみを割り当てます。
- リソースが Kerberos チケットとその目的のサービス ID を検証した後にのみ、グループ SID を承認入力として扱います。
- デプロイと移行中にサインイン ログとリソース側の Kerberos イベントを監視します。
- クラウドのみの ID トポロジとハイブリッド ID トポロジを個別に検証します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/feature-availability"} -->
## 米国政府機関向けの Azure での Microsoft Entra 機能の可用性 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/feature-availability
- Summary: 米国政府機関向けの Azure で利用できる Microsoft Entra 機能について説明します。

次の表に、米国政府機関向け Azure での Microsoft Entra 機能の可用性を示します。

### Microsoft Entra ID

| Service | 機能 | 可用性 |
| --- | --- | --- |
| **認証、シングル サインオン、MFA** | クラウド認証 (パススルー認証、パスワード ハッシュ同期) | ✅ |
|  | フェデレーション認証 (Active Directory フェデレーション サービス (AD FS) または他の ID プロバイダーとのフェデレーション) | ✅ |
|  | 無制限のシングル サインオン (SSO) | ✅ |
|  | 多要素認証 (MFA) | ✅ |
|  | パスワードレス (Windows Hello for Business、Microsoft Authenticator、FIDO2 セキュリティ キー統合) | ✅ |
|  | 証明書ベースの認証 | ✅ |
|  | サービス レベル アグリーメント | ✅ |
| **アプリケーションのアクセス** | 先進認証を使用する SaaS アプリ (Microsoft Entra アプリケーション ギャラリー アプリ、SAML、OAUTH 2.0) | ✅ |
|  | アプリケーションへのグループの割り当て | ✅ |
|  | クラウド アプリの検出 (Microsoft Defender for Cloud Apps) | ✅ |
|  | オンプレミス用アプリケーション プロキシ、ヘッダー ベース、統合 Windows 認証 | ✅ |
|  | セキュリティ保護されたハイブリッド アクセス パートナーシップ (Kerberos、NTLM、LDAP、RDP、SSH 認証) | ✅ |
| **承認と条件付きアクセス** | ロール ベースのアクセス制御 (RBAC) | ✅ |
|  | 条件付きアクセス | ✅ |
|  | SharePoint 制限付きアクセス | ✅ |
|  | セッションの有効期間の管理 | ✅ |
|  | ID 保護 (脆弱性、危険なアカウント、リスク イベント調査、SIEM 接続) | Microsoft Entra ID Protection を参照してください。 |
| **管理とハイブリッド ID** | ユーザーとグループの管理 | ✅ |
|  | グループの権威の情報源 (SOA) | ✅ |
|  | 高度なグループ管理 (動的グループ、名前付けポリシー、有効期限、既定の分類) | ✅ |
|  | ディレクトリ同期 — Microsoft Entra Connect (同期とクラウド同期) | ✅ |
|  | Microsoft Entra Connect Health レポート | ✅ |
|  | 委任された管理 — 組み込みロール | ✅ |
|  | グローバルなパスワードの保護と管理 – クラウド専用ユーザー | ✅ |
|  | グローバルなパスワードの保護と管理 – カスタム禁止パスワード、オンプレミスの Active Directory から同期されたユーザー | ✅ |
|  | Microsoft Identity Manager ユーザーのクライアント アクセス ライセンス (CAL) | ✅ |
| **エンド ユーザーのセルフサービス** | アプリケーション起動ポータル (マイ アプリ) | ✅ |
|  | マイ アプリのユーザー アプリケーション コレクション | ✅ |
|  | セルフサービス アカウント管理ポータル (マイ アカウント) | ✅ |
|  | クラウド ユーザーに対するセルフサービスのパスワード変更 | ✅ |
|  | オンプレミスの書き戻しによるセルフサービスのパスワードのリセット、変更、ロック解除 | ✅ |
|  | セルフサービスのサインイン アクティビティの検索とレポート | ✅ |
|  | セルフサービスのグループ管理 (自分のグループ) | ✅ |
|  | セルフサービスのエンタイトルメント管理 (マイ アクセス) | ✅ |
| **ID ガバナンス** | 自動化されたアプリへのユーザー プロビジョニング | ✅ |
|  | アプリへのグループの自動プロビジョニング | ✅ |
|  | 人事主導のプロビジョニング | 部分的。 「HR プロビジョニング アプリ」を参照してください。 |
|  | 使用条件 | ✅ |
|  | アクセス権レビュー | ✅ |
|  | エンタイトルメント管理 | ✅ |
|  | Privileged Identity Management (PIM) | ✅ |
|  | Microsoft Entra ID ガバナンスのライフサイクル ワークフロー | ✅ |
| **イベント ログとレポート** | 基本的なセキュリティと使用状況レポート | ✅ |
|  | 高度なセキュリティと使用状況レポート | ✅ |
|  | ID 保護: 脆弱性と危険なアカウント | ✅ |
|  | ID 保護: リスク イベントの調査、SIEM 接続 | ✅ |
| **最前線のワーカー** | SMS サインイン | ✅ |
|  | 共有デバイスのサインアウト | Windows 10 デバイスの Enterprise State Roaming は使用できません。 |
|  | 委任されたユーザー管理ポータル (マイ スタッフ) | ❌ |

### Microsoft Entra ID Protection（マイクロソフト エントラ ID 保護）

| リスク検出 | 可用性 |
| --- | --- |
| 漏洩した資格情報 (Microsoft アカウント不正使用 Exchange) | ✅ |
| Microsoft Entra の脅威インテリジェンス | ❌ |
| 匿名 IP アドレス | ✅ |
| 通常とは異なる移動 | ✅ |
| 異常なトークン | ✅ |
| トークン発行者の異常 | ✅ |
| マルウェアにリンクした IP アドレス | ✅ |
| 疑わしいブラウザー | ✅ |
| 見慣れないサインイン プロパティ | ✅ |
| ユーザーに対する管理者確認済みのセキュリティ侵害 | ✅ |
| 悪意のある IP アドレス | ✅ |
| 受信トレイに対する疑わしい操作ルール | ✅ |
| パスワード スプレー | ✅ |
| あり得ない移動 | ✅ |
| 初めての国 | ✅ |
| 匿名 IP アドレスからのアクティビティ | ✅ |
| 受信トレイからの疑わしい転送 | ✅ |
| 検出された追加のリスク | ✅ |

### HR プロビジョニング アプリ

| HR プロビジョニング アプリ | 可用性 |
| --- | --- |
| Workday からの Microsoft Entra へのユーザー プロビジョニング | ✅ |
| ワークデイライドバック | ✅ |
| SuccessFactors から Microsoft Entra へのユーザー プロビジョニング | ✅ |
| 書き戻しに対する SuccessFactors | ✅ |
| API 駆動型インバウンド プロビジョニング | ✅ |
| プロビジョニング エージェントの構成と Azure for US Government テナントへの登録 | ✅ |

### その他の Microsoft Entra 製品

[Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals) は、米国政府コミュニティ クラウド (GCC)、GCC-High、および国防総省のクラウド環境で利用できます。 [Microsoft Entra Workload Identities Premium エディション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-faqs#is-the-workload-id-premium-plan-available-on-azure-government-clouds) は、米国政府機関向けの Azure で利用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-account-recovery-cost-savings-estimator"} -->
## Microsoft Entra IDでのアカウント回復のコスト削減額の見積もり - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-cost-savings-estimator
- Summary: コスト削減見積もりツールを使用して、ヘルプ デスクの復旧コストと、Microsoft Entra IDでのセルフサービス アカウントの復旧とプロジェクトの潜在的な節約額を比較します。

コスト削減見積もり機能は、Microsoft Entra ID でアカウントの回復を有効にすることで生じる潜在的な財務および生産性の利点を組織が理解するのに役立ちます。 このツールは、従来のヘルプ デスクの回復とセルフサービス回復のコストと時間の影響を比較し、次の見積もりを提供します。

- 毎月のコスト削減
- 1 か月あたりに得られた時間

Important

表示される節約額は、業界平均に基づく見積もりであり、 **保証された金額ではありません**。 実際の節約額は、サブスクリプション、ライセンス、内部コスト構造によって異なる場合があります。

### コスト削減見積もりツールの仕組み

推定器は次の値を計算します。

- 毎月のコスト削減: ヘルプ デスクとセルフサービス回復コストの違い。
- 1 か月あたりに得られる時間: ユーザーがアカウントを回復したときに失われる生産性時間の短縮。

#### 入力

次の表の値を指定します。

| フィールド | Description |
| --- | --- |
| 組織内のユーザーの合計数 | アカウントの回復が必要なアクティブ なユーザーの数。 (既定値は、テナント内の有効なユーザーの合計数です) |
| 毎月の復旧の割合 | 毎月アカウントの回復を必要とするユーザーの推定割合。 |
| 中間層ヘルプ デスクの平均コスト | ヘルプ デスクによって処理される復旧あたりの一般的なコスト (業界平均: $60)。 |
| 生産性の時間が失われた (分) | 回復中にユーザーが作業できない平均時間。*ヘルプ デスクのシナリオ*: 長い (例: 60 分)*セルフサービス シナリオ*: 短い (例: 5 分) |

#### 出力

このツールには、次の 2 つの比較パネルが表示されます。

- 従来のヘルプ デスク: 入力に基づいて、毎月の合計コストと損失時間が表示されます。
- Self-Service アカウント回復 (SSAR): セルフサービス回復を使用すると、コストと時間の損失が削減されます。

下部に、次の内容が表示されます。

- 毎月のコスト削減: 推定ドル削減額。
- 1 か月あたりに得られた時間: 生産性の時間が回復しました。

### 推定器を使用する

1. 組織のユーザー数と回復率を入力します。
2. 環境を反映するようにコストと時間の値を調整します。
3. ヘルプデスクの合計値をセルフサービスのリカバリーと比較します。
4. 節約額の見積もりを使用して、次の手順を実行します。
    - セルフサービス アカウントの復旧を導入するためのビジネス ケースを構築します。
    - ROI を関係者に伝えます。
    - 運用の改善を計画します。

### ベスト プラクティス

- 内部ヘルプ デスクのコストと回復時間に基づいて現実的な値を使用します。
- ユーザー数と回復パターンの変化に応じて、定期的に見積もりを見直します。
- 正確な ROI 計算のために、データをライセンスとサブスクリプションの詳細と組み合わせます。

### コスト削減見積の例

次の組織の場合:

- 112 ユーザー
- 3% 月次回収
- ヘルプ デスクのコスト: 回復あたり 60 ドル、失われた 60 分
- セルフサービス コスト: 復旧あたり 2 ドル、失われた 5 分

推定節約額:

- 1 か月あたり 195 ドル
- 1 か月あたり 3.1 時間回復
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-account-recovery-enable"} -->
## Microsoft Entra IDでアカウントの回復設定を構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable
- Summary: Microsoft Entra IDでアカウント回復ポリシーを有効にし、一時アクセス パスの発行や古い資格情報のクリーンアップなど、復旧後のアクションを構成します。

アカウント回復設定では、ユーザーが自分のアカウントを回復できるかどうか、および ID の確認後に別の認証方法を登録する方法が決まります。 この記事を使用して、テナントのアカウント回復ポリシーを有効にし、一時アクセス パス (TAP) の発行と古い資格情報のクリーンアップ設定を選択し、回復エクスペリエンスをテストします。

ID 検証プロファイルは、アカウント回復設定とは別に、Microsoft Entra Verified IDで作成および管理されます。

開始する前に、回復プロファイルを準備し、ライセンス、Face Check のセットアップ、および管理アクセス許可を確認します。 「前提条件」を参照してください。

### [前提条件]

回復設定を構成する前に、次の準備を行います。

- Microsoft Entra ID P1 ライセンスと該当する[本人確認ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification)。
- テナントで[確認済み ID](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) が有効化され、[顔認証](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)が構成されています。
- アカウント回復設定を管理する[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)ロール。
- Microsoft Entra Verified IDで構成された回復用の ID 検証プロファイルと、専用のテスト グループ。
- テスト グループの対象ユーザー。 アカウントの復旧機能は、B2B ユーザー、招待されたユーザーや外部ゲストユーザー、フェデレーション経由で認証を行うユーザーには対応していません。 プロファイルを割り当てる前に [、高保証ユーザーの資格](https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance#user-eligibility) を確認します。
- ユーザーのデバイスに、Android 版 Microsoft Authenticator のバージョン 6.2610.7075 以降、または iOS 版 Microsoft Authenticator のバージョン 6.8.58 以降がインストールされていること。
- スコープ内のユーザーに対して有効になっている、サポートされている代替認証方法。 TAP ベースのパスの場合は、ユーザーが一時アクセス パス メソッドに対して有効になっていることを確認します。

### アカウントの回復設定を開く

設定ブレードを開くには:

1. 回復設定を管理するアクセス許可を持つアカウントで[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Account recovery** に移動します。
3. **[設定] (プレビュー)** を開きます。

### ID 検証プロファイルを構成する

**検証済み ID**&gt;**ID 検証プロファイル**&gt;**Profiles** でプロファイルを作成および管理します。 プロバイダーの選択、ユーザー グループ、プロファイル モード、アカウント検証の手順については、[ID 検証プロファイルを作成する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile) に従ってください。 プロファイルの目的として [ **回復** ] を選択します。

プロファイルの構成は、[アカウントの回復設定] ブレードの一部ではありません。 プロファイルを作成しても、テナントのアカウント回復ポリシーが有効にされたり、復旧後のアクションが選択されたりすることはありません。

### アカウント回復ポリシーを有効にする

新しいアカウント回復ポリシー エクスペリエンスでは、新しいテナントと既存のテナントの両方に対してポリシーが既定で無効になっています。 ユーザーがアカウントの回復を使用する前に、ポリシーを有効にします。

テナントで以前のプレビューからのアカウント回復が既に使用されている場合は、新しいポリシーを有効にしてこの機能を引き続き使用する必要もあります。 既存の ID 検証プロファイルだけでは、新しいポリシーは有効になりません。

テナント レベルの回復を準備するには:

1. アカウント回復設定で、テナントのアカウント回復ポリシーを有効にします。
2. スコープ内のユーザーとの回復をテストする前に、ポリシーが有効になっていることを確認します。

ポリシーの有効化は、TAP の発行や古い資格情報の削除など、復旧後のアクションの構成とは別です。 既定の TAP 発行設定では、テナントのアカウント回復は有効になっていません。

### 回復設定を構成する

アカウント回復設定で **回復後のアクション** を使用して、ユーザーが代替手段を登録する方法を選択します。 これらの設定は、テナント レベルの有効化と ID 検証プロファイルの管理とは別です。

まず、 アカウント回復ポリシーを有効にします。 変更する前に、プレビュー コントロールがテナントで使用可能であることを確認します。

| Setting | Behavior |
| --- | --- |
| **一時的なアクセス パスの発行** をオンにする | 新規および既存のテナントの既定値。 アカウント検証が成功すると、確立された登録フローに対して TAP が発行されます。 古い認証情報のクリーンアップは使用できません。 |
| **[一時アクセスパスを発行]** オフ | 明示的なプレビューオプトイン。 アカウントの検証が成功すると、サポートされているデバイスでは、TAP を使用せずに同じ回復セッション内で登録できるようになります。 パスキー構成証明が必要な場合、このパスは Android でのみサポートされます。iOS は引き続き TAP を受け取ります。 古くなった認証情報のクリーンアップが使用可能になります。 |
| **古い資格情報のクリーンアップ** | 既定ではオフです。プレビューでは、TAP 発行をオフにした状態で明示的にオプトインします。 復旧とパスキーの再登録が正常に完了したら、新しいパスキーを保持したまま、以前に登録されたすべての認証方法を削除します。 削除に失敗した場合、復旧は成功したままです。 TAP 発行を有効にすると、保存する前にクリーンアップがオフになります。 |

復旧後のアクションを選択するには:

1. ユーザーが TAP を受信するか、サポートされているデバイスで TAP なしで登録を続行するかを確認します。
2. 目的の登録パスの TAP 発行設定を選択します。
3. TAP 発行がオフの場合は、明示的に有効にする前に、古い資格情報のクリーンアップのスコープとタイミングを確認します。
4. TAP 発行を再度有効にした場合は、設定を保存する前にクリーンアップがオフになっていることを確認します。
5. ID 検証の成功だけでなく、代替方法の登録を通じて設定を適用し、復旧をテストしてください。

注

パスキー構成証明が必要な場合、TAP 発行をオフにすることは Android でのみサポートされます。 TAP フリーの登録パスでは iOS での構成証明がサポートされていないため、TAP 発行がオフになっている場合でも、iOS は TAP を受け取り続けます。

### 回復設定をテストする

小さなテスト グループを使用して、選択した登録パスを検証します。

1. 回復プロファイルのモードとユーザー スコープをMicrosoft Entra Verified IDで確認します。 **Evaluation** では、アカウントを復旧せずに検証をテストします。**Production** は、意図的なエンドツーエンドの復旧テストにのみ使用してください。
2. テナントのアカウント回復ポリシーが有効になっていることを確認します。
3. テスト ユーザーによる ID 検証とアカウントの検証を完了します。
4. TAP 発行をオンにして、ユーザーが TAP を受け取り、代替認証方法を登録できることを確認します。
5. TAP 発行をオフにして、必要なデバイスと登録方法の組み合わせを確認します。 パスキー構成証明が必要な場合は、TAP フリー パスには Android を使用します。iOS には引き続き TAP が発行されます。
6. 置換方法の登録が完了したことを確認します。 ID 検証が成功しても、復旧が完了したことを意味するものではありません。

Caution

運用モードで回復プロファイルを使用する前に、スコープ内のユーザーを確認します。 展開範囲を拡大する前に、対象のテスト ユーザーのみが参加できることを確認します。

ユーザー体験については、「[アカウントの回復を実行する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-for-users)」を参照してください。

### ポリシーと拡張機能の統合を確認する

条件付きアクセスを使用して、**アカウントのオンボードと回復**ユーザー アクションを保護します。 関連のないアクセス要件によって復旧の過程がブロックされないように、ポリシー所有者にターゲット設定と除外を確認します。 構成ガイダンスについては、「 [条件付きアクセスによるオンボードと回復の保護](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#configure-an-onboarding-and-recovery-policy) 」を参照してください。

条件付きアクセス ポリシーの所有者と一緒に、[グローバル オンボーディングと回復の除外](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#enable-the-global-onboarding-and-recovery-exclusion-preview) を確認してください。 このテナント全体の設定では、**すべてのリソース** ポリシーから、オンボーディングと回復のユーザー アクションの組み合わせが除外されます。 ユーザー アクションを対象とするポリシーは引き続き適用され、通常のアプリケーション アクセスは引き続きリソース アクセス ポリシーの対象となります。 回復を保護するための代わりに除外を使用するのではなく、目的のユーザー アクション ポリシーを構成してテストします。

条件付きアクセス ポリシーは、オンボードと回復のユーザー アクションでサポートされていない制御が必要な場合に、アカウントの復旧をブロックできます。

注

**使用条件**、**認証強度の要求**、およびその他のほとんどのMicrosoft Entra固有の制御は、オンボードと回復のユーザー アクションではサポートされていません。 サポートされていない回復ポリシーの要件により、回復がブロックされたり、意図した要件が適用されないままになったりする可能性があります。 展開前に [制御の制限事項](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#review-control-limitations) を確認し、ポリシーの強制適用をテストします。

アカウントの回復を有効にする前に、条件付きアクセス ポリシーを確認し、少数のユーザー グループで回復エクスペリエンスをテストします。 本人確認が成功しただけでは、回復を完了できることは確認できません。

回復がブロックされている場合は、条件付きアクセスの結果をサインイン ログで確認し、ブロックポリシーを特定します。

条件付きアクセス ポリシーを保存できない場合は、クライアント アプリと名前付き場所の検証ガイダンスについては、[ポリシー構成エラー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#troubleshoot-onboarding-and-recovery-policy-configuration-errors) を確認してください。 ポリシー保存時のエラーは、保存されたポリシーが回復をブロックすることとは別です。

回復設定ではなく、[ID 検証プロファイル](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile#configure-an-optional-custom-extension)でカスタム クレームの検証を構成します。

現在、Recovery では 1 つのカスタム認証拡張機能がサポートされています。 同じ拡張機能を複数の ID 検証プロファイルにリンクできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-account-recovery-for-users"} -->
## Microsoft Entra IDでアカウントの回復を実行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-for-users
- Summary: すべての認証方法を失った場合に Microsoft Entra ID アカウントを回復する ID 検証の手順に従い、登録情報の変更を行ってください。

ユーザーは、いくつかの簡単な手順でアカウントを回復できます。 この記事では、ユーザーがアカウント回復プロセスを検出して開始する方法と、組織の構成済みプロバイダーを介した ID 検証中に想定される内容について説明します。

### Prerequisites

開始する前に、Microsoft Authenticatorバージョン 6.2610.7075 以降 (Android 用)、または iOS 用のバージョン 6.8.58 以降をインストールします。

### ビデオ: Microsoft Entra IDで職場または学校アカウントを回復する

### ユーザーステップ

これらの手順では、既定の一時アクセス パス (TAP) ベースのエクスペリエンスについて説明します。 組織で TAP なしでの登録が明示的に有効になっている場合は、ID 検証とアカウント検証のプロンプトを完了します。 次に、TAP サインイン手順ではなく、TAP なしで登録を完了する に従います。

1. まず、Microsoft Teamsなどのアプリケーションにサインインするか、https://login.microsoftonline.com で直接サインインします。
2. サインインに使用する初期認証方法が表示されます。
3. この方法を使用できないため、[ **その他のサインイン方法**] を選択します。 追加のサインイン オプションが表示されます。
4. どの方法でもサインインできない場合は、[アカウントの回復] を選択 **します**。

    [Image: サインインしてアカウントの回復を設定する方法を示すスクリーンショット。]
5. アカウントの回復プロセスを説明し、組織の構成済みの外部 ID 証明サービスを通じて ID 検証を完了するためのガイダンスを提供する情報画面が表示されます。
6. 組織によって構成された ID 証明サービスにリダイレクトされ、ID 証明プロセスを開始します。

    注

    ID 検証に必要な具体的な手順は、組織によって構成された ID 検証パートナーによって異なる場合があります。 プロバイダーがユーザーに提示できる一般的な手順を次に示します。
7. モバイル デバイスでカメラを開き、ID 証明アプリケーションの Web サイトで QR コードをスキャンします。
8. モバイル デバイスで ID 校正アプリケーションまたはページが開いたら、[ **続行**] を選択します。
9. 名前と電子メールを入力し、アプリの使用条件に同意して、[続行] を選択 **します**。
10. お客様の国/地域、および **パスポート** や運転免許証など、お持ちの本人確認書類の種類を選択 **します**。
11. 明確なドキュメント写真を撮る方法を確認し、各手順を読んだ後に **[続行** ] を選択します。
12. 写真を撮影したら、[写真の **送信]** を選択します。
13. 顔を鮮明に撮れるようにする方法を確認し、各手順を読んだ後に**続行**を選択します。
14. 写真を撮ると、ID 証明アプリケーションまたはページによって ID が検証され、Microsoft Authenticator アプリに検証可能な資格情報が発行されます。

    注

    これは、検証済み **ID の追加** や **Authenticator で開く**などのオプションとしてプロバイダーによって表示される場合があります。
15. メッセージが表示されたら、**Open** を選択し、Microsoft Authenticatorのロックを解除します。
16. アカウントの所有権を検証する前に、簡単な Face Check を完了するように求められます。
17. プロセスが完了すると、一時的なアクセス パスが取得されます。 このコードをコピーし、[サインイン] を選択 **します**。
18. 最後に、新しい認証方法を登録し、アクセスを完全に回復できる [セキュリティ情報](https://mysignins.microsoft.com/security-info)にリダイレクトされます。

    [Image: アカウント回復用のパスキーを作成する方法を示すスクリーンショット。]

### TAP なしで登録を完了する

このパスは、組織が TAP の発行を停止するプレビュー オプションを明示的に有効にする場合にのみ適用されます。 TAP 発行は既定でオンになっています。 TAP を受け取った場合は、上記のユーザーの手順に従います。TAP が存在しない場合、TAP フリー パスが有効になっていることを判断するには不十分です。

注

組織でパスキー構成証明が必要な場合、TAP を使用しない登録は Android でのみサポートされます。 iOS では、TAP を使用しない登録パスでは iOS での構成証明がサポートされていないため、組織の TAP 発行設定がオフになっている場合でも、TAP を受け取り続けます。 上記の TAP ベースの手順に従います。

プロバイダーの ID 検証手順は、引き続き異なる場合があります。 最初にアカウントの検証を完了し、TAP を受信せずに同じ回復セッションで認証方法の登録を続行します。

1. 組織の ID 検証とアカウント認証の手順を完了してください。
2. サポートされているデバイスで、回復エクスペリエンスによって指示されたら、[マイ サインイン] に進みます。
3. 組織でサポートされている方法のパスキー登録プロンプトを完了します。
4. 登録を完了できない場合は、ID 検証だけでアカウント アクセスが復元されたと想定するのではなく、組織のサポート チームに問い合わせてください。

サポートされているデバイスと登録パスを確認するようにサポート チームに依頼します。ID 検証の成功だけでは、登録が完了するとは限りません。

#### 予期される動作とエラーを区別する

評価モードの結果では、アカウントは復元されません。 TAP ベースのエクスペリエンスでは、次に説明するように、不足している TAP がアカウント照合または TAP ポリシーの問題を示している可能性があります。 TAP なしのエクスペリエンスでは、検証が正常に完了し、登録への移行がサポートされている場合にのみ、TAP が送信されないのは想定内です。

組織で有効になっているエクスペリエンスがわからない場合は、サポート チームに問い合わせてください。 TAP を使用しないセッションの有効期限と再試行に関する手順については、引き続き検証が必要です。そのセッションには、TAP の有効期限に関する手順を適用しないでください。

### トラブルシューティング

#### ユーザーが評価モードでアカウントを回復できない

プロファイルが既定の評価モードの場合、ID 検証 (IDV) プロバイダーと Face Check を使用してユーザー検証に合格すると、次の画面が表示されます。 このエクスペリエンスは、評価モードで想定されます。 認証ポリシー管理者は、一時アクセス パス (TAP) を発行する前に、ユーザーを運用モードにする必要があります。

[Image: ユーザーのプロファイルが評価モードであることを示すスクリーンショット。]

#### ユーザーが TAP を発行していない

TAP 画面に赤いエラー メッセージが表示され、TAP が発行されない場合は、要求 ID 情報と実際の名前Microsoft Graph一致することを確認します。

[Image: TAP 画面に赤いエラー メッセージを示すスクリーンショット。]

#### ユーザーが他のサインイン方法を選択した場合、[アカウントの回復] オプションが表示されない場合があります

アカウントの回復は、以前の認証イベントがあるアクティブに使用されるアカウント用に設計されています。 アカウント回復のスコープを有効または変更した後、回復オプションを使用できるようにするには、ユーザーが初期認証を完了することが必要になる場合があります。 テスト アカウントを使用して復旧を評価する場合は、アカウントの回復を試みる前に、まずユーザーの認証を行ってください。

後でサインインしても **アカウントの回復** が表示されない場合は、アカウント回復プロファイル (エンジニアリングなど) に含めるグループに、セルフサービス回復を許可するすべてのユーザーが含まれていることを確認します。 選択したグループに含まれていない場合、ログイン中に回復タスクは提供されません。

[Image: サインインする別の方法を選択する方法を示すスクリーンショット。]

#### 回復の開始時に要求を完了できないことを示すエラーがユーザーに表示される場合があります

これは、アカウントの回復で設定された ID 検証プロバイダーが使用できない場合、またはセキュリティ ストアに問題がある場合に発生します。 管理者は、プロバイダーのアカウント回復の構成とセキュリティ ストアの状態を確認する必要があります。

[Image: エラーが表示され、再試行を促すスクリーンショット。]

#### ID 検証プロバイダーのエラー

ドキュメント検証中に、IDV (IDV) プロバイダーが政府のドキュメントまたは運転免許証のアップロードまたは自撮りの写真画像を読み取る際に問題が発生する可能性があります。 天井灯や窓からの反射光によって、プラスチックカードの撮影が困難になり、IDVが処理するためのデータをすべて確認するのが難しくなる可能性があります。

ID 検証プロバイダーは、通常、アップロードした ID の写真に対して独自の顔生体認証チェックを行います。

照明環境を変更したり、別の利用可能な政府機関文書を使用したりすると役立つ場合があります。

[Image: ID 検証プロバイダーのドキュメント検証中の名前の不一致エラーを示すスクリーンショット。]

#### Face Check の完了時のエラー

Face Check のパフォーマンスは、キャプチャ中のユーザーの照明条件と背景によって影響を受ける可能性があります。 障害が発生した場合、イベント ログを使用すると、管理者は Face Check によって達成された信頼度スコアを確認できます。 改善された結果を得るには、明るいウィンドウやライトから離れた暗い環境で Face Check を実行することをお勧めします。

顔チェックは、過度に明るい設定に適応するように設計されたアクティブモードが含まれています。このモードは困難な照明条件の下で正確さを高めるためにユーザー姿勢の手掛かりを利用する。

[Image: アカウントの回復中の一般的なエラーを示すスクリーンショット。]

アカウントの回復の一環として、提示された検証済み ID の写真がアクティブな Face Check と照合されます。 検証済み ID の写真は、ぼやけすぎたり品質が低かったりすると問題になる可能性がありますが、通常は政府のドキュメントと ID 検証プロバイダーのプロセスに由来するため問題ありません。 Microsoft Authenticatorウォレットの検証済みID写真をチェックして、顔を正確に比較するのに十分明確であることを確認します。

[Image: 写真の一致を示すスクリーンショット。]

#### ID 検証ドキュメントの検証後の一時アクセス パス コードの問題

ユーザーが検証済み ID を Microsoft Entra と共有した後、アカウントの検証を試み、ID 検証プロバイダーによって発行された ID の検証済み要求と照合します。 このエラーは、アカウントの所有権を確認できなかった場合に発生する可能性があります。多くの場合、ユーザーのプロファイルの姓と ID の名前が一致していないことが原因です。 "John" と "Jonathan" の違い、または複雑な姓など、これらの問題が発生する可能性があります。 管理者は、プロファイル情報を更新することで、プレビュー中にこれを解決できます。 もう 1 つの考えられる原因は、回復中のユーザーに対する不適切な一時アクセス パス発行グループの構成です。 認証方法ポリシーを確認し、復旧のスコープ内のユーザーが一時アクセス パスメソッドでも有効になっていることを確認します。

#### パスキーが発行されていません

ユーザーが完全に検証され、新しい資格情報を登録するために MySignIns にリダイレクトされたら、監査ログを確認してパスキー登録エラーを評価する必要があります。 詳細については、 [パスキーを登録する方法 (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey) を参照してください。

同期されたパスキーの場合は、これらのパスキーがオペレーティング システムにネイティブであるため、デバイスのオペレーティング システムが更新されていることを確認します。 一時アクセス パスの有効期限が切れる前に新しい認証方法が登録されていない場合、ユーザーはアカウントの回復を再開して新しい一時アクセス パスを取得する必要があります。

[Image: パスキーが登録されていない場合のエラーを示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows"} -->
## Windows で Microsoft Entra パスキーを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows
- Summary: Windows 上の Microsoft Entra パスキーが、Windows Hello を FIDO2 パスキー プロバイダーとして使用することで、職場または学校のアカウントでフィッシング耐性のある認証を可能にする仕組みについて説明します。

この記事では、Windowsのパスキー Microsoft Entra、そのしくみ、およびWindows Hello for Businessとの違いについて説明します。

Windows Hello を FIDO2 パスキー プロバイダーとして許可するパスキー プロファイルを構成するには、Windows で Microsoft Entra パスキー用のプロファイルを構成するを参照してください。

### 概要

Windows 上の Microsoft Entra パスキーでは、ユーザーはパスキー（FIDO2）を各自のデバイス上のローカル Windows Hello コンテナーに直接登録できます。 その後、ユーザーはこれらのパスキーを使用して、Microsoft Entra IDにサインインできます。 Windows 上の Microsoft Entra パスキーを使用すると、デバイスを Microsoft Entra に参加または登録しなくても、Windows Hello 生体認証または PIN を使用してフィッシングに対する耐性のあるサインインが可能になります。

Windows で Microsoft Entra パスキーを使用する方法:

- ユーザーは、ローカルの Windows Hello コンテナーにパスキー (FIDO2) を登録できます。
- ローカル Windows パスキーを使用するために、デバイスを Microsoft Entra に参加または登録する必要はありません。
- 1 つの Windows PC で、複数の Microsoft Entra アカウントの複数のパスキーを格納できます。
- Windows Hello に登録されているパスキー (FIDO2) は、Microsoft Entra passkey (FIDO2) ポリシーとパスキー プロファイルによって管理されます。

### Microsoft Entra パスキーが Windows でどのように機能するか

Windows Hello は、Windows デバイス上のセキュリティで保護されたローカル資格情報コンテナーとして機能します。 コンテナーは、次のようなユーザープレゼンス検証によって保護されます。

- PIN
- 指紋
- 顔認識

Windows 上の Microsoft Entra パスキーを使用すると、この Windows Hello コンテナー内にパスキー (FIDO2) を作成して格納し、Microsoft Entra ID への認証に使用できます。

この動作は、デバイスが Microsoft Intune で構成された Windows Hello for Business ポリシーによって管理されている場合にも適用されます。 ただし、パスキー（FIDO2）は、Microsoft Entra ID へのデバイス登録時に自動的に登録される可能性がある Windows Hello for Business の資格情報とは異なります。

### Windows での Microsoft Entra パスキーと Windows Hello for Business の比較

どちらの機能も Windows Hello を使用しますが、Windows と Windows Hello for Business の Microsoft Entra パスキーの目的と動作は異なります。

| 特徴 | Windows での Microsoft Entra パスキー | Windows Hello for Business |
| --- | --- | --- |
| 標準ベース | Fido2 | 認証用の FIDO2、デバイス サインイン用のファースト パーティ (1P) プロトコル |
| Registration | ユーザーが開始した場合、デバイスの参加や登録は必要ありません | デバイス登録中に一部の Microsoft Entra 参加済みまたは登録済みデバイスで自動的にプロビジョニングされる |
| デバイスのサインインとシングル サインオン (SSO) | N/A | デバイスのサインイン後に Microsoft Entra 統合リソースへのデバイス サインインと SSO を有効にします |
| パスキーの種類 | デバイスに結び付けられた | デバイスに結び付けられた |
| 資格情報のバインディング | デバイスにバインドされ、ローカルの Windows Hello コンテナーに格納されます。 ユーザーは、同じデバイス上の複数の職場または学校アカウントに対して複数のパスキーを登録できます。 | 主に、デバイスの信頼にリンクされたデバイス バインドサインイン方法。 資格情報は、デバイスの登録に使用される職場または学校アカウントにのみ関連付けられます。 |
| 管理 | Microsoft Entra ID 認証方法ポリシー | Microsoft Intuneグループ ポリシー |

注

Microsoft Entra 参加済みデバイスまたは Microsoft Entra 登録済みデバイスを使用している場合、Windows Hello を設定すると、デバイスのリンクされたアカウントの Windows Hello for Business 資格情報が自動的に登録される場合があります。 その後、同じアカウントの Windows にパスキーを登録しようとすると、Windows Hello for Business 資格情報が既に存在するため、登録は失敗します。 再試行時に、パスキーが既に登録されていることを示すエラーが表示されます。

### Windows での Microsoft Entra パスキーの前提条件

- 認証方法を構成するための少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可を持つアカウント。
- Microsoft Entra 管理センターの[認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#enable-passkey-profiles)にある**Passkey (FIDO2)**ポリシーで、**パスキーによるサインインを有効にする**必要があります。
- Windows 10またはWindows 11
- デバイスが Windows Hello をサポートしている必要がある

### サポートされている Windows Hello パスキー AAGUID

Windows Helloパスキーは、次の AAGUID を使用して識別および制御されます。 登録を有効にするには、パスキー プロファイルでこれらの AAGUID を明示的に許可する必要があります。

| Windows Hello Authenticator | AAGUID | 説明 |
| --- | --- | --- |
| Windows Hello ハードウェア認証システム | 08987058-cadc-4b81-b6e1-30de50dcbe96 | ハードウェア ベースの TPM に格納されている秘密キー。 |
| Windows Hello VBS ハードウェア認証システム | 9ddd1817-af5a-4672-a2b9-3e3dd95000a9 | 仮想化ベースのセキュリティ (VBS) は、ハードウェア仮想化と Windows ハイパーバイザーを使用して、ホスト コンピューターの TPM に秘密キーを格納します。 |
| Windows Hello ソフトウェア認証システム | 6028b017-b1d4-4c02-b4b3-afcdafc96bb2 | ソフトウェア ベースの TPM に格納されている秘密キー。 |

### Windows で Microsoft Entra パスキー用のプロファイルを構成する

Windows 上で Microsoft Entra パスキーを使用するには、認証ポリシー管理者が以下の設定でパスキー プロファイルを構成する必要があります。

- プロファイルは、特定のWindows Hello AAGUID を対象とする必要があります。
- このプロファイルでは **構成証明を強制**できません。

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 |[ポリシー] ページで**、**パスキー (FIDO2)**&gt;**構成**を選択します。
4. [ **+ プロファイルの追加] を選択します**。

    [Image: パスキー プロファイルを追加する方法を示すスクリーンショット。]
5. プロファイルの**名前**を入力します。たとえば、**Windows 上の Entra パスキー**などです。
6. **Passkey 型**の場合は、[**デバイス バインド]** を選択します。
7. **[ターゲット固有の AAGUIDS**] を選択し、[**動作**] を **[許可**] に設定します。
8. **+ AAGUID を追加**&gt;**Windows Hello** と **保存**を選択します。

    [Image: Windows Hello AAGUIDs 構成オプションを示すパスキー プロファイル構成設定のスクリーンショット。]

#### 例: Microsoft Authenticator と Windows Hello のパスキーを許可する

特定の AAGUID をターゲットにして、ユーザーが登録できる認証子を制御できます。 この例では、パスキー プロファイルにより、Windows または Microsoft Authenticator でのパスキーの使用が許可されます。

このプロファイルを構成するには:

1. **ターゲット固有の AAGUID を選択します**。
2. **[動作]** を **[許可**] に設定します。
3. **+ AAGUID を追加**&gt;**Windows Hello** と **保存**を選択します。 **+ AAGUID を追加**&gt;**Microsoft Authenticator**、**保存** の順に選択します。

この構成では、両方の AAGUID セットが許可リストに含まれているため、ユーザーはパスキーをMicrosoft AuthenticatorまたはWindowsのWindows Helloに登録できます。

[Image: ターゲット固有の AAGUID が選択され、動作が [許可] に設定され、Microsoft Authenticatorと Windows Hello AAGUID が追加されたパスキー プロファイル設定の追加のスクリーンショット。]

#### 例: Windows Helloハードウェア認証子のみを許可する

また、特定の AAGUID をターゲットにして、ハードウェアベースのWindows Helloパスキーを要求することもできます。 この例では、高保証パスキー プロファイルでは、Windows Helloハードウェア認証子のみが許可され、Windows Helloソフトウェア認証システムは許可されません。

この制限を構成するには:

1. **ターゲット固有の AAGUID を選択します**。
2. **[動作]** を **[許可**] に設定します。
3. **モデル/プロバイダー AAGUID** で、**Windows Hello Hardware Authenticator** と **Windows Hello VBS Hardware Authenticator** の AAGUID を追加し、**保存**します。

この構成では、ユーザーは、デバイスがハードウェアベースのWindows Helloをサポートしている場合にのみ、Windowsにパスキーを登録できます。 Windows Hello ソフトウェア認証システム AAGUID は許可リストに含まれていないため、ソフトウェアのみの登録はブロックされます。

[Image: [ターゲット固有の AAGUID] が選択され、[動作] が [許可] に設定され、Windows Hello ハードウェア認証器と Windows Hello VBS ハードウェア認証器の AAGUID が追加された [パスキー プロファイルの追加] 設定のスクリーンショット。]

### Windows で Microsoft Entra パスキー用プロファイルのグループを有効にしてターゲットにする

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 | ポリシー** ページで、**パスキー (FIDO2)**&gt;**有効化して対象を指定** を選択します。
4. [ **有効化] タブと [ターゲット** ] タブで、[ **有効]** が **[オン]** になっていることを確認します。
5. [ **ターゲットの追加]** を選択し、[ **すべてのユーザー** ] または **[ターゲットの選択]** を選択して特定のグループを選択します。

    [Image: パスキー プロファイルのターゲットを追加する方法を示すスクリーンショット。]
6. Windows 上の Microsoft Entra パスキーのプロファイルを選択し、[**Save**] を選択します。

    [Image: Windows で Microsoft Entra パスキー用のプロファイルを有効にして対象にする方法を示すスクリーンショット。]

### FAQ

**質問**: Windows での Microsoft Entra パスキーのユース ケースは何ですか?

**回答**: 次の場合は、Windows で Microsoft Entra パスキーを使用します。

- Windows にパスキー (FIDO2) をローカルに格納する必要があります。
- ユーザーは、1 台の PC から複数の Microsoft Entra アカウントにアクセスします。
- 未登録、個人用、または共有デバイスで、標準ベースのフィッシングに強い Microsoft Entra へのサインインが必要です。

**質問**: Windows 上の Microsoft Entra パスキーは Windows Hello for Business に置き換えられますか?

**回答 :** いいえ。 Windows 上の Microsoft Entra パスキーは、Windows Hello for Business に代わることはありません。 Windows Hello for Business は、企業の管理対象デバイス、Microsoft Entra 参加済みデバイス、または登録済みデバイスにサインインするための推奨ソリューションです。 Windows 上の Microsoft Entra passkey は、デバイスが参加または登録されていないシナリオで Windows でパスキー (FIDO2) を有効にすることで、Windows Hello for Business を補完します。 Windows 上の Microsoft Entra パスキーは、デバイスのサインインをサポートしていません。

注

Windows Hello for Business 資格情報が同じアカウントとコンテナーに既に存在する場合、ユーザーは Windows にパスキーを登録できません。 このブロックは、ユーザーが合計 50 個のプラットフォーム資格情報を超えると適用されない場合があります。

**質問**: Microsoft Entra パスキーは同期されていますか?

**回答 :** いいえ。 Windows 上の Microsoft Entra パスキーはデバイスにバインドされ、ローカルの Windows Hello コンテナーに格納されます。 デバイス間で同期されることはありません。 各デバイスには、Microsoft Entra アカウントごとに個別のパスキー登録が必要です。

### WindowsにMicrosoft Entraパスキーを登録する

管理者が Windows パスキー プロファイルを作成した後、ユーザーはパスキーをデバイス上のローカル Windows Hello コンテナーに直接登録できます。

登録手順については、「[WindowsにMicrosoft Entraパスキーを登録する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-entra-passkey-windows)」を参照してください。

### Windowsで Microsoft Entra パスキーを使用してサインインする

登録後、ユーザーはデバイスのWindows Helloに格納されているパスキーを使用して、Microsoft Entra IDにサインインできます。

サインイン手順については、「Windows[でMicrosoft Entraパスキーを使用してサインインする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-entra-passkey-windows)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-external-method-manage"} -->
## Microsoft Entra ID で外部 MFA を管理する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-external-method-manage
- Summary: Microsoft Entra 多要素認証の外部 MFA メソッドを管理する方法について説明します

以前は外部認証方法と呼ばれる外部多要素認証 (MFA) を使用すると、ユーザーは職場または学校アカウントでサインインするときに MFA 要件を満たすために外部プロバイダーを選択できます。 Microsoft Entra ID は、ID コントロール プレーンとして、ポリシーの完全な評価とアクセスの決定を引き続き処理します。

### 外部 MFA を構成するために必要なメタデータ

外部 MFA を構成するには、外部認証プロバイダーから次の情報が必要です。

- **アプリケーション ID** は、一般的にはプロバイダーのマルチテナント アプリケーションで、統合の一部として使用されます。 テナントのこのアプリケーションには、管理者の同意が必要です。
- **クライアント ID** は、認証を要求する Microsoft Entra ID を識別するために、認証統合の一部として使用されるプロバイダーの識別子です。
- **探索 URL** は、外部認証プロバイダーの OpenID Connect (OIDC) 検出エンドポイントです。

    アプリの登録を設定する方法の詳細については、「 [Microsoft Entra ID を使用して新しい外部認証プロバイダーを構成する」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-external-method-provider#configure-a-new-external-authentication-provider-with-microsoft-entra-id)参照してください。

    重要

    kid (キー ID) プロパティが、id\_tokenの JSON Web トークン (JWT) ヘッダーと、プロバイダーのjwks\_uriから取得した JSON Web キー セット (JWKS) の両方で base64 でエンコードされていることを確認します。 このエンコードアラインメントは、認証プロセス中にトークン署名をシームレスに検証するために不可欠です。 配置が間違うと、キーの一致または署名の検証に問題が発生する可能性があります。

### Microsoft Entra 管理センターで外部 MFA を管理する

外部 MFA は、組み込みメソッドと同様に、Microsoft Entra ID 認証方法ポリシーを使用して管理されます。

#### 管理センターで外部 MFA を構成する

管理センターで外部 MFA を構成する前に、 外部 MFA を構成するためのメタデータがあることを確認してください。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**&gt;**外部 MFA の追加**に移動します。

    [Image: Microsoft Entra 管理センターで外部 MFA を追加する方法のスクリーンショット。]

    プロバイダーからの構成情報に基づいてメソッドのプロパティを追加します。 次に例を示します。

    - 名前: Adatum
    - クライアント ID: 00001111-aaaa-2222-bbbb-3333cccc4444
    - 探索エンドポイント: `https://adatum.com/.well-known/openid-configuration`
    - アプリ ID: 11112222-bbbb-3333-cccc-4444dddd5555

    重要

    ユーザーには、メソッド ピッカーに表示名が表示されます。 メソッドの作成後に名前を変更することはできません。 表示名は一意である必要があります。

    [Image: 外部 MFA プロパティを追加する方法のスクリーンショット。]

    プロバイダーのアプリケーションに対する管理者の同意を付与するには、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)ロールが必要です。 同意の付与に必要なロールがない場合でも、認証方法を保存することはできますが、同意が付与されるまで有効にすることはできません。

    プロバイダーからの値を入力した後、ボタンを押して、正しく認証するために必要な情報をユーザーから読み取ることができるように、アプリケーションに管理者の同意を付与するよう要求します。 管理者アクセス許可を持つアカウントでサインインし、プロバイダーのアプリケーションに必要なアクセス許可を付与するよう要求されます。

    サインインした後、[ **同意** する] を選択して管理者の同意を付与します。

    [Image: 管理者の同意を付与する方法を示すスクリーンショット。]

    同意を付与する前に、プロバイダーのアプリケーションで要求されているアクセス許可を確認できます。 管理者の同意を付与し、変更が複製されると、管理者の同意が付与されたことを示すためにページが更新されます。

    [Image: 同意が付与された後の認証方法ポリシーのスクリーンショット。]

アプリケーションにアクセス許可がある場合は、保存する前にメソッドを有効にすることもできます。 そうでない場合は、メソッドを無効の状態で保存し、アプリケーションの同意が付与された後に有効にする必要があります。

メソッドが有効になると、範囲内のすべてのユーザーが MFA プロンプトに対してこのメソッドを選択できるようになります。 プロバイダーからのアプリケーションの同意が承認されていない場合、そのメソッドでのサインインは失敗します。

アプリケーションが削除されたり、アクセス許可がなくなったりすると、ユーザーにエラーが表示され、サインインに失敗します。 メソッドは使用できません。

#### 管理センターで外部 MFA を管理する

Microsoft Entra 管理センターで外部 MFA を管理するには、認証方法ポリシーを開きます。 メソッド名を選択すると、構成オプションが開きます。 どのユーザーをこのメソッドに含めるか、除外するかを選択することができます。

[Image: 特定のユーザーの外部 MFA の使用状況をスコープ設定する方法のスクリーンショット。]

#### 管理センターで外部 MFA を削除する

ユーザーが外部 MFA を使用できないようにする場合は、次のいずれかを実行できます。

- **[有効にする]** を **[オフ]** に設定して、メソッド構成を保存します
- **[削除] を**選択してメソッドを削除する

[Image: 外部 MFA を削除する方法のスクリーンショット。]

### Microsoft Graph を使用して外部 MFA を管理する

Microsoft Graph を使用して認証方法ポリシーを管理するには、`Policy.ReadWrite.AuthenticationMethod` アクセス許可が必要です。 詳細については、「[authenticationMethodsPolicy を更新する](https://learn.microsoft.com/ja-jp/graph/api/authenticationmethodspolicy-update)」を参照してください。

### ユーザー エクスペリエンス

外部 MFA が有効になっているユーザーは、サインイン時に多要素認証が必要な場合に使用できます。

ユーザーがサインインする他の方法があり、 [システム優先認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-system-preferred-authentication) が有効になっている場合、それらの他の方法は既定の順序で表示されます。 ユーザーは別の方法を使用して、外部 MFA を選択できます。 たとえば、ユーザーが別の方法として Authenticator を有効にしている場合、[数値の一致](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match)が要求されます。

[Image: システム優先認証が有効になっているときに外部 MFA を選択する方法のスクリーンショット。]

ユーザーが他の方法を有効にしていない場合は、外部 MFA のみを選択できます。 外部認証プロバイダーにリダイレクトされ、認証が完了します。

[Image: 外部 MFA を使用してサインインする方法のスクリーンショット。]

### 外部 MFA の認証方法の登録

外部 MFA が有効になっているグループのメンバーであるユーザーは、外部 MFA を使用して MFA を満たすことができます。 これらのユーザーは、認証方法の登録に関するレポートには含まれません。

#### ユーザーがセキュリティ情報に外部 MFA を登録する方法

ユーザーは、次の手順に従って、セキュリティ情報に外部 MFA を登録できます。

1. [セキュリティ情報](https://mysignins.microsoft.com/security-info)にサインインします。
2. [ **+ サインイン方法の追加]** を選択します。
3. 使用可能なオプションの一覧からサインイン方法を選択するように求められたら、[ **外部認証方法**] を選択します。
4. 確認画面で **[次へ** ] を選択します。
5. 外部プロバイダーで 2 番目の要素チャレンジを完了します。 成功した場合、ユーザーはサインイン方法に一覧表示されている外部 MFA を確認できます。

#### 登録ウィザードを使用してユーザーが外部 MFA を登録する方法

ユーザーがサインインすると、登録ウィザードによって、使用が有効になっている外部 MFA メソッドを登録できます。 他の認証方法が使用可能になっている場合は、**別の方法を設定する**&gt;**外部認証方法**を選択し、続行する必要があるかもしれません。 外部 MFA を Microsoft Entra ID に登録するには、外部 MFA プロバイダーで認証する必要があります。

認証が成功すると、登録が完了したことを確認するメッセージが表示され、外部 MFA が登録されます。 ユーザーは、アクセスするリソースにリダイレクトされます。

認証に失敗した場合、ユーザーは登録ウィザードにリダイレクトされ、登録ページにエラー メッセージが表示されます。 ユーザーは、もう一度試すか、他の方法で有効になっている場合は、別のサインイン方法を選択できます。

#### 管理者がユーザーの外部 MFA を登録する方法

管理者は、外部 MFA のユーザーを登録できます。 外部 MFA にユーザーを登録する場合、ユーザーは [、セキュリティ情報](https://mysignins.microsoft.com/security-info) または登録ウィザードを使用して外部 MFA を登録する必要はありません。

管理者は、ユーザーの代わりに登録を削除することもできます。 次の署名によって新しい登録がトリガーされるため、ユーザーは回復シナリオで役立つ登録を削除できます。 外部 MFA 登録は、 [Microsoft Entra 管理センター](https://entra.microsoft.com/) または [Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/api/resources/externalauthenticationmethod) で削除できます。 管理者は、PowerShell スクリプトを作成して、複数のユーザーの登録状態を一度に更新できます。

Microsoft Entra 管理センターの場合:

1. **[ユーザー]**&gt;**[すべてのユーザー]** の順に選択します。
2. 外部 MFA に登録する必要があるユーザーを選択します。
3. [ユーザー] メニューの [ **認証方法**] を選択し、[ **+ 認証方法の追加]** を選択します。
4. **[外部認証方法]** を選択します。
5. 1 つ以上の外部 MFA メソッドを選択し、[ **保存]** を選択します。
6. 成功メッセージが表示され、前に選択した方法が **[使用可能な認証方法]** に一覧表示されます。

### 外部 MFA と条件付きアクセスを使用するためのベスト プラクティス

外部 MFA と条件付きアクセスを使用する場合は、いくつかの重要な要素を考慮する必要があります。

#### 外部 MFA と条件付きアクセスのカスタム コントロールを並列で使用する

外部 MFA とカスタム コントロールは並列で動作できます。 Microsoft では、管理者に次の 2 つの条件付きアクセス ポリシーを構成することを推奨しています。

- カスタム コントロールを適用するための 1 つのポリシー
- MFA の付与が必要なもう 1 つのポリシー

各ポリシーにユーザーのテスト グループを含めますが、両方ではありません。 ユーザーが両方のポリシーに含まれる場合、または両方の条件を持つポリシーに含まれる場合、ユーザーはサインイン時に MFA を満たす必要があります。 また、カスタム コントロールを満たす必要があるため、外部プロバイダーに 2 回リダイレクトされます。

#### 条件付きアクセスにおけるサインイン頻度ポリシーでの外部 MFA の使用

調査では、MFA プロンプトをユーザーの意図に合わせることの重要性が強化されました。 外部 MFA では、ユーザーは条件付きアクセス サインイン頻度ポリシーを使用して構成された MFA の鮮度要件に基づいて、MFA プロバイダーにリダイレクトされます。 ユーザーエクスペリエンスに悪影響を与え、生産性を低下させ、ユーザーが資格情報を入力するように調整することでフィッシングリスクを高める可能性があるため、過度に頻繁に再認証することはお勧めしません。 サインイン頻度ポリシーを構成するときは、 [再認証のガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concepts-azure-multi-factor-authentication-prompts-session-lifetime) に従うことをお勧めします。

### FAQ

**質問：** デバイスのセットアップ中に Windows 10 で外部 MFA が機能しないのはなぜですか?

**答え：** **外部 MFA 専用 ID を**使用して **Windows 10** を実行しているデバイスを設定すると、**Out-of-Box (OOB) セットアップ エクスペリエンス**が失敗し、サインインを続行できないという問題が発生する可能性があります。

この動作は、 **Windows 10 が OOBE (Out-of-Box Experience) 中に外部 MFA をネイティブにサポートしていないため**に発生します。 Microsoft は Windows 10 (https://www.microsoft.com/windows/end-of-support?msockid=26a3312b6b246f501ec624846a4f6e11) をサポートしなくなり、 **外部 MFA サポートを拡張する予定はありません** 。

サインインに外部 MFA を使用するには、 **Windows 11 にアップグレードします**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-find-coverage-gaps"} -->
## Microsoft Entra ID で管理者の強力な認証範囲にギャップがないか見つけて対処する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-find-coverage-gaps
- Summary: Microsoft Entra ID で管理者の強力な認証範囲にギャップがないか見つけて対処する方法について説明します

テナントの管理者に対して多要素認証 (MFA) を要求することは、テナントのセキュリティを強化するために実行できる最初の手順の 1 つです。 この記事では、すべての管理者を確実に多要素認証の対象とする方法について説明します。

### Microsoft Entra ビルトイン Administrator ロールの現在の使用状況を検出する

[Microsoft Entra ID のセキュア スコア](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-identity-secure-score)を使うと、テナントで**管理者ロールに対して MFA が必須になっているかどうか**についてのスコアが提供されます。 この改善のための処置では、[管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)を持つユーザーの MFA 使用状況を追跡します。

管理者が MFA ポリシーの対象となっているかどうかは、さまざまな方法で確認できます。

- 特定の管理者のサインインのトラブルシューティングを行う場合は、サインイン ログを使用できます。 サインイン ログでは、特定のユーザーの **[認証要件]** をフィルター処理できます。 **[認証要件]** が **[単一要素認証]** となっているサインインは、サインインに必要な多要素認証ポリシーが適用されていないことを意味します。

    [Image: サインイン ログのスクリーンショット。]

    特定のサインインの詳細を表示する場合は、**[認証の詳細]** タブを選択して、MFA 要件の詳細を確認します。 詳細については、「[サインイン ログ アクティビティの詳細](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-in-log-activity-details)」を参照してください。

    [Image: 認証アクティビティの詳細のスクリーンショット。]
- ユーザー ライセンスに基づいて有効にするポリシーを選択できるように、[MFA ポリシーを比較し](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-licensing#compare-multi-factor-authentication-policies)、組織にとって最適な手順を確認するうえで役立つ新しい MFA 有効化ウィザードが用意されています。 ウィザードには、過去 30 日間に MFA によって保護された管理者が表示されます。

    [Image: 多要素認証有効化ウィザードのスクリーンショット。]
- [このスクリプト](https://github.com/microsoft/AzureADToolkit/blob/main/src/Find-AADToolkitUnprotectedUsersWithAdminRoles.ps1)を実行すると、過去 30 日間に MFA を使用して、またはなしでサインインしたディレクトリ ロールの割り当てを持つすべてのユーザーのレポートをプログラムで生成できます。 このスクリプトでは、すべてのアクティブな組み込みロールとカスタムロールの割り当て、すべての利用可能な組み込みロールとカスタムロールの割り当て、およびロールが割り当てられているグループが列挙されます。

### 管理者に多要素認証を適用する

多要素認証で保護されていない管理者を見つけた場合は、次のいずれかの方法で保護できます。

- 管理者に Microsoft Entra ID P1 または P2 のライセンスが付与されている場合は、[条件付きアクセス ポリシーを作成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)して管理者に MFA を適用することができます。 このポリシーを更新することで、カスタム ロールに含まれるユーザーに MFA を要求することもできます。
- [MFA 有効化ウィザード](https://aka.ms/MFASetupGuide)を実行して MFA ポリシーを選択します。
- [Privileged Identity Management](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) でカスタムまたは組み込みの管理者ロールを割り当てると、ロールのアクティブ化時に多要素認証が必要になります。

### 管理者に対してパスワードレスおよびフィッシングに抵抗できる認証方法を使用する

管理者が多要素認証の対象となり、しばらく使用した後、認証強度を高め、パスワードレスでフィッシングに対抗できる認証方法を使用します。

- [電話によるサインイン (Microsoft Authenticator を使用)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app)
- [FIDO2](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)
- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/)

これらの認証方法とそのセキュリティに関する考慮事項の詳細については、[Microsoft Entra の認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication)に関するページ参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-methods-manage"} -->
## 認証方法ポリシーに移行する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-methods-manage
- Summary: 認証方法ポリシーで多要素認証とセルフサービス パスワード リセット (SSPR) の設定を一元管理する方法について説明します。

多要素認証 (MFA) とセルフサービス パスワード リセット (SSPR) を個別に制御する Microsoft Entra ID [レガシ ポリシー設定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#legacy-mfa-and-sspr-policies)を、[認証方法ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage)を使用した一元管理に移行できます。

Microsoft Entra 管理センターの認証方法移行ガイドを使用して、移行を自動化できます。 このガイドは、MFA と SSPR の現在のポリシー設定の監査に役立つウィザードを提供します。 次に、これらの設定を認証方法ポリシーに統合します。ここでは、これらの設定は、より簡単にまとめて管理できます。

独自のスケジュールでポリシー設定を手動での移行もできます。 移行プロセスは完全に元に戻すことができます。 認証方法ポリシーでユーザーとグループの認証方法をより正確に構成しながら、テナント全体の MFA ポリシーと SSPR ポリシーを引き続き使用できます。

移行中にこれらのポリシーがどのように連携するかの詳細については、「[Microsoft Entra ID の認証方法を管理する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage)」を参照してください。

注

移行ガイドでは、テナント ポリシー設定のみを移行します。 個々のユーザー設定は移行されません。

### 自動移行ガイド

自動移行ガイドでは、わずか数回のクリックで認証方法を管理する場所の移行ができます。 Microsoft [Entra 管理センター](https://entra.microsoft.com) からアクセスするには、 **Entra ID**&gt;**Authentication メソッド**&gt;**Policies** を参照します。

[Image: ウィザードのエントリ ポイントを強調表示している [認証方法ポリシー] ブレードのスクリーンショット。]

ウィザードの最初のページでは、その内容としくみについて説明します。 参照用の各レガシ ポリシーへのリンクも提供します。

[Image: ウィザードの最初のページを強調表示している [認証方法ポリシー] ブレードのスクリーンショット。]

次に、従来の MFA ポリシーと SSPR ポリシーで組織が現在有効にしている内容に基づいて、認証方法ポリシーを構成しています。 いずれかのレガシ ポリシーでメソッドが有効になっている場合、認証方法ポリシーでも有効にすることをお勧めします。 この構成では、ユーザーは以前に使用したものと同じ方法を使用して、サインインとパスワードのリセットを続行できます。

さらに、パスキー、一時アクセス パス、Microsoft Authenticator などの最新のセキュリティで保護された最新の方法を有効にして、組織のセキュリティ体制の改善をお勧めします。 推奨される構成の編集には、各方法の横にある鉛筆アイコンを選択します。

[Image: ウィザードの 2 番目のページを強調表示している [認証方法ポリシー] ブレードのスクリーンショット。]

構成に問題がなければ、**[移行する]** を選択し、移行を確認します。 認証方法ポリシーは、ウィザードで指定された構成と一致するように更新されます。 従来の MFA および SSPR ポリシーの認証方法は淡色表示になり、適用されなくなります。

移行の状態が **Migration Complete**に更新されます。 必要に応じて、この状態を **[進行中]** にいつでも変更して、従来のポリシーのメソッドを再度有効にできます。

### 手動移行

まず、ユーザーが使用できるそれぞれの認証方法について、既存のポリシー設定の監査を行います。 移行中にロールバックする場合は、以下の各ポリシーからの認証方法設定の記録が必要な場合があります。

- MFA ポリシー
- SSPR ポリシー (使用されている場合)
- 認証方法ポリシー (使用されている場合)

SSPR を使用しておらず、認証方法ポリシーをまだ使用していない場合は、MFA ポリシーから設定を取得するだけでかまいません。

#### レガシ MFA ポリシーを確認する

まず、レガシ MFA ポリシーで使用できる方法を文書化します。

1. [認証ポリシー管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[Entra ID]**&gt;**[ユーザー]**&gt;**[ユーザーごとの MFA]**&gt;**[サービス設定]** を参照して設定を表示します。

テナント全体の設定が表示されるため、ユーザーまたはグループの情報は必要ありません。

[Image: レガシ Microsoft Entra 多要素認証ポリシーのスクリーンショット。]

それぞれの方法がテナントに対して有効かどうかをメモします。 次の表は、レガシ MFA ポリシーで使用できる方法と、認証方法ポリシーの対応する方法を示しています。

| 多要素認証ポリシー | 認証方法ポリシー |
| --- | --- |
| 電話の呼び出し | 音声通話 |
| 電話へのテキスト メッセージ | SMS |
| モバイル アプリでの通知 | Microsoft Authenticator |
| モバイル アプリからの確認コードまたはハードウェア トークン | サード パーティ製のソフトウェア OATH トークンハードウェア OATH トークンMicrosoft Authenticator |

#### レガシ SSPR ポリシーを確認する

従来の SSPR ポリシーで使用できる認証方法を取得するには、 **Entra ID**&gt;**Users**&gt;**Password reset**&gt;**Authentication メソッド**に移動します。 次の表は、レガシ SSPR ポリシーで使用できる方法と、認証方法ポリシーの対応する方法を示しています。

[Image: レガシ Microsoft Entra SSPR ポリシーのスクリーンショット。]

SSPR の範囲内のユーザー (すべてのユーザー、1 つの特定のグループ、またはユーザーなし) と、そのユーザーが使用できる認証方法を記録します。 セキュリティの質問は、認証方法ポリシーではまだ管理できません。また、従来の SSPR 認証方法の設定でも管理できます。 **Entra ID**&gt;**Users**&gt;**Password reset**&gt;**Properties** に移動して、現在のセキュリティの質問情報を確認できます。

| SSPR 認証方法 | 認証方法ポリシー |
| --- | --- |
| モバイル アプリの通知 | Microsoft Authenticator |
| モバイル アプリ コード | Microsoft Authenticatorソフトウェア OATH トークン |
| Email | 電子メールの OTP |
| 携帯電話 | 音声通話SMS |
| 会社電話 | 音声通話 &gt; [構成] タブ |
| セキュリティの質問 | まだ使用できません。後で使用するために質問をコピーします |

#### 認証方法ポリシー

認証方法ポリシーの設定を確認するには、少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインし、**Entra ID**&gt;**Authentication メソッド**&gt;**Policies** を参照します。 新しいテナントでは、すべての方法が既定で **[オフ]** になっています。これにより、レガシ ポリシー設定を既存の設定とマージする必要がないため、移行が簡単になります。

1. [認証ポリシー管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[Entra ID]**&gt;**[認証方法]**&gt; に移動します。

[Image: 認証方法を示すスクリーンショット。]

認証方法ポリシーには、FIDO2 セキュリティ キー、一時アクセス パス、Microsoft Entra 証明書ベースの認証など、レガシ ポリシーで使用できないその他の方法があります。 これらの方法は移行の範囲外であるため、構成済みであれば変更を加える必要はありません。

認証方法ポリシーで他の方法を有効にした場合は、それらの方法を使用できる、または使用できないユーザーとグループを書き留めます。 方法の使い方を制御する構成パラメーターをメモしておきます。 たとえば、プッシュ通知で位置情報を提供するように Microsoft Authenticator を構成できます。 それぞれの方法に関連付けられた同様の構成パラメーターに対して有効になっているユーザーとグループを記録してください。

### 移行を開始する

使用中のポリシーから使用可能な認証方法をキャプチャしたら、移行を開始できます。 認証方法ポリシーを開いて、**[移行の管理]** を選択し、**[移行が進行中]** を選択します。

[Image: 移行プロセスを開始する方法を示すスクリーンショット。]

このオプションは、サインインシナリオとパスワードリセットシナリオの両方に新しいポリシーが適用されるため、変更を加える前に設定します。

[Image: [移行が進行中] のスクリーンショット。]

次の手順では、監査に合わせて認証方法ポリシーを更新します。 それぞれの方法を 1 つずつ確認します。 テナントがレガシ MFA ポリシーのみを使用していて、SSPR を使用していない場合、更新は簡単です。すべてのユーザーに対してそれぞれの方法を有効にして、既存のポリシーと正確に一致させることができます。

テナントが MFA と SSPR の両方を使用している場合は、それぞれの方法について検討する必要があります。

- 両方のレガシ ポリシーで方法が有効になっている場合は、認証方法ポリシーですべてのユーザーに対してその方法を有効にします。
- 両方のレガシ ポリシーで方法が無効になっている場合は、認証方法ポリシーですべてのユーザーに対してその方法を無効のままにします。
- 1 つのポリシーでのみ方法が有効になっている場合は、すべての状況でその方法を使用可能にするかどうかを決定する必要があります。

ポリシーが一致する場合は、現在の状態と簡単に一致させることができます。 不一致がある場合は、方法を完全に有効または無効にするかどうかを決定する必要があります。 たとえば、MFA のプッシュ通知を許可するために **[モバイル アプリによる通知]** が有効になっているとします。 レガシ SSPR ポリシーでは、**[モバイル アプリの通知]** 方法は有効になっていません。 その場合、レガシ ポリシーでは MFA のプッシュ通知が許可されますが、SSPR では許可されません。

認証方法ポリシーでは、SSPR と MFA の両方に対して **[Microsoft Authenticator]** を有効にするか無効にするかを選択する必要があります ([Microsoft Authenticator] を有効にすることをお勧めします)。

認証方法ポリシーでは、すべてのユーザーに加えて、ユーザーのグループに対して方法を有効にするオプションもあります。また、特定の方法を使用できないようにユーザーのグループを除外することもできます。 つまり、どのユーザーがどの方法を使用できるかをきわめて柔軟に制御できます。 たとえば、すべてのユーザーに対して **Microsoft Authenticator** を有効にし、**SMS** と **音声通話**を、これらの方法を必要とする 20 人のユーザーの 1 グループに制限できます。

認証方法ポリシーでそれぞれの方法を更新する場合、一部の方法には構成可能なパラメーターが用意されており、対象の方法の使い方を制御できます。 たとえば、認証方法として **音声通話** を有効にした場合、[ **構成** ] タブで、会社の電話と携帯電話の両方を許可するか、モバイルのみを許可するように選択できます。 プロセスを実行して、監査からそれぞれの認証方法を構成します。

既存のポリシーと一致させる必要はありません。 これは、有効な方法を確認し、テナントのセキュリティと使いやすさを最大化する新しいポリシーを選択するための絶好の機会です。 既にユーザーが使用している方法を無効にすると、ユーザーが新しい認証方法を登録する必要があり、以前に登録した方法を使用できなくなる場合があることに注意してください。

以降のセクションでは、それぞれの方法に関する移行のガイダンスを示します。

#### ワンタイム パスコードの電子メール送信

**[メールのワンタイム パスコード]** には、次の 2 つのコントロールがあります。

**[有効化とターゲット]** セクションで: テナント メンバーは、特定のグループを含めるか除外するか (またはすべてのメンバー ユーザーに対して有効にする) を指定して、**[パスワードのリセット]** で電子メール OTP の使用を許可できます。

**[構成]** セクションで: B2B ユーザーによる**サインイン**での電子メールの OTP の使用を制御する **[外部ユーザーに電子メール OTP の使用を許可する]** コントロールが別途用意されています。 この設定が有効になっている場合、電子メール OTP 認証方法を無効にすることはできません。

#### Microsoft Authenticator

レガシ MFA ポリシーで **[モバイル アプリによる通知]** が有効になっている場合は、認証方法ポリシーで **[すべてのユーザー]** に対して **[Microsoft Authenticator]** を有効にします。 プッシュ通知またはパスワードレス認証を許可するには、認証モードを **[任意]** に設定します。

レガシ MFA ポリシーで **[モバイル アプリまたはハードウェア トークンからの確認コード]** が有効になっている場合は、**[Microsoft Authenticator OTP の使用を許可する]** を **[はい]** に設定します。

[Image: Microsoft Authenticator OTP のスクリーンショット。]

注

ユーザーが **[別の認証アプリを使用します]** ウィザードを使用して、OTP コードに対してのみ Microsoft Authenticator アプリを登録する場合は、**サードパーティ製ソフトウェア OATH トークン** ポリシーを有効にする必要があります。

#### SMS と音声通話

レガシ MFA ポリシーでは、**[SMS]** と **[電話]** に個別のコントロールがあります。 ただし、SMS と音声通話の両方に対して携帯電話を有効にする **[携帯電話]** コントロールもあります。 また、**[会社電話]** の別のコントロールでは、音声通話に対してのみ会社電話を有効にします。

認証方法ポリシーでは、レガシ MFA ポリシーに一致する **SMS** と**音声通話**の制御があります。 テナントが SSPR を使用していて、**[携帯電話]** が有効になっている場合は、認証方法ポリシーで **[SMS]** と **[音声通話]** の両方を有効にします。 テナントで SSPR を使用していて**、Office 電話**が有効になっている場合は、認証方法ポリシーで**音声通話**を有効にし、[**構成**] タブで **Office 電話**オプションが有効になっていることを確認します。

注

**[サインインに使用]** オプションは、**SMS** 設定で既定で有効になっています。 このオプションによって、SMS サインインが有効になります。 ユーザーに対して SMS サインインが有効になっている場合、ユーザーはテナント間の同期からスキップされます。 テナント間同期を使用している場合、または SMS サインインを有効にしない場合は、ターゲット ユーザーの SMS サインインを無効にします。

#### OATH トークン

レガシ MFA ポリシーと SSPR ポリシーの OATH トークン コントロールは、3 種類の OATH トークン (Microsoft Authenticator アプリ、サード パーティ製のソフトウェア OATH TOTP コード ジェネレーター アプリ、ハードウェア OATH トークン) の使用を可能にする単一のコントロールでした。

認証方法ポリシーは、OATH トークンの種類ごとに個別のコントロールを使用して細かく制御できます。 Microsoft Authenticator からの OTP の使用は、ポリシーの **[Microsoft Authenticator]** セクションの **[Microsoft Authenticator OTP の使用を許可する]** コントロールによって制御されます。 サード パーティ製のアプリは、ポリシーの **[サード パーティ製のソフトウェア OATH トークン]** セクションによって制御されます。 ハードウェア OATH トークンは、ポリシーの **[ハードウェア OATH トークン]** セクションによって制御されます。

#### セキュリティの質問

**セキュリティの質問の**制御は、SSPR に残ります。 セキュリティの質問を使用していて、この移行の一環として無効にしたくない場合は、レガシ SSPR ポリシーで有効にしておく必要があります。 次のセクションで説明されているように、秘密の質問を有効にした状態で移行を完了 "できます"。

### 移行を完了する

認証方法ポリシーを更新したら、レガシ MFA ポリシーと SSPR ポリシーを確認して、それぞれの認証方法を 1 つずつ削除します。 それぞれの方法の変更をテストおよび検証します。

MFA と SSPR が想定どおりに動作することを確認し、レガシ MFA ポリシーと SSPR ポリシーが不要になった場合は、移行プロセスを **[移行が完了済み]** に変更できます。 このモードでは、Microsoft Entra は認証方法ポリシーにのみ従います。 **[移行が完了済み]** が設定されている場合、レガシ ポリシーに変更を加えることはできません (SSPR ポリシーの秘密の質問を除く)。 何らかの理由でレガシ ポリシーに戻る必要がある場合は、移行の状態を **[移行が進行中]** にいつでも戻すことができます。

[Image: [移行が完了済み] のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-passkeys-fido2"} -->
## Microsoft Entra IDでFIDO2パスキーを有効にする方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2
- Summary: Microsoft Entra IDでパスキー (FIDO2) を有効にする方法について説明します。

現在パスワードを使用している企業にとって、パスキー (FIDO2) は、ユーザー名やパスワードを入力せずに認証できるシームレスな方法を従業員に提供する手段になります。 パスキー (FIDO2) を使うと、ワーカーの生産性が向上し、セキュリティが強化されます。

この記事では、組織でパスキーを有効にするための要件と手順の一覧を示します。 これらの手順を完了すると、組織内のユーザーは、FIDO2 セキュリティ キー、ネイティブまたはサード パーティのパスキー プロバイダー、またはMicrosoft Authenticatorに格納されているパスキーを使用して、Microsoft Entra アカウントに登録してサインインできます。

Microsoft Authenticatorでパスキーを有効にする方法の詳細については、「 Microsoft Authenticatorを参照してください。

詳細情報については、「[Microsoft Entra ID を使用した FIDO2 認証のサポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility)」を参照してください。

注

現在、Microsoft Entra IDでは次の機能がサポートされています。

- 同期されたパスキー
- FIDO2 セキュリティ キーおよび Microsoft Authenticator に格納されているデバイス バインド パスキー

パスキー (FIDO2) は、Microsoft Entra ID Free を含むすべてのMicrosoft Entra ID エディションで使用できます。 追加のライセンスは必要ありません。 詳細については、「Microsoft Entra ID の Passkeys (FIDO2) 認証方法」を参照してください。

### 概要

組織のパスキーを有効にするには、次の手順を順番に実行します。

1. **パスキー プロファイルを有効化** — Microsoft Entra 管理センターでパスキー プロファイルにオプトインします。 既存のグローバル設定は、既定のパスキー プロファイルに転送されます。
2. **パスキー プロファイルの作成** - ターゲット グループの構成証明、パスキーの種類 (デバイスバインドまたは同期済み)、およびキー制限設定を定義します。
3. **パスキー プロファイルを対象グループに適用する** - パスキー プロファイルを特定のユーザー グループまたはすべてのユーザーに割り当てます。
4. **同期されたパスキーを有効にする** (省略可能) - 同期されたパスキーを許可する場合は、プロファイルのパスキーの種類として **[同期済** み] を選択します。
5. **パスキー サインインを強制する** (省略可能) - 機密性の高いリソースに対してパスキーを要求する条件付きアクセス認証強度ポリシーを作成します。

### パスキープロファイル

#### パスキー プロファイルとは何ですか?

パスキー プロファイルを使用すると、パスキー (FIDO2) 認証に関する詳細なグループベースの構成が可能になります。 1 つのテナント全体の設定の代わりに、構成証明、パスキーの種類 (デバイスバインドまたは同期済み)、Authenticator Attestation GUID (AAGUID) の制限などの特定の要件を定義できます。 管理者と現場スタッフなど、ユーザー グループごとに異なるパスキー プロファイルに要件を適用できます。

注

認証ポリシー管理者は、同期されたパスキーを有効にするためにパスキー プロファイルを構成する必要があります。 詳細については、「 同期されたパスキーを有効にする」を参照してください。

パスキー プロファイルは、対象グループのユーザーがパスキー (FIDO2) を使用して登録および認証する方法を制御する、名前付きポリシー 規則のセットです。 プロファイルは、次のような高度なコントロールをサポートします。

| オプション | コンフィギュレーション |
| --- | --- |
| 証明の実行を強制する | 有効、無効 |
| パスキーの種類 | デバイス結合、同期済み |
| 特定の認証子をターゲットとする | AAGUID によって特定の認証子を許可またはブロックします。 詳細については、「 Authenticator Attestation GUID」を参照してください。 |

#### パスキー プロファイルのユース ケースの例

注

デバイス バインドパスキーと同期パスキーの両方のパスキー プロファイルがMicrosoft Authenticatorをターゲットとする場合、ユーザーは iOS バージョン 6.8.37 または Android バージョン 6.2507.4749 Microsoft Authenticator実行する必要があります。

##### 高い特権を持つアカウントに関する特別な考慮事項

| Passkey プロファイル | 対象グループ | パスキーの種類 | 認定の実施 | 主な制限事項 |
| --- | --- | --- | --- | --- |
| すべてのデバイス バインド パスキー (構成証明が適用されます) | IT 管理者役員エンジニアリング | デバイスに結び付けられた | 有効 | Disabled |
| 同期されたすべてのパスキーまたはデバイスに結び付けられたパスキー | HRSales | デバイス結合、同期済み | Disabled | Disabled |

##### Microsoft Authenticator でのパスキーの対象となるロールアウト

| Passkey プロファイル | 対象グループ | パスキーの種類 | 認定の実施 | 主な制限事項 |
| --- | --- | --- | --- | --- |
| すべてのデバイス バインド パスキー (Microsoft Authenticatorを除く) | すべてのユーザー | デバイスに結び付けられた | 有効 | 有効- 動作: ブロック- AAGUIDs: iOS 用のMicrosoft Authenticator、Android 用Microsoft Authenticator |
| Microsoft Authenticatorのパスキー | パイロット グループ 1パイロット グループ 2 | デバイスに結び付けられた | 有効 | 有効- 動作: 許可- AAGUIDs: iOS 用のMicrosoft Authenticator、Android 用Microsoft Authenticator |

#### パスキー (FIDO2) の Authenticator 構成証明 GUID (AAGUID)

FIDO2 仕様では、各パスキー ベンダーが登録時に Authenticator Attestation GUID (AAGUID) を提供する必要があります。 AAGUID は、製造元やモデルなどのキーの種類を表す 128 ビットの識別子です。 デスクトップおよびモバイル デバイスのパスキー (FIDO2) プロバイダーも登録時に AAGUID を提供することが求められます。

注

ベンダーは、自身が作成するすべての実質的に同一のセキュリティ キーまたはパスキー (FIDO2) プロバイダー全体で AAGUID が同一であり、他のすべての種類のセキュリティ キーまたはパスキー (FIDO2) プロバイダーの AAGUID とは (高い確率で) 異なることを保証する必要があります。 これを保証するために、特定のセキュリティ キー モデルまたはパスキー (FIDO2) プロバイダーの AAGUID はランダムに生成する必要があります。 詳細については、「 [Web 認証: 公開キー資格情報にアクセスするための API - レベル 2 (w3.org)」](https://w3c.github.io/webauthn/)を参照してください。

パスキーベンダーと協力してパスキー (FIDO2) の AAGUID を確認するか、[Microsoft Entra IDで構成証明の対象となるFIDO2セキュリティキーを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-hardware-vendor#fido2-security-keys-eligible-for-attestation-with-microsoft-entra-id)。 パスキー (FIDO2) がすでに登録されている場合は、ユーザーのパスキー (FIDO2) の認証方法の詳細を表示することで、AAGUID を見つけることができます。

[Image: パスキーの AAGUID を表示する方法のスクリーンショット。]

#### Passkey プロファイルの前提条件

- デバイスは、パスキー (FIDO2) 認証をサポートする必要があります。 Microsoft Entra IDに参加しているWindowsデバイスの場合、Windows 10バージョン 1903 以降が最適です。 ハイブリッド参加済みデバイスは、バージョン 2004 以降Windows 10実行する必要があります。
- デバイス バインドパスキーと同期パスキーの両方のパスキー プロファイルがMicrosoft Authenticatorをターゲットとする場合、ユーザーは iOS バージョン 6.8.37 または Android バージョン 6.2507.4749 Microsoft Authenticator実行する必要があります。
- ポリシー サイズの制限:
    - **Passkey (FIDO2)** ポリシーでは、20 KB のサイズ制限がサポートされています。 サイズ制限に達した後は、パスキー プロファイルをさらに保存することはできません。
    - 参照サイズ:
        - 変更なしの基本パスキー ポリシー: 1.44 KB
        - 1 つのパスキープロファイルが適用されたターゲット: 0.23 KB
        - 5つのパスキープロファイルが適用されたターゲット: 0.4 KB
        - AAGUID のないパスキー プロファイル: 0.4 KB
        - 10 個の AAGUID を持つパスキープロファイルは 0.3 KB。
- ユーザーは、パスキー (FIDO2) を登録する前に、過去 5 分以内に多要素認証 (MFA) を完了する必要があります。
- ユーザーには、Microsoft Entra IDの構成証明要件をサポートする認証システムが必要です。 詳細については、「[Microsoft Entra ID FIDO2 セキュリティ キー ベンダーの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-hardware-vendor)を参照してください。

#### パスキー プロファイルを有効にする

注

パスキー プロファイルを有効にすると、グローバル パスキー (FIDO2) ポリシー設定が既定の **パスキー プロファイル**に自動的に転送されます。 既定のパスキー プロファイルを含め、最大 3 つの **パスキー プロファイル**がサポートされています。 より多くのパスキー プロファイルのサポートが開発中です。

1. 少なくとも [Authentication ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてMicrosoft Entra 管理センターにサインインします。
2. **Entra ID**&gt;**Security**&gt;**認証方法**&gt;**ポリシー** に移動します。
3. **Passkey (FIDO2) を**選択します。 バナー テキスト内のリンクを選択して、passkeys プロファイルの使用をオプトインします。

    注

    パスキー プロファイルを有効にすることをオプトインした後は、オプトアウトできません。

    [Image: パスキー プロファイルを有効にする方法を示すスクリーンショット。]
4. [ **構成** ] タブで、[ **セルフサービスの設定を許可する** ] を **[はい**] に設定します。 **[いいえ**] に設定すると、認証方法ポリシーでパスキー (FIDO2) が有効になっている場合でも、[ユーザーはセキュリティ情報](https://mysignins.microsoft.com/security-info)を使用してパスキーを登録できません。 この設定はグローバル ポリシーです。プロファイル レベルではありません。
5. 既定の **パスキー プロファイル**を選択します。

    [Image: 既定のパスキー プロファイルを示すスクリーンショット。]

    **[パスキーの種類**] で、許可するパスキーの種類を選択します。
6. **保存**を選びます。

#### 新しいパスキー プロファイルを作成する

1. [ **構成** ] タブで、[ **+ パスキー プロファイルの追加]** を選択します。
2. プロファイルの詳細を入力します。

    [Image: パスキー プロファイルを追加する方法を示すスクリーンショット。]

    Warnung

    - [ **構成証明の強制]** を **[はい**] に設定した場合、登録時に構成証明が必要になります。 Microsoft Entra IDは、認証子の作成とモデルを信頼されたメタデータと照らして検証できます。 構成証明は、パスキーが本物であり、指定されたベンダーからのものであることを組織に保証します。 強制構成証明が **No** に設定されている場合、Microsoft Entra IDは、パスキーに関する属性 (同期またはデバイス バインドなど) を保証できません。
    - 構成証明の適用は、登録時にのみパスキー (FIDO2) が許可されるかどうかを制御します。 構成証明なしでパスキー (FIDO2) を登録したユーザーは、後で **構成証明の強制** が **はい** に設定されている場合でも、サインインをブロックされません。

    その他のベンダー構成証明の要件については、FIDO2 セキュリティ キー ベンダーの[Microsoft Entra ID構成証明](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-hardware-vendor)を参照してください。

    **キー制限ポリシー**

    - **キー制限の適用** は、組織が特定のセキュリティ キー モデルまたはパスキー プロバイダー (AAGUID によって識別される) のみを許可または禁止する場合にのみ **、[はい** ] に設定する必要があります。 セキュリティ キー ベンダーと協力して、パスキーの AAGUID を特定できます。 パスキーがすでに登録されている場合は、ユーザーのパスキーの認証方法の詳細を表示することで、AAGUID を見つけることができます。

    Warnung

    - キー制限により、特定のモデルまたはプロバイダーが登録と認証の両方に使用できるかどうかを設定します。 キーの制限を変更し、以前は許可していた AAGUID を削除すると、許可された方法を前に登録していたユーザーはサインインに使用できなくなります。
    - [ **構成証明の適用** ] が **[いいえ**] に設定されている場合は、厳密なセキュリティ制御ではなく、AAGUID リストをポリシー ガイドとして使用します。
3. **保存**を選びます。

#### パスキー プロファイルを対象グループに適用する

1. **[有効] と [ターゲット] を選択します**。
2. [ **ターゲットの追加]** を選択し、[ **すべてのユーザー** ] または **[ターゲットの選択** ] を選択して特定のグループを選択します。

    [Image: パスキー プロファイルのターゲットを追加する方法を示すスクリーンショット。]
3. 特定のターゲットに割り当てるパスキー プロファイルを選択します。

    [Image: パスキー プロファイルを選択する方法を示すスクリーンショット。]

    注

    ターゲット グループ (エンジニアリングなど) は、複数のパスキー プロファイルのスコープを設定できます。 ユーザーが複数のパスキー プロファイルのスコープに設定されている場合、パスキーがスコープ付きパスキー プロファイルの少なくとも 1 つの要件を完全に満たしている場合、パスキーを使用した登録と認証が許可されます。 チェックの順序は特にありません。 ユーザーが **Passkeys (FIDO2)** 認証方法ポリシーで除外されたグループのメンバーである場合、ユーザーは FIDO2 パスキーの登録またはサインインから完全にブロックされ、これが含 **まれる** グループに属しているグループよりも優先されます。

#### パスキー プロファイルを削除する

1. **設定**を選択します。
2. 削除するパスキー プロファイルの横にある削除アイコンを選択し、[保存] を選択 **します**。

    注

    プロファイルは、[ **有効化とターゲット]** のユーザー グループに割り当てられない場合にのみ削除できます。 削除アイコンが使用できない場合は、最初にそのプロファイルが割り当てられているターゲットを削除します。

    [Image: パスキー プロファイルを削除する方法を示すスクリーンショット。]

### 同期されたパスキー (FIDO2)

#### 同期パスキーとデバイスバウンドパスキーとは何か

パスキーは、フィッシングに強い強力な認証を提供する FIDO2 ベースの資格情報です。 Microsoft Entra IDでは、次の 2 種類のパスキーがサポートされています。

- デバイス バインド パスキー: 秘密キーは作成され、1 つの物理デバイスに格納され、残されることはありません。 例：
    - Microsoft Authenticator (iOS)
    - Microsoft Authenticator (Android)
    - セキュリティ キー
- 同期されたパスキー: 秘密キーは、ハードウェア セキュリティ モジュール (HSM) によって作成され、ローカル デバイスで暗号化されます。 この暗号化されたキーは同期され、クラウド パスキー プロバイダーに格納されます。 その後、パスキー プロバイダーで認証された他のデバイスで、パスキーを使用できます。 これはプロバイダーによって異なる場合があります。 同期されたパスキーは構成証明をサポートしていません。 例：
    - [Apple iCloud キーチェーン](https://support.apple.com/en-us/102195)
    - [Google パスワード マネージャー](https://security.googleblog.com/2022/10/SecurityofPasskeysintheGooglePasswordManager.html)

注

同期されたパスキーをフィッシングに強い資格情報として扱いますが、他の見当もついていない認証子と同じセキュリティ体制を使用します。

#### 同期されたパスキーの要件

- 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) のアクセス許可を持つアカウント。
- 次の表は、同期されたパスキーを使用するための最小デバイス要件の概要を示しています。 列は、ユーザーがサインインするデバイス プラットフォームを表します。

    | Passkey プロバイダー | Windows | macOS | iOS | Android |
    | --- | --- | --- | --- | --- |
    | Apple パスワード (iCloud キーチェーンとも呼ばれます) | N/A | ネイティブに組み込まれています。macOS 13 以降 | ネイティブに組み込まれています。iOS 16 以降 | N/A |
    | Google パスワード マネージャー | Chrome に組み込まれている | Chrome に組み込まれている | Chrome に組み込まれています。 iOS 17 以降 | ネイティブに組み込まれています (Samsung デバイスを除く)。 Android 9 以降 |
    | その他のパスキー プロバイダー (1Password、Bitwarden など) | ブラウザー拡張機能を確認する | ブラウザー拡張機能を確認する | アプリを確認します。 iOS 17 以降 | アプリを確認します。 Android 14 以降 |

#### 同期されたパスキーを有効にする

まだパスキー プロファイルをオプトインしておらず、構成証明の適用がオフになっている場合、同期されたパスキーは既に有効になっています。 それ以外の場合は、次の手順に従って同期されたパスキーを有効にすることができます。

1. 少なくとも [Authentication ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてMicrosoft Entra 管理センターにサインインします。
2. パスキー プロファイルが有効になっていることを確認します。
3. **Entra ID**&gt;**Security**&gt;**認証方法**&gt;**ポリシー** に移動します。
4. **Passkey (FIDO2)**&gt;**Configure** を選択します。
5. プロファイルを追加するか、既存のプロファイルを編集します。
6. [ **パスキーの種類**] で [ **同期済み**] を選択し、プロファイルを保存します。

注

特定のパスキー プロファイルに対して同期されたパスキーを無効にした場合、対象ユーザーは既にパスキーを登録している場合でも、同期されたパスキーでサインインできません。

#### パスキー (FIDO2) を削除する

ユーザー アカウントにひも付けているパスキー (FIDO2) を削除するには、ユーザーの認証方法から削除します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインし、パスキー (FIDO2) を削除する必要があるユーザーを検索します。
2. [**認証方法**] を選択し&gt;**パスキー (デバイス バインド)** を右クリックし、[削除] を選択**します**。

#### パスキー (FIDO2) サインインを適用する

ユーザーが機密リソースにアクセスするときにパスキー (FIDO2) を使用してサインインさせるには、次を行います。

- フィッシングに強い、組み込みの認証強度を使用する

    または
- カスタム認証強度を作成する

次の手順では、カスタム認証強度を作成する方法を示します。 これは、特定のセキュリティ キー モデルまたはパスキー (FIDO2) プロバイダーに対してのみパスキー (FIDO2) サインインを許可する条件付きアクセス ポリシーです。 FIDO2 プロバイダーの一覧については、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-hardware-vendor)での構成証明の対象となるFIDO2 セキュリティ キーを参照してください。

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com) に [Conditional Access Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator) としてサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**認証の強度** に移動します。
3. [ **新しい認証強度**] を選択します。
4. 新しい認証強度の **名前** を指定します。
5. 必要に応じて **、[説明] を指定します**。
6. **パスキー (FIDO2)** を選択します。
7. 必要に応じて、特定の AAGUID を制限する場合は、[**詳細オプション**]&gt;**[AAGUID の追加**] を選択します。 AAGUID を入力し、[ **保存]** を選択します。
8. [ **次へ** ] を選択し、ポリシーの構成を確認します。

### Microsoft Graph API (プレビュー) を使用して FIDO2 セキュリティ キーをプロビジョニングする

現在プレビュー段階では、管理者は [Microsoft Graph およびカスタム クライアントを使用して、ユーザーに代わって FIDO2 セキュリティ キーをプロビジョニングできます](https://aka.ms/passkeyprovision)。 プロビジョニングには、 [認証管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) または UserAuthenticationMethod.ReadWrite.All アクセス許可を持つクライアント アプリケーションが必要です。 プロビジョニングの改善点は次のとおりです。

- Microsoft Entra IDから WebAuthn **creation Options** を要求する機能
- プロビジョニングされたセキュリティ キーをMicrosoft Entra IDに直接登録する機能

これらの新しい API を使用すると、組織はユーザーに代わってセキュリティ キーにパスキー (FIDO2) 資格情報をプロビジョニングする独自のクライアントを構築できます。 このプロセスを簡略化するには、主要な手順 3 つが必要です。

1. ユーザーの**要求** creationOptions: パスキー (FIDO2) 資格情報をプロビジョニングするために Microsoft Entra ID がクライアントに必要なデータを返します。 これには、ユーザー情報、証明書利用者 ID、資格情報ポリシー要件、アルゴリズム、登録チャレンジなどの情報が含まれます。
2. 作成オプションを使用してパスキー (FIDO2) 資格情報を**プロビジョニング**します。`creationOptions`を使用し、クライアント認証プロトコル (CTAP) をサポートするクライアントを用いて資格情報を設定してください。 この手順では、セキュリティ キーを挿入し、PIN を設定する必要があります。
3. **登録** プロビジョニングされた資格情報を Microsoft Entra ID に: プロビジョニング プロセスからの書式設定された出力を使用し、ターゲット ユーザーのパスキー (FIDO2) 資格情報を登録するために必要なデータを Microsoft Entra ID に提供します。

[Image: パスキー (FIDO2) をプロビジョニングするために必要な手順を示す概念図。]

### 既知の問題

#### セキュリティ キーのプロビジョニング

セキュリティ キーの管理者プロビジョニングはプレビュー段階です。 ユーザーに代わって FIDO2 セキュリティ キーをプロビジョニングする[Microsoft Graphおよびカスタム クライアント](https://aka.ms/passkeyprovision)を参照してください。

#### ゲスト ユーザー

パスキー (FIDO2) 資格情報の登録は、リソース テナント内の B2B コラボレーション ユーザーを含む、内部または外部のゲスト ユーザーではサポートされていません。

#### UPN の変更

ユーザーの UPN が変更されると、その変更に対応するためにパスキー (FIDO2) を変更することはできなくなります。 ユーザーがパスキー (FIDO2) を持っている場合は、 [セキュリティ情報](https://mysignins.microsoft.com/security-info)にサインインし、古いパスキー (FIDO2) を削除して、新しいパスキーを追加する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-qr-code"} -->
## Microsoft Entra ID で QR コード認証を有効にする方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-qr-code
- Summary: Microsoft Entra ID で QR コード認証方法を有効にして、現場担当者のサインイン イベントを改善し、セキュリティで保護する方法について説明します。

このトピックでは、Microsoft Entra ID の認証方法ポリシーで QR コード認証方法を有効にする方法について説明します。 また、ユーザーの QR コード認証方法を管理する方法と、ユーザーが QR コードと PIN を使用してサインインする方法についても説明します。

QR コード認証方法を有効にする前に、現場担当者の職場または自宅のアクセスにセキュリティ制御を使用するためのベスト プラクティスを確認してください。 詳細については、「 [現場担当者を保護するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-frontline-workers)」を参照してください。

### QR コード認証方法を有効にする前提条件

- 有効な Azure サブスクリプション。
    - Azure サブスクリプションをお持ちでない場合は、 [アカウントを作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- サブスクリプションに関連付けられている Microsoft Entra テナント。
    - 必要に応じて、 [Microsoft Entra テナントを作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/sign-up-organization) するか、 [Azure サブスクリプションをアカウントに関連付けます](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)。
- QR コード認証方法を有効にするには、少なくとも Microsoft Entra テナントの [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが必要です。
- QR コード認証方法ポリシーで有効になっている各ユーザーは、使用しない場合でもライセンスを取得する必要があります。 有効な各ユーザーは、次の Microsoft Entra ID、EMS、Microsoft 365 ライセンスのいずれかを保持している必要があります。
    - [Microsoft 365 F1 または F3](https://www.microsoft.com/licensing/news/m365-firstline-workers)
    - [Microsoft Entra ID P1 または P2](https://www.microsoft.com/security/business/microsoft-entra-pricing)
    - [Enterprise Mobility + Security (EMS) E3 または E5](https://www.microsoft.com/microsoft-365/enterprise-mobility-security/compare-plans-and-pricing) または [Microsoft 365 E3 または E5](https://www.microsoft.com/microsoft-365/compare-microsoft-365-enterprise-plans)
    - [Office 365 F3](https://www.microsoft.com/microsoft-365/business/office-365-f3?activetab=pivot%3aoverviewtab)
- Android、iOS、または iPadOS (iOS/iPadOS バージョン 15.0 以降) の共有デバイス。
- 共有デバイスで有効になっている共有デバイス モード (省略可能ですが、強くお勧めします)。
- 2 インチ x 2 インチの QR コードを印刷するプリンター。
- Teams で QR コード認証にアクセスするには、共有デバイスにインストールされている Teams アプリには、Android バージョン 1.0.0.2024143204 以降、iOS バージョン 1.0.0.77.2024132501 以降が必要です。
- 現場管理者[がマイ スタッフを](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/my-staff-configure)使用して QR コードと PIN をプロビジョニング、管理、リセットする場合は、マイ スタッフ ポータルを設定します。

### QR コード認証方法を有効にする

QR コード認証方法は、Microsoft Entra 管理センターまたは Microsoft Graph API を使用して有効にすることができます。

#### Microsoft Entra 管理センターで QR コード認証方法を有効にする

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**ポリシー** に移動します。
3. [c0>QRコードQRコードを有効にして対象を選択対象を追加 QRコードでサインインする必要があるユーザーをグループから選択します。

    [Image: 組織の QR コードを有効にする方法を示すスクリーンショット。]
4. 必要に応じて、既定の QR コード設定を更新します。

    - 既定では、PIN の長さは 8 桁です。 PIN の長さは 8 ~ 20 桁です。 PIN の長さを増やすと、新しい値は PIN に必要な最小桁数になります。 たとえば、PIN の長さを 10 に増やす場合、ユーザーは次のサインイン時に 10 桁の PIN を指定する必要があります。
    - 標準 QR コードの既定の有効期間 (長期使用のためにユーザーに提供) は 365 日です。 範囲は 1 ~ 395 日です。 特定のユーザーに対して QR コード認証方法を追加するときに、標準の QR コードの有効期間を変更できます。

    [Image: QR コードの設定を更新する方法を示すスクリーンショット。]
5. 完了したら、[ **保存**] をクリックします。

#### Microsoft Graph API で QR コード認証方法を有効にする

この例では、PIN の長さが 10 桁で、標準 QR コードの有効期間が 395 日のグループに対して QR コード認証を有効にします。

- **依頼**

    ```https
    PATCH https://graph.microsoft.com/beta/policies/authenticationMethodsPolicy/authenticationMethodConfigurations/qrCodePin
    {
      "@odata.type" : "microsoft.graph.qrCodePinAuthenticationMethodConfiguration", 
      "id": "qrCodePin", 
      "state": "enabled", 
      "includeTargets": [{ 
        "targetType": "group", 
        "id": "b185b746-e7db-4fa2-bafc-69ecf18850dd", 
        }], 
      "excludeTargets": [], 
      "standardQRCodeLifetimeInDays":395,
      "pinLength": 10
    }
    ```
- **応答**

    ```https
    204 No Response
    ```

### ユーザーの QR コード認証方法を追加する

Microsoft Entra 管理センター、マイ スタッフ、または Microsoft Graph API を使用して、ユーザーの QR コード認証方法を追加できます。 一度に許可されるアクティブな QR コード認証方法は 1 つだけです。 "認証方法の追加" 中に標準 QR コードが生成されます。 ユーザーが標準 QR コードを持っていない場合は、有効期間が短い一時 QR コードを追加できます。 標準/一時 QR コードを削除して、新しい標準/一時 QR コードを追加できます。 ユーザーは、任意の時点で 1 つの Standard と 1 つの一時 QR コードのみをアクティブにすることができます。

#### Microsoft Entra 管理センターでユーザーの QR コード認証方法を追加する

1. 少なくとも[認証管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)にサインインします。
2. [ **ユーザー**] に移動し、ユーザーを選択して、[ **認証方法**] をクリックします。
3. [ **認証方法の追加]** をクリックし、[ **QR コード**] を選択します。

    [Image: ユーザーの QR コードを選択する方法を示すスクリーンショット。]
4. 必要に応じて、ユーザーの有効期限を変更します。 **アクティブ化時間**を今以降に設定します。 一時的な PIN を指定または生成します。 カスタム PIN は、QR コード認証方法を追加する場合にのみ指定できます。 リセット イベント中に PIN が自動生成されます。 準備ができたら、[ **追加** ] をクリックして、ユーザーの QR コード認証方法を追加します。

    [Image: ユーザーの QR コードを追加する方法を示すスクリーンショット。]
5. PIN を保存し、[ **イメージのダウンロード** ] をクリックして QR コードをダウンロードして印刷します。 QRコード画像のダウンロードは、最小の最適な印刷サイズを持っています。 QR コードのサイズを小さくすると、QR コード スキャンのパフォーマンスに影響する可能性があります。

    一意のシークレットがあるため、同じ QR コードを再生成することはできません。 何らかの理由で QR コードが機能しない場合は、削除します。 ユーザーの新しい QR コードを作成します。

    [Image: ユーザーの QR コードイメージをダウンロードする方法を示すスクリーンショット。]
6. QR コード認証方法を追加すると、ユーザーが使用できる認証方法として表示されます。

    [Image: ユーザーの使用可能な認証方法に記載されている QR コード認証方法を示すスクリーンショット。]

#### マイ スタッフにユーザーの QR コード認証方法を追加する

1. フロント ライン マネージャーとしてマイ スタッフ ポータルにサインインします。 管理単位と現場担当者を選択します。

    [Image: 管理単位を選択する方法を示すスクリーンショット。]

    [Image: ユーザーを選択する方法を示すスクリーンショット。]
2. [ **QR コード認証方法の管理**] をクリックします。

    [Image: QR コード認証方法を管理する方法を示すスクリーンショット。]
3. [ **QR コード メソッドの追加]** をクリックします。

    [Image: QR コード認証方法を追加する方法を示すスクリーンショット。]
4. 有効期限とアクティブ化の日付を指定し、[ **追加** ] をクリックして、ユーザーの QR コードと PIN を生成します。

    [Image: QR コード認証方法のアクティブ化日を設定する方法を示すスクリーンショット。]
5. PIN を保存し、QR コードをダウンロードまたは印刷して、[ **完了**] をクリックします。 QRコード画像のダウンロードは、最小の最適な印刷サイズを持っています。 サイズを小さくすると、QR コードのスキャンが困難になります。 一意のシークレットがあるため、同じ QR コードを再生成することはできません。 何らかの理由で QR コードが機能しない場合は、削除します。 ユーザーの新しい QR コードを作成します。

    [Image: 管理者が QR コードを追加した後の QR コード認証方法を示すスクリーンショット。]

#### Microsoft Graph API でユーザーの QR コード認証方法を追加する

この例では、ユーザーの QR コード認証方法を追加します。

- **依頼**

    ```https
    HTTP PUT/users/{id | userPrincipalName}/authentication/qrCodePinMethod

    {
      "standardQRCode": {
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
      },
      "pin": {
        "code": "<PIN>"
      }
    }
    ```
- **応答**

    ```https
    HTTP/1.1 201 Created
    Location: /beta/users/aaaaaaaa-bbbb-cccc-1111-222222222222/authentication/qrCodePinMethod`
    Content-type: application/json
    
    {
      "standardQRCode": {
        "id": "BBBBBBBB-1C1C-2D2D-3E3E-444444444444"
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": null,
         "image":
            {
      "binaryValue": "<binaryImageData>",
             "version": 1,
             "errorCorrectionLevel": "H".
             "rawContent": <binary data encoded in QR>        
      }
        },
      "temporaryQRCode": null,
      "pin": {
        "code": "<PIN>",
        "isForcePinChangeRequired": true,
        "createdDateTime": "2024-10-30T12:00:00Z",
        "updatedDateTime": null
      }  
    }
    ```

この例では、ユーザーに QR コード認証方法が追加されているかどうかを確認します。

- **依頼**

    ```https
    GET https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod`
    ```
- **応答**

    ```https
    HTTP/1.1 200 OK
    Content-type: application/json
    
    {
      "id": "<id>",
      "standardQRCode": {
        "id": "BBBBBBBB-1C1C-2D2D-3E3E-444444444444"
        "image": null,
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": "2024-12-30T12:00:00Z"
      },
      "temporaryQRCode": {
        "id": "CCCCCCCC-2D2D-3E3E-4F4F-555555555555"
        "image": null,
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": "2024-12-30T12:00:00Z"
      },
      "pin": {
        "code": null,
        "isForcePinChangeRequired": false,
        "createdDateTime": "2024-10-30T12:00:00Z",
        "updatedDateTime": "2024-11-30T12:00:00Z"
      }
    }
    
    ```

### ユーザーの QR コード認証方法を編集する

Microsoft Entra 管理センター、マイ スタッフ、または Microsoft Graph API を使用して、ユーザーの QR コード認証方法を編集できます。

#### Microsoft Entra 管理センターでユーザーの QR コード認証方法を編集する

- ユーザーの使用可能な認証方法に移動し、[ **編集** ] をクリックして QR コード認証方法のプロパティを編集します。

    [Image: ユーザーの使用可能な認証方法を編集する方法を示すスクリーンショット。]
- 標準 QR コードの有効期限を変更し、[ **保存**] をクリックします。 編集したら、[ **完了**] をクリックします。

    [Image: 有効期限を変更する方法を示すスクリーンショット。]
- 標準の QR コードを削除します。 標準 QR コードが期限切れ、侵害、または盗難に関する報告を受けた場合は、削除することができます。

    [Image: QR コードを削除する方法を示すスクリーンショット。]

    標準 QR コードを削除した後、記号の追加 (**+**) をクリックして、ユーザーの新しい標準 QR コードを追加します。 削除された QR コードはログインに対して有効ではなくなりました。

    新しい QR コードを印刷してユーザーに配布する必要があります。 ユーザーは既存の PIN を引き続き使用できます。

    [Image: 紛失または盗難にあった QR コードを置き換える方法を示すスクリーンショット。]
- PIN をリセットします。 ユーザー PIN をリセットする必要がある場合は、一時的な PIN を生成し、ユーザーに配布します。 ユーザーは、次のサインイン時に一時的な PIN を変更する必要があります。 マスクされた PIN の後にある鉛筆アイコンをクリックします。 [ **新しい PIN の生成** ] をクリックして、新しい一時 PIN を作成します。 [ **OK] を** クリックして、ユーザーが次のサインイン時に一時的な PIN を強制的に変更することを確認します。 一時 PIN をコピーし、ユーザーと共有します。

    [Image: PIN をリセットする方法を示すスクリーンショット。]
- 一時的な QR コードを追加または削除します。 一時的な QR コードを使用すると、ユーザーがバッジを機能させなかった場合に、バッジの QR コードをプロビジョニングおよびプロビジョニング解除する管理者のオーバーヘッドが軽減されます。 また、シフト後にQRコードを保持するストレスも軽減されます。 一時的な QR コードの有効期間は 1 ~ 12 時間で、すぐにまたは後でアクティブ化できます。 QRコードのプロビジョニングを解除するには、一時的なQRコードを削除するか、有効期限が切れて使用できなくなるのを待つことができます。

    [Image: 一時的な QR コードを追加する方法を示すスクリーンショット。]

    [Image: 一時的な QR コードをダウンロードする方法を示すスクリーンショット。]

#### マイ スタッフのユーザーの QR コード認証方法を編集する

- 標準 QR コードの有効期限を編集するには、[ **編集**] をクリックします。 有効期限を編集し、変更を保存します。

    [Image: マイ スタッフで QR コードを編集する方法を示すスクリーンショット。]
- 標準の QR コードを削除するには、[ **削除**] をクリックしてアクションを確認します。

    [Image: マイ スタッフで QR コードを削除する方法を示すスクリーンショット。]
- 新しい標準 QR コードを追加するには、標準 QR コードの横にある [ **新規追加** ] をクリックします。

    [Image: マイ スタッフに新しい QR コードを追加する方法を示すスクリーンショット。]

    QR コードのアクティブ化時刻と有効期限を選択し、[ **追加**] をクリックします。

    [Image: マイ スタッフで QR コードの有効期限を選択する方法を示すスクリーンショット。]

    QR コードをダウンロードまたは印刷し、[ **完了**] をクリックします。

    [Image: [マイ スタッフ] で新しく追加された QR コードを表示する方法を示すスクリーンショット。]
- 一時 QR コードを追加するには、一時 QR コードの横にある [ **新規追加** ] をクリックします。 有効期間 ( **時間)** と **アクティブ化の日付**を指定し、[ **追加**] をクリックします。

    [Image: 一時的な QR コードの有効期限を設定する方法を示すスクリーンショット。]

    QR コードをダウンロードまたは印刷し、[ **完了**] をクリックします。

    [Image: マイ スタッフで一時的な QR コードを表示する方法を示すスクリーンショット。]
- PIN をリセットするには、[ **PIN のリセット**] をクリックします。

    [Image: マイ スタッフで PIN をリセットする方法を示すスクリーンショット。]

    [ **PIN のコピー** ] をクリックして、PIN をクリップボードにコピーします。

    [Image: マイ スタッフで PIN をコピーする方法を示すスクリーンショット。]

#### Microsoft Graph API でユーザーの QR コード認証方法を編集する

この例では、バッジが失われる場合にユーザーの標準 QR コードを削除し、新しい標準 QR コードを作成する方法を示します。 ユーザーは PIN を変更する必要はありません。

標準 QR コードを削除します。

- **依頼**

    ```https
    DELETE https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod/standardQRCode`
    ```
- **応答**

    ```https
    HTTP/1.1 204 No Content
    ```

標準の QR コードを作成します。

- **依頼**

    ```https
    HTTP PATCH/users/{id | userPrincipalName}/authentication/qrCodePinMethod/standardQRCode`

    {
        "startDateTime": "2024-10-30T12:00:00Z",
        "expireDateTime": "2024-12-30T12:00:00Z"
    }
    ```
- **応答**

    ```https
    HTTP/1.1 201 Created
    Location: /beta/users/aaaaaaaa-bbbb-cccc-1111-222222222222/authentication/qrCodePinMethod/standardQRCode`
    Content-type: application/json
    
    {
        "id": "BBBBBBBB-1C1C-2D2D-3E3E-444444444444"
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": null,
         "image":
            {
      "binaryValue": "<binaryImageData>",
             "version": 1,
             "errorCorrectionLevel": "H".
             "rawContent": <binary data encoded in QR>        
      }
      }
    
    ```

標準の QR コードを取得します。

- **依頼**

    ```https
    GET https://graph.microsoft.com/beta/users/{id|UPN}/authentication/qrCodePinMethod/standardQRCode`
    ```
- **応答**

    ```https
    HTTP/1.1 200 OK
    Content-type: application/json
    
    {
        "id": "BBBBBBBB-1C1C-2D2D-3E3E-444444444444",
        "image": null,
        "expireDateTime": "2024-12-30T12:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": "2024-12-30T12:00:00Z"
    }
    
    ```

この例では、ユーザーの一時的な QR コードを作成する方法を示します。 ユーザーは既存の PIN を使用できます。 この操作は、ユーザーに対して一時的な QR コードが既に存在する場合、または **expireDateTime が startDateTime** から 12 時間以上経過している場合にエラーを返 **します**。

- **依頼**

    ```https
    HTTP PATCH/users/{id | userPrincipalName}/authentication/qrCodePinMethod/temporaryQRCode`

    {
        "startDateTime": "2024-10-30T12:00:00Z",
        "expireDateTime": "2024-10-30T22:00:00Z"
    }
    ```
- **応答**

    ```https
    HTTP/1.1 201 Created
    Location: /beta/users/aaaaaaaa-bbbb-cccc-1111-222222222222/authentication/qrCodePinMethod/temporaryQRCode`
    Content-type: application/json
    
    {
        "id": "EEEEEEEE-4F$F-5A5A-6B6B-777777777777"
        "expireDateTime": "2024-10-30T22:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": null,
         "image":
            {
      "binaryValue": "<binaryImageData>",
             "version": 1,
             "errorCorrectionLevel": "H".
             "rawContent": <binary data encoded in QR>        
      }
      }

    ```

一時的な QR コードを取得します。

- **依頼**

    ```https
    GET https://graph.microsoft.com/beta/users/{id|UPN}/authentication/qrCodePinMethod/temporaryQRCode`
    ```
- **応答**

    ```https
    HTTP/1.1 200 OK
    Content-type: application/json
    
    {
        "id": "EEEEEEEE-4F$F-5A5A-6B6B-777777777777",
        "image": null,
        "expireDateTime": "2024-10-30T22:00:00Z",
        "startDateTime": "2024-10-30T12:00:00Z"
        "createdDateTime": "2024-10-30T12:00:00Z",
        "lastUsedDateTime": "2024-10-30T20:00:00Z"
    }
    
    ```

この例では、ユーザーの一時 QR コードを削除する方法を示します。

- **依頼**

    ```https
    DELETE https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod/temporaryQRCode`
    ```
- **応答**

    ```https
    HTTP/1.1 204 No Content
    ```

この例では、QR コード認証方法で PIN をリセットする方法を示します。

- **依頼**

    ```https
    PATCH https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod/pin`
    ```
- **応答**

    ```https
    {
      "code": <PIN>,
      "forceChangePinNextSignIn": true,
      "createdDateTime": "2024-10-30T12:00:00Z",
      "updatedDateTime": null
    }
    ```

この例では、QR コード認証方法の PIN をユーザーに強制的に変更させる方法を示します。

- **依頼**

    ```https
    PATCH https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod/updatePin`
    
    {
      "currentPin": "<Old PIN>",
      "newPin": "<New PIN>"
    }
    ```
- **応答**

    ```https
    HTTP/1.1 204 No Content
    ```

### ユーザーの QR コード認証方法を削除する

Microsoft Entra 管理センター、マイ スタッフ、または Microsoft Graph API を使用して、ユーザーの QR コード認証方法を削除できます。

#### Microsoft Entra 管理センターでユーザーの QR コード認証方法を削除する

ユーザーの QR コード認証方法が削除された場合、その認証方法を使用してサインインできなくなります。

1. 少なくとも[認証管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)にサインインします。
2. [ **ユーザー**] に移動し、ユーザーを選択して、[ **認証方法**] をクリックします。
3. [ **使用可能な認証方法**] で、QR コードの右側にある省略記号をクリックし、[ **削除**] をクリックします。

    [Image: Microsoft Entra 管理センターでユーザーの QR コード認証方法を削除する方法を示すスクリーンショット。]

#### マイ スタッフのユーザーの QR コード認証方法を削除する

1. QR コード認証方法自体を削除するには、[ **QR コードメソッドの削除**] をクリックします。

    [Image: マイ スタッフの QR コード認証方法を削除する方法を示すスクリーンショット。]
2. [ **削除** ] をクリックしてアクションを確定します。

    [Image: マイ スタッフの QR コード認証方法の削除を確認する方法を示すスクリーンショット。]

#### Microsoft Graph API でユーザーの QR コード認証方法を削除する

この例では、ユーザーの標準 QR コードを削除する方法を示します。

- **依頼**

    ```https
    DELETE https://graph.microsoft.com/beta/users/flokreg@contoso.com/authentication/qrCodePinMethod/standardQRCode`
    ```
- **応答**

    ```https
    HTTP/1.1 204 No Content
    ```

### QR コードを使用して Microsoft Teams または Managed Home Screen (MHS) にサインインする

Microsoft Teamsおよび Managed Home Screen (MHS) には、最適化された QR コード サインイン エクスペリエンスがあります。 認証ポリシー管理者は、モバイル デバイスの QR コード認証方法を有効にするために、Intune または別のモバイル デバイス管理 (MDM) ソリューションを構成する必要があります。

#### Teams または MHS で QR コードによるサインインを有効にする

Intune で構成する場合は、QR コード認証を追加するすべてのデバイスに必要なアプリとして Microsoft Authenticator を割り当てます。

| プラットホーム | MDM アプリ構成キー | 価値 | 設定の場所 |
| --- | --- | --- | --- |
| iOS | 推奨認証構成 | qrpin | シングル サインオン (SSO) 拡張機能を構成するデバイス管理プロファイル |
| Android | 推奨認証構成 | qrpin | Microsoft Authenticator |

注

MHS は Android デバイスでのみ使用できます。

#### QR コード認証 Teams のサインイン エクスペリエンス

ユーザーは [Teams をダウンロード](https://aka.ms/teamsmobiledownload)する必要があります。 次の表に、モバイル オペレーティング システムの Teams の最小バージョンを示します。 Teams のバージョンの詳細については、「 [新しいアプリとクラシック Microsoft Teams アプリのバージョン更新履歴](https://learn.microsoft.com/ja-jp/officeupdates/teams-app-versioning)」を参照してください。

| モバイル OS | リリース日 | Teams のバージョン |
| --- | --- | --- |
| iOS と iPadOS | 2024 年 7 月 21 日 | 6.13.1 (1.0.0.77.2024132501) |
| Android | 2024 年 8 月 8 日 | 1416/1.0.0.2024143204 (2024143204) |

ユーザーは次の手順に従って、Teams で QR コードでサインインできます。

1. [Microsoft Teamsで **QR コードをスキャン** する] をクリックします。
2. QR コードをスキャンします。 カメラのアクセス許可を求められた場合は、同意します。
3. PIN を入力します。
4. これで、アプリにサインインしました。

    [Image: PIN を入力する方法を示すスクリーンショット。]
5. 一時的な PIN でサインインする場合は、変更する必要があります。

    [Image: PIN を変更する方法を示すスクリーンショット。]

### QR コード認証の Web サインイン エクスペリエンス (login.microsoftonline.com)

1. [**その他のサインイン オプション**] をクリック&gt;**組織にサインイン**&gt;**QR コードでサインイン**します。
2. カメラを許可されるとき&gt; QR コードをスキャンし&gt;、PIN を入力して&gt;、正常にサインインします。

    [Image: Web サインイン エクスペリエンスを示すスクリーンショット。]

### 条件付きアクセス ポリシーを使用して QR コード認証を使用してセキュリティを追加する

QR コード認証方法を、現場担当者、準拠デバイス、共有デバイスのみに制限します。 このセクションでは、QR コード認証方法を現場担当者と共有デバイスのみに制限するポリシーを作成する方法について説明します。

#### QR コード認証を現場担当者に制限する

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**&gt;**QR コード**&gt;**Enable と target** を参照します。
3. [**ターゲットの追加]** をクリック&gt;次のスクリーンショットの現場担当者など、**現場担当者**のみを含むグループを選択します。 このグループの選択により、QR コード認証方法の有効化は、現場担当者グループに追加された **現場担当者** のみに制限されます。

    [Image: QR コード設定にグループを追加する方法を示す Microsoft Entra 管理センターを示すスクリーンショット。]

#### QR コード認証を共有デバイスに制限する

1. [条件付きアクセス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. [ **条件付きアクセス**&gt;**認証の強度**&gt;**新しい認証強度**] をクリックします。

    [Image: 新しい認証強度を作成する方法を示すスクリーンショット。]
3. カスタム認証強度条件付きアクセス ポリシーを作成します。 認証 **QR コード**を選択します。
4. 共有デバイスを Intune または別の MDM ソリューションのポリシーに準拠しているとマークする必要がある条件付きアクセス ポリシーを作成します。 このポリシーにより、現場担当者は、QR コードでサインインした準拠している共有デバイスから特定のリソースにのみアクセスできるようになります。

    1. [**[ユーザーまたはワークロード ID]**&gt;**[含める]**&gt;**[ユーザーとグループ]**を選択し、**[最前線のワーカー]**の現場担当者グループを選択します。
    2. [ **ターゲット リソース**&gt;**Include**&gt; 現場担当者がアクセスできる特定のリソースを選択します。
    3. [ **条件**] で、[ **デバイスのフィルター]** をクリックし、[ **構成] を** **[はい**] に設定します。
    4. [ **ポリシーからフィルター処理されたデバイスを含める**] をクリックします。
    5. **[プロパティ**] で[**ProfileType]\(プロファイルの種類\**) を選択します。
    6. **演算子**で**等しい**を選択します。
    7. **値**で**共有**を選択します。

        [Image: 認証強度のためにポリシーからフィルター処理されたデバイスを含める方法を示すスクリーンショット。]
    8. **[アクセス制御]**&gt;**[許可]**&gt; で、**[デバイスは準拠としてマーク済みである必要があります]** を選択してから、**[選択]** をクリックします。
    9. [ **作成**] をクリックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-sms-supported-apps"} -->
## Microsoft Entra ID の SMS ベースの認証に対するアプリのサポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-sms-supported-apps
- Summary: ユーザーが SMS を使用して Microsoft Entra ID にサインインするためにサポートされているアプリについて説明します

Microsoft ID プラットフォーム (Microsoft Entra ID) と統合された Microsoft アプリでは、SMS ベースの認証を利用できます。 この記事では、SMS ベースの認証をサポートする Web アプリとモバイル アプリの一覧を示します。

### フィッシングに強い最新の認証に移行する

Important

Microsoft では、セキュリティを強化するために、フィッシングに強い認証方法を推奨しています。 ユーザーを次のいずれかの方法に移行することを検討してください。

- [パスキー (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)
- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-overview)
- [証明書ベースの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication)

Microsoft ID プラットフォーム (Microsoft Entra ID) と統合された Microsoft アプリでは、SMS ベースの認証を利用できます。 この表は、SMS ベースの認証がサポートされている Web およびモバイル アプリの一部を示しています。 アプリを追加または検証したい場合は、[お問い合わせください](https://feedback.azure.com/d365community/forum/22920db1-ad25-ec11-b6e6-000d3a4f0789)。

| アプリ | Web/ブラウザー アプリ | ネイティブ モバイル アプリ |
| --- | --- | --- |
| Office 365 - Microsoft Online Services\* | ● |  |
| Microsoft One Note | ● |  |
| Microsoft Teams | ● | ● |
| 会社のポータル サイト | ● | ● |
| マイ アプリ ポータル | ● | 使用できません |
| Microsoft Forms | ● | 使用できません |
| Microsoft Edge | ● |  |
| Microsoft Power BI | ● |  |
| Microsoft Stream | ● |  |
| マイクロソフト パワー アプリ | ● |  |
| Microsoft Azure | ● | ● |
| Azure Virtual Desktop | ● |  |

 \* *Word や Excel などの Office アプリケーションでは、SMS サインインは Web で直接アクセスした場合は利用できませんが、[Office 365 Web アプリ](https://www.office.com)*を使用してアクセスした場合は利用できます。

上記の Microsoft アプリでは、SMS サインインがサポートされています。これは、ユーザーが電話番号と SMS コードを入力できる、Microsoft ID ログイン (`https://login.microsoftonline.com/`) が使用されるためです。

### サポートされていない Microsoft アプリ

Web で直接アクセスされる Microsoft 365 デスクトップ (Windows または Mac) アプリと Microsoft 365 Web アプリ (MS One Note を除く) では SMS サインインはサポートされません。 これらのアプリでは、サインインにパスワードを必要とする Microsoft Office ログイン (`https://office.live.com/start/*`) が使用されます。 同様の理由で、Microsoft Office モバイル アプリ (Microsoft Teams、会社のポータル サイト、Microsoft Azure を除く) では SMS サインインはサポートされません。

| サポートされていない Microsoft アプリ | 例 |
| --- | --- |
| ネイティブのデスクトップ Microsoft アプリ | Microsoft Teams、Microsoft 365 アプリ、Word、Excel など。 |
| ネイティブのモバイル Microsoft アプリ (Microsoft Teams、会社のポータル サイト、Microsoft Azure を除く) | Outlook、Edge、Power BI、Stream、SharePoint、Power Apps、Word など。 |
| Microsoft 365 Web アプリ (Web で直接アクセス) | [Outlook](https://outlook.live.com/owa/)、[Word](https://office.live.com/start/Word.aspx)、[Excel](https://office.live.com/start/Excel.aspx)、[PowerPoint](https://office.live.com/start/PowerPoint.aspx) |

### Microsoft 以外のアプリのサポート

Microsoft 以外のアプリを SMS サインイン機能と互換性のあるものにするには:

- Microsoft 以外の Web アプリをMicrosoft Entra ID と統合し、Microsoft Entra 認証を使用します。 Security Assertion Markup Language ([SAML](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-sso)) または OpenID Connect ([OIDC](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-oidc-sso)) を使用して、Microsoft Entra SSO と統合します。
- Microsoft Entra アプリケーション プロキシ を使用して、Microsoft 以外のオンプレミス アプリ Microsoft Entra ID と統合する
- Microsoft 以外のクライアント アプリと、認証用の [Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)を統合します
    - [サンプルの iOS アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios)
    - [サンプルの Android アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-android)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-track-linkable-identifiers"} -->
## Microsoft Entraでリンク可能な識別子を使用して ID アクティビティを追跡および調査する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-track-linkable-identifiers
- Summary: Microsoft Entraのセッション ID や一意のトークン識別子などのリンク可能な識別子が、ID 関連のアクティビティの追跡と調査に役立ち、セキュリティと透明性を強化する方法について説明します。

Microsoftは、アクティビティを 1 つのルート認証イベントに関連付けるために、すべてのアクセス トークンに特定の識別子を埋め込みます。 これらのリンク可能な識別子は、脅威ハンターやセキュリティ アナリストが ID ベースの攻撃の調査と軽減を行うのをサポートするために、顧客向けのログに表示されます。 これらの識別子を使用することで、セキュリティの専門家は、セッションとトークン全体の悪意のあるアクティビティをより効果的にトレース、分析、および対応できるため、環境の透明性とセキュリティの両方が強化されます。

### リンク可能な識別子の種類

高度な ID 調査と脅威ハンティングのシナリオをサポートするために使用されるリンク可能な識別子には、セッション ID ベースの識別子と一意のトークン識別子の 2 種類があります。

#### セッション ID ベースの識別子

セッション ID (SID ベースの識別子) に基づく識別子を使用すると、 [アクセス トークン (AT)](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)、 [更新トークン (RT)](https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens)、1 つのルート認証イベントから発行されたセッション Cookie など、すべての認証成果物の関連付けが可能になります。 この識別子は、セッション全体のアクティビティを追跡する場合に特に便利です。

SID ベースの一般的な調査シナリオは次のとおりです。

- **サービス間でアクティビティを関連付ける**: Microsoft Entraサインイン ログからセッション ID で開始します。 Exchange Online監査ログやMicrosoft Graphアクティビティ ログなどのワークロード ログと結合します。 その後、同じセッション ID を共有するアクセス トークンによって実行されるすべてのアクションを識別できます。
- **ユーザーまたはデバイスでフィルター処理**する: UserId または DeviceId を使用して結果を絞り込むか、特定のセッション期間内に発行されたトークンをフィルター処理します。
- **セッションの列挙**: 特定のユーザー (UserId) またはデバイス (DeviceId) に対してアクティブなセッションの数を決定します。
- **認証成果物間のリンク**: SID 要求は対話型認証中に生成され、プライマリ更新トークン (PRT)、更新トークン、またはセッション Cookie に含まれます。 これらのソースから発行されたすべてのアクセス トークンは同じ SID を継承し、認証成果物間で一貫したリンケージを有効にします。

#### 一意のトークン識別子

一意トークン識別子 (UTI) は、すべての Microsoft Entra [access トークン (AT)](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) または [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)に埋め込まれたグローバル一意識別子 (GUID) です。 各トークンまたは要求を一意に識別し、きめ細かい追跡可能性を提供します。

一般的な UTI ベースの調査シナリオは、 **トークン レベルのアクティビティ トレース**です。 Microsoft Entraサインイン ログから UTI を開始し、Exchange Online監査ログやMicrosoft Graphアクティビティ ログなどのワークロード ログと関連付けて、特定のアクセス トークンによって実行されたすべてのアクションをトレースします。

UTI は、すべてのアクセス トークンとセッションに対して一意であるため、調査中に疑わしいトークンや侵害されたトークンを特定するのに最適です。

### リンク可能な識別子の要求

次の表では、Entra トークン内のすべてのリンク可能な識別子の要求について説明します。

| **要求** | **形式** | **説明** |
| --- | --- | --- |
| oid | 文字列、GUID | 要求元の不変識別子。これは、ユーザーやサービス プリンシパルの検証済み ID です。 この ID によって、複数のアプリケーションで要求元が一意に識別されます。 |
| tid | 文字列、GUID | ユーザーがサインインしているテナントを表します。 |
| sid | 文字列、GUID | セッション全体の一意の識別子を表し、ユーザーが対話型認証を行うときに生成されます。 この ID は、1 つのルート認証から発行されたすべての認証成果物をリンクするのに役立ちます。 |
| deviceid | 文字列、GUID | ユーザーがアプリケーションを操作しているデバイスの一意の識別子を表します。 |
| uti | 糸 | トークン識別子要求を表します。 この ID は、トークンごとに一意な識別子であり、大文字と小文字の区別があります。 |
| イアット | int、Unix タイムスタンプ | このトークンの認証がいつ行われたのかを指定します。 |

### リンク可能な識別子のログ可用性

現在、1 つ以上のリンク可能な識別子は、次のログ ソースに記録されます。

- Microsoft Entra サインイン ログ
- Microsoft Entra 監査ログ
- Microsoft Exchange Online の監査ログ
- Microsoft Graph のアクティビティ ログ
- Microsoft Office SharePoint Online の監査ログ
- Microsoft Teamsの監査ログ

これらのログを使用すると、セキュリティ アナリストは、サービス間で認証イベントとトークンの使用状況を関連付け、ID 関連の脅威に対する包括的な調査をサポートできます。

### Microsoft Entra サインイン ログのリンク可能な識別子

すべてのサインイン ログ エントリには、リンク可能な識別子要求があります。 次の表は、リンク可能な識別子要求と Entra サインイン ログ属性の間のマッピングを示しています。

| **要求** | **Entra サインインログの属性名** |
| --- | --- |
| oid | ユーザーID |
| tid | リソース テナント ID |
| sid | セッション ID |
| deviceid | デバイス識別子 |
| uti | 一意のトークン識別子 |
| イアット | 日付 |

Microsoft Entra 管理センターからサインイン ログを表示するには:

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com/) に [Reports Reader](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader) としてサインインしてください。
2. **Microsoft Entra ID**&gt;**監視と正常性**&gt;**サインインログ** に移動します。
3. 特定のログ エントリを確認するには、時間または特定のユーザーによってフィルター処理します。
4. サインイン ログ エントリを選択します。
5. **基本情報には** 、ユーザー ID、リソース テナント ID、セッション ID、一意のトークン識別子、および日付が表示されます。 **デバイス** には、登録済みデバイスとドメイン参加済みデバイスのデバイス ID が表示されます。

[Image: Microsoft Entra 管理センターのサインイン ログエントリのスクリーンショット。]

[Image: リンク可能な識別子を含むサインイン ログ エントリのスクリーンショット。]

サインイン ログMicrosoft Entraユーザー ID 属性から開始し、ワークロード監査ログを検索して、特定のアクセス トークンを使用してすべてのアクティビティを追跡します。 同様に、セッション ID 属性を使用してワークロード監査ログを検索し、セッション内のすべてのアクティビティを追跡します。

### Microsoft Entra監査ログのリンク可能な識別子

[Microsoft Entra監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)は、テナントの管理操作とディレクトリ操作を可視化します。 これらのログは、ユーザーとグループの管理、アプリケーションとサービス プリンシパルの変更、ロールの割り当て、ポリシーの更新、デバイス ライフサイクル イベントなどのアクティビティをキャプチャします。

サポートされている監査イベントの場合、ログにはディレクトリ ユーザー セッション識別子 (DUSI) が含まれます。 DUSI を使用すると、セキュリティ アナリストは管理操作を、操作の開始元の認証済みユーザー セッションと関連付けることができます。

#### DUSI を使用した調査シナリオ

管理アクティビティを含むシナリオでは、次のことができます。

- まず、Microsoft Entra のサインイン ログ内の DUSI から始めます。
- この識別子を使用して、Microsoft Entra 監査ログで同じ認証済みセッションに属するイベントを見つけます。
- サインイン アクティビティを後続の管理操作と関連付けます。
- 特定の認証済みセッション中に実行された構成変更をトレースします。
- 疑わしいアカウントまたは侵害されたアカウントに関連付けられている特権操作を調査します。

この相関関係により、認証から後続の管理アクションまでの監査証跡が確立されます。

#### リンク可能な識別子のマッピング

次の表は、リンク可能な識別子クレームを Microsoft Entra 監査ログ内の属性名にマッピングしています。

| **要求** | **Microsoft Entra の監査ログ属性名** | **説明** |
| --- | --- | --- |
| oid | オブジェクト ID | 操作を開始したユーザーまたはサービス プリンシパルの不変識別子。 |
| tid | テナント ID | 操作が記録されたテナントの識別子。 |
| sid | セッション ID | 操作を認証済みユーザー セッションにリンクする識別子。 |
| deviceid | デバイス識別子 | セッションに関連付けられているデバイスの識別子 (使用可能な場合)。 |
| uti | 一意のトークン識別子 | 操作に関連付けられたトークンまたはリクエストの、大文字と小文字を区別する一意の識別子。 |
| イアット | 発行日時 | 操作に関連付けられたトークンが発行された日時。 |

#### サインイン アクティビティと監査ログの関連付け

同じ DUSI 値を使用して、Microsoft Entra サインイン ログと Microsoft Entra 監査ログを関連付けます:

1. Microsoft Entra のサインイン ログで不審なサインインを特定します。
2. 関連付けられている DUSI 値をキャプチャします。
3. Microsoft Entra の監査ログで同じ DUSI 値を検索します。
4. 認証されたセッションに関連付けられている管理操作とディレクトリ操作を確認します。

この方法は、サインインによってユーザー、グループ、アプリケーション、デバイス、ポリシー、またはロールの割り当てが変更されたかどうかを判断するのに役立ちます。

[Image: セッション ID と合成の例の値を示すMicrosoft Entra監査ログの詳細のスクリーンショット。]

#### 例: 侵害されたセッションからの管理アクティビティを調査する

疑わしいサインイン後に管理者アカウントが侵害された疑いがあるとします。 Microsoft Entra のサインイン ログから取得した DUSI を使用すると、次のことができます:

- セッションに関連付けられている Microsoft Entra の監査ログ イベントを識別します。
- ロールの割り当ての変更を確認します。
- 条件付きアクセス ポリシーの更新を調査します。
- アプリケーションとサービス プリンシパルの変更を調べます。
- セッションの全体的な影響を判断します。

サインインログと監査ログMicrosoft Entra全体で DUSI を使用すると、セキュリティ チームは、元の認証済みセッションに管理アクティビティをトレースするのに役立ちます。

注

DUSI は、調査と相関関係のシナリオを対象としています。 セッション識別子は、監査イベントに認証済みのユーザー セッション コンテキストが含まれている場合にのみ使用できます。 一部のサービス生成イベント、バックグラウンド イベント、またはサポートされていない監査イベントには、DUSI 値が含まれていない場合があります。

### Microsoft Exchange Online ログ内のリンク可能な識別子

Exchange Online監査ログは、重要なユーザー アクティビティを可視化し、詳細な監査イベントをキャプチャすることで詳細な調査をサポートします。 これらのログには、Microsoft Entra トークンから引き継がれたリンク可能な識別子が含まれており、認証成果物とワークロード間の相関関係が有効になります。

#### サポートされている調査シナリオ

メールボックスの更新、アイテムの移動、削除などのシナリオでは、次のことができます。

- セッション ID (SID) や一意トークン識別子 (UTI) など、Microsoft Entraサインイン ログからのリンク可能な識別子から始めます。
- これらの識別子を使用して、Microsoft Purview 監査 (Standard) ログまたは監査 (Premium) ログを検索します。
- 特定のセッション中または特定のトークンによってメールボックス アイテムに対して実行されたすべてのユーザー アクションを追跡します。

このアプローチにより、セキュリティ アナリストはサービス全体のアクティビティを追跡し、誤用や侵害の可能性を特定できます。

監査ログExchange Online検索に関する詳細なガイダンスについては、「[監査ログの検索](https://learn.microsoft.com/ja-jp/purview/audit-search)を参照してください。

次の表は、リンク可能な識別子クレームとExchange Onlineの監査ログ属性とのマッピングを示しています。

| **要求** | **Exchange Online監査ログ属性名** |
| --- | --- |
| oid | TokenObjectId |
| tid | TokenTenantId |
| sid | アプリ アクセス コンテキスト オブジェクト内の SessionID/AADSessionId |
| deviceid | DeviceId (登録済み/ドメイン参加済みデバイスでのみ使用可能) |
| uti | アプリ アクセス コンテキスト オブジェクト内の UniqueTokenId |
| イアット | アプリ アクセス コンテキスト オブジェクト内の IssuedAtTime |

#### Microsoft Purview ポータルを使用してExchange Onlineログを表示する

1. [Microsoft Purview ポータル](https://purview.microsoft.com/) に移動します。
2. 特定の期間とレコードの種類がExchangeで始まるログを検索します。

    Microsoft Purview ポータルでExchange workloadを含むログの検索を示すスクリーンショット
3. 特定のユーザーまたは Microsoft Entra のサインインログからの UTI 値に基づいてフィルター処理できます。 `SessionId`を使用して、セッション内のすべてのアクティビティ ログをフィルター処理できます。
4. 結果には、リンク可能なすべての識別子が表示されます。

    [Image: リンク可能な識別子を持つログ項目を示すMicrosoft Purview ポータルのスクリーンショット。]

    [Image: 詳細なログ項目を示すMicrosoft Purview ポータルのスクリーンショット.]
5. 監査ログをエクスポートし、特定の `SessionId` または `UniqueTokenId` を調べ、Exchange Onlineのすべてのアクティビティについて調査します。

#### PowerShell コマンドレットを使用してExchange Onlineログを表示する

1. PowerShell を管理者として実行します。
2. ExchangeOnlineManagement モジュールがインストールされていない場合は、次を実行します。

    ```powershell
    Install-Module -Name ExchangeOnlineManagement
    ```
3. Exchange Onlineに接続します。

    ```powershell
    Connect-ExchangeOnline -UserPrincipalName <user@4jkvzv.onmicrosoft.com>
    ```
4. いくつかのメールボックス コマンドを実行します。

    ```powershell
    Set-Mailbox user@4jkvzv.onmicrosoft.com -MaxSendSize 97MB
    ```

    ```powershell
    Set-Mailbox user@4jkvzv.onmicrosoft.com -MaxSendSize 98MB
    ```

    ```powershell
    Set-Mailbox user@4jkvzv.onmicrosoft.com -MaxSendSize 99MB
    ```
5. 統合監査ログを検索します。

    ```powershell
    Search-UnifiedAuditLog -StartDate 01/06/2025 -EndDate 01/08/2025 -RecordType ExchangeItem, ExchangeAdmin, ExchangeAggregatedOperation, ExchangeItemAggregated, ExchangeItemGroup, ExchangeSearch
    ```
6. 結果には、リンク可能なすべての識別子が含まれます。

注

リンク可能な識別子は、一部の集計ログ エントリまたはバックグラウンド プロセスから生成されたログのExchange Online監査ログでは使用できません。

詳細については、「[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/exchange-online-powershell)」を参照してください。

### Microsoft Graph アクティビティ ログのリンク可能な識別子

Microsoft Graphアクティビティ ログは、テナントのMicrosoft Graph サービスによって受信および処理されたすべての HTTP 要求の監査証跡を提供します。 これらのログはLog Analytics ワークスペースに格納されるため、高度な分析と調査が可能になります。

Microsoft Graphのアクティビティ ログをLog Analytics ワークスペースに送信するように構成した場合は、[Kusto クエリ言語](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/)を使用してクエリを実行できます。 これにより、Microsoft 365 サービス全体のユーザーとアプリケーションの動作に関する詳細な調査を実行できます。

#### リンク可能な識別子を使用した調査シナリオ

Microsoft Graphアクティビティに関連するシナリオでは、次のことができます。

- SID や UTI など、Microsoft Entraサインイン ログからのリンク可能な識別子から始めます。
- これらの識別子を使用すると、Microsoft Graph のアクティビティ ログを通してユーザーのアクションを関連付けて追跡できます。
- 特定のトークンまたはセッションによってメールボックス アイテムまたはその他のリソースに対して実行されたすべての操作を追跡します。詳細については、「[Microsoft Graph アクティビティ ログ](https://learn.microsoft.com/ja-jp/graph/microsoft-graph-activity-logs-overview)を参照してください。

次の表は、リンク可能な識別子要求とMicrosoft Graphアクティビティ ログ属性の間のマッピングを示しています。

| **要求** | Microsoft Graph アクティビティ ログの**属性名** |
| --- | --- |
| oid | UserId |
| tid | テナント識別子 |
| sid | SessionId (セッションID) |
| deviceid | DeviceId (登録済みデバイスとドメイン参加済みデバイスでのみ使用可能) |
| uti | SignInActivityId |
| イアット | TokenIssuedAt |

#### KQL を使用してサインイン ログとMicrosoft Graphアクティビティ ログを結合する

Kusto クエリ言語 (KQL) を使用して、Microsoft Entra サインイン ログと Microsoft Graph アクティビティ ログを結合し、高度な調査シナリオを実行することができます。

**リンク可能な識別子によるフィルター処理**

- uti でフィルター処理: uti 属性を使用して、特定のアクセス トークンに関連付けられているすべてのアクティビティを分析します。 これは、サービス間で 1 つのトークンの動作をトレースする場合に便利です。
- sid でフィルター処理 (セッション ID): sid クレームを使用して、ルート対話型認証から発生したリフレッシュトークンにより発行されたアクセス トークンが実行するすべてのアクティビティを分析します。 これにより、セッションのライフサイクル全体をトレースできます。
- 追加のフィルター処理: UserId、DeviceId、時間ベースのフィルターなどの属性を使用してクエリをさらに絞り込んで、調査の範囲を絞り込むことができます。

これらの機能により、セキュリティ アナリストは認証イベントをワークロード アクティビティと関連付け、ID 関連の脅威に対する可視性と対応が向上します。

```kql
MicrosoftGraphActivityLogs
| where TimeGenerated > ago(4d) and UserId == '00aa00aa-bb11-cc22-dd33-44ee44ee44ee'
| join kind=leftouter (union
SigninLogs,
AADNonInteractiveUserSignInLogs,
AADServicePrincipalSignInLogs,
AADManagedIdentitySignInLogs,
ADFSSignInLogs
| where TimeGenerated > ago(4d))
on $left.SignInActivityId == $right.UniqueTokenIdentifier
```

[Image: 結合されたログを示す KQL クエリ結果のスクリーンショット。]

Log Analytics ワークスペースのクエリの詳細については、「Log Analyticsを参照してください。

### シナリオ例: Exchange OnlineとMicrosoft Graph全体でユーザー アクティビティをトレースする

この例では、リンク可能な識別子と監査ログを使用して、Microsoft 365 サービス全体でユーザーのアクションをトレースする方法を示します。

**シナリオの概要**

ユーザーは、次の一連のアクションを実行します。

1. Office.com にサインインします。ユーザーは対話型認証を開始し、ルート トークンを生成します。 このトークンには、後続のトークンに伝達されるセッション ID (SID) や一意トークン識別子 (UTI) などのリンク可能な識別子が含まれます。
2. ユーザーはMicrosoft Graph APIを使用して、組織のデータを取得または変更します。 各要求はMicrosoft Graphアクティビティ ログに記録され、関連付けられた SID と UTI によって元のサインイン イベントとの関連付けが有効になります。
3. Exchange Online (Outlook) を使用します。ユーザーはExchange Online経由でOutlookを開き、メールの読み取り、移動、削除などのメールボックス操作を実行します。 これらのアクションは、同じリンク可能な識別子も含まれるExchange Online監査ログにキャプチャされます。

SID を使用すると、アナリストは、同じセッションから発生したサービス全体のすべてのアクティビティを追跡できます。 または、UTI を使用して、特定のアクセス トークンに関連付けられているアクションを特定することもできます。

1. サインイン ログで対話型ログイン ログ行を見つけて、 `SessionId`をキャプチャします。

    [Image: セッション ID を持つ対話型サインイン ログ行のスクリーンショット。]
2. `SessionId`でフィルターを追加します。 対話型サインインまたは非対話型サインインの `SessionId` を取得できます。

    **対話型サインイン:**

    [Image: セッション ID でフィルター処理された対話型サインインのスクリーンショット。]

    **非対話型サインイン:**

    [Image: セッション ID でフィルター処理された非対話型サインインのスクリーンショット。]
3. この特定のセッション内でユーザーがMicrosoft Graphワークロードで行ったすべてのアクティビティを取得するには、Microsoft Entra管理センターのLog Analyticsに移動し、Microsoft EntraのサインインログとMicrosoft Graphのアクティビティログを結合するクエリを実行します。 次のクエリは、 `UserId` と `SessionId`によってフィルター処理されます。

    [Image: ユーザー ID とセッション ID でフィルター処理されたMicrosoft Graphアクティビティのスクリーンショット。]

    特定の要求によるアクセスの詳細については、 `SignInActivityId` (uti 要求) 属性でさらにフィルター処理を行うことができます。
4. Exchange Onlineアクティビティを取得するには、Microsoft Purview ポータルを開き、ユーザーまたはレコードの種類で検索します。

    [Image: ユーザーまたはレコードの種類による検索を示すMicrosoft Purview ポータルのスクリーンショット.]
5. データをエクスポートします。

    Microsoft Purview ポータルでのデータエクスポートのスクリーンショット
6. ログ エントリには、リンク可能なすべての識別子があります。 各一意のアクティビティを `UniqueTokenId` して検索し、セッション内のすべてのアクティビティを `AADSessionId` して検索できます。

    [Image: リンク可能な識別子を含むログ行のスクリーンショット。]

### Microsoft Office SharePoint Online監査ログのリンク可能な識別子

Microsoft Office SharePoint Online監査ログは、テナントの SharePoint Online サービスによって処理されたすべての要求の包括的な監査証跡を提供します。 これらのログは、ファイルやフォルダーの作成、更新、削除、リストの変更などの操作を含む、さまざまなユーザー アクティビティをキャプチャします。 SharePoint Online 監査ログの詳細な概要については、「[SharePoint オンライン監査ログ](https://learn.microsoft.com/ja-jp/purview/audit-log-sharing?tabs=microsoft-purview-portal)を参照してください。

**リンク可能な識別子を使用した調査シナリオ**

SharePoint Online アクティビティに関連するシナリオでは、次のことができます。

- SID や UTI など、Microsoft Entraサインイン ログからのリンク可能な識別子から始めます。
- これらの識別子を使用して、Microsoft Purview 監査 (Standard) ログまたは監査 (Premium) ログを検索します。
- 特定のセッション中または特定のトークンによってSharePoint Online 内で実行されたすべてのユーザー アクションを追跡します。

このアプローチにより、セキュリティ アナリストは認証イベントを SharePoint アクティビティと関連付け、潜在的な脅威に対する効果的な調査と対応をサポートできます。

SharePointオンライン監査ログの検索に関するガイダンスについては、「[監査ログを検索する |Microsoft Learn](https://learn.microsoft.com/ja-jp/purview/audit-search)。

次の表は、リンク可能な識別子要求とMicrosoft Office SharePoint Online監査ログ属性の間のマッピングを示しています。

| **要求** | **Microsoft Office SharePoint Online 監査ログ属性名** |
| --- | --- |
| oid | UserObjectId |
| tid | 組織ID |
| sid | アプリ アクセス コンテキスト オブジェクト内の AADSessionId |
| deviceid | DeviceId (登録済み/ドメイン参加済みデバイスでのみ使用可能) |
| uti | アプリ アクセス コンテキスト オブジェクト内の UniqueTokenId |
| イアット | アプリ アクセス コンテキスト オブジェクト内の IssuedAtTime |

#### Microsoft Purview ポータルを使用してMicrosoft Office SharePoint Online監査ログを表示する

1. [Microsoft Purview ポータル](https://purview.microsoft.com/) に移動します。
2. 特定の期間とワークロードのログをMicrosoft Office SharePoint Onlineとして検索します。

    SharePoint Onlineログを検索するMicrosoft Purviewポータルのスクリーンショット
3. レコードの種類でフィルター処理するには、サポートされているレコードの種類は、SharePoint以降の項目で見つけることができます。

    Microsoft Purview ポータルのスクリーンショットで、SharePoint Onlineでサポートされているレコードの種類を示しています。
4. 特定のユーザーまたは Microsoft Entra のサインインログからの UTI 値に基づいてフィルター処理できます。 `AADSessionId`を使用して、セッション内のすべてのアクティビティ ログをフィルター処理できます。
5. 監査検索結果には、SharePoint Online アクティビティのすべてのログ行が表示されます。

    [Image: Microsoft Purview ポータル のスクリーンショットは、SharePoint Online の監査ログの結果を示しています。]
6. 各ログ項目には、リンク可能なすべての識別子が表示されます。

    Microsoft Purview ポータル のスクリーンショットで、SharePoint Online のリンク可能な識別子を持つログアイテムを示しています。
7. 監査ログをエクスポートし、Microsoft Office SharePoint Onlineのすべてのアクティビティの特定の `AADSessionId` または `UniqueTokenId` を調査します。

### Microsoft Teams監査ログのリンク可能な識別子

Microsoft Teams監査ログには、テナントの Teams サービスによって処理されたすべての要求の詳細な記録がキャプチャされます。 監査対象のアクティビティには、チームの作成と削除、チャネルの追加と削除、チャネル設定の変更が含まれます。

監査対象の Teams アクティビティの完全な一覧については、 [監査ログの Teams アクティビティを](https://learn.microsoft.com/ja-jp/purview/audit-log-activities)参照してください。 Teams 監査ログの詳細については、「 [Teams 監査ログ」](https://learn.microsoft.com/ja-jp/purview/audit-teams-audit-log-events)を参照してください。 Teams 監査ログを検索する方法の詳細については、「 [監査ログの検索」を](https://learn.microsoft.com/ja-jp/purview/audit-search)参照してください。

#### リンク可能な識別子を使用した調査シナリオ

Teams のアクティビティを調査するには:

- SID や UTI など、Microsoft Entraサインイン ログからのリンク可能な識別子から始めます。
- これらの識別子を使用して、Microsoft Purview 監査 (Standard) ログまたは監査 (Premium) ログを検索します。
- チームやチャネルの操作など、Teams セッション間でユーザーアクションを追跡します。

次の表は、リンク可能な識別子要求と Teams 監査ログ属性の間のマッピングを示しています。

| **要求** | **Teams 監査ログ属性名** |
| --- | --- |
| oid | ユーザーキー |
| tid | 組織ID |
| sid | アプリ アクセス コンテキスト オブジェクト内の AADSessionId |
| deviceid | DeviceId (登録済み/ドメイン参加済みデバイスでのみ使用可能) |
| uti | アプリ アクセス コンテキスト オブジェクト内の UniqueTokenId |
| イアット | アプリ アクセス コンテキスト オブジェクト内の IssuedAtTime |

### Microsoft Teamsと SharePoint Online 全体のトークンの誤用を調査する

フィッシングなどのアクセス トークンが侵害され、その後悪意のあるアクターによって使用されるセキュリティ インシデントが発生した場合、テナント管理者は、脅威を封じ込め、その影響を調査するために直ちに対処する必要があります。

すべてのアクティブなユーザー セッションとトークンを取り消した後、管理者はフォレンジック調査を開始して、承認されていないアクティビティの範囲を特定できます。 具体的には、影響を受ける期間中に攻撃者が Microsoft Teams および SharePoint Online で実行したアクションを特定することが必要になる場合があります。

管理者は、Microsoft Entraサインイン ログのセッション ID (SID) や一意トークン識別子 (UTI) などのリンク可能な識別子を使用して、Microsoft Purview 監査 (Standard) ログと Audit (Premium) ログ間でアクティビティを関連付け、トレースできます。 これにより、次の情報を可視化できます。

チームやチャネルの作成、削除、構成の変更など、チーム関連のアクション。 SharePointファイル アクセス、作成、変更、削除などのオンライン操作。

1. まず、Microsoft Entraサインイン ログから始めて、トークンがフィッシングされた時間とユーザー objectId をフィルター処理して、このアクセス トークンのセッション ID を見つけます。

    [Image: Teams シナリオのリンク可能な識別子を持つログ項目を示すMicrosoft Purview ポータルのスクリーンショット。]
2. Teams と SharePoint Online 監査ログのフィルターとして使用する、SID や UTI などのMicrosoft Entraサインイン ログからリンク可能な識別子を決定します。
3. Purview ポータルで、Teams や SharePoint Online などのワークロードに対して、特定の期間内のログや特定のユーザーに対して検索を行います。

    [Image: SharePoint と Teams ワークロードのログの検索を示すMicrosoft Purview ポータルのスクリーンショット。]
4. この検索では、その期間内のすべての監査ログ エントリが返され、ユーザーとワークロードによって Teams および SharePoint Online としてフィルター処理されます。

    [Image: Microsoft Purview ポータル で、SPO および Teams のログの結果を示すスクリーンショット。]
5. 管理者は、攻撃者が Teams チャネルにユーザーを追加し、フィッシング メッセージを投稿し、SharePointからファイルを削除したことを示す完全な監査証跡を確認できます。
6. 各ログ項目を開き、リンク可能な識別子に関する詳細情報を取得できます。 次の例は、ユーザーがメッセージを投稿する方法を示しています。

    Microsoft Purview ポータル のスクリーンショットで、Teams および SPO のログ項目を示しています。
7. 次の例は、SharePoint Online からファイルをダウンロードするユーザーを示しています。

    [Image: Microsoft Purview ポータル のスクリーンショットで、Teams および SPO のログ項目を検索している様子を示します。]
8. 監査ログをエクスポートし、特定のアクティビティを対象に、特定の`SessionId`または`UniqueTokenId`を調査します。 次の図は、攻撃者が実行したすべての操作を示しています。

    [Image: エクスポートされたログの検索を示すMicrosoft Purview ポータルのスクリーンショット.]

リンク可能な識別子を使用してログ ファイルを分析することで、テナント管理者とセキュリティの専門家は、セッションとトークン全体の悪意のあるアクティビティを効果的に追跡、分析、対応できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-authentication-two-way-sms-unsupported"} -->
## 双方向 SMS がサポートされなくなりました - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-two-way-sms-unsupported
- Summary: 双方向 SMS を引き続き使用するユーザーに対して別の方法を有効にする方法について説明します。

Azure Multi-Factor Authentication Server の双方向 SMS は当初 2018 年に非推奨となり、2021 年 2 月 24 日以降はサポートされなくなりました。ただし、2021 年 8 月 2 日までサポート拡張機能を受け取った組織を除きます。 管理者は、双方向 SMS を引き続き使用するユーザーに対して別の方法を有効にする必要があります。

2020 年 12 月 8 日と 2021 年 1 月 28 日に、影響を受ける管理者に電子メール通知と Service Health 通知 (ポータル トースト) が送信されました。 アラートは、サブスクリプションに関連付けられている所有者、共同所有者、管理者、サービス管理者の RBAC ロールに送信されました。 次の手順を既に完了している場合は、アクションは必要ありません。

### 必要なアクション

1. まだ有効にしていない場合は、ユーザーのモバイル アプリを有効にします。 詳細については、「[MFA Server](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-deploy-mobileapp)を使用してモバイル アプリ認証を有効にする」を参照してください。
2. モバイル アプリをアクティブ化するために、MFA Server [ユーザー ポータル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-deploy-userportal) にアクセスするようにエンド ユーザーに通知します。 [Microsoft Authenticator アプリ](https://www.microsoft.com/en-us/account/authenticator) は、双方向 SMS よりも安全であるため、推奨される検証オプションです。 詳細については、「[認証のための電話転送から脱却するときがきました](https://techcommunity.microsoft.com/t5/azure-active-directory-identity/it-s-time-to-hang-up-on-phone-transports-for-authentication/ba-p/1751752)」を参照してください。
3. 既定の方法として、ユーザー設定を双方向テキスト メッセージからモバイル アプリに変更します。

### よくあるご質問

#### 既定の方法を双方向 SMS からモバイル アプリに変更しない場合はどうなりますか?

2021 年 2 月 24 日以降、双方向 SMS は失敗します。 ユーザーがサインインして MFA を渡そうとすると、エラーが表示されます。

#### ユーザー設定を双方向のテキスト メッセージからモバイル アプリに変更するにはどうすればよいですか?

次の手順に従って、ユーザー設定を変更する必要があります。

1. MFA サーバーで、双方向テキスト メッセージのユーザー リストをフィルター処理します。
2. すべてのユーザーを選択します。
3. [ユーザーの編集] ダイアログを開きます。
4. ユーザーをテキスト メッセージからモバイル アプリに変更します。

    エンド ユーザー の スクリーンショット

#### ユーザーは何かアクションを実行する必要がありますか? 「はい」の場合は、どうすればよいですか?

はい。 エンド ユーザーがモバイル アプリをアクティブ化するには、特定の MFA サーバー ユーザー ポータルにアクセスする必要があります (まだアクティブ化していない場合)。 手順 3 を完了すると、ユーザー ポータルにアクセスしてモバイル アプリを設定しなかったユーザーは、ユーザー ポータルにアクセスして再登録するまでサインインに失敗し始めます。

#### ユーザーがモバイル アプリをインストールできない場合はどうすればよいですか? 他にどのようなオプションがありますか?

双方向 SMS またはモバイル アプリの代替手段は、電話です。 ただし、Microsoft Authenticator アプリは推奨される検証方法です。

#### 一方向 SMS も非推奨になりますか?

いいえ。双方向 SMS は非推奨になっています。 MFA サーバーの場合、一方向 SMS はシナリオのサブセットに対して機能します。

- AD FS アダプター
- IIS 認証 (ユーザー ポータルと構成が必要)
- RADIUS (RADIUS クライアントがアクセス チャレンジをサポートし、PAP プロトコルが使用されている必要があります)

一方向の SMS の使用には制限があり、それにより、検証コードのプロンプトを必要としないモバイルアプリの方が優れた代替手段となります。 一部のシナリオで引き続き一方向 SMS を使用する場合は、これらのチェックをオンのままにしておくことができますが、**[会社の設定]** セクションの **[全般]** タブの **[ユーザーの既定のテキスト メッセージ]** は、**[双方向]** ではなく **[一方向]** に変更してください。 最後に、既定で SMS に設定されているディレクトリ同期を使用する場合は、双方向ではなく、One-Way に変更する必要があります。

#### 双方向 SMS をまだ使用しているユーザーを確認するにはどうすればよいですか?

これらのユーザーを一覧表示するには、MFA Serverを開始し、「 ユーザー 」セクションを選択し、「ユーザー一覧のフィルター 」をクリックして、「テキストメッセージ双方向」でフィルターをかけます。

#### MFA ポータルで双方向 SMS をオプションとして非表示にして、ユーザーが今後選択できないようにするにはどうすればよいですか?

MFA サーバー ユーザー ポータルで、[設定]をクリックします。テキスト メッセージをクリアして、使用できないようにすることができます。 ユーザー登録に AD FS を使用している場合は、**AD FS** セクションでも同様です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-certificate-based-authentication"} -->
## Microsoft Entra CBAを設定する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-certificate-based-authentication
- Summary: Microsoft Entra 証明書ベースの認証 (CBA) を Microsoft Entra ID で構成する方法について学びます。

組織では、Microsoft Entra証明書ベースの認証 (CBA) を使用して、ユーザー X.509 証明書を使用して、フィッシングに対する耐性、最新、パスワードレスの認証を実装できます。

この記事では、X.509 証明書を使用してテナント ユーザーの認証を許可または要求するように、Microsoft Entra テナントを設定する方法について説明します。 ユーザーは、アプリケーションとブラウザーのサインインにエンタープライズ公開キー基盤 (PKI) を使用して X.509 証明書を作成します。

Microsoft Entra CBA を設定すると、サインイン中に、ユーザーはパスワードを入力するのではなく、証明書を使用して認証するオプションを表示します。 デバイスに複数の一致する証明書がある場合、ユーザーは関連する証明書を選択し、ユーザー アカウントに対して証明書が検証されます。 検証に成功すると、ユーザーはサインインします。

この記事で説明されている手順を完了して、Office 365 Enterpriseおよび米国政府のプランのテナントに対して Microsoft Entra CBA を構成して使用します。 [PKI](https://aka.ms/securingpki) が既に構成されている必要があります。

### 前提条件

次の前提条件が満たされていることを確認します。

- 少なくとも 1 つの証明機関 (CA) と中間 CA がMicrosoft Entra IDで構成されます。
- ユーザーは、Microsoft Entra IDでのクライアント認証を目的としてテナントで構成された信頼された PKI から発行されたユーザー証明書にアクセスできます。
- 各 CA には、インターネットに接続する URL から参照できる証明書失効リスト (CRL) があります。 信頼された CA に CRL が構成されていない場合、Microsoft Entra IDは CRL チェックを実行せず、ユーザー証明書の失効は機能せず、認証はブロックされません。

### 考慮事項

- PKI がセキュリティで保護されており、簡単に侵害できないことを確認します。 侵害が発生した場合、攻撃者はクライアント証明書を作成して署名し、テナント内のすべてのユーザー (オンプレミスから同期されたユーザーを含む) を侵害することができます。 強力なキー保護戦略やその他の物理的および論理的な制御により、外部の攻撃者や内部関係者の脅威によって PKI の整合性が損なわれないように、多層防御を実現できます。 詳細については、[PKI の保護](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786443%28v=ws.11%29)に関する記事をご覧ください。
- アルゴリズム、キーの長さ、データ保護の選択など、Microsoft暗号化のベスト プラクティスについては、[Microsoftの推奨事項](https://learn.microsoft.com/ja-jp/security/sdl/cryptographic-recommendations#security-protocol-algorithm-and-key-length-recommendations)を参照してください。 推奨されるアルゴリズムの 1 つ、推奨されるキーの長さ、および NIST で承認された曲線を必ず使用してください。
- 継続的なセキュリティ強化の一環として、AzureとMicrosoft 365エンドポイントは TLS 1.3 のサポートを追加しました。 このプロセスは、AzureとMicrosoft 365全体で何千ものサービス エンドポイントをカバーするために数か月かかると予想されます。 Microsoft Entra CBA で使用される Microsoft Entra エンドポイントは、`*.certauth.login.microsoftonline.com` および `*.certauth.login.microsoftonline.us` の更新プログラムに含まれています。

    TLS 1.3 は、インターネットで最も一般的にデプロイされるセキュリティ プロトコルの最新バージョンです。 TLS 1.3 は、データを暗号化して、2 つのエンドポイント間のセキュリティで保護された通信チャネルを提供します。 古い暗号アルゴリズムを排除し、以前のバージョンよりもセキュリティを強化し、できるだけ多くのハンドシェイクを暗号化します。 アプリケーションとサービスで TLS 1.3 のテストを開始することを強くお勧めします。
- PKI を評価するときは、証明書の発行ポリシーと適用を確認することが重要です。 前述のように、CA をMicrosoft Entra構成に追加すると、それらの CA によって発行された証明書は、Microsoft Entra IDで任意のユーザーを認証できます。

    CA が証明書の発行を許可される方法とタイミング、およびそれらが再利用可能な識別子を実装する方法を考慮することが重要です。 管理者は、特定の証明書を使用してユーザーを認証できるようにする必要がありますが、特定の証明書のみがユーザーを認証できるより高いレベルの保証を実現するには、アフィニティの高いバインドのみを使用する必要があります。 詳細については、「 [高アフィニティ バインディング」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-technical-deep-dive#username-binding-policy)を参照してください。

### Microsoft EntraのCBAを構成し、テストする

Microsoft Entra の CBA を有効にする前に、いくつかの Microsoft Entra の構成手順を完了する必要があります。

管理者は、ユーザー証明書を発行する信頼された CA を構成する必要があります。 次の図に示すように、Azureではロールベースのアクセス制御 (RBAC) を使用して、最小限の特権を持つ管理者のみが変更を行う必要があることを確認します。

重要

Microsoftでは、アクセス許可が最も少ないロールを使用することをお勧めします。 この方法は、組織のセキュリティ向上に役立ちます。 グローバル管理者は、既存のロールを使用できないときの緊急シナリオに限定する必要がある、高い特権を持つロールでます。

必要に応じて、証明書を単一要素認証または多要素認証 (MFA) にマップするように認証バインドを構成できます。 証明書フィールドをユーザー オブジェクトの属性にマップするようにユーザー名バインドを構成します。 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)は、ユーザー関連の設定を構成できます。

すべての構成が完了したら、Microsoft Entra CBAをテナントで有効にします。

[Image: Microsoft Entraの証明書ベースの認証を有効にするために必要な手順の概要を示す図。]

### 手順 1: PKI ベースの信頼ストアを使用して CA を構成する

Microsoft Entraには、新しい PKI ベースの CA 信頼ストアがあります。 信頼ストアは、PKI ごとにコンテナー オブジェクト内に CA を保持します。 管理者は、PKI に基づいてコンテナー内の CA を簡単に管理できます。これは、CA のフラット リストを管理するよりも簡単です。

PKI ベースの信頼ストアには、CA の数と各 CA ファイルのサイズに関する従来の信頼ストアよりも高い制限があります。 PKI ベースの信頼ストアは、CA オブジェクトごとに最大 250 CA と 8 KB をサポートします。

[従来の信頼ストアを使用して CA を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-configure-certificate-authorities)場合は、PKI ベースの信頼ストアを設定することを強くお勧めします。 PKI ベースの信頼ストアはスケーラブルであり、発行者ヒントなどの新機能をサポートしています。

管理者は、ユーザー証明書を発行する信頼された CA を構成する必要があります。 変更を加える必要があるのは、最小限の特権を持つ管理者だけです。 PKI ベースの信頼ストアには、 [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator) ロールが割り当てられます。

PKI ベースの信頼ストアの PKI アップロード機能は、Microsoft Entra ID P1 または P2 ライセンスでのみ使用できます。 ただし、Microsoft Entra無料ライセンスでは、管理者は PKI ファイルをアップロードするのではなく、すべての CA を個別にアップロードできます。 その後、PKI ベースの信頼ストアを構成し、アップロードした CA ファイルを追加できます。

#### Microsoft Entra 管理センターを使用して CA を構成する

##### PKI コンテナー オブジェクトの作成 (Microsoft Entra 管理センター)

PKI コンテナー オブジェクトを作成するには:

1. [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)ロールが割り当てられているアカウントでMicrosoft Entra 管理センターにサインインします。
2. **Entra ID**&gt;**Identity Secure Score**&gt;**Public キー インフラストラクチャ**に移動します。
3. [ **PKI の作成]** を選択します。
4. **[表示名]** に名前を入力します。
5. **を選択して**を作成します。

    [Image: PKI を作成するために必要な手順を示す図。]
6. 列を追加または削除するには、[列の **編集]** を選択します。
7. PKI の一覧を更新するには、[ **最新の情報に更新**] を選択します。

##### PKI コンテナー オブジェクトを削除する

PKI を削除するには、PKI を選択し、**[削除]** を選択します。 PKI に CA が含まれている場合は、PKI の名前を入力して、PKI *内のすべての* CA の削除を確認します。 次に、[削除] を選択 **します**。

[Image: PKI を削除するために必要な手順を示す図。]

##### 個々の CA を PKI コンテナー オブジェクトにアップロードする

PKI コンテナーに CA をアップロードするには:

1. [ **証明機関の追加]** を選択します。
2. CA ファイルを選択します。
3. CA がルート証明書の場合は、[ **はい**] を選択します。 \*\* 別の場合は **いいえ** を選択します。
4. **[証明書失効リストの URL]** に、失効したすべての証明書を含む CA ベース CRL のインターネットに接続する URL を入力します。 URL が設定されていない場合、失効した証明書を使用した認証の試行は失敗しません。
5. **[Delta Certificate Revocation List URL**] には、最後のベース CRL が発行されてからのすべての失効した証明書を含む CRL のインターネットに接続する URL を入力します。
6. CA を発行者ヒントに含めてはいけない場合は、発行者ヒントをオフにします。 **発行者ヒント** フラグは、既定ではオフになっています。
7. **[保存]** を選択します。
8. CA を削除するには、CA を選択し、[ **削除**] を選択します。

    [Image: CA 証明書を削除する方法を示す図。]
9. 列を追加または削除するには、[列の **編集]** を選択します。
10. PKI の一覧を更新するには、[ **最新の情報に更新**] を選択します。

最初に、100 個の CA 証明書が表示されます。 ウィンドウを下にスクロールすると、さらに表示されます。

##### PKI コンテナー オブジェクトにすべての CA をアップロードする

すべての CA を PKI コンテナーに一括アップロードするには:

1. PKI コンテナー オブジェクトを作成するか、既存のコンテナーを開きます。
2. **[Upload PKI]\(PKI のアップロード\)** を選択します。
3. `.p7b` ファイルの HTTP インターネットに接続する URL を入力します。
4. ファイルの SHA-256 チェックサムを入力します。
5. アップロードを選択します。

    PKI アップロード プロセスは非同期です。 各 CA がアップロードされると、PKI で使用できるようになります。 PKI のアップロード全体には、最大で 30 分かかることがあります。
6. **[最新の情報に更新]** を選択して、CA の一覧を更新します。
7. アップロードされた各 CA **CRL エンドポイント** 属性は、CRL **配布ポイント** 属性としてリストされている CA 証明書の最初の使用可能な HTTP URL で更新されます。 リーフ証明書は手動で更新する必要があります。

PKI `.p7b` ファイルの SHA-256 チェックサムを生成するには、次のコマンドを実行します。

```powershell
Get-FileHash .\CBARootPKI.p7b -Algorithm SHA256
```

##### PKI を編集する

1. PKI 行で 、[ **...** ] を選択し、[ **編集]** を選択します。
2. 新しい PKI 名を入力します。
3. **[保存]** を選択します。

##### CA を編集する

1. CA 行で 、[ **...** ] を選択し、[ **編集]** を選択します。
2. 要件に従って、CA の種類 (ルートまたは中間)、CRL URL、デルタ CRL URL、または発行者ヒントが有効なフラグの新しい値を入力します。
3. **[保存]** を選択します。

##### 発行者ヒント属性を一括編集する

1. 複数の CA を編集し、 **発行者ヒントが有効** になっている属性をオンまたはオフにするには、複数の CA を選択します。
2. [ **編集]** を選択し、[ **発行者ヒントの編集]** を選択します。
3. 選択したすべての CA に対して [ **発行者ヒントが有効]** チェック ボックスをオンにするか、選択をオフにして、選択したすべての CA に対して **発行者ヒントが有効な** フラグをオフにします。 既定値は **不確定です**。
4. **[保存]** を選択します。

##### PKI を復元する

1. **[Deleted PKIs]\(削除された PKI\)** タブを選択します。
2. PKI を選択し、**[Restore PKI]\(PKI の復元\)** を選択します。

##### CA を復元する

1. **[Deleted CA]\(削除された CA\)** タブを選択します。
2. CA ファイルを選択し、[証明機関の **復元**] を選択します。

##### CA の isIssuerHintEnabled 属性を構成する

発行者ヒントは、トランスポート層セキュリティ (TLS) ハンドシェイクの一部として、*信頼された CA* インジケーターを返します。 信頼された CA リストは、テナントがMicrosoft Entra信頼ストアにアップロードする CA のサブジェクトに設定されます。 詳細については、「 [発行者のヒントについて](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-technical-deep-dive#issuer-hints)」を参照してください。

既定では、Microsoft Entra 信頼ストア内のすべての CA のサブジェクト名がヒントとして送信されます。 特定の CA に対してのみヒントを返送する場合は、発行者ヒント属性 `isIssuerHintEnabled` を `true` に設定します。

サーバーは、発行者ヒント (CA のサブジェクト名) に対して最大 16 KB の応答を TLS クライアントに送り返すことができます。 `isIssuerHintEnabled`属性は、ユーザー証明書を発行する CA に対してのみ`true`に設定することをお勧めします。

同じルート証明書の複数の中間 CA がユーザー証明書を発行する場合、既定では、すべての証明書が証明書ピッカーに表示されます。 `isIssuerHintEnabled`を特定の CA に対して`true`に設定すると、証明書ピッカーに関連するユーザー証明書のみが表示されます。

#### Microsoft Graph API を使用して CA を構成する

次の例では、MICROSOFT GRAPHを使用して、PKI または CA の HTTP メソッドを使用して作成、読み取り、更新、および削除 (CRUD) 操作を実行する方法を示します。

##### PKI コンテナー オブジェクトを作成する (Microsoft Graph)

```http
PATCH https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/
Content-Type: application/json
{
   "displayName": "ContosoPKI"
}
```

##### すべての PKI オブジェクトを取得する

```http
GET https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations
ConsistencyLevel: eventual
```

##### PKI ID で PKI オブジェクトを取得する

```http
GET https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/<PKI-ID>/
ConsistencyLevel: eventual
```

##### .p7b ファイルを使用して CA をアップロードする

```http
PATCH https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/<PKI-id>/certificateAuthorities/<CA-ID>
Content-Type: application/json
{
     "uploadUrl":"https://CBA/demo/CBARootPKI.p7b,
     "sha256FileHash": "AAAAAAD7F909EC2688567DE4B4B0C404443140D128FE14C577C5E0873F68C0FE861E6F"
}
```

##### PKI 内のすべての CA を取得する

```http
GET https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/<PKI-ID>/certificateAuthorities
ConsistencyLevel: eventual
```

##### PKI 内の特定の CA を CA ID で取得する

```http
GET https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/<PKI-ID>/certificateAuthorities/<CA-ID>
ConsistencyLevel: eventual
```

##### 特定の CA 発行者ヒント フラグを更新する

```http
PATCH https://graph.microsoft.com/beta/directory/publicKeyInfrastructure/certificateBasedAuthConfigurations/<PKI-ID>/certificateAuthorities/<CA-ID>
Content-Type: application/json
{
   "isIssuerHintEnabled": true
}
```

#### PowerShell を使用して CA を構成する

これらの手順では、[Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) を使用します。

1. **[管理者として実行**] オプションを使用して PowerShell を起動します。
2. Microsoft Graph PowerShell SDKをインストールしてインポートします。

    ```powershell
    Install-Module Microsoft.Graph -Scope AllUsers
    Import-Module Microsoft.Graph.Authentication
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
    ```
3. テナントに接続し、*すべて*を受け入れます。

    ```powershell
       Connect-MGGraph -Scopes "Directory.ReadWrite.All", "User.ReadWrite.All" -TenantId <tenantId>
    ```

#### PKI ベースの信頼ストアと従来の CA ストアの間の優先順位付け

PKI ベースの CA ストアと従来の CA ストアの両方に CA が存在する場合、PKI ベースの信頼ストアが優先されます。

クラシック CA ストアは、次のシナリオで優先されます。

- CA は両方のストアに存在し、PKI ベースのストアには CRL はありませんが、クラシック ストア CA には有効な CRL があります。
- CA は両方のストアに存在し、PKI ベースのストア CA CRL は従来のストア CA CRL とは異なります。

#### サインイン ログ

Microsoft Entra サインイン ログの "中断" エントリでは、**[追加の詳細]** の下に、認証時にクラシック信頼ストアとレガシー信頼ストアのどちらが使用されたかを示す 2 つの属性が表示されます。

- **使用されているレガシ ストア** の値は **0** で、PKI ベースのストアが使用されていることを示します。 値 **1** は、クラシック ストアまたはレガシ ストアが使用されることを示します。
- **従来のストアの使用情報** には、クラシック ストアまたはレガシ ストアが使用されている理由が表示されます。

[Image: PKI ベースのストアまたは従来の CA ストアを使用するためのサインイン ログ エントリを示すスクリーンショット]

#### 監査ログ

信頼ストア内の PKI または CA で実行する CRUD 操作は、Microsoft Entra監査ログに表示されます。

[Image: [監査ログ] ウィンドウを示すスクリーンショット。]

#### 従来の CA ストアから PKI ベースのストアに移行する

テナント管理者は、PKI ベースのストアにすべての CA をアップロードできます。 その後、PKI CA ストアはクラシック ストアよりも優先され、すべての CBA 認証は PKI ベースのストアを介して行われます。 テナント管理者は、サインイン ログにクラシック ストアまたはレガシ ストアが使用されたことの兆候がないことを確認した後、クラシック ストアまたはレガシ ストアから CA を削除できます。

#### よく寄せられる質問

##### PKI のアップロードが失敗する理由

PKI ファイルが有効であり、問題なくアクセスできることを確認します。 PKI ファイルの最大サイズは 2 MB (CA オブジェクトごとに 250 CA と 8 KB) です。

##### PKI アップロードのSLAとは何ですか

PKI アップロードは非同期操作であり、完了するまでに最大 30 分かかる場合があります。

##### PKI ファイルの SHA-256 チェックサムを生成するにはどうすればよいですか?

PKI `.p7b` ファイルの SHA-256 チェックサムを生成するには、次のコマンドを実行します。

```powershell
Get-FileHash .\CBARootPKI.p7b -Algorithm SHA256
```

### 手順 2: テナントの CBA を有効にする

重要

ユーザーが認証方法ポリシーで CBA のスコープとして指定されている場合、ユーザーは MFA を完了できると見なされます。 このポリシー要件は、ユーザーが認証の一部として ID 証明を使用して他の使用可能な方法を登録できないことを意味します。 ユーザーが証明書にアクセスできない場合、ユーザーはロックアウトされ、MFA の他の方法を登録できません。 認証ポリシー管理者ロールが割り当てられている管理者は、有効な証明書を持つユーザーに対してのみ CBA を有効にする必要があります。 CBA に **[すべてのユーザー]** を含めないでください。 有効な証明書を使用できるユーザーのグループのみを使用します。 詳細については、「[Microsoft Entra多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)」を参照してください。

Microsoft Entra 管理センターを使用して CBA を有効にするには:

1. Microsoft Entra 管理センター に、少なくとも Authentication Policy Administrator ロールが割り当てられているアカウントでサインインします。
2. グループ&gt;に移動します。
3. [ **新しいグループ** ] を選択し、CBA ユーザー用のグループを作成します。
4. **Entra ID**&gt;**認証方法**&gt;**証明書ベースの認証**にアクセスします。
5. [**有効] と [ターゲット**] で [**有効**] を選択し、[**確認済み**] チェックボックスをオンにします。
6. [**グループの選択**] を選択&gt;**グループを追加します**。
7. 作成したグループなど、特定のグループを選択し、[選択] を **選択**します。 **[すべてのユーザー**] ではなく、特定のグループを使用します。
8. **[保存]** を選択します。

    [Image: CBA を有効にする方法を示すスクリーンショット。]

テナントに対して CBA を有効にすると、テナント内のすべてのユーザーに、証明書を使用してサインインするオプションが表示されます。 X.509 証明書を使用して認証できるのは、CBA を使用できるユーザーだけです。

注

ネットワーク管理者は、 `login.microsoftonline.com` エンドポイントに加えて、組織のクラウド環境の証明書認証エンドポイントへのアクセスを許可する必要があります。 証明書認証エンドポイントで TLS 検査をオフにして、クライアント証明書要求が TLS ハンドシェイクの一部として成功することを確認します。

### 手順 3: 認証バインド ポリシーを構成する

認証バインディング ポリシーは、認証の強度を単一要素または MFA に設定するのに役立ちます。 テナント上のすべての証明書の既定の保護レベルは、単一要素認証です。

テナント レベルでの既定のアフィニティ バインドは*低アフィニティ*です。 認証ポリシー管理者は、既定値を単一要素認証から MFA に変更できます。 保護レベルが変更されると、テナント上のすべての証明書が MFA に設定されます。 同様に、テナント レベルのアフィニティ バインドは *、高いアフィニティ*に設定できます。 すべての証明書は、高アフィニティ属性のみを使用して検証されます。

重要

管理者は、テナントの既定値を、ほとんどの証明書に適用できる値に設定する必要があります。 テナントの既定値とは異なる保護レベルまたはアフィニティ バインディングを必要とする特定の証明書に対してのみ、カスタム 規則を作成します。 すべての認証方法の構成は、同じポリシー ファイル内にあります。 複数の冗長ルールを作成すると、ポリシー ファイルのサイズ制限を超える可能性があります。

認証バインディング規則は、 **発行者**、 **ポリシー オブジェクト ID (OID)**、 **発行者、ポリシー OID** などの証明書属性を指定した値にマップします。 規則は、その規則の既定の保護レベルとアフィニティ バインディングを設定します。

既定のテナント設定を変更し、Microsoft Entra 管理センターを使用してカスタム ルールを作成するには:

1. 少なくとも [Authentication Policy Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが割り当てられているアカウントを使用して [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**ポリシー**に移動します。
3. [ **移行の管理**] で、 **認証方法**&gt;**Certificate ベースの認証を**選択します。

    [Image: 認証ポリシーを設定する方法を示すスクリーンショット。]
4. 認証バインドとユーザー名バインドを設定するには、[ **構成**] を選択します。
5. 既定値を MFA に変更するには、[ **多要素認証**] を選択します。 保護レベル属性の既定値は、**単一要素認証**です。

    注

    カスタム規則が追加されない場合、既定の保護レベルが有効になります。 カスタム規則を追加すると、既定の保護レベルではなく、規則レベルで定義された保護レベルが適用されます。

    [Image: 既定の認証ポリシーを MFA に変更する方法を示すスクリーンショット。]
6. また、カスタム認証バインド規則を設定して、保護レベルまたはアフィニティ バインドにテナントの既定値とは異なる値を必要とするクライアント証明書の保護レベルを決定することもできます。 証明書の発行者のサブジェクトまたはポリシー OID、または両方のフィールドを使用して、規則を構成できます。

    認証バインディング規則は、証明書属性 (発行者またはポリシー OID) を値にマップします。 この値は、その規則の既定の保護レベルを設定します。 複数のルールを作成できます。 次の例では、テナントの既定値が **多要素認証** で、アフィニティ バインドの **場合は Low** であるとします。

    カスタム ルールを追加するには、**[ルールの追加]** をクリックします。

    [Image: カスタム ルールを追加する方法を示すスクリーンショット。]

    証明書発行者別にルールを作成するには:

    1. [ **証明書の発行者] を選択します**。
    2. [ **証明書発行者識別子**] で、関連する値を選択します。
    3. **[認証の強度**] で、[**多要素認証**] を選択します。
    4. **アフィニティ バインドの**場合は、[**低**] を選択します。
    5. **[追加]** を選択します。
    6. メッセージが表示されたら、[ **確認]** チェック ボックスをオンにしてルールを追加します。

        [Image: MFA ポリシーを高アフィニティ バインドにマップする方法を示すスクリーンショット。]

    ポリシー OID でルールを作成するには:

    1. **[ポリシー OID] を**選択します。
    2. **[ポリシー OID**] に値を入力します。
    3. **[認証の強度**] で、[**単一要素認証**] を選択します。
    4. **アフィニティ バインド**の場合は、[**低**] を選択してください。
    5. **[追加]** を選択します。
    6. メッセージが表示されたら、[ **確認]** チェック ボックスをオンにしてルールを追加します。

        [Image: アフィニティの低いバインドを使用したポリシー OID へのマッピングを示すスクリーンショット。]

    発行者とポリシー OID でルールを作成するには:

    1. [ **証明書の発行者** ] と [ **ポリシー OID] を**選択します。
    2. 発行者を選択し、ポリシー OID を入力します。
    3. **[認証の強度**] で、[**多要素認証**] を選択します。
    4. **アフィニティ バインドの**場合は、[**低**] を選択します。
    5. **[追加]** を選択します。

        [Image: 低アフィニティ バインドを選択する方法を示すスクリーンショット。]

        [Image: 低アフィニティ バインドを追加する方法を示すスクリーンショット。]
    6. `3.4.5.6`のポリシー OID を持ち、`CN=CBATestRootProd`によって発行される証明書で認証します。 多要素要求に対して認証が成功することを確認します。

    発行者とシリアル番号でルールを作成するには:

    1. 認証バインド ポリシーを追加します。 このポリシーでは、ポリシー OID が `CN=CBATestRootProd` の`1.2.3.4.6`によって発行された証明書には、高アフィニティ バインドのみが必要です。 発行者とシリアル番号が使用されます。

        [Image: Microsoft Entra 管理センター に追加された発行者とシリアル番号を示すスクリーンショット。]
    2. 証明書フィールドを選択します。 この例では、 **発行者とシリアル番号を選択します**。

        [Image: 発行者とシリアル番号を選択する方法を示すスクリーンショット。]
    3. サポートされている唯一のユーザー属性は `certificateUserIds`です。 `certificateUserIds`を選択し、[**追加]** を選択します。

        [Image: 発行者とシリアル番号を追加する方法を示すスクリーンショット。]
    4. **[保存]** を選択します。

        サインイン ログには、サインインに使用されたバインドと証明書の詳細が表示されます。

        [Image: サインイン ログの詳細を示すスクリーンショット。]
7. [ **OK] を** 選択してカスタム ルールを保存します。

重要

[オブジェクト識別子の形式](https://www.rfc-editor.org/rfc/rfc5280#section-4.2.1.4)を使用して、ポリシー OID を入力します。 たとえば、証明書ポリシーに **[すべての発行ポリシー**] と表示されている場合は、規則を追加するときに `2.5.29.32.0` としてポリシー OID を入力します。 **すべての発行ポリシー**という文字列はルール エディターに対して無効であり、有効になりません。

### 手順 4: ユーザー名バインド ポリシーを構成する

ユーザー名バインド ポリシーは、ユーザーの証明書を検証するのに役立ちます。 既定では、ユーザーを特定するために、証明書の **プリンシパル名** をユーザー オブジェクトの `userPrincipalName` にマップします。

認証ポリシー管理者は、既定値をオーバーライドし、カスタム マッピングを作成できます。 詳細については、「 [ユーザー名のバインドのしくみ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-technical-deep-dive#username-binding-policy)」を参照してください。

`certificateUserIds`属性を使用するその他のシナリオについては、「[証明書ユーザー ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-certificateuserids)」を参照してください。

重要

ユーザー名バインド ポリシーで、`certificateUserIds`、`onPremisesUserPrincipalName`、ユーザー オブジェクトの `userPrincipalName` 属性などの同期属性が使用されている場合、オンプレミスのWindows Server Active Directoryで管理アクセス許可を持つアカウントは、Microsoft Entra IDでこれらの属性に影響する変更を加えることができます。 たとえば、ユーザー オブジェクトに対する委任された権限を持つアカウントや、Microsoft Entra Connect Server の管理者ロールを持つアカウントは、これらの種類の変更を行うことができます。

1. X.509 証明書フィールドのいずれかを選択してユーザー属性の 1 つとバインドし、ユーザー名バインドを作成します。 ユーザー名のバインド順序は、バインドの優先順位を表します。 最初のユーザー名バインドの優先度が最も高いなどです。

    [Image: ユーザー名バインド ポリシーを示すスクリーンショット。]

    指定した X.509 証明書フィールドが証明書で見つかったが、Microsoft Entra ID対応する値を持つユーザー オブジェクトが見つからない場合、認証は失敗します。 次に、Microsoft Entra IDリスト内の次のバインドを試みます。
2. **[保存]** を選択します。

最終的な構成は、次の例のようになります。

[Image: 最終的な構成を示すスクリーンショット。]

### 手順 5: 構成をテストする

このセクションでは、証明書とカスタム認証バインド規則をテストする方法について説明します。

#### 証明書をテストする

最初の構成テストで、デバイス ブラウザーを使用して [MyApps ポータル](https://myapps.microsoft.com/) へのサインインを試みます。

1. ユーザー プリンシパル名 (UPN) を入力します。

    [Image: ユーザー プリンシパル名を示すスクリーンショット。]
2. [**次へ**] を選択します。

    [Image: 証明書を使用したサインインを示すスクリーンショット。]

    電話によるサインインや FIDO2 など、他の認証方法を使用できるようにすると、ユーザーに別のサインイン ダイアログが表示されることがあります。

    [Image: 別のサインイン ダイアログを示すスクリーンショット。]
3. **[証明書を使用してサインイン]** を選択します。
4. クライアント証明書ピッカー UI で適切なユーザー証明書を選択し、[ **OK] を選択します**。

    [Image: 証明書ピッカー UI を示すスクリーンショット。]
5. [MyApps ポータル](https://myapps.microsoft.com/)にサインインしていることを確認します。

サインインが成功した場合、次のことがわかります。

- ユーザー証明書はテスト デバイスにプロビジョニングされます。
- Microsoft Entra IDは、信頼できる CA を使用するように正しく構成されています。
- ユーザー名のバインドが正しく構成されています。 ユーザーが見つかり、認証されます。

#### カスタム認証バインド ルールをテストする

次に、強力な認証を検証するシナリオを完了します。 2 つの認証ポリシー 規則を作成します。1 つは単一要素認証を満たす発行者のサブジェクトを使用し、もう 1 つは多要素認証を満たすためにポリシー OID を使用します。

1. 単一要素認証の保護レベルで発行者のサブジェクトルールを作成します。 CA サブジェクト値に値を設定します。

    次に例を示します。

    `CN=WoodgroveCA`
2. 多要素認証の保護レベルを持つポリシー OID ルールを作成します。 証明書のポリシー OID のいずれかに値を設定します。 たとえば `1.2.3.4` です。

    [Image: ポリシー OID ルールを示すスクリーンショット。]
3. ユーザーが MFA を要求するためのMicrosoft Entra 条件付きアクセス ポリシーを作成します。 [「条件付きアクセス - MFA を要求](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-mfa-strength#create-a-conditional-access-policy)する」で説明されている手順を完了します。
4. [MyApps ポータル](https://myapps.microsoft.com/)に移動します。 UPN を入力し、**[次へ]** を選択します。

    [Image: ユーザー プリンシパル名を示すスクリーンショット。]
5. [ **証明書またはスマート カードを使用する**] を選択します。

    [Image: 証明書を使用したサインインを示すスクリーンショット。]

    電話によるサインインやセキュリティ キーなど、他の認証方法を使用できるようにした場合、ユーザーに別のサインイン ダイアログが表示されることがあります。

    [Image: 代替サインインを示すスクリーンショット。]
6. クライアント証明書を選択し、[ **証明書情報**] を選択します。

    [Image: クライアント ピッカーを示すスクリーンショット。]

    証明書が表示され、発行者とポリシー OID の値を確認できます。

    [Image: 発行者を示すスクリーンショット。]
7. ポリシー OID 値を表示するには、[ **詳細**] を選択します。

    [Image: 認証の詳細を示すスクリーンショット。]
8. クライアント証明書を選択し、**[OK]** を選択します。

証明書のポリシー OID は、 `1.2.3.4` の構成された値と一致し、MFA を満たします。 証明書の発行者は、 `CN=WoodgroveCA` の構成された値と一致し、単一要素認証を満たします。

ポリシー OID ルールは発行者ルールよりも優先されるため、証明書は MFA を満たします。

ユーザーの条件付きアクセス ポリシーには MFA が必要であり、証明書は MFA を満たすので、ユーザーはアプリケーションにサインインできます。

#### ユーザー名バインド ポリシーをテストする

ユーザー名のバインド ポリシーは、ユーザーの証明書を検証するために役立ちます。 ユーザー名バインド ポリシーでは、次の 3 つのバインドがサポートされています。

- `IssuerAndSerialNumber` &gt; `certificateUserIds`
- `IssuerAndSubject` &gt; `certificateUserIds`
- `Subject` &gt; `certificateUserIds`

既定では、Microsoft Entra IDは証明書の **Principal Name** をユーザー オブジェクトの `userPrincipalName` にマップして、ユーザーを特定します。 認証ポリシー管理者は、前に説明したように、既定値をオーバーライドし、カスタム マッピングを作成できます。

認証ポリシー管理者は、新しいバインディングを設定する必要があります。 準備するには、ユーザー オブジェクトの `certificateUserIds` 属性で、対応するユーザー名バインドの正しい値が更新されていることを確認する必要があります。

- クラウドのみのユーザーの場合は、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-certificate-based-authentication-certificateuserids#update-certificate-user-ids-in-the-azure-portal) または [Microsoft Graph API](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-certificate-based-authentication-certificateuserids#update-certificateuserids-using-microsoft-graph-queries) を使用して、`certificateUserIds` の値を更新します。
- オンプレミスの同期されたユーザーの場合は、Microsoft Entra Connect を使用して、オンプレミスの値を同期し、[Microsoft Entra Connect ルール](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-certificate-based-authentication-certificateuserids#update-certificate-user-ids-using-azure-ad-connect)に従うか、[同期する`AltSecId`値](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-certificate-based-authentication-certificateuserids#synchronize-alternativesecurityid-attribute-from-ad-to-azure-ad-cba-certificateuserids)を指定してください。

重要

**発行者**、**サブジェクト**、**シリアル番号**の値の形式は、証明書の形式の逆の順序にする必要があります。 **発行者**または**サブジェクト**の値にスペースを追加しないでください。

##### 発行者とシリアル番号の手動マッピング

次の例では、発行者とシリアル番号の手動マッピングを示します。

追加する **発行者** の値は次のとおりです。

`C=US,O=U.SGovernment,OU=DoD,OU=PKI,OU=CONTRACTOR,CN=CRL.BALA.SelfSignedCertificate`

[Image: 発行者の値の手動マッピングを示すスクリーンショット。]

シリアル番号の正しい値を取得するには、次のコマンドを実行します。 `certificateUserIds`に表示される値を格納します。

コマンド構文は次のとおりです。

```bash
certutil –dump –v [~certificate path~] >> [~dumpFile path~] 
```

次に例を示します。

```bash
certutil -dump -v firstusercert.cer >> firstCertDump.txt
```

`certutil` コマンドの例を次に示します。

```bash
certutil -dump -v C:\save\CBA\certs\CBATestRootProd\mfausercer.cer 

X509 Certificate: 
Version: 3 
Serial Number: 48efa06ba8127299499b069f133441b2 

   b2 41 34 13 9f 06 9b 49 99 72 12 a8 6b a0 ef 48 
```

`certificateUserId`に追加する**シリアル番号**の値は次のとおりです。

`b24134139f069b49997212a86ba0ef48`

`certificateUserIds`値は次のとおりです。

`X509:<I>C=US,O=U.SGovernment,OU=DoD,OU=PKI,OU=CONTRACTOR,CN=CRL.BALA.SelfSignedCertificate<SR> b24134139f069b49997212a86ba0ef48`

##### 発行者とサブジェクトの手動マッピング

次の例では、発行者とサブジェクトの手動マッピングを示します。

**発行者**の値は次のとおりです。

[Image: 複数のバインドで使用した場合の発行者の値を示すスクリーンショット。]

**Subject** 値は次のとおりです。

[Image: [件名] の値を示すスクリーンショット。]

`certificateUserId`値は次のとおりです。

`X509:<I>C=US,O=U.SGovernment,OU=DoD,OU=PKI,OU=CONTRACTOR,CN=CRL.BALA.SelfSignedCertificate<S> DC=com,DC=contoso,DC=corp,OU=UserAccounts,CN=FirstUserATCSession`

##### サブジェクトの手動マッピング

次の例では、サブジェクトの手動マッピングを示します。

**Subject** 値は次のとおりです。

[Image: 別の [件名] 値を示すスクリーンショット。]

`certificateUserIds`値は次のとおりです。

`X509:<S>DC=com,DC=contoso,DC=corp,OU=UserAccounts,CN=FirstUserATCSession`

#### アフィニティ バインドをテストする

1. 少なくとも[Authentication Policy Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)ロールが割り当てられているアカウントを使用して[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**ポリシー**に移動します。
3. [ **管理**] で、 **認証方法**&gt;**Certificate ベースの認証を**選択します。
4. **[構成]** をクリックします。
5. テナント レベルで**必要なアフィニティ バインド**を設定します。

    重要

    テナント全体のアフィニティ設定は、慎重に行って下さい。 テナントの **必須アフィニティ バインド** の値を変更し、ユーザー オブジェクトに正しい値がない場合は、テナント全体をロックアウトすることがあります。 同様に、すべてのユーザーに適用され、アフィニティの高いバインドが必要なカスタム ルールを作成すると、テナント内のユーザーがロックアウトされる可能性があります。

    [Image: 必要なアフィニティ バインディングを設定する方法を示すスクリーンショット。]
6. テストするには、[ **必要なアフィニティ バインド**] で [ **低**] を選択します。
7. サブジェクト キー識別子 (SKI) などの高アフィニティ バインディングを追加します。 [ **ユーザー名のバインド**] で、[ **ルールの追加]** を選択します。
8. **[SKI]** を選択し、**[追加]** を選択します。

    [Image: アフィニティ バインディングを追加する方法を示すスクリーンショット。]

    完了すると、ルールは次の例のようになります。

    [Image: 完了したアフィニティ バインドを示すスクリーンショット。]
9. すべてのユーザー オブジェクトについて、 `certificateUserIds` 属性をユーザー証明書の正しい SKI 値で更新します。

    詳細については、「[CertificateUserID のサポートされるパターン](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-certificate-based-authentication-certificateuserids#supported-patterns-for-certificate-user-ids)」を参照してください。
10. 認証バインディング用のカスタム規則を作成します。
11. **[追加]** を選択します。

    [Image: カスタム認証バインドを示すスクリーンショット。]

    完成したルールが次の例のようになります。

    [Image: カスタム ルールを示すスクリーンショット。]
12. `certificateUserIds`の証明書とポリシー OID の適切な SKI 値を使用して、ユーザーの`9.8.7.5`値を更新します。
13. ポリシー OID が `9.8.7.5`の証明書を使用してテストします。 ユーザーが SKI バインディングで認証されていること、および MFA と証明書のみでサインインするように求められることを確認します。

### Microsoft Graph API を使用して CBA を設定する

Microsoft Graph API を使用して CBA を設定し、ユーザー名バインドを構成するには:

1. [Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer) に移動します。
2. **Graph Explorer にサインイン**を選択し、テナントにサインインします。
3. [`Policy.ReadWrite.AuthenticationMethod`の委任されたアクセス許可に同意するには](https://learn.microsoft.com/ja-jp/graph/graph-explorer/graph-explorer-features#consent-to-permissions)、手順に従います。
4. すべての認証方法を取得します。

    ```http
    GET  https://graph.microsoft.com/v1.0/policies/authenticationmethodspolicy
    ```
5. X.509 証明書認証方法の構成を取得します。

    ```http
    GET https://graph.microsoft.com/v1.0/policies/authenticationmethodspolicy/authenticationMethodConfigurations/X509Certificate
    ```
6. 既定では、X.509 証明書の認証方法はオフになっています。 ユーザーが証明書を使用してサインインできるようにするには、認証方法を有効にし、更新操作を通じて認証ポリシーとユーザー名バインド ポリシーを構成する必要があります。 ポリシーを更新するには、 `PATCH` 要求を実行します。

#### 要求本文

    ```http
    PATCH https://graph.microsoft.com/v1.0/policies/authenticationMethodsPolicy/authenticationMethodConfigurations/x509Certificate
    Content-Type: application/json
    
    {
        "@odata.type": "#microsoft.graph.x509CertificateAuthenticationMethodConfiguration",
        "id": "X509Certificate",
        "state": "enabled",
        "certificateUserBindings": [
            {
                "x509CertificateField": "PrincipalName",
                "userProperty": "onPremisesUserPrincipalName",
                "priority": 1
            },
            {
                "x509CertificateField": "RFC822Name",
                "userProperty": "userPrincipalName",
                "priority": 2
            }, 
            {
                "x509CertificateField": "PrincipalName",
                "userProperty": "certificateUserIds",
                "priority": 3
            }
        ],
        "authenticationModeConfiguration": {
            "x509CertificateAuthenticationDefaultMode": "x509CertificateSingleFactor",
            "rules": [
                {
                    "x509CertificateRuleType": "issuerSubject",
                    "identifier": "CN=WoodgroveCA ",
                    "x509CertificateAuthenticationMode": "x509CertificateMultiFactor"
                },
                {
                    "x509CertificateRuleType": "policyOID",
                    "identifier": "1.2.3.4",
                    "x509CertificateAuthenticationMode": "x509CertificateMultiFactor"
                }
            ]
        },
        "includeTargets": [
            {
                "targetType": "group",
                "id": "all_users",
                "isRegistrationRequired": false
            }
        ]
    }
    ```
7. `204 No content`応答コードが返されることを確認します。 `GET`要求を再実行して、ポリシーが正しく更新されていることを確認します。
8. ポリシーを満たす証明書でサインインして、構成をテストします。

### Microsoft PowerShell を使用して CBA を設定する

1. PowerShell を開きます。
2. Microsoft Graphに接続します。

    ```powershell
    Connect-MgGraph -Scopes "Policy.ReadWrite.AuthenticationMethod"
    ```
3. CBA ユーザーのグループを定義するために使用する変数を作成します。

    ```powershell
    $group = Get-MgGroup -Filter "displayName eq 'CBATestGroup'"
    ```
4. 要求本文を定義します。

    ```powershell
    $body = @{
    "@odata.type" = "#microsoft.graph.x509CertificateAuthenticationMethodConfiguration"
    "id" = "X509Certificate"
    "state" = "enabled"
    "certificateUserBindings" = @(
        @{
            "@odata.type" = "#microsoft.graph.x509CertificateUserBinding"
            "x509CertificateField" = "SubjectKeyIdentifier"
            "userProperty" = "certificateUserIds"
            "priority" = 1
        },
        @{
            "@odata.type" = "#microsoft.graph.x509CertificateUserBinding"
            "x509CertificateField" = "PrincipalName"
            "userProperty" = "UserPrincipalName"
            "priority" = 2
        },
        @{
            "@odata.type" = "#microsoft.graph.x509CertificateUserBinding"
            "x509CertificateField" = "RFC822Name"
            "userProperty" = "userPrincipalName"
            "priority" = 3
        }
    )
    "authenticationModeConfiguration" = @{
        "@odata.type" = "#microsoft.graph.x509CertificateAuthenticationModeConfiguration"
        "x509CertificateAuthenticationDefaultMode" = "x509CertificateMultiFactor"
        "rules" = @(
            @{
                "@odata.type" = "#microsoft.graph.x509CertificateRule"
                "x509CertificateRuleType" = "policyOID"
                "identifier" = "1.3.6.1.4.1.311.21.1"
                "x509CertificateAuthenticationMode" = "x509CertificateMultiFactor"
            }
        )
    }
    "includeTargets" = @(
        @{
            "targetType" = "group"
            "id" = $group.Id
            "isRegistrationRequired" = $false
        }
    ) } | ConvertTo-Json -Depth 5
    ```
5. `PATCH`要求を実行します。

    ```powershell
    Invoke-MgGraphRequest -Method PATCH -Uri "https://graph.microsoft.com/v1.0/policies/authenticationMethodsPolicy/authenticationMethodConfigurations/x509Certificate" -Body $body -ContentType "application/json"
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-configure-certificate-authorities"} -->
## Microsoft Entra 証明書ベースの認証用に証明機関を構成する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-configure-certificate-authorities
- Summary: Microsoft Entra 証明書ベースの認証用に証明機関を構成する方法を示すトピック。

証明機関 (CA) を構成する最善の方法は、PKI ベースの信頼ストアを使用することです。 PKI ベースの信頼ストアを使用して、最小限の特権ロールに構成を委任できます。 詳細については、「 [手順 1: PKI ベースの信頼ストアを使用して証明機関を構成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-certificate-based-authentication#step-1-configure-the-cas-with-a-pki-based-trust-store)する」を参照してください。

代わりに、グローバル管理者は、このトピックの手順に従って、Microsoft Entra 管理センター、または Microsoft Graph REST API と、Microsoft Graph PowerShell などのサポートされているソフトウェア開発キット (SDK) を使用して CA を構成することもできます。

重要

Microsoft は、アクセス許可が最も少ないロールを使用することを推奨しています。 このプラクティスは、組織のセキュリティを強化するのに役立ちます。 グローバル管理者は、緊急シナリオに限定する必要がある、または既存のロールを使用できない場合に、高い特権を持つロールです。

公開キー インフラストラクチャ (PKI) または PKI 管理者は、発行元 CA の一覧を提供できる必要があります。

すべての CA を構成していることを確認するには、ユーザー証明書を開き、[ **認定パス** ] タブをクリックします。ルートが Microsoft Entra ID 信頼ストアにアップロードされるまで、すべての CA を確認します。 CA が不足している場合、Microsoft Entra 証明書ベースの認証 (CBA) は失敗します。

#### Microsoft Entra 管理センターを使用して証明機関を構成する

Microsoft Entra 管理センターで CBA を有効にするよう証明機関を構成するには、次の手順を実行します。

重要

Microsoft は、アクセス許可が最も少ないロールを使用することを推奨しています。 このプラクティスは、組織のセキュリティを強化するのに役立ちます。 グローバル管理者は、緊急シナリオに限定する必要がある、または既存のロールを使用できない場合に、高い特権を持つロールです。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[ID セキュリティ スコア]**&gt;**[証明機関]** を参照します。
3. CA をアップロードするには、[ **アップロード**] を選択します。

    1. CA ファイルを選択します。
    2. CA がルート証明書の場合は **[はい** ] を選択し、それ以外の場合 **は [いいえ**] を選択します。
    3. **[証明書失効リスト URL]** で、失効したすべての証明書を含む CA ベース CRL のインターネットに接続する URL を設定します。 URL が設定されていない場合、失効した証明書を使用した認証が失敗しません。
    4. **[Delta Certificate Revocation List URL]\(差分証明書失効リスト URL**\) では、最後のベース CRL が発行されてからのすべての失効した証明書を含む CRL のインターネットに接続する URL を設定します。
    5. **追加**を選択します。

        [Image: 証明機関ファイルをアップロードする方法のスクリーンショット。]
4. CA 証明書を削除するには、証明書を選択し、[ **削除**] を選択します。
5. **列**を追加または削除するには**列**を選択します。

注

既存の CA の有効期限が切れた場合、新しい CA のアップロードは失敗します。 有効期限が切れた CA はすべて削除し、新しい CA をアップロードし直してください。

#### PowerShell を使用して証明機関 (CA) を構成する

信頼された CA に対してサポートされている CRL 配布ポイント (CDP) は 1 つのみです。 CDP には HTTP URL のみを指定できます。 オンライン証明書状態プロトコル (OCSP)、またはライトウェイト ディレクトリ アクセス プロトコル (LDAP) の URL はサポートされていません。

Microsoft Entra ID で証明機関を構成するには、証明機関ごとに次のものをアップロードします。

- 証明書のパブリック部分 ( *.cer* 形式)
- 証明書失効リスト (CRL) が存在する、インターネットに接続する URL

証明機関のスキーマは次のようになります。

```csharp
    class TrustedCAsForPasswordlessAuth
    {
       CertificateAuthorityInformation[] certificateAuthorities;
    }

    class CertificateAuthorityInformation

    {
        CertAuthorityType authorityType;
        X509Certificate trustedCertificate;
        string crlDistributionPoint;
        string deltaCrlDistributionPoint;
        string trustedIssuer;
        string trustedIssuerSKI;
    }

    enum CertAuthorityType
    {
        RootAuthority = 0,
        IntermediateAuthority = 1
    }
```

構成には、 [Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph) を使用できます。

1. Windows PowerShell を管理者特権で起動します。
2. [Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) をインストールします。

    ```powershell
        Install-Module Microsoft.Graph
    ```

構成の最初の手順では、テナントとの接続を確立する必要があります。 テナントへの接続が確立されるとすぐに、ディレクトリに定義されている信頼された証明機関をレビュー、追加、削除、および変更できます。

#### 接続する

テナントとの接続を確立するには、 [Connect-MgGraph](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph) を使用します。

```powershell
    Connect-MgGraph
```

#### 取得

ディレクトリで定義されている信頼された証明機関を取得するには、 [Get-MgOrganizationCertificateBasedAuthConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/get-mgorganizationcertificatebasedauthconfiguration) を使用します。

```powershell
    Get-MgOrganizationCertificateBasedAuthConfiguration
```

#### 追加

注

既存の CA のいずれかが期限切れになると、新しい CA のアップロードは失敗します。 テナント管理者は、期限切れの CA を削除してから、新しい CA をアップロードする必要があります。

上記の手順に従って、Microsoft Entra 管理センターに CA を追加します。

**権限タイプ**

- ルート証明機関を示すには、0 を使用します
- 中間または発行元の証明機関を示すには 1 を使用します

**crlDistributionPoint**

CRL をダウンロードし、CA 証明書と CRL 情報を比較します。 前の PowerShell 例の crlDistributionPoint 値が、追加する CA に対して有効であることを確認します。

次の表と図は、CA 証明書の情報とダウンロードした CRL の属性との対応関係を表しています。

| CA 証明書の情報 | = | ダウンロードされた CRL 情報 |
| --- | --- | --- |
| サブジェクト | = | 発行者 |
| サブジェクト キー識別子 | = | 機関キー識別子 (KeyID) |

[Image: CA 証明書と CRL 情報を比較します。]

ヒント

前の例の crlDistributionPoint の値は、CA の証明書失効リスト (CRL) がある場所の http です。 この値は、いくつかの場所にあります。

- CA から発行された証明書の CRL 配布ポイント (CDP) 属性。

発行元 CA が Windows Server を実行している場合:

- 証明機関 Microsoft 管理コンソール (MMC) の CA の [\[プロパティ\]](https://learn.microsoft.com/ja-jp/windows-server/networking/core-network-guide/cncg/server-certs/configure-the-cdp-and-aia-extensions-on-ca1#to-configure-the-cdp-and-aia-extensions-on-ca1)。
- CA (`certutil -cainfo cdp` を実行)。 詳細については、 [certutil](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/certutil#-cainfo) を参照してください。

詳細については、「 [証明書失効プロセスについて」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-certificate-revocation-list#enforce-crl-validation-for-cas)参照してください。

#### Microsoft Graph API を使用して証明機関を構成する

Microsoft Graph API を使用して、証明機関を構成できます。 Microsoft Entra 証明機関信頼ストアを更新するには、 [certificatebasedauthconfiguration MSGraph コマンド](https://learn.microsoft.com/ja-jp/graph/api/resources/certificatebasedauthconfiguration)の手順に従います。

#### 証明機関の構成を検証する

構成で Microsoft Entra CBA での次の操作が許可されていることを確認します。

- CA 信頼チェーンを検証する
- 構成された証明機関 CRL 配布ポイント (CDP) から証明書失効リスト (CRL) を取得する

CA 構成を検証するには、 [MSIdentity Tools](https://azuread.github.io/MSIdentityTools/) PowerShell モジュールをインストールし、 [Test-MsIdCBATrustStoreConfiguration](https://github.com/AzureAD/MSIdentityTools/wiki/Test-MsIdCBATrustStoreConfiguration) を実行します。 この PowerShell コマンドレットで、Microsoft Entra テナント CA の構成が確認されます。 一般的な構成ミスに関するエラーと警告が報告されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication"} -->
## Microsoft Entra ID で耐フィッシング パスワードレス認証の展開を計画する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication
- Summary: Microsoft Entra ID を使用する組織向けに、パスワードレスおよび耐フィッシング認証を展開するための詳細なガイダンス。

環境内でフィッシングに強いパスワードレス認証を展開して運用化する場合は、ユーザー ペルソナベースのアプローチをお勧めしますが、これは、使用している業界や予算などの他の側面によって異なる場合があります。 この展開ガイドは、組織内のユーザーにとって意味のある方法とロールアウト計画の種類を確認するのに役立ちます。 フィッシングに強いパスワードレス展開アプローチには複数の手順がありますが、他の手順に進む前に 100% 完了する必要はありません。

### ユーザー ペルソナを決定する

組織に関連するユーザー ペルソナを決定します。 ペルソナごとにニーズが異なるため、この手順はプロジェクトにとって非常に重要です。 Microsoft では、組織内の次のユーザー ペルソナを検討して評価することをお勧めします。

| ユーザー ペルソナ | 説明 |
| --- | --- |
| 管理者と厳しく規制されたユーザー | - ディレクトリ ロールを持つ管理者、または高い特権を持つアクションを実行できる管理者。<br>- 機密データ、重要な情報、またはコンピューティング システムにアクセスできるユーザー。<br>- 規制の厳しい組織で働くユーザー。<br>- 自動化を管理およびデプロイする DevOps worker または DevSecOps ワーカー。 |
| 非管理者 | - 顧客データ、重要な情報、またはコンピューティング システムにアクセスできない組織内のユーザー。 |

耐フィッシング パスワードレス認証を組織全体に広く展開することを、マイクロソフトはおすすめします。 最初に、いずれかのユーザー ペルソナを使用してデプロイを開始することをお勧めします。

これらのペルソナに基づいてユーザーを分類し、そのユーザーペルソナ専用の Microsoft Entra ID グループにユーザーを配置することをお勧めします。 これらのグループは、以降の手順でさまざまな種類のユーザーに[認証情報をロール アウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication#drive-usage-of-phishing-resistant-credentials)し、[耐フィッシング パスワードレス認証情報の使用を開始](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication#step-4-enforcement-of-phishing-resistance-on-resources)するときに使用します。

グループを使用すると、組織の新しい部分を同時にオンボードし続けることができます。 「*完璧を求めすぎない*」アプローチを取りつつ、可能な限りセキュアな認証情報を展開します。 耐フィッシング パスワードレス認証情報を使用してサインインするユーザーが増えるほど、環境の攻撃面を減らすことができます。

### デバイスの準備を計画する

デバイスは、フィッシング詐欺に強いパスワードレス展開を成功させるために不可欠な要素です。 フィッシングに強いパスワードレス用にデバイスを準備するには、各オペレーティング システムでサポートされている最新バージョンにパッチを適用します。 フィッシングに強い資格情報を使用するには、デバイスで少なくとも次のバージョンが実行されている必要があります。

- Windows 10 22H2 (Windows Hello for Business の場合)
- Windows 11 22H2 (パスキー使用に最適なユーザー エクスペリエンスを提供するために)
- macOS 13 ベンチュラ
- iOS 17
- Android 14

これらのバージョンは、パスキー、Windows Hello for Business、macOS プラットフォーム資格情報などの機能とネイティブに統合されます。 古いオペレーティング システムでは、耐フィッシング パスワードレス認証をサポートするために、FIDO2 セキュリティ キーなどの外部認証子が必要になる場合があります。

詳細については、 [Microsoft Entra ID に対する FIDO2 のサポートについて理解を深めます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility)。 [フィッシングに強いパスワードレス ブック (プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication#driving-readiness-with-the-phishing-resistant-passwordless-workbook-preview) を使用して、テナント内のデバイスの準備状況を把握できます。

### フィッシング耐性向上のプロセス

フィッシング詐欺に強い資格情報の展開の一環として、ユーザーのオンボード方法、移植可能な資格情報とローカル資格情報の取得方法、および組織全体でフィッシングに対する耐性のある資格情報の適用方法を検討する必要があります。

[Image: 計画プロセスの最初の 3 つのフェーズを示す図。]

### 耐フィッシング認証情報をユーザーに登録する

耐フィッシング パスワードレスの展開プロジェクトで最初に行う重要なエンドユーザー向けアクティビティは、認証情報の登録とブートストラップです。 このセクションでは、**移植可能**と**ローカル**の認証情報のロールアウトについて説明します。

次の表では、さまざまな種類の資格情報と、Microsoft Entra ID で構成できる関連する認証方法を示します。

| 認証情報 | 説明 | メリット | 認証方法 |
| --- | --- | --- | --- |
| **移植可能** | [デバイスをまたいで](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey-authenticator)使用できます。 **移植可能**な資格情報を使用すると、別のデバイスにサインインすることや、他のデバイスに認証情報を登録することができます。 | デバイス間で使用でき、多くのシナリオで耐フィッシング認証を提供できるため、ほとんどのユーザーにとって最重要で登録するべき認証情報のタイプです。 | - 同期されたパスキー<br>- Authenticator の認証キー<br>- FIDO2 セキュリティキー<br>- 証明書ベースの認証 (スマート カード) |
| **ローカル** | 外部ハードウェアに依存することなく、 **ローカル** 資格情報を使用してデバイスで認証できます。 | ローカル資格情報は、ユーザーが Face ID や Windows Hello for Business の顔/指紋/PIN などのデバイス独自のロック解除ジェスチャを使用して正常に認証するためにデバイスを離れる必要がないため、優れたユーザー エクスペリエンスを提供します。 | - Windows Hello for Business<br>- Windows での Microsoft Entra パスキー<br>- Mac用プラットフォームSSO<br>- 証明書ベースの認証 |

- *新しいユーザー*の場合、登録とブートストラップのプロセスでは、既存のエンタープライズ資格情報なしでユーザーを取得し、その ID を検証します。 これにより、最初の移植可能な認証情報がブートストラップされ、その移植可能な認証情報を使用して、各コンピューティング デバイス上の他のローカル認証情報がブートストラップされます。 登録後、管理者は [Microsoft Entra ID のユーザーに対してフィッシングに対する耐性のある認証を適用](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-deploy-phishing-resistant-passwordless-authentication#step-4-enforcement-of-phishing-resistance-on-resources)できます。
- *既存のユーザー*の場合は、既存のデバイスでフィッシングに対するパスワードレスを登録するか、既存の MFA 資格情報を使用してフィッシングに対する耐性のあるパスワードレス資格情報をブートストラップする必要があります。

最終的な目標は、両方の種類のユーザーで同じです。ほとんどのユーザーは、少なくとも 1 つの **ポータブル** 資格情報と、各コンピューティング デバイス上の **ローカル** 資格情報を持っている必要があります。

注

ユーザーには少なくとも 2 つの認証方法が登録されていることを常にお勧めします。 これにより、デバイスの紛失や盗難などによりメインのメソッドに問題が発生した場合でも、ユーザーはバックアップのメソッドを利用できるようになります。 たとえば、ユーザーがパスキーを登録し、ワークステーションに Windows Hello for Business などのローカル資格情報を登録することをお勧めします。

#### 手順 1: ID 検証

新入社員など、自分の身元を証明していないリモート ユーザーにとって、エンタープライズ オンボーディングは大きな課題です。 適切な ID 検証がないと、組織は、意図したユーザーをオンボードしていることを完全に確認できません。 Microsoft Entra の検証済み ID は、高保証の ID 検証を提供できます。 組織は ID 検証パートナー (IDV) と連携して、オンボード プロセスで新しいリモート ユーザーの ID を確認できます。 ユーザーの政府発行 ID を処理した後、IDV はユーザーの ID を確認する検証済み ID を提供できます。 新しいユーザーは、この ID を確認する検証済み ID を採用組織に提示して信頼を確立し、組織が適切なユーザーをオンボードしていることを確認します。 組織は、顔照合レイヤーを検証に追加する Microsoft Entra 検証済み ID を使用して Face Check を追加し、信頼されたユーザーがその時点で ID を確認する検証済み ID を提示していることを確認できます。

校正プロセスを通じて身元を確認した後、新入社員には、最初のポータブル資格情報のブートストラップに使用できる一時的なアクセス パス (TAP) が付与されます。

Microsoft Entra Verified ID のオンボーディングと TAP 発行を有効にするには、次のガイドを参照してください。

- [ID 検証を使用して新しいリモートの従業員をオンボードする](https://learn.microsoft.com/ja-jp/entra/verified-id/remote-onboarding-new-employees-id-verification)
- [Microsoft Entra 検証済み ID で Face Check を使用して、大規模な](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) での高保証検証のロックを解除する
- [一時アクセス パス ポリシーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#enable-the-temporary-access-pass-policy)

Microsoft Entra Verified ID のライセンスの詳細については、次のリンクを参照してください。

- [Microsoft Entra Verified ID での顔認証の価格](https://learn.microsoft.com/ja-jp/entra/verified-id/verified-id-pricing)
- [Microsoft Entra のプランと価格](https://www.microsoft.com/security/business/microsoft-entra-pricing)

組織によっては、ユーザーをオンボードして最初の認証情報を発行するために、Microsoft Entra Verified ID 以外の方法を選択する場合もあります。 このような組織には、引き続き TAP を使用すること、またはユーザーがパスワードなしでオンボードできるようにする別の方法を使用することを、マイクロソフトはおすすめします。 たとえば、[Microsoft Graph API を使用して FIDO2 セキュリティ キーをプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#provision-fido2-security-keys-using-microsoft-graph-api-preview)できます。

#### 手順 2: 移植可能な資格情報をブートストラップする

既存のユーザーを耐フィッシング パスワードレス認証情報にブートストラップするには、まず、ユーザーが従来の MFA に既に登録されているかどうかを特定します。 従来の MFA 方法が登録されているユーザーは、耐フィッシング パスワードレスの登録ポリシーの対象とすることができます。 従来の MFA を使用して、最初の移植可能な耐フィッシング認証情報を登録し、必要に応じてローカル認証情報の登録に進むことができます。 Microsoft Entra Verified ID 統合を使用して、一時アクセス パス (TAP) を使用してフィッシングに強い認証方法を登録することをお勧めします。

MFA を持たない新しいユーザーまたはユーザーの場合は、ユーザーに TAP を発行するプロセスを実行します。 TAP の発行は、新規ユーザーに最初の認証情報を与えるのと同じ方法で、または Microsoft Entra Verified ID 統合を使用して行えます。 ユーザーが TAP を取得することで、最初の耐フィッシング認証情報をブートストラップする準備が整います。

ユーザーの最初のパスワードレス認証情報は、他のコンピューティング デバイスでの認証に使用できる移植可能な認証情報であることが重要です。 たとえばパスキーは、iOS 電話でローカルに認証することに使用できますが、クロスデバイス認証フローを使用して Windows PC で認証するために使用することもできます。 このクロスデバイス機能を使用すると、Microsoft Entra ID と [Windows 用 Web サインイン](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/web-sign-in)に参加しているデバイスを使用する場合に、Windows PC で Windows Hello for Business をブートストラップするためにポータブル パスキーを使用できます。

次の表に、さまざまなペルソナに推奨される移植可能な資格情報を示します。

| ユーザー ペルソナ | おすすめの移植可能な認証情報 | 代替の移植可能な認証情報 |
| --- | --- | --- |
| 管理者と厳しく規制されたユーザー | FIDO2 セキュリティキー | Microsoft Authenticator のパスキー、証明書ベースの認証 (スマート カード) |
| その他のユーザー | 同期されたパスキー | FIDO2 セキュリティ キー、Microsoft Authenticator アプリのパスキー |

パスキー認証資格情報のスコープは、 [パスキー プロファイル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)を使用して特定のユーザー グループに設定できます。 推奨されるポータブル資格情報が選択された各ペルソナに対してパスキー プロファイルを設定する必要があります。

次のガイダンスを使用して、組織の関連するユーザー ペルソナに対して推奨される代替の移植可能な認証情報を有効にします。

| メソッド | ガイダンス |
| --- | --- |
| FIDO2 セキュリティキー | - FIDO2 セキュリティ キーは、Microsoft Entra ID で有効にする必要があります。 [FIDO2 セキュリティ キーは、認証方法ポリシーで有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)ことができます。<br>- ユーザーに代わって Microsoft Entra ID プロビジョニング API にキーを登録することを検討してください。 詳細については、「[Microsoft Graph API を使用して FIDO2 セキュリティ キーをプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#provision-fido2-security-keys-using-microsoft-graph-api-preview)」を参照してください。 |
| 同期されたパスキー | - 同期されたパスキーは、Microsoft Entra ID で有効にする必要があります。 [認証方法ポリシーで FIDO2 セキュリティ キーを有効にすることができます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)<br>- ユーザーは、Apple キーチェーンと Google クラウドまたはサード パーティのパスキー マネージャーによって管理される同期されたパスキーを使用できます |
| Microsoft Authenticator のパスキー | - Microsoft Authenticator のパスキーは、Microsoft Entra ID で有効にする必要があります。 [認証方法ポリシーで FIDO2 セキュリティ キーを有効にすることができます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)<br>- ユーザーは Microsoft Authenticator アプリに直接サインインして、アプリでパスキーをブートストラップします。<br>- ユーザーは TAP を使用して、iOS または Android デバイスで直接 Microsoft Authenticator にサインインできます。 [Android または iOS デバイスの Authenticator にパスキーを登録する。](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-authenticator) |
| スマート カード/証明書ベースの認証 (CBA): | - 証明書ベースの認証は、パスキーやその他のメソッドよりも設定が複雑です。 必要な場合のみ使用を検討してください。<br>- [Microsoft Entra 証明書ベースの認証を設定する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-certificate-based-authentication)。<br>- ユーザーが多要素認証を間違いなく完了してサインインできるように、オンプレミス PKI ポリシーと Microsoft Entra ID CBA ポリシーを設定してください。 通常、この設定にはスマート カード ポリシー オブジェクト識別子 (OID) と、必要に応じたアフィニティ バインディングの設定が必要です。 より高度な CBA 設定については、「[認証バインド ポリシーの概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-technical-deep-dive#authentication-binding-policy)」を参照してください。 |

#### 手順 3: ローカル資格情報のブートストラップ

ユーザーが定期的に作業している各デバイスには、ユーザーに可能な限りスムーズなユーザー エクスペリエンスを提供するために、ローカルで使用可能な資格情報を持っていることをお勧めします。 ローカルで使用できる資格情報は、ユーザーが複数のデバイスを使用する必要がなく、ユーザーがデバイスのロック解除ジェスチャを使用して認証するため、認証に必要な時間を短縮します。

ユーザーがポータブル資格情報を取得したら、ローカル資格情報をブートストラップするために使用できます。これにより、ユーザーは自分が所有している可能性がある他のデバイス間でフィッシングに対する耐性のある資格情報をネイティブに使用できます。

注

デバイスを共有するユーザーは、Windowsまたは移植可能な資格情報でのみ、Microsoft Entraパスキーを使用する必要があります。

次の表を使用して、各ユーザーペルソナに対して優先されるローカル資格情報の種類を決定します。

| ユーザー ペルソナ | おすすめのローカル認証情報 - Windows | おすすめのローカル認証情報 - macOS | おすすめのローカル認証情報 - iOS | おすすめのローカル認証情報 - Android | おすすめのローカル認証情報 - Linux |
| --- | --- | --- | --- | --- | --- |
| 管理者と厳しく規制された作業者 | Windows Hello for Business、Windows での Microsoft Entra パブリック キー、または CBA | プラットフォーム SSO セキュア エンクレーブ キーまたは CBA | Microsoft Authenticator または CBA のパスキー | Microsoft Authenticator または CBA のパスキー | N/A (代わりにスマート カードを使用する) |
| 非管理者 | Windows Hello for Business、Windows での Microsoft Entra パスキー | プラットフォーム シングル サインオン (SSO) セキュア エンクレーブ キー | 同期されたパスキー | 同期されたパスキー | N/A (代わりに移植可能な認証情報を使用する) |

次のガイダンスを使用して、組織の関連するユーザー ペルソナに対して、環境内で推奨されるローカル認証情報を有効にします。

| メソッド | ガイダンス |
| --- | --- |
| Windows Hello for Business | - Cloud Kerberos Trust メソッドを使用して、Windows Hello for Business を展開します。 詳細については「[Cloud Kerberos Trust の展開ガイド](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/deploy/hybrid-cloud-kerberos-trust?tabs=intune)」を参照してください。 Cloud Kerberos Trust メソッドは、ユーザーが オンプレミスの Active Directory から Microsoft Entra ID に同期されるすべての環境に適用されます。 これは、Microsoft Entra 参加済みまたは Microsoft Entra ハイブリッド参加済みの PC 上の同期済みユーザーを支援します。<br>- Windows Hello for Business は、PC 上の各ユーザーが、自分自身としてその PC にサインインしている場合しか使用しないようにするべきです。 共有ユーザー アカウントを使用するキオスク デバイスでは使用しないでください。<br>- Windows Hello for Business では、デバイスあたり最大 10 人のユーザーがサポートされます。 共有デバイスでより多くのユーザーをサポートする必要がある場合は、セキュリティ キーなどの移植可能な認証情報を代わりに使用します。<br>- 生体認証は省略可能ですが、推奨されます。 詳細については、「[ユーザーによる Windows Hello for Business のプロビジョニングと使用について準備する](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/deploy/prepare-users)」を参照してください。 |
| Windows での Microsoft Entra パスキー | - ユーザーは Windows Hello (顔、指紋、または PIN) で認証されます<br>- ユーザーは、Microsoft Entra参加または登録されていないデバイス上のWindowsでMicrosoft Entraパスキーを使用できます<br>- ユーザーは、各アカウントが独自のパスキーを登録して、同じ Windows デバイス上の複数の Microsoft Entra アカウントにサインインできます。<br>- Windowsのパスキー Microsoft Entraデバイスバインドされており、デバイス間で同期されません。各デバイスには、Microsoft Entra アカウントごとに個別の登録が必要です。 |
| macOS のプラットフォーム資格情報 | - macOS のプラットフォーム資格情報では、3 つの異なるユーザー認証方法 (セキュリティで保護されたエンクレーブ キー、スマート カード、パスワード) がサポートされています。 セキュア エンクレーブ キー メソッドを展開して、Windows Hello for Business を Mac にミラーリングします。<br>- macOS のプラットフォーム資格情報では、Mac がモバイル デバイス管理 (MDM) に登録されている必要があります。 Intune の具体的な手順については、「 [Microsoft Intune で macOS デバイスのプラットフォーム資格情報を構成](https://learn.microsoft.com/ja-jp/mem/intune/configuration/platform-sso-macos)する」を参照してください。<br>- Mac で別の MDM サービスを使用する場合は、MDM ベンダーのドキュメントを参照してください。 |
| Microsoft Authenticator のパスキー | - Microsoft Authenticator でパスキーをブートストラップするには、同じデバイス登録オプションを使用します。<br>- ユーザーは TAP を使用して、iOS または Android デバイスで直接 Microsoft Authenticator にサインインする必要があります。<br>- 認証方法ポリシーで、Microsoft Entra ID でパスキーを有効にする必要があります。 詳細については、「[Microsoft Authenticator でパスキーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey)」を参照してください。<br>- Android または iOS デバイスの Microsoft Authenticator アプリにパスキーを登録します。 |

#### ペルソナ固有の考慮事項

各ペルソナ内には、独自の課題と考慮事項を持つ特定のロール機能が存在する場合があります。 組織内の特定のロールに対する特定のガイダンスを含む次の表を検討できます。

| ペルソナ | ロールの例 |
| --- | --- |
| 管理者 | - [管理者と厳しく規制された作業者](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-persona-phishing-resistant-passwordless-authentication#highly-regulated-workers)<br>- IT 開発 |
| 管理者以外 | - [インフォメーション ワーカー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-persona-phishing-resistant-passwordless-authentication#information-workers)<br>- [フロントライン ワーカー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-persona-phishing-resistant-passwordless-authentication#frontline-workers) |

### 耐フィッシング認証情報の使用を促進する

この手順では、ユーザーが耐フィッシング認証情報を簡単に導入できるようにするための方法について説明します。 展開戦略をテストし、ロールアウトの計画を立て、エンド ユーザーに計画を伝える必要があります。 次に、組織全体で耐フィッシング認証情報を実施する前に、レポートを作成して進行状況を監視することができます。

#### テスト展開の戦略

前の手順で作成した展開戦略は、一連のテスト ユーザーとパイロット ユーザーでテストすることを、マイクロソフトはおすすめします。 このフェーズには、次の手順が記載されます。

- テスト ユーザーと早期導入者の一覧を作成します。 これらのユーザーは、管理者だけでなく、サポートされているデバイスの種類を使用して、異なるユーザー ペルソナを表す必要があります。
- Microsoft Entra ID グループを作成し、テスト ユーザーをグループに追加します。
- Microsoft Entra ID で [認証方法ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage)を有効にし、テスト グループの範囲を有効にしているメソッドに設定します。
- [認証方法活動記録](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity)レポートを使用して、パイロット ユーザーの登録ロールアウトを測定します。
- 条件付きアクセス ポリシーを作成して、オペレーティング システムの種類ごとにフィッシングに強いパスワードレス資格情報の使用を強制し、パイロット グループを対象にします。
- [Azure Monitor と Workbooks](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-workbooks) を使用して、実施の成功を測定します。
- ロールアウトの成功に関するフィードバックをユーザーから収集します。

#### ロールアウト戦略を計画する

使用の促進は、展開の準備が最も整っているユーザー ペルソナに基づいて行うことを、マイクロソフトはおすすめします。 通常、これは管理者によるパイロットを最初に行い、次に管理者以外のユーザー グループに広く展開することを意味しますが、これは組織のニーズに応じて変わる可能性があります。

次のセクションを使用して、各ペルソナ グループのエンド ユーザー通信を作成し、パスキー登録機能のスコープとロールアウトを行い、ロールアウトの進行状況を追跡するためのユーザーレポートと監視を行います。

#### Phishing-Resistant パスワードレス ワークブックを使用した準備の向上 (プレビュー)

組織は、必要に応じて、Microsoft Entra ID サインイン ログを [Azure Monitor](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs) にエクスポートして、長期的な保有、脅威ハンティング、その他の目的でエクスポートすることもできます。 Microsoft は、Azure Monitor のログを持つ組織が、フィッシングに強いパスワードレスデプロイのさまざまなフェーズを支援するために使用できる [ブック](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-workbooks) をリリースしました。 Phishing-Resistant パスワードレス ブックには、 https://aka.ms/PasswordlessWorkbook でアクセスできます。 ***Phishing-Resistant パスワードなしデプロイメント (プレビュー)*** というタイトルのワークブックを選択します。

[Image: Microsoft Entra ID のさまざまなワークブックのスクリーンショット。]

ワークブックには、次の 2 つの主要なセクションがあります。

1. 登録準備フェーズ
2. 強制準備フェーズ

##### 登録準備フェーズ

[登録の準備フェーズ] タブを使用して、テナントのサインイン ログを分析し、登録の準備ができているユーザーと登録をブロックできるユーザーを決定します。 たとえば、[登録準備フェーズ] タブでは、OS プラットフォームとして iOS を選択し、準備状況を評価する資格情報の種類として Microsoft Authenticator でパスキーを選択できます。 次に、ワークブックのビジュアライゼーションをクリックして、登録に問題があると予想されるユーザーをフィルタリングし、リストをエクスポートできます。

[Image: Phishing-Resistant パスワードレス ブックの登録フェーズのスクリーンショット。]

ブックの [登録準備フェーズ] タブは、次のオペレーティング システムと資格情報の準備状況を評価するのに役立ちます。

- ウィンドウズ
    - Windows Hello for Business
    - FIDO2 セキュリティ キー
    - Certificate-Based 認証/スマート カード
- macOS
    - プラットフォーム SSO セキュア エンクレーブ キー
    - FIDO2 セキュリティ キー
    - Certificate-Based 認証/スマート カード
- iOS
    - 同期されたパスキー
    - FIDO2 セキュリティ キー
    - Microsoft Authenticator のパスキー
    - Certificate-Based 認証/スマート カード
- アンドロイド
    - 同期されたパスキー
    - FIDO2 セキュリティ キー
    - Microsoft Authenticator のパスキー
    - Certificate-Based 認証/スマート カード

エクスポートされた各リストを使用して、登録に問題がある可能性があるユーザーをトリアージします。 登録の問題への対応には、ユーザーによるデバイスの OS バージョンのアップグレード、古くなったデバイスの交換、優先オプションが有効でない代替資格情報の選択が含まれます。 たとえば、組織は、同期されたパスキーを使用できない Android 13 ユーザーに物理 FIDO2 セキュリティ キーを提供することを選択できます。

同様に、登録準備レポートを使用して、 全体的なロールアウト戦略に合わせて、登録通信とキャンペーンを開始する準備ができているユーザーの一覧を作成するのに役立ちます。

##### 強制準備フェーズ

ユーザーがフィッシング耐性のみの認証の準備ができたら、フィッシングに対する耐性のある認証を適用できます。つまり、ポリシー内のリソースにアクセスするには、フィッシングに対する耐性のある資格情報を使用して MFA を実行する必要があります。

強制準備フェーズの最初の手順は、Report-Only モードで条件付きアクセス ポリシーを作成することです。 このポリシーにより、フィッシング詐欺耐性のある適用スコープにユーザーやデバイスを配置した場合、アクセスがブロックされたかどうかに関するデータがサインインログに記録されます。 次の設定を使用して、テナントに新しい条件付きアクセス ポリシーを作成します。

| 設定 | 価値 |
| --- | --- |
| ユーザー/グループの割り当て | ブレーク グラス アカウントを除くすべてのユーザー |
| アプリ割り当て | すべてのリソース |
| 制御の許可 | 認証強度を要求する - フィッシングに対する耐性のある MFA |
| ポリシーを有効にする | レポート専用 |

登録キャンペーンを開始する前に、ロールアウトのできるだけ早い段階でこのポリシーを作成してください。 これにより、ポリシーが適用された場合に、どのユーザーとサインインがポリシーによってブロックされたかを示す適切な履歴データセットが確実に作成されます。

次に、ワークブックを使用して、適用の準備ができているユーザーとデバイスのペアを分析します。 適用の準備ができているユーザーの一覧をダウンロードし、適用ポリシーに合わせて作成されたグループに追加 します。 まず、ポリシー フィルターで読み取り専用の条件付きアクセス ポリシーを選択します。

[Image: レポート専用の条件付きアクセス ポリシーが選択されている Phishing-Resistant パスワードレス ブックの強制フェーズのスクリーンショット。]

このレポートには、各デバイス プラットフォームでフィッシングに対するパスワードレス要件を正常に通過できたユーザーの一覧が表示されます。 各リストをダウンロードし、デバイス プラットフォームに合わせた適用グループに適切なユーザーを配置します。

[Image: Phishing-Resistant パスワードレス ブックの適用準備ができているユーザーの一覧の強制フェーズのスクリーンショット。]

各適用グループにほとんどのユーザーまたはすべてのユーザーが含まれる時点に達するまで、このプロセスを時間の経過と同時に繰り返します。 最終的には、レポート専用ポリシーを有効にして、テナント内のすべてのユーザーとデバイス プラットフォームに適用を提供できるようになります。 この完了状態に達したら、各デバイス OS の個々の適用ポリシーを削除して、必要な条件付きアクセス ポリシーの数を減らすことができます。

###### 適用の準備ができていないユーザーを調査する

[ ***さらにデータ分析*** ] タブを使用して、特定のユーザーがさまざまなプラットフォームで適用する準備ができていない理由を調査します。 ***[ポリシーを満たしていない]*** チェックボックスをオンにして、レポート専用の条件付きアクセス ポリシーによってブロックされていた可能性のあるユーザー サインインにデータをフィルター処理します。

[Image: Phishing-Resistant パスワードレス ワークブックの [さらにデータを分析] タブにおける適用フェーズのスクリーンショット。]

このレポートで提供されるデータを使用して、ブロックされたユーザー、使用していたデバイス オペレーティング システム、使用していたクライアント アプリの種類、アクセスしようとしているリソースを特定します。 このデータは、ユーザーをさまざまな修復または登録アクションの対象にするのに役立ちます。これにより、ユーザーを効果的に適用のスコープに移動できます。

#### エンド ユーザー コミュニケーションを計画する

マイクロソフトはエンド ユーザー向けのコミュニケーション テンプレートを提供しています。 [認証ロールアウト資料](https://www.microsoft.com/download/details.aspx?id=57600) には、フィッシングに強いパスワードレス認証の展開についてユーザーに通知するカスタマイズ可能な電子メール テンプレートが含まれています。 次のテンプレートを使用して、耐フィッシング パスワードレス展開について理解できるように、ユーザーとのコミュニケーションを行います。

- [ヘルプデスク用のパスキー](https://download.microsoft.com/download/1/4/E/14E6151E-C40A-42FB-9F66-D8D374D13B40/Passkey_Helpdesk.docx)
- [近日公開予定のパスキー](https://download.microsoft.com/download/1/4/E/14E6151E-C40A-42FB-9F66-D8D374D13B40/Passkeys%20coming%20soon.docx)
- [Authenticator でパスキーを登録する](https://download.microsoft.com/download/1/4/E/14E6151E-C40A-42FB-9F66-D8D374D13B40/Register%20for%20Authenticator%20App%20Passkey.docx)
- [Authenticator でパスキーを登録するためのリマインダー](https://download.microsoft.com/download/1/4/E/14E6151E-C40A-42FB-9F66-D8D374D13B40/Reminder%20to%20register%20for%20Authenticator%20App%20Passkey.docx)

できるだけ多くのユーザーを捉えられるように、コミュニケーションは繰り返し行う必要があります。 たとえば、組織では、次のようなパターンを使用して、さまざまなフェーズとタイムラインのコミュニケーションを行うことを選択できます。

1. 実施まで 60 日: 耐フィッシング認証方法の価値を伝え、ユーザーに積極的に登録することを促します
2. 適用まで残り 45 日: メッセージの再通知
3. 実施まで 30 日: 30 日後に耐フィッシングの実施が始まることを伝え、ユーザーに積極的に登録することを促します
4. 実施まで 15 日: メッセージを繰り返し、ヘルプ デスクへの連絡方法を通知します
5. 実施まで 7 日: メッセージを繰り返し、ヘルプ デスクへの連絡方法を通知します
6. 実施まで 1 日: 24 時間後に実施されることを通知し、ヘルプ デスクへの連絡方法を通知します

Microsoftでは、メール以外のチャネルを介してユーザーと通信することをお勧めします。 その他のオプションとしては、Microsoft Teamsメッセージ、休憩室のポスター、選ばれた従業員が同僚にプログラムを推奨するトレーニングを受けるチャンピオン プログラムなどがあります。

#### レポートと監視

前に説明した Phishing-Resistant パスワードレスワークブック を使用して、ロールアウトの監視やレポートを支援してください。 さらに、以下で説明するレポートを使用するか、フィッシング耐性のあるパスワードレス ワークブックを使用できない場合は、これらのレポートを参照してください。

Microsoft Entra ID レポート ([認証方法アクティビティ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity)や[Microsoft Entra 多要素認証のサインイン イベント詳細](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-reporting)) は、導入の測定と促進に役立つ技術的およびビジネス上の分析情報を提供します。

認証方法アクティビティ ダッシュボードから、登録と使用状況を表示できます。

- **登録**には、耐フィッシング パスワードレス認証や、その他の認証方法を利用できるユーザーの数が表示されます。 ユーザーが登録した認証方法と、各方法の最近の登録を示すグラフを表示できます。
- **使用**は、サインインに使用された認証方法を表示します。

ビジネスおよびテクニカル アプリケーションのオーナーは、組織の要件に基づいてレポートを所有および受信する必要があります。

- 認証方法の登録活動記録レポートを使用して、耐フィッシング パスワードレス認証情報のロールアウトを追跡します。
- 認証方法のサインイン アクティビティ レポートとサインイン ログを使用して、フィッシングに強いパスワードレス資格情報のユーザー導入を追跡します。
- [サインイン活動記録レポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)を使用すると、さまざまなアプリケーションへのサインインに使用された認証方法を追跡できます。 ユーザー行を選択します。認証方法とそれに対応するサインイン アクティビティを表示するには、[認証の **詳細]** を選択します。

Microsoft Entra ID では、次の条件では監査ログにエントリが追加されます。

- 管理者が認証方法を変更した場合。
- ユーザーが、Microsoft Entra ID 内で資格情報に対して何らかの種類の変更を行った場合。

Microsoft Entra ID では、ほとんどの監査データが 30 日間保持されます。 監査、傾向分析やその他のビジネス ニーズに応じて、保持期間を長くすることをおすすめします。

Microsoft Entra 管理センターまたは API の監査データにアクセスし、解析システムにダウンロードします。 データ保持期間を長くする必要がある場合は、Microsoft Sentinel、Splunk、Sumo Logic などのセキュリティ情報イベント管理 (SIEM) ツールでログをエクスポートして実行します。

#### ヘルプ デスクチケットのボリュームを監視する

IT ヘルプ デスクは、デプロイがどの程度進んでいるかについて非常に重要なシグナルを提供できるため、耐フィッシング パスワードレス展開を実行するときは、ヘルプ デスク チケットの量を追跡することを、マイクロソフトはおすすめします。

ヘルプ デスクチケットの量が増えるほど、展開、ユーザー コミュニケーション、実施アクションのペースを遅くする必要があります。 チケットの量が減ると、これらのアクティビティのペースを再度上げることができます。 このアプローチを使用するには、ロールアウト計画の柔軟性を維持する必要があります。

たとえば、特定の日付ではなく日付の範囲が設定されたウェーブで展開と実施を実行するようにします。

1. 6 月 1 日から 15 日: ウェーブ 1 コーホートの登録の展開とキャンペーン
2. 6 月 16 日から 30 日:ウェーブ 2 コーホートの登録の展開とキャンペーン
3. 7 月 1 日から 15 日: ウェーブ 3 コーホートの登録の展開とキャンペーン
4. 7 月16 日から 31 日: Wave 1 コホートの適用開始
5. 8 月 1 日から 15 日: Wave 2 コーホートの適用開始
6. 8月16日から31日: ウェーブ3コホートの適用を有効化

これらの異なるフェーズを実行する際に、ヘルプ デスク チケットを開いた量に従い速度を低下させ、量が落ち着いたら再開することが必要になる場合があります。 この戦略を実行するには、ウェーブごとに Microsoft Entra ID セキュリティ グループを作成し、各グループをポリシーに一度に 1 つずつ追加することを、マイクロソフトはおすすめします。 このアプローチは、サポート チームに過度の負荷を与えることを回避するのに役立ちます。

### サインインに対して耐フィッシング メソッドを実施する

耐フィッシング パスワードレス展開の最終フェーズでは、耐フィッシング認証情報の使用を実施します。

[Image: デプロイの適用フェーズを示す図。]

#### 手順 4: リソースに対するフィッシング詐欺対策の適用

Microsoft Entra ID でフィッシングに対する耐性のある資格情報を適用する主なメカニズムは、 [条件付きアクセス認証の強度です](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strengths)。 ユーザー/デバイス ペアの方法論に基づいて各ペルソナに実施するアプローチを、マイクロソフトはおすすめしています。 たとえば、施行のロールアウトは次のパターンに従う可能性があります。

1. Windows および iOS の管理者
2. macOS および Android の管理者
3. Windows および macOS 上の他のユーザー
4. iOS および Android 上の他のユーザー

テナントからのサインイン データを使用して、すべてのユーザーとデバイスのペアのレポートを作成することを、マイクロソフトはおすすめします。 [Azure Monitor や Workbooks](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-workbooks) などのクエリ ツールを使用できます。 少なくとも、これらのカテゴリに一致するすべてのユーザーとデバイスのペアを特定してみてください。

前に解説された Phishing-Resistant パスワードレスワークブック を使用して、可能であれば適用フェーズを支援します。

ユーザーごとに、作業に定期的に使用するオペレーティング システムのリストを作成します。 そのユーザー/デバイス ペアに対する耐フィッシング サインイン実施の準備状況に、リストをマッピングします。

| OS の種類 | 実施の準備完了 | 実施の準備ができていない |
| --- | --- | --- |
| ウィンドウズ | 10 以上 | 8.1 およびそれ以前、Windows Server |
| iOS | 17 以降 | 16 以前 |
| Android | 14 以降 | 13 以前 |
| macOS | 13以上 (Ventura) | 12 以前 |
| VDI | 条件次第^1^ | 条件次第^1^ |
| その他 | 条件次第^1^ | 条件次第^1^ |

^1^デバイスのバージョンが実施準備ができていないユーザー/デバイスの各ペアについて、フィッシング耐性を強化する必要性にどのように対処するかを特定します。 古いオペレーティング システム、仮想デスクトップ インフラストラクチャ (VDI)、Linux、その他のオペレーティング システムについては、次のオプションを検討します。

- 外部ハードウェアを使用して耐フィッシングを実施する – FIDO2 セキュリティ キー
- 外部ハードウェアを使用して耐フィッシングを実施する - スマート カード
- リモート認証情報としてのパスキーを使用して、クロスデバイス認証フローでフィッシング耐性を強化する
- RDP トンネル内のリモート認証情報を使用して耐フィッシングを実施する (特に VDI の場合)

重要なタスクは、特定のプラットフォームでどのユーザーとペルソナが実施の準備ができているか、データを通して測定することです。 「被害の拡大を食い止める」ために、適用可能な状態にあるユーザー/デバイス ペアから適用を開始し、環境内でフィッシングに悪用可能な認証の発生を減らします。

次に、ユーザー/デバイス ペアに準備作業が必要な場合ついて、他のシナリオに進みます。 組織全体に耐フィッシング認証が実施されるまで、ユーザー/デバイス ペアのリストを通して作業を進めます。

Microsoft Entra ID グループのセットを作成して、実施を段階的にロールアウトします。 ウェーブ ベースのロールアウト アプローチを使用した場合は、前の手順のグループを再利用します。

#### 条件付きアクセス ポリシーの推奨される適用

特定の条件付きアクセス ポリシーで各グループを対象にします。 このアプローチは、ユーザー/デバイス ペアによって実施の管理策を段階的にロールアウトするのに役立ちます。

| Policy | ポリシーが対象とするグループ名 | ポリシー – デバイス プラットフォームの条件 | ポリシー – 許可の管理策 |
| --- | --- | --- | --- |
| 1 | フィッシング対策としてパスワードレスに対応しているWindowsユーザー | ウィンドウズ | 認証の強度を要求 - フィッシング耐性がある多要素認証 (MFA) |
| 2 | macOS の耐フィッシング機能に対応するパスワードレス認証対応ユーザー | macOS | 認証の強度を要求 - フィッシング耐性がある多要素認証 (MFA) |
| 3 | iOS の耐フィッシング パスワードレスに対応するユーザー | iOS | 認証の強度を要求 - フィッシング耐性がある多要素認証 (MFA) |
| 4 | Android の耐フィッシング パスワードレスに対応するユーザー | Android | 認証の強度を要求 - フィッシング耐性がある多要素認証 (MFA) |
| 5 | その他のパスワードを使わない耐フィッシング対応のユーザー | Windows、macOS、iOS、Android を除くすべて | 認証の強度を要求 - フィッシング耐性がある多要素認証 (MFA) |

それぞれのデバイスとオペレーティング システムについて準備ができているか、またはその種類のデバイスを持っていないかを判定して、各ユーザーを各グループに追加します。 ロールアウトの終わりには、すべてのユーザーがいずれかのグループに属している必要があります。

### パスワードレス ユーザーのリスクに対応する

Microsoft Entra ID 保護は、組織が ID ベースのリスクを検出、調査、修復するのために役立ちます。 Microsoft Entra ID 保護は、耐フィッシング パスワードレス認証情報の使用に切り替えた後でも、ユーザーにとって重要で有用な検出結果を提供します。 たとえば、耐フィッシング ユーザーに関連する検出結果には、次のようなものがあります。

- 匿名 IP アドレスからのアクティビティ
- ユーザーに対する管理者確認済みのセキュリティ侵害
- 異常なトークン
- 悪意のある IP アドレス
- Microsoft Entra の脅威インテリジェンス
- 疑わしいブラウザー
- 中間攻撃者
- プライマリ更新トークン (PRT) へのアクセス試行の可能性
- その他: [riskEventType にマッピングされたリスク検出数](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-identity-protection-risks)

Microsoft Entra ID 保護ユーザーが耐フィッシング パスワードレス ユーザーを保護するために、次のアクションを実行することを、マイクロソフトはおすすめします。

1. Microsoft Entra ID 保護展開ガイダンスを確認する: [ID 保護の展開を計画する](https://learn.microsoft.com/ja-jp/entra/id-protection/how-to-deploy-identity-protection)
2. リスク ログを SIEM にエクスポートするように設定する
3. 中程度の**ユーザー**リスクを調査して対処する
4. リスクの高いユーザーをブロックするように条件付きアクセス ポリシーを構成する

Microsoft Entra ID 保護を展開した後は、[条件付きアクセス トークン保護](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-token-protection)の使用を検討してください。 ユーザーが耐フィッシング パスワードレス認証情報でサインインするにつれ、攻撃と検出が進化し続けます。 たとえば、ユーザーの認証情報を簡単にフィッシングできなくなった場合、攻撃者はユーザー デバイスからトークンを流出させる試みに移行する可能性があります。 トークン保護は、発行先のデバイスのハードウェアにトークンをバインドすることで、このリスクの軽減に役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-enable-authenticator-passkey"} -->
## Authenticator での Microsoft Entra ID のパスキーの有効化とサポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey
- Summary: Microsoft Entra ID の Microsoft Authenticator におけるパスキーに関する、Authenticator 固有の要件、構成、トラブルシューティングについて説明します。

この記事では、Microsoft Entra ID の Microsoft Authenticator におけるパスキーに関する、Authenticator 固有の要件と構成について説明します。

この記事の手順に従う前に、パスキーを有効にし、パスキー プロファイルを作成します。 手順については、「[Microsoft Entra IDでパスキー (FIDO2) を有効にする」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)を参照してください。

### Authenticator におけるパスキーの前提条件

- 認証方法を構成するための少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可を持つアカウント。
- Microsoft Entra 管理センターの[認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#enable-passkey-profiles)にある**Passkey (FIDO2)**ポリシーで、**パスキーによるサインインを有効にする**必要があります。
- Android 14 以降または iOS 17 以降。
- クロスデバイス登録と認証の場合:

    - 両方のデバイスでBluetoothとアクティブなインターネット接続が有効になっていることを確認します。 組織でBluetoothの使用が制限されている場合は、 [passkey 対応 FIDO2 認証子と排他的にペアリングするBluetoothを許可](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments) して、クロスデバイス パスキーのサインインと登録を許可できます。 組織では、デバイス間の登録と認証を有効にするために、次の表のエンドポイントへの接続を許可する必要があります。 これらの URL へのアクセスをデバイスに許可する必要があります。 Apple デバイスの要件の詳細については、「 [エンタープライズ ネットワークで Apple 製品を使用する](https://support.apple.com/101555)」を参照してください。

        | Platform | URL |
        | --- | --- |
        | Android | `cable.ua5v.com` |
        | iOS | `cable.auth.com``app-site-association.cdn-apple.com``app-site-association.networking.apple` |

    注

    構成証明を有効にすると、ユーザーはデバイス間登録を使用できません。

FIDO2 のサポートの詳細については、「[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility)を使用した FIDO2 認証のサポート」を参照してください。

注

条件付きアクセス ポリシーの一部で「**デバイスを準拠しているとマークすることを要求する**」コントロールが付与されている場合、Microsoft Authenticator アプリから UserAuthenticationMethod.Read スコープへのアクセスはブロックされません。 Authenticator は、ユーザーが構成できる資格情報を決定するために、Authenticator の登録中に UserAuthenticationMethod.Read スコープにアクセスする必要があります。 認証システムでは、資格情報を登録するために UserAuthenticationMethod.ReadWrite にアクセスする必要がありますが、**デバイスを準拠としてマークする必要があるチェック**をスキップすることはありません。

### Authenticator でパスキーのプロファイルを構成する

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 |[ポリシー] ページで**、**パスキー (FIDO2)**&gt;**構成**を選択します。
4. [ **+ プロファイルの追加] を選択します**。

    [Image: パスキー プロファイルを追加する方法を示すスクリーンショット。]
5. 認証パスキーなど、プロファイルの**名前** **を入力します**。
6. **構成証明を強制する**かどうかを選択します。 詳細については、認証子の証明を参照してください。
7. **Passkey 型**の場合は、[**デバイス バインド]** を選択します。
8. **[ターゲット固有の AAGUIDS**] を選択し、[**動作**] を **[許可**] に設定します。
9. **+ AAGUID を追加**&gt;**Microsoft Authenticator**、**保存** の順に選択します。

    [Image: Authenticator パスキーの [パスキー プロファイルの追加] の設定を示すスクリーンショット。]

### Authenticator におけるパスキーのプロファイルに対してグループを有効化してターゲットにする

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 | ポリシー** ページで、**パスキー (FIDO2)**&gt;**有効化して対象を指定** を選択します。
4. [ **有効化] タブと [ターゲット** ] タブで、[ **有効]** が **[オン]** になっていることを確認します。
5. [ **ターゲットの追加]** を選択し、[ **すべてのユーザー** ] または **[ターゲットの選択]** を選択して特定のグループを選択します。

    [Image: パスキー プロファイルのターゲットを追加する方法を示すスクリーンショット。]
6. Authenticator でパスキーのプロファイルを選択し、**保存**します。

    [Image: Authenticator でパスキーのプロファイルを有効にしてターゲットにする方法を示すスクリーンショット。]

    注

    ターゲット グループ (エンジニアリングなど) は、複数のパスキー プロファイルのスコープを設定できます。 ユーザーが複数のパスキー プロファイルのスコープに設定されている場合、パスキーがスコープ付きパスキー プロファイルの少なくとも 1 つの要件を完全に満たしている場合、パスキーを使用した登録と認証が許可されます。 チェックの順序は特にありません。 ユーザーが **Passkey (FIDO2)** ポリシーで除外されたグループのメンバーである場合、ユーザーはパスキー (FIDO2) の登録またはサインインから完全にブロックされます。 ブロックは、含まれるすべてのグループのメンバーシップよりも優先されます。

### 認証器の証明

Microsoft Entra 管理センターでパスキーを有効にし、パスキー プロファイルを作成する際に、構成証明を適用するかどうかを選択できます。 パスキー プロファイルを構成する一般的な手順については、「 [パスキーの有効化 (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)」を参照してください。

構成証明が有効になっている場合、Microsoft Entra IDは作成されるパスキーの正当性を検証します。 ユーザーが Authenticator にパスキーを登録している場合、認証は、正規の Authenticator アプリが Apple および Google サービスを使用してパスキーを作成したことを確認します。

- **iOS**: Authenticator 構成証明では、パスキーを登録する前に [iOS App Attestサービス](https://developer.apple.com/documentation/devicecheck/preparing-to-use-the-app-attest-service) を使用して Authenticator アプリの正当性を確保します。
- **Android**:

    - Play Integrity 構成証明の場合、Authenticator 構成証明は、[Play Integrity API](https://developer.android.com/google/play/integrity/overview) を使用して Authenticator アプリの正当性を確認してから、パスキーを登録します。
    - キー構成証明の場合、Authenticator 構成証明は、[Android によるキー構成証明](https://developer.android.com/privacy-and-security/security-key-attestation)を使用して、登録対象のパスキーがハードウェアでサポートされていることを確認します。

注

iOS と Android のいずれでも、Authenticator 構成証明は Apple および Google のサービスを利用して、Authenticator アプリの信びょう性を検証します。 サービスの使用率が高いと、パスキーの登録が失敗する可能性があり、ユーザーはもう一度やり直す必要があります。 Apple および Google のサービスが停止している場合、Authenticator 構成証明は、サービスが復旧するまで構成証明を必要とする登録をブロックします。 Google Play Integrity サービスの状態を監視するには、「[Google Play ステータス ダッシュボード](https://status.play.google.com/)」を参照してください。 iOS App Attest サービスの状態を監視するには、「[システム ステータス](https://developer.apple.com/system-status/)」を参照してください。

ユーザーは保証されたパスキーのみを Authenticator アプリに直接登録できます。 クロスデバイス登録フローでは、認証済みパスキーの登録はサポートされていません。

### Authenticator の AAGUID

パスキー プロファイル内で Authenticator Attestation Globally Unique Identifier（AAGUID）を指定することで、ユーザーが Authenticator のパスキーのみを使用できるように制限できます。

必要に応じて、[ **+ AAGUID の追加]** を選択し、次の AAGUID を手動で追加することもできます。

- **Android 用 Authenticator**: `de1e552d-db1d-4423-a619-566b625cdc84`
- **iOS 用 Authenticator**: `90a3ccdf-635c-4729-a248-9b709135078f`

以前に許可した AAGUID を削除した場合、許可されたメソッドを以前に登録したユーザーは、サインインに使用できなくなります。

### Graph Explorer を使用して Authenticator でのパスキーを有効にする

Microsoft Entra 管理センターを使用するだけでなく、Graph エクスプローラーを使用して Authenticator でパスキーを有効にすることもできます。 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが割り当てられている場合は、認証システムの AAGUID を許可するように認証方法ポリシーを更新できます。

注

次の例では、テナント レベルの FIDO2 構成エンドポイントを使用します。 パスキー管理のプロファイル ベースのアプローチについては、「パス [キーの有効化 (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)」を参照してください。

Graph Explorer を使用してポリシーを構成するには、次の手順を実行します。

1. [Graph Explorer](https://aka.ms/ge) にサインインして、**Policy.Read.All** および **Policy.ReadWrite.AuthenticationMethod** のアクセス許可に同意します。
2. 認証方法ポリシーを取得します:

    ```json
    GET https://graph.microsoft.com/v1.0/authenticationMethodsPolicy/authenticationMethodConfigurations/FIDO2
    ```
3. 認証の適用を有効にし、Authenticator の AAGUID のみを許可するようにキー制限を適用するには、次の要求本文を使用して `PATCH` 操作を実行します。

    ```json
    PATCH https://graph.microsoft.com/v1.0/authenticationMethodsPolicy/authenticationMethodConfigurations/FIDO2
    
    Request Body:
    {
        "@odata.type": "#microsoft.graph.fido2AuthenticationMethodConfiguration",
        "isAttestationEnforced": false,
        "keyRestrictions": {
            "isEnforced": true,
            "enforcementType": "allow",
            "aaGuids": [
                "90a3ccdf-635c-4729-a248-9b709135078f",
                "de1e552d-db1d-4423-a619-566b625cdc84"
    
                <insert previous AAGUIDs here to keep them stored in policy>
            ]
        }
    }
    ```
4. パスキー (FIDO2) ポリシーが正しく更新されていることを確認してください。

    ```json
    GET https://graph.microsoft.com/v1.0/authenticationMethodsPolicy/authenticationMethodConfigurations/FIDO2
    ```

### Authenticator で Bluetooth の使用をパスキーに制限する

一部の組織では、パスキーの使用を含む Bluetooth の使用を制限しています。 このような場合、組織がパスキー許可するには、パスキー対応の FIDO2 認証システムとの Bluetooth ペアリングのみを許可します。 Bluetooth の使用をパスキーのみにする構成方法について詳しくは、「[Bluetooth が制限された環境でのパスキー](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments)」を参照してください。

### Authenticator のパスキーの問題を解決する

このセクションでは、Authenticator でパスキーを使用するときにユーザーに表示される可能性がある問題と、管理者がそれらを解決するための考えられる方法について説明します。

#### Android プロファイルにパスキーを格納する

Android のパスキーは、保存されているプロファイルからのみ使用されます。 パスキーが Android Work プロファイルに格納されている場合は、そのプロファイルから使用されます。 パスキーが Android Personal プロファイルに格納されている場合は、そのプロファイルから使用されます。 ユーザーが必要なパスキーにアクセスして使用できるようにするには、Android Personal プロファイルと Android Work プロファイルの両方を持つユーザーが、各プロファイルの Authenticator にパスキーを作成する必要があります。

プレビュー期間中に ID 検証済みのオンボードと回復を行う場合、Android Management API (AM API) を使用して登録されたユーザーは、パスキーを設定する必要なく、TAP 発行で体験を完了する必要があります。 ID 検証済みのオンボードと復旧中のパスキー登録 (プレビュー) を参照してください。

#### 認証強度の条件付きアクセス ポリシー ループの回避策

条件付きアクセス ポリシーで **、すべてのリソース (以前は "すべてのクラウド アプリ")** にアクセスするためにフィッシングに強い認証が必要な場合、Authenticator でパスキーを追加しようとすると、ユーザーはループに入ることができます。 例えば次が挙げられます。

- 条件: **すべてのデバイス (Windows、Linux、macOS、Windows、Android)**
- 対象リソース: **すべてのリソース (以前の "すべてのクラウド アプリ")**
- 許可制御: **認証強度 – Authenticator でパスキーが必要**

このポリシーにより、対象ユーザーはパスキーを使用して、Authenticator アプリを含むすべてのクラウド アプリケーションにサインインするように強制されます。 Android または iOS の Authenticator でパスキーを追加しようとすると、ユーザーはパスキーを使用する必要があります。

いくつかの回避策を次に示します。

- [アプリケーションをフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-filter-for-applications)し、ポリシー ターゲットを**すべてのリソース (以前の "すべてのクラウド アプリ")** から特定のアプリケーションに移行できます。 まず、テナントで使用されているアプリケーションのレビューから始めます。 フィルターを使用して Authenticator やその他のアプリケーションにタグを付ける。
- サポートコストをさらに削減するために、パスキーの使用を義務化する前に、ユーザーによるパスキーの導入を促進するための社内キャンペーンを実施できます。 パスキーの使用を適用する準備ができたら、次の 2 つの条件付きアクセス ポリシーを作成します。

    - モバイル オペレーティング システム (OS) バージョンのポリシー
    - デスクトップ OS バージョンのポリシー

    ポリシーごとに異なる認証強度を必要とし、次の表に示すその他のポリシー設定を構成します。 ユーザーに対して [一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を有効にするか、他の認証方法を有効にして、ユーザーがパスキーを登録できるようにします。

    TAP は、ユーザーがパスキーを登録できる時間を制限します。 これは、パスキー登録を許可するモバイル プラットフォームでのみ受け入れられます。

    | 条件付きアクセス ポリシー | デスクトップ OS | モバイル OS |
    | --- | --- | --- |
    | Name | デスクトップ OS にアクセスするには、Authenticator のパスキーが必要です。 | モバイル OS にアクセスするには、TAP、フィッシングに強い資格情報、またはその他の指定された認証方法が必要です。 |
    | 状態 | 特定のデバイス (デスクトップ オペレーティング システム)。 | 特定のデバイス (モバイル オペレーティング システム)。 |
    | Devices | N/A。 | Android、iOS。 |
    | デバイスを除外する | Android、iOS。 | N/A。 |
    | ターゲット リソース | すべてのリソース。 | すべてのリソース。 |
    | 制御を許可する | 認証の強度。 | 認証の強度。^1^ |
    | Methods | Authenticator のパスキー。 | TAP、Authenticator のパスキー。 |
    | ポリシーの結果 | Authenticator でパスキーを使用してサインインできないユーザーは、 **マイ サインイン** ウィザード モードに移動します。 登録後、モバイル デバイスで Authenticator にサインインするように求められます。 | TAP または別の許可されたメソッドを使用して Authenticator にサインインするユーザーは、Authenticator に直接パスキーを登録できます。 ユーザーが認証要件を満たしているため、ループは発生しません。 |

    ^1^ユーザーが新しいサインイン方法を登録するには、モバイル ポリシーの許可制御が、[セキュリティ情報](https://mysignins.microsoft.com/security-info) を登録するための条件付きアクセス ポリシーと一致している必要があります。
- [2027 年 1 月 30 日からテスト可能]条件付きアクセス ポリシーから**Microsoft Authenticator 資格情報登録**リソースを除外できます。 パスキー登録にこのリソースを使用するには、Microsoft Graph APIを使用してユーザーをオプトインする必要もあります。

    注

    Microsoft Authenticator資格情報登録リソースは、2027 年 1 月に利用可能になります。 2027 年 1 月 30 日まではテストできません。 条件付きアクセス ポリシーからリソースを除外する前に、テナントにMicrosoft Authenticator資格情報登録エンタープライズ アプリケーションをプロビジョニングする必要があります。

    1. **クラウド アプリケーション管理者**または**アプリケーション管理者**は、[マルチテナント アプリからエンタープライズ アプリケーションを作成するためにサポートされているいずれかの方法](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/create-service-principal-cross-tenant?pivots=ms-graph)を使用して、**Microsoft Authenticator資格情報登録**アプリを手動でプロビジョニングします。 次の詳細を使用します。

        - **アプリ ID**: `6aa00308-ea33-4caa-90d6-ae905d8cb51b`
        - **必要なロール**: クラウド アプリケーション管理者またはアプリケーション管理者

        たとえば、Microsoft Graph Explorer を使用して、次の本文で `POST` に対して `https://graph.microsoft.com/v1.0/servicePrincipals` 要求を行います。

        ```json
        {
          "appId": "6aa00308-ea33-4caa-90d6-ae905d8cb51b"
        }
        ```
    2. **条件付きアクセス管理者**として、専用登録リソースにユーザーをオプトインします。 Microsoft Graph Explorer で、`Policy.ReadWrite.ConditionalAccess` アクセス許可を使用して、次の本文で `PATCH` に対する `https://graph.microsoft.com/beta/identity/conditionalAccess/settings` 要求を実行します。

        ```json
        {
          "authenticatorPasskeyRegistrationResourceMapping": {
            "isEnabled": true,
            "includeUsers": ["All"]
          }
        }
        ```

        代わりに選択したユーザーをオプトインするには、`"All"` を該当するユーザーのテナント ユーザー オブジェクト ID に置き換えます。 `includeUsers`を更新すると、既存のリストが置き換えられます。
    3. この回避策には、Android 版 Microsoft Authenticator バージョン **6.2607.4697 以降**と iOS 版 Microsoft Authenticator バージョン **6.8.56 以降**が必要です。
    4. **条件付きアクセス管理者**は、パスキーの登録をブロックする**すべてのリソース**を対象とする条件付きアクセス ポリシーから、**Microsoft Authenticator資格情報の登録**を除外します。

注

どの回避策を使用する場合でも、ユーザーは **[セキュリティ情報の登録]** を対象とする条件付きアクセス ポリシーも満たす必要があります。満たさないと、パスキーを登録できません。 **すべてのリソース** ポリシーで他の条件を設定している場合は、パスキーの登録時にこれらの条件を満たす必要があります。

#### 「承認されたクライアント アプリが必要」または「アプリ保護ポリシーが必要」の条件付きアクセス許可制御により、パスキーを登録できないユーザー

ユーザーが次の条件付きアクセス ポリシーに含まれている場合、ユーザーは Authenticator にパスキーを登録できません。

- 条件: **すべてのデバイス (Windows、Linux、macOS、Windows、Android)**
- 対象リソース: **すべてのリソース (以前の "すべてのクラウド アプリ")**
- 許可制御: **承認されたクライアント アプリを要求するか、アプリ** **保護ポリシーを要求**する

このポリシーは、Microsoft Intuneアプリ[保護ポリシー](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-protection-policy)をサポートするアプリを使用して、ユーザーにすべてのクラウド アプリケーションへのサインインを強制します。 Authenticator は、Android または iOS ではこのポリシーをサポートしていません。

いくつかの回避策を次に示します。

- [アプリケーションをフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-filter-for-applications)し、ポリシー ターゲットを**すべてのリソース (以前の "すべてのクラウド アプリ")** から特定のアプリケーションに移行できます。 まず、テナントで使用されているアプリケーションのレビューから始めます。 フィルターを使用して適切なアプリケーションにタグを付ける。
- モバイル デバイス管理 (MDM) と[ **デバイスを準拠コントロールとしてマークする必要がある** ] を使用できます。 MDM がデバイスを完全に管理し、準拠している場合、Authenticator はこの許可制御を満たすことができます。 例えば次が挙げられます。

    - 条件: **すべてのデバイス (Windows、Linux、macOS、Windows、Android)**
    - 対象リソース: **すべてのリソース (以前の "すべてのクラウド アプリ")**
    - 許可制御: **承認されたクライアント アプリを要求**するか、 **アプリ保護ポリシーを要求**するか、 **デバイスを準拠としてマークする必要があります**
- 条件付きアクセス ポリシー構造を変更して、Microsoft Authenticator資格情報登録リソースを除外することもできます。

注

提案された回避策では、ユーザーは **Register セキュリティ情報** を対象とする条件付きアクセス ポリシーを満たす必要があります。また、パスキーを登録できません。 他の条件が **[すべてのリソース** ] ポリシーで設定されている場合は、ユーザーがパスキーを登録する前に、それらの条件も満たす必要があります。

### ID 検証済みのオンボーディングおよび回復時のパスキー登録 (プレビュー)

以下に示す Authenticator アプリの最小バージョンは、ID 検証のステップアップ、オンボーディング、および回復に適用されます。

パスキーのセットアップを伴う ID 検証済みオンボーディングまたは回復をデプロイする前に、次の点を確認してください。

- **Authenticator アプリ:**Microsoft Authenticatorにデバイス バインド パスキーを登録する前に、プラットフォームの要件を満たし、Authenticator をパスキー プロバイダーとして有効にします。

    - **Android:** Microsoft Authenticator バージョン **6.2610.7075** 以降をインストールします。 以前のバージョンでは、初期設定または復旧中にパスキーのセットアップを完了できません。

        パスキー プロバイダーとして Authenticator を有効にします。

        1. デバイスの**設定**を開き、**Passkey**を検索するか、**パスワードとアカウント**を開きます。
        2. **追加のプロバイダー** で、**Authenticator** を有効にします。

        設定名は、デバイスの製造元と Android のバージョンによって異なります。 Android 仕事用プロファイルの場合は、 [登録方法とアプリの展開の要件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#android-work-profile-compatibility-during-preview)も確認します。
    - **iOS:** Microsoft Authenticator バージョン **6.8.58** 以降をインストールします。 以前のバージョンでは、パスキーのセットアップを完了できません。

        パスキー プロバイダーとして Authenticator を有効にします。

        1. **iOS 18** では、**[設定]**&gt;**[一般]**&gt;**[自動入力とパスワード]** を選択します。 **iOS 17** では、**[設定]**&gt;**[パスワード]**&gt;**[パスワード オプション]** を選択します。
        2. **パスワードとパスキーのオートフィルを**オンにします。
        3. **AutoFill From** で、**Authenticator** を選択します。

    詳細な手順については、「 [Authenticator にパスキーを登録する」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-authenticator)を参照してください。
- Android Management API (AM API) を使用して登録された Android ユーザーの場合は、パスキーのセットアップを必要とするのではなく、完了時に [一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を発行するようにオンボードと回復を構成します。 これらの体験は引き続きサポートされますが、個人プロファイルで作成されたデバイス バインド パスキーは、現在、仕事用プロファイルから使用することはできません。

デバイス コンプライアンス要件を使用した Android ID 検証のステップアップについては、[仕事用プロファイルの互換性と展開の前提条件を確認してください](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#android-work-profile-compatibility-during-preview)。 Android Management API (AM API) の制限と Enterprise Mobility Management API (EMM API) アプリのデプロイ要件は、すべての Authenticator の使用ではなく、そのポリシーの組み合わせに適用されます。

モバイル アプリから開始されたステップアップまたは回復については、[Link to Windows の互換性](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#link-to-windows-compatibility)を確認してください。

### Authenticator にパスキーを登録する

管理者が Authenticator でパスキーを有効にすると、ユーザーは iOS または Android デバイス上のアプリにパスキーを登録できます。

登録手順については、「[Microsoft Authenticatorにパスキーを登録](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-authenticator)する」を参照してください。

### Authenticator でパスキーを使用してサインインする

登録後、ユーザーはデバイスの Authenticator のパスキーを使用してMicrosoft Entra IDにサインインできます。

サインイン手順については、「 [Authenticator でのパスキーを使用したサインイン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey-authenticator)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mandatory-multifactor-authentication"} -->
## Microsoft Entra ユーザーの必須 MFA セットアップを確認する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mandatory-multifactor-authentication
- Summary: ユーザーがAzureポータルと管理ポータルの必須 MFA 要件を満たしていることを確認します。 Microsoft Entra ID P1、P2、および Free ライセンスの MFA を確認して有効にします。

このトピックでは、組織内のユーザーがAzureの必須 MFA 要件を満たすように設定されていることを確認する手順について説明します。 影響を受けるアプリケーションとアカウントとロールアウトのしくみの詳細については、「[Azureおよびその他の管理ポータルの必須多要素認証の計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication)を参照してください。

### 個人用アカウントの MFA を確認する

ユーザーは、個人アカウントを使用して、少数のユーザーに対してのみMicrosoft Entraテナントを作成できます。 個人アカウントを使用してAzureをサブスクライブした場合は、次の手順を実行して、アカウントが MFA 用に設定されていることを確認します。

1. https://account.microsoft.com/security の [Microsoft アカウント セキュリティ] タブにサインイン>。
2. [ **サインイン方法の管理** ] を選択して、自分が誰であるかを証明する方法を示します。
3. **[追加のセキュリティ]** と **[2 段階認証]** で、**[有効にする]** を選択します。
4. 画面に表示される指示に従います。

詳細については、「 Microsoft アカウントを参照してください。

### MFA でサインインするユーザーとサインインしないユーザーを検出する

MFA でサインインするユーザーとサインインしないユーザーを検出するには、次のリソースを使用します。

- ユーザーと認証方法のリストをエクスポートするには、[PowerShell](https://aka.ms/AzMFA) を使用します。
- クエリを実行してユーザーのログインを分析する場合、[MFA を要求するアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication#application-ids-and-urls) のアプリケーション ID を使用します。

### MFA の有効化を確認する

[MFA を必要とするアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication#application-ids-and-urls)にアクセスするすべてのユーザーは、MFA を使用するように設定する必要があります。 必須の MFA は、特権ロールに制限されません。

これらのユーザーに対して MFA が設定されていることを確認するか、必要に応じて有効にするには、次の手順を使用します。

1. グローバル閲覧者としてAzureポータルにサインインします。
2. **Entra ID**&gt;**Overview** に移動します。
3. テナント サブスクリプションのライセンスの種類を確認します。
4. MFA が有効であることを確認し、必要に応じて MFA を有効にするには、ライセンスの種類に応じた手順に従います。 これらの手順を完了するには、グローバル閲覧者としてサインアウトし、より高い特権のロールでもう一度サインインします。

    - Microsoft Entra ID P1 または Microsoft Entra ID P2
    - Microsoft 365 または Microsoft Entra ID Free

#### MICROSOFT ENTRA ID P1 または Microsoft Entra ID P2 ライセンスに対して MFA が有効になっていることを確認する

Microsoft Entra ID P1 または Microsoft Entra ID P2 ライセンスがある場合は、MFA を必要とする[アプリケーションにアクセスするユーザーに MFA を要求する条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication#application-ids-and-urls)を作成できます。

1. 少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)として[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt;**Policies** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーに名前を設定してください。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. **[割り当て]** で、 **[ユーザーまたはワークロード ID]** を選択します。
6. **[含む]** の下で、**[すべてのユーザー]** を選択するか、[MFA を要求するアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication#application-ids-and-urls)にサインインするユーザーのグループを選択します。
7. **Target resources**&gt;**Cloud apps**&gt;**含める**、**アプリを選択**、**Microsoft 管理ポータル** および **Windows Azure Service Management API** を選択します。
8. **[アクセス制御]**&gt;**[許可]**の下で、**[アクセス権の付与]**、**[認証強度が必要]**、**[多要素認証]** の順に選択して、**[選択]** を選択します。
9. 設定を確認し、**[ポリシーの有効化]** を **[レポート専用]** に設定します。
10. **[作成]** を選択して、ポリシーを作成および有効化します。

    重要

    Report-Only モードで CA ポリシーを作成し、ロックアウトされないようにテナントへの影響を把握します。

詳細については、「[一般的な条件付きアクセス ポリシー: Microsoft 管理ポータルにアクセスする管理者に多要素認証を要求する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/how-to-policy-mfa-admin-portals)を参照してください。

サインイン ログを含む条件付きアクセスの分析情報とレポート ブックを使用して、テナントへの影響を把握できます。 前提条件として、次の手順を実行する必要があります。

- [ワークスペースを作成します](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/quick-create-workspace)。
- [Azure Monitor](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs)を使用してアクティビティ ログを統合します。

必須 MFA がテナントに与える影響を確認するには、次のパラメーターを選択します。

- 以前に作成した MFA 条件付きアクセス ポリシーを選択する
- 時間範囲を選択してデータを評価する
- **[データ ビュー]** を選択すると、ユーザー数またはサインイン数に関する結果が表示されます

サインインの詳細を照会したり、サインイン ログをダウンロードしてデータをさらに詳しく調べることもできます。 詳細については、「[条件付きアクセスに関する分析情報とレポート](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-insights-reporting)」をご覧ください。

#### mfa が Microsoft 365 または Microsoft Entra ID Free に対して有効になっていることを確認する

Microsoft 365または無料ライセンスをMicrosoft Entra IDしている場合は、セキュリティの既定値を使用して MFA を有効にすることができます。 ユーザーは必要に応じて MFA の入力を求められますが、独自のルールを定義して動作を制御することはできません。

次のようにして、セキュリティの既定値群を有効にします。

1. 少なくとも「Security Administrator」として、[Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Entra ID**&gt;**Overview**&gt;**Properties** に移動します。
3. **[セキュリティの既定値群の管理]** を選択します。
4. **[セキュリティの既定値群]** を **[有効]** に設定します。
5. **[保存]** を選択します。

セキュリティの既定値の詳細については、「Microsoft Entra IDを参照してください。

セキュリティの既定値を使用しない場合は、ユーザーごとの MFA を有効にすることができます。 ユーザーを個別に有効にすると、ログインするたびに MFA を実行します。 認証管理者は、いくつかの例外を有効にすることができます。 ユーザーごとの MFA を有効にするには、次の手順を使用します。

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Authentication Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. ユーザー アカウントを選択し、**[MFA の有効化]** をクリックします。
4. 開いたポップアップ ウィンドウで選択内容を確認します。

ユーザーを有効にした後は、ユーザーにメールで通知します。 次回のサインイン時に登録を要求するプロンプトが表示されることをユーザーに伝えます。 詳細については、「[サインイン イベントをセキュリティで保護するためのユーザーごとのMicrosoft Entra多要素認証を有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userstates)」を参照>。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-additional-context"} -->
## Authenticator 通知で追加のコンテキストを使用する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-additional-context
- Summary: 多要素認証 (MFA) 通知で追加のコンテキストを使用する方法について説明します。

この記事では、Authenticator のパスワードレス通知とプッシュ通知にサインインのアプリケーション名と地理的な場所を追加することで、ユーザー サインインのセキュリティを強化する方法について説明します。

### 前提条件

- 組織では、新しい認証方法ポリシーを使用して、一部のユーザーまたはグループに対して Authenticator のパスワードレス通知とプッシュ通知を有効にする必要があります。 認証方法ポリシーは、Microsoft Entra 管理センターまたは Microsoft Graph API を使用して編集できます。
- 追加のコンテキストは 1 つのグループのみを対象にすることができ、動的または入れ子の場合があります。 グループは、オンプレミスまたはクラウドのみから同期できます。

### パスワードレス電話によるサインインと多要素認証

ユーザーが Authenticator でパスワードなしの電話によるサインインまたは多要素認証 (MFA) プッシュ通知を受け取ると、承認を要求するアプリケーションの名前と、サインインの発生元の IP アドレスに基づく場所が表示されます。

[Image: MFA プッシュ通知の追加コンテキストを示すスクリーンショット。]

管理者は、追加のコンテキストと [番号照合](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match) を組み合わせて、サインインのセキュリティをさらに向上させることができます。

[Image: MFA プッシュ通知の数値の一致を含む追加コンテキストを示すスクリーンショット。]

#### ポリシー スキーマの変更

アプリケーション名と地理的な場所を個別に有効または無効にすることができます。 `featureSettings`では、各機能に対して次の名前マッピングを使用できます。

- **アプリケーション名の**: `displayAppInformationRequiredState`
- **地理的な場所**: `displayLocationInformationRequiredState`

Note

Microsoft Graph API の新しいポリシー スキーマを使用していることを確認します。 Graph エクスプローラーでは、`Policy.Read.All` と `Policy.ReadWrite.AuthenticationMethod` のアクセス許可に同意する必要があります。

機能ごとに 1 つのターゲット グループを特定します。 次に、次の API エンドポイントを使用して、`displayAppInformationRequiredState` の下の `displayLocationInformationRequiredState properties` または `featureSettings` を変更して、必要なグループを `enabled` したり除外したりします。

```msgraph
GET https://graph.microsoft.com/v1.0/authenticationMethodsPolicy/authenticationMethodConfigurations/MicrosoftAuthenticator
```

詳細については、「[microsoftAuthenticatorAuthenticationMethodConfiguration リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/microsoftAuthenticatorAuthenticationMethodConfiguration)」を参照してください。

##### すべてのユーザーに対して追加のコンテキストを有効にする方法の例

`featureSettings`で、`displayAppInformationRequiredState` と `displayLocationInformationRequiredState` を `default` から `enabled`に変更します。

認証モードの値は、パスワードなしの電話によるサインインを有効にするかどうかに応じて、`any` または `push`です。 これらの例では、`any`を使用しますが、パスワードレスを許可しない場合は、`push`を使用します。

以前の構成を上書きしないように、スキーマ全体を `PATCH` する必要がある場合があります。 その場合は、最初に `GET` を実行します。 それから、関連するフィールドのみを更新してから、`PATCH`を実行します。 次の例では、`displayAppInformationRequiredState`で `displayLocationInformationRequiredState` と `featureSettings` を更新する方法を示します。

アプリケーション名または地理的な場所が表示されるのは、`includeTargets` の Authenticator が有効になっているユーザーだけです。 Authenticator が有効になっていないユーザーには、これらの機能が表示されません。

```json
//Retrieve your existing policy via a GET. 
//Leverage the Response body to create the Request body section. Then update the Request body similar to the Request body as shown below.
//Change the Query to PATCH and Run query
 
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        "displayAppInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "all_users"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        },
        "displayLocationInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "all_users"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any",
        }
    ]
} 
```

##### アプリケーション名と地理的な場所を別のグループに対して有効にする方法の例

`featureSettings`で、`displayAppInformationRequiredState` と `displayLocationInformationRequiredState` を `default` から `enabled`に変更します。 各 `includeTarget`の `featureSetting` 内で、ID を `all_users` から Microsoft Entra 管理センターからグループのオブジェクト ID に変更します。

以前の構成を上書きしないように、スキーマ全体を `PATCH` する必要があります。 まずは `GET` を行うことをお勧めします。 それから、関連するフィールドのみを更新してから、`PATCH`を実行します。 次の例は、`displayAppInformationRequiredState`で `displayLocationInformationRequiredState` と `featureSettings` の更新を示しています。

アプリケーション名または地理的な場所が表示されるのは、`includeTargets` の Authenticator が有効になっているユーザーだけです。 Authenticator が有効になっていないユーザーには、これらの機能が表示されません。

```json
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        "displayAppInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "44561710-f0cb-4ac9-ab9c-e6c394370823"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        },
        "displayLocationInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "a229e768-961a-4401-aadb-11d836885c11"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any",
        }
    ]
}
```

確認するには、`GET` をもう一度実行し、オブジェクト ID を確認します。

```msgraph
GET https://graph.microsoft.com/v1.0/authenticationMethodsPolicy/authenticationMethodConfigurations/MicrosoftAuthenticator
```

##### アプリケーション名を無効にし、地理的な場所のみを有効にする方法の例

`featureSettings`で、`displayAppInformationRequiredState` の状態を `default` または `disabled` に変更し、`displayLocationInformationRequiredState` を `enabled`に変更します。 各 `includeTarget` の値について、ID を `featureSetting` 内で `all_users` から Microsoft Entra 管理センターにあるグループのオブジェクト ID に変更します。

以前の構成を上書きしないように、スキーマ全体を `PATCH` する必要があります。 まずは `GET` を行うことをお勧めします。 それから、関連するフィールドのみを更新してから、`PATCH`を実行します。 次の例は、`displayAppInformationRequiredState`で `displayLocationInformationRequiredState` と `featureSettings` の更新を示しています。

アプリケーション名または地理的な場所が表示されるのは、`includeTargets` の Authenticator が有効になっているユーザーだけです。 Authenticator が有効になっていないユーザーには、これらの機能が表示されません。

```json
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        "displayAppInformationRequiredState": {
            "state": "disabled",
            "includeTarget": {
                "targetType": "group",
                "id": "44561710-f0cb-4ac9-ab9c-e6c394370823"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        },
        "displayLocationInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "a229e768-961a-4401-aadb-11d836885c11"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any",
        }
    ]
}
```

##### アプリケーション名と地理的な場所からグループを除外する方法の例

さらに、各機能について、`excludeTarget` の ID を Microsoft Entra 管理センターからグループのオブジェクト ID に変更します。 この変更により、そのグループにアプリケーション名または地理的な場所が表示されなくなります。

以前の構成を上書きしないように、スキーマ全体を `PATCH` する必要があります。 まずは `GET` を行うことをお勧めします。 それから、関連するフィールドのみを更新してから、`PATCH`を実行します。 次の例は、`displayAppInformationRequiredState`で `displayLocationInformationRequiredState` と `featureSettings` の更新を示しています。

アプリケーション名または地理的な場所が表示されるのは、`includeTargets` の Authenticator が有効になっているユーザーだけです。 Authenticator が有効になっていないユーザーには、これらの機能が表示されません。

```json
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        "displayAppInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "44561710-f0cb-4ac9-ab9c-e6c394370823"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "5af8a0da-5420-4d69-bf3c-8b129f3449ce"
            }
        },
        "displayLocationInformationRequiredState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "a229e768-961a-4401-aadb-11d836885c11"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "b6bab067-5f28-4dac-ab30-7169311d69e8"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any",
        }
    ]
}
```

##### 除外されたグループを削除する例

`featureSettings`で、`displayAppInformationRequiredState` の状態を `default` から `enabled`に変更します。 `excludeTarget` の ID を `00000000-0000-0000-0000-000000000000`に変更します。

以前の構成を上書きしないように、スキーマ全体を `PATCH` する必要があります。 まずは `GET` を行うことをお勧めします。 それから、関連するフィールドのみを更新してから、`PATCH`を実行します。 次の例は、`displayAppInformationRequiredState`で `displayLocationInformationRequiredState` と `featureSettings` の更新を示しています。

アプリケーション名または地理的な場所が表示されるのは、`includeTargets` の Authenticator が有効になっているユーザーだけです。 Authenticator が有効になっていないユーザーには、これらの機能が表示されません。

```json
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        " displayAppInformationRequiredState ": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "1ca44590-e896-4dbe-98ed-b140b1e7a53a"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": " 00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any"
        }
    ]
}
```

#### 追加のコンテキストをオフにする

追加のコンテキストをオフにするには、`PATCH`、`displayAppInformationRequiredState` を行い、`displayLocationInformationRequiredState` から `enabled``disabled`/へ `default` する必要があります。 また、いずれかの機能のみをオフにすることもできます。

```json
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "featureSettings": {
        "displayAppInformationRequiredState": {
            "state": "disabled",
            "includeTarget": {
                "targetType": "group",
                "id": "44561710-f0cb-4ac9-ab9c-e6c394370823"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        },
        "displayLocationInformationRequiredState": {
            "state": "disabled",
            "includeTarget": {
                "targetType": "group",
                "id": "a229e768-961a-4401-aadb-11d836885c11"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/v1.0/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any",
        }
    ]
}
```

### Microsoft Entra 管理センターで追加のコンテキストを有効にする

Microsoft Entra 管理センターでアプリケーション名または地理的な場所を有効にするには、次の手順に従います。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**&gt;**Microsoft Authenticator** を参照します。
3. [**基本**] タブで、[**はい**] と [**すべてのユーザー**] を選択して、ポリシーをすべてのユーザーに対して有効にします。 **認証モード** を **任意の**に変更します。

    ここで Authenticator が有効になっているユーザーのみが、サインインのアプリケーション名または地理的な場所を表示するポリシーに含まれるか、そこから除外されます。 Authenticator が有効になっていないユーザーには、アプリケーション名または地理的な場所が表示されません。

    [Image: 任意の認証モードで Authenticator 設定を有効にする方法を示すスクリーンショット。]
4. **[構成]** タブの **[プッシュおよびパスワードレス通知にアプリケーション名を表示する]** で、**[状態]** を **[有効]** に変更します。 ポリシーに含めるまたは除外する対象者を選び、**保存**を選択します。

    [Image: アプリケーション名を有効にする方法を示すスクリーンショット。]

    次に、**[Show geographic location in push and passwordless notifications] (プッシュおよびパスワードレス通知に地理的な場所を表示する)** についても同じ操作を行います。

    [Image: 地理的な場所を有効にする方法を示すスクリーンショット。]

    アプリケーション名と地理的な場所は個別に構成できます。 たとえば、次のポリシーでは、すべてのユーザーに対してアプリケーション名と地理的な場所が有効になりますが、Operations グループには地理的な場所が表示されなくなります。

    [Image: アプリケーション名と地理的な場所を個別に有効にする方法を示すスクリーンショット。]

### 既知の問題

- ネットワーク ポリシー サーバー (NPS) または Active Directory フェデレーション サービスでは、追加のコンテキストはサポートされていません。
- ユーザーは、iOS および Android デバイスによって報告される場所を変更できます。 その結果、Authenticator は、Location-Based アクセス制御 (LBAC) 条件付きアクセス ポリシーのセキュリティ ベースラインを更新しています。 認証子は、ユーザーが Authenticator がインストールされているモバイル デバイスの実際の GPS 位置とは異なる場所を使用している可能性がある認証を拒否します。

    Authenticator の 2023 年 11 月リリースでは、デバイスの場所を変更するユーザーは、LBAC 認証を行うときに Authenticator に拒否メッセージが表示されます。 2024 年 1 月以降、古い Authenticator バージョンを実行するすべてのユーザーは、場所が変更された LBAC 認証からブロックされます。

    - Android の Authenticator バージョン 6.2309.6329 以前
    - iOS の Authenticator バージョン 6.7.16 以前

    以前のバージョンの Authenticator を実行しているユーザーを見つけるには、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/microsoftauthenticatorauthenticationmethod#properties) を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-authenticator-lite"} -->
## Outlook モバイルの Authenticator Lite を有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-authenticator-lite
- Summary: ユーザーが自分の ID を検証できるように、Authenticator Lite for Outlook Mobile を設定する方法について説明します。

Authenticator Lite は、Microsoft Entra ユーザーが Android または iOS デバイスでプッシュ通知または時間ベースのワンタイム パスコード (TOTP) を使用して多要素認証 (MFA) を完了するためのもう 1 つの面です。 Authenticator Lite を使用すると、ユーザーは使い慣れたアプリの利便性から MFA 要件を満たすことができます。 Authenticator Lite は現在 [、Outlook モバイル](https://www.microsoft.com/microsoft-365/outlook-mobile-for-android-and-ios)で有効になっています。

ユーザーは Outlook Mobile でサインインを承認または拒否する通知を受け取るか、サインイン時に使用する TOTP をコピーできます。

注

通信トランスポートを使用して認証する場合は、次の重要なセキュリティ強化機能を使用します。

- この機能の Microsoft が管理する値は、認証方法ポリシーで有効になっています。 この機能を有効にしない場合は、状態を **既定** から **無効**に移動するか、ユーザーのグループのみにスコープを設定します。
- Authenticator Lite は、ユーザーごとの MFA ポリシーのモバイル アプリ検証オプションによる通知の一部として有効になります。 この機能を有効にしない場合は、この記事の手順に従って認証方法ポリシーで無効にすることができます。

### 前提条件

- 組織では、すべてのユーザーに対して Authenticator (第 2 要素) プッシュ通知を有効にするか、グループを選択する必要があります。 先進 [認証方法ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#authentication-methods-policy)を使用して Authenticator を有効にすることをお勧めします。 Microsoft Entra 管理センターまたは Microsoft Graph API を使用して、認証方法ポリシーを編集できます。 Authenticator Lite は、オンプレミスのユーザー アカウントまたはアクティブな MFA サーバーを備えた組織には適していません。

    ヒント

    Authenticator Lite を有効にする場合 [は、システム優先認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-system-preferred-authentication) も有効にすることをお勧めします。 システム優先認証を有効にすると、ユーザーは SMS や音声通話などの安全性の低いテレフォニー方式を試す前に、Authenticator Lite でサインインしようとします。
- 組織が Active Directory フェデレーション サービス (AD FS) アダプターまたはネットワーク ポリシー サーバー (NPS) 拡張機能を使用している場合は、一貫性のあるエクスペリエンスになるように最新バージョンにアップグレードしてください。
- Outlook モバイルで共有デバイス モードが有効になっているユーザーは、Authenticator Lite の対象になりません。
- ユーザーは、Outlook モバイルの最小バージョンを実行する必要があります。

    | オペレーティング システム | Outlook のバージョン |
    | --- | --- |
    | Android | 4.2310.1 |
    | iOS | 4.2312.1 |

### Authenticator Lite を有効にする

既定では、Authenticator Lite は [認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-default-enablement#microsoft-managed-settings) 方法ポリシーで Microsoft によって管理されます。 6 月 26 日に、この機能の Microsoft が管理する値が `disabled` から `enabled`に変更されました。 Authenticator Lite は、ユーザーごとの MFA ポリシーの **モバイル アプリ検証オプションによる通知** の一部としても含まれます。

#### Microsoft Entra 管理センターで Authenticator Lite を無効にする

Microsoft Entra 管理センターで Authenticator Lite を無効にするには、次の手順に従います。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**&gt;**Microsoft Authenticator** を参照します。
3. [ **有効化とターゲット** ] タブで、[ **有効にする** ] と [ **すべてのユーザー** ] を選択してすべてのユーザーに対して Authenticator ポリシーを有効にするか、選択グループを追加します。 これらのユーザーまたはグループの認証モードを **[任意** ] または [プッシュ] に設定 **します**。

    Authenticator が有効になっていないユーザーには、この機能が表示されません。 Outlook がダウンロードされているのと同じデバイスで Authenticator をダウンロードしたユーザーは、Outlook で Authenticator Lite に登録するように求められません。 デバイスで個人プロファイルと仕事用プロファイルを使用する Android ユーザーは、Authenticator が Outlook アプリケーションとは異なるプロファイルに存在する場合に登録を求められる場合があります。
[Image: Microsoft Entra 管理センターの Authenticator の設定]
4. コンパニオン **アプリケーションの Microsoft Authenticator** の [**構成**] タブで、[**状態]** を **[無効]** に変更し、[保存] を選択**します**。
[Image: Authenticator Lite の構成設定]

組織がユーザーごとの MFA ポリシーで認証方法を引き続き管理している場合は、前の手順に加えて、モバイル **アプリによる通知** を検証オプションとして無効にする必要があります。 この手順は、認証方法ポリシーで Authenticator を有効にした後にのみ実行することをお勧めします。

Authenticator は最新の認証方法ポリシーで管理されている間、ユーザーごとの MFA ポリシーで認証方法の残りの部分を引き続き管理できます。 ただし、すべての認証方法の 管理を最新の認証方法ポリシーに移行 することをお勧めします。 ユーザーごとの MFA ポリシーの認証方法を管理する機能は、2025 年 9 月 30 日に廃止されます。

#### Graph API を使用して Authenticator Lite を有効にする

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `excludeTarget` | `featureTarget` | この機能から除外される 1 つのエンティティ。 Authenticator Lite から除外できるグループは 1 つだけです。動的グループまたは入れ子になったグループを指定できます。 |
| `includeTarget` | `featureTarget` | この機能に含まれる 1 つのエンティティ。 Authenticator Lite には、動的グループまたは入れ子になったグループを含めることができるグループを 1 つだけ含めることができます。 |
| `State` | `advancedConfigState` | 使用可能な値:**有効にすると** 、選択したグループの機能が明示的に有効になります。**無効にすると** 、選択したグループの機能が明示的に無効になります。**既定** では、Microsoft Entra ID は、選択したグループに対して機能が有効になっているかどうかを管理できます。 |

単一のターゲット グループを特定した後、次の API エンドポイントを使用して、`CompanionAppsAllowedState`の `featureSettings` プロパティを変更します。

```http
https://graph.microsoft.com/beta/authenticationMethodsPolicy/authenticationMethodConfigurations/MicrosoftAuthenticator
```

Graph エクスプローラーでは、`Policy.ReadWrite.AuthenticationMethod` アクセス許可に同意する必要があります。

#### 要求

```JSON
//Retrieve your existing policy via a GET. 
//Leverage the Response body to create the Request body section. Then update the Request body similar to the Request body as shown below.
//Change the query to PATCH and run the query.

{
    "@odata.context": "https://graph.microsoft.com/beta/$metadata#authenticationMethodConfigurations/$entity",
    "@odata.type": "#microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration",
    "id": "MicrosoftAuthenticator",
    "state": "enabled",
    "isSoftwareOathEnabled": false,
    "excludeTargets": [],
    "featureSettings": {
        "companionAppAllowedState": {
            "state": "enabled",
            "includeTarget": {
                "targetType": "group",
                "id": "s4432809-3bql-5m2l-0p42-8rq4707rq36m"
            },
            "excludeTarget": {
                "targetType": "group",
                "id": "00000000-0000-0000-0000-000000000000"
            }
        }
    },
    "includeTargets@odata.context": "https://graph.microsoft.com/beta/$metadata#authenticationMethodsPolicy/authenticationMethodConfigurations('MicrosoftAuthenticator')/microsoft.graph.microsoftAuthenticatorAuthenticationMethodConfiguration/includeTargets",
    "includeTargets": [
        {
            "targetType": "group",
            "id": "all_users",
            "isRegistrationRequired": false,
            "authenticationMode": "any"
        }
    ]
}
```

### ユーザーの登録

Authenticator Lite が有効になっている場合は、Outlook モバイルから直接アカウントを登録するように求められます。 Authenticator Lite の登録は、 [マイ サインイン](https://aka.ms/mysignins)を使用して使用することはできません。ユーザーは、Outlook モバイル内から Authenticator Lite を有効または無効にすることもできます。 ユーザー エクスペリエンスの詳細については、「 [Authenticator Lite のサポート](https://aka.ms/authappliteuserdocs)」を参照してください。

[Image: Authenticator Lite を登録する方法を示すスクリーンショット。]

ユーザーが MFA メソッドを登録していない場合は、登録フローを開始するときに Authenticator をダウンロードするように求められます。 最もシームレスなエクスペリエンスを実現するには、Authenticator Lite の登録中に [一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を使用してユーザーをプロビジョニングします。

### Authenticator Lite の使用状況を監視する

[サインイン ログ](https://learn.microsoft.com/ja-jp/graph/api/signin-list) には、ユーザー認証を完了するために使用されたアプリが表示されます。 最新のサインインを表示するには、ベータ API エンドポイントで次の呼び出しを使用します。

```http
GET auditLogs/signIns
```

サインインが電話アプリ通知によって行われた場合は、 `authenticationAppDeviceDetails` の **clientApp** フィールドから `microsoftAuthenticator` または **Outlook** が返されます。

ユーザーが Authenticator Lite を登録している場合、ユーザーの登録された認証方法には、Microsoft Authenticator (Outlook)が含まれます。

### Authenticator Lite のプッシュ通知

Authenticator Lite から送信されるプッシュ通知は構成できず、Authenticator 機能の設定に依存しません。 Authenticator Lite ではパスワードレス認証モードをサポートされていません。 次の表に、Authenticator Lite エクスペリエンスに含まれる機能の設定を示します。 すべての認証には、認証機能の設定に関係なく、番号に一致するプロンプトが含まれており、アプリと場所のコンテキストは含まれません。

| Authenticator 機能 | Authenticator Lite エクスペリエンス |
| --- | --- |
| 数値の一致 | 有効化済み |
| 場所コンテキスト | いいえ |
| アプリケーション コンテキスト | いいえ |

Authenticator Lite がプッシュ通知を送信したときにユーザーに表示される内容を次のスクリーンショットに示します。

[Image: Outlook モバイルでのプッシュ通知を示すスクリーンショット。]

### AD FS アダプターと NPS 拡張機能

Authenticator Lite では、認証ごとに数値の一致が実施されます。 テナントで AD FS アダプターまたは NPS 拡張機能を使用している場合、ユーザーは Authenticator Lite 通知を完了できない可能性があります。 詳細については、「 [AD FS アダプター](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match#ad-fs-adapter) と [NPS 拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match#nps-extension)」を参照してください。

検証通知の詳細については、 [Microsoft Authenticator 認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app)に関するページを参照してください。

### 一般的な質問

次のセクションでは、一般的な質問の一覧を示します。

#### Authenticator Lite はブローカー アプリとして機能しますか?

いいえ。Authenticator Lite はプッシュ通知と TOTP でのみ使用できます。

#### Authenticator Lite を SSPR に使用できますか?

いいえ。Authenticator Lite はプッシュ通知と TOTP でのみ使用できます。

#### Authenticator Lite は Outlook デスクトップ アプリで使用できますか?

いいえ。Authenticator Lite は Outlook モバイルでのみ使用できます。

#### ユーザーはどこで Authenticator Lite に登録できますか?

ユーザーは、モバイル Outlook からのみ Authenticator Lite に登録できます。 Authenticator Lite の登録は、 [マイ サインイン](https://aka.ms/mysignins)から管理されます。

#### ユーザーは Authenticator と Authenticator Lite を登録できますか?

デバイスに Authenticator を持つユーザーは、その同じデバイスに Authenticator Lite を登録できません。 ユーザーが Authenticator Lite の登録を行い、その後 Authenticator をダウンロードした場合は、両方を登録できます。 ユーザーが 2 つのデバイスを持っている場合は、一方に Authenticator Lite を登録し、もう一方に Authenticator を登録できます。

### 既知の問題

次の問題がわかっている。

#### SSPR 通知

Outlook の TOTP コードは SSPR で動作しますが、プッシュ通知は機能せず、エラーが返されます。

#### 追加された条件付きアクセスの評価がログに表示されている

条件付きアクセス ポリシーは、ユーザーが Outlook アプリを開いて Authenticator Lite に登録する資格があるかどうかを判断するたびに評価されます。 これらのチェックはログに表示される場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-expected-inbound-assertions"} -->
## フェデレーション IdP からの MFA 要求を使用して Microsoft Entra ID 多要素認証 (MFA) コントロールを満たす - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-expected-inbound-assertions
- Summary: Microsoft Entra ID 多要素認証 (MFA) の SAML/WSFed アサーションについて説明します。

このドキュメントでは、Security Assertions Markup Language (SAML) および WS-Fed フェデレーション用に構成された acceptIfMfaDoneByFederatedIdp および enforceMfaByFederatedIdp の [federatedIdpMfaBehaviour](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-fed) 値を優先するために、Microsoft Entra ID が[フェデレーション ID プロバイダー (IdP)](https://learn.microsoft.com/ja-jp/graph/api/domain-post-federationconfiguration#federatedidpmfabehavior-values) に要求するアサーションについて説明します。

ヒント

フェデレーション IdP による Microsoft Entra ID の構成は、**省略可能**です。 Microsoft Entra では、Microsoft Entra ID で利用可能な [認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication) を推奨しています。

- Microsoft Entra ID には、フェデレーション IdP を経由しなければ使用できなかった証明書やスマートカードを用いた認証方法のサポートが含まれており、その中には [Entra 証明書ベースの認証も含まれます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication)
- Microsoft Entra ID には、サードパーティの MFA プロバイダーとの [外部認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-external-method-manage) の統合をサポートが含まれています。
- フェデレーション IdP と統合されたアプリケーションは、[Microsoft Entra ID と直接統合](https://learn.microsoft.com/ja-jp/entra/architecture/migration-best-practices)できます。

### WS-Fed または SAML 1.1 フェデレーション IdP の使用

管理者が必要に応じて、WS-Fed フェデレーションを使用して [フェデレーション IdP](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-fed) を使用するように Microsoft Entra ID テナントを構成すると、Microsoft Entra は認証のために IdP にリダイレクトし、SAML 1.1 アサーションを含む要求セキュリティ トークン応答 (RSTR) の形式で応答を期待します。 そのように構成されている場合、次の 2 つの要求のいずれかが存在する場合、Microsoft Entra は IdP によって実行された MFA を受け入ります。

- `http://schemas.microsoft.com/claims/multipleauthn`
- `http://schemas.microsoft.com/claims/wiaormultiauthn`

これらは、`AuthenticationStatement` 要素の一部としてアサーションに含めることができます。 例えば：

```xml
 <saml:AuthenticationStatement
    AuthenticationMethod="http://schemas.microsoft.com/claims/multipleauthn" ..>
    <saml:Subject> ... </saml:Subject>
</saml:AuthenticationStatement>
```

または、`AttributeStatement` 要素の一部としてアサーションに含めることができます。 例えば：

```xml
<saml:AttributeStatement>
  <saml:Attribute AttributeName="authenticationmethod" AttributeNamespace="http://schemas.microsoft.com/ws/2008/06/identity/claims">
       <saml:AttributeValue>...</saml:AttributeValue> 
      <saml:AttributeValue>http://schemas.microsoft.com/claims/multipleauthn</saml:AttributeValue>
  </saml:Attribute>
</saml:AttributeStatement>
```

#### WS-Fed または SAML 1.1 でのサインイン頻度とセッション制御の条件付きアクセス ポリシーの使用

[サインイン頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-session#sign-in-frequency) では UserAuthenticationInstant (SAML アサーション `http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationinstant`) が使用されます。これは、SAML1.1/WS-Fed のパスワードを使用した第 1 要素認証の AuthInstant です。

### SAML 2.0 フェデレーション IdP の使用

必要に応じて、管理者が SAMLP/SAML 2.0 フェデレーションを使用して フェデレーション IdPを使用するように Microsoft Entra ID テナントを構成すると、Microsoft Entra は認証のために IdP にリダイレクトされ、SAML 2.0 アサーションを含む応答が必要になります。 受信 MFA アサーションは、`AuthnContext` の `AuthnStatement` 要素に存在する必要があります。

```xml
<AuthnStatement AuthnInstant="2024-11-22T18:48:07.547Z">
    <AuthnContext>
        <AuthnContextClassRef>http://schemas.microsoft.com/claims/multipleauthn</AuthnContextClassRef>
    </AuthnContext>
</AuthnStatement>
```

その結果、受信した MFA アサーションが Microsoft Entra によって処理されるには、それらは**必ず**`AuthnContext` 要素内に存在する必要があります`AuthnStatement`。 この方法で提示できるメソッドは 1 つだけです。

#### SAML 2.0 でのサインイン頻度とセッション制御の条件付きアクセス ポリシーの使用

[サインイン頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-session#sign-in-frequency) では、`AuthnStatement`で提供される MFA 認証または First Factor 認証の AuthInstant が使用されます。 ペイロードの `AttributeReference` セクションで共有されているアサーションは、`http://schemas.microsoft.com/ws/2017/04/identity/claims/multifactorauthenticationinstant`を含め、無視されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-manage-oath-tokens"} -->
## Microsoft Entra ID で OATH トークンを管理する方法 (プレビュー) - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-manage-oath-tokens
- Summary: Microsoft Entra ID で OATH トークンを管理して、サインイン イベントの改善とセキュリティ保護に役立てる方法について説明します。

このトピックでは、ハードウェア OATH トークンのアップロード、アクティブ化、割り当てに使用できる Microsoft Graph API など、Microsoft Entra ID でハードウェア OATH トークンを管理する方法について説明します。

### 認証方法ポリシーでハードウェア OATH トークンを管理する (プレビュー)

Microsoft Graph API または Microsoft Entra 管理センターを使用して、認証方法ポリシーでのハードウェア OATH トークンの表示と有効化を行うことができます。

- API を使用してハードウェア OATH トークン ポリシーの状態を表示するには:

    ```https
    GET https://graph.microsoft.com/beta/policies/authenticationMethodsPolicy/authenticationMethodConfigurations/hardwareOath
    ```
- API を使用してハードウェア OATH トークン ポリシーを有効にするには。

    ```https
    PATCH https://graph.microsoft.com/beta/policies/authenticationMethodsPolicy/authenticationMethodConfigurations/hardwareOath
    ```

    要求本文に以下を追加します。

    ```https
    {
      "state": "enabled"
    }
    ```

Microsoft Entra 管理センターでハードウェア OATH トークンを有効にするには:

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**&gt;**Hardware OATH トークン (プレビュー)** に移動します。
3. [を有効にする] を選択し、ポリシーに含めるユーザーのグループを選択して、[の保存] 選択します。

    [Image: Microsoft Entra 管理センターでハードウェア OATH トークンを有効にする方法のスクリーンショット。]

ハードウェア OATH トークン [を管理するには、認証方法ポリシーに移行](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-methods-manage) することをお勧めします。 レガシ MFA ポリシーで OATH トークンを有効にする場合は、Microsoft Entra 管理センターのポリシーを認証ポリシー管理者として参照します。 **Entra ID**&gt;**Multifactor 認証**&gt;**追加のクラウドベースの多要素認証設定**。 **モバイル アプリまたはハードウェア トークンからの確認コード**のチェック ボックスをオフにします。

### サード パーティ製ソフトウェア OATH トークンの管理

サード パーティ製ソフトウェア OATH トークンは、既定でサインインに対して有効になっています。 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)は、これらを無効にして、ユーザーがサードパーティの ID プロバイダーからのワンタイム パスワードでサインインできないようにすることができます。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**サードパーティ ソフトウェア OATH トークン**に移動します。
3. **Enable** コントロールの silder を移動して、ユーザーがサード パーティ製ソフトウェア OATH トークンを使用してサインインできないようにします。
4. [ **確認]** をクリックし、[保存] をクリック **します**。

### シナリオ: 管理者がハードウェア OATH トークンの作成、割り当て、アクティブ化を行う

このシナリオでは、必要な API 呼び出しや検証手順など、管理者としてハードウェア OATH トークンの作成、割り当て、アクティブ化を行う方法について説明します。 これらの API を呼び出し、要求応答のサンプルを検査するために必要なアクセス許可の詳細については、「 [hardwareOathTokenAuthenticationMethodDevice の作成](https://learn.microsoft.com/ja-jp/graph/api/authenticationmethoddevice-post-hardwareoathdevices?view=graph-rest-beta&preserve-view=true)」を参照してください。

注

ポリシーの反映には最大で 20 分かかる可能性があります。 ユーザーがハードウェア OATH トークンを使用してサインインし、 [セキュリティ情報](https://mysignins.microsoft.com/security-info)に表示されるまで、ポリシーが更新されるまでに 1 時間を許可します。

グローバル管理者がトークンを作成してユーザーに割り当てる例を見てみましょう。 アクティブ化しないで割り当てを許可できます。

この例の POST の本文では、デバイスから **serialNumber** を見つけることができ、 **secretKey** が配信されます。

```https
POST https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices
{ 
"serialNumber": "GALT11420104", 
"manufacturer": "Thales", 
"model": "OTP 110 Token", 
"secretKey": "C2dE3fH4iJ5kL6mN7oP1qR2sT3uV4w", 
"timeIntervalInSeconds": 30, 
"assignTo": {"id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"}
}
```

応答には、トークン **ID** と、トークンが割り当てられているユーザー **ID** が含まれます。

```http
{
    "@odata.context": "https://graph.microsoft.com/beta/$metadata#directory/authenticationMethodDevices/hardwareOathDevices/$entity",
    "id": "3dee0e53-f50f-43ef-85c0-b44689f2d66d",
    "displayName": null,
    "serialNumber": "GALT11420104",
    "manufacturer": "Thales",
    "model": "OTP 110 Token",
    "secretKey": null,
    "timeIntervalInSeconds": 30,
    "status": "available",
    "lastUsedDateTime": null,
    "hashFunction": "hmacsha1",
    "assignedTo": {
        "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
        "displayName": "Test User"
    }
}
```

認証ポリシー管理者がトークンをアクティブ化する方法を次に示します。 要求本文の確認コードを、実際のハードウェア OATH トークンのコードに置き換えます。

```https
POST https://graph.microsoft.com/beta/users/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/authentication/hardwareOathMethods/3dee0e53-f50f-43ef-85c0-b44689f2d66d/activate

{ 
    "verificationCode" : "903809" 
}
```

トークンがアクティブ化されたことを検証するには、テスト ユーザーとして [セキュリティ情報](https://aka.ms/mysecurityinfo) にサインインします。 Microsoft Authenticator からのサインイン要求の承認を求めるメッセージが表示されたら、[確認コードを使用する] を選択します。

GET を使用してトークンの一覧を表示できます。

```https
GET https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices 
```

この認証ポリシー管理者の例では、1 つのトークンを作成します。

```https
POST https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices
```

要求本文に以下を追加します。

```https
{ 
"serialNumber": "GALT11420104", 
"manufacturer": "Thales", 
"model": "OTP 110 Token", 
"secretKey": "abcdef2234567abcdef2234567", 
"timeIntervalInSeconds": 30, 
"hashFunction": "hmacsha1" 
}

```

応答にはトークン ID が含まれています。

```http
#### Response
{
    "@odata.context": "https://graph.microsoft.com/beta/$metadata#directory/authenticationMethodDevices/hardwareOathDevices/$entity",
    "id": "3dee0e53-f50f-43ef-85c0-b44689f2d66d",
    "displayName": null,
    "serialNumber": "GALT11420104",
    "manufacturer": "Thales",
    "model": "OTP 110 Token",
    "secretKey": null,
    "timeIntervalInSeconds": 30,
    "status": "available",
    "lastUsedDateTime": null,
    "hashFunction": "hmacsha1",
    "assignedTo": null
}
```

認証ポリシー管理者またはエンド ユーザーは、トークンの割り当てを解除できます。

```https
DELETE https://graph.microsoft.com/beta/users/66aa66aa-bb77-cc88-dd99-00ee00ee00ee/authentication/hardwareoathmethods/6c0272a7-8a5e-490c-bc45-9fe7a42fc4e0
```

この例では、トークン ID が 3dee0e53-f50f-43ef-85c0-b44689f2d66d であるトークンの削除方法を示します。

```https
DELETE https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices/3dee0e53-f50f-43ef-85c0-b44689f2d66d
```

### シナリオ: 管理者は、ユーザーがアクティブ化するハードウェア OATH トークンを作成して割り当てます

このシナリオでは、全体管理者がトークンを作成して割り当てます。その後、ユーザーはセキュリティ情報ページまたは Microsoft Graph Explorer を使用してトークンをアクティブ化できます。 トークンを割り当てると、ユーザーが [セキュリティ情報](https://aka.ms/mysecurityinfo) にサインインしてトークンをアクティブ化するための手順を共有できます。 [**Add sign-in method]\(サインイン方法の追加**\)&gt;**Hardware トークンを**選択できます。 ユーザーはハードウェア トークンのシリアル番号を入力する必要があります。番号は通常、デバイスの裏面に記載されています。

```https
POST https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices
{ 
"serialNumber": "GALT11420104", 
"manufacturer": "Thales", 
"model": "OTP 110 Token", 
"secretKey": "C2dE3fH4iJ5kL6mN7oP1qR2sT3uV4w", 
"timeIntervalInSeconds": 30, 
"assignTo": {"id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"}
}
```

認証管理者は、ユーザーにトークンを割り当てることができます。

```https
POST https://graph.microsoft.com/beta/users/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/authentication/hardwareOathMethods
{
    "device": 
    {
        "id": "6c0272a7-8a5e-490c-bc45-9fe7a42fc4e0" 
    }
}
```

セキュリティ情報でユーザーがハードウェア OATH トークンを自分でアクティブ化する手順は次のとおりです。

1. [セキュリティ情報](https://aka.ms/mysecurityinfo)にサインインします。
2. [ **サインイン方法の追加]** を選択し、[ **ハードウェア トークン**] を選択します。

    [Image: [セキュリティ情報] に新しいサインイン方法を追加する方法のスクリーンショット。]
3. ハードウェア トークン選択した後、[の追加] を選択します。

    [Image: セキュリティ情報にハードウェア OATH トークンを追加する方法のスクリーンショット。]
4. デバイスの背面でシリアル番号を確認し、それを入力して、[次へ]選択します。

    [Image: ハードウェア OATH トークンのシリアル番号を追加する方法のスクリーンショット。]
5. この方法を選択して多要素認証を完了するのに役立つフレンドリ名を作成し、[次へ]選択します。

    [Image: ハードウェア OATH トークンのフレンドリ名を追加する方法のスクリーンショット。]
6. デバイスのボタンをタップしたときに表示されるランダムな確認コードを入力します。 30 秒ごとにコードを更新するトークンの場合は、コードを入力し、1 分以内に [次へ]選択する必要があります。 60 秒ごとに更新されるトークンの場合は、2 分の余裕があります。

    [Image: ハードウェア OATH トークンをアクティブ化する検証コードを追加する方法のスクリーンショット。]
7. ハードウェア OATH トークンが正常に追加されたことを確認したら、[完了]選択します。

    [Image: 追加後のハードウェア OATH トークンのスクリーンショット。]
8. 使用可能な認証方法の一覧にハードウェア OATH トークンが表示されます。

    [Image: セキュリティ情報のハードウェア OATH トークンのスクリーンショット。]

ユーザーが Graph Explorer を使用してハードウェア OATH トークンを自分でアクティブ化する手順は次のとおりです。

1. Microsoft Graph Explorer を開き、サインインして、必要なアクセス許可に同意します。
2. 必要なアクセス許可を持っていることを確認します。 ユーザーが API 操作のセルフサービスを実行できるためには、管理者が `Directory.Read.All`、`User.Read.All`、`User.ReadWrite.All` に同意する必要があります。
3. 自分のアカウントに割り当てられていて、まだアクティブ化されていないハードウェア OATH トークンの一覧を取得します。

    ```https
    GET https://graph.microsoft.com/beta/me/authentication/hardwareOathMethods
    ```
4. トークン デバイスの **ID を** コピーし、URL の末尾に */activate* を追加します。 要求本文に確認コードを入力し、コードが変更される前に POST 呼び出しを送信する必要があります。

    ```https
    POST https://graph.microsoft.com/beta/me/authentication/hardwareOathMethods/b65fd538-b75e-4c88-bd08-682c9ce98eca/activate
    ```

    要求本文:

    ```https
    {
       "verificationCode": "988659"
    }
    ```

### シナリオ: 管理者は、ユーザーが自己割り当ておよびアクティブ化する複数のハードウェア OATH トークンを一括で作成します

このシナリオでは、認証ポリシー管理者が割り当てなしでトークンを作成し、ユーザーはトークンを自己割り当ておよびアクティブ化します。 新しいトークンをテナントにまとめてアップロードできます。 ユーザーは [セキュリティ情報](https://aka.ms/mysecurityinfo) にサインインしてトークンをアクティブ化できます。 [**Add sign-in method]\(サインイン方法の追加**\)&gt;**Hardware トークンを**選択できます。 ユーザーはハードウェア トークンのシリアル番号を入力する必要があります。番号は通常、デバイスの裏面に記載されています。

トークンが特定のユーザーによってのみアクティブ化されることを、より確実に保証するには、トークンをユーザーに割り当てて、自分でアクティブ化するようそのユーザーにデバイスを送ることができます。

```https
PATCH https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices
{
"@context":"#$delta", 
"value": [ 
    { 
        "@contentId": "1", 
        "serialNumber": "GALT11420108", 
        "manufacturer": "Thales", 
        "model": "OTP 110 Token", 
        "secretKey": "abcdef2234567abcdef2234567", 
        "timeIntervalInSeconds": 30, 
        "hashFunction": "hmacsha1" 
        },
    { 
        "@contentId": "2", 
        "serialNumber": "GALT11420112", 
        "manufacturer": "Thales", 
        "model": "OTP 110 Token", 
        "secretKey": "2234567abcdef2234567abcdef", 
        "timeIntervalInSeconds": 30, 
        "hashFunction": "hmacsha1" 
        }
    ]          
} 
```

### ハードウェア OATH トークンに関する問題のトラブルシューティング

このセクションでは、一般的なものについて説明します

#### ユーザーが同じシリアル番号を持つ 2 つのトークンを持っている

ユーザーは、認証方法として同じハードウェア OATH トークンの 2 つのインスタンスを登録している可能性があります。 これは、レガシ トークンが Microsoft Graph を使用してアップロードされた後に、Microsoft Entra 管理センターの **OATH トークン (プレビュー)** から削除されない場合に発生します。

この場合、トークンの両方のインスタンスがユーザーに登録されたものとして一覧に表示されます。

```https
GET https://graph.microsoft.com/beta/users/{user-upn-or-objectid}/authentication/hardwareOathMethods
```

トークンの両方のインスタンスは、Microsoft Entra 管理センターの **OATH トークン (プレビュー)** にも表示されます。

[Image: Microsoft Entra 管理センターの重複するトークンのスクリーンショット。]

レガシ トークンを特定して削除するには、次の手順を実行します。

1. ユーザーのすべてのハードウェア OATH トークンの一覧を表示します。

    ```https
    GET https://graph.microsoft.com/beta/users/{user-upn-or-objectid}/authentication/hardwareOathMethods
    ```

    両方のトークンの **ID を** 見つけて、重複するトークンの **serialNumber を** コピーします。
2. レガシ トークンを特定します。 次のコマンドの応答では、トークンが 1 つだけ返されます。 そのトークンは、Microsoft Graph を使用して作成されたものです。

    ```https
    GET https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices?$filter=serialNumber eq '20033752'
    ```
3. レガシ トークンの割り当てをユーザーから削除します。 新しいトークンの **ID が** わかったら、手順 1 で返された一覧からレガシ トークンの **ID を** 識別できます。 レガシ トークン ID を使用して URL を作成 **します**。

    ```https
    DELETE https://graph.microsoft.com/beta/users/{user-upn-or-objectid}/authentication/hardwareOathMethods/{legacyHardwareOathMethodId}
    ```
4. この呼び出しでレガシ トークン **ID を** 使用して、レガシ トークンを削除します。

    ```https
    DELETE https://graph.microsoft.com/beta/directory/authenticationMethodDevices/hardwareOathDevices/{legacyHardwareOathMethodId}
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-number-match"} -->
## Authenticator の MFA プッシュ通知での番号照合のしくみ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match
- Summary: Microsoft Authenticator の多要素認証通知で番号照合を使用する方法について説明します。

この記事では、Authenticator プッシュ通知での番号の一致によってユーザーサインインのセキュリティが向上する方法について説明します。 数値照合は、Authenticator の従来の第 2 要素通知への重要なセキュリティ アップグレードです。

すべての Authenticator プッシュ通知に対して、番号照合が有効になります。

### 数値一致シナリオ

番号照合は、次のシナリオで使用できます。 有効にすると、すべてのシナリオで番号照合がサポートされます。

- MFA
- セルフサービス パスワード リセット (SSPR)
- Authenticator アプリのセットアップ中に SSPR と MFA の登録を組み合わせたもの
- Active Directoryフェデレーションサービス(AD FS)アダプター
- ネットワーク ポリシー サーバー (NPS) 拡張機能

Apple Watch または Android ウェアラブル デバイスのプッシュ通知では、番号照合はサポートされていません。 ウェアラブル デバイスのユーザーは、電話番号の照合が有効になっているときに、電話を使用して通知を承認する必要があります。

#### 多要素認証

ユーザーが Authenticator を使用して MFA プッシュ通知に応答すると、数値が表示されます。 承認を完了するには、その番号をアプリに入力する必要があります。 MFA を設定する方法の詳細については、「 [チュートリアル: Microsoft Entra 多要素認証を使用してユーザー サインイン イベントをセキュリティで保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)する」を参照してください。

[Image: サインイン ページの番号と、Authenticator for Android の承認画面に一致する更新後の番号を示すスクリーンショット。]

#### SSPR

Authenticator を使用する SSPR では、ユーザーが Authenticator を使用する場合に番号照合が必要です。 SSPR 中、サインイン ページには、ユーザーが Authenticator 通知に入力する必要がある番号が表示されます。 SSPR の設定方法の詳細については、「 [チュートリアル: ユーザーが自分のアカウントのロックを解除したり、パスワードをリセットしたりできるようにする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-deployment)」を参照してください。

#### 統合された登録

Authenticator との統合された登録には、番号の一致が必要です。 ユーザーが認証システムをセットアップするために統合登録を行う場合、ユーザーはアカウントを追加するための通知を承認する必要があります。 この通知には、ユーザーが Authenticator 通知に入力する必要がある番号が表示されます。 統合登録を設定する方法の詳細については、「 [統合されたセキュリティ情報の登録を有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-registration-mfa-sspr-combined)」を参照してください。

#### AD FS アダプター

AD FS アダプターには、サポートされているバージョンの Windows Server で番号の一致が必要です。 以前のバージョンでは、ユーザーには引き続き **Approve**/**Deny** エクスペリエンスが表示され、アップグレードするまで番号の一致は表示されません。 AD FS アダプターは、次の表のいずれかの更新プログラムをインストールした後にのみ、番号照合をサポートします。 AD FS アダプターを設定する方法の詳細については、「 [Windows Server で AD FS を使用するように Microsoft Entra Multifactor Authentication Server を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-adfs-windows-server)」を参照してください。

注

修正プログラムが適用されていないバージョンの Windows Server では、番号の照合はサポートされていません。 ユーザーには引き続き **承認**/**Deny** エクスペリエンスが表示され、これらの更新プログラムが適用されない限り、番号の一致は表示されません。

| バージョン | 更新 |
| --- | --- |
| Windows Server 2022 | [2021 年 11 月 9 日 — KB5007205 (OS ビルド 20348.350)](https://support.microsoft.com/topic/november-9-2021-kb5007205-os-build-20348-350-af102e6f-cc7c-4cd4-8dc2-8b08d73d2b31) |
| Windows Server 2019 | [2021 年 11 月 9 日 — KB5007206 (OS ビルド 17763.2300)](https://support.microsoft.com/topic/november-9-2021-kb5007206-os-build-17763-2300-c63b76fa-a9b4-4685-b17c-7d866bb50e48) |
| Windows Server 2016 | [2021 年 10 月 12 日 — KB5006669 (OS ビルド 14393.4704)](https://support.microsoft.com/topic/october-12-2021-kb5006669-os-build-14393-4704-bcc95546-0768-49ae-bec9-240cc59df384) |

#### NPS 拡張機能

NPS では番号の照合はサポートされていませんが、最新の NPS 拡張機能では、Authenticator で使用可能な TOTP、その他のソフトウェア トークン、ハードウェア FOB などの時間ベースのワンタイム パスワード (TOTP) メソッドがサポートされています。 TOTP サインインは、代替の **Approve**/**Deny** エクスペリエンスよりも優れたセキュリティを提供します。 最新バージョンの [NPS 拡張機能](https://www.microsoft.com/download/details.aspx?id=54688)を実行していることを確認します。

NPS 拡張機能バージョン 1.2.2216.1 以降で RADIUS 接続を実行するユーザーは、 **承認**/**Deny** の代わりに TOTP メソッドを使用してサインインするように求められます。 この動作を得るには、ユーザーは TOTP 認証方法を登録する必要があります。 TOTP メソッドが登録されていない場合、ユーザーは引き続き **[承認**/**Deny**] を表示します。

これらの以前のバージョンの NPS 拡張機能を実行している組織は、ユーザーに TOTP の入力を要求するようにレジストリを変更できます。

- 1.2.2131.2
- 1.2.1959.1
- 1.2.1916.2
- 1.1.1892.2
- 1.0.1850.1
- 1.0.1.41
- 1.0.1.40

注

1.0.1.40 より前のバージョンの NPS 拡張機能では、番号一致によって適用される TOTP はサポートされていません。 これらのバージョンでは引き続き **Approve**/**Deny** が使用されます。

レジストリ エントリを作成して、プッシュ通知の **[承認**]/**Deny** オプションをオーバーライドするには、代わりに TOTP が必要です。

1. NPS サーバーで、レジストリ エディターを開きます。
2. `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\AzureMfa` にアクセスします。
3. 次の文字列と値のペアを作成します。

    - 名前: `OVERRIDE_NUMBER_MATCHING_WITH_OTP`
    - 値 = `TRUE`
4. NPS サービスを再起動します。

さらに：

- TOTP を実行するユーザーは、認証方法または他のハードウェアまたはソフトウェア OATH トークンとして Authenticator が登録されている必要があります。 TOTP メソッドを使用できないユーザーは常に、1.2.2216.1 より前のバージョンの NPS 拡張機能を使用している場合は、プッシュ通知で **承認**/**Deny** オプションが表示されます。
- NPS 拡張機能がインストールされている NPS サーバーは、パスワード認証プロトコル (PAP) を使用するように構成する必要があります。 詳細については、[ユーザーが使用できる認証方法の決定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension#determine-which-authentication-methods-your-users-can-use)に関するページを参照してください。

    Von Bedeutung

    MSCHAPv2 は TOTP をサポートしていません。 NPS サーバーが PAP を使用するように構成されていない場合、ユーザーの承認は、イベント ビューアーの NPS 拡張機能サーバーの **AuthZOptCh** ログのイベントで失敗します。

    - Azure MFA の NPS 拡張機能: 認証拡張機能でユーザー `npstesting_ap`に対して要求されたチャレンジ。

    PAP をサポートするように NPS サーバーを構成できます。 PAP がオプションでない場合は、`OVERRIDE_NUMBER_MATCHING_WITH_OTP = FALSE` を **承認**/**拒否**プッシュ通知にフォールバックするように設定します。

組織でリモート デスクトップ ゲートウェイを使用し、TOTP コードに登録されたユーザーと Authenticator プッシュ通知を使用している場合、ユーザーは Microsoft Entra MFA チャレンジを満たできず、リモート デスクトップ ゲートウェイのサインインが失敗します。 この場合は、`OVERRIDE_NUMBER_MATCHING_WITH_OTP = FALSE` を **承認**/**拒否** のプッシュ通知にフォールバックするように設定し、Authenticator を使います。

### Authenticator アプリの同一デバイス番号の照合

ユーザーは、認証アプリと同じデバイス上にある Teams や Outlook などの Microsoft モバイル アプリで、番号の照合を使った MFA または電話でのサインインを行うときに、番号を入力する代わりに、メッセージが表示されたら **[承認]**/**[拒否]** を選択できます。 Microsoft Edge、Chrome、または Safari の Web ブラウザーでサインインするユーザーは、サインインする番号を引き続き入力します。

これにより、Authenticator を実行するのと同じデバイスで番号照合を使用してサインインするユーザーのエクスペリエンスが大幅に向上します。 サインインを開始したデバイスにのみプロンプトが表示されるため、 **Approve**/**Deny** に切り替えることでユーザーのリスクが高まるリスクはありません。

プラットフォーム固有のシナリオの詳細については、このトピックで説明します。

注

次のシナリオでは、ユーザーは Authenticator と同じデバイスでサインインします。 ユーザーが別のデバイスで番号の照合を完了しても、エクスペリエンスは変わりません。

#### 準備する方法

管理者は、準備するために何も構成する必要はありません。 ユーザーは、最新バージョンの Microsoft Authenticator のみを実行する必要があります。

## [iOS](#tab/iOS)
##### ユーザー エクスペリエンスの変更

| Scenario | エクスペリエンスの変更 |
| --- | --- |
| ユーザーは Authenticator にサインインして、多要素認証 (MFA) に使用するアカウントをアップグレードします。 | はい。 ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 Microsoft の Authenticator などのモバイル アプリでは、通知をタップして [**承認**/**拒否**] を選択してサインイン要求に応答できます。 |
| ユーザーは、シングル サインオン (SSO) 拡張機能なしで Outlook や Teams などの Microsoft アプリにサインインします。 | はい。 ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 Outlookや Teams などの Microsoft モバイル アプリでは、通知をタップして **[承認]**/**[拒否]** を選択してサインイン要求に応答できます。 |
| ユーザーは、SSO 拡張機能を使用して Outlook や Teams などの Microsoft アプリにサインインします。 | はい。 ユーザーには **承認**/**拒否** プロンプトが表示されますが、サインインを完了するには Authenticator アプリを開く必要があります。 |
| ユーザーは、Edge や Chrome などのブラウザーにサインインします。 | No. ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 ブラウザーでは、通知をタップして番号を入力し、サインインを承認する必要があります。 |

## [Android](#tab/Android)
##### 同じデバイス番号の照合を行うときのユーザー エクスペリエンスの変更

| Scenario | エクスペリエンスの変更 |
| --- | --- |
| ユーザーは Authenticator にサインインして、多要素認証 (MFA) に使用するアカウントをアップグレードします。 | はい。 ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 Microsoft の Authenticator などのモバイル アプリでは、通知をタップして [**承認**/**拒否**] を選択し、サインイン要求に応答できます。 |
| ユーザーは、Outlook や Teams などの Microsoft アプリにサインインします。 | はい。 ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 Outlookや Teams などの Microsoft モバイル アプリでは、通知をタップして **[承認]**/**[拒否]** を選択してサインイン要求に応答できます。 |
| ユーザーは、Edge や Chrome などのブラウザーにサインインします。 | No. ユーザーは、サインイン画面に番号一致要求を含む通知を表示します。 ブラウザーでは、通知をタップして番号を入力し、サインインを承認する必要があります。 |

---

### よく寄せられる質問

このセクションでは、一般的な質問への回答を示します。

#### ユーザーは番号の照合をオプトアウトできますか?

いいえ。ユーザーは Authenticator プッシュ通知で番号の照合をオプトアウトできません。

#### Authenticator プッシュ通知が既定の認証方法として設定されている場合にのみ、番号照合が適用されますか?

はい。 ユーザーが別の既定の認証方法を持っている場合、既定のサインインに変更はありません。 既定のメソッドが Authenticator プッシュ通知の場合、番号の一致が取得されます。 既定のメソッドが、Authenticator または別のプロバイダーの TOTP など、他の方法である場合、変更はありません。

既定の方法に関係なく、Authenticator プッシュ通知でサインインするように求められたユーザーには、番号の一致が表示されます。 別のメソッドの入力を求められた場合、変更は表示されません。

#### 認証方法ポリシーで指定されていないが、レガシ MFA テナント全体のポリシーでモバイル アプリを介した通知が有効になっているユーザーはどうなりますか?

従来の MFA ポリシーで MFA プッシュ通知が有効になっているユーザーは、従来の MFA ポリシーで「モバイル アプリを介した通知」が有効になっている場合、番号の一致も表示されます。 認証方法ポリシーで Authenticator が有効になっているかどうかに関係なく、ユーザーは番号の一致を確認します。

[Image: モバイル アプリによる通知の設定を示すスクリーンショット。]

#### Azure Multifactor Authentication Server では、番号照合はサポートされていますか?

いいえ。Azure Multifactor Authentication Server でサポートされている機能ではないため、番号照合は適用されません。これは [非推奨です](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/microsoft-entra-change-announcements-september-2022-train/ba-p/2967454)。

#### ユーザーが古いバージョンの Authenticator を実行するとどうなりますか?

ユーザーが、番号照合をサポートしていない古いバージョンの Authenticator を実行している場合、認証は機能しません。 サインインに使用するには、Authenticator の最新バージョンにアップグレードする必要があります。

#### マッチ要求が表示された後、ユーザーはモバイル iOS デバイスで番号を再確認するにはどうすればよいですか?

モバイル iOS ブローカー フロー中、2 秒の遅延後に番号の一致要求が番号上に表示されます。 番号を再確認するには、[数値をもう **一度表示する**] を選択します。 このアクションは、モバイル iOS ブローカー フローでのみ発生します。

#### Apple Watch は Authenticator でサポートされていますか?

iOS 用の 2023 年 1 月の Authenticator リリースでは、Authenticator セキュリティ機能と互換性がないため、watchOS 用のコンパニオン アプリはありません。 Apple Watch に Authenticator をインストールまたは使用することはできません。 [Apple Watch から Authenticator を削除](https://support.apple.com/HT212064)し、別のデバイスで Authenticator でサインインすることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-registration-campaign"} -->
## 登録キャンペーンを実行してパスキーまたはMicrosoft Authenticatorを設定する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-registration-campaign
- Summary: Microsoft Entra ID で登録キャンペーンを実施し、より強固なサインイン セキュリティに向けて、ユーザーにパスキーまたは Microsoft Authenticator の利用を促す方法について説明します。

登録キャンペーンを使用すると、ユーザーがサインイン中にパスキーまたはMicrosoft Authenticatorを設定できるように微調整できます。 ユーザーが多要素認証 (MFA) を使用して対話型サインインを実行すると、対象となる認証方法を設定するように求められる場合があります。 ユーザーまたはグループを含めるか除外することで、誰に働きかけるかを制御し、安全性の低い認証方法からパスキーや Authenticator への移行を促す対象を絞ったキャンペーンを作成できます。

登録キャンペーンでは、次の 2 つの認証方法がサポートされています。

- **Passkey (FIDO2)**: ユーザーがパスキーを登録するようにナッジします。
- **Authenticator**: ユーザーに、プッシュ通知用の Authenticator をダウンロードして設定するよう促します。

登録キャンペーンでは、一度に 1 つの認証方法をターゲットにすることができます。

Important

パスキーが自動的に有効化され、登録キャンペーンの設定が**「マイクロソフト管理」**に変更された場合、こうした変更は、マイクロソフトが提供する SMS および音声認証の廃止に伴うものです。 SMS または音声に対して有効になっているユーザーは、パスキーに対して自動的に有効になり、パスキー登録の対象になります。 このパスキーの自動有効化と登録キャンペーンのロールアウトは一時的に停止できます。 オプトアウトの手順と制限については、[自動パスキー有効化を一時的にオプトアウトする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sms-voice-retirement#temporarily-opt-out-of-the-automatic-passkey-enablement)を参照してください。 一時的なオプトアウトでは、適用される提供終了日に対する適用からユーザーが除外されることはありません。

### 前提条件

2 つの登録キャンペーンから選択できます。

- **Authenticator キャンペーン**: アカウントに Authenticator プッシュ通知がまだ設定されていないユーザーを対象とします。 認証方法ポリシーで Authenticator のユーザーを有効にします。 **認証モード** は[ **任意]** または[ **プッシュ**]に設定する必要があります。 モードが **パスワードレス**に設定されている場合、ユーザーはナッジの対象になりません。 詳細については、「 [Authenticator でパスワードなしのサインインを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-phone)」を参照してください。 登録キャンペーンの対象となるユーザーも、この認証方法のスコープ内にある必要があります。
- **パスキー キャンペーン**: 認証方法ポリシーでパスキー (FIDO2) 認証方法を有効にします。 また、パスキー (FIDO2) メソッドの構成で **[セルフサービス セットアップを許可する** ]を有効にします。 詳細については、「 [パスキーを有効にする」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)参照してください。 登録キャンペーンの対象となるユーザーも、この認証方法のスコープ内にある必要があります。

必要に応じて、登録キャンペーンを構成する前に、各認証方法を登録したユーザーの数を決定します。 [認証方法のアクティビティ レポートを](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity#registration-details)参照してください。

### 登録キャンペーンのしくみ

登録キャンペーンでは、ユーザーが多要素認証 (MFA) を完了した後、より強力な認証方法 (パスキー (FIDO2) またはMicrosoft Authenticator) を設定するように求められます。

MFA の要件は、キャンペーンの状態とターゲット認証方法によって異なります。

| キャンペーンの状態 | 対象となる認証方法 | MFA要件 |
| --- | --- | --- |
| Microsoft による管理 | Microsoft Authenticator | ユーザーは、SMS または音声通話を使用して MFA を完了します。 |
| Microsoft による管理 | パスキー (FIDO2) | ユーザーは、任意の方法を使用して MFA を完了します。 |
| Enabled | Microsoft Authenticator | ユーザーは、任意の方法を使用して MFA を完了します。 |
| Enabled | パスキー (FIDO2) | ユーザーは、任意の方法を使用して MFA を完了します。 |

どちらのキャンペーンでも、ユーザーは対象の場合にのみメッセージが表示されます。 ユーザーの資格は、キャンペーンの状態と対象となる認証方法によって異なります。

注

ユーザーが通常のサインインを行う際に、セキュリティ情報の登録を管理するMicrosoft Entra 条件付きアクセス ポリシーが適用されてから、ユーザーが認証方法を設定するように微調整されます。 たとえば、条件付きアクセス ポリシーでセキュリティ情報の更新が内部ネットワークでのみ行われる必要がある場合、ユーザーは内部ネットワーク上に存在しない限り、プロンプトは表示されません。

### キャンペーンの状態を選択する

キャンペーンの状態によって、キャンペーン設定を構成および管理するユーザーが決まります。

| 都道府県 | キャンペーンを設定するユーザー |
| --- | --- |
| Microsoft による管理 | Microsoft対象の認証方法と設定を選択し、現在のベスト プラクティスに合わせて更新します。 含めるユーザーを定義します。 |
| Enabled | 対象となる認証方法、再通知設定、および含まれるユーザーを選択します。 |
| Disabled | 登録キャンペーンは無効になっています。 |

**Microsoftマネージド**を使用して、Microsoftの推奨設定を適用します。 対象のメソッドまたは再通知の動作を制御する必要がある場合、またはマイクロソフト管理下ではパスキー プロファイルが対象外のユーザーに対してパスキー キャンペーンを実行する必要がある場合は、**[有効]** を使用します。 詳細については、「Microsoftマネージド登録キャンペーンのパスキー プロファイルの適格性」を参照してください。

次の表に、各状態で制御する設定を示します。

| Setting | Microsoft による管理 | Enabled |
| --- | --- | --- |
| 対象となる認証方法 | Microsoftで設定 | パスキーまたは認証システム |
| スヌーズできる日数 | Microsoftで設定 | 0–14 |
| スヌーズ回数の制限 | Microsoftで設定 | オンまたはオフ |
| ユーザーとグループを含める/除外する | Configurable | Configurable |

### マイクロソフト管理状態

**Microsoftマネージド**状態では、Microsoftテナントの認証方法の構成に基づいて対象となる認証方法を選択し、対応する推奨設定を適用します。 対象ユーザーでパスキーが有効になっている場合、マイクロソフトはパスキー (FIDO2) を対象とし、パスキーは有効になっていないものの Authenticator が有効になっている場合は、Microsoft Authenticator を対象とします。

次の表は、各メソッドについて Microsoft が適用する設定と利用資格を示しています。

| 財産 | Microsoft Authenticator | パスキー (FIDO2) |
| --- | --- | --- |
| スヌーズできる日数 | 1 | 1 |
| スヌーズ回数の制限 | 有効: 3回スヌーズ後、登録が必要です | 無効: スヌーズ回数無制限 |
| 対象ユーザー | 以下 **のすべてを** 満たすユーザー:音声通話またはテキスト メッセージ (SMS) を使用して MFA を実行する認証方法ポリシーで Authenticator プッシュ通知が有効になっている• Authenticator のプッシュ通知をまだ設定していない | 以下 **のすべてを** 満たすユーザー:• いずれかの MFA 方法でサインインする• 少なくとも 1 つの対象のパスキー プロファイルに属している (Microsoft 管理の登録キャンペーンにおけるパスキー プロファイルの対象条件を参照) |

#### マイクロソフトが管理する登録キャンペーンのパスキー プロファイルの適格性

登録キャンペーンが **Microsoft managed** 状態にあり、パスキーを対象としている場合、スコープ内の各ユーザーのパスキー プロファイルは、サインイン時に確認されます。 ユーザーが、次の条件を満たす**少なくとも 1 つ**のパスキー プロファイル構成の対象である場合、ユーザーは微調整されます。 このチェックは **有効** な状態では適用されません。

| パスキー プロファイル構成 | 詳細情報 |
| --- | --- |
| 無制限 | パスキー プロファイルの制限はありません。 |
| 同期済みのみ | 同期済みのパスキーのみ。 キーの制限はありません。 |
| デバイスにのみバインド 가능 | デバイスに紐づけられたパスキーのみ。 キーの制限はありません。 |
| AAGUID 制限付き | 許可リストには、次のプロバイダーに対して少なくとも 1 つの AAGUID が含まれています。• iCloud キーチェーン• Google パスワード マネージャー (GPM)• Microsoft Authenticator のパスキー• Windows 版 Microsoft Entra パスキー |
| 構成証明が適用されているデバイスバインド | キーの制限は評価されません。 |

AAGUID 制限付きプロファイルの場合:

- 前の表のプロバイダーに対して許可リストに少なくとも 1 つの AAGUID が含まれている限り、他の AAGUID を追加できます。
- **除外** リストと **ブロック** リストは、キャンペーンの適格性の判定では無視されます。 管理者は **[除外** ] または [ **ブロック**] にエントリを含めることができますが、ターゲット ロジックでは適格性を評価しません。
- iCloud キーチェーンまたは Google パスワード マネージャーの AAGUID の場合は、 **同期された** パスキー プロファイルの種類を選択します。 Windows AAGUID における Microsoft Authenticator パスキーまたは Microsoft Entra パスキーには、**デバイス バインド** パスキー プロファイルの種類を選択します。 同期された AAGUID とデバイスバインド AAGUID の組み合わせで、パスキー プロファイルの種類の両方を選択します。

注

ユーザーがナッジの対象となるには、対象となるパスキー プロファイルが **1 つ** あれば十分です。 1 人のユーザーが複数のパスキー プロファイルに含まれており、そのうちの 1 つが上記の条件を満たしている場合、そのユーザーは対象となります。

### 有効な状態

**[有効]** 状態では、対象の認証方法を選択し、再通知設定と含まれるユーザーを構成します。 再通知の設定 (再通知が許可される日数と、スヌーズが制限されているかどうかを示す日数) は、両方の方法で同じオプションです。適格性ルールは方法によって異なります。

次の表に、各メソッドの構成と適格性を示します。

| Setting | Microsoft Authenticator | パスキー (FIDO2) |
| --- | --- | --- |
| スヌーズできる日数 | 0–14 | 0–14 |
| スヌーズ回数の制限 | [有効] または [無効] | [有効] または [無効] |
| 対象ユーザー | 以下 **のすべてを** 満たすユーザー:• いずれかの MFA 方法でサインインする認証方法ポリシーで Authenticator プッシュ通知が有効になっている• Authenticator のプッシュ通知をまだ設定していない | 以下 **のすべてを** 満たすユーザー:• いずれかの MFA 方法でサインインする• **任意**のパスキー プロファイル構成に含まれる |

**有効**な状態では、Microsoftマネージド passkey-profile の適格性チェックは適用されません。 たとえば、有効な状態を使用して、Microsoftマネージド状態のスコープ内にない AAGUID 制限を持つ同期されたパスキーをデプロイします。

### スヌーズ機能

ユーザーは、[ **今のところスキップ**] を選択することで、対象となる認証方法のセットアップを延期できます。 スヌーズ回数が制限されている場合、ユーザーは登録が必要になるまで最大3回スヌーズできます。 スヌーズの回数に制限がない場合、ユーザーは無期限にスヌーズできます。 再通知期間が経過すると、次回サインインして MFA を実行すると、ユーザーに再度メッセージが表示されます。

登録キャンペーンの状態が **[有効]** に設定されている場合は、次の設定を使用して再通知エクスペリエンスを構成します。

| Setting | 説明 |
| --- | --- |
| **スヌーズできる日数** | 連続するプロンプトの間隔を設定します。 たとえば、期間が 3 日間の場合、登録をスキップしたユーザーは 3 日間再び求められません。 |
| **スヌーズ回数の制限** | **有効**: ユーザーはプロンプトを 3 回スキップできます。その後、対象の認証方法を登録する必要があります。**無効**: ユーザーは、無制限の回数だけスヌーズできます。 |

注

**スヌーズ回数の制限** が **有効** に設定されている場合、スヌーズ回数はユーザーごとに追跡され、キャンペーンの再起動や設定変更後も維持されます（ターゲティング方法の更新を含む）。

### ユーザー エクスペリエンス

#### Authenticator キャンペーン

Authenticator 登録キャンペーンの対象になると、次のフローが発生します。

1. MFA を完了する必要があります。
2. Authenticator プッシュ通知が有効になっていて、設定されていない場合は、サインイン エクスペリエンスを向上させるために Authenticator を設定するように求められます。

    パスワードレス サインイン、セルフサービス パスワード リセット、セキュリティの既定値など、その他のセキュリティ機能でも、認証方法を設定するように求められる場合があります。

    [Image: ユーザーに Authenticator の設定を求める登録キャンペーンプロンプトを示すスクリーンショット。]
3. [ **次へ** ] を選択し、Authenticator のセットアップをステップ実行します。
4. Authenticator を設定しない場合は、**今はスキップ** を選択すると、管理者が設定した日数の間、プロンプトの表示が延期されます。 無料および試用版のサブスクリプションをご利用のユーザーは、プロンプトを最大3回まで後で再表示できます。

    [Image: 登録キャンペーン プロンプトを後で再表示する [今はスキップ] オプションを示すスクリーンショット。]

#### パスキー キャンペーン

注

パスキー登録キャンペーンでは、ユーザーが Microsoft Authenticator アプリにサインインするときに、パスキーの登録を求めるメッセージは表示されません。

パスキー登録キャンペーンの対象になると、次のフローが発生します。

1. MFA を完了する必要があります。
2. アカウントに対してパスキー登録が有効になっている場合は、適用されるすべてのパスキー プロファイルの要件を満たすまで、パスキーの登録を求められます。 プラットフォーム固有の評価は、プロファイルで必要な場合に適用されます。

    [Image: パスキー登録キャンペーンプロンプトを示すスクリーンショット。[次へ] と [その他] オプションが表示されています。]

    注

    スコープが設定されているパスキー プロファイルが満たされていないままである場合、登録済みのパスキーはナッジを停止しません。 一部のプロファイルでは、現在の OS とブラウザーの組み合わせも評価されます。 詳細については、「 パスキー登録ナッジの評価方法」を参照してください。
3. **次へ**を選択します。 デバイスまたはブラウザーにパスキー作成プロンプトが表示され、パスキーが保存される場所が表示されます。 プラットフォームによっては、別のパスキー プロバイダーを選択したり、場所を保存したりすることができます。

    [Image: デバイスがセキュリティ ウィンドウを開いている間のパスキーの設定画面を示すスクリーンショット。]
4. デバイスのプロンプトに従って、顔、指紋、または PIN を使用して ID を確認します。 検証後、パスキーが保存されます。
5. [ **パスキーに名前を付ける** ] 画面で、パスキーの識別に役立つ名前を入力し、[ **次へ**] を選択します。

    [Image: パスキー名フィールドと [次へ] ボタンを使用してパスキーに名前を付ける画面を示すスクリーンショット。]
6. [ **Passkey created]\(パスキーの作成\** ) 画面で、[ **完了]** を選択してサインインを完了します。

    [Image: 登録が成功したことを確認する Passkey の作成画面を示すスクリーンショット。]
7. パスキーを設定したくない場合は、**今はスキップ** を選択して、メッセージを後で再表示できます。
8. パスキーの登録中にエラーが発生した場合は、 **スキップ** オプションを含むエラー画面が表示されます。 エラー画面からのスキップは、限られた再通知数にはカウントされないため、登録エラーによってサインインがブロックされることはありません。

#### パスキー プロファイルが登録ナッジに与える影響

パスキー登録キャンペーンは、ユーザーに適用されるパスキー プロファイルを評価します。 **ユーザーは、パスキーを登録するだけでなく、各プロファイルを満たす必要があります。** ユーザーが複数のプロファイルにスコープ設定されている場合は、キャンペーンの対象条件に従い、すべてのプロファイルが満たされるまでナッジが継続されます。 プラットフォーム固有の評価は、各プロファイルで必要な場合に適用されます。

たとえば、認証子構成証明のグローバル一意識別子 (AAGUID) の制限が異なる 2 つのパスキー プロファイルにスコープを設定したユーザーを考えてみます。

- **プロファイル 1** では、Microsoft Authenticator のパスキーの AAGUID のみが許可されます。
- **プロファイル 2** では、特定のセキュリティ キーに対して AAGUID のみが許可されます。

ユーザーは、**Microsoft Authenticator のパスキーと指定されたセキュリティ キーの両方**を登録するまで、通知を受け取り続けます。 1 つだけを登録すると、2 つのプロファイルのうちの 1 つだけが満たされます。

これに対し、ユーザーが**両方の AAGUID を許可する 1 つのプロファイル**の対象になっている場合は、Microsoft Authenticator にパスキーを登録するか、指定されたセキュリティ キーを登録すると、そのプロファイルの要件を満たします。 ユーザーは、そのプロファイルのナッジを停止するために両方を登録する必要はありません。 プロファイルとプラットフォームのルールの詳細については、「 パスキー登録ナッジの評価方法」を参照してください。

### Microsoft Entra 管理センターを使用して登録キャンペーン ポリシーを有効にする

Microsoft Entra 管理センターで登録キャンペーンを有効にするには、次の手順に従います。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**登録キャンペーン** に移動し、**編集** を選択します。
3. **状態**の場合:

    - **[有効] を**選択して、登録キャンペーンを有効にして構成します。 状態が **[有効]** に設定されている場合は、ターゲット認証方法、再通知期間、制限された数のスヌーズ、および含まれるターゲットまたは除外されたターゲットを構成できます。
    - **Microsoft managed** を選択して、Microsoft推奨される既定値で登録キャンペーンを有効にします。 **Microsoft managed** を選択すると、ターゲット認証方法、再通知期間、および制限された数のスヌーズが自動的に設定され、構成できません。 含まれるターゲットまたは除外されたターゲットは、引き続き構成できます。 詳細については、「 [Microsoft Entra ID での認証方法の保護」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-default-enablement)参照してください。
4. **[認証方法**] で、ターゲットとする方法を選択します。

    - **Microsoft Authenticator**: ユーザーに Authenticator の設定を促します。
    - **パスキー**: スコープが設定されているすべてのパスキー プロファイルが満たされるまで、ユーザーがパスキーを登録するようにナッジします。
5. 登録キャンペーンに含めるユーザーまたはグループを選択し、[ **保存]** を選択します。

    [Image: 認証方法、再通知の設定、含める/除外するターゲットを使用して有効になっているパスキー キャンペーンを示す、Microsoft Entra 管理センターの [登録キャンペーン] ページを示すスクリーンショット。]

### パスキー登録ナッジの評価方法

ユーザーが登録キャンペーンの適格性要件を満たした後、パスキー プロファイルは、既存の登録済みパスキーがすべてのプラットフォームでナッジを抑制するか、現在のオペレーティング システムとブラウザーの組み合わせ (プラットフォーム) に対してのみナッジを抑制するかを決定します。 **プロファイル テーブルから始めます。 プラットフォーム固有の評価が適用される場合にのみ、プラットフォーム テーブルを使用します。**

ユーザーが複数のパスキー プロファイルにスコープ設定されている場合は、各プロファイルを個別に評価します。 ナッジは、すべてのプロファイルのナッジ抑制条件が満たされた場合にのみ停止します。 1 つのパスキーが各プロファイルの要件を満たしている場合、複数のプロファイルを満たすことができます。 対照的な例については、「 パスキー プロファイルが登録ナッジに与える影響」を参照してください。

これらのルールは、**有効** 状態と **Microsoft 管理** 状態の両方のパスキー キャンペーンに適用されます。 これらは、Microsoftマネージド登録キャンペーンのパスキー プロファイルの適格性とは別です。 **Microsoftマネージド**状態では、少なくとも 1 つの対象のパスキー プロファイルに割り当てられたユーザーのみがナッジされます。 対照的に、登録キャンペーンが**有効**に設定されている場合、パス キーが有効になっているユーザーであれば、そのパスキーのプロファイルに関係なく、リマインダーを送信できます。

#### 手順 1: パスキー プロファイルがナッジに与える影響を判断する

一部のパスキー プロファイルでは、OS とブラウザーの組み合わせごとに認証情報が個別に評価されます。 他のプロファイルでは、ユーザーが適格なパスキーを登録した後に、プラットフォーム間のナッジが抑制されます。

| パスキー プロファイル構成 | プラットフォーム固有の評価は適用されますか? | ナッジが表示されないのはいつですか? |
| --- | --- | --- |
| **制限なし** | Yes | ユーザーが、現在の OS とブラウザーの組み合わせに対応する有効な資格情報を保有している場合。 以下のプラットフォームの表を参照してください。 |
| **同期のみ** | Yes | ユーザーが、現在のプラットフォームで利用可能な、条件を満たすローカルの**同期済み**のパス キーを持っている場合。 それ以外の場合は、互換性のある同期済みパスキーを登録できるプラットフォームがユーザーに案内されます。 |
| **Device-bound-only** | Yes | ユーザーが、現在のプラットフォームで使用可能な、要件を満たすローカル **デバイスにバインドされた** パスキーを持っている場合。 それ以外の場合は、互換性のあるデバイス紐付け型パスキーを登録できるプラットフォームについて、ユーザーに案内が表示されます。 |
| **AAGUID-restricted** | No | ユーザーが **1 つの適格なパスキー**を登録すると、このプロファイルの規則に基づき、OS とブラウザーの組み合わせ全体でナッジが抑制されます。 |
| **構成証明が適用されたデバイスにバインドされた** | No | ユーザーが **1 つの適格なパスキー**を登録すると、このプロファイルの規則に基づき、OS とブラウザーの組み合わせ全体でナッジが抑制されます。 |

**対象となるパスキー**は、該当するプロファイル要件を満たしている必要があります。 これらの要件を満たしていないパスキーを登録しても、プロファイルのナッジ抑制条件は満たされません。 Windows Hello for Business の登録はパスキー プロファイルの制限に準拠しません。 たとえば、同期専用パスキー プロファイルに割り当てられたユーザーは、引き続きWindows Hello for Business登録できます。

#### 手順 2: 必要に応じてプラットフォームを評価する

**制限なし、同期のみ、およびデバイスにのみバインドされたプロファイル**の場合、キャンペーンは、ユーザーの現在の OS とブラウザーの組み合わせに対して条件を満たす認証情報を使用できるかどうかを評価します。

アカウントに登録されているパスキーは、必ずしもすべてのプラットフォームでナッジを抑制するとは限りません。 該当するプロファイルに適合し、プラットフォーム固有の規則を満たす必要があります。

次の表は、各プラットフォームでどの利用可能なパスキーの種類がナッジを抑制するかを示しています。

| 使用可能なパスキーの種類 | Windows + Chrome | Windows + その他のブラウザー | macOS + Chrome | macOS + その他のブラウザー | iOS | Android |
| --- | --- | --- | --- | --- | --- | --- |
| Windows Hello for Business | ✓ | ✓ | — | — | — | — |
| Windows での Microsoft Entra パスキー | ✓ | ✓ | — | — | — | — |
| Google パスワード マネージャー | ✓ | — | ✓ | — | — | ✓ |
| iCloud キーチェーン（管理対象を含む） | — | — | ✓ | ✓ | ✓ | — |
| macOS プラットフォーム SSO | — | — | ✓ | ✓ | — | — |
| Samsung Pass | — | — | — | — | — | ✓ |
| Microsoft Authenticator のパスキー | — | — | — | — | ✓ | ✓ |
| セキュリティ キーなど、あらゆるクロスプラットフォーム対応プロバイダー | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

**✓** 使用可能な資格情報は、該当するプロファイル要件に従って、プラットフォーム固有のナッジを抑制します。

**—** 資格情報によって、このプラットフォーム固有の規則に基づくナッジは抑制されません。 このシンボルは、そのプラットフォームでの認証に資格情報を使用できるかどうかに関する記述 **ではありません** 。

注

Linux ユーザーは、パスキー登録キャンペーンによって促されません。

#### 例

次の例では、他のすべてのキャンペーン要件が満たされていること、およびユーザーが説明されているプロファイルのみにスコープされていることを前提としています。

| Scenario | 期待されるナッジの動作 |
| --- | --- |
| ユーザー 1 のプロフィールには制限がなく、登録されているパス キーは Windows Hello for Business **のみ**です。 Windows 上で Chrome を使用してサインインします。 | そのプラットフォームではナッジが抑制されます。 |
| その後、ユーザー 1 は Chrome を使用して macOS にサインインします。 | ユーザーは、互換性のあるパスキーを登録するよう促されます。 Windows Hello for Business の資格情報では、macOS の通知は表示されません。 |
| ユーザー 2 には、構成証明が適用されたデバイス バインド プロファイルがあります。 適格な認証済みパスキーを登録しました。 | ナッジは、そのプロファイルのルールに基づき、OS とブラウザーの組み合わせにわたって抑制されます。プラットフォーム テーブルは使用されません。 |

### Graph エクスプローラーを使用して登録キャンペーン ポリシーを有効にする

Microsoft Entra 管理センターを使用するだけでなく、Graph エクスプローラーを使用して登録キャンペーン ポリシーを有効にすることもできます。 認証方法ポリシー Graph API を使用する必要があります。 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが割り当てられているユーザーは、ポリシーを更新できます。

Graph Explorer を使用してポリシーを構成するには、次の手順を実行します。

1. [Graph エクスプローラー](https://aka.ms/ge)にサインインし、**Policy.Read.All** および **Policy.ReadWrite.AuthenticationMethod** アクセス許可に同意します。

    [Image: Policy.Read.All と Policy.ReadWrite.AuthenticationMethod が同意されたアクセス許可ペインを示す Graph エクスプローラーを示すスクリーンショット。]
2. 認証方法ポリシーを取得します。

    ```http
    GET https://graph.microsoft.com/v1.0/policies/authenticationmethodspolicy
    ```
3. ポリシーの `registrationEnforcement` と `authenticationMethodsRegistrationCampaign` セクションを更新して、ユーザーまたはグループでナッジを有効にします。

    [Image: 認証方法ポリシーの registrationEnforcement セクションを示す Graph Explorer API 応答を示すスクリーンショット。]

    ポリシーを更新するには、更新された `PATCH` セクションのみを使用して、認証方法ポリシーに対して`registrationEnforcement`を実行します。

    ```http
    PATCH https://graph.microsoft.com/v1.0/policies/authenticationmethodspolicy
    ```

次の表に、 `authenticationMethodsRegistrationCampaign` プロパティの一覧を示します。

| 名前 | 指定できる値 | 説明 |
| --- | --- | --- |
| `snoozeDurationInDays` | 範囲: 0 から 14 | ユーザーが再度注意喚起されるまでの日数を定義します。値が `0` の場合、ユーザーは MFA の試行ごとに再確認を求められます。既定値: 1 日 |
| `enforceRegistrationAfterAllowedSnoozes` | `true``false` | ユーザーが3回スヌーズした後にセットアップを行う必要があるかどうかを指定します。`true`場合、ユーザーは登録する必要があります。`false`場合、ユーザーは無期限にスヌーズできます。既定値: `true` |
| `state` | `enabled``disabled``default` | この機能を有効または無効にすることができます。既定値は、構成が明示的に設定されていない場合に使用され、この設定にMicrosoft Entra ID既定値が使用されます。必要に応じて、状態を `enabled` (すべてのユーザー) または `disabled` に変更します。 |
| `excludeTargets` | 該当しません | 機能の対象としないさまざまなユーザーとグループを除外できます。 ユーザーが除外されたグループと含まれるグループに含まれている場合、そのユーザーは機能から除外されます。 |
| `includeTargets` | 該当しません | 機能の対象にするさまざまなユーザーとグループを含めることができます。 |

次の表に、 `includeTargets` プロパティの一覧を示します。

| 名前 | 指定できる値 | 説明 |
| --- | --- | --- |
| `targetType` | `user``group` | 対象となるエンティティの種類。 |
| `ID` | グローバル一意識別子 (GUID) | 対象となるユーザーまたはグループの ID。 |
| `targetedAuthenticationMethod` | `microsoftAuthenticator``fido2` | ユーザーに登録を促される認証方法。 `microsoftAuthenticator`を使用してユーザーを微調整して Authenticator を設定するか、`fido2`を使用してユーザーを微調整してパスキーを登録します。 |

次の表に、 `excludeTargets` プロパティの一覧を示します。

| 名前 | 指定できる値 | 説明 |
| --- | --- | --- |
| `targetType` | `user``group` | 対象となるエンティティの種類。 |
| `ID` | 文字列 | 対象となるユーザーまたはグループの ID。 |

#### 例

使い始めるには、次のサンプル JSON ボディを使用できます。

- すべてのユーザーを含め、Authenticator を対象とします。

    テナントにすべてのユーザーを含め、Authenticator を設定するように微調整するには、Graph Explorer に次の JSON を貼り付け、エンドポイントで `PATCH` を実行します。

    ```json
    {
    "registrationEnforcement": {
            "authenticationMethodsRegistrationCampaign": {
                "snoozeDurationInDays": 1,
                "enforceRegistrationAfterAllowedSnoozes": true,
                "state": "enabled",
                "excludeTargets": [],
                "includeTargets": [
                    {
                        "id": "all_users",
                        "targetType": "group",
                        "targetedAuthenticationMethod": "microsoftAuthenticator"
                    }
                ]
            }
        }
    }
    ```
- すべてのユーザーを含め、パスキーを対象とします。

    テナント内のすべてのユーザーを対象にし、パスキーを登録するよう促したい場合は、以下の JSON サンプルを更新してください。 次に、Graph エクスプローラーにそれを貼り付けて、エンドポイントで `PATCH` を実行します。

    ```json
    {
    "registrationEnforcement": {
            "authenticationMethodsRegistrationCampaign": {
                "snoozeDurationInDays": 1,
                "enforceRegistrationAfterAllowedSnoozes": true,
                "state": "enabled",
                "excludeTargets": [],
                "includeTargets": [
                    {
                        "id": "all_users",
                        "targetType": "group",
                        "targetedAuthenticationMethod": "fido2"
                    }
                ]
            }
        }
    }
    ```
- 特定のユーザーまたはユーザーのグループを含めます。

    テナントの特定のユーザーまたはグループを含める場合は、ユーザーとグループの関連する GUID を使用して次の JSON の例を更新します。 次に、Graph エクスプローラーにその JSON を貼り付けて、エンドポイントで `PATCH` を実行します。

    ```json
    {
    "registrationEnforcement": {
          "authenticationMethodsRegistrationCampaign": {
              "snoozeDurationInDays": 1,
              "enforceRegistrationAfterAllowedSnoozes": true,
              "state": "enabled",
              "excludeTargets": [],
              "includeTargets": [
                  {
                      "id": "*********PLEASE ENTER GUID***********",
                      "targetType": "group",
                      "targetedAuthenticationMethod": "microsoftAuthenticator"
                  },
                  {
                      "id": "*********PLEASE ENTER GUID***********",
                      "targetType": "user",
                      "targetedAuthenticationMethod": "microsoftAuthenticator"
                  }
              ]
          }
      }
    }  
    ```
- 特定のユーザーまたはグループを含めたり除外したりします。

    テナントに特定のユーザーまたはグループを含めたり除外したりする場合は、次の JSON 例をユーザーとグループの関連 GUID で更新します。 次に、Graph エクスプローラーにそれを貼り付けて、エンドポイントで `PATCH` を実行します。

    ```json
    {
    "registrationEnforcement": {
            "authenticationMethodsRegistrationCampaign": {
                "snoozeDurationInDays": 1,
                "enforceRegistrationAfterAllowedSnoozes": true,
                "state": "enabled",
                "excludeTargets": [
                    {
                        "id": "*********PLEASE ENTER GUID***********",
                        "targetType": "group"
                    },
                  {
                        "id": "*********PLEASE ENTER GUID***********",
                        "targetType": "user"
                    }
                ],
                "includeTargets": [
                    {
                        "id": "*********PLEASE ENTER GUID***********",
                        "targetType": "group",
                        "targetedAuthenticationMethod": "microsoftAuthenticator"
                    },
                    {
                        "id": "*********PLEASE ENTER GUID***********",
                        "targetType": "user",
                        "targetedAuthenticationMethod": "microsoftAuthenticator"
                    }
                ]
            }
        }
    }
    ```

#### JSON 要求本文のユーザー GUID を識別する

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. [ **管理** ] ウィンドウで、[ **ユーザー**] を選択します。
3. [ **ユーザー** ] ページで、対象とする特定のユーザーを特定します。
4. 特定のユーザーを選択すると、そのユーザーのオブジェクト ID (ユーザーの GUID) が表示されます。

    [Image: [オブジェクト ID] フィールドを示すユーザー プロパティ ページを示すスクリーンショット。]

#### JSON 要求本文のグループ GUID を識別する

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. [ **管理** ] ウィンドウで、[ **グループ**] を選択します。
3. [ **グループ** ] ページで、対象とする特定のグループを特定します。
4. グループを選択してオブジェクト ID を取得します。

    [Image: [オブジェクト ID] フィールドを示す [グループのプロパティ] ページを示すスクリーンショット。]

### よく寄せられる質問

#### Enabled と Microsoft マネージド状態の違いは何ですか?

**[有効]** 状態では、キャンペーンを自分で構成します。対象となる方法、再通知期間、再通知の制限、含めるユーザーまたは除外するユーザーです。 **Microsoftマネージド**状態では、Microsoftはベスト プラクティスに基づいてターゲット メソッド、再通知期間、再通知の制限を設定し、最新の状態に保ちます。 どちらの状態でも、インクルード/除外ターゲットを設定できます。 完全な比較については、「 キャンペーンの状態を選択する」を参照してください。

#### スコープを設定したユーザーが、マイクロソフト管理下のパスキーに対して微調整されないのはなぜですか?

Microsoft による管理対象のパスキー ターゲティングでは、対象ユーザーは、少なくとも 1 つの対象となるパスキー プロファイルに含まれている場合にのみ促されます。 ユーザーの唯一のパスキー プロファイルが条件を満たしていない場合 (たとえば、許可リストにサポートされている AAGUID が含まれていない AAGUID 制限付きプロファイル)、それらは微調整されません。 **有効**な状態では、パスキーのターゲット設定では、これらのプロファイル チェックは適用されません。 ルールについては、Microsoft マネージド登録キャンペーンにおけるパスキー プロファイルの適格性を参照してください。

#### ユーザーはアプリケーション内で微調整できますか?

はい。 登録キャンペーンでは、特定のアプリケーションの埋め込みブラウザー ビューがサポートされます。 このキャンペーンでは、初期設定時のエクスペリエンスや、Windows の設定に埋め込まれたブラウザー表示内でユーザーに働きかけることはありません。

#### ユーザーが Microsoft Authenticator アプリにサインインする際、パスキーの登録を促されますか？

いいえ。 パスキー登録キャンペーンでは、ユーザーが Microsoft Authenticator アプリにサインインするときに、パスキーの登録を求めるメッセージは表示されません。

#### SSO セッション内でユーザーを微調整できますか?

はい、多要素認証 (MFA) を満たす対話型サインインの場合、ユーザーが登録キャンペーンのその他の参加要件を満たしている限りは可能です。 更新トークンの引き換えなど、ユーザーの操作なしで発生するサイレント SSO イベントでは、ナッジは表示されません。

#### ユーザーはモバイル デバイスで微調整できますか?

登録キャンペーンによって異なります。

- Microsoft Authenticator登録キャンペーンは、モバイル デバイスではサポートされていません。
- Passkey 登録キャンペーンは、次のようなモバイル デバイスでサポートされています。

    - モバイル デバイスでのブラウザー ベースのエクスペリエンス。
    - ネイティブ iOS および Android モバイル アプリ。 Android でサポートされているMicrosoft アプリについては、[認証ブローカーを使用しないアプリのサポートMicrosoft](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility?tabs=native#microsoft-app-support-without-authentication-broker)参照してください。

#### キャンペーンの実行期間はどのくらいですか?

キャンペーンは、必要な期間有効にすることができます。 キャンペーンの実行が完了したら、管理センターまたは API を使用してキャンペーンを無効にします。

#### ユーザーのグループごとに異なる再通知期間を設定できますか?

いいえ。 プロンプトのスヌーズ期間はテナント全体の設定で、すべてのグループに適用されます。

#### ユーザーが登録をスキップできないようにする場合はどうすればよいでしょうか。

**再通知を許可する日数**を `0` に設定し、**スヌーズ回数の制限**を **有効** に設定します。 ユーザーは引き続き最大 3 回まで再通知することができますが、次に MFA を完了した際に再度求められます。 3回目のスヌーズ後、登録が必要です。 これらの設定は、キャンペーンの構成を制御する **有効** な状態で使用できます。

#### パスワードレスの電話によるサインインをセットアップするようにユーザーにナッジできますか?

登録キャンペーン機能では、Authenticator を使用して MFA を設定したり、パスキーを登録したりするためのユーザーの微調整がサポートされています。 パスワードレス電話によるサインインは、登録キャンペーンの対象となる方法ではありません。

#### Microsoft以外の認証アプリでサインインしたユーザーにナッジが表示されますか?

これは、対象となる認証方法によって異なります。 パスキー キャンペーンでは、ユーザーがそのほかの適格要件を満たしている場合、Microsoft 以外の認証アプリを使用して MFA を行った後に、ユーザーにパスキーの使用を促すことができます。 Authenticator キャンペーンでは、SMS または音声通話による MFA の後にのみユーザーにプロンプトが表示されます。

#### 時間ベースのワンタイム パスワード コードに対してのみ Authenticator が設定されているユーザーには、ナッジが表示されますか?

Authenticator がプッシュ通知用に設定されていない場合、ユーザーは Authenticator 登録キャンペーンの対象となります。 ただし、プロンプトは、ユーザーが時間ベースのワンタイム パスワード コードを使用した後ではなく、SMS または音声呼び出しによる MFA を完了した後にのみ表示されます。

#### 既にパスキーを持っているユーザーにはナッジが表示されますか?

はい。登録されたパスキーがスコープ内のすべてのパスキー プロファイルを満たしていない場合でも、ユーザーは促されることがあります。 一部のプロファイルでは、ユーザーの現在の OS とブラウザーの組み合わせも評価されるため、あるプラットフォームではユーザーが微調整される可能性がありますが、別のプラットフォームでは微調整されない可能性があります。 ナッジは、すべてのプロファイルのナッジ抑制条件が満たされると停止します。 詳細については、「 パスキー登録ナッジの評価方法」を参照してください。

#### ナッジがいつ停止するかに、複数のパスキー プロファイルはどのように影響しますか?

ユーザーには、自分が対象となっている各パスキー プロファイルの要件を満たす、登録済みのパスキーが必要です。 たとえば、1 つのプロファイルで、Microsoft Authenticatorのパスキーに対して AAGUID のみを許可し、もう 1 つは特定のセキュリティ キーに対して AAGUID のみを許可する場合があります。 ユーザーは、Authenticator パスキーと指定されたセキュリティ キーの **両方** を登録するまで、ナッジを受け取り続けます。

**1 つのプロファイルで両方の AAGUID が許可されている**場合、**いずれかの**パスキーを登録すると、そのプロファイルの要件を満たします。どちらも必須ではありません。 キャンペーンの適用条件は引き続き適用されます。 詳細については、「 パスキー プロファイルが登録ナッジに与える影響」を参照してください。

#### Authenticator と passkey の両方の登録キャンペーンを同時に実行できますか?

いいえ。 登録キャンペーンでは、一度に 1 つの認証方法のみを対象にすることができます。 Authenticator または passkey をターゲットにすることはできますが、同じテナント内で両方を同時にターゲットにすることはできません。

#### ユーザーが MFA 登録を通過したばかりの場合、ユーザーは同じサインイン セッションでナッジされますか?

いいえ。 優れたユーザー エクスペリエンスを提供するために、ユーザーは他の認証方法を登録したのと同じセッションで Authenticator を設定するように微調整されません。

#### 別の認証方法を登録するようにユーザーを微調整できますか?

はい。 登録キャンペーンでは、Authenticator を設定したり、パスキー (FIDO2) を登録したりするためのユーザーの微調整がサポートされています。 キャンペーンを構成するときに、対象となる認証方法を選択します。

#### 再通知オプションを非表示にして、ユーザーに Authenticator の設定を要求することはできますか?

再通知オプションをすぐに非表示にすることはできません。 **スヌーズ回数の制限** を **有効** に設定すると、ユーザーはセットアップを最大 3 回まで先送りできます。それ以降はセットアップが必要になります。

#### Microsoft Entra MFA を使用していない場合でも、ユーザーに通知できますか?

いいえ。 ナッジは、Microsoft Entra MFA を使用して MFA を実行しているユーザーに対してのみ機能します。

#### テナント内のゲスト ユーザーは微調整されますか?

ゲスト ユーザーが Authenticator の登録キャンペーンに含まれており、その資格要件を満たしている場合、登録を促されます。

テナントで資格情報が管理されている内部ゲスト ユーザーは、パスキー (FIDO2) の登録を促すこともできます。 これらのユーザーをキャンペーンに含め、認証方法ポリシーで **Passkey (FIDO2)** に対して有効にし、キャンペーンのその他の対象要件を満たす必要があります。

外部ユーザーのパスキー サポートは現在利用できないため、外部ユーザーはリソース テナントにパスキーを登録するよう促されません。

#### ユーザーがブラウザーを閉じた場合はどうしますか?

ブラウザを閉じることは、スヌーズすることと同じです。 ユーザーが 3 回スヌーズした後に設定が必要となる場合、そのユーザーが次にサインインした際にナッジされます。

#### "セキュリティ情報の登録" の条件付きアクセス ポリシーがある場合、一部のユーザーにナッジが表示されないのはなぜですか?

ユーザーが [ **セキュリティ情報の登録** ] ページへのアクセスをブロックする条件付きアクセス ポリシーのスコープ内にある場合、ナッジは表示されません。

#### サインイン中に使用条件画面が表示されると、ユーザーにナッジが表示されますか?

サインイン中に [利用規約](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use) 画面が表示された場合、ナッジは表示されません。

#### 条件付きアクセスのカスタム コントロールがサインインに適用されるときに、ユーザーにナッジが表示されますか?

[条件付きアクセスのカスタム コントロール](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls)設定が原因でサインイン中にユーザーがリダイレクトされた場合、ナッジは表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-server-migration-utility"} -->
## MFA Server Migration Utility を使用して Microsoft Entra 多要素認証に移行する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-server-migration-utility
- Summary: MFA サーバー移行ユーティリティを使用して MFA サーバーの設定を Microsoft Entra ID に移行するための詳細なガイダンス。

このトピックでは、Microsoft Entra ユーザーの MFA 設定をオンプレミスの Microsoft Entra 多要素認証サーバーから Microsoft Entra 多要素認証に移行する方法について説明します。

### ソリューションの概要

MFA Server Migration Utility は、オンプレミスの Microsoft Entra 多要素認証サーバーに格納されている多要素認証データを Microsoft Entra 多要素認証に直接同期するのに役立ちます。 認証データが Microsoft Entra ID に移行されると、ユーザーは再登録や認証方法の確認を行うことなく、クラウドベースの MFA をシームレスに実行できます。 管理者は、MFA Server Migration Utility を使用して、テナント全体の変更を加えることなく、単一のユーザーまたはユーザー グループをテストおよび制御されたロールアウトの対象にすることができます。

### ビデオ: MFA サーバー移行ユーティリティを使用する方法

MFA Server 移行ユーティリティの概要とそのしくみについては、ビデオをご覧ください。

### 制限事項と要件

- MFA サーバー移行ユーティリティでは、プライマリ MFA サーバーに MFA Server ソリューションの新しいビルドをインストールする必要があります。 このビルドでは、MFA Server データ ファイルが更新され、新しい MFA Server 移行ユーティリティが含まれます。 WebSDK またはユーザー ポータルを更新する必要はありません。 この更新をインストールしても、移行は自動的には開始 "されません"。

    手記

    MFA サーバー移行ユーティリティは、セカンダリ MFA サーバーで実行できます。 詳細については、「 セカンダリ MFA サーバーを実行する (省略可能)」を参照してください。
- MFA サーバー移行ユーティリティは、データベース ファイルから Microsoft Entra ID のユーザー オブジェクトにデータをコピーします。 移行中、ユーザーは [段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)を使用してテスト目的で Microsoft Entra 多要素認証を対象にすることができます。 段階的な移行を使用すると、ドメイン フェデレーション設定を変更せずにテストできます。 移行が完了したら、ドメイン フェデレーション設定を変更して移行を完了する必要があります。
- Windows Server 2016 以降を実行している AD FS は、Microsoft Entra ID や Office 365 を含まない AD FS 証明書利用者に MFA 認証を提供するために必要です。
- AD FS アクセス制御ポリシーを確認し、認証プロセスの一環としてオンプレミスで MFA を実行する必要がないことを確認します。
- 段階的なロールアウトでは、最大 500,000 人のユーザー (10 グループにそれぞれ最大 50,000 ユーザーを含む) を対象にすることができます。

### 移行ガイド

| 段階 | ステップス |
| --- | --- |
| 準備 | Microsoft Entra 多要素認証サーバーの依存関係を特定する |
|  | Microsoft Entra 多要素認証サーバー データファイルのバックアップ |
|  | MFA サーバーの更新プログラムをインストールする |
|  | MFA サーバー移行ユーティリティの構成 |
| 移行 | ユーザー データを移行する |
|  | の検証とテスト |
|  | 段階的ロールアウト |
|  | ユーザーを教育する |
|  | ユーザーの移行を完了する |
| 最終 | MFA サーバーの依存関係を移行する |
|  | ドメイン フェデレーション設定を更新する |
|  | MFA サーバー ユーザー ポータルを無効にする |
|  | MFA サーバーの使用停止 |

MFA サーバーの移行には、通常、次のプロセスの手順が含まれます。

[Image: MFA Server 移行フェーズの図。]

いくつかの重要な点:

テスト ユーザーを追加するときは、**フェーズ 1** を繰り返す必要があります。

- 移行ツールは、MFA Server と Microsoft Entra 多要素認証の間で認証データを同期する必要があるユーザーを決定するために Microsoft Entra グループを使用します。 ユーザー データが同期されると、そのユーザーは Microsoft Entra 多要素認証を使用できるようになります。
- 段階的ロールアウトを使用すると、Microsoft Entra グループを使用して、ユーザーを Microsoft Entra 多要素認証に再ルーティングできます。 両方のツールで同じグループを使用することは可能ですが、その方法はお勧めしません。ユーザーがデータが同期される前に Microsoft Entra 多要素認証にリダイレクトされる可能性があるためです。 MFA Server Migration Utility によって認証データを同期するための Microsoft Entra グループと、対象ユーザーをオンプレミスではなく Microsoft Entra 多要素認証に誘導するための段階的ロールアウト用の別のグループセットを設定することをお勧めします。

ユーザー ベースを移行するときは、**フェーズ 2** を繰り返す必要があります。 フェーズ 2 の終わりまでに、ユーザー ベース全体で、Microsoft Entra ID に対してフェデレーションされたすべてのワークロードに対して Microsoft Entra 多要素認証を使用する必要があります。

前のフェーズでは、段階的ロールアウト フォルダーからユーザーを削除して、Microsoft Entra 多要素認証のスコープから除外し、Microsoft Entra ID から送信されるすべての MFA 要求に対してオンプレミスの Microsoft Entra 多要素認証サーバーにルーティングすることができます。

フェーズ 3、オンプレミスの MFA Server (VPN、パスワード マネージャーなど) に対して認証されるすべてのクライアントを SAML/OAUTH 経由で Microsoft Entra フェデレーションに移行する必要があります。 先進認証標準がサポートされていない場合は、Microsoft Entra 多要素認証拡張機能がインストールされている NPS サーバーを立ち上げる必要があります。 依存関係が移行されると、ユーザーは MFA サーバーでユーザー ポータルを使用しなくなりますが、Microsoft Entra ID (https://aka.ms/mfasetup) で認証方法を管理する必要があります。 ユーザーが Microsoft Entra ID で認証データの管理を開始すると、それらのメソッドは MFA Server に同期されません。 ユーザーが Microsoft Entra ID で認証方法を変更した後にオンプレミスの MFA サーバーにロールバックすると、それらの変更は失われます。 ユーザーの移行が完了したら、 [federatedIdpMfaBehavior](https://learn.microsoft.com/ja-jp/graph/api/resources/internaldomainfederation?view=graph-rest-1.0&preserve-view=true#federatedidpmfabehavior-values) ドメインのフェデレーション設定を変更します。 この変更により、Microsoft Entra ID は、グループ メンバーシップに関係なく、オンプレミスで MFA を実行しなくなり、Microsoft Entra 多要素認証を使用してすべての MFA 要求を 実行するように指示されます。

以降のセクションでは、移行手順について詳しく説明します。

#### Microsoft Entra 多要素認証サーバーの依存関係を特定する

Microsoft は、クラウドベースの Microsoft Entra 多要素認証ソリューションに移行することで、セキュリティ体制を維持および改善できるように努力してきました。 依存関係のグループ化には、次の 3 つの大きなカテゴリを使用する必要があります。

- MFA メソッド
- ユーザー ポータル
- 認証サービス

移行を支援するために、広く使用されている MFA Server の機能と、カテゴリごとに Microsoft Entra 多要素認証に相当する機能を照合しました。

##### MFA メソッド

MFA Server を開き、[会社の設定]選択します。

[Image: [会社の設定] のスクリーンショット。]

| MFA サーバー | Microsoft Entra 多要素認証 |
| --- | --- |
| **[全般] タブ** |  |
| **[ユーザーの既定値] セクション** |  |
| 電話 (標準) | アクションは必要ありません |
| テキスト メッセージ (OTP)^\*^ | アクションは必要ありません |
| モバイル アプリ (Standard) | アクションは必要ありません |
| 電話通話 (PIN)^\*^ | 音声 OTP を有効にする |
| テキスト メッセージ (OTP + PIN)^\*\*^ | アクションは必要ありません |
| モバイル アプリ (PIN)^\*^ | [番号照合を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match)有効にする |
| 電話/テキスト メッセージ/モバイル アプリ/OATH トークン言語 | 言語設定は、ブラウザーのロケール設定に基づいてユーザーに自動的に適用されます |
| **[既定の PIN 規則] セクション** | 適用されません。前のスクリーンショットの更新されたメソッドを参照してください |
| **[ユーザー名の解決] タブ** | 適用されません。Microsoft Entra 多要素認証では、ユーザー名の解決は必要ありません |
| **[テキスト メッセージ] タブ** | 適用されません。Microsoft Entra 多要素認証では、テキスト メッセージに既定のメッセージが使用されます |
| [OATH トークン] タブ | 適用されません。Microsoft Entra 多要素認証では、OATH トークンに既定のメッセージが使用されます |
| レポート | [Microsoft Entra 認証方法アクティビティ レポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity) |

^\*^PIN を使用してプレゼンス証明機能を提供する場合は、上記で同等の機能が提供されます。 暗号化によってデバイスに関連付けられていない PIN では、デバイスが侵害されたシナリオから十分に保護されません。 SIM スワップ攻撃など、これらのシナリオから保護するために、のベスト プラクティス Microsoft 認証方法に従って、より安全な方法にユーザーを移動します。

^\*\*^Microsoft Entra 多要素認証の既定のテキスト MFA エクスペリエンスは、認証の一部としてログイン ウィンドウに入力する必要があるコードをユーザーに送信します。 コードをラウンドトリップする要求により、存在証明機能が提供されます。

##### ユーザー ポータル

MFA サーバーを開き、ユーザー ポータル選択します。

[Image: ユーザー ポータルのスクリーンショット。]

| MFA サーバー | Microsoft Entra 多要素認証 |
| --- | --- |
| **[設定] タブ** |  |
| ユーザー ポータルの URL | https://aka.ms/mfasetup |
| ユーザー登録を許可する | 統合されたセキュリティ情報の登録  を参照してください |
| - バックアップ電話の入力を求めるメッセージ | MFA サービス設定  を参照してください |
| - サード パーティの OATH トークンの入力を求める | MFA サービス設定  を参照してください |
| ユーザーが One-Time バイパスを開始できるようにする | Microsoft Entra ID TAP 機能  を参照してください |
| ユーザーによる方法の選択を許可する | MFA サービス設定  を参照してください |
| -電話 | 電話の記録に関するドキュメントを参照 |
| -テキストメッセージ | MFA サービス設定  を参照してください |
| - モバイル アプリ | MFA サービス設定  を参照してください |
| - OATH トークン | OATH トークンのドキュメント  を参照してください |
| ユーザーが言語を選択できるようにする | 言語設定は、ブラウザーのロケール設定に基づいてユーザーに自動的に適用されます |
| ユーザーによるモバイル アプリのアクティブ化を許可する | MFA サービス設定  を参照してください |
| - デバイスの制限 | Microsoft Entra ID では、ユーザー 1 人あたり 5 つの累積デバイス (モバイル アプリ インスタンス + ハードウェア OATH トークン + ソフトウェア OATH トークン) にユーザーを制限します |
| 代替認証にセキュリティの質問を使用する | Microsoft Entra ID を使用すると、選択した認証方法が失敗した場合に、ユーザーは認証時にフォールバック方法を選択できます |
| - 回答する質問 | Microsoft Entra ID のセキュリティの質問は、SSPR にのみ使用できます。 Microsoft Entra のカスタムセキュリティ質問の詳細を参照してください |
| ユーザーがサード パーティの OATH トークンを関連付けることができるようにする | OATH トークンのドキュメント  を参照してください |
| フォールバックに OATH トークンを使用する | OATH トークンのドキュメント  を参照してください |
| セッション タイムアウト |  |
| **[セキュリティの質問] タブ** | MFA Server のセキュリティに関する質問は、ユーザー ポータルにアクセスするために使用されました。 Microsoft Entra 多要素認証では、セルフサービス パスワード リセットに関するセキュリティの質問のみがサポートされます。 [セキュリティに関する質問のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-security-questions)。 |
| **[Passed Sessions]\(終了したセッション\) タブ** | すべての認証方法の登録フローは Microsoft Entra ID によって管理され、構成は必要ありません |
| **信頼できる IP** | [Microsoft Entra ID の信頼できる IP](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings#trusted-ips) |

MFA Server で使用できる MFA メソッドは、MFA [サービス設定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings#mfa-service-settings)を使用して Microsoft Entra 多要素認証で有効にする必要があります。 ユーザーは、有効になっていない限り、新しく移行された MFA メソッドを試すことはできません。

##### 認証サービス

Microsoft Entra 多要素認証サーバーは、認証プロキシとして機能することで、RADIUS または LDAP を使用するサードパーティ ソリューションに MFA 機能を提供できます。 RADIUS または LDAP の依存関係を検出するには、MFA Server で RADIUS 認証選択し、LDAP 認証 オプションを します。 これらの依存関係ごとに、これらのサード パーティが先進認証をサポートしているかどうかを判断します。 その場合は、Microsoft Entra ID との直接フェデレーションを検討してください。

アップグレードできない RADIUS 展開の場合は、NPS サーバーを展開し、 [Microsoft Entra 多要素認証 NPS 拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension)をインストールする必要があります。

アップグレードまたは RADIUS への移動ができない LDAP デプロイの場合は、 [Microsoft Entra Domain Services を使用できるかどうかを判断](https://learn.microsoft.com/ja-jp/entra/architecture/auth-ldap)します。 ほとんどの場合、LDAP はエンド ユーザーのインライン パスワード変更をサポートするためにデプロイされました。 移行後、エンド ユーザーは Microsoft Entra IDでセルフサービス パスワード リセット 使用してパスワードを管理できます。

Office 365 証明書利用者信頼を除く証明書利用者信頼に対して [AD FS 2.0 で MFA サーバー認証プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-adfs-windows-server#secure-windows-server-ad-fs-with-azure-multi-factor-authentication-server) を有効にした場合は、 [AD FS 3.0](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/upgrading-to-ad-fs-in-windows-server) にアップグレードするか、最新の認証方法をサポートしている場合は、それらの証明書利用者を Microsoft Entra ID に直接フェデレーションする必要があります。 各依存関係に最適なアクション計画を決定します。

#### Microsoft Entra 多要素認証サーバー データファイルのバックアップ

プライマリ MFA サーバーの \Multi-Factor Authentication Server\Data\PhoneFactor.pfdata (既定の場所) %programfiles%にある MFA Server データ ファイルのバックアップを作成します。 ロールバックする必要がある場合は、現在インストールされているバージョンのインストーラーのコピーがあることを確認してください。 コピーがなくなった場合は、カスタマー サポート サービスにお問い合わせください。

ユーザー アクティビティによっては、データ ファイルがすぐに古くなる可能性があります。 MFA Server に加えられた変更、またはバックアップ後にポータルを通じて行われたエンドユーザーの変更はキャプチャされません。 ロールバックした場合、この時点以降に行われた変更は復元されません。

#### MFA サーバーの更新プログラムをインストールする

プライマリ MFA サーバーで新しいインストーラーを実行します。 サーバーをアップグレードする前に、負荷分散または他の MFA サーバーとのトラフィック共有からサーバーを削除します。 インストーラーを実行する前に、現在の MFA サーバーをアンインストールする必要はありません。 インストーラーは、現在のインストール パス (C:\Program Files\Multi-Factor Authentication Server など) を使用してインプレース アップグレードを実行します。 Microsoft Visual C++ 2015 再頒布可能更新プログラム パッケージのインストールを求められた場合は、プロンプトを受け入れます。 パッケージの x86 バージョンと x64 バージョンの両方がインストールされます。 ユーザー ポータル、Web SDK、または AD FS アダプターの更新プログラムをインストールする必要はありません。

手記

プライマリ サーバーでインストーラーを実行すると、セカンダリ サーバーが未処理の SB エントリ ログに記録し始める場合があります。 これは、セカンダリ サーバーで認識されないプライマリ サーバーで行われたスキーマの変更が原因です。 これらのエラーが予想されます。 ユーザー数が 10,000 人以上の環境では、ログ エントリの量が大幅に増加する可能性があります。 この問題を軽減するには、MFA サーバー ログのファイル サイズを増やすか、セカンダリ サーバーをアップグレードします。

#### MFA サーバー移行ユーティリティを構成する

MFA Server の更新プログラムをインストールしたら、管理者特権の PowerShell コマンド プロンプトを開きます。PowerShell アイコンにカーソルを合わせ、右選択して、[管理者として実行]選択します。 を実行します。\Configure-MultiFactorAuthMigrationUtility.ps1 MFA Server インストール ディレクトリ (既定では C:\Program Files\Multi-Factor Authentication Server) にあるスクリプトです。

このスクリプトでは、Microsoft Entra テナントのアプリケーション管理者の資格情報を指定する必要があります。 Microsoft Entra ID 内に新しい MFA Server Migration Utility アプリケーションが作成されます。これは、各 Microsoft Entra ユーザー オブジェクトにユーザー認証方法を記述するために使用されます。

移行を実行する政府機関向けクラウドのお客様の場合は、スクリプト内の ".com" エントリを ".us" に置き換えます。 このスクリプトは、HKLM:\SOFTWARE\WOW6432Node\Positive Networks\PhoneFactor\ StsUrl および GraphUrl レジストリ エントリを書き込み、適切な GRAPH エンドポイントを使用するように移行ユーティリティに指示します。

次の URL にもアクセスする必要があります。

- `https://graph.microsoft.com/*` (または政府機関向けクラウドのお客様向けの `https://graph.microsoft.us/*`)
- `https://login.microsoftonline.com/*` (または政府機関向けクラウドのお客様向けの `https://login.microsoftonline.us/*`)

このスクリプトは、新しく作成されたアプリケーションに管理者の同意を付与するように指示します。 指定された URL に移動するか、Microsoft Entra 管理センター内で、[アプリケーションの登録]選択し、MFA Server Migration Utility アプリを見つけて選択し、API のアクセス許可 を選択し、適切なアクセス許可を付与します。

[Image: アクセス許可のスクリーンショット。]

完了したら、Multi-Factor Authentication Server フォルダーに移動し、 **MultiFactorAuthMigrationUtilityUI アプリケーションを** 開きます。 次の画面が表示されます。

[Image: MFA サーバー移行ユーティリティのスクリーンショット。]

移行ユーティリティが正常にインストールされました。

手記

移行中に動作が変更されないようにするには、MFA サーバーがテナント参照のない MFA プロバイダーに関連付けられている場合は、移行するテナントの既定の MFA 設定 (カスタム あいさつなど) を MFA プロバイダーの設定と一致するように更新する必要があります。 ユーザーを移行する前に、これを行うことをお勧めします。

#### セカンダリ MFA サーバーを実行する (省略可能)

MFA Server の実装に多数のユーザーまたはビジー状態のプライマリ MFA サーバーがある場合は、MFA Server 移行ユーティリティと移行同期サービスを実行するための専用のセカンダリ MFA サーバーをデプロイすることを検討してください。 プライマリ MFA サーバーをアップグレードした後、既存のセカンダリ サーバーをアップグレードするか、新しいセカンダリ サーバーをデプロイします。 選択したセカンダリ サーバーが他の MFA トラフィックを処理しないようにする必要があります。

Configure-MultiFactorAuthMigrationUtility.ps1 スクリプトは、セカンダリ サーバーで実行して、MFA Server Migration Utility アプリの登録に証明書を登録する必要があります。 証明書は、Microsoft Graph に対する認証に使用されます。 セカンダリ MFA サーバーで移行ユーティリティと同期サービスを実行すると、手動と自動の両方のユーザー移行のパフォーマンスが向上します。

#### ユーザー データを移行する

ユーザー データを移行しても、Multi-Factor Authentication Server データベース内のデータは削除または変更されません。 同様に、このプロセスでは、ユーザーが MFA を実行する場所は変更されません。 このプロセスは、オンプレミス サーバーから Microsoft Entra ID の対応するユーザー オブジェクトへのデータの一方向コピーです。

MFA Server Migration ユーティリティは、すべての移行アクティビティに対して 1 つの Microsoft Entra グループを対象としています。 このグループにユーザーを直接追加することも、他のグループを追加することもできます。 移行中に段階的に追加することもできます。

移行プロセスを開始するには、移行する Microsoft Entra グループの名前または GUID を入力します。 完了したら、Tab キーを押すか、ウィンドウの外側を選択して適切なグループの検索を開始します。 グループ内のすべてのユーザーが設定されます。 大規模なグループの完了には数分かかる場合があります。

ユーザーの属性データを表示するには、ユーザーを強調表示し、表示 選択します。

[Image: 使用設定を表示する方法のスクリーンショット。]

このウィンドウには、Microsoft Entra ID とオンプレミス MFA サーバーの両方で、選択したユーザーの属性が表示されます。 このウィンドウを使用すると、移行後にユーザーにデータがどのように書き込まれたかを表示できます。

**[設定]** オプションを使用すると、移行プロセスの設定を変更できます。

[Image: 設定のスクリーンショット。]

- 移行 – ユーザーの既定の認証方法を移行するには、次の 3 つのオプションがあります。

    - 常に移行すべきです
    - Microsoft Entra ID でまだ設定されていない場合にのみ移行する
    - Microsoft Entra ID でまだ設定されていない場合は、使用可能な最も安全な方法に設定します

    これらのオプションは、既定の方法を移行するときに柔軟性を提供します。 さらに、移行中に認証方法ポリシーがチェックされます。 移行される既定のメソッドがポリシーで許可されていない場合は、代わりに使用可能な最も安全な方法に設定されます。
- ユーザー マッチ – 既定の userPrincipalName との一致の代わりに、Microsoft Entra UPN を照合するための別のオンプレミス Active Directory 属性を指定できます。

    - 移行ユーティリティは、オンプレミスの Active Directory 属性を使用する前に、UPN への直接照合を試みます。
    - 一致するものが見つからない場合は、Windows API を呼び出して Microsoft Entra UPN を検索し、SID を取得します。SID は MFA Server ユーザー リストの検索に使用されます。
    - Windows API でユーザーが見つからない場合、または SID が MFA サーバーで見つからない場合は、構成された Active Directory 属性を使用してオンプレミスの Active Directory でユーザーを検索し、SID を使用して MFA サーバーのユーザー一覧を検索します。
- 自動同期 – オンプレミスの MFA サーバー内のユーザーに対する認証方法の変更を継続的に監視し、定義された期間に Microsoft Entra ID に書き込むバックグラウンド サービスを開始します。
- 同期サーバー – MFA Server 移行同期サービスをプライマリでのみ実行するのではなく、セカンダリ MFA サーバーで実行できるようにします。 セカンダリ サーバーで実行するように移行同期サービスを構成するには、MFA Server Migration Utility アプリの登録に証明書を登録するために、`Configure-MultiFactorAuthMigrationUtility.ps1` スクリプトをサーバー上で実行する必要があります。 証明書は、Microsoft Graph に対する認証に使用されます。

移行プロセスは、自動でも手動でもかまいません。

手動プロセスの手順は次のとおりです。

1. ユーザーの移行プロセスまたは複数のユーザーの選択を開始するには、Ctrl キーを押しながら、移行する各ユーザーを選択します。
2. 目的のユーザーを選択した後、**ユーザーの移行**&gt;**選択されたユーザー**&gt;OK を選択**します**。
3. グループ内のすべてのユーザーを移行するには、[**ユーザーの移行**&gt;**Microsoft Entra グループ内のすべてのユーザー**&gt;**OK**] を選択します。
4. 変更されていない場合でも、ユーザーを移行できます。 既定では、ユーティリティは を変更したユーザーのみを移行するように設定されます。 [ **すべてのユーザーの移行** ] を選択して、変更されていない以前に移行したユーザーを再移行します。 変更されていないユーザーの移行は、管理者がユーザーの Microsoft Entra 多要素認証設定をリセットする必要があり、再移行する必要がある場合に、テスト中に役立ちます。

    [Image: [ユーザーの移行] ダイアログのスクリーンショット。]

自動プロセスでは、[設定]で [自動同期選択し、すべてのユーザーを同期するか、特定の Microsoft Entra グループのメンバーのみを同期するかを選択します。

次の表に、さまざまなメソッドの同期ロジックを示します。

| 方式 | 論理 |
| --- | --- |
| **電話** | 内線番号がない場合は、MFA 電話を更新します。内線番号がある場合は、オフィスの電話を更新してください。 例外: 既定の方法がテキスト メッセージの場合は、拡張機能を削除し、MFA 電話を更新します。 |
| バックアップ用の電話 | 内線番号がない場合は、代替電話を更新します。内線番号がある場合は、オフィスの電話を更新してください。例外: 電話とバックアップ電話の両方に内線番号がある場合は、バックアップ電話をスキップします。 |
| **モバイル アプリ** | 最大 5 つのデバイスが移行されます。ユーザーがハードウェア OATH トークンを持っている場合は 4 つだけです。同じ名前のデバイスが複数ある場合は、最新のデバイスのみを移行します。デバイスは最新から最も古い順に並べ替えられます。Microsoft Entra ID に既にデバイスが存在する場合は、OATH トークン秘密鍵と照合して、それに基づいて更新を行います。- OATH トークン シークレット キーに一致するものがない場合は、デバイス トークンで一致します-- 見つかった場合は、OATH Token メソッドを機能させるために MFA サーバー デバイスのソフトウェア OATH トークンを作成します。 通知は、既存の Microsoft Entra 多要素認証デバイスを使用して引き続き機能します。-- 見つからない場合は、新しいデバイスを作成します。新しいデバイスの追加が 5 つのデバイスの制限を超えた場合、デバイスはスキップされます。 |
| **OATH トークン** | Microsoft Entra ID に既にデバイスが存在する場合は、OATH トークン秘密鍵と照合して、それに基づいて更新を行います。- 見つからない場合は、新しいハードウェア OATH トークン デバイスを追加します。新しいデバイスの追加が 5 つのデバイスの制限を超えた場合、OATH トークンはスキップされます。 |

MFA メソッドは、移行された内容に基づいて更新され、既定の方法が設定されます。 MFA Server は最後の移行タイムスタンプを追跡し、ユーザーの MFA 設定が変更された場合、または管理者が **[設定]** ダイアログで移行する内容を変更した場合にのみ、ユーザーを再度移行します。

テスト中は、最初に手動移行を行い、特定の数のユーザーが期待どおりに動作するようにテストすることをお勧めします。 テストが成功したら、移行する Microsoft Entra グループの自動同期を有効にします。 このグループにユーザーを追加すると、ユーザーの情報は自動的に Microsoft Entra ID に同期されます。 MFA Server Migration Utility は 1 つの Microsoft Entra グループを対象としますが、そのグループには、ユーザーと入れ子になったユーザーのグループの両方を含めることができます。

完了すると、完了したタスクが確認されます。

[Image: 確認のスクリーンショット。]

確認メッセージで説明したように、移行されたデータが Microsoft Entra ID 内のユーザー オブジェクトに表示されるまでに数分かかる場合があります。 ユーザーは、 https://aka.ms/mfasetup に移動して、移行されたメソッドを表示できます。

ヒント

Microsoft Entra MFA メソッドを表示する必要がない場合は、グループの表示に必要な時間を短縮できます。 **[表示**&gt;**Azure AD MFA メソッド**]を選択して、**AAD Default**、**AAD Phone**、**AAD Alternate**、**AAD Office**、**AAD Devices**、**AAD OATH Token**の列の表示を切り替えます。 列が非表示の場合、一部の Microsoft Graph API 呼び出しはスキップされるため、ユーザーの読み込み時間が大幅に短縮されます。

##### 移行の詳細を表示する

監査ログまたは Log Analytics を使用して、MFA Server から Microsoft Entra への多要素認証ユーザー移行の詳細を表示できます。

###### 監査ログを使用する

Microsoft Entra 管理センターの監査ログにアクセスして、MFA Server から Microsoft Entra 多要素認証へのユーザー移行の詳細を表示するには、次の手順に従います。

1. 少なくとも[認証管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)にサインインします。
2. **Entra ID**&gt;**監視と健康**&gt;**監査ログ**に移動します。 ログをフィルター処理するには、[ **フィルターの追加]** を選択します。

    [Image: フィルターを追加する方法のスクリーンショット。]
3. [**開始者 (アクター)**] を選択し、[**適用**] を選択します。

    [Image: [Initiated by Actor](https://learn.microsoft.com/ja-jp/entra/identity/authentication/アクターによって開始) オプションのスクリーンショット。]
4. *「Microsoft Entra 多要素認証管理*」と入力し、[**適用**] を選択します。

    [Image: MFA 管理オプションのスクリーンショット。]
5. このフィルターには、MFA Server Migration Utility ログのみが表示されます。 ユーザー移行の詳細を表示するには、行を選択し、[変更されたプロパティ] タブ 選択します。このタブには、登録済みの MFA メソッドと電話番号の変更が表示されます。

    [Image: ユーザー移行の詳細のスクリーンショット。]

    次の表に、各コードの認証方法を示します。

    | Code | 方式 |
    | --- | --- |
    | 0 | Voice モバイル |
    | 2 | 音声オフィス |
    | 3 | 音声代替モバイル |
    | 5 | SMS |
    | 6 | Microsoft Authenticator プッシュ通知 |
    | 7 | ハードウェアまたはソフトウェア トークン OTP |
6. ユーザー デバイスが移行された場合は、別のログ エントリがあります。

    [Image: 移行されたデバイスのスクリーンショット。]

###### Log Analytics を使用する

MFA Server から Microsoft Entra への多要素認証ユーザー移行の詳細は、Log Analytics を使用して照会することもできます。

```kusto
AuditLogs
| where ActivityDateTime > ago(7d)
| extend InitiatedBy = tostring(InitiatedBy["app"]["displayName"])
| where InitiatedBy == "Microsoft Entra multifactor authentication Management"
| extend UserObjectId = tostring(TargetResources[0]["id"])
| extend Upn = tostring(TargetResources[0]["userPrincipalName"])
| extend ModifiedProperties = TargetResources[0]["modifiedProperties"]
| project ActivityDateTime, InitiatedBy, UserObjectId, Upn, ModifiedProperties
| order by ActivityDateTime asc
```

このスクリーンショットは、ユーザー移行の変更を示しています。

[Image: 移行されたユーザーの Log Analytics のスクリーンショット。]

このスクリーンショットは、デバイス移行の変更を示しています。

[Image: 移行されたデバイスの Log Analytics のスクリーンショット。]

Log Analytics を使用して、ユーザーの移行アクティビティを集計することもできます。

```kusto
AuditLogs
| where ActivityDateTime > ago(7d)
| extend InitiatedBy = tostring(InitiatedBy["app"]["displayName"])
| where InitiatedBy == "Microsoft Entra multifactor authentication Management"
| extend UserObjectId = tostring(TargetResources[0]["id"])
| summarize UsersMigrated = dcount(UserObjectId) by InitiatedBy, bin(ActivityDateTime, 1d)
```

[Image: Log Analytics の概要のスクリーンショット。]

#### 検証とテスト

ユーザー データが正常に移行されたら、グローバル テナントを変更する前に、段階的ロールアウトを使用してエンドユーザー エクスペリエンスを検証できます。 次のプロセスでは、MFA の段階的ロールアウトの特定の Microsoft Entra グループを対象とすることができます。 段階的ロールアウトでは、対象グループのユーザーに対して、MFA を実行するためにオンプレミスで送信するのではなく、Microsoft Entra 多要素認証を使用して MFA を実行するように Microsoft Entra ID に指示します。 検証とテストは可能です。Microsoft Entra 管理センターを使用することをお勧めしますが、必要に応じて Microsoft Graph を使用することもできます。

##### 段階的ロールアウトを有効にする

1. 次の URL に移動します。 [段階的なロールアウト機能を有効にする - Microsoft Azure](https://entra.microsoft.com/#view/Microsoft_AAD_IAM/StagedRolloutEnablementBladeV2)。
2. **Azure 多要素認証**を **[オン]** に変更し、[**グループの管理**] を選択します。

    [Image: 段階的ロールアウトのスクリーンショット。]
3. [ **グループの追加]** を選択し、Microsoft Entra 多要素認証を有効にするユーザーを含むグループを追加します。 選択したグループが表示リストに表示されます。

    手記

    次の Microsoft Graph メソッドを使用して対象とするグループも、この一覧に表示されます。

    [Image: [グループの管理] メニューのスクリーンショット。]

##### Microsoft Graph を使用して段階的ロールアウトを有効にする

1. featureRolloutPolicy を作成します

    1. https://aka.ms/ge に移動し、段階的ロールアウト用に設定するテナントのハイブリッド ID 管理者アカウントを使用して Graph Explorer にログインします。
    2. 次のエンドポイントをターゲットとする POST が選択されていることを確認します: `https://graph.microsoft.com/v1.0/policies/featureRolloutPolicies`
    3. 要求の本文には、次のものが含まれている必要があります ( **MFA ロールアウト ポリシー** を組織の名前と説明に変更します)。

        ```msgraph
        {
             "displayName": "MFA rollout policy",
             "description": "MFA rollout policy",
             "feature": "multiFactorAuthentication",
             "isEnabled": true,
             "isAppliedToOrganization": false
        }
        ```

        [Image: 要求のスクリーンショット。]
    4. 同じエンドポイントで GET を実行し、 **ID** 値を書き留めます (次の図を参照)。

        [Image: GET コマンドのスクリーンショット。]
2. テストするユーザーを含む Microsoft Entra グループをターゲットにする

    1. 次のエンドポイントを使用して POST 要求を作成します ({ID of policy} は、手順 1d からコピーした **ID** 値に置き換えます)。

        `https://graph.microsoft.com/v1.0/policies/featureRolloutPolicies/{ID of policy}/appliesTo/$ref`
    2. 要求の本文には、次のものが含まれている必要があります ({ID of group} を、段階的ロールアウトの対象にするグループのオブジェクト ID に置き換えます)。

        ```msgraph
        {
        "@odata.id": "https://graph.microsoft.com/v1.0/directoryObjects/{ID of group}"
        }
        ```
    3. 段階的ロールアウトでターゲットにする他のグループに対して、ステップ a と b を繰り返します。
    4. 現在のポリシーを表示するには、次の URL に対して GET を実行します。

        `https://graph.microsoft.com/v1.0/policies/featureRolloutPolicies/{policyID}?$expand=appliesTo`

        上記のプロセスでは [、featureRolloutPolicy リソース](https://learn.microsoft.com/ja-jp/graph/api/resources/featurerolloutpolicy?view=graph-rest-1.0&preserve-view=true)を使用します。 パブリック ドキュメントは、新しい multifactorAuthentication 機能でまだ更新されていませんが、API の操作方法に関する詳細な情報が含まれています。
3. エンド ユーザーの MFA エクスペリエンスを確認します。 確認すべき点をいくつか次に示します。

    1. ユーザーは自分のメソッドを https://aka.ms/mfasetup で確認できますか?
    2. ユーザーは電話/テキスト メッセージを受信しますか?
    3. 上記の方法を使用して正常に認証できますか?
    4. ユーザーは Authenticator 通知を正常に受信しますか? これらの通知を承認することはできますか? 認証は成功しましたか?
    5. ユーザーはハードウェア OATH トークンを使用して正常に認証できますか?

#### ユーザーを教育する

新しい認証フローを含め、Microsoft Entra 多要素認証に移行したときに想定される内容をユーザーが把握していることを確認します。 移行が完了したら、ユーザー ポータルではなく、Microsoft Entra ID 結合登録ポータル (https://aka.ms/mfasetup) を使用して認証方法を管理するようにユーザーに指示することもできます。 Microsoft Entra ID の認証方法に加えられた変更は、オンプレミス環境に反映されません。 MFA Server にロールバックする必要がある状況では、ユーザーが Microsoft Entra ID で行った変更は、MFA サーバー ユーザー ポータルでは使用できません。

認証に Microsoft Entra 多要素認証サーバーに依存するサード パーティ製ソリューションを使用する場合 (認証サービスの参照)、ユーザー ポータルで引き続き MFA メソッドを変更する必要があります。 これらの変更は、Microsoft Entra ID に自動的に同期されます。 これらのサード パーティ製ソリューションを移行したら、Microsoft Entra ID の統合登録ページにユーザーを移動できます。

#### ユーザーの移行を完了する

すべての ユーザー データが移行されるまで、「ユーザー データの移行 」セクション と「検証とテスト 」セクションにある移行手順を繰り返します。

#### MFA サーバーの依存関係を移行する

認証サービスで収集したデータ ポイントを使用して、必要なさまざまな移行の実行を開始します。 これが完了したら、MFA サーバーのユーザー ポータルではなく、統合された登録ポータルでユーザーに認証方法を管理してもらうことを検討してください。

#### ドメイン フェデレーション設定を更新する

ユーザーの移行を完了し、すべての 認証サービス を MFA Server から移動したら、ドメイン フェデレーション設定を更新します。 更新後、Microsoft Entra はオンプレミスのフェデレーション サーバーに MFA 要求を送信しなくなりました。

オンプレミスのフェデレーション サーバーへの MFA 要求を無視するように Microsoft Entra ID を構成するには、次の例に示すように、Microsoft Graph PowerShell SDK をインストールし、federatedIdpMfaBehaviorを に設定します。

##### 依頼

```http
PATCH https://graph.microsoft.com/beta/domains/contoso.com/federationConfiguration/6601d14b-d113-8f64-fda2-9b5ddda18ecc
Content-Type: application/json
{
  "federatedIdpMfaBehavior": "rejectMfaByFederatedIdp"
}
```

##### 応答

手記

ここで示す応答オブジェクトは、読みやすくするために短縮される場合があります。

```http
HTTP/1.1 200 OK
Content-Type: application/json
{
  "@odata.type": "#microsoft.graph.internalDomainFederation",
  "id": "6601d14b-d113-8f64-fda2-9b5ddda18ecc",
   "issuerUri": "http://contoso.com/adfs/services/trust",
   "metadataExchangeUri": "https://sts.contoso.com/adfs/services/trust/mex",
   "signingCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
   "passiveSignInUri": "https://sts.contoso.com/adfs/ls",
   "preferredAuthenticationProtocol": "wsFed",
   "activeSignInUri": "https://sts.contoso.com/adfs/services/trust/2005/usernamemixed",
   "signOutUri": "https://sts.contoso.com/adfs/ls",
   "promptLoginBehavior": "nativeSupport",
   "isSignedAuthenticationRequestRequired": true,
   "nextSigningCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
   "signingCertificateUpdateStatus": {
        "certificateUpdateResult": "Success",
        "lastRunDateTime": "2021-08-25T07:44:46.2616778Z"
    },
   "federatedIdpMfaBehavior": "rejectMfaByFederatedIdp"
}
```

ユーザーが段階的ロールアウト ツールの対象であるかどうかに関係なく、MFA のためにオンプレミスのフェデレーション サーバーにリダイレクトされなくなります。 有効になるまでに最大 24 時間かかる場合があることに注意してください。

手記

ドメイン フェデレーション設定の更新が有効になるまでに最大 24 時間かかることがあります。

#### 省略可能: MFA サーバー ユーザー ポータルを無効にする

すべてのユーザー データの移行が完了したら、エンド ユーザーは Microsoft Entra ID の統合登録ページの使用を開始して MFA メソッドを管理できます。 ユーザーが MFA Server でユーザー ポータルを使用できないようにするには、次の 2 つの方法があります。

- MFA Server ユーザー ポータルの URL を https://aka.ms/mfasetup にリダイレクトする
- MFA Server の [ユーザー ポータル] セクションの [**設定**] タブの下にある [**ユーザーのログインを許可**する] チェック ボックスをオフにして、ユーザーがポータルに完全にログインできないようにします。

#### MFA サーバーの使用停止

Microsoft Entra 多要素認証サーバーが不要になったら、通常のサーバーの非推奨のプラクティスに従ってください。 MFA サーバーの提供終了を示すために、Microsoft Entra ID に特別なアクションは必要ありません。

### ロールバック計画

アップグレードに問題がある場合は、次の手順に従ってロールバックします。

1. MFA Server 8.1 をアンインストールします。
2. PhoneFactor.pfdata をアップグレードする前に作成されたバックアップに置き換えます。

    手記

    バックアップが行われた後の変更はすべて失われますが、アップグレードの直前にバックアップが行われ、アップグレードが失敗した場合は最小限にする必要があります。
3. 以前のバージョン (8.0.x.x など) のインストーラーを実行します。
4. オンプレミスのフェデレーション サーバーへの MFA 要求を受け入れるように Microsoft Entra ID を構成します。 次の例に示すように、Graph PowerShell を使用して [federatedIdpMfaBehavior](https://learn.microsoft.com/ja-jp/graph/api/resources/internaldomainfederation?view=graph-rest-1.0&preserve-view=true#federatedidpmfabehavior-values) を `enforceMfaByFederatedIdp`に設定します。

    **依頼**

    ```http
    PATCH https://graph.microsoft.com/beta/domains/contoso.com/federationConfiguration/6601d14b-d113-8f64-fda2-9b5ddda18ecc
    Content-Type: application/json
    {
      "federatedIdpMfaBehavior": "enforceMfaByFederatedIdp"
    }
    ```

    読みやすくするために、次の応答オブジェクトが短縮されています。

    **応答**

    ```http
    HTTP/1.1 200 OK
    Content-Type: application/json
    {
      "@odata.type": "#microsoft.graph.internalDomainFederation",
      "id": "6601d14b-d113-8f64-fda2-9b5ddda18ecc",
       "issuerUri": "http://contoso.com/adfs/services/trust",
       "metadataExchangeUri": "https://sts.contoso.com/adfs/services/trust/mex",
       "signingCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
       "passiveSignInUri": "https://sts.contoso.com/adfs/ls",
       "preferredAuthenticationProtocol": "wsFed",
       "activeSignInUri": "https://sts.contoso.com/adfs/services/trust/2005/usernamemixed",
       "signOutUri": "https://sts.contoso.com/adfs/ls",
       "promptLoginBehavior": "nativeSupport",
       "isSignedAuthenticationRequestRequired": true,
       "nextSigningCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
       "signingCertificateUpdateStatus": {
            "certificateUpdateResult": "Success",
            "lastRunDateTime": "2021-08-25T07:44:46.2616778Z"
        },
       "federatedIdpMfaBehavior": "enforceMfaByFederatedIdp"
    }
    ```

Microsoft Entra 多要素認証 の 段階的ロールアウトを Offに設定します。 ユーザーは、MFA のためにオンプレミスのフェデレーション サーバーに再びリダイレクトされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-mfa-upload-oath-tokens"} -->
## CSV 形式でハードウェア OATH トークンをアップロードする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-upload-oath-tokens
- Summary: CSV ファイルと全体管理者ロールを使用して、Microsoft Entra ID でハードウェア OATH トークンをアップロードする方法について説明します。

ハードウェア OATH トークンには、通常、トークン内に事前にプログラムされた秘密鍵 (シード) が付属しています。 ユーザーがハードウェア OATH トークンを使用して Microsoft Entra ID で職場または学校アカウントにサインインできるようにするには、管理者がテナントにトークンを追加する必要があります。

トークンを追加する推奨される方法は、最小限の特権を持つ管理者ロールで Microsoft Graph を使用することです。 最小限の特権ロールを使用する更新されたプロセスはプレビュー段階です。 詳細については、「[ハードウェア OATH トークン (プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview)」を参照してください。

Microsoft Graph API を使用する代わりに、Microsoft Entra ID Premium ライセンスを持つテナントでは、Microsoft Entra ID に対してこれらのキーを全体管理者に入力させることができます。 CSV 形式でトークンをアップロードする場合、プレビューの新機能と互換性がありません。 CSV アップロードの代わりにハードウェア OATH トークン プレビューを使用するには、「 [Microsoft Entra ID (プレビュー)で OATH トークンを管理する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-manage-oath-tokens)」を参照してください。

### CSV 形式

秘密キーは 128 文字に制限されており、一部のトークンと互換性がありません。 秘密キーに含めることができるのは、文字 *a-z* または *A-Z* と数字 *2-7* のみです。また、*Base32* でエンコードする必要があります。

再シードできるプログラミング可能な OATH 時間ベースのワンタイム パスコード (TOTP) ハードウェア トークンは、ソフトウェア トークンの設定フローで Microsoft Entra ID を使用して設定することもできます。

[Image: OATH トークン管理のスクリーンショット。]

トークンを取得したら、全体管理者はトークンをコンマ区切り値 (CSV) ファイル形式でアップロードする必要があります。 ファイルには、次の例に示すように、UPN、シリアル番号、秘密鍵、時間間隔、製造元、モデルが含まれている必要があります:

```csv
upn,serial number,secret key,time interval,manufacturer,model
Helga@contoso.com,1234567,2234567abcdef2234567abcdef,60,Contoso,HardwareKey
```

メモ

CSV ファイルにヘッダー行が含まれていることを確認します。

CSV ファイルとして適切にフォーマットされると、全体管理者は Microsoft Entra 管理センターにサインインし、 **Entra ID**&gt;**Multifactor 認証**&gt;**OATH トークン**に移動し、結果の CSV ファイルをアップロードできます。

CSV ファイルのサイズによって異なりますが、この処理には数分間かかることがあります。 **[最新の情報に更新]** ボタンを選択して、現在の状態を取得します。 ファイルにエラーがある場合、修正するために、エラーが含まれる CSV ファイルをダウンロードできます。 ダウンロードした CSV ファイル内のフィールド名は、アップロードされたバージョンとは異なります。

ユーザーは、最大 5 つの OATH ハードウェア トークンまたはいつでも使用されるように構成された認証アプリケーション (Microsoft Authenticator アプリなど) を組み合わせることもできます。 ハードウェア OATH トークンは、リソース テナントのゲスト ユーザーに割り当てることはできません。

重要

各トークンを 1 人のユーザーのみに割り当てるようにしてください。 1 つのトークンを複数のユーザーに割り当てることはできません。

### アップロード処理中のエラーのトラブルシューティング

場合によっては、CSV ファイルのアップロード処理で競合や問題などが発生する可能性があります。 競合や問題が発生した場合は、次のように通知されます。

[Image: アップロード エラーの例のスクリーンショット。]

エラー メッセージを確認するには、必ず **[詳細の表示]** を選択 してください。 **[ハードウェア トークンの状態]** ブレードが開き、アップロードの状態の概要が表示されます。 次の例のように、エラーが発生したか、複数のエラーが発生したかが表示されます。

[Image: ハードウェア トークンの状態の例のスクリーンショット。]

一覧表示されたエラーの原因を特定するには、表示する状態の横にあるチェック ボックスをオンにして、[ **ダウンロード** ] オプションをアクティブにします。 このオプションは、特定されたエラーを含む CSV ファイルをダウンロードします。

[Image: ダウンロード状態の例のスクリーンショット。]

ダウンロードしたファイルの名前は **Failures\_filename.csv**で、 *ファイル名* はアップロードされたファイルの名前です。 ファイルは、ブラウザーの既定のダウンロード ディレクトリに保存されます。

この例では、テナント ディレクトリに現在存在しないユーザーとして識別されるエラーを示します。

[Image: エラー理由の例のスクリーンショット。]

一覧表示されているエラーを修正したら、正常に処理されるまで CSV をもう一度アップロードします。 各試行の状態情報は 30 日間保持されます。 CSV を削除するには、状態の横にあるチェック ボックスをオンにし、[ **状態の削除**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-migrate-mfa-server-to-azure-mfa"} -->
## MFA サーバーから Microsoft Entra 多要素認証に移行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-azure-mfa
- Summary: オンプレミスの MFA サーバーから Microsoft Entra 多要素認証への移行に関するステップ バイ ステップのガイダンス

多要素認証は、インフラストラクチャと資産を不正ユーザーからセキュリティで保護するために重要です。 Azure Multi-Factor Authentication Server (MFA Server) は、新しいデプロイには利用不可であり、かつ非推奨です。 MFA サーバーを使っているお客様は、クラウドベースの Microsoft Entra 多要素認証の使用に移行する必要があります。

この記事は、次のようなハイブリッド環境があることを前提としています。

- 多要素認証のために MFA Server を使用している。
- Active Directory フェデレーション サービス (AD FS) または別の ID プロバイダー フェデレーション製品によるフェデレーションを Microsoft Entra ID で使っている。
    - この記事の対象は AD FS ですが、他の ID プロバイダーにも同様の手順が適用されます。
- MFA Server が AD FS と統合されている。
- 認証に AD FS を使用しているアプリケーションがある場合がある。

目標に応じて、移行について複数の最終状態が考えられます。

| - | 目標: MFA Server のみの使用を停止する | 目標: MFA サーバーの使用を停止し、Microsoft Entra 認証に移行する | 目標: MFA Server と AD FS の使用を停止する |
| --- | --- | --- | --- |
| MFA プロバイダー | MFA プロバイダーを MFA サーバーから Microsoft Entra 多要素認証に変更します。 | MFA プロバイダーを MFA サーバーから Microsoft Entra 多要素認証に変更します。 | MFA プロバイダーを MFA サーバーから Microsoft Entra 多要素認証に変更します。 |
| ユーザー認証 | Microsoft Entra 認証には引き続きフェデレーションを使います。 | パスワード ハッシュ同期 (優先) またはパススルー認証**および**シームレスなシングル サインオン (SSO) を備えた Microsoft Entra ID に移行します。 | パスワード ハッシュ同期 (優先) またはパススルー認証**および** SSO を備えた Microsoft Entra ID に移行します。 |
| アプリケーション認証 | アプリケーション に AD FS 認証を引き続き使用します。 | アプリケーション に AD FS 認証を引き続き使用します。 | Microsoft Entra 多要素認証に移行する前に、アプリを Microsoft Entra ID に移行します。 |

可能な場合は、多要素認証とユーザー認証の両方を Azure に移行します。 詳細な手順のガイダンスについては、[Microsoft Entra 多要素認証と Microsoft Entra ユーザー認証への移行](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-user-authentication)に関する記事を参照してください。

ユーザー認証を移行できない場合は、[フェデレーションを使って Microsoft Entra 多要素認証に移行する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-with-federation)ための詳細な手順のガイダンスを参照してください。

### 前提条件

- AD FS 環境 (MFA Server を移行する前に、すべてのアプリを Microsoft Entra に移行しない場合に必要)
    - AD FS for Windows Server 2019、ファーム動作レベル (FBL) 4 にアップグレードします。 このアップグレードにより、グループ メンバーシップに基づいて認証プロバイダーを選択でき、移行がユーザーに対してよりシームレスになります。 AD FS for Windows Server 2016 FBL 3 でも移行は可能ですが、この移行はユーザーに対してシームレスではありません。 移行中は、移行が完了するまで、認証プロバイダー (MFA サーバーまたは Microsoft Entra 多要素認証) を選ぶように求めるメッセージがユーザーに表示されます。
- アクセス許可
    - Microsoft Entra 多要素認証の AD FS ファームを構成するための Active Directory のエンタープライズ管理者ロール
    - この機能を管理するには、[全体管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)が必要です。

### すべての移行パスに関する考慮事項

MFA サーバーから Microsoft Entra 多要素認証に移行するには、登録されている MFA 電話番号を移行するだけでは不十分です。 Microsoft の MFA サーバーは多くのシステムと統合できます。Microsoft Entra 多要素認証と統合するための最適な方法を理解するために、これらのシステムで MFA サーバーがどのように使われているかを評価する必要があります。

#### MFA ユーザー情報を移行する

ユーザーを一括で移行する場合の一般的な考え方には、リージョン、部署、または管理者などのロールによるユーザーの移行が含まれます。 テストおよびパイロット グループから始めて、ユーザー アカウントを反復的に移動し、必ずロールバック計画を準備してください。

[MFA サーバー移行ユーティリティ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-server-migration-utility)を使用して、オンプレミスの Azure MFA Server 内に格納されている MFA データを Microsoft Entra 多要素認証と同期し、[段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)を使用してユーザーを Microsoft Entra 多要素認証に再ルーティングできます。 段階的ロールアウトを使用すると、ドメイン フェデレーション設定を変更せずにテストできます。

MFA Server にリンクされている古いアカウントと新しく追加したアカウントをユーザーが区別できるようにするには、MFA Server 上のモバイル アプリのアカウント名が、2 つのアカウントを区別できる名前になっている必要があります。 たとえば、MFA Server の [モバイル アプリ] の下に表示されるアカウント名が**オンプレミス MFA Server** に変更されているとします。 Microsoft Authenticator のアカウント名は、次にユーザーにプッシュ通知されると変更されます。

電話番号を移行すると、古い番号が移行される可能性があり、パスワードレス モードの Microsoft Authenticator サインインなど、安全な方法を設定する代わりに、ユーザーが電話ベースの MFA を使用し続ける可能性があります。 したがって、選択した移行パスに関係なく、[統合されたセキュリティ情報](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-registration-mfa-sspr-combined)をすべてのユーザーに登録してもらうことをお勧めします。

##### ハードウェア セキュリティ キーを移行する

Microsoft Entra ID では、ハードウェア OATH トークンのサポートが提供されています。 [MFA サーバー移行ユーティリティ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-server-migration-utility)を使うと、MFA サーバーと Microsoft Entra 多要素認証の間で MFA 設定を同期し、[段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)を使って、ドメイン フェデレーション設定を変更せずにユーザーの移行をテストできます。

ハードウェア OATH トークンのみを移行する場合は、一般に "シード ファイル" と呼ばれる [CSV ファイルを使用して Microsoft Entra ID にトークンをアップロードする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview)必要があります。 シード ファイルには、シークレット キー、トークンのシリアル番号、トークンを Microsoft Entra ID にアップロードするために必要なその他の情報が含まれます。

シークレット キーが含まれるシード ファイルがなくなると、MFA Server からシークレット キーをエクスポートできません。 シークレット キーにアクセスできなくなった場合のサポートについては、ハードウェア ベンダーにお問い合せください。

MFA Server Web サービス SDK を使用すると、特定のユーザーに割り当てられた OATH トークンのシリアル番号をエクスポートできます。 この情報とシード ファイルを使って、トークンを Microsoft Entra ID にインポートし、シリアル番号に基づいて、指定されたユーザーに OATH トークンを割り当てることができます。 デバイスから OTP 情報を指定して登録を完了するように、インポート時にユーザーに通知する必要があります。 MFA Server 上のヘルプ ファイルのトピック **[GetUserInfo]**&gt;**[userSettings]**&gt;**[OathTokenSerialNumber]** を参照してください。

#### その他の移行

MFA サーバーから Microsoft Entra 多要素認証への移行を決定すると、その他の移行も可能になります。 その他の移行を実行できるかどうかは、多くの要因 (特に以下の要因) によって決まります。

- ユーザーに対して Microsoft Entra 認証を使う意図がある
- アプリケーションを Microsoft Entra ID に移行する意図がある

MFA Server はアプリケーションとユーザー認証の両方に不可欠であるため、MFA 移行の一環として、これらの機能の両方を Azure に移行し、最終的に AD FS の使用を停止することを検討してください。

推奨事項:

- 堅牢なセキュリティとガバナンスが可能になるため、Microsoft Entra ID を認証に使う
- 可能であればアプリケーションを Microsoft Entra ID に移行します

組織に最適なユーザー認証方法を選択するには、「[Microsoft Entra ハイブリッド ID ソリューションの適切な認証方法を選ぶ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn)」を参照してください。 パスワード ハッシュ同期 (PHS) を使用することをお勧めします。

#### パスワードレスの認証

2 つ目の要素として Microsoft Authenticator を使用するユーザーの登録の一環として、パスワードレスの電話でのサインインを有効にすることをお勧めします。 FIDO2 セキュリティ キーや Windows Hello for Business などの他のパスワードレスの方法を含む詳細については、「[Microsoft Entra ID でパスワードレス認証のデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-deployment#plan-for-and-deploy-microsoft-authenticator)」を参照してください。

#### Microsoft Identity Manager セルフサービス パスワード リセット

Microsoft Identity Manager (MIM) SSPR では、MFA Server を使用して、パスワード リセット フローの一部として SMS ワンタイム パスコードを呼び出すことができます。 MIM は、Microsoft Entra 多要素認証を使うように構成することはできません。 SSPR サービスの Microsoft Entra SSPR への移行を検討することをお勧めします。 ユーザーが Microsoft Entra 多要素認証に登録する機会を利用し、統合された登録エクスペリエンスを使って Microsoft Entra SSPR に登録することができます。

SSPR サービスを移動できない場合、または MFA Server を使用して Privileged Access Management (PAM) シナリオの MFA 要求を呼び出す場合は、[代替のサード パーティ MFA オプション](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/working-with-custommfaserver-for-mim)に更新することをお勧めします。

#### RADIUS クライアントと Microsoft Entra 多要素認証

MFA Server は、RADIUS プロトコルをサポートするアプリケーションとネットワーク デバイスに対して多要素認証を呼び出すことができるように、この RADIUS をサポートしています。 RADIUS と MFA サーバーを使っている場合は、クライアント アプリケーションを最新のプロトコル (SAML、OpenID Connect、Microsoft Entra ID の OAuth など) に移行することをお勧めします。 アプリケーションを更新できない場合、ネットワーク ポリシー サーバー (NPS) と Microsoft Entra 多要素認証拡張機能をデプロイできます。 ネットワーク ポリシー サーバー (NPS) 拡張機能は、RADIUS ベースのアプリケーションと Microsoft Entra 多要素認証の間のアダプターとして機能し、認証の 2 番目の要素を提供します。 この "アダプター" により、RADIUS クライアントを Microsoft Entra 多要素認証に移行でき、MFA サーバーの使用を停止できます。

##### 重要な考慮事項

RADIUS クライアントに NPS を使用する場合は制限があるため、RADIUS クライアントを評価して、最新の認証プロトコルにアップグレードできるかどうかを判断することをお勧めします。 サポートされている製品のバージョンとそれらの機能については、サービス プロバイダーに確認してください。

- NPS 拡張機能では、Microsoft Entra 条件付きアクセス ポリシーは使われません。 RADIUS の使用を継続し、NPS 拡張機能を使用する場合、NPS に送信されるすべての認証要求でユーザーが MFA を実行する必要があります。
- ユーザーは、NPS 拡張機能を使用する前に、Microsoft Entra 多要素認証に登録する必要があります。 そうしないと、拡張機能はユーザーの認証に失敗し、ヘルプ デスクの呼び出しが生成される場合があります。
- NPS 拡張機能で MFA が呼び出されると、MFA 要求がユーザーの既定の MFA メソッドに送信されます。
    - サインインは Microsoft 以外のアプリケーションで行われるため、多要素認証が必要であること、および要求がデバイスに送信されたことを知らせる視覚的通知が、多くの場合はユーザーに表示されません。
    - 多要素認証の要件を満たすために、この要件の期間中、ユーザーは既定の認証方法にアクセスできる必要があります。 別の方法を選択することはできません。 既定の認証方法は、テナントの認証方法と多要素認証のポリシーで無効になっている場合でも使用されます。
    - ユーザーは、[セキュリティ情報] ページで既定の多要素認証方法を変更できます (aka.ms/mysecurityinfo)。
- RADIUS クライアントで使用可能な MFA メソッドは、RADIUS アクセス要求を送信するクライアント システムによって制御されます。
    - パスワードを入力した後にユーザー入力が必要になる MFA メソッドは、RADIUS を使用したアクセス チャレンジ応答をサポートするシステムでのみ使用できます。 入力方式には、OTP、ハードウェア OATH トークン、または Microsoft Authenticator などがあります。
    - 一部のシステムでは、使用可能な多要素認証方法が Microsoft Authenticator プッシュ通知と電話呼び出しに制限される場合があります。

注意

RADIUS クライアントと NPS システムの間で使用されるパスワード暗号化アルゴリズムと、クライアントが使用できる入力方式によって、使用できる認証方法が決まります。 詳細については、[ユーザーが使用できる認証方法の決定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension)に関するページを参照してください。

一般的な RADIUS クライアントの統合には、[リモート デスクトップ ゲートウェイ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-rdg)や [VPN サーバー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-vpn)などのアプリケーションが含まれます。 その他の統合を次に示します。

- Citrix Gateway
    - [Citrix Gateway](https://docs.citrix.com/en-us/citrix-gateway) では、RADIUS と NPS の両方の拡張機能の統合と、SAML 統合がサポートされています。
- Cisco VPN
    - Cisco VPN では、[SSO の RADIUS 認証と SAML 認証](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-secure-firewall-secure-client)の両方がサポートされています。
    - RADIUS 認証から SAML に移行すると、NPS 拡張機能をデプロイすることなく、Cisco VPN を統合できます。
- すべての VPN
    - 可能であれば、VPN を SAML アプリとしてフェデレーションすることをお勧めします。 このフェデレーションを使用すると、条件付きアクセスを使用できます。 詳細については、[Microsoft Entra ID アプリ ギャラリーに統合されている VPN ベンダー一覧](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/secure-hybrid-access#secure-hybrid-access-through-azure-ad-partner-integrations)を参照してください。

#### NPS のデプロイに関するリソース

- [新しい NPS インフラストラクチャを追加する](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/nps/nps-top)
- [NPS デプロイのベスト プラクティス](https://www.youtube.com/watch?v=qV9wddunpCY)
- [Microsoft Entra 多要素認証 NPS 拡張機能の正常性チェック スクリプト](https://github.com/Azure-Samples/azure-mfa-nps-extension-health-check)
- [既存の NPS インフラストラクチャと Microsoft Entra 多要素認証の統合](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-vpn)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-user-authentication"} -->
## Microsoft Entra多要素認証およびMicrosoft Entraユーザー認証に移行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-user-authentication
- Summary: オンプレミスの MFA Server から多要素認証とMicrosoft Entraユーザー認証Microsoft Entraに移行するためのガイダンス

多要素認証は、インフラストラクチャと資産を悪意のあるアクターからセキュリティ保護するのに役立ちます。 Microsoft Multi-Factor Authentication Server (MFA Server) は、新しいデプロイでは提供されなくなりました。 MFA Server を使用しているお客様は、Microsoft Entra 多要素認証に移行する必要があります。

MFA Server から Microsoft Entra ID に移行するには、いくつかのオプションがあります。

- 良い:[MFAサービスのみをMicrosoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-azure-mfa)に移動します。
- 改善: MFA サービスとユーザー認証をMicrosoft Entra IDに移行します。この記事で説明します。
- ベスト: すべてのアプリケーション、MFA サービス、ユーザー認証をMicrosoft Entra IDに移行します。 この記事で説明するアプリケーションの移動を計画している場合は、この記事の「Microsoft Entra IDへのアプリケーションの移動」セクションを参照してください。

組織に適した MFA 移行オプションを選択するには、「[MFA サーバーから Microsoft Entra 多要素認証へ移行する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-azure-mfa)」に関する考慮事項を参照してください。

次の図は、一部のアプリケーションを AD FS に保持しながら、多要素認証とクラウド認証をMicrosoft Entraに移行するプロセスを示しています。 このプロセスにより、グループ メンバーシップに基づいてユーザーをMFA ServerからMicrosoft Entra多要素認証に反復的に移行することが可能になります。

この記事の以降のセクションでは、各ステップについて説明します。

注

この移行の一環として、アプリケーションをMicrosoft Entra IDに移行することを計画している場合は、MFA 移行の前に行う必要があります。 すべてのアプリを移動する場合は、MFA 移行プロセスのセクションをスキップできます。 この記事の最後にあるアプリケーションの移動に関するセクションを参照してください。

### Microsoft Entra IDおよびユーザー認証に移行するプロセス

[Image: Microsoft Entra IDおよびユーザー認証に移行するプロセス。]

### グループと条件付きアクセスを準備する

グループは、MFA 移行のために 3 つの容量で使用されます。

- **段階的な展開を使用して、ユーザーを Microsoft Entra の多要素認証に繰り返し移行するには。**

    Microsoft Entra IDで作成されたグループ (クラウド専用グループとも呼ばれます) を使用します。 Microsoft Entraセキュリティ グループまたはMicrosoft 365 グループは、ユーザーを MFA に移動する場合と条件付きアクセス ポリシーに使用できます。

    重要

    段階的ロールアウトでは、入れ子になったグループと動的メンバーシップ グループはサポートされていません。 これらの種類のグループは使用しないでください。
- **条件付きアクセス ポリシー**。 条件付きアクセスには、Microsoft Entra ID グループまたはオンプレミス グループを使用できます。
- **AD FS アプリケーションの要求規則で Microsoft Entra の多要素認証を呼び出す。** この手順は AD FS でアプリケーションを使用する場合にのみ適用されます。

    "オンプレミスのActive Directoryセキュリティグループを使用する必要があります。" Microsoft Entraの多要素認証が追加の認証方法になると、各依存パーティの信頼でその方法を使用するユーザーのグループを指定できます。 たとえば、既に移行したユーザーには多要素認証Microsoft Entra呼び出し、まだ移行されていないユーザーには MFA Server を呼び出すことができます。 この方法は、テストと移行中の両方に役立ちます。

注

セキュリティに使用されるグループを再利用しないことをお勧めします。 条件付きアクセス ポリシーを使用して高価値のアプリのグループをセキュリティで保護するには、セキュリティ グループのみを使用します。

#### 条件付きアクセス ポリシーを構成する

ユーザーへの MFA 要求タイミングの判断で既に条件付きアクセスを使用している場合は、ポリシーを変更する必要はありません。 ユーザーがクラウド認証に移行されると、条件付きアクセス ポリシーで定義されている多要素認証Microsoft Entra使用が開始されます。 AD FS と MFA Server にはリダイレクトされなくなります。

フェデレーション ドメインで **federatedIdpMfaBehavior** が `enforceMfaByFederatedIdp` に設定されているか、**SupportsMfa** フラグが `$True` に設定されている場合 (両方が設定されている場合、**federatedIdpMfaBehavior** が **SupportsMfa** をオーバーライドします)、要求規則を使用して AD FS に MFA を適用している可能性があります。 この場合は、Microsoft Entra ID証明書利用者信頼に関する要求規則を分析し、同じセキュリティ目標をサポートする条件付きアクセス ポリシーを作成する必要があります。

必要に応じて、段階的ロールアウトを有効にする前に条件付きアクセス ポリシーを構成します。 詳細については、次のリソースを参照してください。

- [条件付きアクセスのデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/plan-conditional-access)
- [一般的な条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-policy-common)

### AD FS を準備する

AD FS に MFA を必要とするアプリケーションがない場合は、このセクションをスキップし、「段階的ロールアウトを準備する」セクションに進んでかまいません。

#### AD FS サーバー ファームを 2019、FBL 4 にアップグレードする

AD FS 2019 では、Microsoftアプリケーションなどの証明書利用者の追加の認証方法を指定するのに役立つ新しい機能がリリースされました。 グループ メンバーシップを使用して認証プロバイダーを決定することで、追加の認証方法を指定できます。 追加の認証方法を指定することで、移行中に他の認証をそのまま維持しながら、多要素認証Microsoft Entraに移行できます。

詳細については、「[WID データベースを使用したWindows Server 2016での AD FS へのアップグレード](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/upgrading-to-ad-fs-in-windows-server)を参照してください。 この記事では、ファームを AD FS 2019 にアップグレードし、FBL を 4 にアップグレードする方法について説明します。

#### Microsoft Entra 多要素認証を呼び出すために、要求規則を構成する

Microsoft Entraの多要素認証が追加の認証方法として利用できるようになったため、要求規則（*リライパーティトラスト*とも呼ばれる）を構成して、Microsoft Entraの多要素認証を使用するユーザーのグループを割り当てることができます。 グループを使用すると、グローバルに、またはアプリケーションによって、どの認証プロバイダーが呼び出されるかを制御できます。 たとえば、統合されたセキュリティ情報に登録したユーザーまたは電話番号を移行したユーザーに対してMicrosoft Entra多要素認証を呼び出し、電話番号が移行されていないユーザーに対して MFA Server を呼び出すことができます。

注

要求規則には、オンプレミスのセキュリティ グループが必要です。

##### 規則をバックアップする

新しい要求規則を構成する前に、規則をバックアップします。 クレーム規則は、クリーンアップ手順の一環として復元する必要があります。

構成に応じて、既存の規則をコピーし、移行用に作成される新しい規則を追加することが必要になる場合もあります。

グローバル規則を表示するには、次のように実行します。

```powershell
Get-AdfsAdditionalAuthenticationRule
```

証明書利用者の信頼を表示するには、次のコマンドを実行し、RPTrustName を証明書利用者の信頼の要求規則の名前に置き換えます。

```powershell
(Get-AdfsRelyingPartyTrust -Name "RPTrustName").AdditionalAuthenticationRules
```

##### アクセス制御ポリシー

注

グループ メンバーシップに基づいて特定の認証プロバイダーが呼び出されるように、アクセス制御ポリシーを構成することはできません。

アクセス制御ポリシーから追加の認証規則に切り替えるには、MFA Server 認証プロバイダーを使用して、証明書利用者の信頼ごとに次のコマンドを実行します。

```powershell
Set-AdfsRelyingPartyTrust -**TargetName AppA -AccessControlPolicyName $Null**
```

このコマンドは、ロジックを現在のAccess Control ポリシーから追加の認証規則に移動します。

##### グループを設定して SID を検索する

Microsoft Entraの多要素認証を呼び出したいユーザーを配置するには、特定のグループが必要です。 そのグループのセキュリティ識別子 (SID) を見つける必要があります。 グループの SID を見つけるには、次のコマンドを実行し、`GroupName` をお使いのグループ名に置き換えます。

```powershell
Get-ADGroup GroupName
```

##### Microsoft Entra 多要素認証を呼び出す要求規則を設定する

次のMicrosoft Graph PowerShell コマンドレットは、グループ内のユーザーが企業ネットワークにいない場合に、Microsoft Entra多要素認証を呼び出します。 `"YourGroupSid"` は、前のコマンドレットを実行して見つかった SID に置き換えます。

[2019 で追加の認証プロバイダーを選択する方法](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/overview/whats-new-active-directory-federation-services-windows-server#how-to-choose-additional-auth-providers-in-2019)を必ず確認してください。

重要

続行する前に、クレーム規則をバックアップします。

###### グローバル要求規則を設定する

次のコマンドを実行し、RPTrustName を証明書利用者の信頼の要求規則の名前に置き換えます。

```powershell
(Get-AdfsRelyingPartyTrust -Name "RPTrustName").AdditionalAuthenticationRules
```

コマンドを実行すると、証明書利用者信頼の現在の追加の認証規則が返されます。 現在の要求規則に次の規則を追加する必要があります。

```console
c:[Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "https://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"https://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

次の例では、ユーザーがネットワークの外部から接続しているときは MFA を要求するように、現在の要求規則が構成されているものとします。 この例には、追加する必要がある規則が含まれています。

```PowerShell
Set-AdfsAdditionalAuthenticationRule -AdditionalAuthenticationRules 'c:[type == 
"https://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork", value == "false"] => issue(type = 
"https://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", value = 
"https://schemas.microsoft.com/claims/multipleauthn" );
 c:[Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "https://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"https://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

###### アプリケーションごとの要求規則を設定する

この例では、特定の証明書利用者の信頼 (アプリケーション) に対するクレーム ルールを変更します。 それには、追加する必要のある追加規則が含まれています。

```PowerShell
Set-AdfsRelyingPartyTrust -TargetName AppA -AdditionalAuthenticationRules 'c:[type == 
"https://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork", value == "false"] => issue(type = 
"https://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", value = 
"https://schemas.microsoft.com/claims/multipleauthn" );
c:[Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "https://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"https://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

#### AD FS Microsoft Entra認証プロバイダーとして多要素認証を構成する

AD FS における多要素認証を設定するためには、各 AD FS サーバーで Microsoft Entra を構成する必要があります。 ファーム内に複数の AD FS サーバーがある場合は、Microsoft Graph PowerShell を使用してリモートで構成できます。

このプロセスの詳細な手順については、「[AD FS サーバーを構成する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-and-azure-mfa#configure-the-ad-fs-servers)」を参照してください。

サーバーを構成したら、Microsoft Entra多要素認証を追加の認証方法として追加できます。

[Image: 追加の認証方法として多要素認証Microsoft Entra追加する方法のスクリーンショット。]

### 段階的ロールアウトを準備する

これで、[段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)を有効にする準備ができました。 段階的ロールアウトを使用すると、ユーザーを PHS または PTA に反復的に移動しながら、オンプレミスの MFA 設定も移行できます。

- [サポートされているシナリオ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#supported-scenarios)を必ず確認してください。
- 最初に、[PHS に関する事前作業](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#prework-for-password-hash-sync)または [PTA に関する事前作業](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#prework-for-pass-through-authentication)を行う必要があります。 PHS をお勧めします。
- 次に、[シームレス SSO に関する事前作業](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#prework-for-seamless-sso)を行います。
- 選択した認証方法について、[クラウド認証の段階的ロールアウトを有効にします](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout#enable-a-staged-rollout-of-a-specific-feature-on-your-tenant)。
- 段階的ロールアウト用に作成したグループを追加します。 ユーザーをグループに順次的に追加し、それらのグループは入れ子型または動的メンバーシップ グループにすることはできません。

### Microsoft Entra多要素認証にユーザーを登録する

このセクションでは、ユーザーが統合セキュリティに登録する (MFA とセルフサービス パスワード リセット) 方法と、MFA 設定を移行する方法について説明します。 Microsoft Authenticatorは、パスワードレス モードと同様に使用できます。 また、いずれかの登録方法を使用して MFA の 2 番目の要素として使用することもできます。

#### 統合されたセキュリティ登録に登録する (推奨)

ユーザーに統合されたセキュリティ情報に登録してもらうことをお勧めします。これは、MFA と SSPR の両方に認証方法とデバイスを登録するための単一の場所です。

Microsoftには、統合された登録プロセスを通じてユーザーをガイドするためにユーザーに提供できる通信テンプレートが用意されています。 これには、メール、ポスター、テーブル テント、他のさまざまなアセットのテンプレートなどがあります。 ユーザーは、`https://aka.ms/mysecurityinfo` で各自の情報を登録します。これにより、統合されたセキュリティ登録の画面に移動します。

信頼できるデバイスまたは場所から登録する必要がある[条件付きアクセスを使用して、セキュリティ登録プロセスを保護する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-security-info-registration)ことをお勧めします。 登録状態の追跡については、「Microsoft Entra ID のAuthentication メソッドアクティビティ」を参照してください。

注

信頼されていない場所またはデバイスから、統合されたセキュリティ情報を登録する必要があるユーザーについては、一時アクセス パスを発行したり、代わりにポリシーから一時的に除外したりできます。

#### MFA Server から MFA 設定を移行する

[MFA Server Migration ユーティリティ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-server-migration-utility)を使用して、MFA Server からMicrosoft Entra IDにユーザーの登録済み MFA 設定を同期できます。 電話番号、ハードウェア トークン、デバイス登録 (Microsoft Authenticator アプリ設定など) を同期できます。

#### ユーザーを適切なグループに追加する

- 新しい条件付きアクセス ポリシーを作成した場合は、それらのグループに適切なユーザーを追加します。
- 要求規則にオンプレミスのセキュリティ グループを作成した場合は、それらのグループに適切なユーザーを追加します。
- 適切な条件付きアクセス規則にユーザーを追加した後でのみ、段階的ロールアウト用に作成したグループにユーザーを追加します。 完了すると、選択した Azure 認証方法 (PHS または PTA) の使用が開始され、MFA が必要な場合には Microsoft Entra の多要素認証が使用されます。

重要

段階的ロールアウトでは、入れ子になったグループと動的メンバーシップ グループはサポートされていません。 これらの種類のグループは使用しないでください。

セキュリティに使用されるグループを再利用しないことをお勧めします。 セキュリティ グループを使用して、条件付きアクセス ポリシーで高価値アプリのグループをセキュリティで保護する場合、その目的のみにグループを使用してください。

### 監視

多くの[Azure Monitor ワークブック](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-use-workbooks)と**使用状況とインサイト**レポートを使用して、デプロイを監視できます。 これらのレポートは、ナビゲーション ウィンドウの Microsoft Entra ID **Monitoring** にあります。

#### 段階的ロールアウトの監視

[\[Workbooks\]](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/Workbooks) セクションで、 **[Public Templates](パブリック テンプレート)** を選択します。 **[Hybrid Auth](https://learn.microsoft.com/ja-jp/entra/identity/authentication/ハイブリッド認証)** セクションで、 **[Groups, Users and Sign-ins in Staged Rollout](https://learn.microsoft.com/ja-jp/entra/identity/authentication/段階的ロールアウトでのグループ、ユーザー、サインイン)** ワークブックを選択します。

このブックを使用すると、以下のアクティビティを監視できます。

- 段階的ロールアウトに追加されたユーザーとグループ。
- 段階的ロールアウトから削除されたユーザーとグループ。
- 段階的ロールアウトでのユーザーのサインイン失敗と、失敗の理由。

#### Microsoft Entra の多要素認証登録の監視

Microsoft Entra多要素認証の登録は、[認証方法の使用状況と分析情報のレポート](https://portal.azure.com/#blade/Microsoft_AAD_IAM/AuthenticationMethodsMenuBlade/AuthMethodsActivity/menuId/AuthMethodsActivity)を使用して監視できます。 このレポートは、Microsoft Entra IDにあります。 **[監視]** を選択し、**[使用状況と分析情報]** を選択します。

[Image: 使用状況と分析情報レポートを見つける方法のスクリーンショット。]

[使用状況と分析情報] で、**[認証方法]** を選択します。

Microsoft Entra 多要素認証の詳細な登録情報は、「登録」タブで確認できます。**Azure 多要素認証に登録されているユーザー**のハイパーリンクを選択すると、登録済みのユーザー一覧をドリルダウンして表示できます。

[Image: [登録] タブのスクリーン ショット。]

#### アプリのサインインの正常性の監視

Appサインイン正常性ワークブックまたはアプリケーション活動使用レポートを使用して、Microsoft Entra IDに移行したアプリケーションを監視します。

- **アプリ サインイン健全性ワークブック**。 このブックの使用に関する詳細なガイダンスについては、「[回復性のためにアプリケーションのサインインの正常性を監視する](https://learn.microsoft.com/ja-jp/entra/architecture/monitor-sign-in-health-for-resilience)」を参照してください。
- **Microsoft Entra アプリケーション アクティビティの使用状況レポート**。 この[report](https://portal.azure.com/#blade/Microsoft_AAD_IAM/UsageAndInsightsMenuBlade/Azure%20AD%20application%20activity)を使用して、個々のアプリケーションの成功したサインインと失敗したサインインを表示したり、特定のアプリケーションのサインイン アクティビティをドリルダウンして表示したりできます。

### クリーンアップのタスク

すべてのユーザーをMicrosoft Entraクラウド認証とMicrosoft Entra多要素認証に移行したら、MFA サーバーの使用を停止する準備が整います。 サーバーを削除する前に、MFA Server のログを調べて、ユーザーまたはアプリケーションによってそれが使用されていないのを確認することをお勧めします。

#### ドメインをマネージド認証に変換する

これで、Microsoft Entra ID内のフェデレーション ドメインをマネージド段階的ロールアウト構成を削除する必要があります。 この変換により、新しいユーザーは移行グループに追加されなくてもクラウド認証を使用できます。

#### AD FS の要求規則を元に戻し、MFA Server 認証プロバイダーを削除する

Microsoft Entra の多要素認証を呼び出すための要求規則を構成するの手順に従い、要求規則を元に戻して、AzureMFAServerAuthentication の要求規則を削除します。

たとえば、規則から次のセクションを削除します。

```console
c:[Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value ==
"**YourGroupSID**"] => issue(Type = "https://schemas.microsoft.com/claims/authnmethodsproviders",
Value = "AzureMfaAuthentication");
not exists([Type == "https://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid",
Value=="YourGroupSid"]) => issue(Type =
"https://schemas.microsoft.com/claims/authnmethodsproviders", Value =
"AzureMfaServerAuthentication");'
```

#### MFA Server を AD FS の認証プロバイダーとして無効にする

この変更により、多要素認証Microsoft Entra認証プロバイダーとしてのみ使用されるようになります。

1. **AD FS 管理コンソール**を開きます。
2. **[サービス]** で、**[認証方法]** を右クリックし、**[多要素認証方法の編集]** を選択します。
3. **Azure Multi-Factor Authentication Server** チェック ボックスをオフにします。

#### MFA Server の使用を停止する

エンタープライズ サーバーの使用停止プロセスに従って、環境内の MFA Server を削除します。

MFA Server の使用停止時に考えられる考慮事項は次のとおりです。

- サーバーを削除する前に、MFA Server のログを調べて、ユーザーまたはアプリケーションによってそれが使用されていないのを確認することをお勧めします。
- サーバー上のコントロール パネルから Multi-Factor Authentication Server をアンインストールします。
- 必要に応じて、最初のバックアップ後に残っているログとデータ ディレクトリをクリーンアップします。
- Multi-Factor Authentication Web Server SDK をアンインストールします (該当する場合は、inetpub\wwwroot\MultiFactorAuthWebServiceSdk や MultiFactorAuth ディレクトリに残っているファイルも)。
- 8.0.x より前のバージョンの MFA Server の場合は、Multi-Factor Auth Phone App Web Service の削除が必要になる場合もあります。

### アプリケーション認証をMicrosoft Entra IDに移動する

MFA およびユーザー認証と共にすべてのアプリケーション認証を移行する場合は、オンプレミス インフラストラクチャのかなりの部分を削除して、コストとリスクを減らすことができます。 すべてのアプリケーション認証を移動する場合は、「AD FS を準備する」ステージをスキップして、MFA の移行を簡略化できます。

すべてのアプリケーション認証を移動するプロセスを次の図に示します。

[Image: アプリケーションをMicrosoft Entra多要素認証に移行するプロセス。]

移行前にすべてのアプリケーションを移動できない場合は、開始前にできるだけ多くのアプリケーションを移動します。 アプリケーションを Azure に移行する方法の詳細については、「[Resources for migrating applications to Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migration-resources)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-with-federation"} -->
## フェデレーションを使用して多要素認証Microsoft Entraに移行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-migrate-mfa-server-to-mfa-with-federation
- Summary: オンプレミスの MFA Server からフェデレーションを使用した多要素認証をMicrosoft Entraに移行するためのステップ バイ ステップ ガイダンス

多要素認証 (MFA) ソリューションをMicrosoft Entra IDに移行することは、クラウドへの移行における優れた第一歩です。 今後、ユーザー認証のMicrosoft Entra IDへの移行も検討してください。 詳細については、クラウド認証を使用して多要素認証をMicrosoft Entraに移行するプロセスを参照してください。

フェデレーションMicrosoft Entra多要素認証に移行するには、Microsoft Entra多要素認証プロバイダーが AD FS にインストールされます。 Microsoft Entra IDリライパーティートラストとその他のリライパーティートラストは、移行されたユーザーに対してMicrosoft Entra多要素認証を使用するように構成されています。

以下の図は、移行プロセスを示しています。

[Image: 移行プロセスのフロー チャート。このドキュメントのプロセス領域と見出しは同じ順序です]

### 移行グループを作成する

新しい条件付きアクセス ポリシーを作成するには、それらのポリシーをグループに割り当てる必要があります。 この目的Microsoft Entraセキュリティ グループまたはMicrosoft 365 グループを使用できます。 新しいものを作成または同期することもできます。

ユーザーをMicrosoft Entraの多要素認証に段階的に移行するために、Microsoft Entraのセキュリティ グループも必要です。 これらのグループは、要求規則で使用されます。

セキュリティに使用されるグループを再利用しないでください。 セキュリティ グループを使用して、条件付きアクセス ポリシーで高価値アプリのグループをセキュリティで保護する場合、その目的のみにグループを使用してください。

### AD FS を準備する

#### AD FS サーバー ファームを 2019、FBL 4 にアップグレードする

AD FS 2019 では、アプリケーションなど、証明書利用者に対して追加の認証方法を指定できます。 グループ メンバーシップを使用して、認証プロバイダーを決定します。 追加の認証方法を指定することで、移行中に他の認証をそのまま維持しながら、多要素認証Microsoft Entraに移行できます。 詳細については、「[WID データベースを使用したWindows Server 2016での AD FS へのアップグレード](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/upgrading-to-ad-fs-in-windows-server)を参照してください。 この記事では、ファームを AD FS 2019 にアップグレードし、FBL を 4 にアップグレードする方法について説明します。

#### 多要素認証を呼び出すように要求規則Microsoft Entra構成する

多要素認証Microsoft Entra追加の認証方法になったので、それを使用するユーザーのグループを割り当てることができます。 これを行うには、要求規則を構成します。これには、信頼するパーティの信頼 (relying party trusts) とも呼ばれます。 グループを使用すると、グローバルまたはアプリケーションによって、どの認証プロバイダーが呼び出されるかを制御できます。 たとえば、統合されたセキュリティ情報を登録したユーザーに対してMicrosoft Entra多要素認証を呼び出し、そうでないユーザーに対して MFA Server を呼び出すことができます。

注

要求規則には、オンプレミスのセキュリティ グループが必要です。 要求規則を変更する前に、それらをバックアップします。

##### 規則をバックアップする

新しい要求規則を構成する前に、規則をバックアップします。 これらの規則ルールは、クリーンアップ手順の一部として復元する必要があります。

構成によっては、規則をコピーし、移行用に作成している新しい規則を追加することが必要になる場合もあります。

グローバル規則を表示するには、次のように実行します。

```powershell
Get-AdfsAdditionalAuthenticationRule
```

証明書利用者の信頼を表示するには、次のコマンドを実行し、RPTrustName を証明書利用者の信頼の要求規則の名前に置き換えます。

```powershell
(Get-AdfsRelyingPartyTrust -Name "RPTrustName").AdditionalAuthenticationRules 
```

##### アクセス制御ポリシー

注

グループ メンバーシップに基づいて特定の認証プロバイダーが呼び出されるように、アクセス制御ポリシーを構成することはできません。

アクセス制御ポリシーから追加の認証規則に切り替えるには、MFA Server 認証プロバイダーを使用して、各証明書利用者信頼に対して次のコマンドを実行します。

```powershell
Set-AdfsRelyingPartyTrust -TargetName AppA -AccessControlPolicyName $Null
```

このコマンドは、ロジックを現在のAccess Control ポリシーから追加の認証規則に移動します。

##### グループを設定して SID を検索する

Microsoft Entra の多要素認証を呼び出すには、対象のユーザーを配置する特定のグループが必要です。 そのグループのセキュリティ識別子 (SID) が必要になります。

グループ SID を検索するには、次のコマンドとグループ名を使用します。

`Get-ADGroup "GroupName"`

##### Microsoft Entra の多要素認証を呼び出すために要求規則を設定する

次の PowerShell コマンドレットは、企業ネットワークにない場合に、グループ内のユーザーに対してMicrosoft Entra多要素認証を呼び出します。 "YourGroupSid" を、上記のコマンドレットを実行して検出された SID に置き換えます。

[2019 で追加の認証プロバイダーを選択する方法](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/overview/whats-new-active-directory-federation-services-windows-server)を必ず確認してください。

重要

要求規則をバックアップする

##### グローバル要求規則を設定する

次の PowerShell コマンドレットを実行します。

```powershell
(Get-AdfsRelyingPartyTrust -Name "RPTrustName").AdditionalAuthenticationRules
```

コマンドを実行すると、信頼できるパーティ信頼に関連する現在の追加認証ルールが返されます。 現在の要求規則に次の規則を追加します。

```console
c:[Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "http://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"http://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

次の例では、ユーザーがネットワークの外部から接続するときに、MFA を要求するように現在の要求規則が構成されていることを前提としています。 この例には、追加する必要がある規則が含まれています。

```PowerShell
Set-AdfsAdditionalAuthenticationRule -AdditionalAuthenticationRules 'c:[type == 
"http://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork", value == "false"] => issue(type = 
"http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", value = 
"http://schemas.microsoft.com/claims/multipleauthn" );
 c:[Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "http://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"http://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

##### アプリケーションごとの要求規則を設定する

この例では、特定の証明書利用者信頼 (アプリケーション) の要求規則を変更し、追加する必要がある情報が含まれています。

```PowerShell
Set-AdfsRelyingPartyTrust -TargetName AppA -AdditionalAuthenticationRules 'c:[type == 
"http://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork", value == "false"] => issue(type = 
"http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", value = 
"http://schemas.microsoft.com/claims/multipleauthn" );
c:[Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value == 
"YourGroupSID"] => issue(Type = "http://schemas.microsoft.com/claims/authnmethodsproviders", 
Value = "AzureMfaAuthentication");
not exists([Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", 
Value=="YourGroupSid"]) => issue(Type = 
"http://schemas.microsoft.com/claims/authnmethodsproviders", Value = 
"AzureMfaServerAuthentication");'
```

#### AD FS Microsoft Entra認証プロバイダーとして多要素認証を構成する

AD FS Microsoft Entra多要素認証を構成するには、各 AD FS サーバーを構成する必要があります。 ファームに複数の AD FS サーバーがある場合は、Microsoft Entra PowerShell を使用してリモートで構成できます。

このプロセスの段階的な手順については、「[AD FS サーバーを構成する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-and-azure-mfa)」の記事「[AD FS を使用した認証プロバイダーとしての Microsoft Entra 多要素認証の構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-and-azure-mfa)」を参照してください。

サーバーを構成したら、追加の認証方法として多要素認証Microsoft Entra追加できます。

[Image: [認証方法の編集]画面のスクリーンショットで、Microsoft Entra 多要素認証と Azure 多要素認証サーバーが選択されています。]

### Microsoft Entra IDを準備して移行を実装する

このセクションでは、ユーザーの MFA 設定を移行する前の最後の手順について説明します。

#### federatedIdpMfaBehavior を enforceMfaByFederatedIdp に設定する

フェデレーション ドメインの場合、MFA はMicrosoft Entra 条件付きアクセスまたはオンプレミスのフェデレーション プロバイダーによって適用される場合があります。 各フェデレーション ドメインには、**federatedIdpMfaBehavior** という名前のMicrosoft Graph PowerShell セキュリティ設定があります。 **federatedIdpMfaBehavior** を `enforceMfaByFederatedIdp` に設定して、Microsoft Entra ID がフェデレーション ID プロバイダーによって実行される MFA を受け入れられるようにします。 フェデレーション ID プロバイダーが MFA を実行しなかった場合、Microsoft Entra IDは、MFA を実行する要求をフェデレーション ID プロバイダーにリダイレクトします。 詳細については、[federatedIdpMfaBehavior](https://learn.microsoft.com/ja-jp/graph/api/resources/internaldomainfederation?view=graph-rest-beta&preserve-view=true#federatedidpmfabehavior-values) に関する記事を参照してください。

注

**federatedIdpMfaBehavior** 設定は、**New-MgDomainFederationConfiguration** コマンドレットの [SupportsMfa](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/new-mgdomainfederationconfiguration) プロパティの新しいバージョンです。

**SupportsMfa** プロパティを設定するドメインの場合、これらの規則によって、**federatedIdpMfaBehavior** と **SupportsMfa** の連携方法が決まります。

- **federatedIdpMfaBehavior** と **SupportsMfa** の切り替えはサポートされていません。
- **federatedIdpMfaBehavior** プロパティが設定されると、Microsoft Entra IDは **SupportsMfa** 設定を無視します。
- **federatedIdpMfaBehavior** プロパティが設定されていない場合、Microsoft Entra IDは引き続き **SupportsMfa** 設定を優先します。
- **federatedIdpMfaBehavior** または **SupportsMfa** が設定されていない場合、Microsoft Entra IDは既定で `acceptIfMfaDoneByFederatedIdp` 動作になります。

**Get-MgDomainFederationConfiguration** を使用して、[federatedIdpMfaBehavior](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdomainfederationconfiguration?view=graph-powershell-1.0&preserve-view=true&viewFallbackFrom=graph-powershell-beta) の状態を確認できます。

```powershell
Get-MgDomainFederationConfiguration –DomainID contoso.com
```

**Get-MgDomainFederationConfiguration** を使用して [SupportsMfa](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdomainfederationconfiguration) フラグの状態を確認することもできます。

```powershell
Get-MgDomainFederationConfiguration –DomainName contoso.com
```

次の例では、Graph PowerShell を使用して **federatedIdpMfaBehavior** を `enforceMfaByFederatedIdp` に設定する方法を示します。

##### リクエスト

```http
PATCH https://graph.microsoft.com/beta/domains/contoso.com/federationConfiguration/6601d14b-d113-8f64-fda2-9b5ddda18ecc
Content-Type: application/json
{
  "federatedIdpMfaBehavior": "enforceMfaByFederatedIdp"
}
```

##### [応答]

>
> **注:** ここに示されている応答オブジェクトは、読みやすくするために短縮されている可能性があります。

```http
HTTP/1.1 200 OK
Content-Type: application/json
{
  "@odata.type": "#microsoft.graph.internalDomainFederation",
  "id": "6601d14b-d113-8f64-fda2-9b5ddda18ecc",
   "issuerUri": "http://contoso.com/adfs/services/trust",
   "metadataExchangeUri": "https://sts.contoso.com/adfs/services/trust/mex",
   "signingCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
   "passiveSignInUri": "https://sts.contoso.com/adfs/ls",
   "preferredAuthenticationProtocol": "wsFed",
   "activeSignInUri": "https://sts.contoso.com/adfs/services/trust/2005/usernamemixed",
   "signOutUri": "https://sts.contoso.com/adfs/ls",
   "promptLoginBehavior": "nativeSupport",
   "isSignedAuthenticationRequestRequired": true,
   "nextSigningCertificate": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
   "signingCertificateUpdateStatus": {
        "certificateUpdateResult": "Success",
        "lastRunDateTime": "2021-08-25T07:44:46.2616778Z"
    },
   "federatedIdpMfaBehavior": "enforceMfaByFederatedIdp"
}
```

#### 必要に応じて条件付きアクセス ポリシーを構成する

条件付きアクセスを使用して、ユーザーに MFA をいつ要求するかを決定する場合は、ポリシーを変更する必要はありません。

フェデレーション ドメインで SupportsMfa が false に設定されている場合は、Microsoft Entra ID証明書利用者信頼に関する要求規則を分析し、同じセキュリティ目標をサポートする条件付きアクセス ポリシーを作成します。

AD FS と同じ制御を適用する条件付きアクセス ポリシーを作成した後、Microsoft Entra ID証明書利用者の要求規則のカスタマイズをバックアップおよび削除できます。

詳細については、次のリソースを参照してください。

- [条件付きアクセスのデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/plan-conditional-access)
- [一般的な条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-policy-common)

### Microsoft Entra多要素認証にユーザーを登録する

このセクションでは、ユーザーが統合セキュリティに登録する (MFA とセルフサービス パスワード リセット) 方法と、MFA 設定を移行する方法について説明します。 Microsoft Authenticatorは、パスワードレス モードと同様に使用できます。 また、いずれかの登録方法を使用して MFA の 2 番目の要素として使用することもできます。

#### 統合されたセキュリティ登録に登録する (推奨)

ユーザーに統合されたセキュリティ情報に登録してもらうことをお勧めします。これは、MFA と SSPR の両方に認証方法とデバイスを登録するための単一の場所です。

Microsoftには、統合された登録プロセスを通じてユーザーをガイドするためにユーザーに提供できる通信テンプレートが用意されています。 これには、メール、ポスター、テーブル テント、他のさまざまなアセットのテンプレートなどがあります。 ユーザーは、`https://aka.ms/mysecurityinfo` で各自の情報を登録します。これにより、統合されたセキュリティ登録の画面に移動します。

信頼できるデバイスまたは場所から登録する必要がある[条件付きアクセスを使用して、セキュリティ登録プロセスを保護する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-security-info-registration)ことをお勧めします。 登録状態の追跡については、「Microsoft Entra ID のAuthentication メソッドアクティビティ」を参照してください。

注

信頼されていない場所またはデバイスから、統合されたセキュリティ情報を登録する必要があるユーザーについては、一時アクセス パスを発行したり、代わりにポリシーから一時的に除外したりできます。

#### MFA Server から MFA 設定を移行する

[MFA Server Migration ユーティリティ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-server-migration-utility)を使用して、MFA Server からMicrosoft Entra IDにユーザーの登録済み MFA 設定を同期できます。 電話番号、ハードウェア トークン、デバイス登録 (Microsoft Authenticator設定など) を同期できます。

#### ユーザーを適切なグループに追加する

- 新しい条件付きアクセス ポリシーを作成した場合は、それらのグループに適切なユーザーを追加します。
- 要求規則にオンプレミスのセキュリティ グループを作成した場合は、それらのグループに適切なユーザーを追加します。

セキュリティに使用されるグループを再利用しないことをお勧めします。 セキュリティ グループを使用して、条件付きアクセス ポリシーで高価値アプリのグループをセキュリティで保護する場合、その目的のみにグループを使用してください。

### 監視

Microsoft Entra多要素認証の登録は、[認証方法の使用状況と分析情報のレポート](https://portal.azure.com/)を使用して監視できます。 このレポートは、Microsoft Entra IDにあります。 **[監視]** を選択し、**[使用状況と分析情報]** を選択します。

[使用状況と分析情報] で、**[認証方法]** を選択します。

Microsoft Entra 多要素認証の詳細な登録情報については、「登録」タブを参照してください。「**Azure 多要素認証が可能なユーザー**」というハイパーリンクを選択することで、登録済みユーザーの一覧を詳しく見ることができます。

[Image: MFA へのユーザー登録を示す認証方法アクティビティ画面の画像]

### クリーンアップ手順

Microsoft Entra多要素認証への移行が完了し、MFA サーバーを使用停止にする準備ができたら、次の 3 つの操作を行います。

1. AD FS の要求規則を移行前の構成に戻し、MFA Server 認証プロバイダーを削除します。
2. AD FS の認証プロバイダーとして MFA Server を 削除します。 これにより、すべてのユーザーが多要素認証Microsoft Entra使用できるようになります。これは、有効になっている唯一の追加認証方法になります。
3. MFA Server の使用を停止します。

#### AD FS の要求規則を元に戻し、MFA Server 認証プロバイダーを削除する

「Microsoft Entra の多要素認証を呼び出し、バックアップされた要求規則に戻し、AzureMFAServerAuthentication の要求規則を削除するには、「要求規則を構成する」の手順に従います。」

たとえば、ルールから次を削除します。

```console
c:[Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid", Value ==
"**YourGroupSID**"] => issue(Type = "http://schemas.microsoft.com/claims/authnmethodsproviders",
Value = "AzureMfaAuthentication");
not exists([Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/groupsid",
Value=="YourGroupSid"]) => issue(Type =
"http://schemas.microsoft.com/claims/authnmethodsproviders", Value =
"AzureMfaServerAuthentication");'
```

#### MFA Server を AD FS の認証プロバイダーとして無効にする

この変更により、多要素認証Microsoft Entra認証プロバイダーとしてのみ使用されるようになります。

1. **AD FS 管理コンソール**を開きます。
2. **[サービス]** で、**[認証方法]** を右クリックし、**[多要素認証方法の編集]** を選択します。
3. **Azure Multi-Factor Authentication Server** の横にあるチェック ボックスをオフにします。

#### MFA Server の使用を停止する

エンタープライズ サーバーの使用停止プロセスに従って、環境内の MFA Server を削除します。

MFA Server の使用停止時に考えられる考慮事項は次のとおりです。

- サーバーを削除する前に、MFA Server のログを確認し、ユーザーまたはアプリケーションで MFA Server が使用されていないことを確認します。
- サーバー上のコントロール パネルから Multi-Factor Authentication Server をアンインストールする
- 必要に応じて、最初のバックアップ後に残っているログとデータ ディレクトリをクリーンアップします。
- inetpub\wwwroot\MultiFactorAuthWebServiceSdk ディレクトリや MultiFactorAuth ディレクトリに残っているファイルを含め、必要に応じて多要素認証 Web Server SDK をアンインストールします (該当する場合)。
- 8.0 より前の MFA サーバー バージョンの場合は、多要素認証電話アプリ Web サービスの削除も必要になる場合があります
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-plan-password-scramble-phishing-resistant-passwordless-authentication"} -->
## Microsoft Entra ID からパスワードを削除する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-password-scramble-phishing-resistant-passwordless-authentication
- Summary: Microsoft Entra ID を使用する組織にパスワードレスおよびフィッシングに強い認証を展開するために、パスワードのスクランブリングを使用して Entra からパスワードの使用を削除します。

パスワードは、最も安全性の低い認証方法の 1 つです。 フィッシング、資格情報の詰め込み、ブルート フォース攻撃、ソーシャル エンジニアリングなど、さまざまな脅威に対して脆弱です。 Microsoft Entra ID でのパスワードレス認証の利点を実現するには、テナントのサインイン オプションとしてパスワードが使用できなくなったことを確認する必要があります。

パスワードのスクランブリングにより、ユーザーはパスワードを使用して認証できなくなります。 Windows Hello for Business、FIDO2 セキュリティ キー、Microsoft Authenticator のパスキーなど、より安全なフィッシングに強いパスワードレス資格情報を強制的に使用します。 スクランブリング後のパスワードの既知の参照がないため、悪いアクターの攻撃対象領域が減少します。

この記事では、オンプレミスの Active Directory Domain Services (AD DS) から同期されるハイブリッド ユーザーと Microsoft Entra ID のクラウド専用ユーザーの両方のパスワードを取得する方法について説明します。

### [前提条件]

- Microsoft Entra Connect の同期 [バージョン 2.4.18.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization#password-hash-synchronization-and-smart-card-authentication)

### オンプレミスの AD DS から同期されたハイブリッド ユーザー アカウントのパスワードをスクランブリングする

オンプレミスの AD DS から Microsoft Entra ID に同期されたユーザーを持つ組織は、オンプレミス環境でユーザー パスワードを奪い合う必要があります。これは、オンプレミスが同期されたユーザー アカウントとそのパスワードの権限のソースであるためです。 組織が [クラウド認証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn) を使用し、パスワード ハッシュを Microsoft Entra ID に同期する場合、これらのスクランブルされたパスワードもクラウドに同期されます。 同期プロセスにより、ユーザーはオンプレミスでもクラウドでもパスワードを認識できなくなり、ユーザーの使用を防ぎ、より安全なフィッシングに対するパスワードレス資格情報の使用を促進できます。

### スクリプト化されたランダム値を使用してオンプレミスのユーザー パスワードをスクランブリングする

Active Directory では、ユーザー アカウントからパスワード属性を削除することはできません。 したがって、パスワードの使用を防ぐために、定期的にパスワードを奪い合うことができます。

認証にまだパスワードが必要なレガシ アプリケーションがある場合、ユーザーはセルフサービス パスワード リセット (SSPR) を使用してパスワードを既知の状態に設定し、パスワードが再び奪い合われるまで、これらのアプリに一定期間アクセスできます。

次のスクリプトを使用して、ユーザーが既知の状態にリセットするすべてのパスワードを定期的に取り戻すことができます。

このスクリプトを使用すると、AD DS ドメイン内のユーザーのパスワードをスクランブリングできます。 64 文字のランダムなパスワードが生成され、変数名$samAccountNameで指定されたユーザーに対して設定されます。 スクリプト内の$samAccountName変数を変更して、適切なユーザーをターゲットにする必要があります。 オンプレミスの AD DS で適切なアクセス許可を持つ管理者アカウントの資格情報を使用します。

注意事項

セキュリティで保護された信頼できる環境からのみスクリプトを実行し、スクリプトがログに記録されていないことを確認します。 スクリプトが実行されるホストを、ドメイン コントローラーと同じレベルのセキュリティで特権ホストとして扱います。

```PowerShell
$samAccountName = <sAMAccountName of the user>

Import-Module ActiveDirectory

function Generate-RandomPassword{
    [CmdletBinding()]
    param (
      [int]$Length = 64
    )
  $chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:,.<>/?\|`~"
  $random = New-Object System.Random
  $password = ""
  for ($i = 0; $i -lt $Length; $i++) {
    $index = $random.Next(0, $chars.Length)
    $password += $chars[$index]
  }
  return $password
}

Import-Module ActiveDirectory

$NewPassword = ConvertTo-SecureString -String (Generate-RandomPassword) -AsPlainText -Force

Set-ADAccountPassword -Identity $samAccountName -NewPassword $NewPassword -Reset
```

注

パスワード スクランブリング スクリプトの実行頻度が現在のパスワード有効期間ポリシーよりも低い場合は、パスワードの有効期間をこの頻度より長くするか、パスワードの有効期間を 0 に設定してパスワードの有効期限を無効にすることを検討する必要があります。

### Microsoft Entra ID でクラウド ユーザー アカウントのパスワードをランダム化する

クラウドベースのパスワードレス ユーザーは、パスワードをランダムな値に設定する必要があります。 パスワードをランダム化すると、ユーザーはパスワードを認識して認証に使用できなくなります。 必要に応じて、エンド ユーザーがパスワードを必要とするアプリケーションに遭遇した場合に、パスワードのリセットを許可できます。 スクリプトを定期的に実行して、ユーザーが既知の状態にリセットしたすべてのパスワードをスクランブリングします。

次のサンプル PowerShell スクリプトは、64 文字のランダム なパスワードを生成し、Microsoft Entra ID に対して **$userId** 変数名で指定されたユーザーに設定します。 スクリプトの **$userId** 変数を環境に合わせて変更し、PowerShell セッションで実行します。 Microsoft Entra ID に対する認証を求められたら、パスワードをリセットできるロールを持つアカウントの資格情報を使用します。

```PowerShell
$userId = "<UPN of the user>"

function Generate-RandomPassword{
    [CmdletBinding()]  
    param (  
      [int]$Length = 64  
    )  
  $chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:,.<>/? \|`~"  
  $rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()  
  $bytes = New-Object byte[] $Length  
  $rng.GetBytes($bytes)  
  $password = -join ($bytes | ForEach-Object { $chars[$_ % $chars.Length] })  
  $rng.Dispose()  
  return $password  
}

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
Install-Module Microsoft.Graph -Scope CurrentUser
Import-Module Microsoft.Graph.Users.Actions
Connect-MgGraph -Scopes "UserAuthenticationMethod.ReadWrite.All" -NoWelcome

$passwordParams = @{
 UserId = $userId
 AuthenticationMethodId = "28c10230-6103-485e-b985-444c60001490"
 NewPassword = Generate-RandomPassword
}

Reset-MgUserAuthenticationMethodPassword @passwordParams
```

注意事項

セキュリティで保護された信頼できる環境からのみスクリプトを実行し、スクリプトがログに記録されていないことを確認します。 スクリプトが実行されるホストを、ドメイン コントローラーと同じレベルのセキュリティで特権ホストとして扱います。

### フィッシング対策認証を完全に適用する組織に関するその他の考慮事項

すべてのアプリケーションとシナリオがパスワードなしの資格情報と互換性があるため、組織でパスワードが不要になった場合は、セルフサービスパスワード回復オプションをユーザーに提供する必要がなくなった可能性があります。 ユーザーがクランブリングされたパスワードをオーバーライドし、パスワードに再度アクセスできるようにするツールを無効にすることを検討してください。

- [Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback#clean-up-resources) セルフサービス パスワード リセットなど、セルフサービス パスワード リセット (SSPR) ツールを無効にします。
- [Microsoft Entra からオンプレミスの Active Directory への](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback#clean-up-resources)パスワード ライトバックを無効にします。
- Microsoft Entra パスワード ポリシーを[無期限に設定します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-policy)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-plan-persona-phishing-resistant-passwordless-authentication"} -->
## Microsoft Entra ID での耐フィッシング パスワードレス認証の展開における特定のペルソナに関する考慮事項 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-persona-phishing-resistant-passwordless-authentication
- Summary: Microsoft Entra ID を使用する組織向けにパスワードレスで耐フィッシング認証を展開するためのペルソナ固有のガイダンス。

各ペルソナには、耐フィッシング パスワードレス展開中に共通して発生する固有の課題と考慮事項があります。 対応が必要となるペルソナを特定するときは、展開のプロジェクト計画策定にこれらの考慮事項を組み込む必要があります。 次のセクションでは、各ペルソナに固有のガイダンスを提示します。

### 管理者と高度に規制されたユーザーの展開

管理者と厳しく規制されたユーザーは、組織内で最もセキュリティに敏感なペルソナを表し、フィッシングに強いパスワードレス展開時に特別な考慮事項を必要とします。 通常、これらのユーザーは特権アクセスを操作したり、機密データを処理したり、厳格なコンプライアンス要件を持つ環境で動作したりします。 利便性よりもセキュリティに優先順位を付けますが、デプロイを成功させるには、独自の課題に対処するための慎重な計画が必要です。

#### IT プロ/DevOps ワーカー

IT 担当者と DevOps ワーカーは、特にリモート アクセスと複数のユーザー アカウントに依存しているため、インフォメーション ワーカーとは異なると見なされます。 IT プロについて、耐フィッシング パスワードレスに関して生じる課題の多くは、システムへのリモート アクセスおよび自動化の実行機能に対するニーズの高さが原因となります。

[Image: IT プロ ワーカーの要件の例を示す図。]

特にこのペルソナについては、RDP でのフィッシング耐性のためにサポートされたオプションについて理解してください。

ユーザーコンテキストで実行され、従って現在 MFA を使用していないスクリプトをユーザーがどこで使用しているか必ず理解してください。 サービス プリンシパルとマネージド ID を使用して自動化を実行する適切な方法を IT プロに指導します。 また、IT プロや他の専門家が新しいサービス プリンシパルを要求し、適切なアクセス許可を割り当てられるようにするプロセスも検討する必要があります。

- [Azure リソース用マネージド ID とは](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)
- [Microsoft Entra ID でのサービス プリンシパルのセキュリティ保護](https://learn.microsoft.com/ja-jp/entra/architecture/service-accounts-principal)

##### IT プロ/DevOps ワーカーの展開フロー

IT 担当者/DevOps worker のデプロイ フローのフェーズ 1 から 3 は、通常、ユーザーのプライマリ アカウントに関して前に示したように、標準のデプロイ フローに従う必要があります。 IT プロ/DevOps ワーカーには、多くの場合、さまざまな考慮が必要とされるセカンダリ アカウントがあります。 プライマリ アカウントの環境での必要に応じて、各手順で使用するメソッドを調整します。

[Image: IT プロ/DevOps ワーカーの展開フローを示す図。]

1. フェーズ 1: オンボーディング
    1. 一時アクセス パスの取得に使用される Microsoft Entra Verified ID サービス
2. フェーズ 2: ポータブル認証情報の登録
    1. Microsoft Authenticator アプリのパスキー (推奨)
    2. FIDO2 セキュリティ キー
3. フェーズ 3: ローカル認証情報の登録
    1. Windows Hello for Business
    2. プラットフォーム SSO セキュア エンクレーブ キー

IT 担当者/DevOps ワーカーがセカンダリ アカウントを持っている場合は、それらのアカウントの処理方法が異なる場合があります。 たとえば、セカンダリ アカウントの場合、コンピューティング デバイスで代替の移植可能な認証情報を使用して、ローカルの認証情報を完全に省略することを選択できます。

[Image: IT プロ/DevOps ワーカーの代替展開フローを示す図。]

1. フェーズ 1: オンボーディング
    1. 一時アクセス パスの取得に使用される Microsoft Entra Verified ID サービス (推奨)
    2. IT プロ/DevOps ワーカーにセカンダリ アカウントの TAP を提供する代替プロセス
2. フェーズ 2: ポータブル認証情報の登録
    1. Microsoft Authenticator のパスキー (推奨)
    2. FIDO2 セキュリティ キー
    3. スマート カード
3. フェーズ 3: ローカルの認証情報に代わる移植可能な認証情報の使用

#### 高度規制ワーカー

高度規制ワーカーは、ロックダウンされたデバイスでの作業、ロックダウンされた環境での作業、特別な規制要件に従うことの必要などがあるため、平均的なインフォメーション ワーカーよりも多くの課題を抱えています。

[Image: 高度規制ワーカーの要件の例を示す図。]

高度規制ワーカーは、規制下の環境には PKI とスマート カード インフラストラクチャがすでに大規模に導入されているため、スマート カードを使用することがよくあります。 ただし、スマート カードが望ましく必要とされる場合と、Windows Hello for Business などのよりユーザー フレンドリーなオプションとのバランスを取るべきな場合とを考慮してください。

##### PKI を使用しない、厳しく規制されたワーカーの展開フロー

認定資格証、スマート カード、PKI の使用を想定していない場合、高度規制ワーカーの展開は、インフォメーション ワーカーの展開とよく似たものになります。 詳細については、「インフォメーション ワーカー」を参照してください。

##### PKI を使用した厳しく規制された従業員配備フロー

認定資格証、スマート カード、PKI を使用する予定の場合、高度規制ワーカーの展開フローは、重要な場所においては、インフォメーション ワーカーのセットアップ フローとは通常異なります。 そこでは、一部のユーザーがローカルの認証方法を使用できるかどうかを識別する必要性が高くなります。 同様に、スマート カードなど、インターネット接続なしで動作するポータブルのみの認証情報を必要とするユーザーがそこに存在するかを特定する必要があります。 必要に応じて、展開フローをさらに調整し、環境内で識別されるさまざまなユーザー ペルソナに合わせてカスタマイズできます。 環境での必要に応じて、各手順で使用するメソッドを調整します。

[Image: 高度規制ワーカーの展開フローを示す図。]

1. フェーズ 1: オンボーディング
    1. 一時アクセス パスの取得に使用される Microsoft Entra Verified ID サービス (推奨)
    2. ID 証明プロセスに従う、ユーザーに代わってのスマート カードの登録
2. フェーズ 2: ポータブル認証情報の登録
    1. スマート カード (推奨)
    2. FIDO2 セキュリティ キー
    3. Microsoft Authenticator のパスキー
3. フェーズ 3 (オプション): ローカル認証情報の登録
    1. オプション: Windows Hello for Business
    2. オプション: Windows 用 Microsoft Entra パスキー
    3. オプション: プラットフォーム SSO セキュア エンクレーブ キー

注

ユーザーには少なくとも 2 つの認証情報が登録されていることを常におすすめしています。 これにより、一方の認証情報に何らかの問題が発生した場合でも、バックアップの認証情報が使用できます。 高度に規制された労働者の場合、スマートカードを導入するだけでなく、パスキーまたは Windows Hello for Business を導入することが推奨されます。

### 管理者以外のユーザーの展開

管理者以外のユーザーの展開には、適切な通信とサポートが必要です。 これには通常、特定のアプリを自分の携帯電話にインストールするようユーザーを誘導し、ユーザーがアプリを使用しない場合にはセキュリティ キーを配布し、生体認証に関する懸念に対処し、ユーザーが認証情報の一部または全部の紛失から回復できるようにするプロセスを開発することなどがあります。

#### インフォメーション ワーカー

通常、インフォメーション ワーカーは要件が最もシンプルであり、耐フィッシング パスワードレス展開を最も楽に開始できます。 ただし、これらのユーザーに対して展開するとき頻繁に発生する問題がいくつかあります。 たとえば、次のような場合です。

[Image: インフォメーション ワーカーの要件の例を示す図。]

##### 情報作業者の展開フロー

インフォメーション ワーカーのデプロイ フローの手順 1 から 3 は、通常、次の図に示すように、標準のデプロイ フローに従う必要があります。 環境での必要に応じて、各手順で使用するメソッドを調整します。

[Image: インフォメーション ワーカーの展開フローを示す図。]

1. 入社手続き
    1. 一時アクセス パスの取得に使用される Microsoft Entra Verified ID サービス
2. ポータブル認証情報の登録
    1. 同期されたパスキー (優先)
    2. Microsoft Authenticator のパスキー
    3. FIDO2 セキュリティ キー
3. ローカル資格情報の登録
    1. Windows Hello for Business
    2. Windows での Microsoft Entra パスキー
    3. プラットフォーム SSO セキュア エンクレーブ キー

#### フロントライン ワーカー

フロントライン ワーカーは、認証情報の移植性に関するニーズが高く、小売または製造の状況で持ち運べるデバイスに制限があるため、多くの場合、より複雑な要件を抱えています。 同期されたパスキーは、現場担当者にとって最適なオプションです。 同期されたパスキーを使用できないシナリオでは、セキュリティ キーとスマート カードは他のフィッシング対策オプションです。

[Image: フロントライン ワーカーの要件の例を示す図。]

##### フロントライン ワーカーの展開フロー

現場担当者向けのデプロイ フローの手順 1 から 3 は、通常、移植可能な資格情報を強調する変更されたフローに従う必要があります。 フロントライン ワーカーの多くは常設のコンピューティング デバイスを持たないことが考えられ、Windows または Mac ワークステーション上のローカルな認証情報を必要としません。 代わりに、デバイスからデバイスへと持ち運べる移植可能な認証情報に大幅に依存します。 環境での必要に応じて、各手順で使用するメソッドを調整します。

[Image: フロントライン ワーカーの展開フローを示す図。]

1. フェーズ 1: オンボーディング
    1. FIDO2 セキュリティ キーによる代理登録 (推奨)
    2. 一時アクセス パスの取得に使用される Microsoft Entra Verified ID サービス
2. フェーズ 2: ポータブル認証情報の登録
    1. 同期されたパスキー (優先)
    2. FIDO2 セキュリティ キー
    3. Microsoft Authenticator のパスキー
    4. スマート カード
3. フェーズ 3 (オプション): ローカル認証情報の登録
    1. オプション: Windows Hello for Business
    2. 省略可: Windows での Microsoft Entra パスキー
    3. オプション: プラットフォーム SSO セキュア エンクレーブ キー

### 一般的な考慮事項

生体認証に関する懸念事項に対処するときは、Windows Hello for Business などのテクノロジーによる生体認証の処理方法を理解していることを確認してください。 生体認証データはデバイス上のローカルにのみ格納され、盗まれた場合でも生の生体認証データに変換することはできません。 詳細については、「 [Windows Hello for Business 生体認証データ ストレージ](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/how-it-works#biometric-data-storage)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-plan-prerequisites-phishing-resistant-passwordless-authentication"} -->
## Microsoft Entra ID で耐フィッシング パスワードレス認証の展開を開始する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-prerequisites-phishing-resistant-passwordless-authentication
- Summary: Microsoft Entra ID を使用する組織にパスワードレスで耐フィッシング認証を展開するための前提条件を計画するための詳細なガイダンス。

パスワードは、現代の敵対者にとって主要な攻撃ベクトルであり、ユーザーと管理者にとっての摩擦の原因でもあります。 全体的な[ゼロ トラストセキュリティ戦略](https://www.microsoft.com/security/business/zero-trust)の一環として、Microsoft は、認証ソリューションを[耐フィッシング パスワードレスに移行](https://www.microsoft.com/security/business/solutions/passwordless-authentication)することをおすすめしています。 このガイドは、組織に適した耐フィッシング パスワードレス認証情報の選択、準備、展開を支援します。 このガイドを使用して、耐フィッシング パスワードレスのプロジェクトを計画して実行してください。

多要素認証 (MFA) のような機能は、組織をセキュリティで保護するための優れた方法です。 しかし、ユーザーはパスワードを覚える必要がある上に、追加のセキュリティ層があることに不満を感じることがよくあります。 耐フィッシング パスワードレス認証方法の方がより便利です。 たとえば、Microsoft コンシューマー アカウントの分析では、パスワードを使用したサインインには平均で最大 24 秒かかることが示されていますが、パスキーはほとんどの場合約 8 秒しかかからず、同期されたパスキーには 3 秒しかかからずに済みます。 従来のパスワードと MFA によるサインインと比較したとき、パスキーによるサインインの速さと使いやすさは一層優れています。 パスキー ユーザーは、自分のパスワードを覚えたり、SMS メッセージを待つ必要はありません。

注

このデータは、マイクロソフト コンシューマー アカウントのサインインの解析に基づいています。

耐フィッシング パスワードレス メソッドには、追加のセキュリティも組み込まれています。 ユーザーが所持するもの (物理デバイスまたはセキュリティ キー) と、ユーザーが知っているものやユーザーそのもの (生体認証や PIN) を使用して、自動的に MFA としてカウントされます。 また、従来の MFA とは異なり、耐フィッシング パスワードレス メソッドは、簡単に侵害できないハードウェアでバックアップされた認証情報を使用して、ユーザーに対するフィッシング攻撃を回避します。

Microsoft Entra ID には、耐フィッシング パスワードレス認証のオプションとして次が用意されています。

- パスキー (FIDO2)
    - Windows Hello for Business
    - Windows での Microsoft Entra パスキー
    - macOS プラットフォーム認証情報 (プレビュー)
    - Windows 上の Entra Passkey
    - Microsoft Authenticator アプリのパスキー
    - FIDO2 セキュリティキー
    - 同期されたパスキー (Google パスワード マネージャーや iCloud キーチェーンなどのプロバイダー経由で同期)
- 認定資格証ベースの認証/スマート カード

### 前提条件

Microsoft Entra 耐フィッシング パスワードレス展開プロジェクトを開始する前に、次の前提条件を満たす必要があります。

- ライセンス要件のレビュー
- 権限アクションを実行するために必要なロールのレビュー
- 共同作業が必要な利害関係者チームの特定

#### ライセンス要件

Microsoft Entra での登録とパスワードレス サインインにはライセンスは必要ありませんが、パスワードレス展開に関連付けられている機能の完全なセットについては、少なくとも Microsoft Entra ID P1 ライセンスをおすすめします。 たとえば、Microsoft Entra ID P1 ライセンスは、条件付きアクセスによるパスワードレスサインインの実施や、認証方法の活動記録レポートによる展開の追跡を支援します。 このガイドで言及されている機能の具体的なライセンス要件については、ライセンス要件ガイダンスを参照してください。

#### アプリと Microsoft Entra ID を統合する

Microsoft Entra ID は、サービスとしてのソフトウェア (SaaS) アプリ、基幹業務 (LOB) アプリ、オンプレミス アプリなど、さまざまな種類のアプリケーションと統合されるクラウドベースの ID およびアクセス管理 (IAM) サービスです。 パスワードレスの耐フィッシング認証への投資から最大限のメリットを得るには、アプリケーションを Microsoft Entra ID と統合する必要があります。 Microsoft Entra ID を使用して多くのアプリを統合するほど、耐フィッシング認証方法の使用を実施する条件付きアクセス ポリシーを使用して、より多くの環境を保護できます。 アプリを Microsoft Entra ID と統合する方法の詳細については、「[アプリと Microsoft Entra ID を統合する 5 つの手順](https://learn.microsoft.com/ja-jp/entra/fundamentals/five-steps-to-full-application-integration)」を参照してください。

独自のアプリケーションを開発する場合、パスワードレスの耐フィッシング認証をサポートするには、開発者向けガイダンスに従ってください。 詳細については、「[開発するアプリで FIDO2 キーを使用したパスワードレス認証をサポートする](https://learn.microsoft.com/ja-jp/entra/identity-platform/support-fido2-authentication)」を参照してください。

#### 必要なロール

次の表に、耐フィッシング パスワードレス展開の最小特権ロール要件の一覧を示します。 すべての権限アカウントに対して、耐フィッシング パスワードレス認証を有効にすることをおすすめします。

| Microsoft Entra ロール | 説明 |
| --- | --- |
| [ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator) | 統合された登録エクスペリエンスを実装する |
| [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) | 認証方法を実装および管理する |
| [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) | 認証方法ポリシーを実装および管理する |
| ユーザー | デバイス上で Authenticator アプリを構成するか、ウェブまたは Windows 10/11 でのサインイン用のセキュリティ キー デバイスを登録する |

#### 顧客利害関係者チーム

成功を確実にするためには、適切な利害関係者と連携し、計画とロールアウトを開始する前に彼らがそれぞれの役割を理解していることを確認します。 次の表に、一般的に推奨される利害関係者チームの一覧を示します。

| 利害関係者チーム | 説明 |
| --- | --- |
| ID とアクセスの管理 (IAM) | IAM システムの日常業務の管理 |
| 情報セキュリティアーキテクチャ | 組織の情報セキュリティ プラクティスを計画および設計する |
| 情報セキュリティ運用 | 情報セキュリティ アーキテクチャに関する情報セキュリティ プラクティスを実行および監視する |
| セキュリティ保証とセキュリティ監査 | IT プロセスがセキュリティで保護され、準拠していることを確認するのに役立ちます。 定期的な監査を実施し、リスクを評価し、特定された脆弱性を緩和し、全体的なセキュリティ態勢を強化するためのセキュリティ対策を推奨します。 |
| ヘルプ デスクとサポート | 新しいテクノロジーとポリシーの展開中、または問題が発生したときに、問題に直面するエンド ユーザーを支援します |
| エンド ユーザー コミュニケーション | ユーザー向けのテクノロジロールアウトの促進を支援する準備としてエンド ユーザーへのメッセージを変更する |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-plan-rdp-phishing-resistant-passwordless-authentication"} -->
## Microsoft Entra ID でのフィッシングに強いパスワードレス認証の展開におけるリモート デスクトップ接続に関する考慮事項 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-plan-rdp-phishing-resistant-passwordless-authentication
- Summary: Microsoft Entra ID を使用する組織向けにパスワードレスおよびフィッシング対策認証を展開するためのリモート デスクトップ接続ガイダンス。

フィッシングに強いパスワードレスを展開する組織では、通常、一部のペルソナがリモート デスクトップ テクノロジを使用して生産性、セキュリティ、管理を容易にする必要があります。 2 つの基本的なユース ケースは次のとおりです。

- フィッシング詐欺に強いパスワードレス資格情報を使用して、ローカル クライアントからリモート コンピューターへのリモート デスクトップ接続セッションを初期化して認証する
- 確立されたリモート デスクトップ接続セッション内でのフィッシングに対する耐性のあるパスワードレス資格情報の利用

ユース ケースごとに特定の考慮事項を確認します。

## [パスワードレス リモート デスクトップ接続セッションの開始](#tab/rdp-session-auth)
### リモート デスクトップ接続コンポーネント

Windows リモート デスクトップ プロトコルには、3 つの主要なコンポーネントが含まれています。これらのすべてのコンポーネントは、これらの資格情報を使用してリモート デスクトップ接続セッションを開始するために、フィッシングに強いパスワードレス資格情報を適切にサポートする必要があります。 これらのコンポーネントのいずれかが適切に機能しない場合、または特定のパスワードレス資格情報のサポートがない場合、概要が示されている 1 つまたは両方のシナリオは機能しません。 このガイドでは、パスキー/FIDO2 のサポートと Cert-Based 認証 (CBA) のサポートについて説明します。

[Image: Windows Hello for Business を使用してリモート デスクトップ接続セッションを確立するときのユーザー エクスペリエンスを示す GIF。]

[Image: リモート デスクトップ接続経由で接続するときにフィッシングに対するパスワードレス資格情報がどのように使用されるかを示すスイムレーン図]

次のセクションを順を追って、使用している 3 つのコンポーネントすべてに対して、フィッシングに対する耐性のあるパスワードレスのサポートが必要かどうかを判断します。 評価が必要なシナリオが複数ある場合は、このプロセスを繰り返します。

#### クライアント プラットフォーム

リモート デスクトップ セッションのインスタンス化に使用されるローカル クライアントには、いくつかの一般的に使用されるオペレーティング システムがあります。 一般的に使用されるオプションは次のとおりです。

- Windows 10 以降
- Windows Server
- macOS
- iOS
- Android
- Linux

フィッシングに強いパスワードレスおよびリモート デスクトップ接続のサポートは、パスキー プロトコル (特に [クライアントから認証プロトコル (CTAP)](https://fidoalliance.org/specs/fido-v2.0-ps-20190130/fido-client-to-authenticator-protocol-v2.0-ps-20190130.html) と [WebAuthn](https://fidoalliance.org/fido2-2/fido2-web-authentication-webauthn/)) をサポートしているクライアント プラットフォームによって異なります。 CTAP は、モバイル デバイス上の FIDO2 セキュリティ キーやパスキーなどのローミング認証子とクライアント プラットフォームの間の通信層です。 ほとんどのクライアント プラットフォームではこれらのプロトコルがサポートされていますが、サポートされていない特定のプラットフォームがあります。 特殊な OS を実行している専用シン クライアント デバイスなど、場合によっては、ベンダーに連絡してサポートを確認する必要があります。

[Microsoft Entra 証明書ベースの認証 (CBA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication) では、ユーザーが認証に公開キー 基盤 (PKI) からの証明書を利用できるように、Microsoft Entra ID の構成が必要です。 この記事では、オンプレミスの証明書ベースの認証の実装については説明しません。

| クライアント プラットフォーム | FIDO サポート | Microsoft Entra CBA | 注記 |
| --- | --- | --- | --- |
| Windows 10 以降 | イエス | イエス |  |
| Windows Server | 部分的 | イエス | Windows Server は、クライアント コンピューティング デバイスには推奨されません。Windows Server ジャンプ サーバーは、FIDO ベースのフィッシング対策パスワードレスを妨げる可能性があります。 ジャンプ サーバーを使用する場合は、FIDO ではなく CBA をお勧めします |
| macOS | イエス | イエス | すべての Apple Web フレームワークが FIDO をサポートしているわけではありません |
| iOS | イエス | イエス | すべての Apple Web フレームワークが FIDO をサポートしているわけではありません |
| Android | イエス | イエス |  |
| Linux | 恐らく | イエス | Linux ディストリビューション ベンダーで FIDO サポートを確認する |

#### ターゲット プラットフォーム

ターゲット プラットフォームは、リモート デスクトップ接続セッション自体を確立するために、フィッシングに強いパスワードレス認証がサポートされているかどうかを判断するために重要です。

| ターゲット プラットフォーム | リモート デスクトップ接続セッション初期化 FIDO のサポート | リモート デスクトップ接続セッションの初期化 Microsoft Entra CBA |
| --- | --- | --- |
| Windows 10+ Microsoft Entra 統合済み | イエス | イエス |
| Windows Server は Microsoft Entra に参加済みです。 | はい^1^ | イエス |
| Windows 10+ Microsoft Entra ハイブリッド接続済み | イエス | イエス |
| Windows Server Microsoft Entra ハイブリッド参加済み | はい^1^ | イエス |
| Windows 10+ Microsoft Entra 登録済み | いいえ | いいえ |
| Windows 10 以降のオンプレミス ドメインのみ参加済み | いいえ | いいえ |
| Windows Server オンプレミス ドメインのみ参加済み | いいえ | いいえ |
| Windows 10+ ワークグループ | いいえ | いいえ |
| Azure Arc によって管理されるスタンドアロン/ワークグループ Windows Server^2^ | イエス | イエス |

^1. Windows Server 2022 以降を実行している Microsoft Entra 参加済みサーバーまたはハイブリッド参加済みサーバーにのみ適用されます^^2. Windows Server 2025 以降を実行している Microsoft Entra 参加済みサーバーにのみ適用されます^

#### リモート デスクトップ接続クライアント

リモート デスクトップ接続セッションでフィッシングに対する耐性のある認証をサポートするには、フィッシングに対する認証だけでは、クライアント プラットフォームのサポートは不十分です。 使用するリモート デスクトップ接続クライアントは、これらの資格情報が正常に動作するために必要なコンポーネントもサポートする必要があります。 一般的に使用されるリモート デスクトップ接続クライアントの多くと、サポートされているさまざまなオプションを確認します。

| リモート デスクトップ接続クライアント | リモート デスクトップ接続セッション初期化 FIDO のサポート | リモート デスクトップ接続セッションの初期化 Microsoft Entra CBA |
| --- | --- | --- |
| Windows クライアント用の MSTSC.exe | イエス | イエス |
| Windows Server 2022以降に対応するMSTSC.exe | イエス | イエス |
| MSTSC.exeはWindows Server 2019以前用 | いいえ | いいえ |
| Windows アプリ Windows用 | イエス | イエス |
| macOS 用 Windows アプリ | イエス | イエス |
| iOS 用 Windows アプリ | イエス | イエス |
| Android 用 Windows アプリ | イエス | イエス |
| Windows 365 Web アプリ | いいえ | いいえ |
| サード パーティのリモート デスクトップ接続クライアント | 恐らく | 恐らく |

重要

クライアントデバイスとターゲット デバイスは、Microsoft Entra 参加済み、Microsoft Entra ハイブリッド参加済み、または Microsoft Entra が同じテナントに登録されている必要があります。 テナント間認証は機能しません。異なるテナントに参加している場合、クライアント デバイスはターゲット デバイスに対して認証を行うことができません。

## [セッション内パスワードレス認証](#tab/rdp-auth-in-session)
### リモート デスクトップ接続コンポーネント

Windows リモート デスクトップ プロトコルには、3 つの主要なコンポーネントが含まれています。これらのすべてのコンポーネントは、フィッシングに強いパスワードレス資格情報を適切にサポートし、これらの資格情報のセッション内使用をサポートするためにローカル クライアントへのリダイレクトをサポートする必要があります。 これらのコンポーネントのいずれかが適切に機能しない場合、または特定のパスワードレス資格情報のサポートがない場合、概要が示されている 1 つまたは両方のシナリオは機能しません。 このガイドでは、パスキー/FIDO2 のサポートと Cert-Based 認証 (CBA) のサポートについて説明します。

[Image: Windows Hello for Business を使用してリモート デスクトップ接続セッション内で認証を行うときのユーザー エクスペリエンスを示す GIF。]

[Image: リモート デスクトップ接続セッション内でフィッシングに耐性のあるパスワードレス資格情報がどのように使用されるかを示すスイムレーン図]

次のセクションを順を追って、使用している 3 つのコンポーネントすべてに対して、フィッシングに対する耐性のあるパスワードレス サポートが必要かどうかを判断します。 評価が必要なシナリオが複数ある場合は、このプロセスを繰り返します。

#### クライアント プラットフォーム

リモート デスクトップ セッションのインスタンス化に使用されるローカル クライアントには、いくつかの一般的に使用されるオペレーティング システムがあります。 一般的に使用されるオプションは次のとおりです。

- Windows 10 以降
- Windows Server
- macOS
- iOS
- Android
- Linux

フィッシングに強いパスワードレスおよびリモート デスクトップ接続のサポートは、パスキー プロトコル (特に [クライアントから認証プロトコル (CTAP)](https://fidoalliance.org/specs/fido-v2.0-ps-20190130/fido-client-to-authenticator-protocol-v2.0-ps-20190130.html) と [WebAuthn](https://fidoalliance.org/fido2-2/fido2-web-authentication-webauthn/)) をサポートしているクライアント プラットフォームによって異なります。 CTAP は、モバイル デバイス上の FIDO2 セキュリティ キーやパスキーなどのローミング認証子とクライアント プラットフォームの間の通信層です。 ほとんどのクライアント プラットフォームではこれらのプロトコルがサポートされていますが、サポートされていない特定のプラットフォームがあります。 特殊な OS を実行している専用シン クライアント デバイスなど、場合によっては、ベンダーに連絡してサポートを確認する必要があります。

[Microsoft Entra 証明書ベースの認証 (CBA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication) では、ユーザーが認証に公開キー 基盤 (PKI) からの証明書を利用できるように、Microsoft Entra ID の構成が必要です。 この記事では、オンプレミスの証明書ベースの認証の実装については説明しません。

| クライアント プラットフォーム | FIDO サポート | Microsoft Entra CBA | 注記 |
| --- | --- | --- | --- |
| Windows 10 以降 | イエス | イエス |  |
| Windows Server | 部分的 | イエス | Windows Server は、クライアント コンピューティング デバイスには推奨されません。Windows Server ジャンプ サーバーは、FIDO ベースのフィッシング対策パスワードレスを妨げる可能性があります。 ジャンプ サーバーを使用する場合は、FIDO ではなく CBA をお勧めします |
| macOS | イエス | イエス | すべての Apple Web フレームワークが FIDO をサポートしているわけではありません |
| iOS | イエス | イエス | すべての Apple Web フレームワークが FIDO をサポートしているわけではありません |
| Android | イエス | イエス |  |
| Linux | 恐らく | イエス | Linux ディストリビューション ベンダーで FIDO サポートを確認する |

#### ターゲット プラットフォーム

ターゲット プラットフォームは、セッション内での使用に対してフィッシングに強いパスワードレス認証がサポートされているかどうかを判断するために重要です。

| ターゲット プラットフォーム | In-Session FIDO サポート | セッション中の Microsoft Entra CBA |
| --- | --- | --- |
| Windows 10+ Microsoft Entra 統合済み | イエス | イエス |
| Windows Server は Microsoft Entra に参加済みです。 | はい^1^ | イエス |
| Windows 10+ Microsoft Entra ハイブリッド接続済み | イエス | イエス |
| Windows Server Microsoft Entra ハイブリッド参加済み | はい^1^ | イエス |
| Windows 10+ Microsoft Entra 登録済み | イエス | イエス |
| Windows 10 以降のオンプレミス ドメインに加入した | イエス | イエス |
| Windows Server オンプレミス ドメインのみ参加済み | いいえ | いいえ |
| Windows 10+ ワークグループ | イエス | イエス |
| Azure Arc により管理されている Windows Server^2^ | イエス | イエス |

^1. Windows Server 2022 以降を実行している Microsoft Entra 参加済みサーバーまたはハイブリッド参加済みサーバーにのみ適用されます^^2. Windows Server 2025 以降を実行している Microsoft Entra 参加済みサーバーにのみ適用されます^

#### リモート デスクトップ接続クライアント

リモート デスクトップ接続セッションおよびリモート デスクトップ接続セッション内でフィッシングに対する耐性のある認証をサポートするには、フィッシングに対する認証だけでは、クライアント プラットフォームのサポートは不十分です。 使用するリモート デスクトップ接続クライアントは、これらの資格情報が正常に動作するために必要なコンポーネントもサポートする必要があります。 一般的に使用されるリモート デスクトップ接続クライアントの多くと、サポートされているさまざまなオプションを確認します。

| リモート デスクトップ接続クライアント | In-Session FIDO サポート | セッション中の Microsoft Entra CBA |
| --- | --- | --- |
| Windows クライアント用の MSTSC.exe | イエス | イエス |
| Windows Server 2022以降に対応するMSTSC.exe | イエス | イエス |
| MSTSC.exeはWindows Server 2019以前用 | いいえ | いいえ |
| Windows アプリ Windows用 | イエス | イエス |
| macOS 用 Windows アプリ | いいえ | イエス |
| iOS 用 Windows アプリ | いいえ | イエス |
| Android 用 Windows アプリ | いいえ | イエス |
| Windows 365 Web アプリ | いいえ | いいえ |
| サード パーティのリモート デスクトップ接続クライアント | 恐らく | 恐らく |

---

### シナリオのサポートを評価する

このドキュメントで説明されている 3 つのコンポーネントのいずれかがシナリオをサポートしていない場合、シナリオは機能しません。 評価するには、リモート デスクトップ接続セッション認証とセッション内資格情報の使用に関する各コンポーネントを検討します。 環境内のすべてのシナリオに対してこのプロセスを繰り返して、動作が期待されるシナリオと動作しないシナリオを理解します。

#### 例 1

たとえば、シナリオが "Information Worker が Windows デバイスを使用して Azure Virtual Desktop にアクセスする必要があり、Microsoft Authenticator パスキーを使用してリモート デスクトップ接続セッションを認証し、Microsoft Edge ブラウザーのリモート デスクトップ接続セッション内でパスキーを使用する必要がある" かどうかを評価する方法を次に示します。

| シナリオ | クライアント プラットフォーム | ターゲット プラットフォーム | リモート デスクトップ接続クライアント | サポートされていますか？ |
| --- | --- | --- | --- | --- |
| Auth App Passkey を使用したリモート デスクトップ接続*セッションの初期化* | Windows 11 Microsoft Entra 参加/ハイブリッド参加/スタンドアロン | Azure Virtual Desktop が Microsoft Entra に参加しました | Windows アプリ | はい + はい + はい = **はい** |
| Auth App Passkey を使用したリモート デスクトップ接続 In-Session 認証 | Windows 11 Microsoft Entra 参加/ハイブリッド参加/スタンドアロン | Azure Virtual Desktop が Microsoft Entra に参加しました | Windows アプリ | はい + はい + はい = **はい** |

この例では、リモート デスクトップ接続セッション自体とセッション内アプリの両方で、ユーザーのパスキーを利用できます。 フィッシングに強いパスワードレスは、広く機能する必要があります。

#### 例 2

シナリオが "Information Worker が自分の macOS デバイスを使用して Azure Virtual Desktop にアクセスする必要があり、Microsoft Authenticator パスキーを使用してリモート デスクトップ接続セッションを認証し、リモート デスクトップ接続セッション内でパスキーを使用する必要がある" かどうかを評価する方法を次に示します。

| シナリオ | クライアント プラットフォーム | ターゲット プラットフォーム | リモート デスクトップ接続クライアント | サポートされていますか？ |
| --- | --- | --- | --- | --- |
| Auth App Passkey を使用したリモート デスクトップ接続*セッションの初期化* | macOS 15 | Azure Virtual Desktop が Microsoft Entra に参加しました | Windows アプリ | はい + はい + はい = **はい** |
| Auth App Passkey を使用したリモート デスクトップ接続 In-Session 認証 | macOS 15 | Azure Virtual Desktop が Microsoft Entra に参加しました | Windows アプリ | はい + はい + いいえ = **いいえ** |

この例では、ユーザーはパスキーを使用してリモート デスクトップ接続セッションを確立できますが、macOS 上の Windows アプリではこの機能がまだサポートされていないため、リモート デスクトップ接続セッション内では使用できません。 リモート デスクトップ接続クライアントでパスキーのサポートが向上するのを待つか、CBA を使用した証明書などの別の資格情報に切り替えることができます。

#### 例 3

シナリオが "管理者が Windows デバイスを使用してオンプレミスの Windows Server にアクセスする必要があり、証明書を使用してリモート デスクトップ接続セッションを認証し、リモート デスクトップ接続セッション内で証明書を使用する必要がある" かどうかを評価する方法を次に示します。

| シナリオ | クライアント プラットフォーム | ターゲット プラットフォーム | リモート デスクトップ接続クライアント | サポートされていますか？ |
| --- | --- | --- | --- | --- |
| 証明書を使用したリモート デスクトップ接続*セッションの初期化* | ウィンドウズ11 | Domain-Joined の Windows Server | MSTSC.exe | はい + はい + はい = **はい** |
| 証明書を使用したリモート デスクトップ接続 In-Session 認証 | ウィンドウズ11 | Domain-Joined の Windows Server | MSTSC.exe | はい + はい + はい = **はい** |

この例では、ユーザーは証明書を使用してリモート デスクトップ接続セッションを確立し、リモート デスクトップ接続セッション内で証明書を使用することもできます。 ただし、ドメインに参加している Windows サーバーではパスキーを使用してリモート デスクトップ接続セッションまたはセッション内を設定できないため、このシナリオはパスキーでは機能しません。

#### 例 4

シナリオが "Microsoft Entra ハイブリッドに参加していないオンプレミスのドメイン参加済み Windows Virtual Desktop Infrastructure (VDI) クライアントにアクセスするために、Linux ベースのシン クライアントを使用する必要があり、FIDO2 セキュリティ キーを使用してリモート デスクトップ接続セッションを認証し、リモート デスクトップ接続セッション内で FIDO2 セキュリティ キーを使用する必要がある"かどうかを評価する方法を次に示します。

| シナリオ | クライアント プラットフォーム | ターゲット プラットフォーム | リモート デスクトップ接続クライアント | サポートされていますか？ |
| --- | --- | --- | --- | --- |
| FIDO2 セキュリティ キーを使用したリモート デスクトップ接続*セッションの初期化* | Linux Embedded Distro | ドメイン参加済みの Windows 11 | ベンダー提供のクライアント | Maybe+No+No = **No** |
| FIDO2 セキュリティ キーを使用したリモート デスクトップ接続 In-Session 認証 | Linux Embedded Distro | ドメイン参加済みの Windows 11 | ベンダー提供のクライアント | Maybe+Yes+Maybe = **Maybe** |

この例では、ユーザーがリモート デスクトップ接続に FIDO2 セキュリティ キーをまったく使用できない可能性があります。これは、シン クライアント OS とリモート デスクトップ接続クライアントが必要なすべてのシナリオで FIDO2/passkeys をサポートしていないためです。 シン クライアント ベンダーと協力して、サポートのロードマップを理解してください。 さらに、パスキーをより適切にサポートできるように、Microsoft Entra ハイブリッド参加または Microsoft Entra をターゲット プラットフォームの仮想マシンに参加させることを計画します。

### Windows 11 のパスキーのプライバシーに関する同意をトラブルシューティングする

Windows 11 バージョン 24H2 以降には、ユーザーがパスキーをアプリまたは Web サイトで使用できるかどうかを決定できるプライバシー制御が含まれています。 ユーザーがプライバシーの同意プロンプトを拒否した場合、AVD セッションと RDP セッションではパスキーの登録と認証が機能しない可能性があります。

ユーザーは、AVD および RDP セッションで Microsoft Entra のパスキーを使用またはプロビジョニングできない場合があります。その理由は次のとおりです。

- 誤ってプライバシーの同意プロンプトを拒否し、パスキー アクセスを許可するように求められたら **[いいえ** ] を選択しました。
- 設定アプリをカスタマイズし、パスキーのプライバシー設定へのナビゲーション オプションを非表示にしました。

#### プライバシーに関する同意の問題を解決する

この問題を解決するには、ユーザーにパスキー アクセスを再度有効にするよう指示します。

1. **設定**&gt;**プライバシーとセキュリティ**&gt;**パスキー アクセス**を開きます。
2. パスキー アクセスが必要なアプリまたは Web サイトを見つけて、[許可] を選択 **します**。

設定ページが非表示になっているためにユーザーがパスキーアクセス設定に移動できない場合、管理者は [設定ページの可視性](https://learn.microsoft.com/ja-jp/windows/configuration/settings/page-visibility) を構成して、 **プライバシーとセキュリティ**&gt;**Passkeyアクセス** ページへのアクセスを復元できます。

詳細については、「[Windows でのパスキーのサポート](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-register-entra-passkey-windows"} -->
## WindowsにMicrosoft Entraパスキーを登録する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-entra-passkey-windows
- Summary: フィッシング詐欺に強いサインイン用の FIDO2 パスキー プロバイダーとしてWindows Helloを使用して、WindowsにMicrosoft Entra パスキーを登録する方法について説明します。

この記事では、Windowsに Microsoft Entra パスキーを登録する方法について説明します。 WindowsのMicrosoft Entra パスキーは、ローカル Windows Hello コンテナーに格納されているデバイス バインドパスキーです。 同期されたパスキーとは異なり、Windowsのパスキーはデバイス間で同期されません。各デバイスには個別のパスキー登録が必要です。 このアプローチでは、デバイスの参加や登録をMicrosoft Entraしなくても、Windows Hello生体認証または PIN を使用したフィッシングに強いサインインが可能になります。

Windowsでのパスキー Microsoft Entraの概要とWindows Hello for Businessとの比較については、Windows[でのパスキー Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows)参照してください。

### 前提条件

登録する前に、次の要件を確認してください。

- 管理者がパスキー (FIDO2) を有効にし、WINDOWS HELLO AAGUID を許可するパスキー プロファイルを作成しました。 構成手順については、「[Windows で Microsoft Entra パスキー用のプロファイルを構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows#configure-a-profile-for-microsoft-entra-passkey-on-windows)」を参照してください。
- デバイスは、サポートされているバージョンのWindowsを実行します。
- パスキー プロファイルで構成証明を強制する必要はありません。

サポートされているWindows Helloパスキー AAGUID の一覧については、「[サポートされているWindows Helloパスキー AAGUIDs](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows#supported-windows-hello-passkey-aaguids)」を参照してください。

### Windowsにパスキーを登録する

Windows デバイスにパスキーを登録するには、次の手順に従います。

1. Web ブラウザーを開き、[ [セキュリティ情報](https://mysignins.microsoft.com/security-info)] にサインインします。
2. 多要素認証 (MFA) を使用してサインインします。
3. [ **Add sign-in method**&gt;**Choose a method**&gt;**Passkey**] をタップします。
4. [**次へ**] をタップします。
5. パスキー (FIDO2) を保存する場所を選択します。

    注

    表示されるオプションは、ブラウザーとデバイスのオペレーティング システムによって異なります。 登録プロセスを開始したデバイスがパスキー (FIDO2) をサポートしている場合は、パスキーをそのデバイスに保存するように求められます。 **[別のデバイスを使用する]** または **[その他のオプション]** を選択して、パスキーを保存するための追加の方法を表示します。

    [Image: マイ セキュリティ情報にパスキー (FIDO2) を保存するダイアログのスクリーンショット。]

検証後、Windowsはパスキーを作成し、ローカル Windows Hello コンテナーに格納します。 このパスキーを使用して、Microsoft Entra IDにサインインできるようになりました。

注

同じアカウントのWindows Hello for Business資格情報が既に存在する場合、パスキーの登録が失敗する可能性があります。 詳細については、[Windows 上の Microsoft Entra パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows#faq)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-register-passkey"} -->
## 同期されたパスキー (FIDO2) を登録する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey
- Summary: フィッシング詐欺に強いサインイン用のブラウザーを使用して、同期されたパスキー (FIDO2) を認証方法として Windows、iOS、または Android に登録する方法について説明します。

この記事では、ユーザーが Passkey **フローを** 使用して同期されたパスキー (FIDO2) を登録する方法について説明します。 同期されたパスキーは、パスキー プロバイダー (iCloud キーチェーンや Google パスワード マネージャーなど) に格納され、ユーザーのデバイス間で同期されます。 同期されたパスキーの概要については、「[Microsoft Entra IDの同期されたパスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-synced-passkeys)」を参照してください。

メモ

ユーザーに代わってパスキー (FIDO2) を提供しようとしていますか？ 弊社の [API](https://aka.ms/passkeyprovision) を使用してください。

### 前提条件

同期されたパスキーを保存するには、モバイル デバイスでパスワード マネージャーを構成する必要があります。

- iOSデバイスで、同期済みのパスキーを管理するには、**Set Up Codes In**を**Passwords**に設定する必要があります。 **設定**&gt;**一般**&gt;**自動入力とパスワード**を開きます。 **コードの設定方法**で、**パスワード**を選択します。
- Android デバイスの**設定**&gt;**セキュリティとプライバシー**&gt;**その他のセキュリティ設定**&gt;**パスワード、パスキー、オートフィル**を開いて、プロバイダを選択します。

### パスキーを登録する

デバイスにパスキーを登録するには、次の手順に従います。

1. Web ブラウザーを開き、[ [セキュリティ情報](https://mysignins.microsoft.com/security-info)] にサインインします。
2. 多要素認証 (MFA) を使用してサインインします。
3. **[+ サインイン方法の追加]** をタップします。

    [Image: [サインイン方法の追加] オプションが表示されている iOS の [セキュリティ情報] ページのスクリーンショット。]
4. [ **パスキー**] をタップします。

    [Image: [Passkey](https://learn.microsoft.com/ja-jp/entra/identity/authentication/パスキー) オプションが表示されている iOS の [Add a sign-in method](サインイン 方法の追加) ページのスクリーンショット。]
5. [**次へ**] をタップします。

    [Image: [次へ] オプションが表示されている iOS の [顔、指紋、または PIN でサインインする] ページのスクリーンショット。]
6. iOS では、[ **次へ**] をタップします。

    [Image: [次へ] オプションが表示されている iOS の [パスキーの設定] ページのスクリーンショット。]

    Android では、[ **続行**] をタップします。

    メモ

    Android でパスキー プロバイダーを有効にする手順は、デバイスの作成とモデルによって異なる場合があります。 デバイス設定で Passkey を検索するか、デバイスの製造元に問い合わせてください。 デバイスで Android 14 を実行していて、パスキー プロバイダーとして Authenticator を有効にできない場合は、Android 15 にアップグレードすることをお勧めします。

    [Image: [アカウント名と続行] オプションが表示されている Android の [パスキーの作成] ページのスクリーンショット。]
7. パスキーに名前を付け、[ **次へ**] をタップします。

    [Image: パスキー名フィールドと [次へ] オプションを示す [パスキーに名前を付ける] ページのスクリーンショット。]
8. パスキーが作成されたら、[ **完了]** をタップします。

    [Image: [完了] オプションを示す [Passkey created](https://learn.microsoft.com/ja-jp/entra/identity/authentication/パスキー作成) ページのスクリーンショット。]
9. パスキーは [セキュリティ情報](https://mysignins.microsoft.com/security-info)で確認できます。

    [Image: 登録済みのパスキーを示す [セキュリティ情報] ページのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-register-passkey-authenticator"} -->
## Android と iOS デバイスの Authenticator にパスキーを登録する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-authenticator
- Summary: Android および iOS の Microsoft Authenticator でパスキーを登録する方法について説明します。 アプリにサインインするか、セキュリティ情報を使用するか、デバイス間で登録します。

この記事では、iOS または Android デバイスのMicrosoft Authenticatorにパスキーを登録する方法について説明します。

## [iOS](#tab/iOS)
Authenticator アプリに直接サインインするか、 [セキュリティ情報](https://aka.ms/mysecurityinfo)を使用するか、モバイル デバイス ブラウザーからサインインするか、ラップトップなどの別のデバイスを使用してクロスデバイス登録を使用して登録できます。 モバイル デバイスで iOS バージョン 17 以降を実行する必要があります。

- Authenticator (iOS) の使用
- セキュリティ情報の使用 (iOS)
- WebAuthn フローの使用 (iOS)

#### Authenticator (iOS) の使用

Authenticator にサインインしてアプリにパスキーを作成し、Microsoft ネイティブ アプリ全体でシームレスなシングル サインオンを取得できます。 **このフローは、Authenticator でパスキーを設定するための推奨される方法です。** Authenticator にサインインしている、または、既にアカウントをお持ちの場合でも、以下の手順を完了してアプリにパスキーを追加する必要があります。

1. App Store から Authenticator をダウンロードし、プライバシー画面に従って操作します。
2. iOS デバイスの Authenticator にアカウントを追加します。

デバイスに Authenticator を初めてインストールした場合は、**[デジタル ライフを保護する]** 画面で **[職場または学校アカウントの追加]** をタップします。

[Image: iOS デバイスの Authenticator に表示される最初の画面を示すスクリーンショット。]

デバイスに Authenticator をインストールしたが、アカウントを追加していない場合は、[アカウント追加] または [] ボタンをタップし、職場または学校アカウント を選択します。 次に、**[サインイン]** をタップします。

[Image: iOS デバイスの Authenticator を使用して登録する方法を示すスクリーンショット。]

Authenticator にアカウントを既に追加している場合は、そのアカウントをタップし、**[パスキーの作成]** をタップします。

[Image: iOS デバイスの Authenticator でパスキーを作成する方法を示すスクリーンショット。]
3. 多要素認証 (MFA) を完了します。
4. 必要に応じて、**[設定]** をタップし、画面ロックを設定します。

    [Image: Android デバイス用 Authenticator でパスキーの画面ロックを設定する方法を示すスクリーンショット。]
5. **[設定]** をタップして、Authenticator をパスキー プロバイダーとして有効にします。

    [Image: iOS デバイスの Authenticator を使用して画面の指示に従う [設定] を開く画面を示すスクリーンショット。]
6. iOS 18 デバイスで、[**設定]**&gt;**[全般]**&gt;**[パスワードの自動入力] &**に移動します。 iOS 17デバイスで、**設定**&gt;**パスワード**&gt;**パスワードオプション**に移動します。

    両方のオペレーティング システムで、オートフィル パスワードとパスキーがオンになっていることを確認します。 **[オートフィル元]** で **Authenticator** が選択されていることを確認します。

    [Image: iOS デバイスの Authenticator のターンオン パスキー サポート オプションを示すスクリーンショット。]
7. Authenticator に戻ったら、[完了]タップして、Authenticator をパスキー プロバイダーとして追加したことを確認します。 この後、アカウントのサインイン方法として追加された**パスキー**を確認できます。 もう一度 **[完了]** をタップして完了します。

    [Image: Android デバイスの Authenticator に追加されたアカウントを示すスクリーンショット。]

    Authenticator により、職場または学校のアカウント ポリシーに従って、サインイン用のパスキー、パスワードレス、MFA を設定します。 アカウントをタップすると、新しいパスキーなどの情報が表示されます。

#### セキュリティ情報の使用 (iOS)

1. Authenticator と同じ iOS デバイス、またはラップトップなどの別のデバイスを使用して、Web ブラウザーを開き、MFA を使用して[\[セキュリティ情報\]](https://mysignins.microsoft.com/security-info) にサインインします。
2. [**セキュリティ情報]**で、[**+ サインイン方法の追加]** をタップし、Microsoft Authenticatorで [**パスキー]**を選択します。

    [Image: サインイン方法として Authenticator で passkey を選択する方法を示すスクリーンショット。]
3. 多要素認証を使用してサインインするように求められた場合は、[次へ] を選択します。
4. 必要に応じて、Authenticator を iOS デバイスにダウンロードします。 Microsoft Authenticator選択し、QR コードをスキャンして iOS App Store から Authenticator をインストールできます。 Authenticator をダウンロードしたら、**[次へ]** をタップします。

    [Image: Authenticator をダウンロードするオプションをユーザーに提供しているスクリーンショット。]
5. Authenticator アプリを開き、そこでパスキーを作成するように求められます。 Authenticator を開き、必要に応じてプライバシー画面に従って操作します。

    [Image: Authenticator でパスキーのセットアップを完了するために使用されるウィザードを示すスクリーンショット。]
6. iOS デバイスの Authenticator にアカウントを追加します。

デバイスに Authenticator を初めてインストールした場合は、**[デジタル ライフを保護する]** 画面で **[職場または学校アカウントの追加]** をタップします。

[Image: iOS デバイスの Authenticator に表示される最初の画面を示すスクリーンショット。]

以前にデバイスに Authenticator をインストールしたが、アカウントを追加しなかった場合は、[アカウント の追加] または [] ボタン タップし、職場または学校アカウント選択します。 次に、**[サインイン]** をタップします。

[Image: iOS デバイスの Authenticator を使用して登録する方法を示すスクリーンショット。]

Authenticator にアカウントを既に追加している場合は、そのアカウントをタップし、**[パスキーの作成]** をタップします。

[Image: iOS デバイスの Authenticator でパスキーを作成する方法を示すスクリーンショット。]
7. 多要素認証 (MFA) を完了します。
8. 必要に応じて、**[設定]** をタップし、画面ロックを設定します。

    [Image: Android デバイス用 Authenticator でパスキーの画面ロックを設定する方法を示すスクリーンショット。]
9. **[設定]** をタップして、Authenticator をパスキー プロバイダーとして有効にします。
10. iOS 18 デバイスで、[**設定]**&gt;**[全般]**&gt;**[パスワードの自動入力] &**に移動します。 iOS 17デバイスで、**設定**&gt;**パスワード**&gt;**パスワードオプション**に移動します。

    両方のオペレーティング システムで、オートフィル パスワードとパスキーがオンになっていることを確認します。 **[オートフィル元]** で **Authenticator** が選択されていることを確認します。

    [Image: iOS デバイスの Authenticator のターンオン パスキー サポート オプションを示すスクリーンショット。]
11. Authenticator に戻ったら、[完了]タップして、Authenticator をパスキー プロバイダーとして追加したことを確認します。 この後、アカウントのサインイン方法として追加された**パスキー**を確認できます。 もう一度 **[完了]** をタップして完了します。

    [Image: Android デバイスの Authenticator に追加されたアカウントを示すスクリーンショット。]

    Authenticator により、職場または学校のアカウント ポリシーに従って、サインイン用のパスキー、パスワードレス、MFA を設定します。
12. Authenticator でパスキーのセットアップを完了した後、ブラウザーに戻り、[次へ]選択します。

    [Image: Authenticator でパスキーのセットアップを完了するためにウィザードに戻る方法を示すスクリーンショット。]
13. ウィザードは、パスキーが Authenticator で作成されたことを確認します。

    [Image: Authenticator でパスキーを検証するウィザードを示すスクリーンショット。]
14. パスキーが作成されたら、**[完了]** を選択します。

    [Image: パスキーが作成されたことを確認するスクリーンショット。]
15. **セキュリティ情報**で、追加された新しいパスキーを確認できます。

    [Image: 他のデバイスのセキュリティ情報に関する新しいパスキー サインイン方法を示すスクリーンショット。]

#### WebAuthn フローの使用 (iOS)

Authenticator にサインインしてパスキーを登録できない場合は、WebAuthnセキュリティ情報から直接登録できます。

注記

管理者が構成証明を有効にしている場合、この方法で Authenticator にパスキーを登録することはできません。

別のデバイスで **セキュリティ情報** にサインインする場合は、両方のデバイスがインターネットにアクセスでき、Bluetooth有効になっていることを確認します。

組織でBluetoothの使用が制限されている場合は、 [passkey 対応 FIDO2 認証子と排他的にペアリングするBluetoothを許可](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments) して、クロスデバイス パスキーのサインインと登録を許可できます。

組織では、デバイス間の登録と認証を有効にするために、次の表のエンドポイントへの接続を許可する必要があります。 デバイスは、インターセプトなしでこれらの URL にアクセスできるようにする必要があります。 ネットワーク プロキシ、インターセプト、その他のエンタープライズ システムから除外する必要があります。

| Platform | URL |
| --- | --- |
| Android | `cable.ua5v.com` |
| iOS | `cable.auth.com``app-site-association.cdn-apple.com``app-site-association.networking.apple` |

1. **[セキュリティ情報]** で Authenticator にパスキーを追加する際、**[問題が発生した場合]** をタップします。

    [Image: 問題が発生した場合に別の方法で登録する方法を示すスクリーンショット。]
2. 次に、**[別の方法でパスキーを作成]** をタップします。

    [Image: パスキーを別の方法で登録する方法を示すスクリーンショット。]
3. iPhone または iPad選択し、残りのフローを実行してデバイスにパスキーを登録します。

    [Image: 問題が発生した場合に iOS で別の方法を選択する方法を示すスクリーンショット。]

ユーザーが元の手順に戻し、サインインを使用して Authenticator にパスキーを登録する場合:

1. **[セキュリティ情報]** で Authenticator にパスキーを追加する際、**[問題が発生した場合]** をタップします。
2. 次に、Authenticator にサインインして **[別の方法でパスキーを作成]** をタップします。
3. フローの残りの部分を実行して、デバイスにパスキーを登録します。

注記

macOS の Chrome ブラウザーにパスキーを登録する場合は、メッセージが表示されたら、`login.microsoft.com` がセキュリティ キーまたはデバイスにアクセスできるようにします。

#### Authenticator for iOS でパスキーを削除する

Authenticator からパスキーを削除するには、アカウント名をタップし、[**設定]**&gt;**[パスキーの削除]**をタップします。 また、[セキュリティ情報](https://mysignins.microsoft.com/security-info)からパスキーを削除する必要があります。

#### iOS でのパスキー登録のトラブルシューティング

パスキーを登録しようとすると、認証アプリにローカルに格納されますが、認証サーバーには登録されない場合があります。 たとえば、パスキー プロバイダーが許可されていないか、接続がタイムアウトする可能性があります。パスキーを登録しようとして、パスキーが既に存在するというエラーが表示された場合は、Authenticator でローカルに作成されたパスキー を削除 、登録を再試行します。

## [Android](#tab/Android)
Authenticator アプリに直接サインインするか、 [セキュリティ情報](https://aka.ms/mysecurityinfo)を使用するか、モバイル デバイス ブラウザーからサインインするか、ラップトップなどの別のデバイスを使用してクロスデバイス登録を使用して登録できます。 モバイル デバイスで Android バージョン 14 以降を実行する必要があります。

- Authenticator の使用 (Android)
- セキュリティ情報の使用 (Android)
- WebAuthn フローを使用する (Android)

#### Authenticator の使用 (Android)

Authenticator にサインインしてアプリにパスキーを作成し、Microsoft ネイティブ アプリ全体でシームレスなシングル サインオンを取得できます。 **このフローは、Authenticator でパスキーを設定するための推奨される方法です。** Authenticator にサインインしている、または、既にアカウントをお持ちの場合でも、以下の手順を完了してアプリにパスキーを追加する必要があります。

1. Google Play から Authenticator をダウンロードし、それを開き、プライバシー画面に従って操作します。
2. Android デバイスの Authenticator にアカウントを追加します。

デバイスに Authenticator を初めてインストールした場合は、**[デジタル ライフを保護する]** 画面で **[職場または学校アカウントの追加]** をタップします。

[Image: Android デバイスの Authenticator に表示される最初の画面を示すスクリーンショット。]

以前にデバイスに Authenticator をインストールしたが、アカウントを追加しなかった場合は、[アカウント の追加] または [] ボタン タップし、職場または学校アカウント選択します。 次に、**[サインイン]** をタップします。

[Image: Android デバイスの Authenticator を使用して登録する方法を示すスクリーンショット。]

Authenticator にアカウントを既に追加している場合は、そのアカウントをタップし、**[パスキーの作成]** をタップします。

[Image: Android デバイスの Authenticator でパスキーを作成する方法を示すスクリーンショット。]
3. 多要素認証 (MFA) を完了します。
4. 必要に応じて、**[設定]** をタップし、画面ロックを設定します。

    [Image: Android デバイス用 Authenticator でパスキーの画面ロックを設定する方法を示すスクリーンショット。]
5. **[設定]** をタップして、Authenticator をパスキー プロバイダーとして有効にします。

    注記

    Android でパスキー プロバイダーを有効にする手順は、デバイスの作成とモデルによって異なる場合があります。 デバイス設定で **Passkey** を検索するか、デバイスの製造元に問い合わせてください。 デバイスで Android 14 を実行していて、パスキー プロバイダーとして Authenticator を有効にできない場合は、Android 15 にアップグレードすることをお勧めします。

    [Image: Android デバイスの Authenticator を使用して[設定] を開き、画面の指示に従っていることを示すスクリーンショット。]

    1. **[パスワードとアカウント]** を開きます。

        [Image: Android デバイスの Authenticator を使用してパスワードとパスワード オプションを選択するスクリーンショット。]
    2. [**その他のプロバイダー**] セクションで、[**Authenticator**] が選択されていることを確認します。

        [Image: Android デバイスで Authenticator を使用してプロバイダーとして Authenticator を有効にすることを示すスクリーンショット。]
6. Authenticator に戻ったら、[完了]タップして、Authenticator をパスキー プロバイダーとして追加したことを確認します。 この後、アカウントのサインイン方法として追加された**パスキー**を確認できます。 もう一度 **[完了]** をタップして完了します。

    [Image: Android デバイスの Authenticator に追加されたアカウントを示すスクリーンショット。]

    Authenticator により、職場または学校のアカウント ポリシーに従って、サインイン用のパスキー、パスワードレス、MFA を設定します。 アカウントをタップすると、新しいパスキーなどの情報が表示されます。

#### セキュリティ情報の使用 (Android)

1. Authenticator と同じ Android デバイスで、またはラップトップなどの別のデバイスを使用して、Web ブラウザーを開き、MFA を使用して [Security info](https://mysignins.microsoft.com/security-info)にサインインします。
2. [**セキュリティ情報]**で、[**+ サインイン方法の追加]** をタップし、Microsoft Authenticatorで [**パスキー]**を選択します。

    [Image: サインイン方法として Authenticator でパスキーを選択する方法を示すスクリーンショット。]
3. メッセージが表示された場合は、次  をタップし、MFA でサインインします。
4. 必要に応じて、Authenticator を Android デバイスにダウンロードします。 Microsoft Authenticator選択し、QR コードをスキャンして Google Play から Authenticator をインストールできます。 Android デバイスに Authenticator をダウンロードしたら、[次 ] を選択します。

    [Image: Authenticator をダウンロードするオプションをユーザーに提供しているスクリーンショット。]
5. Authenticator アプリを開き、そこでパスキーを作成するように求められます。

    [Image: Authenticator でパスキーのセットアップを完了するウィザードを示すスクリーンショット。]
6. Authenticator を開き、必要に応じてプライバシー画面を表示します。

    - デバイスに Authenticator を初めてインストールした場合は、**[デジタル ライフを保護する]** 画面で **[職場または学校アカウントの追加]** をタップします。

        [Image: Android デバイスの Authenticator に表示される最初の画面を示すスクリーンショット。]
    - 以前にデバイスに Authenticator をインストールしたが、アカウントを追加しなかった場合は、[アカウント の追加] または [] ボタン タップし、職場または学校アカウント選択します。 次に、**[サインイン]** をタップします。

        [Image: Android デバイスの Authenticator を使用して登録する方法を示すスクリーンショット。]
    - Authenticator にアカウントを既に追加している場合は、そのアカウントをタップし、**[パスキーの作成]** をタップします。

        [Image: Android デバイスの Authenticator でパスキーを作成する方法を示すスクリーンショット。]
7. 多要素認証 (MFA) を完了します。
8. 必要に応じて、**[設定]** をタップし、画面ロックを設定します。

    [Image: Android デバイス用 Authenticator でパスキーのロック画面を設定する方法を示すスクリーンショット。]
9. **[設定]** をタップして、Authenticator をパスキー プロバイダーとして有効にします。

    注記

    Android でパスキー プロバイダーを有効にする手順は、デバイスの作成とモデルによって異なる場合があります。 デバイス設定で **Passkey** を検索するか、デバイスの製造元に問い合わせてください。 デバイスで Android 14 を実行していて、パスキー プロバイダーとして Authenticator を有効にできない場合は、Android 15 にアップグレードすることをお勧めします。

    [Image: Android デバイスの Authenticator を使用して[設定] を開き、画面の指示に従っていることを示すスクリーンショット。]

    1. **[パスワードとアカウント]** を開きます。

        [Image: Android デバイスの Authenticator を使用してパスワードとパスワード オプションを選択するスクリーンショット。]
    2. [**その他のプロバイダー**] セクションで、[**Authenticator**] が選択されていることを確認します。

        [Image: Android デバイスで Authenticator を使用してプロバイダーとして Authenticator を有効にすることを示すスクリーンショット。]
10. Authenticator に戻ったら、[完了]タップして、Authenticator をパスキー プロバイダーとして追加したことを確認します。 この後、アカウントのサインイン方法として追加された**パスキー**を確認できます。 もう一度 **[完了]** をタップして完了します。

    [Image: Android デバイスの Authenticator に追加されたアカウントを示すスクリーンショット。]

    Authenticator により、職場または学校のアカウント ポリシーに従って、サインイン用のパスキー、パスワードレス、MFA を設定します。
11. Authenticator でパスキーのセットアップを完了したら、**セキュリティ情報** が開いているブラウザーに戻ります。 [**次へ**] を選択します。 [Image: Android 上の Authenticator でパスキーのセットアップを完了するウィザードを示すスクリーンショット。]
12. ウィザードは、パスキーが Authenticator で作成されたことを確認します。
13. パスキーが作成されたら、**[完了]** を選択します。

    [Image: パスキーが Android で作成されたことを確認するスクリーンショット。]
14. **セキュリティ情報**で、新しいパスキーが追加されたことを確認できます。

    [Image: 他のデバイスの [セキュリティ情報] の Android サインイン 方法の新しいパスキーを示すスクリーンショット。]

#### WebAuthn フローを利用する（Android）

Authenticator にサインインしてパスキーを登録できない場合は、WebAuthnセキュリティ情報から直接登録できます。

注記

管理者が構成証明を有効にしている場合、この方法で Authenticator にパスキーを登録することはできません。

別のデバイスで **セキュリティ情報** にサインインする場合は、Bluetoothとインターネット接続が必要です。 組織では、次の 2 つのエンドポイントへの接続を許可する必要があります。

- `cable.ua5v.com`
- `cable.auth.com`

組織でBluetoothの使用が制限されている場合は、パスキー対応のFIDO2認証子と排他的にBluetoothペアリングを許可することにより、パスキーのクロスデバイス登録を可能にできます。 詳細については、「[Bluetooth 制限された環境でのパスキー](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments)」を参照してください。

1. **[セキュリティ情報]** で Authenticator にパスキーを追加する際、**[問題が発生した場合]** をタップします。

    [Image: 問題が発生した場合に別の方法で登録する方法を示すスクリーンショット。]
2. 次に、**[別の方法でパスキーを作成]** をタップします。

    [Image: パスキーを別の方法で登録する方法を示すスクリーンショット。]
3. **[Android]** を選び、フローの残りの部分を実行して、デバイスにパスキーを登録します。

    [Image: 問題が発生した場合に Android で別の方法を選択する方法を示すスクリーンショット。]

ユーザーが元の手順に戻し、サインインを使用して Authenticator にパスキーを登録する場合:

1. **[セキュリティ情報]** で Authenticator にパスキーを追加する際、**[問題が発生した場合]** をタップします。
2. 次に、Authenticator にサインインして **[別の方法でパスキーを作成]** をタップします。
3. フローの残りの部分を実行して、デバイスにパスキーを登録します。

注記

macOS の Chrome ブラウザーにパスキーを登録する場合は、メッセージが表示されたら、`login.microsoft.com` がセキュリティ キーまたはデバイスにアクセスできるようにします。

### Authenticator for Android でパスキーを削除する

Authenticator からパスキーを削除するには、アカウント名をタップし、**[設定]** をタップしてから、**[パスキーの削除]** をタップします。

ほとんどの場合、パスキーは[セキュリティ情報](https://mysignins.microsoft.com/security-info)からも削除されます。 そうでない場合は、**セキュリティ情報** に移動し、**[削除]** を選択して削除します。

### Android でのパスキー登録のトラブルシューティング

パスキーを登録しようとすると、認証アプリにローカルに格納されますが、認証サーバーには登録されない場合があります。 たとえば、パスキー プロバイダーが許可されていない場合や、接続がタイムアウトになる場合があります。パスキーを登録しようとして、パスキーが既に存在するというエラーが表示された場合は、Authenticator でローカルに作成されたパスキー を削除 、登録を再試行します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-register-passkey-with-security-key"} -->
## パスキーを FIDO2 セキュリティ キーに登録する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-with-security-key
- Summary: Microsoft Entra IDで FIDO2 セキュリティ キーにパスキーを登録する方法について説明します。 セキュリティ情報またはメッセージに従って行うサインイン フローを使用してください。

FIDO2 セキュリティ キーは、物理認証システムに格納されているデバイス バインドパスキーです。 秘密キーがセキュリティ キーから離れることはなく、リモート フィッシング攻撃に対する強力な保護が提供されます。 セキュリティ キーは、高度に規制された業界または特権を持つユーザーに推奨されます。

この記事では、FIDO2 セキュリティ キーを使用して、パスキーを認証方法として登録する方法について説明します。 登録後、 [セキュリティ キーを使用してサインイン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-security-key-sign-in)できます。

### 初回登録

パスキーを初めて登録するには、Web ブラウザーで [セキュリティ情報](https://mysignins.microsoft.com/security-info) を開いて登録を完了します。

1. Web ブラウザーを開き、[ [セキュリティ情報](https://mysignins.microsoft.com/security-info)] にサインインします。
2. 多要素認証 (MFA) を使用してサインインします。
3. [ **Add sign-in method**&gt;**Choose a method**&gt;**Passkey**] をタップします。
4. [**次へ**] をタップします。
5. パスキー (FIDO2) を保存する場所を選択します。

    注

    表示されるオプションは、ブラウザーとデバイスのオペレーティング システムによって異なります。 登録プロセスを開始したデバイスがパスキー (FIDO2) をサポートしている場合は、パスキーをそのデバイスに保存するように求められます。 **[別のデバイスを使用する]** または **[その他のオプション]** を選択して、パスキーを保存するための追加の方法を表示します。
6. (省略可能)以前にモバイル デバイスでパスキー (FIDO2) を設定し、サインインを高速化するためにそのデバイスを記憶するオプションを選択した場合、デバイス名が選択可能なオプションとして表示されることがあります。 この場合は、次の手順を実行します。

    1. **セキュリティ キー**の選択。
    2. プロンプトに従ってセキュリティ キーを接続し、PIN または生体認証方法を指定します。
    3. これらの手順を完了すると、[ **マイ セキュリティ情報** ] 画面にリダイレクトされます。この画面では、新しいサインイン方法の既定の名前を変更できます。
    4. **[完了]** を選択して、新しいメソッドの登録を完了します。

### プロンプトされた登録

組織でパスキー (FIDO2) を登録する必要がある場合は、サインイン後にメッセージが表示されます。

1. パスキー (FIDO2) を追加するプロンプトが表示されたら、[ **次へ**] をタップします。
2. `login.microsoftonline.com`に向けられます。
3. パスキー (FIDO2) を保存する場所を選択します。

    注

    表示されるオプションは、ブラウザーとデバイスのオペレーティング システムによって異なります。 登録プロセスを開始したデバイスがパスキー (FIDO2) をサポートしている場合は、パスキー (FIDO2) をそのデバイスに保存するように求められます。 **[別のデバイスを使用する]** または **[その他のオプション]** を選択して、パスキーを保存するための追加の方法を表示します。
4. (省略可能)以前にモバイル デバイスでパスキー (FIDO2) を設定し、サインインを高速化するためにそのデバイスを記憶するオプションを選択した場合、デバイス名が選択可能なオプションとして表示されることがあります。 この場合は、次の手順を実行します。

    1. **セキュリティ キー**の選択。
    2. プロンプトに従ってセキュリティ キーを接続し、PIN または生体認証方法を指定します。
    3. これらの手順を完了すると、[ **マイ セキュリティ情報** ] 画面にリダイレクトされます。この画面では、新しいサインイン方法の既定の名前を変更できます。
    4. **[完了]** を選択して、新しいメソッドの登録を完了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-security-key-sign-in"} -->
## FIDO2 セキュリティ キーを使用してサインインする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-security-key-sign-in
- Summary: FIDO2 セキュリティ キーを使用してMicrosoft Entra IDにサインインする方法について説明します。 Web アプリ、Windows、オンプレミスのリソースにサインインします。

FIDO2 セキュリティ キーは、物理認証システムに格納されているデバイス バインドパスキーです。 秘密キーがセキュリティ キーから離れることはなく、リモート フィッシング攻撃に対する強力な保護が提供されます。 セキュリティ キーはさまざまなフォーム ファクター (USB、NFC、Bluetooth) で提供され、高度に規制された業界や特権を持つユーザーに推奨されます。

ネイティブ アプリ、Web ブラウザー、オペレーティング システム間でのパスキー (FIDO2) 認証の可用性の詳細については、「[Microsoft Entra IDを使用した FIDO2 認証のサポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility)」を参照してください。

### セキュリティ キーを使用してサインインする

1. ブラウザーを開き、アクセスしようとしているリソース ( [Office](https://www.office.com) など) に移動します。
2. ユーザー名を入力し、[ **次へ** ] を選択してサインインできます。 最後にパスキーを使用してサインインした場合は、パスキーを使用してサインインするように自動的に求められます。

    [Image: ユーザー名と [次へ] ボタンを含む [サインイン] ページを示すスクリーンショット。]

    または、 **サインイン オプション**&gt;**Face、フィンガープリント、PIN、またはセキュリティ キー** を選択して、ユーザー名なしでサインインします。

    [Image: [サインイン オプション] ボタンと[Face]、[指紋]、[PIN]、[セキュリティ キー] オプションを示すスクリーンショット。]
3. **[セキュリティ キー]** を選択します。

    [Image: [セキュリティ キーを含むパスキーの選択] ダイアログ を示すスクリーンショット。]
4. デバイスでセキュリティ ウィンドウが開きます。 FIDO2 セキュリティ キーが USB キーの場合は挿入し、NFC キーの場合はリーダーの近くに配置します。
5. ID を確認するには、オペレーティング システムまたはブラウザーのダイアログでメッセージが表示されたら、指紋をスキャンするか、PIN を入力します。
6. 職場または学校アカウントでサインインしている。

### 既知の問題

#### 孤立したパスキー

孤立したパスキーとは、セキュリティ キーにパスキーが残っているにもかかわらず、Microsoft Entra ID に登録されなくなった状態を指します。 これは通常、パスキーがユーザーのセキュリティ情報から削除されたか、ポリシーの変更によって削除されたが、ローカル資格情報がクリーンアップされなかった場合に発生します。

孤立したパスキーによってサインインがブロックされている場合:

1. セキュリティ キーの管理ツールを使用して、セキュリティ キーから孤立したパスキーを削除します。
2. クリーンアップ後に新しいパスキーを再登録します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-sign-in-entra-passkey-windows"} -->
## Windowsで Microsoft Entra パスキーを使用してサインインする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-entra-passkey-windows
- Summary: フィッシング詐欺に強い認証用の FIDO2 パスキー プロバイダーとしてWindows Helloを使用して、Windowsで Microsoft Entra パスキーを使用してサインインする方法について説明します。

この記事では、WindowsでMicrosoft Entraパスキーを使用してMicrosoft Entra IDにサインインする方法について説明します。 WindowsのMicrosoft Entra パスキーは、ローカル Windows Hello コンテナーに格納されているデバイス バインドパスキーです。 Windowsでのパスキー Microsoft Entraの概要とWindows Hello for Businessとの比較については、Windows[でのパスキー Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-entra-passkeys-on-windows)参照してください。

### Windowsでパスキーを使用してサインインする

Windowsでパスキーを使用してサインインするには、次の手順に従います。

1. ブラウザーを開き、アクセスしようとしているリソース ( [Office](https://www.office.com) など) に移動します。
2. ユーザー名を入力してサインインできます。 最後にパスキーを使用してサインインした場合は、パスキーを使用してサインインするように自動的に求められます。 それ以外の場合は、[ **その他のサインイン方法**] を選択し、[ **Face]、[指紋]、[PIN]、[セキュリティ キー**] の順に選択します。

    **サインイン オプションを選択すると、ユーザー名を入力せずにサインインできます。** **[サインイン] オプション**を選択した場合は、[**Face]、[指紋]、[PIN]、または [セキュリティ キー] を選択します**。 それ以外の場合、次のステップに進んでください。
3. デバイスがWindows セキュリティダイアログを開きます。 Windows Hello (指紋、顔認識、または PIN) を使用して、ID を確認します。

確認後、Microsoft Entra IDにサインインします。
<!-- /MSL-PAGE -->
