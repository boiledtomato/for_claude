# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Office 365 (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 40

---

<!-- MSL-PAGE {"url":"defender-office-365"} -->
## Microsoft Defender for Office 365 セキュリティ ドキュメント - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365
- Service: defender-office-365
- Article date: 2024-01-19
- Summary: メールとコラボレーション ツールをより適切に保護するための Defender for Office 365 の堅牢なセキュリティ ソリューションについて説明します。

メールとコラボレーション ツールをより適切に保護するための Defender for Office 365 の堅牢なセキュリティ ソリューションについて説明します。

### Microsoft Defender for Office 365

#### 概要

- [Microsoft Defender for Office 365 の概要](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)
- [すべてのクラウド メールボックスの組み込みセキュリティ機能の概要](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)
- [Defender for Office 365 の新機能](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new)

### Defender for Office 365の概要

#### 作業の開始

- [Defender for Office 365の概要](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide)
- [事前設定されたセキュリティ ポリシー Microsoft 365](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)
- [クラウド組織に推奨される電子メールとコラボレーションのセキュリティ設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)
- [Microsoft 365 の構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)

### Defender for Office 365 の評価

#### 攻略ガイド

- [Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)
- [Defender for Office 365 に移行する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365)

### 電子メール認証を構成する

#### 攻略ガイド

- [SPF を設定して、スプーフィングを防止する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)
- [DKIM を使用して、カスタム ドメインから送信される送信電子メールを検証する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)
- [DMARC を使用してメールを検証する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)
- [信頼できる ARC シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)

### 調査と対応

#### 攻略ガイド

- [Defender for Office 365 SecOps ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-guide)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/address-compromised-users-quickly"} -->
## 自動調査と対応で侵害されたユーザー アカウントに対処する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/address-compromised-users-quickly
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応機能を使用して、侵害されたユーザー アカウントを検出して対処するプロセスを高速化する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365プラン 2 のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)には、強力な[自動調査と対応](https://learn.microsoft.com/ja-jp/defender-office-365/air-about) (AIR) 機能が含まれています。 このような機能により、セキュリティ運用チームが脅威に対処する多くの時間と労力を節約できます。 この記事では、AIR 機能のファセットの 1 つである、侵害されたユーザー セキュリティ プレイブックについて説明します。

侵害されたユーザー セキュリティ プレイブックを使用すると、organizationのセキュリティ チームは次のことが可能になります。

- 侵害されたユーザー アカウントの検出を高速化します。
- アカウントが侵害された場合の侵害の範囲を制限する。そして
- 侵害されたユーザーに対して、より効果的かつ効率的に対応します。

### 侵害されたユーザーのアラートを確認する

ユーザー アカウントが侵害されると、非定型または異常な動作が発生します。 たとえば、フィッシングメッセージやスパム メッセージは、信頼されたユーザー アカウントから内部的に送信される場合があります。 Defender for Office 365では、Office 365内の電子メール パターンとコラボレーション アクティビティでこのような異常を検出できます。 Defender for Office 365がこれらの異常を検出すると、アラートがトリガーされ、脅威の軽減プロセスが開始されます。

### 侵害されたユーザーを調査して対応する

Defender for Office 365は、ユーザー アカウントが侵害されたことを示す兆候を検出すると、アラートをトリガーします。 場合によっては、そのユーザー アカウントはブロックされ、組織のセキュリティ運用チームによって問題が解決されるまで、それ以上の電子メール メッセージを送信できなくなります。 その他の場合は、自動調査が開始され、セキュリティ チームが実行する必要がある推奨アクションが発生する可能性があります。

重要

次のタスクを実行するには、適切なアクセス許可が必要です。 詳細については、「 [AIR 機能を使用するために必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#required-permissions-and-licensing-for-air)」を参照してください。

侵害されたユーザーを調査して対応するには、次の手順に従います。

- 制限付きユーザーの表示と調査
- 自動調査の詳細を表示する

この短いビデオでは、自動調査と応答 (AIR) と侵害されたユーザー アラートを使用して、Office 365のMicrosoft Defenderでユーザーの侵害を検出して対応する方法について説明します。

#### 制限付きユーザーの表示と確認

制限付きユーザーの一覧に移動するためのオプションがいくつかあります。 たとえば、Microsoft Defender ポータルで、**メールとコラボレーション**&gt;**確認**&gt;**制限付きユーザー** に移動できます。 次の手順では、 **アラート** ダッシュボードを使用したナビゲーションについて説明します。これは、トリガーされた可能性のあるさまざまな種類のアラートを表示する良い方法です。

1. https://security.microsoft.comでMicrosoft Defender ポータルを開き、[**インシデント] & アラート**&gt;**Alerts** に移動します。 または、**[アラート]** ページに直接移動するには、https://security.microsoft.com/alerts を使用します。
2. **アラート** ページで、期間と **メール送信を制限されたユーザー** という名前のポリシーで結果をフィルターします。

    [Image: 制限付きユーザー用にフィルター処理されたMicrosoft Defender ポータルの [アラート] ページ]
3. 名前をクリックしてエントリを選択すると、[メールの送信を **制限されたユーザー** ] ページが開き、詳細が表示され、確認できます。 [アラートの **管理** ] ボタンの横にある [ **その他のオプション** ] をクリックし、[ **制限付きユーザーの詳細の表示** ] を選択して [ **制限付きユーザー** ] ページに移動します。そこで、 [制限付きユーザーを解放](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users)できます。

[Image: [ユーザーがメールの送信を制限された] ページ]

#### 自動調査の詳細を表示する

自動調査が開始されると、その詳細と結果は、Microsoft Defender ポータルの**アクション センター**で確認できます。

自動調査の結果を表示する詳細な手順については、「 [調査の詳細を表示する」を](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)参照してください。

### 自動調査と対応に関する重要な考慮事項

侵害されたユーザーを調査して対応する場合は、次のガイダンスに留意してください。

- **アラートを常に把握しましょう**。 ご存知のように、侵害が検知されない状態が長引くほど、組織、顧客、パートナーに広範な影響やコストが生じる可能性は大きくなります。 脅威を軽減するには、特にユーザーのアカウントが侵害された場合に、早期検出とタイムリーな対応が重要です。
- **自動化は、セキュリティ運用チームを支援します**。 自動調査と対応機能により、侵害されたユーザーを早期に検出し、セキュリティ運用チームが脅威を修復するためのアクションを実行できます。 修復アクションの確認または承認については、「アクションの [確認と承認](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)」を参照してください。

### 関連するリソース

- [AIR 機能を使用するために必要なアクセス許可を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#required-permissions-and-licensing-for-air)
- [Office 365で悪意のあるメールを検索して調査する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email)
- [Microsoft Defender for Endpointの AIR について](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/automated-investigations)
- [Defender for Office 365のMicrosoft 365ロードマップ](https://www.microsoft.com/microsoft-365/roadmap?filters=Microsoft%20Defender%20for%20Office%20365)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/advanced-delivery-policy-configure"} -->
## Microsoft 以外のフィッシング シミュレーションと SecOps メールボックスへの電子メール配信の高度な配信ポリシーを構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、Microsoft 365 の高度な配信ポリシーを使用して、サポートされている特定のシナリオでフィルター処理すべきではないメッセージを特定する方法について説明します。 たとえば、Microsoft 以外のフィッシング シミュレーションや、セキュリティ操作 (SecOps) メールボックスに配信されるメッセージなどです。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

組織を[既定で安全な状態に保つ](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)ために、Microsoft 365 では、マルウェアまたは高確度フィッシングと識別されたメッセージに対する許可リスト登録やフィルターのバイパスは許可されません。 ただし、フィルター処理されていないメッセージの配信を必要とする特定のシナリオがあります。 例:

- **Microsoft 以外のフィッシング シミュレーション**: シミュレートされた攻撃は、実際の攻撃がorganizationに影響を与える前に、脆弱なユーザーを特定してトレーニングするのに役立ちます。
- **セキュリティ操作 (SecOps) メールボックス**: セキュリティ チームがフィルター処理されていないメッセージを収集および分析するために使用する専用メールボックス (良好と悪の両方)。

Microsoft 365の*高度な配信ポリシー*を使用して、Microsoft*以外のフィッシング シミュレーション、SecOps メールボックス、およびフィルター処理バイパスを必要とするその他のシナリオで*受信メッセージをフィルター処理しないようにします。 高度な配信ポリシーにより、Microsoft以外のフィッシング シミュレーションおよび SecOps メールボックス シナリオのメッセージで、次の結果が得られます。

- Microsoft 365 のフィルターは、これらのメッセージに対してアクションを実行しません。 マルウェア のフィルター処理は、SecOps メールボックスに対してのみバイパスされます。
- スパムとフィッシングに対する [0 時間の自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) では、これらのメッセージに対するアクションは実行されません。 マルウェアの ZAP は、SecOps メールボックスでのみバイパスされます。
- [Defender for Office 365の安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)は、クリック時にこれらのメッセージ内の指定された URL をブロックまたは爆発させるわけではありません。 URL は引き続きラップされますが、ブロックされません。
- [Defender for Office 365の安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)は、これらのメッセージの添付ファイルを爆発させるわけではありません。
- [既定のシステム アラート](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#default-alert-policies)は、非Microsoftフィッシング シミュレーションおよび SecOps メールボックス シナリオではトリガーされません。
- [Defender for Office 365 の AIR とクラスタリング](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)では、これらのメッセージは無視されます。
- 具体的には、Microsoft 以外のフィッシング シミュレーションの場合:
    - [管理送信](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)では、メッセージがフィッシング シミュレーション キャンペーンの一部であり、本当の脅威ではないという自動応答が生成されます。 アラートと AIR はトリガーされません。 管理者の申請エクスペリエンスでは、これらのメッセージがシミュレートされた脅威として表示されます。
    - [ユーザーが Outlook の組み込みの \[レポート\] ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)を使用してフィッシング シミュレーション メッセージを報告しても、システムはアラート、調査、またはインシデントを生成しません。 リンクまたはファイルは爆発しませんが、[**申請**] ページの [**ユーザーレポート**] タブにメッセージが表示されます。

高度な配信ポリシーによって識別されるメッセージはセキュリティ上の脅威ではありません。そのため、メッセージはシステムオーバーライドでマークされます。 管理者エクスペリエンスでは、高度な配信ポリシーによって識別されるメッセージが **、フィッシング シミュレーション** または **SecOps メールボックス** システムのオーバーライドとして表示されます。 管理者は **、フィッシング シミュレーション** と **SecOps メールボックス システムの** オーバーライド値を使用して、次のエクスペリエンスでメッセージをフィルター処理および分析できます。

- [Defender for Office 365 の脅威エクスプローラー (エクスプローラー) またはリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about): 管理者は**、システム オーバーライド ソース**でフィルター処理し、[**フィッシング シミュレーション**] または **[SecOps メールボックス**] を選択できます。
- [メール エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page): 管理者は、組織のポリシーによって許可されたメッセージが、**オーバーライド** セクションの **テナントのオーバーライド** で、**SecOps メールボックス** または **フィッシング シミュレーション** によるものであることを確認できます。
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report): 管理者は、ドロップダウン メニューで **システム オーバーライド別にデータを表示** を選択してフィルター処理し、フィッシング シミュレーションのシステム オーバーライドによって許可されたメッセージを表示できます。 SecOps メールボックス オーバーライドによって許可されたメッセージを表示するには、**理由別のグラフの内訳** ドロップダウン リストで **配信場所別のグラフの内訳** を選択できます。
- [Microsoft Defender for Endpointでの高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview): フィッシング シミュレーションと SecOps メールボックス システムのオーバーライドは、EmailEvents の OrgLevelPolicy 内のオプションです。
- [キャンペーン ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns): 管理**は、システムオーバーライド ソース**でフィルター処理し、**フィッシング シミュレーション**または **SecOps メールボックス**を選択できます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[詳細な配信**] ページに直接移動するには、https://security.microsoft.com/advanceddeliveryを使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) と [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *高度な配信ポリシーで構成された設定を作成、変更、または削除*するには、Email & collaboration RBAC の **Security Administrator** ロール グループのメンバーであり、かつ Exchange Online RBAC の **Organization Management** ロール グループのメンバーである必要があります。
        - *高度な配信ポリシーへの読み取り専用アクセス*: Email & collaboration RBAC における **グローバル閲覧者** または **セキュリティ閲覧者**ロール グループのメンバーであること。
            - Exchange Online RBAC の**表示専用組織管理**
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### Microsoft Defender ポータルを使用して、高度な配信ポリシーで SecOps メールボックスを構成する

次の手順を使用して、Microsoft Defender ポータルの高度な配信ポリシーに SecOps メールボックスを追加します。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ルール]** セクションの &gt; に移動し、**[メール & コラボレーション]**&gt;**[ポリシーとルール]**&gt;**[脅威ポリシー]** を選択します。 または、[ **詳細な配信** ] ページに直接移動するには、 https://security.microsoft.com/advanceddeliveryを使用します。

    [ **詳細な配信** ] ページで、[ **SecOps メールボックス** ] タブが選択されていることを確認します。
2. [**SecOps メールボックス**] タブで、ページの [**SecOps メールボックスが構成されていない**] 領域の [**追加]** ボタンを選択します。

    **[SecOps メールボックス**] タブに既存のエントリが既にある場合は、[**編集**] を選択します (**[追加**] ボタンは使用できません)。
3. 開いた **[SecOps メールボックスの追加]** ポップアップで、次のいずれかの手順を実行して、SecOps メールボックスとして指定する既存のExchange Online メールボックスを入力します。

    - ボックス内をクリックし、メールボックスの一覧が表示されたら、メールボックスを選択します。
    - ボックス内をクリックして、メールボックスの識別子 (名前、表示名、エイリアス、電子メール アドレス、アカウント名など) の入力を開始し、結果からメールボックス (表示名) を選択します。

        必要な回数だけこの手順を繰り返します。 配布グループは許可されません。

        既存の値を削除するには、値の横にある [  の削除] を選択します。
4. **[SecOps メールボックスの追加]** ポップアップが完了したら、[追加] を選択**します**。
5. **SecOps メールボックス上書きへの変更が保存されました** ポップアップの情報を確認し、その後、**閉じる** を選択します。

**[SecOps メールボックス**] タブに戻ると、構成した SecOps メールボックス エントリが一覧表示されます。

- [ **表示名** ] 列には、メールボックスの表示名が含まれます。
- **Email**列には、各エントリの電子メール アドレスが含まれています。
- エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

### Microsoft Defender ポータルを使用して、高度な配信ポリシーで SecOps メールボックスを変更または削除する

Microsoft Defender ポータルで SecOps メールボックスを変更または削除するには、次の手順に従います。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ルール]** セクションの &gt; に移動し、**[メール & コラボレーション]**&gt;**[ポリシーとルール]**&gt;**[脅威ポリシー]** を選択します。 または、[ **詳細な配信** ] ページに直接移動するには、 https://security.microsoft.com/advanceddeliveryを使用します。

    [ **詳細な配信** ] ページで、[ **SecOps メールボックス** ] タブが選択されていることを確認します。
2. **SecOps メールボックス** タブで、**編集** を選択します。
3. 「Microsoft Defender ポータルを使用して高度な配信ポリシー」セクションで **SecOps メールボックス**を構成する手順 3 で説明されているように、開いた SecOps メールボックスの編集ポップアップで、メールボックスを追加または削除します。

    すべてのメールボックスを削除するには、メールボックスが選択されなくなるまで、各値の横にある [削除]  選択します。
4. **SecOps メールボックスの編集**ポップアップが完了したら、[保存] を選択**します**。
5. **SecOps メールボックス上書きへの変更が保存されました** ポップアップの情報を確認し、その後、**閉じる** を選択します。

[ **SecOps メールボックス** ] タブに戻ると、構成した SecOps メールボックス エントリが表示されます。 すべてのエントリを削除した場合、一覧は空です。

### Microsoft Defender ポータルを使用して、高度な配信ポリシーで Microsoft 以外のフィッシング シミュレーションを構成する

Microsoft 以外のフィッシング シミュレーションを構成するには、次の情報を提供する必要があります。

- 少なくとも 1 つの**ドメイン**: メッセージの SMTP 送信で使用される MAIL FROM アドレス（`5321.MailFrom` アドレス、P1 送信者、またはエンベロープ送信者とも呼ばれます）のドメイン**または**フィッシング シミュレーション ベンダーによって指定された DKIM ドメイン。 国際化ドメイン名 (IDNA) の場合は、Punycode を使用します。
- 少なくとも 1 つの **送信 IP**。
- **電子メール以外の**フィッシング シミュレーション (メッセージのMicrosoft Teams、ドキュメントのWord、Excel スプレッドシートなど) の場合は、必要に応じて、クリック時に実際の脅威として扱われてはならないシミュレーション **URL を**特定できます。URL はブロックまたは爆発されず、URL クリック アラートや結果のインシデントは生成されません。 URL はクリック時にラップされますが、ブロックされません。

少なくとも 1 つの **ドメイン** と 1 つの **送信 IP** で一致する必要がありますが、値間の関連付けは維持されません。

MX レコードが Microsoft 365 を指していない場合、 `Authentication-results` ヘッダーの IP アドレスは、高度な配信ポリシーの IP アドレスと一致する必要があります。 IP アドレスが一致しない場合は、正しい IP アドレスが検出されるように [コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) を構成する必要がある場合があります。

注:

- 現在、IPv6 アドレスは PowerShell でのみサポートされています。 PowerShell を使用して高度な配信ポリシーでMicrosoft以外のフィッシング シミュレーションを構成するには、「PowerShell を使用してMicrosoft以外のフィッシング シミュレーションを構成する」を参照してください。
- コネクタの拡張フィルター処理は、次のインアンドアウト メール ルーティング シナリオの Microsoft 以外のフィッシング シミュレーションでは機能しません。

    インターネット &gt; Microsoft 365 &gt; オンプレミス環境または Microsoft 以外のセキュリティ サービス &gt; Microsoft 365 に戻る

    このシナリオについては、「イン [アンドアウト メール ルーティングによる統合](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-integrate-security-service#integration-via-in-and-out-mail-routing)」を参照してください。

    Microsoft 365 では、メッセージ ソースの真の IP アドレスを識別できません。 オンプレミスまたは Microsoft 以外の送信インフラストラクチャの IP アドレスを Microsoft 以外のフィッシング シミュレーションに追加して、この制限を回避しないでください。 これにより、Microsoft 以外のフィッシング シミュレーションで指定されたドメインを偽装するすべてのインターネット送信者のスパム フィルター処理が効果的にバイパスされます。
- 非Microsoftのフィッシングシミュレーションに対する高度な配信ポリシーでは、メッセージがトランスポートパイプラインを通過する必要があります。 ダイレクトインジェクションメールはトランスポートを回避するため、アドバンスドデリバリーポリシーは適用されません。
- 現時点では、Microsoft 以外のフィッシング シミュレーションの高度な配信ポリシーでは、同じorganization (`DIR:INT`) 内のシミュレーションはサポートされていません。特に、ハイブリッド メール フローで Microsoft 365 の前にExchange Server ゲートウェイを介して電子メールがルーティングされる場合。 この問題を回避するには、次のオプションがあります。

    - フィッシング シミュレーション メッセージを内部として認証しない専用の [受信コネクタ](https://learn.microsoft.com/ja-jp/exchange/mail-flow/connectors/receive-connectors#receive-connector-authentication-mechanisms) を作成します。
    - Exchange Server インフラストラクチャをバイパスし、メールを Microsoft 365 MX レコードに直接ルーティングするようにフィッシング シミュレーションを構成します (たとえば、`contoso-com.mail.protection.outlook.com`)。
    - 他のメール メッセージに影響を与えるため、[スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-create-anti-spam-policies)では、organization内メッセージ スキャンを [なし] に設定することはお勧めしません。
- [組み込みの保護プリセットのセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)またはカスタムの安全なリンク ポリシーを使用している場合は、[**URL を書き換えない]、SafeLinks API を使用したチェックのみを**有効にしている場合、クリック保護の時間は電子メールのフィッシング シミュレーション リンクをOutlook on the webの脅威として扱いません。Outlook for iOS および Android、Outlook for Windows v16.0.15317.10000 以降、Outlook for Macv16.74 (23061100) 以降。 以前のバージョンの Outlook を使用している場合は、カスタムの安全なリンク ポリシー **の [URL を書き換えないでください]、[SafeLinks API 経由でのみチェックを行う** ] 設定を無効にすることを検討してください。
- 安全なリンク ポリシーの [ **電子メールで次の URL を書き換えない]** セクションにフィッシング シミュレーション URL を追加すると、URL のクリックに対して不要なアラートが発生する可能性があります。 メール メッセージ内のフィッシング シミュレーション URL は、メール フロー中とクリック時の両方で自動的に許可されます。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ルール]** セクションの &gt; に移動し、**[メール & コラボレーション]**&gt;**[ポリシーとルール]**&gt;**[脅威ポリシー]** を選択します。 または、[ **詳細な配信** ] ページに直接移動するには、 https://security.microsoft.com/advanceddeliveryを使用します。

    [ **高度な配信** ] ページで、[ **フィッシング シミュレーション** ] タブを選択します。
2. [**フィッシング シミュレーション**] タブで、ページの [**サード パーティ製フィッシング シミュレーションが構成されていない**] 領域の [**追加]** ボタンを選択します。

    **[フィッシング シミュレーション**] タブに既存のエントリが既にある場合は、[**][編集**] を選択します (**[追加**] ボタンは使用できません)。
3. 開いた **[サード パーティ製フィッシング シミュレーションの追加]** ポップアップで、次の設定を構成します。

    - **ドメイン**: この設定を展開し、少なくとも 1 つのメール アドレス ドメインを入力します。 ボックス内をクリックし、値 (たとえば、contoso.com) を入力し、Enter キーを押すか、ボックスの下にある値を選択します。 必要な回数だけこの手順を繰り返します。 最大 50 個のエントリを追加できます。 次のいずれかの値を使用します。

        - メッセージの SMTP 送信で使用される `5321.MailFrom` アドレス ( **MAIL FROM** アドレス、P1 送信者、エンベロープ送信者とも呼ばれます) 内のドメイン。
        - フィッシング シミュレーション ベンダーによって指定された DKIM ドメイン。
    - **[送信 IP**]: この設定を展開し、有効な IPv4 アドレスを少なくとも 1 つ入力します。 ボックス内をクリックし、値を入力し、Enter キーを押すか、ボックスの下の値を選択します。 必要な回数だけこの手順を繰り返します。 最大 10 個のエントリを追加できます。 有効な値は次のとおりです。

        - 単一 IP: 192.168.1.1 など。
        - IP 範囲: たとえば、192.168.0.1-192.168.0.254 などです。
        - CIDR IP: たとえば、192.168.0.1/25。
    - **許可するシミュレーション URL**: この設定は、電子メール フィッシング シミュレーションのリンクには必要ありません。 この設定を使用して、必要に応じて、 **電子メール以外の** フィッシング シミュレーション (Teams メッセージ内または Office ドキュメント内のリンク) で、クリック時に実際の脅威として扱う必要のないリンクを特定します。

        この設定を展開し、ボックス内をクリックして値を入力し、Enter キーを押すか、ボックスの下に表示される値を選択して、URL エントリを追加します。 最大 30 個のエントリを追加できます。 URL 構文については、「 [テナント許可/ブロック リストの URL 構文」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure#url-syntax-for-the-tenant-allowblock-list)。

    既存のドメイン、IP、または URL の値を削除するには、値の横にある [  の削除] を選択します。

    次の例は、Microsoft以外のフィッシング シミュレーション メッセージからの認証ヘッダーの例を示しています。 ヘッダー値を調べて、高度な配信ポリシー構成に必要な送信 IP アドレス、MAIL FROM ドメイン、および DKIM ドメインを特定します。

    ```text
    Authentication-Results: spf=pass (sender IP is 172.17.17.7)
    smtp.mailfrom=contoso.com; dkim=pass (signature was verified)
    header.d=contoso-simulation.com; dmarc=pass action=none header.from=contoso-simulation.com;
    
    DKIM-Signature: v=1; a=rsa-sha256; c=relaxed/relaxed; d=contoso-simulation.com;
    s=selector1;
    h=From:Date:Subject:Message-ID:Content-Type:MIME-Version:X-MS-Exchange-SenderADCheck;
    bh=UErATeHehIIPIXPeUAfZWiKo0w2cSsOhb9XM9ulqTX0=;
    ```

    - 接続 IP アドレスは **172.17.17.7 です**。
    - MAIL FROM アドレス (`smtp.mailfrom`) 内のドメインが **contoso.com**。
    - DKIM ドメイン (`header.d`) が **contoso-simulation.com**。

    この例では、次のいずれかの組み合わせを使用して、Microsoft 以外のフィッシング シミュレーションを構成できます。

    **ドメイン**: contoso.com**送信元 IP**: 172.17.17.7

    **ドメイン**: contoso-simulation.com**送信元 IP**: 172.17.17.7
4. **[サード パーティ製フィッシング シミュレーションの追加]** ポップアップが完了したら、[追加] を選択**します**。
5. **フィッシング シミュレーションの変更に関する**ページの情報を確認して、保存したポップアップを上書きし、[**閉じる**] を選択します。

[ **フィッシング シミュレーション** ] タブに戻ると、構成した Microsoft 以外のフィッシング シミュレーション エントリが一覧表示されます。

- **[値]** 列には、ドメイン、IP アドレス、または URL エントリが含まれています。
- **[種類]** 列には、各エントリの [**送信 IP**]、[**ドメイン]**、または **[許可されたシミュレーション URL]** の値が含まれています。
- **[日付]** 列には、エントリが作成された日時が表示されます。
- エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

### Microsoft Defender ポータルを使用して、高度な配信ポリシーで Microsoft 以外のフィッシング シミュレーションを変更または削除する

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ルール]** セクションの &gt; に移動し、**[メール & コラボレーション]**&gt;**[ポリシーとルール]**&gt;**[脅威ポリシー]** を選択します。 または、[ **詳細な配信** ] ページに直接移動するには、 https://security.microsoft.com/advanceddeliveryを使用します。

    [ **高度な配信** ] ページで、[ **フィッシング シミュレーション** ] タブを選択します。
2. **フィッシング シミュレーション** タブで、**編集** を選択します。
3. 開いた**Microsoft 以外のフィッシング シミュレーションの編集**フライアウトで、**高度な配信ポリシーで Microsoft 以外のフィッシング シミュレーションを構成するために Microsoft Defender ポータルを使用する**セクションの手順 3 で説明されているように、**ドメイン**、送信元 IP、および シミュレーション URL のエントリを追加または削除します。

    すべてのエントリを削除するには、ドメイン、IP、または URL が選択されなくなるまで、各値の横にある [  の削除] を選択します。
4. **[Microsoft 以外のフィッシング シミュレーションの編集]** ポップアップが完了したら、[保存] を選択**します**。
5. **フィッシング シミュレーションの変更に関する**ページの情報を確認して、保存したポップアップを上書きし、[**閉じる**] を選択します。

[ **フィッシング シミュレーション** ] タブに戻ると、構成した Microsoft 以外のフィッシング シミュレーション エントリが表示されます。 すべてのエントリを削除した場合、一覧は空です。

### フィルター処理バイパスが必要なその他のシナリオ

高度な配信ポリシーが役立つMicrosoft以外のフィッシング シミュレーションと SecOps メールボックスに加えて、メッセージのフィルター処理をバイパスする必要があるシナリオもあります。

- **Microsoft 以外のフィルター**: ドメインの MX レコードがOffice 365を指*していない*場合 (メッセージは最初に他の場所にルーティングされます)、[既定ではセキュリティで保護](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)*されません*。 保護を追加する場合は、コネクタの拡張フィルター処理 ( *リストのスキップ*とも呼ばれます) を有効にする必要があります。 詳細については、「Exchange Onlineを[使用して Microsoft 以外のクラウド サービスを使用してメール フローを管理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-mail-flow-using-third-party-cloud)する」を参照してください。 コネクターの強化フィルタリングを望まない場合は、メールフロールール(トランスポートルール)を使って、非Microsoftフィルタリングサービスがすでに評価したメッセージのMicrosoftフィルタリングを回避してください。 詳細については、「 [メール フロー ルールを使用してメッセージ内の SCL を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)」を参照してください。
- **レビュー中の誤検知**: Microsoft に*管理者による申請*で報告した、不正なメッセージと誤って判定された正当なメッセージ（誤検知）については、それらのメッセージがまだ分析中であるため、[一時的に](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)許可するとよい場合があります。 すべてのオーバーライドと同様に、これらの手当は一時的なものであることを ***強くお勧めします*** 。

### 高度な配信ポリシーでの SecOps メールボックスの PowerShell 手順

PowerShell では、高度な配信ポリシーの SecOps メールボックスの基本的な要素は次のとおりです。

- **SecOps オーバーライド ポリシー**: **\*-SecOpsOverridePolicy** コマンドレットによって制御されます。
- **SecOps オーバーライド 規則**: **\*-ExoSecOpsOverrideRule** コマンドレットによって制御されます。

この動作の結果は次のとおりです。

- 最初にポリシーを作成してから、ルールが適用されるポリシーを識別するルールを作成します。
- PowerShell からポリシーを削除すると、対応するルールも削除されます。
- PowerShell からルールを削除しても、対応するポリシーは削除されません。 対応するポリシーを手動で削除する必要があります。

#### PowerShell を使用して SecOps メールボックスを構成する

PowerShell の高度な配信ポリシーでの SecOps メールボックスの構成は、次の 2 つの手順で行います。

1. SecOps オーバーライド ポリシーを作成します。
2. 規則が適用されるポリシーを指定する SecOps オーバーライド 規則を作成します。

##### 手順 1: PowerShell を使用して SecOps オーバーライド ポリシーを作成する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、SecOps のオーバーライド ポリシーを作成して、SecOps レビューのフィルター処理をバイパスするメッセージを持つメールボックスを指定します。

```powershell
New-SecOpsOverridePolicy -Name SecOpsOverridePolicy -SentTo <EmailAddress1>,<EmailAddress2>,...<EmailAddressN>
```

指定した Name 値に関係なく、ポリシー名は *SecOpsOverridePolicy* であるため、その値を使用することもできます。

この例では、SecOps メールボックス ポリシーを作成します。

```powershell
New-SecOpsOverridePolicy -Name SecOpsOverridePolicy -SentTo secops@contoso.com
```

構文とパラメーターの詳細については、「 [New-SecOpsOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-secopsoverridepolicy)」を参照してください。

##### 手順 2: PowerShell を使用して SecOps オーバーライド 規則を作成する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次のコマンドを実行します。

```powershell
New-ExoSecOpsOverrideRule -Name SecOpsOverrideRule -Policy SecOpsOverridePolicy
```

指定した Name 値に関係なく、ルール名は [sic] `_Exe:SecOpsOverrid:<GUID\>` されます。ここで、 &lt;GUID&gt; は一意の GUID 値です (たとえば、312c23cf-0377-4162-b93d-6548a9977efb9)。

構文とパラメーターの詳細については、「 [New-ExoSecOpsOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-ExoSecOpsOverrideRule)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド ポリシーを表示する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)、この例では、1 つだけの SecOps メールボックス ポリシーに関する詳細情報を返します。

```powershell
Get-SecOpsOverridePolicy
```

構文とパラメーターの詳細については、「 [Get-SecOpsOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-secopsoverridepolicy)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド ルールを表示する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、この例では SecOps オーバーライド 規則に関する詳細情報を返します。

```powershell
Get-ExoSecOpsOverrideRule
```

前のコマンドは 1 つのルールのみを返す必要がありますが、削除が保留中のルールも結果に含まれる可能性があります。

この例では、有効なルール (1 つ) と無効なルールを識別します。

```powershell
Get-ExoSecOpsOverrideRule | Format-Table Name,Mode
```

無効な規則を特定したら、「**PowerShell を使用して SecOps オーバーライド規則**を削除する」の説明に従って、Remove-ExoSecOpsOverrideRule コマンドレットを使用して削除できます。

構文とパラメーターの詳細については、「 [Get-ExoSecOpsOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-exosecopsoverriderule)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド ポリシーを変更する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、既存のオーバーライド ポリシーで SecOps メールボックスの電子メール アドレスを追加または削除します。

```powershell
Set-SecOpsOverridePolicy -Identity SecOpsOverridePolicy [-AddSentTo <EmailAddress1>,<EmailAddress2>,...<EmailAddressN>] [-RemoveSentTo <EmailAddress1>,<EmailAddress2>,...<EmailAddressN>]
```

次の使用例は、既存の SecOps オーバーライド ポリシー受信者リストに `secops2@contoso.com` を追加します。

```powershell
Set-SecOpsOverridePolicy -Identity SecOpsOverridePolicy -AddSentTo secops2@contoso.com
```

注:

関連付けられている有効な SecOps オーバーライド ルールが存在する場合は、ルール内のメール アドレスも更新されます。

構文とパラメーターの詳細については、「 [Set-SecOpsOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-secopsoverridepolicy)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド 規則を変更する

**Set-ExoSecOpsOverrideRule** コマンドレットでは、SecOps オーバーライド 規則のメール アドレスは変更されません。 SecOps オーバーライド 規則のメール アドレスを変更するには、 **Set-SecOpsOverridePolicy コマンドレットを** 使用します。

構文とパラメーターの詳細については、「 [Set-ExoSecOpsOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-exosecopsoverriderule)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド ポリシーを削除する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) では、この例では、SecOps メールボックスのフィルター処理バイパスが不要になったときに、SecOps メールボックス ポリシーと対応する規則を削除します。

```powershell
Remove-SecOpsOverridePolicy -Identity SecOpsOverridePolicy
```

構文とパラメーターの詳細については、「 [Remove-SecOpsOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-secopsoverridepolicy)」を参照してください。

#### PowerShell を使用して SecOps オーバーライド 規則を削除する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次のコマンドを使用します。

- SecOps オーバーライド ルールを削除します。

    ```powershell
    Get-ExoSecOpsOverrideRule | Remove-ExoSecOpsOverrideRule
    ```
- 指定した SecOps オーバーライド 規則を削除します。

    ```powershell
    Remove-ExoSecOpsOverrideRule -Identity "_Exe:SecOpsOverrid:312c23cf-0377-4162-b93d-6548a9977efb"
    ```

構文とパラメーターの詳細については、「 [Remove-ExoSecOpsOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-exosecopsoverriderule)」を参照してください。

### 高度な配信ポリシーでの Microsoft 以外のフィッシング シミュレーションの PowerShell 手順

PowerShell では、高度な配信ポリシーにおける Microsoft 以外のフィッシング シミュレーションの基本的な要素は次のとおりです。

- **フィッシング シミュレーションのオーバーライド ポリシー**: **\*-PhishSimOverridePolicy** コマンドレットによって制御されます。
- **フィッシング シミュレーションのオーバーライド ルール**: **\*-ExoPhishSimOverrideRule** コマンドレットによって制御されます。
- **許可された (ブロック解除された) フィッシング シミュレーション URL**: **\*-TenantAllowBlockListItems** コマンドレットによって制御されます。

注:

メール ベースのフィッシング シミュレーションのリンクには、URL の識別は必要ありません。 必要に応じて、電子 **メール以外の** フィッシング シミュレーション (Teams メッセージまたは Office ドキュメント内のリンク) で、クリック時に実際の脅威として扱う必要のないリンクを特定できます。

この動作の結果は次のとおりです。

- 最初にポリシーを作成してから、ルールが適用されるポリシーを識別するルールを作成します。
- ポリシーとルールの設定は個別に変更します。
- PowerShell からポリシーを削除すると、対応するルールも削除されます。
- PowerShell からルールを削除しても、対応するポリシーは削除されません。 対応するポリシーを手動で削除する必要があります。

#### PowerShell を使用して Microsoft 以外のフィッシング シミュレーションを構成する

PowerShell で Microsoft 以外のフィッシング シミュレーションを構成することは、複数ステップのプロセスです。

1. フィッシング シミュレーションのオーバーライド ポリシーを作成します。
2. 次を指定するフィッシング シミュレーションのオーバーライド ルールを作成します。
    - ルールが適用されるポリシー。
    - フィッシング シミュレーション メッセージのソース IPv4 または IPv6 アドレス。
3. 必要に応じて、電子 **メール以外** のフィッシング シミュレーション (Teams メッセージ内または Office ドキュメント内のリンク) で、クリック時に実際の脅威として扱うべきではないフィッシング シミュレーション URL を識別します。

##### 手順 1: PowerShell を使用してフィッシング シミュレーションのオーバーライド ポリシーを作成する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、この例ではフィッシング シミュレーションのオーバーライド ポリシーを作成します。

```powershell
New-PhishSimOverridePolicy -Name PhishSimOverridePolicy
```

指定した [名前] の値に関係なく、ポリシー名は *PhishSimOverridePolicy* であるため、その値を使用することもできます。

構文とパラメーターの詳細については、「 [New-PhishSimOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-phishsimoverridepolicy)」を参照してください。

##### 手順 2: PowerShell を使用してフィッシング シミュレーションのオーバーライド ルールを作成する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次の構文を使用します。

```powershell
New-ExoPhishSimOverrideRule -Name <ArbitraryTextValue> -Policy PhishSimOverridePolicy -Domains <Domain1>,<Domain2>,...<Domain10> -SenderIpRanges <IPAddressEntry1>,<IPAddressEntry2>,...<IPAddressEntry10>
```

指定した Name 値に関係なく、ルール名は [sic] `_Exe:PhishSimOverr:<GUID\>` されます。ここで、 &lt;GUID&gt; は一意の GUID 値です (たとえば、6fed4b63-3563-495d-a481-b24a311f8329)。

有効な IPv4 または IPv6 アドレス エントリは、次のいずれかの値です。

- 単一 IP: 192.168.1.1 など。
- IP 範囲: たとえば、192.168.0.1-192.168.0.254 などです。
- CIDR IP: たとえば、192.168.0.1/25。

この例では、指定した設定でフィッシング シミュレーションのオーバーライド ルールを作成します。

```powershell
New-ExoPhishSimOverrideRule -Policy PhishSimOverridePolicy -Domains fabrikam.com,wingtiptoys.com -SenderIpRanges 192.168.1.55
```

構文とパラメーターの詳細については、「 [New-ExoPhishSimOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-exophishsimoverriderule)」を参照してください。

##### 手順 3: (省略可能) PowerShell を使用して、許可するフィッシング シミュレーション URL を特定する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次の構文を使用します。

```powershell
New-TenantAllowBlockListItems -Allow -ListType Url -ListSubType AdvancedDelivery -Entries "<URL1>","<URL2>",..."<URL10>" <[-NoExpiration] | [-ExpirationDate <DateTime>]>
```

URL 構文の詳細については、「[テナント許可/ブロック リストの URL 構文」を](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure#url-syntax-for-the-tenant-allowblock-list)参照してください。

次の使用例は、指定された Microsoft 以外のフィッシング シミュレーション URL の URL 許可エントリを、有効期限なしで追加します。

```powershell
New-TenantAllowBlockListItems -Allow -ListType Url -ListSubType AdvancedDelivery -Entries *.fabrikam.com -NoExpiration
```

構文とパラメーターの詳細については、「 [New-TenantAllowBlockListItems](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-tenantallowblocklistitems)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ポリシーを表示する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、この例では、1 つだけのフィッシング シミュレーションオーバーライド ポリシーに関する詳細情報を返します。

```powershell
Get-PhishSimOverridePolicy
```

構文とパラメーターの詳細については、「 [Get-PhishSimOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-phishsimoverridepolicy)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ルールを表示する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)) では、この例ではフィッシング シミュレーションのオーバーライド ルールに関する詳細情報を返します。

```powershell
Get-ExoPhishSimOverrideRule
```

前のコマンドは 1 つのルールのみを返す必要がありますが、削除が保留中のルールも結果に含まれる可能性があります。

この例では、有効なルール (1 つ) と無効なルールを識別します。

```powershell
Get-ExoPhishSimOverrideRule | Format-Table Name,Mode
```

無効なルールを特定したら、「**PowerShell を使用してフィッシング シミュレーションオーバーライドルールを削除**する」の説明に従って、Remove-ExoPhishSimOverrideRule コマンドレットを使用してそれらを削除できます。

構文とパラメーターの詳細については、「 [Get-ExoPhishSimOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-exophishsimoverriderule)」を参照してください。

#### PowerShell を使用して、許可されているフィッシング シミュレーション URL エントリを表示する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、高度な配信フィッシング シミュレーション用に構成されている現在の URL 許可エントリを一覧表示して、変更または削除する項目を確認または特定できるようにします。

```powershell
Get-TenantAllowBlockListItems -ListType Url -ListSubType AdvancedDelivery
```

構文とパラメーターの詳細については、「 [Get-TenantAllowBlockListItems](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-tenantallowblocklistitems)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ポリシーを変更する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、既存のフィッシング シミュレーション オーバーライド ポリシーのコメントまたは有効な状態を更新します。

```powershell
Set-PhishSimOverridePolicy -Identity PhishSimOverridePolicy [-Comment "<DescriptiveText>"] [-Enabled <$true | $false>]
```

この例では、フィッシング シミュレーションのオーバーライド ポリシーを無効にします。

```powershell
Set-PhishSimOverridePolicy -Identity PhishSimOverridePolicy -Enabled $false
```

構文とパラメーターの詳細については、「 [Set-PhishSimOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-phishsimoverridepolicy)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ルールを変更する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、既存のフィッシング シミュレーションオーバーライドルールの送信者ドメインと IP アドレス範囲を追加または削除します。 パイプライン フォームを使用して **、Get-ExoPhishSimOverrideRule** によって取得されたルールを更新します。

```powershell
Get-ExoPhishSimOverrideRule | Set-ExoPhishSimOverrideRule [-Comment "<DescriptiveText>"] [-AddSenderDomainIs <DomainEntry1>,<DomainEntry2>,...<DomainEntryN>] [-RemoveSenderDomainIs <DomainEntry1>,<DomainEntry2>,...<DomainEntryN>] [-AddSenderIpRanges <IPAddressEntry1>,<IPAddressEntry2>,...<IPAddressEntryN>] [-RemoveSenderIpRanges <IPAddressEntry1>,<IPAddressEntry2>,...<IPAddressEntryN>]
```

または、特定のフィッシング シミュレーションのオーバーライド ルールを ID 値で更新することもできます。

```powershell
Set-ExoPhishSimOverrideRule -Identity <PhishSimOverrideRuleIdentity> [-Comment "<DescriptiveText>"] [-AddSenderDomainIs <DomainEntry1>,<DomainEntry2>,...<DomainEntryN>] [-RemoveSenderDomainIs <DomainEntry1>,<DomainEntry2>,...<DomainEntryN>] [-AddSenderIpRanges <IPAddressEntry1>,<IPAddressEntry2>,...<IPAddressEntryN>] [-RemoveSenderIpRanges <IPAddressEntry1>,<IPAddressEntry2>,...<IPAddressEntryN>]
```

**Get-ExoPhishSimOverrideRule** コマンドレットを使用して、&lt;PhishSimOverrideRuleIdentity&gt; パラメーターに使用するルール ID 値を検索します。 規則の名前は、 `_Exe:PhishSimOverr:<GUID\>` [sic] を使用します。ここで、 &lt;GUID&gt; は一意の GUID 値です (たとえば、6fed4b63-3563-495d-a481-b24a311f8329)。

この例では、ドメイン blueyonderairlines.com を追加し、IP アドレス 192.168.1.55 を削除することで、既存のフィッシング シミュレーションオーバーライド ルールを更新します。 これらの変更は、ルール内の他の既存のエントリには影響しません。

```powershell
Get-ExoPhishSimOverrideRule| Set-ExoPhishSimOverrideRule -AddSenderDomainIs blueyonderairlines.com -RemoveSenderIpRanges 192.168.1.55
```

構文とパラメーターの詳細については、「 [Set-ExoPhishSimOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-exophishsimoverriderule)」を参照してください。

#### PowerShell を使用して、許可されるフィッシング シミュレーション URL エントリを変更する

URL 値を直接変更することはできません。 既存の URL エントリを削除 し、 新しい URL エントリを追加できます。

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、許可されているフィッシング シミュレーション URL エントリの他のプロパティ (有効期限やコメントなど) を変更するには、次の構文を使用します。

```powershell
Set-TenantAllowBlockListItems <-Entries "<URL1>","<URL2>",..."<URLN>" | -Ids <Identity> -ListType URL -ListSubType AdvancedDelivery <[-NoExpiration] | [-ExpirationDate <DateTime>]> [-Notes <String>]
```

変更するエントリは、その URL 値 ( *Entries* パラメーター) または **Get-TenantAllowBlockListItems** コマンドレット ( *Ids* パラメーター) の出力からの ID 値によって識別します。

次の使用例は、許可されている既存のフィッシング シミュレーション URL エントリの有効期限を変更します。

```powershell
Set-TenantAllowBlockListItems -ListType Url -ListSubType AdvancedDelivery -Entries "*.fabrikam.com" -ExpirationDate 9/11/2021
```

構文とパラメーターの詳細については、「 [Set-TenantAllowBlockListItems](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-tenantallowblocklistitems)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ポリシーを削除する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、この例ではフィッシング シミュレーションのオーバーライド ポリシーと対応するルールを削除します。

```powershell
Remove-PhishSimOverridePolicy -Identity PhishSimOverridePolicy
```

構文とパラメーターの詳細については、「 [Remove-PhishSimOverridePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-phishsimoverridepolicy)」を参照してください。

#### PowerShell を使用してフィッシング シミュレーションのオーバーライド ルールを削除する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次のコマンドを使用します。

- フィッシング シミュレーションのオーバーライド ルールを削除します。

    ```powershell
    Get-ExoPhishSimOverrideRule | Remove-ExoPhishSimOverrideRule
    ```
- 指定したフィッシング シミュレーションのオーバーライド ルールを削除します。

    ```powershell
    Remove-ExoSPhishSimOverrideRule -Identity "_Exe:PhishSimOverr:6fed4b63-3563-495d-a481-b24a311f8329"
    ```

構文とパラメーターの詳細については、「 [Remove-ExoPhishSimOverrideRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-exophishsimoverriderule)」を参照してください。

#### PowerShell を使用して、許可されているフィッシング シミュレーション URL エントリを削除する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、URL 値 (*Entries* パラメーター) または ID 値 (*Ids* パラメーター) を指定して、高度な配信 URL 許可エントリを削除します。

```powershell
Remove-TenantAllowBlockListItems <-Entries "<URL1>","<URL2>",..."<URLN>" | -Ids <Identity> -ListType URL -ListSubType AdvancedDelivery
```

変更するエントリは、その URL 値 ( *Entries* パラメーター) または **Get-TenantAllowBlockListItems** コマンドレット ( *Ids* パラメーター) の出力からの ID 値によって識別します。

この例では、テナント許可/ブロック リストから、指定した高度な配信 URL 許可エントリを削除します。

```powershell
Remove-TenantAllowBlockListItems -ListType Url -ListSubType AdvancedDelivery -Entries "*.fabrikam.com" -ExpirationDate 9/11/2021
```

構文とパラメーターの詳細については、「 [Remove-TenantAllowBlockListItems](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-tenantallowblocklistitems)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-about"} -->
## Office 365のMicrosoft Defenderでの自動調査と対応 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-about
- Service: defender-office-365
- Article date: 2026-05-12
- Summary: Office 365プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR) が、セキュリティ チームが脅威を効率的に特定して修復する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft 365 組織にhttps://security.microsoft.com/alertsが表示された場合、それらのアラートを確認し、優先順位を付け、対応するのはセキュリティ運用 (SecOps) チームです。 次々と届く大量のアラートに対応し続けるのは、大きな負担になることがあります。 これらのタスクの一部を自動化すると役立ちます。

[Office 365 プラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-2-capabilities) (E5 などの Microsoft 365 ライセンスまたはスタンドアロン サブスクリプションに含まれる) のMicrosoft Defenderには、SecOps チームの時間と労力を節約する自動調査と対応 (AIR) 機能が含まれています。

AIR は、organization レベルの調査を完了することで、影響の大きい大量のアラートをトリアージします。 AIR 調査では、検出結果をさらに詳しく調査したり、追加の分析を提供したりして、組織の脅威の状況を判断します。 AIR は脅威を識別すると、SecOps 担当者が承認する脅威修復アクションをキューに入れます。 AIR には次の利点があります。

- 手動による介入なしに、既知の脅威の自動調査。
- 承認待ちの適切な修復アクション。SecOps チームが検出された脅威に効果的に対応できるようにします。
- SecOps チームは、重要なアラートを見失うことなく、優先度の高いタスクに集中できます。

Defender for Office 365 Plan 2 の AIR では、[監査ログがオンになっている](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)必要があります (既定ではオンになっています)。

### AIR の全体的な流れ

アラートがトリガーされ、セキュリティ プレイブックによって自動調査が開始され、結果が得られ、推奨されるアクションが生成されます。 AIR の全体的なフローを次に示します。手順は次のとおりです。

1. 自動調査は、次のいずれかの方法で開始されます。

    - AIR を開始するように設計された特定のアラート。 これらのアラートには、次のものが含まれます。

        - 疑わしい情報がメール (メッセージ自体、添付ファイル、URL、侵害されたユーザー アカウントなど) で識別されます。
        - [ゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)。
        - ユーザー申請。
        - ユーザーがアラートをクリックします。
        - 疑わしいメールボックスの動作。

            ヒント

            organization内のアラートを定期的に確認してください。 自動調査をトリガーするアラート ポリシーの詳細については、「 [脅威管理」カテゴリの既定のアラート ポリシーを](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)参照してください。 **[自動調査**] の [**はい**] の値を含むエントリは、自動調査をトリガーできます。 AIR は、次の場合にトリガーされません。

            - これらのアラートは無効になっています。
            - これらのアラートは、カスタム アラートに置き換えられました。
    - セキュリティ アナリストは、脅威エクスプローラー、高度なハンティング、カスタム検出、Email エンティティ ページ、またはEmailの概要パネルで**[**アクションの実行] を選択して、調査を手動でトリガーします。 詳細については、「[脅威ハンティング: Email修復](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#email-remediation)」を参照してください。 例については、[Office 365プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) の例に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples)参照してください。
2. 自動調査では、アラートの性質、関連するメッセージ、およびメッセージを取り巻く追加の証拠が評価および分析されます。 調査の範囲は、調査中に発見および収集された証拠に基づいて増加する可能性があります。
3. 自動調査中および自動調査後に、 [詳細と結果](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results) を入手できます。 結果には、検出された脅威を修復するために SecOps 担当者に [推奨されるアクション](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions) が含まれる場合があります。
4. SecOps チームは、調査自体、インシデント、またはアクション センターの [調査結果と推奨事項](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results) を確認し、 [修復アクションを承認または拒否します](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)。

    ヒント

    AIR の自動修復機能により、悪意のある URL やファイル クラスターなど、悪意のある類似性クラスターの修復が完全に自動化されます。 これらのクラスターの種類では、AIR によって生成される保留中の修復アクションが自動的に承認されるため、手動による介入が不要になり、SOC チームの応答プロセスが合理化されます。

    また、AIR は、脅威が見つからないアラートとインシデントを評価して自動的に解決することで、時間を節約します。 この結果は、ユーザー送信シナリオで一般的です。 脅威が見つからない場合、または脅威が既に修復されたメッセージにある場合、AIR は調査を終了します。
5. 保留中の修復アクションが承認または拒否されると、自動調査が完了します。

    推奨されるアクションが特定されない場合、自動調査は自動的に終了します。 調査の詳細は、のhttps://security.microsoft.com/airinvestigationページで引き続きご覧いただけます。

SecOps チームは、自動調査の実行中と自動調査後に、次のタスクを実行できます。

- [調査に関連するアラートの詳細を表示する](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results#view-details-about-an-alert-related-to-an-investigation)
- [調査の結果の詳細を表示する](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results#view-investigation-details-from-air-in-defender-for-office-365-plan-2)
- [調査の結果としてアクションを確認および承認する](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)

### 組み込みのアラート チューニング ルール

Microsoft Defenderには、一般的な無害な活動からの報告ノイズを減らすのに役立つ組み込みのアラートチューニングルールが含まれています。 これらの組み込みルールは、AIR 調査や電子メール通知などの他の機能に影響を与えずにアラートを抑制します。 AIR 調査で悪意のあるアクティビティまたは疑わしいアクティビティが検出された場合は、新しいアラートが再アクティブ化されます。

[Microsoft Defender ポータル](https://security.microsoft.com)で組み込みのアラート チューニング ルールを表示するには、**System**&gt;**Settings**&gt;**Microsoft Defender XDR**&gt;**Rules** セクションの &gt;**アラート チューニング** に移動するか、**アラート チューニング** ページ（https://security.microsoft.com/securitysettings/defender/alert_suppression）に直接アクセスします。

これらのルールを確認して、Microsoft Defender ポータルに表示されるアラートに与える影響を理解してください。

Important

組み込みのアラートチューニングルールは [、カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview) や [カスタムTI](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)のアラートには適用されません。

注:

[Microsoft Security Copilotフィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)は、[アラートチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)によって抑制されたアラートを分類しません。 **Auto-Resolve - Email reported by user as malware or phish** の組み込みアラート チューニング ルールと、このアラートを抑制するカスタム チューニング ルールを必ず無効にしてください。

#### 内蔵のアラートチューニングルールを無効にしてください

組み込みのアラートチューニングルールを無効にするには、以下の手順に従ってください:

1. **アラートチューニング**ページで、組み込みルールを選択してください。
2. ルールの詳細ウィンドウで、**[無効にする]** を選択します。

    [Image: 無効化アクションのある組み込みアラートチューニングルールの詳細ペインのスクリーンショットです。]

### AIR に必要なアクセス許可とライセンス

AIR を使用するには、アクセス許可が割り当てられている必要があります。 以下のオプションがあります。

- [Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ**の場合。Defender ポータルにのみ影響し、PowerShell には影響しません）:
    - *自動調査を開始*するか、*推奨されるアクションを承認または拒否*します:**セキュリティ操作/セキュリティ データ/Email &コラボレーションの高度なアクション (管理)**)。
- [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):
    - *AIR 機能の設定*: **組織の管理** または **セキュリティ管理者** の役割グループのメンバーシップ。
    - *自動調査を開始* するか、 *推奨されるアクションを承認または拒否します*。
        - **Organization Management**、**Security Administrator**、**Security Operator**、**Security Reader**、または **Global Reader** ロール グループのメンバーシップ。
        - **[検索と消去]** ロール。既定では**、データ調査担当者**または**組織管理**ロール グループにのみ割り当てられます。 または、[検索ロールと消去](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)ロールが割り当てられた**新しいロール グループを作成**し、ユーザーをカスタム ロール グループに追加することもできます。
- [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): ユーザーに、必要なアクセス許可*と*Microsoft 365 の他の機能に対するアクセス許可を付与します。
    - *AIR 機能の設定*: **グローバル管理者** ロールまたは **セキュリティ管理者** ロールのメンバーシップ。
    - *自動調査を開始* するか、 *推奨されるアクションを承認または拒否します*。
        - **グローバル管理者**、**セキュリティ管理者**、**セキュリティ オペレーター**、**セキュリティ 閲覧者**、または**グローバル閲覧者**ロールのメンバーシップ。 *および*
        - 前述のとおり、**Search and Purge** ロールが割り当てられたメール & コラボレーション ロール グループのメンバーシップ。

自動調査と応答 (AIR) を使用するには、Office 365 プラン 2 のライセンス (対象となるサブスクリプションに含まれるか、アドオンとして利用できる) のMicrosoft Defenderが必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-auto-remediation"} -->
## AIR での自動修復 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-auto-remediation
- Service: defender-office-365
- Article date: 2025-12-15
- Summary: Office 365 プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) での自動修復について説明します。

既定では、Office 365 プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) によって識別される修復アクションには、セキュリティ操作 (SecOps) チームによる承認が必要です。 AIR の詳細については、「[Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR)」](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)を参照してください。

管理者は、自動的に修復する特定のアクションを指定することもできます。 AIR 調査で悪意があると識別されたメッセージを自動的に修復するには、次の利点があります。

- より多くの脅威の修復を迅速化することで、顧客保護を強化します。
- 承認の必要性を減らすことで、SecOps チームの時間を節約できます。

この記事の残りの部分では、AIR で自動修復を構成する方法と、自動的に修復されたメッセージを識別する方法について説明します。

### 自動修復を構成する

AIR は、検出された悪意のあるファイルまたは URL の周りにクラスターを作成し、自動調査によってクラスター内のメッセージの場所が確認されます。 メッセージがメールボックス内にある場合、AIR は修復アクションを生成します。

自動的に修復するクラスターの種類を選択すると、SecOps の承認を必要とせずに、選択した修復アクションが実行されます。

ヒント

自動的に修復されない AIR によって生成されたクラスターは、現在と同様に **[保留中] アクション** として表示されます。

10,000 を超えるメッセージを超えるクラスターでは、自動的に修復は行われず、レビューの **保留中のアクション** として表示されます。

次の手順を使用して、自動的に修復するクラスターの種類を選択します。

https://security.microsoft.com の Microsoft Defender ポータルで、**Settings**&gt;>**Email & collaboration**&gt;>**MDO automation settings** に移動します。 または、 **Automation 設定** ページに直接移動するには、 https://security.microsoft.com/securitysettings/mdoAutomationSettingsを使用します。

[ **Automation の設定** ] ページでは、次の設定を使用できます。

- **[メッセージ クラスター** ] セクション: 自動的に修復されるメッセージ クラスターの種類を指定します。 次のオプションの 1 つ以上を選択します。

    - **同様のファイル:** 自動調査で悪意のあるファイルが認識されると、悪意のあるファイルの周囲にクラスターが作成されます。 クラスターは、ファイルを含むすべてのメッセージをクラスターにグループ化します。 この設定を選択すると、組織でこれらの悪意のあるファイル クラスターに対する自動修復が有効になります。
    - **同様の URL:** 自動調査で悪意のある URL が認識されると、悪意のある URL の周囲にクラスターが作成されます。 クラスターは、URL を含むすべてのメッセージをクラスターにグループ化します。 この設定を選択すると、組織でこれらの悪意のある URL クラスターに対する自動修復が有効になります。
    - **類似する複数の属性**: 件名や送信者の IP アドレスなど、さまざまな属性を共有するメッセージ。 自動調査では、元の電子メールのさまざまな属性 (送信者の値 (IP アドレス、送信者ドメイン) とコンテンツ (件名、クラスター ID) を使用して、関連する可能性のあるメールを検索するクエリ (クラスター) が作成されます。 次の類似クラスタが作成されます:

        - BodyFingerprintBin1/SenderIp
        - BodyFingerprintBin1/P2SenderDomain
        - Subject/P2SenderDomain
        - 件名/送信元 IP

        これらのクラスターが悪意のあると検出された場合、この設定を選択すると、organizationが自動修復にオプトされます。
- **[修復アクション** ] セクション: [メッセージ クラスター] セクションで指定されたメッセージ クラスターの種類に対して実行するアクション **を** 指定します。

    現時点では、 **論理的な削除** のみが使用可能なアクションです。 ソフト削除されたメッセージの詳細については、[Exchange Online の回復可能なアイテム フォルダー](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/recoverable-items-folder/recoverable-items-folder)を参照してください。

    重要

    ソフト削除されたメッセージを復元できるかどうかは、各メールボックスでのソフト削除されたメッセージに対する保持ポリシーに依存します。 悪意があるとマークされたメッセージを含め、電子メールの保持に関する法的義務を確認します。 ソフト削除されたメッセージの保持の詳細については、[Exchange Online の Exchange Online メールボックスで完全に削除されたアイテムの保持期間を変更する](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/change-deleted-item-retention)を参照してください。

**[オートメーションの設定**] ページが完了したら、[保存] を選択**します**。

[Image: Defender ポータルの [設定] &gt; Email & コラボレーション &gt; MDO オートメーション設定での悪意のあるエンティティ クラスター構成の自動修復のスクリーンショット。]

### 自動的に修復されたメッセージを確認する

次のサブセクションでは、Defender ポータルを使用して自動修復アクションを確認する方法を示します。

#### アクション センターでの自動修復の結果

https://security.microsoft.com/action-center/ のアクション センターでは、自動修復されたクラスターが **履歴** タブに表示されます。値 **Automation** を指定して **決定元** フィルターを使用すると、自動修復されたクラスターを絞り込めます。

アクション センターの詳細については、「 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

[Image: 「決定者」の値が「オートメーション」で、「アクションソース」の値が「自動メールアクション」である、自動的に是正されたクラスターがフィルタリングされている、アクションセンターの「履歴」タブのスクリーンショット。]

#### 自動修復により調査が行われる

AIR の調査では、自動的に修復されたクラスターは、**保留中のアクション履歴** タブに、**Handled by** の値が **Automation** として表示されます。

AIR の調査結果の詳細については、[Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR) の詳細と結果に](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)関するページを参照してください。

[Image: 調査のクラスターが自動的に修復されており、「担当者」の値が「自動」となっている、「処理中」のアクション履歴タブのスクリーンショット。]

#### Threat Explorer での自動修復結果

[脅威のエクスプローラー (エクスプローラー)] で、自動的に修復されたメッセージには、[**追加アクション**] 値 **[自動修復:自動化] が表示されます**。

脅威のエクスプローラーの詳細については、「Office 365の[脅威のエクスプローラーとMicrosoft Defenderのリアルタイム検出について](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。

[Image: 自動修復によってメールボックスから削除されたメッセージを示す脅威エクスプローラーのスクリーンショット ([追加アクション] の値が [自動修復] のものでフィルター処理)。]

#### Advanced hunting での自動修復の結果

Advanced ハンティングでは、自動的に修復されたメッセージは、次の両方のプロパティ値を持つ `EmailPostDeliveryEvents` テーブル内にあります。

- `ActionType`は**自動修復と**等しい
- `ActionTrigger`**は Automation** と等しくなります。

高度なハンティングの詳細については、「[Microsoft Defenderで高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。

[Image: 自動修復によってメールボックスから削除されたメッセージについての Advanced hunting のスクリーンショット (ActionType の値が Automated Remediation、ActionTrigger の値が Automation である EmailPostDeliveryEvents テーブル)。]

### メッセージに対する自動修復アクションを元に戻す

注:

メッセージを回復できるかどうかは、Defender で引き続き利用可能なデータと、ソフト削除されたメッセージに対するメールボックスの保持設定に左右されます。 詳細については、次の記事を参照してください。

- [Office 365のMicrosoft Defenderのデータ保持情報](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-data-retention)
- [Exchange Online の回復可能なアイテム フォルダー](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/recoverable-items-folder/recoverable-items-folder)
- [Exchange Online内のExchange Online メールボックスに対して完全に削除されたアイテムを保持する期間を変更する](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/change-deleted-item-retention)

自動修復アクションを元に戻し、メッセージをメールボックスに復元するには、次の方法を使用できます。

-  [脅威のエクスプローラー] または [高度なハンティング] のメッセージに**対してアクションを実行**します。 **アクションの実行**ウィザードの詳細については、「[アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。
- 次のスクリーンショットに示すように、アクション センターの **[履歴]** タブにあるクラスター プロパティの詳細フライアウトの [受信トレイに移動] または &gt;**[迷惑メールに移動]** アクション:

    [Image: 自動修復アクションを元に戻し、メッセージをメールボックスに復元するために使用できる [受信トレイに移動] アクションを示す、自動的に修復された電子メール クラスターの詳細ポップアップのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-custom-reporting"} -->
## 自動調査と対応を備えたカスタム レポート ソリューション - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-custom-reporting
- Service: defender-office-365
- Article date: 2024-07-10
- Summary: 自動調査と応答をカスタムまたは Microsoft 以外のレポート ソリューションと統合する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365 Plan 2 のMicrosoft Defenderの自動調査と応答 (AIR) は、結果に関する詳細情報を返します。 詳細については、[Office 365 プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) の詳細と結果に関する](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)ページを参照してください。

ただし、一部の Microsoft 365 組織では、カスタムまたは Microsoft 以外のレポート ソリューションを使用しています。 これらの組織は、**Office 365管理アクティビティ API を**使用して、AIR からの情報を他のレポート ソリューションに統合できます。

| 関連情報 | 説明 |
| --- | --- |
| [Office 365 管理 API の概要](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-apis-overview) | Office 365管理アクティビティ API は、Microsoft 365 および Microsoft Entra アクティビティ ログからのさまざまなユーザー、管理者、システム、ポリシーのアクションとイベントに関する情報を提供します。 |
| [Office 365 管理 API の使用を開始する](https://learn.microsoft.com/ja-jp/office/office-365-management-api/get-started-with-office-365-management-apis) | Office 365 Management API では、Microsoft Entra IDを使用して、アプリケーションが Microsoft 365 データにアクセスするための認証サービスを提供します。 この記事の手順に従って、これを設定します。 |
| [Office 365 管理アクティビティ API リファレンス](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-reference) | Office 365管理アクティビティ API を使用して、ユーザー、管理者、システム、ポリシーのアクションとイベントに関する情報を Microsoft 365 およびMicrosoft Entra アクティビティ ログから取得できます。 この機能の詳細については、この記事を参照してください。 |
| [Office 365 管理アクティビティ API のスキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema) | Office 365 マネージメント アクティビティ API を使用して使用できる特定の種類のデータについて学習するには、[Common スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#common-schema)[と Defender for Office 365と脅威の調査と応答スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#office-365-advanced-threat-protection-and-threat-investigation-and-response-schema)の概要を確認します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-examples"} -->
## 自動調査と応答の例 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-examples
- Service: defender-office-365
- Article date: 2025-02-24
- Summary: Office 365 プラン 2 のMicrosoft Defenderで自動調査と応答 (AIR) を開始する方法の例を参照してください。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365 プラン 2 (E5 などの Microsoft 365 ライセンスやスタンドアロン サブスクリプションに含まれる) のMicrosoft Defenderの自動調査と対応 (AIR) により、SecOps チームはより効率的かつ効果的に運用できます。 AIR には、既知の脅威に対する自動調査が含まれており、推奨される修復アクションが提供されます。 SecOps チームは、証拠を確認し、推奨されるアクションを承認または拒否できます。 AIR の詳細については、「[Office 365 プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR)」](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)を参照してください。

この記事では、いくつかの例を通じて AIR のしくみについて説明します。

- 例: ユーザーが報告したフィッシング メッセージが調査プレイブックを起動する
- 例: セキュリティ管理者が脅威エクスプローラーから調査を開始する
- 例: セキュリティ運用チームは、Office 365 マネージメント アクティビティ API を使用して AIR と SIEM を統合します

### 例: ユーザーが報告したフィッシング メッセージが調査プレイブックを起動する

ユーザーは、フィッシング詐欺のようなメールを受け取ります。 ユーザーは [Outlook の組み込みの \[レポート\] ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)を使用してメッセージを報告します。これにより、**ユーザーによってマルウェアまたはフィッシング アラート ポリシーとして報告されたEmailによって**トリガーされる[アラート](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)が生成され、調査プレイブックが自動的に起動されます。

報告された電子メール メッセージのさまざまな側面が評価されます。 例:

- 特定された脅威の種類
- メッセージを送信したユーザー
- メッセージが送信された場所 (送信インフラストラクチャ)
- メッセージの他のインスタンスが配信されたかブロックされたか
- 同様のメッセージとその判定を含む、電子メール クラスタリングを通じたテナントランドスケープ
- メッセージが既知のキャンペーンに関連付けられているかどうか
- 他多数の機能。

プレイブックは、アクションが必要ない申請を評価して自動的に解決します (ユーザーが報告したメッセージで頻繁に発生します)。 残りの送信では、元のメッセージと関連 *するエンティティ* (添付ファイル、含まれている URL、受信者など) に対して実行する推奨されるアクションの一覧が提供されます。

- 電子メール クラスター検索を使用して、同様の電子メール メッセージを特定します。
- 不審なメール メッセージ内の悪意のあるリンクをクリックしたユーザーがあるかどうかを判断します。
- リスクと脅威が割り当てられます。 詳細については、「 [自動調査の詳細と結果](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)」を参照してください。
- 修復手順。 詳細については、「[Office 365のMicrosoft Defenderでの修復アクション](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions)」を参照してください。

### 例: セキュリティ管理者が脅威エクスプローラーから調査を開始する

[https://security.microsoft.com/threatexplorerv3]、[**マルウェア**]、または [**フィッシング]** ビューのでエクスプローラー (脅威のエクスプローラー) にいます。 グラフの下の詳細領域の **[Email**] タブ (ビュー) にあります。 調査するメッセージを選択するには、次のいずれかの方法を使用します。

- テーブル内の 1 つ以上のエントリを選択するには、最初の列の横にある [チェック] ボックスを選択します。 **アクションの実行** は、タブで直接使用できます。

    [Image: メッセージが選択され、[アクションの実行] がアクティブになっている詳細テーブルのEmail ビュー (タブ) のスクリーンショット。]
- テーブル内のエントリの **Subject** 値をクリックします。 開く詳細ポップアップには、ポップアップの上部に **Take アクション** が含まれています。

    [Image: [すべての電子メール] ビューの詳細領域の [Email] タブで [件名] の値を選択した後、詳細タブで使用できるアクション。]

[ **操作の実行**] を選択した後、[ **自動調査の開始**] を選択します。 詳細については、「[Email修復](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#email-remediation)」を参照してください。

アラートによってトリガーされるプレイブックと同様に、脅威エクスプローラーからトリガーされる自動調査には次が含まれます。

- ルート調査。
- 脅威を特定して関連付ける手順。 詳細については、「 [自動調査の詳細と結果](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)」を参照してください。
- 脅威を軽減するための推奨アクション。 詳細については、「[Office 365のMicrosoft Defenderでの修復アクション](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions)」を参照してください。

### 例: セキュリティ運用チームは、Office 365 マネージメント アクティビティ API を使用して AIR と SIEM を統合します

Defender for Office 365 Plan 2 の AIR 機能には、SecOps チームが脅威の監視と対処に使用できる[レポートと詳細](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)が含まれています。 ただし、AIR 機能を他のソリューションと統合することもできます。 例:

- セキュリティ情報とイベント管理 (SIEM) システム。
- ケース管理システム。
- カスタム レポート ソリューション。

これらのソリューションとの統合には[、Office 365 マネージメント アクティビティ API](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-reference) を使用します。

AIR によって既に処理されたユーザーから報告されたフィッシング メッセージからのアラートを SIEM サーバーとケース管理システムに統合するカスタム ソリューションの例については、「[Microsoft セキュリティ ブログ - Office 365 と Office 365 Management API のMicrosoft Defenderを使用して SOC の有効性を向上させる](https://techcommunity.microsoft.com/blog/microsoftsecurityandcompliance/improve-the-effectiveness-of-your-soc-with-office-365-atp-and-the-o365-managemen/1525185)」を参照してください。

統合ソリューションにより、誤検知の数が大幅に減り、SecOps チームは実際の脅威に時間と労力を集中できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-remediation-actions"} -->
## AIR からの修復アクション - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions
- Service: defender-office-365
- Article date: 2024-07-10
- Summary: Office 365 プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) での計算および推奨される修復アクションについて説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about) は、多くの場合、セキュリティ操作 (SecOps) チームからの[承認](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)を必要とする修復アクションになります。

場合によっては、AIR によって特定の修復アクションが発生しません。 さらに調査し、適切なアクションを実行するには、次の表のガイダンスを使用します。

| カテゴリ | 脅威/リスク | 修復アクション |
| --- | --- | --- |
| Email | マルウェア | 電子メール/クラスターを論理的に削除します。  関連する複数のメッセージにマルウェアが含まれている場合、クラスター全体が悪意があると見なされます。 |
| Email | [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)によって悪意のある URL が検出されました。 | 電子メール/クラスターを論理的に削除します。  クリック時に URL をブロックします。  悪意のある URL を含むメッセージは、悪意があると見なされます。 |
| Email | フィッシング詐欺 | 電子メール/クラスターを論理的に削除します。  関連するメッセージの数が少ない場合、クラスター全体がフィッシング試行と見なされます。 |
| Email | フィッシングメールが配信され、 [0 時間の自動消去 (ZAP) によって削除されました](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge))。 | 電子メール/クラスターを論理的に削除します。  ZAP によってメッセージが削除されたかどうかを確認するには、「ZAP によってメッセージ [が移動されたかどうかを確認する方法](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#how-to-see-if-zap-moved-your-message)」を参照してください。 |
| Email | [ユーザーが報告したフィッシング メール](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-submit-files-to-microsoft) | [ユーザーのレポートによってトリガーされる自動調査](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples#example-a-user-reported-phishing-message-launches-an-investigation-playbook) |
| Email | ボリュームの異常 (最近のメールの数量が、一致条件の過去 7 日から 10 日を超えています)。 | AIR からの特定の保留中のアクションはありません。  ボリュームの異常は明確な脅威ではありません。 大量の電子メールは潜在的な問題を示す可能性がありますが、悪意のある判定または電子メール メッセージ/クラスターの手動レビューの観点から確認が必要です。 詳細については、「 [配信された疑わしいメールを検索する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email#find-suspicious-email-that-was-delivered)」を参照してください。 |
| Email | 脅威が見つかりませんでした (ファイル、URL、または電子メール クラスターの判定の分析に基づく脅威がシステムで見つかりませんでした)。 | AIR からの特定の保留中のアクションはありません。  調査が完了した後に [ZAP によって](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)検出および削除された脅威は、調査の数値結果には反映されませんが、このような脅威は [Threat エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)で表示できます。 |
| User | ユーザーが悪意のある URL をクリックした (後で悪意があると判明したページにアクセスしたか、 [安全なリンクの警告ページ](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#warning-pages-from-safe-links) をバイパスして悪意のあるページにアクセスしました)。 | AIR からの特定の保留中のアクションはありません。  クリック時に URL をブロックします。  脅威エクスプローラーを使用して [URL に関するデータを表示し、判定をクリックします](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#click-verdict-pivot-for-the-url-clicks-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)。  organizationが[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/)を使用している場合は、[ユーザーの調査を](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user)検討して、アカウントが侵害されているかどうかを判断することを検討してください。 |
| User | マルウェア/フィッシング メッセージを送信するユーザー | AIR からの特定の保留中のアクションはありません。  ユーザーがマルウェア/フィッシング メッセージを報告している可能性があります。または、攻撃の一部として [ユーザーを偽装している](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about) 可能性があります。 [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用して、[マルウェア](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#malware-view-in-threat-explorer-and-real-time-detections)やフィッシングを含む電子メールを表示および処理[します](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#phish-view-in-threat-explorer-and-real-time-detections)。 |
| User | 自動外部メール転送 ([SMTP 転送](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/configure-email-forwarding)、受信トレイ ルール、または Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) は、データ流出に使用できます。 | 転送ルールまたは構成を削除します。  転送されたメールに関する特定の詳細を表示するには、 [自動転送メッセージ レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report) を使用します。 |
| User | Email委任 (アカウントには委任が設定されています)。 | 委任を削除します。  organizationが [Defender for Endpoint を](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/)使用している場合は、委任アクセス許可を持つ[ユーザーの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user)を検討してください。 |
| User | データ流出 (ユーザーが電子メールまたはファイル共有 [DLP ポリシーに違反した](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp))。 | AIR では、特定の保留中のアクションは発生しません。 [アクティビティ エクスプローラーの概要](https://learn.microsoft.com/ja-jp/purview/data-classification-activity-explorer#get-started-with-activity-explorer)。 |
| User | 異常な電子メール送信 (ユーザーが最近送信したメールは、過去 7 日から 10 日間よりも多く送信されました)。 | AIR からの特定の保留中のアクションはありません。  大量の電子メールを送信することは、必ずしも悪意があるとは限りません (たとえば、ユーザーがイベントの受信者の大規模なグループに電子メールを送信した可能性があります)。 調査するには、Exchange 管理センター (EAC) の [\[メールの分析情報と送信メッセージを転送する新しいユーザー](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-insights/mfi-new-users-forwarding-email-insight) ] [レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-inbound-messages-and-outbound-messages-reports) を使用します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-report-false-positives-negatives"} -->
## 自動調査と対応に従って、誤検知または偽陰性を報告する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-report-false-positives-negatives
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Office 365プラン 2 のMicrosoft Defenderで AIR によって何か見逃された、または誤って検出されましたか? 分析のために、誤検知または偽陰性を Microsoft に送信する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR) には、脅威を検出して調査するための強力な機能が含まれています。 詳細については、「 [自動調査と応答](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)」を参照してください。

しかし、AIR が電子メール メッセージ、添付ファイル、または URL を脅威 (誤検知) として誤って識別した場合や、脅威 (偽陰性) と判明したアイテムを見逃した場合はどうでしょうか。 この記事では、AIR からの誤検知と誤検知に対処するためにセキュリティ運用 (SecOps) 担当者が利用できるオプションについて説明します。

### 誤検知または検知漏れを Microsoft に送信する

誤検知項目と見逃し項目を Microsoft に送信または再送信できます。 これらのアイテムには、電子メール メッセージ、電子メールの添付ファイル、URL が含まれます。 手順については、「 [送信ページを使用して、疑わしいスパム、フィッシング、URL、正当なメールの受信がブロックされ、電子メールの添付ファイルを Microsoft に送信する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)」を参照してください。

### 誤検知が繰り返されないようにアラートを調整する

手順は、組織内で使用可能なサブスクリプションによって異なります。

- **Microsoft Defender XDR**: [アラートを調整する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)
- **Defender for Endpoint**: デバイス上のマルウェアと誤認されているファイル、IP アドレス URL、またはドメインの **許可** アクションを作成します。 手順については、「 [インジケーターの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-indicators)」を参照してください。

### 前提条件

修復操作を元に戻す前に、必要なアクセス許可とライセンスがあることを確認します。 詳細については、「 [AIR に必要なアクセス許可とライセンス」を](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#required-permissions-and-licensing-for-air)参照してください。

### 修正アクションの取り消し

SecOps 担当者は、多くの場合、**Take action** を使用して、AIR が項目に適用した修復アクションを元に戻すことができます。 例:

- エクスプローラーから (脅威エクスプローラー)。 詳細については、「[Email修復](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#email-remediation)」を参照してください。
- [メール エンティティ] ページから。 詳細については、「[Email エンティティ ページのアクション](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#actions-on-the-email-entity-page)」を参照してください。
- にあるアクション センターの [https://security.microsoft.com/action-center/history] タブ上のエントリの詳細フライアウトから。

 アクションの実行で使用可能な**アクション**の詳細については、[アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)を参照してください。

- メールボックス内の [迷惑メール Email] フォルダーに移動されたメッセージに対してアクションを実行するには、[**アクションの実行**&gt;**メールボックス フォルダーへの移動**] を使用し、次のいずれかの宛先を選択します。
    - 偽陽性用の**受信トレイ**。
    - 偽陰性については、**削除済みアイテム**、**ソフト削除済みアイテム**、または**ハード削除済みアイテム**。
- 検疫されたメッセージに対してアクションを実行するには、次のいずれかの手順を実行します。
    - メッセージを解放するには、 **アクションの実行**&gt;**メールボックス フォルダーへの移動**&gt;**Inbox** を使用し、[ **電子メールの元の受信者の 1 つ以上にリリース** する] または [ **すべての受信者にリリース**] を選択します。 または、 [検疫から直接メッセージを解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#release-quarantined-email)することもできます。
    - ユーザー[が検疫されたメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#delete-email-from-quarantine)にアクセスできる場合は、検疫から直接メッセージを削除します。
    - ユーザーが検疫済みメッセージにアクセスできない場合は、何もする必要はありません ( [メッセージは最終的に検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention) 期間に基づいて期限切れになります)。
- 検疫されたファイルに対してアクションを実行するには、次のいずれかの手順を実行します。
    - [検疫されたファイルを検疫から解放します](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#release-quarantined-files-from-quarantine)。
    - [検疫されたファイルにユーザーが](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#delete-quarantined-files-from-quarantine) アクセスできる場合は、検疫されたファイルを検疫から削除します。
    - ユーザーが検疫されたファイルにアクセスできない場合は、何もする必要はありません ( [ファイルは最終的に検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention) 期間に基づいて期限切れになります)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-review-approve-pending-completed-actions"} -->
## AIR での修復アクションの確認と管理 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応機能の修復アクションについて説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365 プラン 2 のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)を持つ Microsoft 365 組織 (E5 などの Microsoft 365 ライセンスやスタンドアロン サブスクリプションに含まれる) では、自動調査と応答 (AIR) によって、多くの場合、修復アクションが保留中になります。 例:

- 電子メール メッセージまたはクラスターを論理的に削除する。
- 外部メール転送をオフにします。

これらの修復アクションは自動的には実行されません。 修復アクションには、セキュリティ操作 (SecOps) チームのメンバーによる承認が必要です。 この記事の残りの部分では、保留中の修復アクションを承認または拒否する方法について説明します。

ヒント

自動調査がタイムリーに完了するように、保留中の修復アクションをできるだけ早く確認して承認または拒否することをお勧めします。

システムは、同じクラスターが複数回承認された重複または重なりのある調査がないか確認します。 前の 1 時間以内に同じ調査クラスターが既に承認されている場合、新しい重複する修復は再び処理されません。 この重複除去の動作では、重複する調査や調査の証拠は削除されません。単に承認されたアクションを重複除去して修復処理速度を向上させます。 重複する承認済みクラスター調査では、 の Microsoft Defender ポータルの [**アクション センター**] ページにある [https://security.microsoft.com/action-center/history] タブで、アクションの詳細フライアウトは表示されません。

### はじめに把握しておくべき情報

- AIR のアクセス許可とライセンス要件については、「AIR に [必要なアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#required-permissions-and-licensing-for-air)」を参照してください。
- 保留中のアクションは、承認待ちの状態が 1 週間続くとタイムアウトします。

### Defender for Office 365の [調査] ページから保留中のアクションを承認または拒否する

Defender for Office 365の [**インシデント**] ページの詳細については、「Office 365 [プラン 2 のMicrosoft Defenderの自動調査と応答 (AIR) の詳細と結果](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)」を参照してください。

1. https://security.microsoft.com の Microsoft Defender ポータルで、Defender for Office 365 の **Email & collaboration**&gt; にある **Investigations** ページに移動します。 または、Defender for Office 365の **[調査**] ページに直接移動するには、https://security.microsoft.com/airinvestigationを使用します。
2. Defender for Office 365の [**調査**] ページで、一覧で **[状態]** の値が **[承認待ち]** になっている項目を探します。 **Filter** を使用して、**状態** の値 **対応待ち** で結果を絞り込みます。
3. **Investigations** ページで、**ID** 列の **新しいウィンドウで開く** をクリックして **Pending action** 項目を選択します（チェック ボックスは選択しないでください）。
4. 開いた調査の詳細ページで、[保留中の**アクション**] タブを選択し、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧からエントリを選択します。
5. 開いた詳細ポップアップで情報を確認し、ポップアップの上部から次のいずれかのアクションを選択します。
    - **承認**: 保留中のアクションを開始します。
    - **拒否**: 保留中のアクションが実行されないようにします。

### Defender XDRの [インシデント] ページから保留中のアクションを承認または拒否する

Defender XDRの [**インシデント**] ページの詳細については、「[Microsoft Defender XDRでのインシデントの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。

1. Microsoft Defender ポータル (https://security.microsoft.com) で、Defender XDR の **[Incidents & alerts]**&gt; にある **インシデント** ページに移動します。 または、Defender XDRの **[インシデント**] ページに直接移動するには、https://security.microsoft.com/incidentsを使用します。
2. Defender XDRの [**調査**] ページで、一覧で **[状態]** の値が **[承認待ち]** になっている項目を探します。 結果をフィルター処理するには、次の手順に従います。

    1. [ **インシデント** ] ページで [ **Clear**] を選択して、既存の不要なフィルターをクリアします。
    2. [フィルター **追加] を選択します**。
    3. 開いた [ **フィルターの追加** ] ダイアログで、[ **自動調査の状態**] を選択し、[ **追加**] を選択します。
    4. [インシデント**] ページで** [**自動調査の状態: 任意**のフィルター] を選択します。
    5. 開いたドロップダウン リストで、[ **保留中のアクション**] を選択し、[ **適用**] を選択します。

    ヒント

    **自動調査状態によるフィルター処理: 保留中のアクション**では、**調査状態**の**承認待ち**値を持つ親インシデントが表示される場合があります。 フィルタリングの結果、**調査状態**が**承認待ち**の親インシデントが表示された場合は、親**承認待ち**インシデントを選択します。
3. [インシデント] ページで、[**インシデント** **名**] の値をクリックして [**保留中の承認**インシデント] を選択します ([チェック] ボックスは選択しません)。
4. 開いたインシデントの詳細ページで、[ **証拠と応答** ] タブを選択し、[ **修復の状態** ] 値が **[承認待ち]** のエントリを見つけます。 例:

    - **[修復の状態**] 列ヘッダーをクリックし、[**昇順で並べ替え**] を選択します。
    - 修復状態セクションで、&gt;**承認待ち**を選択し、&gt;**適用**を選択します。
5. [**証拠と応答**] タブで、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、[**保留中の承認**] エントリを選択します。
6. 開いた詳細ポップアップで情報を確認し、ポップアップの上部から次のいずれかのアクションを選択します。

    - **承認**: 保留中のアクションを開始します。
    - **拒否**: 保留中のアクションが実行されないようにします。

### 統合アクション センターから保留中のアクションを承認または拒否する

Defender XDRの統合アクション センターの詳細については、「[アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**アクションと申請** **アクション センター**&gt;**保留中** タブにある &gt; ページの **保留中** タブに移動します。または、**アクション センター** ページの **保留中** タブに直接移動するには、https://security.microsoft.com/action-center/pending を使用します。
2. [**アクション センター**] ページの [**保留中**] タブで、[**調査 ID**] の値をクリックして一覧からエントリを選択します ([チェック] ボックスは選択しません)。
3. 開いた調査の詳細ページで、[保留中の**アクション**] タブを選択し、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧からエントリを選択します。
4. 開いた詳細ポップアップで情報を確認し、ポップアップの上部から次のいずれかのアクションを選択します。
    - **承認**: 保留中のアクションを開始します。
    - **拒否**: 保留中のアクションが実行されないようにします。

### 修復アクションを変更または元に戻す

手順については、「 [修復アクションを元に戻す](https://learn.microsoft.com/ja-jp/defender-office-365/air-report-false-positives-negatives#undo-remediation-actions)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-user-automatic-feedback-response"} -->
## ユーザーが報告したフィッシングの結果の自動ユーザー通知が AIR に表示される - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-user-automatic-feedback-response
- Service: defender-office-365
- Article date: 2026-07-10
- Summary: 管理者は、自動調査と応答 (AIR) の結果をユーザーが報告したフィッシング メッセージに送信する自動フィードバック応答機能について学習できます。

[Office 365 プラン 2 のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)を持つ Microsoft 365 組織では、ユーザーがメッセージをフィッシングとして報告すると、[自動調査と応答 (AIR)](https://learn.microsoft.com/ja-jp/defender-office-365/air-about) で調査が自動的に作成されます。 管理者は、ユーザーが報告したメッセージ設定を構成して、AIR からの判定に基づいてメッセージを報告したユーザーに電子メール通知を送信できます。 この通知は、 *自動フィードバック応答*とも呼ばれます。 詳細については、「 [ユーザーが報告した設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。

この記事では、特定の AIR 判定の自動フィードバック応答を有効にしてカスタマイズする方法、通知メール メッセージの送信方法、通知の外観について説明します。

ヒント

Defender for Office 365 Plan 2 と Security Copilot を持つ組織では、[フィッシングトリアージ エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)は、調査を開始する前にユーザーから報告されたフィッシングメールを自律的にトリアージして分類することで AIR を補完し、セキュリティ チームの手動ワークロードを削減します。

### はじめに把握しておくべき情報

- ユーザー**がマルウェアまたはフィッシングとして報告Email**という名前のアラート ポリシーは、この機能を機能させるには有効にする必要があります (既定ではオンになっています)。 このアラート ポリシーの詳細については、「 [脅威管理アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)」を参照してください。
- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[ユーザーによる報告設定]** ページに直接移動するには、「https://security.microsoft.com/securitysettings/userSubmission」を使用してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender ポータルのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions): **組織の管理**または**セキュリティ管理者**役割グループ内のメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**または**セキュリティ管理者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および *その他の機能のアクセス許可をユーザーに付与します。

### Microsoft Defender ポータルを使用して自動フィードバック応答を構成する

1. 「https://security.microsoft.com」の Microsoft Defender ポータルで、**[設定]**&gt;**[メールとコラボレーション]**&gt;**[ユーザーによる報告設定]** タブの順に移動します。**[ユーザーによる報告設定]** ページに直接移動するには、「https://security.microsoft.com/securitysettings/userSubmission」を使用してください。
2. [ **ユーザーが報告した設定]** ページ **で、[Outlook で報告されたメッセージを監視** する] が選択されていることを確認します。
3. [**Email通知**&gt;**Results 電子メール**] セクションで、[調査**の結果をユーザーに自動的に電子メールで送信**する] を選択し、表示される次のオプションの 1 つ以上を選択します。

    - **フィッシング詐欺またはマルウェア**: AIR が脅威を、フィッシング詐欺、高確度のフィッシング詐欺、マルウェアとして特定した場合、フィッシング詐欺としてメッセージを報告したユーザーにメール通知が送信されます。
    - **迷惑メール**: AIR が脅威を迷惑メールとして特定した場合、フィッシング詐欺としてメッセージを報告したユーザーにメール通知が送信されます。
    - **脅威なし**: AIR が脅威を特定できなかった場合、フィッシング詐欺としてメッセージを報告したユーザーにメール通知が送信されます。

    [Image: [ユーザーが報告した設定] ページの自動フィードバック応答オプション。]
4. 通知メールには、管理者が  の **Submissions** ページで https://security.microsoft.com/reportsubmission を選択した場合と同じテンプレートが使用されます。

    [結果の電子メールのカスタマイズ] リンクを選択して、通知 **メールをカスタマイズ** できます。

    表示された **管理者レビュー メール通知のカスタマイズ** フライアウトで、**フィッシング**（これは、自動フィードバック応答オプション **フィッシングまたはマルウェア** に対応します）、**迷惑メール**、および **脅威は見つかりませんでした** の各タブで、次の設定を構成します。

    - **メール本文の結果テキスト**: 使用するカスタム テキストを入力します。 **[フィッシング詐欺]**、**[迷惑メール]**、**[脅威なし]** のそれぞれで異なるテキストを使い分けることができます。 最大長は 1115 文字です。
    - **メールのフッターのテキスト**: 使用するカスタム メッセージのフッターのテキストを入力します。 **[フィッシング詐欺]**、**[迷惑メール]**、**[脅威なし]** で同じテキストが使用されます。 最大長は 1115 文字です。

    [Image: [ユーザーが報告した設定] ページのユーザー電子メール通知のカスタマイズ オプション。]

    **[管理者によるレビューのメール通知をカスタマイズする]** ポップアップが終了したら、**[確認]** を選択して **[ユーザーによる報告設定]** ページに戻ります。

### 自動フィードバック応答のしくみ

自動フィードバック応答を有効にすると、フィッシングとしてメッセージを報告したユーザーは、AIR の判定に基づいて電子メール通知を受け取り、選択した **[自動でユーザーに調査オプションの結果を電子メールで送信する** ] を選択します。

ヒント

次のスクリーンショットは、ユーザーに送信される通知メール メッセージの例を示しています。 前に説明したように、ユーザーが報告した設定の **[結果** メールのカスタマイズ] のオプションを使用して、通知メールをカスタマイズできます。

- **脅威が見つかりません**: ユーザーがメッセージをフィッシングとして報告すると、報告されたメッセージに対して AIR がトリガーされます。 調査で脅威が検出されない場合、メッセージを報告したユーザーは次のような通知メールを受け取ります。

    [Image: 脅威が見つからない場合の通知メールの例。]
- **スパム**: ユーザーがメッセージをフィッシングとして報告すると、報告されたメッセージに対して AIR がトリガーされます。 調査でメッセージがスパムであると検出された場合、メッセージを報告したユーザーは次のような通知メールを受け取ります。

    [Image: スパムの通知メールの例が見つかりました。]
- **フィッシングまたはマルウェア**: ユーザーがメッセージをフィッシングとして報告すると、報告されたメッセージに対して AIR がトリガーされます。 次に何が起こるかは、調査の結果によって異なります。

    - **高信頼フィッシングまたはマルウェア**: 次のいずれかのアクションを使用して、メッセージを修復する必要があります。

        - 推奨されるアクションを承認します (調査またはアクション センターで保留中のアクションとして表示されます)。
        - 別の方法（たとえば、[Threat Explorer](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)）による修正。

        メッセージが修復されると、調査は **修復** または **部分的に修復**されると閉じられます。 調査の状態がこれらの値の 1 つである場合にのみ、メッセージを報告したユーザーに送信される電子メール通知です。

        ヒント

        信頼度の高いフィッシングまたはマルウェアの場合、メールボックスにメッセージが見つからない (メッセージが削除された) 場合、調査はすぐに **修復** される可能性があります。 終了する保留中の調査がないため、メッセージを報告したユーザーに電子メール通知は送信されません。
    - **フィッシング**: 調査によって保留中のアクションは作成されませんが、ユーザーは、メッセージがフィッシングであることが検出されたことを示す通知メールを受け取ります。 通知メールは次のようになります。

        [Image: フィッシングまたはマルウェアの通知メールの例が見つかりました。]

AIR が判定に達し、メッセージをフィッシングとして報告したユーザーに通知メールが送信されると、Defender ポータルの [**申請**] ページの [**ユーザーレポート**] タブにエントリの次のプロパティ値が表示されます。

- **としてマーク**: 評決が含まれます。
- **マーク付き**: 値は **Automation です**。

メッセージがレビューのために Microsoft に自動的または手動で送信されたかどうか、またはメッセージが AIR によって調査されたかどうかに関わらず、判定は **[マーク済み]** プロパティに表示されます。 [**申請**] ページの [**ユーザーが報告した**] タブの詳細については、「[ユーザーが報告したメッセージのオプション管理](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#admin-options-for-user-reported-messages)」を参照してください。

### さらに詳しくは

Defender for Microsoft 365 での提出と調査の詳細については、次の記事を参照してください。

- [Office 365のMicrosoft Defenderでの自動調査と対応](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)
- [365 のMicrosoft Defenderでの自動調査の結果を表示する](https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results)
- [報告されたメッセージの管理者によるレビュー](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin-review-user-reported-messages)
- [Office 365 プラン 2 のMicrosoft Defenderでの自動調査と対応 (AIR) の例](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/air-view-investigation-results"} -->
## Defender for Office 365 Plan 2 の AIR の詳細と結果 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/air-view-investigation-results
- Service: defender-office-365
- Article date: 2024-07-10
- Summary: Office 365 プラン 2 のMicrosoft Defenderの自動調査と対応 (AIR) から入手できる情報について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365 プラン 2 のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-2-capabilities)を持つ Microsoft 365 組織では、[Defender for Office 365 の自動調査と対応 (AIR) からのアクティブな調査と完了した調査](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)の詳細は、Microsoft Defender ポータルの **[調査**] ページで入手できます。https://security.microsoft.com/airinvestigation。 調査の詳細により、最新の状態と (適切なアクセス許可を持つ) 保留中のアクションを承認する機能が提供されます。

ヒント

AIR の詳細と結果は、の https://security.microsoft.com/incidents] ページのMicrosoft Defender XDRでも確認できます。 詳細については、「 [統合された調査」ページを](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-results#new-unified-investigation-page)参照してください。

### はじめに把握しておくべき情報

- AIR のアクセス許可とライセンス要件については、「AIR に [必要なアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/air-about#required-permissions-and-licensing-for-air)」を参照してください。
- Email数は、調査時に計算されます。 調査ポップアップを開くと (基になるクエリに基づいて) 一部のカウントが再計算されます。

    次の電子メール数の値は調査時に計算され、変更されません。

    - [Email] タブでクラスター**をEmail**します。
    - 電子メール クラスターのポップアップに表示される電子メール数量の値。

    次の電子メール数の値は、調査の最初の分析後に受信された電子メール メッセージを反映しています。

    - 電子メール クラスターのポップアップの **[Email**] タブの下部に表示される電子メールの数。
    - エクスプローラーに表示される電子メールの数 (脅威エクスプローラー)

        たとえば、元の数が 10 個のメッセージを示す電子メール クラスターでは、調査分析フェーズの間にさらに 5 つのメッセージが届いた場合と、管理者が調査をレビューした場合に、合計 15 件のメール リストが表示されます。 同様に、以前の調査では、Office 365 プラン 2 のMicrosoft Defender内のデータは試用版の終了後 7 日後に期限切れになり、有料ライセンスの場合は 30 日後に期限切れになるため、Threat エクスプローラー クエリよりもメッセージ数が多くなる可能性があります。

        履歴と現在の電子メール メッセージの数は、次の情報を提供するために、さまざまなビューに表示されます。

        - 調査時の電子メール効果。
        - 現在の電子メールの効果は、修復の実行時までです。
- 電子メールの場合、調査の一環としてボリュームの異常の脅威が表示される場合があります。 *ボリュームの異常*は、調査イベントの時間の前後で、以前の時刻と比較して同様の電子メール メッセージが急増したことを示します。 電子メール トラフィックの急増と、特定のメッセージ プロパティ (件名、メッセージ本文、送信者ドメイン、送信者 IP など) の類似性は、通常、電子メール攻撃の開始を示します。 ただし、一括メール、スパム、正当なメール キャンペーンは、通常、これらの同じメッセージ プロパティを共有します。

### Defender for Office 365 Plan 2 の AIR からの調査

https://security.microsoft.comの Defender ポータルで、[**Email &コラボレーション**&gt;**Investigations**] に移動します。 または、[ **調査** ] ページに直接移動するには、 https://security.microsoft.com/airinvestigationを使用します。

既定では、昨日と今日の調査の詳細が表示されますが、日付範囲は変更できます。

[ **調査]** ページに次の情報が表示されます。 利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **ID**: 調査の一意の ID。 [ **[新しいウィンドウで開く** ] を選択して、[調査の詳細の表示] セクションの説明に従 って調査の詳細 を開きます。
- **状態**: 使用可能な状態の値については、「 調査の状態の値」 セクションで説明されています。
- **検出ソース**: この値は常に **Office365 です**。
- **調査**
- **Users**
- 移行に失敗したメールボックスの数です。
- **最終変更時刻**
- **脅威の数**
- **アクション数**
- **調査期間**

エントリを絞り込むには、**[フィルター]** を選択します。 次のフィルターは、表示される **[フィルター]** ポップアップで使用できます。

- **[調査の種類**] セクション: 次の値の 1 つ以上を選択します。
    - **手動調査**
    - **ユーザーが報告したメッセージ**
    - **Zapped ファイル**
    - **Zapped URL**
    - **URL 判定の変更**
    - **ユーザーが侵害された**
- **[時間範囲** ] セクション: [ **開始日]** と [ **終了日]** の値を選択します。 データは過去 72 日間利用できます。
- **[状態** ] セクション: [ 調査の状態の値] セクションで説明されている次の値の 1 つ以上を選択します。
    - **開始中**
    - **実行中**
    - **脅威が見つかりません**
    - **システムによって終了されました**
    - **保留中のアクション**
    - **脅威が検出されました**
    - **修復済み**
    - **部分的に修復**
    - **ユーザーによって終了**
    - **Failed**
    - **調整によってキューに入れられます**
    - **スロットルによって終了**

**[フィルター]** ポップアップで操作が終わったら、 **[適用]**を選択します。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

[ **検索** ] ボックスを使用して、ページ上の情報を検索します。 ボックスにテキストを入力し、Enter キーを押します。

**Export** を使用して、表示される情報を CSV ファイルに保存します。 既定のファイル名は [調査 - Microsoft Defender.csv] で、既定の場所はローカルのダウンロード フォルダーです。 エクスポートされたレポートがその場所に既に存在する場合は、ファイル名がインクリメントされます (たとえば、調査 - Microsoft Defender (1).csv)。

#### 調査の状態の値

調査の **状態** の値は、分析とアクションの進行状況を示します。 調査が実行されると、[ **状態]** の値が更新され、脅威が検出されたかどうか、およびアクションが承認されたかどうかを示します。

調査で使用される **Status** 値については、次の一覧で説明します。

- **失敗:** 少なくとも 1 つの調査アナライザーで、正常に完了できない問題が発生しました。

    修復アクションが承認された後に調査が失敗した場合、修復アクションは引き続き成功している可能性があります。 詳細については、 調査の詳細を参照してください。
- **脅威が見つかりません**: 調査が完了し、脅威が特定されませんでした (侵害されたユーザー アカウント、電子メール メッセージ、URL、またはファイル)。

    悪意のあるものが見逃された (偽陰性) と思われる場合は、[Threat エクスプローラー (エクスプローラー) を](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)使用してアクションを実行できます。
- **部分的に調査された** (以前は **脅威が見つかりました**): 自動調査で問題が検出されましたが、問題を解決するための特定の修復アクションはありません。 何らかの種類のユーザー アクティビティが特定されたが、クリーンアップ アクションが使用できない場合に発生します。 例には、次のいずれかのユーザー アクティビティが含まれます。

    - [データ損失防止 (DLP)](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp) イベント。
    - 異常を送信する電子メール。
    - マルウェアを送信しました。
    - フィッシングを送信しました。
    - 調査の結果、何もすることが見つかりませんでした。 例:
        - 修復する悪意のある URL、ファイル、電子メール メッセージはありません。
        - 修正するメールボックス アクティビティはありません (転送ルールや委任をオフにするなど)。

    悪意のあるものが見逃された (偽陰性) と思われる場合は、[Threat エクスプローラー (エクスプローラー) を](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)使用してアクションを実行できます。
- **部分的に修復:** 調査によって修復アクションが発生し、一部が承認されて完了しました。 その他のアクションは引き続き [承認待ちです](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)。
- **保留中のアクション**: 調査で脅威 (悪意のあるメール、悪意のある URL、危険なメールボックス設定など) が検出され、脅威を修復するためのアクションが [承認を待っています](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions)。

    保留中のアクションの一覧は、調査の実行時に増加する可能性があります。 調査の詳細を表示 して、他の項目がまだ完了待ちかどうかを確認します。
- **調整によってキューに入れる**: 調査がキューに保持されています。 他の調査が完了すると、キューに入った調査が開始されます。 調整は、サービス パフォーマンスの低下を回避するのに役立ちます。

    保留中のアクションでは、実行できる新しい調査の数を制限できます。 保留中の [アクションを承認または拒否](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions#approve-or-reject-pending-actions-from-the-investigations-page-in-defender-for-office-365)してください。
- **修復済み**: 調査が完了し、すべての修復アクションが承認されました (完全に修復されました)。

    承認済みの修復アクションには、アクションの実行を妨げるエラーが発生する可能性があります。 修復アクションが正常に完了したかどうかにかかわらず、調査の状態は変わりません。 詳細については、 調査の詳細を参照してください。
- **実行中**: 調査プロセスが進行中です。 この状態値は、保留中の [アクション](https://learn.microsoft.com/ja-jp/defender-office-365/air-review-approve-pending-completed-actions#approve-or-reject-pending-actions-from-the-investigations-page-in-defender-for-office-365) が承認されたときにも発生します。
- **開始**中: 調査がトリガーされ、実行の開始を待機しています。
- **システムによって終了:** 調査が停止しました。 例:

    - 保留中のアクションの有効期限が切れています (最大 1 週間使用できます)。
    - アクションが多すぎます。 たとえば、悪意のある URL をクリックするユーザーが多すぎると、すべてのアナライザーを実行する調査機能を超える可能性があるため、調査は停止します。

    アクションが実行される前に調査が停止した場合は、[脅威エクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を使用して脅威を見つけて対処してみてください。
- **スロットルによって終了**: 調査は、キューに長すぎる後に自動的に停止し、停止します。

    [Threat エクスプローラー (エクスプローラー) から調査を開始](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples#example-a-security-administrator-triggers-an-investigation-from-threat-explorer)できます。

### Defender for Office 365 Plan 2 で AIR から調査の詳細を表示する

の **[調査**] ページのエントリの **[ID**] 列の https://security.microsoft.com/airinvestigation] を選択すると、調査の詳細が表示された新しいページが開きます。

ページのタイルは、[調査**] ページの** **[調査** (名前)] の値です。 たとえば、**クリックされた URL の判定が悪意のある - &lt;URL&gt; に変更されました**。

ページのサブタイトルには、調査の **ID** と状態が含まれています。 たとえば、 **調査 #660b79 が完了しました - 修復済み**。

詳細ページの残りの部分には、調査に関する詳細情報を含む複数のタブが含まれています。 一部のタブは、すべての調査に共通しています。 その他のタブは、調査の性質と状態に基づいて使用できます。

タブについては、次のサブセクションで説明します。

[Image: Defender ポータルの調査の詳細ページのスクリーンショット。]

#### 調査の詳細の [調査グラフ] タブ

調査の詳細ページの [ **調査グラフ** ] タブは、調査の現在の状態と結果を視覚的に表す既定のタブです。

[ **調査グラフ** ] タブの [ **調査の概要** ] ウィンドウには、次の詳細が表示されます。

- **調査の状態のタイム ライン**セクション:
    - **開始**
    - **終了**: この値は、次の **Status**値に対してのみ存在します。
        - **脅威なし**
        - **部分的に修復**
        - **修復済み**
        - **システムによって終了**
        - **スロットルにより終了しました**
        - **ユーザーによって終了**
        - **脅威が見つかりました**
        - **Failed**
    - **Duration**
    - **保留中の合計時間**: この値は、最終的に承認または期限切れになった承認待ちの保留中のアクションを持つ調査にのみ表示されます。
- **調査の詳細**セクション:
    - **状態**: 調査の状態。 値が **[脅威が見つかりません**] の場合、セクションには他の値は存在しません。
    - **アラートの重大度**: **値 Low**、\*\*Medium、または **High**。
    - **カテゴリ**: アラート カテゴリ。
    - **検出ソース**: 通常、値は **MDO** です。

グラフ ウィンドウには、調査の要素とアクティビティの視覚的な表現が含まれています。 すべての調査に共通する要素もあれば、調査の性質と進捗状況に依存する要素もあります。

- **受信したアラート**: 関連するアラートを表示します。 [  ] を選択して、[ **アラート** ] タブに移動して詳細を確認します。
- **メールボックス**: 関連するメールボックスを表示します。 [  ] を選択して、[ **メールボックス** ] タブに移動して詳細を確認します。
- **分析されたエンティティ**: 調査中に分析された関連エンティティの数と種類を示します。 例:

    - URL
    - 電子メール メッセージ
    - Files
    - Emailクラスター。これには、悪意のある数と修復された数が含まれる可能性があります。

    詳細については、[  ] を選択して [ **エンティティ** ] タブに移動します。
- **証拠**: 見つかったエンティティの数を示します。 [  ] を選択して、[ **証拠** ] タブに移動して詳細を確認します。
- **承認待ち**: 管理者が推奨される手動修復アクション (電子メール メッセージの論理的な削除など) を実行するのをシステムが待機している時間を示します。 [  ] を選択して、[保留中の **アクション** ] タブに移動して詳細を確認します。

    管理者がアクションを実行すると、この項目は **[ユーザーの承認待ち]** に置き換えられます。
- **[ユーザーの承認を待機しました**]: 管理者が推奨される手動修復アクションを実行するのにかかった時間を示します。 [  ] を選択して、[保留中の **アクション履歴** ] タブに移動して詳細を確認します。
- **結果**: この項目は調査が完了した後に使用でき、ページ上の次の場所に複製されます。

    - グラフの中央。 アイコンを選択して [ **ログ** ] タブに移動します。
    - ページ タイトル内。
    - [**調査の概要**] ウィンドウ&gt; [**Investigation の詳細**] セクション&gt;**Status** 値。

    例:

    - **修復**
    - **システムによって終了:**
    - **脅威が見つかりません**
    - **部分的に調査**

        一部の結果では、レビューが必要な場合があります。 **[証拠**] タブと [**エンティティ]** タブを使用して、潜在的な問題を手動で調査して修復します。
    - **部分的に修復**

        問題により、一部の悪意のあるエンティティの修復が阻止されました。 **[証拠**] タブと [**エンティティ]** タブを使用して、潜在的な問題を手動で調査して修復します。

[Image: 調査の詳細ページの [調査グラフ] タブのスクリーンショット。]

#### 調査の詳細の [アラート] タブ

調査の詳細ページの [ **アラート** ] タブに、調査に関連するアラートが表示されます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列には、アスタリスク ^\*^でマークされます。

- **アラート名**^\*^
- **タグ**^\*^
- **重大 度**^\*^
- **インシデント名**^\*^
- **インシデント ID**^\*^
- **ステータス**^\*^
- **カテゴリ**^\*^
- **影響を受ける資産**
- **利用者**^\*^
- **サービス ソース**^\*^
- **検出ソース**
- **調査の状態**^\*^
- **最後のアクティビティ**^\*^
- **分類**^\*^
- **決定**
- **割り当て先**^\*^

行の **[アラート名** ] の値をクリックすると、アラートの詳細ページに移動します。 この詳細ページは、の **[アラート**] ページの対応するエントリの [https://security.microsoft.com/alerts名] の値をクリックする場合と同じです。 詳細については、「 [アラートの分析](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#analyze-an-alert)」を参照してください。

最初の列の横にある [**アラート名**] の値または [チェック] ボックス以外の行内の任意の場所をクリックすると、アラートの詳細ポップアップが開きます。 この詳細ポップアップは、[**アラート名**] の値以外の行内の任意の場所をクリックする場合や、の [https://security.microsoft.com/alerts] ページの対応するエントリの最初の列の横にある [チェック] ボックスをクリックする場合と同じです。

アラートの詳細ポップアップの上部で使用できるアクションは、アラートの性質に応じて、の [https://security.microsoft.com/alerts] ページの対応するアラートの詳細ポップアップで使用できるアクションと同じアクションが含まれます。 たとえば、**配信後に削除された悪意のある URL を含むメッセージEmail**という名前のアラートでは、アラートの詳細ポップアップで次のアクションを使用できます。

- **[アラート ページを開く**]: [アラート] ページのエントリの **[アラート名**] 値をクリックしたときと同じ開きます。 詳細については、「 [アラートの分析](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#analyze-an-alert)」を参照してください。
- **アラートの管理**: インシデントの詳細を表示および変更できる **[アラートの管理** ] ポップアップを開きます。 詳細については、「アラートの [管理](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts)」を参照してください。
- **エクスプローラーでメッセージを表示**する: **アラート ID** でフィルター処理された **[すべての電子メール**] ビューでエクスプローラー (脅威のエクスプローラー) を開きます。 脅威エクスプローラー**のすべてのメール** ビューの詳細については、「Threat エクスプローラー [のすべてのメール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#all-email-view-in-threat-explorer)」を参照してください。
- **その他のアクション**&gt;**アラートを別のインシデントにリンクする**: 開いた **別のインシデント ポップアップへのアラートのリンク** で、次のオプションを構成します。

    - 以下の値のうちの一つを選択します:
        - **新しいインシデントを作成する**
        - **既存のインシデントへのリンク**: 表示される [ **インシデント名または ID** ] ボックスに値の入力を開始して、既存のインシデントを検索して選択します。
    - **コメント**: 省略可能なコメントを入力します。

    [ **アラートを別のインシデントにリンク** する] ポップアップが完了したら、[保存] を選択 **します**
- **その他のアクション**&gt;**[アラートの調整**]: [ **アラートの調整]** ポップアップを開きます。 詳細については、「 [アラートを調整するためのルール条件の作成](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#create-rule-conditions-to-tune-alerts)」の「手順 3 以降」を参照してください。
- **その他のアクション**&gt;**Defender エキスパートに問い合わせ。** **Ask Defender Experts ポップアップを**開きます。 詳細については、「 [必要に応じてエキスパートと共同作業する](https://learn.microsoft.com/ja-jp/defender-xdr/experts-on-demand)」を参照してください。

#### 調査の詳細の [メールボックス] タブ

調査の詳細ページで、 **調査の一** 環としてメールボックスが検査された場合は、[メールボックス] タブを使用できます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **Username**
- **リスク レベル**
- **リスク要素**
- **危険なアクティビティ**
- **Upn**
- **Urn**

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、メールボックスの詳細ポップアップが開き、次の情報が表示されます。

- **判定**
- **表示名**
- **通常の電子メール アドレス**
- **UPN**
- **オブジェクト ID**
- **リスク レベル**
- **リスク要素**

[**ユーザーの詳細**] を選択して、Microsoft Defender XDRの [ユーザー エンティティ] ページを開きます。 詳細については、[Microsoft Defender XDRのユーザー エンティティ ページに関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)参照してください。

#### 調査の詳細の [証拠] タブ

調査の詳細ページの [ **証拠** ] タブには、分析された疑わしいエンティティと分析の結果が表示されます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列には、アスタリスク ^\*^でマークされます。

- **最初の表示**^\*^
- **エンティティ**^\*^
- **評決**^\*^
- **修復の状態**^\*^
- **状態の詳細**
- **影響を受けた資産**^\*^
- **検出元**^\*^
- **Threats**

エントリを絞り込むには、**[フィルター]** を選択します。 次のフィルターは、表示される **[フィルター]** ポップアップで使用できます。

- **エンティティ**: ボックスにエンティティ名の一部またはすべてを入力します。
- **判定**: 選択できる値は、タブの **[判定値** ] の値によって異なります。
- **検出元**: 選択できる値は、タブの **[検出元** ] の値によって異なります。

**[フィルター]** ポップアップで操作が終わったら、 **[適用]**を選択します。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、詳細ポップアップが開きます。 ポップアップで使用できる内容は、証拠の性質 (電子メール メッセージ、ファイル、URL など) によって異なります。

#### 調査の詳細の [エンティティ] タブ

調査の詳細ページの [ **エンティティ** ] タブには、調査中に検出および分析されたさまざまな種類のエンティティに関する詳細が表示されます。

[Image: 調査の詳細ページの [エンティティ] タブのスクリーンショット。]

[ **エンティティ** ] タブは、ビューの選択ウィンドウ (概要ビューと各エンティティの種類のビュー) と、そのビューの対応する詳細テーブルによって整理されます。

- **証拠の概要** ビュー: このビューが既定です。

    使用可能な列ヘッダーをクリックすると、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **エンティティの種類** (この値の選択を解除できません): インシデントに応じて、ビューの選択ウィンドウと同じ値が含まれます。 例:

        - **ファイル**
        - **Url**
        - **Email申請**
        - **メール**
        - **IP アドレス**
        - **Email クラスター**

        次の列は、各エンティティの種類 (行) の数を示しています。

        - **合計**
        - **修復済み**
        - **悪意**
        - **疑わしい**
        - **検証**
        - **脅威なし**
        - **不明**
        - **見つかりません**
        - **修復されない**
        - **部分的に修復**

    **[エンティティの種類**] 列の横にある [チェック] ボックス以外の行内の任意の場所をクリックすると、選択ページ (**電子メール**など) から関連ビューに移動します。
- **Files**ビュー: 使用可能な列ヘッダーをクリックして、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列には、アスタリスク ^\*^でマークされます。

    - **評決**^\*^
    - **修復の状態**^\*^
    - **状態の詳細**
    - **ファイル パス**^\*^
    - **ファイル名**^\*^ (この値の選択を解除することはできません)
    - **デバイス**^\*^
- **URL** ビュー: 使用可能な列ヘッダーをクリックすると、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **判定**
    - **修復の状態**
    - **住所** (この値の選択を解除することはできません)

    最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

    - **元の URL**
    - **検出** セクション
    - **[ドメインの詳細** ] セクション
    - **[登録者の連絡先情報** ] セクション
    - **URL の普及率 (過去 30 日間)** セクション

    URL に対する次のアクションは、ポップアップでも使用できます。

    - **URL ページを開く**
    - **分析のために送信する**
    - **インジケーターの管理**
    - **エクスプローラーで表示**
    - **検出する**
- **Email申請**ビュー: 使用可能な列ヘッダーをクリックして、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **判定**
    - **修復の状態**
    - **件名**
    - **Sender**
    - **[受信者]**
    - [**レポート作成者**]
    - **レポートの種類**

    最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

    - **Email申請の詳細**セクション

    メール送信の **Go ハント** アクションは、ポップアップでも使用できます。
- **電子メール** ビュー: 使用可能な列ヘッダーをクリックすると、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **判定**
    - **修復の状態**
    - **受信日Email** (この値の選択を解除することはできません)
    - **配信状態**
    - **件名**
    - **Sender**
    - **[受信者]**

    最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

    - **Email詳細**セクション

    [**電子メールの詳細]** を選択して、Defender for XDR のEmail エンティティ ページを表示します。

    ポップアップでは、電子メール メッセージに対する次のアクションも使用できます。

    - **検出する**
    - **エクスプローラーで開く**
- **IP アドレス** ビュー: 使用可能な列ヘッダーをクリックして、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **判定**
    - **修復の状態**
    - **住所** (この値の選択を解除することはできません)

    最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

    - **IP の詳細** セクション
    - **検出** セクション
    - **[organization デバイス] セクションで観察される IP**

    ポップアップでは、IP アドレスに対する次のアクションも使用できます。

    - **[IP アドレスを開く] ページ**
    - **インジケーターの追加**
    - **クラウド アプリの IP 設定を開く**
    - **アクティビティ ログで調査する**
    - **検出する**
- **Emailクラスター** ビュー: 使用可能な列ヘッダーをクリックして、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

    - **判定**
    - **修復の状態**
    - **メール クラスター名** (この値の選択を解除することはできません)
    - **Threats**
    - **メール数**
    - **Malware**
    - **フィッシング**
    - **信頼度の高いフィッシング**
    - **スパム**
    - **配信済み**
    - **ぽんこつ**
    - **交換**
    - **ブロック済み**
    - **メールボックス**
    - **メールボックスにありません**
    - **オンプレミス/外部**
    - **ボリュームの異常**

    最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

    - **Email クラスターの詳細**セクション
    - **[脅威]** セクション
    - **[最新の配送場所]** セクション
    - **[元の配送場所]** セクション

    ポップアップでは、電子メール クラスターに対する次のアクションも使用できます。

    - **検出する**
    - **エクスプローラーで開く**

#### 調査の詳細の [ログ] タブ

調査の詳細ページの [ **ログ** ] タブには、調査中に実行されたすべてのアクションが表示されます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列には、アスタリスク ^\*^でマークされます。

- **ID**
- **アクションの種類**
- **アクション**^\*^
- **ステータス**^\*^
- **デバイス名**^\*^
- **説明**^\*^
- **コメント**
- **作成された時間**
- **実行開始時刻**^\*^
- **期間**^\*^
- **保留中の期間**
- **キューに入った期間**

**Export** を使用して、表示される情報を CSV ファイルに保存します。 既定のファイル名は AirLogs.csv、既定の場所はローカルのダウンロード フォルダーです。 エクスポートされたレポートがその場所に既に存在する場合は、ファイル名がインクリメントされます (たとえば、AirLogs (1).csv)。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む概要ポップアップが開きます。

- **状態**
- **Create**
- **実行の開始**
- **Duration**
- **説明**

ヒント

詳細ポップアップを閉じずに他のエントリの詳細を確認するには、ポップアップ上部の **[前の項目]** および **[次の項目]** を使用します。

#### 調査の詳細の [保留中の承認] タブ

調査の詳細ページの [ **保留中の承認** ] タブには、承認の完了を待機している保留中のアクション (メッセージの論理的な削除など) が表示されます。

[ **保留中の承認** ] タブは、ビューの選択ウィンドウ (アクションの種類ごとのビュー) と、そのビューの対応する詳細テーブルによって整理されます。

- **論理的な削除メール**: 使用可能な列ヘッダーをクリックして、詳細テーブルのエントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列には、アスタリスク ^\*^でマークされます。
    - **調査 ID**
    - **最初の表示**
    - **詳細**
    - **メール数**
    - **Malware**
    - **フィッシング**
    - **高信頼フィッシング**
    - **スパム**
    - **配信済み**
    - **ぽんこつ**
    - **交換**
    - **ブロック済み**
    - **メールボックス**
    - **メールボックスにありません**
    - **オンプレミス/外部**
    - **メールボックス**
    - **エンティティの型**
    - **脅威の種類**
    - **件名**

**Export** を使用して、表示される情報を CSV ファイルに保存します。 既定のファイル名は AirActions.csv、既定の場所はローカルのダウンロード フォルダーです。 エクスポートされたレポートがその場所に既に存在する場合、ファイル名はインクリメントされます (たとえば、AirActions (1).csv)。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、次の情報を含む詳細ポップアップが開きます。

- **Email クラスターの詳細**セクション
    - **判定**
    - **修復の状態**
    - **メール数**
    - **名前**
    - **ボリュームの異常**
    - **クエリ時間**
- **[脅威**] セクション:
    - **脅威**: 電子メール クラスターで検出された脅威を要約します。 たとえば、「 `MaliciousUrl, HighConfPhish, Volume anomaly` 」のように入力します。
    - 電子メール クラスターで見つかった次の脅威の種類の数。
        - **Malware**
        - **フィッシング**
        - **高信頼フィッシング**
        - **スパム**
- **[最新の配信場所**] セクション: 電子メール クラスター内のメッセージの次の配信場所の数。
    - **メールボックス**
    - **メールボックスにありません**
    - **オンプレミス/外部**
- **[元の配信場所**] セクション: 電子メール クラスター内のメッセージの次の元の配信場所の数。
    - **配信済み**
    - **ぽんこつ**
    - **交換**
    - **ブロック済み**

ポップアップでは、電子メール メッセージに対する次のアクションも使用できます。

- **検出する**
- **エクスプローラーで開く**

**承認** と **Reject** については、次のサブセクションで説明します。

##### 調査の詳細の [保留中の承認] タブでアクションを承認する

調査の詳細ページの [**保留中の承認**] タブで、最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、保留中のアクションを選択します。

開く詳細ポップアップには、保留中のアクション ( **電子メールの論理的な削除**など) の名前が付けられます。 ポップアップの情報を読み取り、次のいずれかの値を選択します。

- **承認**します。
- **拒否**します。

ヒント

調査のすべてのアクションを承認または拒否すると、完全に閉じられます ( **[状態]** の値が **修復されます**)。 調査のすべてのアクションを承認または拒否しなかった場合、完全には閉じられません ( **[状態]** の値は **部分的に修復された**ままになります)。

すべてのアクションを承認する必要はありません。 推奨されるアクションに同意しない場合、またはorganizationで特定の種類のアクションが選択されていない場合は、アクションを拒否するか、アクションを実行しないでください。

#### 調査の詳細の [保留中のアクション履歴] タブ

調査の詳細ページの [ **保留中のアクション履歴** ] タブには、完了した保留中のアクションが表示されます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **アクションの種類**
- **待機時間**
- **エンティティ**
- **状態**
- **処理者**
- **Time**

**Export** を使用して、表示される情報を CSV ファイルに保存します。 既定のファイル名は AirActions.csv、既定の場所はローカルのダウンロード フォルダーです。 エクスポートされたレポートがその場所に既に存在する場合、ファイル名はインクリメントされます (たとえば、AirActions (1).csv)。

行の **[エンティティ** ] 値をクリックすると、詳細ポップアップが開き、電子メール クラスターに関する次の情報が表示されます。

- **Email クラスターの詳細**セクション
- **[脅威]** セクション
- **[最新の配送場所]** セクション
- **[元の配送場所]** セクション

ポップアップでは、電子メール クラスターに対する次のアクションも使用できます。

- **検出する**
- **エクスプローラーで開く**

最初の列の横にある [チェック] ボックス以外の行内の任意の場所をクリックするか、[**エンティティ**] の値をクリックすると、次の情報を含むアクション履歴の詳細ポップアップが開きます。

- **[概要**] セクション:
    - **状態**
    - **Create**
    - **実行の開始**
    - **説明**

### 調査に関連するアラートの詳細を表示する

特定の種類のアラートは、Microsoft 365 で自動調査をトリガーします。 詳細については、「 [脅威管理アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)」を参照してください。

1. Microsoft 365 Defender ポータルのhttps://security.microsoft.comで、[**アクション] & 申請**&gt;**[アクション センター]** に移動します。 または、 **アクション センター** ページに直接移動するには、 https://security.microsoft.com/action-center/を使用します。
2. [ **アクション センター** ] ページで、[ **保留中]** タブまたは **[履歴** ] タブを使用してアクションを見つけます。
3. [調査 ID] 列のリンクを選択して、テーブルからアクション **を選択** します。

調査の詳細ページが開きます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/alert-policies-defender-portal"} -->
## Microsoft Defender ポータルのアラート ポリシー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、Microsoft Defender ポータルの [アラート ポリシー] ページを使用して、指定したアクションが発生したときにアラートをトリガーするアラート ポリシーを表示および作成できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つ組織では、ユーザーがポリシーの条件に一致するアクションを実行すると、アラート ポリシーによってアラート ダッシュボードにアラートが生成されます。 アクティビティの監視に役立つ既定のアラート ポリシーは多数あります。 たとえば、既定のアラート ポリシーでは、Exchange Onlineでの管理者特権の割り当て、マルウェア攻撃、フィッシング キャンペーン、通常とは異なるレベルのファイル削除と外部共有を監視できます。

この記事では、Microsoft Defender ポータルの [アラート ポリシー] ページで**アラート ポリシー**を表示および作成する方法について説明します。 開始する前に、必要なアクセス許可 の前提条件を 確認してください。

### はじめに把握しておくべき情報

アラート ポリシーを表示または管理する前に、次の前提条件を確認してください。

- アラート ポリシーを表示または管理するには、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ** な場合。Defender ポータルにのみ影響し、PowerShell には影響しません):

        - *[アラート ポリシー] ページへの読み取り専用アクセス*: **セキュリティ操作/セキュリティ データ/セキュリティ データの基本 (読み取り)**。
        - *アラート ポリシーの管理*: **承認と設定 / セキュリティ設定 / 検出チューニング (管理)**。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):

        - *[脅威の管理] カテゴリでアラート ポリシーを作成および管理*します。 **組織の管理** ロール グループまたは **セキュリティ管理者** ロール グループのメンバーシップ。
        - *[脅威管理] カテゴリのアラートを表示* する: **セキュリティ閲覧者** ロール グループのメンバーシップ。
    - [Microsoft Entra権限](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal):**グローバル管理者**^\*^、**セキュリティ管理者**、**またはセキュリティリーダー**の役割に所属すると、ユーザーはMicrosoft 365の他の機能に必要な権限と権限を得られます。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- その他のアラート ポリシー カテゴリについては、「アラート [を表示するために必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#rbac-permissions-required-to-view-alerts)」を参照してください。

### 組み込みのアラート チューニング ルール

Microsoft Defenderには、一般的な無害な活動からの報告ノイズを減らすのに役立つ組み込みのアラートチューニングルールが含まれています。 これらの組み込みルールは、AIR 調査や電子メール通知などの他の機能に影響を与えずにアラートを抑制します。 AIR 調査で悪意のあるアクティビティまたは疑わしいアクティビティが検出された場合は、新しいアラートが再アクティブ化されます。

[Microsoft Defender portal](https://security.microsoft.com) で組み込みのアラート チューニング ルールを表示するには、**System**&gt;**Settings**&gt;**Microsoft Defender XDR**&gt;**Rules** セクションの &gt;**Alert tuning** に移動するか、 の https://security.microsoft.com/securitysettings/defender/alert_suppression ページに直接移動します。

これらのルールを確認して、Microsoft Defender ポータルに表示されるアラートに与える影響を理解してください。

重要

組み込みのアラートチューニングルールは [、カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview) や [カスタムTI](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)のアラートには適用されません。

注:

[Microsoft Security Copilotフィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)は、[アラートチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)によって抑制されたアラートを分類しません。 **自動解決 - ユーザーによりマルウェアまたはフィッシングとして報告されたメール** 組み込みのアラート チューニング ルールと、このアラートを抑制するカスタム チューニング ルールを必ず無効にしてください。

#### 内蔵のアラートチューニングルールを無効にしてください

組み込みのアラートチューニングルールを無効にするには、以下の手順に従ってください:

1. **アラートチューニング**ページで、組み込みルールを選択してください。
2. ルール詳細ペインで、**無効化**を選択します。

    [Image: 無効化アクションのある組み込みアラートチューニングルールの詳細ペインのスクリーンショットです。]

### アラート ポリシーを開く

https://security.microsoft.comのMicrosoft Defender ポータルで、**Email &コラボレーション**&gt;**ポリシー & ルール**&gt;**Alert ポリシー**に移動します。 または、[ **アラート ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/alertpoliciesv2を使用します。

[ **アラート ポリシー** ] ページでは、アラート ポリシーを表示および作成できます。 詳細については、「[Microsoft 365 のアラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-malware-policies-configure"} -->
## 電子メールのマルウェア対策ポリシーを構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、クラウド メールボックスのマルウェア対策ポリシーを表示、作成、変更、削除する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、電子メール メッセージはマルウェアから自動的に保護されます。 Microsoft では、電子メールに関連するマルウェア対策設定にマルウェア対策ポリシーを使用します。 詳細については、「[マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)」を参照してください。

既定のマルウェア対策ポリシーは、すべての受信者に自動的に適用されます。 細分性を高めるために、organization内の特定のユーザー、グループ、またはドメインに適用するカスタムマルウェア対策ポリシーを作成することもできます。

ヒント

既定のマルウェア対策ポリシーは、受信メールと送信メールに適用されます。 カスタムマルウェア対策ポリシーは、受信メールにのみ適用されます。

カスタムマルウェア対策ポリシーを作成して管理する代わりに、通常、すべてのユーザーをオンにして、Standardや厳格な事前設定されたセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

Office 365のMicrosoft Defenderでの脅威保護のしくみについては、「Office 365の[Microsoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。

マルウェア対策ポリシーは、Microsoft Defender ポータルまたは [powerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で構成できます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[マルウェア対策ポリシー]** ページに直接移動するには、https://security.microsoft.com/antimalwarev2 を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統合ロール ベース アクセス制御 (RBAC) (Email & collaboration の Defender for Office 365 と Exchange Online permissions の両方のトグルが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません): 承認と設定/セキュリティ設定/Core Security 設定 (管理) または 承認と設定/セキュリティ設定/Core Security 設定 (読み取り)。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**閲覧のみの組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- Microsoft 365 のメールに対するマルウェア対策ポリシーの推奨設定については、「 [マルウェア対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-malware-policy-settings)」を参照してください。

    ヒント

    既定またはカスタムのマルウェア対策ポリシーの設定は、受信者が[Standardまたは厳密に事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合は無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

### Microsoft Defender ポータルを使用してマルウェア対策ポリシーを作成する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**Email & collaboration**&gt;**Policies & rules**&gt;**Threat policies**&gt;**Anti-Malware** の **Policies** セクションに移動します。 **[マルウェア対策ポリシー]** ページに直接移動するには、https://security.microsoft.com/antimalwarev2 を使用します。
2. [ **マルウェア対策** ] ページで、[ **作成** ] を選択して、新しいマルウェア対策ポリシー ウィザードを開きます。
3. **［ポリシーの名前を設定する］** ページで、以下の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    [ **ポリシーに名前** を付けます] ページが完了したら、[ **次へ**] を選択します。
4. [ **ユーザーとドメイン** ] ページで、ポリシーが適用される内部受信者 (受信者の条件) を特定します。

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
    - **これらのユーザー、グループ、およびドメインを除外する**: ポリシーが適用される内部の受信者に関する例外 (受信者の例外) を追加するには、このオプションを選択して例外を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    [ **ユーザーとドメイン** ] ページが完了したら、[ **次へ**] を選択します。
5. **[保護の設定]** ページで、以下の設定を構成します。

    - **[保護設定]** セクション:

        - **マルウェアに対して 0 時間の自動消去を有効にする**: このオプションを選択すると、ZAP はマルウェアを含むメッセージを検疫します。 詳細については、「 [マルウェアの 0 時間自動消去 (ZAP)」を](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-malware)参照してください。
        - **一般的な添付ファイル フィルターを有効にする**: このオプションを選択すると、指定した添付ファイルを含むメッセージは、[ **これらのファイルの種類が見つかった場合** ] 設定に基づいて自動的に拒否 (既定) または検疫されます。

            - **[ファイルの種類の選択**]: このリンクを選択して一覧を変更します。 既定値と使用可能な値については、「 [マルウェア対策ポリシーの一般的な添付ファイル フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)」を参照してください。
            - **これらの型が見つかった場合**: 次のいずれかの値を選択します。
                - **配信不能レポート (NDR) を使用してメッセージを拒否する (** 既定値)
                - **メッセージを検疫する**
        - **検疫ポリシー**: マルウェアとして検疫されたメッセージに適用される検疫ポリシーを選択します。 既定では、AdminOnlyAccessPolicy という名前の検疫ポリシーがマルウェア検出に使用されます。 この検疫ポリシーの詳細については、「検疫ポリシー [の構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

            ヒント

            検疫通知は、AdminOnlyAccessPolicy という名前のポリシーで無効になります。 メッセージがマルウェアとして検疫された受信者に通知するには、検疫通知が有効になっている既存の検疫ポリシーを作成または使用します。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

            検疫ポリシーの構成方法に関係なく、受信者はマルウェアとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、マルウェアとして検疫されたメッセージのリリースのみを *要求* できます。
    - **通知**セクション:

        - **[管理通知**] セクション: 次のオプションのうち、なし、一方、または両方を選択します。

            - **内部送信者からの未配信メッセージについて管理者に通知する**: このオプションを選択した場合は、表示される **[管理メール アドレス**] ボックスに受信者のメール アドレスを入力します。
            - **外部送信者からの未配信メッセージについて管理者に通知する**: このオプションを選択した場合は、表示される **[管理メール アドレス**] ボックスに受信者のメール アドレスを入力します。

            ヒント

            管理者の通知は、マルウェアとして分類された*添付ファイル*についてのみ送信されます。

            マルウェア対策ポリシーに割り当てられた検疫ポリシーは、受信者がマルウェアとして検疫されたメッセージの電子メール通知を受信するかどうかを決定します。
        - **[通知のカスタマイズ** ] セクション: このセクションの設定を使用して、管理者の通知に使用されるメッセージ プロパティをカスタマイズします。

            - **カスタマイズされた通知テキストを使用する**: このオプションを選択した場合は、送信者の名前とメール アドレスを管理者の通知メッセージに指定するために表示される [ **差** 出人名] ボックスと [ **差** 出人アドレス] ボックスを使用します。
            - **[内部送信者からのメッセージの通知をカスタマイズする** ] セクション: 以前に [ **内部送信者からの配信不能メッセージについて管理者に通知**する] を選択した場合は、このセクションに表示される **[件名** ] ボックスと [ **メッセージ** ] ボックスを使用して、管理者通知メッセージの件名とメッセージ本文を指定します。
            - **[外部送信者からのメッセージの通知をカスタマイズする** ] セクション: 以前に [ **外部送信者からの配信不能メッセージについて管理者に通知**する] を選択した場合は、このセクションに表示される **[件名** ] ボックスと [ **メッセージ** ] ボックスを使用して、管理者通知メッセージの件名とメッセージ本文を指定します。

    [ **保護の設定** ] ページが完了したら、[ **次へ**] を選択します。
6. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー]** ページが完了したら、**[次へ]** を選択します。
7. [ **新しいマルウェア対策ポリシーの作成** ] ページで、リンクを選択してポリシーを表示したり、マルウェア対策ポリシーを表示したり、マルウェア対策ポリシーの詳細を確認したりできます。

    [ **新しいマルウェア対策ポリシーの作成** ] ページが完了したら、[完了] を選択 **します**。

    **[マルウェア対策**] ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用してマルウェア対策ポリシーの詳細を表示する

https://security.microsoft.com の Microsoft Defender ポータルで、**Email & collaboration**&gt;**Policies & rules**&gt;**Threat policies**&gt;**Anti-Malware** の **Policies** セクションに移動します。 [**マルウェア対策ポリシー**] ページに直接移動するには、https://security.microsoft.com/antimalwarev2 を使用します。

**[マルウェア対策]** ページでは、マルウェア対策ポリシーの一覧に以下のプロパティが表示されます。

- **名前**
- **状態**: 値は次のとおりです。
    - 既定のマルウェア対策ポリシーの**場合は常にオン**です。
    - その他のマルウェア対策ポリシーでは、**オン** または **オフ**。
- **優先度**: 詳細については、「 カスタムマルウェア対策ポリシーの優先順位を設定する 」セクションを参照してください。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定のマルウェア対策ポリシーを見つけます。

**[エクスポート]** を使用して、ポリシーの一覧を CSV ファイルにエクスポートします。

名前の横にあるチェック ボックス以外の行をどこでもクリックしてポリシーを選択し、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを残さずに他のマルウェア対策ポリシーの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

### Microsoft Defender ポータルを使用してマルウェア対策ポリシーに対するアクションを実行する

https://security.microsoft.com の Microsoft Defender ポータルで、**Email & collaboration**&gt;**Policies & rules**&gt;**Threat policies**&gt;**Anti-Malware** の **Policies** セクションに移動します。 **[マルウェア対策ポリシー]** ページに直接移動するには、https://security.microsoft.com/antimalwarev2 を使用します。

[ **マルウェア対策** ] ページで、次のいずれかの方法を使用してマルウェア対策ポリシーを選択します。

- 名前の横にあるチェックボックスを選択して、一覧からポリシーを選択します。 表示される **[その他のアクション]** のドロップダウン リストでは、次の操作が使用可能です。

    - **選択したポリシーを有効にします**。
    - **選択したポリシーを無効にします**。
    - **選択したポリシーを削除します**。

    [Image: ポリシーが選択され、[その他のアクション] コントロールが展開された [マルウェア対策] ページ。]
- 名前の横にあるチェック ボックス以外の行の任意の場所をクリックして、リストからポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

    - 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
    - **有効にする**、または**無効にする** (カスタム ポリシーのみ)
    - **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
    - **ポリシーを削除する** (カスタム ポリシーのみ)

    [Image: カスタムマルウェア対策ポリシーの詳細ポップアップ。]

使用可能なアクションには、ポリシー設定の変更、ポリシーの有効化または無効化、ポリシーの優先順位の変更、カスタム ポリシーの削除などがあります。 ポリシーの変更、有効化または無効化、優先度の設定、および削除については、マルウェア対策ポリシーの変更、カスタムマルウェア対策ポリシーの有効化または無効化、カスタムマルウェア対策ポリシーの優先順位の設定、およびカスタムマルウェア対策ポリシーの削除に関するページを参照してください。

#### Microsoft Defender ポータルを使用してマルウェア対策ポリシーを変更する

既定のマルウェア対策ポリシーまたはカスタム ポリシーを選択した後、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「Microsoft Defender ポータルを使用してマルウェア対策ポリシーを作成する」を参照してください。

既定のポリシーでは、ポリシー名を変更できず、受信者フィルターの設定もありません (ポリシーはすべての受信者に適用されます)。 ただし、ポリシー内のその他すべての設定は変更可能です。

**プリセット セキュリティ ポリシー**に関連付けられている、**Standard Preset Security Policy** および [Strict Preset Security Policy](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前のマルウェア対策ポリシーについては、詳細フライアウトでポリシー設定を変更することはできません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

#### Microsoft Defender ポータルを使用して、カスタムマルウェア対策ポリシーを有効または無効にする

既定のマルウェア対策ポリシーを無効にすることはできません (常に有効になっています)。

Standardおよび厳密な事前設定されたセキュリティ ポリシーに関連付けられているマルウェア対策ポリシーを有効または無効にすることはできません。  の https://security.microsoft.com/presetSecurityPolicies ページで、既定の標準または厳格セキュリティ ポリシーを、有効または無効にします。

有効なカスタムマルウェア対策ポリシー ( **[状態]** の値が **[オン**]) を選択した後、次のいずれかの方法を使用して無効にします。

- **[マルウェア対策]** ページで、[ **その他のアクション**&gt;**選択したポリシーを無効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[無効にする]** を選択します。

無効になっているカスタムマルウェア対策ポリシー ( **[状態]** の値が **[オフ**]) を選択した後、次のいずれかの方法を使用して有効にします。

- **[マルウェア対策] ページで** 、[ **その他のアクション**&gt;**選択したポリシーを有効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[有効にする]** を選択します。

[**マルウェア対策**] ページで、ポリシーの **[状態]** の値が **[オン] または [** **オフ] になりました**。

#### Microsoft Defender ポータルを使用して、カスタムマルウェア対策ポリシーの優先順位を設定する

マルウェア対策ポリシーは、[マルウェア **対策** ] ページに表示される順序で処理されます。

- **Strict プリセット セキュリティ ポリシーに関連付けられている Strict Preset Security Policy** という名前のマルウェア対策ポリシーは、常に最初に適用されます (Microsoft Defender ポータルで Strict プリセット セキュリティ ポリシーが[ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- Standard**プリセットセキュリティポリシーに**関連付けられたStandardプリセットセキュリティポリシーという名前のマルウェア対策ポリシーは、常に次に適用されます (Standardプリセットセキュリティポリシーが有効になっている場合)。
- カスタムマルウェア対策ポリシーは、次に優先順位で適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいポリシーは既存のカスタムポリシーの中で最も低い優先度 (最初は 0、次は 1 など) よりも低い優先順位で作成されます。
    - 2 つのポリシーが同じ優先度を持つことはできません。
- 既定のマルウェア対策ポリシーの優先度は常に **[最低]** であり、変更することはできません。

マルウェア対策保護は、最初のポリシー (その受信者の優先度が最も高いポリシー) が適用された後、受信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムマルウェア対策ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先順位を増減できます。

- **[マルウェア対策**] ページの **[優先度]** 値**が 0** のカスタム ポリシーには、詳細ポップアップの上部に **Decrease 優先度**アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

**[マルウェア対策**] ページに戻ると、一覧のポリシーの順序が更新された **[Priority**] 値と一致します。

#### Microsoft Defender ポータルを使用してカスタムマルウェア対策ポリシーを削除する

既定のマルウェア対策ポリシーや、**事前設定されたセキュリティ ポリシーに関連付けられているStandardプリセット セキュリティ ポリシー**と**厳密な事前設定されたセキュリティ ポリシー**という名前のマルウェア対策[ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を削除することはできません。

カスタムマルウェア対策ポリシーを選択した後、次のいずれかの方法を使用して削除します。

- **[マルウェア対策] ページで** 、[ **その他のアクション**&gt;**選択したポリシーを削除します**。
- **ポリシーの詳細ポップアップで**: ポップアップの上部にある **[削除ポリシー]** を選択します。

警告ダイアログが開いたら、**[はい]** を選択します。

[ **マルウェア対策** ] ページでは、削除されたポリシーは一覧に表示されなくなります。

### PowerShell を使用してマルウェア対策ポリシーを構成する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、マルウェア対策ポリシーの基本的な要素は次のとおりです。

- **マルウェア フィルター ポリシー**: 受信者の通知、送信者と管理者の通知、0 時間の自動消去 (ZAP)、および一般的な添付ファイルのフィルター設定を指定します。
- **マルウェア フィルター規則: マルウェア フィルター** ポリシーの優先度と受信者フィルター (ポリシーが適用されるユーザー) を指定します。

これらの 2 つの要素の違いは、Microsoft Defender ポータルでマルウェア対策ポリシーを管理する場合には明らかではありません。

- Defender ポータルでマルウェア対策ポリシーを作成すると、実際には、両方に同じ名前を使用して、マルウェア フィルター ルールと関連するマルウェア フィルター ポリシーが同時に作成されます。
- Defender ポータルでマルウェア対策ポリシーを変更すると、名前、優先度、有効または無効、および受信者フィルターに関連する設定によってマルウェア フィルター規則が変更されます。 その他の設定 (受信者通知、送信者と管理者の通知、ZAP、および一般的な添付ファイル フィルター) は、関連付けられているマルウェア フィルター ポリシーを変更します。
- Defender ポータルからマルウェア対策ポリシーを削除すると、マルウェア フィルター ルールと関連するマルウェア フィルター ポリシーが同時に削除されます。

PowerShell では、マルウェア フィルター ポリシーとマルウェア フィルター 規則の違いが明らかです。 マルウェア フィルター ポリシーは **、\*-MalwareFilterPolicy** コマンドレットを使用して管理し、 **\*-MalwareFilterRule** コマンドレットを使用してマルウェア フィルター規則を管理します。

- PowerShell では、最初にマルウェア フィルター ポリシーを作成してから、ルールが適用されるポリシーを識別するマルウェア フィルター 規則を作成します。
- PowerShell では、マルウェア フィルター ポリシーとマルウェア フィルター規則の設定を個別に変更します。
- PowerShell からマルウェア フィルター ポリシーを削除しても、対応するマルウェア フィルター規則は自動的に削除されません。その逆も同様です。

#### PowerShell を使用してマルウェア対策ポリシーを作成する

PowerShell では、2 段階の手順でマルウェア対策ポリシーを作成します。

1. マルウェア フィルター ポリシーを作成する。
2. マルウェア フィルター ルールを作成する (ルールの適用先のマルウェア フィルター ポリシーを指定します)。

**注意**:

- 新しいマルウェア フィルター ルールを作成して、それに既存の関連付けされていないマルウェア フィルター ポリシーを割り当てることができます。 1 つのマルウェア フィルター ルールを複数のマルウェア フィルター ポリシーに関連付けることはできません。
- PowerShell の新しいマルウェア対策ポリシーに対して構成できる設定は 2 つあります。この設定は、ポリシーを作成するまで、Microsoft Defender ポータルでは使用できません。
    - 新しいポリシーを無効の状態で作成します（*New-MalwareFilterRule* コマンドレットの `$false`）。
    - 作成時にポリシーの優先度を設定する ( *New-MalwareFilterRule*コマンドレットで &lt;**&gt;Number** を指定)。
- PowerShell で作成した新しいマルウェア フィルター ポリシーは、マルウェア フィルター 規則にポリシーを割り当てるまで、Microsoft Defender ポータルに表示されません。

##### 手順 1: PowerShell を使用してマルウェア フィルター ポリシーを構成する

マルウェア フィルター ポリシーを作成するには、次の構文を使用します。

```PowerShell
New-MalwareFilterPolicy -Name "<PolicyName>" [-AdminDisplayName "<OptionalComments>"] [-EnableFileFilter <$true | $false>] [-FileTypeAction <Reject | Quarantine>] [-FileTypes FileType1,FileType2,...FileTypeN] [-CustomNotifications <$true | $false>] [<Inbound notification options>] [<Outbound notification options>]  [-QuarantineTag <QuarantineTagName>]
```

この例では、次に示す設定で Contoso Malware Filter Policy という新しいマルウェア フィルター ポリシーを作成します。

- 内部送信者からのメッセージでマルウェアが検出されたときに `admin@contoso.com` に通知します。
- 一般的な添付ファイル フィルターが有効 (`-EnableFileFilter $true`) され、ファイルの種類の既定の一覧が使用されます ( *FileTypes* パラメーターは使用しません)。
- 共通添付ファイル フィルターによって検出されたメッセージは NDR で拒否されます ( *FileTypeAction* パラメーターは使用せず、既定値は `Reject`)。
- マルウェア検出のための既定の検疫ポリシーが使用されます ( *QuarantineTag* パラメーターは使用していません)。

```PowerShell
New-MalwareFilterPolicy -Name "Contoso Malware Filter Policy" -EnableFileFilter $true -EnableInternalSenderAdminNotifications $true -InternalSenderAdminAddress admin@contoso.com
```

構文とパラメーターの詳細については、「[New-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-malwarefilterpolicy)」を参照してください。

##### 手順 2: PowerShell を使用してマルウェア フィルター ポリシーを作成する

マルウェア フィルター ルールを作成するには、次の構文を使用します。

```PowerShell
New-MalwareFilterRule -Name "<RuleName>" -MalwareFilterPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"]
```

この例では、次に示す設定で Contoso Recipients という新しいマルウェア フィルター ルールを作成します。

- Contoso Malware Filter Policy という名前のマルウェア フィルター ポリシーは、そのルールに関連付けられています。
- contoso.com ドメイン内の受信者にルールを適用する。

```PowerShell
New-MalwareFilterRule -Name "Contoso Recipients" -MalwareFilterPolicy "Contoso Malware Filter Policy" -RecipientDomainIs contoso.com
```

構文とパラメーターの詳細については、「[New-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-malwarefilterrule)」を参照してください。

#### PowerShell を使用してマルウェア フィルター ポリシーを表示する

すべてのマルウェア フィルター ポリシーの要約リストを返すには、次のコマンドを実行します。

```PowerShell
Get-MalwareFilterPolicy
```

特定のマルウェア フィルター ポリシーに関する詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-MalwareFilterPolicy -Identity "<PolicyName>" | Format-List [<Specific properties to view>]
```

この例では、Executives という名前のマルウェア フィルター ポリシーのすべてのプロパティ値を返します。

```PowerShell
Get-MalwareFilterPolicy -Identity "Executives" | Format-List
```

この例では、同じポリシーの指定したプロパティのみを戻します。

```PowerShell
Get-MalwareFilterPolicy -Identity "Executives" | Format-List Action,AdminDisplayName,CustomNotifications,Enable*Notifications
```

構文とパラメーターの詳細については、「[Get-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-malwarefilterpolicy)」を参照してください。

#### PowerShell を使用してマルウェア フィルター ルールを表示する

すべてのマルウェア フィルター ルールの要約リストを返すには、次のコマンドを実行します。

```PowerShell
Get-MalwareFilterRule
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```PowerShell
Get-MalwareFilterRule -State Disabled
```

```PowerShell
Get-MalwareFilterRule -State Enabled
```

特定のマルウェア フィルター ルールの詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-MalwareFilterRule -Identity "<RuleName>" | Format-List [<Specific properties to view>]
```

この例では、Executives というマルウェア フィルター ルールのすべてのプロパティの値を返します。

```PowerShell
Get-MalwareFilterRule -Identity "Executives" | Format-List
```

この例では、同じルールの指定されたプロパティのみを返します。

```PowerShell
Get-MalwareFilterRule -Identity "Executives" | Format-List Name,Priority,State,MalwareFilterPolicy,*Is,*SentTo,*MemberOf
```

構文とパラメーターの詳細については、「[Get-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-malwarefilterrule)」を参照してください。

#### PowerShell を使用してマルウェア フィルター ポリシーを変更する

次の項目以外は、「 手順 1: PowerShell を使用してマルウェア フィルター ポリシーを作成する」の説明に従って、PowerShell でマルウェア フィルター ポリシーを変更する場合と同じ設定を使用できます。

- 特定のポリシーを既定のポリシー (全員に適用され、変更できない*最低*の優先度を持ち、削除することはできない) に切り替える **MakeDefault** スイッチは、PowerShell でマルウェア フィルター ポリシーを変更するときにのみ使用できます。
- マルウェア フィルター ポリシーの名前を変更することはできません (**Set-MalwareFilterPolicy** コマンドレットには *Name* パラメーターがありません)。 Microsoft Defender ポータルでマルウェア対策ポリシーの名前を変更する場合は、マルウェア フィルター*規則*の名前のみを変更します。

マルウェア フィルター ポリシーを変更するには、次の構文を使用します。

```PowerShell
Set-MalwareFilterPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-malwarefilterpolicy)」を参照してください。

ヒント

マルウェア対策フィルター ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用して、マルウェア対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-malware-policies-in-powershell)」を参照してください。

#### PowerShell を使用してマルウェア フィルター ルールを変更する

PowerShell でマルウェア フィルター ルールを変更するときに使用できない唯一の設定は、無効なルールの作成を可能にする *Enabled* パラメーターです。 既存のマルウェア フィルター ルールを有効または無効にするには、次のセクションを参照してください。

それ以外の場合、PowerShell でマルウェア フィルター規則を変更しても追加の設定は使用できません。 「手順 2: PowerShell を使用してマルウェア フィルタールールを作成する」の説明に従って、ルールを作成する場合と同じ設定を使用できます。

マルウェア フィルター ルールを変更するには、次の構文を使用します。

```PowerShell
Set-MalwareFilterRule -Identity "<RuleName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-malwarefilterrule)」を参照してください。

#### PowerShell を使ってマルウェア フィルター ルールを有効または無効にする

PowerShell でマルウェア フィルター ルールを有効または無効にすると、すべてのマルウェア対策ポリシー (マルウェア フィルター ルールおよび割り当てられているマルウェア フィルター ポリシー) が有効または無効になります。 既定のマルウェア対策ポリシー (常にすべての受信者に適用) を有効または無効にすることはできません。

PowerShell でマルウェア フィルター ルールを有効または無効にするには、次の構文を使用します。

```PowerShell
<Enable-MalwareFilterRule | Disable-MalwareFilterRule> -Identity "<RuleName>"
```

この例では、Marketing Department というマルウェア フィルター ルールを無効化します。

```PowerShell
Disable-MalwareFilterRule -Identity "Marketing Department"
```

この例では、同じルールを有効にします。

```PowerShell
Enable-MalwareFilterRule -Identity "Marketing Department"
```

詳細な構文およびパラメーターの情報については、[Enable-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-malwarefilterrule) と [Disable-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-malwarefilterrule).を参照してください。

#### PowerShell を使用してマルウェア フィルター ルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell でマルウェア フィルター ルールの優先度を設定するには、次の構文を使用します。

```PowerShell
Set-MalwareFilterRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```PowerShell
Set-MalwareFilterRule -Identity "Marketing Department" -Priority 2
```

ヒント

新しく作成したルールの優先度を設定するには、*New-MalwareFilterRule* コマンドレットの **Priority** パラメーターを使用します。

既定のマルウェア フィルター ポリシーには、対応するマルウェア フィルター ルールがありません。また、常に、**最低**の優先度が設定されており、変更はできません。

#### PowerShell を使用してマルウェア フィルター ポリシーを削除する

Warning

マルウェア フィルター ポリシーを削除しても、対応するマルウェア フィルタールールは削除されません。 必要に応じて、ルールを個別に削除する必要があります。

PowerShell でマルウェア フィルター ポリシーを削除するには、次の構文を使用します。

```PowerShell
Remove-MalwareFilterPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department というマルウェア フィルター ポリシーを削除します。

```PowerShell
Remove-MalwareFilterPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-malwarefilterpolicy)」を参照してください。

#### PowerShell を使用してマルウェア フィルター ルールを削除する

Warning

マルウェア フィルター ルールを削除しても、対応するマルウェア フィルター ポリシーは削除されません。 必要に応じて、ポリシーを個別に削除する必要があります。

PowerShell でマルウェア フィルター ルールを削除するには、次の構文を使用します。

```PowerShell
Remove-MalwareFilterRule -Identity "<PolicyName>"
```

この例では、Marketing Department というマルウェア フィルター ルールを削除します。

```PowerShell
Remove-MalwareFilterRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-malwarefilterrule)」を参照してください。

### これらの手順が正常に機能したことをどうやって確認できますか？

#### EICAR.TXT ファイルを使用してマルウェア対策ポリシー設定を確認する

重要

EICAR.TXT ファイルはウイルスではありません。 欧州コンピュータウイルス対策研究所(EICAR)は、ウイルス対策ソリューションを安全にテストするためにこのファイルを開発しました。

1. メモ帳を開き、次のテキストを空白のファイルに貼り付けます。

    ```Text
    X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*
    ```

    これらの文字がファイル内の唯一のテキストであることを確認してください。 ファイル サイズは 68 バイトです。
2. ファイルを EICAR.TXT として保存する

    デスクトップウイルス対策プログラムでは、ファイルが検疫されないようにするために、EICAR.TXT をスキャンから除外してください。
3. EICAR.TXT ファイルを添付ファイルとして含む電子メール メッセージを送信します。

    - ファイルを自動的にブロックしない電子メール クライアントを使用します。
    - アウトバウンド スパムを自動的にブロックしないメール サービスを使用します。
4. マルウェア対策ポリシー設定を使用して、テストする次のシナリオを決定します。

    - 内部メールボックスから内部受信者にメールを送信します。
    - 内部メールボックスから外部受信者にメールを送信します。
    - 外部メールボックスから内部受信者にメールを送信します。
5. メッセージが検疫されたことを確認し、マルウェア対策ポリシー設定に基づいて管理者通知の結果を確認します。 たとえば、指定した管理者メール アドレスは、既定またはカスタマイズされた通知メッセージを使用して、内部または外部のメッセージ送信者に対して通知されます。
6. テストが完了した後に EICAR.TXT ファイルを削除します (他のユーザーに不必要に警告しないようにします)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-malware-protection-about"} -->
## Microsoft 365 での電子メールのマルウェア対策保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about
- Service: defender-office-365
- Article date: 2026-06-09
- Summary: 管理者は、Microsoft 365 のウイルス、スパイウェア、ランサムウェアから保護するマルウェア対策メール保護とマルウェア対策ポリシーについて学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、電子メールのマルウェア対策保護が既定でオンになっています。 マルウェアの主なカテゴリーには次のようなものがあります。

- 他のプログラムやデータに感染し、感染するプログラムを探しているコンピュータまたはネットワークを介して広がる**ウイルス**。
- サインイン情報や個人データなどの個人情報を収集し、作成者に送信する**スパイウェア**。
- **ランサムウェア**は、データを暗号化し、暗号化解除のための支払いを要求します。 マルウェア対策ソフトウェアは、暗号化されたファイルの暗号化を解除するのに役立ちませんが、ランサムウェアに関連付けられているマルウェア ペイロードを検出できます。

Microsoft 365 の電子メールに対するマルウェア対策保護は多層化されており、organizationに侵入または流出するすべての既知のマルウェアをキャッチするように設計されています。 次のオプションは、マルウェア対策保護を提供します。

- **マルウェアに対する多層防御**: 電子メールのマルウェア対策スキャンは、既知と未知の両方の脅威から保護するのに役立ちます。 Microsoft のマルウェア対策には、マルウェアの発生の初期段階でも保護を提供する強力なヒューリスティック検出が含まれています。
- **リアルタイムの脅威対応**: 一部の大規模感染時に、マルウェア対策チームは、定義が使用可能になる前であっても、脅威を検出する高度なポリシー ルールを記述するために、ウイルスやその他の形式のマルウェアに関する十分な情報を持っている可能性があります。 これらのルールは、グローバル ネットワークで 2 時間ごとに公開されるため、各組織はそれを使用して攻撃に対する保護層をさらに強化できます。
- **マルウェア対策の迅速な展開**: マルウェア対策チームは、マルウェアの定義とパッチを一般公開する前に受信および統合できます。

Microsoft 365 は、添付ファイルにマルウェアが見つかった場合にメッセージ^\*^検疫します。 受信者が検疫されたメッセージを表示できるか、それ以外の方法で操作できるかは、 *検疫ポリシー*によって制御されます。 既定では、マルウェアが原因で検疫されたメッセージは、管理者のみが表示および解放できます。 管理者が構成する使用可能な設定に関係なく、ユーザーは独自の検疫済みマルウェア メッセージを解放できません。 詳細については、次の記事を参照してください。

^\*^ 高度な配信ポリシーで識別される SecOps メールボックスでは、マルウェアのフィルター処理はスキップされます。 詳細については、「 [Microsoft 以外のフィッシング シミュレーションと SecOps メールボックスへの電子メール配信の高度な配信ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)」を参照してください。

- [検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)
- [検疫されたメッセージとファイルを管理者として管理します](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)。

マルウェア対策ポリシーには、 *一般的な添付ファイル フィルター*も含まれています。 指定したファイルの種類を含むメッセージは、ポリシー設定に基づいて自動的に拒否 (既定) または検疫されます。 詳細については、この記事の後半 の「マルウェア対策ポリシーの一般的な添付ファイル フィルター 」セクションを参照してください。

マルウェア対策保護の詳細については、「 [よく寄せられる質問: マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq)」を参照してください。

既定のマルウェア対策ポリシーを構成し、カスタムマルウェア対策ポリシーを作成、変更、削除するには、「 [マルウェア対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)する」を参照してください。 「マルウェア対策ポリシー設定」の説明に従って、Standardと厳格な[事前設定のセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では、マルウェア[対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-malware-policy-settings)が既に構成されており、変更できません。

ヒント

マルウェアの判定に同意しない場合は、メッセージの添付ファイルを誤検知 (不適切とマークされた良好な添付ファイル) または偽陰性 (無効な添付ファイルが許可されている) として Microsoft に報告できます。 詳細については、「[不審なメールまたはファイルを Microsoft に報告操作方法」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)参照してください。

### マルウェア対策ポリシー

マルウェア対策ポリシーは、マルウェア検出の構成可能な設定と通知オプションを制御します。 マルウェア対策ポリシーの重要な設定については、次のサブセクションで説明します。

#### マルウェア対策ポリシーの受信者フィルター

受信者フィルターでは、条件と例外を使用して、ポリシーが適用される内部受信者を識別します。 カスタム ポリシーでは、少なくとも 1 つの条件が必要です。 条件と例外は、既定のポリシーでは使用できません (既定のポリシーはすべての受信者に適用されます)。 条件や例外には次のプロパティを使用できます:

- **ユーザー**: 1 つ以上のメールボックス、またはorganization内のメール ユーザー。
- **グループ**:
    - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
    - 指定した Microsoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
- **ドメイン**: Microsoft 365 で構成されている 1 つ以上の[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)。 受信者のプライマリ メール アドレスは、指定したドメイン内にあります。

各条件や例外は 1 回しか使用できませんが、条件や例外には複数の値を含めることができます:

- **同じ条件や例外**に複数の**値**がある場合は、OR ロジック (たとえば、*&lt;recipent1&gt;* または *&lt;recipent2&gt;*) を使用します:

    - **条件**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーが適用されます。
    - **例外**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーは適用されません。
- さまざまな**種類の例外**では、OR ロジック (たとえば、*&lt;recipient1&gt;* または *&lt;group1 のメンバー&gt;*、または *&lt;domain1のメンバー&gt;*) を使用します。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。
- さまざまな**種類の条件**で AND ロジックが使用されます。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

    - ユーザー: `romain@contoso.com`
    - グループ: 役員

    ポリシーは、役員グループのメンバーである場合`romain@contoso.com`、 に適用されます。 それ以外の場合、ポリシーは適用されません。

#### マルウェア対策ポリシーの一般的な添付ファイル フィルター

一部の種類のファイルは、電子メールに適していません (実行可能ファイルなど)。 マルウェアのためにこれらのファイルをスキャンするのではなく、なぜそれらすべてをブロックしないのですか? そこで、一般的な添付ファイル フィルターが表示されます。 一般的な添付ファイル フィルターで指定したファイルの種類が検出されたら、 **配信不能レポート (NDR) (既定値) を使用してメッセージを拒否** するか、 **メッセージを検疫**することができます。 ブロックは管理者が定義したポリシーからのメッセージであるため、これらのメッセージはマルウェアの判定を受け取りません。

既定のファイルの種類の一覧は、既定のマルウェア対策ポリシー、作成したカスタムマルウェア対策ポリシー、および Standard および Strict [プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)のマルウェア対策ポリシーで使用されます。

Microsoft Defender ポータルでは、Microsoft Defender ポータルでマルウェア対策ポリシーを作成または変更するときに、追加のファイルの種類の一覧から選択したり、独自の値を追加したりできます。

- **既定のファイルの種類**: `ace, ani, apk, app, appx, arj, bat, cab, cmd, com, deb, dex, dll, docm, elf, exe, hta, img, iso, jar, jnlp, kext, lha, lib, library, lnk, lzh, macho, msc, msi, msix, msp, mst, pif, ppa, ppam, reg, rev, scf, scr, sct, sys, uif, vb, vbe, vbs, vxd, wsc, wsf, wsh, xll, xz, z`。
- **Defender ポータルで選択するその他のファイルの種類**: `7z, 7zip, accdb, accde, action, ade, adp, appxbundle, asf, asp, aspx, avi, bas, bin, bundle, bz, bz2, bzip2, caction, cer, chm, command, cpl, crt, csh, css, der, dgz, dmg, doc, docx, dos, dot, dotm, dtox [sic], dylib, font, fxp, gadget, gz, gzip, hlp, Hta, htm, html, imp, inf, ins, ipa, isp, its, js, jse, ksh, Lnk, lqy, mad, maf, mag, mam, maq, mar, mas, mat, mau, mav, maw, mda, mdb, mde, mdt, mdw, mdz, mht, mhtml, mscompress, msh, msh1, msh1xml, msh2, msh2xml, mshxml, msixbundle, o, obj, odp, ods, odt, one, onenote, ops, os2, package, pages, pbix, pcd, pdb, pdf, php, pkg, plg, plugin, pps, ppsm, ppsx, ppt, pptm, pptx, prf, prg, ps1, ps1xml, ps2, ps2xml, psc1, psc2, pst, pub, py, rar, rpm, rtf, scpt, service, sh, shb, shs, shtm, shx, so, tar, tarz, terminal, tgz, tmp, tool, url, vhd, vsd, vsdm, vsdx, vsmacros, vss, vssx, vst, vstm, vstx, vsw, w16, workflow, ws, xhtml, xla, xlam, xls, xlsb, xlsm, xlsx, xlt, xltm, xltx, xnk, zi, zip, zipx`。

##### 一般的な添付ファイル フィルターでの True 型の一致

一般的な添付ファイル フィルターでは、ファイル名拡張子に関係なく、ベスト エフォートの true 型照合を使用してファイルの種類を検出します。 True 型の一致では、ファイルの特性を使用して実際のファイルの種類 (ファイルの先頭と末尾のバイトなど) を決定します。 たとえば、 `exe` ファイルの名前が `txt` ファイル名拡張子で変更された場合、一般的な添付ファイル フィルターはファイルを `exe` ファイルとして検出します。

一般的な添付ファイル フィルターの True 型照合では、次のファイルの種類がサポートされています。

`7zip, ace, adoc, ani, arc, arj, asf, asice, avi, bmp, bz, bz2, cab, cda, chm, deb, dex, dll, dmg, doc, docm, docx, dot, dotm, dotx, dwg, eml, eps, epub, excelml, exe, fluid, gif, gzip, heic, heif, html, hyper, icon, ics, infopathml, jar, javabytecode, jnlp, jpeg, json, lib, lnk, lzh, lzma, macho, mhtml, mp3, mp4, mpeg, mpp, msaccess, mscompress, msg, msp, musx, nws, obd, obj, obt, odbcexcel, odc, odf, odg, odi, odm, odp, ods, odt, one, otc, otf, otg, oth, oti, otp, ots, ott, pal, pcx, pdf, pfb, pfile, pif, png, pointpub, pot, potm, potx, powerpointml, ppam, pps, ppsm, ppsx, ppt, pptm, pptx, ps, pub, qcp, quicktime, rar, rar4, riff, rmi, rpm, rpmsg, rtf, smime, swf, tar, tiff, tlb, tnef, ttf, txt, vcf, vcs, vdw, vdx, vsd, vsdm, vsdx, vss, vssm, vssx, vst, vstm, vstx, vsx, vtt, vtx, wav, webp, whiteboard, wmf, woff, woff2, word2, wordml, xar, xlam, xlb, xlc, xls, xlsb, xlsm, xlsx, xlt, xltm, xltx, xml, xps, xz, z, zip, zoo`

true 型の一致が失敗した場合、またはファイルの種類でサポートされていない場合は、単純な拡張照合が使用されます。

#### マルウェア対策ポリシーでの 0 時間自動消去 (ZAP)

マルウェア検疫の ZAP は、Exchange Onlineメールボックスに配信された*後*にマルウェアが含まれていることが検出されたメッセージを検疫します。 既定では、マルウェアに対する ZAP が有効になっていて、オンのままにしておくことをお勧めします。 詳細については、「 [マルウェアの 0 時間自動消去 (ZAP)」を](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-malware)参照してください。

#### マルウェア対策ポリシーの検疫ポリシー

検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 既定では、受信者はマルウェアとして検疫されたメッセージの通知を受け取りません。また、管理者が構成する使用可能な設定に関係なく、ユーザーは独自の検疫済みマルウェア メッセージを解放できません。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

#### マルウェア対策ポリシーの管理通知

追加の受信者 (管理者) を指定して、内部または外部の送信者からのメッセージで検出されたマルウェアの通知を受信できます。 内部通知と外部通知の **送信元アドレス**、 **件名**、 **およびメッセージ テキスト** をカスタマイズできます。

これらの設定は、既定では既定のマルウェア対策ポリシーや、Standardまたは厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では構成されません。

ヒント

管理者の通知は、マルウェアとして分類された*添付ファイル*についてのみ送信されます。

マルウェア対策ポリシーに割り当てられた検疫ポリシーは、受信者がマルウェアとして検疫されたメッセージの電子メール通知を受信するかどうかを決定します。

#### マルウェア対策ポリシーの優先順位

事前設定されたセキュリティ ポリシーが[有効になっている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合は、カスタムマルウェア対策ポリシーまたは既定のポリシーの前に、Standardと厳密な事前設定されたセキュリティ ポリシーが適用されます。 複数のカスタムマルウェア対策ポリシーを作成する場合は、ポリシー アプリケーションの順序を指定できます。 ポリシー処理は、最初の対象ポリシー (その受信者の優先度が最も高いポリシー) を適用した後、適格な受信者に対して停止します。

優先順位の順序と複数のポリシーの評価方法の詳細については、「[電子メール保護の順序と優先順位」および](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)[「事前設定されたセキュリティ ポリシーやその他のポリシーの優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)」を参照してください。

### 既定のマルウェア対策ポリシー

すべてのorganizationには、Default という名前の組み込みのマルウェア対策ポリシーがあり、次のプロパティがあります。

- ポリシーは既定のポリシー (**IsDefault** のプロパティが `True` の値になっている) であり、既定のポリシーを削除することはできません。
- ポリシーは、organization内のすべての受信者に自動的に適用され、オフにすることはできません。
- ポリシーは常に最後に適用されます ( **[優先度** ] の値は **[最低]** であり、変更することはできません)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-malware-protection-faq"} -->
## マルウェア対策保護に関する FAQ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq
- Service: defender-office-365
- Article date: 2024-01-17
- Summary: 管理者は、Microsoft 365 で電子メールのマルウェア対策保護に関してよく寄せられる質問と回答を表示できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

**適用対象**

- [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)
- [Microsoft Defender for Office 365 プラン 1 およびプラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

この記事では、クラウド メールボックスを使用した Microsoft 365 組織のメールに対するマルウェア対策に関してよく寄せられる質問と回答について説明します。

検疫に関する質問と回答については、「[検疫に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-faq)」を参照してください。

スパム対策保護に関する質問と回答については、「 [よく寄せられる質問: スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq)」を参照してください。

なりすまし対策保護に関する質問と回答については、「 [なりすまし対策保護に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-faq)」を参照してください。

### マルウェアに対抗するサービスを構成および使用する際の推奨されるベスト プラクティスについて教えてください。

[マルウェア対策ポリシー設定に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-malware-policy-settings)参照してください。

### マルウェア定義はどのくらいの頻度で更新されますか?

各サーバーは 1 時間間隔でマルウェア対策パートナーからの新しいマルウェア定義の有無を確認しています。

### マルウェア対策パートナーの数はいくつですか? 使用するマルウェア エンジンを選択できますか?

2024 年 7 月の時点で、メッセージは Microsoft マルウェア対策エンジンでのみスキャンされます。

### マルウェア スキャンが実行される場所はどこですか?

メールボックス (転送中のメッセージ) との間で送受信されるメッセージ内のマルウェアをスキャンします。 Exchange Onlineメールボックスの場合、マルウェアが既に配信されているメッセージをスキャンするための [0 時間の自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-malware) もあります。 メールボックスからメッセージを再送信した場合は、もう一度スキャンされます (転送中のため)。

### マルウェア対策ポリシーを変更した場合、変更を保存してからその変更が反映されるまで、どれ位かかりますか?

変更が有効になるまでに最大 1 時間かかる場合があります。

### このサービスは、マルウェアを検出するために、内部メッセージをスキャンしますか?

クラウド メールボックスを持つ Microsoft 365 組織の場合、サービスは、内部受信者間で送信されたメッセージを含むすべての受信メッセージと送信メッセージのマルウェアをスキャンします。

### ヒューリスティック スキャンは有効になっていますか?

はい。 ヒューリスティック スキャンは、既知の (署名の一致) と不明な (疑わしい) マルウェアの両方をスキャンします。

### サービスは、圧縮ファイル (.zip ファイル) などをスキャンできますか。

はい。 マルウェア対策は、圧縮 (アーカイブ) ファイルにドリルインできます。

### 圧縮された添付ファイルスキャンは再帰的 (.zip 内の .zip 内の .zip) をサポートしており、その場合はどのくらいの深さになりますか?

はい。圧縮ファイルの再帰的スキャンでは、多くのレイヤーが深くスキャンされます。

### サービスは従来の Exchange バージョンと Exchange 以外の環境で動作しますか?

はい、サービスはサーバーに依存しません。

### ゼロデイ ウイルスとは何ですか。また、サービスによってどのように処理されますか?

ゼロデイ ウイルスは、最初の世代で、以前は未知のマルウェアのバリアントであり、キャプチャまたは分析されることは一度もありません。

0 日間のウイルス サンプルがキャプチャされ、マルウェア対策エンジンによって分析された後、マルウェアを検出するための定義と一意の署名が作成されます。

マルウェアの定義または署名が存在する場合、0 日とは見なされなくなります。

### マルウェアが含まれている可能性がある特定の実行可能ファイル (\\*.exe など) をブロックするようにサービスを構成するにはどうすればよいですか?

マルウェア対策ポリシーの*一般的な添付ファイル フィルター*の説明に従って*、共通の添付ファイル フィルター (一般的な添付ファイルのブロック*とも呼ばれます) を構成できます。

また、実行可能なコンテンツを含む電子メールの添付ファイルをブロックする Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を作成することもできます。 手順については、「[メール フロー ルールを使用して、Exchange Onlineで実行可能な添付ファイルを含むメッセージをブロックする](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-block-executable-attachments)」を参照してください。

保護を強化するために、 **任意の添付ファイル拡張子** を使用して、次の拡張機能の一部またはすべてをブロックするために、メール フロー ルールにこれらの単語の条件が含まれています: `ade, adp, ani, bas, bat, chm, cmd, com, cpl, crt, hlp, ht, hta, inf, ins, isp, job, js, jse, lnk, mda, mdb, mde, mdz, msc, msi, msp, mst, pcd, reg, scr, sct, shs, url, vb, vbe, vbs, wsc, wsf, wsh`。

### 特定のマルウェアがフィルターを越えたのはなぜですか?

受け取ったマルウェアは新しいバリアントです ( 「ゼロデイ ウイルスとは」を参照し、サービスによってどのように処理されるかを参照してください)。 マルウェア定義の更新にかかる時間は、マルウェア対策パートナーによって異なります。

ユーザーまたは管理者が構成可能な設定では、マルウェア対策保護によって電子メールの添付ファイルがスキャンされるのを除外できないことに注意してください。

### フィルターを超えたマルウェアを Microsoft に送信するにはどうすればよいですか? また、マルウェアとして誤って検出されたと思われるファイルは、どのような方法で送信できますか?

「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### 見慣れない添付ファイルが記載されたメール メッセージを受け取った。 このマルウェアですか、それともこの添付ファイルを無視できますか?

認識できない添付ファイルは開かないことを強くお勧めします。 添付ファイルを調査する場合は、 [ファイルを Microsoft に報告してください](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)。

### マルウェア フィルターによって削除されたメッセージはどこで取得できますか?

メッセージにはアクティブな悪意のあるコードが含まれているため、これらのメッセージへのアクセスは許可されません。 これらは無意識に削除されます。

### 特定の添付ファイルがマルウェアとして誤って識別されているため、受信できません。 メール フロー ルール経由でこの添付ファイルを許可できますか?

その必要はありません。 Exchange メール フロー ルールを使用してマルウェアのフィルター処理をスキップすることはできません。 受信者のマルウェア フィルター処理をスキップする唯一の方法は、メールボックスを SecOps メールボックスとして識別することです。 詳細については、「[Microsoft Defender ポータルを使用して高度な配信ポリシーで SecOps メールボックスを構成](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-secops-mailboxes-in-the-advanced-delivery-policy)する」を参照してください。

### マルウェア検出に関するレポート データを取得できますか?

はい。Microsoft Defender ポータルでレポートにアクセスできます。 詳細については、「[Microsoft Defender ポータルで電子メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)」を参照してください。

### サービスで、マルウェアが検出されたメッセージを追跡するのに使用できるツールはありますか?

はい。メッセージ トレース ツールを使用すると、サービスを通過するときに電子メール メッセージに従うことができます。 メッセージ トレース ツールを使用して、メッセージにマルウェアが含まれていることが検出された理由を確認する方法の詳細については、 [最新の Exchange 管理センターのメッセージ トレースに](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-modern-eac)関するページを参照してください。

### Microsoft 以外のスパム対策およびマルウェア対策プロバイダーをExchange Onlineで使用できますか?

はい。 一般に、MX レコードを Microsoft 365 にポイントすることをお勧めします (つまり、電子メールを直接配信する)。 最初にメールを別の場所にルーティングする必要がある場合は、Microsoft 365 がフィルター処理の決定に真のメッセージ ソースを使用できるように、 [コネクタの拡張](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) フィルター処理を有効にする必要があります。

### スパム メッセージおよびマルウェア メッセージの送信元に関する調査や、法執行機関への転送は行っていますか?

サービスの中心はスパムやマルウェアの検出と除去ですが、特に危険で破壊力が大きい一連のスパムまたは攻撃については、加害者を調査および追跡する場合があります。

多くの場合、法的およびデジタル犯罪部門と協力して、次のアクションを実行します。

- スパム ボットネットを取り下げる。
- 攻撃者がサービスを使用できないようにブロックします。
- 情報を法執行機関に渡して、刑事訴追を受けます。

### 詳細情報

[マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)

[マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-malware-protection-for-spo-odfb-teams-about"} -->
## SharePoint、SharePoint Embedded、OneDrive、Microsoft Teamsの組み込みのウイルス保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about
- Service: defender-office-365
- Article date: 2025-06-17
- Summary: SharePoint、SharePoint Embedded、OneDrive、Microsoft Teamsがアップロードされたファイル内のウイルスを検出し、ユーザーがファイルをダウンロードまたは同期できないようにする方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft 365 では、ユーザーが SharePoint、SharePoint Embedded、OneDrive、およびMicrosoft Teamsにアップロードするファイルをスキャンするために、一般的なウイルス検出エンジンを使用します。 この保護は、SharePoint、SharePoint Embedded、OneDrive、Microsoft Teamsを含むすべてのサブスクリプションに含まれます。

重要

組み込みのウイルス対策機能は、ウイルスを含めるのに役立つ方法です。 これだけで、お客様の環境がマルウェアから保護されるわけではありません。 すべてのお客様に、さまざまなレイヤーでマルウェア対策保護を調査して実装し、エンタープライズ インフラストラクチャをセキュリティで保護するためのベスト プラクティスを適用することをお勧めします。

### 感染したファイルが SharePoint、SharePoint Embedded、OneDrive、またはMicrosoft Teamsからアップロードされた場合はどうなりますか?

Microsoft 365 ウイルス検出エンジンは、ファイルを非同期的にスキャンします (アップロード後の時間)。 ユーザーが Web ブラウザーまたはスキャンされていないMicrosoft Teamsからファイルをダウンロードしようとすると、ダウンロードが許可される前にスキャンがトリガーされます。 **すべてのファイルが自動的にスキャンされるわけではありません**。 マルウェア対策ヒューリスティックは、スキャンするファイルを決定します。 ファイルにウイルスが含まれていると検出されると、ファイルにマルウェアが含まれているというフラグが設定されます。

動作は次のとおりです。

1. ユーザーは、ファイルを SharePoint、SharePoint Embedded、OneDrive、またはMicrosoft Teamsからアップロードします。
2. 一般的な Microsoft 365 マルウェア対策エンジンを使用する SharePoint は、ウイルス スキャン プロセスの一部として、ファイルがスキャンの基準を満たしているかどうかを後で判断します。
3. ファイルがスキャンの条件を満たしている場合、ウイルス検出エンジンはファイルをスキャンします。
4. スキャンされたファイル内でウイルスが見つかった場合、ウイルス エンジンはファイルが感染していることを示すプロパティをファイルに設定します。

### ユーザーが Web ブラウザーを使用して感染したファイルをダウンロードしようとするとどうなりますか?

既定では、ユーザーは SharePoint または OneDrive から感染したファイルをダウンロードできます。 動作は次のとおりです。

1. Web ブラウザーで、ユーザーは SharePoint または OneDrive から感染したファイルをダウンロードしようとします。
2. ファイルでウイルスが検出されたことを示す警告がユーザーに表示されます。 ユーザーには、ダウンロードを続行し、デバイス上のウイルス対策ソフトウェアを使用してクリーンしようとするオプションが与えられます。

ウイルス対策の警告ウィンドウからでも、ユーザーが SharePoint または OneDrive から感染したファイルをダウンロードできないようにこの動作を変更するには、管理者は SharePoint Online PowerShell の [*Set-SPOTenant*](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.online.sharepoint.powershell/set-spotenant) コマンドレットで **DisallowInfectedFileDownload** パラメーターを使用できます。 *DisallowInfectedFileDownload* パラメーターの$true値は、ユーザーの検出/ブロックされたファイルへのアクセスを完全にブロックします。

手順については、「 [SharePoint Online PowerShell を使用してユーザーが悪意のあるファイルをダウンロードできないようにする」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure#step-2-recommended-use-sharepoint-online-powershell-to-prevent-users-from-downloading-malicious-files)参照してください。

### 管理者は *、DisallowInfectedFileDownload* をバイパスし、SharePoint または OneDrive から感染したファイルを抽出できますか?

Microsoft Entra ID^\*^の SharePoint 管理者またはグローバル管理者ロールのメンバーは、[Get-SPOMalwareFileContent](https://learn.microsoft.com/ja-jp/powershell/module/sharepoint-online/get-spomalwarefilecontent) コマンドレットを使用して、SharePoint Online PowerShell からマルウェアに感染したファイルのフォレンジック ファイル抽出を実行できます。 管理者は、感染したコンテンツをホストするサイトにアクセスする必要はありません。 ファイルがマルウェアとしてマークされている限り、管理者は **Get-SPOMalwareFileContent** を使用してファイルを抽出できます。

感染したファイルの詳細については、管理者は **[Get-SPOMalwareFile](https://learn.microsoft.com/ja-jp/powershell/module/sharepoint-online/get-spomalwarefile)** コマンドレットを使用して、検出されたマルウェアの種類と感染の状態を確認できます。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### OneDrive 同期 クライアントが SharePoint または OneDrive から感染したファイルを同期しようとするとどうなりますか?

悪意のあるファイルが SharePoint または OneDrive にアップロードされると、マルウェアとしてマークされる前に、ファイルがローカル コンピューターに同期される可能性があります。 ファイルがマルウェアとしてマークされた後、ユーザーはローカル コンピューターから同期されたファイルを開くできません。

### Office 365のMicrosoft Defenderを使用した拡張機能

サブスクリプションに[含まれるOffice 365 Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)、またはアドオンとして購入した Microsoft 365 組織では、SharePoint、SharePoint Embedded、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを有効にして、レポートと保護を強化できます。 詳細については、「[SharePoint、OneDrive、Microsoft Teams の安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-from-email-address-validation"} -->
## Microsoft 365 が From アドレスを検証してフィッシングを防ぐ方法 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-from-email-address-validation
- Service: defender-office-365
- Article date: 2024-03-28
- Summary: 管理者は、Microsoft 365 がフィッシング詐欺を防ぐために電子メール アドレス構文を適用する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

フィッシング攻撃は、電子メール organizationに対する絶え間ない脅威です。 [攻撃者は、スプーフィングされた (偽造された) 送信者の電子メール アドレス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)を使用するだけでなく、インターネット標準に違反する差出人アドレスの値を使用することがよくあります。 この種類のフィッシングを防ぐために、Microsoft 365 では、この記事で説明するように RFC 準拠の From アドレスを含める受信メッセージが必要です。

- この記事の説明に従って、誤った形式の From アドレスを持つ組織から定期的にメールを受信する場合は、最新のセキュリティ標準に準拠するようにメール サーバーを更新することをお勧めします。
- 関連する [送信者] フィールド (Send on Behalf およびメーリング リストで使用) は、これらの要件の影響を受けられません。 詳細については、次のブログ投稿を参照してください。 [電子メールの "送信者" を参照する場合の意味](https://learn.microsoft.com/ja-jp/archive/blogs/tzink/what-do-we-mean-when-we-refer-to-the-sender-of-an-email)。

### 電子メール メッセージ標準の概要

標準的な SMTP 電子メール メッセージは、*メッセージ エンベロープ*とメッセージのコンテンツで構成されます。 メッセージ エンベロープには、SMTP サーバー間でのメッセージの送信と配信に必要な情報が含まれています。 メッセージのコンテンツには、総称して "*メッセージ ヘッダー*" と呼ばれるメッセージ ヘッダー フィールドと、メッセージ本文があります。 メッセージ エンベロープは [RFC 5321](https://tools.ietf.org/html/rfc5321) で説明され、メッセージ ヘッダーは [RFC 5322](https://tools.ietf.org/html/rfc5322) で説明されています。 メッセージ エンベロープはメッセージ送信プロセスによって生成されるもので、実際にはメッセージの一部ではないため、受信者がメッセージ エンベロープを目にすることはありません。

- MAIL FROM アドレス ( `5321.MailFrom` アドレス、P1 送信者、エンベロープ送信者とも呼ばれます) は、メッセージの SMTP 送信で使用される電子メール アドレスです。 このメール アドレスは通常、メッセージ ヘッダーの **Return-Path** ヘッダー フィールドに記録されます (ただし、送信者は別の**Return-Path** メール アドレスを指定できます)。
- 差出人アドレス ( `5322.From` アドレスまたは P2 送信者とも呼ばれます) は、[ **差** 出人] ヘッダー フィールドの電子メール アドレスであり、電子メール クライアントに表示される送信者の電子メール アドレスです。 From アドレスは、この記事の要件の焦点です。

From アドレスは、複数の RFC (RFC 5322 セクション 3.2.3、3.4、3.4.1、 [RFC 3696](https://tools.ietf.org/html/rfc3696) など) にわたって詳細に定義されています。 アドレス指定には多くのバリエーションがあり、有効または無効と見なされるものがあります。 シンプルにするために、次の形式と定義をお勧めします。

`From: "Display Name" <EmailAddress>`

- **表示名**: メール アドレスの所有者を表す省略可能なフレーズ。

    - 表示名は、常に示すように二重引用符 (") で囲むことをお勧めします。 表示名にコンマが含まれている場合は、RFC 5322 に従って文字列を二重引用符で囲む *必要があります* 。
    - From アドレスに表示名が含まれている場合、EmailAddress 値は、次に示すように山かっこ (&lt;&gt;) で囲む必要があります。
    - Microsoft では、表示名とメール アドレスの間にスペースを挿入することを強くお勧めします。
- **EmailAddress**: 電子メール アドレスは、次の形式 `local-part@domain`使用します。

    - **local-part**: アドレスに関連付けられているメールボックスを識別する文字列。 この値はドメイン内で一意です。 多くの場合、メールボックス所有者のユーザー名または GUID が使用されます。
    - **domain**: メール アドレスのローカル部分で識別されるメールボックスをホストする電子メール サーバーの完全修飾ドメイン名 (FQDN)。

    また、

    - 1 つのメール アドレスのみ。
    - 山かっこはスペースで区切らないようにすることをお勧めします。
    - メール アドレスの後にテキストを含めないでください。

### アドレスからの良いアドレスと悪いアドレスの例

次の表に、有効な From アドレスの例を示します。

| アドレス | 注釈 |
| --- | --- |
| `From: sender@contoso.com` | OK |
| `From: <sender@contoso.com>` | OK |
| `From: < sender@contoso.com >` | [OK] ですが、山かっこと電子メール アドレスの間にスペースがあるため、お勧めしません。 |
| `From: "Sender, Example" <sender.example@contoso.com>` | OK |
| `From: "Microsoft 365" <sender@contoso.com>` | OK |
| `From: Microsoft 365 <sender@contoso.com>` | 表示名は二重引用符で囲まれていないため、OK ですが、お勧めしません。 |

次の表に、無効な From アドレスの例を示します。

| アドレス | 注釈 |
| --- | --- |
| **No From アドレス** | メッセージが Microsoft 365 または From アドレスなしで Outlook.com に到着すると、メッセージが配信可能であることを確認するために、MAIL FROM アドレスを From アドレスに割り当てようとします。 現在、元の From アドレスが `From: <>`されている場合でも、これらのメッセージはサービスによって受け入れられます。 |
| `From: <firstname lastname@contoso.com>` | 電子メール アドレスにはスペースが含まれています。 |
| `From: Microsoft 365 sender@contoso.com` | 表示名は存在しますが、電子メール アドレスは山かっこで囲まれません。 |
| `From: "Microsoft 365" <sender@contoso.com> (Sent by a process)` | メール アドレスの後のテキスト。 |
| `From: Sender, Example <sender.example@contoso.com>` | 表示名にはコンマが含まれますが、二重引用符で囲まれません。 |
| `From: "Microsoft 365 <sender@contoso.com>"` | 値全体が正しく二重引用符で囲まれています。 |
| `From: "Microsoft 365 <sender@contoso.com>" sender@contoso.com` | 表示名は存在しますが、電子メール アドレスは山かっこで囲まれません。 |
| `From: Microsoft 365<sender@contoso.com>` | 表示名と左山かっこの間にスペースがありません。 |
| `From: "Microsoft 365"<sender@contoso.com>` | 閉じた二重引用符と左山かっこの間にスペースがありません。 |

### カスタム ドメインへの自動応答を抑制する

`From: <>`値を使用して自動応答を抑制することはできません。 代わりに、カスタム ドメインの *NULL MX レコード* を設定する必要があります。 NULL MX レコードを設定すると、応答サーバーがメッセージを送信するための公開アドレスがないため、 *すべての* 応答は自然に抑制されます。

null MX レコードの場合は、メールを受信できないメール ドメインを選択します。 たとえば、プライマリ ドメインが contoso.com されている場合は、noreply.contoso.com を選択できます。 このドメインの NULL MX レコードは、1 つの期間で構成されます。 例:

```text
noreply.contoso.com IN MX .
```

MX レコードの設定の詳細については、「 [Microsoft 365 用の任意の DNS ホスティング プロバイダーで DNS レコードを作成する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)」を参照してください。

NULL MX の公開の詳細については、「 [RFC 7505](https://tools.ietf.org/html/rfc7505)」を参照してください。

### アドレスの適用からオーバーライドする

受信メールの差出人アドレス要件をバイパスするには、「送信者許可リストの作成」の説明に従って、IP 許可リスト (接続フィルター処理) またはメール フロー ルール (トランスポート ルールとも呼ばれます) [を](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)使用できます。 Outlook.com では、サポート要求を介しても、いかなる種類のオーバーライドも許可されません。

Microsoft 365 または Outlook.com から送信する送信メールの From アドレス要件をオーバーライドすることはできません。

### Microsoft 365 でサイバー犯罪を防ぎ、保護するその他の方法

フィッシング、スパム、データ侵害、その他の脅威に対するorganizationを強化する方法の詳細については、「[ビジネス プラン向け Microsoft 365 をセキュリティで保護するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/security-and-compliance/m365b-security-best-practices)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-mdo-impersonation-insight"} -->
## 偽装に関する分析情報 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight
- Service: defender-office-365
- Article date: 2023-11-02
- Summary: 管理者は、Microsoft Defender for Office 365 の偽装に関する分析情報を使用して、フィッシング詐欺対策ポリシーによって過去 1 週間に偽装の試行として検出された送信者と送信者のドメインに関する情報を表示します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

*偽装*とは、メール メッセージの送信者が実際の送信者または予想される送信者のメール アドレスに似ている場合のことです。 攻撃者は、フィッシングやその他の種類の攻撃で偽装送信者のメール アドレスをよく使用して、受信者の信頼を得ようとします。 偽装には、次の 2 つの基本的な種類があります。

- **ドメイン偽装**: ドメインに微妙な違いがあります。 たとえば、lila@ćóntoso.com は lila@contoso.com に偽装しています。
- **ユーザー偽装**: メール エイリアスに微妙な違いがあります。 たとえば、rnichell@contoso.com は michelle@contoso.com に偽装しています。

ドメイン偽装は、*[ドメイン スプーフィング](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)*とは異なります。偽装ドメインは、多くの場合、実際の登録済みドメインですが、欺く意図があるからです。 偽装ドメインの送信者からのメッセージは、通常であればスプーフィング試行として識別するメール認証チェック (SPF、DKIM、DMARC) を通過できます。

偽装に対する保護は、Microsoft Defender for Office 365 専用のフィッシング詐欺対策ポリシー設定の一部です。 詳細については、「[Microsoft Defender for Office 365 でフィッシング詐欺対策ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。

管理者は、Microsoft Defender ポータルの偽装に関する分析情報を使用して、フィッシング詐欺対策ポリシーの偽装に対する保護で指定されている偽装送信者または送信者のドメインからのメッセージをすばやく識別できます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。 **[偽装に関する分析情報]** ページに直接移動するには、https://security.microsoft.com/impersonationinsight を使用します。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Microsoft Defender ポータルのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions): 次のいずれかの役割グループのメンバーシップ。

        - **組織の管理**
        - **セキュリティ管理者**
        - **セキュリティ閲覧者**
        - **グローバル閲覧者**
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^、**セキュリティ管理者**、**セキュリティ閲覧者**、または**グローバル閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシーで偽装に対する保護を有効にして構成します。 偽装に対する保護は既定で有効になっていません。 詳細については、「[Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」および「[Microsoft Defender ポータルを使用して、標準および厳密な事前設定されたセキュリティ ポリシーをユーザーに割り当てる](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)」を参照してください。
- ライセンス要件の詳細については、「[ライセンス条項](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description#licensing-terms)」を参照してください。

### Microsoft Defender ポータルで偽装に関する分析情報を開く

https://security.microsoft.com の Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**[フィッシング詐欺対策]** の順に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。

**[フィッシング詐欺対策]** ページでは、偽装に関する分析情報は次のようになります。

[Image: Microsoft Defender ポータルの [フィッシング詐欺対策ポリシー] ページの偽装に関する分析情報。]

分析情報には、次の 2 つのモードがあります。

- **分析情報モード**: 偽装に対する保護が有効で、いずれかのフィッシング詐欺対策ポリシーで構成されている場合、過去 7 日間に偽装ドメインおよび偽装ユーザー (送信者) から検出されたメッセージ数が分析情報に表示されます。 表示される数は、すべてのフィッシング詐欺対策ポリシーから検出された偽装試行の合計です。
- **仮定モード**: 偽装に対する保護が有効ではなく、どのアクティブなフィッシング詐欺対策ポリシーにも構成されていない場合、過去 7 日間に偽装保護によって検出*されたであろう*メッセージ数が分析情報に表示されます。

偽装検出に関する情報を表示するには、偽装に関する分析情報の **[偽装を表示]** を選択して、**[偽装に関する分析情報]** ページに移動します。

### ドメイン偽装検出に関する情報を表示する

 の https://security.microsoft.com/impersonationinsight ページは、**[フィッシング詐欺対策]** ページの偽装に関する分析情報から **[偽装を表示]** を選択すると利用できます。

**[偽装に関する分析情報]** ページで、**[ドメイン]** タブが選択されていることを確認します。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 次の列を使用できます^\*^。

- **送信者のドメイン**: 偽装ドメイン。メール メッセージの送信に使用されたドメインです。
- **メッセージ数**: 過去 7 日間に偽装送信者のドメインから送信されたメッセージの数。
- **偽装の種類**: この値は、偽装が検出された場所 (例: **アドレス内のドメイン**) を示します。
- **偽装ドメイン**: ドメイン偽装に対する保護によって保護されているドメイン。**送信者のドメイン**内のドメインに似ている必要があります。
- **ドメインの種類**: この値は、**承認済みドメイン**の場合は [\[会社ドメイン\]](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)、カスタム ドメインの場合は**[カスタム ドメイン]** です。
- **ポリシー**: 偽装ドメインを検出したフィッシング詐欺対策ポリシー。
- **偽装を許可**: 次のいずれかの値です。
    - **はい**: メッセージを検出したフィッシング詐欺対策ポリシーで、ドメインは信頼できるドメイン (偽装に対する保護の例外) として構成されました。 偽装ドメインからのメッセージが検出されましたが、許可されました。
    - **いいえ**: メッセージを検出したフィッシング詐欺対策ポリシーで、ドメインが偽装に対する保護用に構成されました。 フィッシング詐欺対策ポリシーでのドメイン偽装検出のアクションは、メッセージに対して実行されます。

^\*^ すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- Web ブラウザーで縮小します。

ドメイン偽装検出のリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、次に **[コンパクト リスト]** を選択します。

**検索**ボックスと値のコンマ区切りリストを使用して、特定のドメイン偽装検出を検索します。

**[エクスポート]** を使用して、ドメイン偽装検出の一覧を CSV ファイルにエクスポートします。

#### ドメイン偽装検出に関する詳細を表示する

 の **[偽装に関する分析情報]** ページの https://security.microsoft.com/impersonationinsight?type=Domain タブで、チェック ボックス以外の行の任意の場所をクリックして、偽装検出のいずれかを選択します。

詳細ポップアップでは、次の情報を確認できます。

- **これを検出した理由**
- **何を行う必要がありますか?**
- **ドメインの概要**: 偽装として検出されたドメイン。
- **Whois データ**: ドメインに関する情報が含まれています。

    - **送信者の場所**
    - **ドメインの作成日**
    - **ドメインの有効期限日**
    - **登録者**
- **エクスプローラー調査**: [脅威エクスプローラーまたはリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を開くリンクを選択して、送信者に関する詳細を確認します。
- **送信者からのメール**: このセクションには、ドメイン内の送信者からの同様のメッセージに関する次の情報が表示されます。

    - **Date**
    - **[受信者]**
    - **件名**
    - **Sender**
    - [**Sender IP (送信者の IP)**]
    - **配信アクション**

ヒント

詳細ポップアップを閉じずに他のドメイン偽装エントリの詳細を確認するには、ポップアップ上部の **[前の項目]** および **[次の項目]** を使用します。

検出されたドメイン内の送信者がドメイン偽装として識別されないようにするには、次のサブセクションを参照してください。

#### 検出されたドメイン内の送信者を今後のドメイン偽装チェックから除外する

 の **[偽装に関する分析情報]** ページの https://security.microsoft.com/impersonationinsight?type=Domain タブで、次の手順を使用して、検出されたドメイン内の送信者がドメイン偽装として識別されないように除外します。

チェック ボックス以外の行内の任意の場所をクリックして、一覧からエントリを選択します。

開いた詳細ポップアップで、**[偽装ポリシーの選択]** を使用して変更し、ポップアップ上部の、**[偽装許可リストに追加]** 設定を行います。 これらの設定は連携して、メッセージをドメイン偽装として誤って識別したポリシーの [\[信頼できる送信者とドメイン\]](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#trusted-senders-and-domains) のリストにドメインを追加します。

- ドロップダウン リストでフィッシング詐欺対策ポリシーを選択します。 メッセージの検出を担当したフィッシング詐欺対策ポリシーは、**[ドメイン]** タブの **[ポリシー]** 値に表示されます。
- 切り替えを [オン]  にスライドすると、選択したポリシーの **[信頼できる送信者とドメイン]** のリストにドメインが追加されます。

    **[信頼できる送信者とドメイン]** のリストからドメインを削除するには、切り替えを  に戻します

詳細ポップアップが完了したら、**[閉じる]** を選択します。

### ユーザー偽装検出に関する情報を表示する

 の https://security.microsoft.com/impersonationinsight ページは、**[フィッシング詐欺対策]** ページの偽装に関する分析情報から **[偽装を表示]** を選択すると利用できます。

**[偽装に関する分析情報]** ページで、**[ユーザー]** タブを選択します。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 次の列を使用できます^\*^。

- **送信者**: メール メッセージを送信した、偽装送信者のメール アドレスです。
- **メッセージ数**: 過去 7 日間に偽装送信者から送信されたメッセージの数。
- **偽装の種類**: 例えば、**表示名のユーザー**です。
- **偽装ユーザー**: 偽装に対する保護によって保護されている送信者の表示名とメール アドレス。**送信者**のメール アドレスに似ています。
- **ユーザーの種類**: 適用される保護の種類 (例: **保護されたユーザー**、または**メールボックス インテリジェンス**)。
- **ポリシー**: 偽装送信者を検出したフィッシング詐欺対策ポリシー。
- **偽装を許可**: 次のいずれかの値です。
    - **はい**: メッセージを検出したフィッシング詐欺対策ポリシーで、送信者は信頼できるユーザー (偽装に対する保護の例外) として構成されました。 偽装送信者からのメッセージが検出されましたが、許可されました。
    - **いいえ**: メッセージを検出したフィッシング詐欺対策ポリシーで、送信者が偽装に対する保護用に構成されました。 フィッシング詐欺対策ポリシーでのユーザー偽装検出のアクションは、メッセージに対して実行されます。

^\*^ すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- Web ブラウザーで縮小します。

ユーザー偽装検出のリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、次に **[コンパクト リスト]** を選択します。

**検索**ボックスと値のコンマ区切りリストを使用して、特定のユーザー偽装検出を検索します。

**[エクスポート]** を使用して、ユーザー偽装検出の一覧を CSV ファイルにエクスポートします。

#### ユーザー偽装検出に関する詳細を表示する

 の **[偽装に関する分析情報]** ページの https://security.microsoft.com/impersonationinsight?type=User タブで、チェック ボックス以外の行の任意の場所をクリックして、偽装検出のいずれかを選択します。

詳細ポップアップでは、次の情報を確認できます。

- **これを検出した理由**
- **何を行う必要がありますか?**
- **送信者の概要**: 偽装として検出された送信者。
- **エクスプローラー調査**: [脅威エクスプローラーまたはリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を開くリンクを選択して、送信者に関する詳細を確認します。
- **送信者からのメール**: このセクションには、送信者からの同様のメッセージに関する次の情報が表示されます。

    - **Date**
    - **[受信者]**
    - **件名**
    - **Sender**
    - [**Sender IP (送信者の IP)**]
    - **配信アクション**

ヒント

詳細ポップアップを閉じずに他のユーザー偽装エントリの詳細を確認するには、ポップアップ上部の **[前の項目]** および **[次の項目]** を使用します。

検出された送信者がユーザー偽装として識別されないようにするには、次のサブセクションを参照してください。

#### 検出された送信者を、今後のユーザー偽装チェックから除外する

 の **[偽装に関する分析情報]** ページの https://security.microsoft.com/impersonationinsight?type=User タブで、次の手順を使用して、検出された送信者がユーザー偽装として識別されないように除外します。

チェック ボックス以外の行内の任意の場所をクリックして、一覧からエントリを選択します。

開いた詳細ポップアップで、**[偽装ポリシーの選択]** を使用して変更し、ポップアップ上部の、**[偽装許可リストに追加]** 設定を行います。 これらの設定は連携して、メッセージをユーザー偽装として誤って識別したポリシーの [\[信頼できる送信者とドメイン\]](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#trusted-senders-and-domains) のリストに送信者を追加します。

- ドロップダウン リストでフィッシング詐欺対策ポリシーを選択します。 メッセージの検出を担当したフィッシング詐欺対策ポリシーは、**[ドメイン]** タブの **[ポリシー]** 値に表示されます。
- 切り替えを [オン]  にスライドすると、選択したポリシーの **[信頼できる送信者とドメイン]** のリストに送信者が追加されます。

    **[信頼できる送信者とドメイン]** のリストから送信者を削除するには、切り替えを  に戻します

詳細ポップアップが完了したら、**[閉じる]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-policies-about"} -->
## Microsoft 365 のフィッシング詐欺対策ポリシー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about
- Service: defender-office-365
- Article date: 2026-08-20
- Summary: 管理者は、すべてのクラウド メールボックスとOffice 365のMicrosoft Defenderの組み込みセキュリティ機能で利用できるフィッシング対策ポリシーについて学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

フィッシング対策ポリシーは、なりすまし送信者、偽装の試み、およびその他の詐欺的な電子メール手法を検出することで、フィッシング攻撃から保護します。 基本的なフィッシング対策機能は、なりすましインテリジェンス、最初の連絡先の安全ヒント、認証されていない送信者インジケーターなど、すべての Microsoft 365 クラウド メールボックスに提供されます。 さらに、Office 365のMicrosoft Defenderには、次の高度な保護が用意されています。

- **偽装に対する保護**:
    - ユーザー、ドメイン、送信者の偽装に対する保護。
    - 信頼できる送信者とドメインを定義して誤検知を減らす機能。
- **フィッシング メールのしきい値**:
    - 検出を微調整するためのカスタマイズ可能なフィッシングのしきい値。
- **AI と機械学習ベースの検出**:
    - 高度なアルゴリズムを使用して高度なフィッシング攻撃の検出を改善しました。
- **その他のレポートと分析情報**:
    - 高度なレポート機能と、基本的なログ記録以外のフィッシング試行の可視性。

Microsoft Defender では、フィッシング対策ポリシーは [**メール & コラボレーション**&gt;**ポリシー & ルール**&gt;**脅威ポリシー**&gt;**フィッシング対策**](https://security.microsoft.com/antiphishing) ページで利用できます。 既定のフィッシング対策ポリシーはすべての受信者に自動的に適用されますが、特定のユーザー、グループ、またはドメインのカスタム ポリシーを作成することもできます。 この記事では、すべてのクラウド メールボックスのフィッシング対策ポリシーと Defender for Office 365のフィッシング対策ポリシーで使用できる設定について説明します。

### フィッシング対策ポリシーを構成する

フィッシング対策ポリシーを構成するには、次の記事を参照してください:

- [フィッシング対策ポリシーを構成する (基本的な保護)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)
- [詳細については、「Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)
- **推奨設定**: フィッシング [対策ポリシーの推奨設定に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-for-all-cloud-mailboxes)参照してください。

ヒント

この記事と併せて「[セキュリティ アナライザーのセットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268522)」を参照して、ベスト プラクティスを確認し、防御を強化し、コンプライアンスを強化し、自信を持ってサイバーセキュリティ環境をナビゲートする方法について学習できます。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268615)」にアクセスできます。

ヒント

この記事と併せて、Microsoft 365 管理センターにサインインする際には、「[Microsoft Defender for Endpoint 自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268088)」を使用することをお勧めします。 このガイドでは、環境に基づいてエクスペリエンスをカスタマイズします。 サインインせず、かつ自動セットアップ機能をアクティブ化せずにベスト プラクティスを確認するには、「[Microsoft 365 セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268087)」にアクセスしてください。

### すべてのクラウド メールボックスと Defender for Office 365のフィッシング対策ポリシーの比較

Defender for Office 365のすべてのクラウド メールボックスとフィッシング対策ポリシーのフィッシング対策ポリシーは、いくつかの機能 (既定のポリシー、カスタム ポリシー、共通ポリシー設定、スプーフィング設定、最初の連絡先の安全性のヒント) を共有しますが、偽装設定とフィッシングメールのしきい値が含まれるのはDefender for Office 365のみです。 具体的な機能の比較は次のとおりです。

| 機能 | フィッシング対策ポリシーすべてのクラウド メールボックスに対して | フィッシング対策ポリシーDefender for Office 365 で |
| --- | --- | --- |
| 自動的に作成された既定のポリシー | ✔ | ✔ |
| カスタム ポリシーの作成 | ✔ | ✔ |
| 一般的なポリシー設定^\*^ | ✔ | ✔ |
| スプーフィング設定 | ✔ | ✔ |
| 初めて連絡を取る相手への安全のヒント | ✔ | ✔ |
| 偽装設定 |  | ✔ |
| フィッシングメールのしきい値 |  | ✔ |

^\*^ 既定のポリシーでは、ポリシー名と説明は読み取り専用で (説明は空白です)、ポリシーを適用するユーザーを指定することはできません (既定のポリシーはすべての受信者に適用されます)。

### 一般的なポリシー設定

次のポリシー設定は、すべてのクラウド メールボックスのフィッシング対策ポリシーと、Defender for Office 365 のフィッシング対策ポリシーで使用できます:

- **名前**: 既定のフィッシング対策ポリシーの名前は変更できません。 カスタム フィッシング対策ポリシーを作成した後、Microsoft Defender ポータルでポリシーの名前を変更することはできません。
- **説明** 既定のフィッシング対策ポリシーに説明を追加することはできませんが、作成するカスタム ポリシーの説明を追加および変更できます。
- **ユーザー、グループ、およびドメイン**、**これらのユーザー、グループ、およびドメインを除外する**: "受信者" フィルターを使用して、ポリシーが適用される内部受信者を識別します。 カスタム ポリシーでは、少なくとも 1 つの条件が必要です。 条件と例外は、既定のポリシーでは使用できません (既定のポリシーはすべての受信者に適用されます)。 条件および例外には、次の受信者フィルターを使用できます:

    - **ユーザー**: 1 つ以上のメールボックス、または組織内のメール ユーザー。
    - **グループ**:
        - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
        - 指定した Microsoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
    - **ドメイン**: Microsoft 365 で構成されている 1 つ以上の[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)。 受信者のプライマリ メール アドレスは、指定したドメイン内にあります。

    各条件や例外は 1 回しか使用できませんが、条件や例外には複数の値を含めることができます:

    - **同じ条件や例外**に複数の**値**がある場合は、OR ロジック (たとえば、*&lt;recipent1&gt;* または *&lt;recipent2&gt;*) を使用します:

        - **条件**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーが適用されます。
        - **例外**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーは適用されません。
    - さまざまな**種類の例外**では、OR ロジック (たとえば、*&lt;recipient1&gt;* または *&lt;group1 のメンバー&gt;*、または *&lt;domain1のメンバー&gt;*) を使用します。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。
    - さまざまな**種類の条件**で AND ロジックが使用されます。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

        - ユーザー: `romain@contoso.com`
        - グループ: 役員

        ポリシーは、彼が役員グループのメンバーでもある場合にのみ、`romain@contoso.com`*彼に*適用されます。 それ以外の場合、その人にポリシーは適用されません。

    ヒント

    カスタムフィッシング対策ポリシーでは、ポリシーが**適用されるメッセージ受信者**を特定するために、**[ユーザー、グループ、ドメイン]** 設定で少なくとも 1 つを選択する必要があります。 また、Defender for Office 365のフィッシング対策ポリシーには、偽装保護を**受ける送信者の電子メール アドレスまたは送信者ドメイン**を指定できる偽装設定もあります。

### スプーフィング設定

スプーフィングとは、メール メッセージ内の差出人アドレス (メール クライアントが表示する送信者アドレス) がメール ソースのドメインと一致しない場合です。 スプーフィングの詳細については、「[スプーフィング対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)」を参照してください。

ヒント

スプーフィングと偽装の比較については、「 スプーフィングと偽装」を参照してください。

次のスプーフィング設定は、すべてのクラウド メールボックスのフィッシング対策ポリシーと、Defender for Office 365 のフィッシング対策ポリシーで使用できます:

- **スプーフィング インテリジェンスの有効にする**: スプーフィング インテリジェンスのオンとオフを切り替えます。 オンのままにしておくことをお勧めします。

    スプーフィング インテリジェンスが有効になっている場合、 **スプーフィング インテリジェンスの分析情報**には、スプーフィング インテリジェンスによって自動的に検出および許可またはブロックされたなりすまし送信者が表示されます。 スプーフィング インテリジェンスの判定を手動で上書きして、インサイトで検出されたなりすまし送信者を許可するかブロックするかを指定できます。 ただし、そうすると、なりすまし送信者はスプーフ インテリジェンスの分析情報から消え、https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem にある **テナントの許可/ブロック リスト** ページの **なりすまし送信者** タブにのみ表示されます。 または、スプーフィング インテリジェンスの分析情報でメッセージが検出されなかった場合でも、なりすました送信者の許可またはブロック エントリをテナントの許可/ブロック リストに手動で作成できます。 詳細については、次の記事を参照してください。

    - [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)
    - [テナントの許可/ブロック リスト内のなりすまし送信者](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#spoofed-senders-in-the-tenant-allowblock-list)

    注:

    - スプーフィング対策保護は、事前設定された "Standard" と"厳密" のセキュリティ ポリシーで有効になっています。 既定のフィッシング対策ポリシーと、作成した新しいカスタム フィッシング対策ポリシーでは、既定で有効になっています。
    - MX レコードが Microsoft 365 を指していない場合は、スプーフィング対策保護を無効にする必要はありません。代わりにコネクタの拡張フィルター処理を有効にします。 手順については、「[Exchange Online のコネクタの拡張フィルター](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。
    - スプーフィング対策保護を無効にすると、*複合認証*チェックからの[暗黙的な](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)スプーフィング保護のみが無効になります。 スプーフィング対策保護とソース ドメインの DMARC ポリシー (DMARC TXT レコードの`p=quarantine` または `p=reject`) が *明示的な*[DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) チェックにどのように影響するかについては、「スプーフィング保護と送信者 DMARC ポリシー」セクションを参照してください。
- **認証されていない送信者インジケーター**: スプーフィング インテリジェンスがオンになっている場合にのみ、**[安全性のヒント & インジケーター]** セクションで使用できます。 詳細については、「 認証されていない送信者インジケーター」を参照してください。
- **アクション**: ブロックしたなりすました送信者からのメッセージ (スプーフィング インテリジェンス ([複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)エラーと悪意のある意図) によって自動的にブロック、または [テナントの許可/ブロック] リストで手動でブロックされたメッセージ) の場合は、メッセージに対して実行するアクションを指定することもできます:

    - **受信者の [迷惑メール] フォルダーにメッセージを移動する**: 既定値。 メッセージはメールボックスに配信され、[迷惑メール] フォルダーに移動されます。 詳細については、「[メールボックスの迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」を参照してください。
    - **メッセージを検疫する:** メッセージを本来の受信者に送信せず、検疫に送信します。 検疫の詳細については、以下の記事を参照してください。

        - [Quarantine](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)
        - [管理者として検疫済みメッセージとファイルを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)
        - [ユーザーとして隔離されたメッセージを見つけて解放する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)

        **[メッセージを検疫する]** を選択した場合は、スプーフィング インテリジェンス保護によって検疫されたメッセージに適用される検疫ポリシーを選択することもできます。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

#### スプーフィング保護と送信者 DMARC ポリシー

フィッシング対策ポリシーでは、送信者の DMARC ポリシーの `p=quarantine` または `p=reject` の値が適用されるかどうかを制御できます。 メッセージが DMARC チェックに失敗した場合は、送信者の DMARC ポリシーで `p=quarantine` または `p=reject` に個別のアクションを指定できます。 次の設定が関与します:

- **メッセージがなりすましとして検出されたときに DMARC レコード ポリシーを適用する**: この設定では、送信者の DMARC ポリシーを明示的なメール認証エラーに適用します。 この設定を選択すると、次の設定を使用できます:

    - **メッセージがなりすましとして検出され、DMARC ポリシーが p=quarantine として設定されている場合**: 使用可能なアクションは次のとおりです:
        - **メッセージを検疫する**
        - **受信者の [迷惑メール] フォルダーにメッセージを移動する**
    - **メッセージがなりすましとして検出され、DMARC ポリシーが p=reject として設定されている場合**: 使用可能なアクションは次のとおりです:
        - **メッセージを検疫する**
        - **メッセージを拒否する**

    アクションとして **[メッセージを検疫する**] を選択すると、スプーフィング インテリジェンス保護のために選択された検疫ポリシーが使用されます。

[Image: フィッシング対策ポリシーの DMARC 設定。]

スプーフィングされたメッセージに対して実行されるアクションは、スプーフィング インテリジェンスが有効かどうかと、 **DMARC ポリシー** の優先設定が有効になっているかどうかによって異なります。 組み合わせとその結果の動作は次のとおりです。

ヒント

[複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)の失敗によってメッセージがブロックされるわけではないことを理解しておくことが重要です。 Microsoft のシステムでは、メッセージの全体的な疑わしい性質と複合認証結果を考慮した包括的な評価戦略を使用します。 この方法は、メール認証プロトコルに厳密に準拠していない可能性があるドメインからの正当なメールを誤ってブロックするリスクを軽減します。 このバランスの取れたアプローチは、本当に悪意のあるメールを、標準のメール認証のプラクティスに準拠できない正当なメッセージ送信者と区別するのに役立ちます。

| - | DMARC ポリシーを適用する | DMARC ポリシーを適用 オフ |
| --- | --- | --- |
| **スプーフィング インテリジェンス オン** | 暗黙的なメール認証エラーと明示的なメール認証エラーに対するアクションを分離します: <br>- 暗黙的な失敗: フィッシング対策ポリシーで、**メッセージがなりすましインテリジェンスによってなりすましとして検出された場合**のアクション (***AuthenticationFailAction***) を使用します。<br>- 明示的なエラー:<br>    - DMARC ポリシー `p=quarantine`: **メッセージがなりすましとして検出され、DMARC ポリシーがフィッシング対策ポリシーで p=quarantine に設定されている場合**のアクションが使用されます。<br>    - DMARC ポリシー `p=reject`: フィッシング対策ポリシーで、**メッセージがなりすましとして検出され、DMARC ポリシーが p=reject に設定されている場合**のアクションを使用します。<br>    - DMARC ポリシー `p=none`: Microsoft 365 は DMARC に基づいてアクションを実行しませんが、フィルター 処理スタック内の他の保護機能は引き続きメッセージに対して動作できます。 | フィッシング対策ポリシーでスプーフィング インテリジェンス アクション (***AuthenticationFailAction***) **によってなりすましとしてメッセージが検出された場合**は、暗黙的および明示的な電子メール認証エラーの両方に使用されます。 明示的なメール認証エラーは、DMARC ポリシーの `p=quarantine`、`p=reject`、`p=none`、またはその他の値を無視します。 |
| **スプーフィング インテリジェンス オフ** | 暗黙的なメール認証チェックは使用されません。  明示的なメール認証エラー: <br>- DMARC ポリシー `p=quarantine`: **メッセージがなりすましとして検出され、DMARC ポリシーがフィッシング対策ポリシーで p=quarantine に設定されている場合**のアクションが使用されます。<br>- DMARC ポリシー `p=reject`: フィッシング対策ポリシーで、**メッセージがなりすましと判定され、DMARC ポリシーが p=reject に設定されている場合** のアクションを使用します。<br>- DMARC ポリシー `p=none`: メッセージは Microsoft 365 によるスプーフィングとして識別されませんが、フィルター処理スタック内の他の保護機能は引き続きメッセージに対して動作できます。 | 暗黙的なメール認証チェックは使用されません。  明示的なメール認証エラー: <br>- DMARC ポリシー `p=quarantine`、`p=reject`: フィッシング対策ポリシーで、**メッセージがスプーフィング インテリジェンスによってスプーフィングとして検出された場合** アクション (***AuthenticationFailAction***) を使用します。<br>- DMARC ポリシー `p=none`: Microsoft 365 は DMARC に基づいてアクションを実行しませんが、フィルター 処理スタック内の他の保護機能は引き続きメッセージに対して動作できます。 |

注:

Microsoft 365 ドメインの MX レコードが、Microsoft 365 の前にある Microsoft 以外のサービスまたはデバイスを指している場合、受信メッセージを受信する**コネクタに対してコネクタの拡張フィルター処理**が有効になっている場合にのみ、[DMARC ポリシーの適用](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)設定が適用されます。

次の方法を使用して、特定の電子メール メッセージまたは送信者、あるいはその両方について、**DMARC ポリシーを適用する**設定を上書きできます:

- [管理者は、Exchange Online PowerShell を使用してセーフリスト コレクションを構成](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#use-exchange-online-powershell-to-configure-the-safelist-collection-on-a-mailbox)[できます。または、ユーザーはOutlookで信頼できる差出人リストを更新](https://support.microsoft.com/office/48c9f6f7-2309-4f95-9a4d-de987e880e46)して、ユーザーのメールボックスの信頼できる差出人リストに送信者を追加できます。
- 管理者は、 [スプーフィング インテリジェンス分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence#override-the-spoof-intelligence-verdict)、 [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-allow-entries-for-spoofed-senders)、または [スパム対策ポリシーの許可された送信者またはドメイン リスト](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365#use-allowed-sender-lists-or-allowed-domain-lists-in-anti-spam-policies) を使用して、スプーフィングされた送信者からのメッセージを許可できます。
- 管理者が、該当する送信者のメッセージを許可するすべてのユーザーに向けて Exchange メール フロー ルール (トランスポート ルールとも呼ばれる) を作成します。
- 管理者は、組織の DMARC ポリシーに失敗した拒否されたメールに対して、すべてのユーザーに対して Exchange メール フロー ルールを作成します。

#### 認証されていない送信者インジケーター

認証されていない送信者インジケーターは、すべてのクラウド メールボックスのフィッシング対策ポリシーと Defender for Office 365 のフィッシング対策ポリシーの「安全性のヒント & インジケーター」セクションで利用できる**スプーフィング設定**の一部です。 次の設定は、スプーフィング インテリジェンスがオンになっている場合にのみ使用できます:

- 認証**されていない送信者のスプーフィングの表示 (?):** メッセージが SPF または DKIM **チェックに**合格せず、メッセージが DMARC または[複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication) (SPF、DKIM、DMARC 結果のMicrosoftの統合評価) に合格しない場合は、[差出人] ボックスの送信者の写真に疑問符を追加します。 この設定をオフにすると、送信者の写真に疑問符は追加されません。

    [Image: メール メッセージ内の認証されていない送信者のスクリーンショット。]
- **"via" タグを表示する**: 差出人アドレス (メール クライアントに表示されるメッセージ送信者) のドメインが DKIM 署名または `chris@contoso.com <u>via</u> fabrikam.com` アドレスのドメインと異なる場合は、[差出人] ボックスに "via" タグ () を追加します。 これらのアドレスの詳細については、「[メール メッセージ標準の概要](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-from-email-address-validation#an-overview-of-email-message-standards)」を参照してください。

    [Image: メール メッセージの via タグのスクリーンショット。]

疑問符または "via" タグが特定の送信者からのメッセージに追加されないようにするには、次のオプションがあります:

- [なりすましインテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)で、または[テナントの許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)で手動で、なりすましと判定された送信者を許可します。 スプーフィングされた送信者を許可すると、ポリシーで **["via" タグを表示する]** 設定がオンになっている場合でも、送信者からのメッセージに "via" タグ が表示されなくなります。
- 送信者ドメインの[メール認証を構成](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)します。
    - 送信者の写真の疑問符については、SPF または DKIM が最も重要です。
    - "via" タグの場合は、DKIM 署名のドメイン、または **MAIL FROM** アドレスが From アドレスのドメインと一致 (またはサブドメイン) であることを確認します。

詳しい情報については、「[Outlook.com および Outlook on the web で不審なメッセージを特定する](https://support.microsoft.com/office/3d44102b-6ce3-4f7c-a359-b623bec82206)」を参照してください

### 初めて連絡を取る相手への安全のヒント

**最初の連絡先の安性に関するヒントを表示する]** 設定は、すべてのクラウド メールボックスのフィッシング対策ポリシーと Defender for Office 365 のフィッシング対策ポリシーで使用でき、スプーフィング インテリジェンスや偽装に対する保護設定には依存しません。 次のシナリオでは、安全性のヒントが受信者に表示されます:

- 送信者からメッセージを初めて受け取る場合
- この送信者からメッセージを受け取ることはあまりありません。

この機能により、偽装攻撃の可能性に対する保護層が追加されるため、有効にすることをお勧めします。

最初の連絡先に関する安全性のヒントは、メッセージの **X-Forefront-Antispam-Report** ヘッダーにある `SFTY` フィールドの値 9.25 によって制御されます。 この機能は、**X-MS-Exchange-EnableFirstContactSafetyTip** という名前のヘッダーをメッセージに値 `Enable` で追加するメール フロー ルール (トランスポート ルールとも呼ばれます) を作成する必要性に取って代わるものですが、この機能は引き続き使用できます。

メッセージ内の受信者数に応じて、最初の連絡先の安全に関するヒントは次のいずれかの値を取ります：

- **単一の受信者**:

>
>  &lt;メールアドレス&gt;からメールを受信することはあまりありません。

    [Image: 単一の受信者とのメッセージに対する初めての連絡先に関する安全性のヒント]
- **複数の受信者**:

>
> このメッセージの受信者の中には&lt;メール アドレス&gt;からメールを受け取ることがあまりない人がいます。

    [Image: 複数の受信者があるメッセージに対する初めての連絡先に関する安全性のヒント]

注:

メッセージに複数の受信者がいる場合、ヒントを表示するかどうかと、誰に表示するかは、多数決モデルに基づいて決まります。 ほとんどの受信者が送信者からのメッセージを受信したことがない場合、またはあまり受信しない場合、影響を受ける受信者は "**このメッセージの受信者の中には..**" ヒントを受け取ります。 この動作によってある受信者の通信習慣が別の受信者に公開されることを懸念する場合は、最初の連絡先の安全性に関わるヒントを有効にせず、代わりにメール フロー ルールと **X-MS-Exchange-EnableFirstContactSafetyTip** ヘッダーを引き続き使用する必要があります。

初回連絡時の安全に関するヒントは、次のいずれの場合もメッセージに表示されません。

- メッセージはS/MIME署名です。
- メッセージは **バイパススパムフィルタリング** (SCL -1)メールフロールール(トランスポートルールとも呼ばれる)の影響を受け、郵便受けに正常に届けられました。 詳細については、[Microsoft 365のスパム信頼レベル(SCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-confidence-level-scl-about)をご覧ください。
- メッセージは7日も経たないうちに作られた郵便受けに送られました。

### 詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーにおける排他的な設定」を参照してください

このセクションでは、Defender for Office 365 のフィッシング対策ポリシーでのみ使用できるポリシー設定について説明します。

注:

Defender for Office 365 の既定のフィッシング対策ポリシーは、すべての受信者に対して[スプーフィング保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)とメールボックス インテリジェンスを提供します。 ただし、その他の使用可能な偽装に対する保護機能と[フィッシング メールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)は、既定のポリシーでは構成されていません。 すべての保護機能を有効にするには、既定のフィッシング対策ポリシーを変更するか、他のフィッシング対策ポリシーを作成します。

#### Microsoft Defender for Office 365 のフィッシング対策ポリシーにおけるなりすましの設定

スプーフィングとは、メッセージ内の送信者または送信者のメール ドメインが実際の送信者またはドメインに近似しているように見せることを言います:

- ドメイン `contoso.com` の偽装の一例は、`ćóntoso.com` です。
- ユーザーなりすましは、ユーザーの表示名とメール アドレスの組み合わせです。 たとえば、Valeria Barrios (vbarrios@contoso.com) は Valeria Barrios としてスプーフィングされますが、メール アドレスはまったく異なります。

注:

偽装に対する保護では、類似するドメインが検索されます。 たとえば、ドメインが contoso.com の場合、さまざまなトップレベル ドメイン (`.com`、`.biz` など) に対してチェックを行いますが、少し似たドメインもあります。 たとえば、`contosososo.com` や `contoabcdef.com` は、`contoso.com` の偽装を試みたものと見なされる場合があります。

偽装されたドメインは、受信者を欺く目的であるを除き、正当と見なされる場合があります (ドメインが登録され、メール認証 DNS レコードが構成されているなど)。

ユーザー偽装保護、ドメイン偽装保護、メールボックス インテリジェンス、偽装の安全性のヒント、信頼された送信者とドメインの偽装設定は、Defender for Office 365のフィッシング対策ポリシーでのみ使用できます。

ヒント

検出された偽装試行の詳細については、偽装分析情報を参照してください。 詳細については、「[Defender for Office 365 の偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)」を参照してください。

偽装とスプーフィングの比較については、「 スプーフィングと偽装」を参照してください。

##### ユーザー偽装に対する保護

ユーザー偽装に対する保護により、特定の内部または外部のメール アドレスが**メッセージの送信者として偽装される**のを防ぎます。 たとえば、会社の副社長から社内情報を送信するように求めるメール メッセージが届くとします。 あなたはそれに従いますか? 多くの人が何も考えずに返信を送るでしょう。

保護されたユーザーを使用して、内部および外部の送信者のメール アドレスを追加して、偽装から保護できます。 ユーザー偽装から保護されている**送信者**の一覧は、ポリシーが適用される**受信者**の一覧とは異なります (既定のポリシーのすべての受信者、すなわち **[共通ポリシー設定]** の [ユーザー、グループ、ドメイン] で構成されている特定の受信者)。

注:

フィッシング対策ポリシーごとに、ユーザー偽装に対する保護に最大 350 人のユーザーを指定できます。

**[メールボックス インテリジェンスを有効にする]** と **[偽装に対する保護のインテリジェンスを有効にする]** の両方がオンになっている場合、送信者と受信者が以前にメールで通信した場合、ユーザー偽装に対する保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージは偽装の試みとして識別できます。

ユーザーがフィッシング対策ポリシーの偽装に対する保護に既に含まれている場合は、別のフィッシング対策ポリシーで偽装に対する保護にユーザーを追加しようとすると、"メール アドレスは既に存在します" というエラーが表示されることがあります。このエラーは、Defender ポータルでのみ発生します。 Exchange Online PowerShell の *New-AntiPhishPolicy* コマンドレットまたは **Set-AntiPhishPolicy** コマンドレットで対応する TargetedUsersToProtect パラメーターを使用する場合、このエラーは発生しません**。**

既定では、既定のポリシーまたはカスタム ポリシーでは、偽装に対する保護用に送信者のメール アドレスは構成されません。

内部または外部のメール アドレスを **[保護するユーザー]** リストに追加すると、それらの**送信者**からのメッセージは偽装に対する保護チェックの対象になります。 ポリシーが適用される受信者 (既定のポリシーのすべての**受信者**、カスタム ポリシーの **[ユーザー、グループ、ドメイン]** の受信者) にメッセージが送信された**場合**、メッセージの偽装がチェックされます。 送信者のメール アドレスで偽装が検出された場合、偽装されたユーザーのアクションがメッセージに適用されます。

検出されたユーザー偽装の試みでは、次のアクションを使用できます:

- **アクションを適用しない**: 既定のアクション。
- **メッセージをメール アドレスにリダイレクトする**: メッセージを本来の受信者の代わりに他の受信者に送信します。
- **メッセージを迷惑メール フォルダーに移動する**: メッセージはメールボックスに配信され、[迷惑メール] フォルダーに移動されます。 詳細については、「[メールボックスの迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」を参照してください。
- **メッセージを検疫する:** メッセージを本来の受信者に送信せず、検疫に送信します。 検疫の詳細については、以下の記事を参照してください。

    - [Quarantine](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)
    - [管理者として検疫済みメッセージとファイルを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)
    - [ユーザーとして隔離されたメッセージを見つけて解放する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)

    **[メッセージを検疫する]** を選択した場合は、ユーザー偽装に対する保護によって検疫されたメッセージに適用される検疫ポリシーを選択することもできます。 検疫ポリシーでは、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。
- **メッセージを配信し、他のアドレスを Bcc 行に追加する**: 目的の受信者にメッセージを配信し、指定した受信者にメッセージをサイレント配信します。
- **配信される前にメッセージを削除する**: すべての添付ファイルを含め、メッセージ全体をサイレントに削除します。

##### ドメイン偽装に対する保護

ドメイン偽装に対する保護により、**送信者のメール アドレス内の特定のドメイン**が偽装されないようにします。 たとえば、所有するすべてのドメイン ([承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)) や特定のカスタム ドメイン (所有しているドメインまたはパートナー ドメイン) などです。 偽装から保護されている**送信者ドメイン**は、ポリシーが適用される**受信者**の一覧とは異なります (既定のポリシーのすべての受信者、**[共通のポリシー設定]** セクションの [ユーザー、グループ、ドメイン] 設定で構成されている特定の受信者)。

注:

各フィッシング対策ポリシーでは、ドメイン偽装に対する保護用に最大 50 個のカスタム ドメインを指定できます。

**[メールボックス インテリジェンスを有効にする]** と **[偽装に対する保護のインテリジェンスを有効にする]** の両方が有効になっている場合、送信者と受信者が以前にメールで通信した場合、ドメイン偽装に対する保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージは偽装の試みとして識別できます。

指定されたドメイン内の**送信者**からのメッセージは、偽装に対する保護チェックの対象となります。 ポリシーが適用される受信者 (既定のポリシーのすべての**受信者**、カスタム ポリシーの **[ユーザー、グループ、ドメイン]** の受信者) にメッセージが送信された**場合**、メッセージの偽装がチェックされます。 送信者のメール アドレスのドメインで偽装が検出された場合、ドメイン偽装のアクションがメッセージに適用されます。

既定では、既定のポリシーまたはカスタム ポリシーでは、偽装に対する保護用に送信者ドメインは構成されません。

検出されたドメイン偽装の試行では、次のアクションを使用できます:

- **アクションを適用しない**: 既定値。
- **メッセージをメール アドレスにリダイレクトする**: メッセージを本来の受信者の代わりに他の受信者に送信します。
- **メッセージを迷惑メール フォルダーに移動する**: メッセージはメールボックスに配信され、[迷惑メール] フォルダーに移動されます。 詳細については、「[メールボックスの迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」を参照してください。
- **メッセージを検疫する:** メッセージを本来の受信者に送信せず、検疫に送信します。 検疫の詳細については、以下の記事を参照してください。

    - [Quarantine](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)
    - [管理者として検疫済みメッセージとファイルを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)
    - [ユーザーとして隔離されたメッセージを見つけて解放する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)

    **[メッセージの検疫**] を選択した場合は、ドメイン偽装に対する保護によって検疫されたメッセージに適用される検疫ポリシーを選択することもできます。 検疫ポリシーでは、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。
- **メッセージを配信し、他のアドレスを Bcc 行に追加する**: 目的の受信者にメッセージを配信し、指定した受信者にメッセージをサイレント配信します。
- **配信前にメッセージを削除する**: すべての添付ファイルを含むメッセージ全体をサイレントに削除します。

##### メールボックス インテリジェンスによるなりすまし防止

メールボックス インテリジェンスは、人工知能 (AI) を使用して、クイック連絡先のあるユーザーのメール パターンを決定します。

たとえば、Gabriela Laureano (`glaureano@contoso.com`) は会社の CEO であるため、ポリシーの **[保護するユーザーを有効にする]** 設定で彼女を保護する送信者として追加します。 しかし、ポリシーの受信者の中には、Gabriela Laureano (`glaureano@fabrikam.com`) という同じ名前のベンダーと定期的に通信する人もいます。 これらの受信者には `glaureano@fabrikam.com` との通信履歴があるため、メールボックス インテリジェンスは、`glaureano@fabrikam.com` からのメッセージを、それらの受信者に対する `glaureano@contoso.com` の偽装の試みとして識別しません。

注:

送信者と受信者が以前にメールで通信した場合、メールボックス インテリジェンス保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージはメールボックス インテリジェンスによる偽装の試みとして識別できます。

メールボックス インテリジェンスには、次の 2 つの特定の設定があります:

- **メールボックス インテリジェンスを有効にする**: メールボックス インテリジェンスのオンとオフを切り替えます。 この設定は、AI が正当な送信者と偽装された送信者とのメッセージを区別するのに役立ちます。 既定では、この設定はオンになっています。
- **偽装に対する保護のインテリジェンスを有効にする**: 既定では、この設定はオフになっています。 偽装攻撃からユーザーを保護するには、メールボックス インテリジェンスから学習した連絡先履歴 (クイック連絡先と連絡先なしの両方) を使用します。 メールボックス インテリジェンスが検出されたメッセージに対してアクションを実行するには、この設定と **[メールボックス インテリジェンスを有効にする]** 設定の両方をオンにする必要があります。

メールボックス インテリジェンスによって検出された偽装の試みの場合は、次のアクションを使用できます:

- **アクションを適用しない**: 既定値。 このアクションの結果は、**[メールボックス インテリジェンスを有効にする]** がオンになっているが、**[インテリジェンス偽装に対する保護を有効にする]** がオフになっている場合と同じ結果になります。
- **メッセージを他のメール アドレスにリダイレクトする**
- **受信者の [迷惑メール] フォルダーにメッセージを移動する**
- **メッセージを検疫する**: このアクションを選択した場合は、メールボックス インテリジェンス保護によって検疫されたメッセージに適用される検疫ポリシーを選択することもできます。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。
- **メッセージを配信し、Bcc 行に他のアドレスを追加する**
- **メッセージが配信される前にメッセージを削除する**

##### 偽装に関する安全性のヒント

偽装に関する安全性のヒントは、メッセージが偽装の試みとして識別されると、ユーザーに表示されます。 次の安全性のヒントを利用できます:

- **ユーザー偽装に関する安全性のヒントを表示する**: 差出人アドレスには、ユーザー偽装に対する保護で指定されたユーザーが含まれています。 **[ユーザーの保護を有効にする]** がオンになっていて構成されている場合にのみ使用できます。

    このセキュリティのヒントは、メッセージの **X-Forefront-Antispam-Report** ヘッダー内の `SFTY` フィールドの値 9.20 によって制御されます。 テキストには次が示されています:

>
>  &lt;送信者&gt;は、以前にメールを送信したユーザーに似ていますが、そのユーザーではない可能性があります。

    [Image: ユーザー偽装の安全性に関するヒントを含むメール メッセージのスクリーンショット。]
- **ドメイン偽装の安全性のヒントを表示する**: 差出人アドレスには、ドメイン偽装に対する保護で指定されたドメインが含まれています。 **[保護するドメインを有効にする]** がオンになっていて構成されている場合にのみ使用できます。

    この安全ヒントは、メッセージの **X-Forefront-Antispam-Report** ヘッダー内の `SFTY` フィールドの値 9.19 によって制御されます。 テキストには次が示されています:

>
> この送信者は、あなたの組織に関連付けられているドメインを偽装している可能性があります。

    [Image: ドメイン偽装の安全性に関するヒントを含むメール メッセージのスクリーンショット。]
- **ユーザー偽装で異常な文字が使用されている場合の安全性のヒントを表示する**: ユーザー偽装保護の対象として指定した送信者の From アドレスに、数学記号と文字の組み合わせや、大文字と小文字の不自然な混在など、通常とは異なる文字セットが含まれています。 **[ユーザーの保護を有効にする]** がオンになっていて構成されている場合にのみ使用できます。 テキストには次が示されています:

>
> メール アドレス `<email address>` には、予期しない文字または数字が含まれています。 このメッセージを操作しないことをお勧めします。

注:

安全に関するヒントは、以下のメッセージには表示されません:

- S/MIME 署名付きメッセージ。
- 組織の設定で許可されるメッセージ。

##### 信頼できる送信者とドメイン

信頼された送信者とドメインは、偽装に対する保護設定の例外です。 指定された送信者と送信者ドメインからのメッセージは、ポリシーによって偽装ベースの攻撃として分類されることはありません。 つまり、保護された送信者、保護されたドメイン、またはメールボックス インテリジェンス保護に対するアクションは、これらの信頼された送信者または送信者ドメインには適用されません。 これらのリストの上限は 1,024 エントリです。

注:

信頼されたドメイン エントリには、指定したドメインのサブドメインは含まれません。 サブドメインごとにエントリを追加する必要があります。

次の送信者からの Microsoft 365 システム メッセージが偽装試行として識別された場合は、信頼できる送信者の一覧に送信者を追加できます:

- `noreply@email.teams.microsoft.com`
- `noreply@emeaemail.teams.microsoft.com`
- `no-reply@sharepointonline.com`

#### Microsoft Defender for Office 365 でのフィッシング対策ポリシーのフィッシング メールのしきい値

次のフィッシングメールのしきい値は、Defender for Office 365 のフィッシング対策ポリシーでのみ使用できます。 これらのしきい値は、フィッシング判定のメッセージに機械学習モデルを適用するための感度を制御します:

- **1 - Standard**: 既定値。 メッセージに対して実行されるアクションの重大度は、メッセージがフィッシング (低、中、高、または非常に高い信頼度) であるという信頼度によって異なります。 たとえば、非常に高い信頼度で識別されたメッセージには、最も重大なアクションが適用されます。 信頼度が低い状態で識別されたメッセージでは、あまり重大なアクションが適用されません。
- **2 - 攻撃的:** 高い信頼度を持つフィッシングとして識別されたメッセージは、非常に高い信頼度で識別されたかのように扱われます。
- **3 - 攻撃的**: 中程度または高い信頼度を持つフィッシングとして識別されたメッセージは、非常に高い信頼度で識別されたかのように扱われます。
- **4 - 最も攻撃的:** 低、中、または高い信頼度を持つフィッシングとして識別されたメッセージは、非常に高い信頼度で識別されたかのように扱われます。

この設定を増やすと、誤検知 (不適切とマークされた良好なメッセージ) が発生する可能性が高くなります。 推奨設定の詳細については、「[Microsoft Defender for Office 365 フィッシング対策ポリシーでのフィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。

#### スプーフィングと偽装

**スプーフィング**は、送信者のメール アドレスまたはドメインを偽造して信頼できるソースのように見せかける攻撃者です。 攻撃者は、メッセージ ヘッダー内の送信者のメール アドレス (差出人アドレス、`5322.From` アドレス、または P2 送信者とも呼ばれます) を操作して、受信者を欺きます。

- すべてのクラウド メールボックスのフィッシング対策保護には、SPF、DKIM、DMARC 検証による基本的なスプーフィング検出が含まれます。
- Defender for Office 365 には、なりすまし攻撃に対する高度な検出と軽減のための強化されたスプーフィング インテリジェンスが含まれています。

**偽装**とは、信頼できるユーザー、ドメイン、またはブランドを模倣して、受信者をだましてメールが本物であると信じ込ませる攻撃者です。 攻撃者は、多くの場合、実際のユーザーまたはドメイン名 (たとえば、`mithun@ćóntoso.com` の代わりに `mithun@contoso.com`) の微妙なバリエーションを使用します。

- すべてのクラウド メールボックスのフィッシング対策保護には、偽装に対する保護は含まれません。
- Defender for Office 365には、ユーザーとドメインの偽装保護が含まれており、管理者は検出のために信頼されたエンティティとしきい値を定義できます。

偽装は、攻撃者が類似ドメインを作成し、有効な DNS レコードを公開した場合に、メール認証チェック (SPF、DKIM、DMARC) に合格する可能性があります。 認証を渡しても、攻撃者は信頼されたドメインまたはユーザーを偽装して受信者を欺いています。 こうした動作については、Defender for Office 365 によって提供される高度な偽装に対する保護の重要性が指摘されます。

メール保護の種類の処理順序とポリシーの優先順位については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-policies-eop-configure"} -->
## すべてのクラウド メールボックスのフィッシング詐欺対策ポリシーを構成する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、すべてのクラウド メールボックスのフィッシング詐欺対策ポリシーを作成、変更、削除する方法について説明することができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、すべてのクラウド メールボックスのフィッシング詐欺対策ポリシーによって、なりすまし対策保護が提供されます。 詳細については、「[フィッシング詐欺対策ポリシーでのなりすまし設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)」を参照してください。

既定のフィッシング詐欺対策ポリシーは、すべての受信者に自動的に適用されます。 より細かく設定できるように、カスタムのフィッシング詐欺対策保護ポリシーを作成し、組織内の指定したユーザー、グループ、またはドメインに適用することもできます。

ヒント

カスタム フィッシング詐欺対策ポリシーを作成して管理する代わりに、通常、すべてのユーザーをオンにして、事前設定された Standard または Strict のセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

フィッシング詐欺対策ポリシーは、Microsoft Defender ポータルまたは [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で構成します。

Microsoft Defender for Office 365 を持つ組織のフィッシング詐欺対策ポリシー手順については、「[Microsoft Defender for Office 365 でフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**閲覧のみの組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- Defender for Office 365 でのフィッシング詐欺対策ポリシーの推奨設定については、「[Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-in-microsoft-defender-for-office-365)」を参照してください。

    ヒント

    既定またはカスタムのフィッシング詐欺対策ポリシーの設定は、受信者が[既定の標準または厳格セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合は、無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
- 新しいポリシーまたは更新されたポリシーが適用されるまで、最大 30 分かかります。

### Microsoft Defender ポータルを使用して、フィッシング詐欺対策ポリシーを作成する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**[ポリシー]**]セクションの &gt;&gt;&gt;**[フィッシング詐欺対策]** に移動します。 **[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
2. **[フィッシング詐欺対策]** ページで **[作成]** を選択して、新しいフィッシング詐欺対策ポリシー ウィザードを開きます。
3. **[ポリシー名]** ページで、次の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    **[ポリシー名]** ページが終了したら、**[次へ]** を選択します。
4. **ユーザー、グループ、およびドメイン**ページで、ポリシーを適用する内部の受信者を特定します (受信者条件)。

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

        ポリシーは、役員グループのメンバーである場合`romain@contoso.com`、 に適用されます。 それ以外の場合、ポリシーは適用されません。
    - **これらのユーザー、グループ、およびドメインを除外する**: ポリシーが適用される内部の受信者に関する例外 (受信者の例外) を追加するには、このオプションを選択して例外を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    **[ユーザー]、[グループ]、[ドメイン]** ページが完了したら、**[次へ]** を選択します。
5. **[フィッシングのしきい値と保護]** ページで、**[有効なスプーフィング インテリジェンス]** チェック ボックスを使用して、スプーフィング インテリジェンスを有効または無効にします。 この設定は既定で選択されているため、選択したままにしておくことをお勧めします。 次のページで、ブロックされたなりすまし送信者からのメッセージに対して実行するアクションを指定します。

    スプーフィング インテリジェンスを無効にするには、チェック ボックスをオフにします。

    注:

    MX レコードが Microsoft 365 を指していない場合は、スプーフィング インテリジェンスをオフにする必要はありません。代わりにコネクタの拡張フィルター処理を有効にします。 手順については、「[Exchange Online のコネクタの拡張フィルター](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。

    **[フィッシングのしきい値と保護]** ページが完了したら、**[次へ]** を選択します。
6. **[アクション]** ページで、次の設定を構成します。

    - **メッセージがなりすましとして検出されたときに DMARC レコード ポリシーを優先します**: この設定は既定で選択され、送信者が明示的な [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) チェックに失敗し、DMARC ポリシーが `p=quarantine` または `p=reject` に設定されているメッセージに対する処理を、制御できるようにします。

        - **メッセージがなりすましとして検出され、DMARC ポリシーが p=quarantine に設定されている場合**: 次のいずれかのアクションを選択します:

            - **メッセージを検疫する**: 既定値です。
            - **メッセージを受信者の迷惑メール フォルダーに移動する**
        - **メッセージがなりすましとして検出され、DMARC ポリシーが p=reject に設定されている場合**: 次のいずれかのアクションを選択します。

            - **メッセージを検疫する**
            - **メッセージを拒否する**: 既定値です。

        詳細については、「[スプーフィング防止と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。
    - **スプーフィング インテリジェンスによってメッセージがなりすましとして検出された場合**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合のみ使用可能です。 ブロックされたなりすまし送信者からのメッセージに対して、ドロップダウン リストから次のいずれかのアクションを選択します。

        - **メッセージを受信者の迷惑メール フォルダーに移動する** (既定)
        - **メッセージを検疫する**: このアクションを選択すると、**[検疫ポリシーの適用]** ボックスが表示され、スプーフィング インテリジェンス保護によって検疫されたメッセージに適用される検疫ポリシーを選択します。

            検疫ポリシーを選択しない場合は、スプーフィング インテリジェンス検出の既定の検疫ポリシー (DefaultFullAccessPolicy) が使用されます。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。
    - **[安全性のヒントとインジケーター]** セクション: 次の設定を構成します。

        - **初めて連絡してきた相手に関する安全性に関するヒントを表示する**: 詳細については「[初めて連絡してきた相手に対する安全性に関するヒント](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#first-contact-safety-tip)」を参照してください。
        - **なりすましの可能性がある、認証されていない送信者に対して (?) を表示します**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合にのみ使用できます。 メッセージが SPF または DKIM チェックに合格せず、**かつ**メッセージが DMARC または[複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)に合格しない場合は、Outlook の [差出人] ボックスの送信者の写真に疑問符 (?) を追加します。 この設定は、既定で選択されています。
        - **"経由" タグを表示する**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合にのみ使用可能です。 DKIM 署名または `chris@contoso.com` アドレスのドメインと異なる場合は、[差出人] アドレスに "経由" (例: fabrikam.com 経由の ) という名前のタグを追加します。 この設定は、既定で選択されています。

        設定を有効にするには、チェック ボックスをオンにします。 無効にするには、チェック ボックスをオフにします。

        これらのインジケーターの例については、「[認証されていない送信者インジケーター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#unauthenticated-sender-indicators)」を参照してください。

    **[アクション]** ページが完了したら、**[次へ]** を選択します。
7. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー]** ページが完了したら、**[次へ]** を選択します。
8. **[新しく作成されたフィッシング詐欺対策ポリシー]** ページで、リンクを選択してポリシーを表示したり、フィッシング詐欺対策ポリシーを表示したり、フィッシング詐欺対策ポリシーの詳細を確認したりできます。

    **[新しく作成されたフィッシング詐欺対策ポリシー]** ページで **[完了]** を選択します。

    **[フィッシング詐欺対策]** ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーの詳細を表示する

Microsoft Defender ポータルで、**[ポリシー]** セクションの、&gt;&gt;&gt;**[フィッシング詐欺対策]** に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。

**[フィッシング詐欺対策]** ページでは、フィッシング詐欺対策ポリシーの一覧に、以下のプロパティが表示されます。

- **名前**
- **状態**: 値は次のとおりです。
    - 既定のフィッシング詐欺対策ポリシーの場合は、**[常にオン]**。
    - **[オン]**、またはその他の迷惑メール対策ポリシーの場合は **[オフ]**。
- **優先度**: 詳細については、「カスタマイズできるスパム対策ポリシーの優先順位を設定する」セクションを参照してください。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

**[フィルター]** を使用して、**時間の範囲** (作成日) または **[状態]** でポリシーをフィルター処理します。

**[検索]** ボックスとそれに対応する値を使用して、特定のフィッシング詐欺対策ポリシーを検索します。

**[エクスポート]** を使用して、ポリシーの一覧を CSV ファイルにエクスポートします。

名前の横にあるチェック ボックス以外の行をどこでもクリックしてポリシーを選択し、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを閉じずに、他のフィッシング対策ポリシーの詳細を表示するには、ポップアップの上部にある **[前の項目]** と **[次の項目]** を使用します。

### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーに対する操作を実行する

Microsoft Defender ポータルでフィッシング対策ポリシーを有効、無効、削除、または変更するには、次の手順に従います。

1. Microsoft Defender ポータルで、**[ポリシー]** セクションの、&gt;&gt;&gt;**[フィッシング詐欺対策]** に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
2. **[フィッシング対策]** ページで、次のいずれかの方法でフィッシング対策ポリシーを選択します。

    - 名前の横にあるチェックボックスを選択して、一覧からポリシーを選択します。 表示される **[その他のアクション]** のドロップダウン リストでは、次の操作が使用可能です。

        - **選択したポリシーを有効にします**。
        - **選択したポリシーを無効にします**。
        - **選択したポリシーを削除します**。

        [Image: ポリシーが選択され、[その他のアクション] コントロールが展開された [フィッシング詐欺対策] ページ。]
    - 名前の横にあるチェック ボックス以外の行の任意の場所をクリックして、リストからポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

        - 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
        - **有効にする**、または**無効にする** (カスタム ポリシーのみ)
        - **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
        - **ポリシーを削除する** (カスタム ポリシーのみ)

        [Image: カスタムフィッシング詐欺対策ポリシーの詳細ポップアップ。]

変更、有効化、無効化、優先度の設定、および削除アクションについては、次のセクションで説明します。 フィッシング対策ポリシーの変更、 カスタムフィッシング対策ポリシーの有効化または無効化、 カスタムフィッシング対策ポリシーの優先順位の設定、 およびカスタムフィッシング対策ポリシーの削除。

#### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーを変更する

名前の横にあるチェック ボックス以外の行をどこでもクリックして、既定のフィッシング詐欺対策ポリシー、またはカスタム ポリシーを選択すると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 編集可能な設定には、ポリシー名と説明、受信者フィルター (ユーザー、グループ、ドメイン)、スプーフィング インテリジェンス保護、スプーフィングと DMARC エラーのアクション、および安全性のヒントとインジケーターが含まれます。 これらの設定の詳細については、「Microsoft Defender ポータルを使用してフィッシング対策ポリシーを作成する」を参照してください。

既定のポリシーでは、ポリシー名を変更できず、受信者フィルターの設定もありません (ポリシーはすべての受信者に適用されます)。 ただし、ポリシー内のその他すべての設定は変更可能です。

既定のセキュリティ ポリシーに関連付けられている、**既定の標準セキュリティ ポリシー**および**既定の厳格セキュリティ ポリシー**、という名前のフィッシング詐欺対策ポリシーは、[既定のセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)に関連付けられているため、詳細ポップアップでポリシー設定を変更することはできません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

#### Microsoft Defender ポータルを使用して、カスタマイズできるフィッシング詐欺対策ポリシーを有効または無効にする

既定のフィッシング詐欺対策ポリシーは常に有効であり、無効にすることはできません。

既定の標準および厳格セキュリティ ポリシーに関連付けられているフィッシング詐欺対策ポリシーを、有効または無効にすることはできません。  の https://security.microsoft.com/presetSecurityPolicies ページで、既定の標準または厳格セキュリティ ポリシーを、有効または無効にします。

カスタマイズできる有効なフィッシング対策ポリシー (**状態**が **[オン]**) を選択した後、次のいずれかの方法で無効にします。

- **[フィッシング詐欺対策] ページ**: **[その他のアクション]**&gt;**[選択したポリシーを無効にする]** を選択します。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[無効にする]** を選択します。

カスタマイズできる無効なフィッシング対策ポリシー (**状態**が **[オン]**) を選択した後、次のいずれかの方法で有効にします。

- **[フィッシング詐欺対策] ページで**: **その他のアクション**&gt;**選択したポリシーを有効にする**を選択します。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[有効にする]** を選択します。

**[フィッシング対策]** ページで、ポリシーの**状態**の値が、**有効**または**無効**になりました。

#### Microsoft Defender ポータルを使用してカスタムのフィッシング詐欺対策ポリシーの優先度を設定する

フィッシング詐欺対策ポリシーは、**[フィッシング詐欺対策]** ページに表示される順序で処理されます:

- **Strict プリセット セキュリティ ポリシーに関連付けられている Strict Preset Security Policy** という名前のフィッシング対策ポリシーは、常に最初に適用されます (Defender ポータルで Strict プリセット セキュリティ ポリシーが[ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- 既定の標準セキュリティポリシーに関連付けられている、**既定の標準セキュリティ ポリシー**という名前のフィッシング対策ポリシーは (厳格な既定のセキュリティポリシーが有効な場合)、常に次に適用されます。
- カスタマイズできるフィッシング詐欺対策ポリシーは、優先度順で次に適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいポリシーは既存のカスタムポリシーの中で最も低い優先度 (最初は 0、次は 1 など) よりも低い優先順位で作成されます。
    - 2 つのポリシーが同じ優先度を持つことはできません。
- 既定のフィッシング詐欺対策ポリシーの優先度の値は**最低**で、変更することはできません。

フィッシング詐欺対策保護は、最初のポリシー (その受信者の最も優先度の高いポリシー) が適用された後、受信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にあるチェック ボックス以外の行の任意の場所をクリックしてカスタマイズできるフィッシング詐欺対策ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先度を増減できます:

- **[フィッシング詐欺対策]** ページの**優先度**の値が **0** のカスタム ポリシーには、詳細ポップアップの上部に **[優先度を下げる]** アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

**[フィッシング詐欺対策]** ページに戻ると、一覧のポリシーの順序が更新された**優先度**の値と一致しています。

#### Microsoft Defender ポータルを使用して、カスタムのフィッシング詐欺対策ポリシーを削除する

既定のフィッシング詐欺対策ポリシー、または**既定のセキュリティ ポリシー**に関連付けられている、**既定の標準セキュリティ ポリシー**、 および[既定の厳格セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)は、削除できません。

Warning

カスタムフィッシング対策ポリシーを削除すると、ポリシー一覧から完全に削除されます。 続行する前に、ポリシーを慎重に確認してください。

カスタマイズできるフィッシング詐欺対策ポリシーを選択したら、次のいずれかの方法を使用して削除します:

- **[フィッシング詐欺対策] ページで**: **[その他のアクション]**&gt;**[選択したポリシーの削除]** を選択します。
- **ポリシーの詳細ポップアップで**: ポップアップの上部にある **[削除ポリシー]** を選択します。

警告ダイアログが開いたら、**[はい]** を選択します。

**[フィッシング詐欺対策]** ページで、削除されたポリシーが表示されなくなりました。

### Exchange Online PowerShell を使用してフィッシング対策ポリシーを構成する

PowerShell では、フィッシング詐欺対策ポリシーの基本的な要素は次のとおりです:

- **フィッシング詐欺対策ポリシー**: 有効または無効にするフィッシング詐欺対策、それらの保護に適用するアクション、およびその他のオプションを指定します。
- **フィッシング詐欺対策ルール**: 関連付けられているフィッシング詐欺対策ポリシーの優先度フィルターと受信者フィルター (ポリシーが適用されるユーザー) を指定します。

これら 2 つの要素の違いは、Microsoft Defender ポータルでフィッシング詐欺対策ポリシーを管理するに当たって明白ではありません:

- Defender ポータルでポリシーを作成する場合、実際には、両方に同じ名前を使用して、フィッシング詐欺対策ルールと関連するフィッシング詐欺対策ポリシーを同時に作成しています。
- Defender ポータルでポリシーを変更すると、名前、優先度、有効または無効、受信者フィルターに関連する設定によってフィッシング詐欺対策ルールが変更されます。 その他のすべての設定により、関連するフィッシング詐欺対策ポリシーが変更されます。
- Defender ポータルでポリシーを削除すると、フィッシング詐欺対策ルールと関連するフィッシング詐欺対策ポリシーが同時に削除されます。

Exchange Online PowerShell では、フィッシング詐欺対策ポリシーとフィッシング詐欺対策ルールの違いは明白です。 **\*-AntiPhishPolicy** コマンドレットを使用してフィッシング詐欺対策ポリシーを管理し、**\*-AntiPhishRule** コマンドレットを使用してフィッシング詐欺対策ルールを管理します。

- PowerShell では、まずフィッシング詐欺対策ポリシーを作成し、次にフィッシング詐欺対策ルールを作成します。このルールは、ルールが適用される関連ポリシーを識別します。
- PowerShell では、フィッシング詐欺対策ポリシーとフィッシング詐欺対策ルールの設定を個別に変更します。
- PowerShell からフィッシング詐欺対策ポリシーを削除しても、対応するフィッシング詐欺対策ルールは自動的に削除されません。その逆も同様です。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを作成する

次の手順を使用して、フィッシング詐欺対策ポリシーとそれに関連付けられている規則Exchange Online PowerShell で作成します。

PowerShell では、2 段階の手順でフィッシング詐欺対策ポリシーを作成します:

1. フィッシング詐欺対策ポリシーを作成します。
2. ルールが適用されるフィッシング詐欺対策ポリシーを指定するフィッシング詐欺対策ルールを作成します。

**注**:

- 新しいフィッシング詐欺対策ルールを作成し、関連付けられていない既存のフィッシング詐欺対策ポリシーを割り当てることができます。 フィッシング詐欺対策ルールを複数のフィッシング詐欺対策ポリシーに関連付けることはできません。
- ポリシーを作成するまで、Microsoft Defender ポータルで使用できない次の設定を、PowerShell で新しいフィッシング詐欺対策ポリシーに構成できます:

    - 新しいポリシーを "無効" として作成します (*New-AntiPhishRule* コマンドレットでは "`$false`")。
    - 作成中にポリシーの優先度を設定します (*New-AntiPhishRule* コマンドレットで、&lt;**&gt;[数字]**)。
- PowerShell で作成した新しいフィッシング詐欺対策ポリシーは、フィッシング詐欺対策ルールにポリシーを割り当てるまで Microsoft Defender ポータルに表示されません。

##### 手順 1: PowerShell を使用してフィッシング詐欺対策ポリシーを作成する

フィッシング詐欺対策ポリシーを作成するには、次の構文を使用します:

```powershell
New-AntiPhishPolicy -Name "<PolicyName>" [-AdminDisplayName "<Comments>"] [-EnableSpoofIntelligence <$true | $false>] [-AuthenticationFailAction <MoveToJmf | Quarantine>] [-HonorDmarcPolicy <$true | $false>] [-DmarcQuarantineAction <MoveToJmf | Quarantine>] [-DmarcRejectAction <Quarantine | Reject>] [-EnableUnauthenticatedSender <$true | $false>] [-EnableViaTag <$true | $false>] [-SpoofQuarantineTag <QuarantineTagName>]
```

この例では、次の設定を使用して Research Quarantine という名前のフィッシング詐欺対策ポリシーを作成します:

- 説明は、リサーチ部門のポリシーです。
- スプーフィング検出の既定のアクションを "検疫" に変更し、検疫済みメッセージの既定の検疫ポリシーを使用します (*SpoofQuarantineTag* パラメーターは使用されません)。
- 送信者 DMARC ポリシーでの `p=quarantine` と `p=reject` の適用は既定で有効になっています (*HonorDmarcPolic* パラメーターは使用せず、既定値は `$true`です)。
    - 送信者の DMARC ポリシーが `p=quarantine` の場合、DMARC に不合格だったメッセージは検疫されます (*DmarcQuarantineAction* パラメーターは使用せず、既定値は Quarantine です)。
    - 送信者の DMARC ポリシーが `p=reject` されている DMARC に失敗したメッセージは拒否されます ( *DmarcRejectAction* パラメーターは使用せず、既定値は Reject です)。

```powershell
New-AntiPhishPolicy -Name "Monitor Policy" -AdminDisplayName "Research department policy" -AuthenticationFailAction Quarantine
```

構文とパラメーターの詳細については、「[New-MalwareFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/New-AntiPhishPolicy)」を参照してください。

ヒント

フィッシング詐欺対策フィルター ポリシーで使用する[PowerShell を使用して、フィッシング詐欺対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-phishing-policies)」を参照してください。

##### 手順 2: PowerShell を使用して送信フィッシング フィルター ルールを構成する

フィッシング詐欺対策ルールを作成するには、次の構文を使用します:

```powershell
New-AntiPhishRule -Name "<RuleName>" -AntiPhishPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"]
```

この例では、次の条件を持つ Research Department という名前のフィッシング詐欺対策ルールを作成します:

- ルールは、Research Quarantine という名前のフィッシング詐欺対策ポリシーに関連付けられています。
- ルールは Research Department という名前のグループのメンバーに適用されます。
- *優先度*パラメーターを使用していないため、既定の優先順位が使用されます。

```powershell
New-AntiPhishRule -Name "Research Department" -AntiPhishPolicy "Research Quarantine" -SentToMemberOf "Research Department"
```

構文とパラメーターの詳細については、「[New-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/New-AntiPhishRule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを表示する

既存のフィッシング詐欺対策ポリシーを表示するには、次の構文を使用します:

```powershell
Get-AntiPhishPolicy [-Identity "<PolicyIdentity>"] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

この例では、指定したプロパティと共に、すべてのフィッシング詐欺対策ポリシーの概要リストを返します。

```powershell
Get-AntiPhishPolicy | Format-Table Name,IsDefault
```

この例では、Executives というフィッシング フィルター ポリシーのすべてのプロパティの値を戻します。

```powershell
Get-AntiPhishPolicy -Identity "Executives"
```

構文とパラメーターの詳細については、「[Get-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Get-AntiPhishPolicy)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを表示する

既存のフィッシング 詐欺対策ルールを表示するには、次の構文を使用します:

```powershell
Get-AntiPhishRule [-Identity "<RuleIdentity>"] [-State <Enabled | Disabled] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

この例では、指定したプロパティと共に、すべてのフィッシング詐欺対策ルールの概要リストを返します。

```powershell
Get-AntiPhishRule | Format-Table Name,Priority,State
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```powershell
Get-AntiPhishRule -State Disabled | Format-Table Name,Priority
```

```powershell
Get-AntiPhishRule -State Enabled | Format-Table Name,Priority
```

この例では、Contoso Executives というフィッシング詐欺対策ルールのすべてのプロパティの値を返します。

```powershell
Get-AntiPhishRule -Identity "Contoso Executives"
```

構文とパラメーターの詳細については、「[Get-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Get-AntiPhishrule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを調査および変更する

次の項目以外は、PowerShell でフィッシング対策ポリシーを変更する場合と、ポリシーを作成する場合と同じ設定を使用できます。 これらの設定には、スプーフィング インテリジェンス、認証失敗アクション、DMARC ポリシーの優先、認証されていない送信者インジケーター、検疫タグが含まれます。 パラメーターの完全な一覧については、「 [New-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/New-AntiPhishPolicy) 」および 「手順 1: PowerShell を使用してフィッシング対策ポリシーを作成する」を参照してください。

- 特定のポリシーを既定のポリシー (全員に適用され、常に*最も低い*優先度を持ち、削除することはできない) に切り替える **MakeDefault** スイッチは、PowerShell でフィッシング詐欺対策ポリシーを変更するときにのみ使用できます。
- フィッシング詐欺対策ポリシーの名前を変更することはできません (**Set-AntiPhishPolicy** コマンドレットには *Name* パラメーターがありません)｡ Microsoft Defender ポータルでフィッシング詐欺対策ポリシーの名前を変更してもフィッシング詐欺対策の*ルール*の名前を変更しているに過ぎません。

PowerShell で既存のフィッシング対策ポリシーを変更するには、次の構文を使用します。

```powershell
Set-AntiPhishPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Set-AntiPhishPolicy)」を参照してください。

ヒント

フィッシング詐欺対策フィルター ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用して、フィッシング詐欺対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-phishing-policies)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを変更する

PowerShell でフィッシング詐欺対策ルールを変更するときに使用できない唯一の設定は、無効なルールの作成を可能にする*有効*パラメーターです。 既存のフィッシング詐欺対策ルールを有効または無効にするには、次のセクションを参照してください。

それ以外の場合は、「 手順 2: PowerShell を使用してフィッシング対策ルールを作成する」の説明に従って、ルールを作成するときに同じ設定を使用できます。

PowerShell で既存のフィッシング対策ルールを変更するには、次の構文を使用します。

```powershell
Set-AntiPhishRule -Identity "<RuleName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-antiphishrule)」を参照してください。

#### PowerShell を使ってフィッシング フィルター ルールを有効または無効にする

PowerShell でフィッシング詐欺対策ルールを有効または無効にすると、フィッシング詐欺対策ポリシー (フィッシング詐欺対策ルールと割り当てられたフィッシング詐欺対策ポリシー) 全体が有効または無効になります。 既定のフィッシング詐欺対策ポリシーを有効または無効にできません (すべての受信者に常に適用されます)。

PowerShell でフィッシング対策ルールを有効または無効にするには、次の構文を使用します。

```powershell
<Enable-AntiPhishRule | Disable-AntiPhishRule> -Identity "<RuleName>"
```

この例では、Marketing Department というフィッシング フィルター ルールを無効化します。

```powershell
Disable-AntiPhishRule -Identity "Marketing Department"
```

この例では、同じルールを有効にします。

```powershell
Enable-AntiPhishRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Enable-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-antiphishrule)」および「[Disable-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-antiphishrule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell でフィッシング詐欺対策ルールの優先度を設定するには、次の構文を使用します:

```powershell
Set-AntiPhishRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```powershell
Set-AntiPhishRule -Identity "Marketing Department" -Priority 2
```

**注**:

- 新しく作成したルールの優先度を設定するには、代わりに *New-PhishRule* コマンドレットの**優先度**パラメーターを使用します。
- 既定のフィッシング詐欺対策フィルター ポリシーには、対応するフィッシング詐欺対策フィルター ルールがなく、常に、**最も低い**優先度が設定されており、変更はできません。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを削除する

PowerShell を使用してフィッシング詐欺対策ポリシーを削除する場合、対応するフィッシング詐欺対策ルールは削除されません。

Warning

フィッシング対策ポリシーの削除は永続的であり、関連付けられているフィッシング対策ルールは削除されません。 孤立したフィッシング対策ルールは無効ですが、混乱を避けるために個別に削除する必要があります。

PowerShell でフィッシング フィルター ポリシーを削除するには、次の構文を使用します:

```powershell
Remove-AntiPhishPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department というフィッシング フィルター ポリシーを削除します。

```powershell
Remove-AntiPhishPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Remove-AntiPhishPolicy)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを削除する

PowerShell を使用してフィッシング詐欺対策ルールを削除する場合、対応するフィッシング詐欺対策ポリシーは削除されません。

Warning

フィッシング対策ルールの削除は永続的です。 関連付けられているフィッシング対策ポリシーは自動的に削除されず、受信者には適用されなくなります。 孤立したフィッシング対策ポリシーが不要になった場合は、個別に削除します。

PowerShell でフィッシング詐欺対策ルールを削除するには、この構文を使用します:

```powershell
Remove-AntiPhishRule -Identity "<PolicyName>"
```

この例では、Marketing Department というフィッシング詐欺対策ルールを削除します。

```powershell
Remove-AntiPhishRule -Identity "Marketing Department"
```

構文およびパラメーターの詳細については、「[Remove-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Remove-AntiPhishRule)」を参照してください。

### 正常な動作を確認する方法

すべてのクラウド メールボックスに対してフィッシング詐欺対策ポリシーが正常に構成されたことを確認するには、次のいずれかの手順を実行します:

- で Microsoft Defender ポータルの https://security.microsoft.com/antiphishing ページで、ポリシーの一覧、**Status** 値、および **Priority** 値を確認します。 詳細を表示するには、名前をクリックし、表示されるポップアップで詳細を見て一覧からポリシーを選択します。
- Exchange Online PowerShell で、&lt;Name&gt;をポリシーまたはルールの名前に置き換え、次のコマンドを実行してフィッシング対策ポリシーとルールの設定を確認します。

    ```powershell
    Get-AntiPhishPolicy -Identity "<Name>"
    ```

    ```powershell
    Get-AntiPhishRule -Identity "<Name>"
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-policies-mdo-configure"} -->
## 詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、Office 365のMicrosoft Defenderを持つ組織で使用できる高度なフィッシング対策ポリシーを作成、変更、削除する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Defender for Office 365 を含む、またはアドオン サブスクリプションとして利用している Microsoft 365 組織では、フィッシング対策ポリシーによって次の種類の保護が提供されます。

- すべてのクラウド メールボックスのフィッシング対策ポリシーで使用できるのと同じなりすまし対策保護。 詳細については、「 [スプーフィング設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)」を参照してください。
- 他の種類のフィッシング攻撃からの偽装防止保護。 詳細については、「[Microsoft Defender for Office 365 のフィッシング対策ポリシーにおける排他的な設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#exclusive-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。

既定のフィッシング詐欺対策ポリシーは、すべての受信者に自動的に適用されます。 より細かく設定できるように、カスタムのフィッシング詐欺対策保護ポリシーを作成し、組織内の指定したユーザー、グループ、またはドメインに適用することもできます。

ヒント

カスタム フィッシング詐欺対策ポリシーを作成して管理する代わりに、通常、すべてのユーザーをオンにして、事前設定された Standard または Strict のセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

Office 365のMicrosoft Defenderでの脅威保護のしくみについては、「Office 365の[Microsoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。

フィッシング詐欺対策ポリシーは、Microsoft Defender ポータルまたは [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で構成します。 開始する前に、必要なアクセス許可を含む 前提条件を確認してください。

Defender for Office 365を使用しない組織のフィッシング対策ポリシー手順については、「[すべてのクラウド メールボックスのフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)」を参照してください。

### はじめに把握しておくべき情報

フィッシング対策ポリシーを作成または管理する前に、次の前提条件を確認してください。

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)（Email & collaboration の Defender for Office 365 権限と Exchange Online permissions トグルの両方が アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません）：承認および設定/セキュリティ設定/コア セキュリティ設定 (管理) または 承認および設定/セキュリティ設定/コア セキュリティ設定 (読み取り)。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**閲覧のみの組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- Defender for Office 365 でのフィッシング詐欺対策ポリシーの推奨設定については、「[Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-in-microsoft-defender-for-office-365)」を参照してください。

    ヒント

    既定またはカスタムのフィッシング詐欺対策ポリシーの設定は、受信者が[既定の標準または厳格セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合は、無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
- 新しいポリシーまたは更新されたポリシーが適用されるまで、最大 30 分かかります。

### Microsoft Defender ポータルを使用して、フィッシング詐欺対策ポリシーを作成する

Microsoft Defender ポータルでカスタムフィッシング詐欺対策ポリシーを作成するには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**フィッシング対策** に移動します。 **[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
2. **[フィッシング詐欺対策]** ページで **[作成]** を選択して、新しいフィッシング詐欺対策ポリシー ウィザードを開きます。
3. **[ポリシー名]** ページで、次の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    **[ポリシー名]** ページが終了したら、**[次へ]** を選択します。
4. **ユーザー、グループ、およびドメイン**ページで、ポリシーを適用する内部の受信者を特定します (受信者条件)。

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
    - **これらのユーザー、グループ、およびドメインを除外する**: ポリシーが適用される内部の受信者に関する例外 (受信者の例外) を追加するには、このオプションを選択して例外を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    **[ユーザー]、[グループ]、[ドメイン]** ページが完了したら、**[次へ]** を選択します。
5. [ **フィッシングのしきい値 & 保護** ] ページで、次の設定を構成します。

    - **フィッシングメールのしきい値**: スライダーを使用して、次のいずれかの値を選択します。

        - **1 - Standard** (この値は既定値です)。
        - **2 - アグレッシブ**
        - **3 - より積極的**
        - **4 - 最も積極的**

        この設定の詳細については、「Office 365の[Microsoft Defenderのフィッシング対策ポリシーでのフィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。
    - **偽装**: これらの設定は、受信メッセージの From アドレスで (個別またはドメイン別に) 検索する特定の送信者を識別するポリシーの条件です。 詳細については、「Office 365の[Microsoft Defenderのフィッシング対策ポリシーの偽装設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。

        - **ユーザーの保護を有効にする**: この設定は既定では選択されていません。 ユーザー偽装保護を有効にするには、[チェック] ボックスを選択し、[**管理 (nn) 送信者**] リンクを選択します。 ユーザー偽装検出のアクションは、次のページで特定します。

            表示名と電子メール アドレスの組み合わせによって保護する内部送信者と外部送信者を識別します。

            [ **ユーザーの追加] を選択します**。 開いた [ **ユーザーの追加]** ポップアップで、次の手順を実行します。

            - **内部ユーザー**: **[有効なメールの追加** ] ボックスをクリックするか、ユーザーのメール アドレスの入力を開始します。 表示 **される [推奨される連絡先** ] ドロップダウン リストでメール アドレスを選択します。 ユーザーの表示名が [ **名前の追加** ] ボックスに追加されます (変更できます)。 ユーザーの選択が完了したら、[ **追加**] を選択します。
            - **外部ユーザー**: [有効なメールの追加] ボックスにゲストの完全 **なメール アドレスを** 入力し、表示 **される [推奨される連絡先** ] ドロップダウン リストでメール アドレスを選択します。 電子メール アドレスは、[ **名前の追加** ] ボックスにも追加されます (表示名に変更できます)。

            追加したユーザーは、[**名前**と**Emailアドレス**で**ユーザーを追加**する] ポップアップに表示されます。 ユーザーを削除するには、エントリの横にある [  ] を選択します。

            [ **ユーザーの追加]** ポップアップが完了したら、[追加] を選択 **します**。

            **偽装保護の送信者の管理** ポップアウト画面に戻ると、選択したユーザーが **表示名** と **送信者のメール アドレス** で一覧表示されます。

            エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

            [ **検索** ] ボックスを使用して、ポップアップ上のエントリを検索します。

            エントリを追加するには、 [**ユーザーの追加]** を選択し、前の手順を繰り返します。

            エントリを削除するには、次のいずれかの手順を実行します。

            - 表示名の値の横にある空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
            - [**表示名**] 列ヘッダーの横にある空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

            **[なりすまし保護の送信者の管理]** フライアウトでの操作が完了したら、**[完了]** を選択して **[フィッシングのしきい値] & [保護]** ページに戻ります。

            注:

            フィッシング対策ポリシーごとに、ユーザー偽装に対する保護に最大 350 人のユーザーを指定できます。

            送信者と受信者が以前に電子メールで通信した場合、ユーザー偽装保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージは偽装の試みとして識別できます。

            ユーザーがフィッシング対策ポリシーの偽装に対する保護に既に含まれている場合は、別のフィッシング対策ポリシーで偽装に対する保護にユーザーを追加しようとすると、"メール アドレスは既に存在します" というエラーが表示されることがあります。このエラーは、Defender ポータルでのみ発生します。 Exchange Online PowerShell の *New-AntiPhishPolicy* コマンドレットまたは **Set-AntiPhishPolicy** コマンドレットで対応する TargetedUsersToProtect パラメーターを使用する場合、このエラーは発生しません**。**
        - **保護するドメインを有効にする**: この設定は既定では選択されていません。 ドメイン偽装保護を有効にするには、[チェック] ボックスを選択し、表示される次の設定の 1 つまたは両方を構成します。 ドメイン偽装検出のアクションは、次のページで特定します。

            - **所有しているドメインを含める**: この設定を有効にするには、[チェック] ボックスを選択します。 所有しているドメインを表示するには、[自分の **ドメインの表示**] を選択します。
            - **カスタム ドメインを含める**: この設定を有効にするには、[チェック] ボックスを選択し、[**管理 (nn) カスタム ドメイン]** リンクを選択します。 開いた**偽装保護のカスタム ドメインの管理**フライアウトで、次の手順を実行します。

            [ **ドメインの追加] を選択します**。

            表示される **[カスタム ドメインの追加** ] ポップアップで、[ **ドメイン** ] ボックスをクリックし、ドメイン値を入力し、ボックスの下に表示される値を選択します。 必要な回数だけこの手順を繰り返します。

            追加したドメインは、[ **カスタム ドメインの追加]** ポップアップに一覧表示されます。 ドメインを削除するには、値の横にある [  ] を選択します。

            **[カスタム ドメインの追加**] ポップアップが完了したら、[**ドメインの追加**] を選択します

            **なりすまし対策用のカスタム ドメインの管理**フライアウトに戻ると、入力したドメインが一覧表示されます。

            エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

            [ **検索** ] ボックスを使用して、ポップアップ上のエントリを検索します。

            エントリを追加するには、[ドメインの追加] 選択し、前の手順を繰り返します。

            エントリを削除するには、次のいずれかの手順を実行します。

            - ドメイン値の横の空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
            - [**ドメイン**] 列ヘッダーの横にある空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

            **なりすまし防止のカスタム ドメインを管理する** フライアウトでの作業が完了したら、**完了** を選択して **フィッシングのしきい値 & 保護** ページに戻ります。
        - **信頼できる送信者とドメインを追加する**: [ **管理] (nn) [信頼された送信者とドメイン**] を選択して、ポリシーの偽装保護の例外を指定します。 [ **偽装保護のカスタム ドメインの管理** ] ポップアップが開いたら、[ **送信者** ] タブに送信者を入力し、[ **ドメイン** ] タブにドメインを入力します。

            注:

            信頼できる送信者とドメイン エントリの最大数は 1024 です。

            - [**送信者**] タブ: [**送信者の追加**] を選択します。

                開いた [ **信頼できる送信者の追加]** ポップアップで、[ **有効なメールの追加** ] ボックスにメール アドレスを入力し、[ **追加**] を選択します。 必要な回数だけこの手順を繰り返します。 既存のエントリを削除するには、エントリの  を選択します。

                [ **信頼できる送信者の追加]** ポップアップが完了したら、[ **追加**] を選択します。

                [ **送信者** ] タブに戻ると、入力した送信者が一覧表示されます。

                エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

                [ **検索** ] ボックスを使用して、ポップアップ上のエントリを検索します。

                エントリを追加するには、[ **送信者の追加]** を選択し、前の手順を繰り返します。

                エントリを削除するには、次のいずれかの手順を実行します。

                - 送信者の値の横にある空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
                - [**送信者**] 列ヘッダーの横の空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

                **なりすまし対策のカスタム ドメインの管理**フライアウトの **送信者** タブでの作業が完了したら、**ドメイン** タブを選択してドメインを追加するか、**完了** を選択して **フィッシングのしきい値 & 保護** ページに戻ります。

                ヒント

                次の送信者からの Microsoft 365 システム メッセージが偽装試行として識別された場合は、信頼できる送信者の一覧に送信者を追加できます:

                - `noreply@email.teams.microsoft.com`
                - `noreply@emeaemail.teams.microsoft.com`
                - `no-reply@sharepointonline.com`
                - `noreply@planner.office365.com`
            - [**ドメイン**] タブ: [ドメインの追加] 選択します。 開いた [ **信頼されたドメインの追加]** ポップアップで、[ドメイン] ボックスに「 **domain** 」と入力し、表示されるドロップダウン リストでドメインを選択します。 必要な回数だけこの手順を繰り返します。 既存のエントリを削除するには、エントリの  を選択します。

                [ **信頼されたドメインの追加]** ポップアップが完了したら、[ **ドメインの追加**] を選択します。

                [ **ドメイン** ] タブに戻り、追加したドメインが一覧表示されます。

                エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

                [ **検索** ] ボックスを使用して、タブのエントリを検索します。

                エントリを追加するには、[ドメインの追加] 選択し、前の手順を繰り返します。

                エントリを削除するには、次のいずれかの手順を実行します。

                - ドメイン値の横の空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
                - ドメイン**列ヘッダー**の横の空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

                [**偽装保護のカスタム ドメインの管理**] ポップアップの [**ドメイン**] タブが完了したら、[**送信者**] タブを選択して送信者を追加するか、[**完了**] を選択して **[フィッシングのしきい値 & 保護**] ページに戻ります。

                注:

                信頼されたドメイン エントリには、指定したドメインのサブドメインは含まれません。 サブドメインごとにエントリを追加する必要があります。

            **なりすまし防止のカスタム ドメインを管理する** フライアウトでの作業が完了したら、**完了** を選択して **フィッシングのしきい値 & 保護** ページに戻ります。
        - **メールボックス インテリジェンスを有効にする**: この設定は既定で選択されているため、選択したままにすることをお勧めします。 メールボックス インテリジェンスをオフにするには、[チェック] ボックスをオフにします。
        - **偽装保護のインテリジェンスを有効にする**: この設定は、[ **メールボックス インテリジェンスを有効にする]** が選択されている場合にのみ使用できます。 この設定を使用すると、メールボックス インテリジェンスは、偽装試行として識別されるメッセージに対してアクションを実行できます。 メールボックス インテリジェンス検出に対して実行するアクションは、次のページで指定します。

            注:

            送信者と受信者が以前にメールで通信した場合、メールボックス インテリジェンス保護は機能しません。 送信者と受信者がメールで通信しなかった場合、メッセージはメールボックス インテリジェンスによる偽装の試みとして識別できます。

            メールボックス インテリジェンス保護を有効にするには、[チェック] ボックスを選択します。 メールボックス インテリジェンス検出のアクションは、次のページで指定します。
    - **[なりすまし**] セクション: **[スプーフィング インテリジェンスの有効化**] チェック ボックスを使用して、スプーフィング インテリジェンスのオンとオフを切り替えます。 この設定は既定で選択されているため、選択したままにしておくことをお勧めします。 次のページで、ブロックされたなりすまし送信者からのメッセージに対して実行するアクションを指定します。

        スプーフィング インテリジェンスを無効にするには、チェック ボックスをオフにします。

        注:

        MX レコードが Microsoft 365 を指していない場合は、スプーフィング インテリジェンスをオフにする必要はありません。代わりにコネクタの拡張フィルター処理を有効にします。 手順については、「[Exchange Online のコネクタの拡張フィルター](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。

    **[フィッシングのしきい値と保護]** ページが完了したら、**[次へ]** を選択します。
6. **[アクション]** ページで、次の設定を構成します。

    - **[メッセージ アクション** ] セクション: 次のアクションを構成します。

        - **ユーザー偽装としてメッセージが検出された場合**: この設定は、前のページで **[ユーザーの保護を有効にする]** を選択した場合にのみ使用できます。 ドロップダウン リストで次のいずれかのアクションを選択します。

            - **アクションを適用しない** (既定値)
            - **メッセージを他のメール アドレスにリダイレクトする**
            - **受信者の [迷惑メール] フォルダーにメッセージを移動する**
            - **メッセージを検疫する**: このアクションを選択すると、[ **検疫ポリシーの適用** ] ボックスが表示され、ユーザー偽装保護によって検疫されたメッセージに適用される検疫ポリシーを選択します。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 検疫ポリシーの詳細については、「検疫ポリシー [の構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

                検疫ポリシーを選択しない場合は、ユーザー偽装検出の既定の検疫ポリシーが使用されます (DefaultFullAccessPolicy)。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。
            - **メッセージを配信し、Bcc 行に他のアドレスを追加する**
            - **メッセージが配信される前にメッセージを削除する**
        - **偽装ドメインとしてメッセージが検出された場合**: この設定は、前のページで [ドメインを **保護できるようにする]** を選択した場合にのみ使用できます。 ドロップダウン リストで次のいずれかのアクションを選択します。

            - **アクションを適用しない** (既定値)
            - **メッセージを他のメール アドレスにリダイレクトする**
            - **受信者の [迷惑メール] フォルダーにメッセージを移動する**
            - **メッセージを検疫する**: このアクションを選択すると、[ **検疫ポリシーの適用** ] ボックスが表示され、ドメイン偽装保護によって検疫されたメッセージに適用される検疫ポリシーを選択します。

                検疫ポリシーを選択しない場合は、ドメイン偽装検出の既定の検疫ポリシーが使用されます (DefaultFullAccessPolicy)。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。
            - **メッセージを配信し、Bcc 行に他のアドレスを追加する**
            - **メッセージが配信される前にメッセージを削除する**
        - **メールボックス インテリジェンスが偽装ユーザーを検出した場合**: この設定は、前のページで **[偽装保護のインテリジェンスを有効にする] を** 選択した場合にのみ使用できます。 ドロップダウン リストで次のいずれかのアクションを選択します。

            - **アクションを適用しない** (既定値)
            - **メッセージを他のメール アドレスにリダイレクトする**
            - **受信者の [迷惑メール] フォルダーにメッセージを移動する**
            - **メッセージを検疫する**: このアクションを選択すると、[ **検疫ポリシーの適用** ] ボックスが表示され、メールボックス インテリジェンス保護によって検疫されたメッセージに適用される検疫ポリシーを選択します。

                検疫ポリシーを選択しない場合は、メールボックス インテリジェンス検出の既定の検疫ポリシーが使用されます (DefaultFullAccessPolicy)。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。
            - **メッセージを配信し、Bcc 行に他のアドレスを追加する**
            - **メッセージが配信される前にメッセージを削除する**
        - **メッセージがスプーフィングとして検出されたときに DMARC レコード ポリシーを優先します**: この設定は既定で選択され、送信者が明示的な [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) チェックに失敗し、DMARC ポリシーが `p=quarantine` または `p=reject` に設定されているメッセージに対する処理を、制御できるようにします。

            - **メッセージがスプーフィングとして検出され、DMARC ポリシーが p=quarantine に設定されている場合**: 次のいずれかのアクションを選択します:

                - **メッセージを検疫する**: 既定値です。
                - **メッセージを受信者の迷惑メール フォルダーに移動する**
            - **メッセージがスプーフィングとして検出され、DMARC ポリシーが p=reject に設定されている場合**: 次のいずれかのアクションを選択します。

                - **メッセージを検疫する**
                - **メッセージを拒否する**: 既定値です。

            詳細については、「[スプーフィング防止と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。
        - **スプーフィング インテリジェンスによってメッセージがスプーフィングとして検出された場合**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合のみ使用可能です。 ブロックされたなりすまし送信者からのメッセージに対して、ドロップダウン リストから次のいずれかのアクションを選択します。

            - **メッセージを受信者の迷惑メール フォルダーに移動する** (既定)
            - **メッセージを検疫する**: このアクションを選択すると、**[検疫ポリシーの適用]** ボックスが表示され、スプーフィング インテリジェンス保護によって検疫されたメッセージに適用される検疫ポリシーを選択します。

                検疫ポリシーを選択しない場合は、スプーフィング インテリジェンス検出の既定の検疫ポリシー (DefaultFullAccessPolicy) が使用されます。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。
    - **[安全性のヒントとインジケーター]** セクション: 次の設定を構成します。

        - **初めて連絡してきた相手に関する安全性に関するヒントを表示する**: 詳細については「[初めて連絡してきた相手に対する安全性に関するヒント](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#first-contact-safety-tip)」を参照してください。
        - **ユーザー偽装の安全性のヒントを表示**する: この設定は、前のページで **[ユーザーの保護を有効にする]** を選択した場合にのみ使用できます。
        - **[ドメイン偽装の安全性のヒントを表示**する]: この設定は、前のページで [ **ドメインを保護できるようにする]** を選択した場合にのみ使用できます。
        - **ユーザー偽装の異常な文字の安全ヒントを表示する** この設定は、前のページで **[ユーザーの保護を有効にする]** または **[ドメインの保護を有効にする]** を選択した場合にのみ使用できます。
        - **なりすましの可能性がある、認証されていない送信者に対して (?) を表示します**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合にのみ使用できます。 メッセージが Sender [Policy Framework (SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure) ) または [DomainKeys Identified Mail (DKIM)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)**チェックに** 合格せず、メッセージが [ドメインベースのメッセージ認証、レポート、準拠 (DMARC)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) または [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)に合格しない場合は、Outlook の [差出人] ボックスの送信者の写真に疑問符 (?) を追加します。 この設定は、既定で選択されています。
        - **"経由" タグを表示する**: この設定は、前のページで **[スプーフィング インテリジェンスを有効にする]** を選択した場合にのみ使用可能です。 DKIM 署名または `chris@contoso.com via fabrikam.com` アドレスのドメインと異なる場合、() で指定した名前のタグを From アドレスに追加します。 この設定は、既定で選択されています。

        設定を有効にするには、チェック ボックスをオンにします。 無効にするには、チェック ボックスをオフにします。

        これらのインジケーターの例については、「 [偽装の安全性](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-safety-tips) に関するヒント」と「 [認証されていない送信者インジケーター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#unauthenticated-sender-indicators)」を参照してください。

    **[アクション]** ページが完了したら、**[次へ]** を選択します。
7. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー]** ページが完了したら、**[次へ]** を選択します。
8. **[新しく作成されたフィッシング詐欺対策ポリシー]** ページで、リンクを選択してポリシーを表示したり、フィッシング詐欺対策ポリシーを表示したり、フィッシング詐欺対策ポリシーの詳細を確認したりできます。

    **[新しく作成されたフィッシング詐欺対策ポリシー]** ページで **[完了]** を選択します。

    **[フィッシング詐欺対策]** ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーの詳細を表示する

Microsoft Defender ポータルの **ポリシー** セクションで、&gt;&gt;&gt;**フィッシング対策** に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。

**[フィッシング詐欺対策]** ページでは、フィッシング詐欺対策ポリシーの一覧に、以下のプロパティが表示されます。

- **名前**
- **状態**: 値は次のとおりです。
    - 既定のフィッシング詐欺対策ポリシーの場合は、**[常にオン]**。
    - 他のスパム対策ポリシーの場合は、**[オン]** または **[オフ]**。
- **優先度**: 詳細については、「カスタマイズできるスパム対策ポリシーの優先順位を設定する」セクションを参照してください。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **フィルター]** を選択して **、時間範囲** (作成日) または **[状態]** でポリシーをフィルター処理します。

**[検索]** ボックスとそれに対応する値を使用して、特定のフィッシング詐欺対策ポリシーを検索します。

**[エクスポート]** を使用して、ポリシーの一覧を CSV ファイルにエクスポートします。

名前の横にあるチェック ボックス以外の行をどこでもクリックしてポリシーを選択し、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを閉じずに、他のフィッシング対策ポリシーの詳細を表示するには、ポップアップの上部にある **[前の項目]** と **[次の項目]** を使用します。

### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーに対する操作を実行する

Microsoft Defender ポータルでフィッシング詐欺対策ポリシーを変更、有効化、無効化、並べ替え、削除するには、次の手順に従います。

1. Microsoft Defender ポータルの **ポリシー** セクションで、&gt;&gt;&gt;**フィッシング対策** に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
2. **[フィッシング対策]** ページで、次のいずれかの方法でフィッシング対策ポリシーを選択します。

    - 名前の横にあるチェックボックスを選択して、一覧からポリシーを選択します。 表示される **[その他のアクション]** のドロップダウン リストでは、次の操作が使用可能です。

        - **選択したポリシーを有効にします**。
        - **選択したポリシーを無効にします**。
        - **選択したポリシーを削除します**。

        [Image: ポリシーが選択され、[その他のアクション] コントロールが展開された [フィッシング詐欺対策] ページ。]
    - 名前の横にあるチェック ボックス以外の行の任意の場所をクリックして、リストからポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

        - 各セクションで **[編集]** を選択してポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
        - **有効にする**、または**無効にする** (カスタム ポリシーのみ)
        - **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
        - **ポリシーを削除する** (カスタム ポリシーのみ)

        [Image: カスタムフィッシング詐欺対策ポリシーの詳細ポップアップ。]

変更、有効化/無効化、優先度、および削除アクションについては、次のセクションで説明します。 フィッシング対策ポリシーの変更、 カスタムフィッシング対策ポリシーの有効化または無効化、 カスタムフィッシング対策ポリシーの優先順位の設定、 カスタムフィッシング対策ポリシーの削除。

#### Microsoft Defender ポータルを使用してフィッシング詐欺対策ポリシーを変更する

名前の横にあるチェック ボックス以外の行をどこでもクリックして、既定のフィッシング詐欺対策ポリシー、またはカスタム ポリシーを選択すると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「Microsoft Defender ポータルを使用してフィッシング対策ポリシーを作成する」を参照してください。

既定のポリシーでは、ポリシー名を変更できず、受信者フィルターの設定もありません (ポリシーはすべての受信者に適用されます)。 ただし、ポリシー内のその他すべての設定は変更可能です。

既定のセキュリティ ポリシーに関連付けられている、**既定の標準セキュリティ ポリシー**および**既定の厳格セキュリティ ポリシー**、という名前のフィッシング詐欺対策ポリシーは、[既定のセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)に関連付けられているため、詳細ポップアップでポリシー設定を変更することはできません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

#### Microsoft Defender ポータルを使用して、カスタマイズできるフィッシング詐欺対策ポリシーを有効または無効にする

既定のフィッシング詐欺対策ポリシーは常に有効であり、無効にすることはできません。

既定の標準および厳格セキュリティ ポリシーに関連付けられているフィッシング詐欺対策ポリシーを、有効または無効にすることはできません。  の https://security.microsoft.com/presetSecurityPolicies ページで、既定の標準または厳格セキュリティ ポリシーを、有効または無効にします。

カスタマイズできる有効なフィッシング対策ポリシー (**状態**が **[オン]**) を選択した後、次のいずれかの方法で無効にします。

- **[フィッシング詐欺対策] ページ**: **[その他のアクション]**&gt;**[選択したポリシーを無効にする]** を選択します。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[無効にする]** を選択します。

カスタマイズできる無効なフィッシング対策ポリシー (**状態**が **[オン]**) を選択した後、次のいずれかの方法で有効にします。

- **[フィッシング詐欺対策] ページで**: **その他のアクション**&gt;**選択したポリシーを有効にする**を選択します。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[有効にする]** を選択します。

**[フィッシング対策]** ページで、ポリシーの**状態**の値が、**有効**または**無効**になりました。

#### Microsoft Defender ポータルを使用してカスタムのフィッシング詐欺対策ポリシーの優先度を設定する

フィッシング詐欺対策ポリシーは、**[フィッシング詐欺対策]** ページに表示される順序で処理されます:

- **Strict プリセット セキュリティ ポリシーに関連付けられている Strict Preset Security Policy** という名前のフィッシング対策ポリシーは、常に最初に適用されます (既定のセキュリティ ポリシーで Strict プリセット セキュリティ ポリシーが[ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- Standard**の事前設定されたセキュリティ ポリシーに関連付けられている Standard プリセット セキュリティ ポリシー**という名前のフィッシング対策ポリシーは、常に次に適用されます (Standardの事前設定されたセキュリティ ポリシーが有効になっている場合)。
- カスタマイズできるフィッシング詐欺対策ポリシーは、優先度順で次に適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいポリシーは既存のカスタムポリシーの中で最も低い優先度 (最初は 0、次は 1 など) よりも低い優先順位で作成されます。
    - 2 つのポリシーが同じ優先度を持つことはできません。
- 既定のフィッシング詐欺対策ポリシーの優先度の値は**最低**で、変更することはできません。

フィッシング詐欺対策保護は、最初のポリシー (その受信者の最も優先度の高いポリシー) が適用された後、受信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にあるチェック ボックス以外の行の任意の場所をクリックしてカスタマイズできるフィッシング詐欺対策ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先度を増減できます:

- **[フィッシング詐欺対策]** ページの**優先度**の値が **0** のカスタム ポリシーには、詳細ポップアップの上部に **[優先度を下げる]** アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

**[フィッシング詐欺対策]** ページに戻ると、一覧のポリシーの順序が更新された**優先度**の値と一致しています。

#### Microsoft Defender ポータルを使用して、カスタムのフィッシング詐欺対策ポリシーを削除する

既定のフィッシング詐欺対策ポリシー、または**既定のセキュリティ ポリシー**に関連付けられている、**既定の標準セキュリティ ポリシー**、 および[既定の厳格セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)は、削除できません。

カスタマイズできるフィッシング詐欺対策ポリシーを選択したら、次のいずれかの方法を使用して削除します:

- **[フィッシング詐欺対策] ページで**: **[その他のアクション]**&gt;**[選択したポリシーの削除]** を選択します。
- **ポリシーの詳細ポップアップで**: ポップアップの上部にある **[削除ポリシー]** を選択します。

警告ダイアログが開いたら、**[はい]** を選択します。

**[フィッシング詐欺対策]** ページで、削除されたポリシーが表示されなくなりました。

### Exchange Online PowerShell を使用してフィッシング対策ポリシーを構成する

Exchange Online PowerShell では、フィッシング対策ポリシーは、フィッシング対策ポリシーとフィッシング対策ルールという 2 つの個別のオブジェクトとして管理されます。 フィッシング対策ポリシーの基本的な要素は次のとおりです。

- **フィッシング詐欺対策ポリシー**: 有効または無効にするフィッシング詐欺対策、それらの保護に適用するアクション、およびその他のオプションを指定します。
- **フィッシング詐欺対策ルール**: 関連付けられているフィッシング詐欺対策ポリシーの優先度フィルターと受信者フィルター (ポリシーが適用されるユーザー) を指定します。

これら 2 つの要素の違いは、Microsoft Defender ポータルでフィッシング詐欺対策ポリシーを管理するに当たって明白ではありません:

- Defender ポータルでポリシーを作成する場合、実際には、両方に同じ名前を使用して、フィッシング詐欺対策ルールと関連するフィッシング詐欺対策ポリシーを同時に作成しています。
- Defender ポータルでポリシーを変更すると、名前、優先度、有効または無効、受信者フィルターに関連する設定によってフィッシング詐欺対策ルールが変更されます。 その他のすべての設定により、関連するフィッシング詐欺対策ポリシーが変更されます。
- Defender ポータルでポリシーを削除すると、フィッシング詐欺対策ルールと関連するフィッシング詐欺対策ポリシーが同時に削除されます。

Exchange Online PowerShell では、フィッシング詐欺対策ポリシーとフィッシング詐欺対策ルールの違いは明白です。 **\*-AntiPhishPolicy** コマンドレットを使用してフィッシング詐欺対策ポリシーを管理し、**\*-AntiPhishRule** コマンドレットを使用してフィッシング詐欺対策ルールを管理します。

- PowerShell では、まずフィッシング詐欺対策ポリシーを作成し、次にフィッシング詐欺対策ルールを作成します。このルールは、ルールが適用される関連ポリシーを識別します。
- PowerShell では、フィッシング詐欺対策ポリシーとフィッシング詐欺対策ルールの設定を個別に変更します。
- PowerShell からフィッシング詐欺対策ポリシーを削除しても、対応するフィッシング詐欺対策ルールは自動的に削除されません。その逆も同様です。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを作成する

PowerShell では、2 段階の手順でフィッシング詐欺対策ポリシーを作成します:

1. フィッシング詐欺対策ポリシーを作成します。
2. ルールが適用されるフィッシング詐欺対策ポリシーを指定するフィッシング詐欺対策ルールを作成します。

**注**:

- 新しいフィッシング詐欺対策ルールを作成し、関連付けられていない既存のフィッシング詐欺対策ポリシーを割り当てることができます。 フィッシング詐欺対策ルールを複数のフィッシング詐欺対策ポリシーに関連付けることはできません。
- ポリシーを作成するまで、Microsoft Defender ポータルで使用できない次の設定を、PowerShell で新しいフィッシング詐欺対策ポリシーに構成できます:
    - 新しいポリシーを「無効」として作成します（*Enabled*`$false` は **New-AntiPhishRule** コマンドレット上）。
    - 作成時に、*New-AntiPhishRule* コマンドレットでポリシーの優先度 (&lt;**&gt;番号**) を設定します。
- PowerShell で作成した新しいフィッシング詐欺対策ポリシーは、フィッシング詐欺対策ルールにポリシーを割り当てるまで Microsoft Defender ポータルに表示されません。

##### 手順 1: PowerShell を使用してフィッシング詐欺対策ポリシーを作成する

フィッシング詐欺対策ポリシーを作成するには、次の構文を使用します:

```powershell
New-AntiPhishPolicy -Name "<PolicyName>" [-AdminDisplayName "<Comments>"] <Additional Settings>
```

この例では、次の設定を使用して Research Quarantine という名前のフィッシング詐欺対策ポリシーを作成します:

- ポリシーが有効になっています ( *Enabled* パラメーターは使用せず、既定値は `$true`)。
- 説明は、リサーチ部門のポリシーです。
- すべての承認済みドメインに対する組織ドメイン保護と、fabrikam.com に対する対象ドメイン保護を有効にします。
- ドメイン偽装検出のアクションとして検疫を指定し、検疫されたメッセージの既定の検疫ポリシーを使用します ( *TargetedDomainQuarantineTag* パラメーターは使用しません)。
- 偽装から保護するユーザーとして藤戸 舞 (mfujito@fabrikam.com) を指定します。
- ユーザー偽装検出のアクションとして検疫を指定し、検疫されたメッセージの既定の検疫ポリシーを使用します ( *TargetedUserQuarantineTag* パラメーターは使用しません)。
- メールボックス インテリジェンス (*EnableMailboxIntelligence) を*有効にし、メールボックス インテリジェンス保護でメッセージに対してアクションを実行できるようにします (*EnableMailboxIntelligenceProtection*)、検出されたメッセージのアクションとして検疫を指定し、検疫されたメッセージの既定の検疫ポリシーを使用します ( *MailboxIntelligenceQuarantineTag* パラメーターは使用しません)。
- スプーフィング検出の既定のアクションを [検疫] に変更し、検疫されたメッセージに既定の検疫ポリシーを使用します ( *SpoofQuarantineTag* パラメーターは使用していません)。
- 送信者 DMARC ポリシーでの `p=quarantine` と `p=reject` の適用は既定で有効になっています (*HonorDmarcPolic* パラメーターは使用せず、既定値は `$true`です)。
    - 送信者の DMARC ポリシーが `p=quarantine` の場合、DMARC に不合格だったメッセージは検疫されます (*DmarcQuarantineAction* パラメーターは使用せず、既定値は Quarantine です)。
    - 送信者の DMARC ポリシーが `p=reject` されている DMARC に失敗したメッセージは拒否されます ( *DmarcRejectAction* パラメーターは使用せず、既定値は Reject です)。
- すべての安全に関するヒントを有効にします。

```powershell
New-AntiPhishPolicy -Name "Monitor Policy" -AdminDisplayName "Research department policy" -EnableOrganizationDomainsProtection $true -EnableTargetedDomainsProtection $true -TargetedDomainsToProtect fabrikam.com -TargetedDomainProtectionAction Quarantine -EnableTargetedUserProtection $true -TargetedUsersToProtect "Mai Fujito;mfujito@fabrikam.com" -TargetedUserProtectionAction Quarantine -EnableMailboxIntelligence $true -EnableMailboxIntelligenceProtection $true -MailboxIntelligenceProtectionAction -AuthenticationFailAction Quarantine -EnableSimilarUsersSafetyTips $true -EnableSimilarDomainsSafetyTips $true -EnableUnusualCharactersSafetyTips $true
```

構文およびパラメーターの詳細については、「[New-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/New-AntiPhishPolicy)」を参照してください。

ヒント

フィッシング対策ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用してフィッシング対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-phishing-policies)」を参照してください。

##### 手順 2: PowerShell を使用して送信フィッシング フィルター ルールを構成する

フィッシング詐欺対策ルールを作成するには、次の構文を使用します:

```powershell
New-AntiPhishRule -Name "<RuleName>" -AntiPhishPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"]
```

この例では、次の条件を持つ Research Department という名前のフィッシング詐欺対策ルールを作成します:

- ルールは、Research Quarantine という名前のフィッシング詐欺対策ポリシーに関連付けられています。
- ルールは Research Department という名前のグループのメンバーに適用されます。
- *優先度*パラメーターを使用していないため、既定の優先順位が使用されます。

```powershell
New-AntiPhishRule -Name "Research Department" -AntiPhishPolicy "Research Quarantine" -SentToMemberOf "Research Department"
```

構文とパラメーターの詳細については、「[New-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/New-AntiPhishRule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを表示する

既存のフィッシング詐欺対策ポリシーを表示するには、次の構文を使用します:

```powershell
Get-AntiPhishPolicy [-Identity "<PolicyIdentity>"] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

この例では、指定したプロパティと共に、すべてのフィッシング詐欺対策ポリシーの概要リストを返します。

```powershell
Get-AntiPhishPolicy | Format-Table Name,IsDefault
```

この例では、Executives というフィッシング フィルター ポリシーのすべてのプロパティの値を戻します。

```powershell
Get-AntiPhishPolicy -Identity "Executives"
```

構文とパラメーターの詳細については、「[Get-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Get-AntiPhishPolicy)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを表示する

既存のフィッシング 詐欺対策ルールを表示するには、次の構文を使用します:

```powershell
Get-AntiPhishRule [-Identity "<RuleIdentity>"] [-State <Enabled | Disabled] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

この例では、指定したプロパティと共に、すべてのフィッシング詐欺対策ルールの概要リストを返します。

```powershell
Get-AntiPhishRule | Format-Table Name,Priority,State
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```powershell
Get-AntiPhishRule -State Disabled | Format-Table Name,Priority
```

```powershell
Get-AntiPhishRule -State Enabled | Format-Table Name,Priority
```

この例では、Contoso Executives というフィッシング詐欺対策ルールのすべてのプロパティの値を返します。

```powershell
Get-AntiPhishRule -Identity "Contoso Executives"
```

構文とパラメーターの詳細については、「[Get-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Get-AntiPhishrule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを調査および変更する

次の項目以外は、「 手順 1: PowerShell を使用してフィッシング対策ポリシーを作成する」の説明に従って、PowerShell でフィッシング対策ポリシーを変更する場合と同じ設定を使用できます。

- 指定したポリシーを既定のポリシーに変える *MakeDefault* スイッチ (すべてのユーザーに適用され、常に **最も低い** 優先度で削除できません) は、PowerShell でフィッシング対策ポリシーを変更した場合にのみ使用できます。
- フィッシング詐欺対策ポリシーの名前を変更することはできません (**Set-AntiPhishPolicy** コマンドレットには *Name* パラメーターがありません)｡ Microsoft Defender ポータルでフィッシング詐欺対策ポリシーの名前を変更してもフィッシング詐欺対策の*ルール*の名前を変更しているに過ぎません。

PowerShell で既存のフィッシング対策ポリシーを変更するには、次の構文を使用します。

```powershell
Set-AntiPhishPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Set-AntiPhishPolicy)」を参照してください。

ヒント

フィッシング対策ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用してフィッシング対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-phishing-policies)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを変更する

PowerShell でフィッシング対策ルールを変更するときに使用できない唯一の設定は、無効なルールを作成できる *Enabled* パラメーターです。 既存のフィッシング詐欺対策ルールを有効または無効にするには、次のセクションを参照してください。

それ以外の場合、PowerShell でフィッシング対策ルールを変更しても、追加の設定は使用できません。 「手順 2: PowerShell を使用してフィッシング対策ルールを作成する」の説明に従って、ルールを作成する場合と同じ設定を使用できます。

PowerShell で既存のフィッシング対策ルールを変更するには、次の構文を使用します。

```powershell
Set-AntiPhishRule -Identity "<RuleName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-antiphishrule)」を参照してください。

#### PowerShell を使ってフィッシング フィルター ルールを有効または無効にする

PowerShell でフィッシング詐欺対策ルールを有効または無効にすると、フィッシング詐欺対策ポリシー (フィッシング詐欺対策ルールと割り当てられたフィッシング詐欺対策ポリシー) 全体が有効または無効になります。 既定のフィッシング詐欺対策ポリシーを有効または無効にできません (すべての受信者に常に適用されます)。

PowerShell でフィッシング対策ルールを有効または無効にするには、次の構文を使用します。

```powershell
<Enable-AntiPhishRule | Disable-AntiPhishRule> -Identity "<RuleName>"
```

この例では、Marketing Department というフィッシング フィルター ルールを無効化します。

```powershell
Disable-AntiPhishRule -Identity "Marketing Department"
```

この例では、同じルールを有効にします。

```powershell
Enable-AntiPhishRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Enable-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-antiphishrule)」および「[Disable-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-antiphishrule)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell でフィッシング詐欺対策ルールの優先度を設定するには、次の構文を使用します:

```powershell
Set-AntiPhishRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```powershell
Set-AntiPhishRule -Identity "Marketing Department" -Priority 2
```

**注**:

- 新しく作成したルールの優先度を設定するには、代わりに *New-PhishRule* コマンドレットの**優先度**パラメーターを使用します。
- 既定のフィッシング詐欺対策フィルター ポリシーには、対応するフィッシング詐欺対策フィルター ルールがなく、常に、**最も低い**優先度が設定されており、変更はできません。

#### PowerShell を使用してフィッシング詐欺対策ポリシーを削除する

PowerShell を使用してフィッシング詐欺対策ポリシーを削除する場合、対応するフィッシング詐欺対策ルールは削除されません。

PowerShell でフィッシング フィルター ポリシーを削除するには、次の構文を使用します:

```powershell
Remove-AntiPhishPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department というフィッシング フィルター ポリシーを削除します。

```powershell
Remove-AntiPhishPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Remove-AntiPhishPolicy)」を参照してください。

#### PowerShell を使用してフィッシング詐欺対策ルールを削除する

PowerShell を使用してフィッシング詐欺対策ルールを削除する場合、対応するフィッシング詐欺対策ポリシーは削除されません。

PowerShell でフィッシング詐欺対策ルールを削除するには、この構文を使用します:

```powershell
Remove-AntiPhishRule -Identity "<PolicyName>"
```

この例では、Marketing Department というフィッシング詐欺対策ルールを削除します。

```powershell
Remove-AntiPhishRule -Identity "Marketing Department"
```

構文およびパラメーターの詳細については、「[Remove-AntiPhishRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/Remove-AntiPhishRule)」を参照してください。

### これらの手順が正常に機能したことをどうやって確認できますか？

Defender for Office 365でフィッシング対策ポリシーが正常に構成されたことを確認するには、次のいずれかの手順を実行します。

- にある Microsoft Defender ポータルの https://security.microsoft.com/antiphishing ページで、ポリシーの一覧、各ポリシーの **状態** の値、および **優先度** の値を確認します。 詳細を表示するには、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧からポリシーを選択して詳細ポップアップを開きます。
- Exchange Online PowerShell で、&lt;Name&gt;をポリシーまたはルールの名前に置き換え、次のコマンドを実行して設定を確認します。

    ```powershell
    Get-AntiPhishPolicy -Identity "<Name>"
    ```

    特定のフィッシング対策ルールの構成を確認するには、次のコマンドを実行します。

    ```powershell
    Get-AntiPhishRule -Identity "<Name>"
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-protection-about"} -->
## フィッシング対策保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-about
- Service: defender-office-365
- Article date: 2025-07-01
- Summary: 管理者は、Microsoft 365 の既定の保護とOffice 365のMicrosoft Defenderでのフィッシング対策保護機能について学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

*フィッシング* は、正当または信頼された送信者から送られたように見えるメッセージで、機密情報を盗もうとする電子メール攻撃です。 フィッシングには特定のカテゴリがあります。 例:

- **スピア フィッシング** は、対象の受信者に合わせて特別に調整された、焦点を絞ったカスタマイズされたコンテンツを使用します (通常は、攻撃者による受信者に対する偵察後)。
- **ホエーリング**では、組織内の役員などの高価値の対象者に向けて行うことで、最大の効果を発揮します。
- **ビジネス メール侵害 (BEC)** では、偽造された信頼できる送信者 (財務責任者、顧客、信頼されたパートナーなど) を使用して、受信者をだまして支払いの承認、資金の譲渡、顧客データの公開を行います。 [このビデオ](https://www.youtube.com/watch?v=8Kn31h9HwIQ&amp;list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf&amp;index=2)を見て詳細をご確認ください。
- データを暗号化し、暗号化を解除するための支払いを要求する**ランサムウェア**は、ほとんどの場合、フィッシング メッセージから始まります。 フィッシング対策では、暗号化されたファイルの暗号化を解除することはできませんが、ランサムウェアの攻撃活動に関連する初期のフィッシング メッセージを検出することができます。 ランサムウェア攻撃からの回復の詳細については、「 [ランサムウェア インシデント対応プレイブック](https://learn.microsoft.com/ja-jp/security/ransomware/)」を参照してください。

攻撃の複雑さが増す中、トレーニングを受けたユーザーが高度なフィッシング メッセージを識別することも困難です。 幸いなことに、[すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)と、[Office 365のMicrosoft Defenderの追加機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)が役立ちます。

### すべてのクラウド メールボックスに対するフィッシング対策保護

クラウド メールボックスを持つすべての組織には、フィッシングの脅威からorganizationを保護するのに役立つ次の機能が含まれています。

- **スプーフィング インテリジェンス**: スプーフィング インテリジェンスの分析情報を使用して、外部ドメインと内部ドメインからのメッセージで検出されたなりすまし送信者を確認し、検出された送信者を手動で許可またはブロックします。 詳細については、「 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)」を参照してください。
- **すべてのクラウド メールボックスに対するフィッシング対策ポリシー**: スプーフィング インテリジェンスをオンまたはオフにし、Outlook で認証されていない送信者インジケーターをオンまたはオフにし、ブロックされたなりすまし送信者のアクションを指定します。 詳細については、「 [すべてのクラウド メールボックスのフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)」を参照してください。

    **メッセージがスプーフィングとして検出されたときに送信者の DMARC ポリシーを適用**する: 送信者が明示的な DMARC チェックに失敗し、 [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) ポリシーが `p=quarantine` または `p=reject` に設定されているメッセージの動作を制御します。 詳細については、「[なりすまし防止と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。
- **テナント許可/ブロック リストでなりすまし送信者を許可またはブロック**する: スプーフィング インテリジェンス分析情報で判定をオーバーライドすると、スプーフィングされた送信者は、の [**テナント許可/ブロック リスト**] ページの [https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem] タブにのみ表示される手動の許可またはブロックエントリになります。 また、スプーフィング インテリジェンスで検出される前に、手動でなりすまし送信者の許可またはブロック エントリを作成することもできます。 詳細については、「[テナント許可/ブロック リストのなりすまし送信者](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#spoofed-senders-in-the-tenant-allowblock-list)」を参照してください。
- **暗黙的な電子メール認証**: Microsoft 365 では、受信メール ([SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、 [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、 [DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) 、送信者の評判、送信者の履歴、受信者の履歴、行動分析など)の標準的な電子メール認証チェックが強化され、偽造された送信者の識別に役立ちます。 詳細については、「[認証のEmail](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。

### Microsoft Defender for Office 365 の追加のフィッシング対策保護

Microsoft Defender for Office 365 には、次のより高度なフィッシング対策機能が含まれています。

- **Office 365のMicrosoft Defenderでのフィッシング対策ポリシー**:
    - 特定のメッセージ送信者と送信者ドメイン、メールボックス インテリジェンス設定、および調整可能なフィッシングメールのしきい値に対して偽装保護設定を構成します。 詳細情報については、「[Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。
    - 検出された偽装試行の詳細については、偽装分析情報を参照してください。 詳細については、「[Defender for Office 365 の偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)」を参照してください。
    - すべてのクラウド メールボックスのフィッシング対策ポリシーと Defender for Office 365のフィッシング対策ポリシーの違いの詳細については、「[フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about)」を参照してください。
- **キャンペーン ビュー**: 機械学習やその他のヒューリスティックは、サービス全体とorganizationに対する調整されたフィッシング攻撃に関与するメッセージを特定して分析します。 詳細については、「[Office 365 ATP のキャンペーン ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)」を参照してください。
- **攻撃シミュレーション トレーニング**: 管理者は偽のフィッシング メッセージを作成し、教育ツールとして内部ユーザーに送信できます。 詳細については、「攻撃シミュレーション トレーニングの[使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)」を参照してください。

### その他のフィッシング対策リソース

- エンド ユーザーの場合: [フィッシングスキームやその他の形式のオンライン詐欺から身を守ります](https://support.microsoft.com/office/be0de46a-29cd-4c59-aaaf-136cf177d593)。
- [Microsoft 365 が From アドレスを検証してフィッシングを防ぐ方法](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-from-email-address-validation)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-protection-spoofing-about"} -->
## スプーフィング対策保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about
- Service: defender-office-365
- Article date: 2026-05-29
- Summary: クラウド メールボックスを持つ Microsoft 365 組織のなりすまし対策保護機能は、なりすましされた送信者とドメインからのフィッシング攻撃を軽減するのに役立ちます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織には、なりすまし (偽造) された送信者から保護するための機能が含まれています。 スプーフィングは、攻撃者が使用する一般的な手法です。 **スプーフィングされたメッセージは、実際の送信元とは異なるユーザーまたは場所から発信されたように見えます**。 この手法は、ユーザーの資格情報を取得するように設計されたフィッシング キャンペーンでよく使用されます。

Microsoft 365 のなりすまし対策テクノロジでは、電子メール クライアントに From ヘッダー値がメッセージ送信者として表示されるため、特に From ヘッダー フィールド ( `5322.From` アドレス、From アドレス、または P2 送信者とも呼ばれます) の偽造が調べられます。 Microsoft 365 の信頼度が高い場合、From ヘッダーは偽造され、メッセージはなりすましとして識別されます。

次のスプーフィング対策テクノロジは、 [すべてのクラウド メールボックスの組み込みのセキュリティ機能で](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)使用できます。

- **メール認証**: スプーフィング対策の不可欠な部分は、DNS のSPF、DKIM、DMARC レコードによるメール認証 (メール検証とも呼ばれます) を使用することです。 ドメインのこれらのレコードを構成して、送信先のメール システムがドメインの送信者からのものであると主張するメッセージの有効性をチェックできるようにすることができます。 受信メッセージの場合、Microsoft 365 では送信者ドメインの電子メール認証が必要です。 詳細については、「[認証のEmail](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)」を参照してください。

    Microsoft 365 では、標準の電子メール認証方法と送信者評価手法の組み合わせに基づいてメッセージを分析およびブロックします。

    [Image: Microsoft 365 のなりすまし対策チェックを示す図。]
- **スプーフィング インテリジェンスの分析情報**: 過去 7 日間に内部ドメインと外部ドメインの送信者から検出されたなりすましメッセージを確認します。 詳細については、「 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)」を参照してください。
- **テナント許可/ブロック リストでなりすまし送信者を許可またはブロック**する: スプーフィング インテリジェンス分析情報で判定をオーバーライドすると、スプーフィングされた送信者は、の [**テナント許可/ブロック リスト**] ページの [https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem] タブにのみ表示される手動の許可またはブロックエントリになります。 スプーフィング インテリジェンスによって検出される前に、スプーフィング送信者の許可またはブロック エントリを手動で作成することもできます。 詳細については、「[テナント許可/ブロック リストのなりすまし送信者](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#spoofed-senders-in-the-tenant-allowblock-list)」を参照してください。
- **フィッシング対策ポリシー**: すべてのクラウド メールボックスとOffice 365のMicrosoft Defenderの組み込みのセキュリティ機能では、フィッシング対策ポリシーには次のなりすまし対策設定が含まれています。

    - スプーフィング インテリジェンスのオン/オフを切り替える。
    - Outlook で認証されていない送信者インジケーターをオンまたはオフにします。
    - なりすまし送信者をブロックするアクションを指定する。

    詳細については、「[フィッシング詐欺対策ポリシーでのなりすまし設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)」を参照してください。

    Defender for Office 365のフィッシング対策ポリシーには、偽装保護など、より多くの保護*が*含まれています。 詳細については、「[Microsoft Defender for Office 365 のフィッシング対策ポリシーにおける排他的な設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#exclusive-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。
- **スプーフィング検出レポート**: 詳細については、「[スプーフィング検出レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#spoof-detections-report)」を参照してください。

    Defender for Office 365を持つ Microsoft 365 組織 (アドオン サブスクリプションに含まれているか、またはアドオン サブスクリプションに含まれる) には、フィッシングの試行に関する情報を表示するためのリアルタイム検出 (プラン 1) または脅威エクスプローラー (プラン 2) があります。 詳細については、「[Microsoft 365 脅威の調査と対応](https://learn.microsoft.com/ja-jp/defender-office-365/office-365-ti)」をご覧ください。

ヒント

[複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)エラーによってメッセージがブロックされるわけではないことを理解しておくことが重要です。 Microsoft 365 は、メッセージの全体的な疑わしい性質と複合認証結果を考慮した包括的な評価戦略を使用します。 この方法は、電子メール認証プロトコルに厳密に準拠していない可能性があるドメインからの正当な電子メールを誤ってブロックするリスクを軽減するように設計されています。 このバランスの取れたアプローチは、純粋に悪意のあるメールを、標準の電子メール認証のプラクティスに準拠できないメッセージ送信者と区別するのに役立ちます。

### フィッシング攻撃でスプーフィングが使用される方法

メッセージ内のスプーフィングされた送信者は、ユーザーに次のような悪影響を及ぼします。

- **詐欺**: なりすまし送信者からのメッセージは、受信者をだまして資格情報を破棄したり、マルウェアをダウンロードしたり、機密性の高いコンテンツ (ビジネス メールの侵害または BEC と呼ばれる) を含むメッセージに返信したりする可能性があります。

    以下のメッセージは、なりすましの差出人 `msoutlook94@service.outlook.com` を使ったフィッシングの例です。

    [Image: service.outlook.com を偽装しているフィッシング メッセージ。]

    このメッセージは service.outlook.com から送信されていまでしたが、攻撃者は **From** ヘッダー フィールドをスプーフィングして、そこから送信されたように見せかけていました。 送信者は、受信者をだまして **パスワードの変更** リンクを選択し、資格情報を提供しようとしました。

    次のメッセージは、スプーフィングされたメールドメイン contoso.com を使用する BEC の例です。

    [Image: フィッシング メッセージ - ビジネス メール詐欺。]

    メッセージは正当なものに見えますが、送信者はスプーフィングされています。
- **混乱**: フィッシングについて知っているユーザーでも、実際のメッセージとなりすまし送信者からのメッセージの違いが見えにくい可能性があります。

    次のメッセージは、Microsoft Security アカウントからの実際のパスワード リセット メッセージの例です。

    [Image: Microsoft の正当なパスワード リセット。]

    メッセージは本当に Microsoft から来ましたが、ユーザーは疑わしいという条件付きです。 実際のパスワード リセット メッセージと偽のメッセージの違いを見分けるのは難しいため、ユーザーはメッセージを無視したり、スパムとして報告したり、メッセージをフィッシングとして Microsoft に不必要に報告したりする可能性があります。

### スプーフィングのさまざまな種類

Microsoft では、メッセージ内の 2 種類のスプーフィングされた送信者を区別します。

- **組織内スプーフィング**: *自己完結型*スプーフィングとも呼ばれます。 以下に例を示します。

    - 送信者と受信者は同じドメインにあります。

        ```text
        From: chris@contoso.com
        To: michelle@contoso.com
        ```
    - 送信者と受信者は同じドメインのサブドメインにあります。

        ```text
        From: laura@marketing.fabrikam.com
        To: julia@engineering.fabrikam.com
        ```
    - 送信者と受信者は同じ組織に属する異なるドメインに属しています (つまり、両方のドメインが同じ組織内の[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)として構成されています)。

        ```text
        From: cindy@tailspintoys.com
        To: steve@wingtiptoys.com
        ```

    組織内のスプーフィングのために[複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)に失敗したメッセージには、次のヘッダー値が含まれます。

    `Authentication-Results: ... compauth=fail reason=6xx`

    `X-Forefront-Antispam-Report: ...CAT:SPOOF;...SFTY:9.11`

    - `reason=6xx` は組織内スプーフィングを示します。
    - `SFTY`はメッセージの安全レベルです。
        - `9` はフィッシングを示します。
        - `.11` は組織内スプーフィングを示します。
- **クロスドメイン スプーフィング**: 送信者ドメインと受信者ドメインは異なり、互いに関係がありません (外部ドメインとも呼ばれます)。 以下に例を示します。

    ```text
    From: chris@contoso.com
    To: michelle@tailspintoys.com
    ```

    クロスドメイン スプーフィングが原因で [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication) に失敗したメッセージには、次のヘッダー値が含まれています。

    `Authentication-Results: ... compauth=fail reason=000/001`

    `X-Forefront-Antispam-Report: ...CAT:SPOOF;...SFTY:9.22`

    - `reason=000` は、メッセージが明示的なメール認証に失敗したことを示します。 `reason=001` は、メッセージが暗黙的なメール認証に失敗したことを示します。
    - `SFTY` はメッセージの安全レベルです。

        - `9` はフィッシングを示します。
        - `.22` は、クロスドメイン スプーフィングを示します。

    **認証結果**と`compauth`値の詳細については、「[認証結果メッセージ ヘッダー フィールド](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo#authentication-results-message-header-fields)」を参照してください。

### スプーフィング インテリジェンスの判定のしくみ

Microsoft 365 では、多層評価プロセスを使用して、メッセージがスプーフィングされているかどうかを判断します。 これらのシステムの対話方法を理解すると、認証エラーが発生した一部のメッセージが配信され、他のメッセージがブロックされる理由が説明されます。

評価レイヤーは次のとおりです。

1. **複合認証**: SPF、DKIM、DMARC を確認し、結果を 1 つの判定に結合します。 詳細については、「 [複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication)」を参照してください。
2. **スプーフィング インテリジェンス**: メール フロー パターンと送信者インフラストラクチャの履歴に基づいて送信者の正当性を評価します。 詳細については、「 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)」を参照してください。
3. **フィッシング対策ポリシー**: インテリジェンス フラグを疑わしいものとしてスプーフィングするメッセージの最終的なアクションを決定します。 詳細については、「[フィッシング詐欺対策ポリシーでのなりすまし設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)」を参照してください。

決定フローは次のとおりです。

- 複合認証は、メッセージ &gt; 正常に配信されます。
- 複合認証が失敗 &gt; スプーフィング インテリジェンスによって送信者が評価されます。
    - スプーフィング インテリジェンスは、メッセージが配信される正当な &gt; 送信者を識別します。
    - スプーフィング インテリジェンスは、フィッシング対策ポリシー アクションが適用&gt;疑わしいとして送信者にフラグを設定します ([迷惑メール] Email フォルダーに移動するか、メッセージを検疫します)。

ヒント

複合認証エラーによってメッセージが自動的にブロックされることはありません。

#### なりすましとしてマークされたパートナー メッセージ

ビジネス パートナーは、多くの場合、Microsoft 以外のサービスを介してメッセージを送信します。これにより、なりすまし検出をトリガーする認証のずれが発生します。

たとえば、パートナーはマーケティング サービスを使用してメッセージを送信します。

- **ヘッダーから**: `sender@fabrikam.com`
- **MAIL FROM (エンベロープ送信者)**: `bounces@adatum.com`
- **DKIM 署名ドメイン**: `adatum.com`

認証結果は次のとおりです。

- SPF は、adatum.com (エンベロープ送信者ドメイン) に渡されます。
- DKIM は、adatum.com (署名ドメイン) に渡されます。
- SPF も DKIM も From ヘッダー ドメイン (fabrikam.com) と一致しないため、DMARC は失敗します。
- **判定**: メッセージ `compauth=fail` →なりすましとしてフラグが設定されます。

この不一致の一般的な原因:

- Emailマーケティング サービス (Marketo、HubSpot、Mailchimp など)。
- クラウド メール ゲートウェイ (Proofpoint や Mimecast など)。
- Emailリレー サービスまたは共有ホスティング プラットフォーム。

Outlook にスプーフィング警告バナー、送信者名の横に "?" 記号、または迷惑メール Email フォルダーに配信されたメッセージが表示される場合があります。

**短期的な解決策**: テナント許可/ブロック リストで、スプーフィングされた送信者ペアの許可エントリを作成します。 From ヘッダー ドメインと実際の送信インフラストラクチャをペアリングします。 詳細については、「 [なりすまし送信者の許可エントリを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-allow-entries-for-spoofed-senders)」を参照してください。

**長期的な解決策**: パートナーにメール認証の修正を依頼します。

- 独自のドメインで DKIM 署名を構成します。
- Microsoft 以外のサービスを SPF レコードに追加します。
- 適切な SPF と DKIM のアラインメントを使用して、サービス メッセージ ( `marketing.fabrikam.com` など) にサブドメインを使用します。

### スプーフィング対策保護の問題

メーリング リスト (ディスカッション リストとも呼ばれます) は、メッセージの転送方法と変更方法が原因で、なりすまし対策保護に問題があることがわかっている。

たとえば、Gabriela Laureano (`glaureano@contoso.com`) はバード ウォッチングに興味があるため、メーリング リスト `birdwatchers@fabrikam.com`に参加し、次のメッセージをリストに送信します。

```text
From: "Gabriela Laureano" <glaureano@contoso.com>
To: Birdwatcher's Discussion List <birdwatchers@fabrikam.com>
Subject: Great viewing of blue jays at the top of Mt. Rainier this week

Anyone want to check out the viewing this week from Mt. Rainier?
```

メーリングリスト サーバーはメッセージを受信し、その内容を変更して、リストのメンバーにリプレイします。 再生されたメッセージの From アドレス (`glaureano@contoso.com`) は同じですが、件名行にタグが追加され、フッターがメッセージの下部に追加されます。 この種類の変更はメーリング リストで一般的であり、なりすましの誤検知が発生する可能性があります。

```text
From: "Gabriela Laureano" <glaureano@contoso.com>
To: Birdwatcher's Discussion List <birdwatchers@fabrikam.com>
Subject: [BIRDWATCHERS] Great viewing of blue jays at the top of Mt. Rainier this week

Anyone want to check out the viewing this week from Mt. Rainier?

This message was sent to the Birdwatchers Discussion List. You can unsubscribe at any time.
```

メーリング リストメッセージがスプーフィング対策チェックに合格するのを支援するには、状況に基づいて次の手順を実行します。

- **organizationはメーリング リストを所有しています**。

    - DMARC.org で次のよくある質問を確認してください: [I operate a mailing list and I want to interoperate with DMARC, what should I do?](https://dmarc.org/wiki/FAQ#I_operate_a_mailing_list_and_I_want_to_interoperate_with_DMARC.2C_what_should_I_do.3F)。
    - 次のブログ記事の手順を参照してください: [DMARC との相互運用で失敗を回避するためのメーリング リスト運営者向けのヒント](https://learn.microsoft.com/ja-jp/archive/blogs/tzink/a-tip-for-mailing-list-operators-to-interoperate-with-dmarc-to-avoid-failures)。
    - ARC をサポートするようにメーリング リスト サーバーを更新することを検討してください。 詳細については、http://arc-spec.orgを参照してください。
- **organizationはメーリング リストを所有していません**。

    - メーリング リストのメンテナに、メーリング リストがメールを中継するドメインの電子メール認証を構成するように依頼します。 所有者は、十分なメンバーが電子メール認証を設定するように求められた場合に行動する可能性が高くなります。 Microsoft は必要なレコードを公開するためにドメインの所有者と協力しますが、個々のユーザーの要求が大きな支援になります。
    - [メッセージを受信トレイ](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59)に移動する受信トレイ ルールを電子メール クライアントに作成します。
    - テナント許可/ブロック リストを使用して、メーリング リストを正当なものとして扱う許可エントリを作成します。 詳細については、「 [なりすまし送信者の許可エントリを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-allow-entries-for-spoofed-senders)」を参照してください。

他のすべてが失敗した場合は、Microsoft に対してメッセージを誤検知として報告できます。 詳細については、「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### スプーフィング対策保護に関する考慮事項

Microsoft 365 に定期的にメールを送信する組織の管理者は、メールが適切に認証されていることを確認する必要があります。 それ以外の場合は、スパムまたはフィッシング詐欺としてマークされる可能性があります。 詳細については、「 [Microsoft 365 にメールを送信するときに電子メール認証エラーを回避する方法](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#how-to-avoid-email-authentication-failures-when-sending-mail-to-microsoft-365)」を参照してください。

Microsoft 365 では、ユーザー許可リストの送信者は、スプーフィング保護を含むフィルター 処理スタックの一部をバイパスします。 詳細については、「[Outlook の信頼できる差出人](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365#use-outlook-safe-senders)」を参照してください。

可能であれば、管理者は、スパム対策ポリシーで許可された送信者リストまたは許可されたドメイン リストの使用を避ける必要があります。 これらの送信者は、フィルター 処理スタックの大部分をバイパスします (信頼度の高いフィッシングメッセージとマルウェア メッセージは常に検疫されます)。 詳細については、「[許可された送信者リストまたは許可されたドメイン リストを使用する](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365#use-allowed-sender-lists-or-allowed-domain-lists-in-anti-spam-policies)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-protection-spoofing-faq"} -->
## スプーフィング対策保護に関する FAQ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-faq
- Service: defender-office-365
- Article date: 2023-06-20
- Summary: 管理者は、Microsoft 365 でのなりすまし対策保護に関してよく寄せられる質問と回答を確認できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

**適用対象**

- [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)
- [Microsoft Defender for Office 365 プラン 1 およびプラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

この記事では、クラウド メールボックスを持つすべての組織に対するなりすまし対策保護に関してよく寄せられる質問と回答について説明します。

スパム対策保護に関する質問と回答については、「 [よく寄せられる質問: スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq)」を参照してください。

マルウェア対策保護に関する質問と回答については、「[よく寄せられる質問: マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq)」を参照してください。

### Microsoft が認証されていない受信メールを迷惑メールに選んだのはなぜですか?

Microsoft は、認証されていない受信メールを許可し続けるリスクは、正当な受信メールを失うリスクよりも高いと考えています。

### 認証されていない受信メールを迷惑メールにすると、正当なメールがスパムとしてマークされますか?

Microsoft が 2018 年にこの機能を有効にした場合、一部の誤検知が発生しました (適切なメッセージは無効としてマークされました)。 時間の経過と伴い、送信者は要件に合わせて調整されます。 なりすましと誤認されたメッセージの数は、ほとんどのメール パスで無視できるようになりました。

Microsoft 自体は、顧客に展開する数週間前に、新しい電子メール認証要件を最初に採用しました。 最初のうちは混乱もありましたが、それも次第に収まりました。

### Defender for Office 365を使用していない Microsoft 365 のお客様は、スプーフィング インテリジェンスを利用できますか?

はい。 2018 年 10 月の時点で、スプーフィング インテリジェンスは、クラウド メールボックスを持つすべての組織で使用できます。

### スパムまたは非スパムのメッセージについて、どのように Microsoft に報告すればよいですか

「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### organizationのなりすまし対策保護を無効にするとどうなりますか?

スプーフィング対策保護を無効にすることはお勧めしません。 保護を無効にすると、organizationでより多くのフィッシングおよびスパム メッセージが配信されます。 すべてのフィッシングがスプーフィングであるわけではありません。また、すべてのスプーフィングされたメッセージが見逃されるわけではありません。 ただし、リスクは高くなります。

[コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)が利用可能になったので、Microsoft 365 に到着する前にメールが Microsoft 以外のサービス経由でルーティングされるときに、なりすまし対策保護をオフにすることは推奨されなくなりました。

### なりすまし対策保護は、すべてのフィッシングから保護されていることを意味しますか?

残念ながら、いいえ。 攻撃者は、他の手法 (たとえば、無料のメール サービスで侵害されたアカウントやアカウント) を使用するように常に適応します。 ただし、フィッシング対策保護は、これらの他の種類のフィッシング方法を検出する方が効果的です。 Microsoft 365 の保護レイヤーは、相互に連携して構築されるように設計されています。

### 他の大規模な電子メール サービスは、認証されていない受信メールをブロックしますか?

ほぼすべての大規模な電子メール サービスでは、従来の SPF、DKIM、DMARC チェックが実装されています。 一部のサービスには、他のより厳格なチェックがありますが、Microsoft 365 まで、認証されていないメールをブロックし、なりすましメッセージとして扱うサービスはほとんどありません。 ただし、特にフィッシングの問題のために、認証されていないメールに関する問題に関する業界の認識が高まっています。

### スプーフィング対策を有効にした場合でも、高度なスパム フィルター設定 "SPF レコード: ハード フェイル" ('MarkAsSpamSpfRecordHardFail') を有効にする必要がありますか?

その必要はありません。 この ASF 設定は不要になりました。 スプーフィング対策保護では、SPF ハード障害と広範な条件セットの両方が考慮されます。 スプーフィング対策が有効になっていて、 **SPF レコード : ハード フェイル** (*MarkAsSpamSpfRecordHardFail*) が有効になっている場合は、誤検知が増える可能性があります。

この機能は、スパムやフィッシング メッセージを検出するための追加の利点がほとんどなく、代わりにほとんど誤検知を生成するため、この機能を無効にすることをお勧めします。 詳細については、「 [スパム対策ポリシーの高度なスパム フィルター (ASF) 設定」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。

### 送信者の書き換えスキームは、転送されたメールの修正に役立ちますか?

SRS は転送された電子メールの問題を部分的にしか解決しません。 SMTP **MAIL FROM** 値を書き換えることで、SRS は転送されたメッセージが次の宛先で SPF を通過することを確認できます。 ただし、なりすまし対策は**、MAIL FROM** または DKIM 署名ドメイン (またはその他のシグナル) と組み合わせて From **アドレスに**基づいているため、SRS 転送メールがスプーフィングとしてマークされるのを防ぐには十分ではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-phishing-protection-tuning"} -->
## フィッシング対策保護を調整する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-tuning
- Service: defender-office-365
- Article date: 2026-07-24
- Summary: フィッシング メッセージがMicrosoft 365で配信された理由を特定し、今後同様のメッセージを防ぐためにフィッシング対策設定を調整する方法について説明します。

Microsoft 365 には多くのフィッシング対策機能が含まれていますが、一部のフィッシング メッセージは引き続きorganization内のメールボックスに配信できます。 この記事では、フィッシング メッセージが配信された理由を検出する方法と、 *誤って事態を悪化させずに*フィッシング対策の設定を調整する方法について説明します。

### 最初に、侵害されたアカウントに対処し、フィッシング メッセージの通過をブロックする

フィッシング メッセージの結果として受信者のアカウントが侵害された場合は、「 [侵害されたクラウド メール アカウントへの応答](https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account)」の手順に従います。

Office 365のMicrosoft Defenderがある (またはアドオン サブスクリプションに含まれている) 場合は、[Office 365脅威インテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/office-365-ti)を使用して、フィッシング メッセージも受信した他のユーザーを特定できます。 Defender for Office 365には、フィッシング メッセージをブロックする他の方法が含まれています。

- [Microsoft Defender for Office 365 の安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)
- [Microsoft Defender for Office 365 の安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)
- [Office 365のMicrosoft Defenderでフィッシング対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)します。 ポリシーの**フィッシングメールのしきい値を** **Standardから** **[積極的**]、[**より積極的**]、または [**最も積極的**] に一時的に増やすことができます。

安全なリンク、安全な添付ファイル、フィッシング対策ポリシーが機能していることを確認します。 安全なリンクと安全な添付ファイルの保護は、 [既定では、事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)の組み込み保護によってオンになっています。 フィッシング対策には、既定でなりすまし対策保護が有効になっているすべての受信者に適用される既定のポリシーがあります。 偽装保護は既定のフィッシング対策ポリシーでは有効になっていないため、構成する必要があります。 手順については、「[Office 365のMicrosoft Defenderでフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

### フィッシング メッセージを Microsoft に報告する

フィッシング メッセージの報告は、Microsoft 365 のすべての顧客を保護するために使用されるフィルターの調整に役立ちます。 手順については、「 [送信ページを使用して、疑わしいスパム、フィッシング、URL、正当なメールの受信がブロックされ、電子メールの添付ファイルを Microsoft に送信する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)」を参照してください。

### メッセージ ヘッダーを検査する

フィッシング メッセージのヘッダーを調べて、組織の設定で同様のフィッシング メッセージの配信が許可されているかどうかを確認できます。 つまり、メッセージ ヘッダーを調べることは、このフィッシング メッセージまたは同様のフィッシング メッセージの配信を許可した組織内の設定を特定するのに役立ちます。

具体的には、 **X-Forefront-Antispam-Report** ヘッダー フィールドでスパム フィルター判定 (SFV) の値を確認します。 SFV 値は、スパムまたはフィッシング フィルター処理がスキップされたかどうかを示します。 例えば、メールフロールール(トランスポートルール)を使ってスパムフィルタリングをスキップしたメッセージは、値 `SFV:SKN`を持ちます。 メッセージ ヘッダーを取得する方法と、使用可能なすべてのスパム対策およびフィッシング対策メッセージ ヘッダーの完全な一覧の詳細については、「 [スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。

ヒント

メッセージ ヘッダーの内容は、コピーして[メッセージ ヘッダー アナライザー](https://mha.azurewebsites.net/) ツールに貼り付けることができます。 このツールは、ヘッダーを解析し、人間が判読できる形式で表示するのに役立ちます。

[構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して、脅威ポリシーをStandardと厳密な推奨事項と比較することもできます。

### 保護を維持するためのベスト プラクティス

今後のフィッシング リスクを軽減し、保護設定を検証するには、次のベスト プラクティスを使用します。

- 毎月、組織のセキュリティ体制を測定するセキュリティ評価ツール[である Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) を実行して、組織のセキュリティ設定を評価します。
- [脅威エクスプローラーとリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用して、誤って検疫された良好なメッセージ (誤検知) または配信された不良メッセージ (偽陰性) を検索します。 送信者、受信者、またはメッセージ ID で検索できます。 検疫されたメッセージの場合は、 **検出テクノロジ** の値を使用して、オーバーライドする適切なメソッドを見つけます。 許可されたメッセージの場合は、メッセージを許可したポリシーを表示します。
- スプーフィングされた送信者からのEmail (差出人アドレスがメッセージのソースと一致しません) は、Defender for Office 365で*フィッシング*として分類されます。 一部のスプーフィングは問題ありません。一部のユーザーは、特定のスプーフィングされた送信者からのブロックされたメッセージを望む場合があります。

    次の機能を定期的に確認して、スプーフィングとして識別された問題のないメッセージまたは目的のメッセージを特定します。

    - [なりすましインテリジェンスの分析](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)
    - [テナント許可/ブロック一覧のなりすまし送信者のエントリ](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#use-the-microsoft-defender-portal-to-view-entries-for-spoofed-senders-in-the-tenant-allowblock-list)
    - [なりすまし検出レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#spoof-detections-report)

    必要なオーバーライドを構成したら、[フィッシング対策ポリシーでスプーフィング インテリジェンスを設定し](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)、疑わしいメッセージをユーザーの迷惑メール フォルダーに配信するのではなく**検疫**するよう、安心して構成できます。
- Defender for Office 365 では、 にある https://security.microsoft.com/impersonationinsight ページを使用して、ユーザー偽装またはドメイン偽装の検出を追跡することもできます。 詳細については、「[Defender for Office 365 の偽装分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-mdo-impersonation-insight)」を参照してください。
- フィッシング検出の [脅威保護状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#threat-protection-status-report) を定期的に確認します。
- 許可された送信者の一覧に Microsoft 365 ドメインを含めたり、スパム対策ポリシーに許可されたドメインの一覧を含めたりしないでください。 許可された送信者の一覧または許可されたドメインの一覧にMicrosoft 365 ドメインを追加すると、正当なメッセージをブロックできなくなりますが、通常はスパムやフィッシング フィルターによってブロックされる悪意のあるメッセージも配信されます。 ドメインを許可する代わりに、基になるメール配信の問題を修正します。

    Microsoft 365 が Microsoft 365 ドメイン内の送信者からの正当なメッセージをブロックする場合は、 *すべての* Microsoft 365 ドメインの DNS で SPF、DKIM、DMARC レコードを完全に構成します。

    - SPF レコードでドメイン *のすべての* メール ソースが識別されていることを確認します (Microsoft 以外のサービスを忘れないでください)。
    - 宛先メール システムがドメインの未承認のソースからのメッセージを拒否できるようにするには、SPF レコードでハード フェイル (`-all`) を使用します。 [スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)を使用して、ドメインを使用して送信者を特定し、承認されたすべての Microsoft 以外の送信者を SPF レコードに含めることができます。

    構成手順については、次を参照してください。

    - [カスタム クラウド ドメインの有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)
    - [クラウド ドメインからメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)
    - [クラウド送信者の差出人アドレス ドメインを検証するように DMARC を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)
- Microsoft 365 ドメインのメールは、Microsoft 365 に直接配信することをお勧めします (Microsoft 365 ドメインの MX レコードを Microsoft 365 にポイントします)。 Microsoft 365 の前で Microsoft 以外のサービスを使用する必要がある場合は、コネクタの拡張フィルター処理を使用します。 手順については、「[Exchange Online のコネクタの拡張フィルター](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。
- [ユーザーに Outlook の組み込みレポート ボタンを使用してもらう](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)。 [ユーザーが報告した](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)メッセージをレポート メールボックス、Microsoft、またはその両方に送信するように、ユーザーが報告した設定を構成します。 ユーザーが報告したメッセージは、の [**申請**] ページの [https://security.microsoft.com/reportsubmission?viewid=user] タブで管理者が使用できるようになります。 管理者は、[疑わしい迷惑メール、フィッシング、URL、ブロックされている正当なメール、およびメールの添付ファイルを Microsoft に送信するには、\[送信\] ページを使用する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) で説明されているように、ユーザーから報告されたメッセージや任意のメッセージを Microsoft に報告できます。 ユーザーまたは管理者が誤検知または検出漏れを Microsoft に報告することは重要です。これは、Microsoft の検出システムのトレーニングに役立つためです。
- 多要素認証 (MFA) は、侵害されたアカウントを防ぐ良い方法です。 すべてのユーザーに対して MFA を有効にすることを強くお考えください。 段階的なアプローチでは、すべてのユーザーに対して MFA を有効にする前に、最も機密性の高いユーザー (管理者、エグゼクティブなど) に対して MFA を有効にすることから始めます。 手順については、「 [多要素認証を設定する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/security-and-compliance/set-up-multi-factor-authentication)」を参照してください。
- 外部受信者へのルールの転送は、多くの場合、攻撃者がデータを抽出するために使用されます。 **Microsoft セキュア スコア** の [\[メールボックス転送ルールの確認](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)] 情報を使用して、外部受信者へのルールの転送を見つけて防止します。 詳細については、「 [Secure Score を使用したクライアント外部転送ルールの軽減](https://learn.microsoft.com/ja-jp/archive/blogs/office365security/mitigating-client-external-forwarding-rules-with-secure-score)」を参照してください。

    転送されたメールに関する特定の詳細を表示するには、 [自動転送メッセージ レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report) を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-backscatter-about"} -->
## Microsoft 365 のバックキャッター - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-backscatter-about
- Service: defender-office-365
- Article date: 2025-07-02
- Summary: この記事では、管理者はバックキャッターと、Microsoft 365 がそれを防ぐ方法について説明します。

*Backscatter* は、送信しなかったメッセージに対して受信した配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) です。 スパム送信者は、多くの場合、実際のメール アドレスを差出人アドレスとして使用して、メッセージの信頼性を高めます。 存在しない受信者がスパムを受信すると、宛先メール サーバーは、差出人アドレス ( `5322.From` アドレスまたは P2 送信者とも呼ばれます) の偽造された送信者に無意識のうちに NDR を送信します。

Microsoft 365 では、NDR を生成することなく、疑わしいソースからメッセージを識別してサイレント ドロップするあらゆる努力を行います。 ただし、Microsoft 365 が、サービスを通じて流れる膨大な量の電子メールに基づいて、まったくバックスキャッターを送信することはほとんど不可能です。

Backscatterer.org は、バックスキャッターの送信を担当する電子メール サーバーのブロックリスト (DNS ブロックリストまたは DNSBL とも呼ばれます) を保持します。 ブロックリストはスパム送信者のリストではなく、Microsoft 365 サーバーがリストに表示される場合があります。

ヒント

Backscatterer.org Web サイト (http://www.backscatterer.org/?target=usage) では、大きな電子メール サービスがほとんどの場合、一部のバックキャッターを送信する場合に、サービスをセーフ モードで使用することをお勧めします。

スパム対策ポリシーの高度なスパム フィルター (ASF) には、バックスキャッターをスパムとしてマークする設定がありますが、ほとんどの環境ではこの設定は必要ありません。 詳細については、 [ASF の 「スパムとしてマークする」の設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about#mark-as-spam-settings)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-bulk-complaint-level-bcl-about"} -->
## 一括メール検出 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about
- Service: defender-office-365
- Article date: 2026-10-15
- Summary: 管理者は、Microsoft 365 で使用される一括苦情レベル (BCL) の値など、一括メール検出について学習できます。

Microsoft 365 は、一括苦情レベル (BCL) の値を一括送信者からの受信メッセージに割り当てます。 BCL値はXヘッダーでメッセージに追加されます。 BCL 値が高いほど、一括メッセージが望ましくないスパムのような動作を示す可能性が高いことを示します。 Microsoft では、内部ソースと外部ソースの両方を使用して一括メールを識別し、適切な BCL 値を決定します。

大量送信者は、送信パターン、内容、受取人の取得方法に異なっています。 適切な一括送信者は、関連するコンテンツを含む目的のメッセージをサブスクライバーに送信します。 このようなメッセージが受信者の苦情につながることはあまりありません。 他の一括送信者は、スパムによく似た未承諾のメッセージを送信し、受信者から多くの苦情を生成します。 一括送信者からのメッセージは、 *一括メール* または *灰色のメール*と呼ばれます。

スパム フィルター処理は、スパム対策ポリシーの BCL しきい値に基づいてメッセージを **一括メール** としてマークし、メッセージに対して指定したアクションを実行します。 詳細については、「 [スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) 」と「 [迷惑メールと一括メールの違い](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about)」を参照してください。

BCL しきい値については、次の表を参照してください。

| BCL | 説明 |
| --- | --- |
| 0 | バルク送信者からのメッセージではありません。 |
| 1, 2, 3 | これは、苦情の発生が少ない一括送信者からのメッセージです。 |
| 4, 5, 6, 7 | このメッセージは、苦情の発生件数がさまざまな一括送信者から送信されたものです。 |
| 8, 9 | このメッセージは、大量の苦情を生成する一括送信者からのメッセージです。 |

スパム対策ポリシーで使用される既定の BCL しきい値については、次の一覧で説明します。

- **既定のスパム対策ポリシーと新しいスパム対策ポリシー**: 7。
- **[標準プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)**: 6。
- **厳密な事前設定されたセキュリティ ポリシー**: 5。

構成された BCL しきい値を満たす、または超えたメッセージには、次の既定のアクションが実行されます。

- **既定のスパム対策ポリシー、新しいスパム対策ポリシー、および事前設定されたセキュリティ ポリシー Standard**: 受信者の迷惑メール Email フォルダーにメッセージを配信します。
- **厳密な事前設定されたセキュリティ ポリシー**: [メッセージを検疫します](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)。

### 脅威対策ステータス レポートの BCL しきい値

Microsoft Defender ポータルの https://security.microsoft.com/reports/TPSEmailSpamReportATP にある **[脅威保護ステータス レポート]** の [\[メールによるデータの表示\] &gt; \[スパムと検出テクノロジによるグラフの内訳\]](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--spam-and-chart-breakdown-by-detection-technology) ビューのフィルターには、**一括苦情レベル** スライダーが含まれています。

[ **Filter]** を選択します。 開いた **[フィルター]** ポップアップで、開いた **[フィルター]** ポップアップの **[検出]** の値 **[一括]** のみを選択します。 [ **一括苦情レベル** ] スライダーを使用して、BCL のしきい値を増減します。

フィルターを適用してメイン レポート ページに戻ると、BCL しきい値をぶら下げてレポート内のデータが変更されることがわかります。

- BCL しきい値を大きくすると、一括として識別されるメッセージが少なくなります。
- BCL しきい値を小さくすると、より多くのメッセージが一括として識別されます。
- 一括検出への影響を確認するには、BCL の最小しきい値と最大しきい値を設定します。

[Image: Microsoft Defender ポータルの [脅威保護ステータス レポート] の [メールによるデータの表示] &gt; [スパムと検出テクノロジによるグラフの内訳] のフィルターに含まれる一括苦情レベル スライダーを示すスクリーンショット。]

### 一括送信者の分析情報

Defender ポータルの一括送信者分析情報を使用すると、スパム対策ポリシーの現在の BCL しきい値で一括として識別されたメールの量を確認したり、BCL しきい値の変更に基づいて、識別された一括メールと許可された一括メールをシミュレートしたりできます。

一括送信者分析情報は、Defender ポータルの次の場所で使用できます。

- 既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーのプロパティ。
- https://security.microsoft.com/emailandcollabreport の **メールとコラボレーションのレポートと分析情報** ページ。

詳細については、「[一括送信者インサイト](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight)」を参照してください。

### BCL しきい値を下回る一括メールを [プロモーション] フォルダーに配信する

注:

このセクションで説明した機能は展開中で、10月末までにすべての組織で利用可能になる予定です。セキュリティオペレーションセンター(SOC)体験も含まれます。

前に説明したように、BCL しきい値を満たす、または超える一括メールのアクションは、スパム対策ポリシーで定義されています。 たとえば、迷惑メール Email フォルダーまたは検疫に配信します。

しかし、サポートされたOutlookのバージョンで「**大量移動有効」**設定を使えば、BCL閾値以下の大量メール(BCL値0のメッセージもバルクと認識されても)を**プロモーションフォルダに**配信するアンチスパムポリシーを設定することができます。

2026年7月から、BCL値に関係なく、プロモーション性質の大量メッセージはすべて自動的に **プロモーション** タグが付与されます。 アンチスパムポリシーで **[一括移動を有効化]** 設定をオンにすると、通常は受信トレイに配信される大量メール (プロモーション目的) は、代わりに **Promotions** フォルダーに配信されます。

システムは **Promotions** フォルダ内のユーザーの動作(メッセージの出し入れ)から学習し、今後のメッセージのためにその動作を記憶します。

注:

*特定の送信者や* *特定の受取人からの*メールが**Promotions**タグを受け取らないようにするには、以下の設定で[メールフロールール(トランスポートルール)を作成する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/manage-mail-flow-rules#create-a-mail-flow-rule)必要があります:

- **[ルールの条件の設定]**ページ:
    - **名前**: 例えば、**Prevent Promotions タグ**。
    - **このルールを適用する場合は...**:指定された送信者や受取人への郵便物が **プロモーションとしてタグ**付けされるのを防ぐ。 例えば次が挙げられます。

        - **送信者**&gt;**が外部/内部である場合**: 組織の外部 を選択します。
        - **送信者**&gt;**アドレスに次のいずれかの語句が含まれる**: 送信者のメール アドレスからテキストを入力します。
        - **受取人**&gt;**はこの人です**&gt; 1 人以上の受取人を選択します。

        詳細については、 [メールフロールールの送信者条件](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/conditions-and-exceptions#senders)をご覧ください。
    - **次の操作を行います。..**: [**メッセージ プロパティの変更] を**選択&gt;**メッセージ ヘッダーを設定します**。

        - **メッセージ ヘッダーを設定する**: `X-MS-Exchange-Organization-BulkStamping`値を入力します。
        - **値の指定**: 値 `0` を入力します。
    - **ただし...を除**きますが、オプションで例外を使って送信者や受信者からの特定のメッセージを **プロモーション**としてタグ付けできます。
    - **ルール設定** ページ: **これ以上のルールの処理を停止する** が選択されていないことを確認します。

以前の Preview をご利用のお客様には、メッセージを**Bulk**としてタグ付けするために`X-MS-Exchange-Organization-BulkStamping`を`1`の値に設定するルールは、不要になりました。

`X-MS-Exchange-Organization-BulkStamping`ヘッダーはメッセージ伝送時のみに使用される内部ヘッダーです。 ヘッダーはメッセージがメールボックスに届く前に削除されるため、受信者が見るメッセージヘッダーには表示されません。 この動作は設計によるものです。

プロモーション **フォルダへの** 一括郵便配達を有効にするには、以下の手順を踏みます:

ヒント

次の手順では、さまざまなメールが有効なセキュリティ グループを使用して、 **プロモーション** フォルダーに一括メールを配信する必要があり、一括配信すべきではないユーザーを特定します。 グループメンバーシップは、*ユーザーが* *グループ*への参加や退出が許可されている限り、機能のオプトインまたはオプトアウトを行う唯一の方法です。

ユーザーにオプトインまたはオプトアウトの制御を与えることに関心がない場合は、管理者コントロールのみを使用して機能を構成できます。 例えば、現在のすべてのアンチスパムポリシーで **「Bulk move」を有効にする** と(新しいオプトインまたはオプトアウトのアンチスパムポリシーを作成する必要はありません)。

オプトイングループが必要な唯一のシナリオは、すべてのユーザーが [StandardおよびStrictの事前設定セキュリティポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) のみに含まれている場合です。 *現在*、Standard と Strict のプリセット セキュリティ ポリシーでは、**一括移動を有効にする**設定は**オフ**です。 ユーザーが一括メールを **プロモーション** フォルダに移動させる唯一の方法は、標準および厳格の事前設定セキュリティポリシーから除外することです。オプトイングループが除外する最も簡単な方法です。 その後、既定のスパム対策ポリシー (実質的にオプトイン ポリシー) で [ **一括移動が有効** ] 設定を有効にするか、オプトイン グループにのみ割り当てられたカスタムスパム対策ポリシーを作成できます。

1. 次の目的で、2 つのメールが有効なセキュリティ グループを作成 (または識別) します。

    - **オプトイン**:BCL閾値未満のプロモーションタグ付きの一括メールは、対応Outlookクライアントの**プロモーション**フォルダに配信されます。
    - **オプトアウト**:ユーザーに **プロモーションフォルダは** 提供されません。 BCLの閾値以下でプロモーションタグ付きの一括メールは受信箱に配達されます。

    1 つのグループを残してもう一方のグループに参加することで、管理者またはユーザー自身が **プロモーション** フォルダーを使用するかどうかを制御できます。

    グループの作成手順については、「[Exchange Onlineでメールが有効なセキュリティ グループを管理](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-mail-enabled-security-groups)する」を参照してください。
2. 新しい **オプトイン** ポリシーと **オプトアウト** スパム対策ポリシーを作成して、一括メールを **プロモーション** フォルダー ( **オプトイン** および **オプトアウト** グループのメンバー) に配信する必要があり、一括配信しないユーザーを特定します。 スパム対策ポリシーの作成手順については、「[Microsoft Defender ポータルを使用してスパム対策ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-create-anti-spam-policies)」を参照してください。

    - **両方**のスパム対策ポリシーに対して、次の手順を実行します。
        - 両方のグループのメンバーが[Standardおよび厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)から除外されていることを確認します。 詳細については、「[事前設定されたセキュリティ ポリシーとその他の脅威ポリシーの優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)」を参照してください。
        - オプトイン グループのメンバーが新しい **オプトイン** ポリシーに残した古いスパム対策ポリシーの設定を再作成します。 たとえば、BCL しきい値 (オプトイン ポリシーには最小値 5 を推奨しますが)、一括アクション、その他の検出アクション、対応する検疫ポリシー、許可リスト設定、ブロック リスト設定などです。
    - **オプトアウトスパム**対策ポリシーの場合は、次の設定を構成します。
        - **[ユーザー、グループ、およびドメイン]**ページ:
            - **[ユーザー、グループ、ドメイン] セクションを含める** : [ **グループ** ] ボックスをクリックして、 **オプトアウト** グループを入力して選択します。
            - **これらのユーザー、グループ、ドメインを除外する**: 必要に応じて、[チェック] ボックスを選択して、ポリシーから除外する **[ユーザー**] または [**グループ**] (両方ではない) と入力します。
    - **オプトインスパム**対策ポリシーの場合は、次の設定を構成します。
        - **[ユーザー、グループ、およびドメイン]** ページ:

            - **[ユーザー、グループ、ドメイン] セクションを含める** : [ **グループ** ] ボックスをクリックして、 **オプトイン** グループを入力して選択します。
            - **これらのユーザー、グループ、ドメインを除外する**: 必要に応じて、[チェック] ボックスを選択して、ポリシーから除外する **[ユーザー**] または [**グループ**] (両方ではない) と入力します。
        - **アクション** ページ: **一括移動を有効にする** トグルを **オン** にします。

            [Image: 一括移動が有効になっているMicrosoft Defender ポータルの新しいスパム対策ポリシー ウィザードの [アクション] ページのスクリーンショット。]
        - **オプトイン**スパム対策ポリシーを[高優先度 (低優先度の番号)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-set-the-priority-of-custom-anti-spam-policies) で構成し、他のカスタムスパム対策ポリシーの前に適用されるようにします。

    ヒント

    スパム対策ポリシーに含めるか除外する**ユーザー**と**グループ**を混在させてはいけない理由の重要な情報については、「[Microsoft Defender ポータルを使用してスパム対策ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-create-anti-spam-policies)」の手順 4 を参照してください。

前の手順を完了すると、 **オプトイン** グループのメンバー ( **オプトイン** スパム対策ポリシーが適用されているユーザー) には、 *現在* 、Outlook のバージョンに基づいて、次のエクスペリエンスがあります。

| 機能 | ～についての見通しウェブ | Outlook for Windows | 次のための OutlookiOS と Android | クラシック Outlook | Outlook for MAC |
| --- | --- | --- | --- | --- | --- |
| 一括として識別されたすべてのメッセージには、メッセージの場所に関係なく **プロモーションタグが** 適用されます。 | ✔ | ✔ |  |  |  |
| **プロモーション**タグは[受信箱のルール](https://support.microsoft.com/office/8400435c-f14e-4272-9004-1548bb1848f2)で条件として利用可能です。 例: [Image: メッセージをプロモーション フォルダーに移動するための条件として Bulk タグを使用するOutlook on the webの受信トレイ ルール作成手順のスクリーンショット。] | ✔ | ✔ |  |  |  |
| BCLの閾値以下の大量メールは、スパム防止ポリシーの一括アクションを呼び起こすもので、 **プロモーションフォルダに** 配信され、ユーザーがメッセージをフォルダに出入りするたびにシステムは学習します。 | ✔ | ✔ | ✔ | ✔ | ✔ |

#### プロモーション フォルダーについて

ユーザー メールボックスの **[プロモーション** ] フォルダーには、次の特性があります。

- **プロモーション**は通常のフォルダーであり、システム フォルダーではありません。
    - アンチスパムポリシーがユーザーに適用されると、最初のプロモーションメッセージがメールボックスに配信されたときに、メールボックスに **Promotions** フォルダーが作成されます。
    - フォルダーを論理的に削除すると ( **[削除済みアイテム**] で使用できます)、一括メッセージは **[削除済みアイテム**] のフォルダーに配信されます。
    - 現在、フォルダ( **Recoverable Items**で利用可能)をハード削除すると、数分でフォルダが再作成されます。
    - メールボックスに関連のない **プロモーション** フォルダーが既に存在する場合は、 **Promotions(1)** という名前の新しいフォルダーが作成され、使用されます。
    - **プロモーション** フォルダーの名前を変更または移動しても、引き続き機能します (フォルダーの名前や場所は関係ありません)。
- 通常は **[プロモーション**] フォルダーに配信される一括メールは、次のシナリオで受信トレイに配信されます。
    - バルク送信者は「 [クラウドメールボックスの送信者許可リスト作成](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)」に記載されている送信者許可リストに含まれています。
    - 一括送信者は、organizationの[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)にあります。 受け入れられたドメイン内の送信者からのメッセージには **プロモーション**タグが付けられていません。
- 既存のスパム対策ポリシーで **有効になっている一括移動** をオフにすると、影響を受けるユーザーはメールボックスに **プロモーション** フォルダーを保持しますが、一括メールは **プロモーション** フォルダーに配信されなくなります。 前の表に示した「**Marked with**&gt;/**Promotions**」条件の受信トレイルールを使い、一括メッセージを**Promotions**フォルダに移動できます。
- システムは **Promotions** フォルダ内のユーザーの動作(メッセージの出し入れ)から学習し、今後のメッセージのためにその動作を記憶します。
- 一括メールとして識別されたメッセージに対して適用される既存のユーザー定義の受信トレイ ルールは、**一括移動が有効** 機能による **プロモーション** フォルダーへの振り分けよりも優先されます。 ユーザー定義ルールは適用され、オーバーライドされません。
- プロモーション**タグは常に** **外部**タグよりも優先されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-bulk-senders-insight"} -->
## 一括送信者の分析情報 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight
- Service: defender-office-365
- Article date: 2025-07-03
- Summary: 管理者は、Microsoft Defender ポータルの [一括送信者分析情報] ページについて学習し、許可またはブロックされたメッセージに対する一括苦情レベル (BCL) の影響をシミュレートできます。

クラウド メールボックスを持つすべての組織で、Microsoft Defender ポータルの一括送信者分析情報を使用すると、organizationで一括メール (灰色のメールとも呼ばれます) の検出に関する情報を表示できます。

Microsoft 365 は、一括苦情レベル (BCL) の値を一括送信者からの受信メッセージに割り当てます。 BCL 値が大きいほど、一括メッセージがスパムである可能性が高いことを示します。 スパム対策ポリシーの一括メールしきい値は、指定された BCL しきい値を使用して、メッセージを一括で識別し、それらに対してアクションを実行します。 BCL の詳細については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。

一括送信者分析情報には、次の機能があります。

- 過去 60 日間のすべての BCL レベル (1 から 9) で一括として識別されるメールの量を確認します。
- スパム対策ポリシーの一括メールしきい値の変更をシミュレートします。 結果は、配信されるメッセージの数と、一括として識別されるメッセージの数を示します。

    ヒント

    既定のスパム対策ポリシーとカスタムスパム対策ポリシーで BCL しきい値を変更できます。 Standard または Strict の[プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では、BCL しきい値を変更できません。
- 送信者の品質に基づくフィルター処理など、一括メールのしきい値の影響を受けるメッセージ送信者に関する情報を表示します。

この記事では、Microsoft Defender ポータルで一括送信者分析情報を使用する方法について説明します。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[一括送信者の分析情報**] ページに直接移動するには、https://security.microsoft.com/senderinsightsを使用します。
- Microsoft 365 ドメインの MX レコードが Microsoft 以外のサービスまたはデバイスを指している場合、一括シミュレーションと検出が正しく機能しない可能性があります。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**表示限定の組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): 次のロールのメンバーであるユーザーには、必要なアクセス許可*に加え*、Microsoft 365 の他の機能に対するアクセス許可も付与されます。

        - *ポリシーの追加、変更、削除*: **Organization Management** ロール、^\*^**セキュリティ管理者**ロールのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者** ロールまたは **セキュリティ閲覧者** ロールのメンバーシップ。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- スパム対策ポリシーの推奨設定については、「 [スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)設定」を参照してください。

ヒント

既定またはカスタムのスパム対策ポリシーの設定は、受信者が[Standardまたは厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合は無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

スパム対策ポリシーの **一括しきい** 値は、メッセージを一括として識別するために使用される BCL しきい値を決定します。 たとえば、 **一括しきい** 値 7 は、BCL 値が 7、8、または 9 のメッセージが一括として識別されることを意味します。 一括メッセージの動作は、スパム対策ポリシー**で一括苦情レベル (BCL) が満たされたか超過したアクション (**たとえば、**迷惑メール Email フォルダーへのメッセージの移動**、**検疫**、**またはメッセージの削除**) によって決まります。 わかりやすくするために、メッセージを一括として識別し、メッセージに対してアクションを実行することは、一括送信者の分析情報で **ブロック** と呼ばれます。

### Microsoft Defender ポータルで一括送信者分析情報を開く

一括送信者の分析情報は、次の場所で使用できます。

- 既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーのプロパティで、次の手順を実行します。

    1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。
    2. [**スパム対策ポリシー**] ページで、最初の列の横にある [チェック] ボックス以外の行をクリックして、カスタムスパム対策ポリシー (**[種類]** の値が **[カスタムスパム対策ポリシー**]) または [**スパム対策の受信ポリシー (既定値)] という名前の既定のスパム対策ポリシー (既定値)** を選択します。
    3. 開いた詳細ポップアップで、[一括メール **のしきい値 & スパムのプロパティ** ] セクションの下部にある [ **迷惑メールのしきい値** とプロパティの編集] を選択します。
    4. [**スパムのしきい値とプロパティ**] ポップアップが開くと、一括送信者の分析情報には、過去 60 日間のorganizationのすべてのスパム対策ポリシーによって検出されたすべての一括メールに関する次の情報が含まれます。

        - 既定では、分析情報には、スパム対策ポリシーの現在の BCL しきい値で配信され、一括として識別されたメッセージの数が表示されます。

            [Image: 一括送信者に関する分析情報では、既定の BCL しきい値値が設定された既定のスパム対策ポリシーの特性について解説しています。]
        - 一括メールのしきい値を小さくすると、次の情報が表示されます。

            - 配信されるメッセージが何件少なくなるか。
            - さらに何件のメッセージが一括送信として識別されるか。
            - 誤検知の可能性がある一括メッセージ識別の数 (不適切と識別された良好な電子メール)。

            [Image: BCL しきい値が元の値より低く設定されている既定のスパム対策ポリシーのプロパティにおける一括送信者の分析情報。]
        - 一括メールのしきい値を増やすと、次の情報が表示されます。

            - あと何件のメッセージが配信されるか。
            - バルクとして識別されるメッセージは何件減りますか。
            - 一括メッセージとして識別されたもののうち、見逃し（悪質なメールが配信されたもの）である可能性が高いものはどれくらいありますか。

            [Image: BCL しきい値が元の値を上回る既定の迷惑メール対策ポリシーのプロパティにおける一括送信者の分析情報。]
- **メールとコラボレーションのレポートと分析情報**ページ:

    1. https://security.microsoft.comのMicrosoft Defender ポータルで、[&gt;] セクション&gt;に移動します。 または、**Email &コラボレーション レポートと分析情報**ページに直接移動するには、https://security.microsoft.com/emailandcollabreportを使用します。
    2. [**Email & コラボレーション レポートと分析情報**] ページで、[**Email & コラボレーション分析情報**] セクションに移動し、[**一括送信者の分析情報**] を見つけます。

    [Image: Microsoft Defender ポータルのEmail & コラボレーション レポートと分析情報ページの一括送信者分析情報。]

一括検出と送信者に関する詳細情報を表示するには、[ **一括送信者分析情報の表示** ] または **[詳細の表示]** を選択して、[ **一括送信者分析情報** ] ページを開きます。

### [一括送信者の分析情報] ページを表示する

[ **一括送信者分析情報** ] ページは、次の方法で使用できます。

- https://security.microsoft.com/senderinsights で直接。
- の**スパム対策ポリシー** ページにあるカスタム スパム対策ポリシーまたは既定のスパム対策ポリシーの詳細画面で、**スパムしきい値とプロパティ**のポップアップ メニューからhttps://security.microsoft.com/antispamを選択した場合。
- の**メールとコラボレーションのレポートと分析情報**ページにある**一括送信者の分析情報**カードからhttps://security.microsoft.com/emailandcollabreportを選択した場合。

[Image: Microsoft Defender ポータルの [一括送信者分析情報] ページ。]

シミュレーションを実行する前に、ページの中央にあるテーブルの値は次の値を示します。

- **一括苦情レベル (BCL):** 考えられる BCL 値の範囲 (1 から 9)。
- **すべての電子メール**: 各 BCL 値で識別されたメッセージの合計数 (そのうちの一部は 0 である可能性があります)。
- **現在の BCL しきい値で配信: BCL**値ごとに配信された (一括として識別されない) メッセージの数。
    - BCL 値が **現在の一括メールしきい**値より小さい場合、メッセージは配信されました (一括として識別されませんでした)。
        - **現在の BCL しきい値で配信された件数**と**すべてのメール件数**の値は同じです。
        - **現在の BCL しきい値で配信** の値は、**現在の構成で配信されるメール** の値と一致します。
    - BCL 値が **現在の一括メールしきい**値以上の場合、メッセージは一括として識別され、ブロックされました。
        - BCL 値に対する**現在の BCL しきい値供給される**値は 0 です。
        - **[すべての電子メール**] の値は、**現在の BCL しきい値で識別されたEmail**と一致します。
- **新しい BCL しきい値で配信**: シミュレーションの実行 **後** に一括メールとして識別されなかったメッセージの数。 シミュレーションを実行する前に、値は意味がありません。

シミュレーションを実行するには、ページで次の要素を使用します。

- 変更できない **[現在の一括メールのしきい値** ] スライダーには、[ **一括送信者の分析情報**] ページにアクセスした方法に基づいて、現在の BCL しきい値が表示されます。
    - **直接**: BCLしきい値は 7 です。
    - **スパム対策ポリシーのプロパティから**: BCL しきい値は、スパム対策ポリシーの現在の値です。
- [ **新しい一括メールしきい値** ] スライダーを使用すると、配信されたメッセージまたはブロックされたメッセージに対する BCL しきい値の増減の影響をシミュレートできます。
- [ **シミュレーション送信者品質しきい値** ] スライダーは、BCL 更新シミュレーションで使用する良好/無効な送信者信頼度しきい値を指定します。 値が大きいほど、信頼性の高い送信者に基づいてシミュレートされた BCL しきい値の結果が示されます。 **差出人のシミュレーション送信者品質しきい**値は、次の要因に基づいています。
    - 送信者との過去の対話。
    - 送信者からのメッセージの頻度。
    - 送信者からのメッセージに関する管理またはユーザー のフィードバック。

**[新しい一括メールのしきい値**] と **[シミュレーション送信者の品質しきい**値] を選択した後、[シミュレート] を選択**します**。

- このページは、現在および新しいシミュレートされた BCL しきい値レベルに対してブロックされたメッセージと許可されたメッセージの数で更新されます。
- ページの下部は、一括として識別される送信者に関する情報で更新されます。

#### 一括送信者の分析情報ページで一括送信者に関する情報を表示する

ページの下部にある一括送信者の詳細テーブルには、メッセージが一括として識別された一括送信者に関するデータが含まれています。

シミュレーションを実行する前に、[**現在の一括メールのしきい値**] と **[シミュレーション送信者の品質しきい**値] の値によって一括メール識別が既に行われている場合は、最初に [一括送信者**分析情報**] ページを開いたときに、テーブルに送信者データが含まれる場合があります。

それ以外の場合、送信者は、シミュレーションの実行後に [ **現在の一括メールのしきい値** ] と [ **シミュレーション送信者の品質しきい** 値] の値に基づいて、送信者の詳細テーブルに含まれます。

送信者の詳細テーブルのエントリの場合、次の列は常に使用できます。

- **送信者**: 送信者のメール アドレス。
- **BCL**
- **シミュレーション送信者品質しきい値**

送信者の詳細テーブルの残りの列は、シミュレーションを実行した後の **[現在の一括メールのしきい値** ] と **[新しい一括メールのしきい** 値] の関係によって異なります。

- **新しい一括メールのしきい値** は **、現在の一括メールのしきい値**と等しくなります。

    - **誤検知の可能性**
    - **潜在的な偽陰性**

    結果をフィルター処理するには、[ **すべての送信者** ] を選択し、次のいずれかの値を選択します。

    - **潜在的な誤検知**: **潜在的な誤検知** が **True** の送信者のみが表示されます。
    - **潜在的な偽陰性**: **潜在的な偽陰性** が **True** の送信者のみが表示されます。

    [Image: シミュレーションを実行する前、または新しい BCL しきい値が現在の BCL しきい値と等しいシミュレーションを実行した後の [一括送信者分析情報] ページ。]
- **新しい一括メールのしきい値** が **現在の一括メールしきい値**より小さい:

    - **新しい送信者がブロックされました**
    - **誤検知の可能性**

    結果をフィルター処理するには、[ **すべての送信者** ] を選択し、次のいずれかの値を選択します。

    - **[新しい送信者がブロックされました**]: **[新しい送信者がブロックされました** ] が **[True]** の送信者のみが表示されます。
    - **潜在的な誤検知**: **潜在的な誤検知** が **True** の送信者のみが表示されます。

    [Image: 新しい BCL しきい値が現在の BCL しきい値より小さいシミュレーションを実行した後の [一括送信者分析情報] ページ。]
- **新しい一括メールのしきい値** が **現在の一括メールのしきい値**を超えています。

    - **許可される新しい送信者**
    - **潜在的な偽陰性**

    結果をフィルター処理するには、[ **すべての送信者** ] を選択し、次のいずれかの値を選択します。

    - **[許可された新しい送信者**]: **[新しい送信者の許可** ] が **[True]** の送信者のみが表示されます。
    - **潜在的な偽陰性**: **潜在的な偽陰性** が **True** の送信者のみが表示されます。

    [Image: 新しい BCL しきい値が現在の BCL しきい値を超えるシミュレーションを実行した後の [一括送信者分析情報] ページ。]

エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

[ **検索** ] ボックスと対応する値を使用して、テーブル内の特定の送信者を検索します。

**Export** を使用して、現在表示されている送信者の一覧を CSV ファイルに保存します。 既定のファイル名は一括送信者分析情報 - Microsoft Defender.csv で、既定の場所はローカルのダウンロード フォルダーです。 エクスポートされたファイルがその場所に既に存在する場合、ファイル名はインクリメントされます (たとえば、一括送信者分析情報 - Microsoft Defender(1).csv)。

#### 一括送信者の分析情報ページで一括送信者に関する詳細情報を表示する

[**一括送信者分析情報**] ページの下部にある送信者の詳細テーブルから特定の送信者に関する詳細を表示するには、最初の列の横にある [チェック] ボックス以外の行内の任意の場所をクリックします。 開いた **[送信者の詳細** ] ポップアップには、送信者に関する次の情報が含まれています。

- **送信者**: 送信者のメール アドレス。
- **メッセージ**: 送信者からのメッセージの数。
- **受信トレイ内のメッセージ**: ユーザーの受信トレイに配信された送信者からのメッセージの数。
- **検疫中のメッセージまたは迷惑メール Email**: ユーザー迷惑メール Email フォルダーに配信された、または検疫された送信者からのメッセージの数。
- **管理設定**: [テナント許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)が送信者を許可またはブロックするかどうか。 有効な値は次のとおりです。
    - **許可**: メッセージ送信者に許可エントリが存在します。
    - **ブロック**: メッセージ送信者にブロック エントリが存在します。
- **ユーザーが許可するメッセージ**: 送信者がユーザー メールボックスの [差出人セーフ リスト] に含まれている送信者からのメッセージの数。
- **ユーザーがブロックしたメッセージ**: 送信者がユーザー メールボックスの [ブロックされた送信者] リストにある送信者からのメッセージの数。
- **誤検知による報告**: 送信者からのメッセージのうち、正常なメールであるにもかかわらず誤ってブロックされたものとして報告された件数。
- **偽陰性の送信**: 誤って配信された迷惑メールとして報告された、送信者からのメッセージ数。
- **ユーザーが迷惑メール Emailから受信トレイに移動しました**
- **ユーザーが受信トレイから迷惑メール Emailに移動しました**
- **ユーザーが削除したメッセージ**
- **検疫されたメッセージを管理する**
- **管理者がメールを受信トレイから迷惑メールに移動しました**
- **削除されたメッセージを管理する**

[Image: [一括送信者分析情報] ページの送信者の詳細テーブルからの送信者の詳細ポップアップ。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-policies-asf-settings-about"} -->
## スパム対策ポリシーの ASF 設定 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about
- Service: defender-office-365
- Article date: 2026-08-03
- Summary: アンチスパムポリシーのAdvanced Spam Filter(ASF)設定では、スパムに共通する特性に基づいてメッセージをスパムとしてマークします。 各ASF設定が何をするのかを学びましょう。

クラウド メールボックスを持つすべての組織で、スパム対策ポリシーの高度なスパム フィルター (ASF) 設定を使用すると、管理者は特定のメッセージ プロパティに基づいてメッセージをスパムとしてマークできます。 ASF は、一般的にスパムに見られるので、これらのプロパティを特にターゲットとします。 プロパティに応じて、ASF 検出によってメッセージが **[迷惑メール]** または [ **信頼度の高いスパム**] としてマークされます。

注:

1 つ以上の ASF 設定を有効にすることは、スパム フィルタリングに対する積極的なアプローチです。 ASF によってフィルター処理されたメッセージを誤検知として Microsoft に報告することはできません。 ASF によってフィルター処理されたメッセージは、次の方法で識別できます。

- スパムからの定期的な検疫通知と信頼度の高いスパム フィルター判定。
- 検疫中にフィルター処理されたメッセージが存在する。
- この記事で説明するように、メッセージに追加される特定の `X-CustomSpam:` X ヘッダー フィールド。

ASF は、メッセージが Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) によって処理された`X-CustomSpam:`、 X ヘッダー フィールドをメッセージに追加します。そのため、メール フロー ルールを使用して、ASF によってフィルター処理されたメッセージを識別して処理することはできません。 メールボックスの [受信トレイ ルール](https://support.microsoft.com/office/8400435c-f14e-4272-9004-1548bb1848f2) を使用して、メッセージの配信に影響を与えることができます。

以降のセクションでは、Microsoft Defender ポータルおよび [powerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) ([New-HostedContentFilterPolicy および Set-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedcontentfilterpolicy)) Exchange Online でスパム対策ポリシーで使用できる ASF の設定とオプションについて説明します。

詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。 ASF 誤検知のトラブルシューティングについては、「誤検知の [原因となる ASF 設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting#asf-settings-that-cause-false-positives)」を参照してください。

ヒント

ASF 設定は[、Standardまたは厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では有効になっていません。そのため、既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーでのみ ASF 設定を構成できます。 脅威ポリシーの使用の詳細については、「脅威 [ポリシー戦略の決定](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#determine-your-threat-policy-strategy)」を参照してください。

### ASF 設定を有効、無効、またはテストする

ASF 設定ごとに、スパム対策ポリシーで次のオプションを使用できます。

- **オン**: ASF は、対応する X ヘッダー フィールドをメッセージに追加します。

    - スパムスコアを上げる設定では、メッセージが**スパム**としてマークされる可能性が高まります。
    - [ 迷惑メールとしてマークする] 設定の場合、メッセージは **[迷惑メール]** または [ **信頼度の高いスパム**] としてマークされます。
- **オフ**: ASF 設定が無効になっています。 この値が既定値です。
- **テスト**:ASF設定はテストモードです。 メッセージの動作は、 **テスト モード** (*TestModeAction*) の値によって決まります。

    - **なし**: メッセージ配信は ASF 検出の影響を受けません。 メッセージは引き続き、他の種類のフィルター処理とルールの対象となります。
    - **既定の X ヘッダー テキストの追加** (*AddXHeader*): `X-CustomSpam: This message was filtered by the custom spam filter option` X ヘッダー値がメッセージに追加されます。 この値は、受信トレイ ルール (メール フロー ルールではなく) で使用して、メッセージの配信に影響を与えることができます。
    - **Bcc メッセージの送信** (*BccMessage*): 指定されたメール アドレス (PowerShell の *TestModeBccToRecipients* パラメーター値) がメッセージの Bcc フィールドに追加され、メッセージは追加の Bcc 受信者に配信されます。 Microsoft Defender ポータルでは、複数のメール アドレスをセミコロン (;)で区切ります。 PowerShell では、複数のメール アドレスをコンマで区切ります。

    テスト モードは、次の ASF 設定では使用できません。

    - **条件付き送信者 ID フィルタリング: ハード フェイル** (*MarkAsSpamFromAddressAuthFail*)
    - **NDR バックキャッター** (*MarkAsSpamNdrBackscatter*)
    - **SPF レコード: ハード 失敗** (*MarkAsSpamSpfRecordHardFail*)

    同じテスト モード アクションが、[*テスト*] に設定**されているすべての** ASF 設定に適用されます。 ASF 設定ごとに異なるテスト モード アクションを構成することはできません。

### スパム スコアの設定を増やす

以下の **「スパムスコアを上げる** ASF設定」では、一致するメッセージをスパムとしてマークし、アンチスパムポリシーで対応するアクションを適用します。ただし、別の検出でより高い優先度の判定が出た場合は別です。

| スパム対策ポリシー設定 | 説明 | X ヘッダーの追加 |
| --- | --- | --- |
| **リモート Web サイトへの画像リンク** (*IncreaseScoreWithImageLinks*) | リモート サイトへの HTML タグ リンク `<Img>` 含むメッセージ (http を使用するなど) は、スパムとしてマークされます。 | `X-CustomSpam: Image links to remote sites` |
| **URL の数値 IP アドレス** (*IncreaseScoreWithNumericIps*) | 数値ベースの URL (通常は IP アドレス) を含むメッセージは、スパムとしてマークされます。 | `X-CustomSpam: Numeric IP in URL` |
| **他のポートへの URL リダイレクト** (*IncreaseScoreWithRedirectToOtherPort*) | 80 (HTTP)、8080 (代替 HTTP)、または 443 (HTTPS) 以外の TCP ポートにリダイレクトするハイパーリンクを含むメッセージは、スパムとしてマークされます。 | `X-CustomSpam: URL redirect to other port` |
| **.biz または .info Web サイトへのリンク** (*IncreaseScoreWithBizOrInfoUrls*) | メッセージ本文に `.biz` または `.info` リンクを含むメッセージは、スパムとしてマークされます。 `contoso.info.com`(`.biz`や`.info`がトップレベルのドメインでない場合)などのURLも一致します。 | `X-CustomSpam: URL to .biz or .info websites` |

### スパム設定としてマークする

以下は、**高信頼度スパム**フィルターの判定と対応するアンチスパムポリシーの対応で検出されたメッセージ**をSPAM** ASF設定としてマークします。

| スパム対策ポリシー設定 | 説明 | X ヘッダーの追加 |
| --- | --- | --- |
| **空のメッセージ** (*MarkAsSpamEmptyMessages*) | 件名がなく、メッセージ本文にコンテンツがなく、添付ファイルが信頼度の高いスパムとしてマークされていないメッセージ。 | `X-CustomSpam: Empty Message` |
| **HTML の埋め込みタグ** (*MarkAsSpamEmbedTagsInHtml*) | `<embed>` HTML タグを含むメッセージは、信頼度の高いスパムとしてマークされます。  このタグを使用すると、HTML ドキュメント (サウンド、ビデオ、画像など) にさまざまな種類のドキュメントを埋め込めます。 | `X-CustomSpam: Embed tag in html` |
| **HTML の JavaScript または VBScript** (*MarkAsSpamJavaScriptInHtml*) | HTML で JavaScript または Visual Basic Script Edition を使用するメッセージは、信頼度の高いスパムとしてマークされます。  これらのスクリプト言語は、特定のアクションを自動的に実行するために電子メール メッセージで使用されます。 | `X-CustomSpam: Javascript or VBscript tags in HTML` |
| **HTML のフォーム タグ** (*MarkAsSpamFormTagsInHtml*) | `<form>` HTML タグを含むメッセージは、信頼度の高いスパムとしてマークされます。  このタグは、Web サイト フォームの作成に使用されます。 広告メールには、受信者から情報を要求するために、このタグが含まれていることがよくあります。 | `X-CustomSpam: Form tag in html` |
| **HTML のフレームタグまたは iframe タグ** (*MarkAsSpamFramesInHtml*) | `<frame>`または`<iframe>` HTML タグを含むメッセージは、信頼度の高いスパムとしてマークされます。  これらのタグは、テキストまたはグラフィックを表示するためのページの書式を設定するために電子メール メッセージで使用されます。 | `X-CustomSpam: IFRAME or FRAME in HTML` |
| **HTML の Web バグ** (*MarkAsSpamWebBugsInHtml*) | *Web バグ* (*Web ビーコン*とも呼ばれます) は、受信者がメッセージを読むかどうかを決定するグラフィック要素 (多くの場合、1 ピクセルずつ小さい) です。  Web バグを含むメッセージは、信頼度の高いスパムとしてマークされます。  正当なニュースレターでは Web バグが使用される可能性がありますが、多くの場合、プライバシーの侵害と見なされます。 | `X-CustomSpam: Web bug` |
| **HTML のオブジェクト タグ** (*MarkAsSpamObjectTagsInHtml*) | `<object>` HTML タグを含むメッセージは、信頼度の高いスパムとしてマークされます。  このタグを使用すると、プラグインまたはアプリケーションを HTML ウィンドウで実行できます。 | `X-CustomSpam: Object tag in html` |
| **機密性の高い単語** (*MarkAsSpamSensitiveWordList*) | Microsoft では、不快なメッセージに関連付けられている動的で編集可能でない単語の一覧を保持しています。  件名またはメッセージ本文の機密性の高い単語リストの単語を含むメッセージは、高信頼度スパムとしてマークされます。 | `X-CustomSpam: Sensitive word in subject/body` |
| **SPF レコード: ハード 失敗** (*MarkAsSpamSpfRecordHardFail*) | 送信元のメールドメインのDNSの送信者ポリシーフレームワーク(SPF)レコードで指定されていないIPアドレスから送信されたメッセージは、高信頼スパムとしてマークされます。  この設定ではテスト モードを使用できません。 | `X-CustomSpam: SPF Record Fail` |

以下は、**スパム**フィルターの判定とアンチスパムポリシーに対応する対応を施す「検出されたメッセージ**としてASF設定としてマーク**してください」です。

| スパム対策ポリシー設定 | 説明 | X ヘッダーの追加 |
| --- | --- | --- |
| **送信者 ID フィルター処理のハード失敗** (*MarkAsSpamFromAddressAuthFail*) | 条件付き送信者 ID チェックがハードに失敗したメッセージは、スパムとしてマークされます。  この設定では、SPF チェックと Sender ID チェックを組み合わせて、偽造された送信者を含むメッセージ ヘッダーから保護します。  この設定ではテスト モードを使用できません。 | `X-CustomSpam: SPF From Record Fail` |
| **バックスキャッター** (*MarkAsSpamNdrBackscatter*) | *Backscatter* は、メール メッセージ内の偽造された送信者によって発生する役に立たない配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) です。 詳細については、「 [Backscatter メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-backscatter-about)」を参照してください。  正当な NDR が配信され、バックキャッターがスパムとしてマークされているため、次の環境でこの設定を構成する必要はありません。 <br>- Exchange Online メールボックスを持つ Microsoft 365 組織。<br>- Microsoft 365 経由で *送信* メールをルーティングするオンプレミスのメール組織。<br><br> オンプレミスのメールボックスへの受信メールを保護する Microsoft 365 環境では、この設定をオンまたはオフにすると、次の結果が得られます。 <br>- **オン**: 正当な NDR が配信され、バックキャッターがスパムとしてマークされます。<br>- **オフ**: 正当な NDR とバックスキャッターは、通常のスパム フィルター処理を実行します。 ほとんどの正当な NDR は、元のメッセージ送信者に配信されます。 一部のバックスキャッターがスパムとしてマークされているわけではありません。 定義上、バックキャッターは、元の送信者ではなく、スプーフィングされた送信者にのみ配信できます。<br><br> この設定ではテスト モードを使用できません。 | `X-CustomSpam: Backscatter NDR` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-policies-configure"} -->
## スパム フィルター ポリシーの構成 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、Microsoft 365 でスパム対策ポリシーを表示、作成、変更、削除する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、受信メール メッセージはスパムから自動的に保護されます。 Microsoft 365 は、スパムに対するorganizationの全体的な防御の一環として、スパム対策ポリシー (スパム フィルター ポリシーまたはコンテンツ フィルター ポリシーとも呼ばれます) を使用します。 詳細については、「[スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)」を参照してください。

既定のスパム対策ポリシーは、organization内のすべての受信者に自動的に適用されます。 細分性を高めるために、特定のユーザー、グループ、またはドメインに適用されるカスタムスパム対策ポリシーを作成することもできます。

ヒント

カスタムスパム対策ポリシーを作成して管理する代わりに、通常、すべてのユーザーをオンにして、Standardや厳格な事前設定されたセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

Office 365のMicrosoft Defenderでの脅威保護のしくみについては、「Office 365の[Microsoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。

スパム対策ポリシーは、Microsoft Defender ポータルまたは [powerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で構成できます。

ヒント

この記事と併せて「[セキュリティ アナライザーのセットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268522)」を参照して、ベスト プラクティスを確認し、防御を強化し、コンプライアンスを強化し、自信を持ってサイバーセキュリティ環境をナビゲートする方法について学習できます。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268615)」にアクセスできます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[スパム対策ポリシー]** ページに直接移動するには、https://security.microsoft.com/antispam を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)**(メールとコラボレーション**の下にある **Defender for Office 365** アクセス許可と **Exchange Online アクセス許可**の両方のトグルが **[アクティブ]** である場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、[Microsoft Purview ポータル](https://purview.microsoft.com)、[Exchange 管理センター](https://admin.exchange.microsoft.com)、または Defender ポータル外のその他のエクスペリエンスには適用されません): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの追加、変更、削除*: **組織管理**、または**セキュリティ管理者**の役割グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**閲覧のみの組織管理**の役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- スパム対策ポリシーの推奨設定については、「 [スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)設定」を参照してください。

    ヒント

    既定またはカスタムのスパム対策ポリシーの設定は、受信者が[Standardまたは厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合は無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
- スパム フィルター処理を完全にオフにすることはできませんが、Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を使用して、受信メッセージのほとんどのスパム フィルター処理をバイパスできます。 たとえば、Microsoft 365 に配信する前に、Microsoft 以外の保護サービスまたはデバイスを介してメールをルーティングする場合などです。 詳細については、「[メール フロー ルールを使用して、メッセージの Spam Confidence Level (SCL) を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)」を参照してください。

    - 信頼度の高いフィッシング メッセージは、引き続きフィルター処理されます。 Microsoft 365 の他のフィルターは影響を受けません (たとえば、メッセージは常にマルウェアをスキャンします)。
    - SecOps メールボックスまたはフィッシングシ ミュレーションのスパム フィルター処理をバイパスする必要がある場合は、メール フロー ルールを使用しないでください。 詳細については、「 [Microsoft 以外のフィッシング シミュレーションをユーザーに配信し、フィルター処理されていないメッセージを SecOps メールボックスに配信する」](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)を参照してください。
- *検疫通知*は、検疫ポリシーで、スパム対策ポリシーに構成されていたエンドユーザー向けスパム通知に置き換わります。 検疫通知には、サポートされているすべての保護機能 (スパム対策ポリシーおよびフィッシング対策ポリシーの判定だけでなく) の検疫済みメッセージに関する情報が含まれます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

### Microsoft Defender ポータルを使用してスパム対策ポリシーを作成する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。
2. [**スパム対策ポリシー**] ページで、[**作成ポリシー**] を選択し、ドロップダウン リストから [**受信**] を選択して、新しいスパム対策ポリシー ウィザードを開始します。
3. **［ポリシーの名前を設定する］** ページで、以下の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    [ **ポリシーに名前** を付けます] ページが完了したら、[ **次へ**] を選択します。
4. **ユーザー、グループ、およびドメイン**ページで、ポリシーを適用する内部の受信者を特定します (受信者条件)。

    - **ユーザー**: 指定したメールボックス、メール ユーザー、またはメールが有効なパブリック フォルダー。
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
    - **これらのユーザー、グループ、およびドメインを除外する**: ポリシーが適用される内部の受信者に関する例外 (受信者の例外) を追加するには、このオプションを選択して例外を構成します。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

    **[ユーザー]、[グループ]、[ドメイン]** ページが完了したら、**[次へ]** を選択します。
5. **一括メールしきい値 & スパムのプロパティ** ページで、次の設定を行います。

    - **バルク メールのしきい値** セクション: スライダーでは、次のページで構成する **一括苦情レベル (BCL) を満たすか超える** スパム フィルターの判定に対して、指定したアクションをトリガーするために、メッセージが満たすか超える必要がある一括苦情レベル (BCL) を指定します。 値が大きければ大きいほど、そのメッセージの信頼度は低い (迷惑メールである可能性が高い) ことを示します。 BCL の詳細については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。
    - **[スパムのプロパティ** ] セクション:

        - **スパム スコアを上げる**、**スパムとしてマーク**^\*^、**テスト モード**: 既定で、高度なスパム フィルター (ASF) の設定はオフになっています。

            これらの設定の詳細については、「 [スパム対策ポリシーの高度なスパム フィルター (ASF) 設定」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。

            ^\*^**[特定の言語が含まれています]** と **[From these countries]\(これらの国から**\) の設定は ASF の一部ではありません。
        - **特定の言語が含まれています**:ドロップダウン リストから **[オン]** または **[オフ** ] を選択します。 オンにした場合は、ボックスが表示されます。 ボックスで、言語の名前の入力を始めます。 サポートされている言語のフィルター処理された一覧が表示されます。 探している言語が見つかったら、それを選択します。 必要な回数だけこの手順を繰り返します。 既存の値を削除するには、値の横にある  を選択します。
        - **これらの国から**: ドロップダウン リストから **[オン** ] または **[オフ** ] を選択します。 オンにした場合は、ボックスが表示されます。 ボックスに国/地域の名前を入力します。 サポートされている国/地域のフィルター処理された一覧が表示されます。 探している国/地域が見つかると、それを選択します。 必要な回数だけこの手順を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

        **一括メールのしきい値 & スパムのプロパティ** ページでの設定が完了したら、**次へ** を選択します。
6. **[アクション]** ページで、次の設定を構成します。

    - **[メッセージ アクション** ] セクション: スパム フィルターの判定に基づいてメッセージに対して実行するアクションを確認または選択します。

        - **スパム**
        - **高い信頼度の迷惑メール**
        - **フィッシング**
        - **高確度のフィッシング**
        - **一括準拠レベル (BCL) を達成または上回った**

        スパム フィルター判定に使用できるアクションについては、「 [スパム対策ポリシーのアクション」で説明されています](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#actions-in-anti-spam-policies)。

        ヒント

        スパム フィルター判定で既定でメッセージが検疫される場合 (ページにアクセスしたときに**検疫メッセージ** が既に選択されている)、[ **検疫ポリシーの選択** ] ボックスに既定の検疫ポリシー名が表示されます。 スパム フィルター判定のアクションを *[検疫メッセージ]* に**変更**した場合、既定では [**検疫ポリシーの選択**] ボックスは空白になります。 空白の値は、その判定の既定の検疫ポリシーが使用されることを意味します。 後でスパム対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。 スパム フィルター判定に既定で使用される検疫ポリシーの詳細については、「 [スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

        **信頼度の高いフィッシングの**場合、**メッセージを迷惑メール Email フォルダーに移動**するアクションは実質的に非推奨です。 [**迷惑メール Email フォルダーにメッセージを移動**する] アクションを選択できる場合がありますが、信頼度の高いフィッシング メッセージは常に検疫されます (**検疫メッセージ**の選択と同じです)。

        検疫ポリシーの構成方法に関係なく、受信者は信頼度の高いフィッシングとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、信頼度の高いフィッシングとして検疫されたメッセージのリリースのみを *要求* できます。
    - **一括移動を有効にする** (現在プレビュー): トグルを **On** にスライドすると、サポートされているバージョンの Outlook ですべてのバルク メールが **Bulk** としてタグ付けされ、**バルク メールのしきい値** を下回るバルク メールはメールボックスの **プロモーション** フォルダーに配信されます。 詳細については、「 [BCL しきい値の下の一括メールをプロモーション フォルダーに配信する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about#deliver-bulk-mail-below-the-bcl-threshold-to-the-promotions-folder)」を参照してください。
    - **アクションを実行する組織内メッセージ**: スパム フィルター処理と対応する判定アクションを内部メッセージ (organization内のユーザー間で送信されるメッセージ) に適用するかどうかを制御します。 使用できる値は次のとおりです:

        - **既定値**: 既定値。 この値は、[ **信頼度の高いフィッシング メッセージ**] を選択する場合と同じです。
        - **なし**
        - **信頼度の高いフィッシング メッセージ**
        - **フィッシングと信頼度の高いフィッシング メッセージ**
        - **すべてのフィッシングと信頼度の高いスパム メッセージ**
        - **すべてのフィッシングおよびスパム メッセージ**
    - **スパムを指定した日数隔離しておく**: スパム対策フィルター判定のアクションとして **[メッセージを検疫]** を選択した場合に、メッセージを検疫に保持する期間を指定します。 期間の有効期限が切れると、メッセージは削除され、回復できません。 有効な値は 1 日から 30 日です。 既定値は 15 日です。

        ヒント

        この設定では、**フィッシング対策** ポリシーによって検疫されたメッセージが保持される期間も制御します。 詳細については、「 [検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)」を参照してください。
    - **この X-ヘッダー テキストを追加する**: このボックスは、**[X-ヘッダーの追加]** を、スパム対策フィルター判定のアクションとして選択した場合にのみ必要で、選択可能になります。 指定された値は、新しいヘッダー フィールドの *名前* です。 ヘッダー フィールドの*値*は常に `This message appears to be spam` です。

        最大の長さは 255 文字で、値にスペースやコロン (:) を含めることはできません。

        たとえば、 `X-This-is-my-custom-header`値を入力すると、新しい X ヘッダーは次のようになります。 `X-This-is-my-custom-header: This message appears to be spam.`

        スペースまたはコロン (:) を含む値を入力した場合、入力した値は無視され、既定の X-ヘッダー (`X-This-Is-Spam: This message appears to be spam.`) がメッセージに追加されます。
    - **件名行の先頭にこのテキストを追加する**: このボックスは、**[件名行の先頭にテキストを追加する]** を、スパム対策フィルター判定のアクションとして選択した場合にのみ必要で、選択可能になります。 メッセージの件名行の先頭に追加するテキストを入力します。
    - **このメール アドレスにリダイレクトする**: このボックスは、**[メール アドレスにリダイレクトする]** を、スパム対策フィルター判定のアクションとして選択した場合にのみ必要で、選択可能になります。 メッセージの配信先のメール アドレスを入力します。 複数の値をセミコロン (;) で区切って入力できます。
    - **[安全のヒント**] セクション: 既定では**、[安全のヒントを有効にする**]: が選択されていますが、[チェック] ボックスをオフにすることで安全ヒントを無効にできます。
    - **ゼロ時間自動パージ (ZAP)** セクション:

        - **0 時間自動消去 (ZAP) を有効にする**: ZAP は、クラウド メールボックスに配信されたメッセージを検出してアクションを実行します。 ZAP は既定でオンになっています。 ZAP がオンの場合は、次の設定を使用できます。
            - **フィッシング メッセージに対して ZAP を有効にする**: 既定では、ZAP はフィッシング検出に対して有効になっていますが、[チェック] ボックスをオフにして無効にすることができます。 詳細については、以下を参照してください:
                - [フィッシング用のゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-phishing)
                - [高信頼度フィッシング向けのゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-high-confidence-phishing)
            - **スパム メッセージに対して ZAP を有効にする**: 既定では、ZAP はスパム検出に対して有効になっていますが、[チェック] ボックスをオフにして無効にすることができます。 詳細については、 [スパムの 0 時間自動消去 (ZAP) に関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-spam)。

    **[アクション]** ページが完了したら、**[次へ]** を選択します。
7. [ **許可 & ブロック] リスト** ページで、スパム フィルター処理をスキップできるメール アドレスまたは電子メール ドメインでメッセージ送信者を構成できます。

    **[許可]** セクションでは、許可された送信者と許可されたドメインを構成できます。 **[ブロック]** セクションでは、ブロックされた送信者とブロックされたドメインを追加できます。

    これらのリストの上限は約 1,000 エントリですが、Defender ポータルには 30 個のエントリのみを入力できます。 Exchange Online PowerShell を使用して、30 を超えるエントリを追加します。

    重要

    [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)は、ほとんどの場合、これらのリストに置き換えられました。 重要な情報については、「 [スパム対策ポリシーでリストを許可およびブロックする](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#allow-and-block-lists-in-anti-spam-policies)」を参照してください。

    どのリストにもエントリを追加する手順は同じです。

    1. 構成するリストのリンクを選択します。

        - **許可された**&gt;**送信者**: **(nn) 件の送信者を管理** を選択します。
        - **許可された**&gt;**ドメイン**: **ドメインを許可** を選択します。
        - **ブロックされた**&gt;**送信者**: **(nn) 件の送信者を管理** を選択します。
        - **ブロックされた**&gt;**ドメイン**: **ドメインをブロック** を選択します。
    2. 開いたポップアップで、次の手順を実行します。

        1. [ **送信者の追加]** または **[ドメインの追加] を選択します**。
        2. 開いた [ **送信者の追加]** または [ **ドメインの追加]** ポップアップで、[ **送信者] ボックス** に送信者のメール アドレスを入力するか、[ **ドメイン** ] ボックスにドメインを入力します。 入力している間、ボックスの下に値が表示されます。 値の入力が完了したら、ボックスの下にある値を選択します。
        3. 必要な回数だけ前の手順を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

        [ **送信者の追加]** または [ **ドメインの追加]** ポップアップが完了したら、[ **送信者の追加** ] または [ **ドメインの追加]** を選択します。

        最初のポップアップに戻ると、追加した送信者またはドメインが一覧表示されます。

        エントリの一覧を標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact list**] を選択します。

        [ **検索** ] ボックスを使用して、ポップアップ上のエントリを検索します。

        エントリを追加するには、**[送信者の追加]** または **[ドメインの追加]** を選択し、前の手順を繰り返します。

        エントリを削除するには、次のいずれかの手順を実行します。

        - 送信者またはドメインの値の横にある空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
        - 列ヘッダーの横の空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

        フライアウトでの操作が完了したら、**完了** を選択して **許可 & ブロック リスト** ページに戻ります。

    **[ブロック & 許可] リスト** ページが終了したら、[**次へ**] を選択します。
8. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー**] ページが完了したら、[**作成**] を選択します。
9. [ **新しいスパム対策ポリシーが作成されました** ] ページで、リンクを選択してポリシーを表示したり、スパム対策ポリシーを表示したり、スパム対策ポリシーの詳細を確認したりできます。

    [ **新しいスパム対策ポリシーが作成** されました] ページが完了したら、[完了] を選択 **します**。

    **[スパム対策ポリシー**] ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用してスパム対策ポリシーの詳細を表示する

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。

[ **スパム対策ポリシー** ] ページで、ポリシーの一覧に次のプロパティが表示されます。

- **名前**
- **状態**: 値は次のとおりです。
    - 既定のスパム対策ポリシー (スパム**対策受信ポリシー (既定値) など)** では**常にオン**になります。
    - 他のスパム対策ポリシーの場合は、**[オン]** または **[オフ]**。
- **優先度**: 詳細については、「カスタマイズできるスパム対策ポリシーの優先順位を設定する 」セクションを参照してください。
- **種類**: スパム対策ポリシーの次のいずれかの値。
    - **保護テンプレート**。Standard および Strict の [プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) に関連付けられているスパム対策ポリシー用。
    - **カスタムスパム対策ポリシー**
    - 既定のスパム対策ポリシー (スパム **対策受信ポリシー (既定値) など) の**場合は空白です。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定のポリシーを見つけます。

名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、スパム対策ポリシーを選択して、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを残さずに他のスパム対策ポリシーの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

### Microsoft Defender ポータルを使用してスパム対策ポリシーに対するアクションを実行する

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。

[**スパム対策ポリシー**] ページで、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、一覧からスパム対策ポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

- 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
- **有効にする**、または**無効にする** (カスタム ポリシーのみ)
- **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
- **ポリシーを削除する** (カスタム ポリシーのみ)

[Image: カスタムスパム対策ポリシーの詳細ポップアップ。]

これらのアクションについては、 スパム対策ポリシーの変更、 スパム対策ポリシーの有効化または無効化、 カスタムスパム対策ポリシーの優先順位の設定、 およびカスタムスパム対策ポリシーの削除に関するページを参照してください。

#### Microsoft Defender ポータルを使用してスパム対策ポリシーを変更する

既定のスパム対策ポリシーまたはカスタム ポリシーを選択した後、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックすると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「 スパム対策ポリシーの作成」を参照してください。

既定のポリシーでは、ポリシー名を変更できず、受信者フィルターの設定もありません (ポリシーはすべての受信者に適用されます)。 ただし、ポリシー内のその他すべての設定は変更可能です。

事前設定されたセキュリティ ポリシーに関連付けられている **Standard プリセット セキュリティ ポリシー**と**厳密なプリセット セキュリティ ポリシー**という名前のスパム対策[ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)の場合、詳細ポップアップのポリシー設定を変更することはできません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーの詳細ポップアップの [**一括メールのしきい値 & スパムのプロパティ**] セクションの下部にある [迷惑メールのしきい値**とプロパティの編集**] を選択した場合、[**一括メールのしきい値**] セクションには一括送信者の分析情報が含まれます。

一括送信者の分析情報では、スパム対策ポリシーの現在の BCL しきい値で大量のメールが一括として識別され、BCL しきい値の変更に基づいて、特定された一括メールと許可された一括メールがシミュレートされます。

詳細については、[Microsoft Defender ポータルの一括送信者分析情報に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight#open-the-bulk-senders-insight-in-the-microsoft-defender-portal)参照してください。

#### Microsoft Defender ポータルを使用してスパム対策ポリシーを有効または無効にする

既定のスパム対策ポリシー (常に有効) を無効にすることはできません。

Standardおよび厳密な事前設定されたセキュリティ ポリシーに関連付けられているスパム対策ポリシーを有効または無効にすることはできません。  の https://security.microsoft.com/presetSecurityPolicies ページで、既定の標準または厳格セキュリティ ポリシーを、有効または無効にします。

有効なカスタムスパム対策ポリシー (**[状態]** の値は **[オン**]) を選択した後、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックし、ポリシーの詳細ポップアップの上部にある [**無効にする**] を選択します。

無効になっているカスタムスパム対策ポリシー (**[状態]** の値が **[オフ**]) を選択した後、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックし、ポリシーの詳細ポップアップの上部にある [**[オン]** を選択します。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

[**スパム対策ポリシー**] ページで、ポリシーの **[状態]** の値が **[オン] または [** **オフ]** になりました。

#### Microsoft Defender ポータルを使用して、カスタムスパム対策ポリシーの優先順位を設定する

スパム対策ポリシーは、[ **スパム対策ポリシー** ] ページに表示される順序で処理されます。

- Strict プリセット セキュリティ ポリシーに関連付けられている **Strict Preset Security Policy** という名前のスパム対策ポリシーは、常に最初に適用されます (Strict プリセット セキュリティ ポリシーが [ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- **Standardプリセットセキュリティポリシーに関連付けられているStandardプリセットセキュリティポリシー**という名前のスパム対策ポリシーは、常に次に適用されます(Standardプリセットセキュリティポリシーが有効になっている場合)。
- カスタムスパム対策ポリシーは、次に優先順位で適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいスパム対策ポリシーが作成され、優先度は既存のカスタムスパム対策ポリシーよりも低くなります (最初は 0、次は 1 など)。
    - 2 つのスパム対策ポリシーに同じ優先度の値を設定することはできません。
- 既定のスパム対策ポリシーの優先度は常に **[最低]** であり、変更することはできません。

最初のポリシー (その受信者の優先度が最も高いポリシー) が適用されると、受信者のスパム対策保護が停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムスパム対策ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先順位を増減できます。

- [**スパム対策**ポリシー] ページの **[優先度**] 値**が 0** のカスタム ポリシーには、詳細ポップアップの上部に **Decrease priority** アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

[ **スパム対策ポリシー** ] ページに戻ると、一覧のポリシーの順序が更新された **[優先度** ] の値と一致します。

#### Microsoft Defender ポータルを使用してカスタムスパム対策ポリシーを削除する

既定のスパム対策ポリシー、または **preset security policies** に関連付けられている **Standard Preset Security Policy** および [Strict Preset Security Policy](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前のスパム対策ポリシーは削除できません。

Warning

カスタムスパム対策ポリシーを削除すると、ポリシー一覧から完全に削除されます。 続行する前に、ポリシーが不要であることを確認します。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックしてカスタムスパム対策ポリシーを選択した後、ポップアップの上部にある [**削除ポリシー**] を選択し、表示される警告ダイアログで [**はい**] を選択します。

[ **スパム対策ポリシー** ] ページでは、削除されたポリシーは一覧に表示されなくなります。

### PowerShell を使用してスパム対策ポリシーを構成する

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、スパム対策ポリシーの基本的な要素は次のとおりです。

- **スパム フィルター ポリシー**: 有効または無効にするスパム保護、それらの保護に適用するアクション、およびその他のオプションを指定します。
- **スパム フィルター規則**: 関連付けられているスパム フィルター ポリシーの優先度フィルターと受信者フィルター (ポリシーが適用されるユーザー) を指定します。

これらの 2 つの要素の違いは、Microsoft Defender ポータルでスパム対策ポリシーを管理する場合には明らかではありません。

- Defender ポータルでポリシーを作成すると、実際には、両方に同じ名前を使用して、スパム フィルター ルールと関連付けられているスパム フィルター ポリシーが同時に作成されます。
- Defender ポータルでポリシーを変更すると、名前、優先度、有効または無効、受信者フィルターに関連する設定によってスパム フィルタールールが変更されます。 他のすべての設定は、関連付けられているスパム フィルター ポリシーを変更します。
- Defender ポータルでポリシーを削除すると、スパム フィルター ルールと関連付けられているスパム フィルター ポリシーが同時に削除されます。

PowerShell では、スパム フィルター ポリシーとスパム フィルター 規則の違いが明らかです。 スパム フィルター ポリシーは **、\*-HostedContentFilterPolicy** コマンドレットを使用して管理し、 **\*-HostedContentFilterRule** コマンドレットを使用してスパム フィルター規則を管理します。

- PowerShell では、最初にスパム フィルター ポリシーを作成してから、スパム フィルター ルールを作成します。これにより、ルールが適用される関連付けられているポリシーが識別されます。
- PowerShell では、スパム フィルター ポリシーとスパム フィルター ルールの設定は別々に変更します。
- PowerShell からスパム フィルター ポリシーを削除しても、対応しているスパム フィルター ルールは自動で削除されず、逆もまた同様です。

PowerShell でのみ使用できる重要な設定の 1 つが、既定では  である `On` パラメーターです。 この設定の効果については、「 スパム対策ポリシーの作成」を参照してください。

#### PowerShell を使用して迷惑メール対策ポリシーを作成する

PowerShell では、2 段階の手順で迷惑メール対策ポリシーを作成します。

1. スパム フィルター ポリシーを作成する。
2. スパム フィルター ルールの適用先とするスパム フィルター ポリシーを指定するルールを作成する。

注:

- 新しいスパム フィルター ルールを作成して、既存の関連付けされていないスパム フィルター ポリシーをそれに割り当てることができます。 1 つのスパム フィルター ルールを複数のスパム フィルター ポリシーに関連付けることはできません。
- ポリシーを作成するまで、Microsoft Defender ポータルで使用できない PowerShell の新しいスパム フィルター ポリシーに対して、次の設定を構成できます。
    - 新しいポリシーを無効な状態で作成します（*New-HostedContentFilterRule* コマンドレットの `$false`）。
    - 作成時にポリシーの優先度を設定する (*New-HostedContentFilterRule* コマンドレットで &lt;**&gt;Number** を指定)。
- PowerShell で作成した新しいスパム フィルター ポリシーは、スパム フィルター 規則にポリシーを割り当てるまで、Microsoft Defender ポータルには表示されません。

##### 手順 1: PowerShell を使用してスパム フィルター ポリシーを構成する

スパム フィルター ポリシーを作成するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
New-HostedContentFilterPolicy -Name "<PolicyName>" [-AdminDisplayName "<Comments>"] <Additional Settings>
```

この例では、次のような設定で Contoso Executives という名前のスパム フィルター ポリシーを作成します。

- スパム フィルター判定がスパムまたは高確度迷惑メールである場合に、メッセージを検疫し、検疫済みメッセージには既定の検疫ポリシーを使用します (*SpamQuarantineTag* または *HighConfidenceSpamQuarantineTag* パラメーターは使用していません)。
- BCL 7、8、または 9 で、「バルク メール」スパム対策フィルター判定のアクションがトリガーされます。

```PowerShell
New-HostedContentFilterPolicy -Name "Contoso Executives" -HighConfidenceSpamAction Quarantine -SpamAction Quarantine -BulkThreshold 6
```

構文とパラメーターの詳細については、「[New-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedcontentfilterpolicy)」を参照してください。

ヒント

スパム対策フィルター ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用して、スパム対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-spam-policies-in-powershell)」を参照してください。

##### 手順 2: PowerShell を使用してスパム フィルター ルールを作成する

スパム フィルター規則を作成するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
New-HostedContentFilterRule -Name "<RuleName>" -HostedContentFilterPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"]
```

この例では、次に示す設定で Contoso Executives という新しいスパム フィルター ルールを作成します。

- Contoso Executives という名前のスパム フィルター ポリシーがルールに関連付けられています。
- ルールは Contoso Executives Group という名前のグループのメンバーに適用されます。

```PowerShell
New-HostedContentFilterRule -Name "Contoso Executives" -HostedContentFilterPolicy "Contoso Executives" -SentToMemberOf "Contoso Executives Group"
```

構文とパラメーターの詳細については、「[New-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedcontentfilterrule)」を参照してください。

#### PowerShell を使用してスパム フィルター ポリシーを表示する

すべてのスパム フィルター ポリシーの概要一覧を返すには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次のコマンドを実行します。

```PowerShell
Get-HostedContentFilterPolicy
```

特定のスパム フィルター ポリシーに関する詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-HostedContentFilterPolicy -Identity "<PolicyName>" | Format-List [<Specific properties to view>]
```

この例では、Executives というスパム フィルター ポリシーのすべてのプロパティの値を戻します。

```PowerShell
Get-HostedContentFilterPolicy -Identity "Executives" | Format-List
```

構文とパラメーターの詳細については、「[Get-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-hostedcontentfilterpolicy)」を参照してください。

#### PowerShell を使用してスパム フィルター ルールを表示する

既存のスパム フィルター規則を表示するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
Get-HostedContentFilterRule [-Identity "<RuleIdentity>] [-State <Enabled | Disabled]
```

すべてのスパム フィルター ルールの要約リストを返すには、次のコマンドを実行します。

```PowerShell
Get-HostedContentFilterRule
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```PowerShell
Get-HostedContentFilterRule -State Disabled
```

```PowerShell
Get-HostedContentFilterRule -State Enabled
```

特定のスパム フィルター ルールの詳細情報を返すには、次の構文を使用します。

```PowerShell
Get-HostedContentFilterRule -Identity "<RuleName>" | Format-List [<Specific properties to view>]
```

この例では、Contoso Executives というスパム フィルター ルールのすべてのプロパティの値を返します。

```PowerShell
Get-HostedContentFilterRule -Identity "Contoso Executives" | Format-List
```

構文とパラメーターの詳細については、「[Get-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-hostedcontentfilterrule)」を参照してください。

#### PowerShell を使用してスパム フィルター ポリシーを変更する

次の項目以外は、「 手順 1: PowerShell を使用してスパム フィルター ポリシーを作成する」の説明に従って、PowerShell でスパム フィルター ポリシーを変更する場合と同じ設定を使用できます。

- 特定のポリシーを既定のポリシー (全員に適用され、常に *Lowest* 優先度を持ち、削除することはできない) に切り替える **MakeDefault** スイッチは、PowerShell でスパム フィルター ポリシーを変更するときにのみ使用できます。
- スパム フィルター ポリシーの名前を変更することはできません (**Set-HostedContentFilterPolicy** コマンドレットには *Name* パラメーターがありません)。 Microsoft Defender ポータルでスパム対策ポリシーの名前を変更する場合は、スパム フィルター*規則*の名前のみを変更します。

スパム フィルター ポリシーを変更するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
Set-HostedContentFilterPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「[Set-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-hostedcontentfilterpolicy)」を参照してください。

ヒント

スパム対策フィルター ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「[PowerShell を使用して、スパム対策ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anti-spam-policies-in-powershell)」を参照してください。

#### PowerShell を使用してスパム フィルター ルールを変更する

PowerShell でスパム フィルター ルールを変更するときに使用できない唯一の設定は、無効なルールの作成を可能にする *Enabled* パラメーターです。 既存のスパム フィルター ルールを有効または無効にするには、次のセクションを参照してください。

それ以外の場合、PowerShell でスパム フィルター規則を変更しても、追加の設定は使用できません。 「手順 2: PowerShell を使用してスパム フィルター ルールを作成する」の説明に従って、ルールを作成する場合と同じ設定を使用できます。

スパム フィルター規則を変更するには、[powerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
Set-HostedContentFilterRule -Identity "<RuleName>" <Settings>
```

次の使用例は、 `{Fabrikam Spam Filter}` という名前の既存のスパム フィルター規則の名前を `Fabrikam Spam Filter` に変更します。

```powershell
Set-HostedContentFilterRule -Identity "{Fabrikam Spam Filter}" -Name "Fabrikam Spam Filter"
```

構文とパラメーターの詳細については、「[Set-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-hostedcontentfilterrule)」を参照してください。

#### PowerShell を使ってスパム フィルター ルールを有効または無効にする

PowerShell でスパム フィルター ルールを有効または無効にすると、すべての迷惑メール対策ポリシー (スパム フィルター ルールおよび割り当てられているスパム フィルター ポリシー) が有効または無効になります。 既定のスパム対策ポリシー (常にすべての受信者に適用) を有効または無効にすることはできません。

スパム フィルター規則 (および関連するスパム対策ポリシー) を有効または無効にするには、[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
<Enable-HostedContentFilterRule | Disable-HostedContentFilterRule> -Identity "<RuleName>"
```

この例では、Marketing Department というスパム フィルター ルールを無効化します。

```PowerShell
Disable-HostedContentFilterRule -Identity "Marketing Department"
```

この例では、Marketing Department という名前のスパム フィルター ルールを有効にします。

```PowerShell
Enable-HostedContentFilterRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Enable-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-hostedcontentfilterrule)」と「[Disable-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-hostedcontentfilterrule)」を参照してください。

#### PowerShell を使用してスパム フィルター ルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

スパム フィルター規則の優先順位を設定するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

```PowerShell
Set-HostedContentFilterRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```PowerShell
Set-HostedContentFilterRule -Identity "Marketing Department" -Priority 2
```

注:

- 新しく作成したルールの優先度を設定するには、*New-HostedContentFilterRule* コマンドレットの **Priority** パラメーターを使用します。
- 既定のスパム フィルター ポリシーには、対応するスパム フィルター ルールがありません。また、常に、**Lowest** の優先度が設定されており、変更はできません。

#### PowerShell を使用してスパム フィルター ポリシーを削除する

スパム フィルター ポリシーを削除するには、[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

Warning

スパム フィルター ポリシーを削除しても、対応するスパム フィルター ルールは削除されません。 不要になった場合は、孤立したスパム フィルタールールを個別に削除します。

```PowerShell
Remove-HostedContentFilterPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department というスパム フィルター ポリシーを削除します。

```PowerShell
Remove-HostedContentFilterPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-hostedcontentfilterpolicy)」を参照してください。

#### PowerShell を使用してスパム フィルター ルールを削除する

スパム フィルター規則を削除するには、[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次の構文を使用します。

Warning

スパム フィルター ルールを削除しても、対応するスパム フィルター ポリシーは削除されません。 不要になった場合は、未使用のスパム フィルター ポリシーを個別に削除します。

```PowerShell
Remove-HostedContentFilterRule -Identity "<PolicyName>"
```

この例では、Marketing Department というスパム フィルター ルールを削除します。

```PowerShell
Remove-HostedContentFilterRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「[Remove-HostedContentFilterRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-hostedcontentfilterrule)」を参照してください。

### スパム対策ポリシーの問題のトラブルシューティング

ポリシーの優先順位の競合、予期しない SCL オーバーライド、ASF 設定による誤検知など、スパム対策ポリシーの構成に関する問題が発生した場合は、「 [一般的なスパム対策ポリシーの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting)」を参照してください。

### これらの手順が正常に機能したことをどうやって確認できますか？

スパム対策ポリシーの構成が正しく動作していることを確認するには、GTUBE テスト メッセージを送信して、スパム フィルター処理によって想定されるアクションが適用されることを確認します。 GTUBE テストでは、送信元の電子メール組織が送信スパムをスキャンしないようにする必要があります。

#### GTUBE メッセージを送信して迷惑メール対策ポリシーの設定をテストする

注:

これらの手順は、送信元のメール organizationが送信スパムをスキャンしない場合にのみ機能します。 その場合は、テスト メッセージを送信できません。

Generic Test for Unsolicited Bulk Email (GTUBE) は、テスト メッセージに組み込んで組織のスパム対策設定を検証するための文字列です。 GTUBE メッセージは、マルウェア設定をテストするための European Institute for Computer Antivirus Research (EICAR) テキスト ファイルと似ています。

次の GTUBE テキストを、スペースや改行なしで 1 行で電子メール メッセージに入れます。

```console
XJS*C4JDBQADN1.NSBN3*2IDNEN*GTUBE-STANDARD-ANTI-UBE-TEST-EMAIL*C.34X
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-policies-troubleshooting"} -->
## Microsoft Defender for Office 365におけるアンチスパムポリシーのトラブルシューティング - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting
- Service: defender-office-365
- Article date: 2026-08-03
- Summary: Defender for Office 365のASF設定からの誤検知などのポリシー優先順位の衝突、スパムフィルタリングのオーバーライド挙動、誤検知などのアンチスパムポリシー問題を診断・解決します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

一般的なスパム対策ポリシーの問題を診断して解決するには、次の情報を使用します。

- ポリシーの優先順位の競合。
- 予期せぬスパムフィルタリングのオーバーライド。
- 高度なスパムフィルター (ASF) の設定による誤検知。

ヒント

**受信者の電子メール脅威ポリシーの診断**

[すべてのクラウド メールボックスの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)と、受信したメッセージまたは受信者に適用される[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)の脅威ポリシーを一覧表示し、メッセージに使用される受信コネクタを識別します。

- [テストの実行: 電子メールの脅威ポリシー](https://aka.ms/mdopolicy)
- [メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)

### ポリシーの優先順位の問題

スパム対策ポリシーは、特定の順序で評価されます。 受信者には、 **最初に一致するポリシー** (優先度が最も高い) のみが適用されます。 スパム対策ポリシーは、次の順序で処理されます。

| 優先度 | Policy | 備考 |
| --- | --- | --- |
| 1 (最高) | **厳密な事前設定されたセキュリティ ポリシー** | 有効になっている場合は、最初に適用されます。 設定は変更できません。 |
| 2 | **標準プリセットのセキュリティ ポリシー** | 有効になっている場合は、次に適用されます。 設定は変更できません。 |
| 3 | **カスタムスパム対策ポリシー** | 優先順位 (0 = 最も高い優先順位) で適用されます。 |
| 4 (最低) | **既定のスパム対策ポリシー** | 常に **最も優先度が低い**。 他のポリシーの対象外の受信者に適用されます。 削除または名前の変更はできません。 |

重要

最初のポリシーが適用された後、受信者のスパム対策保護が **停止します** 。 ユーザーが厳密な事前設定されたセキュリティ ポリシーの対象になっている場合、そのユーザーのカスタムおよび既定のスパム対策ポリシー設定は **無視されます** 。

すべての保護機能の完全な優先順位モデルについては、「 [メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

#### 問題: カスタム ポリシー設定が適用されていない

**症状**:カスタムのアンチスパムポリシーを設定し、特定の設定(例えば、バルククレームレベル(BCL)の閾値を高くしたり、別のスパムアクションを設定したり)したのに、一部のユーザーには設定が効かない。

**考えられる原因**: 影響を受けるユーザーは、カスタム ポリシーよりも優先される事前設定されたセキュリティ ポリシー (Standard または Strict) にも含まれます。

**診断方法**:

1. の Microsoft Defender ポータルの https://security.microsoft.com/presetSecurityPolicies ページで、Standard または Strict の事前設定されたセキュリティ ポリシーが有効になっているかどうか、およびどのユーザー、グループ、またはドメインが含まれているかを確認します。
2. プリセット ポリシーの受信者スコープをカスタム ポリシーと比較します。

**解決策**:

- 特定のユーザーのカスタム設定が必要な場合は、次のいずれかの手順を実行します。
    - これらのユーザーを [、事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-modify-the-assignments-of-standard-and-strict-preset-security-policies)の除外として追加します。
    - 事前設定されたセキュリティ ポリシーと [カスタム](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-modify-anti-spam-policies) ポリシーの両方に対して特定のユーザーまたはグループの割り当てを使用して、対象ユーザーがカスタム ポリシーにのみ割り当てられていることを確認します。

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で、次のコマンドを実行して、特定のユーザーに適用されるスパム対策ポリシーをチェックします。

```powershell
Get-HostedContentFilterRule | Where-Object {$_.State -eq 'Enabled'} | Format-Table Name, Priority, SentTo, SentToMemberOf, RecipientDomainIs
```

#### 問題: 2 つのカスタム ポリシーが重複し、間違ったポリシーが適用されます

**現象**: ユーザーが 2 つのカスタムスパム対策ポリシーの受信者の条件と一致しますが、間違ったポリシー設定が適用されます。

**原因の可能性**: 適用するポリシーの優先度は、他のポリシーよりも **低い** (優先度の高い番号) です。

**診断方法**:

1. Defender ポータルの  にある [https://security.microsoft.com/antispam] ページで、**受信**スパム対策ポリシーの **優先度** 列を確認します。
2. 両方のポリシーの受信者の条件 (ユーザー、グループ、ドメイン) を確認します。

**解決策**:

ポリシーを並べ替え、より具体的なポリシーの **優先度が高い (優先度** の低い番号) ようにします。 手順については、「[Microsoft Defender ポータルを使用してカスタムスパム対策ポリシーの優先順位を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-set-the-priority-of-custom-anti-spam-policies)」または「[PowerShell を使用してスパム フィルター規則の優先順位を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-powershell-to-set-the-priority-of-spam-filter-rules)」を参照してください。

ヒント

ポリシーを最も具体的なものから最も具体的なものまで設計します。 特殊なポリシー (特定のユーザーまたはグループ) には狭い受信者スコープを使用し、一般的なポリシーの範囲を広く使用します。

#### 問題: 既定のポリシーに予期しない設定がある

**症状**: 他のポリシーの対象ではないユーザーは、予期しないスパム フィルタリング動作を受け取ります。

**原因の可能性**: 既定のスパム対策ポリシーが元の設定から変更されたか、既定のポリシーがカスタム ポリシーのように動作することを想定しています。

**解決策**:

- [既定のスパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-modify-anti-spam-policies)を確認して再構成します。
- 既定のスパム対策ポリシーは、特定のユーザーにスコープを設定できません。 これは常に、 **他のポリシーでカバーされていないすべての受信者**に最後に適用されます。
- 既定に依存するのではなく、影響を受けるユーザーの [カスタム ポリシーを作成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-the-microsoft-defender-portal-to-create-anti-spam-policies) することを検討してください。

### スパム判定オーバーライドの動作

メールフロールールや接続フィルタリングなど、特定の仕組みがメッセージのスパム判定を上書きすることができます。 これらのオーバーライドは、メッセージが受信箱、迷惑メールフォルダ、または隔離に送られるかどうかに影響を与えることがあります。 クラウド組織では、スパムフィルタリングはメッセージを分類し、メッセージ分類やその他のシグナルを使って対応します。

以下の仕組みがスパムフィルタリングで割り当てられた判定を上書きすることができます。 その動作と制限事項は、トラブルシューティングに影響します。

| オーバーライド メカニズム | Effect | 制限事項 | 詳細 |
| --- | --- | --- | --- |
| **メール フロー ルール (トランスポート ルール)** | スパム信頼レベル(SCL)を -1(バイパス)または0-9(オンプレミスExchange環境での対応)に設定してください。 | マルウェアや信頼度の高いフィッシング フィルター処理を**バイパスできません**。 SCL -1 はスパム フィルタリングのみをオーバーライドします。 | [メール フロー ルールを使用して SCL を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl) |
| **IP 許可リスト** (接続フィルター処理) | 許可されたIPからのメッセージのほとんどのフィルタリングを回避してください | マルウェアや高信頼度のフィッシング スキャンをバイパスしません。 DMARC エラーをオーバーライドしません。 | [接続フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure) |
| **許可される送信者/ドメイン** (スパム対策ポリシー) | 指定した送信者またはドメインのスパム フィルター処理をバイパスします | 高リスク: 攻撃者は許可されたドメインを偽装する可能性があります。 マルウェアや高信頼度のフィッシングをバイパスしません。 | [信頼できる差出人リストの作成](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365) |
| **テナントの許可/禁止リスト** | 特定の送信者、ドメイン、URL、またはファイルを許可またはブロックする | 許可エントリは、既定では一時的です。 ブロック エントリは、許可エントリをオーバーライドします。 | [テナントの許可/禁止リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about) |
| **Outlook のセーフ リスト内の差出人** (ユーザー レベル) | ユーザーのセーフセンダーリストにある送信者からのメッセージに対するスパムフィルタリングを回避します | マルウェアや高信頼度のフィッシングをバイパスしません。 標的型スプーフィングのリスクを生じさせます。 | [セーフリスト集約機能](https://learn.microsoft.com/ja-jp/exchange/antispam-and-antimalware/antispam-protection/safelist-aggregation) |
| **高度な配信ポリシー** | SecOps メールボックスとフィッシング シミュレーション メッセージのフィルター処理をバイパスします | 特定のシナリオ用に構築されています。 一般的な許可リストには使用しないでください。 | [高度な配信ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure) |
| **コネクタの強化されたフィルター処理** (リストのスキップ) | 正確な SPF/認証チェックのために元のソース IP を保持します | フィルタリングを回避するわけではありませんが、フィルタリングがメッセージソースを評価する方法に影響を与えます。 | [コネクタのフィルター処理の強化](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) |

- -1 のSCLとは、スパムフィルタリングを回避するための *命令* であり、必ずしもメッセージに刻印されているSCL値ではありません。 スパムフィルタリングをスキップしたメッセージでも、スキャンしてSCLの0または1のスタンプを押すことで、評価されスパムでないことが判明します。
- たとえメッセージがスパムフィルタリングを回避しても、以下の保護は **決して**回避されません:
    - **マルウェアスキャン**: マルウェアを含むメッセージは常に検疫されます。
    - **高信頼フィッシング(HPHSH):**高信頼フィッシングと識別されたメッセージは常に隔離されます(MXレコードがMicrosoft 365を指ささず、SCL -1 ルールが適用される場合は除きます)。

注意

メール フロー ルールを使用して SCL を -1 に設定すると、条件のスコープが慎重に設定されていない場合、 **重大なリスク** が発生します。 常に可能な限り狭い条件を使用します。

#### 問題: SCL -1 メール フロー ルールが受信トレイにスパムを配信する

**症状**: ユーザーは、迷惑メール フォルダーや隔離ではなく、受信トレイでスパム メッセージやフィッシング メッセージを受信します。

**考えられる原因**: 範囲が広すぎる場合、メール フロー ルールによって SCL が -1 に設定されます。 たとえば、特定のドメインまたは IP 範囲のすべてのメッセージ、またはコネクタを介してルーティングされたすべてのメッセージなどです。

**診断方法**:

1. の Exchange 管理センターの https://admin.exchange.microsoft.com/#/transportrules ページで、アクションが **スパム信頼度レベル (SCL) を設定する** で、その値が **スパム フィルター処理をバイパスする** または **-1** になっているルールを探します。
2. 条件を確認します。 広すぎますか?

**解決策**:

- **条件を絞り込む**: [ルールにさらに条件を追加します](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/manage-mail-flow-rules#view-or-modify-a-mail-flow-rule) (送信者アドレスと特定のヘッダー値など)。
- **代わりにコネクタの拡張フィルター処理を使用**する: メールが Microsoft 以外のサービス経由でルーティングされるためにルールが存在する場合は、 [コネクタの拡張フィルター処理を](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) 構成し、SCL -1 規則を削除します。
- **高度な配信ポリシーを使用する**: SecOps メールボックスまたはフィッシング シミュレーションの場合は、メール フロー ルールではなく [高度な配信ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure) を使用します。

#### 問題: リスト エントリの許可が機能しない

**現象**: スパム対策ポリシーで許可されている送信者の一覧に送信者を追加しましたが、その送信者からのメッセージは引き続きフィルター処理されています。

**原因の可能性**: 事前設定されたセキュリティ ポリシーがユーザーを対象とし、カスタムスパム対策ポリシー設定をオーバーライドします。 または、マルウェアまたは信頼度の高いフィッシング フィルタリングによってメッセージがキャッチされ、許可リストがそれらの判定をオーバーライドすることはできません。

**診断方法**:

1. [メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)で `X-Forefront-Antispam-Report` ヘッダーを確認し、`SFV`の値（スパム フィルタリングの判定結果）を探します。
    - `SFV:SKA` = メッセージが許可されました (許可リスト エントリが原因でフィルター処理がスキップされました)。
    - `SFV:SPM` = メッセージがスパムとしてマークされました (許可リストが適用されませんでした)。
2. マルウェアまたはフィッシング フィルター処理がスパム フィルターではなくメッセージをキャッチしたかどうかを確認します。

**解決策**:

- ユーザーが事前設定されたセキュリティ ポリシー内にある場合、カスタム ポリシーで許可されている送信者/ドメイン リストは無視されます。 代わりにテナント [許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about) を使用します。
- メッセージにマルウェアまたは高信頼度のフィッシングとしてフラグが付けられている場合は、 にある Microsoft Defender ポータルの **[送信]** から、https://security.microsoft.com/reportsubmissionしてください。

### どのコンポーネントがメッセージをフィルタリングしたかを特定する

予期しないスパムフィルタリングのトラブルシュートをする際は、 **どのコンポーネント** がメッセージをフィルタリングしたか、フィルタリングをオーバーライドしたかを特定してください。 Exchange Onlineフィルタリングパイプラインの複数のコンポーネントが結果に影響を与えることがあります:スパムフィルタリング、メールフロールール、接続フィルタリング、許可/ブロック送信者リスト、Advanced Spam Filter(ASF)設定などです。

以下の手順では、メッセージXヘッダーを使ってフィルタリングの決定を追跡する方法を示します。

#### 手順 1: メッセージ ヘッダーを取得する

メッセージのフィルタリング方法を分析するには、影響を受けたメッセージのインターネットメッセージヘッダー全体が必要です:

- **Outlook (デスクトップ)**: メッセージを開き、&gt;**ファイル**&gt;**プロパティ** を選択します。 [インターネット ヘッダー] ボックスに **ヘッダー** が表示されます。
- **Outlook on the web**: メッセージを開き&gt;**[...** (その他のアクション)] &gt;**[メッセージ**の**詳細&gt;表示**] を選択します。
- **管理 (メッセージ トレース): **の Exchange 管理センターの [https://admin.exchange.microsoft.com/#/messagetrace] ページで、メッセージを見つけてヘッダーの詳細を表示します。

ヒント

完全なヘッダーをコピーして [メッセージ ヘッダー アナライザー](https://mha.azurewebsites.net/) ツールに貼り付けて、読み取り可能な形式に解析します。

#### 手順 2: 主要な X ヘッダーを特定する

以下のXヘッダーには、フィルタリング決定を追跡するために必要な情報が含まれています:

| ヘッダー | 用途 |
| --- | --- |
| `X-Forefront-Antispam-Report` | スパムフィルタリング判定(SFV)、IP判定(IPV)、脅威カテゴリ(CAT)、その他のフィルタリング決定を含みます。 |
| `X-Microsoft-Antispam` | 一括苦情レベル (BCL) とその他の診断フィールドが含まれます。 |
| `X-CustomSpam` | ASF 設定でメッセージにフラグが設定されている場合にのみ表示されます。 トリガーされた ASF ルールを識別します。 |
| `Authentication-Results` | SPF、DKIM、DMARC、複合認証 (compauth) の結果が含まれています。 |

すべてのヘッダー フィールドの詳細については、「 [クラウド組織のスパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。

#### 手順 3: スパム フィルターの判定を読み取る

 ヘッダーの `X-Forefront-Antispam-Report` (スパム フィルター判定) フィールドは、メッセージの運命を決定したコンポーネントの主要なインジケーターです。

| SFV 値 | コンポーネント | 意味 |
| --- | --- | --- |
| `SFV:BLK` | **[ユーザーがブロックした送信者] の一覧** | 送信者が受信者の Outlook の [受信拒否] リストに含まれているため、メッセージはブロックされました。 |
| `SFV:NSPM` | **スパムフィルター(コンテンツフィルター)** | スパム フィルター処理により、メッセージがスパムではないと判断されました。 |
| `SFV:SFE` | **ユーザーの安全な差出人リスト** | 送信者が受信者の Outlook の [差出人セーフ リスト] に含まれているため、フィルター処理はスキップされました。 |
| `SFV:SKA` | **スパム対策ポリシーで許可されている送信者/ドメインリスト** | 送信者またはドメインが許可されている送信者/ドメインの一覧にあるため、メッセージはスパム フィルター処理をスキップしました。 |
| `SFV:SKB` | **スパム対策ポリシーが送信者/ドメインリストをブロックしました** | 送信者またはドメインがブロックされた送信者/ドメインの一覧にあるため、メッセージはスパムとしてマークされました。 |
| `SFV:SKI` | **IP 許可/ブロック リスト (接続フィルター処理)** | 送信元 IP が IP 許可リストに含まれているため、メッセージはスパム フィルタリングをスキップしました。 |
| `SFV:SKN` | **メールフロールール** | システムは、スパムフィルタリングをスキップするという要求を「 **スパム信頼レベル設定(SCL)** アクションを **スパムフィルタリングを回避** する(`-SetSCL -1`)」で承認しました。 |
| `SFV:SKQ` | **隔離の解除** | メッセージは検疫から解放され、目的の受信者に配信されました。 |
| `SFV:SKS` | **メールフロールールまたはオンプレミスExchange** | メッセージはスパムフィルタリングで処理される前にスパムとしてマークされ、 [Secureはデフォルトで](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default) リクエストを尊重しました。 ソースは、スパム信頼レベル(SCL)を設定するメールフロールールか、[ハイブリッド展開](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)でオンプレミスのExchangeから伝達されたスパム決定のいずれかです。 メッセージをスパムとしてマークするリクエストはフィルタリングへの入力であり最終決定ではないため、リクエストが承認された場合にのみ `SFV:SKS` 表示されます。 |
| `SFV:SPM` | **スパムフィルター(コンテンツフィルター)** | スパム フィルター処理では、コンテンツ分析に基づいてメッセージがスパムとしてマークされました。 |

#### 手順 4: IPV フィールドで接続レベルの決定を確認する

**IPV** (IP 判定) フィールドは、接続フィルターがソース IP に関する決定を行ったかどうかを示します。

| IPV 値 | 意味 |
| --- | --- |
| `IPV:CAL` | ソース IP アドレスは、接続フィルター ポリシーの **IP 許可リスト** にあります。 スパム フィルター処理がスキップされました。 |
| `IPV:NLI` | IP アドレスはどの IP 評判リストにも見つかりませんでした。 接続レベルのオーバーライドは発生しません。 |

#### 手順 5: ASF オーバーライドを確認する

ASF 設定でメッセージにフラグが設定されている場合は、トリガーされた ASF ルールを識別する別の `X-CustomSpam` ヘッダーが追加されます。 例:

```text
X-CustomSpam: Web bug
```

ASFの設定、 `X-CustomSpam` 値、およびそれらのスパムフィルタリング効果の完全なリストについては、 [アンチスパムポリシーの「Advanced Spam Filter(ASF)」設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)をご覧ください。

注:

ASF は、メール フロー ルールがメッセージを処理した`X-CustomSpam`で、ヘッダーを追加します。 メール フロー ルールを使用して、ASF フラグを設定するメッセージを識別したり、処理したりすることはできません。

#### 手順 6: メール フロー ルールの関与を確認する

ヘッダーに `SFV:SKN` や `SFV:SKS` が表示された場合、メール **フロールール** がスパムフィルタリング処理前にメッセージに影響を与えます。スパムフィルタリングを回避するルール(SCL -1)は `SFV:SKN` 、スパムとしてマークするルールは `SFV:SKS` (SCL 5-9)です。 [ハイブリッド展開](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)では、`SFV:SKS`はオンプレミスExchangeスパムの決定からも得られます。 これらのアクションはフィルタリングへの入力であり最終決定ではなく、Secureは [デフォルトで](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default) これらを尊重しない場合があります。

どのメール フロー ルールが責任を負うのかを特定するには:

1. の Exchange 管理センターの [https://admin.exchange.microsoft.com/#/transportrules ページで、[**スパム信頼度レベルの設定 (SCL)] アクションを使用してルールを**探します。
2. 影響を受けるメッセージとルールの条件を相互参照します。

または、Exchange 管理センター(EAC)の**メッセージトレース**を使う方法もあります。 詳細なメッセージ トレース出力には、どのルールがトリガーされたかを識別する `AGENTINFO` イベントが表示されます。

##### すべてのSCL設定メールフロールールを検索

SCLを設定するすべてのメールフロールールを一覧表示するには、[Exchange Online PowerShellに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、以下のコマンドを実行します。

```powershell
Get-TransportRule | Where-Object {$_.SetSCL -ne $null} | Format-Table Name, State, Priority, @{N='SetSCL';E={$_.SetSCL};Alignment='Right'}, @{N='Conditions';E={($_.Conditions -join ', ') -replace 'Microsoft\.Exchange\.MessagingPolicies\.Rules\.Tasks\.','' -replace 'Predicate',''}} -AutoSize -Wrap
```

#### 意思決定ツリー:フィルタリングの決定を追跡する

以下のワークフローを使って、どのコンポーネントがメッセージをフィルタリングしたかを体系的に特定してください。 まず、 `X-Forefront-Antispam-Report` ヘッダーを読み取ってください。

1. **SFV 値を確認します**。

    - `SFV:BLK`: ユーザーの [ブロックされた送信者] リスト。
    - `SFV:NSPM`スパムフィルター(コンテンツフィルター)は「スパムなし」とマークされています。
    - `SFV:SFE`: ユーザーの差出人セーフ リスト。
    - `SFV:SKA`: スパム対策ポリシーで許可される送信者/ドメイン リスト。
    - `SFV:SKB`: スパム対策ポリシーが送信者/ドメインリストをブロックしました。
    - `SFV:SKI`: 接続フィルター（IP 許可リスト）により、フィルタリングがバイパスされました。 `IPV:CAL`も存在することを確認します。
    - `SFV:SKN`メールフロールールはフィルタリングを回避しました。
    - `SFV:SKS`: メールフロールールまたはオンプレミスExchange(ハイブリッド版)が、フィルタリング前にメッセージをスパムとしてマークし([デフォルトでSecure](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)で尊重)
    - `SFV:SPM`: スパムフィルター(コンテンツフィルター)はスパムとしてマークされています。 脅威の種類の `CAT` 値と ASF トリガーの `X-CustomSpam` ヘッダーを確認します。
2. **X-CustomSpam ヘッダーを確認します**（存在する場合）: ASF 設定がトリガーされました。 メッセージが誤検知の場合は、どの設定を識別して無効にします。
3. **Authentication-Results (compauth) を確認**します。

    - `compauth=fail reason=000`: DMARCの明示的な失敗(スパム判定につながる可能性があります)。
    - `compauth=fail reason=001`: 暗黙的な認証エラー (スプーフィング インテリジェンス)。

#### 実際のヘッダーの例

以下の例は、メッセージヘッダーを解釈してどのコンポーネントがメッセージをフィルタリングしたかを特定する方法を示しています。

- **スパムフィルタリングによるメッセージフィルタ**リング:

    ```text
    X-Forefront-Antispam-Report: CIP:198.51.100.50;CTRY:US;LANG:en;
      SFV:SPM;IPV:NLI;SRV:;H:mail.adatum.com;PTR:mail.adatum.com;
      CAT:SPM;SFTY:;DIR:INB;
    ```

    スパムフィルタリングにより、メッセージは **スパム** (SFV:SPM、CAT:SPM)としてマークされました。 オーバーライドが発生しなかった (IPV:NLI)。
- **メールフロールールによる回避されたフィルタリング**:

    ```text
    X-Forefront-Antispam-Report: CIP:203.0.113.10;CTRY:GB;LANG:en;
      SFV:SKN;IPV:NLI;SRV:;H:partner-mail.contoso.com;
      CAT:NONE;DIR:INB;
    ```

    `SFV:SKN` メールフロールールがスパムフィルタリングをスキップしたことを示します。 メールフロールールでマッチング条件を確認してください。
- **IP許可リストによるフィルタリングの回避**:

    ```text
    X-Forefront-Antispam-Report: CIP:192.0.2.25;CTRY:DE;LANG:de;
      SFV:SKI;IPV:CAL;SRV:;H:smtp.fabrikam.de;
      CAT:NONE;DIR:INB;
    ```

    ソース IP (192.0.2.25) は、IP 許可リスト (SFV:SKI、IPV:CAL) にあります。 接続フィルタリングはスパムフィルタリングを回避しました。
- **ASF設定でスパムとしてマークされたメッセージ**:

    ```text
    X-Forefront-Antispam-Report: CIP:198.51.100.99;CTRY:US;LANG:en;
      SFV:SPM;IPV:NLI;SRV:;H:bulk.adatum.com;
      CAT:HSPM;DIR:INB;
    X-CustomSpam: Web bug
    ```

    このメッセージはHTML ASF設定 **のWebバグ** (X-CustomSpam: Web bug)と一致し、 **高信頼度スパム** (CAT:HSPM)とマークされました。 メッセージにはおそらく1x1のトラッキングピクセルが含まれているでしょう。 メッセージが正当なニュースレターの場合は、 `MarkAsSpamWebBugsInHtml` ASF 設定を無効にします。
- **DMARCの失敗によりスパムとしてマークされたメッセージ**:

    ```text
    X-Forefront-Antispam-Report: CIP:198.51.100.77;CTRY:US;LANG:en;
      SFV:SPM;IPV:NLI;SRV:;CAT:SPOOF;DIR:INB;
    Authentication-Results: spf=fail (sender IP is 198.51.100.77)
      smtp.mailfrom=fabrikam.com; dkim=none;
      dmarc=fail action=quarantine header.from=fabrikam.com;
      compauth=fail reason=000
    ```

    メッセージはDMARCに失敗しました(compauth=fail reason=000)、送信者のDMARCポリシーは隔離を指定していました。 アンチスプーフィング(DMARC)の強制は、メッセージをスパムフィルター(コンテンツフィルター)ではなく、スパムとしてマークしたものではありませんでした(CAT:SPOOF)。
- **ユーザーのセーフセンダーによる回避されたフィルタリング**:

    ```text
    X-Forefront-Antispam-Report: CIP:203.0.113.55;CTRY:IN;LANG:en;
      SFV:SFE;IPV:NLI;SRV:;CAT:NONE;DIR:INB;
    ```

    送信者は、受信者の差出人セーフ リスト (SFV:SFE) にあります。 スパム フィルター処理がスキップされました。 確認するには、[Exchange Online PowerShellに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、ユーザーの迷惑メール設定を確認してください:

    ```powershell
    Get-MailboxJunkEmailConfiguration -Identity "user@contoso.com" | Select-Object TrustedSendersAndDomains
    ```

#### フィルタリング決定クイックリファレンス

| ヘッダー証跡 | コンポーネント | 管理者のアクション |
| --- | --- | --- |
| `CAT:HPHSH` | **信頼度の高いフィッシング検出** | 許可リストは、この判定をオーバーライドできません。 |
| `compauth=fail reason=000` + `CAT:SPOOF` | **DMARC/アンチスプーフィング** | 送信者のDMARCポリシーを確認してください。認証受信チェーン(ARC)構成を確認してください。 |
| `SFV:BLK` | **ユーザーがブロックした送信者** (Outlook) | **Get-MailboxJunkEmailConfiguration**の*BlockedSendersAndDomains*をチェックしてください。 |
| `SFV:SFE` | **ユーザーのセーフ送信者** (Outlook) | **Get-MailboxJunkEmailConfiguration**の*TrustedSendersAndDomains*をチェックしてください。 |
| `SFV:SKA` | **スパム対策ポリシー** (許可されている送信者/ドメイン リスト) | レビューにより送信者はスパム対策ポリシーを適用しました。 |
| `SFV:SKB` | **スパム対策ポリシー** (ブロックされた送信者/ドメイン リスト) | ブロックされた送信者はスパム対策ポリシーで確認してください。 |
| `SFV:SKI` + `IPV:CAL` | **接続フィルター** (IP 許可リスト) | **Get-HostedConnectionFilterPolicy**の*IPAllowList*を確認してください。 |
| `SFV:SKN` (スパムフィルタリングをバイパス) | **メールフロールール** | すべてのSCL設定メールフロールールを検索 |
| `SFV:SKS` (スパムフィルタリング前にスパムとマークされています) | **メールフロールールまたはオンプレミスExchange** | SCL設定のメールフロールールをすべて見つけてください。 [ハイブリッド展開](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)では、オンプレミスのスパム決定もチェックしてください。 |
| `SFV:SPM` + `X-CustomSpam:` ヘッダーが存在する | **ASF 設定** | 問題のある [ASF設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を特定して無効にしてください。 |
| `SFV:SPM` または `SFV:NSPM`、いいえ `X-CustomSpam` | **スパムフィルター(コンテンツフィルター)** | 迷惑メール対策ポリシーのアクションを確認する。誤検知を報告する。 |
| `SRV:BULK` + `X-Microsoft-Antispam`内のBCL値 | **一括メール検出** (BCL しきい値) | アンチスパムポリシーでBCLの閾値を調整してください。 |

### 誤検知を引き起こす ASF 設定

[高度なスパム フィルター (ASF) 設定では、](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about) 特定のメッセージ プロパティに基づいてメッセージがスパムとしてマークされます。 これらの設定はスパムでよく見られる特性を対象としますが、正当なメッセージに同じプロパティが含まれていると **誤検知** を引き起こす可能性があります。

注:

1 つ以上の ASF 設定を有効にすることは、スパム フィルタリングに **対する積極的な** アプローチです。 ASF 設定が誤検知としてフラグを設定したメッセージを Microsoft に報告することはできません。 Microsoft、フィルター 処理スタックの他のレイヤーで機能が既にカバーされているため、ASF 設定を有効にすることは推奨されなくなりました。

次の表は、一般的に誤検知を引き起こす ASF 設定を特定し、無効にするタイミングに関するガイダンスを提供します。

#### スパム スコアの設定を増やす

これらの設定により、マッチングされたメッセージのスパムスコアが上がり、スパ **ム** フィルターの判定を受け、アンチスパムポリシーで対応するアクションが適用される可能性が高まります。 これらの条件に該当するすべてのメッセージがスパムとしてマークされるわけではありません。

| ASF 設定 | PowerShell パラメーター | 誤検知を引き起こす理由 | 推奨事項 |
| --- | --- | --- | --- |
| **リモート Web サイトへの画像リンク** | `IncreaseScoreWithImageLinks` | `<Img>` HTML タグリンクを含むメッセージに、リモート サイトへのフラグを設定します。 一部の正当な HTML メールには、リモート イメージが含まれます。 | リモート イメージ リンクを含む正当なメールを受信した場合は**、オフにします**。 |
| **URL 内の数値 IP アドレス** | `IncreaseScoreWithNumericIps` | 数値 IP アドレス (たとえば、 `http://192.168.1.1/`) を持つ URL を含むメッセージにフラグを設定します。 一部の正当な内部システムまたはパートナー アプリケーションでは、IP ベースの URL が使用されます。 | IP ベースの URL を使用する正当な送信者がいる場合は**、オフにします**。 |
| **別のポートに対する URL リダイレクト** | `IncreaseScoreWithRedirectToOtherPort` | 80 (HTTP)、8080 (代替 HTTP)、または 443 (HTTPS) 以外の TCP ポートにリダイレクトする URL を含むメッセージにフラグを設定します。 正当な Web アプリケーションの中には、標準以外のポートを使用するものもあります。 | 正当なメッセージに非標準ポートへのリンクが含まれている場合は**オフにします**。 |
| **.biz または .info Web サイトへのリンク** | `IncreaseScoreWithBizOrInfoUrls` | `.biz`または`.info` URL を含むメッセージにフラグを設定します。 多くの正当な企業は、これらのTLDを使用しています。 | または `.biz` ドメインを使用する正当な送信者とやり取りする場合は、`.info`。 |

#### スパム設定としてマークする

以下は、検出されたメッセージを高信頼度スパ**ム**フィルターの判定と、それに対応するアンチスパムポリシーの対応でマークするスパ**ム**設定のマークです。

| ASF 設定 | PowerShell パラメーター | 誤検知を引き起こす理由 | 推奨事項 |
| --- | --- | --- | --- |
| **空メッセージ** | `MarkAsSpamEmptyMessages` | 件名、本文、添付ファイルのないメッセージにフラグを設定します。 一部の自動通知またはシステム アラートは空の場合があります。 | 正当な空のシステム通知を受け取った場合は**オフにします**。 |
| **HTML の埋め込みタグ** | `MarkAsSpamEmbedTagsInHtml` | `<embed>` HTML タグを含むメッセージにフラグを設定します。 一部の正当な HTML メールでは、メディア コンテンツに埋め込みタグが使用されます。 | 埋め込みメディアを含む正当な HTML メールを受信した場合は**、オフにします**。 |
| **HTML 内の JavaScript または VBScript** | `MarkAsSpamJavaScriptInHtml` | JavaScript または VBScript を含むメッセージにフラグを設定します。 一部の正当なメール ニュースレターやマーケティング プラットフォームには、スクリプトが含まれます。 | 組織でメール内のスクリプトをブロックすることが特に必要でない限り、**オフ**にします。 |
| **HTML 内の Form タグ** | `MarkAsSpamFormTagsInHtml` | `<form>` HTML タグを使用してメッセージにフラグを設定します。 正当なアンケートへの招待や対話型メールでは、フォーム タグが使用される場合があります。 | ケースバイケースで評価します。 セキュリティ **が** 高い環境の場合は オンのままにします。 |
| **HTML でのフレームタグまたは iframe タグ** | `MarkAsSpamFramesInHtml` | `<frame>`または`<iframe>` HTML タグを使用してメッセージにフラグを設定します。 古いシステムからの正当な電子メールの中には、フレームを使用するものもあります。 | フレームを含む正当なメールを受信した場合は**オフにします**。 |
| **HTML 内の Web バグ** | `MarkAsSpamWebBugsInHtml` | 追跡ピクセル (1×1 個のイメージ) を含むメッセージにフラグを設定します。 ほぼすべての最新のマーケティングメールやニュースレターには、追跡ピクセルが含まれています。 | **オフにします**。 この設定により、追跡ピクセルは正当なマーケティングメールの標準であるため、 **誤検知率が非常に高** くなります。 |
| **HTML 内の Object タグ** | `MarkAsSpamObjectTagsInHtml` | `<object>` HTML タグを使用してメッセージにフラグを設定します。 正規のメールにはまれです。 | 特定の誤検知を受け取る場合を除き、通常は **オン** のままにできます。 |
| **機密性の高い単語** | `MarkAsSpamSensitiveWordList` | Microsoft の機密性の高い単語リストの単語を含むメッセージにフラグを設定します。 正当な人事、医療、または財務上の通信にフラグを設定できます。 | 医療、財務、人事関連のコンテンツに関連するビジネスコミュニケーションで誤検知が発生した場合は**オフにします**。 |
| **SPF レコード: ハード フェイル** | `MarkAsSpamSpfRecordHardFail` | SPF からハード エラーが返されるメッセージにフラグを設定します。 SPF レコードが正しく構成されていない、または転送されたメッセージを持つ正当な送信者は、この設定をトリガーします。 この設定ではテスト モードを使用できません。 | 正当な送信者がすべて正しい SPF レコードを持っていることを確認しない限り**、オフにします**。 代わりに DMARC 強制を使用します。 |

以下の通り、**スパム**フィルターの判定とアンチスパムポリシーに対応する対応を施す、検出されたメッセージ**をマークする**。

| ASF 設定 | PowerShell パラメーター | 誤検知を引き起こす理由 | 推奨事項 |
| --- | --- | --- | --- |
| **送信者 ID のフィルタリング: 強制失敗** | `MarkAsSpamFromAddressAuthFail` | 送信者 ID チェックに失敗したメッセージにフラグを設定します。 送信者 ID は、多くの正当な送信者がサポートしていない非推奨のプロトコルです。 この設定ではテスト モードを使用できません。 | **オフにします**。 送信者 ID は廃止されました。 代わりに SPF/DKIM/DMARC を使用します。 |
| **NDR バックスキャター** | `MarkAsSpamNdrBackscatter` | バック スキャッターと思われる配信不能レポート (NDR) (ユーザーが送信していないメッセージに対する NDR) にフラグを付けます。 正当なバウンス メッセージにフラグを設定できます。 この設定ではテスト モードを使用できません。 | 大幅なバックスキャッターが発生しない限り**、オフにします**。 有効なメール システムからの正当な NDR に誤ってフラグが設定される可能性があります。 |

#### ASF による誤検知を識別する方法

ASF 設定がメッセージにフラグを設定すると、 `X-CustomSpam` X ヘッダーがメッセージに追加されます。 ヘッダー値は、トリガーされた ASF 設定を識別します。 `X-CustomSpam` ヘッダー値とそれに対応する ASF 設定の完全な一覧については、「[スパム対策ポリシーの高度なスパム フィルター (ASF) 設定」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。

#### ASF 設定を無効にする方法

ASF 設定は、Microsoft Defender ポータルまたは powerShell Exchange Onlineで無効にすることができます。 詳細な手順については、「 [ASF 設定を有効、無効、またはテストする](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about#enable-disable-or-test-asf-settings)」を参照してください。

ヒント

運用環境で ASF 設定を有効にする前に **、テスト モード** (ほとんどの [スパム スコアの増加] と [スパムとしてマーク] 設定で使用できます) を使用します。 テスト モードでは、ASF 設定によって、対応する `X-CustomSpam` X ヘッダーがメッセージに追加されますが、アクションは実行されません。 この方法では、設定にコミットする前にメッセージ トレースまたはヘッダー分析を使用して、影響を受けるメッセージを識別できます。

テスト モードは、次の ASF 設定では**使用できません** **: SPF レコード: ハード フェイル** (`MarkAsSpamSpfRecordHardFail`)、**送信者 ID フィルタリング: ハード フェイル** (`MarkAsSpamFromAddressAuthFail`)、**NDR バックキャッター** (`MarkAsSpamNdrBackscatter`)。

### ワークフローのトラブルシューティング

スパム対策ポリシーの問題を診断するには、次のワークフローを使用します。

1. **どのコンポーネントがメッセージをフィルタリングしたかを特定する**:メッセージヘッダーを使って、スパムフィルタリング、メールフロールール、接続フィルタリング、または他のコンポーネントがフィルタリングしたかどうかを判断します。 詳細な手順については 、「どのコンポーネントがメッセージをフィルタリングしたかを判別する」をご覧ください。
2. **ポリシーの優先順位の問題を確認**します。

    - ユーザーは [標準または厳格プリセットのセキュリティポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)に含まれていますか? 厳格は標準よりも先に適用され、標準はカスタムポリシーの前に適用されます。
    - 複数のカスタム ポリシーが一致しますか? 優先度の高いポリシー(最も低い優先度番号)が勝ちます。
    - 該当するカスタム ポリシーがありませんか? 既定のポリシーが適用されます。
3. **ASFの誤検知を確認**:

    - メッセージ ヘッダーで `X-CustomSpam` ヘッダーを探します。 ヘッダー値は、トリガーされた ASF 設定を識別します。
    - 問題のある ASF 設定を無効にするか、テスト モードを使用します。

### 診断用 PowerShell コマンド

[PowerShell Exchange Onlineに接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)し、次のコマンドを使用して、スパム対策ポリシー構成の問題をすばやく診断します。

```powershell
# List all anti-spam policies with their priority and state
Get-HostedContentFilterRule | Sort-Object Priority | Format-Table Name, Priority, State, SentTo, SentToMemberOf, RecipientDomainIs

# Check for SCL-setting mail flow rules
Get-TransportRule | Where-Object {$_.SetSCL -ne $null} | Format-Table Name, State, SetSCL, Priority

# Check connection filter (IP Allow/Block lists)
Get-HostedConnectionFilterPolicy | Format-List IPAllowList, IPBlockList

# View the full settings of a specific policy
Get-HostedContentFilterPolicy -Identity "Default" | Format-List

# Check if any ASF settings are enabled
Get-HostedContentFilterPolicy | Format-Table Identity, MarkAsSpam*, IncreaseScoreWith* -AutoSize

# Check allowed/blocked senders in anti-spam policies
Get-HostedContentFilterPolicy | Format-Table Identity, AllowedSenders, AllowedSenderDomains, BlockedSenders, BlockedSenderDomains
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-protection-about"} -->
## スパム対策保護 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about
- Service: defender-office-365
- Article date: 2026-07-24
- Summary: 管理者は、Microsoft 365 でスパムを防ぐのに役立つスパム対策の設定とフィルターについて学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

注:

この記事は管理者を対象としています。 エンド ユーザーの記事については、「[迷惑メールEmailフィルターの概要](https://support.microsoft.com/office/5ae3ea8e-cf41-4fa0-b02a-3b96e21de089)」および「[迷惑メールとフィッシングについて」を参照](https://support.microsoft.com/office/86c1d76f-4d5a-4967-9647-35665dc17c31)してください。

クラウド メールボックスを持つすべての組織では、メール メッセージはスパム (迷惑メール) から自動的に保護されます。

迷惑メールを減らすのに役立つ Microsoft 365 には、迷惑メールを特定し、正当なメールから分離するために、独自のスパム フィルター処理 ( *コンテンツ フィルター*処理とも呼ばれます) テクノロジを使用した迷惑メール保護が含まれています。 スパム フィルタリングは、既知のスパムとフィッシングの脅威とコンシューマー プラットフォームからのユーザー フィードバックから学習 Outlook.com。 [管理者](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)と[ユーザー](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages)からの継続的なフィードバックは、フィルター処理テクノロジが継続的にトレーニングされ、改善されていることを確認するのに役立ちます。

Microsoft 365 では、次のスパム フィルター判定を使用してメッセージを分類します。

- **スパム**:スパムフィルタリングでメッセージがスパムと識別されました。
- **高信頼度スパム**:スパムフィルタリングでメッセージが高信頼度スパムであることを識別しました。
- **フィッシング**
- **高信頼フィッシング**: [セキュリティで保護された既定](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)の一部として、信頼度の高いフィッシング メッセージは常に検疫されます。 管理者が構成した使用可能な設定に関係なく、ユーザーは独自の検疫された信頼度の高いフィッシング メッセージを解放できません。
- **一括**: メッセージ ソースが、構成された [一括苦情レベル (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about) のしきい値を満たしているか、超えました。

スパム対策保護の詳細については、「[よく寄せられる質問: クラウド メールボックスのスパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq)」を参照してください。

既定のスパム対策ポリシーとカスタムスパム対策ポリシーでは、これらの判定に基づいて実行するアクションを構成できます。 Standardおよび厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では、「[スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」で説明されているように、アクションは既に構成されており、変更できません。

既定のスパム対策ポリシーを構成し、カスタムスパム対策ポリシーを作成、変更、削除するには、「 [スパム対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)する」を参照してください。

ヒント

- スパム フィルターの判定に同意しない場合は、メッセージを誤検知 (不適切とマークされた良いメール) または誤検知 (無効なメール許可) として Microsoft に報告できます。 詳細については、以下を参照してください:

    - [不審なメールやファイルを Microsoft に報告操作方法。](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)
    - [Office 365にMicrosoft Defenderを使用して、正当なメールがブロック (誤検知) されるのを処理する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/how-to-handle-false-positives-in-microsoft-defender-for-office-365)
    - [Office 365にMicrosoft Defenderを使用して、受信者に配信される悪意のあるメール (false negatives) を処理する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/how-to-handle-false-negatives-in-microsoft-defender-for-office-365)

    スパム対策メッセージ ヘッダーは、メッセージがスパムとしてマークされた理由、またはスパム フィルター処理がスキップされた理由を示します。 詳細については、「[スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。
- Microsoft 365 でスパム フィルター処理を完全にオフにすることはできませんが、Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を使用して、受信メッセージのほとんどのスパム フィルター処理をバイパスできます。 たとえば、Microsoft 365 に配信する前に、Microsoft 以外の保護サービスまたはデバイスを介してメールをルーティングする場合などです。 詳細については、「[メール フロー ルールを使用して、メッセージの Spam Confidence Level (SCL) を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)」を参照してください。

    - 信頼度の高いフィッシング メッセージは、引き続きフィルター処理されます。 Microsoft 365 の他のフィルターは影響を受けません (たとえば、メッセージは常にマルウェアをスキャンします)。
    - SecOps メールボックスまたはフィッシングシ ミュレーションのスパム フィルター処理をバイパスする必要がある場合は、メール フロー ルールを使用しないでください。 詳細については、「 [Microsoft 以外のフィッシング シミュレーションをユーザーに配信し、フィルター処理されていないメッセージを SecOps メールボックスに配信する」](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)を参照してください。
- すべてのクラウド メールボックスの組み込みセキュリティ機能がオンプレミスの Exchange メールボックスを保護する環境では、クラウドからスパム フィルター処理の判定を認識するために、オンプレミスの Exchange organizationで Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を構成する必要があります。 詳細については、「[クラウドで検出されたスパムをオンプレミスのメールボックスの迷惑メール Email フォルダーに配信する](https://learn.microsoft.com/ja-jp/exchange/standalone-eop/configure-eop-spam-protection-hybrid)」を参照してください。

    オンプレミス Exchange のルールと一致するように Microsoft 365 でルールを手動で作成した後、ルールはハイブリッド環境でレプリケートされます。

### スパム対策ポリシー

スパム対策ポリシーは、スパム フィルター処理の構成可能な設定を制御します。 スパム対策ポリシーの重要な設定については、次のサブセクションで説明します。 トラブルシューティング情報については、「 [スパム対策ポリシーに関する一般的な問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting)」を参照してください。

ヒント

既定のポリシーおよびStandardおよび厳密な事前設定のセキュリティ ポリシーのスパム対策ポリシー設定については、「[スパム対策ポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

#### スパム対策ポリシーの受信者フィルター

受信者フィルターでは、条件と例外を使用して、ポリシーが適用される内部受信者を識別します。 カスタム ポリシーでは、少なくとも 1 つの条件が必要です。 条件と例外は、既定のポリシーでは使用できません (既定のポリシーはすべての受信者に適用されます)。 条件や例外には次のプロパティを使用できます:

- **ユーザー**: 1 つ以上のメールボックス、またはorganization内のメール ユーザー。
- **グループ**:
    - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
    - 指定した Microsoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
- **ドメイン**: Microsoft 365 で構成されている 1 つ以上の[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)。 受信者のプライマリ メール アドレスは、指定したドメイン内にあります。

各条件や例外は 1 回しか使用できませんが、条件や例外には複数の値を含めることができます:

- **同じ条件や例外**に複数の**値**がある場合は、OR ロジック (たとえば、*&lt;recipent1&gt;* または *&lt;recipent2&gt;*) を使用します:

    - **条件**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーが適用されます。
    - **例外**: 受信者が指定した値の**いずれかに**一致する場合、ポリシーは適用されません。
- さまざまな**種類の例外**では、OR ロジック (たとえば、*&lt;recipient1&gt;* または *&lt;group1 のメンバー&gt;*、または *&lt;domain1のメンバー&gt;*) を使用します。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。
- さまざまな**種類の条件**で AND ロジックが使用されます。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

    - ユーザー: `romain@contoso.com`
    - グループ: 役員

    ポリシーは、役員グループのメンバーである場合`romain@contoso.com`、 に適用されます。 それ以外の場合、ポリシーは適用されません。

#### スパム対策ポリシーの一括苦情しきい値 (BCL)

Microsoft 365 は、一括苦情レベル (BCL) の値を一括送信者からの受信メッセージに割り当てます。 一括送信者からのメッセージは、 *一括メールまたは灰色のメール* とも呼 *ばれます*。

BCL の詳細については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。

ヒント

既定では、PowerShell の設定 *MarkAsSpamBulkMail* のみが、`On` のスパム対策ポリシーにされます。 この設定は、 **一括準拠レベル (BCL) がフィルター処理の判定に達したか、または超過した** 結果に大きく影響します。

- ***MarkAsSpamBulkMail* is On**:閾値を超えるBCLはスパムと認定され、 **Bulk compliantレベル(BCL)がフィルタリングを達成または超** えた場合のアクションがメッセージに対して行われます。
- ***MarkAsSpamBulkMail* がオフ:** メッセージに BCL がスタンプされますが、*一括準拠レベル (BCL) が満たされているか*、フィルター処理の判定を超えた場合はアクションは実行**されません**。 実際には、BCL のしきい値と **一括準拠レベル (BCL) がフィルター処理の判定アクションを満たしているか、超過した** 場合は関係ありません。

#### スパム対策ポリシーのスパム プロパティ

**[テスト モード**] 設定、[**スパム スコアの増加**] 設定、および [**スパムとしてマーク**する] 設定のほとんどは、スパム対策ポリシーの高度なスパム フィルター処理 (ASF) の一部です。

これらの設定は、既定では既定のスパム対策ポリシーや、Standardまたは厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では構成されません。

ASF 設定の詳細については、「 [スパム対策ポリシーの高度なスパム フィルター (ASF) 設定」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。

このカテゴリで使用できるその他の設定は次のとおりです。

- **特定の言語が含まれています**: 指定された言語のメッセージは、自動的にスパムとして識別されます。
- **これらの国から**: 指定した国からのメッセージは、自動的にスパムとして識別されます。

これらの設定は、既定では既定のスパム対策ポリシーや、Standardまたは厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)では構成されません。

#### スパム対策ポリシーでのアクション

- カスタムスパム対策ポリシーと既定のスパム対策ポリシーでは、スパム フィルター判定に使用できるアクションを次の表に示します。

    - チェック マーク (✔) は、アクションが使用可能であることを示します (すべてのアクションがすべての評決で使用できるわけではありません)。
    - チェック マークの後のアスタリスク (^\*^) は、スパム フィルター判定の既定のアクションを示します。

    | アクション | スパム | 高信頼度スパム | フィッシング詐欺 | 高信頼度フィッシング詐欺 | バルク |
    | --- | --- | --- | --- | --- | --- |
    | **[迷惑メール Email フォルダーにメッセージを移動**する]: メッセージはメールボックス内の迷惑メール Email フォルダーに配信されます。¹ | ✔^\*^ | ✔^\*^ | ✔ | ² | ✔^\*^ |
    | **X-ヘッダーを追加する**: X-ヘッダーをメッセージ ヘッダーに追加し、そのメッセージをメールボックスに配信します。  [この X ヘッダーの **追加] テキスト** ボックスに X ヘッダー フィールド名 (値ではなく) を入力します。 **迷惑メール**と**高信頼スパム**判定の場合、メッセージは [迷惑メール] Email フォルダーに移動されます。¹ ² | ✔ | ✔ | ✔ |  | ✔ |
    | **件名行の先頭にテキストを追加する**: メッセージの件名行の先頭にテキストを追加します。 メッセージはメールボックスに配信され、[迷惑メール] フォルダーに移動されます。¹ ²  このテキスト ボックスを使用して、使用可能な **プレフィックスの件名行にテキストを** 入力します。 | ✔ | ✔ | ✔ |  | ✔ |
    | **[メッセージをメール アドレスにリダイレクトする]:** メッセージを本来の受信者の代わりに他の受信者に送信します。  [ **このメール アドレスにリダイレクト** する] ボックスで受信者を指定します。 | ✔ | ✔ | ✔ | ✔ | ✔ |
    | **[メッセージの削除]:** 添付ファイルすべてを含め、メッセージ全体が確認なしで削除されます。 | ✔ | ✔ | ✔ |  | ✔ |
    | **[メッセージを隔離する]:** メッセージを本来の受信者に送信せず、検疫に送信します。  [検疫ポリシーの*選択*] ボックスに表示されるスパム フィルター判定の既定の**検疫ポリシー**を選択または使用します。⁴ 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。  [この日数の検疫でスパムを保持する] ボックスで、メッセージを **検疫に保持する期間を** 指定します。 | ✔ | ✔ | ✔^\*^ | ✔ ^\*^ ⁵ | ✔ |
    | **アクションなし** |  |  |  |  | ✔ |

    ¹ Microsoft 365 では、メール フロー配信エージェントを使用して、迷惑メール Email フォルダーにメッセージをルーティングします。 メールボックス内の迷惑メール ルールは使用されません。 PowerShell の *Set-MailboxJunkEmailConfiguration* コマンドレットの **Enabled** パラメーター Exchange Online、クラウド メールボックス内のメール フローには影響しません。 詳細については、「[メールボックスの迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)」を参照してください。

    ² **信頼度の高いフィッシングの**場合、**メッセージを迷惑メール Email フォルダーに移動**するアクションは事実上非推奨です。 [**迷惑メール Email フォルダーにメッセージを移動**する] アクションを選択できる場合がありますが、信頼度の高いフィッシング メッセージは常に検疫されます (**検疫メッセージ**の選択と同じです)。

    ² この値を[メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/policy-and-compliance/mail-flow-rules/mail-flow-rules)の条件として使用すると、(Exchange Onlineではなく) オンプレミスの Exchange 環境でのみメールボックスのメッセージをフィルター処理またはルーティングできます。

    ⁴ スパム フィルター判定で既定でメッセージが検疫される場合 (ページにアクセスしたときに**検疫メッセージ** が既に選択されている)、[ **検疫ポリシーの選択** ] ボックスに既定の検疫ポリシー名が表示されます。 スパム フィルター判定のアクションを *[検疫メッセージ]* に**変更**した場合、既定では [**検疫ポリシーの選択**] ボックスは空白になります。 空白の値は、その判定の既定の検疫ポリシーが使用されることを意味します。 後でスパム対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。 スパム フィルター判定に既定で使用される検疫ポリシーの詳細については、「 [スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

    ⁵ 受信者は、検疫ポリシーの構成方法に関係なく、高信頼フィッシングとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、信頼度の高いフィッシングとして検疫されたメッセージのリリースのみを *要求* できます。
- **一括移動が有効になっている** (現在プレビュー中): トグルを **On** にスライドして、サポートされているバージョンの Outlook で一 **括** メールとしてタグを付け、 **一括メールしきい** 値を下回る一括メールをメールボックスの **[プロモーション** ] フォルダーに配信します。 詳細については、「 [BCL しきい値の下の一括メールをプロモーション フォルダーに配信する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about#deliver-bulk-mail-below-the-bcl-threshold-to-the-promotions-folder)」を参照してください。
- **アクションを実行する組織内メッセージ**: スパム フィルター処理と対応する判定アクションを内部メッセージ (organization内のユーザー間で送信されるメッセージ) に適用するかどうかを制御します。 スパム フィルターの判定に対して指定されたアクションは、内部ユーザー間で送信されたメッセージに対して実行されます。 使用できる値は次のとおりです:

    - **既定値**: 既定値。 この値は、[ **信頼度の高いフィッシング メッセージ**] を選択する場合と同じです。
    - **なし**
    - **信頼度の高いフィッシング メッセージ**
    - **フィッシングと信頼度の高いフィッシング メッセージ**
    - **すべてのフィッシングと信頼度の高いスパム メッセージ**
    - **すべてのフィッシングおよびスパム メッセージ**

    既定のスパム対策ポリシーおよびStandardおよび厳密な事前設定されたセキュリティ ポリシーで使用される既定値については、**スパム対策ポリシー設定**のエントリ[に対してアクションを実行する組織内メッセージに関する](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)ページを参照してください。
- **スパムを指定した日数隔離しておく**: スパム対策フィルター判定のアクションとして **[メッセージを検疫]** を選択した場合に、メッセージを検疫に保持する期間を指定します。 期間の有効期限が切れると、メッセージは削除され、回復できません。 有効な値は 1 日から 30 日です。

    既定のスパム対策ポリシーで使用される既定値と、Standardと厳密な事前設定されたセキュリティ ポリシーで使用される既定値については、「スパム**対策ポリシー設定**」[の「この多くの日の検疫でスパムを保持する](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」エントリを参照してください。

    ヒント

    この設定では、**フィッシング対策** ポリシーによって検疫されたメッセージが保持される期間も制御します。 詳細については、「 [検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)」を参照してください。

##### スパム対策ポリシーでの 0 時間自動消去 (ZAP)

フィッシング用の ZAP とスパム用の ZAP は、Exchange Onlineメールボックスに配信された*後*、メッセージに対して動作できます。 既定では、フィッシング用の ZAP とスパムの ZAP がオンになり、オンのままにしておくことをお勧めします。 詳細については、以下を参照してください:

- [フィッシングの 0 時間自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-phishing)
- [信頼度の高いフィッシングのための 0 時間自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-high-confidence-phishing)
- [スパムの 0 時間自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-for-spam)

##### スパム対策ポリシーの検疫ポリシー

スパム対策ポリシーの検疫判定の場合、検疫ポリシーでは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

#### スパム対策ポリシーでリストを許可およびブロックする

スパム対策ポリシーには、特定の送信者またはドメインを許可またはブロックするための次の一覧が含まれています。

- 許可される送信者の一覧
- 許可されるドメインの一覧
- ブロックされた送信者の一覧
- ブロックされたドメインの一覧

既定では、これらのリストは既定のスパム対策ポリシーでは構成されません。 Standardまたは厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)でリストを構成することはできません。

次の機能は、主にこれらのリストを置き換えます。

- ドメインと電子メール アドレスのブロック エントリの作成に関するページの [ドメインとメール アドレスのエントリをブロックします](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-block-entries-for-domains-and-email-addresses)。

    ヒント

    ユーザーがブロックされたメール アドレスまたはドメインにメールを *送信* できるようにするには、スパム対策ポリシーでブロックされた送信者またはブロックされたドメイン リストを使用します。 テナント許可/ブロック リストのドメインとメール アドレスのエントリをブロックすると、ユーザーがブロックされたメール アドレスまたはドメインに電子メールを *送信* することもできなくなります。
- [Microsoft Defender ポータルの \[申請\] ページから](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft) Microsoft に適切な電子メールを報告する ([テナント許可/ブロック リスト] に必要な一時的なエントリを作成する、**類似の属性を持つ電子メールを許可**する] を選択できます)。

    重要

    許可された送信者リストまたは許可されたドメイン リスト内のエントリからのメッセージは、ほとんどの電子メール保護 (マルウェアと高信頼フィッシングを除く) と [電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about) チェック (SPF、DKIM、DMARC) をバイパスします。 許可された送信者リストまたは許可されたドメイン リスト内のエントリにより、攻撃者が受信トレイにメールを正常に配信するリスクが高くなります。その場合は、フィルター処理されます。 これらのリストは、一時的なテストにのみ最適です。

    許可されるドメインの一覧に共通ドメイン (microsoft.com や office.com など) を追加しないでください。 攻撃者は、これらの一般的なドメインからorganizationにスプーフィングされたメッセージを簡単に送信できます。

    2022 年 9 月の時点で、organizationの[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)で許可されている送信者、ドメイン、またはサブドメインは、スパム フィルター処理をスキップするために電子メール認証チェックに合格する必要があります。

    許可されたドメイン エントリを一覧に長期間保持する場合は、SPF レコードがドメインの電子メール ソースで最新の状態であり、DMARC レコード内のポリシーが `p=reject` に設定されていることを確認するように送信者に指示します。

#### スパム対策ポリシーの優先順位

事前設定されたセキュリティ ポリシーが[有効になっている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合は、カスタムスパム対策ポリシーまたは既定のポリシーの前に、Standardと厳密な事前設定されたセキュリティ ポリシーが適用されます。 複数のカスタムスパム対策ポリシーを作成する場合は、ポリシー アプリケーションの順序を指定できます。 ポリシー処理は、最初の対象ポリシー (その受信者の優先度が最も高いポリシー) を適用した後、適格な受信者に対して停止します。

優先順位の順序と複数のポリシーの評価方法の詳細については、「[電子メール保護の順序と優先順位」および](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)[「事前設定されたセキュリティ ポリシーやその他のポリシーの優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)」を参照してください。

### 既定のスパム対策ポリシー

すべてのorganizationには、Default という名前の組み込みのスパム対策ポリシーがあり、次のプロパティがあります。

- ポリシーは既定のポリシー (**IsDefault** のプロパティが `True` の値になっている) であり、既定のポリシーを削除することはできません。
- ポリシーは、organization内のすべての受信者に自動的に適用され、オフにすることはできません。
- ポリシーは常に最後に適用されます ( **[優先度** ] の値は **[最低]** であり、変更することはできません)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-protection-faq"} -->
## スパム対策保護に関する FAQ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq
- Service: defender-office-365
- Article date: 2026-07-24
- Summary: 管理者は、クラウド メールボックスを使用する Microsoft 365 組織のスパム対策保護に関してよく寄せられる質問と回答を表示できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

**適用対象**

- [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)
- [Microsoft Defender for Office 365 プラン 1 およびプラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

この記事では、クラウド メールボックスを使用する Microsoft 365 組織のスパム対策保護に関してよく寄せられる質問と回答について説明します。

検疫に関する質問と回答については、「[検疫に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-faq)」を参照してください。

マルウェア対策保護に関する質問と回答については、「 [よく寄せられる質問: マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq)」を参照してください。

なりすまし対策保護に関する質問と回答については、「 [なりすまし対策保護に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-faq)」を参照してください。

### 既定では、スパムとして検出されたメッセージはどうなりますか?

- **受信メッセージ:** ほとんどのスパムは、ソース電子メール サーバーの IP アドレスに基づいて、サービスのエッジで接続フィルター処理によって検出されます。 スパム対策ポリシー (スパム フィルター ポリシーまたはコンテンツ フィルター ポリシーとも呼ばれます) は、メッセージを一括、スパム、高信頼スパム、フィッシング、または信頼度の高いフィッシングとして検査および分類します。

    スパム対策ポリシーは、Standardおよび厳格な事前設定されたセキュリティ ポリシーで使用されます。 特定のユーザー グループに適用されるカスタムスパム対策ポリシーを作成できます。 また、既定のスパム対策ポリシーは、Standardと厳密な事前設定されたセキュリティ ポリシーまたはカスタム ポリシーで指定されていないすべての受信者に適用されます。

    既定では、スパムとして識別されたメッセージは、Standardの事前設定されたセキュリティ ポリシー、カスタムスパム対策ポリシー (構成可能)、および既定のスパム対策ポリシー (構成可能) によって迷惑メール Email フォルダーに移動されます。 厳密な事前設定されたセキュリティ ポリシーでは、スパム メッセージは検疫されます。

    詳細については、「 [スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) 」と「 [推奨されるスパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

    重要

    すべてのクラウド メールボックスの組み込みセキュリティ機能がオンプレミスの Exchange メールボックスを保護する環境では、クラウドからスパム フィルター処理の判定を認識するために、オンプレミスの Exchange organizationで Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を構成する必要があります。 詳細については、「[クラウドで検出されたスパムをオンプレミスのメールボックスの迷惑メール Email フォルダーに配信する](https://learn.microsoft.com/ja-jp/exchange/standalone-eop/configure-eop-spam-protection-hybrid)」を参照してください。

    オンプレミス Exchange のルールと一致するように Microsoft 365 でルールを手動で作成した後、ルールはハイブリッド環境でレプリケートされます。
- **送信メッセージ:** メッセージは [、リスクの高い配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about) を介してルーティングされるか、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) で送信者に返されます。 詳細については、「 [送信スパム保護](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)」を参照してください。

### 0 日間のスパムバリアントとは何ですか。また、サービスによってどのように処理されますか?

0 日間のスパムバリアントは、最初の世代で、以前は不明だったスパムのバリエーションであり、キャプチャまたは分析されたことがないため、スパム対策フィルターではまだ検出できません。 0 日間のスパム サンプルがスパム アナリストによってキャプチャおよび分析された後、スパム分類基準を満たしている場合、スパム対策フィルターが更新されて検出され、"ゼロデイ" とは見なされなくなります。

注:

0 日間のスパムバリアントである可能性のあるメッセージを受け取った場合は、「メッセージとファイルを Microsoft に報告する」で説明されているいずれかの方法を使用して [、Microsoft にメッセージを送信してください](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)。

### スパム対策保護を提供するサービスを構成する必要はありますか?

その必要はありません。 既定のスパム対策ポリシーは、サービスにサインアップしてドメインを追加した後、Microsoft 365 organizationのすべての現在および将来のクラウド受信者を保護します。

管理者は、次の方法を使用して、スパム対策保護をさらに強化できます。

- ユーザーをStandardに追加し、セキュリティ ポリシーを事前に設定します。
- 既定のスパム対策ポリシーで既定のスパム フィルター設定を編集します。
- organization内の指定したユーザー、グループ、またはドメインに適用されるスパム対策ポリシーを作成します。

詳細については、次の記事を参照してください。

- [推奨されるスパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)
- [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)
- [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)

### スパム対策ポリシーを変更した場合、変更が有効になるにはどのくらいの時間がかかりますか?

変更は、保存後に有効になるまでに最大 1 時間かかる場合があります。

### スパム対策ポリシーのスコープを設定するために使用される配布グループを変更した場合、追加または削除されたグループ メンバーの変更が有効になるにはどのくらいの時間がかかりますか?

既存のポリシーのスコープ設定に使用されるグループにユーザーを追加すると、ポリシーの適用が遅れる可能性があります。 この遅延は、ポリシー更新の待機時間が原因ではありません。 代わりに、グループ メンバーシップの拡張とキャッシュの待機時間が原因で遅延が発生します。 スパム対策およびその他の脅威ポリシー ルール オブジェクトは、メール フロー ルール (トランスポート ルールとも呼ばれます) Exchange によって使用されるのと同じルール エンジンに依存するため、同じグループ メンバーシップ評価動作を継承します。 ポリシーの変更を特定のユーザーに対して迅速に有効にする必要がある場合は、グループではなく個人にポリシーのスコープを設定します。

### バルク メールのフィルタリングは自動的に有効になりますか?

はい。 一括メールの詳細については、「 [迷惑メールと一括メールの違いとは」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about) と「 [一括苦情レベル (BCL)」を](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)参照してください。

### このサービスでは URL フィルター機能が提供されますか?

はい。サービスには、メッセージ内の URL をチェックする URL フィルターがあります。 既知のスパムまたは悪意のあるコンテンツに関連付けられている URL が検出された場合、メッセージはスパムとしてマークされます。

Office 365ライセンスのMicrosoft Defenderをお持ちのお客様は、安全なリンク保護も受けられます。 詳細については、「Office 365の[Microsoft Defenderの安全なリンク」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)参照してください。

### Microsoft 365 のお客様は、誤検知 (悪い) メッセージと誤検知 (適切な) メッセージを Microsoft に送信するにはどうすればよいですか?

「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

### スパム報告を取得できますか?

はい。 次の利用状況レポートを使用できます。

- [スパム検出レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#spam-detections-report)
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)
- [申請レポート (管理者)](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#submissions-report)
- [ユーザーが報告したメッセージ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#user-reported-messages-report)

### 誰かが私にメッセージを送って、私はそれを見つけることができません。 スパムとして検出された可能性があります。 調べるためのツールはありますか?

はい。メッセージ トレース ツールを使用すると、サービスを通過するときに電子メール メッセージに従って、何が起こったかを確認できます。 メッセージ トレース ツールを使用して、メッセージがスパムとしてマークされた理由を確認する方法の詳細については、「メッセージが [スパムとしてマークされたか」](https://learn.microsoft.com/ja-jp/exchange/monitoring/trace-an-email-message/message-trace-faq#was-a-message-marked-as-spam)を参照してください。

### ユーザーが送信スパムを送信した場合、サービスはメールをスロットル (レート制限) しますか?

特定の期間内 (1 時間あたりなど) にユーザーが送信したメールの半分以上がスパムとして識別された場合、ユーザーはメッセージの送信をブロックされます。 ほとんどの場合、送信スパムはリスクの高い配信プールを介してルーティングされます。これにより、通常の送信 IP プールがブロックリストに追加される確率が低下します。

送信スパムの送信や送信制限を超えたためにユーザーがブロックされると、通知が自動的に送信されます。 詳細については、「 [送信スパム保護](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-protection-about)」を参照してください。

### Microsoft 365 で Microsoft 以外のスパム対策プロバイダーとマルウェア対策プロバイダーを使用できますか?

はい。 MX レコードを Microsoft に直接ポイントすることをお勧めしますが、最初にメールを Microsoft 以外の場所にルーティングする正当なビジネス上の理由があることを認識しています。

- **受信**: MICROSOFT 以外のプロバイダーを指す MX レコードを変更し、配信のためにメッセージを Microsoft 365 にルーティングします。 詳細については、「Exchange Onlineの[コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。
- **送信**: Microsoft 365 から Microsoft 以外のプロバイダーへのスマート ホスト ルーティングを構成します。

### マイクロソフトには、フィッシング詐欺から自分を守る方法に関するドキュメントはありますか。

はい。 詳細については、「[インターネットでプライバシーを保護する](https://support.microsoft.com/windows/ffe36513-e208-7532-6f95-a3b1c8760dfa)」を参照してください。

### スパム メッセージおよびマルウェア メッセージの送信元に関する調査や、法執行機関への転送は行っていますか?

このサービスはスパムとマルウェアの検出と削除に焦点を当てていますが、特に危険なキャンペーンや損害を与えるキャンペーンを調査し、加害者を追及することがあります。 この追求には、法的およびデジタル犯罪ユニットと協力してボットネットを取り下げ、スパム送信者がサービスを使用できないようにする (送信メールを送信するために使用している場合)、その情報を刑事訴追のために法執行機関に渡すことがあります。

### メールが確実に配信されるようにするために役立つ送信メールのベスト プラクティスは何ですか?

[「外部送信者 - Microsoft 365 に送信されるメールのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-office-365/external-senders-mail-flow-troubleshooting#best-practices-for-bulk-emailing-to-microsoft-365-users)」のガイドラインと、送信メール メッセージを送信するためのベスト プラクティスを次のガイドラインに示します。

- **送信元メール ドメインは DNS で解決する必要があります**。たとえば、送信者がuser@fabrikamされている場合、ドメイン fabrikam は IP アドレス 192.168.43.10 に解決されます。

    送信側ドメインに A レコードがなく、DNS に MX レコードがない場合、サービスはメッセージの内容に関係なく、よりリスクの高い配信プールを介してメッセージをルーティングします。 高リスク配信プールの詳細については、「 [送信メッセージの高リスク配信プール](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-high-risk-delivery-pool-about)」を参照してください。
- **ソース メール サーバーには逆引き DNS (PTR) エントリが必要**です。たとえば、メール ソース IP アドレスが 192.168.43.10 の場合、逆引き DNS エントリは `43-10.any.icann.org`。
- **HELO/EHLO コマンドと MAIL FROM コマンドは一貫性があり、存在し、IP アドレスではなくドメイン名を使用する必要**があります。HELO/EHLO コマンドは、送信 IP アドレスの逆引き DNS と一致するように構成する必要があります。 この設定は、ドメインがメッセージ ヘッダーのさまざまな部分で同じ状態を維持するのに役立ちます。
- **DNS で適切な SPF レコードが設定されていることを確認**する: SPF レコードは、ドメインから送信されたメールが実際にそのドメインから送信され、なりすましされていないことを検証するためのメカニズムです。 SPF レコードの詳細については、以下のリンクを参照してください:

    - [カスタム クラウド ドメインの有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)
    - [ドメイン FAQ](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/domains-faq#how-can-i-validate-spf-records-for-my-domain)
- **DKIM でメールに署名し、緩やかな正規化を**使用して署名する: 送信者がドメイン キー識別メール (DKIM) を使用してメッセージに署名し、サービス経由で送信メールを送信する場合は、緩和されたヘッダー正規化アルゴリズムを使用して署名する必要があります。 strict ヘッダー正規化で署名することにより、メッセージがサービスを通過するときに署名が無効になる場合があります。
- **ドメイン所有者は、WHOIS データベースに正確な情報を含める必要があります**。この構成では、ドメインの所有者と、安定した親企業、連絡先ポイント、ネーム サーバーに入ることで、ドメインの所有者と連絡を取る方法を識別します。
- **送信バウンス メッセージの形式**: メッセージが配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) を生成する場合、送信者は [RFC 3464](https://www.ietf.org/rfc/rfc3464.txt) で指定されているバウンスの形式に従う必要があります。
- **存在しないユーザーのバウンスされたメール アドレスを削除**する: メール アドレスが使用されなくなったことを示す NDR を受け取った場合は、一覧から存在しないメール エイリアスを削除します。 メール アドレスは時間とともに変化し、ユーザーはメール アドレスを破棄することがあります。
- **Outlook.com のスマート ネットワーク データ サービス (SNDS) プログラムを使用**する: 詳細については、「 [スマート ネットワーク データ サービス](https://sendersupport.olc.protection.outlook.com/snds/)」を参照してください。

### スパム フィルタリングをオフにする操作方法

Microsoft 以外の保護サービスまたはデバイスを使用して、Microsoft 365 に配信される前にメールをスキャンする場合は、メール フロー ルール (トランスポート ルールとも呼ばれます) を使用して、受信メッセージのほとんどのスパム フィルター処理をバイパスできます。 手順については、「 [メール フロー ルールを使用してメッセージのスパム信頼レベル (SCL) を設定する」](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)を参照してください。 マルウェアと信頼度の高いフィッシング メッセージのスキャンはスキップできません。

Microsoft 以外の保護サービスまたはデバイスを使用して電子メールを Microsoft 365 に配信する前にスキャンする場合は、コネクタの拡張フィルター処理 ( *リストのスキップ*とも呼ばれます) も有効にして、Microsoft 365 の検出、レポート、調査機能でメッセージ ソースを正しく識別できるようにする必要があります。 詳細については、「 [コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)」を参照してください。

SecOps メールボックスまたはフィッシングシ ミュレーションのスパム フィルター処理をバイパスする必要がある場合は、メール フロー ルールを使用しないでください。 詳細については、「 [Microsoft 以外のフィッシング シミュレーションをユーザーに配信し、フィルター処理されていないメッセージを SecOps メールボックスに配信する」](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)を参照してください。

### 正当なメールにスパムとしてフラグが設定されたのはなぜですか?

正当な電子メールは、いくつかの理由でスパム ( *誤検知*) として誤ってフラグが設定される可能性があります。 次の表に、最も一般的な原因と、その原因について説明します。

| 原因 | 詳細 | 解決方法 |
| --- | --- | --- |
| **Email認証エラー** | メッセージが SPF、DKIM、または DMARC チェックに失敗したため、複合認証 (`compauth`) が失敗しました。 Microsoft 365 は、より高い疑いを持つ認証されていないメッセージを扱います。 | [SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、[DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、[DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure) が送信側ドメイン用に正しく構成されていることを確認します。 |
| **送信者評価** | 送信 IP アドレスまたはドメインは、過去のスパムの苦情、ブロックリスト エントリ、または低い送信ボリュームのために評判が低くなります。 | 送信 IP が Microsoft 以外のブロックリスト上にあるかどうかを確認します。 送信者の IP に有効な逆引き DNS (PTR) レコードがあることを確認します。 送信者が外部の場合は、[Microsoft SNDS](https://sendersupport.olc.protection.outlook.com/snds/) で評判をチェックするように依頼します。 |
| **メッセージ コンテンツ トリガー** | メッセージ本文、件名、または添付ファイルには、スパムに関連付けられている特性が含まれています。 例: <br>- 過剰なリンク<br>- URL 短縮子<br>- フォーム タグ<br>- 埋め込みスクリプト<br>- 画像のみのコンテンツ | メッセージの内容を確認します。 該当するスパム対策ポリシーで、コンテンツにフラグを設定できる [高度なスパム フィルター (ASF) 設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about) が有効になっているかどうかを確認します。 例: <br>- **空メッセージ**<br>- **HTML 内の Embed タグ**<br>- **HTML 内の JavaScript または VBScript** |
| **一括苦情レベル (BCL) のしきい値** | 送信者の BCL がスパム対策ポリシーで構成されたしきい値を満たしているか超えたため、メッセージは **一括** として分類されました。 一括メール ( *灰色のメール*とも呼ばれます) には、ユーザーが以前にオプトインしたニュースレター、プロモーション、マーケティングメールが含まれます。 | 一括メールはスパムと同じではありません。 この記事の「迷惑メール Email フォルダーに移動する一括メールを修正する方法」を参照してください。 |
| **ユーザーまたはorganizationのオーバーライド** | Exchange メール フロー ルール (トランスポート ルール)、スパム対策ポリシー、または Outlook の [ブロックされた送信者] リストは、送信者またはドメインをスパムとして扱うように構成されています。 | - の Exchange 管理センターの https://admin.exchange.microsoft.com/#/transportrules ページでメール フロー ルールを確認します。<br>- 該当するスパム対策ポリシーで、ブロックされている送信者/ドメインを確認します。<br>- ユーザーに対して、Outlook の **[ブロックされた送信者**] リストをチェックするように求めます。 |
| **Microsoft 以外のフィルター処理の干渉** | Microsoft 以外のメール セキュリティ サービスはメッセージを Microsoft 365 にルーティングしますが、元のソース IP 情報は失われます。 Microsoft 365 は、真のソースではなく中継局の IP アドレスを評価します。これにより、SPF と認証エラーが発生する可能性があります。 | 元のソース IP を保持するように、受信 [コネクタの拡張フィルター処理](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors) ( *リストのスキップ*とも呼ばれます) を構成します。 |

#### 誤検知を調査する方法

1. **メッセージヘッダーを確認する**: `X-Forefront-Antispam-Report` のヘッダーで一括苦情レベル(BCL)とフィルタリングの判定を確認してください。 SPF、DKIM、DMARC の結果の `Authentication-Results` ヘッダーを確認します。

    スパム対策ヘッダーの解釈の詳細については、「 [スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。
2. **メッセージ トレースを使用する**: [Exchange 管理センター](https://admin.exchange.microsoft.com)で、 **メール フロー**&gt;**Message トレース** に移動してメッセージを追跡し、フラグが設定されたフィルタールールまたはポリシーを確認します。
3. **脅威のエクスプローラーまたはリアルタイム検出** (Office 365にMicrosoft Defenderが必要) を確認する: [Threat エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用してメッセージを検索し、検出テクノロジ、配信アクション、オーバーライドの詳細を確認します。
4. **メッセージを Microsoft に送信する**: 分析のために誤検知を Microsoft に報告します。 詳細については、「[メッセージとファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。

#### 将来の誤検知を防ぐ方法

注意

許可リストは、攻撃者が悪意のあるメールを正常に配信するリスクが高く、それ以外の場合はフィルター処理されます。 必要な場合にのみ、エントリを慎重に許可するを使用します。 マルウェアまたは信頼度の高いフィッシングとして識別されたメッセージは、許可リスト エントリに関係なく、常にフィルター処理されます。

正当なメールにフラグが設定されないようにするには、次の方法 (優先順) を使用します。

1. **根本原因を修正する**: 誤検知が認証エラーによって引き起こされる場合は、SPF、DKIM、または DMARC 構成を修正します。 コンテンツが原因の場合は、送信者と協力してメッセージの内容を調整します。
2. **誤検知を報告する**: **Microsoft Defender ポータル**の [\[申請](https://security.microsoft.com)] ページを使用して、メッセージを Microsoft に送信します。 必要に応じて、Microsoft は [テナントの許可/ブロックリストに許可](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)エントリを作成します。 詳細については、「 [Microsoft に適切なメールを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)」を参照してください。
3. **テナント許可/ブロック リスト エントリを作成**する: Microsoft が申請を確認している間、送信者、ドメイン、または URL を一時的に許可します。 詳細については、「 [テナントの許可/ブロックリスト」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)。
4. **メールフロールール(** 注意して)を使いましょう:送信者が正当な送信者であると確信できる場合にのみ、特定の送信者からのスパムフィルタリングを回避するメールフロールールを作成しましょう。 詳細については、「 [メール フロー ルールを使用してメッセージ内の SCL を設定する](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)」を参照してください。

完全なステップ バイ ステップ ガイドについては、「 [正当なメールがブロックされる (誤検知) を処理する方法](https://learn.microsoft.com/ja-jp/defender-office-365/step-by-step-guides/how-to-handle-false-positives-in-microsoft-defender-for-office-365)」を参照してください。

### スパムと信頼度の高いスパムの違いは何ですか?

Microsoft 365のスパムフィルタリングは、メッセージの分類やその他のシグナルに基づき、受信メッセージを**スパム**または**高信頼スパム**として識別します。

#### 主な違い

| - | スパム | 高確度スパム |
| --- | --- | --- |
| **[信頼度]** | スパムである可能性が中程度です。 | スパムである可能性が高い。 |
| **既定のアクション (既定のポリシー)** | [迷惑メール] フォルダーに移動Email。 | [迷惑メール] フォルダーに移動Email。 |
| **既定のアクション (プリセット ポリシー Standard)** | [迷惑メール] フォルダーに移動Email。 | 検疫。 |
| **既定のアクション (厳密なプリセット ポリシー)** | 検疫。 | 検疫。 |
| **ユーザー上書き** | ユーザーは迷惑メール Emailから取得し、差出人セーフ リストに追加できます。 | ユーザーは迷惑メール Email (既定のポリシー) から取得することも、検疫 (プリセット ポリシー) からリリースを要求することもできます。 |
| **管理構成可能** | はい。 このアクションは、スパム対策ポリシーで構成できます。 | はい。 このアクションは、スパム対策ポリシーで構成できます。 |
| **一般的なトリガー** | プロモーション コンテンツ パターン、疑わしいリンク、低い送信者の評判。 | 既知のスパム署名、フィッシングに似た特性、埋め込みスクリプト、ASF ルールの一致 (たとえば、空のメッセージ、フォーム タグ、HTML の JavaScript)。 |

**スパム**と**信頼度の高いスパム**判定の両方に対するアクションは、スパム対策ポリシーで構成できます。 詳細については、「 [スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) 」と「 [推奨されるスパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

### 迷惑メール Email フォルダーに移動する一括メールを修正する方法

一括メール ( *灰色のメール*とも呼ばれます) には、ニュースレター、マーケティング メッセージ、およびユーザーが受信を選択したプロモーションが含まれます。 一括メールはスパムとは異なり、通常は正当な送信者から送信されますが、ボリュームとコンテンツの特性はスパムに似ている可能性があります。

Microsoft 365 は、各受信メッセージに [一括苦情レベル (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about) を割り当てます。 BCL 値の範囲は、0 (一括とは考えにくい) から 9 (一括の可能性が高い) です。 完全な BCL 値の内訳については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。

メッセージの BCL が、該当するスパム対策ポリシーで設定された**一括メールしきい値**を満たすか超えた場合、メッセージは**一括**として扱われ、構成されたアクションが適用されます (既定では、[迷惑メール Email フォルダーに移動します] )。

#### 手順 1: BCL のしきい値とメッセージ BCL を特定する

1. **現在の BCL しきい値を見つける**: 該当するスパム対策ポリシーの **一括メールしきい値** を確認します。 各ポリシーの種類の既定の BCL しきい値については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。 しきい値を表示する手順については、「[Microsoft Defender ポータルで一括送信者分析情報を開く](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight#open-the-bulk-senders-insight-in-the-microsoft-defender-portal)」を参照してください。
2. **メッセージの BCL 値を見つける**: メッセージ ヘッダーを調べて、 `X-Microsoft-Antispam` ヘッダーを探します。 `BCL:`値は、メッセージに割り当てられた一括苦情レベルを示します。 例:

    ```text
    X-Microsoft-Antispam: BCL:5;
    ```

#### 手順 2: 修正プログラムを選択する

状況に応じて、次の 1 つ以上の方法を使用します。

##### オプション A: BCL しきい値を調整する (organization全体のチューニングに推奨)

迷惑メール Email フォルダーに送信される正当な一括メッセージが多すぎる場合は、該当するスパム対策ポリシーで **BCL しきい値を上げます**。 値が大きいほど、一括として分類されるメッセージが少なくなります。 また、 [一括送信者分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight) を使用して、しきい値の変更を適用する前に、その影響をシミュレートすることもできます。 詳細については、「 [一括メールを調整する方法](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about#how-to-tune-bulk-email) 」および「 [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

注:

[Standardまたは厳密な事前設定されたセキュリティ ポリシーの設定は、これらのポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)に含まれる受信者のカスタムスパム対策ポリシー設定よりも優先されます。

##### オプション B: 一括メール アクションを変更する

既定では、一括しきい値を満たすメッセージは迷惑メール Email フォルダーに移動されます。 受信トレイに一括メールを配信する場合は、この **アクションを [アクションなし** ] に変更できます。 詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

- **Microsoft Defender ポータル**: スパム対策ポリシー &gt;**Actions** で&gt;**一括苦情レベル (BCL) が満たされているか超過した**アクションを **[アクションなし**] または別の優先アクションに設定します。
- **PowerShell**:

    ```powershell
    Set-HostedContentFilterPolicy -Identity "<Policy Name>" -BulkSpamAction NoAction
    ```

##### オプション C: 特定の一括送信者を許可する

問題が特定の送信者に限定されている場合:

1. **組織レベル: メッセージを迷惑メールとして報告しない**: のMicrosoft Defender ポータルの https://security.microsoft.com/reportsubmission ページを使用して、メッセージを誤検知として報告します。 送信中に、テナントの許可 [/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)で送信者の許可エントリを作成することもできます。 詳細については、「 [Microsoft に適切なメールを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)」を参照してください。
2. **ユーザー レベル: 差出人セーフ リストに追加**する: ユーザーは、Outlook またはOutlook on the webの **[差出人セーフ リスト] に送信者**を追加できます。 差出人セーフ リストからのメッセージは、迷惑メール Email フォルダーに配信されません。 詳細については、「[迷惑メール Email フィルターを使用して表示するメッセージを制御する」を参照してください](https://support.microsoft.com/office/274ae301-5db2-4aad-be21-25413cede077)。

    管理者は、PowerShell を使用して、クラウド メールボックスの [差出人セーフ リスト] に送信者を追加できます。 詳細については、「 [メールボックスでセーフリスト コレクションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#use-exchange-online-powershell-to-configure-the-safelist-collection-on-a-mailbox)」を参照してください。

注意

差出人セーフ リストにドメインを追加しないでください。 攻撃者は、フィルター処理されるドメインから電子メールを正常に配信する可能性があります。

##### オプション D: [プロモーション] フォルダーを使用する (プレビュー)

organizationで利用できる場合は、BCL しきい値を*下回*る一括メールを受信トレイではなく専用の**プロモーション** フォルダーにルーティングできます。

詳細については、「 [BCL しきい値の下の一括メールをプロモーション フォルダーに配信する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about#deliver-bulk-mail-below-the-bcl-threshold-to-the-promotions-folder)」を参照してください。

##### オプション E: 一括送信者分析情報を使用する

Microsoft Defender ポータルの**一括送信者分析情報**を使用して、organizationにメールを配信する一括送信者の上位を特定します。 この分析情報は、しきい値を許可、ブロック、または調整する送信者を特定するのに役立ちます。

詳細については、「 [一括送信者の分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight)」を参照してください。

#### 診断ワークフロー

一括メール ルーティングの問題を診断して修正するには、次のワークフローを使用します。

- **メールは迷惑メールフォルダに送られますか?**
    - **はい**:メッセージヘッダーでBCL値を確認してください。
        - **BCLはBCLの閾値より大きい**ため、メッセージはバルクとして分類されます。 修正するには、以下のいずれかの操作をしてください。
            - アンチスパムポリシーのBCL閾値を上げる(オプションA)。
            - バルクアクションを「アクションなし」に変更します(オプションB)。
            - 特定の送信者を許可します(オプションC)。
        - **BCLはBCLの閾値より低く、**バルクの問題ではありません。 スパムフィルタリングの結果をご覧ください:
            - 迷惑メールとして特定されました:なぜ私の正当なメールがスパムとしてフラグを立てられたのかをご覧ください。
            - ハイコンフィススパムとして特定されました。
    - **いいえ**:メールは正しく配信されています。

#### 関連する一括メール リソース

- [迷惑メールとバルク メールの違い](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about)
- [一括苦情レベル (BCL) の値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)
- [メールの一括フィルター処理を調整する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about#how-to-tune-bulk-email)
- [一括送信者の分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight)
- [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-spam-confidence-level-scl-about"} -->
## Spam Confidence Level - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-confidence-level-scl-about
- Service: defender-office-365
- Article date: 2026-08-03
- Summary: スパム信頼レベル(SCL)は、Microsoft 365のメッセージにアンチスパムフィルタリングが印を押す値です。 クラウド組織におけるSCLの価値観について学びましょう。

歴史的に、スパム信頼度(SCL)は、スパムフィルタリングがメッセージを良いか悪いか、あるいはスキップされたかを示すのに役立ちました。 スパムフィルタリングは、 `X-Forefront-Antispam-Report` ヘッダー内のメッセージにSCL値(-1、または0から9)をスタンプします。 SCL値が5以上の場合、一般的にそのメッセージが不良と見なされていることを示します。

フィルタリングスタックが進化し、特にメッセージ分類の拡大に伴い、SCL値はクラウド組織においてもはや同じ意味を持ちません。 *この値は*スパムフィルタリングがメッセージを**スパム**か**高信頼スパム**かを識別するものではなく、メッセージに対して取られる*行動も決定*しません。 スパムフィルタリングは分類やその他の信号を使ってこれらの判断を行うため、異なる判定のメッセージに同じSCL値が現れることがあります。

メッセージの処理方法を理解するには、メッセージヘッダー内の他の値を使います。 例えば、 `CAT` (カテゴリ)はメッセージをフィルタリングしたものを特定し、 `DIR` (方向性)はメッセージが内部的なものかどうかを示します。 詳細については、「[スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。 各判決に対するアンチスパムポリシーの対応については [、「アンチスパムポリシーのアクション](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#actions-in-anti-spam-policies)」を参照してください。

クラウドでは、SCLの主な用途は、メールフロールール(トランスポートルールとも呼ばれる)で、 [ほとんどのスパムフィルタリング(SCL -1)からバイパスを要求](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl) し、特定の基準に基づいてメッセージをスパムとして扱う(SCL 5または6)、または特定の基準に基づいてメッセージを高信頼スパムとして扱う(SCL 9)です。 しかし、ルールがバイパスを要求しても、メッセージに刻印された実際のSCL値が -1 示されないことがあります(例えば、評価されてスパムでないことを示す0や1など)。

SCL値の主な目的は、クラウドフィルタリングされたメッセージがオンプレミスのメールボックスに配信されるハイブリッド環境を含む*オンプレミ*スのExchangeサーバーをサポートすることです。 オンプレミスのExchangeでは、SCL値は以下のアンチスパム機能に対して意味を持ちます:

- 個々のサーバーのContent Filterエージェントで、削除、拒否、隔離の閾値を設定できます。
- 組織の迷惑メールの閾値。
- 個別のメールボックスの迷惑メールの閾値。
- SCL -1 Content Filterエージェントで処理されます(メッセージは無視されます)。

詳細については、[Exchangeスパム信頼レベル(SCL)閾値を](https://learn.microsoft.com/ja-jp/exchange/antispam-and-antimalware/antispam-protection/scl)ご参照ください。

スパムフィルタリングオーバーライドに関するトラブルシューティング情報については、「 [スパム判定オーバーライドの動作](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting#spam-verdict-override-behavior)」をご覧ください。 どのコンポーネントが特定のメッセージをフィルタリングしたかを特定するには、「 [どのコンポーネントがメッセージをフィルタリングしたかを判定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-troubleshooting#determine-which-component-filtered-the-message)する」をご覧ください。

バルク苦情レベル(BCL)は、悪質な大量メール(グレー *メール*とも呼ばれる)を特定します。 BCL 値が高いほど、メッセージが望ましくないスパムのような動作を示す可能性が高いことを示します。 スパム対策ポリシーで BCL しきい値を構成します。 詳細については、以下の記事を参照してください。

- [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)
- [バルク苦情レベル (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)
- [迷惑メールとバルク メールの違い](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about)

[Image: LinkedIn Learning の短いアイコン。]**Microsoft 365 は初めてですか?** LinkedIn Learning が提供する **Microsoft 365 管理者と IT 担当者**向けの無料ビデオ コースをご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spam-spam-vs-bulk-about"} -->
## 迷惑メールとバルク メールの違い - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-spam-vs-bulk-about
- Service: defender-office-365
- Article date: 2024-07-25
- Summary: 管理者は、Microsoft 365 の迷惑メール (スパム) と一括メール (灰色のメール) の違いについて学習できます。

クラウド メールボックスを持つすべての組織では、"迷惑メールと一括メールの違いは何ですか?この記事では、その違いについて説明し、使用可能なコントロールについて説明します。

- **迷惑メール** はスパムです。これは、一方的で普遍的に望ましくないメッセージです (正しく識別された場合)。 Microsoft 365 は、ソース電子メール サーバーの評判に基づいてスパムを拒否します。 ソース IP 検査に合格したメッセージは、スパム フィルター処理を通じて続行されます。 メッセージがスパム フィルター処理によって **[迷惑メール]** または [ **信頼度の高いスパム** ] として分類されている場合、メッセージの動作は、メッセージを検出した判定とスパム対策ポリシーによって異なります。

    既定のスパム対策ポリシーと、Standardと厳密な[事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシーでスパムと高信頼のスパム メッセージに対して実行される既定のアクションについては、**スパム対策ポリシー設定**の**スパム**と[高信頼スパム](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings) エントリを参照してください。

    既定のスパム対策ポリシーとカスタムスパム対策ポリシーでは、スパム フィルターの判定に対して実行するアクションを構成できます。 手順については、「 [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

    スパム フィルター判定に同意しない場合は、「メッセージとファイルを Microsoft に報告する」で説明されているように、いくつかの方法でメッセージをスパムまたは適切なメッセージとして [Microsoft に](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)報告できます。
- **バルクメール** (*グレーメール*としても知られています) は、もう少し分類が困難です。 迷惑メールは常に脅威であるのに対し、多くの場合、バルクメールは1回限りの広告、またはマーケティングメッセージです。 バルクメールメッセージを必要としている (実際に、あえてサインアップしてバルクメールを受信する）ユーザもいます。一方、バルクメールをスパムだと感じるユーザもいます。 たとえば、Contoso Corporation から広告メッセージを受信したり、サイバーセキュリティに関する今後の会議への招待を受け取ったりするユーザーもいますが、他のユーザーは、これらの同じメッセージをスパムと見なします。

    一括メールの識別方法の詳細については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。

### バルク メールの管理方法

バルクメールへの反応が多様であるため、すべての組織に適用される汎用的なガイダンスはありません。

スパム対策ポリシーには、一括メールをスパムとして識別するために使用される既定の BCL しきい値と、それらの一括メッセージに対して実行する特定のアクションがあります。 詳細については、次の記事を参照してください。

- [バルク苦情レベル (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)
- [スパム対策ポリシーを構成します](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)。
- [スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)

見落としやすいもう 1 つのオプション: ユーザーが一括メールの受信について苦情を申し立て、メッセージがスパム フィルター処理に合格した信頼できる送信者からのメッセージである場合は、ユーザーに一括メール メッセージの登録解除オプションをチェックさせます。

### 一括メールを調整する方法

管理者は、[推奨される一括しきい値](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)に従うか、organizationのニーズに合った一括しきい値を選択できます。

#### Microsoft 365 で一括メールを調整する

クラウド メールボックスを持つすべての組織では、一括送信者の分析情報は、スパム対策ポリシーの現在の BCL しきい値で大量のメールが一括として識別されたことを示し、BCL しきい値の変更に基づいて、識別された一括メールと許可された一括メールをシミュレートします。

詳細については、「 [一括送信者の分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-senders-insight)」を参照してください。

#### Microsoft Defender for Office 365 プラン 1またはプラン 2 で一括メールを調整する

Microsoft 365 organizationに Defender for Office 365 プラン 1 またはプラン 2 (アドオン サブスクリプションに含まれているか、アドオン サブスクリプションに含まれている) がある場合は、[脅威保護状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)を使用して、必要な一括送信者と不要な一括送信者を特定できます。

1. [ **脅威保護の状態** ] レポートを https://security.microsoft.com/reports/TPSAggregateReportATPで開きます。
2. [**Email &gt;スパム別にデータを表示する]** と [**検出テクノロジ別のグラフの内訳]** を選択します。
3. [ **Filter]** を選択します。 開いた **[フィルター]** ポップアップで、[**検出**] セクションで [**一括**] のみを選択します。

    **[一括苦情レベル**] スライダーを使用して、BCL 値による一括検出を調整します。

    **[フィルター]** ポップアップが完了したら、[適用] を選択**します**。
4. **[脅威保護の状態**] ページに戻り、最初の列の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、グラフの下の詳細テーブルから一括メッセージのいずれかを選択します。

    開いたメッセージの詳細ポップアップでポップアップの上部にある [**電子メール エンティティを開く**] を選択して、[Office 365のMicrosoft Defenderの \[Email エンティティ\] ページでメッセージの詳細を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)表示します。
5. 必要な一括送信者と不要な一括送信者を特定したら、既定のスパム対策ポリシーとカスタムスパム対策ポリシーで一括しきい値を調整します。 一部の一括送信者が一括しきい値に収まらない場合は、 [分析のためにメッセージを Microsoft に報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)します。

#### Defender for Office 365 Plan 2 を使用して組織の一括メールを調整する

2022 年 9 月の時点で、Office 365 プラン 2 のお客様向けのMicrosoft Defenderは[、高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)から BCL にアクセスできます。 この機能を使用すると、管理者は、organizationにメールを送信したすべての一括送信者、対応する BCL 値、受信したメールの量を確認できます。 Email & **コラボレーション** スキーマの **EmailEvents** テーブルの他の列を使用して、一括送信者にドリルダウンできます。 詳細については、「 [EmailEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailevents-table)」を参照してください。

たとえば、Contoso がスパム対策ポリシーで一括しきい値を 7 に設定した場合、BCL 値が 6 以下の場合、Contoso の受信者は受信トレイ内のすべての送信者から電子メールを受信します。 管理者は、次のクエリを実行して、organization内のすべての一括送信者の一覧を取得できます。

```console
EmailEvents
| where BulkComplaintLevel >= 1 and Timestamp > datetime(2022-09-XXT00:00:00Z)
| summarize count() by SenderMailFromAddress, BulkComplaintLevel
```

このクエリを使用すると、管理者は必要な送信者と不要な送信者を特定できます。 一括送信者に一括しきい値を超える BCL スコアがある場合、管理者は [送信者のメッセージを Microsoft に報告して分析](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)できます。 このアクションにより、テナント許可/ブロック リストの許可エントリとして送信者も追加されます。

Defender for Office 365 プラン 2 を使用していない組織は、Office 365 プラン 2 のMicrosoft Defender XDRの機能を無料で試すことができます。 https://security.microsoft.com/atpEvaluationで 90 日間の Defender for Office 365評価を使用します。 [こちら](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)からサインアップできるユーザーと試用版の使用条件の詳細について参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/anti-spoofing-spoof-intelligence"} -->
## Microsoft Defender for Office 365でのスプーフィング インテリジェンスの分析情報の確認と管理 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Microsoft 365でスプーフィング インテリジェンスを確認して管理し、正当なスプーフィングされた送信者を特定し、スプーフィング対策保護を強化する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、受信メール メッセージはスプーフィングから自動的に保護されます。 Microsoft 365 では、組織全体のフィッシング対策の一環として**スプーフィング インテリジェンス**が使用されます。 詳細については、「[なりすまし対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)」を参照してください。

送信者がメール アドレスになりすました場合、送信者は組織のドメインの 1 つのユーザーであるか、組織に電子メールを送信する外部ドメインのユーザーである可能性があります。 送信者になりすましてスパムやフィッシングメールを送信する攻撃者はブロックする必要があります。 しかし、正当な送信者がなりすましを行うシナリオもあります。 例:

- 内部ドメインのスプーフィングに関する正当なシナリオ:

    - Microsoft 以外の送信者が貴社のドメインを使って組織内のユーザーに一括メールを送信することがあります（例：社内アンケートなど）。
    - 外部企業は、広告または製品の更新を生成して送信します。
    - アシスタントは、組織内の別のユーザーの電子メールを定期的に送信する必要があります。
    - 内部アプリケーションは電子メール通知を送信します。
- 外部ドメインのスプーフィングに関する正当なシナリオ:

    - 送信者はメーリング リスト (ディスカッション リストとも呼ばれます) にあり、メーリング リストは元の送信者からのメールをメーリング リストのすべての参加者に中継します。
    - 外部企業は、別の会社 (例えば、自動化されたレポートやサービスとしてのソフトウェア企業など) に代わって電子メールを送信します。

Microsoft Defender ポータルの*スプーフィング インテリジェンスの分析情報*を使用して、[メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about) (SPF、DKIM、または DMARC) チェックに合格しないメールを正当に送信するなりすまし送信者をすばやく特定し、手動で許可します。

既知の送信者が既知の場所からなりすましのメッセージを送信できるようにすることで、誤検知（正常なメールが不正と判定されること）を減らせます。 許可されたなりすましの送信者を監視して、安全でないメッセージが組織に到着するのを防ぐことができるセキュリティの追加レイヤーを作成します。

スプーフィング インテリジェンスの分析情報を使用して、スプーフィング インテリジェンスによって許可されたスプーフィングされた送信者を確認し、特定の許可されたスプーフィングされた送信者を手動でブロックすることもできます。

以降のセクションでは、Microsoft Defender ポータルと PowerShell でスプーフィング インテリジェンスの分析情報を使用する方法について説明します。

注:

- スプーフィング インテリジェンスによって検出されたなりすまし送信者のみが、この分析情報に表示されます。 DMARC ポリシーが "`p=reject`" または "`p=quarantine`" に設定されているドメインでDMARCに失敗したメッセージは、このインサイトには表示されません。 これらのメッセージは、**フィッシング対策ポリシーのスプーフィング保護設定**にある[メッセージがスプーフィングとして検出された場合は DMARC レコード ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)設定に基づいて処理されます。
- スプーフ インテリジェンスのインサイトで許可またはブロックの判定を上書きすると、なりすまし送信者は手動の許可またはブロック エントリになり、 にある **テナントの許可/ブロック リスト** ページの https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem タブにのみ表示されます。 また、スプーフィング インテリジェンスで検出される前に、手動でなりすまし送信者の許可またはブロック エントリを作成することもできます。 詳細については、「[テナント許可/ブロック リストのなりすまし送信者](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#spoofed-senders-in-the-tenant-allowblock-list)」を参照してください。
- スプーフィング インテリジェンス分析情報の**アクション**値の "**許可**" または "**ブロック**" は、スプーフィング*検出* (Microsoft 365 がメッセージをなりすましと識別したかどうか) を示します。 **アクション**値は、メッセージの全体的なフィルター処理に必ずしも影響しません。 たとえば、誤検知を避けるために、悪意がないと判断されたなりすましメッセージは配信されることがあります。
- スプーフィング インテリジェンス分析情報には、7 日間分のデータが表示されます。 Exchange Online PowerShell では、**Get-SpoofIntelligenceInsight** コマンドレットに 30 日分のデータが表示されます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[テナントの許可/ブロック リスト]** ページの **[なりすまし送信者]** タブに直接移動するには、https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem を使用します。 **[スプーフィング インテリジェンス分析情報]** ページに直接移動するには、https://security.microsoft.com/spoofintelligence を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *なりすまし送信者を許可またはブロックする、またはスプーフィング インテリジェンスを有効または無効にする*には、次のいずれかの役割グループのメンバーである必要があります。
            - **組織の管理**
            - **セキュリティ管理者**および**表示限定の構成**または**表示限定の組織管理**。
        - *スプーフィング インテリジェンス分析情報への読み取り専用アクセス*: **グローバル閲覧者**、**セキュリティ閲覧者**、または**表示限定の組織管理**役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- スプーフィング インテリジェンスを含むフィッシング対策ポリシーの推奨設定については、「[すべてのクラウド メールボックスのフィッシング詐欺対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-for-all-cloud-mailboxes)」を参照してください。
- フィッシング詐欺対策ポリシーでスプーフィング インテリジェンスを有効または無効にします。 スプーフィング インテリジェンスは既定で有効になっています。 詳細については、以下の記事を参照してください。

    - [Microsoft Defender for Office 365 がない場合にフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)
    - [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)

### Microsoft Defender ポータルでスプーフィング インテリジェンス分析情報を検索する

#### スプーフィング インテリジェンスの分析情報を開く

Microsoft Defender ポータルでスプーフィング インテリジェンスの分析情報を開くには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**[ルール]** セクションの &gt;&gt;&gt;**[テナントの許可/ブロック リスト]** に移動します。 または、**[テナントの許可/ブロック リスト]** ページに直接移動するには、https://security.microsoft.com/tenantAllowBlockList を使用します。
2. **[なりすまし送信者]** タブを選択します。
3. [ **スプーフィングされた送信者** ] タブには、スプーフィング インテリジェンスの分析情報が次の図のように表示されます。

    [Image: フィッシング詐欺対策ポリシー ページのスプーフィング インテリジェンス分析情報]

    分析情報には、次の 2 つのモードがあります。

    - **分析情報モード**: スプーフィング インテリジェンスが有効になっている場合、過去 7 日間にスプーフィング インテリジェンスによって検出されたメッセージの数が分析情報に表示されます。
    - **What if モード**: スプーフィング インテリジェンスが無効になっている場合、過去 7 日間にスプーフィング インテリジェンスが検出していた*可能性のある*メッセージの数が分析情報に表示されます。

スプーフィング インテリジェンスの検出に関する情報を表示するには、スプーフィング インテリジェンス インサイトで **スプーフィング アクティビティを表示する** を選択して、**スプーフィング インテリジェンス インサイト** ページに移動します。

#### スプーフィング検出に関する情報を表示する

注:

この分析情報には、スプーフィング インテリジェンスで検出されたなりすまし送信者のみが表示されることに注意してください。 DMARC ポリシーが "`p=reject`" または "`p=quarantine`" に設定されているドメインでDMARCに失敗したメッセージは、このインサイトには表示されません。 これらのメッセージは、**フィッシング対策ポリシーのスプーフィング保護設定**にある[メッセージがスプーフィングとして検出された場合は DMARC レコード ポリシーを適用する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)設定に基づいて処理されます。

 の https://security.microsoft.com/spoofintelligence ページは、**[スプーフィング アクティビティの表示]** を **[テナント許可/ブロック リスト]** ページの **[なりすまし送信者]** タブのスプーフィング インテリジェンス分析情報から選択すると表示されます。

**[スプーフィング インテリジェンス分析情報]** ページで、使用可能な列ヘッダーをクリックして結果を並べ替えることができます。 次の列を使用できます。

- **なりすましユーザー**: 電子メール クライアントの **[差出人]** ボックスに表示されるなりすましユーザーの**ドメイン** (`5322.From` アドレスまたは P2 アドレスとも呼ばれます)。
- **送信インフラストラクチャ**: *インフラストラクチャ*としても知られています。 送信インフラストラクチャは、次のいずれかの値になります。
    - 送信元メール サーバーの IP アドレスの逆引き DNS 参照 (PTR レコード) で見つかったドメイン。
    - 送信元 IP アドレスに PTR レコードがない場合、送信インフラストラクチャは、&lt;発信元 IP&gt;/24 (たとえば、192.168.100.100/24) として識別されます。
    - 検証済みの DKIM ドメイン。
- **メッセージ数**: 過去 7 日以内に、なりすましの対象ドメイン*および*送信インフラストラクチャの組み合わせから組織に送られたメッセージの数。
- **最終受信日**: なりすましドメインを含む送信インフラストラクチャからメッセージを受信した最終日。
- **スプーフィングの種類**: 次のいずれかの値です。
    - **内部**: なりすまし送信者は、組織に属するドメイン ([承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)) に存在します。
    - **外部**: なりすまし送信者は外部ドメインに存在します。
- **アクション**: この値は "**許可**" または "**ブロック**" です。
    - **許可**: ドメインは明示的な電子メール認証チェック ([SPF](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)、[DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)、[DMARC](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)) に失敗しました。 ただし、ドメインは暗黙的な電子メール認証チェックに合格しました ([複合認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about#composite-authentication))。 その結果、メッセージに対してスプーフィング対策アクションは実行されませんでした。
    - **ブロック**: なりすましの対象ドメイン*および*送信インフラストラクチャからのメッセージは、スプーフィング インテリジェンスによって不正とマークされます。 悪意のあるなりすましメッセージに対して実行されるアクションは、次の要素によって制御されます。

        - [Standard または Strict の事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)。
        - 既定のフィッシング詐欺対策ポリシー。
        - カスタムフィッシング詐欺対策ポリシー。

        詳細情報については、「[Microsoft Defender for Office 365 のフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

なりすまし送信者のリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、次に **[コンパクト リスト]** を選択します。

エントリを絞り込むには、**[フィルター]** を選択します。 次のフィルターは、表示される **[フィルター]** ポップアップで使用できます。

- **スプーフィングの種類**: 使用可能な値は "**内部**" と "**外部**" です。
- **アクション**：使用可能な値は "**許可**" および "**ブロック**"

**[フィルター]** ポップアップで操作が終わったら、 **[適用]**を選択します。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

**[検索]** ボックスおよび対応する値を使用して、特定のメッセージを検索します。

**[エクスポート]** を使用して、スプーフィング検出の一覧を CSV ファイルにエクスポートします。

#### なりすまし検出の詳細を表示する

一覧からスプーフィング検出を選択するには、最初の列の横にあるチェック ボックス以外の行内の任意の場所をクリックします。すると、次の情報を含む詳細ポップアップが開きます。

- **[検出理由]** セクション: この送信者がなりすましと検出された理由と、詳細を確認するためにできること。
- **[ドメインの概要]** セクション: メインの **[スプーフィング インテリジェンス分析情報]** ページと同じ情報を含みます。
- **[WhoIs データ]** セクション: 送信者のドメインに関する技術情報。
- **[エクスプローラー調査]** セクション: Defender for Office 365 組織では、このセクションに [\[脅威エクスプローラー\]](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を開くリンクがあり、 **[フィッシング]** タブで送信者の詳細を確認できます。
- **[類似メール]** セクション: なりすまし検出に関する次の情報を含みます。

    - **Date**
    - **件名**
    - **受信者**
    - **Sender**
    - [**Sender IP (送信者の IP)**]

    表示される列を変更するには、**[列のカスタマイズ]** を選択します。 完了したら、**[適用]** を選択します。

ヒント

詳細ポップアップを閉じずに他のエントリの詳細を確認するには、ポップアップ上部の **[前の項目]** および **[次の項目]** を使用します。

スプーフィング検出を **[許可]** から **[ブロック** ] に変更する、またはその逆を変更するには、「 スプーフィング インテリジェンスの判定をオーバーライドする」を参照してください。

#### スプーフィング インテリジェンスの判定をオーバーライドする

重要

スプーフィング インテリジェンスの判定をオーバーライドすると、ス**プーフィング インテリジェンスの分析情報**ページからエントリが削除され、の **[テナント許可/ブロック リスト**] ページの [https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem] タブに追加されます。

 の https://security.microsoft.com/spoofintelligence ページで、次のいずれかの方法を使用して、スプーフィング インテリジェンスの判定を上書きします。

- 最初の列の横にあるチェック ボックスを選択して、一覧から 1 つ以上のエントリを選択します。

    1. 表示される **[一括操作]** アクションを選択します。
    2. 開いた **[一括操作]** ポップアップで、**[なりすましを許可する]** または **[スプーフィングからブロック]** を選択し、**[適用]** を選択します。
- チェック ボックス以外の行内の任意の場所をクリックして、一覧からエントリを選択します。

    開いた詳細フライアウトで、フライアウト上部の **[スプーフィングを許可する]** または **[スプーフィングをブロックする]** を選択し、**[適用]** を選択します。

**[スプーフ インテリジェンスの分析情報]** ページに戻ると、そのエントリは一覧から削除され、 にある **[テナントの許可/ブロック リスト]** ページの https://security.microsoft.com/tenantAllowBlockList?viewid=SpoofItem タブに追加されます。

#### 許可されているなりすまし送信者について

許可されたなりすまし送信者からのメッセージ (自動検出または手動で構成) は、スプーフィングされたドメイン*および*送信インフラストラクチャの組み合わせでのみ許可されます。 たとえば、次のなりすましの送信者はなりすましが許可されます。

- **ドメイン**: gmail.com
- **インフラストラクチャ**: tms.mx.com

そのドメインと送信インフラストラクチャのペアからのメールのみが、なりすましを許可されます。 gmail.com をなりすまそうとしている他の送信者は、自動的には許可されません。 スプーフィング インテリジェンスは、tms.mx.com 発信の他ドメインの送信者からのメッセージを確認します。それらのメッセージは引き続きブロック可能です。

### PowerShell でスプーフィング インテリジェンスの分析情報を使用する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) では、**Get-SpoofIntelligenceInsight** コマンドレットを使用して、スプーフィング インテリジェンスで検出された許可およびブロックされたなりすまし送信者を*表示*します。 スプーフィングされた送信者を手動で許可またはブロックするには、**New-TenantAllowBlockListSpoofItems** コマンドレットを使用する必要があります。 詳細については、「[PowerShell を使用して、テナント許可/ブロック リストでなりすまし送信者の許可エントリを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#use-powershell-to-create-allow-entries-for-spoofed-senders-in-the-tenant-allowblock-list)」および「[テナント許可/ブロック リストでなりすまし送信者のブロック エントリを作成する PowerShell を使用する](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#use-powershell-to-create-block-entries-for-spoofed-senders-in-the-tenant-allowblock-list)」を参照してください。

スプーフィング インテリジェンス分析情報の内容を表示するには、次のコマンドを実行します。

```powershell
Get-SpoofIntelligenceInsight
```

構文およびパラメーターの詳細については、[Get-SpoofIntelligenceInsight](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-spoofintelligenceinsight) を参照してください。

### スプーフィングとフィッシングを管理するためのその他のツール

スプーフィングとフィッシングの対策は入念に行ってください。 ドメインをスプーフィングしている送信者を確認し、組織への被害を防ぐための関連する方法を以下に示します。

- **スプーフィング メール レポート**を確認します。 このレポートを頻繁に使用して、なりすまし送信者を表示および管理します。 詳細については、「[スプーフィング検出レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#spoof-detections-report)」を参照してください。
- SPF、DKIM、DMARC の構成を確認します。 詳細については、次の記事を参照してください。

    - [メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about)
    - [カスタム クラウド ドメインの有効なメール ソースを識別するように SPF を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure)
    - [クラウド ドメインからメールに署名するように DKIM を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure)
    - [クラウド送信者の差出人アドレス ドメインを検証するように DMARC を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)
    - [信頼できる ARC シーラーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/app-guard-for-office-install"} -->
## 管理者向け Application Guard for Office - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/app-guard-for-office-install
- Service: defender-office-365
- Article date: 2024-04-29
- Summary: ハードウェア ベースの分離の最新を取得します。 悪用や悪意のあるリンクなどの現在および新たに発生する攻撃によって、従業員の生産性と企業のセキュリティが妨げられるのを防ぎます。

**適用対象:** Word、Excel、PowerPoint for Microsoft 365 アプリ、Windows 10 Enterprise、Windows 11 Enterprise

重要

Microsoft Defender Application Guard for Office は非推奨となり、更新されなくなりました。 この非推奨には、Office 用のMicrosoft Defender Application Guardに使用される [Windows.Security.Isolation API も](https://learn.microsoft.com/ja-jp/uwp/api/windows.security.isolation)含まれています。 [保護ビュー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-attack-surface-reduction)と [Windows Defender アプリケーションコントロール](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#global-settings-for-safe-attachments)と共に、[Microsoft Defender for Endpoint攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/windows-defender-application-control/wdac)に移行することをお勧めします。

Microsoft Defender Application Guard for Office (Application Guard for Office) は、信頼されていないファイルが信頼されたリソースにアクセスするのを防ぐのに役立ち、新しい攻撃や新たな攻撃から企業を安全に保ちます。 この記事では、管理者が Application Guard for Office でサポートされているデバイスを設定する方法について説明します。

### 前提条件

#### ライセンスの要件

- Microsoft 365 E5またはMicrosoft Defender スイート
- [Microsoft 365 の安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)

#### ハードウェアの最小要件

- **CPU**: 64 ビット、4 コア (物理または仮想)、仮想化拡張機能 (Intel VT-x または AMD-V)、Core i5 同等以上を推奨します。
- **物理メモリ**: 8 GB の RAM。
- **ハード ディスク**: システム ドライブ上の 10 GB の空き領域 (SSD をお勧めします)。

#### 最小ソフトウェア要件

- **Windows**: Windows 10 Enterprise エディション、クライアント ビルド バージョン 2004 (20H1) ビルド 19041 以降。 Windows 11のすべてのバージョンがサポートされています。
- **Office**: ビルド 16.0.13530.10000 以降のMicrosoft 365 Apps。 現在のチャネルと月単位のエンタープライズ チャネルのインストールでは、このバージョンは 2011 と同等です。 Semi-Annual Enterprise Channel と Semi-Annual Enterprise Channel (プレビュー) の場合、最小バージョンは 2108 以降です。 32 ビットバージョンと 64 ビット バージョンの両方がサポートされています。
- **更新プログラム パッケージ**: 毎月の累積的なセキュリティ更新プログラム[KB4571756 Windows 10](https://support.microsoft.com/help/4571756/windows-10-update-KB4571756)

詳細なシステム要件については、「[Microsoft Defender Application Guardのシステム要件」を](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-application-guard/reqs-md-app-guard)参照してください。 また、仮想化テクノロジを有効にする方法については、コンピューターの製造元のガイドを参照してください。

Microsoft 365 Apps更新チャネルの詳細については、「[Microsoft 365 Appsの更新チャネルの概要](https://learn.microsoft.com/ja-jp/deployoffice/overview-update-channels)」を参照してください。

### Application Guard for Office の展開

#### Application Guard for Office を有効にする

1. オペレーティング システムの要件:

    - **Windows 10**: [2020 年 9 月 8 日KB4571756](https://support.microsoft.com/servicing/os/windows-10/2020/09/september-8-2020-kb4571756-os-build-19041-508)がインストールされていることを確認します。
    - **Windows 11**: 特定の要件はありません。
2. **[Windows 機能]** **で、[Microsoft Defender Application Guard**] を選択し、[**OK] を選択します**。 Application Guard 機能を有効にすると、システムの再起動が求められます。 今すぐまたは手順 3 の後で再起動できます。

    [Image: AG を示す [Windows 機能] ダイアログ ボックス]

    管理者として次のコマンドを実行して、Windows PowerShellでアプリケーション ガイドを有効にすることもできます。

    ```powershell
    Enable-WindowsOptionalFeature -Online -FeatureName Windows-Defender-ApplicationGuard
    ```
3. **グループ ポリシー エディター**で、**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;Microsoft Defender Application Guard に移動します。

    [**マネージド モードでMicrosoft Defender Application Guardを有効にする**] 設定を有効にします。 **[オプション]** セクションの値を次のいずれかの値に設定します。

    - **2**: 分離された Windows 環境でのみMicrosoft Defender Application Guardを有効にします。
    - **3**: Microsoft Edge および分離された Windows 環境のMicrosoft Defender Application Guardを有効にします。

    [Image: マネージド モードで AG を有効にするオプション]

    または、対応する CSP ポリシーを設定できます。

>
> OMA-URI: **./Device/Vendor/MSFT/WindowsDefenderApplicationGuard/Settings/AllowWindowsDefenderApplicationGuard** データ型: **整数値** : **2**
4. まだコンピューターを再起動していない場合は、コンピューターを再起動します。

#### 診断 & フィードバックを設定して完全なデータを送信する

注:

この手順は必要ありません。 ただし、オプションの診断 データを構成すると、報告された問題の診断に役立ちます。

この手順により、問題を特定して修正するために必要なデータが Microsoft に確実に到達します。 Windows デバイスで診断を有効にするには、次の手順に従います。

1. [スタート] メニューから **[設定]** を開きます。
2. **[Windows の設定] で、[**プライバシー] を選択**します**。
3. [プライバシー] で、[ **診断 & フィードバック** ] を選択し、[ **オプションの診断データ**] を選択します。

Windows 診断設定の構成の詳細については、「[organizationでの Windows 診断データの構成](https://learn.microsoft.com/ja-jp/windows/privacy/configure-windows-diagnostic-data-in-your-organization#enterprise-management)」を参照してください。

#### Application Guard for Office が有効になっていて動作していることを確認する

Application Guard for Office が有効になっていることを確認する前に、次の手順を実行します。

1. ポリシーが展開されているデバイスで、Word、Excel、またはPowerPointを起動します。
2. 起動したアプリから、[ **ファイル**&gt;**Account]** に移動します。 [ **アカウント** ] ページで、予想されるライセンスが表示されていることを確認します。

Application Guard for Office が有効になっていることを確認するには、信頼されていないドキュメントを開きます。 たとえば、インターネットからダウンロードしたドキュメントや、organization外のユーザーからの電子メールの添付ファイルを開くことができます。

信頼されていないファイルを最初に開くと、次の Office スプラッシュ画面が表示されます。 Application Guard for Office がアクティブ化され、ファイルが開かれています。 通常、信頼されていないファイルの後続の開き方は高速です。

[Image: Office アプリスプラッシュ ページ]

ファイルが開いた後、Application Guard for Office 内でファイルが開かれていることを示す視覚的なインジケーターがいくつかあります。

- リボン内の注釈

    [Image: 小さなApp Guardの注記を表示しているDocファイル]
- タスク バーにシールドがあるアプリケーション アイコン

### Application Guard for Office を構成する

Office では、Application Guard for Office を構成するための次のポリシーがサポートされています。 これらのポリシーは、グループ ポリシーまたは [Office クラウド ポリシー サービス](https://learn.microsoft.com/ja-jp/DeployOffice/overview-office-cloud-policy-service)を使用して構成できます。

注:

これらのポリシーを構成すると、Application Guard for Office で開かれたファイルの一部の機能を無効にすることができます。

| Policy | 説明 |
| --- | --- |
| Application Guard for Office を使用しない | Application Guard for Office の代わりに保護ビュー分離コンテナーを使用するように、Word、Excel、およびPowerPointを強制します。 |
| Office 向け Application Guard のコンテナーの事前作成を設定する | 実行時のパフォーマンスを向上させるために、Application Guard for Office コンテナーが事前に作成されているかどうかを判断します。 このポリシーを有効にすると、コンテナーの事前作成を続行する日数を指定するか、Office の組み込みのヒューリスティックでコンテナーを事前作成できます。 |
| Application Guard で開かれた Office ドキュメントからのコピーと貼り付けを構成する | ユーザーが Application Guard で開かれたドキュメントと、許可されている形式との間でコンテンツをコピーして貼り付けることができるかどうかを制御できます。 |
| Application Guard for Office でハードウェア アクセラレーションを無効にする | Application Guard for Office でハードウェア アクセラレーションを使用してグラフィックスをレンダリングするかどうかを制御します。 この設定を有効にすると、Application Guard for Office はソフトウェア ベース (CPU) レンダリングを使用し、Microsoft 以外のグラフィックス ドライバーを読み込んだり、接続されているグラフィックス ハードウェアと対話したりしません。 |
| Application Guard for Office でサポートされていないファイルの種類の保護を無効にする | サポートされていないファイルの種類が開かれるのを Application Guard for Office でブロックするか、保護ビューへのリダイレクトを有効にするかを制御します。 |
| Application Guard for Office で開かれたドキュメントのカメラとマイクへのアクセスをオフにする | このポリシーを有効にすると、Application Guard for Office 内のカメラとマイクへの Office アクセスが削除されます。 |
| Application Guard for Office で開かれたドキュメントからの印刷を制限する | Application Guard for Office で開かれたファイルからユーザーが印刷できるプリンターを制限します。 たとえば、このポリシーを使用して、ユーザーが PDF にのみ印刷されるように制限できます。 |
| ユーザーがファイル上の Office 保護用 Application Guard を削除できないようにする | Application Guard for Office 保護を無効にするか、Application Guard for Office の外部でファイルを開くオプション (Office アプリケーション エクスペリエンス内) を削除します。 **手記：** ユーザーは、ファイルから mark-of-the-web プロパティを手動で削除するか、ドキュメントを信頼できる場所に移動することで、このポリシーをバイパスできます。 |

注:

次のポリシーを有効にするには、ユーザーは Windows からサインアウトし、もう一度サインインする必要があります。

- Application Guard で開いた Office ドキュメントからのコピーと貼り付けを構成します。
- Application Guard for Office でハードウェア アクセラレーションを無効にします。
- Application Guard for Office で開かれたドキュメントの印刷を制限します。
- Application Guard for Office で開かれたドキュメントへのカメラとマイクのアクセスをオフにします。

### フィードバックの送信

#### フィードバック Hub 経由でフィードバックを送信する

Application Guard for Office を起動するときに問題が発生した場合は、フィードバック Hub からフィードバックを送信することをお勧めします。

1. **フィードバック ハブ アプリ**を開き、サインインします。
2. Application Guard の起動中にエラー ダイアログが表示された場合は、エラー ダイアログで [ **Microsoft に報告** ] を選択して、新しいフィードバック送信を開始します。 それ以外の場合は、 https://aka.ms/mdagoffice-fb に移動して Application Guard の正しいカテゴリを選択し、右上の [ **新しいフィードバックの追加** ] を選択します。
3. [ **フィードバックの要約** ] ボックスに概要を入力します。
4. 問題の詳細な説明とデバッグにかかった手順を [ **詳細に説明** する] ボックスに入力し、[ **次へ**] を選択します。
5. [問題] の横にあるバブルを選択 **します**。 選択したカテゴリが **[セキュリティとプライバシーの&gt; Microsoft Defender Application Guard – Office**] であることを確認し、[**次へ**] を選択します。
6. [ **新しいフィードバック**] を選択し、[ **次へ**] を選択します。
7. 問題に関するトレースを収集します。
    1. **問題を再現する** タイルを展開します。
    2. Application Guard の実行中に発生している問題が発生した場合は、Application Guard インスタンスを開きます。 インスタンスを開くと、Application Guard コンテナー内から追加のトレースを収集できます。
    3. [ **記録の開始]** を選択し、タイルの回転が停止するのを待ち、[ *記録の停止]* と言います。
    4. Application Guard で現象を完全に再現してください。 再現には、Application Guard インスタンスを起動しようとしたり、失敗するまで待機したり、実行中の Application Guard インスタンスで問題を再現したりする場合があります。
    5. [ **記録の停止]** タイルを選択します。
    6. 実行中の Application Guard インスタンスは、送信後数分でも開いたままにして、コンテナー 診断も収集できるようにします。
8. 問題に関連する関連するスクリーンショットまたはファイルを添付します。
9. **[送信]** を選択します。

#### One Customer Voice を使用してフィードバックを送信する

Application Guard でファイルを開いたときに問題が発生した場合は、Word、Excel、PowerPoint内からフィードバックを送信することもできます。 詳細なガイダンスについては、「 [フィードバックを提供](https://insider.office.com/handbook#Provide-feedback) する」を参照してください。

### Office 365のMicrosoft Defender for EndpointとMicrosoft Defenderとの統合

Application Guard for Office は、分離された環境で発生する悪意のあるアクティビティに対する監視とアラートを提供するために、Microsoft Defender for Endpointと統合されています。

[Microsoft E365 E5 の安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)は、Microsoft Defender for Endpointを使用して Application Guard for Office で開かれたドキュメントをスキャンする機能です。 追加の保護レイヤーの場合、スキャンの結果が決定されるまで、ユーザーは Application Guard for Office を離れることはできません。

### 制限事項と考慮事項

- Application Guard for Office は、信頼されていないドキュメントを分離して、信頼された企業リソースにアクセスできないようにする保護モードです。 たとえば、イントラネット、ユーザーの ID、コンピューター上の任意のファイルなどです。 ユーザーが信頼できるリソースへのアクセスを必要とするアクション (ローカル画像ファイルの挿入など) を試みると、アクションは失敗し、次の例のようなプロンプトが表示されます。 信頼されていないドキュメントが信頼されたリソースにアクセスできるようにするには、ユーザーはドキュメントから Application Guard 保護を削除する必要があります。

    [Image: 安全メッセージと機能の状態を示すダイアログ ボックス]

    注:

    ユーザーには、ファイル自体とその提供元の両方を信頼できる場合にのみ保護を解除するよう勧めてください。
- マクロや ActiveX コントロールなどのアクティブなコンテンツは、Application Guard for Office で無効になっています。 アクティブなコンテンツを有効にするには、Application Guard 保護を削除する必要があります。
- ネットワーク共有からの信頼されていないファイル、または OneDrive または SharePoint から共有されたファイルは、Application Guard で読み取り専用として開きます。 ユーザーは、このようなファイルのローカル コピーを保存してコンテナーで作業を続けたり、保護を削除して元のファイルを直接操作したりできます。
- Information Rights Management (IRM) によって保護されているファイルは、既定でブロックされます。 ユーザーが保護ビューでこのようなファイルを開く場合、管理者は、organizationのサポートされていないファイルの種類のポリシー設定を構成する必要があります。
- Application Guard for Office の Office アプリケーションに対するカスタマイズは、ユーザーがサインアウトして再度サインインした後、またはデバイスの再起動後に保持されません。
- UiA フレームワークを使用するアクセシビリティ ツールのみが、Application Guard for Office で開かれたファイルにアクセシビリティ対応のエクスペリエンスを提供できます。
- インストール後に Application Guard を初めて起動する場合は、ネットワーク接続が必要です。
- ドキュメントの情報セクションで、[ *最終変更者* ] プロパティに **WDAGUtilityAccount** がユーザーとして表示される場合があります。 WDAGUtilityAccount は、Application Guard で使用される匿名アカウントです。 デスクトップ ユーザーの ID は、Application Guard コンテナー内では使用できません。

### Application Guard for Office のパフォーマンスの最適化

Application Guard では、仮想マシンと同様に仮想化されたコンテナーを使用して、信頼されていないドキュメントをシステムから分離します。 コンテナーを作成し、Application Guard コンテナーをセットアップして Office ドキュメントを開くプロセスには、ユーザーが信頼されていないドキュメントを開くときのユーザー エクスペリエンスに悪影響を与える可能性があるパフォーマンス オーバーヘッドがあります。

Application Guard では、想定されるファイルの開き方をユーザーに提供するために、システムで次のヒューリスティックが満たされたときにロジックを使用してコンテナーを事前に作成します。ユーザーは、過去 28 日間に保護ビューまたは Application Guard でファイルを開きました。

このヒューリスティックが満たされると、Office はユーザーが Windows にサインインした後に Application Guard コンテナーを事前に作成します。 この事前作成操作が進行中ですが、システムのパフォーマンスが低下する可能性がありますが、操作が完了するとすぐに効果が解決されます。

注:

ヒューリスティックがコンテナーを事前に作成するために必要なヒントは、ユーザーがコンテナーを使用する際に Office アプリケーションによって生成されます。 ユーザーが Application Guard が有効になっている新しいシステムに Office をインストールした場合、ユーザーが初めてシステムで信頼されていないドキュメントを開くまで、Office はコンテナーを事前に作成しません。 この最初のファイルは、Application Guard で開くには時間がかかります。

### 既知の問題

- サポートされていないファイルの種類の保護ポリシーの既定の設定は、暗号化されているか、Information Rights Management (IRM) が設定されている信頼されていない、サポートされていないファイルの種類を開くのをブロックすることです。 この設定には、Microsoft Purview Information Protectionの秘密度ラベルを使用して暗号化されたファイルが含まれます。
- 現時点では HTML ファイルはサポートされていません。
- 現在、Application Guard for Office は NTFS 圧縮ボリュームでは機能しません。 "ERROR\_VIRTUAL\_DISK\_LIMITATION" というエラーが表示された場合は、ボリュームを圧縮解除してみてください。
- ハイパーバイザーが有効になっていない可能性があることを示すエラーが表示された場合は、次の項目をチェックします。
    - 仮想化は BIOS で有効になっています。
    - Hyper-V がオンになっています。
    - ホスト ネットワーク サービスが実行されています。
- .NET にUpdatesすると、Application Guard でファイルが開かなくなります。 この問題は、コンピューターを再起動することで解決できます。
- Application Guard では、"サービスとしてのログオン" アクセス許可を "Virtual Machines" に付与する必要があり、"wdagutilityaccount" を "サービスとしてのログオンを拒否する" セキュリティ ポリシー設定に追加**することはできません**。
- 詳細については、「[よく寄せられる質問 - Microsoft Defender Application Guard」を参照してください](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-application-guard/faq-md-app-guard)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/attack-simulation-training-end-user-notifications"} -->
## 攻撃シミュレーション トレーニングのエンドユーザー通知 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-end-user-notifications
- Service: defender-office-365
- Article date: 2026-11-03
- Summary: 管理者は、Office 365 プラン 2 の Microsoft Defender で、攻撃シミュレーション トレーニングのエンド ユーザー通知メール メッセージを作成する方法を学ぶことができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?*[Microsoft Defender ポータルの試用版ハブ](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)で、90 日間の Defender for Office 365 試用版を使用します。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft 365 E5 または Microsoft Defender for Office 365 Plan 2 の攻撃シミュレーション トレーニングでは、エンド ユーザー通知は、[シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)または[シミュレーションの自動化](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations)の結果としてユーザーに送信される電子メール メッセージです。 次の種類のエンド ユーザー通知を利用できます。

- **ポジティブ フィードバック通知**: ユーザーがシミュレートされたフィッシング メッセージを報告したときに送信されます。
- **シミュレーション通知**: ユーザーがシミュレーションまたはシミュレーションの自動化に含まれているが、トレーニングが選択されていない場合に送信されます。
- **トレーニングの割り当て通知**: ユーザーがシミュレーションまたはシミュレーションの自動化の結果として必要なトレーニングを割り当てられたときに送信されます。
- **トレーニングリマインダー通知**: 必要なトレーニングのリマインダーとして送信されます。

使用可能なエンド ユーザー通知を表示するには、https://security.microsoft.comで Microsoft Defender ポータルを開き、[**Email & collaboration**&gt;**攻撃シミュレーション トレーニング**&gt;**コンテンツ ライブラリ**] タブ &gt; に移動して、エンド ユーザー通知 を選択します。 **コンテンツ ライブラリ** タブに直接移動して **エンド ユーザー通知** を選択するには、https://security.microsoft.com/attacksimulator?viewid=contentlibraryを使用します。

**[コンテンツ ライブラリ]** タブ内の**エンド ユーザー通知**には 2 つのタブがあります。

- **グローバル通知**: 組み込みの変更不可能な通知が含まれます。
- **テナント通知**: 作成したカスタム通知が含まれます。

通知ごとに次の情報が表示されます。 使用可能な列ヘッダーをクリックすると、通知を並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **通知**: 通知の名前。
- **⋮** (**アクション** コントロール): 通知に対してアクションを実行します。 使用可能なアクションは、エンドユーザー通知の変更、エンドユーザー通知のコピー、およびエンドユーザー通知の削除で説明されているように、通知の**状態**値によって異なります。
- **言語**: 通知に複数の翻訳が含まれている場合は、最初の 2 つの言語が直接表示されます。 残りの言語を表示するには、数値アイコン (例: **+10**) 上にホバーします。
- **種類**: 値は**肯定的な強化通知**、**シミュレーション通知**、**トレーニング割り当て通知**、または**トレーニングリマインダー通知**です。
- **ソース**: 組み込みの通知の場合、値は**グローバル**です。 カスタム通知の場合、値は**テナント**です。
- **状態**: 値は **[準備完了]** または **[下書き]** です。 [ **グローバル通知** ] タブの値は常に **準備完了** です。
- **リンクされたシミュレーション**: 通知を使用する[シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)または[シミュレーション オートメーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations)の合計数。
- **作成者**: 組み込みの通知の場合、値は **Microsoft** です。 カスタム通知の場合、値は通知を作成したユーザーのユーザー プリンシパル名 (UPN) です。
- **作成日時**
- **更新者**
- **最終変更時刻**

ヒント

すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- ビューから列を削除します。
- Webブラウザーでズームアウトします。

**⋮** (**Actions** コントロール) は **Notifications** 列に関連付けられています。 ビューからその列を削除すると、**⋮** コントロールは表示されなくなります。

一覧で通知を見つけるには、[ **検索** ] ボックスに通知名の一部を入力し、Enter キーを押します。

通知を種類別にグループ化するには、[ **グループ** ] を選択し、[ **通知の種類**] を選択します。 通知のグループ化を解除するには、[ **なし**] を選択します。

**[テナント通知]** タブでのみ、 を選択して、通知を 1 つ以上の言語でフィルタリングします。

一覧から通知を選択すると、詳細ポップアップが表示され、次の情報が表示されます。

- **プレビュー** タブ: ユーザーに表示される通知メッセージを表示します。 さまざまな言語でメッセージを表示するには、[ **通知言語の選択** ] ドロップダウン リストを使用します。
- **[詳細]**タブ: 通知に関する詳細を表示します。
    - **通知の説明**
    - **ソース**: 組み込みの通知の場合、値は**グローバル**です。 カスタム通知の場合、値は**テナント**です。
    - **通知の種類**
    - **変更者**
    - **最終更新**
    - **実施中のトレーニングキャンペーンとフィッシングシミュレーション**
        - **名前**
        - **型**
        - **状態**
        - **終了日**

**[テナント通知]** タブからの詳細ポップアップでのみ、**[通知の編集]** を選択して通知を編集します。

ヒント

詳細フライアウトを離れずに他の通知の詳細を表示するには、フライアウトの上部にある **前の項目** と **次の項目** を使用します。

### エンドユーザー通知の作成

カスタム エンドユーザー通知を作成するには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**Email & コラボレーション**&gt; **攻撃シミュレーション トレーニング**&gt; **コンテンツ ライブラリ** タブ &gt; **エンド ユーザー通知**&gt; に移動し、**テナント通知** タブを選択します。**コンテンツ ライブラリ** タブに直接移動して **エンド ユーザー通知** を選択するには、 を使用します。
2. [ **テナント通知** ] タブで、[ **新規作成** ] を選択して、新しいエンド ユーザー通知ウィザードを開始します。

    注

    新しいエンド ユーザー通知ウィザードで通知に名前を付けた後の任意の時点で、[ **保存して閉じる** ] を選択して進行状況を保存し、後で続行できます。 不完全な通知の**状態**値は**下書き**です。 一覧からエンド ユーザー通知を選択し、表示される **編集** アクションをクリックすると、中断したところから再開できます。

    また、シミュレーションとシミュレーション自動化の作成時にエンド ユーザー通知を作成することもできます。 詳細については、「[シミュレーションの作成: エンド ユーザー通知の選択](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#select-end-user-notifications)」および「[シミュレーション自動化の作成: エンド ユーザー通知の選択](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations#select-end-user-notifications)」を参照してください。
3. [ **詳細の定義** ] ページ\*\*で、次の設定を構成します。

    - **通知の種類の選択**: 次のいずれかの値を選択します。
        - **ポジティブな強化の通知**
        - **シミュレーション通知**
        - **トレーニングの割り当て通知**
        - **トレーニングリマインダー通知**
    - **名前**: 一意の名前を入力してください。
    - **説明**: 省略可能な説明を入力します。

    注

    シミュレーションの操作直後にトレーニング課題が提供されない場合があります。 その後の通知メールも届くまでに時間がかかることがあります。

    [**詳細の定義**] ページでの作業が終わったら、[**次へ**] を選択します。
4. [ **コンテンツの定義]** ページで使用できる設定は、[ **ビジネス言語でコンテンツを追加する]** のみです。 選択すると、次の設定を含む **[既定の言語でコンテンツを追加する]** フライアウトが開きます。

    - **[表示名から**]: 送信者の表示名を入力します。
    - **差出人のメール アドレス**: 送信者のメール アドレスを入力します。
    - **メールの言語を選択**: 次の言語のいずれかを選択します: **中国語 (簡体字)**、**中国語 (繁体字、台湾)**、**英語**、**フランス語**、**ドイツ語**、**イタリア語**、**日本語**、**韓国語**、**ポルトガル語**、**ロシア語**、**スペイン語**、**オランダ語**、**ポーランド語**、**アラビア語**、**フィンランド語**、**ギリシャ語**、**ハンガリー語**、**インドネシア語**、**ノルウェー語（ブークモール）**、**ルーマニア語**、**スロバキア語**、**スウェーデン語**、**タイ語**、**トルコ語**、**ベトナム語**、**カタロニア語**、**クロアチア語**、または**スロベニア語**。
    - **既定の言語としてマーク**する: この言語は通知の最初の唯一の言語であるため、この言語の値が既定値として選択され、変更することはできません。
    - **件名**: 使用される既定値は、前の手順で選択した通知の種類によって異なりますが、変更できます。

        - 肯定的な強化: **フィッシングを報告していただきありがとうございます!**
        - シミュレーション: **フィッシング キャンペーンに参加していただきありがとうございます。**
        - トレーニング割り当て: **トレーニング割り当て通知**
        - トレーニングリマインダー: **トレーニングリマインダー通知**
    - **メールのインポート**: 必要に応じてこのボタンを選択し、[ **ファイルの選択** ] を選択して既存のプレーン テキスト メッセージ ファイルをインポートできます。
    - Emailコンテンツ領域: 次の 2 つのタブを使用できます。

        - **Text** タブ: リッチ テキスト エディターを使用して通知を作成できます。 通常のフォントと書式設定の設定を表示するには、**書式設定コントロール**を**オン**に切り替えます。

            [ **テキスト** ] タブでは、次のコントロールも使用できます。

            - **動的タグ**: 通知の種類に基づいて、次のタグから選択します。

                | タグ名 | タグ値 | 肯定的強化 | シミュレーション | トレーニング代入 | トレーニングリマインダー |
                | --- | --- | --- | --- | --- | --- |
                | **ユーザー名の挿入** | `${userName}` | ✔ | ✔ | ✔ | ✔ |
                | **名を入力** | `${firstName}` | ✔ | ✔ | ✔ | ✔ |
                | **姓を入力** | `${lastName}` | ✔ | ✔ | ✔ | ✔ |
                | **UPN を入力** | `${upn}` | ✔ | ✔ | ✔ | ✔ |
                | **メールの挿入** | `${emailAddress}` | ✔ | ✔ | ✔ | ✔ |
                | **部署の挿入** | `${department}` | ✔ | ✔ | ✔ | ✔ |
                | **マネージャーの挿入** | `${manager}` | ✔ | ✔ | ✔ | ✔ |
                | **携帯電話の挿入** | `${mobilePhone}` | ✔ | ✔ | ✔ | ✔ |
                | **市区町村の挿入** | `${city}` | ✔ | ✔ | ✔ | ✔ |
                | **日付の挿入** | `${date|MM/dd/yyyy|offset}` | ✔ | ✔ | ✔ | ✔ |
                | **トレーニング数を挿入する** | `${trainingCount}` |  |  | ✔ | ✔ |
                | **トレーニング期限の挿入** | `${trainingDueDate}` |  |  | ✔ | ✔ |
                | **トレーニング期間の挿入** | `${trainingDuration}` |  |  | ✔ | ✔ |
                | **トレーニングの詳細の挿入** | `${trainingDetails}` |  |  | ✔ | ✔ |
                | **ペイロードの挿入** | `${payloadSnapshotEmailContent}` | ✔ | ✔ | ✔ |  |
            - **既定を使用**: 開始するには、使用可能なテンプレートを選択します。 編集領域でテキストとレイアウトを変更できます。 通知をテンプレートの既定のテキストとレイアウトにリセットするには、[ **既定値にリセット**] を選択します。

            ヒント

            イメージを追加するには、イメージをコピーして (Ctrl+C)、**[テキスト]** タブのエディターに貼り付けます (Ctrl+V)。エディターは、HTML コードの一部としてイメージを Base64 に自動的に変換します。
        - **Code** タブ: HTML コードを直接表示および変更できます。

    結果をプレビューする場合は、ページの上部にある [ **メールのプレビュー** ] を選択します。

    新しいエンド ユーザー通知ウィザードでの作業が完了したら、**[保存]** を選択します。

    [コンテンツの **定義** ] ページに戻ると、通知がページに一覧表示されます。 **[アクション]** 列で、**[編集]** または **[プレビュー]** を選択して、通知を編集または表示できます。

    [ **翻訳の追加]** を選択すると、他の言語で通知の翻訳を最大 11 件追加できます (合計 12 翻訳)。

    **[翻訳の追加]** に変更されたポップアップ タイトル以外は、作成した最初の通知の **[既定の言語でコンテンツを追加する]** ポップアウトと同じオプションを使用できます。 [**これを既定の言語として設定**] ボックスを選択できるようになりました。 既定の言語として使用できるのは、通知の翻訳が 1 つだけです。

    通知の 2 つ以上の翻訳が **[コンテンツの定義]** ページに一覧表示されている場合は、**[アクション]** 列の [**削除**] アイコンを使用して、既定の言語として指定されていない通知の翻訳を削除できます。

    [ **コンテンツの定義** ] ページでの作業が終わったら、[ **次へ** ] を選択します。
5. **通知の確認** ページで、通知の詳細を確認できます。

    各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **通知の確認** ページでの作業が完了したら、**送信** を選択します。
6. [ **新しいトレーニング割り当て通知の作成** ] ページで、リンクを使用して新しい通知を作成したり、シミュレーションを起動したり、すべての通知を表示したりできます。

    **[新しいトレーニングの割り当ての通知が作成されました]** ページでの作業が終わったら、**[完了]** を選択します。
7. **エンド ユーザー通知** の **テナント通知** タブに戻ると、作成した通知が一覧表示されます。

### エンドユーザー通知を変更する

**グローバル通知** タブでは、組み込みの通知を変更できません。カスタム通知は、**テナント通知** タブでのみ変更できます。

**[テナント通知]** タブで既存のカスタム通知を変更するには、次のいずれかの手順を実行します。

- 名前の横にある [チェック] ボックスを選択して、一覧から通知を選択します。 表示される **編集** アクションを選択します。
- [**通知**] の値の横にある **⋮**（**アクション**）を選択し、[**編集**] を選択します。
- [チェック] ボックス以外の行の任意の場所をクリックして、一覧から通知を選択します。 開いた詳細ポップアップで、ポップアップの下部にある [ **通知の編集** ] を選択します。

エンド ユーザー通知ウィザードが開き、選択した通知の設定と値が表示されます。 手順は、「 エンド ユーザー通知の作成 」セクションで説明した手順と同じです。

### エンドユーザーの通知をコピーする

**テナント通知** タブまたは **グローバル通知** タブで既存の通知をコピーするには、次のいずれかの手順を実行します。

- 一覧から [チェック] ボックスをクリックして通知を選択し、表示される **コピーの作成** アクションを選択します。
- [**通知**] の値の横にある **⋮** (**アクション**) を選択し、[**コピーの作成**] を選択します。

[ **テナント通知** ] タブでカスタム通知をコピーすると、"&lt;OriginalName&gt; - Copy" という名前の通知のコピーが一覧に追加されます。

**[グローバル通知]** タブで組み込みの通知をコピーすると、[**コピーの作成**] ダイアログが表示されます。 このダイアログでは、通知のコピーが作成され、**[テナント通知]** タブで利用できることを確認します。**[テナント通知に移動]** を選択すると、**[テナント通知]** タブが表示され、"&lt;OriginalName&gt; - コピー" という名前のコピーされた組み込み通知を利用できます。 ダイアログで [ **ここに留まる** ] を選択した場合は、[ **グローバル通知** ] タブに戻ります。

コピーが作成されたら、「エンドユーザー通知の変更」の手順に従って変更できます。

ヒント

通知を作成または編集する場合は、エンド ユーザー通知ウィザードの **[既定の言語でコンテンツを追加]** ステップの **[テキスト]** タブにある **[既定値から使用]** コントロールを使用して、組み込みの通知の内容をコピーすることもできます。

### エンドユーザーの通知を削除する

**[グローバル通知]** タブから組み込みの通知を削除することはできません。カスタム通知は、**[テナント通知]** タブでのみ削除できます。通知を削除すると、通知のすべての翻訳が削除されます。

**[テナント通知]** タブから既存のカスタム通知を削除するには、次のいずれかの手順を実行します。

- 名前の横にある [チェック] ボックスをクリックして、一覧から通知を選択し、表示される [**削除**] アクションを選択します。
- **通知** の値の横にある **⋮** (**アクション**) を選択し、[**削除**] を選択します。

開いた確認ダイアログで、**[削除]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/attack-simulation-training-faq"} -->
## 攻撃シミュレーション トレーニングの展開に関する考慮事項と FAQ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-faq
- Service: defender-office-365
- Article date: 2026-11-03
- Summary: 管理者は、Office 365 Plan 2 組織のMicrosoft 365 E5またはMicrosoft Defenderでの攻撃シミュレーションとトレーニングに関するデプロイに関する考慮事項とよく寄せられる質問について学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

攻撃シミュレーション トレーニングを使用すると、Office 365 Plan 2 組織のMicrosoft 365 E5またはMicrosoft Defenderを使用して、ソーシャル エンジニアリング リスクを測定および管理できます。 攻撃シミュレーション トレーニングでは、実際の無害なフィッシング ペイロードを利用したフィッシング シミュレーションが可能になります。 Terranova セキュリティと提携して提供されるハイパーターゲット トレーニングは、知識の向上とユーザーの動作の変更に役立ちます。

攻撃シミュレーション トレーニングの概要の詳細については、「攻撃シミュレーション トレーニングの[使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)」を参照してください。

シミュレーションの作成とスケジューリングは簡単に行うように設計されていますが、エンタープライズ 規模でのシミュレーションには計画が必要です。 この記事は、お客様が独自の環境でシミュレーションを実行する場合に発生する特定の課題に対処するのに役立ちます。

### ユーザー エクスペリエンスの問題

#### Google セーフ ブラウズによってブロックされたフィッシング シミュレーション URL

URL 評判サービスでは、攻撃シミュレーション トレーニングによって使用される 1 つ以上の URL が安全でないと識別される場合があります。 Google Chrome の Google セーフ ブラウズでは、 **詐欺サイトの先行** メッセージを含むシミュレートされたフィッシング URL の一部がブロックされます。 多くのURLレピュテーションベンダーと連携し、当社のシミュレーション用URLが常に許可されるようにしていますが、常にすべてを網羅できるわけではありません。

[Image: Google Chrome の「この先のサイトには危険が含まれています」警告]

Google セーフ ブラウジングからの詐欺的なサイトの警告は、Microsoft Edgeには影響しません。

計画フェーズの一環として、フィッシング キャンペーンで URL を使用する前に、サポートされている Web ブラウザーで URL の可用性をチェックしてください。 Google セーフ ブラウズで URL がブロックされている場合は、 [Google Chrome Enterprise の URL](https://support.google.com/chrome/a/answer/7532419) に URL へのアクセスを許可します。

攻撃シミュレーション トレーニングで現在使用されている URL の一覧については、「[攻撃シミュレーション トレーニングの使用を開始](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)する」を参照してください。

#### ネットワーク プロキシ ソリューションとフィルター ドライバーによってブロックされるフィッシング シミュレーションと管理者 URL

中間セキュリティ デバイスまたはフィルターは、フィッシング シミュレーションの URL と管理者 URL をブロックまたは削除する可能性があります。 例:

- ファイアウォール
- Web Application Firewall (WAF) ソリューション
- Microsoft 以外のフィルター ドライバー (カーネル モード フィルターなど)

このレイヤーでブロックされているお客様はほとんどいませんが、このレイヤーでのブロックは発生します。 問題が発生した場合は、必要に応じて、セキュリティ デバイスまたはフィルターによるスキャンをバイパスするように次の URL を構成することを検討してください。

- 「[攻撃シミュレーション トレーニングの使用を開始](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)する」で説明されているシミュレートされたフィッシング URL。
- `https://security.microsoft.com/attacksimulator`
- `https://security.microsoft.com/attacksimulationreport`
- `https://security.microsoft.com/trainingassignments`
- `http://asttrainingfdendpoint-a6fva0cjbsbbereq.b02.azurefd.net/`

#### すべてのターゲット ユーザーに配信されないシミュレーション メッセージ

シミュレーションの対象となるすべてのユーザーが、シミュレーションの電子メール メッセージを受信しない可能性があります。 次の種類のユーザーは、ターゲット検証の一部として除外されます。

- 受信者のメール アドレスが無効です。
- お客様。
- Microsoft Entra IDでアクティブでなくなったユーザー。

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-distributiongroupmember) の [Get-DistributionGroupMember](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) コマンドレットを使用して、対象のグループ メンバーを表示および検証できます。

#### 研修割り当て通知はいつ届きますか?

シミュレーションの操作直後にトレーニング課題が提供されない場合があります。 その後の通知メールも届くまでに時間がかかることがあります。 詳細は「 [攻撃シミュレーショントレーニングのためのエンドユーザー通知](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-end-user-notifications)」を参照してください。

#### トレーニングがユーザーに予期せず割り当てられた、または割り当てられなかった

トレーニング キャンペーンのトレーニングしきい値は、ユーザーが特定の間隔 (既定では 90 日間) に同じトレーニングを割り当てることを防ぎます。 詳細については、「 [トレーニングのしきい値を設定する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-settings#configure-the-training-threshold)」を参照してください。

トレーニング割り当て値 [Assign [training for Me (推奨)\]](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#assign-training) を使用して[シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations#assign-training)または**シミュレーション自動化**を作成した場合は、ユーザーの以前のシミュレーションとトレーニング結果に基づいてトレーニングを割り当てます。 特定の条件に基づいてトレーニングを割り当てるには、[ **トレーニング コースとモジュールを自分で選択**する] を選択します。

新しいトレーニング課題は、シミュレーションのやり取り後にユーザーのトレーニングページに表示されるまでに時間がかかることがあります。

#### ユーザーがシミュレーション メッセージに応答したり、シミュレーション メッセージを転送したりするとどうなりますか?

ユーザーがシミュレーション メッセージに返信したり、別のメールボックスに転送したりした場合、メッセージは通常のメール メッセージ (安全なリンクや安全な添付ファイルによる爆発を含む) のように扱われます。 [シミュレーション レポート](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights#simulation-report-for-simulations)には、シミュレーション メッセージが返信されたか転送されたかが表示されます。 シミュレーション メール内の各 URL は個々のユーザーに関連付けられているため、安全なリンクの爆発はユーザーによるクリックとして識別されます。

専用のセキュリティ操作 (SecOps) メールボックスを使用する場合は、メッセージがフィルター処理されていない状態で配信されるように、 [高度な配信ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-secops-mailboxes-in-the-advanced-delivery-policy) で SecOps として識別してください。

#### シミュレーション メッセージの配信を時間差にするにはどうすればよいですか?

配信をずらすには、次の機能を使用します。

- シミュレーションでは、 リージョンに対応した配信が提供されます。
- シミュレーション自動化には、配信をランダム化し、その他の配信の詳細を構成できる [シミュレーション スケジュール ページ](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations#simulation-schedule) があります。

リージョンに対応した配信とシミュレーションの自動化スケジュールのどちらを使用する場合でも、異なるペイロードを使用して、ユーザー間のディスカッションと識別を回避します。

#### シミュレーション メッセージ内のイメージが Outlook によってブロックされる理由

既定では、Outlook はインターネットからのメッセージの自動画像ダウンロードをブロックするように構成されています。 [画像を自動的にダウンロードするように Outlook を構成](https://support.microsoft.com/office/15e08854-6808-49b1-9a0a-50b81f2d617a)することはできますが、セキュリティへの影響 (悪意のあるコードや Web バグ (Web ビーコンまたは追跡ピクセルとも呼ばれます) の自動ダウンロードの可能性があるため、お勧めしません。

#### シミュレーション メッセージ内のリンクはクリックしていないとユーザーが言っているにもかかわらず、クリックまたはアカウント侵害イベントが見られる、または多くのユーザーで配信後数秒以内のクリック (誤検知) が見られる。 何が起こっているのでしょうか?

他のセキュリティ デバイスまたはアプリケーションがシミュレーション メッセージを検査すると、予期しないクリックや侵害のイベントが発生する可能性があります。 たとえば (ただし、これらに限定されません):

- メッセージを検査またはインターセプトする Outlook 内のアプリケーションまたはプラグイン。
- セキュリティ アプリケーションをEmailします。
- エンドポイント セキュリティまたはウイルス対策ソフトウェア。
- 報告されたメッセージを自動的にトリアージまたは自動的に応答するセキュリティ オーケストレーション、自動化、応答 (SOAR) プレイブック。

これらのツールはウェブコンテンツを検査し、フィッシングを検出することができます。 この検査は、エンドユーザーが手動でリンクをクリックしなくてもクリックテレメトリを生成できるため、シミュレーションメッセージの除外をこれらのツールで定義する必要があります。

EmailLinkClicked\_IPデータとEmailLinkClicked\_TimeStampデータは、イベントの詳細を提供する場合があります。 たとえば、配信の数秒後にクリックが発生し、IP アドレスが Microsoft、会社、またはユーザーに属していない場合、Microsoft 以外のフィルタリング システムまたは別のサービスがメッセージを傍受した可能性があります。

シミュレーション メッセージに関連するユーザー アクティビティのレポートには、 [組み込みのシミュレーション レポート](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights)を使用することをお勧めします。 他のソースからのレポート ( [高度なハンティング](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)など) が正確でない可能性があります。

安全なリンクはシミュレーション URL をラップしないため、URL はラップされていないリンクと見なされます。 ラップされていないリンクをクリックしても安全なリンクが表示されるわけではないため、シミュレーション メッセージに関連するユーザー アクティビティが [UrlClickEvents ログ](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-urlclickevents-table)に記録されない可能性があります。

Microsoft 以外のフィルタリング システムまたはサービスの場合は、次の項目を許可または除外する必要があります。

- すべての[攻撃シミュレーション トレーニング URL と](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started#simulations)対応するドメイン。 現時点では、IP アドレスの静的な一覧からシミュレーション メッセージを送信しません。
- カスタム ペイロードで使用するその他のドメイン。

#### 外部タグまたは安全に関するヒントをシミュレーション メッセージに追加できますか?

カスタム ペイロードを構成して、外部タグをメッセージに追加できます。 詳細については、「 [ペイロードの作成](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#create-payloads)」の手順 5 を参照してください。

ペイロードに安全性のヒントを追加するための組み込みオプションはありませんが、ペイロードセットアップ ウィザードの **[ペイロードの構成]** ページで次の方法を使用できます。

- 安全ヒントをテンプレートとして含む既存の電子メール メッセージを使用します。 メッセージを HTML として保存し、情報をコピーします。
- 最初の接触安全ヒントには、次のサンプル コードを使用します。

    ```html
    <table class="MsoNormalTable" border="0" cellspacing="0" cellpadding="0" align="left" width="100%" style="width:100.0%;mso-cellspacing:0in;mso-yfti-tbllook:1184;
    mso-table-lspace:2.25pt;mso-table-rspace:2.25pt;mso-table-anchor-vertical:
    paragraph;mso-table-anchor-horizontal:column;mso-table-left:left;mso-padding-alt:
    0in 0in 0in 0in">
    <tbody><tr style="mso-yfti-irow:0;mso-yfti-firstrow:yes;mso-yfti-lastrow:yes">
      <td style="background:#A6A6A6;padding:5.25pt 1.5pt 5.25pt 1.5pt"></td>
      <td width="100%" style="width:100.0%;background:#EAEAEA;padding:5.25pt 3.75pt 5.25pt 11.25pt" cellpadding="7px 5px 7px 15px" color="#212121">
      <div>
      <p class="MsoNormal" style="mso-element:frame;mso-element-frame-hspace:2.25pt;
      mso-element-wrap:around;mso-element-anchor-vertical:paragraph;mso-element-anchor-horizontal:
      column;mso-height-rule:exactly"><span style="font-size:9.0pt;font-family:
      wf_segoe-ui_normal;mso-fareast-font-family:&quot;Times New Roman&quot;;mso-bidi-font-family:
      Aptos;color:#212121;mso-ligatures:none">You don't often get email from
      this sender <a rel="noopener" href="https://aka.ms/LearnAboutSenderIdentification" tabindex="-1" target="_blank">Learn why
      this is important</a></span></p>
      </div>
      </td>
      <td width="75" style="width:56.25pt;background:#EAEAEA;padding:5.25pt 3.75pt 5.25pt 3.75pt;
      align:left" cellpadding="7px 5px 7px 5px" color="#212121"></td>
    </tr>
    </tbody></table>
    <div>
    <p class="MsoNormal"><span lang="DA" style="font-size:12.0pt;font-family:&quot;Georgia&quot;,serif;
    color:black;mso-ansi-language:DA">Insert payload content here,</span></p>
    </div>
    ```

#### ユーザーをシミュレーションに入れずにトレーニング モジュールを割り当てることができますか?

はい。 詳細については、「[攻撃シミュレーション トレーニングでのトレーニング キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-training-campaigns)」を参照してください。

#### 配信されなかったシミュレーション メッセージについて調べる操作方法

各シミュレーションの [\[ユーザー\] タブ](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#users-tab) は、 **シミュレーション メッセージ配信でフィルター処理できます。配信に失敗しました**。

送信者ドメインを所有している場合、配信不能シミュレーション レポートは配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) で返されます。 NDR のコードの詳細については、「[Exchange Onlineの配信不能レポートと SMTP エラーのEmail](https://learn.microsoft.com/ja-jp/exchange/troubleshoot/email-delivery/ndr/non-delivery-reports-in-exchange-online)」を参照してください。

### 問題を報告する

ヒント

- シミュレーション データの記録は、シミュレーションが開始されてから数分後、ユーザーがシミュレーション メッセージの操作を開始した後に開始されます。 開始時刻は固定されません。 イベントは、シミュレーションの終了後もキャプチャされます。
- Microsoft 以外のツールによって報告されたシミュレーション メッセージは、攻撃シミュレーション レポートにはキャプチャされません。
- 2025 年 12 月以降、メッセージ センターの [投稿MC1166864](https://admin.microsoft.com/AdminPortal/Home?#/MessageCenter/:/messages/MC1166864)で説明されているように、ユーザー操作シグナルはシミュレーションが終了するまで一貫してキャプチャされます。 例:

    - 妥協
    - レポート
    - 読む
    - 削除
    - 返信
    - 進む
    - 不在時 (攻撃シミュレーションの電子メールを受信した時点でアクティブな場合のみ)
    - 添付ファイルを開く

    トレーニング関連のイベント (トレーニングの完了や進行中など) は、シミュレーションが終了した後でも、トレーニング期限までのシミュレーション レポートに反映されます。

#### 攻撃シミュレーション トレーニング レポートやその他のレポートからのユーザー アクティビティ データの違い

シミュレーション メッセージに関連するユーザー アクティビティのレポートには、 [組み込みのシミュレーション レポート](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights)を使用することをお勧めします。 他のソースからのレポート ( [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)など) が正確でない可能性があります。

安全なリンクはシミュレーション URL をラップしないため、URL はラップされていないリンクと見なされます。 ラップされていないリンクをクリックしても安全なリンクが表示されるわけではないため、シミュレーション メッセージに関連するユーザー アクティビティが [UrlClickEvents ログ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-urlclickevents-table)に記録されない可能性があります。

#### 攻撃シミュレーション トレーニング レポートにアクティビティの詳細が含まれていない

攻撃シミュレーション トレーニングには、ユーザーの脅威の準備状況に関する情報を常に把握できる、豊富で実用的な分析情報が用意されています。 攻撃シミュレーション トレーニングレポートにデータが入力されていない場合は、organizationで監査ログが有効になっていることを確認します (既定ではオンになっています)。

攻撃シミュレーション トレーニングでは、イベントのキャプチャ、記録、読み取りを行うために監査ログが必要です。 監査ログをオフにすると、攻撃シミュレーション トレーニングに次の結果が生じることがあります。

- レポート データは、すべてのレポートで使用できるわけではありません。 レポートは空で表示されます。
- データを使用できないため、トレーニングの割り当てはブロックされます。

監査ログが有効になっていることを確認するか、有効にするには、「 [監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

ヒント

Microsoft 365 E5 ライセンスが割り当てられていないユーザーも、アクティビティの詳細が空になる原因となります。 レポート イベントが確実にキャプチャおよび記録されるようにするには、アクティブ ユーザーに少なくとも 1 つの E5 ライセンスが割り当てられていることを確認します。

ユーザーアクションと管理者アクションが監査されます。 管理アクティビティ API で、 [AuditLogRecordType](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema) 値 85、88、および 218 を探します。

一部の監査情報は、Defender ポータルまたは[ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudappevents-table) を使用して、Microsoft Defender XDR Advanced ハンティングの [CloudAppEvents テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)でも使用できる場合があります。

#### オンプレミスメールボックスに関する問題の報告

攻撃シミュレーション トレーニングでは、オンプレミスのメールボックスがサポートされていますが、レポート機能が低下しています。

- ユーザーがシミュレーションメールを読み取り、転送、または削除したかどうかに関するデータは、オンプレミスのメールボックスでは使用できません。
- シミュレーション電子メールを報告したユーザーの数は、オンプレミスのメールボックスでは使用できません。

ヒント

シミュレーション メッセージは、トランスポート パイプラインを介してオンプレミスのメールボックスに送信されます。 それ以外の場合、トレーニング、自動化、コンテンツ管理のエクスペリエンスは、オンプレミスのメールボックスで同じです。

#### シミュレーション レポートはすぐに更新されない

詳細なシミュレーション レポートは、キャンペーンを開始した直後には更新されません。 心配する必要はありません;レポートの更新の遅延が予想されます。

すべてのシミュレーション キャンペーンにはライフサイクルがあります。 最初に作成されると、シミュレーションは **スケジュールされた** 状態になります。 シミュレーションが開始されると、[ **進行中** ] 状態に遷移します。 完了すると、シミュレーションは **完了** 状態に遷移します。

シミュレーションが **スケジュールされた** 状態にある間、シミュレーション レポートはほとんど空です。 この段階では、シミュレーション エンジンによってターゲット ユーザーのメール アドレスが解決され、配布グループが展開され、ゲストがリストから削除されます。

[Image: スケジュールされた状態のシミュレーションを示すシミュレーションの詳細]

シミュレーションが**進行中**段階に入ると、情報がレポートに徐々に反映され始めます。

[Image: [進行中] 状態のシミュレーションを示すシミュレーションの詳細]

個々のシミュレーション レポートが **[進行中** ] 状態に移行した後に更新されるまでに最大 30 分かかることがあります。 レポート データは、シミュレーションが **完了** 状態になるまでビルドを続けます。 レポートの更新は、次の間隔で行われます。

- 最初の 60 分間は 10 分ごとに。
- 60分後から2日後まで、15分ごと。
- 2日後から7日後までは、30分ごと。
- 7 日後の 60 分ごとに。

**[概要**] ページのウィジェットは、時間の経過に伴うorganizationのシミュレーションベースのセキュリティ態勢の迅速なスナップショットを提供します。 これらのウィジェットは、全体的なセキュリティ体制と時間の経過に伴う体験を反映するため、各シミュレーション キャンペーンが完了すると更新されます。

注:

さまざまなレポート ページの **[エクスポート]** オプションを使用して、データを抽出できます。

#### ユーザーによってフィッシングとして報告されたメッセージがシミュレーション レポートに表示されない

攻撃シミュレーター トレーニングのシミュレーション レポートでは、ユーザー アクティビティの詳細が提供されます。 例:

- メッセージ内のリンクをクリックしたユーザー。
- 資格情報を渡してしまったユーザー。
- メッセージをフィッシングとして報告したユーザー。

ユーザーがフィッシングとして報告したメッセージが攻撃シミュレーション トレーニングシミュレーション レポートにキャプチャされない場合は、報告されたメッセージの Microsoft への配信をブロックしている Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) が存在する可能性があります。 メール フロー ルールが、次のメール アドレスへの配信をブロックしていないことを確認します。

- `junk@office365.microsoft.com`
- `abuse@messaging.microsoft.com`
- `phish@office365.microsoft.com`
- `not_junk@office365.microsoft.com`

#### シミュレートされたメッセージを報告した後、ユーザーにトレーニングが割り当てられます

ユーザーがフィッシング シミュレーション メッセージを報告した後にトレーニングが割り当てられる場合は、組織で報告用メールボックスを使用して https://security.microsoft.com/securitysettings/userSubmission でユーザーから報告されたメッセージを受信しているかどうかを確認してください。 レポート メールボックスの前提条件で説明されているように、多くのセキュリティ チェックをスキップするように [レポート メールボックスを構成する必要があります](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox#configuration-requirements-for-the-reporting-mailbox)。

カスタム レポート用メールボックスに必要な除外設定を行わない場合、Safe Links または Safe Attachments の保護機能によってメッセージがデトネーションされる可能性があります。 メッセージが爆発すると、トレーニングの割り当てが発生します。

### その他のよく寄せられる質問

#### Q: シミュレーション キャンペーンのターゲットユーザーに推奨される方法は何ですか?

A: ターゲット ユーザーには、いくつかのオプションを使用できます。

- すべてのユーザーを含めます (現在、40,000 人未満のユーザーを持つ組織で使用できます)。
- 特定のユーザーを選択します。
- CSV ファイルからユーザーを選択します (1 行に 1 つのメール アドレス)。
- Microsoft Entraグループを使用します。 次のグループの種類がサポートされています。
    - Microsoft 365 グループ (静的および動的)
    - 配布グループ (静的のみ)
    - メールが有効なセキュリティ グループ (静的のみ)

Microsoft Entra グループに割り当てられたキャンペーンの管理が容易であることがわかります。

#### Q: トレーニング モジュールの数はいくつですか?

現在、[トレーニング モジュール] ページには 94 個の組み込み [トレーニングがあります](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-training-modules) 。

#### Q: トレーニング モジュールや通知などのエクスペリエンスに言語はどのように使用されますか?

言語の動作は、エクスペリエンスによって異なります。

- **トレーニング モジュール**: ブラウザーのロケール設定が使用されます。 ただし、トレーニングがユーザーに割り当てられると、言語の選択が維持され、その言語で将来のトレーニングが割り当てられます。
- **エンド ユーザー通知**: メールボックスのロケール/言語設定が使用されます。
- **シミュレーション ペイロード**: 作成時に管理者が選択した言語が使用されます。
- **ランディング ページ**: Microsoft 365 アカウントの言語設定が使用されます。 ユーザーはランディング ページで言語を変更することもできます。

#### Q: CSV からのインポートまたはユーザーの追加中にユーザーをターゲットにすることに制限はありますか?

A: CSV ファイルから受信者をインポートするか、個々の受信者をシミュレーションに追加するための制限は 40,000 です。

受信者には、個々のユーザーまたはグループを指定できます。 グループには、数百または数千の受信者が含まれている可能性があります。 ユーザー数の上限は 400,000 ですが、最適なパフォーマンスを得るには、シミュレーションごとに 200,000 人のユーザーを制限することをお勧めします。

大きな CSV ファイルを管理したり、多数の個々の受信者を追加したりするのは面倒な場合があります。 Microsoft Entra グループを使用すると、シミュレーションの全体的な管理が簡略化されます。

ヒント

現在、共有メールボックスは攻撃シミュレーション トレーニングではサポートされていません。 シミュレーションでは、ユーザー メールボックスまたはユーザー メールボックスを含むグループをターゲットにする必要があります。

グループが展開され、シミュレーション、シミュレーションの自動化、またはトレーニング キャンペーンを保存するときにユーザーの一覧が生成されます。

#### Q: 特定の期間にデプロイできるシミュレーションの数の制限はありますか?

A. いいえ。ただし、多くの並列シミュレーションを起動すると低速になる可能性があります。 [サービスのメッセージ レート制限では、](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#receiving-and-sending-limits)シミュレーション メッセージ レートも制約されます。

#### Q: Microsoft は他の言語でペイロードを提供していますか?

A: 現在、英語、スペイン語、ドイツ語、日本語、フランス語、ポルトガル語、オランダ語、イタリア語、スウェーデン語(簡体字)、ノルウェー語、ボクマル、ポーランド語、ロシア語、フィンランド語、韓国語、トルコ語、ハンガリー語、ヘブライ語、タイ語、アラビア語、ベトナム語、スロバキア語、ギリシャ語、インドネシア語、ルーマニア語、スロベニア語、クロアチア語、カタロニア語、その他の 40 以上のローカライズされたペイロードがあります。 既存のペイロードを他の言語に直接または機械翻訳すると、不正確になり、関連性が低下すると判断されました。

つまり、カスタム ペイロード作成エクスペリエンスを使用して、任意の言語で独自のペイロードを作成できます。 また、特定の地域のユーザーをターゲットにするために使用された既存のペイロードを収集することも強くお勧めします。 つまり、攻撃者がコンテンツをローカライズできるようにします。

#### Q: 利用できるトレーニング ビデオの数はいくつですか?

A: 現在、コンテンツ ライブラリには 85 を超えるトレーニング モジュールが用意されています。

#### Q: 管理ポータルとトレーニングエクスペリエンスのために他の言語に切り替えるにはどうすればよいですか?

A: Microsoft 365 または Office 365では、言語構成はユーザー アカウントごとに固有で一元化されています。 言語設定を変更する方法については、「 [Microsoft 365 for Business で表示言語とタイム ゾーンを変更する](https://support.microsoft.com/office/6f238bff-5252-441e-b32b-655d5d85d15b)」を参照してください。

構成の変更は、すべてのサービス間で同期するまでに最大 30 分かかる場合があります。

#### Q: 実際のキャンペーンを開始する前に、テスト シミュレーションをトリガーして、どのように見えるかを理解できますか?

A:はい、できます。 新しいシミュレーション ウィザードの最後の **[シミュレーションの確認** ] ページで、[ **テストの送信**] を選択します。 このオプションは、現在ログインしているユーザーにサンプル フィッシング シミュレーション メッセージを送信します。 受信トレイでフィッシング メッセージを検証した後、シミュレーションを送信できます。

[Image: [シミュレーションの確認] ページの [テストの送信] ボタン]

ヒント

[[ペイロード\]](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#send-a-test) ページから **[テストの送信**] を使用することもできます。 ただし、選択したペイロードをシミュレーションで使用した場合は、集計レポートにテスト メッセージが表示されます。 結果をエクスポートするか、[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/report-m365defender-reports-overview)を使用して結果をフィルター処理できます。

#### Q: 同じシミュレーション キャンペーンの一環として、別のorganizationに属しているユーザーをターゲットにすることはできますか?

回答: いいえ。 現時点では、組織間シミュレーションはサポートされていません。 対象となるすべてのユーザーが同じorganization内にあることを確認します。 他組織のすべてのユーザーまたはゲストは、シミュレーション キャンペーンから除外されます。

#### Q: リージョン対応の配信のしくみ

A: リージョン認識配信は、ターゲットユーザーのメールボックスのタイムゾーン属性を「not before」ロジックで使い、メッセージの配信タイミングを決定します。 各受信者は各受信者自身のメールボックスのタイムゾーンで予定された時間帯にシミュレーションを受け取り、それ以前には受け取ることはありません。 もしその現地時間が配信開始日にすでに過ぎている場合、受信者は翌日の同じ現地時間にメッセージを受け取ります。 シミュレーションメッセージはスロットルされたバッチで配信されるため、配信は予定された開始後に段階的に完了し、大規模なシミュレーションでは時間がかかることがあります。 たとえば、次のようなシナリオについて考えてみます。

- 太平洋タイム ゾーン (UTC-8) の午前 7 時に、管理者はキャンペーンを作成し、同じ日の午前 9 時に開始するようにスケジュールします。
- UserA は東部タイム ゾーン (UTC-5) にあります。
- UserB は太平洋タイム ゾーンにも含まれます。

同じ日の午前 9 時に、シミュレーション メッセージが UserB に送信されます。 リージョン対応の配信では、太平洋標準時の午前 9:00 は東部標準時の午後 12:00 であるため、メッセージは同じ日に UserA に送信されません。 代わりに、メッセージは翌日の午前 9 時 (東部標準時) に UserA に送信されます。

そのため、リージョン対応配信が有効になっているキャンペーンの最初の実行では、シミュレーション メッセージが特定のタイム ゾーンのユーザーにのみ送信されたように見える場合があります。 ただし、時間が経過し、スコープに入るユーザーが増えるにつれて、対象ユーザーが増えます。

リージョン対応配信を使用しない場合、キャンペーンは設定しているユーザーのタイム ゾーンに基づいて開始されます。

#### Q: Microsoft は、資格情報の収集シミュレーション手法で使用される [Credential Harvest サインイン] ページでユーザーが入力した情報を収集または格納しますか?

回答: いいえ。 資格情報窃取サインイン ページに入力された情報はすべて、通知されることなく破棄されます。 "クリック" のみが記録され、侵害イベントがキャプチャされます。 Microsoft は、この手順でユーザーが入力した詳細を収集、ログ記録、または保存しません。

#### Q: シミュレーション情報はどのくらいの期間保持されますか? シミュレーション データを削除できますか?

A: 次の表を参照してください。

| データ型 | 保持 |
| --- | --- |
| シミュレーション メタデータ | [管理者が最初にシミュレーションを削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#remove-simulations)しない限り、18 か月。 |
| シミュレーションの自動化 | [管理者が最初にシミュレーション自動化を削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations#remove-simulation-automations)しない限り、18 か月。 |
| ペイロードの自動化 | [管理者が最初にペイロードの自動化を削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payload-automations#remove-payload-automations)しない限り、18 か月。 |
| シミュレーション メタデータのユーザー アクティビティ | [管理者が最初にシミュレーションを削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#remove-simulations)しない限り、18 か月。 |
| グローバル ペイロード | Microsoft によって削除されない限り永続化されます。 |
| テナント ペイロード | [管理者がアーカイブされたペイロードを最初に削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#remove-archived-payloads)しない限り、18 か月。 |
| トレーニング メタデータのユーザー アクティビティ | [管理者が最初にシミュレーションを削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#remove-simulations)しない限り、18 か月。 |
| MDO推奨のペイロード | 6 か月。 |
| グローバルなエンドユーザー向け通知 | Microsoft によって削除されない限り永続化されます。 |
| テナントのエンド ユーザーへの通知 | [管理者が最初に通知を削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-end-user-notifications#remove-end-user-notifications)しない限り、18 か月。 |
| グローバル ログイン ページ | Microsoft によって削除されない限り永続化されます。 |
| テナント ログイン ページ | [管理者がログイン ページを最初に削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-login-pages#remove-login-pages)しない限り、18 か月。 |
| グローバル ランディング ページ | Microsoft によって削除されない限り永続化されます |
| テナント ランディング ページ | [管理者が最初にランディング ページを削除](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-landing-pages#remove-landing-pages)しない限り、18 か月。 |

テナント全体が削除された場合、攻撃シミュレーションのトレーニング データは 90 日後に削除されます。

詳細については、「[Office 365のMicrosoft Defenderのデータ保持情報」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-data-retention)参照してください。

#### Q: API を使用してシミュレーションを作成、表示、管理できますか?

A:はい、できます。 読み取りと書き込みのシナリオは、Microsoft Graph APIを使用してサポートされています。

- `AttackSimulation.Read.All`:
    - シミュレーション メタデータの読み取り
    - ユーザー アクティビティの読み取り
    - トレーニングデータの読み取り
    - 再犯者を読み取る
- `AttackSimulation.ReadWrite.All`: 指定したペイロード、通知、ログイン ページを使用してシミュレーションを実行します。

詳細については、「Office 365[のMicrosoft Defenderの一環として、攻撃シミュレーション トレーニングのシミュレーションとレポート API の概要を](https://learn.microsoft.com/ja-jp/graph/api/attacksimulationroot-list-simulations)[一覧表示](https://learn.microsoft.com/ja-jp/graph/api/resources/report-m365defender-reports-overview)する」を参照してください。

#### Q: カスタム ペイロードを削除できますか?

A:はい、できます。 最初にペイロードをアーカイブしてから、アーカイブされたペイロードを削除します。 手順については、「[ペイロードのアーカイブ](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#archive-payloads)」を参照してください。

#### Q: 組み込みのペイロードを変更できますか?

A: 直接ではありません。 組み込みのペイロードをコピーし、コピーを変更できます。 手順については、「 [ペイロードのコピー](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#copy-payloads)」を参照してください。

#### Q: 組み込み (グローバル) ペイロードで使用されるサード パーティのブランドまたはロゴに関するMicrosoftのガイダンスは何ですか?

A: Microsoftは、お客様が実際の攻撃手法をシミュレートするのに役立つ攻撃シミュレーション トレーニング ペイロードを提供します。 Microsoftは法的なアドバイスを提供せず、お客様は各自の環境でペイロードの適切な使用を決定する責任を負います。 適用される法律、商標の使用、またはその他の法的な考慮事項に関する質問については、お客様は独自の法律アドバイザーに相談する必要があります。 このガイダンスは、グローバル ペイロード (Microsoft によって提供される) とテナント ペイロード (作成するカスタム ペイロード) にも同様に適用されます。 法的な考慮事項の詳細については、「 [ペイロードの作成](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#create-payloads)」を参照してください。

#### Q: QR コード シミュレーションを実行しようとしていますが、QR コードをスキャンすると、ランディング ページではなく "ping 成功" と表示されますか?

A: ペイロード エディターに QR コードを挿入すると、[**フィッシング リンク**] セクションで選択したベース フィッシング URL &gt;**[URL の選択]** にマップされます。 QR コードは、電子メール メッセージに画像として挿入されます。 [ **テキスト** ] タブから [ **コード** ] タブに切り替えると、挿入されたイメージが Base64 形式で表示されます。 イメージの先頭には、 `<div id="QRcode"...>`が含まれています。 シミュレーションで使用する前に、完成したペイロードに `<div id="QRcode"...>` が含まれていることを確認してください。

シミュレーションの作成時に、QR コードをスキャンするか、[テストの **送信]** を使用してペイロードを確認した場合、QR コードは選択したベース フィッシング URL を指します。

ペイロードがシミュレーションで使用されると、サービスは QR コードを動的に生成された QR コードに置き換えて、クリックと侵害のメトリックを追跡します。 QR コードのサイズ、位置、および形状は、ペイロードで構成した構成オプションと一致します。 実際のシミュレーション中に QR コードをスキャンすると、構成されたランディング ページに移動します。

#### Q: HTML でペイロードを作成しようとしていますが、ペイロード エディターがデザインから特定のコンテンツを削除しているようですか、またはペイロードを保存していないようですか?

A: 現在、ペイロード エディターでは次の HTML タグはサポートされていません: `applet, base, basefont, command, embed, frame, frameset, iframe, keygen, link, meta, noframes, noscript, param, script, object, title`。

大文字と小文字を区別しない次の用語を含むペイロードはブロックされます: `IRS, I.R.S., Internal Revenue Service, Inland Revenue Service, Treasury`。 この動作は、「ペイロードの作成」で説明されている特定の政府関連の商標とシンボルの使用に関する制限に合 [わせて調整されます](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads#create-payloads)。 ペイロードが予期せず拒否された場合は、これらの用語のコンテンツを確認して削除します。

#### Q: 既存のシミュレーションで使用されているコンテンツを変更するとどうなりますか?

A: シミュレーション自体とは別に、シミュレーションで使用される主要な要素を変更できます。 例:

- ペイロード
- モジュール
- ログイン ページ
- ランディング ページ

シミュレーション コンテンツは起動時に評価されるため、シミュレーションで使用されるペイロード、モジュール、ログイン ページ、またはランディング ページは、コンテンツを変更したときのシミュレーションの状態によって異なります。

- **アクティブ** または **進行中**: このシミュレーションは既に起動されているため、コンテンツの変更は使用されません。
- **スケジュール済み**: シミュレーションはまだ起動されていないため、コンテンツの変更は起動時の状況で使用されます。

#### Q: ペイロードのクリックが既に発生した後にシミュレーションをキャンセルした場合はどうなりますか? シミュレーションがキャンセルされたにもかかわらず、それらのユーザーは繰り返し違反者と見なされていますか?

*繰り返し違反者*は、連続するシミュレーションによって侵害されたユーザーです (資格情報をあきらめました)。 連続するシミュレーションの既定値は 2 ですが、 [しきい値を構成](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-settings#configure-the-repeat-offender-threshold)できます。

進行中のシミュレーションを取り消すと、取り消し前に資格情報を入力したユーザーは、繰り返し違反者としてカウントされるか、レポートで侵害されます。
<!-- /MSL-PAGE -->
