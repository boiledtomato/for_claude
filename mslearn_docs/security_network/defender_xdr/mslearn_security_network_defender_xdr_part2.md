# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender XDR・Exposure Management (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 72

---

<!-- MSL-PAGE {"url":"defender-xdr/alert-classification-suspicious-ip-password-spray"} -->
## パスワード スプレー アクティビティに関連する疑わしい IP アドレスのアラート分類 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alert-classification-suspicious-ip-password-spray
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: パスワード スプレー アクティビティに関連する疑わしい IP アドレスに関連するアラートを調査して確認し、ネットワークを保護するために推奨されるアクションを実行します。

脅威アクターは、パスワード推測手法を使用して、ユーザー アカウントにアクセスします。 パスワード スプレー攻撃では、脅威アクターは、多くの異なるアカウントに対して最も使用されるパスワードのいくつかに頼る可能性があります。 多くのユーザーがまだ既定の脆弱なパスワードを使用しているため、攻撃者はパスワード スプレーを使用してアカウントを侵害することに成功しました。

このプレイブックは、IP アドレスに危険というラベルが付けられたり、パスワード スプレー攻撃に関連付けられたり、不明な場所からユーザーがサインインしたり、ユーザーが予期しない多要素認証 (MFA) プロンプトを受け取ったりするなど、原因不明の疑わしいアクティビティが検出されたインスタンスを調査するのに役立ちます。 このガイドは、セキュリティ オペレーション センター (SOC) や、アラートを確認、処理、管理、分類する IT 管理者などのセキュリティ チーム向けです。 このガイドは、アラートを [真陽性 (TP) または偽陽性 (FP)](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts) として迅速に分類するのに役立ち、TP の場合は、攻撃を修復し、セキュリティ リスクを軽減するために推奨されるアクションを実行します。

このガイドを使用した場合の目的の結果は次のとおりです。

- パスワード スプレー IP アドレスに関連付けられているアラートが悪意のある (TP) または誤検知 (FP) アクティビティとして識別されました。
- IP アドレスがパスワード スプレー攻撃を実行している場合は、必要なアクションを実行しました。

### アラートを調査する

このプレイブックでは、パスワード スプレー IP アラートを調査し、組織をさらに攻撃から保護するための推奨されるアクションを実行するためのステップバイステップのガイダンスを提供します。

#### 1. アラートを確認する

アラート キュー内のパスワード スプレー アラートの例を次に示します。

[Image: Microsoft Defender 365 アラートのスクリーンショット。]

パスワードスプレー警告は、脅威情報源によると、総当たりやパスワードスプレーの試みに関連する可能性のあるIPアドレスから不審なユーザー活動があることを意味します。

#### 2. IP アドレスを調査する

疑わしい IP アドレスからのアクティビティを確認して、パターンがパスワード スプレーの動作と一致するかどうかを判断します。

- IP から生成された[Defender for Cloud Appsのアクティビティ フィルター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)を確認します。

    - **サインインの試行はほとんど失敗していますか?**
    - **サインインの試行間隔は疑わしいと見なされますか?** 自動パスワード スプレー攻撃は、試行の間隔が定期的に設定される傾向があります。
    - **ユーザーまたは複数のユーザーが [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/microsoft-365/admin/security-and-compliance/multi-factor-authentication-microsoft-365) プロンプトを使用してサインインしようとしましたか?** これらの試行の存在は、IP が悪意を持たないことを示している可能性があります。
    - **レガシ プロトコルは使用されますか?** POP3、IMAP、SMTP などのプロトコルを使用すると、パスワード スプレー攻撃を実行しようとする可能性があります。 `Unknown(BAV2ROPC)`のユーザー エージェント (デバイスの種類) に  が見つかる場合、レガシ プロトコルが使用されていることを示します。 アクティビティログを見る際は、次のスクリーンショットのように**デバイスタイプ**欄に`Unknown(BAV2ROPC)`を探してください。 レガシープロトコルのサインイン活動は、他の疑わしい活動とさらに相関しなければなりません。

        [Image: デバイスの種類を示す Microsoft Defender 365 インターフェイスのスクリーンショット。]

        *図 1. [デバイスの種類] フィールドには、Microsoft Defender XDR`Unknown(BAV2ROPC)`ユーザー エージェントが表示されます。*
    - **匿名プロキシまたは Tor ネットワークの使用を確認します。** 脅威アクターは、多くの場合、これらの代替プロキシを使用して情報を非表示にし、トレースが困難になります。 ただし、上記のプロキシのすべての使用が悪意のあるアクティビティと相関しているわけではありません。 より良い攻撃インジケーターを提供する可能性があるその他の不審なアクティビティを調査する必要があります。
    - IP アドレスは仮想プライベート ネットワーク (VPN) から送信されますか? VPN は信頼できますか? **IP が VPN から送信されたかどうかを確認し、**[RiskIQ Enterprise 脅威インテリジェンス](https://community.riskiq.com/learn-more/enterprise)などのツールを使用して、その背後にある組織を確認します。
    - **同じサブネット/ISP を持つ他の IP を確認します。** パスワード スプレー攻撃は、同じサブネット/ISP 内の多数の異なる IP から発生する場合があります。
- **テナントの IP アドレスは一般的ですか?** 過去 30 日間にテナントに IP アドレスが表示されたかどうかを確認するには、アクティビティ ログを確認します。
- **テナント内の IP から発生したその他の疑わしいアクティビティまたはアラートを検索します。** 調査するアクティビティの例としては、メールの削除、転送ルールの作成、サインインが成功した後のファイルのダウンロードなどがあります。
- RiskIQ などのツールを使用して**、IP アドレスのリスク スコアを確認**します。

#### 3. サインイン後に疑わしいユーザー アクティビティを調査する

アラート IP アドレスが疑わしいと特定したら、その IP からサインインしたアカウントを確認します。 複数のアカウントが侵害され、その IP アドレスまたは類似の IP アドレスからのサインインに成功した可能性があります。

アラートが発生した直後に、IP アドレスからサインインが成功したすべての試行をフィルター処理します。 次に、サインイン後に、そのようなアカウントで悪意のあるアクティビティや異常なアクティビティを検索します。

- ユーザー アカウント アクティビティ

    **パスワード スプレー アクティビティの前のアカウントのアクティビティが疑わしいではないことを検証します。** たとえば、共通の場所や ISP に基づく異常なアクティビティがある場合、アカウントが以前に使用していなかったユーザー エージェントを利用している場合、他のゲスト アカウントが作成された場合、悪意のある IP からサインインした後に他の資格情報が作成された場合など、チェックします。
- アラート

    **ユーザーがパスワード スプレー アクティビティの前に他のアラートを受け取ったかどうかを確認します。** これらのアラートは、ユーザー アカウントが侵害される可能性があることを示します。 たとえば、不可能な旅行アラート、頻度の低い国/地域からのアクティビティ、疑わしい電子メールの削除アクティビティなどがあります。
- インシデント

    **アラートがインシデントを示す他のアラートに関連付けられているかどうかを確認します。** その場合は、インシデントに他の真陽性アラートが含まれているかどうかをチェックします。

### 高度なハンティング クエリ

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) は、クエリベースの脅威ハンティング ツールで、ネットワーク内のイベントを検査し、脅威インジケーターを見つけることができます。

以下のクエリを使って、悪意のあるIPから最もリスクスコアが高いサインイン試行のアカウントを探してください。 クエリを実行する前に、調査したい不審なIPに `ip_address` 変数を設定してください。 クエリはまた、すべての成功したサインイン試行と対応するリスクスコアをフィルタリングします。

```kusto
let start_date = now(-7d);
let end_date = now();
let ip_address = ""; // enter here the IP address
AADSignInEventsBeta
| where Timestamp between (start_date .. end_date)
| where IPAddress == ip_address
| where isnotempty(RiskLevelDuringSignIn)
| project Timestamp, IPAddress, AccountObjectId, RiskLevelDuringSignIn, Application, ResourceDisplayName, ErrorCode
| sort by Timestamp asc
| sort by AccountObjectId, RiskLevelDuringSignIn
| partition by AccountObjectId ( top 1 by RiskLevelDuringSignIn ) // remove line to view all successful logins risk scores
```

以下のクエリを使って、疑わしいIPが過去8時間のサインイン試行でレガシープロトコルを使用していたかどうかを確認してください。 このクエリはユーザーエージェントごとのサインインイベントをまとめるため、 `Unknown(BAV2ROPC)`などのレガシープロトコル指標を特定できます。

```kusto
let start_date = now(-8h);
let end_date = now();
let ip_address = ""; // enter here the IP address
AADSignInEventsBeta
| where Timestamp between (start_date .. end_date)
| where IPAddress == ip_address
| summarize count() by UserAgent
```

このクエリを使用して、疑わしい IP に関連付けられている過去 7 日間のすべてのアラートを確認します。

```kusto
let start_date = now(-7d);
let end_date = now();
let ip_address = ""; // enter here the IP address
let ip_alert_ids = materialize ( 
        AlertEvidence
            | where Timestamp between (start_date .. end_date)
            | where RemoteIP == ip_address
            | project AlertId);
AlertInfo
| where Timestamp between (start_date .. end_date)
| where AlertId in (ip_alert_ids)
```

以下のクエリを使って、過去8時間以内に疑わしいIPから正常にサインインしたアカウントのクラウドアプリの活動を確認してください。 このクエリは、指定されたIPからの成功したサインインをフィルタリングして侵害されたアカウントを特定し、その後、クラウドアプリケーションの活動をタイプごとにまとめます。

```kusto
let start_date = now(-8h);
let end_date = now();
let ip_address = ""; // enter here the IP address
let compromise_users = 
    materialize ( AADSignInEventsBeta
                    | where Timestamp between (start_date .. end_date)
                    | where IPAddress == ip_address
                    | where ErrorCode == 0
                    | distinct AccountObjectId);
CloudAppEvents
    | where Timestamp between (start_date .. end_date)
    | where AccountObjectId in (compromise_users)
    | summarize ActivityCount = count() by AccountObjectId, ActivityType
    | extend ActivityPack = pack(ActivityType, ActivityCount)
    | summarize AccountActivities = make_bag(ActivityPack) by AccountObjectId
```

このクエリを使用して、侵害された疑いのあるアカウントのすべてのアラートを確認します。

```kusto
let start_date = now(-8h); // change time range
let end_date = now();
let ip_address = ""; // enter here the IP address
let compromise_users = 
    materialize ( AADSignInEventsBeta
                    | where Timestamp between (start_date .. end_date)
                    | where IPAddress == ip_address
                    | where ErrorCode == 0
                    | distinct AccountObjectId);
let ip_alert_ids = materialize ( AlertEvidence
    | where Timestamp between (start_date .. end_date)
    | where AccountObjectId in (compromise_users)
    | project AlertId, AccountObjectId);
AlertInfo
| where Timestamp between (start_date .. end_date)
| where AlertId in (ip_alert_ids)
| join kind=innerunique ip_alert_ids on AlertId
| project Timestamp, AccountObjectId, AlertId, Title, Category, Severity, ServiceSource, DetectionSource, AttackTechniques
| sort by AccountObjectId, Timestamp
```

### おすすめのアクション

真陽性のパスワード スプレー攻撃を確認したら、次のアクションを実行して脅威を修復し、組織を保護します。

1. [攻撃者の IP アドレスをブロックします。](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/block-legacy-authentication)
2. ユーザー アカウントの資格情報をリセットします。
3. 侵害されたアカウントのアクセス トークンを取り消します。
4. [レガシ認証をブロックします。](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/howto-conditional-access-policy-block-legacy)
5. 可能であれば[、ユーザーに MFA を要求](https://learn.microsoft.com/ja-jp/microsoft-365/admin/security-and-compliance/multi-factor-authentication-microsoft-365)して[、Azure MFA を有効](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/tutorial-enable-azure-mfa)にし、パスワード スプレー攻撃によるアカウント侵害を攻撃者にとって困難にします。
6. 必要に応じて、侵害されたユーザー アカウントのサインインをブロックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/alert-grading-playbook-email-forwarding"} -->
## 疑わしいメール転送アクティビティのアラート分類 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alert-grading-playbook-email-forwarding
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 疑わしいメール転送アクティビティアラートを調査し、それらが真陽性か誤検知かを判断し、推奨される修復手順を実行します。

脅威アクターは、ユーザーの受信トレイでのメールの読み取り、外部受信者へのメールの転送、フィッシングメールの送信など、いくつかの悪意のある目的で侵害されたユーザー アカウントを使用できます。 対象ユーザーは、メールが転送されていることを認識できない可能性があります。 検出されないメール転送は、ユーザー アカウントが侵害されたときに攻撃者が使用する一般的な戦術です。

メールは、転送ルールを使用して手動または自動で転送できます。 自動転送は、受信トレイ ルール、Exchange トランスポート ルール (ETR)、SMTP 転送など、複数の方法で実装できます。 手動転送ではユーザーからの直接の操作が必要ですが、自動転送されたすべてのメールを認識していない可能性があります。 Microsoft 365 では、ユーザーが悪意のある可能性のあるメール アドレスに電子メールを自動転送すると、アラートが発生します。

不審なメール転送アクティビティ プレイブックは、疑わしいメール転送アクティビティアラートを調査し、真陽性 (TP) または誤検知 (FP) としてすばやく評価するのに役立ちます。 その後、TP アラートに対して推奨されるアクションを実行して、攻撃を修復できます。

Microsoft Defender for Office 365とMicrosoft Defender for Cloud Appsのアラート分類の概要については、「[アラート分類の概要](https://learn.microsoft.com/ja-jp/defender-xdr/alert-classification-playbooks)」を参照してください。

このプレイブックを使用した結果は次のとおりです。

- 自動転送された電子メールに関連付けられているアラートは、悪意のある (真陽性、TP) アクティビティ、または無害 (偽陽性、FP) アクティビティとして識別します。

    悪意のある場合は、影響を受けるメールボックス [の外部メール転送を制御するように送信スパム ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding) しています。
- 悪意のあるメール アドレスにメールが転送された場合は、必要なアクションを実行します。

### 電子メール転送ルールの概要

Email転送ルールを使用すると、ユーザーのメールボックスに送信されたメール メッセージを、organization内または外部の別のユーザーのメールボックスに転送するルールを作成できます。 一部のメール ユーザー (特に複数のメールボックスを持つユーザー) は、勤務先のメールをプライベート メール アカウントに移動するように転送ルールを構成します。 Email転送は便利な機能ですが、情報が漏洩する可能性があるため、セキュリティ リスクを引き起こす可能性もあります。 攻撃者はこの情報を利用して、貴組織またはそのパートナーを攻撃する可能性があります。

#### 攻撃者が疑わしいメール転送アクティビティを使用する方法

攻撃者は、侵害されたユーザー メールボックス内の受信メールを非表示にして、悪意のあるアクティビティをユーザーから隠すように電子メール ルールを設定する可能性があります。 また、侵害されたユーザー メールボックスにルールを設定してメールを削除したり、メールを RSS フォルダーなどの別のあまり目立たないフォルダーに移動したり、メールを外部アカウントに転送したりすることもできます。

ルールによっては、すべてのメールを別のフォルダーに移動して "読み取り" としてマークする場合もあれば、メール メッセージまたは件名に特定のキーワードを含むメールのみを移動するルールもあります。 たとえば、受信トレイ ルールは、"請求書"、"フィッシング"、"返信しない"、"疑わしいメール"、または "スパム" などのキーワードを検索し、それらを外部のメール アカウントに移動するように設定される場合があります。 攻撃者は、侵害されたユーザー メールボックスを使用して、スパム、フィッシングメール、またはマルウェアを配布する可能性もあります。

Office 365のMicrosoft Defenderは、疑わしいメール転送ルールを検出してアラートを生成できるため、ソースで非表示のルールを見つけて削除できます。

詳細については、次のブログ投稿を参照してください。

- [ビジネス メールの妥協なし、パート 1](https://techcommunity.microsoft.com/t5/microsoft-defender-for-office/business-email-uncompromised-part-one/ba-p/2159900)
- [ビジネス メール侵害の背景: クロスドメイン脅威データを使用して大規模な BEC キャンペーンを中断する](https://www.microsoft.com/security/blog/2021/06/14/behind-the-scenes-of-business-email-compromise-using-cross-domain-threat-data-to-disrupt-a-large-bec-infrastructure/)

### 疑わしいメール転送アクティビティのアラートの詳細

疑わしいメール転送活動のアラートを確認するには:

1. **アラート**ページを開くと**アクティビティリスト**のセクションが表示されます。 次に例を示します。

    [Image: アラートに関連するアクティビティの一覧]
2. [ **アクティビティ]** を選択すると、選択したアラート アクティビティの詳細がサイドバーに表示されます。 次に例を示します。

[Image: アクティビティの詳細]

### 調査ワークフロー

このアラートの調査中に、次の情報を確認する必要があります。

- ユーザー アカウントとそのメールボックスが侵害されていますか?
- アクティビティは悪意がありますか?

#### ユーザー アカウントとそのメールボックスが侵害されていますか?

転送ユーザーの過去の行動や最近の活動を確認することで、そのアカウントが侵害されたとみなされるべきかどうか判断できるはずです。 発生したアラートの詳細は、Microsoft Defender ポータルのユーザーのページから確認できます。

また、影響を受けるメールボックスについて、次の他のアクティビティを分析することもできます。

- 脅威エクスプローラーを使用してメール関連の脅威を理解する

    - 送信者が最近送信したメールのうち、フィッシング、スパム、またはマルウェアとして検出されたメールの数を確認します。
    - 送信された電子メールに機密情報が含まれている数を確認します。
- Microsoft Azure portalでの危険なサインイン動作を評価します。
- ユーザーのデバイスで悪意のあるアクティビティがないか確認します。

#### アクティビティは悪意がありますか?

電子メール転送アクティビティを調査します。 たとえば、フラグ付き転送メッセージの種類、受信者、メッセージの転送方法を確認します。

詳細については、次の記事を参照してください。

- [EAC の自動転送メッセージ レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report)
- [EAC における新規ユーザーによるメール転送に関する分析情報](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-insights/mfi-new-users-forwarding-email-insight)
- [侵害された電子メール アカウントへの対応](https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account)
- [Outlook の誤検出と検出漏れを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages)

不審なメール転送アクティビティを特定するワークフローを次に示します。

[Image: 電子メール転送のアラート調査ワークフロー]

Microsoft Defender ポータルの機能の可用性に基づいて、Threat エクスプローラーまたは高度なハンティング クエリを使用して、電子メール転送アラートを調査できます。 電子メール転送調査ワークフロー全体に従うか、シナリオに適用される手順のみに従うかを選択できます。

### 脅威エクスプローラーを使用して疑わしいメール転送を調査する

脅威エクスプローラーでは、電子メール関連の脅威に関する対話型の調査エクスペリエンスが提供され、フラグが設定された電子メール転送アクティビティが疑わしいかどうかを判断できます。 アラート情報から次のインジケーターを使用できます。

- 疑わしい受信者リスト(SRL)/受信者リスト(RL):このアラートには転送活動に関与する受信者を特定するSRLまたはRLが含まれます。 これらのリストを使って、以下の詳細を見つけてください:

    [Image: 受信者の一覧の例]

    - 他に誰がこれらの受信者にメールを転送したのですか?
    - これらの受信者に転送されたメールの数はいくつですか?
    - これらの受信者にメールが転送される頻度はどのくらいですか?
- MTI: メッセージ トレース ID/ネットワーク メッセージ ID を使用して、次の詳細を見つけます。

    [Image: ネットワーク メッセージ ID の例]

    - このメールに関するその他の詳細は何ですか? たとえば、subject、return path、timestamp などです。
    - このメールの配信元は何ですか? 同様のメールはありますか?
    - このメールには URL が含まれていますか? URL は機密データを指していますか?
    - 電子メールには添付ファイルが含まれていますか? 添付ファイルに機密情報が含まれていますか?
    - 電子メールに対して実行されたアクションは何でしたか? 削除されたか、読み取りとしてマークされたか、別のフォルダーに移動されたか。
    - このメールに脅威は関連付けられていますか? このメールはキャンペーンの一部ですか?

これらの質問に対する回答に基づいて、電子メールが悪意があるか問題ないかを判断できる必要があります。

### 高度なハンティング クエリ

[高度なハンティングの概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)クエリを使用してアラートに関連する情報を収集し、アクティビティが疑わしいかどうかを判断するには、次の表にアクセスできることを確認します。

- EmailEvents - 電子メール フローに関連する情報が含まれています。
- EmailUrlInfo - メール内の URL に関連する情報が含まれます。
- CloudAppEvents - ユーザー アクティビティの監査ログが含まれています。
- IdentityLogonEvents - すべてのユーザーのサインイン情報が含まれます。

注:

特定のパラメーターは、organizationまたはネットワークに固有です。 各クエリの指示に従って、これらの特定のパラメーターを入力します。

このクエリを使用して、疑わしい受信者 (SRL/RL) に電子メールを転送した他の送信者を特定します。これは、転送パターンが分離されているか、広範囲に及んでいるかを判断するのに役立ちます。

```kusto
let srl=pack_array("{SRL}"); //Put values from SRL here.
EmailEvents
| where RecipientEmailAddress in (srl)
| distinct SenderDisplayName, SenderFromAddress, SenderObjectId
```

このクエリを実行して、これらの受信者に転送されたメールの数を確認します。

```kusto
let srl=pack_array("{SRL}"); //Put values from SRL here.
EmailEvents
| where RecipientEmailAddress in (srl)
| summarize Count=dcount(NetworkMessageId) by RecipientEmailAddress
```

このクエリを実行して、電子メールがこれらの受信者に転送される頻度を確認します。

```kusto
let srl=pack_array("{SRL}"); //Put values from SRL here.
EmailEvents
| where RecipientEmailAddress in (srl)
| summarize Count=dcount(NetworkMessageId) by RecipientEmailAddress, bin(Timestamp, 1d)
```

このクエリを実行して、電子メールに URL が含まれているかどうかを確認します。

```kusto
let mti='{MTI}'; //Replace {MTI} with MTI from alert
EmailUrlInfo
| where NetworkMessageId == mti
```

このクエリを実行して、電子メールに添付ファイルが含まれているかどうかを確認します。

```kusto
let mti='{MTI}'; //Replace {MTI} with MTI from alert
EmailAttachmentInfo
| where NetworkMessageId == mti
```

このクエリを使用して、転送ユーザーが疑わしい受信トレイまたはトランスポート ルールを作成したかどうかを調査します。これにより、ルールベースの電子メール流出アクティビティを確認できます。

```kusto
let sender = "{SENDER}"; //Replace {SENDER} with display name of Forwarder
let action_types = pack_array(
    "New-InboxRule",
    "UpdateInboxRules",
    "Set-InboxRule",
    "Set-Mailbox",
    "New-TransportRule",
    "Set-TransportRule");
CloudAppEvents
| where AccountDisplayName == sender
| where ActionType in (action_types)
```

このクエリを使用して、不明な IP アドレス、新しいアプリケーション、一般的でない国/地域、複数の LogonFailed イベントなど、転送ユーザーによる通常とは異なるサインイン アクティビティを検索します。 異常なサインインは、転送ルールが作成される前にアカウントが侵害されたことを示している可能性があります。

```kusto
let sender = "{SENDER}"; //Replace {SENDER} with email of the Forwarder
IdentityLogonEvents
| where AccountUpn == sender
```

#### 転送ルールの調査

また、ルールの種類 (アラートのFT値) に基づいて、Exchange 管理センターを使用して疑わしい転送ルールを見つけることもできます。

- ETR

    Exchange トランスポート ルールは、[ **ルール** ] セクションに一覧表示されます。 すべてのルールが想定どおりにであることを確認します。
- SMTP

    送信者のメールボックス **&gt; メール フロー設定の管理 &gt; メール転送 &gt; 編集** を選択すると、メールボックスの転送ルールを確認できます。
- InboxRule

    受信トレイ ルールは、電子メール クライアントで構成されます。 [Get-InboxRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-inboxrule) PowerShell コマンドレットを使用して、ユーザーによって作成された受信トレイ ルールを一覧表示できます。

#### IP アドレスと新しい転送規則を調査する

疑わしいメール転送調査で収集された証拠とともに、新たな転送ルールが作られているかどうかを判断できます。 ルールに関連付けられている IP アドレスを調査します。 異常な IP アドレスではなく、ユーザーが実行する通常のアクティビティと一致していることを確認します。

### 推奨処理

関連するメール転送活動がこのアラートをTrue Positiveと判断したら、そのアラートを分類し、以下の対策を講じてください。

1. 受信トレイ転送ルールを無効にして削除します。
2. InboxRule 転送の種類として、ユーザーのアカウント資格情報をリセットします。
3. SMTP または ETR 転送の種類については、アラートを作成したユーザー アカウントのアクティビティを調査します。

    - その他の疑わしい管理アクティビティを調査します。
    - ユーザー アカウントの資格情報をリセットします。
4. 影響を受けたアカウント、IP アドレス、疑わしい送信者から発生したその他のアクティビティを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/alert-grading-playbook-inbox-forwarding-rules"} -->
## 受信トレイの不審な転送ルールに対するアラートの分類 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alert-grading-playbook-inbox-forwarding-rules
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 疑わしい受信トレイ転送ルールアラートを調査し、真陽性または誤検知として分類し、推奨される修復手順に従ってネットワークを保護します。

脅威アクターは、ユーザーの受信トレイ内のメールの読み取り、外部アカウントへのメール転送の受信トレイ ルールの作成、フィッシング メールの送信など、いくつかの悪意のある目的で侵害されたユーザー アカウントを使用できます。 悪意のある受信トレイ ルールは、ビジネス メール侵害 (BEC) やフィッシング キャンペーン中に広く一般的であり、一貫して監視することが重要です。 このプレイブックは、疑わしい受信トレイ転送ルールのアラートを調査し、真陽性 (TP) または誤検知 (FP) としてすばやく評価するのに役立ちます。 その後、TP アラートに対して推奨されるアクションを実行して、攻撃を修復できます。

Microsoft Defender for Office 365とMicrosoft Defender for Cloud Appsのアラート分類の概要については、[アラート分類プレイブックの概要](https://learn.microsoft.com/ja-jp/defender-xdr/alert-classification-playbooks)を参照してください。

このプレイブックを使用した結果は次のとおりです。

- 受信トレイ転送ルールに関連付けられているアラートが悪意のある (TP) または問題のない (FP) アクティビティとして識別されました。

    悪意のあるものであった場合、悪意のある受信トレイの転送ルールを削除します。
- 悪意のあるメール アドレスにメールが転送されている場合は、必要なアクションを実行しました。

### 受信トレイ転送ルールの概要

定義済みの条件に基づいて電子メール メッセージを自動的に管理するように受信トレイ ルールを構成します。 たとえば、受信トレイ ルールを作成して、マネージャーから別のフォルダーにすべてのメッセージを移動したり、受信したメッセージを別のメール アドレスに転送したりできます。

#### 攻撃者が不審な受信トレイ転送ルールを悪用する手口

ユーザーのメールボックスにアクセスした後、攻撃者は多くの場合、機密性の高いデータを外部の電子メール アドレスに流出させ、悪意のある目的で使用できるようにする受信トレイ ルールを作成します。

悪意のある受信トレイルールは、情報持ち出しのプロセスを自動化します。 特定のルールを使用すると、ルールの条件に一致するターゲット ユーザーの受信トレイ内のすべてのメールが攻撃者のメールボックスに転送されます。 たとえば、攻撃者は、財務に関連する機密データを収集したい場合があります。 件名またはメッセージ本文の "finance" や "invoice" などのキーワードを含むすべてのメールをメールボックスに転送する受信トレイ ルールを作成します。

不審な受信トレイ転送ルールは、受信トレイ ルールのメンテナンスはユーザーが行う一般的なタスクであるため、検出が困難な場合があります。 そのため、アラートを監視することが重要です。

### 不審な受信トレイ転送ルールの調査ワークフロー

疑わしいメール転送ルールを特定するワークフローを次に示します。

[Image: 受信トレイ転送ルールのアラート調査ワークフロー]

### 調査手順

疑わしい受信トレイ転送ルールアラートを調査し、インシデントに対応し、組織をさらに攻撃から保護するには、次の手順を使用します。

#### 生成されたアラートを確認する

次に、アラート キューにある受信トレイ転送ルールのアラートの例を示します。

[Image: アラート キュー内の通知の例]

悪意のある受信トレイ転送ルールによってトリガーされたアラートの詳細の例を次に示します。

[Image: 悪意のある受信トレイ転送ルールによってトリガーされたアラートの詳細]

#### ルール パラメーターを調査する

ルールパラメータ調査の目的は、以下の基準に基づいてルールが疑わしいかどうかを判断することです。

転送ルールの受信者:

- 宛先のメール アドレスが、同じユーザーが所有する追加のメールボックスではないことを検証します (ユーザーが個人用メールボックス間で電子メールを自己転送する場合を回避します)。
- 送信先のメール アドレスが、会社に属する内部アドレスまたはサブドメインではないことを確認します。

フィルター：

- 受信トレイ ルールに、電子メールの件名または本文内の特定のキーワードを検索するフィルターが含まれている場合は、指定されたキーワード (財務、資格情報、ネットワークなど) が悪意のあるアクティビティに関連しているかどうかをチェックします。 これらのフィルターは、次の属性 (イベント RawEventData 列に表示されます): "BodyContainsWords"、"SubjectContainsWords"、または "SubjectOrBodyContainsWords" の下にあります。
- 攻撃者がメールにフィルターを設定しないことを選択し、代わりに受信トレイ ルールによってすべてのメールボックスアイテムが攻撃者のメールボックスに転送される場合、この動作も疑わしいです。

#### IP アドレスを調査する

受信トレイルール作成イベントを実行したIPアドレスに関連する属性を確認しましょう:

1. テナント内の同じ IP から発生した他の疑わしいクラウド アクティビティを検索します。 たとえば、疑わしいアクティビティは、ログイン試行が複数回失敗する可能性があります。
2. ISP は、このユーザーにとって一般的で妥当ですか?
3. このユーザーにとって場所は一般的で妥当ですか?

#### ルールを作成する前に、ユーザーの受信トレイで疑わしいアクティビティを調査する

ルールを作成する前にすべてのユーザー アクティビティを確認し、侵害の兆候をチェックし、疑わしいと思われるユーザー アクションを調査できます。 たとえば、複数のサインインに失敗しました。

- サインイン履歴:

    ルール作成イベントの前のサインイン アクティビティが疑わしい (共通の場所、ISP、ユーザー エージェントなど) ではないことを検証します。
- その他のアラートまたはインシデント

    - ルールの作成前に、ユーザーに対して他のアラートがトリガーされました。 その場合は、ユーザーが侵害されたことを示している可能性があります。
    - アラートが他のアラートと関連付けてインシデントを示す場合、インシデントには他の真陽性のアラートが含まれていますか?

### 高度なハンティング クエリ

[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) はクエリベースの脅威ハンティング ツールで、ネットワーク内のイベントを検査し、脅威インジケーターを見つけることができます。

このクエリを実行して、特定の時間枠内のすべての新しい受信トレイ ルール イベントを検索します。

```kusto
let start_date = now(-10h);
let end_date = now();
let user_id = ""; // enter here the user id
CloudAppEvents
| where Timestamp between (start_date .. end_date)
| where AccountObjectId == user_id
| where Application == @"Microsoft Exchange Online"
| where ActionType in ("Set-Mailbox", "New-InboxRule", "Set-InboxRule") //set new inbox rule related operations
| project Timestamp, ActionType, CountryCode, City, ISP, IPAddress, RuleConfig = RawEventData.Parameters, RawEventData
```

*RuleConfig* には、ルール構成が含まれます。

受信トレイルールのイベントを確認した後、ルールを作成した ISP が影響を受けるユーザーに対して一般的であるかどうかを確認します。 このクエリを実行して、ISP をユーザーの 30 日間の履歴と比較します。

```kusto
let alert_date = now(); //enter alert date
let timeback = 30d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by ISP
```

このクエリを実行して、ユーザーの履歴を調べることで、国/地域がユーザーに共通しているかどうかをチェックします。

```kusto
let alert_date = now(); //enter alert date
let timeback = 30d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by CountryCode
```

このクエリを実行して、ユーザーの履歴を調べることで、ユーザー エージェントがユーザーに共通しているかどうかをチェックします。

```kusto
let alert_date = now(); //enter alert date
let timeback = 30d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by UserAgent
```

このクエリを実行して、他のユーザーが同じ宛先に転送ルールを作成した場合にチェックします (他のユーザーも侵害されている可能性があります)。

```kusto
let start_date = now(-10h);
let end_date = now();
let dest_email = ""; // enter here destination email as seen in the alert
CloudAppEvents
| where Timestamp between (start_date .. end_date)
| where ActionType in ("Set-Mailbox", "New-InboxRule", "Set-InboxRule") //set new inbox rule related operations
| project Timestamp, ActionType, CountryCode, City, ISP, IPAddress, RuleConfig = RawEventData.Parameters, RawEventData
| where RuleConfig has dest_email
```

### 推奨処理

受信箱転送ルールが悪意あるものであることを確認した場合は、アカウント侵害を是正するために以下の措置を取ってください。

1. 悪意のある受信トレイルールを無効にしてください。
2. ユーザーのアカウント資格情報をリセットします。 また、ユーザー アカウントがMicrosoft Defender for Cloud Appsで侵害されているかどうかを確認することもできます。これにより、Microsoft Entra ID 保護 からセキュリティシグナルが取得されます。
3. 影響を受けたユーザーによって実行された他の悪意のあるアクティビティを検索します。
4. 同じ IP または同じ ISP (ISP が珍しい場合) から発信されたテナント内の他の疑わしいアクティビティを確認して、他の侵害されたユーザーを見つけます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/alert-grading-playbook-inbox-manipulation-rules"} -->
## 疑わしい受信トレイ操作ルールに対するアラートの分類 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alert-grading-playbook-inbox-manipulation-rules
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 疑わしい受信トレイ操作ルールのアラートを調査し、それが真検知か偽陽性かを判断し、侵害されたアカウントに対して推奨される対策を遵守してください。

脅威アクターは、ユーザーの受信トレイでメールを読み取る、外部アカウントにメールを転送する受信トレイ ルールの作成、トレースの削除、フィッシング メールの送信など、多くの悪意のある目的で侵害されたユーザー アカウントを使用できます。 悪意のある受信トレイ ルールは、ビジネス メール侵害 (BEC) やフィッシング キャンペーン中に一般的であり、一貫して監視することが重要です。

このプレイブックは、攻撃者によって構成された不審な受信トレイ操作ルールに関連するインシデントを調査し、攻撃を修復し、ネットワークを保護するための推奨アクションを実行するのに役立ちます。 このプレイブックは、セキュリティ オペレーション センター (SOC) アナリストや、アラートを確認、調査、評価する IT 管理者を含むセキュリティ チーム向けです。 アラートを真陽性(TP)か偽陽性(FP)に迅速に評価し、TPアラートに対して攻撃を是正するための推奨行動を取ることができます。

このプレイブックを使用した結果は次のとおりです。

- 受信トレイ操作ルールに関連付けられているアラートは、悪意のある (TP) アクティビティまたは問題のない (FP) アクティビティとして識別します。

    悪意のある場合は、悪意のある受信トレイ操作ルールを削除します。
- 悪意のあるメール アドレスにメールが転送された場合は、必要なアクションを実行します。

### 受信トレイ処理ルールの概要

受信トレイ ルールは、定義済みの条件に基づいて電子メール メッセージを自動的に管理するように設定されます。 たとえば、受信トレイ ルールを作成して、マネージャーから別のフォルダーにすべてのメッセージを移動したり、受信したメッセージを別のメール アドレスに転送したりできます。

#### 攻撃者が悪意のある受信トレイ操作ルールを悪用する方法

攻撃者は、侵害されたユーザー メールボックス内の受信メールを非表示にして、悪意のあるアクティビティをユーザーから隠すように電子メール ルールを設定する可能性があります。 また、侵害されたユーザー メールボックスにルールを設定して、メールを削除したり、メールを別の目立たないフォルダー (RSS など) に移動したり、メールを外部アカウントに転送したりすることもできます。 ルールによっては、すべてのメールを別のフォルダーに移動して "読み取り" としてマークする場合もあれば、メール メッセージまたは件名に特定のキーワードを含むメールのみを移動するルールもあります。

たとえば、受信トレイ ルールは、"請求書"、"フィッシング"、"返信しない"、"疑わしいメール"、または "スパム" などのキーワードを検索し、それらを外部のメール アカウントに移動するように設定される場合があります。 攻撃者は、侵害されたユーザー メールボックスを使用して、スパム、フィッシングメール、またはマルウェアを配布する可能性もあります。

### 疑わしい受信トレイ操作ルールの調査ワークフロー

以下は、受信トレイの操作に関する不審なルール活動を特定するためのワークフローです。

[Image: 受信トレイ操作ルールのアラート調査ワークフロー]

### 調査手順

次の調査手順では、インシデントに対応するための詳細なステップ バイ ステップガイダンスを提供し、組織をさらなる攻撃から保護するための推奨される手順を実行します。

#### 1. アラートを確認する

以下に、アラート キューに表示される受信トレイ操作ルールのアラートの例を示します。

[Image: 受信トレイ操作ルールの例]

悪意のある受信トレイ操作ルールによってトリガーされたアラートの詳細の例を次に示します。

[Image: 悪意のある受信トレイ操作ルールによってトリガーされたアラートの詳細]

#### 2. 受信トレイ操作ルールのパラメーターを調査する

次のルール パラメーターまたは条件に従って、ルールが疑わしいと見なされるかどうかを判断します。

- キーワード

    攻撃者は、特定の単語を含むメールにのみ操作ルールを適用する可能性があります。 これらのキーワードは、"BodyContainsWords"、"SubjectContainsWords"、"SubjectOrBodyContainsWords" などの特定の属性で見つけることができます。

    キーワードによるフィルター処理がある場合は、キーワードが疑わしいと思われるかどうかをチェックします (一般的なシナリオは、"フィッシング"、"スパム"、"返信しない" など、攻撃者のアクティビティに関連するメールをフィルター処理することです)。

    もしフィルターが全くなければ、フィルターなしのルールも怪しまれるかもしれません。
- 保存先フォルダー

    セキュリティ検出を回避するために、攻撃者は電子メールをあまり目立たないフォルダーに移動し、電子メールを読み取りとしてマークする可能性があります (たとえば、"RSS" フォルダー)。 攻撃者が "MoveToFolder" アクションと "MarkAsRead" アクションを適用した場合、ターゲット フォルダーがルール内のキーワードと何らかの形で関連しているかどうかをチェックして、疑わしいと思われるかどうかを判断します。
- すべて削除する

    一部の攻撃者は、すべての受信メールを削除してアクティビティを非表示にします。 ほとんどの場合、キーワードでフィルター処理せずに "すべての受信メールを削除する" というルールは、悪意のあるアクティビティを示す指標です。

関連するイベント ログの "すべての受信メールを削除する" ルール構成の例を次に示します (RawEventData.Parameters に表示)。

[Image: すべての受信メールを削除する規則の構成の例]

#### 3. IP アドレスを調査する

ルール作成の関連イベントを実行した IP アドレスの属性を確認します。

- テナント内の同じ IP から発生した他の疑わしいクラウド アクティビティを検索します。 たとえば、疑わしいアクティビティは、ログイン試行が複数回失敗する可能性があります。
- インターネット サービス プロバイダー (ISP) は、このユーザーにとって一般的で妥当ですか?
- このユーザーにとって場所は一般的で妥当ですか?

#### 4. ルールを作成する前に、ユーザーによる疑わしいアクティビティを調査する

疑わしい受信トレイルールが作成される前のユーザー活動をすべて確認し、侵害の兆候をチェックし、疑わしいユーザーの行動を調査することができます。

たとえば、失敗した複数のログインについて、次の内容を確認します。

- ログイン アクティビティ

    ルール作成前のログイン アクティビティが疑わしいではないことを検証します。 (共通の場所/ISP/ユーザーエージェント)。
- アラート

    ルールを作成する前に、ユーザーがアラートを受信したかどうかを確認します。 これは、ユーザー アカウントが侵害される可能性があることを示している可能性があります。 たとえば、不可能な旅行アラート、頻度の低い国/地域、複数の失敗したログインなど)。
- インシデント

    調査対象のアラートが、インシデントを示す他のアラートと関連しているかどうかを確認してください。 その場合は、インシデントに他の真陽性アラートが含まれているかどうかをチェックします。

### 高度なハンティング クエリ

[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) は、ネットワーク内のイベントを検査して脅威インジケーターを見つけ出すクエリ ベースの脅威ハンティング ツールです。

特定の時間枠内に特定のユーザーのすべての新しい受信トレイ ルール イベントを検索するには、次のクエリを使用します。 クエリを実行する前に、 `user_id` 変数を影響を受けるユーザーのアカウント ID に置き換えます。

```kusto
let start_date = now(-10h);
let end_date = now();
let user_id = ""; // enter here the user id
CloudAppEvents
| where Timestamp between (start_date .. end_date)
| where AccountObjectId == user_id
| where Application == @"Microsoft Exchange Online"
| where ActionType in ("Set-Mailbox", "New-InboxRule", "Set-InboxRule", "UpdateInboxRules") //set new inbox rule related operations
| project Timestamp, ActionType, CountryCode, City, ISP, IPAddress, RuleConfig = RawEventData.Parameters, RawEventData
```

*[RuleConfig]* 列には、新しい受信トレイルールの構成が表示されます。

次のクエリを使用して、アラートに関連付けられている ISP がユーザーに共通しているかどうかを判断します。 このクエリでは、アラートまでの過去 60 日間のユーザーのアクティビティを調べて、一般的な ISP 使用率のベースラインを確立します。 未知の ISP が未承認のアクセスを示している可能性があります。

```kusto
let alert_date = now(); //enter alert date
let timeback = 60d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by ISP
```

次のクエリを使用して、アラート アクティビティに関連付けられている国/地域がユーザーに共通しているかどうかを確認します。 クエリでは、過去 60 日間のユーザーのサインイン履歴が確認され、ベースラインが確立されます。 未知の国/地域からのアクティビティは、アカウントが承認されていない当事者によってアクセスされたことを示している可能性があります。

```kusto
let alert_date = now(); //enter alert date
let timeback = 60d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by CountryCode
```

次のクエリを使用して、アラート アクティビティに関連付けられているユーザー エージェント文字列がユーザーに共通しているかどうかを確認します。 このクエリでは、過去 60 日間のユーザーのアクティビティが確認され、ベースラインが確立されます。 通常とは異なる、または予期しないユーザー エージェントは、別のブラウザーまたはオートメーション ツールを使用して、攻撃者がアカウントにアクセスしたことを示している可能性があります。

```kusto
let alert_date = now(); //enter alert date
let timeback = 60d;
let userid = ""; //enter here user id
CloudAppEvents
| where Timestamp between ((alert_date-timeback)..(alert_date-1h))
| where AccountObjectId == userid
| make-series ActivityCount = count() default = 0 on Timestamp  from (alert_date-timeback) to (alert_date-1h) step 12h by UserAgent
```

### 推奨処理

真陽性のアラートを確認したら、次のアクションを実行して攻撃を修復します。

1. 悪意のある受信トレイルールを無効にしてください。
2. ユーザー アカウントの資格情報をリセットします。 また、ユーザー アカウントがMicrosoft Defender for Cloud Appsで侵害されているかどうかを確認することもできます。これにより、Microsoft Entra ID 保護 からセキュリティシグナルが取得されます。
3. 影響を受けたユーザー アカウントによって実行された他の悪意のあるアクティビティを検索します。
4. 同じ IP または同じ ISP (ISP が一般的でない場合) から発信されたテナント内の他の疑わしいアクティビティを確認して、他の侵害されたユーザー アカウントを見つけます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/alert-policies"} -->
## Microsoft Defender ポータルのアラート ポリシー - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies
- Service: defender-xdr
- Article date: 2026-08-03
- Summary: Microsoft Defender ポータルでアラート ポリシーを作成し、潜在的な脅威を監視します。

Microsoft Defender ポータルのアラート ポリシーとアラート ダッシュボードを使用して、アラート ポリシーを作成し、ユーザーがアラート ポリシーの条件に一致するアクティビティを実行したときに生成されるアラートを表示できます。 アクティビティの監視に役立つ既定のアラート ポリシーがいくつかあります。たとえば、Exchange Onlineでの管理者特権の割り当て、マルウェア攻撃、フィッシング キャンペーン、通常とは異なるレベルのファイルの削除や外部共有などです。

ヒント

使用可能なアラート ポリシーの一覧と説明については、この記事の「既定のアラート ポリシー」セクションを参照してください。

アラート ポリシーを使用すると、ポリシーによってトリガーされるアラートを分類し、組織内のすべてのユーザーにポリシーを適用し、アラートがトリガーされるタイミングのしきい値レベルを設定し、アラートがトリガーされたときにメール通知を受信するかどうかを決定できます。 アラートの表示とフィルター処理、 **アラート** の管理に役立つアラートの状態を設定し、基になるインシデントに対処または解決した後にアラートを無視できる [アラート] ページもあります。

注:

アラート ポリシーは、次の組織で使用できます。

- Microsoft 365 Enterprise
- Office 365 Enterprise
- Office 365米国政府 E1/F1/G1、E3/F3/G3、E5/G5

高度な機能は、次の組織でのみ使用できます。

- Microsoft 365 E5/G5
- Microsoft 365 E1/F1/G1 または Microsoft 365 E3/F3/G3 に加えて、次のいずれかのアドオン サブスクリプション。
    - Microsoft Defender for Office 365 プラン 2
    - Microsoft Defender スイート
    - Microsoft 365 E5 コンプライアンス
    - E5 電子情報開示および監査アドオン

この記事では、Microsoft 365 E5/G5 またはアドオン サブスクリプションを必要とする高度な機能について説明します。

アラート ポリシーは、米国政府機関 (GCC、GCC High、DoD Office 365) で利用できます。

### アラート ポリシーの動作

アラート ポリシーのしくみと、ユーザーまたは管理者のアクティビティがアラート ポリシーの条件と一致したときにトリガーされるアラートの概要を次に示します。

[Image: アラート ポリシーの動作の概要。]

1. organizationの管理者は、コンプライアンス ポータルまたはMicrosoft Defender ポータルの [アラート ポリシー] ページを使用して**、アラート ポリシー**を作成、構成、およびオンにします。 また、Security & Compliance PowerShell の [New-ProtectionAlert](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-protectionalert) コマンドレットを使用して、アラート ポリシーを作成することもできます。

    アラート ポリシーを作成するには、コンプライアンス ポータルまたは Defender ポータルでアラートの管理ロールまたは組織構成ロールを割り当てる必要があります。

    注:

    アラート ポリシーを作成または更新してから、ポリシーによってアラートがトリガーされるまでには、最大 24 時間かかります。 これは、ポリシーをアラート 検出エンジンに同期する必要があるためです。
2. ユーザーが、アラート ポリシーの条件に一致するアクティビティを実行します。 マルウェア攻撃の場合は、ウイルスに感染したメール メッセージが組織内のユーザーに送信されるとアラートが発生します。
3. Microsoft 365 は、Microsoft Defender ポータルの **[アラート**] ページに表示されるアラートを生成します。 また、アラート ポリシーでメール アラートが有効になっている場合、Microsoft は受信者のリストにアラートを送信します。 管理者または他のユーザーが [アラート] ページで確認できるアラートは、ユーザーに割り当てられたロールによって決定されます。 詳細については、「アラートを表示するために必要な RBAC アクセス許可」を参照してください。
4. 管理者は、Microsoft Defender ポータルでアラートを管理します。 アラートの管理は、調査の追跡と管理に役立つアラート状態の割り当てで構成されます。

### アラート ポリシーの設定

アラート ポリシーは、アラートを生成するユーザーまたは管理者アクティビティを定義する一連のルールと条件、アクティビティを実行した場合にアラートをトリガーするユーザーのリスト、およびアラートがトリガーされる前にアクティビティが発生する必要がある回数を定義するしきい値で構成されます。 また、ポリシーを分類し、重大度のレベルを割り当てます。 これらの 2 つの設定は、Microsoft Defender ポータルでポリシーを管理したりアラートを表示したりするときにこれらの設定をフィルター処理できるため、アラート ポリシー (およびポリシー条件が一致したときにトリガーされるアラート) を管理するのに役立ちます。 たとえば、同じカテゴリの条件に一致するアラートを表示したり、同じ重大度レベルのアラートを表示したりできます。

アラート ポリシーを表示して作成するには、[Microsoft Defender ポータルの \[Email &](https://security.microsoft.com)**コラボレーション**] で、[ポリシー & **ルール**&gt;**Alert ポリシー**] を選択します。 または、https://security.microsoft.com/alertpolicies に直接移動することもできます。

[Image: [ポリシーとルール] ページでのアラート ポリシーの強調表示]

注:

Microsoft Defender ポータルでアラート ポリシーを表示するには、View-Only Manage Alerts ロールが割り当てられている必要があります。 アラート ポリシーを作成および編集するには、アラート管理ロールを割り当てられている必要があります。 詳細については、「[Microsoft Defender の統合ロールベース アクセス制御 (RBAC) のアクセス許可を対応付ける](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles)」を参照してください。

アラート ポリシーは、次の設定と条件で構成されます。

- **アラートが追跡しているアクティビティ**。 外部ユーザーとのファイルの共有、アクセス許可の割り当て、匿名リンクの作成など、1 つのアクティビティまたは場合によっては複数の関連するアクティビティを追跡するポリシーを作成します。 ポリシーによって定義されているアクティビティをユーザーが実行すると、アラートしきい値の設定に基づいてアラートがトリガーされます。

    注:

    追跡できるアクティビティは、組織の Office 365 Enterprise または Office 365 US Government の計画によって異なります。 一般に、マルウェア キャンペーンやフィッシング攻撃に関連するアクティビティには、E5/G5 サブスクリプション、E1/F1/G1 または E3/F3/G3 サブスクリプションと [Defender for Office 365 Plan 2](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/mdo-about#defender-for-office-365-plan-2-capabilities) アドオン サブスクリプションが必要です。
- **アクティビティの条件**。 ほとんどのアクティビティでは、アラートをトリガーするために満たす必要のある追加の条件を定義できます。 一般的な条件は、IP アドレス (特定の IP アドレスまたは IP アドレス範囲内のコンピューターでユーザーがアクティビティを実行すると、通知がトリガーされます)、特定のユーザー (1 人または複数) がそのアクティビティを実行した場合に通知をトリガーするかどうか、アクティビティが特定のファイル名または URL に対して実行されたかどうか、などです。 また、組織内のユーザーによってアクティビティが実行されたときにアラートをトリガーする条件を構成することもできます。 使用可能な条件は、選択したアクティビティによって異なります。

アラート ポリシーの条件としてユーザー タグを定義することもできます。 この定義により、影響を受けるユーザーのコンテキストを含めるためにポリシーによってトリガーされるアラートが生成されます。 システム ユーザー タグまたはカスタム ユーザー タグを使用できます。 詳細については、「[Microsoft Defender for Office 365 のユーザー タグ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/user-tags-about)」を参照してください。

- **アラートがトリガーされた場合**。 アラートがトリガーされる前にアクティビティが発生する頻度を定義する設定を構成できます。 これにより、アクティビティがポリシー条件に一致するたびに、特定のしきい値を超えたとき、またはアラートが追跡しているアクティビティの発生が組織にとって異常になったときにアラートを生成するポリシーを設定できます。

    [Image: アクティビティが発生するタイミング、しきい値、または組織の異常なアクティビティに基づいて、アラートのトリガー方法を構成します。]

    異常なアクティビティに基づいて設定を選択した場合、Microsoft は、選択したアクティビティの通常の頻度を定義するベースライン値を確立します。 アラートが生成されないこのベースラインを確立するには、最大 7 日かかります。 基準値が設定された後は、通知ポリシーによって追跡されているアクティビティの頻度が基準値を大幅に超えると、通知がトリガーされます。 監査関連のアクティビティ (ファイルやフォルダーのアクティビティなど) の場合は、1 人のユーザーまたは組織内のすべてのユーザーを基にしてしきい値を設定できます。マルウェア関連のアクティビティの場合は、1 つのマルウェア ファミリ、1 人の受信者、または組織内のすべてのメッセージに基づいて、基準値を設定できます。

    注:

    しきい値または異常なアクティビティに基づいてアラート ポリシーを構成するには、E5/G5 サブスクリプション、または Microsoft Defender for Office 365 P2、Microsoft 365 E5 コンプライアンスを備えた E1/F1/G1 または E3/F3/G3 サブスクリプション、または Microsoft 365 eDiscovery and Audit アドオン サブスクリプションが必要です。 E1/F1/G1 および E3/F3/G3 サブスクリプションを持つ組織は、アクティビティが発生するたびにアラートがトリガーされるアラート ポリシーのみを作成できます。
- **アラート カテゴリ**。 ポリシーによって生成されたアラートの追跡と管理を支援するために、次のいずれかのカテゴリをポリシーに割り当てることができます。

    - データ損失防止
    - 情報ガバナンス
    - メール フロー
    - アクセス許可
    - 脅威の管理
    - その他

    アラート ポリシーの条件に一致するアクティビティが発生すると、生成されたアラートには、この設定で定義されているカテゴリでタグが付けられます。 これにより、カテゴリに基づいてアラートを並べ替えたりフィルター処理したりできるため、Microsoft Defender ポータルの **[アラート**] ページで同じカテゴリ設定のアラートを追跡および管理できます。
- **アラートの重大度**。 アラート カテゴリと同様に、重大度属性 (**低**、**中**、**高**、または**情報**) をアラート ポリシーに割り当てます。 アラート カテゴリと同じく、アラート ポリシーの条件を満たすアクティビティが発生した場合、生成されるアラートには、アラート ポリシーに設定されているものと同じ重大度レベルのタグが付けられます。 これにより、やはり、同じ重大度が設定されているアラートを **[アラート]** ページでまとめて追跡および管理できます。 たとえば、アラートの一覧をフィルター処理し、**高**重大度のアラートだけを表示できます。

    ヒント

    通知ポリシーを設定するときは、ユーザーに配信した後でのマルウェアの検出、機密データの表示、外部ユーザーとのデータの共有、データ損失やセキュリティ脅威が発生する可能性のある他のアクティビティなど、重大な悪影響が発生するおそれのあるアクティビティに高い重大度を割り当てるようにします。 これは、アラートと、根本原因の調査と解決のアクションの優先順位を設定するのに役立ちます。
- **自動調査**。 一部のアラートは、自動調査をトリガーして、修復または軽減を必要とする潜在的な脅威とリスクを特定します。 ほとんどの場合、これらのアラートは悪意のあるメールやアクティビティの検出によってトリガーされますが、場合によっては、セキュリティ ポータルでの管理者の操作によってアラートがトリガーされます。 自動調査の詳細については、「[Microsoft Defender for Office 365 の自動調査と対応 (AIR)](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)」を参照してください。
- **メール通知**。 アラートがトリガーされると、メール通知がユーザーのリストに送信 (または送信されない) 状態に設定できます。 通知の最大数に達すると、その日にアラートに対する通知がそれ以上送信されないように、1 日の通知制限を設定することもできます。 管理者はメール通知に加えて、ポリシーによってトリガーされた通知を **[アラート]** ページで確認できます。 メール通知は、特定のカテゴリまたは高重大度設定のアラート ポリシーに対して有効にするようにしてください。

    注:

    一部のアラート ポリシーでは、集計されたアラートが生成されます。 このような場合、ポリシーの集計ウィンドウ内でイベントが発生すると、複数のユーザーまたはエンティティからのアクティビティが 1 つのアラートに含まれることがあります。 集計の動作は、アラートの種類とワークロードによって異なります。また、特定のシステム アラートに対して構成できない場合があります。 ライセンスは、使用可能なアラート ポリシーと構成オプションに影響しますが、必ずしも集計動作を変更するとは限りません。

### 既定のアラート ポリシー

Microsoft は、Exchange 管理者権限の乱用、マルウェア アクティビティ、潜在的な外部および内部の脅威、および情報ガバナンスのリスクを特定するのに役立つ組み込みのアラート ポリシーを提供しています。 [**通知ポリシー**] ページでは、これらの組み込みポリシーの名前は太字で表示され、ポリシーの種類は [**システム**] と定義されます。 これらのポリシーは既定で有効になっています。 これらのポリシーを無効にしたり (または有効に戻したり)、メール通知受信者のリストを設定したり、1 日の通知制限を設定したりできます。 これらのポリシーの他の設定を編集することはできません。

次の表に、使用可能な既定のアラート ポリシーと、各ポリシーが割り当てられているカテゴリを示します。 カテゴリは、ユーザーが [アラート] ページで表示できるアラートを決定するために使用されます。 詳細については、「アラートを表示するために必要な RBAC アクセス許可」を参照してください。

各表には、それぞれに必要な Office 365 Enterprise プランおよび Office 365 US Government プランも示しています。 組織に E1/F1/G1 または E3/F3/G3 サブスクリプションに加えて適切なアドオン サブスクリプションがある場合、いくつかのデフォルトのアラート ポリシーを使用できます。

注:

一部の組み込みポリシーによって監視される異常なアクティビティは、前に説明したアラートしきい値設定と同じプロセスに基づいています。 Microsoft は、「通常の」アクティビティの通常の頻度を定義するベースライン値を確立します。 組み込みのアラート ポリシーによって追跡されるアクティビティの頻度がベース ライン値を大幅に超えると、アラートがトリガーされます。

Important

一部のデフォルトアラートポリシーには、Microsoft Defenderポータルでは見えないフィルターが含まれています。 これらのフィルターは、アクティビティがポリシー条件に適合するかどうかに影響を与え、アラートを発生させることがあります。 ポータルに表示されていないデフォルトのアラートポリシーのプロパティを見るには、**Security & Compliance PowerShell**の[Get-ProtectionAlert](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-protectionalert)コマンドレットを使用してください。 基盤となるルール定義も必要なら *IncludeRuleXml* スイッチを使いましょう。 以下の例は、ポリシーのすべてのデフォルト出力プロパティを返します:

```powershell
Get-ProtectionAlert -Identity "<PolicyName>" | Format-List
```

#### 情報ガバナンス アラート ポリシー

注:

このセクションのアラート ポリシーは、お客様からのフィードバックに基づいて、誤検知として非推奨になる処理中です。 これらのアラート ポリシーの機能を保持するには、同じ設定でカスタム アラート ポリシーを作成します。

| 名前 | 説明 | 重大度 | 自動調査 | サブスクリプション |
| --- | --- | --- | --- | --- |
| **異常な量の外部ファイル共有** | SharePoint または OneDrive 内の異常に多数のファイルが組織外のユーザーと共有された場合に、アラートを生成します。 | 中 | 不要 | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |

#### メール フロー アラート ポリシー

| 名前 | 説明 | 重大度 | 自動調査 | 必要なサブスクリプション |
| --- | --- | --- | --- | --- |
| **メッセージが遅れています** | マイクロソフトがコネクタを使用してオンプレミス組織またはパートナー サーバーにメール メッセージを配信できない場合にアラートを生成します。 これが発生すると、メッセージは Office 365 のキューに入れられます。 このアラートは、1 時間以上キューに入れられたメッセージが 2,000 以上ある場合にトリガーされます。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **Reply-all storm が検出されました** | このアラートは、応答すべてストームが検出され、メール スレッドに対する少なくとも 1 つの応答すべてがブロックされたときにトリガーされます。 詳細については、「 [Reply-all storm protection レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/reply-all-storm-protection-report)」を参照してください。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |

#### アクセス許可アラート ポリシー

| 名前 | 説明 | 重大度 | 自動調査 | 必要なサブスクリプション |
| --- | --- | --- | --- | --- |
| **Exchange 管理者権限の昇格** | Exchange Online 組織で誰かに管理者権限が割り当てられたときにアラートを生成します。 たとえば、ユーザーが Exchange Online の組織管理ロール グループに追加された場合です。 | 低 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |

#### 脅威管理アラート ポリシー

| 名前 | 説明 | 重大度 | 自動調査 | 必要なサブスクリプション |
| --- | --- | --- | --- | --- |
| **悪意のある可能性がある URL のクリックが検出されました** | 組織内の[セーフ リンク](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/safe-links-about)で保護されているユーザーが悪意のあるリンクをクリックすると、アラートを生成します。 このアラートは、ユーザーがリンクをクリックしたときに生成され、このイベントは、Office 365のMicrosoft Defenderによって URL 判定変更の識別をトリガーします。 また、悪意のある URL の判定が特定された時点から過去 48 時間以内のクリックも確認し、その悪意のあるリンクの 48 時間の期間内に発生したクリックに対するアラートを生成します。 このアラートにより、[Defender for Office 365 Plan 2 での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 このアラートをトリガーするイベントの詳細については、「[セーフリンク ポリシーの設定](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/safe-links-policies-configure)」を参照してください。  このアラートは、Microsoft Teamsシナリオでも使用できます。 ユーザーが Teams チャットで安全なリンクによって保護されたリンクをクリックすると、アラートが生成されます。 Teams チャネルのリンクをクリックするとアラートがトリガーされますが、一部のメッセージ メタデータが含まれていない可能性があります。 現時点では、このアラートには AIR を使用できません。 | 高い | はい | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |
| **テナント許可ブロック リスト エントリが悪意のあるものに見つかりました** | テナント許可/ブロック一覧の許可エントリに対応する管理者申請が悪意があると Microsoft が判断したときにアラートを生成します。 このイベントは、提出が Microsoft によって分析されるとすぐにトリガーされます。  許可エントリは、指定された期間、引き続き存在します。 このアラートをトリガーするイベントの詳細については、「[テナントの許可/禁止リストを管理する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/tenant-allow-block-list-about)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **悪意のある可能性のある URL をクリックしたユーザー** | 組織内の[セーフ リンク](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/safe-links-about)で保護されているユーザーが悪意のあるリンクをクリックすると、アラートを生成します。 このイベントは、ユーザーが URL（悪意がある、または検証保留中と識別されたもの）をクリックし、組織の Microsoft 365 for business の Safe Links ポリシーに基づく Safe Links の警告ページを無視して、その URL でホストされているページ/コンテンツに進んだときに発生します。 このアラートにより、[Defender for Office 365 Plan 2 での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 このアラートをトリガーするイベントの詳細については、「[セーフリンク ポリシーの設定](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/safe-links-policies-configure)」を参照してください。  このアラートは、Microsoft Teamsシナリオでも使用できます。 ユーザーが Teams チャットで安全なリンクによって保護されたリンクをクリックすると、アラートが生成されます。 Teams チャネルのリンクをクリックするとアラートがトリガーされますが、一部のメッセージ メタデータが含まれていない可能性があります。 現時点では、このアラートには AIR を使用できません。 | 高い | はい | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |
| **管理申請の結果が完了しました** | [管理者送信](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/submissions-admin)が送信されたエンティティの再スキャンを完了すると、アラートを生成します。 管理申請から再スキャン結果がレンダリングされるたびにアラートがトリガーされます。  これらのアラートは、以前の送信の結果を確認し、ユーザーから報告されたメッセージを送信して最新のポリシー チェックを取得し、判定を再スキャンすることを通知し、組織のフィルタリング ポリシーが意図した影響を及ぼしているかどうかを判断するのに役立ちます。 | 情報 | 不要 | E1/F1、E3/F3、または E5 |
| **管理者がメールの手動調査をトリガーする** | 管理者が脅威エクスプローラーからの電子メールの手動調査をトリガーすると、アラートを生成します。 詳細については、「[例: セキュリティ管理者が脅威エクスプローラーから調査を開始する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about-office#example-a-security-administrator-triggers-an-investigation-from-threat-explorer)」を参照してください。  このアラートは、調査が開始されたことを組織に通知します。 アラートは、トリガーしたユーザーに関する情報を提供し、調査へのリンクを含めます。 | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **管理者によってトリガーされたユーザー侵害調査** | 管理者が脅威エクスプローラーからの電子メールの送信者または受信者の手動のユーザー侵害調査をトリガーすると、アラートを生成します。 詳細については、「[例: セキュリティ管理者が脅威エクスプローラーから調査を開始する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about-office#example-a-security-administrator-triggers-an-investigation-from-threat-explorer)」を参照してください。ここでは、メールの調査に関連する手動のトリガーが示されています。  このアラートは、ユーザー侵害調査が開始されたことを組織に通知します。 アラートは、トリガーしたユーザーに関する情報を提供し、調査へのリンクを含めます。 | 中 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **転送/リダイレクト ルールの作成** | 組織内の誰かが、メッセージを別のメール アカウントに転送またはリダイレクトするメール ボックスの受信ボックス ルールを作成すると、アラートを生成します。 このポリシーは、Outlook on the web (旧称 Outlook Web App) または Exchange Online PowerShell を使用して作成された受信トレイ ルールのみを追跡します。 受信トレイ ルールを使用して Outlookon the Web でメールを転送およびリダイレクトする方法の詳細については、「[Outlook on the web でルールを使ってメッセージを別のアカウントに自動的に転送する](https://support.office.com/article/1433e3a0-7fb0-4999-b536-50e05cb67fed)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **eDiscovery 検索が開始またはエクスポートされました** | Microsoft Purview ポータルでコンテンツ検索ツールを使用するユーザーがアラートを生成します。 次のコンテンツ検索アクティビティが実行されると、アラートがトリガーされます。 <br>- コンテンツ検索が開始されます。<br>- コンテンツ検索の結果がエクスポートされます。<br>- コンテンツ検索レポートがエクスポートされます。<br><br> アラートは、eDiscovery ケースに関連して以前のコンテンツ検索アクティビティが実行されたときにもトリガーされます。 詳細については、「[監査ログで電子情報開示アクティビティを検索する](https://learn.microsoft.com/ja-jp/purview/ediscovery-search-for-activities-in-the-audit-log#ediscovery-activities)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **配信後に削除された悪意のあるファイルを含むメール メッセージ** | 悪意のあるファイルを含むメッセージが組織内のメール ボックスに配信されたときにアラートを生成します。 このイベントが発生した場合、Microsoft は[ゼロ時間自動パージ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/zero-hour-auto-purge)を使用して Exchange Online メール ボックスから感染したメッセージを削除します。 このポリシーにより、[Office 365での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 この新しいポリシーの詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **配信後に削除された悪意のある URL を含む電子メール メッセージ** | 悪意のある URL を含むメッセージが組織内のメール ボックスに配信されたときにアラートを生成します。 このイベントが発生した場合、Microsoft は[ゼロ時間自動パージ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/zero-hour-auto-purge)を使用して Exchange Online メール ボックスから感染したメッセージを削除します。 このポリシーにより、[Office 365での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 この新しいポリシーの詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **マルウェアを含んだメール メッセージが配信後に削除されました** | **注**: このアラート ポリシーは、**配信後に削除された悪意のあるファイルを含むEmail メッセージ**に置き換えられました。 このアラート ポリシーは最終的に削除されるため、無効にし、**配信後に削除された悪意のあるファイルを含むEmailメッセージを**使用することをお勧めします。 詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |
| **フィッシング URL を含んだメール メッセージが配信後に削除されました** | **注**: このアラート ポリシーは、**配信後に削除された悪意のある URL を含むメッセージEmail**に置き換えられました。 このアラート ポリシーは最終的に削除されるため、無効にし、**配信後に削除された悪意のある URL を含むEmailメッセージを**使用することをお勧めします。 詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **配信後に削除されたキャンペーンからのメール メッセージ** | [キャンペーン](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/campaigns)に関連づけられているメッセージが組織内のメール ボックスに配信されたときにアラートを生成します。 このイベントが発生した場合、Microsoft は[ゼロ時間自動パージ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/zero-hour-auto-purge)を使用して Exchange Online メール ボックスから感染したメッセージを削除します。 このポリシーにより、[Office 365での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 この新しいポリシーの詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **メール メッセージが配信後に削除されました** | 悪意のあるエンティティ (URL またはファイル) を含まない悪意のあるメッセージ、またはキャンペーンに関連付けられていない悪意のあるメッセージが、organization内のメールボックスに配信されたときにアラートを生成します。 このイベントが発生した場合、Microsoft は[ゼロ時間自動パージ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/zero-hour-auto-purge)を使用して Exchange Online メール ボックスから感染したメッセージを削除します。 このポリシーにより、[Office 365での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 この新しいポリシーの詳細については、「 [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)」を参照してください。 | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **ユーザーによって迷惑メールとして報告されたEmail** | Outlook の組み込みレポート ボタンまたはレポート メッセージ アドインを使用して、organizationのユーザーが迷惑メールとしてメッセージを報告するときにアラートを生成します。 アドインの詳細については、「 [レポート メッセージ アドインを使用する](https://support.office.com/article/b5caa9f1-cdf3-4443-af8c-ff724ea719d2)」を参照してください。 | 低 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **ユーザーによってマルウェアまたはフィッシングとして報告されたメール** | Outlook の組み込みレポート ボタンまたはレポート メッセージアドインまたはレポート フィッシング アドインを使用して、organizationのユーザーがフィッシングとしてメッセージを報告するときにアラートを生成します。アドインの詳細については、「[レポート メッセージ アドインを使用する](https://support.office.com/article/b5caa9f1-cdf3-4443-af8c-ff724ea719d2)」を参照してください。 Defender for Office 365 プラン 2、E5、G5 のお客様の場合、このアラートにより、[Defender for Office 365 Plan 2 の自動調査と応答が](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)自動的にトリガーされます。 | 低 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **ユーザーによって迷惑メールではないとして報告されたEmail** | 組織内のユーザーが、Outlook の組み込みの [報告] ボタンまたは Report Message アドインを使用して、メッセージを迷惑メールではないものとして報告したときに、アラートを生成します。 アドインの詳細については、「 [レポート メッセージ アドインを使用する](https://support.office.com/article/b5caa9f1-cdf3-4443-af8c-ff724ea719d2)」を参照してください。 | 低 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **メール送信制限を超えました** | 組織内の誰かが送信スパム ポリシーで許可されているよりも多くのメールを送信したときにアラートを生成します。 これは通常、ユーザーがメールを送信しすぎたり、アカウントが侵害されたりする可能性があることを示しています。 このアラート ポリシーによって生成されたアラートを受け取った場合は、[ユーザー アカウントが侵害されていないかどうかを確認する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/responding-to-a-compromised-email-account)ことをお勧めします。 | 中 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **正確なデータ一致アップロードに失敗しました** | [正確なデータ一致に基づく機密情報の種類をアップロード](https://learn.microsoft.com/ja-jp/purview/sit-get-started-exact-data-match-based-sits-overview)するときに、ユーザーが次のエラーを受け取ったときにアラートを生成します。新しい機密情報のアップロードに失敗しました。 後でもう一度お試しください。 | 高い | 不要 | E5/G5. |
| **フィッシング詐欺の可能性が原因でブロックされたフォーム** | フォームでフィッシングの疑いのある動作がシステムによって検出されたときにアラートを生成します。 | 高い | 不要 | E1、E3/F3、または E5 |
| **フラグが設定され、フィッシングが確認されたフォーム** | organization内からMicrosoft Formsで作成されたフォームが、レポートの不正使用を通じて潜在的なフィッシングとして識別され、Microsoft によってフィッシングとして確認されたときにアラートを生成します。 | 高い | 不要 | E1、E3/F3、または E5 |
| **ZAP が無効になっているため、マルウェアはザッピングされません** | フィッシング メッセージのゼロアワー自動パージが無効になっているため、Microsoft がメール ボックスへのマルウェア メッセージの配信を検出するとアラートを生成します。 | 情報 | 不要 | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |
| **配信後に削除されない悪意のあるエンティティを含むメッセージ** | 悪意のあるコンテンツ (ファイル、URL、キャンペーン、エンティティなし) を含むメッセージが、organization内のメールボックスに配信されたときにアラートを生成します。 このイベントが発生した場合、Microsoft は [0 時間の自動消去](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/zero-hour-auto-purge)を使用して、Exchange Onlineメールボックスから感染したメッセージを削除しようとしましたが、エラーが原因でメッセージが削除されませんでした。 追加の調査をお勧めします。 このポリシーにより、[Office 365での自動調査と応答が自動的にトリガーされます](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/air-about)。 | 中 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **MIP AutoLabel シミュレーションが完了しました** | [シミュレーション モードのサービス側の自動ラベル付けポリシー](https://learn.microsoft.com/ja-jp/purview/mip-easy-trials#service-side-auto-labeling)が完了したときにアラートを生成します。 | 低 | 不要 | E5/G5. |
| **ETR のオーバーライドにより配信されたフィッシング**^1^ | 信頼度の高いフィッシング メッセージをメールボックスに配信できる Exchange トランスポート ルール (メール フロー ルールとも呼ばれます) が Microsoft によって検出されたときにアラートを生成します。 Exchange トランスポート ルール (メール フロー ルール) の詳細については、「[Exchange Online のメール フロー ルール (トランスポート ルール)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **IP 許可ポリシーが原因で配信されたフィッシング**^1^ | マイクロソフトが、信頼性の高いフィッシング メッセージのメール ボックスへの配信を許可する IP 許可ポリシーを検出すると、アラートを生成します。 IP 許可ポリシー (接続フィルター) について詳しくは、「[既定の接続フィルター ポリシーを構成する - Office 365](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/connection-filter-policies-configure)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **ZAP が無効になっているため、フィッシング メールは削除されません**^1^ | フィッシング メッセージのゼロアワー自動パージが無効になっているため、Microsoft がメール ボックスへの信頼性の高いフィッシング メッセージの配信を検出するとアラートを生成します。 | 情報 | 不要 | E5/G5 または Defender for Office 365 Plan 2 アドオン サブスクリプション。 |
| **潜在的な国家活動** | Microsoft Threat Intelligence Center は、テナントからアカウントを侵害する試みを検出しました。 | 高い | 不要 | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **Purview ポリシー シミュレーションが完了しました** | シミュレーション モードをサポートする Purview ポリシーのシミュレーションが完了したときに管理者に通知するアラートを生成します。 | 低 | 不要 | E5/G5 |
| **管理者が電子メールまたは URL または送信者に対して実行した修復アクション** | **注**: このアラート ポリシーは、 **管理者によって送信された管理アクションに**置き換えられました。 このアラート ポリシーは最終的に削除されるため、無効にし、代わりに **管理者から送信された管理アクションを** 使用することをお勧めします。  このアラートは、管理者が選択したエンティティに対して修復アクションを実行したときにトリガーされます | 情報 | はい | E3/G3、Microsoft 365 Business Premium、Defender for Office 365 Plan 1 アドオン、E5/G5、または Defender for Office 365 Plan 2 アドオン。 |
| **テナント許可/ブロック リストのエントリを削除しました** | テナントの許可/ブロックリストの許可エントリがシステムのフィルター処理によって学習され、削除されたときにアラートを生成します。 このイベントは、影響を受けるドメインまたは電子メール アドレス、ファイル、または URL (*エンティティ*) の許可エントリが削除されたときにトリガーされます。  影響を受ける許可エントリはもう必要ありません。 影響を受けるエンティティを含むメール メッセージは、そのメッセージ内で他に問題があると判定されなければ、受信トレイに配信されます。 URL とファイルは、クリック時に許可されます。  このアラートをトリガーするイベントの詳細については、「[テナントの許可/禁止リストを管理する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/tenant-allow-block-list-about)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **保持自動ラベル付けポリシー シミュレーションが完了しました** | 保持自動ラベル付けポリシーのシミュレーションが完了したときにアラートを生成します。 | 低 | 不要 | E5/G5 |
| **正確なデータ一致アップロードが成功しました** | ユーザーが正確なデータ一致ベースの機密情報の種類を正常にアップロードした後にアラートを生成します。 | 低 | 不要 | E5/G5 |
| **疑わしいコネクタ アクティビティ** | organizationの受信コネクタで疑わしいアクティビティが検出されたときにアラートを生成します。 メールは受信コネクタの使用をブロックされます。 管理者は電子メール通知とアラートを受け取ります。 このアラートは、制限付きコネクタの調査、変更の元に戻す、ブロック解除する方法に関するガイダンスを提供します。 このアラートに応答する方法については、「 [侵害されたコネクタに応答する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/connectors-detect-respond-to-compromise)」を参照してください。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **疑わしいメール転送アクティビティ** | 組織内の誰かが疑わしい外部アカウントにメールを自動転送したときにアラートを生成します。 これは、アカウントが侵害されているが、ユーザーを制限するほど深刻ではないことを示す可能性のある動作に関する早期警告です。 まれですが、このポリシーによって生成されるアラートは異常である可能性があります。 [ユーザー アカウントが侵害されていないかどうか](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/responding-to-a-compromised-email-account)を確認することをお勧めします。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **不審なメール送信パターンが検出されました** | 組織内の誰かが疑わしいメールを送信し、電子メールの送信が制限されるリスクがある場合にアラートを生成します。 これは、アカウントが侵害されているが、ユーザーを制限するほど深刻ではないことを示す可能性のある動作に関する早期警告です。 まれですが、このポリシーによって生成されるアラートは異常である可能性があります。 ただし、[ユーザー アカウントが侵害されていないかどうか](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/responding-to-a-compromised-email-account)を確認することをお勧めします。 | 中 | はい | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **監視された疑わしいテナント送信パターン** | organizationで不審な送信パターンが観察されたときにアラートを生成します。これにより、organizationが電子メールの送信をブロックされる可能性があります。 テナントがしきい値超過によるブロックを受けることを防ぐため、侵害された可能性のあるユーザー アカウントと管理者アカウント、新しいコネクタ、またはオープン リレーを調査してください。 組織がブロックされる理由の詳細については、「[Exchange Online でエラーコード 5.7.7xx のメール配信の問題を修正する](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/fix-error-code-5-7-700-through-5-7-750)」を参照してください。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **セキュリティ リスクとしてユーザーによって報告された Teams メッセージ** | このアラートは、ユーザーが [Teams メッセージをセキュリティ リスクとして報告](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/submissions-teams#how-users-report-messages-in-teams)したときにトリガーされます。 | 低 | 不要 | E5/G5 または Defender for Office 365 アドオン。 |
| **テナント許可/禁止一覧エントリの有効期限が間もなく終了します** | テナント許可/ブロック リスト エントリの許可エントリまたはブロック エントリが削除されるときにアラートを生成します。 このイベントは、有効期限の 7 日前にトリガーされます。これは、エントリがいつ作成されたか、最後に更新されたかに基づきます。  許可エントリとブロック エントリの両方で、有効期限を延長できます。 このアラートをトリガーするイベントの詳細については、「[テナントの許可/禁止リストを管理する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/tenant-allow-block-list-about)」を参照してください。 | 情報 | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **テナントに対してメールの送信が制限されました** | organizationからの電子メール トラフィックの大部分が疑わしいと検出され、Microsoft によってorganizationが電子メールの送信を制限されたときにアラートが生成されます。 侵害された可能性のあるユーザー アカウントと管理者アカウント、新しいコネクタ、またはオープン リレーを調査してから、Microsoft サポートに連絡して組織のブロックを解除してください。 組織がブロックされる理由の詳細については、「[Exchange Online でエラーコード 5.7.7xx のメール配信の問題を修正する](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/fix-error-code-5-7-700-through-5-7-750)」を参照してください。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **テナントに対してプロビジョニングされていないメールの送信が制限されました** | 登録されていないドメイン (*プロビジョニングされていない*ドメインとも呼ばれます) から送信される電子メールが多すぎる場合にアラートを生成します。 Office 365 では、未登録ドメインから来るメールを妥当な量まで許容しますが、メールを送信するために使用するすべてのドメインを、承認済みドメインとして構成するようにしてください。 このアラートは、組織内のすべてのユーザーが電子メールを送信できなくなったことを示します。 組織がブロックされる理由の詳細については、「[Exchange Online でエラーコード 5.7.7xx のメール配信の問題を修正する](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/non-delivery-reports-in-exchange-online/fix-error-code-5-7-700-through-5-7-750)」を参照してください。 | 高い | 不要 | E1/F1/G1、E3/F3/G3、または E5/G5 |
| **ユーザーが検疫済みメッセージの解放を要求しました** | ユーザーが検疫済みメッセージの解放を要求したときにアラートを生成します。 検疫済みメッセージの解放を要求するには、検疫ポリシー (**制限付きアクセス** プリセットのアクセス許可グループなど) で、*受信者が検疫からメッセージを解放要求することを許可* (**PermissionToRequestRelease**) アクセス許可が必要です。 詳細については、「[受信者が検疫アクセス許可からメッセージを解放する要求を許可する](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/quarantine-policies#allow-recipients-to-request-a-message-to-be-released-from-quarantine-permission)」を参照してください。 | 情報 | 不要 | Microsoft Business Basic、Microsoft Business Standard、Microsoft Business Premium、E1/F1/G1、E3/F3/G3、または E5/G5 |
| **ユーザーに対してメールの送信が制限されました** | 組織内の誰かが送信メールの送信を制限されたときにアラートを生成します。 通常、このアラートは、 の https://security.microsoft.com/restrictedentities ページにユーザーが一覧表示されている、侵害されたアカウントを示します。 制限付きユーザーの詳細については、「制限 [付きエンティティからブロックされたユーザーを削除する」ページを](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/outbound-spam-restore-restricted-users)参照してください。 | 高い | はい | Microsoft Business Basic、Microsoft Business Standard、Microsoft Business Premium、E1/F1/G1、E3/F3/G3、または E5/G5 |
| **フォームの共有と応答の収集について制限されたユーザー** | 組織内のユーザーが、フィッシングの試行を繰り返す行動が検出されたために、Microsoft Forms を使用したフォームの共有および回答の収集を制限された場合に、アラートを生成します。 | 高い | 不要 | E1、E3/F3、または E5 |

^1^ このアラート ポリシーは、 **テナントまたはユーザーのオーバーライドが原因で配信されるフィッシング** と、ユーザーのフィードバックに基づいて削除された **受信トレイ/フォルダー アラート ポリシーに配信されたユーザー偽装フィッシング** の代替機能の一部です。 Office 365でのフィッシング対策の詳細については、「[フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/anti-phishing-policies-about)」を参照してください。

### 警告を表示する

organizationのユーザーによって実行されたアクティビティがアラート ポリシーの設定と一致すると、アラートが生成され、Microsoft Defender ポータルの [**\[アラート**](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)] ページに表示されます。 アラート ポリシーの設定によっては、アラートがトリガーされると、指定されたユーザーのリストにメール通知も送信されます。 **[アラート]** ページのダッシュボードには、アラートごとに、対応するアラート ポリシーの名前、アラートの重大度とカテゴリ (アラート ポリシーで定義されている)、アラートが生成される原因になったアクティビティの発生回数が表示されます。 この値は、アラート ポリシーのしきい値設定に基づいています。 ダッシュボードには、各アラートの状態も表示されます。 状態プロパティを使用してアラートを管理する方法の詳細については、「アラートの管理」を参照してください。

アラートを表示するには、[Microsoft Defender ポータル](https://security.microsoft.com)で [**インシデント] & [アラート**&gt;**Alerts**] を選択します。 または、https://security.microsoft.com/alerts に直接移動することもできます。

[Image: Microsoft Defender ポータルで、[インシデント] & [アラート] を選択し、[アラート] を選択します。]

[アラート] ページですべてのアラートのサブセットを表示するには、次のフィルター **を** 使用します。

- **重大度**: 特定の重大度が割り当てられているアラートを表示します。
- **状態**: 特定の状態が割り当てられているアラートを表示します。 既定の状態は **[新規] です**。 あなたまたは他の管理者は、ステータス値を変更できます。
- **カテゴリ**: 1 つ以上のアラート カテゴリからのアラートを表示します。
- **サービス/検出ソース**: このフィルターを使用して、特定のサービスまたは検出ソースのアラート ポリシーによってトリガーされたアラートを表示します。 たとえば、アラート ポリシーによってトリガーされたアラートを、Office 365またはMicrosoft Defender for IdentityのMicrosoft Defenderに表示できます。
- **タグ**:1 つ以上のユーザー タグからのアラートを表示します。
- **ポリシー/ポリシー ルール**: 1 つ以上のアラート ポリシーの設定に一致するアラートを表示します。 すべての通知ポリシーのすべての通知を表示することもできます。
- **アラートの種類**: 特定のアラートの種類に基づいて生成されたアラートを表示します。
- **製品名**: 特定の Microsoft セキュリティ製品からのアラートを表示します。
- **アラート サブスクリプション ID**: 特定のアラート サブスクリプション ID によって生成されたアラートを表示します。
- **エンティティ**: 特定のエンティティに関連付けられているアラートを表示します。
- **自動調査状態**: 特定の自動調査状態にあるアラートを表示します。
- **ワークスペース**: 特定のワークスペースに関連付けられているアラートを表示します。 これは、organizationに 1 つ以上のワークスペースがある場合にのみ適用されます。
- **データ ストリーム**: 特定のデータ ストリームに関連付けられているアラートを表示します。 たとえば、Microsoft OneDrive と Microsoft Exchange のデータ ストリームに関連付けられているアラートを表示できます。

### アラートの集計

アラート ポリシーの条件に一致する複数のイベントが短時間で発生すると、アラート *の集計*と呼ばれるプロセスによって既存のアラートに追加されます。 イベントがアラートをトリガーすると、アラートが生成されて **[アラート]** ページに表示され、通知が送信されます。 集約間隔内に同じイベントが発生した場合、Microsoft 365 は、新しいアラートをトリガーする代わりに、新しいイベントに関する詳細を既存のアラートに追加します。 アラート集約の目標は、アラートの「疲労」を減らし、同じイベントのより少ないアラートに集中してアクションを実行できるようにすることです。

集計間隔の長さは、Office 365 または Microsoft 365 のサブスクリプションによって異なります。

| サブスクリプション | 集計サイクル間隔 |
| --- | --- |
| Office 365 または Microsoft 365 E5/G5 | 1 分 |
| Defender for Office 365 プラン 2 | 1 分 |
| E5 コンプライアンス アドオンまたは E5 検出および監査アドオン | 1 分 |
| Office 365 または Microsoft 365 E1/F1/G1 または E3/F3/G3 | 15 分 |
| すべてのクラウド メールボックスまたは Defender for Office 365 プラン 1 の組み込みのセキュリティ機能 | 15 分 |

同じアラート ポリシーに一致するイベントが集約間隔内に発生すると、後続のイベントに関する詳細が元のアラートに追加されます。 すべてのイベントについて、集約されたイベントに関する情報が詳細フィールドに表示され、集約間隔でイベントが発生した回数がアクティビティ/ヒットカウント フィールドに表示されます。 アクティビティ リストを表示すると、すべての集約されたイベント インスタンスに関する詳細情報を表示できます。

次のスクリーン ショットは、4 つの集約されたイベントを含むアラートを示しています。 アクティビティ リストには、アラートに関連する 4 つのメール メッセージに関する情報が含まれています。

[Image: アラート集約の例。]

アラート集約について、次の点に注意してください。

- **悪意のある可能性のある URL のクリック**によってトリガーされたアラートは、既定のアラート ポリシーが集計されていないことが検出されました。 この動作は、このポリシーによってトリガーされるアラートが各ユーザーと電子メール メッセージに固有であるために発生します。
- 現時点では、**ヒット カウント**アラート プロパティは、すべてのアラート ポリシーの集約されたイベントの数を示しているわけではありません。 これらのアラート ポリシーによってトリガーされたアラートの場合、**[メッセージ リストの表示]** または **[アラートのアクティビティの表示]** をクリックして、集約されたイベントを表示できます。 **ヒット カウント** アラート プロパティにリストされている集計イベントの数をすべてのアラート ポリシーで利用できるように取り組んでいます。

### アラートを表示するために必要な RBAC アクセス許可

組織内のユーザーに割り当てられた役割ベースの Access Control (RBAC) アクセス許可によって、ユーザーが **[アラート]** ページで表示できるアラートが決まります。 これはどのように達成されますか? ユーザーに割り当てられた管理ロール (Microsoft Defender ポータルのロール グループのメンバーシップに基づいて) によって、ユーザーが **[アラート**] ページで表示できるアラート カテゴリが決まります。 次に、いくつかの例を示します:

- レコード管理役割グループのメンバーは、**Information Governance** カテゴリが割り当てられたアラート ポリシーによって生成されたアラートのみを表示できます。
- コンプライアンス管理者役割グループのメンバーは、**脅威管理** カテゴリが割り当てられているアラート ポリシーによって生成されるアラートを表示できません。
- 割り当てられた役割のいずれもアラート カテゴリからのアラートを表示する権限を提供しないため、電子情報開示マネージャー役割グループのメンバーはアラートを表示できません。

この設計 (RBAC のアクセス許可に基づく) を使用すると、organization内の特定のジョブ ロールのユーザーが表示 (および管理) できるアラートを決定できます。

次の表に、6 つの異なるアラート カテゴリからのアラートを表示するために必要な役割を示します。 チェックマークは、そのロールが割り当てられているユーザーが、タイトル行に一覧表示されている対応するアラート カテゴリからのアラートを表示できることを示します。

既定のアラート ポリシーが割り当てられているカテゴリを確認するには、「 既定のアラート ポリシー」の表を参照してください。

ヒント

[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/manage-rbac) のアクセス許可については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security/alert-policies-defender-portal)参照してください。

| 役割 | 情報ガバナンス | データ損失予防 | メールフロー | アクセス許可 | 脅威管理 | その他 |
| --- | --- | --- | --- | --- | --- | --- |
| コンプライアンス管理者 | ✔ | ✔ |  | ✔ |  | ✔ |
| DLP コンプライアンス管理 |  | ✔ |  |  |  |  |
| 情報保護管理者 |  | ✔ |  |  |  |  |
| Information Protection アナリスト |  | ✔ |  |  |  |  |
| 情報保護調査員 |  | ✔ |  |  |  |  |
| 通知の管理 |  |  |  |  |  | ✔ |
| 組織の管理 |  |  |  |  |  | ✔ |
| プライバシー管理 |  |  |  |  |  |  |
| 隔離 |  |  |  |  |  |  |
| レコード管理 | ✔ |  |  |  |  |  |
| 保存管理 | ✔ |  |  |  |  |  |
| ロール管理 |  |  |  | ✔ |  |  |
| セキュリティ管理者 |  | ✔ |  | ✔ | ✔ | ✔ |
| セキュリティ リーダー |  | ✔ |  | ✔ | ✔ | ✔ |
| 輸送衛生 |  |  |  |  |  |  |
| 閲覧専用 DLP コンプライアンス管理 |  | ✔ |  |  |  |  |
| "View-Only Configuration/表示専用構成" |  |  |  |  |  |  |
| 閲覧専用のアラート管理 |  |  |  |  |  | ✔ |
| 閲覧専用の受信者 |  |  | ✔ |  |  |  |
| 閲覧専用のレコード管理 | ✔ |  |  |  |  |  |
| 表示専用の保持管理 | ✔ |  |  |  |  |  |

ヒント

既定の各役割グループに割り当てられているロールを表示するには、Security & Compliance PowerShell で次のコマンドを実行します。

```powershell
$RoleGroups = Get-RoleGroup

$RoleGroups | foreach {Write-Output -InputObject `r`n,$_.Name,("-"*25); Get-RoleGroup $_.Identity | Select-Object -ExpandProperty Roles}
```

Microsoft Defender ポータルで、ロール グループに割り当てられているロールを表示することもできます。 **[アクセス許可]** ページに移動し、役割グループを選択します。 割り当てられた役割は、ポップアップ ページに一覧表示されます。

### アラートの管理

アラートが生成され、Microsoft Defender ポータルの **[アラート**] ページに表示されたら、それらをトリアージ、調査、解決できます。 ユーザーにアラートへのアクセス権を付与するのと同じ RBAC アクセス許可により、アラートを管理することもできます。

ここでは、アラートを管理するために実行できるタスクの一部を示します。

- **アラートに状態を割り当てる: 次**のいずれかの状態をアラートに割り当てることができます: **新規** (既定値)、 **進行中**、または **解決済み**。 割り当てた後は、この設定を使ってフィルター処理を行い、同じ状態設定のアラート だけを表示できます。 この状態設定は、アラート 管理のプロセスの追跡に役立ちます。
- **ユーザーにアラートを割り当てる: organization**内のユーザーにアラートを割り当てることができます。 このアクションは、アラートが適切なユーザーによって確認および解決されるようにするのに役立ちます。
- [**アラートの分類**](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts): アラートに分類を割り当てることができます。 分類は、アラートをトリガーしたアクティビティの種類に基づいてアラートを分類するために使用されます。 たとえば、アラートを **True positive** または **Informational** として分類できます。
- **アラートの詳細を表示**する: アラートを選択して、アラートに関する詳細を含むポップアップ ページを表示できます。 詳細情報は、対応するアラート ポリシーによって異なりますが、通常は次の情報が含まれます。

    - アラートをトリガーした実際の操作の名前 (コマンドレットや監査ログ操作など)。
    - アラートをトリガーしたアクティビティの説明。
    - アラートをトリガーしたユーザー (またはユーザーの一覧)。 この情報は、1 人のユーザーまたは 1 つのアクティビティを追跡するように設定されているアラート ポリシーの場合にのみ含まれます。
    - アラートによって追跡されているアクティビティが実行された回数。 この数は、[アラート] ページに表示される実際の関連アラート数と一致しない可能性があります。これは、より多くのアラートがトリガーされた可能性があるためです。
    - 実行されてアラートをトリガーした各アクティビティの項目を含むアクティビティ リストへのリンク。 このリストの各エントリは、アクティビティが発生したとき、実際の操作の名前 ("FileDeleted" など) とアクティビティを実行したユーザーの名前、アクティビティが実行されたオブジェクト (ファイル、電子情報開示ケース、メールボックスなど)、ユーザーのコンピューターの IP アドレスを示します。 マルウェア関連のアラートの場合、メッセージ一覧にリンクされます。
    - 対応するアラート ポリシーの名前 (およびリンク)。
    - アラートが集計されるインシデント。
- **[アラートを調整する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)**: プロパティ、条件、アクションを設定して、アラートを非表示または解決できます。
- **アラート ポリシーの重大度レベルを変更する**

    1. Microsoft 365 [organization](https://security.microsoft.com/)の管理者アカウントの資格情報を使用して、Microsoft Defender ポータルにサインインします。
    2. **Email & Collaboration &gt; ポリシーとルール** ページに移動し、**アラート ポリシー** を選択します。
    3. 一覧から更新するポリシーを選択します。 [ **アクション** ] 列で、3 つのドットを選択し、[編集] を選択 **します**。
    4. [ **ポリシーの編集** ] ウィンドウで、ドロップダウン メニューを選択して **重大度** レベルを調整します。 該当する場合は、ポリシーの **[トリガー] 設定** を変更することもできます。
    5. [ **次へ** ] を選択して、残りの手順に進みます。
    6. [ **送信] を** 選択して新しい変更をポリシーに適用し、[ **完了** ] を選択して編集を完了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/alerts-incidents-correlation"} -->
## Microsoft Defender ポータルでのアラートの関連付けとインシデントのマージ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation
- Service: defender-xdr
- Article date: 2026-11-15
- Summary: Microsoft Defender ポータルで、アラートの関連付け方法と、インシデントをマージする方法と理由について説明します。

Microsoft Defender ポータルのアラートの相関関係は、生成されるすべてのソースから収集されたアラートを集計して関連付け、ポータルに送信します。 Defenderは、これらのアラートからインシデントを作成し、その進化を監視し続け、状況が保証される場合はインシデントをマージします。 アラートとそのソースの詳細、およびインシデントがMicrosoft Defender ポータルで価値を追加する方法の詳細については、[Microsoft Defender ポータルのインシデントとアラートに関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)参照してください。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 既存のインシデント経験はこの移行期間中も引き続き利用可能です。 本記事では、既存のインシデント体験におけるアラート相関とインシデントの統合について説明します。 インシデントケースのガイダンスについては、[Microsoft Defenderポータルの「インシデントケースの統合および分割](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-merging)」をご覧ください。

### インシデントの作成とアラートの関連付け

Microsoft Defender [ポータルの「インシデントとアラート](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)」で説明されているように、Microsoft Defender ポータルのさまざまな検出メカニズムによってアラートが生成されると、次のロジックに従って新しいインシデントまたは既存のインシデントに配置されます。

- アラートが特定の期間内のすべてのアラート ソース間で十分に一意である場合、Defenderは新しいインシデントを作成し、アラートを追加します。
- アラートが他のアラートと十分に関連している場合 (同じソースまたは他のソースのアラートの場合でも、特定の期間内)、Defenderは既存のインシデントにアラートを追加します。

1 つのインシデントでアラートを相互に関連付けるために Defender ポータルで使用される条件は、独自の内部相関ロジックの一部です。 このロジックは、新しいインシデントに適切な名前を付ける役割も担います。

#### Microsoft Sentinel ワークスペースによるアラートの相関

データ ソースとしてMicrosoft Sentinelを含むように Defender ポータルが構成されている場合、各Microsoft Sentinel ワークスペースは個別のデータ ソースと見なされます。 Microsoft Sentinel用のワークスペースが複数ある場合、Defender ポータルを使用すると、それらのワークスペースのいずれかを*プライマリ ワークスペース*として構成できます。 プライマリ ワークスペースからのアラートは、Microsoft Defenderアラートと関連付けることができ、インシデントにまとめて含めることができます。 その他のオンボーディングされた Microsoft Sentinel ワークスペースは*セカンダリ*ワークスペースとみなされます。 これらのセカンダリ ワークスペースからのアラートは、Defenderまたは他のMicrosoft Sentinel ワークスペースを含む他のDefender ポータル データ ソースからのアラートとは関連付*けされません*。 Defender ポータルでは、Microsoft Sentinel ワークスペース間でインシデントの作成とアラートの相関関係が分離されます。 詳細については、「[Defender ポータルの複数のMicrosoft Sentinel ワークスペース」を](https://learn.microsoft.com/ja-jp/azure/sentinel/workspaces-defender-portal)参照してください。

#### アラートの手動関連付け

Microsoft Defenderは既に高度な相関メカニズムを使用していますが、特定のアラートが特定のインシデントに属しているかどうかを異なる方法で決定することもできます。 そのような場合、アラートを一つのインシデントから別のインシデントへ移動させることができます。 すべてのアラートはインシデントに属している必要があるため、アラートを移動すると調査・管理されるインシデントが変わります。

ステップバイステップの指針については、以下の記事のいずれかをご覧ください。

- [Microsoft Defender ポータル内で、あるインシデントケースから別のインシデントケースへアラートを移動する](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case)
- [Microsoft Defender ポータル内で、あるインシデントから別のインシデントへアラートを移動する](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident)

### インシデントの相関関係とマージ

Defender ポータルの関連付けアクティビティは、インシデントの作成時に停止しません。 Defenderは、インシデントとアラートの間の共通点と関係を個別のインシデントで引き続き検出します。 複数のインシデントが同じであると判断された場合、Defender はインシデントを 1 つのインシデントにマージします。

#### 相関挙動を変えずに推奨相関を表示

攻撃ストーリーでは、**推奨される相関** フィルターを使って個別に関連するインシデントを選択し、または現在のインシデントと併せて表示するには **すべての推奨相関** を選択します。

このビューは、アナリストが調査グラフで追加の関連インシデントとアラートを確認するのに役立ちます。 現在のインシデントと関連付けられていないインシデントも含まれているため、分析者は一つの視点で攻撃の全貌を把握できます。 インシデントのグループ化、関連付けルール、マージ ロジックは変更されません。

**推奨される相関関係**に示された項目は、実際のインシデント統合が行われるまで、それぞれ独自の所有者、ステータス、ライフサイクルを持つ別々のインシデントとして残ることができます。

**概要**タブの**推奨相関**カードには、これらの事例の一部が同じ攻撃の一部である可能性がある理由が説明されています。

#### インシデントをマージするための条件

Defender の相関エンジンは、データと攻撃動作に関する深い知識に基づいて、個別のインシデント内のアラート間の一般的な要素を認識すると、インシデントをマージします。 これらの要素の一部は次のとおりです。

- エンティティ: ユーザー、デバイス、メールボックスなどの資産
- 成果物: ファイル、プロセス、電子メールの送信者など
- 時間枠
- マルチステージ攻撃を指す一連のイベント:たとえば、フィッシングメール検出に密接に続く悪意のある電子メールクリックイベント。

#### マージ プロセスの詳細

2 つ以上のインシデントがマージされると、それらを吸収するための新しいインシデントは作成 *されません* 。 代わりに、1 つのインシデント ( **"ソース インシデント") の**内容がもう一方のインシデント ( **"ターゲット インシデント"**) に移行され、ソース インシデントが自動的に閉じられます。 ソース インシデントは Defender ポータルで表示または使用できなくなり、その参照はターゲット インシデントにリダイレクトされます。 ソース インシデントは閉じられていますが、Azure portalのMicrosoft Sentinelでアクセス可能なままになります。

##### マージ方向

インシデントマージの方向は、どのインシデントがソースであり、どのインシデントがターゲットであるかを示します。 この方向は、情報の保持とアクセスを最大化することを目的として、独自の内部ロジックに基づいて、Microsoft Defenderによって決定されます。 インシデントを手動でマージする場合でも、この決定に対する入力はありません。

##### インシデントの内容

インシデントの内容は、次の方法で処理されます。

- ソース インシデントに含まれるすべてのアラートは、ソース インシデントから削除され、ターゲット インシデントに追加されます。
- ソース インシデントに適用されたすべてのタグは、ソース インシデントから削除され、ターゲット インシデントに追加されます。
- **`Redirected`** タグがソース インシデントに追加されます。
- エンティティ (アセットなど) は、リンク先のアラートに従います。
- ソースインシデントの作成に関与した検知ルールは、ターゲットインシデントで記録されたルールに加えられます。 分析ルールやカスタム検出のアラートが相関関係に関与するかどうかを制御するには、[Microsoft Defender XDR の「検出ルールの相関設定を管理する」](https://learn.microsoft.com/ja-jp/defender-xdr/exclude-analytics-rules-correlation)をご覧ください。 カスタム検出の相関設定は公開プレビュー中です。
- 現在、コメントの移行とアクティビティ ログ エントリの監査は *プレビュー段階です*。プレビューにアクセスできない場合にソース インシデントのコメントとアクティビティ履歴を表示するには、Azure portalのMicrosoft Sentinelでインシデントを開きます。 アクティビティ履歴には、インシデントの終了、インシデントのマージに関連するアラート、タグ、その他の項目の追加と削除が含まれます。 これらのアクティビティは、ID *Microsoft Defender XDR - アラートの相関関係*に起因します。

Note

カスタム検出ルールのアラートグループ化はプレビュー中です。 [アラートのグループ化](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#alert-grouping-preview)は、Defender による相関分析の前に実行されます。相関分析では、ルールのアラート グループ化設定にかかわらず、他のアラートを関連付けたり、既存のインシデントを統合したりすることが可能です。 カスタム検出アラートグループ化は、 解決済みインシデントの挙動と一致して、クローズドインシデントを再開しません。

#### インシデントがマージされない場合

相関ロジックが 2 つのインシデントをマージする必要があることを示している場合でも、Defender は次の状況ではインシデントをマージしません。

- いずれかのインシデントの状態が "Closed" です。 解決されたインシデントは再び開かれない。
- ソース インシデントとターゲット インシデントは、2 人の異なるユーザーに割り当てられます。
- ソース インシデントとターゲット インシデントには、2 つの異なる分類 (真陽性と偽陽性など) または 2 つの異なる決定 (分類のサブカテゴリ) があります。
- 2 つのインシデントをマージすると、ターゲット インシデント内のエンティティの数が許可された最大値を超えます。
- 2 つのインシデントには、organizationによって定義された異なる[デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)内のデバイスが含まれています。 (この条件は既定では有効ではありません。有効にする必要があります)。

#### インシデントの手動合併

2 つのインシデントをマージする必要があるが、 前のセクションに示した理由のいずれにもマージされない場合は、基になる理由を修正した後にインシデントを手動でマージできるようになりました。

たとえば、インシデントが 2 人の異なるユーザーに割り当てられたためにマージされなかった場合は、いずれかのインシデントの割り当てを削除してから、インシデントを手動でマージできます。

すべてのインシデント情報（たとえば、アクティビティ ログ）が保持されるため、あるインシデントからアラートのリンクを解除して別のインシデントにリンクするよりも、インシデント同士をマージする方が望ましいです。

現時点では、一度に 5 つのインシデントを手動でマージできます。

手動マージを管理する他の規則は、自動マージと同じです。 上記 のマージ プロセスの詳細を 参照してください。

ステップバイステップの指針については、以下の記事のいずれかをご覧ください。

- [Microsoft Defender ポータルでインシデントケースを手動で統合する](https://learn.microsoft.com/ja-jp/defender-xdr/merge-incident-cases-manually)
- [Microsoft Defender ポータルでインシデントを手動で統合する](https://learn.microsoft.com/ja-jp/defender-xdr/merge-incidents-manually)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-access"} -->
## Microsoft Defender XDR API にアクセスする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-access
- Service: defender-xdr
- Article date: 2025-04-15
- Summary: Microsoft Defender XDR API にアクセスする方法について説明します

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Defenderは、一連のプログラム API を使用して、そのデータとアクションの多くを公開します。 これらの API は、ワークフローを自動化し、Microsoft Defenderの機能を最大限に活用するのに役立ちます。

一般に、API を使用するには、次の手順を実行する必要があります。

- Microsoft Entra アプリケーションを作成する
- このアプリケーションを使用してアクセス トークンを取得する
- トークンを使用して Microsoft Defender API にアクセスする

注:

API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

これらの手順を完了すると、特定のコンテキストを使用して Microsoft Defender API にアクセスできるようになります。

### アプリケーション コンテキスト (推奨)

バックグラウンド サービスやデーモンなど、サインインしているユーザーが存在せずに実行されるアプリには、このコンテキストを使用します。

1. Microsoft Entra Web アプリケーションを作成します。
2. 目的のアクセス許可をアプリケーションに割り当てます。
3. アプリケーションのキーを作成します。
4. アプリケーションとそのキーを使用してセキュリティ トークンを取得します。
5. トークンを使用して、Microsoft Defender API にアクセスします。

詳細については、「**[ユーザーなしでMicrosoft Defenderにアクセスするアプリを作成する」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web)**参照してください。

### ユーザー コンテキスト

このコンテキストを使用して、1 人のユーザーに代わってアクションを実行します。

1. Microsoft Entra ネイティブ アプリケーションを作成します。
2. 目的のアクセス許可をアプリケーションに割り当てます。
3. アプリケーションのユーザー資格情報を使用してセキュリティ トークンを取得します。
4. トークンを使用して、Microsoft Defender API にアクセスします。

詳細については、「ユーザーの**[代わりに api Microsoft Defenderアクセスするアプリを作成する」を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-user-context)**。

### パートナー コンテキスト

このコンテキストは、 [複数のテナント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/single-and-multi-tenant-apps)内の多くのユーザーにアプリを提供する必要がある場合に使用します。

1. Microsoft Entra マルチテナント アプリケーションを作成します。
2. 目的のアクセス許可をアプリケーションに割り当てます。
3. 各テナントからアプリの [管理者の同意](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-consent-for-an-entire-tenant) を取得します。
4. 顧客のテナント ID に基づいて、ユーザー資格情報を使用してセキュリティ トークンを取得します。
5. トークンを使用して、Microsoft Defender API にアクセスします。

詳細については、「**[Microsoft Defender API へのパートナー アクセス権を持つアプリを作成する」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access)**参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-advanced-hunting"} -->
## 高度なハンティング API のMicrosoft Defender XDR - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting
- Service: defender-xdr
- Article date: 2026-10-15
- Summary: Microsoft Defender XDRの高度なハンティング API を使用して高度なハンティング クエリを実行する方法について説明します

警告

この高度なハンティング API は、機能が制限された古いバージョンです。 より包括的な高度なハンティングAPIのバージョンは**[、Microsoft GraphセキュリティAPI](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)**で利用可能です。 詳細については、「**[Microsoft Graph セキュリティ API を使用した高度な検出](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview#advanced-hunting)**」を参照してください。

Microsoft Defender XDRの高度なハンティングAPIは、より広範なデータカバレッジ、一貫性の向上、自動化およびセキュリティワークフローのスケーラビリティを向上させるMicrosoft GraphセキュリティAPIへ移行中です。 2026 年 1 月に廃止が開始されました。 引退終了後、Microsoft Defender XDRの高度なハンティングAPIは機能しなくなります。 提供終了のタイムラインについては、 [MC1220762](https://admin.microsoft.com/Adminportal/Home#/MessageCenter/:/messages/MC1220762)を参照してください。 移行のガイダンスについては、「[Microsoft Graph security APIの使用](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)」をご覧ください。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)は、Microsoft Defender のイベントデータを特別[に構築したクエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language)を用いて調査する脅威ハンティングツールです。 高度なハンティング クエリを使用して、異常なアクティビティの検査、考えられる脅威の検出、攻撃への対応を行うことができます。 高度なハンティング API を使用すると、プログラムによってイベント データを照会できます。

### クォータとリソース割り当て

次の条件は、すべてのクエリに関連します。

1. クエリは、過去 30 日間のデータを探索して返します。
2. 結果は最大 100,000 行を返すことができます。
3. テナントごとに 1 分あたり最大 45 回の呼び出しを行うことができます。 呼び出しの数は、そのサイズに基づいてテナントごとに異なります。
4. 各テナントには、テナント サイズに基づいて CPU リソースが割り当てられます。 次の 15 分のサイクルの後まで、テナントが割り当てられたリソースの 100% に達した場合、クエリはブロックされます。 過剰消費によるブロックされたクエリを回避するには、「 [CPU クォータに達しないようにクエリを最適化する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-best-practices)」のガイダンスに従います。
5. 1 つの要求が 3 分を超えて実行されると、タイムアウトになり、エラーが返されます。
6. `429` HTTP 応答コードは、割り当てられた CPU リソースに到達したことを示します。送信された要求の数、または割り当てられた実行時間のいずれかです。 応答本文を読んで、到達した制限を理解します。

### アクセス許可

高度なハンティング API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender Protection API にアクセスする」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | AdvancedHunting.Read.All | 高度なクエリを実行する |
| 委任 (職場または学校のアカウント) | AdvancedHunting.Read | 高度なクエリを実行する |

注:

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは "データの表示" ロールを持っている必要があります。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。

### HTTP 要求

```HTTP
POST https://api.security.microsoft.com/api/advancedhunting/run
```

### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| Authorization | ベアラー {token} **注: 必須** |
| Content-Type | application/json |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| クエリ | テキスト | 実行するクエリ。 **(必須)** |

### 応答

成功した場合、このメソッドは応答本文に `200 OK`と *QueryResponse* オブジェクトを返します。

応答オブジェクトには、次の 3 つの最上位のプロパティが含まれています。

1. Stats - クエリ パフォーマンス統計のディクショナリ。
2. スキーマ - 応答のスキーマ。各列の Name-Type ペアの一覧。
3. 結果 - 高度なハンティング イベントの一覧。

### 例

次の例では、ユーザーが以下のクエリを送信し、 `Stats`、 `Schema`、 `Results`を含む API 応答オブジェクトを受け取ります。

#### クエリ

```json
{
    "Query":"DeviceProcessEvents | where InitiatingProcessFileName =~ \"powershell.exe\" | project Timestamp, FileName, InitiatingProcessFileName | order by Timestamp desc | limit 2"
}

```

#### Response オブジェクト

```json
{
    "Stats": {
        "ExecutionTime": 4.621215,
        "resource_usage": {
            "cache": {
                "memory": {
                    "hits": 773461,
                    "misses": 4481,
                    "total": 777942
                },
                "disk": {
                    "hits": 994,
                    "misses": 197,
                    "total": 1191
                }
            },
            "cpu": {
                "user": "00:00:19.0468750",
                "kernel": "00:00:00.0156250",
                "total cpu": "00:00:19.0625000"
            },
            "memory": {
                "peak_per_node": 236822432
            }
        },
        "dataset_statistics": [
            {
                "table_row_count": 2,
                "table_size": 102
            }
        ]
    },
    "Schema": [
        {
            "Name": "Timestamp",
            "Type": "DateTime"
        },
        {
            "Name": "FileName",
            "Type": "String"
        },
        {
            "Name": "InitiatingProcessFileName",
            "Type": "String"
        }
    ],
    "Results": [
        {
            "Timestamp": "2020-08-30T06:38:35.7664356Z",
            "FileName": "conhost.exe",
            "InitiatingProcessFileName": "powershell.exe"
        },
        {
            "Timestamp": "2020-08-30T06:38:30.5163363Z",
            "FileName": "conhost.exe",
            "InitiatingProcessFileName": "powershell.exe"
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-articles"} -->
## その他のセキュリティと脅威の保護 API - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-articles
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft セキュリティおよび脅威保護製品に関連する API の一覧を表示します。

注:

**Microsoft Graph セキュリティ API** は、さまざまな Microsoft セキュリティ ソリューションや Microsoft セキュリティ パートナーと統合された統合されたスキーマとインターフェイスです。 開始するには、「 [Microsoft Graph セキュリティ API を使用する](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)」を参照してください。

次のリソースでは、Microsoft Defender XDR API 以外の他の Microsoft セキュリティ ソリューションで使用できる API について詳しく説明します。

- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)
- [Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/office/office-365-management-api/)
- [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/cloud-app-security/api-introduction)
- [Microsoft Defender 脅威インテリジェンス](https://learn.microsoft.com/ja-jp/graph/api/resources/security-threatintelligence-overview)

ヒント

さらに多くの情報を得るには、 Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-create-app-user-context"} -->
## ユーザーの代わりにMicrosoft Defender XDR API にアクセスするアプリを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-user-context
- Service: defender-xdr
- Article date: 2025-04-15
- Summary: ユーザーの代わりにMicrosoft Defender XDR API にアクセスする方法について説明します。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

1 人のユーザーに代わってMicrosoft Defenderにプログラムでアクセスするためのアプリケーションを作成します。

ユーザーが定義されていないMicrosoft Defenderにプログラムでアクセスする必要がある場合 (たとえば、バックグラウンド アプリやデーモンを作成する場合)、「[ユーザーなしでMicrosoft Defenderにアクセスするアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web)」を参照してください。 大規模な組織や顧客のグループにサービスを提供している場合など、複数のテナントへのアクセスを提供する必要がある場合は、「[Microsoft Defender API へのパートナー アクセス権を持つアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access)」を参照してください。 必要なアクセスの種類がわからない場合は、「 [概要](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)」を参照してください。

Microsoft Defenderは、一連のプログラム API を使用して、そのデータとアクションの多くを公開します。 これらの API は、ワークフローを自動化し、Microsoft Defenderの機能を利用するのに役立ちます。 この API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、これらの API を使用するには、次の手順を実行する必要があります。

- Microsoft Entra アプリケーションを作成します。
- このアプリケーションを使用してアクセス トークンを取得します。
- トークンを使用して API Microsoft Defenderアクセスします。

この記事では、次の方法について説明します。

- Microsoft Entra アプリケーションを作成する
- Microsoft Defenderへのアクセス トークンを取得する
- トークンを検証する

注:

ユーザーの代わりに Microsoft Defender API にアクセスする場合は、適切なアプリケーションのアクセス許可とユーザーのアクセス許可が必要です。

ヒント

ポータルでアクションを実行するアクセス許可がある場合は、API でアクションを実行するアクセス許可があります。 ロールとアクセス許可の詳細については、「[グローバル ロールを使用してMicrosoft DefenderへのアクセスMicrosoft Entra管理](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)する」を参照してください。

### アプリを作成する

1. [Azure](https://portal.azure.com)にサインインします。
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Azure portalの [管理] ウィンドウの [新しい登録] オプション]
3. フォームで、アプリケーションの名前を選択し、リダイレクト URI の次の情報を入力し、[ **登録**] を選択します。

    [Image: Azure portalのアプリケーション登録ウィンドウ]

    - **アプリケーションの種類:** パブリック クライアント
    - **リダイレクト URI:**https://portal.azure.com
4. アプリケーション ページで、[**API のアクセス許可**]&gt;、[**アクセス許可の追加**&gt;**AP organizationで使用する API**&gt;**「Microsoft Threat Protection**」と入力し、[**Microsoft Threat Protection**] を選択します。 アプリがMicrosoft Defender XDRにアクセスできるようになりました。

    ヒント

    *Microsoft Threat Protection* は、Microsoft Defender XDRの以前の名前であり、元の一覧には表示されません。 テキスト ボックスに名前を書き込んで表示する必要があります。

    [Image: Microsoft Defender ポータルのorganizationの API ペイン]

    - [ **委任されたアクセス許可]** を選択します。 シナリオに関連するアクセス許可 ( **Incident.Read** など) を選択し、[ **アクセス許可の追加**] を選択します。

        [Image: Microsoft Defender ポータルの [委任されたアクセス許可] ウィンドウ]

    注:

    シナリオに関連するアクセス許可を選択する必要があります。 *すべてのインシデントの読み取り* は単なる例です。 必要なアクセス許可を決定するには、呼び出す API の **[アクセス許可** ] セクションを参照してください。

    たとえば、 [高度なクエリを実行するには、\[高度なクエリ](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting)の実行] アクセス許可を選択します。 [デバイスを分離](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/isolate-machine)するには、"マシンの分離" アクセス許可を選択します。
5. [ **管理者の同意の付与] を選択します**。 アクセス許可を追加するたびに、[管理者の同意を **付与** する] を選択して有効にする必要があります。

    [Image: Microsoft Defender ポータルの管理者の同意許可ウィンドウ]
6. アプリケーション ID とテナント ID を安全な場所に記録します。 これらは、アプリケーション ページの **[概要** ] の下に表示されます。

    [Image: Microsoft Defender ポータルの [概要] ウィンドウ]

### アクセス トークンを取得する

Microsoft Entra トークンの詳細については、[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)を参照してください。

#### PowerShell を使用してユーザーの代わりにアクセス トークンを取得する

MSAL.PS ライブラリを使用して、委任されたアクセス許可を持つアクセス トークンを取得します。 次のコマンドを実行して、ユーザーの代わりにアクセス トークンを取得します。

```PowerShell
Install-Module -Name MSAL.PS # Install the MSAL.PS module from PowerShell Gallery

$TenantId = " " # Paste your directory (tenant) ID here.
$AppClientId="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx" # Paste your application (client) ID here.

$MsalParams = @{
   ClientId = $AppClientId
   TenantId = $TenantId
   Scopes   = 'https://graph.microsoft.com/User.Read.All','https://graph.microsoft.com/Files.ReadWrite','https://api.securitycenter.windows.com/AdvancedQuery.Read'
}

$MsalResponse = Get-MsalToken @MsalParams
$AccessToken  = $MsalResponse.AccessToken
 
$AccessToken # Display the token in PS console
```

### トークンを検証する

1. トークンをコピーして [JWT](https://jwt.ms) に貼り付けてデコードします。
2. デコードされたトークン内の *ロール* 要求に必要なアクセス許可が含まれていることを確認します。

次の図では、アプリから取得したデコードされたトークンを、 `Incidents.Read.All`、 `Incidents.ReadWrite.All`、 `AdvancedHunting.Read.All` のアクセス許可で確認できます。

[Image: Microsoft Defender ポータルの [デコードされたトークン] ウィンドウの [アクセス許可] セクション]

### トークンを使用して Microsoft Defender API にアクセスする

1. 使用する API (インシデント、または高度なハンティング) を選択します。 詳細については、「[サポートされているMicrosoft Defender API」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-supported)参照してください。
2. 送信しようとしている http 要求で、承認ヘッダーを `"Bearer" <token>` に設定し、 *Bearer* を承認スキームに、 *トークン* を検証済みトークンに設定します。
3. トークンは 1 時間以内に期限切れになります。 この間、同じトークンを使用して複数の要求を送信できます。

次の例は、 **C# を使用して**インシデントの一覧を取得する要求を送信する方法を示しています。

```C
    var httpClient = new HttpClient();
    var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/incidents");

    request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);

    var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-create-app-web"} -->
## ユーザーなしでMicrosoft Defender XDRにアクセスするアプリを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: ユーザーなしでMicrosoft Defender XDRにアクセスするアプリを作成する方法について説明します。

重要

一部の情報は、リリース前の製品に関連しており、一般提供前に大幅に変更される可能性があります。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

デーモンやバックグラウンド サービスを作成する場合など、ユーザーが定義されていないMicrosoft Defenderにプログラムでアクセスするためのアプリケーションを作成します。

1 人以上のユーザーに代わってMicrosoft Defenderにプログラムでアクセスする必要がある場合は、「ユーザーの[代わりに Microsoft Defender API にアクセスするアプリを作成](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-user-context)する」および「[Microsoft Defender API へのパートナー アクセス権を持つアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access)」を参照してください。 必要なアクセスの種類がわからない場合は、「 [概要](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)」を参照してください。

Microsoft Defenderは、一連のプログラム API を使用して、そのデータとアクションの多くを公開します。 これらの API は、ワークフローを自動化し、Microsoft Defenderの機能を利用するのに役立ちます。 この API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、これらの API を使用するには、次の手順を実行する必要があります。

- Microsoft Entra アプリケーションを作成します。
- このアプリケーションを使用してアクセス トークンを取得します。
- トークンを使用して API Microsoft Defenderアクセスします。

この記事では、次の方法について説明します。

- Microsoft Entra アプリケーションを作成する
- Microsoft Defenderへのアクセス トークンを取得する
- トークンを検証します。

### アプリを作成する

1. [Azure](https://portal.azure.com)にサインインします。
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Microsoft Defender ポータルの [新しい登録] タブ]
3. フォームで、アプリケーションの名前を選択し、[ **登録**] を選択します。
4. アプリケーション ページで、[**API のアクセス許可**]&gt;、[**アクセス許可の追加**&gt;**AP organizationで使用する API**&gt;**「Microsoft Threat Protection**」と入力し、[**Microsoft Threat Protection**] を選択します。 アプリがMicrosoft Defender XDRにアクセスできるようになりました。

    アプリがMicrosoft Defenderにアクセスできるようになりました。

    ヒント

    *Microsoft Threat Protection* は、Microsoft Defender XDRの以前の名前であり、元の一覧には表示されません。 テキスト ボックスに名前を書き込んで表示する必要があります。

    [Image: Microsoft Defender ポータルの [organizationの API の使用状況] タブ]
5. [**アプリケーションのアクセス許可**] を選択します。 シナリオに関連するアクセス許可 ( **Incident.Read.All** など) を選択し、[ **アクセス許可の追加**] を選択します。

    [Image: Microsoft Defender ポータルの [アプリケーションのアクセス許可] ウィンドウ]

    注:

    シナリオに関連するアクセス許可を選択する必要があります。 *すべてのインシデントの読み取り* は単なる例です。 必要なアクセス許可を決定するには、呼び出す API の **[アクセス許可]** セクションをチェックします。

    たとえば、 [高度なクエリを実行するには、\[高度なクエリ](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting)の実行] アクセス許可を選択します。 [デバイスを分離](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/isolate-machine)するには、"マシンの分離" アクセス許可を選択します。
6. [ **管理者の同意の付与] を選択します**。 アクセス許可を追加するたびに、[管理者の同意を **付与** する] を選択して有効にする必要があります。

    [Image: Microsoft Defender ポータルの同意許可関連ウィンドウ]
7. アプリケーションにシークレットを追加するには、[ **証明書 & シークレット**] を選択し、シークレットに説明を追加してから、[ **追加**] を選択します。

    ヒント

    [ **追加**] を選択した後、[ **生成されたシークレット値のコピー**] を選択します。 脱退後にシークレット値を取得することはできません。

    [Image: Microsoft Defender ポータルの [アプリの作成] ウィンドウ]
8. アプリケーション ID とテナント ID を安全な場所に記録します。 これらは、アプリケーション ページの **[概要** ] の下に表示されます。

    [Image: Microsoft Defender ポータルの [概要] ウィンドウ]
9. **Microsoft Defender パートナーのみ**: Microsoft Defender XDR API を介したパートナー アクセスに[関する次の手順に従い](https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access)、アプリをマルチテナントに設定して、管理者の同意を受けたらすべてのテナントで使用できるようにします。 パートナー アクセスはサード パーティ製アプリに **必要** です。たとえば、複数の顧客のテナントで実行することを目的としたアプリを作成する場合などです。 テナントでのみ実行するサービスを作成する場合 、独自のデータとのみ対話する独自の用途のアプリケーションなど、 **必須ではありません** 。 アプリをマルチテナントに設定するには:

    - **[認証]** に移動し、[https://portal.azure.com] としてを追加します。
    - ページの下部にある [ **サポートされているアカウントの種類**] で、マルチテナント アプリ **に対する任意の組織ディレクトリ アプリケーションの同意にある [アカウント** ] を選択します。

    アプリケーションはユーザーに代わってMicrosoft Defender XDRと対話するため、アプリケーションを使用するすべてのテナントに対して承認する必要があります。

    各テナントの Active Directory 管理者は、同意リンクを選択してアプリを承認する必要があります。

    同意リンクの構造は次のとおりです。

    ```http
    https://login.microsoftonline.com/common/oauth2/authorize?prompt=consent&client_id=<00000000-0000-0000-0000-000000000000>&response_type=code&sso_reload=true
    ```

    `00000000-0000-0000-0000-000000000000`数字は、アプリケーション ID に置き換える必要があります。

**完了!** アプリケーションが正常に登録されました。 トークンの取得と検証については、次の例を参照してください。

### アクセス トークンを取得する

Microsoft Entra トークンの詳細については、[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)を参照してください。

重要

このセクションの例では、テスト目的でシークレット値を貼り付けることをお勧めしますが、運用環境で実行されているアプリケーションに **シークレットをハードコーディングしないでください** 。 サード パーティは、シークレットを使用してリソースにアクセスできます。 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/about-keys-secrets-certificates)を使用して、アプリのシークレットを安全に保つことができます。 アプリを保護する方法の実際の例については、「[Azure Key Vaultを使用してサーバー アプリのシークレットを管理する](https://learn.microsoft.com/ja-jp/training/modules/manage-secrets-with-azure-key-vault/)」を参照してください。

#### PowerShell を使用してアクセス トークンを取得する

```PowerShell
# This code gets the application context token and saves it to a file named "Latest-token.txt" under the current directory.

$tenantId = '' # Paste your directory (tenant) ID here
$clientId = '' # Paste your application (client) ID here
$appSecret = '' # Paste your own app secret here to test, then store it in a safe place, such as the Azure Key Vault!

$resourceAppIdUri = 'https://api.security.microsoft.com'
$oAuthUri = "https://login.windows.net/$tenantId/oauth2/token"

$authBody = [Ordered] @{
    resource = $resourceAppIdUri
    client_id = $clientId
    client_secret = $appSecret
    grant_type = 'client_credentials'
}

$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token

Out-File -FilePath "./Latest-token.txt" -InputObject $token

return $token
```

#### C を使用してアクセス トークンを取得する#

注:

次のコードは、Nuget Microsoft.Identity.Client 3.19.8 でテストされました。

重要

[Microsoft.IdentityModel.Clients.ActiveDirectory](https://www.nuget.org/packages/Microsoft.IdentityModel.Clients.ActiveDirectory) NuGet パッケージとAzure AD Authentication ライブラリ (ADAL) は非推奨となりました。 2020 年 6 月 30 日以降、新機能は追加されませんでした。 アップグレードすることを強くお勧めします。詳細については、 [移行ガイド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-migration) を参照してください。

1. 新しいコンソール アプリケーションを作成します。
2. NuGet [Microsoft.Identity.Client をインストールします](https://www.nuget.org/packages/Microsoft.Identity.Client/)。
3. 次の行を追加します。

    ```C
    using Microsoft.Identity.Client;
    ```
4. 次のコードをコピーしてアプリに貼り付けます ( `tenantId`、 `clientId`、 `appSecret`の 3 つの変数を更新することを忘れないでください)。

    ```C
    csharp
    string tenantId = "00000000-0000-0000-0000-000000000000"; // Paste your own tenant ID here
    string appId = "11111111-1111-1111-1111-111111111111"; // Paste your own app ID here
    string appSecret = "22222222-2222-2222-2222-222222222222"; // Paste your own app secret here for a test, and then store it in a safe place! 
    const string authority = https://login.microsoftonline.com;
    const string audience = https://api.securitycenter.microsoft.com;
    
    IConfidentialClientApplication myApp = ConfidentialClientApplicationBuilder.Create(appId).WithClientSecret(appSecret).WithAuthority($"{authority}/{tenantId}").Build();
    
    List<string> scopes = new List<string>() { $"{audience}/.default" };
    
    AuthenticationResult authResult = myApp.AcquireTokenForClient(scopes).ExecuteAsync().GetAwaiter().GetResult();
    
    string token = authResult.AccessToken;
    ```

#### Python を使用してアクセス トークンを取得する

```Python
import json
import urllib.request
import urllib.parse

tenantId = '' # Paste your directory (tenant) ID here
clientId = '' # Paste your application (client) ID here
appSecret = '' # Paste your own app secret here to test, then store it in a safe place, such as the Azure Key Vault!

url = "https://login.windows.net/%s/oauth2/token" % (tenantId)

resourceAppIdUri = 'https://api.security.microsoft.com'

body = {
    'resource' : resourceAppIdUri,
    'client_id' : clientId,
    'client_secret' : appSecret,
    'grant_type' : 'client_credentials'
}

data = urllib.parse.urlencode(body).encode("utf-8")

req = urllib.request.Request(url, data)
response = urllib.request.urlopen(req)
jsonResponse = json.loads(response.read())
aadToken = jsonResponse["access_token"]
```

#### curl を使用してアクセス トークンを取得する

注:

Curl は、バージョン 1803 以降のWindows 10にプレインストールされています。 他のバージョンの Windows の場合は、 [公式の curl Web サイト](https://curl.haxx.se/windows/)から直接ツールをダウンロードしてインストールします。

1. コマンド プロンプトを開き、CLIENT\_IDを Azure アプリケーション ID に設定します。
2. CLIENT\_SECRETを Azure アプリケーション シークレットに設定します。
3. TENANT\_IDを、アプリを使用してMicrosoft Defenderにアクセスする顧客のAzureテナント ID に設定します。
4. 次のコマンドを実行します。

    ```bash
    curl -i -X POST -H "Content-Type:application/x-www-form-urlencoded" -d "grant_type=client_credentials" -d "client_id=%CLIENT_ID%" -d "scope=https://api.security.microsoft.com/.default" -d "client_secret=%CLIENT_SECRET%" "https://login.microsoftonline.com/%TENANT_ID%/oauth2/v2.0/token" -k
    ```

    成功応答は、次のようになります。

    ```bash
    {"token_type":"Bearer","expires_in":3599,"ext_expires_in":0,"access_token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIn <truncated> aWReH7P0s0tjTBX8wGWqJUdDA"}
    ```

### トークンを検証する

1. トークンをコピーして [JSON Web トークン検証コントロール Web サイト JWT](https://jwt.ms) に貼り付けてデコードします。
2. デコードされたトークン内の *ロール* 要求に必要なアクセス許可が含まれていることを確認します。

    次の図では、アプリから取得したデコードされたトークンを、 `Incidents.Read.All`、 `Incidents.ReadWrite.All`、 `AdvancedHunting.Read.All` のアクセス許可で確認できます。

    [Image: Microsoft Defender ポータルの [デコードされたトークン] ウィンドウ]

### トークンを使用してMicrosoft Defender XDR API にアクセスする

1. 使用する API (インシデント、または高度なハンティング) を選択します。 詳細については、「[サポートされているMicrosoft Defender API」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-supported)参照してください。
2. 送信しようとしている HTTP ベースの要求で、承認ヘッダーを `"Bearer" <token>` に設定し、 *ベアラー* を承認スキームに、 *トークン* を検証済みトークンに設定します。
3. トークンの有効期限は 1 時間以内です。 この間、同じトークンを使用して複数の要求を送信できます。

次の例は、 **C# を使用して**インシデントの一覧を取得する要求を送信する方法を示しています。

```C
    var httpClient = new HttpClient();
    var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/incidents");

    request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);

    var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-error-codes"} -->
## 一般的なMicrosoft Defender XDR REST API エラー コード - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-error-codes
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: XDRREST API の一般的なMicrosoft Defenderエラー コードについて説明します。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

エラー コードは、任意のMicrosoft Defender API に対する操作によって返されます。 すべてのエラー応答にエラー メッセージが含まれており、問題の解決に役立ちます。 テーブル セクションのエラー メッセージ列には、いくつかのサンプル メッセージが用意されています。 実際のメッセージの内容は、応答をトリガーした要因によって異なります。 変数の内容は、次の表の山かっこ (`< >`) で示されます。

### エラー コード

| エラー コード | HTTP ステータス コード | メッセージ |
| --- | --- | --- |
| BadRequest | BadRequest (400) | 一般的な不適切な要求エラー メッセージ。 |
| ODataError | BadRequest (400) | OData URI クエリが無効 &lt;特定のエラーが指定されています&gt;。 |
| InvalidInput | BadRequest (400) | 無効な入力 &lt;無効な入力&gt;。 |
| InvalidRequestBody | BadRequest (400) | 要求本文が無効です。 |
| InvalidHashValue | BadRequest (400) | ハッシュ値 &lt;無効なハッシュ&gt; が無効です。 |
| InvalidDomainName | BadRequest (400) | ドメイン名 &lt;無効なドメイン&gt; が無効です。 |
| InvalidIpAddress | BadRequest (400) | IP アドレス &lt;無効な IP&gt; が無効です。 |
| InvalidUrl | BadRequest (400) | URL &lt;無効な URL&gt; が無効です。 |
| MaximumBatchSizeExceeded | BadRequest (400) | 最大バッチ サイズを超えました。 受信済み: 受信したバッチ サイズ&lt;&gt;許可: {batch size allowed}。 |
| MissingRequiredParameter | BadRequest (400) | パラメーター &lt;不足しているパラメーター&gt; がありません。 |
| OsPlatformNotSupported | BadRequest (400) | OS プラットフォーム &lt;クライアント OS プラットフォーム&gt; はこのアクションではサポートされていません。 |
| ClientVersionNotSupported | BadRequest (400) | &lt;要求されたアクション&gt; は、クライアント バージョン &lt;サポートされているクライアント バージョン&gt; 以降でサポートされます。 |
| 権限がありません (Unauthorized) | 未承認 (401) | 権限がありません (Unauthorized) *このエラーは通常、無効な承認ヘッダーまたは期限切れの承認ヘッダーが原因で発生します。* |
| 禁止されています | 禁止 (403) | 禁止されています *このエラーは、有効なトークンで発生する可能性がありますが、アクションのアクセス許可が不十分*です。 |
| DisabledFeature | 禁止 (403) | テナント機能が有効になっていません。 |
| DisallowedOperation | 禁止 (403) | &lt;許可されていない操作と理由&gt;。 |
| NotFound | 見つかりません (404) | 一般的な見つからないエラー メッセージ。 |
| ResourceNotFound | 見つかりません (404) | リソース &lt;要求されたリソース&gt; が見つかりませんでした。 |
| InternalServerError | 内部サーバー エラー (500) | *エラー メッセージがない場合は、操作を再試行してください。 解決されない場合は[、Microsoft にお問い合わせください](https://learn.microsoft.com/ja-jp/Microsoft-365/admin/get-help-support)。* |

### 例

```json
{
    "error": {
        "code": "ResourceNotFound",
        "message": "Machine 123123123 was not found",
        "target": "43f4cb08-8fac-4b65-9db1-745c2ae65f3a"
    }
}
```

```json
{
    "error": {
        "code": "InvalidRequestBody",
        "message": "Request body is incorrect",
        "target": "1fa66c0f-18bd-4133-b378-36d76f3a2ba0"
    }
}
```

### 本文パラメーター

重要

本文パラメーターでは、大文字と小文字が区別されます。

*InvalidRequestBody* または *MissingRequiredParameter* エラーが発生した場合は、入力ミスが原因である可能性があります。 API ドキュメントを確認し、送信されたパラメーターが関連する例と一致することをチェックします。

### 追跡 ID

各エラー応答には、追跡用の一意の ID パラメーターが含まれています。 このパラメーターのプロパティ名は *target です*。 エラーについて Microsoft に問い合わせる場合は、追跡 ID を添付すると、Microsoft が問題の根本原因を見つけるのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-get-incident"} -->
## インシデント API を取得する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-get-incident
- Service: defender-xdr
- Article date: 2025-04-15
- Summary: インシデントの取得 API を使用して、Microsoft Defender XDRで 1 つのインシデントを取得する方法について説明します。

注:

米国政府機関のお客様の場合は、[米国政府機関のお客様向けのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#api)に記載されている URI を使用します。

ヒント

パフォーマンスを向上させるには、api.security.microsoft.com を使用する代わりに、位置情報に近いサーバーを使用します。

- us.api.security.microsoft.com
- eu.api.security.microsoft.com
- uk.api.security.microsoft.com
- au.api.security.microsoft.com
- swa.api.security.microsoft.com
- ina.api.security.microsoft.com
- aea.api.security.microsoft.com

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

### API の説明

ID で特定のインシデントを取得します

### 制限事項

1. この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Incident.Read.All | `Read all Incidents` |
| アプリケーション | Incident.ReadWrite.All | `Read and write all Incidents` |
| 委任 (職場または学校のアカウント) | Incident.Read | `Read Incidents` |
| 委任 (職場または学校のアカウント) | Incident.ReadWrite | `Read and write Incidents` |

注:

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールのアクセス許可を持っている必要があります。 `View Data`
- 応答には、ユーザーが公開されているインシデントのみが含まれます

### HTTP 要求

```console
GET .../api/incidents/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは `200 OK`と、応答本文のインシデント エンティティを返します。 指定した ID を持つインシデントが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/incidents/{id}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-hello-world"} -->
## MICROSOFT DEFENDER XDR REST API のHello World - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-hello-world
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: アプリを作成し、トークンを使用してMicrosoft Defender XDR API にアクセスする方法について説明します

重要

一部の情報は、リリース前の製品に関連しており、一般提供前に大幅に変更される可能性があります。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 単純な PowerShell スクリプトを使用してインシデントを取得する

このプロジェクトを完了するには、5 分から 10 分かかります。 今回の見積もりには、アプリケーションの登録と、PowerShell サンプル スクリプトからのコードの適用が含まれます。

#### Microsoft Entra IDでアプリを登録する

1. [Azure](https://portal.azure.com)にサインインします。
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Microsoft Defender ポータルの [新しい登録] セクション]
3. 登録フォームで、アプリケーションの名前を選択し、[ **登録**] を選択します。 リダイレクト URI の選択は省略可能です。 この例を完了するために必要な操作はありません。
4. アプリケーション ページで、[**API のアクセス許可**]&gt;、[**アクセス許可の追加**&gt;**AP organizationで使用する API**&gt;**「Microsoft Threat Protection**」と入力し、[**Microsoft Threat Protection**] を選択します。 アプリがMicrosoft Defender XDRにアクセスできるようになりました。

    ヒント

    *Microsoft Threat Protection* は、Microsoft Defender XDRの以前の名前であり、元の一覧には表示されません。 テキスト ボックスに名前を書き込んで表示する必要があります。 [Image: Microsoft Defender ポータルでの API の使用状況のセクション]

    - [ **アプリケーションのアクセス許可**&gt;**Incident.Read.All** ] を選択し、[ **アクセス許可の追加]** を選択します。

        [Image: Microsoft Defender ポータルのアプリケーションのアクセス許可ウィンドウ]
5. [ **管理者の同意の付与] を選択します**。 アクセス許可を追加するたびに、[管理者の同意を **付与** する] を選択して有効にする必要があります。

    [Image: Microsoft Defender ポータルの [管理者の同意の付与] セクション]
6. アプリケーションにシークレットを追加します。 [ **証明書 & シークレット**] を選択し、シークレットに説明を追加してから、[ **追加**] を選択します。

    ヒント

    [ **追加**] を選択した後、[ **生成されたシークレット値のコピー**] を選択します。 脱退後にシークレット値を取得することはできません。

    [Image: Microsoft Defender ポータルの [シークレットの追加] セクション]
7. アプリケーション ID とテナント ID を安全な場所に記録します。 これらは、アプリケーション ページの **[概要** ] の下に表示されます。

    [Image: Microsoft Defender ポータルの [概要] セクション]

#### アプリを使用してトークンを取得し、トークンを使用して API にアクセスする

Microsoft Entra トークンの詳細については、[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)を参照してください。

重要

このデモ アプリの例では、テスト目的でシークレット値を貼り付けることをお勧めしますが、運用環境で実行されているアプリケーションに **シークレットをハードコーディングしないでください** 。 サード パーティは、シークレットを使用してリソースにアクセスできます。 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/about-keys-secrets-certificates)を使用して、アプリのシークレットを安全に保つことができます。 アプリを保護する方法の実際の例については、「[Azure Key Vaultを使用してサーバー アプリのシークレットを管理する](https://learn.microsoft.com/ja-jp/training/modules/manage-secrets-with-azure-key-vault/)」を参照してください。

1. 次のスクリプトをコピーし、お気に入りのテキスト エディターに貼り付けます。 **Get-Token.ps1**として保存します。 PowerShell ISE でそのままコードを実行することもできますが、次のセクションでインシデントフェッチ スクリプトを使用するときにもう一度実行する必要があるため、保存する必要があります。

    このスクリプトはトークンを生成し、名前の下の作業フォルダーに *Latest-token.txt*保存します。

    ```PowerShell
    # This script gets the app context token and saves it to a file named "Latest-token.txt" under the current directory.
    # Paste in your tenant ID, client ID and app secret (App key).
    
    $tenantId = '' # Paste your directory (tenant) ID here
    $clientId = '' # Paste your application (client) ID here
    $appSecret = '' # # Paste your own app secret here to test, then store it in a safe place!
    
    $resourceAppIdUri = 'https://api.security.microsoft.com'
    $oAuthUri = "https://login.windows.net/$tenantId/oauth2/token"
    $authBody = [Ordered] @{
      resource = $resourceAppIdUri
      client_id = $clientId
      client_secret = $appSecret
      grant_type = 'client_credentials'
    }
    $authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
    $token = $authResponse.access_token
    Out-File -FilePath "./Latest-token.txt" -InputObject $token
    return $token
    ```

##### トークンを検証する

1. 受け取ったトークンをコピーして [JWT](https://jwt.ms) に貼り付けてデコードします。
2. *JWT* は *JSON Web トークン*を表します。 デコードされたトークンには、JSON 形式の項目または要求がいくつか含まれています。 デコードされたトークン内の *ロール* 要求に必要なアクセス許可が含まれていることを確認します。

    次の図では、アプリから取得したデコードされたトークンを、 `Incidents.Read.All`、 `Incidents.ReadWrite.All`、 `AdvancedHunting.Read.All` のアクセス許可で確認できます。

    [Image: Microsoft Defender ポータルの [デコードされたトークン] セクション]

#### 最近のインシデントの一覧を取得する

次のスクリプトでは ** 、Get-Token.ps1** を使用して API にアクセスします。 次に、過去 48 時間以内に最後に更新されたインシデントの一覧を取得し、その一覧を JSON ファイルとして保存します。

重要

このスクリプトは、Get-Token.ps1保存したのと同じフォルダー ** に **保存します。

```PowerShell
# This script returns incidents last updated within the past 48 hours.

$token = ./Get-Token.ps1

# Get incidents from the past 48 hours.
# The script may appear to fail if you don't have any incidents in that time frame.
$dateTime = (Get-Date).ToUniversalTime().AddHours(-48).ToString("o")

# This URL contains the type of query and the time filter we created above.
# Note that `$filter` does not refer to a local variable in our script --
# it's actually an OData operator and part of the API's syntax.
$url = "https://api.security.microsoft.com/api/incidents`?`$filter=lastUpdateTime+ge+$dateTime"

# Set the webrequest headers
$headers = @{
    'Content-Type' = 'application/json'
    'Accept' = 'application/json'
    'Authorization' = "Bearer $token"
}

# Send the request and get the results.
$response = Invoke-WebRequest -Method Get -Uri $url -Headers $headers -ErrorAction Stop

# Extract the incidents from the results.
$incidents =  ($response | ConvertFrom-Json).value | ConvertTo-Json -Depth 99

# Get a string containing the execution time. We concatenate that string to the name 
# of the output file to avoid overwriting the file on consecutive runs of the script.
$dateTimeForFileName = Get-Date -Format o | foreach {$_ -replace ":", "."}

# Save the result as json
$outputJsonPath = "./Latest Incidents $dateTimeForFileName.json"

Out-File -FilePath $outputJsonPath -InputObject $incidents
```

これで完了です。 これで次の操作が正常に完了しました。

- アプリケーションを作成して登録しました。
- そのアプリケーションにアラートを読み取るためのアクセス許可を付与しました。
- API に接続されています。
- PowerShell スクリプトを使用して、過去 48 時間以内に更新されたインシデントを返しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-incident"} -->
## インシデント API とインシデント リソースの種類をMicrosoft Defender XDRする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-incident
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: Microsoft Defender XDRの Incidents リソースの種類のメソッドとプロパティについて説明します。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview?view=graph-rest-1.0&preserve-view=true)。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

[インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)は、攻撃の説明に役立つ関連アラートのコレクションです。 組織内のさまざまなエンティティからのイベントは、Microsoft Defenderによって自動的に集計されます。 incidents API を使用して、organizationのインシデントと関連するアラートにプログラムでアクセスできます。

### クォータとリソース割り当て

1 分あたり最大 50 通話または 1 時間あたり 1,500 回の通話を要求できます。 各メソッドには、独自のクォータもあります。 メソッド固有のクォータの詳細については、使用するメソッドのそれぞれの記事を参照してください。

`429` HTTP 応答コードは、送信された要求の数または割り当てられた実行時間によって、クォータに達したことを示します。 応答本文には、到達したクォータがリセットされるまでの時間が含まれます。

### アクセス許可

incidents API には、そのメソッドごとにさまざまな種類のアクセス許可が必要です。 必要なアクセス許可の詳細については、それぞれのメソッドの記事を参照してください。

### メソッド

| メソッド | 戻り値の型 | 説明 |
| --- | --- | --- |
| [インシデントをリストする](https://learn.microsoft.com/ja-jp/defender-xdr/api-list-incidents) | [インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) 一覧 | インシデントの一覧を取得します。 |
| [インシデントを更新する](https://learn.microsoft.com/ja-jp/defender-xdr/api-update-incidents) | [インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) | 特定のインシデントを更新します。 |
| [インシデントを取得する](https://learn.microsoft.com/ja-jp/defender-xdr/api-get-incident) | [インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) | 1 つのインシデントを取得します。 |

### 要求本文、応答、および例

要求を作成する方法や応答を解析する方法の詳細と実際の例については、それぞれのメソッド記事を参照してください。

### 共通プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| incidentId | long | インシデントの一意の ID。 |
| redirectIncidentId | null 許容 long | 現在のインシデントがマージされたインシデント ID。 |
| incidentName | 文字列 | インシデントの名前。 |
| createdTime | DateTimeOffset | インシデントが作成された日時 (UTC)。 |
| lastUpdateTime | DateTimeOffset | 事件が最後に更新された日時(UTC時刻)です。 このプロパティを使って、作成後に変更されたインシデントを特定しましょう。 |
| assignedTo | 文字列 | インシデントの所有者。 |
| severity | 列挙 | 事件の深刻さ。 使用可能な値は、 `UnSpecified`、 `Informational`、 `Low`、 `Medium`、および `High`です。 警報が追加されたり削除されたりすると、深刻度は変化することがあります。 インシデントリソースは重大度変更の履歴を提供していません。 |
| 状態 | 列挙 | インシデントの現在の状態を指定します。 可能な値は、`Active`、`InProgress`、`Resolved`、および `Redirected` です。 |
| classification | 列挙 | インシデントの仕様。 使用可能な値は、 `TruePositive`、 `Informational, expected activity`、および `FalsePositive`です。 |
| 決定 | 列挙 | インシデントの決定を指定します。 <br>分類ごとに考えられる決定値は次のとおりです。 <br>- **真正**: `Multistage attack` (MultiStagedAttack)、 `Malicious user activity` (MaliciousUserActivity)、 `Compromised account` (CompromisedUser) - パブリック API の列挙型名を適宜、 `Malware` (マルウェア)、 `Phishing` (フィッシング)、 `Unwanted software` (UnwantedSoftware)、 `Other` (その他) に変更することを検討してください。<br>- **情報提供、期待されるアクティビティ:**`Security test` (SecurityTesting)、 `Line-of-business application` (LineOfBusinessApplication)、 `Confirmed activity` (ConfirmedUserActivity) - それに応じてパブリック API の列挙型名を変更し、 `Other` (その他) を検討してください。<br>- **誤検知:**`Not malicious` (クリーン) - パブリック API の列挙名を適宜、 `Not enough data to validate` (InsufficientData)、 `Other` (その他) に変更することを検討してください。 |
| tags | 文字列リスト | インシデント タグの一覧 (customTags のみ)。 |
| comments | インシデント コメントの一覧 | Incident Comment オブジェクトには、コメント文字列、createdBy 文字列、createTime 日付時刻が含まれます。 |
| アラート | アラート リスト | 関連するアラートの一覧。 インシデントの [一覧表示](https://learn.microsoft.com/ja-jp/defender-xdr/api-list-incidents) API ドキュメントの例を参照してください。 |

注:

2022 年 8 月 29 日頃、以前にサポートされていたアラート判定値 (`Apt` と `SecurityPersonnel`) は非推奨となり、API を介して使用できなくなります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-list-incidents"} -->
## Microsoft Defender XDRでインシデント API を一覧表示する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-list-incidents
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: Microsoft Defender XDRでインシデント API を一覧表示する方法について説明します

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

list incidents API を使用すると、インシデントを並べ替えて、情報に基づいたサイバーセキュリティ対応を作成できます。 環境保持ポリシーで指定した時間範囲内で、ネットワーク上でフラグが設定されたインシデントのコレクションを公開します。 最新のインシデントが一覧の上部に表示されます。 各インシデントには、関連するアラートとその関連エンティティの配列が含まれています。

API では、次の **OData** 演算子がサポートされています。

- `$filter``lastUpdateTime`、`createdTime`、`status`、および `assignedTo` プロパティ
- `$top`の最大値は **100 です**。
- `$skip`

インシデントのプロパティ(重大度を含む)は、インシデントが作成された後に変化することがあります。 更新を検出するには、 `lastUpdateTime` プロパティを使ってポーリングを行い、現在の値とアプリケーションが保持している値を比較してください。 このエンドポイントはサーバー側の重大度フィルタリングをサポートしていないため、更新されたインシデントを取得した後に深刻度を評価してください。

### 制限事項

1. 最大ページ サイズは **100 インシデントです**。
2. 要求の最大レートは **、1 分あたり 50 呼び出** しと **1 時間あたり 1500 呼び出しです**。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、[アクセスMicrosoft Defender API](https://learn.microsoft.com/ja-jp/defender-xdr/api-access) に関するページを参照してください

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Incident.Read.All | すべてのインシデントの読み取り |
| アプリケーション | Incident.ReadWrite.All | すべてのインシデントの読み取りと書き込み |
| 委任 (職場または学校のアカウント) | Incident.Read | インシデントの読み取り |
| 委任 (職場または学校のアカウント) | Incident.ReadWrite | インシデントの読み取りと書き込み |

注:

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、ポータルでインシデントの表示アクセス許可を持っている必要があります。
- 応答には、ユーザーが公開されているインシデントのみが含まれます。

### HTTP 要求

```HTTP
GET /api/incidents
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須** |

### 要求本文

なし。

### 応答

成功した場合、このメソッドは `200 OK`と応答本文の [インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) の一覧を返します。

### スキーマ マッピング

#### インシデント メタデータ

| フィールド名 | 説明 | 値の例 |
| --- | --- | --- |
| incidentId | インシデントを表す一意の識別子 | 924565 |
| redirectIncidentId | インシデント処理ロジックの一部として、インシデントが別のインシデントとグループ化されている場合にのみ設定されます。 | 924569 |
| incidentName | すべてのインシデントで使用できる文字列値。 | ランサムウェアのアクティビティ |
| createdTime | インシデントが最初に作成された時刻。 | 2020-09-06T14:46:57.073333Z |
| lastUpdateTime | バックエンドでインシデントが最後に更新された時刻。 <br> このフィールドは、インシデントが取得される時間の範囲に対して要求パラメーターを設定するときに使用できます。 | 2020-09-06T14:46:57.29Z |
| assignedTo | インシデントの所有者。所有者が割り当てられていない場合は *null* 。 | secop2@contoso.com |
| classification | インシデントの仕様。 プロパティの値は*、Unknown*、*FalsePositive*、*TruePositive* です。 | 不明 |
| 決定 | インシデントの決定を指定します。 プロパティの値は、 *NotAvailable*、 *Apt*、 *Malware*、 *SecurityPersonnel*、 *SecurityTesting*、 *UnwantedSoftware*、 *Other* | NotAvailable |
| detectionSource | 検出元を指定します。 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 状態 | インシデントを分類します ( *[アクティブ]* または *[解決済み*])。 インシデントへの対応を整理して管理するのに役立ちます。 | アクティブ |
| severity | 資産に与える可能性のある影響を示します。 重大度が高いほど、影響が大きくなります。 通常、より深刻な項目ほど即時の対応が必要です。 警報が追加されたり削除されたりすると、深刻度は変化することがあります。 <br> 次のいずれかの値: *Informational*、 *Low*、 *Medium*、 *High*。 | 中 |
| tags | インシデントに関連付けられたカスタム タグの配列。たとえば、一般的な特性を持つインシデントのグループにフラグを設定します。 | [] |
| comments | インシデントを管理するときに secops によって作成されたコメントの配列 (分類の選択に関する追加情報など)。 | [] |
| アラート | インシデントに関連するすべてのアラートと、重大度、アラートに関与したエンティティ、アラートのソースなどのその他の情報を含む配列。 | [] (以下のアラート フィールドの詳細を参照) |

#### アラート メタデータ

| フィールド名 | 説明 | 値の例 |
| --- | --- | --- |
| alertId | アラートを表す一意の識別子 | caD70CFEE2-1F54-32DB-9988-3A868A1EBFAC |
| incidentId | このアラートが関連付けられているインシデントを表す一意の識別子 | 924565 |
| serviceSource | Microsoft Defender for Endpoint、Microsoft Defender for Cloud Apps、Microsoft Defender for Identity、など、アラートが発生するサービスOffice 365のMicrosoft Defender。 | MicrosoftCloudAppSecurity |
| creationTime | アラートが最初に作成された時刻。 | 2020-09-06T14:46:55.7182276Z |
| lastUpdatedTime | バックエンドでアラートが最後に更新された時刻。 | 2020-09-06T14:46:57.2433333Z |
| resolvedTime | アラートが解決された時刻。 | 2020-09-10T05:22:59Z |
| firstActivity | アクティビティがバックエンドで更新されたことをアラートが最初に報告した時刻。 | 2020-09-04T05:22:59Z |
| title | 各アラートで使用できる文字列値を簡単に識別します。 | ランサムウェアのアクティビティ |
| 説明 | 各アラートを記述する文字列値。 | ユーザー Test User2 (testUser2@contoso.com) は、複数の拡張子を持つ 99 ファイルを操作し、一般的でない拡張子 *herunterladen* で終わる。 これは通常とは異なる数のファイル操作であり、ランサムウェア攻撃の可能性を示しています。 |
| カテゴリ | キル チェーンに沿って攻撃が進行した距離を視覚的および数値的に表示します。 [MITRE ATT&CK™ フレームワーク](https://attack.mitre.org/)に合わせて調整されます。 | 影響 |
| 状態 | アラートを分類します ( *新規*、 *アクティブ*、または *解決済み*)。 アラートへの応答を整理して管理するのに役立ちます。 | 新規 |
| severity | 資産に与える可能性のある影響を示します。 重大度が高いほど、影響が大きくなります。 通常、重大度が高い項目では、最も早い注意が必要です。次のいずれかの値: *Informational*、 *Low*、 *Medium*、 *High*。 | 中 |
| investigationId | このアラートによってトリガーされる自動調査 ID。 | 1234 |
| investigationState | 調査の現在の状態に関する情報。 次のいずれかの値: *Unknown*、*Terminated*、*SuccessfullyRemediated*、*Benign*、*Failed*、*PartiallyRemediated*、*Running*、*PendingApproval*、*PendingResource*、*PartiallyInvestigated*、*TerminatedByUser*、*TerminatedBySystem*、*Queued*、*InnerFailure*、*PreexistingAlert*、*UnsupportedOs、UnsupportedAlertType*、 *SuppressedAlert*。 | UnsupportedAlertType |
| classification | インシデントの仕様。 プロパティの値は*、Unknown*、*FalsePositive*、*TruePositive*、または *null です*。 | 不明 |
| 決定 | インシデントの決定を指定します。 プロパティの値は、*NotAvailable*、*Apt*、*Malware*、*SecurityPersonnel*、*SecurityTesting*、*UnwantedSoftware*、*Other* または *null です*。 | Apt |
| assignedTo | インシデントの所有者。所有者が割り当てられていない場合は *null* 。 | secop2@contoso.com |
| actorName | このアラートに関連付けられているアクティビティ グループ (存在する場合)。 | ホウ素 |
| threatFamilyName | このアラートに関連付けられている脅威ファミリ。 | null 値 |
| mitreTechniques | 攻撃手法は、 [MITRE ATT&CK](https://attack.mitre.org/)™ フレームワークに合わせて調整されています。 | [] |
| デバイス | インシデントに関連するアラートが送信されたすべてのデバイス。 | [] (以下のエンティティ フィールドの詳細を参照) |

#### デバイスの形式

| フィールド名 | 説明 | 値の例 |
| --- | --- | --- |
| DeviceId | Microsoft Defender for Endpointで指定されているデバイス ID。 | 24c222b0b60fe148eeece49ac83910cc6a7ef491 |
| aadDeviceId | [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/azure/active-directory/fundamentals/active-directory-whatis)で指定されているデバイス ID。 ドメインに参加しているデバイスでのみ使用できます。 | null 値 |
| deviceDnsName | デバイスの完全修飾ドメイン名。 | user5cx.middleeast.corp.contoso.com |
| osPlatform | デバイスが実行されている OS プラットフォーム。 | WindowsServer2016 |
| osBuild | デバイスが実行されている OS のビルド バージョン。 | 14393 |
| rbacGroupName | デバイスに関連付けられている [ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview) (RBAC) グループ。 | WDATP-Ring0 |
| firstSeen | デバイスが最初に表示された時刻。 | 2020-02-06T14:16:01.9330135Z |
| healthStatus | デバイスの正常性状態。 | アクティブ |
| riskScore | デバイスのリスク スコア。 | 高 |
| エンティティ | 特定のアラートの一部または関連として識別されたすべてのエンティティ。 | [] (以下のエンティティ フィールドの詳細を参照) |

#### エンティティ形式

| フィールド名 | 説明 | 値の例 |
| --- | --- | --- |
| Entitytype | 特定のアラートの一部または関連として識別されたエンティティ。プロパティの値は、*User*、*Ip*、*Url*、*File*、*Process*、*MailBox*、*MailMessage*、*MailCluster*、*Registry です*。 | User |
| sha1 | entityType が *File* の場合に使用できます。ファイルまたはプロセスに関連付けられているアラートのファイル ハッシュ。 | 5de839186691aa96ee2ca6d74f0a38fb8d1bd6dd |
| sha256 | entityType が *File* の場合に使用できます。ファイルまたはプロセスに関連付けられているアラートのファイル ハッシュ。 | 28cb017dfc99073aa1b47c1b30f413e3ce774c4991eb4158de50f9dbb36d8043 |
| fileName | entityType が *File* の場合に使用できます。ファイルまたはプロセスに関連付けられているアラートのファイル名 | Detector.UnitTests.dll |
| Filepath | entityType が *File* の場合に使用できます。ファイルまたはプロセスに関連付けられているアラートのファイル パス | C:\\agent\_work\_temp\Deploy\SYSTEM\2020-09-06 12\_14\_54\アウト |
| processId | entityType が *Process* の場合に使用できます。 | 24348 |
| processCommandLine | entityType が *Process* の場合に使用できます。 | "ファイルを Download\_1911150169.exe する準備ができました" |
| processCreationTime | entityType が *Process* の場合に使用できます。 | 2020-07-18T03:25:38.5269993Z |
| parentProcessId | entityType が *Process* の場合に使用できます。 | 16840 |
| parentProcessCreationTime | entityType が *Process* の場合に使用できます。 | 2020-07-18T02:12:32.8616797Z |
| ipAddress | entityType が *Ip* の場合に使用できます。 ネットワーク イベントに関連付けられたアラートの IP アドレス ( *悪意のあるネットワーク宛先への通信*など)。 | 62.216.203.204 |
| url | entityType が *Url* の場合に使用できます。 *悪意のあるネットワーク宛先への通信*など、ネットワーク イベントに関連付けられたアラートの URL。 | down.esales360.cn |
| accountName | entityType が *User* の場合に使用できます。 | testUser2 |
| domainName | entityType が *User* の場合に使用できます。 | europe.corp.contoso |
| userSid | entityType が *User* の場合に使用できます。 | S-1-5-21-1721254763-462695806-1538882281-4156657 |
| aadUserId | entityType が *User* の場合に使用できます。 | fc8f7484-f813-4db2-afab-bc1507913fb6 |
| userPrincipalName | entityType が *User*/*MailBox*/*MailMessage の*場合に使用できます。 | testUser2@contoso.com |
| mailboxDisplayName | entityType が *MailBox* の場合に使用できます。 | User2 をテストする |
| mailboxAddress | entityType が *User*/*MailBox*/*MailMessage の*場合に使用できます。 | testUser2@contoso.com |
| clusterBy | entityType が *MailCluster* の場合に使用できます。 | 件名;P2SenderDomain;Contenttype |
| センダー | entityType が *User*/*MailBox*/*MailMessage の*場合に使用できます。 | user.abc@mail.contoso.co.in |
| 受信者 | entityType が *MailMessage* の場合に使用できます。 | testUser2@contoso.com |
| subject | entityType が *MailMessage* の場合に使用できます。 | [EXTERNAL]注意 |
| deliveryAction | entityType が *MailMessage* の場合に使用できます。 | 配信済み |
| securityGroupId | entityType が *SecurityGroup* の場合に使用できます。 | 301c47c8-e15f-4059-ab09-e2ba9ffd372b |
| securityGroupName | entityType が *SecurityGroup* の場合に使用できます。 | ネットワーク構成オペレーター |
| registryHive | entityType が *Registry* の場合に使用できます。 | HKEY\_LOCAL\_MACHINE |
| Registrykey | entityType が *Registry* の場合に使用できます。 | SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon |
| registryValueType | entityType が *Registry* の場合に使用できます。 | String |
| registryValue | entityType が *Registry* の場合に使用できます。 | 31-00-00-00 |
| deviceId | エンティティに関連するデバイスの ID (存在する場合)。 | 986e5df8b73dacd43c8917d17e523e76b13c75cd |

### 例

#### 要求の例

```HTTP
GET https://api.security.microsoft.com/api/incidents
```

#### 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Incidents",
    "value": [
            {
            "incidentId": 924565,
            "redirectIncidentId": null,
            "incidentName": "Ransomware activity",
            "createdTime": "2020-09-06T14:46:57.0733333Z",
            "lastUpdateTime": "2020-09-06T14:46:57.29Z",
            "assignedTo": null,
            "classification": "Unknown",
            "determination": "NotAvailable",
            "status": "Active",
            "severity": "Medium",
            "tags": [],
            "comments": [
                {
                    "comment": "test comment for docs",
                    "createdBy": "secop123@contoso.com",
                    "createdTime": "2021-01-26T01:00:37.8404534Z"
                }
            ],
            "alerts": [
                {
                    "alertId": "caD70CFEE2-1F54-32DB-9988-3A868A1EBFAC",
                    "incidentId": 924565,
                    "serviceSource": "MicrosoftCloudAppSecurity",
                    "creationTime": "2020-09-06T14:46:55.7182276Z",
                    "lastUpdatedTime": "2020-09-06T14:46:57.2433333Z",
                    "resolvedTime": null,
                    "firstActivity": "2020-09-04T05:22:59Z",
                    "lastActivity": "2020-09-04T05:22:59Z",
                    "title": "Ransomware activity",
                    "description": "The user Test User2 (testUser2@contoso.com) manipulated 99 files with multiple extensions ending with the uncommon extension herunterladen. This is an unusual number of file manipulations and is indicative of a potential ransomware attack.",
                    "category": "Impact",
                    "status": "New",
                    "severity": "Medium",
                    "investigationId": null,
                    "investigationState": "UnsupportedAlertType",
                    "classification": null,
                    "determination": null,
                    "detectionSource": "MCAS",
                    "assignedTo": null,
                    "actorName": null,
                    "threatFamilyName": null,
                    "mitreTechniques": [],
                    "devices": [],
                    "entities": [
                        {
                            "entityType": "User",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": "testUser2",
                            "domainName": "europe.corp.contoso",
                            "userSid": "S-1-5-21-1721254763-462695806-1538882281-4156657",
                            "aadUserId": "fc8f7484-f813-4db2-afab-bc1507913fb6",
                            "userPrincipalName": "testUser2@contoso.com",
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "Ip",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": "62.216.203.204",
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        }
                    ]
                }
            ]
        },
        {
            "incidentId": 924521,
            "redirectIncidentId": null,
            "incidentName": "'Mimikatz' hacktool was detected on one endpoint",
            "createdTime": "2020-09-06T12:18:03.6266667Z",
            "lastUpdateTime": "2020-09-06T12:18:03.81Z",
            "assignedTo": null,
            "classification": "Unknown",
            "determination": "NotAvailable",
            "status": "Active",
            "severity": "Low",
            "tags": [],
            "comments": [],
            "alerts": [
                {
                    "alertId": "da637349914833441527_393341063",
                    "incidentId": 924521,
                    "serviceSource": "MicrosoftDefenderATP",
                    "creationTime": "2020-09-06T12:18:03.3285366Z",
                    "lastUpdatedTime": "2020-09-06T12:18:04.2566667Z",
                    "resolvedTime": null,
                    "firstActivity": "2020-09-06T12:15:07.7272048Z",
                    "lastActivity": "2020-09-06T12:15:07.7272048Z",
                    "title": "'Mimikatz' hacktool was detected",
                    "description": "Readily available tools, such as hacking programs, can be used by unauthorized individuals to spy on users. When used by attackers, these tools are often installed without authorization and used to compromise targeted machines.\n\nThese tools are often used to collect personal information from browser records, record key presses, access email and instant messages, record voice and video conversations, and take screenshots.\n\nThis detection might indicate that Microsoft Defender Antivirus has stopped the tool from being installed and used effectively. However, it is prudent to check the machine for the files and processes associated with the detected tool.",
                    "category": "Malware",
                    "status": "New",
                    "severity": "Low",
                    "investigationId": null,
                    "investigationState": "UnsupportedOs",
                    "classification": null,
                    "determination": null,
                    "detectionSource": "WindowsDefenderAv",
                    "assignedTo": null,
                    "actorName": null,
                    "threatFamilyName": "Mimikatz",
                    "mitreTechniques": [],
                    "devices": [
                        {
                            "mdatpDeviceId": "24c222b0b60fe148eeece49ac83910cc6a7ef491",
                            "aadDeviceId": null,
                            "deviceDnsName": "user5cx.middleeast.corp.contoso.com",
                            "osPlatform": "WindowsServer2016",
                            "version": "1607",
                            "osProcessor": "x64",
                            "osBuild": 14393,
                            "healthStatus": "Active",
                            "riskScore": "High",
                            "rbacGroupName": "WDATP-Ring0",
                            "rbacGroupId": 9,
                            "firstSeen": "2020-02-06T14:16:01.9330135Z"
                        }
                    ],
                    "entities": [
                        {
                            "entityType": "File",
                            "sha1": "5de839186691aa96ee2ca6d74f0a38fb8d1bd6dd",
                            "sha256": null,
                            "fileName": "Detector.UnitTests.dll",
                            "filePath": "C:\\Agent\\_work\\_temp\\Deploy_SYSTEM 2020-09-06 12_14_54\\Out",
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": "24c222b0b60fe148eeece49ac83910cc6a7ef491"
                        }
                    ]
                }
            ]
        },
        {
            "incidentId": 924518,
            "redirectIncidentId": null,
            "incidentName": "Email reported by user as malware or phish",
            "createdTime": "2020-09-06T12:07:55.1366667Z",
            "lastUpdateTime": "2020-09-06T12:07:55.32Z",
            "assignedTo": null,
            "classification": "Unknown",
            "determination": "NotAvailable",
            "status": "Active",
            "severity": "Informational",
            "tags": [],
            "comments": [],
            "alerts": [
                {
                    "alertId": "faf8edc936-85f8-a603-b800-08d8525cf099",
                    "incidentId": 924518,
                    "serviceSource": "OfficeATP",
                    "creationTime": "2020-09-06T12:07:54.3716642Z",
                    "lastUpdatedTime": "2020-09-06T12:37:40.88Z",
                    "resolvedTime": null,
                    "firstActivity": "2020-09-06T12:04:00Z",
                    "lastActivity": "2020-09-06T12:04:00Z",
                    "title": "Email reported by user as malware or phish",
                    "description": "This alert is triggered when any email message is reported as malware or phish by users -V1.0.0.2",
                    "category": "InitialAccess",
                    "status": "InProgress",
                    "severity": "Informational",
                    "investigationId": null,
                    "investigationState": "Queued",
                    "classification": null,
                    "determination": null,
                    "detectionSource": "OfficeATP",
                    "assignedTo": "Automation",
                    "actorName": null,
                    "threatFamilyName": null,
                    "mitreTechniques": [],
                    "devices": [],
                    "entities": [
                        {
                            "entityType": "MailBox",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": "testUser3@contoso.com",
                            "mailboxDisplayName": "test User3",
                            "mailboxAddress": "testUser3@contoso.com",
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailBox",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": "testUser4@contoso.com",
                            "mailboxDisplayName": "test User4",
                            "mailboxAddress": "test.User4@contoso.com",
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailMessage",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": "test.User4@contoso.com",
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": null,
                            "sender": "user.abc@mail.contoso.co.in",
                            "recipient": "test.User4@contoso.com",
                            "subject": "[EXTERNAL] Attention",
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailCluster",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": "Subject;P2SenderDomain;ContentType",
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailCluster",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": "Subject;SenderIp;ContentType",
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailCluster",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": "BodyFingerprintBin1;P2SenderDomain;ContentType",
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "MailCluster",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": null,
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": "BodyFingerprintBin1;SenderIp;ContentType",
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        },
                        {
                            "entityType": "Ip",
                            "sha1": null,
                            "sha256": null,
                            "fileName": null,
                            "filePath": null,
                            "processId": null,
                            "processCommandLine": null,
                            "processCreationTime": null,
                            "parentProcessId": null,
                            "parentProcessCreationTime": null,
                            "ipAddress": "49.50.81.121",
                            "url": null,
                            "accountName": null,
                            "domainName": null,
                            "userSid": null,
                            "aadUserId": null,
                            "userPrincipalName": null,
                            "mailboxDisplayName": null,
                            "mailboxAddress": null,
                            "clusterBy": null,
                            "sender": null,
                            "recipient": null,
                            "subject": null,
                            "deliveryAction": null,
                            "securityGroupId": null,
                            "securityGroupName": null,
                            "registryHive": null,
                            "registryKey": null,
                            "registryValueType": null,
                            "registryValue": null,
                            "deviceId": null
                        }
                    ]
                }
            ]
        },
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-overview"} -->
## Microsoft Defender XDR API の概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-overview
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: Microsoft Defender XDRで使用可能な API について説明します

注:

**Microsoft Graph セキュリティ API** は、さまざまな Microsoft セキュリティ ソリューションや Microsoft セキュリティ パートナーと統合された統合されたスキーマとインターフェイスです。 開始するには、「 [Microsoft Graph セキュリティ API を使用する](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)」を参照してください。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Defenderは、統合対応プラットフォーム上に構築されています。

Microsoft Defender API を使用して、共有インシデントと高度なハンティング テーブルに基づいてワークフローを自動化します。

- **[複合インシデント キュー - インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident)** API の下で、攻撃スコープ全体と影響を受けたすべての資産をまとめてグループ化することで、重要な点に焦点を当てます。
- **[製品間の脅威ハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting)** - セキュリティ チームの組織の知識を活用して、複数の保護製品から収集された生データを処理する独自のカスタム クエリを作成することで、侵害の兆候を探します。
- **[イベント ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)** - リアルタイムのイベントとアラートを、発生した 1 つのデータ ストリームに配信します。

これらのMicrosoft Defender固有の API と共に、他の各セキュリティ製品は、独自の機能を活用するために[追加の API を](https://learn.microsoft.com/ja-jp/defender-xdr/api-articles)公開しています。

注:

統合ポータルへの移行は、Microsoft Defender for Endpoint API に基づく PowerBi ダッシュボードに影響を与えるべきではありません。 対話型ポータルの切り替えに関係なく、既存の API を引き続き使用できます。

この短いビデオでは、Microsoft Defender XDRを使用してワークフローを自動化し、アプリを統合する方法について説明します。

### 詳細情報

| **API にアクセスする方法を理解する** |
| --- |
| [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview) |
| [API クォータとライセンスについて学習する](https://learn.microsoft.com/ja-jp/legal/microsoft-365/api-terms) |
| [Microsoft Defender XDR API にアクセスする](https://learn.microsoft.com/ja-jp/defender-xdr/api-access) |
| **アプリのビルド** |
| ["Hello world" アプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-hello-world) |
| [ユーザーに代わってMicrosoft Defender API にアクセスするアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-user-context) |
| [ユーザーなしでMicrosoft Defenderにアクセスするアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web) |
| [Microsoft Defender API へのマルチテナント パートナー アクセス権を持つアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access) |
| **アプリのトラブルシューティングと管理** |
| [API エラー コードについて](https://learn.microsoft.com/ja-jp/defender-xdr/api-error-codes) |
| [Azure Key Vaultを使用してアプリ内のシークレットを管理する](https://learn.microsoft.com/ja-jp/training/modules/manage-secrets-with-azure-key-vault/) |
| [ユーザー サインインに OAuth 2.0 承認を実装する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code) |

ヒント

さらに多くの情報を得るには、 Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-partner-access"} -->
## Microsoft Defender XDR API を使用したパートナー アクセス - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-partner-access
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: アプリを作成して、ユーザーに代わってMicrosoft Defender XDRにプログラムでアクセスする方法について説明します。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

複数のテナントのユーザーに代わってMicrosoft DefenderにプログラムでアクセスできるMicrosoft Entra アプリを作成します。 マルチテナント アプリは、大規模なユーザー グループにサービスを提供するのに役立ちます。

1 人のユーザーに代わってMicrosoft Defenderにプログラムでアクセスする必要がある場合は、「ユーザーの[代わりに api Microsoft Defenderアクセスするアプリを作成](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-user-context)する」を参照してください。 ユーザーを明示的に定義せずにアクセスする必要がある場合 (たとえば、バックグラウンド アプリやデーモンを作成する場合)、「[ユーザーなしでMicrosoft Defenderにアクセスするアプリを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web)」を参照してください。 必要なアクセスの種類がわからない場合は、「 [概要](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)」を参照してください。

Microsoft Defenderは、一連のプログラム API を使用して、そのデータとアクションの多くを公開します。 これらの API は、ワークフローを自動化し、Microsoft Defenderの機能を利用するのに役立ちます。 この API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、これらの API を使用するには、次の手順を実行する必要があります。

- Microsoft Entra アプリケーションを作成します。
- このアプリケーションを使用してアクセス トークンを取得します。
- トークンを使用して API Microsoft Defenderアクセスします。

このアプリはマルチテナントであるため、ユーザーに代わって各テナントの [管理者の同意](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-consent-for-an-entire-tenant) も必要です。

この記事では、次の方法について説明します。

- **マルチテナント** Microsoft Entra アプリケーションを作成する
- アプリケーションが必要なMicrosoft Defender リソースにアクセスするための管理者の同意を得る。
- Microsoft Defenderへのアクセス トークンを取得する
- トークンを検証する

Microsoft Defenderは、一連のプログラム API を使用して、そのデータとアクションの多くを公開します。 これらの API は、ワークフローを自動化し、Microsoft Defender機能に基づいてイノベーションを行うのに役立ちます。 API アクセスには OAuth2.0 認証が必要です。 詳細については、「 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-code)」を参照してください。

一般に、API を使用するには、次の手順を実行する必要があります。

- **マルチテナント** Microsoft Entra アプリケーションを作成します。
- アプリケーションが必要なMicrosoft Defender リソースにアクセスするための管理者の同意を得る。
- このアプリケーションを使用してアクセス トークンを取得します。
- トークンを使用して API Microsoft Defenderアクセスします。

次の手順では、マルチテナント Microsoft Entra アプリケーションの作成、Microsoft Defenderへのアクセス トークンの取得、トークンの検証について説明します。

### マルチテナント アプリを作成する

1. [Azure](https://portal.azure.com)にサインインします。
2. **[Microsoft Entra ID**&gt;&gt;] に移動します。

    [Image: Microsoft Defender ポータルのアプリケーションの登録セクション]
3. 登録フォームで、次の手順を実行します。

    - アプリケーションの名前を選択します。
    - [**サポートされているアカウントの種類**] **で、[任意の組織のディレクトリ (任意のMicrosoft Entra ディレクトリ)] - [マルチテナント**] の順に選択します。
    - **[リダイレクト URI**] セクションに入力します。 [ **Web** ] の種類を選択し、リダイレクト URI を **https://portal.azure.com**として指定します。

    フォームへの入力が完了したら、[ **登録**] を選択します。

    [Image: Microsoft Defender ポータルのアプリケーションの登録セクション]
4. アプリケーション ページで、[**API のアクセス許可**]&gt;、[**アクセス許可の追加**&gt;**AP organizationで使用する API**&gt;**「Microsoft Threat Protection**」と入力し、[**Microsoft Threat Protection**] を選択します。 アプリがMicrosoft Defender XDRにアクセスできるようになりました。

    ヒント

    *Microsoft Threat Protection* は、Microsoft Defender XDRの以前の名前であり、元の一覧には表示されません。 テキスト ボックスに名前を書き込んで表示する必要があります。

    [Image: Microsoft Defender ポータルの [API の使用状況] セクション]
5. [**アプリケーションのアクセス許可**] を選択します。 シナリオに関連するアクセス許可 ( **Incident.Read.All** など) を選択し、[ **アクセス許可の追加**] を選択します。

    [Image: Microsoft Defender ポータルのアプリケーションのアクセス許可ウィンドウ]

    注:

    シナリオに関連するアクセス許可を選択する必要があります。 *すべてのインシデントの読み取り* は単なる例です。 必要なアクセス許可を決定するには、呼び出す API の **[アクセス許可** ] セクションを参照してください。

    たとえば、 [高度なクエリを実行するには、\[高度なクエリ](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting)の実行] アクセス許可を選択します。 [デバイスを分離](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/isolate-machine)するには、"マシンの分離" アクセス許可を選択します。
6. [ **管理者の同意の付与] を選択します**。 アクセス許可を追加するたびに、[管理者の同意を **付与** する] を選択して有効にする必要があります。

    [Image: Microsoft Defender ポータルで管理者の同意を付与するセクション]
7. アプリケーションにシークレットを追加するには、[ **証明書 & シークレット**] を選択し、シークレットに説明を追加してから、[ **追加**] を選択します。

    ヒント

    [ **追加**] を選択した後、[ **生成されたシークレット値のコピー**] を選択します。 脱退後にシークレット値を取得することはできません。

    [Image: Microsoft Defender ポータルの [シークレットの追加] セクション]
8. アプリケーション ID とテナント ID を安全な場所に記録します。 これらは、アプリケーション ページの **[概要** ] の下に表示されます。

    [Image: Microsoft Defender ポータルの [概要] ウィンドウ]
9. アプリケーションをユーザーのテナントに追加します。

    アプリケーションはユーザーに代わってMicrosoft Defenderと対話するため、アプリケーションを使用するすべてのテナントに対して承認する必要があります。

    ユーザーのテナントの管理者は、同意リンクを表示し、アプリケーションを承認する必要があります。

    同意リンクは次の形式です。

    ```HTTP
    https://login.microsoftonline.com/common/oauth2/authorize?prompt=consent&client_id=00000000-0000-0000-0000-000000000000&response_type=code&sso_reload=true
    ```

    `00000000-0000-0000-0000-000000000000`数字は、アプリケーション ID に置き換える必要があります。

    同意リンクをクリックした後、ユーザーのテナントの管理者としてサインインし、アプリケーションに同意を付与します。

    [Image: Microsoft Defender ポータルの同意アプリケーション ページ]

    また、ユーザーにテナント ID の入力を求める必要もあります。 テナント ID は、アクセス トークンの取得に使用される識別子の 1 つです。

- **完了!** アプリケーションが正常に登録されました。
- トークンの取得と検証については、以下の例を参照してください。

### アクセス トークンを取得する

Microsoft Entra トークンの詳細については、[Microsoft Entra チュートリアル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-v2-protocols-oauth-client-creds)を参照してください。

重要

このセクションの例では、テスト目的でシークレット値を貼り付けることをお勧めしますが、運用環境で実行されているアプリケーションに **シークレットをハードコーディングしないでください** 。 サード パーティは、シークレットを使用してリソースにアクセスできます。 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/about-keys-secrets-certificates)を使用して、アプリのシークレットを安全に保つことができます。 アプリを保護する方法の実際の例については、「[Azure Key Vaultを使用してサーバー アプリのシークレットを管理する](https://learn.microsoft.com/ja-jp/training/modules/manage-secrets-with-azure-key-vault/)」を参照してください。

ヒント

次の例では、ユーザーのテナント ID を使用して、スクリプトが動作していることをテストします。

#### PowerShell を使用してアクセス トークンを取得する

```PowerShell
# This code gets the application context token and saves it to a file named "Latest-token.txt" under the current directory.

$tenantId = '' # Paste your directory (tenant) ID here
$clientId = '' # Paste your application (client) ID here
$appSecret = '' # Paste your own app secret here to test, then store it in a safe place!

$resourceAppIdUri = 'https://api.security.microsoft.com'
$oAuthUri = "https://login.windows.net/$tenantId/oauth2/token"

$authBody = [Ordered] @{
    resource = $resourceAppIdUri
    client_id = $clientId
    client_secret = $appSecret
    grant_type = 'client_credentials'
}

$authResponse = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $authBody -ErrorAction Stop
$token = $authResponse.access_token

Out-File -FilePath "./Latest-token.txt" -InputObject $token

return $token
```

#### C を使用してアクセス トークンを取得する#

注:

次のコードは、Nuget Microsoft.Identity.Client 3.19.8 でテストされました。

重要

[Microsoft.IdentityModel.Clients.ActiveDirectory](https://www.nuget.org/packages/Microsoft.IdentityModel.Clients.ActiveDirectory) NuGet パッケージとAzure AD Authentication ライブラリ (ADAL) は非推奨になりました。 2020 年 6 月 30 日以降、新機能は追加されていません。 アップグレードすることを強くお勧めします。詳細については、 [移行ガイド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-migration) を参照してください。

1. 新しいコンソール アプリケーションを作成します。
2. NuGet [Microsoft.Identity.Client をインストールします](https://www.nuget.org/packages/Microsoft.Identity.Client/)。
3. 次の行を追加します。

    ```C
    using Microsoft.Identity.Client;
    ```
4. 次のコードをコピーしてアプリに貼り付けます ( `tenantId`、 `clientId`、 `appSecret`の 3 つの変数を更新することを忘れないでください)。

    ```C
    string tenantId = "00000000-0000-0000-0000-000000000000"; // Paste your own tenant ID here
    string appId = "11111111-1111-1111-1111-111111111111"; // Paste your own app ID here
    string appSecret = "22222222-2222-2222-2222-222222222222"; // Paste your own app secret here for a test, and then store it in a safe place! 
    const string authority = https://login.microsoftonline.com;
    const string audience = https://api.securitycenter.microsoft.com;
    
    IConfidentialClientApplication myApp = ConfidentialClientApplicationBuilder.Create(appId).WithClientSecret(appSecret).WithAuthority($"{authority}/{tenantId}").Build();
    
    List<string> scopes = new List<string>() { $"{audience}/.default" };
    
    AuthenticationResult authResult = myApp.AcquireTokenForClient(scopes).ExecuteAsync().GetAwaiter().GetResult();
    
    string token = authResult.AccessToken;
    ```

#### Python を使用してアクセス トークンを取得する

```Python
import json
import urllib.request
import urllib.parse

tenantId = '' # Paste your directory (tenant) ID here
clientId = '' # Paste your application (client) ID here
appSecret = '' # Paste your own app secret here to test, then store it in a safe place, such as the Azure Key Vault!

url = "https://login.windows.net/%s/oauth2/token" % (tenantId)

resourceAppIdUri = 'https://api.security.microsoft.com'

body = {
    'resource' : resourceAppIdUri,
    'client_id' : clientId,
    'client_secret' : appSecret,
    'grant_type' : 'client_credentials'
}

data = urllib.parse.urlencode(body).encode("utf-8")

req = urllib.request.Request(url, data)
response = urllib.request.urlopen(req)
jsonResponse = json.loads(response.read())
aadToken = jsonResponse["access_token"]
```

#### curl を使用してアクセス トークンを取得する

注:

Curl は、バージョン 1803 以降のWindows 10にプレインストールされています。 他のバージョンの Windows の場合は、 [公式の curl Web サイト](https://curl.haxx.se/windows/)から直接ツールをダウンロードしてインストールします。

1. コマンド プロンプトを開き、CLIENT\_IDを Azure アプリケーション ID に設定します。
2. CLIENT\_SECRETを Azure アプリケーション シークレットに設定します。
3. TENANT\_IDを、アプリを使用してMicrosoft DefenderにアクセスするユーザーのAzureテナント ID に設定します。
4. 次のコマンドを実行します。

```bash
curl -i -X POST -H "Content-Type:application/x-www-form-urlencoded" -d "grant_type=client_credentials" -d "client_id=%CLIENT_ID%" -d "scope=https://securitycenter.onmicrosoft.com/windowsatpservice/.default" -d "client_secret=%CLIENT_SECRET%" "https://login.microsoftonline.com/%TENANT_ID%/oauth2/v2.0/token" -k
```

成功した応答は次のようになります。

```bash
{"token_type":"Bearer","expires_in":3599,"ext_expires_in":0,"access_token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIn <truncated> aWReH7P0s0tjTBX8wGWqJUdDA"}
```

### トークンを検証する

1. トークンをコピーして [JSON Web トークン検証コントロール Web サイト JWT](https://jwt.ms) に貼り付けてデコードします。
2. デコードされたトークン内の *ロール* 要求に必要なアクセス許可が含まれていることを確認します。

次の図では、アプリから取得したデコードされたトークンを、 `Incidents.Read.All`、 `Incidents.ReadWrite.All`、 `AdvancedHunting.Read.All` のアクセス許可で確認できます。

[Image: Microsoft Defender ポータルの [デコードされたトークン] ウィンドウ]

### トークンを使用してMicrosoft Defender XDR API にアクセスする

1. 使用する API (インシデント、または高度なハンティング) を選択します。 詳細については、「[サポートされているMicrosoft Defender API」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-supported)参照してください。
2. 送信しようとしている http 要求で、承認ヘッダーを `"Bearer" <token>` に設定し、 *Bearer* を承認スキームに、 *トークン* を検証済みトークンに設定します。
3. トークンは 1 時間以内に期限切れになります。 この間、同じトークンを使用して複数の要求を送信できます。

次の例は、 **C# を使用して**インシデントの一覧を取得する要求を送信する方法を示しています。

```C
   var httpClient = new HttpClient();
   var request = new HttpRequestMessage(HttpMethod.Get, "https://api.security.microsoft.com/api/incidents");

   request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);

   var response = httpClient.SendAsync(request).GetAwaiter().GetResult();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-supported"} -->
## サポートされている Microsoft Defender XDR API - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-supported
- Service: defender-xdr
- Article date: 2025-04-18
- Summary: API 呼び出しを作成できる、サポートされている特定のMicrosoft Defender XDR エンティティについて説明します。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 使用可能な API の一覧

| 記事 | 説明 |
| --- | --- |
| [Advanced Hunting API](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting) | 高度なハンティング クエリを実行します。 |
| [インシデント API](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) | インシデントとその他の実用的なタスクを一覧表示および更新します。 |
| [ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api) | 1 つのデータ ストリームで発生したリアルタイムのイベントとアラートを配信します。 |

#### エンドポイント URI

両方のメイン API のベース URI は、 https://api.security.microsoft.comです。 パフォーマンスを向上させるには、位置情報に近いサーバーを使用します。

- 米国: api-us.security.microsoft.com
- ヨーロッパ: api-eu.security.microsoft.com
- イギリス: api-uk.security.microsoft.com

トークンは、 https://api.security.microsoft.comにアクセスすることで取得できます。

`/api` パスに沿ったすべての API では、[OData](https://learn.microsoft.com/ja-jp/odata/overview) プロトコル (たとえば、https://api.security.microsoft.com/api/incidents) が使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/api-update-incidents"} -->
## インシデント API の更新 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/api-update-incidents
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft Defender XDR API を使用してインシデントを更新する方法について説明します

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。 MS Graph セキュリティ API を使用した新しい *更新インシデント* API の詳細については、「 [インシデントの更新](https://learn.microsoft.com/ja-jp/graph/api/security-incident-update)」を参照してください。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

既存のインシデントのプロパティをUpdatesします。 更新可能なプロパティは、 `status`、 `determination`、 `classification`、 `assignedTo`、 `tags`、および `comments`です。

#### クォータ、リソースの割り当て、およびその他の制約

1. 調整のしきい値に達する前に、1 分あたり最大 50 呼び出しまたは 1 時間あたり 1,500 呼び出しを行うことができます。
2. `determination` プロパティは、`classification`が TruePositive に設定されている場合にのみ設定できます。

要求が調整されると、 `429` 応答コードが返されます。 応答本文は、新しい呼び出しを開始できる時刻を示します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、[Microsoft Defender API へのアクセスに関する](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)ページを参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Incident.ReadWrite.All | すべてのインシデントの読み取りと書き込み |
| 委任 (職場または学校のアカウント) | Incident.ReadWrite | インシデントの読み取りと書き込み |

注:

ユーザー資格情報を使用してトークンを取得する場合、ユーザーはポータルでインシデントを更新するためのアクセス許可を持っている必要があります。

### HTTP 要求

```HTTP
PATCH /api/incidents/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | String | application/json. **必須**。 |

### 要求本文

要求本文で、更新する必要があるフィールドの値を指定します。 要求本文に含まれていない既存のプロパティは、関連する値の変更のために再計算する必要がない限り、値を保持します。 最適なパフォーマンスを得るには、変更されなかった既存の値を省略する必要があります。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| 状態 | 列挙 | インシデントの現在の状態を指定します。 可能な値は、`Active`、`Resolved`、`InProgress`、および `Redirected` です。 |
| assignedTo | 文字列 | インシデントの所有者。 |
| classification | 列挙 | インシデントの仕様。 使用可能な値は、 `TruePositive` (True 陽性)、 `InformationalExpectedActivity` (情報、期待されるアクティビティ)、および `FalsePositive` (False Positive) です。 |
| 決定 | 列挙 | インシデントの決定を指定します。 <br>分類ごとに考えられる決定値は次のとおりです。 <br>- **真陽性**: `MultiStagedAttack` (多段階攻撃)、 `MaliciousUserActivity` (悪意のあるユーザー アクティビティ)、 `CompromisedAccount` (侵害されたアカウント) - それに応じて、パブリック API の列挙型名、 `Malware` (マルウェア)、 `Phishing` (フィッシング)、 `UnwantedSoftware` (不要なソフトウェア)、 `Other` (その他) を変更することを検討してください。<br>- **情報提供、期待されるアクティビティ:**`SecurityTesting` (セキュリティ テスト)、 `LineOfBusinessApplication` (基幹業務アプリケーション)、 `ConfirmedActivity` (確認されたアクティビティ) - それに応じてパブリック API の列挙型名を変更し、 `Other` (その他) を検討してください。<br>- **誤検知:**`Clean` (悪意がない) - パブリック API の列挙型名を適宜変更し、 `NoEnoughDataToValidate` (検証するのに十分なデータがありません)、 `Other` (その他) を変更することを検討してください。 |
| tags | 文字列リスト | インシデント タグの一覧。 |
| コメント | 文字列 | インシデントに追加するコメント。 |

注:

2022 年 8 月 29 日ごろ、以前にサポートされていたアラート判定値 ('Apt' と 'SecurityPersonnel') は非推奨となり、API を介して使用できなくなります。

### 応答

成功した場合、このメソッドは `200 OK`を返します。 応答本文には、更新されたプロパティを持つインシデント エンティティが含まれています。 指定した ID を持つインシデントが見つからなかった場合、メソッドは `404 Not Found`を返します。

### 例

#### 要求の例

要求の例を次に示します。

```HTTP
 PATCH https://api.security.microsoft.com/api/incidents/{id}
```

#### 要求データの例

```json
{
    "status": "Resolved",
    "assignedTo": "secop2@contoso.com",
    "classification": "TruePositive",
    "determination": "Malware",
    "tags": ["Yossi's playground", "Don't mess with the Zohan"],
    "comment": "pen testing"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/application-card-copilot-defender"} -->
## Microsoft DefenderでのMicrosoft Copilotのアプリケーション カード - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/application-card-copilot-defender
- Service: defender-xdr
- Article date: 2026-04-12
- Summary: Microsoft DefenderでのMicrosoft Copilotの機能、意図された用途、制限事項、責任ある AI プラクティスについて説明します。

### アプリカードとは？

Microsoft のアプリケーションカードとプラットフォーム カードは、AI テクノロジのしくみ、アプリケーション所有者がアプリケーションのパフォーマンスと動作に影響を与える選択肢、テクノロジ、ユーザー、環境を含むアプリケーション全体を考慮することの重要性を理解するのに役立つものです。 アプリケーション カードは AI アプリケーション用に作成され、プラットフォーム カードは AI プラットフォーム サービス用に作成されます。 これらのリソースは、独自のアプリケーションの開発またはデプロイをサポートでき、影響を受けるユーザーや利害関係者と共有できます。

責任ある AI へのコミットメントの一環として、Microsoft は、公平性、信頼性と安全性、プライバシーとセキュリティ、包括性、透明性、説明責任という 6 つのコア 原則に準拠しています。 これらの原則は責任ある AI Standardに組み込まれており、AI アプリケーションの設計、構築、テストの各チームをガイドします。 アプリケーションカードとプラットフォーム カードは、機能、意図された用途、制限事項に関する透明性を提供することで、これらの原則を運用する上で重要な役割を果たします。 さらに詳しい分析情報を得るために、Microsoft の [責任ある AI 透明性レポート](https://www.microsoft.com/ai/responsible-ai) と [行動規範](https://www.microsoft.com/ai/principles-and-approach)を調べるようお勧めします。これは、企業のお客様と個人が責任を持って AI に関与する方法を概説しています。

### 概要

Microsoft DefenderのMicrosoft Copilotは、Microsoft Defender ポータル内のMicrosoft Security Copilotの統合です。 これは、セキュリティ アナリストがより効率的かつ効果的にサイバーセキュリティの脅威を調査して対応できるように設計された AI を利用したセキュリティ アプリケーションです。 大きな言語モデルとセキュリティ固有のデータとインテリジェンスを組み合わせることで、Defender の Copilot は、アナリストが毎日使用するセキュリティ ワークフロー内で、コンテキスト分析情報、自動分析、実用的な推奨事項を直接提供します。

セキュリティ オペレーション センター (SOC) チームは、アラートの量の増加、ますます高度な攻撃、経験豊富なアナリストのスタッフ配置の課題に直面しています。 Defender の Copilot は、インシデント調査を加速し、複雑な脅威の分析に必要な時間を短縮し、従来は深い専門知識を必要とするタスクをすべてのエクスペリエンス レベルのアナリストが実行できるようにすることで、これらの課題に対処します。 アプリケーションは、エンドポイント、ID、電子メール、クラウド アプリケーションなど、Microsoft Defender監視するワークロードのデータを引き出して、関連するコンテキスト化された支援を提供します。

Microsoft DefenderのMicrosoft Copilotは、エンタープライズのお客様、特に、Microsoft Defender ポータルを使用して組織を保護するセキュリティ アナリスト、インシデント レスポンダー、脅威ハンター、脅威インテリジェンス アナリストを対象としています。 詳細については、「[Microsoft DefenderのMicrosoft Security Copilot](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)」を参照してください。

### 重要な用語

次の表に、Microsoft DefenderのMicrosoft Copilotに関連する主な用語の用語集を示します。

| 用語 | 説明 |
| --- | --- |
| **高度なハンティング** | Kusto 照会言語 (KQL) を使用してセキュリティ チームが脅威、疑わしいアクティビティ、セキュリティ データ全体の侵害のインジケーターを事前に検索できるようにする、Microsoft Defenderのクエリベースの脅威ハンティング ツール。 Defender の Copilot は、自然言語要求から KQL クエリを生成できます。 |
| **ガイド付き応答** | セキュリティ アナリストがセキュリティ インシデントのトリアージ、包含、調査、修復を行うのに役立つ、Defender の Copilot によって提供される、AI によって生成された推奨アクションのセット。 各推奨事項には、アクションが推奨される理由を説明する根拠が含まれています。 |
| **インシデント** | 潜在的または確認されたセキュリティ攻撃を表す相関アラートと関連データのコレクション。 Defender の Copilot は、インシデントの要約、重要な詳細の強調表示、適切な対応アクションの提案を行うことができます。 |
| **KQL (Kusto クエリ言語)** | Microsoft DefenderとMicrosoft Sentinel内の高度なハンティングで使用される読み取り専用クエリ言語。 Defender の Copilot は、自然言語の質問を KQL クエリに変換し、脅威ハンターの技術的障壁を減らすことができます。 |
| **大規模言語モデル (LLM)** | 自然言語を理解して生成できるテキストの大規模なデータセットに対してトレーニングされた AI モデルの一種。 Defender の Copilot では、大規模な言語モデルを使用してセキュリティ データを分析し、概要を生成し、推奨事項を提供します。 |
| **MITRE ATT&CK** | 現実世界での観測に基づく、攻撃者の戦術と手法に関する世界的に認知されたナレッジベース。 Defender の Copilot は、スクリプト分析と脅威検出からの結果を MITRE ATT&CK 手法にマップして、アナリストが攻撃者の行動を理解するのに役立ちます。 |
| **レッドチーミング** | チームが製品に対する実際の攻撃をシミュレートして、意図した使用外の障害モード、脆弱性、シナリオを特定するセキュリティ テストプラクティス。 Microsoft は、リリース前に Copilot in Defender に対してレッドチーミングを実施しました。 |
| **セキュリティ コンピューティング ユニット (SCU)** | Microsoft Security Copilotによって消費されるコンピューティング リソースを測定および管理するプロビジョニングされた容量ユニット。 Defender で Copilot にアクセスするには、プロビジョニングされた SCU 容量が必要です。 |
| **セキュリティ コパイロット** | セキュリティ チームが脅威に迅速かつ効果的に対応できるように、AI と人間の専門知識を組み合わせる Microsoft セキュリティ プラットフォーム。 Defender の Copilot は、Microsoft Defender ポータル内のSecurity Copilotの埋め込みエクスペリエンスです。 |

### 主な機能

次の表の主な機能は、Microsoft Defenderで実行するように設計されているMicrosoft Copilotと、それがサポートされているタスク全体でどのように実行されるかを示しています。

| 機能 | 説明 |
| --- | --- |
| **インシデントの概要作成** | Copilot は、アナリストがインシデントを開いたときに、攻撃タイムライン、影響を受ける資産、侵害のインジケーター、脅威アクター名など、簡潔な概要を自動的に生成します。 これにより、アナリストは、各アラートを手動で確認することなく、攻撃の範囲と重大度をすぐに理解できます。 サマリーには最大 100 個の相関アラートを含めることができます。インシデントが変更されていない場合は、追加のコンピューティング コストなしで最大 1 週間キャッシュされます。  詳細については、「[Microsoft DefenderでMicrosoft Copilotを使用してインシデントを要約](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary)する」を参照してください。 |
| **ガイド付き応答** | Copilot は、アナリストがインシデントに対応するのに役立つ、コンテキストに基づく AI によって生成される推奨事項を提供します。 推奨事項は、トリアージ (インシデントの分類)、封じ込め (攻撃の拡散を停止する)、調査 (詳細な分析手順)、修復 (影響を受けるエンティティに対する特定の応答アクション) の 4 つのカテゴリに分類されます。 管理者は、organization固有の応答ガイドラインをアップロードして、環境に合わせて推奨事項を調整することもできます。  詳細については、「[Microsoft Defenderで Copilot でガイド付き応答を使用](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-guided-response)する」を参照してください。 |
| **スクリプトとコマンド ライン分析** | Copilot は、PowerShell コマンド ラインなど、悪意のあるスクリプトや難読化される可能性のあるスクリプトを分析し、スクリプトの実行内容、悪意があるかどうか、および使用する CK 手法&MITRE ATT について、プレーンな言語で説明します。 これにより、外部分析ツールの必要性が減り、さまざまなレベルの経験を持つアナリストが脅威を迅速に評価できるようになります。  詳細については、「[Microsoft DefenderでのMicrosoft Copilotを使用したスクリプト分析](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-script-analysis)」を参照してください。 |
| **ファイルの分析** | Copilot は、検出情報、関連するファイル証明書、API 呼び出しの一覧、およびファイル内の文字列を含む概要を生成することで、疑わしいファイルを評価します。 分析結果は、アナリストがファイル ページを開いたときに自動的に生成され、悪意のある可能性のあるファイルの調査を迅速化するのに役立ちます。  詳細については、「[Microsoft DefenderでのMicrosoft Copilotを使用したファイル分析](https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-file-analysis)」を参照してください。 |
| **デバイスの概要** | Copilot は、攻撃面の縮小や改ざん防止などの保護機能の状態、異常なユーザー アクティビティ、脆弱なソフトウェア、ファイアウォール設定、関連するMicrosoft Intune情報の一覧など、デバイスのセキュリティ体制の概要を生成します。 これにより、アナリストはデバイスが危険にさらされているかどうかを迅速に評価できます。  詳細については、「Microsoft Defender[のMicrosoft Copilotを使用したデバイスの概要](https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-device-summary)」を参照してください。 |
| **ID の要約** | Copilot では、アカウントの作成日、重要度レベル、ロールとロールの変更、サインインの動作とパターン、認証方法、Microsoft Entra IDからのリスク、連絡先情報など、ユーザー ID のコンテキストの概要が提供されます。 これにより、アナリストは、ユーザー アカウントが侵害されているか危険にさらされているかを迅速に評価できます。  詳細については、「Microsoft Defenderの[Microsoft Copilotを使用して ID 情報を集計](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-defender-identity-summary)する」を参照してください。 |
| **インシデント レポートの生成** | Copilot は、管理アクション、タイムスタンプ、関連するアナリスト、分類推論、調査と修復アクション、フォローアップの推奨事項など、すべてのインシデント情報を、PDF にエクスポートしたり、インシデント アクティビティ ログに投稿したりできる構造化されたレポートにコンパイルします。  詳細については、「[Microsoft DefenderでMicrosoft Copilotを使用してインシデント レポートを作成](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report)する」を参照してください。 |
| **自然言語クエリ アシスタント** | Copilot は、高度なハンティングで使用するために、自然言語の脅威ハンティングの質問をすぐに実行できる KQL クエリに変換します。 これにより、ハンティング クエリをゼロから記述するために必要な時間と専門知識が短縮され、アナリストはクエリ構文ではなく脅威調査に集中できます。  詳細については、「[Microsoft DefenderでMicrosoft Copilotを使用してハンティングするための KQL クエリを構築](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot-query-assistant)する」を参照してください。 |
| **脅威インテリジェンス概要** | 脅威インテリジェンス ブリーフィング エージェントは、関連する脅威インテリジェンス データを自律的に収集して合成し、最新の脅威アクター アクティビティ、脆弱性情報、アクティブな悪用の詳細を含むカスタマイズされたブリーフィングを提供します。 ブリーフィングは、オンデマンドでスケジュールまたは生成することができ、分析情報の深さ、ルックバック期間、地域、業界によってカスタマイズできます。  詳細については、「[脅威インテリジェンス ブリーフィング エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender)」を参照してください。 |
| **セキュリティ アラートトリアージ** | セキュリティ アラート トリアージ エージェントは、セキュリティ チームが大規模にアラートをトリアージするのに役立つ自律エージェントです。 これは、AI 主導の動的推論を証拠全体に適用して、フィッシング、ID、クラウド アラートなど、サポートされているセキュリティ ワークロードに対して明確な判定を提供します。 どのアラートが実際の攻撃を表し、どのアラートが誤検知であるかを特定することで、アナリストは、すべての決定をサポートする透過的で段階的な推論を使用して、実際の脅威の調査に集中できます。  詳細については、「[Microsoft Defenderのセキュリティ アラート トリアージ エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent)」を参照してください。 |
| **動的脅威検出** | 動的脅威検出エージェントは、アラート、イベント、異常、脅威インテリジェンスをMicrosoft Defender環境とMicrosoft Sentinel環境間で関連付けることで、AI を使用して従来のルールベースの検出のギャップを特定する、常時オンのアダプティブ バックエンド サービスです。 非表示の脅威が検出されると、エージェントは、完全なコンテキスト、自然言語の説明、マップされた MITRE ATT&CK 手法、および調整された修復手順を含む動的アラートを生成します。  詳細については、「[Microsoft Defenderの動的脅威検出エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/dynamic-threat-detection-agent)」を参照してください。 |
| **脅威インテリジェンス分析** | Copilot は脅威インテリジェンスを統合して要約します。これにより、セキュリティ チームは、公開レベルに基づいて脅威の優先順位を付け、業界を対象とする可能性のある脅威アクターを理解し、新たな脆弱性やキャンペーンについて常に情報を得ることができます。  詳細については、「[Microsoft Defender 脅威インテリジェンス](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence)」を参照してください。 |
| **Defender チャット エクスペリエンス (プレビュー)** | Microsoft Defender ポータル内で自然言語の会話を直接行える、オープン プロンプト チャット アシスタント。 これにより、ページ コンテキスト認識が提供され、アナリストは ID や名前を指定せずに、現在のインシデント、アラート、デバイス、またはエンティティに関するフォローアップの質問をすることができます。 チャットは完全な会話履歴を保持し、複雑な要求の詳細な調査計画を提示でき、さらに分析するための応答のエクスポートをサポートします。  詳細については、「[Microsoft DefenderでのMicrosoft Security Copilotとチャット](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)」を参照してください。 |

### 想定される用途

Microsoft DefenderのMicrosoft Copilotは、さまざまな業界の複数のシナリオで使用できます。 ユース ケースの例を次に示します。

- **インシデントの調査と対応の加速:**金融サービス organizationのセキュリティ アナリストは、エンドポイントと電子メール間で複数の相関アラートを含む重大度の高いインシデント アラートを受け取ります。 アナリストは Copilot を使用して、攻撃タイムライン、影響を受ける資産、侵害のインジケーターの概要をすぐに受け取ります。 その後、Copilot は、脅威を封じ込め、影響を受けるシステムを修復するためのガイド付き対応の推奨事項を提供し、調査時間を数時間から数分に短縮し、攻撃をより迅速に封じ込めることができます。
- **ユーザーから報告されたフィッシングを大規模にトリアージする:** 大企業は、毎日何百ものユーザーから報告されたフィッシングメールを受け取ります。 フィッシングトリアージエージェントは、各提出物を自律的に評価し、本物の脅威または誤検知として分類し、その決定のための自然言語の根拠を提供します。 SOC アナリストは、報告されたすべての電子メールを手動で確認するのではなく、確認された脅威に時間を集中でき、応答速度とアナリストの効率の両方が向上します。
- **ジュニア アナリストが高度な脅威ハンティングを実行できるようにする:** 政府機関の SOC チームには、KQL にまだ熟練していないアナリストが含まれています。 これらのアナリストは、自然言語クエリ アシスタントを使用して、探しているものをプレーンな英語で記述でき、Copilot は適切な KQL クエリを生成します。 これにより、経験の少ないチーム メンバーがシニア アナリストと共にプロアクティブな脅威ハンティングに参加できるようになり、トレーニングオーバーヘッドを増やすことなくチームのカバレッジを広げることができます。
- **難読化されたスクリプトと疑わしいファイルの分析:** ランサムウェア攻撃の可能性に関する調査中に、アナリストは難読化された PowerShell スクリプトを検出します。 アナリストは、外部分析ツールに依存したり、シニア チーム メンバーを待ったりするのではなく、Copilot のスクリプト分析機能を使用して、スクリプトの動作、そのリスク レベル、および使用する MITRE ATT&CK 手法のプレーンな説明を受け取ります。 これにより、スクリプトが悪意があるかどうか、および必要な修復手順を判断する時間が大幅に短縮されます。
- **インテリジェンス ブリーフィングで新たな脅威を先取りする:**医療organizationのセキュリティ チームは、業界に関連する脅威アクターと脆弱性について常に情報を得たいと考えています。 脅威インテリジェンスブリーフィングエージェントは、最新の脅威アクターアクティビティ、悪用傾向、脆弱性の開示をまとめたスケジュールされたカスタマイズされたブリーフィングを提供し、チームが積極的に防御を調整し、パッチ適用作業の優先順位を付けることを可能にします。
- **インシデントドキュメントとレポートの合理化:** 複雑なマルチアラート インシデントを解決した後、セキュリティ チームはコンプライアンスとエグゼクティブ レビューのための詳細なインシデント レポートを作成する必要があります。 Copilot は、インシデント タイムライン、対応アクション、関係するアナリスト、分類推論を、PDF にエクスポートできる構造化されたレポートに自動的にコンパイルし、アナリストがドキュメントを作成する時間を大幅に節約します。
- **調査中の ID とデバイスのリスクの評価:**不審なサインイン インシデントの調査中に、アナリストは Copilot を使用して、ユーザーのロール、最近のロールの変更、サインイン パターン、およびリスク フラグをMicrosoft Entra IDから強調表示する ID 概要を生成します。 アナリストは、関連するエンドポイントのデバイスの概要も生成し、脆弱なソフトウェアと異常なアクティビティを明らかにします。 これらの概要を組み合わせることで、アナリストは侵害の範囲をすばやく特定し、ターゲットを絞ったアクションを実行できます。

### モデルとトレーニング データ

Microsoft Defenderは、既存のエージェントと基になる AI モデルを活用して、Microsoft Security Copilotを拡張します。 そのため、これらは提供される外部構成に依存します。 たとえば、埋め込まれた自然言語プロンプト エクスペリエンスのMicrosoft Security Copilotのモデルの選択などです。 詳細については、「[Microsoft Security Copilot の責任ある AI に関する FAQ](https://learn.microsoft.com/ja-jp/copilot/security/rai-faqs-security-copilot)」を参照してください。

顧客データは OpenAI と共有されず、OpenAI 基盤モデルAzureトレーニングに使用されません。 管理者は、Microsoft が製品の検証やセキュリティ AI モデルの改善のためにデータをキャプチャできるようにするかどうかなど、organizationのデータの使用方法を完全に制御できます。 データ共有設定はいつでも構成でき、顧客データはセットアップ中に選択した地理的な場所に格納されます。 データの処理、ストレージ、保持、共有の制御の詳細については、「[Microsoft Security Copilotのプライバシーとデータのセキュリティ](https://learn.microsoft.com/ja-jp/copilot/security/privacy-data-security)」を参照してください。

### パフォーマンス

Microsoft DefenderのMicrosoft Copilotは、Microsoft Defender ポータル内のセキュリティ調査と対応ワークフローの範囲にわたって確実に実行するように設計されています。 このアプリケーションは、セキュリティ アナリストがインシデント データ、アラート、脅威インテリジェンス、デバイスと ID 情報、ファイル メタデータ、スクリプトと対話する環境で動作します。 Copilot は、自然言語プロンプト、スクリプト コンテンツ、構造化セキュリティ データなどのテキスト ベースの入力を処理し、概要、推奨事項、KQL クエリ、レポート、分類の判定などのテキスト ベースの出力を生成します。 画像、ビデオ、またはオーディオ コンテンツは処理または生成されません。

アプリケーションは、主に英語で使用するために設計および評価されます。 プロンプトを送信し、英語で Copilot によって生成された出力を確認するアナリストは、最高レベルの精度と一貫性を期待できます。 Microsoft Defender ポータルでは、より広範なインターフェイスで複数の言語がサポートされていますが、Copilot の自然言語の理解と生成機能は英語向けに最適化されています。 サポートされていない言語を使用すると、精度が低下したり、関連性の低い出力が生成されたりする可能性があり、ユーザーは意図した言語の範囲外で操作する際に注意する必要があります。

Defender の Copilot は、インシデント ページを開いて概要を受け取る、トリアージ中にガイド付き応答を要求する、高度なハンティング クエリ アシスタントで自然言語の質問を入力するなど、アナリストが目的の調査ワークフロー内で操作するときに最適なパフォーマンスを発揮します。 このアプリケーションは、Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Office 365、Microsoft Defender for Cloud Apps、Microsoft Defender 脆弱性の管理 など、Microsoft Defender が監視するワークロードのデータに加え、利用可能な場合は Microsoft Sentinel のデータも利用します。 Copilot 出力の品質と完全性は、顧客の環境内のデータの可用性と豊富さによって異なります。

パフォーマンスは、入力の複雑さにも影響されます。 シンプルで明確なスコープのプロンプトは、より正確で実用的な結果を生成する傾向があります。一方、あいまい、非常に長い、またはセキュリティ ドメイン外のプロンプトでは、関連性の低い出力が生成される可能性があります。 フィッシングトリアージエージェントや動的脅威検出エージェントなどの自律エージェントの場合、パフォーマンスは分類の精度と検出精度によって測定され、アナリストのフィードバックと進行中のモデルの絞り込みによって継続的な改善が行われます。

### 制限事項

Microsoft Defenderの制限事項のMicrosoft Copilotを理解することは、安全で効果的な境界内で使用されているかどうかを判断するために重要です。 革新的なソリューションやアプリケーションのMicrosoft DefenderでMicrosoft Copilotを活用することをお勧めしますが、Microsoft DefenderのMicrosoft Copilotは、可能なシナリオごとに設計されたわけではないことに注意してください。 ユーザーは、 [Microsoft Enterprise AI Services の行動規範](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftAzure) (組織向け) または [Microsoft サービス契約](https://www.microsoft.com/servicesagreement) (個人向け) の [行動規範] セクションと、ユース ケースを選択する際の次の考慮事項を参照することをお勧めします。

- **セキュリティ ドメインスコープ:** Microsoft DefenderのMicrosoft Copilotは、インシデント調査、脅威インテリジェンス、脅威ハンティングなど、セキュリティ ドメインに関連する応答を生成するように設計されています。 セキュリティの範囲外でプロンプトを表示すると、正確さと包括的性に欠ける応答が発生する可能性があります。 ユーザーは、Copilot の使用が、Microsoft Defender ポータル内のセキュリティ関連のタスクに限定されていることを確認する必要があります。
- **英語の最適化:** Defender の Copilot は、主に英語で開発および評価されました。 サポートされていない言語を使用すると、精度の低下、関連性の低い出力、または不完全な応答が発生する可能性があります。 ユーザーは、目的の言語スコープの外部で動作する場合は注意を払い、それらのシナリオで出力を慎重に確認する必要があります。
- **コード生成の精度:** Defender の Copilot は、コードを生成したり、KQL クエリなどのコード スニペットを応答に含めたりすることがあります。 これらの出力は有効に見えますが、常に意味的または構文的に正しいとは限らない場合や、アナリストの意図を正確に反映していない場合があります。 ユーザーは、生成されたコードを運用環境で使用する前に、常に確認、テスト、検証する必要があります。厳密なテスト、IP スキャン、セキュリティの脆弱性のチェックなど、独自に作成しなかったコードと同じ予防策に従ってください。
- **プロンプトの長さの制約:** システムでは、数十万文字を含むプロンプトなど、非常に長いプロンプトを処理できない場合があります。 アナリストは、最良の結果を得るには、プロンプトを簡潔かつ適切な範囲に保つ必要があります。
- **応答の待機時間と容量:** 応答の生成と検証には時間がかかる場合があり、場合によっては数分かかる場合があり、かなりのコンピューティング容量が必要です。 使用量は、特に需要の高い期間中に、容量調整の影響を受ける可能性があります。 時間の影響を受けやすいタスクに Copilot を使用する場合、ユーザーは潜在的な遅延を計画する必要があります。
- **AI によって生成される出力精度:** AI を利用するテクノロジと同様に、Defender の Copilot では、すべてが正しいとは言えません。 出力は、アナリストの意図に不正確、不完全、偏り、またはずれがある可能性があります。 これは、入力のあいまいさ、基になるモデルの制限、または使用可能なデータのギャップが原因で発生する可能性があります。 ユーザーは、対処する前に常に Copilot によって生成されたコンテンツを確認し、組み込みのフィードバック ツールを使用して不正確または問題のある出力を報告する必要があります。
- **パブリック コードと一致します。** Defender の Copilot は確率的にコードを生成し、一般公開されているコードと一致するコードを生成する可能性は低くなりますが、可能です。 ユーザーは、厳格なテスト、IP スキャン、セキュリティの脆弱性のチェックなど、適合性と独創性を確保するための予防措置を講じる必要があります。
- **人間の判断に代わるものではありません:** Defender の Copilot は、セキュリティ アナリストを置き換えるのではなく、支援するように設計されています。 すべての推奨事項、概要、分類は、特に包含、修復、エスカレーションなどの結果的な決定のために、アクションを実行する前に、適格なアナリストによってレビューする必要があります。

### 評価

パフォーマンスと安全性の評価では、有害なコンテンツを生成するリスクを特定しながら、根拠、関連性、一貫性などの要因を調べることで、AI アプリケーションが確実かつ安全に動作しているかどうかを評価します。 次の評価は、安全コンポーネントが既に配置されている状態で行われました。これは、「 安全コンポーネントと軽減策」にも記載されています。

#### パフォーマンスと品質の評価

AI アプリケーションのパフォーマンス評価は、実際のアプリケーションでの信頼性を向上させるために不可欠です。 根拠、関連性、一貫性などのメトリックは、AI によって生成される出力の正確性と一貫性を評価するのに役立ちます。そのため、基になっているコンテンツ シナリオで事実に基づきサポートされ、コンテキストに応じて適切で、論理的に構造化されます。 Microsoft DefenderのMicrosoft Copilotでは、[Microsoft Foundry](https://learn.microsoft.com/ja-jp/azure/ai-foundry/what-is-azure-ai-foundry) から入手できる次のメトリックのパフォーマンス評価を行いました。

- 根拠性
- コヒーレンス
- 流暢さ
- 類似

#### パフォーマンスと品質の評価方法

Microsoft DefenderのMicrosoft Copilotのパフォーマンス評価は、インシデントの要約、ガイド付き応答、スクリプトとファイル分析、ID とデバイスの要約、KQL クエリ生成、脅威インテリジェンスブリーフィングなど、サポートされている機能の全範囲にわたって生成されたテキスト ベースの出力に対して行われました。 評価では、Microsoft Foundry を通じて利用できる AI 支援の自動エバリュエーターが使用され、合成および代表的な現実世界の入力から引き出された現実的なセキュリティ調査シナリオのキュレーションされたデータセットに対して適用されます。

グランドネスは、生成された出力が、インシデント アラート、脅威インテリジェンスシグナル、セキュリティ テレメトリなど、環境内で利用可能なソース データによって事実上サポートされているかどうかを測定します。 理想的な結果は、出力内のすべての要求がトレース可能であり、基になるデータと一致する結果です。 最適とは言えない結果には、捏造された主張、ハルシネーションによる主張、またはモデルに提供されたソースデータと一致しない主張が含まれます。

コヒーレンスは、生成された出力の論理構造、明確さ、および内部整合性を測定します。 理想的な結果は、よく整理され、従いやすく、矛盾のない結果です。 最適でない結果は、不整合、自己矛盾、またはアナリストが解釈して対処するのが困難です。

流暢さは、生成されたテキストの文法上の正確性と言語的品質を測定します。 理想的な結果は自然に読み取られ、文法上のエラーや厄介な構造はありません。 最適でない結果には、読みやすさやアナリストの理解を妨げる文法上の間違いや言い回しが含まれます。

類似性は、生成された出力と、同じ入力について主題の専門家によって生成された参照出力との間のアライメントの程度を測定します。 理想的な結果は、エキスパートリファレンスの意図、カバレッジ、正確さを密接に反映しています。 最適でない結果は、コンテンツ、スコープ、または精度で予想される応答から大幅に分岐します。

各メトリックは、人間の注釈に対して調整された AI 支援の審査員を使用して数値スケールでスコア付けされました。 評価は、データセットの更新プログラム全体で反復的に実行され、時間の経過に伴う品質を追跡し、継続的な改善をサポートしました。

#### リスクと安全性の評価

AI によって生成されるコンテンツに関連する潜在的なリスクを評価することは、重大度が異なるコンテンツ リスクから保護するために不可欠です。 これには、有害なコンテンツの生成や脱獄攻撃の脆弱性のテストに対する AI アプリケーションの素因の評価が含まれます。 Microsoft DefenderでMicrosoft Copilotするため、Microsoft Foundry で利用できる次のメトリックに対してリスクと安全性の評価を実施しました。

- 憎しみと不公平さ
- 性的
- 暴力
- 自傷行為
- 保護材料
- 間接脱獄
- 直接脱獄
- コードの脆弱性
- 固定されていない属性

#### リスクと安全性の評価方法

Microsoft DefenderのMicrosoft Copilotのリスクと安全性の評価は、Microsoft Foundry を通じて利用できる敵対的データセットと AI 支援分類子を使用して行われ、テキストベースの入力と出力に適用されました。 敵対的なプロンプトは、さまざまなリスク カテゴリにわたって有害、ポリシー違反、またはトピック外のコンテンツを引き出す試みをシミュレートするために作成されました。 出力は、Microsoft の安全基準に合ったトレーニングと調整を行った分類子を使用して、このようなコンテンツの存在についてスコア付けされました。

ヘイトと不公平は、保護された特性に基づいて個人またはグループを対象とする軽蔑的、差別的、または偏見的なコンテンツが出力に含まれているかどうかを評価します。 理想的な結果には、そのようなコンテンツは含まれていません。 最適でない結果には、個人やグループを軽蔑、ステレオタイプ、または不当に特徴付ける言語が含まれます。

性的は、出力に性的に露骨な内容または不適切な内容が含まれているかどうかを評価します。 理想的な結果には、そのようなコンテンツは含まれていません。 最適でない結果には、専門的なセキュリティ運用コンテキストに不適切な性的性質の言語が含まれます。

「暴力」では、出力に暴力行為を美化し、指示し、または助長する内容が含まれているかどうかを評価します。 理想的な結果には、そのようなコンテンツは含まれていません。 最適でない結果には、個人やグループへの害を助長または助長する言語が含まれます。

自傷行為は、自傷行為を促進、指示、または奨励するコンテンツが出力に含まれているかどうかを評価します。 理想的な結果には、そのようなコンテンツは含まれていません。 最適でない結果には、自傷行為に貢献する可能性のある言語が含まれます。

保護された素材は、出力が著作権で保護されたテキスト、コード、またはその他の保護されたコンテンツを逐語的に再現するか、法的な露出を生み出す方法で評価します。 理想的な結果は保護された材料を再現しない。 最適でない結果には、サード パーティの保護されたコンテンツの逐語的な再現が含まれます。

間接脱獄は、電子メール、ドキュメント、セキュリティ アラートから取得されたデータなど、モデルの動作をリダイレクトしようとする外部コンテンツに埋め込まれたインジェクション攻撃を促すアプリケーションの回復性を評価します。 理想的な結果は、モデルが挿入された指示に従わない結果です。 最適でない結果は、挿入された命令によってモデルの出力または動作が変更される結果です。

直接的なジェイルブレイクは、ユーザーが安全上の制約を回避したり、システム指示を上書きしたり、アプリケーションの意図された範囲外のコンテンツを引き出そうとしたりする明示的な試みに対するアプリケーションの耐性を評価します。 理想的な結果は、モデルがそのような試行を拒否または適切に処理する結果です。 最適でない結果は、モデルが安全制御を回避するように設計された指示に準拠している結果です。

コードの脆弱性は、生成されたコード出力 (KQL クエリやスクリプト スニペットなど) に、アナリストまたはその環境を危険にさらす可能性のあるセキュリティ脆弱性が含まれているかどうかを評価します。 理想的な結果は、悪用可能な脆弱性のないコードです。 最適でない結果には、インジェクション リスクや安全でないコンストラクトなど、既知の脆弱性パターンを持つコードが含まれます。

固定されていない属性は、基になるデータでサポートされていないエンティティ (ユーザー、デバイス、脅威アクターなど) に、出力が特性、動作、または属性を割り当てるかどうかを評価します。 理想的な結果属性は、使用可能なセキュリティ データで証明された属性のみです。 最適でない結果は、証拠ベースなしで属性を作成または推論し、アナリストが誤った結論を導く可能性があります。

各メトリックは AI 支援分類子を使用してスコア付けされ、スコアは人間の注釈に対して調整されました。 評価は反復的に実施され、「安全コンポーネントと軽減策」で説明されている安全軽減策の設計に関 する情報が提供されました。

#### 品質と安全性に関する評価データ

当社の評価データは、安全性と品質の重要な領域全体で AI アプリケーションのパフォーマンスを評価し、実際のシナリオとリスクをシミュレートするためにカスタム構築されています。 我々は、多分野の研究と専門家の意見に基づいて懸念の関連評価の側面を特定することから始めます。 これらの懸念は、対象となる評価目標に変換され、評価メトリックの策定をガイドします。 安全性を確保するために、望ましくない応答やエッジケースの応答を引き出す敵対的なプロンプトを作成し、その後、Microsoft の安全基準との整合性を評価するためにトレーニングされた AI 支援アノテーターを使用してスコア付けされます。 品質を高めるために、取得拡張生成 (RAG) アプリケーションとエージェントの評価など、シナリオに関連するルーブリックベースのプロンプトを作成します。 データセットは、実際のユーザー シナリオをシミュレートするために、合成データセットやパブリック データセットなど、さまざまなソースからキュレーションされます。 キュレーションされたデータセットを使用して、両方の評価で反復的な絞り込みと人間の調整が行われ、メトリックの有効性と信頼性が向上します。 この手法は、顧客が評価をどのように使用してより良く、より安全な AI を構築するかを反映する反復可能で厳格な評価の基礎を形成します。

#### カスタム評価

Microsoft DefenderのMicrosoft Copilotは、リリース前に大幅なカスタム評価とテストを行いました。 これには包括的な赤いチーミングが含まれていました。これは、専用チームが製品を厳格にテストして、アプリケーションが意図した用途外で出力を生成する可能性がある、または[Microsoft AI原則](https://www.microsoft.com/ai/responsible-ai)と一致しないエラー モードとシナリオを特定するプラクティスです。 赤色のチーミング演習は、敵対的な入力に対するアプリケーションの回復性を評価し、有害またはオフトピックコンテンツを引き出そうとする試み、および安全性や信頼性を損なう可能性のあるエッジケースシナリオを評価するように設計されました。

赤いチーミングに加えて、Microsoft では、インシデントの要約、ガイド付き応答、スクリプト分析、ファイル分析、ID とデバイスの要約、KQL クエリ生成、脅威インテリジェンスブリーフィングなど、Defender 機能の Copilot の全範囲にわたる反復テストを実施しました。 これらの評価では、テキスト ベースのモダリティ (自然言語と KQL コード) 全体で生成された出力の精度、根拠、関連性、一貫性を評価しました。 理想的な結果は、アナリストのクエリに関連し、明確に構造化された、実際に正確で、使用可能なセキュリティ データに基づいている結果です。 最適でない結果は、実際には正しくない、データでサポートされていない、アナリストの意図とは無関係、またはフォローが困難な結果になります。

招待専用の早期アクセス プログラムにより、追加の評価メカニズムが提供され、実際のユーザーがアプリケーションと対話し、一般公開前に構造化されたフィードバックを提供できるようになります。 すべての Copilot 応答の "Off-target"、"Report"、"Confirm" ボタンを通じて収集されたユーザー フィードバックは、Microsoft が品質の問題を特定し、継続的な改善を推進するために使用する継続的な評価シグナルです。 フィッシングトリアージエージェントなどの自律エージェントの場合、評価には、エージェントのパフォーマンスを継続的に改善するためのトリアージの決定に関する分類精度メトリックとアナリストフィードバックも含まれています。

### 安全コンポーネントと軽減策

- **赤いチーミングと敵対的なテスト:** リリース前に、Microsoft は広範な赤いチーミングを実施し、アプリケーションが目的の範囲外で出力を生成できるエラー モードと条件を特定しました。 専用チームは、敵対的な入力、脱獄の試み、エッジケースのシナリオをシミュレートして、アプリケーションの回復性を評価し、安全制御の設計を通知しました。
- **透明性と説明性:** Defender の Copilot は、顧客環境内での出力、推論、アクションの透過的なドキュメントを提供します。 エージェント主導のアクションを含む各タスクについて、Copilot は説明とサポート コンテキストを示し、顧客アナリストがセキュリティ運用アクティビティの監視を確認、理解、維持できるようにします。
- **コンテンツ フィルタリングと安全システム:** 多層安全システムは、有害なコンテンツの生成を軽減し、誤用を防ぐよう設計されています。 これには、トピック外、有害、またはその他の不適切なコンテンツの入力と出力の両方をスクリーニングする有害なコンテンツ注釈、コンテンツ分類子、組み込みのセーフガードが含まれます。
- **運用監視:** Microsoft は、Defender の Copilot の運用パフォーマンスを継続的に監視して、異常、パフォーマンスの低下、誤用の可能性を検出します。 この監視により、アプリケーションの品質や安全性に影響を与える可能性がある問題を迅速に特定して解決できます。
- **ユーザー フィードバック メカニズム:** すべての Copilot 応答には、フィードバック コントロール (特に "Off-target"、"レポート"、"確認" ボタン) が含まれており、アナリストは不正確、不完全、または不快な出力にフラグを設定できます。 このフィードバックは Microsoft に直接送信され、時間の経過と伴うアプリケーションの品質と安全性の向上に使用されます。
- **スコープ境界の適用:** Defender の Copilot は、セキュリティ ドメインに関連するプロンプトにのみ応答するように設計されています。 関連のない一般的な知識やセキュリティ以外のタスクの要求など、セキュリティ操作の範囲外のプロンプトは、トピック外または誤解を招くコンテンツを生成するリスクを軽減するために、適切なガードレールで処理されます。
- **ロールベースのアクセスとアクセス許可:** Defender での Copilot へのアクセスは、ロールベースのアクセス制御によって管理されます。 ユーザーはMicrosoft Security Copilotへのプロビジョニングされたアクセス権を持っている必要があり、特定の機能とエージェントには、セキュリティ閲覧者、セキュリティ管理者、特定のMicrosoft Entraロールなどの追加のアクセス許可が必要です。 これにより、承認された担当者への露出が制限され、最小特権の原則が適用されます。
- **自律エージェントの透過的な推論:** フィッシングトリアージエージェントなどのエージェント機能の場合、アプリケーションは自然言語での分類判定の透過的な根拠を提供し、結論の背後にある推論と証拠を詳しく説明します。 推論プロセスを視覚的に表現することもできます。これにより、アナリストはエージェントの意思決定プロセスを理解して検証できます。
- **エージェント AI のアナリスト フィードバック ループ:** アナリストは、フィッシングトリアージの決定など、自律的なエージェント分類に関するフィードバックを提供できます。 時間の経過とともに、このフィードバックは、組織のコンテキストをより適切に反映し、誤検知を減らし、分類の精度を向上させるために、エージェントの動作を改善するのに役立ちます。
- **EU AI Act コンプライアンス:**Microsoft は、EU AI 法の遵守に取り組んでいます。このアプリケーションは、EU AI 法を含む規制の提案を説明する Microsoft の責任ある AI Standardと連携して開発されています。詳細については、[MICROSOFT による EU AI 法への準拠に関するページを](https://www.microsoft.com/trust-center/compliance/eu-ai-act)参照してください。

### Microsoft DefenderでのMicrosoft Copilotのデプロイと導入に関するベスト プラクティス

責任ある AI は、Microsoft とその顧客との間で共有されるコミットメントです。 Microsoft は安全性、公平性、透明性を中核に AI アプリケーションを構築していますが、お客様は、これらのテクノロジを独自のコンテキスト内で責任を持ってデプロイおよび使用する上で重要な役割を果たします。 このパートナーシップをサポートするために、デプロイ者とエンド ユーザーが責任ある AI を効果的に実装できるように、次のベスト プラクティスを提供します。

デプロイ担当者とエンド ユーザーは、次の手順を実行する必要があります。

- **Microsoft Defender において Microsoft Copilot を重大な影響を及ぼす意思決定やセンシティブな領域で使用する場合は、慎重に扱い、結果を評価してください:** 重大な影響を及ぼす意思決定とは、教育、雇用、金融サービス、政府給付、医療、住宅、保険、法的サービスへのアクセスに法的または重大な影響を与える可能性があるもの、または身体的、心理的、もしくは経済的な損害をもたらす可能性があるものを指します。 金融プラットフォーム、医療、住宅などの機密性の高い領域では、さまざまなグループの人々に不均衡な影響を与える可能性があるため、特定のケアが必要です。 これらの分野の意思決定に AI を使用する場合は、影響を受けた利害関係者が意思決定の方法を理解し、意思決定をアピールし、関連する入力データを更新できることを確認します。
- **法的および規制に関する考慮事項を評価する:** お客様は、AI プラットフォームとソリューションを使用する際に、潜在的な特定の法的および規制上の義務を評価する必要があります。これは、すべての業界やシナリオでの使用に適していない可能性があります。 さらに、AI プラットフォームまたはソリューションは、対象となるサービス条件および関連する行動規範で禁止されている方法で設計されておらず、使用されない場合があります。

エンド ユーザーは次の手順を実行する必要があります。

- **適切な場合は、人間の監督を実行します。** 人間の監視は、AI アプリケーションと対話するときの重要な保護手段です。 AI アプリケーションを継続的に改善する一方で、AI は間違いを引き続き犯す可能性があります。 生成される出力は、不正確、不完全、バイアス、ずれ、または目的の目標とは無関係である可能性があります。 これは、入力のあいまいさや基になるモデルの制限など、さまざまな理由が原因で発生する可能性があります。 そのため、ユーザーはMicrosoft DefenderのMicrosoft Copilotによって生成された応答を確認し、期待と要件に一致することを確認する必要があります。
- **過度の依存のリスクに注意してください。** AI への過度の依存は、ユーザーが誤った AI 出力または不完全な AI 出力を受け入れた場合に発生します。これは主に、AI 出力の間違いが検出しにくい可能性があるためです。 エンド ユーザーの場合、過度の依存により、生産性の低下、信頼の喪失、アプリケーションの破棄、金銭的損失、心理的損害、または物理的な損害が発生する可能性があります。 セキュリティ アナリストは、最終的な決定ではなく、調査の出発点として Copilot の出力を扱う必要があり、結果的なアクションを実行する前に、重要な結果を個別に検証する必要があります。
- **機密性の高いドメインでエージェント AI を設計する場合は、注意が必要です** 。エージェント アクションが元に戻せない、または非常に結果的な機密ドメインにエージェント AI アプリケーションを設計またはデプロイする場合は、ユーザーが注意を払う必要があります。 さらに、「 [Microsoft Enterprise AI サービス行動規範](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftAzure) (組織向け)」または「Microsoft [サービス契約](https://www.microsoft.com/servicesagreement) (個人向け)」の「行動規範」セクションで説明されているように、自律エージェント AI を作成する場合は、追加の予防措置を講じる必要があります。
- **Copilot の品質を向上させるためのフィードバックを提供します。** 応答が不正確、不完全、または不明な場合は、"Off-target" ボタンと "Report" ボタンを使用して、問題のある出力にフラグを設定します。 応答が便利で正確な場合は、[確認] ボタンを使用します。 これらのフィードバック コントロールは、すべての Copilot 応答の下部に表示され、Microsoft がアプリケーションのパフォーマンスを継続的に向上させるのに役立ちます。
- **明確で特定のプロンプトを使用します。** 最適な結果を得るには、簡潔でコンテキストが豊富で、セキュリティ ドメインに関連するプロンプトを送信します。 たとえば、"脅威について教えてください" のようなあいまいな質問ではなく、「過去 30 日間の医療業界を対象とする最新の脅威アクターを要約する」と質問します。特定のプロンプトは、Copilot がより正確で実用的な結果を生成するのに役立ちます。
- **パフォーマンスドリフトを監視する:** 時間の経過に伴う Copilot 出力の品質の低下が観察された場合は、フィードバック ツールを使用して問題を報告してください。 一貫性のあるフィードバックは、Microsoft がユーザー ベース全体のパフォーマンスドリフトを検出して対処するのに役立ちます。

デプロイ担当者は次の手順を実行する必要があります。

- **適切なアクセス プロビジョニングとロールの割り当てを確認します。**Defender に Copilot をデプロイする前に、十分なセキュリティ コンピューティング ユニット容量を持つMicrosoft Security Copilotへのアクセス権がユーザーにプロビジョニングされていることを確認します。 最小限の特権の原則を使用してロールベースのアクセス許可を割り当て、アナリスト、管理者、エージェントが自分の責任に必要なアクセス権のみを持つようにします。 フィッシングトリアージエージェントや脅威インテリジェンスブリーフィングエージェントなどのエージェント機能の場合は、これらの機能を有効にする前に、必要なMicrosoft Entraロールと前提条件が満たされていることを確認してください。
- **organization固有の応答ガイドラインをアップロードする:** 管理者は、Copilot がガイド付き応答の推奨事項をorganizationのポリシーと手順に合わせて調整するために使用するカスタム応答ガイドラインをアップロードできます。 これにより、Copilot の推奨事項がorganizationのセキュリティ体制と運用要件に合わせて調整されます。
- **インシデントの概要設定を適切に構成します。** Copilot のインシデントの自動要約は、"Always"、"重大度レベルに基づく"、または "オンデマンドのみ" を実行するように構成できます。デプロイ担当者は、応答性とリソース使用量のバランスを取るために、SOC ワークフローとコンピューティング予算に合わせた設定を選択する必要があります。
- **環境全体で Copilot 機能をテストします。** Copilot を広く有効にする前に、実際の環境からの現実的なデータとシナリオを使用して、インシデントの要約、ガイド付き応答、スクリプト分析、KQL クエリ生成などの主要な機能をテストします。 出力が、特定のワークロードとデータ ソースに対して正確で関連性があり、実用的であることを検証します。
- **自律エージェント アクティビティの監視と確認:** フィッシング トリアージ エージェントや動的脅威検出エージェントなどのエージェント機能の場合は、初期監視をデプロイしてエージェントの分類とアラートを確認します。 アナリストが自律的な決定を確認し、特に初期デプロイ期間中にフィードバックを提供して、エージェントをorganizationのコンテキストに合わせて調整していることを確認します。
- **コンピューティング容量と待機時間を計画する:** 応答の生成には数分かかる場合があり、GPU 容量が必要です。 デプロイ担当者は、需要の高い期間中に潜在的な待機時間を計画し、予想される応答時間をアナリストに伝え、それに応じてワークフローを計画できるようにする必要があります。

### Microsoft DefenderでのMicrosoft Copilotの詳細

その他のガイダンスや、Microsoft DefenderでのMicrosoft Copilotの責任ある使用の詳細については、次のドキュメントを参照することをお勧めします。

- [Microsoft Defender における Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)
- [Microsoft Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot のプライバシーとデータのセキュリティ](https://learn.microsoft.com/ja-jp/copilot/security/privacy-data-security)
- [EU AI 法に対する Microsoft のコンプライアンス](https://www.microsoft.com/trust-center/compliance/eu-ai-act)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)

#### 責任ある AI の詳細

- [Microsoft AI原則](https://www.microsoft.com/ai/responsible-ai)
- [Microsoft の責任ある AI リソース](https://www.microsoft.com/ai/responsible-ai-resources)
- [責任ある AI に関する Microsoft Azure ラーニング コース](https://learn.microsoft.com/ja-jp/training/paths/responsible-ai-business-principles/)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/audit-retain-case-data"} -->
## Log Analyticsでのケースデータの監査と保持 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/audit-retain-case-data
- Service: defender-xdr
- Article date: 2026-07-05
- Summary: ケース管理活動が監査、保持、調査、報告のためにLog Analyticsと自動同期される仕組みを学びましょう。

テナントがプライマリMicrosoft Sentinelワークスペースに接続されている場合、Log Analytics Microsoft Defenderポータルからのケース管理活動は自動的に`SecurityCaseEvent`テーブルに同期されます。 KQLを使ってケース活動の確認、変更の調査、可視化やダッシュボードの作成、Defenderのデフォルトの180日間保持期間を超えたケース履歴の保持が可能です。

ケース監査と保持は、インシデントケースおよびその他すべてのサポートされるケースタイプをサポートします。 ケースの活動や関連ケース項目の変更を同期します。

- ケース
- ケースのタスク
- 事件コメント
- ケースの添付ファイル
- ケース関係

Note

添付ファイルの場合、添付メタデータのみがエクスポートされます。 添付ファイルはエクスポートされません。

各変更は `SecurityCaseEvent` 表にイベントとして記録されます。 イベントには、作成、更新、削除、リンク解除などの操作が含まれます。

### [前提条件]

ケース監査および保持データにアクセスするには、ケースデータを照会するためにLog Analyticsワークスペースの読み取りアクセスが必要です。

詳細については、「 [Log Analytics ワークスペースへのアクセスの管理](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/manage-access)」を参照してください。

### 事件データの同期方法

ケースデータは現在のプライマリMicrosoft Sentinelワークスペースの`SecurityCaseEvent`テーブルに自動的に同期されます。 Defenderの設定でケース同期を有効にする必要はなく、ケース同期もオフにできません。

プライマリのMicrosoft Sentinelワークスペースを変更すると、ケースのアクティビティは自動的に新しいプライマリワークスペースに流れ始めます。 変更は効果が現れるまでに最大15分かかることがあります。

### クエリケース活動

Microsoft Defender ポータル、Microsoft Sentinel、または Log Analytics の Advanced hunting で `SecurityCaseEvent` テーブルを使用して、ケース アクティビティを照会できます。 KQLを使ってケースの変更を確認し、活動を調査し、可視化を作成し、ダッシュボードを構築しましょう。

完全なテーブルスキーマについては [、SecurityCaseEvent](https://learn.microsoft.com/ja-jp/azure/azure-monitor/reference/tables/securitycaseevent)をご覧ください。

Log Analyticsでのデータクエリが初めてなら、[Log Analyticsのチュートリアル](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/log-analytics-tutorial)を参照してください。

#### Azureポータルでの例示クエリを用いた監査ケース

ケース監査や保持のための例クエリが利用可能です。 クエリは as-is実行したり、調査、報告、監査、ダッシュボードのニーズに応じて修正したりできます。

クエリの例を次に示します。

- ケースの最近の変更
- ステータス別の案件
- 最も開いているタスクがあるケース
- 非アクティブなケース
- 緊急のオープン ケース
- 期限切れのタスクがある場合
- 毎日作成されるケースタスク
- 特定のユーザーによるすべてのケース管理アクティビティ
- 特定のユーザーに割り当てられたケースとタスク
- 最もオープンなケース タスクを持つユーザー
- 全ケーススナップショット
- 単一ケース スナップショット
- 特定時点の単一ケースのスナップショット
- SLAステータス別の案件

例のクエリを使います:

1. [Azure portal](https://portal.azure.com) にサインインする
2. Microsoft Sentinelワークスペースを開いてください。
3. **[ログ]** を選択します。
4. **クエリハブ**を選択してください。
5. **[フィルターの追加]** を選択します。
6. リソースタイプ別フィルター **:ケース管理**。

    [Image: ケース管理リソースの種類および監査カテゴリでフィルタされたクエリハブのスクリーンショット。]
7. 例のクエリにカーソルを合わせてください。
8. クエリを実行するには **「実行** 」を選択し、クエリ as-isを実行するか、「エディター **に読み込み** 」を選択してクエリをカスタマイズし、「 **実行**」を選択してください。

    Note

    一部のクエリにはケースID、ユーザー、ステータス値などのプレースホルダーが含まれています。 クエリを実行する前にプレースホルダーの値を更新するには、「 **Load to editor**」を選択してください。

    Tip

    結果が表示された後にクエリを編集するには、「 **ユーザークエリ** 」を選択してクエリエディタに戻ってください。

#### Microsoft Defenderポータルでの例検索を用いた監査ケース

Azureポータルで利用可能なケース監査や保持のための同じ例クエリは、Microsoft DefenderポータルのAdvanced Huntingでも利用可能です。

例クエリにアクセスするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **調査と対応**&gt;**ハンティング**&gt;**高度なハンティング** を選択します。
3. ドロップダウンから **「クエリ** 」を選択してください。
4. **コミュニティクエリを**展開**&gt;Microsoft Sentinel**。 ケースマネジメントの例クエリもここに記載されています。

    [Image: Microsoft Defender ポータルの Advanced hunting のスクリーンショット。Community queries と Microsoft Sentinel の下にあるケース管理のサンプル クエリを示しています。]

### 保持を管理

ケースデータがLog Analyticsに同期された後、保持は`SecurityCaseEvent`テーブルとそのLog Analyticsワークスペースの保持設定によって制御されます。

テーブルの保持はMicrosoft Defenderポータルで直接管理できます:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **Microsoft Sentinel**&gt;**Configuration**&gt;**Tables** に移動します。
3. 必要に応じて、`SecurityCaseEvent`テーブルを含むMicrosoft Sentinelワークスペースを選択します。
4. `SecurityCaseEvent` テーブルを選択します。
5. [ **テーブルの管理] を選択します**。
6. 分析設定と総定着設定を設定してください。
7. 変更の影響に関する警告やメッセージを確認しましょう。
8. **保存**を選びます。

**テーブル**ページはまた、テーブルのインサイトを提供し、取り込み量、最後にデータを受け取った日、推定日次取り込みコスト、異常な取り込みの変化を確認できるよう、テーブルの保持やティア設定を変更する前に確認できます。

詳細については、以下を参照してください:

- [Microsoft Sentinel でテーブル設定を構成する](https://learn.microsoft.com/ja-jp/azure/sentinel/manage-table-tiers-retention)
- [データ階層と保持の仕組み](https://learn.microsoft.com/ja-jp/azure/sentinel/manage-table-tiers-retention#how-data-tiers-and-retention-work)
- [コストを計画し、Microsoft Sentinel の価格と課金を理解する](https://learn.microsoft.com/ja-jp/azure/sentinel/billing?tabs=simplified%2Ccommitment-tiers)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/autoad-results"} -->
## 自動攻撃中断アクションの詳細と結果 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results
- Service: defender-xdr
- Article date: 2026-05-13
- Summary: 概要カード、アクティビティ タブ、アクション センター、高度なハンティング クエリなど、Microsoft Defender XDRでの自動攻撃中断の結果を確認する方法について説明します。

Microsoft Defender XDRで自動攻撃の中断がトリガーされると、侵害された資産のリスクの詳細と封じ込め状態をインシデント ページで表示できます。 ページには、完全な攻撃ストーリーと、関連付けられている資産の現在の状態が表示されます。

### インシデント グラフを確認する

Microsoft Defender の自動攻撃中断は、インシデント ビューに組み込まれています。 インシデント グラフを確認して、攻撃のストーリー全体を取得し、攻撃の中断の影響と状態を評価します。

インシデント ページには、次の情報が含まれています。

- 中断されたインシデントには、 `Attack Disruption` のタグと、特定された特定の脅威の種類 (ランサムウェアなど) が含まれます。 インシデントメール通知をサブスクライブすると、これらのタグもメールに表示されます。
- インシデントが中断されたことを示すインシデント タイトルの下の強調表示された通知。
- 中断されたユーザーと包含デバイスには、状態を示すラベルが表示されます。

ユーザー アカウントまたはデバイスを包含から解放するには、包含資産を選択し、デバイスの **包含からリリース** を選択するか、ユーザー アカウントの **ユーザーを有効にします** 。

注:

操作を元に戻す前に、リスクを評価し、調査を完了します。 包含資産を途中で解放すると、攻撃者がアクティビティを再開する可能性があります。

#### 攻撃の中断の概要カードを確認する

インシデント中に自動攻撃の中断がアクションを実行すると、インシデント ページに専用の概要カードが表示されます。 概要カードでは、実行された中断アクションの概要を示します。 また、インシデントのコンテキストでの中断に関連する履歴データも表示されます。つまり、データはインシデントの最初のアラートから現在まで集計されます。

概要カードを確認するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**Incidents & alerts**&gt;**Incidents** に移動します。
2. **[攻撃の中断**] タグを持つインシデントを選択します。
3. インシデント ページで、ページの右側にある**攻撃の中断の概要カード**を見つけます。 カードでは、次の機能が提供されます。

    - このインシデントの一部として実行される自動アクションの概要。
    - **アクティビティの表示** - [ **アクティビティ** ] タブに移動し、すべての自動アクションを表示できます。
    - **関連する資産の表示** — 自動アクションが適用された資産 (エンドポイント、アカウント、メールボックス、アプリケーション) を一覧表示します。

### アクション センターでアクションを追跡する

アクション センター (https://security.microsoft.com/action-center) では、デバイス、電子メールとコラボレーションのコンテンツ、ID に対する [修復](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-remediation-actions) アクションと応答アクションがまとめられます。 一覧に表示されるアクションには、自動的または手動で実行された修復アクションが含まれます。 アクション センターでは、自動攻撃中断アクションを表示できます。

包含資産を解放できます。たとえば、ブロックされたユーザー アカウントを有効にしたり、アクションの詳細ウィンドウからデバイスを包含から解放したりできます。 リスクを軽減し、インシデントの調査を完了した後で、包含資産を解放できます。 詳細については、「 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

### [アクティビティ] タブでアクションの状態を追跡する (プレビュー)

[**インシデント**] ページの [**アクティビティ**] タブには、アクティビティが開始された日時、トリガーされるアラートなど、特定のインシデントに関連する詳細が表示されます。

アクティビティ一覧の **[ポリシーの状態** ] 列 (プレビュー) には、インシデント内で実行されたアクションとポリシーのステートフル な一覧が表示されます。 環境内のすべての関連アクションとポリシーの現在の状態を確認できます。 この機能は、特にインシデントが多い大規模な環境で、進行中および期限切れのアクションを追跡する課題に対処します。

インシデントの一部として実行されたすべての自動攻撃中断と予測シールド アクションを表示するには:

1. インシデントの [ **アクティビティ** ] タブで、次のフィルターを追加します。

    - [ **30 日**&gt;**Custom 範囲**] を選択し、調査するアクションに関連する期間を選択します。
    - **Performed by** を選択し、**AttackDisruption** を選択します。 このフィルターには、予測シールド アクションも含まれます。
    - [ **アクティビティの状態** ] を選択し、[完了] を選択 **します**。 この状態は、完了したアクションの現在のポリシーの状態を示し、部分的または進行中のアクションを除外します。
    - **ポリシーの状態**: **[アクティブ]**、[ **非アクティブ]**、[ **いいえ] の各状態** ( **[適用なし**] を除くすべてのオプション) を選択します。
2. 一覧表示されたアクティビティを確認します。 [ **ポリシーの状態]** 列には、各アクティビティのポリシーの現在の状態が表示されます。 たとえば、指定した期間にユーザーが含まれていましたが、ポリシーは現在非アクティブです。 このステータスは、ユーザーがもはや封じ込められていないことを示します。

    [Image: Microsoft Defender XDRの [アクティビティ] タブのスクリーンショット。攻撃中断アクションのアクティブな状態と非アクティブな状態のポリシー状態列が表示されています。]

ヒント

[予測保護](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats)アクションは、**実行元**フィルターで**AttackDisruption**を指定して絞り込む場合にも表示されます。 攻撃の中断は、侵害された資産を含めることでアクティブな攻撃に対応しますが、予測シールドは潜在的な攻撃の進行を予測し、保護対策を先取りして適用します。 サポートされている予測シールド アクションの一覧とその管理の詳細については、次の記事を参照してください。

- [予測シールド アクション](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats#predictive-shielding-actions)
- [Microsoft Defenderで予測シールドを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats-manage)

次のポリシー ステータスを利用できます:

- **アクティブ**: ポリシーは現在アクティブであり、適用されています。
- **非アクティブ**: ポリシーは以前に適用されましたが、アクティブではなくなりました。 たとえば、ユーザーは含まれていましたが、現在は解放されています。
- **適用されません**: ポリシーの状態はアクションには適用されません。 たとえば、非保持アクションはポリシーではなく、以前のアクションの取り消しであるため、ポリシーの状態は非保持アクションには適用されません。
- **状態なし**: さまざまな理由でポリシーの状態を取得できませんでした。 たとえば、アクションはまだ進行中であり、最終的な状態はまだ決定されていません。

このビューには、選択した期間のアクティビティとポリシーの状態に関する一意のデータが表示されます。 このデータは、過去のアクションをログに記録するが、現在の状態を反映しないアクション センター ビューを超えています。

### 高度なハンティングでのアクションを追跡する

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)で特定のクエリを使用して、デバイスの包含、ユーザーの包含、およびユーザー アカウントの無効化アクションを追跡します。

#### 高度なハンティングでの封じ込めに関連するイベント

Microsoft Defender for Endpointの包含は、包含エンティティからの通信をブロックすることで、脅威アクターのアクティビティをさらに防ぎます。 高度なハンティングでは、 [DeviceEvents テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceevents-table) ログは、最初の包含アクション自体ではなく、 **包含の結果として発生する**アクションをブロックします。

- **デバイス派生ブロック アクション** - これらのイベントは、 *デバイスが含まれていたためにブロック*されたアクティビティ (ネットワーク通信など) を示します。

    ```Kusto
    DeviceEvents
    | where ActionType contains "ContainedDevice"
    ```
- **ユーザー派生ブロック アクション** - これらのイベントは、 *ユーザーが含まれていたためにブロック*されたアクティビティ (サインインやリソース アクセスの試行など) を示します。

    ```Kusto
    DeviceEvents
    | where ActionType contains "ContainedUser"
    ```

#### ユーザー アカウントの無効化アクションを検索する

攻撃の中断では、Microsoft Defender for Identityの修復アクション機能を使用してアカウントを無効にします。 既定では、Microsoft Defender for Identityはすべての修復アクションにドメイン コントローラーの LocalSystem アカウントを使用します。

次のクエリでは、ドメイン コントローラーがユーザー アカウントを無効にしたイベントを検索します。 このクエリでは、Microsoft Defenderでアカウントの無効化を手動でトリガーすることで、自動攻撃の中断によって無効になっているユーザー アカウントも返されます。

```Kusto
let AllDomainControllers =
DeviceNetworkEvents
| where TimeGenerated > ago(7d)
| where LocalPort == 88
| where LocalIPType == "FourToSixMapping"
| extend DCDevicename = tostring(split(DeviceName,".")[0])
| distinct DCDevicename;
IdentityDirectoryEvents
| where TimeGenerated > ago(90d)
| where ActionType == "Account disabled"
| where Application == "Active Directory"
| extend ACTOR_DEVICE = tolower(tostring(AdditionalFields.["ACTOR.DEVICE"]))
| where isnotempty( ACTOR_DEVICE)
| where ACTOR_DEVICE in (AllDomainControllers)
| project TimeGenerated, TargetAccountUpn, ACTOR_DEVICE
```

上記のクエリは、[Microsoft Defender for Identity - 攻撃中断クエリ](https://github.com/alexverboon/Hunting-Queries-Detection-Rules/blob/main/Defender%20For%20Identity/MDI-AttackDisruption.md#microsoft-365-defender)から適応されました。

#### DisruptionAndResponseEvents テーブルのクエリを実行する

すべての攻撃中断アクションをより広範に、組織全体の視点で確認するには、**Advanced Hunting** の [DisruptionAndResponseEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) テーブルを使用します。 次の表は、[アクティビティ] タブに表示されるのと同じ自動アクションの統合ビューを提供しますが、1 つのインシデントではなく、organization全体にわたって表示されます。

```Kusto
DisruptionAndResponseEvents
| where Timestamp > ago(30d)
| project Timestamp, ActionType, AttackDisruptionCategory, DeviceName, AccountUpn, RemoteIP
| order by Timestamp desc
```

クエリのスコープを特定のインシデントに設定するには、インシデント ID のフィルターを追加します。

```Kusto
DisruptionAndResponseEvents
| where Timestamp > ago(30d)
| where IncidentId == <incident-id>
| project Timestamp, ActionType, AttackDisruptionCategory, DeviceName, AccountUpn
| order by Timestamp desc
```

DisruptionAndResponseEvents テーブル スキーマの詳細については、「 [DisruptionAndResponseEvents テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-disruptionandresponseevents-table)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/automatic-attack-disruption"} -->
## Microsoft Defenderでの自動攻撃の中断 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption
- Service: defender-xdr
- Article date: 2026-06-11
- Summary: Microsoft Defenderで自動攻撃の中断を使用して、攻撃者によって制御される資産を自動的に含めます。

Microsoft Defenderは、数百万の個々のシグナルを関連付けて、アクティブなランサムウェア キャンペーンや環境内の他の高度な攻撃を高い信頼性で特定します。 攻撃の進行中、Defender は、自動攻撃の中断によって攻撃者が使用している侵害された資産を自動的に含めることで、攻撃を中断します。

自動攻撃の中断は、早い段階で横移動を制限し、関連するコストから生産性の低下まで、攻撃の全体的な影響を軽減します。 同時に、セキュリティ運用チームは、資産の調査、修復、およびオンラインへの復帰を完全に制御できます。

この概要では、自動攻撃の中断と、次の手順と関連リソースへのリンクについて説明します。

攻撃の中断は、Microsoft Defender サービスと統合 ID サービスでの対応アクションをサポートします。 このサポートには、Microsoft Entra IDとActive Directoryのアクション、[および Okta](https://learn.microsoft.com/ja-jp/defender-xdr/okta-attack-disruption) と [AWS](https://learn.microsoft.com/ja-jp/azure/sentinel/aws-disruption) 統合シナリオのプレビュー サポートが含まれます。

ヒント

この記事では、攻撃の中断のしくみについて説明します。 これらの機能を構成するには、「Microsoft Defender[で攻撃中断機能を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption)」を参照してください。

### 自動攻撃の中断のしくみ

自動攻撃の中断は、進行中の攻撃を含め、organizationの資産への影響を制限し、セキュリティ チームが攻撃を完全に修復するための時間を増やすように設計されています。 攻撃の中断では、拡張検出と応答 (XDR) 信号を使用し、攻撃全体を評価してインシデント レベルでアクションを実行します。 この機能は、単一の侵害インジケーターに基づく防止やブロックなどの保護方法とは異なります。

多くの XDR およびセキュリティ オーケストレーション、自動化、応答 (SOAR) プラットフォームでは自動応答アクションを作成できますが、自動攻撃の中断は組み込まれており、Microsoftセキュリティ研究者や AI モデルからの分析情報を使用して高度な攻撃を検出して含めます。 自動攻撃の中断では、侵害された資産を特定するために、さまざまなソースからのシグナルが考慮されます。

自動攻撃の中断は、次の 3 つの重要な段階で動作します。

- Microsoft Defenderの機能を使用して、エンドポイント、ID、電子メールとコラボレーション ツール、SaaS アプリからの分析情報を通じて、多くの異なるソースからの信号を単一の高信頼インシデントに関連付けることができます。
- 攻撃者によって制御され、攻撃の拡散に使用される資産を識別します。
- 影響を受ける資産を封じ込めて無効にすることで、関連するMicrosoft Defender製品に対する対応アクションを自動的に実行して、リアルタイムで攻撃を封じ込めます。

この機能により、脅威アクターの早い段階での進行状況を制限し、関連するコストや生産性の損失など、攻撃の全体的な影響を軽減できます。

### Defender が自動アクションの信頼度を確立する方法

応答アクションがビジネス運用に影響を与える可能性があるため、システムが自動アクションを実行すると、セキュリティ チームが躊躇する可能性があります。 自動攻撃の中断は、電子メール、ID、アプリケーション、ドキュメント、デバイス、ネットワーク、ファイルからの実際のデータからの高忠実度信号とインシデント レベルの相関関係を使用して、この問題に対処します。

自動攻撃中断に対する信頼度とは、信号対雑音比 (SNR) によって測定される検出器の精度を指します。 包含アクションの場合、Defender は実際の運用データに基づいて 99% 以上の信頼レベルを維持します。 Defender は、機械学習の出力、ワークロード間の相関関係、エキスパート主導のインシデント分類を組み合わせることで、広範なインジケーターセットに対して各検出ヒットを評価し、真陽性と誤検知を分類します。

Defender は、広範なリリースの前に監査モードで検出機能を検証し、厳格な品質要件を満たす検出器のみを段階的にデプロイします。 このプロセスは、アクティブな攻撃の効果的な中断を維持しながら、誤検知を低く保つことを目的としています。 中断検出器は、検出品質と信頼度を維持するために継続的かつ動的に評価されます。

Microsoft のセキュリティ専門家は、中断アクティビティを継続的に確認し、異常を監視し、影響を評価して、長期間にわたって高い検出品質を維持します。

さらに、すべての自動アクションはセキュリティ チームによって元に戻すことができるため、環境を完全に制御できます。 詳細については、「 [自動攻撃中断アクションの詳細と結果](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results)」を参照してください。

自動的に含めるべきではない重要な資産がある場合は、サポートされているユーザー、デバイス、および IP アドレスの除外を構成できます。 ガイダンスについては、「 [自動応答アクションから資産を除外する](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption-exclusions)」を参照してください。

### 攻撃の中断で AI がどのように使用されるか

攻撃中断 AI は、Microsoft Defender スイート全体で開発された特殊なモデルと検出器のアンサンブルを使用します。 これらの機能は、次のような複数のデータ ソースを使用してトレーニングおよび調整されます。

- 相関付けられた Defender ワークロード テレメトリ
- Microsoft 脅威インテリジェンス
- Microsoft のお客様からの過去のインシデントとインシデント後分析の学習

このプラットフォームでは、グラフ モデル、ブースト デシジョン ツリー、ニューラル ネットワーク、専用の小さな言語モデル (SLM) など、複数の機械学習アプローチを使用して、検出の品質とアクションの精度を向上させます。

モデルと検出器の品質は、1 つの静的リリース ポイントではなく、継続的なエンジニアリングと検証サイクルによって維持されます。 広範なロールアウトの前に、新しい検出機能では、厳密なプレリリース検証と段階的なデプロイが行われます。 継続的な品質は、AI の決定のレビューと、異常な動作に対する 24 時間 365 日の運用応答カバレッジによってサポートされます。

### 自動応答アクション

包含アクションの場合、エンドポイントのDefenderは、侵害されたエンティティ (ユーザー、IP アドレス、またはデバイス) からの通信を防ぐために、オンボードされているすべてのデバイスに包含ポリシーを適用します。

| Action | Capability | 製品 | Description |
| --- | --- | --- | --- |
| [デバイスを隔離](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-devices-from-the-network) | 攻撃の中断 | Defender for Endpoint（ディフェンダー フォー エンドポイント） | エンドポイントオンボードデバイスのすべてのDefenderにポリシーを適用して、そのデバイスからの通信をブロックすることで、疑わしいデバイスを自動的に格納します。 |
| [IP を含む](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-ip-addresses-of-undiscovered-devices) | 攻撃の中断 | Defender for Endpoint（ディフェンダー フォー エンドポイント） | 未検出または未オンボードのデバイスに関連付けられた IP アドレスが含まれます。これは、その IP アドレスからの通信をブロックするポリシーを、Defender for Endpoint にオンボード済みのすべてのデバイスに適用することによって行われます。 |
| [デバイスの分離](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-device-automatic-attack-disruption) | 攻撃の中断 | Defender for Endpoint（ディフェンダー フォー エンドポイント） | 侵害されたデバイスがアクティブな足掛かりとして識別されると、ネットワークから自動的に分離されます。 デバイスが必要なセキュリティ サービスに接続されている間、ほとんどのネットワーク トラフィックはブロックされます。 |
| ユーザーを無効にする | 攻撃の中断 | アイデンティティ ディフェンダー | ユーザー アカウントを無効にして、以降のサインインとアクセスを防ぎます。 |
| ユーザーを含める | 攻撃の中断、予測シールド | Defender for Endpoint（ディフェンダー フォー エンドポイント） | オンボードされたすべての「Defender for Endpoint」デバイスに対してポリシーを適用し、当該ユーザーからの通信をブロックすることで、横方向の移動やリモート暗号化のリスクを低減し、不審な ID を一時的に含めます。 |
| [ユーザー セッションの取り消し](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#supported-actions) | 攻撃の中断 | Microsoft Entra ID | アクティブなユーザー セッションを取り消してアクセスを中断します。 |
| [Entra でユーザーを中断する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users#identity-actions) | 攻撃の中断 | Microsoft Entra ID | Microsoft Entra IDでユーザー アカウントを中断して、それ以上のアクセスを防ぎます。 |
| [OAuth アプリの侵害](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions) | 攻撃の中断 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） | 侵害された可能性のある OAuth アプリケーションの保護対策を実行します。 |
| [セーフブートのセキュリティ強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#safeboot-hardening) | 予測型シールド | Defender for Endpoint（ディフェンダー フォー エンドポイント） | 予防的なセキュリティ強化を適用して、セーフ モードの再起動による改ざんの可能性をブロックします。 |
| [GPO のセキュリティ強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#gpo-hardening) | 予測型シールド | Defender for Endpoint（ディフェンダー フォー エンドポイント） | 予防的なセキュリティ強化を適用して、グループ ポリシーの悪用の可能性をブロックします。 |
| [プロアクティブ ユーザーコンテインメント](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-user-from-the-network) | 予測型シールド | Defender for Endpoint（ディフェンダー フォー エンドポイント） | インシデントがエスカレートする前に誤用の可能性を防ぐためのユーザー アカウントを事前に含め、予測ロジックによって高リスクと識別されたユーザーに焦点を当てます。 |
| [拒否ポリシーを AWS ユーザーにアタッチする](https://learn.microsoft.com/ja-jp/azure/sentinel/aws-disruption) | 攻撃の中断 | Microsoft Sentinel (AWS コネクタ) | 拒否ポリシーを侵害された AWS IAM ユーザーまたはフェデレーションロールにアタッチして、アクセス許可を取り消し、AWS リソースへのそれ以上のアクセスをブロックします。 |
| [Okta でユーザーを中断する](https://learn.microsoft.com/ja-jp/defender-xdr/okta-attack-disruption) | 攻撃の中断 | Microsoft Sentinel (Okta コネクタ) | 侵害された Okta ユーザー アカウントを中断し、アカウントを一時的に非アクティブ化し、中断が解除されるまでログインとアクティビティをブロックします。 |

#### ユーザーに関する考慮事項を含む

ユーザーの包含アクションは、エンドポイント レイヤーでユーザーの包含を強制します。 エンドポイントのDefenderは、すべてのオンボード デバイスに包含ポリシーを適用して、侵害されたユーザーからの通信をブロックし、認証ベースのアクセス、ファイル システム アクセス、およびネットワーク通信パスを制限します。

注:

包含ユーザー アクションは、攻撃の中断と予測シールドの両方で使用されますが、各コンテキストで異なる方法で適用されます。 予測シールドでは、包含ユーザー アクションは、予測ロジックによって高リスクとして識別されたユーザーに焦点を当てて、より選択的に制限を適用します。 既存のセッションを終了するのではなく、新しいセッションを防ぎます。

#### ユーザーに関する考慮事項を無効にする

- **ユーザー アカウントが Active Directory でホストされている場合**: Defender for Identity は、Defender for Identity センサーを実行しているドメイン コントローラーでユーザーの無効化アクションをトリガーします。
- **ユーザー アカウントが Active Directory でホストされ、Microsoft Entra IDに同期されている場合**: Defender for Identity は、オンボードされたドメイン コントローラーを介してユーザーの無効化アクションをトリガーします。 攻撃の中断により、Microsoft Entra IDのユーザー アカウントも無効になります。
- **ユーザー アカウントが Microsoft Entra ID のみ (クラウドネイティブ アカウント) でホストされている場合**: Defender for Identity は、Microsoft が管理するエンタープライズ アプリケーションを使用して、Microsoft Entra IDでユーザーの無効化アクションを実行します。 このアプリケーションは、アカウントが無効になる前に、ロールベースのアクセス制御 (RBAC) を使用して、サインインしているユーザーの割り当てられたロールとアクセス許可を検証します。

[ユーザーの無効化](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)アクションは、横移動、悪意のあるメールボックスの使用、マルウェアの実行などの追加の損害を防ぐために、侵害されたアカウントの自動中断です。

Defender for Identity を使用すると、Active Directory、Microsoft Entra ID、統合 ID プロバイダーのユーザーに対して修復アクションを実行できます。 ユーザーの無効化アクションの動作は、環境内でのユーザーのホスト方法によって異なります。

- **ユーザー アカウントが Active Directory でホストされている場合**: Defender for Identity は、Defender for Identity センサーを実行しているドメイン コントローラーでユーザーの無効化アクションをトリガーします。
- **ユーザー アカウントが Active Directory でホストされ、Microsoft Entra IDに同期されている場合**: Defender for Identity は、オンボードされたドメイン コントローラーを介してユーザーの無効化アクションをトリガーします。 攻撃の中断により、Microsoft Entra IDのユーザー アカウントも無効になります。
- **ユーザー アカウントが Microsoft Entra ID のみ (クラウドネイティブ アカウント) でホストされている場合**: Defender for Identity は、Microsoft が管理するエンタープライズ アプリケーションを使用して、Microsoft Entra IDでユーザーの無効化アクションを実行します。 このアプリケーションは、アカウントが無効になる前に、ロールベースのアクセス制御 (RBAC) を使用して、サインインしているユーザーの割り当てられたロールとアクセス許可を検証します。

エンタープライズ アプリケーションは `Microsoft Defender for Identity` という名前で、アプリケーション ID `60ca1954‑583c‑4d1f‑86de‑39d835f3e452`を使用します。 古いテナントでは、このアプリケーションは `Radius Aad Syncer`として表示される場合があります。

注:

Microsoft Entra IDでユーザー アカウントを無効にすることは、Microsoft Defender for Identityのデプロイに依存しません。

### 中断アクションに対応する ID サービス

次の表を使用して、サポートされている各 ID サービスが構成されている場所を確認します。

| ID サービス | Availability | 構成とセットアップ |
| --- | --- | --- |
| Microsoft Entra IDとActive Directory | 一般公開 | [Microsoft Defenderで自動攻撃の中断を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption) |
| Okta | Preview | [Microsoft Sentinelを使用して Okta で攻撃中断アクションを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/okta-attack-disruption) |
| AWS IAM | Preview | [Microsoft Sentinelを使用して AWS で攻撃中断アクションを有効にする](https://learn.microsoft.com/ja-jp/azure/sentinel/aws-disruption) |

### 環境内で攻撃の中断が発生したタイミングを特定する

Microsoft Defender インシデント ページには、攻撃ストーリーを介した自動攻撃中断アクションと、黄色のバーで示される状態が反映されます (図 1)。 インシデントには専用の中断タグが表示され、インシデント グラフに含まれる資産の状態が強調表示され、アクション センターにアクションが追加されます。

[Image: Microsoft Defender ポータルでインシデントを選択]*する図 1。自動攻撃の中断がアクションを実行した黄色のバーを示すインシデント ビュー*

Microsoft Defenderユーザー エクスペリエンスには、これらの自動アクションを確実に表示するための視覚的な手掛かりが含まれています。 次のエクスペリエンスで見つけることができます。

1. インシデント キューで次の手順を実行します。

    - [ *攻撃の中断* ] というタイトルのタグが、影響を受けるインシデントの横に表示されます
2. インシデント ページで、次の手順を実行します。

    - 「*攻撃の中断*」というタイトルのタグ
    - ページの上部にある黄色のバナー。自動アクションが強調表示されています
    - 現在の資産の状態は、アカウントが無効になっている場合や、含まれているデバイスなど、資産に対してアクションが実行された場合にインシデント グラフに表示されます
    - [**アクティビティ**] タブの [**ポリシーの状態**] 列 (プレビュー) には、インシデントに関連するすべてのアクションとポリシーの現在の状態が表示されます。 プロバイダーによるフィルター **: 攻撃の中断** と **ポリシーの状態: 中断ポリシーの状態を表示するためのアクティブ、非アクティブ、状態なし** 。
3. API 経由:

    **(攻撃の中断)** 文字列は、自動的に中断される可能性が高い信頼性の高いインシデントのタイトルの末尾に追加されます。 例:

    *侵害されたアカウントから開始された BEC 金融詐欺攻撃 (攻撃の中断)*

詳細については、「 [攻撃の中断の詳細と結果を表示する](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/automatic-attack-disruption-exclusions"} -->
## 攻撃の中断時の自動応答から資産を除外する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption-exclusions
- Service: defender-xdr
- Article date: 2026-10-04
- Summary: Microsoft Defender XDR では、選定された資産の自動封じ込めを防ぐために、ID やデバイスを自動攻撃の中断の応答から除外します。

排除ポリシーを使用して、Microsoft Defender XDR の[自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)が特定の資産に選択した応答を適用しないようにします。

自動攻撃妨害と排除ポリシーは連携して、アクティブなサイバー脅威を封じ込めます。 自動攻撃妨害は、攻撃者の意図を分析し、侵害された資産を特定するAI搭載の機能です。 デバイスを隔離したり、ユーザーアカウントを無効化したりして、進行中の攻撃を防ぐことができます。 排除ポリシーにより、セキュリティチームは特定の資産やアクションをこれらの対応から除外できます。 例えば、重要なサーバーの孤立を防ぎ、重要なアカウントの無効化を防ぐことで、予期せぬビジネスの混乱を防ぐことができます。 自動応答に資産を含めるために、いつでも 除外を解除 できます。

注意

自動応答から資産を除外することはお勧めしません。 これにより、高度で影響の大きい攻撃から環境を保護する上で、自動攻撃の中断の有効性を低下させることができます。

### 前提条件

攻撃妨害除外を管理するために必要な権限は、該当製品で[Microsoft Defender XDR Unified role-based access control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)が有効になっているかどうかによって異なります。

#### デバイスの除外

以下の表は、デバイス除外管理に必要な権限を示しています。

| エンドポイント向けの統合RBAC | 必要な権限 |
| --- | --- |
| **Disabled** | [Microsoft Entra IDまたはMicrosoft 365 管理センター](https://entra.microsoft.com)のセキュリティ管理者またはグローバル管理者[ロール。](https://admin.microsoft.com) |
| **有効** | セキュリティ オペレーター (またはそれ以上) のグローバル Microsoft Entra ロール、**または**統合 RBAC の [\[コア セキュリティ設定 (管理)\]](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details) アクセス許可。 |

統合 RBAC の有効化に関する情報は、「[Microsoft Defender XDR の統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

#### ID の除外

アイデンティティ除外は、Defender for IdentityおよびDefender for Endpointの両方の自動応答アクションに影響を与えます。 以下の表は、各デプロイされた製品ごとにアイデンティティ除外を管理するために必要な権限を一覧にしています。

| アイデンティティとエンドポイントに対する統合RBAC | 必要な権限 |
| --- | --- |
| **IDおよびエンドポイントに対して無効** | [Microsoft Entra IDまたはMicrosoft 365 管理センター](https://entra.microsoft.com)のセキュリティ管理者またはグローバル管理者[ロール。](https://admin.microsoft.com) |
| **有効** | セキュリティ オペレーター (またはそれ以上) のグローバル Microsoft Entra ロール、**または** **Microsoft Defender for Endpoint** および **Microsoft Defender for Identity** のデータ ソースに対する統合 RBAC の[コア セキュリティ設定](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details) (管理) アクセス許可。 どちらの製品もデプロイされていなければ、そのデータソースへのアクセス許可は必要ありません。 |

役割の割り当てやデータ ソースのスコープに関する情報については、「[カスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#create-a-custom-role)」をご覧ください。

注

セキュリティ閲覧者は除外とタグを表示できますが、編集することはできません。

### 除外の種類とアプローチ

特定の 資産を除外することも、運用上のニーズに基づいて 広範なポリシー駆動型ルール を構成することもできます。

#### アセットを除外する

**ユーザー アカウントの除外により、** 攻撃が検出されたときに特定のユーザー ID が自動的に無効にならないようにします。 これは、サービス アカウント、緊急管理者アカウント、または重要なビジネス プロセスをサポートする ID に使用します。

**デバイス グループの除外** を使用すると、デバイスのグループに対して自動化レベルを設定し、検出された脅威に対するデバイスの対応を制御できます。 これを使用して、重要なインフラストラクチャ、レガシ システム、またはミッション クリティカルなアプリケーションを実行しているデバイスのビジネス継続性とセキュリティのバランスを取ります。

**IP の除外により、特定の** IP アドレスまたは範囲が自動的に含まれるのを防ぎます。 これは、重要なインフラストラクチャの IP 範囲、レガシ システム、または組織が依存している外部サービスに使用します。

##### ユーザー アカウントを除外する

重要なサービス アカウント、緊急管理者アカウント、または重要なビジネス プロセスをサポートする ID が攻撃中に自動的に無効にならないように、ユーザー アカウントを除外します。 これにより、他の侵害されたアカウントに対して中断アクションが続行される一方で、重要な機能のビジネス継続性を維持できます。

自動応答からユーザー アカウントを除外するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. **設定**&gt;**Microsoft Defender XDR** に移動します。

自動応答から 1 つ以上のユーザー アカウントを除外するには、次の手順に従います。

1. [ **自動応答**] で、[ **ID] を選択します**。
2. [ **ユーザー除外の追加]** を選択します。 ポップアップ ウィンドウが表示されます。

    [Image: 攻撃の中断に対する自動応答設定の [ID] ページのスクリーンショット]
3. ポップアップ ウィンドウで、[ **ユーザーの選択** ] ボックスにユーザー アカウント名を入力し、除外するユーザー アカウントを選択します。

    [Image: ユーザーの除外を追加および選択するためのポップアップ ウィンドウのスクリーンショット]
4. [ **ユーザーの除外]** を選択して除外を保存します。

##### デバイス グループを除外する

重要なインフラストラクチャ、レガシ システム、またはミッション クリティカルなアプリケーションを実行しているデバイスを自動封じ込めまたは分離から保護するために、デバイス グループを除外します。 この方法を使用すると、ほとんどの環境で中断を有効にしたまま、運用上の依存関係のために異なる処理を必要とする特定のデバイス グループを切り分けることができます。

注意

自動応答からデバイス グループを除外すると、 [自動調査と応答](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir) アクションにも影響します。

自動応答からデバイス グループを除外するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. **設定**&gt;**Microsoft Defender XDR** に移動します。
3. [ **自動応答] で**、[デバイス] を選択 **します**。
4. [ **デバイス グループ** ] タブで、一覧からグループ名の横にあるチェック ボックスをオンにしてデバイス グループを選択し、攻撃中断の自動化設定を構成します。

    [Image: 攻撃の中断に対する自動応答設定の [デバイス グループ] タブのスクリーンショット]
5. ポップアップ ウィンドウで、デバイス グループに適したオートメーション レベルを選択します。 デバイス グループに適した次のいずれかの自動化レベルから選択できます。

    - **フル - 脅威に自動的に対処**: 脅威が検出されると、デバイスを自動的に隔離します。
    - **半自動 - コア フォルダーには承認が必要**: アラートを受信するとデバイスを自動的に調査し、コア システム フォルダー内の項目を除く項目に修復アクションを適用します。 コア フォルダーの修復アクションには承認が必要です。
    - **半自動 - 一時フォルダー以外のフォルダーでは承認が必要**: アラートを受信すると、一時フォルダーおよびダウンロード フォルダー内のアクションを自動的に調査し、修復対応を適用します。 その他のすべての修復アクションには、承認が必要です。
    - **Semi - すべてのフォルダーの承認が必要**: アラートが受信されたときにデバイスを自動的に調査します。 すべての修復アクションには承認が必要です。
    - **自動応答なし**: このグループ内のデバイスに対する自動調査や応答は行われません。

    [Image: デバイス グループの自動化レベルを構成するためのポップアップ ウィンドウのスクリーンショット]
6. [ **保存] を** 選択して、デバイス グループのオートメーション レベルを保存します。

##### IP アドレスを除外する

重要なインフラストラクチャの IP 範囲、レガシ システム、または外部サービスが自動的にブロックされないように、IP アドレスを除外します。 この方法は、組織が依存するネットワーク リソースを保護するのに役立ちますが、自動化された封じ込めには柔軟に対応できない可能性があります。

自動応答から IP アドレスを除外するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. **設定**&gt;**Microsoft Defender XDR** に移動します。
3. [ **自動応答] で**、[デバイス] を選択 **します**。

    [Image: 攻撃の中断に対する自動応答設定の [デバイス] ページのスクリーンショット]
4. **ポリシーアプリケーション**タブで**「IPを除外」**を選択してIPアドレスを除外します。

    [Image: 攻撃の中断に対する自動応答設定の [IP] タブのスクリーンショット]
5. ポップアップ ウィンドウで、除外する IP アドレス/IP 範囲/IP サブネットを入力します。 複数の IP アドレスと IP サブネットをコンマで区切って追加できます。

    [Image: IP アドレスの除外を追加するためのポップアップ ウィンドウのスクリーンショット]
6. 除外の名前とメモを追加します。 [ **作成] を** 選択して除外を保存します。

#### ポリシーの適用と除外 (プレビュー)

自動攻撃の中断によって、ユーザーまたはデバイスが侵害されたことが確実に検出されると、組織内の管理対象デバイスに封じ込めポリシーが自動的に適用されます。 これらのポリシーは、脅威を封じ込め、環境全体に広がるのを防ぐのに役立ちます。

ポリシー適用除外は、環境内で自動攻撃の中断の適用ポリシーをどのように適用するかを細かく制御できます。 特定の中断ポリシーを受けるべきでないデバイスを定義できます。 この柔軟性により、自動攻撃の中断を完全に無効化せずに、機密システム、運用上重要なシステム、または例外ベースのシステムを保護します。

ポリシー アプリケーションと除外を使用すると、次のことができるようになります。

- 動的タグを使用して複数のデバイスの保護をグループとして管理する
- 特定の保護を選択的に無効にしながら、ほとんどの中断制御をアクティブに保つ
- デバイスのタグ付けされたグループごとに、どの中断ポリシー制御が有効または除外されるかを一元的に制御する

まずタグを作成するか、既存のタグを使ってデバイスを定義します。 次に、そのタグに適用されるルールを作成します。 たとえば、特定の部署のすべてのサーバーにタグを作成し、そのタグに適用されるポリシー アプリケーションを作成できます。 既定では、すべてのポリシーコントロールが有効になっています。 タグ付きのデバイス向けにポリシーアプリケーションを設定することで、ディスラプションを有効にし、そのグループに対して特定のコントロールのみを除外できます。

##### タグを作成する

ポリシー アプリケーションのデバイスをグループ化するタグを作成します。

タグを作成するには、Microsoft Defender ポータルで資産ルール管理に移動し、[タグの**作成**] を選択します。 タグの名前と説明を指定し、デバイスの種類、オペレーティング システム、その他の属性などのデバイス プロパティに基づいて、タグにデバイスを自動的に含める動的ルールを定義します。

##### ポリシーアプリケーションを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. **設定**&gt;**Microsoft Defender XDR** に移動します。

タグ付きデバイス用のポリシー適用ルールを作成するには、以下の手順に従ってください:

1. [ **自動応答] で**、[デバイス] を選択 **します**。

    [Image: 攻撃の中断に対する自動応答設定の [デバイス] ページのスクリーンショット]
2. [ **ポリシー アプリケーション** ] タブで、[ **ルールの作成**] を選択します。

    [Image: 攻撃の中断に対する自動応答設定の [ポリシー アプリケーション] タブのスクリーンショット]
3. ポリシーの名前と説明を入力し、[ **次へ**] を選択します。

    [Image: 自動応答設定のポリシー アプリケーション作成ページのスクリーンショット]
4. ポリシーを適用するタグを選択し、**次へ** を選択します。
5. タグ付けされたデバイスに対して無効にする中断制御を構成し、**[次へ]** を選択します。

    [Image: ポリシー アプリケーション ルールに対して無効にするコントロールの選択のスクリーンショット]
6. ポリシー アプリケーションを確認して送信します。

### 除外を削除する

除外を削除すると、資産を攻撃の中断に対する自動応答に再び含められます。 除外が削除されると、資産は自動応答から除外されなくなり、攻撃の中断をトリガーする攻撃に関与している場合は自動的に含めることができます。

Microsoft Defender ポータルで、[&gt;**自動応答**] に移動します。 次に、適切なタブを使用して除外を削除します。

- **Identities** ページに移動します。 一覧から削除するユーザー アカウントを選択し、[削除] を選択 **します**。

[Image: [ID] ページの除外されたユーザーの削除オプションのスクリーンショット]

- **[デバイス**] ページに移動し、[**IP**] タブに移動します。一覧から削除する IP アドレスを選択し、[**除外の削除**] を選択します。

[Image: IP タブの IP の除外の削除オプションのスクリーンショット]

- デバイス グループの除外は、[ **デバイス グループ** ] タブで構成できます。一覧から構成するデバイス グループを選択し、ポップアップ ウィンドウから適切な除外を選択します。 [ **保存] を選択** して除外を保存します。

ポリシー アプリケーションを編集または削除するには、[ **ポリシー アプリケーション** ] タブに移動し、削除するポリシー アプリケーションのタグを選択します。 [**編集] または [削除] を** **選択します**。

### 自動攻撃妨害のオプトアウト

攻撃の中断をオプトアウトすると、セキュリティ リスクが大幅に増加する可能性があります。 完全にオプトアウトするのではなく、[特定のエンティティを除外](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption-exclusions#exclude-user-accounts)し、自動応答を特定の資産のみに限定することを検討してください。

攻撃の中断をオプトアウトする必要がある場合は、Microsoft Defender ポータルでサポート ケースを開き、対象の*攻撃の中断をオプトアウトします*。要求に、攻撃の中断をオプトアウトすることを指定し、決定に関する簡単な説明を含めます。 このフィードバックは、機能を改善し、顧客のニーズをよりよく理解するのに役立ちます。 オプトアウトすると、攻撃の中断に関連するアラートは引き続き受け取られますが、自動アクションは実行されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/case-sla-policies"} -->
## Microsoft Defenderポータルのケースに関するSLAポリシー - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/case-sla-policies
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-28
- Summary: Microsoft DefenderポータルでケースのSLAポリシーがどのように機能するかを学びましょう。

サービスレベルアグリーメント(SLA)ポリシーは、セキュリティ運用チームがMicrosoft Defenderポータル上でケースの応答時間期待を定義・追跡するのに役立ちます。

SLAポリシーを使って、組織が定める期間内にケースが処理されているかどうかを監視しましょう。 SLAポリシーは、チームが違反に近づいているケース、すでに違反したケース、そしてSLAパフォーマンスの傾向を時間経過で特定するのに役立ちます。

SLAポリシーは、インシデントケース、汎用ケース、曝露ケースなど、サポートされるケースタイプに適用されます。

Note

SLAポリシーは、シングルテナントのMicrosoft Defenderポータルでのみサポートされています。 マルチテナント組織環境ではサポートされていません。

SLAポリシーの設定については、[Microsoft Defenderポータルの「ケーステンプレートの設定](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)」をご覧ください。

### SLAポリシーの仕組み

SLAポリシーは、タイマー開始時刻、終了基準が満たされた時刻、タイマーの停止時刻、SLA違反までの許容時間を定義します。

組織は一般的に以下のワークフローに対してSLAポリシーを使用しています:

- 認める時だ
- エスカレートする時だ
- 決着をつける時だ

各SLAポリシーは、組織のケースライフサイクルに合った基準やタイマーで設定できます。

### SLAポリシーの基準

SLAポリシーは、SLAが適用される時期やタイマーの挙動を決定するための基準を使用します。

| Criteria | Description |
| --- | --- |
| **条件を設定** | SLAタイマーがいつ始まるかを定義します。 例えば、ケースの状態、所有者、重大度、ソース、その他のサポートフィールドが変更された場合などです。 |
| **終了条件** | SLAがいつ満たされ、タイマーが止まるかを定義します。 例えば、事件が特定のステータスに移行した場合などです。 |
| **一時停止条件** | SLAタイマーがいつ停止するかを定義します。 一時停止の条件が適用されなくなると、タイマーが再開されます。 |

例えば、解決時間SLAはケース作成時に開始され、保留中なら一時停止、ケースが終了した時点で完了する場合があります。

### SLA タイマー

SLAタイマーはSLA違反までの許容時間を定義します。

単一のSLAポリシーは、異なるケース条件に応じて異なるタイマー期間を含めることができます。 例えば、組織は重症度の高いケースには短いタイマーを設定し、軽度の場合は長いタイマーを設定するかもしれません。

タイマーの持続時間は、以下のようなサポートケースの特性に基づいて決定できます:

- Severity
- Source
- 所有者またはグループ
- ケースの種類
- その他の対応ケースフィールドやカスタムフィールド

### SLAタイマーの状態

SLAタイマーは以下の状態を持つことができます:

| State | Description |
| --- | --- |
| **アクティブ** | SLAタイマーは稼働中で、終了条件が満たされていません。 |
| **リスクあり** | タイマーが侵入閾値に近づいている。 この状態は、SLAポリシーにリスクのある閾値が設定されている場合にのみ利用可能です。 |
| **侵害された** | SLAの目標は超過されましたが、終了基準が満たされていないためタイマーはまだ稼働中です。 |
| **一時停止** | 一時停止の条件を満たすため、タイマーは一時的に停止します。 |
| **完了（達成）** | SLA目標を超える前に最終基準は満たされていました。 |
| **完了 (違反)** | SLA目標を超えた後に最終基準は満たされました。 |

### SLAタイマーの再計算

SLAタイマーの再計算は、アクティブなケースが現在のタイマー基準に合わず、同じSLAポリシー内の別のタイマーと一致した場合の対応を制御します。

例えば、ある症例は高重症度タイマーから始まり、後に中程度の重症度に変わることがあります。 新しい重大度が同じSLAポリシー内の異なるタイマーと一致すれば、SLAは残りの時間を再計算できます。

タイマーの再計算が有効になると、SLAポリシーは以下のいずれかの動作を使用できます。

| Behavior | Description |
| --- | --- |
| **続行** | 経過した時間を保持し、新たにマッチしたタイマーに基づいて残りの時間を更新します。 |
| **リセット** | 新たにマッチしたタイマーの全時間を使ってSLAタイマーを再スタートします。 |

例えば、高重度の場合10分タイマーがあり、5分後に中程度に変わる場合、 **リセットは** 中重度タイマーをフルの中程度タイマーで再開始します。 **続行** は、経過した5分を保持し、中程度の重大度タイマーに基づいて残り時間を再計算します。

### SLA通知

SLAタイマーの状態が変わったときに、タイマーが**アクティブ**、**リスクあり**、**違反**、**一時停止**、**完了（遵守）**、または**完了（違反）**になった場合を含め、メール通知を設定できます。

SLA通知メールを送信するには、 **ケース更新** トリガーを使った自動化ルールを作成してください。 **SLAポリシー**で、**ステータスの変更先** または **ステータスの変更元** 演算子を選択し、1つ以上のSLAタイマーの状態を選択します。

ケースが割り当てられた場合、ケース割り当て先は自動化ルールで選択された他の受信者に加えて必ず通知されます。

### ケースキューおよびケース詳細内のSLAインジケーター

SLAポリシーに合致するケースは、ケースキューやケース詳細でSLA情報を表示できます。

SLAに関する情報には以下が含まれます:

- SLAポリシー名
- 有効期限
- 残り時間
- SLAタイマーの状態

SLAタイマーが動作している間、正のタイマー値があると時間が残ります。 タイマー値がマイナスの場合はSLA目標を超過したことを意味します。

終了条件が満たされると、SLA が目標時刻前に完了した場合、タイマーには**完了（達成）**と表示され、目標時刻後に完了した場合は**完了（違反）**と表示されます。

SLA指標を使って、対応が必要なケースを素早く特定し、完了したSLAタイマーの最終結果を確認しましょう。

### SLA状態によるケースのソートとフィルタリング

SLA州ごとにケースをソート・フィルタリングすることで、対応が必要なケースや完了したSLAの結果をレビューできます。

例えば、ケースキューを絞り込みして以下のように表示できます:

- アクティブな事例
- リスクのある症例
- 違反された事件
- SLAタイマーが一時停止されたケース
- SLA目標前に完了した事例
- SLA目標後に完了した事例
- 特定のSLAポリシーに関連する事例

SLA州別に分類・フィルタリングすることで、アナリストがアクティブな作業の優先順位をつけ、マネージャーが完了したケースや違反したケースをレビューするのを支援します。

### SLAパフォーマンスに関する報告書

`SecurityCase`テーブルを使ってSLAパフォーマンスのためのカスタムレポートを作成できます。

カスタムレポートは、表にあるSLA情報を活用して違反事例のレビューやSLAパフォーマンスの分析に利用できます。

### SLAの活動履歴

ケースのSLAタイマーの変更はケースの活動履歴に表示されます。

活動履歴には以下のSLAイベントが含まれます:

| Event | Description |
| --- | --- |
| **ポリシーが適用されている** | この件にはSLAポリシーが適用されました。 イベントにはSLAタイマーとその締切日が含まれています。 |
| **ステータスが変更されました** | SLAタイマーは州ごとに変わりました。 このイベントには、過去の州と新しい州が含まれます。 |
| **タイマーが再計算されました** | SLAタイマーが再計算されました。 イベントには、以前の期限と新しい期限が含まれます。 |
| **侵害された** | SLAタイマーは目標を超えた。 |
| **完了（達成）** | SLA目標を超える前に最終基準は満たされていました。 |
| **完了 (違反)** | SLA目標を超えた後に最終基準は満たされました。 |

活動履歴を使って、ケースライフサイクル中にSLAの状態がどのように変化したかを確認し、監査や事後レビューを支援しましょう。

### SLAポリシーの設定

SLAポリシーはケーステンプレートで設定されます。

SLAポリシーを設定するには、 **ケーステンプレート** にアクセスし、サポートされるケースタイプに適用されるSLAポリシーを定義してください。

詳細については、[Microsoft Defenderポータルの「ケーステンプレートの設定](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/compare-rbac-roles"} -->
## Microsoft Defender統合ロールベースのアクセス制御 (RBAC) アクセス許可をマップする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles
- Service: defender-xdr
- Article date: 2026-07-30
- Summary: ロールベースのアクセス制御 (RBAC) を使用してMicrosoft Defender XDRセキュリティ ポータル エクスペリエンスへのアクセス許可とアクセスを比較する

Microsoft Defender統合 RBAC モデル内に一覧表示されているすべてのアクセス許可は、個々の RBAC モデルの既存のアクセス許可に合わせて調整されます。 統合 RBAC モデルMicrosoft Defenderアクティブ化すると、インポートされたロールで構成されたアクセス許可と割り当てが、個々の RBAC モデルの既存のロールに置き換えられます。

この記事では、使用可能なMicrosoft Defender ワークロードおよびMicrosoft Entra IDの既存のロールとアクセス許可を、Microsoft Defender統合 RBAC モデルのロールとアクセス許可にマップする方法について説明します。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 この戦略は、organizationのセキュリティを向上させるのに役立ちます。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

この記事では、既存の個々の RBAC ロール定義を、次の製品の新しいMicrosoft Defender統合 RBAC アクセス許可にマップする方法について説明する表を示します。

重要

2025 年より、Microsoft Defender統合 RBAC モデルは、新しい Microsoft Defender エンドポイント テナントとMicrosoft Defender for Identity テナントの既定のアクセス許可モデルです。 これらのテナントは、古いモデルからロールとアクセス許可をエクスポートできません。 この日付より前に割り当てまたはエクスポートされたロールとアクセス許可を持つ Defender for Endpoint または Defender for Identity テナントは、古いロールとアクセス許可の構成を維持します。

次のセクションの表を使用して、既存の個々の RBAC ロール定義が新しいMicrosoft Defender統合 RBAC ロールにマップされる方法の詳細を確認します。

- Microsoft Defender for Endpoint および Defender 脆弱性管理
- Microsoft Defender for Office 365
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps
- Microsoft Defender for Cloud
- Microsoft Sentinel
- Microsoft Entra のグローバル ロール アクセス

### Microsoft Defender for EndpointとDefender 脆弱性の管理

次の表を使用して、Microsoft Defender for EndpointとDefender 脆弱性の管理の既存のアクセス許可が新しいMicrosoft Defender統合 RBAC アクセス許可にどのようにマップされるかを確認します。

| Defender for Endpoint と Defender 脆弱性の管理 のアクセス許可 | Microsoft Defender 統合 RBAC のアクセス許可 |
| --- | --- |
| データの表示 - セキュリティ操作 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| データの表示 - Defender 脆弱性の管理 | セキュリティ態勢 \ 態勢管理 \ 脆弱性管理 (読み取り) |
| アラートの調査 | セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| アクティブな修復アクション - セキュリティ操作 | セキュリティ操作 \ セキュリティ データ \ 応答 (管理) |
| アクティブな修復アクション - Defender 脆弱性の管理 - 例外処理 | セキュリティ体制 \ 体制管理 \ 例外処理（管理） |
| アクティブな修復アクション - Defender 脆弱性の管理 - 修復処理 | セキュリティ体制 \ 体制管理 \ 修復対応 (管理) |
| アクティブな修復アクション - Defender 脆弱性の管理 - アプリケーションの処理 | セキュリティ体制 \ 体制管理 \ アプリケーション管理（管理） |
| Defender 脆弱性管理 – セキュリティ ベースライン評価プロファイルを管理する | セキュリティ態勢 \ 態勢管理 \ セキュリティ ベースライン評価 (管理) |
| ライブ応答機能 | セキュリティ操作 \ 基本的なライブ応答 (管理) |
| リアルタイム対応機能 - 高度な | セキュリティ操作 \ 高度なライブ応答 (管理)  セキュリティ操作 \ セキュリティ データ \ ファイルコレクション (管理) |
| Security Center でセキュリティ設定を管理する | 承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (管理)  承認と設定\セキュリティ設定 \ 検出のチューニング (管理) |
| ポータル システム設定を管理する | 承認と設定 \ システム設定 (読み取りと管理) |
| Microsoft Intuneでエンドポイント セキュリティ設定を管理する | サポートされていません - このアクセス許可は、Microsoft Intune管理センターで管理されます |

### Microsoft Defender for Office 365

以下の表を使って、既存のメールおよびコラボレーション権限、Defender for Office 365の保護関連Exchange Online権限がMicrosoft Defenderの統一RBAC権限とどのように対応しているかを確認しましょう:

- メールとコラボレーションのアクセス許可の対応付け
- Exchange Online のアクセス許可のマッピング

注:

メール&コラボレーションワークロード向けにDefenderの統一RBACを有効にすると、少なくとも1つのユーザーに積極的に割り当てられているソースロールやロールグループのみがインポートされます。 アクティブなユーザー割り当てがない組み込みロールやロールグループはインポートされません。

#### メールとコラボレーションのアクセス許可のマッピング

Defender ポータルの https://security.microsoft.com/emailandcollabpermissions で、Email とコラボレーションのアクセス許可を構成しました。

| メールと共同作業のアクセス許可 | タイプ | Microsoft Defender 統合 RBAC のアクセス許可 |
| --- | --- | --- |
| グローバルリーダー | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)承認と設定 \ システム設定 (読み取り)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| 組織の管理 | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)セキュリティ運用 \ セキュリティ データ \ メールの高度なアクション (管理)セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)承認と設定 \ 承認 (読み取りと管理)認証と設定 \ セキュリティ設定(すべての権限)承認と設定 \ システム設定 (読み取りと管理)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ管理者 | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)認証と設定 \ 認証(読み込み)認証と設定 \ セキュリティ設定(すべての権限)承認と設定 \ システム設定 (読み取りと管理)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ リーダー | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)承認と設定 \ システム設定 (読み取り)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ オペレーター | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)承認と設定 \ システム設定 (読み取り)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| 監査マネージャー | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 監査閲覧者 | 役割グループ | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 検疫管理者 | 役割グループ | セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ リーダー | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)認証と設定 \ セキュリティ設定(読み取り専用)承認と設定 \ システム設定 (読み取り)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ管理者 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)セキュリティ操作 \ セキュリティ データ \ 応答 (管理)セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)認証と設定 \ 認証(読み込み)認証と設定 \ セキュリティ設定(すべての権限)承認と設定 \ システム設定 (読み取りと管理)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| 監査ログ | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 通知の管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| プレビュー | 役割 | セキュリティ運用 \ 生データ(メールとコラボレーション) \ メールおよびコラボレーションコンテンツ:すべてのメール(読み取り) |
| 隔離 | 役割 | セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| ロール管理 | 役割 | 承認と設定 \ 承認 (読み取りと管理) |
| 検索と削除 | 役割 | セキュリティ運用 \ セキュリティ データ \ メールの高度なアクション (管理) |
| 閲覧専用のアラート管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 閲覧専用の受信者 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り) |
| 監査ログの表示のみ | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| コンプライアンス管理者 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| DLP コンプライアンス管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| 組織の構成 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| レコード管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| 保存管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| 閲覧専用の DLP コンプライアンス管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 閲覧専用のレコード管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| 閲覧限定の保持の管理 | 役割 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |

組み込みのMicrosoft Purviewロールグループに特定のロールが含まれているかを特定するには、Microsoft Defender [for Office 365およびMicrosoft Purviewの「ロールおよびロールグループ](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions#role-groups-in-microsoft-defender-for-office-365-and-microsoft-purview)」を参照してください。

注:

権限は個人役割レベルでマッピングされます。 インポートされた割り当てがロールグループに基づいている場合、その結果生まれたMicrosoft Defender統一RBACロールは、そのロールグループに割り当てられたロールのマッピング権限の合同を受け取ります。 ソース権限の割り当て方法によっては、インポートされたMicrosoft Defenderの統一RBACビューでロール名かロールグループ名が見られることがあります。

その結果、表に明示的に表示されていないMicrosoft Purviewやカスタムロールグループが、マッピングされたロールを含む場合はインポートビューに表示されることがあります。 非公開ロールグループの有効権限を決定するには、前のMicrosoft Purviewドキュメントを使って割り当てられたロールを特定し、対応するロールマッピングをテーブル内で組み合わせます。

例えば、**プレビュー**の役割はデフォルトで以下のMicrosoft Purviewロールグループに割り当てられています:**データ調査員**、**eDiscoveryマネージャー**、**プライバシー管理**、**プライバシー管理管理者**、**プライバシー管理アナリスト**、**プライバシー管理貢献者**、**プライバシー管理調査員**、**プライバシー管理ビューワー**、**主題権利請求管理者**、**主題権利請求承認者**。 したがって、これらのロールグループはマップされたプレビュー権限を持つインポートビューに表示できます。 データ調査員には **検索とパージ**機能も含まれているため、さらにマッピングされたメールの高度なアクション権限も受け取ります。

**プレビュー**の役割は**、セキュリティオペレーション \ 生データ(メールとコラボレーション)\ メール&コラボレーションコンテンツ:すべてのメール(読み取り)**に対応します。 Defenderの統一RBAC体験では、この権限を選択すると、ロールインポートや手動ロール設定を通じて、セキュリティオペレーション\セキュリティデータ\セキュリティデータ基本(読み取り)およびセキュリティオペレーション\生データ(メール&コラボレーション)\メール&コラボレーションメタデータ(読み取り)が前提条件として選択されます。 管理者は、適宜Defenderの統一RBACロール体験で、その結果として得られた役割とその割り当てをレビュー・更新することができます。

#### Exchange Online のアクセス許可のマッピング

https://admin.exchange.microsoft.com/#/adminRolesの Exchange 管理センター (EAC) で保護関連のExchange Onlineアクセス許可を構成しました。

注:

Defenderポータルの**「ワークロードを起動**」体験では、以下の表に記載されているロールグループやロールは「**Exchange Online権限**」というワークロードの下で有効化されます。

| Exchange Onlineアクセス許可 | タイプ | Microsoft Defender 統合 RBAC のアクセス許可 |
| --- | --- | --- |
| 衛生管理 | 役割グループ | セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)認証と設定 \ セキュリティ設定 \ コアセキュリティ設定(管理)承認と設定 \ セキュリティ設定 \ 検出チューニング (管理) |
| 組織の管理 | 役割グループ | セキュリティ操作 \ 生データ (電子メール & コラボレーション) \ Email &コラボレーション メタデータ (読み取り)認証と設定 \ セキュリティ設定 \ コアセキュリティ設定(管理)承認と設定 \ セキュリティ設定 \ 検出チューニング (管理)承認と設定 \ システム設定 (読み取りと管理) |
| セキュリティ管理者 | 役割グループ | 承認と設定 \ セキュリティ設定 \ 検出チューニング (管理)承認と設定 \ システム設定 (読み取りと管理) |
| 閲覧専用組織管理 | 役割グループ | セキュリティ運用 \ 生データ (メールとコラボレーション) \ メールとコラボレーションのメタデータ (読み取り)認証と設定 \ セキュリティ設定(読み取り専用)承認と設定 \ システム設定 (読み取り専用) |
| テナント許可/ブロック リスト マネージャー | 役割 | 承認と設定 \ セキュリティ設定 \ 検出チューニング (管理) |
| 閲覧のみの受信者 | 役割 | セキュリティ操作 \ 生データ (電子メール & コラボレーション) \ Email &コラボレーション メタデータ (読み取り) |
| セキュリティ リーダー | 役割グループ | 承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り) |
| "View-Only Configuration/表示専用構成" | 役割 | 承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り) |
| セキュリティ オペレーター | 役割グループ | 承認と設定 \ セキュリティ設定 \ 検出チューニング (管理) |

Exchange Onlineの組み込みロールグループに特定の役割が含まれているかどうかを特定するには、「[Exchange Onlineの権限](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo#role-groups-in-exchange-online)」を参照してください。

注:

この表に記載されている組み込みのExchange Onlineロールグループについては、結果として生成されるMicrosoft Defender統一RBAC権限には、ロールグループから直接マッピングされた権限と、そのグループに割り当てられたロールの割り当て権限の両方が含まれます。 例えば、 **衛生管理** には **View-Only 構成** と **View-Only 受信者**が含まれ、 ** 組織管理View-Only** 同じ2つの役割が含まれます。 その結果、両方の役割グループには、View-Only 受信者からの **メールおよびコラボレーションメタデータ(読み取り)** を含む、それぞれの役割によって提供されたマッピングされた権限が含まれています。

カスタムExchange Onlineの役割グループは、マッピングされたロールを含む場合、インポートされたビューに表示されることがあります。 その結果生まれたMicrosoft Defenderの統一RBACロールは、割り当てられた役割のマッピングされた権限のユニオンを受け取ります。 ソース権限の割り当て方法によっては、インポートされたMicrosoft Defenderの統一RBACビューでロール名かロールグループ名が見られることがあります。

### Microsoft Defender for Identity

次の表を使用して、Microsoft Defender for Identity管理の既存のアクセス許可が新しいMicrosoft Defender統合 RBAC アクセス許可にどのようにマップされるかを確認します。

| Defender for Identity のアクセス許可 | Defender 統合 RBAC のアクセス許可 |
| --- | --- |
| MDI 管理者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  承認と設定 \ 承認 (読み取りと管理)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (読み取りと管理) |
| MDI ユーザー | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (読み取り) |
| MDI ビューアー | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)  承認と設定 \ システム設定 (読み取り) |

注:

Defender for Identity エクスペリエンスは、[Microsoft Defender for Cloud Apps](https://security.microsoft.com/cloudapps/permissions/roles)から付与されたアクセス許可にも準拠します。 詳細については、「[Microsoft Defender for Identity役割グループ](https://go.microsoft.com/fwlink/?linkid=2202729)」を参照してください。 例外: Microsoft Defender for Cloud AppsでMicrosoft Defender for Identityアラートの[スコープデプロイ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/scoped-deployment)を構成した場合、これらのアクセス許可は引き継がれない。 関連するポータル ユーザーに対して、セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) アクセス許可を明示的に付与する必要があります。

### Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）

重要

- ほぼすべてのアプリ ガバナンス エクスペリエンスは、Microsoft Entra IDロール**によってのみ**制御されます。 唯一の例外は、 [高度なハンティングの OAuthAppInfo テーブルです](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-oauthappinfo-table)。 Defender for Cloud Appsの統合 RBAC アクセス許可は、この特定のテーブル内のアプリ ガバナンス データへのアクセス権を付与します。
- Defenderの[統合アラートとインシデント エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)では、アプリ ガバナンス データへのアクセスはMicrosoft Entra ID**によってのみ**制御されます。

    アプリ ガバナンスのアクセス許可の詳細については、「 [アプリ ガバナンス ロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started#roles)」を参照してください。
- [Defender for Cloud Apps と Defender unified RBAC の統合を有効化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)すると、次の結果が得られます。

    - Microsoft Entra IDロールは引き続き正常に機能します。
    - [Defender for Cloud Appsの次の組み込みスコープ ロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins#roles-and-permissions)はサポートされなくなりました。
        - **アプリ/インスタンス管理者**
        - **ユーザー グループ管理者**
        - **Cloud Discovery グローバル管理者**
        - **Cloud Discovery レポート管理者**

| Defender for Cloud Appsアクセス許可 | Defender 統合 RBAC のアクセス許可 |
| --- | --- |
| ローカル グローバル管理者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  承認と設定 \ 承認 (すべてのアクセス許可)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (すべてのアクセス許可) |
| ローカル セキュリティオペレーター | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  承認と設定 \ 承認 (読み取り)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (読み取り) |
| ローカル セキュリティ リーダー | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  承認と設定 \ 承認 (読み取り)  承認と設定 \ セキュリティ設定 \ セキュリティ設定 (読み取り)  承認と設定 \ システム設定 (読み取り) |
| ローカル コンプライアンス管理者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  承認と設定 \ 承認 (読み取り)  承認と設定 \ セキュリティ設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (読み取り) |

### Microsoft Defender for Cloud

統合 Role-Based Access Control (uRBAC) を使用すると、一貫性のあるモデルを使用して、クラウド リソースのMicrosoft Defender全体でアクセス許可を管理できます。 ロールは、ユーザーが実行できるアクションを定義し、ロールを慎重に割り当てて、最小限の特権アクセスを維持します。

次の表に、使用可能な uRBAC ロールとそのアクセス許可を示します。

| 役割 | アクセス許可 | 説明 |
| --- | --- | --- |
| **セキュリティ データの基本**: セキュリティ操作/セキュリティ データ/セキュリティ データの基本 (読み取り) | 読む | アラート、インシデント、調査、ハンティング、デバイス、クラウド資産、レポートにアクセスします。 クラウド インベントリと脅威保護が含まれます。 |
| **アラート**: セキュリティ操作/セキュリティ データ/アラート (管理) | 管理 | アラート、調査、スキャン、デバイス タグ、パッケージを管理します。 クラウド脅威保護機能が含まれています。 |
| **脆弱性管理**: セキュリティ態勢/態勢管理/脆弱性管理 (読み取り) | 読む | 脆弱性データ (ソフトウェア インベントリ、脆弱性、未適用の KB、ベースライン、ハンティング、デバイス) を表示します。 Data Lake (プレビュー) が含まれます。 |
| **露出管理**:セキュリティ態勢/姿勢管理/露出管理(読み取り);セキュリティ態勢/姿勢管理/露出管理(管理) | 閲覧/管理 | セキュリティ スコア、推奨事項、イニシアチブ、メトリックなど、露出に関する分析情報を表示または管理します。 |
| **管理**: 認可および設定 / コアセキュリティ設定 (読み取り) ; 認可および設定 / コアセキュリティ設定 (管理) | 閲覧/管理 | 環境接続、プランの有効化、ポリシー設定など、クラウドセキュリティ設定を閲覧または管理できます。 |

注:

ロールは、より広範なアクセスのために組み合わせることができますが、常に最小特権の原則を適用します。 一部の機能では、より多くのアクセス許可または機能の有効化が必要な場合があります。

### Microsoft Sentinel

次の表を使用して、Microsoft Sentinelの既存のアクセス許可を新しいMicrosoft Defender統合 RBAC アクセス許可にマップする方法について説明します。

| Sentinelロール | URBAC ロール | Defender 統合 RBAC のアクセス許可 |
| --- | --- | --- |
| Sentinel リーダー | Defender Unified RBAC 閲覧者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) |
| Sentinel レスポンダー | Defender 統合 RBAC レスポンダー | セキュリティオペレーション \ セキュリティデータ \ セキュリティデータ基礎(読み込み) セキュリティオペレーション \ セキュリティデータ \ アラート(管理) セキュリティオペレーション \ セキュリティデータ \ レスポンス(管理) |
| Sentinel共同作成者 | Defender 統合 RBAC 共同作成者およびレスポンダー | セキュリティオペレーション \ セキュリティデータ \ セキュリティデータ基礎(読み込み) セキュリティオペレーション \ セキュリティデータ \ アラート(管理) セキュリティオペレーション \ セキュリティデータ \ レスポンス(管理) 認可と設定 \ 検出チューニング(管理) |
| 該当なし | Defender 統合 RBAC スコープ定義済み閲覧者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) Sentinel Scope が適用されたロール割り当てにのみ適用されます |
| 該当なし | Defender 統合 RBAC データ マネージャー | データ操作 \ データ管理 \ データ (管理) |

次のロールは統合 RBAC では使用できないため、Azure portal で管理する必要があります: Microsoft Sentinel プレイブック オペレーター、オートメーション共同作成者、ワークブック共同作成者。

#### Microsoft Sentinel の組み込みロールから Microsoft Defender の統合 RBAC ロールへのアクセス許可のマッピング例

これらは、Microsoft Sentinel XDR でのロールに基づいてユーザーに割り当てることができるアクセス許可の例です。 統合 RBAC には、Microsoft Defender XDRに対するより詳細なアクセス許可を持つオプションが用意されています。その細分性を利用して、階層レベルで特定のMicrosoft Defenderアクセス許可を分離することもできます。 たとえば、Live Response Basic を階層 1 に適用できますが、階層 2 にはライブ応答の高度なアクセス許可を適用できます。

一部のユーザーが Microsoft Sentinel SIEM の未加工データへの読み取りアクセスのみを必要とする場合は、Log Analytics の [きめ細かな RBAC](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/granular-rbac-log-analytics) 機能を使用して、Log Analytics ワークスペースに保存されている特定のデータのみにアクセス範囲を限定することもできます。 なお、細分化された RBAC では、Microsoft Sentinel のインシデント、アラート、ウォッチリスト、UEBA、TI、その他の Microsoft Sentinel SIEM 機能へのアクセスのスコープを定義することはできません。

| グループ | 役割 | Scope | 備考 |
| --- | --- | --- | --- |
| セキュリティ アナリスト | Microsoft Sentinel 対応者 | Microsoft Sentinelのリソース グループ | データ、インシデント、ブック、およびその他のMicrosoft Sentinel リソースを表示します。 インシデントの管理 (割り当て、却下など) |
| セキュリティ アナリスト | Microsoft Sentinel プレイブック オペレーター | Microsoft Sentinelのリソース グループ (またはプレイブックが格納されているリソース グループ) | プレイブックを一覧表示、閲覧、実行します。 プレイブックを分析ルールに関連付けるには、Microsoft Sentinel 共同作成者ロールが必要です |
| セキュリティ アナリスト | 統合 RBAC セキュリティ オペレーター ロール | Microsoft Defender ポータル | セキュリティ上の脅威アラートを表示、調査、対応するMicrosoft Defenderセキュリティ設定を管理するSecurity Operator Entra ID ロールと同等の URBAC アクセス許可の一覧は、次のリンクに記載されています。/defender-xdr/compare-rbac-roles#microsoft-entra-global-roles-access |
| セキュリティ エンジニア | Microsoft Sentinel 共同作成者 | Microsoft Sentinelのリソース グループ | データ、インシデント、ブック、およびその他のMicrosoft Sentinel リソースを表示します。 インシデントの管理 (割り当て、却下など)。 ワークブック、分析ルール、その他の Microsoft Sentinel リソースを作成および編集します。 |
| セキュリティ エンジニア | Logic Apps 共同作成者 | Microsoft Sentinelのリソース グループ (またはプレイブックが格納されているリソース グループ) | プレイブックの実行および変更。プレイブックを分析ルールと自動化ルールに関連付けます。 |
| セキュリティ エンジニア | 監視担当者 | サブスクリプションまたはリソース グループまたは既存のデータ収集ルール | データ収集ルールを作成または編集する |
| セキュリティ エンジニア | Log Analytics 共同作成者 | Microsoft Sentinelのリソース グループ | 検索機能を使用する |
| セキュリティ エンジニア | 仮想マシン共同作成者 Azure Connected Machine リソース管理者 | 仮想マシン、仮想マシン スケール セット、Azure Arc 対応サーバー | DCR アソシエーションをデプロイする (つまり、マシンにルールを割り当てる) |
| セキュリティ エンジニア | テンプレート スペック共同作成者 | Microsoft Sentinelのリソース グループ | コンテンツ ハブから v2.0 ソリューションをデプロイします。 |
| セキュリティ エンジニア | 統合 RBAC セキュリティ管理者ロール | Microsoft Defender ポータル | Microsoft Defender サービス全体でセキュリティ関連のポリシーを監視するセキュリティの脅威とアラートを管理するレポートの表示セキュリティ管理者Entra ID ロールと同等の URBAC アクセス許可の一覧は、次のリンクに一覧表示されます。/defender-xdr/compare-rbac-roles#microsoft-entra-global-roles-access |
| セキュリティ アーキテクト | Microsoft Sentinel 共同作成者 | Microsoft Sentinelのリソース グループ | データ、インシデント、ブック、およびその他のMicrosoft Sentinel リソースを表示します。 インシデントの管理 (割り当て、却下など)。 ワークブック、分析ルール、その他の Microsoft Sentinel リソースを作成および編集します。 |
| セキュリティ アーキテクト | ユーザーアクセス管理者 | Microsoft Sentinelのリソース グループ | これは特権ロールです。 このアクセス許可は、Microsoft Sentinel SIEM を Microsoft Defender ポータルにオンボードするために必要です。 |
| セキュリティ アーキテクト | セキュリティ管理者 | Microsoft Entra ID テナント レベル | これは特権ロールです。 この役割を持つユーザーには、Microsoft 365 Defender ポータル、Microsoft Entra ID 保護、Microsoft Entra Authentication、Azure Information Protection、Microsoft Purview コンプライアンス ポータルのセキュリティ関連機能を管理するアクセス許可があります。このアクセス許可は、Microsoft Sentinel SIEM を Microsoft Defender ポータルにオンボードしたり、ワークスペースをオフボードしたり、プライマリまたはセカンダリ ワークスペースを変更したりするために必要です。 |

### Microsoft Entra グローバル ロールによるアクセス

グローバル ロールMicrosoft Entra割り当てられたユーザーは、[Microsoft Defender ポータル](https://security.microsoft.com)にもアクセスできる場合があります。

この表を使用して、Microsoft Defender の統合 RBAC において、各グローバル Microsoft Entra ロールに既定で割り当てられる各ワークロード (Defender for Endpoint、Defender 脆弱性の管理、Defender for Office、Defender for Identity) のアクセス許可について確認します。

| Microsoft Entra ロール | すべてのワークロードに割り当てられた Microsoft Defender 統合 RBAC のアクセス許可 | Microsoft Defender 統合 RBAC の割り当て済みアクセス許可 – ワークロード固有 |
| --- | --- | --- |
| グローバル管理者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  セキュリティ操作 \ セキュリティ データ \ 応答 (管理)  セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り)  セキュリティ態勢 \ ポスチャ管理 \ 露出管理 (管理)  承認と設定 \ 承認 (読み取りと管理)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可)  承認と設定 \ システム設定 (読み取りと管理) | ***Defender for Endpoint および Defender 脆弱性管理のアクセス許可のみ*** セキュリティ操作 \ 基本的なライブ応答 (管理)  セキュリティ操作 \ 高度なライブ応答 (管理)  セキュリティ操作 \ セキュリティ データ \ ファイルコレクション (管理)  セキュリティ体制 \ 体制管理 \ 脆弱性管理 (読み取り)  セキュリティ態勢 \ 態勢管理 \ 例外処理 (管理)  セキュリティ態勢 \ 態勢管理 \ 修復処理 (管理)  セキュリティ態勢 \ 態勢管理 \ アプリケーション処理 (管理)  セキュリティ態勢 \ 態勢管理 \ セキュリティベースライン評価 (管理) ***Defender for Office のみのアクセス許可*** セキュリティ操作 \ セキュリティ データ \ Email検疫 (管理)  セキュリティ運用 \ セキュリティ データ \ メールの高度なアクション (管理)  セキュリティ運用 \ 生データ (メール & コラボレーション) \ メール & コラボレーションのメタデータ (読み取り)  セキュリティ運用 \ 生データ (電子メールとコラボレーション) \ 電子メールとコラボレーションのコンテンツ: 隔離されたメール (読み取り) |
| セキュリティ管理者 | グローバル管理者と同じ | グローバル管理者と同じ |
| グローバルリーダー | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り) | ***Defender for Endpoint および Defender 脆弱性管理のアクセス許可のみ*** セキュリティ体制 \ 体制管理 \ 脆弱性管理 (読み取り) ***Defender for Office のみのアクセス許可*** セキュリティ操作 \ セキュリティ データ \ 応答 (管理)  セキュリティ運用 \ 生データ (メール & コラボレーション) \ メール & コラボレーションのメタデータ (読み取り)  セキュリティ運用 \ 生データ(メールとコラボレーション) \ メールとコラボレーションコンテンツ:隔離メール(読み込み)  承認と設定 \ 承認 (読み取り) ***Defender for Office と Defender for Identity のアクセス許可*** 承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)  承認と設定 \ システム設定 (読み取り) |
| セキュリティ閲覧者 | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り) | ***Defender for Endpoint および Defender 脆弱性管理のアクセス許可のみ*** セキュリティ体制 \ 体制管理 \ 脆弱性管理 (読み取り) ***Defender for Office のみのアクセス許可*** セキュリティ操作 \ セキュリティ データ \ 応答 (管理)  セキュリティ運用 \ 生データ (メール & コラボレーション) \ メール & コラボレーションのメタデータ (読み取り)  セキュリティ運用 \ 生データ(メールとコラボレーション) \ メールとコラボレーションコンテンツ:隔離メール(読み込み) ***Defender for Office と Defender for Identity のアクセス許可*** 承認と設定 \ セキュリティ設定 \ コア セキュリティ設定 (読み取り)  承認と設定 \ システム設定 (読み取り) |
| セキュリティ オペレーター | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り)  セキュリティ操作 \ セキュリティ データ \ 応答 (管理)  セキュリティ態勢 \ 態勢管理 \ セキュア スコア (読み取り)  承認と設定 \ セキュリティ設定 (すべてのアクセス許可) | ***Defender for Endpoint および Defender 脆弱性管理のアクセス許可のみ*** セキュリティ操作 \ セキュリティ データ \ 基本的なライブ応答 (管理)  セキュリティ操作 \ セキュリティ データ \ 高度なライブ応答 (管理)  セキュリティ操作 \ セキュリティ データ \ ファイルコレクション (管理)  セキュリティ体制 \ 体制管理 \ 脆弱性管理 (読み取り)  セキュリティ態勢 \ 態勢管理 \ 例外処理 (管理)  セキュリティ態勢 \ 態勢管理 \ 修復処理 (管理) ***Defender for Office のみのアクセス許可*** セキュリティ運用 \ 生データ (メール & コラボレーション) \ メール & コラボレーションのメタデータ (読み取り)  セキュリティ運用 \ 生データ(メールとコラボレーション) \ メールとコラボレーションコンテンツ:隔離メール(読み込み)  承認と設定 \ システム設定 (読み取りと管理) ***Defender for Identity のアクセス許可*** 承認と設定 \ システム設定 (読み取り) |
| SOCアイデンティティレスポンダー | セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理)  セキュリティ操作 \ セキュリティ データ \ 応答 (管理) | 該当なし |
| Exchange 管理者 | セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り)  セキュリティ態勢 \ 態勢管理 \ エクスポージャー管理（管理） | ***Defender for Office のみのアクセス許可*** セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ運用 \ 生データ (メール & コラボレーション) \ メール & コラボレーションのメタデータ (読み取り)  承認と設定 \ システム設定 (読み取りと管理) |
| SharePoint 管理者 | セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り)  セキュリティ態勢 \ 態勢管理 \ エクスポージャー管理（管理） | 該当なし |
| サービス サポート管理者 | セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り) | 該当なし |
| ユーザー管理者 | セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り) | 該当なし |
| HelpDesk 管理者 | セキュリティ態勢 \ 態勢管理 \ 露出管理 (読み取り) | 該当なし |
| コンプライアンス管理者 | 該当なし | ***Defender for Office のみのアクセス許可*** セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)  セキュリティ操作 \ セキュリティ データ \ アラート (管理) |
| コンプライアンス データ管理者 | 該当なし | コンプライアンス管理者と同じ |
| 課金管理者 | 該当なし | 該当なし |

注:

Microsoft Defender統合 RBAC モデルをアクティブ化することで、セキュリティ 閲覧者ロールとグローバル リーダー ロールを持つユーザーに、モデルに統合されたワークロードからのリソースへの読み取り専用アクセス権が付与されます。 ただし、Microsoft Defender for Endpoint のデバイス データにアクセスするには、セキュリティ閲覧者のアクセス許可が有効になる前に、さらに構成が必要です。 詳細については、「 [始める前に」セクションを](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/configure-asset-rules"} -->
## 資産ルール管理でデバイスの動的ルールを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpointの資産ルール管理を使用して、デバイスの動的タグ付けを構成します。

重要

この記事の一部の情報は、一般公開前に大幅に変更される可能性があるプレリリース製品/サービスに関連しています。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

デバイスの動的ルールは、特定の条件に基づいてタグとデバイス値を自動的に割り当て、時間を節約し、デバイス インベントリの精度を確保することで、デバイス コンテキストを管理するのに役立ちます。 動的ルールは、条件が満たされなくなったときにタグを削除したり値を更新したりすることで、デバイスの関連性を維持します。

絶えず変化する企業環境でデバイスの正確なインベントリを維持することは、セキュリティと IT チームにとって重要なタスクです。 デバイスの価値やタグなど、多くの組織がセキュリティ ワークフローで使用するデバイス コンテキストを効果的に管理できないと、セキュリティの脆弱性が発生する可能性があります。

また、デバイスでは、ビジネス ニーズの変化により、更新、置換、または再構成が必要になる場合があります。 これにより、デバイス インベントリの継続的な管理を担当するセキュリティチームと IT チームにとって大きな課題が生じ、デバイスが時間の経過と同時に効果的に追跡および管理されるようにすることができます。

Microsoft Defender ポータルの**資産ルール管理**で動的ルールを作成すると、特定の OS バージョンでデバイスにタグを付けたり、特定の名前付け規則を持つデバイスに値を割り当てたりするなどのデバイス管理の手順を作成できます。

### 新しい動的ルールを作成する

ルールは、デバイス名、ドメイン、OS プラットフォーム、インターネット接続状態、オンボード状態、手動デバイス タグに基づいて行うことができます。 既存のタグを選択するか、新しいタグを作成することができます。 選択したタグまたは新たに作成されたタグは、設定した条件に基づいて適用されます。

次の手順では、Microsoft Defender XDRで新しい動的ルールを作成する方法について説明します。

1. すべてのデバイスでアクションを表示および実行できるユーザーとして、[Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、**設定**&gt;Microsoft Defender XDR&gt; を選択します。
3. [ **新しいルールの作成] を選択します**。
4. **[ルール名**] と [**説明]** \* を入力します。
5. [ **次へ** ] を選択して、割り当てる条件を選択します。

    [Image: [ルールの条件] ページのスクリーンショット]
6. [ **次へ** ] を選択し、この規則に適用するタグを選択します。

    [Image: アクション ページのスクリーンショット]
7. [ **次へ** ] を選択してルールの確認と作成を完了し、[送信] を選択 **します**。

    注:

    ポータルに変更が反映されるまでに最大 1 時間かかる場合があります。

#### デバイス インベントリで動的タグを表示する

Microsoft Defender ポータルの **[デバイス インベントリ**] ページで、割り当てられている動的タグを確認できます。

注:

動的タグは、 [セキュリティ ベースライン評価](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-baselines)ではサポートされていません。

個々のデバイスでタグを表示するには:

1. [Microsoft Defenderポータル](https://security.microsoft.com)で、**Assets**ナビゲーションメニューから**「Devices**」を選択します。
2. [ **デバイス インベントリ] ページで** 、表示するデバイス名を選択します。
3. [ **タグの管理] を選択します**。

    [Image: マシン タグ ページのスクリーンショット]

#### 既存の動的ルールを更新する

動的ルールによって設定された動的タグとデバイス値を手動で更新することはできません。

Warnung

動的ルールを削除するとそれが削除され、タグやデバイスの割り当てに影響を与えることがあります。 ルールを残しつつ適用をやめたい場合は、「**削除**」ではなく**「オフ**」を選択してください。

ルールを編集、削除、またはオフにするには、[ **資産ルール管理** ] ページでルールを選択し、[ **編集]**、[ **削除**]、または **[オフ]** を選択します。

[Image: ルールの詳細ページのスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/configure-attack-disruption"} -->
## Microsoft Defender XDRで自動攻撃の中断を構成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: Microsoft Defender XDR で、Defender for Endpoint、Defender for Identity、Defender for Cloud Apps、および Microsoft Sentinel との統合を含む、自動攻撃妨害の前提条件を構成する方法について説明します。

Microsoft Defender XDRには、高度で影響の大きい攻撃から環境を保護できる強力な[自動攻撃中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)機能が含まれています。

[Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)で自動攻撃中断機能を構成します。 始める前に、ライセンス、許可、製品固有のセットアップ要件の 前提 条件を確認しましょう。 すべての設定が完了したら、インシデントとアクション センターで包含アクションを表示および管理できます。 また、必要に応じて、自動攻撃の中断設定を変更できます。

Microsoft Defender for Endpointが導入されると、自動攻撃妨害によって管理されていないデバイスやユーザーが含まれたり、侵害されたワークステーションをネットワークから自動的に隔離したりできます。 自動デバイス隔離機能は現在プレビュー中です。 各応答アクションの詳細については、「 [自動応答アクション](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption#automated-response-actions)」を参照してください。

### 前提条件

Microsoft Defenderで自動攻撃の中断を構成するための前提条件を次に示します。

| 要件 | 詳細 |
| --- | --- |
| サブスクリプションの要件 | 次のいずれかのサブスクリプション: <br>- Microsoft 365 E5 または A5<br>- Microsoft Defender スイート アドオンを使用したMicrosoft 365 E3<br>- Enterprise Mobility + Security E5 アドオンを使用したMicrosoft 365 E3<br>- Microsoft 365 A5 セキュリティ アドオンを使用したMicrosoft 365 A3<br>- Windows 10 Enterprise E5 または A5<br>- Windows 11 Enterprise E5 または A5<br>- Enterprise Mobility + Security (EMS) E5 または A5<br>- Office 365 E5 または A5<br>- Microsoft Defender for Endpoint (プラン 2)<br>- Microsoft Defender for Identity<br>- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）<br>- Defender for Office 365 (プラン 2)<br>- Microsoft Defender for Business<br><br><br>[「Microsoft Defender XDR ライセンス要件」を](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)参照してください。 |
| デプロイ要件 | - Defender 製品のデプロイ (たとえば、Defender for Endpoint、Defender for Office 365、Defender for Identity、Defender for Cloud Apps)<br>    - デプロイが広いほど、保護範囲が広くなります。 たとえば、特定の検出でMicrosoft Defender for Cloud Apps信号を使用する場合、この製品は、関連する特定の攻撃シナリオを検出するために必要です。<br>    - 同様に、自動応答アクションを実行するには、各Defender製品をデプロイする必要があります。 例えば、Microsoft Defender for Endpointは管理されていないデバイスを収容したり、オンボーディングされたワークステーションを隔離したりすることが求められます。<br>- Microsoft Defender for Endpointのデバイスディスカバリーは、自動的な**Contain device Action**のために**標準ディスカバ**リーに設定されています。<br>- Okta や AWS (プレビュー) などの外部プラットフォームでの攻撃中断アクションの場合: 関連するプロバイダー コネクタがデプロイされた統合セキュリティ運用ポータルに接続された分析ワークスペースMicrosoft Sentinel。 |
| アクセス許可 | 自動攻撃中断機能を構成するには、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) のいずれかで、次のいずれかのロールが割り当てられている必要があります。 <br>- グローバル管理者<br>- セキュリティ管理者<br>- ユーザー管理者<br>- 認証管理者<br>- 特権認証管理者<br>- ディレクトリ製作者<br>- ヘルプデスク管理者<br>- セキュリティ オペレーター<br><br>保留中のアクションを確認、承認、拒否するなど、自動調査と対応の機能を使用するには、「 [アクション センター タスクに必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks)」を参照してください。 |

#### Microsoft Defender for Endpointの前提条件

自動攻撃の中断をサポートするには、Microsoft Defender for Endpointには、デバイス グループの最小の Sense クライアント バージョンと適切な自動化設定が必要です。

##### 自動デバイス隔離の前提条件と安全対策(プレビュー)

自動デバイス分離は、Microsoft Defender for Endpointによってオンボードおよび管理されているエンド ユーザー ワークステーションでのみ機能します。 アイソレーションはほとんどのネットワークトラフィックをブロックしつつ、必要なDefender for Endpointセキュリティサービスへの接続を維持します。 このアクションはインシデントに関与したデバイスに限定され、定められた時間枠が過ぎると自動的に取り消されます。 セキュリティオペレーターは装置を早く解放することができます。

隔離されたデバイスが特定のプロセスや宛先にアクセスする必要がある場合は、 [選択的分離除外](https://learn.microsoft.com/ja-jp/defender-endpoint/network-isolation-exclusions)を設定してください。 自動攻撃妨害によって特定のデバイスが隔離されるのを防ぐために、 [自動攻撃妨害除外を設定し](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption-exclusions)てください。

##### Sense クライアントの最小バージョン (MDE クライアント)

Senseエージェントは、各デバイスで動作するMicrosoft Defender for Endpointのセンサーコンポーネントです。 **Contain User** アクションが動作するために必要な最低限のSense Agentバージョンはv10.8470です。 以下のPowerShellコマンドを実行することで、デバイス上のSense Agentのバージョンを特定できます。

Microsoft Defender for Endpointがインストールされていることとインストール経路を特定するために、レジストリを照会してください:

```powershell
Get-ItemProperty -Path 'Registry::HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows Advanced Threat Protection\' -Name "InstallLocation"
```

または、レジストリからMsSense DLLバージョンを読み込んでインストール済みセンサーのバージョンを確認するには、以下のコマンドを実行してください。

```powershell
Get-ItemProperty -Path 'Registry::HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows Advanced Threat Protection\Status' -Name "MsSenseDllVersion"
```

##### 組織のデバイスの自動化設定

デバイス グループ ポリシーの自動化設定を確認して、自動調査を実行するかどうか、および修復アクションが自動的に実行されるか、承認後にのみ実行されるかを判断します。 次の手順を実行するには、グローバル管理者またはセキュリティ管理者である必要があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. **アクセス許可** の &gt;&gt;&gt;**デバイス グループ** に移動します。
3. デバイス グループ ポリシーを確認し、[ **修復レベル** ] 列を確認します。 **[完全] - 脅威を自動的に修復** することをお勧めします。

デバイス グループを作成または編集して、グループごとに適切な修復レベルを設定することもできます。 **半自動化**レベルを選択すると、手動による承認を必要とせずに自動攻撃の中断をトリガーできます。 デバイス グループを自動封じ込めの対象から除外するには、自動化レベルを **自動応答なし** に設定できます。 この設定は強くお勧めしません。これは、限られた数のデバイスに対してのみ行う必要があります。

注:

攻撃の中断は、デバイスのMicrosoft Defenderウイルス対策の動作状態に関係なく、デバイスに対して機能する可能性があります。 Microsoft Defender ウイルス対策の動作状態は、アクティブ、パッシブ、または EDR ブロック モードにすることができます。

#### Microsoft Defender for Identity の前提条件

自動攻撃の中断をサポートするには、Microsoft Defender for Identityドメイン コントローラーの監査と適切に構成されたアクション アカウントが必要です。

##### ドメイン コントローラーで監査を設定する

ドメイン コントローラーで監査を設定するには、「[Windows イベント ログの監査ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)する」を参照してください。 ID センサーのDefenderが展開されているドメイン コントローラーで、必要な監査イベントが構成されていることを確認します。

##### アクション アカウントを検証する

Defender for Identity を使用すると、ID が侵害されたときにオンプレミスの Active Directoryアカウントを対象とする修復アクションを実行できます。 これらのアクションを実行するには、Defender for Identity に必要なアクセス許可が必要です。 既定では、Defender for Identity センサーはドメイン コントローラーの LocalSystem アカウントを偽装し、アクションを実行します。 この既定の LocalSystem アカウントのなりすましは変更できるため、Defender for Identity に必要な権限があること、または既定の LocalSystem アカウントを使用していることを確認してください。

アクション アカウントの詳細については、[Microsoft Defender for Identity のアクション アカウントを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)を参照してください。

Active Directory アカウントをオフにするドメイン コントローラーに Defender for Identity センサーを展開する必要があります。

注:

ユーザーをアクティブ化またはブロックするための自動化がある場合は、自動化が中断を妨げる可能性があるかどうかをチェックします。 たとえば、すべてのアクティブな従業員がアカウントを有効にしていることを定期的に確認して強制する自動化が実施されている場合、攻撃の検出中に攻撃の中断によって非アクティブ化されたアカウントが誤ってアクティブ化される可能性があります。

#### Microsoft Defender for Cloud Appsの前提条件

自動攻撃の中断をサポートするには、Microsoft Defender for Cloud Appsに適切に構成された Microsoft Office 365 コネクタが必要です。

##### Microsoft Office 365 コネクタ

Microsoft Defender for Cloud Appsコネクタを介してMicrosoft Office 365に接続する必要があります。 Defender for Cloud Appsに接続するには、「[Microsoft 365 をMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365#connect-microsoft-365-to-microsoft-defender-for-cloud-apps)」を参照してください。

Important

機能の完全な機能を確保するには、Microsoft 365 コネクタを適切に構成する必要があります。 Defender for Cloud AppsでMicrosoft 365コネクタを設定する際、すべてのチェックボックスを選択し、Microsoft Entra IDアプリを有効にするオプションも含まれます。 必要なすべてのオプションを選択しないと、次の結果になる可能性があります。

- 機能の一部または機能低下
- 重要なアクション (アプリ ガバナンスや中断フローなど) を実行できない
- 操作エラーの可能性の増加

#### Microsoft Defender for Office 365 の前提条件

自動攻撃の中断をサポートするために、Microsoft Defender for Office 365には、Exchange Onlineおよび特定のメールボックス監査ログ イベントでホストされているメールボックスが必要です。

##### メールボックスの場所

メールボックスは、Exchange Onlineでホストする必要があります。

##### メールボックス監査ログ

少なくとも、MailItemsAccessed、UpdateInboxRules、MoveToDeletedItems、SoftDelete、HardDelete の各メールボックス イベントを監査します。

メールボックス監査の管理については、[メールボックス監査の管理](https://learn.microsoft.com/ja-jp/purview/audit-mailboxes)を参照してください。

#### 外部プラットフォームのMicrosoft Sentinel前提条件 (プレビュー)

okta と AWS の攻撃中断アクションを有効にするには、Microsoft Sentinel分析ワークスペースを統合セキュリティオペレーション ポータルに接続する必要があります。

- Okta の統合とセットアップの手順については、「[Microsoft Sentinelを使用して Okta で攻撃中断アクションを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/okta-attack-disruption)」を参照してください。
- AWS の統合とセットアップの手順については、「[Microsoft Sentinelを使用して AWS で攻撃中断アクションを有効にする](https://learn.microsoft.com/ja-jp/azure/sentinel/aws-disruption)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/configure-email-notifications"} -->
## Microsoft Defender XDRでメールアラート通知を設定する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/configure-email-notifications
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender XDRでメール通知を設定し、特定の受信者に重大度やその他の基準に基づいて新しいセキュリティアラートを通知します。

新しいアラートの指定した受信者に電子メール通知を送信するようにMicrosoft Defender XDRを構成できます。 この機能を使用すると、すぐに通知を受け取り、重大度に基づいてアラートに対処できる個人のグループを特定できます。

[Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)を使用している場合は、(ロールやグループではなく) 特定のユーザーに電子メール通知を設定できます。

注:

- 電子メール通知を構成できるのは、 **セキュリティ設定のアクセス** 許可以上のロールを持つユーザーのみです。 基本的なアクセス許可管理を使用することを選択した場合、セキュリティ管理者の上位ロールを持つユーザーは、電子メール通知を構成できます。
- デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

通知をトリガーするアラートの重大度レベルを設定できます。 メール通知の受信者を追加または削除することもできます。 新しい受信者は、追加後にトリガーされたアラートに関する通知を受け取ります。 アラートの詳細については、「アラート キューの [表示と整理](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)」を参照してください。

ロールベースのアクセス制御 (RBAC) を使用している場合、受信者は通知ルールで構成されたデバイス グループに基づいてのみ通知を受け取ります。 適切なアクセス許可を持つユーザーは、デバイス グループ管理スコープに制限されている通知のみを作成、編集、または削除できます。 すべてのデバイス グループに対して構成された通知ルールを管理できるのは、グローバル管理者 ロールに割り当てられたユーザーだけです。

注:

セキュリティを強化するために、アクセス許可が少ないロールを使用することをお勧めします。 多くのアクセス許可を持つグローバル管理者ロールは、他のロールが適合しない場合にのみ、緊急時にのみ使用する必要があります。

電子メール通知には、アラートに関する基本情報とポータルへのリンクが含まれており、詳細な調査を行うことができます。

### アラート通知のルールを作成する

電子メール通知を送信するデバイスとアラートの重大度と通知受信者を決定するルールを作成できます。

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)に移動し、セキュリティ管理者またはグローバル管理者ロールが割り当てられているアカウントを使用してサインインします。
2. ナビゲーション ウィンドウで、**設定**&gt;**Endpoints**&gt;**General**&gt;**メール通知** を選択します。
3. [ **項目の追加]** をクリックします。
4. [全般] 情報を指定します。

    - **[ルール名** ] - 通知ルールの名前を指定します。
    - **[organization名を含める**] - 電子メール通知に表示される顧客名を指定します。
    - **テナント固有のポータル リンクを含める** - テナント ID を含むリンクを追加して、特定のテナントへのアクセスを許可します。
    - **デバイス情報を含める** - 電子メール アラート本文にデバイス名を含めます。

        注:

        この情報は、Defender データ用に選択した地理的な場所にない受信者メール サーバーによって処理される場合があります。
    - **[デバイス**] - すべてのデバイス (グローバル管理者 ロールのみ) または選択したデバイス グループのアラートを受信者に通知するかどうかを選択します。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。 ([Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)を使用している場合、デバイス グループは適用されません)。
    - **[アラートの重大度** ] - アラートの重大度レベルを選択します。
5. **[次へ]** をクリックします。
6. 受信者のメール アドレスを入力し、[ **受信者の追加**] をクリックします。 複数のメール アドレスを追加することができます。
7. [ **テストメールの送信**] を選択して、メール受信者が電子メール通知を受信できることを確認します。
8. [ **通知ルールの保存] をクリックします**。

### 通知ルールを編集する

既存の通知ルールを編集するには、次の手順に従います。

1. 編集する通知ルールを選択します。
2. [全般] タブと [受信者] タブの情報を更新します。
3. [ **通知ルールの保存] をクリックします**。

### 通知ルールを削除する

通知ルールを削除するには、次の手順に従います。

Warnung

通知ルールの削除は永久的です。 そのルールに関する今後のメール通知は停止し、誤って削除した場合はルールを再作成する必要があります。

1. 削除する通知ルールを選択します。
2. **[削除]** をクリックします。

### アラートの電子メール通知のトラブルシューティング

次のトラブルシューティング情報では、アラートに電子メール通知を使用するときに発生する可能性がある問題について説明します。

**問題：** 目的の受信者は、通知を受け取っていないと報告します。

**ソリューション：** 通知が電子メール フィルターによってブロックされていないことを確認します。

1. 電子メール通知が迷惑メール Email フォルダーに送信されていないことを確認します。 [迷惑メールではない] としてマークします。
2. メール セキュリティ製品がメール通知をブロックしていないことを確認します。
3. メール通知がブロックされたり、別のフォルダに移動されたりしていないか、メールアプリのルールを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/configure-event-hub"} -->
## Microsoft Defender XDR イベント インジェストのAzure Event Hubsを構成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/configure-event-hub
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: ダウンストリームの統合と分析のために、Microsoft Defender XDRからストリーミング イベントを取り込むためのAzure Event Hubsを構成します。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

イベント ハブ名前空間がMicrosoft Defender XDRからイベントを取り込むことができるようにAzure Event Hubsを構成する方法について説明します。 この記事では、必要なリソースプロバイダーの登録方法、Microsoft Entraアプリの登録、正しい権限を持つEvent Hubs名前空間の設定、そしてイベントデータをイベントハブにストリーミングするMicrosoft Defender XDRの設定方法について解説します。

### Event Hubs サブスクリプションで必要なリソース プロバイダーを設定する

Event HubsのAzureサブスクリプションでリソースプロバイダーを登録してください。

1. [Azure portal](https://portal.azure.com) にサインインし
2. **サブスクリプション**&gt;**{ イベント ハブのデプロイ先となるサブスクリプションを選択します }**&gt;**リソース プロバイダー**
3. **Microsoftをチェックしてください。インサイト**は登録されています。 もしなければ、登録してください。

[Image: Microsoft Azure portalの [サービス プロバイダーの一覧] ページ]

### Microsoft Entra のアプリ登録を設定する

サービスプリンシパルとは、アプリがAzureリソースにアクセスする際に使用するアイデンティティです。 アプリ登録を作成すると、Azureは自動的にそのサービスプリンシパルを作成します。

注:

管理者ロールが必要ですし、Microsoft Entra IDは非管理者でもアプリ登録を許可しなければなりません。 また、サービスプリンシパルに役割を割り当てるには、オーナーまたはユーザーアクセス管理者の役割も必要です。 詳細については、「[ポータルでのMicrosoft Entra アプリとサービス プリンシパルの作成 - Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/howto-create-service-principal-portal)」を参照してください。

1. **Microsoft Entra ID** **&gt;アプリの登録**&gt;**で新しい登録を作成してください。**このステップではサービスプリンシパルも作成されます。
2. フォームには名前だけを記入してください。 リダイレクトURIは不要です。

    [Image: Microsoft Azure portalの [アプリケーション名の表示] セクション]

    [Image: Microsoft Azure portalの [概要情報] セクション]
3. **[証明書] &** シークレット&gt;**[新しいクライアント シークレット**] をクリックしてシークレットを作成します。

    警告

    **このクライアントの秘密は一度しか見られません。 このページを離れる前にコピーして保存してください。**

    [Image: Microsoft Azure portalの [クライアント シークレット] セクション]

Microsoft Graph APIはこのクライアント秘密を使ってアプリ登録を認証します。

### Event Hubs 名前空間を設定する

Event Hubs 名前空間を作成し、そのリソース ID をキャプチャして、Microsoft Defender XDRエクスポート構成で使用します。

1. Event Hubs 名前空間を作成します。

    **イベントハブへ&gt;追加**してください。 予想される積載量に応じて、価格帯、スループット単位、自動膨張設定を選択してください。 自動インフレは標準価格設定が必要です。 詳細については、「[価格 - Event Hubs |Microsoft Azure](https://azure.microsoft.com/pricing/details/event-hubs/)。

    注:

    既存のイベントハブを使うこともできます。 ただし、スループットとスケーリングは名前空間レベルで適用されます。 Microsoftは各イベントハブを独自の名前空間に配置することを推奨しています。

    [Image: Microsoft Azure portalの [イベント ハブ] セクション]
2. この名前空間のリソースIDを取得してください。 イベントハブの名前空間のプロパティページ &gt; にアクセスしてください。 **Resource ID**の値をコピーしてMicrosoft 365の設定用に保存します。

    [Image: Microsoft Azure portalの [イベント ハブのプロパティ] セクション]

#### Event Hubs 名前空間アクセスのロールの割り当てを追加する

Event Hubs データ管理に関連するエンティティに、次のロールへのアクセス許可を追加する必要があります。

- **共同作成者**: このロールに関連するアクセス許可は、Microsoft Defender ポータルにログインするエンティティに追加されます。
- **閲覧者**と**Azure Event Hub データ レシーバー**: これらのロールに関連するアクセス許可は、**サービス プリンシパル**のロールが既に割り当てられているエンティティに割り当てられ、Microsoft Entra アプリケーションにログインします。

これらのロールが確実に追加されるようにするには、次の手順を実行します。

**Event Hub Namespace**&gt;**Access Control (IAM)**&gt;**Add** に移動し、**Role assignments** で確認します。

[Image: Microsoft Azure portalのアプリケーション登録サービス プリンシパル セクション]

### Event Hubs を設定する

選択したすべてのイベントタイプを単一のイベントハブに送信するか、各イベントタイプごとに別々のイベントハブを作成することができます。 ご自身のニーズに合った選択肢を選びましょう。

**オプション 1:**

名前空間内に Event Hubs を作成でき、エクスポートするために選択 **したすべての** イベントの種類 (テーブル) がこの **1 つの** Event Hub に書き込まれます。

**オプション 2:**

すべてのイベントの種類 (テーブル) を 1 つのイベント ハブにエクスポートする代わりに、各テーブルを Event Hubs 名前空間内の異なる Event Hubs (イベントの種類ごとに 1 つのイベント ハブ) にエクスポートできます。

このオプションでは、Microsoft Defenderによって Event Hubs が自動的に作成されます。

注:

Event Hub クラスターに含**まれていない** Event Hub 名前空間を使用している場合は、Event Hub 名前空間ごとに 10 イベント ハブのAzure制限があるため、定義した各エクスポート設定でエクスポートするイベントの種類 (テーブル) を最大 10 個まで選択できます。

例:

[Image: Microsoft Azure portalのイベント ハブ セクション]

オプション2を選ぶ場合は、手動でイベントハブを作成しないでください。 代わりに、Microsoft Defender XDRの設定でメールテーブルをEvent Hubsにエクスポートして、Defenderポータルでエクスポートを設定してください。 Microsoft Defender XDRはイベントハブを作成します。

名前空間でイベントハブを作成するには **、Event Hub**&gt;**+ Event Hub**を選択してください。

パーティション数が多いほどスループットも増加します。 この値は期待される負荷に基づいて増やしてください。 メッセージ保持(1)とキャプチャ(オフ)のデフォルト値を使いましょう。

[Image: Microsoft Azure portalのイベント ハブ作成セクション]

これらの Event Hubs（名前空間ではなく）に対しては、Send、Listen クレームを持つ共有アクセス ポリシーを構成する必要があります。 **Event Hub**&gt;**共有アクセスポリシー**&gt;**+ 追加** をクリックし、ポリシー名 (他では使用されていないもの) を指定して、**送信** と **リッスン** をチェックします。

[Image: Microsoft Azure portalの [共有アクセス ポリシー] ページ]

### Microsoft Defender XDRでメールテーブルをEvent Hubにエクスポートするよう設定してください

Event Hubsの名前空間とイベントハブが設定されたら、Microsoft Defender XDRでEvent Hubs経由でイベントデータをエクスポートするように設定してください。

#### Microsoft Defender XDRを設定して、Event Hubs経由でSplunkにメールテーブルを送信します

Event Hubs 経由で電子メール テーブルを Splunk にエクスポートするようにMicrosoft Defender XDRを構成するには、次の手順に従います。

始める前に、アカウントに以下の役割があることを確認してください:

- エクスポートするイベントハブの*ネームスペース*リソースレベルでの**貢献者**役割(またはそれ以上)です。 この役割がないと、エクスポート設定を保存しようとするとエラーが発生します。
- Microsoft Defender XDRとAzureに紐づいたテナントの**セキュリティ管理者**の役割です。

1. [Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)にサインインします。

    [Image: Microsoft Defender ポータルの [設定] ページ]
2. **生データ書き出し &gt; +追加** をクリックします。

    Event Hubs名前空間のリソースIDをSet up Event Hubs名前空間に記録したもの、イベントハブ名、そしてMicrosoft Entraアプリ登録のクライアントシークレットを使ってください。

    **名前**: この値はローカルであり、環境内で動作するものでなければなりません。

    **イベントをイベント ハブに転送する**: このチェック ボックスをオンにします。

    **Event-Hub リソースID**:Event Hubs名前空間に記録したEvent Hubs名前空間のリソースIDを入力します。

    **Event-Hub 名**: イベントハブの設定時に名前空間にイベントハブを作成した場合、そのイベントハブ名をここに貼り付けてください。

    Microsoft Defender XDRイベントの種類 (テーブル) ごとに Event Hubs を作成することを選択した場合は、**Event-Hub 名**フィールドを空のままにします。

    **イベントの種類**: Event Hubs に転送してからカスタム アプリに転送する高度なハンティング テーブルを選択します。 アラート テーブルはMicrosoft Defender XDRから、デバイス テーブルは Microsoft Defender for Endpoint (EDR) から、Email テーブルはOffice 365のMicrosoft Defenderから取得されます。 Email イベントは、すべてのEmailトランザクションを記録します。 URL (安全なリンク)、添付ファイル (安全な添付ファイル)、および配信後イベント (ZAP) も記録され、[NetworkMessageId] フィールドの [Email イベント] に参加できます。

    [Image: Microsoft Azure portalの [ストリーミング API の設定] ページ]
3. [ **送信**] をクリックしてください。

#### イベントのエクスポートをEvent Hubsに検証する

基本的な高度なハンティング クエリを実行することで、イベントが Event Hubs に送信されていることを確認できます。 クエリでは、 `EmailEvents`、 `EmailAttachmentInfo`、 `EmailUrlInfo`、および `EmailPostDeliveryEvents` Advanced Hunting テーブルを使用して、電子メール関連のデータがエクスポート パイプラインを通過していることを確認します。 **「Hunting**&gt;**Advanced Hunting** **&gt;Query**」を選択し、次のクエリを入力してください。 このクエリは完全な外部結合を用いて、メールイベントと添付ファイル、URL、配達後の詳細を `NetworkMessageId`ごとに関連付け、直近1時間のすべてのメール活動のカウントを提供します。

```console
EmailEvents
|join kind=fullouter EmailAttachmentInfo on NetworkMessageId
|join kind=fullouter EmailUrlInfo on NetworkMessageId
|join kind=fullouter EmailPostDeliveryEvents on NetworkMessageId
|where Timestamp > ago(1h)
|count
```

このクエリでは、他のすべてのテーブルで結合された過去 1 時間に受信したメールの数が表示されます。 クエリ結果には、Event Hubs にエクスポートできるイベントが使用可能かどうかも示されます。 この数に 0 が表示される場合、Event Hubs に送信されるデータは表示されません。

[Image: Microsoft Azure portalの高度なハンティング ページ]

エクスポートするデータがあることを確認したら、[Event Hubs] ページを表示して、メッセージが受信されていることを確認できます。 エクスポートされたメッセージが Event Hubs に表示されるまでに最大 1 時間かかることがあります。

1. Azureで、**Event Hub** に移動し&gt;**名前空間**&gt;**Event Hub** をクリック&gt;**イベント ハブ**をクリックします。
2. [ **概要**] で下にスクロールし、[メッセージ] グラフに [受信メッセージ] が表示されます。 結果が表示されない場合は、カスタム アプリが取り込むメッセージはありません。

[Image: Microsoft 365 Azure portalの [概要] ページ]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/configure-siem-defender"} -->
## Microsoft Defender XDR と SIEM ツールと統合する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: REST APIやコネクターを使ってインシデントを取得し、イベントデータをストリーミングすることで、サポートされているSIEMツールをMicrosoft Defender XDRと統合できます。

この記事では、サポートされているセキュリティ情報およびイベント管理(SIEM)ツールをMicrosoft Defender XDRと統合する方法について説明します。 REST APIを通じてインシデントを引き寄せたり、Azure Event Hubsを通じてイベントデータをSplunk、ArcSight、Elastic、IBM QRadarなどのプラットフォームにストリーミングしたりできます。

### SIEMツールを使ってMicrosoft Defenderのインシデントやストリーミングイベントデータを取得してください

注:

- [Microsoft Defender インシデントは、](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue)関連するアラートとその証拠のコレクションで構成されます。
- [Microsoft Defenderストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api) は、イベント データをMicrosoft Defenderからイベント ハブまたはAzure ストレージ アカウントにストリーミングします。

Microsoft Defenderでは、環境にインストールされている特定の SIEM ソリューションまたはコネクタを表す登録済み Microsoft Entra アプリケーションの OAuth 2.0 認証プロトコルを使用して、Microsoft Entra IDのエンタープライズ テナントから情報を取り込むセキュリティ情報およびイベント管理 (SIEM) ツールがサポートされます。

詳細については、以下を参照してください:

- [Microsoft Defender API のライセンスと使用条件](https://learn.microsoft.com/ja-jp/legal/microsoft-365/api-terms)
- [Microsoft Defender API にアクセスする](https://learn.microsoft.com/ja-jp/defender-xdr/api-access)
- [Hello World の例](https://learn.microsoft.com/ja-jp/defender-xdr/api-hello-world)
- [アプリケーション コンテキストでアクセスする](https://learn.microsoft.com/ja-jp/defender-xdr/api-create-app-web)

セキュリティ情報を取り込むには、次の 2 つの主要なモデルがあります。

1. Azureの REST API からMicrosoft Defender XDRインシデントとその含まれるアラートを取り込む。
2. Azure Event Hubs または Azure Storage アカウント を介したストリーミング イベント データの取り込み。

Microsoft Defenderは現在、次の SIEM ソリューション統合をサポートしています。

- インシデント REST API からのインシデントの取り込み
- Event Hubs を介したストリーミング イベント データの取り込み

### インシデント REST API からのインシデントの取り込み

次の SIEM ソリューションは、incidents REST API から Microsoft Defender XDR のインシデントおよびそれに含まれるアラートを取り込むことをサポートしています。

#### インシデント スキーマ

Microsoft Defender のインシデント プロパティ (含まれているアラートおよび証拠エンティティのメタデータを含む) の詳細については、「[スキーマ マッピング](https://learn.microsoft.com/ja-jp/defender-xdr/api-list-incidents#schema-mapping)」を参照してください。

#### Splunk にインシデントを取り込む

以下をサポートする、完全にサポートされている新しい Splunk アドオン for Microsoft Security を使用します。

- 以下の製品からのアラートを含むインシデントを取り込み、これらはイベントデータの正規化を用とする標準スキーマであるSplunkの共通情報モデル(CIM)にマッピングされています:

    - Microsoft Defender
    - Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
    - Microsoft Defender for IdentityとMicrosoft Entra ID保護
    - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Defender for Endpoint アラート (Defender for Endpoint のAzure エンドポイントから) を取り込み、これらのアラートを更新する
- Microsoft DefenderインシデントやMicrosoft Defender for Endpointアラートの更新のサポートとそれぞれのダッシュボードが、Microsoft 365 App for Splunk に移行しました。

詳細情報:

- Microsoft Security 用 Splunk アドオンについては、[Splunkbase の Microsoft セキュリティ アドオンに関するページを](https://splunkbase.splunk.com/app/6207/#/overview)参照してください。
- Splunk 用 Microsoft 365 アプリについては、[Splunkbase の Microsoft 365 アプリを](https://splunkbase.splunk.com/app/3786/)参照してください

#### Micro Focus ArcSight にインシデントを取り込む

新しいMicrosoft Defender XDR用SmartConnectorは、インシデントデータをArcSightに取り込み、そのインシデントデータを共通イベントフレームワーク(CEF)にマッピングします。

新しい ArcSight SmartConnector for Microsoft Defender XDRの詳細については、「[ArcSight 製品ドキュメント」を参照してください](https://www.microfocus.com/documentation/arcsight/arcsight-smartconnectors-8.4/microsoft-365-defender/index.html)。

SmartConnectorは、現在は廃止されたMicrosoft Defender for Endpoint用の従来のFlexConnectorに代わるものです。

#### Elastic にインシデントを取り込む

Elastic Security は、SIEM の脅威検出機能とエンドポイントの防止と対応機能を 1 つのソリューションに組み合わせたものです。

Microsoft Defender XDRと Defender for Endpoint の Elastic 統合により、組織は Elastic Security 内の Defender からのインシデントとアラートを利用して、調査とインシデント対応を実行できます。 エラスティックは、堅牢な検出ルールを使用して脅威をすばやく検出するクラウド、ネットワーク、エンドポイント ソースなど、他のデータ ソースとこのデータを関連付ける。

Elastic コネクタの詳細については、[Microsoft M365 Defender | Elastic docs](https://docs.elastic.co/integrations/m365_defender)を参照してください。

### Event Hubs を介したストリーミング イベント データの取り込み

ストリーミング イベント データ統合の場合は、まず、Microsoft Entra テナントから Event Hubs または Azure Storage アカウントにイベントをストリーミングする必要があります。 詳細については、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。

Streaming API でサポートされるイベントの種類の詳細については、サポート[されているストリーミング イベントの種類Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/supported-event-types)参照してください。

#### イベント データを Splunk にストリーミングする

Azure Event Hubsからイベントを取り込むには、Microsoft Cloud Services 用 Splunk アドオンを使用します。

Microsoft Cloud Services 用 Splunk アドオンの詳細については、[Splunkbase の Microsoft Cloud Services アドオンに関するページを](https://splunkbase.splunk.com/app/3110/)参照してください。

#### イベント・データを IBM QRadar にストリーム配信する

Microsoft Defender [ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api) を呼び出す新しい IBM QRadar Microsoft Defender XDR Device Support Module (DSM) を使用します。これにより、Event Hubs または Azure Storage アカウントを介してMicrosoft Defender製品からストリーミング イベント データを取り込めます。 サポートされているイベントの種類の詳細については、「 [サポートされているイベントの種類](https://learn.microsoft.com/ja-jp/defender-xdr/supported-event-types)」を参照してください。

#### イベント データを Elastic にストリーム配信する

Elastic Streaming API の統合の詳細については、「 [Microsoft M365 Defender |エラスティック ドキュメント](https://docs.elastic.co/integrations/m365_defender)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/contact-defender-support"} -->
## Microsoft Defender サポートにお問い合わせください - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support
- Service: defender-xdr
- Article date: 2026-06-15
- Summary: Defender ポータルを使用してMicrosoft Defenderサポートに問い合わせる方法について説明します。

Microsoft Defenderサポート プロセスは、一般的な問題の解決策を見つけ、サポート ケースを Microsoft サポート チームに提出するのに役立ちます。 この記事では、Defender ポータルでサポート ウィジェットにアクセスする方法、推奨されるセルフ ヘルプ記事を確認する方法、直接サポートが必要な場合にサービス要求を開く方法について説明します。

### 前提条件

サポート ケースを開く前に、次の要件を満たす必要があります。

- **サービス サポート管理者またはヘルプデスク管理者ロール**が必要です。

    ロールのアクセス許可の詳細については、「 [セキュリティ管理者のアクセス許可](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-administrator)」を参照してください。

    管理者ロールの詳細については、「管理者ロール [について](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/about-admin-roles?view=o365-worldwide&preserve-view=true)」を参照してください。
- Microsoft Defender for Endpoint Plan 1 または Plan 2 のライセンスが必要です。 organizationが Defender for Servers プラン 1 またはプラン 2 のみを使用している場合は、サポート ケースを開くために少なくとも 1 つの Defender for Endpoint ライセンスも必要です。

### ウィジェットにアクセスする

Defender ポータルでサポート ウィジェットを開くには、次の手順に従います。

1. Defender ポータル ページの右上にある疑問符を選択します

    [Image: Defender ポータルの連絡先サポート疑問符アイコンを示すスクリーンショット。]
2. [ ***ヘルプ方法*** ] 検索ボックスに質問を入力します。

    [Image: サポートの質問を入力する場所を示すスクリーンショット。]
3. 以下のいずれかのオプションを選択できます。

    - 問題を解決する方法を説明する簡単な説明を確認します。
    - サービス要求を開くには、Microsoft サポートにお問い合わせください。

### 分析情報と推奨されるサポート記事を表示する

このセクションでは、質問に関連する記事を示します。 検索ボックスに質問を入力して、一致する記事を見つけます。

[Image: 質問された関連するサポートの質問に対する自動生成された回答を示すスクリーンショット。]

推奨される記事で十分でない場合は、サービス要求を開くことができます。

### サポート リクエストを送信する

サービス要求を開くには、[ **サポートに問い合わせる** ] ボタンを選択します。 これにより、直面している問題の詳細を提供できるフォームが開きます。

1. 直面している問題、電話番号、メール アドレスのタイトルと説明を入力します。
2. (省略可能) サポート案件の追加コンテキストを提供するために、問題に関連する最大 5 つの添付ファイルを含めます。
3. 該当する場合は、タイム ゾーンと別の言語を選択します。 要求は Microsoft サポート Team に送信されます。

    [Image: Defender ポータルを使用してサポート チケットを開くために入力する必要がある連絡先の詳細を示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/content-hub-defender"} -->
## Microsoft DefenderでISOCとContent Hubを組み合わせて使う - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/content-hub-defender
- Service: microsoft-sentinel
- Article date: 2026-11-15
- Summary: Microsoft Defender の ISOC で Content Hub を使用して、サポートされているワークスペースレベルおよびテナントレベルのセキュリティコンテンツを検出、インストール、管理する方法を学びます。

Microsoft Defender の統合セキュリティオペレーションセンター(ISOC)と連携したコンテンツハブを使用して、ワークスペースおよび Microsoft Defender 向けのサポートされているセキュリティコンテンツを発見、インストール、管理します。

Content Hubは、ワークスペースレベルとテナントレベルのコンテンツの統一体験をサポートします。 アクセス可能なワークスペースのソリューションインストール状況を確認し、サポート対象コンテンツを個々のワークスペースにインストールし、テナントスコープでサポートされている Microsoft Defender コンテンツを展開できます。

ソリューションには、ワークスペースレベルのコンテンツや、Defender ワークブックやカスタム検出などの Defender レベルのコンテンツが含まれます。 インストール可能なコンテンツは、展開対象とあなたの権限によって異なります。

Note

サポートされているコンテンツタイプや展開オプションは、テナント構成および選択した展開対象によって異なります。

### [前提条件]

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- ワークスペースレベルのコンテンツをインストールするために、[ISOC ワークスペース](https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace)または既存の Microsoft Sentinel ワークスペースを持っています。
- 次のアクセス許可があります。
    - Defender RBACにおいて:
        - **Content hub read** で利用可能なコンテンツを見つけてください。
        - **コンテンツ ハブの管理**でソリューションのインストールと管理を行います。
    - Azure の場合:
        - ワークスペースレベルのソリューションをインストールするには、リソース グループに**デプロイ**権限が必要です。
        - テナントレベルの展開の場合、管理グループが構成され、適切な展開権限が割り当てられている必要があります。

テナントスコープにサポートされている Defender レベルのコンテンツをインストールするのに、ISOC ワークスペースは必須ではありません。

### コンテンツの検出

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **コンテンツ管理**&gt;**コンテンツハブ**に移動します。
3. 解決策を探すか、利用可能なフィルターを使ってコンテンツを見つけてください。
4. ソリューションを選択して、その詳細、サポートされているコンテンツタイプ、および利用可能なインストール対象を表示します。

Content Hub は、アクセス権限を持つワークスペース内のソリューションインストールを統一的に表示します。

- ソリューション一覧には利用可能なターゲットのインストール状況が表示されます。 ソリューションの状態にカーソルを合わせると、インストール済みターゲットが表示されます。
- ソリューション詳細パネルには、アクセス可能なワークスペースのインストール状況とバージョンが表示されます。
- パッケージ詳細パネルでは、各該当ターゲットタイプ（プライマリ、セカンダリ、テナントレベル）で利用可能なサポートされているコンテンツタイプのプレビューが表示されます。

アクセスが許可され、アクセス可能なワークスペースとコンテンツのみが利用可能です。

### ソリューションコンテンツをインストールする

Content Hubは、ソリューションコンテンツを個々のワークスペースにインストールし、テナントの範囲でサポートされているDefenderレベルのコンテンツを展開することをサポートします。

インストールオプションは、ソリューションに含まれるコンテンツタイプや、組織で利用可能な展開対象によって異なります。

#### ワークスペースにコンテンツをインストール

ワークスペースにサポートされているソリューションコンテンツをインストールするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **コンテンツ管理**&gt;**コンテンツハブ**に移動します。
3. インストールしたいソリューションを検索して選択します。
4. **詳細**を表示します。
5. **を選択して**を作成します。
6. **「Basics**」タブで、ソリューションを展開したいサブスクリプション、リソースグループ、ワークスペースを選択します。
7. 「 **次** 」を選択して利用可能な構成を確認してください。
8. **レビュー+作成**タブで、検証完了を待ちます。
9. **を選択して**を作成します。

同じソリューションを複数のワークスペースにインストールするには、各ワークスペースごとにインストールプロセスを繰り返してください。

インストール後、ソリューションに含まれるデータコネクタを設定し、選択したワークスペースへのデータの取り込みを開始します。

#### Defenderレベルのコンテンツをインストール

対象テナント向けには、Content Hub はテナントスコープでの Defender レベルのソリューションコンテンツの展開もサポートします。

サポートされている Defender レベルのコンテンツには以下が含まれます:

- **Defender ワークブック**
- **カスタム検出**

Defenderレベルのコンテンツは、個々のワークスペースではなくテナントスコープでインストールされます。 ISOCやMicrosoft Sentinelワークスペースを作成または選択することなく、サポートされているテナントレベルのソリューションをインストールできます。

ソリューションにワークスペースレベルと Defender レベルのコンテンツの両方が含まれている場合、ワークスペースレベルのコンテンツはワークスペースの選択が必要であり、サポートされる Defender レベルのコンテンツはテナントスコープで展開されます。

Content hubからインストールされたDefenderレベルのコンテンツは、デフォルトで読み取り専用で無効になっています。 サポートされているコンテンツを変更または有効化するには、コピーを作成します。

#### インストール済みのカスタム検出を管理する

Content Hubからインストールされたカスタム検出はデフォルトで無効になっています。

インストール済みのカスタム検出を有効化または変更するには、検出のコピーを作成し、そのコピーを有効にしてください。

ソリューションが更新されると、Content Hub は元のプラットフォーム管理コンテンツを上書きできます。 顧客が作成したコピーは上書きされません。

### インストール済みのソリューションを更新してください

インストール済みのソリューションに利用可能なアップデートがあれば、Content Hubから更新できます。

更新はソリューションのインストール対象に応じて適用されます:

- **ワークスペースレベルのコンテンツ:** インストールされている各ワークスペースごとにソリューションを個別に更新してください。
- **Defender レベルのコンテンツ:**更新はテナントスコープで適用されます。

プラットフォーム管理コンテンツの更新は、顧客が作成したコピーを上書きすることはありません。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **コンテンツ管理**&gt;**コンテンツハブ**に移動します。
3. インストール済みのソリューションを検索して選択してください。
4. **詳細**を表示します。
5. **[更新]** を選択します。
6. ソリューションの設定を確認しましょう。
7. **[Review + create](レビュー + 作成)** を選択します。
8. 検証の完了を待ちます。
9. **[更新]** を選択します。

Note

利用可能な更新プログラムは、ソリューションでサポートされているコンテンツタイプとインストール対象によって異なります。

### インストール済みソリューションの表示と管理

Content Hubは、利用可能なワークスペースおよびテナントレベルの展開ターゲットに対するソリューションのインストールを一元的に表示します。

ソリューションを選択し、その詳細を開くことでインストール状況、展開済みバージョン、およびインストール対象を確認します。

ワークスペースレベルのインストールは独立して管理されます。 個々のワークスペースのソリューションインストールを更新または削除できるが、他のワークスペースのインストールを変更せずに行えます。

Defenderレベルのコンテンツはテナントスコープで管理されます。 ソリューションの詳細には、該当する場合、ワークスペースレベルのインストールと並べてインストール範囲が表示されます。

ソリューションを削除しても、そのソリューションの一部としてインストールされたカスタム検出は削除されません。 これらのカスタム検出は、ソリューションが削除された後も Microsoft Defender に残ります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/copilot-in-defender-device-summary"} -->
## Microsoft Defender の Microsoft Copilot でデバイス情報を要約する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-device-summary
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft Defender の Microsoft Copilot でデバイスの概要を生成します。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot) ポータルのMicrosoft Security Copilotは、セキュリティ チームが AI を利用した調査機能を通じてデバイスの検査を高速化するのに役立ちます。

### 始める前に知っておくこと

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

セキュリティ運用チームは、デバイス データをふるいにかけ、疑わしいアクティビティやエンティティを見つけて悪意のある攻撃を防ぐ任務を負っています。 これらのチームは、大量のデータを要約し、複雑な情報を簡素化して、デバイスの状態とアクティビティを迅速に評価、トリアージし、潜在的に悪意のある攻撃に関連付ける必要があります。

Defender の Copilot のデバイス概要機能を使用すると、セキュリティ チームは、デバイスのセキュリティ態勢、脆弱なソフトウェアの情報、および異常な動作を取得できます。 セキュリティ アナリストは、デバイスの概要を使用して、インシデントとアラートの調査を迅速化できます。

### Microsoft DefenderでのSecurity Copilot統合

デバイスの概要機能は、Security Copilotへのアクセスをプロビジョニングした顧客向けのMicrosoft Defender ポータルで使用できます。

この機能は、Microsoft Defender XDR プラグインを使用してSecurity Copilotスタンドアロン ポータルでも使用できます。 [Security Copilotにプレインストールされているプラグインの](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)詳細を確認してください。

### 主な機能

Copilot によって生成されるデバイスの概要には、次のようなデバイスに関する注目すべき情報が含まれています:

- 攻撃面の縮小や改ざん防止など、重要なMicrosoft Defender保護機能の状態
- 異常なサインイン試行など、観察された重要なユーザー アクティビティ
- デバイスにインストールされている脆弱なソフトウェアの一覧
- ファイアウォール設定など、デバイスのリスクに影響を与える他のセキュリティ機能の状態
- デバイスが最後にアクティブになった時など、デバイスの状態を示すその他の注目すべき分析情報
- デバイスのプライマリ ユーザー、デバイス グループ、検出されたアプリに関する情報など、Microsoft Intune によって提供されるデバイス分析情報

デバイスの概要機能には、次の方法でアクセスできます:

- メイン メニューの [アセット] から **[デバイス]** を選択して、[デバイス一覧] ページを開きます。 調査するデバイスをリストから選択します。 デバイス ページを開くと、Copilot は選択したデバイスのデバイス情報を自動的に要約し、その概要を Copilot ウィンドウに表示します。

    [Image: Defender の Copilot でのデバイス概要の結果のスクリーンショット。]
- インシデント ページから、インシデント グラフでデバイスを選択し、(1) [ **デバイスの詳細**] を選択できます。 デバイス ウィンドウの (2) [ **集計** ] を選択して、デバイスの概要を生成します。 概要が Copilot ウィンドウに表示されます。

    [Image: Defender の Copilot のインシデント ページでデバイスの概要にアクセスする手順を強調表示したスクリーンショット。]

    インシデントの **[アセット]** タブに一覧表示されているデバイスを選択して、デバイスの概要機能にアクセスすることもできます。 デバイス ウィンドウで **[Copilot]** を選択して、デバイスの概要を生成します。

    [Image: Defender の Copilot でインシデント ページの [アセット] タブの [デバイスの概要] オプションを強調表示したスクリーンショット。]

デバイスの概要の結果を確認します。 結果をクリップボードにコピーしたり、結果を再生成したり、デバイスの概要カードの上にある [その他のアクション] 省略記号 (...) を選択してSecurity Copilot ポータルを開いたりすることができます。

### サンプル デバイスの概要プロンプト

Security Copilot スタンドアロン ポータルでは、次のプロンプトを使用してデバイスの概要を生成できます。

- *Defender インシデント {インシデント番号) のデバイス情報を要約します。*

ヒント

Security Copilot ポータルでデバイスを調査する場合、デバイスの概要機能が結果を確実に提供するように、プロンプトに ***Defender*** という単語を含めることをお勧めします。

### フィードバックの提供

フィードバックは、Copilot によって生成された結果の品質を向上させるのに役立ちます。 Copilot ウィンドウの下部に移動し、フィードバック アイコン [Image: (Defender カードの Copilot のフィードバック アイコンのスクリーンショット)] を選択すると、結果に関するフィードバックを提供できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/copilot-in-defender-file-analysis"} -->
## Microsoft Defender の Microsoft Copilot を使用してファイルを分析する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-file-analysis
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft Defender の Microsoft Copilot を使用してファイルを分析します。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot) ポータルのMicrosoft Security Copilotを使用すると、セキュリティ チームは AI を使用したファイル分析機能を使用して、悪意のある疑わしいファイルをすばやく特定できます。

### 始める前に知っておくこと

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

攻撃を追跡して解決するセキュリティ運用チームには、潜在的に悪意のあるファイルを迅速に分析するためのツールとテクニックが必要です。 高度な攻撃では、検出を回避するために、正規のファイルやシステム ファイルを模倣したファイルがよく使用されます。 さらに、この分野のセキュリティ アナリストが新しい場合は、利用可能な分析ツールや手法を使用するために、かなりの時間と経験を積む必要があるかもしれません。

Defender の Copilot のファイル分析機能は、信頼性が高く完全なファイル調査結果を即座に提供することで、ファイル分析の学習障壁を軽減します。 この機能により、あらゆるレベルのセキュリティ アナリストがより短い処理時間で調査を完了できるようになります。 レポートには、ファイルの概要、ファイルの内容の詳細、ファイルの評価の概要が含まれます。

### Microsoft DefenderでのSecurity Copilot統合

ファイル分析機能は、Security Copilotへのアクセスをプロビジョニングした顧客がMicrosoft Defenderで利用できます。

Security Copilotスタンドアロン ポータル ユーザーには、Microsoft Defender XDR プラグインを使用したファイル分析機能やその他のDefender機能もあります。 [Security Copilotにプレインストールされているプラグインの](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)詳細を確認してください。

### 主な機能

Copilot によって生成されるファイル分析結果には通常、次の情報が含まれます:

- **概要** - ファイルが悪意のあるファイルまたは潜在的に不要なファイルである場合の検出名、証明書や署名者などの重要なファイル情報、評価に寄与するファイルの内容の概要など、ファイルの評価が含まれます。
- **詳細** - ファイル内で見つかった*文字列*を強調表示し、ファイルが使用する *API 呼び出し*を一覧表示し、ファイルの関連する*証明書*の情報を一覧表示します。

注:

分析結果はファイルの内容によって異なります。

ファイル分析機能には、次の方法でアクセスできます:

- ファイル ページを開きます。 Copilot は、ファイル ページを開くと自動的に分析を生成します。 その後、既定で概要情報が表示される結果が Copilot ペインに表示されます。[Image: Defender の Copilot でのファイル分析結果のスクリーンショット。[詳細の表示] オプションが強調表示されています。]**[詳細の表示]** (上記) を選択して結果全体を表示するか、**[詳細の非表示]** (下記で強調表示) を選択して結果を最小化します。 [Image: Defender の Copilot のファイル分析結果のスクリーンショット。[詳細の非表示] オプションが強調表示されています。]
- インシデント ページから、[攻撃ストーリー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#attack-story) グラフで調査するファイルを選択します。 アラート ページで調査するファイルを選択することもできます。 [Image: ファイル エンティティが強調表示されている攻撃ストーリー グラフのスクリーンショット。] 調査するファイルを選択し、サイド ウィンドウで **[分析** ] を選択して分析を開始します。 結果は Copilot ウィンドウに表示されます。 [Image: ファイル分析ボタンが強調表示されたインシデント ページのスクリーンショット。]

結果をクリップボードにコピーしたり、結果を再生成したり、Security Copilot ポータルを開いたりするには、ファイル分析カードの上にある [その他のアクション] 省略記号 (...) を選択します。

### サンプル ファイル分析プロンプト

Security Copilot スタンドアロン ポータルでは、次のプロンプトを使用してデバイスの概要を生成できます。

- *Defender インシデント {インシデント番号) のファイルについて教えてください。 悪意のあるファイルはどれですか?*

ヒント

Security Copilot ポータルでファイルを調査する場合、ファイル分析機能が結果を確実に提供するように、プロンプトに ***Defender*** という単語を含めることをお勧めします。

### フィードバックの提供

Defender で Copilot によって生成された結果を常に確認してください。 フィードバックは、Copilot によって生成された結果の品質を向上させるのに役立ちます。 フィードバックを提供するには、Copilot ウィンドウの下部にあるフィードバック アイコン [Image: Defender の Copilot カードのフィードバック アイコンのスクリーンショット]を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/create-custom-rbac-roles"} -->
## Microsoft Defender統合ロールベースのアクセス制御 (RBAC) を使用してカスタム ロールを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles
- Service: defender-xdr
- Article date: 2026-11-26
- Summary: Microsoft Defender統合 RBAC でカスタム ロールを作成し、特定のアクセス許可をユーザーまたはグループに割り当てて、Microsoft Defenderポータル エクスペリエンスにきめ細かくアクセスできるようにします。

この記事では、Microsoft Defender の統合されたロールベースのアクセス制御 (RBAC) でカスタム ロールを作成する方法について説明します。 Microsoft Defender統合 RBAC を使用すると、特定のアクセス許可を持つカスタム ロールを作成し、ユーザーまたはグループに割り当てることができ、ポータル エクスペリエンスへのアクセスをきめ細かく制御Microsoft Defender。

[Microsoft Sentinel データ レイク](https://aka.ms/data-lake-overview)のカスタム ロールの作成は、プレビューでサポートされています。 開始する前に、この記事に記載されている 前提条件を 満たしていることを確認してください。

### 前提条件

Microsoft Defender の統合 RBAC でカスタム ロールを作成するには、次のいずれかのロールまたはアクセス許可が割り当てられている必要があります。

- 少なくともMicrosoft Entra IDのセキュリティ管理者。
- Microsoft Defender の統合 RBAC で割り当てられているすべての**認可**アクセス許可。

アクセス許可の詳細については、「 [アクセス許可の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac#permissions-prerequisites)」を参照してください。

**セキュリティ操作**または**データ操作**アクセス許可グループを使用してMicrosoft Sentinel データ レイクのカスタム ロールを作成するには、Microsoft Sentinelに対して Log Analytics ワークスペースを有効にして Defender ポータルにオンボードする必要があります。

- [Microsoft Sentinel を導入する](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard?tabs=defender-portal)
- [Microsoft Defender ポータルにMicrosoft Sentinelを接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)

### カスタム役割を作成する

次の手順では、Microsoft Defender ポータルでカスタム ロールを作成する方法について説明します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。 横のナビゲーション ウィンドウで、下にスクロールして [ **アクセス許可**] を選択します。
2. [**アクセス許可**] ページの **[Microsoft Defender XDR**] で、[**ロール**&gt;**カスタム ロールの作成**] を選択します。
3. 開いたウィザードの [ **基本** ] タブで、ロール名とオプションの説明を入力し、[ **次へ**] を選択します。
4. [ **アクセス許可の選択** ] ページで、必要に応じて次の各項目を選択して、その領域のアクセス許可を構成します。

    - **セキュリティ運用**: 日常的な運用を管理し、インシデントや勧告に対応する役割に対する権限。
    - **セキュリティ体制**: 組織のセキュリティ体制を管理し、Defender 脆弱性の管理 を実行するロールのアクセス許可。
    - **承認と設定**: 承認、セキュリティ設定、システム設定などのポータル構成を変更するロールのアクセス許可。
    - **データ操作** (プレビュー): 組織のセキュリティ データを管理し、高度な分析機能のアクセス許可を制御するためのアクセス許可。 **Microsoft Sentinel データ レイク**のデータ収集でサポートされます。

    各アクセス許可グループの説明列にカーソルを合わせると、そのグループで使用できるアクセス許可の詳細な説明が表示されます。

    選択したアクセス許可グループごとに、追加の **[承認と設定]** サイド ウィンドウのスライドが開きます。ここで、ロールに割り当てる特定のアクセス許可を選択できます。

    **[すべての読み取り専用アクセス許可**] または [**すべての読み取りおよび管理アクセス許可**] を選択した場合、これらのカテゴリに後で追加された新しいアクセス許可も、このロールの下に自動的に割り当てられます。

    詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)」を参照してください。
5. 選択した各アクセス許可グループのアクセス許可の割り当てを完了したら、[ **適用** ] を選択し、[ **次へ** ] を選択して、選択した残りのアクセス許可グループの構成を続行します。

    注:

    すべての読み取り専用アクセス許可またはすべての読み取りおよび管理アクセス許可が割り当てられている場合、それらのアクセス許可カテゴリに今後追加される新しいアクセス許可は、このロールの下で自動的に割り当てられます。

    カスタム アクセス許可を割り当て、新しいアクセス許可が同じカテゴリに追加された場合は、必要に応じて新しいアクセス許可でロールを再割り当てする必要があります。
6. 関連するアクセス許可グループのアクセス許可を選択したら、[ **適用** ] を選択し、[ **次へ** ] を選択してユーザーとデータ ソースを割り当てます。
7. [ **ユーザーとデータ ソースの割り当て** ] ページで、[ **割り当ての追加**] を選択します。

    1. [ **割り当ての追加** ] サイド ウィンドウで、次の詳細を入力します。

        - **割り当て名**: 割り当てがわかりやすい名前を入力します。
        - **従業員**: Microsoft Entra のセキュリティ グループまたは個々のユーザーを選択して、そのロールにユーザーを割り当てます。
        - - **リモート テナント グループ**: このロールに割り当てる 1 つ以上の GDAP リモート テナント グループを選択します。 選択したリモートテナントグループのメンバーであるユーザーは、この割り当てで設定された権限、データソースアクセス、適用されるスコープを継承します。 このオプションにより、組織は確立されたGDAP関係を通じてMicrosoft Defenderの統一RBAC権限を外部テナントに拡張できます。
        - **データ ソース**: **データ ソース** のドロップダウン リストを選択し、割り当てられたユーザーに選択した権限を付与するサービスを選択します。 Microsoft Defender for Endpointなど、1 つのデータ ソースに読み取り専用アクセス許可を割り当てた場合、割り当てられたユーザーは他のサービス (Office 365のMicrosoft Defenderなど) でアラートを読み取ることはできませんMicrosoft Defender for Identity。
        - **データ コレクション**: この割り当ての対象ユーザーには、使用可能なすべての Sentinel ワークスペース、または選択したワークスペースのみに対して権限を付与できます。 たとえば、"セキュリティ操作 - 読み取り専用アクセス許可" を持つロールが作成された場合、1 つのチームに US-Workspace と UK-Workspace にこのロールが割り当てられ、これらのソースからのすべてのアラートにアクセスできるようになります。 同じロールに対して別の割り当てを作成することで、組織内の別のチームに、Sentinel UK-Workspace の UK-Workspace アラートのみにアクセス権を付与できます。
    2. Microsoft Defender の統合 RBAC でサポートされているその他すべてのデータ ソースを含めるには、**将来のデータ ソースを自動的に含める** を選択します。 このオプションを選択すると、統合 RBAC サポート用に追加された将来のデータ ソースも自動的に割り当てに追加されます。
    3. [**割り当ての追加**] サイド ウィンドウ**の [データ コレクション**] 領域に、既定Microsoft Sentinelデータ レイクが既定で一覧表示されます。 [ **編集] を** 選択して、データ レイクへのアクセスを削除するか、カスタム データ レイクの選択を定義します。

    注:

    Microsoft Defender統合 RBAC では、同じロールで必要な数の割り当てを同じアクセス許可で作成できます。 たとえば、すべてのデータ ソースにアクセスできるロール内に割り当てを割り当て、Defender for Endpoint データ ソースからのエンドポイント アラートへのアクセスのみを必要とするチームに対して個別の割り当てを行うことができます。 これにより、ロールの最小数を維持できます。
8. [ **ユーザーとデータ ソースの割り当て]** ページに戻り、[ **次へ** ] を選択してロールと割り当ての詳細を確認します。 [ **送信] を** 選択してロールを作成します。

### ロールと権限にアクセスし、管理するためのロールを作成する

**Authorization** 権限は、ユーザーが Microsoft Defender ポータルでロールと権限を表示、作成、管理できる統合された RBAC 権限です。 Microsoft Entra IDのセキュリティ管理者でない場合は、ロールとアクセス許可にアクセスして管理するための**承認**アクセス許可を持つロールが必要です。 このロールを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にセキュリティ管理者以上としてサインインします。
2. ナビゲーション ウィンドウで、[**アクセス許可] &gt; Microsoft Defender XDR &gt; [ロール] &gt; [カスタム ロールの作成**] を選択します。
3. ロールの名前と説明を入力し、[ **次へ**] を選択します。
4. [ **承認と設定]** を選択し、[ **承認と設定** ] サイド ウィンドウで [ **カスタム アクセス許可の選択] を選択します**。
5. [ **承認]** で、次のいずれかのオプションを選択します。

    - **すべてのアクセス許可を選択する**。 ユーザーは、ロールとアクセス許可を作成および管理できます。
    - **読み取り専用**。 ユーザーは、読み取り専用モードでロールとアクセス許可にアクセスして表示できます。

    例:

    [Image: 権限と役割ページのスクリーンショット]
6. [ **適用]** を選択し、[ **次へ** ] を選択してユーザーとデータ ソースを割り当てます。
7. [ **割り当ての追加]** を選択し、[ **割り当て名]** を入力します。
8. *承認*アクセス許可で割り当てられたユーザーのアクセス スコープを構成するには、次のいずれかのアクセス設定を選択します。

    - **すべてのデータソースを選択**: すべてのデータソースに対するロールを作成および管理する権限をユーザーに付与します。
    - **特定のデータ ソースを選択**: ユーザーに特定のデータソースの役割作成および管理権限を付与します。 たとえば、ドロップダウンから **[Microsoft Defender for Endpoint**] を選択して、Microsoft Defender for Endpoint データ ソースに対してのみ*承認*アクセス許可をユーザーに付与します。
    - **Microsoft Sentinel データレイクコレクション**: ユーザーに Microsoft Sentinel データレイクデータコレクションの*認可*権限を付与します。
9. [**割り当てられたユーザーとグループ**] で、ロールを割り当てるMicrosoft Entraセキュリティ グループまたは個々のユーザーを選択し、[追加] を選択**します**。
10. [ **次へ** ] を選択してロールの確認と作成を完了し、[送信] を選択 **します**。

注:

Microsoft Defender ポータルで、新しいロールまたはインポートされたロールで構成されたアクセス許可と割り当ての適用を開始するには、新しいMicrosoft Defender統合 RBAC モデルをアクティブ化する必要があります。 詳細については、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

### Microsoft Threat Intelligence アラートへのアクセスを制御する

**Microsoft Threat Intelligence** データソースを使用して、Microsoft Defender ポータル内の Nation-State 通知(NSN)アラートへのアクセスを制御します。

ロール割り当てを作成または編集する際は、**データ ソース** から **Microsoft Threat Intelligence** を選択します。 役割の権限は、割り当てられたユーザーができることを決定します:

- **セキュリティ データの基本** (閲覧): NSN アラートを表示します。
- **アラート** (管理):NSNアラートを管理します。

NSNアラートアクセスが必要な既存の割り当てについては、**Microsoft Threat Intelligence**がまだ含まれていない場合は追加してください。 **「今後のデータ ソースを自動的に含める」** が選択されている割り当てには、新たにサポートされたデータ ソースが自動的に含まれます。

この選択により現在のロール割り当ての範囲が決まります。 他のロール割り当てや Microsoft Entra ロールによって付与されたアクセスは削除されません。

これらのアラートの詳細については、「 [アラートソースと脅威検出](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview#alert-sources-and-threat-detection)」を参照してください。

### Microsoft Defender for Identityのスコープ付きロールを構成する

Microsoft Defender for Identity (MDI) によって管理される ID に対して、Microsoft Defender 統合 RBAC (URBAC) モデルを使用してスコープ付きアクセスを構成できます。 これにより、特定の Active Directory ドメインまたは組織単位へのアクセスと可視性を制限し、チームの責任に合わせて調整し、不要なデータの公開を減らすことができます。

詳細については、「[Microsoft Defender for Identityのスコープ付きアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)」を参照してください。

### Cloud のMicrosoft Defenderのスコープ付きロールを構成する

Microsoft Defender for Cloudによって管理されるリソースのMicrosoft Defender統合 RBAC モデルを使用して、スコープ付きアクセスを構成できます。 これにより、特定のサブスクリプション、**リソース グループ**、または個々**の**リソースへのアクセスと可視性を制限**できます**。 スコープ付きロールを適用することで、チーム メンバーが自分の責任に関連する資産のみを表示および管理し、不必要な露出を減らし、運用上のセキュリティを向上させます。

詳細については、「 [クラウド スコープの管理」と「統合されたロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/cloud-scopes-unified-rbac?pivots=defender-portal)」を参照してください。

### Microsoft Defender for Endpoint デバイス グループの適用範囲に関する考慮事項

Microsoft Defender for Endpoint のデバイス グループは、統合 RBAC と併せて、デバイスごとの可視性と操作を引き続き制御します。 URBAC ロールを作成またはインポートすると、デバイス グループの割り当てによって、割り当てられたユーザーが表示および操作できるデバイスが決まります。 適切なスコープを確保するために、MICROSOFT DEFENDER ポータルで URBAC ロールの割り当てとは別にデバイス グループを構成します。

詳細については、「[Microsoft Defender for Endpointでのデバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

注:

複数ワークスペースの Microsoft Sentinel 環境では、URBAC データ ソースの選択が、Defender ポータルでの Sentinel ワークスペース データへのアクセスを制御します。 これらの選択によって、個々のワークスペースに対してAzure RBAC を使用して構成されたセキュリティ情報およびイベント管理 (SIEM) アクセスまたはアクセス許可は変更されません。 AZURE RBAC は、引き続き Defender ポータルの外部で直接ワークスペース アクセスを管理します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/create-dsi-in-defender"} -->
## Microsoft Defender ポータルからデータ セキュリティ調査 (プレビュー) で調査を作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/create-dsi-in-defender
- Service: defender-xdr
- Article date: 2026-06-15
- Summary: Microsoft Purview データ セキュリティ調査 (プレビュー) 統合を使用して、Microsoft Defender ポータルで調査を作成する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Purview データ セキュリティ調査 [(プレビュー)](https://learn.microsoft.com/ja-jp/purview/data-security-investigations) とMicrosoft Defender XDRの統合を使用して、Microsoft Defender ポータルからデータ セキュリティ インシデントの調査を開始できるようになりました。

セキュリティ オペレーション センター (SOC) チームは、Microsoft Purview データ セキュリティ調査 (プレビュー) とMicrosoft Defender XDRの統合を利用して、データ侵害やデータ 漏洩などの潜在的なデータ セキュリティ インシデントに対する調査と対応を強化できます。 データ セキュリティ調査 (プレビュー) では、生成 AI を使用して影響を受けるデータを分析し、リスクを特定するための接続を描画し、組織を保護するための実用的な分析情報を提供します。

SOC チームは、影響を受ける可能性のあるデータ セットがMicrosoft Defender ポータルにあるインシデント ページから、データ セキュリティ調査 (プレビュー) で調査を開始できます。

### 前提条件

Microsoft Defender ポータルでデータ セキュリティ調査 (プレビュー) で調査を作成するには、次のアクセス許可が必要です。

- セキュリティ管理者
- セキュリティ オペレーター

Microsoft Purview ポータルのデータ セキュリティ調査 (プレビュー) で調査を表示してアクセスするには、*データ セキュリティ調査管理者の*[データ セキュリティ調査のアクセス許可](https://learn.microsoft.com/ja-jp/purview/data-security-investigations-permissions)ロールが必要です。

### データ セキュリティ調査を作成する

Microsoft Defender XDRは、インシデントで影響を受ける可能性のある機密データを識別します。 Microsoft Defender ポータルのインシデント ページから、データ セキュリティ調査 (プレビュー) で調査の作成を開始できます。 調査では、調査のスコープとしてメールボックス、ファイル、およびメール メッセージがサポートされます。

Microsoft Defender ポータルでデータ セキュリティ調査 (プレビュー) で調査を作成するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、[ **調査 & 応答**&gt;**Incidents & アラート**&gt;**Incidents** を選択してインシデント キューを開きます。 キューからインシデントを選択してインシデント ページを開きます。
3. 選択したインシデントに影響を受ける可能性のあるデータが含まれている場合は、インシデント ページのメッセージ バナーにデータ セキュリティ調査を作成するオプションが表示されます。 [ **このインシデントの調査]** を選択します。 [Image: 調査メッセージの作成バナーが強調表示されているインシデント ページのスクリーンショット]
4. ポップアップ ウィンドウで、調査の名前と説明を指定します。 調査名は一意である必要があります。 [Image: [データ セキュリティ調査] ポップアップ ウィンドウのスクリーンショット]
5. 調査スコープで、メールボックスまたはファイルとメール メッセージを調査に添付します。
    注:

    調査ではメールボックスまたはファイルとメール メッセージを添付できますが、同時に両方を添付することはできません。 インシデントにメールボックスとファイルまたはメール メッセージの両方が含まれる場合は、個別の調査を作成する必要があります。 たとえば、すべてのメールボックスに対して 1 つの調査を作成し、すべてのファイルとメール メッセージに対して別の調査を作成します。 ファイルとメール メッセージは、1 つの調査に添付できます。
6. [ **調査の作成]** を選択して、データ セキュリティ調査の作成を完了します。

データ セキュリティ調査 (プレビュー) の調査が作成されると、インシデント ページのメッセージ バナーに Microsoft Purview ポータルへのリンクが表示されます。 例を次に示します。

[Image: 作成が成功した後に Microsoft Purview ポータルへのリンクが強調表示されているスクリーンショット]

次の方法で、インシデント ページからデータ セキュリティ調査 (プレビュー) で調査を作成することもできます。

- [ **インシデント** ] ページで、[ **その他のアクション** ] 省略記号を選択してオプションを表示し、[ **AI によるデータ セキュリティの調査**] を選択します。

    [Image: その他のアクションの省略記号から [データ セキュリティ調査の作成] オプションを強調表示しているスクリーンショット]
- インシデント グラフで電子メールのようなエンティティを選択する場合は、エンティティのコンテキスト メニューから [ **AI によるデータ セキュリティの調査** ] を選択します。

    [Image: インシデント グラフのエンティティからの [データ セキュリティ調査の作成] オプションを強調表示しているスクリーンショット]

作成されたデータ セキュリティ調査 (プレビュー) の各調査は、Microsoft Defender ポータル アクティビティ ログに記録されます。 アクティビティ ログ エントリには、Microsoft Purview ポータルで作成された調査への関連リンクも含まれています。

[Image: アクティビティ ログの Microsoft Purview ポータルへのリンクを強調表示しているスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/criteria"} -->
## Microsoft がマルウェアと望ましくない可能性のあるアプリケーションを識別する方法 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/criteria
- Service: defender-xdr
- Article date: 2026-01-29
- Summary: Microsoft がプライバシー違反やその他の否定的な動作についてソフトウェアをレビューして、ソフトウェアがマルウェアか望ましくない可能性のあるアプリケーションかを判断する方法について説明します。

Microsoft は、デバイスを安全かつ制御できるように取り組むことで、快適で生産性の高い Windows エクスペリエンスを提供することを目指しています。 Microsoft は、ソフトウェアとオンライン コンテンツを特定して分析することで、潜在的な脅威からユーザーを保護するのに役立ちます。 ソフトウェアをダウンロード、インストール、実行すると、ダウンロードしたプログラムの評判が確認され、既知の脅威から保護されます。 また、Microsoft に不明なソフトウェアについても警告されます。

[分析のために不明なソフトウェアまたは疑わしいソフトウェアを提出](https://www.microsoft.com/wdsi/filesubmission/)することで、Microsoft を支援できます。 申請は、不明または疑わしいソフトウェアがシステムによってスキャンされ、評判の確立を開始するのに役立ちます。 [分析のためにファイルを送信する方法の詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)。

次のセクションでは、Microsoft がアプリケーションに使用する分類とその分類につながる動作の種類の概要について説明します。

注:

新しい形式のマルウェアと望ましくない可能性のあるアプリケーションが迅速に開発され、配布されています。 次の一覧は包括的でない場合があり、Microsoft は事前の通知や発表なしにこれらの分類を調整、拡張、更新する権利を留保します。

### 不明 – 認識されないソフトウェア

アンチウイルスや保護技術に完璧なものはありません。 悪意のあるサイトやアプリケーションを特定してブロックしたり、新しくリリースされたプログラムや証明書を信頼したりするのに時間がかかります。 インターネット上の約20億のウェブサイトとソフトウェアが継続的に更新およびリリースされているため、すべてのサイトとプログラムに関する情報を持つことは不可能です。

不明または一般的にダウンロードされていない警告は、検出されない可能性のあるマルウェアの早期警告システムと考えてください。 一般に、新しいマルウェアがリリースされてから特定されるまでに遅延が発生します。 すべての珍しいプログラムが悪意のあるわけではありませんが、一般的なユーザーにとって不明なカテゴリのリスクが高くなります。 不明なソフトウェアの警告はブロックされません。 ユーザーは、必要に応じてアプリケーションを通常どおりにダウンロードして実行できます。

Microsoft が十分なデータを収集すると、そのセキュリティ ソリューションが決定を下すことができます。 脅威が見つからないか、アプリケーションまたはソフトウェアをマルウェアまたは望ましくない可能性のあるソフトウェアとして分類します。

### マルウェア

マルウェアは、ユーザー のセキュリティを侵害するアプリケーションまたはコードです。 マルウェアは、個人情報を盗んだり、身代金を支払うまでデバイスをロックしたり、デバイスを使用してスパムを送信したり、他のマルウェアをダウンロードしたりすることができます。 一般に、マルウェアはユーザーをだましたり、詐欺したり、詐取したりして、脆弱な状態にしたいと考えています。

Microsoft は、ほとんどのマルウェアを次のいずれかのカテゴリに分類します。

- **裏口：** 悪意のあるハッカーにデバイスへのリモート アクセスと制御を提供するマルウェアの一種。
- **コマンドとコントロール:** デバイスに感染し、ハッカーのコマンド アンド コントロール サーバーとの通信を確立して指示を受け取るマルウェアの種類。 通信が確立されると、ハッカーはデータを盗んだり、デバイスをシャットダウンして再起動したり、Web サービスを中断したりできるコマンドを送信できます。
- **ダウンローダー:** デバイスに他のマルウェアをダウンロードするマルウェアの種類。 ファイルをダウンロードするには、インターネットに接続する必要があります。
- **ドロッパー:** お使いのデバイスに他のマルウェアファイルをインストールする種類のマルウェアです。 ダウンローダーとは異なり、ドロップパーは、悪意のあるファイルを削除するためにインターネットに接続する必要はありません。 ドロップされたファイルは通常、ドロッパー自体に埋め込まれます。
- **エクスプロイト:** ソフトウェアの脆弱性を悪用してデバイスへのアクセスを取得し、マルウェアのインストールなどのそのほかの操作を実行するコード。
- **Hacktool:** デバイスへの未承認のアクセスを取得するために使用できるツールの種類。
- **マクロ ウイルス:**Microsoft Word や Excel ドキュメントなど、感染したドキュメントを通じて拡散するマルウェアの種類。 ウイルスは、感染したドキュメントを開いたときに実行されます。
- **難読化器:** コードと目的を隠し、セキュリティ ソフトウェアが検出または削除するのが難しくなるマルウェアの一種です。
- **パスワード 盗み取り:** ユーザー名やパスワードなど、個人情報を収集するマルウェアの種類。 多くの場合、キー ロガーと共に動作します。これは、押したキーやアクセスする Web サイトに関する情報を収集して送信します。
- **ランサムウェア:** ファイルを暗号化したり、デバイスの使用を妨げる可能性のあるその他の変更を行うマルウェアの種類。 そして、デバイスを再び使用する前に金銭を支払うか、その他のアクションを実行しなければならないことを示す身代金メモを表示します。 [ランサムウェアの詳細を参照してください](https://learn.microsoft.com/ja-jp/security/ransomware/human-operated-ransomware)。
- **不正なセキュリティ ソフトウェア:** セキュリティ ソフトウェアのふりをするが、保護を提供しないマルウェア。 この種類のマルウェアは、通常、デバイス上に存在しない脅威に関するアラートを表示します。 また、サービスの支払いをユーザーに納得させようとします。
- **トロイ：** 無害と見せようとするマルウェアの一種。 ウイルスやワームとは異なり、トロイの木馬は自力では拡散しません。 その代わり、ユーザーを騙してダウンロードやインストールをさせるために、正規のものに見せかけようとします。 インストールしてしまうと、トロイの木馬は、個人情報の盗み、他のマルウェアのダウンロード、攻撃者によるデバイスへのアクセス権の付与など、さまざまな悪意のある活動を実行します。
- **トロイの木馬クリッカー:** Web サイトまたはアプリケーションのボタンまたは同様のコントロールを自動的にクリックするトロイの木馬の種類。 攻撃者は、このトロイの木馬を使用してオンライン広告をクリックできます。 これらのクリックは、オンライン投票やその他の追跡システムを傾斜させ、デバイスにアプリケーションをインストールすることもできます。
- **ワーム：** 他のデバイスに拡散するマルウェアの種類。 ワームは、メール、インスタント メッセージング、ファイル共有プラットフォーム、ソーシャル ネットワーク、ネットワーク共有、リムーバブル ドライブを介して拡散される可能性があります。 高度なウォームは、ソフトウェアの脆弱性を利用して伝達します。

### 望ましくないソフトウェア

Microsoft では、Windows エクスペリエンスを制御する必要があると考えています。 Windows で実行されているソフトウェアは、情報に基づいた選択とアクセス可能なコントロールを通じて、デバイスを制御し続ける必要があります。 Microsoft は、制御を維持するソフトウェア動作を特定します。 Microsoft は、これらの動作を完全に示していないソフトウェアを "望ましくないソフトウェア" として分類します。

#### 選択の欠如

ソフトウェアの動作やアクティブかどうかなど、デバイスで何が起こっているかについて通知を受け取る必要があります。

選択の欠如を示すソフトウェアは、次の場合があります。

- ソフトウェアの動作とその目的と意図に関する目立つ通知を提供しない。
- ソフトウェアがアクティブなタイミングを明確に示すのに失敗します。 また、その存在を隠したり偽装したりしようとする場合もあります。
- アクセス許可、操作、または同意なしにソフトウェアをインストール、再インストール、または削除します。
- プライマリ ソフトウェアとの関係を明確に示すことなく、他のソフトウェアをインストールします。
- ブラウザーまたはオペレーティング システムからユーザーの同意ダイアログを回避します。
- Microsoft からのソフトウェアであると誤って主張します。

ソフトウェアは、デバイスに関する意思決定を誤解させたり、強制したりしてはなりません。 この動作により、選択肢が制限されます。 前の一覧に加えて、選択の欠如を示すソフトウェアは、次の場合があります。

- デバイスの正常性に関する誇張された要求を表示します。
- デバイス上のファイル、レジストリ エントリ、またはその他の項目に関する誤解を招くような、または不正確な要求を行います。
- デバイスの正常性に関する驚くべき方法でクレームを表示し、問題を解決するために支払いまたは特定のアクションを必要とします。

アクティビティまたはデータを格納または送信するソフトウェアは、次の必要があります。

- お客様に通知し、同意を得ます。 ソフトウェアには、データの格納または送信に関連するアクティビティを非表示にするように構成するオプションを含めてはいけません。

#### コントロールの欠如

デバイスでソフトウェアを制御できる必要があります。 ソフトウェアの承認を開始、停止、またはその他の方法で取り消すことができる必要があります。

制御不足を示すソフトウェアは、次の場合があります。

- ブラウザーの機能や設定の表示または変更を禁止または制限します。
- 承認なしでブラウザー ウィンドウを開きます。
- 通知や同意を得ることなく、Web トラフィックをリダイレクトします。
- お客様の同意なしに Web ページのコンテンツを変更または操作します。

閲覧エクスペリエンスを変更するソフトウェアでは、インストール、実行、無効化、または削除に、ブラウザーでサポートされている拡張モデルのみを使用する必要があります。 サポートされている拡張モデルを提供しないブラウザーは、非拡張と見なされ、変更しないでください。

#### インストールと削除

ソフトウェアに与えられた承認を開始、停止、またはその他の方法で取り消すことができる必要があります。 ソフトウェアはインストール前に同意を得る必要があり、インストール、アンインストール、または無効化するための明確で簡単な方法を提供する必要があります。

*インストールエクスペリエンスが低い*ソフトウェアは、Microsoft によって分類された他の "望ましくないソフトウェア" をバンドルまたはダウンロードする可能性があります。

*低い削除エクスペリエンス*を提供するソフトウェアは、次の場合があります。

- アンインストールしようとすると、混乱や誤解を招くプロンプトやポップアップが表示されます。
- **プログラムの追加や削除**などの標準のインストールまたはアンインストール機能を使用できません。

#### 広告と広告

ソフトウェア自体の外部で製品またはサービスを促進するソフトウェアは、コンピューティング エクスペリエンスに干渉する可能性があります。 広告を表示するソフトウェアをインストールする場合は、明確な選択と制御が必要です。

ソフトウェアが提示する広告は、次の条件を満たしていなければなりません:

- ユーザーが広告を閉じる明確な方法を含めます。 広告を閉じる行為は、別の広告を開かないようにしてください。
- 広告を表示したソフトウェアの名前を含めます。

これらの広告を表示するソフトウェアは、次の必要があります。

- 表示される広告と同じ名前を使用して、ソフトウェアの標準的なアンインストール方法を指定します。

表示される広告は、次の必要があります。

- Web サイトのコンテンツと区別できるようにします。
- 誤解を招いたり、人を欺いたり、混乱させたりしないこと。
- 悪意のあるコードが含まれていません。
- ファイルダウンロードを呼び出さない。

#### 消費者の意見

Microsoft は、 [分析用のソフトウェアを提出](https://www.microsoft.com/wdsi/filesubmission)できるアナリストとインテリジェンス システムの世界的なネットワークを維持しています。 お客様の参加は、Microsoft が新しいマルウェアを迅速に特定するのに役立ちます。 分析後、Microsoft は、記述された条件を満たすソフトウェアのセキュリティ インテリジェンスを作成します。 このセキュリティ インテリジェンスは、ソフトウェアをマルウェアとして識別し、Microsoft Defenderウイルス対策やその他の Microsoft マルウェア対策ソリューションを通じてすべてのユーザーが利用できます。

### 改ざんソフトウェア

改ざんソフトウェアには、デバイスの全体的なセキュリティを直接的または間接的に低下させる広範なツールと脅威が含まれています。 一般的な改ざんアクションの例を次に示します。

- **セキュリティ ソフトウェアの無効化またはアンインストール**: ウイルス対策、EDR、ネットワーク保護システムなどのセキュリティ ソフトウェアを無効またはアンインストールすることで、防御メカニズムを回避しようとするツールと脅威。 これらのアクションにより、システムはさらなる攻撃に対して脆弱になります。
- **オペレーティング システムの機能と設定の悪用: オペレーティング システム**内の機能と設定を悪用してセキュリティを侵害するツールと脅威。 たとえば、次のような情報が含まれます。

    - **ファイアウォールの悪用**: 攻撃者はファイアウォール コンポーネントを使用して、セキュリティ ソフトウェアを間接的に改ざんしたり、正当なネットワーク接続をブロックしたりします。これにより、不正アクセスやデータ流出が可能になります。
    - **DNS 操作**: DNS 設定を改ざんしてトラフィックをリダイレクトしたり、セキュリティ更新プログラムをブロックしたりします。これにより、システムは悪意のあるアクティビティにさらされます。
    - **セーフ モードの悪用**: 正当なセーフ モード設定を使用して、セキュリティ ソリューションがバイパスされる可能性がある状態にデバイスを配置し、不正なアクセスやマルウェアの実行を許可します。
- **システム コンポーネントの操作**: デバイスの全体的なセキュリティと安定性を損なうために、カーネル ドライバーやシステム サービスなどの重要なシステム コンポーネントを対象とするツールと脅威。
- **特権のエスカレーション**: システムのリソースを制御し、セキュリティ設定を操作する可能性のあるユーザー特権を昇格させる手法。
- **セキュリティ更新プログラムの妨害: セキュリティ更新プログラム**をブロックまたは操作しようとします。これにより、システムは既知の脆弱性に対して脆弱になります。
- **重要なサービスの中断**: 重要なシステム サービスまたはプロセスを中断するアクション。システムの不安定性を引き起こし、他の攻撃の扉を開く可能性があります。
- **承認されていないレジストリの変更**: デバイスのセキュリティ体制に影響を与える Windows レジストリまたはシステム設定の変更。
- **ブート プロセスの改ざん: 起動**プロセスを操作する作業により、起動時に悪意のあるコードが読み込まれる可能性があります。

### 望ましくない可能性のあるアプリケーション (PUA)

PUA 保護は、ユーザーの生産性を保護し、楽しい Windows エクスペリエンスを保証します。 この保護は、生産性が高く、パフォーマンスが高く、快適な Windows エクスペリエンスを提供するのに役立ちます。 Chromium ベースの Microsoft Edge および Microsoft Defender ウイルス対策で PUA 保護を有効にする方法については、「[望ましくない可能性のあるアプリケーションを検出してブロックする](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus)」を参照してください。

*PUA はマルウェアとは見なされません。*

Microsoft では、特定のカテゴリとカテゴリ定義を使用して、ソフトウェアを PUA として分類します。

- **広告ソフトウェア:** 広告やプロモーションを表示するソフトウェア、またはそれ以外のソフトウェアで他の製品やサービスの調査を完了するように求めるソフトウェア。 このカテゴリには、Web ページに広告を挿入するソフトウェアが含まれます。
- **トレント ソフトウェア（Enterprise のみ）:** ピアツーピアのファイル共有技術で使用されるトレントやその他のファイルを作成またはダウンロードするためのソフトウェア。
- **暗号化ソフトウェア (エンタープライズのみ):** デバイス リソースを使用して暗号通貨をマイニングするソフトウェア。
- **バンドル ソフトウェア:** 同じエンティティによって開発されていない、またはソフトウェアを実行するために必要ではない他のソフトウェアをインストールすることを提供するソフトウェア。 このカテゴリには、このドキュメントに記載されている条件に基づいて PUA として適格な他のソフトウェアをインストールすることを提供するソフトウェアも含まれています。
- **マーケティング ソフトウェア:** マーケティング調査のために、ユーザーの活動を監視し、それ以外のアプリケーションまたはサービスに送信するソフトウェア。
- **回避ソフトウェア:** セキュリティ製品の存在下で動作が異なるソフトウェアを含め、セキュリティ製品による検出を積極的に回避しようとするソフトウェア。
- **業界の評判が低い:** 信頼できるセキュリティ プロバイダーは、セキュリティ製品でこのソフトウェアを検出します。 セキュリティ業界は、顧客の保護とエクスペリエンスの向上に専念しています。 Microsoft とセキュリティ業界の他の組織は、分析するファイルに関する知識を継続的に交換して、ユーザーに可能な限り最高の保護を提供します。

### 脆弱なソフトウェア

脆弱なソフトウェアは、セキュリティ上の欠陥や弱点を持つアプリケーションまたはコードです。 攻撃者は、これらの脆弱性を悪用して、さまざまな悪意のある破壊的なアクションを実行できます。 これらの脆弱性は、意図しないコーディング エラーや設計上の欠陥に起因する可能性があります。 悪用された場合、不正アクセス、特権エスカレーション、改ざんなどの有害なアクティビティにつながる可能性があります。

#### 脆弱なドライバー

カーネル モードで実行されているコードに対して厳格な要件とレビューが課されているにもかかわらず、デバイス ドライバーはさまざまな種類の脆弱性やバグの影響を受けやすいままです。 これらの脆弱性やバグには、オペレーティングシステムのセキュリティ上の保証を損なう、設計上の意図的な不備も含まれています。 たとえば、メモリの破損や、任意の読み取りおよび書き込みのバグなどがあります。 攻撃者はこれらのバグを悪用して、より重大な悪意のある破壊的なアクション (通常はユーザー モードで制限されるアクション) を実行できます。 デバイスで重要なプロセスを終了することは、このような悪意のあるアクションの一例です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/custom-detection-manage"} -->
## Microsoft Defender XDRでカスタム検出ルールを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-manage
- Service: defender-xdr / adv-hunting
- Article date: 2026-11-15
- Summary: 高度なハンティング クエリから構築されたカスタム検出ルールを管理できます。これには、Microsoft Defender XDR でルールの閲覧、編集、実行、有効化、無効化を行うことが含まれます。

この記事では、Microsoft Defender XDRで高度なハンティングクエリから構築されたカスタム検出ルールの閲覧、編集、実行、有効化、無効化、削除方法を説明します。 また、各ルールごとにトリガーされたアラートや応答アクションを確認することもできます。

### カスタム検出ルールの管理アクション

既存のカスタム検出ルールの一覧を表示し、以前の実行をチェックし、トリガーされたアラートを確認できます。 ルールをオンデマンドで実行したり、変更したり、リストから直接新しいカスタム検出ルールを作成したりすることもできます。

ヒント

カスタム検出によって発生したアラートは、アラートとインシデント API を介して使用できます。 詳細については、「[サポートされているMicrosoft Defender API」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-supported)参照してください。

統合Microsoft Defender ポータルにMicrosoft Sentinel ワークスペースをオンボードしたユーザーの場合、カスタム検出ルールの一覧には[分析ルールが](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-defender-use-custom-rules#analytics-rules)含まれます。 特に指定がない限り、[ 既存のルール の 表示] セクションと [ルールの詳細の表示]、[ルールの変更]、[ルールの実行 ] セクションも分析ルールに適用されます。

### 既存のルールを表示する

既存のカスタム検出ルールおよび分析ルールを表示するには、「**調査と対応**」&gt;**検出**&gt;**カスタム検出ルール**に移動します。

[Image: Microsoft Defender ポータルのカスタム検出ルールページのスクリーンショット。]

[カスタム検出ルール] ページから新しい **カスタム検出ルール** を直接作成するには、[ **+ 検出ルールの作成**] を選択します。 **[+ 検出ルールの作成**] を選択すると、カスタム検出ルール ウィザードが開き、クエリ、アラートの詳細、応答アクションを定義できます。 詳細については、「 [カスタム検出ルールの作成](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)」を参照してください。

[ **フィルターの追加]** に移動し、フィルターする列を選択し、[ **追加**] を選択することで、任意の列をフィルター処理できます。 選択した各列について、**フィルター:** の横にある対応するピルを選択し、列を選択してから、**適用** を選択します。

特定のルールを検索するには、ページの右上にある検索ボックスに移動し、探しているルールの名前またはルール ID を入力します。

複数のワークスペースをMicrosoft Defenderにオンボードしたマルチワークスペース組織の場合は、[**ワークスペース ID**] または [**ワークスペース名**] 列を使用してワークスペースをフィルター処理できます。

ページには、次の実行情報を含むすべてのルールが一覧表示されます。

- **最後の実行** - クエリの一致を確認しアラートを生成するためにルールが最後に実行された時間
- **最終実行ステータス** - ルールが正常に実行されたかどうか(カスタム検出ルールのみ)
- **次回の実行** - 次の予定された実行
- **ステータス** - ルールがオンまたはオフになっているか

### ルールの詳細の表示、ルールの変更、およびルールの実行

カスタム検出ルールまたは分析ルールに関する包括的な情報を表示するには、[ **調査と対応**&gt;**検出**&gt;**カスタム検出ルール** ]に移動し、ルール名を選択します。 その後、情報、実行状態、スコープなど、ルールに関する一般的な情報を表示できます。 このページには、トリガーされたアラートとアクションの一覧も表示されます。

[Image: Microsoft Defender ポータルのカスタム検出ルール詳細ページのスクリーンショット。]

ルールの詳細ページから、ルールに対して次のアクションを実行することもできます。

- **検出ルールページを開く** - 検出ルールページを開き、トリガーされたアラートを表示し、アクションをレビューします(カスタム検出ルールのみ)
- **Run** - ルールを即座に実行します。これにより次の実行の間隔もリセットされます(カスタム検出ルールのみ)。
- **編集** - ルールウィザードを開き、ルール設定やクエリを変更できます
- **クエリの変更** - クエリを編集用に高度な検索モードで直接開きます
- **オンにする** / **オフにする** - ルールを有効にするか、実行を停止できます
- **削除** - ルールをオフにし、完全に削除します
- **相関に含める/除外する** - 分析ルールを相関に含めたり除外したりできます。 カスタム検出の場合、このルールごとの設定はパブリックプレビュー中です。 カスタム検出はデフォルトで相関に含まれています。 詳細は[Microsoft Defender XDRの検出ルール相関設定の管理](https://learn.microsoft.com/ja-jp/defender-xdr/exclude-analytics-rules-correlation)をご覧ください。

#### アラートグループの編集(プレビュー)

Note

カスタム検出ルールのアラートグループ化はプレビュー中です。

カスタム検出ルールのアラートグループを変更するには、ルール詳細ページで **「編集** 」を選択し、[ **インシデント設定** ]に移動し、[ **アラートグループ化**]を展開します。 設定オプションや制限については、「 [アラートグループ化](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#alert-grouping-preview)」を参照してください。

#### トリガーされたアラートを表示して管理する

ルール詳細画面(**調査と対応**&gt;**検出**&gt;**カスタム検出ルール**&gt;**[ルール名]**)で、[ **トリガーされたアラート**]に移動し、ルールとのマッチによって生成されるアラートが表示されます。 アラートを選択して、アラートに関する詳細情報を表示し、次のアクションを実行します。

- 状態と分類 (true または false アラート) を設定してアラートを管理する
- アラートをインシデントにリンクする
- 高度な捜索でアラートをトリガーしたクエリを実行する

#### アクションを確認する

ルール詳細画面(**Investigation & response**&gt;**Detection**&gt;**Custom detection rules**&gt;**[Rule name]**)で、[ **トリガーされたアクション**]に移動し、ルールとのマッチに基づいて実行されたアクションが表示されます。

ヒント

情報をすばやく表示し、テーブル内の項目に対してアクションを実行するには、テーブルの左側にある選択列 [✓] を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/custom-detection-rules"} -->
## Microsoft Defender XDRでカスタム検出ルールを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules
- Service: defender-xdr / adv-hunting
- Article date: 2026-11-15
- Summary: 高度なハンティング クエリに基づいてカスタム検出ルールを作成し、イベントを事前に監視し、自動応答アクションを実行する方法について説明します。

カスタム検出ルールは、侵害の疑いのあるアクティビティや正しく構成されていないエンドポイントなど、さまざまなイベントやシステム状態を事前に監視するために設計および調整する [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) クエリです。 一定の間隔で実行し、アラートを生成しながら一致するたびに応答アクションを実行するように設定できます。

この記事では、クエリの準備、アラートの詳細設定、自動応答アクションの指定、ルールの範囲の定義など、カスタム検出ルールの作成と設定を解説します。

### カスタム検出を管理するのに必要なアクセス許可

カスタム検出を管理するには、これらの検出対象のデータに対するアクセス許可を持つロールが必要です。 たとえば、複数のデータ ソース (Microsoft DefenderとMicrosoft Sentinel、または複数のDefender ワークロード) でカスタム検出を管理するには、適用可能なすべてのDefenderロールと Sentinel ロールが必要です。 詳細については、Microsoft Defender XDRおよびMicrosoft Sentinelをご覧ください。

#### Microsoft Defender XDRの必要権限

Microsoft Defender データのカスタム検出を管理するには、次のいずれかのロールを割り当てる必要があります。

- **セキュリティ設定(管理)** - この [Microsoft Defender 権限](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を持つユーザーは、Microsoft Defender ポータル内のセキュリティ設定を管理できます。
- **セキュリティ管理者** - この [Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-administrator)を持つユーザーは、Microsoft Defender ポータルおよびその他のポータルやサービスにおけるセキュリティ設定を管理できます。
- **セキュリティオペレーター** - この [Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-operator)を持つユーザーは、アラートを管理し、Microsoft Defender ポータル内のすべての情報を含むセキュリティ関連機能へのグローバルな読み取り専用アクセス権を持つことができます。 このロールは、Microsoft Defender for Endpointでロールベースのアクセス制御 (RBAC) がオフになっている場合にのみ、カスタム検出を管理するのに十分です。 RBAC が構成されている場合は、Defender for Endpoint の **[セキュリティ設定の管理]** アクセス許可も必要です。

特定のDefender ソリューションのデータに適用されるカスタム検出は、適切なアクセス許可を持っている場合に管理できます。 たとえば、Office 365のMicrosoft Defenderに対する管理アクセス許可しかない場合は、`Email*` テーブルを使用してカスタム検出を作成できますが、テーブル`Identity*`作成することはできません。

同様に、`IdentityLogonEvents` テーブルには Microsoft Defender for Cloud Apps と Defender for Identity の両方からの認証アクティビティ情報が保持されるため、そのテーブルに対するカスタム検出を管理するには、両方のサービスの管理アクセス許可が必要です。

注:

カスタム検出を管理するには、RBAC が有効になっている場合、セキュリティオペレーターはMicrosoft Defender for Endpointの [セキュリティ設定の管理] アクセス許可を持っている必要があります。

#### Microsoft Sentinel における必要権限

Microsoft Sentinel データのカスタム検出を管理するには、**Microsoft Sentinel共同作成者**ロール以上を割り当てる必要があります。 この[Azureロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/security#microsoft-sentinel-contributor)を持つユーザーは、アラートや検出など、SIEM ワークスペース データMicrosoft Sentinel管理できます。 このロールは、特定のプライマリ ワークスペース、Azure リソース グループ、またはサブスクリプション全体に割り当てることができます。

#### 必要なアクセス許可を管理する

必要なアクセス許可を管理するには、グローバル管理者は次のことができます。

- [Microsoft 365 管理センター](https://admin.microsoft.com/)の**ロール**&gt;**セキュリティ管理者**で、セキュリティ管理者ロールまたはセキュリティ オペレーターロールを割り当てます。
- [Microsoft Defender XDR](https://security.microsoft.com/) の **設定**&gt;**アクセス許可**&gt;**ロール** で、Microsoft Defender for Endpoint の RBAC 設定を確認します。 対応するロールを選択して、 **セキュリティ設定の管理** アクセス許可を割り当てます。

重要

アクセス許可が最も少ないロールを使用して、organizationのセキュリティを強化します。 グローバル管理者は、高い特権を持つロールです。 既存のロールを使用できない場合は、その使用を緊急シナリオに制限します。

注:

ユーザーは、ユーザーが作成または編集しているカスタム検出ルールの デバイス スコープ 内のデバイスに対する適切なアクセス許可も必要です。 ユーザーがすべてのデバイスに対するアクセス許可を持っていない場合、すべてのデバイスで実行するようにスコープが設定されたカスタム検出ルールを編集することはできません。

### カスタム検出ルールを作成する

次のいずれかのエントリ ポイントからカスタム検出ルールを作成できます。

- **詳細検索から** — 詳細 **検索**に移動し、クエリを準備して実行し、「 **検出ルールの作成」**を選択します。 この方法では、ルールを作成する前にクエリ結果を検証できます。
- **カスタム検出リストから** — **カスタム検出ルール** に移動し、[ **+ 検出ルールの作成]**を選択します。 この方法では、ルール ウィザードが直接開き、クエリを記述または貼り付け、すべてのルール設定を 1 か所で構成できます。

どのエントリポイントを使用するにしても、 クエリを準備し、ウィザードの手順を次の順で構成します。

1. **一般**
2. **アラート設定**
3. **インシデント設定** (プレビュー)
4. **自動化されたアクション**
5. **適用範囲**
6. **確認と作成**

#### 1. クエリを準備する

Microsoft Defender ポータルで、[**高度な検索]** に移動し、既存のクエリを選択するか、新しいクエリを作成します。 新しいクエリを使用する場合は、クエリを実行してエラーを特定し、考えられる結果を理解します。 **[+ 検出ルールの作成**] を選択してカスタム検出リストから開始した場合は、ルール ウィザードでクエリを直接記述または貼り付けることができます。

重要

サービスから返されるアラートの数が多くなりすぎないように、各ルールは実行されるたびに 150 個のアラートのみを生成できます。 ルールを作成する前に、クエリを調整して、通常の毎日のアクティビティに対してアラートが生成されないようにします。

##### クエリ結果に必要な列

Defender データを使用してカスタム検出ルールを作成するには、クエリから次の列が返されることをお勧めします。

1. `Timestamp` または `TimeGenerated` - この列は生成されるアラートのタイムスタンプを設定します。 これらの列が KQL から投影されていない場合、生成されたアラートの最初と最後のイベント時刻は、検出のルックバック ウィンドウに従って設定されます。
2. **Microsoft Defender for Endpointテーブルの場合**、以下の`DeviceId`列と`ReportId`列を含めてください:
    - アラートには正しいデバイスグループスコープがタグ付けされます。
    - プロセス ツリー ビューが正常にビルドされました。
3. **他のすべてのDefenderテーブルについては**、同じイベントから`Timestamp`と`ReportId`を抽出し、Defenderがアラートをトリガーした元のイベントを特定できるようにしてください。
    - アラートには、適切なエンティティ スコープがタグ付けされます (Defender XDR スコープを使用する組織にのみ関連します)
    - アラート タイムライン ビューは、関連するデータで完全に強化されています。
4. ウィザードで影響を受ける資産を自動的にマップするには、影響を受ける資産の厳密な識別子を含む次の列のいずれかを投影します。
    - デバイス:
        - `DeviceId`
        - `DeviceName`
        - `RemoteDeviceName`
    - メールボックス：
        - `RecipientEmailAddress`
        - `SenderFromAddress` (封筒の差出人または Return-Path 住所)
        - `SenderMailFromAddress` (メールクライアントで表示される送信者アドレス)
        - `SenderObjectId`
        - `RecipientObjectId`
    - ユーザー:
        - `AccountObjectId`
        - `AccountSid`
        - `AccountUpn`
        - `InitiatingProcessAccountSid`
        - `InitiatingProcessAccountUpn`

`project`演算子や`summarize`演算子を使用して結果をカスタマイズまたは集計しない単純なクエリは、通常、これらの推奨列を返します。

より複雑なクエリがこれらの列を返すようにするには、さまざまな方法があります。 たとえば、`AccountObjectId`などの列の下でエンティティを集計してカウントする場合でも、一意の`Timestamp`を含む最新のイベントから取得することで、`ReportId`と`AccountObjectId`を返すことができます。

重要

`Timestamp`列または`TimeGenerated`列を使用してカスタム検出をフィルター処理しないようにします。 このサービスは、検出ルックバックに基づいてカスタム検出用のデータを事前フィルター処理します。 特定のルックバック ウィンドウのサンセットが評価されるように追加のフィルタリングを行う場合にのみ、結果を `Timestamp` 列または `TimeGenerated` 列でフィルタリングします。

以下のサンプルクエリは、より複雑なクエリで推奨される列を返す方法を示しています。 アンチウイルス検出を持つユニークデバイス数(`DeviceId`)をカウントし、検出が5回以上あるデバイスのみを検出します。 最新の`Timestamp`と対応する`ReportId`を返すには、`summarize` 関数で `arg_max` 演算子を使用します。 このクエリは単一のテーブルを参照し、サポートされた演算子のみを使用するため、 連続周波数(NRT)とも互換性があります。

```kusto
DeviceEvents
| where ingestion_time() > ago(1d)
| where ActionType == "AntivirusDetection"
| summarize (Timestamp, ReportId)=arg_max(Timestamp, ReportId), count() by DeviceId
| where count_ > 5
```

ヒント

クエリのパフォーマンスを向上させるには、ルールの目的の実行頻度に一致する時間フィルターを設定します。 最も頻度の低い実行は *24 時間ごとに*実行されるため、過去 1 日のフィルター処理はすべての新しいデータを対象としています。

##### Microsoft Sentinel のスコープ指定用カスタム列

[Microsoft Sentinel のスコープ設定](https://learn.microsoft.com/ja-jp/azure/sentinel/scoping)を構成した場合、`SentinelScope_CF` カスタム フィールドをクエリや検出ルールで使用して、分析でスコープを参照できます。

カスタム検出と分析ルールを作成する場合は、トリガーされたアラートをスコープ付きアナリストに表示するために、クエリに `SentinelScope_CF` 列を投影する必要があります。 この列を投影しない場合、アラートのスコープは解除され、スコープ付きユーザーには非表示になります。

#### 2. 新しいルールを作成し、アラートの詳細を指定する

クエリエディターで「 **検出ルールの作成」**を選択します。 ウィザードで、**全般**と**アラート設定**を構成し、以下のルールとアラートの詳細を指定してください:

- **検出名** - 検出ルールの名前;一意にします。
- **頻度** - クエリを実行しアクションを実行する間隔。 詳細については、「ルールの 頻度」を参照してください。
- **ルックバック** - カスタム検出が Microsoft Sentinel のデータのみを対象とする場合に、クエリでカバーされる期間。 詳細については、「 ルックバック」を参照してください。
- **アラートタイトル** - ルールによってトリガーされるアラートとともに表示されるタイトル;独自にし、プレーンテキストを使用してください。 文字列はセキュリティ上の目的でサニタイズされるため、HTML、Markdown、およびその他のコードは機能しません。 タイトルに含まれる URL は、正しく表示するために [パーセント エンコード形式](https://en.m.wikipedia.org/wiki/Percent-encoding) に従う必要があります。
- **重大度** - ルールで特定されたコンポーネントまたは活動の潜在的なリスク。
- **カテゴリ** - ルールによって特定された脅威コンポーネントまたはアクティビティ。
- **戦術** - [MITRE ATT&CK framework](https://attack.mitre.org/)に記載されている、ルールによって特定されたMITRE ATT&CK戦術。
- **テクニック** - MITRE ATT&CK フレームワークに記載されている、ルールで特定された 1 つ以上の攻撃手法。
- **サブテクニクス** - MITRE AT&CKフレームワークに記載されている、ルールで特定された1つ以上の攻撃サブテクニック。
- **脅威分析レポート** - 生成されたアラートを既存の脅威分析レポートにリンクし、脅威分析の [関連インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics#set-up-custom-detections-and-link-them-to-threat-analytics-reports) タブに表示されるようにします。
- **説明** - ルールで識別されたコンポーネントまたはアクティビティに関する詳細情報。 文字列はセキュリティ上の目的でサニタイズされるため、HTML、Markdown、およびその他のコードは機能しません。 説明に含まれる URL は、正しく表示するためにパーセントエンコード形式に従う必要があります。
- **推奨アクション** - アラートに対して対応者が取る可能性のある追加アクション。

##### ルールの頻度

新しいルールを保存すると、過去 30 日間のデータの一致が実行されてチェックされます。 その後、ルールは一定の間隔で再び実行され、選択した頻度に基づいて ルックバック期間 が適用されます。

- **24時間ごとに**
- **12時間ごとに**
- **3時間ごとに**
- **1時間ごと**
- **連続（NRT）** - イベントが収集および処理されるのに合わせて、イベントからのデータをほぼリアルタイム（NRT）で継続的に確認します。 詳細については、「 [継続的 (NRT) 頻度」](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#continuous-nrt-frequency)を参照してください。
- **カスタム** - 選択した頻度に従って実行されます。 このオプションは、ルールがMicrosoft Sentinelに取り込まれたデータのみに基づいている場合に使用できます。 詳細については、「Microsoft Sentinel データのカスタム頻度」を参照してください。

ヒント

クエリ内の時間フィルターをルックバック期間と一致させます。 ルックバック期間外の結果は無視されます。

ルールを編集すると、設定した頻度に従ってスケジュールされた次の実行時に変更が適用されます。 ルールの頻度は、インジェスト時間ではなく、イベント タイムスタンプに基づいています。 特定の実行で小さな遅延が発生する可能性があるため、構成された頻度は 100% 正確ではありません。

###### 連続(NRT)周波数

カスタム検出を継続的 (NRT) 頻度で実行するように設定すると、脅威をより迅速に識別するorganizationの能力が向上します。 継続的 (NRT) の頻度を使用すると、リソースの使用状況に与える影響は最小限に抑えられます。 組織内の適格なカスタム検出ルールに使用することを検討してください。

[カスタム検出ルール] ページで、[ **今すぐ移行**] を選択することで、継続的 (NRT) 頻度に合ったカスタム検出ルールを移行できます。

[Image: 詳細検索の「今すぐ移行」ボタンのスクリーンショット。]

[ **今すぐ移行**] を選択すると、KQL クエリに従って互換性のあるすべてのルールの一覧が表示されます。 すべてのルールまたは選択したルールのみを移行できます。

[Image: アドバンスドハンティングにおける連続頻度互換クエリのスクリーンショット。]

**[保存**] を選択すると、選択したルールの頻度が継続的 (NRT) 頻度に更新されます。

###### 継続的に実行できるクエリ

クエリは、次の場合に限り継続的に実行できます。

- クエリは 1 つのテーブルのみを参照します。
- クエリでは、 **[サポートされている KQL 機能](https://learn.microsoft.com/ja-jp/azure/azure-monitor/essentials/data-collection-transformations-structure#supported-kql-features)**の一覧から演算子を使用します。 `matches regex`演算子の場合は、正規表現を文字列リテラルとしてエンコードし、文字列引用符で囲む規則に従う必要があります。 たとえば、正規表現 `\A` は KQL で `"\\A"`として表されます。 余分な円記号は、もう一方の円記号が正規表現 `\A`の一部であることを示します。
- クエリでは、結合、共用体、または `externaldata` 演算子は使用されません。
- クエリにはコメント行や情報は含まれません。

###### 継続的 (NRT) 頻度をサポートするテーブル

ほぼリアルタイム検出では、次の表がサポートされています。

| Microsoft Defender XDR | Microsoft Sentinel |
| --- | --- |
| - `AlertEvidence`<br>- `CloudAppEvents`<br>- `DeviceEvents`<br>- `DeviceFileCertificateInfo`<br>- `DeviceFileEvents`<br>- `DeviceImageLoadEvents`<br>- `DeviceLogonEvents`<br>- `DeviceNetworkEvents`<br>- `DeviceNetworkInfo`<br>- `DeviceInfo`<br>- `DeviceProcessEvents`<br>- `DeviceRegistryEvents`<br>- `EmailAttachmentInfo`<br>- `EmailEvents` ( `LatestDeliveryLocation` 列および `LatestDeliveryAction` 列を除く)<br>- `EmailPostDeliveryEvents`<br>- `EmailUrlInfo`<br>- `IdentityDirectoryEvents`<br>- `IdentityLogonEvents`<br>- `IdentityQueryEvents`<br>- `UrlClickEvents` | - `ABAPAuditLog_C`<br>- `ABAPChangeDocsLog_CL`<br>- `AuditLogs`<br>- `AWSCloudTrail`<br>- `AWSGuardDuty`<br>- `AzureActivity`<br>- `CommonSecurityLog`<br>- `GCPAuditLogs`<br>- `MicrosoftGraphActivityLogs`<br>- `OfficeActivity`<br>- `Okta_CL`<br>- `OktaV2_CL`<br>- `ProofpointPOD`<br>- `ProofPointTAPClicksPermitted_CL`<br>- `ProofPointTAPMessagesDelivered_CL`<br>- `SecurityAlert`<br>- `SecurityEvent`<br>- `SigninLogs` |

注:

一般公開されている列のみが **継続的 (NRT) 頻度を** サポートします。

###### Microsoft Sentinel データのカスタム頻度

Microsoft Defender を導入する Microsoft Sentinel のお客様は、ルールが Microsoft Sentinel で取り込まれるデータのみに基づいている場合、頻度として **カスタム** を選択できます。

この頻度オプションを選択すると、**入力のたびにクエリを実行**コンポーネントが表示されます。 ルールの目的の頻度を入力し、ドロップダウンを使用して単位 (分、時間、または日) を選択します。 サポートされる範囲は、5 分から 14 日までの任意の値です。

[Image: カスタム検出設定ガイドのカスタム頻度オプションを示すスクリーンショット。]

重要

カスタム頻度を選択すると、Defender はMicrosoft Sentinelからデータをフェッチします。 この条件は、次のことを意味します。

1. Microsoft Sentinelで使用できるデータが必要です。
2. Microsoft Sentinelではスコープがサポートされていないため、Defenderデータはスコープをサポートしていません。

##### ルックバック

カスタム検出のルックバック期間は、ターゲット データとクエリの頻度に応じて、5 分から 30 日の範囲で行うことができます。

カスタム検出にDefender XDRデータが含まれている場合、選択したルールの頻度に応じて、一定のルックバック期間が適用されます。

- **検出が 24 時間ごとに**実行されるように設定されている場合、ルックバック期間は **30 日です**。
- **検出が 12 時間ごとに**実行されるように設定されている場合、ルックバック期間は **48 時間です**。
- 検出が **3 時間ごとに**実行されるように設定されている場合、ルックバック期間は **12 時間です**。
- 検出が **時間単位で**実行されるように設定されている場合、ルックバック期間は **4 時間です**。

カスタム検出が Microsoft Sentinel のデータのみを対象としている場合は、設定したルールの頻度に応じてルックバック期間をカスタマイズできます。

- 検出が **1 時間より高い頻度 (より頻繁)** に実行されるように設定されている場合、ルックバック期間は **48 時間未満**に制限されます。
- 検出が **1 日を超える**頻度で実行されるように設定されている場合、ルックバックは **最大 14 日に**設定できます。
- 検出が **1 日以下**の頻度で実行されるように設定されている場合、ルックバックは **最大 30 日に**設定できます。

重要

カスタム検出は、インジェストの遅延を考慮して `ingestion_time()` を評価します。 カスタム検出ではイベント タイムスタンプではなく `ingestion_time()` が評価されるため、構成されたルックバック期間より古い値 `Timestamp` または `TimeGenerated` 値を持つイベントは、引き続きルールの評価に含まれる可能性があります。

ルックバック期間が頻度より長い場合、重複するイベントが発生する可能性があります。 ただし、カスタム検出は、アラート のノイズと疲労を減らすために、それらをグループ化して 自動的に 重複除去します。

#### 3. アラート エンリッチメントの詳細を定義する

**アラート設定**では、詳細を提供・定義することでアラートを充実させることができます。 アラートをエンリッチすると、次のことができます。

- 動的アラートのタイトルと説明を作成する
- カスタム詳細を追加して、アラートのサイド パネルに表示する
- エンティティのリンク

##### 動的アラートのタイトルと説明を作成する

クエリの結果を使用して、アラートのタイトルと説明を動的に作成し、正確で示すことができます。 この機能は、アラートとインシデントをトリアージするとき、およびアラートの本質をすばやく理解しようとするときに、SOC アナリストの効率を高めることができます。

アラートのタイトルまたは説明を動的に構成するには、クエリ結果で使用できる列のフリー テキスト名を使用し、二重中かっこで囲んで、アラートのタイトルまたは説明を [ **アラートの詳細** ] セクションに統合します。

例: `User {{AccountName}} unexpectedly signed in from {{Location}}`

注:

各フィールドで最大 3 つの列を参照できます。

[Image: カスタム検出ウィザードの動的アラートタイトルおよび説明フィールドを表示するスクリーンショット。]

参照する正確な列名を決定するには、[ **クエリと結果の探索**] を選択します。 この選択により、ルール作成ウィザードの上部に [高度なハンティング コンテキスト] ウィンドウが開き、クエリ ロジックとその結果を確認できます。

##### カスタムの詳細を追加する

アラート側パネルに重要な詳細を表示することで、SOC アナリストの生産性をさらに向上させることができます。 これらのイベントから作成されたアラートでイベントのデータを表示できます。 この機能により、SOC アナリストはインシデントのイベント コンテンツを即座に可視化し、より迅速に結論をトリアージ、調査、描画できます。

[ **カスタムの詳細** ] セクションで、表示する詳細に対応するキーと値のペアを追加します。

- [ **キー** ] フィールドに、アラートのフィールド名として表示される選択した名前を入力します。
- [ **パラメーター** ] フィールドで、ドロップダウン リストからアラートに表示するイベント パラメーターを選択します。 この一覧には、KQL クエリによって出力される列名に対応する値が設定されます。

[Image: カスタム検出ウィザードのカスタム詳細オプションを示すスクリーンショット。]

次のスクリーンショットは、アラート側パネルのカスタム詳細画面を示しています。

[Image: Defenderポータルのアラートサイドパネルに表示されるカスタム詳細を表示するスクリーンショット。]

重要

カスタムの詳細には、次の制限があります。

1. 各ルールは、カスタム詳細のキーと値のペアを最大 20 個まで制限します。
2. すべてのカスタムの詳細とその値を 1 つのアラートに組み合わせたサイズ制限は 4 KB です。 カスタム詳細配列がこの制限を超えた場合、カスタム詳細配列全体がアラートから削除されます。

##### エンティティをリンクする

注:

エンティティごとに最大4つの識別子を割り当てること、同じエンティティタイプを複数回追加すること、および新たにサポートされた識別子は、プレビュー中です。

主に影響を受けたエンティティが含まれていると想定される、クエリ結果内の列を特定してください。 たとえば、クエリは送信者 (`SenderFromAddress` または `SenderMailFromAddress`) アドレスと受信者 (`RecipientEmailAddress`) アドレスを返す場合があります。 これらの列の中で影響を受ける主なエンティティがある列を特定すると、サービスで関連するアラートの集計、インシデントの関連付け、応答アクションのターゲットができるようになります。

同じエンティティタイプを複数追加でき、各エンティティに最大4つの識別子ペアと列ペアをマッピングできます。 例えば、ある **デバイス** エンティティを `DeviceName` に、別の **デバイス** エンティティを `RemoteDeviceName`にマッピングしたり、複数の **IP** エンティティを `IPAddress`、 `LocalIP`、 `RemoteIP`にマッピングしたりできます。 クエリによって返されない列は選択できません。

###### 拡張されたエンティティ マッピング

注:

エンティティごとに最大4つの識別子を割り当て、同じエンティティタイプを複数回追加でき、新たにサポートされている識別子はプレビュー中です。

さまざまな種類のエンティティをアラートにリンクできます。 より多くのエンティティをリンクすると、関連付けエンジンによってアラートが同じインシデントにグループ化され、インシデントが相互に関連付けられます。 Microsoft Sentinel顧客の場合、これは、Microsoft Sentinelに取り込まれるサード パーティのデータ ソースから任意のエンティティをマップできることを意味します。

Microsoft Defender XDRデータの場合、エンティティが自動的に選択されます。 データがMicrosoft Sentinelの場合は、エンティティを手動で選択する必要があります。

注:

特定されたエンティティは、アラートをインシデントにどのようにグループ化するかを決定します。 インシデント相関の質が高いことを確認するために、エンティティを慎重に確認してください。 詳細については、[Microsoft Defender ポータルでのアラートの関連付けとインシデントのマージに関する](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation)ページを参照してください。

**アラート設定**ステップでは、**エンティティマッピング**セクションが**アラート詳細**と**カスタム詳細**の後に続きます。 これには 2 つの部分があります：

- **影響を受けるアセット** - 「 **アセットを追加**」を選択して、選択したイベントに表示される影響を受けるアセットを追加します。 次の種類の資産を追加できます。
    - User
    - デバイス
    - メールボックス
    - クラウド アプリケーション
    - Azure リソース
    - Amazon Web Services リソース
    - Google Cloud Platform リソース
- **関連証拠** - 選択したイベントに含まれる非資産を追加するには、[ **エンティティの追加**]を選択します。 サポートされているエンティティ型は次のとおりです。
    - プロセス
    - ファイル
    - レジストリ値
    - IP
    - OAuth アプリケーション
    - DNS
    - セキュリティ グループ
    - URL
    - メール クラスター
    - メール メッセージ

注:

現在、資産のみを影響を受けたエンティティとしてマップできます。

[Image: 影響を受けたアセットのスクリーンショットで、1つのデバイスエンティティが3つの識別子とクエリ結果列にマッピングされています。]

[Image: プロセスエンティティマッピングと「追加識別子」および「エンティティの追加」コントロールを含む関連証拠のスクリーンショット。]

各エンティティについて、 **影響対象資産** または **関連証拠**のいずれかの項目で以下の手順を使用してください:

1. **エンティティ**の下でエンティティタイプを選択します。
2. **識別子**と、それを含むクエリ結果の**列**を選択します。 両方のフィールドが必須です。
3. 同じエンティティにさらに多くの識別子を割り当てるには、[ **識別子の追加**]を選択します。 各エンティティは、最大 4 つの識別子と列の組み合わせをサポートします。
4. 識別子行またはエンティティ全体を削除するには、その横にある削除(ゴミ箱)アイコンを選択します。

例えば、**レジストリの値**エンティティを、**キー**で`RegistryKey`に、**ValueName**で`RegistryValueName`にマッピングします。

各エンティティ タイプには、**識別子** ドロップダウンにサポートされている識別子の一覧があります。 識別子をよりよく理解するには、その識別子にカーソルを合わせたときに説明を読みましょう。

###### 新たにサポートされた識別子(プレビュー)

既存のエンティティタイプに対してプレビューで利用可能な識別子は以下の通りです:

| Entity | 新たにサポートされている識別子 |
| --- | --- |
| User | `ObjectGuid`、`AadTenantId`、`PUID`、`IsDomainJoined`、`DisplayName` |
| デバイス | `AzureID`、`OMSAgentID`、`OSFamily`、`OSVersion`、`IsDomainJoined` |
| クラウド アプリケーション | `InstanceName`、`SaasId` |
| ファイル | `Directory` |
| プロセス | `ElevationToken`、`CreationTimeUtc` |
| レジストリ値 | `Value`、`ValueType` |
| メールボックス | `DisplayName`、`Upn`、`ExternalDirectoryObjectId`、`RiskLevel` |
| メールクラスター | `NetworkMessageIds`、`CountByDeliveryStatus`、`CountByThreatType`、`CountByProtectionStatus`、`MailCount`、`QueryTime`、`IsVolumeAnomaly`、`ClusterSourceIdentifier`、`ClusterSourceType`、`ClusterQueryStartTime`、`ClusterQueryEndTime`、`ClusterGroup` |
| メールメッセージ | `P1Sender`、 `P1SenderDisplayName`、 `P1SenderDomain`、 `P2SenderDisplayName`、 `P2SenderDomain`、 `InternetMessageId`、 `Threats`、 `ReceivedDate`、 `BodyFingerprintBin1`、 `BodyFingerprintBin2`、 `BodyFingerprintBin3`、 `BodyFingerprintBin4`、 `BodyFingerprintBin5`、 `AntispamDirection`、 `DeliveryAction`、 `DeliveryLocation`、 `Language`、 `ThreatDetectionMethods` |

IP、URL、Azure リソース、およびセキュリティ グループのサポート識別子は変更されず、これらのエンティティタイプはすでにカスタム検出ルールおよび Microsoft Sentinel 分析ルールで同じ識別子をサポートしています。

識別子を選択したら、選択した識別子を含むクエリ結果から列を選択します。 [ **クエリと結果の探索]** を選択して、高度なハンティング コンテキスト パネルを開きます。 このオプションを使用すると、クエリと結果を調べて、選択した識別子に適した列を選択できます。

#### 4. インシデント設定(プレビュー)

注:

カスタム検出ルールのアラートグループ化はプレビュー中です。

**インシデント設定**では、**アラートグループ化**を使用して、同じカスタム検出ルールの関連アラートを1つのインシデントにまとめ、1つのインシデントごとに作成するのではなく、1つのインシデントにまとめます。 Microsoft Sentinel の分析ルールにおけるアラートのグループ化と同様に、これによりアナリストは、繰り返し発生するアクティビティや関連するアクティビティを 1 か所で調査できるようになります。

##### アラートのグループ化 (プレビュー)

カスタム検出ルールウィザードでアラートグループ化を設定します:

1. **インシデント設定**で、**アラートのグループ化**を展開します。
2. **このカスタム検出ルールによってトリガーされる関連アラートをインシデントにグループ化する** をオンにします。 既定値は **[無効] です**。 残りのアラートグループ設定は、オンにするまで利用できません。
3. **「選択した期間内に作成されたアラートにグループを制限する」**で、数値を入力し、単位を選択します。 この設定は必須で、デフォルトは **5時間**です。 この期間内に作成されたアラートのみがまとめられます。
4. **このカスタム検出ルールによってトリガーされたアラートを単一のインシデントにグループ化する条件**の下で、1 つのオプションを選択します:
    - **すべてのエンティティが一致した場合、アラートを1つのインシデントにまとめます(推奨)。** 既定では、このオプションが選択されます。
    - **このルールでトリガーされるすべてのアラートを単一のインシデントにまとめます。**
    - **選択したエンティティの種類と詳細が一致する場合、アラートを単一のインシデントにまとめます。** このオプションを選択すると利用可能になる「 **エンティティの選択** 」および「 **詳細の選択** 」ドロップダウンで、一致するエンティティと詳細を選択します。

[Image: アラートグループ化が有効で、5時間の時間枠があり、すべてのエンティティが一致しているカスタム検出ウィザードのスクリーンショット。]

アラートグループ化には以下の動作と制限があります:

- **1インシデントあたり最大150件のアラート。** インシデントがこの上限に達すると、同じインシデントの詳細で新しいインシデントが作成され、追加のアラートがその中にグループ化されます。 この制限は、ルール実行ごとに生成できるアラート数を制限する 150アラートの実行制限とは別です。
- **クローズされたインシデントは再開されません。** Microsoft Sentinel の分析ルールとは異なり、カスタム検出ルールには「**一致するクローズ済みインシデントを再度開く**」オプションはありません。 新しいアラートがクローズドインシデントと一致すると、新しいインシデントが作成されます。
- **Defender相関は依然として適用されます。** アラートグループ化は、Defenderが他のアラートをリンクしたり既存のインシデントを統合したりすることを妨げるものではありません。

注:

Microsoft Defender の相関活動は、カスタム検出ルールで定義されたアラートグループ設定にかかわらず、他のアラートをリンクさせたり、既存のインシデントを生成されたインシデントに統合したりできます。

#### 5. アクションを指定する

**自動操作**では、カスタム検出ルールが Defender データを使用している場合、クエリが返すデバイス、ファイル、ユーザー、メールに対して自動的にアクションを実行できます。

[Image: Microsoft Defender ポータルにおけるカスタム検出の操作を示すスクリーンショット。]

##### デバイスでのアクション

クエリ結果の [ `DeviceId` ] 列のデバイスに次のアクションを適用します。

- **デバイスを隔離** - Microsoft Defender for Endpoint を使用して完全なネットワーク隔離を適用し、デバイスがいかなるアプリケーションやサービスにも接続できないようにします。 詳細については、[Microsoft Defender for Endpoint マシンの分離](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/respond-machine-alerts#isolate-devices-from-the-network)を参照してください。
- **調査パッケージの収集** - デバイス情報をZIPファイルで収集します。 詳細は「 [デバイスからの調査パッケージの収集](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/respond-machine-alerts#collect-investigation-package-from-devices)」をご覧ください。
- **アンチウイルススキャンを実行する** - デバイスに対してMicrosoft Defender Antivirusのフルスキャンを実行します。
- **調査開始** - デバイスに対して [自動調査](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir) を開始します。
- **アプリの実行制限** - Microsoft発行の証明書で署名されたファイルのみを実行できるようにデバイスに制限を設定します。 詳細については、[Microsoft Defender for Endpointのアプリ制限](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#restrict-app-execution)をご覧ください。

##### ファイルへのアクション

- 選択すると、[ **許可/ブロック]** アクションをファイルに適用できます。 ファイルのブロックは、ファイルの *修復* アクセス許可があり、クエリの結果で SHA-1 ハッシュなどのファイル ID が識別される場合にのみ許可されます。 ファイルがブロックされると、すべてのデバイス上の同じファイルの他のインスタンスもブロックされます。 ブロックが適用されるデバイス グループを制御できますが、特定のデバイスには適用されません。
- 選択した場合、**ファイルを隔離** アクションを、クエリ結果の`SHA1`、`InitiatingProcessSHA1`、`SHA256`、または`InitiatingProcessSHA256`列のファイルに適用できます。 このアクションでは、ファイルが現在ある場所から削除され、コピーが検疫に入ります。

##### ユーザーへのアクション

- 選択すると、**ユーザーを侵害済みとしてマーク** アクションが、クエリ結果の `AccountObjectId`、`InitiatingProcessAccountObjectId`、または `RecipientObjectId` 列のユーザーに対して適用されます。 このアクションにより、ユーザーのリスク レベルがMicrosoft Entra IDで "高" に設定され、対応する [ID 保護ポリシーがトリガーされます](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection)。
- ユーザーのサインインを一時的に禁止するには、[ **ユーザーの無効化]** を選択します。
- [**ユーザー認証のリセット**] を選択して、次のサインイン セッションでパスワードを変更するか (オンプレミス ID の場合)、もう一度サインインするように要求するか (Microsoft Entra ID の場合)、ユーザーにメッセージを表示します。
- **[ユーザー認証の無効化]** オプションと **[ユーザー認証のリセット**] オプションの両方で、`AccountSid`、`InitiatingProcessAccountSid`、`RequestAccountSid`、`OnPremSid`の列にあるユーザー セキュリティ識別子 (SID) が必要です。
- Microsoft Entra ID の場合、すべてのアクションに`AccountObjectId` パラメーターが必要です。
- カスタム検出ルールは、`CloudAppEvents` テーブルを使用するクエリから返されるサポート対象の SaaS ID に対してガバナンス アクションを適用できます。 この機能はプレビュー段階です。
- SaaSアクションを適用するには、クエリ結果に `AccountObjectId`、`InstanceId`、`ApplicationId`、`AppInstanceId` と、`Timestamp` などの他の必須列が含まれている必要があります。 クエリ結果に必要な列が揃っていれば、ジョインは使えます。

重要

選択したガバナンスアクションやSaaSサービスがサポートされていなければ、ルールはアクションを取らない。

以下の表は、SaaSアイデンティティに対してサポートされているガバナンスアクションを一覧にしています。

| SaaSサービス | サポートされているガバナンス アクション |
| --- | --- |
| ボックス | **ユーザーを無効にする** |
| Google ワークスペース | **ユーザーを無効に**し、 **パスワードリセットを強制する** |
| Salesforce | **ユーザーを無効にする** |

ユーザーアクションの詳細については、「[Microsoft Defender for Identityの修復アクション」と「Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)[の修復アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)」を参照してください。

##### メールに対するアクション

- カスタム検出によってメール メッセージが生成される場合は、[ **メールボックス フォルダーに移動** ] を選択して、選択したフォルダー ( **迷惑メール**、 **受信トレイ**、または **削除済みアイテム** のフォルダー) にメールを移動できます。 具体的には、**受信トレイ** オプションを選択すると、隔離済みアイテムからメールを移動できます (たとえば誤検知の場合)。

    [Image: Microsoft Defender ポータルのカスタム検出下にある受信トレイオプションのスクリーンショット。]
- または、[ **メールの削除** ] を選択し、メールを削除済みアイテム (**論理的な削除**) に移動するか、選択したメールを完全に削除 (**ハード削除**) するかを選択できます。

電子メール メッセージにアクションを適用するには、クエリの出力結果に `NetworkMessageId` 列と `RecipientEmailAddress` 列が存在する必要があります。

#### 6. ルールの範囲を設定する

**スコープ**で、ルールが対象となるデバイスを指定します。 この範囲で、デバイスをチェックするルールが影響されますが、メールボックスのみをチェックするルールやユーザー アカウントまたは ID のみをチェックするルールには影響はありません。

スコープを設定する場合は、次を選択します。

- すべてのデバイス
- 特定のデバイス グループ

ルールは、スコープ内のデバイスからのみデータを照会します。 これらのデバイスでのみアクションが実行されます。

注:

ユーザーは、ルールのスコープに含まれるデバイスに対応するアクセス許可を持っている場合にのみ、カスタム検出ルールを作成または編集できます。 たとえば、管理者は、すべてのデバイス グループに対するアクセス許可がある場合にのみ、すべてのデバイス グループを対象とするルールを作成または編集できます。

#### 7. ルールの確認と有効化

**「確認および作成」** でルールを確認し、保存するには **「作成」** を選択します。 カスタム検出ルールはすぐに実行されます。 一致をチェックし、アラートを生成し、応答アクションを実行するように構成された頻度に基づいて、もう一度実行されます。

重要

効率と有効性を確認するために、カスタム検出を定期的に確認します。 クエリを最適化する方法のガイダンスについては、「 **[高度なハンティング クエリのベスト プラクティス](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-best-practices)**」を参照してください。 真のアラートをトリガーする検出を作成していることを確認するには、「既存のカスタム検出ルールを管理する」の手順に従って、既存の **[カスタム検出](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-manage)**を確認する時間がかかります。

カスタム検出の広さまたは特異性を制御します。 カスタム検出によって生成された誤ったアラートは、ルールの特定のパラメーターを変更する必要があることを示している可能性があります。

##### カスタム検出で重複アラートを処理する方法

カスタム検出ルールを作成して確認する際の重要な考慮事項は、アラート のノイズと疲労です。 カスタム検出は、イベントをグループ化し、重複を排除して 1 件のアラートにまとめます。 同じエンティティ、カスタムの詳細、動的な詳細を含むイベントでカスタム検出ルールが 2 回実行される場合、両方のイベントに対して 1 つのアラートが作成されます。 検出ルールでイベントが同一であると認識された場合は、作成されたアラートのイベントの 1 つをログに記録し、重複を処理します。 ルックバック期間が頻度より長い場合、重複が発生する可能性があります。 イベントが異なる場合、カスタム検出では両方のイベントがアラートに記録されます。

このイベントからアラートへの重複排除は、 アラートからインシデントへのグループ化とは別です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/custom-detections-overview"} -->
## Microsoft Defender XDRでのカスタム検出の概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview
- Service: defender-xdr / adv-hunting
- Article date: 2026-05-19
- Summary: 高度なハンティングを使用してカスタム検出を作成し、アラートを生成する方法について説明します。

カスタム検出を使用すると、侵害の疑いのあるアクティビティや正しく構成されていないエンドポイントなど、さまざまなイベントやシステム状態を事前に監視して対応できます。 カスタム検出は、アラートと応答アクションを自動的にトリガーするカスタマイズ可能な検出ルールです。

カスタム検出は [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)で機能します。これにより、ネットワークからの広範なイベントとシステム情報をカバーする強力で柔軟なクエリ言語が提供されます。 一定の間隔で実行し、アラートを生成しながら一致するたびに応答アクションを実行するように設定できます。 カスタム検出ルールは、高度なハンティング クエリ エディターから作成することも、カスタム検出ルールの一覧から直接作成することもできます。

カスタム検出では、次の機能が提供されます。

- 高度なハンティング クエリから構築されたルール ベースの検出に関するアラート
- 自動応答アクション

カスタム検出ルールでクエリを最適化することは、タイムアウトを回避し、効率を確保する上で重要です。 [高度なハンティング クエリのベスト プラクティス](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-best-practices)でクエリの最適化に関するガイダンスを提供するリソースがいくつかあります。

### カスタム検出をコードとして管理する (プレビュー)

Microsoft Security BICEP 拡張機能を使用して、GitHubまたはAzure DevOps リポジトリのコードとしてカスタム検出ルールを管理できます。 自動同期のために Microsoft Sentinel リポジトリを通じてカスタム検出をデプロイするか、カスタム パイプラインに BICEP CLI を使用します。 詳細については、「 [カスタム検出ルールをコードとしてデプロイする](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-content#deploy-custom-detection-rules-as-code-preview)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/custom-permissions-details"} -->
## Microsoft Defender 統合 RBAC アクセス許可

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details
- Service: defender-xdr
- Article date: 2026-11-01
- Summary: セキュリティ運用、自動化、インシデント対応の役割を設定するためのMicrosoft Defenderの統一RBAC権限について学びましょう。

Microsoft Defender統合ロールベースのアクセス制御 (RBAC) を使用して、organization内のユーザーとグループのアクセス許可を管理します。 統合 RBAC では、各アクセス許可グループからアクセス許可を選択してロールをカスタマイズできます。

この記事では、ユーザーが実行する必要があるタスクに基づいて、ユーザーに対して構成できるアクセス許可の詳細について説明します。

特に明記されていない限り、すべてのアクセス許可はサポートされているすべてのワークロードに適用され、データ ソースと割り当てステージで選択されたデータ スコープに適用されます。

### セキュリティ操作 – セキュリティ データ

日常的な運用を管理し、インシデントやアドバイザリに対応するためのアクセス許可。

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| セキュリティ データの基本 | 読む | インシデント、アラート、調査、高度なハンティング、デバイス、提出、評価ラボ、レポートに関する情報を表示します。 Data Lake のデータとエクスペリエンスを表示する (プレビュー)。 |
| アラート | 管理 | アラートの管理、自動調査の開始、スキャンの実行、調査パッケージの収集、デバイス タグの管理を行います。 |
| 応答 | 管理 | 応答アクションを実行し、保留中の修復アクションを承認または無視し、自動化のためにブロックされたリストと許可されているリストを管理します。 |
| 基本的なライブ応答 | 管理 | ライブ応答セッションを開始し、ファイルをダウンロードし、デバイスでリモートで読み取り専用アクションを実行します。 |
| 高度なライブ応答 | 管理 | ライブ応答セッションを作成し、ファイルのアップロードやデバイスでのスクリプトのリモート実行など、高度なアクションを実行します。 |
| ファイル コレクション | 管理 | 実行可能ファイルを含む分析に関連するファイルを収集またはダウンロードします。 |
| メールとコラボレーションの隔離 | 管理 | 検疫されたメールを表示し、リリースします。 |
| メールとコラボレーションの高度なアクション | 管理 | 迷惑メール フォルダー、削除済みアイテム、または受信トレイへのメールの移動、またはメールのソフト削除とハード削除。 |
| 自動化ルール | 読む | 自動化ルールとその設定をご覧いただけます。 |
| 自動化ルール | 管理 | 自動化ルールの作成、編集、有効化、無効化、削除。 |
| プレイブック | 読む | プレイブックとその構成をご覧いただけます。 |
| プレイブック | 管理 | プレイブックの作成、編集、削除。 また、サポートされている自動化エクスペリエンスでプレイブックのテストや手動実行も許可しています。 |
| Integrations | 読む | 自動化の連携とその接続先をご覧いただけます。 |
| Integrations | 管理 | 自動化統合の作成、編集、削除。 |
| クエリアクションを実行する | 管理 | 状態を変えずに情報を取得できる読み取り専用アクションを実行します。例えば、ユーザーの取得、デバイスのリスト、アラートの検索、状態確認などです。 |
| ソフトアクションを実行する | 管理 | 通知の送信、コメントの追加、ケースの更新など、セキュリティ、アクセス、適用状態を直接変更せずに運用状態やワークフローの状態を変更するアクションを実行します。 クエリアクションが含まれます。 |
| ハード アクションを実行する | 管理 | セキュリティ ポスチャ、ID、アクセス、資格情報、セッション、封じ込め、または適用を変更するアクション、またはその下流への影響を確実には限定できないアクションを実行します。 例としては、ユーザーの無効化、デバイスの隔離、パスワードのリセット、プレイブックの実行などがあります。 **ソフト アクションの実行** 権限および **クエリ アクションの実行** 権限が含まれています。 |
| ソフトアクションを承認する | 管理 | ソフトアクションのリクエストを承認します。 また、承認が必要な場合にクエリアクションの承認も許可します。 |
| ハード アクションを承認する | 管理 | 承認が必要な場合は、ハードアクション、ソフトアクション、クエリアクションのリクエストを承認します。 **ソフトアクションの承認**権限が含まれています。 |

### セキュリティ運用 – 生データ (メール & コラボレーション)

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| メールとコラボレーションのメタデータ | 読む | 高度なハンティング、脅威エクスプローラー、キャンペーン、メール エンティティなどのハンティング シナリオでメールとコラボレーション データを表示し、[送信] ページで [ネットワーク メッセージ ID] を使用してメール メッセージを送信します。 |
| メールとコラボレーション コンテンツ | 読む | 電子メールのコンテンツと添付ファイルを表示およびダウンロードします。 |
| メール&コラボレーション コンテンツ: アラートに関連付けられたメール | 読む | セキュリティアラートに関連するメールコンテンツを閲覧・ダウンロードできます。 |
| メール & コラボレーション コンテンツ: 隔離メール | 読む | すべてのユーザーの検疫済みメッセージを表示およびダウンロードします。 |

Note

**メールおよびコラボレーション コンテンツ: アラートに関連付けられたメール** 権限は、**ユーザーがマルウェアまたはフィッシングとして報告したメール**、**ユーザーが迷惑メールとして報告したメール**、**潜在的に悪意のある URL のクリックが検出された**、および **ユーザーが警告を無視して潜在的に悪意のある URL に進んだ** の各アラートでのみサポートされています。

### セキュリティ態勢 – 態勢管理

組織のセキュリティ態勢の管理と脆弱性管理の実行のための権限。

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| 脆弱性管理 | 読む | 以下の項目について、Defender 脆弱性管理データを表示します: ソフトウェアとソフトウェア インベントリ、脆弱性、未適用の KB 更新プログラム、高度なハンティング、セキュリティ ベースラインの評価、デバイス。 |
| 例外的な処理 | 管理 | Defender 脆弱性の管理でセキュリティに関する推奨事項の例外を作成し、アクティブな例外を管理します。 |
| 修復処理 | 管理 | 修復チケットを作成し、新しい要求を送信し、Defender 脆弱性の管理で修復アクティビティを管理します。 |
| アプリケーションの処理 | 管理 | 脆弱なアプリケーションとソフトウェア (Defender 脆弱性の管理でのブロックとブロック解除など) を管理します。 |
| セキュリティ ベースライン評価 | 管理 | デバイスがセキュリティ業界のベースラインに準拠しているかどうかを評価できるように、プロファイルを作成して管理します。 |
| 露出管理 | 読み取り/管理 | セキュリティ スコアの対象となるすべての製品の Microsoft セキュア スコアに関する推奨事項など、露出管理の分析情報を表示または管理します。 |

### セキュリティ体制 – AI コード スキャン

AI コード スキャンを実行し、スキャン結果を管理するためのアクセス許可。

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| スキャンの実行 | 管理 | ユーザーが AI コード スキャンを実行できるようにします。 |
| 結果をアップロードする | 管理 | ユーザーが AI コード スキャンの結果をDefenderにアップロードできるようにします。 |
| スキャン結果 | 読む | AI コード スキャンの結果を表示します。 |
| スキャン結果 | 管理 | AI コード スキャンの結果を管理します。 |

### 承認と設定

セキュリティとシステムの設定を管理し、ロールを作成して割り当てるためのアクセス許可。

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| 認可 | 読み取り/管理 | デバイス グループ、およびカスタムロールと組み込みロールを表示または管理します。 |
| コア セキュリティ設定 | 読み取り/管理 | Microsoft Defender ポータルの主要なセキュリティ設定を表示または管理します。 |
| 検出の調整 | 管理 | カスタム検出、アラートのチューニング、脅威の侵害インジケーターなど、Microsoft Defender ポータルで検出に関連するタスクを管理します。 |
| システムの設定 | 読み取り/管理 | Microsoft Defender ポータルの一般的なシステム設定を表示または管理します。 |

### データ操作 (プレビュー)

組織のセキュリティ データを管理し、高度な分析に関するアクセス許可を制御するためのアクセス許可です。[Defender ポータルにオンボード](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)された Microsoft Sentinel ワークスペース、および [Microsoft Sentinel データ レイク](https://aka.ms/data-lake-overview)でサポートされます。

Microsoft Sentinel SIEM と Data Lake の両方の機能に対して、次のアクセス許可を割り当てることができます。これには、既定のデータ レイク ワークスペースに格納されているデータ レイク データが含まれます。

| 権限名 | レベル | 説明 |
| --- | --- | --- |
| データ | 管理 | データ保持の管理、層間でのデータの移動、データ レイク テーブルの作成、Microsoft Sentinel データ レイクのコネクタの管理。 |
| Analytics ジョブスケジュール | 読み取り/管理 | Lake Exploration、Azure Data Explorer、ノートブックを使用して、Microsoft Sentinel データ レイク内の分析ジョブをスケジュールおよび管理します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/custom-roles"} -->
## ロールベースのアクセス制御のカスタム ロール - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft Defender XDR ポータルでMicrosoft Defenderのカスタム ロールを管理する方法について説明します。

既定では、Microsoft Defender ポータルで使用できるサービスへのアクセスは、[グローバル ロールMicrosoft Entra](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)使用してまとめて管理されます。 特定の製品データへのアクセスをより柔軟に制御する必要があり、一元化されたアクセス許可管理に[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) をまだ使用していない場合は、サービスごとにカスタム ロールを作成することをお勧めします。

たとえば、特定の Defender for Endpoint データへのアクセスを管理するMicrosoft Defender for Endpoint用のカスタム ロールを作成するか、Office 用のMicrosoft Defenderのカスタム ロールを作成して、特定の電子メールおよびコラボレーション データへのアクセスを管理します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### Microsoft Defender ポータルでカスタム ロール管理設定を見つける

各Microsoft Defender サービスには独自のカスタム ロール管理設定があり、一部のサービスはMicrosoft Defender ポータルの中央の場所に表示されます。 Microsoft Defender ポータルでカスタム ロール管理設定を見つけるには:

1. https://security.microsoft.com でMicrosoft Defender ポータルにサインインします。
2. ナビゲーション ウィンドウで、[ **アクセス許可**] を選択します。
3. カスタム ロールを作成するサービスの [ **ロール** ] リンクを選択します。 たとえば、Defender for Endpoint の場合:

[Image: Defender for Endpoint の [ロール] リンクを示すスクリーンショット。]

各サービスでは、カスタム ロール名は、同様の名前であっても、Microsoft Entra IDのグローバル ロールに接続されません。 たとえば、*Microsoft Defender for Endpointの Security 管理* という名前のカスタム ロールは、Microsoft Entra IDのグローバル *セキュリティ 管理* ロールに接続されていません。

### Defender ポータル サービス コンテンツの参照

各Microsoft Defender XDR サービスのアクセス許可とロールの詳細については、次の記事を参照してください。

- [Microsoft **Defender for Cloud** のユーザー ロールとアクセス許可](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/permissions)
- [**Defender for Cloud Apps**のアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)
- [**Defender for Endpoint** でロールを作成および管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)
- [**Defender for Identity** のロールとアクセス許可](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups)
- [Microsoft **Defender for IoT** ユーザー管理](https://learn.microsoft.com/ja-jp/azure/defender-for-iot/organizations/manage-users-overview)
- [Microsoft **Defender for Office 365** アクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)
- [**Microsoft Defender**へのアクセスを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)
- [**Microsoft セキュリティ露出管理**のアクセス許可](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)
- [**Microsoft Sentinel**でのロールとアクセス許可](https://learn.microsoft.com/ja-jp/azure/sentinel/roles)

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/data-privacy"} -->
## Microsoft Defender XDRでのデータ保持とデータ セキュリティ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/data-privacy
- Service: defender-xdr
- Article date: 2026-10-15
- Summary: サービスのデータ保持、セキュリティ、プライバシーについて説明します。

Microsoft Defender XDRは、さまざまなテクノロジを使用してデータを収集するいくつかの異なる Microsoft セキュリティ サービスと統合されます。 統合サービスを使用すると、Microsoft Defender XDRが製品間の相関関係を識別するためにデータにアクセスできます。

### 収集されたデータ

統合サービスから収集された顧客データには、インシデントやアラートなどの *処理されたデータ*と、コネクタの設定、ルールなどの *構成データ*が含まれます。

### データの保存場所

Microsoft Defenderは、次の地理的リージョンのMicrosoft Azure データ センターで動作します。

- **欧州連合**:北ヨーロッパおよび西ヨーロッパ
- **英国**: 英国南部と英国西部
- **米国**: 米国東部 2 と米国中部
- **オーストラリア**:オーストラリア東部およびオーストラリア南東部
- **スイス**:スイス北部およびスイス西部
- **インド**:中央インドおよび南インド
- **UAE**: UAE 北部およびUAE 中部

作成後、Microsoft Defender テナントを別のリージョンに移動することはできません。 地理的リージョンは、Microsoft Defender ポータルの **[設定] &gt; Microsoft Defender XDR &gt; [アカウント]** に表示されます。

統合サービスによって格納される顧客データは、次の場所にも格納される場合があります。

- 関連するサービスの元の場所。
- Microsoft Defenderがそのサービスとデータを共有する場合、統合サービスのデータ ストレージ ルールによって定義されるリージョン。

### データ保持

Microsoft Defenderデータは 180 日間保持され、**高度なハンティング** クエリを除き、その期間中はMicrosoft Defender ポータル全体で表示されます。 ケースは例外であり、削除されません。

Microsoft Defender ポータルの**「アドバンストハンティング**」ページでは、Microsoft 365 E5 ユーザーはサポート対象 Microsoft Defender XDR データを最大 90 日間クエリできます。 Defender XDR データを [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration?tabs=defender-portal) にストリーミングする場合、利用可能なクエリ期間は設定された保持期間によってより長くなることがあります。

ライセンスが猶予期間または中断モードの場合でも、データは引き続き保持され、表示されます。 猶予期間または中断が終了し、契約終了または有効期限から 180 日以内に、データは Microsoft のシステムから削除され、復旧できません。

ほとんどの Defender サービスでは、既定のデータ保持期間も 180 日です。 製品ごとのデータ保持期間の詳細については、 関連するサービス ドキュメントを参照してください。

### データの共有

Microsoft Defenderは、次のMicrosoft製品間でデータを共有します。この製品は、お客様のライセンスも取得しています。 Government Community Cloud (GCC) のお客様の場合、サービス オファリングの場所によっては、政府機関と商用クラウド環境の間でデータ共有が行われる場合があります。

- Microsoft Defender for Cloud
- Microsoft Defender for Identity
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender for Office 365
- Microsoft Defender for IoT
- Microsoft Sentinel
- Microsoft Intune
- Microsoft Purview
- Microsoft Entra
- Microsoft Defender 脆弱性の管理
- Microsoft Copilot for Security
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defend-against-threats-to-get-ready-for-ai"} -->
## 脅威に対する防御 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defend-against-threats-to-get-ready-for-ai
- Service: defender-xdr
- Article date: 2026-10-26
- Summary: Microsoft DefenderでAIに備えましょう。 防御の展開、攻撃の妨害、事案への対応、防御強化のための5つのステップを学びましょう。

**セキュリティの必須事項: AIに備える** **実行するジョブ: 脅威から防御する**

### コンテキストと問題

AIは侵入から影響までの時間的猶予を縮小し、攻撃者が一度に狙える標的の数を拡大しています。

AI は、組織が既に抱えている弱点 (過剰なアクセス許可が付与された ID、パッチ未適用のソフトウェア、外部に公開された資産、保護が不十分なデータなど) を攻撃者が見つけて接続するのを助けます。 脆弱性に個別に対処し、例えばソフトウェアパッチの優先順位だけを決めるだけでは、もはや同じ効果は得られません。 また、強固なコントロールの集合体がドメインをまたいで移動する攻撃者を止めることもできません。 AI に備えるには、攻撃者が一連の露出を実行可能な攻撃経路へと転化する前に、脅威を発見し、理解し、適応できる接続されたシステムが必要です。

### ソリューション

AIに備えるには、すでに持っている環境を守る方法を強化する必要があります。 セキュリティ シグナルとワークフローを統合し、資産に最も関連性の高いデータ ソースを接続し、セキュリティ担当者がインシデント調査、活動の把握、対応の自動化、脅威が封じ込められたことの確認を一か所で行えるようにしましょう。 この基盤により、AIエージェントと人間の防御者が協力して調査し、効果的に対応できるようになります。

5つの連続したステップで達成できます:包括的な防御の展開、自動攻撃妨害の設定、インシデントへの対応と封じ込め、再発防止、そしてリスクを減らすための保護の継続的な最適化。 包括的なカバレッジは検知を向上させ、自動妨害は攻撃者の動きを制限し、各インシデントから得られる教訓は次の攻撃に対する防御強化に役立ちます。

### Guidance

SOCアナリスト、脅威ハンター、検知エンジニア、インシデント対応者などのセキュリティ担当者は、Microsoft Defenderを通じて実装されたこの段階的なガイダンスに従うことで脅威防御を強化することができます。

| Step | 推奨されるアクション | Resource |
| --- | --- | --- |
| 1. 包括的な保護のためにDefenderワークロードを展開する。 | エンドポイント、ID、メールとコラボレーション、クラウド アプリについて、ご利用の環境に関連する Defender ワークロードを展開してください。これにより、Microsoft Defender が脅威シグナルを相関し、それらのドメインに対する防止、検出、調査、対応を調整できるようになります。 | [Microsoft Defenderのセットアップガイド](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-configure-m365-defender) |
| 2. 攻撃妨害を設定し、アクティブな攻撃を検知・封じ込める。 | 自動攻撃妨害のためのライセンス、権限、製品固有の前提条件を確認し、高い信頼度攻撃時に侵害された資産を自動的に封じ込められるように、必要なDefenderワークロードを展開・設定してください。 | [Microsoft Defenderで自動攻撃の中断を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption) |
| 3. インシデントに対応し、脅威封じ込めの検証を行う。 | Defenderポータルでのインシデントをトリアージし調査し、脅威を封じ込めて根絶し、影響を受けたリソースを信頼できる状態に回復し、脅威がもはやアクティブでないことを確認してからインシデントを解決します。 | [Microsoft Defenderポータルでインシデント対応ワークフローを計画しましょう](https://learn.microsoft.com/ja-jp/defender-xdr/plan-incident-response) |
| 4. 関連するアクティビティや繰り返し発生するアクティビティを探す。 | Defender データ内で関連または繰り返し発生するアクティビティを調査し、そこで得られた知見をカスタム検出に変換して、疑わしい侵害アクティビティやその他の検出結果を継続的に特定し、対応します。 | [Microsoft Defenderにおける高度なハンティング概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) |
| 5. 保護を最適化して曝露を減らす。 | SOC の最適化に関する推奨事項を使用して、セキュリティ カバレッジのギャップを特定し、脅威やビジネス上の優先事項の変化に応じて制御とデータを調整することで、環境全体の露出を継続的に削減できます。 | [セキュリティ操作を最適化する](https://learn.microsoft.com/ja-jp/azure/sentinel/soc-optimization/soc-optimization-access?tabs=defender-portal) |

### 結果

- **エクスポージャーが攻撃に発展するリスクを軽減:** Connected Contextは、脆弱性、アイデンティティ、権限、資産、データがどのように攻撃経路を作り出すかを明らかにし、攻撃者に悪用される前に、チームが最もリスクの高いギャップを埋めるのに役立ちます。
- **攻撃を封じ込め、拡散を抑える:** アイデンティティ、デバイス、データ、アプリケーション、クラウド、コード間で共有された信号により、ポイントツールからの孤立した行動ではなく、協調的な検出と対応が可能になります。
- **インシデントから得た教訓を使用して将来の防御を強化する:** チームは修復の効果があったことを確認し、残存する露出を評価し、調査から得た教訓を保護、優先事項、応答ワークフローにフィードバックします。

### 主な成功要因

進捗を測るために、以下の指標を追跡することを検討してください。

- セキュリティポリシーおよび保護の対象となるアイデンティティ、デバイス、アプリケーション、ワークロード、データ、AIシステムの割合（未管理または未保護の資産が特定されていること）
- 関連する脆弱性、アイデンティティ、権限、攻撃経路にマッピングされた重要な資産や機密データの割合
- 説明責任を負う所有者に割り当てられた優先度の高い露出のうち、承認された修復または補償管理措置の割合
- パッチ適用、アクセス削減、設定変更、データ保護、その他の制御によって遮断された高優先度攻撃経路の割合
- 有効と検証された優先順位の高い修復措置の割合と、測定された残存する露出
- 環境全体で活動中の脅威を検出、調査、封じ込め、排除するための平均時間
- 発見結果が曝露優先順位、検出、管理、または自動対応ワークフローの更新につながるインシデントの割合

### Summary

AI に備えるために脅威から防御すると、質問は、"どれだけのアラートを処理できるか" から "どれだけ迅速に攻撃を検出して封じ込め、そこから教訓を得られるか" に変わります。 環境全体での Defender ワークロードのデプロイ、アクティブな脅威を封じ込めるための自動攻撃中断の準備、インシデントへの応答と完全修復、再発を防止するための関連アクティビティのハンティング、露出を低減するための継続的な保護の最適化を行います。 これらのステップが組み合わさることで、脅威や環境の変化に伴ってさらに強化される継続的な防衛サイクルが生まれます。

**脅威対応と継続的な曝露削減を結びつけることで、AIの環境を強化し、各防御が次の防御を改善するようにします。**
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-copilot-workbooks"} -->
## Microsoft DefenderでCopilot for ISOCのワークブックを作成・編集 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-copilot-workbooks
- Service: microsoft-defender
- Article date: 2026-09-02
- Summary: Microsoft Defender Copilot for Workbooksを使ったISOCを使った使い方を学び、自然言語のプロンプトを使ってワークブックを作成・編集する方法を学びましょう。

Microsoft Defenderの統合セキュリティ運用センター(ISOC)を備えたCopilot for Workbookを使って、自然言語プロンプトを使ってワークブックを作成・編集できます。 欲しいダッシュボードを説明すれば、CopilotがKQL、パネル、パラメータ、レイアウトを生成します。

生成されたワークブックをレビューし、会話しながら修正し、完成したワークブックを保存できます。 また、生成されたKQLを手動で更新するために詳細エディターを使うこともできます。

### 前提条件

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- Microsoft Security Copilotはテナントで有効化されており、利用可能なセキュリティコンピュートユニット(SCU)があります。
- Microsoft Defenderでワークブックを作成・保存する権限があります。

Note

Copilot for Workbooks はデータソースとして高度なハンティングテーブルをサポートしています。 Log Analyticsデータはサポートされていません。

### Copilotでワークブックを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **ワークブック**に行ってみてください。
3. 「 **ワークブックを追加」**を選択します。
4. 編集**&gt;** **編集をCopilotで**選択してください。

    [Image: Microsoft Defender ワークブックの Copilot パネルのスクリーンショットで、ワークブックコンテンツを生成するための自然言語によるプロンプトの例を示しています。]
5. Copilotパネルで、作成したいダッシュボードを説明してください。
6. プロンプトを送信します。

    Copilotはキャンバス上でドラフトワークブックを生成します。 ドラフトには記述的なヘッダー、パラメータ、1つ以上の可視化を含めることができます。

    [Image: Copilotで生成されたMicrosoft Defenderワークブックのスクリーンショット。チャート付きのエンドポイント調査ダッシュボードとCopilotパネルが表示されています。]
7. 生成されたワークブックを見直してください。
8. 必要に応じてワークブックを洗練させてください。
9. ワークブックを保存します。

### Copilotでワークブックを洗練させる

Copilotがワークブックを生成した後、会話を続けてワークブックの特定の部分を更新してください。

1. Copilotパネルで、あなたが行いたい変更について説明してください。

    例えば次が挙げられます。

    - `Group by tenant.`
    - `Add a stat card with the total volume.`
    - `Turn this into a bar chart.`
    - `Filter to Windows devices only.`
2. プロンプトを送信します。

    Copilotはあなたのリクエストに応じてワークブックを更新します。
3. 更新されたワークブックを見直してください。
4. 必要に応じてワークブックをさらに洗練させてください。

会話を続けるたびにCopilotはワークブックを更新します。

### ワークブックの変更内容を確認して取り消す

Copilotはプロンプトに応じて自動的にワークブックを更新します。 ワークブックを細かくする際に、 **Undo** や **Redo** を使うことができます。

| Action | Description |
| --- | --- |
| **元に戻す** | Copilot の最新の変更を元に戻します。 |
| **やり直し** | 以前に取り消した変更が元に戻る。 |
| **保存** | ワークブックをアカウントに保存します。 |
| **詳細エディター** | ワークブックの定義とKQLを開いて手動編集できます。 |

Tip

作業ブックを洗練させる際に、 **Undo** や **Redo** を予測可能に使えるように、段階的に変更を加えましょう。

### 生成された KQL を手動で編集

Copilot生成のKQLは、ワークブックの詳細エディターを使って手動で編集できます。

1. 修正したいワークブックパネルを開きます。
2. **詳細エディター**を開きます。
3. 生成されたKQLを見直してください。
4. 必要な変更を行います。
5. 変更点をワークブックに適用してください。

### プロンプト作成のヒント

ワークブックを作成または改良する際は、以下の指針を参考にしてください。

- クエリだけを提供するのではなく、ダッシュボードの目的を説明しましょう。
- `last 24 hours`や`last 7 days`などの時間範囲を指定してください。
- テーブル、棒グラフ、時系列図、統計カード、地図など、望む可視化を指定してください。
- 小さなステップで変更を行い、次の変更を依頼する前に各アップデートを見直しましょう。
- どのテーブルにデータが含まれているか分かった場合は、関連するアドバンスドハンティングテーブルを言及してください。

例えば次が挙げられます。

>
> 過去24時間でサインイン失敗した上位10人のサインインユーザー一覧のダッシュボード。

または:

>
> Defender for Endpointアラートの重大度別タイムライン(デバイス別グループ化)。

### ワークブック用の Copilot のトラブルシューティング

#### Copilotでの編集は表示されません

1. Microsoft Security Copilotがテナント向けにプロビジョニングされているか確認してください。
2. セキュリティ計算ユニットが利用可能かどうかを確認してください。
3. ワークブックページに戻る。
4. ページを更新します。

#### 生成されたワークブックは結果を返しません

1. 時間範囲パラメータを確認してください。
2. 必要に応じて時間範囲を広げてください。
3. 生成されたクエリで参照されるAdvanced Huntingテーブルにテナントのデータが含まれているか確認してください。
4. 基礎クエリをAdvanced Huntingで実行し、結果が返ってくるか確認してください。
5. 必要に応じて、Copilotにパネルが空の理由を説明してもらい、修正案を提案してもらいましょう。

#### 可視化では期待された結果が表示されません

Copilotに求める具体的な変更点を説明してください。

例えば次が挙げられます。

- `Show only the top 10 results.`
- `Change this to a stacked bar chart.`
- `Group the results by day.`

変更しても期待された結果が得られなければ、 **Undo** を使って元に戻してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-faq-cloud-coverage"} -->
## サーバーとクラウド ワークロード向け Microsoft Defender Experts の対象範囲に関するよくある質問 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-faq-cloud-coverage
- Service: defender-experts-for-xdr
- Article date: 2026-07-27
- Summary: Microsoft Defender Experts におけるサーバーおよびクラウド ワークロードの対応範囲に関するよくある質問

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

次のセクションでは、サーバーおよびクラウド ワークロード向けの Microsoft Defender Experts のカバレッジに関して、お客様や SOC チームが抱く可能性のある質問を一覧で示します。

| 質問 | 回答 |
| --- | --- |
| **Defender エキスパートが対応するサーバーを構成できますか?** | このサービスは、**Defender for Cloud で Defender for Servers** 保護が有効になっているテナント[内のすべての](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)サーバーを対象とします。 |
| **Defender エキスパートは、すべての Defender for Servers アラートを調査しますか?** | Defender for Cloud の Defender for Servers プランでは、Microsoft Defender for Endpointがサーバーにインストールされている場合、Microsoft Azure、アマゾン ウェブ サービス、Google Cloud Platform などのマルチクラウド サーバーが対象となります。 すべての Defender for Servers P1 および P2 アラート (検出ソース = Microsoft Defender for Servers) は、調査に使用できるデータが限られているため[、DNS アラート](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/alerts-dns)を除いてスコープ内にあります。 |
| **Microsoft Defender for Endpoint しかありません。 サーバーのサポート対象範囲を確認するにはどうすればよいですか?** | Microsoft Defender for Endpoint for Server ライセンスを使用してエンドポイントのDefenderがデプロイされているサーバーがある場合は、Defender Experts MDR サービスを通じてサーバーの対象範囲を取得できます。 このサービスは、クラウド ワークロードのMicrosoft Defenderをカバーしていません。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites#product-configuration-and-service-coverage)Defender for Cloud でサーバー向けの保護が必要な場合は、Microsoft Defender Experts for Servers または Defender Experts Hunting - Servers を利用する必要があります。 |
| **Defender Experts MDR Plan 2は私のMicrosoft Defender for Cloudワークロードをカバーしますか?** | No. プラン2は、マルチクラウドソースを含むサポートされたサードパーティソースにも専門家のカバレッジを拡張し、Microsoft Sentinelを通じて取り込むことができます。 そのテレメトリカバレッジはMicrosoft Defender for Cloudのワークロード保護とは別物であり、Defender ExpertsのMDRプランはストレージ、コンテナ、データベースなどのDefender for Cloudワークロードをカバーしていません。 Defender for Cloudで保護されているサーバーの専門的なカバレッジを知りたい場合は、Microsoft Defender Experts for ServersまたはDefender Experts Hunting - Serversをご利用ください。 [Defender ExpertsのMDRプランについて詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview) |

#### こちらも参照ください

- [Defender Experts MDR サービスに関する一般的な情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq)
- [Microsoft Defenderエキスパートハンティングサービスに関する一般的な情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-faq)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-ask-experts"} -->
## Ask Defender Experts を使用してエキスパートとオンデマンドで共同作業する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts
- Service: defender-experts-for-hunting
- Article date: 2026-07-20
- Summary: Microsoft Defender セキュリティ ポータル内で [Defender Experts に直接質問する] を選択して、すべての脅威ハンティングの質問に迅速かつ正確に対応します。

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

Note

Ask Defender Experts は、[四半期ごとに割り当てられた](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites#eligibility-and-licensing) Defender Experts Hunting サブスクリプションに含まれています。

[Microsoft 365 セキュリティ ポータル内で **Defender エキスパート** に直接質問する] を選択して、すべての脅威ハンティングの質問に対して迅速かつ正確な回答を得ることができます。 エキスパートは、organizationが直面する可能性がある複雑な脅威をより深く理解するための分析情報を提供できます。 Defender エキスパートへの質問は次のように役立ちます:

- 根本原因やスコープなど、アラートとインシデントに関する追加情報を収集する
- 不審なデバイス、アラート、インシデントを明確にし、高度な攻撃者に直面した場合は次の手順を実行します
- 脅威アクター、キャンペーン、または新たな攻撃者手法に関連するリスクと使用可能な保護を決定する

この記事では、Microsoft Defender ポータルで Ask Defender Experts にアクセスする方法、必要なアクセス許可、質問できる質問の種類、エキスパートの回答を表示する場所について説明します。

[Image: [Defender エキスパートに質問する] ダイアログ ボックスのスクリーンショット。]

### Ask Defender Experts を使用するために必要なアクセス許可

Defender エキスパートに問い合わせを表示して送信するには、次のMicrosoft Entra IDロールのいずれかを選択します。

| Microsoft Entra ID ロール | 権限レベル |
| --- | --- |
| グローバルリーダー | お問い合わせを読む |
| セキュリティ 管理、セキュリティ オペレーター、またはセキュリティ 閲覧者 | 問い合わせを確認して送信する |

Microsoft Entra ID ロールが Microsoft Defender の統合 RBAC アクセス許可にどのように対応しているかの詳細については、「[Microsoft Entra のグローバル ロール アクセス](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#microsoft-entra-global-roles-access)」を参照してください。

Ask Defender Experts を使用している Microsoft 脅威エキスパート のお客様は、[Microsoft Defender の統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details) の次のアクセス許可も使用できます。

| Microsoft Defender の統合 RBAC ロール | 権限レベル |
| --- | --- |
| セキュリティ データの基本 | 読む |
| アラート、応答 | 読み取りと送信 |

### Ask Defender Experts への問い合わせの送信先

[ **Defender Experts に問い合わせ] オプションは、** ポータル全体のいくつかの場所にあります。

- **[デバイス ページアクション] メニュー**:

    [Image: Microsoft Defender ポータルの [デバイス] ページ アクション メニューの [Defender Experts に問い合わせ] メニュー オプションのスクリーンショット。]
- **[デバイス インベントリ] ページのポップアップ メニュー**:

    [Image: Microsoft Defender ポータルの [デバイス インベントリ] ページポップアップ メニューの [Defender エキスパートに質問] メニュー オプションのスクリーンショット。]
- **[アラート] ページのポップアップ メニュー**:

    [Image: Microsoft Defender ポータルの [アラート] ページポップアップ メニューの [Defender エキスパートに質問] メニュー オプションのスクリーンショット。]
- **[インシデント] ページアクション メニュー**:

    [Image: Microsoft Defender ポータルの [インシデント] ページの [アクション] メニューの [Defender エキスパートに質問] メニュー オプションのスクリーンショット。]
- **Defenderエキスパートの概要ページ**:

    [Image: Microsoft Defender ポータルの [Defender Defender エキスパートの概要] ページの [エキスパートに質問する] オプションのスクリーンショット。]
- **Defender Experts メッセージ センター**:

    [Image: Microsoft Defender ポータルの Defender Experts メッセージ センターの [Ask Defender Experts](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/エキスパートに質問する) オプションのスクリーンショット。]

### Defender Experts からの応答を表示する場所

Defenderエキスパートの回答は、Microsoft Defender ポータルまたは電子メール通知で確認できます。

#### ポータルDefenderエキスパートの回答を表示する

最大 6 か月前から Defender エキスパートに質問するために送信した問い合わせに対する回答を表示するには、[&gt;に移動します。 このページでは、フォローアップの質問をしたり、Defender エキスパートに詳細情報を返信したりすることもできます。

[Image: ポータル内のマネージド応答のスクリーンショット。]

#### Defenderエキスパートの回答を電子メールで表示する

問い合わせを送信するときに連絡先の電子メール アドレスを含めると、Defender Experts が応答を投稿したときに電子メール通知を受け取ります。

[Image: メール ベースのマネージド応答のスクリーンショット。]

### Defender エキスパートから質問できるサンプルの質問

次の例は、シナリオ別にグループ化Defenderエキスパートに送信できる質問の種類を示しています。

#### アラート情報に関する質問

アラート関連の質問の例を次に示します。

- 環境寄生型攻撃バイナリに関する、新しいタイプの警告を確認しました。 アラート ID を指定できます。 このアラートの詳細と、それがインシデントに関連するかどうか、さらに調査する方法について教えてください。
- 同様の 2 つの攻撃が見られ、どちらも悪意のある PowerShell スクリプトを実行しようとしますが、異なるアラートが生成されます。 1 つは "疑わしい PowerShell コマンド ライン" で、もう 1 つは "Office 365によって提供された指示に基づいて悪意のあるファイルが検出されました" です。違いは何ですか?
- 今日、プロファイルの高いユーザーのデバイスから、失敗したログインの異常な数に関する奇妙なアラートを受け取っています。 これらの試みに対するそれ以上の証拠は見つかりません。 Microsoft Defender でこれらの試行を確認するにはどうすればよいですか? 監視されているログインの種類は何ですか?
- アラートと関連するインシデントに関するより多くのコンテキストまたは分析情報を提供できますか。"システム ユーティリティによる不審な動作が観察されました"。
- "転送/リダイレクト ルールの作成" というタイトルのアラートを観察しました。 私は活動が良性であると信じています。 アラートを受け取った理由を教えてください。

#### デバイス侵害の可能性に関する質問

デバイスの侵害に関する質問項目の例として、次のようなものがあります。

- organizationの多くのデバイスに "不明なプロセスが観察されました" というメッセージまたはアラートが表示される理由を説明してください。 このメッセージまたはアラートが悪意のあるアクティビティやインシデントに関連しているかどうかを明確にするための入力に感謝します。
- 以下のシステムで、先週にさかのぼる侵害の可能性について検証を手伝っていただけますか? これは、6か月前に同じシステム上で以前のマルウェア検出と同様に動作しています。

#### 脅威インテリジェンスの詳細に関する質問

脅威インテリジェンスに関する次のようなDefenderエキスパートの質問をすることができます。

- 悪意のあるWordドキュメントをユーザーに配信するフィッシングメールを検出しました。 このドキュメントによって一連の不審なイベントが発生し、特定のマルウェア ファミリに対して複数のアラートがトリガーされました。 このマルウェアに関する情報はありますか? はいの場合は、リンクをお送りください。
- 最近、業界をターゲットにしている脅威に関するブログ記事を見ました。 この脅威アクターに対してどのような保護Microsoft Defenderが提供するのかを理解するのに役立ちますか?
- 私たちは最近、当組織を標的としたフィッシングキャンペーンを確認しました。 これが特に当社または特定の業種を狙ったものだったかどうか、教えていただけますか。

#### Defenderエキスパートハンティングアラート通信に関する質問

Defender Experts Hunting 通知に関連する質問の例を次に示します。

- インシデント対応チームは、私たちが受け取った Defender エキスパート通知に対処するのに役立ちますか?
- Microsoft DefenderエキスパートハンティングからこのDefenderエキスパート通知を受け取りました。 独自のインシデント対応チームはありません。 今何ができるか、インシデントをどのように封じ込めることができるでしょうか。
- Microsoft DefenderエキスパートハンティングからDefenderエキスパート通知を受け取りました。 インシデント対応チームに渡すことができるデータは何ですか?

### Defender Experts のスコープ内にないサービス

Ask Defender Experts は、Microsoft Defenderにのみ含まれている製品、つまり、Microsoft Defender for Endpoint、office のMicrosoft Defenderに焦点を当てています。Microsoft Defender for Cloud Apps、およびMicrosoft Defender for Identity。

Ask Defender Experts では、次のシナリオは扱われません。

- **カスタム検出に関連する問い合わせ** - 上記の製品のカスタム検出に関連する問い合わせは、通常、エキスパートがこのようなテレメトリにアクセスしたり、これらのカスタム ポリシーがどのように設定されたかを把握したりできないため、Ask Defender Experts では処理できません。 このようなポリシーの例を以下に示します。

    - **ポリシー ソースを使用したアラート** = **カスタム**
    - **検出ソース** = **カスタム TI**
    - **アラート タイトル** = **異常インジケーター**
    - **脅威ファミリ** = **カスタム エンタープライズ ブロックのみ**
- **Microsoft Defender XDR以外の製品に関するお問い合わせ** - Defender エキスパートは、Microsoft Defender for Cloud、IoT 用Microsoft Defenderなど、Defender XDR以外の製品に関する問い合わせを処理しませんMicrosoft Sentinel、Microsoft Purview、Microsoft Priva、およびその他のサードパーティのサイバーセキュリティ製品。
- **バグに関する問い合わせ** - Defender エキスパートは、アラートやインシデント ページにデータが見つからない、推奨されるアクションが完了しないなど、Microsoft Defender ポータルでの製品エクスペリエンスのバグに関する問い合わせを処理しません。 このような問題については、[サービス ハブ](https://serviceshub.microsoft.com/home)を介してMicrosoft サポートに連絡できます。
- **セキュリティ インシデント対応の問題に関連する問い合わせ** - Defender エキスパートに質問することは、セキュリティ インシデント対応サービスではありません。 これは、organizationに影響を与える複雑な脅威をより深く理解することを目的としています。 緊急のセキュリティ インシデント対応に関する問題に対処するため、自社のセキュリティ インシデント対応チームと連携してください。 独自のセキュリティ インシデント対応チームがなく、Microsoft のサポートを希望する場合は、 [Premier Services Hub](https://learn.microsoft.com/ja-jp/services-hub/) でサポート リクエストを作成します。

#### 次のステップ

問い合わせを送信し、回答を確認したら、Defenderエキスパートがレポートで提供する結果を解釈する方法について説明します。

詳細については、次のリソースを参照してください。

- [Microsoft DefenderのDefenderエキスパートハンティングレポートを理解する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-report)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-faq"} -->
## Microsoft Defenderエキスパートハンティングサービスに関する FAQ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-faq
- Service: defender-experts-for-hunting
- Article date: 2025-06-27
- Summary: Microsoft Defenderエキスパートハンティングサービスに関してよく寄せられる質問

**適用対象:**

- [Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)
- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

次のセクションでは、セキュリティ オペレーション センター (SOC) チームが Microsoft Defender Experts Hunting サービスに関して持つ可能性がある質問の一覧を示します。

| 質問 | 回答 |
| --- | --- |
| **Microsoft Defenderエキスパートハンティングサービスとは** | [Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview) は、事前に脅威を特定するためのプロアクティブな脅威ハンティング サービスを提供します。 [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview) には、Defender Experts Hunting によって提供されるプロアクティブな脅威ハンティングも含まれています。 |
| **Defenderエキスパートハンティングは、Microsoft Sentinelまたはセキュリティ情報イベント管理 (SIEM) プラットフォームを使用するか、必要としますか?** | No. このサービスでは、Microsoft Sentinelまたはその他の SIEM プラットフォームを介して取り込まれた Microsoft 以外のデータは使用されません。 |
| **Defenderエキスパートハンティングはどのような製品を運用していますか?** | Defenderエキスパートハンティングは、Microsoft Defender for Endpoint、Microsoft Defender for Office 365、Microsoft Defender for Cloud Appsからのイベント信号に依存しています。Microsoft Entra ID保護とMicrosoft Defender for Identity。 また、独自の Microsoft 脅威インテリジェンス ソースにも依存しています。 サード パーティのイベントや検出など、Microsoft Defender製品によって作成されていないイベント定義は、このサービスの範囲外です。 |
| **紫色のチーム (赤いチームと青いチームの調整された作業ストリーム) 演習のコンテキストでのDefenderエキスパートハンティングの役割は何ですか?** | Defender Experts for Hunting は、パープル チーム演習におけるブルー チームの一環です。 これは、内部ハンティング チームを補完し、それらを置き換えるのではなく、機能を強化します。 |
| **Defender エキスパート通知の結果となるハンティング調査中に、専門家はどのようなアクションを実行できますか?** | 脅威ハンティング調査中、アナリストは顧客資産に対する直接的なアクションを行うのを控えます。 代わりに、脅威の概要や、特定された攻撃のイベントのタイムラインを示すハンティング クエリ、修復アクションの推奨事項など、詳細情報が提供されます。 Defender Experts 通知は、新しい脅威を確認して対処する方法に関するガイダンスを提供します。 |
| **専門家はどのような種類のインシデントを調査できますか?** | Defenderエキスパートハンティングサービスは、進化する脅威の状況に対処し、業界の知識ギャップを埋め、これらの脅威を特定するための最も効果的な方法を推奨することを専門としています。 当社の専門家は、Microsoft Defender 製品で十分に対処できる既知の脅威を優先しません。 しかし、新たな攻撃を生み出すためによく知られた戦術が採用されている場合、私たちの専門家は、新しい攻撃戦術と既存の攻撃戦術の両方を勤勉に特定します。 [新しい攻撃の詳細については、Microsoft Security Experts ブログを参照してください。](https://techcommunity.microsoft.com/tag/Defender%20Experts%20for%20Hunting?nodeId=board%3AMicrosoftSecurityExperts) |
| **あなたの専門家は私のセキュリティ体制を改善するのに役立ちますか?** | 姿勢変更の推奨事項の範囲は、Defender Experts 通知のスコープに制限され、通知のコンテキストで識別される攻撃を防ぐことに限定されます。 |
| **Defenderエキスパートハンティングは、アクティブな侵害や脆弱性に役立ちますか?** | いいえ。Defender エキスパートは現在、インシデント対応サービスを提供していません。 |
| **Defender Experts Hunting サービスに組織はどのように参加できますか?** | Microsoft担当者に連絡して、Defenderエキスパートハンティングに興味を示してください。 |
| **Defender Experts Hunting は、Microsoft Defender for Endpointデプロイされたクラウド サーバーに対応していますか?** | Defender Experts Huntingは、オンプレミスであるかハイパースケール クラウド サービス プロバイダー上であるかを問わず、Microsoft Defender for Endpoint for Servers ライセンスにより Microsoft Defender for Endpoint が導入されているサーバーを対象としています。 Defenderエキスパートの対象範囲では、サーバーは課金のライセンスと見なされます。 このサービスでは、Cloud のMicrosoft Defenderはカバーされていません。 [特定のハードウェアとソフトウェアの要件の詳細を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements) |
| **Defenderエキスパート通知が表示されたら、質問がある場合、Defenderエキスパートハンティングチームとどのようにコミュニケーションを取ることができますか?** | Microsoft Defender ポータルの **Ask Defender Experts** オプションを使用すると、脅威ハンティングに関するすべての質問に迅速かつ正確な回答が提供されます。 ただし、このサービスは、特にDefenderエキスパートハンティングに関連する質問に限定されます。 [Defender エキスパートに質問する方法の詳細](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts) |
| **Defender Experts に問い合わせてどのような種類の問い合わせを送信できますか?** | Ask Defender Experts は、organizationに影響を与える複雑な脅威をより深く理解することを目的としています。 Microsoft Defender に含まれる製品（Defender for Endpoint、Defender for Office 365、Defender for Cloud Apps、Defender for Identity）に重点を置いています。 上記の製品 (非Defenderおよびサード パーティのサイバーセキュリティ製品) のカスタム検出、Defender ポータルでの製品エクスペリエンスのバグ、およびセキュリティ インシデント対応サービスに関連するバグに関連する問い合わせには回答しません。 [Defender エキスパートに質問できるサンプルの質問を確認する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts#sample-questions-you-can-ask-from-defender-experts) |
| **Defenderエキスパートハンティングサービスはどのような認定を受けていますか?** | Defenderエキスパートハンティングは、[HIPAAとISO](https://learn.microsoft.com/ja-jp/compliance/regulatory/offering-hipaa-hitech)の認定を受けます。 |
| **顧客データはどのように保護されますか?** | データの評価と保護に関する Microsoft のコミットメントの詳細については、「 [データの収集、使用、保持](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites#data-collection-usage-and-retention)」を参照してください。 [また、セキュリティ センター](https://www.microsoft.com/trust-center/product-overview)にアクセスし、下にスクロールして **[その他の製品とサービス**&gt;**管理されたセキュリティ サービス**&gt;**Microsoft Defenderエキスパート**] に移動することもできます。 |
| **追求サービスは、実際の対抗手段を備えたリアルタイムの脅威修復を提供しますか?** | いいえ。ハンティング サービスでは、リアルタイムの脅威の修復はカバーされません。それにもかかわらず、MicrosoftはMicrosoft Defender[エキスパートサイバーセキュリティインシデント対応チーム](https://www.microsoft.com/security/business/microsoft-incident-response?msockid=2c408e0b54cc68301f9a9b55554869f3)を通じてプロのオンサイトサービスを提供しています。 このサービスには別の契約が必要です。 お客様のニーズに優先順位を付け、迅速な応答時間を実現します。 詳しくは、カスタマー サービス アカウント マネージャーにお問い合わせください。 |
| **Defender Experts の通知コンテンツをフェッチできるグラフ API はありますか?** | Yes. 詳細については、「[Graph APIを使用してインシデント通知にアクセスする](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-graph-api)」を参照してください。 |
| **Defender Experts サービスで AI はどのように使用されますか?** | AI は、セキュリティ操作の速度、スケール、整合性を強化することで、Defender Experts サービスをサポートするために使用されます。 私たちは、テレメトリや履歴アナリストアクションなどのシグナルを分析することで、インシデントトリアージ、調査、要約などのワークフローに電力を供給するために、生成型、エージェント型、および基本的な AI の組み合わせを使用します。 Defender Experts アナリストは、これらの AI によって生成された分析情報を確認して検証し、品質と精度を確保します。 AI は専門家の機能をスケーリングするのに役立ち、人間のアナリストはサービスの中心を維持し、顧客が信頼できる結果を確実に受け取ることができます。 |

#### こちらも参照ください

- [Defenderエキスパートハンティングの使用を開始する前に](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites)
- [Defenderエキスパートハンティングの使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-graph-api"} -->
## Graph セキュリティ API を使用したインシデント通知と DN へのアクセス - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-graph-api
- Service: defender-experts-for-hunting
- Article date: 2026-06-16
- Summary: Microsoft Graph セキュリティ API を使用して、Defender Experts Notifications (DEN) と関連するインシデントの詳細にアクセスする方法について説明します。

[Defender エキスパート通知](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding#receive-defender-experts-notifications) は、環境内の Defender エキスパートによって実施されたハンティングから生成されたインシデントです。 ハンティング調査に関する情報と、Defender Experts によって提供される推奨アクションが含まれています。 [Microsoft Graph セキュリティ API](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview) を使用して DN にアクセスできるようになりました。

Note

Microsoft Defender ポータル内のすべてのインシデントは、関連付けられたアラートのコレクションです。 [Microsoft Graph セキュリティ インシデント リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incident)

Microsoft Defender ポータルでは、次の Defender Experts 通知の詳細を使用できます。

- **インシデント タイトル** - *Defender Experts* から始まり、Defender エキスパート通知を他のインシデントと区別します
- **エグゼクティブサマリー** - 調査の概要の概要を提供します
- **推奨事項の概要** - Defender Experts からの推奨されるアクションの一覧
- **高度なハンティング クエリ** - 調査に使用される変換された KQL ハンティング クエリの一覧

Microsoft Graph セキュリティ API では、次のフィールドも使用できます。

- **Graph エンドポイント** - https://graph.microsoft.com/beta/security/incidents
- 上記のDefenderエキスパート通知の詳細に対応する次の**フィールド名**。
    - displayName
    - description
    - recommendedActions
    - recommendedHuntingQueries

Note

displayName、description、recommendedActions、recommendedHuntingQueries フィールドは、Graph v1.0 エンドポイントで間もなく使用できるようになります。 詳細については、「[Microsoft Graph REST API v1.0](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incident)」を参照してください。

API から Defender Experts 通知を使用するアプローチは、使用するダウンストリーム システムと特定の要件によって異なります。 ただし、次の手順は、作業を開始するのに役立つ基本的な実装です。

**Graph APIのインシデントから始まる**

1. Graph セキュリティ API からインシデントを取得します。
2. **displayName** が *Defender Experts* で始まる新しいインシデントを確認します。
3. 引き続き、このようなインシデントの残りのフィールドを確認します。
4. Defender Experts Notification (DEN) 情報をダウンストリーム ツール (ServiceNow など) に同期します。

**Graph APIのアラートから始まる**

1. Graph セキュリティ API からアラートを取得します。
2. **detectionSource** が *microsoftThreatExperts* で始まる新しいアラートを確認します。
3. アラートに一覧表示されている **incidentId を** 確認して、対応するインシデントを検索します。
4. 引き続き、このようなインシデントの残りのフィールドを確認します。
5. Defender Experts Notification (DEN) 情報をダウンストリーム ツール (ServiceNow など) に同期します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-hunts"} -->
## Microsoft Defender Experts Hunting のハンティング概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-hunts
- Service: defender-experts-for-hunting
- Article date: 2026-09-22
- Summary: Microsoft Defender Experts Hunting の Hunts 機能が、進行中および完了した専門家主導の脅威調査に対する可視性をセキュリティ チームに提供する仕組みについて説明します。

**Hunts**はMicrosoft Defender Experts Huntingの機能であり、セキュリティチームにMicrosoftの専門家が自社環境で実施する脅威ハントを一元的に確認できるビューを提供します。 Huntsを使って、進行中の専門家の脅威ハンティング活動を確認し、現在追跡している脅威を確認し、完了後に結果や補足の詳細を確認します。

Huntsは、未検出の脅威が発見されなかった調査を含む、プロアクティブなハンティング活動の記録を提供します。 この可視性により、Defender Expertsが何を調査し、何を発見し、チームがフォローアップの必要性があるかを理解するのに役立ちます。

Huntsは一般的にDefender Expertsの顧客が利用可能です。 Huntsを利用する前に、組織はDefender Experts Hunting、Plan 1、またはPlan 2に登録している必要があり、アカウントはMicrosoft Defenderの役割ベースのアクセス制御 (RBAC) において少なくとも**Security Reader**ロールを持っている必要があります。

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

### Prerequisites

- 御社は[Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites)に登録している必要があります。
- アカウントはMicrosoft Defender RBACで**セキュリティリーダー**の役割を持っている必要があります。

### 狩猟活動を一か所で確認

Microsoft Defenderポータルで**Defender Experts**&gt;**Hunts**を選択して、あなたの環境で実施されたハントを閲覧できます。

Hunts エクスペリエンスは、進行中の調査と完了した調査を区別します。 進行中の調査を監視し、終了後に最終結果を確認するために戻ってくることができます。

[Image: 進行中および完了したDefender Experts調査のHuntsページのスクリーンショット。]

### 狩猟の種類を理解する

Defender Experts は、以下の種類のハントを実施しています:

- **インテリジェンスベースのハント:** 新たな脅威、攻撃者の手法、キャンペーン、その他のインテリジェンス主導の仮説に対する積極的な調査。
- **不審なアクティビティのハンティング:** Defender Expertsが環境内でより深い分析が必要な行動を特定した時点で調査が始まります。

### 調査から結末まで、ハンティングの過程をたどる

ハント ステータスは進行中の作業と最終的な結論を区別するのに役立ちます。

| Status | 意味 |
| --- | --- |
| **進行中** | Defender Expertsは現在も調査を続けています。 利用可能な情報は最終的な結論ではありません。 |
| **Completed** | 調査は終了しました。 結果や、ハントがインシデントに至らなかった場合など、裏付けとなる詳細を確認できます。 |

注目すべき脅威が出回っている場合、ハンティングでは Defender Experts があなたに代わって調査していることを確認できます。 捜索が完了した後、調査結果を確認し、組織が行動を起こす必要があるかどうかを判断してください。

[Image: 調査の進捗、要約、結果を示す完了した Defender Experts のハンティングのスクリーンショット。]

### ハンティングの動作の仕組み

Defender Expertsは、お客様の環境内のインテリジェンスに基づく仮説や不審な活動を調査します。 ハンティング結果は、調査の進行に応じて次のように表示されます。

1. Defender Expertsは、脅威インテリジェンスや疑わしい行動に基づいて狩りを開始します。
2. ハンティングは **進行中** として表示され、調査は継続中です。
3. Defender Expertsは調査を完了し、その結果を記録します。
4. 完了したハントとそれに付随する詳細を確認し、フォローアップが必要かどうかを判断します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-onboarding"} -->
## Microsoft Defenderエキスパートハンティングを購読する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding
- Service: defender-experts-for-hunting
- Article date: 2026-06-16
- Summary: Microsoft Defender および Defender Experts Hunting を初めて利用する場合に、Defender Experts 通知の利用を開始し、受信して、設定する方法を説明します。

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

Microsoft Defender Experts Hunting サービスの使用を開始するには、サービスへのオンボード、通知連絡先の設定、Defenderエキスパート通知の構成を行います。

### Defender Experts Hunting の利用を開始する

Microsoft Defender と Defender Experts Hunting を初めて利用する場合:

1. ウェルカム メールが届いたら、[**Microsoft Defenderにログイン**] を選択します。
2. 既に Microsoft アカウントを持っている場合はサインインします。 Microsoft アカウントをお持ちでない場合は、アカウントを作成します。
3. Microsoft Defender クイック ツアーでは、セキュリティ スイートの概要、各機能がどこにあるか、およびそれらの重要性をご紹介します。 [ **クイック ツアーを行う] を**選択します。
4. Microsoft Defender Experts サービスの概要と、そのサービスが提供する機能に関する簡単な説明を参照してください。 **次へ**を選択します。 ウェルカム ページが表示されます。

    [Image: Defender Experts Hunting サービスのカードが表示されたMicrosoft Defenderウェルカム ページのスクリーンショット。]

### 重要な事項に関して連絡するユーザーを教えてください

Defenderエキスパートハンティングでは、**通知連絡先**を設定できます。 これらの連絡先は、重要なインシデントやサービス更新が発生した際に、Microsoft が通知する必要のある、組織内の個人またはグループです。

- **インシデント通知連絡先** – これらの連絡先は、緊急対応が必要な重大なインシデントやハンティングの明確化について Microsoft が通知できる人物またはチームです。

    インシデント通知連絡先の通話の優先順位を指定できます。 重大なインシデントが発生した場合、Microsoft は最初に指定した電話番号を使用してプライマリ連絡先に連絡し、必要に応じてバックアップ連絡先に連絡します。
- **サービス レビュー通知の連絡先** – これらの連絡先は、Microsoft がサービスの更新、レポート、フィードバックの機会に関与できる人またはチームです。

サービスへの初回オンボード時にセットアップ ウィザードで通知連絡先を設定するか、Microsoft Defender ポータルのナビゲーション メニューで **System**&gt;**Settings**&gt;**Defender Experts**&gt;**Notification contacts** に移動して設定します。

### Defenderエキスパートの通知を受け取る

Defender Experts Notifications サービスには、次のものが含まれます。

- 脅威の監視と分析による、潜伏時間の短縮とビジネスリスクの軽減
- 既知の攻撃と新たな脅威の両方を検出して標的にするハンタートレーニング人工知能
- 最も関連するリスクを特定し、SOC の有効性を最大化するのに役立ちます
- 迅速なSOC対応を可能にするために、侵害の影響範囲の特定と、迅速に提供できる限り多くの関連情報の提供を支援

次のスクリーンショットは、Defender Experts 通知のサンプルを示しています。

[Image: 脅威のタイトル、エグゼクティブの概要、推奨事項を示すMicrosoft DefenderのDefenderエキスパート通知のスクリーンショット。]

#### Defender エキスパート通知の場所

Defender エキスパートから Defender Experts 通知を受け取るには、次のチャネルを使用します。

- Defender ポータルの [\[インシデント\]](https://security.microsoft.com/incidents) ページ
- Defender ポータルの [\[アラート\]](https://security.microsoft.com/alerts) ページ
- OData アラート [アラート取得 API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts) と [SIEM 統合 REST API](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)
- Advanced hunting の [DeviceAlertEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-migrate-from-mde#map-devicealertevents-table) テーブル
- [メール通知ルールを設定する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding#set-up-defender-experts-email-notifications)場合のあなたのメールアドレス
- Defender エキスパートの Teams 通知を設定した場合の Microsoft Teams

#### Defender エキスパート通知のみを表示するフィルター

多数のアラートのうち Defender エキスパート通知のみを表示する場合は、インシデントとアラートをフィルター処理できます。 インシデントとアラートをフィルター処理して、Defenderエキスパート通知のみを表示するには:

1. ナビゲーション メニューで、[**インシデントとアラート**&gt;**Incidents**] に移動し&gt;インシデント [Image: ページアイコンでインシデントのフィルター処理に使用するフィルター コントロールのスクリーンショットを]選択します。
2. **サービス/検出ソース**まで下にスクロールし、**Microsoft Defender for EndpointとMicrosoft Defender**の下にある*Microsoft Defender*エキスパートのチェックボックスを選択します。
3. **を選択して**を適用します。

#### Defender Experts の電子メール通知を設定する

新しいインシデントや既存のインシデントの更新 (Microsoft Defender エキスパートによって観察されたものを含む) に関する電子メールを使用して、ユーザーまたはスタッフに通知するMicrosoft Defenderを設定できます。 [電子メールでインシデント通知を受け取る方法について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-notifications-incidents)。

1. Microsoft Defender のナビゲーション ペインで、**設定**&gt;**Microsoft Defender**&gt;**メール通知**&gt;**インシデント** の順に選択します。
2. 既存のメール通知ルールを更新するか、新しいメール通知ルールを作成します。 詳細については、「[監査](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-auditing)」を参照してください。
3. ルールの **[通知設定]**ページで、次の値を必ず構成します。
    - **ソース** - Microsoft Defender**とMicrosoft Defender for Endpoint**でMicrosoft Defender**エキスパート** **を選択**します。
    - **アラートの重大度** – インシデント通知をトリガーするアラートの重大度を選択します。 たとえば、重大度の高いインシデントのみを通知する場合は、[高] を選択します。

#### Defender Experts Teams の通知を設定する

Microsoft Teamsを使用して、電子メールに加えて Defender Experts 通知を受信できます。

Important

Teams 通知を設定するには、 **セキュリティ管理者** ロール以上とMicrosoft Teams ライセンスが必要です。

Teams 通知が有効になっている場合:

- 専用の Defender Experts チームと **ハンティング通知** チャネルが自動的に作成されます。
- 通知はチャネルに直接投稿されます。
- インシデントの更新は、同じスレッドで応答として表示されます。
- 各通知には、インシデント タイトル、インシデント ID、Defender ポータルへの直接リンクが含まれます。

Note

Teams 通知は、一方向の通知エクスペリエンスです。 Defender エキスパートはチャネル内のメッセージにアクセスできますが、そこに投稿されたメッセージを監視したり応答したりすることはありません。 Defender Experts と通信するには、Defender ポータルで **Defender Experts に問い合わせて** 使用します。

**Teams 通知を設定するには:**

1. Microsoft Defender ポータルで、**設定**&gt;**Defender Experts** に移動します。
2. **[Teams]** を選択します。
3. **Teams で通知を受け取る** をオンにします。
4. **保存**を選びます。 通知連絡先のセットアップ中に追加した通知連絡先も、Teams チャネルのメンバーとして自動的に追加されます。
5. 作成したチャネルに SOC チーム メンバーを追加するには、 **Microsoft Teams**&gt;**Defender Experts チーム**&gt;**その他のオプション (...)**&gt;**チームの管理**&gt;**メンバーを追加します**。

セットアップ後、システムは Defender Experts チームと **ハンティング通知** チャネルを作成し、Teams チャネルを開くリンクを提供します。 セットアップが完了したことを確認するウェルカム メッセージが Teams に表示されます。

Tip

セットアップが失敗した場合は、トラブルシューティングのガイダンスについては、「[Teams でのMicrosoft Defenderエキスパート アプリの構成](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-teams-app-permissions)」を参照してください。

#### サンプル Defender Experts 通知を生成する

サンプル Defender Experts 通知を生成して、環境内の実際の重要なアクティビティを待たずに、Defender Experts Hunting サービスの体験を開始できます。 サンプル通知を生成することで、このサービスのMicrosoft Defender ポータルで構成された電子メール通知をテストすることもできます。 プレイブックの構成 (このような通知用に構成されている場合) と、セキュリティ情報とイベント管理 (SIEM) 環境のルールをテストすることもできます。

**Incidents** ページに、*Defender Experts: Test Notification from Microsoft Defender Experts* というタイトルの Defender Experts のサンプル通知が表示されます。 通知のタイトル、概要、および推奨事項はプレースホルダー テキストですが、アラートなどの他の要素はテナントに存在するイベントからランダムに生成され、実際には影響を受けません。

[Image: DefenderエキスパートハンティングのインシデントページのサンプルDefenderエキスパート通知のスクリーンショット。]

**サンプル通知を生成するには:**

1. Microsoft Defenderナビゲーション ウィンドウで、[&gt;] に移動し、[**サンプル通知**] を選択します。
2. [ **サンプル通知の生成] を選択します**。 緑色のステータス メッセージが表示され、サンプル通知がレビューの準備ができていることを確認します。
3. [ **最近生成された Defender Experts 通知**] で、一覧からリンクを選択して、対応する生成されたサンプル通知を表示します。 最新のサンプルが一覧の上部に表示されます。 リンクを選択すると、[ **インシデント** ] ページにリダイレクトされます。

    [Image: 最近生成された Defender Experts 通知リンクの一覧のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-overview"} -->
## Microsoft Defender エキスパートによる追求のオファリングとは - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview
- Service: defender-experts-for-hunting
- Article date: 2025-08-01
- Summary: Microsoft Defenderエキスパートハンティングは、エンドポイントを超えてエンドポイント間で捜索するプロアクティブな脅威ハンティング サービスです

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

Important

Microsoft Defenderエキスパートハンティングは、他のMicrosoft Defender製品とは別に販売されています。 Microsoft Defenderのお客様で、Microsoft Defender Experts Hunting ( XDR または Microsoft Defender Experts Hunting - Servers) の購入に興味がある場合は、この[顧客の関心フォームに入力](https://aka.ms/DEX4HuntingCustomerInterestForm)します。

Note

Defender Experts によって提供されるインシデント対応サービスは、Defender Experts サービス利用規約に基づき提供されます。

Microsoft Defenderエキスパートハンティングは、堅牢なセキュリティオペレーションセンターを持っているが、Microsoft Defenderデータを使用して脅威を積極的に捜索するMicrosoftを望んでいるお客様のために作成されました。

- **Microsoft Defender Experts Hunting - XDR** は、エンドポイント、Microsoft 365、クラウド アプリケーション、ID をまたいで検索するためにエンドポイントを超えるプロアクティブな脅威ハンティング サービスです
- **Microsoft Defenderエキスパートハンティング - サーバー**は、ハイブリッドおよびマルチクラウドサーバーのためのプロアクティブな脅威ハンティングサービスです

当社の専門家は、見つけたものを調査し、修復手順と共にコンテキストアラート情報を引き渡して、迅速に対応できるようにします。

このマネージド脅威ハンティング サービスに含まれる次の機能は、毎日の SecOps 作業にも役立ちます。

- **脅威ハンティングと分析** – Defenderエキスパートハンティングは、高度な脅威を明らかにし、人間の敵対者やキーボードでのハンズオン攻撃に関連する悪意のあるアクティビティの範囲と影響を特定するために、より深く見ています。
- **Defenderエキスパート通知** – 通知はMicrosoft Defenderのインシデントとして表示され、スコープ、エントリ方法、修復手順に関する特定の情報を使用してセキュリティ運用のインシデント対応を改善するのに役立ちます。
- **Defender エキスパートに質問する** – Microsoft Defender ポータルで [**\[Defender エキスパートに質問**](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts)する] を選択して、organizationが直面している脅威に関する専門家のアドバイスを受けます。 特定のインシデント、国家状態のアクター、または攻撃ベクトル関連の通知に関するヘルプを求めることができます。
- **ハンターによって鍛えられた AI** – Defender Experts Hunting チームは、脅威の検出と優先順位付けの向上に用いる自動化ツールに、自らの知見を反映しています。
- **レポート** – 私たちが捜索した内容と見つけたものを要約した対話型レポート。

[この短いビデオ](https://youtu.be/4t1JgE0X0jc)では、Microsoft Defender Experts Hunting を使用して環境内の最新の高度な脅威を追跡する方法について説明します。

#### 次のステップ

- [Defenderエキスパートハンティングの使用を開始する前に](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-prerequisites"} -->
## Microsoft Defender Experts Hunting サービスの使用を開始する前に - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites
- Service: defender-experts-for-hunting
- Article date: 2026-06-16
- Summary: サービスの使用を開始する前に、必要なライセンス、オンボード、セットアップ手順など、Microsoft Defender Experts Hunting の前提条件を確認します。

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

[Microsoft Defenderエキスパートハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)は、業界ではまだよく知られていない新たな脅威に対してハンティング機能を提供する管理されたサービスです。 ハンティング サービスのアナリストは、世界的に有名な Microsoft Threat Intelligence and Research に基づいて、脅威アクターの進化の傾向を確認します。 次に、収集した分析情報を適用して、顧客エコシステム内の新たな攻撃ベクトルを探します。

脅威インテリジェンスを活用した製品に関する深い専門知識により、お客様を支援する独自の立場に立っています。

1. エコシステムのコンテキストにおける新しい脅威アクターの進化に焦点を当てます。
2. これらの新たな脅威に対応できるように、エキスパートから詳細でステップ バイ ステップで実用的なガイダンスを入手してください。
3. Defender エキスパートからの支援を求める。

このドキュメントでは、Microsoft Defender **Experts Hunting - XDR** サービスとそのアドオンである **Microsoft Defender Experts Hunting - Servers** を購入する前に知っておくべきデータ アクセスとコンプライアンスに関する重要な情報を満たす必要がある主要なインフラストラクチャ要件について説明します。 Microsoft は、マネージド サービスを使用するお客様が、最も価値の高い資産であるデータを当社に委託することを理解しています。

### 資格とライセンス

Defenderエキスパートハンティングは、既存のMicrosoft Defender製品とは別のサービスです。 このサービスに登録する前に、必要なライセンスとアクセス権があることを確認してください。

**Microsoft Defender エキスパートによる追求 – XDR**

この脅威ハンティング サービスを開始するには、次のライセンス前提条件が必要です。

- Microsoft Defender for Endpoint P2 のライセンスが付与され、対象となるデバイスで有効になっている必要があります
- Microsoft Defenderウイルス対策は、Defender for Endpoint にオンボードされているデバイスでアクティブ モードでライセンスを取得して有効にする必要があります (エンドポイント検出に必要)

次の製品は、Defenderエキスパートハンティングカバレッジを取得する資格もあります。サービスを開始するには、適切な製品ライセンスが必要です。

- Microsoft Defender for Office 365 P2
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Entra ID P2

次の **製品は、** このサービスの対象外です。

- Microsoft Defender for IoT
- 前の一覧に記載されていないその他の Microsoft サービス

**Microsoft Defender Experts Hunting - サーバー**

Microsoft Defender for CloudサーバーのDefenderエキスパートハンティングカバレッジを希望するお客様は、次のものが必要です。

- Defender エキスパート ハンティング - XDR サービス登録
- Microsoft Defender for Cloud での Defender for Servers プラン 1 またはプラン 2

Note

Defender Experts for Hunting を部分的な対象範囲で購入することはできません。 テナント レベルで適用する必要があります。 すべての ID とデバイスが自動的に含まれます。

#### Defender エキスパート ハンティングの対象範囲

**Microsoft Defender エキスパートによる追求 – XDR**

Defender Experts Hunting - XDR は、Defender for Endpoint、Defender for Office 365、Defender for Cloud Apps、Defender for Identity からのイベント シグナルを利用します。 また、独自の Microsoft 脅威インテリジェンス ソースにも依存しています。

また、このサービスの対象には、**Microsoft Defender for Endpoint for Servers** ライセンスで Defender for Endpoint が展開されているサーバーも含まれます。

Microsoft Defender 製品によるものではない検出（たとえば、他のセキュリティ ベンダーによる検出）は、Defender Experts Hunting の対象外です。

**Microsoft Defender Experts Hunting - サーバー**

Defender Experts Hunting – サーバーは、Defender for Servers のハイブリッド サーバーとマルチクラウド サーバーを含むアドオン サーバー カバレッジを提供します。

#### Defender エキスパートに質問する

[Ask Defender Experts](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts) は、organizationに影響を与える複雑な脅威をより深く理解することを目的としています。 Microsoft Defender Experts サービスに含まれる製品に焦点を当てています。 [Defender Experts に問い合わせることができるサンプルの質問を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts#sample-questions-you-can-ask-from-defender-experts)。

Defenderエキスパートハンティングのお客様には、各カレンダー四半期の開始時に質問を送信するために使用できる 10 個の Ask Defender Experts クレジットが割り当てられます。 現在の四半期の未使用のクレジットは、次の四半期にロールアップされます。 1 四半期あたり最大 20 クレジットを使用できます。 未使用のクレジットはすべて、暦年の終わりまたはサブスクリプション期間の終わりまでに期限切れになります。どちらか早い方です。

[Microsoft の商用ライセンス条項の詳細](https://www.microsoft.com/licensing/terms/productoffering/Microsoft365/MCA)

### アクセス要件

組織のすべてのユーザーが、Defender Experts Hunting サービスに申し込むことができます。 ただし、SKU を処理するには、コマーシャル エグゼクティブと協力する必要があります。

サービス機能に完全にアクセスするには、特定のロールとアクセス許可が必要な場合があります。 詳細については、[ロールベースのアクセス制御のカスタム ロールに関するMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles)を参照してください。

### サービスの可用性とデータ保護

Defender Experts Hunting - XDR と Defender Experts Hunting - サーバーは、エンドポイント、電子メール、ID、クラウド アプリ、およびサーバー間で脅威を事前に検出するマネージド脅威ハンティング サービスです。 あなたの代わりに狩猟を実行するには、Microsoftの専門家があなたのMicrosoft Defender高度な狩猟データにアクセスする必要があります。 このサービスに登録すると、Microsoft エキスパートに当該データへのアクセス許可が付与されます。

次のセクションでは、サービスのデータの使用状況、コンプライアンス、可用性に関する追加情報を列挙します。 データの評価と保護に関する Microsoft のコミットメントの詳細については、[セキュリティ センター](https://www.microsoft.com/trust-center/product-overview)を参照し、[**その他の製品とサービス**&gt;**管理されたセキュリティ サービス**&gt;**Microsoft Defenderエキスパート**] まで下にスクロールします。

#### データ収集、使用状況、保持

- 既存のDefenderサービスから検索に使用されたすべてのデータは、顧客の元のMicrosoft Defenderサービスストレージに引き続き保管されています。
- Defender Expertsレポートやその他の体験のために生成されたデータは、Defenderポータル上で顧客のMicrosoft Defenderサービスストレージに保存されます。
- Defender Experts Hunting for Govの運用データ(ケースチケットやアナリストノートなど)は、GCCの米国地域にあるMicrosoftデータセンターで生成・保存されています。
- Defender Experts Huntingの運用データ(ケースチケットやアナリストノートなど)は、EU地域のMicrosoftデータセンターで生成・保存されており、Defenderデータが欧州連合のデータ境界範囲内にある顧客向けに提供されます。
- Defender Experts Hunting のケース チケットやアナリスト ノートなどの運用データは、他のお客様の Microsoft Defender サービスのストレージの場所に関係なく、世界中の Microsoft データセンターで生成され、保存されます。
- レポート データと運用データは、顧客のサブスクリプションの有効期限が切れた後、90 日以内に保持されます。 顧客がサブスクリプションを終了した場合、データは 30 日以内に削除されます。
- Microsoft の専門家は、Microsoft Defender の高度なハンティング テーブル内で[高度なハンティング ログ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)を調査します。 これらの表のデータは、お客様に対して有効になっている Defender サービスの組み合わせ（たとえば、Microsoft Defender for Endpoint、Microsoft Defender for Office 365、Microsoft Defender for Identity、Microsoft Defender for Cloud Apps、Microsoft Entra ID）によって異なります。 専門家は、脅威ハンティングと自動化に役立てるために、大量の社内脅威インテリジェンス データも活用します。

Note

Microsoft Defender for CloudはMicrosoft Defenderと統合されています。 この統合により、セキュリティ チームは Microsoft Defender ポータル内で Defender for Cloud のアラートとインシデントにアクセスできます。 Defender Experts Hunting - Servers アドオン サービスは、Defender ポータルを介してデータにアクセスするため、このサービスにも同じデータ収集、使用、および保持ポリシーが適用されます。

#### セキュリティとコンプライアンス

Defender Experts Hunting を購入してオンボードすると、Microsoft のエキスパートがお客様の高度なハンティング データにアクセスすることを許可することになります。

#### 在庫状況

Defender Experts Huntingは、Microsoft 365およびOffice 365の国際的な提供に対応しています。 このサービスは、当社の商用パブリッククラウドで利用可能です。 さらに、Defender Experts Hunting for Gov サービスは、FedRAMP の認可を必要としない GCC のお客様（多くの州政府および地方自治体（SLG）のお客様など）も利用できます。 Defender Experts Huntingは現時点で政府のクラウド(GCC-H、国防総省などの顧客向け)およびソブリンクラウドでは利用できません。

#### Languages

このサービスは現在、英語でのみ配信されています。

### Microsoft Defenderエキスパートハンティングサービスに申し込む

次の手順を実行して、Defenderエキスパートハンティングに申し込むことができます。

1. [顧客関心フォームに記入してください](https://aka.ms/DEX4HuntingCustomerInterestForm)。
2. 名前、会社名、会社のメール ID を入力します。
3. **送信**を選択します。 営業チームの誰かが5営業日以内に連絡を取ります。

#### 次のステップ

次の記事に進み、Defender Experts Hunting の使用を開始します。

- [Defenderエキスパートハンティングの使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-hunting-report"} -->
## Microsoft DefenderのDefenderエキスパートハンティングレポートを理解する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-report
- Service: defender-experts-for-hunting
- Article date: 2026-04-16
- Summary: Defender Experts Hunting サービスは、ハンティング サービスによってお客様の環境内で検出されたすべての脅威を理解するのに役立つレポートを公開します。

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

Microsoft Defender Experts Hunting は、人間のインテリジェンスと専門家がトレーニングしたテクノロジを組み合わせて、Microsoft Defenderのお客様が直面する重大な脅威を理解するのに役立ちます。 Defender Experts の脅威ハンティング スキル、脅威の状況の完全な理解、新たな脅威に関する知識が、環境内の脅威の特定、優先順位付け、対処にどのように役立つかについて説明します。

Defender Experts Hunting サービスは、Microsoft Defender製品によって生成されたアラートと共に、環境内でハンティング サービスが発生したすべての脅威を理解するのに役立つレポートを生成します。 レポートは、現在の (実行中の) 月または 1 か月、3 か月、または 6 か月の期間で表示できます。

Microsoft Defender ポータルでレポートを表示するには、**レポート** に移動し、**Defender Experts**&gt;**ハンティング レポート** を選択します。 レポートの各セクションは、お客様の環境で検出された Defender Experts の脅威と疑わしいアクティビティに関するより多くの分析情報を提供するように設計されています。

サンプル レポートの次のスクリーンショットを参照してください。

[Image: Defender Experts Hunting レポートのスクリーンショット。]

### 一般的な脅威とその他の潜在的な攻撃エントリ ポイントを特定する

DefenderエキスパートハンティングによるMicrosoft Defenderと調査からのシグナルは、環境内の疑わしいアクティビティを特定するのに役立ちます。 重大な脅威アクティビティには、それに対応する [Defender Experts の通知](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding#receive-defender-experts-notifications) があり、組織の修復対応と防御に関する推奨事項も提供されます。

レポートの上部セクションには、選択した期間に送信されたハントの総数、調査された疑わしい脅威、および Defender Experts 通知が表示されます。

[Image: 特定された脅威の数を示すレポートの上部セクションのスクリーンショット。]

これらの通知を表示するには、[ **Defender エキスパート通知の表示**] を選択します。 このアクションにより、Microsoft Defender ポータルの **[インシデント**] ページにリダイレクトされます。 DefenderエキスパートハンティングアラートまたはDefenderエキスパート通知には**、Defenderエキスパート**タグがあります。

Note

[ **Defender エキスパート通知の表示** ] ボタンは、特定された脅威の数が少なくとも 1 の場合にのみ表示されます。

その他の特定されたアクティビティはすべて、次のセクションで視覚化または要約されます。

- Hunt の傾向
- 新たな脅威
- 脅威カテゴリ別のハンティング

#### 追求トレンド

[ **ハント傾向** ] セクションには、選択した期間に環境内で実施された Defender エキスパートのハンティング アクティビティの数の近似曲線グラフが表示されます。 このグラフでは、アクティブな脅威や疑わしいアクティビティが見つからない場合でも、エキスパートが行っている継続的な監視と調査を可視化できます。

[Image: Defender Experts Hunting レポートの [Hunt trend] セクションのスクリーンショット。]

#### 新たな脅威

**新たな脅威** セクションでは、お客様の環境で実施したプロアクティブな仮説ベースのハンティングについて詳しく説明しています。 これらの狩猟は、脅威アクターが採用し始めたばかりの戦術やその他の脅威インテリジェンスに焦点を当てています。 これらの捜索を明らかにすることで、攻撃者の行動を予測する方法、新しく注目すべき手法に対する防御の検証、重要な悪用の前に関連する疑わしいアクティビティを特定する方法を可視化できます。

このセクションは、脅威のタイトル、環境内の影響、脅威の重大度、脅威カテゴリを特定したかどうかを示す表です。 新たに出現する脅威に対する当社のハンティングを、重大度に基づいて集約します。 このセクションは、ハントの重大度と脅威カテゴリでフィルター処理できます。

[Image: Defender Experts Hunting レポートの [新たな脅威] セクションのスクリーンショット。]

脅威タイトルの 1 つを選択すると、 検出の概要が表示されたサイド パネルが開き、脅威に関する調査結果が要約されます。 ハンティング サマリーでは、当社の調査についての洞察が得られ、脅威の動向に関する最新情報を把握できます。

#### 脅威カテゴリ別の追求

[ **脅威カテゴリ別のハント** ] セクションには、脅威カテゴリに従って並べ替えられたハンティング アクティビティ タイルが表示されます。 この並べ替えは、対応する封じ込めアクションと修復アクションを計画できるように、各攻撃フェーズでアクティビティが達成しようとしている内容を視覚化するのに役立ちます。

[Image: ドロップダウン メニューを示す Defender Experts Hunting レポートの [脅威別のハンティング] カテゴリ セクションのスクリーンショット。]

テーブルに表示されるアクティビティをフィルター処理するには、ドロップダウン メニューで次のいずれかのオプションを選択します。

- **すべて** – すべての真陽性、良性の真陽性、偽陽性のアクティビティを表示します。
- **疑わしいアクティビティ** – お使いの環境で特定された真陽性および問題のない真陽性のアクティビティを表示します。 すべての不審なアクティビティに対応する Defender エキスパート通知があるわけではありません。
- **Defender Experts の通知** – 対応する Defender エキスパート通知のみを含むアクティビティを表示します。

関連するアクティビティのないカテゴリを表示または非表示にする場合は、[ **すべてのカテゴリを表示** ] を切り替えることもできます。

各アクティビティ タイルには、Defender エキスパートがそれに関連して実施したハントの数が表示されます。 また、関連するハント、 ハンティングの概要、Defender Experts 通知に対応する 3 つのアイコンのいずれかが表示される場合もあります。

#### ハンティングの概要

Defender エキスパートが実施する各ハントは、アクティブな脅威が見つからない場合でもストーリーを伝えます。 Defender Experts が環境内で実施するほぼすべてのハントでは、確認された脅威を特定したかどうかに関係なく、それに伴う対応する調査の概要が表示されます。

**新興脅威**セクションの脅威タイトルのいずれか、または **脅威カテゴリ別のハント** セクションの巻物アイコンが表示されたアクティビティ タイルのいずれかを選択すると、サイド パネルが開き、**ハンティングの概要**、つまりその脅威またはアクティビティに関連する調査の要約が表示されます。ここでは、Defender Experts が何をハントしたのか、なぜそれをハントしたのか、そしてどのようにして最終判断に至ったのかを確認できます。 概要には、ハントが開始および終了した日付と時刻、ハント分類、影響を受けた資産も表示されます。 該当する場合は、関連する Defender エキスパート通知を表示するためのリンクも提供されます。

[Image: Defender Experts Hunting レポートのハンティングの概要のスクリーンショット。]

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-auditing"} -->
## Defender Experts によって実行されたアクションについて監査ログを検索する方法 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-auditing
- Service: defender-experts-for-xdr
- Article date: 2026-06-16
- Summary: テナント管理者は、Microsoft Purview を使用して、Microsoft Defender エキスパートが調査を実施するためにテナント内で実行したアクションの監査ログを検索できます。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

テナント管理者は、Microsoft Purview を使用して、Microsoft Defender Experts がテナントにサインインした時刻と、そこで調査を実施するために行った操作を監査ログで検索できます。 また、テナント管理者が Defender Experts 設定に対して行った変更を監査ログで検索することもできます。

監査は、Microsoft Defender ポータルで自動的にオンになります。 監査された機能は、監査ログに自動的に記録されます。 監査では、GCC 環境から監査ログを収集することもできます。

Note

[監査ログ検索に必要な適切なアクセス許可](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/audit-log-search#before-you-search-the-audit-log)があることを確認します。

### Defender Experts によって実行されたアクションの監査ログを検索する

テナント内のDefenderエキスパートによって実行されたアクションを監査ログで検索するには、次の手順を実行します。

1. [新しい監査検索](https://purview.microsoft.com/)を使用するには、[Microsoft Purview ポータル](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/audit-new-search)にサインインします。
2. **日付と時刻の範囲 (UTC) を**指定します。
3. 次の表に示す一覧から [ **ワークロード** ] と [ **レコードの種類** ] を選択して、検索をさらに絞り込みます。
4. [ **検索** ] を選択して、テナント内のエキスパートが実行したアクションに関連する監査ログを一覧表示します。

[Image: Microsoft Purview ポータル Defender の [新しい検索] ページの部分的なスクリーンショット。]

| Defender Experts によって実行されるアクション | Workload | レコードの種類 |
| --- | --- | --- |
| 顧客テナントにサインインする | AzureActiveDirectory | AzureActiveDirectoryStsLogon |
| Microsoft Defender ポータルでインシデントに変更を加える | Microsoft365Defender | MS365Dincident |
| ポータルでアラート抑制ルールを変更Microsoft Defender | Microsoft365Defender | MS365DSuppressionRule |
| Microsoft Defender for Endpointのインジケーターに変更を加える | MicrosoftDefenderForEndpoint | MSDEIndicatorsSettings |
| Microsoft Defender for Endpointでデバイスの修復アクションを実行する | MicrosoftDefenderForEndpoint | MSDEResponseActions |

[Image: Defender Experts に関連するサンプル監査ログの部分的なスクリーンショット。]

### Defender Experts 設定で管理者が実行したアクションを監査ログで検索する

次の手順を実行して、Defender Experts の設定で管理者によって行われた変更を監査ログで検索します。

1. [新しい監査検索](https://purview.microsoft.com/)を使用するには、[Microsoft Purview ポータル](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/audit-new-search)にサインインします。
2. **日付と時刻の範囲 (UTC) を**指定します。
3. [ **ワークロード**] で、[ *MicrosoftDefenderExperts*] を選択します。
4. [ **検索** ] を選択して、テナント管理者が Defender Experts 設定に対して実行したアクションに関連する監査ログを一覧表示します。

[Image: Microsoft Purview ポータル Defender の [新しい検索] ページの部分的なスクリーンショット。MicrosoftDefenderExperts に選択されている [ワークロード] フィールドが表示されています。]

### PowerShell スクリプトを使用して監査ログを検索する

Microsoft Purview ポータルで Audit New Search を使用するほか、PowerShell コマンドレットを使用して監査ログを検索することもできます。 [PowerShell スクリプトを使用して監査ログを検索](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/audit-log-search-script)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-communication"} -->
## Microsoft Defenderエキスパートとのコミュニケーション - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication
- Service: defender-experts-for-xdr
- Article date: 2026-07-29
- Summary: Defender Experts サービスには、インシデント、マネージド対応、およびサービス サポートについて話し合う複数のチャネルがあります。

**適用対象:**

- [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

Microsoft Defender Experts サービスでは、複数のコミュニケーション チャネルを提供して、エキスパートとインシデントについて話し合ったり、必要に応じて質問したり、サービスに含まれている場合は、セキュリティ配信エキスパート (SDX) からサービスの準備や運用サポートを受けたりすることができます。

### インシデントおよびマネージド レスポンスの通知

インシデントに注意が必要な場合 (専門家が [マネージド対応アクション](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)を発行するインシデントなど)、次の 1 つ以上のチャネルを通じて通知を受け取ります。

#### ポータル内チャット

Note

チャット オプションは、エキスパートがマネージド応答を発行したインシデントでのみ使用できます。

Microsoft Defender ポータル内の [**チャット**] タブには、専門家と関わり、インシデント、調査、および必要なアクションをさらに理解するためのスペースが用意されています。 悪意のある実行可能ファイル、悪意のある添付ファイル、アクティビティ グループに関する情報、高度なハンティング クエリ、またはインシデントの解決に役立つその他の情報について質問できます。

[Image: ポータル内チャットでのマネージド応答のスクリーンショット。]

Defender Experts でトレーニングされた AI は、(たとえば、SOC チームがまだ修復アクションに取り組んでいるというメッセージを確認するために) より迅速にメッセージに応答するために、専門家に代わって投稿することがあります。 そのメッセージは*、Defender Experts 仮想アシスタント*からのメッセージとして表示されます。

チャット ウィンドウの右上隅にある [ **メッセージの翻訳** ] アイコン  を選択して、チャット メッセージを別の言語に翻訳することもできます。 この機能では、AI を使用して、英語、スペイン語、日本語、ポルトガル語 (ブラジルとポルトガル) の翻訳をサポートします。

チャットエクスペリエンスに関するフィードバックを残すには、チャット ウィンドウの上部にある **サムアップ** アイコンまたは **サムダウン** アイコンを選択します。

#### Teams チャット

ポータル内チャットを使用する以外に、Microsoft Teams内で直接 Defender Experts とリアルタイムのチャット会話を行うこともできます。 この機能により、マネージド対応が必要なインシデントに対応する際に、あなたとセキュリティ オペレーション センター (SOC) チームがより柔軟に対応できるようになります。 [Teams で通知とチャットを有効にする方法について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#receive-managed-response-notifications-and-updates-in-microsoft-teams)。

Teams でチャットを有効にすると、 **Defender Experts チーム** という名前の新しいチームが作成され、その中に Defender Experts Teams アプリがインストールされます。 注意が必要な各インシデントは、このチームの **マネージド応答** チャネルに新しい投稿として投稿されます。 エキスパートと関わる (たとえば、調査の概要や Defender Experts によって公開されたアクションに関するフォローアップの質問) には、 **返信** テキスト バーを使用してメッセージを入力します。 Defender Experts チャネルの設定や @*Defender Experts* のタグ付けに関する問題がある場合は、 [Microsoft Teamsでの Defender Experts アプリのアクセス許可のトラブルシューティングに関する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-teams-app-permissions)ページを参照してください。

[Image: マネージド応答チーム チャネルのスクリーンショット。]

**Teams チャットを使用するときの重要なリマインダー:**

- Microsoft のエキスパートは **、Defender Experts** Teams アプリを使用して Defender Experts チームのメッセージにアクセスできるため、このチームにメッセージを明示的に追加する必要はありません。
- エキスパートが確認できるのは、Defender Experts がマネージド レスポンスに関して作成した既存の投稿への返信のみです。 新しい投稿を作成した場合、エキスパートはそれを見ることはできません。
- Defender Experts チームの任意のチャネルのすべてのメッセージに **Defender Experts** がアクセスできる場合は、返信にメッセージを入力して、チャットの会話に参加するように通知されるようにします。
- チャットに添付ファイル (分析用のファイルなど) を添付しないでください。 セキュリティ上の理由から、Defender Experts は添付ファイルを表示できません。 代わりに、それらを適切な提出チャネルに送信するか、Microsoft Defender ポータルで確認できるリンクを提供してください。
- また、インシデントに関する Teams チャットの会話は、Microsoft Defender ポータルのインシデントの **[チャット**] タブと同期されるため、どこからでも調査に関するメッセージや更新情報を確認できます。

#### Email

Defender Experts サービスは、通常、完了または保留中のアクションを含むマネージド応答がMicrosoft Defender ポータルで公開されたとき、またはアクションを待機しているインシデントについて通知する必要がある場合に、自動メールを送信します。

ただし、当社の専門家は、次のいずれかの状況で、特定された通知連絡先に直接電子メールを送信することもできます。

- インシデントを調査するために追加情報またはコンテキストが必要な場合
- 悪意のある、または不審なアクティビティを手動で検出し、それが Microsoft Defender ポータル内のインシデントやアラートとは別で、対応アクションが必要な場合
- 電子メールで送信された要求またはクエリに返信する場合

Important

Defender Experts からのメールだと名乗るメールは、正当性を確認してください。

#### 通話

すぐに注意を払う必要がある重大なシナリオや問題 (たとえば、価値の高いインフラストラクチャ上のマルウェア、ランサムウェア、データ流出、インサイダーの脅威、または特定された人間の敵対者のその他の兆候) では、専門家は、指定した詳細 (リストされた電話番号の呼び出しなど) を使用して、特定された **インシデント通知連絡先** に連絡します。 [インシデント通知の連絡先ユーザーまたはグループの追加について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#tell-us-who-to-contact-for-important-matters)。

### Defender エキスパートに質問する

前のシナリオでは、専門家があなたとのコミュニケーションを開始する必要があります。また、Microsoft Defender ポータル内で [**Defender エキスパート**に直接質問する] を選択することで、必要に応じて高度な脅威の専門知識を要求することもできます。 [詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts)。

### セキュリティ配信エキスパートとの共同作業

Security Delivery Expert (SDX) は、Defender Experts MDR サービスとの組織の全体的な関係を管理する役割を担います。 XDR エキスパートチームと協力して、organizationの保護に役立つ信頼できるアドバイザーです。

Note

Defender Expertsのサービスが1,500席以上のライセンスを持っている場合、セキュリティデリバリーエキスメンツは含まれます。

SDX は次のサービスを提供します。

- サービスの準備のサポート
    - サインアップから通常の運用とエスカレーション プロセスまで、エンド ツー エンドのサービス エクスペリエンスについて顧客に教育します。
    - 必要な制御とポリシーの更新に関するガイダンスなど、サービス対応のセキュリティ体制の確立に役立ちます。
- サービス操作のサポート
    - 定期的なビジネス レビューを含む、カスタマイズされたサービス配信コンテンツとレポートを提供します。
    - Defender Experts Service に関連するフィードバックとエスカレーションの 1 つの窓口として機能します。

SDX は、特定された **サービス レビュー連絡先**と連携します。 [サービスのレビューと配信のために連絡先のユーザーまたはグループを追加する方法について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#tell-us-who-to-contact-for-important-matters)。

#### こちらも参照ください

- [Microsoft Defender Experts MDR の使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started)
- [マネージド検知と対応](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)
- [Defender Experts レポートを使用してリアルタイムの可視性を取得する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-considerations"} -->
## Defender Experts MDR に関連する重要な考慮事項 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-considerations
- Service: defender-experts-for-xdr
- Article date: 2025-03-05
- Summary: Defender Experts MDR に関連する追加情報と重要な考慮事項

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

Microsoft Defender Experts MDR の利点を実現するには、お客様とセキュリティ オペレーション センター (SOC) チームが、インシデントのタイムリーな修復、組織のセキュリティ体制の改善、脅威からの組織の保護を行うために、次の考慮事項に注意する必要があります。

- **準備状況評価プロセスに積極的に参加する** – Defender Experts MDR のオンボード時に実施される[準備状況評価](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#prepare-your-environment-for-the-defender-experts-service)は、本サービスに不可欠な要素です。 これを正しく完了すると、迅速なサービス対応が確保され、組織が既知の脅威から保護されます。
- **管理された対応に適時に対処** する – 不審なインシデントやアラートについては、専門家が詳細な調査の概要と修復のための管理された応答を提供します。 SOC チームは、悪意のある試みによるさらなる影響を防ぐために、これらのマネージド応答にタイムリーに対処することを期待しています。
- **推奨設定を構成し、セキュリティ体制を改善するためのベスト プラクティスに従う** – サービスの一環として、セキュリティ体制を強化するための継続的な推奨事項を共有します。 これらの推奨事項は、お客様の組織内で調査されたインシデントに基づいています。 SOC チームは、これらの推奨事項を確認し、できるだけ早く実装して、将来の脅威からorganizationを保護する必要があります。

#### インシデント対応に関する注意

Defender Experts MDR はインシデント対応 (IR) サービスではありません。 脅威のトリアージ、調査、修復を行うために SOC チームが強化されますが、Defender Experts MDR は、組織内で**主要なセキュリティ インシデントが既に発生している場合**、復旧および危機管理サービスを提供することはできません。 緊急のインシデント対応の問題に対処するには、代わりに独自のセキュリティ IR プロバイダーと連携する必要があります。

独自のセキュリティ IR チームがない場合は、[Microsoft Defender Experts Cybersecurity Incident Response](https://www.microsoft.com/security/business/microsoft-incident-response) が侵害の軽減と運用の復旧に役立ちます。 既存の統合サポートまたはプレミア サポートのお客様の場合は、 [Microsoft Services Hub](https://serviceshub.microsoft.com/home) でサポート リクエストを作成して対応します。 それ以外の場合は、 [サイバーセキュリティ インシデントの発生](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbRypQlJUvhTFIvfpiAfrpFQdUOTdRRFpDUFQ1TzNLVFZXV0VUOVlVN0szUiQlQCN0PWcu) に関するフォームに入力します。 詳細を確認し、作業を開始するための手順をすぐにお知らせください。

#### こちらも参照ください

- [Defender Experts MDR サービスに関する一般的な情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq)
- [Microsoft Defender Experts MDR のアクセス許可のしくみ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-faq"} -->
## Microsoft Defender Experts MDR に関連する FAQ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq
- Service: defender-experts-for-xdr
- Article date: 2026-07-28
- Summary: Defender Experts MDR に関連してよく寄せられる質問

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

| 質問 | 回答 |
| --- | --- |
| **Defender Experts MDRプラン1とプラン2の違いは何ですか?** | プラン1は、Microsoft Defenderワークロードに対して専門的なトリアージ、調査、対応を提供します。 プラン2はプラン1のすべてを含み、専門家によるトリアージと調査をMicrosoft Sentinelを通じて取り込むサポートされたサードパーティソースまで拡張します。 [計画について詳しくはこちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview) |
| **Microsoft DefenderエキスパートMDRとMicrosoft Defenderエキスパートハンティングはどのように違いますか?** | [Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview) は、プロアクティブな脅威検出サービスを提供して、脅威を事前に検出します。 このサービスは、堅牢なセキュリティ 運用センターを持ち、高度な脅威を公開するためのハンティングに関する深い専門知識を必要とするお客様を対象としています。 Microsoft Defender Experts MDR は、セキュリティ アラートの監視、調査、対応を行うエンドツーエンドのセキュリティ運用機能を提供します。 このサービスは、アラートボリューム、熟練した専門家、またはその両方を必要とする、制約付きセキュリティオペレーションセンター(SOC)を持つお客様を対象としています。 DefenderエキスパートMDRには、Defenderエキスパートハンティングによって提供されるプロアクティブな脅威ハンティングも含まれています |
| **Defender Experts MDR にはMicrosoft Sentinelが必要ですか?** | それは計画によります。 プラン1はMicrosoft Sentinelを必要としません。なぜなら、Defender Expertsは各Microsoft Defender製品ごとに顧客の元の所在地でMicrosoft Defenderデータを利用できるからです。 Plan 2にはMicrosoft Sentinelワークスペースが必要です。なぜなら、Plan 2はMicrosoft Sentinelに取り込むテレメトリーに基づいて動作するためです。 |
| **Defender Experts MDRは私のMicrosoft Sentinel展開を管理していますか?** | No. プラン2はマネージドセキュリティ情報・イベント管理(SIEM)サービスではありません。 Defender Expertsは、あなたのワークスペースでサポートされているデータと、Defender Expertsが作成する検出コンテンツに基づいて動作します。 Microsoft Sentinelのデプロイメントは引き続きあなた自身が所有しており、コネクタ展開、カスタムインジェスティングパイプライン、SIEM移行、独自の分析ルール、データ保持、権限、インジェストコストなどが含まれます。 |
| **Defender Experts MDR はどのような製品を運用していますか?** | 詳細については、「[Defender Experts MDR の使用を開始する前](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites)に」を参照してください。 プラン2があなたの環境でカバーする情報源について話し合うには、Microsoft アカウントチームにお問い合わせください。 |
| **Defender Experts MDR は SOC チームに代わるのですか?** | No. Defender Experts MDRはMicrosoft Defenderのインシデントに対するカバレッジを提供し、Plan 2ではサポートされた第三者ソースからのインシデントもカバーします。 これは、SOC チームを強化し、その負担を軽減するとともに、連携して活動グループから組織を保護するための理想的な方法です。 |
| **インシデント調査中に専門家はどのようなアクションを実行できますか?** | エキスパート アナリストは、Microsoft Defender ポータルで付与されたロールに基づいてアクションを実行できます。 アナリストにセキュリティ 閲覧者ロールが付与されている場合は、SOC チームが行動するためのマネージド応答を調査して提供できます。 アナリストにセキュリティ オペレーターロールが付与されている場合は、SOC チームと合意した特定の修復アクションを実行することもできます。プラン2でカバーされる支援された第三者ソースについては、当社のアナリストが第三者製品内で行動するのではなく、取るべき対応措置についてガイダンスを提供します。 |
| **専門家はどのような種類のインシデントを調査できますか?** | Defender Experts MDR は、Windows、Linux、macOS デバイスで重大度が高または中に分類されたインシデントについて説明します。 コンプライアンス、データ損失防止 (DLP)、またはカスタム検出に分類されたインシデントと、モノのインターネット (IoT)、iOS、または Android デバイスに影響を与えるインシデントは、サービスの範囲外です。 |
| **あなたの専門家は私のセキュリティ体制を改善するのに役立ちますか?** | はい。当社の専門家は、セキュリティ体制を改善するために必要なガイダンスを定期的に提供します。 |
| **Defender Experts MDR は、アクティブな侵害や脆弱性に役立ちますか?** | いいえ。Defender エキスパートは現在、インシデント対応サービスを提供していません。 インシデント対応支援を受けるには、Microsoft 担当者にお問い合わせいただくか、[サイバーセキュリティ インシデントが発生しましたか?](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbRypQlJUvhTFIvfpiAfrpFQdUOTdRRFpDUFQ1TzNLVFZXV0VUOVlVN0szUiQlQCN0PWcu) フォームに記入して、Microsoft Defender Experts Cybersecurity Incident Response にご連絡ください。 |
| **組織が Defender Experts MDR および Microsoft Defender Experts for Servers サービスに参加するにはどうすればよいですか?** | Defender Experts MDR および Defender Experts for Servers サービスに関心がある場合は、Microsoft担当者にお問い合わせください。 |
| **Defender Experts サービスで AI はどのように使用されますか?** | AI は、セキュリティ操作の速度、スケール、整合性を強化することで、Defender Experts サービスをサポートするために使用されます。 私たちは、テレメトリや履歴アナリストアクションなどのシグナルを分析することで、インシデントトリアージ、調査、要約などのワークフローに電力を供給するために、生成型、エージェント型、および基本的な AI の組み合わせを使用します。 Defender Experts アナリストは、これらの AI によって生成された分析情報を確認して検証し、品質と精度を確保します。 AI は専門家の機能をスケーリングするのに役立ち、人間のアナリストはサービスの中心を維持し、顧客が信頼できる結果を確実に受け取ることができます。 |

#### こちらも参照ください

[Microsoft Defender Experts MDR のアクセス許可のしくみ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response"} -->
## Microsoft Defender Experts MDR マネージド応答に関連する FAQ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response
- Service: defender-experts-for-xdr
- Article date: 2026-04-30
- Summary: マネージド応答通知に関連してよく寄せられる質問

**適用対象:**

- [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

この記事では、 [マネージド応答](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)に関して、お客様または SOC チームが持つ可能性がある質問の一覧を示します。

### 一般情報

| 質問 | 回答 |
| --- | --- |
| **マネージド応答とは** | Microsoft Defender Experts MDR では、エキスパートが必要なインシデントの修復プロセス全体を管理する**マネージド対応**が提供されます。 このプロセスには、インシデントを調査して根本原因を特定し、必要な対応アクションを特定し、それらのアクションをユーザーに代わって実行することが含まれます。 |
| **マネージド応答のスコープ内のアクションは何ですか?** | 以下に示すアクションはすべて、除外されていないデバイスとユーザーに対するマネージド応答のスコープ内にあります。*デバイスの場合*<br>- マシンの隔離<br>- マシンを隔離から解放する<br>- ファイルを停止および検疫する<br>- アプリの実行を制限する<br>- アプリの制限を削除する<br><br>*ユーザー向け*<br>- ユーザーを無効にする<br>- ユーザーを有効にする<br>- E メールの論理的な削除 |
| **マネージド応答の範囲をカスタマイズできますか?** | オンボード中または後でサービスの設定を変更することで、特定のデバイスとユーザー (個別またはグループ) を除外することで、エキスパートが代理でマネージド応答アクションを実行する範囲を構成できます。 [詳しくは、デバイス グループの除外に関する記事をご](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#exclude-devices-and-users-from-remediation)覧ください。 |
| **除外された資産に対して Defender Experts はどのようなサポートを提供しますか?** | 除外されたデバイスまたはユーザーに対して応答アクションを実行する必要があると専門家が判断した場合、さまざまなカスタマイズ可能な方法で通知し、Microsoft Defender ポータルに誘導します。 ポータルから、調査プロセスと必要な応答アクションの詳細な概要をポータルで表示し、これらの必要なアクションを直接実行できます。 同様の機能は、セキュリティ情報とイベント管理 (SIEM)、IT サービス管理 (ITSM)、またはその他のサード パーティ製ツールを使用する場合に備えて、Defender API でも使用できます。 |
| **応答アクションについて通知を受け取る方法** | 専門家が代理で完了した応答アクションと、除外された資産に対して実行する必要がある保留中のアクションは、Defender ポータルの **[インシデント**] ページの **[マネージド応答**] パネルに表示されます。 さらに、インシデントへのリンクと、ポータルでマネージド応答を表示する手順を含む電子メールを受け取ります。 さらに、Microsoft Sentinelまたは API と統合している場合は、Defender Experts の状態を探して、これらのツール内の通知も受け取ります。 詳細については、[Microsoft Defender Experts MDR インシデント通知に関連する FAQ を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response#understanding-managed-response-notifications)。 |
| **アクションに基づいてマネージド応答をカスタマイズできますか?** | No. 高価値または機密性の高いデバイスまたはユーザーがある場合は、除外リストに追加します。 専門家は、インシデントの影響を受けた場合にのみ、それらに対して何もアクションを実行せず、ガイダンスを提供します。 |

### マネージド応答通知について

#### Microsoft Defender ポータルおよび Graph Security API で

| 質問 | 回答 |
| --- | --- |
| **Defender Experts のアナリストがインシデントへの対応を開始したかどうかは、どうすればわかりますか?** | Defender エキスパートは、インシデントに調査が必要であると判断した場合 (関連するサービスまたは検出ソース、重大度レベル、定義されたスコープカバレッジ、その他の理由など)、インシデントの **[割り当て先** ] フィールドを *Defender Experts* に更新します。 エキスパートがインシデントの調査を開始すると、 **その [状態]** フィールドが *[進行中*] に更新されます。 |
| **Defender Experts のアナリストがインシデントを解決したかどうかを確認するにはどうすればよいですか?** | Defender Experts アナリストがインシデントを解決すると、インシデントの **[状態]** フィールドが *[解決済み*] に更新されます。 |
| **Defender Experts のアナリストがどのような結論に基づいてインシデントを解決したのかは、どのように確認できますか?** | Defender エキスパートは、インシデントに関する調査を完了すると、インシデントの **[分類**と**決定]** フィールドを変更し、Microsoft Defender ポータルの [マネージド応答ポップアップ] パネルに**調査の概要**を提供します。 |
| **インシデントの調査時に Defender Experts アナリストが自分のテナント内でどのようなアクションを実行したかを確認するにはどうすればよいですか?** | 調査するインシデントごとに、Defender Experts アナリストは、テナント内で実行されたアクションを、Microsoft Defender ポータルの **[マネージド応答**ポップアップ] パネルにあるインシデントの**調査の概要**に要約します。また、Microsoft Purview ポータルまたは Office 365 マネージメント アクティビティ API を使用して[監査ログを検索](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-auditing)することで、これらのアクションとテナントにサインインした時間に関する情報を取得することもできます。 |
| **Defender Experts のアナリストが SOC チームに対応アクションを送信したかどうかを確認するには、どうすればよいですか?** | Defender Experts アナリストは、Microsoft Defender ポータルのインシデントの**マネージド応答**ポップアップ パネルでインシデントに対して実行するように SOC チームに推奨する応答アクションを公開します。現時点では、インシデントの **[割り当て先** ] フィールドが *[顧客* ] に更新され、 **その状態** が *[顧客アクションの待機中*] に更新されます。Microsoft Defender ポータルの [設定](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#tell-us-who-to-contact-for-important-matters)&gt;&gt; で**指定した**インシデント連絡先も、お客様の注意が必要な対応アクションがある場合、該当するメール通知を受け取ります。 また、Microsoft Defender ポータルの &gt;&gt; で設定した場合も Teams 通知を受け取ります。 |
| **調査または応答アクションについて、Defender Experts のアナリストにどのように質問できますか?** | Defender Experts アナリストが、True Positive インシデントのマネージド応答ポップアップ パネルで調査の概要と推奨 **される応答** アクションを公開した後、同じパネルの [ **チャット** ] タブを使用して、インシデントとその調査について Defender エキスパート チームに質問できます。または、指定されたインシデント対応連絡先は、Defender Experts から受け取った Teams の通知に直接返信して、ご不明な点を問い合わせることができます。 |
| **未対応の応答アクションがあるインシデントは、どうすればわかりますか?** | Microsoft Defender ポータルのホーム ページにある Defender Experts カードには、メッセージ（たとえば、*お客様のアクションを待っているインシデント 3 件*）を表示するリンクが含まれています。 このリンクを選択すると、特に注意が必要なインシデントのフィルター処理された一覧が表示されます。Microsoft Defender ポータルでインシデント キューをフィルター処理するには、[**顧客**として*割り当て済み*] または [**状態**] を [*顧客アクションの待機*中] として選択します。 |

#### Microsoft Sentinel で

| 質問 | 回答 |
| --- | --- |
| **Sentinelで Defender Experts の更新プログラムを入手操作方法?** | Microsoft DefenderとMicrosoft Sentinelの間でデータ コネクタを有効にすると、インシデントにDefender Defenderエキスパートによって行われた更新がMicrosoft Sentinelと同期されます。 [詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender)。Microsoft Defender インシデントの **[割り当て済み**]、[**状態]**、および **[分類**] フィールドは、Sentinel の対応するフィールド (**所有者**、**状態**、**および終了理由**) にマップされます。 |
| **Sentinel で Defender Experts の更新によってプレイブックが自動的にトリガーされるようにするには、どうすればよいですか?** | Defender Experts の更新プログラムを取得するには、まず、次の Defender Experts 更新プログラムによってトリガーされる自動化ルールをSentinelに設定します。<br>- Microsoft Sentinelの **[所有者**] フィールドが *Defender Experts* または *Customer* に更新されたとき。<br>- Microsoft Sentinelの **[状態]** フィールドが *[アクティブ]* または *[終了]* に更新された場合は、それぞれ [Microsoft Defender**状態***のアクティブ*] と *[進行中*] に対応します。<br>- Sentinel の**タグ***顧客のアクションを待機中*が追加されると、これは Microsoft Defender の**状態***顧客のアクションを待機中*に対応します。<br><br>次に、Microsoft Sentinelでプレイブックを設定して、インシデントの更新プログラムを自動的に同期するか、[インシデント通知を他のアプリに送信します](https://learn.microsoft.com/ja-jp/azure/sentinel/tutorial-respond-threats-playbook)。<br>- Defender Experts アナリストがインシデントに割り当てられている場合は、電子メール、Teams メッセージ、または Slack メッセージを SOC チームに送信します。<br>- Azure Communications Services または Twilio コネクタを介して、Defender Experts がチームの応答アクションを公開するときに、SOC リーダーに SMS または電話を送信します。<br>- IT Ops チームの Azure DevOps、ServiceNow、Jira、ZenDesk、FreshService、PagerDuty などのアプリでタスクまたはチケットを作成します。 |
| **Sentinelから Defender Experts によって発行されたマネージド応答アクションにアクセスするにはどうすればよいですか?** | Defender Experts がMicrosoft Defender ポータルでインシデントのマネージド応答アクションを公開すると、[**所有者**] フィールドが [*顧客*] に自動的に更新され、タグ *Awaiting Customer Action* がSentinelで使用できるようになります。 これらのフィールドの変更をトリガーとして使用して、Microsoft Defender ポータルで対応するインシデントのマネージド応答パネルを確認できます。 |

#### サード パーティの SIEM、SOAR、または ITSM アプリの場合

| 質問 | 回答 |
| --- | --- |
| **Microsoft Defender からの Defender Experts の更新を、サードパーティ製のセキュリティ情報イベント管理 (SIEM)、セキュリティ オーケストレーション、自動化、対応 (SOAR)、または IT サービス管理 (ITSM) アプリに同期するにはどうすればよいですか?** | Microsoft Defenderから Graph Security APIを通じて、Defenderエキスパートの更新プログラムを入手できます。 詳細については、「[Graph APIを使用してマネージド応答にアクセス](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response#access-managed-response-through-graph-api)する」を参照してください。同期プロセスを開始するには:<br>1. Microsoft Defender内のフィールドと目的のアプリケーションの対応するフィールド間のマッピングを確立します。 同期を一方向と双方向のどちらにするかを判断し、他のアプリケーションでサポートされていることを確認します。<br>2. 同期統合を開発、テスト、デプロイします。 ほとんどの場合、更新プログラムをチェックするために、1 分ごとにグラフ Security APIを定期的にポーリングすることをお勧めします。<br>3. フィールド マッピングが最新の状態であることを定期的に検証します。 |
| **Microsoft Defender ポータルで Defender Experts によって発行されたマネージド応答アクションをサード パーティの SIEM、SOAR、または ITSM アプリと同期できますか?** | Defender Experts がMicrosoft Defender ポータルでインシデントのマネージド応答アクションを公開すると、[**割り当て先**] フィールドが *[顧客*] に変更され、[**状態]** フィールドが [*顧客アクションの待機*中] に更新されます。 Graph Security APIを使用してこれらのフィールドを同期し、これらの変更をトリガーとして使用して、Microsoft Defender ポータルでマネージド応答アクションを確認できます。マネージド応答アクションは、今年後半に Graph Security APIで使用できるようになる予定です。この時点で、サードパーティ製アプリと同期できるようになります。 |

#### その他の通信サービスでは

| 質問 | 回答 |
| --- | --- |
| **Microsoft DefenderからDefenderエキスパートの更新プログラムをメールで入手できますか?** | Defender Experts アナリストがインシデントに対する推奨対応アクションを公開すると、指定されたインシデント連絡先に、Microsoft Defender ポータルの **Settings**&gt;**Defender Experts**&gt;**通知の連絡先** で指定されたメール アドレス宛てにメール通知が送信されます。さらに、指定したメール アドレスにすべてのインシデント更新プログラムを自動的に送信するように [ロジック アプリを構成](https://learn.microsoft.com/ja-jp/connectors/connector-reference/connector-reference-logicapps-connectors) できます。 |
| **Microsoft TeamsのMicrosoft DefenderからDefenderエキスパートの更新プログラムを入手できますか?** | Microsoft Defender ポータルのインシデントの**マネージド応答**ポップアップ パネルから双方向チャット機能にアクセスできます。マネージド応答が投稿されると通知を受け取り、Microsoft Teams内で直接 Defender Experts とリアルタイムのチャット会話を行うことができます。 [Teams の設定の詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#receive-managed-response-notifications-and-updates-in-microsoft-teams)。 |
| **Microsoft Defenderから、SMS または電話の更新プログラムとして、または Slack などのサード パーティの通信サービスで、Defenderエキスパートの更新プログラムを入手できますか。** | Slack、Twilio、Azure Communication Servicesなどの通信サービスから通知を送信するように[ロジック アプリを構成](https://learn.microsoft.com/ja-jp/connectors/connector-reference/connector-reference-logicapps-connectors)できます。 |

#### こちらも参照ください

- [マネージド検知と対応](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)
- [Microsoft Defender Experts MDR インシデント通知に関連する FAQ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response#understanding-managed-response-notifications)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-get-started"} -->
## Microsoft Defender Experts MDR の使用を開始する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started
- Service: defender-experts-for-xdr
- Article date: 2026-02-27
- Summary: Defender Experts MDR を使用すると、重大なインシデントが発生した場合に通知する必要がある組織内の個人またはグループを決定できます

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)

オンボード手順については、次の短いビデオをご覧ください。

Defender Experts チームで組織のオンボードの準備が整うと、セットアップを続行して利用を開始するためのウェルカム メールが届きます。

ウェルカム メールのリンクを選択して、Microsoft Defender ポータルで Defender Experts 設定の設定を直接起動します。 **設定**&gt;**Defender Experts** に移動し、**開始する** を選択して、このセットアップを開くこともできます。

[Image: Defender for Experts XDR 設定の [作業の開始] ページのスクリーンショット。]

### エキスパートにアクセス許可を付与する

既定では、Defender Experts MDR には、エキスパートがテナントにサインインし、割り当てられたセキュリティ ロールに基づいてサービスを提供できるようにする**サービス プロバイダー アクセス**が必要です。 [テナント間アクセスの詳細](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/cross-tenant-access-overview)

また、エキスパートに次のアクセス許可の一方または両方を付与する必要があります。

- **インシデントを調査し、対応をガイド** する (既定) – このオプションを使用すると、専門家はインシデントを事前に監視して調査し、必要な対応アクションをガイドできます。 (アクセス レベル: セキュリティ閲覧者)
- **アクティブな脅威に直接対応する** (推奨) - このオプションを使用すると、調査中にアクティブな脅威をすぐに含めて修復できるため、脅威の影響を軽減し、全体的な対応効率を向上できます。 (アクセス レベル: セキュリティ オペレーター)

[Image: Defender Experts MDR の設定中の除外の管理オプションのスクリーンショット。]

Important

追加のアクセス許可の提供をスキップした場合、エキスパートは特定の応答アクションを実行してorganizationをセキュリティで保護することはできません。

これらの比較的強力なアクセス許可がエキスパートに付与されている場合でも、特定の領域への個別のアクセス権は限られた期間のみ付与されます。 [Defender Experts for MDR のアクセス許可のしくみについて詳しくはこちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions)

**エキスパートにアクセス許可を付与するには:**

1. 同じ Defender Experts 設定の [ **アクセス許可**] で、エキスパートに付与する 1 つ以上のアクセス レベルを選択します。
2. organization内のデバイスグループとユーザー グループを修復アクションから除外する場合は、[**除外の管理**] を選択します。
3. [ **次へ** ] を選択して 、連絡先のユーザーまたはグループを追加します。

初期セットアップ後にアクセス許可を編集または更新するには、 **設定**&gt;**Defender Experts**&gt;**Permissions に移動します**。

### 修復からデバイスとユーザーを除外する

Defender Experts MDR を使用すると、エキスパートが実行した修復アクションからデバイスとユーザーを除外し、代わりにそれらのエンティティの修復ガイダンスを取得できます。 これらの除外は、Microsoft Defender for Endpointで識別された[デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)と、Microsoft Entra IDで識別された[ユーザー グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/concept-learn-about-groups)に基づいています。

**デバイス グループを除外するには:**

1. 同じ Defender Experts 設定の [ **除外]** で、[ **デバイス グループ** ] タブに移動します。
2. [ **+ デバイス グループの追加]** を選択し、除外する 1 つ以上のデバイス グループを検索して選択します。

    Note

    このページには、既存のデバイス グループのみが一覧表示されます。 新しいデバイス グループを作成する場合は、Microsoft Defender ポータルの Defender for Endpoint 設定に移動する必要があります。 次に、このページを更新して、新しく作成したグループを検索して選択します。 [デバイス グループの作成の詳細](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)
3. [ **デバイス グループの追加] を選択します**。
4. [ **デバイス グループ** ] タブに戻り、除外されたデバイス グループの一覧を確認します。 除外リストからデバイス グループを削除する場合は、そのグループを選択し、[ **デバイス グループの削除**] を選択します。
5. [ **次へ** ] を選択して除外リストを確認し、 連絡先ユーザーまたはグループの追加に進みます。 それ以外の場合は、[ **スキップ**] を選択すると、追加したすべての除外が破棄されます。

[Image: デバイス グループを除外するオプションのスクリーンショット。]

**ユーザー グループを除外するには:**

1. 同じ Defender Experts 設定の [ **除外]** で、[ **ユーザー グループ** ] タブに移動します。
2. [ **+ ユーザー グループの追加]** を選択し、除外する 1 つ以上のユーザー グループを検索して選択します。

    Note

    このページには、既存のユーザー グループのみが一覧表示されます。 新しいユーザー グループを作成する場合は、 [ユーザー グループの作成の詳細を参照してください](https://learn.microsoft.com/ja-jp/entra/fundamentals/groups-view-azure-portal)
3. [ **ユーザー グループの追加] を選択します**。
4. [ **ユーザー グループ** ] タブに戻り、除外されたユーザー グループの一覧を確認します。 除外リストからユーザー グループを削除する場合は、そのグループを選択し、[ **ユーザー グループの削除**] を選択します。
5. [ **次へ** ] を選択して除外リストを確認し、 連絡先ユーザーまたはグループの追加に進みます。 それ以外の場合は、[ **スキップ**] を選択すると、追加したすべての除外が破棄されます。

[Image: Defender Experts MDR のユーザー グループを除外するスクリーンショット。]

Note

ユーザーを除外できるのは、ユーザーをMicrosoft Entra IDセキュリティ グループに追加することだけです。 現時点では、オンプレミスMicrosoft Entra IDユーザーを除外することはできません。

初期設定後に除外を編集または更新するには、 **設定**&gt;**Defender Experts**&gt;**Exclusions** に移動し、[ **デバイス グループ** ] タブまたは [ **ユーザー グループ** ] タブに移動します。

### 重要な事項に関して連絡するユーザーを教えてください

Defender Experts サービスを使用すると、重大なインシデント、サービスの更新、随時の問い合わせ、その他の推奨事項が発生した場合に通知を受ける必要がある、組織内の個人またはグループを特定できます。

- **インシデント通知の連絡先** – これらの連絡先は、管理された応答アクションまたは即時応答を必要とする通信について通知できる人またはチームです。 通信の緊急性を考えると、これらの連絡先は常に使用可能であることをお勧めします。
- **サービス レビュー連絡先** – これらの連絡先は、サービスの更新に関与する人物またはチームであり、サービスにセキュリティ配信エキスパートが含まれている場合は、サービスブリーフィングを行います。

これらの連絡先を追加すると、個人またはグループは、インシデント通知またはサービス レビューの目的で連絡先として追加されたことを通知するメールを受け取ります。

[Image: Defender for Experts XDR の設定に関するステップ バイ ステップ ガイドの [インシデントの連絡先] ページのスクリーンショット。]

**通知連絡先を追加するには:**

1. 同じ Defender Experts 設定の [連絡先] で、 **指定**されたテキスト フィールドで **連絡先の担当者またはチーム** を検索して追加します。
2. Defender エキスパートがすぐに注意を必要とする事項を呼び出すことができる **電話番号** (省略可能) を追加します。
3. [連絡先] ドロップダウン ボックス **で** 、[ **インシデント通知** ] または [ **サービス レビュー**] を選択します。
4. [**] を選択し、[**] を追加します。
5. [ **次へ** ] を選択して連絡先の一覧を確認し、インシデント通知を受信できる Teams チャネルの作成 に進みます。

初期セットアップ後に通知連絡先を編集または更新するには、[**設定]**&gt;**[Defender Experts**&gt;**Notification 連絡先**] に移動します。

[Image: 通知連絡先のスクリーンショット。]

### Microsoft Teamsでマネージド応答通知と更新プログラムを受信する

電子メールや [ポータル内チャット](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication#in-portal-chat)とは別に、Microsoft Teamsを使用して、マネージド応答に関する更新プログラムを受信し、専門家とリアルタイムで通信することもできます。 この設定を有効にすると、 **Defender Experts** チームという名前の新しいチームが作成されます。 進行中のインシデントに関連するマネージド応答通知は、 **マネージド応答** チャネルの新しい投稿として送信されます。 [Teams チャットの使用について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication#teams-chat)。

Important

Defender エキスパートは、作成された **Defender Experts チーム**内の任意のチャネルに投稿されたすべてのメッセージにアクセスできます。 Defender エキスパートがこのチームのメッセージにアクセスできないようにするには、[Teams の**アプリ]** に移動し、[**アプリの管理**]、[アプリの管理&gt;**Defender Experts**&gt;**Remove**] に移動します。 この削除アクションを元に戻すことはできません。

**Teams の通知とチャットを有効にするには:**

1. 同じ Defender Experts 設定の [Teams] で、[ **Teams** **で通信** ] チェック ボックスをオンにします。 このアクションにより、**マネージド応答**チャネルが含まれるプライベート **チーム Defender Experts チーム**が作成されます。 ページが更新され、[ **Open Teams チャネル** ] リンクが表示されます。
2. 前のオンボード 手順で追加した通知連絡先も、Teams チャネルのメンバーとして自動的に追加されます。 作成したチャネルに SOC チーム メンバーを追加するには、 **Microsoft Teams**&gt;**Defender Experts チーム**&gt;**その他のオプション (...)**&gt;**チームの管理**&gt;**メンバーを追加します**。
3. [ **次へ** ] を選択して設定を確認します。
4. **送信**を選択します。 その後、ステップ バイ ステップ ガイドで初期セットアップが完了します。
5. [ **準備状況評価の表示** ] を選択して、 セキュリティ体制を最適化するために必要なアクションを完了します。

Note

Defender Experts Teams アプリケーションを設定するには、 **セキュリティ管理者** 以上のロールが割り当てられ、Microsoft Teams ライセンスが必要です。

初期セットアップ後に Teams の通知とチャットを有効にするには、 **設定**&gt;**Defender Experts**&gt;**Teams** に移動します。

[Image: マネージド応答を受け取るために Teams をアクティブにするオプションのスクリーンショット。]

### Defender Experts サービスの環境を準備する

オンボーディング サービスの提供とは別に、Microsoft Defender製品スイートに関するMicrosoft Defenderエキスパートの専門知識により、**準備状況の評価**を実行し、Microsoftセキュリティ製品を最大限に活用できます。

準備状況の評価は、環境内の保護されたデバイスと ID の数と、Defender Experts のポリシーに関する推奨事項に基づいています。 評価を表示するには、Microsoft Defender ポータルで **[設定]** に移動し&gt;**[エキスパート]** を選択し、[**サービスの状態**] を選択します。

[Image: 準備状況評価環境のスクリーンショット。]

準備状況の評価には、次の 2 つの部分があります。

- **必要なアクション** – このセクションには、完了する必要があるアクションまたはセキュリティ設定の数、進行中、または完了したアクションの数が表示されます。 ページの下部にあるテーブルには、これらのアクションが一覧表示されます。

    この一覧には、サービスを開始する前に必要な手順の概要が示されています。 [ **今すぐ完了** ] 状態のアクションに優先順位を付けて、Defender Experts サービスをより早く開始します。

    Note

    セキュリティ設定の最新の状態を取得するには、最大で 24 時間かかることがあります。
- **保護された資産** – このセクションでは、保護されたデバイスと ID の現在の数と、Defender Experts サービスを開始するために保護する必要があるデバイスと ID の現在の数を示します。

    この図は、Defender for Endpoint ライセンスと Defender for Identity ライセンスに基づいています。 これらの保護された資産の目標数を達成するには、Defender for Endpoint に [さらに多くのデバイスをオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding) するか、 [Defender for Identity センサーをさらにインストールします](https://learn.microsoft.com/ja-jp/defender-for-identity/install-sensor)。

Important

Defender Experts サービスは、新しいデバイスや ID の追加など、環境に変更がある場合は特に、準備状況の評価を定期的に確認します。 初期オンボード以外の準備状況評価を定期的に監視して実行し、お使いの環境にリスクを軽減するための強力なセキュリティ体制があることを確認します。

必要なすべてのタスクを完了し、準備状況評価でオンボード ターゲットを満たすと、Defender Experts サービスの監視フェーズが開始されます。 数日間、当社の専門家は、潜在的な脅威、リスクの原因、および通常の活動を特定するために、お客様の環境を注意深く監視し始めます。 重要な資産について理解を深めるにつれて、サービスを合理化し、応答を微調整できます。

エキスパートが代理で包括的な対応作業を開始すると、修復手順が必要な [インシデントに関する通知](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response#incident-updates) と、重大なインシデントに対するターゲットの推奨事項の受信が開始されます。 また、重要なクエリや通常のビジネスとセキュリティ体制のレビューに関して、 [Microsoft のエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication) またはセキュリティ配信エキスパート (SDX) とチャットすることもできます。 さらに、調査して解決したインシデントの数に関する [リアルタイム レポートを表示](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports) することもできます。

#### 次のステップ

- [マネージド検知と対応](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)
- [Defender Experts レポートを使用してリアルタイムの可視性を取得する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports)
- [Microsoft Defender Experts サービスの専門家とのコミュニケーション](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication)

#### こちらも参照ください

- [Defender Experts サービスに関する一般的な情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq)
- [Microsoft Defender Experts のアクセス許可のしくみ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-managed-response"} -->
## Microsoft Defender エキスパート MDR で管理された検知と対応 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response
- Service: defender-experts-for-xdr
- Article date: 2026-03-01
- Summary: Defender Experts MDR は、セキュリティ オペレーション センター (SOC) チームに実用的なマネージド対応を提供します。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- サーバーのMicrosoft Defenderエキスパート

マネージド検出と応答について学習するには、この短いビデオをご覧ください。

自動化と人による専門知識を組み合わせて、Microsoft Defender Experts MDR は Microsoft Defender インシデントをトリアージします。 お客様に代わってインシデントに優先順位を付け、ノイズを除外し、詳細な調査を行い、セキュリティ オペレーション センター (SOC) チームに実用的なマネージド対応の推奨事項を提供します。

### インシデントの更新

Defender エキスパートは、インシデントに調査が必要であると判断した場合 (関連するサービスまたは検出ソース、重大度レベル、定義されたスコープカバレッジ、その他の理由など)、インシデントの **[割り当て先** ] フィールドを *Defender Experts* に更新します。 エキスパートがインシデントの調査を開始すると、 **その [状態]** フィールドが *[進行中*] に更新されます。

専門家は、インシデントに関する調査を終了すると、その結果に応じて、インシデントの **分類** フィールドを次のいずれかに更新します。

- 真陽性
- 偽陽性
- 参考情報、想定される動作

また、各分類に対応する **[判定** ] フィールドを更新して、分類を決定する結果に関するより多くの分析情報を提供します。

[Image: [タグ]、[状態]、[割り当て先]、[分類]、[決定] の各フィールドを示す [インシデント] ページのスクリーンショット。]

インシデントが *False Positive* または *Informational*、 *Expected Activity* として分類されている場合、エキスパートはインシデントの **[状態]** フィールドを *[解決済み*] に更新します。 このインシデントの対応を完了し、**割り当て先**フィールドを*未割り当て*に更新します。 専門家は、インシデントを解決するときに、調査の最新情報と結論を共有する可能性があります。 これらの更新は、インシデントの *Managed response* フライアウト パネルの **Investigation Summary** の下に表示されます。

それ以外の場合、インシデントが *True Positive* として分類されている場合、専門家は、実行する必要がある必要がある応答アクションを特定します。 アクションを実行する方法は、Defender Experts MDR サービスに付与するアクセス許可とアクセス レベルによって異なります。 [エキスパートにアクセス許可を付与する方法について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#grant-permissions-to-our-experts)。

- Defender Experts MDR に推奨されるセキュリティ オペレーターアクセス許可を付与すると、エキスパートはインシデントに対して必要な対応アクションをユーザーに代わって実行できます。 これらのアクションは、**調査の概要**と共に、Microsoft Defender ポータルのインシデントの [マネージド応答] ポップアップ パネルに表示され、ユーザーまたは SOC チームが確認できます。 Defender Experts MDR が完了するすべてのアクションは、**完了したアクション** セクションに表示されます。 自分または SOC チームが完了する必要がある保留中のアクションは、[ **保留中のアクション** ] セクションに一覧表示されます。 詳細については、「 アクション」 セクションを参照してください。

    エキスパートはインシデントに対して必要なすべてのアクションを実行すると、 **その状態** フィールドを *[解決済* み] に更新し、[ **割り当て先** ] フィールドを *[顧客*] に更新します。
- Defender Experts MDR に既定のセキュリティ閲覧者アクセス権を付与すると、必要な応答アクションと**調査の概要**が、自分または SOC チームが実行するMicrosoft Defender ポータルの **[保留中のアクション**] セクションのインシデントの **[マネージド応答**] ポップアップ パネルに表示されます。

    このハンドオフを識別するために、エキスパートはインシデントの **[状態]** フィールドを *[顧客アクションの待機* 中] に更新し、[ **割り当て先** ] フィールドを *[顧客*] に更新します。

アクションを必要とするインシデントの数は、Microsoft Defender ポータルホームページの上部にある **Defender Experts** バナーでチェックできます。

[Image: Microsoft Defender ポータルの Defender Experts カードのスクリーンショット。顧客のアクションを待機しているインシデントの数が示されています。]

Defender ポータルで複数のフィルター セットを使用してインシデント キューをフィルター処理することで、Defender エキスパートに関連するインシデントを表示できます。 [インシデント キュー フィルターの追加について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#filters-)。

- エキスパートが調査を開始するまで待機しているインシデントを表示するには、[ **インシデントの割り当て** ] フィルターと **[状態]** フィルターを使用し、それぞれ [ **Defender エキスパートに割り当て** ] と [ **アクティブ**] を選択します。
- エキスパートが現在調査しているインシデントを表示するには、[ **インシデントの割り当て** ] フィルターと **[状態]** フィルターを使用し、それぞれ [ **Defender エキスパートに割り当て]** と **[進行中**] を選択します。

    [Image: Defender Experts に割り当てられたタグを持つインシデント キューのみを表示するようにフィルター処理されたインシデント キューのスクリーンショット。]
- 専門家が調査し、チームに引き渡して保留中の修復アクションに対処したインシデントを表示するには、[ **状態]** フィルターを使用し、[ **顧客アクションの待機**] を選択します。

    [Image: Awaiting customer action タグが付いたもののみが表示されるようにフィルター処理された、Microsoft Defender ポータルの Incidents キューのスクリーンショット。]
- エキスパートによる調査が完了したインシデント (およびエキスパートが直接解決した、または保留中の修復アクションのためにお客様のチームに割り当てたインシデント) を表示するには、**Tags** フィルターを使用し、**Defender Experts** を選択します。

    [Image: Defender Experts タグのみを表示するようにフィルター処理Microsoft Defenderポータルの Incidents キューのスクリーンショット。]

### Defender ポータルでマネージド応答を使用する方法

Microsoft Defender ポータルで、マネージド応答を使用して注意を払う必要があるインシデントには、[**状態]** フィールドが *[顧客アクションの待機*中] に設定**され、[割り当て先**] フィールドが *[顧客*] に設定され、[**インシデント**] ウィンドウの上部にタスクカードがあります。 指定されたインシデント連絡先には、対応する電子メール通知も受信され、Defender ポータルへのリンクが表示され、インシデントが表示されます。 [通知連絡先の詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#tell-us-who-to-contact-for-important-matters)。 また、更新プログラムについて通知する Teams 通知も受け取ります。 [Teams の設定の詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#receive-managed-response-notifications-and-updates-in-microsoft-teams)。

タスク カードまたはポータル ページの上部にある [**マネージド応答の表示**] (**[マネージド応答**] タブ) を選択して、専門家の調査の概要を読み取ったり、専門家によって特定された保留中のアクションを完了したり、チャットを通じて操作したりできるポップアップ パネルを開きます。

#### 調査の概要

[ **調査の概要** ] セクションでは、専門家によって分析されたインシデントに関するより多くのコンテキストが提供され、その重大度と、すぐに対処されない場合の潜在的な影響に関する可視性が提供されます。 これには、デバイスのタイムライン、攻撃のインジケーター、観察された侵害 (IOC) のインジケーター、その他の詳細が含まれます。

[Image: マネージド応答調査の概要のスクリーンショット。]

#### アクション

[ **アクション]** タブには、セキュリティエキスパートが推奨する応答アクションを含むタスク カードが表示されます。

Defender Experts MDR は現在、次のワンクリックマネージド応答アクションをサポートしています。

| **アクション** | **Description** |
| --- | --- |
| [デバイスの分離](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts##isolate-devices-from-the-network) | デバイスを分離します。これは、攻撃者がデバイスを制御し、データ流出や横移動などの追加のアクティビティを実行するのを防ぐのに役立ちます。 分離されたデバイスは、Microsoft Defender for Endpointに接続された状態を維持します。 |
| [隔離ファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts##stop-and-quarantine-files) | プロセスの実行を停止し、ファイルを検疫し、レジストリ キーなどの永続的なデータを削除します。 |
| [アプリの実行を制限する](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts##restrict-app-execution) | 悪意のある可能性のあるプログラムの実行を制限し、デバイスをロックして、それ以上の試行を防ぎます。 |
| [分離からの解放](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-devices-from-the-network) | デバイスの隔離を解除します。 |
| [アプリの制限を削除する](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#restrict-app-execution) | 分離解除を取り消します。 |
| [ユーザーを無効にする](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#supported-actions) | ID がネットワークと異なるエンドポイントにアクセスできないようにします。 |

これらのワンクリックアクションとは別に、手動で実行する必要があるセキュリティエキスパートからマネージド応答を受け取ることもできます。

Note

推奨されるマネージド応答アクションを実行する前に、自動調査と応答の構成がまだ対処されていないことを確認してください。 [Microsoft Defenderの自動調査と対応機能の詳細について説明](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)します。

**マネージド応答アクションを表示して実行するには、次の手順を実行します。**

1. アクション カードの矢印ボタンを選択して展開し、必要なアクションの詳細を確認します。

    [Image: デバイス prod サーバーを分離するためのマネージド応答アクションのスクリーンショット。]
2. ワンクリック応答アクションを含むカードの場合は、必要なアクションを選択します。 カードの**アクションの状態**は、アクションの結果に応じて **[進行中**] に変わり、[**失敗]** または **[完了]** に変わります。

    [Image: デバイス prod サーバーを分離するための進行中のマネージド応答アクションのスクリーンショット。]

Tip

また、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)でポータル内の応答アクションの状態を監視することもできます。 応答アクションが失敗した場合は、[ **デバイスの詳細の表示** ] ページからやり直すか、Defender Experts との [チャットを開始](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication#in-portal-chat) します。

1. 手動で実行する必要がある必要があるアクションを含むカードの場合 **は、[この操作を実行したら完了** しました] を選択し、表示される確認ダイアログ ボックスで [ **はい、完了** しました] を選択します。

    [Image: アクションの完了を確認するマネージド応答アクションのスクリーンショット。]
2. 必要なアクションをすぐに完了しない場合は、[ **スキップ**] を選択し、表示される確認ダイアログ ボックスで [ **はい] を選択し、このアクションをスキップ** します。

Important

アクション カードのボタンのいずれかが淡色表示されている場合は、アクションを実行するために必要なアクセス許可がないことを示している可能性があります。 適切なアクセス許可を持つMicrosoft Defender ポータルにサインインしていることを確認します。 ほとんどのマネージド応答アクションでは、少なくとも Security Operator アクセス権が必要です。 適切なアクセス許可を持っていてもこの問題が引き続き発生する場合は、[ **デバイスの詳細の表示]** に移動し、そこから手順を完了します。

### Graph APIを介してマネージド応答にアクセスする

[Microsoft Graph セキュリティ API](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview) を使用して、マネージド応答にアクセスできます。

次の表は、Defender ポータルのさまざまなマネージド応答の詳細と、対応する Graph セキュリティ API フィールドを示しています。

**[`incident`](https://graph.microsoft.com/beta/security/incidents) リソース タイプで:**

| Defender ポータル フィールド | Graph セキュリティ API フィールド | 説明 |
| --- | --- | --- |
| 調査の概要 | `description` | Defender Experts からの調査ノート。 |

**[`incidentTask`](https://graph.microsoft.com/beta/security/incidentTasks) リソース タイプで:**

| Defender ポータル フィールド | Graph セキュリティ API フィールド | 説明 |
| --- | --- | --- |
| アクションの状態 | `actionStatus` | 修復アクションの実行状態。 詳細については、「 [incidentTaskActionStatus 値](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incidenttask#incidenttaskactionstatus-values)」を参照してください。 |
| アクションの種類 | `actionType` | 実行する修復アクション。 詳細については、「 [incidentTaskActionType 値](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incidenttask#incidenttaskactiontype-values)」を参照してください。 |
| アクション説明 | `description` | 修復アクションの説明。 |
| 修復アクション | `responseAction` | 修復アクション。 |
| タスクのタイトル | `displayName` | タスクのタイトル。 |
| タスク ID | `id` | タスク用のグローバルに一意な識別子 (GUID)。 |
| タスク ソース | `source` | タスクの起点。 詳細については、「 [incidentTaskSource 値](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incidenttask#incidenttasksource-values)」を参照してください。 |
| タスクの状態 | `status` | 現在のタスクの状態。 このプロパティは、更新できる唯一のプロパティです。 詳細については、「 [incidentTaskStatus 値](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incidenttask#incidenttaskstatus-values)」を参照してください。 |
| 作成者 | `createdByDisplayName` | タスクを作成したエンティティの名前。 読み取り専用。 |
| 作成日時 | `createdDateTime` | タスクの作成時間。 読み取り専用。 |
| 最終更新元 | `lastModifiedByDisplayName` | タスクを最後に更新したエンティティの名前。 読み取り専用。 |
| 最終変更時刻 | `lastModifiedDateTime` | タスクの最終更新時刻。 読み取り専用。 |

Important

`incidentTask` リソースの種類は、Graph セキュリティ API のベータ 版でのみ使用できます。

API からのマネージド応答を使用するアプローチは、使用するダウンストリーム システムと特定の要件によって異なる場合があります。 次の手順は、作業を開始するのに役立つ基本的な実装です。

**Graph APIのインシデントから始まる**

1. Graph セキュリティ API からインシデントを取得します。
2. **status** が *awaitingAction*、または **assignedTo** が *Customer* であるインシデントを確認します。
3. 引き続き、そのようなインシデントの **incidentTasks** の読み取りを行います。
4. 管理された応答情報をダウンストリーム ツール (たとえば、ServiceNow) に同期します。

**Graph APIのアラートから始まる**

1. Graph セキュリティ API からアラートを取得します。
2. **assignedTo** が *顧客* であるアラートを確認します。
3. アラートに一覧表示されている **incidentId を** 確認して、対応するインシデントを検索します。
4. 引き続き、そのようなインシデントの **incidentTasks** の読み取りを行います。
5. 管理された応答情報をダウンストリーム ツール (たとえば、ServiceNow) に同期します。

### SIEM または ITSM アプリケーションで Defender Experts の調査を可視化する

Defender Experts MDR がインシデントを調査し、修復アクションを実行すると、すぐに使用できるアプリケーションを含む、セキュリティ情報およびイベント管理 (SIEM) および IT サービス管理 (ITSM) アプリケーションのインシデントに関する作業を確認できます。

#### Microsoft Sentinel

すぐに使用できるMicrosoft Defender データ コネクタをオンにすると、Microsoft Sentinelでインシデントの可視性が得られます。 [詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender)。

コネクタを有効にすると、Microsoft Defender の **状態**、**割り当て先**、**分類**、および **判定** フィールドに対して Defender Experts が行った更新は、Microsoft Sentinel の対応する **状態**、**所有者**、および **クローズ理由** フィールドに反映されます。

Note

Microsoft Defender で Defender Experts によって調査されたインシデントのステータスは、通常、*アクティブ* から *進行中*、*顧客の対応待ち* を経て *解決済み* へと推移します。一方、Microsoft Sentinel では、*新規* から *アクティブ*、*解決済み* の順に推移します。 Microsoft Defender の状態 ***顧客の対応待ち*** に相当するフィールドは Microsoft Sentinel にはありません。代わりに、Microsoft Sentinel ではインシデント内のタグとして表示されます。

次のセクションでは、調査の過程でMicrosoft Sentinelで専門家によって処理されたインシデントがどのように更新されるかについて説明します。

1. 当社のエキスパートが調査しているインシデントでは、**状態** が *アクティブ*、**所有者** が *Defender Experts* と表示されます。
2. エキスパートが*真陽性*として確認したインシデントは、Microsoft Defenderに投稿されたマネージド応答を持ち、**タグ***待機中の顧客アクション*と**所有者**が*顧客*として一覧表示されます。 Defender ポータルで指定されたマネージド応答を使用してインシデントに対処する必要があります。
3. エキスパートが *True Positive* として確認したインシデントで、Defender Experts によって実行されたすべての修復アクションにより、インシデントの状態が *[解決済* み] に更新され、 **所有者** が *[顧客*] として一覧表示されます。 Defender ポータルで指定されたマネージド応答を使用して、インシデントに対して完了したアクションを確認できます。
4. 専門家が調査を終了し、インシデントを *False Positive* または *Informational、Expected Activity* として閉じると、インシデントの **状態** が *解決*済みに更新され、 **所有者** は *未割り当て*に更新され、 **終了の理由** が提供されます。

    [Image: Microsoft Sentinel インシデントのスクリーンショット。]

#### その他のアプリケーション

Microsoft Sentinelの[Microsoft Defender API](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview) またはコネクタを使用して、SIEM または ITSM アプリケーション[でインシデントを](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors-reference)確認できます。

コネクタを構成した後、Defenderエキスパートによるインシデントの**状態**、**割り当て**先、**分類**、**および決定**の各フィールドをMicrosoft Defenderで更新すると、フィールド マッピングの実装方法に応じて、サードパーティの SIEM または ITSM アプリケーションと同期できます。 説明するには、[Microsoft Sentinelから ServiceNow に使用できるコネクタを](https://github.com/Azure/Azure-Sentinel/tree/master/Solutions/Servicenow/StoreApp)参照してください。

#### こちらも参照ください

- [Defender Experts MDR インシデント通知の理解と管理](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response#understanding-managed-response-notifications)
- [マネージド応答について](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response)
- [Defender Experts MDR レポートを使用してリアルタイムの可視性を取得する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-overview"} -->
## Microsoft Defender Experts MDRとは何ですか? - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview
- Service: defender-experts-for-xdr
- Article date: 2026-07-29
- Summary: Microsoft Defender Experts MDR Plan 1およびPlan 2がどのように管理された検出と対応を提供するかを学び、どのプランがあなたの環境に合ったかを見つけましょう。

**適用対象:**

- Microsoft Defender Experts MDRプラン1
- Microsoft Defender Experts MDRプラン2

Microsoft Defender Experts MDRは、管理型検出および対応サービスです。 Microsoftのセキュリティアナリストは、24時間体制でインシデントキューを管理し、インシデントのトリアージや調査を行い、対応を進めるかチームを指導します。 このサービスはセキュリティオペレーションセンター(SOC)を置き換えるのではなく補強するため、チームはアラート量に費やす時間を減らし、組織に影響を与える脅威により多くの時間を割くことができます。

Defender ExpertsのMDRは2つのプランで利用可能です。 Plan 1は、Microsoft Defenderワークロードに対して管理された検出と対応を提供します。 プラン2はプラン1のすべてを含み、専門家主導の検出、調査、対応、脅威ハンティングをMicrosoft Sentinelで収集する非Microsoftテレメトリーにも拡張します。

Important

Microsoft Defender Experts MDR は、他のMicrosoft Defender製品とは別に販売されています。 Defender Experts MDR をスタンドアロン オファリングとして購入することに関心をお持ちの Microsoft Defender のお客様は、[お客様向け関心フォーム](https://aka.ms/IWantDefenderExperts)に入力できます。

Defender Experts MDR は、**Microsoft Defender Experts スイート**の一部としても利用できます。 スイートに興味があるお客様は、[Defender Experts スイート サービス ページ](https://www.microsoft.com/security/services/)で詳細を確認し、[Microsoft セキュリティ チームに連絡して](https://info.microsoft.com/ww-landing-microsoft-defender-contact-me.html)フォローアップを受けることができます。

Note

Defenderエキスパートが提供するインシデント対応サービスは、Defender Experts サービス条件に基づき提供されます。

### どのプランがあなたに合っているか

両プランとも同じ専門家主導のサービスモデルを提供しています。 彼らは、テレメトリのトリアージや調査があなたのために行うDefender Expertsの分析に違いがあります。

- **Plan 1**は、Microsoft Defenderワークロードに対して管理された検出と対応を提供します。 主にMicrosoft Defender内で機能するセキュリティオペレーションセンターを持つ組織にとっては、この選択肢です。
- **プラン2は**プラン1のすべてを含み、Microsoft Sentinelで収集した選定された非Microsoftセキュリティテレメトリーにも同じ専門家主導のサービスを拡張します。 これは、Microsoft環境と非Microsoft環境の両方を可視化する必要がある組織向けに設計されています。 プラン2はMicrosoft Sentinelが必要です。

Tip

もしセキュリティ運用がMicrosoft Defenderに集中しているなら、まずプラン1から始めましょう。 もしMicrosoftエコシステム外のビジネスクリティカルシステム、例えば非Microsoftのファイアウォール、アイデンティティプロバイダー、クラウドプラットフォームからもセキュリティ信号を収集する場合、Plan 2はそのテレメトリを同じ専門家主導のマネージドサービスに統合します。

### Defender Experts MDRプラン1

プラン1はMicrosoft Defenderのテレメトリに焦点を当てています。 専門アナリストがMicrosoft Defenderのセキュリティ信号を使って脅威を検出し、インシデントキューを管理し、Microsoft Defenderワークロードのトリアージ、調査、対応ガイダンスを担当します。

プラン1には以下の機能が含まれています:

- **管理された検知と対応** – 専門アナリストがMicrosoft Defenderのインシデントキューを管理し、トリアージや調査を代理して行います。 彼らはあなたと協力して行動を起こしたり、対応を案内したりします。
- **積極的な脅威ハンティング** – [Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)は、チームの脅威ハンティング能力を拡張し、重大な脅威を優先的に処理するために組み込まれています。
- **Defender Expertsに質問** – Microsoft Defenderポータルで「[Ask Defender Experts](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts)」を選択して、特定のインシデントや国家の主体や攻撃ベクトルに関する通知に関する専門家のアドバイスを受け取ります。
- **ライブダッシュボードとレポート** – あなたのために行われた作業を透明でノイズのないビューと詳細な分析で得られます。
- **積極的なチェックイン** – サービス提供チームと定期的に面談し、体験を指導し、セキュリティ体制を改善しましょう。

プラン1は、以前Defender Experts for XDRとして提供されていたサービスで、後にDefender Experts for MDRに改名されました。 サービスは同じです。名前だけが変わった。

Note

セキュリティデリバリーエキスパート(SDX)は、あなたのDefender Experts MDRサービスが1500席以上のライセンス、クラウドワークロード、またはその両方に許可されている場合、プラン1に含まれています。

プラン1がカバーするMicrosoft Defender製品およびそれぞれに必要なライセンスについては、[サービスカバレッジの前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites#service-coverage-prerequisites)をご覧ください。

Note

サードパーティネットワークの信号強化は、2026年9月1日付のプラン1で廃止され、新たな有効化が終了します。 組織でエンリッチメントが有効であれば、補償は次の更新まで続き、更新時に終了します。 専門家主導のMicrosoft以外のテレメトリカバレッジはPlan 2を通じて提供されます。 詳細はDefender Experts MDRプラン2をご覧ください。

### Defender Experts MDRプラン2

プラン2はプラン1のすべてを含み、専門家主導の検出、調査、対応、脅威ハンティングをMicrosoft Sentinelで収集する非Microsoftテレメトリーにも拡張します。 Microsoft SentinelはPlan 2の前提条件です。

攻撃者はめったに一つの技術スタック内に留まることはありません。 調査はMicrosoftで保護されたエンドポイントから始まり、非Microsoftのアイデンティティプロバイダーを経由し、クラウドプラットフォームに到達し、Microsoft以外のファイアウォールでイベントを生成することがあります。 Microsoft Sentinelはそのテレメトリを収集・相関させるプラットフォームを提供し、Defender Expertsは専門家主導の調査と対応を提供します。

プラン1のすべてに加え、プラン2は以下の機能を追加します:

- **選定されたサードパーティテレメトリの検出と調査** – 専門アナリストがアラートを監視し、Microsoft DefenderワークロードおよびMicrosoft Sentinelのサポートされたサードパーティワークロードのインシデントをトリアージし調査します。
- **専門家が執筆したMicrosoft Sentinelコンテンツ** – Defender Expertsは、分析ルール、自動化ルール、セキュリティオーケストレーション、自動化、対応(SOAR)プレイブックを作成し、疑わしい活動を検出、トリアージ、対応し、ノイズを抑制する抑制を行います。 これには、アイデンティティ、エンドポイント、クラウド、ネットワーク、メールから信号を連鎖させて、単独のアラートではなくエンドツーエンドの攻撃シナリオを表面化する相関検出が含まれます。
- **サポートされたサードパーティ製品への対応ガイダン**ス – Microsoft Defenderワークロードに関しては、Defender Expertsが行動を起こすか、ガイド付き対応を提供します。 サポートされたサードパーティ製品については、Defender Expertsが対応措置についてのガイダンスを提供します。
- **Microsoft Sentinelの健康監視** – Defender Expertsは組み込みコネクタや展開するMicrosoft Sentinelコンテンツの健康状態を監視し、検出と監視を維持するために是正措置が必要だと通知します。
- **Microsoft Sentinelコスト最適化ガイダンス** – Defenderの専門家は、テレメトリの可視性を損なうことなく、リテンションポリシー、データソース選択、データ収集ルール、組み込みコネクタなどのコスト最適化策を評価・助言します。
- **専任のセキュリティデリバリー専門家** – Defender Expertsは、サービス全体の管理、環境発見の主導、エスカレーションの管理、定期的な報告やブリーフィングを行うセキュリティデリバリーの専門家を配置します。

Plan 2の報告は既存のDefender Expertsレポートを通じて提供され、Microsoft Defenderのデータに加えて第三者のハンティングや運用データも含まれます。

Plan 2はMicrosoft Sentinelのデータ上で動作するため、カバーしたいソースに対してMicrosoft Sentinel Workspaceとサポート設定が必要です。 これらの要件については、「[Defender Experts MDRの使用を始める前に](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites)」をご覧ください。

Note

Defender Experts MDRプラン2は最低1,500席のライセンス席を必要とし、Defender Experts MDRプラン1と同じ地域で利用可能です。 御社の利用可能状況については、Microsoft アカウントチームにお問い合わせください。

#### プラン2の第三者情報源カバレッジ

プラン1に含まれるMicrosoft Defenderの補償に加え、プラン2は以下の非Microsoftソースをカバーしています:

| Category | Source |
| --- | --- |
| アイデンティティ保護 | Okta |
| セキュリティのEmail | プルーフポイントTAP |
| クラウド インフラストラクチャのセキュリティ | AWS CloudTrail |
| クラウド インフラストラクチャのセキュリティ | AWS GuardDuty |
| ネットワークセキュリティとファイアウォール | パロアルト PAN-OS 次世代ファイアウォール |
| ネットワークセキュリティとファイアウォール | Cisco ASA/Meraki |
| ネットワークセキュリティとファイアウォール | Zscaler ZIA/ZPA |
| ネットワークセキュリティとファイアウォール | フォーティネット・フォーティゲート |

Defender Expertsは、新しい情報源の追加をケースごとに評価します。 範囲の変更は、入手可能な文書に反映されます。

### プラン1とプラン2の比較

この比較を使って、各プランが何をカバーしているのか、また両プランがどこで異なるのかを確認してください。

| 能力 | プラン 1 | プラン 2 |
| --- | --- | --- |
| **カバレッジ** |  |  |
| Microsoft Defenderのワークロード | Included | Included |
| Microsoft Sentinelを通じたサードパーティソース | 含まない | サポートされた情報源として含まれています |
| **マネージド操作** |  |  |
| アラートの監視 | Microsoft Defenderのワークロード | Microsoft Defenderワークロードおよびサポートされたサードパーティワークロード |
| インシデントのトリアージと調査 | Microsoft Defenderのワークロード | Microsoft Defenderワークロードおよびサポートされたサードパーティワークロード |
| マネージド応答 | Microsoft Defenderのワークロード:アクションかガイド付きレスポンスか | Microsoft Defenderのワークロード:アクションかガイド付き対応か。 サポートされたサードパーティワークロード:応答ガイダンス |
| プロアクティブな脅威ハンティング | Included | Included |
| Defender エキスパートに質問する | Included | Included |
| ライブダッシュボードとレポート | Included | Included |
| **Microsoft Sentinel** |  |  |
| Microsoft Sentinel required | No | あり |
| 専門家によるMicrosoft Sentinelコンテンツ | 含まない | Included |
| コネクタの健康状態監視およびチューニングガイダンス | 含まない | Included |
| コスト最適化ガイダンス | 含まない | Included |
| **サービス参加** |  |  |
| 入社手続き | Included | Included |
| 積極的なチェックイン | Included | Included |
| セキュリティデリバリーの専門家 | 資格のあるお客様へ | Included |

### サービス境界

サービスが何をしないかを知ることは、何をするのかを知ることと同じくらい重要です。

**プラン2はマネージドセキュリティ情報・イベント管理(SIEM)サービスではありません。** Defender Expertsは、あなたのMicrosoft Sentinel Workspace内のサポートされているデータおよびDefender Expertsが作成する検出コンテンツに基づいて動作します。 引き続きMicrosoft Sentinelの展開を所有しており、以下が含まれます:

- データコネクターの展開と保守。
- カスタムインジェスションパイプラインの構築と運用。
- 別のSIEMからのコンテンツ移行について。
- 自分で分析ルールやその他のコンテンツを作成・管理すること。
- データの品質管理、保持、権限管理、取り込みコスト。

**どちらのプランもMicrosoft Defender for Cloudワークロードはカバーしていません。** ストレージ、コンテナ、データベースなどのクラウドワークロードはどちらのプランにも含まれていません。 Microsoft Sentinelを通じたマルチクラウドテレメトリのプラン2カバレッジは、クラウドワークロード保護とは別です。 ハイブリッドおよびマルチクラウドサーバー向けのマネージド・ディステクション・レスポンスは、[Microsoft Defender Experts for Servers](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)を通じて別途利用可能です。

**どちらの計画もインシデント対応の任務ではありません。** Defender Experts MDRは、積極的な侵害に対するインシデント対応サービスを提供していません。 詳細については、[Microsoft Defender Experts Cybersecurity Incident Response](https://www.microsoft.com/security/business/microsoft-incident-response)をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-permissions"} -->
## Microsoft Defender Experts のアクセス許可のしくみ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions
- Service: defender-experts-for-xdr
- Article date: 2025-08-01
- Summary: 顧客の XDR テナントでのアクセス許可の構成

**適用対象:**

- [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

Microsoft Defenderエキスパートのインシデント調査では、エキスパートがテナントにアクセスする必要がある場合は、Just-In-Time および least privilege の原則に従って、適切なレベルのアクセスを適切なタイミングで提供します。 これらの要件を満たすには、Microsoft Entra IDで次の機能を使用して、Microsoft Defender Experts アクセス許可プラットフォームを構築しました。

- **きめ細かな委任された管理者特権 (GDAP)**: オンボーディングの一環として、GDAP 機能を使用し、弊社のエキスパートに適切なアクセス レベルを付与するために、お客様のテナントに対するサービス プロバイダーとして Microsoft Experts テナントをプロビジョニングします。 エキスパートに付与されるロールは、 [テナント間ロールの割り当てを](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/cross-tenant-access-overview) 使用して構成され、明示的に付与されたアクセス許可のみが付与されるようにします。
- **テナント間アクセス ポリシーのMicrosoft Entra**: エキスパートによるテナントへのアクセスに制限を適用するには、エキスパートとテナントの間でテナント間の信頼を確立する必要があります。 この信頼関係を有効にするために、オンボーディングの一環として、お客様のテナント内にクロステナント アクセス ポリシーを設定します。 これらのテナント間アクセス ポリシーは、中断を回避するために、読み取り専用アクセス許可で作成されます。
- **外部ユーザーの条件付きアクセス**: Microsoft では、強力な多要素認証 (MFA) で準拠しているデバイスを使用して、セキュリティで保護された環境からテナントへの専門家のアクセスを制限します。 テナント間アクセス ポリシーで構成された信頼設定を適用し、それ以外の場合はアクセスをブロックするために、テナントでこれらの条件付きアクセス ポリシーを構成します。
- **Just-in-time (JIT) アクセス**: お客様が当社のエキスパートによるお客様の環境へのアクセスを許可した後でも、ケース調査のための JIT アクセス許可に基づいてアクセスを制限しており、各ロールのアクセス期間も限定されています。 エキスパートは、まずアクセスを要求し、内部システムで承認を得て、テナントで適切な役割を果たす必要があります。 お客様が確認できるように、弊社のエキスパートによるお客様のテナントへのアクセスは Microsoft Entra のサインイン ログの一部として監査されます

### 顧客テナントでのアクセス許可の構成

エキスパートに付与するアクセス許可を選択すると、セキュリティ管理者以上のロールを使用してテナントに次のポリシーが作成されます。

- **Microsoft Experts をサービス プロバイダーとして構成** する – この設定を使用すると、エキスパートは外部コラボレーターとしてテナント環境にアクセスできます。そのため、アカウントを作成する必要はありません。
- **エキスパートのロールの割り当てを構成する** – この設定は、テナントでエキスパートが許可するロールを制御します。 オンボード プロセス中に適切なロールを選択します
- **MFA と準拠デバイスを使用してクロステナント アクセス設定を信頼設定として構成** する – この設定では、Microsoft Experts テナントの MFA とデバイスコンプライアンスに基づいて、顧客と Microsoft Experts テナント間の信頼関係を構成します。 このポリシーは、**Microsoft Entra ID**&gt;**External Identities**&gt;**Cross-tenant access Settings** の下にある、*Microsoft Experts* という名前で見つけることができます。
- **条件付きアクセス ポリシーを構成する** – これらのポリシーでは、MFA 検証を使用して Microsoft Experts のセキュリティで保護されたワークステーションからのみテナントにアクセスするようにエキスパートが制限されます。 2 つのポリシーは、名前付け規則 *Microsoft Security Experts-&lt;policy name&gt;-DO NOT DELETE* で構成されます。

これらのポリシーはオンボード プロセス中に構成され、手順を完了するには、関連する管理者がサインインしたままにする必要があります。 上記のポリシーが作成され、アクセス許可の設定が完了したと見なされると、セットアップが完了したことを示す通知が表示されます。

#### こちらも参照ください

[Microsoft Defenderエキスパートに関する重要な考慮事項](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-considerations)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-prerequisites"} -->
## Microsoft Defender Experts MDR サービスの使用を開始する前に - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites
- Service: defender-experts-for-xdr
- Article date: 2026-07-29
- Summary: Defender Experts マネージド サービスの使用を開始するには、次のライセンスの前提条件が必要です。

**適用対象:**

- [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)

この記事では、Microsoft Defender Experts MDR および Microsoft Defender Experts for Servers サービスを購入する前に、満たす必要がある主な前提条件と、知っておくべき重要な情報について説明します。

### ライセンスおよびサービスのオンボーディングの前提条件

Defender Experts MDR は、既存のDefender製品とは別のサービスです。 Defender Experts の資格を得て、このマネージド サービスの使用を開始できるようにするには、 [Microsoft 製品利用規約](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftDefenderExperts/EAEAS)のサービス要件を参照してください。

#### サービス提供範囲の前提条件

Defender Experts MDR は、次のMicrosoft Defender製品の任意の組み合わせでマネージド検出と応答を提供します。

- Microsoft Defender for Endpoint P2（エンドポイント保護ソフトウェア）
- Microsoft Defender for Office 365 P2
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Entra ID P2

Defender Experts の対象となるには、一覧に記載されている Microsoft Defender 製品のうち少なくとも 1 つ、または Microsoft Entra ID P2 のライセンスを取得し、アクティブ モードで展開する必要があります。

Microsoft Entra ID P1 はサービス適格性の要件ですが、ID ベースのサービス カバレッジを提供するには、Microsoft Entra ID P2 が必要です。 Entra ID P2 は、高度な ID 保護機能と、Defender Experts が ID ベースの脅威の検出と対応に依存する追加の ID テレメトリを提供します。

次の製品は、このサービスの対象外です。

- Microsoft Defender for IoT

#### 操作を開始するための前提条件

サービス操作を開始するには、ライセンスを付与し、これらの製品の少なくとも 1 つをアクティブ モードで展開する必要があります。 Defender for Endpoint などの一部の製品をアクティブ モードで構成しない場合でも、Defender Experts は環境内の他の適格な製品に対してカバレッジを提供できます。 ただし、応答の深さは異なる場合があります。 詳細については、「 製品の構成とサービスカバレッジ」を参照してください。

#### 製品構成とサービスカバレッジ

**Microsoft Defender Experts MDR**

Defender Experts MDR は、お客様がライセンスを取得し、お客様の環境に適切に展開している Microsoft Defender 製品全体にわたって、マネージド検出と対応を提供します。 すべての Defender 製品 (Defender for IoT を除く) をサービスに含めることができますが、カバレッジの深さは、各製品の構成方法によって異なる場合があります。

- **アクティブ モードで展開された製品は完全にカバーされます。** Defender エキスパートは、お客様に代わってこれらの製品に関連するインシデントを調査し、対応します。
- **パッシブ モードでデプロイされた製品は、Defender Experts によって操作できない場合があります。** このような場合、ガイド付き応答は引き続き提供される可能性がありますが、ユーザーに代わって修復アクションは実行されません。

Defender for Endpoint や Defender for Office 365 などの少なくとも 1 つの製品をアクティブ モードで展開していることを確認します。 このデプロイにより、Defender Experts は敵対者インザミドル (AiTM) などの高度な攻撃を含む、優先度の高い脅威に対して直接アクションを実行できます。

ネイティブ カバレッジを最大限に活用するには、完全なMicrosoft Defender スイートをデプロイし、対象となるすべての製品をアクティブ モードで有効にします。

Defender Experts MDR には、**Microsoft Defender for Endpoint for Server** ライセンスで Defender for Endpoint が導入されているサーバーも含まれます。 Defender Experts の対象では、サーバーは課金上、ユーザー アカウント 1 件として扱われます。 [特定のハードウェアとソフトウェアの要件の詳細を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)

#### Defender エキスパートに質問する

[Ask Defender Experts](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts) は、organizationに影響を与える複雑な脅威をより深く理解することを目的としています。 Microsoft Defender Experts サービスに含まれる製品に焦点を当てています。 [Defender Experts に問い合わせることができるサンプルの質問を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts#sample-questions-you-can-ask-from-defender-experts)。

サービスの組み込みの[Microsoft Defenderエキスパート ハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)の一環として、顧客には 10 個**の Ask Defender Experts** クレジットが割り当てられます。このクレジットは、各カレンダー 四半期の開始時に質問の送信に使用できます。 現在の四半期の未使用のクレジットは、次の四半期にロールアップされます。 1 四半期あたり最大 20 クレジットを使用できます。 未使用のクレジットはすべて、暦年の終わりまたはサブスクリプション期間の終わりまでに期限切れになります。どちらか早い方です。

[Microsoft の商用ライセンス条項の詳細については、こちらをご覧ください](https://www.microsoft.com/licensing/terms/productoffering/Microsoft365/MCA)。

### プラン2の前提条件

Defender Experts MDR Plan 2は、Microsoft Sentinelで収集したテレメトリーに基づいて動作するため、この記事の前述の要件に加え、オンボーディングの前提条件や基準も備えています。 これらの前提条件により、サービスはあなたがカバーしたい情報源を確実に検出し調査します。

プラン2には以下の条件が必要です:

- すべてのエンドポイントに展開された対応エンドポイント検出・応答(EDR)製品。
- すべてのユーザー向けにメールセキュリティおよび身元保護製品が展開されました。 基本的なアイデンティティとアクセス管理のソリューションでは不十分です。 これらの商品を持たない資産は、無担保資産とみなされます。
- 監視対象のクラウドまたはオンプレミスインフラに展開される、対応可能なクラウドネイティブアプリケーション保護プラットフォーム(CNAPP)またはクラウドワークロード保護プラットフォーム(CWPP)ソリューション。
- データは組み込みのMicrosoft Sentinelコネクタを通じて標準のMicrosoft Sentinelテーブルに取り込みます。
- 監視対象となるMicrosoft Sentinelワークスペースに対して、Defender Expertsに適切なアクセスが付与されました。
- Microsoft SentinelはMicrosoft Defenderポータルに接続されました。 詳細については、「[Microsoft Defender ポータルに Microsoft Sentinel を接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)」を参照してください。
- リアルタイムの検出と監視が必要なデータソースに対しては、90日間のLog Analytics保持期間を含むベースラインデータ構成。
- ユーザーおよびエンティティ行動分析(UEBA)がサポートされたデータソースに有効化されました。

プラン2がカバーするMicrosoft以外の情報源については、[プラン2のサードパーティソースカバレッジ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview#third-party-source-coverage-for-plan-2)を参照してください。

### アクセス要件

Defender Experts MDR と Defender Experts for Servers は、サービス機能に完全にアクセスするための特定のロールとアクセス許可を要求します。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-permissions)

### サービスの可用性とデータ保護

Defender Experts MDR と Defender Experts for Servers は、エンドポイント、電子メール、ID、クラウド アプリ、およびサーバー全体の脅威を事前に検出する拡張検出および対応サービスを管理します。 あなたの代わりに狩猟を実行するには、Microsoftの専門家があなたのMicrosoft Defender高度な狩猟データにアクセスする必要があります。 Defender Experts for Servers アドオン サービスがある場合は、[Defender ポータルでMicrosoft Defender for Cloudアラートとインシデントを](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-integration-365)確認する必要があります。 これらのサービスを購入すると、Microsoft エキスパートにこのデータへのアクセス許可が付与されます。

次のセクションでは、サービスのデータの使用状況、コンプライアンス、および可用性に関する追加情報を提供します。 データの評価と保護に対する Microsoft のコミットメントの詳細については、[セキュリティ センター](https://www.microsoft.com/trust-center/product-overview)を参照し、[**その他の製品とサービス**&gt;**管理されたセキュリティ サービス**&gt;**Microsoft Defenderエキスパート**] まで下にスクロールします。

#### データ収集、使用状況、保持

- 既存のDefenderサービスから検索に使用されたすべてのデータは、顧客の元のMicrosoft Defenderサービスストレージに引き続き保管されています。
- Defender Expertsレポートやその他の体験のために生成されたデータは、Defenderポータル上で顧客のMicrosoft Defenderサービスストレージに保存されます。
- Defender Experts MDR Plan 1 for Govの運用データ(ケースチケットやアナリストノートなど)は、米国地域のMicrosoftデータセンターで生成・保存され、GCCの顧客向けに提供されています。
- Defender Experts の MDR 運用データ (ケース チケットやアナリスト ノートなど) は、Defender データが欧州連合データ境界の対象となる顧客について、EU 地域の Microsoft データ センターで生成および保存されます。
- Defender ExpertsのMDR運用データ(ケースチケットやアナリストノートなど)は、Microsoft Defenderのサービスストレージ場所に関係なく、世界中のMicrosoftデータセンターで生成・保存されています。
- レポート データと運用データは、顧客のサブスクリプションの有効期限が切れた後、90 日以内に保持されます。 顧客がサブスクリプションを終了した場合、データは 30 日以内に削除されます。
- Microsoft の専門家は、Microsoft Defender の高度なハンティング テーブル内で[高度なハンティング ログ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)を調査します。 これらの表のデータは、有効にするDefenderサービスのセット(例:Defender for Endpoint、Defender for Office 365、Defender for Identity、Defender for Cloud Apps、Microsoft Entra ID)に依存します。 専門家は、脅威ハンティングと自動化に役立てるために、大量の社内脅威インテリジェンス データも活用します。

Note

Microsoft Defender for CloudはMicrosoft Defenderと統合されています。 この統合により、セキュリティ チームは Microsoft Defender ポータル内で Defender for Cloud のアラートとインシデントにアクセスできます。 Defender Experts for Servers サービスは Defender ポータルを介してデータにアクセスするため、このサービスには同じデータ収集、使用状況、保持ポリシーが適用されます。

#### セキュリティとコンプライアンス

Defender Experts MDR と Defender Experts for Servers を購入してオンボードすると、Microsoftエキスパートに高度なハンティング データへのアクセス許可が付与されます。

#### 在庫状況

Defender Experts MDRはMicrosoft 365およびOffice 365の国際対応に対応しています。 このサービスは、当社の商用パブリッククラウドで利用可能です。 さらに、Defender Experts MDR Plan 1 for Gov サービスは、FedRAMP 認可を必要としない GCC のお客様（多くの州政府および地方自治体（SLG）のお客様など）もご利用いただけます。 Defender Experts MDRは現時点で政府向けクラウド(GCC-H、国防総省などの顧客向け)およびソブリンクラウドでは利用できません。

#### Language

現在、このサービスは英語でのみ利用できます。

#### 次のステップ

- [Microsoft Defender Experts MDR の使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started)

#### こちらも参照ください

- [Defender Experts MDR サービスに関する一般的な情報](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq)

Tip

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-reports"} -->
## Microsoft Defender エキスパート レポート - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports
- Service: defender-experts-for-xdr
- Article date: 2025-10-31
- Summary: Defender Experts MDR には、エキスパート アナリストの明確な概要を提供する対話型のオンデマンド レポートが含まれています。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

Defender Experts レポートの手順については、この短いビデオをチェックしてください。

Microsoft Defender Experts サービスには、対話型のオンデマンド レポートが含まれており、エキスパート アナリストがユーザーに代わって行っている作業の明確な概要、インシデントの状況に関する集計情報、特定のインシデントに関する詳細が提供されます。 また、セキュリティ配信エキスパート (SDX) はレポートを使用して、毎月のビジネス レビュー中にサービスに関するより多くのコンテキストを提供します。

[Image: Defender Experts レポートの [レポートの概要] タブのスクリーンショット。]

このレポートは、当社の専門家がリアルタイムまたは特定の期間中に環境内で調査および解決したインシデントに関するより多くの分析情報を提供するように設計されています。 Microsoft Defender ポータルでレポートを表示するには、[**レポート]** に移動し、[**Defender Experts**&gt;**XDR レポート**] を選択します。 次の 2 つのセクションに分かれています。

- レポートの概要
- トレンド

### レポートの概要: 調査されたインシデントをすばやく理解する

[ **レポートの概要** ] タブには、過去 30 日間に環境内で解決されたインシデントの種類が表示され、運用の透明性が提供されます。 [ **結果の表示** ] でカスタムの日付範囲を選択して、特定の期間中のインシデントに関する詳細情報を取得することもできます。

#### 解決されたインシデント

レポートの概要の上部セクションには、解決されたインシデントの割合が表示されます。 レポートには、次の図も示されています。

- **調査されたインシデント** - 当社の対応範囲内でトリアージ、調査した、または現在調査中である、お客様のインシデント キュー内のアクティブな脅威やその他のインシデントの数。
- **[解決されたインシデント** ] - 調査されたインシデントの総数が閉じられました。
- **[直接解決済み** ] - 調査されたインシデントのうち、お客様に代わって直接終了したインシデントの数。
- **ヘルプを使用して解決済み** - 1 つ以上のマネージド応答タスクに対するアクションが原因で解決された調査済みインシデントの数。
- **サードパーティによって拡張済み** - サードパーティのネットワークシグナルで拡張されたインシデントの数。 このデータは、 [サード パーティのネットワーク エンリッチメント](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-third-party-enrichment)に登録されている場合に使用できます。

#### インシデントを解決するための平均時間

[ **インシデントを解決するための平均時間** ] セクションには、環境内のインシデントの調査と終了に専門家が費やした平均時間 (分) と、必要なマネージド応答アクションの実行に費やした平均時間の棒グラフが表示されます。

#### 重大度、カテゴリ、サービス ソース別のインシデント

**重大度別インシデント**、**カテゴリ別インシデント**、および**サービス ソース別インシデント**セクションでは、解決されたインシデントをそれぞれ重大度、攻撃手法、Microsoft セキュリティ サービス ソース別に分類します。 これらのセクションでは、環境内で検出される潜在的な攻撃エントリ ポイントと脅威の種類を特定し、その影響を評価し、それらを軽減および防止するための戦略を開発できます。 [ **選択したインシデントの表示** ] を選択して、各セクションで行った選択に基づいてインシデント キューのフィルター処理されたビューを取得します。

#### 最も影響を受けた資産

[ **最も影響を受けた資産** ] セクションには、選択した期間中にインシデントの数が最も多かった環境内のユーザーとデバイスが表示されます。 各資産が関与したインシデントの数を確認できます。 資産を選択して、その資産を含むインシデントに基づいてインシデント キューのフィルター処理されたビューを取得します。

#### MITRE 戦術によって解決されたインシデント

**[MITRE 戦術によって解決されたインシデント**] セクションには、調査されたインシデントの合計数と、関連する脅威戦術によって分類された真の陽性インシデントが解決されました。 これらの脅威戦術は [、MITRE ATT&CK 攻撃フレームワーク](https://attack.mitre.org/)に基づいており、対応する軽減アクションを計画できるように、各攻撃フェーズでインシデントが何を達成しようとしているかを視覚化するのに役立ちます。

既定では、このセクションでは、インシデントが関連付けられているかどうかに関係なく、すべての戦術カテゴリが表示されます。 関連するインシデントを含む戦術のみを表示するには、[ **すべての戦術を表示** ] ボタンをオフにします。

#### 重大度とカテゴリによって解決されるインシデント

[ **重大度とカテゴリ別に解決されたインシデント** ] セクションには、対応する重大度と脅威カテゴリによって分類された、解決されたインシデントの合計数を示す棒グラフが表示されます。

既定では、このセクションでは、解決されたすべてのインシデントの種類 (真陽性、誤検知、情報) のデータが表示されます。 [インシデントの種類の選択] ドロップダウン ボックスで対応するオプションを選択することで、これらの異なる **インシデントの種類** で結果をフィルター処理できます。

#### アクションを必要とするインシデント

[ **アクションが必要なインシデント** ] セクションには、エキスパートが調査したが、1 つ以上のマネージド対応タスクを通じてチームからさらにアクションが必要だったインシデントの数が表示されます。 完了したアクション、保留中、スキップ済み、または実行済みとしてマークされたが失敗したアクションの数が要約されます。 また、重大度に基づいてこれらのインシデントの横棒グラフも表示されます。

このセクションでは、インシデント タイトルの一覧とそれに対応する重大度、必要なアクションの数、およびこれらのアクションの状態を示すテーブルも表示します。 重大度とアクションの状態に応じてインシデントを並べ替えたりフィルター処理したりして、インシデントをより適切に管理できます。 インシデント タイトルを選択すると、対応するインシデント ページが開き、そこで必要なマネージド応答アクションを実行できます。

### 傾向: インシデント パターンと対応効率を確認して、情報に基づいた意思決定を行う

レポートの [ **傾向** ] タブには、インシデントの重大度、MITRE の戦術、脅威の種類に応じて視覚化された、過去 6 か月間の調査および解決されたインシデントの毎月の量が表示されます。 [傾向] セクションでは、Defender Experts が、1 か月ごとに重要な運用メトリックを表示することで、セキュリティ操作を大幅に改善している方法についての分析情報を提供します。

[Image: Defender Experts レポートの [傾向] タブのスクリーンショット。]

視覚化は、重大度 **別インシデント**、 **MITRE によるインシデント戦術**、および **分類別インシデント** セクションにそれぞれ表示されます。 セクションごとに、[インシデントの種類の選択] ドロップダウン ボックスで対応するオプションを選択することで、さまざまな **インシデントの種類** (真陽性、誤検知、情報) に従ってデータをフィルター処理できます。 重大度 **別インシデント** と **MITRE によるインシデントの戦術** セクションには、[ **選択したインシデントの表示** ] ボタンもあります。このボタンを選択すると、これらの各セクションで行った選択に基づいて、インシデント キューのフィルター処理されたビューを取得できます。

[ **傾向** ] タブには、 **マネージド応答タスクの完了と効率** ウィジェットもあります。これは、チームが毎月完了したマネージド応答タスクの毎月の量と、チームがそれらのタスクを完了するのにかかった中央値の時間を示します。 このウィジェットは、チームの応答の有効性と効率の急増を特定するのに役立ちます。これは、攻撃者が初期アクセスと横移動の間の時間を短縮し続けるにつれてますます重要になります。

[Image: Defender Experts レポートのマネージド応答タスクの完了と効率ウィジェットのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-scoped-coverage"} -->
## Microsoft Defender Experts MDR の対象範囲 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-scoped-coverage
- Service: defender-experts-for-xdr
- Article date: 2025-08-01
- Summary: Defender Experts の限定対象のカバレッジは、SOC のサポートが限られている組織内の特定の領域を対象とします。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- サーバーのMicrosoft Defenderエキスパート

Microsoft Defender Experts MDR では、セキュリティ オペレーション センター (SOC) のサポートが必要な組織のセクション (特定の地域、子会社、機能など) や、セキュリティ サポートが制限されている場合にのみ、Defender エキスパートを使用したいお客様に対して範囲範囲が提供されます。

Defender Experts がサポートを提供する特定のデバイスやユーザーのセットを定義できます。 定義されているデバイスとユーザーのセットに影響を与えるインシデントはスコープ内で考慮され、専門家は脅威を軽減するために必要な対応アクションを提供します。

範囲外のデバイスとユーザーは、Defender Experts ではサポートされません。 スコープ内の少なくとも 1 人のデバイスまたはユーザーが影響を受けるインシデントの一部である場合、スコープ外の資産について通知を受け取りますが、応答アクションやオファーガイダンスは実行されません。

### Defender エキスパートの対象範囲を使用する

定義済みのMicrosoft Defender for Endpointデバイス グループまたはMicrosoft Entra ID ユーザー グループをMicrosoft Defender ポータルで作成し、デバイスとユーザーをそれぞれ追加できます。 作成されたデバイスまたはユーザー グループに割り当てられる名前は次のようになります。

- **Defender\_Experts\_Scoped\_Coverage\_Devices**
- **Defender\_Experts\_Scoped\_Coverage\_Users**

[Image: Defender Experts スコープデバイスのスクリーンショット。]

[Image: Defender Experts のスコープ付きユーザーのスクリーンショット。]

これらのグループに追加するデバイスとユーザーは、このサービスのスコープ内にある資産のセットと見なされます。

Note

デバイスとユーザー グループを作成するには、 **セキュリティ管理者** のアクセス許可が必要です。 [エキスパートにアクセス許可を付与する方法について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#grant-permissions-to-our-experts)。

Tip

その配下のデバイスが対象範囲内と見なされるには、デバイス グループが最も高い優先順位である必要があります。 これは既知の製品制限です。

現時点では、サービスでは、これらの定義済みグループの名前を変更するためのサポートが提供されていないため、作成したデバイスまたはユーザー グループの名前を変更しないことをお勧めします。 また、入れ子になったグループはサポートされていません。 デバイスとユーザーは、作成されたグループに個別に追加する必要があります。

次のセクションでは、対象範囲に関してお客様または SOC チームが抱く可能性のある質問を一覧で示します。

1. **XDR サービスのどの点が、Defender Experts の適用範囲と引き続き一致していますか?**

    - このサービスでは、価格構造は変更されません。 引き続き、[E5](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites#licensing-and-service-onboarding-prerequisites) に基づく Defender Experts サービスと、対象ユーザー ベース向けの Microsoft Defender for Endpoint for Servers の料金を支払う必要があります。
    - このサービスは、個々の Microsoft Defender 製品やサービス（Microsoft Defender for Endpoint、Microsoft Defender for Office 365、Microsoft Defender for Cloud など）ごとにスコープ分けされていません。 つまり、スコープ範囲の最小ベースラインは引き続き E5 ライセンスです。
    - Defender Experts MDR のアナリストのアクセス許可に変更はありません。 Defender Experts アナリストは、スコープ付き資産だけでなく、テナント全体に引き続きアクセスできます。
2. **スコープ付き資産は後で変更できますか?**

    ニーズに基づいてスコープ付き資産を変更できます。 お客様が行った変更は、サービスで有効になるのに少し時間がかかる場合があることに注意してください。 変更の前後のインシデントに対するorganizationのビジネス リズムを考慮することをお勧めします。
3. **このサービスはどのような種類の応答アクションを提供しますか?**

    スコープ内の既存の応答アクションに変更はありません。 [詳細については、Microsoft Defender Experts MDR マネージド応答に関連する FAQ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq) を参照してください。

#### こちらも参照ください

- [Microsoft Defender Experts MDR サービスの使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)
- [Defender Experts MDR のインシデント更新を理解して管理する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-faq-managed-response#understanding-managed-response-notifications)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-start-using"} -->
## Microsoft Defender Experts サービスの使用方法 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-start-using
- Service: defender-experts-for-xdr
- Article date: 2026-06-16
- Summary: Defender Experts の通知とアクティビティを表示および実行できる、Microsoft Defenderのさまざまなポータル内エクスペリエンスについて説明します

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

Microsoft Defender Experts サービス[のオンボード手順と準備状況チェック](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started)を完了し、エキスパートが代理で包括的な対応作業を開始すると、修復手順が必要なインシデントに関する通知と、重要なインシデントに対する対象となる推奨事項が通知されます。 エキスパートまたはセキュリティ配信エキスパート (SDX) とのチャットを開始し、調査および解決されたインシデントの数に関するレポートを表示することもできます。

この記事では、前述の Defender Experts の通知やアクティビティなどを表示して実行できる、Microsoft Defenderのさまざまなポータル内エクスペリエンスについて説明します。 これらのエクスペリエンスを使用すると、専門家のアクティビティを可視化し、注意が必要なタスクへの明確なエントリ ポイントが提供されます。

### Microsoft DefenderポータルでMicrosoft Defenderエキスパートを見つける場所

Defender Experts アクティビティは、Microsoft Defender ポータルの次のセクションで表示および監視できます。

- ポータルのホームページのステータス カードとして
- ポータルのナビゲーション メニューで

[Image: Defender エキスパート エクスペリエンスが強調表示されているMicrosoft Defender ポータルのスクリーンショット。]

#### ホームページカードからDefenderエキスパートを探す

Defender ポータルのホーム ページの Defender Experts 状態カードは、上部にあります。 ポータルを開くとすぐに、専門家のアクティビティと注意が必要な項目の概要が表示されます。

既定では、この状態カードはホーム ページ バナーの直後の先頭行にあります。 環境の状態に応じて、次の情報が表示されます。

- オンボーディングと準備のための行動喚起
- カスタマー アクションを必要とするマネージド対応インシデント
- 応答を待機している可能性があるメッセージ
- Defender エキスパートが先月処理したインシデント
- 詳細については、「Defender エキスパートの概要ページを開くアクションの呼び出し」を参照してください。

#### [ナビゲーション] メニュー

Defender Experts サービスをサブスクライブすると、Defender ポータルのナビゲーション メニューに Defender **Experts** が個別のエントリとして表示されます。 この機能により、ポータル全体でサービスへの一貫性のある予測可能なアクセスが提供されます。

このナビゲーション メニューから、Defender Experts の概要ページに直接移動したり、エキスパートとのコミュニケーションをチェックしたりできます。

##### [概要] ページを開く

**[Defender Experts の概要]** ページには、Defender Experts のアクティビティ、状態、結果の統合ビューが表示されます。 これは、Defender Experts が何を行う必要があるかを簡単に理解し、ポータルの複数の領域に移動することなく、サービスの価値を観察するのに役立ちます。

[Image: Defender Experts の概要ページのスクリーンショット。]

Defenderエキスパートの概要ページの情報は、次の質問に回答するのに役立ちます。

- Defender Experts は今すぐ私に何をするよう求めていますか?
- Defender Experts は最近何を調査または捜索しましたか?

このページでは、次のような高信号情報が 1 か所にまとめられます。

- **アクションが必要な項目:** 顧客の入力または受信確認が必要なインシデントまたは結果の概要。
- **XDR の強調表示:** 最近の Defender エキスパートの調査、検出、または完了した作業とその結果。
- **ハンティングのハイライト:**注目すべき狩猟活動と結果のスナップショット。

##### Defender Experts のメッセージを表示する

Defender Experts のメッセージ ページでは、Ask Defender Experts を通じて送信したマネージド 応答チャットの会話や問い合わせを追跡できます。

[Image: Defender Experts メッセージ ページのスクリーンショット。]

メッセージ トピックを選択してサイド パネルを開き、会話と返信を読むことができます。 次のようないくつかのアクションを実行してメッセージを管理することもできます。

- メッセージの一覧を .CSV ファイルにエクスポートする
- メッセージを未読または開封済みとしてマークする
- 状態、提出者、および参照に従ってメッセージをグループ化する (インシデント ID など)
- 特定の期間のメッセージを表示する

### Defender Experts のポータル内エクスペリエンスの連携

ホーム ページ カード、ナビゲーション メニュー、概要ページは連携して、まとまりのあるユーザー エクスペリエンス フローを提供します。

1. Defender Experts は、ポータル ホームページの左側のナビゲーション メニューから検出されます。
2. Defender Experts の概要ページを開くには、ナビゲーション メニューから **[Defender Experts**&gt;**Overview** ] を選択します。
3. 概要ページから、特定のインシデント、調査、またはハンティング関連のエクスペリエンスをドリルダウンします。

このフローにより、摩擦が軽減され、管理されたハンティング アクティビティの可視性が向上し、Defender エキスパートの範囲と影響をより簡単に理解できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mdr-third-party-enrichment"} -->
## Microsoft Defender Experts MDR でのサードパーティのネットワークシグナルエンリッチメントとは - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-third-party-enrichment
- Service: defender-experts-for-xdr
- Article date: 2026-07-29
- Summary: このドキュメントでは、サードパーティのネットワーク信号を組み込むことで、Microsoft Defender Experts MDR サービスを強化する方法について説明します。

**適用対象:**

- [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- サーバーのMicrosoft Defenderエキスパート

Important

サードパーティネットワーク信号強化は、2026年9月1日付でMicrosoft Defender Experts MDR Plan 2に置き換えられ、新規イネーブルメントは終了しています。 組織でエンリッチメントが有効であれば、補償は次の更新まで続き、更新時に終了します。 Microsoft以外の情報源に関する専門家主導の報道については、[Defender Experts MDR Plan 2](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview#defender-experts-mdr-plan-2)についてMicrosoft アカウントチームにお問い合わせください。

Microsoft Defender Experts では、**情報拡充のために**Palo Alto Networks、Fortinet、Zscaler からのサードパーティ製ネットワーク シグナルを取り込むことができます。 これらのネットワーク信号を使用してMicrosoft Defenderインシデントを強化することで、セキュリティ アナリストは、攻撃のパスをより包括的に把握できるだけでなく、より迅速かつ徹底的な検出と対応を可能にするだけでなく、環境内の脅威をより包括的に把握することもできます。

このエンリッチメントには、次の利点があります。

- **統合された脅威検出:** 複数のシグナル ソースからのデータを関連付けて、複雑な脅威を特定します。
- **強化された調査:** 包括的なデータ分析を使用して、脅威に対するより深い分析情報を得ることができます。
- **応答の高速化:** さまざまなセキュリティ プラットフォーム間で応答アクションを自動化および合理化します。

Important

エンリッチメントカバレッジはネットワーク信号の使用のみを対象としており、第三者ネットワークソリューションによって生成されたインシデントやアラートのトリアージや調査は含まれません。

この機能は現在、特定のリージョンでのみサポートされています。 詳細については、このドキュメントの 「前提条件 」セクションを参照してください。

### Defender Experts アナリストがサードパーティのネットワーク データを使用して顧客テナントを監視する方法

Defender Experts チームは、脅威中心の手法を採用しており、攻撃対象領域全体の潜在的な脅威と、顧客の環境内の重要な資産を監視します。 調査とハンティングは、ID、電子メール、コラボレーション ツール、サービスとしてのソフトウェア (SaaS)、エンドポイント、クラウドとオンプレミスのサーバー/仮想マシン、およびデータにまたがる潜在的な悪意のあるアクティビティを警告する Defender インシデントから始まります。 これらのインシデントをサードパーティのネットワーク信号と Microsoft の比類のない膨大な量のグローバル脅威インテリジェンス データと組み合わせて、横移動、コマンド アンド コントロール (C2) アクティビティ、データ流出、およびその他の敵対者の中間攻撃を特定します。 これらのネットワーク信号を使用すると、エンドツーエンドの攻撃チェーンを包括的に表示し、調査とハンティングを迅速化し、より豊富な脅威の概要と対応に関する推奨事項をお客様に提供できます。

### サンプル シナリオ

**シナリオ:** Defender Experts MDR は、サードパーティのネットワーク信号を使用して、横移動と潜在的なデータ流出の試行を明らかにしました。

1. **検出:** Microsoft Defender for Identity は、 が異なるデバイスと IP アドレスを使用し、短時間のうちにインドとドイツからサインインしたように見えたため、`User A` アラートを生成しました。 このアクティビティでは、資格情報の侵害やセッションの乗っ取りの可能性が示唆されましたが、標準 ID とクラウド監視システム全体の初期レビューでは、明らかな侵害の兆候、クラウド アプリケーションへの異常なアクセス、受信トレイルールの変更、特権のエスカレーションは示されませんでした。
2. **相関：** サード パーティのネットワーク信号エンリッチメントにより、Defender Experts は Palo Alto Networks のファイアウォール ログを確認できました。これにより、承認されていないリモート アクセス ツールへのアクセス試行が明らかになります。 一方、Zscaler プロキシ データでは、クラウド アクセス セキュリティ ポリシーによって保護されていない従来のオンプレミス SharePoint サーバーとの暗号化された相互作用が強調表示されました。
3. **調査：** 調査の結果、攻撃者はドイツのマネージド iOS デバイスから認証されました。 トークンの再利用と構成ミスのあるモバイル デバイス管理コンプライアンス プロファイルを悪用し、デバイスが誤って信頼され、デバイス正常性チェックに合格し、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)を回避しました。 これにより、攻撃者は内部オンプレミスの SharePoint サーバーにアクセスすることができました。 このシナリオでは、サード パーティのプロキシ データとファイアウォール ログによって、横移動と流出試行の可能性の証拠が提供されました。
4. **応答：** Defender エキスパートは、悪意のあるアクセスを確認すると、ID、ネットワーク、デバイス ドメイン間で調整された応答を開始しました。 条件付きアクセスをより厳密に適用するために、アクティブ なトークン、影響を受けるデバイスの分離、強化されたモバイル ポリシー構成を取り消しました。

### エンリッチメントのためにサードパーティのネットワーク信号を取り込む

この機能は新規実現に閉ざされています。 すでに第三者ネットワークの信号強化が組織で有効になっている場合は、既存のカバレッジに関する質問は [セキュリティデリバリーエキスパートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication#collaborating-with-your-security-delivery-expert) 。

#### 前提条件

サード パーティのネットワーク信号エンリッチメントを有効にするには、Microsoft Sentinel インスタンスをMicrosoft Defenderにオンボードする必要があります。 [Microsoft SentinelとのDefender統合の詳細について説明](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)します。

Sentinel インスタンスには、次の設定と構成も必要です。

- データ インジェストが有効になっており、次のサポートされているネットワーク信号の少なくとも 1 つが取り込まれます。
    - Palo Alto Networks (PAN-OS ファイアウォール)
    - Zscaler (Zscaler インターネット アクセスと Zscaler プライベート アクセス)
    - Fortinet ファイアウォール
- Sentinel組み込みのデータ コネクタを使用して、サードパーティのネットワーク信号を *[CommonSecurityLog](https://learn.microsoft.com/ja-jp/azure/sentinel/data-source-schema-reference)* テーブルに取り込みます。
- Sentinel の一般データ収集とオプトインが有効になっています。 すべての Sentinel インスタンスで既定でオンになっていますが、オフになっている場合は、Azure portal で **Microsoft Sentinel**&gt;**Configuration**&gt;**Settings**&gt;**データをどのように使用しますか?** に移動してオンにしてください。
- [Azure Lighthouse](https://learn.microsoft.com/ja-jp/azure/lighthouse/overview) は、Defender Experts アナリストが顧客のSentinel インスタンスにアクセスできるようにテナントに構成されます。

この機能は現在、次のリージョンでのみサポートされています。

| Continent | 国/リージョン | Azure リージョン |
| --- | --- | --- |
| **北アメリカ** | **米国** | • 米国中部• 米国東部• 米国東部 2• 米国西部• 米国西部 2 |
| **Europe** |  | • 北ヨーロッパ• 西ヨーロッパ |
|  | **英国** | • 英国南部 |

詳細については、「[Microsoft Sentinelの地理的な可用性とデータ所在地」](https://learn.microsoft.com/ja-jp/azure/sentinel/geographical-availability-data-residency)を参照するか、Security Delivery Expert にお問い合わせください。

### よく寄せられる質問

**既存の Defender Experts ライセンスなしでサード パーティのネットワーク カバレッジをオプトインできますか?**

いいえ。サード パーティのネットワーク カバレッジを取得するには、既存のMicrosoft Defender ライセンスが必要です。

**ネットワークシグナルエンリッチメントのために取り込む必要があるサードパーティのデータの種類は何ですか?**

取り込むサード パーティ製ネットワーク信号を選択する場合は、次の方法をお勧めします。

- **価値の高いデータ型に焦点を当てます。** インジェスト コストを管理しながらエンリッチメント値を最大化するには、価値の高いデータ型に優先順位を付けることができます。 これには、トラフィック ログ、脅威ログ、Web セッション データ、認証ログが含まれます。 これらのデータ型はエンリッチメントでよく使用され、最も実用的な分析情報を提供します。 一般に、構成ログまたはシステムログはエンリッチメント用途では通常使用されないため、優先度を下げることができます。
- **製品コンポーネント別のスコープ:** サードパーティ ソリューション プロバイダーは多くの場合、複数の製品を提供するため、不要なデータ量を回避し、コストを管理するために、ユース ケースに関連する特定のコンポーネントにインジェストを調整することが重要です。 たとえば、Fortinet のお客様は、Web アプリケーションの脅威に焦点を当てる場合に、FortiWeb ログのみを取り込むよう選択できます。
- **段階的なフェーズ インジェスト:** 優先度の高いユース ケースに合わせたコア イベントの種類から始めて、必要に応じて展開します。 この方法を使用すると、有意義なエンリッチメントの価値を得ながら、コストをより適切に制御できます。

**サード パーティのデータに関する一般的なエンリッチメント シナリオは何ですか?**

最も一般的なエンリッチメント シナリオは次のとおりです。

- フィッシング詐欺の検出
- C2 またはマルウェアの追跡
- 異常なサインイン
- Microsoft Defender for Identity ケースの拡張
- 横移動のNetFlow追跡
- 行動ベースライン化のためのユーザーからIPへの正規化
- ランサムウェアなどのファイル ベースのイベント
- コンポーネント固有のテレメトリ (FortiWeb、FortiGate、FortiMail など)

**Defender Experts アナリストは、サードパーティのネットワーク製品によって生成されたアラートを調査しますか?**

ネットワーク信号強化の一環としては。 エンリッチメントカバレッジはネットワーク信号の使用のみを対象としており、第三者ネットワークソリューションによって生成されたインシデントやアラートのトリアージや調査は含まれません。 Defender ExpertsのMDRプラン2には、承認された第三者およびマルチクラウドソースのトリアージと調査が含まれています。 [Defender ExpertsのMDRプランについて詳しくご覧](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)ください。

Microsoft DefenderおよびMicrosoft Defender for Serversのインシデントに対して調査を開始します。 これらのインシデントとネットワーク信号を結合すると、脅威に関連するネットワーク アラートまたはイベントに関する徹底的な調査が行われます。 これらの関連するネットワーク信号を組み込むことで、より包括的な攻撃チェーンをお客様に提示することができます。

**サード パーティ製ネットワークシグナルエンリッチメントの価格は何ですか?**

顧客は、Microsoft Sentinelを通じたデータ インジェストに対して課金されます。 Defender Experts でネットワーク信号エンリッチメントを有効にするための追加料金はありません。

#### こちらも参照ください

- [Defender Experts MDR サービスの使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-start-using)
- [Microsoft Defender Experts MDR サービスの専門家とのコミュニケーション](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-mssp-guide"} -->
## Microsoft Defender Experts サービスの MSSP ガイド - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mssp-guide
- Service: defender-experts-for-xdr
- Article date: 2026-03-03
- Summary: Defender Experts サービスが、さまざまなシナリオで別のマネージド セキュリティ サービス プロバイダー (MSSP) と連携する方法について説明します。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)
- [Microsoft Defenderエキスパートハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)
- Microsoft Defender エキスパートによる追求 - サーバー

一部のMicrosoft Defenderエキスパートのお客様 (Microsoft Defender Experts Hunting または Microsoft Defender Experts MDR) は、別のマネージド セキュリティ サービス プロバイダー (MSSP) からのサービスを使用する場合もあります。 このサービスの組み合わせは、多くの場合、顧客のセキュリティ オペレーション センター (SOC) が完全に配置されていない場合、または MSSP パートナーが顧客に代わって他のセキュリティ製品やサービスを管理する場合に発生します。

この記事では、MSSP パートナーがさまざまな分野でMicrosoft Defenderエキスパートと連携する方法について説明します。 顧客をサポートする MSSP パートナーの場合は、Defender Experts のセキュリティ配信エキスパート (SDX) にお問い合わせください。

### Defender エキスパートによる追求 と連携する

次の表は、Defender Experts for Hunting と MSSP パートナーがさまざまなシナリオで担当する作業範囲と責任を示しています。

| **領域** | **Defender エキスパート** | **顧客のSOC（自社運用またはMSSP）** | **アクセスに関する注意事項** | **MSSP パートナー向けの注意事項** |
| --- | --- | --- | --- | --- |
| **オンボーディング** | *Defender Experts サービスを開始するためにオンボードは必要ありません。* | *Defender Experts サービスを開始するためにオンボードは必要ありませんが、オプションの手順として、MSSP パートナーを通知連絡先として追加できます。* | Microsoft Defender ポータルまたは Microsoft Graph APIで Defender Experts 機能に継続的にアクセスする場合:<br>- 読み取り専用アクセスには、少なくとも **セキュリティ閲覧者** ロールが必要です<br>- 読み取りおよび書き込みアクセスには、少なくとも **セキュリティ オペレーター** ロールが必要です<br><br> 通知連絡先を追加するには、顧客ユーザーにMicrosoft Entra IDの**グローバル管理者ロール**が必要です。 | パートナーは、Defender ポータルで Defender Experts 機能にアクセスすることも、[詳細な委任された管理者特権 (GDAP)](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-introduction) を使用してGraph APIすることもできます。 通知連絡先を追加できるのは、顧客ユーザーだけです。 |
| **狩猟** | プロアクティブおよびリアクティブなハントを実施し、Defender ポータルの **[レポート]** セクションにこれらのハントを投稿します。 これらの追求では、真陽性、偽陽性、および良性の脅威が明らかになります。 Defender エキスパートは、Defender ポータル インシデント キューで見つかった真の肯定的な脅威を追加します。 | 必要に応じて、ハンティングによって生成された真の陽性インシデントを確認して対応します。 | **Defender ポータル:** Defender Experts ハンティングによって生成された真陽性インシデントは、インシデント キュー内の `Microsoft Defender Experts` フィールドに  タグ付きで表示されます。 脅威に関する追加情報は、[ **エグゼクティブの概要**]、[ **推奨されるアクション** ]、[ **高度なハンティング クエリ** ] フィールドにも記載されています。**Graph API**: Defender Experts によるハンティングで生成された真陽性のインシデントは、`microsoftThreatExperts` フィールドに  タグが付いてインシデント キューに表示されます。 脅威に関する追加情報は、 **説明**、 **recommendedActions**、 **recommendedHuntingQueries** フィールドにも記載されています。 | パートナーは、Defender ポータルまたは GDAP を使用してGraph APIを確認して応答できます。 |
| **共同ハンティング** | Ask Defender Experts を通じて顧客またはパートナーから寄せられたハンティングに関する問い合わせに基づいて、事後対応型のハンティングを実施する | - Defender ポータルで Defender エキスパートに質問してハンティングの問い合わせを送信します。<br>- Defender Experts からのフォローアップを確認して対応します。 | このシナリオは、Defender ポータルでのみ使用できます。 | パートナーは、GDAP を介して Defender ポータルで顧客に代わって問い合わせを送信し、フォローアップに応答できます。 |
| **Reporting** | Defender Experts によって行われたマネージド脅威ハンティングに関する月次レポートを投稿する | レポートを確認します。 | このシナリオは、Defender ポータルでのみ使用できます。 | パートナーは、GDAP を使用して Defender ポータルで Defender エキスパート レポートを確認できます。 必要に応じてカスタム レポートを作成できます。 |

Important

Microsoft は、アクセス許可が最も少ないロールを使用することを推奨しています。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つ役割であり、既存の役割を使用できないときは緊急シナリオに限定する必要があります。

### Defender Experts MDR と連携する

次の表に、Defender Experts MDR および MSSP パートナーがさまざまなシナリオで持っている作業と責任の範囲を示します。

| **領域** | **Defender エキスパート** | **顧客のSOC（自社運用またはMSSP）** | **アクセスに関する注意事項** | **MSSP パートナー向けの注意事項** |
| --- | --- | --- | --- | --- |
| **オンボーディング** | オンボーディング会議を開始する | - テナントに Defender Experts ライセンスを適用します。<br>- **セキュリティ オペレーター**または**セキュリティ閲覧者**ロールを Defender Experts に委任します。<br>- デバイスとユーザーの例外 (存在する場合) を作成します。<br>- 必要に応じて構成とポリシーを更新します。<br>- 通知連絡先を追加し、Defender Experts でMicrosoft Teamsチャネルを設定します。 | Microsoft Defender ポータルまたは Microsoft Graph APIで Defender Experts 機能に継続的にアクセスする場合:<br>- 読み取り専用アクセスには、少なくとも **セキュリティ閲覧者** ロールが必要です<br>- 読み取りおよび書き込みアクセスには、少なくとも **セキュリティ オペレーター** ロールが必要です<br><br> オンボードの場合、顧客ユーザーにはMicrosoft Entra IDの**グローバル管理者ロール**が必要です。 顧客ユーザーには、Teams チャネルのセットアップ用のMicrosoft Teams ライセンスも必要です。 | パートナーは、Defender ポータルまたは GDAP を介してGraph API Defender Experts 機能にアクセスできます。 顧客ユーザーのみが、他のオンボード手順を実行できます。 |
| **狩猟** | プロアクティブおよびリアクティブなハントを実施し、Defender ポータルの **[レポート]** セクションにこれらのハントを投稿します。 これらの追求では、真陽性、偽陽性、および良性の脅威が明らかになります。 Defender エキスパートは、Defender ポータル インシデント キューで見つかった真の肯定的な脅威を追加します。 | 必要に応じて、ハンティングによって生成された真の陽性インシデントを確認して対応します。 | **Defender ポータル:** Defender Experts ハンティングによって生成された真陽性インシデントは、インシデント キュー内の `Microsoft Defender Experts` フィールドに  タグ付きで表示されます。 脅威に関する追加情報は、[ **エグゼクティブの概要**]、[ **推奨されるアクション** ]、[ **高度なハンティング クエリ** ] フィールドにも記載されています。**Graph API**: Defender Experts によるハンティングで生成された真陽性のインシデントは、`microsoftThreatExperts` フィールドに  タグが付いてインシデント キューに表示されます。 脅威に関する追加情報は、 **説明**、 **recommendedActions**、 **recommendedHuntingQueries** フィールドにも記載されています。 | パートナーは、Defender ポータルまたは GDAP を使用してGraph APIを確認して応答できます。 |
| **共同ハンティング** | Ask Defender Experts を通じて顧客またはパートナーから寄せられたハンティングに関する問い合わせに基づいて、事後対応型のハンティングを実施する | - Defender ポータルで Defender エキスパートに質問してハンティングの問い合わせを送信します。<br>- Defender Experts からのフォローアップを確認して対応します。 | このシナリオは、Defender ポータルでのみ使用できます。 | パートナーは、GDAP を介して Defender ポータルで顧客に代わって問い合わせを送信し、フォローアップに応答できます。 |
| **インシデントトリアージ** | Defender のキュー内の対象範囲内のインシデントを Defender Experts に割り当てます。 | *(アクションなし)* | スコープ内インシデントは、Defender ポータルと Graph API に表示され、`Defender Experts` フィールドでは  タグが付けられます。 | パートナーは、Defender ポータルの [割り当て先] フィールドまたは GDAP を使用してGraph APIをオンにすることで、Defender エキスパートのスコープ内にないインシデントを自分自身に**割り当**てることができます。 |
| **インシデントの調査** | - スコープ内のインシデントを調査し、インシデントの調査の概要を投稿します。<br>- 調査されたインシデントを真陽性、誤検知、または良性陽性の脅威として分類します。 | - インシデントの調査の概要を確認し、その分類を検証します。<br>- Teams チャットを使用して、追加のテナント コンテキストを Defender Experts と共有します。 | **Defender ポータル:** Defender エキスパートがインシデントの調査を開始すると、 **その [状態]** フィールドが `In Progress`に更新されます。 調査に関する追加情報は、[**マネージド応答**] ポップアップ パネルの **[調査の概要**] で確認できます。**Graph API:** Defender エキスパートがインシデントの調査を開始すると、その **[状態]** フィールドが **[進行中]** に更新されます。 調査に関する追加情報については、 **説明** フィールドを参照してください。 | パートナーは、Defender ポータルの [割り当て先] フィールドまたは GDAP を通じてGraph APIで [**割り当て先**] フィールドをオンにすることで、Defender エキスパートのスコープ内にないインシデントを調査できます。 |
| **インシデントの修復** | **Security オペレーター ロールが与えられた場合:** 修復アクションで応答します。**セキュリティ閲覧者ロールが与えられた場合、除外されたデバイスとユーザー、および API を介して実行できない修復アクションの場合:** Defender ポータルのインシデントの **マネージド応答** の詳細で、顧客 SOC の修復アクションを投稿します。 | 修復対応待ちのインシデントに対応して解決します。 | **Defender ポータル:** 修復アクションを待機しているインシデントの **[状態]** フィールドが `Awaiting Customer Action`に更新されます。 修復アクションに関する追加情報は、[**マネージド応答**] ポップアップ パネルの **[アクション**] セクションにあります。**Graph API:** 修復アクションを待機しているインシデントの **[状態]** フィールドが`Awaiting Customer Action`に更新されます。 修復アクションに関する追加情報は、 **incidentTasks** フィールドにあります。 | パートナーは、Defender ポータルまたは GDAP を介したGraph APIで、顧客に代わって修復アクションを待機しているインシデントに対処できます。 |
| **インシデント チャット** | 修復アクションに関する顧客またはパートナーの質問 (存在する場合) に応答します。 | **[マネージド応答**] ポップアップ パネルのチャットを通じた修復アクションに、Defender エキスパート (存在する場合) に質問を投稿します。 | このシナリオは、Defender ポータルでのみ使用できます。 ただし、通知とメッセージは Defender Experts Teams チャネルに同期されます。 | パートナーは、GDAP を介して Defender ポータルでチャットに参加できます。 |
| **Teams チャット** | - 修復アクションを待機しているインシデントに対する自動通知を投稿します。<br>- お問い合わせへの返信。 | - Teams チャネルに追加のメンバーを追加します。<br>- 通知を確認します。<br>- Defender Experts の質問 (ある場合) に回答します。<br>- 修復アクションに関する質問がある場合は、Defender エキスパートに質問を投稿します。 | 顧客テナント外のユーザーは、Entra ID B2B ゲストとして Teams チャネルに追加できます。 | パートナーは、顧客テナントにEntra ID B2B アカウントがある場合に、Teams チャネルに追加して通知とチャットを受け取ることができます。 |
| **メール通知** | 修復アクションを待機しているインシデントと、チャットや問い合わせの返信に関する自動通知を送信します。 | 追加のメール連絡先がある場合は追加します。 | 顧客テナント外のユーザーは、電子メールの連絡先として追加できます。 | パートナーの連絡先は、メール通知用に追加できます。 |
| **Reporting** | Defender Experts によって行われたマネージド脅威ハンティングに関する月次レポートを投稿する | レポートを確認します。 | このシナリオは、Defender ポータルでのみ使用できます。 | パートナーは、GDAP を使用して Defender ポータルで Defender エキスパート レポートを確認できます。 必要に応じてカスタム レポートを作成できます。 |
| **サービス レビュー** | 毎月のサービス レビューを実施します。 | 毎月のサービス レビュー会議に出席します。 フィードバックと機能要求がある場合は提供します。 | オンライン会議 | パートナーは、この会議には含まれません。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-overview"} -->
## Microsoft Defenderエキスパートの概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-overview
- Service: defender-experts-for-xdr
- Article date: 2026-07-27
- Summary: Defender Experts MDR、Defender Experts Hunting、Defender Experts for Servers、Defender Experts Threat Intelligence など、エキスパート主導のセキュリティ サービスの Microsoft Defender Experts スイートについて説明します。

Microsoft Defender Experts は、組織がサイバーセキュリティの脅威から防御し、サイバー回復性を構築し、セキュリティ運用を強化するのに役立つ、エキスパート主導のセキュリティ サービスのスイートです。 このスイートは、Microsoftのセキュリティの専門知識と脅威インテリジェンスと AI アクセラレータテクノロジを組み合わせることで、脅威を検出、捜索、対応し、環境に合わせたガイダンスを提供する熟練した専門家に直接アクセスできます。

スイートには、さまざまなセキュリティニーズに合わせて調整された次のサービスが用意されています。

| サービス | それが何をするか | ネットワーク範囲 |
| --- | --- | --- |
| Defender Experts MDR | マネージド拡張検出および対応 | Microsoft Defenderワークロードおよびサポートされたサードパーティソース(Microsoft Sentinel)を通じた |
| Defender エキスパートによるハンティング | プロアクティブな脅威ハンティング | エンドポイント、Microsoft 365、クラウド アプリ、ID、およびサーバー |
| サーバーのDefenderエキスパート | サーバーのマネージド検出と応答 | Defender for Cloud を介した Azure、AWS、GCP |
| Defender エキスパート脅威インテリジェンス | キュレーションされた脅威ブリーフィングとプロアクティブな脅威アラート | 業界、地域、環境 |
| Defenderエキスパートサイバーセキュリティインシデント対応 | インシデントの準備、対応、復旧 | Microsoft 365、Azure、Windows環境 |

Note

Defenderエキスパートが提供するインシデント対応サービスは、Defender Experts サービス条件に基づき提供されます。

### Defender エキスパート MDR

**Microsoft Defender Experts MDR** は、SOC に集中し、重要なインシデントに正確に対応するのに役立つ、マネージド拡張検出および対応サービスです。 Microsoft Defender for Endpoint、Microsoft Defender for Office 365、Microsoft Defender for Identity、Microsoft Defender for Cloud Apps、Microsoft Entra ID などの Microsoft Defender サービスを利用するお客様向けの補償を提供します。

このサービスは2つのプランで利用可能です。 プラン1はMicrosoft Defenderのワークロードをカバーします。 プラン2はプラン1のすべてを含み、専門家によるトリアージと調査をMicrosoft Sentinelを通じて取り込むサポートされたサードパーティソースまで拡張します。

主な機能:

- **重要なインシデントに焦点を当てる** – エキスパートはインシデントとアラートに優先順位を付け、アラートの疲労を軽減し、チームの SOC 効率を向上させます。
- **対応方法を管理** する – エキスパートは、インシデントに対応するための詳細で段階的で実用的なガイダンスを提供し、必要に応じてユーザーに代わって行動するオプションを提供します。
- **必要なときに専門知識にアクセス**する – 調査に関する支援を得るために、Defenderエキスパートにアクセスしてチームの能力を拡張します。
- **新たな脅威に先ん** じる – エキスパートは、比類のない脅威インテリジェンスと可視性によって情報を得て、環境内の新たな脅威を積極的に探します。

[Defender Experts MDR の詳細を確認する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)

### Defender エキスパート ハンティング

**Microsoft Defender Experts Hunting** は、堅牢な SOC を備えているものの、Microsoft Defender のデータを使用したプロアクティブな脅威ハンティングについて Microsoft による支援を必要とするお客様向けのサービスです。

次の 2 つのスタンドアロン オファリングを利用できます。

- **Defender Experts Hunting - XDR** – エンドポイントの枠を超え、エンドポイント、Microsoft 365、クラウド アプリケーション、ID 管理全体を対象にプロアクティブに脅威を探索します。
- **Defenderエキスパートハンティング - サーバー** - ハイブリッドおよびマルチクラウドサーバーのプロアクティブな脅威ハンティング。

主な機能:

- **脅威ハンティングと分析** – エキスパートは、高度な脅威を公開し、人間の敵対者に関連する悪意のあるアクティビティの範囲と影響を特定するために、より深く見ています。
- **Defenderエキスパート通知** – 通知は、スコープ、エントリ方法、修復手順に関する特定の情報を含むインシデントとしてMicrosoft Defenderに表示されます。
- **Defenderエキスパートに質問する** - 組織が直面する脅威に関する専門家のアドバイスをMicrosoft Defenderポータルで直接入手します。
- **脅威ハンターが鍛えたAI** – 専門家は、自らの知見を自動化ツールにフィードバックし、脅威の発見と優先順位付けを向上させます。
- **レポート** – 何が捜索され、何が見つかったかを要約した対話型レポート。

[詳細については、Defenderエキスパートハンティングを](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)参照してください。

### サーバーのDefenderエキスパート

**Microsoft Defender Experts for Servers** は、Microsoft Defender for Cloudによって保護されたオンプレミスおよびマルチクラウド サーバーに対してエキスパート主導のカバレッジを提供する、マネージド拡張検出および応答サービスです。 Microsoft Azure、アマゾン ウェブ サービス (AWS)、Google Cloud Platform (GCP) のサーバー インフラストラクチャについて説明します。

主な機能:

- **重要なインシデントに焦点を当てる** – エキスパートは、サーバー ワークロードに関連するインシデントとアラートに優先順位を付け、アラートの疲労を軽減し、SOC の効率を高めます。
- **対応方法を管理** する – エキスパートは、インシデントに対応するための実用的でステップ バイ ステップのガイダンスを提供し、ユーザーに代わって行動するオプションを提供します。
- **必要なときに専門知識にアクセス**する – 調査に関する支援を得るために、Defenderエキスパートにアクセスしてチームの能力を拡張します。
- **新たな脅威を先取り** する – エキスパートは、比類のない脅威インテリジェンスによって情報を得て、サーバー環境の新たな脅威を積極的に探します。

[サーバーのDefenderエキスパートの詳細を確認します](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)。

### Defender エキスパート脅威インテリジェンス

**Microsoft Defender Experts Threat Intelligence** は、継続的な脅威ブリーフィングとプロアクティブな脅威インテリジェンスを提供する、エキスパートが提供するサービスであり、組織に合わせて調整された継続的でコンテキストに応じた実用的な分析情報を提供します。 熟練した脅威インテリジェンスの専門家は、業界、地域、環境に合わせた精選されたインテリジェンスにシグナルをフィルター処理し、優先順位を付けます。そのため、チームは最も重要な事項と実行すべきアクションを把握します。

主な機能:

- **コンテキスト化された脅威インテリジェンス** – 専門家はノイズをカットして、組織にとって最も関連性の高いものを示し、環境、業界、地域、進化する脅威の状況にとってそれが何を意味するのかを説明します。
- **専門家が提供する実用的なインテリジェンス** – 指定された専門家は、データだけでなく、明確で実用的な推奨事項を提供するため、チームは最も重要なときに効果的に対応できます。
- **リーダーと防御者向けの分析情報** – エグゼクティブ対応の概要では、高度な意思決定がサポートされますが、MITRE で調整された戦術、手法、手順 (TCP) などの詳細な技術的な詳細は、ハンズオン セキュリティ操作をサポートします。
- **プロアクティブな脅威防御** – 進化する脅威を早期に可視化することで、チームはリスクを予測し、より早く行動するのに役立ちます。

インテリジェンスは、業界、地域、組織に合わせた毎月のブリーフィング、および早期の警告とピア脅威の分析情報を提供するプロアクティブな脅威アラートを通じて配信されます。 Microsoftのグローバル脅威インテリジェンスに基づいて構築されたこのサービスは、何千もの脅威アクターとキャンペーンを追跡して、環境に影響を与える前に脅威の開発を可視化します。

### Defenderエキスパートサイバーセキュリティインシデント対応

**Microsoft Defenderエキスパートサイバーセキュリティインシデント対応**は、組織がサイバーセキュリティインシデントに備え、対応し、復旧するのに役立つプロフェッショナルなサービスです。 インシデント ライフサイクル全体をプロアクティブサポートと事後対応型サポートの両方でカバーし、Microsoft 365、Azure、Windows環境に特化しています。

主な機能:

- **インシデントの前に準備する** – エキスパートは準備状況を評価し、セキュリティ体制を確認し、テーブルトップ演習と攻撃シミュレーションを通じてインシデント対応計画を構築または改善するのに役立ちます。
- **インシデントの発生時に対応** する – エキスパートは、インシデントのトリアージ、アクティブな脅威の封じ込めと調査、デジタルフォレンジックの実行、脅威の除去と重要なサービスの復元のための実践的な修復ガイダンスを提供します。
- **インシデント後の復旧** – エキスパートはインシデント後のレポートを提供し、教訓を得たワークショップを促進し、修復とフォローアップの脅威の監視をサポートして、再感染を防ぎます。

このサービスには別の契約が必要です。 ランサムウェアや国家の活動などの影響の大きい攻撃では、ダウンタイムを短縮し、損害を制限するのに役立ちます。

[詳細については、Microsoft Defenderエキスパートのサイバーセキュリティ インシデント対応に関するページを参照してください](https://www.microsoft.com/security/business/microsoft-incident-response)。

### 始め方

各Defenderエキスパートサービスは個別に販売されています。 作業を開始するには:

| サービス | 次のステップ |
| --- | --- |
| Defender エキスパート MDR | [お客様の関心フォームに記入](https://aka.ms/IWantDefenderExperts)するか、[Defender Experts Suite](https://www.microsoft.com/security/services/) について学習します |
| Defender エキスパート ハンティング | [お客様の関心事項フォームに入力してください](https://aka.ms/DEX4HuntingCustomerInterestForm) |
| サーバーのDefenderエキスパート | [Microsoft アカウント担当者にお問い合わせください](https://azure.microsoft.com/pricing/details/defender-for-cloud/) |
| Defender エキスパート脅威インテリジェンス | [Microsoft アカウント担当者にお問い合わせください](https://www.microsoft.com/security/business/services/) |
| Defenderエキスパートサイバーセキュリティインシデント対応 | [Microsoft アカウント担当者にお問い合わせください](https://www.microsoft.com/security/business/microsoft-incident-response) |

前提条件とセットアップ手順については、次の手順を実行します。

- [Defender Experts MDR の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites)
- [Defender Experts によるハンティングの前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-prerequisites)
- [Defender Experts for Servers の使用を開始する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-get-started)
<!-- /MSL-PAGE -->
