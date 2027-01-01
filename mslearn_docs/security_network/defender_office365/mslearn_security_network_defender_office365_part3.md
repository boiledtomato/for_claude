# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Office 365 (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 45

---

<!-- MSL-PAGE {"url":"defender-office-365/email-authentication-dmarc-configure"} -->
## Microsoft 365 で電子メールを検証するように DMARC を設定する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure
- Summary: Domain-based Message Authentication, Reporting, and Conformance (DMARC) を構成して、組織から送信されたメッセージを検証する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

ドメイン ベースのメッセージ認証、レポート、準拠 (DMARC) は、Microsoft 365 organizationから送信されたメールを検証するための[電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)の方法です。 この検証は、ビジネス メールの侵害 (BEC)、ランサムウェア、その他のフィッシング攻撃で使用されるなりすまし送信者を防ぐのに役立ちます。

ドメインに対して DMARC を有効にするには、DNS で TXT レコードを作成します。 電子メール メッセージの DMARC 検証には、次の要素が含まれます。

- **MAIL FROM アドレスと FROM アドレスのドメインが揃っていることを確認します**。 [SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure) と [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) では、次のメール アドレス内のドメインが "align" (一致) する必要はありません。

    - **MAIL FROM アドレス**: SMTP 電子メール サーバー間のメッセージの送信に使用される電子メール アドレス。 このアドレスは、 `5321.MailFrom` アドレス、P1 送信者、またはエンベロープ送信者とも呼ばれます。
    - **差出人アドレス**: 電子メール クライアントのメッセージ送信者として表示される **[差** 出人ヘッダー] フィールドの電子メール アドレス。 このアドレスは、 `5322.From` アドレスまたは P2 送信者とも呼ばれます。

    これらのメール アドレスを異なるドメインで使用し、なりすましに使用する方法の詳細については、「 [インターネット メールで認証が必要な理由](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#why-internet-email-needs-authentication)」を参照してください。

    - DMARC では、SPF の結果を使用して、次の両方の条件を確認します。

        - メッセージは、MAIL FROM アドレス (SPF の基本的な要件) で使用されるドメインの承認されたソースから送信されました。
        - メッセージ内の MAIL FROM アドレスと From アドレスのドメインがアラインされます。 この結果を有効にするには、メッセージの有効なソースが From アドレス ドメインに存在する必要があります。
    - DMARC では、DKIM の結果を使用して、メッセージに署名したドメイン (**s=** セレクター値によって検証される **DKIM-Signature** ヘッダー フィールドの d**=** 値) が、From アドレスのドメインと一致することを確認します。

    説明されている SPF または DKIM チェックの一方または両方が合格した場合、メッセージは DMARC に合格します。 説明されている SPF チェックと DKIM チェックの両方が失敗した場合、メッセージは DMARC に失敗します。
- **DMARC ポリシー: DMARC** に失敗したメッセージ (拒否、検疫、または命令なし) を処理する方法を指定します。
- **DMARC レポート: レポート**を送信する場所を指定します。

    - 集計レポート (正と負の DMARC 結果の定期的な概要)。
    - フォレンジック レポート ( *エラー レポート*とも呼ばれます。ほぼ即時の DMARC エラーの結果は、配信不能レポートまたはバウンス メッセージに似ています)。

作業を開始する前に、メール ドメインに基づいて Microsoft 365 の DMARC について知る必要がある内容を次に示します。

- **メールに Microsoft Online Email ルーティング アドレス (MOERA) ドメイン (例: contoso.onmicrosoft.com) のみを使用する場合**: SPF と DKIM は既に \*.onmicrosoft.com ドメイン用に構成されていますが、Microsoft 365 管理センターの \*.onmicrosoft.com ドメインの DMARC TXT レコードを作成する必要があります。 手順については、「Microsoft 365 管理センターを使用して、Microsoft 365の *.onmicrosoft.com ドメインに DMARC TXT レコードを追加する」を参照してください。 \*.onmicrosoft.com ドメインの詳細については、「 ["onmicrosoft.com" ドメインがある理由」](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/domains-faq#why-do-i-have-an--onmicrosoft-com--domain)を参照してください。
- **メールに 1 つ以上のカスタム ドメイン (たとえば、contoso.com) を使用する場合**: まだ使用していない場合は、メールに使用するすべてのカスタム ドメインとサブドメインに SPF を構成する必要があります。 また、メッセージの署名に使用するドメインが From アドレスのドメインと一致するように、カスタム ドメインまたはサブドメインを使用して DKIM 署名を構成する必要もあります。 手順については、次の記事を参照してください。

    - [カスタム クラウド ドメインの有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)
    - [クラウド ドメインからメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)

    その後、この記事で説明されているように、カスタム ドメインの DMARC TXT レコードを構成する必要もあります。 また、次の考慮事項もあります。

    - **サブドメイン**:

        - 直接管理下にないメール サービス (一括メール サービスなど) の場合は、メインメール ドメイン (contoso.com など) ではなくサブドメイン (marketing.contoso.com など) を使用します。 これらのメール サービスから送信されたメールに関する問題が、メインメール ドメイン内のユーザーから送信されたメールの評判に影響を与えるのを望んでいません。 サブドメインの追加の詳細については、「 [カスタム サブドメインまたは複数のドメインを Microsoft 365 に追加できますか?](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/domains-faq#can-i-add-custom-subdomains-or-multiple-domains-to-microsoft-365)」を参照してください。
        - SPF と DKIM とは異なり、ドメインの DMARC TXT レコードは、独自の DMARC TXT レコードを持たないすべてのサブドメイン (存在しないサブドメインを含む) を自動的にカバーします。 つまり、サブドメインに DMARC TXT レコードを作成することで、サブドメインでの DMARC の継承を中断できます。 ただし、各サブドメインには、DMARC の SPF レコードと DKIM レコードが必要です。
    - **登録済みで未使用のドメインを所有している場合**: 電子メールや何か ( *パーク*されたドメインとも呼ばれます) に使用されていない登録済みドメインを所有している場合は、それらのドメインから電子メールが送信されないように、それらのドメイン内の DMARC TXT レコードを構成します。 電子メールに使用していない場合、**このディレクティブには \*.onmicrosoft.com ドメインが含まれます**。
- ***DMARC による受信*メールのチェックには、ヘルプが必要な場合があります**。Microsoft 365 への配信前に転送中のメッセージを変更するメール サービスを使用すると、サービスを信頼できる ARC シーラーとして識別できる場合があります。 信頼された ARC シーラーは、変更されたメッセージが DMARC チェックに自動的に失敗するのを防ぎます。 詳細については、「 次のステップ」を参照してください。

この記事の残りの部分では、DMARC TXT レコードの作成、カスタム ドメインの段階的なロールアウト、および Microsoft 365 での受信 DMARC 処理について説明します。

ヒント

Microsoft 365 管理センターで **\*.onmicrosoft.com ドメイン**の DMARC TXT レコードを作成するには、「Microsoft 365 管理センターを使用して、Microsoft 365の *.onmicrosoft.com ドメインの DMARC TXT レコードを追加する」を参照してください。

Microsoft 365 には、 **カスタム** ドメイン内の DMARC TXT レコードを管理するための管理ポータルや PowerShell コマンドレットはありません。 代わりに、ドメイン レジストラーまたは DNS ホスティング サービス (多くの場合は同じ会社) で DMARC TXT レコードを作成します。

Microsoft 365 のドメイン所有権証明 TXT レコードを多くのドメイン レジストラーで作成する手順が提供されています。 DMARC TXT レコードを作成するための出発点として、次の手順を使用できます。 詳細については、[「DNS レコードを追加してドメインに接続する」](https://learn.microsoft.com/ja-jp/Microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)を参照してください。

DNS 構成に慣れていない場合は、ドメイン レジストラーに問い合わせてヘルプを依頼してください。

### DMARC TXT レコードの構文

DMARC TXT レコードは RFC [7489](https://datatracker.ietf.org/doc/html/rfc7489) で完全に説明されています。

Microsoft 365 のドメインの DMARC TXT レコードの基本的な構文は次のとおりです。

**ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; <DMARC policy>; <Percentage of DMARC failed mail subject to DMARC policy>; <DMARC reports>`

または

**ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=<reject | quarantine | none>; pct=<0-100>; rua=mailto:<DMARCAggregateReportURI>; ruf=mailto:<DMARCForensicReportURI>`

例:

**ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=reject; pct=100; rua=mailto:rua@contoso.com; ruf=mailto:ruf@contoso.com`

- `_dmarc`ホスト名の値が必要です。
- `v=DMARC1;` は、TXT レコードを DMARC TXT レコードとして識別します。
- **DMARC ポリシー: DMARC** に失敗したメッセージ (拒否、検疫、またはアクションなし) を宛先メール システムに通知します。

    - `p=reject`: メッセージは拒否する必要があります。 メッセージに対して実際に何が起こるかは、宛先のメール システムによって異なりますが、通常、メッセージは破棄されます。
    - `p=quarantine`: メッセージは受け入れられますが、マークする必要があります。 メッセージに対して実際に何が起こるかは、送信先のメール システムによって異なります。 たとえば、メッセージがスパムとして検疫されたり、迷惑メール Email フォルダーに配信されたり、件名またはメッセージ本文に識別子が追加された受信トレイに配信されたりすることがあります。
    - `p=none`: DMARC に失敗するメッセージに推奨されるアクションはありません。 メッセージの動作は、宛先メール システムの電子メール保護機能によって異なります。 この値は、 DMARC ポリシーのテストとチューニングに使用します。

    ヒント

    宛先のメール サービスによる DMARC チェックに失敗した Microsoft 365 内のドメインからの送信メールは、そのドメインの DMARC ポリシーが  または `p=reject` の場合、`p=quarantine` を経由してルーティングされます。 この動作にオーバーライドはありません。
- **DMARC ポリシーの対象となる DMARC メールの失敗の割合: DMARC に失敗した**メッセージの数 (パーセンテージ) に DMARC ポリシーが適用されていることを宛先メール システムに通知します。 たとえば、 `pct=100` は、DMARC に失敗したすべてのメッセージが DMARC ポリシーを適用することを意味します。 DMARC ポリシーのテストとチューニングには、100 未満の値を使用します。 `pct=`を使用しない場合、既定値は`pct=100`。
- **DMARC レポート**:

    - **DMARC 集計レポート URI**: `rua=mailto:` 値は、DMARC 集計レポートを送信する場所を識別します。 集計レポートには、次のプロパティがあります。

        - 集計レポートを含む電子メール メッセージは、通常、1 日に 1 回送信されます (レポートには前日の DMARC 結果が含まれます)。 [件名] 行には、レポートを送信した宛先ドメイン (提出者) と DMARC 結果のソース ドメイン (レポート ドメイン) が含まれます。
        - DMARC データは、GZIP 圧縮の可能性が高い XML 電子メール添付ファイル内にあります。 XML スキーマは RFC [7489 の付録 C](https://datatracker.ietf.org/doc/html/rfc7489#appendix-C)で定義されています。 レポートには、次の情報が含まれています。
            - ドメインを使用してメールを送信するサーバーまたはサービスの IP アドレス。
            - サーバーまたはサービスが DMARC 認証に合格するか失敗するか。
            - DMARC 認証に失敗したメールに対して DMARC が実行するアクション (DMARC ポリシーに基づく)。

        ヒント

        集計レポートの情報は膨大であり、解析が困難な場合があります。 データを理解するために、DMARC レポートには次のオプションを使用できます。

        - PowerShell またはMicrosoft Power BIを使用して自動化を作成します。
        - 外部サービスを使用します。 サービスの一覧については、 https://www.microsoft.com/misapartnercatalogの Microsoft インテリジェント セキュリティ アソシエーション (MISA) カタログで DMARC を検索します。 DMARC レポート サービスは、DMARC TXT レコードに必要なカスタム値を記述します。
    - **DMARC フォレンジック レポート URI**: `ruf=mailto:` 値は、DMARC フォレンジック レポート (DMARC エラー レポートとも呼ばれます) を送信する場所を識別します。 レポートは生成され、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) のような DMARC エラーの直後に送信されます。

    ヒント

    DMARC 集計レポートを定期的に確認して、ドメインからのメールの送信元を監視し、意図しない DMARC エラー (誤検知) をチェックする必要があります。

    個々の宛先メール システムは、DMARC レポートを送信する責任を負います。 DMARC レポートの量と種類は、organizationから送信されるメールの量と種類が異なるのと同じ方法で異なります。 たとえば、休日のメール量が少なくなり、組織のイベント中のメール量が増えるとします。 特定のユーザーを指定して DMARC レポートを監視し、特定のメールボックスまたは Microsoft 365 グループを使用して DMARC レポートを受信することをお勧めします (ユーザーのメールボックスにレポートを配信しないでください)。

DMARC の詳細については、次のリソースを使用します。

- M[3](https://www.m3aawg.org/activities/training/dmarc-training-series)AAWG からの ^DMARC トレーニング シリーズ^ (メッセージング、マルウェア、モバイル不正使用防止作業グループ)。
- https://dmarc.org の情報。

### Microsoft 365 管理センターを使用して、Microsoft 365 で \*.onmicrosoft.com ドメインの DMARC TXT レコードを追加する

Microsoft 365 管理センターに \*.onmicrosoft.com ドメインの DMARC TXT レコードを追加するには、次の手順を実行します。

1. https://admin.microsoft.comのMicrosoft 365 管理センターで、[**すべて表示**&gt;**Settings**&gt;**Domains**] を選択します。 または、[ **ドメイン]** ページに直接移動するには、 https://admin.microsoft.com/Adminportal/Home#/Domainsを使用します。
2. [**ドメイン**] ページで、ドメイン名の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧から \*.onmicrosoft.com ドメインを選択します。
3. 開いたドメインの詳細ページで、[ **DNS レコード** ] タブを選択します。
4. [**DNS レコード**] タブで、[レコードの追加] 選択します。
5. 開 **いた [カスタム DNS レコードの追加]** ポップアップで、次の設定を構成します。

    - **型**: **TXT (テキスト)** が選択されていることを確認します。
    - **TXT 名**: 「 `_dmarc`」と入力します。
    - **TXT 値**: 「 `v=DMARC1; p=reject`」と入力します。

        ヒント

        DMARC 集計レポートと DMARC フォレンジック レポートの宛先を指定するには、構文 `v=DMARC1; p=reject; rua=mailto:<emailaddress>; ruf=mailto:<emailaddress>`を使用します。 たとえば、「 `v=DMARC1; p=reject; rua=mailto:rua@contoso.onmicrosoft.com; ruf=mailto:ruf@contoso.onmicrosoft.com` 」のように入力します。

        の MISA カタログの DMARC レポート ベンダーは、DMARC の結果を簡単に表示および解釈できます。
    - **TTL**: **1 時間** が選択されていることを確認します。

    [ **カスタム DNS レコードの追加** ] ポップアップが完了したら、[保存] を選択 **します**。

### Microsoft 365 でアクティブなカスタム ドメインの DMARC を設定する

ヒント

カスタム ドメインまたはサブドメインの DMARC を構成する前に、[SPF TXT レコードを作成](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure#spf-txt-records-for-custom-domains-in-microsoft-365)し、Microsoft 365で電子メールを送信するために使用するすべてのカスタム ドメインとサブドメインの [DKIM 署名を構成](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure#use-the-defender-portal-to-enable-dkim-signing-of-outbound-messages-using-a-custom-domain)する必要があります。

Microsoft 365 ドメイン用に DMARC を段階的に設定することをお勧めします。 目標は、すべてのカスタム ドメインとサブドメインの `p=reject` DMARC ポリシーにアクセスすることですが、意図しない DMARC エラーが原因で宛先メール システムが良好なメールを拒否するのを防ぐために、途中でテストして検証する必要があります。

DMARC ロールアウト プランでは、次の手順を使用する必要があります。 メールの量が少ないドメインまたはサブドメインから開始し、潜在的なメール ソースが少ない (不明なソースからの正当なメールがブロックされる可能性が低い):

1. `p=none`の DMARC ポリシーから開始し、ドメインの結果を監視します。 例:

    **marketing.contoso.com の DMARC TXT レコード**:

    **ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=none; pct=100; rua=mailto:rua@marketing.contoso.com; ruf=mailto:ruf@marketing.contoso.com`

    DMARC 集計レポートと DMARC フォレンジック レポートは、DMARC チェックに合格および失敗するメッセージの数とソースを示します。 正当なメール トラフィックの量が DMARC によってカバーされているか、またはカバーされていないかを確認し、問題のトラブルシューティングを行うことができます。 また、送信されている不正なメッセージの数と、送信元を確認することもできます。
2. DMARC ポリシーを `p=quarantine` に引き上げ、そのドメインの結果を監視してください。

    `p=none`の影響を十分に監視した後、ドメインの`p=quarantine`に DMARC ポリシーを増やすことができます。 例:

    **marketing.contoso.com の DMARC TXT レコード**:

    **ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=quarantine; pct=100; rua=mailto:rua@marketing.contoso.com; ruf=mailto:ruf@marketing.contoso.com`

    `pct=`値を使用して、より多くのメッセージに徐々に影響を与え、結果を確認することもできます。 たとえば、次の単位で動かすことができます。

    - `pct=10`
    - `pct=25`
    - `pct=50`
    - `pct=75`
    - `pct=100`
3. DMARC ポリシーを `p=reject` に引き上げ、そのドメインの結果を監視してください。

    `p=quarantine`の影響を十分に監視した後、ドメインの`p=reject`に DMARC ポリシーを増やすことができます。 例:

    **marketing.contoso.com の DMARC TXT レコード**:

    **ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=reject; pct=100; rua=mailto:rua@marketing.contoso.com; ruf=mailto:ruf@marketing.contoso.com`

    `pct=`値を使用して、より多くのメッセージに徐々に影響を与え、結果を確認することもできます。
4. ボリュームの増加や複雑さの残りのサブドメインに対して前の 3 つの手順を繰り返し、最後の親ドメインを保存します。

    ヒント

    大量の正当なメールをブロックすることはユーザーには受け入れられませんが、誤検知を受け取ることをほとんど避けられません。 DMARC レポートで明らかにされた問題に、ゆっくりと体系的に対処します。 の MISA カタログの DMARC レポート ベンダーは、DMARC の結果を簡単に表示および解釈できます。
5. サブドメインは親ドメインの DMARC TXT レコード設定を継承します。サブドメイン内の別の DMARC TXT レコードでオーバーライドできます。 ドメインとすべてのサブドメインでの DMARC の設定が完了し、DMARC 設定が親ドメインとすべてのサブドメインで実質的に同一である場合は、サブドメイン内の DMARC TXT レコードを排除し、親ドメインの 1 つの DMARC TXT レコードに依存できます。

### Microsoft 365 のパークされたドメインの DMARC TXT レコード

ヒント

メールを送信しないパークされたドメインに対して推奨される [SPF TXT レコードについては、「カスタム クラウド ドメインの SPF TXT レコード](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure#spf-txt-records-for-custom-domains-in-microsoft-365)」を参照してください。 「 [クラウド ドメインからのメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)」で説明されているように、DKIM CNAME レコードは、パークされたドメインには推奨されません。

1. インターネット上の誰もメールの受信を想定していないドメインを登録した場合は、ドメインのドメイン レジストラーで次の DMARC TXT レコードを作成します。

    **ホスト名**: `_dmarc`**TXT 値**: `v=DMARC1; p=reject;`

    - 既定値は`pct=`であるため、`pct=100`値は含まれません。
    - ドメイン内の送信者から有効なメールを送信する必要がないため、このシナリオでは、 `rua=mailto:` と `ruf=mailto:` の値は間違いなく必要ありません。
2. \*.onmicrosoft.com ドメインを使用してメールを送信しない場合は、 *.onmicrosoft.com ドメインの DMARC TXT レコードも追加する必要があります。

### Microsoft 365 への受信メールの DMARC

次の機能と動作は、受信メッセージの DMARC Microsoft 365評価する方法と、DMARC レポートが送信されるかどうかに影響します。

- [すべてのクラウド メールボックスの次の組み込みのセキュリティ機能は、](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)受信メールの DMARC チェックに影響します。

    - メッセージをチェックしたフィッシング対策ポリシーで [スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) が有効か無効か。 スプーフィング インテリジェンスを無効にすると、*複合認証*チェックからの[暗黙的な](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)スプーフィング保護のみが無効になります。
    - メッセージをチェックしたなりすまし対策ポリシーで、**メッセージがなりすましとして検出された場合に DMARC レコード ポリシーを適用する** 設定が有効か無効か、および送信元ドメインの DMARC ポリシー（DMARC TXT レコード内の `p=quarantine` または `p=reject`）に基づく指定されたアクション。

    詳細については、「 [スプーフィング保護と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。

    フィッシング対策ポリシーでこれらの設定の既定値を確認するには、「[すべてのクラウド メールボックスのフィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-for-all-cloud-mailboxes)設定」の表の設定値をチェックします。
- Microsoft 365 では、ソース ドメインの DMARC TXT レコードに有効な `ruf=mailto:` アドレスが存在する場合でも、DMARC フォレンジック レポート (DMARC エラー レポートとも呼ばれます) は送信されません。
- Microsoft 365 は、MICROSOFT 365 ドメインの MX レコードが Microsoft 365 を直接指している限り、DMARC TXT レコード内の有効な `rua=mailto:` アドレスを持つすべてのドメインに DMARC 集計レポートを送信します。

    Microsoft 365 (Microsoft 365 以外の場所にある MX レコード ポイント) に配信する前に、Microsoft 以外のサービスまたはデバイスを介してインターネット メールをルーティングした場合、DMARC 集計レポートは送信されません。 この制限には、コネクタを使用して Microsoft 365 にルーティングされる前に、メールがオンプレミス環境に配信されるハイブリッド シナリオが含まれます。

    ヒント

    Microsoft 以外のサービスまたはデバイスが Microsoft 365 に送信されるメールの前に配置されている場合、 [コネクタの拡張フィルター](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) 処理 ( *スキップ リスト*とも呼ばれます) は、SPF、DKIM (サービスがメッセージを変更した場合)、DMARC 検証のインターネット メッセージのソースを正しく識別します。

### DMARC のトラブルシューティング

DMARC エラー、原因、修正プログラムのクイック リファレンス テーブルについては、「 [Microsoft 365 での電子メール認証のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-troubleshoot)」を参照してください。

このセクションでは、一般的な DMARC エラーの診断と解決、さまざまな DMARC ポリシーに対する Microsoft 365 の動作の理解、DMARC 集計レポートとフォレンジック レポートの解釈に役立ちます。

[Image: DMARC トラブルシューティング プロセスの図]

#### 位置合わせ不良診断

「 クラウド送信者の差出人アドレス ドメインを検証するように DMARC を設定する」で説明されているように、 **少なくとも 1 つの** アラインメント チェックが成功した場合 (SPF または DKIM) にメッセージが DMARC に合格します。 **両方**のアラインメント チェックが失敗した場合にのみ、メッセージが DMARC に失敗します。

##### アライメント モード

DMARC TXT レコード内の `aspf` (SPF) タグと `adkim` (DKIM) タグは、From ドメインが認証されたドメインとどの程度厳密に一致する必要があるかを制御します。 どちらも省略可能であり、既定値は `r` (リラックス) ですが、 `s` (strict) も使用できます。 次の例は、厳密な SPF アラインメント (`aspf=s`) と緩やかな DKIM アラインメント (`adkim=r`) を使用する DMARC TXT レコードを示しています。

```text
Hostname: _dmarc
TXT value: v=DMARC1; p=reject; aspf=s; adkim=r; pct=100; rua=mailto:dmarc@contoso.com
```

- **リラックス** (`r`、既定値): 組織ドメイン (ルート ドメイン) が一致している必要があります。 サブドメインは許可されます。
- **Strict** (`s`): FQDN は正確に一致する必要があります。 サブドメインが一致しません。

注:

`aspf`タグと`adkim` タグは独立しています。 例に示すように、それぞれ異なるモードを使用できます。 *いずれかの*アラインメントチェックが成功した場合、メッセージは DMARC を渡します。そのため、一方のチェックに対する厳密なエラーは、もう一方のチェックがリラックスしたアラインメントで渡されるかどうかは関係ありません。

**例**:

| 送信元アドレス | MAIL FROM / DKIM-Signature d= アドレス | リラックス (`r`) | 厳密 (`s`) |
| --- | --- | --- | --- |
| `user@contoso.com` | `contoso.com` | ✅ 合格 | ✅ 合格 |
| `user@contoso.com` | `bounces.contoso.com` | ✅ 合格 | ❌ 失敗 |
| `user@marketing.contoso.com` | `contoso.com` | ✅ 合格 | ❌ 失敗 |
| `user@contoso.com` | `contoso.onmicrosoft.com` | ❌ 失敗 | ❌ 失敗 |
| `user@contoso.com` | `adatum.net` | ❌ 失敗 | ❌ 失敗 |

##### 一般的なアライメントエラーのシナリオ

次の表に、一般的な DMARC アラインメント エラー シナリオ、その症状、根本原因、推奨される修正プログラムを示します。

| シナリオ | 症状 | 根本原因 | 解決策 |
| --- | --- | --- | --- |
| Microsoft 以外のサービスがユーザーに代わって送信する | SPF は adatum.com に渡されますが、DMARC は失敗します | MAIL FROM では、サービスのドメイン ( `bounce.adatum.com`など) が使用され、ドメインとの DKIM 署名は使用されません | サービスでドメインとの DKIM 署名を構成 **するか** 、MAIL FROM をドメイン/サブドメインに変更する |
| Microsoft 365 自動転送 | DMARC が宛先で失敗する | 転送はエンベロープ送信者を変更します。DKIM 署名が壊れる可能性がある | 宛先で ARC 信頼済みシーラーを使用するか、DKIM を使用します (本文が変更されていない場合、転送は存続します) |
| サブドメインが厳密な配置で送信する | `aspf=s` はサブドメイン送信者で障害を引き起こす | MAIL FROM は `sub.contoso.com` ですが、From は `contoso.com` | `aspf=r` (リラックス) に変更するか、From アドレスがサブドメインと一致することを確認します |
| DKIM 署名ドメインの不一致 | DKIM はパスしますが、DMARC はまだ失敗します | DKIM `d=` 値 (たとえば、 `adatum.com`) が From domain (`contoso.com`) と一致しない | ドメインを使用してサービスでカスタム DKIM 署名を構成する |
| 共有メールボックスまたは配布グループ | DMARC が断続的に失敗する | Reply-From またはリダイレクトによりエンベロープアドレスが変更される | DKIM が保持されていることを確認する。中間サービス向けに ARC の利用を検討する。 |

##### メッセージ ヘッダーから配置エラーを診断する

**手順 1**: メッセージ ヘッダーを開き、Microsoft 365から **Authentication-Results** ヘッダーを見つけます。 次の例は、SPF と DKIM の両方が個別に渡される Authentication-Results ヘッダーを示していますが、どちらのドメインも From アドレス ドメインと一致しないため、DMARC は失敗します。

```text
Authentication-Results: spf=pass (sender IP is 198.51.100.10)
  smtp.mailfrom=bounces.adatum.com; dkim=pass (signature was verified)
  header.d=adatum.com; dmarc=fail action=oreject
  header.from=contoso.com;compauth=fail reason=000
```

**手順 2**: アライメントエラーを特定する:

| 確認 | ヘッダー フィールド | 例内の値 | From (`contoso.com`) に合わせますか? |
| --- | --- | --- | --- |
| SPF アラインメント | `smtp.mailfrom=` | `bounces.adatum.com` | ❌ いいえ (別の組織ドメイン) |
| DKIM アライメント | `header.d=` | `adatum.com` | ❌ いいえ (別の組織ドメイン) |
| DMARC の結果 | `dmarc=` | `fail` | どちらのチェックも失敗しました |

**手順 3**: 次の質問に回答して、修正プログラムを決定します。

1. MAIL FROM アドレスをドメイン (たとえば、bounces.adatum.com ではなく bounces.contoso.com) に変更できますか?
    - **はい**: SPF の配置を修正するように、サービスで MAIL FROM の変更を構成します。
    - **いいえ**: 代わりに DKIM アライメントを使用します (手順 2 に進みます)。
2. サービスはドメイン (d=contoso.com) で署名できますか?
    - **はい**: サービスでカスタム DKIM 署名を構成します。
    - **いいえ**: サブドメイン戦略を検討します。
        - サブドメインから送信します (たとえば、sub.contoso.com)。
        - そのサブドメインの別の DMARC レコードを発行します。
        - サービスで d=sub.contoso.com を使用して DKIM 署名を行います。

##### PowerShell で最近のメッセージの配置を確認する

[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次のコマンドを実行します。

```powershell
# Get recent messages and check authentication results
$messages = Get-MessageTrace -StartDate (Get-Date).AddDays(-1) -EndDate (Get-Date) -PageSize 100

foreach ($msg in $messages) {
    $details = Get-MessageTraceDetail -MessageTraceId $msg.MessageTraceId -RecipientAddress $msg.RecipientAddress
    $authEvent = $details | Where-Object { $_.Event -eq "Receive" }
    if ($authEvent.Detail -match "dmarc=fail") {
        Write-Output "DMARC FAIL: From=$($msg.SenderAddress), Subject=$($msg.Subject)"
    }
}
```

#### Microsoft 365 の動作に対する DMARC ポリシーの影響

「受信メールの DMARC」で説明されているように、Microsoft 365 の動作は[**DMARC レコードの優先] ポリシー**設定によって異なります。 詳細については、「 [スプーフィング保護と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。

次の概要は、**DMARC レコード ポリシー**が**オン** (推奨) の場合に **DMARC に失敗**する受信メッセージの一般的な動作を示しています。

| 送信者の DMARC ポリシー | メッセージの処理 | Authentication-Results | CompAuth |
| --- | --- | --- | --- |
| `p=none` | DMARC 固有のアクションはありません。 その他のフィルター処理は引き続き適用されます。 | `dmarc=fail action=none` | 複合認証 (SPF、DKIM、スプーフィング インテリジェンス) に基づく |
| `p=quarantine` | 迷惑メール Email フォルダー (検疫用に構成可能) | `dmarc=fail action=quarantine` | `compauth=fail reason=100` |
| `p=reject` | SMTP 中に拒否 (`550 5.7.1`) | `dmarc=fail action=oreject` | `compauth=fail reason=100` |

注意

正当な送信者に対して `p=reject` を上書きする場合は、注意してください。 DMARC が失敗した送信者 (転送済みメール、メーリング リストなど) から、organizationが正当にメールを受信する場合は、次のいずれかの方法を使用します。

- 送信者を [信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure) として構成します (推奨)。
- スパム フィルター処理をスキップする特定の条件 (送信者 IP + 送信者ドメイン) を含むメール フロー ルールを作成します。
- [テナントの許可/ブロック] リストに許可エントリを追加します (一時的な有効期限は 30 日です)。

##### Authentication-Results の DMARC アクション値

**Authentication-Results** ヘッダーには、次の DMARC アクション値が表示される場合があります。

| アクション値 | 意味 |
| --- | --- |
| `action=none` | 送信者が `p=none` を公開しました；何も実行されませんでした |
| `action=quarantine` | 送信者が `p=quarantine` を公開。メッセージは隔離または迷惑メールとして処理されました |
| `action=oreject` | 送信者が発行した `p=reject`;メッセージが拒否されました ("o" = 配信元) |
| `action=pct.quarantine` | 送信者は、`p=quarantine` が 100 未満の `pct=` を公開しました。このメッセージはサンプリング対象の割合に含まれていました |
| `action=pct.reject` | 送信者は、`p=reject` が 100 未満の `pct=` を公開しました。このメッセージはサンプリング対象の割合に含まれていました |

#### DMARC レポートの解釈

このセクションでは、受信者が `rua` アドレスと `ruf` アドレスに送信する DMARC 集計レポートとフォレンジック レポートを解釈するのに役立ちます。 DMARC TXT レコードの `rua` 値と `ruf` 値の構成については、「 DMARC TXT レコードの構文」を参照してください。

##### 集計レポート

次の例は、集計レポートの XML 構造を示しています。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<feedback>
  <report_metadata>
    <org_name>microsoft.com</org_name>           <!-- Reporting organization -->
    <email>dmarceng@microsoft.com</email>
    <report_id>unique-report-id</report_id>
    <date_range>
      <begin>1700000000</begin>                   <!-- Unix timestamp: start -->
      <end>1700086400</end>                       <!-- Unix timestamp: end -->
    </date_range>
  </report_metadata>

  <policy_published>
    <domain>contoso.com</domain>                  <!-- Your domain -->
    <adkim>r</adkim>                              <!-- DKIM alignment mode -->
    <aspf>r</aspf>                                <!-- SPF alignment mode -->
    <p>reject</p>                                 <!-- Domain policy -->
    <sp>quarantine</sp>                           <!-- Subdomain policy -->
    <pct>100</pct>                                <!-- Percentage -->
  </policy_published>

  <record>
    <row>
      <source_ip>198.51.100.10</source_ip>        <!-- Sending IP -->
      <count>1523</count>                         <!-- Number of messages -->
      <policy_evaluated>
        <disposition>none</disposition>           <!-- What receiver did -->
        <dkim>pass</dkim>                         <!-- DKIM alignment result -->
        <spf>fail</spf>                           <!-- SPF alignment result -->
      </policy_evaluated>
    </row>
    <identifiers>
      <header_from>contoso.com</header_from>      <!-- From address domain -->
      <envelope_from>bounces.adatum.com</envelope_from>
    </identifiers>
    <auth_results>
      <dkim>
        <domain>contoso.com</domain>
        <result>pass</result>
        <selector>selector1</selector>
      </dkim>
      <spf>
        <domain>bounces.adatum.com</domain>
        <result>pass</result>                     <!-- SPF passed but... -->
      </spf>
    </auth_results>
  </record>
</feedback>
```

##### 集計レポートの読み取り

DMARC 集計レポートの最も重要なフィールドを解釈し、実行するトラブルシューティング アクションを決定するには、次の表を使用します。

| XML 要素 | それがあなたに伝えるもの | トラブルシューティング アクション |
| --- | --- | --- |
| `<source_ip>` | メッセージを送信した IP アドレス | これが正当な送信者か未承認かの特定 |
| `<count>` | このソースからのメッセージの数 | 不明な IP からの高カウント = なりすましの可能性 |
| `<disposition>` | 受信側が実行した操作 (`none`、 `quarantine`、 `reject`) | 受信者がポリシーを受け入れているかどうかを確認する |
| `<dkim>` は `<policy_evaluated>` の下 | DKIM が**整合している**かどうか（単にパスしているだけでなく） | `fail` = DKIM ドメインが From ドメインと一致しない |
| `<spf>` は `<policy_evaluated>` の下 | SPF が**アラインメントされている**かどうか (単にパスしているだけでなく) | `fail` = MAIL FROM ドメインが From ドメインと一致しない |
| `<domain>` は `<auth_results><spf>` の下 | SPF がチェックされたドメイン | From domain と異なる場合 = 整合性の問題 |
| `<domain>` は `<auth_results><dkim>` の下 | DKIM 署名ドメイン | DMARC アラインメントの From ドメインと一致する必要がある |
| `<result>` は `<auth_results>` の下 | 未加工の SPF/DKIM の合格/不合格 (アライメントチェック前) | `pass` + アライメント `fail` = クラシックアライメントの問題 |

ヒント

集約レポートからの最も重要な分析情報は、 **認証パス** と **アラインメント パス**のギャップを特定することです。

- `<auth_results><spf><result>pass</result>` + `<policy_evaluated><spf>fail</spf>` = SPF が渡されましたが、ドメインが一致しません。
- この組み合わせは、送信者が承認されている (SPF パス) が DMARC に対して適切に構成されていないことを意味します (アラインメントが失敗します)。

##### 一般的な集計レポート パターンと修正

次の表は、集計レポートで見つかる一般的なパターンと、それらが通常必要とするアクションを示しています。

| レポートのパターン | 解釈 | 修正 |
| --- | --- | --- |
| 既知の IP、SPF auth=pass、SPF aligned=fail | 間違った MAIL FROM ドメインを持つ正当なサービス | MAIL FROM でドメインを使用するようにサービスを構成するか、ドメインで DKIM 署名を設定する |
| 既知のIPアドレス、DKIM auth=pass、DKIM aligned=fail | サービスが独自のドメインで DKIM に署名する | サービスでカスタム DKIM を構成する `d=contoso.com` |
| 未知のIP、大量の試行、すべて失敗 | なりすまし/フィッシングキャンペーンの可能性 | アクションは必要ありません。 DMARC ポリシーが受信者を保護しています。 |
| 既知の IP アドレス (Microsoft 365)、SPF aligned=pass | 通常の Microsoft 365 メール フロー | 健康。 アクションは必要ありません。 |
| 正当なサービスからのボリュームが少ない、SPF + DKIM が失敗する | サービスは SPF に含まれず、DKIM 署名には含まれません | SPF レコードにサービスを追加したり、DKIM を構成したりします |
| 転送されたメール (メーリング リスト IP)、すべて失敗する | メール転送は SPF を破綻させ、本文の変更は DKIM を破綻させます | 転送されたメールの場合は正常です。 ARC を使用するか、一部のエラーを受け入れます。 |

##### フォレンジック レポート

「受信メールの DMARC」セクションで説明されているように、Microsoft 365 はフォレンジック レポートを送信しません。 ただし、他のプロバイダーから受け取る場合があります。 次の表では、2 つのレポートの種類を比較します。

| アスペクト | 集計レポート (`rua`) | フォレンジック レポート (`ruf`) |
| --- | --- | --- |
| **Frequency** | 毎日 (通常) | ほぼリアルタイム (エラーごと) |
| **Content** | ソース IP 別の概要統計 | 個々のメッセージの詳細 |
| **Volume** | レポーターごとに 1 日あたり 1 つのレポート | エラーごとに 1 つのレポート (大量になる可能性があります) |
| **プライバシー** | IP アドレスと件数のみ | メッセージ ヘッダー/本文が含まれる場合があります (編集済み) |
| **サポート** | レシーバーで広くサポートされています | 制限付きサポート (多くの受信者が ruf を送信しない) |
| **ユースケース** | 傾向分析、不明な送信者の識別 | 特定のエラーのデバッグ、フォレンジック調査 |

注:

Microsoft 365 のメッセージごとのエラーの詳細が必要な場合は、フォレンジック レポートの代わりにメッセージ トレースとメッセージ ヘッダー分析を使用します。

次の例は、メッセージが DMARC に失敗したときに受信者が `ruf` アドレスに送信する DMARC フォレンジック レポート (AFRF/RFC 6591 形式) の構造を示しています。 `Feedback-Type`、`Source-IP`、`Authentication-Results`の各フィールドを探して、エラーの詳細を特定します。

```text
From: noreply-dmarc-support@fabrikam.com
To: ruf@contoso.com
Subject: Report Domain: contoso.com Submitter: fabrikam.com

Feedback-Type: auth-failure
User-Agent: fabrikam.com/dmarc-reporter
Version: 1
Original-Mail-From: bounces@adatum.com
Arrival-Date: Mon, 15 Jan 2024 10:30:00 -0000
Source-IP: 198.51.100.10
Authentication-Results: fabrikam.com; dmarc=fail (p=reject)
  header.from=contoso.com
Reported-Domain: contoso.com
Original-Envelope-Id: <abc123@mail.adatum.com>
```

##### DMARC レポートのベスト プラクティス

DMARC レポートを効果的に管理するには、次のベスト プラクティスを使用します。

| 推奨事項 | 詳細 |
| --- | --- |
| `rua`用に専用メールボックスを使用する | 共有メールボックス ( `dmarc-reports@contoso.com`など) を作成します。 個々のユーザー メールボックスを使用しないでください。 |
| Microsoft 365 グループを使用する | グループにより、セキュリティ チームのコラボレーションと共有アクセスが向上します |
| DMARC レポート サービスを検討する | DMARC レポート サービスは、XML をダッシュボードに解析します。 [MISA カタログ](https://www.microsoft.com/misapartnercatalog)で DMARC を検索します。 |
| `rua`のみで開始する | 必要に応じて、後で `ruf` を追加します。 フォレンジック レポートは大量に生成される可能性があります。 |
| 定期的に監視する | 初期デプロイ中に毎週集計レポートを確認します。月 1 回安定 |
| 現実的な期待値を設定する | すべての受信者がレポートを送信するわけではありません。 通常、総メール量の70～90%をカバーします。 |

##### クロスドメイン レポート

DMARC `rua` または `ruf` アドレスが、監視対象 **のドメインとは異なるドメイン** にある場合、受信ドメインは、レポート配信を承認する DNS TXT レコードを発行する必要があります。

**例**: `contoso.com` の DMARC は `dmarc@fabrikam.com` にレポートを送信します

`fabrikam.com`に代わって DMARC レポートを受信する`contoso.com`を承認するには、`fabrikam.com`の管理者が次の DNS TXT レコードを発行する必要があります。

```text
Hostname: contoso.com._report._dmarc
Type: TXT
Value: v=DMARC1;
```

このレコードがないと、受信側は DMARC レポートを外部アドレスに配信しません。

#### DMARC のトラブルシューティングのクイック リファレンス

次の表は、一般的な DMARC 症状、その原因、診断手順、および解決策のクイック リファレンスを示しています。

| 症状 | 考えられる原因 | 診断手順 | 解決策 |
| --- | --- | --- | --- |
| `dmarc=fail` SPF と DKIM の両方が個別に渡されます | 配置エラー: ドメインが From と一致しない | Authentication-Results で `smtp.mailfrom=` と `header.d=` と `header.from=` を確認する | 配置されたドメインを使用して SPF/DKIM を構成する |
| `dmarc=bestguesspass` | From ドメインに対して DMARC レコードが発行されていない | `_dmarc.domain.com` TXT レコードを照会する | Microsoft は合格と推定します。 明示的な DMARC レコードを発行します。 |
| `dmarc=fail action=oreject` しかしメッセージは配信済み | **DMARC を適用する** が無効になっている、または許可リスト/オーバーライドが設定されている | フィッシング対策ポリシーの設定とテナントの許可/ブロックリストを確認する | 厳密な適用が必要な場合は、 **DMARC レコード ポリシー** の適用を有効にする |
| `dmarc=fail` 転送されたメッセージの場合 | 転送によって SPF アライメントが崩れ、本文の変更によって DKIM が破綻します | メッセージが中継局を通過したかどうかを確認する (X-MS-Exchange ヘッダー) | 転送サービスの信頼できる ARC シーラーを構成する |
| `dmarc=fail` Microsoft SaaS 以外の送信者の場合 | サービスは、MAIL FROM と DKIM で独自のドメインを使用します `d=` | サービスの IP の集計レポートを確認する | サービスでカスタム DKIM 署名を構成する + MAIL FROM を調整する |
| `dmarc=temperror` または `dmarc=permerror` | DMARC レコードの取得に関する DNS の問題 (タイムアウト、構文エラー) | で DMARC レコード構文を検証する `nslookup -type=TXT _dmarc.domain.com` | DNS 構文エラーを修正します。`_dmarc` TXT レコードが 1 つだけ存在することを確認します |
| `compauth=fail reason=000` | 複合認証に失敗しました (明示的な失敗) | すべての認証結果 (SPF、DKIM、DMARC、ARC) を確認する | 基になる SPF/DKIM/DMARC の問題を修正する |
| `compauth=fail reason=100` | DMARC 明示的にポリシーの適用に失敗する | 送信者の DMARC ポリシーによってエラーが発生しました | ソース側で整合性を修正するか、正当な理由がある場合は ARC/オーバーライドを設定する |
| 集計レポートが受信されない | `rua` アドレスに到達できない、またはクロスドメイン認証が見つからない | メールボックスが存在し、外部ドメインの DNS 承認レコードが存在することを確認する | メールボックスのルーティングを修正します。TXT レコード `domain._report._dmarc` 追加する |

#### DMARC 診断ワークフロー

`dmarc=fail`を使用してメッセージを診断するには、次の手順に従います。

1. **From ドメインを特定する**: `header.from=` ヘッダー内で  の値を見つけます。
2. **SPF の配置を確認**する: `smtp.mailfrom=` ドメインは `header.from=` ドメインと一致しますか?

    - **はい** ( `aspf=r`と同じ組織ドメイン): SPF がアラインされています。
    - **いいえ**: SPF の配置が失敗します。
    - SPF はそもそも通過しましたか（`spf=pass` と `spf=fail`）? `spf=fail`場合は、差出人を SPF レコードに追加して、最初に SPF を修正します。
3. **DKIM の配置を確認**する: DKIM-Signature の `header.d=` 値が `header.from=` ドメインと一致しますか?

    - **はい** ( `adkim=r`と同じ組織ドメイン): DKIM がアラインされています。
    - **いいえ**: DKIM アライメントが失敗します。
    - DKIM はそもそもパスしましたか（`dkim=pass` 対 `dkim=fail`）? `dkim=fail`場合は、キーを発行し、署名を確認して DKIM を修正します。
4. **両方のアラインメントが失敗した場合、DMARC は失敗します**。 解決オプション:

    - SPF の配置を修正する: MAIL FROM アドレスをドメインに変更します。
    - DKIM アライメントの修正: `d=contoso.com`で署名します。
    - サブドメインを使用する: 独自の DMARC レコードを使用して sub.domain.com から送信します。
    - メッセージが転送される場合: 信頼できる ARC シーラーを構成します。
5. **ポリシー アクションを確認します**。

    - `p=none`: 配信に影響はありません (モニターのみ)。
    - `p=quarantine`: メッセージは [迷惑メール] Emailに移動します (**[DMARC ポリシーを有効**にする] がオンになっている場合)。
    - `p=reject`: メッセージは拒否されます ( **[DMARC ポリシーの適用** ] がオンになっている場合)。 正当なメールが拒否された場合は、ARC、許可リストを使用するか、ソースでの認証を修正します。

#### DMARC トラブルシューティングに役立つ PowerShell コマンド

[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次のコマンドを使用して、フィッシング対策ポリシー DMARC 設定の確認、DMARC と DKIM DNS レコードの確認、最近の DMARC エラーの確認、ARC 構成の検査を行います。

```powershell
# Check your organization's anti-phishing policy DMARC settings
Get-AntiPhishPolicy | Format-List Name, HonorDmarcPolicy, DmarcQuarantineAction, DmarcRejectAction

# Verify DMARC record for a domain
Resolve-DnsName -Name "_dmarc.contoso.com" -Type TXT | Select-Object -ExpandProperty Strings

# Check DKIM configuration (alignment prerequisite)
Get-DkimSigningConfig | Format-List Domain, Enabled, Selector1CNAME, Selector2CNAME

# Review messages that failed DMARC in the last 24 hours
Get-MailDetailSpamReport -StartDate (Get-Date).AddDays(-1) -EndDate (Get-Date) |
  Where-Object { $_.MessageTraceId } |
  Select-Object Date, SenderAddress, RecipientAddress, Subject, SpamScore

# Check ARC configuration (for forwarding scenarios)
Get-ArcConfig | Format-List ArcTrustedSealers

# View anti-phishing policy DMARC override actions
Get-AntiPhishPolicy -Identity "Office365 AntiPhish Default" |
  Select-Object HonorDmarcPolicy, DmarcQuarantineAction, DmarcRejectAction
```

ヒント

特定の送信者の DMARC エラーのトラブルシューティングを行う場合:

1. エラーの種類を特定するには、 **Authentication-Results** ヘッダーから開始します。
2. **DMARC 集計レポート**と相互参照して、ボリュームとソース IP を確認します。
3. [Get-MessageTrace](https://learn.microsoft.com/ja-jp/powershell/module/exchange/get-messagetrace) を使用して特定のメッセージを検索し、[Get-MessageTraceDetail](https://learn.microsoft.com/ja-jp/powershell/module/exchange/get-messagetracedetail) を使用して配信イベントを調べます。
4. 送信者が正当な場合は、上書きを作成する前に、それらの送信者と協力して SPF/DKIM アライメントを修正します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/email-authentication-spf-configure"} -->
## Microsoft 365 ドメインの有効なメール ソースを識別するように SPF を設定する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure
- Summary: Office 365 で Sender Policy Framework (SPF) をカスタム ドメインと併用できるように、ドメイン ネーム サービス (DNS) レコードを更新する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Sender Policy Framework (SPF) は、Microsoft 365 organizationから送信されたメールを検証して、ビジネス メール侵害 (BEC)、ランサムウェア、その他のフィッシング攻撃で使用されるなりすまし送信者を防ぐのに役立つ電子メール[認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)の方法です。

SPF の主な目的は、ドメインのメール ソースを検証することです。 具体的には、SPF は DNS の TXT レコードを使用して、ドメインの有効なメール ソースを識別します。 受信メール システムは、SPF TXT レコードを使用して、メッセージの SMTP 送信中に使用される送信者アドレス (MAIL FROM アドレス、 `5321.MailFrom` アドレス、P1 送信者、またはエンベロープ送信者) からのメールがそのドメインの既知の指定されたメール ソースからのメールであることを確認します。

たとえば、Microsoft 365 のメール ドメインが contoso.com されている場合は、contoso.com ドメインの DNS に SPF TXT レコードを作成して、Microsoft 365 を contoso.com からの承認されたメール ソースとして識別します。 受信側メール システムは、contoso.com の SPF TXT レコードを確認して、そのメッセージが contoso.com のメールの承認された送信元から送信されたかどうかを判断します。

作業を開始する前に、メール ドメインに基づいてMicrosoft 365の SPF について知る必要がある内容を次に示します。

- **メールに Microsoft Online Email ルーティング アドレス (MOERA) ドメイン (たとえば、contoso.onmicrosoft.com) のみを使用する場合**: 何もする必要はありません。 SPF TXTレコードはすでに設定されています。 Microsoft は onmicrosoft.com ドメインを所有しているため、そのドメインとサブドメインで DNS レコードを作成および管理する責任があります。 \*.onmicrosoft.com ドメインの詳細については、「 ["onmicrosoft.com" ドメインがある理由」](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/domains-faq#why-do-i-have-an--onmicrosoft-com--domain)を参照してください。
- **メールに 1 つ以上のカスタム ドメイン (たとえば、contoso.com) を使用する場合**: Microsoft 365 登録プロセスでは、カスタム ドメインの DNS で SPF TXT レコードを作成または変更して、承認されたメール ソースとして Microsoft 365 を識別する必要がありました。 ただし、メール保護を最大限に高めるために、さらに多くの作業を行うことができます。

    - **サブドメインに関する考慮事項**:

        - 直接管理されていないメール サービス (一括メール サービスなど) の場合は、メインメール ドメイン (contoso.com など) の代わりにサブドメイン (marketing.contoso.com など) を使用することをお勧めします。 これらのメール サービスから送信されたメールに関する問題が、メインメール ドメインの従業員から送信されたメールの評判に影響を与えるのを望んでいません。 サブドメインの追加の詳細については、「 [カスタム サブドメインまたは複数のドメインを Microsoft 365 に追加できますか?](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/domains-faq#can-i-add-custom-subdomains-or-multiple-domains-to-microsoft-365)」を参照してください。
        - Microsoft 365 からメールを送信するために使用する各サブドメインには、独自の SPF TXT レコードが必要です。 たとえば、contoso.com の SPF TXT レコードは marketing.contoso.com をカバーしていません。marketing.contoso.com 独自の SPF TXT レコードが必要です。

            ヒント

            未定義のサブドメインのEmail認証保護は、DMARC によってカバー*されます*。 サブドメイン (定義されているかどうか) は、親ドメインの DMARC 設定を継承します (サブドメインごとにオーバーライドできます)。 詳細については、「 [DMARC を設定してクラウド送信者の差出人アドレス ドメインを検証する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)」を参照してください。
    - **登録済みで未使用のドメインを所有している場合**: 電子メールや何か (パークされたドメインとも呼ばれます) に使用されていない登録済みドメインを所有している場合は、「*シナリオ: パーク*ドメイン」で説明されているように、SPF TXT レコードを構成して、それらのドメインから電子メールが送信されないようにします。
- **SPF だけでは十分ではありません**。 カスタム ドメインに最適なレベルの電子メール保護を行うには、 [全体的な電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about) 戦略の一環として DKIM と DMARC を構成する必要もあります。 詳細については、この記事の最後にある 「次のステップ 」セクションを参照してください。

    重要

    ドメインのすべての有効なメール ソースを特定することが困難な複雑な組織では、ドメインの DKIM 署名と DMARC ("アクションなし" モード) をすばやく構成することが重要です。 DMARC レポート サービスは、ドメインのメール ソースと SPF エラーを特定するのに非常に役立ちます。

この記事の残りの部分では、Microsoft 365 のカスタム ドメイン用に作成する必要がある SPF TXT レコードについて説明します。

ヒント

Microsoft 365 には、ドメイン内の SPF レコードを管理するための管理ポータルや PowerShell コマンドレットはありません。 代わりに、ドメイン レジストラーまたは DNS ホスティング サービス (多くの場合、同じ会社) で SPF TXT レコードを作成します。

Microsoft 365 のドメイン所有権証明 TXT レコードを多くのドメイン レジストラーで作成する手順について説明します。 これらの手順を出発点として使用して、SPF TXT レコード値を作成できます。 詳細については、[「DNS レコードを追加してドメインに接続する」](https://learn.microsoft.com/ja-jp/Microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)を参照してください。

DNS 構成に慣れていない場合は、ドメイン レジストラーに問い合わせてヘルプを依頼してください。

### SPF TXT レコードの構文

SPF TXT レコードは RFC [7208](https://datatracker.ietf.org/doc/html/rfc7208) で完全に説明されています。

Microsoft 365 のカスタム ドメインの SPF TXT レコードの基本的な構文は次のとおりです。

```txt
v=spf1 <valid mail sources> <enforcement rule>
```

または:

```text
v=spf1 [<ip4>|<ip6>:<PublicIPAddress1> <ip4>|<ip6>:<PublicIPAddress2>... <ip4>|<ip6>:<PublicIPAddressN>] [include:<DomainName1> include:<DomainName2>... include:<DomainNameN>] <-all | ~all>
```

例:

```text
v=spf1 ip4:192.168.0.10 ip4:192.168.0.12 include:spf.protection.outlook.com -all
```

- `v=spf1` は、TXT レコードを SPF TXT レコードとして識別します。
- **有効なメール ソース**: ドメインの有効なメール ソース。 **ドメイン**、**IP アドレス**、またはその両方を使用します。

    - **ドメイン**: `include:` 値は、元のドメインからの有効なメール ソースとして他のサービスまたはドメインを指定します。 これらの値は、最終的には DNS 参照を使用した IP アドレスにつながります。

        ほとんどの Microsoft 365 組織では、ドメインの SPF TXT レコードに `include:spf.protection.outlook.com` が必要です。 Microsoft 以外の他のメール サービスでは、元のドメインからの有効なメール ソースとしてサービスを識別するために、追加の `include:` 値が必要になることがよくあります。
    - **IP アドレス**: IP アドレス値には、次の両方の要素が含まれます。

        - IP アドレスの種類を識別するための値 `ip4:` または `ip6:`。
        - ソース 電子メール システムのパブリックに解決可能な IP アドレス。 例:
            - 個々の IP アドレス (192.168.0.10 など)。
            - クラスレス Inter-Domain ルーティング (CIDR) 表記 (192.168.0.1/26 など) を使用した IP アドレス範囲。 範囲が大きすぎたり小さすぎたりしないようにしてください。

        Microsoft 365 では、通常、SPF TXT レコードで IP アドレスを使用するのは、Microsoft 365 ドメインからメールを送信するオンプレミスのメール サーバー ([ハイブリッド展開](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)など) がある場合Exchange Serverのみです。 Microsoft 以外のメール サービスによっては、SPF TXT レコードの `include:` 値ではなく IP アドレス範囲を使用する場合もあります。
- **適用規則**: ドメインの SPF TXT レコードに指定されていないソースからのメッセージの処理方法を宛先メール システムに伝えます。 有効な値は次のとおりです。

    - `-all` (ハード フェイル): SPF TXT レコードに指定されていないソースは、ドメインのメールを送信する権限がないため、メッセージは拒否する必要があります。 メッセージに対して実際に何が起こるかは、宛先のメール システムによって異なりますが、通常、メッセージは破棄されます。

        Microsoft 365 のドメインでは、そのドメインに対して DKIM と DMARC も推奨しているため、`-all`（ハード フェイル）をお勧めします。 DMARC ポリシーは、SPF または DKIM に失敗したメッセージに対して何を行うかを指定します。DMARC レポートを使用すると、結果を検証できます。

        ヒント

        既に示したように、DMARC レポート サービスを使用して構成された DMARC は、ドメインの電子メール ソースと SPF エラーを識別するのに大きく役立ちます。
    - `~all`（ソフト フェール）: SPF TXT レコードで指定されていない送信元は、そのドメインに代わってメールを送信することを *おそらく* 許可されていないため、メッセージは受け入れるべきですが、マークする必要があります。 メッセージに対して実際に何が起こるかは、送信先のメール システムによって異なります。 たとえば、メッセージがスパムとして検疫されたり、迷惑メール Email フォルダーに配信されたり、件名またはメッセージ本文に識別子が追加された受信トレイに配信されたりすることがあります。

        注:

        DMARC は、 `-all` (ハード フェイル) と `~all` (ソフト フェイル) を SPF エラーとして扱います。 ただし、メッセージに DKIM 署名も含まれていない場合、SPF `~all` エラーの場合、DMARC ポリシーは実質的に無視されます。 メッセージに DKIM 署名がない場合は、DMARC が SPF に失敗するメッセージに対して処理できるように、 `-all` することをお勧めします。
    - `?all` (ニュートラル): 未確認のソースからのメッセージに対して特定のアクションがないことを提案します。 この値はテストに使用され、運用環境ではこの値をお勧めしません。

覚えておくべき重要なポイント:

- DNS で定義された各ドメインまたはサブドメインには SPF TXT レコードが必要であり、ドメインまたはサブドメインごとに許可される SPF レコードは 1 つだけです。 *未定義*のサブドメインのEmail認証保護は、DMARC によって最適に処理されます。
- \*.onmicrosoft.com ドメインの既存の SPF TXT レコードを変更することはできません。
- 宛先メール システムが SPF レコード内の有効なメール ソースをチェックすると、チェックで DNS 参照が多すぎる場合、SPF 検証は失敗します。 詳細については、「 SPF TXT レコードのトラブルシューティング」を参照してください。

### Microsoft 365 のカスタム ドメインの SPF TXT レコード

ヒント

この記事で既に説明したように、ドメインまたはサブドメインの SPF TXT レコードは、ドメインのドメイン レジストラーで作成します。 Microsoft 365 では SPF TXT レコードの構成を使用できません。

#### シナリオ: Microsoft 365 メールのみ

Microsoft 365のメールには contoso.com を使用します。Microsoft 365は、contoso.com からの電子メールの唯一のソースです。

- **Microsoft 365 および Microsoft 365 Government Community Cloud (GCC) の contoso.com の SPF TXT レコード**:

    ```text
    v=spf1 include:spf.protection.outlook.com -all
    ```
- **Microsoft 365 Government Community Cloud High (GCC High) および Microsoft 365 Department of Defense (DoD) における contoso.com 用の SPF TXT レコード**:

    ```text
    v=spf1 include:spf.protection.office365.us -all
    ```
- **21Vianet が運営する Microsoft 365 の contoso.com の SPF TXT レコード**:

    ```text
    v=spf1 include:spf.protection.partner.outlook.cn -all
    ```

#### シナリオ: パークされたドメイン

ドメインの contoso.net と contoso.org は所有していますが、メールには使用しません。 contoso.net または contoso.org から電子メールを送信することを許可されたユーザーはいないことを指定します。

- **contoso.net の SPF TXT レコード**:

    ```txt
    v=spf1 -all
    ```
- **contoso.org の SPF TXT レコード**:

    ```txt
    v=spf1 -all
    ```

注:

この記事で既に説明したように、各サブドメインには独自の SPF TXT レコードが必要です。 パークされたドメインの場合、必要なサブドメインを推測することは事実上不可能です。 ドメイン レジストラーがワイルドカード レコードをサポートしている**場合**は、次の構文を使用して、パークされたドメインのサブドメインから電子メールを送信する権限を持たないユーザーを指定できます。

**ホスト名**: `_*.contoso.net` または `_*.contoso.org`**TXT 値**: `v=spf1 -all`

#### シナリオ: オンプレミスのメールと Microsoft 以外のメール サービスを含む Microsoft 365 メール

Microsoft 365 ではメールに contoso.com を使用します。 次のソースからメールを送信する予定です。

- 外部メール アドレスが 192.168.0.10 のオンプレミスの電子メール サーバー。 このメール ソースを直接制御できるため、contoso.com ドメイン内の送信者にサーバーを使用しても問題ありません。
- Adatum 一括メーリング サービス。 このメール ソースを直接制御できないため、サブドメインを使用することをお勧めします。そのため、その目的のために marketing.contoso.com を作成することをお勧めします。 Adatum サービスのドキュメントに従って、ドメインの SPF TXT レコードに `include:servers.adatum.com` を追加する必要があります。

    **contoso.com の SPF TXT レコード**:

    ```text
    v=spf1 ip4:192.168.0.10 include:spf.protection.outlook.com -all
    ```

    **marketing.contoso.com の SPF TXT レコード**:

    ```text
    v=spf1 include:servers.adatum.com include:spf.protection.outlook.com -all
    ```

### SPF TXT レコードのトラブルシューティング

SPF エラー、原因、修正のクイック リファレンス テーブルについては、「 [Microsoft 365 での電子メール認証のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-troubleshoot)」を参照してください。

- **ドメインまたはサブドメインごとに 1 つの SPF レコード**: 同じドメインまたはサブドメインに対して複数の SPF TXT レコードを使用すると、SPF が `permerror` を返すので (受信側システムで評価するレコードを決定できません)、ドメインまたはサブドメインごとに SPF レコードを 1 つだけ使用します。
- **Time to Live (TTL):**DNS 参照タイムアウトを回避するために、SPF TXT レコードでは TTL 値として最小 3600 秒 (1 時間) をお勧めします。
- **10 未満の DNS 参照**: 宛先メール システムが SPF TXT レコードに対して MAIL FROM アドレス ドメインの有効なソースを照会する場合、クエリは、メッセージ ソース (最終的には IP アドレス) が指定されたソースのいずれかに一致するまで、レコード内の IP アドレスと `include:` ステートメントをスキャンします。 DNS 参照の数 (DNS *クエリ*の数とは異なる場合があります) が 10 を超える場合、メッセージは永続的なエラー ( `permerror` とも呼ばれます) で SPF に失敗します。 宛先メール システムは、配信不能レポート (NDR または *バウンス メッセージ*とも呼ばれます) 内のメッセージを拒否し、次のいずれかのエラーが発生します。

    - メッセージがホップ数の上限を超えました。
    - メッセージの処理に必要な参照回数が多すぎます。

    SPF TXT レコードでは、個々の IP アドレスまたは IP アドレス範囲によって DNS 参照は発生しません。 各 `include:` ステートメントには少なくとも 1 つの DNS 参照が必要であり、 `include:` 値が入れ子になったリソースを指している場合は、さらに多くの参照が必要になる場合があります。 つまり、 `include:` ステートメントが 10 個未満の場合、DNS 参照が 10 個未満になるとは限りません。

    また、宛先メール システムは、SPF TXT レコード内のソースを左から右に評価します。 メッセージ ソースが検証され、それ以上ソースがチェックされないと、評価は停止します。 したがって、SPF TXT レコードには、10 を超える DNS 参照を引き起こすのに十分な情報が含まれている場合がありますが、一部の宛先による一部のメール ソースの検証では、レコード内でエラーが発生するのに十分な深さがありません。

    メインのメール ドメインの評判を維持するだけでなく、DNS 参照の数を超えないことが、制御しない他のメール サービスにサブドメインを使用するもう 1 つの理由です。

無料のオンライン ツールを使用して、ドメインの SPF TXT レコードやその他の DNS レコードを表示できます。 一部のツールでは、SPF TXT レコードに必要な DNS レコード参照の数も計算されます。

#### DNS 参照としてカウントされる内容

次の SPF メカニズムと修飾子は、それぞれ 1 つの DNS 参照としてカウントされます。

- `include:`
- `a`
- `mx`
- `exists`
- `redirect`

次の要素 **は** 、10 個の参照制限にはカウントされません。

- `ip4:` 値 (個々のアドレスまたは CIDR 範囲)
- `ip6:` 値 (個々のアドレスまたは CIDR 範囲)
- `all`メカニズム

`include:` ステートメントがネストされている場合、SPF レコード内の直接的なルックアップに加えて、追加のルックアップが発生することに注意してください。 たとえば、さらに 3 つの`include:` ステートメントを含む別の SPF レコードを指す`include:`では、合計 4 つの参照が追加されます (最初の参照用に 1 つ、入れ子になった参照用に 3 つを追加します)。

#### DNS 参照を減らす

SPF レコードが 10 個の参照制限を超えている場合は、次の方法を使用して参照の数を減らします。

- **インクルード値を IP アドレスに置き換える**: Microsoft以外のベンダーが安定した文書化された一連の送信 IP アドレスを持っている場合は、`include:`ステートメントを`ip4:`値または`ip6:`値に置き換えます。 この方法では、ベンダーの IP アドレス変更を監視する必要があります。
- **サブドメインを使用**する: Microsoft以外の電子メール サービスをサブドメインに移動します。 たとえば、独自の SPF レコードを含むマーケティング電子メールに marketing.contoso.com を使用します。 各サブドメインには、独自の 10 個の参照予算があります。
- **電子メール サービスを統合**する: 可能であれば、ドメインからメールを送信するMicrosoft サービス以外の数を減らします。

#### SPF レコードの一般的な構文エラー

TXT レコードに書式設定ミスが含まれている場合、SPF 検証は失敗します。 次の例は、一般的な間違いを示しています。

| 正しくないエントリ | 問題 | 正しいエントリ |
| --- | --- | --- |
| `v=spf1 include:spf.protection.outlook.com. -all` | ドメイン名の後の末尾のピリオド。 | `v=spf1 include:spf.protection.outlook.com -all` |
| `v=spf1 include=spf.protection.outlook.com -all` | `include`の後にコロンの代わりに等号を付けます。 | `v=spf1 include:spf.protection.outlook.com -all` |
| `v=spf1 include: spf.protection.outlook.com -all` | コロンとドメイン名の間のスペース。 | `v=spf1 include:spf.protection.outlook.com -all` |

`include:` ドメインが解決しない場合、または SPF レコードがない場合、SPF 検証は`permerror`を返し、メッセージは拒否される可能性があります。 参照されるドメインの DNS TXT レコードに対してクエリを実行して、 `include:` エントリを確認します。

#### SPF 定義

SPF フラット化は、DNS 参照を減らすために、 `include:` メカニズムを解決済みの IP アドレスに置き換える方法です。

**フラット化が適切な場合:**

- 文書化された安定した IP アドレス範囲を持つMicrosoft以外のベンダー。
- IP アドレスの送信をほとんど変更しないサービス。
- 10 個の参照制限に近づいているか、または超えている場合、その他の戦略 (サブドメイン、統合) は実現できません。

**フラット化すべきでない場合**:

- Microsoft 365 (`include:spf.protection.outlook.com`)。 Microsoftの送信インフラストラクチャでは、頻繁に変更される動的 IP アドレスが使用されます。
- 動的または頻繁に変更される IP アドレスを持つクラウド サービス。

**SPF レコードをフラット化する場合**:

- どの`include:`エントリをいつ置き換えたかを記録します。
- IP アドレスの変更については、ベンダーのドキュメントを監視します。
- 少なくとも四半期ごとにフラット化されたエントリを確認して更新します。
- 変更のたびに SPF 検証をテストします。

ヒント

Microsoft以外の SPF フラット化サービスを使用すると、ベンダーの IP 変更を追跡し、SPF レコードを更新するプロセスを自動化できます。 手動メンテナンスが組織にとって実用的でない場合は、これらのサービスを評価します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/email-authentication-troubleshoot"} -->
## Microsoft 365 での電子メール認証のトラブルシューティング - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-troubleshoot
- Summary: Exchange Online と Microsoft 365 の SPF、DKIM、DMARC の電子メール認証エラーのトラブルシューティングを、クイック リファレンス テーブルと詳細なガイダンスで行います。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

電子メール認証と対応する DNS レコードは、スプーフィング、フィッシング、スパムから組織を保護するのに役立ちます。 電子メール認証の概要については、「 [Microsoft 365 での電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。 認証が失敗すると、正当なメッセージを検疫、拒否、または迷惑メール フォルダーにルーティングできます。 クイック リファレンスのトラブルシューティング テーブルを使用して、一般的な症状と原因を特定し、失敗シナリオごとの詳細なガイダンスを示します。

### トラブルシューティング早見表

次のセクションの表を使用して、症状、原因の可能性をすばやく特定し、関連する詳細なガイダンスにリンクします。

#### SPF エラー

Sender Policy Framework (SPF) エラーのトラブルシューティングを行うには、次の表の情報を使用します。

| 症状 | 考えられる原因 | 詳細なガイダンス |
| --- | --- | --- |
| SPF チェックは `none` を返します (レコードが見つかりません) | DNS の送信側ドメインに対して SPF TXT レコードは発行されません。 | [有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure) |
| SPF チェックの結果 `permerror` | SPF レコードが 10 個の DNS 参照制限を超えているか、同じドメインに対して複数の SPF レコードが存在します。 | [SPF の設定 - トラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure#troubleshooting-spf-txt-records) |
| SPF チェックの結果 `temperror` | SPF レコードのクエリ中に一時的な DNS エラーが発生しました (権限のある DNS サーバーに到達できないか、タイムアウトしました)。 | [SPF の設定 - トラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure#troubleshooting-spf-txt-records) |
| SPF チェックは、 `softfail` または を返します。 `fail` | 送信 IP アドレスは、ドメインの SPF レコードには含まれません。 この結果は、新しいメール サービスまたは Microsoft 以外のリレーを追加した後に一般的です。 | [有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure) |
| SPF はパスしますが、メールは依然としてスパムとしてマークされています | SPF だけでは、スプーフィングは防止されません。 DKIM と DMARC も必要です。 複合認証は引き続き失敗する可能性があります。 | [SPF、DKIM、DMARC の連携のしくみ](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#how-spf-dkim-and-dmarc-work-together-to-authenticate-email-message-senders) |
| 転送されたメッセージが SPF に失敗する | 転送サーバーの IP が元の送信者の SPF レコードに含まれていない。 この動作は仕様です。 | [信頼できる ARC シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure) |

#### DKIM エラー

DomainKeys Identified Mail (DKIM) エラーのトラブルシューティングを行うには、次の表の情報を使用します。

| 症状 | 考えられる原因 | 詳細なガイダンス |
| --- | --- | --- |
| `dkim=none` (署名が見つかりません) | DKIM 署名が送信ドメイン用に構成されていないか、メッセージが署名されていません。 | [ドメインからのメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) |
| `dkim=fail` (署名の検証に失敗しました) | DNS の DKIM 公開キーが、メッセージの署名に使用される秘密キーと一致しないか、セレクター レコードがありません。 | [ドメインからのメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) |
| `dkim=fail`（ボディ ハッシュを検証できませんでした） | メッセージ本文は、署名後に変更されました (メーリング リスト、トランスポート ルール、中間サービスなど)。 | [信頼された認証済み受信チェーン (ARC) シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure) |
| DKIM キーの検索がタイムアウトする | DKIM TXT レコードが大きすぎるか、権限のある DNS サーバーの応答が遅く、ルックアップ タイムアウトが発生します。 | [ドメインからのメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) |
| Defender ポータルで DKIM トグルが機能しない | 必要な正規名 (CNAME) レコードはドメイン レジストラーで作成されないか、DNS の伝達が完了していません。 | [DKIM DNS 構成のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure#troubleshoot-dkim-dns-configuration) |

#### DMARC エラー

ドメイン ベースのメッセージ認証、レポート、準拠 (DMARC) エラーのトラブルシューティングを行うには、次の表の情報を使用します。

| 症状 | 考えられる原因 | 詳細なガイダンス |
| --- | --- | --- |
| `dmarc=fail action=quarantine` または `dmarc=fail action=oreject` | SPF と DKIM は、From アドレスのドメインと整合した状態ではパスしませんでした。 送信者の DMARC ポリシーは、検疫または拒否を指定します。 | [ドメインの DMARC を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) |
| `dmarc=bestguesspass` | 送信者のドメインに対して DMARC レコードが存在しません。 Microsoft 365 はヒューリスティックを使用してパスを推論しました。 | [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication) |
| ドメインのアライメントミスが原因で DMARC が失敗する | MAIL FROM (エンベロープ送信者) ドメインは From (ヘッダー) アドレス ドメインとは異なり、SPF または DKIM は From ドメインと一致しません。 | [SPF、DKIM、DMARC の連携のしくみ](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#how-spf-dkim-and-dmarc-work-together-to-authenticate-email-message-senders) |
| DMARC によって拒否された正当な転送メール | 転送によって SPF アラインメントが切断され、DKIM も失敗 (本文が変更) された場合、DMARC は失敗します。 ARC シールが構成されていません。 | [信頼できる ARC シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure) |
| DMARC レポートに予期しないエラーが表示される | ドメインに代わって送信する Microsoft 以外のサービスは、SPF レコードに含まれていないか、ドメインとの DKIM 署名ではありません。 | [SPF の設定](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure) と [DKIM の設定](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) |

#### 複合認証エラー

複合認証 (compauth) エラーのトラブルシューティングを行うには、次の表の情報を使用します。

| 症状 | 考えられる原因 | 詳細なガイダンス |
| --- | --- | --- |
| `compauth=fail` 理由あり `000` | メッセージが明示的な認証に失敗しました。 DMARC チェックが失敗し、DMARC ポリシーが `p=quarantine` または `p=reject`。 | [Authentication-Results メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo#authentication-results-message-header) |
| `compauth=fail` 理由あり `001` | メッセージが暗黙的な認証に失敗しました。 送信側ドメインに電子メール認証レコードがないか、脆弱な障害ポリシー (`~all` または `?all`) があります。 | [Authentication-Results メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo#authentication-results-message-header) |
| `compauth=fail` 理由あり `002` | 送信者とドメインのペアは、組織内のスプーフィングされたメールの送信を明示的にブロックされます。 | [なりすましインテリジェンスの分析](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence) |
| `compauth=fail` 理由あり `010` | 送信者のポリシーが拒否または検疫に設定されている DMARC に失敗し、送信側ドメインは組織の承認済みドメインの 1 つです。 | [フィッシング対策ポリシーのなりすまし設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) |

#### メール認証の失敗に関する NDR

次の表の情報を使用して、電子メール認証エラーに関連する配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) のトラブルシューティングを行います。

| 症状 | 考えられる原因 | 詳細なガイダンス |
| --- | --- | --- |
| エラー コード `550 5.7.23` を含む NDR | 送信元ドメインの SPF レコードが見つからないか、正しく構成されていないので、宛先サーバーがメッセージを拒否します。 | [NDR エラー "550 5.7.23" を修正しました](https://learn.microsoft.com/ja-jp/troubleshoot/exchange/email-delivery/ndr/fix-error-code-5-7-23-in-exchange-online) |
| エラー コード `5.7.367` を含む NDR | Microsoft 365 からの転送またはリレーされたメッセージは、Microsoft 以外のゲートウェイを介したリレーの後に DKIM/SPF が失敗するため拒否されます。 | [Exchange Online でエラー コード 5.7.367 を修正する](https://learn.microsoft.com/ja-jp/troubleshoot/exchange/email-delivery/ndr/forwarded-message-rejected-5-7-367-ndr) |
| エラー コード `550 5.7.1` を含む NDR | メッセージは未承認として拒否されました。 一般的な原因としては、不完全な SPF レコード、正しくないコネクタ構成、または移行先サーバーのセキュリティ ポリシーなどがあります。 | [NDR エラー "550 5.7.1" を修正しました](https://learn.microsoft.com/ja-jp/troubleshoot/exchange/email-delivery/ndr/fix-error-code-550-5-7-1-in-exchange-online) |

### プロトコル別の詳細なトラブルシューティング

#### SPF のトラブルシューティング

SPF は、MAIL FROM (エンベロープ送信者) アドレス内のドメインに代わって送信するメール サーバーが承認されていることを検証します。 次のような一般的な問題があります:

- **同じドメインの複数の SPF レコード: ドメイン**またはサブドメインごとに許可される SPF TXT レコードは 1 つだけです。 複数のレコードによって SPF `permerror`が発生します。
- **10 個の DNS 参照制限を超える**: 各 `include`、 `a`、 `mx`、 `ptr`、 `redirect` メカニズムは DNS 参照としてカウントされます。 参照を減らすには、SPF レコードをフラット化するか、 `ip4`/`ip6` メカニズムを使用します。
- **承認された送信者が見つからない**: 新しいメール サービス (たとえば、顧客関係管理 (CRM) プラットフォームやマーケティング ツール) を追加すると、その SPF インクルードがレコードに追加されます。
- **TTL が低すぎます**: DNS 参照タイムアウトを回避するために、SPF TXT レコードの TTL を少なくとも **3600 秒** (1 時間) に設定します。

ヒント

[Microsoft Remote Connectivity Analyzer](https://testconnectivity.microsoft.com) を使用して、SPF レコードを検証します。

セットアップとトラブルシューティングの手順の詳細については、「 [SPF を設定して Microsoft 365 ドメインの有効なメール ソースを識別する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)。

#### DKIM のトラブルシューティング

DKIM では、メッセージ ヘッダーの暗号化署名を使用して、メッセージが転送中に改ざんされていないことを確認します。 次のような一般的な問題があります:

- **CNAME レコードが発行されていない**: Defender ポータルで DKIM を有効にした後、ドメイン レジストラーで 2 つの CNAME レコードを作成します。 一般的な間違いとプロバイダー固有の例については、「 [DKIM DNS 構成のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure#troubleshoot-dkim-dns-configuration)」を参照してください。
- **変更後の本文ハッシュエラー**: DKIM 署名後にメッセージ本文を変更する中間サービス (メーリング リストやトランスポート ルールなど) によって DKIM エラーが発生します。 中継局を [信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)として構成することを検討してください。
- **キーのローテーション**: DKIM 署名キーを定期的にローテーションします。 `Rotate-DkimSigningConfig` で  コマンドレットを使用します。

完全なセットアップ手順については、「 [Microsoft 365 ドメインからメールに署名するように DKIM を設定する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)。

#### DMARC のトラブルシューティング

DMARC は SPF と DKIM 上に構築され、ドメインが From アドレスと一致することを確認します。 次のような一般的な問題があります:

- **ドメインのずれ**: DMARC では、SPF または DKIM がパス **し、** 認証されたドメインが From アドレス ドメインと一致している必要があります。
- **Microsoft 以外のサービスで DMARC が失敗する**: サービスを SPF レコードに追加するか、ドメインを使用して DKIM-sign にサービスを構成します (推奨)。 これらのオプションが不可能な場合は、別の DMARC レコードを使用して、そのサービスのサブドメインを使用します。
- **転送シナリオ**: 転送されたメッセージは一般的に DMARC に失敗します。転送すると SPF が破損するためです。 認証結果を保持するために、コネクタまたは[信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)[の拡張フィルター処理](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)を構成します。

完全なセットアップ手順については、「 [DMARC を設定して From アドレス ドメインを検証する」を](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)参照してください。

### 複合エラー シナリオ

複数の電子メール認証プロトコルが同時に失敗する場合、トラブルシューティングには体系的なアプローチが必要です。 次のシナリオを使用して、結合されたエラーを診断して解決します。

#### SPF と DKIM の両方が失敗する

**ヘッダーの例**:

```text
Authentication-Results: spf=fail smtp.mailfrom=contoso.com;
 dkim=fail header.d=contoso.com; dmarc=fail action=quarantine;
 compauth=fail reason=000
```

**分析**: SPF 認証と DKIM 認証の両方が失敗したので、DMARC は合格できません (DMARC には少なくとも 1 つのアラインパスが必要です)。 メッセージは検疫または拒否される可能性があります。

**トラブルシューティングの手順**:

1. [メッセージ ヘッダー](https://support.microsoft.com/office/cd039382-dc6e-4264-ac74-c048563d212c)内の送信 IP アドレスを特定するか、`Get-MessageTrace`を使用して識別します。
2. 送信 IP がドメインの SPF レコードに含まれていることを確認します。
3. DKIM 署名が有効になっていて、DKIM DNS CNAME レコードが存在することを確認します。
4. メール ゲートウェイがメッセージを変更しているか (DKIM を中断する) か、SPF レコードに含まれていない IP から送信しているかを確認します。

**優先度の修正**:

1. SPF を最初に修正します (DNS の変更のみ、最速の修正)。 [「SPF を設定する」を](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)参照してください。
2. 次に DKIM を修正します（Microsoft 365 と DNS の変更が必要になる可能性があります）。 「 [DKIM を設定する」](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)を参照してください。
3. DMARC の配置を確認します。 [「DMARC のセットアップ」を](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)参照してください。
4. ゲートウェイが関係している場合は、 [ARC を実装します](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)。

#### SPF は通過するが、DMARC はアライメント不一致により失敗する

**ヘッダーの例**:

```text
Authentication-Results: spf=pass smtp.mailfrom=service.contoso.com;
 dkim=fail header.d=contoso.com;
 dmarc=fail (SPF not aligned);
 compauth=fail reason=001
```

**分析**: SPF はパスしますが、SPF ドメインは From アドレス ドメインと一致しません。 DKIM も失敗します。 DMARC には少なくとも 1 つのアラインパスが必要であるため、失敗します。

**一般的な原因**: エンベロープ送信者ドメインが From アドレス ドメインと異なる転送またはリレー シナリオ。

**修正**: From アドレス ドメインに対して [DKIM 署名](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) を有効にします。 DKIM アライメントは、DMARC で必要なアラインパスを提供します。

[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) し、次のコマンドを実行します。

```powershell
Set-DkimSigningConfig -Identity contoso.com -Enabled $true
```

#### ゲートウェイまたはリレーによるメッセージの変更

**ヘッダーの例**:

```text
Authentication-Results: spf=pass smtp.mailfrom=gateway.fabrikam.com;
 dkim=fail (body hash did not verify) header.d=contoso.com;
 dmarc=fail (no aligned pass)
```

**分析**: メッセージ本文を変更したゲートウェイまたはセキュリティ サービスを介して渡されたメッセージ (免責事項やスキャン通知を追加するなど)。 この変更により、DKIM 署名が無効にされました。 SPF はゲートウェイ ドメインに渡されますが、From ドメインと一致しません。

**オプションを (優先順位で) 修正します**。

1. **ゲートウェイで ARC を構成する** (推奨): ARC はメッセージの変更によって認証結果を保持します。 [「信頼できる ARC シーラーを構成する」を](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)参照してください。
2. **変更後にゲートウェイを DKIM-sign に構成**する: ゲートウェイは、コンテンツの変更後にドメインに独自の有効な DKIM 署名を追加します。
3. **[コネクタの拡張フィルター処理] にゲートウェイを追加する**: 認証評価のために元の送信 IP を保持します。 [「コネクタの拡張フィルター処理」を](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)参照してください。

#### 転送によって認証が中断される

**ヘッダーの例**:

```text
Authentication-Results: spf=fail (sender IP is 10.0.1.x)
 smtp.mailfrom=woodgrovebank.com;
 dkim=pass header.d=woodgrovebank.com;
 dmarc=fail (SPF failed, DKIM not aligned)
```

**分析**: 転送サーバーの IP が元の送信者の SPF レコードにないため、転送されたメッセージが SPF に失敗します。 メッセージが変更されていない場合は DKIM が渡される可能性がありますが、From ドメインとのアライメントは失敗する可能性があります。

**修正**: [信頼できる ARC シーラーを構成します](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)。 Microsoft 365 は、主要なプロバイダー (Google や Yahoo など) から ARC シールを既に信頼しています。 ARC の配置後も認証が失敗する場合は、フィッシング対策ポリシーの設定を確認してください。

### 一般的な現実世界のシナリオ

#### Outlook で の代理送信

**ユーザーに表示される**内容:

```text
From: user@contoso.com on behalf of user@contoso.com
```

**根本原因**: SPF レコードで送信 IP が承認されていないため、SPF `softfail`または[`fail`](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)。

**修正**: 送信 IP またはサービス インクルードを SPF レコードに追加します。

```text
v=spf1 ip4:<sending-IP> include:spf.protection.outlook.com ~all
```

#### マーケティング自動化が DMARC に失敗する

**ヘッダーの例**:

```text
Authentication-Results: spf=pass smtp.mailfrom=northwindtraders.com;
 dkim=pass header.d=northwindtraders.com;
 dmarc=fail (no aligned pass) header.from=contoso.com
```

**根本原因**: マーケティング サービス (Marketo や HubSpot など) は、独自のインフラストラクチャから送信します。 SPF と DKIM はどちらもサービス ドメインに渡されますが、どちらも From アドレス ドメイン (`contoso.com`) と一致しません。

**修正オプション**:

1. **ドメインを使用して [DKIM-sign](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) にサービスを構成します** (推奨)。
2. **サービスの SPF インクルードをドメインの SPF レコードに追加します** (アライメントされた SPF パスを提供します)。
3. **マーケティング メールにサブドメインを使用** します (たとえば、 `marketing.contoso.com`)。
    - サービスでサブドメインの SPF と DKIM を構成します。
    - DMARC レコードにリラックスしたアラインメントを設定する: `aspf=r; adkim=r`。
    - DMARC にサブドメイン ポリシーを追加する: `v=DMARC1; p=quarantine; sp=none; rua=mailto:dmarc@contoso.com`。

#### クラウド 電子メール セキュリティ ゲートウェイが認証を中断する

**ヘッダーの例**:

```text
Authentication-Results: spf=pass smtp.mailfrom=tailspintoys.com;
 dkim=fail (body hash did not verify) header.d=contoso.com;
 dmarc=fail
```

**根本原因**: Microsoft 以外のメール セキュリティ サービス (Proofpoint や Mimecast など) によってメッセージが変更され、DKIM が破損します。 ゲートウェイの SPF は独自のドメインに渡されますが、From ドメインと一致しません。

**オプションを (優先順位で) 修正します**。

1. **ARC 用のゲートウェイを構成します** (推奨されます。ゲートウェイのサポートが必要です)。
2. 認証評価でゲートウェイの IP をスキップするように**コネクタの拡張フィルター処理を構成**します。 [「コネクタの拡張フィルター処理」を](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)参照してください。
3. 処理後**に DKIM を保持または再署名するようにゲートウェイを構成します**。

#### 有効な認証にもかかわらず検疫されたパートナー ドメインの電子メール

**ヘッダーの例**:

```text
Authentication-Results: spf=pass smtp.mailfrom=wingtiptoys.com;
 dkim=pass header.d=wingtiptoys.com;
 dmarc=pass header.from=wingtiptoys.com;
 compauth=fail reason=001
```

**根本原因**: すべての標準認証に合格しますが、Microsoft の [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication) は失敗します。 [スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence) は、テナント間の信頼の問題のためにパートナー ドメインにフラグを付ける可能性があります。

**修正**: テナント許可/ブロック リストを使用して、パートナー ドメインをスプーフィング許可リストに追加します。 [Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) し、次のコマンドを実行します。

```powershell
New-TenantAllowBlockListSpoofItems -SpoofedUser "*@wingtiptoys.com" -SendingInfrastructure wingtiptoys.com -SpoofType External -Action Allow
```

### デシジョン マトリックス

次の表を使用して、認証状態に基づいて必要なアクションをすばやく特定します。

| 認証の状態 | SPF | DKIM | DMARC | 必要なアクション |
| --- | --- | --- | --- | --- |
| すべて合格 | pass | pass | pass | アクションは必要ありません。 |
| SPF のみが失敗する | 失敗 | pass | pass | SPF レコードを修正します。 送信 IP を追加するか、インクルードします。 |
| DKIM のみが失敗する | pass | 失敗 | pass | DKIM を有効にし、DNS レコードを追加します。 |
| DMARC が失敗する (アラインメント) | pass | pass | 失敗 | ドメインの配置を修正します (SPF または DKIM ドメインは From domain と一致する必要があります)。 |
| SPF + DKIM が失敗する | 失敗 | 失敗 | 失敗 | SPF と DKIM の両方を緊急に修正します。 |
| 認証なし | none | none | none | 3 つのプロトコルをすべて設定します。 |
| ゲートウェイの問題 | 異なります | 失敗 | 失敗 | ARC を実装するか、ゲートウェイ構成を修正します。 |

### 診断ツール

電子メール認証の問題を診断するには、次のツールを使用します。

| ツール | 用途 |
| --- | --- |
| **メッセージ ヘッダー アナライザー** | メッセージ ヘッダー (SPF、DKIM、DMARC、複合認証) からの認証結果を解析します。 https://mha.azurewebsites.net/で利用できます。 |
| **Microsoft リモート接続アナライザー** | ドメインの SPF、DKIM、DMARC 構成をテストします。 https://testconnectivity.microsoft.comで利用できます。 |
| **メッセージの追跡** | メッセージ配信を追跡し、Exchange 管理センター (EAC) で認証結果を表示します。 詳細については、「 [モダン EAC のメッセージ トレース](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac)」を参照してください。 |
| **なりすましインテリジェンスの分析** | ドメインのなりすましを行っている送信者を表示し、許可またはブロックします。 詳細については、「 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)」を参照してください。 |

### 認証結果をメッセージ ヘッダーで読み取る

認証エラーを診断するには、影響を受けるメッセージの `Authentication-Results` ヘッダーを調べます。 すべてのフィールドと理由コードの詳細については、「 [Authentication-Results メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo#authentication-results-message-header)」を参照してください。

#### ヘッダーの例

```text
Authentication-Results: spf=fail (sender IP is 192.168.50.50)
 smtp.mailfrom=contoso.com; dkim=pass (signature was verified)
 header.d=contoso.com; dmarc=fail action=quarantine
 header.from=contoso.com; compauth=fail reason=000
```

#### キー フィールド

| フィールド | 使用可能な値 | 意味 |
| --- | --- | --- |
| `spf` | `pass`､`fail`、`softfail`、`neutral`、`none`、`temperror`、`permerror` | 送信 IP に対して SPF 検証が渡されたかどうか。 |
| `dkim` | `pass`、`fail`、`none` | DKIM 署名の検証に成功したかどうか。 |
| `dmarc` | `pass`、`fail`、`bestguesspass`、`none` | DMARC 検証に合格したかどうか (SPF または DKIM がアラインメントで渡される必要があります)。 |
| `compauth` | `pass`、`fail`、`softpass`、`none` | メッセージが Microsoft の複合認証チェックに合格したかどうか (SPF、DKIM、およびその他の信号を組み合わせたもの)。 |
| `reason` | `000`、 `001`、 `002`、 `010`など。 | 複合認証結果の理由コード。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/eop-about"} -->
## すべてのクラウド メールボックスの組み込みのセキュリティ機能 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/eop-about
- Summary: すべてのクラウド メールボックスの組み込みのセキュリティ機能が、organizationの保護にどのように役立つかについて説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

すべてのクラウド メールボックスに組み込まれているセキュリティ機能は、Microsoft 365 organizationをスパム、マルウェア、フィッシング、その他のメールの脅威から保護するのに役立ちます。 これらの保護機能は、クラウド メールボックスを使用するすべての組織に含まれています。

これらの保護機能は、次の既定の脅威ポリシーを通じて既定で有効になっています。

- [マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)
- [スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)
- [フィッシング詐欺対策 (スプーフィング) 保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-about#anti-phishing-protection-for-all-cloud-mailboxes)

これらの機能の既定の脅威ポリシーは、すべての受信者に適用されます。 これらを無効にすることはできませんが、[既定のセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を有効にして構成するか、カスタム脅威ポリシーを作成してオーバーライドできます。

既定の脅威ポリシーでのセキュリティ設定のカスタマイズ、カスタム脅威ポリシーの作成、既定の標準または厳格なセキュリティ ポリシーの有効化およびすべての受信者の追加などを行うことができます。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

この記事の残りの部分では、すべてのクラウド メールボックスの組み込みのセキュリティ機能とその動作について説明します。

ヒント

すべてのクラウド メールボックスの組み込みのセキュリティ機能は、(Microsoft Exchange だけでなく) オンプレミスの電子メール環境を保護するために、スタンドアロン サブスクリプションでも使用できます。 詳細については、「 [オンプレミス メールボックスの組み込みのセキュリティ アドオン](https://learn.microsoft.com/ja-jp/exchange/standalone-eop/standalone-eop)」を参照してください。

### すべてのクラウド メールボックスの組み込みのセキュリティ機能のしくみ

次の図は、すべてのクラウド メールボックスの組み込みのセキュリティ機能がどのように機能するかを示しています。

[Image: インターネットからのメールまたは顧客フィードバックが Microsoft 365 に入り、すべてのクラウド メールボックス向けの組み込みセキュリティ機能を通過する様子を示す図。]

1. Microsoft 365 の受信メッセージは、最初に接続フィルターに渡され、送信者の評判が確認されます。 ほとんどの迷惑メールは、この時点で拒否されます。 詳細については、「[接続フィルターを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)」を参照してください。
2. メッセージまたはメッセージの添付ファイルにマルウェアが見つかった場合、メッセージは検疫に配信されます。 既定では、管理者のみがマルウェア検疫済みメッセージを表示および操作できます。 ただし、管理者は[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)を作成し、使用して、検疫済みメッセージに対してユーザーが実行できる操作を指定できます。 マルウェア対策保護の詳細については、「[マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)」を参照してください。
3. ポリシー フィルター処理は、メッセージに対して動作するように構成された [Exchange メール フロー ルール (トランスポート ルールとも呼ばれます)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) に対してメッセージを評価します。 たとえば、特定の送信者からのメッセージについてマネージャーに通知するルールを設定できます。

    Exchange Enterprise CAL with Services ライセンスを持つオンプレミスの組織では、[データ損失防止 (DLP)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/data-loss-prevention/data-loss-prevention) チェックもこの時点で行われます。
4. メッセージはアンチスパムおよびアンチフィッシングフィルタリングを通過します:

    - 迷惑メール対策ポリシーは、メッセージをバルク、迷惑メール、高確度迷惑メール、フィッシング、または高確度のフィッシングとして識別します。

        高確度のフィッシング メッセージは常に検疫に配信されます。 既定では、管理者のみが高確度のフィッシング メッセージを表示および操作できます。
    - フィッシング詐欺対策ポリシーは、メッセージをスプーフィングとして識別します。

    フィルターの判定 (検疫、迷惑メール フォルダーへの移動など) に基づいてメッセージに対して実行するアクションを構成できます。また、[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)を使用して、検疫済みメッセージに対してユーザーが実行できる操作を構成できます。 詳細については、「[迷惑メール対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」および「[すべてのクラウド メールボックスのフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)」を参照してください。

メッセージが、これらの保護層すべてを問題なくパスすると、受信者に配信されます。

詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

#### Microsoft 365 データセンター

Microsoft 365 は、最適な可用性を提供するよう設計された、複数のデータ センターから成る世界規模のネットワーク上で稼働します。 たとえば、あるデータセンターが使用できなくなった場合、電子メール メッセージはサービスの中断なく、自動的に別のデータセンターにルーティングされます。 各データセンターのサーバーがユーザーの代わりにメッセージを受け付け、組織をホストするサーバーとインターネットの間を分離するレイヤーが提供されます。 この高可用性のネットワークによって、Microsoft は適切なタイミングで組織に電子メールが配信されることを保証できます。

Microsoft は、*同じリージョン内でのみ*データセンター間の負荷分散を行います。 1 つのリージョンでサービスが提供されている場合は、すべてのメッセージがそのリージョンのメール ルーティングを使用して処理されます。

#### Microsoft 365 のコミュニケーション機能

Microsoft 365 の問題と新機能については、次のコミュニケーション チャネルを使用できます。

- サービス レベル イベントによる影響がある場合、コミュニケーション アラート (通常はベル アイコンが付きます) が https://admin.microsoft.com の Microsoft 365 管理センターに表示されます。 その項目を参照して、適切に対応することをお勧めします。
- https://admin.microsoft.com/Adminportal/Home?#/MessageCenter の Microsoft 365 メッセージ センターには、新機能と更新された機能に関する情報も含まれています。 詳細については、「[Microsoft 365 メッセージ センターの新機能と変更された機能を追跡する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)」を参照してください。
- 「[Microsoft 365 ロードマップ](https://www.microsoft.com/microsoft-365/roadmap?filters=&amp;searchterms=exchange%2Conline%2Cprotection)」は新機能を調べるためのお勧めの情報源です。
- また、新機能に関するブログ記事は、[Microsoft 365 ブログ](https://www.microsoft.com/microsoft-365/blog/) Web サイトにも投稿されています。

#### クラウド メールボックスのセキュリティ機能

このセクションでは、すべてのクラウド メールボックスの主要な組み込みセキュリティ機能の概要について説明します。

すべてのサブスクリプション プランの要件、重要な制限、機能の可用性については、「 [クラウド メールボックス サービスの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-protection-service-description/exchange-online-protection-service-description)」の説明を参照してください。

ヒント

- Microsoft 365 では、メッセージ内の既知の悪意のあるリンクを検出するため、いくつかの URL 禁止リストを使用しています。
- Microsoft 365 では、スパムを送信することが知られているドメインの膨大な一覧が使用されています。
- Microsoft 365 は、メッセージ本文とすべてのメッセージ添付ファイルのアクティブなペイロードにマルウェアがないか検査します。

| 機能 | コメント |
| --- | --- |
| **Protection** |  |
| 事前設定されたセキュリティ ポリシー | [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)[構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies) |
| マルウェア対策 | [マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)[よく寄せられる質問: マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq)[マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure) |
| 受信スパム対策 | [スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)[よく寄せられる質問: 迷惑メール対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq)[スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |
| 送信スパム対策 | [送信スパム保護](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)[送信スパム フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)[外部メールの自動転送を制御する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding) |
| 接続フィルター | [接続フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure) |
| フィッシング詐欺対策 | [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about)[すべてのクラウド メールボックスのフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure) |
| スプーフィング対策保護 | [なりすましインテリジェンスの分析](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)[テナントの許可/禁止リストを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about) |
| 配信されたスパム、マルウェア、フィッシング メッセージのゼロアワー自動消去 (ZAP) | [Exchange Online の ZAP](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) |
| テナントの許可/禁止リスト | [テナントの許可/禁止リストを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about) |
| メッセージ送信者の受信拒否一覧 | [送信者の受信拒否一覧を作成する](https://learn.microsoft.com/ja-jp/defender-office-365/create-block-sender-lists-in-office-365) |
| メッセージ送信者の受信許可一覧 | [送信者の受信許可一覧を作成する](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365) |
| ディレクトリ ベースのエッジ ブロック (DBEB) | [ディレクトリ ベースのエッジ ブロックを使用して無効な受信者に送信されたメッセージを拒否する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-directory-based-edge-blocking) |
| **検疫と報告** |  |
| 管理者による報告 | [管理者送信を使用して、疑いがあるスパム、フィッシング、URL、ファイルを Microsoft に提出する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) |
| ユーザーから報告されたメッセージの設定 | [ユーザーから報告された設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox) |
| 検疫 - 管理者 | [管理者として検疫済みメッセージとファイルを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)[よく寄せられる質問: 検疫済みメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-faq)[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)[スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo) 検疫済みメッセージのメッセージ ヘッダーは、[メッセージ ヘッダー アナライザー](https://mha.azurewebsites.net/)を使用して分析できます。 |
| 検疫 - エンドユーザー | [ユーザーとして隔離されたメッセージを検索して解除する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)[検疫通知を使用して検疫済みメッセージを解放および報告する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies) |
| **メール フロー** |  |
| メール フロー ルール | [Exchange Online のメール フロー ルール (トランスポート ルール)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules)[Exchange Online のメール フロー ルールでの条件と例外 (述語)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/conditions-and-exceptions)[Exchange Online でのメール フロー ルールの処理](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rule-actions)[Exchange Online のメール フロー ルールを管理する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/manage-mail-flow-rules)[Exchange Online のメール フロー ルールの手順](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rule-procedures) |
| 承認済みドメイン | [Exchange Online で承認済みドメインを管理する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains) |
| コネクタ | [Exchange Online でコネクタを使用してメール フローを構成する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/use-connectors-to-configure-mail-flow) |
| コネクタのフィルター処理の強化 | [Exchange Online のコネクタのフィルター処理の強化](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) |
| **監視** |  |
| メッセージの追跡 | [メッセージの追跡](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)[Exchange 管理センターでのメッセージ追跡](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac) |
| メールと共同作業に関するレポート | [メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security) |
| メール フロー レポート | [Exchange 管理センターのメール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports) |
| メール フローの分析情報 | [Exchange 管理センターのメール フローの分析情報](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-insights/mail-flow-insights) |
| 監査レポート | [Exchange 管理センターの監査レポート](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/exchange-auditing-reports/exchange-auditing-reports) |
| **サービス レベル アグリーメント (SLA) とサポート** |  |
| スパム対策有効性 SLA | &gt; 99% |
| 偽陽性率 SLA | &lt; 1:250,000 |
| ウイルス検出と SLA のブロック | 既知のウイルスの 100% |
| 月間稼働率 SLA | 99.999% |
| 1 日 24 時間、週 7 日の電話および Web テクニカル サポート | [ビジネス向け Microsoft 365 のサポートを受けることができます](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)。 |
| **その他の機能** |  |
| 地理的冗長性を備えたサーバーのグローバルネットワーク | Microsoft 365 は、最適な可用性を提供するよう設計された、複数のデータ センターから成る世界規模のネットワーク上で稼働します。 詳細については、この記事の前半の「Microsoft 365 データセンター」セクションを参照してください。 |
| オンプレミス サーバーでメールが受信できない場合のメッセージ キュー | 保留にされたメッセージはキュー内で 1 日間保持されます。 メッセージの再試行は、受信者のメールシステムから返されたエラーに基づいて行われます。 平均では、5 分ごとにメッセージの送信が再試行されます。 詳細については、「[メール フロー配信に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/mail-flow-about#mail-flow-delivery-faq)」を参照してください。 |
| アドオンとして利用可能な Office 365 Message Encryption | 詳細については、「[Office 365 での暗号化](https://learn.microsoft.com/ja-jp/purview/encryption)」をご覧ください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/external-senders-mail-flow-troubleshooting"} -->
## Microsoft 365 に送信されるメールのトラブルシューティング - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-mail-flow-troubleshooting
- Summary: この記事では、Microsoft 365 の受信トレイにメールを送信する際の問題のトラブルシューティング情報 &、Microsoft 365 のお客様への一括郵送のベスト プラクティスについて説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

この記事では、Microsoft 365 で受信者にメールを送信しようとしたときに問題が発生している送信者のトラブルシューティング情報と、顧客への一括郵送のベスト プラクティスについて説明します。

### IPやドメインの送信レピュテーションを管理していますか？

[すべてのクラウド メールボックスの組み込みのセキュリティ機能により、](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) スパム対策保護が提供されます。 また、SPF、DKIM、DMARC などの電子メール認証テクノロジを使用して、電子メールを送信するドメインが承認されていることを確認します。 Microsoft 365 フィルター処理には多くの要因が影響します。 たとえば、送信 IP、ドメイン、電子メール認証、リストの正確性、苦情率、コンテンツなどです。 送信者の評判やメール配信能力を低下させる主な要因の1つは、迷惑メール苦情率です。

### 新しい IP アドレスから電子メールを送信していますか

電子メールの送信に使用されたことのない IP アドレスは、通常、システムで評判がありません。 その結果、新しいソースからのメールで配信の問題が発生する可能性が高くなります。 IP アドレスがスパムを送信しないという評判を構築すると、通常、Microsoft 365 ではメール配信エクスペリエンスが向上します。

既存の SPF レコードを持つドメインの新しい IP では、通常、ドメインの送信評判の一部を継承する利点が追加されます。 ドメインの送信に関する評判が良好な場合、新しい IP の起動時間が短縮される可能性があります。 新しい IP は、ボリューム、リストの正確性、迷惑メールの苦情率に応じて、数週間以内に完全に増加することが予想されます。

### DNS が正しく設定されていることを確認する

メール ルーティングに必要な MX レコードなど、DNS レコードを作成および管理する方法については、DNS ホスティング プロバイダーに問い合わせる必要があります。

### ルーティング不可能な IP として自分をアドバタイズしないようにする

逆引き DNS 参照に失敗した送信者からのメールは受け入れられない場合があります。 場合によっては、正当な送信者が、Microsoft 365 への接続を開こうとしたときに、インターネットにルーティングできない IP として誤ってアドバタイズされます。 プライベート (ルーティング不可) ネットワーク用に予約されている IP アドレスは次のとおりです。

- 192.168.0.0/16 (または 192.168.0.0 ～ 192.168.255.255)
- 10.0.0.0/8 (または 10.0.0.0 ～ 10.255.255.255)
- 172.16.0.0/11 (または 172.16.0.0 ～ 172.31.255.255)

### Office 365 でユーザーに電子メールを送信すると、配信不能レポート (NDR) を受信する

一部の配信の問題は、Microsoft が送信者の IP アドレスをブロックした結果です。または、以前のスパム アクティビティにより、ユーザー アカウントが禁止送信者として識別されます。 配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) がエラーで受信されたと思われる場合は、NDR メッセージの指示に従って問題を解決します。

受信したエラーの詳細については、Exchange Onlineの配信[不能レポートEmail](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/non-delivery-reports-in-exchange-online)エラー コードの一覧を参照してください。

たとえば、次の NDR は、Microsoft が送信 IP アドレスをブロックしたことを示します。

`550 5.7.606-649 Access denied, banned sending IP [x.x.x.x]; To request removal from this list please visit https://sender.office.com/ and follow the directions.`

この一覧からの削除を要求するには、「 [リスト解除ポータルを使用して、ブロックされた送信者の一覧から自分を削除する](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-use-the-delist-portal-to-unblock-yourself)」を参照してください。

### メールが受信者の迷惑メール Email フォルダーに届きました

Microsoft 365 でメッセージが誤ってスパムとして識別された場合は、受信者と協力して、この誤検知メッセージを Microsoft に送信して分析することができます。 詳細については、「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### Microsoft 365 によって私の IP アドレスからのトラフィックが制限された

ソース IP アドレスから疑わしいアクティビティが検出されたため、次の NDR を受け取ります。 ソースからのメールは、評価中に一時的に制限されています。

`host xxxx.outlook.com [x.x.x.x]: 451 4.7.550 Access denied, please try again later`

メッセージを評価し、すべてが正常であると判断した後、制限を削除します。

### Microsoft 365 で送信者からメールを受信できない

Microsoft 365 送信者からメッセージを受信するには、ネットワークで Microsoft 365 データセンターで使用される IP アドレスからの接続が許可されていることを確認します。 詳細については、「 [Microsoft 365 URL と IP アドレス範囲」を](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)参照してください。

### Microsoft 365 ユーザーへの一括メール送信のベスト プラクティス

Microsoft 365 ユーザーに対して一括メール キャンペーンを頻繁に実施する場合は、このセクションのヒントに従ってください。

#### From 名に、メッセージを送信するユーザーが反映されていることを確認します

メッセージの件名行は、メッセージの内容の簡単な概要である必要があります。 メッセージ本文は、オファリング、サービス、または製品の内容を明確かつ簡潔に示す必要があります。 例:

正しい:

>
> 差出人: marketing@shoppershandbag.com  件名: クリスマスシーズンのカタログを更新しました!

正しくない:

>
> 差出人: someone@outlook.com  件名: カタログ

ユーザーが自分が誰であるか、何をしているかを知りやすくするほど、ほとんどのスパム フィルターを使用する場合の難易度は低くなります。

#### キャンペーン電子メールには必ず登録解除オプションを含める

マーケティングメール(特にニュースレター)には、常に登録を解除する方法が含まれている必要があります。 例:

`This email was sent to example@contoso.com by sender@fabrikam.com.`

`Update Profile/Email Address | Instant removal with SafeUnsubscribe&trade; | Privacy Policy`

[件名] 行に "Unsubscribe" を含むメールの送信を受信者に要求することは、ワンクリック オプションよりも望ましくなくなります。 受信者にメッセージの送信を要求する場合は、リンクによってすべての必須フィールドが設定されたフォームに移動します。

#### マーケティング電子メールまたはニュースレターの登録にダブル オプトイン オプションを使用する

この業界のベスト プラクティスは、会社が製品またはサービスにアクセスするために連絡先情報を登録することをユーザーに要求または推奨する場合に推奨されます。 登録プロセス中にマーケティングメールや電子ニュースレターにユーザーを自動的にサインアップする方法は、今日のインターネット環境では疑問です。

登録プロセスでニュースレターや特別オファーを受信するオプションが既定で選択されている場合、興味のないユーザーがメールを受け取る可能性が非常に高くなります。

Microsoft では、ダブル オプトイン オプションを推奨しています。つまり、マーケティング電子メールまたはニュースレターのチェック ボックスは既定では選択されていません。 さらに、登録フォームが送信されると、確認メールがユーザーに送信されます。 確認メールには、ユーザーがマーケティング電子メールを受信する決定を確認できる URL が含まれています。

二重オプトイン方法は、疑わしいメールマーケティングプラクティスを排除するのに役立ちます。これは、誰も彼らが意図せずにマーケティングメールにサインアップしたと主張できないためです。

#### 電子メール メッセージの内容が透過的かつトレース可能であることを確認する

Emailコンテンツは、メールの送信方法と同じくらい重要です。 次のベスト プラクティスを使用して、メール フィルター サービスによってメールにフラグが設定されていないことを確認します。

- 受信者が送信者をアドレス帳に追加するように要求する場合、このアクションは配信を保証しないことを明確に示す必要があります。
- メッセージ本文に含まれるリダイレクトは、類似性と一貫性があるべきで、多種多様であってはなりません。 このコンテキストのリダイレクトとは、リンクやドキュメントなど、メッセージから離れた任意の対象のことです。 多数の広告リンク、登録解除リンク、またはプロファイル リンクを更新している場合、それらはすべて同じドメインを指している必要があります。 例:

    正しい (すべてのドメインが同じです)。

    `unsubscribe.bulkmailer.com`

    `profile.bulkmailer.com`

    `options.bulkmailer.com`

    正しくありません (すべてのドメインが異なります)。

    `unsubscribe.bulkmailer.com`

    `profile.excite.com`

    `options.yahoo.com`
- 大きな画像や添付ファイルを含むコンテンツや、画像で完全に構成されるメッセージは避けてください。
- パブリック プライバシーまたは P3P 設定では、トラッキング ピクセルが存在することを明記する必要があります (Web バグまたはビーコン)。

#### データベースから不正な電子メール エイリアスを削除する

データベース内で NDR を引き起こした不正なメール アドレスは不要であり、電子メール フィルタリング サービスによる詳細な調査のために送信メールが危険にさらされます。 電子メール データベースを最新の情報に保ってください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/external-senders-microsoft-365-services"} -->
## Microsoft 365 にメールを送信する外部組織向けサービス - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-microsoft-365-services
- Summary: 電子メールをユーザーが安心して使用できるようにするため、Microsoft は各種ポリシーやテクノロジを用いて、ユーザーを保護しています。

Emailの不正使用、迷惑メール、詐欺メール (フィッシング) は、引き続きインターネットメールに負担がかかります。 Microsoft では、メールの使用に対する信頼を維持するために、ユーザーの保護に役立ついくつかの機能を使用しています。 ただし、正当な電子メールに影響を与えないことを理解しています。 そのため、外部の送信者が送信者の評判を積極的に管理し、Microsoft 365 ユーザーにメールを配信する機能を向上させるための一連のサービスが用意されています。

この概要では、Microsoft 365 のお客様でない場合でも、organizationに提供される利点に関する情報を提供します。

ヒント

Microsoft 365 のお客様ではなく、Microsoft 365 にメールを送信しようとしている場合は、この記事が適しています。 Microsoft 365 の管理者で、スパムとの戦いに関するヘルプが必要な場合は、この記事は役に立たされません。 代わりに、 [スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about) と [マルウェア対策に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)参照してください。

### Microsoft サポート

Microsoft では、Microsoft 365 受信者にメールを送信できないユーザー向けに、いくつかのサポート オプションが用意されています。 以下のことをお勧めします。

- 受信した配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) の指示に従います。
- 「外部送信者 [- Microsoft 365 に送信されたメールのトラブルシューティング」で、外部送信者](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-mail-flow-troubleshooting)が発生する最も一般的な問題を確認してください。
- Microsoft 365 の受信者にMicrosoft サポートに連絡し、代わりにサポート チケットを開くように依頼します。 通常、外部送信者は Microsoft 365 でサポート チケットを開けません。 ただし、ブロックされたソース IP アドレス空間の所有者と直接通信するためにMicrosoft サポートが必要になる法的な理由があります。

    Microsoft 365 の Microsoft テクニカル サポートの詳細については、「 [サポート](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-platform-service-description/support)」を参照してください。

### スパム対策 IP リスト解除ポータル

https://sender.office.com/のこのセルフサービス ポータルを使用すると、Microsoft 365 のブロックされた送信者の一覧からの削除を要求できます。 Microsoft 365 受信者にメッセージを送信中にエラーが発生した場合は、ポータルを使用します。 詳細については、「[リストから除外ポータルを使って、受信拒否リストから自分自身を削除する](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-use-the-delist-portal-to-unblock-yourself)」を参照してください。

### Exchange Online からの迷惑メールの不正使用とスパムの報告

サード パーティが利用規約に違反し、Microsoft 365 を使用して迷惑メールを送信することがあります。 Microsoft 365 送信者から迷惑メールを受け取った場合は、これらのメッセージを Microsoft に報告できます。 手順については、「 [メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### あなたが知る必要がある法的なもの

次の記事では、外部組織がスパム対策規則に従ってメールをブロックしないようにする方法について説明し、知っておくべき法的な内容が含まれています: [外部送信者 - ポリシー、プラクティス、ガイドライン](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-policies-practices-guidelines)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/external-senders-policies-practices-guidelines"} -->
## リファレンスポリシー、プラクティス、ガイドライン - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-policies-practices-guidelines
- Summary: Microsoft は、さまざまなポリシー、手順を開発し、不正な、望ましくない、または悪意のあるメールからユーザーを保護するために、いくつかの業界のベスト プラクティスを採用しました。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft は、Web 上におけるユーザー エクスペリエンスの信頼性を高めるための支援に取り組んでいます。 そのため、さまざまなポリシー、手順を作成し、業界のいくつものベスト プラクティスを採用して、ユーザーが不適切で望ましくない、または悪意のあるメールから保護されるよう取り組んできました。 ユーザーにメールを送信しようとしている送信者は、この取り組みを支援し、潜在的な配信の問題を回避するために、この記事のガイダンスを完全に理解し、従っていることを確認する必要があります。

これらのポリシーとガイドラインに準拠していない場合は、サポート チームがお客様を支援できない場合があります。 この記事に記載されているガイドライン、プラクティス、ポリシーに従い、送信 IP アドレスに基づいて配信の問題が引き続き発生している場合は、次の手順に従ってリスト解除要求を送信してください。 手順については、「 [リスト解除ポータルを使用して、ブロックされた送信者の一覧から自分を削除する](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-use-the-delist-portal-to-unblock-yourself)」を参照してください。

### 一般的な Microsoft ポリシー

Microsoft 365 ユーザーに送信されるEmailは、電子メールの送信と Microsoft 365 の使用を管理するすべての Microsoft ポリシーに準拠している必要があります。

- Microsoft 365 に適用されるサービス条件。特に、サービスを使用してスパムまたはマルウェアを配布することを禁止します。
- [Microsoft サービス規約](https://www.microsoft.com/servicesagreement/)

### 政府の規制

Microsoft 365 ユーザーに送信されるEmailは、該当する管轄区域における電子メール通信に適用されるすべての法律および規制に準拠している必要があります。

- [CAN-SPAM 法:ビジネスのためのコンプライアンス ガイド](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [「配信停止してほしい」への対応と責任：メールマーケティング担当者は「配信停止」の要求に応じなければならない](https://www.lawpublish.com/ftc-emai-marketers-unsubscribe-claims.html)

### テクニカル ガイドライン

Microsoft 365 に送信されるEmailは、次のドキュメントに記載されている該当する推奨事項に準拠している必要があります (一部のリンクは英語でのみ使用できます)。

- [RFC 2505:SMTP MTA のスパム対策の推奨事項](https://www.ietf.org/rfc/rfc2505.txt)
- [RFC 2920:コマンド パイプラインの SMTP サービス拡張機能](https://www.ietf.org/rfc/rfc2920.txt)

さらに、Microsoft 365 に接続する電子メール サーバーは、次の要件に準拠している必要があります。

- 送信者は、RFC 5321、RFC 5322 など、インターネット協会のインターネット エンジニアリング タスク フォース (IETF) によって公開されているように、インターネット電子メールの送信に関するすべての技術基準に準拠することが期待されます。
- 500 から 599 までの数字の SMTP エラー メッセージ コード (別名、永続的な配信不能レポート (NDR)) を受け取る場合、送信者はそのメッセージを対象の受信者に再送信してはなりません。
- 何度か配信不能応答が出されたなら、送信者は対象の受信者に対して電子メールの送信を中止する必要があります。
- 安全でない電子メール中継サーバーまたはプロキシ サーバー経由でメッセージを転送しないでください。
- 登録解除する方法は、個別のリストからであれ、送信者がホストするすべてのリストからであれ、受信者が簡単に見つけて実行できるように明記されている必要があります。
- 動的 IP アドレスからの接続が受け入れられない場合があります。
- 電子メール サーバーでは逆引き DNS レコードを有効にしておく必要があります。

### 評判の管理

送信者、ISP、およびその他のサービスプロバイダーは、送信元 IP アドレスのレピュテーションを積極的に管理する必要があります。

### Microsoft 365 の制限

送信者は、「 [組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-protection-service-description/exchange-online-protection-limits)の制限」に記載されている Microsoft 365 の制限に従う必要があります。

### 電子メール配信リソースと組織

Microsoft は、インターネットと電子メールのエコシステムを改善するために業界団体およびサービス プロバイダーと積極的に連携しています。 これらの組織は、Microsoft がサポートし、送信者が準ずるよう推奨されているベスト プラクティスに関する資料を公開しています。 これらの推奨事項に従って、世界中のいくつかのメール サービス プロバイダー間で電子メールを配信する能力が向上します。

- [メッセージング マルウェア モバイル不正使用防止ワーキング グループ](https://www.m3aawg.org/)
- [オンライン トラスト アライアンス](https://www.internetsociety.org/ota/)
- [電子メールの送信者とプロバイダーの結合](https://www.espcoalition.org/)

### 迷惑行為とスパムの報告

違法、虐待、望ましくない、または悪意のあるメールを報告するには、「 [メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。 これらの種類の通信の送信は Microsoft ポリシーに違反し、確認されたレポートに対して適切なアクションが実行されます。

### 法執行機関

お客様が法執行機関のメンバーであり、Microsoft 365 に関する法的ドキュメントを Microsoft Corporation に提供したい場合、または Microsoft に提出した法的ドキュメントに関する質問がある場合は、+1 (425) 722-1299 にお電話ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/external-senders-use-the-delist-portal-to-unblock-yourself"} -->
## ブロックされた送信者リストから自分のアドレスを削除し、5.7.511 アクセス拒否エラーに対処する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-use-the-delist-portal-to-unblock-yourself
- Summary: Microsoft 365 宛てのメール送信で発生する 5.7.606-649 の「アクセス拒否: 送信元 IP が禁止されています」エラーの解決方法と、5.7.511 の「アクセス拒否: 送信者が禁止されています」エラーへの対処方法について説明します。

Microsoft 365 の外部からのメール送信者として、Microsoft 365 の受信者に電子メールを送信しようとすると、 **Access 拒否** エラー メッセージが表示されますか? 正当なメールがブロックされている場合は、この記事の手順を使用してブロックを削除し、メールを Microsoft 365 受信者に配信できるようにします。

ヒント

送信者がブロックされた送信者の一覧に表示される理由は十分にありますが、間違いが発生する可能性があります。 このビデオを見て、ブロックされた送信者とリスト解除のバランスの取れた説明を確認してください。

>
> Microsoft 365 にメッセージを送信するためのベスト プラクティスの詳細については、次の記事を参照してください。
>
> - [外部送信者 - Microsoft 365 に送信されたメールのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-mail-flow-troubleshooting)
> - [リファレンス: ポリシー、プラクティス、ガイドライン](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-policies-practices-guidelines)
> - [Microsoft 365 にメールを送信するときに電子メール認証エラーを回避する方法](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#how-to-avoid-email-authentication-failures-when-sending-mail-to-microsoft-365)
>

Microsoft 365 では、 *ブロックされた送信者リスト* を使用して、スパム、なりすまし、フィッシング攻撃からお客様を保護します。 ソース IP アドレスがサービスに対する潜在的な脅威として識別された場合、送信元と Microsoft 365 組織間の電子メール通信を防ぐために、メッセージ ソースがブロックされた送信者リストに追加されます。

Microsoft 365 受信者へのメッセージが、次のような配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) で返された場合は、ブロックされた送信者の一覧に表示されます。

>
> 550 5.7.606-649 アクセスが拒否され、IP の送信が禁止されました [*ソース IP アドレス*]: このリストからの削除を要求するには、 https://sender.office.com/ にアクセスし、指示に従ってください。 詳細については、「[Exchange Online の電子メール配信不能レポート](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/non-delivery-reports-in-exchange-online)」を参照してください。

このような配信失敗については、外部のメッセージ送信者がブロックされた送信者リストからの削除を依頼できるように、https://sender.office.com ページを用意しています。

### 無効化ポータルを使って、受信拒否リストから自分自身を削除する

ヒント

エラー **5.7.511** が表示された場合は、 エラー コード 5.7.511 の修正方法 に関するセクションを参照してください。 リスト解除ポータルを使用して自分を修正することはできません。

1. にあるhttps://sender.office.comページに移動してください。
2. ページ上の指示に従います。 NDR を受信した電子メール アドレスと、エラー メッセージで指定された IP アドレスを使用します。 1 回の訪問につき 1 つの電子メール アドレスと 1 つの IP アドレスのみを入力できます。
3. ページが終了したら、[送信] を選択 **します**。
4. 次の例のようなメッセージが、**Office 365スパム対策 IP リスト解除ポータル** ページで入力した電子メール アドレスに送信されます。

    [Image: リスト解除ポータルを使用して要求を送信したときに受信した電子メール]

    リスト解除ポータルに戻すには、電子メール メッセージで確認リンクを選択します。
5. リスト解除ポータルで、[IP の **一覧を削除**する] を選択します。

ブロックされている送信者の一覧から IP アドレスが削除されると、[すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)を渡す電子メール メッセージと[、Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) ([複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)を含む) が Microsoft 365 受信者に配信されます。 メッセージが悪用または悪意を持たないことを確認します。 それ以外の場合は、IP アドレスが再度ブロックされる可能性があります。

注:

制限が削除される前に、結果が大きく異なる場合があります。 最大で 24 時間以上かかる場合があります。

#### エラー コード 5.7.511 を修正する方法

一部のシナリオでは、ブロックされた送信元 IP アドレスからの電子メール トラフィックに関するその他の調査が必要になる場合があります。 コード **5.7.511** の NDR でメッセージが返される場合、この記事で前述したように、リスト解除ポータルを使用することはできません。 例:

>
> 550 5.7.511 アクセス拒否、禁止された送信者[xxx.xxx.xxx.xxx]。 この一覧からの削除を要求するには、このメッセージを `delist@microsoft.com` に転送します。 詳細については、「 https://go.microsoft.com/fwlink/?LinkId=526653」を参照してください。

NDR で説明されているように、 `delist@microsoft.com` にメッセージを送信してメール ソースのブロックを解除します。 完全な NDR コードと IP アドレスを含めます。 Microsoft から 48 時間以内に次の手順で連絡します。

### 詳細情報

Outlook.com の登録解除フォームは**、コンシューマー サービス**[に関するページを参照してください](https://support.microsoft.com/supportrequestform/8ad563e3-288e-2a61-8122-3ba03d6b8d75)。 [提出](https://sendersupport.olc.protection.outlook.com/pm/troubleshooting.aspx)の方向については、まず *FAQ* をお読みください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/how-policies-and-protections-are-combined"} -->
## メール保護の順序と優先順位 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined
- Summary: 管理者は、保護設定の順序と脅威ポリシーの優先順位が Microsoft 365 の保護の適用にどのように影響するかを学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、複数の保護機能によって受信メールにフラグが設定される場合があります。 たとえば、すべての Microsoft 365 顧客が利用できるなりすまし対策保護や、Office 365のお客様にのみMicrosoft Defenderで利用できる偽装保護などです。 メッセージは、マルウェア、スパム、フィッシングなどの複数の検出スキャンも通過します。このすべてのアクティビティを考えると、どのポリシーが適用されるかについて混乱が発生する可能性があります。

一般に、メッセージに適用されるポリシーは、**CAT (Category)** プロパティの **X-Forefront-Antispam-Report** ヘッダーで識別されます。 詳細については、「[スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。

メッセージに適用されるポリシーを決定する主な要因は 2 つあります。

- **電子メール保護の種類の処理順序**: この順序は構成できません。次の表で説明します。

    | 順序 | メールの保護 | カテゴリ | 管理する場所 |
    | --- | --- | --- | --- |
    | 1 | マルウェア | `CAT:MALW` | [マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure) |
    | 2 | 高確度のフィッシング | `CAT:HPHSH` | [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |
    | 3 | フィッシング詐欺 | `CAT:PHSH` | [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |
    | 4 | スプーフィング – DMARC p=reject(Honor DMARC = On)^\*^ | `CAT:SPOOF` | [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure) |
    | 5 | スプーフィング – DMARC p=隔離(Honor DMARC = オン)^\*^ | `CAT:SPOOF` | [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure) |
    | 6 | スプーフィング^\*^ | `CAT:SPOOF` | [スプーフィング インテリジェンス分析](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence) |
    | 7^\*\*^ | ユーザー偽装 (保護されたユーザー) | `CAT:UIMP` | [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure) |
    | 8^\*\*^ | ドメイン偽装 (保護されたドメイン) | `CAT:DIMP` | [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure) |
    | 9^\*\*^ | メールボックス インテリジェンス (連絡先グラフ) | `CAT:GIMP` | [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure) |
    | 10 | 高確度スパム | `CAT:HSPM` | [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |
    | 11 | スパム | `CAT:SPM` | [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |
    | 12 | バルク | `CAT:BULK` | [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) |

    ^\*^ スプーフィングはフィッシングでよく使われる手法です。 アンチスプーフィング(DMARCの強制を含む)はアンチフィッシングポリシーで設定されています。 Honor DMARC = Offの場合、4行目と5行目が6行目に収束します(SpoofActionは暗黙的および明示的な失敗の両方に適用されます)。 偽知能=オフの場合、6行目は評価されません。

    ^\*\*^これらの機能は、Office 365のMicrosoft Defenderのフィッシング対策ポリシーでのみ使用できます。
- **ポリシーの優先順位: ポリシーの**優先順位が次の一覧に表示されます。

    1. スパム対策、マルウェア対策、フィッシング対策、安全なリンク^\*^安全な添付ファイル^\*^[ポリシー (有効](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)な場合)。
    2. Standard^\*^ (有効になっている場合) のスパム対策、マルウェア対策、フィッシング対策、安全なリンク^\*^、および安全な添付ファイルポリシー。
    3. [Defender for Office 365 評価ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#audit-mode-vs-blocking-mode-for-defender-for-office-365) (有効な場合) のフィッシング対策、安全なリンク、安全な添付ファイル。
    4. カスタムのスパム対策、マルウェア対策、フィッシング対策、安全なリンク^\*^、安全な添付ファイル^\*^ ポリシー (作成時)。

        カスタム脅威ポリシーは、ポリシーを作成するときに既定の優先度値が割り当てられます (新しい方が高くなります)、優先度の値はいつでも変更できます。 この優先度の値は、その種類の脅威ポリシー (スパム対策、マルウェア対策、フィッシング対策など) のアプリケーションの順序に影響します。 優先度の値は、前の表で説明したように、カスタム脅威ポリシーが処理の順序で適用される場所には影響しません。
    5. 等しい値の場合:

        - [組み込みの保護プリセット セキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies) ポリシーの安全なリンクと安全な添付ファイル ポリシー^\*^。
        - マルウェア対策、スパム対策、フィッシング対策の既定のポリシー。

        組み込みの保護プリセット セキュリティ ポリシーに対して例外を構成できますが、既定の脅威ポリシーに対して例外を構成することはできません (すべての受信者に適用され、無効にすることはできません)。

    ^\*^Defender for Office 365 のみ。

    重要

    受信者が含まれている他のポリシーの数に関係なく、同じ受信者が意図的または意図せずに複数のポリシーに含まれている場合は、その受信者に適用されるのは、その種類の最初のポリシー (スパム対策、マルウェア対策、フィッシング対策など) *だけ* であるためです。 受信者の複数のポリシーで設定をマージまたは結合することはありません。 受信者は、その種類の残りのポリシーの設定の影響を受けません。

たとえば、"Contoso Executives" という名前のグループは、次のポリシーに含まれています。

- 厳密な事前設定されたセキュリティ ポリシー
- 優先度の値が 0 (最も高い優先度) を持つカスタムスパム対策ポリシー
- 優先度値 1 のカスタムスパム対策ポリシー。

Contoso エグゼクティブのメンバーに適用されるスパム対策ポリシー設定はどれですか? 厳密な事前設定されたセキュリティ ポリシー。 カスタムスパム対策ポリシーの設定は、Contoso エグゼクティブのメンバーには無視されます。厳密な事前設定されたセキュリティ ポリシーは常に最初に適用されるためです。

別の例として、同じ受信者に適用されるOffice 365と、ユーザー偽装となりすましの両方を含むメッセージについて、Microsoft Defenderの次のカスタムフィッシング対策ポリシーを考えてみましょう。

| ポリシー名 | 優先度 | ユーザー偽装 | なりすまし対策 |
| --- | --- | --- | --- |
| ポリシー A | 1 | オン | オフ |
| ポリシー B | 2 | オフ | オン |

1. スプーフィング (5) は、電子メール保護の種類の処理の順序でユーザー偽装 (6) の前に評価されるため、メッセージはスプーフィングとして識別されます。
2. ポリシー A は、ポリシー B よりも優先度が高いため、最初に適用されます。
3. ポリシー A の設定に基づいて、スプーフィング対策がオフになっているため、メッセージに対してアクションは実行されません。
4. フィッシング対策ポリシーの処理は、含まれているすべての受信者に対して停止するため、ポリシー B はポリシー A にも含まれている受信者には適用されません。

受信者が必要な保護設定を確実に取得できるようにするには、ポリシー メンバーシップに次のガイドラインを使用します。

- 優先度の高いポリシーには少数のユーザーを割り当て、優先度の低いポリシーには多数のユーザーを割り当てます。 既定の脅威ポリシーは常に最後に適用されます。
- 優先度の高いポリシーを構成して、優先順位の低いポリシーよりも厳密または特殊な設定を設定します。 カスタム脅威ポリシーの設定と既定の脅威ポリシーを完全に制御できますが、事前設定されたセキュリティ ポリシーのほとんどの設定は制御されません。
- 使用するカスタム ポリシーの数を減らしてください (Standardまたは厳密な事前設定セキュリティ ポリシー、または既定の脅威ポリシーよりも特殊な設定を必要とするユーザーにのみカスタム ポリシーを使用します)。

### 付録

すべてのクラウド メールボックスと Defender for Office 365の[組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)で、ユーザーが許可およびブロック、organization 許可とブロック、フィルター処理スタックの判定を行う方法を理解Office 365重要です。

- スタックのフィルター処理とその組み合わせ方法については、「[Office 365のMicrosoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。
- フィルター 処理スタックが判定を決定した後は、ポリシーと構成されたアクションが評価organization。
- ユーザーの差出人セーフ リストとブロックされた送信者リストに同じメール アドレスまたはドメインが存在する場合、差出人セーフ リストが優先されます。
- 許可エントリに同じエンティティ (メール アドレス、ドメイン、なりすまし送信インフラストラクチャ、ファイル、または URL) が存在し、テナント許可/ブロック リストのブロック エントリが存在する場合、ブロック エントリが優先されます。
- マルウェアと信頼度の高いフィッシング判定の場合、テナントの許可/ブロックリストに許可エントリを直接作成することはできません。 代わりに、の https://security.microsoft.com/reportsubmission ページを使用して、**[電子メール](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)**、**[電子メールの添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-attachments-to-microsoft)**、または **[URL を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)** Microsoft に送信します。 **[クリーン確認しました**] を選択した後、[**このメッセージを許可する**]、[**このファイルを許可する**] または [**この URL を許可**する] を選択して、ドメインとメール アドレス、ファイル、または URL の許可エントリを作成できます。
- [マルウェア対策ポリシーの \[共通添付ファイル\] フィルターで](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)ファイルの種類を使用する場合、[テナントの許可/ブロック] リストまたは Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) で同じファイルを許可しても、判定は上書きされません。

#### ユーザーの許可とブロック

次の表に示すように、ユーザーの *セーフリスト コレクション* ([差出人セーフ リスト]、[安全な受信者] リスト、および各メールボックスの [ブロックされた送信者] リスト) のエントリは、いくつかのフィルター処理スタックの判定をオーバーライドできます。

| スタックの判定のフィルター処理 | ユーザーの差出人セーフ リスト | ユーザーの [ブロックされた送信者] の一覧 |
| --- | --- | --- |
| マルウェア | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
| 高確度のフィッシング | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
| フィッシング詐欺 | **ユーザーの優先**: Emailユーザーの受信トレイに配信されます | **組織が優先**: 該当するスパム対策ポリシーによってアクションが決定されます |
| 高確度スパム | **ユーザーの優先**: Emailユーザーの受信トレイに配信されます | **組織が優先**: 該当するスパム対策ポリシーによってアクションが決定されます |
| スパム | **ユーザーの優先**: Emailユーザーの受信トレイに配信されます | **組織が優先**: 該当するスパム対策ポリシーによってアクションが決定されます |
| バルク | **ユーザーの優先**: Emailユーザーの受信トレイに配信されます | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
| スパムではない | **ユーザーの優先**: Emailユーザーの受信トレイに配信されます | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |

- Exchange Onlineでは、次のいずれかのシナリオでメッセージが検疫された場合、差出人セーフ リストのドメイン許可が機能しない可能性があります。
    - メッセージは、マルウェアまたは高信頼フィッシングとして識別されます (マルウェアと高信頼フィッシング メッセージは検疫されます)。
    - [迷惑メール対策ポリシーのアクション](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#actions-in-anti-spam-policies)は、迷惑メール Email フォルダーにメールを移動する代わりに検疫するように構成されます。
    - 電子メール メッセージのメール アドレス、URL、またはファイルも、[ [テナントの許可/ブロック一覧](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#block-entries-in-the-tenant-allowblock-list)] のブロック エントリにあります。

ユーザー メールボックスのセーフリストコレクションとスパム対策の設定の詳細については、「クラウド メールボックスで [迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」を参照してください。

#### 組織の許可とブロック

組織では、次の表に示すように、フィルター処理スタックの判定を許可およびブロックでオーバーライドできます。

- [高度な配信ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure) (指定された SecOps メールボックスとフィッシング シミュレーション URL のフィルター処理をスキップする):

    | スタックの判定のフィルター処理 | 高度な配信ポリシーの許可 |
    | --- | --- |
    | マルウェア | **組織の優先**: メールボックスに配信Email |
    | 高確度のフィッシング | **組織の優先**: メールボックスに配信Email |
    | フィッシング詐欺 | **組織の優先**: メールボックスに配信Email |
    | 高確度スパム | **組織の優先**: メールボックスに配信Email |
    | スパム | **組織の優先**: メールボックスに配信Email |
    | バルク | **組織の優先**: メールボックスに配信Email |
    | スパムではない | **組織の優先**: メールボックスに配信Email |
- [Exchange メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) (トランスポート ルールとも呼ばれます):

    | スタックの判定のフィルター処理 | メール フロー ルールでは、^\*^ | メール フロー ルール ブロック |
    | --- | --- | --- |
    | マルウェア | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | 高確度のフィッシング | **フィルター優先**: 複雑なルーティングを除いて検疫されたEmail | **フィルターの優先**: 検疫Email |
    | フィッシング詐欺 | **組織の優先**: メールボックスに配信Email | **フィルターの優先**: 該当するスパム対策ポリシーのフィッシング アクション |
    | 高確度スパム | **組織の優先**: メールボックスに配信Email | **フィルターの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | スパム | **組織の優先**: メールボックスに配信Email | **フィルターの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | バルク | **組織の優先**: メールボックスに配信Email | **フィルターの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | スパムではない | **組織の優先**: メールボックスに配信Email | **組織の優先**: ユーザーの迷惑メール Email フォルダーに配信Email |

    ^\*^Microsoft 365の前で非Microsoftセキュリティサービスや機器を使用している組織は、[スパムフィルタリングのメールフロールール](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)(スパム信頼レベルまたはSCL -1)を回避する代わりに、[認証受信チェーン(ARC)(](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)サービスにお問い合わせください)や[コネクターの強化フィルタリング(スキップリス](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)ティングとも呼ばれる)の使用を検討してください。 これらの改善された方法により、メール認証の問題が軽減され、 [多層防御](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/defense-in-depth-guide) のメール セキュリティが促進されます。
- [接続フィルター処理](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)での IP 許可リストと IP ブロック リスト:

    | スタックの判定のフィルター処理 | IP 許可リスト | IP ブロック リスト |
    | --- | --- | --- |
    | マルウェア | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | 高確度のフィッシング | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | フィッシング詐欺 | **組織の優先**: メールボックスに配信Email | **組織の勝利**: Emailサイレント ドロップ |
    | 高確度スパム | **組織の優先**: メールボックスに配信Email | **組織の勝利**: Emailサイレント ドロップ |
    | スパム | **組織の優先**: メールボックスに配信Email | **組織の勝利**: Emailサイレント ドロップ |
    | バルク | **組織の優先**: メールボックスに配信Email | **組織の勝利**: Emailサイレント ドロップ |
    | スパムではない | **組織の優先**: メールボックスに配信Email | **組織の勝利**: Emailサイレント ドロップ |
- [スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)の設定を許可およびブロックする:

    - 許可されている送信者とドメインの一覧。
    - ブロックされた送信者とドメインの一覧。
    - 特定の国/地域または特定の言語のメッセージをブロックします。
    - [スパム対策ポリシーの高度なスパム フィルター (ASF) 設定に](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)基づいてメッセージをブロックします。

    | スタックの判定のフィルター処理 | スパム対策ポリシーでは、 | スパム対策ポリシー ブロック |
    | --- | --- | --- |
    | マルウェア | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | 高確度のフィッシング | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | フィッシング詐欺 | **組織の優先**: メールボックスに配信Email | **組織が優先**: 該当するスパム対策ポリシーのフィッシング アクション |
    | 高確度スパム | **組織の優先**: メールボックスに配信Email | **組織の優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | スパム | **組織の優先**: メールボックスに配信Email | **組織の優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | バルク | **組織の優先**: メールボックスに配信Email | **組織の優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
    | スパムではない | **組織の優先**: メールボックスに配信Email | **組織の優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
- [\[テナントの許可/ブロック\] ボックスの一覧のエントリを許可](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#allow-entries-in-the-tenant-allowblock-list)する: 許可エントリには次の 2 種類があります。

    - **メッセージ レベル** では、メッセージ内のエンティティに関係なく、エントリがメッセージ全体に対して機能することを許可します。 メール アドレスとドメインの許可エントリは、メッセージ レベルの許可エントリです。 これにより、エントリが一括およびスパムの判定をオーバーライドし、機械学習モデルからの高信頼フィッシング判定をオーバーライドできます。
    - **エンティティ レベル** では、エントリがエンティティのフィルター処理の判定に基づいて動作することを許可します。 URL、なりすまし送信者、およびファイルの許可エントリは、エンティティ レベルの許可エントリです。 マルウェアと信頼度の高いフィッシング判定をオーバーライドするには、エンティティ レベルの許可エントリを使用する必要があります。このエントリは、 [既定でセキュリティで保護](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)されているために送信によってのみ作成できます。

    | スタックの判定のフィルター処理 | Email アドレス/ドメイン |
    | --- | --- |
    | マルウェア | **フィルターの優先**: 検疫Email |
    | 高確度のフィッシング | **フィルターの優先**: 検疫Email |
    | フィッシング詐欺 | **組織の優先**: メールボックスに配信Email |
    | 高確度スパム | **組織の優先**: メールボックスに配信Email |
    | スパム | **組織の優先**: メールボックスに配信Email |
    | バルク | **組織の優先**: メールボックスに配信Email |
    | スパムではない | **組織の優先**: メールボックスに配信Email |
- [\[テナントの許可/ブロック\] リストのエントリをブロックします](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#block-entries-in-the-tenant-allowblock-list)。

    | スタックの判定のフィルター処理 | Email アドレス/ドメイン | 偽装 | File | URL |
    | --- | --- | --- | --- | --- |
    | マルウェア | **フィルターの優先**: 検疫Email | **フィルターの優先**: 検疫Email | **組織の優先**: 検疫Email | **フィルターの優先**: 検疫Email |
    | 高確度のフィッシング | **組織の優先**: 検疫Email | **フィルターの優先**: 検疫Email | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
    | フィッシング詐欺 | **組織の優先**: 検疫Email | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング アクション | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
    | 高確度スパム | **組織の優先**: 検疫Email | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング アクション | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
    | スパム | **組織の優先**: 検疫Email | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング アクション | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
    | バルク | **組織の優先**: 検疫Email | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング アクション | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
    | スパムではない | **組織の優先**: 検疫Email | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング アクション | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |

#### ユーザーとorganizationの設定が競合する場合

次の表では、ユーザーの許可/ブロック設定と許可/ブロック設定の両方がメッセージに影響organization場合の競合の解決方法について説明します。

| 許可/ブロックorganizationの種類 | ユーザーの差出人セーフ リスト | ユーザーの [ブロックされた送信者] の一覧 |
| --- | --- | --- |
| [テナントの許可/ブロック] リストで次のエントリをブロックします。 <br>- Emailアドレスとドメイン<br>- Files<br>- URL | **組織の優先**: 検疫Email | **組織の優先**: 検疫Email |
| テナント許可/ブロックリストでなりすまし送信者のエントリをブロックする | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング インテリジェンス アクション | **組織の優先**: 該当するフィッシング対策ポリシーでのスプーフィング インテリジェンス アクション |
| 高度な配信ポリシー | **ユーザー優先**: メールボックスに配信Email | **組織の優先**: メールボックスに配信Email |
| スパム対策ポリシーの設定をブロックする | **ユーザー優先**: メールボックスに配信Email | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
| DMARC ポリシーを適用する | **ユーザー優先**: メールボックスに配信Email | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
| メール フロー ルールによるブロック | **ユーザー優先**: メールボックスに配信Email | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
| 次の方法で許可します。 <br>- メール フロー ルール<br>- IP 許可リスト (接続フィルター ポリシー)<br>- 許可される送信者とドメインの一覧 (スパム対策ポリシー)<br>- テナントの許可/禁止リスト | **ユーザー優先**: メールボックスに配信Email | **ユーザーの優先**: ユーザーの迷惑メール Email フォルダーに配信Email |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mail-flow-about"} -->
## Microsoft 365 のメール フロー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mail-flow-about
- Summary: 管理者は、クラウド メールボックスを使用するすべての組織におけるメール フローとルーティングの構成オプションについて学ぶことができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、お客様の組織に送信されるすべてのメッセージは、ユーザーに表示される前に、[すべてのクラウド メールボックス向けの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)を通過します。 メッセージをユーザー メールボックスにルーティングする前に、メッセージをルーティングする方法に関するオプションがあります。

### メッセージとメッセージ アクセス オプションの操作

Microsoft 365 では、メッセージのルーティング方法に柔軟性が提供されます。 次の記事では、メール フロー プロセスの手順について説明します。

- [ディレクトリ ベースのエッジ ブロックでは](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-directory-based-edge-blocking) 、サービス ネットワーク境界で無効な受信者へのメッセージが既定で拒否されます。
- [Microsoft 365 で承認済みドメインを表示または編集するには、Microsoft 365](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains) に関連付けられているメール ドメインを管理する方法について説明します。
- 組織に追加したサブドメインを管理できます。 サブドメインの詳細については、「[Exchange Onlineのサブドメインのメール フローを有効にする](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/enable-mail-flow-for-subdomains)」を参照してください。
- [コネクタを使用してメール フローを構成すると、コネクタ](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/use-connectors-to-configure-mail-flow) が導入され、それらを使用してメール ルーティングをカスタマイズする方法が示されます。 シナリオには、パートナー組織との安全な通信の保証とスマート ホストのセットアップが含まれます。
- [コネクタの拡張フィルター処理では、](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) インターネット メールが Microsoft 365 に配信される前にサービスまたはデバイスにルーティングされる場合にコネクタを構成する方法について説明します。
- すべてのクラウド メールボックスの組み込みセキュリティ機能がオンプレミスの Exchange メールボックスを保護する環境では、クラウドからスパム フィルター処理の判定を認識するために、オンプレミスの Exchange organizationで Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を構成する必要があります。 詳細については、「[クラウドで検出されたスパムをオンプレミスのメールボックスの迷惑メール Email フォルダーに配信する](https://learn.microsoft.com/ja-jp/exchange/standalone-eop/configure-eop-spam-protection-hybrid)」を参照してください。

    各ユーザーの迷惑メール Email フォルダーにメッセージを移動しない場合は、既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーを編集して、別のアクションを選択できます。 詳細については、「 [スパム対策ポリシーでのアクション](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#actions-in-anti-spam-policies)」を参照してください。

### メール フローを確認する

Microsoft 365 メール フローが正しく動作していることを確認するには、次のテストを使用します。

- 任意の Web ベースのメール アカウントから Microsoft 365 organizationの受信者に電子メール メッセージを送信します。
- organizationのユーザーから Web ベースのメール アカウントに電子メール メッセージを送信します。
- オンプレミス環境またはパートナー organization間の電子メール通信用にコネクタを構成した場合は、組み込みのコネクタ検証を使用してメール フローをテストできます。 詳細については、「[Exchange Onlineでのコネクタの検証](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/validate-connectors)」を参照してください。

### IPv6 経由での匿名受信メールのサポート

Microsoft 365 では、IPv6 経由での匿名受信メールの受信がサポートされていますが、organizationで有効になっていない可能性があります。 次のエラーでわかります。

>
> 550 5.2.1 サービスを利用できません。[contoso.com] は IPv6 経由でメールを受け付けません。

このエラーが発生した場合は、 [サポート リクエストを開](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)くことで、IPv6 サポート経由の匿名受信メールをオプトインできます。

オプトインした後、ソース メール サーバーは、電子メール配信を成功させるために、次の両方の要件を満たす必要があります。

- ソース IPv6 アドレスには、IPv6 アドレスからドメイン名を検索できる有効な逆引き DNS ルックアップ (PTR) レコードが必要です。 そうでない場合は、次のエラーが発生します。

>
> 450 4.7.25 サービスを使用できません。IPv6 アドレス [2a01:111:f200:2004::240] を送信するには、逆引き DNS レコードが必要です。
- 送信者のドメインは、Sender Policy Framework (SPF) または DomainKeys Identified Mail (DKIM) の検証に合格する必要があります。 Microsoft 365 の電子メール認証レコードの詳細については、「[Email認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。 そうでない場合は、次のエラーが発生します。

>
> 450 4.7.26 サービスを使用できません。IPv6 経由で送信されたメッセージ [2a01:111:f200:2004::240] は SPF または DKIM 検証に合格する必要があります。

IPv6 ソースからの匿名メールは、[すべてのクラウド メールボックスとOffice 365のMicrosoft Defenderの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)を経由します。

### メール フロー配信に関する FAQ

この FAQ では、Microsoft 365 のキューメッセージ、遅延メッセージ、およびバウンスメッセージに関する情報を提供します。

#### なぜメールはキューイングされるのですか?

サービスが配信のために宛先サーバーに接続できない場合、メッセージはキューに登録または遅延されます。 宛先サーバーから 500 シリーズ (永続的) エラーが返された場合、メッセージは遅延されません。

#### メッセージはどのようなときに保留状態になるのですか?

メッセージは、宛先サーバーへの接続が確立できない場合に保持され、宛先サーバーから一時的なエラーが返されます。 たとえば、接続がタイムアウトしたり、接続が拒否されたり、他の 400 シリーズのエラーが発生したりします。 500 シリーズ (永続的) エラーにより、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) でメッセージが返されます。

#### メッセージが保留される期間と再試行の間隔はどのくらいですか?

保留メッセージは当社のキュー内に1日間保持されます。 再試行は、宛先の電子メール サーバーから受信したエラーに基づいています。 最初のいくつかの遅延は 15 分以下です。 以降の再試行の間隔は、最大 60 分に増加します。 間隔期間の拡張は動的であり、複数の変数 (キュー サイズ、内部メッセージの優先順位など) を考慮します。

#### 電子メール サーバーへの通信が復元された後、キューに登録されたメッセージはどのように配布されますか?

キューに登録されたメッセージは、受信した順序で自動的に処理され、サーバーが使用できなくなったときに配信のためにキューに入れられます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-about"} -->
## Office 365にMicrosoft Defenderが必要な理由 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about
- Summary: プラン 1 およびプラン 2 の機能を使用して、Office 365のMicrosoft Defenderが、フィッシング、マルウェア、ビジネス メールの侵害から電子メールとコラボレーションを保護する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織には[組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)が含まれていますが、Office 365のMicrosoft Defenderは、Microsoft 365 の主要な電子メールおよびコラボレーション セキュリティ ソリューションです。

この記事では、電子メールとコラボレーションの *保護ラダー* について説明します。 ラダーは、すべてのクラウド メールボックスの組み込みのセキュリティ機能から始まり、Defender for Office 365 Plan 1 と Defender for Office 365 Plan 2 に進みます。

ヒント

この記事のコンパニオンとして、[Office 365セットアップ ガイドのMicrosoft Defender](https://setup.cloud.microsoft/defender/office-365-setup-guide)を参照して、ベスト プラクティスを確認し、電子メール、リンク、コラボレーションの脅威から保護します。 機能には、安全なリンク、安全な添付ファイルなどがあります。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、[Microsoft 365 管理センターの自動セットアップ ガイドOffice 365](https://admin.microsoft.com/Adminportal/Home?Q=ADG#/modernonboarding/office365advancedthreatprotectionadvisor) Microsoft Defenderにアクセスできます。

この記事は、セキュリティ運用 (SecOps) 担当者、Microsoft 365 管理者、または Defender for Office 365の詳細を知りたい意思決定者を対象としています。

ヒント

**Outlook.com**、**Microsoft 365 Family**、または**Microsoft 365 Personal**を使用していて、*Safelinks* または*高度な添付ファイルスキャン*に関する情報が必要な場合は、「[Microsoft 365 サブスクライバーの高度な Outlook.com セキュリティ](https://support.microsoft.com/office/882d2243-eab9-4545-a58a-b36fee4a46e2)」を参照してください。

Microsoft 365 サブスクリプションを初めて利用する場合で、開始する前にライセンスを確認したい場合は、 にある Microsoft 365 管理センターの https://admin.microsoft.com/Adminportal/Home#/subscriptions ページにアクセスしてください。

Defender for Office 365の保護ラダーには、次の要素が含まれています。

1. **すべてのクラウド メールボックスの組み込みのセキュリティ機能: クラウド メールボックス**を含むすべての Microsoft 365 サブスクリプションに含まれます。
2. **Defender for Office 365プラン 1**: 中小企業 (Microsoft 365 E3/G3、Microsoft 365 Business Premiumなど) に対応する一部のMicrosoft 365 サブスクリプションに含まれています。
3. **Defender for Office 365 プラン 2**: エンタープライズ組織 (Microsoft 365 A5/E5/G5 など) に対応する一部の Microsoft 365 サブスクリプションに含まれています。

Defender for Office 365は、クラウド メールボックスを使用する多くの Microsoft 365 サブスクリプションのアドオン サブスクリプションとしても利用できます。

Defender for Office 365 プラン 1 には、プラン 2 で使用できる機能のサブセットが含まれています。 Defender for Office 365 プラン 2 には、プラン 1 では使用できない多くの機能が含まれています。

ヒント

Defender for Office 365を含むサブスクリプションの詳細については、[Microsoft 365 ビジネス プランの比較](https://aka.ms/M365BusinessPlans)と[Microsoft 365 Enterpriseプランの比較](https://aka.ms/M365EnterprisePlans)に関するページを参照してください。

以下の包括的なリファレンスを使用して、Defender for Office 365 プラン 1 またはプラン 2 のライセンスが Microsoft 365 サブスクリプションに含まれているかどうかを確認します。[ライセンスの製品名とサービス プラン識別子](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)。

次の対話型ガイドを使用して、Defender for Office 365がorganizationを保護する方法を確認します。Office 365[のMicrosoft Defenderを使用してorganizationを保護します](https://aka.ms/MSDO-IG)。

[このページ](https://www.microsoft.com/security/business/siem-and-xdr/microsoft-defender-office-365#pmg-allup-content)を使用して、プランを比較し、Defender for Office 365を購入します。

次の説明は、Defender for Office 365の保護ラダーの概要です。

- **すべてのクラウド メールボックスの組み込みのセキュリティ機能により** 、広範なボリューム ベースの既知の電子メール攻撃が防止されます。
- **Defender for Office 365 プラン 1** では、ゼロデイ マルウェア、フィッシング、ビジネス メール侵害 (BEC) から電子メールとコラボレーション機能を保護します。
- **Defender for Office 365 Plan 2** では、フィッシング シミュレーション、侵害後の調査、ハンティング、対応、自動化が追加されます。

ただし、Defender for Office 365の保護の*アーキテクチャ*は、セキュリティ*の累積的なレイヤー*として考えることもできます。各レイヤーには異なる*セキュリティ重点*があります。 このアーキテクチャを次の図に示します。

[Image: Defender for Office 365の保護と、メール認証に関するメモなど、サービスに重点を置いた相互の関係に関する図。]

保護ラダーのすべてのレベルでは、脅威の保護、検出、調査、対応が可能です。 しかし、保護ラダーを上に移動すると、 *使用可能な機能* と *自動化* が増加します。

Microsoft 365 で電子メールに onmicrosoft.com ドメインのみを使用する場合も、カスタム ドメインを使用する場合でも、使用済みドメインと未使用ドメインの電子メール認証を構成することが重要です。 DNS の SPF、DKIM、DMARC レコードを使用すると、Microsoft 365 はスプーフィング攻撃からより正確に保護できます。 詳細については、「[認証のEmail](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。

### Defender for Office 365 のセキュリティの階段

Defender for Office 365の利点を特定するのは困難な場合があります。 次のサブセクションでは、次のセキュリティ 領域を使用して、各製品の機能について説明します。

- 脅威の防止と検出。
- 脅威の調査。
- 脅威への対応。

#### すべてのクラウド メールボックスの組み込みセキュリティ機能の機能

クラウド メールボックスを持つすべての組織に含まれる組み込みのセキュリティ機能を次の表にまとめます。

| 防止/検出 | 調査 | 応答 |
| --- | --- | --- |
| - [マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)^\*^<br>- [スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)^\*^（[一括メール保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about)を含む）<br>- [フィッシング対策（スプーフィング保護）](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)^\*^（[Spoof intelligence insight](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence) を含む）<br>- [送信スパム保護](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)<br>- [接続フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)<br>- [隔離](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about) と [隔離ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)<br>- [管理者が Microsoft に送信した申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) と [ユーザーから報告されたメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox) による誤検知および見逃しの報告<br>- [テナントの許可/ブロック リストでエントリを許可またはブロック](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)する対象:<br>    - ドメインとメール アドレス<br>    - 偽装<br>    - URL<br>    - Files | - [監査ログ検索](https://learn.microsoft.com/ja-jp/defender-office-365/audit-log-search-defender-portal)<br>- [メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)<br>- [メール セキュリティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security) | - [メールのゼロアワー自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-email-messages)<br>- [テナント許可/ブロック一覧](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)のエントリを絞り込んでテストする |

^\*^関連する機能は、既定の脅威ポリシー、カスタム脅威ポリシー、[Standardと厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)で使用できます。 使用する方法の決定に関するヘルプについては、「 [脅威ポリシー戦略を決定](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#determine-your-protection-policy-strategy)する」を参照してください。

詳細については、「 [すべてのクラウド メールボックスの組み込みのセキュリティ機能」を](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)参照してください。

#### Defender for Office 365 プラン 1 の機能

Defender for Office 365 プラン 1 では、より多くの*防止*と*検出*機能が追加されます。

すべてのクラウド メールボックスの組み込みセキュリティ機能に加えて**、Defender for Office 365 プラン 1** で取得する追加機能について、次の表で説明します。

| 防止/検出 | 調査 | 応答 |
| --- | --- | --- |
| - [偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-about#additional-anti-phishing-protection-in-microsoft-defender-for-office-365)など、[フィッシング対策ポリシーの次の追加機能](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight):<br>    - ユーザーおよびドメインのなりすまし保護<br>    - メールボックス インテリジェンスによるなりすまし保護 (コンタクト グラフ)<br>    - [フィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)<br>- [メールの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)<br>- [SharePoint、OneDrive、およびMicrosoft Teams内のファイルの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)<br>- [メール、Office クライアント、および Teams の安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)<br>- https://security.microsoft.com/viewalertsv2 でのメールとコラボレーションのアラート<br>- **アラート**のOffice 365管理 API からのセキュリティ情報とイベント管理 (SIEM) の統合。 詳細については、「 [セキュリティとコンプライアンスの警告スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#security-and-compliance-alerts-schema)」を参照してください。<br>- [Teams のドメインとアドレスのテナント許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-teams-domains-configure)<br>- [ユーザーが報告した Teams アイテム](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-teams)<br>- [隔離中の Teams メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#use-the-microsoft-defender-portal-to-manage-microsoft-teams-quarantined-messages) | - [リアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)^\*^<br>- [Priority アカウントを含むユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)<br>- [メール エンティティのページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)<br>- **検出**のためのOffice 365管理 API からの SIEM 統合。 詳細については、「[Office 365と脅威の調査と応答のスキーマのMicrosoft Defender](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#microsoft-defender-for-office-365-and-threat-investigation-and-response-schema)」を参照してください。<br>- [URL 追跡](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-domain)<br>- [Defender for Office 365 レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)<br>- [Teams メッセージ エンティティ パネル](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel) | - [Teams 向けゼロアワー自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams) |

^\*^Microsoft Defender ポータルに**Email & collaboration**&gt;**Real-time detections**が表示されているかどうかは、Defender for Office 365 Plan 1 と Plan 2 を手早く見分ける方法です。

[Image: Microsoft Defender ポータルの [Email & コラボレーション] セクションの [リアルタイム検出] の選択のスクリーンショット。]

#### Defender for Office 365 Plan 2 の機能

Defender for Office 365 プラン 2 では、*自動化*が追加されたプラン 1 の*調査*と*対応*機能が拡張されています。

**Defender for Office 365 プラン** 1 の上にある Defender for Office 365 プラン 2 で取得する追加機能については、次の表を参照してください。

| 防止/検出 | 調査 | 応答 |
| --- | --- | --- |
| - [攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)<br>- [優先アカウント保護](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection) | - [脅威エクスプローラー (Explorer)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) ではなく、リアルタイム検出。^\*^<br>- [脅威トラッカー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-trackers)<br>- [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)<br>- [Teams メッセージに対する高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageevents-table) | - [自動調査と応答 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about):<br>    - 脅威エクスプローラーからの AIR<br>    - 侵害を受けたユーザー向けの AIR<br>- **自動調査**のためのOffice 365管理 API からの SIEM 統合。 詳細については、「[Office 365 プラン 2 のMicrosoft Defenderの自動調査および応答イベント](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#automated-investigation-and-response-events-in-office-365)」を参照してください。<br>- 攻撃シミュレーション トレーニング**のOffice 365**管理 API からの SIEM 統合。 詳細については、「[Office 365 Plan 2 のMicrosoft Defenderでの攻撃 sim スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#attack-sim-schema)」を参照してください。<br>- **高度なハンティング**、**インシデント**、**ストリーミング**用のDefender XDR API からの SIEM 統合。 詳細については、「[Microsoft Defender XDR API の概要」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview)参照してください。<br>- [Teams チャットからユーザーを削除する](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel#remove-users-from-teams-chats-in-the-teams-message-entity-panel) |

^\*^Microsoft Defender ポータルに**Email &コラボレーション** **&gt;エクスプローラー**が存在することは、Defender for Office 365 プラン 2 とプラン 1 を簡単に区別する方法です。

[Image: Microsoft Defender ポータルの [Email & コラボレーション] セクションのエクスプローラー選択のスクリーンショット。]

### Defender for Office 365 プラン 1 とプラン 2 のチート シート

このクイック リファレンス セクションでは、すべてのクラウド メールボックスの組み込みセキュリティ機能に含まれていない Defender for Office 365 プラン 1 とプラン 2 のさまざまな機能をまとめたものです。

**Microsoft Teams 向け** Defender for Office 365 プラン 1 とプラン 2 の機能の違いを比較するには、[Microsoft Teams 向け Microsoft Defender for Office 365 のサポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)を参照してください。

| Microsoft Defender for Office 365 プラン 1 | Defender for Office 365 プラン 2 |
| --- | --- |
| 防止および検出機能: <br>- [偽装保護とフィッシングメールのしきい値を使用したフィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#exclusive-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)<br>- [安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) ([SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルを](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)含む)<br>- [リンク保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)<br>- [Teams のテナント許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-teams-domains-configure)<br>- [ユーザーが報告した Teams アイテム](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-teams)<br><br> 調査と対応の機能: <br>- [リアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)<br>- [Priority アカウントを含むユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)<br>- [メール エンティティのページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)<br>- [Teams メッセージ エンティティ パネル](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel)<br>- [Teams の ZAP](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams) | Defender for Office 365 Plan 1 に含まれるすべての機能  --- プラス ---  防止および検出機能: <br>- [攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)<br>- [優先アカウント保護](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)<br><br> 調査と対応の機能: <br>- [脅威のエクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)<br>- [脅威トラッカー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-trackers)<br>- [空気](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)<br>- [Microsoft Defender XDRで高度なハンティングを使用して脅威を積極的に探す](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)<br>- [Microsoft Defender XDR でインシデントを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)<br>- [Microsoft Defender XDRでアラートを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)<br>- [Teams メッセージに対する高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageevents-table)<br>- [Teams チャットからユーザーを削除する](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel#remove-users-from-teams-chats-in-the-teams-message-entity-panel) |

- 詳細については、「[Office 365 プランの Defender 全体での機能の可用性](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description#feature-availability)」を参照してください。
- [安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)は、Microsoft 365 A5またはMicrosoft Defender スイート ライセンスを持つユーザーが使用できます (Defender for Office 365 プランには含まれません)。
- 現在のサブスクリプションに Defender for Office 365 プラン 2 が含まれていない場合は、90 日間無料[Office 365 Defender を試](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)すことができます。 または、 [販売に問い合わせて試用を開始します](https://info.microsoft.com/ww-landing-M365SMB-web-contact.html)。
- Defender for Office 365プラン 2 を持つ組織は**、インシデント**やアラートを効率的に検出、レビュー、対応するためのMicrosoft Defender統合にアクセスできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-data-retention"} -->
## Microsoft Defender for Office 365 のデータ保持 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-data-retention
- Summary: 管理者は、Defender for Office 365機能がデータを保持する期間を学習できます。

既定では、異なる機能間のデータは最大 30 日間保持されます。 ただし、一部の機能では、ポリシーに基づいて保持期間を指定できます。 各機能の異なる保持期間については、次の表を参照してください。

注:

Microsoft Defender for Office 365には、**プラン 1 とプラン** **2 の 2** つの異なるサブスクリプションがあります。  に https://security.microsoft.com/threatexplorer がある場合、Plan 2 を利用しています。 それ以外の場合は、**プラン 1** の一部としてhttps://security.microsoft.com/realtimereportsで**リアルタイム検出**が行われます。

Defender for Office 365 のサブスクリプションによって、利用できるツールが異なります。学習を進める際は、ご利用のサブスクリプションの種類を確認してください。

### Microsoft Defender for Office 365 プラン 1

| 機能 | 保有期間 |
| --- | --- |
| アラート メタデータの詳細 (Defender for Office 365 アラート) | 90 日。 |
| エンティティ メタデータの詳細 (Email) | 30日。 |
| アクティビティ アラートの詳細 (監査ログ) | 7日。 |
| メール エンティティ ページ | 30日。 |
| 隔離 | 30 日 (構成可能、30 日が最大)。 |
| レポート | 集計データの場合は 90 日。  詳細については 30 日。 |
| 提出物 | 30日。 |
| リアルタイム検出 | 30日。 |

### Defender for Office 365 プラン 2

Defender for Office 365 Plan 1 の機能に加えて、次の機能:

| 機能 | 保有期間 |
| --- | --- |
| アクション センター | 180 日。  Office アクション センター 30 日間。 |
| 高度なハンティング | 30日。 |
| AIR (自動調査と対応) | 調査メタデータの 60 日間。  電子メール メタデータの場合は 30 日。 |
| 攻撃シミュレーション用トレーニング データ | 18 か月。 |
| Campaigns | 30日。 |
| インシデント | 30日。 |
| 修復 | 30 日間 |
| 脅威の分析 | 30日。 |
| 脅威エクスプローラー | 30日。 |
| 脅威トラッカー | 30日。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-deployment-guide"} -->
## Microsoft Defender for Office 365 の使用を開始する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide
- Summary: Office 365のMicrosoft Defenderの初期デプロイと構成を開始する方法について説明します。

Microsoft Defender for Office 365 (組み込みまたはアドオン サブスクリプションとして提供) を利用する新しい Microsoft 365 組織向けに、この記事では、組織の立ち上げ初期に実施する必要がある構成手順について説明します。

Microsoft 365 organizationには、作成した時点からの既定のレベルの保護 (または Defender for Office 365を追加) が含まれていますが、この記事の手順では、Defender for Office 365の完全な保護機能を引き出す実用的な計画を示します。 手順を完了したら、この記事を使用して、Microsoft 365 への投資を最大化していることを管理に示すこともできます。

ヒント

Microsoft Teamsの保護の構成については、次の記事を参照してください。

- [Microsoft TeamsのOffice 365サポートに関するMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)
- [Office 365のMicrosoft DefenderでMicrosoft Teams保護をすばやく構成する](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure)
- [Office 365のMicrosoft Defenderでの Teams 保護のセキュリティ操作ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-sec-ops-guide)

Defender for Office 365を構成する手順を次の図に示します。

[Image: Defender for Office 365を構成する手順を示す概念図。]

ヒント

この記事のコンパニオンとして、[Office 365セットアップ ガイドのMicrosoft Defender](https://setup.cloud.microsoft/defender/office-365-setup-guide)を参照して、ベスト プラクティスを確認し、電子メール、リンク、コラボレーションの脅威から保護します。 機能には、安全なリンク、安全な添付ファイルなどがあります。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、[Microsoft 365 管理センターの自動セットアップ ガイドOffice 365](https://admin.microsoft.com/Adminportal/Home?Q=ADG#/modernonboarding/office365advancedthreatprotectionadvisor) Microsoft Defenderにアクセスできます。

### 要件

[組み込みのセキュリティ機能は](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) 、クラウド メールボックスを含 *むすべての* Microsoft 365 サブスクリプションに含まれています。 Defender for Office 365には、より多くの保護機能が含まれています。 機能の詳細な比較については、「[Office 365の概要のMicrosoft Defender」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)参照してください。

#### ロールと権限

構成にはアクセス許可が必要です。 次の表に、この記事の手順を実行するために必要なアクセス許可の一覧を示します (1 つで十分です。それらすべては必要ありません)。

| 役割または役割グループ | 詳細情報 |
| --- | --- |
| Microsoft Entraのグローバル管理者^\*^ | [Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) |
| メールとコラボレーションのロール グループにおける組織管理 | [Office 365のMicrosoft Defenderの役割グループ](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions#role-groups-in-microsoft-defender-for-office-365-and-microsoft-purview) |
| Microsoft Entraのセキュリティ管理者 | [Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator) |
| Email & コラボレーション ロール グループのセキュリティ管理者 | [Microsoft Defender for Office 365 におけるメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions#role-groups-in-microsoft-defender-for-office-365-and-microsoft-purview) |
| Exchange Online 組織の管理 | [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo) |

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### 手順 1: Microsoft 365 ドメインの電子メール認証を構成する

**概要**: すべてのカスタム Microsoft 365 ドメイン (パークされたドメインとサブドメインを含む) に対して [SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、 [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、 [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) レコード (この順序で) を構成します。 必要に応じて、 [信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)を構成します。

**詳細**:

Email認証 (*電子メール検証*とも呼ばれます) は、電子メール メッセージが正当で変更されておらず、送信者の電子メール ドメインの想定されるソースから送信されていることを確認するための標準のグループです。 詳細については、「[認証のEmail](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。

Microsoft 365 の 1 つ以上の [カスタム ドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains) をメールに使用していることを前提としています (たとえば、contoso.com)。そのため、カスタムメール ドメインごとに特定の電子メール認証 DNS レコードを作成する必要があります。

Microsoft 365 のメールに使用するカスタム ドメインごとに、DNS レジストラーまたは DNS ホスティング サービスで次の電子メール認証 DNS レコードを作成します。

- **Sender Policy Framework (SPF)**: SPF TXT レコードは、ドメイン内の送信者からの有効なメール ソースを識別します。 手順については、「 [カスタム クラウド ドメインの有効なメール ソースを識別するための SPF の設定](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)」を参照してください。
- **DomainKeys Identified Mail (DKIM): DKIM** は送信メッセージに署名し、メッセージ転送を存続させるメッセージ ヘッダーに署名を格納します。 手順については、「 [DKIM を設定してクラウド ドメインからメールに署名する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)。
- **ドメイン ベースのメッセージ認証、レポート、および準拠 (DMARC): DMARC は、SPF と** DKIM のチェックに失敗したカスタム ドメインからのメッセージを宛先の電子メール サーバーが決定するのに役立ちます。 DMARC レコードには、DMARC ポリシー (`p=reject` または `p=quarantine`) と DMARC レポートの宛先 (集計レポートとフォレンジック レポート) を必ず含めます。 手順については、「 [DMARC を設定してクラウド送信者の差出人アドレス ドメインを検証する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)」を参照してください。
- **認証済み受信チェーン (ARC)**: Microsoft 以外のサービスが Microsoft 365 への配信前に *受信* メッセージを変更する場合は、サービスを *信頼できる ARC シーラー* として識別できます (サービスでサポートされている場合)。 信頼された ARC シーラーは、変更されていないメール情報を保持するため、変更されたメッセージは Microsoft 365 の電子メール認証チェックに自動的に失敗しません。 手順については、「 [信頼できる ARC シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)」を参照してください。

メールに \*.onmicrosoft.com ドメイン（Microsoft Online Email Routing Address または MOERA ドメインとも呼ばれます）を使用している場合は、実行する必要がある作業はほとんどありません。

- **SPF**: SPF レコードは既に \*.onmicrosoft.com ドメイン用に構成されています。
- **DKIM**: DKIM 署名は、\*.onmicrosoft.com ドメインを使用して送信メール用に既に構成されていますが、 [手動でカスタマイズ](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure#use-the-defender-portal-to-customize-dkim-signing-of-outbound-messages-using-the-onmicrosoftcom-domain)することもできます。
- **DMARC**: ここで説明するように、\*.onmicrosoft.com ドメインの DMARC レコードを手動で設定する必要 [があります](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure#use-the-microsoft-365-admin-center-to-add-dmarc-txt-records-for-onmicrosoftcom-domains-in-microsoft-365)。

### 手順 2: 脅威ポリシーを構成する

**概要**: すべての受信者に対してStandardまたは厳格な[事前設定されたセキュリティ ポリシーを](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)有効にして使用します。 または、ビジネス ニーズに応じて、代わりにカスタム脅威ポリシーを作成して使用しますが、[構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して定期的にチェックします。

**詳細**:

ご想像のとおり、Microsoft 365 では、メールとコラボレーションのセキュリティに関する多くの脅威ポリシーを利用できます。 ポリシーには、次の 3 つの基本的な種類があります。

- **既定の脅威ポリシー**: これらのポリシーは、organizationが作成された時点から存在します。 organization内のすべての受信者に適用されます。ポリシーをオフにすることも、ポリシーを適用するユーザーを変更することもできません。 ただし、カスタム脅威ポリシーと同様に、ポリシーのセキュリティ設定を変更できます。 既定の脅威ポリシーの設定については、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の表を参照してください。
- **事前設定されたセキュリティ ポリシー**: 事前設定されたセキュリティ ポリシーは、実際には、特定のレベルの保護に合わせて調整された設定を使用して、Defender for Office 365で使用可能な*脅威ポリシーの大部分*を含む*プロファイル*です。 事前設定されたセキュリティ ポリシーは次のとおりです。

    - 厳密な事前設定されたセキュリティ ポリシー。
    - 標準のプリセット セキュリティ ポリシー。
    - 保護機能を内蔵。

    Standardと厳密な事前設定されたセキュリティ ポリシーは、オンになるまで既定でオフになります。 Standard および Strict のプリセット セキュリティ ポリシーでは、すべてのクラウド メールボックスに対する組み込みのセキュリティ機能と、Defender for Office 365 の保護機能について、受信者の条件と例外 (ユーザー、グループ メンバー、ドメイン、またはすべての受信者) を指定します。

    Defender for Office 365の組み込み保護は、すべての受信者に基本的な安全な添付ファイルと安全なリンク保護を提供するために既定でオンになっています。 受信者の例外を指定して、保護を受けないユーザーを特定できます。

    Defender for Office 365 組織のStandardおよび厳密な事前設定されたセキュリティ ポリシーでは、ユーザーとドメインの偽装保護に関するエントリとオプションの例外を構成する必要があります。 その他の設定はすべて、推奨される標準値と厳密な値にロックされています (その多くは同じです)。 Standardと厳密な値は、「[クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の表で確認でき、Standardと Strict の違い[については、こちらを参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#policy-settings-in-preset-security-policies)。

    新しい保護機能が Defender for Office 365に追加され、セキュリティ環境が変化すると、事前設定されたセキュリティ ポリシーの設定が推奨設定に自動的に更新されます。
- **カスタム脅威ポリシー**: 利用可能なほとんどのポリシーでは、任意の数のカスタム脅威ポリシーを作成できます。 受信者の条件と例外 (ユーザー、グループ メンバー、またはドメイン) を使用してユーザーにポリシーを適用し、設定をカスタマイズできます。

前の情報と関連する脅威ポリシーを次の表にまとめます。

| - | 既定の脅威ポリシー | 事前設定されたセキュリティ ポリシー | カスタム脅威ポリシー |
| --- | --- | --- | --- |
| **すべてのクラウド メールボックスの組み込みのセキュリティ機能の脅威ポリシー**: |  |  |  |
| [マルウェア対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure) | ✔ | ✔ | ✔ |
| [スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) | ✔ | ✔ | ✔ |
| [フィッシング対策 (なりすまし保護)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) | ✔ | ✔ | ✔ |
| [送信スパム](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure) | ✔ |  | ✔ |
| [接続フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure) | ✔¹ |  |  |
| **Defender for Office 365の脅威ポリシー**: |  |  |  |
| [フィッシング対策 (スプーフィング保護)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) に加えて、次の手順を実行します。 <br>- [偽装保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)<br>- [フィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365) | ✔² | ✔² | ✔ |
| [リンク保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure) | ³ | ✔ | ✔ |
| [添付ファイル保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure) | ³ | ✔ | ✔ |
| **一般的な動作** |  |  |  |
| 既定で保護がオンになっていますか? | ✔ | ⁴ |  |
| 保護の条件/例外を構成しますか? |  | ✔⁵ | ✔ |
| セキュリティ設定をカスタマイズしますか? | ✔ | ⁶ | ✔ |
| 保護設定が自動的に更新されますか? |  | ✔ |  |

¹ IP 許可リストまたは IP ブロック リストには既定のエントリがないため、設定をカスタマイズしない限り、既定の接続フィルター ポリシーは実質的に何も行いません。

² 構成するまで、Defender for Office 365では、ユーザー偽装またはドメイン偽装保護に関するエントリや省略可能な例外はありません。

² Defender for Office 365には既定の安全な添付ファイルまたは安全なリンク ポリシーはありませんが、組み込みの保護プリセット セキュリティ ポリシーは、常にオンになっている基本的な安全な添付ファイルと安全なリンク保護を提供します。

⁴ 組み込みの保護プリセット セキュリティ ポリシー (Defender for Office 365 の安全な添付ファイルと安全なリンク保護) は、既定でオンになっている唯一の事前設定されたセキュリティ ポリシーです。

⁵ Standardと厳密な事前設定されたセキュリティ ポリシーの場合は、Defender for Office 365のすべてのクラウド メールボックスと保護に対して、組み込みのセキュリティ機能に対して個別の受信者条件とオプションの例外を構成できます。 Defender for Office 365の組み込み保護では、保護からの受信者の例外のみを構成できます。

⁶ 既定のセキュリティ ポリシーのカスタマイズ可能なセキュリティ設定は、Standardのユーザー偽装保護とドメイン偽装保護のエントリとオプションの例外と、Defender for Office 365の厳密な事前設定されたセキュリティ ポリシーのみです。

#### 脅威ポリシーの優先順位

脅威ポリシーの適用方法は、ユーザーのセキュリティ設定を構成する方法を決定する際に重要な考慮事項です。 覚えておくべき重要なポイントは次のとおりです。

- 保護機能には、構成できない [処理順序](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)があります。 たとえば、受信メッセージは常に、スパムの前にマルウェアに対して評価されます。
- 特定の機能 (スパム対策、マルウェア対策、フィッシング対策など) の脅威ポリシーは、特定の優先順位で適用されます (後で優先順位の順に詳しく説明します)。
- ユーザーが特定の機能の複数のポリシーに意図的または意図せずに含まれている場合、その機能に適用される最初の脅威ポリシー (優先順位に基づいて) によって、アイテムの動作 (メッセージ、ファイル、URL など) が決まります。
- ユーザーの特定の項目に最初の脅威ポリシーが適用されると、その機能のポリシー処理は停止します。 その機能の脅威ポリシーは、そのユーザーとその特定の項目に対して評価されません。

優先順位については、「 [事前設定されたセキュリティ ポリシーやその他のポリシーの優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)」で詳しく説明しますが、簡単に要約します。

1. 事前設定されたセキュリティ ポリシーの脅威ポリシー:
    1. 厳密な事前設定されたセキュリティ ポリシー。
    2. 標準のプリセット セキュリティ ポリシー。
2. 特定の機能 (マルウェア対策ポリシーなど) のカスタム脅威ポリシー。 各カスタム ポリシーには、同じ機能の他の脅威ポリシーに関連してポリシーを適用する順序を決定する優先順位の値があります。
    1. 優先度の値が 0 のカスタム脅威ポリシー。
    2. 優先度値 1 のカスタム脅威ポリシー。
    3. などなど。
3. 特定の機能 (マルウェア対策など) の既定の脅威ポリシー、または Defender for Office 365 (安全なリンクと安全な添付ファイル) の組み込みの保護プリセット セキュリティ ポリシー。

前の表を参照して、特定の脅威ポリシーが優先順位でどのように表されるかを確認します。 たとえば、マルウェア対策ポリシーは各レベルに存在します。 送信スパム ポリシーは、カスタム ポリシーと既定のポリシー レベルで使用できます。 接続フィルター ポリシーは、既定のポリシー レベルでのみ使用できます。

混乱や意図しないポリシーの適用を回避するには、次のガイドラインを使用します。

- 各レベルで明確なグループまたは受信者のリストを使用します。 たとえば、Standardと厳密な事前設定されたセキュリティ ポリシーに対して、さまざまなグループまたは受信者のリストを使用します。
- 必要に応じて、各レベルで例外を構成します。 たとえば、カスタム脅威ポリシーを必要とする受信者を、Standardと厳密な事前設定されたセキュリティ ポリシーの例外として構成します。
- 上位レベルで識別されていない残りの受信者は、既定の脅威ポリシーまたは Defender for Office 365の組み込み保護 (安全なリンクと安全な添付ファイル) を取得します。

この情報を使用して、organizationで脅威ポリシーを実装する最善の方法を決定できます。

#### 脅威ポリシー戦略を決定する

さまざまな種類の脅威ポリシーとその適用方法について理解したら、organizationでユーザーを保護する方法を決定できます。 お客様の決定は、必然的に次の範囲のどこかに収まります。

- Standard事前設定されたセキュリティ ポリシーのみを使用します。
- Standardと厳密な事前設定されたセキュリティ ポリシーを使用します。
- 事前設定されたセキュリティ ポリシーとカスタム脅威ポリシーを使用します。
- カスタム脅威ポリシーのみを使用します。

覚えておいてください。既定の脅威ポリシー (および Defender for Office 365 の組み込みの保護プリセット セキュリティ ポリシー) は、組織内のすべての受信者 (Standard または Strict のプリセット セキュリティ ポリシーやカスタム脅威ポリシーで定義されていないすべての受信者) を自動的に保護します。 そのため、何も行わない場合でも、「[クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の説明に従って、organizationのすべての受信者が既定の保護を受けます。

また、最初の決定に永遠にロックされていないことを認識することも重要です。 [推奨される設定テーブル](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)の情報と[、Standardと Strict の比較テーブル](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#policy-settings-in-preset-security-policies)を使用すると、情報に基づいた意思決定を行うことができます。 しかし、ニーズ、結果、状況が変化した場合、後で別の戦略に切り替えるのは難しいわけではありません。

**それ以外の場合を示す説得力のあるビジネスニーズがなければ、organization内のすべてのユーザーに対してStandardの事前設定されたセキュリティ ポリシーから開始することをお勧めします**。 事前設定されたセキュリティ ポリシーは、Microsoft 365 データセンターでの長年の観察に基づいて設定が構成されており、大多数の組織にとって適切な選択である必要があります。 また、ポリシーは、セキュリティ環境の脅威に合わせて自動的に更新されます。

事前設定されたセキュリティ ポリシーでは、[**すべての受信者**] オプションを選択すると、organization内のすべての受信者に保護を簡単に適用できます。

一部のユーザーを Strict プリセット セキュリティ ポリシーに含め、残りのユーザーを Standard プリセット セキュリティ ポリシーに含める場合は、この記事で前述した優先順位を次の方法で考慮してください。

- 各事前設定されたセキュリティ ポリシーで、明確なグループまたは受信者のリストを使用します。

    または
- 「厳格」なプリセット セキュリティ ポリシーにおいて、「標準」プリセット セキュリティ ポリシーの設定を適用すべき受信者を例外として構成します。

次の保護機能の構成は、事前設定されたセキュリティ ポリシーの影響を受けません (事前設定されたセキュリティ ポリシーを使用して、これらの保護設定を個別に構成することもできます)。

- [送信スパム ポリシー (カスタムと既定)](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)
- [既定の接続フィルター ポリシー (IP 許可リストと IP ブロック リスト)](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)
- [SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルをグローバルに有効にする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)
- [安全なドキュメントをグローバルに有効にして構成](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)する (Defender for Office 365に含まれていないライセンス (Microsoft 365 A5やMicrosoft Defender スイートなど) でのみ使用可能で意味があります)

事前設定されたセキュリティ ポリシーを有効にして構成するには、「 [セキュリティ ポリシーの事前設定](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

事前設定されたセキュリティ ポリシーの代わりに、または事前設定されたセキュリティ ポリシーに加えてカスタム脅威ポリシーを使用する決定は、最終的には次のビジネス要件に従います。

- ユーザーは、事前設定されたセキュリティ ポリシーの変更できない設定とは *異なる* セキュリティ設定 (迷惑メールと検疫、またはその逆、安全に関するヒントなし、カスタム受信者への通知など) が必要です。
- ユーザーには、事前設定されたセキュリティ ポリシーで *構成されていない* 設定が必要です (たとえば、特定の国からのメールやスパム対策ポリシーの特定の言語でのメールのブロックなど)。
- ユーザーには、事前設定されたセキュリティ ポリシーの変更できない設定とは異なる *検疫エクスペリエンス* が必要です。 [検疫ポリシーでは、](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#appendix) メッセージが検疫された理由と、検疫されたメッセージについて受信者に通知されるかどうかに基づいて、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 既定のエンド ユーザー検疫エクスペリエンスについては、[この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表にまとめ、Standardおよび Strict プリセット セキュリティ ポリシーで使用される検疫ポリシーについては、[この記事](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)の表を参照してください。

[クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)の情報を使用して、カスタム脅威ポリシーまたは既定の脅威ポリシーで使用可能な設定と、Standardおよび厳密な事前設定されたセキュリティ ポリシーで構成されているものを比較します。

特定の機能 (マルウェア対策ポリシーなど) に関する複数のカスタム脅威ポリシーの設計ガイドラインには、次のようなものがあります。

- カスタム脅威ポリシーのユーザーは、優先順位が高いため、Standardまたは厳密な事前設定されたセキュリティ ポリシーに含めることはできません。
- 優先度の高いポリシーに割り当てるユーザー数を減らし、優先度の低いポリシーに割り当てるユーザーを増やします。
- 優先度の高いポリシーを構成して、優先順位の低いポリシー (既定のポリシーを含む) よりも厳密または特殊化された設定を設定します。

カスタム脅威ポリシーを使用する場合は、[構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して、ポリシーの設定を、Standardおよび厳密に事前設定されたセキュリティ ポリシーの推奨設定と定期的に比較します。

### 手順 3: 管理者にアクセス許可を割り当てる

**概要**: Microsoft Entraの[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)ロールを他の管理者、スペシャリスト、ヘルプ デスク担当者に割り当てて、Defender for Office 365でセキュリティ タスクを実行できるようにします。

**詳細**:

Microsoft 365 への登録に使用した初期アカウントを既に使用して、この展開ガイドのすべての作業を行っている可能性があります。 このアカウントは、Microsoft 365 のあらゆる場所 (具体的には、Microsoft Entraの[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)ロールのメンバー) の管理者であり、ほとんど何でもできます。 必要なアクセス許可については、この記事の「 ロールとアクセス許可」で説明しました。

ただし、この手順の目的は、今後の Defender for Office 365機能の管理に役立つ他の管理者を構成することです。 あなたが望まないのは、それを必要としないグローバル管理者の権限を持つ多くの人々です。 たとえば、アカウントを削除または作成したり、他のユーザーをグローバル管理者にする必要はありますか? *最小限の特権* (ジョブを実行するために必要なアクセス許可のみを割り当て、それ以上何も割り当てない) という概念に従うことをお勧めします。

タスク Defender for Office 365のアクセス許可を割り当てる場合は、次のオプションを使用できます。

- [Microsoft Entraアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): これらのアクセス許可は、Microsoft 365 のすべてのワークロード (Exchange Online、SharePoint、Microsoft Teamsなど) に適用されます。
- [Exchange Onlineアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo): Defender for Office 365のほとんどのタスクは、Exchange Onlineアクセス許可を使用して使用できます。 Exchange Onlineでのみアクセス許可を割り当てると、他の Microsoft 365 ワークロードでの管理アクセスが禁止されます。
- [Microsoft Defender ポータルでの Email & collaboration のアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions): Defender for Office 365 の一部のセキュリティ機能の管理は、Email & collaboration のアクセス許可で利用できます。 例:
    - [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)
    - [管理者用の隔離管理](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)と[隔離ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)
    - [ユーザーが報告したメッセージの送信とレビューを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin-review-user-reported-messages)
    - [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)

**わかりやすくするために、Office 365の Defender で設定を構成する必要がある他のユーザーには、Microsoft Entraで[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)ロールを使用することをお勧めします。**

手順については、「[Microsoft Entra ロールをユーザーに割り当てる](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)」および「[Microsoft Entra グローバル ロールを使用してMicrosoft Defender XDRへのアクセスを管理](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)する」を参照してください。

### 手順 4: 優先度の高いアカウントとユーザー タグ

**概要**: レポートや調査の識別を容易にし、Defender for Office 365で[優先アカウント保護](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)を受けるために、organizationの適切なユーザーを[優先順位アカウント](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)として識別してタグ付けします。 Defender for Office 365 Plan 2 でカスタム [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)を作成して適用することを検討してください。

**詳細**:

Defender for Office 365では、優先度アカウントを使用すると、最大 250 人の高価値ユーザーにタグを付け、レポートや調査を簡単に識別できます。 これらの優先アカウントには、通常の従業員にはメリットのない追加のヒューリスティックも含まれます。 詳細については、「[優先順位アカウントの管理と監視」および](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)「[Office 365のMicrosoft Defenderでの優先度アカウント保護の構成と確認」を](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)参照してください。

Defender for Office 365 プラン 2 では、カスタム *ユーザー タグ*を作成して適用して、レポートや調査で特定のユーザー グループを簡単に識別することもできます。 詳細については、「[Microsoft Defender for Office 365 のユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

**優先度アカウントとしてタグ付けする適切なユーザーを特定し、カスタム ユーザー タグを作成して適用する必要があるかどうかを判断します。**

### 手順 5: ユーザーが報告したメッセージ設定を確認して構成する

**概要**: Outlook または[サポートされている Microsoft 以外のツール](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)[の組み込みレポート ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#message-submission-format-for-non-microsoft-reporting-tools)を使用して、ユーザーが Outlook で誤検知と偽陰性を報告できるようにし、報告されたメッセージを Defender ポータルの [**申請**] ページの [**ユーザー報告**] タブで管理者が使用できるようにします。 報告されたメッセージの送信先が、指定した報告用メールボックス、Microsoft、またはその両方になるように、組織を構成します。

**詳細**:

Defender for Office 365の保護設定を監視および調整するには、ユーザーが不適切 (誤検知) または許可されている不適切なメッセージ (偽陰性) としてマークされた適切なメッセージを報告する機能が重要です。

ユーザー メッセージ レポートの重要な部分は次のとおりです。

- **ユーザーがメッセージを報告する方法:** クライアントが次のいずれかの方法を使用していることを確認して、報告されたメッセージが、の Defender ポータルの [**申請**] ページの [https://security.microsoft.com/reportsubmission?viewid=user] タブに表示されるようにします。
- Outlook on the web (旧称 Outlook Web App または OWA) の組み込み**レポート** ボタン。
- [サポートされているメッセージ送信形式](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#message-submission-format-for-non-microsoft-reporting-tools)を使用する Microsoft 以外のレポート ツール。

    ヒント

    [Defender for Office 365 Plan 2 の攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)では、Microsoft 以外のツールによって報告されたシミュレーション メッセージは、攻撃シミュレーション レポートにはキャプチャされません。
- **ユーザーが報告したメッセージの移動先**: 次のオプションがあります。

    - 指定された報告用メールボックスと Microsoft へ (この値は既定です)。
    - 指定された報告用メールボックスにのみ。
    - Microsoft のみに。

    ユーザーが報告したメッセージを収集するために使用される既定のメールボックスは、グローバル管理者のメールボックス (organizationの初期アカウント) です。 ユーザーから報告されたメッセージの送信先を組織内の報告用メールボックスにする場合は、使用する専用メールボックスを[作成](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/create-user-mailboxes)し、[構成](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#configuration-requirements-for-the-reporting-mailbox)する必要があります。

    ユーザーが報告したメッセージを分析のために Microsoft に送信するか (指定されたレポート メールボックスへの配信と共に) 行うかは、ユーザーの責任です。

    ユーザーが報告したメッセージを指定されたレポート メールボックスにのみ送信する場合、管理者は手動で[ユーザー報告メッセージを Microsoft に送信し](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#submit-user-reported-messages-to-microsoft-for-analysis)、の Defender ポータルの **[申請**] ページの [https://security.microsoft.com/reportsubmission?viewid=user] タブから分析する必要があります。

    ユーザーから報告されたメッセージを Microsoft に送信することは、フィルターが学習および改善できるようにするために重要です。

ユーザーが報告したメッセージ設定の詳細については、「 [ユーザーが報告した設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。

### 手順 6: エントリをブロックして許可する

**概要**: Defender for Office 365 でメッセージ、ファイル、URL をブロックおよび許可する手順について理解します。

**詳細**:

Defender ポータルの次の場所でメッセージの送信者、ファイル、URL をブロックおよび (一時的に) 許可する方法について理解する必要があります。

- [テナントの許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)はhttps://security.microsoft.com/tenantAllowBlockListにあります。
- のhttps://security.microsoft.com/reportsubmissionページ。
- にあるhttps://security.microsoft.com/spoofintelligenceページ。

一般に、不要な許可エントリを追加すると、本来ならシステムによってフィルターされるはずの悪意のあるメールに組織がさらされる可能性があるため、許可エントリを作成するよりもブロック エントリを作成する方が簡単です。

- **ブロック**:

    - [テナントの許可/ブロックリスト] の対応するタブで、 **ドメインとメール アドレス**、 **ファイル**、 **URL の** ブロック エントリを作成し、[申請] ページから分析のためにアイテムを Microsoft に **送信** できます。 Microsoft にアイテムを送信すると、対応するブロック エントリもテナント許可/ブロック リストに作成されます。

        ヒント

        また、organizationのユーザーは、テナント許可/ブロック リストのブロック エントリで指定されているドメインまたは電子メール アドレスに電子メールを*送信*することもできません。
    - [スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)によってブロックされたメッセージは、[**スプーフィング インテリジェンス**] ページに表示されます。 許可エントリをブロック エントリに変更すると、送信者はテナント許可/ブロック リストの [ **なりすまし送信者** ] タブの手動ブロック エントリになります。 [ **なりすまし** 送信者] タブで、まだ見つからないなりすまし送信者のブロック エントリを事前に作成することもできます。
- **許可**:

    - [テナントの許可/ブロックリスト] の対応するタブで **、ドメインと電子メール アドレス** と **URL** の許可エントリを作成して、次の判定をオーバーライドできます。

        - バルク
        - スパム
        - 高確度スパム
        - フィッシング (高精度フィッシングではない)
    - 次の項目のテナント許可/ブロックリストに許可エントリを直接作成することはできません。

        - **ドメインとメール アドレス**または **URL に**対するマルウェアまたは高信頼フィッシング判定。
        - **ファイル**に対する任意の判定。

        代わりに、[ **申請] ページを** 使用して、アイテムを Microsoft に報告します。 **[このメッセージがクリーンであることを確認しました**] を選択した後、[**このメッセージを許可する**]、[**この URL を許可する**]、または [テナントの許可/ブロック] の一覧で対応する一時的な許可エントリを作成することを**このファイルに許可**するを選択できます。
    - [スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)によって許可されるメッセージは、[**スプーフィング インテリジェンス**] ページに表示されます。 ブロックエントリを許可エントリに変更すると、送信者はテナント許可/ブロックリストの [ **スプーフィングされた送信者** ] タブの手動許可エントリになります。 [ **なりすまし** 送信者] タブで、まだ見つからないなりすまし送信者の許可エントリを事前に作成することもできます。

詳細については、次の記事を参照してください。

- [テナント許可/禁止リストを使用して URL を許可または禁止する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure)
- [テナント許可/禁止リストを使用してファイルを許可またはブロックする](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-files-configure)
- [テナント許可/禁止リストを使用して URL を許可またはブロックする](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure)
- [\[申請\] ページを使用して、疑わしいスパム、フィッシング、URL、正当なメールの受信がブロックされ、電子メールの添付ファイルを Microsoft に送信します](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)
- [スプーフィング インテリジェンスの判定をオーバーライドする](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence#override-the-spoof-intelligence-verdict)

### 手順 7: 攻撃シミュレーション トレーニングを使用してフィッシング シミュレーションを起動する

Defender for Office 365 Plan 2 では、攻撃シミュレーション トレーニングを使用すると、シミュレートされたフィッシング メッセージをユーザーに送信し、応答方法に基づいてトレーニングを割り当てることができます。 次のオプションを利用できます。

- 組み込みペイロードまたはカスタム ペイロードを使用した[個々のシミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)。
- 複数のペイロードと自動スケジューリングを使用して、実際のフィッシング攻撃から得られた[シミュレーションの自動化](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations)。
- [キャンペーンを](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-training-campaigns) 開始する必要がなく、ユーザーがリンクをクリックしたり、シミュレートされたフィッシング メッセージの添付ファイルをダウンロードするのを待ってからトレーニングが割り当てられるトレーニング専用キャンペーンです。

詳細については、「攻撃シミュレーション トレーニングの[使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)」を参照してください。

### 手順 8: 調査して対応する

最初のセットアップが完了したら、[Office 365セキュリティ運用ガイドのMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-guide)の情報を使用して、organizationの脅威を監視および調査します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-email-entity-page"} -->
## Defender for Office 365 の [Email エンティティ] ページ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page
- Summary: 管理者は、Office 365のMicrosoft DefenderのEmail エンティティ ページについて学習できます。 このページには、電子メール メッセージに関する多くの詳細が表示されます。 たとえば、メール ヘッダー、脅威検出の詳細、最新の配信場所と元の配信場所、配信アクション、ID (ネットワーク メッセージ ID、関連するアラート ID など) などです。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

サブスクリプションに[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)が含まれているか、アドオンとして購入している Microsoft 365 組織では、*メール エンティティ ページ*を利用できます。 Microsoft Defender ポータルの [Email エンティティ] ページには、電子メール メッセージと関連エンティティに関する非常に詳細な情報が含まれています。

この記事では、Email エンティティ ページの情報とアクションについて説明します。

### Email エンティティ ページのアクセス許可とライセンス

Email エンティティ ページを使用するには、アクセス許可を割り当てる必要があります。 アクセス許可とライセンスは、Threat エクスプローラー (エクスプローラー) とリアルタイム検出と同じです。 詳細については、「[Threat エクスプローラー とリアルタイム検出のアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#permissions-and-licensing-for-threat-explorer-and-real-time-detections)」を参照してください。

### Email エンティティ ページの場所

Defender ポータルの最上位レベルから**Email エンティティ** ページへの直接リンクはありません。 代わりに、**電子メール エンティティを開く**アクションは、多くの Defender for Office 365機能の電子メールの詳細ポップアップの上部で使用できます。 この電子メールの詳細ポップアップは*、Email概要パネル*と呼ばれ、Email エンティティ ページの情報の要約されたサブセットが含まれています。 電子メールの概要パネルは、Office 365機能の Defender 全体で同じです。 詳細については、この記事の後半の「Email概要パネル」セクションを参照してください。

**[電子メール エンティティの開く**] アクションが表示された [Emailの概要] パネルは、次の場所にあります。

- の https://security.microsoft.com/v2/advanced-hunting ページで: メール関連のクエリの **結果** タブで、テーブル内のエントリの **NetworkMessageId** の値をクリックします。
- \* の https://security.microsoft.com/alerts ページから: **検出ソース** の値が **MDO**、または **製品名** の値が **Microsoft Defender for Office 365** であるアラートについては、**アラート名** の値をクリックしてエントリを選択します。 開いたアラートの詳細ページで、[ **メッセージの一覧** ] セクションからメッセージを選択します。
- の https://security.microsoft.com/reports/TPSEmailPhishReportATP レポートから:

    - **メール別データ表示 &gt; フィッシング**を選択し、利用可能な**グラフの内訳**の選択肢からいずれかを選択してください。 グラフの下の詳細テーブルで、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、エントリを選択します。
    - **メール別データ表示 &gt; マルウェア**を選択し、利用可能な**グラフの内訳**の選択肢からいずれかを選択してください。 グラフの下の詳細テーブルで、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、エントリを選択します。
    - [**Email &gt; スパム別にデータを表示**] と、使用可能な **[グラフの内訳]** オプションのいずれかを選択します。 グラフの下の詳細テーブルで、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、エントリを選択します。
- にある https://security.microsoft.com/threatexplorerv3 ページ (脅威エクスプローラー)、または  にある https://security.microsoft.com/realtimereportsv3 ページから。 以下のいずれかの方法を実行します。

    - [脅威のエクスプローラー] で、[**すべてのメール**] ビューが選択されていることを確認&gt;、詳細領域の **[Email**] タブ (ビュー) が選択されていることを確認&gt;、エントリの **[件名**] の値をクリックします。
    - [脅威のエクスプローラー] または [リアルタイム検出] で、[**マルウェア**] ビューを選択&gt;、詳細領域**の [Email**] タブ (ビュー) が選択されていることを確認&gt;、エントリの **[件名**] の値をクリックします。
    - [脅威エクスプローラーまたはリアルタイム検出] で、[**フィッシング**] ビューを選択&gt;、詳細領域**の [Email**] タブ (ビュー) が選択されていることを確認&gt;、エントリの **[件名**] の値をクリックします。
- にある https://security.microsoft.com/incidents ページで、**製品名** の値が **Microsoft Defender for Office 365** のインシデントについては、**インシデント名** の値をクリックしてインシデントを選択します。 開いたインシデントの詳細ページで、[ **証拠と応答** ] タブ (ビュー) を選択します。 [**すべての証拠**] タブと [**エンティティの種類**] の値**Email**または [**電子メール**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックしてエントリを選択します。
- のhttps://security.microsoft.com/quarantineページから: **メール**タブが選択されていることを確認し、&gt;チェック ボックス以外の行内の任意の場所をクリックしてエントリを選択します。
- の https://security.microsoft.com/reportsubmission ページから:

    - [**電子メール**] タブを選択&gt;、[チェック] ボックス以外の行内の任意の場所をクリックしてエントリを選択します。
    - [**ユーザーの報告**] タブを選択&gt;、[チェック] ボックス以外の行内の任意の場所をクリックしてエントリを選択します。

### Email エンティティ ページの内容

[Image: 使用可能な詳細ウィンドウとタブを示すEmail エンティティ ページのスクリーンショット。]

ページの左側の詳細ウィンドウには、メッセージに関する詳細を含む折りたたみ可能なセクションが含まれています。 これらのセクションは、ページ上にある限り一定のままです。 使用可能なセクションは次のとおりです。

- **[タグ** ] セクション。 送信者または受信者に割り当てられているユーザー タグ (Priority アカウントを含む) を表示します。 ユーザー タグの詳細については、「[Office 365のMicrosoft Defenderのユーザー タグ」を](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)参照してください。
- **検出の詳細** セクション:

    - **元の脅威**
    - **元の配送場所**:

        - **削除済みアイテム フォルダー**
        - **削除**
        - **配信に失敗しました**
        - **受信トレイ フォルダー**
        - **[迷惑メール] フォルダー**
        - **外部**
        - **Quarantine**
        - **不明**
    - **最新の脅威**
    - **最新の配信場所**: メッセージに対するシステム アクション ( [ZAP](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) など) またはメッセージに対する管理者アクション (削除 [済みアイテムへの移動](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)など) の後のメッセージの場所。 メッセージに対するユーザー アクション (メッセージの削除やアーカイブなど) は表示されないため、この値はメッセージの *現在の場所* を保証しません。

        ヒント

        **元の配信場所**/**Latest 配信場所**または**配信アクション**の値が不明であるシナリオ**があります**。 例:

        - メッセージは配信されました (**配信アクション** は **配信済み**) が、受信トレイ ルールによって、メッセージは受信トレイ フォルダーまたは迷惑メール フォルダー以外の既定のフォルダー (たとえば、下書きフォルダーやアーカイブ フォルダー) に移動されました。
        - ZAP は配信後にメッセージを移動しようとしましたが、メッセージが見つかりませんでした (たとえば、ユーザーがメッセージを移動または削除した場合)。
    - **検出テクノロジ**:

        - **高度なフィルター**: 機械学習に基づくフィッシングシグナル。
        - **キャンペーン**: [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)の一部として識別されるメッセージ。
        - **ファイルの爆発**: [安全な添付ファイルは、](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) 爆発分析中に悪意のある添付ファイルを検出しました。
        - **ファイルデトネーションの評判**: 他の Microsoft 365 組織において、[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)の検知機能で以前に検出された添付ファイル。
        - **ファイルの評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別されたファイルが含まれています。
        - **指紋照合**: メッセージは、以前に検出された悪意のあるメッセージによく似ています。
        - **一般的なフィルター**: アナリスト ルールに基づくフィッシングシグナル。
        - **偽装ブランド**: 既知のブランドの送信者のなりすまし。
        - **偽装ドメイン**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)で保護のために所有または指定した送信者ドメインの偽装。
        - **偽装ユーザー**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365) で指定した、またはメールボックス インテリジェンスを通じて学習した保護された送信者の偽装。
        - **LLM コンテンツ分析**: 有害なメールを検出するための Microsoft の専用の大規模言語モデルによる分析。
        - **メールの爆弾**: 通常、多数の正当なニュースレターやサービスに受信者をサブスクライブする分散型サービス拒否 (DDoS) 攻撃。 結果として得られる数分以内の受信メールの量は、受信者のメールボックスと電子メールのセキュリティ システムを圧倒し、マルウェア、ランサムウェア、またはデータ流出の前兆として機能します。
        - **メールボックス インテリジェンス偽装**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)でのメールボックス インテリジェンスからの偽装検出。
        - **混合分析の検出**: 複数のフィルターがメッセージの判定に貢献しました。
        - **DMARC のスプーフィング**: メッセージが [DMARC 認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)に失敗しました。
        - **外部ドメインのなりすまし**: 組織外のドメインを使用した送信者メール アドレスのなりすまし。
        - **組織内なりすまし**: 組織内のドメインを使用した送信者メール アドレスのスプーフィング。
        - **URL の爆発**: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about) は、爆発分析中にメッセージ内の悪意のある URL を検出しました。
        - **URL デトネーションの評判**: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)が以前に検出した URL は、他の Microsoft 365 組織でのデトネーションを引き起こしました。
        - **URL の悪意のある評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別された URL が含まれています。
    - **配信アクション**:

        - **配信済み**
        - **廃棄済み**
        - **ブロック済み**
    - **プライマリ オーバーライド: ソース**

        - **プライマリ オーバーライド**の値:
            - **組織のポリシーで許可されています**
            - **ユーザー ポリシーで許可される**
            - **組織のポリシーによりブロックされています**
            - **ユーザー ポリシーによってブロックされる**
            - **なし**
        - **プライマリ オーバーライド ソース**の値:
            - **サード パーティ製フィルター**
            - **管理者が開始したタイムトラベル** (ZAP)
            - **ファイルの種類別マルウェア対策ポリシー ブロック**
            - **スパム対策ポリシー設定**
            - **接続ポリシー**
            - **Exchange トランスポート ルール**
            - **排他モード (ユーザーオーバーライド)**
            - **オンプレミス組織のため、フィルター処理はスキップされました**
            - **ポリシーからの IP リージョン フィルター**
            - **ポリシーからの言語フィルター**
            - **フィッシング シミュレーション**
            - **隔離の解除**
            - **SecOps メールボックス**
            - **送信者アドレス一覧 (管理オーバーライド)**
            - **送信者アドレス リスト（ユーザーによる上書き）**
            - **送信者ドメインの一覧 (管理オーバーライド)**
            - **送信者ドメイン リスト（ユーザーによる上書き）**
            - **テナントの許可/ブロック リストによるファイル ブロック**
            - **テナントの許可/ブロック リストにおける送信者メールアドレスのブロック**
            - **テナントの許可/ブロック リストのスプーフィング ブロック**
            - **テナントの許可/ブロック リストの URL ブロック**
            - **信頼済みの連絡先リスト（ユーザーによる上書き）**
            - **信頼済みドメイン（ユーザーによる上書き）**
            - **信頼できる受信者 (ユーザーによる上書き)**
            - **信頼済みの送信者のみ (ユーザーによる上書き)**
- **Emailの詳細**セクション:

    - **方向性**:
        - **受信**
        - **Intra-irg**
        - **送信**
    - **受信者 (宛先)**^\*^
    - **送信者**^\*^
    - **受信時間**
    - **インターネット メッセージ ID**^\*^: メッセージ ヘッダーの **[メッセージ ID** ヘッダー] フィールドで使用できます。 値の例は `<08f1e0f6806a47b4ac103961109ae6ef@server.domain>` です（山括弧に注意してください）。
    - **ネットワーク メッセージ ID**^\*^: メッセージ ヘッダーの **X-MS-Exchange-Organization-Network-Message-Id** ヘッダー フィールドで使用できる GUID 値。
    - **クラスター ID**
    - **Language**

    ^\*^**Copy to clipboard** アクションを使用して、値をコピーできます。

ページの上部にあるタブ (ビュー) を使用すると、メールを効率的に調査できます。 これらのビューについては、次のサブセクションで説明します。

#### タイムライン ビュー

**[タイムライン]** ビューには、メッセージに発生した配信イベントと配信後イベントが表示されます。

ビューでは、次のメッセージ イベント情報を使用できます。 列ヘッダーを選択して、その列で表示を並べ替えることができます。 列を追加または削除するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **タイムライン** (イベントの日付/時刻)
- **ソース**: たとえば: **System**、\*\*Admin、または **User**。
- **イベントの種類**
- **結果**
- **Threats**
- **詳細**

配信後にメッセージに何も発生しない場合、メッセージの **タイムライン** ビューの [ **イベントの種類** ] の値が **[元の配信**] の行が 1 つしかない可能性があります。 例:

- **結果** の値は **受信トレイ フォルダー - 配信完了** です。
- **結果** の値は **迷惑メール フォルダー - 迷惑メールに配信済み** です
- **[結果]** の値は **[検疫 - ブロック] です**。

ユーザー、管理者、または Microsoft 365 によるメッセージに対する後続のアクションにより、ビューにさらに行が追加されます。 例:

- **イベントの種類**の値は **ZAP** で、**結果**の値は **Message が ZAP によって検疫に移動されます**。
- **[イベントの種類**] の値は **[検疫リリース]** で、[**結果]** の値は **[検疫から正常に解放されました] です**。

[ **検索** ] ボックスを使用して、ページ上の情報を検索します。 ボックスにテキストを入力し、Enter キーを押します。

**Export** を使用して、ビュー内のデータを CSV ファイルにエクスポートします。 既定のファイル名は **Microsoft Defender.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **- Microsoft Defender(1).csv**)。

[Image: Email エンティティ ページのタイムライン ビューのスクリーンショット。]

#### 分析画面

**[分析**] ビューには、メッセージを詳細に分析するのに役立つ情報が含まれています。 このビューでは、次の情報を使用できます。

- **[脅威検出の詳細** ] セクション: メッセージで検出された脅威に関する情報:

    - **トピック分類**:多ラベルトピック分類でメールの内容を説明するAIの判断
    - **脅威の分類: 脅威**の AI の決定。 詳細については、「Office 365の[Microsoft Defenderでの脅威の分類」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-threat-classification)参照してください。
    - **脅威**: 主な脅威は、 **Primary 脅威**によって示されます。
    - **信頼度レベル**: 値は **High**、 **Medium**、または **Low です**。
    - **優先度アカウント保護**: 値は **[はい]** または **[いいえ] です**。 詳細については、「Office 365の[Microsoft Defenderでの優先度アカウント保護の構成と確認](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **Email検出の詳細**セクション: メッセージに影響を与えた保護機能またはオーバーライドに関する情報:

    - **すべてのオーバーライド**: メッセージの意図された配信先を変更する可能性のある、すべての組織またはユーザーの設定。 たとえば、メッセージがメール フロー ルールと [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)のブロック エントリと一致した場合、両方の設定がここに一覧表示されます。 **プライマリオーバーライド: Source** プロパティの値は、メッセージの配信に影響を与えた設定を識別します。
    - **プライマリオーバーライド: ソース**: メッセージの目的の配信場所を変更したorganizationまたはユーザー設定を表示します (ブロックされる代わりに許可されるか、許可される代わりにブロックされます)。 例:

        - メール フロー ルールによってメッセージがブロックされました。
        - ユーザーの [\[差出人セーフ リスト\] のエントリで](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes) メッセージが許可されました。
    - **Exchange トランスポート ルール** (メール フロー ルール): メール フロー ルールがメッセージに適用された場合、ルール名と GUID 値が表示されます。 メール フロー ルールによってメッセージに対して実行されるアクションは、スパムとフィッシングの判定の前に発生します。

        クリップボード**へのCopy** アクションを使用して、ルール GUID をコピーできます。 メール フロー ルールの詳細については、「[Exchange Online のメール フロー ルール (トランスポート ルール)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules)」を参照してください。

        **Exchange 管理センターに移動** リンクをクリックすると、 にある新しい Exchange 管理センターの https://admin.exchange.microsoft.com/#/transportrules ページが開きます。
    - **コネクタ**: メッセージが受信コネクタを介して配信された場合、コネクタ名が表示されます。 コネクタの詳細については、「[Exchange Onlineでコネクタを使用してメール フローを構成する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/use-connectors-to-configure-mail-flow)」を参照してください。
    - **一括苦情レベル (BCL):** BCL 値が高いほど、メッセージがスパムである可能性が高いことを示します。 詳細については、「[Bulk Complaint Level (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)」を参照してください。
    - **ポリシー**: ポリシーの種類がここに表示されている場合 ([**スパム**] など)、[**構成**] を選択して関連するポリシー ページ (たとえば、の https://security.microsoft.com/antispam] ページ) を開きます。
    - **ポリシー アクション**
    - **アラート ID: [**アラート ID] の値を選択して、アラートの詳細ページを開きます ([ **アラート] ページ** からアラートを見つけて選択した場合と同様 https://security.microsoft.com/alerts)。 [ **Copy to clipboard]\(クリップボードへのコピー** \) アクションを使用して、アラート ID の値をコピーすることもできます。
    - **ポリシーの種類**
    - **クライアントの種類**: メッセージを送信したクライアントの種類 (REST など) を表示します
    - **Email サイズ**
    - **データ損失防止ルール**
- **[送信者と受信者の詳細** ] セクション: メッセージの送信者と一部の受信者情報の詳細:

    - **送信者の表示名**
    - **送信者アドレス**^\*^
    - [**Sender IP (送信者の IP)**]
    - **送信者ドメイン名**^\*^
    - **ドメインの作成日**: 最近作成されたドメインやその他のメッセージ信号は、メッセージを疑わしいものとして識別できます。
    - **ドメイン所有者**
    - **送信者の MAIL FROM アドレス**^\*^
    - **送信元 MAIL FROM ドメイン名**^\*^
    - **Return-Path**
    - **Return-Path ドメイン**
    - **Location**
    - **受信者ドメイン**^\*^
    - **To**: メッセージの [To] フィールドに、任意のメール アドレスの最初の 5,000 文字を表示します。
    - **Cc**: メッセージの [Cc] フィールドに、任意のメール アドレスの最初の 5,000 文字を表示します。
    - **配布リスト**: 受信者がリストのメンバーとして電子メールを受信した場合に配布グループ (配布リスト) を表示します。 入れ子になった配布グループの最上位レベルの配布グループが表示されます。
    - **転送**: メッセージが [外部メール アドレスに自動的に転送された](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding)かどうかを示します。 転送ユーザーと転送の種類が表示されます (メール フロー ルール、受信トレイ ルール、または SMTP 転送)。

    ^\*^**Copy to clipboard** アクションを使用して、値をコピーできます。
- **認証** セクション: [電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about) の結果の詳細:

    - **[ドメイン ベースのメッセージ認証 (DMARC)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)**
        - `Pass`: 渡されたメッセージの DMARC チェック。
        - `Fail`: メッセージの DMARC チェックが失敗しました。
        - `BestGuessPass`: ドメインの DMARC TXT レコードが存在しません。 存在していれば、そのメッセージの DMARC チェックは合格します。
        - なし: DNS の送信側ドメインに DMARC TXT レコードが存在しないことを示します。
    - **[DomainKeys Identified Mail (DKIM)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)**: 値は次のとおりです。
        - `Pass`: 渡されたメッセージの DKIM チェック。
        - `Fail (reason)`: メッセージの DKIM チェックが失敗しました。 たとえば、メッセージが DKIM 署名されなかったか、DKIM 署名が検証されませんでした。
        - `None`: メッセージが DKIM 署名されていません。 この結果は、ドメインに DKIM レコードが含まれているか、DKIM レコードが結果に評価されないことを示している場合とそうでない場合があります。 この結果は、このメッセージが署名されなかったことを示すだけです。
    - **[Sender Policy Framework (SPF)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)**: 値は次のとおりです。
        - `Pass (IP address)`: SPF チェック、メッセージ ソースがドメインに対して有効であることが確認されました。
        - `Fail (IP address)`: SPF チェック、メッセージ ソースがドメインに対して有効ではなく、SPF レコードの適用規則が`-all` (ハード フェイル) であることが判明しました。
        - `SoftFail (reason)`: SPF チェック、メッセージ ソースがドメインに対して有効でないことを検出し、SPF レコード内の適用規則が`~all` (論理的な失敗) であることを確認しました。
        - `Neutral`: SPF チェック、メッセージ ソースがドメインに対して有効ではなく、SPF レコードの適用規則が`?all` (ニュートラル) であることが判明しました。
        - `None`: ドメインに SPF レコードがないか、SPF レコードが結果に評価されません。
        - `TempError`: SPF チェック一時的なエラー (DNS エラーなど) が発生しました。 同じチェックが後で成功する場合があります。
        - `PermError`: SPF チェック永続的なエラーが発生しました。 たとえば、ドメインに [不適切な形式の SPF レコード](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure#troubleshooting-spf-txt-records)があります。
    - **複合認証**: SPF、DKIM、DMARC、およびその他の情報によって、メッセージ送信者 (差出人アドレス) が本物かどうかを判断します。 詳細については、「 [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)」を参照してください。

    ヒント

    電子メール認証の結果とエラーを修正する方法の詳細については、「 [Microsoft 365 での電子メール認証のセキュリティ操作ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/email-auth-sec-ops-guide)」を参照してください。
- **関連エンティティ** セクション: メッセージ内の添付ファイルと URL に関する情報:

    - **エンティティ**: **[添付ファイル**] または **[URL] を**選択すると、メッセージの [添付ファイル] ビューまたは [Email エンティティ] ページの URL ビューに移動します。
    - **合計数**
    - **脅威が見つかりました**: 値は **[はい]** または **[いいえ] です**。
- メッセージの詳細領域:

    - **[プレーンテキスト メール ヘッダー** ] タブ: プレーン テキストのメッセージ ヘッダー全体が含まれます。 [ **Copy メッセージ ヘッダー** ] を選択して、メッセージ ヘッダーをコピーします。 [ **Microsoft Message Header Analyzer** ] を選択して、 https://mha.azurewebsites.net/pages/mha.htmlでメッセージ ヘッダー アナライザーを開きます。 コピーしたメッセージ ヘッダーをページに貼り付け、[ **ヘッダーの分析** ] を選択して、メッセージ ヘッダーと値の詳細を確認します。
    - **To** タブ: メッセージの To フィールドにあるメール アドレスの先頭 5,000 文字を表示します。
    - **[Cc** ] タブ: メッセージの [Cc] フィールドに、メール アドレスの最初の 5,000 文字が表示されます。

[Image: [Email エンティティ] ページの [分析] ビューのスクリーンショット。]

#### 添付ファイル ビュー

**[添付ファイル]** ビューには、メッセージ内のすべての添付ファイルと、それらの添付ファイルのスキャン結果に関する情報が表示されます。

このビューでは、次の添付ファイル情報を使用できます。 列ヘッダーを選択して、その列で表示を並べ替えることができます。 列を追加または削除するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **添付ファイル名**: ファイル名の値をクリックした場合
- **ファイルの種類**
- **ファイル サイズ**
- **ファイル拡張子**
- **脅威**
- **マルウェア ファミリ**
- **添付ファイル SHA256**: **Copy to clipboard** アクションを使用して、SHA256 値をコピーできます。
- **詳細**

[ **検索** ] ボックスを使用して、ページ上の情報を検索します。 ボックスにテキストを入力し、Enter キーを押します。

**Export** を使用して、ビュー内のデータを CSV ファイルにエクスポートします。 既定のファイル名は **Microsoft Defender.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **- Microsoft Defender(1).csv**)。

[Image: Email エンティティ ページの [添付ファイル] ビューのスクリーンショット。]

##### 添付ファイルの詳細

添付**ファイルのファイル名**の値をクリックして **[添付ファイル**] ビューでエントリを選択すると、次の情報を含む詳細ポップアップが開きます。

- **詳細分析** タブ: [安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)がスキャン (爆発) され、爆発によって悪意があると識別された場合、このタブで情報を使用できます。 これらのメッセージは、次の方法を使用して、Threat エクスプローラーで識別できます。
    - **検出テクノロジ** クエリ フィルター。値は **ファイル デトネーション** です。
    - **爆発可能**インジケーター（**詳細**列）
    - Email概要パネルに表示される爆発回数。
    - **連鎖爆発** セクション: Safe Attachments では、1 つのファイルが複数の爆発を引き起こす可能性があります。 *爆発チェーン*は、判定の原因となった元の悪意のあるファイルや、爆発の影響を受ける他のすべてのファイルなど、爆発のパスを追跡します。 これらの添付ファイルは、電子メールに直接存在しない可能性があります。 しかし、分析を含めることは、ファイルが悪意のあると検出された理由を判断するために重要です。

        使用可能な爆発チェーン情報がない場合は、[ **爆発ツリーなし** ] の値が表示されます。 それ以外の場合は、 **Export** を選択して、爆発チェーン情報を CSV ファイルにダウンロードできます。 既定のファイル名は **Detonation chain.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (たとえば、 **Detonation chain(1).csv**)。 CSV ファイルには、次の情報が含まれています。

        - **Top**: 最上位のファイル。
        - **Level1**: 次のレベルのファイル。
        - **Level2**: 次のレベルのファイル。
        - などなど。

        リンクされたエンティティが問題と見なされなかったり、爆発されたりした場合、爆発チェーンと CSV ファイルに最上位項目だけが表示される場合があります。
    - **[概要** ] セクション: 使用可能な爆発の概要情報がない場合は、[爆発の **概要なし]** の値が表示されます。 それ以外の場合は、次の爆発の概要情報を使用できます。

        - **分析時間**
        - **判定**: 添付ファイル自体に対する評決。
        - **詳細情報**: ファイル サイズ (バイト単位)。
        - **侵害の痕跡**
    - **[スクリーンショット] セクション**: 爆発中にキャプチャされたすべてのスクリーンショットを表示します。 ZIP や RAR などの他のファイルを含むコンテナー ファイルのスクリーンショットはキャプチャされません。

        使用可能な爆発スクリーンショットがない場合は、[ **表示するスクリーンショットなし** ] の値が表示されます。 それ以外の場合は、リンクを選択してスクリーンショットを表示します。
    - **動作の詳細** セクション: 爆発中に発生した正確なイベントと、爆発中に見つかった URL、IP、ドメイン、ファイルを含む問題のある、または問題のない観察を示します。 ZIP や RAR などの他のファイルを含むコンテナー ファイルの動作の詳細がない場合があります。

        使用可能な動作の詳細情報がない場合は、[爆発 **動作なし]** の値が表示されます。 それ以外の場合は、[ **Export** ] を選択して、動作の詳細情報を CSV ファイルにダウンロードできます。 既定のファイル名は **Behavior details.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **Behavior details(1).csv**)。 CSV ファイルには、次の情報が含まれています。

        - **Time**
        - **動作**
        - **動作プロパティ**
        - **プロセス (PID)**
        - **操作**
        - **Target**
        - **詳細**
        - **結果**
- **[ファイル情報** ] タブ: [ **ファイルの詳細**] セクションには、次の情報が含まれています。
    - **ファイル名**
    - **SHA256**
    - **ファイル サイズ** (バイト単位)

ファイルの詳細ポップアップが完了したら、[Close] を選択**します**。

[Image: Email エンティティ ページの [添付ファイル] ビューのファイルの詳細ポップアップのスクリーンショット。]

##### [添付ファイル] ビューから添付ファイルをブロックする

ファイル名の横にある [チェック] ボックスを選択して **[添付ファイル**] ビューでエントリを選択した場合、**Block** アクションを使用できます。 このアクションにより、 [ファイルが \[テナントの許可/ブロック一覧\] のブロック エントリ](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#block-entries-in-the-tenant-allowblock-list)として追加されます。 [ **ブロック** ] を選択すると、 **アクションの実行** ウィザードが起動します。

1. [ **アクションの選択]** ページで、[ **ファイルのブロック** ] セクションで次のいずれかの設定を構成します。

    - **有効期限なし** : 既定値は  です。
    - **無期限**をオフにする: トグルを  オフにスライドし、**削除日** ボックスで日付を選択します。

    [ **アクションの選択]** ページが完了したら、[ **次へ**] を選択します。
2. [ **ターゲット エンティティの選択]** ページで、ブロックするファイルが選択されていることを確認し、[ **次へ**] を選択します。
3. [ **確認と送信** ] ページで、次の設定を構成します。

    - **修復名**: アクション センターの状態を追跡する一意の名前を入力します。
    - **説明**: 省略可能な説明を入力します。

    **[確認と送信**] ページが完了したら、[送信] を選択**します**。

#### URL ビュー

**URL** ビューには、メッセージ内のすべての元の URL または書き換えられた URL に関する情報と、各 URL のスキャン結果が表示されます。

このビューでは、次の添付ファイル情報を使用できます。 列ヘッダーを選択して、その列で表示を並べ替えることができます。 列を追加または削除するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **URL**
- **脅威**
- **ソース**
- **詳細**

[ **検索** ] ボックスを使用して、ページ上の情報を検索します。 ボックスにテキストを入力し、Enter キーを押します。

**Export** を使用して、ビュー内のデータを CSV ファイルにエクスポートします。 既定のファイル名は **Microsoft Defender.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **- Microsoft Defender(1).csv**)。

[Image: Email エンティティ ページの URL ビューのスクリーンショット。]

##### URL の詳細

URL **値を**クリックして **URL** ビューでエントリを選択すると、次の情報を含む詳細ポップアップが開きます。

- **詳細分析** タブ: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)が URL をスキャン (爆発) し、爆発によって悪意があると識別された場合、このタブで情報を使用できます。 これらのメッセージは、次の方法を使用して、Threat エクスプローラーで識別できます。
    - **検出テクノロジー** クエリフィルター（値: **URL デトネーション**）。
    - **爆発可能**インジケーター（**詳細**列）
    - Email概要パネルに表示される爆発回数。
    - **[爆発チェーン** ] セクション: 1 つの URL の安全なリンクの爆発によって、複数の爆発がトリガーされる可能性があります。 *爆発チェーン*は、判定の原因となった元の悪意のある URL や、爆発の影響を受ける他のすべての URL など、爆発のパスを追跡します。 これらの URL は、電子メールに直接存在しない可能性があります。 ただし、分析を含めることは、URL が悪意のあると検出された理由を判断するために重要です。

        使用可能な爆発チェーン情報がない場合は、[ **爆発ツリーなし** ] の値が表示されます。 それ以外の場合は、 **Export** を選択して、爆発チェーン情報を CSV ファイルにダウンロードできます。 既定のファイル名は **Detonation chain.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (たとえば、 **Detonation chain(1).csv**)。 CSV ファイルには、次の情報が含まれています。

        - **Top**: 最上位のファイル。
        - **Level1**: 次のレベルのファイル。
        - **Level2**: 次のレベルのファイル。
        - などなど。

        リンクされたエンティティが問題と見なされなかったり、爆発されたりした場合、爆発チェーンと CSV ファイルに最上位項目だけが表示される場合があります。
    - **[概要** ] セクション: 使用可能な爆発の概要情報がない場合は、[爆発の **概要なし]** の値が表示されます。 それ以外の場合は、次の爆発の概要情報を使用できます。

        - **分析時間**
        - **判定**: URL 自体に対する評決。
    - **[スクリーンショット] セクション**: 爆発中にキャプチャされたすべてのスクリーンショットを表示します。 URL がファイルを直接ダウンロードするリンクに開いた場合、スクリーンショットはキャプチャされません。 しかし、ダウンロードされたファイルは、デトネーション チェーン内に表示されます。

        使用可能な爆発スクリーンショットがない場合は、[ **表示するスクリーンショットなし** ] の値が表示されます。 それ以外の場合は、リンクを選択してスクリーンショットを表示します。
    - **動作の詳細** セクション: 爆発中に発生した正確なイベントと、爆発中に見つかった URL、IP、ドメイン、ファイルを含む問題のある、または問題のない観察を示します。

        使用可能な動作の詳細情報がない場合は、[爆発 **動作なし]** の値が表示されます。 それ以外の場合は、[ **Export** ] を選択して、動作の詳細情報を CSV ファイルにダウンロードできます。 既定のファイル名は **Behavior details.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **Behavior details(1).csv**)。 CSV ファイルには、次の情報が含まれています。

        - **Time**
        - **動作**
        - **動作プロパティ**
        - **プロセス (PID)**
        - **操作**
        - **Target**
        - **詳細**
        - **結果**
- **[URL 情報** ] タブ: **[URL の詳細**] セクションには、次の情報が含まれています。
    - **URL**
    - **脅威**

ファイルの詳細ポップアップが完了したら、[Close] を選択**します**。

[Image: Email エンティティ ページの URL ビューからの URL の詳細ポップアップのスクリーンショット。]

##### URL ビューからの URL のブロック

**URL** ビューでファイル名の横にある [チェック] ボックスを選択してエントリを選択した場合、**Block** アクションを使用できます。 このアクションにより、 [URL がテナント許可/ブロック リストのブロック エントリ](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#block-entries-in-the-tenant-allowblock-list)として追加されます。 [ **ブロック** ] を選択すると、 **アクションの実行** ウィザードが起動します。

1. [ **アクションの選択]** ページで、[ **ブロック URL** ] セクションで次のいずれかの設定を構成します。

    - **有効期限なし** : 既定値は  です。
    - **無期限**をオフにする: トグルを  オフにスライドし、**削除日** ボックスで日付を選択します。

    [ **アクションの選択]** ページが完了したら、[ **次へ**] を選択します。
2. [ **ターゲット エンティティの選択]** ページで、ブロックする URL が選択されていることを確認し、[ **次へ**] を選択します。
3. [ **確認と送信** ] ページで、次の設定を構成します。

    - **修復名**: アクション センターの状態を追跡する一意の名前を入力します。
    - **説明**: 省略可能な説明を入力します。

    **[確認と送信**] ページが完了したら、[送信] を選択**します**。

### 類似メール ビュー

[ **類似メール** ] ビューには、このメッセージと同じメッセージ本文フィンガープリントを持つ他のメール メッセージが表示されます。 他のメッセージの一致条件は、このビューには適用されません (添付ファイルのフィンガープリントなど)。

このビューでは、次の添付ファイル情報を使用できます。 列ヘッダーを選択して、その列で表示を並べ替えることができます。 列を追加または削除するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **Date**
- **件名**
- **受信者**
- **Sender**
- [**Sender IP (送信者の IP)**]
- **オーバーライド**
- **配信アクション**
- **配送場所**

**Filter** を使用して、**開始日**と終了日でエントリをフィルター処理**します**。

[ **検索** ] ボックスを使用して、ページ上の情報を検索します。 ボックスにテキストを入力し、Enter キーを押します。

**Export** を使用して、ビュー内のデータを CSV ファイルにエクスポートします。 既定のファイル名は **Microsoft Defender.csv** で、既定の場所は **Downloads** フォルダーです。 その名前のファイルが既に存在する場合、ファイル名に数値が追加されます (例: **- Microsoft Defender(1).csv**)。

[Image: [Email エンティティ] ページの [類似メール] ビューのスクリーンショット。]

#### Email エンティティ ページでのアクション

次のアクションは、Email エンティティ ページの上部で使用できます。

- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。
- **Copilot**: [Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot) サブスクリプションがある場合 (たとえば、Microsoft 365 E5) を使用して、**Copilot** ウィンドウの **[Email概要**] セクションで [生成] を選択して、エンティティ データの AI 概要を**生成**します。
- **Email プレビュー**¹ ²
- **その他のオプション**:
    - **検疫済みメールに移動**する: メッセージが検疫された場合にのみ使用できます。 このアクションを選択すると、 にある **Quarantine** ページの https://security.microsoft.com/quarantine タブが、そのメッセージ固有の **メッセージ ID** の値でフィルターされた状態で開きます。 詳細については、「 [検疫済みメールを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#view-quarantined-email)」を参照してください。
    - **電子メールのダウンロード**¹ ²

        ヒント

        メールの**ダウンロード**は、検疫されたメッセージでは使用できません。 代わりに、 [検疫からメッセージのパスワードで保護されたコピーをダウンロードします](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#download-email-from-quarantine)。

        **Email preview** と **メールのダウンロード** アクションは、監査およびレポート作成のために、Advanced Hunting の **Audit Logs** テーブルと **CloudAppEvents** テーブル（レコードの種類 38）で利用できます。

¹ このアクションには **プレビュー** ロールが必要です。 このロールは、次の場所に割り当てることができます。

- [Microsoft Defender XDR 統合ロール ベース アクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**Email & collaboration**&gt;**Defender for Office 365** のアクセス許可が **アクティブ**の場合。Defender ポータルにのみ影響し、PowerShell には影響しません）
    - **セキュリティ操作/未加工データ (電子メール & コラボレーション)/Email &コラボレーション コンテンツ (読み取り)**。
    - **セキュリティ操作/未加工データ (電子メール & コラボレーション)/Email &コラボレーション コンテンツ: アラートに関連付けられた電子メール (読み取り)**。 アナリストは、特定のセキュリティ アラートに関連付けられているメッセージをプレビューまたはダウンロードできます。 現在、このアクセス許可は、**ユーザーがマルウェアまたはフィッシングとして報告Email**アラートに適用され、**ユーザーが迷惑メールとして報告Email**。 場合によっては、アラートに関連付けられた電子メールの **プレビュー** または **ダウンロード** アクションが、少し遅れた後に使用できる場合があります。
- [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)
    - **データ調査担当者**または**電子情報開示マネージャー**の役割グループのメンバーシップ。
    - [プレビュー](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal) ロールが割り当てられた**新しいロール グループを作成**し、ユーザーをカスタム ロール グループに追加します。

² クラウド メールボックスで使用できる電子メール メッセージをプレビューまたはダウンロードできます。 メールボックスでメッセージが使用できなくなった場合の例を次に示します。

- メッセージは配信前に破棄されたか、配信に失敗しました。
- メッセージは*ソフト削除*または*ハード削除*されました。
- メッセージの配信場所は *オンプレミス/外部*です。
- ZAPはメッセージを隔離に移動しましたが、メッセージは隔離で期限切れになります。

[Image: Email エンティティ ページの上部にある使用可能なアクションのスクリーンショット。]

### Emailの概要パネル

*[Emailの概要] パネル*は、すべてのクラウド メールボックスと Defender for Office 365の[組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)の多くの機能で利用できる電子メールの詳細ポップアップです。 [Emailの概要] パネルには、Defender for Office 365の [Email エンティティ] ページで使用できる完全な詳細から取得した電子メール メッセージに関する標準化された概要情報が含まれています。

Email概要パネルの場所については、この記事の「Email エンティティ ページを検索する場所」セクションを参照してください。 このセクションの残りの部分では、すべての機能のEmail概要パネルで使用できる情報について説明します。

ヒント

メール概要パネルは、https://security.microsoft.com/action-center/ ページの **保留中** または **履歴** タブから利用できます。 チェック ボックスまたは **Investigation ID** の値以外のその行の任意の場所をクリックして、**エンティティの種類** の値が **Email** であるアクションを選択します。 開く詳細ポップアップはEmailの概要パネルですが、**[電子メール エンティティを開く]** はポップアップの上部では使用できません。

次のメッセージ情報は、Email概要パネルの上部にあります。

- フライアウトのタイトルは、メッセージの件名の値です。
- メッセージ内の添付ファイルとリンクの数 (すべての機能に存在するわけではありません)。
- メッセージの受信者に割り当てられているすべてのユーザー タグ (Priority アカウント タグを含む)。 詳細については、「Office 365の[Microsoft Defenderのユーザー タグ」を](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)参照してください。
- ポップアップの上部で使用できるアクションは、Email概要パネルを開いた場所によって異なります。 使用可能なアクションについては、個々の機能に関する記事を参照してください。

ヒント

現在のメッセージのEmail概要パネルを残さずに他のメッセージの詳細を表示するには、ポップアップの上部にある **Previous 項目**と**次の項目**を使用します。

次のセクションは、すべての機能のEmail概要パネルで使用できます (Emailの概要パネルを開いた場所は関係ありません)。

- **配信の詳細** セクション:

    - **元の脅威**
    - **最新の脅威**
    - **元の場所**
    - **最新の配送場所**
    - **配信アクション**
    - **検出技術**
    - **プライマリオーバーライド: ソース**
    - **脅威の分類**
    - **トピック分類**
- **Emailの詳細**セクション:

    - **送信者の表示名**
    - **[送信者のアドレス]**
    - **送信元メール アドレス**
    - **の代わりに送信されます**
    - **戻りパス**
    - [**Sender IP (送信者の IP)**]
    - **Location**
    - **受信者**
    - **受信時間**
    - **方向性**
    - **ネットワーク メッセージ ID**
    - **インターネット メッセージ ID**
    - **キャンペーン ID**
    - **DMARC**
    - **DKIM**
    - **SPF**
    - **複合認証**
- **[URL]** セクション: メッセージ内のすべての URL の詳細:

    - **URL**
    - **脅威** の状態

    メッセージに 3 つ以上の URL がある場合は、[ **すべての URL の表示** ] を選択して、すべての URL を表示します。
- **[添付ファイル** ] セクション: メッセージ内の添付ファイルの詳細:

    - **添付ファイル名**
    - **脅威**
    - **検出技術/マルウェア ファミリ**

    メッセージに 3 つ以上の添付ファイルがある場合は、[ **すべての添付ファイルを表示** ] を選択して、すべての添付ファイルを表示します。

[Image: サポートされている Defender for Office 365機能で電子メール メッセージを選択した後のEmail概要パネルのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-gov"} -->
## 米国政府機関のお客様向けのOffice 365のMicrosoft Defender - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-gov
- Summary: 米国政府向けOffice 365のMicrosoft Defenderについて説明します

Azure米国政府機関環境に組み込まれている米国政府機関向けのOffice 365用のMicrosoft Defenderは、Azure Commercial で Defender for Microsoft 365 と同じ基になるテクノロジを使用します。

Defender for Microsoft 365 は、Microsoft Government Community Cloud (GCC)、Microsoft 365 GCC High、Microsoft 365 DoD のお客様が利用でき、商用バージョンと同じ防止、検出、調査、修復に基づいています。 ただし、Defender for Microsoft 365 の機能の可用性にはいくつかの違いがあります。

### ライセンスの要件

米国政府機関向け Defender for Office 365のお客様には、次のいずれかの Microsoft ボリューム ライセンス オファーが必要です。

| GCC | GCC High | DoD |
| --- | --- | --- |
| MICROSOFT 365 GCC G5 | GCC High 向け Microsoft 365 E5 | Microsoft 365 G5 DOD 向け |
| Microsoft Defender スイート ライセンス | Microsoft Defender スイート ライセンス | Microsoft Defender スイート ライセンス |
| スタンドアロンの Defender for Office 365 ライセンス | スタンドアロンの Defender for Office 365 ライセンス | スタンドアロンの Defender for Office 365 ライセンス |

### URL

米国政府機関向け Defender for Office 365にアクセスするには、次の表に示すように、Microsoft Defender ポータルに次の URL を使用します。

| 米国政府向け提供 | Microsoft Defender ポータル |
| --- | --- |
| GCC | `security.microsoft.com` |
| GCC High | `security.microsoft.us` |
| DoD | `security.apps.mil` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-ices-vendor-ecosystem"} -->
## Defender for Office 365 ICES ベンダー エコシステム統合ガイド - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-ices-vendor-ecosystem
- Summary: ICES ベンダー エコシステムを使用して、Office 365が信頼できる Microsoft 以外の電子メール セキュリティ ベンダーと統合するためのMicrosoft Defenderを実現する方法について説明します。

注:

この記事の情報は、ICES ベンダー エコシステムの一部である機能に関連します。 ただし、すべてのユーザーが特定の機能にまだアクセスできない場合があります。 Microsoft は、可用性のタイムラインに関して、明示または黙示を問わず一切の保証を行いません。

統合クラウド Email セキュリティ (ICES) ベンダー エコシステムを使用すると、Office 365が信頼できる Microsoft 以外の電子メール セキュリティ ベンダーと統合するためのMicrosoft Defenderが可能になります。 統合では、多層防御戦略がサポートされます。 これにより、顧客は外部パートナーのニッチ機能から恩恵を受け、Microsoft Defender ポータル内で統一されたエクスペリエンスを維持できます。

ICES ベンダー エコシステムの利点は次のとおりです。

- **統合検疫**: 1 つのインターフェイスで、Defender for Office 365 ベンダーと Microsoft 以外のベンダーの両方から検疫されたメールを表示および管理します。
- **統合されたダッシュボード**: すべての統合ソリューションの有効性メトリックにアクセスして、検出範囲と結果を理解します。
- **多層防御**: Defender for Office 365でネイティブ防御と共に Microsoft 以外の機能を重ね合わせて保護を強化します。
- **合理化された操作**: Defender ポータル内の統合されたワークフローと分析情報を通じて、クラウドネイティブの API 対応の電子メール セキュリティ ベンダーとシームレスに統合します。

この記事の残りの部分では、ICES ベンダー エコシステムの運用、目標、デプロイに関する考慮事項について説明します。

ヒント

現時点では、特定のAPIの詳細は利用できません。

### 開始する

1. **ライセンスの適格性を確認**する: organizationに Defender for Office 365 Plan 2 または Microsoft 365 E5 ライセンスがあることを確認します。 Defender for Office 365 プラン 2 の詳細については、「[Defender for Office 365 Plan 2 の機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-2-capabilities)」を参照してください。
2. **承認された Microsoft 以外のセキュリティ ベンダーを選択します**。

    - Darktrace/EMAIL
    - KnowBe4 防御プラットフォーム
    - Proofpoint Core Email Protection API
    - VIPRE 統合電子メール セキュリティ (IES)
3. **統合を有効にする**: Microsoft 以外のセキュリティ ベンダーにオンボードすると、そのソリューションがシームレスかつ自動的にセキュリティ アーキテクチャに組み込まれます。
4. **監視と管理**: Defender for Office 365の統合されたダッシュボードと検疫を使用して、脅威アクティビティを監視し、アクションを実行します。

### 統合のしくみ

統合により、Microsoft 以外のベンダーは、プライベート Microsoft Graph APIを介して特定のメッセージの詳細を渡すことができます。 例:

- 評決。
- 信頼レベル。
- 共有したい脅威の詳細。

Defender for Office 365では、次の手順でこの情報を使用します。

- 判定を確認します。
- メッセージの 最高 (最も深刻な) 評決 を決定します。
- 判定情報を含むメッセージやログをUpdatesします。
- 検出されたメッセージをポリシー指定の場所に移動します。

この統合の結果は、この記事の後半で説明するように、複数の統合エクスペリエンスで確認できます。 例:

- Quarantine
- 脅威のエクスプローラー (エクスプローラー)
- メール エンティティのページ
- 高度な追跡調査
- レポート

### ポリシーを構成する

統合ソリューション全体で最適な保護と一貫性のある動作を確保するには、Defender for Office 365と参加している Microsoft 以外のベンダー プラットフォームの両方で脅威ポリシーを適切に構成することが不可欠です。

#### Defender for Office 365 ポリシーの推奨事項

Microsoft では、organization内のすべてのユーザーに対して**、Standard**および**厳格な**[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を有効にすることをお勧めします。 これらのプリセットは、現在の脅威インテリジェンスとベスト プラクティスに沿った保護のベースラインを提供するように設計されています。

ヒント

事前設定されたセキュリティ ポリシーとカスタム脅威ポリシーの詳細については、「 [脅威ポリシー戦略の決定](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#determine-your-protection-policy-strategy)」を参照してください。

事前設定されたセキュリティ ポリシーではなくカスタム脅威ポリシーを使用する場合は、 [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies) を定期的に使用して、推奨されるポリシー ベースラインからの逸脱を特定して修復する必要があります。

#### Microsoft 以外のベンダーとのポリシーの調整

エコシステム全体で一貫したメッセージ処理と脅威対応を維持するには、Defender for Office 365と統合された Microsoft 以外のベンダーとの間でポリシー構成を調整することが重要です。 この配置により、メッセージは予測可能な動作を示し、統合されたダッシュボードと検疫ビューに適切に表示されます。

ポリシーの配置を確立したら、統合ライフサイクルの残りの部分を Defender ポータル内で直接管理できます。 例:

- 監視
- レポート
- 応答

### ポータル エクスペリエンス

Defender ポータルは、ネイティブと Microsoft 以外の両方の電子メール セキュリティ ソリューションを管理するための包括的で統合されたエクスペリエンスを提供します。 次のサブセクションで説明されているように、ICES ベンダー エコシステムへの参加によって機能が強化されます。

#### 隔離

Microsoft 以外のベンダーによって検疫されたメッセージは、 [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about) エクスペリエンス内で表示されます。 セキュリティ チームは、Office 365検出用の Defender と同じワークフローを使用して、これらのメッセージの検索、プレビュー、リリース、レポート、修復アクションを実行できます。 この統合ビューにより、運用の複雑さが軽減され、電子メール セキュリティ スタック全体で脅威の一貫性のある処理が保証されます。

#### 脅威エクスプローラー

[脅威エクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) は、organization全体の電子メールの脅威をリアルタイムで可視化します。 Microsoft 以外のベンダーによって処理され、エコシステムを通じて表示されるメッセージは、エクスプローラー ビューに含まれています。 この統合により、セキュリティ アナリストは、キャンペーンを調査し、メッセージ配信パスをトレースし、検出ソース間で脅威信号を関連付けることができます。

#### メール エンティティのページ

[Email エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)では、特定のメッセージに対して使用可能なすべてのメタデータとテレメトリが統合されます。 例:

- 見出し
- 配信イベント
- 検出の判定結果
- ユーザー操作

エコシステム パートナーによって処理されるメッセージの場合、このページにはベンダー固有の検出テクノロジが含まれています。 この統合により、1 つのウィンドウで完全なフォレンジック ビューが提供されます。

#### 高度なハンティング

セキュリティ チームは、Defender for Office 365の[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)機能を使用して、ネイティブおよび Microsoft 以外のベンダー検出間でデータのクエリを実行し、関連付けることができます。 ベンダーから送信されたメッセージは、 [EmailEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailevents-table) テーブルと [EmailPostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailpostdeliveryevents-table) テーブルで表されます。 拡張スキーマ のサポートは、ベンダー固有の脅威の詳細など、パートナー固有の属性で使用できます。

次のクエリ例を使用して、Advanced Hunting で Microsoft 以外のベンダー検出を確認します。

```kusto
EmailEvents
| where Timestamp > ago(7d)
//List email detected by a non-Microsoft vendor
| where DetectionMethods contains "Thirdparty"
| project NetworkMessageId, RecipientEmailAddress, ThreatTypes, DetectionMethods, AdditionalFields, LatestDeliveryLocation
```

### レポート

Microsoft 365 Defender ポータルでは、Defender for Office 365 と統合された Microsoft 以外のベンダーの両方からの情報を統合する一元的なレポート エクスペリエンスが提供されます。 この統合ビューにより、セキュリティ チームは、メール セキュリティ スタック全体の有効性を 1 か所で評価できます。

次のダッシュボードには、この情報が表示されます。

- **メール検出**:

    - *Defender のメール フロー検出*: Defender for Office 365 がメール フロー中に検出したメッセージ。 これらの一意のメッセージは、Microsoft 以外のベンダーによって検出されませんでした。
    - *Defender の配信後の検出*: [zero-hour auto purge (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) によって配信後に Microsoft Defender for Office 365 が検出したメッセージ。 これらの一意のメッセージは、Microsoft 以外のベンダーによって検出されませんでした。
    - *Microsoft 以外の配信後検出*: Microsoft 以外のベンダーが検出したメッセージ。
    - *重複検出*: Microsoft 以外のベンダーも判定を下したメール フローの過程で、Defender for Office 365 が検出したメッセージ。
    - *配信後の重複検出*: Microsoft 以外のベンダーも判定を下したメッセージについて、Defender for Office 365 が ZAP によって配信後に検出したもの。
- **Microsoft 以外の検出**:

    - *配信後の検出*: Microsoft 以外のベンダーが提供するメッセージに対する判定の種類を示します。 このレポートは、*メール検出*レポートの**Microsoft 以外の配信後検出**フィールドの内訳です。
    - *有効性*: Microsoft Defender for Office 365 の総検出数に占める、Microsoft 以外による配信後の一意の検出数の割合を計算します。 これは、Microsoft 以外のソリューションからの付加価値を示しています。

### よく寄せられる質問

#### Q: 複数の ICES/CAPES ソリューションがあります。 どのようなしくみですか?

A: 複数の ICES/CAPES ベンダーとの統合は、ICES ベンダー エコシステム パートナーシップの一部である限り利用できます。

統合は同じように機能します。Microsoft 以外の各ベンダーは、organization内のメッセージに対して評決を提供できます。 Microsoft 以外の検出を確認し、Defender ポータル エクスペリエンス内で検出を担当する Microsoft 以外のベンダーを特定できます。

Microsoft 以外の複数のベンダーが同じメッセージに対して評決を送信すると、その評決と説明がログに記録されます。 Microsoft 以外のベンダー間で 最も高い (最も深刻な) 評決 によって、メッセージに対して実行されるアクションが決定されます。

#### Q: どの判定が優先されますか?

A: 最高評決は、次の順序 (最も深刻なものから最も深刻なものまで) を使用して優先されます。

1. マルウェア
2. 高確度のフィッシング
3. フィッシング詐欺
4. 高確度スパム
5. スパム
6. 削除済み
7. 迷惑メール
8. クリーンアップまたは迷惑メールではない

#### Q: Microsoft 以外の別のベンダーを使用する場合はどうなりますか?

A: この統合は、概要に記載されているベンダーの場合にのみサポートされます。 他のICES/CAPESベンダーはサポートされていません。

#### Q: Office 365 ポリシーに対する Defender による Microsoft 以外の判定データとアクションに対する料金はありますか?

A: いいえ。統合には料金はかかりません。 統合とGraph APIサポートは、Defender for Office 365 Plan 2 ライセンスの一部として含まれています。

#### Q: Microsoft 以外のソリューション レポートによる検出の合計と配信後のアクティビティが表示されないのはなぜですか?\*\*

A: レポートには、過去 90 日間に承認された Microsoft 以外のベンダーのいずれかからのアクティビティがある場合にのみ表示されます。

### フィードバックとサポート

フィードバックを提供したりサポートを要求したりするには、Microsoft アカウント チームに問い合わせるか、Defender ポータルのフィードバック リンクを使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-integrate-security-service"} -->
## Microsoft 以外のセキュリティ サービスを Microsoft 365 と統合する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-integrate-security-service
- Summary: Microsoft 以外のセキュリティ サービスと、すべてのクラウド メールボックスとOffice 365のMicrosoft Defenderの組み込みのセキュリティ機能を統合する際の考慮事項について説明します。

この記事は、Microsoft以外の電子メール セキュリティ サービスとMicrosoft 365を統合するためのサポートされている方法を評価して選択するのに役立ちます。これには、各オプションのトレードオフやサポート可能性に関する考慮事項が含まれます。

Microsoft は電子メール セキュリティの包括的なプラットフォームを提供していますが、Microsoft 以外のセキュリティ サービスを追加することで [、電子メール セキュリティに対して多層防御戦略](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/defense-in-depth-guide) を採用しているお客様がいます。 Microsoft 365 に Microsoft 以外のセキュリティ サービスを組み込むには、次の 2 つの考慮事項があります。

- Microsoft 以外のサービスによってorganizationのセキュリティ体制が向上するかどうか、およびそのためのトレードオフが増えるかどうか。 例:

    - より多くのコスト。
    - より複雑。
    - さらに多くの製品が追加されると、誤検知 (不良とマークされた良い項目) の割合が増加します。
    - Microsoft 以外のセキュリティ サービスがエンドツーエンドでどのように統合されるか。 例:
        - Microsoft 以外のサービスでは、使用する検疫をユーザーが考慮する必要のないユーザー エクスペリエンスを提供する必要があります。
        - Microsoft 以外のサービスは、既存のセキュリティ運用 (SecOps) のプロセスとツールと統合する必要があります。 たとえば、セキュリティ情報とイベント管理 (SIEM)、セキュリティ オーケストレーション、自動化、応答 (SOAR) などです。

    注:

    Emailセキュリティは敵対的な空間です。 コモディティ フィッシングと攻撃キットの増加に伴い、攻撃は急速に進化し、変化します。 Microsoft Defender for Office 365は、企業のサイバーセキュリティに対する多層的な侵害前および侵害後のアプローチであるMicrosoft Defenderの一部です。

    電子メール保護のレイヤーの数に関係なく、保護全体が 100% に達することはありません。
- Microsoft 以外のサービスが電子メール メッセージをスキャンして処理する方法。 通常、Microsoft 以外のセキュリティ サービスでは、次の 3 つの統合オプションが推奨されます。現時点では、これらのオプションのすべてが Microsoft で同等にサポートされているわけではありません。

### DNS メール ルーティングによる統合 (MX レコードが Microsoft 以外のサービスを指す)

コネクタのフィルター処理を強化Microsoft 365、Exchange Onlineに到達する前に別のメール サービスを通過するメッセージの元のソースを識別できます。 Microsoft 365の前に配置された非Microsoft サービスでコネクタの拡張フィルター処理を使用する方法については、「Exchange Onlineの[コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」で詳しく説明し、Microsoft完全にサポートします。 [認証受信チェーン(ARC)は](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure) 、メッセージが仲介サービスを通過する際にメール認証結果を保持します。 ARC をサポートする電子メール セキュリティ ベンダーが最適に機能しますが、制限があります。 たとえば、[安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)を使用してリンクをチェックしたり、リンクを書き換える Microsoft 以外のサービスでリンクをラップしたりしないようにします。 リンクの二重ラッピングにより、Safe Links がリンクの状態を検証したり、リンクを脅威について検査したり、場合によってはワンタイム リンクを作動させたりできなくなる可能性があります。 Microsoft 以外のサービスでリンク ラッピング機能を無効にすることをお勧めします。

Exchange Onlineする前にMicrosoft以外のクラウド サービス経由でメールをルーティングする方法の詳細については、「Exchange Onlineを[使用した非Microsoft クラウド サービスを使用したメール フローの管理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-mail-flow-using-third-party-cloud)」を参照してください。

### Microsoft Graph APIによる統合

Important

この統合には、通常、メールボックスへのMicrosoft以外のサービスへのフル アクセス権を付与する必要があります。 このアクセス許可を付与する前に、Microsoft 以外のサービスのセキュリティとサポートのプラクティスを必ず理解してください。

一部の Microsoft 以外のサービスでは、Microsoft Graph APIを認証し、ユーザー メールボックスに配信された後にメッセージをスキャンします。 配信後にMicrosoft Graph APIを使用してメッセージをスキャンすると、Microsoft以外のサービスは、悪意のあるメッセージや望ましくないと思われるメッセージを削除することもできます。

### インアウト メール ルーティングによる統合

インアンドアウト メール ルーティングを使用すると、MX レコードがMicrosoft 365を指すことができます。 ただし、Microsoft 以外のサービスは、次の図に示すように、Microsoft 365 の電子メール保護と処理の *後* に動作します。

[Image: Microsoft 365へのメール配信後に非Microsoftのセキュリティサービスを使用したメールフローを示す図。]

ヒント

[コネクターの強化フィルタリング](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)は、メールがMicrosoft 365を出て再びMicrosoft 365に入るイン・アウト・メールルーティングには対応しません。 コネクタの強化されたフィルター処理は、メール パスにMicrosoft 365**する前に**Microsoft以外のサービスが配置されるシナリオ向けに設計されています (MX レコードは、Microsoft以外のサービスを指します)。 この構成により、完全な電子メール保護スタックを動作させ、非Microsoft サービスの送信インフラストラクチャに関連する偽陽性のスプーフィングをインテリジェントに防止できます。 コネクタの拡張フィルター処理を使用して、Microsoft 365 IP アドレスからのすべてのメッセージを本質的に信頼することはできません。

インアンドアウト メール ルーティングでは、メッセージが Microsoft 365 サービス境界から離れる必要があります。 Microsoft 以外のサービスから返されるメッセージは、Microsoft 365 によってまったく新しいメッセージとして扱われます。 この動作により、次の問題と複雑さが発生します。

- メッセージは、エクスプローラー (脅威のエクスプローラー)、高度なハンティング、自動調査と応答 (AIR) など、ほとんどのレポート ツールで 2 回カウントされます。 この動作により、メッセージの判定とアクションを適切に関連付けるのが困難になります。
- Microsoft 365 に戻ってくるメッセージは電子メール認証チェックに失敗する可能性があるため、メッセージはスプーフィング (誤検知) として識別される可能性があります。 Microsoft 以外の一部のサービスでは、この問題を解決するためにメール フロー ルール (トランスポート ルール) または IP 接続フィルター処理を使用することをお勧めしますが、誤った否定が配信される可能性があります。
- 最も重要なのは、Defender for Office 365の機械学習が可能な限り効果的に動作しならないことです。 機械学習アルゴリズムは、コンテンツを決定するために正確なデータに依存しています。 一貫性のないデータや変更されたデータは、学習プロセスに悪影響を与える可能性があり、Defender for Office 365の全体的な効果が低下します。 たとえば、次のような情報が含まれます。

    - **評判:**時間が経つにつれて、機械学習モデルは良いコンテンツと悪いコンテンツ(IPアドレス、送信ドメイン、URLなど)に関連する要素を発見します。 メッセージが Microsoft 以外のサービスから返された場合、最初の送信 IP アドレスは保持されず、正しい判定を表示する際の IP アドレスの有効性が低下する可能性があります。 この動作は、「手順 3: 誤検知と誤検知の電子メールの送信」で説明されているように、Microsoftへの誤検知および誤検知の電子メール送信にも影響を与える可能性があります。
    - **メッセージ内容の変更**:多くのメールセキュリティサービスは、メッセージヘッダーの追加、免責事項の追加、本文内容の変更、URLの書き換えを行います。 [0 時間の自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) で悪意のあるメッセージが検出され削除され、悪意のあるメッセージにこれらの変更が含まれたため、機械学習によってこれらの変更が悪意のあるメッセージとして誤って決定される可能性があります。

このような理由から、この構成を避け、Microsoft 以外のサービス ベンダーと協力して、この記事で説明されている他の統合オプションを使用することを強くお勧めします。 ただし、インアンドアウト メール ルーティングを採用する必要がある場合は、保護体制を最大限に高めるために、次の設定と操作を強くお勧めします。

1. Microsoft Defender for Office 365 のポリシー アクションを構成して、否定的な判定結果をすべて隔離するようにします。 この構成は、迷惑メール Email フォルダーを使用する場合よりも使いやすくならず、迷惑メールアクションはメールボックスへの最終配信時にのみ行われます。 迷惑メール Email フォルダーに配信される予定のメールが、代わりに Microsoft 以外のサービスに送信されました。 このメッセージが Microsoft に返された場合、元の判定 (スパムなど) が保持される保証はありません。 この動作により、全体的な有効性が低下します。

    ヒント

    元の判定を確認するメール フロー ルール (トランスポート ルール) は、他の問題が発生し、有効性の課題につながる可能性があるため、理想的ではありません。
2. MX記録がMicrosoft 365を指す場合、マルウェアや高信頼フィッシング(HPHISH)として隔離されたメッセージは、デフォルトの安全な動作で保護されます。 メッセージを隔離から解放する前にマルウェアやHPHISHの判定を解決してください。なぜなら、非Microsoftサービスからのメッセージが戻った場合、これらの判定は回避できないからです。 詳細については、「[Office 365で既定でセキュリティで保護する](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)」を参照してください。
3. このルーティングトポロジーでは、 [共通添付ファイルフィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies) で隔離されたメッセージは、返送メールフローパスの関係でリリース後に再度隔離されることがあります。 繰り返しリリースが必要な場合、回避策として添付ファイルタイプのブロックを[Exchangeメールフロールール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/inspect-message-attachments)に移すことがあります。 しかし、この回避策は保護の忠実度を低下させます。メールフロールールベースの添付ブロックは、アンチマルウェアポリシーにおける共通添付ファイルフィルター検出のような真のファイルタイプ保護を提供せず、偽陰性のリスクを高める可能性があります。
4. Microsoft 以外のサービスから届くメールのスプーフィングをオーバーライドすることで、誤検知を最小限に抑えます。 たとえば、Microsoft 以外のサービスの IP アドレスが 172.17.17.35 の場合は、次のスクリーンショットに示すように、 [テナント許可/ブロック リストに 2 つの許可されたなりすまし送信者エントリ](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-allow-entries-for-spoofed-senders)を作成します。1 つは外部と内部です。

    [Image: テナント許可/ブロックリストで許可された偽装送信者のエントリのスクリーンショットです。]

    Microsoft 以外の保護サービスを終了したり、機能を変更したりする場合は、これらのオーバーライド エントリを必ず削除してください。
5. Microsoft への偽陰性（不正なメールが許可されること）および偽陽性のメール送信は、Microsoft 以外のサービスから返されるメッセージではなく、メッセージの元のバージョンから行う必要があります。 Microsoft 以外のサービスに起因する誤検知は、Microsoft 以外のサービスに送信する必要があります。 この要件は、管理が複雑になる可能性があります。

    - **Microsoft の偽陰性 (初回受信時に見逃された)**: メールボックスに配信される前のメッセージのコピーが必要です。 使用可能な場合は、Microsoft 以外のサービスから検疫でコピーを送信します。
    - **Microsoft + 非Microsoftサービスの誤否定**:両方のサービスが見逃した場合、元のアイテムはMicrosoftに報告し、受信者のメールボックス内のアイテムは非Microsoftサービスに報告することをお勧めします。 Microsoft 以外のサービスから Microsoft 365 に返されるアイテムには、Microsoft 以外のサービス (たとえば、Microsoft 以外のサービスの送信 IP アドレス、カスタム ヘッダーなど) からの詳細が含まれており、機械学習の有効性が低下する可能性があります。
    - **Microsoft の誤検知**: Microsoft が、Microsoft 以外のサービスよりも先にそのメッセージを検知していた場合、隔離領域からこのコピーを送信することは有効です。
    - **非Microsoftサービスの誤検知**:非Microsoftサービスがメッセージを検出した場合、Microsoftは問題を修正できないため、そのメッセージを提出する必要があります。

### Microsoft 以外のメッセージ レポート ツールの統合

Defender for Office 365には、[サポートされているバージョンの Outlook](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox) の組み込み**レポート** ボタンで動作する[ユーザー報告設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)があります。

Microsoft 以外のセキュリティ サービスには、誤検知と誤検知 (ユーザーの教育/認識作業を含む) を報告するための独自のツールとプロセスが含まれている可能性があることを認識し、Defender for Office 365では[、Microsoft 以外のレポート ツール](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#options-for-non-microsoft-reporting-tools)からの提出がサポートされています。 このサポートは、[誤検知と見逃しの Microsoft への報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)を効率化し、セキュリティ運用 (SecOps) チームが Microsoft Defender の[インシデント管理](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)と[自動調査と対応 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)を活用できるようにします。

詳細については、「 [Microsoft 以外のレポート ツールのオプション」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#options-for-non-microsoft-reporting-tools)参照してください。

ヒント

[Defender for Office 365 Plan 2 の攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)では、Microsoft 以外のツールによって報告されたシミュレーション メッセージは、攻撃シミュレーション レポートにはキャプチャされません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-portal-permissions"} -->
## Microsoft Defender ポータルにおける Microsoft Defender for Office 365 のアクセス許可 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions
- Summary: 管理者は、Microsoft Defender ポータルでOffice 365 (Email & コラボレーション) アクセス許可のMicrosoft Defenderを管理する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Entra IDのグローバル ロールを使用すると、すべての Microsoft 365 の機能に対するアクセス許可とアクセス権を管理できます。これには、Office 365のMicrosoft Defenderも含まれます。 ただし、Defender for Office 365 のセキュリティ機能のみにアクセス許可と機能を制限する必要がある場合は、Microsoft Defender ポータルで**Email &コラボレーション**のアクセス許可を割り当てることができます。

重要

Microsoft Defender統合ロールベースのアクセス制御 (統合 RBAC) は、Microsoft Defender ポータルのMicrosoft Defender for Office 365に推奨されるアクセス許可モデルであり、2026 年 7 月以降の新しいプラン 2 組織の既定です。 このページで説明する電子メールとコラボレーションの役割は従来のモデルであり、新しいプラン 2 組織では使用できません。 既存の組織はいつでも統合 RBAC をアクティブ化でき、統合 RBAC に移行することをお勧めします。 現在、統合 RBAC は Microsoft Defender for Office 365 Plan 2 で使用できます。 詳細については、「Microsoft Defender for Office 365と[MC1246006の統合 RBAC アクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/defender-office-365-unified-rbac-permissions)」を参照してください。

Microsoft Defender ポータルで Defender for Office 365 のアクセス許可を管理するには、[**アクセス許可**]、[**&gt;Email &コラボレーション ロール]**、[**ロール&gt;ロール**] に移動するか、直接https://security.microsoft.com/emailandcollabpermissionsに移動します。

Microsoft Entra IDの**グローバル管理者**^\*^ロールのメンバーであるか、Defender for Office 365 アクセス許可の **Organization Management** 役割グループのメンバーである必要があります。 具体的には、Defender for Office 365の**ロール管理**ロールを使用すると、ユーザーは、Office 365ロール グループの Defender を表示、作成、変更できます。 既定では、 **ロール管理** ロールは **組織の管理** 役割グループ (および拡張機能ではグローバル管理者) にのみ割り当てられます。

- 一部の Defender for Office 365機能では、Exchange Onlineに追加のアクセス許可が必要です。 詳細については、「[Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo)」を参照してください。
- Microsoft Defenderには、独自の統一されたロールベースのアクセス制御 (RBAC) があります。 このモデルでは、管理者がさまざまなセキュリティ ソリューションのアクセス許可を制御できる、1 つの中央の場所で 1 つのアクセス許可管理エクスペリエンスが提供されます。 これらのアクセス許可は、この記事で説明するアクセス許可とは異なります。 詳細については、「[Microsoft Defenderロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

    重要

    統合 RBAC は、新しい Microsoft Defender for Office 365 Plan 2 組織の既定のアクセス許可モデルになります。 詳細については、「[メッセージ センターの投稿 MC1246006: Defender for Office 365の既定値としての統合 RBAC](https://admin.microsoft.com/Adminportal/Home#/MessageCenter/:/messages/MC1246006)」を参照してください。 Defender for Office 365機能にマップされた統合 RBAC アクセス許可の完全な一覧については、「[Defender for Office 365の統合 RBAC アクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/defender-office-365-unified-rbac-permissions)」を参照してください。 詳細な構成ガイダンスについては、「[Defender for Office 365の統合 RBAC を構成する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/configure-unified-rbac-defender-office-365)」を参照してください。

    Email &コラボレーションのために Defender 統合 RBAC をアクティブ化した場合、https://security.microsoft.com/emailandcollabpermissionsのアクセス許可ページは Defender ポータルで使用できなくなります。そのため、Defender 統合 RBAC をアクティブにする*前に*、ロールを構成またはインポートする必要があります。

    [Image: Microsoft Defender ポータルの [アクセス許可] ページのスクリーンショット。Microsoft Defender XDRロールとEmail &コラボレーション ロールが表示されています。]
- Microsoft Purview ポータルでのアクセス許可の詳細については、「Microsoft [Purview ポータルのアクセス許可](https://learn.microsoft.com/ja-jp/purview/purview-permissions)」を参照してください。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### メンバー、役割、役割グループの関係

Microsoft Defender ポータルの Defender for Office 365 アクセス許可は、ロールベースのアクセス制御 (RBAC) アクセス許可モデルに基づいています。 このアクセス許可モデルは、ほとんどのMicrosoft 365 サービスで使用されるのと同じであるため、これらのサービスのアクセス許可の構造に慣れている場合は、Microsoft Defender ポータルでアクセス許可を付与する必要があります。

**役割**は、一連のタスクを実行するアクセス許可を付与します。

**ロール グループ**は、ユーザーがMicrosoft Defender ポータルでジョブを実行できるようにする一連のロールです。

Microsoft Defender ポータルの Defender for Office 365 アクセス許可には、割り当てる必要がある最も一般的なタスクと関数の既定の役割グループが含まれています。 通常、個々のユーザーを既定の役割グループの**メンバー**として追加することをお勧めします。

[Image: 役割グループとその役割およびメンバーの関係]

### Microsoft Defender ポータルのロールとロール グループ

Defender ポータルの **Permissions** ページ (https://security.microsoft.com/securitypermissions) では、次の種類のロールとロール グループを利用できます。

- **Microsoft Entra のロール**: ロールと割り当てられたユーザーを表示できますが、Microsoft Defender ポータルで直接管理することはできません。 Microsoft Entraロールは、**すべての** Microsoft 365 サービスのアクセス許可を割り当てる中心的なロールです。
- **Email &コラボレーション ロール**: これらの役割グループは、Microsoft Defender ポータルで直接表示および管理できます。 これらのアクセス許可は、Microsoft Defender ポータルと Microsoft Purview ポータルに固有です。 これらのアクセス許可は、他の Microsoft 365 ワークロードで必要なすべてのアクセス許可をカバーしているわけではありません。

[Image: Microsoft Defender ポータルの [アクセス許可 & ロール] ページ]

#### Microsoft Defender ポータルにおける Microsoft Entra のロール

次の表に示す Microsoft Entra のロールは、[Microsoft Defender ポータル](https://security.microsoft.com)&gt;**アクセス許可**&gt;**Microsoft Entra ID**&gt;**ロール**、または https://security.microsoft.com/aadpermissions に直接アクセスして利用できます。

ロールを選択すると、ロールとユーザー割り当ての説明を含む詳細ポップアップが開きます。 ただし、これらの割り当てを管理するには、ポップアップの下部にある **[Microsoft Entra IDでメンバーの管理**] を選択する必要があります。

[Image: Microsoft Entra IDでアクセス許可を管理するためのリンク]

詳細については、「[Microsoft Entra ロールをユーザーに割り当てる](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)」および「グローバル ロールを[使用してMicrosoft Defender XDRへのアクセスMicrosoft Entra管理](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)する」を参照してください。

| 役割 | 説明 |
| --- | --- |
| **グローバル管理者** | Microsoft 365 サービスのすべての管理機能にアクセスできます。 他の管理者ロールを割り当てることができるのは全体管理者だけです。 詳細については、「[グローバル管理者または会社の管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator--company-administrator)」を参照してください。 |
| **コンプライアンス データ管理者** | Microsoft 365 全体の組織のデータを追跡し、保護されていることを確認し、あらゆる問題を把握して分析しリスクを軽減する手伝いをします。 詳細については、「[コンプライアンス データ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#compliance-data-administrator)」を参照してください。 |
| **コンプライアンス管理者** | 組織が規制要件を遵守し続けること、電子情報開示ケースを管理すること、および Microsoft 365 の使用場所、ID、アプリ全体のデータ ガバナンス ポリシーを維持します。 詳細については、「[コンプライアンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#compliance-administrator)」を参照してください。 |
| **セキュリティオペレーター** | このロールを持つユーザーは、Microsoft 365 のユーザー、デバイス、コンテンツに対するアクティブな脅威を表示、調査、および対処します。 詳細については、「[セキュリティ オペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-operator)」を参照してください。 |
| **セキュリティ リーダー** | Microsoft 365 ユーザー、デバイス、コンテンツに対するアクティブな脅威を表示して調査しますが、(セキュリティ オペレーターとは異なり)、対応するアクセス許可がありません。 詳細については、「[セキュリティ 閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader)」を参照してください。 |
| **セキュリティ管理者** | 脅威ポリシーを管理し、Microsoft 365 製品全体のセキュリティ分析とレポートを確認し、脅威の状況を常に迅速に把握することで、organizationの全体的なセキュリティを制御します。 詳細については、「[セキュリティ 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)」を参照してください。 |
| **グローバル リーダー** | **グローバル管理者** ロールの読み取り専用バージョン。 Microsoft 365 のすべての設定と管理情報を表示します。 詳細については、「[グローバル閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-reader)」を参照してください。 |
| **攻撃シミュレーション管理者** | [攻撃シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)の作成、シミュレーションの開始/スケジューリング、シミュレーション結果の確認のすべての側面を作成および管理します。 詳細については、「[攻撃のシミュレーションの管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attack-simulation-administrator)」を参照してください。 |
| **攻撃ペイロード作成者** | 攻撃のペイロードを作成しますが、実際に起動することやスケジュールすることはしません。 詳細については、「[攻撃のペイロードの作成者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attack-payload-author)」を参照してください。 |

#### Microsoft Defender ポータルでのメールとコラボレーションのロール

電子メールとコラボレーションの役割グループとロールは、Defender ポータルと Purview コンプライアンス ポータルの両方で使用できます。

- [Microsoft Defender ポータル](https://security.microsoft.com): **アクセス許可**&gt;**Eメール&コラボレーションのロール**&gt;**ロール**、または https://security.microsoft.com/emailandcollabpermissions から直接
- [Microsoft Purview コンプライアンス ポータル](https://purview.microsoft.com): **ロール&スコープ**&gt;**アクセス許可**&gt;**Microsoft Purview ソリューション**&gt;**ロール**または https://purview.microsoft.com/compliancecenterpermissions で直接

電子メールとコラボレーションのロール グループについて詳しくは、[Microsoft Defender XDR および Microsoft Purview コンプライアンス ポータルのロールとロール グループ](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions)を参照してください。

注:

Microsoft Defender ポータルで使用できる Defender for Office 365 データは、Microsoft Purview ポータルで構成されているアダプティブ スコープの影響を受けません。 アダプティブ スコープの詳細については、「 [アダプティブ スコープ](https://learn.microsoft.com/ja-jp/purview/purview-adaptive-scopes)」を参照してください。

Defender ポータルのEmail &コラボレーション ロール グループでは、次のアクションを使用できます。

- 役割グループの作成
- ロール グループをコピーする
- 役割グループのメンバーシップを変更する
- ロールの割り当てを変更する (カスタム ロール グループのみ)
- 役割グループを削除する (カスタム ロール グループのみ)

##### Microsoft Defender ポータルでEmail &コラボレーション ロール グループを作成する

新しい電子メールを作成するにはMicrosoft Defender ポータルのコラボレーション 役割グループで、次の手順を実行します。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、[**Permissions**]&gt;[**Email & collaboration roles**]&gt;[**Roles**] に移動します。 または、**[アクセス許可]** ページに直接移動するには、https://security.microsoft.com/emailandcollabpermissions を使用します。
2. [ **アクセス許可** ] ページで、[ **作成]** を選択して、新しい役割グループ ウィザードを開始します。
3. [ **ロール グループに名前を付けます** ] ページで、次の情報を入力します。

    - **[名前**]: 役割グループの一意の名前を入力します。
    - **説明**: 役割グループの説明 (省略可能) を入力します。

    **役割グループに名前を付ける** ページでの作業が完了したら、**次へ** を選択します。
4. **ロールの選択** ページで、**ロールの選択** を選択します。

    1. 開いた**ロールの選択**フライアウトで、フライアウト上部の**追加**を選択します。
    2. 開いた新しい [ **ロールの選択]** ポップアップで、1 つ以上のロールを選択します。 **[名前**] 列ヘッダーを選択してリストを名前で並べ替えるか、[**検索**] ボックスを使用してロールを見つけます。

        追加する 1 つ以上のロールを選択したら、ポップアップの下部にある [ **追加** ] を選択します。

        元の **[ロールの選択]** ポップアップに戻ると、追加したロールがページに一覧表示されます。 ロールをさらに追加するには、前の手順を繰り返します。 既に選択したロールは淡色表示されます。

        ロールを削除するには、[ **削除**] を選択します。 開いた新しい [ **ロールの選択]** ポップアップで、1 つ以上のロールを選択し、[削除] を選択 **します**。
    3. 元の [ **ロールの選択]** ポップアップが完了したら、[完了] を選択 **します**。

    [ロールの **選択** ] ページに戻ると、[ **選択した** ロール] セクションにロールが表示されます。

    [ **ロールの選択]** ページが完了したら、[ **次へ**] を選択します。
5. [ **メンバーの選択]** ページで、[メンバーの選択] を **選択します**。

    1. 開いた [ **メンバーの選択]** ポップアップで、ポップアップの上部にある **[追加]** を選択します。
    2. 開いた新しい **[メンバーの選択]** ポップアップで、1 人以上のユーザーを選択します。 列ヘッダーを選択して**名前**または**Emailアドレス**で一覧を並べ替えるか、[**検索**] ボックスを使用してユーザーを検索します。

        追加するユーザーを 1 人以上選択したら、ポップアップの下部にある [ **追加** ] を選択します。

        元の **[メンバーの選択]** ポップアップに戻ると、追加したメンバーがページに一覧表示されます。 さらにメンバーを追加するには、前の手順を繰り返します。 既に選択したメンバーは淡色表示されます。

        メンバーを削除するには、[ **削除**] を選択します。 開いた新しい [ **メンバーの選択]** ポップアップで、1 つ以上のメンバーを選択し、[削除] を選択 **します**。
    3. 元の [ **ロールの選択]** ポップアップが完了したら、[完了] を選択 **します**。

    [メンバーの **選択** ] ページに戻ると、[ **選択したメンバー** ] セクションにメンバーが表示されます。

    [ **メンバーの選択]** ページが完了したら、[ **次へ**] を選択します。
6. [設定の確認] ページ **で、設定** を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    [ **設定の確認** ] ページが完了したら、[ **役割グループの作成**] を選択します。

**[アクセス許可**] ページに戻ると、新しいロール グループが一覧表示されます。

##### Microsoft Defender ポータルで電子メールとコラボレーションの役割グループをコピーする

既存の電子メールをコピーするにはMicrosoft Defender ポータルのコラボレーション 役割グループで、次の手順を実行します。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、[**Permissions**]&gt;[**Email & collaboration roles**]&gt;[**Roles**] に移動します。 または、**[アクセス許可]** ページに直接移動するには、https://security.microsoft.com/emailandcollabpermissions を使用します。
2. [ **アクセス許可** ] ページで、一覧から役割グループを選択します。 **[名前**] 列ヘッダーを使用してリストを名前で並べ替えたり、[**検索**] ボックスを使用して役割グループを見つけます。
3. 開いた役割グループの詳細ポップアップで、ポップアップの上部にある **[役割グループのコピー** ] を選択します。

新しい役割グループ ウィザードが開きます。 手順については、Microsoft Defender ポータルで電子メールとコラボレーションの役割グループを作成するを参照してください。

新しいロール グループの既定の名前は **&lt;元のロール グループ名&gt; のコピー** ですが、変更できます。

ロールとメンバーには、コピーする役割グループの値が設定されますが、変更することはできます。

##### Microsoft Defender ポータルEmail &コラボレーション ロール グループのメンバーシップを変更する

電子メールとコラボレーションの役割グループのメンバーを追加または削除するには、次の手順に従います。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、[**Permissions**]&gt;[**Email & collaboration roles**]&gt;[**Roles**] に移動します。 または、**[アクセス許可]** ページに直接移動するには、https://security.microsoft.com/emailandcollabpermissions を使用します。
2. [ **アクセス許可** ] ページで、一覧から役割グループを選択します。 **[名前**] 列ヘッダーを使用してリストを名前で並べ替えたり、[**検索**] ボックスを使用して役割グループを見つけます。
3. 開いた役割グループの詳細ポップアップで、次のいずれかの手順を実行します。

    - ポップアップの上部にある [ **編集ロール グループ** ] を選択します。 開いた役割グループの編集ウィザードで、[メンバーの **選択** ] タブを選択します。
    - ポップアップの [ **メンバー** ] セクションで、[編集] を選択 **します**。
4. 開いた役割グループの編集ウィザードの [ **メンバーの選択** ] タブで、次のいずれかの手順を実行します。

    - ロール グループのメンバーがない場合は、[メンバーの選択] を **選択します**。
    - 既存のロール グループ メンバーがある場合は、[**編集**] を選択します
5. 開いた [ **メンバーの選択]** ポップアップで、次のいずれかの手順を実行します。

    - **メンバーの追加**: ポップアップの上部にある [ **追加]** を選択します。 開いた新しい **[メンバーの選択]** ポップアップで、1 人以上のユーザーを選択します。 列ヘッダーを選択して**名前**または**Emailアドレス**で一覧を並べ替えるか、[**検索**] ボックスを使用してユーザーを検索します。

        追加するユーザーを 1 人以上選択したら、ポップアップの下部にある [ **追加** ] を選択します。

        元の **[メンバーの選択]** ポップアップに戻ると、[ **メンバー** ] セクションに追加されたユーザーが表示されます。
    - **メンバーの削除**: ポップアップの上部にある **[削除** ] を選択します。 開いた新しい **[メンバーの選択]** ポップアップで、1 人以上のユーザーを選択します。 列ヘッダーを選択して**名前**または**Emailアドレス**で一覧を並べ替えるか、[**検索**] ボックスを使用してユーザーを検索します。

        削除するユーザーを 1 人以上選択したら、[削除] を選択 **します**。

        元の **[メンバーの選択]** ポップアップに戻ると、削除されたユーザーは [ **メンバー** ] セクションに表示されなくなります。

    元の [ **メンバーの選択]** ポップアップが完了したら、[完了] を選択 **します**。
6. ウィザードの [ **メンバーの選択** ] タブに戻り、[保存] を選択 **します**。
7. 役割グループの詳細ポップアップに戻り、[完了] を選択 **します**。

##### Microsoft Defender ポータルで Email & コラボレーションのロール グループのロールの割り当てを変更する

注:

カスタム ロール グループについてのみ、ロールの割り当てを変更できます。 組み込みの役割グループのロールの割り当てを変更することはできません。

カスタム電子メールとコラボレーションの役割グループのロールの割り当てを変更するには、次の手順を実行します。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、[**Permissions**]&gt;[**Email & collaboration roles**]&gt;[**Roles**] に移動します。 または、**[アクセス許可]** ページに直接移動するには、https://security.microsoft.com/emailandcollabpermissions を使用します。
2. [ **アクセス許可** ] ページで、一覧から役割グループを選択します。 **[名前**] 列ヘッダーを選択してリストを名前で並べ替えるか、[**検索**] ボックスを使用して役割グループを見つけます。
3. 開いた役割グループの詳細ポップアップで、次のいずれかの手順を実行します。

    - ポップアップの上部にある [ **編集ロール グループ** ] を選択します。 開いた役割グループの編集ウィザードで、[役割の **選択** ] タブを選択します。
    - ポップアップの [ **割り当てられたロール** ] セクションで、[ **編集**] を選択します。
4. 開いた **役割** グループの編集ウィザードの [役割の選択] タブで、次のいずれかの手順を実行します。

    - 割り当てられたロールがない場合は、[ロールの選択] を **選択します**。
    - 既存のロールが割り当てられている場合は、[編集] を選択 **します**
5. 開いた [ **ロールの選択]** ポップアップで、次のいずれかの手順を実行します。

    - **[ロールの追加**]: ポップアップの上部にある [ **追加]** を選択します。 開いた新しい [ **ロールの選択]** ポップアップで、1 つ以上のロールを選択します。 既に割り当てられているロールは淡色表示されます。 **[名前** ] 列ヘッダーを選択してリストを名前で並べ替えるか、[ **検索** ] ボックスを使用してロールを見つけます。

        追加する 1 つ以上のロールを選択したら、ポップアップの下部にある [ **追加** ] を選択します。

        元の **[ロールの選択]** ポップアップに戻ると、追加されたロールが [ **ロール** ] セクションに表示されます。
    - **ロールの削除**: ポップアップの上部にある **[削除** ] を選択します。 開いた新しい [ **ロールの選択]** ポップアップで、1 つ以上のロールを選択します。 列ヘッダーを選択してリストを **名前**で並べ替えるか、[ **検索** ] ボックスを使用してロールを見つけます。

        削除する 1 つ以上のロールを選択したら、[削除] を選択 **します**。

        元の **[ロールの選択]** ポップアップに戻ると、削除されたロールは [ **ロール** ] セクションに表示されなくなります。

    元の [ **ロールの選択]** ポップアップが完了したら、[完了] を選択 **します**。
6. ウィザードの [ **ロールの選択** ] タブに戻り、[保存] を選択 **します**。
7. 役割グループの詳細ポップアップに戻り、[完了] を選択 **します**。

##### Microsoft Defender ポータルのメールとコラボレーションのロール グループを削除する

注:

カスタム ロール グループのみを削除できます。 組み込みの役割グループを削除することはできません。

カスタムの電子メールとコラボレーションの役割グループを削除するには、次の手順に従います。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、[**Permissions**]&gt;[**Email & collaboration roles**]&gt;[**Roles**] に移動します。 または、**[アクセス許可]** ページに直接移動するには、https://security.microsoft.com/emailandcollabpermissions を使用します。
2. [ **アクセス許可** ] ページで、一覧から役割グループを選択します。 **[名前**] 列ヘッダーを選択してリストを名前で並べ替えるか、[**検索**] ボックスを使用して役割グループを見つけます。
3. 開いた役割グループの詳細ポップアップで、ポップアップの上部にある **[役割グループの削除** ] を選択します。
4. 警告ダイアログが開いたら、**[はい]** を選択します。

**[アクセス許可]** ページに戻ると、ロール グループは一覧に表示されなくなります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-privacy"} -->
## Office 365のMicrosoft Defenderのプライバシー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-privacy
- Summary: 管理者は、Defender for Office 365のプライバシーについて学習できます。

Office 365のMicrosoft Defenderは、メール メッセージ、リンク (URL)、添付ファイル、コラボレーション ツールの脅威から組織を保護するのに役立ちます。 Microsoft Defender for Office 365 の詳細については、「[Microsoft Defender for Office 365 の概要](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)」を参照してください。

### 何を収集しますか？

Microsoft 365 が電子メールまたはMicrosoft Teamsメッセージを受信して処理すると、次の個人データがメタデータの一部として収集されます。

- 表示名
- 電子メール アドレス
- IP アドレス
- ドメイン

Microsoft は、オフライン 機械学習のシステム実行メタデータと IP アドレスと送信者の評判情報を収集して、悪意のあるメールからユーザーを保護したり、不要なメールをフィルター処理したりします。 この保護には、既に配信されたメッセージを削除するためのプロアクティブな [0 時間自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) が含まれます。

[Defender for Office 365のすべてのレポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)には、エンド ユーザー仮名識別子 (EUPI) とエンド ユーザー識別情報 (EUII) が適用されます。

- データはorganization内でのみ共有され、プレーン テキストとして格納されます。
- 関連するすべてのデータは、organizationのリージョンに安全に格納されます。
- organization内の承認されたユーザーのみがデータにアクセスできます。

Microsoft は、このデータをMicrosoft Entraに安全に保存し、Microsoft のプライバシー プラクティスと [Microsoft セキュリティ センターのポリシー](https://go.microsoft.com/fwlink/p/?linkid=827578)に従ってデータを維持します。 保存されているすべてのサービス ログ データは、Office Data Loader (ODL) と Common Data Platform (CDP) 暗号化 (クリア テキストなし) を使用して暗号化およびハッシュされます。 Defender for Office 365では、次の機能にこのデータが使用されます。

- 組織に適した保護レベルを設定するための脅威ポリシー。
- 組織内の Defender for Office 365 のパフォーマンスを監視するためのリアルタイム レポート。
- 最先端のツールを使用して脅威を調査、理解、シミュレート、および防止する脅威の調査と対応機能。
- 脅威の調査と軽減に時間と労力を節約する自動調査と対応機能。
- 最新のマルウェアを検出するための高度な機械学習手法と分離爆発。

### データの場所

Defender for Office 365は、Microsoft Entra データセンターで動作します。 次の地域の場所の場合、これらの地理的な場所にプロビジョニングされた組織の保存データは、これらの地理的な場所にのみ格納されます。

- オーストラリア
- ブラジル
- カナダ
- 欧州連合
- フランス
- ドイツ
- インド
- イスラエル
- イタリア
- 日本
- ノルウェー
- ポーランド
- カタール
- シンガポール
- 南アフリカ
- 韓国
- スウェーデン
- スイス
- アラブ首長国連邦
- 英国
- 米国

[すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)では、次のデータがローカル リージョン geo に保存されます。

- アラート
- 添付ファイル
- ブロック リスト (URL、テナント許可/ブロック リストのブロック エントリ、ユーザーのブロックされた送信者リスト)
- メール メタデータ
- 評価分析
- 迷惑メール
- 検疫済みメールと検疫済み添付ファイル
- レポート
- サービス構成データとポリシー
- スパム ドメイン
- URL

Defender for Office 365では、次の顧客データがローカル リージョン geo に保存されます。

- アラート
- 添付ファイル
- ブロック リスト (URL、テナント許可/ブロック リストのブロック エントリ、ユーザーのブロックされた送信者リスト)
- メール メタデータ
- 評価分析
- 迷惑メール
- 検疫済みメールと検疫済み添付ファイル
- レポート
- サービス構成データとポリシー
- スパム ドメイン
- URL

### データ保持

Defender for Office からのデータは、レポートとログに 180 日間保持されます。 メールとMicrosoft Teamsメッセージが Microsoft 365 に送信されると、送信者と受信者の個人データが抽出されます。 データは安全に保存および処理されます。個人情報は暗号化され、保持期間の 30 日後に自動的に削除されます。

ライセンスが猶予期間または中断されている間は、データを利用できます。 この期間が終了すると、サブスクリプションの終了から 190 日以内、またはユーザー アカウントの削除後に、回復不能な方法で Microsoft システムからデータが消去されます。

### Defender for Office 365のデータ共有

Defender for Office 365は、顧客がライセンスを取得している場合、次の Microsoft 製品の中で、顧客データを含むデータを共有します。 Government Community Cloud (GCC) のお客様の場合、サービス オファリングの場所によっては、政府機関と商用クラウド環境の間でデータ共有が行われる場合があります。

- Microsoft Defender
- Microsoft Sentinel
- 監査ログ

### Defender for Office 365での高度な電子メール分析

Defender for Office 365は、サービスによって処理された電子メール メッセージを分析することで、不要な、悪意のある、および悪用されたメールに対するメール フィルター処理を改善します。 Microsoft では、Microsoft のコンプライアンス、法律、プライバシーの基準に従って、Defender for Office 365のセキュリティと有効性を向上させ、不要なメールや悪意のあるメール (スパム、フィッシング、マルウェアなど) を減らすための調査目的で、限られた電子メール データを人間のレビューと共に使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-sec-ops-guide"} -->
## Defender for Office 365のセキュリティ操作ガイド - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-guide
- Summary: secOps 担当者がOffice 365のMicrosoft Defenderを管理するための規範的なプレイブック。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

この記事では、organizationでOffice 365のMicrosoft Defenderを正常に運用するための要件とタスクの概要について説明します。 これらのタスクは、セキュリティ オペレーション センター (SOC) が、メールやコラボレーション関連のセキュリティ上の脅威を保護、検出、対応するための高品質で信頼性の高いアプローチを確実に提供するのに役立ちます。

このガイドの残りの部分では、SecOps 担当者に必要なアクティビティについて説明します。 アクティビティは、規範的な毎日、週単位、月単位、アドホック タスクにグループ化されます。

このガイドのコンパニオン記事では、[Defender for Office 365インシデントとアラートを管理](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts)するための概要について説明します。

[Microsoft Defender XDRセキュリティ運用ガイド](https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops)には、計画と開発に使用できる追加情報が含まれています。

Defender for Office 365 の SecOps 要件とタスクに関するビデオについては、https://youtu.be/eQanpq9N1Ps を参照してください。

### 毎日のアクティビティ

#### Microsoft Defender XDR インシデント キューを監視する

のMicrosoft Defender ポータルの [https://security.microsoft.com/incidents] ページ (*インシデント* キューとも呼ばれます) を使用すると、Defender for Office 365の次のソースからのイベントを管理および監視できます。

- [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#default-alert-policies)。
- [自動調査と対応 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)。

Incidents キューの詳細については、「[Microsoft Defender XDRでのインシデントの優先順位付け](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue)」を参照してください。

インシデント キューを監視するためのトリアージ 計画では、インシデントに対して次の優先順位を使用する必要があります。

1. **悪意のある可能性のある URL のクリックが検出されました**。
2. **電子メールの送信を制限されたユーザー**。
3. **疑わしいメール送信パターンが検出されました**。
4. **Emailユーザーによってマルウェアまたはフィッシングとして報告され**、**複数のユーザーが電子メールをマルウェアまたはフィッシングとして報告**しました。
5. **配信後に削除された悪意のあるファイルを含むメッセージ**Email、配信**後に削除された悪意のある URL を含むメッセージ**をEmailし、**配信後に削除されたキャンペーンからメッセージをEmail**します。
6. **ETR オーバーライドが原因で配信されたフィッシング**、 **ユーザーの迷惑メール フォルダーが無効になっているために配信されたフィッシング**、 **IP 許可ポリシーが原因で配信されたフィッシング**
7. **ZAP が無効になっているため、マルウェアは削除されませんでした** と **ZAP が無効になっているため、フィッシングは削除されませんでした**。

インシデント キュー管理と責任あるペルソナを次の表に示します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| https://security.microsoft.com/incidentsのインシデント キュー内のインシデントをトリアージします。 | 毎日 | Defender for Office 365のすべての**中**および**高**重大度インシデントがトリアージされていることを確認します。 | セキュリティ運用チーム |
| インシデントに対する対応アクションを調査して実行します。 | 毎日 | すべてのインシデントを調査し、推奨または手動の対応アクションを積極的に実行します。 | セキュリティ運用チーム |
| インシデントを解決します。 | 毎日 | インシデントが修復された場合は、インシデントを解決します。 インシデントを解決すると、リンクされたすべてのアクティブなアラートが解決されます。 | セキュリティ運用チーム |
| インシデントを分類します。 | 毎日 | インシデントを true または false として分類します。 真のアラートの場合は、脅威の種類を指定します。 インシデントとアラートを分類すると、セキュリティ チームは脅威パターンを確認し、組織を脅威から守ることができます。 | セキュリティ運用チーム |

#### 誤検知と検知漏れを管理する

ヒント

- 誤検知を管理する方法の概要については、次の短いビデオをチェックします。https://youtu.be/yuduVj6wvsw
- 偽陰性の調査を開始する方法の概要については、この短いビデオをチェックします。https://youtu.be/sFMAI8MeDKQ

Defender for Office 365では、次の場所で誤検知 (無効としてマークされた良好なメール) と偽陰性 (無効なメールが許可されている) を管理します。

- [[申請\] ページ (管理者の申請)。](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)
- [テナントの許可/ブロックの一覧](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)
- [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)

偽陽性と偽陰性の管理と責任あるペルソナを次の表に示します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| 誤検知と偽陰性を https://security.microsoft.com/reportsubmission から Microsoft に送信してください。 | 毎日 | 正しくないメール、URL、およびファイル検出を報告して、Microsoft にシグナルを提供します。 | セキュリティ運用チーム |
| 管理者の申請の詳細を分析します。 | 毎日 | Microsoft への提出に関する次の要因について説明します。 <br>- 誤検知または偽陰性の原因。<br>- 送信時の Defender for Office 365構成の状態。<br>- Defender for Office 365構成を変更する必要があるかどうか。 | セキュリティ運用チーム  セキュリティ管理 |
| https://security.microsoft.com/tenantAllowBlockListのテナント許可/ブロック 一覧にブロック エントリを追加します。 | 毎日 | 必要に応じて、テナント許可/ブロック リストを使用して、偽の負の URL、ファイル、または送信者の検出のブロック エントリを追加します。 | セキュリティ運用チーム |
| 偽陽性を隔離から解除します。 | 毎日 | 受信者がメッセージが誤って検疫されたことを確認したら、ユーザーに対するリリース要求をリリースまたは承認できます。  独自の検疫済みメッセージ (リリースや要求のリリースを含む) に対してユーザーが実行できる操作を制御するには、「 [検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)」を参照してください。 | セキュリティ運用チーム  メッセージング チーム |

#### 配信されたメールが発生したフィッシングとマルウェアのキャンペーンを確認する

メールが配信されたフィッシングとマルウェアのキャンペーンを確認し、ユーザー のメールボックスから悪意のあるメッセージを削除するアクションを実行します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| メール キャンペーンを確認します。 | 毎日 | [組織を対象としたメール キャンペーンを確認します](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)https://security.microsoft.com/campaignsで。 メッセージが受信者に配信されたキャンペーンに焦点を当てます。  ユーザー メールボックスに存在するキャンペーンからメッセージを削除します。 キャンペーンからのメッセージの削除は、インシデントからのアクション、 [0 時間の自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)、または手動修復によってまだ修復されていないメールがキャンペーンに含まれている場合にのみ必要です。 | セキュリティ運用チーム |

### 毎週のアクティビティ

#### Office 365 レポートの Defender での電子メール検出の傾向を確認する

Defender for Office 365では、次のレポートを使用して、organizationの電子メール検出の傾向を確認できます。

- [メールフローの状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#mailflow-status-report)
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| 電子メール検出レポートを確認する: <br>- https://security.microsoft.com/reports/TPSAggregateReportATP<br>- https://security.microsoft.com/mailflowStatusReport?viewid=type | 毎週 | 適切なメールと比較して、マルウェア、フィッシング、スパムの電子メール検出の傾向を確認します。 時間の経過に伴う監視により、脅威パターンを確認し、Office 365 ポリシーに対して Defender を調整する必要があるかどうかを判断できます。 | セキュリティ管理  セキュリティ運用チーム |

#### 脅威分析を使用して新たな脅威を追跡して対応する

[脅威分析を](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)使用して、アクティブなトレンドの脅威を確認します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| https://security.microsoft.com/threatanalytics3の脅威分析で脅威を確認します。 | 毎週 | 脅威分析では、次の項目を含む詳細な分析が提供されます。 <br>- IOCs。<br>- 活動中の脅威アクターとそのキャンペーンを調査するためのクエリ。<br>- 人気のある新しい攻撃手法。<br>- 重大な脆弱性。<br>- 一般的な攻撃対象領域。<br>- 一般的なマルウェア。 | セキュリティ運用チーム  脅威ハンティング チーム |

#### 上位の対象ユーザーのマルウェアとフィッシングを確認する

[脅威] エクスプローラーの [\[すべてのメール](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#top-targeted-users-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)]、[**マルウェア**]、[**フィッシング**] ビューの詳細領域にある [**上位の対象ユーザー**] タブ (表示) を使用して、マルウェアとフィッシングメールの上位ターゲットであるユーザーを検出または確認します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| の脅威エクスプローラーで https://security.microsoft.com/threatexplorer タブを確認します。 | 毎週 | 上位の対象ユーザー データを使用して、特定されたユーザーのポリシーまたは保護を調整する必要があるかどうかを判断します。 影響を受けるユーザーを [Priority アカウント](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts) に追加して、次の利点を得ることができます。 <br>- インシデントがそれらに影響を与える場合の追加の可視性。<br>- エグゼクティブ メール フロー パターン (優先アカウント保護) に合わせて調整されたヒューリスティック。<br>- [優先度アカウント レポートのEmailの問題](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-email-issues-for-priority-accounts-report) | セキュリティ管理  セキュリティ運用チーム |

#### organizationを対象とする上位のマルウェアとフィッシング キャンペーンを確認する

キャンペーン ビューでは、組織に対するマルウェア攻撃やフィッシング攻撃が表示されます。 詳細については、「[Microsoft Defender for Office 365 のキャンペーン ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)」を参照してください。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| の https://security.microsoft.com/campaigns を使用して、お客様に影響するマルウェアやフィッシング攻撃を確認します。 | 毎週 | 攻撃と手法、および Defender for Office 365が識別およびブロックできた内容について説明します。  キャンペーンの詳細情報を確認するには、キャンペーン ビューで **脅威レポートをダウンロード** を使用します。 | セキュリティ運用チーム |

### アドホック アクティビティ

ヒント

Office 365のMicrosoft Defenderの電子メール メッセージを調査する方法の概要については、この短いビデオ「https://youtu.be/5hA7VfaMvqs」をチェックします。

#### 電子メールの手動調査と削除

必要に応じて、次のアクティビティを使用して、悪意のあるメールを手動で調査および削除します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| ユーザーの要求に基づいて、https://security.microsoft.com/threatexplorerの Threat エクスプローラー で不適切なメールを調査して削除します。 | アドホック | 脅威エクスプローラーの **調査のトリガー** アクションを使用して、過去 30 日間のすべての Email で自動調査と応答プレイブックを開始します。 調査を手動でトリガーすると、次のような時間と労力が一元的に節約されます。 <br>- 根本原因調査。<br>- 脅威を特定して関連付ける手順。<br>- これらの脅威を軽減するための推奨アクション。<br><br> 詳細については、「[例: ユーザーが報告したフィッシング メッセージが調査プレイブックを起動する」を](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples#example-a-security-administrator-triggers-an-investigation-from-threat-explorer)参照してください。  または、Threat エクスプローラー を使用して、強力な検索機能とフィルター処理機能を使用して[電子メールを手動で調査](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email)し、同じ場所から[直接手動応答アクションを実行](https://learn.microsoft.com/ja-jp/defender-office-365/remediate-malicious-email-delivered-office-365)できます。 使用可能な手動アクション: <br>- 受信トレイに移動<br>- 迷惑メールに移動する<br>- 削除済みアイテムに移動する<br>- 論理的な削除<br>- 完全削除。 | セキュリティ運用チーム |

#### 積極的に脅威を捜索する

次のアクティビティを使用して、Defender for Office 365 ツール全体で脅威を事前に検出します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| 脅威に対する定期的でプロアクティブなハンティング: <br>- https://security.microsoft.com/threatexplorer<br>- https://security.microsoft.com/v2/advanced-hunting<br><br>. | アドホック | [脅威のエクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)と[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使用して脅威を検索します。 | セキュリティ運用チーム  脅威ハンティング チーム |
| ハンティング クエリを共有する。 | アドホック | 頻繁に使用される便利なクエリをセキュリティ チーム内で積極的に共有し、手動による脅威の検出と修復を迅速化します。  高度なハンティング [で脅威トラッカー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-trackers) と [共有クエリを](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-shared-queries)使用します。 | セキュリティ運用チーム  脅威ハンティング チーム |
| https://security.microsoft.com/custom_detectionでカスタム検出ルールを作成します。 | アドホック | 高度なハンティングのDefender for Office 365 データに基づいて、イベント、パターン、脅威を事前に監視する[カスタム検出ルールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)します。 検出ルールには、一致する条件に基づいてアラートを生成する高度なハンティング クエリが含まれています。 | セキュリティ運用チーム  脅威ハンティング チーム |

#### Defender for Office 365 のポリシーの構成を確認する

組織のセキュリティ体制を維持するために、次のポリシー構成アクティビティを確認します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| https://security.microsoft.com/configurationAnalyzerで、Office 365 ポリシーの Defender の構成を確認します。 | アドホック  毎月 | [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して、既存のポリシー設定を[、Office 365の Defender の推奨Standardまたは Strict 値と](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)比較します。 構成アナライザーは、organizationのセキュリティ体制を低下する可能性がある偶発的または悪意のある変更を識別します。  または、PowerShell ベースの [ORCA ツール](https://aka.ms/getorca)を使用することもできます。 | セキュリティ管理  メッセージング チーム |
| https://security.microsoft.com/reports/TPSMessageOverrideReportATPで Defender for Office 365での検出のオーバーライドを確認する | アドホック  毎月 | &gt;で、**システム オーバーライド別にデータを表示理由ビュー別のグラフの内訳**を使用して、フィッシングとして検出されたものの、ポリシーまたはユーザーのオーバーライド設定により配信されたメールを確認します。  悪意があると判断されたメールの配信を回避するために、オーバーライドを積極的に調査、削除、または微調整します。 | セキュリティ管理  メッセージング チーム |

#### なりすましと偽装の検出を確認する

スプーフィングと偽装の検出を確認し、必要に応じてフィルター処理を調整するには、次のアクティビティを使用します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| **スプーフ インテリジェンスのインサイト**と**なりすまし検出のインサイト**を確認する<br>- https://security.microsoft.com/spoofintelligence<br>- https://security.microsoft.com/impersonationinsight<br><br>. | アドホック  毎月 | [なりすましインテリジェンス分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)と[偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)を使用して、なりすましと偽装の検出のフィルター処理を調整します。 | セキュリティ管理  メッセージング チーム |

#### 優先アカウント メンバーシップを確認する

優先度アカウントのメンバーシップを定期的に確認して、組織の変更に合わせて保護を維持します。

| アクティビティ | 頻度 | 説明 | ペルソナ |
| --- | --- | --- | --- |
| https://security.microsoft.com/securitysettings/userTagsで優先度アカウントとして定義されているユーザーを確認します。 | アドホック | [優先度アカウント](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)のメンバーシップを組織の変更に合わせて最新の状態に保ち、これらのユーザーに次の利点を得ます。 <br>- レポートの可視性の向上。<br>- インシデントとアラートのフィルター処理。<br>- エグゼクティブ メール フロー パターン (優先アカウント保護) に合わせて調整されたヒューリスティック。<br><br> 他のユーザー向けにカスタム[user tags](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)を使用して取得します: <br>- レポートの可視性の向上。<br>- インシデントとアラートのフィルター処理。 | セキュリティ運用チーム |

### 付録: Defender for Office 365 ツール、アクセス許可、SIEM/SOAR 統合

#### Office 365ツールとプロセスのMicrosoft Defenderについて説明します

セキュリティ運用と対応チーム メンバーは、Defender for Office 365 ツールと機能を既存の調査と対応プロセスに統合する必要があります。 新しいツールと機能については時間がかかる場合がありますが、オンボーディング プロセスの重要な部分です。 SecOps とメール セキュリティ チーム メンバーが Defender for Office 365について学習する最も簡単な方法は、https://aka.ms/mdoninjaの Ninja トレーニング コンテンツの一部として利用できるトレーニング コンテンツを使用することです。

Ninja のトレーニング コンテンツは、レベルごとに複数のモジュールを持つさまざまな知識レベル (基礎、中級、上級) 用に構成されています。

特定のタスクの短いビデオは、[Office 365 YouTube チャンネルのMicrosoft Defender](https://www.youtube.com/playlist?list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf)でも利用できます。

#### Office 365アクティビティとタスクに対する Defender のアクセス許可

Microsoft Defender ポータルと PowerShell で Defender for Office 365を管理するためのアクセス許可は、ロールベースのアクセス制御 (RBAC) アクセス許可モデルに基づいています。 RBAC は、ほとんどの Microsoft 365 サービスで使用されているのと同じアクセス許可モデルです。 詳細については、「[Microsoft Defender ポータルのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)」を参照してください。

注:

Microsoft Entra IDのPrivileged Identity Management (PIM) は、SecOps 担当者に必要なアクセス許可を割り当てる方法でもあります。 詳細については、[Privileged Identity Management (PIM) と、Office 365のMicrosoft Defenderで使用する理由に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/pim-in-mdo-configure)参照してください。

Defender for Office 365では、次のアクセス許可 (ロールとロール グループ) を使用でき、セキュリティ チーム メンバーへのアクセスを許可するために使用できます。

- **Microsoft Defender統合ロールベースのアクセス制御 (RBAC)**: 管理者がさまざまなセキュリティ ソリューションにわたってユーザーのアクセス許可を制御するための 1 つの中央の場所を提供する 1 つのアクセス許可管理エクスペリエンス。 詳細については、「[Microsoft Defender の統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。 Defender for Office 365固有のアクセス許可については、「[Defender for Office 365の統合 RBAC アクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/defender-office-365-unified-rbac-permissions)」を参照してください。 詳細な構成については、「[Defender for Office 365の統合 RBAC を構成する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/configure-unified-rbac-defender-office-365)」を参照してください。

    - *電子メールと Teams メッセージ ヘッダーの読み取りアクセス*: **セキュリティ操作/未加工データ (電子メール & コラボレーション)/Email &コラボレーション メタデータ (読み取り)**。
    - *電子メール メッセージのプレビューとダウンロード*: **セキュリティ操作/生データ (電子メール & コラボレーション)/Email &コラボレーション コンテンツ (読み取り)**。
    - *悪意のあるメールを修復*する: **セキュリティ操作/セキュリティ データ/Email &コラボレーションの高度なアクション (管理)**。
- **Microsoft Entra ID**: Defender for Office 365を含*むすべての Microsoft* 365 サービスにアクセス許可を割り当てる一元化されたロール。 Microsoft Defender ポータルでは、Microsoft Entraロールと割り当てられたユーザーを表示できますが、直接管理することはできません。 代わりに、[https://aad.portal.azure.com/#view/Microsoft_AAD_IAM/RolesManagementMenuBlade/~/AllRoles/adminUnitObjectId//resourceScope/%2F](https://aad.portal.azure.com/#view/Microsoft_AAD_IAM/RolesManagementMenuBlade/%7E/AllRoles/adminUnitObjectId//resourceScope/%2F)でMicrosoft Entraロールとメンバーを管理します。 セキュリティ チームで使用される最も頻繁なロールは次のとおりです。

    - **[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)**
    - **[セキュリティ リーダー](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader)**
- **Exchange Online**と**Email &コラボレーション**: Office 365のMicrosoft Defenderに固有のアクセス許可を付与するロールとロール グループ。 次のロールはMicrosoft Entra IDでは使用できませんが、セキュリティ チームにとって重要な場合があります。

    - **プレビュー** 役割(**メールおよびコラボレーション**):調査活動の一環としてメールのプレビューやダウンロードが必要なチームメンバーにこの役割を割り当てます。 ユーザーは、[Threat エクスプローラー (エクスプローラー) またはリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#about-threat-explorer-and-real-time-detections-in-microsoft-defender-for-office-365)と[Emailエンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)を使用して、クラウド メールボックスから電子メール メッセージをプレビューおよびダウンロードできます。

        既定では、 **プレビュー** ロールは次の役割グループにのみ割り当てられます。

        - データ調査員
        - eDiscovery マネージャー

        これらの役割グループにユーザーを追加することも、[プレビュー](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal) ロールが割り当てられた**新しいロール グループを作成**して、カスタム ロール グループにユーザーを追加することもできます。
    - **検索およびパージ** の役割(**メールおよびコラボレーション**):AIRの推奨により悪意のあるメッセージの削除を承認するか、Threat Explorerのようなハンティング体験でメッセージに対して手動で対応を行います。

        既定では、 **Search ロールと Purge** ロールは次のロール グループにのみ割り当てられます。

        - データ調査員
        - 組織の管理

        これらの役割グループにユーザーを追加することも、[検索ロールと消去](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)ロールが割り当てられた**新しい役割グループを作成**し、ユーザーをカスタム ロール グループに追加することもできます。
    - **テナント許可ブロックリストマネージャー**(**Exchange Online**):[テナント許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)内の許可およびブロックエントリを管理します。 URL、ファイル (ファイル ハッシュを使用) または送信者をブロックすることは、配信された悪意のあるメールを調査するときに実行する便利な応答アクションです。

        既定では、このロールはMicrosoft Entra IDではなく**、Exchange Onlineの Security Operator ロール グループ**にのみ割り当てられます。 **[Microsoft Entra IDの Security Operator ロールの](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-operator)**メンバーシップでは、テナント許可/ブロック リストのエントリを管理*することはできません*。

        Microsoft Entra IDの**セキュリティ管理者**または**組織の管理**ロールのメンバー、またはExchange Online内の対応するロール グループ*のメンバーは*、テナント許可/ブロック リストのエントリを管理できます。

#### SIEM/SOAR 統合

Defender for Office 365は、プログラムによる API のセットを介してそのデータの大部分を公開します。 これらの API は、ワークフローを自動化し、Defender for Office 365機能を最大限に活用するのに役立ちます。 データは[Microsoft Defender API を](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview)介して使用でき、Defender for Office 365を既存の SIEM/SOAR ソリューションに統合するために使用できます。

- [インシデント API](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident): Defender for Office 365アラートと自動調査は、Microsoft Defenderのインシデントのアクティブな部分です。 セキュリティ チームは、攻撃範囲全体と影響を受けたすべての資産をグループ化することで、重要な点に集中できます。
- [イベント ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api): リアルタイムのイベントとアラートを、発生した場合に 1 つのデータ ストリームに配信できます。 Defender for Office 365でサポートされているイベントの種類は次のとおりです。

    - [EmailAttachmentInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailattachmentinfo-table)
    - [EmailEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailevents-table)
    - [EmailPostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailpostdeliveryevents-table)
    - [EmailUrlInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailurlinfo-table)

    イベントには、過去 30 日間のすべての電子メール (組織内メッセージを含む) の処理からのデータが含まれます。
- [高度なハンティング API](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting): 製品間の脅威ハンティングを許可します。
- [Threat Assessment API](https://learn.microsoft.com/ja-jp/graph/api/resources/threatassessment-api-overview): スパム、フィッシング URL、またはマルウェアの添付ファイルを Microsoft に直接報告するために使用できます。

Defender for Office 365 インシデントと生データをMicrosoft Sentinelに接続するには、[Microsoft Defender XDR (M365D) コネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender?tabs=MDO)を使用します

次の "Hello World" の例を使用して、Microsoft Defender API への API アクセスをテストできます: [Microsoft Defender XDR REST API の Hello World](https://learn.microsoft.com/ja-jp/defender-xdr/api-hello-world)。

SIEM ツールの統合の詳細については、「SIEM [ツールとMicrosoft Defender XDRの統合](https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender)」を参照してください。

### Defender for Office 365で誤検知と偽陰性に対処する

ユーザーが報告したメッセージと電子メール メッセージの管理者からの送信は、機械学習検出システムにとって重要な肯定的な強化シグナルです。 報告は、攻撃を確認し、トリアージし、迅速に把握して、被害を軽減するのに役立ちます。 誤検知と検知漏れを積極的に報告することは、検出時に誤りが発生した場合に Defender for Office 365 にフィードバックを提供するための重要な取り組みです。

組織には、ユーザーが報告したメッセージを構成するための複数のオプションがあります。 構成によっては、ユーザーが Microsoft に誤検知または偽陰性を送信するときに、セキュリティ チームがより積極的に関与する場合があります。

- ユーザーが報告した設定が次のいずれかの設定で構成されている場合、 [ユーザーが報告した](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox) メッセージは分析のために Microsoft に送信されます。

    - **報告されたメッセージの送信先**: **Microsoft のみ**。
    - **報告されたメッセージを** **Microsoft と自分のレポート メールボックスに送信します**。

    セキュリティ チームのメンバーは、運用チームがユーザーによって報告されなかった誤検知または偽陰性を検出したときに、アドホック [管理者の申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) を行う必要があります。
- ユーザーが報告したメッセージが、organizationのメールボックスにのみメッセージを送信するように構成されている場合、セキュリティ チームは、管理者の申請を介して、ユーザーから報告された誤検知と偽陰性を Microsoft に積極的に送信する必要があります。

ユーザーがメッセージをフィッシングとして報告すると、Defender for Office 365によってアラートが生成され、アラートによって AIR プレイブックがトリガーされます。 インシデント ロジックは、この情報を可能な限り他のアラートやイベントに関連付けます。 この情報の統合は、セキュリティ チームがユーザーから報告されたメッセージのトリアージ、調査、応答に役立ちます。

ヒント

Defender for Office 365 Plan 2 とSecurity Copilotを持つ組織では、[フィッシングトリアージ エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)は、ユーザーが報告したフィッシングメールを大規模に自律的にトリアージして分類し、反復的な調査作業を減らし、対応を加速させることができます。

サービスの申請パイプラインは、ユーザー レポート メッセージと管理者がメッセージを送信するときに、緊密に統合されたプロセスに従います。 通常、このプロセスには次のものが含まれます。

- ノイズリダクション。
- 自動トリアージ。
- セキュリティ アナリストと人間が提携する機械学習ベースのソリューションによる採点。

詳細については、「[Office 365 ブログのMicrosoft Defender - Defender for Office 365で電子メールを報告する」を](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/reporting-an-email-in-microsoft-defender-for-office-365/2870231)参照してください。

セキュリティ チーム メンバーは、https://security.microsoft.comのMicrosoft Defender ポータルで複数の場所から申請を行うことができます。

- [管理者による送信](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin): Microsoft に疑わしいスパム、フィッシング、URL、ファイルを送信するには、**送信**ページを使用します。
- 次のいずれかのメッセージ アクションを使用して、Threat エクスプローラーから直接アクセスします。

    - クリーンの報告
    - フィッシング詐欺の報告
    - マルウェアの報告
    - スパムを報告する

    一括送信を実行するには、最大 10 個のメッセージを選択できます。 これらのメソッドを使用して作成された管理申請は、[**申請**] ページの各タブに表示されます。

偽陰性の短期的な軽減策として、セキュリティ チームは、ファイル、URL、ドメインまたはメール アドレスのブロック エントリを [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)で直接管理できます。

誤検知の短期的な軽減策として、セキュリティ チームは、テナント許可/ブロック リストでドメインとメール アドレスの許可エントリを直接管理することはできません。 代わりに、 [管理者の申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) を使用して、電子メール メッセージを誤検知として報告する必要があります。 手順については、「 [Microsoft に適切なメールを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)」を参照してください。

Defender for Office 365での[検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)では、潜在的に危険なメッセージや不要なメッセージやファイルが保持されます。 セキュリティ チームは、すべてのユーザーのすべての種類の検疫済みメッセージを表示、解放、削除できます。 この機能を使用すると、誤検知メッセージまたはファイルが検疫されたときに、セキュリティ チームが効果的に対応できます。

### Microsoft 以外のレポート ツールと Defender for Office 365 ユーザーが報告したメッセージを統合する

organizationが、ユーザーが疑わしいメールを内部的に報告できる Microsoft 以外のレポート ツールを使用している場合は、このツールを Defender for Office 365のユーザーが報告したメッセージ機能と統合できます。 Microsoft以外のレポート ツールとDefender for Office 365ユーザーから報告されたメッセージ機能を統合すると、セキュリティ チームには次の利点があります。

- Defender for Office 365の AIR 機能との統合。
- 簡略化されたトリアージ。
- 調査と応答時間の短縮。

ユーザーが報告したメッセージが送信されるレポート メールボックスを、のMicrosoft Defender ポータルの [https://security.microsoft.com/securitysettings/userSubmission] ページで指定します。 詳細については、「 [ユーザーが報告した設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。

注:

- レポート メールボックスは、Exchange Online メールボックスである必要があります。
- Microsoft 以外のレポート ツールでは、報告対象の元のメッセージを、報告用メールボックスに送信するメッセージに非圧縮の .EML または .MSG 添付ファイルとして含める必要があります（元のメッセージをそのまま報告用メールボックスに転送するだけではありません）。 詳細については、「 [Microsoft 以外のレポート ツールのメッセージ送信形式](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#message-submission-format-for-non-microsoft-reporting-tools)」を参照してください。
- レポート メールボックスには、フィルター処理や変更を行わずに不適切なメッセージを配信できるようにするための特定の前提条件が必要です。 詳細については、「 [レポート メールボックスの構成要件](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#configuration-requirements-for-the-reporting-mailbox)」を参照してください。
- [Defender for Office 365 Plan 2 の攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)では、Microsoft 以外のツールによって報告されたシミュレーション メッセージは、攻撃シミュレーション レポートにはキャプチャされません。

ユーザーが報告したメッセージがレポート メールボックスに到着すると、Defender for Office 365は、**ユーザーがマルウェアまたはフィッシングとして報告Email**という名前のアラートを自動的に生成します。 **ユーザーがマルウェアまたはフィッシングのアラートとして報告した電子メール**は、[AIR プレイブック](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples#example-a-user-reported-phishing-message-launches-an-investigation-playbook)を起動します。 プレイブックでは、一連の自動調査手順が実行されます。

- 指定したメールに関するデータを収集します。
- そのメールに関連する脅威と *エンティティ* (ファイル、URL、受信者など) に関するデータを収集します。
- 調査結果に基づいて、SecOps チームに推奨されるアクションを提供します。

マルウェアまたはフィッシングのアラート、自動調査、および推奨されるアクション**としてユーザーによって報告された電子メール**は、Microsoft Defenderのインシデントに自動的に関連付けられます。 アラート、自動調査、推奨されるアクションをインシデントに関連付けると、セキュリティ チームのトリアージと対応プロセスがさらに簡略化されます。 複数のユーザーが同じメッセージまたは類似のメッセージを報告する場合、すべてのユーザーとメッセージが同じインシデントに関連付けられます。

Defender for Office 365のアラートと調査のデータは、他のMicrosoft Defender製品のアラートや調査と自動的に比較されます。

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender for Identity

リレーションシップが検出された場合、システムは攻撃全体を可視化するインシデントを作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-sec-ops-manage-incidents-and-alerts"} -->
## Microsoft Defender XDRで Defender for Office 365からインシデントとアラートを管理する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts
- Summary: SecOps 担当者は、Microsoft Defender XDRの Incidents キューを使用して、Office 365のMicrosoft Defenderでインシデントを管理する方法を学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Defender ポータルの[インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)は、関連付けられたアラートと、攻撃の完全なストーリーを定義する関連データのコレクションです。 Defender for Office 365 の[アラート](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#default-alert-policies)、[自動調査と対応 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#the-overall-flow-of-air)、および調査の結果は、にある Microsoft Defender ポータルのhttps://security.microsoft.com/incidentsページでネイティブに統合され、関連付けられています。 このページを*インシデント*キューと呼びます。

アラートは、悪意のあるアクティビティや疑わしいアクティビティがエンティティ (メール、ユーザー、メールボックスなど) に影響を与える場合に作成されます。 アラートは、進行中または完了した攻撃に関する貴重な分析情報を提供します。 ただし、進行中の攻撃は複数のエンティティに影響を与える可能性があり、その結果、異なるソースから複数のアラートが発生する可能性があります。 一部の組み込みアラートでは、AIR プレイブックが自動的にトリガーされます。 これらのプレイブックでは、一連の調査手順を実行して、影響を受ける他のエンティティや疑わしいアクティビティを探します。

この短いビデオでは、Microsoft Defender ポータルでOffice 365アラートのMicrosoft Defenderを管理する方法について説明します。

Defender for Office 365アラート、調査、およびそのデータは自動的に関連付けられます。 リレーションシップが決定されると、システムはインシデントを作成して、セキュリティ チームに攻撃全体を可視化します。 インシデントは、静的イベントを表すだけではありません。これらは、時間の経過と同時に発生する攻撃ストーリーを表します。 攻撃が進行すると、新しい Defender for Office 365 アラート、AIR 調査、およびそれらのデータが既存のインシデントに継続的に追加されます。

SecOps チームは、https://security.microsoft.com/incidentsのインシデント キューで Defender for Office 365からのインシデントとアラートを管理することを強くお勧めします。 この方法には、次の利点があります。

- [管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents)の複数のオプション:

    - 優先 順位 付け
    - フィルター処理
    - 分類
    - タグ管理

    インシデントをキューから直接受け取るか、他のユーザーに割り当てることができます。 コメントとコメント履歴は、進行状況の追跡に役立ちます。
- 攻撃がMicrosoft Defender^\*^によって保護されている他のワークロードに影響を与える場合、関連するアラート、調査、およびそれらのデータも同じインシデントに関連付けられます。

    ^\*^Microsoft Defender for Endpoint、Microsoft Defender for Identity、およびMicrosoft Defender for Cloud Apps。
- ロジックはシステムによって提供されるため、複雑な相関ロジックは必要ありません。
- 相関ロジックがニーズを完全に満たしていない場合は、既存のインシデントにアラートを追加するか、新しいインシデントを作成できます。
- 関連する Defender for Office 365 のアラート、AIR 調査、および調査で保留中のアクションは、自動的にインシデントに追加されます。
- AIR 調査で脅威が検出されない場合、システムは関連するアラートを自動的に解決します。インシデント内のすべてのアラートが解決されると、インシデントの状態も **[解決済み**] に変わります。
- 関連する証拠と対応アクションは、インシデントの [ **証拠と応答** ] タブで自動的に集計されます。
- セキュリティ チーム メンバーは、インシデントから直接対応アクションを実行できます。 たとえば、メールボックス内のメールを論理削除したり、メールボックスから不審な受信トレイのルールを削除したりすることができます。
- 推奨されるメール アクションは、悪意のあるメールの最新の配信場所がクラウド メールボックスである場合にのみ作成されます。
- 保留中の電子メール アクションは、最新の配信場所に基づいて更新されます。 電子メールが手動アクションによって既に修復されている場合は、その状態が反映されます。
- 推奨されるアクションは、最も重要な脅威と判断された電子メール クラスターと電子メール クラスターに対してのみ作成されます。

    - マルウェア
    - 高確度のフィッシング
    - 悪意のある URL
    - 悪意のあるファイル

注:

Defender ポータルには、個々の証拠項目を一覧表示する代わりに、Defender for Office 365の 1 つの証拠クラスターが表示されます。

のMicrosoft Defender ポータルの [https://security.microsoft.com/incidents] ページでインシデントを管理します。

[Image: Microsoft Defender ポータルの [インシデント] ページ。]

[Image: Microsoft Defender ポータルの [インシデント] ページの詳細ポップアップ。]

[Image: Microsoft Defender ポータルの [インシデント] ページのフィルター フライアウト。]

[Image: Microsoft Defender ポータルのインシデントの詳細の [概要] タブ。]

[Image: Microsoft Defender ポータルのインシデントの詳細の [証拠とアラート] タブ。]

のMicrosoft Sentinelの [https://portal.azure.com/#blade/HubsExtension/BrowseResource/resourceType/microsoft.securityinsightsarg%2Fsentinel] ページでインシデントを管理します。

[Image: Microsoft Sentinelの [インシデント] ページ。]

[Image: Microsoft Sentinelのインシデントの詳細ページ。]

### 実行する応答アクション

セキュリティ チームは、Defender for Office 365 ツールを使用して、電子メールに対してさまざまな応答アクションを実行できます。

- メッセージは削除できますが、電子メールで次のアクションを実行することもできます。

    - 受信トレイに移動
    - 迷惑メールに移動する
    - 削除済みアイテムに移動する
    - 論理的な削除
    - 完全削除。

    これらのアクションは、次の場所から実行できます。

    - [インシデント**] ページの**インシデントの詳細にある [**証拠と応答**] タブhttps://security.microsoft.com/incidents (推奨)。
    - のhttps://security.microsoft.com/threatexplorer。
    - 統合された**Action center** (https://security.microsoft.com/action-center/pending)。
- 脅威エクスプローラーの**調査のトリガー** アクションを使用することで、任意のメールメッセージに対して AIR プレイブックを手動で開始することができます。
- [Threat エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) または[管理者の申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)を使用して、誤検知または偽陰性の検出を Microsoft に直接報告できます。
- [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)を使用して、検出されない悪意のあるファイル、URL、または送信者をブロックできます。

Defender for Office 365のアクションはハンティング エクスペリエンスにシームレスに統合され、アクションの履歴は、の統合された**アクション センター**の [https://security.microsoft.com/action-center/history] タブに表示されます。

アクションを実行する最も効果的な方法は、Microsoft Defender XDRの Incidents と組み込みの統合を使用することです。 Defender for Office 365の AIR によって推奨されたアクションは、Microsoft Defender XDRのインシデントの [\[証拠と対応](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#evidence-and-response)] タブで承認できます。 このタックアクションの方法は、次の理由で推奨されます。

- 完全な攻撃ストーリーを調査します。
- Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Cloud Appsなど、他のワークロードとの組み込みの相関関係の恩恵を受けることができます。
- 1 か所からメールに対してアクションを実行します。

手動調査またはハンティング アクティビティの結果に基づいて、電子メールに対してアクションを実行します。 [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用すると、セキュリティ チーム メンバーは、クラウド メールボックスにまだ存在する可能性があるメール メッセージに対してアクションを実行できます。 ユーザーは、organization内のユーザー間で送信された組織内のメッセージに対してアクションを実行できます。 脅威エクスプローラーデータは過去 30 日間使用できます。

この短いビデオでは、Microsoft Defender ポータルが Defender for Office 365 などのさまざまな検出ソースからのアラートをインシデントに組み合わせる方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-support-teams-about"} -->
## Microsoft TeamsのOffice 365サポートに関するMicrosoft Defender - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about
- Summary: 管理者は、Office 365のMicrosoft DefenderのMicrosoft Teams機能について学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Teamsのようなコラボレーションツールの利用が増加するにつれて、Teamsのメッセージや通話、会議における悪意ある活動の可能性も高まっています。 この記事では、Microsoft TeamsのOffice 365保護機能の Microsoft 365 とMicrosoft Defenderについて説明します。

Microsoft 365 のMicrosoft Teamsのすべてのライセンスには、次の組み込み保護が含まれています。

- [SharePoint、SharePoint Embedded、OneDrive、Microsoft Teamsの組み込みのウイルス保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about)
- [Microsoft Teams外部ドメインの異常レポート](https://learn.microsoft.com/ja-jp/microsoftteams/teams-analytics-and-reports/external-domain-anomalies-report)。
- **Teams メッセージのほぼリアルタイムの URL 保護: Teams メッセージ**内の既知の悪意のある URL が警告と共に配信されます。 配信から最大 48 時間後に悪意のある URL が含まれていることが検出されたメッセージにも警告が表示されます。 この警告は、(マルウェアや高信頼フィッシングだけでなく) すべての URL 判定に対して、内部および外部のチャットとチャネルのメッセージに追加されます。

    [Image: URL 警告が表示されたMicrosoft Teams メッセージを示すスクリーンショット。]

Microsoft Defender for Office 365 プラン 1には、次の追加の Teams 保護機能が用意されています。

- [Microsoft Teams 向け Safe Links](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#safe-links-settings-for-microsoft-teams) および [SharePoint、OneDrive、Microsoft Teams 向け Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) による、Teams メッセージ内の URL とファイルに対するクリック時の保護。
- テナント許可ブロックリストを使用して、Teams 内の [ドメインとアドレス](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-teams-domains-configure)、 [URL](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure) 、 [ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-files-configure) を許可/ブロックします。
- **Teams の 0 時間自動保護 (ZAP)**: ZAP は、配信後に迷惑メール Email フォルダーまたは検疫にメッセージを移動することで、スパム、フィッシング、マルウェアのメッセージを検出して中和する既存の電子メール保護機能です。

    Teams 用 ZAP は、内部 Teams チャットまたはチャネル内のメッセージを検疫します。これは、マルウェアまたは高信頼のフィッシングである可能性があります。 詳細については、 [Microsoft Teamsの「ゼロ時間自動消去 (ZAP)」](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams)を参照してください。

    Teams 保護用に ZAP を構成する手順については、次のセクションを参照してください。
- **検疫中の Teams メッセージ**: 既定では、管理者のみが、ZAP for Teams によって検疫された Teams メッセージを管理できます。 これは、マルウェアまたは高信頼フィッシングとして識別される電子メール メッセージの既定の制限と同じです。 詳細については、「 [検疫された Teams メッセージを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#use-the-microsoft-defender-portal-to-manage-microsoft-teams-quarantined-messages)」を参照してください。
- **Teams メッセージ エンティティ パネル**: 直ちに SecOps レビューを行うために、すべての Teams メッセージ メタデータを格納する 1 つの場所。 Teams のチャット、グループチャット、会議チャット、その他のチャネルから発生する脅威は、評価が完了次第、1 か所で確認できます。 詳細については、 [Teams メッセージ エンティティ パネルを](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel)参照してください。
- **Teams のアイテムを報告**: ユーザーは Teams のメッセージ、通話、会議、または会議参加者を悪意のあるものまたは悪意のないものとして報告できます。 [Teamsのユーザーレポート設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-teams#user-reporting-settings-for-teams-items)によって、レポートされたアイテムは指定されたレポートメールボックス、Microsoft、またはその両方に送られます。

Microsoft 365 E5と Defender for Office 365 プラン 2 では、攻撃チェーンを中断するように設計された一連の追加機能で Teams 保護が拡張されます。

- **Teams チャットからユーザーを削除**する: 悪意のある攻撃を修復するには、 [Teams メッセージ エンティティ パネル](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel#remove-users-from-teams-chats-in-the-teams-message-entity-panel)から直接チーム チャットからユーザーを削除できます。
- **URL を使用した Teams メッセージのハンティング**: [MessageEvents、MessagePostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageevents-table)、[MessageURLInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messagepostdeliveryevents-table) の 3 つの新しい高度なハンティング テーブルで URL を含む Teams メッセージ[を](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageurlinfo-table)検索できます。
- **Teams通話や会議でのハンティング**:[CallActivityEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-callactivityevents-table)の高度なハンティングテーブルを使って、Microsoft Teamsの通話や会議中に行われた活動を探すことができます。

これらの機能を次の表にまとめます。

| 機能 | すべてのチームライセンス | Office 365 用ディフェンダープラン 1 | Office 365 用ディフェンダープラン 2 |
| --- | --- | --- | --- |
| 組み込みのウイルス保護 (SharePoint、OneDrive、Teams) |  |  |  |
| Microsoft Teams の外部ドメイン異常レポート |  |  |  |
| ほぼリアルタイムの URL 警告 (配信後最大 48 時間) |  |  |  |
| 安全なリンク (クリック時 URL 保護) |  |  |  |
| 安全な添付ファイル (クリック時のファイル保護) |  |  |  |
| テナント許可/ブロック リスト (ドメイン、URL、ファイル) |  |  |  |
| Teams 向けゼロアワー自動削除 (ZAP) |  |  |  |
| 検疫中の Teams メッセージ (管理者が管理) |  |  |  |
| Teams メッセージのエンティティ パネル |  |  |  |
| Teams通話エンティティ パネル |  |  |  |
| ユーザーが報告したTeams項目(メッセージ、通話、会議、会議参加者) |  |  |  |
| Teams チャットからユーザーを削除する (管理者の修復) |  |  |  |
| Teams メッセージに対する高度なハンティング |  |  |  |
| Teams の通話や会議での高度なハンティング機能 |  |  |  |

### Defender for Office 365 で Teams の ZAP 保護を構成する

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**設定**&gt;**電子メールとコラボレーション**&gt;**Microsoft Teams 保護** に移動します。 または、 **Microsoft Teams保護** ページに直接移動するには、 https://security.microsoft.com/securitysettings/teamsProtectionPolicyを使用します。
2. **Microsoft Teams保護** ページで、**ゼロ アワー自動消去 (ZAP)** セクションのトグルを確認します。

    - **Teams の ZAP を有効にする**: トグルが **オン** になっていることを確認します。
    - **Teams の ZAP をオフにする**: トグルを **オフ** にスライドします。
3. トグルが **[オン** ] の場合は、ページの残りの設定を使用して、Teams 保護の ZAP をカスタマイズします。

    - **[検疫ポリシー** ] セクション: 既存の検疫ポリシーを選択して、ZAP for Teams 保護によって検疫されたメッセージに対して **マルウェア** または **高信頼フィッシング**として使用できます。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

        注:

        現在、検疫された Teams メッセージは管理者のみが使用でき、ユーザーは検疫通知を受け取りません (AdminOnlyAccess 検疫ポリシーが使用されています)。
    - **[これらの参加者を除外** する] セクション: Teams 保護のために ZAP から除外する **ユーザー**、 **グループ**、または **ドメイン** を指定します。 除外は、メッセージ*の送信者*ではなく、メッセージ*受信者*にとって重要です。 詳細については、 [Microsoft Teamsの「ゼロ時間自動消去 (ZAP)」](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams)を参照してください。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値 **のいずれかに** 一致する場合、ZAP for Teams 保護は適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値 **のいずれかに** 一致する場合、ZAP for Teams 保護は適用されません。
4. **Microsoft Teams 保護** ページでの作業が完了したら、**保存** を選択します。

[Image: Microsoft Teamsのポリシー設定を示す画像。]

#### Exchange Online PowerShell を使用して Teams 保護のために ZAP を構成する

[Exchange Online PowerShell を](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)使用してMICROSOFT TEAMSの ZAP を構成する場合は、次のコマンドレットが含まれます。

- Teams 保護ポリシー (**\*-TeamsProtectionPolicy** コマンドレット) は、Teams の ZAP のオンとオフを切り替え、マルウェアと高信頼のフィッシング検出に使用する検疫ポリシーを指定します。
- Teams 保護ポリシー規則 (**\*-TeamsProtectionPolicyRule** コマンドレット) は、Teams 保護ポリシーを識別し、Teams 保護 (ユーザー、グループ、またはドメイン) の ZAP の例外を指定します。

**注**:

- 組織には Teams の保護ポリシーが 1 つしかありません。 既定では、そのポリシーの名前は Teams Protection ポリシーです。
- **New-TeamsProtectionPolicy** コマンドレットの使用は、organizationに Teams 保護ポリシーがない場合にのみ意味があります (**Get-TeamsProtectionPolicy** コマンドレットは何も返しません)。 コマンドレットはエラーなしで実行できますが、既に存在する場合は新しい Teams 保護ポリシーは作成されません。
- 既存の Teams 保護ポリシーまたは Teams 保護ポリシールールを削除することはできません ( **Remove-TeamsProtectionPolicy** または **Remove-TeamsProtectionPolicyRule** コマンドレットはありません)。
- 既定では、**Get-TeamsProtectionPolicyRule** コマンドレットによって返される Teams 保護ポリシー規則という名前の Teams 保護ポリシー 規則がorganizationに存在します。 Defender ポータルまたは **Set-TeamsProtectionPolicyRule** コマンドレットを使用して、Teams の ZAP の検疫ポリシーまたは例外を変更できます。

##### PowerShell を使用して Teams 保護ポリシーと Teams 保護ポリシールールを表示する

Teams 保護ポリシーと Teams 保護ポリシールールの重要な値を表示するには、次のコマンドを実行します。

```powershell
Get-TeamsProtectionPolicy | Format-List Name,ZapEnabled,HighConfidencePhishQuarantineTag,MalwareQuarantineTag

Get-TeamsProtectionPolicyRule | Format-List Name,TeamsProtectionPolicy,ExceptIfSentTo,ExceptIfSentToMemberOf,ExceptIfRecipientDomainIs
```

構文とパラメーターの詳細については、「 [Get-TeamsProtectionPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-teamsprotectionpolicy) 」と「 [Get-TeamsProtectionPolicyRule」を参照](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-teamsprotectionpolicyrule)してください。

##### PowerShell を使用して Teams 保護ポリシーを変更する

Teams 保護ポリシーを変更するには、次の構文を使用します。

```powershell
Set-TeamsProtectionPolicy -Identity "Teams Protection Policy" [-ZapEnabled <$true | $false>] [-HighConfidencePhishQuarantineTag "<QuarantinePolicyName>"] [-MalwareQuarantineTag "<QuarantinePolicyName>"]
```

この例では、Teams の ZAP を有効にし、信頼度の高いフィッシング検出に使用される検疫ポリシーを変更します。

```powershell
Set-TeamsProtectionPolicy -Identity "Teams Protection Policy" -ZapEnabled $true -HighConfidencePhishQuarantineTag AdminOnlyWithNotifications
```

構文とパラメーターの詳細については、「 [Set-TeamsProtectionPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-teamsprotectionpolicy)」を参照してください。

##### PowerShell を使用して Teams 保護ポリシールールを作成する

既定では、Teams の ZAP には既定の例外がないため、Teams 保護ポリシールールはありません。

新しい Teams 保護ポリシー規則を作成するには、次の構文を使用します。

```powershell
New-TeamsProtectionPolicyRule -Name "Teams Protection Policy Rule" -TeamsProtectionPolicy "Teams Protection Policy" [-ExceptIfSentTo <UserEmail1,UserEmail2,...UserEmailN>] [-ExceptIfSentToMemberOf <GroupEmail1,GroupEmail2,...GroupEmailN>] [-ExceptIfRecipientDomainIs <Domain1,Domain2,...DomainN>]
```

重要

この記事で前に説明したように、複数の例外の種類 (ユーザー、グループ、ドメイン) では、AND ではなく OR ロジックが使用されます。

この例では、Teams 保護ポリシー ルールを作成し、Research という名前のグループのメンバーを ZAP for Teams 保護から除外します。

```powershell
New-TeamsProtectionPolicyRule -Name "Teams Protection Policy Rule" -TeamsProtectionPolicy "Teams Protection Policy" -ExceptIfSentToMemberOf research@contoso.onmicrosoft.com
```

構文とパラメーターの詳細については、「 [New-TeamsProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-teamsprotectionpolicyrule)」を参照してください。

##### PowerShell を使用して Teams 保護ポリシー規則を変更する

Teams 保護ポリシールールが既に存在する場合 ( **Get-TeamsProtectionPolicyRule** コマンドレットが出力を返す) 場合は、次の構文を使用してルールを変更します。

```powershell
Set-TeamsProtectionPolicyRule -Identity "Teams Protection Policy Rule" [-ExceptIfSentTo <UserEmailAddresses | $null>] [-ExceptIfSentToMemberOf <GroupEmailAddresses | $null>] [-ExceptIfRecipientDomainIs <Domains | $null>]
```

**注**:

- *ExceptIfSentTo*、*ExceptIfSentToMemberOf*、および *ExceptIfRecipientDomainIs* パラメーターのすべての値の追加、削除、および置換の構文については、[Set-TeamsProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-teamsprotectionpolicyrule) のパラメーターの説明を参照してください。
- *ExceptIfSentTo*、*ExceptIfSentToMemberOf*、または *ExceptIfRecipientDomainIs* パラメーターを空にするには、値`$null`を使用します。

この例では、既存の Teams 保護ポリシー ルールを変更し、research.contoso.com ドメインおよび research.contoso.net ドメインの受信者を Teams 保護の ZAP の対象から除外します。

```powershell
Set-TeamsProtectionPolicyRule -Identity "Teams Protection Policy Rule" -ExceptIfRecipientDomainIs research.contoso.com,research.contoso.net
```

構文とパラメーターの詳細については、「 [Set-TeamsProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-teamsprotectionpolicyrule)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-support-teams-quick-configure"} -->
## Office 365のMicrosoft DefenderでMicrosoft Teams保護をすばやく構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure
- Summary: Office 365にMicrosoft Defenderを使用していない管理者は、Microsoft Teamsで保護をすばやく設定する方法について説明します。

電子メール保護にOffice 365にMicrosoft Defenderを使用していない場合でも、Microsoft Teams保護に使用できます。

この記事では、Microsoft Teams 向けの Defender for Office 365 保護を有効化および構成するための簡単な手順について説明します。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR Unified role based access control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**Email & collaboration**&gt;**Defender for Office 365** のアクセス許可が **アクティブ** な場合。Defender ポータルにのみ影響し、PowerShell には影響しません）：**認可と設定/セキュリティ設定/コア セキュリティ設定 (管理)**。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) と [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - Email & collaboration のアクセス許可における**Organization Management**または**Security Administrator**ロール グループのメンバーであることと、Exchange Online のアクセス許可における**Organization Management**ロール グループのメンバーであること。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**ロールのメンバーであるユーザーには、必要なアクセス許可*に加え*、Microsoft 365 の他の機能に対するアクセス許可も付与されます。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- 新しいポリシーまたは更新されたポリシーが適用されるまで、最大 30 分かかります。
- ライセンス要件の詳細については、「[ライセンス条項](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description#licensing-terms)」を参照してください。
- Teams 統合の展開は、Defender for Office 365の全体的な展開プロセスの一部です。 詳細については、「[Defender for Office 365のパイロットと展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365)」を参照してください。
- また、ユーザーは、既定でオンになっているMicrosoft Teamsメッセージ内の既知の不適切なリンクに関するほぼリアルタイムの警告で保護されます。 詳細については、「[Microsoft Teams 向けの Microsoft Defender for Office 365 サポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)」を参照してください。

### 手順 1: Microsoft Teamsの安全な添付ファイルの統合を確認する

完全な手順については、「 [SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを有効にする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)」を参照してください。

1. Microsoft Defender ポータルで、 にある https://security.microsoft.com/safeattachmentv2 ページに移動します。
2. [ **安全な添付ファイル]** ページで、[ **グローバル設定**] を選択します。
3. 開いた **[グローバル設定**] ポップアップ**で、[SharePoint、OneDrive、Microsoft Teams でファイルを保護する] セクションに移動し、[SharePoint、OneDrive、Microsoft Teams**の **Defender for Office 365を有効にする**] が [**On]** であることを確認します。

    値が **Off** の場合は、トグルを **On** に移動し、[保存] を選択 **します**。

ヒント

- SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルをMicrosoft Teamsのみに制限することはできません。
- SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを特定のユーザーにスコープすることはできません。 全ユーザーに対して一律にオンまたはオフになります。

### 手順 2: Microsoft Teamsの安全なリンクの統合を確認する

完全な手順については、「[Microsoft Defender ポータルを使用してカスタムの安全なリンク ポリシーを変更する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure#use-the-microsoft-defender-portal-to-modify-custom-safe-links-policies)」を参照してください。

1. Microsoft Defender ポータルで、 にある https://security.microsoft.com/safelinksv2 ページに移動します。
2. [ **安全なリンク** ] ページで、次の手順を実行して、カスタム ポリシー ( **数値の優先度** のポリシー) で Teams 統合が有効になっていることを確認します。

    1. 最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、ポリシーを選択します。
    2. 表示される詳細ポップアップの [**保護設定**] セクションの **[Teams**] セクションで、[オン] の値を確認**します。安全なリンクは、ユーザーがMicrosoft Teamsのリンクをクリックしたときに既知の悪意のあるリンクの一覧を確認します。URL は書き換えされません**。

        値が **[オフ]** の場合は、[ **保護設定** ] セクションの下部にある [ **保護設定** の編集] を選択します。 開いた**URL とクリック保護の設定**フライアウトで、**Teams** セクションのチェック ボックスをオンにし、**保存** を選択してから、**閉じる** を選択します。

    カスタムの安全なリンク ポリシーに対して、これらの手順を繰り返します。

重要

Teams 統合は [組み込みの保護プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)でオンになっていますが、他の安全なリンク ポリシーは、組み込みの保護プリセット セキュリティ ポリシーよりも [優先されます](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies) ( **[安全なリンク** ] ページに表示されている順序で示されます)。 そのため、これらのポリシーで Teams 保護が有効になっていることを確認します。

### 手順 3: Defender for Office 365: Microsoft Teams のゼロ時間自動削除 (ZAP) を確認する

完全な手順については、「[Defender for Office 365 での Teams 保護の ZAP の構成」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about#configure-zap-for-teams-protection-in-defender-for-office-365)参照してください。

1. Microsoft Defender ポータルで、 にある https://security.microsoft.com/securitysettings/teamsProtectionPolicy ページに移動します。
2. **Microsoft Teams の保護** ページで、**ゼロ時間自動削除 (ZAP)** セクションのトグルが **オン** になっていることを確認します。

    値が **Off** の場合は、トグルを **On** に移動し、[保存] を選択 **します**。

ヒント

Microsoft Teamsの ZAP が有効になっている場合は、[**Microsoft Teams保護**] ページで [**これらの参加者を除外**する] を使用して、Teams 保護からユーザーを除外できます。 詳細については、「[Defender for Office 365 での Teams 保護の ZAP の構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about#configure-zap-for-teams-protection-in-defender-for-office-365)」を参照してください。

### 手順 4: Defender for Office 365: Microsoft Teamsのユーザー報告設定を構成する

完全な手順については、「 [Microsoft Teamsでユーザーが報告した設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-teams)」を参照してください。

1. Teams 管理センターで、 にある https://admin.teams.microsoft.com/one-policy/settings ページに移動します。
2. [ **設定 & ポリシー]** ページで、すべてのユーザーの **[グローバル (組織全体)] 既定の設定** タブまたは特定のユーザーのグループ **& ユーザーのカスタム ポリシー** を選択します。
3. タブで、[ **メッセージング** ] セクションに移動し、[ **メッセージング**] を選択します。 前の手順 **で [ユーザーのカスタム ポリシー] & [グループ** ] タブを選択した場合は、次のいずれかの手順を実行して特定のポリシーを編集します。

    - [ **名前** ] 列でポリシー名をクリックします。
    - **[名前**] 列以外の行内の任意の場所をクリックし、表示される [**編集]** アクションを選択します。
4. 開いたポリシーの詳細ページで、[セキュリティに**関する懸念を報告**する] トグルを見つけて、値が On であることを確認**します**。

    値が **Off** の場合は、トグルを **On** に移動し、[保存] を選択 **します**。

    [Image: Teams 管理センターのメッセージング ポリシーの [セキュリティ上の懸念を報告する] トグルのスクリーンショット。]
5. Teams 管理センターで、 にある https://admin.teams.microsoft.com/messaging/settings ページに移動します。
6. [**メッセージングの設定**] ページで、[メッセージングの**安全性**] セクションに移動し、[**不正なセキュリティ検出の報告**] トグルを見つけて、値が On であることを確認**します**。

    値が **Off** の場合は、トグルを **On** に移動し、[保存] を選択 **します**。

    [Image: Microsoft Teams管理センターの [メッセージング設定] ページの [不正なセキュリティ検出の報告] トグルのスクリーンショット。]
7. Teams 管理センターで、 にある https://admin.teams.microsoft.com/one-policy/settings/calling ページに移動します。
8. [**通話の設定**] ページで、[**全般**] セクションに移動し、[**通話の報告**] トグルを見つけて、値が On であることを確認**します**。

    値が **Off** の場合は、トグルを **On** に移動し、[保存] を選択 **します**。

    [Image: Microsoft Teams管理センターの [通話設定] ページの [通話の報告] トグルのスクリーンショット。]
9. 会議の報告のオン/オフを切り替えるには、Teams 管理センターで「**ユーザーによる会議の報告を許可**」ポリシーを設定してください。 手順については、[Teams 管理センターの「会議のユーザーによる報告をオフまたはオンにする」](https://learn.microsoft.com/ja-jp/microsoftteams/end-user-reporting-teams-meeting#turn-off-or-turn-on-user-reporting-for-meetings-in-the-teams-admin-center)をご覧ください。
10. Microsoft Defenderポータルで、**https://security.microsoft.com/securitysettings/teamsUserSubmissionのTeamsユーザー報告設定**ページにアクセスしてください。
11. **Teamsのユーザー報告設定**ページで、**Microsoft Teams**のセクションに移動し、「**Microsoft Teamsで報告された項目を監視**」が選択されているか確認してください。

選択されていない場合は、[チェック] ボックスを選択し、[保存] を選択**します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-support-teams-sec-ops-guide"} -->
## Teams 保護のセキュリティ運用ガイド - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-sec-ops-guide
- Summary: Office 365のMicrosoft DefenderでMicrosoft Teams保護を管理するための SecOps 担当者向けの規範的なプレイブック。

[Office 365のMicrosoft DefenderでMicrosoft Teams保護を構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure)したら、Teams 保護機能をセキュリティ操作 (SecOps) 応答プロセスに統合する必要があります。 このプロセスは、コラボレーション関連のセキュリティの脅威を保護、検出、対応するための高品質で信頼性の高いアプローチを確保するために重要です。

デプロイ/パイロット フェーズ中に SecOps チームが関与することで、organizationが脅威に対処する準備が整います。 Defender for Office 365 の Teams の保護機能は、既存の Defender for Office 365 および Defender SecOps のツールとワークフローにネイティブに統合されています。

もう 1 つの重要な手順は、SecOps チーム メンバーがタスクを実行するための適切なアクセス許可を持っていることを確認することです。

### ユーザーが報告した Teams アイテムを SecOps インシデント対応に統合する

ユーザーが Teams のメッセージや通話、または会議や会議参加者を悪意あるまたは無害として報告した場合、報告された項目は、[Defender for Office 365 の Teams ユーザー報告設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-teams#user-reporting-settings-for-teams-items)で定義されたとおりに、Microsoft および/または報告メールボックスに送信されます。

以下のアラートは、Teams 内の悪意のあるおよび悪意のないユーザー報告項目に対して自動的に生成され、Defender Incidents に関連付けられます。

- **セキュリティ リスクとしてユーザーによって報告された Teams メッセージ**
- **ユーザーが報告したTeamsメッセージはセキュリティリスクなし**
- **セキュリティ リスクとしてユーザーによって報告された Teams 呼び出し**
- **セキュリティ リスクではないとしてユーザーによって報告された Teams 呼び出し**

報告された会議や会議参加者は、報告された通話と同じアラートポリシーを生成します。

ヒント

現時点では、これらのアラートは自動調査と対応 (AIR) 調査を生成しません。

SecOps チーム メンバーは、Microsoft Defender ポータルまたは SIEM/SOAR 統合[のDefender インシデント キュー](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts)からトリアージと調査を開始することを強くお勧めします。

SecOpsチームのメンバーは、Defenderポータル内の以下の場所で、送信されたTeamsのメッセージ、通話、会議、会議参加者の詳細を確認できます。

- Defender XDR インシデント内の **[送信内容の表示]** アクション。
- の **送信**ページにある https://security.microsoft.com/reportsubmission?viewid=userタブ:
    - 管理者は、[ユーザーが報告した] タブから分析のために、ユーザー **が報告した** Teams メッセージを Microsoft に送信できます。 **[Teams メッセージ** ] タブのエントリは、ユーザーが報告した Teams メッセージを Microsoft に手動で送信した結果です ([ユーザーの申請を管理者の申請に変換](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#submit-user-reported-messages-to-microsoft-for-analysis)します)。
    - 管理者は、報告された Teams アイテムに **対してマークと通知** を使用して、報告したユーザーに返信メールを送信できます。

SecOps チーム メンバーは、テナント許可/ブロック リストのブロック エントリを使用して、次の侵害のインジケーターをブロックすることもできます。

- Defender for Office 365によってまだ識別されていない疑わしい URL。 [安全なリンク ポリシーでの Teams 統合が有効になっている場合、Teams の](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure#step-2-verify-safe-links-integration-for-microsoft-teams)クリック時に URL ブロック エントリが適用されます。
- SHA256 ハッシュ値を使用したファイル。

### SecOps がMicrosoft Teamsで偽陰性をプロアクティブに管理できるようにする

SecOps チーム メンバーは、脅威ハンティングまたは外部の脅威インテリジェンス フィードからの情報を使用して、偽の否定的な Teams メッセージ (不適切なメッセージが許可されている) にプロアクティブに対応できます。 この情報を使用して、脅威を事前にブロックできます。 例:

- Defender for Office 365のテナント許可/ブロック リストに [URL ブロック エントリを作成](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure#create-block-entries-for-urls)します。 ブロック エントリは、Teams の URL のクリック時に適用されます。
- [テナント許可/ブロック リストを使用して Teams のドメインをブロックします](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-teams-domains-configure)。
- 管理者の申請を使用して、検出されていない URL を Microsoft に [送信](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-questionable-urls-to-microsoft)します。

ヒント

前に説明したように、管理者は分析のために Teams メッセージを Microsoft に事前に送信することはできません。 代わりに、ユーザーが報告した Teams メッセージを Microsoft に送信します ([ユーザーの申請を管理者の申請に変換](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#submit-user-reported-messages-to-microsoft-for-analysis)します)。

### SecOps がMicrosoft Teamsで誤検知を管理できるようにする

SecOps チームのメンバーは、Defender for Office 365 の **隔離** ページ (https://security.microsoft.com/quarantine) で、誤検知によってブロックされた Teams メッセージ（正常なメッセージがブロックされたもの）をトリアージして対応できます。 0 時間自動保護 (ZAP) によって検出された **Teams メッセージは、[Teams メッセージ** ] タブで使用できます。SecOps チーム メンバーは、これらのメッセージに対して [アクションを実行](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#take-action-on-quarantined-teams-messages) できます。 たとえば、メッセージのプレビュー、メッセージのダウンロード、レビューのために Microsoft にメッセージを送信し、検疫からメッセージを解放します。

SecOps チーム メンバーは、テナント許可/ブロック リストの許可エントリを使用して、誤って分類されたインジケーターを許可することもできます。

- [\[申請\] ページの \[URL\] タブ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)から報告された、Defender for Office 365 によって誤判定された URL。 URL の許可エントリは、[Safe Links ポリシーで Teams 統合が有効になっている](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure#step-2-verify-safe-links-integration-for-microsoft-teams)場合、Teams でのクリック時に適用されます。
- [［送信］ページの［メール添付ファイル］タブ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-attachments-to-microsoft)の SHA256 ハッシュ値を使用してファイルを識別する

ヒント

検疫から解放された Teams メッセージは、Teams チャットとチャネル投稿の元の場所にある送信者と受信者が使用できます。

### SecOps が Microsoft Teams で脅威と検出結果を探索できるようにする

SecOps チーム メンバーは、悪意のある可能性のある Teams メッセージ、Teams の URL クリック、および悪意のあるファイルとして検出されたファイルを事前に検索できます。 この情報を使用して、潜在的な脅威の検出、パターンの分析、インシデントを自動的に生成するMicrosoft Defenderでのカスタム検出の開発を行うことができます。

- Defender ポータル () の https://security.microsoft.com/threatexplorerv3 ページ (脅威エクスプローラー) で、次の操作を行います。

    - **[コンテンツ マルウェア** ] タブ: このタブには、SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルによって検出されたファイルが含まれています。 [利用可能なフィルター](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-content-malware-view-in-threat-explorer-and-real-time-detections)を使用して、検出データを検索できます。
    - **[URL のクリック** ] タブ: このタブには、メール内の URL、SharePoint と OneDrive のサポートされている Office ファイル、および Microsoft Teamsのすべてのユーザークリックが含まれます。 [利用可能なフィルター](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-url-clicks-view-in-threat-explorer)を使用して、検出データを検索できます。
- Defender ポータルの **Advanced hunting** ページ (https://security.microsoft.com/v2/advanced-hunting) で。 Teams 関連の脅威には、次のハンティング テーブルを使用できます。

    - [MessageEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageevents-table): URL を含むすべての内部および外部の Teams メッセージに関する生データが含まれます。 送信者のアドレス、送信者の表示名、送信者の種類などについては、この表を参照してください。
    - [MessagePostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messagepostdeliveryevents-table): Teams メッセージの ZAP イベントに関する生データが含まれます。
    - [MessageUrlInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageurlinfo-table): Teams メッセージ内の URL に関する生データが含まれます。
    - [UrlClickEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-urlclickevents-table): Teams クライアントのユーザーが許可またはブロックしたすべての URL クリックに関する生データが含まれます。
    - [CallActivityEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-callactivityevents-table):組織内のMicrosoft Teams通話や会議中に行われた活動に関する生データが含まれています。

    SecOps チーム メンバーは、これらのハンティング テーブルを他のワークロード テーブル (EmailEvents やデバイス関連テーブルなど) と結合して、エンド ツー エンド のユーザー アクティビティに関する分析情報を得ることができます。

    たとえば、次のクエリを使用して、ZAP によって削除された Teams メッセージ内の URL の許可されたクリックを検索できます。

    ```kusto
    MessagePostDeliveryEvents
    | join MessageUrlInfo on TeamsMessageId
    | join UrlClickEvents on Url
    | join EmailUrlInfo on Url
    | where Workload == "Teams" and ActionType1 == "ClickAllowed"
    | project TimeGenerated, TeamsMessageId, ActionType, RecipientDetails, LatestDeliveryLocation, Url, ActionType1
    ```

    [高度なハンティングのコミュニティ クエリ](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/use-community-queries-to-hunt-more-effectively-across-email-and-collaboration-th/4254664) では、Teams クエリの例も提供されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-threat-classification"} -->
## Defender for Office 365での脅威の分類 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-threat-classification
- Summary: 管理者は、Office 365のMicrosoft Defenderでの脅威の分類について学習できます。

効果的な脅威分類は、組織が潜在的なリスクを迅速に特定、評価、軽減できるようにするサイバーセキュリティの重要な要素です。 Office 365用のMicrosoft Defenderの脅威分類システムでは、大規模言語モデル (LLM)、小規模言語モデル (SLM)、機械学習 (ML) モデルなどの高度なテクノロジを使用して、電子メールベースの脅威を自動的に検出して分類します。 これらのモデルは連携して包括的でスケーラブルで適応型の脅威分類を提供し、セキュリティ チームが新たな攻撃を先取りするのに役立ちます。

フィッシング、マルウェア、ビジネス メール侵害 (BEC) などの特定の種類に電子メールの脅威を分類することで、組織は悪意のあるアクティビティから保護するための実用的な分析情報を提供します。

### 脅威の種類

*脅威の種類* は、基本的な特性または攻撃方法に基づく脅威の主要な分類を指します。 これまで、これらの広範なカテゴリは攻撃ライフサイクルの早い段階で特定され、組織が攻撃の性質を理解するのに役立ちます。 一般的な脅威の種類は次のとおりです。

- **フィッシング**: 攻撃者は信頼されたエンティティを偽装して、受信者を欺いてサインイン資格情報や財務データなどの機密情報を明らかにします。
- **マルウェア**: システム、ネットワーク、またはデバイスを損傷または悪用するように設計された悪意のあるソフトウェア。
- **スパム**: 一括送信された迷惑メール(多くの場合は無関係なメール)(通常は悪意のある目的やプロモーション目的のため)。

### 脅威の検出

*脅威検出とは、* 電子メール メッセージまたは通信内の特定のインジケーターまたは疑わしいアクティビティを識別するために使用されるテクノロジと手法を指します。 脅威検出は、メッセージ内の異常または特性を特定することで、脅威の存在を特定するのに役立ちます。 一般的な脅威検出には、次のようなものがあります。

- **スプーフィング**: 送信者のメール アドレスが信頼できるソースのように偽造されたタイミングを識別します。
- **偽装**: 電子メール メッセージが、エグゼクティブや信頼できるビジネス パートナーなどの正当なエンティティになりすますと、受信者をだまして有害なアクションを実行することを検出します。
- **URL の評判**: 電子メールに含まれる URL の評判を評価して、悪意のある Web サイトにつながるかどうかを判断します。
- **その他のフィルター**

### 脅威の分類

*脅威分類* は、意図と攻撃の特定の性質に基づいて脅威を分類するプロセスです。 脅威分類システムでは、LLM、ML モデル、およびその他の高度な手法を使用して、脅威の背後にある意図を理解し、より正確な分類を提供します。 システムの進化に伴い、新たな攻撃方法に対応する新しい脅威分類が期待できます。

現在使用可能な脅威クラスについては、次の一覧で説明します。

- **前払い詐欺**: 被害者は、前払いまたは一連の支払いと引き換えに、大きな金銭的報酬、契約、または賞品を約束されます。これは攻撃者が提供することはありません。
- **アドウェア**: コンテキスト外の広告を表示するプログラム
- **ビジネス インテリジェンス**: ベンダーまたは請求書に関する情報の要求。攻撃者は、多くの場合、信頼できるソースを模倣する似たドメインから、さらに標的型攻撃のプロファイルを構築するために使用されます。
- **連絡先の確立**: メッセージ (多くの場合、一般的なテキスト) をEmailして、受信トレイがアクティブかどうかを確認し、会話を開始します。 これらのメッセージは、セキュリティ フィルターをバイパスし、悪意のある将来のメッセージに対して信頼できる評判を構築することを目的とします。
- **ダウンローダー**: 他のマルウェアをダウンロードするトロイの木馬。
- **ギフト カード**: 攻撃者は信頼できる個人または組織になりすます。多くの場合、ソーシャル エンジニアリング戦術を使用して、受信者にギフト カード コードを購入して送信するよう誘導します。
- **HackTool**: ハッキングに使用されるツール。
- **請求書詐欺**: 受信者をだまして攻撃者に支払いを行うことを意図して、既存の請求書の詳細を変更するか、不正な請求書を送信することによって、正当に見える請求書。
- **給与詐欺**: ユーザーを操作して給与計算や個人用アカウントの詳細を更新し、攻撃者のコントロールに資金を流用します。
- **個人を特定できる情報 (PII) の収集**: 攻撃者は、CEO などの高位の個人になりすまして個人情報を要求します。 多くの場合、これらの電子メール メッセージには、検出を回避するために WhatsApp やテキスト メッセージなどの外部通信チャネルへのシフトが続きます。
- **身代金**: 通常は悪意のある目的で、ユーザーが PC を使用またはアクセスできないようにするソフトウェア (ランサムウェアと呼ばれることがよくあります)。 ソフトウェアは、次のアクションを実行する可能性があります。

    - ユーザーに支払いを要求する (身代金)。
    - ファイルとその他のデータを暗号化します。
    - マシンへのアクセスを回復するには、アンケートへの回答や CAPTCHAS などのアクティビティをユーザーに要求します。

        一般に、ユーザーはランサムウェアから入力デバイスのフォーカスを移動できません。また、ユーザーは悪意のあるプロセスを簡単に終了できません。 場合によっては、ランサムウェアは、再起動またはセーフ モードで起動した後でも、ユーザーへの PC アクセスを拒否します。
- **リモートアクセス型トロイの木馬**: 攻撃者が感染したコンピューターに不正にリモートアクセスし、制御できるようにするソフトウェア。 ボットは、バックドア型トロイの木馬の一種です。
- **スパイウェア**: 影響を受けるユーザーからパスワードを超えて情報を盗む可能性があるソフトウェア。
- **タスク詐欺**: 特定の作業についての支援を求める、短く一見すると安全そうなメールメッセージ。 これらの要求は、情報を収集したり、セキュリティを侵害する可能性のあるアクションを誘導するように設計されています。

### 脅威分類の結果を利用できる場所

脅威分類の結果は、Defender for Office 365の次のエクスペリエンスで利用できます。

- [エクスプローラー (脅威のエクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)
- [インシデントと警告](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts)
- [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-threat-classification-defender-for-office-365)
- [メールフローの状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#mailflow-view-for-the-mailflow-status-report)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/mdo-usage-card-about"} -->
## Microsoft Defender for Office 365 の使用状況カード - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/mdo-usage-card-about
- Summary: 組織における Microsoft Defender for Office 365 ライセンスのアクティブな利用状況と、実際に購入したライセンス数について確認できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Defender for Office 365を持つ組織では、管理者とセキュリティ運用 (SecOps) チームがDefender for Office 365の使用状況を理解するのに役立つ使用状況カードを利用できます。 具体的には、Defender for Office 365 ライセンスのアクティブな使用状況と、使用可能なライセンスの実際の数を比較できます。

ヒント

使用状況カードは、有償の Defender for Office 365 Plan 1 または Defender for Office 365 Plan 2 ライセンスを少なくとも 1 つ保有しているテナントで有効です。

使用状況カードは、次のシナリオを決定するのに役立ちます。

- Exchange Online ライセンスのアクティブな使用状況、およびそのうち Microsoft Defender for Office 365 をアクティブに使用しているライセンス数
- 主要なプラン 1 とプラン 2 の機能全体のアクティブな使用状況の内訳 (プラン 1: 保護と検出;プラン 2: SecOps 機能)。
- アクティブなプラン 1 ライセンスとプラン 2 ライセンスの購入数。

### 使用状況のカードを表示する

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[&gt;] セクション&gt;。 または、**Email &コラボレーション レポートと分析情報**ページに直接移動するには、https://security.microsoft.com/emailandcollabreportを使用します。
2. [**Email & コラボレーション レポートと分析情報**] ページで、[**Email & コラボレーション分析情報**] セクションに移動し、**Defender for Office 365の使用状況**のカードを見つけます。

    [Image: Defender ポータルのDefender for Office 365使用状況カード。]

**Microsoft Entra のアクセス許可**で**課金管理者**または^\*^ ロールのメンバーには、カード上で次の項目が表示されます。

- **ライセンスを追加する**
- **ライセンスの詳細を表示する**

これらの項目は、 **グローバル リーダー**、 **セキュリティ管理者**、 **セキュリティ オペレーター**、または **セキュリティ 閲覧者** ロールのメンバーには使用できません。

重要

^\*^ Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、organizationの全体的な保護を強化するのに役立ちます。 グローバル管理者は、非常に特権の高いロールであり、緊急シナリオや別のロールを使用できない場合に制限する必要があります。

### 使用状況の詳細を理解する

**[Defender for Office 365使用状況**] カードで、[**詳細の表示**] を選択します。

[Image: Defender ポータルのDefender for Office 365使用状況カードの詳細ポップアップ。]

開いた詳細ポップアップには、過去 28 日間の次の情報が含まれています。

- organization内のアクティブ ユーザーの数とプラン 2 ライセンスの数。
- **設定済みの防止および検出**セクション:
    - **Office 保護を持つユーザー**: Office 365の安全なリンクまたは安全な添付ファイルのアクティブなユーザーの数。
    - **電子メール保護を持つユーザー**: 電子メールの安全なリンクまたは安全な添付ファイルのアクティブなユーザーの数。
    - **Teams 保護の対象ユーザー**: Teams 向け Safe Links のアクティブ ユーザー数。
- **[セキュリティ操作機能**] セクション: 次のカテゴリのアクティブ ユーザーの数。
    - **手動および自動調査がトリガーされたユーザー**。
    - **修復がトリガーされたユーザー**。
    - **フィッシング シミュレーション トレーニングの対象となるユーザー**。

**脅威保護の状態レポート** は、 [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)に移動します。

**ライセンスの詳細を参照してください**は、**Microsoft Entra のアクセス許可**における**セキュリティ オペレーター**および^\*^ロールのメンバーが利用できます。

重要

^\*^ Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、organizationの全体的な保護を強化するのに役立ちます。 グローバル管理者は、非常に特権の高いロールであり、緊急シナリオや別のロールを使用できない場合に制限する必要があります。

### よく寄せられる質問

#### アクティブ ユーザーの種類は何ですか?

アクティブ ユーザーには、次の 3 種類があります。

- **Defender for Office 365 のアクティブ ユーザー**: 特定の有料 Microsoft Defender for Office 365 テナントにおいて、28 日間にわたり Microsoft Defender for Office 365 プラン 1 ライセンスまたは Plan 2 ライセンス、あるいはその両方をアクティブに使用している重複しないユーザー数。
- **アクティブ ユーザー**: 特定の有料Microsoft Defender for Office 365 テナントに対する過去 28 日間のライセンスのアクティブな使用状況を持つ個別のユーザー数。
- **その他のアクティブ ユーザー**: Microsoft Defender for Office 365 のアクティブ ユーザーを除くアクティブ ユーザー。

#### 使用量の数は何ですか?

使用量の数は、次の方法で決定できます。

- **Office 365保護を持つユーザー: Office 365**の安全なリンクまたはOffice 365の安全な添付ファイルのアクティブなユーザーの個別の数。
- **電子メール保護を持つユーザー**: 電子メールの安全なリンクまたは電子メールの安全な添付ファイルのアクティブなユーザーの個別の数。
- **手動調査と自動調査がトリガーされたユーザー**: 脅威エクスプローラーからトリガーされた手動調査、またはインシデントまたはアクション センターの SecOps によって承認または拒否された自動調査アクション。
- **修復措置が実行されたユーザー**: Threat Explorer、メール エンティティ、Advanced Hunting、Automation、またはアクション センターでの手動修復。
- **攻撃シミュレーション トレーニングの対象ユーザー**: 過去 28 日間のシミュレーションの一部として対象とされたユーザー。

#### プラン 1 またはプラン 2 の有料ライセンスをDefender for Office 365しています。 使用状況のカードが表示されないのはなぜですか?

プラン 1 またはプラン 2 のライセンスを少なくとも 1 つDefender for Office 365持っていても、次のいずれかの理由によりカードが表示できない場合:

- あなたには、このカードを表示するために必要なロールがありません。
- お客様の組織では、過去 28 日間にアクティブな利用はありませんでした。

#### 「ライセンスと使用状況データを収集中」ステータスとは何ですか？

使用状況カードに**ライセンスと使用状況データ**の状態の収集が表示される場合は、Microsoft が現在のライセンスと使用状況データを引き続き収集することを意味します。 利用できる場合は、利用状況カードの全体版やそのほかの詳細を確認できます。

[Image: 収集データの状態を示す使用状況カードのスクリーンショット。]

#### プラン 2 をDefender for Office 365せず、SecOps 機能を使用していない場合でも、使用量カードに超過分が表示されるのはなぜですか?

使用状況カードは、プラン 1 とプラン 2 の両方Defender for Office 365使用状況を示します。 プラン 2 ライセンスをお持ちでない場合は、プラン 1 の機能 (安全なリンクや安全な添付ファイルなど) から使用されます。 プラン 1 のライセンスをさらに購入することで、この超過分を修正できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/message-headers-eop-mdo"} -->
## スパム対策メッセージ ヘッダー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo
- Summary: 管理者は、すべてのクラウド メールボックスの組み込みセキュリティ機能と、Office 365のMicrosoft Defenderによって、受信メッセージに追加されたヘッダー フィールドについて学習できます。 これらのヘッダー フィールドは、メッセージとそのメッセージがどのように処理されたかについての情報を提供します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、Microsoft 365 はすべての受信メッセージでスパム、マルウェア、およびその他の脅威をスキャンします。 これらのスキャンの結果は、メッセージの次のヘッダー フィールドに追加されます。

- **X-Forefront-Antispam-Report**: メッセージに関する情報とメッセージの処理方法が含まれます。
- **X-Microsoft-Antispam**: バルク メールやフィッシングに関する追加情報が含まれます。
- **認証結果**: Sender Policy Framework (SPF)、Domainkeys Identified Mail (DKIM)、ドメインベースのメッセージ認証、レポート、準拠 (DMARC) などの電子メール認証の結果に関する情報が含まれます。

この記事では、これらのヘッダー フィールドで使用できる機能について説明します。

さまざまなメール クライアントでメール メッセージ ヘッダーを表示する方法については、「[Outlook のインターネット メッセージ ヘッダーの表示](https://support.microsoft.com/office/cd039382-dc6e-4264-ac74-c048563d212c)」を参照してください。

ヒント

メッセージ ヘッダーの内容は、コピーして[メッセージ ヘッダー アナライザー](https://mha.azurewebsites.net/) ツールに貼り付けることができます。 このツールは、ヘッダーをより読みやすい形式に解析するのに役立ちます。

### X-Forefront-Antispam-Report メッセージ ヘッダー フィールド

メッセージ ヘッダー情報を取得したら、**X-Forefront-Antispam-Report** ヘッダーを見つけてください。 このヘッダーには、複数のフィールドと値のペアがセミコロン (;)で区切られています。 例:

`...CTRY:;LANG:hr;SCL:1;SRV:;IPV:NLI;SFV:NSPM;PTR:;SFTY:;...`

次の表に個々のフィールドと値の説明を示します。

注:

**X-Forefront-Antispam-Report** ヘッダーには、多くのさまざまなフィールドと値が含まれています。 表に記載されていないフィールドは、Microsoft スパム対策チームが診断のために専用で使用します。

| フィールド | 説明 |
| --- | --- |
| `ARC` | `Authenticated Received Chain (ARC)` プロトコルには次のフィールドがあります。 <br>- `AAR`: DMARC からの **Authentication-results** ヘッダーのコンテンツを記録します。<br>- `AMS`: メッセージの暗号化署名が含まれます。<br>- `AS`: メッセージ ヘッダーの暗号化署名が含まれます。 このフィールドには、`"cv="` と呼ばれるチェーン検証のタグが含まれます。チェーン検証の結果は、**none**、**pass**、または **fail** として含まれています。 |
| `CAT:` | メッセージに適用される脅威ポリシーのカテゴリ: <br>- `AMP`: マルウェア対策<br>- `BIMP`: ブランド偽装^\*^<br>- `BULK`: バルク<br>- `DIMP`: ドメイン偽装^\*^<br>- `FTBP`: マルウェア対策 [の一般的な添付ファイル フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)<br>- `GIMP`: [メールボックス インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365) の偽装^\*^<br>- `HPHSH` または `HPHISH`: 高精度フィッシング<br>- `HSPM`: 高信頼度のスパム<br>- `INTOS`: 組織内フィッシング<br>- `MALW`: マルウェア<br>- `OSPM`: 送信スパム<br>- `PHSH`: フィッシング詐欺<br>- `SAP`: 安全な添付ファイル^\*^<br>- `SPM`: スパム<br>- `SPOOF`: スプーフィング<br>- `UIMP`: ユーザー偽装^\*^<br><br>^\*^Defender for Office 365 のみ。  複数の形式の保護と複数の検出スキャンによって、受信メッセージにフラグが設定される場合があります。 ポリシーは優先順位の順に適用され、優先順位が最も高いポリシーが最初に適用されます。 詳細については、「[複数の保護方法および検出スキャンがメールで実行される場合に適用されるポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。 |
| `CIP:[IP address]` | 接続 IP アドレス。 この IP アドレスは、IP 許可一覧または IP 禁止一覧で使用できます。 詳細については、「[接続フィルターを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)」を参照してください。 |
| `CTRY` | 接続 IP アドレスによって決定される送信元の国/地域。送信元の送信 IP アドレスと同じではない可能性があります。 |
| `DIR` | メッセージの方向: <br>- `INB`: 受信メッセージ。<br>- `OUT`: 送信メッセージ。<br>- `INT`: 内部メッセージ。 |
| `H:[helostring]` | 接続メール サーバーの HELO または EHLO 文字列。 |
| `IPV:CAL` | 送信元 IP アドレスが IP 許可一覧にあるため、メッセージのスパム フィルタリングが省略されました。 詳細については、「[接続フィルターを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)」を参照してください。 |
| `IPV:NLI` | IP アドレスはどの IP 評判リストにも見つかりませんでした。 |
| `LANG` | 国コードで指定されたとおりにメッセージが書き込まれた言語 (たとえば、ロシア語の場合はru\_RU)。 |
| `PTR:[ReverseDNS]` | 逆引き DNS 参照とも呼ばれる、送信元の IP アドレスの PTR レコード。 |
| `SCL` | メッセージの SCL (Spam Confidence Level) です。 クラウド組織では、この値がメッセージがスパムとして識別されるか、あるいはそれに対して取られた行動を決定するものではありません。 主にオンプレミスのExchange環境で使用されており、ジャンクメールフォルダへのハイブリッド配信も含まれます。 メッセージがどのようにフィルタリングされたかを理解するには、代わりに `CAT` 値と `DIR` 値を使います。 詳細については、「[Spam Confidence Level (SCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-confidence-level-scl-about)」を参照してください。 |
| `SFTY` | メッセージはフィッシングとして識別され、次のいずれかの値でマークされています。 <br>- 9.19: ドメインの偽装。 送信ドメインが、[保護されたドメインを偽装](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)しようとしています。 ドメイン偽装の安全ヒントがメッセージに追加されます (ドメイン偽装が有効になっている場合)。<br>- 9.20: ユーザーの偽装。 送信側ユーザーは、受信者のorganizationのユーザー、またはOffice 365のMicrosoft Defenderフィッシング[対策ポリシーで指定された保護されたユーザー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)を偽装しようとしています。 ユーザー偽装の安全ヒントがメッセージに追加されます (ユーザー偽装が有効になっている場合)。<br>- 9.25: 初回接触時の安全のヒント。 この値は、疑わしいメッセージやフィッシング メッセージを示している*可能性があります*。 詳細については、「[最初の連絡先安全性のヒント](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#first-contact-safety-tip)」を参照してください。 |
| `SFV:BLK` | メッセージがユーザーの受信拒否リスト内のアドレスから送信されているため、フィルター処理が省略され、メッセージはブロックされました。  管理者がユーザーのブロック送信者リストをどのように管理できるかの詳細については、「 [クラウドメールボックスの迷惑メール設定の設定](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」をご覧ください。 |
| `SFV:NSPM` | スパム フィルター処理によってメッセージがスパム以外としてマークされ、メッセージが目的の受信者に送信されました。 |
| `SFV:SFE` | メッセージがユーザーの差出人セーフ リスト内のアドレスから送信されているため、フィルター処理が省略され、メッセージは許可されました。  管理者がユーザーのセーフセンダーリストを管理する方法については、「 [クラウドメールボックスの迷惑メール設定の設定」](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)をご覧ください。 |
| `SFV:SKA` | 送信者がスパム対策ポリシーの許可された送信者リストまたは許可されたドメイン リストに含まれるため、メッセージはスパム フィルタリングが省略され、受信トレイに配信されました。 詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。 |
| `SFV:SKB` | メッセージは、スパム対策ポリシーの受信拒否リストまたはブロックされているドメイン リスト内の送信者と一致したため、スパムとしてマークされました。 詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。 |
| `SFV:SKI` | 送信元IPアドレスが接続フィルターポリシーのIP許可リストに含まれていたため、スパムフィルタリングはスキップされていました。 詳細については、「[接続フィルターを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)」を参照してください。 |
| `SFV:SKN` | このメッセージは[Exchangeのメールフロールール(トランスポートルール)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)によりスパムフィルタリングを回避しました。 |
| `SFV:SKQ` | メッセージは検疫から解放され、目的の受信者に送信されました。 |
| `SFV:SKS` | メッセージはスパムフィルタリングで処理される前にスパムとしてマークされていました。これは、[Exchangeのメールフロールール(トランスポートルール)によってSCLを設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)か、[ハイブリッド展開](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)でオンプレミスExchangeからスパム決定が下された場合のいずれかです。 これらの行動はフィルタリングへの入力であり、最終的な決定ではありません。 [Secureはデフォルトで](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default) リクエストを評価し、承認しない場合があるため、メッセージをスパムとしてマークするリクエストが承認された場合にのみ `SFV:SKS` スタンプが付けられます。 |
| `SFV:SPM` | スパム フィルタリングによって、メッセージがスパムとしてマークされました。 |
| `SRV:BULK` | メッセージは、スパムフィルタリングおよび Bulk Complaint Level (BCL) のしきい値により、バルク メールとして識別されました。 *MarkAsSpamBulkMail*パラメータが`On`(デフォルトでオン)されると、一括メールはスパムとして認識されます。 詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。 |
| `X-CustomSpam: [ASFOption]` | メッセージは高度なスパム フィルター (ASF) の設定と一致しました。 各 ASF 設定の X ヘッダー値を確認するには、 [スパム対策ポリシーの高度なスパム フィルター (ASF) 設定に関するページ](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。 **注:**ASFはメールフロールールがメッセージを処理する*後に*メッセージに`X-CustomSpam:`Xヘッダーフィールドを追加します。 メール フロー ルールを使用して、ASF によってフィルター処理されたメッセージを識別して処理することはできません。 |

### X-Microsoft-Antispam メッセージ ヘッダー フィールド

次の表に、**X-Microsoft-Antispam** メッセージ ヘッダー内の便利なフィールドを示します。 このヘッダー内のその他のフィールドは、Microsoft スパム対策チームが診断のために専用で使用します。

| フィールド | 説明 |
| --- | --- |
| `BCL` | メッセージの一括苦情レベル（BCL）。 BCL が高いほど、バルク メール メッセージが好ましくない内容である可能性が高い (したがって、スパムである可能性が高い) ことを示します。 詳細については、「[Bulk Complaint Level (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)」を参照してください。 |

### Authentication-results メッセージ ヘッダー

SPF、DKIM、および DMARC のメール認証チェックの結果は、受信メッセージの **Authentication-results** メッセージ ヘッダーに記録されます。 **認証結果**ヘッダーは RFC [7001](https://datatracker.ietf.org/doc/html/rfc7001) で定義されています。

次の一覧では、電子メール認証チェックの種類ごとに **Authentication-Results** ヘッダーに追加されたテキストについて説明します。

- SPF は以下の構文を使用します。

    ```text
    spf=<pass (IP address)|fail (IP address)|softfail (reason)|neutral|none|temperror|permerror> smtp.mailfrom=<domain>
    ```

    例:

    ```text
    spf=pass (sender IP is 192.168.0.1) smtp.mailfrom=contoso.com
    
    spf=fail (sender IP is 127.0.0.1) smtp.mailfrom=contoso.com
    ```
- DKIM は以下の構文を使用します。

    ```text
    dkim=<pass|fail (reason)|none> header.d=<domain>
    ```

    例:

    ```text
    dkim=pass (signature was verified) header.d=contoso.com
    
    dkim=fail (body hash did not verify) header.d=contoso.com
    ```
- DMARC は以下の構文を使用します。

    ```text
    dmarc=<pass|fail|bestguesspass|none> action=<permerror|temperror|oreject|pct.quarantine|pct.reject> header.from=<domain>
    ```

    例:

    ```text
    dmarc=pass action=none header.from=contoso.com
    
    dmarc=bestguesspass action=none header.from=contoso.com
    
    dmarc=fail action=none header.from=contoso.com
    
    dmarc=fail action=oreject header.from=contoso.com
    ```

#### Authentication-Results メッセージ ヘッダー フィールド

フィールドと各電子メールの認証チェックに使用される値を次の表に示します。

| フィールド | 説明 |
| --- | --- |
| `action` | DMARC チェックの結果に基づいて、スパム フィルターが実行するアクションを示します。 例: <br>- `pct.quarantine`: DMARC を渡さないメッセージの 100% 未満の割合が配信されることを示します。 この結果は、メッセージが DMARC に失敗し、DMARC ポリシーが `p=quarantine` に設定されたことを意味します。 ただし、pct フィールドは 100% に設定されておらず、システムは、指定されたドメインの DMARC ポリシーに従って DMARC アクションを適用しないとランダムに判断しました。<br>- `pct.reject`: DMARC を渡さないメッセージの 100% 未満の割合が配信されることを示します。 この結果は、メッセージが DMARC に失敗し、DMARC ポリシーが `p=reject` に設定されたことを意味します。 ただし、pct フィールドは 100% に設定されておらず、システムは、指定されたドメインの DMARC ポリシーに従って DMARC アクションを適用しないとランダムに判断しました。<br>- `permerror`: DMARC 評価中に永続的なエラーが発生しました。たとえば、DNS で DMARC TXT レコードが正しく形成されていません。 このメッセージを再送信しても、別の結果になる可能性はありません。 代わりに、問題を解決するためにドメインの所有者に問い合わせる必要がある場合があります。<br>- `temperror`: DMARC 評価中に一時的なエラーが発生しました。 送信者が後でメッセージを送信すると、メッセージが正しく処理される可能性があります。 |
| `compauth` | 複合認証の結果。 Microsoft 365 では、複数の種類の認証 (SPF、DKIM、DMARC) とメッセージの他の部分を組み合わせて、メッセージが認証されているかどうかを判断します。 評価の基準として、差出人: ドメインを使用します。 **注**: `compauth` エラーにもかかわらず、他の評価が疑わしい性質を示していない場合、メッセージは引き続き許可される可能性があります。 |
| `dkim` | メッセージの DKIM チェックの結果についての説明。 次の値を指定できます。 <br>- **pass**: メッセージの DKIM チェックにパスしたことを示します。<br>- **fail (理由)**: メッセージの DKIM チェックに失敗したことと、その理由を示します。 たとえば、メッセージが署名されていなかったり、署名が検証されなかったりした場合です。<br>- **none**: メッセージが署名されなかったことを示します。 この結果は、ドメインに DKIM レコードがあるか、DKIM レコードが結果に評価されないことを示している場合とそうでない場合があります。 |
| `dmarc` | メッセージの DMARC チェックの結果についての説明。 次の値を指定できます。 <br>- **pass**: メッセージの DMARC チェックにパスしたことを示します。<br>- **fail**: メッセージの DMARC チェックに失敗したことを示します。<br>- **bestguesspass**: ドメインに DMARC TXT レコードが存在しないことを示します。 ドメインに DMARC TXT レコードがある場合、メッセージの DMARC チェックが渡されます。<br>- **none**: DNS に送信側ドメインの DMARC TXT レコードが存在していないことを示します。 |
| `header.d` | DKIM 署名で識別されたドメイン (存在する場合)。 このドメインは、公開キーに対してクエリされます。 |
| `header.from` | 電子メール メッセージ ヘッダーの From アドレスのドメイン ( `5322.From` アドレスまたは P2 送信者とも呼ばれます)。 受信者には、メール クライアントの From アドレスが表示されます。 |
| `reason` | 複合認証が成功または失敗した理由。 値は 3 桁のコードです。 詳細については、「 複合認証理由コード 」セクションを参照してください。 |
| `smtp.mailfrom` | MAIL FROM アドレスのドメイン ( `5321.MailFrom` アドレス、P1 送信者、またはエンベロープ送信者とも呼ばれます)。 このメール アドレスは、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) に使用されます。 |
| `spf` | メッセージの SPF チェックの結果を記述します (メッセージ ソースがドメインの SPF レコードに含まれているかどうか)。 次の値を指定できます。 <br>- `pass (IP address)`: メッセージ ソースは、ドメインの SPF レコードに含まれます。 ソースは、ドメインの電子メールを送信または中継する権限を持つ。<br>- `fail (IP address)`: *ハード フェイル*とも呼ばれます。 メッセージ ソースはドメインの SPF レコードに含まれず、ドメインは宛先メール システムにメッセージを拒否するように指示します (`-all`)。<br>- `softfail (reason)`: *ソフト フェイル*とも呼ばれます。 メッセージ ソースはドメインの SPF レコードに含まれず、ドメインはメッセージを受け入れてマークするように宛先メール システムに指示します (`~all`)。<br>- `neutral`: メッセージ ソースはドメインの SPF レコードに含まれず、ドメインは宛先にメッセージの特定の命令 (`?all`) を提供しません。<br>- `none`: ドメインに SPF レコードがないか、SPF レコードが結果に対して評価されないことを示します。<br>- `temperror`: 一時的なエラーが発生しました。 たとえば、DNS エラーです。 同じチェックが後で成功する場合があります。<br>- `permerror`: 永続的なエラーが発生しました。 たとえば、ドメインに不正な形式の SPF レコードがある場合などです。 |

#### 複合認証理由コード

次の表では、`reason`結果で使用される 3 桁の`compauth` コードについて説明します。

ヒント

電子メール認証の結果とエラーを修正する方法の詳細については、「 [Microsoft 365 での電子メール認証のセキュリティ操作ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/email-auth-sec-ops-guide)」を参照してください。

| 理由コード | 説明 |
| --- | --- |
| 000 | メッセージが明示的な認証 (`compauth=fail`) に失敗しました。 メッセージが DMARC に失敗し、DMARC ポリシー アクションが `p=quarantine` または `p=reject`。 |
| 001 | メッセージが暗黙的な認証 (`compauth=fail`) に失敗しました。 送信ドメインにメール認証レコードが公開されていないか、公開されていたとしても、失敗時のポリシーがより弱いものでした（SPF `~all` または `?all`、または DMARC ポリシーが `p=none`）。 |
| 002 | organizationには、なりすましメールの送信を明示的に禁止する送信者とドメインのペアに対するポリシーがあります。 管理者がこの設定を手動で構成します。 |
| 010 | メッセージが DMARC 認証に失敗し、DMARC ポリシー アクションが `p=reject` または `p=quarantine` であり、送信側ドメインが組織の承認済みドメインの 1 つである場合 (自己送信または組織内スプーフィング)。 |
| 1xx | メッセージは、明示的または暗黙的な認証 (`compauth=pass`) を通過しました。 |
| 100 | SPF が渡されるか、DKIM が渡され、MAIL FROM アドレスと From アドレス内のドメインがアラインされます。 |
| 101 | メッセージは、From アドレスで使用されるドメインによって署名された DKIM でした。 |
| 102 | MAIL FROM と From アドレスのドメインが一致しており、SPF はパスしました。 |
| 103 | 送信元アドレス ドメインは、ソース IP アドレスに関連付けられている DNS PTR レコード (逆引き参照) と一致します |
| 104 | ソース IP アドレスに関連付けられている DNS PTR レコード (逆引き参照) は、送信元アドレス ドメインと一致します。 |
| 108 | 以前の正当な中継サーバーによるメッセージ本文の改変が原因で、DKIM の検証に失敗しました。 たとえば、メッセージ本文は、organizationのオンプレミスの電子メール環境で変更されました。 |
| 109 | 送信者のドメインに DMARC レコードはありませんが、メッセージは渡されます。 |
| 111 | DMARC の一時的なエラーまたは永続的なエラーにもかかわらず、SPF または DKIM ドメインは From アドレス ドメインと一致します。 |
| 112 | DNS タイムアウトにより、DMARC レコードが取得されなくなります。 |
| 115 | メッセージは Microsoft 365 organizationから送信され、送信元アドレス ドメインが[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)として構成されています。 |
| 116 | From アドレス ドメインの MX レコードは、接続 IP アドレスの PTR レコード (逆引き参照) と一致します。 |
| 130 | [信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)からの ARC の結果が、DMARC の失敗を上書きしました。 |
| 2xx | メッセージは暗黙的認証 (`compauth=softpass`) にソフトパスしました。 |
| 201 | From アドレス ドメインの PTR レコードは、接続 IP アドレスの PTR レコードのサブネットと一致します。 |
| 202 | From アドレス ドメインは、接続 IP アドレスの PTR レコードのドメインと一致します。 |
| 3xx | メッセージが複合認証 (`compauth=none`) に対してチェックされませんでした。 |
| 4xx | メッセージは複合認証 (`compauth=none`) をバイパスしました。 |
| 501 | DMARC は適用されませんでした。 メッセージは有効な配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) であり、送信者と受信者の間の連絡先は以前に確立されています。 |
| 502 | DMARC は適用されませんでした。 メッセージは、このorganizationから送信されたメッセージの有効な NDR です。 |
| 6xx | メッセージが暗黙的な電子メール認証 (`compauth=fail`) に失敗しました。 |
| 601 | 送信元ドメインは、お客様の組織の[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)です（自分自身へのなりすまし、または組織内スプーフィング）。 |
| 7xx | メッセージは暗黙的な認証 (`compauth=pass`) を渡しました。 |
| 701-704 | DMARC は適用されませんでした。このorganizationには、送信インフラストラクチャから正当なメッセージを受信した履歴があるためです。 |
| 9xx | メッセージは複合認証 (`compauth=none`) をバイパスしました。 |
| 905 | DMARC は、複雑なルーティングのために強制されませんでした。 たとえば、インターネット メッセージは、Microsoft 365 に到達する前に、オンプレミスの Exchange 環境または Microsoft 以外のサービスを介してルーティングされます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/message-trace-defender-portal"} -->
## Microsoft Defender ポータルでのメッセージ トレース - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal
- Summary: 管理者は、Microsoft Defender ポータルの [メッセージ トレース] リンクを使用して、メッセージに何が起こったかを調べることができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、メッセージ トレースは、Microsoft 365 organizationを通過する電子メール メッセージに従います。 メッセージがサービスによって受信、拒否、延期、または配信されたかどうかを判断できます。 メッセージ トレースには、メッセージが最終的な状態に達する前に実行されたアクションも表示されます。

メッセージ トレースからの情報を使用して、メッセージに対する発生内容に関するユーザーの質問に効率的に回答し、メール フローの問題のトラブルシューティングを行い、ポリシーの変更を検証できます。

メッセージ トレースの **概要レポート** には、ユーザーの質問に回答したり、メール フローの問題をトラブルシューティングしたりするのに役立つ情報が含まれています。 **概要レポート**は、Windows エクスプローラー（ファイル エクスプローラーとも呼ばれます）で開くことができるファイルとしてエクスポートできます。

**Exchange 管理センター**の [**メッセージ トレース検索結果**] ページ[で、\[エクスプローラーで表示](https://admin.exchange.microsoft.com/)] オプションを使用できます。 ただし、このオプションを使用するには、次の前提条件を満たす必要があります。

- Office 365脅威インテリジェンス ライセンス内の機能にアクセスするには、E5/A5 ライセンスを入手する必要があります。 Office 365 脅威インテリジェンス機能では、[**エクスプローラーで表示**] オプションのみを使用できます。

ヒント

Microsoft Defender ポータルの **Message trace** ページは、実際には  にある新しい Exchange 管理センター (EAC) の https://admin.exchange.microsoft.com/#/messagetrace ページへのパススルーです。

### はじめに把握しておくべき情報

- メッセージ トレースの結果に表示されるメッセージの最大数は、選択したレポートの種類 ( **概要**、 **拡張サマリー**、 **拡張**など) によって異なります。 レポートの種類ごとに、行の制限と時間範囲が異なります。 詳細については、「 [レポートの種類の選択](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac#choose-report-type)」を参照してください。 Exchange Online PowerShell の [Get-HistoricalSearch](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-historicalsearch) コマンドレットは、結果のすべてのメッセージを返します。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Exchange Onlineアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo): **組織の管理**、**コンプライアンス管理**、または**ヘルプ デスク**の役割グループのメンバーシップ。
    - [Microsoft Entraのアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**ロール^\*^または**コンプライアンス管理者**ロールのメンバーシップは、Microsoft 365 の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### メッセージ トレースを開く

https://security.microsoft.com の Microsoft Defender ポータルで、**Email & collaboration**&gt;**Exchange message trace** に移動します。

**メッセージ トレースExchange**選択すると、新しい EAC の **[メッセージ トレース**] ページが開きます。 新しい EAC の **[メッセージ トレース** ] ページに直接移動するには、 https://admin.exchange.microsoft.com/#/messagetraceを使用します。 詳細については、「 [新しい Exchange 管理センターのメッセージ トレース](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/migrate-to-defender-for-office-365"} -->
## Microsoft 以外の保護サービスからOffice 365のMicrosoft Defenderに移行する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365
- Summary: Microsoft 以外の保護サービスまたはデバイスからOffice 365のMicrosoft Defenderに移行する正しい方法について説明します。 たとえば、Google Postini、Barracuda Spam and Virus Firewall、Cisco IronPort などです。

Microsoft 365 の前に存在する既存の Microsoft 以外の保護サービスまたはデバイスが既にある場合は、このガイドを使用して、保護をOffice 365のMicrosoft Defenderに移行できます。 Defender for Office 365は、統合された管理エクスペリエンス、コストの削減 (既に支払っている製品の使用)、および統合されたセキュリティ保護を備えた成熟した製品の利点を提供します。 詳細については、「[Office 365のMicrosoft Defender」を](https://www.microsoft.com/security/business/threat-protection/office-365-defender)参照してください。

Defender for Office 365 への移行の詳細については、この短いビデオをご覧ください。

このガイドでは、移行の具体的で実用的な手順を示し、次の事実を前提としています。

- クラウド メールボックスは既にありますが、現在、メール保護のために Microsoft 以外のサービスまたはデバイスを使用しています。 インターネットからのメールは、Microsoft 365 organizationに配信される前に、保護サービスを介して送信されます。 Microsoft 365 の保護は可能な限り低くなっています (完全に無効になることはありません。たとえば、マルウェア保護は常に適用されます)。

    [Image: メールは、Microsoft 365 に配信される前に、Microsoft 以外の保護サービスまたはデバイスを介してインターネットから送信されます]
- Defender for Office 365による保護については、調査と検討の段階を超えています。 Organizationに適しているかどうかを判断するために Defender for Office 365を評価する必要がある場合は、「Office 365の[Microsoft Defenderを試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」で説明されているオプションをお勧めします。
- Office 365 ライセンスの Defender を既に購入しました。
- 既存の Microsoft 以外の保護サービスを廃止する必要があります。つまり、最終的にはメール ドメインの MX レコードを Microsoft 365 にポイントする必要があります。 完了すると、インターネットからのメールが Microsoft 365 に直接送信され、Defender for Office 365によって保護されます。

    [Image: メールはインターネットから Microsoft 365 に送信されます]

既存の保護サービスを Defender for Office 365 に切り替えることは、軽く考えるべきではない重大な決断です。 また、変更を急ぐ必要もありません。 この移行ガイドの指針に従うことで、ユーザーへの影響を最小限に抑えながら、保護機能を計画的に移行できます。

次の図に、大まかな移行手順を示します。 実際の手順については、この記事の後半の「 移行プロセス 」という名前のセクションに記載されています。

[Image: Microsoft 以外の保護ソリューションまたはデバイスから Defender for Office 365への移行プロセス]

ヒント

Microsoft Teamsの保護の構成については、次の記事を参照してください。

- [Microsoft TeamsのOffice 365サポートに関するMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)
- [Office 365のMicrosoft DefenderでMicrosoft Teams保護をすばやく構成する](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure)
- [Office 365のMicrosoft Defenderでの Teams 保護のセキュリティ操作ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-sec-ops-guide)

### このガイドの手順を使用する理由

IT 業界では、驚きは悪いです。 以前の思慮深いテストを行わずに MX レコードを反転して Microsoft 365 をポイントするだけで、多くの驚きが発生します。 例:

- あなたやあなたの先人はおそらく、最適なメール配信のために既存の保護サービスをカスタマイズするために時間と労力を費やしました。 つまり、ブロックする必要があるものをブロックし、許可する必要があるものを許可します。 Defender for Office 365では、現在の保護サービスのすべてのカスタマイズが必要であるとは限りません。 また、Defender for Office 365では、現在の保護サービスで発生しなかった、または不要であった新しい問題 (許可またはブロック) が導入される可能性もあります。
- ヘルプ デスクとセキュリティ担当者は、Defender for Office 365で何を行うかを知る必要があります。 たとえば、ユーザーが不足しているメッセージについて不平を言った場合、ヘルプ デスクはどこで、どのように探すかを知っていますか? 既存の保護サービスのツールに精通している可能性がありますが、Defender for Office 365のツールはどうでしょうか。

これに対し、この移行ガイドの手順に従うと、移行に対して次の具体的な利点が得られます。

- ユーザーの中断を最小限に抑えます。
- Defender for Office 365の目標データ。管理への移行の進行状況と成功を報告するために使用できます。
- ヘルプ デスクとセキュリティ担当者の早期関与と指導。

Defender for Office 365がorganizationに与える影響を理解すればするほど、ユーザー、ヘルプ デスク担当者、セキュリティ担当者、管理の移行が向上します。

この移行ガイドでは、段階的に "ダイヤルを回す" 計画を示します。Defender for Office 365がユーザーとそのメールに与える影響を監視およびテストして、問題に迅速に対応できるようにします。

### 移行プロセス

次の表に示すように、Microsoft 以外の保護サービスから Defender for Office 365 に移行するプロセスは、次の 3 つのフェーズに分けることができます。

[Image: Defender for Office 365 に移行するプロセス]

| 段階 | 説明 |
| --- | --- |
| [移行の準備](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare) | n<br>1. [既存の保護サービスで設定をインベントリする](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#inventory-the-settings-at-your-existing-protection-service)<br>2. [Microsoft 365 で既存の保護構成を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#check-your-existing-protection-configuration-in-microsoft-365)<br>3. [メール ルーティングの構成を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#check-your-mail-routing-configuration)<br>4. [メッセージを変更する機能を Microsoft 365 に移動する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#move-features-that-modify-messages-into-microsoft-365)<br>5. [スパムと一括ユーザー エクスペリエンスを定義する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#define-spam-and-bulk-user-experiences)<br>6. [優先度アカウントを特定して指定する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare#identify-and-designate-priority-accounts) |
| [Defender for Office 365を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup) | 1. [パイロット ユーザーの配布グループを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-1-create-distribution-groups-for-pilot-users)<br>2. [ユーザーが報告したメッセージ設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-2-configure-user-reported-message-settings)<br>3. [スパム回避メールフロールールを維持または作成してください](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-3-maintain-or-create-the-bypass-spam-filtering-mail-flow-rule)<br>4. [コネクタの拡張フィルター処理を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-4-configure-enhanced-filtering-for-connectors)<br>5. [パイロット脅威ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-5-create-pilot-threat-policies) |
| [Defender for Office 365へのオンボード](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard) | 1. [Security Teams のオンボーディングを開始する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-1-begin-onboarding-security-teams)<br>2. [(省略可能)既存の保護サービスによるフィルター処理からパイロット ユーザーを除外する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-2-optional-exempt-pilot-users-from-filtering-by-your-existing-protection-service)<br>3. [スプーフィング インテリジェンスを調整する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-3-tune-spoof-intelligence)<br>4. [偽装保護とメールボックス インテリジェンスを調整する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-4-tune-impersonation-protection-and-mailbox-intelligence)<br>5. [ユーザーが報告したメッセージのデータを使用して測定および調整する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-5-use-data-from-user-reported-messages-to-measure-and-adjust)<br>6. [(省略可能)パイロットにさらにユーザーを追加し、反復する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-6-optional-add-more-users-to-your-pilot-and-iterate)<br>7. [すべてのユーザーにMicrosoft 365の保護を拡大し、スパム回避メールフロールールをオフにしましょう](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-7-extend-microsoft-365-protection-to-all-users-and-turn-off-the-bypass-spam-filtering-mail-flow-rule)<br>8. [MX レコードを切り替える](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-8-switch-your-mx-records) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/migrate-to-defender-for-office-365-onboard"} -->
## Office 365 フェーズ 3: オンボードのMicrosoft Defenderに移行する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard
- Summary: Microsoft 以外の保護サービスまたはデバイスからOffice 365保護のためにMicrosoft Defenderに移行する手順を完了します。

| [\[!\[フェーズ 1: 準備します。\](media/phase-diagrams/prepare.png)\](media/phase-diagrams/prepare.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare)[フェーズ 1: 準備](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare) | [\[!\[フェーズ 2: セットアップ。\](media/phase-diagrams/setup.png)\](media/phase-diagrams/setup.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup)[フェーズ 2: 設定](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup) | [Image: フェーズ 3: オンボード。]フェーズ 3: 導入 |
| --- | --- | --- |
|  |  | *あなたはここにいます!* |

**フェーズ 3:** **[Office 365のMicrosoft Defenderへの移行](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365#the-migration-process)**のオンボードへようこそ。 この移行フェーズには、次の手順が含まれます。

1. Security Teams のオンボーディングを開始する
2. (省略可能)既存の保護サービスによるフィルター処理からパイロット ユーザーを除外する
3. スプーフィング インテリジェンスを調整する
4. 偽装保護とメールボックス インテリジェンスを調整する
5. ユーザーが報告したメッセージのデータを使用して測定および調整する
6. (省略可能)パイロットにさらにユーザーを追加し、反復する
7. すべてのユーザーにMicrosoft 365の保護を拡大し、スパム回避メールフロールールをオフにしましょう
8. MX レコードを切り替える

### ステップ 1: セキュリティ チームのオンボーディングを開始する

organizationにセキュリティ対応チームがある場合は、Office 365のMicrosoft Defenderをチケットシステムを含む応答プロセスへの統合を開始します。 このプロセス自体はトピック全体ですが、見落とされることがあります。 セキュリティ対応チームを早い段階で関与させることで、MX レコードを切り替える際に、組織が脅威に対処できるよう準備を整えられます。 インシデント対応は、次のタスクを処理するために十分に装備されている必要があります。

- 新しいツールを学習し、既存のフローに統合します。 例:
    - 検疫されたメッセージの管理管理が重要です。 手順については、「 [検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。
    - メッセージ トレースを使用すると、メッセージが Microsoft 365 に入ったり、Microsoft 365 から退出したりするときに、メッセージに何が起こったかを確認できます。 詳細については、「[Exchange Onlineの最新の Exchange 管理センターのメッセージ トレース](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac)」を参照してください。
- 組織内に入り込んでいる可能性のあるリスクを特定します。
- 組織のプロセス [に関するアラートを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal) 調整およびカスタマイズします。
- インシデント キューを管理し、潜在的なリスクを修復します。

組織で Microsoft Defender for Office 365 プラン 2 を購入している場合は、脅威エクスプローラー、高度なハンティング、インシデントなどの機能について理解を深め、使い始める必要があります。 関連するトレーニングについては、「 https://aka.ms/mdoninja」を参照してください。

セキュリティ応答チームがフィルター処理されていないメッセージを収集して分析する場合は、これらのフィルター処理されていないメッセージを受信するように SecOps メールボックスを構成できます。 手順については、「 [高度な配信ポリシーで SecOps メールボックスを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-secops-mailboxes-in-the-advanced-delivery-policy)」を参照してください。

#### SIEM/SOAR

SIEM/SOAR との統合の詳細については、次の記事を参照してください。

- [Microsoft Defender XDR API の概要](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview)
- [ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)
- [アドバンストハンティングAPI](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting)
- [インシデント API](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident)

organizationにセキュリティ対応チームまたは既存のプロセス フローがない場合は、この時間を使用して、Defender for Office 365の基本的なハンティング機能と応答機能について理解することができます。 詳細については、「 [脅威の調査と対応](https://learn.microsoft.com/ja-jp/defender-office-365/office-365-ti)」を参照してください。

#### RBAC ロール

Defender for Office 365のアクセス許可は、ロールベースのアクセス制御 (RBAC) に基づいており、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)のアクセス許可に関するページで説明されています。 留意すべき重要なポイントを次に示します。

- Microsoft Entra ロールは、Microsoft 365 の**すべての**ワークロードに対するアクセス許可を付与します。 たとえば、Azure portalのセキュリティ管理者にユーザーを追加した場合、セキュリティ管理者はどこでもアクセス許可を持ちます。
- Microsoft Defender ポータルの電子メールとコラボレーションのロールは、Microsoft Defender ポータルと Microsoft Purview ポータルへのアクセス許可を付与します。 たとえば、Microsoft Defender ポータルでセキュリティ管理者にユーザーを追加した場合、セキュリティ管理者はMicrosoft Defender ポータルと Microsoft Purview ポータル**でのみ**アクセスできます。
- Microsoft Defender ポータルの多くの機能は Exchange Online PowerShell コマンドレットに基づいているため、Exchange Online で対応する役割（厳密にはロール グループ）に属している必要があります。特に、対応する Exchange Online PowerShell コマンドレットにアクセスするには、この所属が必要です。
- Microsoft Defender ポータルには、Microsoft Entra ロールに相当するものがない電子メールとコラボレーションのロールがあり、これらはセキュリティ運用において重要です（たとえば、プレビュー ロールや検索および消去ロール）。

通常、セキュリティ担当者のサブセットのみが、ユーザー メールボックスから直接メッセージをダウンロードするための追加権限を必要とします。 これには、セキュリティ 閲覧者が既定で持っていない追加のアクセス許可が必要です。

### 手順 2: (オプション) パイロット ユーザーを既存の保護サービスによるフィルタリングの対象から除外する

この手順は必要ありませんが、既存の保護サービスによるフィルター処理をバイパスするようにパイロット ユーザーを構成することを検討する必要があります。 このアクションにより、Defender for Office 365は、パイロット ユーザー**のすべての**フィルター処理と保護の義務を処理できます。 既存の保護サービスからパイロット ユーザーを除外しない場合、Defender for Office 365は、他のサービスからのミス (既にフィルター処理されたメッセージのフィルター処理) でのみ効果的に動作します。

注:

現在の保護サービスでリンク ラッピングが提供されているが、安全なリンク機能をパイロットする場合は、この手順が明示的に必要です。 リンクの二重折り返しはサポートされていません。

### 手順 3: スプーフィング インテリジェンスを調整する

[なりすましインテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)を確認して、スプーフィングとして許可またはブロックされている内容を確認し、スプーフィングのシステム評決をオーバーライドする必要があるかどうかを判断します。 ビジネスクリティカルなメールの一部のソースでは、DNS (SPF、DKIM、DMARC) で電子メール認証レコードが正しく構成されていない可能性があり、既存の保護サービスでオーバーライドを使用してドメインの問題をマスクしている可能性があります。

スプーフィング インテリジェンスは、DNS で適切な電子メール認証レコードなしでドメインからメールを救済できますが、この機能では、適切なスプーフィングと不適切なスプーフィングを区別するための支援が必要な場合があります。 次の種類のメッセージ ソースに焦点を当てます。

- [コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)で定義されている IP アドレス範囲の外部にあるメッセージ ソース。
- メッセージの数が最も多いメッセージ ソース。
- 組織に最も大きな影響を与えるメッセージ ソース。

スプーフィング インテリジェンスは、ユーザーが報告した設定を構成した後に最終的に調整されるため、完成度は必要ありません。

### 手順 4: 偽装保護とメールボックス インテリジェンスを調整する

**[アクション モードを適用しない**] で偽装保護の結果を確認するのに十分な時間が経過したら、フィッシング対策ポリシーで各偽装保護アクションを個別に有効にすることができます。

- ユーザーのなりすまし保護: Standard と Strict の両方で**メッセージを検疫する**。
- ドメインなりすまし保護: Standard と Strict の両方で**メッセージを隔離する**。
- メールボックス インテリジェンス保護: Standard では、**メッセージを受信者の迷惑メール フォルダーに移動**します。Strict では、**メッセージを隔離**します。

メッセージを処理せずに偽装保護の結果を監視する時間が長いほど、必要になる可能性のある許可またはブロックを識別する必要があるデータが増えます。 観察と調整を可能にするために十分に重要な各保護をオンにするまでの遅延を使用することを検討してください。

注:

これらの保護を頻繁かつ継続的に監視および調整することが重要です。 誤検知が疑われる場合は、原因を調査し、オーバーライドは必要な場合にのみ、それを必要とする検出機能に対してのみ使用してください。

#### メールボックス インテリジェンスを調整する

メールボックス インテリジェンスは、[なりすましの試みであると判断された](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)メッセージに対してアクションを実行しないように構成されていますが、有効になっており、パイロット ユーザーの電子メールの送受信パターンを学習しています。 外部ユーザーがパイロット ユーザーの 1 人と接触している場合、その外部ユーザーからのメッセージはメールボックス インテリジェンスによる偽装試行として識別されません (したがって、誤検知を減らします)。

準備ができたら、次の手順を実行して、偽装試行として検出されたメッセージに対してメールボックス インテリジェンスが動作できるようにします。

- Standard 保護設定のフィッシング対策ポリシーで、**メールボックス インテリジェンスがなりすましユーザーを検出した場合** の値を **受信者の迷惑メール フォルダーにメッセージを移動** に変更します。
- [厳密な保護] 設定のフィッシング対策ポリシーで、[ **メールボックス インテリジェンスがユーザーを検出して偽装した場合** ] の値を [ **メッセージの検疫]** に変更します。

ポリシーを変更するには、「[Defender for Office 365でフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

結果を観察し、調整を行った後、次のセクションに進み、ユーザー偽装によって検出されたメッセージを検疫します。

#### ユーザー偽装保護を調整する

Standardと厳密な設定に基づくフィッシング対策ポリシーの両方で、[**メッセージがユーザー偽装として検出された場合**] の値を [**メッセージの検疫]** に変更します。

[なりすましインサイト](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)を確認して、ユーザーのなりすましの試行として何がブロックされているかを確認してください。

ポリシーを変更するには、「[Defender for Office 365でフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

結果を確認し、調整を行った後、次のセクションに進み、ドメイン偽装によって検出されたメッセージを検疫します。

#### ドメイン偽装保護を調整する

Standardと厳密な設定に基づくフィッシング対策ポリシーの両方で、[**メッセージがドメイン偽装として検出された場合**] の値を [**メッセージの検疫]** に変更します。

[偽装の分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)を確認して、ドメイン偽装試行としてブロックされている内容を確認します。

ポリシーを変更するには、「[Defender for Office 365でフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

結果を確認し、必要に応じて調整を行います。

### 手順 5: ユーザーが報告したメッセージのデータを使用して測定および調整する

パイロット ユーザーが誤検知と偽陰性を報告すると、**Microsoft Defender ポータル**の [申請] ページの [[ユーザー報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)] タブにメッセージが表示されます。 誤ったメッセージを Microsoft に報告して分析し、その情報を使用して、必要に応じてパイロット ポリシーの設定と例外を調整できます。

次の機能を使用して、Defender for Office 365の保護設定を監視および反復処理します。

- [Quarantine](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)
- [脅威のエクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)
- [メール セキュリティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)
- [Defender for Office 365 レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)
- [メール フローの分析情報](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-insights/mail-flow-insights)
- [メール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports)

ユーザーが報告したメッセージに Microsoft 以外のサービスを使用するorganizationは、そのデータをフィードバック ループに統合できます。

### 手順 6: (省略可能) パイロットにユーザーを追加し、反復処理する

問題を見つけて修正すると、さらにユーザーをパイロット グループに追加できます (それに応じて、これらの新しいパイロット ユーザーが既存の保護サービスによるスキャンから除外されます)。 今行うテストが多いほど、後で対処する必要があるユーザーの問題が少なくなります。 この "ウォーターフォール" アプローチにより、organizationの大部分に対してチューニングが可能になり、セキュリティ チームは新しいツールとプロセスに合わせて調整する時間が得られます。

- Microsoft 365 は、組織のポリシーによって高信頼のフィッシング メッセージが許可されている場合にアラートを生成します。 これらのメッセージを識別するには、次のオプションがあります。

    - [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)でのオーバーライド。
    - Threat エクスプローラーでフィルター処理して、メッセージを識別します。
    - 詳細ハンティングでフィルター処理して、メッセージを識別します。

    [管理者の申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)を通じて、できるだけ早く Microsoft に誤検知を報告し、[テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)機能を使用して、これらの誤検知の安全なオーバーライドを構成します。
- また、不要なオーバーライドを調べることもお勧めします。 言い換えると、Microsoft 365 がメッセージに対して提供したであろう評決を見てください。 Microsoft 365 が正しい評決をレンダリングした場合、オーバーライドの必要性は大幅に減少または排除されます。

### ステップ7:Microsoft 365の保護を全ユーザーに拡大し、スパム回避メールフロールールをオフにする

MX レコードを Microsoft 365 を指すように切り替える準備ができたら、このセクションの手順を実行します。

1. パイロット ポリシーを組織全体に適用します。 基本的には、ポリシーを拡張するさまざまな方法があります。

    - [事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシーを使用し、Standard保護プロファイルと厳格な保護プロファイルの間でユーザーを分割します (全員が対象になっていることを確認してください)。 事前設定されたセキュリティ ポリシーは、カスタム脅威ポリシーまたは既定の脅威ポリシーの前に適用されます。 個々のパイロット ポリシーは削除せずにオフにすることができます。

        セキュリティ ポリシーを事前設定する場合の欠点は、作成後に重要な設定の多くを変更できないことです。
    - パイロット中に作成および調整したポリシーのスコープを変更して、すべてのユーザー (たとえば、すべてのドメインのすべての受信者) を含めます。 同じ種類の複数のポリシー (フィッシング対策ポリシーなど) が同じユーザー (個別に、グループ メンバーシップ、または電子メール ドメインによって) に適用される場合は、優先度が最も高い (最も優先度の低い番号) ポリシーの設定のみが適用され、その種類のポリシーの処理が停止されることに注意してください。
2. スパムフィルタリングのメールフロー回避ルール(スパム信頼レベルまたはSCL -1)をオフにしてください。 削除せずにオフにできます。
3. 以前の変更が有効になったことと、Defender for Office 365がすべてのユーザーに対して適切に有効になっていることを確認します。 この時点で、Defender for Office 365のすべての保護機能は、すべての受信者のメールに対して処理できるようになりましたが、そのメールは既存の保護サービスによって既にスキャンされています。

この段階で一時停止すると、より大規模なデータの記録とチューニングを行うことができます。

### 手順 8: MX レコードを切り替える

注:

- ドメインの MX レコードを切り替えると、変更がインターネット全体に反映されるまでに最大 48 時間かかることがあります。
- より高速な応答と可能なロールバック (必要な場合) を有効にするには、DNS レコードの TTL 値を下げることをお勧めします。 切り替えが完了して検証された後、元の TTL 値に戻すことができます。
- 使用頻度の低いドメインの変更から始める必要があります。 大規模なドメインに移行する前に、一時停止と監視を行うことができます。 ただし、これを行った場合でも、セカンダリ SMTP ドメインはポリシー アプリケーションの前にプライマリ ドメインに解決されるため、すべてのユーザーとドメインがポリシーによってカバーされるようにする必要があります。
- 1 つのドメインに対して複数の MX レコードが技術的に機能するため、この記事のすべてのガイダンスに従っている場合は、分割ルーティングを使用できます。 具体的には、すべてのユーザーにポリシーが適用されていることを確認し、バイパススパムフィルタリングメールフロールールは、セットアップ [ステップ3で](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup#step-3-maintain-or-create-the-bypass-spam-filtering-mail-flow-rule)説明されている通り、既存の保護サービスを通過するメールにのみ適用されるようにしてください。 ただし、この構成ではトラブルシューティングがはるかに困難になる動作が導入されるため、通常は特に長時間お勧めしません。
- MX レコードを切り替える前に、保護サービスから Microsoft 365 への受信コネクタで次の設定が有効になっていないことを確認します。 通常、コネクタには次の 1 つ以上の設定が構成されます。
    - **パートナーが Office 365 で認証するために使用する証明書のサブジェクト名がこのドメイン名と一致する必要**があります (*RestrictDomainsToCertificate*)
    - **この IP アドレス範囲内から送信されていないメール メッセージを拒否** する (*RestrictDomainsToIPAddresses*) コネクタの種類が **パートナー** で、これらの設定のいずれかがオンになっている場合、MX レコードを切り替えた後、ドメインへのすべてのメール配信は失敗します。 続行する前に、これらの設定を無効にする必要があります。 コネクタがハイブリッドに使用されるオンプレミス コネクタの場合は、オンプレミス コネクタを変更する必要はありません。 ただし、**パートナー** コネクタの存在をチェックすることもできます。
- 現在のメール ゲートウェイでも受信者の検証が提供されている場合は、ドメインが Microsoft 365 で [\[権限あり\]](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains) として構成されていることをチェックできます。 これにより、不要なバウンス メッセージを防ぐことができます。

準備ができたら、ドメインの MX レコードを切り替えます。 すべてのドメインを一度に移行できます。 または、使用頻度の低いドメインを最初に移行してから、後で残りのドメインを移行することもできます。

いつでもここで一時停止して評価してください。 ただし、スパム回避のメールフロールールをオフにすると、誤検知の際に異なる体験ができるかもしれません。 1 つの一貫性のあるエクスペリエンスを提供できる時間が早いほど、ユーザーとヘルプ デスク チームは、不足しているメッセージのトラブルシューティングを行う必要があるときに、より幸せになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/migrate-to-defender-for-office-365-prepare"} -->
## Office 365 フェーズ 1: 準備のためにMicrosoft Defenderに移行する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare
- Summary: Microsoft 以外の保護サービスまたはデバイスからOffice 365保護のためにMicrosoft Defenderに移行するための前提条件の手順。

| [Image: フェーズ 1: 準備します。]フェーズ 1: 準備 | [\[!\[フェーズ 2: セットアップ。\](media/phase-diagrams/setup.png)\](media/phase-diagrams/setup.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup)[フェーズ 2: 設定](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup) | [\[!\[フェーズ 3: オンボード。\](media/phase-diagrams/onboard.png)\](media/phase-diagrams/onboard.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard)[フェーズ 3: オンボード](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard) |
| --- | --- | --- |
| *あなたはここにいます!* |  |  |

**フェーズ 1:** **[Office 365のMicrosoft Defenderへの移行の](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365#the-migration-process)**準備へようこそ。 この移行フェーズには、次の手順が含まれます。 変更を行う前に、まず既存の保護サービスで設定をインベントリする必要があります。 それ以外の場合は、残りの手順を任意の順序で実行できます。

1. 既存の保護サービスで設定をインベントリする
2. Microsoft 365 で既存の保護構成を確認する
3. メール ルーティングの構成を確認する
4. メッセージを変更する機能を Microsoft 365 に移動する
5. スパムと一括ユーザー エクスペリエンスを定義する
6. 優先度アカウントを特定して指定する

### 既存の保護サービスで設定をインベントリする

既存の保護サービスの設定、ルール、例外などの完全なインベントリは、サブスクリプションを取り消した後に情報にアクセスできない可能性があるため、お勧めします。

**ただし、Defender for Office 365で既存のすべてのカスタマイズを自動的または任意に再作成しないことが非常に重要**です。 せいぜい、不要になった、関連する、または機能しない設定を導入する場合があります。 さらに悪いことに、以前のカスタマイズの一部では、実際には Defender for Office 365でセキュリティの問題が発生する可能性があります。

Defender for Office 365のネイティブ機能と動作のテストと観察によって、最終的に必要なオーバーライドと設定が決まります。 既存の保護サービスの設定を次のカテゴリに整理すると便利な場合があります。

- **接続またはコンテンツのフィルター処理**: Defender for Office 365でこれらのカスタマイズのほとんどは必要ない場合があります。
- **ビジネス ルーティング**: 再作成する必要があるほとんどのカスタマイズは、おそらくこのカテゴリに分類されます。 たとえば、Microsoft 365 でこれらの設定を Exchange メール フロー ルール (トランスポート ルールとも呼ばれます)、コネクタ、スプーフィング インテリジェンスの例外として再作成できます。

古い設定を Microsoft 365 に盲目的に移動する代わりに、ウォーターフォール アプローチをお勧めします。 このアプローチには、ユーザー メンバーシップが増え続けるパイロット フェーズと、セキュリティに関する考慮事項と組織のビジネス ニーズのバランスに基づく監視ベースのチューニングが含まれます。

### Microsoft 365 で既存の保護構成を確認する

前述したように、Microsoft 以外の保護サービスを使用している場合でも、Microsoft 365 に配信されるメールのすべての保護機能を完全にオフにすることは不可能です。 そのため、Microsoft 365 organizationで少なくとも一部の電子メール保護機能が構成されているのは珍しいことではありません。 例:

- 以前は、Microsoft 365 で Microsoft 以外の保護サービスを使用していません。 現在無視されている一部の保護機能を Microsoft 365 で使用して構成している可能性があります。 ただし、これらの設定は、Microsoft 365 で保護機能を有効にするために "ダイヤルを回す" と有効になる可能性があります。
- Microsoft 365 の保護機能には、既存の保護サービスをすり抜けた誤検知（正当なメールが不正なメールとしてマークされること）や検知漏れ（不正なメールが許可されること）に対処するための機能が用意されている場合があります。

Microsoft 365 の既存の保護機能を確認し、不要になった設定を削除または簡略化することを検討してください。 何年も前に必要だったルールまたはポリシー設定により、organizationが危険にさらされ、意図しない保護のギャップが生じる可能性があります。

### メール ルーティングの構成を確認する

- 任意の種類の複雑なルーティング (たとえば、 [一元化されたメール トランスポート](https://learn.microsoft.com/ja-jp/exchange/transport-options)) を使用している場合は、ルーティングを簡素化し、完全に文書化することを検討する必要があります。 特に Microsoft 365 が既にメッセージを受信した後の外部ホップは、構成とトラブルシューティングを複雑にする可能性があります。
- 送信とリレーのメール フローは、この記事の範囲外です。 ただし、次の手順の 1 つ以上を実行する必要がある場合があります。

    - メールの送信に使用するすべてのドメインに適切な SPF レコードがあることを確認します。 詳細については、「 [カスタム クラウド ドメインの有効なメール ソースを識別するための SPF の設定](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)」を参照してください。
    - Microsoft 365 で DKIM 署名を設定することを強くお勧めします。 詳細については、「 [DKIM を設定してクラウド ドメインからメールに署名する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)。
    - Microsoft 365 からメールを直接ルーティングしない場合は、送信コネクタを削除または変更して、そのルーティングを変更する必要があります。
- Microsoft 365 を使用して、オンプレミスの電子メール サーバーからメールを中継することは、それ自体が複雑なプロジェクトになる可能性があります。 簡単な例は、メッセージの大部分を内部受信者に送信し、大量の郵送には使用しないアプリやデバイスの数が少ない場合です。 詳細については [、このガイド](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) を参照してください。 より広範な環境は、より思慮深くする必要があります。 受信者によってスパムと見なされる可能性のあるマーケティングメールやメッセージは許可されません。
- Defender for Office 365には、DMARC レポートを集計するための機能がありません。 Microsoft 365 の DMARC レポートを提供する Microsoft 以外のベンダーを表示するには、Microsoft [Intelligent Security Association (MISA) カタログ](https://www.microsoft.com/misapartnercatalog) にアクセスしてください。

### メッセージを変更する機能を Microsoft 365 に移動する

メッセージを変更するカスタマイズや機能を Microsoft 365 に転送する必要があります。 たとえば、既存の保護サービスは **、外部** 送信者からのメッセージの件名またはメッセージ本文に External タグを追加します。 リンク ラッピング機能を使用すると、一部のメッセージでも問題が発生します。 このような機能を現在使用している場合は、問題を最小限に抑えるための代替手段として、安全なリンクのロールアウトに優先順位を付ける必要があります。

既存の保護サービスでメッセージ変更機能をオフにしない場合は、Microsoft 365 で次の負の結果が発生する可能性があります。

- DKIM が壊れます。 すべての送信者が DKIM に依存しているわけではありませんが、DKIM に依存している送信者は認証に失敗します。
- このガイドの後半の[スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)とチューニング 手順は正しく機能しません。
- 多くの誤検知が発生する可能性があります (良いメールは悪いとマークされています)。

Microsoft 365 で外部送信者識別を再作成するには、次のオプションがあります。

- [Outlook 外部送信者のコールアウト機能](https://techcommunity.microsoft.com/blog/exchange/native-external-sender-callouts-on-email-in-outlook/2250098)と、最初の[連絡先の安全に関するヒント](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#first-contact-safety-tip)。
- メール フロー ルール (トランスポート ルールとも呼ばれます)。 詳細については、「[Exchange Onlineの組織全体のメッセージ免責事項、署名、フッター、またはヘッダー](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/disclaimers-signatures-footers-or-headers)」を参照してください。

Microsoft は業界と協力して、認証済み受信チェーン (ARC) 標準をサポートしています。 現在のメール ゲートウェイ プロバイダーでメッセージ変更機能を有効のままにする場合は、この標準をサポートするプランについて連絡することをお勧めします。

### 現在実施中のフィッシングシミュレーションを考慮する

Microsoft 以外のアクティブなフィッシング シミュレーションがある場合は、メッセージ、リンク、添付ファイルが Defender for Office 365によってフィッシングとして識別されないようにする必要があります。 詳細については、「 [高度な配信ポリシーで Microsoft 以外のフィッシング シミュレーションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-non-microsoft-phishing-simulations-in-the-advanced-delivery-policy)」を参照してください。

### スパムと一括ユーザー エクスペリエンスを定義する

- **検疫と迷惑メール Email フォルダーへの配信**: 悪意のある、確実に危険なメッセージに対する自然で推奨される応答は、メッセージを検疫することです。 しかし、スパムや一括メール ( *灰色のメール*とも呼ばれます) など、有害なメッセージが少ないメッセージをユーザーがどのように処理しますか? これらの種類のメッセージは、ユーザーの迷惑メール Email フォルダーに配信する必要がありますか?

    Standardセキュリティ設定では、通常、これらのリスクの低い種類のメッセージを迷惑メール Email フォルダーに配信します。 この挙動は、多くの一般向けメール サービスと似ています。ユーザーは見当たらないメッセージがある場合、迷惑メール フォルダーを確認し、それらのメッセージを自分で戻すことができます。 または、ユーザーが意図的にニュースレターやマーケティング メールにサインアップした場合は、自分のメールボックスの送信者の登録を解除またはブロックすることを選択できます。

    ただし、多くのエンタープライズ ユーザーは、迷惑メール フォルダーにメールがほとんどない、あってもごくわずかしかない状態に慣れています。 その代わり、これらのユーザーは、見つからないメッセージがないか隔離領域を確認することに慣れています。 検疫では、検疫通知、通知頻度、およびメッセージの表示と解放に必要なアクセス許可に関する問題が発生します。

    最終的には、検疫への配信を優先して迷惑メール Email フォルダーへの電子メールの配信を禁止する場合は、お客様の決定です。 ただし、1 つのことは確かです。Defender for Office 365 でのエクスペリエンスがユーザーが使用されているものと異なる場合は、ユーザーに通知し、基本的なトレーニングを提供する必要があります。 パイロットからの学習を組み込み、電子メール配信の新しい動作に対してユーザーが準備されていることを確認します。
- **必要な一括メールと不要な一括メール**: 多くの保護システムでは、ユーザーが自分で一括メールを許可またはブロックできます。 これらの設定は Microsoft 365 に簡単に移行できないため、VIP とそのスタッフと連携して、Microsoft 365 で既存の構成を再作成することを検討する必要があります。

    現在、Microsoft 365 では、メッセージ ソースに基づいて一括メール (ニュースレターなど) を安全と見なしています。 現在、これらの "安全な" ソースからのメールは一括としてマークされていないため (一括苦情レベルまたは BCL は 0 または 1 です)、これらのソースからのメールをグローバルにブロックすることは困難です。 ほとんどのユーザーにとって、ソリューションは、これらの一括メッセージの登録を個別に解除するか、Outlook を使用して送信者をブロックするように依頼することです。 ただし、一部のユーザーは、一括メッセージ自体のブロックやサブスクライブ解除を好まない場合があります。

    一括メールをフィルター処理するメール フロー ルールは、VIP ユーザーが一括メール自体を管理したくない場合に役立ちます。 詳細については、「 [メール フロー ルールを使用して一括メールをフィルター処理する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-filter-bulk-mail)」を参照してください。

### 優先度アカウントを特定して指定する

この機能を利用できる場合、 **優先度アカウント** と **ユーザー タグ** は、重要な Microsoft 365 ユーザーを特定して、レポートで目立つようにするのに役立ちます。 詳細については、「[Office 365のMicrosoft Defenderのユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」および「[優先度アカウントの管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/migrate-to-defender-for-office-365-setup"} -->
## Office 365 フェーズ 2: セットアップのMicrosoft Defenderに移行する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-setup
- Summary: Microsoft 以外の保護サービスまたはデバイスからOffice 365保護のためにMicrosoft Defenderへの移行を開始する手順を実行します。

| [\[!\[フェーズ 1: 準備します。\](media/phase-diagrams/prepare.png)\](media/phase-diagrams/prepare.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare)[フェーズ 1: 準備](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-prepare) | [Image: フェーズ 2: セットアップ。]フェーズ 2: 設定 | [\[!\[フェーズ 3: オンボード。\](media/phase-diagrams/onboard.png)\](media/phase-diagrams/onboard.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard)[フェーズ 3: オンボード](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard) |
| --- | --- | --- |
|  | *あなたはここにいます!* |  |

**フェーズ 2:** **[Office 365のMicrosoft Defenderへの移行の](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365#the-migration-process)**セットアップへようこそ。 この移行フェーズには、次の手順が含まれます。

1. パイロット ユーザーの配布グループを作成する
2. ユーザーが報告したメッセージ設定を構成する
3. スパム回避メールフロールールを維持または作成してください
4. コネクタの拡張フィルター処理を構成する
5. パイロット脅威ポリシーを作成する

### 手順 1: パイロット ユーザー用の配布グループを作成する

移行の次の側面については、Microsoft 365 で配布グループが必要です。

- **スパムフィルタリングのメールフロー回避ルールの例外**:パイロットユーザーがDefender for Office 365の保護効果を最大限に受けられるようにしたいため、Defender for Office 365で受信メッセージをスキャンする必要があります。 この結果は、Microsoft 365の適切な配布グループでパイロットユーザーを定義し、これらのグループをスパムフィルタリングのメールフロー回避ルールの例外として設定することで得られます。

    [「オンボード 手順 2: (省略可能)既存の保護サービスによるフィルター処理からパイロット ユーザーを除外する」](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365-onboard#step-2-optional-exempt-pilot-users-from-filtering-by-your-existing-protection-service)で説明したように、これらの同じパイロット ユーザーが既存の保護サービスによるスキャンを除外することを検討する必要があります。 既存の保護サービスでフィルター処理を行う可能性を排除し、Defender for Office 365のみに依存することは、移行が完了した後に何が起こるかを最も適切かつ最も近く表現することです。
- **Office 365保護機能に対する特定の Defender のテスト**: パイロット ユーザーの場合でも、すべてを一度にオンにしたくありません。 パイロット ユーザーに有効な保護機能に段階的なアプローチを使用すると、トラブルシューティングと調整が簡単になります。 この方法を念頭に置いて、次の配布グループをお勧めします。

    - **安全な添付ファイルのパイロット グループ**: たとえば、 **MDOPilot\_SafeAttachments**
    - **安全なリンクのパイロット グループ**: たとえば、 **MDOPilot\_SafeLinks**
    - **標準のスパム対策ポリシーとフィッシング対策ポリシーの設定用パイロット グループ**: たとえば、**MDOPilot\_SpamPhish\_Standard**
    - **厳密なスパム対策ポリシーとフィッシング対策ポリシー設定のパイロット グループ**: たとえば、 **MDOPilot\_SpamPhish\_Strict**

わかりやすくするために、この記事全体でこれらの特定のグループ名を使用しますが、独自の名前付け規則を自由に使用できます。

テストを始める準備ができたら、これらのグループをスパ ム回避メールフロールールの例外として追加してください。 Defender for Office 365のさまざまな保護機能のポリシーを作成するときは、ポリシーが適用されるユーザーを定義する条件としてこれらのグループを使用します。

**注**:

- Standardと Strict という用語は、[推奨されるメールとコラボレーションのセキュリティ設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)に由来します。これは、[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)でも使用されます。 理想的には、Standardと厳密な事前設定されたセキュリティ ポリシーでパイロット ユーザーを定義するように指示しますが、これを行うことはできません。 どうしてでしょうか? 事前設定されたセキュリティ ポリシー (特にメッセージに対して実行されるアクション) の設定をカスタマイズできないためです。 移行テスト中に、メッセージに対して Defender for Office 365が何を行うかを確認し、それが目的の結果であることを確認し、ポリシー構成を調整して、それらの結果を許可または禁止する必要があります。

    そのため、事前設定されたセキュリティ ポリシーを使用する代わりに、類似の設定を使用してカスタム脅威ポリシーを手動で作成しますが、場合によっては、Standardの設定と厳密な事前設定されたセキュリティ ポリシーの設定とは異なる場合があります。
- Standardまたは厳密な推奨値とは**大きく**異なる設定を試す場合は、これらのシナリオでパイロット ユーザーに対して追加および特定の配布グループを作成して使用することを検討する必要があります。 Configuration Analyzer を使用して、設定のセキュリティを確認できます。 手順については、「 [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)」を参照してください。

    ほとんどの組織にとって最善の方法は、推奨されるStandard設定と密接に一致するポリシーから開始することです。 利用可能な時間枠で行うことができる限り多くの観察とフィードバックの後で、後でより積極的な設定に移動できます。 偽装保護と迷惑メール Email フォルダーへの配信と検疫への配信には、カスタマイズが必要になる場合があります。

    カスタマイズしたポリシーを使用する場合は、移行の推奨設定が含まれているポリシーの *前に* 適用されていることを確認してください。 ユーザーが同じ種類の複数のポリシー (フィッシング対策など) で識別された場合は、その種類のポリシーが 1 つだけユーザーに適用されます (ポリシーの優先順位の値に基づいて)。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

### 手順 2: ユーザーが報告したメッセージ設定を構成する

ユーザーが Defender for Office 365 から誤検知または偽陰性を報告する機能は、移行の重要な部分です。

ユーザーが悪意がある、または悪意がないと報告したメッセージを受信する Exchange Online メールボックスを指定できます。 手順については、「 [ユーザーが報告した設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。 このメールボックスは、ユーザーが Microsoft に送信したメッセージのコピーを受け取ることができます。または、メールボックスは Microsoft に報告せずにメッセージを傍受できます (セキュリティ チームは、メッセージを手動で分析して送信できます)。 ただし、インターセプト アプローチでは、サービスが自動的に調整および学習することはできません。

また、パイロットのすべてのユーザーが、Office 365の Defender から不適切な判定を受けたメッセージを報告するサポートされている方法があることを確認する必要があります。 これらのオプションには以下のものがあります。

- [Outlook の組み込みレポート ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)
- [サポートされている Microsoft 以外のレポート ツール](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#message-submission-format-for-non-microsoft-reporting-tools)。

    ヒント

    [Defender for Office 365 Plan 2 の攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)では、Microsoft 以外のツールによって報告されたシミュレーション メッセージは、攻撃シミュレーション レポートにはキャプチャされません。

この手順の重要性を過小評価しないでください。 ユーザーから報告されたメッセージからのデータは、移行の前後に一貫性のある優れたエンド ユーザー エクスペリエンスを確認するために必要なフィードバック ループを提供します。 このフィードバックは、情報に基づいたポリシー構成の決定を行い、移行がスムーズに進んだデータに基づくレポートを管理に提供するのに役立ちます。

組織全体の経験に基づくデータに頼るのではなく、これまで複数の移行で、1人のユーザーの否定的な体験に基づく感情的な憶測が生じてきました。 さらに、フィッシング シミュレーションを実行している場合は、ユーザーからのフィードバックを使用して、調査が必要になる可能性のあるリスクが発生した場合に通知することができます。

### ステップ3:スパム回避メールフロールールの維持または作成

受信メールはMicrosoft 365の前に設置された別の保護サービスを通じてルーティングされるため、すでにすべての入郵物に対するスパムフィルタリングを回避するメールフロールール(トランスポートルールとも呼ばれる)がExchange Onlineに存在している可能性が高いです(スパム信頼度レベル(SCL -1)。 ほとんどの非Microsoft保護サービスは、Microsoft 365の顧客に対してこのバイパスルールを推奨しています。

Microsoftのフィルタリングスタックを上書きする他の仕組み(例えばIP許可リスト)を使っている場合は、Microsoft 365へのすべてのインターネットメールが非Microsoftの保護サービスから発信されている(インターネットから直接メールが流れない)であれば、スパムフィルタリングのメール**フロールールを**回避することを推奨しますMicrosoft 365)。

スパム回避のメールフロールールは、以下の理由で移行時に重要です:

- [Threat エクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を使用すると、既存の保護サービスの結果に影響を与えずに、Microsoft スタックのどの機能がメッセージに対して動作していた*かを*確認できます。
- Microsoft 365フィルタリングスタックで保護される人を、スパムフィルタリングのメールフロールールを回避する例外を設定することで、徐々に調整できます。 例外は、この記事の後半で推奨するパイロット配布グループのメンバーです。

    MX レコードを Microsoft 365 に切り替える前または間に、このルールを無効にして、organization内のすべての受信者に対して Microsoft 365 保護スタックの完全な保護を有効にします。

詳細については、「 [メール フロー ルールを使用してメッセージ内の SCL を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)」を参照してください。

**注**:

- インターネットメールを既存の**保護サービスを通じて**Microsoft 365に直接流すことを同時に許可する予定なら、スパム回避のメールフロールールを既存の保護サービスを経由したメールのみに制限する必要があります。 Microsoft 365 のユーザー メールボックスにフィルター処理されていないインターネット メールのランディングは必要ありません。

    既存の保護サービスで既にスキャンされたメールを正しく識別するには、スパム回避のメールフロールールに条件を追加できます。 例:

    - **クラウドベースの保護サービスでは**: 組織に固有のヘッダーとその値を使用できます。 ヘッダーを持つメッセージは、Microsoft 365 によってスキャンされません。 ヘッダーのないメッセージは Microsoft 365 によってスキャンされます
    - **オンプレミスの保護サービスまたはデバイスの場合**: ソース IP アドレスを使用できます。 ソース IP アドレスからのメッセージは、Microsoft 365 によってスキャンされません。 ソース IP アドレスから送信されたものではないメッセージは、Microsoft 365 によってスキャンされます。
- メールがフィルター処理されるかどうかを制御するために MX レコードのみに依存しないでください。 送信者は MX レコードを簡単に無視し、Microsoft 365 に直接メールを送信できます。

### 手順 4: コネクタの拡張フィルター処理を構成する

最初に、既存の保護サービスから Microsoft 365 へのメール フローに使用される [コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) ( *リストのスキップ*とも呼ばれます) を構成します。 [\[受信メッセージ\] レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-inbound-messages-and-outbound-messages-reports)を使用すると、コネクタの識別に役立ちます。

Defender for Office 365では、インターネット メッセージが実際にどこから送信されたのかを確認するには、コネクタの強化されたフィルター処理が必要です。 コネクタのフィルター処理の強化により、Microsoft フィルタリング スタックの精度が大幅に向上します (特に、[脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)と[自動調査 & 応答 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) の[スプーフィング インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)、侵害後機能)。

コネクタの拡張フィルター処理を正しく有効にするには、受信メールを Microsoft 365 にルーティングする \*\***all\*\*** 以外のサービスやオンプレミスのメール システム ホストの**パブリック** IP アドレスを追加する必要があります。

コネクタの拡張フィルター処理が機能していることを確認するには、受信メッセージに次のヘッダーの一方または両方が含まれていることを確認します。

- `X-MS-Exchange-SkipListedInternetSender`
- `X-MS-Exchange-ExternalOriginalInternetSender`

### 手順 5: パイロット脅威ポリシーを作成する

運用ポリシーを作成することで、すべてのユーザーに適用されていない場合でも、[脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)などの侵害後の機能をテストし、セキュリティ対応チームのプロセスに Defender for Office 365を統合することをテストできます。

重要

ポリシーのスコープは、ユーザー、グループ、またはドメインに設定できます。 3 つのポリシーすべてに一致するユーザーのみがポリシーのスコープに含まれるため、1 つのポリシーに 3 つすべてを混在することはお勧めしません。 パイロット ポリシーの場合は、グループまたはユーザーを使用することをお勧めします。 運用ポリシーの場合は、ドメインを使用することをお勧めします。 ユーザーがポリシーのスコープ内に入るかどうかを判断するのは、ユーザーのプライマリ 電子メール ドメイン **だけ** であることを理解することが非常に重要です。 そのため、ユーザーのセカンダリ ドメインの MX レコードを切り替える場合は、プライマリ ドメインもポリシーでカバーされていることを確認します。

#### パイロットの安全な添付ファイル ポリシーを作成する

[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) は、MX レコードを切り替える前に有効化してテストするのが最も簡単な Defender for Office 365 の機能です。 安全な添付ファイルには、次の利点があります。

- 最小限の構成。
- 誤検知の可能性が非常に低い。
- これはアンチマルウェア保護と似ており、常にオンでスパムフィルタリングのメールフロールールの影響を受けません。

推奨される設定については、「 [推奨される安全な添付ファイルのポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-attachments-policy-settings)」を参照してください。 標準の推奨事項と厳格な推奨事項は同じです。 ポリシーを作成するには、「 [安全な添付ファイル ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)」を参照してください。 ポリシーの条件 (ポリシーが適用されるユーザー) として、グループ **MDOPilot\_SafeAttachments** を使用してください。

注:

**組み込みの保護**プリセットセキュリティ ポリシーは、安全な添付ファイル ポリシーで定義されていないすべての受信者に安全な添付ファイルの保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

#### パイロットの安全なリンク ポリシーを作成する

注:

既にラップまたは書き換えられたリンクのラップや書き換えはサポートされていません。 現在の保護サービスが既にメール メッセージ内のリンクをラップまたは書き換える場合は、パイロット ユーザーに対してこの機能をオフにする必要があります。 これが発生しないようにする 1 つの方法は、安全なリンク ポリシーで他のサービスの URL ドメインを除外することです。

安全なリンクの誤検知の可能性も非常に低いですが、安全な添付ファイルよりもパイロット ユーザーの数が少ない場合に、この機能をテストすることを検討する必要があります。 この機能はユーザー エクスペリエンスに影響するため、ユーザーを教育する計画を検討する必要があります。

推奨される設定については、「 [安全なリンクのポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-links-policy-settings)」を参照してください。 標準の推奨事項と厳格な推奨事項は同じです。 ポリシーを作成するには、「 [安全なリンク ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)」を参照してください。 ポリシーの条件として **MDOPilot\_SafeLinks** グループ (ポリシーが適用されるユーザー) を使用してください。

注:

**組み込みの保護**プリセットセキュリティ ポリシーは、安全なリンク ポリシーで定義されていないすべての受信者に安全なリンク保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

#### パイロットスパム対策ポリシーを作成する

パイロット ユーザーに対して 2 つのスパム対策ポリシーを作成します。

- 「Standard」設定を使用するポリシー。 ポリシーの条件として **MDOPilot\_SpamPhish\_Standard** グループを使用します (ポリシーが適用されるユーザー)。
- 厳密な設定を使用するポリシー。 **ポリシーの**条件 (ポリシーが適用されるユーザー) として、グループ MDOPilot\_SpamPhish\_Strictを使用します。 このポリシーは、Standard設定のポリシーよりも優先度が高い (数値が小さい) 必要があります。

推奨されるStandardと厳密な設定については、「[推奨されるスパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。 ポリシーを作成するには、「 [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

#### パイロットフィッシング対策ポリシーを作成する

パイロット ユーザーに対して 2 つのフィッシング対策ポリシーを作成します。

- 次に説明するように偽装検出アクションを除き、Standard設定を使用するポリシー。 ポリシーの条件として **MDOPilot\_SpamPhish\_Standard** グループを使用します (ポリシーが適用されるユーザー)。
- 以下で説明するように偽装検出アクションを除き、厳密な設定を使用するポリシー。 **ポリシーの**条件 (ポリシーが適用されるユーザー) として、グループ MDOPilot\_SpamPhish\_Strictを使用します。 このポリシーは、Standard設定のポリシーよりも優先度が高い (数値が小さい) 必要があります。

スプーフィング検出の場合、推奨されるStandardアクションは[**受信者の迷惑メール Email フォルダーにメッセージを移動**する]、推奨される [厳格なアクション**] は [メッセージの検疫]** です。 スプーフィング インテリジェンスの分析情報を使用して結果を確認します。 オーバーライドについては、次のセクションで説明します。 詳細については、「 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)」を参照してください。

なりすまし検出については、パイロット ポリシーでは推奨される Standard および Strict のアクションを無視してください。 代わりに、[次の設定に **対してアクションを適用しない** ] の値を使用します。

- **ユーザー偽装としてメッセージが検出された場合**
- **偽装ドメインとしてメッセージが検出された場合**
- **メールボックス インテリジェンスが偽装ユーザーを検出した場合**

インパーソネーションの分析情報を使用して、結果を確認します。 詳細については、「[Defender for Office 365 の偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)」を参照してください。

なりすまし保護を調整し (許可とブロックを調整)、各なりすまし保護アクションを有効にして、メッセージを検疫に送るか、迷惑メール フォルダーに移動するようにします (Standard または Strict の推奨事項に基づいて)。 結果を確認し、必要に応じて設定を調整します。

詳細については、次の記事を参照してください。

- [スプーフィング対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)
- [フィッシング対策ポリシーの偽装設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)
- [Defender for Office 365でフィッシング対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/office-365-ti"} -->
## Office 365のMicrosoft Defenderでの脅威調査 & 対応機能 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/office-365-ti
- Summary: Office 365 プランのMicrosoft Defenderでの脅威の調査と対応の機能について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)での脅威の調査と対応機能は、セキュリティ アナリストと管理者が、organizationのビジネス ユーザー向け Microsoft 365 を次の方法で保護するのに役立ちます。

- サイバー攻撃を簡単に特定、監視、理解できるようにする。
- Exchange Online、SharePoint、OneDrive、Microsoft Teamsの脅威に迅速に対処するのに役立ちます。
- セキュリティ運用がorganizationに対するサイバー攻撃を防ぐのに役立つ分析情報と知識を提供する。
- 重要な電子メール ベース[の脅威に対するOffice 365での自動調査と対応](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)の採用。

脅威の調査と対応の機能は、Microsoft Defender ポータルで使用できる脅威と関連する対応アクションに関する分析情報を提供します。 これらの分析情報は、organizationのセキュリティ チームが電子メールまたはファイルベースの攻撃からユーザーを保護するのに役立ちます。 この機能は、信号を監視し、ユーザー アクティビティ、認証、電子メール、侵害された PC、セキュリティ インシデントなど、複数のソースからデータを収集するのに役立ちます。 ビジネス意思決定者とセキュリティ運用チームは、この情報を使用して、organizationに対する脅威を理解して対応し、知的財産を保護することができます。

### 脅威の調査と対応ツールについて知る

https://security.microsoft.comのMicrosoft Defender ポータルの脅威調査と対応機能は、次のような一連のツールと応答ワークフローです。

- Explorer
- インシデント
- [攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)
- [自動調査および対応](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)

#### Explorer

[エクスプローラー (およびリアルタイム検出)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を使用して、脅威を分析し、時間の経過に伴う攻撃の量を確認し、脅威ファミリ、攻撃者インフラストラクチャなどのデータを分析します。 エクスプローラー (脅威エクスプローラーとも呼ばれます) は、セキュリティ アナリストの調査ワークフローの出発点です。

[Image: 脅威エクスプローラー ページ]

https://security.microsoft.com の Microsoft Defender ポータルでこのレポートを表示して利用するには、**メール & コラボレーション**&gt;**エクスプローラー** に移動します。 または、エクスプローラー ページに直接移動するには、を使用します。

##### Office 365 脅威インテリジェンス接続

この機能は、アクティブなOffice 365 E5、G5、Microsoft 365 E5、G5 サブスクリプション、または脅威インテリジェンス アドオンがある場合にのみ使用できます。 詳細については、Office 365 Enterprise E5 製品ページを参照してください。

Microsoft Defender for Office 365からのデータはMicrosoft Defenderに組み込まれ、Office 365メールボックスとWindows デバイスで包括的なセキュリティ調査が行われます。

#### インシデント

[インシデント] リスト (これは調査とも呼ばれます) を使用して、フライト セキュリティ インシデントの一覧を表示します。 インシデントは、疑わしい電子メール メッセージなどの脅威を追跡し、さらに調査と修復を行うために使用されます。

[Image: Office 365の現在の脅威インシデントの一覧]

https://security.microsoft.comのMicrosoft Defender ポータルでorganizationの現在のインシデントの一覧を表示するには、[**インシデント & アラート**&gt;**Incidents**] に移動します。 または、[ **インシデント** ] ページに直接移動するには、 https://security.microsoft.com/incidentsを使用します。

#### 攻撃シミュレーション トレーニング

攻撃シミュレーション トレーニングを使用して、organizationで現実的なサイバー攻撃を設定して実行し、実際のサイバー攻撃がビジネスに影響を与える前に脆弱なユーザーを特定します。 詳細については、「 [フィッシング攻撃をシミュレートする](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)」を参照してください。

https://security.microsoft.com の Microsoft Defender ポータルでこの機能を表示して使用するには、**Email & collaboration**&gt;**Attack simulation training** に移動します。 または、攻撃シミュレーション トレーニング ページに直接移動するには、を使用します。

#### 自動調査および対応

自動調査と対応 (AIR) 機能を使用して、コンテンツ、デバイス、およびorganizationの脅威から危険にさらされているユーザーを関連付ける時間と労力を節約します。 AIR プロセスは、特定のアラートがトリガーされたとき、またはセキュリティ運用チームによって開始されるたびに開始できます。 詳細については、「[Office 365 Plan 2 のMicrosoft Defenderの自動調査と応答 (AIR) の例](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples)」を参照してください。

### 脅威インテリジェンスウィジェット

Office 365 Plan 2 オファリングのMicrosoft Defenderの一環として、セキュリティ アナリストは既知の脅威に関する詳細を確認できます。 これは、ユーザーを安全に保つために実行できる追加の予防措置/手順があるかどうかを判断するのに役立ちます。

[Image: 最近の脅威に関する情報を示す [セキュリティ傾向] ウィンドウ]

### これらの機能を取得するにはどうすればよいですか?

Microsoft 365 の脅威の調査と対応の機能は、Enterprise E5 または特定のサブスクリプションのアドオンとして含まれる Office 365 プラン 2 のMicrosoft Defenderに含まれています。 詳細については、「[Defender for Office 365 Plan 1 と Plan 2 のチート シート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)」を参照してください。

### 必要な役割と権限

Office 365のMicrosoft Defenderでは、ロールベースのアクセス制御が使用されます。 アクセス許可は、Microsoft Entra ID、Microsoft 365 管理センター、またはMicrosoft Defender ポータルの特定のロールを介して割り当てられます。

ヒント

セキュリティ管理者などの一部のロールは、Microsoft Defender ポータルで割り当てることができますが、代わりにMicrosoft 365 管理センターまたはMicrosoft Entra IDのいずれかを使用することを検討してください。 ロール、ロール グループ、およびアクセス許可の詳細については、次のリソースを参照してください。

- [Microsoft Defender ポータルでのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)
- [Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)
- [Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)

| アクティビティ | ロールと権限 |
| --- | --- |
| Microsoft Defender 脆弱性の管理 ダッシュボードを使用する  最近または現在の脅威に関する情報を表示する | 以下のいずれか: <br>- **グローバル管理者**^\*^<br>- **セキュリティ管理者**<br>- **セキュリティ リーダー**<br><br> これらのロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 |
| [エクスプローラー (およびリアルタイム検出) を](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)使用して脅威を分析する | 以下のいずれか: <br>- **グローバル管理者**^\*^<br>- **セキュリティ管理者**<br>- **セキュリティ リーダー**<br><br> これらのロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 |
| インシデントの表示 (調査とも呼ばれます)  インシデントに電子メール メッセージを追加する | 以下のいずれか: <br>- **グローバル管理者**^\*^<br>- **セキュリティ管理者**<br>- **セキュリティ リーダー**<br><br> これらのロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 |
| インシデントで電子メール アクションをトリガーする  疑わしいメール メッセージを検索して削除する | 以下のいずれか: <br>- **グローバル管理者**^\*^<br>- **セキュリティ管理者** と **検索と消去** の役割<br><br>**グローバル管理者**^\*^**およびセキュリティ管理者**ロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 **検索と消去**ロールは、Microsoft 365 Defender ポータル () の https://security.microsoft.com で割り当てられている必要があります。 |
| Office 365 プラン 2 のMicrosoft DefenderとMicrosoft Defender for Endpointの統合  Office 365 プラン 2 のMicrosoft Defenderを SIEM サーバーと統合する | Microsoft Entra ID () または Microsoft 365 管理センター (^\*^) で割り当てられた **グローバル管理者**https://portal.azure.com または https://admin.microsoft.com ロール。  --- **プラス** ---  追加のアプリケーション ([Microsoft Defender セキュリティ センター](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/user-roles)や SIEM サーバーなど) で割り当てられた適切なロール。 |
| 検疫済みメールのメール プレビュー/ダウンロード .emlの表示 (検疫済みメールのみを表示/ダウンロード) | 以下のいずれか: <br>- **グローバル管理者**^\*^<br>- **セキュリティ管理者**<br>- **セキュリティ リーダー**<br><br> これらのロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 |
| エクスプローラーで任意のメールのプレビューを表示したり、.eml をダウンロードしたりする | 以下のいずれか: <br>- **セキュリティ管理者**<br>- **セキュリティ リーダー**<br><br> これらのロールは、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) で割り当てることができます。 |

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-delegated-from-addresses-inventory"} -->
## アウトバウンド スパム ポリシーの委任された From アドレスを一覧表示する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-delegated-from-addresses-inventory
- Summary: Exchange Online PowerShell を使用して「Send As」および「Send on behalf」のアクセス許可を一覧化し、委任された差出人 (From) アドレスを送信スパム対策ポリシーに対応付けることができます。

Tip

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

発信のスパムポリシーの制限は、認証済み送信者だけでなく、各メッセージの **From** フィールド( `5322.From` アドレスまたはP2送信者とも呼ばれる)のアドレスに依存します。 詳細については、[「名前を指定して送信」権限および「代理送信」権限に適用される送信スパム ポリシーの制限](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-send-as-send-on-behalf)をご覧ください。

送信権限の委任リストは、以下の通りに役立ちます:

- メールボックスやグループアドレスからメールを送れる人を特定しましょう。
- 予期せぬ送信制限を調査しましょう。
- 委任されたFromアドレスが適切なアウトバウンドスパムポリシーでカバーされているかを確認してください。

以下の委任権限をインベントリに含めてください:

- メールボックスやグループに割り当てられた**「名前で送信**」の権限。
- メールボックス、ディストリビューショングループ、動的ディストリビューショングループ、メール対応セキュリティグループ、Microsoft 365 グループに割り当てられた権限を代**使**して送信します。

次の点に留意してください。

- **フルアクセス** 権限は除外されます。なぜなら、メールボックスからメールを送信する権限が与えられないからです。
- 代理人が同じ対象に対して **Send As** と **Send on behalf** の両方のアクセス許可を持っている場合は、**Send As** が優先されます。

### 始める前の準備

- Exchange Online PowerShell に接続します。 手順については、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事のコマンドを実行する前に権限が割り当てられている必要があります。 以下のオプションがあります。
    - [Exchange Online権限](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):**View-Only Recipients**の役割が割り当てられたロールグループのメンバーシップ。 デフォルトでは、その役割は **組織管理**、 **View-Only 組織管理**、 **コンプライアンス管理**、 **衛生管理**、 **ヘルプデスク** の役割グループに割り当てられます。
    - [Microsoft Entra権限](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal):**グローバル管理者**^\*^、**Exchange管理者**、**Exchange受信管理者**、**グローバルリーダー**の役割に所属すると、受信者*への読み取りアクセスや*他の機能の権限がMicrosoft 365に付与されます。

        Important

        ^\*^ Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は、非常に特権の高いロールであり、緊急シナリオや別のロールを使用できない場合に制限する必要があります。

### インベントリの Send As 権限

「Send As」の割り当ては受信者の権限として保存されているため、組織全体で在庫管理が可能です。 以下のExchange Online PowerShellコマンドはSend As割り当てを返し、組み込みの`NT AUTHORITY\SELF`と`NT AUTHORITY\SYSTEM`トラスティーを除外し、結果をソートします:

```powershell
Get-EXORecipientPermission -AccessRights SendAs -ResultSize Unlimited | Where-Object { $_.Trustee -ne "NT AUTHORITY\SELF" -and $_.Trustee -ne "NT AUTHORITY\SYSTEM" } | Select-Object Identity, Trustee, AccessRights | Sort-Object Identity, Trustee
```

出力には、次のフィールドが含まれます。

- *ID* は、委任された差出人アドレスとして使用できるメールボックスまたはグループ アドレスです。
- *Trustee* は、“Send As” 権限が付与されているユーザーまたはメール対応セキュリティ グループです。

結果をCSVファイルにエクスポートするには、 &lt;PathAndFilename&gt; をCSVファイルの希望する名前と場所に置き換え、コマンドの最後に ` | Export-Csv -Path "<PathAndFilename>.csv" -NoTypeInformation` を追加します。

詳細については、 [Get-EXORecipientPermission](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-exorecipientpermission)をご覧ください。

### インベントリの代理送信権限

代理送信の割り当ては、受信者オブジェクトの *GrantSendOnBehalfTo* プロパティに保存されます。 これらの割り当てを収集するスクリプトは長いため、スクリプトファイルとして保存し、Exchange Online PowerShellで実行してください:

1. 次のコードブロックのコードをノートパッドのようなプレーンテキストエディタにコピーします。
2. ファイルは拡張子が .ps1(例: `GetSendOnBehalf.ps1`)で、見つけやすい場所(例: `C:\Data\`)に保存してください。
3. PowerShell Exchange Onlineで、次のコマンドを実行します。

    ```powershell
    & "C:\Data\GetSendOnBehalf.ps1"
    ```

スクリプトはメールボックス、配布グループ、動的配布グループ、Microsoft 365 グループから割り当てを収集し、各委任ごとに1行を返します。

```powershell
$sendOnBehalfPermissions = @()

# Mailboxes
Get-EXOMailbox -ResultSize Unlimited -Properties GrantSendOnBehalfTo |
    Where-Object { $_.GrantSendOnBehalfTo.Count -gt 0 } |
    ForEach-Object {
        $target = $_
        foreach ($delegate in $target.GrantSendOnBehalfTo) {
            $sendOnBehalfPermissions += [PSCustomObject]@{
                Permission        = "Send on behalf"
                FromAddress       = $target.PrimarySmtpAddress
                FromDisplayName   = $target.DisplayName
                FromRecipientType = $target.RecipientTypeDetails
                Delegate          = $delegate
            }
        }
    }

# Distribution groups
Get-DistributionGroup -ResultSize Unlimited |
    Where-Object { $_.GrantSendOnBehalfTo.Count -gt 0 } |
    ForEach-Object {
        $target = $_
        foreach ($delegate in $target.GrantSendOnBehalfTo) {
            $sendOnBehalfPermissions += [PSCustomObject]@{
                Permission        = "Send on behalf"
                FromAddress       = $target.PrimarySmtpAddress
                FromDisplayName   = $target.DisplayName
                FromRecipientType = $target.RecipientTypeDetails
                Delegate          = $delegate
            }
        }
    }

# Dynamic distribution groups
Get-DynamicDistributionGroup -ResultSize Unlimited |
    Where-Object { $_.GrantSendOnBehalfTo.Count -gt 0 } |
    ForEach-Object {
        $target = $_
        foreach ($delegate in $target.GrantSendOnBehalfTo) {
            $sendOnBehalfPermissions += [PSCustomObject]@{
                Permission        = "Send on behalf"
                FromAddress       = $target.PrimarySmtpAddress
                FromDisplayName   = $target.DisplayName
                FromRecipientType = $target.RecipientTypeDetails
                Delegate          = $delegate
            }
        }
    }

# Microsoft 365 Groups
Get-UnifiedGroup -ResultSize Unlimited |
    Where-Object { $_.GrantSendOnBehalfTo.Count -gt 0 } |
    ForEach-Object {
        $target = $_
        foreach ($delegate in $target.GrantSendOnBehalfTo) {
            $sendOnBehalfPermissions += [PSCustomObject]@{
                Permission        = "Send on behalf"
                FromAddress       = $target.PrimarySmtpAddress
                FromDisplayName   = $target.DisplayName
                FromRecipientType = "Microsoft 365 Group"
                Delegate          = $delegate
            }
        }
    }

$sendOnBehalfPermissions |
    Sort-Object FromAddress, Delegate |
    Format-Table -AutoSize
```

結果をCSVファイルにエクスポートするには、最後の `Format-Table -AutoSize` コマンドを `Export-Csv -Path "<PathAndFilename>.csv" -NoTypeInformation`に置き換え、 &lt;PathAndFilename&gt; はCSVファイルの希望する名前と場所です。

注

動的配布グループの場合、 *GrantSendOnBehalfTo* プロパティはディレクトリ識別子を返します。 代わりにわかりやすい表示名を返すには、*Get-DynamicDistributionGroup* を **IncludeGrantSendOnBehalfToWithDisplayNames** スイッチを指定して実行します。

### グループごとに割り当てられた権限を確認しましょう

目録には、直接許可を受けた受託者のみが報告されています。 トラスティーはグループであるため、名前が結果に現れなくてもメンバーを通じて委任された送信権を継承できます。

各グループ理事について:

- グループベースの権限割り当てがまだ必要かどうかを判断してください。
- グループの現メンバーを確認しましょう。 このセクションのコマンドはネストされたグループを自動的に展開するため、入れ子化されたグループのメンバーも結果に含まれます。
- 委任されたアドレスからメールを送信できる効果的なユーザーを記録しましょう。

グループのすべてのメンバー(入れ子状グループのメンバーを含む)をリストアップするには、 &lt;GroupName&gt; をグループ名、別名、またはメールアドレスに置き換え、次のコマンドを実行します。

```powershell
function Get-AllGroupMembers ($GroupIdentity) {$members = Get-DistributionGroupMember -Identity $GroupIdentity -ResultSize Unlimited; foreach ($member in $members) {if ($member.RecipientType -like "*Group*") { Get-AllGroupMembers $member.PrimarySmtpAddress} else {$member}}}; Get-AllGroupMembers "<GroupName>" | Select-Object DisplayName, PrimarySmtpAddress, RecipientType -Unique
```

### 委任されたアクセス許可を送信スパム ポリシーに対応付ける

インベントリ結果を使って、実効的な代理者、委任された送信者アドレス、委任された権限タイプ、そしてその送信者アドレスに適用される発信スパムポリシーとの間のマッピングを構築しましょう。 例えば次が挙げられます。

| 効果的な代議員 | 委任された From アドレス | 許可 | From アドレスの送信スパム ポリシー |
| --- | --- | --- | --- |
| `sender@contoso.com` | `shared@contoso.com` | 代理送信 | デフォルトのアウトバウンドスパムポリシー |
| `sender@contoso.com` | `sales@contoso.com` | 代理で送信してください | 大量送信者 |

各ユーザーについて比較してください:

- ユーザー自身の送信元アドレス。
- ユーザーが日常的に使用するすべての委任されたフロムアドレス。
- グループメンバーシップを通じて取得した権限の委任。
- ネストされたグループを通じて委任された権限を取得しました。

異なるポリシーで制限や制限措置が異なる場合、ユーザーは委任されたアドレスからメールを送信する際に予期せぬ制限に遭遇する可能性があります。 ポリシーの補償範囲を調整するには、「 [アウトバウンドスパムポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-high-risk-delivery-pool-about"} -->
## アウトバウンド配信プール - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about
- Summary: 配信プールを使用して、Microsoft 365 データセンターの電子メール サーバーの評判を保護する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft 365 データセンター内のEmailサーバーは、スパムの送信に対して一時的に有罪になる可能性があります。 たとえば、Microsoft 365 経由で送信メールを送信したり、Microsoft 365 アカウントを侵害したりする、オンプレミスのメール organizationでのマルウェアや悪意のあるスパム攻撃などです。 また、攻撃者は、Microsoft 365 転送を介してメッセージを中継することで、検出を回避しようとします。

これらのシナリオでは、影響を受ける Microsoft 365 データセンター サーバーの IP アドレスが Microsoft 以外のブロックリストに表示される可能性があります。 これらのブロックリストを使用する宛先メール組織は、これらの Microsoft 365 メッセージ ソースからのメールを拒否します。

### リスクの高い配信プール

IP アドレスがブロックされないようにするために、スパムと判断された Microsoft 365 データセンター サーバーからの送信メッセージはすべて *、リスクの高い配信プール*を介して送信されます。

高リスク配信プールは、送信メール用の個別の IP アドレス プールであり、"低品質" メッセージ (スパムや [バックスキャッター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-backscatter-about)など) の送信にのみ使用されます。 高リスク配信プールを使用すると、送信メールの通常の IP アドレス プールがスパムを送信するのを防ぐことができます。 送信メールの通常の IP アドレス プールでは、"高品質" メッセージを送信する評判が維持されるため、これらの IP アドレスが IP ブロックリストに表示される可能性が低くなります。

リスクの高い配信プール内の IP アドレスが IP ブロックリストに配置される可能性は残りますが、この動作は設計上の問題です。 多くの電子メール組織はリスクの高い配信プールからのメッセージを受け入れないので、目的の受信者への配信は保証されません。

詳細については、「[送信スパムの制御](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)」および「[Exchange Onlineの送信送信制限のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-sending-limits-troubleshoot)」を参照してください。

注:

ソース メール ドメインに A レコードがなく、パブリック DNS で MX レコードが定義されていないメッセージは、スパムや送信制限の処理に関係なく、リスクの高い配信プールを通じて常にルーティングされます。

次の制限を超えるメッセージはブロックされるため、リスクの高い配信プールを介して送信されません。

- [サービスの送信制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-across-office-365-options)。
- 送信者がメールを送信できないよう制限される[送信迷惑メールポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)。

#### バウンス メッセージ

送信リスクの高い配信プールは、すべての配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) の配信を管理します。 NDR の急増の原因として考えられるのは次のとおりです。

- サービスを使用しているいずれかの顧客に影響を与えるなりすましキャンペーン。
- ディレクトリ収集攻撃。
- スパム攻撃。
- 不正なメール サーバー。

これらの問題のいずれかが発生すると、サービスによって処理される NDR の数が急激に増加する可能性があります。 これらの NDR は、多くの場合、他のメール サーバーやサービス ( *[バックスキャッター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-backscatter-about)*とも呼ばれます) へのスパムと見なされます。

#### リレー プール

特定のシナリオでは、Microsoft 365 経由で転送またはリレーされるメッセージは、宛先が Microsoft 365 を実際の送信者と見なしてはならないため、特別なリレー プールを使用して送信されます。 Microsoft 365 からメールを自動転送またはリレーするための正当で無効なシナリオがあるため、このメール トラフィックを分離することが重要です。 リスクの高い配信プールと同様に、中継メールには別の IP アドレス プールが使用されます。 このアドレス プールは頻繁に変更される可能性があり、Microsoft 365 の発行済み SPF レコードの一部ではないため、発行されません。

Microsoft 365 では、転送されたメッセージを確実に配信できるように、元の送信者が正当であることを確認する必要があります。

リレー プールを使用しないようにするには、転送されたメッセージまたはリレーされたメッセージが、Microsoft 365に到着したときに、次の条件の少なくとも 1 つを満たす必要があります。

- 送信送信者は、組織の [承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains) 内にあります。
- メッセージがMicrosoft 365に到着すると、SPF は送信側ドメインに渡されます。

注:

疑わしいリレーメッセージの場合、Microsoft 365は上記の条件のいずれかを満たしても追加のDKIMチェックを求める場合があります。 このチェックが適用される場合、DKIM署名は合格し、その署名ドメインは表示されているFromアドレスのドメインと一致しなければなりません。 そうでない場合、Microsoft 365 はメッセージをリレープール経由でルーティングします。

送信者を認証できる場合は、送信者の書き換えスキーム (SRS) を使用して、転送されたメッセージが信頼できるソースからのメッセージであることを受信者の電子メール システムが認識できるように支援します。 そのしくみと、送信ドメインが Office 365 の [Sender Rewriting Scheme (SRS)](https://learn.microsoft.com/ja-jp/office365/troubleshoot/antispam/sender-rewriting-scheme) で認証に合格したことを確認するためにできることの詳細を確認できます。

転送されたメールの認証を向上させるには、DKIM が送信ドメインに対して有効になっていることを確認します。 たとえば、fabrikam.com が contoso.com の一部であり、組織の承認済みドメインで定義されていて、送信者が `sender@fabrikam.com`場合は、fabrikam.com に対して DKIM を有効にします。 この改善は認証に役立ちますが、前述の条件で説明したように、それ自体ではリレー プール経由のルーティングを妨げません。 DKIM を有効にするには、「 [DKIM を設定してクラウド ドメインからメールに署名する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)。

カスタム ドメインを追加するには、「 [Microsoft 365 にドメインを追加する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/add-domain)」の手順に従います。

ドメインの MX レコードが Microsoft 以外のサービスまたはオンプレミスのメール サーバーを指している場合は、 [コネクタの拡張フィルター処理を使用する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)必要があります。 強化されたフィルター処理により、SPF 検証が受信メールに対して正しいことを確認し、リレー プール経由で電子メールを送信しないようにします。

#### どのアウトバウンド プールが使用されたかを確認する

Exchange サービス管理者またはグローバル管理者は^\*^ Microsoft 365 から外部受信者にメッセージを送信するために使用された送信プールを確認できます。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

これを行うには、 [メッセージ トレースを使用](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac) し、出力で `OutboundIpPoolName` プロパティを探します。 このプロパティには、使用されたアウトバウンドプールに対するフレンドリー名の値が含まれています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-policies-configure"} -->
## 送信スパム ポリシーを構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure
- Summary: Microsoft Defender for Office 365 と Exchange Online PowerShell で送信スパム対策ポリシーを表示、作成、変更、削除します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、Microsoft 365 は送信メール メッセージでスパムや異常な送信アクティビティを自動的にチェックします。

組織内のユーザーから送信されるスパムは、通常、そのアカウントが侵害されていることを示しています。 疑わしい送信メッセージはスパムとしてマークされ、サービスの評判を保護するため (つまり、Microsoft 365 の送信元メール サーバーが IP ブロック リストに載らないようにするため) に[高リスクの配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about)を経由します。 管理者は、疑わしい送信メール アクティビティが自動的に通知され、 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)を使用してユーザーがブロックされます。

Microsoft 365 は、organizationのスパムに対する全体的な防御の一環として、送信スパム ポリシーを使用します。 詳細については、「[スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)」を参照してください。

既定の送信スパム ポリシーは、すべての送信者に自動的に適用されます。 さらに制御するために、organization内の特定のユーザー、グループ、またはドメインに適用されるカスタム送信スパム ポリシーを作成することもできます。

送信スパム ポリシーは、Microsoft Defender ポータルまたは powerShell Exchange Onlineで構成できます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[スパム対策ポリシー]** ページに直接移動するには、https://security.microsoft.com/antispam を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統一役割ベースのアクセス制御 (RBAC) (Email & collaboration の下にある Defender for Office 365 と Exchange Online permissions の両方のトグルが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません): 承認および設定/セキュリティ設定/Core Security 設定 (管理) または 承認および設定/セキュリティ設定/Core Security 設定 (読み取り)。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**閲覧のみの組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- 送信スパム ポリシーの推奨設定については、「送信 [スパム ポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#outbound-spam-policy-settings)」を参照してください。
- [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)の既定の **メール送信数の上限を超えました**、**不審なメール送信パターンが検出されました**、**ユーザーはメール送信を制限されています** では、異常な送信メール アクティビティや送信スパムが原因でブロックされたユーザーについて、**TenantAdmins** グループ（**グローバル管理者** メンバー）に属するメンバーにすでにメール通知が送信されます。 詳細については、「 [制限付きユーザーのアラート設定を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users#verify-the-alert-settings-for-restricted-users)」を参照してください。 送信スパム ポリシーの通知オプションの代わりに、これらのアラート ポリシーを使用することをお勧めします。

### Microsoft Defender ポータルを使用して送信スパム ポリシーを作成する

Microsoft Defender ポータルで送信スパム ポリシーを作成するには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。
2. [ **スパム対策ポリシー** ] ページで、[ **ポリシーの作成** ] を選択し、ドロップダウン リストから [ **送信** ] を選択して、新しい送信スパム ポリシー ウィザードを開始します。
3. **［ポリシーの名前を設定する］ ページ**で、以下の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    **[ポリシーに名前を付けます] ページ**での作業が完了したら、**[次へ]** を選択します。
4. [ **ユーザー、グループ、ドメイン** ] ページで、ポリシーが適用される内部送信者 (送信者の条件) を特定します。

    - **ユーザー**: 指定されたメールボックス、またはメール ユーザー。
    - **グループ**:
        - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
        - 指定した Microsoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
    - **ドメイン**: 指定された[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)内のプライマリ メール アドレスを持つorganization内のすべての送信者。

    ヒント

    サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

    グループ内の Microsoft 365 グループを識別すると、 **グループ** の *メンバーによって送信されたメッセージ* にポリシーが適用されます。 Microsoft 365 グループ *から送信されたメッセージ* にポリシーを適用するには、[ユーザー] でグループを特定 **します**。 Microsoft 365 グループの受信トレイルールによる自動外部メール転送では、送信者としてグループの電子メール アドレスが使用されます。

    適切なボックスを選択し、値の入力を開始し、結果から目的の値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

    ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーまたはグループの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

    条件は一度しか使用できませんが、条件には複数の値を含めることができます。

    - **同じ条件**の複数の**値**が OR ロジック (たとえば、*&lt;sender1&gt;* または *&lt;sender2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーが適用されます。
    - さまざまな**種類の条件**は、AND ロジックを使用します。 送信者は、ポリシーを適用するために、指定 **されたすべての** 条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

        - ユーザー: `romain@contoso.com`
        - グループ: 役員

        そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。
    - **これらのユーザー、グループ、ドメインを除外する**: ポリシーが適用される内部送信者の例外を追加するには、このオプションを選択し、例外 (送信者の例外) を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (*たとえば、&lt;sender1&gt;* または *&lt;sender2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外**では、OR ロジックが使用されます (たとえば、*&lt;sender1&gt;*、*&lt;group1 のメンバー&gt;*、または *&lt;sender domain1&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    **[ユーザー]、[グループ]、[ドメイン]** ページが完了したら、**[次へ]** を選択します。
5. **[保護の設定]** ページで、以下の設定を構成します。

    - **[メッセージの制限**] セクション: このセクションの設定では、Exchange Online メールボックスからの送信電子メール メッセージの制限**を**構成します。

        - **外部メッセージの制限を設定する**: 1 時間あたりの外部受信者の最大数。
        - **内部メッセージの制限を設定**する: 1 時間あたりの内部受信者の最大数。
        - **1 日のメッセージ制限を設定**する: 1 日あたりの受信者の最大数。

        有効な値は 0 から 10000 です。 既定値は 0 です。つまり、サービスの既定値が使用されます。 詳細については、「[送信の制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1)」を参照してください。

    ボックスに値を入力するか、ボックスの増減矢印を使用します。

    - **メッセージの制限に達したユーザーに対する制限**: [ **保護設定** ] セクションのいずれかの制限を超えたときに、ドロップダウン リストからアクションを選択します。

        すべてのアクションについて、**ユーザーによるメール送信が制限されている** アラート ポリシーで指定された受信者 (およびこのページの、現在は不要になった **送信スパムが原因で送信者がブロックされた場合、これらのユーザーとグループに通知する** 設定で指定された受信者) に、電子メール通知が送信されます。

        - **ユーザーが次の日までメールを送信できないように制限**します。この値が既定値です。 Email通知が送信され、ユーザーは UTC 時刻に基づいて、翌日までそれ以上メッセージを送信できません。
            - **[ユーザーがメールを送信できないように制限されている]** という名前のアラート ポリシーは、管理者に通知します (電子メールと **[インシデント] & アラート**&gt;**[アラートの表示**] ページ)。
            - ポリシーの **[送信スパムの送信によって送信者がブロックされた場合に特定のユーザーに通知する]** 設定で指定されたすべての受信者にも通知されます。
        - **ユーザーがメールを送信できないように制限**する: Email通知が送信され、ユーザーが**制限付きユーザー**に追加されhttps://security.microsoft.com/restrictedusersMicrosoft Defender ポータルで、ユーザーは管理者によって**制限付きユーザー**から削除されるまでメールを送信できません。管理者がリストからユーザーを削除した後、その日のユーザーは再び制限されることはありません。 手順については、「 [制限付きエンティティからブロックされたユーザーを削除する」ページを](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users)参照してください。
        - **アクションなし、アラートのみ**: **送信制限を超えたEmail**という名前のアラート ポリシーは、管理者に通知します (電子メールと [**インシデント] & アラート**&gt;**アラートの表示**] ページ)。

        注:

        送信スパムポリシーの受信者制限はパブリッククラウドでのみサポートされています。
    - **[転送ルール]** セクション: このセクションの設定では、**Exchange Online メールボックス**から外部受信者への自動メール転送を制御します。 詳細については、「 [外部メールの自動転送を制御する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding)」を参照してください。

        [ **自動転送ルール** ] ドロップダウン リストから、次のいずれかのアクションを選択します。

        - **自動 - システム制御**: この値が既定値です。 この値が導入された際、これは「**On - Forwarding is enabled**」と同等でした。 2021 年には、新しい組織に対する値、および **[自動 - システム制御]** の値を積極的に使用していなかった既存の組織に対する値は、**[オフ - 転送は無効]** に変更されました。 既存組織で既にこの値を使用していた場合、上記の値は **[オン - 転送が有効]** のままにできます。 組織によって動作が異なるため、「 **オン - 転送を有効にする** 」または **「オフ - 転送を無効」** に設定し、「 **自動 - システム制御**」ではなく設定してください。 詳細については、「[Exchange Onlineでの自動メール転送について知る必要があるすべて](https://techcommunity.microsoft.com/blog/exchange/all-you-need-to-know-about-automatic-email-forwarding-in-exchange-online/2074888)」を参照してください。
        - **[オン] - [転送] が有効になっています**。自動外部メール転送は、ポリシーによって無効になっていません。
        - **[オフ] - [転送] が無効になっています**。すべての自動外部メール転送は、ポリシーによって無効になります。

        注:

        - 自動転送を無効にすると、メッセージを外部アドレスにリダイレクトする受信トレイルールまたは [メールボックス転送](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/configure-email-forwarding) ( *SMTP 転送*とも呼ばれます) が無効になります。
        - 送信スパム ポリシーは、内部ユーザー間のメッセージの転送には影響しません。
        - 送信スパム ポリシーによって自動転送が無効になっている場合、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) は、次のシナリオで生成されます。
            - すべての転送方法の外部送信者からのメッセージ。
            - 転送方法がメールボックス転送の **場合** は、内部送信者からのメッセージ。 転送方法が受信トレイルールの場合、内部送信者に対して NDR は生成されません。
    - **[通知** ] セクション: セクションの設定を使用して、疑わしい送信メール メッセージのコピーと通知を受け取る必要がある他の受信者を構成します。

        - **これらの制限を超える疑わしい送信メッセージのコピーをこれらのユーザーとグループに送信**する: この設定により、指定した受信者が疑わしい送信メッセージの Bcc フィールドに追加されます。

            注:

            この設定は、既定の送信スパム ポリシーでのみ機能します。 作成したカスタムの送信スパム ポリシーでは機能しません。

            この設定を有効にするには、チェック ボックスをオンにします。 表示されるボックスで、ボックス内をクリックし、有効なメール アドレスを入力し、Enter キーを押すか、ボックスの下に表示される完全な値を選択します。

            必要な回数だけこの手順を繰り返します。 既存の値を削除するには、値の横にある  を選択します。
    - **送信スパムの送信が原因で送信者がブロックされている場合は、これらのユーザーとグループに通知します**

        重要

        - この設定は、送信スパム ポリシーから非推奨になる処理中です。
        - [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)の既定設定である **User restricted from sending email** は、ユーザーが **Recipient Limits** セクションの制限を超えたためにブロックされると、**TenantAdmins** グループ（**グローバル管理者**メンバー）のメンバーに既に電子メール通知を送信します。 **管理者やその他のユーザーに通知するには、送信スパム ポリシーのこの設定ではなく、アラート ポリシーを使用することを強くお勧めします**。 手順については、「 [制限付きユーザーのアラート設定を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users#verify-the-alert-settings-for-restricted-users)」を参照してください。

    [ **保護の設定** ] ページが完了したら、[ **次へ**] を選択します。
6. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー**] ページが完了したら、[**作成**] を選択します。
7. [ **新しいスパム対策ポリシーが作成されました** ] ページで、リンクを選択してポリシーを表示したり、送信スパム ポリシーを表示したり、送信スパム ポリシーの詳細を確認したりできます。

    [ **新しいスパム対策ポリシーが作成** されました] ページが完了したら、[完了] を選択 **します**。

    **[スパム対策ポリシー**] ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用して送信スパム ポリシーの詳細を表示する

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。

[ **スパム対策ポリシー** ] ページで、ポリシーの一覧に次のプロパティが表示されます。

- **名前**
- **状態**: 値は次のとおりです。
    - 既定の送信スパム ポリシー (スパム**対策送信ポリシー (既定値) など) の場合**は常に**オン**です。
    - その他の送信スパム ポリシーでは、**オン**または**オフ**。
- **優先度**: 詳細については、「 カスタム送信スパム ポリシーの優先順位を設定する 」セクションを参照してください。
- **種類**: 送信スパム ポリシーの次のいずれかの値。
    - **カスタム送信スパム ポリシー**
    - 既定の送信スパム ポリシー (スパム **対策送信ポリシー (既定値) など) の**場合は空白です。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定のポリシーを見つけます。

名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、送信スパム ポリシーを選択して、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを残さずに他の送信スパム ポリシーの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

### Microsoft Defender ポータルを使用して送信スパム ポリシーに対するアクションを実行する

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。

[**スパム対策ポリシー**] ページで、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧から送信スパム ポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

- 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
- **有効にする**、または**無効にする** (カスタム ポリシーのみ)
- **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
- **ポリシーを削除する** (カスタム ポリシーのみ)

[Image: カスタム送信スパム ポリシーの詳細ポップアップ。]

これらのアクションについては、送信スパム ポリシーの変更、カスタム送信スパム ポリシーの有効化または無効化、カスタム送信スパム ポリシーの優先順位の設定、およびカスタム送信スパム ポリシーの削除に関するページで説明されています。

#### Microsoft Defender ポータルを使用して送信スパム ポリシーを変更する

既定の送信スパム ポリシーまたはカスタム ポリシーを選択した後、名前の横にある [チェック] ボックス以外の行をクリックすると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「 送信スパム ポリシーの作成」を参照してください。

既定のポリシーでは、ポリシーの名前を変更することはできません。また、構成する送信者フィルターはありません (ポリシーはすべての送信者に適用されます)。 ただし、ポリシー内のその他すべての設定は変更可能です。

#### Microsoft Defender ポータルを使用して、カスタム送信スパム ポリシーを有効または無効にする

既定の送信スパム ポリシー (常に有効) を無効にすることはできません。

有効なカスタム送信スパム ポリシー (**[状態]** の値は **[オン**]) を選択した後、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックし、ポリシーの詳細ポップアップの上部にある [**[無効にする**] を選択します。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、無効になっているカスタム送信スパム ポリシー (**[状態]** 値が **[オフ**]) を選択したら、ポリシーの詳細ポップアップの上部にある [**[オン]** を選択します。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

[**スパム対策ポリシー**] ページで、ポリシーの **[状態]** の値が **[オン] または [** **オフ]** になりました。

#### Microsoft Defender ポータルを使用して、カスタム送信スパム ポリシーの優先順位を設定する

送信スパム ポリシーは、[ **スパム対策** ポリシー] ページに表示される順序で処理されます。

- カスタム送信スパム ポリシーは、(有効になっている場合) 優先順位で適用されます。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、既存の最も低いカスタム送信スパム ポリシー (最初は 0、次は 1 など) よりも低い優先順位の新しい送信スパム ポリシーが作成されます。
    - 同じ優先度の値を持つ送信スパム ポリシーは 2 つありません。
- 既定の送信スパム ポリシーの優先度は常に **[最低]** であり、変更することはできません。

送信スパム保護は、最初のポリシー (その送信者の優先度が最も高いポリシー) が適用された後、送信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタム送信スパム ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先順位を増減できます。

- [**スパム対策**ポリシー] ページの **[優先度**] 値**が 0** のカスタム ポリシーには、詳細ポップアップの上部に **Decrease priority** アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

[ **スパム対策ポリシー** ] ページに戻ると、一覧のポリシーの順序が更新された **[優先度** ] の値と一致します。

#### Microsoft Defender ポータルを使用してカスタム送信スパム ポリシーを削除する

既定の送信スパム ポリシーを削除することはできません。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックしてカスタム送信スパム ポリシーを選択した後、ポップアップの上部にある [**削除ポリシー**] を選択し、表示される警告ダイアログで [**はい**] を選択します。

[ **スパム対策ポリシー** ] ページでは、削除されたポリシーは一覧に表示されなくなります。

### PowerShell を使用して送信スパム ポリシーを構成する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) では、送信スパム ポリシーの基本的な要素は次のとおりです。

- **送信スパム フィルター ポリシー: 送信スパム** フィルターの判定と通知オプションに対するアクションを指定します。
- **送信スパム フィルター規則: 送信スパム フィルター** ポリシーの優先度と送信者フィルター (ポリシーが適用されるユーザー) を指定します。

これらの 2 つの要素の違いは、Microsoft Defender ポータルで送信スパム ポリシーを管理する場合には明らかではありません。

- Defender ポータルでポリシーを作成する場合、実際には、両方に同じ名前を使用して、送信スパム フィルター 規則と関連付けられている送信スパム フィルター ポリシーを同時に作成します。
- Defender ポータルでポリシーを変更すると、名前、優先度、有効または無効、送信者フィルターに関連する設定によって、送信スパム フィルター規則が変更されます。 他のすべての設定は、関連付けられている送信スパム フィルター ポリシーを変更します。
- Defender ポータルからポリシーを削除すると、送信スパム フィルター 規則と関連付けられている送信スパム フィルター ポリシーが同時に削除されます。

PowerShell では、送信スパム フィルター ポリシーと送信スパム フィルター 規則の違いが明らかです。 スパム フィルター ポリシーは **、\*-HostedOutboundSpamFilterPolicy** コマンドレットを使用して管理し、 **\*-HostedOutboundSpamFilterRule** コマンドレットを使用してスパム フィルター規則を管理します。

- PowerShell では、最初に送信スパム フィルター ポリシーを作成してから、送信スパム フィルター 規則を作成します。これにより、ルールが適用される関連付けられているポリシーが識別されます。
- PowerShell では、送信スパム フィルター ポリシーの設定と送信スパム フィルター規則を個別に変更します。
- PowerShell から送信スパム フィルター ポリシーを削除しても、対応する送信スパム フィルター規則は自動的に削除されません。その逆も同様です。

#### PowerShell を使用して送信スパム ポリシーを作成する

PowerShell では、2 段階の手順で送信スパム ポリシーを作成します。

1. 送信スパム フィルター ポリシーを作成します。
2. 送信スパム フィルター ルールを作成し、そのルールが適用される送信スパム フィルター ポリシーを指定します。

    **注**:

    - 新しい送信スパム フィルター 規則を作成し、関連付けられていない既存の送信スパム フィルター ポリシーを割り当てることができます。 送信スパム フィルター ルールを複数の送信スパム フィルター ポリシーに関連付けることはできません。
    - ポリシーを作成するまで、Microsoft Defender ポータルで使用できない PowerShell の新しい送信スパム フィルター ポリシーに対して、次の設定を構成できます。
        - 新しいポリシーを無効の状態で作成します（*New-HostedOutboundSpamFilterRule* コマンドレットの `$false`）。
        - *New-HostedOutboundSpamFilterRule* コマンドレットで、作成時のポリシーの優先度 (&lt;**&gt;Number**) を設定します。
    - PowerShell で作成した新しい送信スパム フィルター ポリシーは、送信スパム フィルター規則にポリシーを割り当てるまで、Microsoft Defender ポータルには表示されません。

##### 手順 1: PowerShell を使用して送信スパム フィルター ポリシーを構成する

送信スパム フィルター ポリシーを作成するには、次の構文を使用します。

```PowerShell
New-HostedOutboundSpamFilterPolicy -Name "<PolicyName>" [-AdminDisplayName "<Comments>"] <Additional Settings>
```

この例では、次の設定を使用して、Contoso Executives という名前の新しい送信スパム フィルター ポリシーを作成します。

- 受信者レートの制限は、既定値よりも小さい値に制限されます。 詳細については、「 [Microsoft 365 オプション間で制限を送信する](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-across-office-365-options)」を参照してください。
- いずれかの制限に達すると、ユーザーはメッセージを送信できなくなります。

```PowerShell
New-HostedOutboundSpamFilterPolicy -Name "Contoso Executives" -RecipientLimitExternalPerHour 400 -RecipientLimitInternalPerHour 800 -RecipientLimitPerDay 800 -ActionWhenThresholdReached BlockUser
```

構文とパラメーターの詳細については、「 [New-HostedOutboundSpamFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedoutboundspamfilterpolicy)」を参照してください。

##### 手順 2: PowerShell を使用して送信スパム フィルター ルールを構成する

送信スパム フィルター規則を作成するには、次の構文を使用します。

```PowerShell
New-HostedOutboundSpamFilterRule -Name "<RuleName>" -HostedOutboundSpamFilterPolicy "<PolicyName>" <Sender filters> [<Sender filter exceptions>] [-Comments "<OptionalComments>"]
```

次の例では、Contoso Executives という名前の新しい送信スパム フィルター 規則を次の設定で作成します。

- Contoso Executives という名前の送信スパム フィルター ポリシーがルールに関連付けられています。
- ルールは Contoso Executives Group という名前のグループのメンバーに適用されます。

```PowerShell
New-HostedOutboundSpamFilterRule -Name "Contoso Executives" -HostedOutboundSpamFilterPolicy "Contoso Executives" -FromMemberOf "Contoso Executives Group"
```

構文とパラメーターの詳細については、「 [New-HostedOutboundSpamFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedoutboundspamfilterrule)」を参照してください。

#### PowerShell を使用して送信スパム フィルター ポリシーを表示する

すべての送信スパム フィルター ポリシーの概要リストを返すには、次のコマンドを実行します。

```PowerShell
Get-HostedOutboundSpamFilterPolicy
```

特定の送信スパム フィルター ポリシーに関する詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-HostedOutboundSpamFilterPolicy -Identity "<PolicyName>" | Format-List [<Specific properties to view>]
```

次の使用例は、Executives という名前の送信スパム フィルター ポリシーのすべてのプロパティ値を返します。

```PowerShell
Get-HostedOutboundSpamFilterPolicy -Identity "Executives" | Format-List
```

構文とパラメーターの詳細については、「 [Get-HostedOutboundSpamFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-hostedoutboundspamfilterpolicy)」を参照してください。

#### PowerShell を使用して送信スパム フィルター規則を表示する

既存の送信スパム フィルター規則を表示するには、次の構文を使用します。

```PowerShell
Get-HostedOutboundSpamFilterRule [-Identity "<RuleIdentity>"] [-State <Enabled | Disabled>]
```

すべての送信スパム フィルター 規則の概要リストを返すには、次のコマンドを実行します。

```PowerShell
Get-HostedOutboundSpamFilterRule
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```PowerShell
Get-HostedOutboundSpamFilterRule -State Disabled
```

```PowerShell
Get-HostedOutboundSpamFilterRule -State Enabled
```

特定の送信スパム フィルター規則に関する詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-HostedOutboundSpamFilterRule -Identity "<RuleName>" | Format-List [<Specific properties to view>]
```

次の使用例は、Contoso Executives という名前の送信スパム フィルター 規則のすべてのプロパティ値を返します。

```PowerShell
Get-HostedOutboundSpamFilterRule -Identity "Contoso Executives" | Format-List
```

構文とパラメーターの詳細については、「 [Get-HostedOutboundSpamFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-hostedoutboundspamfilterrule)」を参照してください。

#### PowerShell を使用して送信スパム フィルター ポリシーを変更する

PowerShell で送信スパム フィルター ポリシーを変更する場合は、「 手順 1: PowerShell を使用して送信スパム フィルター ポリシーを作成する」の説明に従ってポリシーを作成する場合と同じ設定を使用できます。

注:

送信スパム フィルター ポリシーの名前を変更することはできません ( **Set-HostedOutboundSpamFilterPolicy** コマンドレットには *Name* パラメーターがありません)。 Microsoft Defender ポータルで送信スパム ポリシーの名前を変更する場合は、送信スパム フィルター*規則*の名前のみを変更します。

送信スパム フィルター ポリシーを変更するには、次の構文を使用します。

```PowerShell
Set-HostedOutboundSpamFilterPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「 [Set-HostedOutboundSpamFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-hostedoutboundspamfilterpolicy)」を参照してください。

#### PowerShell を使用して送信スパム フィルター規則を変更する

PowerShell で送信スパム フィルター規則を変更するときに使用できない唯一の設定は、無効なルールを作成できる *Enabled* パラメーターです。 既存の送信スパム フィルター規則を有効または無効にするには、次のセクションを参照してください。

それ以外の場合、PowerShell で送信スパム フィルター規則を変更する場合は、他の設定を使用できません。 「手順 2: PowerShell を使用して送信スパム フィルタールールを作成する」の説明に従って、ルールを作成する場合と同じ設定を使用できます。

送信スパム フィルター規則を変更するには、次の構文を使用します。

```PowerShell
Set-HostedOutboundSpamFilterRule -Identity "<RuleName>" <Settings>
```

構文とパラメーターの詳細については、「 [Set-HostedOutboundSpamFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-hostedoutboundspamfilterrule)」を参照してください。

#### PowerShell を使用して送信スパム フィルター規則を有効または無効にする

PowerShell で送信スパム フィルター規則を有効または無効にすると、送信スパム ポリシー全体 (送信スパム フィルター規則と割り当てられた送信スパム フィルター ポリシー) が有効または無効になります。 既定の送信スパム ポリシー (常にすべての送信者に適用) を有効または無効にすることはできません。

PowerShell で送信スパム フィルター規則を有効または無効にするには、次の構文を使用します。

```PowerShell
<Enable-HostedOutboundSpamFilterRule | Disable-HostedOutboundSpamFilterRule> -Identity "<RuleName>"
```

この例では、Marketing Department という名前の送信スパム フィルター規則を無効にします。

```PowerShell
Disable-HostedOutboundSpamFilterRule -Identity "Marketing Department"
```

この例では、同じルールを有効にします。

```PowerShell
Enable-HostedOutboundSpamFilterRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Enable-HostedOutboundSpamFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-hostedoutboundspamfilterrule) 」および「 [Disable-HostedOutboundSpamFilterRule」を参照](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-hostedoutboundspamfilterrule)してください。

#### PowerShell を使用して送信スパム フィルター規則の優先順位を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell で送信スパム フィルター規則の優先順位を設定するには、次の構文を使用します。

```PowerShell
Set-HostedOutboundSpamFilterRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```PowerShell
Set-HostedOutboundSpamFilterRule -Identity "Marketing Department" -Priority 2
```

**注**:

- 新しいルールを作成するときに優先順位を設定するには、代わりに *New-HostedOutboundSpamFilterRule* コマンドレットの **Priority** パラメーターを使用します。
- 送信の既定のスパム フィルター ポリシーには、対応するスパム フィルター ルールがないため、常に変更できない優先度の値 **[最小] が設定**されます。

#### PowerShell を使用して送信スパム フィルター ポリシーを削除する

PowerShell を使用して送信スパム フィルター ポリシーを削除する場合、対応する送信スパム フィルター規則は削除されません。

PowerShell で送信スパム フィルター ポリシーを削除するには、次の構文を使用します。

```PowerShell
Remove-HostedOutboundSpamFilterPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department という名前の送信スパム フィルター ポリシーを削除します。

```PowerShell
Remove-HostedOutboundSpamFilterPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-HostedOutboundSpamFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-hostedoutboundspamfilterpolicy)」を参照してください。

#### PowerShell を使用して送信スパム フィルター規則を削除する

PowerShell を使用して送信スパム フィルター規則を削除する場合、対応する送信スパム フィルター ポリシーは削除されません。

PowerShell で送信スパム フィルター規則を削除するには、次の構文を使用します。

```PowerShell
Remove-HostedOutboundSpamFilterRule -Identity "<PolicyName>"
```

次の使用例は、Marketing Department という名前の送信スパム フィルター規則を削除します。

```PowerShell
Remove-HostedOutboundSpamFilterRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-HostedOutboundSpamFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-hostedoutboundspamfilterrule)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-policies-external-email-forwarding"} -->
## 外部メール転送の制御と5.7.520エラーの修正 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding
- Summary: Microsoft 365における自動外部メール転送の制御方法と5.7.520アクセス拒否エラーの解決方法を学びましょう。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウドメールorganizationの管理者として、外部の受信者 (organization外の受信者) に自動的に転送されるメッセージを制限または制御するための会社の要件がある場合があります。 Email転送は便利ですが、情報が開示される可能性があるため、セキュリティ リスクを引き起こす可能性もあります。 攻撃者はこの情報を使用して、organizationやパートナーを攻撃する可能性があります。

Microsoft 365 では、次の種類の自動転送を使用できます。

- ユーザーは、外部の送信者にメッセージを自動的に転送するように [受信トレイ ルール](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59) を構成できます (意図的に、またはアカウントが侵害された結果として)。
- 管理者は、 [メールボックス転送](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/configure-email-forwarding) ( *SMTP 転送*とも呼ばれます) を構成して、外部受信者にメッセージを自動的に転送できます。 管理者は、メッセージを転送するか、転送されたメッセージのコピーをメールボックスに保持するかを選択できます。

ヒント

Microsoft 365 を介したオンプレミスのメール システムからの自動転送を使用するユーザーには、クラウド メールボックスと同じポリシー制御が適用されます。

送信スパム フィルター ポリシーを使用して、外部受信者への自動転送を制御できます。 次の 3 つの設定を使用できます。

- **自動 - システム制御**: この値が既定値です。 この値が導入された際、これは「 **On - Forwardingが有効」**と同等でした。 2021 年に、新しい組織および **自動 - システム制御** の値をアクティブに使用していなかった既存の組織については、この値が **オフ - 転送は無効** に変更されました。 既存組織で既にこの値を利用している場合、転送が有効である場合は「 **オン**」と同等のままにできます。 組織によって動作が異なるため、「 **オン - 転送を有効にする** 」または **「オフ - 転送を無効」** に設定し、「 **自動 - システム制御**」ではなく設定してください。 詳細については、[Exchange Onlineの自動メール転送](https://techcommunity.microsoft.com/blog/exchange/all-you-need-to-know-about-automatic-email-forwarding-in-exchange-online/2074888)をご覧ください。
- **オン - 転送が有効になっています**。自動外部転送は許可され、制限されません。
- **[オフ] - [転送] が無効になっています**。自動外部転送が無効になり、送信者への配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) が生成されます。

[Image: [自動転送ルール] オプションが強調表示されている既定の送信スパム フィルター ポリシーのプロパティの [保護設定] ポップアップのスクリーンショット。]

これらの設定を構成する方法については、「 [送信スパム フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」を参照してください。

注:

- 自動転送を無効にすると、メッセージを外部アドレスにリダイレクトする受信トレイ ルール (ユーザー) またはメールボックス転送 (管理者) が無効になります。
- 内部ユーザー間でのメッセージの自動転送は、送信スパム フィルター ポリシーの設定の影響を受けません。

### 送信スパム フィルター ポリシー設定が他の自動メール転送コントロールとどのように連携するか

管理者は、他のコントロールを使用して、電子メールの自動転送を許可またはブロックできます。 例:

- [リモート ドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/remote-domains/remote-domains) 一部またはすべての外部ドメインへのメールの自動転送を許可またはブロックするための。

    [Image: [自動転送を許可する] オプションが強調表示されている Exchange 管理センターのリモート ドメインのプロパティにあるEmail応答の種類のポップアップのスクリーンショット。]
- 受信トレイ ルールによって外部受信者に自動的に転送されるメッセージを検出およびブロックするための Exchange [メール フロー](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) ルール (トランスポート ルールとも呼ばれます) の条件とアクション。

    [Image: 受信トレイ ルールによって外部受信者に自動的に転送されるメッセージを検出およびブロックするメール フロー ルールのスクリーンショット。]

1 つの設定で外部転送を許可し、別の設定が外部転送をブロックする場合、通常はブロックが優先されます。 例については、次の表を参照してください。

| シナリオ | 結果 |
| --- | --- |
| - 自動転送を許可するようにリモート ドメイン設定を構成します。<br>- アウトバウンドスパムフィルターポリシーの自動転送は\***オフ - 転送は無効**とされています。 | 影響を受けるドメイン内の受信者に自動的に転送されたメッセージはブロックされます。 |
| - 自動転送を許可するようにリモート ドメイン設定を構成します。<br>- 送信スパム フィルター ポリシーの自動転送は、 **自動 - システム制御**に設定されます。 | 結果は 、 **組織内での自動-システム制御** の仕組みによります。 この曖昧さを避けるために、アウトバウンドスパムフィルターポリシーを **「オン - 転送有効」** または「\***オフ - 転送無効」**に設定してください。 |
| - アウトバウンドスパムフィルターポリシーの自動転送は **「オン」に設定されています。転送は有効です**<br>- メール フロー ルールまたはリモート ドメインを使用して、自動的に転送されるメールをブロックします。 | 影響を受ける受信者に自動的に転送されたメッセージは、メール フロー ルールまたはリモート ドメインによってブロックされます。 |

この動作 (たとえば) を使用すると、送信スパム フィルター ポリシーで自動転送を許可できますが、リモート ドメインを使用して、ユーザーがメッセージを転送できる外部ドメインを制御できます。

### 自動的に転送されるユーザーを検索する方法

クラウド ベースのアカウントの自動転送メッセージ レポートで、外部受信者にメッセージを自動的 [に転送している](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report) ユーザーに関する情報を確認できます。

オンプレミスのメール システムから Microsoft 365 を介して自動的に転送するオンプレミス ユーザーの場合は、これらのユーザーを追跡するためのメール フロー ルールを作成する必要があります。 メール フロー ルールを作成する方法の一般的な手順については、「 [EAC を使用してメール フロー ルールを作成する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/manage-mail-flow-rules#use-the-eac-to-create-a-mail-flow-rule)」を参照してください。

Exchange 管理センター (EAC) でメール フロー ルールを作成するには、次の情報を使用します。

- **[ルールの条件の設定]** ページ:

    - **次の場合はこの規則を適用** (条件): **メッセージ ヘッダー**&gt;**がこれらのテキスト パターンと一致する**。

        - [ **テキストの入力]** を選択して、次のヘッダーを指定します。 `X-MS-Exchange-Inbox-Rules-Loop`
        - [ **Enter words]\(単語の入力** \) を選択して、次のヘッダー値を指定します。 `.` (ヘッダーの任意の値と一致)

        条件は次のようになります。**'X-MS-Exchange-Inbox-Rules-Loop'** メッセージ ヘッダーが **'.' と**一致します。
    - **次の操作** (アクション): 適切なアクションを構成します。 たとえば、[**メッセージ プロパティの変更**] アクションを使用し&gt;ヘッダー名 **X-Forwarded** と値 **True** を指定してメッセージ ヘッダーを**設定**できます。

    [Image: 転送されたメッセージを識別するためのメール フロー ルールの EAC のルール条件とアクション。]
- **[ルール設定の設定]** ページ:

    - **[重大度**] の値を **[低]**、[**中]**、または **[高]** に設定します。 この設定を使用すると、 [Exchange トランスポート ルール レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#exchange-transport-rule-report) を使用して、転送しているユーザーの詳細を取得できます。

    [Image: メール フロー ルールで転送されたメッセージを識別するために、メール フロー ルールの重大度を EAC で [中] に設定します。]

### ブロックされたメール転送メッセージ

メッセージが自動的に転送されると検出され、 [送信スパム フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure) ポリシーによってそのアクティビティが *ブロック* されると、次の情報を含む NDR 内の送信者にメッセージが返されます。

`5.7.520 Access denied, Your organization does not allow external forwarding. Please contact your administrator for further assistance. AS(7555)`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-policies-send-as-send-on-behalf"} -->
## 送信者および代行送信権限によるアウトバウンドスパム制限 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-send-as-send-on-behalf
- Summary: ユーザーがExchange Onlineで「Send As 」または「Send on berepresentative」の権限でメールを送信した場合に、送信のスパムポリシー制限がどのように適用されるかを学びましょう。

Tip

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft 365クラウドメールボックスを持つ組織では、[アウトバウンドスパムポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)によって以下が制限されます:

- 時間あたりの内部受取人数
- 時間あたりの外部受取人数
- 1日あたりの受取人数

これらの制限の詳細については、「 [送信制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits)」をご覧ください。

ユーザーが権限を委譲したメールで送信する場合、Microsoft 365はこれらの制限を強制するために2つの異なるアイデンティティを評価します。

- **From**フィールドのアドレス(`5322.From`アドレスまたはP2送信者とも呼ばれる)は、メッセージに適用される発信スパムポリシーを決定します。
- メッセージを送信する認証済みユーザーが、執行機関が使用する受信者数を蓄積します。

この動作は **、Send As** または **Send on berepresentative** の権限で送信されたメッセージに適用されます。 **送信者**フィールドのメールボックスが認証済み送信者とは異なる発信スパムポリシーで管理されている場合、執行は送信者自身のメールボックスに割り当てられたポリシーと矛盾しているように見えることがあります。

Important

カスタムのアウトバウンドスパムポリシーにユーザーを追加しても、そのポリシーがそのユーザーが送信するすべてのメッセージを規制する保証はありません。 委託送信シナリオでは、ユーザーが **From** フィールドに入れられるすべてのメールボックスやグループアドレスを評価する必要があります。

### ポリシー執行に使用される送信者識別

各送信メッセージに対して、Microsoft 365はポリシー選択と受信者カウントを独立して評価します。

| Evaluation | 使用される恒等 | Result |
| --- | --- | --- |
| アウトバウンドスパムポリシーを選択してください | メッセージの **From** フィールド内のアドレス | 内部受取人限度額、外部受取人限度額、日次受取人限度額、そして限度額を超えた場合に取られる対応を決定します。 |
| 受信者数を積み上げる | メッセージを送信する認証済みユーザー | ユーザーが送信したすべてのメッセージの受信者は、他のアドレスから送信された場合でも、ユーザーの累積数に加算されます。 |

ユーザーが自分のメールボックスからメールを送信する場合、Fromアドレスと認証された送信者は同一の身元となります。 その違いは、ユーザーが他のメールボックスやグループの代理として送信した場合にのみ明らかになります。

これらの設定はしばしば送信制限と表現されますが、執行は受信者数に基づいています。 複数の受信者宛ての単一のメッセージは、そのメッセージの受信者数が増えるほど数が増えます。

#### 例:送信元住所が変更された後、下限制限が適用されます

次の構成を検討してください。 両方のポリシーはカスタムのアウトバウンドスパムポリシーで、制限はカスタマイズされています。 内蔵のデフォルト発信スパムポリシーにより、1時間あたり500件の外部受信者が対応可能です。

| 識別子 | 適用される方針 | 時間あたりの外部受取人上限 | 制限行動 |
| --- | --- | --- | --- |
| `sender@contoso.com` | 大量送信機 | 500 | 翌日までメールの送信を制限してください |
| `shared@contoso.com` | 標準送信機 | 100 | 翌日までメールの送信を制限してください |

ユーザー `sender@contoso.com` は **「Send As** 」の権限を持って `shared@contoso.com`を使います。 以下の順序は、執行の仕組みを示しています:

- 12:00から12:30の間に、ユーザーは `sender@contoso.com` をFromアドレスとして使用し、300人の外部受信者にメッセージを送信します。
- 発件者アドレスが `sender@contoso.com`されるため、 **大量送信** 者のアウトバウンドスパムポリシーが選択されます。 認証済みユーザーの累積外部受信者数は300に達し、これは1時間あたり500人の受信者制限を下回ります。
- 12時31分に、同じ認証済みユーザーが別のメッセージを送信しますが、今回は `shared@contoso.com` をフロムアドレスとして使い、外部の受信者1人に送信します。
- 発信元の住所が変わったため、適用される発信スパムポリシーが変わります。 現在は **標準送信** 者ポリシーが適用されています。
- 追加の受信者は同じ認証済みユーザーの累積受信者数に加算されます。 現在、受給者は301人に達しています。
- 現在のメッセージは、 `shared@contoso.com`の制限である1時間あたり100件の外部受信者と照合して評価されます。 累積カウントがその上限を超えると、設定された制限アクションがトリガーされます。

重要なポイント :

- 委任された郵便受けは認証済み送信者に割り当てられた上限を引き継ぎません。
- 異なる送信者アドレスに切り替えても、認証済みユーザーの累積受信者数はリセットされません。

### ポリシーの変更がユーザーの累積数に与える影響

受信者の蓄積は、異なる発信スパムポリシーの下で評価されるメッセージにまたがることがあります。 各メッセージに対して、現在の送信者アドレスから選択されるポリシーが適用される制限と強制措置の両方を決定します。

その結果：

- 送信上限の低いアドレスから送信されたメッセージは、異なるアドレスから送信中に受信者が蓄積されたため、強制が発生します。
- 上限の高いアドレスから送信されたメッセージは、その上限に対して評価されますが、受信者は送信者の累積回数に加算されます。
- ユーザーが異なるポリシーで管理されるFromアドレス間を切り替える際には、異なる制限措置が適用されることがあります。
- 同じ共有メールボックスから複数のユーザーが送信しても、単一の累積送信回数を共有しません。 認証済みの各送信者は独立したカウントを保持しています。
- 制限を超えると、送信元のアドレスが異なっていても、メッセージを送信した認証済みユーザーに強制が適用されます。

### 委託送信のためのアウトバウンドスパムポリシーを計画しましょう

ユーザーが共有メールボックス、Microsoft 365 グループ、またはその他の委任されたアイデンティティを通じてメールを送信する場合、以下の手順を考慮してください。

- ユーザーが「 **送信者」** または **「代使で送信** 」権限でアクセスできる委任されたフロムアドレスのインベントリを維持しましょう。 手順については、 [アウトバウンドスパムポリシーについては「Inventory delegated From addresses」](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-delegated-from-addresses-inventory)をご覧ください。
- ユーザーがカスタム送信上限を必要とする場合は、定期的に使用している委任されたFromアドレスが、互換性のある制限や制限アクションを提供するポリシーでカバーされていることを確認してください。
- 複数のカスタムポリシーと一致するアドレスが一致するたびに、アウトバウンドスパムのポリシー優先度を確認してください。 最も優先度の高い適用ポリシーが使用されます。
- 委任権限が追加されたり変更されたりした際は、ポリシーの適用範囲を再評価してください。
- 不必要に上限を上げる広範な例外は避けてください。
- 大規模なメール送りが必要な場合は専用のバルクメールソリューションを使用してください。Microsoft 365は一括メールプラットフォームとして機能することを想定していません。

Microsoft 365グループがアウトバウンドスパムポリシーに含まれる場合、グループを追加する場所によって挙動が異なります。

- グループの下にグループを追加すると、そのポリシーはグループのメンバーから送信されたメッセージ **に適用されます** 。
- **グループを「ユーザー**」に追加すると、そのグループのアドレスを使って送信されたメッセージにポリシーが適用されます。

設定手順については [「アウトバウンドスパムポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」をご覧ください。

### 予期せぬ制限のトラブルシューティング

ユーザーが予想より早くブロックまたは制限された場合は、認証済み送信者と **送信** 者欄で使われたメールボックスの両方を調べてください。 推奨されるチェックには以下が含まれます:

- 制限されたユーザーアカウントを特定してください。
- 制限が起こる前にユーザーが送信したメッセージ、委任された権限を通じて送信されたメッセージも確認してください。
- 強制をトリガーしたメッセージで使われたFromアドレスを特定してください。
- 処理時にその発件者アドレスに適用された発信者スパムポリシーを特定してください。
- 外部受取人数(時間別)、内部受取人数(時間別)、および1日あたりの合計受取人数のポリシー設定を確認してください。
- 該当するポリシーで設定された制限アクションを確認してください。
- 送信者の主要な郵便受けだけでなく、送信者が使用したすべてのFromアドレスの送信活動を分析してください。
- 委任されたアクセスが直接付与されたのか、グループやネストされたグループメンバーシップを通じて付与されたのかを考慮してください。

送金上限を超えると、アカウントが侵害されている可能性があります。 制限を解除する前にアカウントを調査してください。

詳細については、「[Exchange Onlineの送信制限のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-sending-limits-troubleshoot)」をご覧ください。

### よく寄せられる質問

#### 別の郵便受けから送信すると受信者のカウントはリセットされますか?

No. 送信者に対して、送信者に対する受信者の蓄積は、送信者フィールドでどの郵便受けアドレスが使われていても継続されます。

#### 認証済みユーザーに割り当てられたアウトバウンドスパムポリシーは必ず適用されますか?

No. アウトバウンドスパムポリシーの選択は、評価対象の特定のメッセージの **「From** 」フィールドに表示されるアドレスに基づいて行われます。

#### 制限を超えるとどのアカウントが制限されるのでしょうか?

メッセージを送信した認証済みのユーザーこそが制限されているアカウントであり、権限が委譲されていて別のアドレスから送信されていても同じです。

#### カスタムポリシーに大量送信者を追加するだけで十分でしょうか?

必ずしもそうではありません。 ユーザーが他のメールボックスやグループアドレスから送信する場合は、各委任されたFromアドレスを評価し、適切な場合は互換性のある制限や強制措置を提供するポリシーに含めてください。

#### Send As と Send on bestitude の権限は、これらの制限で異なる動作をしますか?

No. どちらの場合も、Fromアドレスが適用される発信者メールアドレスを決定し、認証された送信者が受信者数を蓄積します。

#### 複数の代表者が同じ共有メールボックスから送信した場合、受信者数を共有しますか?

No. 認証済みの各ユーザーは、それぞれ別々の累積受信者数を保持します。 共有された郵便受けアドレスはポリシー選択に影響を与えますが、すべての代議員が共有する単一のカウントは維持しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-protection-about"} -->
## 送信スパム保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about
- Summary: 管理者は、Microsoft 365 の送信スパム制御と、大量の郵送を送信する必要がある場合の対応について学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、送信スパムの管理を真剣に受け止めています。 ある顧客が意図的または意図せずにorganizationからスパムを送信した場合でも、そのアクションはサービス全体の評判を低下させ、他の顧客の電子メール配信に影響を与える可能性があります。

この記事では、送信スパムを防ぐために設計されたコントロールと通知と、大量の郵送を送信する必要がある場合にできることについて説明します。

ヒント

エンド ユーザーが送信スパム保護のためにメールをブロックまたは送信できない場合は、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) を受け取ります。 この動作は仕様です。 管理者のみがこれらの問題を確認して解決できるため、メール管理者に問い合わせてください。

### 管理者が送信スパムを制御するためにできること

注:

メッセージがブロックされているか、スパムとしてマークされている場合、管理者は**メッセージ トレース**または配信レポートを使用して**、Exchange 管理センター (EAC)** で問題を確認できます。 調査と解決のガイダンスについては、[Exchange Onlineの送信メールの問題のトラブルシューティングに関](https://learn.microsoft.com/ja-jp/troubleshoot/exchange/email-delivery/ndr/non-delivery-reports-in-exchange-online)するページを参照してください。

- **組み込みの通知を使用**する: ユーザーがサービスまたは[送信スパム ポリシー](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-across-office-365-options)[の送信制限を](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)超え、電子メールの送信が制限されている場合、ユーザーという名前の既定のアラート ポリシーは、**TenantAdmins** グループ (**グローバル管理者**メンバー) のメンバーに**電子メール**通知を送信します。 他のユーザーがこれらの通知を受け取るユーザーを構成するには、「 [制限付きユーザーのアラート設定を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users#verify-the-alert-settings-for-restricted-users)」を参照してください。 また、**Email sending limit exceeded** と **Suspicious email sending patterns detected** という名前の既定のアラート ポリシーは、**TenantAdmins** グループのメンバー（**Global Administrator** メンバー）にメール通知を送信します。 アラート ポリシーの詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。
- **Microsoft 以外のメール プロバイダーからのスパムの苦情を確認する**: Outlook.com、Yahoo、AOL などの多くのメール サービスでは、ユーザーによってスパムとして識別されたメッセージを確認するフィードバック ループが提供されます。 Outlook.com の送信者サポートの詳細については、 [Microsoft 送信者サポートとブロックリスト削除ツール](https://sendersupport.olc.protection.outlook.com/pm/services.aspx)に関するページを参照してください。

### Microsoft 365 が送信スパムを制御する方法

- **送信メール トラフィックの分離**: サービスを通じて送信されるすべての送信メッセージがスパムをスキャンします。 スパムと判断されたメッセージは、 *リスクの高い配信*プールという名前のセカンダリ IP アドレス プールから配信されます。 詳細については、「[送信メッセージにおける危険度の高い配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about)」を参照してください。
- **ソース IP アドレスの評判の監視**: Microsoft 365 は、Microsoft 以外のさまざまなブロックリストに対してクエリを実行します。 送信メールに使用する IP アドレスのいずれかがこれらのリストに表示されると、アラートが生成されます。 この監視により、スパムによって評判が低下したときに迅速に対応できます。 アラートが生成されると、ブロックリストから IP アドレスを削除 (リスト解除) する方法を説明する内部ドキュメントが用意されています。
- **スパムが多すぎるアカウントを無効にする**^\*^: 送信スパムをリスクの高い配信プールに分離しても、アカウント (多くの場合、侵害されたアカウント) がスパムを無期限に送信することを許可することはできません。 スパムを送信しているアカウントを監視し、未公開の制限を超えると、アカウントは電子メールの送信をブロックされます。 個々のユーザーとorganization全体に対して異なるしきい値があります。
- **電子メールの送信が速すぎるアカウントを無効にする**^\*^: スパムとしてマークされたメッセージを検索する制限に加えて、送信メッセージのスパム フィルター判定に関係なく、送信メッセージの全体的な送信メッセージ制限に達したときにアカウントをブロックする制限もあります。 侵害されたアカウントは、スパム フィルターによって見逃された 0 日 (以前は認識されなかった) スパムを送信する可能性があります。 正当な大量郵送キャンペーンとスパム キャンペーンを特定することは困難な場合があるため、これらの制限は潜在的な損害を最小限に抑えるのに役立ちます。

^\*^ スパム送信者がシステムをゲームできないように、正確な制限をアドバタイズしないため、必要に応じて制限を増減できます。 制限は、平均的なビジネス ユーザーがそれらを超えないように十分に高く、スパム送信者による損害を抑えるのに十分な低さです。

### Microsoft 365 を通じて大量の郵送物を送信したいお客様向けの推奨事項

大量の電子メールを送信する顧客と、侵害されたアカウントからサービスを保護する顧客と、受信者の取得方法が不十分な一括メール送信者とのバランスを取るのは困難です。 Microsoft 365 メール サーバーが Microsoft 以外の IP ブロックリストにランディングする一括アクティビティを許可するよりも、メールを送信しすぎるユーザーをブロックすることをお勧めします。 サービスに関連するコストとリスクが大きすぎます。

[「Exchange Online サービスの説明](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits)」で説明されているように、Microsoft 365 を使用して一括メールを送信することは、サービスのサポートされている使用ではなく、"ベスト エフォート" ベースでのみ許可されます。 Microsoft 365 を使用して一括メールを送信する場合は、次の推奨事項があります。

- サービスで送信制限の違反を実行する原因となる大量のメールを [送信](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1) しないでください。 この推奨事項には、Bcc 受信者の大規模なリストに電子メールを送信しないことも含まれます。
- プライマリ メール ドメインのアドレス (contoso.com など) を一括メールの送信者として使用しないでください。 これにより、ドメイン内の送信者からの通常のメールの配信に影響する可能性があります。 一括メール専用のカスタム サブドメインの使用を検討してください。 たとえば、マーケティング電子メールには `m.contoso.com` を使用し、トランザクション 電子メールには `t.contoso.com` を使用します。
- DNS ([SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、 [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、 [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)) の電子メール認証レコードを使用して、任意のカスタム サブドメインを構成します。 多くのメール サービス プロバイダー (Gmail、Yahoo!、Outlook.com など) は、メール認証基準を満たしていないメッセージを拒否するように構成されています。
- マーケティング メール (特にニュースレター) には、今後のメッセージの登録を解除する方法が常に含まれている必要があります。 一部の送信者は、受信者が件名行の値 "Unsubscribe" を使用して、指定したエイリアスに電子メールを送信する必要があります。 ただし、よりスムーズなプロセスを実現するには、登録を解除するためのワンクリック オプションを使用することをお勧めします。
- データベースから誤ったメールエイリアスや存在しないメールエイリアスを削除します。 バウンス メッセージで拒否されたメール エイリアスは不要であり、送信メールにリスクが生じ、電子メール フィルタリング サービスからの監視が強化される可能性があります。 電子メールの配信可能性と評判を維持するには、電子メール データベースを最新の状態に保ち、冗長または役に立たないメール アドレスを使用しないようにします。

一括メールを送信するには、Microsoft 365 の外部で次のリソースを使用します。

- **オンプレミスのメール サーバーを介して一括メールを送信する**: 顧客は大量のメールを送信するための独自の電子メール インフラストラクチャを維持します。
- **Microsoft 以外の一括メール プロバイダーを使用**する: 一括メーリングを送信するために使用できる Microsoft 以外の一括メール ソリューション プロバイダーがいくつかあります。 これらの企業は、優れた電子メール送信プラクティスを確保するために顧客と協力することに既得権を持っています。

    メッセージング、モバイル、マルウェアの不正使用防止ワーキング グループ (MAAWG) は、 [MAAWG メンバー組織リスト](https://www.maawg.org/about/roster)でそのメンバーシップ名簿を公開します。 一覧にはいくつかの一括メール プロバイダーがあり、責任あるインターネット市民であることが知られています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-restore-restricted-users"} -->
## [制限付きエンティティ] ページからブロックされたユーザーを削除する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users
- Summary: 管理者は、Microsoft Defender ポータルの [制限付きエンティティ] ページからユーザー アカウントを削除する方法について説明します。 ユーザーは、送信スパムを送信するために [制限付きエンティティ] ページに追加されます (通常はアカウントの侵害の結果として)。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、ユーザーがサービスの送信制限または[送信スパム ポリシー](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-across-office-365-options)[の制限を](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)超えると、いくつかのことが発生します。

- ユーザーはメールの送信を制限されていますが、メールを受信することはできます。
- ユーザーは、Microsoft Defender ポータルの **[制限付きエンティティ**] ページに追加されます。

    *制限付きエンティティ*は、侵害の兆候のために電子メールの送信がブロックされる**ユーザー アカウント**または**コネクタ**です。通常は、メッセージの受信と送信の制限を超えていることが含まれます。
- ユーザーが電子メールを送信しようとすると、メッセージは配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) に返されます。エラー コード[は、Exchange Onlineのエラー コード 5.1.8](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/fix-error-code-5-1-8-in-exchange-online) と次のテキストを修正します。

>
> 「有効な送信者として認識されなかったため、メッセージを配信できませんでした。」 この最も一般的な理由は、メールアドレスがスパムを送信している疑いがあり、メールを送信することを許可されていないことです。 詳細については、メール アドレスの管理者に問い合わせてください。 リモートサーバーが 「550 5.1.8 アクセスが拒否されました。アウトバウンド送信者が正しくありません」を返す

侵害されたユーザー アカウントと、それらのアカウントの制御を回復する方法の詳細については、「 [侵害されたメール アカウントへの対応](https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account)」を参照してください。

この記事の手順では、管理者がMicrosoft Defender ポータルまたは PowerShell の **[制限付きエンティティ**] ページからユーザー アカウントExchange Online削除する方法について説明します。

侵害された *コネクタ* の詳細と、[ **制限付きエンティティ** ] ページからコネクタを削除する方法については、「 [制限付きエンティティからブロックされたコネクタを削除](https://learn.microsoft.com/ja-jp/defender-office-365/connectors-remove-blocked)する」を参照してください。

### はじめに把握しておくべき情報

開始する前に、必要なツールとアクセス許可にアクセスできることを確認します。

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **制限されたユーザー**のページに直接移動するには https://security.microsoft.com/restrictedusers を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *[制限付きエンティティ] ページからユーザー アカウントを削除*します。 **[組織の管理** ] または [ **セキュリティ管理者** ] ロール グループのメンバーシップ。
        - *[制限付きエンティティ] ページへの読み取り専用アクセス*: **グローバル閲覧者**、 **セキュリティ閲覧者**、または **表示専用組織管理** 役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- 送信メールの制限を超える送信者は、アカウントが侵害されていることを示しています。 この記事の手順に従って **[制限付きエンティティ**] ページからユーザーを削除する前に、「[Office 365の侵害されたメール アカウントへの対応](https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account)」の説明に従って、アカウントの制御を回復するために必要な手順に従ってください。
- ユーザーのブロックを解除する前に、**ブロックされた送信者の履歴**というセルフヘルプ診断を実行し、ブロックおよびブロック解除の履歴、ならびに送信者のMFAステータスを確認してください。 この診断は、なぜDefender for Office 365が送信者を制限したのかを調査する際に有用です。 ショートカットリンク: [テストを実行する:送信者履歴](https://aka.ms/senderhistory)。

### Microsoft Defender ポータルの [制限付きエンティティ] ページからユーザーを削除する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メールとコラボレーション**&gt;**レビュー**&gt;**制限付きエンティティ** に移動します。 または、[ **制限付きエンティティ** ] ページに直接移動するには、 https://security.microsoft.com/restrictedentitiesを使用します。
2. [ **制限付きエンティティ** ] ページで、ブロックを解除するユーザー アカウントを特定します。 **[エンティティ]** の値は **[メールボックス] です**。

    列ヘッダーを選択して、その列で表示を並べ替えることができます。

    エンティティの一覧を標準間隔からコンパクト間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更**する] を選択し、[**Compact list**] を選択します。

    [ **検索** ] ボックスと対応する値を使用して、特定のユーザーを検索します。
3. エンティティの [チェック] ボックスを選択し、ページに表示される [ブロック解除] アクションを選択して、**ブロックを解除**するユーザーを選択します。
4. 開いた [ **ブロック解除] ユーザー** ポップアップで、[ **概要** ] ページで制限付きアカウントの詳細を確認します。 [ **推奨事項** ] セクションの提案を確認して、アカウントが侵害されていないことを確認するか、アカウントの制御を回復します。

    **[概要**] ページが終了したら、[**次へ**] を選択します。
5. [ **ユーザーのブロックを解除**する] ページで、推奨事項を検討し、[ **多要素認証** ] セクションと [ **パスワードの変更** ] セクションのリンクを使用して **MFA を有効に** し、これらの手順をまだ実行していない場合 **はユーザーのパスワードをリセット** します。 MFA を有効にし、パスワードをリセットすることは、将来のアカウント侵害に対する防御として適しています。

    [ **ユーザーのブロックの解除] ページ**が完了したら、[送信] を選択 **します**。
6. 警告ダイアログで、選択したユーザーの送信制限を削除しようとしていることを確認します。 アカウントがセキュリティで保護されていることを確認した場合は、[ **はい** ] を選択して確認します。

    注:

    ほとんどの状況では、1 時間以内にすべての制限をユーザーから削除する必要があります。 一時的な技術的な問題により、待機時間が長くなる可能性がありますが、合計待機時間は 24 時間以下にする必要があります。

### 制限されたユーザーのアラート設定を確認する

**ユーザーがメールの送信をブロックされると、ユーザーがメールの送信を制限**されているという既定のアラート ポリシーは、管理者に自動的に通知します。 アラート ポリシーの詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。

重要

アラートを機能させるには、監査ログを有効にする必要があります (既定ではオンになっています)。 監査ログが有効になっていることを確認するか、有効にするには、「 [監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、**Email &コラボレーション**&gt;**ポリシー & ルール**&gt;**Alert ポリシー**に移動します。 または、[ **アラート ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/alertpoliciesv2を使用します。
2. [ **アラート ポリシー** ] ページで、[ **ユーザーがメールを送信できないように制限されている]** という名前のアラートを見つけます。 アラートを名前で並べ替えたり、[ **検索** ] ボックスを使用してアラートを検索したりできます。

    名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、[**メールの送信を制限されたユーザー**] アラートを選択します。
3. 開いた **電子メールの送信を制限されたユーザー** ポップアップで、次の設定を確認または構成します。

    - **状態**: アラートが  オンになっていることを確認します。
    - [ **受信者の設定] セクションを** 展開し、[ **受信者** ] と [ **毎日の通知の制限** ] の値を確認します。

        値を変更するには、セクションで [ **受信者設定の編集]** を選択するか、ポップアップの上部にある [ **ポリシーの編集** ] を選択します。

        - 開いたウィザードの [ **このアラートがトリガーされたときにユーザーに通知するかどうかを決定** する] ページで、次の設定を確認または変更します。

            - **[電子メール通知のオプトイン]** が選択されていることを確認します。
            - **Email受信者**: 既定値は **TenantAdmins** グループ (**グローバル管理者**メンバー) です。 さらに受信者を追加するには、ボックスの空の領域をクリックします。 受信者の一覧が表示され、名前の入力を開始して、受信者をフィルター処理して選択できます。 名前の横にある [  ] を選択して、既存の受信者をボックスから削除します。
            - **毎日の通知の制限**: 既定値は **[制限なし]** です。

            [ **このアラートがトリガーされたときにユーザーに通知するかどうかを決定する** ] ページが完了したら、[ **次へ**] を選択します。
        - [ **設定の確認** ] ページで、[ **送信**] を選択し、[完了] を選択 **します**。
4. [メールの **送信が制限されたユーザー** ] ポップアップに戻り、ポップアップの上部にある [  ] を選択します。

### PowerShell Exchange Online使用して、[制限付きエンティティ] ページでユーザーを表示および削除する

メール送信が制限されているユーザーのリストを見るには、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で以下のコマンドを実行してください:

```powershell
Get-BlockedSenderAddress
```

制限付き送信者の識別子は送信者の種類によって異なります:

- **ホストされたメールボックス**:ブロックされたメールボックスのユーザープリンシパル名(UPN)。 UPNとプライマリSMTPアドレスが一致する必要はありません。
- **非ホスト送信者**:送信者が使用するSMTPアドレス。 例えば、オンプレミス送信者は送信側のSMTPアドレスでリストされています。

特定の制限付き送信者の詳細を見るには、 &lt;メールアドレス&gt; をホストされたメールボックスのUPNまたは非ホスト送信者のSMTPアドレスに置き換え、次のコマンドを実行します。

```powershell
Get-BlockedSenderAddress -SenderAddress <emailaddress> | Format-List
```

構文およびパラメーターの詳細については、「[Get-BlockedSenderAddress](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-blockedsenderaddress)」を参照してください。

制限付き送信者を削除するには、 &lt;emailaddress&gt; をホストされたメールボックスのUPNまたは非ホスト送信者のSMTPアドレスに置き換え、次のコマンドを実行します。

```powershell
Remove-BlockedSenderAddress -SenderAddress <emailaddress>
```

構文およびパラメーターの詳細については、「[Remove-BlockedSenderAddress](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-blockedsenderaddress)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/outbound-spam-sending-limits-troubleshoot"} -->
## Exchange Online での送信制限のトラブルシューティング - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-sending-limits-troubleshoot
- Summary: Exchange Online での送信送信制限、使用状況を監視する方法、およびユーザーと組織のブロックされた送信を解決する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Exchange Online では、スパム、一括郵送による不正使用、および侵害されたアカウントからサービスを保護するために、送信送信制限が適用されます。 ユーザーまたは組織がこれらの制限を超えると、電子メールの送信が制限されます。

### Exchange Online での送信制限

Exchange Online は、送信送信制限をすべてのクラウド メールボックスに適用します。 これらの制限は、ユーザー レベルと組織レベルで適用されます。

サービス制限の完全な一覧については、「 [Exchange Online の送信制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1)」を参照してください。

#### ユーザーごとの送信制限

受信者レート制限とメッセージレート制限は、サービス レベルで適用されるハード制限であり、増やすことはできません。

| 極限 | 値 | メモ |
| --- | --- | --- |
| **受信者レートの制限** | 1 日あたり 10,000 の受信者 | 24時間スライディングウィンドウ。 メールボックスは、過去 24 時間以内に送信された受信者の数が制限を下回るまで送信できません。 |
| **メッセージ レートの制限** | 1 分あたり 30 個のメッセージ | 超過した送信は制限され、以降の分に繰り越されます。 |
| **メッセージあたりの受信者の制限** | 500 人の受信者 (既定値) | Exchange 管理センター (EAC) または PowerShell で 1 から 1000 までカスタマイズできます。 詳細については、「[Office 365でカスタマイズ可能な受信者の制限](https://techcommunity.microsoft.com/t5/exchange-team-blog/customizable-recipient-limits-in-office-365/ba-p/1183228)」を参照してください。 |

注:

受信者のレート制限の場合、組織のアドレス帳内の配布グループは **1 人の受信者**としてカウントされます。 メールボックスの連絡先フォルダー内の配布グループは、メンバーごとに **個別に** カウントされます。

#### テナント外部受信者レート制限

テナント外部受信者レート制限 (TERRL) は、組織が 1 日に送信できる外部受信者の最大数です。 TERRL は、組織内のライセンス数に応じて自動的にスケーリングされます。 試用版組織の既定の制限は、1 日あたり 5,000 人の外部受信者です。

TERRL を超えると、送信者は配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) を受信し、次のエラーが発生します。

>
> `550 5.7.233 Your message can't be sent because your tenant exceeded its daily limit for sending email to external recipients (tenant external recipient rate limit).`

注:

TERRL では、配布グループのメンバーが個別にカウントされます。 たとえば、1,000 人の外部受信者を持つ配布グループに送信されたメッセージは、1,000 人の外部受信者としてカウントされます。

#### 送信スパム ポリシーの制限

管理者は、送信スパム ポリシーでより多くの制限を構成できます。 手順については、「 [送信スパム ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」を参照してください。

| 設定 | 説明 | 有効な範囲 |
| --- | --- | --- |
| **外部メッセージの制限** | 1 時間あたりの外部受信者の最大数 | 0 ~ 10,000 (0 = サービスの既定値) |
| **内部メッセージの制限** | 1 時間あたりの内部受信者の最大数 | 0 ~ 10,000 (0 = サービスの既定値) |
| **1 日あたりのメッセージの制限** | 1 日あたりの受信者の最大数 | 0 ~ 10,000 (0 = サービスの既定値) |

#### コネクタとリレーの送信制限

コネクタ、SMTP リレー、または直接送信シナリオを介して送信される送信メールには、次の制限が適用されます。

| 送信方法 | 極限 | 詳細 |
| --- | --- | --- |
| **クライアント SMTP 送信 (SMTP AUTH)** | 10,000 受信者/日、30 メッセージ/分 | 認証されたユーザー資格情報を使用します。 ユーザーごとの制限に従います。 |
| **SMTP リレー (コネクタベース)** | リレーに使用されるメールボックスあたり 10,000 受信者/日 | 構成済みの送信コネクタが必要です。 メールボックスのユーザーごとの制限に従います。 |
| **直接送信** | 受信制限の対象 (受信者あたり 3,600 メッセージ/時間) | 内部受信者にのみ送信します。 未認証;ユーザーごとの送信制限の対象ではありません。 |

ヒント

大量の送信メールを送信する必要があるアプリケーションまたはデバイスの場合は、クライアント SMTP 送信ではなく、コネクタまたは **Microsoft 以外の一括メール サービス**を介して **SMTP リレー**を使用します。 構成手順については、「 [Microsoft 365 を使用して電子メールを送信するように多機能デバイスまたはアプリケーションを設定する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365)」を参照してください。

### 使用状況の送信を監視する

送信メール アクティビティを監視し、潜在的な問題を検出するには、次のツールを使用します。

- **メッセージ トレース**: 個々の送信メッセージを追跡し、配信エラーを特定します。 詳細については、「 [Microsoft Defender ポータルのメッセージ トレース」を](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)参照してください。
- **メール フロー レポート**: Exchange 管理センターで次のレポートを使用して、送信送信を監視します。  の Exchange 管理センターにある [https://admin.exchange.microsoft.com/#/reports/mailflowreportsmain] レポート ページで、表示するレポートを選択します。 使用可能なレポートの完全な一覧については、「 [メール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports)」を参照してください。
    - **テナントの外部受信者への送信**レポート: 組織の TERRL の使用状況を表示します。
    - [受信制限を超えるメールボックス レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mailboxes-exceeding-receiving-limits-report): 異常に大きいボリュームを受信するメールボックスを識別します。
- **組み込みのアラート ポリシー**: 次の [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies) は既定で有効になっており **、TenantAdmins** (グローバル管理者) グループに通知を送信します。 Microsoft Defender ポータル () の https://security.microsoft.com/alertpoliciesv2ページで、設定を確認または変更するポリシーを検索します:
    - [電子メール送信の制限を超えました](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies): ユーザーが送信送信制限を超えています。
    - [疑わしい電子メール送信パターンが検出されました](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies): 通常とは異なる送信メール アクティビティがユーザーから検出されます。
    - [電子メールの送信を制限されたユーザー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies): 送信スパムが原因でユーザーの送信がブロックされます。

ヒント

プログラムによる監視には、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailtransportrulereport) で [Get-MailDetailTransportRuleReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficsummaryreport) コマンドレットと [Get-MailTrafficSummaryReport コマンドレットを](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)使用します。

### 一括送信者のベスト プラクティス

Exchange Online は、一括郵送のシナリオ向けに設計されていません。 送信ボリュームがこれらの制限を超える場合は、専用の一括メール サービス プロバイダーを使用します。 詳細な推奨事項については、「 [送信スパム保護](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about#recommendations-for-customers-who-want-to-send-mass-mailings-through-microsoft-365)」を参照してください。

#### 一括メールの代替手段

組織が一括またはマーケティングメールを送信する必要がある場合は、大量の送信用に設計されたサービスを使用します。

- **[Azure Communication Services 電子メール](https://learn.microsoft.com/ja-jp/azure/communication-services/concepts/email/email-overview)**: 大量のメール送信用に構築された Microsoft サービス。
- **Microsoft 以外の一括メール プロバイダー: 一括**送信用の専用サービス。
- **オンプレミスのメール サーバー**: 大量のメールを送信するための独自の電子メール インフラストラクチャを維持します。

#### アプリケーション メールの代替送信方法

次のオプションは、一括マーケティング電子メールではなく、アプリケーションによって生成されたメッセージまたはデバイスによって生成されるメッセージ用です。 これらの方法は引き続き Exchange Online の送信制限の対象となります。

- **Microsoft 365 経由の SMTP リレー**: 組織を経由してルーティングする必要があるアプリケーションによって生成されたメッセージの場合。 詳細については、「 [Microsoft 365 を使用して電子メールを送信するように多機能デバイスまたはアプリケーションを設定する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365#smtp-relay-configure-a-connector-to-relay-email-from-your-device-or-application-through-microsoft-365-or-office-365)」を参照してください。
- **直接送信**: 独自の組織にのみ送信するデバイス/アプリケーションの場合。 詳細については、「 [ダイレクト送信](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365#direct-send-send-mail-directly-from-your-device-or-application-to-microsoft-365-or-office-365)」を参照してください。

#### Microsoft 365 経由で一括メールを送信する必要がある場合

次のガイドラインに従って、リスクの [高い配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about)にブロックまたはルーティングされるリスクを軽減します。

- **電子メール認証の構成**: 送信ドメインの [SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、 [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、 [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) を設定します。
- **リストの健全性を保つ**: 無効なメールアドレスやバウンスしたメールアドレスを削除します。 配信停止の依頼には直ちに対応してください。 新しいサブスクライバーには、確認済みのオプトイン (ダブル オプトイン) を使用します。
- **コンテンツのベスト プラクティスに従う**: 一貫性のある認識可能な **From** アドレスを使用します。 明確で正確な **件名行を** 記述します。 見つけやすく、正常に機能する **配信停止** リンクを含めてください。
- **送信レートを管理**する: 一括送信を一度に送信するのではなく、一括送信を時間の経過と同時に分散します。 バウンス率を監視し、メールボックスあたり 1 分あたり 30 メッセージを超えないようにします。
- **ドメイン評判を保護**する: 一括メールにカスタム サブドメインを使用します (たとえば、マーケティング `m.contoso.com` )。 メッセージ トレースを使用して、メッセージが危険度の高い配信プールにルーティングされているかどうかを確認します。

### 制限を超えた場合の動作

次の表は、送信制限の各種類を超えたときの動作をまとめたものです。

| 制限を超えました | 動作 | ユーザー エクスペリエンス | 管理者通知 |
| --- | --- | --- | --- |
| **ユーザーごとの受信者レートの制限** | メールボックスは、24 時間スライド ウィンドウが制限を下回るまで送信できません。 | メッセージは拒否されます。 過去 24 時間の受信者数が 10,000 を下回った後、ユーザーはもう一度送信できます。 場合によっては、ユーザーが [\[制限付きエンティティ](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users) ] ページにも表示されることがあります。 | アラート: **電子メール送信の制限を超えました** |
| **ユーザーごとのメッセージ レート制限** | メッセージは送信速度が制限されます（キューに入れられ、その後数分にわたって配信されます）。 | わずかな送信遅延。NDR なし。 | 持続的でない限り、アラートはありません。 |
| **TERRL** | 外部受信者に送信するすべてのテナント ユーザーはブロックされます。 | NDR `550 5.7.233` 送信者に返されます。 | アラート: **電子メール送信の制限を超えました** |
| **送信スパム ポリシーの制限** | アクションはポリシー構成によって異なります (**[制限]**、[ **次の日まで制限]**、または **[アラートのみ]** )。 | 構成されたアクションに応じて、NDR または配信遅延。 | 設定された通知の受信者に通知されます。 |
| **送信スパムが検出されました** | [リスクの高い配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about)にルーティングされるメッセージ。 ボリュームが継続する場合、ユーザーは制限されます。 | 配信到達率の低下。最終的にはブロック。 | アラート: **疑わしいメール送信パターンが検出されました** |

ヒント

組織が送信制限に達する前に通知を受信するようにカスタム アラート ポリシーを設定します。 たとえば、TERRL の 80% にアラートを作成して、Microsoft 以外のプロバイダーへの送信またはシフトを再配布する時間を許可します。

### ブロックされた送信を解決する

ユーザーが送信制限を超えた場合、またはスパムの送信が検出された場合、Exchange Online はユーザーがメールを送信できないように制限します。 ユーザーは、Microsoft Defender ポータルの **制限されたエンティティ** ページ (https://security.microsoft.com/restrictedusers) に表示されます。

ブロックされたユーザーには、次の現象が表示されます。

- ユーザーは、電子メールを送信しようとしたときに、エラー コード [5.1.8](https://support.microsoft.com/servicing/Exchange/non-delivery-report/ndr-error-code-550-5-1-8-access-denied-bad-outbound-sender) (通常はスパムの疑いがあるため、送信送信者が不適切です) を含む NDR を受け取ります。
- [ **制限付きエンティティ** ] ページにユーザーが表示されます。
- 管理者は、**メール送信が制限されたユーザー**の[アラート通知](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users#verify-the-alert-settings-for-restricted-users)を受信します。

ユーザーのブロックを解除する前に、制限が適用された理由を確認します。

- **侵害されたアカウント**: アカウントが侵害され、スパムの送信に使用される可能性があります。 不審なアクティビティのサインイン ログを確認し、不明な受信トレイ ルールまたは転送ルールを探し、最近送信したアイテムを確認します。
- **正当な一括送信**: ユーザーは、制限を超えた大量のメールを意図的に送信しました。 「一括送信者のベスト プラクティス」で説明されている代替の送信方法を検討してください。

侵害されたアカウントを調査、修復、制限 **付きエンティティ** ページからユーザーを削除する詳細な手順については、「 [制限付きエンティティからブロックされたユーザーを削除する」ページを](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users)参照してください。

今後のブロックを防ぐには、次のアクションを実行します。

- 1 時間あたりの適切な制限と 1 日あたりの制限と通知を使用して[、送信スパム ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)します。
- **電子メール送信の制限を超えた**[アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)がアクティブであることを確認します。
- 制限の送信と一括メールの代替手段についてユーザーに通知します。
- [MFA を有効に](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) して、アカウントを侵害から保護します。
- [メール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports)と[メッセージ トレースを](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)定期的に確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/pim-in-mdo-configure"} -->
## Office 365 管理 アクセス用に Microsoft Defender Azure PIM を構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/pim-in-mdo-configure
- Summary: Microsoft Defender for Office 365 で昇格された特権タスクを実行し、データへのリスクを軽減ため、Just-In-Time の時間制限付きアクセスをユーザーに付与するために Azure PIM を統合する方法について説明します。

Privileged Identity Management (PIM) は、ユーザーが一定期間 (*タイム ボックス化された*期間とも呼ばれる) データにアクセスできるようにするAzure機能です。 必要な操作を行うために、必要なときにだけアクセス権が付与され、その後アクセス権は削除されます。 PIM は機密データへのユーザー アクセスを制限します。これにより、データやその他の設定に永続的にアクセスできる従来の管理者アカウントと比較してリスクが軽減されます。 では、この機能 (PIM) をOffice 365のMicrosoft Defenderでどのように使用できますか?

ヒント

PIM アクセスのスコープはロールと ID レベルで、複数のタスクを完了できるようにします。 これに対し、Privileged Access Management (PAM) のスコープはタスク レベルです。

### PIM を使用して、関連するタスクに対して Defender for Office 365 への just-in-time アクセスを付与する手順

管理者は、Office 365のMicrosoft Defenderと連携するように PIM を設定することで、ユーザーが必要な昇格された特権を*要求して正当化*するプロセスを作成します。

この記事では、セキュリティ チームの Alex というユーザーのシナリオを使用します。 次のシナリオで Alex のアクセス許可を昇格できます。

- 通常の日常業務（たとえば、[脅威ハンティング](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting)）のためのアクセス許可。
- 頻度の低い機密性の高い操作 ( [悪意のある配信メールの修復](https://learn.microsoft.com/ja-jp/defender-office-365/remediate-malicious-email-delivered-office-365)など) に対する一時的な高レベルの特権。

ヒント

この記事にはセキュリティ チームの Alex の具体的な手順が含まれていますが、他のアクセス許可に対しても同じ手順を実行できます。 たとえば、情報ワーカーが検索やケース作業を行うために eDiscovery へ日常的にアクセスする必要がある一方で、必要に応じて組織からデータをエクスポートするためのより高いアクセス許可が必要になる場合です。

***手順 1***. サブスクリプションの Azure PIM コンソールで、ユーザー (Alex) を Azure Security Reader の役割に追加し、ライセンス認証に関連するセキュリティ設定を構成します。

1. [Microsoft Entra 管理 センター](https://aad.portal.azure.com/)にサインインし、[**Microsoft Entra ID**&gt;**ロールと管理者**] を選択します。
2. 役割の一覧で**[セキュリティ リーダー]** を選択し、**[設定]**&gt;**[編集]** の順に選択します。
3. **「アクティブ化の最大期間 (時間)」**を通常の勤務日に設定し、「アクティブ化時」は**Azure MFA**が必要になるように設定します。
4. これは、日常的な操作に対する Alex の通常の特権レベルであるため、[ **アクティブ化に正当な理由が必要です**&gt;**Update**] をオフにします。
5. **割り当ての追加**&gt;**メンバーが選択されていません**&gt;を選択し、正しいメンバーを検索するには名前を選択または入力します。
6. [**選択**] ボタンを選択して、PIM 特権に追加する必要があるメンバーを選択し、&gt;[**次へ**] を選択し、&gt;[割り当ての追加] ページでは変更を加えず（割り当ての種類 *Eligible* と期間 *Permanently Eligible* はどちらも既定値です）、**Assign** を選択します。

ユーザーの名前 (このシナリオでは Alex) は、次のページの [適格な割り当て] の下に表示されます。 [Eligible assignments] にユーザーが表示されている場合、そのユーザーは、セキュリティ閲覧者ロール用に構成したアクティブ化の設定を使用して、PIM でそのロールをアクティブ化できることを意味します。

注:

Privileged Identity Managementの簡単なレビューについては、[Privileged Identity Managementの概要を](https://www.youtube.com/watch?v=VQMAg0sa_lE)参照してください。

[Image: 役割設定の詳細 - [セキュリティ閲覧者] ページ]

***手順 2***. 他のタスクに必要な 2 番目 (昇格された) アクセス許可グループを作成し、適格性を割り当てます。

[Privileged Access グループ](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups) を使用すると、独自のカスタム グループを作成し、アクセス許可を組み合わせたり、必要に応じてより細かな権限管理を行ったりすることで、組織の運用方針やニーズに対応できます。

#### 必要なアクセス許可を持つロールまたはロール グループを作成する

以下のいずれかの方法を実行します。

- [Microsoft Defender ポータルでEmail &コラボレーション ロール グループを作成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)します。

または

- Microsoft Defender の統合ロールベースのアクセス制御 (RBAC) でカスタム ロールを作成します。 詳細と手順については、「[統合 RBAC モデルMicrosoft Defender使用を開始](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac#start-using-microsoft-defender-unified-rbac-model)する」を参照してください。 Defender for Office 365固有のロール テンプレートと構成手順については、「[Defender for Office 365の統合 RBAC を構成する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/configure-unified-rbac-defender-office-365)」を参照してください。

いずれかのメソッドの場合:

- わかりやすい名前 ("Contoso Search and Purge PIM" など) を使用します。
- メンバーを追加しないでください。 必要なアクセス許可を追加して保存し、次の手順に進みます。

#### 昇格された権限用のセキュリティ グループを Microsoft Entra ID で作成する

昇格されたアクセス許可を保持し、グループの PIM を有効にするMicrosoft Entraセキュリティ グループを作成します。

1. [Microsoft Entra 管理 センター](https://aad.portal.azure.com/)に戻り、[**Microsoft Entra ID**&gt;**Groups**&gt;**新しいグループ**] に移動します。
2. 目的を反映するようにMicrosoft Entra グループに名前を付けます。現在**、所有者やメンバーは必要ありません**。
3. **Microsoft Entra ロールをグループに割り当て可能** を **はい** に設定します。
4. ロール、メンバー、または所有者を追加せず、グループを作成します。
5. 作成したグループに戻るし、[**Privileged Identity Management**&gt;**Enable PIM**] を選択します。
6. グループ内で、**対象となる割り当て**&gt;**割り当ての追加**&gt; を選択します。Search & Purge が必要なユーザーを **Member** ロールとして追加します。
7. グループの [特権アクセス] ウィンドウ内で **[設定]** を構成します。 **[メンバー]** の役割の設定を **[編集]** を選択します。
8. 組織に合わせてアクティブ化時間を変更します。 この例では、*更新* を選択する前に、*Microsoft Entra 多要素認証*、*正当な理由*、および **チケット情報** が必要です。

#### 新しく作成されたセキュリティ グループを役割グループに追加します。

注:

セキュリティ グループを役割グループに入れ子にすることが必要なのは、[必要なアクセス許可を持つ役割または役割グループを作成する] で Email & collaboration の役割グループを使用した場合のみです。 Defender 統合 RBAC では、Microsoft Entra グループへの直接アクセス許可の割り当てがサポートされており、PIM のグループにメンバーを追加できます。

1. [セキュリティと接続コンプライアンス PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-scc-powershell) を実行し、次のコマンドを実行して、Azureセキュリティ グループを役割グループのメンバーとして追加します。このグループのメンバーには、その役割グループに割り当てられたアクセス許可が付与されます。

    ```powershell
    Add-RoleGroupMember "<Role Group Name>" -Member "<Azure Security Group>"`
    ```

### Defender for Office 365 を使用して PIM の構成をテストする

次の手順を使用して、PIM 構成によって、予想される日常的なアクセスと昇格されたアクセス権が付与されることを確認します。

1. この時点で、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)内で管理アクセス権を持たないテスト ユーザー (Alex) でサインインします。
2. Microsoft Entra管理センターで、**Privileged Identity Management**を開き、日常のセキュリティ閲覧者ロールをアクティブにします。
3. Threat エクスプローラー を使用してメールを消去しようとすると、さらにアクセス許可が必要であることを示すエラーが表示されます。
4. Privileged Identity Management で、昇格された Search and Purge PIM グループをアクティブ化します。 しばらくすると、問題なく電子メールを消去できるようになります。

    [Image: [メール] タブの [アクション] ペイン]

管理ロールとアクセス許可の永続的な割り当ては、ゼロ トラストセキュリティ イニシアチブと一致しません。 代わりに、PIM を使用して、必要なツールへの Just-In-Time アクセスを許可できます。

*このコンテンツに使用されたブログ投稿とリソースにアクセスさせていただき、カスタマー エンジニア Ben Harris さんに感謝します。*
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/preset-security-policies"} -->
## 事前設定されたセキュリティ ポリシー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies
- Summary: 管理者は、すべてのクラウド メールボックスと Microsoft Defender for Office 365 の組み込みのセキュリティ機能全体に Standard ポリシー設定と Strict ポリシー設定を適用する方法を学ぶことができます

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

*事前設定されたセキュリティ ポリシー* を使用すると、推奨設定に基づいて多くの電子メール保護機能をユーザーに適用できます。 無限に構成可能なカスタム脅威ポリシーとは異なり、事前設定されたセキュリティ ポリシーの設定のほとんどすべてが構成可能ではなく、データセンターでの監視に基づいています。 事前設定されたセキュリティ ポリシーの脅威ポリシー設定は、不要な中断を回避しながら、有害なコンテンツをユーザーから遠ざけることのバランスを取ります。

organizationに応じて、事前設定されたセキュリティ ポリシーには、すべてのクラウド メールボックスとOffice 365のMicrosoft Defender[の組み込みセキュリティ機能で](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)使用できる保護機能の多く[が](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)用意されています。

次の事前設定されたセキュリティ ポリシーを使用できます。

- **Standard**事前設定されたセキュリティ ポリシー。
- **厳密な** 事前設定されたセキュリティ ポリシー。
- **組み込みの保護**プリセット セキュリティ ポリシー。 Defender for Office 365の基本的な安全な添付ファイルと安全なリンク保護を、次のユーザー全員に提供します。
    - 組み込み保護から除外されません。
    - **Standard**または**厳密な**事前設定されたセキュリティ ポリシーには含まれません。
    - カスタムの安全な添付ファイルまたは安全なリンク ポリシーには含まれません。

プロファイル、ポリシー、設定、および優先順位の詳細については、「 付録: 事前設定されたセキュリティ ポリシーのプロファイル、設定、およびポリシーの優先順位」を参照してください。

事前設定されたセキュリティ ポリシーを構成するには、「 標準および厳格な事前設定のセキュリティ ポリシーをユーザーに割り当てる 」および「 組み込みの保護プリセット セキュリティ ポリシーに除外を追加する」を参照してください。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[事前設定されたセキュリティ ポリシー**] ページに直接移動するには、https://security.microsoft.com/presetSecurityPoliciesを使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統一されたロールベースのアクセス制御 (RBAC)（Email & collaboration の Defender for Office 365 権限と Exchange Online 権限 の両方のトグルが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません): 承認および設定/セキュリティ設定/コア セキュリティ設定 (管理) または 承認および設定/セキュリティ設定/コア セキュリティ設定 (読み取り)。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *事前設定されたセキュリティ ポリシーの構成*: **組織の管理** または **セキュリティ管理者** の役割グループのメンバーシップ。
        - *事前設定されたセキュリティ ポリシーへの読み取り専用アクセス*: **グローバル閲覧者** ロール グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^、**セキュリティ管理者**、または **グローバル閲覧者** ロールのいずれかに所属しているユーザーには、必要なアクセス許可*と*Microsoft 365 の他の機能に対するアクセス許可が付与されます。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### Microsoft Defender ポータルを使用して、Standardと厳格な事前設定されたセキュリティ ポリシーをユーザーに割り当てる

Microsoft Defender ポータルでユーザーに Standard または Strict の事前設定されたセキュリティ ポリシーを割り当てるには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**テンプレート化されたポリシー** セクションの &gt;&gt;&gt;**プリセット セキュリティ ポリシー** に移動します。 または、[ **事前設定されたセキュリティ ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/presetSecurityPoliciesを使用します。
2. **[事前設定されたセキュリティ ポリシー**] ページに初めてアクセスすると、**Standard保護**と**厳密な保護**が オフになっている可能性があります。

    構成するトグルを **On** にスライドし、[ **保護設定の管理** ] を選択して構成ウィザードを開始します。
3. [**Exchange Online Protectionの適用**] ページで、すべてのクラウド メールボックスの組み込みセキュリティ機能を受け取る内部受信者を特定します (受信者の条件)。

    - **すべての受信者**
    - **特定の受信者**: 表示される次のいずれかの受信者条件を構成します。

        - **ユーザー**: 指定されたメールボックス、またはメール ユーザー。
        - **グループ**:
            - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
            - 指定したMicrosoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
        - **ドメイン**: 指定された[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)内のプライマリ メール アドレスを持つ組織内のすべての受信者。

        ヒント

        サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

    適正なボックスをクリックし、値の入力を開始し、結果で希望する値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

    ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーまたはグループの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

    条件は一度しか使用できませんが、条件には複数の値を含めることができます。

    - **同じ条件**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーが適用されます。
    - さまざまな**種類の条件**は、AND ロジックを使用します。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

        - ユーザー: `romain@contoso.com`
        - グループ: 役員

        そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。
    - **なし**
    - **これらの受信者を除外する**: **[すべての受信者** ] または [ **特定の受信者**] を選択した場合は、このオプションを選択して受信者の例外を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    [**Exchange Online Protectionの適用**] ページが終了したら、[**次へ**] を選択します。

    注:

    Defender for Office 365のない組織では、[**次へ**] を選択すると、[**レビュー**] ページに移動します (手順 9)。
4. [**Defender for Office 365 保護を適用**] ページで、Defender for Office 365 の保護が適用される内部受信者 (受信者の条件)、または適用されない内部受信者 (受信者の例外) を指定します。

    設定と動作は、手順 3 で説明した **[Exchange Online Protectionの適用**] ページと同じです。

    [Exchange Online Protectionの**適用**] ページで**選択した**のと同じ受信者を使用するには、[以前に選択した受信者] を選択することもできます。

    [**Defender for Office 365保護の適用**] ページが完了したら、[**次へ**] を選択します。

    ヒント

    organizationのすべてのユーザーが Defender for Office 365 ライセンスを持っているわけではない場合は、次の方法を使用して、対象ユーザーにのみ Defender for Office 365保護を適用できます。

    - **[指定された受信者**] を使用して、Office 365保護の**対象となる**ユーザーまたはグループを特定します。
    - [**これらの受信者を除外する**&gt;**特定の受信者**] を使用して、Defender でOffice 365保護を**受ける資格のない**ユーザーまたはグループを特定します。
5. [ **偽装保護** ] ページで、[ **次へ**] を選択します。
6. [ **攻撃者による偽装時にフラグを設定する電子メール アドレスの追加] ページで** 、 [ユーザー偽装保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)によって保護されている内部送信者と外部送信者を追加します。

    注:

    すべての受信者は、事前設定されたセキュリティ ポリシーで [メールボックス インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365) から偽装保護を自動的に受け取ります。

    Standardまたは厳密な事前設定されたセキュリティ ポリシーでは、ユーザー偽装保護に最大 350 人のユーザーを指定できます。

    送信者と受信者が以前に電子メールで通信した場合、ユーザー偽装保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージは偽装の試みとして識別できます。

    各エントリは、表示名と電子メール アドレスで構成されます。

    - **内部ユーザー**: **[有効なメールの追加** ] ボックスをクリックするか、ユーザーのメール アドレスの入力を開始します。 表示 **される [推奨される連絡先** ] ドロップダウン リストでメール アドレスを選択します。 ユーザーの表示名が [ **名前の追加** ] ボックスに追加されます (変更できます)。 ユーザーの選択が完了したら、[ **追加**] を選択します。
    - **外部ユーザー**: **[有効な電子** メールの追加] ボックスに完全なメール アドレスを入力し、表示される [ **推奨される連絡先** ] ドロップダウン リストでメール アドレスを選択します。 電子メール アドレスは、[ **名前の追加** ] ボックスにも追加されます (表示名に変更できます)。

    必要な回数だけこれらの手順を繰り返します。

    追加したユーザーは、[ **表示名** ] と [ **送信者のメール アドレス]** でページに一覧表示されます。 ユーザーを削除するには、エントリの横にある [  ] を選択します。

    [ **検索** ] ボックスを使用して、ページ上のエントリを検索します。

    [**Defender for Office 365保護の適用**] ページが完了したら、[**次へ**] を選択します。
7. [ **攻撃者によって偽装されたときにフラグを設定するドメインの追加] ページで** 、ドメイン偽装保護によって保護されている内部ドメインと外部 [ドメインを](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)追加します。

    注:

    所有するすべてのドメイン ([承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)) は、事前設定されたセキュリティ ポリシーでドメイン偽装保護を自動的に受け取ります。

    Standardまたは厳密な事前設定されたセキュリティ ポリシーでは、ドメイン偽装保護に最大 50 個のカスタム ドメインを指定できます。

    [ドメインの **追加** ] ボックスをクリックし、ドメイン値を入力し、Enter キーを押すか、ボックスの下に表示される値を選択します。 ボックスからドメインを削除してやり直すには、ドメインの横にある [  ] を選択します。 ドメインを追加する準備ができたら、[追加] を選択 **します**。 必要な回数だけこの手順を繰り返します。

    追加したドメインがページに表示されます。 ドメインを削除するには、値の横にある [  ] を選択します。

    追加したドメインがページに表示されます。 ドメインを削除するには、エントリの横にある [  ] を選択します。

    リストから既存のエントリを削除するには、エントリの横にある [  ] を選択します。

    [ **攻撃者が偽装したときにフラグを設定するドメインの追加]** が完了したら、[ **次へ**] を選択します。
8. [ **偽装としてフラグを付けないように信頼されたメール アドレスとドメインを追加** する] ページで、偽装保護から除外する送信者のメール アドレスとドメインを入力します。 これらの送信者からのメッセージは偽装攻撃としてフラグが設定されることはありませんが、送信者は引き続き Microsoft 365 と Defender for Office 365の他のフィルターによるスキャンの対象となります。

    注:

    信頼されたドメイン エントリには、指定したドメインのサブドメインは含まれません。 サブドメインごとにエントリを追加する必要があります。

    ボックスにメール アドレスまたはドメインを入力し、Enter キーを押すか、ボックスの下に表示される値を選択します。 ボックスから値を削除してやり直すには、値の横にある [  ] を選択します。 ユーザーまたはドメインを追加する準備ができたら、[追加] を選択 **します**。 必要な回数だけこの手順を繰り返します。

    追加したユーザーとドメインは、[ **名前]** と [ **種類**] でページに一覧表示されます。 エントリを削除するには、エントリの横にある [  ] を選択します。

    [ **信頼できるメール アドレスとドメインを偽装としてフラグを付けないように追加する** ] ページが完了したら、[ **次へ**] を選択します。
9. [ **変更の確認と確認** ] ページで、設定を確認します。 ウィザードで [ **戻る** ] または特定のページを選択して、設定を変更できます。

    [ **変更の確認と確認** ] ページが完了したら、[確認] を選択 **します**。
10. **標準保護が更新されました** ページまたは **厳密な保護が更新されました** ページで、**完了** を選択します。

### Microsoft Defender ポータルを使用して、Standardと厳密な事前設定されたセキュリティ ポリシーの割り当てを変更する

**Standard Protection** または **Strict Protection** プリセット セキュリティ ポリシーの割り当てを変更するには、「Microsoft Defender ポータルを使用して Standard と Strict のプリセット セキュリティ ポリシーをユーザーに割り当て、必要に応じて既存のポリシーの割り当てを更新する」の手順に従います。

既存の条件と例外を保持したまま**、Standard保護**または**厳密な保護**の事前設定されたセキュリティ ポリシーを無効にするには、トグルを Off にスライド**します**。 ポリシーを有効にするには、トグルを On にスライド**します**。

### Microsoft Defender ポータルを使用して、組み込みの保護プリセットセキュリティ ポリシーに除外を追加する

ヒント

**組み込みの保護**プリセット セキュリティ ポリシーは、Defender for Office 365の任意の数のライセンスを持つ組織内のすべてのユーザーに適用されます。 この保護の適用は、管理者が Defender をOffice 365保護用に特別に構成するまで、最も広範なユーザーセットをセキュリティで保護する精神にあります。 **組み込み保護**は既定で有効になっているため、お客様は製品ライセンス条項に違反することを心配する必要はありません。 ただし、すべてのユーザーに対して**組み込みの保護**が継続されるように、Office 365 ライセンスに対して十分な Defender を購入することをお勧めします。

**組み込みの保護**プリセット セキュリティ ポリシーは、**Standard**または**厳密な**事前設定されたセキュリティ ポリシー、またはカスタムの安全なリンクまたは安全な添付ファイル ポリシーで定義されている受信者には影響しません。 そのため、安全なリンクと安全な添付ファイルの保護の対象ではないユーザー (Defender for Office 365 ライセンスを持たないユーザー) を除外する場合を除き、通常、**組み込みの保護**プリセットセキュリティ ポリシーの例外はお勧めしません。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**テンプレート化されたポリシー** セクションの &gt;&gt;&gt;**プリセット セキュリティ ポリシー** に移動します。 または、[ **事前設定されたセキュリティ ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/presetSecurityPoliciesを使用します。
2. [**既定のセキュリティ ポリシー**] ページ**で、[組み込み保護**] セクションで [**除外の追加 (推奨されません)]** を選択します。
3. 開いた [ **組み込みの保護から除外する** ] ポップアップで、組み込みの安全なリンクと安全な添付ファイルの保護から除外される内部受信者を特定します。

    - **Users**
    - **グループ**:
        - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
        - 指定したMicrosoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
    - **ドメイン**

    適切なボックスをクリックし、値の入力を開始し、ボックスの下に表示される値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

    ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

    例外は一度だけ使用できますが、例外には複数の値を含めることができます。

    - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
    - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。
4. [ **組み込みの保護から除外** する] ポップアップが完了したら、[保存] を選択 **します**。

### これらの手順が正常に機能したことをどうやって確認できますか？

**Standard保護**または**厳格な保護**セキュリティ ポリシーがユーザーに正常に割り当てられたことを確認するには、既定値が [**厳密な**保護] 設定とは異なる**Standard保護**設定とは異なる保護設定を使用します。

たとえば、スパム (信頼度の高くないスパム) として識別されたメールの場合、メッセージがStandard**保護**ユーザーの迷惑メール Email フォルダーに配信され、**厳格な保護**ユーザーに対して検疫されていることを確認します。

または、[一括メール](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)の場合は、BCL 値が 6 以上では **標準保護** ユーザーのメッセージが迷惑メール フォルダーに配信され、BCL 値が 5 以上では **厳格な保護** ユーザーのメッセージが隔離されることを確認します。

### Exchange Online PowerShell の事前設定されたセキュリティ ポリシー

PowerShell では、事前設定されたセキュリティ ポリシーは次の要素で構成されます。

- **個々の脅威ポリシー**: マルウェア対策ポリシー、スパム対策ポリシー、フィッシング対策ポリシー、安全なリンク ポリシー、安全な添付ファイル ポリシーなどです。 これらのポリシーは、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) の標準ポリシー管理コマンドレットを使用して表示されます。

    - すべてのクラウド メールボックスの組み込みのセキュリティ機能:
        - **[Get-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-antiphishpolicy)**
        - **[Get-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-hostedcontentfilterpolicy)** (スパム対策ポリシー)
        - **[Get-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-malwarefilterpolicy)**
    - Defender for Office 365 の保護:
        - **[Get-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safeattachmentpolicy)**
        - **[Get-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinkspolicy)**

    警告

    事前設定されたセキュリティ ポリシーに関連付けられている個々の脅威ポリシーを作成、変更、または削除しないでください。 Standardまたは厳密な事前設定されたセキュリティ ポリシーの個々の脅威ポリシーを作成するためにサポートされる唯一の方法は、Microsoft Defender ポータルで既定のセキュリティ ポリシーを初めて有効にすることです。
- **規則**: Standardの事前設定されたセキュリティ ポリシー、厳密な事前設定されたセキュリティ ポリシー、および組み込みの保護の事前設定されたセキュリティ ポリシーには、個別の規則が使用されます。 ルールは、ポリシー (ポリシーが適用されるユーザー) の受信者の条件と例外を定義します。 これらの規則は、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で次のコマンドレットを使用して管理します。

    - すべてのクラウド メールボックスの組み込みのセキュリティ機能の規則:
        - **[Disable-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-eopprotectionpolicyrule)**
        - **[Enable-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-eopprotectionpolicyrule)**
        - **[Get-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-eopprotectionpolicyrule)**
        - **[New-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-eopprotectionpolicyrule)**
        - **[Set-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-eopprotectionpolicyrule)**
    - Office 365保護に関する Defender の規則:
        - **[Disable-ATPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-atpprotectionpolicyrule)**
        - **[Enable-ATPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-atpprotectionpolicyrule)**
        - **[Get-ATPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-atpprotectionpolicyrule)**
        - **[New-ATPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-atpprotectionpolicyrule)**
        - **[Set-ATPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atpprotectionpolicyrule)**
    - 組み込み保護の事前設定されたセキュリティ ポリシーの規則:
        - **[Get-ATPBuiltInProtectionRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-atpbuiltinprotectionrule)**
        - **[New-ATPBuiltInProtectionRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-atpbuiltinprotectionrule)**
        - **[Set-ATPBuiltInProtectionRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atpbuiltinprotectionrule)**

    Standardおよび厳密な事前設定されたセキュリティ ポリシーの場合、これらの規則は、Microsoft Defender ポータルで事前設定されたセキュリティ ポリシーを初めて有効にするときに作成されます。 事前設定されたセキュリティ ポリシーをオンにしていない場合、関連付けられている規則は存在しません。 事前設定されたセキュリティ ポリシーをオフにしても、関連付けられているルールは削除されません。

サポートされているシナリオについては、「 PowerShell を使用して既定のセキュリティ ポリシーで個々の脅威ポリシーを表示する」、 PowerShell を使用して事前設定されたセキュリティ ポリシーのルールを表示する、 PowerShell を使用して事前設定されたセキュリティ ポリシーをオンまたはオフにする、 PowerShell を使用してプリセットセキュリティ ポリシーの受信者の条件と例外を指定する方法を参照してください。

Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。

#### PowerShell を使用して、事前設定されたセキュリティ ポリシー内の個々の脅威ポリシーを表示する

Microsoft Defender ポータルでStandardの事前設定されたセキュリティ ポリシーまたは厳密な事前設定されたセキュリティ ポリシーをオンにしていない場合は、事前設定されたセキュリティ ポリシーに関連する脅威ポリシーは存在しません。

- **組み込み保護プリセット セキュリティ ポリシー**: 関連ポリシーの名前は Built-In Protection Policy です。 これらのポリシーの IsBuiltInProtection プロパティの値は True です。

    組み込みの保護プリセット セキュリティ ポリシーの個々の脅威ポリシーを表示するには、次のコマンドを実行します。

    ```powershell
    Write-Output -InputObject ("`r`n"*3),"Built-in protection Safe Attachments policy",("-"*79);Get-SafeAttachmentPolicy -Identity "Built-In Protection Policy" | Format-List; Write-Output -InputObject ("`r`n"*3),"Built-in protection Safe Links policy",("-"*79);Get-SafeLinksPolicy -Identity "Built-In Protection Policy" | Format-List
    ```
- **Standard事前設定されたセキュリティ ポリシー**: 関連付けられている脅威ポリシーには、`Standard Preset Security Policy<13-digit number>`という名前が付けられます。 たとえば、「 `Standard Preset Security Policy1622650008019` 」のように入力します。 ポリシーの RecommendPolicyType プロパティ値がStandard。

    - **すべてのクラウド メールボックス専用の組み込みのセキュリティ機能**を持つ組織のStandard事前設定されたセキュリティ ポリシーの個々の脅威ポリシーを表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"Standard anti-malware policy",("-"*79);Get-MalwareFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard anti-spam policy",("-"*79);Get-HostedContentFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard anti-phishing policy",("-"*79);Get-AntiPhishPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"
        ```
    - **Defender for** Office 365を使用する組織のStandard事前設定されたセキュリティ ポリシーの個々の脅威ポリシーを表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"Standard anti-malware policy",("-"*79);Get-MalwareFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard anti-spam policy",("-"*79);Get-HostedContentFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard anti-phishing policy",("-"*79);Get-AntiPhishPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard Safe Attachments policy",("-"*79);Get-SafeAttachmentPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"; Write-Output -InputObject ("`r`n"*3),"Standard Safe Links policy",("-"*79);Get-SafeLinksPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Standard"
        ```
- **厳密な事前設定されたセキュリティ ポリシー**: 関連付けられている脅威ポリシーには、 `Strict Preset Security Policy<13-digit number>`という名前が付けられます。 たとえば、「 `Strict Preset Security Policy1642034872546` 」のように入力します。 ポリシーの RecommendPolicyType プロパティ値は Strict です。

    - **すべてのクラウド メールボックス専用の組み込みのセキュリティ機能**を持つ組織の厳密な事前設定されたセキュリティ ポリシーの個々の脅威ポリシーを表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"Strict anti-malware policy",("-"*79);Get-MalwareFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict anti-spam policy",("-"*79);Get-HostedContentFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict anti-phishing policy",("-"*79);Get-AntiPhishPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"
        ```
    - **Defender for Office 365**を使用する組織の厳密な事前設定されたセキュリティ ポリシーの個々の脅威ポリシーを表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"Strict anti-malware policy",("-"*79);Get-MalwareFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict anti-spam policy",("-"*79);Get-HostedContentFilterPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict anti-phishing policy",("-"*79);Get-AntiPhishPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict Safe Attachments policy",("-"*79);Get-SafeAttachmentPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"; Write-Output -InputObject ("`r`n"*3),"Strict Safe Links policy",("-"*79);Get-SafeLinksPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Strict"
        ```

#### PowerShell を使用して、事前設定されたセキュリティ ポリシーのルールを表示する

Microsoft Defender ポータルでStandardの事前設定されたセキュリティ ポリシーまたは厳密な事前設定されたセキュリティ ポリシーをオンにしていない場合は、それらのポリシーに関連付けられている規則は存在しません。

- **組み込みの保護プリセット セキュリティ ポリシー**: ATP Built-In 保護規則という名前の規則は 1 つだけです。

    現在の組み込み保護規則を表示し、プリセット ポリシーが有効かどうか、およびスコープの設定方法を確認するには、次のコマンドを実行します。

    ```powershell
    Get-ATPBuiltInProtectionRule
    ```
- **Standard事前設定されたセキュリティ ポリシー**: 関連付けられている規則には、プリセット セキュリティ ポリシー Standardという名前が付けられます。

    次のコマンドを使用して、Standard事前設定されたセキュリティ ポリシーに関連付けられている規則を表示します。

    - Standard プリセット **セキュリティ ポリシー内のすべてのクラウド メールボックスの組み込みセキュリティ機能**に関連付けられているルールを表示するには、次のコマンドを実行します。

        ```powershell
        Get-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - Standardの事前設定されたセキュリティ ポリシーで **Defender for Office 365保護**に関連付けられている規則を表示するには、次のコマンドを実行します。

        ```powershell
        Get-ATPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - **両方のルール**を同時に表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"EOP rule - Standard preset security policy",("-"*79);Get-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"; Write-Output -InputObject ("`r`n"*3),"Defender for Office 365 rule - Standard preset security policy",("-"*79);Get-ATPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
- **厳密な事前設定されたセキュリティ ポリシー**: 関連付けられている規則は、厳密な事前設定されたセキュリティ ポリシーという名前です。

    次のコマンドを使用して、Strict プリセット セキュリティ ポリシーに関連付けられているルールを表示します。

    - 厳密な事前設定された **セキュリティ ポリシー内のすべてのクラウド メールボックスの組み込みセキュリティ機能** に関連付けられているルールを表示するには、次のコマンドを実行します。

        ```powershell
        Get-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```
    - 厳密な事前設定されたセキュリティ ポリシーで **Defender for Office 365保護**に関連付けられている規則を表示するには、次のコマンドを実行します。

        ```powershell
        Get-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```
    - **両方のルール**を同時に表示するには、次のコマンドを実行します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"EOP rule - Strict preset security policy",("-"*79);Get-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"; Write-Output -InputObject ("`r`n"*3),"Defender for Office 365 rule - Strict preset security policy",("-"*79);Get-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```

#### PowerShell を使用して、事前設定されたセキュリティ ポリシーをオンまたはオフにする

PowerShell でStandardまたは厳密な事前設定されたセキュリティ ポリシーを有効または無効にするには、ポリシーに関連付けられている規則を有効または無効にします。 ルールの State プロパティの値は、ルールが [有効] または [無効] のどちらであるかを示します。

組織に[すべてのクラウド メールボックス向けの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)のみがある場合は、そのルールを無効または有効にできます。

organizationに Defender for Office 365がある場合は、すべてのクラウド メールボックスの組み込みセキュリティ機能**のルールと**、Office 365保護用の Defender のルール (両方のルールを有効または無効にする) の規則を有効または無効にします。

- **すべてのクラウド メールボックス専用の組み込みのセキュリティ機能を持つ組織**:

    - 次のコマンドを実行して、Standardと厳密な事前設定されたセキュリティ ポリシーの規則が現在有効か無効かを判断します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"EOP protection rule",("-"*50); Get-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy" | Format-Table Name,State; Write-Output -InputObject ("`r`n"*3),"EOP protection rule",("-"*50); Get-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy" | Format-Table Name,State
        ```
    - 次のコマンドを実行して、Standardプリセットセキュリティポリシーをオフにします。

        ```powershell
        Disable-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - 次のコマンドを実行して、Strict プリセット セキュリティ ポリシーをオフにします。

        ```powershell
        Disable-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```
    - 次のコマンドを実行して、Standardの事前設定されたセキュリティ ポリシーを有効にします。

        ```powershell
        Enable-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - 次のコマンドを実行して、Strict プリセット セキュリティ ポリシーを有効にします。

        ```powershell
        Enable-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```
- **Defender for Office 365を持つ組織**:

    - 次のコマンドを実行して、Standardと厳密な事前設定されたセキュリティ ポリシーの規則が現在有効か無効かを判断します。

        ```powershell
        Write-Output -InputObject ("`r`n"*3),"EOP protection rule",("-"*50);Get-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy" | Format-Table Name,State; Write-Output -InputObject `r`n,"Defender for Office 365 protection rule",("-"*50);Get-ATPProtectionPolicyRule -Identity "Standard Preset Security Policy" | Format-Table Name,State; Write-Output -InputObject ("`r`n"*3),"EOP protection rule",("-"*50);Get-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy" | Format-Table Name,State; Write-Output -InputObject `r`n,"Defender for Office 365 protection rule",("-"*50);Get-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy" | Format-Table Name,State
        ```
    - 次のコマンドを実行して、Standardプリセットセキュリティポリシーをオフにします。

        ```powershell
        Disable-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"; Disable-ATPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - 次のコマンドを実行して、Strict プリセット セキュリティ ポリシーをオフにします。

        ```powershell
        Disable-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"; Disable-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```
    - 次のコマンドを実行して、Standardの事前設定されたセキュリティ ポリシーを有効にします。

        ```powershell
        Enable-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy"; Enable-ATPProtectionPolicyRule -Identity "Standard Preset Security Policy"
        ```
    - 次のコマンドを実行して、Strict プリセット セキュリティ ポリシーを有効にします。

        ```powershell
        Enable-EOPProtectionPolicyRule -Identity "Strict Preset Security Policy"; Enable-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy"
        ```

#### PowerShell を使用して、事前設定されたセキュリティ ポリシーの受信者の条件と例外を指定する

受信者の条件または例外は 1 回だけ使用できますが、条件または例外には複数の値を含めることができます。

- **同じ条件や例外**に複数の**値**がある場合は、OR ロジック (たとえば、*&lt;recipent1&gt;* または *&lt;recipent2&gt;*) を使用します:

    - **条件**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーが適用されます。
    - **例外**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーは適用されません。
- 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。
- さまざまな**種類の条件**は、AND ロジックを使用します。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

    - ユーザー: `romain@contoso.com`
    - グループ: 役員

    そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。

組み込みの保護プリセット セキュリティ ポリシーでは、受信者の例外のみを指定できます。 すべての例外パラメーター値が空 (`$null`) の場合、ポリシーに例外はありません。

Standardと厳密な事前設定されたセキュリティ ポリシーでは、[すべてのクラウド メールボックスの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)の受信者条件と例外を指定し、Defender for Office 365の保護を行うことができます。 すべての条件と例外パラメーター値が空 (`$null`) の場合、Standardまたは厳密な事前設定されたセキュリティ ポリシーに対する受信者の条件や例外はありません。

- **組み込みの保護プリセット セキュリティ ポリシー**:

    次の構文を使用してください。

    ```powershell
    Set-ATPBuiltInProtectionRule -Identity "ATP Built-In Protection Rule" -ExceptIfRecipientDomainIs <"domain1","domain2",... | $null> -ExceptIfSentTo <"user1","user2",... | $null> -ExceptIfSentToMemberOf <"group1","group2",... | $null>
    ```

    この例では、以前に構成したすべての受信者の例外を組み込みの保護プリセットセキュリティ ポリシーから削除するため、ポリシーは再びすべての受信者に適用されます。

    ```powershell
    Set-ATPBuiltInProtectionRule -Identity "ATP Built-In Protection Rule" -ExceptIfRecipientDomainIs $null -ExceptIfSentTo $null -ExceptIfSentToMemberOf $null
    ```

    構文とパラメーターの詳細については、「 [Set-ATPBuiltInProtectionRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atpbuiltinprotectionrule)」を参照してください。
- **標準または厳格のプリセット セキュリティ ポリシー**

    次の構文を使用してください。

    ```powershell
    <Set-EOPProtectionPolicyRule | SetAtpProtectionPolicyRule> -Identity "<Standard Preset Security Policy | Strict Preset Security Policy>" -SentTo <"user1","user2",... | $null> -ExceptIfSentTo <"user1","user2",... | $null> -SentToMemberOf <"group1","group2",... | $null> -ExceptIfSentToMemberOf <"group1","group2",... | $null> -RecipientDomainIs <"domain1","domain2",... | $null> -ExceptIfRecipientDomainIs <"domain1","domain2",... | $null>
    ```

    この例では、Standard プリセット セキュリティ ポリシー内のすべてのクラウド メールボックスの組み込みセキュリティ機能から Executives 配布グループのメンバーを除外するため、これらのメンバーは Standard 保護の対象になりません。

    ```powershell
    Set-EOPProtectionPolicyRule -Identity "Standard Preset Security Policy" -ExceptIfSentToMemberOf Executives
    ```

    この例では、指定されたセキュリティ操作 (SecOps) メールボックスを、厳密な事前設定されたセキュリティ ポリシーのDefender for Office 365保護から除外します。SecOps メールボックスでは、通常、セキュリティ調査のために異なる処理が必要になるためです。

    ```powershell
    Set-ATPProtectionPolicyRule -Identity "Strict Preset Security Policy" -ExceptIfSentTo "SecOps1","SecOps2"
    ```

    構文とパラメーターの詳細については、「 [Set-EOPProtectionPolicyRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-eopprotectionpolicyrule) 」および [「Set-ATPProtectionPolicyRule」を参照](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Set-atpprotectionpolicyrule)してください。

### 付録: 事前設定されたセキュリティ ポリシーのプロファイル、設定、およびポリシーの優先順位

事前設定されたセキュリティ ポリシーは、次の要素で構成されます。

- Profiles
- ポリシー
- ポリシー設定

これらの要素については、次のセクションで説明します。

さらに、事前設定されたセキュリティ ポリシーが他のポリシーとの 優先順位 にどのように適合するかを理解することが重要です。

#### 事前設定されたセキュリティ ポリシーのプロファイル

プロファイルは、保護のレベルを決定します。 次のプロファイルは、事前設定されたセキュリティ ポリシーで使用できます。

- **標準保護**: ほとんどのユーザーに適した基本プロファイル。
- **厳密な保護**: 選択したユーザー (高い値のターゲットまたは優先順位のユーザー) に対して、より積極的なプロファイル。
- **組み込みの保護** (Office 365専用Microsoft Defender): 安全なリンクと安全な添付ファイルにのみ既定の脅威ポリシーを効果的に提供します。

一般に、**厳格な保護**プロファイルは、**標準保護**プロファイルよりも、害の少ないメール（たとえば、バルク メールやスパム）を隔離しない傾向がありますが、両方のプロファイルの設定の多くは同じです（特に、マルウェアやフィッシングのような明らかに有害なメールに関する設定）。 設定の違いの比較については、 事前設定されたセキュリティ ポリシーのポリシー設定の表を参照してください。

プロファイルをオンにしてユーザーを割り当てるまで、Standardと厳密な事前設定されたセキュリティ ポリシーは誰にも割り当てされません。 一方、組み込みの保護プリセットセキュリティ ポリシーは、既定ですべての受信者に割り当てられますが、例外を構成できます。

重要

組み込みの保護プリセット セキュリティ ポリシーに例外を構成しない限り、organizationのすべての受信者は安全なリンクと安全な添付ファイルの保護を受け取ります。

#### プリセット セキュリティ ポリシー内のポリシー

事前設定されたセキュリティ ポリシーでは、すべてのクラウド メールボックスの組み込みセキュリティ機能と、Office 365のMicrosoft Defenderに対して、個々の脅威ポリシーの特別なバージョンが使用されます。 これらの個々の脅威ポリシーは、*標準保護*または**厳格な保護**の事前設定されたセキュリティ ポリシーをユーザーに割り当てた**後**に作成されます。

- **すべてのクラウド メールボックスの組み込みのセキュリティ機能の脅威ポリシー**: これらのポリシーは、クラウド メールボックスを持つすべての組織にあります。

    - **[Standard Preset Security Policy](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) および Strict Preset Security Policy という名前のスパム対策ポリシー**
    - **[Standard プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure) および Strict プリセット セキュリティ ポリシー という名前のマルウェア対策ポリシー**
    - [すべてのクラウド メールボックスに対するフィッシング対策ポリシー (スプーフィング)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)。名前は **Standard Preset Security Policy** および **Strict Preset Security Policy** (スプーフィング設定) です。

    注:

    送信スパム ポリシーは、事前設定されたセキュリティ ポリシーの一部ではありません。 既定の送信スパム ポリシーは、事前設定されたセキュリティ ポリシーのメンバーを自動的に保護します。 または、カスタム送信スパム ポリシーを作成して、事前設定されたセキュリティ ポリシーのメンバーの保護をカスタマイズすることもできます。 詳細については、「 [送信スパム フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」を参照してください。
- **Microsoft Defender for Office 365 における脅威ポリシー**: これらのポリシーは、Microsoft 365 E5 または Defender for Office 365 アドオン サブスクリプションを利用している組織で使用できます。

    - Defender for Office 365のフィッシング対策ポリシーには、**Standard事前設定されたセキュリティ ポリシー**と**厳密な事前設定されたセキュリティ ポリシー**という名前が付けられています。これには、次のものが含まれます。
        - すべてのクラウド メールボックスのフィッシング対策ポリシーで使用できるのと同じ [なりすまし設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) 。
        - [偽装設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)
        - [フィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)
    - [安全なリンク ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)という名前の**標準プリセット セキュリティ ポリシー**、**厳格なプリセット セキュリティ ポリシー**、および**組み込み保護ポリシー**。
    - [安全な添付ファイル ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)という名前の**標準プリセット セキュリティ ポリシー**、**厳格なプリセット セキュリティ ポリシー**、および**組み込み保護ポリシー**。

すべてのクラウド メールボックスの組み込みのセキュリティ機能を、Defender for Office 365保護とは異なるユーザーに適用することも、すべての保護を同じ受信者に適用することもできます。

#### 事前設定されたセキュリティ ポリシーのポリシー設定

事前設定されたセキュリティ保護プロファイルの個々の脅威ポリシーを変更することはできません。 事前設定されたセキュリティ ポリシーは既定またはカスタムの脅威ポリシーよりも優先順位が高いため、厳密な事前設定されたセキュリティ ポリシーが *常に最初に* 適用され、その後に標準の事前設定セキュリティ ポリシーが適用され、次に既定またはカスタムの脅威ポリシーが適用されます。 詳細については、事前設定されたセキュリティ ポリシーとその他の脅威ポリシーの優先順位に関するページを参照してください。

- 関連する[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)を含む、Standard、Strict、および組み込み保護の脅威ポリシー設定は、[クラウド組織向けの推奨されるメールおよびコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)の機能一覧表に記載されています。
- Exchange Online PowerShell を使用して、すべてのポリシー設定値をすばやく表示することもできます。 手順については、「 PowerShell を使用して、事前設定されたセキュリティ ポリシーで個々の脅威ポリシーを表示する」を参照してください。

ただし、Defender for Office 365 で[偽装保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)を受け取るために、個々のユーザー (送信者) とドメインを構成する必要があります。 それ以外の場合、事前設定されたセキュリティ ポリシーは、次の種類の偽装保護を自動的に構成します。

- 所有するすべてのドメイン ([承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)) のドメイン偽装保護。
- [メールボックス インテリジェンス保護 (連絡先グラフ)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)。

Standardの事前設定されたセキュリティ ポリシーと厳密な事前設定されたセキュリティ ポリシーの意味のあるポリシー設定の違いを次の表にまとめます。

| - | Standard | 厳格 |
| --- | --- | --- |
| **マルウェア対策ポリシー** | 違いはありません | 違いはありません |
| **迷惑メール対策ポリシー** |  |  |
| **バルク準拠レベル (BCL) に達したか超えた場合の**検出アクション (*BulkSpamAction*) | **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`) | **隔離メッセージ** (`Quarantine`) |
| **一括メールのしきい値** (*BulkThreshold*) | 6 | 5 |
| **スパム** 検出アクション (*SpamAction*) | **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`) | **隔離メッセージ** (`Quarantine`) |
| **フィッシング対策ポリシー** |  |  |
| **スプーフィング インテリジェンスによってメッセージがスプーフィングとして検出された場合** (*AuthenticationFailAction*) | **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`) | **隔離メッセージ** (`Quarantine`) |
| **最初の接触安全ヒントを表示** する (*EnableFirstContactSafetyTips*) | 選択済み (`$true`) | 選択済み (`$true`) |
| **メールボックス インテリジェンスが偽装ユーザーを検出した場合** (*MailboxIntelligenceProtectionAction*) | **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`) | **隔離メッセージ** (`Quarantine`) |
| **フィッシングメールのしきい値** (*PhishThresholdLevel*) | **3 - より強力** (`3`) | **4 - 最も積極的 (**`4`) |
| **安全な添付ファイルに関するポリシー** | 違いはありません | 違いはありません |
| **安全なリンク ポリシー** | 違いはありません | 違いはありません |

組み込みの保護、標準、および厳格プリセット セキュリティ ポリシーにおける Safe Attachments と Safe Links の設定の違いを、次の表にまとめています。

| - | 内蔵の保護機能 | 標準と厳格 |
| --- | --- | --- |
| **安全な添付ファイルに関するポリシー** | 違いはありません | 違いはありません |
| **安全なリンク ポリシー** |  |  |
| **ユーザーが元の URL をクリックできるようにする** (*AllowClickThrough*) | 選択済み (`$true`) | [未選択] (`$false`) |
| **URL を書き換えない、安全なリンク API のみを使用してチェックを行う** (*DisableURLRewrite*) | 選択済み (`$true`) | [未選択] (`$false`) |
| **organization内で送信された電子メール メッセージに安全なリンクを適用**する (*EnableForInternalSenders*) | [未選択] (`$false`) | 選択済み (`$true`) |

これらの設定の詳細については、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の機能テーブルを参照してください。

#### 事前設定されたセキュリティ ポリシーとその他の脅威ポリシーの優先順位

受信者が複数のポリシーで定義されている場合、ポリシーは次の順序で適用されます。

1. 厳密な事前設定されたセキュリティ ポリシー。
2. 標準のプリセット セキュリティ ポリシー。
3. [Defender for Office 365評価ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#audit-mode-vs-blocking-mode-for-defender-for-office-365)
4. ポリシーの優先順位に基づくカスタム脅威ポリシー (数値が小さい方が優先度が高いことを示します)。
5. 安全なリンクと安全な添付ファイルの組み込みの保護プリセット セキュリティ ポリシー。マルウェア対策、スパム対策、フィッシング対策の既定の脅威ポリシー。

この順序は、Defender ポータルの個々の脅威ポリシーのページに表示されます (ポリシーはページに表示されている順序で適用されます)。

たとえば、管理者は、Standardの事前設定されたセキュリティ ポリシーと、同じ受信者を持つカスタムスパム対策ポリシーを構成します。 Standardの事前設定されたセキュリティ ポリシーのスパム対策ポリシー設定は、カスタムスパム対策ポリシーまたは既定のスパム対策ポリシーの設定ではなく、ユーザーに適用されます。

Standardまたは厳密な事前設定されたセキュリティ ポリシーをユーザーのサブセットに適用し、organization内の他のユーザーにカスタム脅威ポリシーを適用することを検討してください。 この要件を満たすために、次の方法を検討してください。

- 例外が不要になるように、Standardの事前設定されたセキュリティ ポリシー、厳密な事前設定されたセキュリティ、およびカスタム脅威ポリシーで明確なグループまたは受信者のリストを使用します。 この方法を使用すると、同じユーザーに適用される複数のポリシーと優先順位の影響を考慮する必要はありません。
- 複数のポリシーが同じユーザーに適用されないようにできない場合は、次の方法を使用します。
    - **Strict** プリセット セキュリティ ポリシーで例外として、**Standard** プリセット セキュリティ ポリシーおよびカスタム脅威ポリシーの設定を適用する受信者を構成します。
    - カスタム脅威ポリシーの設定を、**Standard**の事前設定されたセキュリティ ポリシーの例外として取得する必要がある受信者を構成します。
    - 組み込みの保護プリセットセキュリティ ポリシーまたは既定の脅威ポリシーの設定をカスタム脅威ポリシーの例外として取得する受信者を構成します。

**組み込みの保護**プリセットセキュリティ ポリシーは、既存の安全なリンクポリシーまたは安全な添付ファイル ポリシーの受信者には影響しません。 **Standard保護**、**厳密な保護**、カスタムの安全なリンク ポリシー、またはカスタムの安全な添付ファイル ポリシーを既に構成している場合、これらのポリシーは*常に* *組み込み保護***の前に**適用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/priority-accounts-security-recommendations"} -->
## Microsoft 365 の優先度アカウント、優先度アカウント、Office 365の優先度アカウント、Microsoft 365 の優先度アカウントに関するセキュリティに関する推奨事項 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-security-recommendations
- Summary: 管理者は、Microsoft 365 組織の優先アカウントについて、セキュリティ設定を強化し、レポート、アラート、調査を活用する方法を学ぶことができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

すべてのユーザー アカウントが同じ会社情報にアクセスできるわけではありません。 一部のアカウントでは、機密情報にアクセスできます。 たとえば、財務データ、製品開発スケジュール、重要なビルド システムへのパートナー アクセスなどです。 侵害された場合、これらのアカウントは深刻な脅威になります。 これらの種類のアカウント *を優先度アカウントと呼びます*。 優先度アカウントには、CEO、CISO、CFO、インフラストラクチャ管理者アカウント、ビルド システム アカウントなどが含まれます (ただし、これらに限定されません)。

Office 365のMicrosoft Defenderでは、アラート、レポート、調査のフィルターで使用できるタグとして優先度アカウントがサポートされています。 詳細については、「[Microsoft Defender for Office 365 のユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

攻撃者の場合、通常のユーザーまたは不明なユーザーにランダムネットをキャストする通常のフィッシング攻撃は非効率的です。 一方、優先度の高いアカウントを狙う*スピアフィッシング*や*ホエーリング*攻撃は、攻撃者にとって非常に見返りが大きいです。 そのため、優先度の高いアカウントでは、アカウントの侵害を防ぐために通常よりも強力な保護が必要です。

Microsoft 365 および Microsoft Defender for Office 365には、優先度アカウントにセキュリティの追加レイヤーを提供するいくつかの重要な機能が含まれています。 この記事では、これらの機能とその使用方法について説明します。

[Image: アイコン 形式のセキュリティに関する推奨事項の概要]

| タスク | すべてのOffice 365 Enterpriseプラン | Microsoft 365 E3 | Microsoft 365 E5 |
| --- | --- | --- | --- |
| 優先度アカウントのサインイン セキュリティを強化する |  |  |  |
| 優先度アカウントに対して厳密な事前設定されたセキュリティ ポリシーを使用する |  |  |  |
| 優先度アカウントにユーザー タグを適用する |  |  |  |
| アラート、レポート、検出の優先度アカウントを監視する |  |  |  |
| ユーザーのトレーニング |  |  |  |

注:

*特権アカウント* (管理者アカウント) のセキュリティ保護については、[この記事](https://learn.microsoft.com/ja-jp/purview/privileged-access-management)を参照してください。

### 優先度アカウントのサインイン セキュリティを強化する

優先度アカウントでは、サインイン セキュリティを強化する必要があります。 多要素認証 (MFA) を要求し、レガシ認証プロトコルを無効にすることで、サインイン のセキュリティを強化できます。

手順については、 [手順 1 を参照してください。MFA を使用してリモート ワーカーのサインイン セキュリティを強化します](https://learn.microsoft.com/ja-jp/microsoft-365/solutions/empower-people-to-work-remotely-secure-sign-in)。 この記事はリモート ワーカーに関する記事ですが、優先度の高いユーザーにも同じ概念が適用されます。

注:

前の記事で説明したように、すべての優先度ユーザーのレガシ認証プロトコルをグローバルに無効にすることを強くお勧めします。 ビジネス要件でこれを行うことを妨げる場合は、Exchange Onlineは、レガシ認証プロトコルの範囲を制限するのに役立つ次の制御を提供します。

- 個々のメールボックスで POP3 および IMAP4 アクセスを無効にすることができます。 組織レベルで認証済み SMTP を無効にし、引き続き必要な特定のメールボックスで有効にすることができます。 手順については、次の記事を参照してください。
    - [ユーザーの POP3 または IMAP4 アクセスを有効または無効にする](https://learn.microsoft.com/ja-jp/exchange/clients-and-mobile-in-exchange-online/pop3-and-imap4/enable-or-disable-pop3-or-imap4-access)
    - [認証されたクライアント SMTP 送信を有効または無効にする (SMTP AUTH)](https://learn.microsoft.com/ja-jp/exchange/clients-and-mobile-in-exchange-online/authenticated-client-smtp-submission)

### 優先度アカウントに対して厳密な事前設定されたセキュリティ ポリシーを使用する

優先度の高いユーザーには、[すべてのクラウド メールボックスの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)と Defender for Office 365の保護に対して、より厳格なアクションが必要です。

たとえば、迷惑メールとして分類されたメッセージを迷惑メール Email フォルダーに配信する代わりに、優先度アカウント用のメッセージと同じメッセージを検疫する必要があります。

この厳格なアプローチを優先度アカウントに実装するには、事前設定されたセキュリティ ポリシーで Strict プロファイルを使用します。

事前設定されたセキュリティ ポリシーは、Microsoft 365 および Defender for Office 365のすべての脅威ポリシーに対して推奨される厳格なポリシー設定を適用するための便利で中心的な場所です。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

厳格なポリシー設定と既定のポリシー設定とStandardポリシー設定の違いについて詳しくは、「[クラウド組織向けの推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」をご覧ください。

### 優先度アカウントにユーザー タグを適用する

Office 365プラン 2 のMicrosoft Defenderのユーザー タグ (Microsoft 365 E5またはアドオン サブスクリプションの一部として) は、レポートやインシデント調査で特定のユーザーまたはユーザー のグループをすばやく識別して分類する方法です。

**優先度アカウント** は、組み込みのユーザー タグ ( *システム タグ*と呼ばれます) の一種であり、優先度アカウントを含むインシデントとアラートを識別するために使用できます。 優先度アカウントの詳細については、「**優先順位アカウントの**[管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。

また、カスタム タグを作成して、優先度アカウントをさらに識別して分類することもできます。 詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。 優先度アカウント (システム タグ) **は、** カスタム ユーザー タグと同じインターフェイスで管理できます。

### アラート、レポート、検出の優先度アカウントを監視する

優先ユーザーをセキュリティで保護してタグ付けした後、Microsoft 365 と Defender for Office 365がこれらのユーザーを保護する方法を確認できます。 ユーザー タグをサポートする機能については、次の表を参照してください。

| 機能 | 説明 |
| --- | --- |
| アラート | 影響を受けるユーザーのユーザー タグが表示され、Microsoft Defender ポータルの **[アラート**] ページでフィルターとして使用できます。 詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。 |
| インシデント | 関連付けられたすべてのアラートのユーザー タグは、Microsoft Defender ポータルの [**インシデント**] ページに表示されます。 詳細については、「 [インシデントとアラートの管理](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts)」を参照してください。 |
| カスタム アラート ポリシー | Microsoft Defender ポータルでは、ユーザー タグに基づいてアラート ポリシーを作成できます。 詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。 |
| エクスプローラー <br> リアルタイムの検出 | **エクスプローラー** (Defender for Office 365 Plan 2) または**リアルタイム検出** (Defender for Office 365 Plan 1) では、ユーザー タグがEmailグリッド ビューとEmail詳細ポップアップに表示されます。 ユーザー タグは、フィルター可能なプロパティとしても使用できます。 詳細については、「[脅威エクスプローラーのタグ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#tags-in-threat-explorer)」を参照してください。 |
| メール エンティティ ページ | Microsoft 365 E5および Defender for Office 365 Plan 1 と Plan 2 の適用されたユーザー タグに基づいて電子メールをフィルター処理できます。 詳細については、「[Email エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)」を参照してください。 |
| キャンペーン ビュー | ユーザー タグは、Office 365 プラン 2 のMicrosoft Defenderのキャンペーン ビューの多くのフィルター可能なプロパティの 1 つです。 詳細については、「 [キャンペーン ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)」を参照してください。 |
| 脅威保護の状態レポート | **脅威保護の状態レポート**のほぼすべてのビューと詳細テーブルで、**優先度アカウント**で結果をフィルター処理できます。 詳細については、「 [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)」を参照してください。 |
| 上位の送信者と受信者のレポート | このユーザー タグは、organizationの上位 20 件のメッセージ送信者に追加できます。 詳細については、「 [上位の送信者と受信者レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#top-senders-and-recipients-report)」を参照してください。 |
| 侵害されたユーザー レポート | このレポートには、Exchange Onlineメールボックスを持つ Microsoft 365 組織で **[不審]** または [**制限付**き] としてマークされているユーザー アカウントが表示されます。 詳細については、「 [侵害されたユーザー レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#compromised-users-report)」を参照してください。 |
| 管理申請とユーザーが報告したメッセージ | 分析のために、Microsoft Defender ポータルの [申請] ページを使用して、電子メール メッセージ、URL、添付ファイルを Microsoft に送信します。 詳細については、「[管理申請とユーザーが報告したメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)」を参照してください。 |
| 隔離 | 検疫は、 **優先度アカウント**に対して危険または望ましくない可能性のあるメッセージを保持するために使用できます。 詳細については、「[メール メッセージの検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)」を参照してください。 |
| 攻撃シミュレーション | セキュリティ ポリシーとプラクティスをテストするには、ターゲット ユーザーに対して問題のないサイバー攻撃シミュレーションを実行します。 詳細については、「 [攻撃シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#target-users)」を参照してください。 |
| 優先アカウントのメールの問題に関するレポート | Exchange 管理センター (EAC) の**優先度アカウントレポートのEmailの問題**には、**優先度アカウント**の配信不能メッセージと遅延メッセージに関する情報が含まれています。 詳細については、「[優先度アカウントレポートのEmailの問題」を](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-email-issues-for-priority-accounts-report)参照してください。 |

### ユーザーのトレーニング

優先アカウントを使用してユーザーをトレーニングすると、それらのユーザーとセキュリティ運用チームの時間と不満を大幅に節約できます。 精通しているユーザーは、疑わしいメール メッセージで添付ファイルを開いたりリンクをクリックしたりする可能性が低く、疑わしい Web サイトを回避する可能性が高くなります。

「ハーバード・ケネディ・スクール[・サイバーセキュリティ・キャンペーン・ハンドブック](https://www.hks.harvard.edu/publications/cybersecurity-campaign-playbook)」は、フィッシング攻撃を特定するためのユーザーのトレーニングなど、organization内のセキュリティ意識の強い文化を確立するための優れたガイダンスを提供します。

Microsoft 365 には、organizationでユーザーに通知するのに役立つ次のリソースが用意されています。

| 概念 | リソース | 説明 |
| --- | --- | --- |
| Microsoft 365 | [カスタマイズ可能な学習経路](https://learn.microsoft.com/ja-jp/office365/customlearning/) | これらのリソースは、組織内のユーザー向けトレーニングを作成するのに役立ちます。 |
| Microsoft 365 セキュリティ | [学習モジュール: Microsoft 365 の組み込みのインテリジェントなセキュリティを使用して、organizationをセキュリティで保護する](https://learn.microsoft.com/ja-jp/training/modules/security-with-microsoft-365) | このモジュールを使用すると、Microsoft 365 セキュリティ機能の連携方法を説明し、これらのセキュリティ機能の利点を明確に説明できます。 |
| 多要素認証 | [Microsoft Authenticator アプリをダウンロードしてインストールする](https://support.microsoft.com/account-billing/351498fc-850a-45da-b7b6-27e523b8702a) | この記事は、エンド ユーザーが多要素認証とは何か、またそれがorganizationで使用されている理由を理解するのに役立ちます。 |
| 攻撃シミュレーション トレーニング | [攻撃シミュレーション トレーニングの使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started) | Office 365プラン 2 のMicrosoft Defenderの攻撃シミュレーション トレーニングを使用すると、管理者は特定のユーザー グループに対するシミュレートされたフィッシング攻撃を構成、起動、追跡できます。 |

さらに、Microsoft では、ユーザーが「 [ハッカーやマルウェアからアカウントとデバイスを保護する](https://support.microsoft.com/office/066d6216-a56b-4f90-9af3-b3a1e9a327d6)」で説明されているアクションを実行することをお勧めします。 それらの操作を次に示します。

- 強力なパスワードの使用
- デバイスの保護
- Windows および Mac PC でのセキュリティ機能の有効化 (アンマネージド デバイスの場合)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/priority-accounts-turn-on-priority-account-protection"} -->
## Office 365のMicrosoft Defenderで優先度アカウント保護を構成して確認する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection
- Summary: 管理者は、Microsoft Defender for Office 365 Plan 2 組織で優先アカウント保護を有効にする方法について確認できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365 プラン 2 のMicrosoft Defenderを持つ Microsoft 365 組織では、*優先度アカウント保護*は、**Priority アカウント** タグが適用されているアカウントに適用される、差別化されたレベルの保護です。 Priority アカウント タグとユーザーに適用する方法の詳細については、「 [優先順位アカウントの管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。

優先度アカウント保護は、通常のユーザーにはメリットのない会社のエグゼクティブに合わせて調整された追加のヒューリスティックを提供します。 優先アカウント保護は、Microsoft データセンターからの広範なデータに基づく会社の役員のメール フロー パターンに適しています。

既定では、Defender for Office 365 Plan 2 を使用する組織では、優先度アカウント保護が有効になっています。 この既定の動作は、Priority アカウントとしてタグ付けされたアカウントが自動的に優先度アカウント保護を受け取ります。

次のセクションでは、優先度アカウント保護を確認または有効にする方法と、その結果を表示する場所について説明します。

### はじめに把握しておくべき情報

開始する前に、Microsoft Defender ポータルと必要なアクセス許可にアクセスできることを確認してください。

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。
- このセクションの手順を実行するには、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR の統合されたロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ** の場合。Defender ポータルにのみ適用され、PowerShell には適用されません）: **認可と設定/システム設定/読み取りと管理** または **認可と設定/システム設定/読み取り専用**。
    - [Exchange Onlineアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo): **Organization Management** ロール グループまたは**セキュリティ管理者**ロール グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**ロールのメンバーであるユーザーには、必要なアクセス許可*に加え*、Microsoft 365 の他の機能に対するアクセス許可も付与されます。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- 優先度アカウントの保護は、優先度アカウント タグが適用されている **アカウント** に適用されます。 手順については、「 [優先度アカウントの管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。
- 優先アカウントタグは、*ユーザータグ*の一種です。 カスタム ユーザー タグを作成して、レポートやその他の機能で特定のユーザー グループを区別できます。 ユーザー タグの詳細については、「[Office 365のMicrosoft Defenderのユーザー タグ」を](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)参照してください。
- このセクションの PowerShell の手順を使用するには、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) に接続します。

### Microsoft Defender ポータルで優先度アカウント保護を確認または有効にする

注:

優先アカウント保護をオフにすることはお勧めしません。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**設定**&gt;**メールとコラボレーション**&gt;**優先アカウント保護** に移動します。 または、[ **優先度アカウント保護** ] ページに直接移動するには、 https://security.microsoft.com/securitysettings/priorityAccountProtectionを使用します。
2. [ **Priority account protection]\(優先度アカウント保護\)** ページで、[ **Priority account protection]\(優先度アカウント保護** \) がオンになっていることを確認します ( )。

    [Image: [Priority account protection](https://learn.microsoft.com/ja-jp/defender-office-365/優先アカウント保護) をオンにします。]

#### Exchange Online PowerShell で優先度アカウント保護を確認または有効にする

優先アカウント保護が有効になっていることを PowerShell を使用して確認する場合は、[powerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で次のコマンドを実行します。

```powershell
Get-EmailTenantSettings | Format-List Identity,EnablePriorityAccountProtection
```

EnablePriorityAccountProtection プロパティの値 True は、優先度アカウント保護が有効になっていることを意味します。 値 False は、優先度アカウントの保護がオフになっていることを意味します。

優先度アカウント保護を有効にするには、次のコマンドを実行します。

```powershell
Set-EmailTenantSettings -EnablePriorityAccountProtection $true
```

構文とパラメーターの詳細については、「 [Get-EmailTenantSettings](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-emailtenantsettings) 」および [「Set-EmailTenantSettings](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-emailtenantsettings)」を参照してください。

### 優先度アカウント保護からの差別化された保護を確認する

優先度アカウント保護の効果は、次のレポート機能に表示されます。

- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)
    - [メール別データを見る &gt;検出技術別のフィッシングおよびチャートの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)。
    - [メール別データを見る &gt;検出技術別のスパムおよびチャートの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--spam-and-chart-breakdown-by-detection-technology)。
    - [Email &gt;マルウェア別のデータ表示と、検出技術別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)
    - [ポリシーの種類別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#chart-breakdown-by-policy-type)
    - [配送状況別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#chart-breakdown-by-delivery-status)
- [脅威エクスプローラーとリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)
- [メール エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)

Priority アカウント タグとその他のユーザー タグをフィルターとして使用できる場所については、「 [レポートと機能のユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about#user-tags-in-reports-and-features)」を参照してください。

#### 脅威保護の状態レポート

**脅威保護の状態**レポートには、Microsoft 365 と Defender for Office 365の組み込み保護によって検出およびブロックされた悪意のあるコンテンツと悪意のあるメールに関する情報がまとめられます。 詳細については、「 [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)」を参照してください。

レポートの**Email &gt; Phish**、**Email &gt; Spam**、**Email &gt; Malware**、**ポリシーの種類**、および**配信状態**ビューで、**フィルター**を選択すると、優先アカウント保護オプションと**はい**の値を選択できます。 このオプションを使用すると、優先度アカウント保護検出によってレポート内のデータをフィルター処理できます。

#### 脅威エクスプローラー

脅威エクスプローラーの詳細については、「[脅威のエクスプローラーとリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。

Threat エクスプローラー で優先度アカウント保護の結果を表示するには、次の手順を実行します。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メールとコラボレーション**&gt;**エクスプローラー** に移動します。 または、エクスプローラー ページに直接移動するには、を使用します。
2. **[Explorer]** ページの [**すべてのメール**]、[**マルウェア**]、または [**フィッシング**] タブで、[**コンテキスト**&gt;**次のいずれかに等しい**&gt;**優先アカウントの保護**] を選択し、[**更新**] を選択します。

    [Image: Threat エクスプローラー 内のコンテキスト フィルター。]

#### メール エンティティ ページ

Email エンティティ ページは、Defender ポータルの多くの場所 (**Threat エクスプローラー** (**エクスプローラー** とも呼ばれます) から入手できます。 詳細については、「[Email エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)」を参照してください。

[Email エンティティ] ページで、[**分析**] タブを選択します。**[優先度アカウント保護**] が [**脅威検出の詳細**] セクションに一覧表示されます。

[Image: [アカウント保護の優先順位] の結果を示すEmail エンティティ ページの [分析] タブ。]
<!-- /MSL-PAGE -->
