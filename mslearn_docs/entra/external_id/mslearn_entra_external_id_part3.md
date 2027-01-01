# Microsoft Learn — Microsoft Entra / External ID・Verified ID (part 3)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 66

---

<!-- MSL-PAGE {"url":"entra/external-id/invitation-email-elements"} -->
## B2B 招待について - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/invitation-email-elements
- Summary: アプリの認証とアクセスが必要なビジネス パートナーや外部ゲスト ユーザーに送信できる B2B Collaboration 招待メールについて説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

招待メールは、Microsoft Entra B2B コラボレーション ユーザーとしてパートナーを歓迎するための鍵となります。 [必須ではありませんが](https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience#redemption-process-through-a-direct-link)、これらのメールは、受信者が招待を受け入れるかどうかを決定するのに役立つ重要な情報を提供します。 後でリソースにすばやくアクセスするためのリンクが含まれています。

[Image: B2B 招待メールのスクリーンショット。]

### 電子メールの説明

メールのいくつかの要素を確認して、その機能の使用方法を理解しましょう。 これらの要素は、一部の電子メール クライアントでは若干異なる場合があります。

#### サブジェクト

電子メールの件名行は、次のパターンに従います。`username``primary domain`との共同作業を依頼しました。 たとえば、Megan Bowen が Contoso というドメインから招待した場合、件名は "Megan Bowen が Contoso との共同作業に招待しました" です。

#### 差出人アドレス

From アドレスは、次のパターンに従います。 `primary domain``<invites@<primary domain>.onmicrosoft.com>`に代わって Microsoft の招待。 たとえば、Megan Bowen が Contoso から招待した場合、From アドレスは "Contoso invites@Contoso.onmicrosoft.com に代わって Microsoft の招待" になります。

2025 年 12 月より前は、招待は Microsoft Invitations invites@microsoftから送信されます。

注意

[中国の 21Vianet](https://learn.microsoft.com/ja-jp/azure/china/) が運営する Azure サービスでは、送信者のアドレスは `<primary domain>.partner.onmschina.cn` になります。[政府機関向け Microsoft Entra ID](https://learn.microsoft.com/ja-jp/azure/azure-government/) の場合、送信者アドレスは `<primary domain>.onmicrosoft.us` です。

#### 返信

電子メールの返信先は招待元の電子メール アドレス (使用可能な場合) に設定されるので、電子メールに返信すると、招待元に送信されます。

#### フィッシングの警告

メールは、予想される招待のみを受け入れるようにユーザーに通知する、簡単なフィッシング詐欺の警告から始まります。 招待を期待するように、パートナーに事前に通知することをお勧めします。

[Image: メール内のフィッシングの警告のスクリーンショット。]

#### 招待元の情報と招待メッセージ

このメールには、招待を送信する組織に関連付けられている名前とプライマリ ドメインが含まれています。 この情報は、招待された人が、招待を受け入れるかどうかを情報に基づいて決定するのに役立ちます。 招待者は、[ディレクトリ、グループ、またはアプリ](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)への招待の一部として、または[招待 API を使用する](https://learn.microsoft.com/ja-jp/entra/external-id/customize-invitation-api)ときに、メッセージを含めることができます。 メッセージは、メールのメイン セクションで強調表示されています。 招待元の名前とプロファイルの画像 (使用可能な場合) が含まれます。 メッセージ自体はテキスト領域であるため、セキュリティ上の理由から、HTML タグは処理されません。

[Image: メール内の招待メッセージのスクリーンショット。]

#### 招待ボタンまたはリンクとリダイレクト URL に同意する

メールの次のセクションでは、招待を受け入れた後に招待者がリダイレクトされる場所と、続行するためのボタンまたはリンクが表示されます。 将来、招待された人はいつでもこのリンクを使用してリソースに直接戻ることができます。

[Image: 電子メールの [承諾] ボタンとリダイレクト URL のスクリーンショット。]

#### フッター セクション

フッターには、招待に関する追加の詳細が表示されます。 組織が[プライバシー ステートメントを構成している](https://learn.microsoft.com/ja-jp/entra/fundamentals/properties-area)場合は、ステートメントへのリンクがここに表示されます。 それ以外の場合は、組織のプライバシー ステートメントが利用できないことを示すメモが表示されます。

[Image: メールのフッター セクションを示すスクリーンショット。]

### 言語が決定される方法

次の設定により、招待メールでゲスト ユーザーに表示される言語が決まります。 設定は優先順位の順に一覧表示されます。 設定を構成しない場合は、一覧の次の設定によって言語が決まります。

- **Create invitation API** の [invitedUserMessageInfo](https://learn.microsoft.com/ja-jp/graph/api/resources/invitedusermessageinfo) オブジェクトの [messageLanguage](https://learn.microsoft.com/ja-jp/graph/api/invitation-post) プロパティ
- ゲストの**ユーザー オブジェクト**で指定されている [preferredLanguage](https://learn.microsoft.com/ja-jp/graph/api/resources/user) プロパティ
- ゲスト ユーザーのホーム テナントのプロパティに設定された **通知言語** (Microsoft Entra テナントのみ)
- リソース テナントのプロパティで設定されている**通知言語**

これらの設定を構成しない場合、言語は既定で英語 (米国) になります。

### カスタム ドメインの電子メール要件

招待メールが (既定の MOERA ドメインではなく) 組織のカスタム ドメインから送信される場合、配信を成功させるには、次の要件を満たす必要があります。

#### メールが有効なテナント

テナントは、Exchange Online (EXO) ライセンスを使用してメールが有効になっている必要があります。 これを行わないと、カスタム ドメインから招待メールを送信できません。

#### MOERA (Microsoft オンライン 電子メール ルーティング アドレス) ドメインを回避する

MOERA ドメイン (`.onmicrosoft.com`) は、次の理由から招待メールを送信しないことを **強くお勧めします** 。

- MOERAドメインには[スロットリング制限](https://techcommunity.microsoft.com/blog/exchange/limiting-onmicrosoft-domain-usage-for-sending-emails/4292065)が適用されます。
- MOERA ドメインから送信されたメールは、スパムとしてフィルター処理される可能性が高くなります。

これらの問題を回避するには、 [検証済みのカスタム ドメインをテナントの既定のドメインとして設定します](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/add-domain)。

#### DNS 構成 (SPF、DKIM、DMARC)

組織が送信メールをルーティングする方法に基づいて、電子メール認証レコードを DNS で構成する必要があります。 Microsoft Entra IDだけでカスタム ドメインを所有して確認するだけでは不十分です。DNS レコードも配置する必要があります。

- **送信メールは Exchange Online を直接経由します** — Microsoft 365 の設定に基づいて SPF、DKIM、DMARC を構成します。

    - [DNS レコードを追加してドメインに接続する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-started/add-domain)
    - [SPF、DKIM、DMARC を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)
- **サード パーティのゲートウェイ** (Proofpoint や Mimecast など) 経由の送信メール ルート — Microsoft 365ではなく、サード パーティのプロバイダーの要件に基づいて SPF、DKIM、DMARC を構成します。 SPF レコードはプロバイダーの送信 IP を承認する必要があり、DKIM 署名はプロバイダーのインフラストラクチャによって処理されます。

Important

組織が Exchange Online から送信メールを直接送信しない場合は、Microsoft 365 の SPF/DKIM レコードを DNS に **追加しないで** ください。 代わりに、送信メールを処理するサード パーティのサービスに DNS 認証レコードを配置します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/invite-internal-users"} -->
## 内部ユーザーを B2B コラボレーションに招待する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/invite-internal-users
- Summary: パートナー、ディストリビューター、サプライヤー、ベンダー、その他のゲストの内部ユーザー アカウントがある場合は、独自の外部資格情報を使用してサインインするように招待することで、B2B コラボレーションMicrosoft Entraに移行できます。 PowerShell または Microsoft Graph 招待 API を使用します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra B2B コラボレーションを利用できるようになる前に、組織はディストリビューター、サプライヤー、ベンダー、その他のゲスト ユーザーと、内部資格情報を設定することで共同作業を行うことができました。 このような内部ゲスト ユーザーがいる場合、代わりに B2B コラボレーションを使用するように招待することができます。 これらの B2B ゲスト ユーザーは、自分の ID と資格情報を使用してサインインできるため、パスワードのメンテナンスやアカウントのライフサイクル管理が不要になります。

既存の内部アカウントに招待を送信すると、そのユーザーのオブジェクト ID、ユーザー プリンシパル名 (UPN)、グループ メンバーシップ、アプリの割り当てを保持できます。 ユーザーを手動で削除して再招待したり、リソースを再割り当てしたりする必要はありません。 ユーザーを招待するには、招待 API を使用して、内部ユーザー オブジェクトとゲスト ユーザーのメール アドレスの両方を招待と共に渡します。 ユーザーが招待に同意すると、B2B サービスによって既存の内部ユーザー オブジェクトが B2B ユーザーに変更されます。 今後、ユーザーは B2B 資格情報を使用してクラウド リソース サービスにサインインする必要があります。

### 考慮事項

- **オンプレミス リソースへのアクセス**: ユーザーが B2B コラボレーションに招待された後も、内部資格情報を使用してオンプレミスのリソースにアクセスできます。 内部アカウントのパスワードをリセットまたは変更することで、これを防ぐことができます。 例外は、電子メール ワンタイム パスコード認証です。ユーザーの認証方法がワンタイム パスコードに変更された場合、そのユーザーは内部資格情報を使用できなくなります。
- **課金**: この機能ではユーザーの UserType は変更されないため、ユーザーの課金モデルが [外部 ID の月間アクティブ ユーザー (MAU) の価格](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing)に自動的に切り替わることはありません。 ユーザーの MAU の価格をアクティブにするには、ユーザーの UserType を `guest` に変更します。 また、MAU 課金をアクティブ化するには、Microsoft Entra テナントを Azure サブスクリプションにリンクする必要があることにも注意してください。
- **Teams**: ユーザーが外部資格情報を使用して Teams にアクセスすると、最初は Teams のテナント選択ツールにテナントが表示されません。 ユーザーは、テナント コンテキストを含む URL (例: `https://teams.microsoft.com/?tenantId=<TenantId>`) を使用して Teams にアクセスできます。 その後は、Teams テナント ピッカーでテナントを使用できるようになります。
- **オンプレミスの同期されたユーザー**: オンプレミスとクラウドの間で同期されるユーザー アカウントの場合、B2B コラボレーションの使用を招待された後も、オンプレミスディレクトリは権限のソースのままです。 アカウントの無効化や削除を含む、オンプレミスのアカウントに対して行ったすべての変更は、クラウド アカウントに同期されます。 そのため、ユーザーがオンプレミス アカウントを削除することで、クラウド アカウントを保持したままオンプレミス アカウントにサインインできないようにすることはできません。 その代わりに、オンプレミスのアカウントのパスワードをランダムな GUID またはその他の不明な値に設定することができます。

注

Microsoft Entra Connect Sync には、onPremisesUserPrincipalName 属性をユーザー オブジェクトに書き込む既定の規則があります。 この属性が存在すると、ユーザーが外部資格情報を使用してサインインできなくなる可能性があるため、この属性を使用するユーザー オブジェクトの内部から外部への変換をブロックします。 Microsoft Entra Connect を使用していて、内部ユーザーを B2B コラボレーションに招待できるようにする場合は、onPremisesUserPrincipalName 属性がユーザー オブジェクトに書き込まれないように、既定のルール>

### B2B コラボレーションに内部ユーザーを招待する方法

Microsoft Entra admin center、PowerShell、または招待 API を使用して、B2B 招待を内部ユーザーに送信できます。 注意事項:

- ユーザーを招待する前に、内部ユーザー オブジェクトの `User.Mail` プロパティ (Microsoft Entra admin centerのユーザーの **Email** プロパティ) が、B2B コラボレーションに使用する外部メール アドレスに設定されていることを確認します。 内部ユーザーに既存のメールボックスがある場合、このプロパティを外部メール アドレスに変更することはできません。 [Exchange admin center](https://learn.microsoft.com/ja-jp/exchange/exchange-admin-center)で属性を更新する必要があります。
- ユーザーを招待すると、招待が電子メールでユーザーに送信されます。 PowerShell または招待 API を使用している場合は、`SendInvitationMessage` を`False` に設定することで、この電子メールを抑制できます。 その後、別の方法でユーザーに通知できます。 [招待 API の詳細を確認](https://learn.microsoft.com/ja-jp/entra/external-id/customize-invitation-api)します。
- ユーザーが招待を引き換える場合、使用しているアカウントは`User.Mail`プロパティのドメインと一致する必要があります。 そうしないと、Teams などの一部のサービスがユーザーを認証できなくなります。

### Microsoft Entra admin centerを使用して B2B 招待を送信する

1. 少なくとも[外部 ID プロバイダー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#external-identity-provider-administrator)として[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. 一覧でユーザーを見つけるか、検索ボックスを使用します。 次に、ユーザーを選択します。
4. [ **概要** ] タブの [ **個人用フィード**] で、[ **外部ユーザーに変換**] を選択します。

    B2B コラボレーション カードに [外部ユーザーに変換] アクションが表示されたMicrosoft Entra admin centerの [ユーザー プロファイルの概要] タブのスクリーンショット <>

    注

    カードに 「この B2B ユーザーの招待を再送信するか、引き換えの状態をリセットする」と表示されている場合、ユーザーは既に B2B コラボレーションに外部資格情報を使用するように招待されています。
5. 外部メール アドレスを追加し、[ **送信**] を選択します。

    [Image: 招待を送信する前に外部メール アドレスが入力されている [外部ユーザーに変換] ウィンドウのスクリーンショット。]

    注

    このオプションが使用できない場合は、ユーザーの **電子メール** プロパティが、B2B コラボレーションに使用する必要がある外部メール アドレスに設定されていることを確認します。
6. 確認メッセージが表示され、招待が電子メールでユーザーに送信されます。 その後、ユーザーは外部の資格情報を使用して招待を利用することができます。

### PowerShell を使用して B2B の招待を送信する

[最新のMicrosoft Graph PowerShell モジュール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)が必要です。 次のコマンドを使って、最新のモジュールに更新し、B2B コラボレーションに内部ユーザーを招待します。

```powershell
Update-Module Microsoft.Graph
Connect-MgGraph -Scopes "User.Invite.All","User.ReadWrite.All"
$msGraphUser = Get-MgUser -UserId '00aa00aa-bb11-cc22-dd33-44ee44ee44ee' 
New-MgInvitation -InvitedUserEmailAddress John@contoso.com -SendInvitationMessage:$true -InviteRedirectUrl "https://myapps.microsoft.com" -InvitedUser $msGraphUser
```

### 招待 API を使用して B2B の招待を送信する

次のサンプルは、招待 API を呼び出して、内部ユーザーを B2B ユーザーとして招待する方法を示しています。

```json
POST https://graph.microsoft.com/v1.0/invitations
Authorization: Bearer eyJ0eX...
Content-Type: application/json
{
    "invitedUserEmailAddress": "<<external email>>",
    "sendInvitationMessage": true,
    "invitedUserMessageInfo": {
        "messageLanguage": "en-US",
        "ccRecipients": [
            {
                "emailAddress": {
                    "name": null,
                    "address": "<<optional additional notification email>>"
                }
            }
        ],
        "customizedMessageBody": "<<custom message>>"
    },
    "inviteRedirectUrl": "https://myapps.microsoft.com?tenantId=<tenant-id>",
    "invitedUser": {
        "id": "<<ID for the user you want to convert>>"
    }
}
```

API への応答は、新しいゲストユーザーをディレクトリに招待したときと同じ応答になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/leave-the-organization"} -->
## 組織を脱退する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/leave-the-organization
- Summary: B2B Collaboration ユーザーとして、アプリへのゲスト ユーザー アクセスが不要になった場合に組織を脱退する方法について説明します。 管理者の場合は、外部ユーザーの脱退を許可する方法をご覧ください。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra B2B Collaboration または B2B 直接接続ユーザーは、アプリへのアクセスが不要になったらいつでも組織から退出できます。 組織を離れると、関連付けも終了します。

### 開始する前に

通常、管理者に連絡することなく独自の判断で組織を脱退することができます。 ただし、場合によっては、このオプションを使用できないため、外部組織のアカウントを削除できるテナント管理者に問い合わせる必要があります。

この記事には、組織を離れるユーザーと、外部ユーザーの休暇設定を管理する管理者向けのガイダンスが含まれています。

組織を管理および脱退する方法に関する情報を探しているユーザーの場合は、 [マイ アカウント ポータルの「職場または学校アカウントの組織を管理](https://support.microsoft.com/account-billing/manage-organizations-for-a-work-or-school-account-in-the-my-account-portal-a9b65a70-fec5-4a1a-8e00-09f99ebdea17)する」を参照してください。

### 自分が所属している組織を識別する

1. 所属している組織を表示するには、まず **[マイ アカウント]** ページを開きます。 組織によって作成された職場または学校アカウント、もしくは Xbox、Hotmail、Outlook.com などの個人用アカウントのいずれかがあります。

    - 職場または学校アカウントを使用している場合は、 https://myaccount.microsoft.com にアクセスしてサインインします。
    - 個人用アカウントまたはメールのワンタイム パスコードを使用する場合は、テナント名またはテナント ID を含むマイ アカウントの URL を使用する必要があります。 次に例を示します。

        `https://myaccount.microsoft.com?tenantId=contoso.onmicrosoft.com`

        または

        `https://myaccount.microsoft.com?tenantId=aaaabbbb-0000-cccc-1111-dddd2222eeee`

        この URL はプライベート ブラウザー セッションで開くことが必要な場合があります。
2. 左側のナビゲーション ウィンドウから **[組織]** を選択するか、 **[組織]** ブロックから **[組織の管理]** リンクを選択します。
3. **[組織]** ページが表示され、所属する組織を表示および管理できます。

    [Image: 所属する組織の一覧を示すスクリーンショット。]

    - **ホーム組織**: ホーム組織が一覧の最初に表示されます。 この組織は、ご自身の職場または学校のアカウントを所有しています。 個人のアカウントは組織の管理者によって管理されているため、ホーム組織からの脱退は許可されていません。 **[脱退]** へのリンクがないことがわかります。 ホーム組織の割り当てがない場合は、ご自身に関連付けられている組織の一覧を持つ**組織**という見出しだけが表示されます。
    - **共同作業を行う他の組織 (Other organizations you collaborate with)**: 職場または学校のアカウントを使用すると、以前にサインインしたことのある他の組織も表示されます。 これらの組織からの脱退は、いつでも決定できます。

### 組織を脱退する方法

ユーザーが外部組織から自分を削除することが、所属する組織によって許可されている場合は、次の手順に従って組織を脱退できます。

1. **[組織]** ページを開きます。 (上記の「自分が所属している組織を識別する」の手順に従います)。
2. **[共同作業を行う他の組織]** (またはホーム組織がない場合は **[組織]**) の下で、脱退する組織を見つけ、**[脱退]** を選択します。

    [Image: ユーザー インターフェイスに組織を脱退するオプションが示されたスクリーンショット。]
3. 確認を求められたら、**[脱退]** を選択します。
4. 組織に対して **[脱退]** を選択しても次のメッセージが表示される場合は、組織の管理者またはプライバシー連絡先に連絡し、組織から自分を削除するように依頼する必要があります。

    [Image: 組織から脱退するためにアクセス許可が必要な場合のメッセージを示すスクリーンショット。]

### 組織から脱退できない理由

**[ホーム組織]** セクションには、組織を**脱退**するリンクがありません。 ホーム組織からアカウントを削除できるのは管理者だけです。

**[共同作業を行う他の組織]** の下に一覧表示されている外部組織では、次の場合など、自分で脱退できない場合があります。

- あなたが脱退したい組織は、自分で脱退することができません。
- アカウントが無効になっている

こうした場合、**[脱退]** を選択できますが、組織の管理者またはプライバシー連絡先に問い合わせて、ユーザーの削除を依頼する必要があるというメッセージが表示されます。

### 管理者向けの詳細情報

管理者は、**[外部ユーザーの脱退設定]** を使用して、外部ユーザーが組織から自分を削除できるかどうかを制御できます。 外部ユーザーが自分を組織から削除できないようにした場合、外部ユーザーは管理者またはプライバシー連絡先に連絡して削除してもらう必要があります。

重要

**外部ユーザーの脱退設定**は、Microsoft Entra テナントに[プライバシー情報を追加した](https://learn.microsoft.com/ja-jp/entra/fundamentals/properties-area)場合にのみ構成できます。 それ以外の場合、この設定は使用できなくなります。 外部ユーザーがポリシーを確認し、必要に応じてプライバシー連絡先にメールを送信できるように、プライバシー情報を追加することをお勧めします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[外部 ID プロバイダー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#external-identity-provider-administrator)としてサインインします。
2. **Entra ID**&gt;**外部 ID**&gt;**外部コラボレーション設定**に移動します。
3. **[外部ユーザーの脱退]** で、外部ユーザーが組織を脱退することを許可するかどうかを選択します。

    - **はい**: ユーザーは、管理者またはプライバシー連絡先からの承認なしに、組織を脱退することが可能です。
    - **いいえ**: ユーザーは自分で組織を離れることはできません。 管理者またはプライバシー連絡先に連絡して組織からの削除を依頼するようにガイドするメッセージが表示されます。

    [Image: ポータルの外部ユーザーの脱退設定を示すスクリーンショット。]

#### アカウントの削除

B2B コラボレーション ユーザーが組織を脱退すると、そのユーザーのアカウントはディレクトリ内で "論理的に削除" されます。 既定では、ユーザー オブジェクトは Microsoft Entra ID の **[削除済みのユーザー]** 領域に移動しますが、30 日の間は完全には削除されません。 この論理的削除により、ユーザーが、アカウントが完全に削除される前にアカウントの復元を要求した場合に、管理者はそのアカウント (グループおよびアクセス許可を含む) を復元させることができます。

必要であれば、テナント管理者は以下の手順を使用して論理削除期間中にいつでもアカウントを完全に削除できます。 このアクションは取り消すことはできません。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[外部 ID プロバイダー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#external-identity-provider-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動する
3. **[削除されたユーザー]** を選択します。
4. [削除されたユーザー] の横のチェック ボックスを選択して、**[完全に削除]** を選択します。

完全削除は管理者が開始することができます。または、論理的な削除期間の終わりに行われます。 完全削除は、データの削除に追加で最大 30 日かかる場合があります。

B2B 直接接続ユーザーの場合、ユーザーが確認メッセージで **[脱退]** を選ぶとすぐにデータの削除が開始され、完了するまでに最大 30 日かかることがあります。

### お困りですか?

コンテンツで取り上げられない追加のサポートが必要な場合、いくつかの選択肢があります。 Microsoft コミュニティで[ヘルプやサポートの受け方がわかります](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support)。あるいは、Microsoft に直接、サポート リクエストを送信してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/microsoft-account"} -->
## Microsoft アカウントの使用 - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/microsoft-account
- Summary: 外部のビジネス パートナーとゲスト ユーザーが Microsoft アカウント (MSA) を使用して、B2B Collaboration を行うためにアプリにサインインできるようにします。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

B2B ゲスト ユーザーは、追加の構成を行わなくても、B2B コラボレーションに自分の個人用 Microsoft アカウントを使用できます。 ゲスト ユーザーは、自分の個人用 Microsoft アカウントを使用して、B2B コラボレーションの招待に応じたり、サインアップ ユーザー フローを実行したりすることができます。

コンシューマー向けの Microsoft 製品およびクラウド サービス (Outlook、OneDrive、Xbox LIVE、Microsoft 365 など) にアクセスするために、ユーザー自身が Microsoft アカウントを設定します。 このアカウントは、Microsoft が運営する Microsoft コンシューマー ID アカウント システムを使用して、作成および保存されます。

### Microsoft アカウントを使用したゲストのサインイン

Microsoft アカウントは、既定で、**[External Identities]**&gt;**[すべての ID プロバイダー]** の一覧で使用できます。 追加の構成を行わなくても、ゲスト ユーザーは招待フローまたはセルフサービス サインアップ ユーザー フローのどちらかを使用して、自分の Microsoft アカウントでサインインできます。

#### 招待フローの Microsoft アカウント

B2B コラボレーションに[ゲスト ユーザーを招待](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)する場合、その Microsoft アカウントを、サインインに使用する電子メール アドレスとして指定できます。

[Image: Microsoft アカウントを使用した招待のスクリーンショット。]

#### セルフサービス サインアップ ユーザー フローの Microsoft アカウント

Microsoft アカウントは、セルフサービス サインアップ ユーザー フロー用の ID プロバイダー オプションです。 ユーザーは、自分の Microsoft アカウントを使用してアプリケーションにサインアップできます。 最初に、テナントに対して[セルフサービス サインアップを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow)必要があります。 次に、アプリケーションでのユーザー フローを設定し、サインイン オプションの 1 つとして Microsoft アカウントを選択します。

[Image: セルフサービス サインアップ ユーザー フローの Microsoft アカウントのスクリーンショット。]

### アプリケーションのパブリッシャー ドメインを検証する

2020 年 11 月現在、新しいアプリケーション登録は、[アプリケーションの発行元ドメインが検証済み](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)で、"***かつ***" 会社の ID が Microsoft Partner Network で検証され、アプリケーションに関連付けられている場合を除き、ユーザーの同意プロンプトで未検証として表示されます。 Microsoft Entra 外部 ID ユーザー フローの場合、発行元のドメインは、Microsoft アカウントまたはその他の Microsoft Entra テナントを ID プロバイダーとして使用する場合にのみ表示されます。 これらの新しい要件を満たすには、次の手順に従います。

1. [自分の Microsoft Partner Network (MPN) アカウントを使用して会社 ID を確認します](https://learn.microsoft.com/ja-jp/partner-center/verification-responses)。 このプロセスにより、会社と会社の主要連絡先に関する情報が検証されます。
2. 発行元の確認プロセスを完了し、次のいずれかのオプションを使用して、MPN アカウントをアプリ登録に関連付けます。
    - Microsoft アカウント ID プロバイダーのアプリの登録が Microsoft Entra テナント内にある場合は、[アプリ登録ポータルでアプリを検証します](https://learn.microsoft.com/ja-jp/entra/identity-platform/mark-app-as-publisher-verified)。
    - Microsoft アカウント ID プロバイダーのアプリの登録が Azure AD B2C テナント内にある場合、[Microsoft Graph API を使用して発行元がアプリを検証済みとしてマーク](https://learn.microsoft.com/ja-jp/entra/identity-platform/troubleshoot-publisher-verification#making-microsoft-graph-api-calls)します (たとえば、Graph Explorer を使用)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/modern-authentication-experience"} -->
## Microsoft Entra 外部 ID Sign-In エクスペリエンス - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/modern-authentication-experience
- Summary: モダン コントロール、明るいモードとダーク モード、新しいブランド化とコンテンツのプロパティを使用して、ユーザーにわかりやすいわかりやすいガイド付きサインイン エクスペリエンスを提供します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ユーザーがブランドを認識し、自信を持って認証エクスペリエンスをナビゲートできるようにします。 Microsoftの Fluent デザイン言語に基づいて構築されたMicrosoft Entra 外部 IDの最新のエクスペリエンスにより、サポートされているジャーニーに明確なガイダンス、使い慣れたコントロール、明るいモードと暗いモードが提供されます。

ブランド要素やコンテンツ機能を搭載した、この洗練された基盤を活用してください。 ブランディング設定を活用して、ロゴを追加したり、サインインのガイダンスをカスタマイズしたり、サポート情報を簡単に見つけられるようにしたりできます。

Important

先進認証エクスペリエンス (Fluent) は、2026 年 12 月 7 日にプレビューで利用できるようになる予定です。 この情報は、リリース前に大幅に変更される可能性があるプレリリース製品に関連しています。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

カスタマイズ オプションの概要については、[「認証エクスペリエンスのカスタマイズ」](https://learn.microsoft.com/ja-jp/entra/external-id/customization-overview)を参照してください。

### ユーザー向けの改善点

モダンなエクスペリエンスは、見た目の刷新以上のものです。 思いやりのあるやり取りは、ユーザーが何が要求され、次に何をすべきかを理解するのに役立ちます。 その例は次のとおりです。

- **フローティング ラベル**によって、ユーザーが情報を入力している間もフィールド プロンプトが表示されたままになります。
- **パスワード コントロールの表示と非表示を** 切り替えると、ユーザーは入力内容を確認し、完了したらもう一度非表示にすることができます。
- **自動で次に進むコード入力ボックス**では、コードの長さが表示され、個々の数字を確認しやすくなります。
- **サインイン方法を簡単に切り替えることで**、ユーザーはフロー全体を通じて、利用可能な別のサインイン手段を一貫した方法で選択できます。
- **より明確な同意の説明は、** ユーザーが同意している内容を理解するのに役立ちます。
- **平易な言葉のエラーガイダンス** は、問題が発生したときに対処法を見つけるのに役立ちます。
- **使い慣れたコントロールと一貫性のある視覚的な手掛かり** により、各画面を再学習することなく、次のアクションを認識しやすくなります。
- **レスポンシブ レイアウト**は、ユーザーがデスクトップとモバイル デバイスを切り替えても、エクスペリエンスの使いやすさを保てます。
- **事前のガイダンスとサポート オプション** により、重要な情報は常に表示され、さらに詳しい情報は展開するだけで確認できます。

コントロールとレイアウトは、ビルドする必要があるコンポーネントではなく、Microsoft が提供するエクスペリエンスの一部です。 [ブランド化テーマ](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding-themes-apps)を使用して、独自のガイダンスとサポート テキストを追加できます。 ブランド設定では、新しい認証方法の有効化、サインアップ手順の追加、同意要件の変更は行われません。

[Image: 検証コードの数字用の個々のボックスを含むライト モードでの Contoso コード入力エクスペリエンスのスクリーンショット。]

[Image: 確認コードの数字の個々のボックスを含む、ダーク モードでの Contoso のコード入力エクスペリエンスのスクリーンショット。]

### ライト モードとダーク モード

**テーマ モード**を使用して、認証エクスペリエンスを明るいモードまたは濃色モードに設定するか、ユーザーのデバイスの設定に合わせて調整します。

ブランド化テーマは、ヘッダー画像、背景画像、正方形のロゴ、バナー ロゴそれぞれについて、明るいバージョンと暗いバージョンを個別にサポートします。 各バージョンは、対応するモードで使用されます。

[Image: ブランド化された背景、ロゴ、ガイダンスを含むライト モードの Contoso サインイン エクスペリエンスのスクリーンショット。]

[Image: 暗い背景とサインイン ボックスを持つダーク モードでの Contoso のサインイン エクスペリエンスのスクリーンショット。]

| テーマ モード | Behavior |
| --- | --- |
| **ライトのみ** | ページはライト モードのままです。 |
| **ダークのみ** | ページはダーク モードのままです。 |
| **重宝 (適応型)** (デフォルト) | ページは、ユーザーのデバイス テーマ設定に従います。 |

[Image: 配置テンプレートとテーマ モードを示すレイアウトと外観の設定のスクリーンショット。]

### 新しいブランディングとコンテンツのプロパティ

このプレビューでは、 [ブランド化テーマ](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding-themes-apps) に次のプロパティが追加されます。 ライト モードの画像、ページ タイトル、説明、ユーザー名ヒントなど、既存のブランド化プロパティは引き続き使用できます。

[Image: Contoso サインイン ページのヘッダー、favicon、ロゴ、背景、サインイン テキスト、アカウントの作成リンク、ガイダンス、ヘルプを示す注釈付きスクリーンショット。]

#### ダーク モードのアセット

| プロパティ | Description | イメージの要件 |
| --- | --- | --- |
| **ヘッダー画像 (ダーク モード)** | ダーク モードでヘッダーが表示される際に、ページ ヘッダーに表示される画像。 | PNG または JPG、245 x 36 px。 最大ファイル サイズ: 10 KB。 |
| **背景画像 (ダークモード)** | ダーク モードでサインイン ボックスの背後に表示される画像。 | PNG または JPG、1920 x 1080 px。 最大ファイル サイズ: 300 KB。 |
| **バナー ロゴ (ダーク モード)** | ダーク モードでサインイン ボックスの上部に表示されるロゴ。 | PNG または JPG、245 x 36 px。 最大ファイル サイズ: 50 KB。 |

ダーク モード イメージは、既存のライト モード イメージとは別に構成され、対応するライト モードと同じ形式、サイズ、およびファイル サイズの要件を持ちます。

#### サインインのガイダンスとサポート

| プロパティ | 説明と使用例 | 書式と推奨される長さ |
| --- | --- | --- |
| **メッセージ ボックスの表示 (短)** | 使用するアカウントなど、サインイン ボックスの下に常に表示されるガイダンス。 | Markdown;150 文字以下をお勧めします。 |
| **メッセージ ボックスの表示 (長)** | アカウント回復の手順など、サインイン ボックスの下にある展開可能なセクションの追加ガイダンス。 | Markdown;1,024 文字以下をお勧めします。 |
| **サポートテキスト** | ヘルプまたは特定のエラーからアクセスできるトラブルシューティングの詳細 (ヘルプ デスクへのリンクや電話番号など)。 | Markdown;300 文字以下をお勧めします。 |

[Image: サインイン コントロールの下にある短いガイダンスと拡張された長いガイダンスの注釈付きスクリーンショット。]

[Image: 長いガイダンスが折りたたまれている間、サポート テキストと展開されたトラブルシューティングの詳細を含むヘルプ パネルの注釈付きスクリーンショット。]

#### アカウントの作成リンク

**[アカウントの作成**] 設定は、サインイン時に表示されるアカウント作成リンクの表示、表示テキスト、および宛先を制御します。

| Setting | Description |
| --- | --- |
| **アカウントの作成リンクを表示する** | リンクを表示するかどうかを指定します。 |
| **アカウント作成の表示テキスト** | リンクに表示されるテキスト。 |
| **アカウントの作成リンク** | ユーザーがリンクを選択すると、その URL が開きます。 |

リンクが有効になっている場合は、表示テキストと宛先 URL を設定します。 これらの設定では、アプリケーションのサインアップ ユーザー フロー構成は変更されません。

### プレビューの提供状況と構成

先進認証エクスペリエンスと新しいプロパティは、プレビューが有効になっている外部テナント向けに、**2026 年 12 月 7 日**にプレビューで利用できるようになる予定です。 カスタマイズは、特定のアプリケーションに割り当てられたブランディング テーマで設定します。 新しいプロパティは、テナント全体の会社のブランド化では使用できません。また、ネイティブ認証を使用して構築されたカスタム インターフェイスには適用されません。

Important

プレビューを有効にすると、カスタマイズが特定のアプリケーションにスコープ設定されている場合でも、テナント内のすべての認証フローに先進認証エクスペリエンスが適用されます。 現時点ではフェデレーション フローはサポートされておらず、管理者向けのエンド ユーザー エクスペリエンスについては一部のみサポートされています。 サポートされていないフローが機能しないか、現在のエクスペリエンスを引き続き使用する可能性があります。 プレビューを有効にする前に [、可用性とスコープ](https://learn.microsoft.com/ja-jp/entra/external-id/customization-overview#availability-and-scope) を確認します。

プレビューでは、Microsoft Entra 管理センターで再設計されたブランドテーマエクスペリエンスも導入されています。 テーマの作成と割り当てについては、「 [ブランド化テーマのカスタマイズ](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding-themes-apps)」を参照してください。

言語固有のテキストとアセットは、ロケールごとに構成されます。 管理センターのブランド化テーマの言語設定では、新しいプロパティはサポートされていません。 プレビュー期間中は、[Microsoft Graph テーマローカライズ API](https://learn.microsoft.com/ja-jp/graph/api/resources/organizationalbrandingthemelocalization?view=graph-rest-beta&preserve-view=true) を使用して、ロケールごとにこれらのプロパティを構成します。 一般的な言語の動作については、「 [認証エクスペリエンスの言語をカスタマイズする」を](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-languages-customers)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/one-time-passcode"} -->
## 電子メール ワンタイム パスコード認証 - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode
- Summary: Microsoft Entra 外部 ID で B2B ゲスト ユーザーに対して電子メール ワンタイム パスコード認証を有効にして使用する方法について学習します。 この機能により、サインインのためのシームレスなフォールバック認証方法が提供されます。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

電子メール ワンタイム パスコード機能は、Microsoft Entra ID、Microsoft アカウント (MSA)、またはソーシャル ID プロバイダーなどの他の方法で B2B コラボレーション ユーザーを認証できない場合に、そのユーザーを認証する方法です。 B2B ゲスト ユーザーは、招待を引き換えたり、共有リソースにサインインしたりしようとするときに、一時パスコードを要求できます。このパスコードは、ユーザーのメール アドレスに送信されます。 その後、このパスコードを入力してサインインを続けます。

[Image: 電子メール ワンタイム パスコードの概要を示す図。]

Important

- すべての新しいテナントと、明示的に無効にしていない既存のテナントに対して、電子メール ワンタイム パスコード機能が既定で有効になりました。 この機能により、ゲスト ユーザーに対するシームレスなフォールバック認証方法が提供されます。 この機能を使用しない場合は無効にできます。その場合、ユーザーは代わりに Microsoft アカウントを作成するように求められます。

Note

現在、条件付きアクセスを介して認証強度ポリシーを電子メールワンタイム パスコード アカウントに適用することはできません。 代わりに、条件付きアクセス許可コントロール [MFA を必須にする] を使います。 詳細については、「[外部 ID の認証と条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/external-id/authentication-conditional-access#authentication-strength-policies-for-external-users)」ページの「[外部ユーザーの認証強度ポリシー](https://learn.microsoft.com/ja-jp/entra/external-id/authentication-conditional-access)」セクションを参照してください。

### サインイン エンドポイント

メールのワンタイム パスコードのゲスト ユーザーは、[共通エンドポイント](https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience#redemption-process-and-sign-in-through-a-common-endpoint) (つまり、テナント コンテキストを含まない一般的なアプリ URL) を使って、マルチテナント アプリまたは Microsoft のファースト パーティ アプリにサインインできるようになりました。 サインイン プロセス中に、ゲスト ユーザーは **[サインイン オプション]** を選択してから、 **[組織にサインイン]** を選択します。 次に、ユーザーは組織の名前を入力し、ワンタイム パスコードを使用してサインインを続行します。

電子メール ワンタイム パスコードのゲスト ユーザーは、テナント情報を含むアプリケーション エンドポイントを使用することもできます。次に例を示します。

- `https://myapps.microsoft.com/?tenantid=<your tenant ID>`
- `https://myapps.microsoft.com/<your verified domain>.onmicrosoft.com`
- `https://portal.azure.com/<your tenant ID>`

また、`https://myapps.microsoft.com/signin/X/<application ID>?tenantId=<your tenant ID>` のようにテナント情報を含めることによって、アプリケーションまたはリソースへの直接リンクを電子メール ワンタイム パスコードのゲスト ユーザーに提供することもできます。

Note

メールのワンタイム パスコードのゲスト ユーザーは、**サインイン オプション**を選択せずに、共通エンドポイントから直接 Microsoft Teams にサインインできます。 Microsoft Teams へのサインイン プロセス中に、ゲスト ユーザーはリンクを選択してワンタイム パスコードを送信できます。

### ワンタイム パスコードのゲスト ユーザーに対するユーザー エクスペリエンス

電子メール ワンタイム パスコード機能が有効になっている場合、一定の条件を満たす新しく招待されたユーザーはワンタイム パスコード認証を使用します。 電子メール ワンタイム パスコードが有効になる前に招待に応じたゲスト ユーザーは、引き続き同じ認証方法を使用します。

ワンタイム パスコード認証では、ゲスト ユーザーは、直接リンクをクリックするか、招待メールを使用して、招待を引き換えることができます。 どちらの場合も、ブラウザーのメッセージで、ゲスト ユーザーのメール アドレスにコードが送信されることが示されます。 ゲスト ユーザーは、 **[コードの送信]** を選択します。

[Image: [コードの送信] ボタンを示すスクリーンショット。]

パスコードがユーザーのメール アドレスに送信されます。 ユーザーは、メールからパスコードを取得し、ブラウザー ウィンドウに入力します。

[Image: [コードの入力] ページを示すスクリーンショット。]

ゲスト ユーザーは認証されて、共有リソースを表示したり、サインインを続行したりできるようになります。

Note

ワンタイム パスコードの有効期間は 30 分です。 30 分が経過すると、その特定のワンタイム パスコードは無効になり、ユーザーは新しいパスコードを要求する必要があります。 ユーザー セッションは 24 時間後に期限が切れます。 それを過ぎると、ゲスト ユーザーはリソースにアクセスするときに新しいパスコードを受け取ります。 セッションの有効期限は、特にゲスト ユーザーが退職した場合やアクセスが不要になった場合に、セキュリティを強化します。

### ゲスト ユーザーがワンタイム パスコードを入手するとき

次の場合、ゲスト ユーザーは、招待に応じたとき、または共有されているリソースへのリンクを使用したときに、ワンタイム パスコードを受け取ります。

- Microsoft アカウントを持っていない。
- Microsoft アカウントを持っていない。
- 招待元のテナントで、ソーシャル プロバイダー ([Google](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation) など) や他の ID プロバイダーとのフェデレーションを設定していなかった。
- 他の認証方法もパスワードで認証されるアカウントも持っていない。
- 電子メール ワンタイム パスコードが有効になっている。

招待するとき、招待されるユーザーにワンタイム パスコード認証が使用されることは示されません。 ただし、ゲスト ユーザーがサインインするとき、他の認証方法を使用できない場合は、ワンタイム パスコード認証がフォールバック メソッドになります。

Note

ワンタイム パスコードを引き換えて、後で MSA、Microsoft Entra アカウント、または別のフェデレーション アカウントを取得した場合でも、認証にはワンタイム パスコードを使用します。 システムは、別のアカウントの種類を取得した後も、ワンタイム パスコードを使用してユーザーを認証し続けます。 ユーザーの認証方法を更新する場合は、ユーザーの[認証状況をリセットする](https://learn.microsoft.com/ja-jp/entra/external-id/reset-redemption-status)ことができます。

#### Example

ゲスト ユーザー nicole@firstupconsultants.com は、Google フェデレーションが設定されていない Fabrikam に招待されます。 Nicole は Microsoft アカウントを持っていません。 認証用のワンタイム パスコードを受け取ります。

### メールのワンタイム パスコードを有効または無効にする

すべての新しいテナントと、明示的に無効にしていない既存のテナントに対して、電子メール ワンタイム パスコード機能が既定で有効になりました。 この機能により、ゲスト ユーザーに対するシームレスなフォールバック認証方法が提供されます。 この機能を使用しない場合は無効にできます。その場合、ユーザーは Microsoft アカウントを作成するように求められます。

Note

- 電子メール ワンタイム パスコードの設定は、Microsoft Graph API で [emailAuthenticationMethodConfiguration](https://learn.microsoft.com/ja-jp/graph/api/resources/emailauthenticationmethodconfiguration) リソースの種類を使用して構成することもできます。
- テナントで電子メールワンタイム パスコード機能が有効になっていて、無効にすると、ワンタイム パスコードを使用したゲスト ユーザーはサインインできなくなります。 別の認証方法を使用して再度サインインできるように、[認証状態をリセットする](https://learn.microsoft.com/ja-jp/entra/external-id/reset-redemption-status)ことができます。

#### メールのワンタイム パスコードを有効または無効にするには

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**エクスターナルアイデンティティ**&gt;**すべてのIDプロバイダーを閲覧します**。
3. **[組み込み]** タブの [ワンタイム パスコードをメールで送信する] の横にある **[構成済み]** を選択します。
4. **[ゲストの電子メール ワンタイム パスコード]** で、次のいずれかを選択します。

    - **はい**: 機能が明示的にオフになっていない限り、トグルは既定では **[はい]** に設定されます。 この機能を有効にするには、**[はい]** が選択されていることを確認します。
    - **いいえ**: メールのワンタイム パスコード機能を無効にする場合は、**[いいえ]** を選択します。

    [Image: [電子メール ワンタイム パスコード] トグルを示すスクリーンショット。]
5. **保存** を選択します。

### よく寄せられる質問

**電子メールでワンタイムパスコードを有効にした場合、既存のゲストユーザーはどうなりますか?**

既存のゲストユーザーは、すでに引き換え時期を過ぎているため、メールのワンタイム パスコードを有効にしても影響を受けません。 電子メール ワンタイム パスコードの有効化は、新しいゲスト ユーザーがテナントを利用する際の将来の引き換え行為にのみ影響します。

**電子メール ワンタイム パスコードが無効になっているときのユーザー エクスペリエンスはどのようなものですか?**

電子メール ワンタイム パスコード機能を無効にした場合、ユーザーは Microsoft アカウントの作成を求められます。

電子メール ワンタイム パスコードが無効であると、ユーザーがダイレクト アプリケーション リンクを利用していて、事前にディレクトリに追加されていないときに、ユーザーにサインインエラーが表示される可能性があります。

さまざまな利用開始プロセスの詳細については、[「B2B コラボレーションの招待の利用」](https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience)に関するページを参照してください。

**「アカウントがありませんか？」 作成してください！ セルフサービスのサインアップオプションがなくなるのですか?**

No. [外部 ID のコンテキストでのセルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview)は、メール検証済みユーザーのセルフサービス サインアップと混同しやすいですが、これらは 2 つの異なる機能です。 非推奨となったアンマネージド (「バイラル」) 機能は、[メール検証済みユーザーのセルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/identity/users/directory-self-service-signup)であり、このため、ゲストはアンマネージド Microsoft Entra アカウントを作成します。 ただし、外部 ID のセルフサービス サインアップは引き続き利用可能であり、ゲストは[さまざまな ID プロバイダー](https://learn.microsoft.com/ja-jp/entra/external-id/identity-providers)を使用して組織にサインアップすることになります。

**Microsoft では、既存の Microsoft アカウント (MSA) をどのようにすることを勧めていますか?**

ID プロバイダーの設定で Microsoft アカウントを無効にできるようになったら (現時点では利用できません)、Microsoft アカウントを無効にして電子メール ワンタイム パスコードを有効にすることを強くお勧めします。 次に、Microsoft アカウントを使用している既存のゲストの[利用状態をリセット](https://learn.microsoft.com/ja-jp/entra/external-id/reset-redemption-status)します。これにより、ゲストはメールのワンタイム パスコード認証の使用に再度切り替え、今後はメールのワンタイム パスコードを使用してサインインできるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/redemption-experience"} -->
## Microsoft Entra B2B コラボレーション招待の引き換え - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience
- Summary: ゲスト サインイン、同意プロセス、プライバシー条件など、Microsoft Entra B2B の招待の利用のしくみについて説明します。 組織のリソースへの安全なアクセスを確保します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、ゲスト ユーザーがリソースにアクセスし、必要な同意手順を完了する方法など、ゲスト ユーザー向けの Microsoft Entra B2B 招待の利用プロセスについて説明します。 招待メールを送信する場合も、直接リンクを指定する場合でも、ゲストは安全なサインインと同意プロセスを通じて案内され、組織のプライバシー条件と [使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)に確実に準拠します。

ゲスト ユーザーをディレクトリに追加すると、ゲスト ユーザー アカウントの同意状態 (PowerShell で表示可能) が最初に **PendingAcceptance** に設定されます。 ゲストが招待を受け入れ、プライバシー ポリシーと利用規約に同意するまで、この設定は維持されます。 その後、同意の状態が**承認済み**に変わり、同意ページはゲストに表示されなくなります。

注

Onmicrosoft の既定のドメインから送信される B2B 招待メールには、Exchange Online の送信制限が適用されます。 詳細については、「 [電子メールを送信するための Onmicrosoft ドメインの使用の制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits) 」を参照してください。 より高い制限が必要な場合は、カスタム ドメインへの更新を検討してください。 詳細については、「 [カスタム ドメイン名をテナントに追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)。

### 共通のエンドポイントを使用した引き換えプロセスとサインイン

ゲスト ユーザーは、`https://myapps.microsoft.com` のような共通のエンドポイント (URL) を介して、マルチテナント アプリまたは Microsoft のファーストパーティ アプリにサインインできるようになりました。 これまで、ゲスト ユーザーは認証のために共通 URL によって、リソース テナントではなくホーム テナントにリダイレクトされていたため、テナント固有のリンク (例: `https://myapps.microsoft.com/?tenantid=<tenant id>`) が必要でした。 現在、ゲスト ユーザーはアプリケーションの共通 URL にアクセスして、 **[サインイン オプション]** を選択し、 **[Sign in to an organization](https://learn.microsoft.com/ja-jp/entra/external-id/組織にサインイン)** を選択できます。 次に、ユーザーは組織のドメイン名を入力します。

[Image: Microsoft Entra B2B 招待の引き換えフロー図のスクリーンショット。]

その後、ユーザーはテナント固有のエンドポイントにリダイレクトされます。ここで、ユーザーは自分のメール アドレスでサインインするか、構成した ID プロバイダーを選択できます。

### 直接リンクによる引き換えプロセス

招待メールまたはアプリケーションの共通 URL の代わりに、ゲストにアプリまたはポータルへの直接リンクを付与します。 まず、 [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-quickstart-add-guest-users-portal) または [PowerShell](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-quickstart-invite-powershell) を使用して、ゲスト ユーザーをディレクトリに追加します。 次に、 [カスタマイズ可能な方法](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/end-user-experiences)のいずれかを使用して、直接サインオン リンクを含むアプリケーションをユーザーに展開します。 ゲストが招待メールの代わりに直接リンクを使用する場合、リンクは引き続き初回の同意エクスペリエンスを案内します。

注

直接リンクはテナント固有です。 つまり、共有アプリが配置されている、テナントでゲストを認証できるように、テナント ID または確認済みドメインが含まれています。 テナント コンテキストを含む直接リンクの例をいくつか以下に示します。

- アプリ アクセス パネル: `https://myapps.microsoft.com/?tenantid=<tenant id>`
- 確認済みドメインのアプリ アクセス パネル: `https://myapps.microsoft.com/<;verified domain>`
- Microsoft Entra 管理センター: `https://entra.microsoft.com/<tenant id>`
- 個々のアプリ: [直接サインオン リンク](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/end-user-experiences#direct-sign-on-links)の使用方法を参照してください

直接リンクと招待メールの使用に関して注意すべき点を以下に示します。

- **電子メール エイリアス:** 招待されたメール アドレスのエイリアスを使用するゲストには、招待メールが必要です。 (エイリアスとは、メール アカウントに関連付けられた別のメール アドレスのことです。)このユーザーは、招待メール内の引き換え URL を選択する必要があります。
- **競合する連絡先オブジェクト:** 引き換えプロセスでは、ゲスト ユーザー オブジェクトがディレクトリ内の連絡先オブジェクトと競合する場合のサインインの問題を防ぐことができます。 既存の連絡先と一致するメールを持つゲストを追加または招待すると、ゲスト ユーザー オブジェクトの proxyAddresses プロパティは空になります。 以前は、外部 ID は proxyAddresses プロパティのみを検索していたため、一致するものが見つからない場合、直接リンクの引き換えは失敗しました。 現在、外部 ID は proxyAddresses と invited email プロパティの両方を検索するようになっています。

### 招待メールによる引き換えプロセス

[Microsoft Entra 管理センターを使用](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-quickstart-add-guest-users-portal)してディレクトリにゲスト ユーザーを追加すると、招待メールがゲストに送信されます。 [PowerShell を使用して](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-quickstart-invite-powershell)ゲスト ユーザーをディレクトリに追加するときに、招待メールを送信することもできます。 メールのリンクを引き換えたときのゲストのエクスペリエンスの説明を次に示します。

1. ゲストは、の代理として Microsoft Invitations からの`<primary domain> <invites@<primary domain>.onmicrosoft.com>`を受け取ります。
2. ゲストは、電子メールで **[招待の承諾]** を選択します。
3. ゲストは、独自の資格情報を使用してディレクトリにサインインします。 ゲストがディレクトリにフェデレーションできるアカウントを持っていなくても、 [電子メール ワンタイム パスコード (OTP)](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode) 機能が有効になっていない場合、ゲストは個人用 [Microsoft アカウント (MSA](https://support.microsoft.com/help/4026324/microsoft-account-how-to-create)) の作成を求められます。 詳細については、「招待の引き換えフロー」を参照してください。
4. ゲストは、「ゲストの同意エクスペリエンス」セクションで説明されている 同意エクスペリエンス に従って案内されます。

### 招待の引き換えプロセス

ユーザーが**招待メール**で [\[招待を受け入れる](https://learn.microsoft.com/ja-jp/entra/external-id/invitation-email-elements)] リンクを選択すると、Microsoft Entra ID は既定の引き換え順序に基づいて招待を自動的に引き換えます。

[Image: 引き換えフローを図解したスクリーンショット。]

1. Microsoft Entra ID は、ユーザーベースの検出を実行して、ユーザーがマネージド Microsoft Entra テナントに既に存在するかどうかを判断します。 (アンマネージド Microsoft Entra アカウントは、引き換えフローには使用できません)。ユーザーのユーザー プリンシパル名 ([UPN](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-userprincipalname#what-is-userprincipalname)) が既存の Microsoft Entra アカウントと個人用 MSA の両方と一致する場合、ユーザーは、使用するアカウントを選択するように求められます。
2. 管理者が [SAML/WS-Fed IdP フェデレーション](https://learn.microsoft.com/ja-jp/entra/external-id/direct-federation)を有効にした場合、Microsoft Entra ID は、ユーザーのドメイン サフィックスが構成済みの SAML/WS-Fed ID プロバイダーのドメインと一致するかどうかを確認し、構成済みの ID プロバイダーにユーザーをリダイレクトします。

    注

    2 つの Microsoft Entra テナント間の直接 SAML/WS-Fed フェデレーションは、サポートまたは推奨される構成ではありません。 2 つの Entra テナント間で SAML 信頼が技術的に構成されている場合でも、Microsoft Entra は SAML ではなくネイティブの Entra-to-Entra [B2B コラボレーション](https://learn.microsoft.com/ja-jp/entra/external-id/direct-federation-overview) モデルを引き続き使用します。
3. 管理者が [Google フェデレーション](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation)を有効にした場合、Microsoft Entra ID は、ユーザーのドメイン サフィックスが gmail.com または googlemail.com されているかどうかを確認し、ユーザーを Google にリダイレクトします。
4. 引き換えプロセスでは、ユーザーに個人用の [MSA](https://learn.microsoft.com/ja-jp/entra/external-id/microsoft-account) が既に与えられているかどうかが確認されます。 ユーザーが既に既存の MSA を持っている場合は、既存の MSA でサインインします。
5. ユーザーの**ホーム ディレクトリ**が確認されると、ユーザーはサインインするため、それに対応する ID プロバイダーの元に送られます。
6. ホーム ディレクトリが見つからず、ゲストの電子メール ワンタイム パスコード機能が "有効になっている" 場合、招待メール経由でユーザーに*パスコードが送信されます*。 ユーザーはこのパスコードを取得し、Microsoft Entra サインイン ページで入力します。
7. ホーム ディレクトリが見つからず、ゲストの電子メール ワンタイム パスコードが "無効になっている" 場合、ユーザーは招待メールでコンシューマー MSA を作成するように求められます。 Microsoft Entra ID では、Microsoft Entra ID で検証されていないドメイン内の仕事用メールを含む MSA の作成がサポートされています。
8. 正しい ID プロバイダーに対して認証を行った後、同意エクスペリエンスを完了するため、ユーザーは Azure AD にリダイレクトされます。

### 構成可能な引き換え

[構成可能な引き換え](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)では、招待状を引き換えるときにゲストに提示される ID プロバイダーの順序をカスタマイズできます。 ゲストが **[招待を承諾]** リンクを選ぶと、Microsoft Entra ID は、既定の順序に基づいて招待を自動的に引き換えます。 [テナント間アクセス設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)で ID プロバイダーの引き換え順序を変更して、この順序をオーバーライドします。

### ゲストの同意エクスペリエンス

ゲストがパートナー組織のリソースに初めてサインインすると、次の同意エクスペリエンスが表示されます。 ゲストはサインイン後にのみこれらの同意ページを表示し、ユーザーが既に同意した場合は表示されません。

1. ゲストは、招待元の組織の**プライバシーに**関する声明を説明する [\[アクセス許可の確認](https://learn.microsoft.com/ja-jp/entra/fundamentals/properties-area)] ページを確認します。 続行するには、ユーザーは招待元の組織のプライバシー ポリシーに従って情報の使用を **承諾** する必要があります。

    この同意プロンプトに同意すると、アカウントの特定の要素が共有されていることを確認できます。 これらの要素には、名前、写真、電子メール アドレス、および他の組織がアカウントの管理を改善し、組織間のエクスペリエンスを向上させるために使用するディレクトリ識別子が含まれます。

    [Image: [アクセス許可の確認] ページのスクリーンショット。]

    注

    テナント管理者が組織のプライバシーに関する声明にリンクする方法については、「[方法: Microsoft Entra ID で組織のプライバシー情報を追加する](https://learn.microsoft.com/ja-jp/entra/fundamentals/properties-area)」を参照してください。
2. 使用条件が構成されている場合、ゲストは利用規約を開いて確認し、[ **同意**する] を選択します。

    [Image: 新しい利用規約を示すスクリーンショット。]

    [\[外部 ID\]](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)&gt; で**使用条件**を構成できます。
3. 特に指定されていない限り、ゲストはアプリ アクセス パネルにリダイレクトされます。そこには、ゲストがアクセスできるアプリケーションがリスト表示されています。

    [Image: アプリ アクセス パネルを示すスクリーンショット。]

ディレクトリでは、ゲストの **[招待が受け入れられました]** の値が **[はい]** に変わります。 MSA が作成された場合、ゲストの **[ソース]** には **Microsoft アカウント**が示されます。 ゲスト ユーザー アカウントのプロパティの詳細については、[Microsoft Entra B2B コラボレーション ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)を参照してください。 アプリケーションへのアクセス中に管理者の同意を要求するエラーが表示される場合は、[アプリに管理者の同意を付与する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-admin-consent)に関するページを参照してください。

#### 自動引き換えプロセスの設定

B2B コラボレーションのために別のテナントに招待を追加するときに、ユーザーが同意プロンプトを受け入れる必要がないように、招待を自動的に引き換える必要がある場合があります。 この設定を構成すると、B2B コラボレーション ユーザーは、アクションを必要としない通知メールを受信します。 ユーザーは通知メールを直接受信するため、メールを受信する前に最初にテナントにアクセスする必要はありません。

自動的に招待を利用する方法の詳細については、[テナント間アクセスの概要](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview#automatic-redemption-setting)に関する記事と「[B2B コラボレーションのためにテナント間アクセス設定を構成する](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)」を参照してください。

### 追加情報

- **2021 年 7 月 12 日以降**、Microsoft Entra B2B のお客様がカスタムアプリケーションまたは基幹業務アプリケーションのセルフサービス サインアップで使用する新しい Google 統合を設定した場合、認証がシステム Web ビューに移動されるまで、Google ID による認証は機能しません。 詳細については、 [Google Web ビューのサインインの廃止に](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation#deprecation-of-web-view-sign-in-support)関するページを参照してください。
- **2021 年の 9 月 30 日より**、Google は[埋め込みの Web ビューのサインイン サポートを廃止](https://developers.googleblog.com/2016/08/modernizing-oauth-interactions-in-native-apps.html)します。 アプリで埋め込み Web ビューを使用してユーザーを認証していて、Google フェデレーションを [Azure AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/identity-provider-google)、Microsoft Entra B2B [(外部ユーザーの招待用)](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation)、または[セルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/external-id/identity-providers)で使用している場合、Google Gmail ユーザーが認証されなくなります。 詳細については、 [Google Web ビューのサインインの廃止に](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation#deprecation-of-web-view-sign-in-support)関するページを参照してください。
- すべての新しいテナントと、明示的に無効にしていない既存のテナントに対して、 [電子メール ワンタイム パスコード機能](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode) が既定で有効になりました。 この機能をオフにすると、フォールバック認証方法は、Microsoft アカウントの作成を招待者に求める方法です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/reference-cross-tenant-custom-roles"} -->
## テナント間アクセス設定を管理するためのカスタム ロール - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/reference-cross-tenant-custom-roles
- Summary: 組織がカスタム ロールを定義してテナント間のアクセス設定を管理し、組み込みの管理ロールに依存せずに正確な制御を可能にする方法について説明します。

組織では、テナント間アクセス設定を管理するための[カスタム ロールを定義](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-create)できます。 これらのロールを使用すると、組み込みの管理ロールに依存することなく、正確に制御できるようになります。 この記事では、テナント間のアクセス設定を管理するための推奨カスタム ロールを作成する方法について説明します。

### テナント間アクセス管理者

このロールでは、既定の設定や組織ベースの設定など、テナント間アクセス設定のすべての設定を管理できます。 このロールは、テナント間アクセス設定のすべての設定を管理する必要があるユーザーに割り当てる必要があります。

このロールには、次のアクションをお勧めします。

| アクション |
| --- |
| microsoft.directory/tenantRelationships/standard/read |
| microsoft.directory/crossTenantAccessPolicy/standard/read |
| microsoft.directory/crossTenantAccessPolicy/allowedCloudEndpoints/update |
| microsoft.directory/crossTenantAccessPolicy/basic/update |
| microsoft.directory/crossTenantAccessPolicy/default/b2bCollaboration/update |
| microsoft.directory/crossTenantAccessPolicy/default/b2bDirectConnect/update |
| microsoft.directory/crossTenantAccessPolicy/default/crossCloudMeetings/update |
| microsoft.directory/crossTenantAccessPolicy/default/standard/read |
| microsoft.directory/crossTenantAccessPolicy/default/tenantRestrictions/update |
| microsoft.directory/crossTenantAccessPolicy/partners/b2bCollaboration/update |
| microsoft.directory/crossTenantAccessPolicy/partners/b2bDirectConnect/update |
| microsoft.directory/crossTenantAccessPolicy/partners/create |
| microsoft.directory/crossTenantAccessPolicy/partners/crossCloudMeetings/update |
| microsoft.directory/crossTenantAccessPolicy/partners/delete |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/basic/update |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/create |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/tenantRestrictions/update |

### テナント間アクセス閲覧者

このロールでは、既定の設定や組織ベースの設定など、テナント間アクセス設定のすべての設定を読み取ることができます。 このロールは、テナント間アクセス設定で設定を確認する必要はあるが、管理する必要はないユーザーに割り当てる必要があります。

このロールには、次のアクションをお勧めします。

| アクション |
| --- |
| microsoft.directory/tenantRelationships/standard/read |
| microsoft.directory/crossTenantAccessPolicy/standard/read |
| microsoft.directory/crossTenantAccessPolicy/default/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/standard/read |

### テナント間アクセス パートナー管理者

このロールでは、パートナーに関連するすべての設定を管理し、既定の設定を読み取ることができます。 このロールは、組織ベースの設定を管理する必要はあるが、既定の設定を変更できないようにする必要があるユーザーに割り当てる必要があります。

このロールには、次のアクションをお勧めします。

| アクション |
| --- |
| microsoft.directory/tenantRelationships/standard/read |
| microsoft.directory/crossTenantAccessPolicy/standard/read |
| microsoft.directory/crossTenantAccessPolicy/basic/update |
| microsoft.directory/crossTenantAccessPolicy/default/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/b2bCollaboration/update |
| microsoft.directory/crossTenantAccessPolicy/partners/b2bDirectConnect/update |
| microsoft.directory/crossTenantAccessPolicy/partners/create |
| microsoft.directory/crossTenantAccessPolicy/partners/crossCloudMeetings/update |
| microsoft.directory/crossTenantAccessPolicy/partners/delete |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/basic/update |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/create |
| microsoft.directory/crossTenantAccessPolicy/partners/identitySynchronization/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/standard/read |
| microsoft.directory/crossTenantAccessPolicy/partners/tenantRestrictions/update |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/reset-redemption-status"} -->
## ゲストの引き換え状態をリセットする - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/reset-redemption-status
- Summary: Microsoft Entra External IDでゲスト ユーザーの引き換え状態をリセットする方法について説明します。 このガイドでは、管理センター、PowerShell、および Microsoft Graph APIの使用について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、B2B コラボレーションへの招待を引き換えた後に [、ゲスト ユーザーの](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties) サインイン情報を更新する方法について説明します。 次のような場合に、サインイン情報の更新が必要になることがあります。

- ユーザーが別のメールおよび ID プロバイダーを使用してサインインすることを望んでいる
- ホーム テナント内のユーザーのアカウントが削除され、再作成された
- ユーザーは別の会社に転職したが、リソースへのアクセス権は引き続き同じものが必要である
- ユーザーの責任が別のユーザーに移った

以前は、これらのシナリオを管理するために、ディレクトリからゲスト ユーザーのアカウントを手動で削除し、ユーザーを再招待する必要がありました。 これで、Microsoft Entra admin center、PowerShell、またはMicrosoft Graph招待 API を使用して、ユーザーの引き換え状態をリセットし、ユーザーのオブジェクト ID、グループ メンバーシップ、アプリの割り当てを維持しながらユーザーを再招待できるようになりました。 ユーザーが新しい招待を利用しても、ユーザー プリンシパル名 (UPN) は変更されませんが、ユーザーのサインイン名は新しいメールに変更されます。 その後、ユーザーオブジェクトの `otherMails` プロパティに追加した新しい電子メールまたは電子メールを使用してサインインできます。

### 必要な Microsoft Entra のロール

ユーザーの引き換え状態をリセットするには、ディレクトリ スコープで次のいずれかのロールが割り当てられている必要があります。

- [ヘルプデスク管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#helpdesk-administrator) (最小特権)
- [ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)

### Microsoft Entra admin centerを使用して引き換えの状態をリセットする

1. 少なくとも [Microsoft Entra admin center](https://entra.microsoft.com)[User Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator) としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. 一覧でユーザーの名前を選択して、ユーザー プロファイルを開きます。
4. (省略可能) ユーザーが別のメールを使用してサインインすることを望んでいる場合:

    1. **[プロパティの編集]** アイコンを選択します。
    2. [ **すべて** ] タブまたは [ **連絡先情報** ] タブで、[ **メール** ] までスクロールし、新しいメールを入力します。
    3. [ **その他のメール] の**横にある [ **他のメールの追加または編集**] を選択します。 [ **追加] を**選択し、新しいメールを入力して、[ **保存]** を選択します。
    4. ページの下部にある **[保存]** ボタンを選択して、すべての変更を保存します。
5. [**概要**] タブの [**マイ フィード**] で、[**B2B コラボレーション**] タイルの [**引き換え状態のリセット**] リンクを選択します。

    [Image: Microsoft Entra admin centerのゲスト ユーザー プロファイルのスクリーンショット。[概要] タブの [B2B コラボレーション] タイルで [引き換え状態のリセット] リンクが強調表示されています]
6. **[引き換え状態のリセット]** で、**[リセット]** を選択します。

    [Image: ゲスト ユーザー オブジェクトを保持したまま招待を再送信するリセット アクションを示す [引き換え状態のリセット] ウィンドウのスクリーンショット。]

### PowerShell または Microsoft Graph API を使用して引き換えの状態をリセットする

#### サインインに使用するメール アドレスをリセットする

ユーザーが別のメールを使用してサインインすることを望んでいる場合:

1. 新しいメール アドレスが、user オブジェクトの `mail` プロパティまたは `otherMails` プロパティに追加されていることを確認します。
2. `InvitedUserEmailAddress` プロパティのメール アドレスを新しいメール アドレスに置き換えます。
3. 次のいずれかの方法を使用して、ユーザーの引き換え状態をリセットします。

Note

- ユーザーのメール アドレスを新しいアドレスにリセットする場合は、`mail` プロパティを設定することをお勧めします。 このようにすると、ユーザーは招待の引き換えリンクを使用するだけでなく、ディレクトリにサインインして招待を引き換えることができます。
- アプリのみ呼び出しの場合、ターゲット ユーザー アカウントにロールが割り当てられていると、引き換えの状態はリセットすることができません。

#### PowerShell を使用して引き換え状態をリセットする

```powershell
Install-Module Microsoft.Graph -Scope CurrentUser
Connect-MgGraph -Scopes "User.Invite.All","User.ReadWrite.All"

$user = Get-MgUser -Filter "startsWith(mail, 'john.doe@fabrikam.net')"
New-MgInvitation `
    -InvitedUserEmailAddress $user.Mail `
    -InviteRedirectUrl "https://myapps.microsoft.com" `
    -ResetRedemption `
    -SendInvitationMessage `
    -InvitedUser $user
```

#### Microsoft Graph API を使用して引き換えの状態をリセットする

[Microsoft Graph招待 API](https://learn.microsoft.com/ja-jp/graph/api/resources/invitation) を使用するには、`resetRedemption` プロパティを `true` に設定し、`invitedUserEmailAddress` プロパティに新しい電子メール アドレスを指定します。

```json
POST https://graph.microsoft.com/v1.0/invitations  
Authorization: Bearer eyJ0eX...  
Content-Type: application/json  
{  
   "invitedUserEmailAddress": "<<external email>>",  
   "sendInvitationMessage": true,  
   "invitedUserMessageInfo": {  
      "messageLanguage": "en-US",  
      "ccRecipients": [  
         {  
            "emailAddress": {  
               "name": null,  
               "address": "<<optional additional notification email>>"  
            }  
         } 
      ],  
      "customizedMessageBody": "<<custom message>>"  
},  
"inviteRedirectUrl": "https://myapps.microsoft.com?tenantId=<tenant-id>",  
"invitedUser": {  
   "id": "<<ID for the user you want to reset>>"  
}, 
"resetRedemption": true 
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-portal"} -->
## B2B コラボレーションのためのセルフサービス サインアップ ポータル - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-portal
- Summary: 組織のニーズに合わせて、Microsoft Entra B2B ユーザー向けのオンボード ワークフローをカスタマイズする方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

お客様は、[Azure portal](https://portal.azure.com) とエンド ユーザー向けの[アプリケーション アクセス パネル](https://myapps.microsoft.com)を通して公開される組み込み機能を使用して、さまざまな操作を実行できます。 ただし、ユーザーの組織のニーズに合わせて、B2B ユーザー向けのオンボード ワークフローをカスタマイズすることが必要な場合があります。

### B2B ゲスト ユーザーのサインアップのための Microsoft Entra のエンタイトルメント管理

招待する側の組織は、だれが社外のコラボレーターであり、だれ企業のリソースへのアクセスを必要としているのが事前にわからないことがあります。 招待側の組織には、組織で制御するポリシーに従ってパートナー企業のユーザーがサインアップできるようにする方法が必要です。 [Microsoft Entra のエンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)を使用して、[外部ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#how-access-works-for-external-users)ポリシーを構成できます。 その後、他の組織のユーザーはアクセスを要求でき、承認時にゲスト アカウントを使用してプロビジョニングし、グループ、アプリ、SharePoint Online サイトに割り当てることができます。

### Microsoft Entra B2B 招待 API

組織は、[Microsoft Graph 招待マネージャー API](https://learn.microsoft.com/ja-jp/graph/api/resources/invitation) を使用して、B2B ゲスト ユーザー向けの独自のオンボード エクスペリエンスを構築できます。 セルフサービス B2B ゲスト ユーザーのサインアップを提供する場合は、[Microsoft Entra のエンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)を使用することをお勧めします。 ただし、独自のエクスペリエンスを構築する場合は、 [招待 API](https://learn.microsoft.com/ja-jp/graph/api/invitation-post?tabs=http) を使用して、たとえば、カスタマイズした招待メールを B2B ユーザーに直接自動的に送信できます。 また、アプリは、作成応答で返された inviteRedeemUrl を使用して、(選択した通信メカニズムを介して) 招待するユーザーに対して独自の招待状を作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-sign-up-add-api-connector"} -->
## セルフサービスのサインアップ フローに API コネクタを追加する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-add-api-connector
- Summary: ユーザー フローで使用するように Web API を構成します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

[API コネクタ](https://learn.microsoft.com/ja-jp/entra/external-id/api-connectors-overview)を使用するには、まず API コネクタを作成してから、ユーザー フローで有効にします。

重要

- **2021 年 7 月 12 日の時点**で、Microsoft Entra B2B のお客様がカスタムまたは基幹業務アプリケーションのセルフサービス サインアップで使用する新しい Google 統合を設定した場合、認証がシステム Web ビューに移動されるまで、Google ID による認証は機能しません。 [詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation#deprecation-of-web-view-sign-in-support)。
- **2021 年 9 月 30 日**、Google は [埋め込み Web ビュー サインインのサポートを非推奨にしました](https://developers.googleblog.com/2016/08/modernizing-oauth-interactions-in-native-apps.html)。 アプリで Web ビューが埋め込まれたユーザーを認証し、[外部ユーザーの招待](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/identity-provider-google)または[セルフサービス サインアップ](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation)に [Azure AD B2C](https://learn.microsoft.com/ja-jp/entra/external-id/identity-providers) または Microsoft Entra B2B との Google フェデレーションを使用している場合、Google Gmail ユーザーは認証できません。 [詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation#deprecation-of-web-view-sign-in-support)。

### API コネクタを作成する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[外部 ID]**&gt;**[概要]** に移動します。
3. **[すべての API コネクタ**] を選択し、[**新しい API コネクタ**] を選択します。

    [Image: 外部 ID に新しい API コネクタを追加するスクリーンショット。]
4. 呼び出しの表示名を指定します。 たとえば、 **承認の状態を確認します**。
5. API 呼び出しの **エンドポイント URL を** 指定します。
6. 認証の **種類** を選択し、API を呼び出すための認証情報を構成します。 [API コネクタをセキュリティで保護](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-secure-api-connector)する方法について説明します。

    [Image: API コネクタの構成のスクリーンショット。]
7. **[保存] を選択します**。

### API に送信される要求

API コネクタは **HTTP POST** 要求として具体化され、JSON 本文でキーと値のペアとしてユーザー属性 ('claims') を送信します。 属性は、 [Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/api/resources/user#properties) のユーザー プロパティと同様にシリアル化されます。

**要求の例**

```http
POST <API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "identities": [ // Sent for Google, Facebook, and Email One Time Passcode identity providers 
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "givenName":"John",
 "surname":"Smith",
 "jobTitle":"Supplier",
 "streetAddress":"1000 Microsoft Way",
 "city":"Seattle",
 "postalCode": "12345",
 "state":"Washington",
 "country":"United States",
 "extension_<extensions-app-id>_CustomAttribute1": "custom attribute value",
 "extension_<extensions-app-id>_CustomAttribute2": "custom attribute value",
 "ui_locales":"en-US"
}
```

**[Entra ID]**&gt;**[外部ID]**&gt;**[概要]**&gt;**[カスタムのユーザー属性]** のエクスペリエンスで一覧表示されるユーザー プロパティとカスタム属性だけが、要求で送信できます。

カスタム属性は、ディレクトリ内の **extension\_&lt;extensions-app-id&gt;\_AttributeName** 形式に存在します。 API では、これと同じシリアル化された形式で要求を受け取ることを想定しています。 カスタム属性の詳細については、 [セルフサービス サインアップ フローのカスタム属性の定義](https://learn.microsoft.com/ja-jp/entra/external-id/user-flow-add-custom-attributes)に関するページを参照してください。

さらに、通常、要求はすべての要求で送信されます。

- **UI ロケール ('ui\_locales')** - デバイスで構成されているエンドユーザーのロケール。API は、国際化された応答を返すために使用できます。

- **電子メール アドレス ('email')** または [**ID ('id')**](https://learn.microsoft.com/ja-jp/graph/api/resources/objectidentity) - これらの要求は、アプリケーションに対して認証されているエンド ユーザーを識別するために API によって使用できます。

重要

API エンドポイントが呼び出された時点でクレームに値がない場合、その要求は API に送信されません。 要求が要求に含まれていないケースを明示的にチェックして処理するように API を設計する必要があります。

### ユーザー フローで API コネクタを有効にする

セルフサービス サインアップ ユーザー フローに API コネクタを追加するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[外部 ID]**&gt;**[概要]** に移動します。
3. [ **ユーザー フロー**] を選択し、API コネクタを追加するユーザー フローを選択します。
4. **API コネクタを**選択し、ユーザー フローの次の手順で呼び出す API エンドポイントを選択します。

    - **サインアップ中に ID プロバイダーとフェデレーションした後**
    - **ユーザーを作成する前に**

    [Image: ユーザー フローのステップに使用する API コネクタを選択します (例:]
5. **[保存] を選択します**。

### サインアップ時に ID プロバイダーとのフェデレーションを行った後

サインアップ プロセスのこのステップでの API コネクタは、ID プロバイダー (Google、Facebook、Microsoft Entra ID など) でユーザーが認証された直後に呼び出されます。 この手順は、 ***ユーザー属性を収集***するためにユーザーに表示されるフォームである属性コレクション ページの前にあります。

#### この手順で API に送信される要求の例

```http
POST <API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "identities": [ // Sent for Google, Facebook, and Email One Time Passcode identity providers 
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "givenName":"John",
 "lastName":"Smith",
 "ui_locales":"en-US"
}
```

API に送信される正確な要求は、ID プロバイダーによって提供される情報によって異なります。 "email" は常に送信されます。

#### この手順での Web API からの予期される応答の種類

ユーザー フロー中に Web API で Microsoft Entra ID から HTTP 要求を受信すると、次の応答が返されることがあります。

- 継続応答
- ブロック応答

##### 継続応答

継続応答は、ユーザー フローが次の手順 (属性収集ページ) に進む必要があることを示します。

継続応答では、API は次の要求を返すことができます。

- 属性収集ページの入力フィールドに事前入力します。

継続応答の例を参照してください。

##### ブロック応答

ブロック応答によって、ユーザー フローは終了します。 API は意図的にブロック応答を発行し、ブロック ページをユーザーに表示することで、ユーザー フローの継続を停止できます。 ブロック ページには、API によって提供された `userMessage` が表示されます。

ブロック応答の例を参照してください。

### ユーザーを作成する前

サインアップ プロセスのこのステップでの API コネクタは、属性コレクション ページが含まれている場合、その後に呼び出されます。 このステップは、Microsoft Entra ID でユーザー アカウントが作成される前に必ず呼び出されます。

#### この手順で API に送信される要求の例

```http
POST <API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "identities": [ // Sent for Google, Facebook, and Email One Time Passcode identity providers 
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "givenName":"John",
 "surname":"Smith",
 "jobTitle":"Supplier",
 "streetAddress":"1000 Microsoft Way",
 "city":"Seattle",
 "postalCode": "12345",
 "state":"Washington",
 "country":"United States",
 "extension_<extensions-app-id>_CustomAttribute1": "custom attribute value",
 "extension_<extensions-app-id>_CustomAttribute2": "custom attribute value",
 "ui_locales":"en-US"
}
```

API に送信される正確な要求は、ユーザーから収集される情報または ID プロバイダーによって提供される情報によって異なります。

#### この手順での Web API からの予期される応答の種類

ユーザー フロー中に Web API で Microsoft Entra ID から HTTP 要求を受信すると、次の応答が返されることがあります。

- 継続応答
- ブロック応答
- 検証応答

##### 継続応答

継続応答は、ユーザー フローが次の手順 (ディレクトリでのユーザーの作成) に進む必要があることを示します。

継続応答では、API は次の要求を返すことができます。

- 属性コレクション ページから要求に既に割り当てられている値をオーバーライドします。

継続応答の例を参照してください。

##### ブロック応答

ブロック応答によって、ユーザー フローは終了します。 API は意図的にブロック応答を発行し、ブロック ページをユーザーに表示することで、ユーザー フローの継続を停止できます。 ブロック ページには、API によって提供された `userMessage` が表示されます。

ブロック応答の例を参照してください。

#### 検証エラー応答

API が検証エラー応答で応答すると、ユーザー フローは属性収集ページにとどまり、`userMessage` がユーザーに表示されます。 これで、ユーザーはフォームを編集して再送信することができます。 この種類の応答は、入力の検証に使用できます。

検証エラー応答の例を参照してください。

### 応答の例

#### 継続応答の例

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "Continue",
    "postalCode": "12349", // return claim
    "extension_<extensions-app-id>_CustomAttribute": "value" // return claim
}
```

| パラメーター | タイプ | 必須 | 説明 |
| --- | --- | --- | --- |
| バージョン | 糸 | あり | API のバージョン。 |
| アクション | 糸 | あり | 値は `Continue` とする必要があります。 |
| &lt;組み込みユーザー属性&gt; | &lt;属性タイプ&gt; | いいえ | 値は、API コネクタ構成で **受信する要求** として選択され、ユーザー フローの **ユーザー属性** として選択されている場合は、ディレクトリに格納できます。 値は、 **アプリケーション要求**として選択されている場合、トークンで返すことができます。 |
| &lt;extension\_{extensions-app-id}\_CustomAttribute&gt; | &lt;属性タイプ&gt; | いいえ | `_<extensions-app-id>_` は "省略可能" であり、要求に含める必要はありません。 戻り値を使用すると、ユーザーから収集された値を上書きすることができます。 |

#### ブロック応答の例

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "ShowBlockPage",
    "userMessage": "There was an error with your request. Please try again or contact support.",
}

```

| パラメーター | タイプ | 必須 | 説明 |
| --- | --- | --- | --- |
| バージョン | 糸 | あり | API のバージョン。 |
| アクション | 糸 | あり | 値は `ShowBlockPage` とする必要があります |
| ユーザーメッセージ | 糸 | あり | ユーザーに表示するメッセージ。 |

**ブロック応答を使用したエンド ユーザー エクスペリエンス**

[Image: API がブロック応答を返した後のエンド ユーザー エクスペリエンスの例。]

#### 検証エラー応答の例

```http
HTTP/1.1 400 Bad Request
Content-type: application/json

{
    "version": "1.0.0",
    "status": 400,
    "action": "ValidationError",
    "userMessage": "Please enter a valid Postal Code.",
}
```

| パラメーター | タイプ | 必須 | 説明 |
| --- | --- | --- | --- |
| バージョン | 糸 | あり | API のバージョン。 |
| アクション | 糸 | あり | 値は `ValidationError` とする必要があります。 |
| 状態 | Integer/String | あり | ValidationError 応答の値は、`400` または `"400"` である必要があります。 |
| ユーザーメッセージ | 糸 | あり | ユーザーに表示するメッセージ。 |

Note

HTTP 状態コードは、応答の本文で、"status" 値であることに加え、"400" である必要があります。

**検証エラー応答を使用したエンド ユーザー エクスペリエンス**

[Image: API が検証エラー応答を返した後のエンド ユーザー エクスペリエンスの例。]

### ベスト プラクティスとトラブルシューティングの方法

#### サーバーレス クラウド機能の使用

[Azure Functions の HTTP トリガー](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-bindings-http-webhook-trigger)などのサーバーレス関数は、API コネクタで使用する API エンドポイントを作成する方法を提供します。 たとえば [、サーバー](https://learn.microsoft.com/ja-jp/entra/external-id/code-samples-self-service-sign-up#api-connector-azure-function-quickstarts)レス クラウド関数を使用して検証ロジックを実行し、サインアップを特定の電子メール ドメインに制限することができます。 複雑なシナリオには、サーバーレス クラウド機能を使用して、他の Web API、データ ストア、および他のクラウド サービスを呼び出して起動することもできます。

#### ベスト プラクティス

次のことを確認します。

- API は、前に説明したように API 要求と応答のコントラクトに従います。
- API コネクタの **エンドポイント URL** は、正しい API エンドポイントを指します。
- API によって、それが依存する受信済み要求の null 値が明示的に確認されます。
- API には、セキュリティで [保護された API コネクタ](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-secure-api-connector)に記載されている認証方法が実装されています。
- API が可能な限り迅速に応答することで、スムーズなユーザー エクスペリエンスが保証されます。
    - Microsoft Entra ID 側は、応答を受信するために最大 *20 秒間*待機します。 何も受信しない場合は、API の呼び出しが *もう一度実行 (再試行)* されます。
    - サーバーレス機能またはスケーラブルな Web サービスを使用している場合は、API を運用環境で "起動状態" または "ウォーム状態" に保つホスティング プランを使用します。 Azure Functions の場合は、少なくとも [Premium プラン](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-scale#overview-of-plans)を使用することをお勧めします。
- API の高可用性を保証します。
- ダウンストリームの API、データベース、または API のその他の依存関係のパフォーマンスを監視し、最適化します。
- エンドポイントは、Microsoft Entra TLS と暗号のセキュリティ要件に準拠している必要があります。 詳細については、「 [TLS と暗号スイートの要件](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/https-cipher-tls-requirements)」を参照してください。

#### ログの使用

一般に、 [Application Insights](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-monitoring) などの Web API サービスによって有効になっているログ ツールを使用して、API で予期しないエラー コード、例外、パフォーマンス低下を監視すると便利です。

- HTTP 200 または 400 以外の HTTP 状態コードを監視します。
- 401 または 403 HTTP 状態コードは、通常、認証に問題があることを示しています。 API コネクタで API の認証レイヤーとそれに対応する構成を再確認します。
- 開発では、必要に応じて、より積極的なログ レベル ("トレース" や "デバッグ" など) を使用します。
- 長い応答時間について API を監視します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-sign-up-add-approvals"} -->
## セルフサービス サインアップ フローにカスタム承認を追加する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-add-approvals
- Summary: 外部 ID セルフサービス サインアップにカスタム承認ワークフローの API コネクタを追加する

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

[API コネクタ](https://learn.microsoft.com/ja-jp/entra/external-id/api-connectors-overview)を使用すると、セルフサービス サインアップを使用して独自のカスタム承認ワークフローと統合できるため、テナントに作成されるゲスト ユーザー アカウントを管理できます。

この記事では、承認システムと統合する方法の例を示します。 この例では、セルフサービス サインアップ ユーザー フローがサインアップ プロセス中にユーザー データを収集し、データを承認システムに渡します。 承認システムでは、次のことが可能です。

- ユーザーを自動的に承認し、Microsoft Entra ID にユーザー アカウントの作成を許可します。
- 手動レビューをトリガーします。 要求が承認された場合、承認システムは Microsoft Graph を使用してユーザー アカウントをプロビジョニングします。 承認システムは、アカウントが作成されたことをユーザーに通知することもできます。

### 承認システム用のアプリケーションを登録する

承認システムは Microsoft Entra テナントのアプリケーションとして登録する必要があります。登録すると、そのシステムは Microsoft Entra ID で認証されて、ユーザーを作成するアクセス許可が付与されます。 [Microsoft Graph の認証と承認の基本について](https://learn.microsoft.com/ja-jp/graph/auth/auth-concepts)詳しく説明します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**App registrations** に移動し、[**新規登録**] を選択します。
3. アプリケーションの **名前** (サインアップ承認など) を入力 *します*。
4. [ **登録**] を選択します。 他のすべてのフィールドは既定値のままにすることができます。

[Image: [登録] ボタンが強調表示されているスクリーンショット。]

1. 左側のメニューの [ **管理** ] で 、[ **API のアクセス許可**] を選択し、[ **アクセス許可の追加]** を選択します。
2. [ **API のアクセス許可の要求** ] ページ **で、Microsoft Graph** を選択し、[ **アプリケーションのアクセス許可**] を選択します。
3. [ **アクセス許可の選択**] で [ **ユーザー**] を展開し、[ **User.ReadWrite.All** ] チェック ボックスをオンにします。 このアクセス許可は、承認システムが承認時にユーザーを作成することを許可します。 次に、[ **アクセス許可の追加]** を選択します。

[Image: API アクセス許可の要求のスクリーンショット。]

1. **[API のアクセス許可**] ページで、[**管理者の同意を付与する (テナント名)]** を選択し、[**はい**] を選択します。
2. 左側のメニューの [ **管理** ] で[ **証明書とシークレット**] を選択し、[ **新しいクライアント シークレット**] を選択します。
3. シークレットの **説明** ( *承認クライアント シークレット*など) を入力し、クライアント シークレットの有効期限を選択 **します**。 次に、[ **追加]** を選択します。
4. クライアント シークレットの値をコピーします。 クライアント シークレットの値を表示できるのは、作成直後のみです。 シークレットを作成したら、ページを離れる前に必ず保存してください。

[Image: クライアント シークレットのコピーのスクリーンショット。]

1. **アプリケーション ID をクライアント ID** として使用し、Microsoft Entra ID で認証するために生成した**クライアント シークレット**を使用するように承認システムを構成します。

### API コネクタを作成する

次に、セルフサービス サインアップ ユーザー フロー用 [の API コネクタを作成](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-add-api-connector#create-an-api-connector) します。 承認システム API には、次に示す例のように、2 つのコネクタとそれに対応するエンドポイントが必要です。 これらの API コネクタは次の処理を実行します。

- **承認の状態を確認します**。 ユーザーが既存の承認要求を持っているか、既に拒否されているかどうかを確認するために、ユーザーが ID プロバイダーでサインインした直後に承認システムに呼び出しを送信します。 承認システムが自動承認の決定のみを行う場合、この API コネクタは必要ないことがあります。 "承認状態の確認" API コネクタの例。

[Image: 承認状態の確認 API コネクタ構成のスクリーンショット。]

- **承認の要求** - ユーザーが属性コレクション ページを完了した後、ユーザー アカウントが作成される前に承認システムに呼び出しを送信して、承認を要求します。 承認要求は、自動的に許可したり手動で確認したりすることができます。 "要求の承認" API コネクタの例。

[Image: 要求承認 API コネクタの構成のスクリーンショット。]

これらのコネクタを作成するには、 [API コネクタを作成する手順に](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-add-api-connector#create-an-api-connector)従います。

### ユーザー フローで API コネクタを有効にする

ここで、次の手順を使用して、セルフサービス サインアップ ユーザー フローに API コネクタを追加します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**External Identities**&gt;**User フロー**を参照し、API コネクタを有効にするユーザー フローを選択します。
3. **API コネクタを**選択し、ユーザー フローの次の手順で呼び出す API エンドポイントを選択します。

    - **サインアップ中に ID プロバイダーとフェデレーションした後**: 承認状態 API コネクタを選択します (承認 *状態の確認*など)。
    - **ユーザーを作成する前に**:承認要求 API コネクタ (承認 *要求*など) を選択します。

[Image: ユーザー フローの API コネクタのスクリーンショット。]

1. **[保存] を選択します**。

### API 応答を使用してサインアップ フローを制御する

承認システムでは、呼び出し時にその応答を使用して、サインアップ フローを制御できます。

#### "承認状態の確認" API コネクタの要求と応答

API によって "承認状態の確認" API コネクタから受信した要求の例:

```http
POST <API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "identities": [ //Sent for Google, Facebook, and Email One Time Passcode identity providers 
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "givenName":"John",
 "lastName":"Smith",
 "ui_locales":"en-US"
}
```

API に送信される正確な要求は、ID プロバイダーによって提供される情報によって異なります。 "email" は常に送信されます。

##### "承認状態の確認" の継続応答

**承認状態の確認** API エンドポイントは、次の場合に継続応答を返す必要があります。

- ユーザーが以前承認を要求していない。

継続応答の例:

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "Continue"
}
```

##### "承認状態の確認" のブロック応答

**承認状態の確認** API エンドポイントは、次の場合にブロック応答を返す必要があります。

- ユーザー承認が保留されている。
- ユーザーが拒否され、再度承認を要求することができない。

ブロック応答の例は次のとおりです。

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "ShowBlockPage",
    "userMessage": "Your access request is already processing. You'll be notified when your request has been approved.",
}
```

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "ShowBlockPage",
    "userMessage": "Your sign up request has been denied. Please contact an administrator if you believe this is an error",
}
```

#### "要求の承認" API コネクタの要求と応答

API によって受信された "要求の承認" API コネクタからの HTTP 要求の例:

```http
POST <API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "identities": [ // Sent for Google, Facebook, and Email One Time Passcode identity providers 
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "givenName":"John",
 "surname":"Smith",
 "jobTitle":"Supplier",
 "streetAddress":"1000 Microsoft Way",
 "city":"Seattle",
 "postalCode": "12345",
 "state":"Washington",
 "country":"United States",
 "extension_<extensions-app-id>_CustomAttribute1": "custom attribute value",
 "extension_<extensions-app-id>_CustomAttribute2": "custom attribute value",
 "ui_locales":"en-US"
}
```

API に送信される正確な要求は、ユーザーから収集される情報または ID プロバイダーによって提供される情報によって異なります。

##### "要求の承認" の継続応答

**要求承認** API エンドポイントは、次の場合に継続応答を返す必要があります。

- ユーザーは ***自動的に承認できます***。

継続応答の例:

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "Continue"
}
```

重要

継続応答を受信すると、Microsoft Entra ID によってユーザー アカウントが作成され、そのユーザーがアプリケーションに送られます。

##### "要求の承認" のブロック応答

**要求承認** API エンドポイントは、次の場合にブロック応答を返す必要があります。

- ユーザー承認要求が作成されて現在保留になっている。
- ユーザー承認要求が自動的に拒否された。

ブロック応答の例は次のとおりです。

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "ShowBlockPage",
    "userMessage": "Your account is now waiting for approval. You'll be notified when your request has been approved.",
}
```

```http
HTTP/1.1 200 OK
Content-type: application/json

{
    "version": "1.0.0",
    "action": "ShowBlockPage",
    "userMessage": "Your sign up request has been denied. Please contact an administrator if you believe this is an error",
}
```

応答内の `userMessage` がユーザーに表示されます。次に例を示します。

[Image: 承認待ちのページの例]

### 手動承認後のユーザー アカウントの作成

カスタム承認システムは、手動承認を取得した後、[Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/azuread-users-concept-overview) を使用して[ユーザー](https://learn.microsoft.com/ja-jp/graph/use-the-api) アカウントを作成します。 承認システムがユーザー アカウントをプロビジョニングする方法は、ユーザーによって使用された ID プロバイダーによって異なります。

#### Google または Facebook のフェデレーション ユーザーおよび電子メール ワンタイム パスコードの場合

重要

この方法を使用するには、承認システムは、`identities`、`identities[0]`、および `identities[0].issuer` が存在し、`identities[0].issuer` が 'facebook'、'google'、または 'mail' に一致することを明示的に確認する必要があります。

ユーザーが Google または Facebook アカウントでサインインした場合、またはワンタイム パスコードを電子メールで送信する場合は、 [ユーザー作成 API](https://learn.microsoft.com/ja-jp/graph/api/user-post-users?tabs=http) を使用できます。

1. 承認システムはユーザー フローから HTTP 要求を受信します。

```http
POST <Approvals-API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@outlook.com",
 "identities": [
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "city": "Redmond",
 "extension_<extensions-app-id>_CustomAttribute": "custom attribute value",
 "ui_locales":"en-US"
}
```

1. 承認システムは、Microsoft Graph を使用してユーザー アカウントを作成します。

```http
POST https://graph.microsoft.com/v1.0/users
Content-type: application/json

{
 "userPrincipalName": "johnsmith_outlook.com#EXT@contoso.onmicrosoft.com",
 "accountEnabled": true,
 "mail": "johnsmith@outlook.com",
 "userType": "Guest",
 "identities": [
     {
     "signInType":"federated",
     "issuer":"facebook.com",
     "issuerAssignedId":"0123456789"
     }
 ],
 "displayName": "John Smith",
 "city": "Redmond",
 "extension_<extensions-app-id>_CustomAttribute": "custom attribute value"
}
```

| パラメーター | 必須 | 説明 |
| --- | --- | --- |
| userPrincipalName | あり | API に送信された `email` 要求を取得し、`@` 文字を `_` に置き換え、これを `#EXT@<tenant-name>.onmicrosoft.com` の先頭に追加することによって生成できます。 |
| accountEnabled | あり | `true` に設定する必要があります。 |
| メール | あり | API に送信される `email` 要求と同じです。 |
| ユーザータイプ | あり | `Guest`である必要があります。 このユーザーをゲスト ユーザーとして指定します。 |
| ID | あり | フェデレーション ID 情報。 |
| &lt;その他の組み込み属性&gt; | いいえ | `displayName`、`city` などの他の組み込み属性。 パラメーター名は、API コネクタによって送信されるパラメーターと同じです。 |
| &lt;extension\_{extensions-app-id}\_CustomAttribute&gt; | いいえ | ユーザーに関するカスタム属性。 パラメーター名は、API コネクタによって送信されるパラメーターと同じです。 |

#### フェデレーションされた Microsoft Entra ユーザーまたは Microsoft アカウントユーザーの場合

ユーザーがフェデレーション Microsoft Entra アカウントまたは Microsoft アカウントでサインインする場合は、 [招待 API を](https://learn.microsoft.com/ja-jp/graph/api/invitation-post) 使用してユーザーを作成し、必要に応じて [ユーザー更新 API](https://learn.microsoft.com/ja-jp/graph/api/user-update) を使用してユーザーに属性を割り当てる必要があります。

1. 承認システムはユーザー フローから HTTP 要求を受信します。

```http
POST <Approvals-API-endpoint>
Content-type: application/json

{
 "email": "johnsmith@fabrikam.onmicrosoft.com",
 "displayName": "John Smith",
 "city": "Redmond",
 "extension_<extensions-app-id>_CustomAttribute": "custom attribute value",
 "ui_locales":"en-US"
}
```

1. 承認システムは、API コネクタによって提供される `email` を使用して招待を作成します。

```http
POST https://graph.microsoft.com/v1.0/invitations
Content-type: application/json

{
    "invitedUserEmailAddress": "johnsmith@fabrikam.onmicrosoft.com",
    "inviteRedirectUrl" : "https://myapp.com"
}
```

応答の例:

```http
HTTP/1.1 201 OK
Content-type: application/json

{
    ...
    "invitedUser": {
        "id": "<generated-user-guid>"
    }
}
```

1. 承認システムは、招待されたユーザーの ID を使用して、収集されたユーザー属性でユーザーのアカウントを更新します (省略可能)。

```http
PATCH https://graph.microsoft.com/v1.0/users/<generated-user-guid>
Content-type: application/json

{
    "displayName": "John Smith",
    "city": "Redmond",
    "extension_<extensions-app-id>_AttributeName": "custom attribute value"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-sign-up-overview"} -->
## セルフサービス サインアップ - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview
- Summary: Microsoft Entra External ID のセルフサービス サインアップを有効にする方法について説明します。 外部ユーザーが自分でアプリケーションにサインアップし、サインアップ エクスペリエンスをカスタマイズし、ユーザー フローを管理できるようにします。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

セルフサービス サインアップは、外部 ID の従業員と顧客シナリオに不可欠な機能です。 これは、パートナーやコンシューマー、その他の外部ユーザーが、ユーザーの介入なしにサインアップしてアプリにアクセスするための円滑な方法を提供します。

- B2B コラボレーション シナリオでは、共有するアプリケーションにアクセスする必要があるユーザーが必ずしも事前にわかっているとは限りません。 セルフサービス サインアップを有効にすることで、個人に招待を直接送信する代わりに、外部ユーザーが自分で特定のアプリケーションにサインアップするようにできます。 方法については、「[B2B コラボレーションのためのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow)」を参照してください。
- 顧客 ID とアクセス管理 (CIAM) のシナリオでは、コンシューマー向けに構築したアプリに、セルフサービス サインアップ エクスペリエンスを追加することが重要です。 これを行うには、セルフサービス サインアップ ユーザー フローを構成します。 「[カスタマー エクスペリエンスの計画](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-planning-your-solution)」、または「[顧客向けのサインアップとサインインのユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)」を参照してください。

どちらのシナリオでも、外観をカスタマイズしてソーシャル ID プロバイダーでサインインを提供し、サインアップ プロセス中にユーザーに関する情報を収集することで、パーソナライズされたサインアップ エクスペリエンスを作成できます。

注

組織によって構築されたアプリにユーザー フローを関連付けることができます。 ユーザー フローは、SharePoint や Teams などの Microsoft アプリには使用できません。

### セルフサービス サインアップのユーザー フロー

セルフサービス サインアップ のユーザー フローでは、外部ユーザーに提供するアプリケーションのサインアップ エクスペリエンスを作成します。 ユーザー フローの設定を構成して、ユーザーがアプリケーションにサインアップする方法を制御できます。

- サインインに使用するアカウントの種類 (Facebook などのソーシャル アカウント、または Microsoft Entra アカウント)
- ユーザー サインアップから収集する属性 (名、郵便番号、居住国/地域など)

ユーザーは、Web、モバイル、デスクトップ、またはシングルページ アプリケーション (SPA) を使用して、アプリケーションにサインインできます。 アプリケーションは、ユーザー フローによって提供されるエンドポイントに対する認可要求を開始します。 ユーザー フローによって、ユーザーのエクスペリエンスが定義および制御されます。 ユーザーがサインアップ ユーザー フローが完了すると、Microsoft Entra ID によってトークンが生成され、ユーザーはアプリケーションにリダイレクトされます。 サインアップが完了すると、ディレクトリ内のユーザーに対してアカウントがプロビジョニングされます。 複数のアプリケーションで同じユーザー フローを使用できます。

### セルフサービス サインアップの例

次の B2B コラボレーションの例は、ゲスト ユーザー向けのセルフサービス サインアップ機能を示しています。 Woodgrove のパートナーが Woodgrove アプリを開きます。 ユーザーがサプライヤー アカウントにサインアップすることを決定して、サプライヤー アカウントの要求を選択すると、セルフサービス サインアップのフローが開始されます。

[Image: セルフサービス サインアップの開始ページの例]

ユーザーは、選択した電子メールを使用してサインアップを行います。

[Image: Facebook を選択してサインインする例]

Microsoft Entra ID により、パートナーの Facebook アカウントを使用して Woodgrove との関係が作成され、サインアップした後にユーザーの新しいゲスト アカウントが作成されます。

Woodgrove は、氏名、勤務先名、ビジネス登録コード、電話番号など、ユーザーの詳細を知りたいと考えています。

[Image: ユーザーのサインアップ属性を示す例]

ユーザーは情報を入力し、サインアップ フローを続行して、必要なリソースにアクセスできるようになります。

[Image: サインインしたユーザーを示す例]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-sign-up-secure-api-connector"} -->
## Microsoft Entra External ID セルフサービス サインアップのユーザー フローで API コネクタとして使用される API をセキュリティで保護する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-secure-api-connector
- Summary: セルフサービス サインアップのユーザー フローで API コネクタとして使用されるカスタム RESTful API をセキュリティで保護します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra External ID セルフサービス サインアップのユーザー フロー内で REST API を統合する場合は、認証を使用して REST API エンドポイントを保護する必要があります。 REST API 認証により、Microsoft Entra ID などの適切な資格情報を備えたサービスだけが REST API エンドポイントを呼び出すことができます。 この記事では、REST API をセキュリティで保護する方法について説明します。

### 必須コンポーネント

「 [チュートリアル: サインアップ ユーザー フロー ガイドに API コネクタを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-add-api-connector) 」の手順を完了します。

API エンドポイントを保護するには、HTTP 基本認証または HTTPS クライアント証明書認証を使用します。 どちらの場合も、API エンドポイントを呼び出すときに Microsoft Entra ID によって使用される資格情報を指定します。 次に、API エンドポイントは資格情報を確認し、承認の決定を行います。

### HTTP 基本認証

HTTP 基本認証は [RFC 2617](https://tools.ietf.org/html/rfc2617) で定義されています。 基本認証は、次のように動作します。Microsoft Entra ID によって、クライアントの資格情報 (`username` と `password`) が `Authorization` ヘッダーに含まれた HTTP 要求が送信されます。 資格情報は、Base64 でエンコードされた文字列 `username:password` として書式設定されます。 その後、お使いの API によってこれらの値がチェックされ、他の承認決定が実行されます。

HTTP 基本認証を使用して API コネクタを構成するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**外部ID**&gt;**概要** に移動します。
3. **[すべての API コネクタ**] を選択し、構成する **API コネクタ**を選択します。
4. **[認証の種類] で** 、[**基本**] を選択します。
5. REST API エンドポイントの **ユーザー名**と **パスワード** を指定します。 [Image: API コネクタの基本的な認証構成のスクリーンショット。]
6. **[保存] を選択します**。

### HTTPS クライアント証明書認証

クライアント証明書認証は、相互証明書ベースの認証です。 クライアントである Microsoft Entra ID は、SSL ハンドシェイクの一部として ID を証明するクライアント証明書をサーバーに提供します。 お使いの API によって、証明書が有効なクライアント (Microsoft Entra ID など) に属していることが確認され、承認の決定が実行されます。 クライアント証明書は、X.509 デジタル証明書です。

重要

運用環境では、この証明書は証明機関によって署名されている必要があります。

#### 証明書を作成する

##### オプション 1: Azure Key Vault を使用する (推奨)

証明書を作成するには、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/create-certificate) を使用できます。このコンテナーには、自己署名証明書のオプションと、署名された証明書の証明書発行者プロバイダーとの統合が含まれています。 推奨設定には次が含まれます。

- **件名**: `CN=<yourapiname>.<tenantname>.onmicrosoft.com`
- **コンテンツ タイプ**: `PKCS #12`
- **有効期間の種類**: `Email all contacts at a given percentage lifetime` または `Email all contacts a given number of days before expiry`
- **キーの種類**: `RSA`
- **キー サイズ**: `2048`
- **エクスポート可能な秘密キー**: `Yes` ( `.pfx` ファイルをエクスポートできるようにするため)

その後、 [証明書をエクスポート](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/how-to-export-certificate)できます。

##### オプション 2: PowerShell を使用して自己署名証明書を準備する

証明書をまだ持っていない場合は、自己署名証明書を使用できます。 自己署名証明書は、証明機関 (CA) によって署名されていないセキュリティ証明書であり、CA によって署名された証明書のセキュリティ保証を提供するものではありません。

## [ウィンドウズ](#tab/windows)
Windows では、PowerShell の [New-SelfSignedCertificate](https://learn.microsoft.com/ja-jp/powershell/module/pki/new-selfsignedcertificate) コマンドレットを使用して証明書を生成します。

1. この PowerShell コマンドを実行して、自己署名証明書を生成します。 `-Subject` などのアプリケーションと Azure AD B2C のテナント名に合わせて `contosowebapp.contoso.onmicrosoft.com` 引数を変更します。 また、証明書に別の有効期限を指定するように `-NotAfter` 日付を調整することもできます。

    ```PowerShell
    New-SelfSignedCertificate `
        -KeyExportPolicy Exportable `
        -Subject "CN=yourappname.yourtenant.onmicrosoft.com" `
        -KeyAlgorithm RSA `
        -KeyLength 2048 `
        -KeyUsage DigitalSignature `
        -NotAfter (Get-Date).AddMonths(12) `
        -CertStoreLocation "Cert:\CurrentUser\My"
    ```
2. Windows コンピューターで、[**ユーザー証明書の管理**] を検索して選択します
3. [ **証明書 - 現在のユーザー**] で、[ **個人用**&gt;**Certificates**&gt;*yourappname.yourtenant.onmicrosoft.com* を選択します。
4. 証明書を選択し、 **アクション**&gt;**すべてのタスク**&gt;**Export** を選択します。
5. [**次へ**&gt;次へ] を選択し**、秘密キーをエクスポート**します&gt;**次へ**。
6. [ **ファイル形式のエクスポート**] の既定値をそのまま使用し、[ **次へ**] を選択します。
7. **[パスワード**] オプションを有効にし、証明書のパスワードを入力して、[**次へ**] を選択します。
8. 証明書を保存する場所を指定するには、[ **参照** ] を選択し、任意のディレクトリに移動します。
9. [ **名前を付けて保存** ] ウィンドウで、 **ファイル名**を入力し、[保存] を選択 **します**。
10. [ **次へ**&gt;**完了] を選択**します。

Azure AD B2C で .pfx ファイルのパスワードを受け入れるには、Windows 証明書ストアのエクスポート ユーティリティで、AES256-SHA256 ではなく、TripleDES-SHA1 オプションを使用してパスワードを暗号化する必要があります。

## [macOS](#tab/macos)
macOS では、キーチェーン アクセスの [証明書アシスタント](https://support.apple.com/guide/keychain-access/aside/glosa3ed0609/11.0/mac/11.0) を使用して証明書を生成します。

1. Mac 上の [キーチェーン アクセスで自己署名証明書を作成](https://support.apple.com/guide/keychain-access/kyca8916/mac)する方法の手順に従います。
2. Mac 上のキーチェーン アクセス アプリで、作成した証明書を選択します。
3. [**ファイル**] &gt;**[アイテムのエクスポート] を選択します**。
4. 証明書を保存するファイル名を選択します。 例: **自己署名証明書.p12**。
5. **[ファイル形式**] で、[**Personal Information Exchange (.p12)]** を選択します。
6. **[保存] を選択します**。
7. [パスワード] ボックスと [**確認**] ボックスに**パスワード**を入力します。
8. ファイル拡張子を .pfx に置き換えます。 例: **自己署名証明書.pfx**。

---

#### API コネクタを構成する

クライアント証明書認証を使用して API コネクタを構成するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**外部ID**&gt;**概要** に移動します。
3. **[すべての API コネクタ**] を選択し、構成する **API コネクタ**を選択します。
4. **[認証の種類] で** [**証明書**] を選択します。
5. [ **証明書のアップロード** ] ボックスで、秘密キーを含む証明書の .pfx ファイルを選択します。
6. [ **パスワードの入力** ] ボックスに、証明書のパスワードを入力します。 [Image: API コネクタの証明書認証構成のスクリーンショット。]
7. **[保存] を選択します**。

#### 承認の決定を実行する

API エンドポイントを保護するために、API では、送信されたクライアント証明書に基づいて承認が実装される必要があります。 Azure App Service と Azure Functions については、[API コードから証明書](https://learn.microsoft.com/ja-jp/azure/app-service/app-service-web-configure-tls-mutual-auth)を有効にして検証する方法については、*TLS 相互認証の構成*に関するページを参照してください。 または、任意の API サービスの前のレイヤーとして Azure API Management を使用して、 [クライアント証明書のプロパティ](https://learn.microsoft.com/ja-jp/azure/api-management/api-management-howto-mutual-certificates-for-clients) を目的の値と照合することもできます。

#### 証明書を書き換える

証明書の有効期限が切れたときのアラーム アラートを設定することをお勧めします。 新しい証明書を生成し、使用されている証明書の有効期限が切れそうになったら、この記事の手順を繰り返す必要があります。 新しい証明書の使用を "ロール" するために、新しい証明書がデプロイされている間、一時的に、お使いの API サービスで引き続き古い証明書と新しい証明書を受け入れることができます。

既存の API コネクタに新しい証明書をアップロードするには、API **コネクタで API** コネクタを選択し、[ **新しい証明書のアップロード**] を選択します。 Microsoft Entra ID は、有効期限が切れていない、および開始日が経過した、最近アップロードされた証明書を自動的に使用します。

[Image: 新しい証明書が既に存在する場合のスクリーンショット。]

### API キー認証

一部のサービスは、"API キー" メカニズムを使用して、呼び出し元に HTTP ヘッダーまたは HTTP クエリ パラメーターとして一意のキーを含めることを要求することにより、開発中に HTTP エンドポイントへのアクセスを難読化します。 [Azure Functions](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-bindings-http-webhook-trigger#authorization-keys) の場合は、API コネクタの`code` にクエリ パラメーターとしてを含めます。 たとえば、`https://contoso.azurewebsites.net/api/endpoint`**`?code=0123456789`** です。

運用環境では、このメカニズムを単独で使用しないでください。 そのため、基本認証または証明書認証の構成は常に必要です。 開発上の目的により、いずれの認証方法も実装しない場合 (推奨されません)、API コネクタの構成で "基本" 認証を選択し、適切な承認を実装する間、API が無視できる一時的な値を `username` と `password` に使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/self-service-sign-up-user-flow"} -->
## B2B ゲスト サインインを追加する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow
- Summary: 作成するアプリのサインアップとサインインのユーザー フローを作成します。 外部 ID を持つユーザーは、サインアップ、ユーザー属性の送信、B2B Collaboration ゲスト アカウントの作成を行うことができます。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ヒント

この記事の対象は、従業員テナントでの B2B コラボレーションのユーザー フローです。 外部テナントの詳細については、「 [サインアップとサインインのユーザー フローの作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)」を参照してください。

構築するアプリケーションのために、ユーザーがアプリにサインアップして新しいゲスト アカウントを作成できるようにするユーザー フローを作成できます。 セルフサービス サインアップ ユーザー フローでは、サインアップ時にユーザーが従う一連の手順、使用を許可する [ID プロバイダー](https://learn.microsoft.com/ja-jp/entra/external-id/identity-providers) 、および収集するユーザー属性を定義します。 1 つのユーザー フローに、1 つ以上のアプリケーションを関連付けることができます。

注

組織によって構築されたアプリにユーザー フローを関連付けることができます。 ユーザー フローは、SharePoint や Teams などの Microsoft アプリには使用できません。

### 前提条件

開始する前に、ID プロバイダーを追加し、カスタム属性を定義することが必要になる場合があります。

#### ID プロバイダーを追加する (省略可能)

Microsoft Entra ID は、セルフサービス サインアップ用の既定の ID プロバイダーです。 つまり、ユーザーは既定で Microsoft Entra アカウントでサインアップできます。 セルフサービス サインアップのユーザー フローに、Google や Facebook などのソーシャル ID プロバイダー、Microsoft アカウント、メールのワンタイム パスコード機能を含めることもできます。 詳細と例については、次の記事をご覧ください。

- [ソーシャル ID プロバイダーの一覧に Google を追加する](https://learn.microsoft.com/ja-jp/entra/external-id/google-federation)
- [ソーシャル ID プロバイダーの一覧に Facebook を追加する](https://learn.microsoft.com/ja-jp/entra/external-id/facebook-federation)
- [ID プロバイダーとして Microsoft アカウントを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/microsoft-account)
- [電子メール ワンタイム パスコード認証](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)

#### カスタム属性を定義する (省略可能)

ユーザー属性は、セルフサービス サインアップ時にユーザーから収集される値です。 Microsoft Entra External ID には組み込みで一連の属性が付属していますが、ユーザー フローで使用するカスタム属性を作成することもできます。 また、Microsoft Graph API を使用してこれらの属性を読み書きすることもできます。 [ユーザー フローのカスタム属性の定義を](https://learn.microsoft.com/ja-jp/entra/external-id/user-flow-add-custom-attributes)参照してください。

### テナントのセルフサービス サインアップを有効にする

セルフサービス サインアップのユーザー フローをアプリケーションに追加する前に、テナントに対してこの機能を有効にする必要があります。 その後、コントロールを使用できるようになり、これによってユーザー フローをアプリケーションに関連付けることができます。

注

この設定は、Microsoft Graph API の [authenticationFlowsPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/authenticationflowspolicy?view=graph-rest-1.0&preserve-view=true) リソースの種類を使用して構成することもできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**外部 ID**&gt;**外部コラボレーション設定**に移動します。
3. [ **ユーザー フローによるゲスト セルフサービス サインアップを有効にする]** トグルを **[はい**] に設定します。

    [Image: [ゲストセルフサービスサインアップを有効にする] トグルのスクリーンショット。]
4. **[保存] を選択します**。

### セルフサービス サインアップのユーザー フローを作成する

次に、セルフサービス サインアップのユーザー フローを作成し、アプリケーションに追加します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**External Identities**&gt;**ユーザーフロー**に移動し、[**新しいユーザーフロー**] を選択します。

    [Image: 新しいユーザー フロー ボタンのスクリーンショット。]
3. [ **作成** ] ページで、ユーザー フローの名前を入力 **します** 。 名前の先頭に B2X\_1\_ が自動的 **に付けられます**。
4. **ID プロバイダー**の一覧で、外部ユーザーがアプリケーションへのログインに使用できる 1 つ以上の ID プロバイダーを選択します。 (ID プロバイダーを追加する方法については、この記事の前半で *始める前* に参照してください)。
5. [ **ユーザー属性**] で、ユーザーから収集する属性を選択します。 その他の属性については、[ **さらに表示**] を選択します。 たとえば、[ **詳細を表示**] を選択し、[ **国/地域**]、[ **表示名]**、[郵便番号] の属性と要求を選択 **します**。 [ **OK] を選択します**。

    [Image: 新しいユーザー フロー作成ページのスクリーンショット。]

    注

    初回のみ、ユーザーの新規登録時に属性を収集できます。 ユーザーがサインアップした後、ユーザー フローを変更した場合でも、属性情報の収集を求めるメッセージは表示されなくなります。
6. **作成**を選択します。
7. 新しいユーザー フローがユーザー **フロー** の一覧に表示されます。 必要に応じて、ページを更新してください。

### 属性コレクション フォームのレイアウトを選択する

サインアップ ページに属性を表示する順序を選択できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**外部 ID**&gt;**ユーザーフロー**を参照します。
3. 一覧から、セルフサービス サインアップのユーザー フローを選択します。
4. [ **カスタマイズ**] で、[ **ページ レイアウト**] を選択します。
5. 収集することを選択した属性が一覧表示されます。 表示順序を変更するには、属性を選択し、[ **上へ移動**]、[ **下へ移動**]、[ **上へ移動**]、または **[下へ移動**] を選択します。
6. **[保存] を選択します**。

### セルフサービス サインアップのユーザー フローにアプリケーションを追加する

これで、アプリケーションをユーザー フローに関連付けて、このようなアプリケーションにサインアップできるようになります。 関連付けられているアプリケーションにアクセスする新しいユーザーには、新しいセルフサービス サインアップ エクスペリエンスが表示されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**External Identities**&gt;**ユーザーフロー**に移動します
3. 一覧から、セルフサービス サインアップのユーザー フローを選択します。
4. 左側のメニューの [ **使用**] で、[ **アプリケーション**] を選択します。
5. [ **アプリケーションの追加] を選択します**。

    [Image: ユーザー フローにアプリケーションを追加するスクリーンショット。]
6. 一覧からアプリケーションを選択します。 または、検索ボックスを使用してアプリケーションを検索し、それを選択します。
7. **選択**を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/tenant-configurations"} -->
## テナント構成 - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations
- Summary: 従業員と外部テナントの違いなど、Microsoft Entra External ID のテナント構成について説明します。

*テナント*は、Microsoft Entra ID 専用および信頼されたインスタンスです。 これには、登録済みのアプリやユーザーのディレクトリなど、組織のリソースが含まれています。 テナントを構成する方法は、組織がテナントを使用する方法と、管理するリソースに応じて 2 とおりあります。

- *従業員*テナント構成は、従業員、社内ビジネス アプリ、およびその他の組織リソース向けです。 外部のビジネス パートナーとゲストを従業員テナントに招待できます。
- *外部*テナント構成は、コンシューマーまたはビジネスユーザーにアプリを発行する Microsoft Entra 外部 ID シナリオ専用です。 [外部テナントの外部 ID についてさらに知る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/overview-customers-ciam)。

各テナント構成は、組織外のユーザーと連携するための異なるシナリオを表します。

[Image: 外部 ID テナントの構成を示す図。]

### 従業員テナント

従業員テナントは、1 つの組織を表します。 これを使用して、従業員、ビジネス アプリ、およびその他の内部リソースを管理します。 Microsoft Entra ID を使用したことがあれば、すでに職場テナントを知っていることでしょう。 これは、組織が Microsoft Azure、Microsoft Intune、Microsoft 365 などの Microsoft クラウド サービス サブスクリプションにサインアップしたときに自動的に作成される標準テナントです。

従業員テナントでは、外部 ID 機能である [B2B コラボレーション](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)を使用して、従業員は外部のビジネス パートナーやゲストと共同作業することができます。

Microsoft Entra 管理センターまたは Azure portal のいずれかで、追加の従業員テナントを作成できます。

### 外部テナント

外部 ID を使用してアプリに顧客の ID 管理とアクセス管理 (CIAM) を追加する場合は、*外部*構成で新しいテナントを作成します。 このテナントは従業員テナントとは別個のものであり、分離しています。 また、Microsoft Entra の標準的なテナント モデルに従っていますが、コンシューマーとビジネス顧客のシナリオに合わせて構成されています。

外部テナントは、アプリの登録、サインアップとサインインのユーザー フローの作成、アプリのユーザーの管理を行う場所です。 アプリにサインアップしたコンシューマーとビジネス顧客はテナント ディレクトリに追加されますが、[制限付きの既定のアクセス許可](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions)が付与されます。

#### 外部テナントの作成が必要なタイミング

コンシューマーまたはビジネスのお客様向けのアプリに外部 ID を使用する予定の場合、最初に作成する必要があるリソースは、外部構成を持つ新しいテナントです。

外部テナントは、次の 2 つの方法で作成できます。

- Azure サブスクリプションが既にある場合は、Microsoft Entra 管理センターで[新しいテナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-customer-tenant-portal)できます。 テナントを作成するときに、外部構成を選択します。 従業員テナントの作成のみをサポートする Azure portal を使用して外部テナントを作成することはできません。
- まだ Microsoft Entra テナントを持っていなくても、外部テナントで外部 ID 機能を試したい場合は、get-started エクスペリエンスを使用して無料試用版を開始することをお勧めします。

テナントを作成するときに、正しい地理的な場所とドメイン名を設定できます。 現在 Azure Active Directory B2C (Azure AD B2C) を使用している場合、新しい従業員と顧客のテナント モデルは、既存の Azure AD B2C テナントには影響しません。

Von Bedeutung

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、FAQ で [Azure AD B2C を引き続き購入できますか](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) ? を参照してください。

### 従業員と外部テナントの比較

従業員テナントと外部テナントは基になる同じ Microsoft Entra プラットフォーム上に構築されていますが、いくつかの機能の違いがあります。 テナントの機能の詳細な比較については、「 [従業員と外部テナントでサポートされる機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/tenant-restrictions-migration"} -->
## テナント制限の計画 v1 テナント制限への移行 v2 - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-migration
- Summary: ユーザー、グループ、アプリケーションのテナント レベルの制限と制御、およびクラウドベースのポータルでのポリシー管理について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

管理者は、[テナント制限 v1](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions) を使用して、ネットワーク上の外部テナントへのユーザー アクセスを制御します。 ただし、テナント間アクセス設定 [を使用するテナント制限 v2](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2) では、テナント レベルの制限が追加されます。 テナント制限 v2 では、個々のユーザー、グループ、アプリケーションの制御など、細分性も高くなります。

テナント制限 v2 は、ポリシー管理をネットワーク プロキシからクラウドベースのポータルに移動します。 プロキシ ヘッダーのサイズ制限により、組織がターゲットテナントの最大数に達しなくなりました。

テナント制限 v1 からテナント制限 v2 への移行は、その他のライセンス要件のない 1 回限りのプロセスです。 移行を計画する際に、ネットワーク チームと ID チームの利害関係者を含めます。

### 前提条件

- テナント制限 v1 ヘッダーを挿入するプロキシへの管理者アクセス。 プロキシは、オンプレミスでもクラウドベースのサービスからでもかまいません。
- [Microsoft Entra ID P1 または P2](https://learn.microsoft.com/ja-jp/entra/fundamentals/get-started-premium) ライセンス。
- 移行の実現可能性の検証。 [テナント制限 v2 については、サポートされていないシナリオを](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#unsupported-scenarios)参照してください。

### 必要なロール

このセクションでは、デプロイに必要な最小限の権限ロールを示します。 セキュリティ管理者ロールを使用するか、 `Microsoft.directory/crossTenantAccessPolicy/`で少なくとも次のアクセス許可を持つカスタム ロールを使用します。

- `Standard/read`
- `Partners/standard/read`
- `Default/standard/read`
- `Basic/update`
- `Default/tenantRestrictions/update`
- `Partners/tenantRestrictions/update`
- `Partners/create`
- `Partners/b2bCollaboration/update`
- `Default/b2bCollaboration/update`

### 新しいテナント制限ポリシーを作成して指定する

プロキシが挿入している現在のヘッダー文字列を取得します。 現在のポリシーを評価し、不要なテナント ID または許可されている宛先を削除します。 評価後、外部テナント ID または外部ドメイン、あるいはその両方の一覧を作成します。

移行用のテナント間アクセス設定とテナント制限 v2 ポリシーを構成します。 テナント間アクセスの送信設定は、内部 ID がアクセスするテナントを定義します。 テナント間アクセス設定では、テナント制限 v2 によって、他の外部 ID がマネージド ネットワーク上にある間にアクセスするテナントが定義されます。

### 技術的な考慮事項

テナント間アクセスの送信設定を構成すると、ポリシーは 1 時間以内に有効になり、テナント制限 v1 ポリシーに加えて評価されます。 テナント間アクセス設定とテナント制限 v1 が評価され、より制限の厳しいオプションが適用されます。

ユーザーに悪影響を与えないようにするには、新しいポリシーでテナント制限 v1 ポリシーを可能な限りミラー化します。 クロステナント アクセス設定で構成するテナント制限 v2 ポリシーは、プロキシを新しいヘッダーで更新した後に有効になります。

次のセクションでは、一般的なシナリオに合った移行と構成の管理を設定します。 このガイダンスを使用して、組織に必要なポリシーを作成します。

#### 特定の外部テナントへのアクセスを内部 ID だけに許可する

従業員などの内部 ID がマネージド ネットワーク上の特定の外部テナントにアクセスすることを許可します。 内部 ID の許可リストにないテナントへのアクセスをブロックします。 請負業者やベンダーなどの外部 ID による外部テナントへのアクセスをすべてブロックします。

1. **テナント間アクセス設定の** [**組織設定**] タブで、[各ドメインまたはテナントを組織として追加](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#add-an-organization)します。
2. すべてのユーザーとグループを許可し、すべてのアプリケーションを許可するには、追加された組織ごとに、 [企業間 (B2B) コラボレーションの送信アクセスを構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#modify-outbound-access-settings)します。

    [Image: [クロステナント アクセス設定] の下の組織設定のタブのスクリーンショット。]
3. すべてのユーザーとグループ、および B2B コラボレーションのすべてのアプリケーションをブロックするには、 [テナント間アクセスの既定の送信設定を構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#configure-default-settings)します。 このアクションは、手順 1 で追加しなかったテナントにのみ適用されます。

    [Image: [クロステナント アクセス設定] の既定の設定のタブのスクリーンショット。]
4. **テナント制限の**既定値で、ポリシー ID を作成します (まだ作成していない場合)。 次 [に、すべてのユーザー、グループ、および外部アプリケーションをブロックするようにポリシーを構成します](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#configure-a-server-side-cloud-policy-for-tenant-restrictions-v2)。 このアクションは、手順 1 で追加しなかったテナントにのみ適用されます。

    [Image: テナント制限の既定値のスクリーンショット。]

#### 特定の外部テナントへのアクセスを内部 ID と外部 ID に許可する

従業員などの内部 ID と、請負業者やベンダーなどの外部 ID が、マネージド ネットワーク上の特定の外部テナントにアクセスできるようにします。 すべての ID の許可リストにないテナントへのアクセスをブロックします。

1. **テナント間アクセス設定の** [**組織設定**] タブで、[各ドメインまたはテナント ID を組織として追加](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#add-an-organization)します。
2. 追加された組織ごとに、内部 ID を有効にするには、すべてのユーザー、グループ、およびアプリケーションを許可するように [B2B コラボレーションの送信アクセスを構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#modify-outbound-access-settings) します。
3. 追加された組織ごとに、外部 ID を有効にするには、すべてのユーザー、グループ、およびアプリケーションを許可するように [組織のテナント制限を構成](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#step-2-configure-tenant-restrictions-v2-for-specific-partners) します。

    [Image: [組織の設定] の下の送信アクセスとテナント制限の詳細のスクリーンショット。]
4. B2B コラボレーションのすべてのユーザー、グループ、アプリケーションをブロックするには、 [テナント間アクセスの既定の送信設定を構成](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#configure-default-settings)します。 このアクションは、手順 1 で追加しなかったテナントにのみ適用されます。

    [Image: 既定の設定の下の送信アクセス設定のスクリーンショット。]
5. **テナント制限の**既定値で、ポリシー ID を作成します (まだ作成していない場合)。 次 [に、すべてのユーザー、グループ、および外部アプリケーションをブロックするようにポリシーを構成します](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#configure-a-server-side-cloud-policy-for-tenant-restrictions-v2)。 このアクションは、手順 1 で追加しなかったテナントにのみ適用されます。

    [Image: 外部ユーザーとグループ、および外部アプリケーションがブロックされているテナント制限のスクリーンショット。]

注

- コンシューマー Microsoft アカウントを対象にするには、テナント ID: `9188040d-6c67-4c5b-b112-36a304b66dad`を持つ組織を追加します。
- テナント制限 v2 ポリシーは作成されますが、有効ではありません。

### テナント制限 v2 を有効にする

[テナント ID とポリシー ID の値を使用して](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2#option-2-set-up-tenant-restrictions-v2-on-your-corporate-proxy)、新しいヘッダーを作成します。 ネットワーク プロキシを更新して、新しいヘッダーを挿入します。

新しい `sec-Restrict-Tenant-Access-Policy` ヘッダーを挿入するようにネットワーク プロキシを更新する場合は、2 つのテナント制限 v1 ヘッダー ( `Restrict-Access-To-Tenants` と `Restrict-Access-Context`) を削除します。

ヒント

- フェーズ ロールアウトでネットワーク プロキシを更新します。 現在のテナント制限 v1 のヘッダーと値を保存します。
- 潜在的な問題のナビゲートに役立つロールバック計画を作成します。

以下のいずれかのパターンを使用して、プロキシ構成を移行します。 プロキシが選択したパターンをサポートしていることを確認します。

- **テナント制限 v2 ヘッダーを使用して一度に 1 つのプロキシをアップグレード**します。このプロキシを経由するユーザーは更新されたヘッダーを受け取り、新しいポリシーが適用されます。 問題を監視します。 問題が発生しない場合は、次のプロキシを更新し、すべてのプロキシを更新するまで続行します。
- **ユーザーに基づいてヘッダーの挿入を更新**する: 一部のプロキシでは認証されたユーザーが必要であり、ユーザーとグループに基づいて挿入するヘッダーを選択する場合があります。 新しいテナント制限 v2 ヘッダーをテスト グループのユーザーにロールアウトします。 問題を監視します。 問題が発生しない場合は、トラフィックの 100% がスコープ内になるまで、段階的にユーザーを追加します。
- **新しいテナント制限 v2 ヘッダーを一度に適用するようにサービスを更新**します。このオプションはお勧めしません。

新しいヘッダーの更新をロールアウトする際には、ユーザーが経験しているのが期待される動作であることをテストして検証します。

### モニター

テナント間アクセスのテナント制限 v2 と送信設定を展開する場合は、サインイン ログを監視します。 また、 [クロステナント アクセス アクティビティ ブック](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/workbook-cross-tenant-access-activity) を使用して、ユーザーが承認されていないテナントにアクセスしていないことを確認することもできます。 これらのツールは、誰がどの外部アプリケーションにアクセスしているかを特定するのに役立ちます。

テナント間アクセスとテナント制限の送信設定を構成して、グループ メンバーシップや特定のアプリケーションに基づいて送信アクセスを制限できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/tenant-restrictions-v2"} -->
## テナント制限の構成 - Microsoft Entra ID - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2
- Summary: テナントの制限を使用して、ユーザーがネットワークと管理するデバイスで使用できる外部アカウントの種類を制御します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

注

この記事で説明する特定の機能は、プレビュー機能です。 プレビューの詳細については、「 [Microsoft Azure プレビューの追加使用条件](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)」を参照してください。

セキュリティを強化するために、ユーザーが外部アカウントを使用してネットワークまたはデバイスからサインインするときにアクセスできる内容を制限できます。 テナント*間アクセス*設定に含まれる[テナント制限](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)設定を使用すると、外部アプリへのアクセスを制御するポリシーを作成できます。

たとえば、組織内のユーザーが不明なテナントに別のアカウントを作成したとします。または、外部組織が、組織にサインインできるアカウントをユーザーに与えたとします。 テナント制限を使用すると、ユーザーがネットワークまたはデバイス上の外部アカウントでサインインしている間、一部またはすべての外部アプリを使用できないようにすることができます。

次の図は、テナント制限 v2 を使用してユーザー アクセスを禁止するために組織の例が実行する手順を示しています。

[Image: テナント制限 v2 を示す図。]

| ステップ | 説明 |
| --- | --- |
| **1** | Contoso は、テナント間アクセス設定でテナント制限を構成して、すべての外部アカウントと外部アプリをブロックします。 Contoso は、ユニバーサル テナント制限 v2 または 企業プロキシを通じてテナント制限 v2 ヘッダーを使用して強制シグナル通知を追加します。 Microsoft Entra ID は、要求にヘッダーが存在する場合に、テナント制限 v2 ポリシーを適用します。 |
| **2** | Contoso が管理するデバイスのユーザーは、不明なテナントのアカウントを使用して外部アプリにサインインしようとします。 テナント制限 v2 HTTP ヘッダー (Contoso のテナント ID とテナント制限のポリシー ID) が認証要求に追加されます。 |
| **3** | *認証プレーンの保護:* Microsoft Entra IDは Contoso のテナント制限 v2 ポリシーを適用し、認証中に外部アカウントが外部テナントにアクセスするのをブロックします。 |
| **4** | *データ プレーン保護 (プレビュー):* Microsoft Entra IDは、Microsoft Forms、SharePoint ファイル、またはMicrosoft Teams会議への匿名アクセスをブロックします。 Microsoft Entra ID は、侵入トークンを使用してリソースへのユーザー アクセスもブロックします。 |
|  |  |

テナント制限 v2 には、次の両方の保護の種類のオプションが用意されています。

- *認証プレーン保護* とは、テナント制限 v2 ポリシーを使用して、外部 ID を使用するサインインをブロックすることを指します。 たとえば、攻撃者が悪意のあるテナントにサインインできないようにすることで、悪意のある内部者が外部メールを介してデータを漏洩するのを防ぐことができます。 テナント制限 v2 での認証プレーンの保護が一般提供されています。
- *データ プレーン保護* とは、認証をバイパスする攻撃を防ぐことを意味します。 たとえば、攻撃者は、Teams 会議に匿名で参加したり、SharePoint ファイルに匿名でアクセスしたりして、悪意のあるテナントのアプリへのアクセスを許可しようとする可能性があります。 または、攻撃者が悪意のあるテナントのデバイスからアクセス トークンをコピーし、それを組織のデバイスにインポートする可能性もあります。 テナント制限 v2 でのデータ プレーン保護により、ユーザーはリソースへのアクセスの試行に対して認証を強制されます。 データ プレーン保護は、認証に失敗した場合にアクセスをブロックします。

[テナント制限 v1 は、](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions) 企業プロキシで構成されたテナント許可リストを介して認証プレーン保護を提供します。 テナント制限 v2 では、企業プロキシの有無に関係なく、きめ細かな認証とデータ プレーン保護のオプションが提供されます。 ヘッダーの挿入に会社のプロキシを使用している場合、オプションには認証プレーン保護のみが含まれます。

### テナント制限 v2 の概要

組織の [クロステナント アクセス設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)では、テナント制限 v2 ポリシーを構成できます。 ポリシーを作成した後、組織内でポリシーを適用するには、次の 3 つの方法があります。

- **ユニバーサル テナント制限**。 このオプションは、企業プロキシなしで認証プレーン保護を提供します。 [ユニバーサル テナントの制限では、](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-universal-tenant-restrictions)オペレーティング システム、ブラウザー、またはデバイスのフォーム ファクターに関係なく、Global Secure Access を使用してすべてのトラフィックにタグを付けます。 このオプションを使用すると、クライアントとリモートの両方のネットワーク接続をサポートできます。
- **認証プレーン**。 組織に会社のプロキシを展開し、Microsoft Entra ID と Microsoft アカウントへのすべてのトラフィックに 対してテナント制限 v2 シグナルを設定するようにプロキシを構成 できます。
- **Windows**。 企業所有の Windows デバイスでは、デバイスに直接テナント制限を適用することで、認証プレーンとデータ プレーンの両方の保護を適用できます。 テナントの制限は、データ パスのカバレッジとトークン侵入に対する保護を提供するために、リソース アクセス時に適用されます。 ポリシーの適用には、企業プロキシは必要ありません。 デバイスは Microsoft Entra ID で管理することも、グループ ポリシーを使用してドメインに参加して管理することもできます。

注

この記事では、Microsoft Entra 管理センターを使用してテナント制限 v2 を構成する方法について説明します。 テナント [間アクセス設定に Microsoft Graph API を](https://learn.microsoft.com/ja-jp/graph/api/resources/crosstenantaccesspolicy-overview?view=graph-rest-beta&preserve-view=true) 使用して、これらの同じテナント制限ポリシーを作成することもできます。

#### サポートされるシナリオ

テナント制限 v2 は、特定のユーザー、グループ、組織、または外部アプリにスコープを設定できます。 Windows オペレーティング システムのネットワーク スタック上に構築されたアプリは保護されます。 次のシナリオがサポートされます。

- すべての Office アプリ (すべてのバージョン/リリース チャネル)
- ユニバーサル Windows プラットフォーム (UWP) .NET アプリケーション
- Microsoft Entra ID を使用して認証を行うすべてのアプリケーション (すべての Microsoft アプリケーションと、認証に Microsoft Entra ID を使用するパートナー アプリケーションを含む) の認証プレーン保護
- SharePoint Online、Exchange Online、Microsoft Graph のデータ プレーン保護
- Forms、SharePoint Online、OneDrive、Teams の匿名アクセス保護 (フェデレーション コントロールが構成されている場合)
- Microsoft テナントまたはコンシューマー アカウントの認証とデータ プレーン保護
- グローバル セキュア アクセスでユニバーサル テナント制限を使用する場合、すべてのブラウザーとプラットフォーム
- Windows グループ ポリシー、Microsoft Edge、および Microsoft Edge のすべての Web サイトを使用する場合
- デバイス ベースの認証を使用するシナリオ (Microsoft Graph と統合されたカスタム アプリケーションを含む)
- TRv2 ヘッダーが存在する場合、Azure ExpressRouteに対するテナント制限 v2 (TRv2) の適用。
    - Global Secure Access 経由のユニバーサル テナント制限 v2 または Windows のグループ ポリシー オブジェクト (GPO) のいずれかを使用すると、クライアント側シグナリングのために TRv2 ヘッダーが自動的に追加されます。 Windows GPO シグナリングでは、認証とデータ プレーン保護の両方がサポートされます。 グローバル セキュア アクセス シグナリングでは、すべてのプラットフォームでの認証プレーン保護と、Microsoft Graphのみのデータ プレーン保護がサポートされます。
    - プロキシ ベースのシグナリングの場合、ヘッダーは認証プレーン保護でのみ挿入され、データ プレーン保護には適用されません。 ExpressRoute はネットワーク層で動作し、TLS を終了したり HTTP トラフィックを検査したりしません。ヘッダーの挿入には TLS インターセプトとアプリケーション層の処理が必要です。これは、トラフィックが ExpressRoute に入る前にプロキシまたはファイアウォールで発生する必要があります。 要求に Trv2 ヘッダーが追加されていない場合、TRv2 は適用されません。

#### サポートされていないシナリオ

- コンシューマー OneDrive アカウントへの匿名ブロック。 プロキシ レベルでこの制限を回避するには、 `https://onedrive.live.com/`をブロックします。
- ユーザーが匿名リンクまたは Microsoft Entra 以外のアカウントを使用して Slack などのパートナー アプリにアクセスする場合。
- ユーザーが Microsoft Entra ID 発行トークンを自宅のマシンから職場のマシンにコピーし、それを使用して Slack などのサードパーティ アプリにアクセスする場合。
- Microsoft アカウントのユーザーごとのテナント制限。

### テナント制限 v1 と v2 を比較する

次の表では、各バージョンの機能について比較します。

| 特徴 | テナント制限 v1 | テナント制限 v2 |
| --- | --- | --- |
| **ポリシーの適用** | 企業プロキシは、Microsoft Entra ID コントロール プレーンにテナント制限ポリシーを適用します。 | オプション:- グローバル セキュア アクセスのユニバーサル テナント制限により、すべてのプラットフォームで認証プレーンのサポートが提供されます。 - 企業プロキシ ヘッダーインジェクションでは、企業プロキシはすべてのトラフィックにテナント制限 v2 シグナルを設定します。 - Windowsデバイス管理では、認証プレーンとデータ プレーン保護の両方が提供されます。 デバイスは、Microsoft トラフィックをテナント制限ポリシーへ指示するように構成されます。 ポリシーはクラウドで適用されます。 |
| **ポリシーの適用の制限** | Microsoft Entra トラフィック許可リストにテナントを追加することで、企業プロキシを管理できます。 `Restrict-Access-To-Tenants: <allowed-tenant-list>`のヘッダー値の文字制限により、追加できるテナントの数が制限されます。 | この機能は、テナント間アクセス ポリシーのクラウド ポリシーによって管理されます。 既定のポリシーはテナント レベルで作成され、外部テナントごとにパートナー ポリシーが作成されます。 |
| **悪意のあるテナントからの要求** | Microsoft Entra ID は、悪意のあるテナント認証要求をブロックして、認証プレーンの保護を提供します。 | Microsoft Entra ID は、悪意のあるテナント認証要求をブロックして、認証プレーンの保護を提供します。 |
| **粒度** | この機能は、テナントとすべての Microsoft アカウントに限定されます。 | この機能には、テナント、ユーザー、グループ、アプリケーションの細分性が含まれます。 (ユーザー レベルの細分性は、Microsoft アカウントではサポートされていません)。 |
| **匿名アクセス** | Teams 会議とファイル共有への匿名アクセスは許可されます。 | Teams 会議への匿名アクセスはブロックされます。 匿名で共有されたリソース (リンクを持つすべてのユーザー) へのアクセスがブロックされます。 フォームへの匿名アクセスがブロックされます。 |
| **Microsoft アカウント** | この機能では、 `Restrict-MSA` ヘッダーを使用してコンシューマー アカウントへのアクセスをブロックします。 | この機能により、ID プレーンとデータ プレーンの両方で Microsoft アカウント認証を制御できます。たとえば、既定でテナント制限を適用する場合、ユーザーが自分のMicrosoft アカウントを使用して次の特定のアプリにアクセスできるようにするポリシーを作成できます。 Microsoft Learn (アプリ ID `18fbca16-2224-45f6-85b0-f7bf2b39b3f3`) または  Microsoft Enterprise Skills Initiative (アプリ ID `195e7f27-02f9-4045-9a91-cd2fa1c2af2f`)。 |
| **プロキシ管理** | Microsoft Entra トラフィック許可リストにテナントを追加することで、企業プロキシを管理できます。 | 企業プロキシでの認証プレーン保護の場合は、すべてのトラフィックにテナント制限 v2 シグナルを設定するようにプロキシを構成します。 |
| **プラットフォームのサポート** | この機能は、すべてのプラットフォームでサポートされています。 認証プレーンの保護のみを提供します。 | グローバル セキュア アクセスのユニバーサル テナント制限では、すべてのオペレーティング システム、ブラウザー、またはデバイス フォーム ファクターがサポートされています。企業プロキシ上の認証プレーン保護は、macOS、Chrome ブラウザー、および.NET アプリケーションをサポートします。Windows デバイス管理では、Windows オペレーティング システムと Microsoft Edge がサポートされます。 |
| **ポータル対応** | ポリシーを構成するためのユーザー インターフェイスが Microsoft Entra 管理センターにありません。 | ユーザー インターフェイスは、Microsoft Entra 管理センターでクラウド ポリシーを設定するために使用できます。 |
| **サポートされていないアプリ** | 適用されません。 | Windows の App Control for Business (旧称 Windows Defender Application Control [WDAC]) または Windows ファイアウォール (Chrome や Firefox など) を使用して、Microsoft エンドポイントでのサポートされていないアプリの使用をブロックします。 この記事で後述する 「PowerShell のような Chrome、Firefox、.NET アプリケーションをブロック する」を参照してください。 |

### プロキシでテナント制限 v1 のポリシーを v2 に移行する

テナント制限ポリシーを v1 から v2 に移行することは、1 回限りの操作です。 移行後、クライアント側の変更は必要ありません。 以降のサーバー側ポリシーの変更は、Microsoft Entra 管理センターを使用して行うことができます。

プロキシでテナント制限 v2 を有効にすると、認証プレーンでのみテナント制限 v2 を適用できます。 認証プレーンとデータ プレーンの両方でテナント制限 v2 を有効にするには、Windows グループ ポリシー オブジェクト (GPO) を使用して、テナント制限 v2 のクライアント側シグナル通知を有効にする必要があります。

#### 手順 1: パートナー テナントの許可リストを構成する

テナント制限 v1 では、テナント ID や Microsoft サインイン エンドポイントの許可リストを作成して、組織が承認する外部テナントにユーザーが確実にアクセスできるようにします。 テナント制限 v1 は、プロキシに `Restrict-Access-To-Tenants: <allowed-tenant-list>` ヘッダーを追加することで許可リストを実現しました。 たとえば、 `Restrict-Access-To-Tenants: "contoso.com, fabrikam.com, northwindtraders.com"`と指定します。 [テナント制限 v1 の詳細を確認します](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions)。

テナント制限 v2 では、構成はサーバー側のクラウド ポリシーに移動されます。 テナント制限 v1 ヘッダーは必要ないため、会社のプロキシからこのヘッダーを削除します。 `allowed-tenant-list` ヘッダー内のテナントごとに、パートナー テナント ポリシーを作成します。 次のガイドラインに従ってください。

- 外部 ID (たとえば、 `user@<externaltenant>.com`) からのすべての外部テナント アクセスをブロックするテナント制限 v2 の既定のポリシーを保持します。
- 「手順 2: この記事の後半で特定のパートナーのテナント制限 v2 を構成する」の手順に従って、テナント制限 v1 許可リストに記載されている各 テナントのパートナー テナント ポリシーを作成します。
- 特定のユーザーのみに特定のアプリケーションへのアクセスを許可します。 この設計により、必要なユーザーのみにアクセスを制限することで、セキュリティ体制が向上します。

#### 手順 2: コンシューマー アカウントまたは Microsoft アカウント テナントをブロックする

ユーザーがコンシューマー アプリケーションにサインインできないようにするには、テナント制限 v1 では、`sec-Restrict-Tenant-Access-Policy`など、login.live.com にアクセスするトラフィックに`sec-Restrict-Tenant-Access-Policy: restrict-msa` ヘッダーを挿入する必要があります。

テナント制限 v2 では、構成はサーバー側のクラウド ポリシーに移動されます。 テナント制限 v1 ヘッダーは必要ありません。 会社のプロキシで、テナントの制限事項 v1 ヘッダー `sec-Restrict-Tenant-Access-Policy: restrict-msa` を削除します。

Microsoft アカウント テナントのパートナー テナント ポリシーを作成するには、この記事で後述する特定のパートナーのための手順 2: テナント制限 v2 を構成する を参照してください。 ユーザー レベルの割り当ては Microsoft アカウント テナントでは使用できないため、ポリシーは Microsoft アカウントのすべてのユーザーに適用されます。 ただし、アプリケーション レベルの粒度を使用できます。 Microsoft アカウントまたはコンシューマー アカウントが必要なアプリケーションにのみアクセスできるアプリケーションを制限する必要があります。

注

Microsoft アカウント テナントをブロックしても、次のようなユーザー以外のソースからのデバイス トラフィックはブロックされません。

- Autopilot、Windows Update、および組織のデータ収集のトラフィック。
- コンシューマー アカウントの企業間 (B2B) 認証、またはパススルー認証。Azure アプリと Office.com アプリでは、Microsoft Entra ID を使用してコンシューマー コンテキストでコンシューマー ユーザーをサインインします。

#### 手順 3: 企業プロキシでテナント制限 v2 を有効にする

次の企業プロキシ設定を使用して、テナント制限 v2 ヘッダーのクライアント側タグ付けを有効にするように企業プロキシを構成できます: `sec-Restrict-Tenant-Access-Policy: <DirectoryID>:<policyGUID>`。

この設定で、 `<DirectoryID>` を Microsoft Entra テナント ID に置き換えます。 `<policyGUID>`をテナント間アクセス ポリシーのオブジェクト ID に置き換えます。

### テナント制限とインバウンドおよびアウトバウンドの設定

テナント制限はテナント間アクセス設定と共に構成されますが、インバウンドとアウトバウンドのアクセス設定とは別に動作します。 テナント間アクセス設定を使うと、ユーザーが組織のアカウントを使ってサインインするときに制御できます。 これに対し、テナント制限では、ユーザーが外部アカウントを使っているときに制御できます。 B2B コラボレーションと B2B 直接接続の受信と送信の設定は、テナントの制限設定には影響しません (また、影響を受けません)。

次の方法でアクセス設定を考えてみましょう。

- インバウンド設定は、*外部*アカウントが*内部*アプリにアクセスするのを制御します。
- アウトバウンド設定は、*内部*アカウントが*外部*アプリにアクセスするのを制御します。
- テナント制限は、*外部*アカウントが*外部*アプリにアクセスするのを制御します。

### テナント制限と B2B Collaboration

ユーザーが外部組織やアプリにアクセスする必要がある場合は、テナント制限を有効にして外部アカウントをブロックし、代わりに B2B コラボレーションを使用することを検討してください。 B2B コラボレーションを使うと、次の機能を利用できます。

- 条件付きアクセスを使って、B2B コラボレーション ユーザーに多要素認証を強制します。
- インバウンドとアウトバウンドのアクセスを管理します。
- B2B コラボレーション ユーザーの雇用状態が変更された場合、または資格情報が侵害された場合にセッションと資格情報を終了します。
- サインイン ログを使用して、B2B コラボレーション ユーザーに関する詳細を表示します。

### 前提条件

テナント制限を構成するには、以下が必要です。

- Microsoft Entra ID P1 または P2。
- テナント制限 v2 ポリシーを構成するための少なくともセキュリティ管理者のロールを持つアカウント。
- Windows GPO 構成の場合、Windows 10 または Windows 11 を実行している Windows デバイスと最新の更新プログラム。

### テナント制限 v2 のサーバー側クラウド ポリシーを構成する

#### 手順 1: 既定のテナント制限を構成する

テナント制限 v2 の設定は、Microsoft Entra 管理センターの [ **クロステナント アクセス設定**] にあります。 まず、すべてのユーザー、グループ、アプリ、および組織に適用する既定のテナント制限を構成します。 パートナー固有の構成が必要な場合は、パートナーの組織を追加し、既定値とは異なる設定をカスタマイズできます。

既定のテナント制限を構成するには:

1. 少なくとも[セキュリティ管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)にサインインします。
2. **Entra ID**&gt;**外部アイデンティティ**&gt;**テナント間のアクセス設定**に移動します。
3. [ **既定の設定** ] タブを選択します。

    [Image: 既定の設定のタブの [テナント制限] セクションを示すスクリーンショット。]
4. [テナントの **制限** ] セクションまでスクロールします。
5. [ **テナント制限の既定の編集] リンクを** 選択します。

    [Image: テナント制限の既定の設定を編集するためのリンクを示すスクリーンショット。]
6. 既定のポリシーがまだテナントに存在しない場合は、[ポリシー **ID**] の横に **[ポリシーの作成**] リンクが表示されます。 このリンクを選択します。

    [Image: ポリシーを作成するためのリンクを示すスクリーンショット。]
7. **[テナントの制限**] ウィンドウには、**テナントの制限**に対するテナント ID の値と**ポリシー ID の**値の両方が表示されます。 コピー アイコンを使って、両方の値をコピーします。 後でテナント制限を有効にするように Windows クライアントを構成するときに使用します。

    [Image: テナント制限のテナント ID とポリシー ID を示すスクリーンショット。]
8. [ **外部ユーザーとグループ** ] タブを選択します。[ **アクセスの状態]** で、次のいずれかのオプションを選択します。

    - **アクセスを許可**する: 外部アカウントでサインインしているすべてのユーザーが外部アプリにアクセスできるようにします ([ **外部アプリケーション** ] タブで指定)。
    - **アクセスをブロック**する: 外部アカウントでサインインしているすべてのユーザーが外部アプリにアクセスできないようにします ([ **外部アプリケーション** ] タブで指定)。

    [Image: 外部ユーザーとグループのタブのアクセス状態の設定を示すスクリーンショット。]

    注

    既定の設定の適用範囲を個々のユーザーまたはグループに限定することはできません。 すべての外部アプリケーションをブロックするには、両方のタブで **アクセスをブロック** と **すべての外部アプリケーション** を選択します。 特定のアプリケーションのみをブロックするには、両方のタブで **アクセスをブロック** と **外部アプリケーションの選択** を選択します。
9. [ **外部アプリケーション** ] タブを選択します。[ **アクセスの状態]** で、次のいずれかのオプションを選択します。

    - **アクセスを許可**する: 外部アカウントでサインインしているすべてのユーザーが、[適用対象] セクションで指定されたアプリ **に** アクセスできるようにします。
    - **アクセスをブロック**する: 外部アカウントでサインインしているすべてのユーザーが、[適用対象] セクションで指定されたアプリ **にアクセスできないように** します。

    [Image: 外部アプリケーションのタブのアクセス状態のオプションを示すスクリーンショット。]
10. [ **適用対象**] で、次のいずれかのオプションを選択します。

    - **すべての外部アプリケーション**: **アクセスの状態** で選択したアクションをすべての外部アプリケーションに適用します。 すべての外部アプリケーションへのアクセスをブロックする場合は、([ **外部** ユーザーとグループ] タブで) すべてのユーザーとグループのアクセスをブロックする必要もあります。
    - **外部アプリケーションの選択**: **アクセス状態** でのアクションを適用する外部アプリケーションを選択できます。

        アプリケーションを選択するには、[ **Microsoft アプリケーションの追加]** または **[他のアプリケーションの追加]** を選択します。 次に、アプリケーション名またはアプリケーション ID ( *クライアント アプリ ID* または *リソース アプリ ID*) で検索し、アプリを選択します。 ([一般的に使用される Microsoft アプリケーションの ID の一覧を参照してください](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/verify-first-party-apps-sign-in))。アプリをさらに追加する場合は、[ **追加** ] ボタンを使用します。 完了したら、[ **送信]** を選択します。

    [Image: 外部アプリケーションのタブを示すスクリーンショット。]
11. **[保存] を選択します**。

#### ステップ 2: 特定のパートナー用にテナント制限 v2 を構成する

テナントの制限を使用して既定でアクセスをブロックするが、ユーザーが独自の外部アカウントを使用して特定のアプリケーションにアクセスできるようにするとします。 たとえば、ユーザーが自分の Microsoft アカウントを使用して Microsoft Learn にアクセスできるようにする場合です。 このセクションの手順では、既定の設定よりも優先される組織固有の設定を追加する方法について説明します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)または[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**外部アイデンティティ**&gt;**テナント間のアクセス設定**に移動します。
3. [ **組織の設定] を選択します**。

    注

    追加する組織が既に一覧に追加されている場合は、追加をスキップして、設定の変更に直接進むことができます。
4. [ **組織の追加] を選択します**。
5. [ **組織の追加** ] ウィンドウで、組織の完全なドメイン名 (またはテナント ID) を入力します。

    たとえば、Microsoft アカウントの次のテナント ID を検索します。

    ```
    9188040d-6c67-4c5b-b112-36a304b66dad
    ```

    [Image: 組織の追加を示すスクリーンショット。]
6. 検索結果で組織を選択し、[ **追加**] を選択します。
7. 設定を変更します。 **組織の設定**の一覧で組織を検索し、水平方向にスクロールして [**テナントの制限**] 列を表示します。 この時点で、この組織のすべてのテナント制限の設定が、既定の設定から継承されます。 この組織の設定を変更するには、[ **既定から継承** ] リンクを選択します。

    [Image: 既定の設定で追加された組織を示すスクリーンショット。]
8. 組織 **の [テナント制限** ] ウィンドウが表示されます。 **テナント ID** とポリシー ID の値をコピー**します**。 後でテナント制限を有効にするように Windows クライアントを構成するときに使用します。

    [Image: テナント ID とポリシー ID を示すスクリーンショット。]
9. [ **設定のカスタマイズ**] を選択し、[ **外部ユーザーとグループ** ] タブを選択します。[ **アクセスの状態]** で、オプションを選択します。

    - **アクセスを許可**する: 外部アカウントで **サインインしているユーザー** とグループに、外部アプリへのアクセスを許可します ([ **外部アプリケーション** ] タブで指定)。
    - **アクセスをブロック**する: [外部アカウントでサインインしているユーザー **に適用** ] で指定されたユーザーとグループが外部アプリにアクセスできないようにします ([ **外部アプリケーション** ] タブで指定)。

    この記事の Microsoft アカウントの例では、[ **アクセスを許可する]** を選択します。

    [Image: 外部ユーザーのアクセスを許可するオプションの選択を示すスクリーンショット。]
10. [**適用対象**] で、[**すべての &lt;組織&gt;ユーザーおよびグループ**を選択します。

    [Image: 外部ユーザーとグループの選択を示すスクリーンショット。]

    注

    ユーザーの細分性は Microsoft アカウントではサポートされていないため、 **Select &lt;organization&gt; ユーザーとグループ** の機能は使用できません。 他の組織の場合は、[ **select &lt;organization&gt; ユーザーとグループを選択**し、次の手順を実行できます。

    1. [ **外部ユーザーとグループの追加]** を選択します。
    2. [ **外部ユーザーまたはグループ ID の追加** ] ウィンドウで、追加するユーザーまたはグループのオブジェクト ID を入力します。
    3. 右側のドロップダウンで、ユーザーとグループのどちらであるかを選択します。
    4. さらに追加する場合は、[ **追加** ] を選択し、これらの手順を繰り返します。 追加するユーザーとグループの入力が完了したら、[ **送信]** を選択します。
11. [ **外部アプリケーション** ] タブを選択します。[ **アクセスの状態]** で、外部アプリケーションへのアクセスを許可またはブロックするかどうかを選択します。

    - **アクセスの許可**: ユーザーが外部アカウントを使用している場合、ユーザーに **[適用対象]** で指定された外部アプリケーションへのアクセスを許可します。
    - **アクセスをブロック**する: ユーザーが外部アカウントを使用している場合に、[**適用** 対象] で指定された外部アプリケーションへのユーザーによるアクセスをブロックします。

    この記事の Microsoft アカウントの例では、[ **アクセスを許可する]** を選択します。

    [Image: アクセス状態の選択を示すスクリーンショット。]
12. [ **適用対象**] で、次のいずれかのオプションを選択します。

    - **すべての外部アプリケーション**: **アクセスの状態** で選択したアクションをすべての外部アプリケーションに適用します。
    - **外部アプリケーションの選択**: [ **アクセスの状態** ] で選択したアクションを、選択した外部アプリケーションに適用します。

    この記事の Microsoft アカウントの例では、[ **外部アプリケーションの選択] を選択します**。

    注

    すべての外部アプリケーションへのアクセスをブロックする場合は、([ **外部** ユーザーとグループ] タブで) すべてのユーザーとグループのアクセスをブロックする必要もあります。

    [Image: 外部アプリケーションに制限を適用するためのオプションの選択を示すスクリーンショット。]
13. **[外部アプリケーションの選択**] を選択した場合は、次の手順を実行します。

    1. [ **Microsoft アプリケーションの追加]** または **[他のアプリケーションの追加] を選択します**。 この記事の Microsoft Learn の例では、[他の **アプリケーションの追加]** を選択します。
    2. 検索ボックスに、アプリケーション名またはアプリケーション ID ( *クライアント アプリ ID* または *リソース アプリ ID) を*入力します。 ([一般的に使用される Microsoft アプリケーションの ID の一覧を参照してください](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/verify-first-party-apps-sign-in))。この記事の Microsoft Learn の例では、アプリケーション ID `18fbca16-2224-45f6-85b0-f7bf2b39b3f3`を入力します。
    3. 検索結果でアプリケーションを選択し、[ **追加**] を選択します。
    4. 追加するアプリケーションごとに、上記の手順を繰り返します。
    5. アプリケーションの選択が完了したら、[ **送信]** を選択します。

    [Image: アプリケーションの選択を示すスクリーンショット。]
14. 選択したアプリケーションが [ **外部アプリケーション** ] タブに表示されます。 **[保存]** を選択します。

    [Image: 選択したアプリケーションと [保存] ボタンを示すスクリーンショット。]

注

Microsoft アカウント テナントをブロックしても、ブロックされません。

- ユーザーから送信されないデバイス トラフィック。 たとえば、Autopilot、Windows Update、組織のデータ収集のトラフィックなどです。
- コンシューマー アカウントの B2B 認証。
- 多くの Azure アプリと Office.com で使用されるパススルー認証。アプリでは Microsoft Entra ID を使用してコンシューマー コンテキストでコンシューマー ユーザーをサインインします。

##### Microsoft Copilotへの個人用Microsoft アカウント アクセスをブロックする

テナント制限 v2 を使用して、他のアプリケーションへのアクセスを許可しながら、Microsoft Copilotへの個人Microsoft アカウントアクセスをブロックします。 この例では、Microsoft アカウント テナントの組織固有の設定を構成します。 他の組織の既定のテナント制限は変更されません。

この構成は、ブロック リストにないアプリケーションへの個人用Microsoft アカウントアクセスを許可する場合にのみ使用します。 政府機関向けクラウド サポートについては、「 既知の制限事項」を参照してください。

1. 特定のパートナーの手順に従って、テナント ID `9188040d-6c67-4c5b-b112-36a304b66dad`を持つMicrosoft アカウント組織を追加または選択し、その**テナント制限設定を**開きます。
2. **設定のカスタマイズ** を選択します。 [ **外部ユーザーとグループ** ] タブで、次の設定を構成します。

    1. **アクセス状態**: **アクセスをブロック**
    2. **適用対象**: **すべてのMicrosoft アカウントのユーザーとグループ**

    ユーザー レベルの制限は、Microsoft アカウントではサポートされていません。
3. [ **外部アプリケーション** ] タブで、変更を行う前に、現在の **アクセス状態** と選択したアプリケーションを確認します。 次に、次の設定を構成します。

    1. **アクセス状態**: **アクセスをブロック**
    2. **適用対象**: **外部アプリケーションを選択します**
4. 以下に示す 3 つのMicrosoft Copilot アプリケーションをすべて追加します。 一致するエントリが [**Microsoft アプリケーションの追加**] の下に表示される場合は、それらを選択します。 一覧にないアプリの場合は、[**他のアプリケーションの追加**] を選択し、そのアプリケーション ID を手動で入力します。

    | Microsoft Copilot アプリケーション | アプリケーション ID |
    | --- | --- |
    | Web | `4765445b-32c6-49b0-83e6-1d93765276ca` |
    | デスクトップ | `0ec893e0-5785-4de6-99da-4ed124e5296c` |
    | Mobile | `d3590ed6-52b3-4102-aeff-aad2292ab01c` |

    [Image: 3 つのMicrosoft Copilot アプリケーション ID が入力された [その他の外部アプリケーションの追加] ウィンドウのスクリーンショット。]

    注

    Copilot モバイル アプリ ID `d3590ed6-52b3-4102-aeff-aad2292ab01c`は、Office や OneDrive など、他のMicrosoft アプリと共有されます。 この ID をブロックすると、これらのアプリへの個人アカウントのサインインにも影響する可能性があります。
5. **送信** を選択し、選択したアプリケーションを確認します。

    1. **アクセスを許可**から**アクセスをブロック**に変更する場合は、ブロックしたくない、以前に許可していたアプリケーションをすべて削除してください。
    2. 既存のブロック リストを更新する場合は、ブロックするすべてのアプリケーションが含まれていることを確認します。
6. **[保存] を選択します**。

重要

これらの手順では、サーバー側のクラウド ポリシーのみを構成します。 ポリシーを適用するには、 クライアント側でテナント制限 v2 も構成する必要があります。 適用方法によって、保護されるデバイス、ブラウザー、アプリケーションが決まります。

Microsoft Copilotでは、個人アカウント向けに*Apple でのサインイン*と *Google でのサインイン*もサポートされています。 テナント制限 v2 が適用されている場合、Microsoft Copilotへの個人アカウントアクセスをブロックすると、これらのサインイン オプションを介したアクセスもブロックされます。

### クライアント側でテナント制限 v2 を構成する

クライアントに対してテナント制限 v2 を適用するには、以下の 3 つのオプションがあります。

- Microsoft Entra Global Secure Access の一部として、ユニバーサル テナント制限 v2 を使用する
- 企業プロキシでテナント制限 v2 を設定する
- Windowsマネージド デバイスでテナント制限を有効にする (プレビュー)

#### オプション 1: Microsoft Entra Global Secure Access の一部としてユニバーサル テナント制限 v2 を使用する

[Microsoft Entra Global Secure Access](https://learn.microsoft.com/ja-jp/entra/global-secure-access/overview-what-is-global-secure-access) の一部としてのユニバーサル テナント制限 v2 は、すべてのデバイスとプラットフォームに対して認証プレーン保護を提供します。

#### オプション 2: 企業プロキシでテナント制限 v2 を設定する

企業ネットワーク内のすべてのデバイスとアプリでサインインが制限されるようにするには、テナント制限 v2 を適用するように会社のプロキシを構成します。 企業プロキシでテナント制限を構成してもデータ プレーンの保護は提供されませんが、認証プレーンの保護は提供されます。

重要

以前にテナント制限を設定した場合は、login.live.com への `restrict-msa` の送信を停止する必要があります。 それ以外の場合、新しい設定は、Microsoft アカウントのサインイン サービスに対する既存の手順と競合します。

1. 次のようにして、テナント制限 v2 ヘッダーを構成します。

    | ヘッダー名 | ヘッダー値 | サンプル値 |
    | --- | --- | --- |
    | `sec-Restrict-Tenant-Access-Policy` | `<TenantId>:<policyGuid>` | `aaaabbbb-0000-cccc-1111-dddd2222eeee:1aaaaaa1-2bb2-3cc3-4dd4-5eeeeeeeeee5` |

    - `TenantID`は、Microsoft Entra テナント ID です。 この値を見つけるには、 [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインし、 **Entra ID**&gt;**Overview**&gt;**Properties** を参照します。
    - `policyGUID` は、テナント間アクセス ポリシーのオブジェクト ID です。 この値を見つけるには、 `/crosstenantaccesspolicy/default` を呼び出し、返された `id` フィールドを使用します。
2. 会社のプロキシで、テナント制限 v2 ヘッダーを次の Microsoft サインイン ドメインに送信します。

    - accounts.accesscontrol.windows.net
    - autologon.microsoftazuread-sso.com
    - clientconfig.microsoftonline-p.net
    - login-us.microsoftonline.com
    - login.live.com
    - login.microsoft.com
    - login.microsoftonline-p.com
    - login.microsoftonline.com
    - login.windows.net
    - logincert.microsoftonline.com
    - loginex.microsoftonline.com
    - nexus.microsoftonline-p.com
    - sts.windows.net

    環境で他のMicrosoftサインイン ホスト名を使用している場合は、テナント制限 v2 ヘッダーをそれらのホスト名にも送信するようにプロキシを構成します。

    プロキシベースの適用では、ヘッダーを含まないサインイン要求では、テナント制限 v2 ポリシーは適用されません。 このヘッダーは、Teams 会議、SharePoint ファイル、または認証を必要としないその他のリソースへの匿名アクセスはブロックしません。

重要

プロキシのテナント制限 v1 と v2 では、login.microsoftonline.com などのサインイン URL への要求の暗号化解除が必要です。 Microsoft では、テナント制限のヘッダー挿入を目的として、これらのサインイン ドメインのトラフィックの暗号化解除をサポートしています。 この暗号化解除は、「 [Microsoft 365 でサードパーティのネットワーク デバイスまたはソリューションを使用](https://learn.microsoft.com/ja-jp/microsoft-365/troubleshoot/miscellaneous/office-365-third-party-network-devices)する」のポリシーに対する有効な例外です。

TLS 検査とヘッダーの挿入は、クライアント証明書を使用する認証フローに干渉する可能性があります。 プロキシ構成をテストして、テナントの制限 v2 が適用され、デバイス認証や証明書ベースの認証などの認証フローが引き続き機能することを確認します。

##### 中断と検査をサポートしないテナント制限 v2

Windows 以外のプラットフォームの場合、トラフィックを中断して検査し、プロキシ経由でテナント制限 v2 パラメータをヘッダーに追加できます。 ただし、一部のプラットフォームでは中断と検査がサポートされていないため、テナント制限 v2 は機能しません。 これらのプラットフォームでは、Microsoft Entra ID の次の機能によって保護を提供できます:

- [条件付きアクセス: 管理対象デバイスまたは準拠デバイスのみの使用を許可する](https://learn.microsoft.com/ja-jp/mem/intune/protect/conditional-access-intune-common-ways-use#device-based-conditional-access)
- [条件付きアクセス: ゲスト ユーザーまたは外部ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/identity-access-policies-guest-access)
- [B2B コラボレーション: パラメーター Restrict-Access-To-Tenants に記載されているのと同じテナントに対するテナント間アクセスによってアウトバウンド ルールを制限する](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)
- [B2B コラボレーション: Restrict-Access-To-Tenants パラメーターにリストされているのと同じドメインに B2B ユーザーへの招待を制限する](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)
- [アプリケーション管理: ユーザーがアプリケーションに同意する方法を制限する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)
- [Intune: Intune を介してアプリ ポリシーを適用して、管理対象アプリの使用を、デバイスを登録したアカウントの UPN のみに制限](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-configuration-policies-use-android) します ([ **アプリで構成された組織アカウントのみを許可する**] の下)

これらの代替手段は保護を提供しますが、テナントの制限によってのみ、特定のシナリオに対応できます。 たとえば、ブラウザーを使用して、専用アプリではなく Web 経由で Microsoft 365 サービスにアクセスできます。

#### オプション 3: Windows マネージド デバイスでテナント制限を有効にする (プレビュー)

テナント制限 v2 ポリシーを作成したら、テナント ID とポリシー ID をデバイスのテナント **制限** 構成に追加することで、各 Windows 10 または Windows 11 デバイスにポリシーを適用できます。

Windows デバイスでテナント制限を有効にすると、ポリシーの適用に企業プロキシは必要ありません。 テナント制限 v2 を適用するために、デバイスを Microsoft Entra ID で管理する必要はありません。 グループ ポリシーで管理されているドメイン参加済みデバイスもサポートされます。

重要

Windows のテナント制限 v2 は、一部のシナリオで認証プレーンとデータ プレーンを保護するのに役立つ部分的なソリューションです。 これはマネージド Windows デバイスで動作し、.NET スタック、Chrome、または Firefox を保護しません。 これは、SharePoint Online や Exchange Online などのMicrosoft 365 リソースに対してデータ プレーン保護を適用する方法です。 [Microsoft Entra Global Secure Access](https://learn.microsoft.com/ja-jp/entra/global-secure-access/overview-what-is-global-secure-access) のユニバーサル テナント制限により、すべてのプラットフォームでの認証プレーン保護とMicrosoft Graphのみのデータ プレーン保護が提供されます。

##### グループ ポリシーを使用してテナントの制限を展開する

グループ ポリシーを使って、テナント制限の構成を Windows デバイスに展開できます。 次のリソースを参照してください。

- [Windows 10 2021 年 11 月更新プログラム (21H2) の管理用テンプレート](https://www.microsoft.com/download/details.aspx?id=104042)
- [Windows 10 November 2021 Update (21H2) のグループ ポリシー設定リファレンス スプレッドシート](https://www.microsoft.com/download/details.aspx?id=104043)

##### デバイスでポリシーをテストする

デバイスでテナント制限 v2 ポリシーをテストするには、次の手順のようにします。

注

デバイスでは、最新の更新プログラムが適用された Windows 10 または Windows 11 が実行されている必要があります。

1. Windows コンピューターで、Windows ロゴ キーを選択し、「 **gpedit」**と入力し、[ **グループ ポリシーの編集] (コントロール パネル)** を選択します。
2. **コンピューターの構成**&gt;**管理者テンプレート**&gt;**Windows コンポーネント**&gt;**テナントの制限**に移動します。
3. 右側のウィンドウで [ **クラウド ポリシーの詳細** ] を右クリックし、[ **編集**] を選択します。
4. 前に記録した **テナント ID** と **ポリシー ID の** 値 (手順 7 の 手順 1: 既定のテナント制限の構成) を取得し、次のフィールドに入力します。 その他のフィールドはすべて空白のままにしておきます。

    - **Microsoft Entraディレクトリ ID**: &gt; にサインインし、**Entra ID**&gt;**Overview** **Properties** を参照して前に記録した [Tenant ID](https://entra.microsoft.com) の値を入力します。
    - **ポリシー GUID**: テナント間アクセス ポリシーの ID。 これは、前に記録した **ポリシー ID 値** です。

        [Image: Windowsのクラウド ポリシーの詳細のスクリーンショット。]
5. [ **OK] を選択します**。

##### テナント制限 v2 のイベントを表示する

イベント ビューアーでテナントの制限に関連するイベントを表示します。

1. イベント ビューアーで、 **アプリケーションとサービス ログを開きます**。
2. **Microsoft**&gt;**Windows**&gt;**TenantRestrictions**&gt;**Operational** に移動し、イベントを探します。

### PowerShell などの Chrome、Firefox、.NET アプリケーションをブロックする

アプリケーションをブロックするには、Windows で App Control for Business (旧称 Windows Defender Application Control [WDAC]) を設定し、Windows ファイアウォール設定を有効にする必要があります。

#### Microsoft リソースへのアクセスを制御するように App Control for Business を設定する

App Control for Business は、Windows に組み込まれているポリシー エンジンであり、ユーザーのデバイスで実行できるアプリケーションを制御できます。 テナント制限 v2 の場合は、App Control for Business を使用して、 *更新されていないアプリ* (テナント制限 v2 保護を提供しないアプリ) が Microsoft リソースにアクセスするのをブロックする必要があります。 この要件により、選択したブラウザーとアプリを引き続き使用できます。一方、Microsoft Entra によって保護されたデータには、セキュリティで保護された手段でのみアクセスできることを認識できます。

非対応アプリは Windows ネットワーク スタックを使用しないため、Windows に追加されたテナント制限 v2 機能の恩恵を受けられません。 Microsoft Entra の login.live.com、またはテナントの制限 v2 保護が必要であることを示す Microsoft リソースにシグナルを送信することはできません。 そのため、未対応のアプリに依存してデータ プレーン保護を提供することはできません。

App Control for Business を使用すると、次の 2 つの方法で、未対応のアプリから保護できます。

- 未対応のアプリを完全に使用しないようにします (つまり、PowerShell または Chrome の実行を完全にブロックします)。 実行できるアプリを制御する標準の App Control for Business ポリシーを使用できます。
- 未対応アプリの使用を許可しますが、Microsoft リソースへのアクセスをブロックします。 この方法では、アプリ *ID タグ付け* ポリシー (`AppIdTaggingPolicy`) と呼ばれる特別な App Control for Business ポリシーを使用します。

どちらのオプションでも、まず App Control for Business ポリシーを作成する必要があります。 次に、必要に応じて、アプリ ID のタグ付けポリシーに変換します。 最後に、テスト マシンでテストした後、デバイスに適用します。

詳細については、「 [App Control AppId タグ付けポリシーの作成](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appidtagging/design-create-appid-tagging-policies)」を参照してください。

注

次の手順では、ポリシーの作成に必要な最新の PowerShell コマンドレットにアクセスするために、up-to-date Windows デバイスが必要です。

##### 手順 1: アプリ制御ポリシー ウィザードを使用してポリシーを作成する

1. [アプリ制御ポリシー ウィザード](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/appcontrol-wizard)をインストールします。
2. [ **ポリシーの作成]** を選択し、ポリシーの形式を選択します。 既定値は **複数のポリシー、基本ポリシー**です。
3. 基本テンプレートを選択します (推奨: **既定の Windows** または **Microsoft を許可**)。 詳細な手順については、「 [テンプレートの基本ポリシー](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/appcontrol-wizard-create-base-policy#template-base-policies)」を参照してください。
4. ポリシーをアプリ ID タグ付けポリシーに変換すると、ウィザードではポリシー ルールが設定されていると想定されます。 ここで設定できますが、必須ではありません。 これらのポリシールールには、 **高度なブート オプション メニュー**、 **スクリプト強制の無効化**、 **ストア アプリケーションの適用**、 **監査モード**、 **およびユーザー モードのコード整合性**が含まれます。
5. ポリシー XML の保存場所を選択し、ポリシーを作成します。

##### 手順 2: ポリシーをアプリ ID タグ付けポリシーに変換する

ウィザードでポリシーを作成した後、または PowerShell を使用して独自のポリシーを作成した後、.xml 出力をアプリ ID タグ付けポリシーに変換します。 タグ付けポリシーは、Microsoft リソースへのアクセスを許可するアプリをマークします。 GUID 出力は、新しいポリシー ID です。

```powershell
   Set-CIPolicyIdInfo -ResetPolicyID .\policy.xml -AppIdTaggingPolicy -AppIdTaggingKey "M365ResourceAccessEnforcement" -AppIdTaggingValue "True" 
```

##### 手順 3: テスト用のポリシーをコンパイルして展開する

ポリシーを編集し、アプリ ID タグ付けポリシーに変換した後、ファイル名と一致するポリシー ID でコンパイルします。

```powershell
   ConvertFrom-CIPolicy .\policy.xml ".\{PolicyID}.cip"
```

次に、ポリシーを `CiPolicies\Active` ディレクトリに展開します。

```powershell
   copy ".\{Policy ID}.cip" c:\windows\system32\codeintegrity\CiPolicies\Active\ 
```

RefreshPolicy.exeを呼び出して、システムのポリシー [を](https://www.microsoft.com/en-us/download/details.aspx?id=102925)更新します。

#### Windows ファイアウォール設定を有効にする

Windows ファイアウォール機能を使用すると、保護されていないアプリが Chrome、Firefox、PowerShell などの .NET アプリケーション経由で Microsoft リソースにアクセスするのをブロックできます。 これらのアプリケーションは、テナント制限 v2 ポリシーに従ってブロックまたは許可されます。

たとえば、テナント制限 v2 の顧客識別プログラム (CIP) ポリシーに PowerShell を追加し、テナント制限 v2 ポリシーのエンドポイント 一覧に graph.microsoft.com している場合、PowerShell はファイアウォールを有効にしてアクセスできる必要があります。

1. Windows コンピューターで、Windows ロゴ キーを選択し、「 **gpedit」**と入力し、[ **グループ ポリシーの編集] (コントロール パネル)** を選択します。
2. **コンピューターの構成**&gt;**管理者テンプレート**&gt;**Windows コンポーネント**&gt;**テナントの制限**に移動します。
3. 右側のウィンドウで [ **クラウド ポリシーの詳細** ] を右クリックし、[ **編集**] を選択します。
4. [ **Microsoft エンドポイントのファイアウォール保護を有効にする** ] チェック ボックスをオンにし、[ **OK]** を選択します。

    [Image: ファイアウォール ポリシーを有効にするオプションを示すスクリーンショット。]
5. `gpudate`を実行して、デバイスのグループ ポリシーを更新します。

    ```powershell
       gupdate /force
    ```
6. デバイスを再起動します。

#### テナント制限 v2 がアクセスをブロックすることをテストする

ファイアウォールとビジネス向けアプリコントロールの設定を有効にしたら、Chrome ブラウザーを使用してサインインし、office.com にアクセスしてみてください。 サインインは、次のメッセージで失敗します。

[Image: インターネット アクセスがブロックされていることを示すメッセージのスクリーンショット。]

### テナントの制約とデータプレーンのサポート（プレビュー版）

次のリソースでは、テナント制限 v2 が適用されます。 これらのリソースは、不正なアクターが侵入されたトークンまたは匿名でリソースに直接アクセスするトークン侵入シナリオに対処します。

- チーム
- SharePoint Online (OneDrive アプリなど)
- Exchange Online (Outlook アプリなど)
- Office.com と Office アプリ

### テナントの制限と Microsoft Forms (プレビュー)

テナント制限 v2 が適用されると、Microsoft Forms から外部でホストされているフォームへの匿名または認証されていない ID アクセスがすべて自動的にブロックされます。

### テナント制限と Microsoft Teams (プレビュー)

既定では、Teams にはオープン フェデレーションがあります。 外部テナントがホストする会議には誰も参加を妨げられません。 Teams 会議へのアクセスをより細かく制御するには、Teams の [フェデレーション制御を](https://learn.microsoft.com/ja-jp/microsoftteams/trusted-organizations-external-meetings-chat) 使用して、特定のテナントを許可またはブロックします。 これらのフェデレーション コントロールとテナント制限 v2 を使用して、Teams 会議への匿名アクセスをブロックすることもできます。

Teams にテナント制限を適用するには、Microsoft Entra のテナント間アクセス設定でテナント制限 V2 を構成する必要があります。 また、Teams 管理ポータルでフェデレーション コントロールを設定し、Teams を再起動する必要があります。 企業プロキシに実装されているテナント制限 v2 では、Teams 会議、SharePoint ファイル、および認証を必要としないその他のリソースへの匿名アクセスはブロックされません。

Teams のテナント制限の使用を検討している場合は、ID に関する次の点に留意してください。

- Teams では現在、ユーザーは企業が提供する ID または自宅で提供される ID を使用 *して、外部* でホストされている会議に参加できます。 外向けのテナント間アクセス設定を使用して、企業または家庭から提供された ID を持つユーザーが外部でホストされている Teams 会議に参加できるように管理できます。
- テナント制限により、ユーザーは外部で発行された ID を使って Teams 会議に参加できなくなります。

注

Microsoft Teams アプリは、SharePoint Online アプリと Exchange Online アプリに依存しています。 Microsoft Teams サービス、SharePoint Online、または Exchange Online に個別にポリシーを設定するのではなく、Office 365 アプリでテナント制限 v2 ポリシーを設定します。 Office 365 に含まれるいずれかのアプリケーション (SharePoint Online や Exchange Online など) を許可またはブロックすると、Microsoft Teamsなどのアプリにも影響します。 同様に、Microsoft Teams アプリが許可またはブロックされている場合、Teams アプリ内の SharePoint Online と Exchange Online が影響を受けます。

#### 完全に匿名の会議への参加

テナント制限 v2 では、外部でホストされている Teams 会議への認証されていない、外部から発行されたすべての ID アクセスが自動的にブロックされます。

たとえば、Contoso が Teams フェデレーション コントロールを使用して Fabrikam テナントをブロックするとします。 Contoso デバイスを持つユーザーが Fabrikam アカウントを使用して Contoso Teams 会議に参加する場合、匿名ユーザーとして会議に参加できます。 Contoso がテナント制限 v2 も有効にすると、Teams は匿名アクセスをブロックし、ユーザーは会議に参加できません。

#### 外部発行の ID で会議に参加する

テナント制限 v2 ポリシーを構成して、外部で発行された ID を持つ特定のユーザーまたはグループが、外部でホストされる特定の Teams 会議に参加できるようにすることができます。 この構成では、ユーザーは外部で発行された ID を使用して Teams にサインインし、指定されたテナントの外部でホストされている Teams 会議に参加できます。

| 認証 ID | 認証されたセッション | 結果 |
| --- | --- | --- |
| テナント メンバー ユーザー 例: ユーザーは、自身のホーム ID アカウントをメンバー ユーザー (`user@<mytenant>.com` など) として使用します。 | 認証済み | テナント制限 v2 は Teams 会議へのアクセスを許可します。 テナント制限 v2 は、テナント メンバー ユーザーには適用されません。 テナント間アクセスの受信/送信ポリシーが適用されます。 |
| 匿名  例: ユーザーは、InPrivate ブラウザー ウィンドウで認証されていないセッションを使用して Teams 会議にアクセスしようとします。 | 未認証 | テナント制限 v2 は、Teams 会議へのアクセスをブロックします。 |
| 外部から発行された ID 例: ユーザーが、自身のホーム ID 以外の ID (`user@<externaltenant>.com`など) を使用します。 | 外部発行の ID として認証 | テナント制限 v2 ポリシーは、Teams 会議へのアクセスを許可またはブロックします。 ポリシーで許可されている場合、ユーザーは会議に参加できます。 それ以外の場合、アクセスはブロックされます。 |

### テナント制限 v2 と SharePoint Online (プレビュー)

SharePoint Online では、認証プレーンとデータ プレーンの両方でテナント制限 v2 がサポートされています。

#### 認証されたセッション

テナントでテナント制限 v2 が有効になっている場合、認証中に未承認のアクセスがブロックされます。 ユーザーが認証されたセッションなしで SharePoint Online リソースに直接アクセスすると、サインインを求められます。 テナント制限 v2 ポリシーでアクセスが許可されている場合、ユーザーはリソースにアクセスできます。 それ以外の場合、アクセスはブロックされます。

#### 匿名アクセス (プレビュー)

ユーザーがホーム テナントまたは企業 ID を使用して匿名ファイルにアクセスしようとすると、ユーザーはファイルにアクセスできます。 ただし、ユーザーが外部から発行された ID を使用して匿名ファイルにアクセスしようとすると、アクセスはブロックされます。

たとえば、ユーザーがテナント A のテナント制限 v2 で構成されたマネージド デバイスを使用しているとします。ユーザーがテナント A リソースに対して生成された匿名アクセス リンクを選択した場合、ユーザーはリソースに匿名でアクセスできる必要があります。 ただし、ユーザーがテナント B の SharePoint Online 用に生成された匿名アクセス リンクを選択すると、サインインするように求められます。 外部から発行された ID を介したリソースへの匿名アクセスは常にブロックされます。

### テナント制限 v2 と OneDrive (プレビュー)

#### 認証されたセッション

テナントでテナント制限 v2 が有効になっている場合、認証中に未承認のアクセスがブロックされます。 ユーザーが認証されたセッションなしで OneDrive リソースに直接アクセスすると、サインインするように求められます。 テナント制限 v2 ポリシーでアクセスが許可されている場合、ユーザーはリソースにアクセスできます。 それ以外の場合、アクセスはブロックされます。

#### 匿名アクセス (プレビュー)

SharePoint と同様に、OneDrive は認証プレーンとデータ プレーンの両方でテナント制限 v2 をサポートしています。 OneDrive への匿名アクセスのブロックもサポートされています。 たとえば、テナント制限 v2 ポリシーの適用は、OneDrive エンドポイント (microsoft-my.sharepoint.com) で機能します。

#### この記事で扱わない内容

OneDrive for Consumer アカウント (onedrive.live.com 経由) では、テナント制限 v2 はサポートされていません。 一部の URL (onedrive.live.com など) は区別されておらず、レガシ スタックを使用します。 ユーザーがこれらの URL から OneDrive コンシューマー テナントにアクセスする場合、ポリシーは適用されません。 回避策としては、プロキシ レベルで `https://onedrive.live.com/` をブロックできます。

### テナントの制限 v2 とサービス プリンシパル

テナント制限 v2 は、サービス プリンシパルからのアクセスをブロックします。 クライアント シグナリングを有効にするには、次の方法を使用します。

- ファイアウォールまたは企業プロキシ。 サービス プリンシパルを使用してサインインします。

    ```powershell
        $client_id = "00001111-aaaa-2222-bbbb-3333cccc4444"
        $clientSecret = Get-Credential -Username $client_id
        Connect-MgGraph -TenantId "aaaabbbb-0000-cccc-1111-dddd2222eeee" -ClientSecretCredential $clientSecret
    ```

    サインインは次の状態で失敗します。

    `Connect-MgGraph : ClientSecretCredential authentication failed: AADSTS5000211: A tenant restrictions policy added to this request by a device or network administrator does not allow access to 'tenant'.`
- Windows GPO。 **[Microsoft エンドポイントのファイアウォール保護を有効にする] と [**App Control for Business の有効化] をオンにする必要があります。 この記事で前述した PowerShell などの Chrome、Firefox、および .NET アプリケーションのブロック を参照してください。

### Apple デバイス用の Microsoft Enterprise SSO プラグインでのテナントの制限

Apple デバイス用の Microsoft Enterprise SSO プラグインは、Apple の Enterprise SSO 機能をサポートするすべてのアプリケーションで、macOS、iOS、および iPadOS 上の Microsoft Entra アカウントにシングル サインオン (SSO) を提供します。 Apple デバイスに Microsoft Enterprise SSO プラグインを使用するには、ネットワーク プロキシ、傍受、およびその他のエンタープライズ システムから特定の URL を除外する必要があります。

組織で 2022 以降にリリースされた Apple OS バージョンを使用している場合は、MICROSOFT サインイン URL を TLS 検査から除外する必要はありません。 テナント制限機能を使用している場合は、Microsoft のサインイン URL で TLS 検査を行い、要求に必要なヘッダーを追加できます。 詳細については、 [Apple デバイス用の Microsoft Enterprise SSO プラグインに関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin#requirements)参照してください。

[macOS デバイス上のネットワーク構成を検証](https://learn.microsoft.com/ja-jp/entra/identity/devices/troubleshoot-mac-sso-extension-plugin?tabs=flowchart-ios#validate-networking-configuration-on-macos-device)して、TLS 検査によって SSO 構成が破損していないことを確認できます。

### サインイン ログ

Microsoft Entra サインイン ログを使用すると、テナント制限 v2 ポリシーが適用されたサインインに関する詳細を表示できます。 B2B ユーザーがリソース テナントにサインインして共同作業を行うと、ホーム テナントとリソース テナントの両方にサインイン ログが生成されます。 これらのログには、使用されているアプリケーション、メール アドレス、テナント名、ホーム テナントとリソース テナントの両方のテナント ID などの情報が含まれます。 次の例は、正常なサインインを示しています。

[Image: サインインに成功したアクティビティの詳細を示すスクリーンショット。]

サインインに失敗した場合、アクティビティの詳細には、失敗の理由に関する情報が表示されます。

[Image: 失敗したサインインのアクティビティの詳細を示すスクリーンショット。]

テナント制限 v2 によってサービス プリンシパルのサインインがブロックされている場合、サインイン ログは、サインイン要求を受信したテナントにのみ表示されます。 テナント制限 v2 ポリシーが構成されているテナントでは、サインイン ログは生成されません。

### 監査ログ

監査ログには、ゲスト ユーザーが開始したアクティビティを含む、システムアクティビティとユーザーアクティビティのレコードが表示されます。 [ **監視**] でテナントの監査ログを表示することも、ユーザーのプロファイルに移動して特定のユーザーの監査ログを表示することもできます。

[Image: 監査ログのページを示すスクリーンショット。]

イベントの詳細を取得するには、ログ内のイベントを選択します。

[Image: 監査ログの詳細を示すスクリーンショット。]

これらのログを Microsoft Entra ID からエクスポートし、任意のレポート ツールを使用してレポートをカスタマイズすることもできます。

### Microsoft Graph

Microsoft Graph を使用してポリシー情報を取得します。

#### HTTP 要求

- 既定のポリシーを取得します。

    ```http
    GET https://graph.microsoft.com/beta/policies/crossTenantAccessPolicy/default
    ```
- システムの既定値にリセットします。

    ```http
    POST https://graph.microsoft.com/beta/policies/crossTenantAccessPolicy/default/resetToSystemDefault
    ```
- パートナー構成を取得する:

    ```http
    GET https://graph.microsoft.com/beta/policies/crossTenantAccessPolicy/partners
    ```
- 特定のパートナー構成を取得します。

    ```http
    GET https://graph.microsoft.com/beta/policies/crossTenantAccessPolicy/partners/9188040d-6c67-4c5b-b112-36a304b66dad
    ```
- 特定のパートナーを更新します。

    ```http
    PATCH https://graph.microsoft.com/beta/policies/crossTenantAccessPolicy/partners/9188040d-6c67-4c5b-b112-36a304b66dad
    ```

#### 要求本文

```json
"tenantRestrictions": {
    "usersAndGroups": {
        "accessType": "allowed",
        "targets": [
            {
                "target": "AllUsers",
                "targetType": "user"
            }
        ]
    },
    "applications": {
        "accessType": "allowed",
        "targets": [
            {
                "target": "AllApplications",
                "targetType": "application"
            }
        ]
    }
}
```

### 既知の制限事項

- テナント制限 v2 は、すべてのクラウドでサポートされています。
- TRv2 は認証プレーンでのクラウド間要求に制限を適用しないため、認証時にアクセスが許可されます。 ただし、TRv2 はデータ プレーンでのクラウド間要求をブロックします。 その結果、Windows グループ ポリシー (GPO) を使用すると、ユーザーはクラウド境界を越えて TRv2 対応リソースにアクセスできなくなります。
- Microsoft Copilotなど、個人のMicrosoft アカウントサインインのアプリケーション固有のブロックは、Entra パブリック クラウド (ワールドワイドおよび Office 365 GCC) のテナントに対してのみサポートされます。 他のクラウドのテナントでは、テナント制限 v2 ポリシーを使用して、Microsoft アカウントへのこのようなクラウド間のサインインをブロックできません。 代わりに、[テナント制限 v1 を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions#blocking-consumer-applications)使用して、パブリック クラウド アプリケーションへの個人用Microsoft アカウントサインインをブロックします。
- 企業プロキシが Apple システムルート証明書の外部で証明書信頼チェーンを使用している場合、テナント制限 v2 は、企業プロキシ経由のクライアント シグナリングを使用する [macOS Platform SSO](https://learn.microsoft.com/ja-jp/entra/identity/devices/troubleshoot-macos-platform-single-sign-on-extension) 機能では機能しません。 これは、Appleの制限であり、プラットフォームSSOがテナントの制限と互換性がなく、信頼されていない証明書を使用して中間ネットワークソリューションがヘッダーを挿入するときに発生します。 Apple は、Apple システムの信頼されたルート証明書ストアに独自の PKI 証明書を追加する顧客をサポートしていません。 テナント制限 v2 とプラットフォーム SSO を使用するお客様は、Apple システムによって信頼されている証明書を使用するグローバル Secure Access クライアント シグナリングでユニバーサル テナント制限 v2 を使用する必要があります。
- TRv2 が有効になっている場合、Microsoft Entra 管理センターにアクセスすると、"アクセスが拒否されました" というエラーが発生する可能性があります。 この問題を解決するには、Microsoft Entra 管理センターの URL に次の機能フラグを追加します: `?feature.msaljs=true&exp.msaljsexp=true`。 パートナー テナント (Fabrikam など) の管理センターにアクセスしていて、 `https://entra.microsoft.com/`でエラーが発生した場合は、URL を次のように更新します: `https://entra.microsoft.com/?feature.msaljs=true&exp.msaljsexp=true#home`。 これにより、必要なフラグが有効になり、アクセスが復元されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/troubleshoot"} -->
## B2B の問題のトラブルシューティング - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/troubleshoot
- Summary: Microsoft Entra B2B コラボレーションに関する一般的な問題のトラブルシューティング方法について説明します。 ゲスト サインイン エラー、直接接続アクセスの問題、ポリシー更新エラー、暗号化された電子メール アクセスの問題を解決します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra B2B コラボレーションの一般的な問題の対処方法をいくつか示します。

### エラーコード AADSTS50020 でゲストのサインインが失敗する

ID プロバイダー (IdP) のゲスト ユーザーが Microsoft Entra ID のリソース テナントにサインインできず、エラー コード AADSTS50020 が表示される場合、いくつかの原因が考えられます。 エラー [AADSTS50020](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/error-code-aadsts50020-user-account-identity-provider-does-not-exist) のトラブルシューティングに関する記事を参照してください。

### B2B 直接接続ユーザーが共有チャネルにアクセスできない (エラー AADSTS90071)

別の組織の Teams 共有チャネルにアクセスしようとすると、B2B 直接接続で次のエラー メッセージが表示された場合、多要素認証の信頼設定は外部組織によって構成されていません。

>
> アクセスしようとしている組織は、サインインできるように組織の設定を更新する必要があります。
>
> AADSTS90071:*&lt;組織&gt;*の管理者は、アクセス設定を更新して、受信の多要素認証を受け入れる必要があります。

Teams 共有チャネルをホストしている組織は、B2B 直接接続ユーザーへのアクセスを許可するために、多要素認証の信頼設定を有効にする必要があります。 信頼設定は、組織の[クロステナント アクセスの設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-direct-connect)で構成できます。

### テナント間のアクセス設定を構成しているときに、"オブジェクトの制限によるポリシーの更新に失敗しました" というようなエラーが表示される

[クロステナント アクセス設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)を構成しているときに、"オブジェクトの制限によるポリシーの更新に失敗しました" というエラーが表示された場合は、ポリシー オブジェクトの上限である 25 KB に達しています。 Microsoft では、この制限の引き上げに取り組んでいます。 現在のポリシーがこの制限にどれだけ近いかを計算できるようにする必要がある場合は、次の手順を実行します。

1. Microsoft Graph Explorer を開き、以下を実行します。

    `GET https://graph.microsoft.com/beta/policies/crosstenantaccesspolicy`
2. JSON 応答全体をコピーし、txt ファイルとして保存します。たとえば、`policyobject.txt` のようにします。
3. PowerShell を開き、次のスクリプトを実行します。最初の行のファイルの場所は自分のテキスト ファイルに置き換えます。

```powershell
$policy = Get-Content “C:\policyobject.txt”
$maxSize = 1024*25 
$size = [System.Text.Encoding]::UTF8.GetByteCount($policy) 
write-host "Remaining Bytes available in policy object" 
$maxSize - $size 
write-host "Is current policy within limits?" 
if ($size -le $maxSize) { return “valid” }; else { return “invalid” } 
```

### ユーザーが Microsoft Rights Management Service (OME) で暗号化されたメールを読み取ることができなくなった

[クロステナント アクセス設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)を構成しているときに、すべてのアプリへのアクセスを既定でブロックすると、ユーザーは Microsoft Rights Management Service (OME とも呼ばれる) で暗号化されたメールを読み取れなくなります。 この問題を回避するには、送信設定を構成してユーザーがアプリ ID: 00000012-0000-0000-c000-000000000000 にアクセスできるようにすることをお勧めします。 これが許可する唯一のアプリケーションである場合、他のすべてのアプリへのアクセスは既定でブロックされます。

### 外部ユーザーを追加しましたが、グローバル アドレス帳またはユーザー選択ウィンドウに表示されません

外部ユーザーが一覧に表示されない場合は、オブジェクトのレプリケートに数分かかっていることがあります。

### B2B のゲスト ユーザーが SharePoint Online/OneDrive ユーザー選択ウィンドウに表示されません

SharePoint Online (SPO) のユーザー選択ウィンドウで既存のゲスト ユーザーを検索する機能は、従来の動作と一致させるために、既定ではオフになっています。

この機能は、テナントとサイト コレクション レベルで 'ShowPeoplePickerSuggestionsForGuestUsers' 設定を使用することで有効にできます。 この機能は、Set-SPOTenant コマンドレットと Set-SPOSite コマンドレットを使用して設定できます。これにより、メンバーは、ディレクトリ内のすべての既存のゲスト ユーザーを検索することができます。 テナントのスコープの変更は、既にプロビジョニングされている SPO サイトには影響しません。

### ゲスト招待の設定とドメインの制限が SharePoint Online/OneDrive に反映されていない

既定では、SharePoint Online と OneDrive には独自の外部ユーザー オプションのセットがあり、Microsoft Entra ID の設定は使用されません。 これらのアプリケーション間で [Microsoft Entra B2B との SharePoint および OneDrive の統合](https://learn.microsoft.com/ja-jp/sharepoint/sharepoint-azureb2b-integration)を有効にして、オプションが一貫していることを確認する必要があります。

### ディレクトリに対して招待が無効になっています

ユーザーを招待するアクセス許可がないことを通知された場合は、[Microsoft Entra ID] &gt; [ユーザー] &gt; [ユーザー設定] &gt; [外部ユーザー] &gt; [外部コラボレーションの設定の管理] の順に選択して、自分のユーザー アカウントが外部ユーザーの招待を認可されていることを確認します。

[Image: [外部ユーザー] 設定を示すスクリーンショット。]

これらの設定を変更したり、ユーザーにゲストの招待元ロールを割り当てたりしたばかりの場合は、変更が有効になるまでに 15 ～ 60 分かかることがあります。

### 受諾プロセス中、招待したユーザーがエラーを受け取ります

一般的なエラーの理由は、次のとおりです。

#### 招待されたユーザーの管理者が、メールで確認済みのユーザーをテナント内に作成することを許可していません

Microsoft Entra ID を使用している組織のユーザーを招待していて、その特定のユーザーのアカウントが存在しない場合 (たとえばユーザーが Microsoft Entra contoso.com に存在しない場合)、 contoso.com の管理者が、ユーザーが作成されないようにするポリシーを設定している可能性があります。 ユーザーは、外部ユーザーが許可されるかどうかを管理者に確認する必要があります。 外部ユーザーの管理者は、メールで確認済みのユーザーをドメインで許可しなければならない場合があります (メールで確認済みのユーザーの許可については、[こちらの記事](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/update-mgpolicyauthorizationpolicy)を参照してください)。

[Image: メールで確認済みのユーザーがテナントで許可されないことを伝えるエラーを示すスクリーンショット。]

#### 外部ユーザーがフェデレーション ドメインに既に存在しません

フェデレーション認証を使用しているときに、ユーザーが Microsoft Entra ID に既に存在しない場合は、そのユーザーを招待することはできません。

この問題を解決するには、外部ユーザーの管理者がユーザーのアカウントを Microsoft Entra ID に同期する必要があります。

#### 外部ユーザーに、既存のローカル ユーザーの proxyAddress と競合する proxyAddress がある

ユーザーをお客様のテナントに招待できるかどうかを確認する際、確認する項目の 1 つは、proxyAddress の競合があるかどうかです。 これには、ユーザーが所属するホーム テナント内の任意の proxyAddresses と、テナント内のローカル ユーザーの任意の proxyAddress が含まれます。 外部ユーザーの場合、既存の B2B ユーザーの proxyAddress に電子メールを追加します。 ローカル ユーザーの場合、既に持っているアカウントを使用してサインインを求めることができます。

### proxyAddresses の競合のため、電子メール アドレスを招待できない

これは、ディレクトリ内の別のオブジェクトが proxyAddresses の 1 つと同じ招待された電子メール アドレスを持つ場合に発生します。 競合するその他のオブジェクトは、ユーザー、グループ、または Microsoft 365 連絡先です。

この競合を解決するには、Microsoft 365 管理センター内のメール アドレスを検索して、競合するオブジェクトを見つけます。 Microsoft Graph API を使用してメール アドレスを削除する必要があります。

この競合を解決するには:

1. [Microsoft 365 管理センター](https://admin.microsoft.com)にサインインします。
2. **[ユーザー]**&gt;**[すべてのユーザー]** の順に移動し、招待しようとしているユーザーのメール アドレスを検索します。
3. [Microsoft Graph ユーザー](https://learn.microsoft.com/ja-jp/graph/api/resources/user) オブジェクトからメール アドレスを削除します。
4. **[ユーザー]**、&gt; の順に参照して、そのメール アドレスを使用している連絡先があるかどうかを確認します。
5. 関連付けられている [Microsoft Graph 連絡先](https://learn.microsoft.com/ja-jp/graph/api/resources/contact)オブジェクトを削除します。
6. **[チームとグループ]**&gt;、**[アクティブなチームとグループ]** の順に参照し、招待しようとしているメール アドレスを検索し、見つかった場合はそのメール アドレスを変更します。

競合するメール アドレスを削除したら、ユーザーを招待できます。

### ゲスト ユーザー オブジェクトでは、proxyAddresses または電子メール属性が設定されていません

ディレクトリ内の既存の [Contact オブジェクトに一致する電子メールを持つゲストを追加または招待すると](https://learn.microsoft.com/ja-jp/graph/api/resources/contact) ゲスト ユーザー オブジェクトの proxyAddresses プロパティは設定されません。 また、オンプレミス AD から連絡先オブジェクトを同期するときに、ゲスト ユーザーに一致する proxyAddresses プロパティがある場合、競合する proxyAddresses プロパティは既存のゲスト ユーザーから削除されます。

招待の引き換えプロセスが更新され、このシナリオでは、 [ジャスト イン タイムの引き換え](https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience#redemption-process-through-a-direct-link) または [email ワンタイム パスコード認証に関する問題が発生しなくなりました](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode#user-experience-for-one-time-passcode-guest-users)。 以前は、外部 ID は proxyAddresses プロパティのみを検索していたため、一致するものが見つからない場合は、直接リンクまたはワンタイム パスコードによる引き換えが失敗しました。 これで、外部 ID は proxyAddresses と招待された電子メール のプロパティを検索します。

ディレクトリ内の競合するユーザー オブジェクトを特定する場合は、次の PowerShell 手順を使用します。

1. Microsoft Graph PowerShell モジュールを開き、`Connect-MgGraph` を実行します。
2. 重複した連絡先オブジェクトを調べる Microsoft Entra テナントに対する[ディレクトリ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference?branch=main#directory-readers)以上の権限でサインインします。
3. PowerShell コマンド `Get-MgContact -All | ? {$_.Mail -match 'user@domain.com'}` を実行します。

### 通常は無効な文字である "#" は、どのように Microsoft Entra ID と同期しますか。

"#" は、Microsoft Entra B2B コラボレーションまたは外部ユーザー向けの UPN 内の予約文字です。理由は、招待されたアカウント user@contoso.com が user\_contoso.com#EXT#@fabrikam.onmicrosoft.com になるためです。 したがって、オンプレミスから送信されるUPN 内の # は、Microsoft Entra 管理センターにサインインするために使用することはできません。

### 同期済みグループに外部ユーザーを追加すると、エラー メッセージが表示されます

外部ユーザーは、"割り当て済み" または "セキュリティ" グループのみに追加できます。オンプレミスで管理されているグループには追加できません。

### 外部ユーザーが引き換え用のメールを受信しませんでした

招待されるユーザーは、 次のアドレスが許可されていることを ISP またはスパム フィルターで確認する必要があります: Invites@microsoft.com。

注

- 中国の 21Vianet が運営する Azure サービスでは、送信者のアドレスは Invites@oe.21vianet.com になります。
- Microsoft Entra Government クラウドの場合、送信者のアドレスは invites@azuread.us です。

### カスタム メッセージが招待メッセージに含まれないことがあります

プライバシーに関する法律を順守するため、以下に該当する場合、API は、電子メール招待状にカスタム メッセージを含めません。

- 招待元が招待元のテナントで電子メール アドレスを持っていない場合
- appservice プリンシパルが招待を送信する場合

これがお客様にとって重要なシナリオである場合は、API による招待メール送信を抑制し、選択した電子メール メカニズムを使用して送信できます。 お客様の組織の弁護士に相談して、この方法による電子メールの送信がプライバシーに関する法律を順守していることを確認してください。

### Azure リソースにサインインしようとすると "AADSTS65005" エラーを受け取ります

ゲスト アカウントを持つユーザーがサインインできず、次のエラー メッセージを受け取ります。

```plaintext
    AADSTS65005: Using application 'AppName' is currently not supported for your organization contoso.com because it is in an unmanaged state. An administrator needs to claim ownership of the company by DNS validation of contoso.com before the application AppName can be provisioned.
```

このユーザーは Azure ユーザー アカウントを持っており、破棄されているか非管理対象のバイラル テナントです。 さらに、テナントには管理者がいません。

この問題を解決するには、破棄されたテナントを引き継ぐ必要があります。 「[Microsoft Entra ID の非管理対象ディレクトリを管理者として引き継ぐ](https://learn.microsoft.com/ja-jp/entra/identity/users/domains-admin-takeover)」を参照してください。 また、自分が名前空間を管理しているという直接の証拠を提供するために、問題のドメイン サフィックスに対するインターネット接続の DNS にアクセスする必要があります。 テナントが管理対象状態に戻ったら、ユーザーおよび検証済みドメイン名を残すことが組織にとって最良の選択肢かどうかをお客様と話し合います。

### Just-In-Time または "バイラル” テナントを持つゲスト ユーザーは、自分のパスワードをリセットすることはできません

ID テナントが Just-In-Time (JIT) テナントまたはバイラル テナント (つまり、独立したアンマネージド Azure テナント) である場合は、ゲスト ユーザーだけが自分のパスワードをリセットできます。 場合によっては、組織が、従業員が仕事用メール アドレスを使用してサービスにサインアップするときに作成される[バイラル テナントの管理を引き継ぎます](https://learn.microsoft.com/ja-jp/entra/identity/users/domains-admin-takeover)。 組織がバイラル テナントを引き継いだ後は、その組織の管理者しか、ユーザーのパスワードをリセットしたり SSPR を有効にしたりできなくなります。 必要に応じて、招待側の組織としては、ディレクトリからゲスト ユーザー アカウントを削除し、招待を再送信することができます。

### Azure 米国政府機関 テナントでは、B2B コラボレーションのゲストユーザーを招待できません。

Azure 米国政府機関 クラウド内では、B2B コラボレーションは、両方が Azure 米国政府機関 クラウド内にあるテナント間と、両方が B2B コラボレーションをサポートしているテナント間で有効になっています。 B2B コラボレーションをまだサポートしていないテナントにユーザーを招待すると、エラーが発生します。 詳細と制限事項については、[Microsoft Entra ID P1 および P2 のバリエーション](https://learn.microsoft.com/ja-jp/azure/azure-government/compare-azure-government-global-azure#azure-active-directory-premium-p1-and-p2)に関する記事を参照してください。

Azure 米国政府機関 クラウドの外部にある Microsoft Entra 組織と共同作業する必要がある場合は、[Microsoft クラウド設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-cloud-settings)を使用して B2B コラボレーションを有効にできます。

### テナント間アクセス ポリシーが原因で招待がブロックされる

B2B コラボレーション ユーザーを招待しようとすると、次のエラー メッセージが表示される場合があります。"この招待は、テナント間アクセス設定によってブロックされています。 自分の組織と招待するユーザーの組織両方の管理者が、テナント間のアクセス設定で招待を許可するように構成する必要があります。" このエラー メッセージは、B2B コラボレーションがサポートされているが、テナント間アクセス設定によってブロックされている場合に表示されます。 テナント間アクセス設定を確認し、設定でユーザーとの B2B コラボレーションが許可されていることを確認します。 別の Microsoft Azure クラウド内の別の Microsoft Entra 組織と共同作業を行う場合、[Microsoft クラウド設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-cloud-settings)を使用して Azure AD B2B コラボレーションを有効にすることができます。

### Microsoft B2B Cross Cloud Worker アプリケーションが無効になっているために招待がブロックされる

まれに次のメッセージが表示される場合があります。"Microsoft B2B Cross Cloud Worker アプリケーションが招待されたユーザーのテナントで無効になっているため、このアクションを完了できません。 招待されたユーザーの管理者に再有効化するように依頼してから、もう一度やり直します。" このエラーは、B2B コラボレーション ユーザーのホーム テナントで Microsoft B2B Cross Cloud Worker アプリケーションが無効にされたことを意味します。 このアプリは通常有効になっていますが、PowerShell または Microsoft Entra 管理センターを使用して、ユーザーのホーム テナントの管理者によって無効にされている可能性があります (「[ユーザーがサインインする方法を無効にする](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/disable-user-sign-in-portal)」を参照してください)。 ユーザーのホーム テナントの管理者は、PowerShell または Microsoft Entra 管理センターを使用してアプリを再有効化することができます。 管理センターで "Microsoft B2B Cross Cloud Worker" を検索してアプリを見つけて選び、再有効化することを選びます。

### Microsoft Entra ID はテナント内で `aad-extensions-app` を見つけられないというエラーが表示される

カスタム ユーザー属性やユーザー フローのようなセルフサービス サインアップ機能を使用する場合は、`aad-extensions-app. Do not modify. Used by AAD for storing user data.` という名前のアプリが自動的に作成されます。 これは、サインアップしたユーザーと収集されたカスタム属性に関する情報を格納するために、Microsoft Entra 外部 ID によって使用されます。

`aad-extensions-app` を誤って削除した場合、30 日以内なら復旧できます。 Microsoft Graph PowerShell モジュールを使用してアプリを復元できます。

1. Microsoft Graph PowerShell モジュールを起動し、`Connect-MgGraph` を実行します。
2. 削除されたアプリを復旧する Microsoft Entra テナントに対する[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)以上の権限でサインインします。
3. PowerShell コマンド `Get-MgDirectoryDeletedItem -DirectoryObjectId {id}` を実行します。 例として:

```powershell
Get-MgDirectoryDeletedItem -DirectoryObjectId '00aa00aa-bb11-cc22-dd33-44ee44ee44ee'
Id                                   DeletedDateTime
--                                   ---------------
00aa00aa-bb11-cc22-dd33-44ee44ee44ee 8/30/2021 7:37:37 AM
```

1. PowerShell コマンド `Restore-MgDirectoryDeletedItem -DirectoryObjectId {id}` を実行します。 コマンドの `{id}` の部分は、前の手順の `DirectoryObjectId` に置き換えます。

これで、復元されたアプリが Microsoft Entra 管理センターに表示されます。

### ログイン画面でポリシー エラーによってブロックされた外部アクセス

テナントにログインしようとすると、次のエラー メッセージが表示されることがあります。"ネットワーク管理者は、アクセスできる組織を制限しています。 アクセスのブロックを解除するには、IT 部門にお問い合わせください" このエラーは、テナント制限の設定に関連しています。 この問題を解決するには、[この記事](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/tenant-restrictions)の指示に従うように IT チームに依頼してください。

### Authenticator でパスキーを追加しようとすると、ユーザーがループに入る

ユーザーが Microsoft Authenticator にパスキーを追加しようとすると、 **すべてのリソース (旧称 "すべてのクラウド アプリ")**  にアクセスするときに、パスキーを展開し、フィッシングに強い認証を必要とする条件付きアクセス ポリシーを持つ組織は、ループの問題に陥る可能性があります。 詳細と考えられる回避策については、「 [認証強度条件付きアクセス ポリシー ループの作業](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey#workarounds-for-an-authentication-strength-conditional-access-policy-loop)を参照してください。

### テナント間アクセスの設定がないため、招待がブロックされています

次のメッセージが表示される場合があります: 「この招待は、組織内のテナント間アクセス設定によってブロックされます。 管理者は、この招待を許可するようにテナント間アクセス設定を構成する必要があります。」 この場合は、テナント間アクセス設定をチェックするように管理者に依頼してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/tutorial-bulk-invite"} -->
## B2B ユーザーを一括招待する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/tutorial-bulk-invite
- Summary: Microsoft Entra External ID で B2B コラボレーション ユーザーを一括招待する方法について学習します。 手順に従って CSV ファイルを準備し、アップロードして、ディレクトリ内のゲスト ユーザーを確認します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra B2B コラボレーションを使用して外部パートナーと協力する場合は、複数のゲスト ユーザーを組織に同時に招待できます。 このチュートリアルでは、Microsoft Entra 管理センターを使用して外部ユーザーに一括招待を送信する方法について説明します。 具体的には、次の手順を実行します。

- **一括招待ユーザー**を使用して、ユーザー情報と招待設定を含むコンマ区切り値 (.csv) ファイルを準備する
- .csv ファイルを Microsoft Entra ID にアップロードする
- ユーザーがディレクトリに追加されたことを確認する

### 前提条件

- Microsoft Entra ID をお持ちでない場合は、開始する前に [無料アカウント](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) を作成してください。
- 招待状の送信先となる、複数のテスト用の電子メール アカウントが必要です。 このアカウントは、組織外にある必要があります。 gmail.com や outlook.com のアドレスなどのソーシャル アカウントを含む任意の種類のアカウントを使用できます。

### ゲスト ユーザーを一括招待する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. **一括操作**&gt;**一括招待**を選択します。

    [Image: 一括招待ボタンのスクリーンショット。]
4. [ **ユーザーの一括招待** ] ページで、[ **ダウンロード** ] を選択して、招待プロパティを含む [有効な .csv テンプレート](https://learn.microsoft.com/ja-jp/entra/external-id/tutorial-bulk-invite#understand-the-csv-template) を取得します。

    [Image: csv ファイルのダウンロード ボタンのスクリーンショット。]
5. この .csv テンプレートを開いて、ゲスト ユーザーごとに 1 行追加します。 必要な値は次のとおりです。

    - **招待を送りたいユーザーのメール アドレス** - 招待を送信するユーザー。
    - **リダイレクト URL** - 招待を受け入れた後、招待されたユーザーが転送される URL。 ユーザーを [マイ アプリ] ページに転送する場合、この値を https://myapps.microsoft.com または https://myapplications.microsoft.com に変更する必要があります。

    [Image: ゲスト ユーザーが入力された csv ファイルの例のスクリーンショット。]

    注意

    **カスタマイズされた招待メッセージ**では、メッセージが正常に解析されないため、コンマを使用しないでください。
6. ファイルを保存します。
7. [ **ユーザーの一括招待** ] ページの [ **CSV ファイルのアップロード**] で、ファイルを参照します。 ファイルを選択すると、.csv ファイルの検証が開始されます。
8. ファイルの内容が検証されると、 **アップロードされたファイルが正常に** 表示されます。 エラーが存在する場合は、ジョブを送信する前にそれらを修正する必要があります。
9. ファイルが検証に合格したら、[ **送信]** を選択して、招待を追加する Azure 一括操作を開始します。
10. ジョブの状態を表示するには、[ **ここをクリック] を選択して各操作の状態を表示**します。 または、[**アクティビティ**] セクションで **[一括操作の結果**] を選択することもできます。 一括操作内の各行項目の詳細については、 **#Success**、 **# Failure**、または **Total Requests** 列の値を選択します。 障害が発生した場合は、障害の理由がリストされます。

    [Image: 一括操作の結果のスクリーンショット。]
11. ジョブが完了すると、一括操作が成功したことを示す通知が表示されます。

### CSV テンプレートについて

Microsoft Entra ゲスト ユーザーを一括で招待するのに役立つテンプレートが用意されています。 次の例のような一括アップロード CSV テンプレートをダウンロードし、入力します。

[Image: 各行と列の目的と値を説明する吹き出しを含むスプレッドシートのスクリーンショット。]

#### CSV テンプレートの構造

ダウンロードした CSV テンプレート内の行は次のとおりです。

- **バージョン番号**: バージョン番号を含む最初の行をアップロード CSV に含める必要があります。
- **列見出し**: 列見出しの形式は &lt;*Item name*&gt; [PropertyName] &lt;*Required または blank*&gt; です。 たとえば、「 `Email address to invite [inviteeEmail] Required` 」のように入力します。 テンプレートの古いバージョンの中には、微妙に異なるものもあります。
- **[例] 行**: テンプレートには、各列のサンプル値の行が含まれています。 サンプル行を削除し、独自のエントリに置き換えてください。

#### 追加ガイダンス

- アップロード テンプレートの最初の 2 行を削除または変更することはできません。アップロードを処理することができなくなります。
- 必須の列が最初に示されています。
- テンプレートに新しい列を追加することはお勧めしません。 列を追加しても無視され、処理されません。
- できるだけ頻繁に最新バーションの CSV テンプレートをダウンロードすることをお勧めします。

### ディレクトリのゲスト ユーザーを確認する

追加したゲスト ユーザーがディレクトリに存在することを Microsoft Entra 管理センターまたは PowerShell で確認します。

#### Microsoft Entra管理センターでゲスト ユーザーを表示する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. [ **表示**] で [ **ゲスト ユーザーのみ** ] を選択し、追加したユーザーが一覧表示されていることを確認します。

#### PowerShell を使用してゲスト ユーザーを表示する

PowerShell でゲスト ユーザーを表示するには、 [`Microsoft.Graph.Users` PowerShell モジュール](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/?view=graph-powershell-1.0&viewFallbackFrom=graph-powershell-beta&preserve-view=true)が必要です。 次に、`Connect-MgGraph` コマンドを使用して、管理者アカウントでサインインし、必要なスコープを承認します。

```powershell
Connect-MgGraph -Scopes "User.Read.All"
```

次のコマンドを実行します。

```powershell
 Get-MgUser -Filter "UserType eq 'Guest'"
```

招待したユーザーが、 *emailaddress* #EXT#@*domain* の形式でユーザー プリンシパル名 (UPN) と共に表示されます。 たとえば、 *lstokes\_fabrikam.com#EXT#@contoso.onmicrosoft.com*、contoso.onmicrosoft.com は招待を送信した組織です。

### リソースをクリーンアップする

必要がなくなったら、[ユーザー] ページの Microsoft Entra 管理センターのディレクトリにあるテスト ユーザー アカウントを削除するには、ゲスト ユーザーの横にあるチェック ボックスをオンにし、[削除] を選択 **します**。

または、次の PowerShell コマンドを実行してユーザー アカウントを削除することもできます。

```powershell
 Remove-MgUser -UserId "<UPN>"
```

例: `Remove-MgUser -UserId "lstokes_fabrikam.com#EXT#@contoso.onmicrosoft.com"`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/use-dynamic-groups"} -->
## 動的グループのセットアップ - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/use-dynamic-groups
- Summary: Microsoft Entra 外部 ID で動的メンバーシップ グループを作成および管理する方法について説明します。 ユーザー属性に基づいてルールを設定し、B2B コラボレーションのためのグループ メンバーシップを自動化します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

### 動的メンバーシップ グループとは

動的メンバーシップ グループは、Microsoft [Entra 管理センターで使用できる Microsoft Entra](https://entra.microsoft.com) のセキュリティ ベースの構成です。 管理者は、ユーザー属性 ( [userType](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)、部署、国/地域など) に基づいて Microsoft Entra ID で作成された動的メンバーシップ グループを設定するルールを設定できます。 メンバーを属性に基づいて自動的にセキュリティ グループに追加したり、セキュリティ グループから削除したりすることができます。 これらのグループを使用すると、アプリケーションやクラウド リソース (SharePoint サイト、ドキュメント) へのアクセスを付与したり、メンバーにライセンスを割り当てたりすることができます。 [Microsoft Entra ID の専用グループの](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups)詳細について説明します。

### 前提条件

動的メンバーシップ グループを作成して使用するには、[Microsoft Entra ID P1 または P2 ライセンス](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)が必要です。 詳細については、「 [Microsoft Entra ID で動的メンバーシップ グループの属性ベースのルールを作成](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership)する」を参照してください。

### "すべてのユーザー" の動的グループの作成

メンバーシップ ルールを使用し、テナント内のすべてのユーザーを含むグループを作成できます。 将来、ユーザーがテナントに追加されたり、テナントから削除されたりしたとき、メンバーシップは自動的に調整されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**Groups**&gt;**All groups** に移動し、[**新しいグループ**] を選択します。
3. [ **新しいグループ** ] ページの [ **グループの種類**] で、[セキュリティ] を選択 **します**。 新しい **グループのグループ名** と **グループの説明** を入力します。
4. [ **メンバーシップの種類**] で、[ **動的ユーザー**] を選択し、[ **動的クエリの追加]** を選択します。
5. [ **ルール構文** ] テキスト ボックスの上にある [編集] を選択 **します**。 [ **ルール構文の編集]** ページで、テキスト ボックスに次の式を入力します。

    ```
    user.objectId -ne null
    ```
6. [ **OK] を選択します**。 [ルール構文] ボックスにルールが表示されます。

    [Image: すべてのユーザーの動的グループのルール構文のスクリーンショット。]
7. **[保存] を選択します**。 これで、新しい動的グループには、B2B ゲスト ユーザーとメンバー ユーザーが含まれるようになります。
8. [**新しいグループ**] ページで [**作成**] を選択して、グループを作成します。

### メンバーのみのグループの作成

グループでゲスト ユーザーを除外し、テナントのメンバーのみを含める場合は、前述のように動的グループを作成しますが、[ **ルール構文** ] ボックスに次の式を入力します。

```
(user.objectId -ne null) and (user.userType -eq "Member")
```

次の図は、メンバーのみを含み、ゲストを除外するように変更された動的グループのルール構文を示しています。

[Image: ユーザーの種類がメンバーと等しいルール構文のスクリーンショット。]

### ゲストのみのグループの作成

ゲスト ユーザーにポリシー (Microsoft Entra の条件付きアクセス ポリシーなど) を適用できるように、ゲスト ユーザーのみが含まれる新しい動的グループを作成すると便利な場合もあります。 上記のように動的グループを作成しますが、[ **ルール構文** ] ボックスに次の式を入力します。

```
(user.objectId -ne null) and (user.userType -eq "Guest")
```

次の図は、ゲストのみを含み、メンバー ユーザーを除外するように変更された動的グループのルール構文を示しています。

[Image: ユーザーの種類が guest であるルール構文のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/user-flow-add-custom-attributes"} -->
## カスタム属性を追加する - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/user-flow-add-custom-attributes
- Summary: Microsoft Entra 外部 IDのセルフサービス サインアップ フローにカスタム属性を追加する方法について説明します。 ゲスト アカウントに格納されている属性のセットを拡張し、ユーザー エクスペリエンスをカスタマイズします。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ヒント

この記事の対象は、従業員テナントでの B2B コラボレーションのユーザー フローです。 外部テナントの詳細については、「外部テナントの [サインアップ時にカスタム ユーザー属性を収集する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-define-custom-attributes)」を参照してください。

アプリケーションごとに、サインアップ中に収集する情報の要件が異なる場合があります。 Microsoft Entra 外部 IDには、名前、姓、市区町村、郵便番号などの属性に格納された情報の組み込みセットが付属しています。 Microsoft Entra 外部 IDを使用すると、外部ユーザーがユーザー フローを介してサインアップするときに、ゲスト アカウントに格納される属性のセットを拡張できます。

Microsoft Entra 管理センターでカスタム属性を作成し、[self-service サインアップ ユーザー フロー](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow)で使用できます。 これらの属性は、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/microsoft-graph-operations) を使用して読み書きすることもできます。 Microsoft Graph API では、拡張機能属性を使用したユーザーの作成と更新がサポートされています。 Graph API内の拡張属性には、規則 `extension_<extensions-app-id>_attributename` を使用して名前が付けられます。 次に例を示します。

```JSON
"extension_831374b3bd5041bfaa54263ec9e050fc_loyaltyNumber": "212342"
```

`<extensions-app-id>` は、ご自身のテナントに固有です。 この識別子を見つけるには、**Entra ID**&gt;**アプリの登録**&gt;**All applications** に移動します。 "aad-extensions-app" で開始されるアプリを検索して、それを選択します。 アプリの [概要] ページの [アプリケーション (クライアント) ID] を書き留めます。

### カスタム属性を作成する

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[User Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator) としてサインインします。
2. **Entra ID**&gt;**External id**&gt;**Overview** に移動します。
3. **[カスタムのユーザー属性]** を選択します。 使用可能なユーザー属性が一覧表示されます。

    [Image: カスタム ユーザー属性が選択されたMicrosoft Entra 管理センターの外部 ID の概要ページのスクリーンショット。]
4. 属性を追加するには、 **[追加]** を選択します。
5. **[属性の追加]** ペインで、次の値を入力します。

    - **[名前]** - カスタム属性の名前を指定します ("Shoe size" など)。
    - **[データ型]** - データ型を選択します ( **[String]** 、 **[Boolean]** 、または **[Int]** )。
    - **[説明]** - 必要に応じて、内部使用のためにカスタム属性の説明を入力します。 この説明は、ユーザーには表示されません。

    [Image: カスタム ユーザー属性を作成する前の [名前]、[データ型]、[説明] フィールドを示す [属性の追加] ペインのスクリーンショット。]
6. **［作成］** を選択します

カスタム属性をユーザー属性の一覧に追加すると、ユーザー フロー内でそれを使用することができるようになります。 ただしその属性は、任意のユーザー フロー内で初めて使用される際にのみ作成されます。 新しく追加されたカスタム属性を含むユーザー フローを使用して新しいユーザーを作成したら、[Microsoft Graph Explorer](https://developer.microsoft.com/graph/graph-explorer) でオブジェクトを照会できます。 これで、ユーザー オブジェクト上でサインアップ中に収集される属性の一覧に、**ShoeSize** が表示されるようになります。 アプリケーションからGraph APIを呼び出して、ユーザー オブジェクトに追加された後、この属性からデータを取得できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/user-flow-customize-language"} -->
## Microsoft Entra ユーザー フローでの言語のカスタマイズ - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/user-flow-customize-language
- Summary: Microsoft Entra 外部 ID でのユーザー フローの言語エクスペリエンスのカスタマイズについてご確認ください。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ヒント

この記事の対象は、従業員テナントでの B2B コラボレーションのユーザー フローです。 外部テナントの詳細については、「 [認証エクスペリエンスの言語をカスタマイズする」を](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-customize-languages-customers)参照してください。

Microsoft Entra 外部 ID での言語のカスタマイズにより、ユーザー フローはユーザーのニーズに合わせてさまざまな言語に対応できます。 Microsoft では、 36 言語の翻訳を提供しています。 この記事では、エクスペリエンスが 1 つの言語でのみ提供されている場合でも、 [属性コレクション ページで属性](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow#select-the-layout-of-the-attribute-collection-form)名をカスタマイズする方法について説明します。

### 言語のカスタマイズのしくみ

既定では、一貫したサインアップ エクスペリエンスを保証するために、サインアップしているユーザーに対して言語のカスタマイズが有効になります。 言語を使用して、サインアップ中に属性コレクション プロセスの一部としてユーザーに表示される文字列を変更できます。 [カスタム ユーザー属性](https://learn.microsoft.com/ja-jp/entra/external-id/user-flow-add-custom-attributes)を使用している場合は、独自の翻訳を指定する必要があります。

### 文字列のカスタマイズ

言語のカスタマイズを使うと、ユーザー フローの文字列をカスタマイズできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[外部 ID ユーザー フロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#external-id-user-flow-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[外部 ID]**&gt;**[ユーザー フロー]** に移動します。
3. 翻訳を有効にするユーザー フローを選択します。
4. [ **言語] を選択します**。
5. ユーザー フロー **の [言語** ] ページで、カスタマイズする言語を選択します。
6. **[属性コレクション] ページ**を展開します。
7. [ **既定値のダウンロード** ] を選択します (以前にこの言語を編集した場合はオーバーライドを **ダウンロード** します)。

上記の手順により、文字列の編集を開始する際に使用できる JSON ファイルを入手できます。

[Image: [属性コレクション] ページの [既定のダウンロード] オプションを示すユーザー フロー言語ページのスクリーンショット。]

#### ページ上の文字列を変更する

1. 前の手順でダウンロードした JSON ファイルを JSON エディターで開きます。
2. 変更する要素を探します。 探している文字列の `StringId` を見つけるか、変更する `Value` 属性を見つけます。
3. `Value` 属性を表示したい内容に更新します。
4. 変更するすべての文字列について、`Override` を `true` に変更します。 `Override` 値が `true` に変更されていない場合、そのエントリは無視されます。
5. ファイルを保存し、 変更をアップロードします。

[Image: オーバーライド JSON ファイルをアップロードする場所を示す言語カスタマイズ ワークフローのスクリーンショット。]

#### 拡張属性を変更する

カスタム ユーザー属性の文字列を変更する場合や、JSON に追加する場合は、次の形式を使います。

```JSON
{
  "LocalizedStrings": [
    {
      "ElementType": "ClaimType",
      "ElementId": "extension_<ExtensionAttribute>",
      "StringId": "DisplayName",
      "Override": true,
      "Value": "<ExtensionAttributeValue>"
    }
    [...]
}
```

`<ExtensionAttribute>` をカスタム ユーザー属性の名前に置き換えます。

`<ExtensionAttributeValue>` を表示する新しい文字列に置き換えます。

#### LocalizedCollections を使って値の一覧を提供する

応答の値セットの一覧を指定する場合は、`LocalizedCollections` 属性を作成する必要があります。 `LocalizedCollections` は、`Name` と `Value` のペアの配列です。 項目は一覧表示された順序で表示されます。 `LocalizedCollections` を追加するには、次の形式を使います。

```JSON
{
  "LocalizedStrings": [...],
  "LocalizedCollections": [{
      "ElementType":"ClaimType",
      "ElementId":"<UserAttribute>",
      "TargetCollection":"Restriction",
      "Override": true,
      "Items":[
           {
                "Name":"<Response1>",
                "Value":"<Value1>"
           },
           {
                "Name":"<Response2>",
                "Value":"<Value2>"
           }
     ]
  }]
}
```

- `ElementId` は、この `LocalizedCollections` 属性が応答になるユーザー属性です。
- `Name` は、ユーザーに表示される値です。
- `Value` は、このオプションが選択された場合に要求で返される値です。

#### 変更のアップロード

1. JSON ファイルの変更が完了したら、テナントに戻ります。
2. [ **ユーザー フロー** ] を選択し、翻訳を有効にするユーザー フローを選択します。
3. [ **言語] を選択します**。
4. 翻訳する言語を選びます。
5. **[属性コレクション] ページ**を選択します。
6. フォルダー アイコンを選び、アップロードする JSON ファイルを選びます。
7. 変更がユーザー フローに自動的に保存されます。 オーバーライドは、[ **構成済み** ] タブにあります。
8. カスタマイズしたオーバーライド ファイルを削除またはダウンロードするには、言語を選択し、[ **属性コレクション] ページ**を展開します。

[Image: 構成された言語のオーバーライドと、オーバーライド JSON ファイルをダウンロードまたは削除するオプションのスクリーンショット。]

### 関連情報

#### オーバーライドとしてのページ UI カスタマイズ ラベル

言語のカスタマイズを有効にすると、ページ UI のカスタマイズを使った、ラベルの以前の編集内容は、英語 (en) の JSON ファイルに保存されます。 引き続き、言語のカスタマイズで言語リソースをアップロードして、ラベルなどの文字列を変更できます。

#### 翻訳を更新する

Microsoft は、最新の翻訳を提供するよう努めています。 マイクロソフトは、継続的に翻訳を改善し、コンプライアンスを維持します。 バグやグローバルな用語の変更を特定し、ユーザー フローでシームレスに機能する更新プログラムを作成します。

#### 右から左への言語サポート

Microsoft は現在、右から左へ記述する言語のサポートを提供していませんが、カスタム ロケールと CSS を使用して文字列の表示方法を変更できます。 この機能が必要な場合は、 [Azure フィードバック](https://feedback.azure.com/d365community/idea/10a7e89c-c325-ec11-b6e6-000d3a4f0789)で投票してください。

#### ソーシャル ID プロバイダーの翻訳

Microsoft は、`ui_locales` OIDC パラメーターをソーシャル ログインに提供しています。 ただし、Facebook や Google などの一部のソーシャル ID プロバイダーは、それを利用していません。

#### ブラウザーの動作

Chrome と Firefox はどちらも、設定されている言語を要求します。 言語がサポートされている場合は、既定値の代わりにその言語が表示されます。 Microsoft Edge は現在、言語を要求せず、既定の言語を使用します。

### サポートされている言語

Microsoft Entra 外部 IDには、次の言語のサポートが含まれています。 ユーザー フロー言語は、Microsoft Entra 外部 IDによって提供されます。 多要素認証通知言語は、 [Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)によって提供されます。

| Language | 言語コード | ユーザー フロー | 多要素認証通知 |
| --- | --- | --- | --- |
| アラビア語 | ar | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| ブルガリア語 | ビージー | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| ベンガル語 | BNの | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| カタロニア語 | カリフォルニア州 | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| チェコ語 | CS (プログラミング言語) | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| デンマーク語 | ダ | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ドイツ語 | de | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ギリシャ語 | エル | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| 英語 | en | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| スペイン語 | es | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| エストニア語 | et | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| バスク語 | 欧州 | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| フィンランド語 | FI | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| フランス語 | フランス | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ガリシア語 | gl | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| グジャラート語 | gu | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| ヘブライ語 | he | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| ヒンディー語 | こんにちは | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| クロアチア語 | 時間 | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ハンガリー語 | hu | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| インドネシア語 | ID | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| イタリア語 | it | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| 日本語 | ja | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| カザフ語 | kk | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| カンナダ語 | kn | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| 韓国語 | ko | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| リトアニア語 | lt | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| ラトビア語 | レヴ | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| マラヤーラム語 | ml | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| マラーティー語 | mr | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| マレー語 | ms | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ノルウェー語ブークモール | nb | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| オランダ語 | nl | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ノルウェー語 | いいえ | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| パンジャーブ語 | お父さん | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| ポーランド語 | pl | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ポルトガル語 - ブラジル | pt-br | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ポルトガル語 - ポルトガル | pt-pt | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ルーマニア語 | ロ | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ロシア語 | ru | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| スロバキア語 | sk | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| スロベニア語 | sl | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| セルビア語 - キリル | SR-クリル-CS | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| セルビア語 - ラテン | sr-latn-cs | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| スウェーデン語 | スウェーデン語 | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| タミル語 | タ | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| テルグ語 | te | [Image: 緑色のチェック マーク。] | [Image: いいえを示す X。] |
| タイ語 | th | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| トルコ語 | tr | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| ウクライナ語 | イギリス | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| ベトナム語 | vi | [Image: いいえを示す X。] | [Image: 緑色のチェック マーク。] |
| 中国語 - 簡体字 | zh-hans | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
| 中国語 - 繁体字 | zh-hant | [Image: 緑色のチェック マーク。] | [Image: 緑色のチェック マーク。] |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/user-properties"} -->
## B2B ゲスト ユーザーのプロパティ - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/user-properties
- Summary: Microsoft Entra 外部 ID の B2B ゲスト ユーザーのプロパティについて説明します。 ユーザーの種類、認証方法、ゲスト ユーザーのアクセスとアクセス許可を管理する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

B2B コラボレーションは、自分の組織外のユーザーやパートナーと共同作業を行うことができる Microsoft Entra 外部 ID の機能です。 B2B コラボレーションでは、外部ユーザーが自分の資格情報を使用して Microsoft Entra ワークフォース テナントにサインインするように招待されます。 この B2B コラボレーション ユーザーは、共有するアプリとリソースにアクセスできます。 B2B コラボレーション ユーザーのユーザー オブジェクトは、従業員と同じディレクトリに作成されます。 B2B コラボレーション ユーザー オブジェクトは、既定でディレクトリ内の特権が制限されており、従業員のように管理できます (たとえば、グループに追加したり、アプリケーションに割り当てたりします)。 この記事では、このユーザー オブジェクトのプロパティとその管理方法について説明します。

次の表では、B2B コラボレーション ユーザーについて、認証方法 (内部または外部) と組織 (ゲストまたはメンバー) との関係に基づいて説明します。

[Image: B2B コラボレーション ユーザーを示す図。]

- **外部ゲスト:** 一般的に外部ユーザーまたはゲストと見なされるほとんどのユーザーは、このカテゴリに分類されます。 この B2B コラボレーション ユーザーは、外部 Microsoft Entra 組織または外部 ID プロバイダー (ソーシャル ID など) にアカウントを持ち、リソース組織のゲストレベルのアクセス許可を持っています。 リソース Microsoft Entra ディレクトリに作成されるユーザー オブジェクトの UserType は "ゲスト" です。
- **外部メンバー:**この B2B コラボレーション ユーザーは、外部Microsoft Entra組織または外部 ID プロバイダー (ソーシャル ID など) のアカウントを持ち、組織内のリソースへのメンバー レベルのアクセス権を持っています。 このシナリオがよく見られるのは、複数のテナントで構成される組織において、ユーザーが大規模な組織の一部と見なされ、組織の他のテナント内のリソースに対するメンバーレベルのアクセス許可を必要とする場合です。 リソース Microsoft Entra ディレクトリに作成されるユーザー オブジェクトの UserType は "メンバー" です。
- **内部ゲスト:** Microsoft Entra B2B コラボレーションが存在する前は、多くの組織が、ディストリビューター、サプライヤー、ベンダー、その他のパートナーと連携するために、それらの相手向けに内部アカウントを作成していました。 これらの外部ユーザーは、ユーザー オブジェクトの UserType プロパティを Guest に設定することでゲストとして指定されました。 このような内部ゲスト ユーザーがいる場合は、代わりに B2B コラボレーションを使用して自身の資格情報を使用できるように招待できます。これにより、外部 ID プロバイダーが認証とアカウントのライフサイクルを管理できるようになります。
- **内部メンバー:** これらのユーザーは、組織の従業員と見なされます。 ユーザーは、Microsoft Entra ID を介して内部的に認証を行い、リソース Microsoft Entra ディレクトリ内に作成されるユーザー オブジェクトの UserType は "メンバー" になります。

選択するユーザーの種類には、アプリまたはサービスに関して次の制限があります (ただし、これらに限定されません)。

| アプリまたはサービス | 制限事項 |
| --- | --- |
| Azure Virtual Desktop | 制限事項については、[Azure Virtual Desktop の前提条件](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/prerequisites#users)を参照してください。 |
| Microsoft Teams | 制限事項については、「[他のMicrosoft 365クラウド環境からのゲストとの連携](https://learn.microsoft.com/ja-jp/microsoft-365/solutions/collaborate-guests-cross-cloud)を参照してください。 |

重要

すべての新しいテナントと、明示的に無効にしていない既存のテナントに対して、[電子メール ワンタイム パスコード](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)機能が既定で有効になりました。 この機能をオフにすると、フォールバック認証方法は、Microsoft アカウントの作成を招待者に求める方法です。

### 招待の利用

では、Microsoft Entra B2B コラボレーション ユーザーが Microsoft Entra 外部 ID でどのように見えるか確認してみましょう。

#### 招待に応じる前

B2B コラボレーション ユーザー アカウントは、ゲスト ユーザー自身の資格情報を使用して共同作業するようにゲスト ユーザーを招待した結果です。 招待が最初にゲスト ユーザーに送信されると、アカウントがテナントに作成されます。 認証はゲスト ユーザーの ID プロバイダーによって実行されるため、このアカウントには関連付けられた資格情報はありません。 ディレクトリ内のゲスト ユーザー アカウントの **[ID]** プロパティは、ゲストが招待と引き換えに応じるまでホストの組織ドメインに設定されます。 招待を送信するユーザーは、ゲスト ユーザー アカウントの**スポンサー**属性の既定値として追加されます。 管理センターで、招待されたユーザーのプロファイルに、[ **招待] の状態** が **[承諾待ち] と**表示されます。 Microsoft Graph API を使用して `externalUserState` のクエリを実行すると、 `Pending Acceptance`が返されます。

[Image: 引き換え前のユーザー プロファイルのスクリーンショット。]

#### 招待に応じた後

B2B コラボレーション ユーザーが招待を受け入れると、ユーザーの ID プロバイダーに基づいて **ID** プロパティが更新されます。

- B2B コラボレーション ユーザーが別の外部 ID プロバイダーの Microsoft アカウントまたは資格情報を使用している場合、 **ID** は、 **Microsoft アカウント**、 **google.com**、 **facebook.com** などの ID プロバイダーを反映します。

    [Image: 引き換え後のユーザー プロファイルのスクリーンショット。]
- B2B コラボレーション ユーザーが別の Azure AD 組織の資格情報を使用している場合、**ID** は **ExternalAzureAD** です。
- 内部資格情報を使用する外部ユーザーの場合、 **ID** プロパティはホストの組織ドメインに設定されます。 **"ディレクトリ同期"** プロパティは、アカウントが組織のオンプレミス Active Directory に所属していて Azure AD と同期されている場合は **"はい"**、アカウントがクラウド専用の Microsoft Entra アカウントの場合は **"いいえ"** になります。 ディレクトリ同期情報は、Microsoft Graph の `onPremisesSyncEnabled` プロパティを介して取得することもできます。

### Microsoft Entra B2B コラボレーション ユーザーの主要なプロパティ

#### ユーザー プリンシパル名

B2B コラボレーション ユーザー オブジェクト (ゲスト ユーザー) の UPN には、ゲスト ユーザーの電子メールの後に #EXT# が続き、その後に tenantname.onmicrosoft.com が含まれます。 たとえば、ユーザー john@contoso.com がディレクトリ fabrikam に外部ユーザーとして追加された場合、その UPN は john\_contoso.com#EXT#@fabrikam.onmicrosoft.com。

#### ユーザー タイプ

このプロパティは、ユーザーとホスト テナントとの関係を示します。 このプロパティは次の 2 つの値を取ります。

- **メンバー:** この値は、ホスト組織の従業員であり、組織の給与支給対象のユーザーであることを示します。 たとえば、このユーザーは、内部専用のサイトにアクセスできることが想定されます。 このユーザーは外部コラボレーターとは見なされません。
- **ゲスト:** この値は、外部コラボレーター、パートナー、顧客など、会社の内部と見なされないユーザーを示します。 このようなユーザーに、最高経営責任者 (CEO) の社内メモの送信や各種手当の給付が行われることは想定されません。

注

UserType は、ユーザーのサインイン方法、ユーザーのディレクトリ ロールなどとは関係ありません。 このプロパティは、単にユーザーとホスト組織との関係を示しており、組織はこのプロパティに基づくポリシーを強制できます。

#### アイデンティティーズ

このプロパティは、ユーザーのプライマリ ID プロバイダーを示します。 ユーザーは、ユーザー プロファイルにある**ID**の次のリンクを選択するか、Microsoft Graph API を使用して `identities`プロパティに対してクエリを実行することで表示できる ID プロバイダーを複数持つことができます。

注

ID と UserType は、独立したプロパティです。 ID の値は、UserType の特定の値を意味するものではありません。

| ID プロパティの値 | サインイン状態 |
| --- | --- |
| ExternalAzureAD | このユーザーは外部組織に所属し、他の組織に属している Microsoft Entra アカウントを使用して認証を行います。 |
| Microsoft アカウント | このユーザーは Microsoft アカウントに所属し、Microsoft アカウントを使用して認証を行います。 |
| {ホストのドメイン} | このユーザーは、この組織に属している Microsoft Entra アカウントを使用して認証されます。 |
| google.com | このユーザーは Gmail アカウントを持ち、他の組織にセルフサービスを使用してサインアップしています。 |
| facebook.com | このユーザーは Facebook アカウントを持ち、他の組織にセルフサービスを使用してサインアップしています。 |
| メール | このユーザーは、Microsoft Entra 外部 ID 電子メール ワンタイム パスコード (OTP) を使用してサインアップしました。 |
| {発行者 URI} | このユーザーは、ID プロバイダーとして Microsoft Entra ID を使用しないが、代わりに Security Assertion Markup Language (SAML)/WS-Fed ベースの ID プロバイダーを使用する外部組織に所属しています。 発行者 URI は、IDフィールドがクリックされた場合に表示されます。 |

外部ユーザーの電話によるサインインはサポートされていません。 B2B アカウントでは、ID プロバイダーとして `phone` 値を使用することはできません。

#### ディレクトリ同期済み

**"ディレクトリ同期済み"** プロパティは、ユーザーがオンプレミスの Active Directory と同期され、オンプレミスで認証されるかどうかを示します。 このプロパティは、アカウントが組織のオンプレミス Active Directory に所属していて Microsoft Entra ID と同期されている場合は **"はい"**、アカウントがクラウド専用の Microsoft Entra アカウントの場合は **"いいえ"** になります。 Microsoft Graph では、"ディレクトリ同期済み" プロパティは `onPremisesSyncEnabled` に対応します。

### Microsoft Entra B2B ユーザーをゲストではなくメンバーとして追加できるか

通常、Microsoft Entra B2B ユーザーとゲスト ユーザーは同義です。 そのため、Microsoft Entra B2B コラボレーション ユーザーは、既定では **UserType** が **"ゲスト"** に設定されたユーザーとして追加されます。 ただし、一部のケースでは、パートナー組織がより大きな組織のメンバーであり、ホスト組織もその組織に所属しています。 そのような場合は、ホスト組織がパートナー組織のユーザーをゲストではなくメンバーとして扱いたいことがあります。 Microsoft Entra B2B Invitation Manager API を使用して、パートナー組織のユーザーをホスト組織にメンバーとして追加または招待します。

### ディレクトリのゲスト ユーザーのフィルター処理

[**ユーザー**] リストでは、[**フィルターの追加**] を使用して、ディレクトリ内のゲスト ユーザーのみを表示できます。

[Image: ゲストのユーザーの種類フィルターを追加する方法を示すスクリーンショット。]

[Image: ゲスト ユーザーのフィルターを示すスクリーンショット。]

### UserType の変換

Microsoft Entra 管理センターでユーザーのプロファイルを編集するか、PowerShell を使用して、UserType を "メンバー" から "ゲスト" に、またはその逆に変換することができます。 ただし、UserType プロパティはユーザーと組織の関係を表しています。 そのため、このプロパティは、ユーザーと組織の関係が変化した場合にのみ変更するようにします。 ユーザーの関係が変化した場合に、ユーザー プリンシパル名 (UPN) を変更する必要はありますか。 また、同じリソースへのアクセス権を引き続きユーザーに持たせる必要がありますか。 メールボックスを割り当てる必要があるか、などの疑問です。

### ゲスト ユーザーのアクセス許可

ゲスト ユーザーは、[既定でディレクトリ アクセス許可を制限されています](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)。 自分のプロファイルの管理や自分のパスワードの変更、他のユーザー、グループ、アプリに関する情報の取得を行うことができる。 ただし、すべてのディレクトリ情報は読み取れません。

B2B ゲスト ユーザーは、Microsoft Teams共有チャネルではサポートされていません。 共有チャネルへのアクセスについては、 [B2B 直接接続](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-direct-connect-overview)を参照してください。

ゲスト ユーザーに、より高い権限を付与したい場合があります。 ゲスト ユーザーを任意のロールに追加することができます。また、メンバーと同じ権限を付与するために、ディレクトリでの既定のゲスト ユーザー制限を削除することもできます。 既定の制限を無効にして、会社のディレクトリのゲスト ユーザーにメンバー ユーザーと同じアクセス許可を持たせることができます。 詳細については、「 [Microsoft Entra 外部 ID でゲスト アクセス許可を制限](https://learn.microsoft.com/ja-jp/entra/identity/users/users-restrict-guest-permissions)する」を参照してください。

[Image: ユーザー設定の [外部ユーザー] オプションを示すスクリーンショット。]

### Exchange のグローバル アドレス一覧にゲスト ユーザーを表示できますか。

はい。 既定では、ゲスト オブジェクトは組織のグローバル アドレス一覧には表示されませんが、Microsoft Graph PowerShell を使用してそれらを表示できます。 詳細については、[Microsoft 365 グループごとのゲスト アクセスに関する記事](https://learn.microsoft.com/ja-jp/microsoft-365/solutions/per-group-guest-access)の「グローバル アドレス一覧にゲストを追加する」を参照してください。

### ゲスト ユーザーのメール アドレスを更新できますか。

ゲスト ユーザーが招待を承諾し、後でメール アドレスを変更した場合、新しいメールはディレクトリ内のゲスト ユーザー オブジェクトと自動的に同期されません。 メールのプロパティは、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/user) を介して作成されます。 メールのプロパティは、Microsoft Graph API、Exchange 管理センター、または [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/exchange/set-mailuser) 経由で更新できます。 この変更は、Microsoft Entra ゲスト ユーザー オブジェクトに反映されます。

### 内部ゲスト ユーザーのパスキー

パスキー (FIDO2) の登録と認証は、内部ゲスト ユーザー向けに一般提供されています。 これらのユーザーの **UserType** は **Guest** に設定されており、その認証情報はお客様の Microsoft Entra テナントで管理されています。

パスキーを使用するには、内部ゲスト ユーザーが認証方法ポリシーで **Passkey (FIDO2)** を有効にし、該当する登録要件を満たしている必要があります。 セットアップ手順と要件については、[「組織のパスキー (FIDO2) を有効にする」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2)を参照してください。

外部ユーザーは、ゲストでもメンバーでも、現在、アクセスするアプリとリソースをホストしているテナントであるリソース テナントにパスキーを登録できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/what-is-b2b"} -->
## B2B コラボレーションMicrosoft Entraとは - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b
- Summary: 認証と ID アクセス管理に外部 ID を使用して、外部 ID、ビジネス パートナー、ゲストとアプリを共有するための B2B Collaboration について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra 外部 ID には、従業員がビジネス パートナーやゲストと安全に連携できるコラボレーション機能が含まれています。 ワークフォース テナントでは、B2B コラボレーションを使用して、会社のアプリケーションやサービスをゲストと共有しながら、独自の企業データを制御できます。 Microsoft Entra ID を所有していない場合や IT 部門が存在していない場合でも、外部パートナーとセキュリティで保護された状態で作業できます。

[Image: B2B コラボレーションを示す図。]

単純な招待と受諾プロセスによって、パートナーは各自の資格情報を使用して、貴社のリソースにアクセスできます。 セルフサービス サインアップ ユーザー フローを有効にして、ゲストに自分でアプリまたはリソースにサインアップさせることもできます。 招待を引き換えた、またはサインアップを完了したゲストは、ディレクトリでユーザー オブジェクトとして表現されます。 これらの B2B コラボレーション ユーザーのユーザー タイプは通常、"guest" に設定され、ユーザー プリンシパル名には #EXT# 識別子が含まれます。

開発者は、Microsoft Entra の B2B API を使用して、招待プロセスをカスタマイズしたり、セルフサービス サインアップ ポータルなどのアプリケーションを作成したりできます。 ゲスト ユーザーに関連したライセンスと価格情報については、「[Microsoft Entra 外部 ID の課金モデル](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing)」を参照してください。

重要

すべての新しいテナントと、明示的に無効にしていない既存のテナントに対して、[電子メール ワンタイム パスコード](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)機能が既定で有効になりました。 この機能をオフにすると、フォールバック認証方法は、Microsoft アカウントの作成を招待者に求める方法です。

### パートナーの ID を使用してパートナーとコラボレーションする

Microsoft Entra B2B では、パートナーが各自の ID 管理ソリューションを使用するため、組織では外部の管理オーバーヘッドが発生しません。 ゲスト ユーザーは、各自の職場、学校、またはソーシャルの ID を使用して、アプリとサービスにサインインします。

- パートナーは、Microsoft Entra アカウントがあるかどうかにかかわらず、独自の ID と資格情報を使用します。
- 外部アカウントまたはパスワードを管理する必要はありません。
- アカウントの同期もアカウントのライフ サイクルの管理も必要ありません。

### 他の組織との B2B コラボレーションを管理する

B2B コラボレーションは既定で有効ですが、包括的な管理設定によって、外部のパートナーや組織との受信と送信の B2B コラボレーションを制御できます。

- **テナント間アクセス設定。** 他の Microsoft Entra 組織との B2B コラボレーションでは、[テナント間アクセス設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)を使用して、どのユーザーがどのリソースで認証できるかを制御します。 受信および送信の B2B コラボレーションを管理し、特定のユーザー、グループ、アプリケーションへのアクセスのスコープを設定します。 すべての外部組織に適用される既定の構成を設定してから、組織に固有の個別設定を必要に応じて作成します。 テナント間アクセス設定を使用して、他の Microsoft Entra 組織からの多要素 (MFA) およびデバイスの信頼性情報 (準拠している信頼性情報および Microsoft Entra ハイブリッド参加済み信頼性情報) を信頼することもできます。
- **外部コラボレーションの設定。**[外部コラボレーション設定](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)を使用して、ゲストとして組織に外部ユーザーを招待できるユーザーを定義します。 既定では、組織内のすべてのユーザー (B2B コラボレーションのゲスト ユーザーを含む) が、B2B コラボレーションに外部ユーザーを招待できます。 招待を送信する機能を制限する場合、ユーザー全員に対して招待をオンまたはオフにしたり、特定のロールに対して招待を制限することができます。 また、B2B 固有のドメインを許可またはブロックしたり、ディレクトリへのゲスト ユーザー アクセスに制限を設定したりすることもできます。

これらの設定は、B2B コラボレーションの 2 つの異なる側面を管理するために使用されます。 テナント間アクセス設定は、ユーザーが外部の Microsoft Entra テナントで認証できるかどうかを制御します。 受信と送信の両方の B2B コラボレーションに適用されます。 これに対し、外部コラボレーション設定では、どの組織内ユーザーが B2B コラボレーションの招待を任意の組織からのゲストに送信することが許可されるかを制御します。

#### テナント間アクセスと外部コラボレーション設定の連携のしくみ

特定の外部 Microsoft Entra 組織との B2B コラボレーションを検討している場合は、テナント間アクセス設定でその組織との B2B コラボレーションを許可するかどうかを決定します。 また、外部コラボレーション設定で、ユーザーがその組織のドメインに招待を送信できるかどうかを検討します。 次に例をいくつか示します。

- **例 1**: 事前に外部コラボレーション設定で、ブロックされているドメインの一覧に `adatum.com` (Microsoft Entra 組織) を追加しましたが、テナント間アクセス設定では、すべての Microsoft Entra 組織に対して B2B コラボレーションが有効になっています。 この場合、最も制限の厳しい設定が適用されます。 外部コラボレーション設定により、ユーザーは `adatum.com` でユーザーに招待を送信できなくなります。
- **例 2**: テナント間アクセス設定で Fabrikam との B2B コラボレーションを許可しますが、外部コラボレーション設定でブロックされたドメインに `fabrikam.com` を追加します。 ユーザーは新しい Fabrikam ビジネス ゲストを招待できませんが、既存の Fabrikam ゲストは引き続き B2B コラボレーションを使用できます。

注

Microsoft 2025 年 7 月に B2B コラボレーションのゲスト ユーザー サインイン エクスペリエンスの更新プログラムのロールアウトを開始し、ロールアウトは 2025 年末までに完了しました。 この更新プログラムでは、ゲスト ユーザーは自分の組織のサインイン ページにリダイレクトされ、資格情報が提供されます。 ゲスト ユーザーには、ホーム テナントのブランドと URL エンドポイントが表示されます。 自分の組織で認証が成功すると、サインインを完了するためにゲスト ユーザーが組織に返されます。

#### 他のMicrosoft クラウドとの B2B コラボレーションを管理する

Microsoft Azure クラウド サービスは、物理的に分離された Azure のインスタンスである独立した国内クラウドで利用できます。 組織は、グローバル クラウドと国内クラウドの境界を越えて組織やユーザーと共同作業する必要性をますます認識しています。 Microsoft クラウド設定を使用すると、以下の Microsoft Azure クラウド間で B2B の相互コラボレーションを確立できます。

- Microsoft Azure グローバル クラウドと [Microsoft Azure Government](https://learn.microsoft.com/ja-jp/azure/azure-government/)
- Microsoft Azure グローバル クラウドと [21Vianet によって運営される Microsoft Azure](https://learn.microsoft.com/ja-jp/azure/china/)

異なるクラウド内のテナント間で B2B コラボレーションを設定するには、両方のテナントで Microsoft クラウド設定を構成して、他のクラウドとのコラボレーションを有効にします。 その後、各テナントは、もう一方のクラウド内のテナントとの間で、受信と送信のテナント間 アクセスを構成します。 詳細については、[Microsoft クラウドの設定](https://learn.microsoft.com/ja-jp/entra/external-id/cross-cloud-settings)に関するページを参照してください。

### Microsoft Entra 管理センターからゲスト ユーザーを簡単に招待する

管理者は、管理センターでゲスト ユーザーを組織に簡単に追加できます。

- 新しいユーザーを追加するときと同様の方法で Microsoft Entra ID に[新しいゲスト ユーザーを作成](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-quickstart-add-guest-users-portal)する。
- ゲスト ユーザーをアプリまたはグループに割り当てる。
- 引き換えリンクを含む[招待メールを送信](https://learn.microsoft.com/ja-jp/entra/external-id/invitation-email-elements)するか、共有するアプリへの直接リンクを送信します。

[Image: [新しいゲスト ユーザー] 招待入力ページを示すスクリーンショット。]

- ゲスト ユーザーは、いくつかの簡単な引き換え手順に従ってサインインします。

[Image: [アクセス許可の確認] ページのスクリーンショット。]

### セルフサービス サインアップを許可する

セルフサービス サインアップ ユーザー フローを使用すると、アプリにアクセスしようとするゲストのためにサインアップ エクスペリエンスを作成できます。 サインアップ フローの一部として、さまざまなソーシャル ID プロバイダーまたはエンタープライズ ID プロバイダーのオプションを提供したり、ユーザーに関する情報を収集したりすることができます。 セルフサービス サインアップとその設定方法については、[こちら](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-overview)を参照してください。

また、API コネクタを使用して、セルフサービス サインアップ ユーザー フローを外部クラウド システムと統合することもできます。 カスタム承認ワークフローを使用して接続したり、本人確認を実行したり、ユーザー指定の情報を検証したりできます。

[Image: ユーザー フロー ページを示すスクリーンショット。]

### ポリシーを使用してアプリとサービスを安全に共有する

認証および認可ポリシーを使用して、会社のコンテンツを保護できます。 多要素認証などの条件付きアクセス ポリシーを次のように適用できます。

- テナント レベルで
- アプリケーション レベルで
- 特定のゲストユーザーに対して、企業のアプリケーションとデータを保護するために

[Image: [条件付きアクセス] オプションを示すスクリーンショット。]

### アプリケーションとグループの所有者が自分のゲスト ユーザーを管理できるようにする

ゲスト ユーザー管理をアプリケーション所有者に委任できます。 これにより、Microsoft アプリケーションであるかどうかに関わらず、共有したい任意のアプリケーションにゲスト ユーザーを直接追加できるようになります。

- 管理者は、セルフサービス アプリとグループ管理を設定します。
- 管理者以外のユーザーは、 [アクセス パネル](https://myapps.microsoft.com) を使用して、アプリケーションまたはグループにゲスト ユーザーを追加します。

[Image: ゲスト ユーザーのアクセス パネルを示すスクリーンショット。]

### B2B ゲスト ユーザーのオンボード エクスペリエンスをカスタマイズする

貴社のニーズに応じて、外部のパートナーの受け入れ方法をカスタマイズすることができます。

- [Microsoft Entra のエンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)を使用して、[外部ユーザーのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#how-access-works-for-external-users)ポリシーを構成します。
- [B2B コラボレーションの招待 API シリーズ](https://learn.microsoft.com/ja-jp/graph/api/resources/invitation)を使用して、オンボード エクスペリエンスをカスタマイズします。

### ID プロバイダーとの統合

Microsoft Entra 外部 ID は、Facebook、Microsoft アカウント、Google、エンタープライズ ID プロバイダーなどの外部 ID プロバイダーをサポートしています。 ID プロバイダーとのフェデレーションを設定できます。 このようにして、ゲストは既存のソーシャル アカウントまたはエンタープライズ アカウントを使用してサインインでき、アプリケーション専用の新しいアカウントを作成せずにすみます。 詳細については、「[外部 ID に対する ID プロバイダー](https://learn.microsoft.com/ja-jp/entra/external-id/identity-providers)」を参照してください。

[Image: [ID プロバイダー] のページを示すスクリーンショット。]

### SharePoint および OneDrive との統合

認証と管理に Microsoft Entra B2B を使用しているとき、[SharePoint および OneDrive との統合を有効にし](https://learn.microsoft.com/ja-jp/sharepoint/sharepoint-azureb2b-integration)、組織外の人とファイル、フォルダー、リスト アイテム、ドキュメント ライブラリ、サイトを共有できます。 通常、リソースを共有するユーザーはディレクトリのゲストユーザーです。アクセス許可とグループは、内部ユーザーの場合と同じようにこれらのゲストユーザーにも適用されます。 SharePoint および OneDrive との統合を有効にするとき、Microsoft Entra B2B の[電子メール ワンタイム パスコード](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)機能を有効にし、フォールバック認証方法として機能させることもできます。

[Image: 電子メール ワンタイム パスコード設定のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/external-id/whats-new-docs"} -->
## Microsoft Entra 外部 ID の新機能 - Microsoft Entra External ID

- Source: https://learn.microsoft.com/ja-jp/entra/external-id/whats-new-docs
- Summary: Microsoft Entra 外部 ID の新規および更新されたドキュメント。

Microsoft Entra External ID のドキュメントの新機能へようこそ。 この記事では、追加された新しいドキュメントと、過去 3 か月間に大幅に更新されたドキュメントを一覧で示します。 Microsoft Entra ID サービスの新機能については、「[Microsoft Entra ID の最新情報](https://learn.microsoft.com/ja-jp/entra/fundamentals/whats-new)」を参照してください。

## [外部テナントにおける外部 ID](#tab/external-tenants)
### 2026 年 1 月

#### 更新された記事

- [Microsoft Entra 外部 ID を使用して Akamai を構成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-configure-akamai-integration) する - 編集の更新
- [ジャストインタイム パスワード移行を Microsoft Entra External ID へ (プレビュー)](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-migrate-passwords-just-in-time) - `encryptedPasswordContext` フィールドの更新を追加しました
- [Microsoft Entra 外部 ID についてよく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/external-id/customers/faq-customers) - FedRAMP と DoD の情報を追加しました

### 2025 年 12 月

#### 更新された記事

- [管理センターで新しい OpenID Connect ID プロバイダーを構成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-oidc-federation-customers) - クライアント シークレットの更新
- [従業員と外部テナントでサポートされている機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers) - Akamai および Cloudflare WAF 情報を追加しました
- [Microsoft Entra 外部 ID を使用して Akamai を構成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-configure-akamai-integration) する - 編集の更新
- [Microsoft Entra 外部 ID を使用して Cloudflare を構成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-configure-waf-integration) する - 編集の更新

### 2025 年 11 月

#### 新しい記事

- [Microsoft Entra 外部 ID を使用して Akamai WAF を構成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-configure-akamai-integration)

#### 更新された記事

- [従業員と外部テナントでサポートされている機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers) - セキュリティ ストアの機能が追加されました
- [Microsoft Entra 外部 ID を使用して Cloudflare Web アプリケーション ファイアウォールを構成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-configure-waf-integration) する - Cloudflare 統合手順を更新しました
- [外部テナントで Azure Monitor を設定する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-azure-monitor) - Azure Monitor のセットアップ手順を更新しました
- [外部テナントでの多要素認証](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-multifactor-authentication-customers) - 条件付きアクセス認証コンテキストを使用して MFA を追加しました

## [従業員テナントにおける外部 ID](#tab/workforce-tenants)
### 2026 年 1 月

#### 更新された記事

- [Microsoft Entra 外部 ID の価格構造と課金モデル](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing) - 更新された月間アクティブ ユーザー (MAU) の課金モデル

### 2025 年 12 月

#### 更新された記事

- [B2B 招待メールのレイアウトと言語設定](https://learn.microsoft.com/ja-jp/entra/external-id/invitation-email-elements) - 招待メールの更新
- [B2B コラボレーションへの招待の引き換え](https://learn.microsoft.com/ja-jp/entra/external-id/redemption-experience) - 招待メールの更新

### 2025 年 9 月

#### 更新された記事

- [テナント制限 v2 を設定する](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-restrictions-v2) - クラウド間の制限とテナントの制限を追加しました

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id"} -->
## Microsoft Entra Verified ID のドキュメント - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id
- Summary: Microsoft Entra Verified IDの設定、発行者と検証ツールのソリューションの構築、パートナー サービスの統合、検証可能な資格情報の使用を行う方法について説明します。

Microsoft Entra Verified IDを設定、構築、統合、または使用する IT 管理者、開発者、パートナー、エンド ユーザー向けのガイダンスについて説明します。

概要
[Microsoft Entra の検証済み ID の概要](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview)

チュートリアル
[ディレクトリベースのクレームの資格情報を発行する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-verifiedemployee)

Architecture
[Microsoft Entra Verified ID アーキテクチャ](https://learn.microsoft.com/ja-jp/entra/verified-id/introduction-to-verifiable-credentials-architecture)

概要
[Microsoft Entra Verified ID 料金](https://azure.microsoft.com/en-us/pricing/details/microsoft-entra-verified-id/?msockid=3c2f5dfa1b84682d126a4af31ae069c2)

チュートリアル
[顔チェックを使用する](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)

新機能
[新着情報](https://learn.microsoft.com/ja-jp/entra/verified-id/whats-new)

### 設定とビルド

目的に合ったセットアップと開発のガイダンスを見つけます。

#### IT 管理者

- [Microsoft Entra の検証済み ID を設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)
- [詳細設定を構成する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)
- [分散 ID を登録する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-register-didwebsite)
- [ドメインの所有権を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)
- [署名キーをローテーションする](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-rotate-keys)

#### Developer

- [Request API を使い始める](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api)
- [アプリケーションから資格情報を発行する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)
- [アプリケーションからの資格情報を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-verifier)
- [Admin API を使い始める](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api)

### 統合して使用する

パートナー統合と資格情報の使用に関するガイダンスを確認します。

#### Partner

- [検証済み ID ネットワーク API を使用する](https://learn.microsoft.com/ja-jp/entra/verified-id/vc-network-api)
- [ID 検証パートナーを調べる](https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners)
- [サービス パートナーを探索する](https://learn.microsoft.com/ja-jp/entra/verified-id/services-partners)
- [検証済み ID ネットワークを使用する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-use-vcnetwork)

#### エンド ユーザー

- [Microsoft Authenticatorで検証済み ID を使用する](https://learn.microsoft.com/ja-jp/entra/verified-id/using-authenticator)
- [よく寄せられる質問を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq)

### シナリオ カテゴリを参照する

従業員のライフサイクル、外部 ID、アプリケーション開発、セキュリティ、パートナー統合に関する一般的なシナリオについて説明します。

[従業員のライフサイクル](https://learn.microsoft.com/ja-jp/entra/verified-id/remote-onboarding-new-employees-id-verification)
従業員のサポートとアカウントの回復のために、リモート オンボードと ID 検証に検証済み ID を使用します。

[コンシューマーと外部ユーザー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings)
コンシューマーと外部ユーザーのオンボード、ID 検証、アカウントの回復をセキュリティで保護します。

[開発者プラットフォーム](https://learn.microsoft.com/ja-jp/entra/verified-id/issuer-openid)
ID プロバイダーと発行者サービス間の通信について説明します。

[セキュリティとコンプライアンス](https://learn.microsoft.com/ja-jp/entra/verified-id/signing-key-upgrade)
FIPS 準拠の署名をサポートするために署名キーをアップグレードします。

[パートナーのエコシステム](https://learn.microsoft.com/ja-jp/entra/verified-id/integration-guidance)
検証済み API をアプリケーションとサービスに統合します。

### ソリューションの計画と管理

[認証情報の発行を計画する](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution)
組織が提供する資格情報の発行ソリューションを設計します。

[サポートされている標準を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-standards)
Microsoft Entra Verified IDがサポートする標準について説明します。

[資格情報をカスタマイズする](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)
検証済み ID 資格情報の要求と視覚的な表示を定義します。

[API リファレンスを確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api)
発行、プレゼンテーション、管理、および検証済み ID ネットワークの仕様を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/admin-api"} -->
## Microsoft Entra 確認済み ID を管理するための管理 API - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api
- Summary: 管理 API を使用して検証可能な資格情報のデプロイを管理する方法について説明します。

### 概要

Microsoft Entra 確認済み ID の管理 API を使用すると、検証可能な資格情報サービスのすべての側面を管理できます。 新しいサービスの設定、検証可能な資格情報コントラクトの管理と作成、検証可能な資格情報の取り消し、サービスの完全なオプトアウトを行う方法が提供されます。

注意

この API は、RESTful API と、サービスを有効にするために Microsoft Entra テナントに対する十分なアクセス許可に慣れている開発者を対象としています。

### ベース URL

管理 API は HTTPS 経由で提供されます。 ドキュメントで参照されているすべての URL は、次をベースとします: `https://verifiedid.did.msidentity.com`。

### 認証

API は Microsoft Entra ID を介して保護され、OAuth2 ベアラー トークンを使用します。 アクセス トークンは、ユーザー用またはアプリケーション用にすることができます。

#### ユーザー ベアラー トークン

アプリの登録には `Verifiable Credentials Service Admin` に対する API のアクセス許可が必要で、アクセス トークンを取得するときに、アプリはスコープ `6a8b4b39-c021-437c-b060-5a14a3fd65f3/full_access` を使用する必要があります。 アクセス トークンは、[認証ポリシー管理者の](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールを持つユーザー用である必要があります。 [全体管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) ロールにもこれらのアクセス許可がありますが、他のロールの組み合わせがニーズを満たしていない場合にのみ使用してください。 ロール [グローバル閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-reader)を持つユーザーは、読み取り専用 API 呼び出しを実行できます。

#### アプリケーション ベアラー トークン

`Verifiable Credentials Service Admin` サービスでは、次のアプリケーションのアクセス許可がサポートされています。

| 権限 | 説明 |
| --- | --- |
| VerifiableCredential.Authority.ReadWrite | 権限オブジェクトの読み取り/書き込み権限 |
| VerifiableCredential.Contract.ReadWrite | コントラクト オブジェクトの読み取り/書き込みアクセス許可 |
| VerifiableCredential.Credential.Search | 取り消す資格情報を検索する権限 |
| VerifiableCredential.Credential.Revoke | [以前に発行された資格情報を取り消す](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-issuer-revoke)権限 |
| VerifiableCredential.Network.Read | [検証済み ID ネットワーク](https://learn.microsoft.com/ja-jp/entra/verified-id/vc-network-api)からエントリを読み取る権限 |

アプリの登録には、`Verifiable Credentials Service Admin` の API アクセス許可と、テーブルから必要なアクセス許可が必要です。 アプリがアクセス トークンを取得すると、[クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)経由で、アプリはスコープ `6a8b4b39-c021-437c-b060-5a14a3fd65f3/.default`を使用する必要があります。

アプリが新しい機関を作成する場合は、必要なものが 2 つあります。 まず、アプリの登録には `VerifiableCredential.Authority.ReadWrite` アクセス許可が必要です。 次に、アプリには Key Vault のアクセス ポリシーで `Create Key` アクセス許可が必要です。 アプリが既存の機関のみを読み取り/書き込みする場合、Key Vault のアクセス許可は必要ありません。

### オンボード

この API は新しい環境を作成するのに役立ち、新しい機関を設定できます。 このプロセスは、Azure portal の [検証可能な資格情報] ページにも移動することで、手動でトリガーできます。 この API は 1 回だけ呼び出す必要があり、この API でまったく新しい環境を設定する場合にのみ必要です。

#### HTTP 要求

`POST /v1.0/verifiableCredentials/onboard`

このエンドポイントを使用して、テナントでの検証可能な資格情報サービスのプロビジョニングを完了します。 サービス プリンシパルがまだプロビジョニングされていない場合は、残りのサービス プリンシパルが作成されます。

#### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

#### 要求本文

このメソッドでは要求本文を指定しないでください。

#### 応答メッセージ

```json
HTTP/1.1 201 Created
Content-type: application/json

{
    "id": "f5bf2fc6-7135-4d94-a6fe-c26e4543bc5a",
    "verifiableCredentialServicePrincipalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "verifiableCredentialRequestServicePrincipalId": "bbbbbbbb-cccc-dddd-2222-333333333333",
    "verifiableCredentialAdminServicePrincipalId": "cccccccc-dddd-eeee-3333-444444444444",
    "status": "Enabled"
}
```

この API を繰り返し呼び出すと、まったく同じ応答メッセージが返されます。

### 機関

このエンドポイントを使用して、検証可能な資格情報サービス インスタンスを作成または更新します。

#### メソッド

| メソッド | 戻り値の型 | 説明 |
| --- | --- | --- |
| 権限の取得 | 権威 | 権限のプロパティを読み取ります |
| 権限の一覧表示 | Authority の配列 | 構成されているすべての機関/検証可能な資格情報サービスの一覧を取得します |
| Create Authority | 権威 | 新しい機関を作成します |
| 更新機関 | 権威 | 機関を更新します |
| 権限の削除 | 権威 | 機関を削除します |
| DID ドキュメントを生成する |  |  |
| 署名キーのローテーション | 権威 | 署名キーのローテーション |
| 署名キー の作成 | 権威 | 署名キーを作成する |
| DID ドキュメントと同期する | 権威 | DID ドキュメントを新しい署名キーと同期する |
| 既知の DID 構成の生成 |  |  |
| 既知の DID 構成を検証する |  |  |

#### 権限を取得する

構成された機関または検証可能な資格情報サービス インスタンスのプロパティを取得します。

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities/<authorityId>`

構成されているいずれかの機関の値で `<authorityId>` を置き換えます。

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

```json
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "name": "ExampleAuthorityName",
    "status": "Enabled",
    "didModel": {
        "did": "did:web:verifiedid.contoso.com",
        "signingKeys": [
            "https://vccontosokv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5257c49db8164e198b4c5997e8a31ad4"
        ],
        "recoveryKeys": [],
        "updateKeys": [],
        "encryptionKeys": [],
        "linkedDomainUrls": [
            "https://verifiedid.contoso.com/"
        ],
        "didDocumentStatus": "published"
    },
    "keyVaultMetadata": {
        "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup": "verifiablecredentials",
        "resourceName": "vccontosokv",
        "resourceUrl": "https://vccontosokv.vault.azure.net/"
    }
}
```

応答には次のプロパティが含まれます。

##### 機関の種類

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `Id` | 文字列 | 自動生成された一意の ID。検証可能な資格情報サービスの特定のインスタンスを取得または更新するために使用できます。 |
| `name` | 文字列 | 検証可能な資格情報サービスのこのインスタンスのフレンドリ名 |
| `status` | 文字列 | サービスの状態。 この値は常に `enabled`。 |
| didModel | didModel | DID とキーに関する情報 |
| keyVaultMetadata | keyVaultMeta データ | 使用されるキー コンテナーに関する情報 |

##### didModel 型

次のセクションでは、各信頼システムの種類の `didModel` プロパティについて説明します。

##### Web

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `did` | 文字列 | この検証可能な資格情報サービス インスタンスの DID |
| `signingKeys` | 文字列配列 | 署名キーへの URL |
| `linkedDomainUrls` | 文字列配列 | 1 つのエントリを想定して、この DID にリンクされているドメイン |
| didModel | didModel | DID とキーに関する情報 |
| `didDocumentStatus` | 文字列 | DID の状態。 このメソッドの値は常に `published` 。 |

##### keyVaultMetadata 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `subscriptionId` | 文字列 | このキー コンテナーが存在する Azure サブスクリプション |
| `resourceGroup` | 文字列 | このキー コンテナーのリソース グループの名前 |
| `resourceName` | 文字列 | キー コンテナー名 |
| `resourceUrl` | 文字列 | このキー コンテナーへの URL |

#### 権限の一覧表示

このテナントに対して構成されているすべての機関または検証可能な資格情報サービスを取得します。

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

応答メッセージは、Authorities の配列です

例:

```json
HTTP/1.1 200 OK
Content-type: application/json
{
    "value": [
        {
            "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
            "name": "AuthorityName",
            "status": "Enabled",
            "didModel": {
                "did": "did:web:verifiedid.contoso.com",
                "signingKeys": [
                    "https://vccontosokv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5257c49db8164e198b4c5997e8a31ad4"
                ],
                "recoveryKeys": [],
                "updateKeys": [],
                "encryptionKeys": [],
                "linkedDomainUrls": [
                    "https://verifiedid.contoso.com/"
                ],
                "didDocumentStatus": "published"
            },
            "keyVaultMetadata": {
                "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
                "resourceGroup": "verifiablecredentials",
                "resourceName": "vccontosokv",
                "resourceUrl": "https://vccontosokv.vault.azure.net/"
            }
        },
        {
            "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
            "name": "AuthorityName2",
            "keyVaultUrl": "https://vccontosokv.vault.azure.net/",
            "status": "Enabled",
            "didModel": {
                "did": "did:web:verifiedid2.contoso.com",
                "signingKeys": [
                    "https://vccontosokv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/f8f149eaee194beb83dfca14714ef62a"
                ],
                "recoveryKeys": [],
                "updateKeys": [],
                "encryptionKeys": [],
                "linkedDomainUrls": [
                    "https://verifiedid2.contoso.com/"
                ],
                "didDocumentStatus": "published"
            },
            "keyVaultMetadata": {
                "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
                "resourceGroup": "verifiablecredentials",
                "resourceName": "vccontosokv",
                "resourceUrl": "https://vccontosokv.vault.azure.net/"
            }
        }
    ]
}
```

#### 権限の作成

この呼び出しでは、新しい **秘密キー** が作成され、指定された Azure Key Vault にキーが格納され、検証可能な資格情報サービスに対するこの Key Vault へのアクセス許可が設定され、対応する DID ドキュメントを含む新しい **DID** が作成されます。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

要求本文で、次を使用して JSON 表現を指定します。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `name` | 文字列 | サービスのこのインスタンスの表示名 |
| `linkedDomainUrl` | 文字列 | この DID にリンクされているドメイン |
| `didMethod` | 文字列 | `Default` である必要があります。 |
| `keyVaultMetadata` | keyVaultMetadata | 特定のキー コンテナーのメタデータ |

メッセージ例:

```
{
  "name":"ExampleName",
  "linkedDomainUrl":"https://verifiedid.contoso.com/",
  "didMethod": "web",
  "keyVaultMetadata":
  {
    "subscriptionId":"aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
    "resourceGroup":"verifiablecredentials",
    "resourceName":"vccontosokv",
    "resourceUrl": "https://vccontosokv.vault.azure.net/"
  }
}
```

##### 応答メッセージ

成功した場合、応答メッセージには機関の名前が含まれます

did:web のメッセージ例:

```
{
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "name": "APItesta",
    "status": "Enabled",
    "didModel": {
        "did": "did:web:verifiedid.contoso.com",
        "signingKeys": [
            "https://vcwingtipskv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5255b9f2d9b94dc19a369ff0d36e3407"
        ],
        "recoveryKeys": [],
        "updateKeys": [],
        "encryptionKeys": [],
        "linkedDomainUrls": [
            "https://verifiedid.contoso.com/"
        ],
        "didDocumentStatus": "published"
    },
    "keyVaultMetadata": {
        "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup": "verifiablecredentials",
        "resourceName": "vcwingtipskv",
        "resourceUrl": "https://vcwingtipskv.vault.azure.net/"
    },
    "linkedDomainsVerified": false
}
```

did:ion のメッセージ例:

```
HTTP/1.1 201 Created
Content-type: application/json

{
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "name": "APItest6",
    "status": "Enabled",
    "didModel": {
        "did": "did:web:verifiedid.contoso.com",
        "signingKeys": [
            "https://vccontosokv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/f8f149eaee194beb83dfca14714ef62a"
        ],
        "recoveryKeys": [],
        "updateKeys": [],
        "encryptionKeys": [],
        "linkedDomainUrls": [
            "https://verifiedid.contoso.com/"
        ],
        "didDocumentStatus": "submitted"
    },
    "keyVaultMetadata": {
        "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup": "verifiablecredentials",
        "resourceName": "vccontosokv",
        "resourceUrl": "https://vccontosokv.vault.azure.net/"
    }
}

```

#### 解説

注意

独自の DID キーと秘密キーを使用して複数の機関を作成できますが、Azure portal の UI には表示されません。 現在サポートされている機関は 1 つだけです。 すべてのシナリオが、複数の作成された機関で完全にテストされているわけではありません。

#### 機関を更新します

このメソッドを使用して、検証可能な資格情報サービスのこの特定のインスタンスの表示名を更新できます。

##### HTTP 要求

`PATCH /v1.0/verifiableCredentials/authorities/<authorityId>`

更新する機関 ID の値に `<authorityId>` の値を置き換えます。

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

要求本文で、次を使用して JSON 表現を指定します。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `name` | 文字列 | サービスのこのインスタンスの表示名 |

メッセージ例:

```
{
  "name":"ExampleIssuerName"
}
```

#### 機関を削除します

このメソッドを使用して、機関を削除できます。 現在、削除できるのは `did:ion` 機関だけです。 機関を削除すると、発行された検証済み ID 資格情報は無効になり、発行元の機関がなくなったので検証できなくなります。

##### HTTP 要求

`DELETE /beta/verifiableCredentials/authorities/<authorityId>`

削除する機関 ID の値に `<authorityId>` の値を置き換えます。

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

応答メッセージの例:

権限の削除応答が成功しました。

```
HTTP/1.1 200 OK
```

機関の削除が成功したが、Azure Key Vault キーのクリーンアップが失敗した場合、この応答が返されます。

```
HTTP/1.1 400 Bad Request
Content-type: application/json

{
"error": {
        "code": "deleteIssuerSuccessfulButKeyDeletionFailed",
        "message": "The organization has been opted out of the Verifiable Credentials, but the following keys could not be deleted. To keep your organization secure, delete keys that are not in use. https://kxxxxxx.vault.azure.net/keys/vcSigningKey-9daeexxxxx-0575-23dc-81be-5f6axxxxx/0dcc532adb9a4fcf9902f90xxxxx"
    }
}
```

#### 既知の DID 構成

`generateWellknownDidConfiguration` メソッドは、署名された`did-configuration.json` ファイルを生成します。 このファイルは、この検証可能な資格情報インスタンスのリンクされたドメインでホストされている Web サイトのルートにある `.well-known` フォルダーにアップロードする必要があります。 手順については、「 [ドメインの所有権を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind#verify-domain-ownership-and-distribute-the-did-configurationjson-file)」を参照してください。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/generateWellknownDidConfiguration`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

指定した機関の linkedDomains 内のいずれかのドメインを指定する必要があります。

```
{
    "domainUrl":"https://atest/"
}
```

##### 応答メッセージ

応答メッセージの例:

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "@context": "https://identity.foundation/.well-known/contexts/did-configuration-v0.0.jsonld",
    "linked_dids": [
        "eyJhbGciOiJFUzI1NksiL...<SNIP>..."
    ]
}
```

この結果をファイル名 `did-configuration.json` 保存し、このファイルを正しいフォルダーと Web サイトにアップロードします。 この DID/DID ドキュメントにリンクされていないドメインを指定すると、次のエラーが表示されます。

```
HTTP/1.1 400 Bad Request
Content-type: application/json

{
  "requestId":"079192a95fbf56a661c1b2dd0e012af5",
  "date":"Mon, 07 Feb 2022 18:55:53 GMT",
  "mscv":"AVQh55YiU3FxMipB.0",
  "error":
  {
    "code":"wellKnownConfigDomainDoesNotExistInIssuer",
    "message":"The domain used as an input to generate the well-known document is not registered with your organization. Domain: https://wrongdomain/"
  }
}

```

##### 解説

複数の DID を同じドメインに指定できます。 この構成を選択した場合は、生成されたトークンを組み合わせて、同じ did-configuration.json ファイルに格納する必要があります。 ファイルには、これらのトークンの配列を含めます。

次に例を示します。

```
{
    "@context": "https://identity.foundation/.well-known/contexts/did-configuration-v0.0.jsonld",
    "linked_dids": [
        "eyJhbG..token1...<SNIP>...",
        "eyJhbG..token2...<SNIP>..."
    ]
}
```

#### DID ドキュメントを生成する

この呼び出しによって、DID:WEB 識別子に使用される DID ドキュメントが生成されます。 サービスが DID ドキュメントを生成した後、管理者はファイルを https://domain/.well-known/did.json の場所に配置する必要があります。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/generateDidDocument`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "did:web:verifiedid.contoso.com",
    "@context": [
        "https://www.w3.org/ns/did/v1",
        {
            "@base": "did:web:verifiedid.contoso.com"
        }
    ],
    "service": [
        {
            "id": "#linkeddomains",
            "type": "LinkedDomains",
            "serviceEndpoint": {
                "origins": [
                    "https://verifiedid.contoso.com/"
                ]
            }
        },
        {
            "id": "#hub",
            "type": "IdentityHub",
            "serviceEndpoint": {
                "instances": [
                    "https://verifiedid.hub.msidentity.com/v1.0/f640a374-b380-42c9-8e14-d174506838e9"
                ]
            }
        }
    ],
    "verificationMethod": [
        {
            "id": "#a2518db3b6b44332b3b667928a51b0cavcSigningKey-f0a5b",
            "controller": "did:web:verifiedid.contoso.com",
            "type": "EcdsaSecp256k1VerificationKey2019",
            "publicKeyJwk": {
                "crv": "secp256k1",
                "kty": "EC",
                "x": "bFkOsjDB_K-hfz-c-ggspVHETMeZm31CtuzOt0PrmZc",
                "y": "sewHrUNpXvJ7k-_4K8Yq78KgKzT1Vb7kmhK8x7_6h0g"
            }
        }
    ],
    "authentication": [
        "#a2518db3b6b44332b3b667928a51b0cavcSigningKey-f0a5b"
    ],
    "assertionMethod": [
        "#a2518db3b6b44332b3b667928a51b0cavcSigningKey-f0a5b"
    ]
}
```

##### 注記

呼び出し元に、ターゲット キー コンテナーに対する KEY List アクセス許可が必要です。

#### 既知の DID 構成を検証する

この呼び出しでは、DID セットアップが確認されます。 既知の DID 構成がダウンロードされ、DID と署名が検証されます。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/validateWellKnownDidConfiguration`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

```
HTTP/1.1 204 No Content
Content-type: application/json
```

#### 署名キーのローテーション

**Rotate** 署名キーは、did:web 機関用の新しい秘密キーを作成します。 更新を反映するため、DID ドキュメントを再登録する必要があります。 再登録が完了すると、synchronizeWithDidDocument は、署名に新しいキーの使用を開始するようシステムに指示します。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/didInfo/signingKeys/rotate`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

`didDocumentStatus` が `outOfSync`に変わります。

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "name": "APItesta",
    "status": "Enabled",
    "didModel": {
        "did": "did:web:verifiedid.contoso.com",
        "signingKeys": [
            "https://vcwingtipskv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5255b9f2d9b94dc19a369ff0d36e3407"
        ],
        "recoveryKeys": [],
        "updateKeys": [],
        "encryptionKeys": [],
        "linkedDomainUrls": [
            "https://verifiedid.contoso.com/"
        ],
        "didDocumentStatus": "outOfSync"
    },
    "keyVaultMetadata": {
        "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup": "verifiablecredentials",
        "resourceName": "vcwingtipskv",
        "resourceUrl": "https://vcwingtipskv.vault.azure.net/"
    },
    "linkedDomainsVerified": false
}
```

#### 署名キーを作成する

**作成** 署名キーは、did:web 機関の既存の Key Vault に新しい秘密キーを作成します。 権限の `didDocumentStatus` が `outOfSync`に変更された場合、DID ドキュメントを再登録して更新を反映する必要があります。 DID ドキュメントが再登録されたら、 synchronizeWithDidDocument を呼び出して、署名に新しいキーの使用を開始するようにシステムに指示します。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/:authorityId/didInfo/signingKeys`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

```JSON
{
	"signingKeyCurve": "P-256"
}
```

##### 応答メッセージ

```JSON
HTTP/1.1 200 OK
Content-type: application/json

{
	"id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
	"keyUrl": "https://vcwingtipskv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5255b9f2d9b94dc19a369ff0d36e3407",
	"curve": "P-256"
}
```

#### DID ドキュメントと同期する

署名キーのローテーション後、更新を反映するため、DID ドキュメントを[再登録する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-register-didwebsite#how-do-you-register-your-decentralized-id)必要があります。 プロセスが完了すると、synchronizeWithDidDocument は、署名に新しいキーの使用を開始するようシステムに指示します。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/didInfo/synchronizeWithDidDocument`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

`didDocumentStatus` は、呼び出しが成功すると `outOfSync` から `published` に変わります。

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "name": "APItesta",
    "status": "Enabled",
    "didModel": {
        "did": "did:web:verifiedid.contoso.com",
        "signingKeys": [
            "https://vcwingtipskv.vault.azure.net/keys/vcSigningKey-00aa00aa-bb11-cc22-dd33-44ee44ee44ee/5255b9f2d9b94dc19a369ff0d36e3407"
        ],
        "recoveryKeys": [],
        "updateKeys": [],
        "encryptionKeys": [],
        "linkedDomainUrls": [
            "https://verifiedid.contoso.com/"
        ],
        "didDocumentStatus": "published"
    },
    "keyVaultMetadata": {
        "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup": "verifiablecredentials",
        "resourceName": "vcwingtipskv",
        "resourceUrl": "https://vcwingtipskv.vault.azure.net/"
    },
    "linkedDomainsVerified": false
}
```

### コントラクト

このエンドポイントを使用すると、新しいコントラクトを作成し、既存のコントラクトを更新できます。 コントラクトは、2 つの JSON 定義で表される 2 つの部分で構成されます。 コントラクトを設計および作成する方法の詳細については、「資格情報の [設計」](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)を参照してください。

- 表示定義は、検証可能な資格情報の外観 (背景色、ロゴ、検証可能な資格情報のタイトルなど) を制御するために管理者によって使用されます。 このファイルには、検証可能な資格情報内に格納する必要がある要求も含まれます。
- ルール定義には、自己構成証明要求、入力として別の検証可能な資格情報、ユーザーが OIDC 互換 ID プロバイダーにサインインした後に受信した ID トークンなどの構成証明を収集して収集する方法に関する情報が含まれています。

#### メソッド

| メソッド | 戻り値の型 | 説明 |
| --- | --- | --- |
| コントラクトを取得する | コントラクト | コントラクトのプロパティを読み取ります |
| コントラクトを一覧表示する | コントラクトのコレクション | 構成されているすべてのコントラクトの一覧を取得します |
| コントラクトを作成する | コントラクト | 新しいコントラクトを作成する |
| コントラクトを更新する | コントラクト | コントラクトを更新します |

#### コントラクトを取得する

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities/<authorityId>/contracts/<contractId>`

機関とコントラクトの正しい値で `<authorityId>` と `<contractId>` を置き換えます。

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

メッセージ例:

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
    "name": "contractname",
    "status": "Enabled",
    "issueNotificationEnabled": false,
    "availableInVcDirectory": false,
    "manifestUrl": "...",
    "issueNotificationAllowedToGroupOids" : null,
    "rules": <rulesModel>,
    "displays": <displayModel[]>,
    "allowOverrideValidityIntervalOnIssuance": false
}
```

応答には次のプロパティが含まれます。

##### コントラクトの種類

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `Id` | 文字列 | コントラクト ID |
| `name` | 文字列 | このコントラクトのフレンドリ名 |
| `status` | 文字列 | 常に `Enabled` |
| `manifestUrl` | 文字列 | 発行要求で使用されるコントラクトの URL |
| `issueNotificationEnabled` | ブーリアン | ユーザーに対して true に設定すると、この VC が発行される準備ができていることが通知されます |
| `issueNotificationAllowedToGroupOids` | groupId 文字列の配列 | この資格情報を使用できるグループ ID の配列 |
| `availableInVcDirectory` | ブーリアン | このコントラクトが検証可能な資格情報のネットワークで公開されているかどうか |
| 準則 | rulesModel | ルール定義 |
| 表示 | displayModel 配列 | 表示定義 |
| `allowOverrideValidityIntervalOnIssuance` | ブーリアン | createIssuanceRequest API 呼び出しで資格情報の有効期限をオーバーライドできる場合。 これは idTokenHint フローでのみ有効です。 |

##### rulesModel 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `attestations` | 構成証明 | ルールでサポートされている入力を記述します |
| `validityInterval` | 数値 | この値は資格情報の有効期間を示します |
| `vc` | vcType 配列 | このコントラクトの型 |
| `customStatusEndpoint` | customStatusEndpoint (省略可能) | このコントラクトの検証可能な資格情報に含める状態エンドポイント |

プロパティ `customStatusEndpoint` が指定されていない場合は、`anonymous` 状態エンドポイントが使用されます。

##### 構成証明の種類

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `idTokens` | idTokenAttestation (配列) (省略可能) | ID トークンの入力について記述します |
| `idTokenHints` | idTokenHintAttestation (配列) (省略可能) | ID トークン ヒントの入力について記述します |
| `presentations` | verifiablePresentationAttestation (配列) (省略可能) | 検証可能なプレゼンテーションの入力について記述します |
| `selfIssued` | selfIssuedAttestation (配列) (省略可能) | 自己発行された入力について記述します |
| `accessTokens` | accessTokenAttestation (配列) (省略可能) | アクセス トークンの入力について記述します |

##### idTokenAttestation 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `configuration` | string (URL) | ID プロバイダーの構成ドキュメントの場所 |
| `clientId` | 文字列 | ID トークンを取得するときに使用するクライアント ID |
| `redirectUri` | 文字列 | ID トークンを取得するときに使用するリダイレクト URI。vcclient://openid/ にする必要があります |
| `scope` | 文字列 | ID トークンを取得するときに使用するスコープのスペース区切りリスト |
| `required` | boolean (既定値は false) | この構成証明が必要かどうかを示します |

##### idTokenHintAttestation 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `required` | boolean (既定値は false) | この構成証明が必要かどうかを示します |
| `trustedIssuers` | string (配列) | このコントラクトの検証可能な資格情報を発行できる DID のリスト |

##### verifiablePresentationAttestation 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `credentialType` | string (省略可能) | 入力に必要な資格情報の型 |
| `required` | boolean (既定値は false) | この構成証明が必要かどうかを示します |
| `trustedIssuers` | string (配列) | このコントラクトの検証可能な資格情報を発行できる DID のリスト |

##### selfIssuedAttestation 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `required` | boolean (既定値は false) | この構成証明が必要かどうかを示します |

##### accessTokenAttestation 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `required` | boolean (既定値は false) | この構成証明が必要かどうかを示します |

>
> `inputClaim` プロパティに対してサポートされている `mappings` 値は次のとおりです: `givenName`、`displayName`、`preferredLanguage`、`userPrincipalName`、`surname`、`mail`、`jobTitle`、`photo`。

##### claimMapping 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `inputClaim` | 文字列 | 入力から使用する要求の名前 |
| `outputClaim` | 文字列 | 検証可能な資格情報の要求の名前 |
| `indexed` | boolean (既定値は false) | この要求の値が検索に使用されるかどうかを示します。指定されたコントラクトごとにインデックスを作成できる clientMapping オブジェクトは 1 つだけです |
| `required` | boolean (既定値は false) | このマッピングが必要かどうかを示します |
| `type` | string (省略可能) | 要求の種類 |

##### customStatusEndpoint 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `url` | string (URL) | カスタム状態エンドポイントの URL |
| `type` | 文字列 | エンドポイントの種類 |

例:

```
"rules": {
    "attestations": {
        "idTokens": [
            {
                "clientId": "00001111-aaaa-2222-bbbb-3333cccc4444",
                "configuration": "https://bankofwoodgrove.b2clogin.com/bankofwoodgrove.onmicrosoft.com/v2.0/.well-known/openid-configuration?p=B2C_1_si",
                "redirectUri": "vcclient://openid/",
                "scope": "openid",
                "mapping": [
                    {
                        "outputClaim": "givenName",
                        "required": false,
                        "inputClaim": "given_name",
                        "indexed": false
                    },
                    {
                        "outputClaim": "familyName",
                        "required": false,
                        "inputClaim": "family_name",
                        "indexed": true
                    }
                ],
                "required": false
            }
        ]
    },
    "validityInterval": 2592000,
    "vc": {
        "type": [
            "BankofWoodgroveIdentity"
        ]
    }
}
```

##### displayModel 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `locale` | 文字列 | この表示のロケール |
| `credential` | displayCredential | 検証可能な資格情報の表示プロパティ |
| `consent` | displayConsent | 検証可能な資格情報が発行されたときの補足データ |
| `claims` | displayClaims 配列 | 検証可能な資格情報に含まれる要求のラベル |

##### displayCredential 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `title` | 文字列 | 資格情報のタイトル |
| `issuedBy` | 文字列 | 資格情報の発行者の名前 |
| `backgroundColor` | number (16 進数) | 16 進数の資格情報の背景色 (例: #FFAABB) |
| `textColor` | number (16 進数) | 16 進数の資格情報のテキストの色 (例: #FFAABB) |
| `description` | 文字列 | 各資格情報の横に表示される補助テキスト |
| `logo` | displayCredentialLogo | 資格情報に使用するロゴ |

##### displayCredentialLogo 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `uri` | string (URI) | ロゴの URI。 値が URL の場合は、パブリック インターネット経由で匿名で到達できる必要があります。 |
| `description` | 文字列 | ロゴの説明 |

##### displayConsent 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `title` | 文字列 | 同意のタイトル |
| `instructions` | 文字列 | 同意を表示するときに使用する補足テキスト |

##### displayClaims 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `label` | 文字列 | 表示されている要求のラベル |
| `claim` | 文字列 | ラベルが適用される要求の名前 |
| `type` | 文字列 | 要求の種類 |
| `description` | string (省略可能) | 要求の説明 |

例:

```
{
  "displays": [
        {
            "locale": "en-US",
            "card": {
                "backgroundColor": "#FFA500",
                "description": "ThisisyourBankofWoodgroveIdentity",
                "issuedBy": "BankofWoodgrove",
                "textColor": "#FFFF00",
                "title": "BankofWoodgroveIdentity",
                "logo": {
                    "description": "Defaultbankofwoodgrovelogo",
                    "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png"
                }
            },
            "consent": {
                "instructions": "Please login with your bankofWoodgrove account to receive this credential.",
                "title": "Do you want to accept the verifiedbankofWoodgrove Identity?"
            },
            "claims": [
                {
                    "claim": "vc.credentialSubject.givenName",
                    "label": "Name",
                    "type": "String"
                },
                {
                    "claim": "vc.credentialSubject.familyName",
                    "label": "Surname",
                    "type": "String"
                }
            ]
        }
    ]
}
```

#### コントラクトを一覧表示する

この API には、指定した機関の現在のテナントで構成されているすべてのコントラクトが一覧表示されます。

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities/<authorityId>/contracts`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

メッセージ例:

```json
{
    "value":
    [
        {
            "id": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
            "name": "test1",
            "authorityId": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
            "status": "Enabled",
            "issueNotificationEnabled": false,
            "manifestUrl" : "https://...",
            "rules": "<rules JSON>",
            "displays": [{<display JSON}]
        },
        {
            "id": "C2dE3fH4iJ5kL6mN7oP8qR9sT0uV1w",
            "name": "test2",
            "authorityId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
            "status": "Enabled",
            "issueNotificationEnabled": false,
            "manifestUrl" : "https://...",
            "rules": "<rules JSON>",
            "displays": [{<display JSON}]
        }
    ]
}
```

#### コントラクトの作成

コントラクトを作成する場合、使用する名前はテナント内で一意である必要があります。 複数の権限を作成する場合、コントラクト名はすべての機関で一意である必要があります。 コントラクトの名前は、発行要求で使用されるコントラクト URL の一部です。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/contracts`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

要求の例

```
{
    "name": "ExampleContractName1",
    "rules": "<rules JSON>",
    "displays": [{<display JSON}],
}
```

##### 応答メッセージ

メッセージ例:

```
HTTP/1.1 201 Created
Content-type: application/json

{
    "id": "GUID",
    "name": "ExampleContractName1",
    "issuerId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "status": "Enabled",
    "issueNotificationEnabled": false,
    "rules": "<rules JSON>",
    "displays": [{<display JSON}],
    "manifestUrl": "https://..."
}
```

#### コントラクトを更新します

この API を使用すると、コントラクトを更新できます。

`PATCH /v1.0/verifiableCredentials/authorities/<authorityId>/contracts/<contractid>`

要求の例:

```
{
    "rules": "<rules JSON>",
    "displays": [{<display JSON}],}
    "availableInVcDirectory": true
    "allowOverrideValidityIntervalOnIssuance": true
}
```

##### 応答メッセージ

メッセージ例:

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
    "name": "contractname",
    "status": "Enabled",
    "issueNotificationEnabled": false,
    "availableInVcDirectory": true,
    "manifestUrl": "https://...",
    "issueNotificationAllowedToGroupOids" : null,
    "rules": rulesModel,
    "displays": displayModel[],
    "allowOverrideValidityIntervalOnIssuance": true
}
```

### 資格情報

このエンドポイントを使用すると、発行された検証可能な資格情報を検索し、失効状態を確認し、資格情報を取り消すことができます。

#### メソッド

| メソッド | 戻り値の型 | 説明 |
| --- | --- | --- |
| 資格情報を取得する | 資格情報 | 資格情報のプロパティを読み取ります |
| 資格情報の検索 | 資格情報のコレクション | 特定の要求値を使用して資格情報の一覧を検索します |
| 資格情報の取り消し |  | 特定の資格情報を取り消します |

#### 認証情報の取得

この API を使用すると、特定の資格情報を取得し、状態を確認して取り消されたかどうかを確めることができます。

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities/<authorityId>/contracts/<contractid>/credentials/:credentialId`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 応答メッセージ

メッセージ例:

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "id": "urn:pic:aea42fb3724b4ef08bd2d2712e79bda2",
    "contractId": "ZjViZjJmYzYtNzEzNS00ZDk0LWE2ZmUtYzI2ZTQ1NDNiYzVhdGVzdDM",
    "status": "valid",
    "issuedAt": "2017-09-13T21:59:23.9868631Z"
}
```

#### 資格情報の検索

特定のインデックス要求を持つ検証可能な資格情報を[検索](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-issuer-revoke)します。 ハッシュのみが格納されるため、計算された特定の値を検索する必要があります。 使用する必要があるアルゴリズムは、Base64Encode(SHA256(contractid + claim value)) です。C# の例は次のようになります。

```csharp
  string claimvalue = "Bowen";
  string contractid = "<...your-contract-id-value...>";
  string output;

  using (var sha256 = SHA256.Create())
  {
    var input = contractid + claimvalue;
    byte[] inputasbytes = Encoding.UTF8.GetBytes(input);
    hashedsearchclaimvalue = Convert.ToBase64String(sha256.ComputeHash(inputasbytes));
    output = System.Net.WebUtility.UrlEncode( hashedsearchclaimvalue );
  }
```

次の要求は、要求のフィルター パラメーターに計算値を追加する方法を示しています。

##### HTTP 要求

`GET /v1.0/verifiableCredentials/authorities/<authorityId>/contracts/<contractid>/credentials?filter=indexclaimhash eq {hashedsearchclaimvalue}`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

メッセージ例:

```
HTTP/1.1 200 OK
Content-type: application/json

{
    "value": [
        {
            "id": "urn:pic:aea42fb3724b4ef08bd2d2712e79bda2",
            "status": "valid",
            "issuedAtTimestamp": "Sat, 5 Feb 2022 03:51:29 GMT"
        }
    ]
}
```

#### 資格情報の取り消し

この API を使用すると、特定の資格情報を取り消すことができます。検索 API を使用して資格情報を検索した後、特定の資格情報 ID を指定することで資格情報を取り消すことができます。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/authorities/<authorityId>/contracts/<contractid>/credentials/:credentialid/revoke`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

```
HTTP/1.1 204 No Content
Content-type: application/json
```

### オプトアウト

このメソッドは、このテナント内の検証可能な資格情報サービスのすべてのインスタンスを削除します。 構成されているすべてのコントラクトが削除されます。 失効について、発行されたすべての検証可能な資格情報を確認できるわけではありません。 この削除操作は元に戻すことができません。

警告

この操作を元に戻すことはできず、発行されたすべての検証可能な資格情報と作成されたコントラクトが無効になります。

##### HTTP 要求

`POST /v1.0/verifiableCredentials/optout`

##### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| 承認 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求本文

このメソッドでは要求本文を指定しないでください。

##### 応答メッセージ

応答メッセージの例

```
HTTP/1.1 200 OK
Content-type: application/json

OK
```

##### 注記

注意

Key Vault に対する削除アクセス許可がない場合は、エラー メッセージが返され、オプトアウトは続行されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/credential-design"} -->
## Microsoft Entra の検証済み ID をカスタマイズする - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design
- Summary: この記事では、独自のカスタム検証可能な資格情報を作成する方法について説明します。

### 概要

検証可能な資格情報 (VC) 定義は、 *表示* 定義と *ルール* 定義の 2 つのコンポーネントで構成されます。 表示定義は、資格情報のブランド化と要求のスタイル設定を制御します。 ルール定義は、検証可能な資格情報を受け取る前にユーザーが指定する必要がある内容を決定します。

この記事では、組織の要件を満たすように両方の種類の定義を変更する方法について説明します。

### 表示定義: ウォレット資格情報ビジュアル

Microsoft Entra Verified ID には、ブランドを反映するために使用できるオプションの限られたセットが用意されています。 この記事では、資格情報をカスタマイズする方法と、ユーザーに発行された後に適切に表示される資格情報を設計するためのベスト プラクティスについて説明します。

分散型 ID ウォレットである Microsoft Authenticator は、ユーザーに発行された検証可能な資格情報をカードとして表示します。 VC 管理者は、組織のブランドに合わせてカードの色、アイコン、テキスト文字列を選択できます。

[Image: Authenticator の検証済み資格情報カードのスクリーンショット。主要な要素を示したものです。]

カードには、カスタマイズ可能なフィールドも含まれています。 これらのフィールドを使用すると、カードの目的、カードに含まれる属性などをユーザーに知らせることができます。

### 資格情報の表示定義を作成する

表示定義は、ウォレット アプリで検証可能な資格情報の内容を表示する方法を説明する単純な JSON ドキュメントです。

手記

この表示モデルは現在、Microsoft Authenticator でのみ使用されています。

表示定義の構造は次のとおりです。 URL として指定されている場合、ロゴ URI は、インターネット上で一般公開されている URL である必要があります。

```json
{
    "locale": "en-US",
    "card": {
      "title": "Verified Credential Expert",
      "issuedBy": "Microsoft",
      "backgroundColor": "#000000",
      "textColor": "#ffffff",
      "logo": {
        "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
        "description": "Verified Credential Expert Logo"
      },
      "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
    },
    "consent": {
      "title": "Do you want to get your Verified Credential?",
      "instructions": "Sign in with your account to get your card."
    },
    "claims": [
      {
        "claim": "vc.credentialSubject.firstName",
        "label": "First name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.lastName",
        "label": "Last name",
        "type": "String"
      }
    ]
}
```

プロパティの詳細については、「displayModel 型 」を参照してください。

### ルールの定義: ユーザーからの要件

ルール定義は、検証可能な資格情報の重要なプロパティを記述する単純な JSON ドキュメントです。 具体的には、検証可能な資格情報と資格情報の種類を設定するために要求を使用する方法について説明します。

```json
{
  "attestations": {
      ...
  },
  "validityInterval":  2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

#### 証明書

現在、ルール定義で構成できる構成証明の種類は、次の 4 種類です。 これらは、Microsoft Entra 検証済み ID 発行サービスによって使用される要求を検証可能な資格情報に挿入し、その情報を分散型識別子 (DID) で証明するさまざまな方法です。 ルールの定義では、複数の構成証明の種類を使用できます。

- **ID トークン**: このオプションが構成されている場合は、OpenID Connect 構成 URI を指定し、検証可能な資格情報に含める必要がある要求を含める必要があります。 ユーザーは、この要件を満たすために **Authenticator** アプリに**サインイン**し、関連付けられている要求を自分のアカウントから追加するように求められます。 このオプションを構成するには、この [ハウツー ガイドを](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-idtoken)参照してください。
- **ID トークン ヒント**: サンプル アプリとチュートリアルでは、ID トークン ヒントを使用します。 このオプションが構成されている場合、証明書利用者アプリは、要求サービス API 発行要求の検証可能な資格情報に含める必要がある要求を提供する必要があります。 証明書利用者のアプリがクレームを取得する方法はアプリ次第ですが、現在のサインインセッション、バックエンドのCRMシステム、または自己主張されたユーザー入力からも取得できます。 このオプションを構成するには、この [ハウツー ガイドを](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart)参照してください。
- **検証可能な資格情報**: 発行フローの最終的な結果は、検証可能な資格情報を生成することですが、検証可能な資格情報を発行するためにユーザーに提示を求めることもできます。 ルール定義では、提示された検証可能な資格情報から特定の要求を取得し、それらの要求を組織から新しく発行された検証可能な資格情報に含めることができます。 このオプションを構成するには、この [ハウツー ガイドを](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-presentation)参照してください。
- **自己証明クレーム**: このオプションを選択すると、ユーザーは **Authenticator** に情報を直接入力できます。 現時点では、自己証明クレームでサポートされている唯一の入力は文字列です。 このオプションを構成するには、この [ハウツー ガイドを](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-selfissued)参照してください。

ルール JSON モデルの詳細については、「[rulesModel 型](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)」をご覧ください。

#### 認証情報の種類

検証可能なすべての資格情報は、*ルール定義*で [の種類](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type) を宣言する必要があります。 資格情報の種類は、検証可能な資格情報スキーマを他の資格情報と区別し、発行者と検証者の間の相互運用性を保証します。 資格情報の種類を示すには、資格情報が満たす 1 つ以上の資格情報の種類を指定します。 各型は一意の文字列で表されます。 多くの場合、URI はグローバル一意性を確保するために使用されます。 URI はアドレス指定可能である必要はありません。 文字列として扱われます。 たとえば、Contoso University によって発行された学位証明書には、次の種類が含まれる場合があります。

| タイプ | 目的 |
| --- | --- |
| `https://schema.org/EducationalCredential` | Contoso University によって発行された卒業証明書に、schema.org `EducationalCredential` オブジェクトによって定義された属性が含まれていることを宣言します。 |
| `https://schemas.ed.gov/universityDiploma2020` | Contoso University によって発行された卒業証明書に、米国教育省によって定義された属性が含まれていることを宣言します。 |
| `https://schemas.contoso.edu/diploma2020` | Contoso University によって発行された卒業証明書に、Contoso University によって定義された属性が含まれていることを宣言します。 |

Contoso は、3 種類の卒業証明書を宣言することで、検証者からのさまざまな要求を満たす資格情報を発行できます。 銀行はユーザーに一連の `EducationCredential`を要求でき、卒業証明書を使用して要求を満たすことができます。 または、Contoso University 同窓会は、`https://schemas.contoso.edu/diploma2020`の種類の資格証明を要求することができ、卒業証明書もその要求を満たすことができます。

資格情報の相互運用性を確保するには、関連する組織と緊密に連携して、業界で使用する資格情報の種類、スキーマ、URI を定義することを検討してください。 多くの業界団体は、検証可能な資格情報の内容を定義するために再利用できる公式ドキュメントの構造に関するガイダンスを提供しています。 また、資格情報の検証者と密接に連携して、検証可能な資格情報を要求して使用する方法を理解する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/decentralized-identifier-overview"} -->
## Microsoft Entra Verified IDの概要 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview
- Summary: Microsoft Entra Verified IDの概要。

### 概要

今日の世界では、デジタルと物理的な生活は、使用するアプリ、サービス、デバイスとますます絡み合うようになっています。 このデジタル革命は可能性の世界を開き、かつては想像もつかない方法で無数の企業や個人とつながることを可能にしました。

このつながりの深化は、なりすましやデータ侵害のリスクを高めています。 このような侵害は、個人や職業上の生活に壊滅的な被害を及ぼします。 Microsoftさまざまな組織や標準機関と積極的に協力して、個人が自分のデジタル ID を制御できるようにする分散型 ID ソリューションを作成します。 分散型 ID テクノロジは、一元化された機関や仲介者に依存することなく、ID データを管理するためのセキュリティで保護されたプライベートな方法を提供します。

### 分散型 ID が重要な理由

今日では、職場、自宅、使用するすべてのアプリ、サービス、デバイスでデジタル ID を使用します。 この ID は、イベントのチケットの購入、ホテルへのチェックイン、昼食の注文など、人生で行うあらゆることを行い、経験することで構成されます。 現在、ID とすべてのデジタル対話は、場合によっては、知識がなくても、サード パーティに依存しています。

ユーザーは毎日、アプリとデバイスに自分のデータへのアクセスを許可します。 情報にアクセスできるユーザーを追跡するには、多大な労力が必要です。 企業側では、コンシューマーやパートナーとのコラボレーションで、関係者すべてのプライバシーとセキュリティを守る方法でデータを安全に交換するために、高頻度のオーケストレーションが必要となります。

標準ベースの分散型 ID システムを使用すると、ユーザーと組織がデータをより詳細に制御できる新しいエクスペリエンスのセットのロックを解除し、アプリ、デバイス、サービス プロバイダーに対してより高いレベルの信頼とセキュリティを提供できます。

### オープン標準によるリード

Microsoftは、分散型 ID Foundation (DIF)、W3C Credentials Community Group、およびより広範な ID コミュニティのメンバーと積極的に協力しています。 検証済み ID サービスには、次の標準が実装されています。

- [W3C 分散化識別子](https://www.w3.org/TR/did-core/)
- [W3C 検証可能な資格情報](https://www.w3.org/TR/vc-data-model/)
- [DIF サイドツリー](https://identity.foundation/sidetree/spec/)
- [DIF 既知の DID 構成](https://identity.foundation/well-known-did-configuration/resources/did-configuration/)
- [DIF DID-SIOP](https://identity.foundation/did-siop/)
- [DIF プレゼンテーション エクスチェンジ](https://identity.foundation/presentation-exchange/)

### DID とは何か

DID を理解する前に、他の ID システムとの比較に役立ちます。 メール アドレスとソーシャル ネットワーク ID は、コラボレーションに使用される人間に優しいエイリアスですが、コラボレーション以外の多くのシナリオでデータ アクセスの制御ポイントとして機能するようにオーバーロードされるようになりました。 このような状況では、これらの ID へのアクセスはいつでも削除される可能性があるため、潜在的な問題が発生します。 分散化識別子 (DID) とは違います。 DID は、分散された信頼システムに根ざした、ユーザーが生成し、自己所有するグローバルに一意の識別子です。 不変性、検閲耐性、改ざん回避性の保証など、独自の特性を持っています。 これらの属性は、自己所有とユーザーによる制御を実現することを目的とする ID システムにとって非常に重要です。

Microsoftの検証可能な資格情報ソリューションでは、分散型資格情報 (DID) を使用して、証明書利用者 (検証者) が検証可能な資格情報の所有権を証明する情報を証明している証拠として暗号的に署名します。 Microsoftの提供に基づいて検証可能な証明書ソリューションを作成する場合は、DIDを基本的に理解しておくことをお勧めします。

### 検証可能な資格情報とは

あなたは日常生活の中で ID を使用します。 自動車を運転する能力の証拠として使用する運転免許証があります。 大学は、あなたが教育のレベルを達成したことを証明する卒業証書を発行します。 あなたは外国の目的地に到着するときに、パスポートを使用して、あなたが当局に誰であるかを証明します。 データ モデルでは、インターネット経由で作業するが、ユーザーのプライバシーを尊重する安全な方法でこれらの種類のシナリオを処理する方法について説明します。 追加情報は、 [検証可能な資格情報データ モデル 1.0](https://www.w3.org/TR/vc-data-model/) で取得できます。

簡単に言えば、検証可能な資格情報は、対象についての情報を証明する発行者によって実行されたクレームで構成されるデータ オブジェクトです。 スキーマはこれらの要求を識別します。 クレームには、発行者とサブジェクトの DID が含まれます。 発行者の DID は、この情報に対する証明の証拠としてデジタル署名を生成します。

### 分散型 ID のしくみ

新しい形式の ID が必要です。 自己所有や検閲に対する抵抗などの重要な ID 属性を提供するために、テクノロジと標準をまとめる ID。 これらの機能は既存のシステムを使用して実現することは困難です。

これらの約束を実現するには、7 つの主要なイノベーションで構成される技術的基盤が必要です。 主なイノベーションの 1 つは、ユーザー所有の識別子、そのような識別子に関連付けられているキーを管理するユーザー エージェント、および暗号化されたユーザー制御データストアです。

[Image: 検証可能な資格情報環境のダイアグラム。Microsoft]

**1. W3C 分散化識別子 (DID)**. 一切の組織または政府から独立してユーザーが作成、所有、管理する ID。 DID は、公開キー マテリアル、認証記述子、およびサービス エンドポイントを含む JSON ドキュメントで構成される分散型公開キー基盤 (DPKI) メタデータにリンクされたグローバル一意識別子です。

**2. 信頼システム**。 DID ドキュメントを解決できるようにするために、DID は通常、信頼システムを表す何らかの種類の基になるネットワークに記録されます。 Microsoftは現在、`did:web` 信頼システムをサポートしています。 `did:web`信頼システムは、Web ドメインの既存の評判を使用して信頼を許可するアクセス許可ベースのモデルです。 `did:web`メソッドは一般提供されています。

**3.DID User Agent/Wallet: Microsoft Authenticator App**。 現実のユーザーが分散化 ID と検証可能な資格情報を使用できるようにします。 **Microsoft Authenticator** は、DID を作成し、検証可能な資格情報の発行とプレゼンテーション要求を容易にし、暗号化されたウォレット ファイルを使用して DID のシードのバックアップを管理します。

**4.Microsoft リゾルバー**。 `did:web` メソッドを使用して DID を検索して解決し、DID ドキュメント オブジェクト (DDO) を返す API。 DDO には、公開キーやサービス エンドポイントなど、DID に関連付けられた DPKI メタデータが含まれています。

**5.Microsoft Entra Verified ID Service**。 Azureの発行および検証サービスと、 メソッドで署名された `did:web`用の REST API。 これにより、ID 所有者がクレームを生成、提示、検証できます。 このサービスは、システムのユーザー間の信頼の基礎を形成します。

### サンプル シナリオ

次のシナリオでは、検証可能な資格情報のしくみについて説明します。

- 株式会社ウッドグローブ
- Proseware は、Woodgrove の従業員割引を提供する会社です。
- アリスは、Woodgrove, Inc. の従業員で、Proseware から割引を受けたいと考えています。

現在、Alice は Woodgrove のネットワーク環境にサインインするためのユーザー名とパスワードを提供しています。 Woodgrove は、Alice が Woodgrove での雇用状態を証明するためのより管理しやすい方法を提供するために、検証可能な資格情報ソリューションをデプロイしています。 Proseware は、Woodgrove によって発行された検証可能な資格情報を雇用の証明として受け入れ、企業割引プログラムの一部として企業割引へのアクセスを提供します。

Alice は、雇用の検証可能な資格情報の証明を Woodgrove Inc に要求します。 Woodgrove Inc は Alice の身元を証明し、Alice が受け入れてデジタル ウォレット アプリケーションに格納できる、署名された検証可能な資格情報を発行します。 これで、Alice は Proseware サイトでこの検証可能な資格情報を雇用証明として提示できるようになります。 資格情報のプレゼンテーションが成功すると、Alice は Proseware の割引を受けることができます。 トランザクションは Alice のウォレット アプリケーションに記録されます。 ログ エントリは、Alice が雇用証明の検証可能な資格情報を提示した場所と送信先を追跡するのに役立ちます。

[Image: DID デプロイの例の図。]

### 検証可能な資格情報ソリューションのロール

検証可能な資格情報ソリューションには、主に 3 つのアクターがいます。 次の図をご覧ください。

- **手順 1** で、**ユーザー**が発行者に検証可能な資格情報を要求します。
- **手順 2** で、資格情報の**発行者**が、ユーザーが提供した証拠が正確であることを証明し、DID を使用して署名された検証可能な資格情報を作成します。ユーザーの DID はそれに対するサブジェクトです。
- **手順 3** で、ユーザーが自分の DID を使用して検証可能な提示 (VP) に署名し、それを**検証者**に送信します。次に検証者が、DPKI にある公開キーと照合を行って、資格情報を検証します。

このシナリオのロールは次のとおりです。

[Image: 検証可能な資格情報環境におけるロールを示す図。]

#### 発行者

発行者は、ユーザーに情報を要求する発行ソリューションを作成する組織です。 この情報は、ユーザーの ID を検証するために使用されます。 たとえば Woodgrove, Inc. には、検証可能な資格情報 (VC) を作成してすべての従業員に配布することができる発行ソリューションがあります。 従業員は Authenticator アプリを使用し、自分たちのユーザー名とパスワードを使ってサインインします。これにより、ID トークンが発行元サービスに渡されます。 送信された ID トークンを Woodgrove, Inc. が検証すると、従業員についてのクレームを含み、Woodgrove, Inc. の DID で署名された VC が、発行ソリューションによって作成されます。 従業員は、従業員のDIDを対象DIDとして含む、雇用主によって署名された確認可能な資格情報を取得しました。

注

サインイン手順では、従来の認証 (ユーザー名やパスワードなど) を使用して、発行者との従業員の ID を確認します。 これは、検証可能な資格情報自体とは別です。 検証可能な資格情報は、従業員が後で Woodgrove または中央機関に問い合わせる必要なく、検証者に提示できる、移植可能な暗号署名付きの証明です。

#### ユーザー

ユーザーは、VC を要求している人物またはエンティティです。 たとえば、Alice は新しい Woodgrove 従業員で、以前に雇用証明の検証可能な資格情報を発行されました。 Alice が Proseware で割引を受けるために雇用証明を提供する必要がある場合、Alice が DID の所有者であることを証明する検証可能なプレゼンテーションに署名することで、Authenticator アプリの資格情報へのアクセスを許可できます。 Proseware では、Woodgrove によって発行された資格情報と Alice の検証可能な資格情報の所有権を検証できます。

#### 検証方法

検証者は、自分が信頼する 1 人または複数の発行者からのクレームを検証する必要がある会社またはエンティティです。 たとえば、Proseware は Woodgrove, Inc. を信頼しており、従業員の ID の検証と本物の有効な VC の発行という適切な仕事を実行します。 Alice が仕事に必要な機器を注文しようとすると、Proseware は Self-Issued OpenID Provider (SIOP) や Presentation Exchange などのオープン標準を使用して、Woodgrove, Inc. の従業員であることを証明する資格情報をユーザーに要求します。たとえば、Proseware では、電話カメラでスキャンする QR コードを含む Web サイトへのリンクを Alice に提供できます。 これにより、固有の VC の要求が開始されます。それが Authenticator によって分析され、Alice は自分が雇用されていることを Proseware に示す要求を承認できるようになります。 Proseware は、検証可能なプレゼンテーションの信頼性を検証するために、検証可能な資格情報のサービス API または SDK を使用できます。 Alice から得た情報に基づいて、Alice に割引を提供します。 Woodgrove, Inc. が自社の従業員に VC を発行していることを、その他の会社や組織が知っている場合は、それらも検証者ソリューションを作成し、Woodgrove, Inc. の検証可能な資格情報を使用して、Woodgrove, Inc. の従業員のみを対象とした特別なオファーを提供できます。

注

検証ツールでは、オープン標準を使用してプレゼンテーションと検証を実行するか、[独自のMicrosoft Entra テナント](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を構成して、Microsoft Entra Verified ID サービスがほとんどの作業を実行できるようにします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/did-web-path"} -->
## did:web:path サポートを追加する方法 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/did-web-path
- Summary: did:web:path のサポートを有効にする方法について説明します

### 概要

この記事では、機関への did:web:path のサポートを有効にする手順について説明します。

### 前提条件

- 検証済み ID 機関は、did:web を使用して [手動でオンボードされます](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)。 [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) では、拡張できない Microsoft が管理するドメイン名を使用します。

### did:web:path とは

Did:web:path は、 [did:web メソッドの仕様](https://w3c-ccg.github.io/did-method-web/#optional-path-considerations)で説明されています。 多数の[機関](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#authorities)を使用する必要がある環境がある場合は、それらのドメイン名を取得することが管理上の問題になります。 1 つのドメインを使用し、異なる機関をドメインの下のパスとして表示することは、より好ましいアプローチである可能性があります。

### did:web:path サポートのドメインを有効にする

既定では、テナントと機関は did:web:path をサポートできません。 [Microsoft Entra 管理センター](https://entra.microsoft.com/#blade/Microsoft_Azure_Support/NewSupportRequestV3Blade/callerName/ActiveDirectory/issueType/technical)で新しいサポート要求を作成して、機関の did:web:path の有効化を要求します。

サポート チケットの詳細:

- 問題の種類: `Technical`
- サービスの種類: `Microsoft Entra Verified ID`
- 問題の種類: `Configuration organization and domains`
- 概要: `Enable did:web:path request`
- 説明: 必ず含める
    - あなたの Microsoft Entra `tenant ID`
    - あなたの`did`（例: did:web:verifiedid.contoso.com）
    - サブパスの推定数
    - 業務の妥当性

### 自分の権限が有効になっていることをテストするにはどうすればよいですか?

サポートリクエストで確認を受け取ります。 また、did:web ドメインが did:web:path に対して有効になっているかどうかを確認するには、通常のブラウザーでテストします。 存在しないパス (以下の例`:do-not-exist`) を追加すると、権限が有効になっていない場合はコード `discovery_service.web_method_path_not_supported` のエラーメッセージが表示され、有効になっている場合はコード `discovery_service.not_found` になります。

```http
https://discover.did.msidentity.com/v1.0/identifiers/did:web:my-domain.com:do-not-exist
```

### どのようにdid:web:pathを使用して権限を設定しますか？

テナントと機関が did:web:path に対して有効になったら、did:web:path を使用する同じテナントに新しい機関を作成できます。 現在、この構成オプションでは、ポータルでサポートされていないため、[Admin API](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api) を使用する必要があります。

1. 既存の機関の詳細を取得します。

    - `Verified ID | Overview`に移動し、ドメインをコピーします (例: `https://verifiedid.contoso.com/`)
    - `Verified ID | Organization settings`に移動し、どのキー コンテナーが構成されているかをメモします。
    - Key Vault リソースに移動し、`resource group`、`subscription ID`、`Vault URI` をコピーします。
2. 次の JSON 本文を使用して、[作成機関](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#create-authority) を呼び出します (必要に応じて変更します)。 パス内の `/my-path` は、使用するパス名を指定する場所です。

    ```JSON
    POST /v1.0/verifiableCredentials/authorities
    
    {
      "name":"ExampleNameForPath",
      "linkedDomainUrl":"https://my-domain.com/my-path",
      "didMethod": "web",
      "keyVaultMetadata":
      {
        "subscriptionId":"aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
        "resourceGroup":"verifiablecredentials",
        "resourceName":"vccontosokv",
        "resourceUrl": "https://vccontosokv.vault.azure.net/"
      }
    }
    ```
3. [generateDidDocument](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#generate-did-document) を呼び出して、新しい機関向けの did ドキュメントを生成します。ここで、`newAuthorityIdForPath` は、応答内の `id` 属性です。

    ```JSON
    POST /v1.0/verifiableCredentials/authorities/:newAuthorityIdForPath/generateDidDocument
    ```
4. DID ドキュメントの応答を `did.json` という名前のファイルに保存し、権限を作成するための API 呼び出しの `linkedDomainUrl` と一致する Web サーバー上の場所にアップロードします。 パスが `https://my-domain.com/my-path` である場合は、新しいdid.json ファイルがその場所に存在する必要があります。
5. 次の JSON 本文(必要に応じて変更)を 使用して [generateWellknownDidConfiguration](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#well-known-did-configuration) API を呼び出して、構成を行ったリンク ドメインを取得します 。 domainUrlはパスを ***除いた*** ドメイン名です

    ```JSON
    POST /v1.0/verifiableCredentials/authorities/:newAuthorityIdForPath/generateWellknownDidConfiguration
    
    {
        "domainUrl":"https://my-domain.com/"
    }
    ```
6. 応答から、`linked_dids` コレクション内の JSON Web トークン (JWT) をコピーします。
7. Web サーバーで、エディターでファイル `https://my-domain.com/.well-known/did.configuration.json` を開き、JWT を linked\_dids コレクション内の新しいエントリとして追加します。 追加すると次のように表示されます。

    ```JSON
    {
      "@context": "https://identity.foundation/.well-known/contexts/did-configuration-v0.0.jsonld",
      "linked_dids": [
        "eyJh...old...U7cw",
        "eyJh...new...V8dx",
      ]
    }
    ```
8. ファイルを保存します。

### 新しい did:web:path 機関を使用してコントラクトを作成する

コントラクトは、[管理 API](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#contracts) を使用して作成する必要があります。 現在、セカンダリ機関に対するユーザー インターフェイスのサポートはありません。

### 新しい did:web:path 機関のコントラクトに基づいて資格情報を発行する

新しい did:web:path 機関のコントラクトに基づいてアプリで資格情報を発行するには、要求ペイロードの `authority` フィールドを [createIssuanceRequest](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload) API に変更するだけで済みます。

```JSON
{
  "authority": "did:web:my-domain.com:my-path",
  "includeQRCode": false,
  ... the rest is the same...
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/error-codes"} -->
## API エラー コードリファレンス - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/error-codes
- Summary: Microsoft Entra Verified ID API のエラー コードのリファレンス

### 概要

Microsoft Entra の検証済み ID には、資格情報を発行して確認できる要求サービス REST API が含まれています。 この記事では、要求サービス API のエラー コードを指定します。

### Error オブジェクト

プレビュー期間中、要求サービス API は次の形式でエラーを返しました。

```json
{
  "requestId": "4bb6726f77af7623ab52962323016442",
  "date": "Thu, 28 Apr 2022 14:30:54 GMT",
  "mscv": "17ppwf3uxR10MfRR.1",
  "error": {
    "code": "client_request.invalid_include_qr_code",
    "message": "The request contains `includeQRCode`, but it is not boolean."
  }
}
```

この形式は、より単純なエラー処理とトラブルシューティングのサポートの向上の両方を可能にするために、次のように変更されました。 新しい形式では、外部 のエラー コードとメッセージ フィールドには標準化された値が含まれていますが、 `innererror` オブジェクトはエラーの原因の詳細を提供します。

```json
{
  "requestId": "782628eb-503a-4978-84f2-d7c634f25b15",
  "date": "Fri, 29 Apr 2022 11:20:19 GMT",
  "mscv": "QbBLwF7XAp0dt4Lw.1",
  "error": {
    "code": "badRequest",
    "message": "The request is invalid.",
    "innererror": {
      "code": "badOrMissingField",
      "message": "The request contains `includeQRCode`, but it is not boolean.",
      "target": "includeQRCode"
    }
  }
}
```

| 財産 | タイプ | 形容 |
| --- | --- | --- |
| `requestId` | 文字列 | 自動生成された要求 ID。 |
| `date` | 日付 | エラーの時刻。 |
| `mscv` | 文字列 | Microsoft の内部コード。 |
| `error` | エラー | 外部エラー オブジェクト |

#### エラーの種類

`error` オブジェクトは、API 呼び出しから返された HTTP 状態コードと一致し、開発者にとってエラー処理が容易になりました。

| 財産 | タイプ | 形容 |
| --- | --- | --- |
| `code` | 文字列 | HTTP 状態コードと一致するリターン エラー コード。 |
| `message` | 文字列 | 返される HTTP 状態コードにも依存する標準化されたエラー メッセージ。 |
| `innererror` | Innererror | エラーの原因の詳細を指定します。 |

#### エラー コードとメッセージ

返されるさまざまな HTTP 状態コードにマップされる最上位レベルの `code` 値を次に示します。

| HTTP 状態コード | コード | メッセージ |
| --- | --- | --- |
| 400 | badRequest | 要求が無効です。 |
| 401 | 不正 | 要求されたリソースには認証が必要です |
| 403 | 禁じられた | この要求を満たすアクセス許可がありません。 |
| 404 | notFound | 要求されたリソースが存在しません。 |
| 405 | methodNotAllowed | 要求されたメソッドは、要求されたリソースでは許可されません。 |
| 406 | notAcceptable | 要求された応答形式はサポートされていません。 |
| 408 | リクエストタイムアウト | 要求がタイムアウトしました。 |
| 409 | 競合 | サーバーの競合が原因で、サーバーが要求を満たすことはできません。 |
| 410 | 行って | 要求されたリソースは使用できなくなりました。 |
| 411 | contentLengthRequired | Content-Length ヘッダーがありません。 |
| 412 | preconditionFailed | この要求の前提条件が失敗しました。 |
| 413 | payloadTooLarge | ペイロードが大きすぎます。 |
| 414 | uriTooLong | URI が長すぎます。 |
| 415 | unsupportedMediaType | 指定されたメディアの種類はサポートされていません。 |
| 416 | rangeNotSatisfiable | 要求されたデータの要求された範囲を満たすことはできません。 |
| 417 | expectationFailed | 予期されるヘッダーを満たすことができませんでした。 |
| 421 | misdirectedRequest | この要求の応答を生成できません。 |
| 422 | unprocessableEntity | 要求にセマンティック エラーが含まれています。 |
| 423 | 締まる | ソースリソースまたは移行先リソースがロックされています。 |
| 429 | tooManyRequests | 要求が多すぎます。後でもう一度やり直してください。 |
| 431 | requestHeaderFieldsTooLarge | 要求ヘッダー フィールドが大きすぎます。 |
| 500 | internalServerError | サーバーで一般的なエラーが発生しました。 |
| 501 | notImplemented | サーバーは、要求された関数をサポートしていません。 |
| 502 | badGateway | 別のゲートウェイから受信した応答が正しくありません。 |
| 503 | serviceUnavailable | サーバーは一時的に使用できません。後でもう一度お試しください。 |
| 504 | gatewayTimeout | 別のゲートウェイから受信したタイムアウト。 |
| 507 | insufficientStorage | 要求のデータを保存できません。 |

#### 内部エラーの種類

内部エラー オブジェクトには、開発者が現在のエラーの調査に役立つエラー固有の詳細が含まれています。

```json
{
  "requestId": "782628eb-503a-4978-84f2-d7c634f25b15",
  "date": "Fri, 29 Apr 2022 11:20:19 GMT",
  "mscv": "QbBLwF7XAp0dt4Lw.1",
  "error": {
    "code": "badRequest",
    "message": "The request is invalid.",
    "innererror": {
      "code": "badOrMissingField",
      "message": "The request contains `includeQRCode`, but it is not boolean.",
      "target": "includeQRCode"
    }
  }
}
```

| 財産 | タイプ | 形容 |
| --- | --- | --- |
| `code` | 文字列 | 内部エラー コード。 エラーの種類に基づいて標準化されたコードが含まれています |
| `message` | 文字列 | 内部エラー メッセージ。 エラーの詳細なメッセージが含まれています。 この例では、`includeQRCode` フィールドの型が正しくありません。 |
| `target` | 文字列 | 随意。 ターゲットには、このエラーの原因となっている要求のフィールドが含まれています。 このフィールドは省略可能であり、エラーの種類によっては存在しない場合があります。 |

#### 内部エラー コード

| Code | 形容 |
| --- | --- |
| `badOrMissingField` | 要求の検証の問題が発生したときに返されます。 `target` フィールドには、問題の原因となっている要求のフィールドが含まれています。 |
| `notFound` | クライアントが要求しているリソースが見つからない場合に返されます。 `target` フィールドには、見つからないリソース名/ID が含まれています。 |
| `tokenError` | JSON Web トークン (JWT) などのトークンに関する検証の問題に対して返されます。 `target` フィールドには、問題の原因となったトークン名が含まれます (該当する場合)。 |
| `transientError` | 後の段階で要求を再試行した場合に、クライアントが正常な応答を取得できる可能性があるすべてのケースに対して返されます。 このコードが返される一般的な例は、HTTP 429 コードが返される場合です。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/get-started-request-api"} -->
## 要求サービス REST API を呼び出す - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api
- Summary: 要求サービス REST API を使用して資格情報を発行して確認する方法について説明します。

### 概要

Microsoft Entra Verified ID には、要求サービス REST API が含まれています。 この API を使用すると、資格情報を発行して確認できます。 この記事では、要求サービス REST API の使用を開始する方法について説明します。

### API アクセス トークン

要求サービス REST API にアクセスできるように、アプリケーションに必要なアクセス許可を持つ有効なアクセス トークンを含める必要があります。 Microsoft ID プラットフォームによって発行されたアクセス トークンには、要求サービス REST API が呼び出し元を検証するために使用する情報 (スコープ) が含まれています。 アクセス トークンは、呼び出し元が要求している操作を実行するための適切なアクセス許可を持っていることを保証します。

アクセス トークンを取得するには、アプリを Microsoft ID プラットフォームに登録し、要求サービス REST API へのアクセスを管理者が承認する必要があります。 "検証可能な資格情報アプリ" のアプリケーションを登録していない場合は、*アプリを登録する方法*を参照し、[アプリケーション シークレットを生成](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)します。

#### アクセス トークンを取得する

[OAuth 2.0 クライアント資格情報付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用して、Microsoft ID プラットフォームを使用してアクセス トークンを取得します。 この目的には、信頼できるライブラリを使用してください。 このチュートリアルでは、Microsoft Authentication Library ([MSAL](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview)) を使用します。 MSAL を使用すると、セキュリティで保護された Web API を呼び出すことができるアプリに認証と承認を簡単に追加できます。

## [HTTP](#tab/http)
```http
POST /{tenant}/oauth2/v2.0/token HTTP/1.1           //Line breaks for clarity
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=3db474b9-6a0c-4840-96ac-1fceb342124f/.default
&client_secret=sampleCredentia1s
&grant_type=client_credentials
```

## [C#](#tab/csharp)
```csharp
// Initialize MSAL library by using the following code
ConfidentialClientApplicationBuilder.Create(AppSettings.ClientId)
    .WithClientSecret(AppSettings.ClientSecret)
    .WithAuthority(new Uri(AppSettings.Authority))
    .Build();

// Acquire an access token
result = await app.AcquireTokenForClient(AppSettings.Scopes)
                .ExecuteAsync();
```

## [Node.js](#tab/nodejs)
```nodejs
// Initialize MSAL library by using the following code
const msalConfig = {
  auth: {
      clientId: config.azClientId,
      authority: `https://login.microsoftonline.com/${config.azTenantId}`,
      clientSecret: config.azClientSecret,
  },
  system: {
      loggerOptions: {
          loggerCallback(loglevel, message, containsPii) {
              console.log(message);
          },
          piiLoggingEnabled: false,
          logLevel: msal.LogLevel.Verbose,
      }
  }
};
const cca = new msal.ConfidentialClientApplication(msalConfig);
const msalClientCredentialRequest = {
  scopes: ["3db474b9-6a0c-4840-96ac-1fceb342124f/.default"],
  skipCache: false, 
};
module.exports.msalCca = cca;
module.exports.msalClientCredentialRequest = msalClientCredentialRequest;

// Acquire an access token
const result = await mainApp.msalCca.acquireTokenByClientCredential(mainApp.msalClientCredentialRequest);
    if ( result ) {
      accessToken = result.accessToken;
    }
```

## [Python](#tab/python)
```python
# Initialize MSAL library by using the following code
msalCca = msal.ConfidentialClientApplication( config["azClientId"], 
    authority="https://login.microsoftonline.com/" + config["azTenantId"],
    client_credential=config["azClientSecret"],
    )

# Acquire an access token
accessToken = ""
result = msalCca.acquire_token_for_client( scopes="3db474b9-6a0c-4840-96ac-1fceb342124f/.default" )
if "access_token" in result:
    accessToken = result['access_token']
```

## [Java](#tab/java)
```java
// Initialize MSAL library by using the following code
ConfidentialClientApplication app = ConfidentialClientApplication.builder(
                clientId,
                ClientCredentialFactory.createFromSecret(clientSecret))
                .authority(authority)
                .build();

// Acquire an access token
ClientCredentialParameters clientCredentialParam = ClientCredentialParameters.builder(
                Collections.singleton(scope))
                .build();
CompletableFuture<IAuthenticationResult> future = app.acquireToken(clientCredentialParam);
IAuthenticationResult result = future.get();
return result.accessToken();
```

---

前のコードでは、次のパラメーターを指定します。

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| 権限 | 必須 | アプリケーションが操作を計画しているディレクトリ テナント。 例: `https://login.microsoftonline.com/{your-tenant}`. (`your-tenant` を [テナント ID または名前](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/tenant-management-read-tenant-name)に置き換えます。 |
| クライアント ID | 必須 | アプリに割り当てられているアプリケーション ID。 この情報は、アプリを登録した Azure portal で確認できます。 |
| クライアント シークレット | 必須 | アプリ用に生成したクライアント シークレット。 |
| スコープ | 必須 | `3db474b9-6a0c-4840-96ac-1fceb342124f/.default`に設定する必要があります。 この設定により、 の `VerifiableCredential.Create.All`要求が含まれたアクセス トークンが生成されます。 |

コンソール アプリの ID を使用してアクセス トークンを取得する方法の詳細については、次のいずれかの記事を参照してください。

- [C#](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-call-api)
- [Python](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-python-daemon)
- [Node.js](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-nodejs-console)
- [Java](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-java-daemon)

クライアント シークレットの代わりに [証明書を使用してトークンを要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) することもできます。

## [HTTP](#tab/http)
```http
POST /{tenant}/oauth2/v2.0/token HTTP/1.1   //Line breaks for clarity
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=3db474b9-6a0c-4840-96ac-1fceb342124f/.default
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=eyJhbGciOiJSUzI1NiIsIng1dCI6Imd4OHRHeXN5amNScUtqRlBuZDdSRnd2d1pJMCJ9.eyJ{a lot of characters here}M8U3bSUKKJDEg
&grant_type=client_credentials
```

## [C#](#tab/csharp)
```csharp
// Initialize MSAL library by using the following code
X509Certificate2 certificate = AppSettings.ReadCertificate(AppSettings.CertificateName);
    app = ConfidentialClientApplicationBuilder.Create(AppSettings.ClientId)
        .WithCertificate(certificate)
        .WithAuthority(new Uri(AppSettings.Authority))
        .Build();

// Acquire an access token
result = await app.AcquireTokenForClient(AppSettings.Scopes)
                .ExecuteAsync();
```

## [Node.js](#tab/nodejs)
```nodejs
// Initialize MSAL library by using the following code
const msalConfig = {
  auth: {
      clientId: config.azClientId,
      authority: `https://login.microsoftonline.com/${config.azTenantId}`,
      clientCertificate: {
            thumbprint: "CERT_THUMBPRINT", // a 40-digit hexadecimal string
            privateKey: "CERT_PRIVATE_KEY"
        }
  },
  system: {
      loggerOptions: {
          loggerCallback(loglevel, message, containsPii) {
              console.log(message);
          },
          piiLoggingEnabled: false,
          logLevel: msal.LogLevel.Verbose,
      }
  }
};
const cca = new msal.ConfidentialClientApplication(msalConfig);
const msalClientCredentialRequest = {
  scopes: ["3db474b9-6a0c-4840-96ac-1fceb342124f/.default"],
  skipCache: false, 
};
module.exports.msalCca = cca;
module.exports.msalClientCredentialRequest = msalClientCredentialRequest;

// Acquire an access token
const result = await mainApp.msalCca.acquireTokenByClientCredential(mainApp.msalClientCredentialRequest);
    if ( result ) {
      accessToken = result.accessToken;
    }
```

## [Python](#tab/python)
```python
# Initialize MSAL library by using the following code
with open(config["azCertificatePrivateKeyLocation"], "rb") as file:
    private_key = file.read()
with open(config["azCertificateLocation"]) as file:
    public_certificate = file.read()
cert = load_pem_x509_certificate(data=bytes(public_certificate, 'UTF-8'), backend=default_backend())
thumbprint = (cert.fingerprint(hashes.SHA1()).hex())
msalCca = msal.ConfidentialClientApplication( config["azClientId"], 
    authority="https://login.microsoftonline.com/" + config["azTenantId"],
    client_credential={
        "private_key": private_key,
        "thumbprint": thumbprint,
        "public_certificate": public_certificate
    }
)    
# Acquire an access token
accessToken = ""
result = msalCca.acquire_token_for_client( scopes="3db474b9-6a0c-4840-96ac-1fceb342124f/.default" )
if "access_token" in result:
    accessToken = result['access_token']
```

## [Java](#tab/java)
```java
// Initialize MSAL library by using the following code
PKCS8EncodedKeySpec spec = new PKCS8EncodedKeySpec(Files.readAllBytes(Paths.get(certKeyLocation)));
PrivateKey key = KeyFactory.getInstance("RSA").generatePrivate(spec);
java.io.InputStream certStream = (java.io.InputStream)new ByteArrayInputStream(Files.readAllBytes(Paths.get(certLocation)));
X509Certificate cert = (X509Certificate) CertificateFactory.getInstance("X.509").generateCertificate(certStream);
ConfidentialClientApplication app = ConfidentialClientApplication.builder(
                clientId,
                ClientCredentialFactory.createFromCertificate(key, cert))
                .authority(authority)
                .build();
// Acquire an access token
ClientCredentialParameters clientCredentialParam = ClientCredentialParameters.builder(
                Collections.singleton(scope))
                .build();
CompletableFuture<IAuthenticationResult> future = app.acquireToken(clientCredentialParam);
IAuthenticationResult result = future.get();
return result.accessToken();
```

---

### API を呼び出す

検証可能な資格情報を発行または確認するには:

1. 要求サービス REST API への HTTP POST 要求を作成します。 テナント ID はアクセス トークンのクレームとして存在するため、URL に必要がなくなりました。

    **発行**

    ```http
    POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createIssuanceRequest
    ```

     を確認してください

    ```http
    POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createPresentationRequest
    ```
2. アクセス トークンをベアラー トークンとして HTTP 要求の承認ヘッダーにアタッチします。

    ```http
    Authorization: Bearer <token>
    ```
3. `Content-Type` ヘッダーを `application/json`に設定します。
4. [発行](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload)または[提示](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#presentation-request-payload)の要求ペイロードを準備して、要求本文にアタッチします。
5. 要求サービス REST API に要求を送信します。

要求サービス API は、正常な呼び出し時に HTTP 状態コード `201 Created` を返します。 API 呼び出しでエラーが返された場合は、[エラーリファレンスドキュメント](https://learn.microsoft.com/ja-jp/entra/verified-id/error-codes)確認してください。

### 発行要求の例

次の例は、検証可能な資格情報の発行要求を示しています。 ペイロードの詳細については、[サービス REST API 発行仕様](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api)を参照してください。

```http
POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createIssuanceRequest
Content-Type: application/json
Authorization: Bearer  <token>

{...JSON payload...}
```

## [発行要求](#tab/issuancerequest)
`idTokenHint` 構成証明フローを使用した発行要求:

```json
{
    "authority": "did:web:verifiedid.contoso.com",
    "callback": {
        "url": "https://contoso.com/api/issuer/issuanceCallback",
        "state": "de19cb6b-36c1-45fe-9409-909a51292a9c",
        "headers": {
            "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
        }
    },
    "registration": {
        "clientName": "Verifiable Credential Expert Sample"
    },
    "type": "VerifiedCredentialExpert",
    "manifestUrl": "https://verifiedid.did.msidentity.com/v1.0/00001111-aaaa-2222-bbbb-3333cccc4444/verifiableCredentials/contracts/VerifiedCredentialExpert1",
    "pin": {
        "value": "3539",
        "length": 4
    },
    "claims": {
        "given_name": "Megan",
        "family_name": "Bowen"
    }
}
```

## [有効期限付き](#tab/expirydate)
`idTokenHint` 構成証明フローを使用した発行要求:

```json
{
    "authority": "did:web:verifiedid.contoso.com",
    "callback": {
        "url": "https://contoso.com/api/issuer/issuanceCallback",
        "state": "de19cb6b-36c1-45fe-9409-909a51292a9c",
        "headers": {
            "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
        }
    },
    "registration": {
        "clientName": "Verifiable Credential Expert Sample"
    },
    "type": "VerifiedCredentialExpert",
    "manifestUrl": "https://verifiedid.did.msidentity.com/v1.0/00001111-aaaa-2222-bbbb-3333cccc4444/verifiableCredentials/contracts/VerifiedCredentialExpert1",
    "pin": {
        "value": "3539",
        "length": 4
    },
    "claims": {
        "given_name": "Megan",
        "family_name": "Bowen"
    },
    "expirationDate": "2024-12-31T23:59:59.000Z"
}
```

---

完全なコードについては、次のいずれかのコード サンプルを参照してください。

- [C#](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/blob/main/1-asp-net-core-api-idtokenhint/IssuerController.cs)
- [Node.js](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node/blob/main/1-node-api-idtokenhint/issuer.js)
- [Python](https://github.com/Azure-Samples/active-directory-verifiable-credentials-python/blob/main/1-python-api-idtokenhint/issuer.py)
- [Java](https://github.com/Azure-Samples/active-directory-verifiable-credentials-java/blob/main/1-java-api-idtokenhint/src/main/java/com/verifiablecredentials/javaaadvcapiidtokenhint/controller/IssuerController.java)

### プレゼンテーション要求の例

次の例では、検証可能な資格情報のプレゼンテーション要求を示します。 ペイロードの詳細については、「[要求サービス REST API の提示の仕様](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api)」を参照してください。

```http
POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createPresentationRequest
Content-Type: application/json
Authorization: Bearer  <token>

{...JSON payload...}
```

## [プレゼンテーション依頼](#tab/presentationrequest)
特定の種類と発行者を持つ資格情報のプレゼンテーション要求:

```json
{
  "authority": "did:web:verifiedid.contoso.com",
  "callback": {
    "url": "https://contoso.com/api/verifier/presentationCallback",
    "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58",
    "headers": {
      "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
    }
  },
  "registration": {
    "clientName": "Veritable Credential Expert Verifier"
  },
  "includeReceipt": true,
  "requestedCredentials": [
    {
      "type": "VerifiedCredentialExpert",
      "purpose": "So we can see that you are a veritable credentials expert",
      "acceptedIssuers": [
        "did:web:verifiedid.contoso.com"
      ],
      "configuration": {
        "validation": {
          "allowRevoked": true,
          "validateLinkedDomain": true
        }
      }
    }
  ]
}
```

## [要求制約を使用](#tab/constraints)
[クレーム制約](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#constraints-type)に関するプレゼンテーションのリクエスト:

```json
{
  "authority": "did:web:verifiedid.contoso.com",
  "includeReceipt": false,
  "registration": {
    "clientName": "Contoso Job Application Center",
    "purpose": "Provide proof of attended courses"
  },
  "callback": {
    "url": "https://contoso.com/api/verifier/presentationCallback",
    "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58",
    "headers": {
      "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
    }
  },
  "requestedCredentials": [
    {
      "type": "FabrikamCourseCertification",
      "acceptedIssuers": [ "did:web:learn.fabrikam.com" ],
      "constraints": [ 
        {  
          "claimName": "courseCode",
          "values": ["FC100", "FC110", "FC150"], 
        }, 
        {  
          "claimName": "courseTitle",
          "contains": "network", 
        } 
      ],
      "configuration": {
        "validation": {
          "allowRevoked": false,
          "validateLinkedDomain": true
        }
      }
    }
  ]
}
```

## [FaceCheck を使用](#tab/facecheck)
FaceCheck を使用したプレゼンテーション要求。 FaceCheck を使用する場合、faceCheck ではレシートがサポートされていないため、 `includeReceipt` は false である必要があります。

```json
{
  "authority": "did:web:verifiedid.contoso.com",
  "includeReceipt": false,
  "registration": {
    "clientName": "Contoso Job Application Center",
    "purpose": "Provide proof of attended courses"
  },
  "callback": {
    "url": "https://contoso.com/api/verifier/presentationCallback",
    "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58",
    "headers": {
      "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
    }
  },
  "requestedCredentials": [
    {
      "type": "VerifiedEmployee",
      "acceptedIssuers": [ "did:web:learn.contoso.com" ],
      "configuration": {
        "validation": {
          "allowRevoked": false,
          "validateLinkedDomain": true,
          "faceCheck": {
            "sourcePhotoClaimName": "photo",
            "matchConfidenceThreshold": 70
          }
        }
      }
    }
  ]
}
```

---

完全なコードについては、次のいずれかのコード サンプルを参照してください。

- [C#](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/blob/main/1-asp-net-core-api-idtokenhint/VerifierController.cs)
- [Node.js](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node/blob/main/1-node-api-idtokenhint/verifier.js)
- [Python](https://github.com/Azure-Samples/active-directory-verifiable-credentials-python/blob/main/1-python-api-idtokenhint/verifier.py)
- [Java](https://github.com/Azure-Samples/active-directory-verifiable-credentials-java/blob/main/1-java-api-idtokenhint/src/main/java/com/verifiablecredentials/javaaadvcapiidtokenhint/controller/VerifierController.java)

### コールバック イベント

要求ペイロードには、[発行](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#callback-events) と [プレゼンテーション](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#callback-events) コールバック エンドポイントが含まれています。 エンドポイントは Web アプリケーションの一部であり、HTTPS プロトコルを介して一般公開する必要があります。 要求サービス API は、エンドポイントを呼び出して、特定のイベントについてアプリに通知します。 たとえば、ユーザーが QR コードをスキャンしたり、認証アプリへのディープ リンクを使用したり、プレゼンテーション プロセスを完了したりする場合などです。

次の図は、要求サービス REST API に対してアプリが行う呼び出しと、アプリケーションへのコールバックを示しています。

[Image: API とコールバック イベントの呼び出しを示す図。]

受信 HTTP POST 要求をリッスンするようにエンドポイントを構成します。 次のコード スニペットは、発行コールバック HTTP 要求を処理する方法と、それに応じて UI を更新する方法を示しています。

## [HTTP](#tab/http)
適用されません。 他のプログラミング言語のいずれかを選択します。

## [C#](#tab/csharp)
```csharp
[HttpPost]
public async Task<ActionResult> IssuanceCallback()
{
try
{
    string content = new System.IO.StreamReader(this.Request.Body).ReadToEndAsync().Result;
    _log.LogTrace("callback!: " + content);
    JObject issuanceResponse = JObject.Parse(content);
    
    // More code here
    if (issuanceResponse["code"].ToString() == "request_retrieved")
    {
        var cacheData = new
        {
            status = "request_retrieved",
            message = "QR Code is scanned. Waiting for issuance...",
        };
        _cache.Set(state, JsonConvert.SerializeObject(cacheData));

        // More code here
    }
}
```

完全なコードについては、GitHub リポジトリの [発行](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/blob/main/1-asp-net-core-api-idtokenhint/IssuerController.cs) と [プレゼンテーション](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/blob/main/1-asp-net-core-api-idtokenhint/VerifierController.cs) コードを参照してください。

## [Node.js](#tab/nodejs)
```nodejs
mainApp.app.post('/api/issuer/issuance-request-callback', parser, async (req, res) => {
  var body = '';
  req.on('data', function (data) {
    body += data;
  });
  req.on('end', function () {
    requestTrace( req );
    console.log( body );
    var issuanceResponse = JSON.parse(body.toString());
    var message = null;
    
    if ( issuanceResponse.code == "request_retrieved" ) {
      message = "QR Code is scanned. Waiting for issuance to complete...";
    }
    if ( issuanceResponse.code == "issuance_successful" ) {
      message = "Credential successfully issued";
    }
    if ( issuanceResponse.code == "issuance_error" ) {
      message = issuanceResponse.error.message;
    }
    
    // More code here
    res.send()
  });  
  res.send()
})
```

## [Python](#tab/python)
```python
@app.route("/api/issuer/issuance-request-callback", methods = ['POST'])
def issuanceRequestApiCallback():
    if request.headers['api-key'] != apiKey:
        return Response( jsonify({'error':'api-key wrong or missing'}), status=401, mimetype='application/json')

    issuanceResponse = request.json
    if issuanceResponse["code"] == "request_retrieved":
        cacheData = {
            "status": issuanceResponse["code"],
            "message": "QR Code is scanned. Waiting for issuance to complete..."
        }
        cache.set( issuanceResponse["state"], json.dumps(cacheData) )
        return ""

    if issuanceResponse["code"] == "issuance_successful":
        cacheData = {
            "status": issuanceResponse["code"],
            "message": "Credential successfully issued"
        }
        cache.set( issuanceResponse["state"], json.dumps(cacheData) )
        return ""

    if issuanceResponse["code"] == "issuance_error":
        cacheData = {
            "status": issuanceResponse["code"],
            "message": issuanceResponse["error"]["message"]
        }
        cache.set( issuanceResponse["state"], json.dumps(cacheData) )
        return ""

    return ""
```

## [Java](#tab/java)
```java
@RequestMapping(value = "/api/issuer/issue-request-callback", method = RequestMethod.POST, produces = "application/json", consumes = "application/json")
    public ResponseEntity<String> issueRequestCallback( HttpServletRequest request
                                                      , @RequestHeader HttpHeaders headers
                                                      , @RequestBody String body ) {
        ObjectMapper objectMapper = new ObjectMapper();
        try {
            if ( !request.getHeader("api-key").equals(apiKey) ) {
                lgr.info( "api-key wrong or missing" );
                return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body( "api-key wrong or missing" );
            }
            JsonNode presentationResponse = objectMapper.readTree( body );
            String code = presentationResponse.path("code").asText();
            ObjectNode data = null;
            if ( code.equals( "request_retrieved" )  ) {
                data = objectMapper.createObjectNode();
                data.put("message", "QR Code is scanned. Waiting for issuance to complete..." );
            }
            if ( code.equals("issuance_successful") ) {
                data = objectMapper.createObjectNode();
                data.put("message", "Credential successfully issued" );
            }
            if ( code.equals( "issuance_error" ) ) {
                data = objectMapper.createObjectNode();
                data.put("message", presentationResponse.path("error").path("message").asText() );
            }
            if ( data != null ) {
                data.put("status", code );
                cache.put( presentationResponse.path("state").asText(), objectMapper.writerWithDefaultPrettyPrinter().writeValueAsString(data) );
            }
        } catch (java.io.IOException ex) {
            ex.printStackTrace();
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body( "Technical error" );
        }
        return ResponseEntity.ok().body( "{}" );
    }
```

完全なコードについては、GitHub リポジトリの [発行](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node/blob/main/1-node-api-idtokenhint/issuer.js) と [プレゼンテーション](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node/blob/main/1-node-api-idtokenhint/verifier.js) コードを参照してください。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/helpdesk-with-verified-id"} -->
## Microsoft Entra Verified ID による検証済みヘルプデスク - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/helpdesk-with-verified-id
- Summary: ヘルプデスク シナリオでの検証方法を説明する設計パターン

### 概要

ヘルプデスクの課題としていまだに解決されていないのが、呼び出し元の身元確認、特に電話、チャット、または電子メールでサポートを求めている相手先の身元を確認することです。 個人を特定できる情報 (PII) やナレッジ ベースの認証などの従来の方法は、フィッシング、ソーシャル エンジニアリング、さらには AI を利用した音声複製を使用して防御をバイパスする、今日の高度な攻撃者には一致しません。 その結果は深刻です。圧力の下で、ヘルプデスクエージェントは意図せずに機密データを公開したり、不正なアクションを承認したりする可能性があります。

### 進む方法: 強力でフィッシングに強い認証

ユーザー エクスペリエンスを損なうことなくこれらの進化する脅威から防御するには、組織は今日の脅威の状況に合わせて構築された最新の検証戦略を採用する必要があります。 これには次のものが含まれます。

- フィッシングに対する耐性のある認証 (パスキーなど)
- 異常な動作にフラグを設定する AI 主導の不正行為検出
- 厳密な ID チェックを適用するゼロ トラスト原則
- PII に依存せずに、エンタープライズ レベルの ID 検証を行います。

Microsoft では、管理者がユーザー エクスペリエンスを損なうことなくセキュリティを強化できるソリューションを提供しています。 組織は、次の 2 つの主要なパターンを採用できます。

1. 強力な認証: ユーザーは、ヘルプデスクのサポートを要求する前に、既存の企業資格情報で認証を行います。 ユーザーは、リソースへのアクセスが許可される前に、強力なフィッシング耐性の資格情報を提示するように求められます。 Microsoft プラットフォームでは、音声、ビデオ、チャット、テキスト メッセージング/SMS、電子メールなどをすべてのアプリケーションに追加するためのマルチチャネル通信 API をサポートする Azure Communication Services などのソリューションを提供しています。 [Azure Communication Services (ACS)](https://azure.microsoft.com/products/communication-services/?msockid=27ae7d5196f463891a416cf192f46589#Features-3) では、ユーザーが URL にアクセスして、ACS 統合アプリを介してヘルプデスクとの直接の暗号化された音声/ビデオ/チャット セッションを開始するセキュリティ パターンがサポートされています。 認証は Microsoft Entra ID を使用して管理され、ACS トークンをセキュリティで保護することで、アクセスが制御され、承認されていない接続が防止されます。
2. 総損失復旧: ユーザーがすべての認証資格情報を失った場合、セキュリティを損なうことなくアクセスを再確立するために、セキュリティで保護されたポリシー駆動型の回復プロセスが実装されます。 Microsoft Entra Verified ID を使用すると、このような企業が既存のヘルプデスクとサービス デスクの操作に、検証プロセスをシームレスに追加することができます。 検証に成功したら、サービス デスクによって、パスワード リセット、一時アクセス パス (TAP) のプロビジョニング、MFA (多要素認証) オンボード、アカウントの更新などのタスクが提供され、セルフサービス自動化が有効になる可能性があります。 この記事では、損失の合計復旧シナリオで Microsoft Entra 検証済み ID を使用する方法について説明します。

### このパターンを使用する状況

- API をサポートするサービス デスク システムがある。
- サービス デスク システムによるプログラム統合が可能で、Microsoft Entra ID またはその他のディレクトリ サービス システムにクエリを実行し、ユーザー プロファイルに対して信頼性の高い照合と更新を実行できる。

### 解決策

検証フローをデプロイするには、企業は次の 3 つの主要な手順に従う必要があります。

1. Microsoft 365 テナントで Microsoft Entra Verified ID を設定し、発行のために VerifiedEmployee 資格情報を有効にします。 または、IDV (ID 証明と検証) パートナーの https://aka.ms/verifiedidisvを使用して、ID 検証フローに基づいて検証済み ID を発行することもできます。
2. ユーザーに Verified ID を発行します。
3. 既存のサービス デスク ソリューションに検証フローを追加します。

#### Microsoft Entra の検証済み ID を設定する

Microsoft Entra Verified ID サービスを設定するには、クイック構成の手順、[Microsoft Entra Verified ID のテナントの設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)に関するページに従ってください。 顧客が[詳細設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を使用して Verified ID を設定することもでき、この場合、管理者が Azure Key Vault を構成し、分散型 ID の登録とドメインの検証を行う必要があります。

#### VerifiedEmployeeの検証済みIDの発行を始めましょう

1. 自分の [Microsoft Entra テナント](https://entra.microsoft.com/#view/Microsoft_AAD_UsersAndTenants/UserManagementMenuBlade/%7E/AllUsers/menuId/)でテスト ユーザーを作成し、[自分自身](https://support.microsoft.com/office/add-your-profile-photo-to-microsoft-365-2eaf93fd-b3f1-43b9-9cdc-bdcd548435b7)の写真をアップロードします。
2. [MyAccount](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick#myaccount-available-now-to-simplify-issuance-of-workplace-credentials) に移動し、テスト ユーザーとしてサインインして、そのユーザーに VerifiedEmployee 資格情報を発行します。

    [Image: VerifiedEmployee の使い始めガイドのスクリーンショット。]

まず、すべてのユーザーまたは特定のユーザー グループを選択することで、Verified ID の発行を要求できるユーザーを選択します。 次に、https://myaccount.microsoft.com にサインインし、[Microsoft Authenticator](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) を使用して、[顔チェック](https://www.microsoft.com/security/mobile-authenticator-app)用の資格情報を取得します。

#### サービス デスク ソリューションに検証フローを追加する

企業は、次のいずれかの方法で Microsoft Entra Verified ID 統合を設定できます。

- サービス デスク Web アプリの `Get Verified` ボタンのようなインライン プロセスとして追加し、手順に従ってプレゼンテーション要求を追加し、Face Check で検証済み ID を確認します。 手順については、リンク https://aka.ms/verifiedidfacecheckに記載されています。
- `VerifiedEmployee` で Microsoft Entra Verified ID を受け入れることができる専用の Web アプリケーションを設定します。 GitHub [サンプル](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/tree/main/6-woodgrove-helpdesk)を使用して、カスタム Web アプリをデプロイします。 `Deploy to Azure`を選択して、マネージド ID を使用する [ARM テンプレート](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/templates/)をデプロイします。

    [Image: ARM テンプレートを使用した Azure へのデプロイのスクリーンショット。]

企業は Webhook を追加し、[顔チェック](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)による Verified ID 検証の応答を ServiceDesk ツールに送信できます。 ここに示す Teams チャネルに [Webhook を追加](https://learn.microsoft.com/ja-jp/microsoftteams/platform/webhooks-and-connectors/what-are-webhooks-and-connectors)する例を参照してください。 この GitHub サンプルでは、Azure App Service を使用して検証 Web アプリを Azure にデプロイします。

企業が[一時アクセス パス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass)生成などのセルフサービス自動化サービスを追加できるのは、Verified ID から要求を受け、Verified ID の検証が成功した後です。 GitHub [サンプル](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/tree/main/5-onboard-with-tap)では、このセルフサービス自動化プロセスについて説明します。

**マネージド サービス プロバイダー (MSP)** または**クラウド ソリューション プロバイダー (CSP**) の場合は、既存の Service Desk プロセスにこのパターンを追加することもできます。 検証フローをインラインで、またはカスタム Web アプリケーションとしてデプロイします。 プレゼンテーション フローでは、ペイロードに `acceptedIssuers` フィールドを追加し、顧客が Face Check を使用して VerifiedEmployee を確認するための分散識別子 (DID) を指定します。

```json
...
"requestedCredentials": [ 
  { 
    "type": "VerifiedEmployee", 
    "acceptedIssuers": [ "<authority1>", "<authority2>", "..." ], 
    "configuration": { 
      "validation": { 
        "allowRevoked": false, 
        "validateLinkedDomain": true, 
        "faceCheck": { 
          "sourcePhotoClaimName": "photo", 
          "matchConfidenceThreshold": 70 
        } 
      }
  ...
```

[Image: 顔チェックのシーケンス図。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/high-assurance"} -->
## Microsoft Entra高保証 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance
- Summary: ID が検証されたユーザーのオンボーディング、リソース アクセス、リスクの是正、アカウントの回復のための Microsoft Entra 高保証シナリオを計画します。

Microsoft Entra の高保証は、ID 検証を、サポート対象のオンボーディング、資格情報の登録、保護されたアクセス、リスクの是正、アカウントの回復と結び付ける、Microsoft Entra 製品全体にまたがるシナリオです。 これにより、資格情報の登録方法に関する詳細と共に検証履歴を記録および確認する機能など、ユーザーのライフサイクル全体で適切なユーザーが目的のアカウントにアクセスしていることを確認できます。

この概要では、プレビュー スコープについて説明し、製品チームが管理する構成ガイドを案内します。 ID 検証では、これらの体験がサポートされます。それ自体が認証方法でも、サインイン、MFA、またはセルフサービスパスワードリセットの代わりでもない。

### ユーザー資格

プレビュー期間中、この記事で説明する高保証レベルの利用シナリオでは、以下の機能はサポートされません。

- 招待されたゲスト ユーザーまたは外部ゲスト ユーザー (B2B コラボレーション ゲストを含む)。
- フェデレーションによる認証を行うユーザー。

これらの制限は、ID 検証を伴う新規登録、リソースへのアクセスに関するID 検証、ID 検証を通じたリスク是正、アカウントの復旧に適用されます。 ID 検証プロファイルの対象となっているユーザーを招待したり、グループに追加したりしても、そのユーザーが対象者となるわけではありません。

これらの制限は、統合された高信頼性ジャーニーに適用されるものであり、Microsoft Entra Verified ID のすべての使用方法やライフサイクル ワークフローのタスクに適用されるわけではありません。 既存の [TAP ゲスト アクセス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#guest-access)はこれとは別のものであり、これらの利用フローに対するサポートは提供されていません。

### サポートされているプロセス

ジャーニーを使用して、その設定とポリシー所有者を選択します。

| 旅路 | Purpose | 製品によるガイダンス |
| --- | --- | --- |
| 本人確認済みオンボーディング | ライフサイクル ワークフロー オーケストレーションを使用して、資格情報の初期設定をする前に新規採用者の本人確認を行います。 | [ID 確認を使用してユーザーをオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification) |
| リソース アクセスの検証 | 保護されたリソースまたはアクションの初期認証後に ID 検証を要求する。 | [条件付きアクセス ID 検証ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#configure-a-resource-access-policy)。 |
| リスク軽減 | サポートされているユーザー リスクまたはサインイン リスク条件が適用される場合は、検証が必要です。 | [リスクの ID 検証](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-identity-protection-policies#identity-verification-for-risk)。 |
| アカウントの回復 | 既存の認証方法が使用できない場合はアカウントの所有権を確認し、代替資格情報を登録します。 | [アカウント回復の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-account-recovery-overview)。 |

オンボーディングと復旧により、資格情報が確立または復元されます。 通常のリソース アクセス ポリシーに代わるものではありません。 条件付きアクセスは、オンボードと復旧のアクションを通じて、これらのフローにセキュリティを追加できます。

#### 機密性の高い Teams 会議を保護する

Microsoft Teamsは、リソースへのアクセス時の本人確認フローを個々の会議に拡張します。 管理者は、ID 検証を必要とする条件付きアクセス ポリシーを認証コンテキストに関連付け、そのコンテキストを会議の開催者が使用できるようにします。 開催者は、機密性の高い会議の要件設定を選択できます。

同じ ユーザー資格制限が 会議の参加者に適用されます。

Teams 会議の詳細な条件付きアクセスは現在プレビュー段階です。 セットアップとサポートされている会議の設定については、「[条件付きアクセスを使用してMicrosoft Teams会議を保護する](https://learn.microsoft.com/ja-jp/microsoftteams/granular-conditional-access-meetings)」を参照してください。

### 共有検証プロファイル

ID 検証プロファイルは、シナリオをプロバイダー、受け付ける認証情報、アカウント検証構成、およびユーザー スコープに関連付けます。 それらを使用するワークフローまたはポリシーを設定する前に、共有プロファイルを構成します。

[ID 検証プロファイルの概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id)は、プロファイルのセットアップと[資格情報/シナリオ マトリックス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#credential-support-by-scenario)の正式な参照先です。 個別の適格性テーブルを維持するのではなく、ユーザー ジャーニーを計画するときに、そのマトリックスにリンクします。

プロファイルを作成すると、テナント全体のユーザーの ID 検証履歴が自動的に収集されます。 状態と履歴を確認する前に、プロファイル記事の [収集の前提条件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#prerequisites) を確認します。

### マイ アカウントの検証済み ID の発行

マイ アカウントを使用すると、ユーザーは組織がユーザーに提供する Microsoft Entra Verified ID 資格情報を取得できます。 テナントによって発行された `VerifiedEmployee` 資格情報は、引き続き既存のマイ アカウント発行設定を使用します。 その他のテナント発行の資格情報の種類と本人確認プロバイダーの確認済み ID では、ID 確認プロファイルが使用されます。 これらのプロファイルでは、セルフサービス発行を有効にし、ユーザーをスコープに含める必要があります。

マイ アカウントでのセルフサービス発行は、保護されたサインイン体験中のインライン発行とは別です。 資格情報を取得しても、別のサービスで ID 検証要求が完了したり、別の体験で受け入れられることが保証されたりすることはありません。 構成とユーザーのガイダンスについては、「[マイ アカウントからMicrosoft Entra Verified IDを取得する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-get-verified-id-my-account)」を参照してください。

### 検証と資格情報の登録

高保証パスキーを確立するには、サポートされている資格情報の登録プロセスの一環として ID 検証を完了してください。 パスキーの記録された来歴は、新しい登録を検証済み ID に結びつけ、その資格情報保証分類を記録します。

[資格情報の来歴と保証レベル分類](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-assurance-classification-preview)を使用して、個々のパスキーの**低**、**中**、または**高**の保証レベル分類を把握できるようにします。 [本人確認の状態と履歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#identity-verification-status-and-history)を使用して、アカウント レベルの検証証拠を確認します。 プレビュー期間中、資格情報の保証分類と来歴は、パスキーでのみ利用可能です。

サポートされている ID 検証済みのオンボード、復旧、またはその他の登録体験を通じて登録された新しいパスキーは、信頼のチェーンが損なわれていない場合、**高い** 保証が得られます。 ID 検証で使用される既存のパスキーには、 **中程度** の保証があります。 ID 検証のサポートの有効期限または無効化により、影響を受ける **High** パスキーと **Medium** パスキーが **Low** に低下します。 再確認に成功すると、以前 **High** だったパスキーでは新たに登録しなくても、以前のレベルが復元されます。 これらの変更は、その検証に依存する来歴を持つパスキーにのみ影響します。 これらのプロセスの違いと、信頼に対する変更については、「[資格情報保証ライフサイクル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-assurance-lifecycle)」を参照してください。

資格情報の発行は、ユーザーに資格情報を提供します。 提示では、検証要求を満たすために既存の資格情報が使用されます。 発行が成功しただけでは、ユーザーが元の確認要求を完了したことや、アクセス権を取得したことは確立されません。

保護されたリソース アクセスの場合、検証は初期認証に従い、追加の MFA または認証強度の要件に先行します。 資格情報を必要とするユーザーは、検証チャレンジでサポートされているインライン発行パスを使用します。

回復に成功すると、ユーザーのアカウントの検証履歴が記録されます。 回復中にユーザーがパスキーを登録すると、その資格情報に来歴が記録されます。 管理者は、検証の状態と履歴を使用して、パスキーがどのように登録されたか、およびそれをどの程度信頼できるかを把握します。

プレビュー期間中は、パスキー資格情報についてのみ、資格情報の来歴が記録されます。 レポート機能では、資格情報の来歴に関するポリシーの適用は行われず、また、検証済みアカウント上のすべての資格情報が同じ来歴を持つことも保証されません。 製品側で管理される証明に関するガイダンスについては、[ユーザー検証の状態と履歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#identity-verification-status-and-history)と[パスキー資格情報の来歴](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-provenance)に関する記事、および「[ID 検証レポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity#identity-verification-reporting)」を参照してください。

### プレビューの制限事項

各シナリオを、サポートされている構成に照らして計画します。

- **クラウドの提供状況:** プレビュー期間中、高保証シナリオは Microsoft パブリック クラウドでのみ利用できます。 ナショナル クラウドとソブリン クラウドはサポートされていません。
- **資格情報の適格性:** 共有プロファイル マトリックスを使用します。 従業員 ID の提示がサポートされていても、従業員 ID のインライン発行またはリスク軽減がサポートされていることを意味するものではありません。
- **Authenticator と Android の仕事用プロファイル:** オンボードまたは回復する前に [、Authenticator プレビューの前提条件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey#identity-verified-onboarding-and-recovery-during-preview) を確認します。 Android Management API (AM API) ユーザーは、パスキーの設定を必須とするのではなく、TAP の発行でそれらの手順を完了する必要があります。 デバイス コンプライアンス要件を使用した ID 検証のステップアップについては、 [Android Management API (AM API) と Enterprise Mobility Management API (EMM API) の互換性ガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#android-work-profile-compatibility-during-preview)を確認してください。
- **オンボードと回復のポリシー:**使用条件、認証強度、およびその他のほとんどのMicrosoft Entra固有のコントロールは、このユーザー アクションではサポートされていません。 サポートを追加するための現在の計画やタイムラインはありません。 これらの制限により、通常のリソース アクセス ポリシーのサポートは削除されません。 [制御の制限事項](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#review-control-limitations)を参照してください。
- **復旧登録:** パスキー構成証明が必要な場合、TAP フリーの登録は Android でのみサポートされます。 発行がオフになっている場合でも、iOS は引き続き一時アクセス パス (TAP) を受け取ります。 [アカウント回復のセットアップを確認し](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable)、復旧プラットフォームの動作がオンボーディングにも適用されるとは想定しないでください。
- **リスクの結果:** ID 検証が成功すると、トリガー ポリシーのリスク条件に応じて、ユーザー リスクまたはサインイン リスクが修復されます。 検証に失敗した場合でも、リスクは解消されません。 現在、リスクベースの条件付きアクセス ポリシーは、オンボーディング アクションには適用されません。 検証の完了、アクセスの決定、リスク レコードを個別に確認します。 **リスクの是正を要求**は、別個のアダプティブ コントロールです。
- **評価:** レポート専用モードでは、ID 検証をトリガーせずに適用できるポリシーが評価されます。 ID 検証済みのオンボーディングとアカウントの回復には、条件付きアクセス ポリシーの要件とは別に ID 検証が必要です。 [CA ウォークスルー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification)を使用してテストを計画します。

### 導入シーケンス

個々の体験を有効にする前に、共有基盤を構築します。

- **プロファイルと資格:** プロファイル ガイドを使用して、プロバイダーまたは発行者、アカウント検証規則、プロファイルの目的、およびユーザー スコープを構成します。
- **製品の構成:** 選択したジャーニーのライフサイクル ワークフロー、復旧設定、またはリスク ポリシー構成を準備します。
- **ポリシーの適用範囲:** 該当する条件付きアクセス ポリシーを設定します。 ブートストラップの競合、除外、緊急アクセス、制御の制限をまとめて確認します。
- **パイロット検証:** 必要に応じて、検証、発行、登録、アクセス、修復について、成功した場合と失敗した場合の両方の結果をテストします。 スコープを拡張する前に、サポート パスとロールバック パスを記録します。
- **操作:** 製品側で管理されるワークフロー履歴、サインイン レコード、[検証済み ID の監査アクティビティ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-audit-activities#verified-id)、およびユーザー検証の証拠を確認します。 本人確認書類と生体認証データは、トラブルシューティング チケットに含めないでください。

### ライセンス

要件は機能によって異なります。 1 つのシナリオの権利がすべてのプロセスに含まれると想定するのではなく、各製品ガイドにある [ID 検証ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification)とライセンスの前提条件を使用してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-create-a-free-developer-account"} -->
## Microsoft Entra開発者テナントを作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-a-free-developer-account
- Summary: Microsoft Entra Verified IDをテストするための開発者テナントを作成する方法について説明します。

### 概要

注

Microsoft Entra ID P2 ライセンスの要件は、2021 年 5 月上旬に削除されました。 Microsoft Entra ID Free レベルがサポートされるようになりました。

### 開発用のMicrosoft Entra テナントを作成する

開発およびテスト用のMicrosoft Entra テナントは、次のいずれかの方法で作成できます。

- **Microsoft 365開発者プログラム** - [Microsoft 365開発者プログラム](https://aka.ms/o365devprogram)に参加して、E5 ライセンス、構成済みのユーザー、グループ、メールボックスを持つサンドボックス テナントを取得します。 対象となるサブスクリプションまたはプログラムメンバーシップが必要です。詳細については、 [誰が資格を得るか](https://learn.microsoft.com/ja-jp/office/developer-program/microsoft-365-developer-program-faq#who-qualifies-for-a-microsoft-365-e5-developer-subscription-) を確認してください。
- **無料の Microsoft Entra テナント** — [新しいテナントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account)するには、[Azure 無料アカウント](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用します。 これにより、Microsoft Entra ID Free ティアが提供されます。 その後、[テストに必要に応じて、Microsoft Entra ID P1 または P2](https://learn.microsoft.com/ja-jp/entra/fundamentals/get-started-premium) の無料試用版を有効にすることができます。

Important

Microsoft 365開発者プログラムには、対象となるサブスクリプションまたはプログラム メンバーシップが必要です。 対象となるメンバーには、Visual Studio Enterprise または Professional サブスクライバー、ISV サクセス プログラムまたは Microsoft AI クラウド パートナー プログラムの参加者、Premier または Unified Support のお客様が含まれます。 詳細については、「[Microsoft 365 開発者プログラムの資格更新情報](https://devblogs.microsoft.com/microsoft365dev/stay-ahead-of-the-game-with-the-latest-updates-to-the-microsoft-365-developer-program/)」および「[Microsoft 365 E5 開発者サブスクリプションの対象者](https://learn.microsoft.com/ja-jp/office/developer-program/microsoft-365-developer-program-faq#who-qualifies-for-a-microsoft-365-e5-developer-subscription-)」を参照してください。 条件を満たしていない場合は、代わりに無料のテナント オプションを使用してください。

#### Microsoft 365開発者プログラムにサインアップする

対象となるサブスクリプションまたはプログラムのメンバーシップを持っていて、Microsoft 365開発者プログラムにサインアップする場合は、次の手順に従います。

1. [Microsoft 365 Developer Program](https://aka.ms/o365devprogram) ページで、**今すぐ参加**を選択します。
2. 新しい Microsoft アカウントでサインインするか、既存の (職場) アカウントを使用します。
3. サインアップ ページで、リージョンを選択し、会社名を入力して、プログラムの使用条件に同意します。
4. **次へ**を選択します。
5. [ **サブスクリプションの設定]** を選択します。 新しいテナントを作成するリージョンを指定し、ユーザー名とドメインを作成して、パスワードを入力します。 この手順では、新しいテナントとテナントの最初の管理者を作成します。
6. 新しいテナントの管理者アカウントを保護するために必要なセキュリティ情報を入力します。 この手順では、アカウントの多要素認証を設定します。

必要に応じて、ユーザー、グループ、メール、SharePointを含むサンプル データ パックを追加して、開発環境でのテストに役立てることもできます。 検証可能な資格情報発行サービスでは、これらのデータ パックは必要ありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-create-id-verification-profile"} -->
## Microsoft Entra Verified IDで ID 検証プロファイルを作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile
- Summary: Microsoft Entra Verified ID で ID 検証プロファイルを作成します。 ユーザー スコープ、検証方法、クレームの照合を構成し、運用環境にデプロイします。

ID 検証プロファイルは、サインイン時にアカウントの回復、オンボード、または検証のために組織がユーザーの ID を検証する方法を定義します。 各プロファイルは、その目的、スコープ内のユーザー、および検証方法を指定します。 また、クレームの検証ルールも定義しています。

このガイドは、ID 管理者がMicrosoft Entra Verified IDでプロファイルを作成および管理するのに役立ちます。 アカウントの検証を構成し、回復のためのユーザーの準備状態を確認し、評価から運用環境に移行します。 プロファイルの作成は、アカウント回復体験の有効化や条件付きアクセス ポリシーの構成とは別です。

作業を開始する前に、「本人確認 ID」と「顔認証」の設定、前提条件に記載されているアクセス許可を確認してください。

### Prerequisites

- Microsoft Entra ID P1 または、これと同等以上のライセンス。 [ID 検証ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification)を参照してください。
- Microsoft のパブリック クラウドのテナント。 このプレビュー機能は、国内クラウドおよび Sovereign Cloud ではご利用いただけません。
- [高保証ユーザー資格要件](https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance#user-eligibility)を満たすユーザー。 招待ユーザーまたは外部ゲスト ユーザー、およびフェデレーションを通じて認証するユーザーは、プレビュー期間中はサポートされません。
- テナントで[確認済み ID](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) が有効化され、[顔認証](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)が構成されています。
- テナントの [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) または [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) ロール。 最小限の特権には認証ポリシー管理者を使用します。 グローバル管理者は、ニーズを満たす他のロールの組み合わせがない場合にのみ使用します。
- Azure サブスクリプションの共同作成者または課金管理者ロール (ID 検証プロバイダー サブスクリプションに必要)。
- プロファイルの目的に応じて、Verified ID における ID 検証プロバイダーの構成、または写真などの必須クレームを含むテナント発行の資格情報。 ID 検証プロバイダーは、[Microsoft Security ストア](https://securitystore.microsoft.com/)を通じて構成および購入されます。

### ID 検証プロファイルの開始方法

[ **Getting started** ] タブには、セットアップ チェックリストと ID 検証の概要が表示されます。 最初のプロファイルを作成する前に、テナントのセットアップを確認するために使用します。

1. **認証ポリシー管理者**または**グローバル管理者**のロールで、[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **検証済み ID**&gt;**ID 検証プロファイル**に移動します。
3. **はじめに**では、チェックリストを確認し、シナリオに必要なタスクをすべて完了します。

    | セットアップ タスク | 設定する項目 |
    | --- | --- |
    | **確認済み ID の顔チェックを設定する** | [Face Check](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) を設定して、ライブ自撮りを検証済みの資格情報と照合します。 |
    | **本人確認の方法を選択する** | プロファイルの目的に応じて、[Microsoft Security Store](https://securitystore.microsoft.com/) を通じて ID 検証プロバイダーを登録または選択するか、Verified ID でテナントが発行した資格情報を使用してください。 |
    | **パスキーを有効にする** | アカウントの回復の場合は、認証方法ポリシーでパスキー (FIDO2) を有効にして、ユーザーがアクセスを回復した後にパスキーを登録できるようにします。 |
    | **最初の ID 検証プロファイルを作成する** | ウィザードを起動して、プロファイルの目的、モード、ユーザー グループ、検証方法、およびアカウントの検証を構成します。 |

    [Image: Face Check、Verification Method、passkeys、first-profile setup チェックリストを含む [開始する] タブのスクリーンショット。]
4. **最初の ID 検証プロファイルの作成** を選択してウィザードを開始します。 プロファイルが既にある場合は、代わりに [ **プロファイル**&gt;**プロファイルの作成** ] を選択します。

チェックリストには、テナントのセットアップ状態が表示されます。 スクリーンショットの完了したタスクは例であり、テナントでこれらのタスクが完了したことを確認するわけではありません。 アカウントの回復の場合、プロファイルの作成は [テナントのアカウント回復ポリシーの有効化に](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable)代わることはありません。

Tip

アカウントの復旧については、「アカウント復旧の概要」ページで**節約額の見積もり**を選択し、ヘルプデスクによる復旧と比較して、コスト削減額や時間短縮効果を確認してください。 詳細については、[アカウントの回復のコスト削減額を見積もる](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-cost-savings-estimator)を参照してください。

### プロファイルの詳細を追加する

構成するシナリオの目的を選択します。

1. プロファイルの一意の **名前** を入力し、必要に応じて **説明** を入力します。
2. **プロファイルの目的** を選択します。

    | Purpose | 検証方法 |
    | --- | --- |
    | **All**、 **Onboarding**、または **Recovery** | **本人確認プロバイダー** のみ。 |
    | **検証** | **ID 検証プロバイダー** または **テナントが発行した資格情報**。 プロファイルごとに 1 つの方法を選択します。 |

    アカウントの回復には、**回復** を選択します。 テナントが発行した資格情報をサインイン時の検証に使用するには、[**検証**] を選択します。
3. **次へ** を選択します。

[Image: 名前、説明、および 4 つのプロファイル目的の選択肢を含むプロファイルの詳細のスクリーンショット。]

### プロファイル モードを選択する

プロファイル モードの手順で、選択した体験へのプロファイルの参加方法を選択します。

1. モードの選択:

    | モード | Behavior |
    | --- | --- |
    | **評価** | アカウントの検証、回復、またはオンボーディングを完了せずに、ID 検証をテストします。 運用環境のデプロイ前に構成を検証するには、このモードを使用します。 |
    | **運用** | スコープ内のユーザーに対してエンドツーエンドの検証フローを有効にします。 プロファイルと該当するポリシーを検証した後、このモードを使用します。 |
2. 選択したモードを確認し、[ **次へ**] を選択します。

Note

**評価**モードと少人数のユーザー グループで開始します。 評価が成功しても、アカウントの復旧やオンボーディングの完了にはつながりません。 体験全体を有効にする準備が整ったら、プロファイルを**運用環境**に移動してください。

[Image: さまざまな検証と回復の結果を示す評価モードと運用モードのスクリーンショット。]

### ユーザー グループの選択

プロファイルの検証プロセスに参加させるユーザーを選択します。

Important

**Exclude** は、編集しているプロファイルだけでなく、すべての ID 検証プロファイルにグローバルに適用されます。 これらの除外は、**Verified ID** 認証方法ポリシーにも反映されます。 除外を変更する前に、**Include** を使用して特定のプロファイルのスコープを設定し、テナント全体への影響を確認してください。

1. **[ユーザー グループの選択]** で、**[含める]** を使用して **[ターゲットの選択]**&gt; を選択します。 テナント全体を含める準備ができた場合にのみ、 **すべてのユーザー** を使用します。
2. 対象範囲に含めるべきグループを追加してください。 展開範囲を広げる前に、小規模なグループから始めてください。
3. **除外**を慎重に確認してください。 除外は機能全体で行います。
4. **次へ** を選択します。

[Image: 選択したグループがプロファイルに含まれているユーザー グループの選択のスクリーンショット。]

### 確認方法を選択する

利用可能な方法は、プロファイルの目的に応じて異なります:

1. **すべて**、**オンボーディング**、または**回復**の場合は、**ID 検証プロバイダー**を選択します。 Microsoft Security ストアを使用してプロバイダーを構成して購入します。 状態が **Subscribed** と表示されたら、プロバイダーを選択します。
2. **[確認**] で、[**ID 検証プロバイダー**] または [**テナントが発行した資格情報**] を選択します。
3. [ **テナントが発行した資格情報**] を選択した場合は、テナントで構成されている資格情報を選択します。
4. **次へ** を選択します。

[Image: 検証目的プロファイルで使用できる 2 つの検証方法のスクリーンショット。]

[Image: [検証済み従業員] が選択されているテナント発行の資格情報メソッドのスクリーンショット。]

テナントが発行した資格情報は、オンボーディングや復旧では利用できません。 テナント発行の資格情報が必要な場合は、**プロファイルの詳細**に戻り、**検証**が選択されていることを確認してください。 両方の認証方法が必要な場合は、別々のプロフィールを作成してください。

### アカウントの検証を構成する

選択した検証方法からのクレームを、Microsoft Entra ID のユーザー プロパティと照合する方法を構成します。 カスタム認証拡張機能を使用して、ディレクトリの照合なしで、チェックを追加したり、すべての要求マッピングと検証を処理したりすることもできます。

1. [ **アカウントの検証の構成]** で、使用可能な要求を確認します。 表示されるクレームは、選択した検証方法によって異なります:

    | 検証方法 | マッピングに使用できるクレーム |
    | --- | --- |
    | **本人確認プロバイダー** | 選択したプロバイダーによって返されるクレーム。 |
    | **テナントが発行した資格情報** | 前の手順で選択した Verified ID 資格情報からクレームを取得します。 |
2. ディレクトリの一致については、検証する各資格情報クレームを、対応する Microsoft Entra ディレクトリ属性にマップします。 たとえば、プロバイダーベースのプロファイルでは、次のような名前のマッピングを表示できます。

    | 検証済み資格情報クレーム | Microsoft Entra のディレクトリ属性 |
    | --- | --- |
    | 名 | `givenName` |
    | 姓 | `surname` |

    テナント発行の資格情報の場合は、その資格情報に含まれるクレームを確認し、それらとの照合に使用する Microsoft Entra 属性を選択します。 使用可能な要求は、この例で示すプロバイダーベースの名前マッピングに限定されません。 ディレクトリ マッチングが不要な場合は、代わりに custom-extension-only オプション を使用してください。
3. [ **一致の信頼度**] で、組織のアカウント検証要件に基づいて、各マッピングの一致ルールを選択します。 **完全一致** には、同一の値が必要です。 **Contains** オプションを使用すると、名前のわずかな違いを許容できます。
4. 運用環境のデプロイの前に、照合データと非照合データを使用してルールを検証します。

このスクリーンショットは、プロバイダーベースの名前照合の例を示しています。 **厳密に一致** と **含む** は選択例であり、推奨される既定値ではありません。 選択した資格情報、ディレクトリ データ、および検証要件で動作するマッピングとルールを選択します。

[Image: 一致ルールの例とオプションの追加チェックを含む、名と姓のマッピングのスクリーンショット。]

ディレクトリ照合を使用する ID 検証プロファイルの場合は、体験を有効にする前に、マップされたユーザー プロパティが設定され、構成された一致規則を満たすことを確認します。 空白または不一致の値は、アカウントの検証を妨げる可能性があります。 カスタム認証拡張機能のみを使用する場合は、代わりに拡張機能の要件に照らしてユーザーの準備を検証します。

#### オプションのカスタム拡張機能を構成する

アカウントの回復では、現在、1 つのカスタム認証拡張機能がサポートされています。 同じ拡張機能を複数の ID 検証プロファイルにリンクできます。

カスタム認証拡張機能を使用して、検証済みのクレームを組織の記録と照合して有効性を確認します。 拡張機能は、ディレクトリの一致を補完したり、完全に置き換えたりすることができます。

1. **追加のチェックを有効にする**をオンにします。
2. 既存の **カスタム認証拡張機能** を選択します。 新しい拡張機能が必要な場合は、[ **新しい拡張機能の作成** ] を使用し、[ [アカウント回復要求の検証用にカスタム認証拡張機能を作成する\]](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-custom-authentication-extension-account-recovery) に従います。
3. 拡張機能に送信されたクレームを確認します。
4. 拡張機能がアカウント検証にどのように参加するかを選択します。

    - 要求が Microsoft Entra ディレクトリ属性と照合されることを望まない場合は、[**要求をマップして検証するためにカスタム認証拡張機能のみを使用する**] を選択します。 拡張機能は、代わりにすべてのクレームのマッピングと検証を処理します。
    - ディレクトリ クレームの照合を拡張機能の追加チェックと共に使用するには、チェック ボックスをオフのままにします。

ディレクトリ マッチングのみを使用していて、カスタム拡張機能が必要ない場合は、[**追加のチェックをオンにする**] はオフのままにします。 選択した検証方法を確認したら、[ **次へ**] を選択します。

[Image: カスタム拡張機能と拡張機能のみの検証オプションで有効になっている追加のチェックのスクリーンショット。]

### 条件付きアクセスの確認

サインイン時に **検証** プロファイルを有効にするには、条件付きアクセス ポリシーが必要です。 そのポリシーを構成するタイミングを選択します。

1. 次のオプションのいずれかを選択します。

    - **今のところスキップ** - プロファイルの作成を完了し、デプロイ前に必要なポリシーを個別に構成します。
    - **このプロファイルの作成後にポリシーをあらかじめ設定する** — プロファイルの作成後に条件付きアクセス ポリシー エディターを開きます。
2. [ **次へ]** を選択してプロファイルを確認します。

プロファイルを作成しても、条件付きアクセス ポリシーは自動的に作成されません。 ポリシーを事前入力する場合は、プロファイルの作成後に個別に確認して保存します。 **[今すぐスキップ]** を選択しても、サインイン時の検証のポリシー要件は削除されません。

[Image: プロファイルの作成後に条件付きアクセスの設定をスキップするか、ポリシーを事前入力するためのオプションのスクリーンショット。]

回復ポリシーに関する考慮事項については、「 [条件付きアクセスによるオンボードと回復の保護」を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification)参照してください。

### レビューと最終処理

プロファイルの作成を完了する前に、テナント全体への影響を確認してください：

Important

プロファイルを作成すると、すべてのユーザーの認証方法として Verified ID も有効になります。 **[完了]** を選択する前に、このテナント全体の変更を確認します。

1. **確認して完了**で、各セクションを確認します。

    | セクション​​ | 確認する内容 |
    | --- | --- |
    | **プロファイルの詳細** | 名前、説明、および目的。 |
    | **プロファイル モード** | デプロイ段階に応じて、評価版または運用版を選択します。 |
    | **ユーザー グループ** | 含まれるグループと除外されたグループ。 |
    | **検証方法** | 選択したプロバイダーまたはテナントが発行した資格情報。 |
    | **アカウント検証** | クレーム マッピングと一致の信頼度。 |
    | **カスタム認証拡張機能** | 選択した拡張機能と、ディレクトリの一致を補完するか置き換えるか。 |
2. セクションの設定を変更する必要がある場合は、セクションの横にある **編集** を選択し、レビューに戻ってください。
3. モードと対象ユーザーがデプロイ計画と一致することを確認します。 スクリーンショットの **運用** モードとグループは例であり、推奨される既定値ではありません。
4. **完了** を選択します。
5. **プロファイル**にそのプロファイルが表示されていることを確認します。
6. プロファイルを再度開き、保存した設定が選択内容と一致することを確認します。

[Image: 目的、モード、ユーザー グループ、検証プロバイダーを含むサンプル プロファイル レビューのスクリーンショット。]

[Image: 要求マッピング、一致の信頼度、選択したカスタム認証拡張機能を示すレビューの概要のスクリーンショット。]

### ID 検証プロファイルの管理

Note

ID 検証プロファイルの変更は、適用に 5 分から 10 分かかる場合があります。 変更を保存した後、変更が反映されるまでしばらく待ってから、影響を受ける体験をテストしてください。

[ **プロファイル** ] タブを使用して、既存のプロファイルを確認し、その構成を維持します。

1. **検証済み ID**&gt;**ID 検証プロファイル**&gt;**Profiles** に移動します。
2. 各プロファイルの目的、優先度、プロバイダー、モード、および状態を確認します。 **[プロファイルの検索]** または **[フィルターの追加]** を使用して、プロファイルを見つけます。
3. プロファイル名を選択して構成を開くか、必要なアクションを選択します。

    | アクション | Use |
    | --- | --- |
    | **プロファイルの作成** | 別の構成またはユーザー グループ用に別のプロファイルを作成します。 |
    | **優先度を設定する** | ユーザーが複数のプロファイルにアクセスできる場合の評価順序を変更します。 5 より前の 1 など、最初に評価される数値は小さい方です。 優先順位番号は一意です。プロファイルは優先度を共有できません。 |
    | **監査ログの表示** | プロファイル構成の変更を確認します。 |
    | **列の編集** | テーブルに表示する列を選択します。 |
    | **更新** | プロファイルの一覧を更新します。 |
    | コピー アクション | プロファイルを別のプロファイルの開始点として複製します。 |
    | 削除操作 | 不要になったプロファイルを削除します。 |

[Image: プロファイルの優先度、モード、状態、管理コマンド、およびコピーおよび削除アクションを含む [プロファイル] タブのスクリーンショット。]

### ユーザー プロファイルがアカウント回復の準備ができているかどうかを確認する

ディレクトリ一致を使用する回復プロファイルの場合は、プロファイルにマップされているユーザー プロパティを確認します。 次の手順は、名と姓のクレームをマップするプロファイルに適用されます。 その他のディレクトリ マッピングについては、代わりに対応するユーザー プロパティを確認してください。 プロファイルでカスタム認証拡張機能のみを使用する場合は、この名前フィールド チェックリストではなく、拡張機能の要件に照らして準備状況を検証します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**ユーザー**&gt;**すべてのユーザー** に移動し、回復プロファイルのスコープ内のユーザーを選択します。
3. **[プロパティの編集]** を選びます。
4. **名**と**姓**が入力されており、ユーザーの政府発行の身分証明書に記載された氏名と一致していることを確認します。 そのユーザーの回復を有効にする前に空白または不正確なプロパティを修正し、変更を保存します。
5. 最初のロールアウトに参加するユーザーに対して、この手順を繰り返します。

Important

名と姓によるディレクトリの一致判定では、表示名は使用されません。 **名**と**姓**を、プロファイルのアカウント検証規則に照らして確認します。 構成されたカスタム認証拡張機能は、追加の検証を行うことや、ディレクトリ照合に代わる役割を果たすことができます。

### プロファイルを評価から運用環境に移動する

評価でユーザーに対して検証が機能することが確認されたら、プロファイルを更新して完全なフローを有効にします。

1. **検証済み ID**&gt;**ID 検証プロファイル**&gt;**プロファイル**に移動し、プロファイルを開きます。
2. ユーザーグループ、検証方法、クレームの照合、カスタム拡張機能の構成を確認します。
3. モードを切り替える前に、選択したジャーニーが構成されていることを確認してください:

    - アカウント回復の場合は、テナントのアカウント回復ポリシーを有効にして、復旧後のアクションを選択します。
    - サインイン時に確認するには、必要な条件付きアクセス ポリシーを構成して保存します。
    - オンボーディングについては、プロファイルの作成とは別にオンボーディング構成を完了してください。
4. **プロファイル モード**を開き、**運用**を選択します。
5. 更新された構成を確認し、プロファイルを保存します。 **プロファイル**に戻り、**モード**に**運用環境**が表示されていることを確認します。
6. プロファイルの適用範囲を拡大する前に、少人数のユーザーグループを対象に、ユーザー体験のすべてのプロセスを検証します。

Caution

**運用環境**に切り替える前に、スコープ内のユーザーを確認します。 意図したユーザーのみが検証プロセスに参加できることを確認してください。

復旧プロファイルの場合、運用モードだけではテナントのアカウント回復ポリシーは有効になりません。 アカウント回復設定で、テナントの有効化、一時アクセス パス (TAP) 発行、および古い資格情報のクリーンアップを構成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-dnsbind"} -->
## ドメインを分散識別子 (DID) にリンクする - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind
- Summary: ドメインを分散識別子 (DID) にリンクする方法について説明します。

### 概要

この記事では、分散識別子 (DID) に使用しているドメイン名の所有権を確認するために必要な手順について説明します。

### 前提 条件

DID へのドメイン所有権を確認するには、次の手順を実行する必要があります。

- [\[概要\]](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant) と以降の[チュートリアル セット](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を完了します。

### ドメインの所有権を確認し、did-configuration.json ファイルを配布する

DID への所有権を確認するドメインは、[の概要セクション](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#set-up-verified-id)で定義されています。 ドメインは、管理下のドメインである必要があり、`https://www.contoso.com/`形式である必要があります。

1. **Microsoft Entra 管理センター**で、[**確認済み ID**] ページを選択します。
2. [概要] を選択し、このセクションで [ドメインの所有権を確認 ] を選択します。
3. ドメインの確認として **を選択し、** を実行してください。
4. `did-configuration.json` ファイルをコピーまたはダウンロードします。

    [Image: 既知の構成のダウンロードを示すスクリーンショット。]
5. 指定した場所で `did-configuration.json` ファイルをホストします。 たとえば、ドメイン `https://www.contoso.com`を指定した場合、ファイルは `https://www.contoso.com/.well-known/did-configuration.json`でホストされている必要があります。 URL には、`.well-known path` 名以外のパスを指定することはできません。
6. `did-configuration.json` URL で `.well-known/did-configuration.json` が一般公開されている場合は、**[確認状態の更新]**を選択して確認します。

    [Image: 確認済みの既知の構成を示すスクリーンショット。]
7. Microsoft Authenticator の発行または提示をテストして検証します。 Authenticator の安全でないアプリ に関する 警告の設定がオンになっていることを確認します。 この設定は既定でオンになっています。

### 検証が機能していることを確認するにはどうすればよいですか?

ポータルは、`did-configuration.json` がインターネット経由で到達可能であり、**[確認状態の更新]**を選択すると有効であることを確認します。 Authenticator は HTTP リダイレクトを受け入れない。 また、HTTPS を使用しない、TLS/SSL 証明書が正しくない、URL がパブリックでないなどのエラーを回避するために、ブラウザーでその URL を要求できることを確認することも検討する必要があります。 `did-configuration.json` ファイルをブラウザーまたは `curl`などのツールを使用して警告やエラーなしで匿名で要求できない場合、ポータルは **確認状態の更新** 手順も完了できません。

手記

検証状態の更新で問題が発生している場合は、Ubuntu OS を使用してコンピューターで `curl -Iv https://contoso.com/.well-known/did-configuration.json` を実行してトラブルシューティングを行うことができます。 Ubuntu を使用した Linux 用 Windows サブシステムも機能します。 curl が失敗した場合、検証状態の更新は機能しません。

### DID のドメイン所有権を確認する必要がある理由

DID は、既存のシステムに固定されていない識別子として開始されます。 DID は、ユーザーまたは組織がそれを所有して制御できるため便利です。 組織とやり取りするエンティティが DID が属する "誰" を知らない場合、DID はそれほど役に立ちません。

DID をドメインにリンクすると、任意のエンティティが DID とドメインの間の関係を暗号で検証できるようにすることで、最初の信頼の問題が解決されます。

### 検証済み ID は DID とドメインをどのようにリンクしますか?

検証済み ID は、[既知の DID 構成](https://identity.foundation/.well-known/resources/did-configuration/) 仕様に従ってリンクを作成します。 検証可能な資格情報サービスは、DID とドメインをリンクします。 このサービスには、DID で指定したドメイン情報が含まれており、既知の構成ファイルが生成されます。

1. 検証済み ID では、DID ドキュメント内にサービス エンドポイントを記述するために、組織のセットアップ時に指定したドメイン情報が使用されます。 DID とやり取りするすべての関係者は、DID が関連付けられているドメインを確認できます。

    ```json
    "service": [
      {
        "id": "#linkeddomains",
        "type": "LinkedDomains",
        "serviceEndpoint": {
          "origins": [
            "https://verifiedid.contoso.com/"
          ]
        }
      }
    ]
    ```
2. 検証済み ID の検証可能な資格情報サービスは、ドメインでホストする必要がある、準拠している既知の構成リソースを生成します。 構成ファイルには、ドメインの原点がある DID で署名された資格情報の種類 `DomainLinkageCredential` の自己発行された検証可能な資格情報が含まれています。 ルート ドメイン URL に格納されている構成ファイルの例を次に示します。

    ```json
    {
      "@context": "https://identity.foundation/.well-known/contexts/did-configuration-v0.0.jsonld",
      "linked_dids": [
        "jwt..."
      ]
    }
    ```

### ウォレットのユーザー エクスペリエンス

ユーザーが発行フローを通過したり、検証可能な資格情報を提示したりする場合は、組織とその DID に関する情報を知っている必要があります。 Authenticator は、DID ドキュメント内のドメインとの DID の関係を検証し、結果に応じて 2 つの異なるエクスペリエンスをユーザーに提供します。

### 検証済みドメイン

Authenticator に **検証済み** アイコンが表示される前に、いくつかの点が true である必要があります。

- 自己発行のオープン ID (SIOP) 要求に署名する DID には、リンクされたドメインのサービス エンドポイントが必要です。
- ルート ドメインはリダイレクトを使用せず、HTTPS を使用します。
- DID ドキュメントに記載されているドメインには、解決可能な既知のリソースがあります。
- 既知のリソースの検証可能な資格情報は、Authenticator がフローを開始するために使用した SIOP の署名に使用されたものと同じ DID で署名されます。

上記のすべてのポイントが true の場合は、Authenticator によって検証済みのページが表示され、検証されたドメインが含まれます。

[Image: 新しいアクセス許可要求を示すスクリーンショット。]

### 未確認ドメイン

上記のいずれかのポイントが true でない場合、Authenticator はドメインが未確認であることを示す全ページの警告を表示します。 ユーザーは、潜在的な危険なトランザクションの最中であることを警告され、慎重に進める必要があります。 次の理由から、このルートを選択した可能性があります。

- DID はドメインに固定されていません。
- 構成が正しく設定されませんでした。
- ユーザーが対話している DID は悪意があり、実際にはリンクされたドメインを所有していることを証明できません。

ユーザーが認識できるドメインに DID をリンクすることが非常に重要です。

[Image: [資格情報の追加] 画面の未確認ドメインの警告を示すスクリーンショット。]

### DID のリンク ドメインを更新するにはどうすればよいですか?

Web 信頼システムでは、リンクされたドメインの更新はサポートされていません。 オプトアウトして再度オンボードする必要があります。

### リンクされたドメインは開発者にとって簡単になりました

手記

DID 登録を成功させるには、DID ドキュメントを公開する必要があります。

開発者がリンクされたドメインに使用するドメインを取得する最も簡単な方法は、Azure Storage の静的 Web サイト機能を使用することです。 ドメイン名は、ホスト名の一部としてストレージ アカウント名が含まれている点を除いて制御できません。

リンクされたドメインに使用するドメインをすばやく設定するには:

1. ストレージ アカウントを作成します。 作成時に、StorageV2 (汎用 v2 アカウント) 選択し、ローカル冗長ストレージ (LRS) を します。
2. ストレージ アカウントに移動し、左端のメニュー 静的 Web サイト を選択し、静的 Web サイト有効にします。 **静的 Web サイト** メニュー項目が表示されない場合は、**V2** ストレージ アカウントを作成しませんでした。
3. 保存後に表示されるプライマリ エンドポイント名をコピーします。 この値はドメイン名です。 それは `https://<your-storageaccountname>.z6.web.core.windows.net/`のようなものに見えます.

`did-configuration.json` ファイルをアップロードするとき:

1. ストレージ アカウントに移動し、左端のメニュー **[コンテナー**] を選択します。 次に、**$web**という名前のコンテナーを選択します。
2. **アップロード** を選択し、フォルダー アイコンを選択してファイルを見つけます。
3. アップロードする前に、**[詳細**] セクションを開き、[**フォルダーへのアップロード] テキスト ボックスに .well-known** 指定します。
4. ファイルをアップロードします。

これで、`https://<your-storageaccountname>.z6.web.core.windows.net/.well-known/did-configuration.json`のような URL でファイルが一般公開されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-get-verified-id-my-account"} -->
## マイ アカウントからMicrosoft Entra Verified IDを取得する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-get-verified-id-my-account
- Summary: 既存の VerifiedEmployee 発行プロファイルまたは対象 ID 検証プロファイルを使用して、マイ アカウントからMicrosoft Entra Verified ID資格情報を取得します。

[マイ アカウント] を使用して、組織がユーザーに提供する Microsoft Entra Verified ID 資格情報を取得します。 この記事では、各発行パスを制御する構成と、Microsoft Authenticatorで資格情報を取得する方法について説明します。 開始する前に、「前提条件」のアカウントとMicrosoft Authenticator要件を確認してください。

マイ アカウントは、テナントによって発行された `VerifiedEmployee` 資格情報の既存の発行フローを保持します。 その他のテナント発行の資格情報の種類と ID 検証プロバイダーの Verified IDs の場合、ID 検証プロファイルの構成とユーザーのターゲット設定によって可用性が異なります。

サインインして資格情報の取得を選択すると、マイ アカウントのセルフサービス発行が開始されます。 これは、保護されたサインイン体験中のマイ アクセス アクセス パッケージ要求フローまたはインライン発行ではありません。

### Prerequisites

- [マイ アカウント](https://myaccount.microsoft.com)にサインインできるアカウント。
- `VerifiedEmployee` の場合は、組織の既存のマイ アカウント発行設定からアクセスします。
- その他のテナント発行の資格情報または本人確認プロバイダーの確認済み ID の場合は、セルフサービス発行を有効にし、お使いのアカウントをターゲットとする ID 確認プロファイル。
- 資格情報を受け取るには、Microsoft Authenticator を使用します。
- プロバイダーまたは組織の発行サイトへのアクセス (その資格情報が外部発行体験を使用する場合)。

管理者の設定には、Microsoft Entra Verified ID と、該当する発行者またはプロバイダーの構成設定を準備してください。 [テナントのセットアップ ガイド](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)では、既存の職場の資格情報の発行について説明します。 プロファイルベースの構成には [ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile) を使用します。

目的のシナリオの [ID 検証ライセンス要件](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification) を確認します。 基本の検証済み ID の発行と統合されたオンボーディングまたは回復のフローには、個別のエンタイトルメント要件があります。マイ アカウントで資格情報を取得しても、それらの統合されたフローの対象資格は確立されません。

### 資格情報をセルフサービス発行で利用可能にする

管理者の構成では、マイ アカウントが提供する資格情報を制御します。 `VerifiedEmployee` はテナント発行の資格情報ですが、その検出と発行では既存の My Account 構成が引き続き使用されます。 その他のテナント発行の資格情報の種類と本人確認プロバイダーの確認済み ID では、ID 確認プロファイルが使用されます。

プロファイル ベースのパスの場合、プロバイダー サブスクリプションまたは資格情報の構成だけでは不十分です。 プロファイルは、セルフサービス発行を有効にし、サインインしているユーザーをターゲットにする必要があります。

1. 提供する資格情報とその発行ルートを特定します。 次の表を使用して、対応する構成を選択します。
2. 該当する発行ルートを構成します。

    - `VerifiedEmployee`の場合は、[クイック Microsoft Entra Verified ID セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick#myaccount-available-now-to-simplify-issuance-of-workplace-credentials)の既存のマイ アカウント発行とグループ コントロールを使用します。 このパスは、ID 確認プロファイルのターゲットには移動しません。
    - テナントが発行した資格情報の種類が `VerifiedEmployee`ではない場合は、**テナントが発行した資格情報** の検証方法を使用して ID 検証プロファイルを構成します。 資格情報の種類を選択し、組織のポータルの発行 URL を構成します。
    - 本人確認プロバイダーの確認済み ID の場合は、**本人確認プロバイダー**の確認方法を使用して ID 確認プロファイルを構成します。 Microsoft Security Store を使用してプロバイダーを構成し、プロファイルで選択します。
3. プロファイル ベースのパスの両方で、プロファイルでセルフサービス発行を有効にし、対象範囲のユーザー グループを構成します。 共有プロファイルの設定については、[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile) を参照してください。 組織の発行先を確認してから、ユーザーに提供するようにします。
4. 対象となるアカウントと、構成されたスコープ外のアカウントを使用してテストします。 [マイ アカウント] タイルが表示されるかどうかだけでなく、提示された認証情報と到達先を確認します。

| 提供される資格情報 | マイ アカウントで使用する構成 | 発行エクスペリエンス |
| --- | --- | --- |
| 種類が `VerifiedEmployee` のテナント発行の認証情報。 | 既存のマイ アカウント発行設定とグループ コントロール。 | 既存の発行フローを続行し、Microsoft Authenticatorで QR コードをスキャンします。 |
| `VerifiedEmployee` 以外の種類のテナント発行クレデンシャル。 | **[テナント発行の資格情報]** を使用し、セルフサービス発行が有効になっており、発行 URL が設定され、ユーザーが範囲内に収まっている、ID 確認プロファイル。 | 組織の設定された発行ポータルに進み、資格情報を取得します。 |
| 本人確認プロバイダーの確認済み ID。 | **[本人確認プロバイダー]** を使用し、プロバイダーが構成済みで、セルフサービス発行が有効になっており、ユーザーが範囲に収まっている、ID 確認プロファイル。 | 新しいブラウザー タブでプロバイダーの発行体験を開き、プロバイダーが発行した検証済み ID をMicrosoft Authenticatorで受け取ります。 |

### [マイ アカウント] から資格情報を取得する

[マイ アカウント] には、あなたが利用できる資格情報が表示されます。 資格情報の選択は、別のシナリオでその資格情報が受け入れられることを保証するものではありません。

1. 組織がこの資格情報に使用しているアカウントで [\[マイ アカウント\]](https://myaccount.microsoft.com) にサインインします。
2. **[自分の確認済み ID を取得する]** を選択します。
3. 複数の資格情報が提供されている場合は、取得するように組織から求められた資格情報を選択します。 対象の資格情報が 1 つある場合は、その発行フローに直接進みます。
4. 該当する発行パスを完了します。

    - テナント発行の`VerifiedEmployee`資格情報の場合は、Microsoft Authenticator で表示された QR コードをスキャンし、既存の発行フローを完了してください。
    - テナントが発行した資格情報の種類が `VerifiedEmployee` ではない場合は、組織の発行ポータルの手順に従います。 宛先は ID 確認プロファイルから取得し、ポータルは発行を処理します。
    - ID 検証プロバイダーの検証済み ID の場合は、新しいブラウザー タブでプロバイダーの指示に従い、Microsoft Authenticatorで資格情報の受信フローを完了します。
5. 資格情報がMicrosoft Authenticatorで使用可能であることを確認します。 別の体験で資格情報が要求されたら、その体験で受け入れられる資格情報を提示してください。

Note

マイ アカウントを使用して検証済み ID を取得しても、別のサービスで ID 検証要求が完了しません。 サービスから確認済み ID の提示を求められた場合は、そのサービスの指示に従います。

### 検証済み ID の取得に関するトラブルシューティング

| 現象 | チェック |
| --- | --- |
| 想定されるプロバイダーの確認済み ID または `VerifiedEmployee` ではないテナント発行の資格情報が提供されていません。 | ID 検証プロファイルの資格情報またはプロバイダーの構成、セルフサービス発行設定、およびユーザー のターゲット設定を確認するように管理者に依頼します。 |
| `VerifiedEmployee`クレデンシャルは提供されません。 | ID 検証プロファイルのターゲット設定ではなく、既存のマイ アカウント発行設定とグループ コントロールを確認するように管理者に依頼します。 |
| 発行は開始されますが、プロバイダーが完了していません。 | プロバイダーの発行エクスペリエンスに関するヘルプについては、管理者にお問い合わせください。 |
| 組織のポータルでは、想定されたテナント発行の資格情報は発行されません。 | ポータルの所有者に問い合わせてください。ポータルは、その発行フローを制御します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-issuer-revoke"} -->
## 発行者として検証可能な資格情報を取り消す方法 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-issuer-revoke
- Summary: 発行済みの検証可能な資格情報を取り消す方法について説明します。

### 概要

検証可能な資格情報を操作するプロセスの一環として、資格情報を発行するだけでなく、失効させる必要がある場合もあります。 この記事では、検証可能な資格情報の仕様の `Status` プロパティ部分を確認します。 また、失効プロセス、資格情報を取り消す理由、データとプライバシーへの影響についても詳しく説明します。

### 検証可能な資格情報を取り消す理由

各顧客には、検証可能な資格情報を取り消す独自の理由があります。 一般的なシナリオを次に示します。

- **学生 ID**: 学生が、大学の現役の学生ではなくなった。
- **従業員 ID**: 従業員が、現職の従業員ではなくなった。
- **州の運転免許**: ドライバーが、もうその州に住んでいない。

### 失効はどのように機能しますか?

Microsoft Entra 確認済み ID では、[W3C StatusList2021](https://github.com/w3c/vc-status-list-2021/tree/343b8b59cddba4525e1ef355356ae760fc75904e) が実装されています。 Request Service API への提示が行われると、API によって失効状態が検査されます。 失効検査は ID ハブへの匿名 API 呼び出しで行われ、検証可能な資格情報がまだ有効であるか取り消されているかを確認しているユーザーのデータは含まれません。 `statusList2021` では、Microsoft Entra Verified ID は、インデックス付き要求のハッシュ値にフラグを設定して、失効状況を追跡し続けます。

#### 検証可能な資格情報のデータ

Microsoft が発行したすべての検証可能な資格情報には、`credentialStatus` という要求があります。 このデータは、この検証可能な資格情報の失効フラグがあるデータ ブロック内の場所にナビゲートするマップです。

```json
...
"credentialStatus": { 
    "id": "urn:uuid:00aa00aa-bb11-cc22-dd33-44ee44ee44ee?bit-index=31", 
    "type": "RevocationList2021Status", 
    "statusListIndex": 31, 
    "statusListCredential": "did:web:verifiedid.contoso.com?service=IdentityHub&queries=...data..." 
...
```

#### 発行者の ID ハブ API エンドポイント

発行元の分散化識別子ドキュメントでは、`service` セクションで ID ハブのエンドポイントを使用できます。

```json
"didDocument": {
    "id": "did:web:verifiedid.contoso.com",
    "@context": [
        "https://www.w3.org/ns/did/v1",
        {
            "@base": "did:web:verifiedid.contoso.com"
        }
     ],
     "service": [
         {
             "id": "#linkeddomains",
             "type": "LinkedDomains",
             "serviceEndpoint": {
             "origins": [
                "https://verifiedid.contoso.com/"
                ]
             }
         },
         {
             "id": "#hub",
             "type": "IdentityHub",
             "serviceEndpoint": {
                "instances": [
                   "https://verifiedid.hub.msidentity.com/v1.0/00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
                ],
                "origins": [ ]
             }
         }
    ],
```

### 取り消しおよび検証可能な資格情報を作成する

Microsoft Entra Verified ID には、検証可能な資格情報データは保存されません。 発行者は資格情報を検索可能にするために、1 つの要求にインデックスを付ける必要があります。 インデックスを付けることができる要求は 1 つだけであり、存在しない場合は資格情報を取り消すことができません。 インデックスに対して選択された要求はソルト化され、ハッシュ化されるため、元の値として格納されません。

注

ハッシュ化は一方向の暗号化操作であり、`preimage` と呼ばれる入力を変換し、固定長を持つ「ハッシュ」と呼ばれる出力を生成します。 現時点では、ハッシュ操作を計算によって元に戻すことはできません。

**例:** 次の例では、 `displayName` はインデックス要求です。 ユーザーのフル ネームを使用してのみ検索でき、それ以外は検索できません。

```json
{
  "attestations": {
    "idTokens": [
      {
        "clientId": "00001111-aaaa-2222-bbbb-3333cccc4444",
        "configuration": "https://didplayground.b2clogin.com/didplayground.onmicrosoft.com/B2C_1_sisu/v2.0/.well-known/openid-configuration",
        "redirectUri": "vcclient://openid",
        "scope": "openid profile email",
        "mapping": [
          {
            "outputClaim": "displayName",
            "required": true,
            "inputClaim": "$.name",
            "indexed": true
          },
          {
            "outputClaim": "firstName",
            "required": true,
            "inputClaim": "$.given_name",
            "indexed": false
          },
          {
            "outputClaim": "lastName",
            "required": true,
            "inputClaim": "$.family_name",
            "indexed": false
          }
        ],
        "required": false
      }
    ]
  },
  "validityInterval": 2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

重要

1 つのルール要求マッピングからは、1 つの要求にのみインデックスを付けることができます。 誤ってルール定義にインデックス付き要求がなく、後でこの監視を修正した場合、変更前に発行されたすべての検証可能な資格情報は、インデックスが存在しないときに発行されたため、検索できません。

### 検証可能な資格情報を失効させる方法

検証可能な資格情報でインデックス付き要求を使用して、発行済みの検証可能な資格情報を検索して取り消すことができます。

1. Azure **Key Vault** の**署名**キーアクセス許可を持つ管理者ユーザーとして**、Azure portal** の **[確認済み ID**] ウィンドウに移動します。
2. 検証可能な資格情報の種類を選択する。
3. 一番左のメニューで、**[資格情報の取り消し]**を選択します。

    [Image: 資格情報の失効を示すスクリーンショット。]
4. 失効させるユーザーのインデックス付き要求を検索します。 要求のインデックスを付けることは、資格情報を検索できるようにするための要件です。

    [Image: 取り消す資格情報を示すスクリーンショット。]

    重要

    検証済み ID には、インデックス付き要求のハッシュ バージョンのみが格納されます。 つまり、インデックス付き要求に格納されている値と完全に一致するもののみが機能します。 テキスト ボックスに情報を入力すると、同じアルゴリズムを使用してハッシュされます。 その後、このハッシュ値は、格納済みのハッシュされた要求との一致を検索するために使用されます。 一致するものが見つからない場合は、間違った情報を入力したか、要求のインデックスが作成されていない可能性があります。
5. 一致が見つかったら、取り消す資格情報の右側にある **[取り消し]** オプションを選びます。

    失効操作を実行する管理者ユーザーは、Key Vault に対する**署名**キー アクセス許可を持っている必要があります。そうしないと、"指定された資格情報では Key Vault リソースにアクセスできない" というエラー メッセージが表示されます。

    [Image: 失効後もユーザーに資格情報が残ることを知らせる警告を示すスクリーンショット。]
6. 取り消しが成功すると、状態が更新され、ページの上部に緑色のバナーが表示されます。

    [Image: 検証可能な資格情報が正常に取り消されたことを示すメッセージのスクリーンショット。]

要求サービス API は、`presentation_verified`[コールバック](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#callback-events)内で取り消された資格情報を `REVOKED` と明示します。 [取り消された資格情報](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#configurationvalidation-type)の提示を許可するようプレゼンテーション要求で指定されたかどうかに応じて、取り消された資格情報の提示は成功するか失敗します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-opt-out"} -->
## Microsoft Entra の検証済み ID をオプトアウトする - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-opt-out
- Summary: Microsoft Entra の検証済み ID をオプトアウトする方法について説明します。

### 概要

オプトアウトは、Microsoft Entra Verified ID 環境をリセットするプロセスです。

### いつオプトアウトする必要がありますか?

オプトアウトは一方向の操作です。 プロセスが完了すると、Microsoft Entra Verified ID 環境がリセットされます。 次のオプションをオプトアウトする必要がある場合があります。

- 新しいサービス機能を有効にします。
- サービス構成をリセットします。
- ION と Web 信頼システムを切り替えます。

### データはどうなりますか?

Microsoft Entra Verified ID サービスのオプトアウトが完了すると、次のアクションが発生します。

- Azure Key Vault の分散識別子 (DID) キーは論理的に [削除されます](https://learn.microsoft.com/ja-jp/azure/key-vault/general/soft-delete-overview)。
- 発行者オブジェクトがデータベースから削除されます。
- テナント識別子はデータベースから削除されます。
- 検証可能なすべての資格情報コントラクトがデータベースから削除されます。

オプトアウト アクションが実行された後は、DID を復旧したり、DID に対して操作を実行したりすることはできません。 この手順は一方向の操作であり、もう一度オンボードする必要があります。 オンボードを再度行うと、新しい環境が作成されます。

### 既存の検証可能な資格情報への影響

既に発行されているすべての検証可能な資格情報は引き続き存在します。 ION 信頼システムの場合、DID は ION を介して解決可能なままであるため、暗号化が無効になりません。 ただし、証明書利用者が状態 API を呼び出すと、常にエラー メッセージが表示されます。

### Microsoft Entra の検証済み ID をオプトアウトする

1. **Azure portal** から、検証可能な資格情報を検索します。
2. 左端のメニューで **[組織の設定] を** 選択します。
3. [組織の **リセット**] セクションで、[ **すべての資格情報を削除してサービスをリセット**] を選択します。

    [Image: 組織をリセットする [組織の設定] ページのセクションを示すスクリーンショット。]
4. 警告メッセージを読み、[ **削除] > [オプトアウト** ] を選択して続行します。

    [Image: 削除とオプトアウトを示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-register-didwebsite"} -->
## Web サイト ID を登録する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-register-didwebsite
- Summary: did:web の Web サイト ID を登録する方法について説明します。

### 概要

この記事では、did:web 用に分散 ID (DID) を登録する手順について説明します。

### 前提 条件

- 選択した信頼システムとして、**Web** を使用して検証可能な資格情報のオンボードを完了します。
- リンク ドメインのセットアップを完了します。 この手順を完了しないと、この登録手順を実行できません。

### 分散 ID を登録する必要がある理由

Web 信頼システムの場合は、資格情報を発行して確認できるように DID を登録する必要があります。 この情報を Web サイトで入手できるようにし、この登録を完了する必要があります。 それ以外の場合、公開キーは公開されません。

### 分散 ID はどのように登録しますか?

1. **Azure portal** の **[確認済み ID**] ページに移動します。
2. 左端のメニューで **[セットアップ] を**選択します。
3. 中央のメニューの **[分散化 ID の登録]** で **[更新]** を選択します。

    [Image: Web サイトの登録ページを示すスクリーンショット。]
4. ボックスに表示される DID ドキュメントをコピーまたはダウンロードします。

    [Image: did.jsonを示すスクリーンショット。]
5. DID ドキュメント JSON ファイルを Web サーバー上の `/.well-known/did.json` にアップロードします。
6. Web サーバーでファイルを使用できるようになったら、[ **登録状態の更新** ] を選択して、システムがファイルを要求できることを確認します。

### did.json ファイルの DID ドキュメントはいつ使用されますか?

DID ドキュメントには発行者の公開キーが含まれており、発行とプレゼンテーションの両方で使用されます。 たとえば、ウォレットとして機能する Microsoft Authenticator では、公開キーを使用して発行またはプレゼンテーション要求の署名を検証します。

### did.json ファイルを Web サーバーに再発行する必要があるのはいつですか?

リンク ドメインを変更する場合、または署名キーをローテーションする場合は、 `did.json` ファイル内の DID ドキュメントを再発行する必要があります。

### 登録が機能していることを確認するにはどうすればよいですか?

`did.json` をクリックすると、ポータルで  が到達可能で正しいことが確認されます。 また、HTTPS を使用しない、TLS/SSL 証明書が正しくない、URL がパブリックでないなどのエラーを回避するために、ブラウザーでその URL を要求できることを確認することも検討する必要があります。 `did.json` ファイルをブラウザーまたは `curl`などのツールを使用して、警告やエラーなしで匿名で要求できない場合、ポータルは **登録状態の更新** 手順を完了できません。

手記

登録状態の更新で問題が発生した場合は、Ubuntu OS を使用するマシンで `curl -Iv https://<your-domain>/.well-known/did.json` ( `https://verifiedid.contoso.com/.well-known/did.json` など) を実行してトラブルシューティングを行うことができます。 Ubuntu を使用した Linux 用 Windows サブシステムも機能します。 curl が失敗した場合、登録状態の更新は機能しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-rotate-keys"} -->
## 署名キーをローテーションする - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-rotate-keys
- Summary: Microsoft Entra の検証済み ID 署名キーをローテーションする方法について説明します。

### 概要

この記事では、Microsoft Entra の検証済み ID 署名キーをローテーションする手順について説明します。

### 署名キーをローテーションする

公開キーは、発行者によって生成された署名を検証する必要があるすべてのユーザーに対して、分散識別子 (DID) ドキュメントで使用できます。 `did:web`メソッドを使用する権限の場合、DID ドキュメントは`https://contoso.com/.well-known/did.json`で使用できます。ここで、contoso.com 例を示します。

更新されたバージョンが Web サーバーで公開されるまで、確認済み ID は新しいキーを使用して署名を開始しないでください。 Azure Content Delivery Network など、マルチリージョン デプロイを使用している場合、デプロイ プロセスで更新された `did.json` が設定されるまでに時間がかかる場合があります。

管理者がサービスを中断することなく署名キーのローテーションを実行できるように、ローテーションのプロセスは次の手順に従います。

1. [signingKeys/rotate](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#rotate-signing-key) API を呼び出して、Key Vault に新しい署名キーを作成します。 呼び出しのアクセス トークンは、キー コンテナー内のキーにアクセスできる管理者ユーザー用である必要があります。 このアクションにより、キー コンテナーに新しい **現在** のキーが設定されます。 前のキーは古いキーに移動されますが、有効にすることはできます。 応答は、属性`didDocumentStatus``outOfSync`値を持つ機関 JSON オブジェクトです。これは、Key Vault と一般に公開されている `did.json` ドキュメントの間に不一致があることを示します。

    [Image: Key Vault の新しいキーを示すスクリーンショット。]
2. 確認済み ID ポータルで [\[セットアップ\]](https://entra.microsoft.com/#view/Microsoft_AAD_DecentralizedIdentity/SetupBlade) に移動します。 [ **分散型 ID の登録] を** 選択し、更新された `did.json` ファイルをコピーまたはダウンロードします。 新しいキーと古いキーが含まれるようになりました。

    [Image: did.jsonを示すスクリーンショット。]
3. 以前にデプロイされたすべての Web サーバー上の `did.json` を置き換えます。 手動で編集した場合は、 `https://jsonformatter.org/`などのツールを使用して有効な JSON 構文が残っていることを確認します。 続行する前に、ブラウザーを使用してインターネットから新しい `did.json` ドキュメントを取得できることを確認します。
4. [synchronizeWithDidDocument](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#synchronize-with-did-document) API を呼び出して、新しい署名キーの使用を開始します。 この API 呼び出しでは、Key Vault とパブリック `did.json` ドキュメントが一致することを検証します。 一致する場合、検証済み ID 機関は Key Vault の新しいキーを使用して署名を開始します。 返された権限 JSON オブジェクト内の `didDocumentStatus` には、`published`の値があります。 値がまだ `outOfSync`場合、Key Vault と `did.json` ドキュメントの間に不一致があり、以前のキーは署名に引き続き使用されます。

### 検証済み ID でキーをローテーションする必要がありますか?

技術的には、独自の Key Vault インスタンスを使用している場合は、検証済み ID で署名キーをローテーションする必要はありません。 現在の署名キーの有効期限が切れない。 公開/秘密キー ソリューションと同様に、キーを定期的にローテーションすることをお勧めします。

### 署名キーをローテーションするとどうなりますか?

手順 1 から 4 を正常に実行すると、検証済み ID に新しい署名キーが設定され、その時点から署名されたすべての JSON Web トークンが新しいキーを使用して署名されます。 つまり、発行要求とプレゼンテーション要求と発行された資格情報は、新しいキーを使用して署名されます。

### 古いキーによって署名された資格情報はどうなりますか?

公開 `did.json` ドキュメントで公開キーが使用でき、Key Vault でキーが無効または削除されていない場合、現在のキーによって署名された検証済み ID 資格情報は引き続き機能します。

### 古い署名キーが使用できなくなった場合はどうなりますか?

発行された検証済み ID 資格情報の署名に使用されたキーが公開 `did.json` ドキュメントにない場合、検証者は署名として使用される公開キーを解決できないため、検証の試行は失敗します。 注意する必要があるシナリオは 2 つあります。

**まずは：** 検証済み ID には、内部で使用できるキーの制限は 10 個です。 これらは、1 つの現在のキーと 9 つの以前のキーで構成されます。 Key Vault に 12 個のキーが含まれている場合、検証済み ID は最初の 10 個のみを読み込んで使用します。 `did.json`ドキュメントを手動で編集して古いキーを追加することはできません。これは、検証済み ID が読み込む内容と`did.json`ドキュメントに保持されているものが一致しないためです。 この場合、[synchronizeWithDidDocument](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#synchronize-with-did-document) を呼び出そうとすると、`didDocumentStatus``outOfSync`が返されます。

たとえば、Key Vault に 12 個のキーがあり、検証済み ID がキーの一覧にキー 8 と 9 を読み込まないとします。 Key Vault でキー 8 と 9 を無効にしてから、 手順 2 から 4 を実行する必要があります。

**秒：** この例では、キーを 12 回ローテーションしても、検証済み ID は 2 つの最も古いキーを読み込まなくなります。 これら 2 つのキーを使用して発行された検証済み ID 資格情報は、もう検証できません。

注

古いキーが廃止される前に資格情報が更新または再発行されるように、キー ローテーション ポリシーは発行された検証済み ID 資格情報の有効期間と調整する必要があります。 機能しないソリューションの例として、有効期限が 12 か月先の検証済み ID 資格情報を発行すると同時に、毎月キーをローテーションするキー ローテーション ポリシーがあります。 このような解決策は、古いキーが使用できなくなったため、今年の最後の 2 か月間は問題になります。

### 検証済み ID API を呼び出す代わりに、Key Vault でキーを直接ローテーションすることはできますか?

Key Vault の管理ポータルでは、ローテーション機能を使用しないでください。 検証済み ID は、/signingKeys/rotate API を呼び出すときに、Key Vault でキーをローテーションするよりも多くのタスクを実行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart"} -->
## ID トークン ヒントの検証可能な資格情報を作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart
- Summary: この記事では、クイックスタートを使用して ID トークン ヒントのカスタムの検証可能な資格情報を作成する方法について説明します。

### 概要

[idTokenHint の構成証明](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)を使用する[ルール定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenhintattestation-type)では、証明書利用者アプリケーションが[発行要求ペイロード](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload)の要求値を渡す発行フローが生成されます。 信頼されるパーティアプリケーションは、リクエストで必要なクレーム値を渡す責任があります。 アプリケーションは、要求値を収集する方法を決定します。

### カスタム資格情報を作成する

**Azure portal** で [**資格情報の追加]** を選択すると、2 つのクイック スタートを起動するオプションが表示されます。 **[カスタム資格情報]** を選び、**[次へ]** を選びます。

[Image: カスタム資格情報を作成するための [資格情報の発行] クイックスタートのスクリーンショット。]

**[新しい資格情報の作成]** ページで、ルールと表示の定義用の JSON コードを入力します。 **[資格情報名]** ボックスで、資格情報に種類の名前を付けます。 **[作成]** を選び、資格情報を作成します。

[Image: [新しい資格情報の作成] ページのスクリーンショット。ルールと表示のファイル用の JSON サンプルが表示されています。]

### JSON 表示定義のサンプル

表示定義に想定される JSON は、表示コレクションの内部コンテンツです。 JSON はコレクションであるため、複数のロケールをサポートする場合は、コンマを区切りとして複数のエントリを追加します。

```json
{
    "locale": "en-US",
    "card": {
      "title": "Verified Credential Expert",
      "issuedBy": "Microsoft",
      "backgroundColor": "#000000",
      "textColor": "#ffffff",
      "logo": {
        "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
        "description": "Verified Credential Expert Logo"
      },
      "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
    },
    "consent": {
      "title": "Do you want to get your Verified Credential?",
      "instructions": "Sign in with your account to get your card."
    },
    "claims": [
      {
        "claim": "vc.credentialSubject.firstName",
        "label": "First name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.lastName",
        "label": "Last name",
        "type": "String"
      }
    ]
}
```

### JSON ルール定義のサンプル

ルール定義に想定される JSON は、構成証明属性で始まるルール属性の内部コンテンツです。

```json
{
      "attestations": {
        "idTokenHints": [
          {
            "mapping": [
              {
                "outputClaim": "firstName",
                "required": true,
                "inputClaim": "$.given_name",
                "indexed": false
              },
              {
                "outputClaim": "lastName",
                "required": true,
                "inputClaim": "$.family_name",
                "indexed": true
              }
            ],
            "required": false
          }
        ]
      },
      "validityInterval":  2592000,
      "vc": {
        "type": [
          "VerifiedCredentialExpert"
        ]
      }
}
```

### カスタム資格情報を発行して確認するようにサンプルを構成する

カスタム資格情報を使用して発行および確認するサンプル コードを構成するには、次のものが必要です。

- テナントの発行者の分散型識別子 (DID)。
- 資格情報の種類。
- 資格情報のマニフェスト URL。

カスタム資格情報のこの情報を見つける最も簡単な方法は、Azure portal で資格情報に移動することです。 **[Issue credential] (資格情報の発行)** を選びます。 そこで、Request Service API の JSON ペイロードを含むテキスト ボックスにアクセスできます。 プレースホルダーの値を環境の情報に置き換えます。 発行者の DID は機関の値です。

[Image: カスタム資格情報を発行するためのクイックスタートのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart-idtoken"} -->
## ID トークンの検証可能な資格情報を作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-idtoken
- Summary: クイックスタートを使用して ID トークンのカスタム資格情報を作成する方法について説明します

### 概要

[idTokens 構成証明](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)を使用する[ルール定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenattestation-type)では、Microsoft Authenticator で OpenID Connect (OIDC) ID プロバイダーへの対話型サインインを行う必要がある発行フローが生成されます。 ID プロバイダーが返す ID トークン内の要求を使用して、発行された検証可能な資格情報を設定できます。 ルール定義の要求マッピング セクションでは、使用する要求を指定します。

### idToken の構成証明の種類を使用してカスタム資格情報を作成する

**Azure portal** で [**資格情報の追加]** を選択すると、2 つのクイック スタートを起動するオプションが表示されます。 **[カスタム資格情報]** を選び、**[次へ]** を選びます。

[Image: カスタム資格情報を作成するための資格情報の発行クイックスタートのスクリーンショット。]

**[新しい資格情報の作成]** ページで、表示とルールの定義用の JSON コードを入力します。 **[資格情報名]** ボックスで、資格情報に種類の名前を付けます。 **[作成]** を選び、資格情報を作成します。

[Image: 表示とルールのファイル用の JSON サンプルが表示されている、[新しい資格情報の作成] ページのスクリーンショット。]

### JSON 表示定義のサンプル

構成証明の種類に関係なく、JSON 表示の定義はほとんど同じです。 検証可能な資格情報が持つ要求に従ってラベルを調整する必要があるだけです。 表示定義に想定される JSON は、表示コレクションの内部コンテンツです。 JSON はコレクションであるため、複数のロケールをサポートする場合は、区切り記号としてコンマで複数のエントリを追加します。

```json
{
    "locale": "en-US",
    "card": {
      "title": "Verified Credential Expert",
      "issuedBy": "Microsoft",
      "backgroundColor": "#000000",
      "textColor": "#ffffff",
      "logo": {
        "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
        "description": "Verified Credential Expert Logo"
      },
      "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
    },
    "consent": {
      "title": "Do you want to get your Verified Credential?",
      "instructions": "Sign in with your account to get your card."
    },
    "claims": [
      {
        "claim": "vc.credentialSubject.userName",
        "label": "User name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.displayName",
        "label": "Display name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.firstName",
        "label": "First name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.lastName",
        "label": "Last name",
        "type": "String"
      }
    ]
}
```

### JSON ルール定義のサンプル

JSON 構成証明の定義には、**idTokens** 名、[OIDC 構成の詳細](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenattestation-type) (clientId、構成、redirectUri、スコープ) と要求マッピング セクションが含まれている必要があります。 ルール定義に想定される JSON は、構成証明属性で始まるルール属性の内部コンテンツです。

次の例の要求マッピングでは、「ID プロバイダーからの ID トークンの要求」セクションで説明されているように、トークンを構成する必要があります。

```json
{
  "attestations": {
    "idTokens": [
      {
        "clientId": "00001111-aaaa-2222-bbbb-3333cccc4444",
        "configuration": "https://didplayground.b2clogin.com/didplayground.onmicrosoft.com/B2C_1_sisu/v2.0/.well-known/openid-configuration",
        "redirectUri": "vcclient://openid/",
        "scope": "openid profile email",
        "mapping": [
          {
            "outputClaim": "userName",
            "required": true,
            "inputClaim": "$.upn",
            "indexed": true
          },
          {
            "outputClaim": "displayName",
            "required": true,
            "inputClaim": "$.name",
            "indexed": false
          },
          {
            "outputClaim": "firstName",
            "required": true,
            "inputClaim": "$.given_name",
            "indexed": false
          },
          {
            "outputClaim": "lastName",
            "required": true,
            "inputClaim": "$.family_name",
            "indexed": false
          }
        ],
        "required": false
      }
    ]
  },
  "validityInterval": 2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

### アプリケーションの登録

clientId 属性は、OIDC ID プロバイダーに登録されているアプリケーションのアプリケーション ID です。 Microsoft Entra ID の場合は、次の手順に従ってアプリケーションを作成します。

1. **[Azure portal]** から、**[Microsoft Entra ID]** に移動します。
2. **[アプリの登録]** を選択して、**[新規登録]** を選択し、アプリに名前を付けます

    テナント内のアカウントのみがサインインできるようにする場合は、[ **このディレクトリ内のアカウントのみ** ] チェック ボックスをオンのままにします。
3. **[リダイレクト URI (省略可能)]** で、**[パブリック クライアント/ネイティブ (モバイル デスクトップ)]** を選択し、「**vcclient://openid/**」と入力します。

Microsoft Entra ID トークンに含まれるクレームを確認する場合は、次の手順を実行します。

1. 左側のウィンドウで、**[認証]**&gt;**[プラットフォームの追加]**&gt;**[Web]** を選択します。
2. **[リダイレクト URI]** に「**https://jwt.ms**」と入力し、**[ID トークン (暗黙的およびハイブリッド フローに使用)]** を選択します。
3. **[構成]** をクリックします。

ID トークンのテストが完了したら、**https://jwt.ms** を削除し、**の暗黙的フローとハイブリッドフロー**のサポートも削除することを検討してください。

**Microsoft Entra ID**の場合: アプリの登録をテストできます。また、**https://jwt.ms**へのリダイレクトのサポートを有効にした場合は、ブラウザーで次を実行して ID トークンを取得できます。

```http
https://login.microsoftonline.com/<your-tenantId>/oauth2/v2.0/authorize?client_id=<your-appId>&nonce=defaultNonce&redirect_uri=https%3A%2F%2Fjwt.ms&scope=openid%20profile&response_type=id_token&prompt=login
```

コードの &lt;your-tenantId&gt; をテナント ID に置き換えます。 追加の要求を取得するには、**スコープ**の一部として**プロファイル**が必要です。

**Azure Active Directory B2C の場合**: アプリ登録プロセスは同じですが、B2C では、**ユーザー フローの実行**機能を使用して B2C ポリシーをテストするためのサポートが Azure portal に組み込まれています。

Von Bedeutung

2025 年 5 月 1 日より、Azure Active Directory B2C (Azure AD B2C) は新規のお客様が購入できなくなります。 詳細については、FAQ の [「Azure AD B2C を引き続き購入できますか?」を](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) 参照してください。

### ID プロバイダーから提供された ID トークン内のクレーム

要求が検証可能な資格情報に正常に入力されるように、それらが返された ID プロバイダーに存在する必要があります。

要求が存在しない場合は、発行された検証可能な資格情報に値はありません。 ほとんどの OIDC アイデンティティ プロバイダーは、プロファイル内のクレームが null 値の場合、ID トークンでクレームを発行しません。 ID トークン定義に要求を含め、必ずユーザー プロファイルに要求の値を入力してください。

**Microsoft Entra ID の場合**: トークンに含めるクレームを構成するには、「[アプリに省略可能な要求を提供する](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)」を参照してください。 構成はアプリケーションごとに行われるので、この構成は、ルール定義のクライアント ID で指定されたアプリケーション ID を持つアプリに対するものである必要があります。

表示とルールの定義に一致させるには、アプリケーションの optionalClaims JSON を次の例のようにする必要があります。

```json
"optionalClaims": {
    "idToken": [
        {
            "name": "upn",
            "source": null,
            "essential": false,
            "additionalProperties": []
        },
        {
            "name": "family_name",
            "source": null,
            "essential": false,
            "additionalProperties": []
        },
        {
            "name": "given_name",
            "source": null,
            "essential": false,
            "additionalProperties": []
        },
        {
            "name": "preferred_username",
            "source": null,
            "essential": false,
            "additionalProperties": []
        }
    ],
    "accessToken": [],
    "saml2Token": []
},
```

**Azure Active Directory B2C の場合:** ID トークン内の他の要求の構成は、B2C ポリシーが*ユーザー フロー*または*カスタム ポリシー*であるかどうかによって異なります。 ユーザー フローの詳細については、「[Azure Active Directory B2C でのサインアップとサインイン フローの設定](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/add-sign-up-and-sign-in-policy?pivots=b2c-user-flow)」を参照してください。 カスタム ポリシーの詳細については、「[アプリにオプションの要求を提供する](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/configure-tokens?pivots=b2c-custom-policy#provide-optional-claims-to-your-app)」を参照してください。

他の ID プロバイダーについては、関連するドキュメントを参照してください。

### カスタム資格情報を発行して確認するようにサンプルを構成する

カスタム資格情報を発行および確認するサンプル コードを構成するには、次のものが必要です。

- あなたのテナントの発行者分散型識別子 (DID)
- 資格情報の種類
- 資格情報のマニフェスト URL

カスタム資格情報のこの情報を見つける最も簡単な方法は、Azure portal で資格情報に移動することです。 **資格情報を発行** を選択します。 その後、Request Service API の JSON ペイロードを含むテキスト ボックスにアクセスできます。 プレースホルダーの値を環境の情報に置き換えます。 発行者の DID は機関の値です。

[Image: カスタム資格情報を発行するためのクイックスタートのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart-multiple"} -->
## 複数の証明を使用して検証可能な資格情報を作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-multiple
- Summary: クイック スタートを使用して、複数の構成証明を含むカスタム資格情報を作成する方法について説明します。

### 概要

複数の構成証明の種類を使う[ルール定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)では、要求が複数のソースから取得される発行フローが作成されます。 たとえば、既存の資格情報を提示し、Microsoft Authenticator でクレームの値を手動で入力する必要がある場合があります。

このハウツーガイドでは、発行時にユーザーが Authenticator に入力する必要がある自己申告の主張を追加することで、「[ID トークン ヒントのアテステーション](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-idtoken)」の例を拡張します。 検証済み ID に対する発行要求には、`given_name` と `family_name` の要求値を含んだ ID トークンのヒントと、ユーザー自身が入力する要求 `displayName` のための自己発行型の構成証明が含まれます。

### 複数の認証形式を使用してカスタム資格情報を作成する

Azure portal で **[資格情報の追加]** を選ぶと、2 つのクイックスタートを起動するオプションが表示されます。 **[カスタム資格情報]** を選び、**[次へ]** を選びます。

[Image: カスタム資格情報を作成するための [資格情報の発行] クイックスタートのスクリーンショット。]

**[新しい資格情報の作成]** ページで、表示とルールの定義用の JSON コードを入力します。 **[資格情報名]** ボックスで、資格情報に種類の名前を付けます。 **[作成]** を選び、資格情報を作成します。

[Image: 表示とルールのファイル用の JSON サンプルが表示されている、[新しい資格情報の作成] ページのスクリーンショット。]

### JSON 表示定義のサンプル

JSON 表示定義には、**ID トークン ヒントの表示定義**と比較して、[displayName](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-idtoken#sample-json-display-definitions) という名前の追加の要求が 1 つあります。

```json
{
    "locale": "en-US",
    "card": {
      "title": "Verified Credential Expert",
      "issuedBy": "Microsoft",
      "backgroundColor": "#507090",
      "textColor": "#ffffff",
      "logo": {
        "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
        "description": "Verified Credential Expert Logo"
      },
      "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
    },
    "consent": {
      "title": "Do you want to get your Verified Credential?",
      "instructions": "Sign in with your account to get your card."
    },
    "claims": [
      {
        "claim": "vc.credentialSubject.displayName",
        "label": "Name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.firstName",
        "label": "First name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.lastName",
        "label": "Last name",
        "type": "String"
      }
    ]
}
```

### JSON ルール定義のサンプル

JSON ルール定義には、2 つの異なるソースから要求値を取得するよう Authenticator に指示する、2 つの異なる構成証明が含まれています。 要求サービス API への発行要求は、**given\_name** と **family\_name** の要求に対して値を提供し、**idTokenHints** のアテステーションを満たします。 発行の際、ユーザーは **displayName** のクレーム値を Authenticator に入力するよう求められます。

```json
{
  "attestations": {
    "idTokenHints": [
        {
        "mapping": [
            {
            "outputClaim": "firstName",
            "required": true,
            "inputClaim": "$.given_name",
            "indexed": false
            },
            {
            "outputClaim": "lastName",
            "required": true,
            "inputClaim": "$.family_name",
            "indexed": false
            }
        ],
        "required": false
        }
    ],
    "selfIssued": {
      "mapping": [
        {
          "outputClaim": "displayName",
          "required": true,
          "inputClaim": "displayName",
          "indexed": false
        }
      ],
      "required": false
    }
  },
  "validityInterval": 2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

### クレーム発行時の入力

ユーザーは発行中に、Authenticator から、指定した要求の値を入力するように求められます。 ユーザー入力は検証されません。

[Image: selfIssued のクレーム入力のスクリーンショット。]

### 発行された資格情報のクレーム

発行された資格情報には合計で 3 つの要求があります。ここで、 `First` と `Last name` は **ID トークン ヒント** の構成証明から取得され、 `Name` は **自己発行** の構成証明から取得されます。

[Image: 発行された資格情報のクレームのスクリーンショット。]

### カスタム資格情報を発行して確認するようにサンプルを構成する

カスタム資格情報を発行および確認するサンプル コードを構成するには、次のものが必要です。

- テナントの発行者の分散型識別子 (DID)。
- 資格情報の種類。
- 資格情報のマニフェスト URL。

カスタム資格情報のこの情報を見つける最も簡単な方法は、Azure portal で資格情報に移動することです。 **資格情報を発行** を選択します。 その後、要求サービス API の JSON ペイロードを含むテキスト ボックスにアクセスできます。プレースホルダーの値を環境の情報に置き換えます。 発行者の DID は機関の値です。

[Image: カスタム資格情報を発行するためのクイックスタートのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart-presentation"} -->
## 既存の検証可能な資格情報からの要求を提示して、検証可能な資格情報を発行する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-presentation
- Summary: クイック スタートを使用して、他の検証可能な資格情報構成証明からカスタム資格情報を作成する方法について説明します。

### 概要

[プレゼンテーションの構成証明](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)の種類を使用する[ルール定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#verifiablepresentationattestation-type)で生成される発行フローでは、発行中にウォレットで別の検証可能な資格情報を提示するようにユーザーに求め、提示された資格情報から新しい資格情報の発行の要求値が取得されるようにします。 この種類のフローの例として、VerifiedEmployee資格情報を提示して訪問者パスを取得することがあります。

### プレゼンテーションの構成証明の種類を使用してカスタム資格情報を作成する

**Azure portal** で [**資格情報の追加]** を選択すると、2 つのクイック スタートを起動するオプションが表示されます。 **[カスタム資格情報]** を選び、**[次へ]** を選びます。

[Image: カスタム資格情報を作成するための [資格情報の発行] クイックスタートのスクリーンショット。]

**[新しい資格情報の作成]** ページで、表示とルールの定義用の JSON コードを入力します。 **[資格情報名]** ボックスで、資格情報に名前を付けます。 この名前は、ポータルでの資格情報の内部名にすぎません。 資格情報の種類の名前は、ルール定義の `vc.type` プロパティ名で定義されます。 **[作成]** を選び、資格情報を作成します。

[Image: [新しい資格情報の作成] ページのスクリーンショット。表示とルールのファイル用の JSON サンプルが表示されています。]

### JSON 表示定義のサンプル

構成証明の種類に関係なく、JSON 表示の定義はほとんど同じです。 検証可能な資格情報が持つ要求に従ってラベルを調整する必要があるだけです。 表示定義に想定される JSON は、表示コレクションの内部コンテンツです。 JSON はコレクションであるため、複数のロケールをサポートする場合は、区切り記号としてコンマで複数のエントリを追加します。

```json
{
  "locale": "en-US",
  "card": {
    "backgroundColor": "#000000",
    "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials.",
    "issuedBy": "Microsoft",
    "textColor": "#ffffff",
    "title": "Verified Credential Expert",
    "logo": {
      "description": "Verified Credential Expert Logo",
      "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png"
    }
  },
  "consent": {
    "instructions": "Present your True Identity card to issue your VC",
    "title": "Do you want to get your Verified Credential?"
  },
  "claims": [
    {
      "claim": "vc.credentialSubject.firstName",
      "label": "First name",
      "type": "String"
    },
    {
      "claim": "vc.credentialSubject.lastName",
      "label": "Last name",
      "type": "String"
    }
  ]
}
```

### JSON ルール定義のサンプル

JSON 構成証明の定義には、**プレゼンテーション**名が含まれている必要があります。 マッピング セクションの **inputClaim** は、ユーザーが提示する資格情報でキャプチャする必要がある要求を定義します。 プレフィックス `$.vc.credentialSubject` が必要です。 **outputClaim** は、発行される資格情報内のクレーム名を定義します。

次のルール定義では、発行時にユーザーに **True Identity** 資格情報を提示するよう求めます。 この資格情報は、[パブリック デモ アプリケーション](https://woodgroveemployee.azurewebsites.net/)から取得されます。

```json
{
  "attestations": {
    "presentations": [
      {
        "mapping": [
          {
            "outputClaim": "firstName",
            "required": true,
            "inputClaim": "$.vc.credentialSubject.firstName",
            "indexed": false
          },
          {
            "outputClaim": "lastName",
            "required": true,
            "inputClaim": "$.vc.credentialSubject.lastName",
            "indexed": false
          }
        ],
        "required": false,
        "credentialType": "TrueIdentity",
        "contracts": [
          "https://verifiedid.did.msidentity.com/v1.0/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/verifiableCredentials/contracts/M2MzMmVkNDAtOGExMC00NjViLThiYTQtMGIxZTg2ODgyNjY4dHJ1ZSBpZGVudGl0eSBwcm9k/manifest"
        ]
      }
    ]
  },
  "validityInterval": 2592001,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

| **財産** | **タイプ** | **説明** |
| --- | --- | --- |
| `credentialType` | 文字列 | 発行中に要求されている資格情報の種類。 前の例では `TrueIdentity`。 |
| `contracts` | string (配列) | 要求された資格情報のマニフェスト URL の一覧。 前の例では、マニフェスト URL は `True Identity` のマニフェストです |
| `trustedIssuers` | string (配列) | 要求されている資格情報に対して許可されている発行者分散識別子 (DID) の一覧。 前の例では、DID は `True Identity` 発行者の DID です。 |

### 発行中の Authenticator エクスペリエンス

発行中に、Authenticator は、一致する資格情報を選択するようにユーザーに求めます。 ユーザーがウォレットに複数の一致する資格情報を持っている場合、ユーザーは、提示する資格情報を選択する必要があります。

[Image: プレゼンテーション要求入力のスクリーンショット。]

### カスタム資格情報を発行するようにサンプルを構成する

カスタム資格情報を発行および確認するサンプル コードを構成するには、次のものが必要です。

- テナントの発行者の分散型識別子 (DID)。
- 資格情報の種類。
- 資格情報のマニフェスト URL。

カスタム資格情報のこの情報を見つける最も簡単な方法は、Azure portal で資格情報に移動することです。 **[Issue credential] (資格情報の発行)** を選びます。 その後、要求サービス API の JSON ペイロードを含むテキスト ボックスにアクセスできます。プレースホルダーの値を環境の情報に置き換えます。 発行者の DID は機関の値です。

[Image: カスタム資格情報を発行するためのクイックスタートのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart-selfissued"} -->
## 自己主張された主張の検証可能な資格情報を作成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-selfissued
- Summary: クイックスタートを使用して、自己発行クレームのカスタム資格情報を作成する方法について説明します。

### 概要

[selfIssuedAttestation](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type) 型を使用する[ルール定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#selfissuedattestation-type)によって、発行フローが生成され、そこでユーザーは Microsoft Authenticator の要求の値を手動で入力する必要があります。

### selfIssuedAttestation 型を使用してカスタム資格情報を作成する

**Azure portal** で [**資格情報の追加]** を選択すると、2 つのクイック スタートを起動するオプションが表示されます。 **[カスタム資格情報]** を選び、**[次へ]** を選びます。

[Image: カスタム資格情報を作成するための [資格情報の発行] クイックスタートのスクリーンショット。]

**[新しい資格情報の作成]** ページで、表示とルールの定義用の JSON コードを入力します。 **[資格情報名]** ボックスで、資格情報に種類の名前を付けます。 **[作成]** を選び、資格情報を作成します。

[Image: 表示とルールのファイル用の JSON サンプルが表示されている、[新しい資格情報の作成] ページのスクリーンショット。]

### JSON 表示定義のサンプル

構成証明の種類に関係なく、JSON 表示の定義はほとんど同じです。 検証可能な資格情報が持つ要求に従ってラベルを調整する必要があるだけです。 表示定義に想定される JSON は、表示コレクションの内部コンテンツです。 JSON はコレクションであるため、複数のロケールをサポートする場合は、区切り記号としてコンマで複数のエントリを追加します。

```json
{
    "locale": "en-US",
    "card": {
      "title": "Verified Credential Expert",
      "issuedBy": "Microsoft",
      "backgroundColor": "#000000",
      "textColor": "#ffffff",
      "logo": {
        "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
        "description": "Verified Credential Expert Logo"
      },
      "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
    },
    "consent": {
      "title": "Do you want to get your Verified Credential?",
      "instructions": "Sign in with your account to get your card."
    },
    "claims": [
      {
        "claim": "vc.credentialSubject.displayName",
        "label": "Name",
        "type": "String"
      },
      {
        "claim": "vc.credentialSubject.companyName",
        "label": "Company",
        "type": "String"
      }
    ]
}
```

### JSON ルール定義のサンプル

JSON 構成証明の定義には、**selfIssued** 名と要求マッピング セクションが含まれている必要があります。 要求は自己発行されるため、**outputClaim** と **inputClaim** の値は同じです。 ルール定義に想定される JSON は、構成証明属性で始まるルール属性の内部コンテンツです。

```json
{
  "attestations": {
    "selfIssued": {
      "mapping": [
        {
          "outputClaim": "displayName",
          "required": true,
          "inputClaim": "displayName",
          "indexed": true
        },
        {
          "outputClaim": "companyName",
          "required": true,
          "inputClaim": "companyName",
          "indexed": false
        }
      ],
      "required": false
    }
  },
  "validityInterval": 2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

### クレーム発行時の入力

発行中、Authenticator から、指定した要求の値を入力するように求められます。 ユーザー入力は検証されません。

[Image: selfIssued のクレーム入力のスクリーンショット。]

### カスタム資格情報を発行して確認するようにサンプルを構成する

カスタム資格情報を発行および確認するサンプル コードを構成するには、次のものが必要です。

- テナントの発行者の分散型識別子 (DID)。
- 資格情報の種類。
- 資格情報のマニフェスト URL。

カスタム資格情報のこの情報を見つける最も簡単な方法は、Azure portal で資格情報に移動することです。 **資格情報を発行** を選択します。 その後、要求サービス API の JSON ペイロードを含むテキスト ボックスにアクセスできます。プレースホルダーの値を環境の情報に置き換えます。 発行者の DID は機関の値です。

[Image: カスタム資格情報を発行するためのクイックスタートのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-to-use-quickstart-verifiedemployee"} -->
## チュートリアル - ディレクトリ ベースの要求に対して Microsoft Entra の検証済み ID 資格情報を発行する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-verifiedemployee
- Summary: このチュートリアルでは、サンプル アプリを使用して、ディレクトリ ベースの要求で検証可能な資格情報を発行する方法について説明します。

### 概要

Microsoft Entra ID 環境のアカウントを持つ従業員は、ユーザー プロファイルから取得した要求を使用して作成された、VerifiedEmployee 型の検証可能な資格情報を持つことができます。 このチュートリアルでは、Microsoft Entra ID でユーザーのプロファイルから取得した要求を含む資格情報を作成します。

VerifiedEmployee 資格情報は、[クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)または[詳細設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を使用して作成できます。 クイック セットアップを使用する場合、VerifiedEmployeeクレデンシャルがワークフォース テナントに自動的に作成されます。 詳細設定を使用する場合は、このガイドで説明されているように、VerifiedEmployee 資格情報を手動で作成する必要があります。

VerifiedEmployee 資格情報の発行が、[MyAccount](https://myaccount.microsoft.com) でサポートされるようになりました。 検証済み ID で有効にする手順については、 [クイック セットアップ ガイド](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick#myaccount-available-now-to-simplify-issuance-of-workplace-credentials)を参照してください。 VerifiedEmployee 資格情報を発行するようにサンプルを構成する必要があるのは、独自のアプリで発行を処理する場合のみです。

この記事では、次のことについて説明します。

- ディレクトリにユーザーを作成します。
- Microsoft Authenticator のユーザーを設定します。
- 検証済みの従業員資格情報を作成します。
- サンプルを構成して、VerifiedEmployee 資格情報の発行と確認を行います。

### 前提条件

- [Microsoft Entra 確認済み ID 資格情報のテナントを設定します](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)。
- 検証可能な資格情報の[発行](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)と[検証](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-verifier)のチュートリアルを完了します。
- テスト ユーザー アカウントとして使用できる Microsoft Authenticator を備えた携帯電話。

### テスト ユーザー アカウントを構成する

1. テストで使用する[新しいユーザーを作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users#create-a-new-user)します。
2. 新しいユーザーでログインしてください。 ユーザー名は meganb@yourtenant.onmicrosoft.com のようになります。 パスワードを変更する必要があります。

#### Microsoft Authenticator のテスト ユーザーを設定する

テスト ユーザーは、アカウント用に Microsoft Authenticator を設定する必要があります。 テスト ユーザー アカウントで Authenticator を有効にするには、次の手順に従います。

1. モバイル テスト デバイスで、Microsoft Authenticator を開き、下部にある [Authenticator] タブに移動し、**+** サインをタップして**アカウントを追加**します。 [ **職場または学校アカウント**] を選択します。
2. プロンプトで **[サインイン]** を選択します。 [QR コードのスキャン] を選択しないでください。
3. Microsoft Entra テナントでテスト ユーザーの資格情報を使用してサインインします。
4. Authenticator は、モバイル デバイスのブラウザーで https://aka.ms/mfasetup を起動します。 テスト ユーザーの資格情報を使用してもう一度サインインする必要があります。
5. **[アプリでアカウントを設定する]** で、**[このリンクをクリックしてアカウントとアプリをペアリングする]** を選択します。 Microsoft Authenticator アプリが開き、テスト ユーザーが追加されたアカウントとして表示されます。

サインインを求めずに https://aka.ms/mfasetup が起動した場合は、このデバイス上の別のユーザーに対して Microsoft Authenticator が既に設定されていることを意味します。 ユーザーに対して既に構成されている場合、Authenticator によって自動的にサインインが行われます。 ブラウザーをサインアウトし、もう一度認証システムを設定します。 ページを拡大すると、右上隅に [サインアウト] **ボタン** 表示されます。

### 検証済み従業員の資格情報を作成する

ポータルで [+ 資格情報の追加] を選択すると、2 つのクイック スタートを起動するオプションが表示されます。 **[検証済みの従業員]** を選択し、[次へ] を選択します。

[Image: クイックスタートのスタート画面のスクリーンショット。]

次の画面では、ロゴ URL、テキスト、背景色など、表示定義の一部を入力します。 資格情報はディレクトリ ベースのクレームを含むマネージド資格情報であるため、規則の定義は事前に定義されており、変更できません。 ルール定義の詳細を入力する必要はありません。 資格情報の種類は **VerifiedEmployee** であり、ユーザーのプロファイルからの要求はプリセットされています。 [作成] を選択して、クレデンシャルを作成します。

[Image: 作成された資格情報、検証済みの従業員、カードのスタイル設定セクションのスクリーンショット。]

### 検証済み従業員資格情報の要求スキーマ

検証済み従業員資格情報のすべての要求は、発行元テナントの Microsoft Entra ID の[ユーザーのプロファイル](https://learn.microsoft.com/ja-jp/graph/api/resources/user)の属性から取得されます。 クレームのセットを変更することはできません。 写真を除くすべての要求は、Microsoft Graph クエリ [https://graph.microsoft.com/v1.0/me](https://learn.microsoft.com/ja-jp/graph/api/user-get) から取得されます。 写真の要求は、Microsoft Graph クエリ [https://graph.microsoft.com/v1.0/me/photo/$value](https://learn.microsoft.com/ja-jp/graph/api/profilephoto-get) から返された値から取得されます。

| 要求 | ディレクトリの属性 | 値 |
| --- | --- | --- |
| `revocationId` | `userPrincipalName` | ユーザーの UPN は、`revocationId` という名前の要求として追加され、インデックスが付けられます。 |
| `displayName` | `displayName` | ユーザーの表示名 |
| `givenName` | `givenName` | ユーザーの名 |
| `surname` | `surname` | ユーザーの姓 |
| `jobTitle` | `jobTitle` | ユーザーの役職。 この属性は、ユーザーのプロファイルに既定で値を持ちません。 ユーザーのプロファイルに値が指定されていない場合、発行された VC に `jobTitle` 要求はありません。 |
| `preferredLanguage` | `preferredLanguage` | [ISO 639-1](https://en.wikipedia.org/wiki/ISO_639-1) に従い、`en-us` のような値を含める必要があります。 既定値は指定されません。 値がない場合、発行された VC には要求は含まれません。 |
| `mail` | `mail` | ユーザーの電子メール アドレス。 `mail` 値が UPN と同じではありません。 また、既定では値を持たない属性でもあります。 |
| `photo` | `photo` | ユーザーのアップロードされた写真。 画像の種類は JPEG でなければならず、最大サイズは 2 MB です。 写真要求を検証ツールに提示する場合、写真の要求は UrlEncode(Base64Encode(photo)) 形式になります。 写真を使用するには、検証ツール アプリケーションで Base64Decode(UrlDecode(photo)) を使用する必要があります。 |

Microsoft Entra ユーザー プロファイルの完全な[プロパティのリファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/user)を参照してください。

重要

ユーザーの Microsoft Entra プロファイルで属性値が変更された場合、VC は自動的には再発行されません。 手動で再発行する必要があります。 発行は、サンプルを使用する場合の発行プロセスと同じになります。

### 「VerifiedEmployee」クレデンシャルを発行および検証するようにサンプルを構成する

ディレクトリ ベースの要求の検証可能な資格情報は、作成した他の資格情報と同様に発行および検証できます。 必要なのは、テナントの発行者 DID、資格情報の種類、資格情報のマニフェスト URL です。 管理された資格情報のこれらの値を見つける最も簡単な方法として、ポータルで資格情報を表示し、**資格情報を発行** を選択すると、**カスタム発行**という名前のヘッダーが表示されます。 次の手順では、要求サービス API のスケルトン JSON ペイロードを含むテキスト ボックスが表示されます。

[Image: カスタムの発行要求セクションのスクリーンショット。]

この画面には、サンプル デプロイの構成ファイルにコピーして貼り付けることができる値があります。 発行者の DID は機関の値です。

- **authority**：発行者の DID
- **type** - 資格情報の種類は、検証済みの従業員の資格情報を確認するときに常に `VerifiedEmployee` です
- **manifest** - 資格情報マニフェスト URL

構成ファイルは、使用中のサンプルによって異なります。

- **Dotnet** - [appsettings.json](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet/blob/main/1-asp-net-core-api-idtokenhint/appsettings.json)
- **Node** - [config.json](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node/blob/main/1-node-api-idtokenhint/config.json)
- **python** - [config.json](https://github.com/Azure-Samples/active-directory-verifiable-credentials-python/blob/main/1-python-api-idtokenhint/config.json)
- **Java** - 値は [run.cmd](https://github.com/Azure-Samples/active-directory-verifiable-credentials-java/blob/main/1-java-api-idtokenhint/run.cmd) および [run.sh](https://github.com/Azure-Samples/active-directory-verifiable-credentials-java/blob/main/1-java-api-idtokenhint/run.sh) で、または docker を使用する場合は docker-run.cmd/docker-run.sh で環境変数として設定されます。

### 注釈

注意

このスキーマは固定されており、スキーマに要求を追加または削除することはサポートされていません。 ディレクトリ ベースの要求の構成証明フローも修正されており、ID トークン ヒント構成証明フローなどのカスタム資格情報になるように変更することはサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/how-use-vcnetwork"} -->
## Microsoft Entra 確認済み ID ネットワークを使用する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/how-use-vcnetwork
- Summary: この記事では、Microsoft Entra 確認済み ID ネットワークを使用して資格情報を確認する方法について説明します。

### 概要

Microsoft Entra 確認済み ID ネットワークは、発行者の分散型識別子 (DID) と資格情報の種類の検出を効率化することで、資格情報の検証を簡素化します。 この記事では、ネットワークを使用するために必要な手順を確認します。

### [前提条件]

Microsoft Entra 確認済み ID ネットワークを使用するには、次のことを行う必要があります。

- 「 [はじめに](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant) 」とそれに続く [チュートリアルセット](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を完了します。

### Microsoft Entra 確認済み ID ネットワークとは何ですか?

このシナリオでは、Proseware は検証ツールです。 Woodgrove が発行者です。 検証者は、Woodgrove の発行者 DID と、Woodgrove の従業員を表す検証可能な資格情報の種類を知る必要があります。その後、Woodgrove の従業員の検証済み資格情報のプレゼンテーション要求を作成できます。 必要な情報は、企業間のある種の手動交換から得られるかもしれませんが、このアプローチは手動かつ複雑です。

Microsoft Entra 確認済み ID ネットワークを使用すると、このプロセスが容易になります。 Woodgrove は発行者として、資格情報の種類を Microsoft Entra 確認済み ID ネットワークに公開できます。 Proseware は、検証者として、Microsoft Entra 確認済み ID ネットワークで公開されている資格情報の種類とスキーマを検索できます。 この情報を使用して、Woodgrove は [プレゼンテーション要求](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#presentation-request-payload) を作成し、Request Service API を簡単に呼び出すことができます。

[Image: Microsoft DID の実装の概要を示す図。]

### Microsoft Entra 確認済み ID ネットワークの使用方法を教えてください。

1. **Azure portal** の **Microsoft Entra Verified ID** のスタート ページには、**検証要求**という名前のクイック スタートがあります。 **[スタート]** を選択すると、検証可能な資格情報ネットワークを参照できるページが表示されます。

    [Image: 確認済み ID ネットワークのクイックスタートを示すスクリーンショット。]
2. [ **最初の発行者を選択**] を選択すると、画面の右側にパネルが開き、リンクされたドメインで発行者を検索できます。 Woodgrove から何かを探している場合は、検索テキスト ボックスに **「woodgrove** 」と入力します。 リストで発行者を選択すると、使用可能な資格情報の種類が **[手順 2**] というラベルの下部に表示されます。 使用するタイプを選択し、[ **追加** ] を選択して最初の画面に戻ります。 想定されるリンク ドメインがリストにない場合は、リンク ドメインがまだ確認されていないことを意味します。 資格情報の一覧が空の場合は、発行者がリンクされたドメインを検証したが、資格情報の種類をまだ公開していないことを意味します。

    [Image: 確認済みIDネットワーク検索と選択を示すスクリーンショット。]
3. 最初の画面では、Woodgrove が発行者リストに表示されます。 次の手順では、[ **レビュー]** を選択します。

    [Image: 発行者の確認済み ID ネットワーク リストを示すスクリーンショット。]
4. **[レビュー**] 画面には、Request Service API のスケルトン プレゼンテーション要求 JSON ペイロードが表示されます。 重要な情報は、 `acceptedIssuers` コレクション内の DID と `type` 値です。 この情報は、プレゼンテーション要求を作成するために必要です。 この要求は、信頼できる組織によって発行された特定の種類の資格情報をユーザーに求めます。

    [Image: 確認済み ID ネットワーク発行者の詳細を示すスクリーンショット。]

### リンクされたドメインを検索可能にするにはどうすればよいですか?

確認済みのリンクドメインは検索可能です。 未確認のドメインは検索できません。

### 資格情報の種類をリストに表示するにはどうすればよいですか?

作成された各資格情報タイプには、リストに表示されるようにする `availableInVcDirectory` という名前の属性があります。 この属性を更新して、資格情報の種類を表示するかどうかを指定できます。 詳細については、「 [Admin API リファレンス](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#contract-type)」を参照してください。

### 資格情報の種類が表示されると、何が公開されますか?

資格情報の種類を Microsoft Entra 確認済み ID ネットワークで使用できるようにすると、 **発行元の DID**、資格情報 **の種類**、およびその **スキーマ** のみが公開されます。 この情報は、分散型IDがどのように機能するかにより、可視化される前にすでに公開されていました。 資格情報の種類を表示すると、Microsoft Entra 確認済み ID ネットワークで検索できるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/idv-partners"} -->
## Microsoft Entra Verified ID - IDV パートナー ギャラリー - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners
- Summary: Microsoft Entra Verified ID の本人確認パートナーと、リモート オンボード、セキュア アクセス、アカウント回復のための統合の詳細を確認します。

### 概要

ID 検証 (IDV) パートナー ネットワークは、シームレスなエンド ユーザー エクスペリエンスの構築に役立つ Microsoft Entra Verified ID 機能を拡張します。 検証済み ID を使用すると、IDV パートナーと統合して、リモート オンボード、リソースへのセキュリティで保護されたアクセス、アカウントの回復を実現できます。 これらのシナリオでは、ID 検証と証明サービスを通じて Government ID チェックが使用されます。

### IDV の統合

検証済み ID では、次の 2 種類の IDV 統合がサポートされます。

- **ストアベースの統合**: Security Storeを通じて購入、購読、取引ができる、クリックするだけで簡単に構成できるオファーです。 この統合機能は、[Microsoft Entra ID のアカウント復旧](https://aka.ms/entraaccountrecovery)、[Microsoft Entra ID ガバナンス アクセス パッケージ](https://aka.ms/elmvc)、[ID 検証を必須とする付与制御](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification)を使用する条件付きアクセスポリシー、[ライフサイクル ワークフロー (プレビュー) による ID 検証オンボーディング](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification)などの、製品内の機能と連携します。 共有プロファイルの構成については、「 [ID 検証プロファイルの作成」を](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)参照してください。 このパターンでは、カスタム請求契約は必要ありません。 顧客は、IDV パートナーとの Government ID チェック用の製品内機能ページMicrosoft Entraからパートナー オファーを選択できます。
- **Verified ID API ベースの統合**: Microsoft Entra Verified ID は、顧客やパートナーが IDV パートナーの ID 検証と証明サービスと統合するために利用できる REST API を提供しています。 このパターンでは、顧客は IDV パートナーと直接課金契約を設定し、統合に REST API を使用する必要があります。 統合ガイダンス ページでは、発行者と検証者の統合に関するステップ バイ ステップのプロセスとフローについて説明します。

### Partners

次の表は、検証済み ID IDV パートナーの一覧を示しています。 IDV パートナーがこのギャラリーに表示される場合は、 [自己提出フォーム](https://aka.ms/VIDCertifiedPartnerForm)を使用してソリューションの詳細を送信します。

#### Security Store 統合パートナー

| Partner | パートナー オファー | 確認されたアイデンティティのマニフェスト URI | Description |
| --- | --- | --- | --- |
| 1Kosmos | [1Kosmos オファー](https://aka.ms/1kosmos) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/8108e610-606c-4dc3-ae95-d3ad8be3b24c/verifiableCredentials/contracts/1197e066-a9a2-2dc5-f245-4c31d1f4b456/manifest) | 1Kosmos と Microsoft Entra Verified ID が統合され、エコシステム全体の安全でパスワードなしのアクセスを可能にする、信頼されたプライバシーを保持する ID 検証が提供されます。 |
| AU10TIX | [AU10TIX オファー](https://securitystore.microsoft.com/solutions/au10tix1662380672540.au10tixverifiedid) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/7e3c5dae-db64-4f71-8eed-e9608f62da12/verifiableCredentials/contracts/370f04a8-c259-5ef7-b61a-a4302ddb2a78/manifest) | AU10TIXにより、検証可能性が向上し、企業、従業員、請負業者、ベンダー、顧客のプライバシーが保護されます。 |
| CLEAR | [CLEAR オファー](https://aka.ms/clear1) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/ff8690d2-858e-4cc1-927e-a9d79dfe86df/verifiableCredentials/contracts/cbbfeb49-aae3-faab-7f8d-13ac0c2d23a4/manifest) | CLEAR はMicrosoftと共同作業を行い、検証資格情報を使用して、より安全なデジタル エクスペリエンスを作成します。 |
| 任せる | [Entrust オファー](https://securitystore.microsoft.com/solutions/entrustdatacard.entrust_identity_verification_prod) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/a65f79f0-2b45-4e21-a1a7-dec2970ea505/verifiableCredentials/contracts/949ee04c-1b98-879d-2b82-c7341483d0df/manifest) | Entrust は、高保証の ID 検証を Microsoft Entra Verified ID にネイティブ統合されたディープフェイク対策と不正対策と組み合わせることで、従業員アクセスのシナリオ向けに、組織がユーザー ID への信頼を回復できるよう支援します。 |
| IDEMIA | [IDEMIA オファー](https://securitystore.microsoft.com/solutions/idemia.idverification-global-payasugo) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/927eef35-435d-482f-be37-477c1a5164d4/verifiableCredentials/contracts/e5d08171-4b52-63ae-a586-d8490f7d1d3d/manifest) | IDEMIA と Microsoft Entra Verified ID の統合により、"Verify once, use everywhere" 機能が有効になります。 |
| ペルソナ | [ペルソナ オファー](https://securitystore.microsoft.com/solutions/persona-identities.persona_idv) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/3e1fc3e8-c84b-4707-a9d4-837757230e08/verifiableCredentials/contracts/f54e2725-c456-b69a-2f3f-f2045e2737be/manifest) | Persona は Microsoft と連携し、プライバシーを保護する資格情報の発行と検証を行っているため、ユーザーはオンボーディングの初日から、アクセスや復旧に至るまで、自身の ID を安全に再利用できます。 |
| TrueCredential (LexisNexis) | [TrueCredential オファー](https://securitystore.microsoft.com/solutions/whoiamai1647469237981.truecredential) | [VerifiedIdentity](https://verifiedid.did.msidentity.com/v1.0/tenants/1dd3b364-3147-4083-96ac-e66b1e1f7b5f/verifiableCredentials/contracts/ac0bf718-61fe-2d72-f7ef-3131699bc9ed/manifest) | TrueCredential は、LexisNexis Risk Solutions を利用したセキュリティで保護された ID 検証ソリューションであり、Microsoft Entra Verified ID を利用して、信頼された分散資格情報を提供します。 |

#### 検証済み ID API ベースの統合パートナー

| Partner | パートナー オファー | Description |
| --- | --- | --- |
| authID | [authID のドキュメント](https://developer.authid.ai/docs/proof-and-entra-verified-id) | authID は、Microsoft Entra Verified IDと統合して、プライバシーを維持する生体認証と高い ID 保証を提供して、すべての操作で実際のユーザーを検証し、企業全体で安全なオンボーディングと不正アクセスを可能にします。 |
| 1Kosmos | [1Kosmos デプロイ ガイド](https://docs.1kosmos.com/productdocs/docs/verifiable-credentials/1Kosmos-entra-verified-id/) | 1Kosmos と Microsoft Entra Verified ID が統合され、エコシステム全体の安全でパスワードなしのアクセスを可能にする、信頼されたプライバシーを保持する ID 検証が提供されます。 |
| AU10TIX | [AU10TIXドキュメント](https://info.au10tix.com/hubfs/PDFs/AU10TIX-Verified-ID-Deployment-Guide.pdf) | AU10TIXにより、検証可能性が向上し、企業、従業員、請負業者、ベンダー、顧客のプライバシーが保護されます。 |
| CLEAR | [CLEAR ドキュメント](https://ir.clearme.com/news-events/press-releases/detail/25/clear-collaborates-with-microsoft-to-create-more-secure) | CLEAR はMicrosoftと共同作業を行い、検証資格情報を使用して、より安全なデジタル エクスペリエンスを作成します。 |
| Entrust (旧オンフィド) | [Entrust のドキュメント](https://www.entrust.com/blog/2025/11/verify-every-user-and-empower-your-workforce-with-entrust-and-microsoft-entra-verified-id) | Entrust は、高保証のフィッシング耐性のある ID 検証を Microsoft Entra Verified ID と統合して、信頼できるユーザー所有の資格情報のロックを解除し、高度なセキュリティとシームレスで摩擦のないユーザー エクスペリエンスを実現します。 |
| HYPR | [HYPR のドキュメント](https://www.hypr.com/integrations/microsoft-verified-id) | HYPR は、多要素 ID 検証と、Microsoft Entra Verified IDによる分散資格情報検証を組み合わせたものです。 この統合により、企業は手間を最小限に抑えて、信頼できるワークフォース ID を安全に発行して確認できます。 |
| ID Dataweb | [ID Dataweb デプロイ ガイド](https://docs.iddataweb.com/docs/microsoft) | ID Dataweb では、Microsoft Entra の検証済み ID 資格情報の有効性を保証するために、セキュリティで保護された低摩擦の ID 検証プロセスが提供されます。 統合が容易で、ユーザーにとって簡単で、企業向けに安全です。 |
| IDEMIA | [IDEMIAのドキュメント](https://na.idemia.com/identity/verifiable-credentials/) | IDEMIA と Microsoft Entra Verified ID の統合により、"Verify once, use everywhere" 機能が有効になります。 |
| Jumio | [Jumio デプロイガイド](https://www.jumio.com/microsoft-verifiable-credentials/) | Jumio は、検証可能な資格情報と分散型識別子標準に基づいて、Microsoft による新しい形式のデジタル ID をサポートし、コンシューマーが一度検証してどこでも使用できるように支援しています。 |
| LexisNexis | [LexisNexis のドキュメント](https://solutions.risk.lexisnexis.com/did-microsoft) | LexisNexis リスク ソリューションの検証可能な資格情報により、従業員、学生、市民、またはその他のユーザーがサービスにアクセスするための迅速なオンボードが可能になります。 |
| ペルソナ | [Persona展開ガイド](https://help.withpersona.com/articles/2sjBNj9gDT6ea7kShXVb5q/) | Persona は Microsoft Entra Verified ID と統合して ID 検証プロセスのロックを解除し、信頼されたユーザー所有の資格情報と摩擦のないオンボーディングを可能にします。 |
| Transmit Security | [Transmit Security 導入ガイド](https://developer.transmitsecurity.com/guides/verify/integrate_idv_with_endtraid/) | Mosaic by Transmit Security は Microsoft Entra Verified ID と統合され、検証可能な資格情報を使用して、シームレスで安全で正確な ID 検証を実現します。 |
| Vu | [Vu のドキュメント](https://www.vusecurity.com/en) | Vuの検証可能な資格情報を、スマホでの自分撮りとIDだけで取得できます。 |
| ZealID | [ZealID デプロイ ガイド](https://developer.zealid.com/docs/zealid-vc) | Microsoft Entra Verified ID を利用した ZealID Verified Credential Wallet は、さまざまなワークフローの識別と署名の完全なサイクルを完了します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/integration-guidance"} -->
## 検証済み ID API の統合 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/integration-guidance
- Summary: ソリューションに Microsoft Entra Verified ID を実装する方法について説明します。

### 概要

Microsoft Entra Verified ID API と統合することで、組織は、セキュリティで保護されたプライバシーを尊重する ID 検証エクスペリエンスを大規模に提供できます。 この技術的統合パターンは、パートナーと開発者が ID 検証ワークフローを検証済み ID に接続し、相互運用性、コンプライアンス、シームレスなユーザー体験を確保するための明確なブループリントを提供します。 このドキュメントでは、ソリューションに検証済み ID を実装するための基本的な手順、アーキテクチャ上の考慮事項、ベスト プラクティスについて説明します。これにより、堅牢でスケーラブルで将来の準備が可能な統合を構築できます。

この図は、リモート オンボード シナリオですべての関係者が相互に対話する方法の低レベルのワークフローを示しています。 この統合パターンは、参照として使用できます。

[Image: IDV 統合パターンのスクリーンショット。]

次のセクションでは、IDV が発行フローを設定し、IDV 検証済み ID を検証するためにお客様が使用できる一連の手順について説明します。

### 発行者フロー

ID 検証 (IDV) パートナーは、検証済み ID 要求サービス REST API を使用して検証済み ID を発行できる独立系ソフトウェア ベンダー (ISV) です。 IDV が発行者として機能するために必要な手順は次のとおりです。

1. [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)または[高度なセットアップ手順](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を使用して、Microsoft Entra Verified ID Service を設定します。

    注

    マルチテナント モデルの場合、IDV は、顧客と 1 対 1 の関係が必要な場合に、専用機関の設定を調べる必要があります。 権限の作成については、ドキュメントの [「Admin API](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api) 」セクションを参照してください。
2. サービスから発行する資格情報の種類 (カスタム資格情報) を定義する資格情報定義を設定 [します](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)。 シナリオに基づいて、ID トークン (プロバイダーからの Open ID Connect 構成証明の場合) または ID トークン ヒント (REST API を使用して必要な構成証明を取得する ISV)、自己発行 (ユーザー指定の入力)、プレゼンテーション、または複数の構成証明を選択します。
3. この資格情報が汎用で使用される場合は、必ず検証済み ID ネットワークで資格情報を発行してください。 この資格情報が特定の顧客に対して作成された場合は、この手順をスキップします。 検証済み ID ネットワークで資格情報を発行するには、[管理] で **[資格情報の発行** ] オプションを選択し、[ **検証済み ID ネットワークに資格情報を発行** する] チェック ボックスをオンにします。 [管理者 API を](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api)使用して、資格情報の **"availableInVcDirectory"** を true に設定することもできます。
4. IDV は、ユーザージャーニー用のオファーまたはジャンプスタート用URLを構成し、それを顧客の連携アプリケーションに統合する必要があります。 例として、図の *手順 5* を参照してください。
5. エンド ユーザーは証明書利用者アプリケーションの体験を開始します。上記の例では、Contoso のオンボード ポータルによって、ユーザーに自分の ID を証明するよう求められます。 ユーザーがオンボードに必要な検証済み ID を既に持っている場合は、図の手順 1 から 4 に従います。 ユーザーが必要な検証済み ID を持っていない場合、ユーザーは ID 検証プロセスを開始するために、アプリケーションのオンボードから IDV オファー URL を起動する必要があります。 IDV と顧客の信頼当事者は、このリダイレクトモデルを構築する必要があります。 IDV は、ユーザーが登録済みの組織から IDV ポータルにアクセスしており、スパム要求ではないことを識別する必要があります。 証明書利用者は、JWT トークンを含む "1 回限りの" 使用 URL を生成する必要があります。次に例を示します。 `https://idvpartner.com/contoso/?token=jwt_token`

    JWT トークンは顧客の証明書利用者秘密キーで署名され、公開キーはエンドポイントまたはスケジュールされたプロセスを介して IDV と共有されることに注意してください。 IDV では、キックスタート体験で、JWT の属性 (組織 ID、要求 ID、mscv ID、有効期限など) が使用されていることを確認する必要があります。 エンドツーエンドのトラブルシューティングには [mscv](https://github.com/microsoft/CorrelationVector) が推奨されることに注意してください。 JWT の例を次に示します。

    ヘッダー: アルゴリズムとトークンの種類

    ```json
    { 
        "alg": "RS256", 
        "typ": "JWT" 
    } 
    ```

    ペイロード: データ

    ```json
    { 
        "OrgId": "", 
        "RequestId": "", 
        "exp": 1684986555,
        "redirectUrl": "https://customerRPurl"
    }
    ```
6. 正常に完了すると、IDV は検証済み ID 発行フローを開始し、検証済み ID を発行します。 この時点で、ユーザーには、Microsoft Authenticator アプリケーションで **カードを追加** するためのディープ リンクまたは QR コードが表示されます。 IDV Web サイトは、検証済み ID サービスから正常な発行コールバックを受け取ります。

    注

    IDV パートナーは、証明書利用者アプリケーションと IDV パートナーの間で合意された方法で必要な方法でユーザーの ID を証明できる、必要な Web エクスペリエンスを提供または構築する必要があります。 プロセスが完了すると、検証済み ID 資格情報の種類に従って値の一覧が収集されます。 これらの値 ("claims" パラメーター) は、検証済み ID 発行要求 API 呼び出しの一部として渡されます。 IDV が Web アプリでこの体験を構築している場合、IDV はそれを QR コードまたはディープ リンクとしてレンダリングする必要があります。 詳細については、「 [要求サービス REST API 発行要求の指定](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api)」を参照してください。
7. IDV は、ユーザーを顧客のリライアンパーティー・アプリケーションにリダイレクトします。
8. 図の残りの手順 (つまり、手順 14 から 16) では、ユーザーは FaceCheck で検証済み ID を提示するように求められます。 プレゼンテーションが成功すると、ユーザーはシステムにオンボードされます。

注

顧客は IDV パートナーと協力して、組織のオンボード、課金契約、その他の前提条件を含む、必要な IDV オンボード手順を設定する必要があります。

### 検証フロー

アプリケーション開発者は、IDV によって発行された検証済み ID をアプリケーションの検証フローに使用できます。 [計画の詳細については、検証ソリューション](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution)の計画に関するドキュメントを参照してください。 検証のセットアップに必要な手順は次のとおりです。

1. [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)または[高度なセットアップ手順](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を使用して、Microsoft Entra Verified ID Service を設定します。
2. **VCType** などの**詳細があり、**IDV パートナーから送信された場合は、[Presentation Request API](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api) セクションのペイロード 参照を使用して、ID 検証パートナー (IDV) によって発行された検証済み ID を確認できます。
3. お客様は、次の手順を使用して、プレゼンテーション要求 API ペイロードを生成することもできます。
    1. **Microsoft Entra 管理センター** -&gt;**Verified ID** に移動します。
    2. [ **検証要求の作成** ] タブを選択します。 [Image: 確認要求の作成のスクリーンショット。]
    3. [ **最初のユーザーの選択] を選択します**。
    4. 「検索/選択発行者」ドロップダウン・メニューで、それぞれの **IDV** を探します (例: *woodgrove.com* を入力します)。
    5. 検証に必要な資格情報の種類を IDV から選択します。 これは、プレゼンテーション要求 API ペイロードでは *VCType* とも呼ばれます。
    6. [ **追加]** を選択し、[ **確認**] を選択します。
    7. 要求本文をダウンロードし、POST API 要求 URL をコピー/貼り付けます。
    8. これで、テナント管理者からの要求 URL と本文が作成され、次の手順に従ってアプリケーションまたは Web サイトを更新できます。 ユーザーに確認済み ID を要求するには、アプリケーションまたは Web サイトに要求 URL と本文を含めます。
        注

        サンプル アプリケーションの https://aka.ms/vcsampleについては、Microsoft Entra Verified ID GitHub リポジトリを参照してください。
    9. URL、状態、API キーの値は、必ずそれぞれの値に置き換えてください。
    10. 検証済み ID サービス要求サービス プリンシパルのアクセス トークンを取得するための[アクセス許可](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#grant-permissions-to-get-access-tokens)をアプリに付与します。

ユーザー フローをテストするには、サンプル アプリのドキュメントを使用して、Azure App Service 環境にサンプル アプリケーションの 1 つを常 [に](https://aka.ms/vcsample) デプロイできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/introduction-to-verifiable-credentials-architecture"} -->
## Microsoft Entra 確認済み ID のアーキテクチャの概要 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/introduction-to-verifiable-credentials-architecture
- Summary: ソリューションを計画および設計するための基礎に関する情報について説明します

### 概要

資格情報の発行または検証に加えて、ソリューションのアーキテクチャとビジネスへの影響を完全に確認できるように、検証可能な資格情報ソリューションを計画することが重要です。 まだ確認していない場合は、「 [Microsoft Entra の検証済み ID の概要](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview) 」と [FAQ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq) を確認し、 [概要](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant) チュートリアルを完了します。

このアーキテクチャの概要では、Microsoft Entra 確認済み ID サービスの機能とコンポーネントについて説明します。 発行と検証の詳細については、以下を参照してください。

- [発行ソリューションの計画](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution)
- [検証ソリューションの計画](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution)

### ID に対するアプローチ

今日のほとんどの組織では、集中型 ID システムを使用して従業員の資格情報を提供しています。 また、さまざまな方法を使用して、顧客、パートナー、ベンダー、証明書利用者を組織の信頼境界に取り込んでいます。 このような方法としては、フェデレーション、Microsoft Entra B2B などのシステムによるゲスト アカウントの作成と管理、証明書利用者との明示的な信頼の作成などがあります。 ほとんどのビジネス関係にはデジタル コンポーネントがあるため、組織間で何らかの形式の信頼を実現するには、多大な労力が必要です。

#### 集中型 ID システム

集中型アプローチは、アプリケーション、サービス、デバイスがドメインまたは信頼境界内で使用される信頼メカニズムに依存している場合など、多くのケースで引き続き適切に機能します。

集中型 ID システムでは、ID プロバイダー (IDP) によって資格情報のライフサイクルと使用が制御されます。

[Image: 単一の信頼境界内でユーザーの資格情報、アプリケーション、およびサービスを制御する ID プロバイダーを持つ一元化された ID システムを示すアーキテクチャ図。]

ただし、検証可能な資格情報で分散型アーキテクチャを使用すると、次のような主要なシナリオを拡張することで価値を提供できる場合があります

- リモート シナリオを含め、従業員や他のアイデンティティを安全にオンボーディングすること。
- 特定の条件に基づく、組織の信頼境界内のリソースへのアクセス。
- 組織によって発行された移植可能な資格情報による、パートナーのリソースへのアクセスなどの、信頼境界外のリソースへのアクセス。

#### 分散型 ID システム

分散型 ID システムでは、資格情報のライフサイクルと使用の制御は、発行者、所有者、および資格情報を使用する証明書利用者の間で共有されます。

たとえば、次の図のようなシナリオについて考えてみましょう。eコマース Web サイトの Proseware が、Woodgrove の従業員に社内割引を提供しようとしています。

[Image: Woodgrove を発行者として、Alice を所有者として、Proseware を検証ツールとして使用し、検証可能な資格情報と分散型識別子を介して接続された分散型 ID システムを示すアーキテクチャ図。]

検証可能な資格情報 (VC) に慣れていない場合、VC の用語は混乱を招く可能性があります。 次の定義は、[Verifiable Credentials Data Model 1.0](https://www.w3.org/TR/vc-data-model/) の用語セクションのものです。 各定義の後、これらは前の図のエンティティに関連付けられます。

"***issuer*** (発行者) は、1 人以上の対象者に関するクレームをアサートし、これらのクレームから検証可能な資格情報を作成して、検証可能な資格情報を所有者に送信することによって、エンティティが実行できる役割です。"

- 前の図では、Woodgrove が従業員に対する検証可能な資格情報の発行者です。

"***holder*** (所有者) は、1 つ以上の検証可能な資格情報を所有し、そこから提示を生成することで、エンティティが実行できる役割です。 所持者とは、通常は (そうでない場合もありますが) 自分が所持している検証可能な資格情報の対象者です。 所有者は、資格情報を資格情報リポジトリに格納します。"

- 上の図では、Alice は Woodgrove の従業員です。 Woodgrove の発行者から検証可能な資格情報を取得し、その資格情報の所有者です。

***verifier*** (検証者) は、エンティティが 1 つ以上の検証可能な資格情報を受け取り、処理を実行する役割です。これらの資格情報は、必要に応じて検証可能な提示内に含まれることがあります。 他の仕様では、この概念を証明書利用者と見なす場合があります。"

- 上の図では、Proseware は Woodgrove によって発行された資格情報の検証者です。

***credential*** (資格情報)は、発行者が行う1つ以上の主張のセットです。 検証可能な資格情報とは、改ざんの跡が確認でき、暗号によってその発行元を検証可能な資格情報のことです。 検証可能な資格情報を使用して、検証可能な提示を作成でき、それは暗号論的に検証することもできます。 資格情報内のクレームは、異なる対象者に関すものである場合があります。"

"***decentralized identifier*** (分散型識別子) は、エンティティに関連付けられた移植可能な URI ベースの識別子です (DID とも呼ばれます)。 これらの識別子は、検証可能な資格情報で使用されることがよくあり、対象者、発行者、検証者に関連付けられます。"

"***decentralized identifier document*** (分散型識別子ドキュメント) は、***DID document*** (DID ドキュメント) とも呼ばれ、検証可能なデータ レジストリを使用してアクセスできるドキュメントであり、関連するリポジトリや公開キー情報など、特定の分散型識別子に関連する情報が含まれています。"

- このシナリオにおいては、発行者と検証者の両方が DID を持ち、DID ドキュメントを持っています。 DID ドキュメントには、公開キーと、DID に関連付けられている DNS Web ドメイン (リンク ドメインとも呼ばれます) の一覧が含まれます。
- Woodgrove (発行者) は、従業員の VC に秘密キーを使って署名します。同様に、Proseware (検証者) は、そのキーを使って VC を提示する要求に署名します。これは DID にも関連付けられます。

"***信頼システム***" は、分散システム間の信頼を確立するための基盤となります。 分散型の台帳にすることも、[DID Web](https://w3c-ccg.github.io/did-method-web/) などの集中型の台帳にすることもできます。

"***distributed ledger*** (分散型台帳) とは、イベント記録用の非集中化システムです。 これらのシステムにより、参加者が運用上の決定を行うために他のユーザーによって記録されたデータに依存するのに十分な信頼が確立されます。 通常、異なるノードがコンセンサス プロトコルを使用して暗号化署名されたトランザクションの順序を確認する分散データベースを使用します。 時間が経過すると、デジタル署名されたトランザクションのリンクにより、台帳の履歴が実質的に変更できなくなることがよくあります。"

#### 集中型 ID アーキテクチャと分散型 ID アーキテクチャの組み合わせ

検証可能な資格情報ソリューションを調べる場合は、分散型 ID アーキテクチャと集中型 ID アーキテクチャの組み合わせにより、リスクが軽減され、運用上の大きな利点があるソリューションが提供される方法を理解すると役に立ちます。

### ユーザー体験

このアーキテクチャの概要では、組織による採用に応募して受け入れる求職者と従業員の体験に従います。 その後、検証可能な資格情報によって中央集権型プロセスを強化できる、従業員と組織の変化を追跡します。

#### これらのユース ケースのアクター

- **Alice**: Woodgrove, Inc の採用に申し込んで受け入れる人。
- **Woodgrove**, Inc: 架空の会社。
- **Adatum**: Woodgrove の架空の ID 検証パートナー。
- **Proseware**: Woodgrove の架空のパートナー組織。

Woodgrove は集中型 ID アーキテクチャと分散型 ID アーキテクチャの両方を使用しています。

#### ユーザー体験の手順

- Alice が Woodgrove, Inc の職に申し込み、受け入れ、オンボーディングすること。
- Woodgrove の信頼境界内のデジタル リソースへのアクセス。
- Woodgrove またはパートナーの信頼境界を拡張することのない、Woodgrove の信頼境界の外部にあるデジタル リソースへのアクセス。

Woodgrove はビジネスを続けるに当たり、ID を継続的に管理する必要があります。 このガイダンスのユース ケースでは、Alice がセルフサービス機能を使用して識別子を取得および管理する方法と、Woodgrove がさまざまな信頼要件を持つ企業間リレーションシップを追加、変更、終了する方法について説明します。

これらのユース ケースでは、集中型 ID と分散型 ID を組み合わせて、より堅牢で効率的な ID と信頼の戦略とライフサイクルを提供する方法を示します。

### ユーザー体験: Woodgrove へのオンボード

[Image: Woodgrove での Alice のオンボード体験を示すプロセス フロー図。認識、QR コードによるアクティブ化、Adatum による ID 検証、資格情報の発行、アプリケーションを完了するためのプレゼンテーションが含まれます。]

**認識**: Alice は Woodgrove, Inc. での仕事に関心を持ち、Woodgrove のキャリア Web サイトにアクセスします。

**アクティブ化**: Woodgrove サイトでは、信頼できる ID 証明パートナーである Adatum にアクセスするための QR コードまたはディープ リンクを使用して、ID を証明する方法が Alice に提示されます。

**要求とアップロード**: Adatum は Alice に ID 証明を要求します。 Alice は、セルフィと運転免許証の写真を撮影し、Adatum にアップロードします。

**発行**: Adatum は、Alice の ID を検証すると、Alice に ID を証明する検証可能な資格情報 (VC) を発行します。

**提示**: Alice (資格情報の所有者と対象者) は、Woodgrove のキャリア ポータルにアクセスして、申し込みプロセスを完了できます。 Alice が VC を使用してポータルにアクセスすると、Woodgrove は検証者と証明書利用者の役割を担い、Adatum からの構成証明を信頼します。

#### 初期資格情報の配布

Alice は Woodgrove での雇用を受け入れます。 オンボード プロセスの一環として、Alice が Woodgrove の信頼境界内で使用するための Microsoft Entra アカウントが作成されます。 Alice のマネージャーは、リモートで働く Alice が、安全な方法で初期サインイン情報を受け取る方法を理解する必要があります。 かつては、IT 部門がそれらの資格情報をマネージャーに提供し、マネージャーはそれらを印刷して Alice に渡しました。 資格情報を印刷する方法は、遠隔地で働く従業員に対しては有効に機能しません。

VC を使用すると、資格情報の配布プロセスを強化することで、集中型システムに価値を追加できます。 管理者が資格情報を提供する代わりに、Alice は、ID の証明として VC を使用して、集中型システム アクセス用の初期ユーザー名と資格情報を受け取ることができます。 Alice は、オンボード プロセスの一環として、ウォレットに追加された ID の証明を提示します。

オンボードのユース ケースでは、発行者、検証者、所有者の間に信頼関係の役割が分散されます。

- 発行者は、発行する VC の一部であるクレームを検証する責任を負います。 Adatum は Alice の ID を検証して VC を発行します。 この場合、検証者または証明書利用者を考慮せずに、VC が発行されます。
- 所有者は VC を所有し、検証のために VC の提示を開始します。 Alice が保持している VC を提示できるのは Alice のみです。
- 検証者は、信頼する発行者からの VC のクレームを受け入れ、検証可能な資格情報データ モデルで説明されている分散型台帳機能を使用して VC を検証します。 Woodgrove は、Alice の ID に関する Adatum のクレームを信頼します。

オンボード用に集中型と分散型の ID アーキテクチャを組み合わせることで、ID 検証に必要な Alice に関する特定の人しか知らない情報 (政府機関 ID 番号など) を Woodgrove が格納する必要はありません。これは、ID 検証パートナー (Adatum) によって発行された Alice の VC によって ID が確認されることを、Woodgrove が信頼しているからです。 作業の重複は最小限に抑えられ、初期オンボード タスクに対するプログラムによる予測可能なアプローチを実装できます。

### ユーザー体験: 信頼境界内にあるリソースへのアクセス

[Image: Alice が一元化された信頼境界内の Woodgrove リソースにアクセスし、ID プロバイダーがアプリケーションとサービスへのアクセスを制御することを示すアーキテクチャ図。]

従業員である Alice は、Woodgrove の信頼境界内で働いています。 Woodgrove は ID プロバイダー (IDP) として機能し、Alice が Woodgrove の信頼境界内で対話するために使用するアプリの ID と構成を完全に制御します。 Microsoft Entra ID 信頼境界でリソースを使用するために、Alice は、Woodgrove の信頼境界にサインインし、Woodgrove のテクノロジ環境内のリソースにアクセスするために、複数の形式の識別証明を提供する可能性があります。 中央集権型のIDアーキテクチャを使うことで、複数の証明書が必要な典型的なシナリオに効果的に対応できます。

- Woodgrove は信頼境界を管理し、優れたセキュリティ プラクティスを使用して、実行される仕事に基づいて Alice に最小特権レベルのアクセスを提供します。 強力なセキュリティ体制を維持するとめと、場合によってはコンプライアンス上の理由から、Woodgrove は従業員のアクセス許可とリソースへのアクセスを追跡できる必要があり、雇用が終了したらアクセス許可を取り消すことができる必要があります。
- Alice は、Woodgrove が Woodgrove のリソースにアクセスするために保持している資格情報のみを使用します。 Alice は資格情報がいつ使われるかを追跡把握しておく必要はありません。資格情報が Woodgrove によって管理され、Woodgrove のリソースのみに関して使われるからです。 ID は Woodgrove のリソースへのアクセスが必要なときに Woodgrove の信頼境界内でのみ有効なので、Alice は資格情報を所有する必要はありません。

#### 信頼境界内での VC の使用

個々の従業員の ID ニーズは変化しており、VC はそれらの変化を管理するために集中型システムを拡張できます。

- Woodgrove に雇用されている間、Alice は特定の要件を満たすことによってリソースにアクセスする必要があるかもしれません。 たとえば、Alice がプライバシー トレーニングを完了すると、そのクレームで新しい従業員 VC を発行されることができ、その VC を使用して制限付きリソースにアクセスできます。
- VC は、アカウントの回復のために信頼境界内で使用できます。 たとえば、従業員が電話とコンピューターを紛失したときは、Woodgrove によって信頼されている ID 検証サービスから新しい VC を取得してアクセスを回復し、その VC を使用して新しい資格情報を取得することができます。

### ユーザー体験: 外部リソースへのアクセス

Woodgrove は、Proseware と製品購入割引を交渉します。 Woodgrove のすべての従業員が割引の対象となります。 Woodgrove は、Proseware の Web サイトにアクセスし、購入した製品の割引を受ける方法を、Alice に提供したいと考えています。 Woodgrove で集中型 ID アーキテクチャが使用されている場合、Alice に割引を提供するには 2 つの方法があります。

- Alice は個人情報を提供して Proseware でアカウントを作成することができ、Proseware は Woodgrove での Alice の雇用を確認する必要があります。
- Woodgrove は証明書利用者として Proseware を含むように信頼境界を拡張することができ、Alice は拡張された信頼境界を使用して割引を受けることができます。

分散型識別子を使用すると、Woodgrove は検証可能な資格情報 (VC) を Alice に提供することができ、Alice はそれを使用して Proseware の Web サイトや他の外部リソースにアクセスできます。

[Image: Woodgrove が発行した検証可能な資格情報を使用して信頼境界外の Proseware リソースにアクセスし、分散検証プロセスを使用する Alice を示すアーキテクチャ図。]

Alice に VC を提供することで、Woodgrove は Alice が従業員であるという構成証明を行っています。 Woodgrove は、Proseware の検証ソリューションの信頼できる VC 発行者です。 Woodgrove の発行プロセスにおけるこの信頼により、Proseware は Alice が Woodgrove の従業員である証拠として VC を電子的に受け入れ、Alice に割引を提供することができます。 Proseware は、Alice が提示する VC の検証の一環として、信頼システムを使用して VC の有効性を確認します。 このソリューションの内容:

- Woodgrove は、信頼境界を拡張することなく、Alice が Proseware に雇用証明を提供できるようにします。
- Proseware は、Alice が Woodgrove の従業員であることを検証するために、信頼境界を拡張する必要はありません。 Proseware では、Woodgrove が提供する VC を代わりに使用できます。 信頼境界が拡張されないので、信頼関係の管理が容易になり、Proseware は VC をそれ以上受け入れないことで、関係を簡単に終了できます。
- Alice は、メール アドレスなどの Proseware での個人情報を提供する必要はありません。 Alice は、個人デバイスのウォレット アプリケーションで VC を保持します。 その VC を使用できるのは Alice だけであり、Alice は資格情報の使用を開始する必要があります。 VC が使われると、その事実が毎回ウォレット アプリケーションによって記録されるため、Alice は、VC がいつどこで使われたかの記録を持っています。

Woodgrove では、集中型と分散型の ID アーキテクチャを組み合わせて信頼境界の内側と外側での運用に対応することで、複雑さとリスクを軽減し、限定的な関係を簡単に管理できるようにしています。

#### 時間経過に伴う変化

Woodgrove では、他の組織との新しいビジネス関係の追加や、既存の関係の終了が発生するため、集中型と分散型の ID アーキテクチャをどのような場合に使用するか判断する必要があります。

集中型と分散型の ID アーキテクチャを組み合わせることで、ID 自体と ID の証拠に関連する責任や手間は分散され、リスクも分散されます。 ユーザーは、頻繁に、または多数の、未知の検証者に対して自分の個人情報を開示するリスクを負わなくて済みます。 具体的には：

- 集中型 ID アーキテクチャでは、IDP が資格情報を発行し、それらの発行された資格情報の検証を実行します。 IDP は、すべての ID に関する情報を処理し、 ディレクトリへの格納、またはディレクトリからの取得を行います。 また、IDP は、他の IDP システム (ソーシャル サインインやビジネス パートナーなど) から提供されるセキュリティ トークンを動的に受け入れることができます。 証明書利用者が IDP の信頼境界内の ID を使用するには、IDP によって発行されたトークンを受け入れるように構成されている必要があります。

### 分散型 ID システムのしくみ

分散型 ID アーキテクチャでは、発行者、ユーザー、証明書利用者 (RP) はそれぞれ、互いの資格情報の継続的な信頼できる交換を確立し、確保する役割を持っています。 アクターの DID の公開キーは信頼システムを介して解決でき、それにより、署名の検証と、検証可能な資格情報を含む任意の成果物の信頼が可能になります。 証明書利用者は、発行者との信頼関係を確立することなく、検証可能な資格情報を使用できます。 代わりに、発行者は、証明として提示するための資格情報を、対象に提供します。 アクター間のすべてのメッセージは、アクターの DID を使用して署名されます。発行者と検証者からの DID も、要求を生成した DNS ドメインを所有する必要があります。

たとえば、VC 所有者がリソースにアクセスする必要があるときは、VC をその依存するパーティに提示する必要があります。 これを行うには、ウォレット アプリケーションを使用して、VC を提示する RP の要求を読み取ります。 要求を読み取る処理の中で、ウォレット アプリケーションは信頼システムを使用し、RP の DID によって RP の公開キーを検索します。これにより、VC の提示要求が改ざんされたものでないかを検証します。 また、ドメインの所有権を証明するために、ウォレットは、RP の DNS ドメイン内にホストされているメタデータ ドキュメントからその DID が参照されていることを確認します。

[Image: DID 解決、信頼システム検証、ウォレット アプリケーションの相互作用、暗号化検証プロセスを含む分散型 ID システム ワークフローを示す技術図。]

#### フロー 1: 検証可能な資格情報の発行

このフローでは、次の図に示すように、資格情報所有者は発行者と対話して検証可能な資格情報を要求します。

[Image: 発行者 Web フロントエンド、Microsoft Entra Verified ID サービス、QR コード スキャン、ウォレット検証、資格情報ストレージを介した所有者要求からの検証可能な資格情報発行フローを示すシーケンス図。]

1. 所有者は、ブラウザーまたはネイティブ アプリケーションを使用してフローを開始し、発行者の Web フロントエンドにアクセスします。 そこでは、発行者の Web サイトによってユーザーのデータ収集が行われ、発行者固有のロジックが実行されて、資格情報を発行できるかどうかと、その内容が決定されます。
2. 発行者の Web フロントエンドによって、Microsoft Entra 確認済み ID サービスが呼び出されて、VC 発行要求が生成されます。
3. Web フロントエンドによって、QR コードまたはデバイス固有のディープ リンクとして (デバイスによって異なります)、要求へのリンクが提供されます。
4. ホルダーは、**Microsoft Authenticator** などのウォレット アプリを使用して、手順 3 の QR コードまたはディープ リンクをスキャンします
5. ウォレットがリンクから要求をダウンロードします。 要求には次のものが含まれます。

    - 発行者の DID。 ウォレット アプリが信頼システムを介して解決を行い、公開キーおよびリンクされたドメインを検索する際には、発行者の DID が使用されます。
    - VC マニフェストの URL。VC を発行するためのコントラクト要件が指定されています。 コントラクト要件には、id\_token と、提出が必要とされる自己申告属性、または、別の VC を提示することが含まれる場合があります。
    - VC の外観 (ロゴ ファイルの URL、色など)。
6. ウォレットによって発行要求が検証され、コントラクトの要件が処理されます。

    1. 発行要求メッセージに、信頼システムで解決された DID ドキュメント内にある発行者のキーによる署名が付与されているかの検証が行われます。 署名の検証は、メッセージが改ざんされていないことの保証となります。
    2. 発行者の DID ドキュメントで参照されている DNS ドメインの所有権が、発行者に帰属しているかの検証が行われます。
    3. VC のコントラクト要件によっては、ウォレットによって所有者に追加情報の収集が要求される場合があります。たとえば、自己発行の属性の要求や、OIDC フロー内の移動による id\_token の取得などです。
7. コントラクトに必要な成果物が Microsoft Entra 確認済み ID サービスに送信されます。 Microsoft Entra 確認済み ID サービスから発行者の DID キーで署名された VC が返され、ウォレットによって VC は安全に格納されます。

発行ソリューションを構築する方法とアーキテクチャに関する考慮事項の詳細については、「[Microsoft Entra 確認済み ID 発行ソリューションを計画する](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution)」を参照してください。

#### フロー 2: 検証可能な資格情報の提示

[Image: Microsoft Entra Verified ID サービスを利用し、所有者が証明書利用者にアクセスする際の検証可能な資格情報の提示フローを示すシーケンス図。これには、QR コードのスキャン、ウォレットの検証、資格情報の共有、および検証コールバックが含まれています。]

このフローでは、所有者は証明書利用者 (RP) と対話し、承認要件の一部として VC を提示します。

1. 所有者は、ブラウザーまたはネイティブ アプリケーションを使用してフローを開始し、証明書利用者の Web フロントエンドにアクセスします。
2. Web フロントエンドによって、Microsoft Entra 確認済み ID サービスが呼び出されて、VC 提示要求が生成されます。
3. Web フロントエンドによって、QR コードまたはデバイス固有のディープ リンクとして (デバイスによって異なります)、要求へのリンクが提供されます。
4. 所有者は、Microsoft Authenticator などのウォレット アプリを使用して、ステップ 3 の QR コードまたはディープ リンクをスキャンします
5. ウォレットがリンクから要求をダウンロードします。 要求には次のものが含まれます。

    - スキーマまたは証明書の種類における[標準に基づいた証明書要求](https://identity.foundation/presentation-exchange/)。
    - RPのDID。ウォレットがそれを信頼システムで参照します。
6. ウォレットはプレゼンテーション要求を検証し、要求を満たす格納された VC を検索します。 必要な VC に基づいて、ウォレットにより対象者は VC の使用を選択して同意するようにガイドされます。

    - サブジェクトは、VC を RP と共有することを同意します

    その後、ウォレットにより、対象者によって署名された提示応答ペイロードが Microsoft Entra 確認済み ID サービスに送信されます。 その構成要素を次に示します。

    - 対象者が同意した VC。
    - サブジェクト DID。
    - ペイロードの "対象ユーザー" としての RP DID。
7. Microsoft Entra 確認済み ID サービスにより、ウォレットによって送信された応答が検証されます。 VC は、場合によっては VC 発行者によって失効させられている可能性があります。 検証者は、VC がまだ有効であることを確認するために、VC 発行者への照会を行う必要があります。 この手順の詳細は、手順 2 で検証者による VC 要求がどのように行われたかによって異なります。
8. 検証時に、Microsoft Entra 確認済み ID サービスによって結果と共に RP がコールバックされます。

検証ソリューションを構築する方法とアーキテクチャに関する考慮事項の詳細については、「[Microsoft Entra 確認済み ID 検証ソリューションを計画する](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution)」を参照してください。

### 重要なポイント

分散型アーキテクチャを使用すると、既存のソリューションを拡張し、新しい機能を提供できます。

検証可能な資格情報ソリューションを作成する際は、[Decentralized Identity Foundation](https://identity.foundation/) (DIF) と W3C の[設計目標](https://www.w3.org/TR/did-core/)の要求を実現するために、以下の事項を考慮する必要があります。

- システム内のアクター間に信頼関係を確立する中心点はありません。 つまり、アクターは特定の VC を信頼しているため、信頼境界はフェデレーションを通して拡張されません。

    - 信頼システムにより、アクターの分散化識別子 (DID) を検出できます。
- ソリューションにより、検証者は任意の発行者からの検証可能な資格情報 (VC) を検証できます。
- ソリューションでは、発行者が対象者または検証 (証明書利用者) の承認を制御することはできません。
- アクターは切り離された方法で動作し、それぞれが自分の役割のタスクを完了できます。

    - 発行者はすべての VC 要求を処理し、サービスされる要求を区別することはありません。
    - 対象者は発行された VC を所有し、VC を任意の検証者に提示できます。
    - 検証者は、任意の対象者または発行者からの任意の VC を検証できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/issuance-request-api"} -->
## Request Service REST API の発行要求を指定する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api
- Summary: 検証可能な資格情報を発行する方法について説明します。

### 概要

Microsoft Entra 確認済み ID には、要求サービス REST API が含まれます。 この API を使用すると、資格情報を発行して検証できます。 この記事では、発行要求のための Request Service REST API を指定します。 別の記事では、[要求サービス REST API を呼び出す方法](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api)について説明します。

### HTTP 要求

Request Service REST API の発行要求では、次の HTTP メソッドがサポートされています。

| メソッド | メモ |
| --- | --- |
| 投稿 | この記事で指定されているように、JSON ペイロードを使用します。 |

Request Service REST API の発行要求では、次の HTTP ヘッダーが必要です。

| 名前 | 値 |
| --- | --- |
| `Authorization` | アクセス トークンをベアラー トークンとして HTTP 要求の Authorization ヘッダーにアタッチします。 たとえば、「 `Authorization: Bearer <token>` 」のように入力します。 |
| `Content-Type` | `application/json` |

Request Service REST API に対する HTTP POST 要求を作成します。

```http
https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createIssuanceRequest
```

次の HTTP 要求では、Request Service REST API に対する要求を示します。

```http
POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createIssuanceRequest
Content-Type: application/json
Authorization: Bearer <token>

{
    "callback": {
        "url": "https://contoso.com/api/issuer/issuanceCallback",
        "state": "Aaaabbbb11112222",
        "headers": {
            "api-key": "an-api-key-can-go-here"
        }
    },
    ...
}
```

Request Service REST API を呼び出すには、次のアクセス許可が必要です。 詳細については、「[アクセス トークンを取得するためのアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#grant-permissions-to-get-access-tokens)」を参照してください。

| アクセス許可の種類 | アクセス許可 |
| --- | --- |
| アプリケーション | 3db474b9-6a0c-4840-96ac-1fceb342124f/.default |

### 発行要求のペイロード

発行要求のペイロードには、検証可能な資格情報の発行要求に関する情報が含まれています。 次の例では、姓や名などのユーザー クレームを含む PIN コード フローを使用し、発行要求を示します。 この要求の結果では、発行プロセスを開始するためのリンクを含む QR コードが返されます。

```json
{
  "authority": "did:web:verifiedid.contoso.com",
  "callback": {
    "url": "https://contoso.com/api/issuer/issuanceCallback",
    "state": "de19cb6b-36c1-45fe-9409-909a51292a9c",
    "headers": {
      "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
    }
  },
  "registration": {
    "clientName": "Verifiable Credential Expert Sample"
  },
  "type": "VerifiedCredentialExpert",
  "manifest": "https://verifiedid.did.msidentity.com/v1.0/tenants/aaaabbbb-0000-cccc-1111-dddd2222eeee/verifiableCredentials/contracts/MTIzNDU2NzgtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwdmVyaWZpZWRjcmVkZW50aWFsZXhwZXJ0/manifest",
  "pin": {
    "value": "3539",
    "length": 4
  },
  "claims": {
    "given_name": "Megan",
    "family_name": "Bowen"
  },
  "expirationDate": "2024-12-31T23:59:59.000Z"
}
```

ペイロードには、次のプロパティが含まれます。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| `includeQRCode` | ブール値 | 省略可能。 この要求の応答に QR コードを含まれるかどうかを決定します。 QR コードを提示し、ユーザーにそれをスキャンするよう指示します。 QR コードをスキャンすると、この発行要求で認証アプリが起動します。 指定できる値は `true` または `false` (デフォルト) です。 値を `false` に設定した場合、戻された `url` プロパティを使用してディープ リンクをレンダリングします。 |
| `callback` | コールバック | 必須。 検証可能な資格情報の発行プロセス中に、フローに関する情報を非同期的に取得できます。 たとえば、ユーザーが QR コードをスキャンしたとき、または発行要求が成功または失敗した場合に、呼び出しが必要な場合があります。 |
| `authority` | 文字列 | 発行者の分散化識別子 (DID)。 詳細については、「[資格情報と環境の詳細を収集して、サンプル アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照してください。 |
| `registration` | RequestRegistration | 認証アプリに表示できる発行者に関する情報を提供します。 |
| `type` | 文字列 | 検証可能な資格情報の種類。 検証可能な資格情報のマニフェストで定義されている種類と一致している必要があります。 例: `VerifiedCredentialExpert`。 詳細については、「[Azure で検証された資格情報エキスパート カードを作成する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照してください。 |
| `manifest` | 文字列 | 検証可能な資格情報のマニフェスト ドキュメントの URL。 詳細については、「[資格情報と環境の詳細を収集して、サンプル アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照してください。 |
| `claims` | 文字列 | 省略可能。 [ID トークン ヒント](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenhintattestation-type)構成証明フローでのみ使用でき、検証可能な認証情報内のサブジェクトに関して行われたアサーションのコレクションを含めることができます。 |
| `pin` | ピン | 省略可能。 PIN コードは、[ID トークン ヒント](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenhintattestation-type)の構成証明フローでのみ使用できます。 発行時に追加のセキュリティを提供する PIN コード。 PIN コードを生成し、アプリのユーザーにそれを提示します。 ユーザーは、生成した PIN コードを提供する必要があります。 |
| `expirationDate` | 文字列 | 省略可能。 expirationDate は、[ID トークン ヒント](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#idtokenhintattestation-type)の構成証明フローでのみ使用できます。 指定する場合、値は [ISO8601](https://en.wikipedia.org/wiki/ISO_8601) 形式で表される日付である必要があります。 日付は、この発行要求の資格情報規則定義の [validityInterval](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type) をオーバーライドします。 この設定を使用すると、発行時刻に関係なく、終了日、月末、年末など、資格情報の有効期限を明示的に制御できます。 日付は UTC 形式で表されます。 年の終わりを指定し、時刻を `23:59:59` (UTC 時刻の 1 秒から午前 0 時) に設定すると、別のタイム ゾーンのユーザーは、Microsoft Authenticator のローカル タイム ゾーンに表示される有効期限日を取得します。 つまり、CET タイム ゾーンにいる場合は、1 月 1 日の午前 1 時に表示されます。資格情報コントラクトでは、フラグ [allowOverrideValidityOnIssuance](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#contract-type) を true に設定する必要があります。 |

現在、ペイロードで送信できる要求構成証明の種類は 4 つあります。 Microsoft Entra 確認済み ID では、4 つの方法を使用して検証可能な資格情報に要求を挿入し、発行者の DID でその情報を証明します。 4 つの種類は、次の通りです。

- ID トークン
- ID トークン ヒント
- 検証可能なプレゼンテーションを使用した検証可能な資格情報
- 自己証明クレーム

入力の種類の詳細については、[検証可能な資格情報のカスタマイズ](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)に関する記事を参照してください。

#### RequestRegistration 型

`RequestRegistration`の種類は、発行者の登録情報を提供します。 `RequestRegistration` 型には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `clientName` | 文字列 | 検証可能な資格情報の発行者の表示名。 |
| `logoUrl` | 文字列 | 省略可能。 発行者のロゴの URL。 |
| `termsOfServiceUrl` | 文字列 | 省略可能。 発行する検証可能な資格情報の使用条件の URL。 |

注意

現時点では、`RequestRegistration` の情報は、Microsoft Authenticator アプリでの発行中に提示されません。 ただし、この情報は、ペイロードで使用できます。

#### コールバックの種類

Request Service REST API により、コールバック エンドポイントに対する複数のイベントが生成されます。 それらのイベントを使用すると、UI を更新し、結果がアプリケーションに返されたらプロセスを続行できます。 `Callback` 型には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `url` | 文字列 | アプリケーションのコールバック エンドポイントへの URI。 URI は、インターネット上の到達可能なエンドポイントを指す必要があります。それ以外の場合、サービスはコールバック URL を読み取れないエラーをスローします。 IPv4、IPv6、または DNS 解決可能なホスト名の形式を受け入れます。 ネットワークを強化するには、FAQ[を参照してください](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#network-hardening-for-callback-events)。 |
| `state` | 文字列 | コールバック イベントを、元のペイロードで渡された状態と関連付けます。 |
| `headers` | 文字列 | 省略可能。 POST メッセージの受信側で必要な HTTP ヘッダーのコレクションを含めることができます。 現在サポートされているヘッダー値は、`api-key` または `Authorization` ヘッダーです。 その他のヘッダーでは、無効なコールバック ヘッダー エラーがスローされます。 |

#### PIN の種類

`pin` 型は、発行の一部として表示できる PIN コードを定義します。 `pin` は省略可能であり、使用する場合は、常に帯域外で送信される必要があります。 ハッシュされた PIN コードを使用する場合は、 `salt`、 `alg`、および `iterations` プロパティを定義する必要があります。 `pin` には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `value` | 文字列 | プレーンテキストで PIN の値を格納します。 ハッシュされた PIN を使用している場合、value プロパティには、base64 でエンコードされたソルト化されたハッシュが含まれます。 |
| `type` | 文字列 | PIN コードの型。 指定できる値: `numeric` (既定値)。 |
| `length` | 整数 | PIN コードの長さ。 既定の長さは 6、最小値は 4、最大値は 16 です。 |
| `salt` | 文字列 | ハッシュされた PIN コードのソルト。 ソルトは、ハッシュ計算中に先頭に付加されます。 エンコード: UTF-8。 |
| `alg` | 文字列 | ハッシュ化された PIN のハッシュ アルゴリズム。 サポートされるアルゴリズム: `sha256`。 |
| `iterations` | 整数 | ハッシュの反復の数。 指定できる値: `1`。 |

### 成功応答

成功した場合、このメソッドからは、応答コード (HTTP 201 Created) と、応答本文内のイベント オブジェクトのコレクションが返されます。 次の JSON は、成功した応答を示しています。

```json
{  
    "requestId": "799f23ea-5241-45af-99ad-cf8e5018814e",  
    "url": "openid://vc?request_uri=https://verifiedid.did.msidentity.com/v1.0/00001111-aaaa-2222-bbbb-3333cccc4444/verifiableCredentials/request/178319f7-20be-4945-80fb-7d52d47ae82e",  
    "expiry": 1622227690,  
    "qrCode": "data:image/png;base64,iVBORw0KggoA<SNIP>"  
} 
```

応答には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `requestId` | 文字列 | 自動生成された要求 ID。 コールバックは同じ要求を使用し、発行要求とそのコールバックを追跡できるようにします。 |
| `url` | 文字列 | 認証アプリを起動し、発行プロセスを開始する URL。 ユーザーが QR コードをスキャンできない場合は、この URL を提示できます。 |
| `expiry` | 整数 | 応答の有効期限が切れるタイミングを示します。 |
| `qrCode` | 文字列 | ユーザーがスキャンして発行フローを開始できる QR コード。 |

アプリで応答を受信したら、QR コードをユーザーに提示する必要があります。 ユーザーが QR コードをスキャンすると、発行プロセスを開始する認証アプリが開きます。

### エラー応答

要求でエラーが発生した場合は、[エラー応答](https://learn.microsoft.com/ja-jp/entra/verified-id/error-codes) が返されます。 アプリは応答を適切に処理する必要があります。

### コールバック イベント

ユーザーが QR コードをスキャンするか、認証アプリのディープ リンクを使用するか、発行プロセスを完了すると、コールバック エンドポイントが呼び出されます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `requestId` | 文字列 | ペイロードが検証可能な資格情報サービスにポストされるときに、元の要求にマップされます。 |
| `requestStatus` | 文字列 | 要求に対して返される状態。 設定可能な値: <br>- `request_retrieved` ユーザーが QR コードをスキャンするか、発行フローを開始するリンクを選択しました。<br>- `issuance_successful`: 検証可能な資格情報の発行が成功しました。<br>- `issuance_error`: 発行中にエラーが発生しました。 詳細については、`error` プロパティを参照してください。 |
| `state` | 文字列 | 元のペイロードで渡した状態値が返されます。 |
| `error` | エラー | `code` プロパティ値が `issuance_error` の場合、このプロパティにはエラーに関する情報が含まれます。 |
| `error.code` | 文字列 | 戻りエラー コード。 |
| `error.message` | 文字列 | エラー メッセージ。 |

次の例は、認証アプリが発行要求を開始するときのコールバック ペイロードを示しています。

```json
{  
    "requestId": "799f23ea-5241-45af-99ad-cf8e5018814e",  
    "requestStatus":"request_retrieved",  
    "state": "de19cb6b-36c1-45fe-9409-909a51292a9c"
} 
```

次の例では、ユーザーが発行プロセスを正常に完了した後のコールバックのペイロードを示します。

```json
{  
    "requestId": "799f23ea-5241-45af-99ad-cf8e5018814e",  
    "requestStatus":"issuance_successful",
    "state": "de19cb6b-36c1-45fe-9409-909a51292a9c"
} 
```

#### コールバック エラー

コールバック エンドポイントは、エラー メッセージと一緒に呼び出される場合があります。 次の表に、エラー コードの一覧を示します。

| メッセージ | 定義 |
| --- | --- |
| `fetch_contract_error` | 検証可能な資格情報のコントラクトをフェッチできません。 このエラーは、通常、要求のペイロードの RequestIssuance オブジェクトで指定されているマニフェストを API でフェッチできない場合に発生します。 |
| `issuance_service_error` | 検証可能な資格情報サービスは、要件を検証できないか、検証可能な資格情報で問題が発生しました。 |
| `unspecified_error` | このエラーは一般的ではありませんが、調査する価値があります。 |

次の例では、エラーが発生したときのコールバックのペイロードを示します。

```json
{  
    "requestId": "799f23ea-5241-45af-99ad-cf8e5018814e",  
    "requestStatus": "issuance_error",  
    "state": "de19cb6b-36c1-45fe-9409-909a51292a9c",  
    "error": { 
      "code":"IssuanceFlowFailed", 
      "message":"issuance_service_error”, 
    } 
} 
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/issuer-openid"} -->
## 発行者サービスの通信の例 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/issuer-openid
- Summary: ID プロバイダーと発行者サービスの間の通信の詳細

### 概要

Microsoft Entra 確認済み ID サービスは、お客様の組織の OpenID に準拠している ID プロバイダーによって生成された ID トークンから要求を取得することによって、検証可能な資格情報を発行できます。 この記事では、Authenticator が ID プロバイダーと通信し、発行サービスに渡す正しい ID トークンを取得できるように ID プロバイダーを設定する方法について説明します。

検証可能な資格情報を発行するために、Authenticator はコントラクトをダウンロードしてユーザーからの入力を収集し、その情報を発行サービスに送信するように指示されます。 ID トークンを使用する必要がある場合は、Authenticator が OpenID Connect プロトコルを使用してユーザーをサインインできるように ID プロバイダーを設定する必要があります。 結果として得られる ID トークン内のクレームは、検証可能な資格情報の内容を設定するために使用されます。 Authenticator は、OpenID Connect 認可コード フローを使用してユーザーを認証します。 OpenID プロバイダーでは、次の OpenID Connect 機能がサポートされている必要があります。

| 特徴 | 説明 |
| --- | --- |
| 許可の種類 | 認可コードの付与タイプがサポートされている必要があります。 |
| トークンの形式 | 暗号化されていないコンパクト JWT を生成する必要があります。 |
| 署名アルゴリズム | RS 256 を使用して署名された JWT を生成する必要があります。 |
| 構成ドキュメント | OpenID Connect 構成ドキュメントと `jwks_uri` がサポートされている必要があります。 |
| クライアントの登録 | `redirect_uri` の `vcclient://openid/` 値を使用したパブリック クライアントの登録がサポートされている必要があります。 |
| PKCE | セキュリティ上の理由から推奨されますが、必須ではありません。 |

ID プロバイダーに送信される HTTP 要求の例は、次のセクションに含まれています。 ID プロバイダーは、OpenID Connect 認証標準に従って、これらの要求を受け入れて応答する必要があります。

### クライアントの登録

検証可能な資格情報を受け取るために、ユーザーは **Microsoft Authenticator** アプリから IDP にサインインする必要があります。

この交換を可能にするには、アプリケーションを ID プロバイダーに登録します。 Microsoft Entra ID を使用している場合は、「アプリケーションの登録」の手順 [を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。 登録時には、次の値を使用します。

| 設定 | 価値 |
| --- | --- |
| アプリケーション名 | `<Issuer Name> Verifiable Credential Service` |
| リダイレクト URI | `vcclient://openid/` |

アプリケーションを ID プロバイダーに登録したら、そのクライアント ID を記録します。 これは、後述のセクションで使用します。 また、OIDC と互換性のある ID プロバイダーの既知のエンドポイントへの URL も書き留めておく必要があります。 発行サービスは、このエンドポイントを使用して、Authenticator によって送信される ID トークンを検証するために必要な公開キーをダウンロードします。

構成されたリダイレクト URI は Authenticator によって使用されるので、Authenticator がサインインが完了したタイミングを認識し、ID トークンを取得できます。

### 承認要求

ID プロバイダーに送信される認可要求には、次の形式が使用されます。

```HTTP
GET /authorize?client_id=<client-id>&redirect_uri=vcclient%3A%2F%2Fopenid%2F&response_mode=query&response_type=code&scope=openid&state=12345&nonce=12345 HTTP/1.1
Host: www.contoso.com
Connection: Keep-Alive
```

| パラメーター | 価値 |
| --- | --- |
| `client_id` | アプリケーションの登録プロセス中に取得されるクライアント ID。 |
| `redirect_uri` | `vcclient://openid/` を使用する必要があります。 |
| `response_mode` | `query` がサポートされている必要があります。 |
| `response_type` | `code` がサポートされている必要があります。 |
| `scope` | `openid` がサポートされている必要があります。 |
| `state` | OpenID Connect 標準に従って、クライアントに返される必要があります。 |
| `nonce` | OpenID Connect 標準に従って、ID トークンのクレームとして返される必要があります。 |

ID プロバイダーは認可要求を受信すると、ユーザーを認証し、サインインを完了するために必要なすべての手順 (多要素認証など) を実行する必要があります。

ニーズに合わせてサインイン プロセスをカスタマイズできます。 追加情報の提供、サービス使用条件への同意、資格情報の料金の支払いなどを、ユーザーに求めることができます。 すべての手順が完了したら、次の例に示すようにリダイレクト URI にリダイレクトして、承認要求に応答します。

```HTTP
vcclient://openid/?code=nbafhjbh1ub1yhbj1h4jr1&state=12345
```

| パラメーター | 価値 |
| --- | --- |
| `code` | ID プロバイダーによって返される認可コード。 |
| `state` | OpenID Connect 標準に従って、クライアントに返される必要があります。 |

### トークン要求

ID プロバイダーに送信されるトークン要求の形式は次のとおりです。

```HTTP
POST /token HTTP/1.1
Host: www.contoso.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 291

client_id=<client-id>&redirect_uri=vcclient%3A%2F%2Fopenid%2F&grant_type=authorization_code&code=nbafhjbh1ub1yhbj1h4jr1&scope=openid
```

| パラメーター | 価値 |
| --- | --- |
| `client_id` | アプリケーションの登録プロセス中に取得されるクライアント ID。 |
| `redirect_uri` | `vcclient://openid/` を使用する必要があります。 |
| `scope` | `openid` がサポートされている必要があります。 |
| `grant_type` | `authorization_code` がサポートされている必要があります。 |
| `code` | ID プロバイダーによって返される認可コード。 |

ID プロバイダーはトークン要求を受信すると、ID トークンで応答します。

```json
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store
Pragma: no-cache

{
"id_token": "eyJhbGciOiJSUzI1NiIsImtpZCI6IjFlOWdkazcifQ.ewogImlzc
    yI6ICJodHRwOi8vc2VydmVyLmV4YW1wbGUuY29tIiwKICJzdWIiOiAiMjQ4Mjg5
    NzYxMDAxIiwKICJhdWQiOiAiczZCaGRSa3F0MyIsCiAibm9uY2UiOiAibi0wUzZ
    fV3pBMk1qIiwKICJleHAiOiAxMzExMjgxOTcwLAogImlhdCI6IDEzMTEyODA5Nz
    AKfQ.ggW8hZ1EuVLuxNuuIJKX_V8a_OMXzR0EHR9R6jgdqrOOF4daGU96Sr_P6q
    Jp6IcmD3HP99Obi1PRs-cwh3LO-p146waJ8IhehcwL7F09JdijmBqkvPeB2T9CJ
    NqeGpe-gccMg4vfKjkM8FcGvnzZUN4_KSP0aAp1tOJ1zZwgjxqGByKHiOtX7Tpd
    QyHE5lcMiKPXfEIQILVq0pc_E2DzL7emopWoaoZTF_m0_N0YzFC6g6EJbOEoRoS
    K5hoDalrcvRYLSrQAZZKflyuVCyixEoV9GfNQC3_osjzw2PAithfubEEBLuVVk4
    XUVrWOLrLl0nx7RkKU8NXNHq-rvKMzqg"
}
```

ID トークンは JWT コンパクト シリアル化形式を使用する必要があり、暗号化することはできません。 ID トークンには、次のクレームが含まれている必要があります。

| 主張 | 価値 |
| --- | --- |
| `kid` | OpenID プロバイダーの `jwks_uri` 内のエントリに対応する、ID トークンの署名に使用するキーのキー識別子。 |
| `aud` | アプリケーションの登録プロセス中に取得されるクライアント ID。 |
| `iss` | OpenID Connect 構成ドキュメントの `issuer` 値でなければなりません。 |
| `exp` | ID トークンの有効期限が含まれている必要があります。 |
| `iat` | トークンが発行された時刻が含まれている必要があります。 |
| `nonce` | 認可要求に含まれる値。 |
| その他の要求 | ID トークンには、発行される検証可能な資格情報に含まれる値に関連する他のクレームが含まれている必要があります。 このセクションに、ユーザーに関する属性 (名前など) を含める必要があります。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/plan-issuance-solution"} -->
## Microsoft Entra 確認済み ID の発行ソリューションを計画する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution
- Summary: エンドツーエンドの発行ソリューションを計画する方法について説明します。

### 概要

資格情報の発行に加えて、アーキテクチャとビジネスに対するソリューションの影響が完全にわかるように、発行ソリューションを計画することが重要です。 まだ確認していない場合は、 [Microsoft Entra の検証済み ID アーキテクチャの概要](https://learn.microsoft.com/ja-jp/entra/verified-id/introduction-to-verifiable-credentials-architecture) に関する基本的な情報を確認してください。

### ガイダンスのスコープ

この記事では、検証可能な資格情報 (VC) 発行ソリューションの計画の技術的な側面について説明します。 Microsoft の検証可能な資格情報ソリューションは、World Wide Web コンソーシアム (W3C) の[検証可能な資格情報のデータ モデル 1.0](https://www.w3.org/TR/vc-data-model/) と[分散識別子 (DID) V1.0](https://www.w3.org/TR/did-core/) 標準に従っているため、Microsoft 以外のサービスと相互運用できます。 ただし、このコンテンツの例には、検証可能な資格情報の Microsoft ソリューション スタックが反映されています。

このコンテンツの対象外となるのは、発行ソリューションに固有ではないサポート技術に関する記事です。 たとえば、検証可能な資格情報の発行ソリューションでは Web サイトが使用されますが、Web サイトのデプロイ計画について詳しくは説明しません。

### ソリューションのコンポーネント

発行ソリューションの計画の一環として、発行者、ユーザー、検証者間の対話を可能にするソリューションを設計する必要があります。 次の図は、発行アーキテクチャのコンポーネントを示しています。

#### Microsoft VC 発行ソリューションのアーキテクチャ

[Image: 発行ソリューションのさまざまなコンポーネントを示す図。]

#### Microsoft Entra テナント

Microsoft Entra 検証済み ID をホストするには、Microsoft Entra テナントにアクセスする必要があります。 Microsoft Entra テナントは、ソリューションのリソース部分の ID およびアクセス管理 (IAM) コントロール プレーンを提供します。

各テナントは、マルチテナント Microsoft Entra 確認済み ID サービスを使い、分散化識別子 (DID) を持ちます。 DID により、発行者が DID に組み込まれているドメインを所有していることが証明されます。 DID は、発行者を検証するために、サブジェクトおよび検証者によって使用されます。

#### Microsoft Azure サービス

[Image: Azure サービスに焦点を当てた発行ソリューションのコンポーネントを示す図。]

Microsoft Entra 確認済み ID 発行サービスを開始すると生成される発行者キーは、**Azure Key Vault** サービスに格納されます。 このキーとメタデータを使用して、資格情報の管理操作が実行され、メッセージのセキュリティが提供されます。

各発行者は、署名、更新、回復に使用する 1 つのキー セットを所有します。 このキー セットは、生成するすべての検証可能な資格情報のすべての発行に使用されます。

**Microsoft Entra Verified ID サービス**は、資格情報のメタデータと定義 (具体的には、資格情報の規則と表示定義) を格納するために使用されます。

- 表示定義は、ホルダーのウォレットに要求を表示する方法を決定します。この定義には、ブランドやその他の要素も含まれます。 表示定義は、複数の言語にローカライズできます。 「[検証可能な資格情報をカスタマイズする方法](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)」を参照してください。
- ルールは、発行者定義モデルであり、検証可能な資格情報の必須入力について記述します。 ルールでは、信頼できる入力ソースと、VC に格納されている出力要求への入力要求のマッピングも定義されます。 ルール定義で定められた証明の種類に応じて、入力クレームは異なるプロバイダーから提供されることがあります。 入力クレームは、OIDC アイデンティティプロバイダから、id\_token\_hint から、またはウォレット内でのユーザー入力を介した発行時の自己主張クレームから取得できます。

    - **入力** – クライアントが使用するためのルール ファイル内のモデルのサブセット。 このサブセットでは、入力のセット、入力を取得する場所、検証可能な資格情報を取得するために呼び出すエンドポイントを表す必要があります。

#### Microsoft Entra 確認済み ID サービス

[Image: Microsoft Entra Verified ID サービスの図。]

Microsoft Entra 確認済み ID サービスを使用すると、構成に基づいて VC を発行したり、取り消したりすることができます。 サービス:

- 分散化識別子 (DID) をプロビジョニングします。 各発行者は、テナントごとに 1 つの DID を所有します。
- Key Vault にキー セットをプロビジョニングします。
- 発行サービスおよび Microsoft Authenticator によって使用される構成メタデータが保存されます。
- 発行者と検証者の Web フロントエンド用の REST API インターフェイスを提供します。

#### 信頼システム

[Image: アーキテクチャの信頼システムが強調表示されているスクリーンショット。]

Microsoft Entra Verified ID は現在、信頼システム DID [Web](https://w3c-ccg.github.io/did-method-web/) として Web をサポートしています。DID ドキュメントは発行者の Web サーバーでホストされています。

#### Microsoft Authenticator アプリケーション

[Image: 検証可能な資格情報ソリューションのウォレットとしてMicrosoft Authenticatorを示す図。]

Microsoft Authenticator はそのモバイル アプリケーションです。 Authenticator は、ユーザー、Microsoft Entra 確認済み ID サービス、および VC の発行に使用されるコントラクトの間の相互作用を調整します。 これは、VC の所有者が VC (VC のサブジェクトの秘密キーを含む) を保存するデジタル ウォレットとして機能します。 Authenticator は、検証対象の VC を提示するために使用されるメカニズムでもあります。

#### 発行ビジネス ロジック

[Image: 検証済み ID 発行ビジネス ロジックを示す図。]

発行ソリューションには、Web フロントエンドが含まれます。ここで、ユーザーは VC、ID ストア、その他の属性ストアを要求して、サブジェクトやその他のバックエンド サービスに関するクレームの値を取得します。

Web フロントエンドは、ディープ リンクや QR コードを生成することによって、サブジェクトのウォレットに対して発行要求を出します。 コントラクトの構成によっては、VC を作成するための要件を満たすために、他のコンポーネントが必要になる場合があります。

これらのサービスにより、Microsoft Entra 確認済み ID 発行サービスと必ずしも統合する必要のないサポート ロールが提供されます。 通常、このレイヤーには次のものが含まれます。

- **OpenID Connect (OIDC) 準拠のサービスまたはサービス** は、VC の発行に必要なid\_tokensを取得するために使用されます。 Identity Server などのカスタム ソリューションで OIDC 準拠のサービスを提供できるように、Microsoft Entra ID や Azure AD B2C などの既存の ID システムでも OIDC 準拠のサービスを提供できます。
- **属性ストア** - 属性ストアはディレクトリ サービスの外部にある可能性があり、VC を発行するために必要な属性を提供します。 たとえば、学生情報システムで、取得済みの学位に関するクレームを提供する場合があります。
- **ルックアップ、検証、課金、および資格情報の発行に必要なその他のランタイム チェックやワークフローに関するビジネス ルールを含む追加の中間層サービス**

Web フロントエンドの設定の詳細については、[検証可能な資格情報を発行するための Microsoft Entra ID の構成](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)に関するチュートリアルを参照してください。

### 資格情報の設計に関する考慮事項

特定のユース ケースにより、資格情報の設計が決まります。 ユース ケースによって以下が決まります。

- 相互運用性の要件。
- ユーザーが VC を取得するために自分の ID を証明する必要がある方法。
- 資格情報に必要なクレーム。
- 資格情報を取り消す必要がある場合。

#### 資格情報のユース ケース

Microsoft Entra 確認済み ID では、最も一般的な資格情報のユース ケースは次のとおりです。

**本人確認**: 資格情報が複数の条件に基づいて発行されます。 複数の条件には、パスポートや運転免許証などの政府発行のドキュメントの信頼性の検証、およびそのドキュメント内の情報と次のような他の情報の関連付けが含まれる場合があります。

- ユーザーの自撮り写真
- 生存性の検証

この種の資格情報は、新しい従業員、パートナー、サービス プロバイダー、学生、および本人確認が必要なその他の場合の ID オンボード シナリオに適しています。

[Image: ID 検証のユース ケースを示す図。]

**雇用/メンバーシップの証明**: ユーザーと機関の間の関係を証明するための資格情報が発行されます。 この種の資格情報は、従業員や学生に割引を提供する小売業者など、疎結合企業間アプリケーションにアクセスする場合に適しています。 VC の主な価値の 1 つはポータビリティです。発行後、ユーザーは多くのシナリオで VC を使用できます。

[Image: 雇用証明のユースケースを示す図。]

その他のユース ケースについては、[検証可能な資格情報のユース ケース (w3.org)](https://www.w3.org/TR/vc-use-cases/) に関する記事を参照してください。

#### 資格情報の相互運用性

設計プロセスの一環として、相互運用性と使用率を最大化するために、適用できる業界固有のスキーマ、名前空間、識別子を調査します。 例については、[Schema.org](https://schema.org/) および [DIF - クレームと資格情報の作業グループ](https://identity.foundation/working-groups/claims-credentials.html)に関するページを参照してください。

共通スキーマは、標準が考案されたばかりの分野です。 このような取り組みの 1 つの例として、[教育機関向けの検証可能な資格情報タスク フォース](https://github.com/w3c-ccg/vc-ed)があります。 組織の業界の新たな標準を調査し、貢献します。

#### 資格情報の種類と属性

資格情報のユース ケースを確立した後、資格情報の種類と、資格情報に含める属性を決定する必要があります。 検証者は、ユーザーが提示した VC のクレームを読み取ることができます。

検証可能な資格情報のすべてにおいて、*ルール定義*で "[type](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#rulesmodel-type)" を宣言する必要があります。 資格情報の種類によって、検証可能な資格情報のスキーマが他の資格情報と区別され、発行者と検証者の間の相互運用性が確保されます。 資格情報の種類を示すには、資格情報が満たす 1 つまたは複数の資格情報の種類を指定します。 それぞれの種類は一意の文字列です。 多くの場合、グローバルな一意性を確保するために URI が使用されます。 この場合、アドレス指定可能な URI でなくてもかまいません。 文字列として扱われます。 例として、Contoso 大学によって発行された卒業証書の資格は、次の種類が宣言されることがあります。

| **Type** | **Purpose** |
| --- | --- |
| `https://schema.org/EducationalCredential` | Contoso 大学によって発行された卒業証書に、schema.org の `EducationalCredential` オブジェクトによって定義された属性が含まれていることを宣言します。 |
| `https://schemas.ed.gov/universityDiploma2020` | Contoso 大学によって発行された卒業証書に、米国教育省によって定義された属性が含まれていることを宣言します。 |
| `https://schemas.contoso.edu/diploma2020` | Contoso 大学によって発行された卒業証書に、Contoso 大学によって定義された属性が含まれていることを宣言します。 |

シナリオに適用できる可能性のある業界固有の標準とスキーマに加えて、次の点を考慮します。

- **個人情報を最小限に抑える**: 必要最小限の個人情報でユース ケースを満たします。 たとえば、従業員と退職者に割引を提供する e コマース Web サイトで使用される VC は、名と姓のクレームのみで資格情報を提示することで実現できます。 入社日、役職、部署などの追加情報は必要ありません。
- **抽象クレームを優先する**: 詳細を最小限に抑える一方で、各クレームでニーズを満たす必要があります。 たとえば、13、21、60 といった離散的な値を持つ "ageOver" というクレームは、生年月日のクレームよりも抽象的です。
- **失効可能性を考慮した設計**: メカニズムが資格情報を見つけて失効できるようにするインデックス クレームを定義します。 コントラクトごとに定義できるインデックス クレームは 1 つのみです。 インデックス クレームの値はバックエンドに保存されず、クレーム値のハッシュのみが保存されることに注意することが重要です。 詳細については、「[以前に発行された検証可能な資格情報を失効させる](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-issuer-revoke)」を参照してください。

資格情報の属性に関するその他の考慮事項については、「[検証可能な資格情報のデータ モデル 1.0 (w3.org)](https://www.w3.org/TR/vc-data-model/)」の仕様を参照してください。

### 品質属性の計画立案

#### パフォーマンスの計画

他のソリューションと同様に、パフォーマンスについて計画する必要があります。 注目する必要がある重要な領域は、待機時間とスケーラビリティです。 リリース サイクルの初期フェーズでは、パフォーマンスを考慮する必要はありません。 ただし、発行ソリューションを導入したことにより多くの検証可能な資格情報が発行されるときは、パフォーマンス計画がソリューションの重要な部分になる可能性があります。

次のセクションでは、パフォーマンスを計画する際に考慮すべき領域について説明します。

- Microsoft Entra Verified ID 発行サービスは、西ヨーロッパ、北ヨーロッパ、米国西部 2、米国中西部、オーストラリア、日本の Azure リージョンにデプロイされます。 Microsoft Entra テナントがヨーロッパ内に存在する場合、Microsoft Entra 確認済み ID サービスもヨーロッパに配置されます。
- 待機時間を制限するには、前に選択したリージョンに発行フロントエンド Web サイトとキー コンテナーをデプロイします。

スループットに基づくモデル:

- 発行者サービスは、[Azure Key Vault サービスの制限](https://learn.microsoft.com/ja-jp/azure/key-vault/general/service-limits)の対象です。
- Azure Key Vault の場合、各 VC 発行には次の 3 つの署名操作が関係します。

    - ウェブサイトからの発行要求用に1つ
    - 作成される VC に対して 1 つ
    - 契約書ダウンロード用の1つ
- 調整を制御することはできません。ただし、 [Azure Key Vault の調整ガイダンスを確認してください](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview-throttling)。
- VC の大規模なロールアウトとオンボードを計画している場合は、制限を超えないようにするために、VC の作成をバッチ処理することを検討してください。

パフォーマンスの計画の一環として、ソリューションのパフォーマンスをよりよく理解するために監視する対象を決定します。 VC 発行の監視戦略を定義するときに、アプリケーション レベルの Web サイト監視に加えて、次の点を考慮してください。

スケーラビリティについては、以下の項目のメトリックを実装することを検討してください。

- 発行プロセスの論理フェーズを定義します。 次に例を示します。
- 最初の要求
- QR コードまたはディープ リンクの提供
- 属性の参照
- Microsoft Entra 確認済み ID 発行サービスの呼び出し
- 認証情報の発行
- フェーズに基づいてメトリックを定義します。

    - 要求の総数 (量)
    - 時間単位あたりの要求数 (スループット)
    - 消費時間 (待機時間)
- 以下のリンクを使って Azure Key Vault を監視します。

    - [Azure Key Vault の監視とアラート](https://learn.microsoft.com/ja-jp/azure/key-vault/general/alert)
- ビジネス ロジック層に使用されるコンポーネントを監視します。

#### 信頼性の計画

信頼性を計画するには:

- 可用性と冗長性の目標を定義した後、次のガイドを使用して目標を達成する方法を理解します。

    - [Azure Key Vault の可用性と冗長性 - Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/disaster-recovery-guidance)
- フロントエンドおよびビジネス層では、ソリューションは無数の方法で実現できます。 他のソリューションと同様に、識別された依存関係について、依存関係の回復性を確保し、監視できるようにします。

めったに起こりませんが、Microsoft Entra 確認済み ID 発行サービスと Azure Key Vault サービスが使用できなくなった場合、ソリューション全体が使用できなくなります。

#### コンプライアンスの計画

組織には、業界、トランザクションの種類、または運用する国/リージョンに関連する特定のコンプライアンス ニーズがある場合があります。

**データ所在地**: Microsoft Entra Verified ID発行サービスは、Azure リージョンのサブセットにデプロイされます。 このサービスは、コンピューティング機能のためにのみ使用されます。 検証可能な資格情報の値は、Microsoft システムには格納されません。 ただし、発行プロセスの一環として、VC の発行時に個人データが送信され、使用されます。 VC サービスを使用しても、データ所在地の要件には影響しません。 ID 検証の一環として個人情報を保存する場合は、コンプライアンス要件を満たす方法とリージョンで保存してください。 Azure 関連のガイダンスについては、 [Microsoft セキュリティ センター](https://www.microsoft.com/trust-center/product-overview?msockid=2ce50c5bc6a76e4f228818f9c7c66f79)を参照してください。

**資格情報の取り消し**: 組織が資格情報を取り消す必要があるかどうかを判断します。 たとえば、従業員が退職するとき、管理者は資格情報を取り消す必要がある場合があります。 詳細については、「[以前に発行された検証可能な資格情報を失効させる](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-issuer-revoke)」を参照してください。

**資格情報の期限切れ**: 資格情報の有効期限を確認します。 たとえば、運転免許証を所持していることの証明として VC を発行した場合、数年後に有効期限切れになる可能性があります。 他の VC では、ユーザーが定期的に VC を更新するのに戻ってくるように、有効期間を短くすることができます。

### 運用を計画する

運用を計画する場合、トラブルシューティング、レポート作成、サポートするさまざまな顧客の識別に使用するスキーマを作成することが重要です。 さらに、運用チームが VC 取り消しの実行を担当する場合は、そのプロセスを定義する必要があります。 プロセスの各ステップを関連付ける必要があります。これにより、どのログ エントリを一意の各発行要求に関連付けることができるか特定できます。 監査の場合は、資格情報の発行の各試行を個別にキャプチャします。 具体的には:

- 顧客とサポート エンジニアが必要に応じて参照できる一意のトランザクション ID を生成します。
- Azure Key Vault トランザクションのログを、ソリューションの発行部分のトランザクション ID に関連付けるメカニズムを考案します。
- 複数の顧客に代わって VC を発行する ID 検証サービスの場合は、顧客向けレポートと課金のために、顧客またはコントラクトの ID によって監視および軽減措置を行います。
- 複数の顧客に代わって VC を発行する ID 検証サービスの場合は、顧客向けレポートと課金、監視、および軽減措置のために、顧客またはコントラクトの ID を使います。

### セキュリティの計画

セキュリティに重点を置いた設計上の考慮事項の一環として、次の点を考慮してください。

- キー管理:

    - VC 発行専用の Key Vault を作成します。 Azure Key Vault のアクセス許可を Microsoft Entra 確認済み ID 発行サービス、および発行サービス フロントエンド Web サイトのサービス プリンシパルに制限します。
    - Azure Key Vault を権限が高いシステムとして扱います - Azure Key Vault により資格情報が顧客に発行されます。 Azure Key Vault サービスに対する永続的なアクセス許可を持つ人間の ID は必要ありません。 管理者は、Key Vault への Just-In-Time アクセスのみを持つ必要があります。 Azure Key Vault の使用に関するその他のベスト プラクティスについては、「[Key Vault 用の Azure セキュリティ ベースライン](https://learn.microsoft.com/ja-jp/security/benchmark/azure/baselines/key-vault-security-baseline)」を参照してください。
- 発行用フロントエンドWebサイトを表すサービスプリンシパルの場合:

    - Azure Key Vault へのアクセスを承認する専用のサービス プリンシパルを定義します。 Web サイトが Azure 上にある場合は、 [Azure マネージド ID を使用します](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)。
    - Web サイトを表すサービス プリンシパルとユーザーを 1 つの信頼境界として扱います。 複数の Web サイトを作成できますが、発行ソリューションに設定されるキーは 1 つのみです。

セキュリティ ログと監視について、以下の項目を推奨します。

- 資格情報の発行操作、キーの抽出試行、アクセス許可の変更を追跡するため、および構成の変更を監視し、アラートを送信するために、Azure Key Vault のログとアラートを有効にします。 詳細については、「[Key Vault のログ記録を有効にする方法](https://learn.microsoft.com/ja-jp/azure/key-vault/general/howto-logging)」を参照してください。
- 長期保有のため、[Microsoft Sentinel](https://azure.microsoft.com/services/azure-sentinel) などのセキュリティ情報イベント管理 (SIEM) システムにログをアーカイブします。
- 以下を使用してスプーフィングのリスクを軽減します。

    - 顧客が発行者のブランドを識別するのに役立つ DNS 確認。
    - エンド ユーザーにわかりやすいドメイン名。
    - エンド ユーザーが認める信頼できるブランド。
- 分散型サービス拒否 (DDOS) と Key Vault リソース枯渇のリスクを軽減します。 VC 発行要求をトリガーするすべての要求は、サービス制限に加算される Key Vault 署名操作を生成します。 発行要求を生成する前に、認証または CAPTCHA を組み込むことにより、トラフィックを保護することをお勧めします。

Azure 環境の管理のガイダンスについて、[Microsoft クラウド セキュリティ ベンチマーク](https://learn.microsoft.com/ja-jp/security/benchmark/azure/)と [Azure Microsoft Entra ID を使用した Azure 環境のセキュリティ保護](https://aka.ms/AzureADSecuredAzure)に関する記事を確認することをお勧めします。 これらのガイドでは、Azure Key Vault、Azure Storage、Web サイト、その他の Azure 関連のサービスや機能など、基になる Azure リソースを管理するためのベスト プラクティスを提供しています。

### その他の考慮事項

POC を完了した後、生成されたすべての情報とドキュメントを収集し、発行者の構成を破棄することを検討します。

Key Vault の実装と操作について詳しくは、「[Key Vault を使用するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/azure/key-vault/general/best-practices)」を参照してください。 Microsoft Entra ID を使用した Microsoft Entra テナントのセキュリティ保護の詳細については、「 [委任された管理と分離された環境の概要](https://aka.ms/AzureADSecuredAzure)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/plan-verification-solution"} -->
## Microsoft Entra Verified ID 検証ソリューションを計画する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution
- Summary: 検証ソリューションを計画および設計するための基本的な情報について説明します。

### 概要

Microsoft の Microsoft Entra Verified ID (Microsoft Entra VC) サービスを使用すると、信頼境界を広げずにユーザー ID の証明を信頼できます。 Microsoft Entra VC では、アカウントを作成するか、別の ID プロバイダーとフェデレーションします。 ソリューションが検証可能な資格情報を使用して検証交換を実装すると、アプリケーションは特定のドメインにバインドされていない資格情報を要求できます。 この方法により、大規模な資格情報の要求と検証が簡単になります。

まだ確認していない場合は、 [Microsoft Entra の検証済み ID アーキテクチャの概要を](https://learn.microsoft.com/ja-jp/entra/verified-id/introduction-to-verifiable-credentials-architecture)確認してください。 Microsoft [Entra の検証済み ID 発行ソリューションの計画](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution)についても確認します。

### ガイダンスの範囲

このコンテンツでは、Microsoft 製品とサービスを使用した検証可能な資格情報検証ソリューションの計画に関する技術的な側面について説明します。 このソリューションは、現在 DID Web がサポートされている信頼システムとインターフェイスします。 DID Web は、一元化された公開キー インフラストラクチャです。

検証ソリューションに固有ではないテクノロジのサポートは範囲外です。 たとえば、Web サイトは検証可能な資格情報検証ソリューションで使用されますが、Web サイトのデプロイの計画については詳しく説明しません。

検証ソリューションを計画するときは、追加または変更されるビジネス機能を検討する必要があります。 また、再利用できる IT 機能と、ソリューションを作成するために追加する必要がある機能も考慮する必要があります。 また、ビジネス プロセスに関与するユーザーと、ソリューションのエンド ユーザーとスタッフをサポートするユーザーに必要なトレーニングについても検討します。 これらのトピックについては、このコンテンツでは取り上げません。 詳細については、 [Microsoft Azure Well-Architected Framework](https://learn.microsoft.com/ja-jp/azure/well-architected/) を参照してください。

### ソリューションのコンポーネント

検証ソリューションの計画の一環として、検証者、サブジェクト、発行者の間の対話を有効にする必要があります。 この記事では、証明書利用者と検証者という用語を同じ意味で使用します。 次の図は、検証アーキテクチャのコンポーネントを示しています。

[Image: 検証ソリューションのコンポーネントの図。]

#### Microsoft Entra Verified ID サービス

検証ツール ソリューションのコンテキストでは、Microsoft Entra Verified ID サービスは、ソリューションの Microsoft コンポーネントと信頼システムの間のインターフェイスです。 サービスはキー セットを Key Vault にプロビジョニングし、分散型識別子 (DID) をプロビジョニングします。

#### Microsoft Entra テナント

このサービスには、ソリューションの一部である Azure リソースの ID およびアクセス管理 (IAM) コントロール プレーンを提供する Microsoft Entra テナントが必要です。 各 Microsoft Entra テナントは、マルチテナント Microsoft Entra Verified ID サービスを使用し、検証ツールを表す 1 つの DID ドキュメントを発行します。 検証サービスを使用する証明書利用者が複数ある場合、それらはすべて同じ検証ツール DID を使用します。 検証ツール DID は公開キーへのポインターを提供します。これにより、サブジェクトと発行者は証明書利用者からのメッセージを検証できます。

#### Azure Key Vault

[Image: Azure Key Vault が強調表示されている検証ソリューションのコンポーネントの図。]

Azure Key Vault サービスには検証ツール キーが格納されます。これは、Microsoft Entra Verified ID 発行サービスを有効にすると生成されます。 キーは、メッセージセキュリティを提供するために使用されます。 各検証ツールには、VC の署名、更新、回復に使用される 1 つのキー セットがあります。 検証済み ID では、検証要求を行うたびにこのキー セットが使用されます。 Microsoft キー セットでは現在、SECP256k1楕円曲線暗号 (ECC) が使用されています。 より広範な DID コミュニティで採用されている他の暗号化署名スキーマも評価されています。

#### サービス API の要求

[Image: 要求サービス API が強調表示されている検証ソリューションのコンポーネントの図。]

アプリケーション プログラミング インターフェイス (API) は、検証操作を実行するソリューションのコンポーネント間の相互作用を抽象化する方法を開発者に提供します。

#### 信頼システム

[Image: 信頼システムが強調表示されている検証ソリューションのコンポーネントの図。]

Microsoft Entra Verified ID は現在、[DID Web](https://w3c-ccg.github.io/did-method-web/) を信頼システムとしてサポートしています。DID ドキュメントは発行者のWebサーバーにホストされています。

#### Microsoft Authenticator アプリケーション

[Image: Microsoft Authenticator アプリケーションが強調表示されている検証ソリューションのコンポーネントの図。]

**Microsoft Authenticator** はモバイル アプリケーションです。 **Authenticator** は、ユーザー、Microsoft Entra VC サービス、および VC の発行に使用されるコントラクト間の相互作用を調整します。 VC のサブジェクトの秘密キーを含め、VC の所有者が VC を格納するデジタル ウォレットとして機能します。 **認証システム** は、検証用に VC を提示するために使用されるメカニズムでもあります。

#### 信頼当事者 (RP)

[Image: 証明書利用者コンポーネントが強調表示されている検証ソリューションのコンポーネントの図。]

##### Web フロントエンド

証明書利用者 Web フロントエンドでは、要求サービス API を使用して、対象者のウォレットで使用されるディープ リンクまたは QR コードが生成されることにより、VC が検証されます。 シナリオによっては、フロントエンドをパブリックにアクセスできる Web サイトまたは内部 Web サイトにして、検証を必要とするエンド ユーザー エクスペリエンスを有効にすることができます。 ただし、ウォレットがアクセスするエンドポイントにはパブリックにアクセスできる必要があります。 具体的には、特定の要求パラメーターを使用してウォレットへのリダイレクトを制御します。

##### ビジネス ロジック

新しいロジックを作成したり、パーティーに固有の既存のロジックを使用したり、そのロジックを VC の提示で強化することができます。

### シナリオ固有の設計

特定のユース ケースを満たす設計の例を次に示します。 1 つ目は、新しい従業員のオンボードに関連する時間、コスト、リスクを削減するために使用されるアカウント オンボーディングです。 2 つ目はアカウントの回復です。これにより、エンド ユーザーはセルフサービス メカニズムを使用してアカウントを回復またはロック解除できます。 3 つ目は、価値の高いアプリケーションとリソースにアクセスすることです。特に、企業間のユース ケースでは、他の会社で働くユーザーにアクセス権が付与されます。

#### アカウントの導入

検証可能な資格情報を使用すると、一部の人間の対話を置き換えることで、オンボードを高速化できます。 VC を使用して、従業員、学生、市民、またはその他のユーザーがサービスにアクセスできるようにオンボードできます。 たとえば、従業員が中央オフィスに移動して従業員バッジをアクティブ化する必要があるのではなく、VC を使用して ID を確認し、リモートで配信されるバッジをアクティブ化できます。 市民が政府のサービスにアクセスするために受け取り、使用しなければならないコードを使うのではなく、VC を使って身元を証明すればアクセスが得られます。

[Image: アカウントのオンボード シナリオを示す図。]

##### その他の要素

**オンボード ポータル**: VC のプレゼンテーションと検証の要求サービス API 呼び出しと、アカウントをオンボードするためのロジックを調整する Web フロント エンド。

**カスタム ロジック/ワークフロー**: ユーザー アカウントを更新する前と後に組織固有の手順を持つ特定のロジック。 たとえば、承認ワークフロー、その他の検証、ログ記録、通知などがあります。

**ターゲット ID システム**: オンボード ポータルがサブジェクトのオンボード中に操作する必要がある組織固有の ID リポジトリ。 統合するシステムは、VC 検証でオンボードする ID の種類に基づいて決定されます。 オンボードの ID 検証の一般的なシナリオは次のとおりです。

- Microsoft Entra ID が API を使用して企業間 (B2B) の招待を発行したり、パッケージへのエンタイトルメント管理の割り当てを発行したりするためにオンボードする外部 ID。
- 従業員 ID。一元化された ID システムでは、人事 (HR) システムを通じて既にオンボードされています。 この場合、ID 検証は、人事ワークフローの既存のステージの一部として統合される可能性があります。

##### 設計に関する考慮事項

- **発行者**: アカウントのオンボードは、VC の発行者として外部 ID 証明サービスに適しています。 オンボーディングのチェックの例としては、ライブネス チェック、政府発行のドキュメント検証、住所、電話番号の確認などがあります。
- **VC 属性の格納**: 可能な場合は、アプリ固有のストアに VC の属性を格納しないでください。 個人データには特に注意してください。 アプリケーション内の特定のフローでこの情報が必要な場合は、要求時に要求を取得するように VC に依頼することを検討してください。
- **バックエンド システムとの VC 属性の相関関係**: VC の属性を発行者と定義する場合は、ユーザーが VC を提示した後にバックエンド システムの情報を関連付けるメカニズムを確立します。 通常、このメカニズムでは、RP のコンテキストで、受信した要求と組み合わせて、期限付きの一意の識別子が使用されます。 いくつかの例:

    - **新入社員**: HR ワークフローが ID 証明が必要な時点に達すると、RP は、期限付きの一意識別子を持つリンクを生成できます。 RP はその後、人事システム上の候補者の電子メール アドレスに送信します。 この一意識別子は、VC 検証要求からの firstName、lastName などの情報を HR レコードまたは基になるデータに関連付けるために十分である必要があります。 VC の属性を使用して、人事システムのユーザー属性を完成させたり、従業員に関するユーザー属性の精度を検証したりすることができます。
    - **外部 ID** - 招待: 外部ユーザーがターゲット システムに招待されると、RP は招待トランザクションを表す一意の識別子を持つリンクを生成できます。 このリンクは、外部ユーザーのメール アドレスに送信できます。 この一意識別子は、VC 検証要求を招待レコードまたは基になるデータに関連付け、プロビジョニング ワークフローを続行するのに十分である必要があります。 VC の属性を使用して、外部ユーザー属性を検証または完了できます。
    - **外部 ID** - セルフサービス: 外部 ID がセルフサービス (B2C アプリケーションなど) を使用してターゲット システムにサインアップする場合、VC の属性を使用してユーザー アカウントの初期属性を設定できます。 VC 属性を使用して、プロファイルが既に存在するかどうかを確認することもできます。
- **ターゲット ID システムとの対話**: Web フロントエンドとターゲット ID システム間のサービス間通信は、アカウントを作成できるため、高い特権を持つシステムとしてセキュリティで保護する必要があります。 Web フロントエンドに、可能な限り最小限の特権ロールを付与します。 いくつかの例を次に示します。

    - Microsoft Entra ID で新しいユーザーを作成するには、RP Web サイトで、ユーザーの作成に `User.ReadWrite.All` の MS Graph スコープが付与されているサービス プリンシパルと、認証方法をリセットするスコープ `UserAuthenticationMethod.ReadWrite.All` を使用できます。
    - B2B コラボレーションを使用してユーザーを Microsoft Entra ID に招待するために、RP Web サイトでは、招待を作成するために `User.Invite.All` の MS Graph スコープが付与されているサービス プリンシパルを使用できます。
    - RP が Azure で実行されている場合は、マネージド ID を使用して Microsoft Graph を呼び出します。 マネージド ID を使用すると、コードまたは構成ファイルでサービス プリンシパルの資格情報を管理するリスクが排除されます。 マネージド ID の詳細については、Azure リソースのマネージド ID の [に関するページを参照してください。](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)

#### 組織内の価値の高いアプリケーションへのアクセス

検証可能な資格情報は、組織内の機密性の高いアプリケーションにアクセスするための他の証拠として使用できます。 たとえば、VC を使用して、認定などの特定の条件を達成することに基づいて、従業員に基幹業務アプリケーションへのアクセスを提供することもできます。

[Image: 他の要素を含む検証ソリューションのコンポーネントの図。]

##### その他の要素

**信頼された当事者の Web フロントエンド** は、ビジネス要件に基づいて、VC の提示と検証のための要求サービス API 呼び出しを通じて拡張されるアプリケーションの Web フロントエンドです。

**ユーザー アクセス承認ロジック** は、ユーザー アクセスを承認するアプリケーションのロジック 層です。 VC 内のユーザー属性を使用して承認の決定を行う機能が強化されています。

**その他のバックエンド サービスと依存関係**: アプリケーションの残りのロジックを表します。通常は、VC を介した ID 証明の組み込みによって変更されません。

##### 設計に関する考慮事項

- **目標**: シナリオの目標によって、必要な資格情報と発行者の種類が決まります。 一般的なシナリオは次のとおりです。

    - **承認**: このシナリオでは、ユーザーは VC を提示して承認を決定します。トレーニングの完了の証明または特定の認定を保持するように設計された VC は、このシナリオに適しています。 VC 属性には、承認の決定と監査に役立つきめ細かい情報が含まれている必要があります。 たとえば、VC は、個人がトレーニングされ、機密性の高い金融アプリにアクセスできることを証明するために使用されます。 アプリ ロジックでは、部門の要求できめ細かい承認を確認し、監査目的で従業員 ID を使用できます。
    - **本人確認**の確認: このシナリオでは、最初にオンボードしたのと同じ人物が実際に価値の高いアプリケーションにアクセスしようとしていることを確認します。 本人確認発行者からの証明書が理想的です。 アプリケーション ロジックでは、VC の属性がアプリケーションにログインしたユーザーと一致していることを検証する必要があります。
- **失効の確認**: VC を使用して機密性の高いリソースにアクセスする場合は、元の発行者で VC の状態を確認し、取り消された VC のアクセスを拒否するのが一般的です。 発行者を使用する場合は、シナリオの設計の一環として、失効について明示的に説明してください。
- **ユーザー エクスペリエンス**: VC を使用して機密性の高いリソースにアクセスする場合は、2 つのパターンを考慮できます。

    - **ステップアップ認証**: ユーザーは、既存の認証メカニズムを使用してアプリケーションとのセッションを開始します。 ユーザーは、ビジネス ワークフローの承認など、アプリケーション内の特定の価値の高い操作に VC を提示する必要があります。 これは、このような価値の高い操作がアプリケーション フロー内で識別および更新が容易なシナリオに適しています。
    - **セッション確立**: ユーザーは、アプリケーションとのセッション開始の一環として VC を提示する必要があります。 VC の提示は、アプリケーション全体の性質が高い価値がある場合に適しています。

#### 組織の境界外のアプリケーションへのアクセス

検証可能な資格情報は、別の組織のメンバーシップや雇用関係に基づいて、アクセス権や特典を付与したい依存者によっても使用できます。 たとえば、eコマース ポータルでは、特定の会社の従業員、特定の機関の学生などに割引などの特典を提供できます。

検証可能な資格情報の分散型の性質により、フェデレーション関係を確立せずにこのシナリオが可能になります。

[Image: 信頼境界の外部からアクセスが行われていることを示す検証ソリューションのコンポーネントの図。]

##### その他の要素

**証明書利用者 Web フロントエンド**: これは、ビジネス要件に基づいて、VC のプレゼンテーションと検証のために要求サービス API 呼び出しによって強化されたアプリケーションの Web フロントエンドです。

**ユーザー アクセス承認ロジック**: ユーザー アクセスを承認し、VC 内のユーザー属性を使用して承認を決定するように拡張されたアプリケーションのロジック 層。

**その他のバックエンド サービスと依存関係**: アプリケーションの残りのロジックを表します。通常は、VC を介した ID 証明の組み込みによって変更されません。

##### 設計に関する考慮事項

- **目標**: シナリオの目標によって、必要な資格情報と発行者の種類が決まります。 一般的なシナリオは次のとおりです。

    - **認証**: このシナリオでは、雇用または特定の組織との関係を証明するために、ユーザーが VC を所有している必要があります。 この場合、ターゲット組織によって発行された VC を受け入れるように RP を構成する必要があります。
    - **承認**: アプリケーションの要件に基づいて、アプリケーションは、きめ細かな承認の決定と監査のために VC 属性を使用する場合があります。 たとえば、eコマース Web サイトが特定の場所にある組織の従業員に割引を提供している場合、VC の国/地域要求に基づいて割引の適格性を検証できます (存在する場合)。
- **失効の確認**: VC を使用して機密性の高いリソースにアクセスする場合は、元の発行者で VC の状態を確認し、取り消された VC のアクセスを拒否するのが一般的です。 発行者を使用する場合は、シナリオの設計の一環として、失効について明示的に説明してください。
- **ユーザー エクスペリエンス**: ユーザーは、アプリケーションとのセッション開始の一環として VC を提示できます。通常、アプリケーションは、ユーザーが VC を持っていない場合に対応するために、セッションを開始する別の方法も提供します。

#### アカウントの回復

検証可能な資格情報は、アカウント回復のアプローチとして使用できます。 たとえば、ユーザーが自分のアカウントを回復する必要がある場合、次の図に示すように MS Graph API を呼び出して、VC を提示し、Microsoft Entra 資格情報のリセットを開始する必要がある Web サイトにアクセスできます。

手記

このセクションで説明するシナリオは Microsoft Entra アカウントの回復に固有のものですが、この方法を使用して他のシステムのアカウントを回復することもできます。

[Image: アカウント回復シナリオを示す検証ソリューションのコンポーネントの図。]

##### その他の要素

**アカウント ポータル**: VC のプレゼンテーションと検証の API 呼び出しを調整する Web フロントエンド。 このオーケストレーションには、Microsoft Entra ID のアカウントを回復するための Microsoft Graph 呼び出しを含めることができます。

**カスタム ロジックまたはワークフロー**: ユーザー アカウントの更新前後の組織固有の手順を使用したロジック。 カスタム ロジックには、承認ワークフロー、その他の検証、ログ記録、通知などが含まれる場合があります。

**Microsoft Graph**: アカウントの回復を実行するために使用される Microsoft Entra データにアクセスするために、表現状態転送 (REST) API とクライアント ライブラリを公開します。

**Microsoft Entra enterprise ディレクトリ**: アカウント ポータルを使用して作成または更新されるアカウントを含む Microsoft Entra テナント。

##### 設計に関する考慮事項

**VC 属性と Microsoft Entra ID の相関関係**: 発行者と共同で VC の属性を定義する場合は、ユーザーを識別するクレームに同意していることを確認します。 たとえば、ID 検証プロバイダー (IDV) が従業員のオンボード前に ID を検証する場合は、発行された VC に内部システムと照合できるクレームが含まれていることを確認します。 このような要求は、電話番号、住所、または生年月日である可能性があります。 RP は、ソーシャル セキュリティ番号 (SSN) の最後の 4 桁など、このプロセスの一環として VC に見つからない情報を要求できます。

**既存の Microsoft Entra 資格情報リセット機能を備えた VC の役割**: Microsoft Entra ID には、セルフサービス パスワード リセット (SSPR) 機能が組み込まれています。 検証可能な資格情報を使用すると、ユーザーが SSPR メソッドにアクセスできない場合や制御が失われた場合に回復する別の方法を提供できます。 ユーザーがコンピューターとモバイルの両方を失ったシナリオでは、ユーザーは ID 証明発行者から VC を再び受け取り、それを提示してアカウントをリモートで回復できます。

同様に、VC を使用して、ユーザーがパスワードなしで MFA 認証方法をリセットできる一時的なアクセス パスを生成できます。

**承認**: 資格情報の回復に進む前に RP がチェックするセキュリティ グループなどの承認メカニズムを作成します。 たとえば、特定のグループ内のユーザーのみが VC を使用してアカウントを回復できる可能性があります。

**Microsoft Entra ID**との対話: Web フロント エンドと Microsoft Entra ID の間のサービス間通信は、従業員の資格情報をリセットできるため、高い特権を持つシステムとしてセキュリティで保護する必要があります。 Web フロントエンドに、可能な限り最小限の特権ロールを付与します。 いくつかの例を次に示します。

- 認証方法をリセットするための MS Graph スコープの `UserAuthenticationMethod.ReadWrite.All` を付与されたサービス プリンシパルを使用するための機能を、RP Web サイトに与えます。 `User.ReadWrite.All`を付与しないでください。これにより、ユーザーを作成および削除できます。
- RP が Azure で実行されている場合は、マネージド ID を使用して Microsoft Graph を呼び出します。 マネージド ID は、コード または構成ファイル内のサービス プリンシパル資格情報の管理に関するリスクを排除します。 詳細については、Azure リソースのマネージド ID の [に関するページを参照してください。](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)

### ID 管理の計画

信頼を委ねる第三者に VC (検証可能な証明書) を組み込む際の IAM に関する考慮事項は次の通りです。 依頼者は通常、アプリケーションです。

#### 認証

- VC の対象は人間である必要があります。
- 人間はウォレットに VC を持っており、対話形式で VC を提示する必要があります。 on-behalf-of などの非対話型フローはサポートされていません。

#### 認可

- VC のプレゼンテーションが成功すれば、それ自体が大まかな承認ゲートとして機能すると見なすことができます。 VC 属性は、きめ細かい承認決定にも使用できます。
- 期限切れの VC がアプリケーションで意味を持っているかどうかを判断します。その場合は、承認チェックの一環として VC の `exp` 要求 (有効期限) の値を確認します。 有効期限が関係しない例の 1 つは、対象が 18 より古いかどうかを検証するために、運転免許証などの政府発行のドキュメントを要求することです。 VC の有効期限が切れている場合でも、生年月日の請求は有効です。
- 取り消された VC が承認決定に意味があるかどうかを判断します。

    - 関連がない場合は、呼び出しをスキップして状態 API を確認します (既定ではオンになっています)。
    - 関連する場合は、アプリケーションで例外の適切な処理を追加します。

#### ユーザー プロファイル

提示された VC の情報を使用して、ユーザー プロファイルを作成できます。 属性を使用してプロファイルを構築する場合は、次の点を考慮してください。

- VC が発行されると、発行時点の属性のスナップショットが含まれます。 VC は有効期間が長い場合があり、プロファイルの一部として使用するのに十分に新しいと見なせる属性をどのくらいまで受け入れるかを決定する必要があります。
- 被験者がRPとのセッションを開始するたびにVCを提示する必要がある場合は、VC提示の出力を使用して、属性を持つ一時的なユーザープロファイルを作成することを検討してください。 非永続的なユーザー プロファイルは、保存時のユーザー プロパティの格納に関連するプライバシー リスクを軽減するのに役立ちます。 アプリケーションでは、サブジェクトの属性をローカルに保存することが必要な場合があります。 その場合は、アプリケーションに必要な要求のみを保存します。 VC 全体を保存しないでください。
- アプリケーションで永続的なユーザー プロファイル ストアが必要な場合:

    - `sub` 要求をユーザーの不変識別子として使用することを検討してください。 これは、特定のサブジェクト/RP ペアに対して定数を持つ不透明な一意の属性です。
    - アプリケーションからユーザー プロファイルをプロビジョニング解除するメカニズムを定義します。 Microsoft Entra Verified ID システムの分散型の性質により、アプリケーション ユーザー プロビジョニングライフサイクルはありません。
    - VC トークンに返された個人データ要求を格納しないでください。
    - 信頼パーティのロジックに必要なクレームのみを格納します。

### パフォーマンスの計画

他のソリューションと同様に、パフォーマンスを計画する必要があります。 フォーカス領域には、待機時間、スループット、スケーラビリティが含まれます。 リリース サイクルの初期段階では、パフォーマンスは問題になりません。 ただし、ソリューションを導入すると、検証可能な資格情報が多数検証される場合、パフォーマンス計画がソリューションの重要な部分になる可能性があります。

パフォーマンスを計画する際に考慮すべき領域を次に示します。

- Microsoft Entra Verified ID 発行サービスは、西ヨーロッパ、北ヨーロッパ、米国西部 2、および米国中西部の Azure リージョンにデプロイされます。 待機時間を制限するには、最も近いリージョンに検証フロントエンド (Web サイト) とキー コンテナーをデプロイします。
- スループットに基づくモデル:

    - VC 検証容量は [Azure Key Vault サービスの制限](https://learn.microsoft.com/ja-jp/azure/key-vault/general/service-limits)に従います。
    - VC の各検証には、1 つの Key Vault 署名操作が必要です。
    - 調整を制御することはできません。ただし、調整がパフォーマンスに与える影響を理解するには、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview-throttling) の調整ガイダンスを確認してください。

### 信頼性の計画

高可用性とディザスター リカバリーを最適に計画するには、次の点を考慮してください。

- Microsoft Entra Verified ID サービスは、西ヨーロッパ、北ヨーロッパ、米国西部 2、および米国中西部、オーストラリア、日本の Azure リージョンにデプロイされます。 サポート Web サーバーとサポート アプリケーションを、特に検証トラフィックの大部分が発生することが予想されるリージョンのいずれかにデプロイすることを検討してください。
- 可用性と冗長性の目標を設計する際には、[Azure Key Vault の可用性と冗長性に関するベストプラクティスを確認して組み込みます](https://learn.microsoft.com/ja-jp/azure/key-vault/general/disaster-recovery-guidance)。

### セキュリティの計画

セキュリティを設計する際は、次の点を考慮してください。

- 1 つのテナント内のすべての証明書利用者 (RP) は、同じ DID を共有するため、同じ信頼境界を持っています。
- Key Vault にアクセスする Web サイトの専用サービス プリンシパルを定義します。
- Key Vault を使用して秘密キーを使用してメッセージに署名するためのアクセス許可を持つのは、Microsoft Entra Verified ID サービスと Web サイト サービス プリンシパルだけです。
- Key Vault に人間の ID 管理アクセス許可を割り当てないでください。 Key Vault のベスト プラクティスの詳細については、「[Key Vault](https://learn.microsoft.com/ja-jp/security/benchmark/azure/baselines/key-vault-security-baseline)の Azure セキュリティ ベースライン」を参照してください。
- ソリューションに関連するサポートサービスを管理するためのベストプラクティスについては、[の「Microsoft Entra ID](https://azure.microsoft.com/resources/securing-azure-environments-with-azure-active-directory/) を使用した Azure 環境のセキュリティ保護」のレビューをご覧ください。
- スプーフィングのリスクを軽減するには、次の方法を使用します。

    - 顧客が発行者のブランドを識別するのに役立つ DNS 検証を実装する。
    - エンド ユーザーにとって意味のあるドメインを使用します。
- 分散型サービス拒否 (DDOS) と Key Vault のリソース調整リスクを軽減します。 VC プレゼンテーション要求ごとに、Key Vault の署名操作が実行され、その結果がサービスの制限に積み上げられます。 発行要求を生成する前に、代替認証または captcha を組み込んでトラフィックを保護します。

### 運用の計画

操作を計画するときは、監査の一環として資格情報検証の各試行をキャプチャします。 この情報は、監査とトラブルシューティングに使用します。 さらに、必要に応じて顧客とサポート エンジニアが参照できる一意のトランザクション識別子 (ID) を生成することを検討してください。

運用計画の一環として、次の監視を検討してください。

- **スケーラビリティのために**:

    - アプリケーションのエンドツーエンドのセキュリティ メトリックの一部として、失敗した VC 検証を監視します。
    - 資格情報の検証のエンド ツー エンドの待機時間を監視します。
- **信頼性と依存関係に関して**:

    - 検証ソリューションで使用される基になる依存関係を監視します。
    - [Azure Key Vault の監視とアラート](https://learn.microsoft.com/ja-jp/azure/key-vault/general/alert)に関する記事に従います。
- **セキュリティに関して**:

    - Key Vault のログ記録を有効にして、署名操作を追跡し、構成の変更を監視してアラートを生成します。 詳細については、「[Key Vault のログ記録](https://learn.microsoft.com/ja-jp/azure/key-vault/general/howto-logging) を有効にする方法」を参照してください。
    - セキュリティ情報およびイベント管理 (SIEM) システム、例えば Microsoft Sentinelなどでログをアーカイブし、長期間の保存を確保します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/presentation-request-api"} -->
## Request Service REST API の検証要求を指定する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api
- Summary: 検証可能な資格情報でプレゼンテーション要求を開始する方法について説明します。

### 概要

Microsoft Entra 確認済み ID には、要求サービス REST API が含まれます。 この API を使用すると、資格情報を発行して検証できます。 この記事では、提示要求のための Request Service REST API を指定します。 提示要求を使用すると、ユーザーに検証可能な資格情報の提示を求め、その資格情報を検証することができます。 別の記事では、[要求サービス REST API を呼び出す方法](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api)について説明します。

### HTTP 要求

Request Service REST API の提示要求では、次の HTTP メソッドがサポートされています。

| メソッド | メモ |
| --- | --- |
| 投稿 | この記事で指定されているように、JSON ペイロードを使用します。 |

Request Service REST API の提示要求では、次の HTTP ヘッダーが必要です。

| 名前 | 値 |
| --- | --- |
| `Authorization` | アクセス トークンをベアラー トークンとして HTTP 要求の Authorization ヘッダーにアタッチします。 たとえば、「 `Authorization: Bearer <token>` 」のように入力します。 |
| `Content-Type` | `application/json` |

Request Service REST API に対する HTTP POST 要求を作成します。 `tenantId`は、`access_token`の要求として存在するため、URL に必要なくなりました。

```http
https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createPresentationRequest
```

次の HTTP 要求では、Request Service REST API に対する提示要求を示します。

```http
POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createPresentationRequest
Content-Type: application/json
Authorization: Bearer  <token>

{
    "callback": {
      "url": "https://contoso.com/api/verifier/presentationCallback",
      "state": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
      "headers": {
        "api-key": "an-api-key-can-go-here"
      }
    },
    ...
}
```

Request Service REST API を呼び出すには、次のアクセス許可が必要です。 詳細については、「[アクセス トークンを取得するためのアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#grant-permissions-to-get-access-tokens)」を参照してください。

| アクセス許可の種類 | アクセス許可 |
| --- | --- |
| アプリケーション | 3db474b9-6a0c-4840-96ac-1fceb342124f/.default |

### 提示要求ペイロード

提示要求ペイロードには、検証可能な資格情報の提示要求に関する情報が含まれています。 次の例は、特定の発行者からの提示要求を示しています。 この要求の結果として、提示プロセスを開始するためのリンクを含む QR コードが返されます。

```json
{
  "authority": "did:web:verifiedid.contoso.com",
  "includeReceipt": true,
  "registration": {
    "clientName": "Veritable Credential Expert Verifier"
  },
  "callback": {
    "url": "https://contoso.com/api/verifier/presentationCallback",
    "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58",
    "headers": {
      "api-key": "OPTIONAL API-KEY for CALLBACK EVENTS"
    }
  },
  "requestedCredentials": [
    {
      "type": "VerifiedCredentialExpert",
      "purpose": "So we can see that you are a veritable credentials expert",
      "acceptedIssuers": [
        "did:web:verifiedid.contoso.com"
      ],
      "configuration": {
        "validation": {
          "allowRevoked": false,
          "validateLinkedDomain": false
        }
      }
    }
  ]
}
```

ペイロードには、次のプロパティが含まれます。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| `includeQRCode` | ブール値 | 省略可能。 この要求の応答に QR コードを含まれるかどうかを決定します。 QR コードを提示し、ユーザーにそれをスキャンするよう指示します。 QR コードをスキャンすると、この提示要求で認証アプリが起動されます。 指定できる値は `true` または `false` (デフォルト) です。 値を `false` に設定した場合、戻された `url` プロパティを使用してディープ リンクをレンダリングします。 |
| `includeReceipt` | ブール値 | 省略可能。 この要求の応答に受信確認を含めるかどうかを決定します。 指定できる値は `true` または `false` (デフォルト) です。 受信確認には、認証子から検証可能な資格情報サービスに送信された元のペイロードが含まれます。 レシートは、トラブルシューティングや、ペイロードの完全な詳細を取得する必要がある場合に役立ちます。 それ以外の場合は、この値を既定で `true` に設定する必要はありません。 `OpenId Connect SIOP` 要求の場合、受信確認には元の要求の ID トークンが含まれます。 |
| `authority` | 文字列 | 検証ツール Microsoft Entra テナントの分散識別子 (DID)。 詳細については、「[テナントの詳細を収集してサンプル アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-verifier#gather-tenant-details-to-set-up-your-sample-application)」を参照してください。 |
| `registration` | RequestRegistration | 検証者に関する情報を提供します。 |
| `callback` | コールバック | 必須。 検証可能な資格情報の提示プロセス中に、開発者が UI を更新できるようにします。 ユーザーがこのプロセスを完了して、結果がアプリケーションに返されたら、プロセスを続行します。 |
| `requestedCredentials` | コレクション | RequestCredential オブジェクトのコレクション。 |

#### RequestRegistration 型

`RequestRegistration`の種類は、発行者の登録情報を提供します。 `RequestRegistration` 型には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `clientName` | 文字列 | 検証可能な資格情報の検証者の表示名。 この名前は、認証アプリのユーザーに表示されます。 |
| `purpose` | 文字列 | 省略可能。 検証可能な資格情報が要求されている理由をユーザーに通知するために表示される文字列。 |
| `logoUrl` | URL | 省略可能。 検証者のロゴタイプの URL。 この値は、Authenticator アプリでは使用されません。 |
| `termsOfServiceUrl` | URL | 省略可能。 検証者のサービス使用条件への URL。 この値は、Authenticator アプリでは使用されません。 |

次のスクリーンショットは、提示要求の `clientName` プロパティと `authority` (検証者) の表示名を示しています。

[Image: 提示要求を承認する方法を示すスクリーンショット。]

#### コールバックの種類

Request Service REST API により、コールバック エンドポイントに対する複数のイベントが生成されます。 それらのイベントを使用すると、UI を更新し、結果がアプリケーションに返されたらプロセスを続行できます。 `Callback` 型には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `url` | 文字列 | アプリケーションのコールバック エンドポイントへの URI。 URI はインターネット上の到達可能なエンドポイントを指す必要があります。それ以外の場合、サービスはコールバック URL を読み取れないエラーをスローします。 受け入れられる入力には、IPv4、IPv6、または DNS 解決可能なホスト名が含まれます。 ネットワークを強化するには、FAQ[を参照してください](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#network-hardening-for-callback-events)。 |
| `state` | 文字列 | コールバック イベントを、元のペイロードで渡された状態と関連付けます。 |
| `headers` | 文字列 | 省略可能。 POST メッセージの受信側で必要な HTTP ヘッダーのコレクションを含めることができます。 現在サポートされているヘッダー値は、`api-key` または `Authorization` ヘッダーです。 その他のヘッダーでは、無効なコールバック ヘッダー エラーがスローされます。 |

#### RequestCredential 型

`RequestCredential` により、ユーザーが指定する必要のある要求された資格情報に関する情報が提供されます。 `RequestCredential` には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `type` | 文字列 | 検証可能な資格情報の種類。 `type` は、`issuer` の検証可能な資格情報のマニフェスト (`VerifiedCredentialExpert` など) で定義されている種類と一致している必要があります。 発行者マニフェストを取得するには、「[資格情報と環境の詳細を収集してサンプル アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」をご覧ください。 **[Issue credential URL](資格情報 URL の発行)** をコピーして Web ブラウザーで開き、**id** プロパティを確認します。 |
| `purpose` | 文字列 | 省略可能。 この検証可能な資格情報を要求する目的についての情報を提供します。 このデータは、 **Authenticator** アプリでは使用されません。 |
| `acceptedIssuers` | 文字列コレクション | 省略可能。 サブジェクトで提示できる検証可能な資格情報の種類を発行できる発行者の DID のコレクション。 発行者 DID を取得するには、「[資格情報と環境の詳細を収集してサンプル アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」を参照し、**分散型識別子 (DID)** の値をコピーします。 `acceptedIssuers` コレクションが空であるか存在しない場合、プレゼンテーション要求は、発行者によって発行された資格情報の種類を受け入れます。 |
| `configuration.validation` | Configuration.Validation | プレゼンテーション検証のオプション設定。 |
| `constraints` | 制約 | 省略可能。 クレーム制約のコレクション。 |

#### Configuration.Validation 型

`Configuration.Validation` により、提示された資格情報を検証する方法に関する情報が提供されます。 これには、次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `allowRevoked` | ブール値 | 省略可能。 失効した資格情報を受け入れるかどうかを判断します。 既定値は `false` です (受け入れません)。 |
| `validateLinkedDomain` | ブール値 | 省略可能。 リンク ドメインを検証するかどうかを判断します。 既定値は `false` です。 このフラグを `false` に設定すると、証明書利用者アプリケーションが未検証のリンクされたドメインからの資格情報を受け入れることを意味します。 このフラグを `true` に設定すると、リンク ドメインが検証され、確認済みのドメインのみが受け入れられます。 |
| `faceCheck` | faceCheck | 省略可能。 提示中にライブネス チェックを要求できるようにします。 |

#### 制約の種類

`constraints` という種類には、ウォレットで候補の資格情報を選択する際に満たす必要があるクレーム制約のコレクションが含まれます。 これにより、特定のクレーム値を持つ資格情報を要求できるようになります。 指定された制約は AND ロジックを使用します。つまり、3 つの制約を指定する場合は、それらすべてを満たす必要があります。 コレクション内の各制約について、値のオペランドを 1 つ選択するか、包含するか、startsWith を選択する必要があります。 値を正規表現にすることはできません。 すべての比較において大文字と小文字を区別しません。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `claimName` | 文字列 | 必須。 制約におけるクレームの名前。 この値は、検証可能な資格情報の要求名です。 claimMapping 型の [outputClaim](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#claimmapping-type) を参照してください。 |
| `values` | 文字列コレクション | クレーム値と一致する必要がある値のセット。 ["red"、"green"、"blue"など、複数の値を指定した場合、資格情報の要求値にコレクション内の値のいずれかが含まれている場合は一致します。 |
| `contains` | 文字列 | 指定した値がクレーム値に含まれている場合、制約は true と評価されます。 |
| `startsWith` | 文字列 | 指定した値でクレーム値が始まる場合、制約は true に評価されます。 |

#### `faceCheck` 型

faceCheck 型には、資格情報の提示中にライブネス チェックを実行するための情報が含まれています。 要求された資格情報には、sourcePhotoClaimName で指定された要求に所有者の写真が含まれている必要があります。 ライブネス チェックが、プロパティ matchConfidenceThreshold で指定されているもの以上の信頼レベルに達した場合、プレゼンテーションは成功します。 しきい値が満たされていない場合、プレゼンテーション全体が失敗します。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `sourcePhotoClaimName` | 文字列 | 必須。 写真を含む資格情報の要求の名前。 claimMapping 型の [outputClaim](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#claimmapping-type) を参照してください。 |
| `matchConfidenceThreshold` | 整数 | 省略可能。 写真とライブネス データの間の正常なチェックの信頼度しきい値。 50 から 100 までの整数にする必要があります。 既定値は 70 です。 |

### 成功応答

成功した場合、このメソッドからは、応答コード (HTTP 201 Created) と、応答本文内のイベント オブジェクトのコレクションが返されます。 次の JSON は、成功した応答を示しています。

```json
{
    "requestId": "e4ef27ca-eb8c-4b63-823b-3b95140eac11",
    "url": "openid-vc://?request_uri=https://verifiedid.did.msidentity.com/v1.0/00001111-aaaa-2222-bbbb-3333cccc4444/verifiableCredentials/presentationRequests/e4ef27ca-eb8c-4b63-823b-3b95140eac11",
    "expiry": 1633017751,
    "qrCode": "data:image/png;base64,iVBORw0KGgoA<SNIP>"
}
```

応答には次のプロパティが含まれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `requestId` | 文字列 | 自動生成された要求 ID。 コールバックは同じ要求を使用し、提示要求とそのコールバックを追跡できるようにします。 |
| `url` | 文字列 | 認証アプリを起動し、提示プロセスを開始する URL。 ユーザーが QR コードをスキャンできない場合は、この URL を提示できます。 |
| `expiry` | 整数 | 応答の有効期限が切れるタイミングを示します。 |
| `qrCode` | 文字列 | ユーザーがスキャンして提示フローを開始することができる QR コード。 |

アプリで応答を受信したら、QR コードをユーザーに提示する必要があります。 ユーザーが QR コードをスキャンすると、認証アプリが開き、提示プロセスを開始されます。

### エラー応答

要求でエラーが発生した場合は、 [エラー応答](https://learn.microsoft.com/ja-jp/entra/verified-id/error-codes) が返されます。 アプリはエラーを適切に処理する必要があります。

### コールバック イベント

コールバック エンドポイントは、ユーザーが QR コードをスキャンするか、認証アプリへのディープ リンクを使用するか、プレゼンテーション プロセスを完了したときに呼び出されます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `requestId` | 文字列 | ペイロードが検証可能な資格情報サービスにポストされるときに、元の要求にマップされます。 |
| `requestStatus` | 文字列 | 認証アプリが要求を取得したときに返される状態。 設定可能な値: <br>- `request_retrieved`: ユーザーが QR コードをスキャンするか、提示フローを開始するリンクを選択しました。<br>- `presentation_verified`: 検証可能な資格情報の検証が正常に完了しました。<br>- `presentation_error`: プレゼンテーションにエラーが発生しました。 |
| `state` | 文字列 | 元のペイロードで渡した状態値が返されます。 |
| `subject` | 文字列 | 検証可能な資格情報ユーザー DID。 |
| `verifiedCredentialsData` | アレイ | 要求された検証可能な資格情報の配列を返します。 検証可能な資格情報ごとに、以下が提供されます。<br>- 検証可能な資格情報の種類。<br>- 発行者の DID<br>- 取得された要求。<br>- 検証可能な資格情報の発行者のドメイン。<br>- 検証可能な資格情報の発行者のドメイン検証状態。 |
| `receipt` | 文字列 | 省略可能。 受信確認には、ウォレットから検証可能な資格情報サービスに送信された元のペイロードが含まれます。 受信確認は、トラブルシューティング/デバッグにのみ使用される必要があります。 レシートの形式は固定されておらず、使用されているウォレットとバージョンに基づいて変更される可能性があります。 |

次の例は、認証アプリがプレゼンテーション要求を開始するときのコールバック ペイロードを示しています。

```json
{
    "requestId": "e4ef27ca-eb8c-4b63-823b-3b95140eac11",
    "requestStatus":"request_retrieved",
    "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58"
}
```

次の例は、検証可能な資格情報のプレゼンテーションが正常に完了した後のコールバック ペイロードを示しています。

```json
{
  "requestId": "e4ef27ca-eb8c-4b63-823b-3b95140eac11",
  "requestStatus": "presentation_verified",
  "state": "92d076dd-450a-4247-aa5b-d2e75a1a5d58",
  "subject": "did:web:verifiedid.contoso.com",
  "verifiedCredentialsData": [
    {
      "issuer": "did:web:issuer...",
      "type": [
        "VerifiableCredential",
        "VerifiedCredentialExpert"
      ],
      "claims": {
        "firstName": "Megan",
        "lastName": "Bowen"
      },
      "credentialState": {
        "revocationStatus": "VALID"
      },
      "domainValidation": {
        "url": "https://contoso.com/"
      },
      "issuanceDate": "yyyy-MM-ddTHH:mm:ssZ",
      "expirationDate": "yyyy-MM-ddTHH:mm:ssZ"
    }
  ],
  "receipt": {
    "id_token": "eyJraWQiOiJkaWQ6aW<SNIP>",
    "vp_token": "...",
    "state": "..."
  }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/remote-onboarding-new-employees-id-verification"} -->
## Microsoft Entra Verified IDによるリモート オンボードの概要 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/remote-onboarding-new-employees-id-verification
- Summary: 組み込みの ID 検証と、ライフサイクル ワークフローと、Microsoft Entra Verified ID REST API を使用するカスタム オンボード ポータルを比較します。

Microsoft Entra Verified IDを使用したリモート オンボードでは、政府発行の ID ベースの構成証明を使用して、組織の信頼境界内にまだいないユーザーとの信頼を確立するのに役立ちます。

2 つのオンボード パターンから選択します。 組織がMicrosoft Entra ID ガバナンスでライフサイクル ワークフローを使用している場合は、組み込みの ID 検証テンプレートとタスクを使用します。 独自のオンボーディング ポータルまたはソリューションがあり、エクスペリエンスをカスタマイズする必要がある場合は、Verified ID REST API と統合してください。

### パターン 1: ライフサイクル ワークフローを使用した組み込みの ID 検証タスク

カスタム ポータルで検証体験を実装するのではなく、ライフサイクル ワークフローの事前採用と新規採用の ID 検証テンプレートとタスクを使用してオンボードを構成するには、このパターンを使用します。

このパターンは、採用前の ID 検証と新規採用資格情報の登録を接続します。 ID 検証プロファイルは検証体験を定義し、ワークフローはそのプロファイルを ID 検証タスクに使用します。

このパターンでは、**Security Store ベースの統合**を備えた ID 検証 (IDV) パートナー オファーを使用します。 [IDV パートナー ギャラリー](https://aka.ms/verifiedidisv)には、検証済み ID API ベースの統合パートナーとは別に、Security Store 統合パートナーが一覧表示されます。 プロバイダーを選択するときに、関連する統合の種類を確認します。

構成と完全なユーザー体験については、「 [ID 検証を使用してユーザーをオンボードする (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification)を参照してください。 このガイドでは、次の内容について説明します。

- 雇用前および新入社員向けワークフローの構成。
- インライン パスキー登録と、条件付きアクセスで保護された登録で一時アクセス パス (TAP) を使用する代替方法。
- デバイス、パスキー ポリシー、ゲスト アカウントの適格性に関する考慮事項。

### パターン 2: Verified ID REST API を使用したカスタム オンボード ポータル

独自のオンボード ポータルまたはソリューションがあり、Microsoft Entra Verified ID REST API を使用してエクスペリエンスをカスタマイズする場合は、このパターンを使用します。 アプリケーションは、ID 検証、資格情報のプレゼンテーション、ユーザー照合、残りのオンボード ロジックを調整します。

このパターンでは、[IDV パートナー ギャラリー](https://aka.ms/verifiedidisv)から**検証済み ID API ベースの統合**をサポートするプロバイダーを選択し、そのパートナーの統合ガイダンスに従います。 ギャラリーに表示されるという理由だけで、パートナーが両方の統合の種類をサポートしていると想定しないでください。

#### カスタムポータルの例

次の従業員オンボーディングの例では、レコードのクエリと一致するユーザー プロファイルに対する API サポートを備えた人事 (HR) システムを想定しています。 新規採用者のアカウントは既に Microsoft Entra ID でプロビジョニングされており、組織はパスワードなしのオンボーディングの一環として TAP を使用しています。

バックエンド ジョブは、新入社員にオンボード プロセスへのリンクを送信します。 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows) はこの招待をトリガーできますが、カスタム ポータルではここで説明する API ベースのフローを引き続き実装しています。

| Stage | カスタムポータルの動作 |
| --- | --- |
| **招待** | バックエンドは、従業員固有のリンクを送信します。 新規採用者がそれを開き、オンボード ポータルによってリンクが検証されます。 |
| **本人確認と発行** | ポータルは、新規採用者を IDV パートナーにリダイレクトし、検証を完了してウォレットで検証済み ID を受け取れるようにします。 |
| **資格情報の提示** | 新入社員はオンボーディング ポータルに戻り、Verified ID を提示します。 ポータルでは、検証済み ID サービスを使用して提示を要求し、資格情報クレームを受け取ります。 |
| **アカウントの照合** | アプリケーションでは、HR レコードに対するクレームを検証して、新入社員の Microsoft Entra アカウントを見つけます。 |
| **TAP の生成** | アプリケーションでは、Microsoft Graphを使用して [TAP を生成](https://learn.microsoft.com/ja-jp/graph/api/resources/temporaryaccesspassauthenticationmethod?view=graph-rest-1.0&preserve-view=true)し、新規採用者に提示してオンボードを続行します。 |

シーケンス図は、組み込みのライフサイクル ワークフロー テンプレートではなく、このカスタム ポータルの例を示しています。

[!\[Microsoft Entra IDでのカスタム ポータルの ID 検証、人事照合、TAP 生成のシーケンス図。\](media/remote-onboarding-new-employees-id-verification/high-level-flow-diagram.png)
 パートナーは、新入社員をオンボード ポータルにリダイレクトします。 新入社員がプレゼンテーション リンクを選択すると、ポータルでは検証済み ID サービスを使用して提示要求を作成します。 Microsoft Authenticatorは要求を処理し、新しい採用者は資格情報の提示に同意します。 このサービスは、プレゼンテーションの応答をオンボード ポータルに返します。 ポータルは、HR システムを介して資格情報要求に対してユーザー レコードを検証し、Microsoft Graphを呼び出してMicrosoft Entra IDで TAP を生成し、オンボーディングを続行できるように新規採用者に TAP を提示します。](media/remote-onboarding-new-employees-id-verification/high-level-flow-diagram.png#lightbox)

#### カスタム ポータルの設計に関する考慮事項

これらの考慮事項は、パターン 2 のカスタム アプリケーションと HR の照合に適用されます。

- **招待リンク:** 各リンクを 1 人のリモート従業員に固有にし、短期間だけ有効にして、フローの完了後に無効にします。 それを一意の HR レコード識別子と関連付けます。
- **アカウントの検証:**Microsoft Entra アカウントを事前に作成し、ポータルの要求検証の一部として使用します。
- **名前の違い:** HR レコードと政府発行のドキュメントには、"Jim" や "James" などの異なる名前を含めることができます。検証を簡略化するために、人事プロセスの開始時に政府発行のドキュメントにその名前を使用するように候補者に依頼します。
- **一致する属性:** HR レコードと正確に一致する可能性が高い属性に関する検証を設計します。 姓と名に加えて、住所、生年月日、国籍、国または地域の識別番号 (該当する場合) も含まれます。
- **目視レビュー:** ユーザーとの電話でのやり取りなど、あいまい一致または結論の出ない一致のフォールバックを計画します。
- **地域の対象範囲:** 多国籍組織では、ユーザーリージョンごとに異なる ID 検証パートナーが必要になる場合があります。
- **監査:** 最初のユーザー操作を信頼されていないものとして扱います。 オンボード ポータルによって処理された要求の詳細な監査ログを生成します。 TAP 値、招待リンク、または不要な資格情報クレームをログに記録しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/rules-and-display-definitions-model"} -->
## ルールと表示の定義リファレンス - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model
- Summary: ルールと表示の定義リファレンス

### 概要

ルールと表示の定義は、資格情報を定義するために使用されます。 詳細については、[資格情報をカスタマイズする方法](https://learn.microsoft.com/ja-jp/entra/verified-id/credential-design)に関するページを参照してください。

### rulesModel 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `attestations` | idTokenAttestation および/または idTokenHintAttestation および/または verifiablePresentationAttestation および/または selfIssuedAttestation | 検証可能な資格情報に発行するクレームの収集に使用される構成証明フローを定義します。 |
| `validityInterval` | 数値 | 資格情報の有効期間を秒単位で表します |
| `vc` | vcType | このコントラクトの検証可能な資格情報の種類 |

JSON における構成証明の種類の例示。 `selfIssued` は 1 つのインスタンスであるのに対し、その他はコレクションであることに注意してください。 構成証明の種類を使用する方法の例については、攻略ガイドの「[JSON ルール定義のサンプル](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-multiple#sample-json-rules-definitions)」を参照してください。

```json
"attestations": {
  "idTokens": [],
  "idTokenHints": [],
  "presentations": [],
  "selfIssued": {}
}
```

#### idTokenAttestation 型

Authenticator 内からユーザーをサインインさせる場合、OpenID Connect 互換プロバイダーから返された ID トークンを入力として使用できます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `configuration` | string (url) | ID プロバイダーの構成ドキュメントの場所 |
| `clientId` | 文字列 | ID トークンを取得するときに使用するクライアント ID |
| `redirectUri` | 文字列 | ID トークンを取得するときに使用するリダイレクト URI。`vcclient://openid/` にする必要があります |
| `scope` | 文字列 | ID トークンを取得するときに使用するスコープのスペース区切りリスト |
| `required` | boolean (既定値は false) | このアテステーションが必要かどうかを示します |
| `trustedIssuers` | 省略可能な文字列 （配列） | このコントラクトの検証可能な資格情報を発行できる DID のリスト。 このプロパティは、`id_token_hint` が別の発行者から取得される可能性がある特定のシナリオでのみ使用されます |

#### idTokenHintAttestation タイプ

このフローでは、ID トークン ヒントを使用します。これは Request REST API を介してペイロードとして提供されます。 マッピングは、ID トークン構成証明の場合と同じです。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `required` | boolean (既定値は false) | この証明が必要かどうかを示します。 リクエストサービス API  は、createPresentationRequest ペイロードに必要なクレームが設定されていない場合に呼び出しが失敗します。 |
| `trustedIssuers` | 省略可能な文字列 （配列） | このコントラクトの検証可能な資格情報を発行できる DID のリスト。 このプロパティは、`id_token_hint` が別の発行者から取得される可能性がある特定のシナリオでのみ使用されます |

#### 検証可能なプレゼンテーション証明型

新しく発行された検証可能な資格情報の入力として、別の検証可能な資格情報をユーザーに提示させたい場合。 ウォレットを使用すると、ユーザーが発行時に検証可能な資格情報を選べるようになります。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `credentialType` | string (省略可能) | 入力に必要な資格情報の種類 |
| `required` | boolean (既定値は false) | このアテステーションが必要かどうかを示します |
| `trustedIssuers` | string (配列) | このコントラクトの検証可能な資格情報を発行できる DID のリスト。 サービスは内部的に既定で発行者に設定されるため、この値を自分で指定する必要はありません。 |

#### selfIssuedAttestation の型

ユーザー自身に情報を入力させたい場合。 この型は、自己証明入力とも呼ばれます。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `mapping` | claimMapping (省略可能) | 入力要求を検証可能な資格情報の出力要求にマップする規則 |
| `required` | boolean (既定値は false) | このアテステーションが必要かどうかを示します |

#### claimMapping タイプ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `inputClaim` | 文字列 | 入力から使用するクレームの名前 |
| `outputClaim` | 文字列 | 検証可能な認証情報のクレームの名前 |
| `indexed` | boolean (既定値は false) | この要求の値が検索に使用されるかどうかを示します。特定のコントラクトに対してインデックスを作成できる clientMapping オブジェクトは 1 つだけです |
| `required` | boolean (既定値は false) | このマッピングが必要かどうかを示します |
| `type` | string (省略可能) | 要求の種類 |

#### vcType 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `type` | string (配列) | このコントラクトで発行できる検証可能な資格情報の種類の一覧 |

### ルール定義の例

```json
{
  "attestations": {
    "idTokenHints": [
      {
        "mapping": [
          {
            "outputClaim": "givenName",
            "required": false,
            "inputClaim": "given_name",
            "indexed": false
          },
          {
            "outputClaim": "familyName",
            "required": false,
            "inputClaim": "family_name",
            "indexed": false
          }
        ],
        "required": false
      }
    ]
  },
  "validityInterval": 2592000,
  "vc": {
    "type": [
      "VerifiedCredentialExpert"
    ]
  }
}
```

### displayModel 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `locale` | 文字列 | この表示のロケール |
| `card` | displayCredential | 検証可能な資格情報の表示プロパティ |
| `consent` | displayConsent | 検証可能な資格情報が発行されたときの補足データ |
| `claims` | displayClaims 配列 | 検証可能な資格情報に含まれるクレームのラベル |

#### displayCredential 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `title` | 文字列 | 資格のタイトル |
| `issuedBy` | 文字列 | 資格情報の発行者の名前 |
| `backgroundColor` | 数値 (16進数) | 資格証明書の背景色を16進数形式で指定します（例：#FFAABB） |
| `textColor` | 数値 (16進数) | 16 進数形式の資格証明の文字色 (例: #FFAABB) |
| `description` | 文字列 | 各資格情報の横に表示される補助テキスト |
| `logo` | displayCredentialLogo | 資格情報に使用するロゴ |

#### displayCredentialLogo 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `uri` | string (url) | ロゴの URL。 |
| `description` | 文字列 | ロゴの説明 |

注意

ファイル形式のエラーを減らすために、.PNG、.JPG、.BMP など、広くサポートされている画像形式を使用することをお勧めします。

#### displayConsent 型

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `title` | 文字列 | 同意のタイトル |
| `instructions` | 文字列 | 同意を表示するときに使用する補足テキスト |

#### displayClaims タイプ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| `label` | 文字列 | 表示されている要求のラベル |
| `claim` | 文字列 | ラベルが適用されるクレームの名前。 JWT-VC 形式の場合、値には `vc.credentialSubject.` プレフィックスが必要です。 |
| `type` | 文字列 | 要求の種類 |
| `description` | string (省略可能) | 要求の説明 |

### 表示定義の例

```json
{
  "locale": "en-US",
  "card": {
    "backgroundColor": "#FFA500",
    "description": "This is your Verifiable Credential",
    "issuedBy": "Contoso",
    "textColor": "#FFFF00",
    "title": "Verifiable Credential Expert",
    "logo": {
      "description": "Default VC logo",
      "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png"
    }
  },
  "consent": {
    "instructions": "Please click accept to add this credential",
    "title": "Do you want to accept the verified credential expert identity?"
  },
  "claims": [
    {
      "claim": "vc.credentialSubject.givenName",
      "label": "Name",
      "type": "String"
    },
    {
      "claim": "vc.credentialSubject.familyName",
      "label": "Surname",
      "type": "String"
    }
  ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/services-partners"} -->
## Microsoft Entra Verified ID のサービス パートナー ギャラリー - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/services-partners
- Summary: サービス パートナーによって Verified ID を拡張し迅速に処理する方法について説明します。

### 概要

サービスとソリューションのパートナー ネットワークは、Microsoft Entra の検証済み ID の導入を拡張し、高速化します。 サービス パートナーは、検証済み ID を使用してシームレスなエンド ユーザー エクスペリエンスを構築するのに役立つアドバイザリ、実装、統合、およびマネージド サービス機能を提供します。

### サービスとソリューション パートナーの一覧

一覧からパートナーを選択し、オンボード、重要なサービスへのセキュリティで保護されたアクセス、セルフサービス、カスタム ビジネス アプリケーションのシナリオのためのシームレスなエンド ユーザー エクスペリエンスを構築します。 サービスまたはソリューション パートナーであり、Microsoft Entra Verified ID パートナーのドキュメントに含める場合は、アプリケーション [要求](https://forms.microsoft.com/r/AGVsXmf4EZ)を送信します。

| パートナー名 | パートナー向けドキュメント |
| --- | --- |
| AffinitiQuest | 個人データの保護 [|AffinitiQuest](https://affinitiquest.io/) |
| アバナード | [Avanade Microsoft Entra Verified ID コンサルティング サービス](https://appsource.microsoft.com/marketplace/consulting-services/avanadeinc.ava_entra_verified_id_fy23?exp=ubp8) |
| バイナリ | [Azure Marketplace 提供 - Binaria Key](https://azuremarketplace.microsoft.com/marketplace/apps/binariatechnologies1583779526579.binariakey?tab=Overview) |
| Credivera | [Credivera: デジタル ID ソリューション | 検証可能な資格情報](https://www.credivera.com/) |
| Condatis | [分散化 ID | Condatis](https://condatis.com/technology/decentralized-identity/) |
| DXC | [デジタル ID - DXC に接続する](https://dxc.com/us/en/services/security/digital-identity) |
| CTC | [CTC の SELMID 提供](https://ctc-insight.com/selmid) |
| EY | [Microsoft 検証済み ID によってサポートされる EY のセキュリティ ソリューション](https://azuremarketplace.microsoft.com/marketplace/apps/ey_global.ey_ss_supported_by_msft_verified_id?tab=Overview) |
| Fortytwo.io | [Azure Marketplace オファー](https://marketplace.microsoft.com/en-us/marketplace/consulting-services/fortytwoio.fortytwo_verified_id_service) |
| Formula5 | [検証済み ID - Formula5](https://formula5.com/accelerator-for-microsoft-entra-verified-id/) |
| IdRamp | [検証済み ID を使用した仮想オンボード](https://idramp.com/virtual-onboarding-with-ms-entra-verified-id/)[検証済み ID を使用してパスワードを消去する](https://idramp.com/eradicate-passwords-with-verified-id-orchestration/)[検証済み ID を持つ統合 ID オーケストレーション](https://idramp.com/entra-verified-id-integrated-identity-orchestration/)[検証済み ID を使用した ゼロ トラスト コラボレーション](https://idramp.com/protected-virtual-meetings/)[Azure Marketplace 検証済み ID 提供](https://azuremarketplace.microsoft.com/marketplace/apps/idrampinc1682537450107.idramp-orchestration?tab=Overview) |
| Kocho | [Kocho に接続する。 動作中の Verified ID を参照する](https://kocho.co.uk/contact-us/)[動作中の Verified ID を参照する](https://kocho.co.uk/solutions/decentralised-identity/) |
| ソフトウェアワン (SoftwareOne) | [検証済み ID - SoftwareOne](https://www.softwareone.com/) |
| Sphereon | [Sphereon は Microsoft の Microsoft Entra Verified ID でお客様をサポートします](https://sphereon.com) |
| ユニファイソリューションズ | [Microsoft Entra 検証済み ID - UNIFY Solutions](https://unifysolutions.net/entra/verified-id/) |
| 検証済みオーケストレーション | [カスタム開発なしの検証済み ID](https://www.verifiedorchestration.com/)[ヘルプデスク ユーザーの確認と不正行為の排除](https://www.verifiedorchestration.com/use-case/helpdesk-verification)[アカウントの回復のための暗号化によって検証された生体認証](https://www.verifiedorchestration.com/use-case/secure-account-recovery)[OIDC アプリケーションでの VC ベースの認証](https://www.verifiedorchestration.com/use-case/authentication-modernization) |
| WhoIAM | [Microsoft Entra Verified ID - WhoIAM](https://www.whoiam.ai/product/microsoft-entra-verified-id/) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/signing-key-upgrade"} -->
## 署名キーをアップグレードする - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/signing-key-upgrade
- Summary: FIPS 準拠になるように Microsoft Entra Verified ID 署名キーをアップグレードする方法について説明します。

### 概要

この記事では、Microsoft Entra の検証済み ID 署名キーを FIPS 準拠にアップグレードする手順について説明します。 ほとんどの機関は既に FIPS に準拠しています。 署名キーのアップグレードが必要なのは、2024 年 2 月より前に[詳細設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)メソッドを使用して作成された機関のみです。 [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)の機関は、既に FIPS 準拠であり、P-256 署名キーを使用しています。

### アップグレードする必要はありますか?

P-256K キーの種類は、FIPS 準拠ではありません。 Verified ID システムを FIPS 準拠にしたい場合で、P-256K キーを使用している場合は、署名キーをアップグレードする必要があります。

### FIPS 準拠になる必要がない場合は、どうなりますか?

Verified ID の P-256K 署名キーのサポートは今後終了する可能性があるため、Microsoft では、いずれにしてもアップグレードすることをお勧めしています。

### アップグレードが必要かどうかを確認するには、どうすればよいですか?

1. 機関が `Advanced Setup` を使用して設定されていることを確認します。 DID が  で始まら"*ない*" 場合は、`did:web:verifiedid.entra.microsoft.com` メソッドを使用して設定されています。`Advanced Setup` DID は、ポータルの `Organization settings` で確認するか、[Get authority](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#get-authority) 管理 API を使用して確認できます。
2. 機関が P-256K/secp256k1 署名キーを使用しているかどうかを確認します。 キーの種類は、次の 2 つの方法で判断できます。

    1. 署名キー識別子の Azure Key Vault で、`Elliptic curve name` に `P-256K` の値が含まれていることを調べます。 Key Vault キーは、ポータルの `Signing key identifier` の `Organization settings` フィールドに表示されます。
    2. DID ドキュメントを表示して、 コレクションの "" エントリを調べ、`verificationMethod` 属性に `crv` の値が含まれていることを確認します。 DID ドキュメントは、URL `https://<your-domain>/.well-known/did.json` で取得できます。

### アップグレードの前提条件

- キーのアップグレードを実行する管理者ユーザーは、Key Vault 内にある[キーに対するアクセス許可](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)が必要です。

### 署名キーのアップグレード

署名キーのアップグレードは 7 段階の操作です。

1. [didInfo/signingKeys](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#create-signing-key) API を呼び出して、Key Vault に新しい P-256 署名キーを作成します。 呼び出し内のアクセス トークンは、キー コンテナー内にあるキーにアクセスできる管理者ユーザー用である必要があります。 機関の `didDocumentStatus` 属性が `outOfSync` 値に変化します。これは、Key Vault と一般公開されている `did.json` ドキュメントとの間に不一致があることを示しています。
2. [generateDIDDocument](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#generate-did-document) API を呼び出して、新しい DID ドキュメントを生成します。 応答を `did.json` という名前のファイルとして保存します。 生成された DID ドキュメントには、新しい P-256 キーと古い P-256K キーの両方が含まれています。
3. デプロイ先のすべての Web サーバー上で `did.json` を置き換えます。 続行する前に、ブラウザーでパブリック インターネットから新しい `did.json` ドキュメントを取得できることを確認します。
4. [synchronizeWithDidDocument](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#synchronize-with-did-document) API を呼び出して、新しい P-256 署名キーの使用を開始します。 この API 呼び出しを実行すると、Key Vault とパブリック `did.json` ドキュメントが一致していることが検証されます。 一致している場合、Verified ID 機関では、Key Vault 内にある新しいキーを使用して署名が開始します。 この時点から、機関では、新しい P-256 キーを使用した署名が実行されます。 DIDドキュメントには、1つ以上の古いP-256Kキーと、P-256Kキーによって署名された以前に発行された資格情報が含まれているため、これらの資格情報はプレゼンテーションで引き続き利用可能です。 返された機関 JSON オブジェクト内の `didDocumentStatus` には、`published` の値が含まれています。 値がまだ `outOfSync`場合、Key Vault と `did.json` ドキュメントの間に不一致があり、以前のキーは署名に引き続き使用されます。
5. [generateWellKnownDidConfiguration](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#well-known-did-configuration) API を呼び出して、リンクされたドメイン構成を再生成します。 応答を `did-configuration.json` という名前のファイルとして保存します。 技術的には、リンクされたドメイン構成の署名に使用された古い P-256K キーが DID ドキュメントで引き続き使用できるようになるので、この手順を遅らせる可能性があります。 ここでこの手順を実行することは、新しい署名キーがアクティブであることをテストする良い機会ではあります。
6. デプロイ先のすべての Web サーバー上で `did-configuration.json` を置き換えます。 続行する前に、ブラウザーでパブリック インターネットから新しい `did-configuration.json` ドキュメントを取得できることを確認します。
7. [validateWellKnownDidConfiguration](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#validate-well-known-did-configuration) API を呼び出して、リンクされたドメインの状態を `verified` に設定します。

### アップグレード後の考慮事項

資格情報の発行やプレゼンテーション要求などの署名アクティビティはすべて、新しい P-256 キーによって署名されます。

署名キーのアップグレード前に発行された資格情報は、古い P-256K キーによって署名されます。 DID ドキュメント内に古い P-256K キーがある限り、これらの資格情報は引き続き機能します。 これらの資格情報を再発行するときが来たら、新しい P-256 キーを使用して署名されます。

最終的には、古いキーによって署名された資格情報はすべて期限切れとなり、新しいキーによって署名された新しい資格情報が発行されるため、古いキーで署名された資格情報がなくなります。 資格情報が無効になるまでの有効期間が長く、古い P-256K キーの使用を中止したい場合は、ユーザーに再発行の手順を事前に指示しておくことを検討する必要があります。

DID ドキュメントから古い P-256K キーを削除する場合は、ユーザーが資格情報を再発行済みであることを確認します。 次に、Key Vault 内にある古い P-256K キーを無効にし、DID ドキュメントを再生成して再デプロイします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/using-authenticator"} -->
## チュートリアル - VerifiedID で Microsoft Authenticator を設定して使用する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/using-authenticator
- Summary: このチュートリアルでは、VerifiedID に Microsoft Authenticator をインストールして使用する方法について説明します。

### 概要

このチュートリアルでは、 **Microsoft Authenticator** アプリをインストールし、検証済み ID で初めて使用する方法について説明します。 パブリック エンド ツー エンドデモ Web アプリを使用して **、Authenticator** に検証可能な資格情報を発行し、 **Authenticator** から検証可能な資格情報を提示します。

この記事では、次の方法について説明します。

- モバイル デバイスに Microsoft Authenticator をインストールする
- Microsoft Authenticator を初めて使用する
- パブリック デモ Web アプリから Authenticator に検証可能な資格情報を発行する
- Authenticator からパブリック デモ Web アプリに検証可能な資格情報を提示する
- 検証可能な資格情報を提示した日時と場所のアクティビティの詳細を表示する
- Authenticator から検証可能な資格情報を削除する

### モバイル デバイスに Microsoft Authenticator をインストールする

Microsoft Authenticator が既にインストールされている場合は、このセクションをスキップできます。 インストールする必要がある場合は、次の手順に従いますが、その名前を共有する複数のアプリがあるため、Authenticator という名前の別のアプリではなく、Microsoft Authenticatorインストールしてください。 インストールしたら、新しいバージョンが利用可能になったら、最新バージョンに更新します。

- iPhone で、[App Store](https://support.apple.com/HT204266) アプリを開き、**Microsoft Authenticator** を検索してアプリをインストールします。

    [Image: インストール ボタン付きの Microsoft Authenticator アプリを示す Apple App Store の検索結果のスクリーンショット。]
- Android で、[Google Play](https://play.google.com/about/howplayworks/) アプリを開き、**Microsoft Authenticator** を検索してアプリをインストールします。

    [Image: インストール ボタンが表示された Microsoft Authenticator アプリを示す Google Play ストアの検索結果のスクリーンショット。]

### Microsoft Authenticator を初めて使用する

Authenticator を初めて使用すると、検証済み ID を使用する準備をするために移動する必要がある一連の画面が表示されます。

1. Authenticator アプリを開き、最初の画面 **[同意する]** を押します。

    [Image: 使用条件に同意するための [同意] ボタンが表示された Microsoft Authenticator アプリのようこそ画面のスクリーンショット。]
2. アプリの使用状況データを共有する選択を選択し、[続行]押します。

    [Image: [続行] ボタンを使用した Microsoft Authenticator アプリの使用状況データ共有オプション画面のスクリーンショット。]
3. **Microsoft でサインイン**するよう求める画面の右上隅にある、**[スキップ]** を押します。

    [Image: 右上隅に [スキップ] ボタンがある Microsoft Authenticator サインイン画面のスクリーンショット。]

### 検証可能な資格情報を発行する

Microsoft Authenticator アプリがインストールされ、準備ができたら、パブリック エンド ツー エンドデモ Web アプリを使用して、Authenticator に最初の検証可能な資格情報を発行します。

1. ブラウザーで [エンド ツー エンドのデモ](https://woodgroveemployee.azurewebsites.net/) を開きます。

    1. 名と姓を入力し、[次へ]を選択してください
    2. **[Verify with True Identity]** を選択します
    3. **[自撮り写真を撮る]** と **[政府発行の身分証明書をアップロードする]** を選択します。 デモではシミュレートされたデータを使用するため、実際の自撮りや ID を指定する必要はありません。
    4. **次を選択し**、**OKを選択します**
2. Microsoft Authenticator アプリを開く
3. スタート画面の右下隅で確認済み ID  を選択します
4. **[QR コードをスキャン]** ボタンを選択します。 この画面は、アプリに検証可能な資格情報カードがない場合にのみ表示されます。

    [Image: 資格情報が存在しない場合に [QR コードのスキャン] ボタンが表示されている Microsoft Authenticator の [確認済み ID] 画面のスクリーンショット。]
5. QR コードを初めてスキャンすると、認証子がカメラにアクセスしようとしていることがモバイル デバイスから通知されます。 [OK]選択して、QR コードのスキャンを続行します。

    [Image: [OK] ボタンを使用して Microsoft Authenticator カメラへのアクセスを求めるデバイス カメラのアクセス許可ダイアログのスクリーンショット。]
6. QR コードをスキャンし、Authenticator にピン コードを入力し、次の選択します。 ピン コードがブラウザー ページに表示されます。

    [Image: テンキーと [次へ] ボタンが表示された Microsoft Authenticator ピン コード入力画面のスクリーンショット。]
7. [追加] を選択して、検証可能な資格情報カードを Authenticator ウォレットに追加します。

    [Image: [追加] ボタンを使用した True Identity 資格情報の詳細を示す Microsoft Authenticator 資格情報プレビュー画面のスクリーンショット。]
8. ブラウザーで [ **Woodgrove に戻る** ] を選択します。

- QRコードをスキャンすると、認証アプリによって検証可能な資格情報の発行元が表示されます。 上記のスクリーンショットでは、それが True Identityであり、発行要求が検証済みのドメイン did.woodgrovedemo.comから送信されていることを確認できます。 この発行元を信頼するかどうかは、ユーザー自身の選択です。
- すべての発行要求にピン コードが含まれているわけではありません。 ピン コードの使用を含めるのは、発行元の側の判断です。
- ピン コードを使用する目的は、発行プロセスのセキュリティ レベルを追加することです。 有効にすると、目的の受信者のみが検証可能な資格情報を発行できます。
- デモでは、QR コードの横にあるブラウザー ページにピン コードが表示されます。 実際のシナリオでは、ピン コードはそこに表示されませんが、代わりにメールやテキスト メッセージなど、何らかの代替方法で提供されます。

### 検証可能な資格情報を提示する

検証可能な資格情報を提示する方法については、中断したところから続行します。 ここでは、検証可能な資格情報True Id をデモ Web アプリに提示します。 続行する前に、Authenticator に **True Identity** の検証可能な資格情報があることを確認してください。

1. 中断した場所から再開する場合は、エンドツーエンドデモWebアプリで「**個人用ポータル** にアクセス」を選択してください。 Authenticator に **True Identity** の検証可能な資格情報を登録しているものの、ブラウザーを閉じている場合は、まず**エンド ツー エンド**のデモ Web アプリケーションで [\[身元の確認済み\]](https://woodgroveemployee.azurewebsites.net/verification) を選択し、次に [**カスタマイズされたポータルにアクセス**] を選択します。 [**Access の個人用ポータル** を選択すると、Web ページに QR コードが表示されます。
2. Microsoft Authenticator アプリを開く
3. スタート画面の右下隅で確認済み ID  を選択します
4. 右上隅の **QRコード記号** を押してカメラの電源を入れ、QRコードをスキャンします。
5. Authenticator で **[共有]** を選択し、検証可能な資格情報をエンドツーエンドのデモ用ウェブアプリに提示します。

    [Image: 検証ツールに資格情報を提示する [共有] ボタンを使用した True Identity 資格情報の詳細を示す Microsoft Authenticator 資格情報共有画面のスクリーンショット。]
6. ブラウザーで、[ **オンボードの続行** ] ボタンを選択します。

- QR コードをスキャンすると、認証器が検証可能な資格情報の認証者を表示します。 上記のスクリーンショットでは、 **それが True Identity** であり、プレゼンテーション要求が検証済みのドメイン **did.woodgrovedemo.com** から送信されていることを確認できます。 ユーザーとして、この相手を信頼し、資格情報を共有することを選択するかどうかはあなた次第です。
- プレゼンテーション要求が Authenticator に含まれている検証可能な資格情報と一致しない場合は、要求された資格情報がないことを示すメッセージが表示されます。
- プレゼンテーション要求に一致する検証可能な資格情報の有効期限が切れている場合は、期限切れであることを示すメッセージが表示されます。 要求された資格情報を共有することはできません。

### エンド ツー エンドのデモでオンボードを続行する

エンド ツー エンドのデモでは、続いて、あなたを新しい従業員として Woodgrove 社にオンボードします。 デモを続行すると、Authenticator での発行とプレゼンテーションのプロセスが繰り返されます。 オンボード プロセスを続行するには、次の手順に従います。

#### Woodgrove 従業員の検証可能な資格情報を自分で発行する

1. ブラウザで「**確認済み ID の取得**」を選択して、WEBページにQRコードを表示します。
2. Authenticator の右上隅にある **QR コード記号** を押して、カメラの電源を入れます
3. QR コードをスキャンし、Authenticator にピン コードを入力し、次の選択します。 ピン コードがブラウザー ページに表示されます。
4. [追加] を選択して、検証可能な資格情報カードを Authenticator ウォレットに追加します。

#### Woodgrove 従業員の検証可能な資格情報を使用してノート PC を取得する

1. ブラウザーで **[Visit Proseware]** を選択します。
2. ブラウザーで **[Access discounts]** を選択します。
3. ブラウザーで **[社員の資格情報を確認]** を選択します。
4. Authenticator の右上隅にある **QR コード記号** を押して、カメラの電源を入れ、QR コードをスキャンします。
5. Authenticator で **[共有]** を選択し、**Proseware** Web アプリに検証可能な資格情報を提示します。
6. Proseware が資格情報を検証すると、Woodgrove の従業員割引が価格に適用されます。

### 検証可能な資格情報アクティビティの詳細を表示する

Microsoft Authenticator は、検証可能な資格情報のアクティビティのレコードを保持します。 資格情報カードを選択し、**アクティビティ**を表示するように切り替えると、最近使用した順序で並べ替えられた資格情報のアクティビティ一覧が表示されます。 **True Identity カード**では、2 つのエントリが表示されます。1 つ目は発行されたときと、資格情報が Woodgrove と共有された 2 番目のエントリです。

[Image: 発行イベントとプレゼンテーション イベントのタイムスタンプ付きエントリを含む True Identity 資格情報の使用履歴を示す Microsoft Authenticator アクティビティ画面のスクリーンショット。]

### Authenticator から検証可能な資格情報を削除する

検証可能な資格情報は、Microsoft Authenticator から削除できます。 削除する資格情報カードを選択して、その詳細を表示します。 次に、右上隅にあるごみ箱を選択し、削除プロンプトを確認します。

[Image: ウォレットから資格情報を削除するためのごみ箱の削除アイコンが右上隅にある Microsoft Authenticator 資格情報の詳細画面のスクリーンショット。]

Authenticator から検証可能な資格情報を削除することは取り消し不可能なプロセスであり、元に戻すためのごみ箱はありません。 資格情報を削除した場合は、発行プロセスをもう一度実行する必要があります。

### Microsoft Authenticator アプリのバージョン番号を確認するにはどうすればよいですか?

1. iPhone では、左上隅にある 3 つの垂直バーを選択します
2. Android では、右上隅にある 3 つの垂直ドットを選択します
3. **ヘルプ** を選択してバージョン番号を表示する

### Microsoft サポート担当者に診断データを提供する方法

Microsoft サポート ケース中に、Microsoft Authenticator アプリから診断データを提供するように求められた場合は、次の手順に従います。

1. iPhone では、左上隅にある 3 つの垂直バーを選択します
2. Android では、右上隅にある 3 つの垂直ドットを選択します
3. **[フィードバックを送信]**、**[問題が発生した場合]** の順に選択します
4. **オプションを選択して** 、**検証済み ID を選択します**
5. **[問題の詳細を入力してください]** テキストボックスに、テキストを入力します
6. [**iPhone で** を送信する] を選択するか、右上隅にある Android の矢印を選択します
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/using-facecheck"} -->
## チュートリアル - Microsoft Entra Verified IDで Face Check を使用する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck
- Summary: Face Check with Microsoft Entra Verified IDを設定して使用して、エンタープライズ規模でユーザーのプライバシーを保護する高保証の顔照合検証を行う方法について説明します。

### 概要

Face Check はプライバシーを尊重した顔照合です。 企業は顔チェックを使って安全かつシンプルに、大規模に高保証検証を実行できるようになります。 Face Check は、ユーザーのリアルタイムの自撮り写真と任意の写真で顔照合を実行して、信頼性に不可欠な層を追加します。 顔認証では Azure AI サービスを活用します。 Face Check では、照合結果のみを共有して機密性の高い ID データは共有しないことで、ユーザーのプライバシーが保護され、組織は ID を主張する人物が本人であることを確認できます。

[Image: 顔認識インターフェイスを使用した Microsoft Authenticator の Face Check 検証フローを示すスクリーンショットで、検証、確認、レビューの手順がわかります。]

### 前提条件

Face Check は Verified ID 内のプレミアム機能です。 Microsoft Entra スイートのお客様の場合は、Face Check がスイートの一部として含まれています。 Microsoft Entra スイートを使用していない場合は、Face Check 検証を実行する前に、Microsoft Entra Verified IDセットアップで Face Check アドオンを有効にする必要があります。

- Face Check を使用する前に、Microsoft Entra Verified ID が [テナントに設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) されていることを確認します。
- [Microsoft Entra テナントに Azure サブスクリプションを関連付ける、または追加する](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)
- Face Check を設定するユーザーが [Azure サブスクリプションの共同作成者ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/general#contributor)を持っていることを確認します。

### Microsoft Entra の検証済み ID を使用して Face Check を設定する

Face Check アドオンには、Microsoft Entra 管理センターから有効にする方法と、CLI 経由で [Azure Resource Manager (ARM) Rest API](https://learn.microsoft.com/ja-jp/rest/api/resources) を使用して有効にする方法の 2 つのやり方があります。 [Microsoft Entra スイート ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/try-microsoft-entra-suite)を持つテナントで Face Check を使用する場合、Face Check はテナント レベルで有効になり、そのテナント内のすべての機関に構成が適用されます。 その他のライセンスについては、Azure Resource Manager (ARM) Rest API を使用して、テナントの各機関によって Face Check を個別に有効にすることができます。

注

Microsoft Entra Verified ID用の ARM Rest API は現在プレビュー段階です。

#### 管理センターで Microsoft Entra 検証済み ID を使用して Face Check を設定する

管理センターから Face Check アドオンを有効にするには、次の手順に従います。

1. [確認済み ID の概要] ページで、新しいアドオン セクションまで下にスクロールし、[Face Check] アドオンを **有効にします** 。

    [Image: [有効] ボタンが表示された [アドオン] セクションの Face Check アドオンを示す Microsoft Entra Verified ID の概要ページのスクリーンショット。]
2. "サブスクリプションのリンク" 手順で、サブスクリプション、リソース グループ、およびリソースの場所を選択します。 次に、[ **検証**] を選択します。 サブスクリプションが一覧に表示されない場合は、「[サブスクリプションが見つからない場合はどうすればよいですか?](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck#what-if-i-cant-find-a-subscription)」を参照してください。

    [Image: 「サブスクリプション」、「リソース グループ」、「リソースの場所」のドロップダウン メニューと「検証」ボタンを示す「Face Check」サブスクリプション リンク ダイアログのスクリーンショット。]
3. 検証が完了したら、アドオンを **有効** にすることができます。

    [Image: サービスをアクティブ化するための [有効] ボタンを使用して検証に成功したことを示す Face Check アドオン構成のスクリーンショット。]

これで、エンタープライズ アプリケーションで Face Check を使用できるようになります。

#### Azure Resource Manager (ARM) Rest API を使用して Microsoft Entra 検証済み ID で Face Check を設定する

注

Microsoft Entra Verified ID用の ARM Rest API は現在プレビュー段階です。

指定した機関に Face Check アドオンを設定するには、マシンに [Azure PowerShell](https://learn.microsoft.com/ja-jp/powershell/azure/install-azps-windows) ツールがインストールされている必要があります。 このメカニズムは、REST 呼び出しをラップします。 それに応じて、Azure Resource Manager (ARM) Rest API PUT を使用することもできます。

1. PowerShell で次のコマンドを実行します。

    ```http
    az login --tenant  <tenant ID>
    ```
2. Face Check の課金を有効にするサブスクリプションを選択します。
3. 次のコマンドを実行します。

    ```http
    az rest --method PUT --uri /subscriptions/<subscription-id>/resourceGroups/<resource-group-name>/providers/Microsoft.VerifiedId/authorities/<authority-id>?api-version=2024-01-26-preview --body "{'location':'<rp-location>'}"
    ```

    - `<subscription-id>`をサブスクリプション ID に置き換える
    - `<resource-group-name>` を使用するリソース グループ名に置き換えます
    - `<authority-id>` を使用する機関 ID に置き換えます。 `authority-id` は、Admin API から [GET Authorities](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#get-authority) 呼び出しを使用して取得できます。
    - 次の 2 つの値のいずれかを使用して `<rp-location>`を置き換えます。
        - ヨーロッパのテナントの場合は、`northeurope` を使用します
        - ヨーロッパ以外の場合は、`westus2` を使用します

Face Check アドオンがテナント内で有効になりました。

### MyAccount を使って Face Check を開始する

 資格情報を発行できる `VerifiedEmployee` と、Microsoft が提供するパブリック テスト アプリを使用すると、Face Check を簡単に開始することができます。 開始するには、次の手順を実行する必要があります。

1. [Microsoft Entra](https://entra.microsoft.com/#view/Microsoft_AAD_UsersAndTenants/UserManagementMenuBlade/%7E/AllUsers/menuId/) テナントにテスト ユーザーを作成し、[自分](https://support.microsoft.com/office/add-your-profile-photo-to-microsoft-365-2eaf93fd-b3f1-43b9-9cdc-bdcd548435b7#:%7E:text=1%20Find%20a%20photo%20you%20want%20to%20use,your%20initials%20or%20an%20icon%20...%20See%20More)の写真をアップロードします
2. [MyAccount](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick#myaccount-available-now-to-simplify-issuance-of-workplace-credentials) に移動し、テスト ユーザーとしてサインインして、ユーザーの `VerifiedEmployee` 資格情報を発行します。
3. [パブリック テスト アプリ](https://aka.ms/vcempver)を使用して、Face Check を使用して `VerifiedEmployee` 資格情報を提示します。

Microsoft Authenticator が Face Check を含むプレゼンテーション要求を受け取ると、ユーザーが共有するように求められる資格情報の種類の後に追加の項目が表示されます。 ユーザーがその項目を選択すると、実際の Face Check が実行され、要求された資格情報とチェックの信頼度スコアをパブリック テスト アプリ (証明書利用者) と共有できるようになります。 テスト アプリで結果を確認できます。

注

MyAccount は、VerifiedEmployee 資格情報を発行するときに、Microsoft Entra ID ユーザー プロファイルの写真を使用します。 Microsoft Graph API を使用して写真を取得できます `https://graph.microsoft.com/v1.0/me/photos/240x240/$value`

### 要求サービス API を使用して Face Check を開始する

アプリでは [、要求サービス API を](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api?tabs=http,issuancerequest,facecheck#presentation-request-example) 使用して、ユーザーが `VerifiedEmployee` 資格情報、State Issued Government ID、または信頼できる写真を使用したカスタム デジタル資格情報に対して Face Check を実行するための要求を作成できます。 たとえば、ヘルプ デスク サービスの場合、`VerifiedEmployee` 資格情報に対する Face Check を要求して ID を迅速かつ安全に検証し、パスキーのアクティブ化やパスワードのリセットなど、さまざまなセルフサービス シナリオを実現できます。 コンプライアンス リスクを軽減するため、アプリは、生体データにアクセスすることなく、目的の資格情報から取得した写真との一致に関する信頼度スコアを受け取ります。

#### 写真付き Verified ID 資格情報の発行

[idTokenHint](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart) 認証フローを使用するカスタムの資格情報の種類では、写真を含んだ Verified ID 資格情報を発行することもできます。 資格情報の定義には、写真要求の表示とルールの定義が必要です。

写真要求の[表示の定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model#displayclaims-type)では、Microsoft Authenticator がそれを写真として正しくレンダリングする必要があることを理解できるように、種類を [`image/jpg;base64url`] に設定する必要があります。

```json
{ 
  "claim": "vc.credentialSubject.photo", 
  "label": "User picture", 
  "type": "image/jpg;base64url" 
} 
```

写真の実際の要求値を設定する場合は、形式 `UrlEncode(Base64Encode(JPEG image))` にする必要があります。

```JSON
{ 
  "outputClaim": "photo", 
  "required": false, 
  "inputClaim": "photo", 
  "indexed": false 
} 
```

注

写真を使用してカスタム資格情報を発行する場合、使用する JPEG を提供してエンコードするのはアプリの責任です。

#### Face Check 含むプレゼンテーション要求

プレゼンテーション要求を作成するための[要求サービス API](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api?tabs=http,issuancerequest,facecheck#presentation-request-example) への JSON ペイロードでは、Face Check を実行するように指定する必要があります。 写真を含む要求には名前を付ける必要があり、必要に応じて信頼度のしきい値を 50 から 100 の整数として指定することもできます。 既定値は 70 です。

```json
// POST https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/createPresentationRequest
...
  "requestedCredentials": [
    {
      "type": "VerifiedEmployee",
      "acceptedIssuers": [ "did:web:woodgrove.com" ],
      "configuration": {
        "validation": {
          "allowRevoked": false,
          "validateLinkedDomain": true,
          "faceCheck": {
            "sourcePhotoClaimName": "photo",
            "matchConfidenceThreshold": 70
          }
        }
```

##### 成功した Face Check presentation\_verified コールバック イベント

検証済み ID 資格情報のプレゼンテーション中に Face Check が正常に実行されたときの応答には、 `presentation_verified` の JSON ペイロードにより多くのデータが含まれます。 matchConfidenceScore を含む faceCheck セクションが追加されました。 注: 要求に faceCheck が含まれている場合、プレゼンテーションの確認メッセージを要求および受信することはできません。

```json
  "verifiedCredentialsData": [ 
    { 
      "issuer": "did:web:woodgrove.com", 
      "type": [ "VerifiableCredential", "VerifiedEmployee" ], 
      "claims": { 
        ... 
      }, 
      ... 
      "faceCheck": { 
        "matchConfidenceScore": 86.314159,
        "sourcePhotoQuality": "HIGH"
      } 
    } 
  ], 
```

##### Face Check presentation\_verified コールバック イベントの確認メッセージ

[レシート](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#presentation-request-payload)を要求してプレゼンテーション要求が作成された場合、`presentation_verified`コールバックには `faceCheck` という名前の属性が含まれます。

```JSON
{
  "requestId": "11111111-2222-3333-4444-55555555",
  "requestStatus": "presentation_verified",
  "receipt": {
    ...
    "faceCheck": "eyJhbGc...svw"
  },
  ...
}
```

`faceCheck`属性の値は、ライブネス チェックのソース データである署名付き JWT トークンです。 JWT トークンを Base64 デコードすると、 `MicrosoftFaceCheckReceipt`型の検証可能な資格情報が提供されます。 `sourceVcJti`は、ライブネス チェックに一致するために使用される資格情報の ID です。

```JSON
... 
    "type": [
      "VerifiableCredential",
      "MicrosoftFaceCheckReceipt"
    ],
    "credentialSubject": {
      "faceCheckResults": [
        {
          "sourceVcJti": "urn:pic:4f741111222233334444000000000000",
          "matchConfidenceThreshold": 70,
          "matchConfidenceScore": 86.314159,
          "sourcePhotoQuality": "HIGH"
        }
      ]
```

##### 失敗した Face Check コールバック イベント

信頼度スコアがしきい値より低い場合、プレゼンテーション要求は失敗して `presentation_error` が返されます。 検証アプリケーションにはスコアは返されません。

```json
{ 
  "requestId": "...", 
  "requestStatus": "presentation_error", 
  "state": "...", 
  "error": { 
    "code": "claimValidationError", 
    "message": "Match confidence score failing to meet the threshold." 
  } 
} 
```

Authenticator は、信頼度スコアがしきい値に満たなかったことをユーザーに通知するエラー メッセージを表示します。

[Image: 信頼度スコアが必要なしきい値を満たしていないために Face Check が失敗したことを示す Microsoft Authenticator エラー メッセージのスクリーンショット。]

### Microsoft Entra Verified ID による Face Check に関してよく寄せられる質問

#### Face Check とは何ですか?

Microsoft Entra Verified ID による Face Check は、プライバシーを尊重した顔照合に使用される Verified ID 内のプレミアム機能です。 企業は顔チェックを使って安全かつシンプルに、大規模に高保証検証を実行できるようになります。 Face Check は、ユーザーのリアルタイムの自撮り写真と任意の写真で顔照合を実行して、信頼性に不可欠な層を追加します。 顔認証では Azure AI サービスを活用します。

#### Face Check と Face ID の違いは何ですか?

Face ID は、モバイル アプリにアクセスするためにデバイスのロックを解除するために Apple 製品で提供されるビジョンベースの生体認証セキュリティ オプションです。 Face Check は Microsoft Entra Verified ID の機能であり、こちらも視覚ベースの AI テクノロジを使用していますが、ユーザーと提示された認証済み ID を比較します。 Face Check は、高保証アクセスが必要なさまざまなオンライン シナリオにわたってユーザー ID を判別します。 価値の高いビジネス プロセスや機密性の高い企業情報へのアクセスなどは、その一例です。 どちらのメカニズムでもユーザーは処理の間、カメラに顔を向ける必要があります。ただし、操作方法は異なります。

#### Face Check の生体認証視覚チェックはモバイル デバイスで実行されますか?

その必要はありません。 写真とキャプチャされた生体データの間で行われる生体認証チェックは、[Azure AI Vision Face API](https://learn.microsoft.com/ja-jp/azure/ai-services/computer-vision/overview-identity) を使用してクラウドで実行されます。 処理中にキャプチャされたユーザーの自撮り写真は、要求元の ID 検証サイトと共有されることはありません。

#### Face Liveness Check とは何ですか?

Microsoft Entra Verified ID による Face Check では、Azure AI Vision Face API の生体チェックを使用して、ユーザーのデバイスのカメラで撮影した自撮り映像に写っているのが実在の人物かどうかを検証します。 このチェックを行うことで、ユーザーの静止画や 2D ビデオが生身のユーザーの代わりに使用されないようにすることができます。

#### 収集された生体データはどのように扱われますか?

モバイル デバイスでカメラをオンにすると、モバイル デバイスでライブ映像がキャプチャされます。 その後、この映像は検証済み ID に渡され、これを使用してAzure AI サービスが呼び出されます。

Microsoft Authenticator、Verified ID、Azure AI のいずれのサービスもデータを格納したり保持したりすることはありません。 さらに、映像は検証アプリケーションとも共有されません。 検証アプリケーションは、返される信頼度スコアのみを代わりに取得します。 AI ベースのシステムにおいて、信頼度スコアはシステムへのクエリに対する確率 (%) の回答になります。 このシナリオの場合、信頼度スコアは、Verified ID ユーザーの写真がモバイル デバイス上のユーザー キャプチャと一致する可能性を表します。 詳細については、「 [Azure AI Services のデータとプライバシー」を](https://learn.microsoft.com/ja-jp/legal/cognitive-services/face/data-privacy-security)参照してください。

#### 検証済み ID Face Check をサポートするために必要なデバイス セキュリティ要件は何ですか?

検証済み ID Face Check には、プラットフォーム固有の OS とデバイスの整合性の要件を満たすデバイスが必要です。 これらのチェックにより、信頼されたデバイスで Face Check の結果が生成され、スプーフィング、改ざん、または再生攻撃から保護されます。

Android と iOS の両方で、サポートされている OS バージョンを実行するセキュリティで保護された変更されていないデバイスが必要ですが、適用メカニズムはプラットフォームによって異なります。

##### Android デバイスの要件

Android での検証済み ID Face Check には、サポートされている Android バージョンと Google による強力なデバイス整合性検証の両方が必要です。

**Android バージョン**

デバイスは Android API レベル 26 以上を実行する必要があります。 これは、Face Check で使用されるAzure Face クライアントの最小要件に合わせて調整されます。

詳細については、「[Azure AI Vision Face UI - Android の要件](https://learn.microsoft.com/ja-jp/azure/ai-services/computer-vision/overview-identity)を参照してください。

**デバイスの整合性 (Google Play の整合性)**

デバイスは Google Play の整合性チェックに合格し、 `MEETS_STRONG_INTEGRITY` の判定を返す必要があります。

これは、次のことを示します。

- デバイスはルート化されていません。
- デバイスは、Google 認定のシステム整合性チェックに合格します。
- デバイスは、許容可能なセキュリティ パッチ レベルで実行されています。

この整合性レベルを満たしていないデバイスからの Face Check の結果は、Android OS バージョンがサポートされている場合でも、セキュリティ上の理由から拒否されます。

詳細については、 [Google Play Integrity API (オプションのデバイス整合性ラベル](https://developer.android.com/google/play/integrity)) を参照してください。

**Authenticator のインストール**

Microsoft Authenticatorは Google Play ストア経由でインストールする必要があります。次の内容を確認してください。

- アプリ自体は信頼されています。
- Play Integrity の適用を正しく適用できます。

##### iOS デバイスの要件

iOS の検証済み ID Face Check は、Apple のデバイスの信頼とプラットフォームのセキュリティの保証に依存しています。

**iOS バージョン**

デバイスでは、サポートされているバージョンの iOS (iOS 11 以降) を実行する必要があります。

**デバイスの信頼**

iOS デバイスでは、次の動作が期待されます。

- 変更しない (脱獄されない)。
- Apple が提供するデバイスのセキュリティと信頼のメカニズムを使用します。

Apple は、Android のような、顧客が目に見える詳細な整合性の判定を提供していません。 ただし、同様のデバイス信頼チェックは、Face Check フローを保護するために内部的に適用されます。

詳細については、 [Apple DeviceCheck のドキュメントを参照してください](https://developer.apple.com/documentation/devicecheck)。

##### これらの要件が存在する理由

検証済み ID Face Check は、高保証の ID 検証シナリオ向けに設計されています。 デバイスのセキュリティ要件は、次のことを確認するのに役立ちます。

- カメラ入力を改ざんすることはできません。
- 生体認証信号は、信頼できるハードウェアと OS コンポーネントから送信されます。
- 侵害されたデバイスで結果を再生または操作することはできません。

これらの制御がないと、Face Check の結果がスプーフィングされたり再利用されたりする可能性があり、検証済み ID のセキュリティの保証が弱まる可能性があります。

#### Face Check の料金はいくらですか?

使用量の課金と価格の最新情報については、「[Microsoft Entra の価格](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」を参照してください。

#### サブスクリプションが見つからない場合はどうすればよいですか?

[サブスクリプションのリンク] ウィンドウに使用できるサブスクリプションがない場合は、次のような原因が考えられます。

適切なアクセス許可がありません。 必ず、サブスクリプション内、またはサブスクリプション内のリソース グループ内に、共同作成者が少なくとも存在している Azure アカウントでサインインします。

サブスクリプションは存在しますが、ディレクトリに関連付けられていません。 [既存のサブスクリプションをテナントに関連付け](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)てから、テナントにリンクする手順を繰り返すことができます。

サブスクリプションが存在しません。 [サブスクリプションのリンク] ペインで、[サブスクリプションをまだお持ちでない場合は、こちらで作成できます] のリンクを選択すると、新しいサブスクリプションを作成できます。 新しいサブスクリプションを作成した後、新しいサブスクリプションに[リソース グループを作成](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/manage-resource-groups-portal)し、テナントに関連付けるための手順を繰り返す必要があります。

### Face Check 開発者に関してよく寄せられる質問

#### Face Check にはMicrosoft Authenticatorが必要ですか?

はい。 Face Check は、Microsoft Authenticatorでの検証済み ID の使用に限定されます。 この制限は、Face Check に対するインジェクション攻撃を防ぐために設定されています。 Face Check 以外のシナリオでは、他の検証済み ID ソリューションでウォレット SDK を使用できます。 詳細については、「 [ウォレット ライブラリの使用」を](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview)参照してください。

#### 信頼度一致率 (%) とは何ですか? また、信頼度とはどういう意味ですか?

組織は、Face Check 検証を受け入れるために独自のアプリケーションに対して信頼度スコアのしきい値を選択できます。 しきい値を高くすると、偽装者が誤って受け入れられる可能性が低くなります。 50%の最低信頼度スコアでは、ライブ自撮りの人物が正当な資格情報の所有者ではない可能性は 100,000 人に 1 人です。 必要なレベルは、特定のシナリオ、エントリ ポイントの公開度、計画されているユーザーなどによって異なります。 信頼度スコアが 90% の場合、擬陽性のユーザー確率は 10 億分の 1 になります。 しきい値を高くすると、アプリケーションの機密性が高くなるため、承認されたユーザーが拒否される可能性が高くなります。 アプリケーションのセキュリティを確保するために信頼度スコアのしきい値を高く設定しつつ、外観のわずかな変化や照明などの周囲の視覚条件を根拠に承認されたユーザーが頻繁に拒否されるほど高く設定しないように、適切なバランスを見つけることが重要です。

[Azure Face API](https://learn.microsoft.com/ja-jp/legal/cognitive-services/face/characteristics-and-limitations) の詳細。

#### Azure AI Vision Face API とは

Azure AI は、Azure プラットフォーム上のクラウド サービス スイートです。 Azure AI Vision Face API は、顔検出、顔認識、顔の一致、生体認証チェックのサービスを提供します。 Microsoft Entra Verified ID は、FaceCheck を実行するときに、顔検出、顔の一致、顔生体チェック サービスを使用します。 詳細については、 [Azure AI Vision Face API](https://learn.microsoft.com/ja-jp/azure/ai-services/computer-vision/overview-identity) に関するページを参照してください。

#### Azure AI Vision Face API はどの程度公平ですか?

Microsoft は Face API の公平性テストを実施しています。 Azure AI サービス チームは、AI の責任ある包括的な使用を実現するために継続的に取り組んでいます。 [Face API Fairness レポート](https://visionstudio-dev-8.azurewebsites.net/responsibleAI/face-fairness/information)を確認できます。

#### iBeta レベル 2 に準拠していますか?

はい。 Azure Face API AI と Face Check は iBeta レベル 2 の基準に準拠しており、ユーザーになりすますためのさまざまなスタイルのプレゼンテーション攻撃に対して耐性があります。 iBeta の ISO プレゼンテーション攻撃検出テストについての[詳細](https://www.ibeta.com/iso-30107-3-presentation-attack-detection-confirmation-letters/)。

#### ユーザーが最近髪を切ったり、ひげを剃ったり、その他の身体的外観を変えたりした場合、Face Check 検証を完了できないでしょうか?

Face Check では、ユーザーのライブ自撮り写真と Verified ID に関連付けられた写真を比較します。 ユーザーの見た目とその写真の類似点が少ないほど、一致スコアは低くなります。 Face Check 検証が承認されるかどうかは、ユーザーが以前保存した写真と現在の見た目がどの程度異なっているか、およびアプリケーションの信頼度スコアのしきい値がどの程度高いかによって決まります。 アプリケーションのしきい値が比較的高い場合は、アップロードした Verified ID 写真と一致する外見を維持するか、ユーザーの現在の外見を反映した写真に置き換えることをお勧めします。

#### Face Check を使用すると、私のデータはどこに行くのでしょうか? どこに格納されていますか?

Face Check 時に使用される画像は長期保存されません。 Face Check 要求時に、ユーザーのモバイル デバイスから自撮り写真がキャプチャされます。 この画像は Verified ID に渡され、Azure Face API AI サービスの呼び出しに使用されます。 処理が完了すると自撮り画像は破棄され、どのデバイスやサービスにも保存されません。 Microsoft Authenticator、Verified ID、Azure AI サービスでは、このデータを格納したり保持したりしません。 さらに、キャプチャされた自撮り画像も検証アプリケーションとは共有されません。 検証アプリケーションは、結果の一致に関する信頼度スコアのみを受け取ります。

詳細については、 [Azure AI サービスのデータとプライバシーに関するページを](https://learn.microsoft.com/ja-jp/legal/cognitive-services/face/data-privacy-security)参照してください。

#### Microsoft Entra Verified ID による Face Check の検証はウォレット内で行われますか、それともクラウド上で行われますか?

Verified ID サービスは、デバイス上ではなくクラウドで検証プロセスを実行します。 資格情報はユーザーのデバイスに保存されるため、ユーザーは資格情報の使用を完全に制御できます。 資格情報を検証で処理するには、ユーザーが資格情報を検証ツールと共有することを選択する必要があります。

#### Verified ID における写真の要件は何ですか?

写真は鮮明でシャープな品質で、200 ピクセル x 200 ピクセル以上である必要があります。 顔は画像の中央に配置され、視界を遮るものがないようにしてください。 資格情報の写真の最大サイズは 1 MB です。 画像を大きくしても、より良い結果が得られないことに注意してください。 良い小さな写真は大きな悪い写真よりも優れています。

写真処理の精度を向上させる方法の詳細については、「 [Face API の特性と制限](https://learn.microsoft.com/ja-jp/legal/cognitive-services/face/characteristics-and-limitations#best-practices-for-improving-accuracy)事項」を参照してください。

検証可能な資格情報のサイズ制限の詳細については、「 [検証済み ID](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq) に関する FAQ」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/vc-network-api"} -->
## Microsoft Entra Verified ID Network API - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/vc-network-api
- Summary: Microsoft Entra Verified ID Network API の使用方法について説明します

### 概要

Microsoft Entra Verified ID Network API を使用すると、[Microsoft Entra Verified ID Network](https://learn.microsoft.com/ja-jp/entra/verified-id/how-use-vcnetwork)で公開された資格情報を検索できます。

手記

この API は、RESTful API に慣れた開発者を対象としています。

### ベース URL

Microsoft Entra Verified ID Network API は HTTPS 経由で提供されます。 ドキュメントで参照されるすべての URL には、次の基本があります: `https://verifiedid.did.msidentity.com`。

### 認証

API は Microsoft Entra ID によって保護され、OAuth2 ベアラー トークンを使用します。 アプリ登録に `Verifiable Credentials Service Admin` の API アクセス許可を付与し、アクセス トークンを取得するときにスコープ `6a8b4b39-c021-437c-b060-5a14a3fd65f3/full_access` を使用します。

### 発行者を検索する

この API を使用して、Microsoft Entra Verified ID Network で使用可能な発行者を検索します。 発行者は、**リンクされたドメイン** 名で検索できます。 `filter` パラメーターに指定された値は、Microsoft Entra 検証済み ID にオンボードされ、検証済みのリンク ドメインを持つ発行者を検索するために使用されます。 現時点では、`linkeddomainurls` と演算子 `like`でのみフィルター処理できます。 応答には最大 15 個の発行者があります。

##### HTTP 要求

`GET /v1.0/verifiableCredentialsNetwork/authorities?filter=linkeddomainurls%20like%20Woodgrove`

##### 要求ヘッダー

| ヘッダ | 価値 |
| --- | --- |
| 認可 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求パラメーター

| パラメーター | 価値 |
| --- | --- |
| フィルタ | Linkeddomainurls like Woodgrove |

##### メッセージを返す

```json
HTTP/1.1 200 OK
Content-type: application/json

[
  {
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "tenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "did": "did:web:bank.woodgrove.com...<SNIP>...",
    "name": "WoodgroveBank",
    "linkedDomainUrls": [
      "https://bank.woodgrove.com/"
    ]
  },
  {
    "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
    "tenantId": "bbbbcccc-1111-dddd-2222-eeee3333ffff",
    "did": "did:web:woodgrove.com...<SNIP>...",
    "name": "Woodgrove",
    "linkedDomainUrls": [
      "https://woodgrove.com/"
    ]
  }
]
```

### 発行者による発行済み資格情報の種類の検索

この API は、特定の発行者の公開された資格情報の種類を検索するために使用されます。 発行者の `tenantId` と `issuerId`を知っている必要があります。 返されるメッセージは、発行された資格情報の種類とそれぞれの要求のコレクションです。 応答には、最大 100 種類の資格情報があります。

##### HTTP 要求

`GET /v1.0/tenants/:tenantId/verifiableCredentialsNetwork/authorities/:issuerId/contracts/`

##### 要求ヘッダー

| ヘッダ | 価値 |
| --- | --- |
| 認可 | ベアラー (トークン)。 必須 |
| コンテンツタイプ | application/json |

##### 要求パラメーター

| パラメーター | 価値 |
| --- | --- |
| テナントID | リンク されたドメイン名で検索から取得された TenantId |
| issuerId | リンク されたドメイン名で検索から取得された IssuerId |

##### メッセージを返す

```json
HTTP/1.1 200 OK
Content-type: application/json

[
  {
    "name": "Verified employee 1",
    "types": [
      "VerifiedEmployee"
    ],
    "claims": [
      "displayName",
      "givenName",
      "jobTitle",
      "preferredLanguage",
      "surname",
      "mail",
      "revocationId",
      "photo"
    ]
  }
]
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-configure-issuer"} -->
## チュートリアル - アプリケーションから Microsoft Entra 確認済み ID の資格情報を発行する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer
- Summary: このチュートリアルでは、サンプル アプリを使用して検証可能な資格情報を発行する方法について説明します。

### 概要

このチュートリアルでは、Microsoft Entra テナントに接続するサンプル アプリケーションをローカル コンピューターから実行します。 このアプリケーションを使用して、検証済み資格情報エキスパート カードを発行して検証します。

この記事では、次のことについて説明します。

- Azure で検証済み資格情報エキスパート カードを作成する。
- 資格情報と環境の詳細を収集して、サンプル アプリケーションを設定する。
- サンプル アプリケーション コードをローカル コンピューターにダウンロードする。
- ご自分の検証済みの資格情報のエキスパート カードと環境の詳細を使用して、サンプル アプリケーションを更新する。
- サンプル アプリケーションを実行し、最初の検証済み資格情報エキスパート カードを発行する。
- 検証済み資格情報エキスパート カードを検証する。

次の図に、Microsoft Entra 確認済み ID のアーキテクチャと、構成するコンポーネントを示します。

[Image: Microsoft Entra 確認済み ID アーキテクチャを表す図。]

### 前提条件

- [Microsoft Entra Verified ID のテナントを設定します](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)。
- サンプル アプリをホストするリポジトリを複製するために、[GIT](https://git-scm.com/downloads) をインストールする。
- [Visual Studio Code](https://code.visualstudio.com/Download)、[Visual Studio](https://visualstudio.microsoft.com/downloads/)、または同様のコード エディター。
- [.NET 8.0](https://dotnet.microsoft.com/download/dotnet/8.0)。
- [ngrok](https://ngrok.com/) をダウンロードし、無料アカウントにサインアップします。 組織で `ngrok` を使用できない場合は、この [FAQ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#i-cant-use-ngrok-what-do-i-do) をお読みください。
- 最新バージョンの Microsoft Authenticator を搭載したモバイル デバイス。

### Azure で検証済み資格情報エキスパート カードを作成する

この手順では、Microsoft Entra 確認済み ID を使用して検証済み資格情報エキスパート カードを作成します。 資格情報を作成したら、Microsoft Entra テナントで、プロセスを開始するユーザーに対して発行できます。

1. **認証ポリシー管理者**ロールを使用して **Microsoft Entra 管理センター**にサインインします。
2. **[検証可能な資格情報]** を選択します。
3. [テナントを設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)すると、[**資格情報の作成**] ページが表示されます。 または、左側のメニューで **[資格情報]** を選択し、**[+ 資格情報の追加]** を選択することもできます。
4. **[資格情報の作成]** で **[カスタム資格情報]** を選び、**[次へ]** を選択します。

    1. **[資格情報名]** に「**VerifiedCredentialExpert**」と入力します。 この名前は検証可能な資格情報を識別するためにポータル内で使用されます。 これは、検証可能な資格情報のコントラクトの一部として含まれます。
    2. 次の JSON をコピーし、**表示の定義**のテキスト ボックスに貼り付けます

        ```json
        {
            "locale": "en-US",
            "card": {
              "title": "Verified Credential Expert",
              "issuedBy": "Microsoft",
              "backgroundColor": "#000000",
              "textColor": "#ffffff",
              "logo": {
                "uri": "https://didcustomerplayground.z13.web.core.windows.net/VerifiedCredentialExpert_icon.png",
                "description": "Verified Credential Expert Logo"
              },
              "description": "Use your verified credential to prove to anyone that you know all about verifiable credentials."
            },
            "consent": {
              "title": "Do you want to get your Verified Credential?",
              "instructions": "Sign in with your account to get your card."
            },
            "claims": [
              {
                "claim": "vc.credentialSubject.firstName",
                "label": "First name",
                "type": "String"
              },
              {
                "claim": "vc.credentialSubject.lastName",
                "label": "Last name",
                "type": "String"
              }
            ]
        }
        ```
    3. 次の JSON をコピーし、**ルールの定義**のテキスト ボックスに貼り付けます

        ```json
        {
          "attestations": {
            "idTokenHints": [
              {
                "mapping": [
                  {
                    "outputClaim": "firstName",
                    "required": true,
                    "inputClaim": "$.given_name",
                    "indexed": false
                  },
                  {
                    "outputClaim": "lastName",
                    "required": true,
                    "inputClaim": "$.family_name",
                    "indexed": true
                  }
                ],
                "required": false
              }
            ]
          },
          "validityInterval": 2592000,
          "vc": {
            "type": [
              "VerifiedCredentialExpert"
            ]
          }
        }
        ```
    4. **[作成]** を選択します。

次のスクリーンショットでは、新しい資格情報を作成する方法を示しています。

[Image: 新しい資格情報の作成方法を示すスクリーンショット。]

### 資格情報と環境の詳細を収集する

新しい資格情報を作成したので、お使いの環境と作成した資格情報に関する情報を収集します。 これらの情報は、サンプル アプリケーションを設定するときに使用します。

1. [検証可能な資格情報] で、**[Issue credential] (資格情報の発行)** を選びます。

    [Image: 新しく作成した検証済み資格情報の選択方法を示すスクリーンショット。]
2. 分散化識別子である**機関**をコピーして、後で使用するために記録します。
3. **マニフェスト** URL をコピーします。 これは、検証可能な資格情報の発行要件がユーザーに表示される前に Authenticator によって評価される URL です。 後で使うためにこれを記録します。
4. **テナント ID** をコピーして、後で使うために記録します。 テナント ID は、上の赤で強調表示されている、マニフェスト URL の guid です。

### サンプル コードのダウンロード

このサンプル アプリケーションは .NET で利用でき、コードは GitHub リポジトリに保持されています。 [GitHub](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet) からサンプル コードをダウンロードするか、リポジトリを自分のローカル コンピューターにクローンします。

```
git clone https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet.git
```

### 検証可能な資格情報アプリを構成する

作成した登録済みアプリケーションに対してクライアント シークレットを作成します。 このサンプル アプリケーションでは、トークンを要求するときに、このクライアント シークレットを使ってその ID を証明します。

1. 適切な管理者アクセス許可を使用して、[Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Microsoft Entra ID** を選択します。
3. **[アプリケーション]**&gt;**[アプリの登録]** ページに移動します。
4. 前に作成した **verifiable-credentials-app** アプリケーションを選択します。
5. 名前を選び、登録の詳細に移動します。
6. **アプリケーション (クライアント) ID** をコピーして、後で使用できるように保存します。

    [Image: アプリ登録 ID をコピーする方法を示すスクリーンショット。]
7. メイン メニューの **[管理]** で **[認定資格証とシークレット]** を選びます。
8. **[新しいクライアント シークレット]** を選び、次の手順を実行します。

    1. **[説明]** にクライアント シークレットの説明を入力します (例: **vc-sample-secret**)。
    2. **[有効期限]** で、シークレットが有効な期間 (6 か月など) を選びます。 その後、 **[追加]** を選択します。
    3. シークレットの**値**を記録します。 この値は、後の手順での構成に使用します。 シークレットの値は再び表示されることはなく、他の方法で取得することもできません。 表示されたらすぐに記録してください。

この時点で、サンプル アプリケーションを設定するために必要なすべての情報が表示されます。

### サンプル アプリケーションを更新する

次に、サンプル アプリの発行者コードを変更して、検証可能な資格情報 URL で更新します。 この手順により、独自のテナントを使用して、検証可能な資格情報を発行できます。

1. *active-directory-verifiable-credentials-dotnet-main* フォルダーで Visual Studio Code を開き、*1-asp-net-core-api-idtokenhint* フォルダー内のプロジェクトを選びます。
2. プロジェクトのルート フォルダーで、*appsettings.json* ファイルを開きます。 このファイルには、Microsoft Entra 確認済み ID 環境に関する情報が含まれています。 前の手順で記録した情報を使用して、次のプロパティを更新します。

    1. **テナント ID:** ご使用のテナント ID
    2. **クライアント ID:** ご使用のクライアント ID
    3. **クライアント シークレット**: ご使用のクライアント シークレット
    4. **DidAuthority**: ご使用の分散化識別子
    5. **資格情報マニフェスト**: ご使用のマニフェスト URL

    CredentialType はプレゼンテーションにのみ必要であるため、発行のみを行う場合は厳密には必要ありません。
3. *appsettings.json* ファイルを保存します。

次の JSON は、完全な *appsettings.json* ファイルを示しています。

```json
{
  "VerifiedID": {
    "Endpoint": "https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/",
    "VCServiceScope": "3db474b9-6a0c-4840-96ac-1fceb342124f/.default",
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "ClientId": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "ClientSecret": "123456789012345678901234567890",
    "CertificateName": "[Or instead of client secret: Enter here the name of a certificate (from the user cert store) as registered with your application]",
    "DidAuthority": "did:web:...your-decentralized-identifier...",
    "CredentialType": "VerifiedCredentialExpert",
    "CredentialManifest":  "https://verifiedid.did.msidentity.com/v1.0/00001111-aaaa-2222-bbbb-3333cccc4444/verifiableCredentials/contracts/VerifiedCredentialExpert"
  }
}
```

### 最初の検証済みの資格情報エキスパート カードを発行する

これで、サンプル アプリケーションを実行して、最初の検証済み資格情報エキスパート カードを発行する準備ができました。

1. Visual Studio Code から、*Verifiable\_credentials\_DotNet* プロジェクトを実行します。 または、オペレーティング システムのコマンド ラインから次を実行します。

    ```
    cd active-directory-verifiable-credentials-dotnet\1-asp-net-core-api-idtokenhint
    dotnet build "AspNetCoreVerifiableCredentials.csproj" -c Debug -o .\bin\Debug\net6.
    dotnet run
    ```
2. 別のコマンド プロンプト ウィンドウで次のコマンドを実行します。 このコマンドは [ngrok](https://ngrok.com/) を実行して 5000 に URL を設定し、インターネット上で一般公開します。

    ```
    ngrok http 5000
    ```

    Note

    一部のコンピューターでは、`./ngrok http 5000` の形式でコマンドを実行する必要がある場合があります。
3. ngrok によって生成された HTTPS URL を開きます。

    [Image: ngrok のパブリック URL を取得する方法を示すスクリーンショット。]
4. Web ブラウザーから **[Get Credential](https://learn.microsoft.com/ja-jp/entra/verified-id/資格情報の取得)** を選択します。

    [Image: サンプル アプリから資格情報の取得を選択する方法を示すスクリーンショット。]
5. お使いのモバイル デバイスを使用して、Authenticator アプリで QR コードをスキャンします。 QR コードのスキャンの詳細については、[よくあるご質問](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#scanning-the-qr-code)のセクションを参照してください。

    [Image: QR コードをスキャンする方法を示すスクリーンショット。]
6. この時点で、このアプリまたは Web サイトが危険である可能性があることを警告するメッセージが表示されます。 **[Advanced] \(詳細設定)** を選択します。

    [Image: 警告メッセージに応答する方法を示すスクリーンショット。]
7. 危険な Web サイトの警告で、 **[Proceed anyways (unsafe)](このまま続行 (安全ではありません))** を選択します。 この警告が表示されるのは、ドメインが分散識別子 (DID) にリンクされていないためです。 ドメインを検証するには、「[ドメインを分散識別子 (DID) にリンクする](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)」に従います。 このチュートリアルでは、ドメインの登録をスキップし、 **[Proceed anyways (unsafe)](このまま続行 (安全ではありません))** を選択します。

    [Image: 危険な警告を続行する方法を示すスクリーンショット。]
8. QR コードをスキャンした画面に表示される PIN コードを入力するように求められます。 PIN によって、発行にさらなる保護レイヤーが追加されます。 PIN コードは、発行 QR コードが表示されるたびランダムに生成されます。

    [Image: PIN コードを入力する方法を示すスクリーンショット。]
9. PIN 番号を入力すると、**[資格情報の追加]** 画面が表示されます。 画面上部に、赤色で **[Not verified](https://learn.microsoft.com/ja-jp/entra/verified-id/未検証)** というメッセージが表示されます。 この警告は、前述のドメイン検証の警告に関連しています。
10. **[追加]** を 選択して、新しい検証可能な資格情報を受け入れます。

    [Image: 新しい資格情報の追加方法を示すスクリーンショット。]

おつかれさまでした！ 検証済み資格情報エキスパートの検証可能な資格情報を取得できました。

[Image: 新しく追加された検証可能な資格情報を示すスクリーンショット。]

サンプル アプリに戻ります。 資格情報が正常に発行されたことが示されます。

[Image: 検証可能な資格情報が正常に発行されたことを示すスクリーンショット。]

### 検証可能な資格情報の名前

検証可能な資格情報には、資格情報の名と姓の値に **Megan Bowen** が含まれています。 これらの値は、サンプル アプリケーションでハードコーディングされ、ペイロードでの発行時に検証可能な資格情報に追加されました。

実際のシナリオでは、ユーザーの詳細はアプリケーションによって ID プロバイダーからプルされます。 次のコード スニペットは、サンプル アプリケーションで名前が設定されている場所を示しています。

```csharp
//file: IssuerController.cs
[HttpGet("/api/issuer/issuance-request")]
public async Task<ActionResult> issuanceRequest()
  {
    ...
    // Here you could change the payload manifest and change the first name and last name.
    payload["claims"]["given_name"] = "Megan";
    payload["claims"]["family_name"] = "Bowen";
    ...
}
```
<!-- /MSL-PAGE -->
