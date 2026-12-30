# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Office 365 (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 26

---

<!-- MSL-PAGE {"url":"defender-office-365/priority-accounts-turn-on-priority-account-protection"} -->
## Office 365のMicrosoft Defenderで優先度アカウント保護を構成して確認する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection
- Service: defender-office-365
- Article date: 2026-07-03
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

---

<!-- MSL-PAGE {"url":"defender-office-365/protection-stack-microsoft-defender-for-office365"} -->
## Office 365用のMicrosoft Defenderの段階的な脅威保護スタック - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365
- Service: defender-office-365
- Article date: 2025-07-07
- Summary: 受信メッセージが、エッジ保護から配信後の保護まで、Office 365 Microsoft Defenderの 4 フェーズ脅威フィルタリング スタックを通過する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

この記事では、Office 365のMicrosoft Defenderの保護*スタック (フィルター 処理スタック*とも呼ばれます) について説明します。 スタックには 4 つのフェーズがあります。 通常、受信メールは配信前に 4 つのフェーズすべてを通過しますが、実際のパスはorganizationの Defender for Office 365構成によって異なります。

ヒント

Defender for Office 365 protection のすべての 4 つのフェーズの統合されたグラフィックについては、この記事の最後に注目してください。

### フェーズ 1: エッジ保護

残念ながら、エッジ ブロックは、攻撃者が克服するために比較的簡単になりました。 ここでは過去数年間よりも少ないトラフィックがブロックされますが、Edge 保護はスタックの重要な部分のままです。

エッジ ブロックは自動で設計されています。 誤検知 (不正とマークされた良好なメール) の場合、送信者には問題に対処するための情報が通知されます。 評価が限られた信頼できるパートナーのコネクタを使用すると、配信可能性を確保したり、新しいエンドポイントのオンボード時に一時的なオーバーライドを行ったりすることができます。

[Image: Defender for Office 365 でのフェーズ 1 フィルター処理]

1. **ネットワーク調整は** 、特定のインフラストラクチャセットが送信できるメッセージの数を制限することで、Microsoft 365 インフラストラクチャと顧客をサービス拒否 (DoS) 攻撃から保護します。
2. **IP レピュテーションとスロットリング**は、既知の悪質な接続元 IP アドレスからのメッセージをブロックします。 特定のIPが短時間に多数のメッセージを送信した場合、そのIPは送信制限されます。
3. **ドメイン 評判は** 、既知の無効なドメインからのメッセージをブロックします。
4. **ディレクトリ ベースのエッジ フィルター** ブロックは、SMTP を介して組織のディレクトリ情報を収集しようと試みます。
5. **バックスキャター検出**により、無効な配信不可レポート (NDRs) を通じて組織が攻撃されるのを防ぎます。
6. **コネクタの強化されたフィルター処理** ( *リストのスキップ*とも呼ばれます) は、メールが Microsoft 365 に配信される前にサービスまたはデバイスを通過するときに認証情報を保持します。 この機能により、複雑なルーティングシナリオやハイブリッド ルーティング シナリオでも、ヒューリスティック クラスタリング、なりすまし対策、フィッシング対策の機械学習モデルなど、フィルター処理スタックの精度が向上します。

### フェーズ 2: 送信者インテリジェンス

送信者インテリジェンスの機能は、スパム、一括、偽装、および未承認のスプーフィング メッセージをキャッチするために重要であり、フィッシング検出にも考慮されます。 これらの機能のほとんどは個別に構成できます。

[Image: Defender for Office 365 でのフィルター処理のフェーズ 2 は送信者インテリジェンスです]

1. **アカウントの侵害検出** では、アカウントの異常な動作が侵害と一致する場合にアラートが発生します。 場合によっては、organizationのセキュリティ運用チームによって問題が解決されるまで、ユーザー アカウントの電子メールの送信がブロックされます。
2. **Email認証**には、送信者が承認された本物のメーラーであることを確認するために、顧客が構成した方法とクラウドに設定された方法の両方が含まれます。 これらの方法は、スプーフィングに抵抗します。

    - **SPF** は、organizationに代わってメールを送信できる IP アドレスとサーバーを一覧表示する DNS TXT レコードに基づいてメールを拒否できます。
    - **DKIM** は、送信者を認証する暗号化された署名を提供します。
    - **DMARC** を使用すると、管理者は SPF と DKIM をドメインに必要なマークを付け、これら 2 つのテクノロジの結果間の調整を強制できます。
    - **ARC** は DMARC 上に構築され、認証チェーンの記録中にメーリング リストの転送を処理します。
3. **スプーフィング インテリジェンス** は、組織または既知の外部ドメインを模倣する悪意のある送信者から、"なりすまし" (別のアカウントに代わってメールを送信したり、メーリング リストを転送したりする) を許可されている送信者をフィルター処理します。 正当な "代理" メールと、スパムやフィッシング メッセージを配信するなりすまし送信者を分離します。

    **組織内のスプーフィング インテリジェンスは**、organization内のドメインからのスプーフィング試行を検出してブロックします。
4. **クロスドメイン スプーフィング インテリジェンスは**、organization外のドメインからのスプーフィング試行を検出してブロックします。
5. **一括フィルター処理** を使用すると、管理者は、メッセージが一括送信者から送信されたかどうかを示す一括苦情レベル (BCL) のしきい値を構成できます。 管理者は、スパム対策ポリシーの BCL しきい値を使用して、スパムとして扱う一括メールのレベルを決定できます。
6. **メールボックス インテリジェンス**は、標準的なユーザーのメールの動作から学習します。 ユーザーの通信グラフを使用して、送信者が通常は通信相手と見なされるが、実際には悪意があると思われる場合を検出します。 このメソッドは偽装を検出します。
7. **メールボックス インテリジェンス偽装** では、各ユーザーの個々の送信者マップに基づいて、強化された偽装結果を有効または無効にします。 有効にすると、この機能は偽装を識別するのに役立ちます。
8. **ユーザー偽装** を使用すると、管理者は、偽装される可能性が高い高価値ターゲットの一覧を作成できます。 送信者が保護対象の高価値アカウントと名前や住所が一致しているように見えるだけのメッセージが届いた場合、そのメッセージにはマークやタグが付けられます (例: * の *trαcye@contoso.com*tracye@contoso.com*)。
9. **ドメイン偽装** は、受信者のドメインに似たドメインを検出し、内部ドメインのように見えます。 たとえば、このなりすまし *tracye@liwαre.com は * に関するものです*tracye@litware.com*。

### フェーズ 3: コンテンツ フィルタリング

このフェーズでは、フィルター 処理スタックは、ハイパーリンクや添付ファイルなど、メッセージの特定の内容を処理します。

[Image: MDO でのフェーズ 3 フィルター処理はコンテンツ フィルター処理です]

1. **トランスポート ルール** (メール フロー ルールとも呼ばれます) を使用すると、メッセージに対して同じ範囲の条件が満たされた場合に、管理者は幅広いアクションを実行できます。 organizationを通過するすべてのメッセージは、有効なメール フロー ルールに対して評価されます。
2. **Microsoft Defenderウイルス対策**は、添付ファイル内のすべての既知のマルウェアを検出するために使用されます。
3. ウイルス対策エンジンは、ファイル名拡張子に関係なく、真の型照合を使用してファイルの種類を検出します (たとえば、`exe`に名前が変更された`txt`ファイルは`exe`ファイルとして検出されます)。 この機能を使用すると、管理者によって指定された **ファイルの種類** を正しくブロックする型のブロック (共通の添付ファイル フィルターとも呼ばれます) を使用できます。 サポートされているファイルの種類の一覧については、 [一般的な添付ファイル フィルターでの True 型の一致に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#true-type-matching-in-the-common-attachments-filter)参照してください。
4. Office 365のMicrosoft Defenderが悪意のある添付ファイルを検出すると、ファイルのハッシュとそのアクティブなコンテンツのハッシュが識別されます。 **添付ファイルのレピュテーション ブロック**は、Microsoft Defender Antivirus のクラウド呼び出しを通じて、Microsoft 365 とエンドポイントでそのファイルをブロックします。
5. **ヒューリスティック クラスタリング**では、ファイルが配信ヒューリスティックに基づいて疑わしいと判断できます。 疑わしい添付ファイルが見つかると、キャンペーン全体が一時停止し、ファイルがサンドボックス化されます。 ファイルが悪意があると検出された場合、キャンペーン全体がブロックされます。
6. **機械学習モデル**は、メッセージのヘッダー、本文コンテンツ、URL に基いて、フィッシングの試行を検出します。
7. Microsoft では、URL サンドボックスからの評判の決定と、URL 評判ブロックの Microsoft 以外のフィードからの **URL 評判**を使用して、既知の悪意のある URL を持つメッセージをブロックします。
8. **コンテンツ ヒューリスティックス**では、機械学習モデルを使用して、メッセージの本文内の構造と単語の頻度に基づいて疑わしいメッセージを検出できます。
9. **安全な添付ファイルは**、Office 365のお客様向けの Defender 用の添付ファイルをサンドボックス化し、動的分析を使用して、前に見たことのない脅威を検出します。
10. **リンクされたコンテンツの破壊**は、メール内のファイルにリンクしているすべての URL を添付ファイルとして扱い、配信時にファイルを非同期的にサンドボックス化します。
11. **URL の破壊**は、アップストリームのフィッシング対策テクノロジで疑わしいメッセージまたは URL が検出された場合に発生します。 URL 爆発は、配信時にメッセージ内の URL をサンドボックス化します。

### フェーズ 4: 配信後の保護

最後のステージは、メールまたはファイルの配信後に行われ、さまざまなメールボックスのメールや、Microsoft Teamsなどのクライアントに表示されるファイルやリンクに対して動作します。

[Image: Defender for Office 365 のフェーズ 4 フィルター処理は、配信後の保護です]

1. **安全なリンク**は、Defender for Office 365 のクリック時保護です。 メッセージ内の URL は、ユーザーがターゲット サイトにリダイレクトされる前にユーザーがクリックしたときに、最新の評判に対してチェックされます。 URL は、そのレピュテーションを更新するために、非同期にサンドボックスで処理されます。
2. **フィッシングの 0 時間自動消去 (ZAP)** は、既にExchange Onlineメールボックスに配信されている悪意のあるフィッシング メッセージをさかのぼって検出して中和します。
3. **マルウェアの ZAP** は、既にExchange Onlineメールボックスに配信されている悪意のあるマルウェア メッセージをさかのぼって検出し、中和します。
4. **スパムの ZAP** は、既にExchange Onlineメールボックスに配信されているスパム メッセージをさかのぼって検出して中和します。
5. **キャンペーン ビュー** を使用すると、管理者は、どのチームよりも迅速かつ完全に攻撃の全体像を確認できます。 Microsoft では、サービス内の膨大な量のフィッシング対策、スパム対策、マルウェア対策のデータを使用してキャンペーンを特定し、管理者はターゲット、影響、フローなど、それらを最初から最後まで調査できます。 この情報は、ダウンロード可能なキャンペーンの書き込みでも利用できます。
6. **サポートされているバージョンの Outlook**[の組み込みの \[レポート\] ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)を使用すると、ユーザーは誤検知 (誤って不適切とマークされた良いメール) や誤検知 (不適切なメール) を Microsoft に簡単に報告して、詳細な分析を行うことができます。
7. **Office クライアントの安全なリンク**は、Word、PowerPoint、Excel などのサポートされている Office アプリ内で、同じ安全なリンクのクリック時の保護をネイティブに提供します。
8. **OneDrive、SharePoint、および Teams の保護では、OneDrive、SharePoint、および** Microsoft Teamsで、悪意のあるファイルに対して同じ安全な添付ファイル保護がネイティブに提供されます。
9. ファイルを指す URL が配信後に選択されると、 **リンクされたコンテンツの爆発** によって、ファイルのサンドボックス化が完了し、URL が安全であることが判明するまで警告ページが表示されます。

### フィルター処理スタック図

最終的な図 (図のすべての部分と同様) *は、製品の成長と開発に伴って変更される可能性があります*。 このページをブックマークし、更新プログラムについて質問する必要がある場合は、ページの下部にある **フィードバック** オプションを使用します。 次の図は、すべてのフェーズを順番に含むスタックを示しています。

[Image: Defender for Office 365でのフィルター処理のすべてのフェーズを、1 から 4 の順に選択します]

*MSFTTracyP と、このコンテンツに関する Giulian Garruba へのドキュメント執筆チームからの特別な感謝*。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-about"} -->
## Microsoft 365 で検疫された電子メール メッセージ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about
- Service: defender-office-365
- Article date: 2026-07-17
- Summary: Microsoft 365 のメール検疫について説明します。これには、検疫メッセージの検出、保持のしくみ、管理者とユーザーが検疫済みアイテムを管理する方法が含まれます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、検疫を使用して、潜在的に危険なメッセージや不要なメッセージを保持できます。

注:

中国の 21Vianet が運営する Microsoft 365 では、検疫は現在、Microsoft Defender ポータルでは使用できません。 検疫は、従来の Exchange 管理センター (クラシック EAC) でのみ使用できます。

Microsoft 365 で検疫を完全にオフにすることはできません。 マルウェアと信頼度の高いフィッシング メッセージは、サービスを保護するために常に検疫されます。 管理者は、スパム対策ポリシーとフィッシング対策ポリシーの検疫ではなく、迷惑メール Email フォルダーにメッセージを配信するアクションを変更することで、検疫されたメッセージを減らすことができます。

検出されたメッセージが既定で検疫されるかどうかは、次の要因によって異なります。

- メッセージを検出した保護機能。 たとえば、次の検出項目は常に隔離されます。
    - [マルウェア対策ポリシーによるマルウェア](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)検出^\*^。
    - 安全な添付ファイルの[組み込み保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)など、[安全な添付ファイルポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)によるマルウェアまたはフィッシングの検出^\*^。
    - [スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)による信頼度の高いフィッシング検出。
- Standard または Strict の[プリセットのセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を使用しているかどうか。 厳格プロファイルは、標準プロファイルよりも多くの種類の検出項目を隔離します。

^\*^ 高度な配信ポリシーで識別される SecOps メールボックスでは、マルウェアのフィルター処理はスキップされます。 詳細については、「 [Microsoft 以外のフィッシング シミュレーションと SecOps メールボックスへの電子メール配信の高度な配信ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)」を参照してください。

Microsoft 365 の電子メール保護機能の既定のアクション (事前設定されたセキュリティ ポリシーを含む) については、「 [クラウド組織向けの推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の機能テーブルで説明されています。

スパム対策とフィッシング対策の保護の場合、管理者は既定の脅威ポリシーを変更したり、迷惑メール Email フォルダーに配信するのではなく、メッセージを検疫するためのカスタム脅威ポリシーを作成したりすることもできます。 手順については、次の記事を参照してください。

- [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)
- [Microsoft Defender for Office 365 がない場合にフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)
- [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)

[サポートされている機能](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)の脅威ポリシーには、1 つ以上の*検疫ポリシー*が割り当てられます (脅威ポリシー内の各アクションには、関連付けられた検疫ポリシーの割り当てがあります)。

ヒント

検疫されたメッセージに対して管理者またはユーザーが実行したすべてのアクションが監査されます。 監査された検疫イベントの詳細については、「[Office 365 Management API の検疫スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#quarantine-schema)」を参照してください。

### 検疫ポリシー

*検疫ポリシーでは、* ユーザーが検疫されたメッセージに対して実行できる操作と実行できない操作、およびユーザーがそれらのメッセージの検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

ヒント

[さまざまな言語のカスタマイズされた検疫通知を](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#customize-quarantine-notifications-for-different-languages)作成できます。 [検疫通知でカスタム ロゴを使用](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#customize-all-quarantine-notifications)することもできます。

保護機能の判定結果に割り当てられた既定の検疫ポリシーでは、ユーザーが自分宛ての検疫済みメッセージ（ユーザーが受信者であるメッセージ）に対して従来どおり利用できる機能が維持されます。 詳細については、[ユーザーによる隔離されたメッセージの検索と解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表を参照してください。

たとえば、マルウェアまたは高信頼フィッシングとして検疫されたメッセージを処理できるのは管理者だけです。 既定では、ユーザーは、スパム、バルク、フィッシング、なりすまし、ユーザー偽装、ドメイン偽装、またはメールボックス インテリジェンスとして検疫されたメッセージを処理できます。

管理者は、ユーザーの制限が少ない、または制限が厳しい機能を定義するカスタム検疫ポリシーを作成して適用し、検疫通知を有効にすることもできます。 詳細については、「 [検疫ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

ユーザーと管理者の両方が検疫されたメッセージを操作できます。

- 管理者は、マルウェアとして検疫されたメッセージ、信頼度の高いフィッシング、またはメール フロー ルール (トランスポート ルールとも呼ばれます) の結果として検疫されたメッセージなど、すべてのユーザーのすべての種類の検疫済みメッセージを操作できます。 詳細については、「 [検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。

    ヒント

    検疫からすべてのメッセージをダウンロードして解放するために必要なアクセス許可については、「検疫されたメッセージとファイルを管理者として管理する」の「 [開始する前に知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#what-do-you-need-to-know-before-you-begin) っておくべきこと」を参照してください。
- ユーザーは、メッセージを検疫した保護機能と、対応する検疫ポリシーの設定に基づいて、検疫されたメッセージを操作できます。 詳細については、「[ユーザーによる検疫済みメッセージの検索と解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)」を参照してください。

    注:

    次のシナリオでは、検疫ポリシーの構成方法に関係なく、受信者は検疫されたメッセージを解放できません。

    - マルウェア対策ポリシーによってマルウェアとして検疫されたメッセージ。
    - 安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫されたメッセージ。
    - スパム対策ポリシーによって高信頼フィッシングとして検疫されたメッセージ。

    検疫ポリシーで受信者がメッセージを解放できる場合、これらの検疫されたメッセージのリリースのみを *要求* できます。
- 管理者は、検疫から Microsoft に誤検知を報告できます。 詳細については、「 [検疫済みメールに対するアクションの実行](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#take-action-on-quarantined-email) 」および「 [検疫されたファイルに対するアクションの実行](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#take-action-on-quarantined-files)」を参照してください。
- ユーザーは、ユーザーが報告した設定の [検疫からのレポート] 設定に基づいて、 **検疫から** Microsoft に誤検知を [報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)することもできます。

#### 検疫の保持

検疫されたメッセージまたはファイルの有効期限が切れるまでの検疫済みメッセージまたはファイルの保持期間は、メッセージまたはファイルが検疫された理由によって異なります。 次の表では、機能とそれに対応する保持期間について説明します。

| 検疫の理由 | 既定の保有期間 | カスタマイズ可能ですか？ | 注釈 |
| --- | --- | --- | --- |
| スパム、信頼度の高いスパム、フィッシング、信頼度の高いフィッシング、またはバルク メールに分類され、スパム対策ポリシーによって検疫されたメッセージ。 | 15 日 <br>- 既定のスパム対策ポリシー。<br>- PowerShell または Microsoft Defender ポータルで作成するスパム対策ポリシー。<br><br> 30 日間 <br>- 標準および厳格な[プリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#appendix) | はい^\*^ | この値は、既定のスパム対策ポリシーとカスタムスパム対策ポリシーで 1 日から 30 日まで構成できます。 詳細については、**スパム対策ポリシーを構成する** の *スパムを検疫に保持する日数* ([QuarantineRetentionPeriod](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)) 設定を参照してください。 ^\*^Standardまたは厳密な事前設定されたセキュリティ ポリシーの値を変更することはできません。 |
| フィッシング対策ポリシーによって検疫されたメッセージ: <br>- **すべてのクラウド メールボックスのフィッシング対策ポリシー**: なりすましインテリジェンス。<br>- **Defender for Office 365のフィッシング対策ポリシー**: ユーザー偽装保護、ドメイン偽装保護、メールボックス インテリジェンス保護。 | 15 日または 30 日 | はい^\*^ | この保持期間は、**スパム対策**ポリシー*の [この数日間の検疫でスパムを保持*する (**QuarantineRetentionPeriod**)] 設定によっても制御されます。 保持期間は、受信者が定義されている最初に一致する **スパム対策** ポリシーの値です。 |
| マルウェア対策ポリシーによって検疫されたメッセージ (マルウェア メッセージ)。 | 30 日間 | 不要 | マルウェア対策ポリシー (既定のポリシーまたはカスタム ポリシー) で *共通の添付ファイル フィルター* を有効にした場合、影響を受ける受信者への電子メール メッセージの添付ファイルは、true 型の照合を使用するファイル拡張子のみに基づいてマルウェアとして扱われます。 ほとんどの実行可能ファイルの種類の定義済みのリストは既定で使用されますが、リストをカスタマイズできます。 詳細については、「 [マルウェア対策ポリシーの一般的な添付ファイル フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)」を参照してください。 |
| メール フロー ルールによって検疫されたメッセージ。アクションが [ **ホストされている検疫にメッセージを配信する** (*検疫)]* です。 | 30 日間 | 不要 |  |
| Defender for Office 365の安全な添付ファイル ポリシーによって検疫されたメッセージ (マルウェアまたはフィッシング メッセージ)。 | 30 日間 | 不要 |  |
| Defender for Office 365の安全な添付ポリシーで隔離されているメッセージで、暗号化(パスワード保護)された添付ファイルが含まれており、スキャンできないものです。 | 30 日間 | 不要 | 管理者はパスワードなしでこれらのメッセージを公開できます。 ユーザーは添付パスワードを提供し、自分のメッセージを再スキャンし、隔離ポリシーが許可すれば公開される可能性があります。 詳細については、 [安全な添付ポリシーの暗号化(パスワード保護)添付](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#encrypted-password-protected-attachments-in-safe-attachments-policies)ファイルをご覧ください。 |
| SharePoint、OneDrive、Microsoft Teams 向けに「Safe Attachments」によって隔離されたファイル (マルウェアファイル)。 | 30 日間 | 不要 | SharePoint または OneDrive で検疫されたFilesは、30 日後に検疫から削除されますが、ブロックされたファイルは SharePoint または OneDrive のブロック状態のままです。 |
| Defender for Office 365 の Microsoft Teams 向けゼロ時間自動保護 (ZAP) によって隔離されたチャットおよびチャネル内のメッセージ | 30 日間 | 不要 |  |

保持期間後にメッセージが検疫から期限切れになると、メッセージは完全に削除され、回復できません。

検疫の詳細については、「 [検疫に](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-faq)関する FAQ」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-admin-manage-messages-files"} -->
## 管理者として検疫済みメッセージとファイルを管理する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files
- Service: defender-office-365
- Article date: 2026-10-20
- Summary: 管理者は、クラウド メールボックスを使用する Microsoft 365 組織のすべてのユーザーの検疫済みメッセージを表示および管理する方法について説明します。 Office 365のMicrosoft Defenderを持つ組織の管理者は、SharePoint、OneDrive、およびMicrosoft Teamsで検疫されたファイルを管理することもできます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、検疫は、 [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)によって検出された、潜在的に危険または不要なメッセージを保持します。 管理者は、すべてのユーザーのすべての種類の検疫済みメッセージとファイルを表示、解放、削除できます。

Defender for Office 365 が含まれている、またはアドオン サブスクリプションとして利用している Microsoft 365 組織の管理者は、[SharePoint、OneDrive、Microsoft Teams 向け Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) によって検疫されたファイルや、[Zero-hour auto purge (ZAP) によって検疫された](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams) Microsoft Teams メッセージを管理することもできます。

ユーザーは、サポートされている電子メール保護機能の *検疫ポリシー* に基づいて、検疫 [されたほとんどのメール メッセージを](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)管理できます。 特に、管理者は検疫ポリシーを使用して次の構成を行うことができます。

- 検疫されたメッセージについて受信者に通知されるかどうか。
- 受信者が検疫されたメッセージに対して実行できるアクション。

検疫ポリシーの詳細については、「検疫ポリシー [の構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

管理者とユーザーは、組織の[ユーザー報告の設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)に応じて、隔離から Microsoft に誤検知を報告できます。

検疫されたメッセージは、Microsoft Defender ポータルまたは [powerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で表示および管理します。

検疫されたメッセージを管理者として管理する方法については、この短いビデオをご覧ください。

ヒント

この記事のコンパニオンとして、[Office 365セットアップ ガイドのMicrosoft Defender](https://setup.cloud.microsoft/defender/office-365-setup-guide)を参照して、ベスト プラクティスを確認し、電子メール、リンク、コラボレーションの脅威から保護します。 機能には、安全なリンク、安全な添付ファイルなどがあります。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、[Microsoft 365 管理センターの自動セットアップ ガイドOffice 365](https://admin.microsoft.com/Adminportal/Home?Q=ADG#/modernonboarding/office365advancedthreatprotectionadvisor) Microsoft Defenderにアクセスできます。

### はじめに把握しておくべき情報

開始する前に、次のポータルのアクセス、アクセス許可、および保持情報を確認します。

- Microsoft Defender ポータルを開くには、[https://security.microsoft.com] に移動します。 **"検疫"** ページに直接移動するには、https://security.microsoft.com/quarantine を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)（Email & collaborationDefender for Office 365 のアクセス許可が アクティブ の場合。Defender ポータルにのみ影響し、PowerShell には影響しません）:
        - *隔離からメールやメッセージを表示・リリース:***セキュリティ運用 / セキュリティデータ / メールおよびコラボレーション隔離(管理)。**
        - 隔離から Microsoft にメッセージを送信: セキュリティ オペレーション / セキュリティ データ / セキュリティ データの基礎 (読み取り)、セキュリティ オペレーション / 生データ (メール & コラボレーション) / メール & コラボレーションのメタデータ (読み取り)、および セキュリティ オペレーション / 生データ (メール & コラボレーション) / メール & コラボレーションのコンテンツ: 隔離メール (読み取り)。
        - *すべてのユーザー向けの隔離済みメッセージへの読み取り専用アクセス*:**セキュリティ操作 / セキュリティデータ / セキュリティデータ基本(読み取り)**
        - *すべてのユーザー向けに隔離済みメッセージをプレビューおよびダウンロード*: **セキュリティ操作/生データ (メールおよびコラボレーション)/メールおよびコラボレーション コンテンツ: 隔離メール (読み取り)**。
    - [Microsoft Defender ポータルにおけるメールおよびコラボレーションの権限](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):
        - *すべてのユーザーの隔離済みメッセージに対してアクションを取る*: **隔離管理者**、**セキュリティ管理者**、または**組織管理**ロール グループのメンバーシップ。
            - *隔離から Microsoft にメッセージを送信*: **セキュリティ管理者** ロール グループのメンバーである必要があります。
            - ***送信者をブロック**を使用して送信者を自分の [ブロックされた送信者] リストに追加*: 管理者に**送信者をブロック**が表示されるのは、既定値の**All users**ではなく、隔離の結果を**Recipient**&gt;でフィルターした場合のみです。 検疫への管理者アクセスを許可するアクセス許可 (**セキュリティ閲覧者** や **グローバル閲覧者** など) を割り当てると、ユーザーが検疫結果を **Recipient**&gt; でフィルター処理した場合、検疫で **送信者をブロック** にアクセスできるようになります。
        - *すべてのユーザーに対して隔離されたメッセージへの読み取り専用アクセス*: **グローバルリーダー**、 **セキュリティリーダー**、または **セキュリティオペレーター** の役割グループのメンバーシップ。
        - *すべてのユーザーの隔離済みメッセージのプレビューとダウンロード*: **グローバル リーダー**、**セキュリティ リーダー**、または **セキュリティ オペレーター** の役割グループのメンバーであること。
    - [Microsoft Entra 権限](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): これらの役割のメンバーシップにより、ユーザーは必要な権限*および*Microsoft 365 の他の機能に対する権限を得られます。
        - *すべてのユーザーの隔離済みメッセージに対して対処する*: **セキュリティ管理者** または **グローバル管理者**^\*^ ロールのメンバーであること。

            重要

            ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

            - *隔離から Microsoft にメッセージを送信*します:**セキュリティ管理者** ロールのメンバーであること。
            - ***送信者をブロック**を使用して、送信者を自分のブロックされた送信者リストに追加*: 管理者に **送信者をブロック** が表示されるのは、既定値 **すべてのユーザー** ではなく、隔離結果を **受信者**&gt; でフィルターした場合のみです。 検疫への管理者アクセスを許可するアクセス許可 (**セキュリティ閲覧者** や **グローバル閲覧者** など) を割り当てると、ユーザーが検疫結果を **Recipient**&gt; でフィルター処理した場合、検疫で **送信者をブロック** にアクセスできるようになります。
        - *すべてのユーザーに対して隔離されたメッセージへの読み取り専用アクセス*: **グローバルリーダー**、 **セキュリティリーダー**、または **セキュリティオペレーター** の役割のメンバーシップ。
        - *すべてのユーザーの隔離済みメッセージをプレビューおよびダウンロード*: **グローバル リーダー**、**セキュリティ リーダー**、または **セキュリティ オペレーター** ロールのメンバーシップが必要です。

    注:

    現時点では、Azure Privileged Identity Managementを介して割り当てられたロールは検疫ではサポートされていません。 PIM の詳細については、[Privileged Identity Management (PIM) と、Office 365のMicrosoft Defenderで使用する理由](https://learn.microsoft.com/ja-jp/defender-office-365/pim-in-mdo-configure)に関するページを参照してください。

    [Exchange Onlineアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo)を使用して検疫されたメッセージを管理する機能は、MC447339ごとに 2023 年 2 月に終了しました。

    他の組織のゲスト管理者は、検疫されたメッセージを管理できません。 管理者は、受信者と同じorganizationに存在する必要があります。
- 検疫されたメッセージとファイルは、検疫された理由に基づいて既定の期間保持されます。 保持期間の有効期限が切れると、メッセージは自動的に削除され、回復できません。 詳細については、「 [検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)」を参照してください。
- ユーザーの許可とブロックとorganizationの許可とブロックの優先順位については、「[ユーザーとorganizationの設定が競合する場合](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined#when-user-and-organization-settings-conflict)」を参照してください。
- 検疫されたメッセージに対して管理者またはユーザーが実行したすべてのアクションが監査されます。 監査された検疫イベントの詳細については、「[Office 365 Management API の検疫スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#quarantine-schema)」を参照してください。

### Microsoft Defender ポータルを使用して検疫済みメール メッセージを管理する

#### 検疫済みメールを表示する

https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。

既定では、リストの一番下まで下にスクロールするまで、最初の 100 個のエントリのみが表示され、より多くの結果が読み込まれます。

ヒント

検疫されたメッセージに関してよく寄せられる質問に対する回答については、ページの上部にある [ **一般的な問題への解決** ] を選択します。 または、次の記事を参照してください。

- [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)
- [隔離ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)
- [隔離通知を使用して隔離されたメッセージをリリースおよび報告する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)

**[Email**] タブで、[リストの間隔をコンパクトまたは標準に変更する]  をクリックし、[**Compact リスト**] を選択することで、リストの垂直方向の間隔を小さくできます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定値はアスタリスク (^\*^) でマークされます。

- **受領時間**^\*^
- **件名**^\*^
- **送信者**^\*^
- **隔離理由**^\*^（**フィルター**の説明にある可能な値を参照。）
- **リリース状況**^\*^（**フィルター**の説明に記載されている可能な値を参照してください。）
- **ポリシータイプ**^\*^（可能な値については**フィルター**の説明を参照してください。）
- **有効期限**^\*^
- **受信者:**受信者のメールアドレスは、たとえプロキシ [アドレス](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/add-or-remove-email-addresses)に送信されていても、必ずプライマリメールアドレスに変換されます。
- **送信者アドレスオーバーライドの理由**^\*^:次のいずれかの値:

    - **なし**
    - **メッセージ送信者が受信者設定によってブロックされています**
    - **メッセージ送信者が管理者設定によってブロックされています**

    ヒント

    送信者がブロックされ **、[ブロックされた送信者を表示しない** ] が選択されている場合 (既定値)、それらの送信者からのメッセージは **[検疫** ] ページに表示され、[ **送信者アドレスの上書き理由** ] 値が **[なし**] の場合に検疫通知に含まれます。 この動作は、送信者アドレスのオーバーライド以外の理由でメッセージがブロックされたために発生します。 詳細については、「 [迷惑メール設定の制限](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#limits-for-junk-email-settings)」を参照してください。
- **リリース実行者**^\*^
- **メッセージ ID**
- **ポリシー名**
- **メッセージサイズ**
- **メールの方向**
- **受信者タグ**

エントリを絞り込むには、**[フィルター]** を選択します。 開いた [フィルター] ポップアップでは、次の **フィルター** を使用できます。

- **メッセージID**:メッセージのグローバルな一意識別子。

    たとえば、 [メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal) を使用してメッセージを検索し、メッセージが配信されるのではなく検疫されたと判断したとします。 山括弧（&lt;&gt;）を含む可能性がある、完全なメッセージ ID の値を必ず含めてください。 例: `<79239079-d95a-483a-aacf-e954f592a0f6@XYZPR00BM0200.contoso.com>`。
- **差出人住所**
- **受取人住所**
- **件名**
- **受信時間**:以下のいずれかの値を選択してください:

    - **過去24時間**
    - **過去7日間** (デフォルト)
    - **直近14日間**
    - **過去30日間**
    - **カスタム**: **開始時刻** と **終了時刻** (日付) を入力します。
- **有効期限**: 隔離の有効期限に基づいてメッセージをフィルタリングします。 以下の値のうちの一つを選択します:

    - **今日**
    - **次の2日間**
    - **次の7日間**
    - **カスタム**: **開始時刻** と **終了時刻** (日付)を入力します。
- **受信者タグ**:現在選択可能な [ユーザータグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about) は優先度アカウントのみです。
- **隔離理由**: 以下のいずれかの値を選択してください:

    - **トランスポートルール** (メールフロールール)
    - **バルク**
    - **スパム**
    - **データ損失防止**
    - **マルウェア**:Microsoft 365 のメールに対するアンチマルウェアポリシー、または Defender for Office 365 のセーフアタッチメントポリシー。 **[ポリシーの種類]** の値は、使用された機能を示します。
    - **管理者アクション - ファイル タイプのブロック**: アンチマルウェア ポリシーの共通添付ファイル フィルターによってマルウェアとしてブロックされたメッセージです。 詳細については、「 [マルウェア対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#anti-malware-policies)」を参照してください。
    - **フィッシング**: スパム フィルターの判定は **フィッシング** であるか、アンチフィッシング保護がメッセージを隔離しました ([スプーフィング 設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) または [偽装保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365))。
    - **高確度のフィッシング**
    - **パスワード保護済みアイテム**:暗号化(パスワード保護済み)添付ファイルが含まれておりスキャンできないため、セーフ添付ファイルがメッセージを隔離しました。 詳細については、 [安全な添付ポリシーの暗号化(パスワード保護)添付](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#encrypted-password-protected-attachments-in-safe-attachments-policies)ファイルをご覧ください。
- **受信者**: 次のいずれかの値を選択してください:

    - **すべてのユーザー** (選択されているように見えなくてもデフォルト値)
    - **私だけ**:現在サインインしている受信者に送信されたメッセージのみを表示します。 この値は、管理者が [送信者の許可] アクションと [送信者 の ブロック] アクションを表示するために必要です。
- **ブロック送信者**:次のいずれかの値:

    - **ブロックされた送信者を表示しない** (デフォルト)
    - **すべての送信者を表示**

    ヒント

    送信者がブロックされ **、[ブロックされた送信者を表示しない** ] が選択されている場合、それらの送信者からのメッセージは **[検疫** ] ページに表示され、[ **送信者アドレスの上書き理由** ] の値が **[なし**] の場合に検疫通知に含まれます。 この動作は、送信者アドレスのオーバーライド以外の理由でメッセージがブロックされたために発生します。
- **リリースステータス**:次の値のいずれかを選択してください

    - **レビューが必要**
    - **拒否されました**
    - **リリース要求済み**
    - **リリース済み**
- **ポリシータイプ**: メッセージを隔離した脅威ポリシーの種類でメッセージを絞り込みます。 次の値の 1 つ以上を選択します。

    - **アンチマルウェアポリシー**
    - **セーフアタッチメントポリシー**
    - **アンチフィッシングポリシー**
    - **迷惑メール対策ポリシー**
    - **トランスポートルール** (メールフロールール)
    - **データ損失防止ルール**

    **ポリシーの種類**と**検疫の理由**の値は相互に関連しています。 たとえば、 **Bulk** は常に **スパム対策ポリシー**に関連付けられます。 **マルウェア対策ポリシー**には関連付けされません。

**[フィルター]** ポップアップが完了したら、[適用] を選択**します**。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

ヒント

フィルターはキャッシュされます。 最後のセッションのフィルターは、次に **[検疫]** ページを開くと既定で選択されます。 この動作は、トリアージ操作に役立ちます。

[ **検索** ] ボックスと対応する値を使用して、特定のメッセージを検索します。 ワイルドカードはサポートされていません。 次の値に基づいて検索できます。

- 送信者のメール アドレス
- 件名。 メッセージの件名全体を使用します。 検索では大文字と小文字は区別されません。

検索条件を入力したら、Enter キーを押して結果をフィルター処理します。

注:

**[検索**] ボックスでは、すべての検疫済みアイテムではなく、現在のビューの検疫済みアイテム (100 項目に制限されています) が検索されます。 検疫されたすべてのアイテムを検索するには、 **Filter** と結果の **[フィルター]** ポップアップを使用します。

特定の検疫済みメッセージを見つけたら、メッセージを選択して詳細を表示し、それに対してアクションを実行します (メッセージの表示、リリース、ダウンロード、削除など)。

ヒント

モバイル デバイスでは、前述のコントロールは **More** で使用できます。

[Image: 隔離済みメッセージを選択し、モバイルデバイスで「その他」を選択したスクリーンショット。]

#### 検疫済みメールの詳細を表示する

検疫済みの電子メール メッセージの詳細ポップアップを開くには、次の手順を使用します。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。
2. [**Email**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックして、検疫されたメッセージを選択します。

表示される詳細ポップアップでは、次の情報を使用できます。

ヒント

ポップアップの上部で使用できるアクションについては、「 検疫されたメールに対するアクションの実行」で説明されています。

詳細ポップアップを残さずに他の検疫済みメッセージの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

- **隔離の詳細**セクション:
    - **受信済み**:メッセージが受信された日付/時刻。
    - **有効期限**:メッセージが自動的に、そして永久に隔離から削除される日付/時刻。
    - **件名**
    - **隔離理由**: メッセージが **スパム**、**バルク**、**フィッシュ** と識別された、メール フロー ルール (**トランスポート ルール**) に一致した、または **マルウェア** を含むと識別されたかどうかを示します。
    - **ポリシーの種類**
    - **ポリシー名**
    - **受信者**
        - 受信者のメール アドレスは、メッセージが[プロキシ アドレス](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/add-or-remove-email-addresses)に送信された場合でも、常にプライマリ メール アドレスに解決されます。
        - 元のメッセージが複数の受信者に送信された場合は、[オプション&gt;**Preview メッセージ**] または [**その他のオプション**&gt;**メッセージ ヘッダーを表示**する] を選択して、受信者の完全な一覧を表示します。
    - **まだリリースされていない**、**リリース先**、および/または**リリース元**: メッセージの状態によっては、以下のいずれかの値が利用可能になる場合があります:
        - **まだリリースされていない先**: リリースされたメッセージを受け取っていない受信者のメールアドレス。
        - **リリース先**:メッセージがリリースされた受信者のメールアドレス。
        - **リリース実行者**:
            - Admin がリリースされました: `<email address of admin who released the message> released for <recipient>`。 たとえば、「 `admin@contoso.com released to laura@contoso.com` 」のように入力します。
            - ユーザー リリース済み: ユーザーの SMTP アドレス。
            - システムがリリースされました: 「システムがリリースされました。」
            - その他: 既定の動作は管理者によってリリースされています。
    - **送信者アドレスオーバーライドの理由**

詳細ポップアップの残りの部分には、Email**概要パネル**の一部である **[配信の詳細**]、[**Emailの詳細**]、[**認証**]、[**URL]**、[*添付ファイル]* セクションが含まれています。 詳細については、「[Email概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

[Image: 隔離ページ内の「メール」タブから隔離済みメールメッセージを選択した後に表示される詳細表示のスクリーンショット。]

メッセージに対してアクションを実行するには、「 検疫済みメールに対するアクションを実行する」を参照してください。

ヒント

詳細ポップアップを残さずに他の検疫済みメッセージの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

#### 検疫済みメールを処理する

検疫済みの電子メール メッセージを選択し、使用可能なアクションにアクセスするには、次の手順を使用します。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。
2. [**Email**] タブで、次のいずれかの方法を使用して検疫された電子メール メッセージを選択します。

    - 最初の列の横にある [チェック] ボックスを選択して、一覧からメッセージを選択します。 使用可能なアクションが淡色表示されなくなりました。

        [Image: 隔離ページの「メール」タブで隔離されたメッセージのチェックボックスをオンにした後に利用可能な操作のスクリーンショット。]
    - [チェック] ボックス以外の行の任意の場所をクリックして、一覧からメッセージを選択します。 使用可能なアクションは、開いた詳細ポップアップにあります。

        [Image: 隔離ページの「メール」タブで隔離済みメッセージを選択して表示される詳細のフライアウトで利用可能な操作のスクリーンショット。]

    いずれかのメソッドを使用してメッセージを選択すると、 **[その他** ] **オプションまたは [その他のオプション]** で多くのアクションを使用できます。

検疫されたメッセージを選択した後、使用可能なアクションについては、次のサブセクションで説明します。

ヒント

モバイル デバイスでは、アクション エクスペリエンスが若干異なります。

- [チェック] ボックスを選択してメッセージを選択すると、すべてのアクションが [][詳細] の下**に表示**されます。

    [Image: モバイルデバイスで隔離されたメッセージを選択し、「その他」を選択したスクリーンショット。]
- [チェック] ボックス以外の行の任意の場所をクリックしてメッセージを選択すると、詳細ポップアップの一部のアクション アイコンで説明テキストを使用できません。 ただし、アクションとその順序は PC の場合と同じです。

    [Image: 隔離されたメッセージの詳細と利用可能なアクションが強調表示されたスクリーンショット。]

##### 検疫済みメールをリリースする

**リリース** アクションは、既にリリースされている電子メール メッセージでは使用できません (**[リリース] ステータス**値は **[リリース済み**] です)。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

- 同じ受信者にメッセージを複数回リリースすることはできません。
- リリースされたメッセージを受信しなかった受信者にのみメッセージをリリースすることを選択することはできません。
- **セキュリティ管理者**ロール グループのメンバーは、[Microsoft にメッセージを送信する] オプションを表示して使用**して、検出を改善**し、[**類似の属性を持つ電子メールを許可する] オプションを**使用できます。
- ユーザーは、ユーザーが報告した設定の [検疫からのレポート] 設定の値に応じて、 **検疫から** Microsoft に誤検知を [報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)できます。
- 暗号化(パスワード保護)された添付ファイルが含まれてスキャンできないため、安全な添付ファイルで隔離されたメッセージは、添付パスワードを提示せずに完全な権限でメッセージを公開します。 これらのメッセージを自分で公開する際にパスワードを求められるのはエンドユーザーだけです。 詳細については、 [安全な添付ポリシーの暗号化(パスワード保護)添付](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#encrypted-password-protected-attachments-in-safe-attachments-policies)ファイルをご覧ください。

ヒント

- Microsoft 以外のウイルス対策ソリューション、セキュリティ サービス、 [および送信コネクタ](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/use-connectors-to-configure-mail-flow) は、検疫から解放されたメッセージに対して次の問題を引き起こす可能性があります。

    - メッセージは、解放された後に検疫されます。
    - 受信者の受信トレイに到達する前に、リリースされたメッセージからコンテンツが削除されます。
    - リリースされたメッセージが受信者の受信トレイに届くことはありません。
    - [検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)のアクションがランダムに選択される場合があります。

    これらの問題に関するサポート チケットを開く前に、Microsoft 以外のフィルター処理を使用していないことを確認します。
- 受信トレイ ルール (Outlook のユーザーまたは管理者が、Exchange Online PowerShell の **\*-InboxRule** コマンドレットを使用して作成) は、受信トレイからメッセージを移動または削除できます。
- 管理者は [、メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal) を使用して、リリースされたメッセージが受信者の受信トレイに配信されたかどうかを判断できます。
- 他の Defender for Office 365 機能 (たとえば、エクスプローラー (脅威エクスプローラー) やメール エンティティ ページ) の &gt; で、検疫済みメッセージに対して **移動または削除****受信トレイ** を選択すると、メッセージを検疫から解放することもできます。 詳細については、「[脅威ハンティング: 対処ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

メッセージを選択した後、次のいずれかの方法を使用してメッセージを解放します。

- **[メール] タブで**、[**リリース**] を選択します。
- **選択したメッセージの詳細画面で** **[メールの解放]** を選択します。

開いた [ **受信者の受信トレイに電子メールをリリース** する] ポップアップで、次のオプションを構成します。

- **このメッセージのコピーを他の受信者に送信**する: このオプションを選択した場合、表示される **受信者** ボックスをクリックして1人以上の受信者を選択します。 [  ] を選択してエントリを削除します。
- **検出を改善するためにメッセージを Microsoft に送信する(誤検知):**このオプションを選択すると、誤って隔離されたメッセージが Microsoft に誤検知として報告されます。 分析の結果によっては、サービス全体のスパム フィルター 規則が調整され、メッセージの通過が許可される場合があります。

    このオプションを選択すると、次のオプションも表示されます。

    - この**メッセージを許可する**: このオプションを選択すると、送信者およびメッセージ内の関連URLや添付ファイルに対する許可エントリが[テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)に追加されます。 次のオプションも表示されます。
        - 「**次の期間後にエントリを削除**」: デフォルト値は**「最終使用日から45日後」**ですが、「**1日**」「**7日**」「**30日**」、または「30日以内の**特定の日付**」を選択することもできます。
        - **エントリ ノート (省略可能)**: 追加情報を含む省略可能な注記を入力します。

**[受信者の受信トレイへの電子メールのリリース**] ポップアップが完了したら、[**リリース メッセージ**] を選択します。

**[Email**] タブに戻ると、メッセージの **[リリース] 状態**の値が **[リリース] になります**。

注:

検疫からメッセージを解放すると、メッセージを復元するのではなく、受信者のメールボックスに再配信します。 その結果、メッセージが Outlook に表示され、元の配信時間ではなく配信タイムスタンプとして再配信時刻が表示されます。 元の送信日はメッセージ ヘッダーに保持されます。

##### 検疫済みメールのユーザーからのリリース要求を承認または拒否する

メッセージが検疫されたときに、使用された検疫ポリシーが **受信者が検疫からのメッセージの解放を要求できるようにする**（`PermissionToRequestRelease` アクセス許可）であり、**受信者が検疫からのメッセージを解放できるようにする**（`PermissionToRelease` アクセス許可）ではない場合、ユーザーは電子メール メッセージの解放を要求できます。 詳細については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

受信者が電子メール メッセージのリリースを要求すると、[ **リリースの状態** ] の値 **が [要求されたリリース]** に変わり、管理者は要求を承認または拒否できます。

ヒント

メッセージを解放するための 1 つのアラートは、そのメッセージに対する複数のリリース要求に対して作成される場合があります。 アラート メッセージの **Details** セクションにある **quarantine** リンクを使用して、過去 7 日間に組織内のユーザーから送信された解放要求に対応できます。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

メッセージを選択したら、次のいずれかの方法を使用して、リリース要求を承認または拒否します。

- **[メール] タブ**: [リリース] または [拒否] を選択します。
- **選択したメッセージの詳細フライアウトで**: **メールをリリース** または &gt;**リリースを拒否** を選択します。

[ **リリース** ] または [ **リリースメール**] を選択すると、[ **受信者の受信トレイへのメールをリリース** する] ポップアップが開きます。 オプションは、「 検疫済みメールのリリース」で説明されているのと同じです。

メッセージを解放すると、[**Email**] タブで、メッセージの **[リリース** **] 状態**の値が [リリース済み] に変わります。

**[リリースの拒否]** または **[リリースの拒否**] を選択すると、[**リリースの拒否**] ポップアップが開き、メッセージに関する情報を確認できます。 **[リリースの拒否**] を選択すると、[**リリース拒否**] ポップアップが開き、リンクを選択してメッセージのリリースの詳細を確認できます。 [**リリースが拒否されました**] ポップアップが完了したら、[**完了] を**選択します。

**[Email**] タブに戻ると、メッセージの**リリース状態**の値が **[拒否]** に変わります。

ヒント

すべての受信者に対してのみリリースを拒否できます。 特定の受信者のリリースを拒否することはできません。

##### 検疫からメールを削除する

検疫からメール メッセージを削除すると、メッセージは削除され、元の受信者には送信されません。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

メッセージを選択した後、次のいずれかの方法を使用して削除します。

- **[メール] タブで**: 隔離から削除 を選択します。
- **選択したメッセージの詳細フライアウトで**、「**その他のオプション**&gt;**隔離から削除**」を選択します。

Warning

検疫からメッセージを削除することは永続的であり、メッセージは回復できません。

開いた **検疫からのメッセージの削除 (n)** ポップアップで、[検疫 **からメッセージを完全に削除** する] を選択し、[削除] を選択 **します**。

**[Email**] タブに戻ると、削除されたメッセージは一覧に表示されなくなります。

##### 検疫からのメールのプレビュー

メッセージを選択した後、次のいずれかの方法を使用してプレビューします。

- **[メール]タブで**: **[メッセージのプレビュー]**を選択します。
- **選択したメッセージの詳細ポップアップで**、**その他のオプション**&gt;**プレビュー メッセージ** を選択します。

表示されるポップアップで、次のいずれかのタブを選択します。

- **ソース**:すべてのリンクが無効化されたメッセージ本文のHTML版を表示します。
- **プレーンテキスト**:メッセージ本文をプレーンテキストで表示します。

##### 電子メール メッセージ ヘッダーを表示する

メッセージを選択したら、次のいずれかの方法を使用してメッセージ ヘッダーを表示します。

- **[メール] タブ**: [その他]&gt;[**メッセージ ヘッダーの表示**] を選択します。
- **選択したメッセージの詳細フライアウトで**、「 **その他のオプション**&gt;**メッセージヘッダーの表示**」を選択します。

開いた **[メッセージ ヘッダー** ] ポップアップに、メッセージ ヘッダー (すべてのヘッダー フィールド) が表示されます。

**Copy メッセージ ヘッダー**を使用して、メッセージ ヘッダーをクリップボードにコピーします。

**[Microsoft Message Header Analyzer**] リンクを選択して、ヘッダー フィールドと値を詳細に分析します。 [ **分析するメッセージ ヘッダーを挿入する] セクションにメッセージ ヘッダーを** 貼り付けます (Ctrl キーを押しながら V キーを押すか、右クリックして **[貼り付け**] を選択します)。次に、[ **ヘッダーの分析**] を選択します。

##### 検疫から確認するために Microsoft に電子メールを送信する

メッセージを選択した後、次のいずれかの方法を使用して、分析のためにメッセージを Microsoft に送信します。

- **[メール] タブ**: [その他]&gt;**[レビュー用に送信]** を選択します。
- **選択したメッセージの詳細ポップアップで**、「 **その他のオプション**&gt;**レビュー用に送信**」を選択します。

開いた **[分析のために Microsoft に送信する]** ポップアップで、次のオプションを構成します。

- **ネットワーク メッセージ ID を追加するか、メール ファイルをアップロードする**: 次のいずれかのオプションを選択してください:

    - **メールネットワークメッセージIDを追加する**:この値はデフォルトで選択されており、該当する値がボックスに表示されます。
    - **メールファイル(.msgまたはEML)をアップロード**する:このオプションを選択した後、表示される **ファイルの参照** ボタンを選択して、送信する.msgまたは.emlメッセージファイルを探して選択します。
- **問題が発生した受信者を選択**してください: メッセージの元の受信者のうち1人以上（推奨）を選び、それらの受信者に適用されたポリシーを分析します。
- **Microsoft への送信理由を選択してください**: 次のいずれかのオプションを選択してください。

    - **クリーンであることを確認済みです** (既定): メッセージがクリーンであると確信している場合は、このオプションを選択してから「**次へ**」を選択してください。 その後、次の設定を使用できます。

        - **このメールを許可する**: このオプションを選択すると、送信者およびメッセージ内の関連 URL や添付ファイルについて、[テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about) に許可エントリが追加されます。 次のオプションも表示されます。
        - 「**後でエントリを削除する**」:デフォルト値は**「最終使用日から45日後**」ですが、「**1日**」「**7日**」「**30日**」、または「30日未満の**特定の日付**」を選択することもできます。
        - **許可エントリのメモ**: 追加情報を含むオプションのメモを入力します。
    - **問題なく見える**: 不明な場合や Microsoft の判定を求める場合は、このオプションを選択してください。

**[分析のために Microsoft に送信]** ポップアップが完了したら、[送信] を選択**します**。

ヒント

ユーザーは、ユーザーが報告した設定の [検疫からのレポート] 設定の値に応じて、 **検疫から** Microsoft に誤検知を [報告](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)できます。

##### 検疫からのメール送信者を許可する

ヒント

[**送信者の許可]** アクションは、既定の値 [**すべてのユーザー**] ではなく [&gt;**Only me**] によって検疫結果をフィルター処理する場合にのみ、管理者が使用できます。

送信者が既に受信者の [セーフリスト コレクション](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)に含まれている場合、 **送信者を許可** することはできません。

**[送信者の許可]** アクションは、選択したメール メッセージの送信者を**、サインインしているメールボックスの** [差出人セーフ リスト] に追加します。 通常、このアクションは、[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)によってエンド ユーザーが利用できる場合に、エンド ユーザー向けです。 送信者を許可するユーザーの詳細については、「 [電子メール メッセージの受信者を差出人セーフ リストに追加する](https://support.microsoft.com/office/be1baea0-beab-4a30-b968-9004332336ce)」を参照してください。

メッセージを選択した後、次のいずれかの方法を使用して、メッセージ送信者を **自分** のメールボックスの [差出人セーフ リスト] に追加します。

- **メール タブで**: **[その他]**&gt;**[送信者を許可]**を選択します。
- **選択したメッセージの詳細表示で**、「**その他のオプション**&gt;**送信者を許可**」を選択します。

表示されるポップアップは、送信者が [差出人セーフ リスト] に正常に追加されたタイミングを示します。 **[完了]** を選択します。

##### メール送信者の検疫をブロックする

ヒント

**[送信者のブロック]** アクションは、管理者が既定の値 [**すべてのユーザー**] ではなく [&gt;**Only me**] で検疫結果をフィルター処理する場合にのみ使用できます。

送信者が既に受信者の [セーフリスト コレクション](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)に含まれている場合、 **送信者のブロック** は使用できません。 代わりに「**ユーザーブロックリストから送信者を削除する**」が利用可能です。

**[送信者のブロック]** アクションは、選択したメール メッセージの送信者を**、サインインしているメールボックスの** [ブロックされた送信者] リストに追加します。 通常、このアクションは、[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)によってエンド ユーザーが利用できる場合に、エンド ユーザー向けです。 送信者をブロックするユーザーの詳細については、「[メールの送信者をブロックする](https://support.microsoft.com/office/b29fd867-cac9-40d8-aed1-659e06a706e4)」を参照してください。

メッセージを選択した後、次のいずれかの方法を使用して、メッセージ送信者を **自分** のメールボックスの [ブロックされた送信者] リストに追加します。

- **［メール］タブで**: &gt;送信者をブロックを選択します。
- **選択したメッセージの詳細フライアウトで**: **その他のオプション**&gt;**送信者をブロック** を選択します。

開いた [ **送信者のブロック** ] ポップアップで、送信者に関する情報を確認し、[ **ブロック**] を選択します。

ヒント

organizationは、引き続きブロックされた送信者からメールを受信できます。 [「ユーザーの許可とブロック](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined#user-allows-and-blocks)」で説明されているポリシーの優先順位によって、送信者からのメッセージが迷惑メール Email フォルダーに配信されるか、検疫に配信されるかが決まります。 受信時にブロックされた送信者からメッセージを削除するには、 [メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) (トランスポート ルールとも呼ばれます) を使用して **メッセージをブロック**します。

##### 検疫から、ユーザーの [ブロックされた送信者] リストに登録されている送信者を削除する

[ **ユーザーからの送信者の削除] ブロック リスト** は、検疫されたメッセージの送信者が受信者の [\[送信者のブロック\] リスト](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)に既に存在する場合にのみ使用できます。

管理者は、自分のメールボックスの [送信者のブロック] リストから送信者を削除できます (検疫が**受信者**によってフィルター処理されている場合&gt;**自分**以外のユーザー) または他のユーザーのメールボックスから (検疫が**受信者**によってフィルター処理されている場合&gt;**すべてのユーザー**)。

メッセージを選択した後、次のいずれかの方法を使用して、ユーザーの [送信者のブロック] リストから送信者を削除します。

- **[メール] タブで**: その他&gt;**ユーザーのブロック リストから送信者を削除** を選択します。
- **選択したメッセージの詳細ポップアップで**: **その他のオプション**&gt;**ユーザーのブロック リストから送信者を削除** を選択します。

開くポップアップは、送信者が受信者の [ブロックされた送信者] リストから正常に削除されたタイミングを示します。 **[完了]** を選択します。

##### 検疫からメールを共有する

検疫されたメール メッセージのコピー (有害な可能性のあるコンテンツを含む) を、指定された受信者に送信できます。

メッセージを選択したら、次のいずれかの方法を使用して、そのコピーを他のユーザーに送信します。

- **[メール] タブ**: &gt;**[メールを共有]** を選択します。
- **選択したメッセージの詳細ウィンドウで**、「**その他のオプション**&gt;**メールの共有**」を選択します。

開 **いた [他のユーザーとメールを共有** する] ポップアップで、メッセージのコピーを受信する 1 人以上の受信者を選択します。 完了したら、[共有] を選択 **します**。

##### 検疫からメールをダウンロードする

電子メール メッセージを選択した後、次のいずれかの方法を使用してダウンロードします。

- **メール タブで**: **[その他]**&gt;**[メッセージをダウンロードする]**を選択します。
- **選択したメッセージの詳細表示画面で**: **その他のオプション**&gt;**メッセージをダウンロード**を選択します。

開いた [ **ファイルのダウンロード** ] ポップアップで、次の情報を入力します。

- **ファイルをダウンロードする理由**:説明文を入力してください。
- **パスワード作成** と **パスワード確認**:ダウンロードしたメッセージファイルを開くために必要なパスワードを入力してください。

[ **ファイルのダウンロード** ] ポップアップが完了したら、[ **ダウンロード**] を選択します。

ダウンロードの準備ができたら、[ **名前を付けて保存]** ダイアログが開き、ダウンロードしたファイル名と場所を表示または変更できます。 既定では、.eml メッセージ ファイルは、検疫された Messages.zip という名前の圧縮ファイルに **ダウンロード** フォルダーに保存されます。 .zip ファイルが既に存在する場合は、ファイル名に番号が追加されます (たとえば、検疫済みメッセージ(1).zip)。

ダウンロードしたファイルの詳細を受け入れるか変更し、[保存] を選択 **します**。

**ファイルのダウンロード**のフライアウトに戻り、**完了** を選択します。

##### Defender for Office 365での検疫済みメール メッセージのアクション

Office 365のMicrosoft Defenderを持つ組織 (アドオン ライセンス、またはMicrosoft 365 E5やMicrosoft 365 Business Premiumなどのサブスクリプションに含まれる) では、選択したメッセージの詳細ポップアップでも次のアクションを使用できます。

- **メール エンティティを開く**: 詳細については、「[メール エンティティ ページの内容](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#whats-on-the-email-entity-page)」を参照してください。
- **アクションを実行**:このアクションは、メールエンティティページで利用可能なのと同じアクションウィザードを起動します。 詳細については、「[Email エンティティ ページのアクション](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#actions-on-the-email-entity-page)」を参照してください。

##### 複数の検疫済みメール メッセージを処理する

最初の列の横にある **[チェック**] ボックスを選択して、[Email] タブで最大 100 個の検疫済みメッセージを選択すると、[**Email**] タブで次の一括アクションを使用できます (選択したメッセージの **[リリース状態**] の値に応じて)。

- 隔離されたメール メッセージのリリース:

    - **リリース状態**の値が**リリース済み**のメッセージでは使用できません。
    - **ユーザーのリリース リクエストを承認する**：メッセージの**リリース ステータス**の値が「リリースが要求されました」の場合。

    一括操作に対して選択できる唯一のオプションは、 **このメッセージのコピーを他の受信者に送信** することと、 **検出を改善するために Microsoft にメッセージを送信する (誤検知) です**。
- 隔離されたメールのユーザーからのリリースリクエストを承認または拒否する
- 隔離からメールを削除する
- Microsoft にレビューのためにメール メッセージを送信する

    一括アクションに対して選択できる唯一のオプションは **、類似の属性を持つメールを許可** するオプションと、関連する **[後の許可エントリの削除]** オプションと **[エントリノートを許可する** ] オプションです。
- 隔離からメールメッセージをダウンロードする

[Image: 隔離ページのメールタブで、複数の隔離済みメッセージのチェックボックスを選択した後に利用可能な操作のスクリーンショット。]

#### 検疫済みメッセージを削除したユーザーを検索する

既定では、多くの脅威ポリシーの判定結果で、ユーザーは検疫済みメッセージ（自分が受信者であるメッセージ）を削除できます。 詳細については、「 [検疫されたメッセージとファイルをユーザーとして管理](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)する」の表を参照してください。

管理者は、次の手順を使用して、監査ログを検索して、検疫から削除されたメッセージのイベントを検索できます。

1. Defender ポータル (https://security.microsoft.com) で、**監査** に移動します。 または、**[監査]** ページに直接移動するには、https://security.microsoft.com/auditlogsearch を使用します。

    ヒント

    Microsoft Purview ポータルの **[監査** ] ページにアクセスすることもできます。 https://purview.microsoft.com/auditlogsearch
2. [ **監査** ] ページで、[ **新しい検索** ] タブが選択されていることを確認し、次の設定を構成します。

    - **日付と時刻の範囲 (UTC)**
    - **アクティビティ - 表示名**: ボックスをクリックし、表示される **検索** ボックスに「quarantine」を入力し、結果から **削除された検疫メッセージ** を選択します。
    - **ユーザー**: メッセージを隔離から削除した人物が分かれば、ユーザーごとにさらに絞り込みが可能です。
3. 検索条件の入力が完了したら、[ **検索** ] を選択して検索を生成します。

監査ログ検索の詳しい手順については、「[監査の新規検索](https://learn.microsoft.com/ja-jp/purview/audit-new-search)」を参照してください。

### Microsoft Defender ポータルを使用して、Defender for Office 365 で検疫されたファイルを管理する

注:

このセクションの検疫済みファイルの手順は、Microsoft Defender for Office 365 プラン 1サブスクライバーまたはプラン 2 サブスクライバーのみが使用できます。

SharePoint または OneDrive で検疫されたFilesは、30 日後に検疫から削除されますが、ブロックされたファイルは SharePoint または OneDrive のブロック状態のままです。

Defender for Office 365を使用する組織では、管理者は SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルによって検疫されたファイルを管理できます。 これらのファイルの保護を有効にするには、「 [SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを有効にする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)」を参照してください。

#### 検疫済みファイルを表示する

Microsoft Defender ポータル (https://security.microsoft.com) で、**Email & collaboration**&gt;、**Review**&gt;、**Quarantine**&gt;、**Files** タブの順に移動します。または、**Quarantine** ページの **Files** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Files を使用します。

**[Files**] タブで、[リストの間隔をコンパクトまたは標準に変更する] をクリックし、[**Compact リスト**] を選択することで、リストの垂直方向の間隔を小さくできます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定値はアスタリスク (^\*^) でマークされます。

- **ユーザー**^\*^
- **場所**^\*^:値は**SharePoint**または**OneDrive**です。
- **添付ファイル名**^\*^
- **ファイル URL**^\*^
- **ファイル サイズ**
- **リリース状況**^\*^
- **有効期限**^\*^
- **検出元**
- **更新時刻順**

エントリを絞り込むには、**[フィルター]** を選択します。 開いた [フィルター] ポップアップでは、次の **フィルター** を使用できます。

- **受信時刻**:
    - **過去24時間**
    - **過去7日間**
    - **直近14日間**
    - **過去30日間** (デフォルト)
    - **カスタム**: **開始時刻** と **終了時刻** (日付)を入力します。
- **有効期限**:
    - **カスタム** (デフォルト): **開始時刻** と **終了時刻** (日付)を入力します。
    - **今日**
    - **次の2日間**
    - **次の7日間**
- **隔離の理由**:利用可能な値は **マルウェア**のみです。
- **ポリシータイプ**: 使用可能な値は **Unknown** のみです。

**[フィルター]** ポップアップが完了したら、[適用] を選択**します**。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、ファイル名で特定のファイルを検索します。 ワイルドカードはサポートされていません。

検索条件を入力したら、Enter キーを押して結果をフィルター処理します。

特定の検疫済みファイルを見つけたら、そのファイルを選択して詳細を表示し、そのファイルに対してアクションを実行します (ファイルの表示、リリース、ダウンロード、削除など)。

#### 検疫されたファイルの詳細を表示する

検疫済みファイルの詳細ポップアップを開くには、次の手順を使用します。

1. Microsoft Defender ポータル (https://security.microsoft.com) で、**Email & collaboration**&gt;、**Review**&gt;、**Quarantine**&gt;、**Files** タブの順に移動します。または、**Quarantine** ページの **Files** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Files を使用します。
2. [**Files**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックして、検疫されたファイルを選択します。

表示される詳細ポップアップでは、次の情報を使用できます。

[Image: 隔離ページの[ファイル]タブから隔離済みファイルを選択して表示される詳細表示のスクリーンショット。]

- **ファイル詳細**セクション:
    - **ファイル名**
    - **ファイルURL**:ファイルの場所を定義するURL(例:SharePoint 内)。
    - **悪意のあるコンテンツが検出された日時** ファイルが隔離された日時。
    - **有効期限**:ファイルが自動的に隔離から削除される日付。
    - **検出元**
    - **リリース済み?**
    - **マルウェア名**
    - **ドキュメントID**:ドキュメントの一意識別子です。
    - **ファイル サイズ**
    - **組織** 組織の固有ID。
    - **最終更新日時**
    - **最終編集者**:ファイルを最後に変更したユーザー。
    - **Secure Hash Algorithm 256ビット(SHA-256)値**:このハッシュ値を使って、他のレピテンスストアや環境内の他の場所にあるファイルを識別できます。

ファイルに対してアクションを実行するには、「 検疫済みファイルに対するアクションを実行する」を参照してください。

ヒント

詳細ポップアップを残さずに他の検疫済みファイルの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

#### 検疫されたファイルに対してアクションを実行する

検疫済みファイルを選択し、使用可能なアクションを表示するには、次の手順に従います。

1. Microsoft Defender ポータル (https://security.microsoft.com) で、**Email & collaboration**&gt;、**Review**&gt;、**Quarantine**&gt;、**Files** タブの順に移動します。または、**Quarantine** ページの **Files** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Files を使用します。
2. [**Files**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックして、検疫されたファイルを選択します。

検疫されたファイルを選択した後、開くファイルの詳細ポップアップで使用可能なアクションについては、次のサブセクションで説明します。

[Image: 隔離ページ内の[ファイル]タブから隔離済みファイルを選択した後に表示される詳細フライアウトで利用可能な操作のスクリーンショット。]

##### 検疫されたファイルを検疫から解放する

[ **ファイルのリリース** ] アクションは、既にリリースされているファイルでは使用できません ([ **リリース済み] ステータス** 値は **[リリース済み**] です)。

メッセージを解放または手動で削除しないが、ブロックされたファイルは SharePoint または OneDrive のブロック状態のままである場合、メッセージは [ **有効期限]** 列に表示された日付の後に検疫から自動的に削除されます。

ファイルを選択した後、開いたファイルの詳細ポップアップで [ **Release ファイル** ] を選択します。

開いた**ファイルをリリースして Microsoft に報告**フライアウトで、**次のファイルをリリース**セクションのファイルの詳細を確認し、**リリース**を選択します。

ヒント

現時点では、検疫されたファイルをリリースするときに Microsoft に報告することはできません。

開いた**ファイルがリリースされました**フライアウトで、**完了** を選択します。

ファイルの詳細ポップアップに戻り、[ **閉じる**] を選択します。

**[Files**] タブに戻ると、ファイルの **[リリース] 状態**の値が **[リリース] になります**。

##### 隔離領域から隔離済みファイルをダウンロードする

ファイルを選択した後、開いた詳細ポップアップで [ **ダウンロード ファイル** ] を選択します。

開いた [ **ファイルのダウンロード** ] ポップアップで、次の情報を入力します。

- **ファイルをダウンロードする理由**:説明文を入力してください。
- **パスワード作成** と **パスワード確認**:ダウンロードしたファイルを開くために必要なパスワードを入力してください。

[ **ファイルのダウンロード** ] ポップアップが完了したら、[ **ダウンロード**] を選択します。

ダウンロードの準備ができたら、[ **名前を付けて保存]** ダイアログが開き、ダウンロードしたファイル名と場所を表示または変更できます。 既定では、ファイルは、 **Quarantined** Messages.zip という名前の圧縮ファイルにダウンロード フォルダーに保存されます。 .zip ファイルが既に存在する場合は、ファイル名に番号が追加されます (たとえば、検疫済みメッセージ(1).zip)。

ダウンロードしたファイルの詳細を受け入れるか変更し、[保存] を選択 **します**。

**ファイルのダウンロード**のフライアウトに戻り、**完了** を選択します。

##### 検疫済みファイルを検疫から削除する

メッセージを解放または手動で削除しないが、ブロックされたファイルは SharePoint または OneDrive のブロック状態のままである場合、メッセージは [ **有効期限]** 列に表示された日付の後に検疫から自動的に削除されます。

Warning

検疫からファイルを削除することは、元に戻すことのできない破壊的な操作です。

ファイルを選択した後、開いた詳細ポップアップで [ **詳細**&gt;**検疫から削除** する] を選択します。 警告ダイアログを確認し、[ **続行** ] を選択して続行します。

**[Files**] タブに戻ると、ファイルは一覧に表示されなくなります。

##### 検疫された複数のファイルに対してアクションを実行する

[**Files**] タブで、最初の列 (最大 100 ファイル) の横にある [チェック] ボックスを選択して複数の検疫済みファイルを選択すると、[**一括操作**] ドロップダウン リストが表示され、次のアクションを実行できます。

- 隔離されたファイルを隔離から解放する
- 隔離から隔離ファイルを削除する
- 隔離済みファイルをダウンロード

[Image: 隔離ページのファイルタブで複数の隔離ファイルのチェックボックスを選択した後の利用可能な操作のスクリーンショット。]

### Microsoft Defender ポータルを使用して Microsoft Teams の検疫されたメッセージを管理する

注:

現時点では、Teams の検疫ポリシーは AdminOnlyAccess に設定されています。つまり、ユーザーは検疫された Teams メッセージにアクセスできません。 検疫ポリシー構成の更新に積極的に取り組んでいます。

Microsoft Teamsの検疫は、Microsoft Defender for Office 365 プラン 1またはプラン 2 (アドオン ライセンスまたは Microsoft 365 E5 などのサブスクリプションに含まれる) を持つ組織でのみ使用できます。

Microsoft Teamsで悪意のある可能性のあるチャット メッセージが検出されると、0 時間の自動消去 (ZAP) によってメッセージが削除され、検疫されます。 管理者は、これらの検疫された Teams メッセージを表示および管理できます。 メッセージは 30 日間検疫されます。 その後、Teams メッセージは完全に削除されます。

この機能は既定で有効になっています。

#### 検疫済みの Teams メッセージを表示する

https://security.microsoft.com にある Microsoft Defender ポータルで、[**メール & コラボレーション**&gt;/**確認**&gt;/**検疫**&gt;/**Teams メッセージ**] タブに移動します。または、**検疫** ページの **Teams messages** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Teams を使用します。

[**Teams メッセージ**] タブで、[リストの間隔をコンパクトまたは標準に変更する] をクリックし、[**][コンパクト]** リストを選択することで、リストの垂直方向の間隔を小さくできます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定値はアスタリスク (^\*^) でマークされます。

- **Teams メッセージのテキスト**: Teams メッセージの件名を含みます。^\*^
- **受信時間**:受信者がメッセージを受け取った時間。^\*^
- **リリースステータス**:メッセージがすでにレビュー済みで公開されているか、レビューが必要かを示します。 ^\*^
- **参加者**:メッセージを受け取ったユーザーの総数。^\*^
- **送信者**:隔離されたメッセージを送信した人物。^\*^
- **隔離の理由**:利用可能な選択肢は「高信頼フィッシング」と「マルウェア」です。^\*^
- **ポリシー タイプ**: 隔離されたメッセージの原因となった組織のポリシー。^\*^
- **有効期限**:メッセージが隔離から削除される時間を示します。 既定では、この値は 30 日です。^\*^
- **受信者アドレス**: 受信者のメールアドレス。^\*^
- **メッセージID**:チャットメッセージIDを含みます。

エントリを絞り込むには、**[フィルター]** を選択します。 開いた [フィルター] ポップアップでは、次の **フィルター** を使用できます。

- **メッセージ ID**
- **差出人住所**
- **受取人住所**
- **件名**
- **受領時間**:
    - **過去24時間**
    - **過去7日間**
    - **直近14日間**
    - **過去30日間** (デフォルト)
    - **カスタム**: **開始時刻** と **終了時刻** (日付)を入力します。
- **有効期限**:
    - **カスタム** (デフォルト): **開始時刻** と **終了時刻** (日付)を入力します。
    - **今日**
    - **次の2日間**
    - **次の7日間**
- **隔離の理由**:利用可能な値は **マルウェア** と **高信頼フィッシング**です。
- **受信者**: **すべてのユーザー** または **私のみ**を選択します。
- **レビューステータス**: **レビューが必要** および **リリース済み**を選択します。

**[フィルター]** ポップアップが完了したら、[適用] を選択**します**。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定の Teams メッセージを検索します。 ワイルドカードはサポートされていません。

特定の検疫された Teams メッセージを見つけたら、メッセージを選択して詳細を表示し、それに対してアクションを実行します (メッセージの表示、リリース、ダウンロード、削除など)。

#### 隔離された Teams メッセージの詳細を表示する

**[隔離]** ページの **[Teams メッセージ]** タブで、最初の列の横にあるチェック ボックス以外の行内の任意の場所をクリックして、隔離されたメッセージを選択します。

詳細ポップアップの上部には、次のメッセージ情報が表示されます。

- ポップアップのタイトルは、Teams メッセージの件名または最初の 100 文字です。
- **検疫理由**の値。
- メッセージ内のリンクの数。
- 使用可能なアクションについては、「 検疫済みの Teams メッセージに対するアクションの実行」を参照してください。

ヒント

詳細ポップアップを残さずに他の検疫された Teams メッセージの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

詳細ポップアップの **[検疫の詳細** ] セクションには、検疫された Teams メッセージに関連する情報が含まれています。

- **隔離の詳細**セクション:
    - **有効期限**
    - **受領時間**
    - **隔離の理由**
    - **リリース状況**
    - **ポリシータイプ**: 値は **None** です。
    - **ポリシー名**:値は **Teams Protection Policy** です。
    - **隔離ポリシー**

詳細ポップアップの残りの部分には、**Teams メッセージ エンティティ パネル**の一部である **[メッセージの詳細**]、[**送信者**]、[**参加者**]、[**チャネルの詳細**]、[*URL]* セクションが含まれています。 詳細については、「Office 365の[Microsoft Defenderの Teams メッセージ エンティティ パネル」を](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel)参照してください。

詳細ポップアップが完了したら、**[閉じる]** を選択します。

[Image: 隔離ページの Teams メッセージタブから隔離された Teams メッセージを選択した後に開く詳細フライアウトのスクリーンショット。]

#### 検疫された Teams メッセージに対してアクションを実行する

https://security.microsoft.com にある Microsoft Defender ポータルで、[**メール & コラボレーション**&gt;/**確認**&gt;/**検疫**&gt;/**Teams メッセージ**] タブに移動します。または、**検疫** ページの **Teams messages** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Teams を使用します。

[ **Teams メッセージ** ] タブで、次のいずれかの方法を使用して検疫されたメッセージを選択します。

- 最初の列の横にある [チェック] ボックスを選択して、一覧からメッセージを選択します。 使用可能なアクションが淡色表示されなくなりました。

    [Image: 隔離ページの Teams メッセージタブで隔離された Teams メッセージのチェックボックスをオンにした後に利用可能な操作のスクリーンショット。]
- [チェック] ボックス以外の行の任意の場所をクリックして、一覧からメッセージを選択します。 使用可能なアクションは、開いた詳細ポップアップにあります。

    [Image: 隔離ページ内の Teams メッセージタブから隔離された Teams メッセージを選択した後に表示される詳細のフライアウトで利用可能な操作のスクリーンショット。]

どちらの方法を使用してメッセージを選択しても、一部のアクションは **More** で使用できます。

検疫された Teams メッセージを選択した後、使用可能なアクションについては、次のサブセクションで説明します。

##### 検疫された Teams メッセージを解除する

**リリース** アクションは、既にリリースされている Teams メッセージでは使用できません (**[リリース] ステータス**値は **[リリース済み**] です)。

メッセージを解放または手動で削除しない場合、[ **有効期限** ] 列に表示された日付の後、Teams メッセージは検疫から自動的に削除されます。

メッセージを選択したら、次のいずれかの方法を使用して、すべてのチャット参加者に解放します。

- **Teams メッセージ タブ**: **[リリース]** を選択します。
- **選択したメッセージの詳細ポップアップで**: 「**リリース**」を選択します。

開いた **Teams アプリへのリリース メッセージ** ポップアップで、[ **Microsoft にメッセージを送信して検出を改善する (誤検知)]** を選択するかどうかを決定し、[ **リリース**] を選択します。

##### 検疫から Teams メッセージを削除する

メッセージを解放または手動で削除しない場合、[ **有効期限** ] 列に表示された日付の後、Teams メッセージは検疫から自動的に削除されます。

Warning

検疫から Teams メッセージを削除することは、元に戻すことのできない破壊的な操作です。

Teams メッセージを選択したら、次のいずれかの方法を使用して削除します。

- **Teamsメッセージタブで**: **メッセージの削除**を選択します。
- **選択したメッセージの詳細フライアウトで**、「 **その他のオプション**&gt;**隔離から削除**する」を選択します。

開いた警告ダイアログで、情報を読み取り、[ **続行**] を選択します。

**[Teams メッセージ**] タブに戻ると、メッセージは一覧に表示されなくなります。

##### 隔離内の Teams メッセージをプレビューする

Teams メッセージを選択したら、次のいずれかの方法を使用してプレビューします。

- **Teams メッセージ タブで**: プレビュー メッセージ を選択します。
- **選択したメッセージの詳細ポップアップで**、「**プレビュー メッセージ**」を選択します。

表示されるポップアップで、次のいずれかのタブを選択します。

- **ソース**:すべてのリンクが無効化されたメッセージ本文のHTML版を表示します。
- **プレーンテキスト**:メッセージ本文をプレーンテキストで表示します。

##### 検疫から確認するために Teams メッセージを Microsoft に送信する

メッセージを選択した後、次のいずれかの方法を使用して、分析のためにメッセージを Microsoft に送信します。

- **Teams メッセージ タブ**: **[その他]**&gt;**[レビュー用に送信する]** を選択します。
- **選択したメッセージの詳細ポップアップで**、「 **その他のオプション**&gt;**レビュー用に送信**」を選択します。

[ **メッセージの送信]** を選択すると、分析のためにメッセージが Microsoft に送信されます。 [**OK**] を選択した [**送信済みアイテム**] ダイアログが表示されます。

##### 検疫から Teams メッセージをダウンロードする

Teams メッセージを選択した後、次のいずれかの方法を使用してダウンロードします。

- **Teams メッセージ タブで**: &gt;**メッセージをダウンロード** を選択します。
- **選択したメッセージの詳細表示画面で**、「**その他のオプション**&gt;**メッセージをダウンロード**」を選択します。

開いた [ **メッセージのダウンロード** ] ポップアップで、次の情報を入力します。

- **ファイルをダウンロードする理由**:説明文を入力してください。
- **パスワード作成** と **パスワード確認**:ダウンロードしたメッセージファイルを開くために必要なパスワードを入力してください。

[ **ファイルのダウンロード** ] ポップアップが完了したら、[ **ダウンロード**] を選択します。

既定では、.html メッセージ ファイルは、検疫済み Messages.zip という名前の圧縮ファイルに **ダウンロード** フォルダーに保存されます。 .zip ファイルが既に存在する場合は、ファイル名に番号が追加されます (たとえば、検疫済みメッセージ(1).zip)。

**メッセージのダウンロード** ポップアウトに戻り、**完了** を選択します。

##### 検疫された Teams チャットからユーザーを削除する

ヒント

現在、この機能はプレビュー段階にあり、すべての組織で使用できるわけではありません。変更される可能性があり、Office 365プラン 2 のMicrosoft Defenderがある組織でのみ使用できます。

完全な手順については、 [Teams メッセージ エンティティ パネルの「Teams チャットからユーザーを削除する](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel#remove-users-from-teams-chats-in-the-teams-message-entity-panel)」を参照してください。 この手順の開始手順は次のとおりです。

1. [**Teams メッセージ**] タブで、最初の列の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、Teams メッセージを選択します。
2. 開いた詳細ポップアップ (Teams メッセージ エンティティ パネル) で、ポップアップの上部にある [ **その他のアクション**&gt;**[アクションの実行** ] を選択します。

##### 検疫された複数の Teams メッセージに対してアクションを実行する

[**Teams メッセージ**] タブで、最初の列の横にある [チェック] ボックスを選択して複数の検疫済みメッセージを選択すると、[**Teams メッセージ**] タブで次の一括アクションを使用できます。

- 隔離された Teams メッセージをリリースする
- 隔離からTeamsメッセージを削除する
- 隔離から Teams メッセージを Microsoft にレビューのため送信する
- 隔離から Teams メッセージをダウンロードする

[Image: 隔離された複数の Teams メッセージを選択した後、隔離ページの Teams メッセージタブで利用可能な操作のスクリーンショット。]

##### 検疫された Teams メッセージに対するユーザーからのリリース要求を承認または拒否する

ユーザーが検疫された Teams メッセージのリリースを要求すると、[ **リリースの状態** ] の値 **が [要求されたリリース]** に変わり、管理者は要求を承認または拒否できます。

詳細については、「 検疫済みメールのユーザーからのリリース要求を承認または拒否する」を参照してください。

### PowerShell を使用して検疫されたメッセージを管理する

Microsoft Defender ポータルの代わりに、次の [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) コマンドレットを使用して、検疫済みのメッセージとファイルを表示および管理できます。

- [Delete-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/delete-quarantinemessage)
- [Export-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/export-quarantinemessage)
- [Get-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinemessage)
- [Preview-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/preview-quarantinemessage): このコマンドレットはメッセージ専用で、隔離ファイルには適用されません。
- [Release-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/release-quarantinemessage)

重要

**Get-QuarantineMessage**から返される*PermissionTo\**プロパティは、コマンドレットを実行するユーザーの権限を反映しています。 例えば、隔離されたメッセージを公開する権限を持つ管理者は、そのメッセージに割り当てられた隔離ポリシーが`AdminOnlyAccessPolicy`であっても、*PermissionToRelease*、*PermissionToLaunch*、*PermissionToDownload*プロパティの値`True`を見ることがあります。 これらの値は、メッセージの受信者が利用できるアクションを表しているわけではありません。 隔離ポリシーで設定されたエンドユーザーの権限を見るには、[PowerShellで「隔離ポリシーを見る」](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#view-quarantine-policies-in-powershell)で説明されている**Get-QuarantinePolicy**を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-end-user"} -->
## ユーザーとして検疫済みメッセージを検索して解放する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user
- Service: defender-office-365
- Article date: 2026-07-17
- Summary: ユーザーは、自分宛てに配信されるはずだった Microsoft 365 で隔離されたメール メッセージを表示および管理する方法を学ぶことができます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、検疫は潜在的に危険または望ましくないメッセージを保持します。 詳細については、「 [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)」を参照してください。

通常のユーザー (管理者ではない) として、検疫済みのメッセージの受信者として使用できる**既定の**機能を次の表に示します。

| 検疫の理由 | 表示 | リリース | 削除 |
| --- | --- | --- | --- |
| **スパム対策ポリシー** |  |  |  |
| バルク | ✔ | ✔ | ✔ |
| スパム | ✔ | ✔ | ✔ |
| 高確度スパム | ✔ | ✔ | ✔ |
| フィッシング詐欺 | ✔ | ✔ | ✔ |
| 高確度のフィッシング |  |  |  |
| **フィッシング対策ポリシー** |  |  |  |
| すべてのクラウド メールボックス向けフィッシング対策におけるスプーフ インテリジェンス保護 | ✔ | ✔ | ✔ |
| Defender for Office 365 の偽装ユーザー保護 | ✔ | ✔ | ✔ |
| Defender for Office 365 の偽装ドメイン保護 | ✔ | ✔ | ✔ |
| Defender for Office 365でのメールボックス インテリジェンス偽装保護 | ✔ | ✔ | ✔ |
| **マルウェア対策ポリシー** |  |  |  |
| マルウェアとして検疫済みの添付ファイルを含むメール メッセージ。 |  |  |  |
| **Defender for Office 365 の安全な添付ファイル** |  |  |  |
| 悪意のある添付ファイルを含む電子メール メッセージをマルウェアまたはフィッシングとして検疫する安全な添付ファイル ポリシー。 |  |  |  |
| 悪意のあるファイルをマルウェアとして検疫する SharePoint、OneDrive、Microsoft Teams 向けの安全な添付ファイル。 |  |  |  |
| **メール フロー ルール (トランスポート ルール)** |  |  |  |
| メール メッセージを検疫するメール フロー ルール (スパムとしてマークするのではなく、直接)。 |  |  |  |

[サポートされている保護機能](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)では、*検疫ポリシー*は、メッセージが検疫された理由に基づいて、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 既定の検疫ポリシーでは、前の既定のユーザー検疫機能の表で説明したように、メッセージの履歴機能が適用されます。 管理者は、ユーザーの制限が少ない、または制限が厳しい機能を定義するカスタム検疫ポリシーを作成して適用できます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

検疫されたメッセージは、Microsoft Defender ポータルで表示および管理するか、検疫ポリシーからの検疫通知 (管理者が設定した場合) に表示および管理します。

### はじめに把握しておくべき情報

- Microsoft Defender ポータルを開くには、[https://security.microsoft.com] に移動します。 **"検疫"** ページに直接移動するには、https://security.microsoft.com/quarantine を使用します。
- 管理者は、スパム対策ポリシーでメッセージを完全に削除する前に、メッセージを検疫で保持する期間を構成できます。 検疫から期限切れのメッセージは回復できません。 詳細については、「 [クラウド メールボックスのスパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。
- 既定では、高確度フィッシング、マルウェアとして検疫されるか、メール フロー ルールにより検疫済みのメッセージは、管理者のみが管理でき、ユーザーには表示されません。 詳細については、「 [検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。
- ユーザーの許可とブロックとorganizationの許可とブロックの優先順位については、「[ユーザーとorganizationの設定が競合する場合](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined#when-user-and-organization-settings-conflict)」を参照してください。
- 検疫されたメッセージに対して管理者またはユーザーが実行したすべてのアクションが監査されます。 監査された検疫イベントの詳細については、「[Office 365 Management API の検疫スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#quarantine-schema)」を参照してください。

### Microsoft 365 で検疫済みメッセージを管理する

#### 検疫済みメッセージを表示する

注:

メッセージを検疫した判定に割り当てられた検疫ポリシーによって、検疫されたメッセージを表示する機能が制御されます。 検疫ポリシーは、「 [クラウド組織の推奨されるメールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」で説明されているように、既定の検疫ポリシーである可能性があります。

https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。

**[Email**] タブで、[リストの間隔をコンパクトまたは標準に変更する]  をクリックし、[**Compact リスト**] を選択することで、リストの垂直方向の間隔を小さくできます。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定値はアスタリスク (^\*^) でマークされます。

- **受信時間**^\*^
- **件名**^\*^
- **送信者**^\*^
- **検疫の理由**^\*^(で使用可能な値を参照してください**フィルターの**説明。)
- **リリースの状態**^\*^(で使用可能な値を参照してください**フィルターの**説明。)
- **ポリシーの種類**^\*^(で使用可能な値を参照してください**フィルターの**説明。)
- **[有効期限]**^\*^
- **受信者**^\*^
- **送信者アドレスのオーバーライド理由**^\*^: 次のいずれかの値。

    - **なし**
    - **メッセージ送信者が受信者の設定によってブロックされる**
    - **メッセージ送信者が管理者設定によってブロックされる**

    ヒント

    送信者がブロックされ **、[ブロックされた送信者を表示しない** ] が選択されている場合 (既定値)、それらの送信者からのメッセージは **[検疫** ] ページに表示され、[ **送信者アドレスの上書き理由** ] 値が **[なし**] の場合に検疫通知に含まれます。 この動作は、送信者アドレスのオーバーライド以外の理由でメッセージがブロックされたために発生します。 詳細については、「 [迷惑メール設定の制限](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#limits-for-junk-email-settings)」を参照してください。
- **リリース元**^\*^
- **[メッセージ ID]**
- **[ポリシー名]**
- **メッセージ サイズ**
- **メールの方向**

エントリを絞り込むには、**[フィルター]** を選択します。 開いた [フィルター] ポップアップでは、次の **フィルター** を使用できます。

- **メッセージ ID**: メッセージのグローバルに一意な識別子。
- **[送信者のアドレス]**
- **受信者の住所**
- **件名**
- **受信した時間**: 次のいずれかの値を選択します。

    - **過去 24 時間**
    - **過去 7 日間** (既定値)
    - **過去 14 日間**
    - **過去 30 日間** (既定値)
    - **カスタム**: **開始時刻** と **終了時刻** (日付) を入力します。
- **期限切れ**: 検疫から期限切れになったときに、メッセージをフィルター処理します。 以下の値のうちの一つを選択します:

    - **[今日]**
    - **[今後 2 日間]**
    - **[今後 7 日間]**
    - **カスタム**: **開始時刻** と **終了時刻** (日付) を入力します。
- **検疫の理由**: 次の値の 1 つ以上を選択します。

    - **トランスポート ルール** (メール フロー ルール)
    - **Bulk**
    - **[スパム]**
    - **マルウェア**: [すべてのクラウド メールボックスの組み込みセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)または Defender for Office 365の安全な添付ファイル ポリシーのマルウェア対策ポリシー。 **[ポリシーの種類]** の値は、使用された機能を示します。
    - **フィッシング**: スパム フィルターの判定結果が **フィッシング** であったか、またはフィッシング対策によりメッセージが隔離されました ([スプーフィング設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings) または [なりすまし対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365))。
    - **高確度のフィッシング**
    - **パスワード保護されたアイテム**:Safe Attachmentsは、暗号化(パスワード保護された)添付ファイルが含まれているため、スキャンできないメッセージを隔離しました。 詳細については、「 暗号化された(パスワード保護済み)添付ファイルを含むリリースメッセージ」をご覧ください。
- **[ブロックされた送信者**]: 次のいずれかの値。

    - **ブロックされた送信者を表示しない** (既定値)
    - **すべての送信者を表示する**

    ヒント

    送信者がブロックされ **、[ブロックされた送信者を表示しない** ] が選択されている場合、それらの送信者からのメッセージは **[検疫** ] ページに表示され、[ **送信者アドレスの上書き理由** ] の値が **[なし**] の場合に検疫通知に含まれます。 この動作は、送信者アドレスのオーバーライド以外の理由でメッセージがブロックされたために発生します。 詳細については、「 [迷惑メール設定の制限](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#limits-for-junk-email-settings)」を参照してください。
- **リリースの状態**: 次のいずれかの値。

    - **レビューが必要**
    - **承認済み**
    - **拒否された**
    - **リリースが要求されました**
    - **リリースされた**
- **ポリシーの種類**: メッセージを検疫した脅威ポリシーの種類でメッセージをフィルター処理します。 次の値の 1 つ以上を選択します。

    - **マルウェア対策ポリシー**
    - **安全な添付ファイルに関するポリシー**
    - **フィッシング対策ポリシー**
    - **迷惑メール対策ポリシー**
    - **トランスポート ルール** (メール フロー ルール)

    **ポリシーの種類**と**検疫の理由**の値は相互に関連しています。 たとえば、 **Bulk** は常に **スパム対策ポリシー**に関連付けられます。 **マルウェア対策ポリシー**には関連付けされません。

**[フィルター]** ポップアップが完了したら、[適用] を選択**します**。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

ヒント

フィルターはキャッシュされます。 最後のセッションのフィルターは、次に **[検疫]** ページを開くと既定で選択されます。 この動作は、トリアージ操作に役立ちます。

[ **検索** ] ボックスと対応する値を使用して、特定のメッセージを検索します。 ワイルドカードはサポートされていません。 次の値に基づいて検索できます。

- **送信者のメール アドレス**
- **[件名]**: メッセージの件名全体を使用します。 検索では大文字と小文字は区別されません。

検索条件を入力したら、 **Enter** キーを押して結果をフィルター処理します。

注:

**検索** ボックスでは、すべての検疫済みアイテムではなく、現在のビュー内の検疫済みアイテムを検索します。 検疫されたすべてのアイテムを検索するには、 **Filter** と結果の **[フィルター]** ポップアップを使用します。

特定の検疫済みメッセージを見つけたら、メッセージを選択して詳細を表示し、それに対してアクションを実行します (メッセージの表示、リリース、ダウンロード、削除など)。

ヒント

モバイル デバイスでは、前述のコントロールは **More** で使用できます。

[Image: 検疫されたメッセージを選択し、モバイル デバイスで [その他] を選択したスクリーンショット。]

##### 検疫済みメッセージの詳細を表示する

検疫済みメッセージの詳細を表示するには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。
2. [**Email**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックして、検疫されたメッセージを選択します。

表示される詳細ポップアップでは、次の情報を使用できます。

- **[検疫の詳細**] セクション:
    - **[受信日時]**: メッセージを受信した日時。
    - **期限切れ**: メッセージが自動的に検疫から完全に削除される日付/時刻。
    - **件名**
    - **検疫の理由**: 次に例を示します。

        - メッセージは **、スパム**、 **一括**、または **フィッシング**として識別されました。
        - メッセージがメール フロー ルール (**トランスポート ルール**) と一致しました。
        - メッセージは **マルウェア**として識別されました。
    - **ポリシーの種類**
    - **受信者**

        元のメッセージが複数の受信者に送信された場合は、[ **Preview メッセージ** ] または [メッセージ ヘッダーの **表示** ] を選択して、受信者の完全な一覧を表示します。
    - **送信者の上書き理由**
    - **リリース元**: 例:

        - 解放されたユーザー: ユーザーのメールアドレス。
        - Admin がリリースされました: 値は **Admin** です。
        - リリースされたシステム: 値は **System** です。
        - その他: 既定値は**管理**です。
- **Emailの詳細**セクション:
    - **[送信者のアドレス]**
    - **受信時間**
    - **ネットワーク メッセージ ID**
    - **受信者**

[Image: 検疫済みメッセージの詳細ポップアップのスクリーンショット。]

メッセージに対してアクションを実行するには、「 検疫済みメールに対するアクションを実行する」を参照してください。

ヒント

詳細ポップアップを残さずに他の検疫済みメッセージの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

#### 検疫済みメールを処理する

検疫済みの電子メール メッセージに対してアクションを実行するには、次の手順に従います。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**メール & コラボレーション**&gt;**レビュー**&gt;**隔離**&gt;**メール** タブに移動します。または、**隔離** ページの **メール** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Email を使用します。
2. [**Email**] タブで、次のいずれかの方法を使用して検疫された電子メール メッセージを選択します。

    - 最初の列の横にある [チェック] ボックスを選択して、一覧からメッセージを選択します。 使用可能なアクションが淡色表示されなくなりました。

        [Image: [検疫] ページの [Email] タブで検疫されたメッセージを選択した後に使用できるアクションのスクリーンショット。]
    - [チェック] ボックス以外の行の任意の場所をクリックして、一覧からメッセージを選択します。 使用可能なアクションは、開いた詳細ポップアップにあります。

        [Image: 検疫済みメッセージの詳細ポップアップで使用可能なアクションのスクリーンショット]

    いずれかのメソッドを使用してメッセージを選択すると、[ **その他** のオプション] または [ **その他のオプション**] で一部のアクションを使用できます。

検疫済みメッセージを選択した後は、検疫済みメールのリリース、検疫済みメールのリリース要求、検疫からのメールの削除、検疫からのメールのプレビュー、メール メッセージ ヘッダーの表示、検疫からのメール送信者の許可、検疫からのメール送信者のブロック、検疫された複数のメール メッセージに対するアクションの実行が可能になります。

ヒント

モバイル デバイスでは、アクション エクスペリエンスが若干異なります。

- [チェック] ボックスを選択してメッセージを選択すると、すべてのアクションが [][詳細] の下**に表示**されます。

    [Image: 検疫されたメッセージを選択し、モバイル デバイスで [その他] を選択したスクリーンショット。]
- [チェック] ボックス以外の行の任意の場所をクリックしてメッセージを選択すると、[詳細] ポップアップの [**詳細**] でほとんどのオプションを使用できます。

    [Image: 使用可能なアクションが表示された検疫済みメッセージの詳細のスクリーンショット。]

##### 検疫済みメールをリリースする

検疫ポリシーで許可されている場合は、検疫された電子メール メッセージを解放してメールボックスに配信できます。

注:

メッセージを検疫した判定に割り当てられた検疫ポリシーによって、検疫されたメッセージを表示する機能が制御されます。 検疫ポリシーは、「 [クラウド組織の推奨されるメールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」で説明されているように、既定の検疫ポリシーである可能性があります。

検疫ポリシーを使用すると、メッセージを解放したり、メッセージのリリースを要求したりできますが、どちらのオプションも同じメッセージでは使用できません。 検疫ポリシーを使用すると、検疫されたメッセージのリリースまたは要求を防ぐことができます。

[リリース] ボタンが灰色表示されている場合、これは予期される動作です。 検疫の理由または割り当てられた検疫ポリシーに基づいて、一部の検疫済みメッセージをユーザーが解放することはできません。 このような場合は、リリースのみを要求するか、管理者がメッセージを解放する必要があります。

リリース済みメール メッセージに対して **[リリース** ] アクションを使用できません ( **[リリース] ステータス** の値は **[リリース済み**] です)。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

メッセージを選択したら、次のいずれかの方法を使用して解放します (メールボックスに配信します)。

- **[Email] タブで、[****Release**] を選択します。
- **選択したメッセージの詳細ポップアップ**で、[ **メールのリリース]** を選択します。

表示された**受信トレイにメッセージをリリース**フライアウトで、必要に応じて**メッセージに脅威がないことを報告**を選択し、次に**メッセージをリリース**を選択します。

**受信トレイにメッセージをリリース**フライアウトでの操作が完了したら、**リリース メッセージ** を選択します。

開いた**[受信トレイに配信されたメッセージ]**ポップアウトで、**[完了]** を選択します。

**[Email**] タブに戻ると、メッセージの **[リリース] 状態**の値が **[リリース] になります**。

メッセージは受信トレイ (またはメールボックス内の [受信トレイルール](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59) に応じて他のフォルダー) に配信されます。

注:

検疫からメッセージを解放すると、そのメッセージを復元するのではなく、メールボックスに再配信します。 その結果、メッセージが Outlook に表示され、元の配信時間ではなく配信タイムスタンプとして再配信時刻が表示されます。 元の送信日はメッセージ ヘッダーに保持されます。

###### 暗号化(パスワード保護)された添付ファイルを含むリリースメッセージ

暗号化(パスワード保護)された添付ファイルが含まれていて、Safe Attachmentsではスキャンできなかったメッセージが隔離されている場合、そのメッセージは **パスワード保護アイテム** 隔離理由の価値を持ちます。 メッセージをリリースすると添付ファイルのパスワード入力を促されます。 送信者がファイルを保護するために使ったパスワードを入力します。 メッセージに複数のパスワード保護添付ファイルがある場合、すべて同じパスワードを使用し、そのパスワードを一度入力してメッセージを評価し、場合によってはリリースする必要があります。

Microsoft Defender for Office 365は、メッセージが公開される前に添付ファイルの新しいスキャンを実行するためにパスワードを使用します。 パスワードは添付ファイルの開封と再スキャンにのみ使われます。 保存されていません。 添付ファイルが再スキャンされる間、メッセージは隔離されたままです:

- 添付ファイルが安全だと判明すれば、メッセージはあなたの郵便受けに届きます。
- 添付ファイルが悪意あるものと判明した場合、またはスキャンできない場合は、管理者が確認するためにメッセージは隔離されます。

注:

パスワード入力画面を開くたびに、正しいパスワードを提出する機会は一度だけです。 同じ画面で別のパスワードで再挑戦するのはサポートされていません。 必要に応じてパスワード入力画面を閉じて再度開き、正しいパスワードを入力してください。

これらのメッセージは隔離通知メールから直接公開することはできません。 これらのメッセージのいずれかで隔離通知を受け取った場合は、「**メッセージのレビュー**」を選択してMicrosoft Defenderポータルでメッセージを開きます。 **隔離**ページで**Release email**」を選択し、求められたら添付ファイルパスワードを入力してください。

Important

添付ファイル用のパスワードだけを入力してください。 リリースビューでアカウントパスワード、銀行パスワード、その他無関係な認証情報を入力しないでください。 送信者を確認できるメッセージを予想した時にのみ添付パスワードを提供してください。 保護されたメッセージを期待していなかった場合は、公開するのではなくセキュリティチームに報告してください。

##### 検疫済みメールのリリースを要求する

検疫ポリシーでメッセージを直接解放できない場合は、管理者にメッセージのリリースを要求できます。

注:

メッセージを検疫した保護機能の検疫ポリシーによって、検疫されたメッセージのリリースを要求する機能が制御されます。

検疫ポリシーを使用すると、メッセージを解放したり、メッセージのリリースを要求したりできますが、どちらのオプションも同じメッセージでは使用できません。 検疫ポリシーを使用すると、検疫されたメッセージのリリースまたは要求を防ぐことができます。

リリース **要求** アクションは、既にリリースを要求した電子メール メッセージでは使用できません ( **[リリース] ステータス** 値は [ **リリース済み要求済み**] です)。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

メッセージを選択した後、次のいずれかの方法を使用して、そのリリースを要求します。

- **[Email] タブで**: **[リリースを要求]** を選択します。
- **選択したメッセージの詳細ポップアップ**で、[ **その他のオプション**&gt;**Request リリース**を選択します。

開いた **[リリースの要求** ] ポップアップで、情報を確認し、[ **リリースの要求**] を選択します。 開いた**Release requested**フライアウトで、**Done** を選択します。

**[検疫] ページ**に戻ると、メッセージの **[リリースの状態**] の値が **[リリース要求済み] になります**。 管理者が要求を確認し、承認するか拒否します。

##### 検疫からメールを削除する

検疫からメール メッセージを削除すると、メッセージは削除され、元の受信者には送信されません。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。

メッセージを選択した後、次のいずれかの方法を使用して削除します。

- **[Email] タブで、[****メッセージの削除**] を選択します。
- **選択したメッセージの詳細ポップアップ**で、[**その他のオプション**] を選択&gt;**検疫から削除します**。

開いた **検疫からのメッセージの削除 (n)** ポップアップで、[検疫 **からメッセージを完全に削除** する] を選択し、[削除] を選択 **します**。 削除されたメッセージは回復できません。

**[Email**] タブに戻ると、削除されたメッセージは一覧に表示されなくなります。

ヒント

管理者は、管理者監査ログを検索することで、検疫されたメッセージを削除したユーザーを確認できます。 手順については、「 [検疫済みメッセージを削除したユーザーを検索する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#find-who-deleted-a-quarantined-message)」を参照してください。

##### 検疫からのメールのプレビュー

メッセージを選択した後、次のいずれかの方法を使用してプレビューします。

- **[メール] タブで、****[メッセージのプレビュー]** を選択します。
- **選択したメッセージの詳細ポップアップ**で、[ **その他のオプション**&gt;**Preview メッセージを選択します**。

表示されるポップアップで、次のいずれかのタブを選択します。

- **[ソース]**: すべてのリンクが無効になったメッセージ本文の HTML バージョンを表示します。
- **[プレーン テキスト]**: プレーン テキストでメッセージ本文を表示します。

##### 電子メール メッセージ ヘッダーを表示する

メッセージを選択したら、次のいずれかの方法を使用してメッセージ ヘッダーを表示します。

- **[Email] タブで、[****][詳細**&gt;**メッセージ ヘッダーの表示**] を選択します。
- **選択したメッセージの詳細ポップアップ**で、[**その他のオプション**] を選択&gt;**メッセージ ヘッダーを表示します**。

開いた **[メッセージ ヘッダー** ] ポップアップに、メッセージ ヘッダー (すべてのヘッダー フィールド) が表示されます。

**Copy メッセージ ヘッダー**を使用して、メッセージ ヘッダーをクリップボードにコピーします。

**[Microsoft Message Header Analyzer**] リンクを選択して、ヘッダー フィールドと値を詳細に分析します。 [ **分析するメッセージ ヘッダーを挿入する] セクションにメッセージ ヘッダーを** 貼り付けます (Ctrl キーを押しながら V キーを押すか、右クリックして **[貼り付け**] を選択します)。次に、[ **ヘッダーの分析**] を選択します。

##### 検疫からのメール送信者を許可する

**[送信者の許可]** アクションは、メールボックスの [差出人セーフ リスト] にメッセージ送信者を追加します。 送信者の許可の詳細については、「差出人 [セーフ リストにメール メッセージの受信者を追加する](https://support.microsoft.com/office/be1baea0-beab-4a30-b968-9004332336ce)」を参照してください。

ヒント

送信者が既に [迷惑メール フィルター リスト](https://support.microsoft.com/office/5ae3ea8e-cf41-4fa0-b02a-3b96e21de089)に含まれている場合は、[ **送信者を許可する]** は使用できません。

メッセージを選択した後、次のいずれかの方法を使用して、メールボックスの [差出人セーフ リスト] にメッセージ送信者を追加します。

- **[Email] タブで、[**送信者**詳細**&gt;**[許可する] を選択します**。
- **選択したメッセージの詳細ポップアップ**で、[ **その他のオプション**&gt;**[送信者の許可] を選択します**。

確認ポップアップで、送信者が信頼できる差出人の一覧に正常に追加されたことを確認し、[完了] を選択 **します**。

##### メール送信者の検疫をブロックする

ヒント

**[送信者のブロック** ] は、管理者が [ **送信者のブロック** ] アクセス許可を有効にしてカスタム検疫ポリシーを作成し、その検疫ポリシーをメッセージを検疫した保護機能ポリシーに割り当てた場合にのみ使用できます。

差出人が既に [差出人セーフ リスト](https://support.microsoft.com/office/5ae3ea8e-cf41-4fa0-b02a-3b96e21de089)に含まれている場合、 **送信者のブロック** は使用できません。 代わりに、**ユーザー ブロック リストから送信者を削除**できます。

**[送信者のブロック]** アクションは、メールボックス内の [ブロックされた送信者] リストにメッセージ送信者を追加します。 送信者のブロックの詳細については、「メール送信者 [をブロックする](https://support.microsoft.com/office/b29fd867-cac9-40d8-aed1-659e06a706e4)」を参照してください。

メッセージを選択した後、次のいずれかの方法を使用して、メールボックスの [ブロックされた送信者] リストにメッセージ送信者を追加します。

- **[Email] タブで、[**送信者の**詳細**&gt;**ブロック]** を選択します。
- **選択したメッセージの詳細ポップアップ**で、[ **その他のオプション**&gt;**[送信者のブロック] を選択します**。

開いた [ **送信者のブロック** ] ポップアップで、送信者に関する情報を確認し、[ **ブロック**] を選択します。

ヒント

organizationは、引き続きブロックされた送信者からメールを受信できます。 送信者からのメッセージは、迷惑メール Email フォルダーまたは検疫に配信されます。 管理者は、到着時に送信者からメッセージを削除するために、 [メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) (トランスポート ルールとも呼ばれます) を使用して **メッセージをブロック**できます。

##### 隔離内の [ブロックされた送信者] リストから送信者を削除する

[ **ユーザーからの送信者の削除] ブロック リスト** は、検疫されたメッセージの送信者が既に [\[送信者のブロック\] リスト](https://support.microsoft.com/office/5ae3ea8e-cf41-4fa0-b02a-3b96e21de089)に含まれている場合にのみ使用できます。

メッセージを選択した後、次のいずれかの方法を使用して、送信者を [送信者のブロック] リストから削除します。

- **[Email] タブで、[****][その他**&gt;**送信者をユーザー ブロック リストから削除**する] を選択します。
- **選択したメッセージの詳細ポップアップ**で、[ **その他のオプション**&gt;**ユーザー ブロック リストから送信者を削除します**。

確認ポップアップで、送信者が受信拒否リストから正常に削除されたことを確認し、[完了] を選択 **します**。

##### 複数の検疫済みメール メッセージを処理する

[**Email**] タブで、最初の列の横にある [チェック] ボックスを選択して複数の検疫済みメッセージを選択すると、[**Email**] タブで次の一括アクションを使用できます (選択したメッセージの **[リリース状態**] の値に応じて)。

- 検疫済みメールをリリースする
- 検疫済みメールのリリースを要求する
- 検疫からメールを削除する

### Microsoft Teamsで検疫されたメッセージを管理する

注:

現在、Teamsの隔離ポリシーは **AdminOnlyAccess**に設定されており、ユーザーは隔離されたTeamsのメッセージにアクセスできません。 検疫ポリシー構成の更新に積極的に取り組んでいます。

ゼロ時間自動パージ (ZAP) は、Microsoft Teams 内の悪意のある可能性があるチャット メッセージを自動的に削除し、検疫に移す保護機能です。 ユーザーは、これらの検疫された Teams メッセージをMicrosoft Defender ポータルで表示および管理できるようになりました。 検疫通知は、検疫された Teams メッセージではサポートされていません。

#### 検疫されたメッセージをMicrosoft Teamsで表示する

https://security.microsoft.com にある Microsoft Defender ポータルで、[**メール & コラボレーション**&gt;/**確認**&gt;/**検疫**&gt;/**Teams メッセージ**] タブに移動します。または、**検疫** ページの **Teams messages** タブに直接移動するには、https://security.microsoft.com/quarantine?viewid=Teams を使用します。

利用可能な列見出しをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定の列は次のとおりです。

- **Teams メッセージ テキスト: Teams メッセージ**の件名が含まれます。
- **検疫日**: メッセージが検疫されたときに表示されます。
- **状態**: メッセージが既にレビューされ、リリースされているか、レビューが必要かを示します。
- **送信者**: 検疫されたメッセージを送信したユーザー。
- **隔離の理由**: 選択できるオプションは、**高信頼度のフィッシング** と **マルウェア** です。
- **[有効期限]:** メッセージが検疫から削除される時間を示します。 既定では、この値は 30 日です。

エントリを絞り込むには、**[フィルター]** を選択します。 開いた [フィルター] ポップアップでは、次の **フィルター** を使用できます。

- **[送信者のアドレス]**
- **受信した時間**:
    - **過去 24 時間**
    - **過去 7 日間**
    - **過去 14 日間**
    - **過去 30 日間** (既定値)
    - **カスタム**: **開始時刻** と **終了時刻** (日付) を入力します。
- **有効期限まで**:
    - **カスタム** (既定値): **開始時刻** と **終了時刻** (日付) を入力します。
    - **[今日]**
    - **[今後 2 日間]**
    - **[今後 7 日間]**
- **検疫の理由**: 使用可能な値は **、マルウェア** と **信頼度の高いフィッシングです**。
- **状態**: [ **確認が必要]** と [ **リリース済み]** を選択します。

**[フィルター]** ポップアップが完了したら、[適用] を選択**します**。 フィルターをクリアするには、**[フィルターのクリア]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定の Teams メッセージを検索します。 ワイルドカードはサポートされていません。

特定の検疫された Teams メッセージを見つけたら、メッセージを選択して詳細を表示し、それに対してアクションを実行します (メッセージの表示、リリース、ダウンロード、削除など)。

##### 検疫されたメッセージの詳細をMicrosoft Teamsで表示する

[**Teams メッセージ**] タブで、[チェック] ボックス以外の行内の任意の場所をクリックして、検疫されたメッセージを選択します。

表示される詳細ポップアップでは、次の情報を使用できます。

- **[検疫の詳細**] セクション: 検疫の理由、有効期限、検疫ポリシーの種類、その他の情報が含まれます。
    - **Expires**
    - **受信時間**
    - **検疫の理由**
    - **リリース状態**
    - **ポリシーの種類**
- **[メッセージの詳細**] セクション: 送信されたメッセージの日付と時刻、送信者アドレス、Teams メッセージ ID、受信者の一覧が含まれます。
    - **[送信者のアドレス]**
    - **受信時間**
    - **受信者**
    - **Teams メッセージ ID**

メッセージに対してアクションを実行するには、Microsoft Teamsの検疫済みメッセージに対するアクションの実行を参照してください。

#### Microsoft Teamsで検疫されたメッセージに対してアクションを実行する

[**Teams メッセージ**] タブで、最初の列の横にある [チェック] ボックスを選択して、検疫されたメッセージを選択します。 次のオプションを利用できます。

- **リリースの要求**: 検疫からメッセージを解放するように要求できます。 お客様の組織の管理者がリリースを承認する必要があります。
- **削除**: 検疫されたメッセージの一覧からメッセージを削除するように要求できます。
- **プレビュー メッセージ**: 選択したメッセージの詳細を表示できます。

メッセージを解放または手動で削除しない場合、[ **有効期限]** 列に表示されている日付の後に、メッセージが検疫から自動的に削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-faq"} -->
## 検疫済みメッセージに関する FAQ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-faq
- Service: defender-office-365
- Article date: 2026-07-17
- Summary: 管理者は、Microsoft 365 で検疫されたメッセージに関してよく寄せられる質問と回答を表示できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

**適用対象**

- [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)
- [Microsoft Defender for Office 365 プラン 1 およびプラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

この記事では、クラウド メールボックスを使用した Microsoft 365 組織の検疫済みメール メッセージに関するよく寄せられる質問 (FAQ) と回答を示します。

注:

中国の 21Vianet が運営する Microsoft 365 では、検疫は現在、Microsoft Defender ポータルでは使用できません。 検疫は、従来の Exchange 管理センター (クラシック EAC) でのみ使用できます。

スパム対策保護に関する質問と回答については、「 [よく寄せられる質問: スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq)」を参照してください。

マルウェア対策保護に関する質問と回答については、「 [よく寄せられる質問: マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-faq)」を参照してください。

なりすまし対策保護に関する質問と回答については、「 [なりすまし対策保護に関する FAQ](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-faq)」を参照してください。

### マルウェアが原因で隔離されたメッセージを管理するにはどうすればよいですか?

既定では、管理者のみがマルウェアに対して検疫されたメッセージを管理できます。 詳細については、「 [検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。

ただし、管理者は *検疫ポリシー* を作成し、ユーザーに対してより多くの機能を定義するマルウェア対策ポリシーに適用できます。 詳細については、「 [検疫ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

検疫ポリシーの構成方法に関係なく、受信者はマルウェアとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、マルウェアとして検疫されたメッセージのリリースのみを *要求* できます。

### スパムを隔離するにはどうすればよいですか?

既定では、スパムまたは一括として分類されたメッセージは、次のスパム対策ポリシーによって配信され、迷惑メール Email フォルダーに移動されます。

- 既定のスパム対策ポリシー。
- カスタムスパム対策ポリシー。
- 標準のプリセット セキュリティ ポリシー。

管理者は、既定のスパム対策ポリシーまたはカスタムスパム対策ポリシーを構成して、代わりにスパムまたは一括メール メッセージを検疫できます。 詳細については、「[スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

厳密な事前設定されたセキュリティ ポリシーは、スパムまたは一括として分類されたメッセージを検疫します。

詳細については、次の記事を参照してください。

- [スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)
- [事前設定されたセキュリティ ポリシーのプロファイル](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)

### ユーザーに検疫へのアクセス権を付与操作方法?

検疫で自分のメッセージにアクセスするには、ユーザーに有効なアカウントが必要です。

検疫ポリシーでは、ユーザーが検疫されたメッセージにアクセスできるかどうかと、それらのメッセージに対して実行できる操作を決定します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

検疫ポリシーでユーザーがメッセージのリリースを要求する必要がある場合、または管理者がメッセージをリリースする必要がある場合、管理者は、メッセージをユーザーが使用できるようにする前に [、リリース要求を承認](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#approve-or-deny-release-requests-from-users-for-quarantined-email) するか [、メッセージを解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#release-quarantined-email) する必要があります。

[事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシーで検疫ポリシーをカスタマイズすることはできません。

### エンド ユーザーが検疫でアクセスできるメッセージは何ですか?

検疫ポリシーは、メッセージが検疫された理由に基づいて、検疫されたメッセージにユーザーがアクセスできるかどうかを定義します。

検疫されたメッセージへの既定のアクセスについては、「検疫されたメッセージを[ユーザーとして検索して解放する」](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表を参照してください。

次のシナリオでは、検疫ポリシーの構成方法に関係なく、受信者は検疫されたメッセージを解放できません。

- マルウェア対策ポリシーによってマルウェアとして検疫されたメッセージ。
- 安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫されたメッセージ。
- スパム対策ポリシーによって高信頼フィッシングとして検疫されたメッセージ。

検疫ポリシーで受信者がメッセージを解放できる場合、これらの検疫されたメッセージのリリースのみを *要求* できます。

### 検疫されたメッセージにユーザーがアクセスできないようにするにはどうすればよいですか?

AdminOnlyAccessPolicy という名前の既定の検疫ポリシーは、検疫されたメッセージに対するユーザーの操作を防ぎます。 既定では、この検疫ポリシーは、マルウェアまたは高信頼フィッシングとして検疫されたメッセージに使用されます。 [メッセージの検疫をサポートする保護機能](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)のカスタム脅威ポリシーまたは既定の脅威ポリシーでは、管理者は、使用する検疫ポリシーとして AdminOnlyAccessPolicy を指定できます。

エンド ユーザーが  にある https://security.microsoft.com/quarantine ページを表示したりアクセスしたりできないようにすることはできません。

### メッセージが隔離された理由を確認するにはどうすればよいですか?

**検疫の理由**列は、にある Defender ポータルの**[検疫]**ページのhttps://security.microsoft.com/quarantine?viewid=Emailタブで使用できます。 一般的な理由としては、 **トランスポートルール**、 **バルク**、 **スパム**、 **マルウェア**、 **フィッシング**、 **高信頼度フィッシング**、 **パスワード保護されたアイテム**、 **または管理者操作によるファイルタイプのブロック**などがあります。 詳細については、「 [検疫済みメールを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#view-quarantined-email)」を参照してください。

### メッセージが隔離領域から見つかりません。 彼らに何が起こったのですか?

このことについてサポート チケットを開く前に、「 [検疫されたメッセージを削除したユーザーを検索](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#find-who-deleted-a-quarantined-message)する」を参照してください。

検疫されたメッセージも期限切れになり、メッセージが検疫された理由に応じて最終的に検疫から削除されます。 詳細については、「 [検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)」を参照してください。

[マルウェア対策ポリシーの一般的な添付ファイル フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)は、指定されたファイル拡張子を持つメッセージの添付ファイルを識別します (true 型の照合を使用できます)。 既定のマルウェア対策ポリシーおよびStandardおよび厳密な事前設定されたセキュリティ ポリシーでこれらの検出に対する既定のアクションは、配信不能レポート (NDR またはバウンス メッセージとも呼ばれます) 内のメッセージを拒否することです。 リリースされたメッセージに指定された添付ファイルの種類のいずれかが含まれている場合、メッセージが NDR 内の送信者に返された可能性があります。

検疫からメッセージの有効期限が切れると、回復できません。

既定では、ブロックされた送信者からのメッセージは検疫のビューから非表示になります (検疫は[ **ブロックされた送信者を表示しない**] でフィルター処理されます)。 すべての送信者からのメッセージを表示するには、[ **フィルター** ] を選択し、[ **すべての送信者を表示**] を選択します。

前の提案が適用されない場合は、影響を受けるメッセージから 7 日以内にサポート ケースを開き、問題を解決する可能性を高めます。

ヒント

送信者がブロックされ **、[ブロックされた送信者を表示しない** ] が選択されている場合 (既定値)、それらの送信者からのメッセージは **[検疫** ] ページに表示され、[ **送信者アドレスの上書き理由** ] 値が **[なし**] の場合に検疫通知に含まれます。 この動作は、送信者アドレスのオーバーライド以外の理由でメッセージがブロックされたために発生します。 詳細については、「 [迷惑メール設定の制限](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#limits-for-junk-email-settings)」を参照してください。

### メッセージは検疫から解放されましたが、元の受信者はそれを見つけることができません。 メッセージに何が起こったのかを判断するにはどうすればよいですか?

- Microsoft 以外のウイルス対策ソリューション、セキュリティ サービス、または送信コネクタでは、検疫から解放されたメッセージに対して次の問題が発生する可能性があります。

    - メッセージは、解放された後に検疫されます。
    - 受信者の受信トレイに到達する前に、リリースされたメッセージからコンテンツが削除されます。
    - リリースされたメッセージが受信者の受信トレイに届くことはありません。

    これらの問題に関するサポート チケットを開く前に、Microsoft 以外のフィルター処理を使用していないことを確認します。

    Microsoft 以外のフィルターによってメッセージがユーザーの受信トレイに到達できず、最初のリリース試行が機能しなかった場合、管理者は [PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/release-quarantinemessage)の [Release-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) コマンドレットを *Force* スイッチで使用してメッセージを解放できます。

    **[強制**] スイッチを使用した *Release-QuarantineMessage* が機能しない場合、管理者は、Microsoft 以外のサービスによるフィルター処理がオフになった後に、別のメールボックスにメッセージを解放する必要があります。 強制リリースを行うと、メッセージが複数回リリースされる可能性があります。

    複数のメッセージをすべての受信者に一括でリリースしようとして、いずれかのメッセージで受信者レベルのメッセージの削除が行われた場合、エラーが発生します。 管理者は、検疫からの削除が行われていない受信者にのみ、その特定のメッセージをリリースする必要があります。
- 受信トレイ ルール ([Outlook でユーザーによって作成された](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59)、または Exchange Online PowerShell で **\*-InboxRule** コマンドレットを使用して管理者によって作成されたもの) は、受信トレイ内のメッセージを移動または削除できます。
- メッセージを検疫した一部のメール フロー ルールでは、解放されたメッセージが再度検疫される可能性があります。
- リリースされた検疫メッセージを onpremises 受信者にルーティングすると、スパム対策ヘッダーが失われる可能性があることを管理者に通知します。これにより、メッセージはリリース後に再び検疫されます。

管理者は [、メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal) を使用して、リリースされたメッセージが受信者の受信トレイに配信されたかどうかを判断できます。

### メッセージは検疫から予期せず解放されます。 これが生じているのはなぜですか?

Microsoft 以外のウイルス対策ソリューションまたはセキュリティ サービスは、 [検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)のアクション ボタンをランダムに選択できます。

この問題に関するサポート チケットを開く前に、Microsoft 以外のフィルター処理を使用していないことを確認します。

隔離されたメッセージのうち、解放されたものについては、**状態**の値が**リリースみ**となり、**隔離**ページで**リリース者**のプロパティを確認できます。

管理者は、監査ログを使用して、検疫からメッセージをリリースしたユーザーを確認することもできます。 **アクティビティ - フレンドリー名**で、**隔離解除メッセージ**を使用してください。 関連する手順については、「 [検疫済みメッセージを削除したユーザーを検索する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#find-who-deleted-a-quarantined-message)」を参照してください。

### 一度に複数の検疫メッセージを解放または報告できますか。

Microsoft Defender ポータルでは、一度に最大 100 個のメッセージを選択して解放できます。

管理者は、Exchange Online PowerShell の [Get-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinemessage) コマンドレットと [Release-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/release-quarantinemessage) コマンドレットを使用して、検疫されたメッセージを一括で検索して解放したり、誤検知を一括で報告したりできます。

**[検疫]** ページで使用できる一括アクションについては、「[検疫された複数のメール メッセージに対するアクションの実行](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#take-action-on-multiple-quarantined-email-messages)」を参照してください。

Defender for Office 365 プラン 2 では、エクスプローラー (脅威エクスプローラー) を使用して、大規模な一括リリース操作 (最大 200,000 メッセージ) を実行できます。

### 隔離されたメッセージを検索する場合にワイルドカードはサポートされますか。 特定のドメインの隔離されたメッセージを検索できますか。

ワイルドカードは、Microsoft Defender ポータルと powerShell Exchange Onlineの両方でサポートされています。 たとえば、送信者アドレスまたは受信者アドレス フィルターとして `*@contoso.com` を使用して、検疫されたメッセージを検索できます。

一括検索とリリースを行うには、次の PowerShell コードを NotePad にコピーし、ファイルを .ps1 として、見つけやすい場所 (たとえば、C:\Data\QuarantineRelease.ps1) に保存します。

次に、[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)に接続した後、次のコマンドを実行してスクリプトを実行します。

```powershell
& C:\Data\QuarantineRelease.ps1
```

スクリプトは次のアクションを実行します。

- fabrikam ドメイン内のすべての送信者からスパムとして検疫された未リリースのメッセージを検索します。 結果の最大数は 50,000 (1000 件の結果の 50 ページ) です。
- 結果を CSV ファイルに保存します。
- 一致する検疫済みメッセージを元のすべての受信者にリリースします。

```powershell
$Page = 1
$List = $null

Do
{
Write-Host "Getting Page " $Page

$List = (Get-QuarantineMessage -Type Spam -PageSize 1000 -Page $Page | where {$_.Released -like "False" -and $_.SenderAddress -like "*fabrikam.com"})
Write-Host "                     " $List.count " rows in this page match"
Write-Host "                                                             Exporting list to appended CSV for logging"
$List | Export-Csv -Path "C:\Data\Quarantined Message Matches.csv" -Append -NoTypeInformation

Write-Host "Releasing page " $Page
$List | foreach {Release-QuarantineMessage -Identity $_.Identity -ReleaseToAll}

$Page = $Page + 1

} Until ($Page -eq 50)
```

メッセージをリリースした後は、もう一度解放することはできません。

### 操作方法検疫されたメッセージについてエンド ユーザーに通知しますか? 検疫通知はどのくらいの頻度で送信されますか?

関連付けられている[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)で[検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)が有効になっている場合は、検疫通知を 4 時間ごと、毎日、または毎週送信するように構成できます。 詳細については、「 [すべての検疫通知をカスタマイズする](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#customize-all-quarantine-notifications)」を参照してください。

ヒント

利用可能な最も高速で最も頻繁な通知スケジュールは、4 時間ごとに行われます。

4 時間おきに選択し、最後の通知生成 *直後* にメッセージが検疫された場合、受信者は 4 時間以上後に検疫通知 *を* 受け取ります。

0 時間自動消去 (ZAP) によって検疫されたメッセージの場合、メッセージがメールボックスに配信されたときではなく、メッセージが検疫された時刻に基づいて検疫通知が生成されます。

内部（組織内）メッセージに対する隔離通知は、隔離ポリシーでのみ設定することもできます。

### 検疫されたメッセージに関する通知をユーザーが受信しないのはなぜですか?

まず、 [メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal) を使用して、受信者が検疫通知を受け取らなかったことを確認します。

- **送信者**: `Quarantine@messaging.microsoft.com` または [カスタム送信者アドレス](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#configure-global-quarantine-notification-settings-in-the-microsoft-defender-portal)。
- **受信者**: 受信者のメール アドレス。

検疫通知が送信されなかったことを確認したら、次のガイダンスに進みます。

[サポートされている検疫アクション](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)に対して定義されている検疫ポリシーで通知が有効になっていない場合、検疫通知は送信されません。

詳細については、「 [検疫ポリシーの構造」の最後の](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy) 表と、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365) 」の個々の機能テーブルを参照して、検疫通知が有効になっている既定の検疫ポリシーを確認してください。

また、 [事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシー内の個々の脅威ポリシーは、常にカスタム脅威ポリシー *の前に* 適用されます。 Standardまたは Strict の事前設定されたセキュリティ ポリシーで定義されたユーザーは、検疫ポリシーをカスタマイズして検疫通知を有効にするようにカスタマイズされた脅威ポリシーを取得することはありません。 詳細については、「 [事前設定されたセキュリティ ポリシーのポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#policy-settings-in-preset-security-policies)」を参照してください。

検疫通知は、Exchange メール フロー ルール (トランスポート ルール) またはデータ損失防止 (DLP) によって検疫されたメッセージに対して有効になっていません。 これらのメッセージには、AdminOnly 検疫ポリシーがあります。 DefaultFullAccess 検疫ポリシーを使用したメッセージに対しても、検疫通知は生成されません。

### カスタム ロゴを追加するために、隔離通知をカスタマイズするにはどうすればよいですか?

[「すべての検疫通知をカスタマイズする」を](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#customize-all-quarantine-notifications)参照してください。

### 管理者が検疫からメッセージをダウンロードまたは解放するために必要なアクセス許可は何ですか?

アクセス許可エントリについては [、こちらを参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#what-do-you-need-to-know-before-you-begin)。

注:

現時点では、Azure Privileged Identity Managementを介して割り当てられたロールは検疫ではサポートされていません。 PIM の詳細については、[Privileged Identity Management (PIM) と、Office 365のMicrosoft Defenderで使用する理由](https://learn.microsoft.com/ja-jp/defender-office-365/pim-in-mdo-configure)に関するページを参照してください。

[Exchange Onlineアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo)を使用して検疫されたメッセージを管理する機能は、MC447339ごとに 2023 年 2 月に終了しました。

他の組織のゲスト管理者は、検疫されたメッセージを管理できません。 管理者は、受信者と同じorganizationに存在する必要があります。

### 特定の言語のカスタム検疫通知を作成しましたが、ユーザーには表示されません。 何が起こっているのでしょうか?

アカウント/メールボックスの言語がカスタム検疫通知の言語と一致する場合にのみ、別の言語のカスタム検疫通知がユーザーに表示されます。

### 検疫されたMicrosoft Teamsメッセージをプレビューできません。 何が起こっているのでしょうか?

ユーザーが Teams クライアントからメッセージを削除した場合、メッセージは削除されるため、削除されたメッセージの検疫ではプレビューを使用できません。

### 検疫通知または \*\*検疫ページ\*\* に [送信者のブロック] ボタンが表示されません。 [検疫] ページに [リリースの承認] ボタンも表示されません。 何が起こっているのでしょうか?

検疫されたメッセージでは、送信者の**ブロック**は既定で無効になっています。

エンド ユーザーの場合、管理者は **[送信者のブロック** ] アクションを含むカスタム検疫ポリシーを作成して割り当てることができます。 詳細については、「[検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)」を参照してください。

管理者は、既定の値 [**すべてのユーザー**] ではなく [**受信者**&gt;**Only me** で検疫結果をフィルター処理する場合にのみ**送信者をブロック**する] を表示します。

**承認リリース** は廃止され、 **Release に含まれるようになりました**。

### 検疫通知または \*\*検疫\*\* ページの \*\*送信者のブロック\*\* ボタンが機能していないようです。 何が起こっているのでしょうか?

[ **送信者のブロック]** アクションは、パブリック フォルダーでは実行できません。

Exchange のパブリック フォルダーには、個々のメールボックスのような迷惑メール構成設定はありません。 `Set-MailboxJunkEmailConfiguration` コマンドレットは、パブリック フォルダーではなくメールボックスの迷惑メール設定を構成します。

### \*\*Filter\*\* と \*\*Search\*\* が機能しません。 何が起こっているのでしょうか?

[ **検索** ] ボックスは、検疫で表示される結果に適用されます。 既定では、リストの一番下まで下にスクロールするまで、最初の 100 個のエントリのみが表示され、より多くの結果が読み込まれます。

インターネット メッセージ ID で検疫されたメッセージをフィルター処理するには、PowerShell でも、値に山かっこ (`<>`) を含める必要があります。

### 隔離解除されたメッセージが、引き続き Quarantine に表示されます。 何が起こっているのでしょうか?

リリースされたメッセージは、次の場合まで、**Status** の値が **Released** のまま検疫内に表示されます:

- [検疫の保持期間](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)が期限切れになり、メッセージが自動的に削除されます。

    または
- メッセージは検疫から手動で削除されます。

### リリース要求アラートが生成されていません。 何が起こっているのでしょうか?

監査ログを有効にする必要があります (既定ではオンになっています)。 詳細については、「[監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

### 重複または複数の検疫通知が同じユーザーに送信されます。

[PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-organizationconfig#-sendfromaliasenabled) の **Set-OrganizationConfig** Exchange Online コマンドレットの [SendFromAliasEnabled パラメーター](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)が$true値に設定されている場合、複数または重複する検疫通知が同じユーザーに送信されます。

### 検疫済みメッセージのすべての受信者が表示されるわけではありません。 何が起こっているのでしょうか?

管理者は、 [プレビュー メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#preview-email-from-quarantine) または [メッセージ ヘッダーの表示](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#view-email-message-headers) を使用して、受信者の完全な一覧を表示できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-policies"} -->
## Office 365のMicrosoft Defenderの検疫ポリシー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies
- Service: defender-office-365
- Article date: 2026-08-31
- Summary: 検疫ポリシーを作成して割り当てて、検疫されたメッセージに対してユーザーが実行できる操作を制御し、検疫通知を構成する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、 *検疫ポリシーを* 使用すると、管理者は検疫されたメッセージのユーザー エクスペリエンスを定義できます。

- メッセージが検疫された理由に基づいて、ユーザーが自分の検疫されたメッセージ (受信者であるメッセージ) に対して実行できる操作。
- ユーザーが検疫通知を介して検疫されたメッセージに関する定期的な (4 時間ごと、毎日、または毎週) [通知を](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)受け取るかどうか。

従来、ユーザーは、メッセージが検疫された理由に基づいて、検疫されたメッセージに対する対話機能のレベルを許可または拒否していました。 たとえば、ユーザーはスパムまたは一括で検疫されたメッセージを表示および解放できますが、信頼度の高いフィッシングやマルウェアとして検疫されたメッセージを表示または解放することはできません。

既定の検疫ポリシーでは、これらの履歴ユーザー機能が適用され、メッセージを検疫する サポートされている保護機能 で自動的に割り当てられます。

検疫ポリシー、既定の検疫ポリシー、および個々のアクセス許可の要素の詳細については、「 付録」を参照してください。

特定の機能の検疫済みメッセージの既定のユーザー機能 (検疫通知の欠如など) が気に入らない場合は、この記事で説明するようにカスタム検疫ポリシーを作成して使用できます。

検疫ポリシーは、Microsoft Defender ポータルまたは [powerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で作成して割り当てます。

### 開始する前に

- 中国の 21Vianet が運営する Microsoft 365 では、検疫は現在、Microsoft Defender ポータルでは使用できません。 検疫は、従来の Exchange 管理センター (クラシック EAC) でのみ使用できます。
- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **検疫ポリシー** ページに直接移動するには、https://security.microsoft.com/quarantinePolicies を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- サポートされている保護機能に割り当てられている検疫ポリシーを変更した場合、変更を行った *後* の検疫済みメッセージに影響します。 新しい検疫ポリシーの割り当ては、変更を行う前に検疫されたメッセージには影響しません。
- スパム対策ポリシー **の [この数日間スパムを検疫に保持** する (*QuarantineRetentionPeriod*)] 設定は、検疫されたメッセージの保持期間を制御します。 この保持期間は、スパム対策とフィッシング対策保護によって検疫されたメッセージに適用されます。 詳細については、「 [検疫の保持」](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)の表を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統一されたロール ベースのアクセス制御 (RBAC)（Email & collaboration の Defender for Office 365 と Exchange Online permissions の両方の切り替えが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません）：承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)、または セキュリティ運用/セキュリティ データ/メールとコラボレーションの検疫 (管理)。
    - [Microsoft Defender ポータルでの電子メールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions): **検疫管理者**、**セキュリティ管理者**、または **組織の管理** ロール グループのメンバーであること。
    - [Microsoft Entraのアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **Microsoft Entraグローバル管理者**ロール^\*^または**セキュリティ管理者**ロールのメンバーシップは、Microsoft 365 の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- 検疫されたメッセージに対して管理者またはユーザーが実行したすべてのアクションが監査されます。 監査された検疫イベントの詳細については、「[Office 365 Management API の検疫スキーマ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#quarantine-schema)」を参照してください。

### 手順 1: Microsoft Defender ポータルで検疫ポリシーを作成する

1. Microsoft Defender ポータルの https://security.microsoft.com で、**メールとコラボレーション**&gt;**ポリシーとルール**&gt;**脅威ポリシー**&gt;**検疫ポリシー** に移動し、**ルール** セクションを開きます。 または、[ **検疫ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/quarantinePoliciesを使用します。

    [Image: Microsoft Defender ポータルの [検疫ポリシー] ページのスクリーンショット。]
2. [ **検疫ポリシー** ] ページで、[ **カスタム ポリシーの追加** ] を選択して、新しい検疫ポリシー ウィザードを開始します。
3. [**ポリシー名**] ページで、[**ポリシー名**] ボックスに簡単で一意の名前を入力します。 ポリシー名は、今後の手順のドロップダウン リストで選択できます。

    **[ポリシー名]** ページが終了したら、**[次へ]** を選択します。
4. [**受信者メッセージ アクセス**] ページで、次のいずれかの値を選択します:

    - **制限付きアクセス**: このアクセス許可グループに含まれる個々のアクセス許可については、「 付録 」セクションを参照してください。 基本的に、ユーザーは管理者の承認なしに検疫から解放する以外は、検疫されたメッセージに対して何でも実行できます。
    - **特定のアクセスを設定する (詳細設定)**: この値を使用して、カスタム アクセス許可を指定します。 表示される次の設定を構成します:

        - **リリース アクションの基本設定を選択**する: ドロップダウン リストから次のいずれかの値を選択します。
            - 空白: ユーザーは、自分のメッセージを隔離から解除したり、解除を要求したりすることはできません。 既定値。
            - **受信者がメッセージの隔離解除を要求できるようにする**
            - **受信者が検疫からメッセージを解放することを許可する**
        - **受信者が検疫済みメッセージに対して実行できる追加のアクションを選択する**: 次の値の一部、すべてを選択するか、どれも選択しません:
            - **削除**
            - **プレビュー**
            - **差出人をブロックする**
            - **送信者を許可する**

    これらのアクセス許可と、検疫されたメッセージおよび検疫通知に対するそれらの影響については、「 検疫ポリシーのアクセス許可の詳細」を参照してください。

    **[受信者メッセージ アクセス**] ページが完了したら、[**次へ**] を選択します。
5. [ **検疫通知** ] ページで、[ **有効にする** ] を選択して検疫通知を有効にし、次のいずれかの値を選択します。

    - **ブロックされた送信者アドレスからの検疫済みメッセージを含める**
    - **ブロックされた送信者アドレスからの検疫済みメッセージを含めない**

    ヒント

    [ **ブロックされた送信者アドレスからの検疫済みメッセージを含めない**] を選択した場合、受信拒否または一括検出によって検疫されたメッセージの受信者には通知されません。 受信者は、他の理由で検疫されたメッセージについて通知されます。

    **[アクセス許可なし**] の検疫通知を有効にした場合 ([**受信者のメッセージ アクセス**] ページで、[**特定のアクセスの設定 (詳細設定)]**&gt; [**リリース アクションの設定を選択**&gt;空白] を選択した場合、ユーザーは検疫でメッセージを表示できますが、メッセージに対して使用可能なアクションは [メッセージ ヘッダーの表示](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-email-message-headers)のみです。

    **[検疫通知**] ページが完了したら、[**次へ**] を選択します。
6. [ **ポリシーの確認** ] ページで、選択内容を確認できます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    [ **ポリシーの確認** ] ページが完了したら、[ **送信**] を選択し、確認ページで **[完了** ] を選択します。
7. 表示される確認ページで、リンクを使用して検疫されたメッセージを確認したり、Defender ポータルの **[スパム対策ポリシー** ] ページに移動したりできます。

    ページが終了したら、[完了] を選択 **します**。

**[検疫ポリシー**] ページに戻ると、作成したポリシーが一覧表示されます。 検疫ポリシーをサポートされている保護機能に割り当てる準備ができました。

#### PowerShell で検疫ポリシーを作成する

ヒント

PowerShell の検疫ポリシーの PermissionToAllowSender アクセス許可は使用されません。

PowerShell を使用して検疫ポリシーを作成する場合は、[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) に接続します。 次のコマンドを使用して、組み合わせたエンドユーザーのアクセス許可の値と検疫通知を有効にするかどうかを指定して、カスタム検疫ポリシーを作成します。

```powershell
New-QuarantinePolicy -Name "<UniqueName>" -EndUserQuarantinePermissionsValue <0 to 236> [-EsnEnabled $true]
```

- 値が  である `$true` パラメーターは、検疫通知を有効にします。 検疫通知は既定でオフになっています (既定値は `$false`)。
- *EndUserQuarantinePermissionsValue* パラメーターは、バイナリ値から変換された 10 進値を使用します。 バイナリ値は、特定の順序で使用可能なエンド ユーザー検疫アクセス許可に対応します。 各アクセス許可で、値 1 は True、値 0 は False となります。

    個々のアクセス許可に必要な順序と値を次の表に示します:

    | 許可 | 10進数値 | バイナリ値 |
    | --- | --- | --- |
    | PermissionToViewHeader¹ | 128 | 10000000 |
    | ダウンロードの権限² | 64 | 01000000 |
    | 送信者を許可する権限 | 32 | 00100000 |
    | 送信者をブロックする権限 | 16 | 00010000 |
    | PermissionToRequestRelease³ | 8 | 00001000 |
    | PermissionToRelease³ | 4 | 00000100 |
    | プレビュー権限 | 2 | 00000010 |
    | PermissionToDelete | 1 | 00000001 |

    ¹ このアクセス許可の値 0 は、検疫の **View メッセージ ヘッダー** アクションを非表示にしません。 検疫中のユーザーにメッセージが表示される場合、アクションは常にメッセージに対して使用できます。

    ² このアクセス許可は使用されません (値 0 または 1 は何も行いません)。

    ² これらのアクセス許可の値の両方を 1 に設定しないでください。 1 つの値を 1 に設定し、もう一方の値を 0 に設定するか、両方の値を 0 に設定します。

    制限付きアクセス許可の場合、必要な値は次のとおりです:

    | 許可 | 制限付きアクセス |
    | --- | --- |
    | PermissionToViewHeader | 0 |
    | ダウンロードの許可 | 0 |
    | 送信者を許可する権限 | 1 |
    | 送信者をブロックする権限 | 0 |
    | リリース要求の権限 | 1 |
    | リリース許可 | 0 |
    | プレビュー権限 | 1 |
    | PermissionToDelete | 1 |
    | バイナリ値 | 00101011 |
    | 使用する10進数の値 | 43 |
- *EndUserQuarantinePermissionsValue* パラメーターの値が 0 の場合 (すべてのアクセス許可がオフになっている場合は`$true`)、*ESNEnabled* パラメーターを  値に設定すると、受信者は検疫でメッセージを表示できますが、メッセージに対して使用可能なアクションは [View メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-email-message-headers)のみです。

この例では、制限付きアクセス許可セット (10 進値 43) を割り当て、検疫通知を有効にする **LimitedAccess** という名前の検疫ポリシーを作成します。

```powershell
New-QuarantinePolicy -Name LimitedAccess -EndUserQuarantinePermissionsValue 43 -EsnEnabled $true
```

カスタムアクセス許可の場合は、前の表を使用して、必要なアクセス許可に対応するバイナリ値を取得します。 バイナリ値を 10 進値に変換し、 *EndUserQuarantinePermissionsValue* パラメーターに 10 進値を使用します。

ヒント

**EndUserQuarantinePermissionsValue** に相当する *10 進*値を使用します。 未加工のバイナリ値は使用しないでください。

構文とパラメーターの詳細については、「[New-QuarantinePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-quarantinepolicy)」を参照してください。

### 手順 2: サポートされている機能に検疫ポリシーを割り当てる

メール メッセージを検疫するサポートされている保護機能では、割り当てられた検疫ポリシーによって、検疫されたメッセージに対してユーザーが実行できる操作と、検疫通知を有効にするかどうかを定義します。 メッセージを検疫する保護機能と、メッセージが検疫ポリシーをサポートしているかどうかを次の表に示します。

| 特徴 | 検疫ポリシーがサポートされていますか? |
| --- | --- |
| **[スパム対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)の判定** |  |
| スパム (*SpamAction*) | はい (*SpamQuarantineTag*) |
| 高信頼度スパム (*HighConfidenceSpamAction*) | はい (*HighConfidenceSpamQuarantineTag*) |
| フィッシング (*PhishSpamAction*) | はい (*PhishQuarantineTag*) |
| 高確度のフィッシング (*HighConfidencePhishAction*) | はい (*HighConfidencePhishQuarantineTag*) |
| バルク (*BulkSpamAction*) | はい (*BulkQuarantineTag*) |
| **[フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about)の判定** |  |
| なりすまし (*AuthenticationFailAction*) | はい (*SpoofQuarantineTag*) |
| ユーザー偽装 (*TargetedUserProtectionAction*) | はい (*TargetedUserQuarantineTag*) |
| ドメイン偽装 (*TargetedDomainProtectionAction*) | はい (*TargetedDomainQuarantineTag*) |
| メールボックス インテリジェンスのなりすまし (*MailboxIntelligenceProtectionAction*) | はい (*MailboxIntelligenceQuarantineTag*) |
| **[マルウェア対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)** | はい (*QuarantineTag*) |
| **[安全な添付ファイルの保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)** |  |
| Safe Attachments ポリシー (*有効化* および *アクション*) によってマルウェアまたはフィッシングとして検疫された添付ファイルを含むメール メッセージ | はい (*QuarantineTag*) |
| [SharePoint、OneDrive、Microsoft Teams 向けの Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) によってマルウェアまたはフィッシングとして隔離されたファイル | 不要 |
| **"ホストされている検疫にメッセージを配信する" ([検疫](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules)) アクションを含む *Exchange メール フロー ルール* (トランスポート ルールとも呼ばれます)** | 不要 |

各保護機能で使用される既定の検疫ポリシーについては、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の関連テーブルで説明されています。

既定の検疫ポリシー、事前設定されたアクセス許可グループ、およびアクセス許可については、この記事の最後にある 「付録 」セクションで説明します。

この手順の残りの部分では、サポートされているフィルター判定に検疫ポリシーを割り当てる方法について説明します。

### Microsoft Defender ポータルでサポートされているポリシーで検疫ポリシーを割り当てる

注:

次のシナリオでは、検疫ポリシーの構成方法に関係なく、ユーザーは独自の検疫済みメッセージを解放できません。

- マルウェア対策ポリシーによってマルウェアとして検疫されたメッセージ。
- 安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫されたメッセージ。
- スパム対策ポリシーによって高信頼フィッシングとして検疫されたメッセージ。

ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

#### スパム対策ポリシー

スパム対策ポリシーで検疫ポリシーを割り当てるには、次の手順を実行します。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Anti-spam** に移動します。 または、[ **スパム対策ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/antispamを使用します。
2. [ **スパム対策ポリシー** ] ページで、次のいずれかの方法を使用します。

    - 名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、既存の**受信**スパム対策ポリシーを選択します。 開いたポリシーの詳細ポップアップで、[ **アクション]** セクションに移動し、[アクションの **編集**] を選択します。
    - [ポリシーの**作成**] を選択し、ドロップダウン リストから [**受信**] を選択して新しいスパム対策ポリシー ウィザードを開始し、[**アクション]** ページに移動します。
3. [ **アクション** ] ページまたはポップアップで、[ **検疫メッセージ** ] アクションが選択されているすべての評決にも、[ **検疫ポリシーの選択** ] ボックスが表示され、検疫ポリシーを選択できます。

    スパム対策ポリシーの作成中に、スパム フィルター判定のアクションを *[検疫] メッセージ*に**変更**した場合、[**検疫ポリシーの選択**] ボックスは既定で空白になります。 空白の値は、その判定の既定の検疫ポリシーが使用されることを意味します。 後でスパム対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。 既定の検疫ポリシーは、 サポートされている機能の表に一覧表示されます。

    [Image: スパム対策ポリシーにおける隔離ポリシーの選択項目。]

スパム対策ポリシーを作成および変更するための完全な手順については、「 [スパム対策ポリシーの構成」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)を参照してください。

##### PowerShell のスパム対策ポリシー

[Exchange Online PowerShell を](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)使用してスパム対策ポリシーで検疫ポリシーを割り当てる場合は、次の構文を使用してスパム対策ポリシーを作成または更新し、スパム、フィッシング、一括判定アクションにカスタム検疫ポリシーを割り当てます。

```powershell
<New-HostedContentFilterPolicy -Name "<Unique name>" | Set-HostedContentFilterPolicy -Identity "<Policy name>"> [-SpamAction Quarantine] [-SpamQuarantineTag <QuarantineTagName>] [-HighConfidenceSpamAction Quarantine] [-HighConfidenceSpamQuarantineTag <QuarantineTagName>] [-PhishSpamAction Quarantine] [-PhishQuarantineTag <QuarantineTagName>] [-HighConfidencePhishQuarantineTag <QuarantineTagName>] [-BulkSpamAction Quarantine] [-BulkQuarantineTag <QuarantineTagName>] ...
```

- 検疫ポリシーは、メッセージが検疫される場合にのみ重要です。 *HighConfidencePhishAction* パラメーターの既定値は検疫であるため、PowerShell で新しいスパム フィルター ポリシーを作成するときに、その *\*Action* パラメーターを使用する必要はありません。 既定では、新しいスパム フィルター ポリシー内の他のすべての *\*アクション* パラメーターは、値 [検疫] に設定されません。

    既存のスパム対策ポリシーで検疫アクションと割り当てられた検疫ポリシーを確認するには、次のコマンドを実行します。

    ```powershell
    Get-HostedContentFilterPolicy | Format-List Name,SpamAction,SpamQuarantineTag,HighConfidenceSpamAction,HighConfidenceSpamQuarantineTag,PhishSpamAction,PhishQuarantineTag,HighConfidencePhishAction,HighConfidencePhishQuarantineTag,BulkSpamAction,BulkQuarantineTag
    ```
- スパム フィルター判定の検疫ポリシーを指定せずにスパム対策ポリシーを作成した場合、その判定の既定の検疫ポリシーが使用されます。 Standardと Strict の既定のアクション値と推奨されるアクション値については、「[スパム対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-spam-policy-settings)」を参照してください。

    別の検疫ポリシーを指定して、検疫通知を有効にするか、その特定のスパム フィルター判定に対して検疫されたメッセージの既定のエンド ユーザー機能を変更します。

    ユーザーは、検疫ポリシーの構成方法に関係なく、スパム対策ポリシーによって高信頼フィッシングとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。
- PowerShell の新しいスパム対策ポリシーには、 **New-HostedContentFilterPolicy** コマンドレット (設定) を使用したスパム フィルター ポリシーと、 **New-HostedContentFilterRule** コマンドレット (受信者フィルター) を使用した排他的なスパム フィルター規則が必要です。 手順については、「[PowerShell を使用してスパム対策ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure#use-powershell-to-create-anti-spam-policies)」を参照してください。

この例では、すべてのスパム フィルター判定 (スパム、信頼度の高いスパム、フィッシング、一括) を検疫し、各判定に AdminOnlyAccessPolicy 検疫ポリシー (**アクセス許可なし** ) を割り当てる、Research Department という名前のスパム対策ポリシーを作成します。 既定では、信頼度の高いフィッシング メッセージは、AdminOnlyAccessPolicy で既に検疫されています。

```powershell
New-HostedContentFilterPolicy -Name "Research Department" -SpamAction Quarantine -SpamQuarantineTag AdminOnlyAccessPolicy -HighConfidenceSpamAction Quarantine -HighConfidenceSpamQuarantineTag AdminOnlyAccessPolicy -PhishSpamAction Quarantine -PhishQuarantineTag AdminOnlyAccessPolicy -BulkSpamAction Quarantine -BulkQuarantineTag AdminOnlyAccessPolicy
```

構文とパラメーターの詳細については、「[New-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-hostedcontentfilterpolicy)」を参照してください。

この例では、スパム判定アクションが検疫に設定され、ContosoNoAccess という名前のカスタム検疫ポリシーが割り当てることができるように、既存の人事スパム対策ポリシーを更新します。

```powershell
Set-HostedContentFilterPolicy -Identity "Human Resources" -SpamAction Quarantine -SpamQuarantineTag ContosoNoAccess
```

構文とパラメーターの詳細については、「[Set-HostedContentFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-hostedcontentfilterpolicy)」を参照してください。

#### フィッシング対策ポリシー

スプーフィング インテリジェンスは、クラウド メールボックスを持つすべての組織で使用できます。 ユーザー偽装保護、ドメイン偽装保護、メールボックス インテリジェンス保護は、Defender for Office 365を持つ Microsoft 365 組織でのみ使用できます。 詳細については、「 [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about)」を参照してください。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**フィッシング対策** に移動します。 または、**[フィッシング詐欺対策]** ページに直接移動するには、https://security.microsoft.com/antiphishing を使用します。
2. [ **フィッシング対策** ] ページで、次のいずれかの方法を使用します。

    - 名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、既存のフィッシング対策ポリシーを選択します。 開いたポリシーの詳細ポップアップで、次の手順で説明されているように、関連するセクションの **[編集]** リンクを選択します。
    - [ **作成]** を選択して、新しいフィッシング対策ポリシー ウィザードを開始します。 関連するページについては、次の手順で説明します。
3. **フィッシングのしきい値 & 保護** ページまたはフライアウトで、次の設定が有効になっており、必要に応じて構成されていることを確認してください。

    - **保護を有効にしたユーザー**: ユーザーを指定します。
    - **保護が有効なドメイン**: [**自分が所有するドメインを含める**] または [**カスタム ドメインを含める**] を選択し、ドメインを指定します。
    - **メールボックス インテリジェンスを有効にする**
    - **偽装に対する保護のインテリジェンスを有効にする**
    - **スプーフィング インテリジェンスを有効にする**
4. [ **アクション** ] ページまたはポップアップで、[ **検疫] メッセージ** アクションを持つすべての評決には、[ **検疫ポリシーの適用** ] ボックスも表示され、検疫ポリシーを選択できます。

    フィッシング対策ポリシーの作成中に、検疫ポリシーを選択しない場合は、既定の検疫ポリシーが使用されます。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。 既定の検疫ポリシーは、 サポートされている機能の表に一覧表示されます。

    [Image: フィッシング対策ポリシーの隔離ポリシーの選択項目。]

フィッシング対策ポリシーの作成と変更に関する完全な手順については、次の記事を参照してください。

- [Microsoft Defender for Office 365 がない場合にフィッシング詐欺対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)
- [詳細については、「Microsoft Defender for Office 365 のフィッシング対策ポリシーを構成する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)

##### PowerShell のフィッシング対策ポリシー

[Exchange Online PowerShell を](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)使用してフィッシング対策ポリシーで検疫ポリシーを割り当てる場合は、次の構文を使用してフィッシング対策ポリシーを作成または更新し、スプーフィング、メールボックス インテリジェンス、対象ドメイン、および対象ユーザー保護に検疫ポリシーを割り当てます。

```powershell
<New-AntiPhishPolicy -Name "<Unique name>" | Set-AntiPhishPolicy -Identity "<Policy name>"> [-EnableSpoofIntelligence $true] [-AuthenticationFailAction Quarantine] [-SpoofQuarantineTag <QuarantineTagName>] [-EnableMailboxIntelligence $true] [-EnableMailboxIntelligenceProtection $true] [-MailboxIntelligenceProtectionAction Quarantine] [-MailboxIntelligenceQuarantineTag <QuarantineTagName>] [-EnableOrganizationDomainsProtection $true] [-EnableTargetedDomainsProtection $true] [-TargetedDomainProtectionAction Quarantine] [-TargetedDomainQuarantineTag <QuarantineTagName>] [-EnableTargetedUserProtection $true] [-TargetedUserProtectionAction Quarantine] [-TargetedUserQuarantineTag <QuarantineTagName>] ...
```

- 検疫ポリシーは、メッセージが検疫される場合にのみ重要です。 フィッシング対策ポリシーでは、機能の *Enable\** パラメーターの値が $true **かつ**、対応する *\*\Action* パラメーターの値が [Quarantine] である場合に、メッセージは検疫されます。 *EnableMailboxIntelligence* パラメーターと *EnableSpoofIntelligence* パラメーターの既定値は$trueされるため、PowerShell で新しいフィッシング対策ポリシーを作成するときに使用する必要はありません。 既定では、値が Quarantine である *\*\Action* パラメーターはありません。

    メッセージを検疫するフィッシング対策機能と、既存のポリシーの各アクションに割り当てられた検疫タグを検査するには、次のコマンドを実行します。

    ```powershell
    Get-AntiPhishPolicy | Format-List EnableSpoofIntelligence,AuthenticationFailAction,SpoofQuarantineTag,EnableTargetedUserProtection,TargetedUserProtectionAction,TargetedUserQuarantineTag,EnableTargetedDomainsProtection,EnableOrganizationDomainsProtection,TargetedDomainProtectionAction,TargetedDomainQuarantineTag,EnableMailboxIntelligence,EnableMailboxIntelligenceProtection,MailboxIntelligenceProtectionAction,MailboxIntelligenceQuarantineTag
    ```

    Standard 構成と Strict 構成の既定および推奨されるアクション値については、[すべてのクラウド メールボックスに対するフィッシング対策ポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-for-all-cloud-mailboxes)および[Microsoft Defender for Office 365 のフィッシング対策ポリシーにおけるなりすましの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)を参照してください。
- フィッシング対策アクションの検疫ポリシーを指定せずに新しいフィッシング対策ポリシーを作成した場合、そのアクションの既定の検疫ポリシーが使用されます。 各フィッシング対策アクションの既定の検疫ポリシーは、[すべてのクラウド メールボックスのフィッシング対策ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-for-all-cloud-mailboxes)と、[Office 365のMicrosoft Defenderのフィッシング対策ポリシー設定に](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#anti-phishing-policy-settings-in-microsoft-defender-for-office-365)表示されます。

    別の検疫ポリシーを指定するのは、その特定のフィッシング対策アクションに対して検疫されたメッセージの既定のエンド ユーザー機能を変更する場合のみです。
- PowerShell の新しいフィッシング対策ポリシーには、 **New-AntiPhishPolicy** コマンドレット (設定) を使用したフィッシング対策ポリシーと、 **New-AntiPhishRule** コマンドレット (受信者フィルター) を使用した排他的なフィッシング対策ルールが必要です。 手順については、次の記事を参照してください。

    - [Exchange Online PowerShell を使用して、Defender for Office 365がない場合にフィッシング対策を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure#use-exchange-online-powershell-to-configure-anti-phishing-policies)
    - [Exchange Online PowerShell を使用して、Defender for Office 365でフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure#use-exchange-online-powershell-to-configure-anti-phishing-policies)

この例では、スプーフィング インテリジェンス、メールボックス インテリジェンス、対象ドメイン保護、および対象ユーザー保護によって検出されたメッセージを検疫し、各検出に NoAccess 検疫ポリシー (**アクセス許可なし** ) を割り当てる、Research Department という名前のフィッシング対策ポリシーを作成します。

```powershell
New-AntiPhishPolicy -Name "Research Department" -AuthenticationFailAction Quarantine -SpoofQuarantineTag NoAccess -EnableMailboxIntelligenceProtection $true -MailboxIntelligenceProtectionAction Quarantine -MailboxIntelligenceQuarantineTag NoAccess -EnableOrganizationDomainsProtection $true -EnableTargetedDomainsProtection $true -TargetedDomainProtectionAction Quarantine -TargetedDomainQuarantineTag NoAccess -EnableTargetedUserProtection $true -TargetedUserProtectionAction Quarantine -TargetedUserQuarantineTag NoAccess
```

構文およびパラメーターの詳細については、「[New-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-antiphishpolicy)」を参照してください。

この例では、既存の人事フィッシング対策ポリシーを更新して、対象のドメイン偽装と対象ユーザー偽装によって検出されたメッセージを検疫し、ContosoNoAccess という名前のカスタム検疫ポリシーを両方の検出に割り当てます。

```powershell
Set-AntiPhishPolicy -Identity "Human Resources" -EnableTargetedDomainsProtection $true -TargetedDomainProtectionAction Quarantine -TargetedDomainQuarantineTag ContosoNoAccess -EnableTargetedUserProtection $true -TargetedUserProtectionAction Quarantine -TargetedUserQuarantineTag ContosoNoAccess
```

構文とパラメーターの詳細については、「[Set-AntiPhishPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-antiphishpolicy)」を参照してください。

#### マルウェア対策ポリシー

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**マルウェア対策** に移動します。 [**マルウェア対策ポリシー**] ページに直接移動するには、https://security.microsoft.com/antimalwarev2 を使用します。
2. [ **マルウェア対策** ] ページで、次のいずれかの方法を使用します。

    - 名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、既存のマルウェア対策ポリシーを選択します。 開いたポリシーの詳細ポップアップで、[ **保護設定** ] セクションに移動し、[ **保護設定の編集**] を選択します。
    - [ **作成** ] を選択して、新しいマルウェア対策ポリシー ウィザードを開始し **、[保護の設定** ] ページに移動します。
3. [ **保護設定** ] ページまたはポップアップで、[検疫ポリシー] ボックスで検疫 **ポリシー** を表示または選択します。

    検疫通知は、AdminOnlyAccessPolicy という名前のポリシーで無効になります。 メッセージがマルウェアとして検疫された受信者に通知するには、検疫通知が有効になっている既存の検疫ポリシーを作成または使用します。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

    検疫ポリシーの構成方法に関係なく、ユーザーはマルウェア対策ポリシーによってマルウェアとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

    [Image: マルウェア対策ポリシーでの検疫ポリシーの選択項目。]

マルウェア対策ポリシーの作成と変更に関する完全な手順については、「マルウェア [対策ポリシーの構成」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)を参照してください。

##### PowerShell のマルウェア対策ポリシー

[Exchange Online PowerShell を](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)使用してマルウェア対策ポリシーで検疫ポリシーを割り当てる場合は、次の構文を使用してマルウェア対策ポリシーを作成または更新し、マルウェア検出にカスタム検疫ポリシーを割り当てます。

```powershell
<New-AntiMalwarePolicy -Name "<Unique name>" | Set-AntiMalwarePolicy -Identity "<Policy name>"> [-QuarantineTag <QuarantineTagName>]
```

- *QuarantineTag* パラメーターを使用せずに新しいマルウェア対策ポリシーを作成すると、AdminOnlyAccessPolicy という名前の既定の検疫ポリシーが使用されます。

    検疫ポリシーの構成方法に関係なく、ユーザーはマルウェアとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

    既存のマルウェア対策ポリシーごとに割り当てられている検疫ポリシーを確認するには、次のコマンドを実行します。

    ```powershell
    Get-MalwareFilterPolicy | Format-Table Name,QuarantineTag
    ```
- PowerShell の新しいマルウェア対策ポリシーには、 **New-MalwareFilterPolicy** コマンドレット (設定) を使用したマルウェア フィルター ポリシーと、 **New-MalwareFilterRule** コマンドレット (受信者フィルター) を使用した排他的マルウェア フィルター 規則が必要です。 手順については、「[Exchange Online PowerShell を使用してマルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure#use-powershell-to-configure-anti-malware-policies)」を参照してください。

この例では、Research Department という名前のマルウェア対策ポリシーを作成し、ContosoNoAccess 検疫ポリシー (**アクセス許可なし** ) をマルウェア検出に割り当てます。

```powershell
New-MalwareFilterPolicy -Name "Research Department" -QuarantineTag ContosoNoAccess
```

構文とパラメーターの詳細については、「[New-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-malwarefilterpolicy)」を参照してください。

この例では、マルウェア検出に ContosoNoAccess 検疫ポリシー (**アクセス許可なし** ) を使用するように、既存の人事マルウェア対策ポリシーを更新します。

```powershell
Set-MalwareFilterPolicy -Identity "Human Resources" -QuarantineTag ContosoNoAccess
```

構文とパラメーターの詳細については、「[Set-MalwareFilterPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-malwarefilterpolicy)」を参照してください。

#### Defender for Office 365 の安全な添付ファイル ポリシーを設定する

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**Safe Attachments** に移動します。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
2. [ **安全な添付ファイル] ページで** 、次のいずれかの方法を使用します。

    - 名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、既存の安全な添付ファイル ポリシーを選択します。 開いたポリシーの詳細ポップアップで、[**設定**] セクションの **[設定の編集]** リンクを選択します。
    - [ **作成** ] を選択して、新しい添付ファイルの安全なポリシー ウィザードを開始し **、[設定]** ページに移動します。
3. **設定**ページまたはフライアウトで、以下のボックスから隔離ポリシーを閲覧または選択できます:

    - **「Safe Attachments unknown malware response**」セクションの**隔離ポリシー**:この隔離ポリシーは、Safe Attachmentsスキャンで隔離されたメッセージに適用されます。

        ユーザーは、検疫ポリシーの構成方法に関係なく、安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。
    - **「スキャンできない暗号化された添付ファイルを含むメッセージをブロック**する」セクション(「**スキャンされていない添付ファイルをブロック**」を選択した場合に表示)における**隔離ポリシー**:この隔離ポリシーは、スキャンできない暗号化(パスワード保護)の添付ファイルを含むメッセージに適用されます。

    [Image: Safe Attachments ポリシーの検疫ポリシーの選択項目。]

安全な添付ファイル ポリシーの作成と変更に関する詳細な手順は、「[Microsoft Defender for Office 365 で安全な添付ファイル ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)」で説明しています。

##### PowerShell の安全な添付ファイル ポリシー

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)を使って安全な添付ポリシーの隔離ポリシーを割り当てたい場合は、以下の構文を使ってSafe Attachmentsポリシーを作成または更新し、メッセージがブロックされたり動的に配信されたり、暗号化(パスワード保護された)添付ファイルが含まれてスキャンできない場合にはカスタム隔離ポリシーを割り当てることができます。

```powershell
<New-SafeAttachmentPolicy -Name "<Unique name>" | Set-SafeAttachmentPolicy -Identity "<Policy name>"> -Enable $true -Action <Block | DynamicDelivery> [-QuarantineTag <QuarantineTagName>] [-EnableBlockingEncryptedAttachments $true] [-QuarantineTagForBlockingEncryptedAttachments <QuarantineTagName>]
```

- *[アクション*] パラメーターの値 [ブロック] または [DynamicDelivery] を選択すると、検疫されたメッセージが生成される可能性があります ([許可] の値はメッセージを検疫しません)。 *Action* パラメーターの値は、*Enable* パラメーターの値が`$true`されている場合にのみ意味があります。
- *QuarantineTag* パラメーターを使用せずに新しい安全な添付ファイル ポリシーを作成する場合、AdminOnlyAccessPolicy という名前の既定の検疫ポリシーが安全な添付ファイルによるマルウェア検出に使用されます。

    検疫ポリシーの構成方法に関係なく、ユーザーはマルウェアとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

    既存の各安全な添付ファイル ポリシーに割り当てられている検疫ポリシーを確認するには、次のコマンドを実行します。

    ```powershell
    Get-SafeAttachmentPolicy | Format-List Name,Enable,Action,QuarantineTag
    ```
- *EnableBlockingEncryptedAttachments* パラメーター値 `$true`（**スキャンされていない添付ファイルをブロック** 設定）を *QuarantineTagForBlockingEncryptedAttachments* パラメーターを使用せずに使うと、スキャンできない暗号化された（パスワード保護された）添付ファイルが含まれているために隔離されるメッセージには、DefaultFullAccessWithNotificationPolicy という名前の既定の検疫ポリシーが使用されます。 この設定は *アクション* パラメータの値が `Block`された場合にのみ意味を持ちます。
- PowerShell の新しい安全な添付ファイル ポリシーには、 **New-SafeAttachmentPolicy** コマンドレット (設定) を使用した安全な添付ファイル ポリシーと、 **New-SafeAttachmentRule** コマンドレット (受信者フィルター) を使用した排他的な安全な添付ファイルルールが必要です。 手順については、「[Exchange Online PowerShell を使用して安全な添付ファイル ポリシーを構成する」](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure#use-exchange-online-powershell-to-configure-safe-attachments-policies)を参照してください。

この例では、検出されたメッセージをブロックし、検疫されたメッセージに NoAccess 検疫ポリシー (**アクセス許可なし** ) を割り当てる、Research Department という名前の安全な添付ファイル ポリシーを作成します。

```powershell
New-SafeAttachmentPolicy -Name "Research Department" -Enable $true -Action Block -QuarantineTag NoAccess
```

構文とパラメーターの詳細については、「 [New-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safeattachmentpolicy)」を参照してください。

この例では、アクセス **許可なし** を割り当てる ContosoNoAccess という名前のカスタム検疫ポリシーを使用するように、Human Resources という名前の既存の安全な添付ファイル ポリシーを変更します。

```powershell
Set-SafeAttachmentPolicy -Identity "Human Resources" -QuarantineTag ContosoNoAccess
```

構文とパラメーターの詳細については、「 [Set-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safeattachmentpolicy)」を参照してください。

### Microsoft Defender ポータルでグローバル検疫通知設定を構成する

検疫ポリシーのグローバル設定を使用すると、検疫ポリシーで検疫通知が有効になっている場合に、検疫されたメッセージの受信者に送信される検疫通知をカスタマイズできます。 検疫通知の詳細については、「 [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications)通知」を参照してください。

#### さまざまな言語の検疫通知をカスタマイズする

検疫通知のメッセージ本文は、受信者のクラウドベースのメールボックスの言語設定に基づいて既にローカライズされています。

このセクションの手順を使用して、受信者のクラウドベースのメールボックスの言語設定に基づいて検疫通知で使用される **送信者の表示名**、 **件名**、 **免責事項** の値をカスタマイズできます。

- 次のスクリーンショットに示すように、 **送信者の表示名** 。

    [Image: 検疫通知のカスタマイズされた送信者の表示名。]
- 検疫通知メッセージの **[件名]** フィールド。
- 検疫通知の下部に追加された **免責事項** テキスト (最大 200 文字)。 ローカライズされたテキスト **組織からの免責事項:** は常に最初に表示され、その後に、次のスクリーンショットに示すように、指定したテキストが続きます。

[Image: 検疫通知の下部にあるカスタム免責事項。]

ヒント

検疫通知は、オンプレミスのメールボックス用にローカライズされていません。

特定の言語のカスタム検疫通知は、メールボックスの言語がカスタム検疫通知の言語と一致する場合にのみユーザーに表示されます。

**English\_USA**値は、米国英語クライアントにのみ適用されます。 **英国English\_Great**値は、他のすべての英語クライアント (英国、カナダ、オーストラリアなど) に適用されます。

**ノルウェー語**と**ノルウェー語 (ニーノスク)** の言語を使用できます。 ノルウェー語 (Bokmål) は使用できません。

最大 3 つの言語のカスタマイズされた検疫通知を作成するには、次の手順を実行します。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ルール** セクションの &gt;&gt;&gt;**検疫ポリシー** に移動します。 または、[ **検疫ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/quarantinePoliciesを使用します。
2. [ **検疫ポリシー** ] ページで、[ **グローバル設定**] を選択します。
3. 開いた **[検疫通知設定** ] ポップアップで、次の手順を実行します。

    1. [言語の選択] ボックスから **言語を選択** します。 既定値は **English\_USA**です。

        このボックスは最初の設定ではありませんが、最初に構成する必要があります。 言語を選択する前に、[ **送信者の表示名**]、[ **件名**]、または **[免責事項]** ボックスに値を入力すると、それらの値は消えます。
    2. 言語を選択したら、[ **送信者の表示名**]、[ **件名**]、[ **免責事項]** の値を入力します。 値は、言語ごとに一意である必要があります。 別の言語で値を再利用しようとすると、[保存] を選択するとエラーが発生 **します**。
    3. [**言語の選択**] ボックスの近くにある [**追加]** ボタンを選択します。

        [ **追加**] を選択すると、言語の構成済みの設定が **[言語をクリックして以前に構成した設定を表示する] ボックスに表示** されます。 設定を再読み込みするには、言語名をクリックします。 言語を削除するには、[  ] を選択します。

        [Image: 検疫ポリシーのグローバル検疫通知設定で選択した言語。]
    4. 前の手順を繰り返して、受信者の言語に基づいて最大 3 つのカスタマイズされた検疫通知を作成します。
4. **検疫通知** のフライアウトでの作業が完了したら、**保存** を選択します。

    [Image: Microsoft Defender ポータルの検疫通知設定ポップアップ。]

#### すべての検疫通知をカスタマイズする

異なる言語の検疫通知をカスタマイズしない場合でも、[ **検疫通知] ポップアップ** で設定を使用して、すべての検疫通知をカスタマイズできます。 または、さまざまな言語の検疫通知をカスタマイズする前、実行中、または後に設定を構成できます (これらの設定はすべての言語に適用されます)。

- **送信者アドレスの指定**: 検疫通知の送信者電子メール アドレスの既存のユーザーを選択します。 既定の送信者は `quarantine@messaging.microsoft.com`。
- **会社のロゴを使用**: 検疫通知の上部で使用される既定の Microsoft ロゴを置き換えるには、このオプションを選択します。 この手順を実行する前に、「[organizationの Microsoft 365 テーマをカスタマイズ](https://learn.microsoft.com/ja-jp/Microsoft-365/admin/setup/customize-your-organization-theme)する」の手順に従って、カスタム ロゴをアップロードする必要があります。

    ヒント

    PNG または JPEG ロゴは、すべてのバージョンの Outlook で検疫通知で最も互換性があります。 検疫通知の SVG ロゴとの互換性を最大限に高めるために、Microsoft 365 テーマをカスタマイズするときに SVG ファイルを直接アップロードするのではなく、SVG ロゴへの URL リンクを使用します。

    検疫通知のカスタム ロゴは、次のスクリーンショットに表示されます。

    [Image: 検疫通知のカスタム ロゴ]
- **エンド ユーザーのスパム通知を毎 (日) 送信する**: 検疫通知の頻度を選択します。 [ **4 時間以内**]、[ **毎日**]、[ **毎週**] を選択できます。

    ヒント

    4 時間おきに選択し、最後の通知生成 *直後* にメッセージが検疫された場合、受信者は 4 時間以上後に検疫通知 *を* 受け取ります。

**[検疫通知設定**] ポップアップが完了したら、[保存] を選択**します**。

#### PowerShell を使用してグローバル検疫通知設定を構成する

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) を使用してグローバル検疫通知設定を構成する場合は、次の構文を使用します。

```powershell
Get-QuarantinePolicy -QuarantinePolicyType GlobalQuarantinePolicy | Set-QuarantinePolicy -MultiLanguageSetting ('Language1','Language2','Language3') -MultiLanguageCustomDisclaimer ('Language1 Disclaimer','Language2 Disclaimer','Language3 Disclaimer') -ESNCustomSubject ('Language1 Subject','Language2 Subject','Language3 Subject') -MultiLanguageSenderName ('Language1 Sender Display Name','Language2 Sender Display Name','Language3 Sender Display Name') [-EndUserSpamNotificationCustomFromAddress <InternalUserEmailAddress>] [-OrganizationBrandingEnabled <$true | $false>] [-EndUserSpamNotificationFrequency <04:00:00 | 1.00:00:00 | 7.00:00:00>]
```

- 使用可能な言語は最大 3 つ指定できます。 既定値は en-US です。 値が English の場合は、それ以外のすべて（en-GB、en-CA、en-AU など）を意味します。
- 言語ごとに、一意の *MultiLanguageCustomDisclaimer*、 *ESNCustomSubject*、 *MultiLanguageSenderName 値を指定する* 必要があります。
- いずれかのテキスト値に引用符が含まれている場合は、余分な引用符で引用符をエスケープする必要があります。 たとえば、`d'assistance` を `d''assistance` に変更します。

この例では、次の設定を構成します。

- 米国英語とスペイン語のカスタマイズされた検疫通知。
- 検疫通知送信者の電子メール アドレスは、 `michelle@contoso.onmicrosoft.com`に設定されます。

```powershell
Get-QuarantinePolicy -QuarantinePolicyType GlobalQuarantinePolicy | Set-QuarantinePolicy -MultiLanguageSetting ('Default','Spanish') -MultiLanguageCustomDisclaimer ('For more information, contact the Help Desk.','Para obtener más información, comuníquese con la mesa de ayuda.') -ESNCustomSubject ('You have quarantined messages','Tienes mensajes en cuarentena') -MultiLanguageSenderName ('Contoso administrator','Administradora de contoso') -EndUserSpamNotificationCustomFromAddress michelle@contoso.onmicrosoft.com
```

構文とパラメーターの詳細については、「[Set-QuarantinePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-quarantinepolicy)」を参照してください。

### Microsoft Defender ポータルで検疫ポリシーを表示する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ルール** セクションの &gt;&gt;&gt;**検疫ポリシー** に移動します。 または、[ **検疫ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/quarantinePoliciesを使用します。
2. [ **検疫ポリシー]** ページには、 **ポリシー名** と **最終更新日** 時別のポリシーの一覧が表示されます。
3. 既定またはカスタム検疫ポリシーの設定を表示するには、名前の横にある [チェック] ボックス以外の行内の任意の場所をクリックして、ポリシーを選択します。 詳細は、開いたポップアップで確認できます。
4. グローバル設定を表示するには、[**グローバル設定**] を選択します

#### PowerShell で検疫ポリシーを表示する

PowerShell を使用して検疫ポリシーを表示する場合は、次のいずれかの手順を実行します:

- すべての既定またはカスタム検疫ポリシーの概要一覧を表示するには、次のコマンドを実行します。

    ```powershell
    Get-QuarantinePolicy | Format-Table Name
    ```
- 既定またはカスタムの検疫ポリシーの設定を表示するには、 &lt;QuarantinePolicyName&gt; を検疫ポリシーの名前に置き換え、次のコマンドを実行します。

    ```powershell
    Get-QuarantinePolicy -Identity "<QuarantinePolicyName>"
    ```
- 検疫通知のグローバル設定を表示するには、次のコマンドを実行します:

    ```powershell
    Get-QuarantinePolicy -QuarantinePolicyType GlobalQuarantinePolicy
    ```

重要

**Get-QuarantineMessage**から返される*PermissionTo\**プロパティは、コマンドレットを実行するユーザーの権限を反映しています。 例えば、隔離されたメッセージを公開する権限を持つ管理者は、そのメッセージに割り当てられた隔離ポリシーが`AdminOnlyAccessPolicy`であっても、*PermissionToRelease*、*PermissionToLaunch*、*PermissionToDownload*プロパティの値`True`を見ることがあります。 これらの値は、メッセージの受信者が利用できるアクションを表しているわけではありません。 隔離ポリシーで設定されたエンドユーザーの権限を見るには、 **Get-QuarantinePolicy**をご利用ください。

構文とパラメーターの詳細については、「 [Get-QuarantinePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinepolicy)」を参照してください。

### Microsoft Defender ポータルで検疫ポリシーを変更する

注:

既定の検疫ポリシーのアクセス許可と通知設定は読み取り専用です (変更できません)。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ルール** セクションの &gt;&gt;&gt;**検疫ポリシー** に移動します。 または、[ **検疫ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/quarantinePoliciesを使用します。
2. [**検疫ポリシー**] ページで、名前の横にある [チェック] ボックスをクリックしてポリシーを選択します。
3. 表示される **編集ポリシー** アクションを選択します。

ポリシー ウィザードが開き、選択した検疫ポリシーの設定と値が表示されます。 手順は、「Microsoft Defender ポータルでの検疫ポリシーの作成」セクションで説明した手順とほぼ同じです。 主な違いは、既存のポリシーの名前を変更できない点です。

#### PowerShell で検疫ポリシーを変更する

PowerShell を使用してカスタム検疫ポリシーを変更する場合は、 &lt;QuarantinePolicyName&gt; を検疫ポリシーの名前に置き換え、次の構文を使用します。

```powershell
Set-QuarantinePolicy -Identity "<QuarantinePolicyName>" [Settings]
```

使用可能な設定は、「Microsoft Defender ポータルでの検疫ポリシーの作成」および「PowerShell での検疫ポリシーの作成」の説明と同じです。

構文とパラメーターの詳細については、「[Set-QuarantinePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-quarantinepolicy)」を参照してください。

### Microsoft Defender ポータルで検疫ポリシーを削除する

注:

検疫ポリシーが使用されていないことを確認するまで、検疫ポリシーを削除しないでください。 たとえば、PowerShell で次のコマンドを実行します:

>
>
> ```powershell
> Write-Output -InputObject "Anti-spam policies",("-"*25);Get-HostedContentFilterPolicy | Format-List Name,*QuarantineTag; Write-Output -InputObject "Anti-phishing policies",("-"*25);Get-AntiPhishPolicy | Format-List Name,*QuarantineTag; Write-Output -InputObject "Anti-malware policies",("-"*25);Get-MalwareFilterPolicy | Format-List Name,QuarantineTag; Write-Output -InputObject "Safe Attachments policies",("-"*25);Get-SafeAttachmentPolicy | Format-List Name,QuarantineTag
> ```
>
> 検疫ポリシーが使用されている場合は、 割り当てられた検疫ポリシーを削除する前に置き換えて 、検疫通知が中断される可能性を回避します。
>
> AdminOnlyAccessPolicy、DefaultFullAccessPolicy、または DefaultFullAccessWithNotificationPolicy という名前の既定の検疫ポリシーを削除することはできません。

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ルール** セクションの &gt;&gt;&gt;**検疫ポリシー** に移動します。 または、[ **検疫ポリシー** ] ページに直接移動するには、 https://security.microsoft.com/quarantinePoliciesを使用します。
2. [**検疫ポリシー**] ページで、名前の横にある [チェック] ボックスをクリックしてポリシーを選択します。
3. 表示される [ **削除] ポリシー** アクションを選択します。
4. 確認ダイアログで [ **ポリシーの削除]** を選択します。

#### PowerShell で検疫ポリシーを削除する

PowerShell を使用してカスタム検疫ポリシーを削除する場合は、 &lt;QuarantinePolicyName&gt; を検疫ポリシーの名前に置き換え、次のコマンドを実行します。

```powershell
Remove-QuarantinePolicy -Identity "<QuarantinePolicyName>"
```

構文とパラメーターの詳細については、「[Remove-QuarantinePolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-quarantinepolicy)」を参照してください。

### 検疫解放要求のシステム アラート

既定では、 **検疫されたメッセージの解放を要求された User** という名前の既定のアラート ポリシーでは、ユーザーが検疫されたメッセージのリリースを要求するたびに、情報アラートが自動的に生成され、Organization Management (グローバル管理者) に通知が送信されます。

管理者は、メール通知の受信者をカスタマイズしたり、その他のオプションのカスタム アラート ポリシーを作成したりできます。

アラート ポリシーの詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。

注:

隔離解除の要求に関する通知を受信するには、監査ログを有効にする必要があります（既定では有効になっています）。 監査のオン/オフを切り替える手順については、「 [監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

### 付録: 検疫ポリシーの構造とアクセス許可

#### 検疫ポリシーの構造

検疫ポリシーには、*アクセス許可* が含まれており、それらは *事前定義されたアクセス許可グループ* にまとめられています。 プリセットのアクセス許可グループは次のとおりです。

- アクセスなし
- 制限付きアクセス
- フル アクセス

*既定の検疫ポリシー*では、検疫されたメッセージに対して履歴ユーザー機能が適用され、メッセージを検疫するサポートされている保護機能のアクションに自動的に割り当てられます。

既定の検疫ポリシーは次のとおりです。

- 管理者専用アクセスポリシー
- DefaultFullAccessPolicy
- DefaultFullAccessWithNotificationPolicy
- NotificationEnabledPolicy（一部の組織内）

検疫ポリシーは、ユーザーに配信されるのではなく、検疫されたメッセージに関する *検疫通知* をユーザーが受信するかどうかを制御します。 検疫通知では、次の 2 つのことが行われます。

- メッセージが検疫中であることをユーザーに通知します。
- 検疫通知から検疫されたメッセージの表示とアクションの実行をユーザーに許可します。 [検疫 ポリシーのアクセス許可の詳細 ] セクションの説明に従って、検疫通知でユーザーが実行できる操作がアクセス許可によって制御されます。

注:

既定の検疫ポリシーのアクセス許可と通知設定は読み取り専用です (変更できません)。

アクセス許可、アクセス許可グループ、および既定の検疫ポリシーの関係については、次の表を参照してください。

| 許可 | アクセスなし | 制限付きアクセス | フル アクセス |
| --- | --- | --- | --- |
| (*PermissionToViewHeader*)¹ | ✔ | ✔ | ✔ |
| **送信者の許可** (*PermissionToAllowSender*) |  | ✔ | ✔ |
| **送信者をブロック** (*PermissionToBlockSender*) |  |  |  |
| **削除** (*PermissionToDelete*) |  | ✔ | ✔ |
| **プレビュー** (*PermissionToPreview*)² |  | ✔ | ✔ |
| **受信者に検疫からのメッセージの解放を許可** する (*PermissionToRelease*)² |  |  | ✔ |
| **受信者が検疫からのメッセージの解放を要求できるようにする** (*PermissionToRequestRelease*) |  | ✔ |  |

| 既定の検疫ポリシー | 使用するアクセス許可グループ | 検疫通知が有効になっていますか? |
| --- | --- | --- |
| 管理者専用アクセスポリシー | アクセスなし | 不要 |
| DefaultFullAccessPolicy | フル アクセス | 不要 |
| DefaultFullAccessWithNotificationPolicy⁴ | フル アクセス | はい |
| NotificationEnabledPolicy⁵ | フル アクセス | はい |

¹ このアクセス許可は Defender ポータルでは使用できません。 PowerShell でアクセス許可をオフにしても、検疫されたメッセージに対する **View メッセージ ヘッダー** アクションの可用性には影響しません。 検疫中にメッセージがユーザーに表示される場合、 **メッセージ ヘッダーの表示** は常にメッセージに対して使用できます。

² **[プレビュー]** アクセス許可は、検疫通知で使用できる **[メッセージの確認** ] アクションとは関係ありません。

² 受信者がマルウェア対策ポリシーまたは安全な添付ファイル ポリシーによって**マルウェア**として検疫されたメッセージ、またはスパム対策ポリシーによる**高信頼フィッシング**として検疫されたメッセージに対して、受信者が検疫**からメッセージを解放することを許可**することはできません。

⁴ このポリシーは、通知がオフになっている DefaultFullAccessPolicy という名前のポリシーではなく、検疫通知を有効にするために [、事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシーで使用されます。

⁵ 組織に NotificationEnabledPolicy という名前のポリシーがない可能性があります。 詳細については、「 フル アクセス許可と検疫通知」を参照してください。

##### フル アクセス許可と検疫通知

DefaultFullAccessPolicy という名前の既定の検疫ポリシーは、有害でない検疫メッセージの履歴 *アクセス許可* を複製しますが、検疫ポリシーでは *検疫通知* はオンになっていません。 DefaultFullAccessPolicy が既定で使用される場合は、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定」](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)の機能テーブルで説明されています。

検疫通知が有効になっている DefaultFullAccessPolicy のアクセス許可を組織に付与するために、次の条件に基づいて NotificationEnabledPolicy という名前の既定のポリシーを選択的に追加しました。

- organization検疫ポリシーの導入前 (2021 年 7 月から 8 月) に存在しました。

    **および**
- 1 つ以上の**スパム対策ポリシー**で [[エンド ユーザーのスパム通知を有効にする\]](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure) 設定が有効になりました。 検疫ポリシーを導入する前に、この設定は、ユーザーが検疫されたメッセージに関する通知を受信したかどうかを判断しました。

エンド ユーザーのスパム通知をオンにしなかった新しい組織または古い組織には、NotificationEnabledPolicy という名前のポリシーがありません。

**ユーザーにフル アクセス**のアクセス許可*と*検疫通知を付与するために、NotificationEnabledPolicy ポリシーを持たない組織には次のオプションがあります。

- DefaultFullAccessWithNotificationPolicy という名前の既定のポリシーを使用します。
- **フル アクセス**許可と検疫通知がオンになっているカスタム検疫ポリシーを作成して使用します。

#### 隔離ポリシーのアクセス許可の詳細

次のセクションでは、検疫されたメッセージと検疫通知でのユーザーに対する事前設定されたアクセス許可グループと個々のアクセス許可の影響について説明します。

注:

検疫通知は、DefaultFullAccessWithNotificationPolicy または (組織が十分に古い場合) NotificationEnabledPolicy という名前の既定の検疫ポリシーでのみ有効になっています。

##### 事前設定されたアクセス許可グループ

事前設定されたアクセス許可グループに含まれる個々のアクセス許可については、「 検疫ポリシーの構造」を参照してください。

###### アクセスなし

ユーザー機能に対する **アクセス許可なし** (管理者のみアクセス) の影響は、検疫ポリシーの検疫通知の状態によって異なります。

- **検疫通知がオフになっています**。

    - **[検疫] ページ**: 検疫されたメッセージはユーザーに表示されません。
    - **隔離通知**: ユーザーはそれらのメッセージに関する隔離通知を受信しません。
- **検疫通知が有効になっています**。

    - **[検疫] ページ**: 検疫されたメッセージはユーザーに表示されますが、使用可能なアクションは [View メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-email-message-headers)のみです。
    - **検疫通知:** ユーザーは検疫通知を受け取りますが、使用可能なアクションは **[メッセージの確認]** のみです。

ヒント

- 制限付きアクセスを維持しながら検疫通知を有効にするには、次 の設定でカスタム検疫ポリシーを作成します。
    - **[受信者メッセージ アクセス**] ページ: [**特定のアクセスの設定 (詳細設定)]** を選択しますが、[**リリース アクションの選択] 基本設定**のままにし、[**検疫されたメッセージに対して受信者が実行できる追加のアクションを選択**する] を空白または非選択のままにします (*PowerShell* の **New-QuarantinePolicy** コマンドレットの EndUserQuarantinePermissionsValue パラメーターの値 0 と同じです)。
    - **[検疫通知** ] ページ: **[有効にする** ] を選択し、[ **ブロックされた送信者アドレスからの検疫済みメッセージを含めない** ] (既定) または [ブロックされた **送信者アドレスからの検疫済みメッセージを含める]** を選択します。

###### 制限付きアクセス

検疫ポリシーで **制限付きアクセス** 許可が割り当てられている場合、ユーザーは次の機能を利用できます。

- **[検疫] ページと検疫のメッセージの詳細**: 次のアクションを使用できます。

    - [リリースの要求](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#request-the-release-of-quarantined-email) ( **フル アクセス** 許可との違い)
    - [削除](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#delete-email-from-quarantine)
    - [プレビュー メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#preview-email-from-quarantine)
    - [メッセージ ヘッダーを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-email-message-headers)
    - [送信者を許可する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#allow-email-senders-from-quarantine)
- **検疫通知:** 次のアクションを使用できます。

    - **レビュー メッセージ**
    - **リリースの要求** ( **フル アクセス** 許可との違い)

###### フル アクセス

検疫ポリシーで **フル アクセス** 許可 (使用可能なすべてのアクセス許可) が割り当てられている場合、ユーザーは次の機能を利用できます。

- **[検疫] ページと検疫のメッセージの詳細**: 次のアクションを使用できます。

    - [リリース](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#release-quarantined-email) ( **制限付きアクセス** 許可との違い)
    - [削除](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#delete-email-from-quarantine)
    - [プレビュー メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#preview-email-from-quarantine)
    - [メッセージ ヘッダーを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-email-message-headers)
    - [送信者を許可する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#allow-email-senders-from-quarantine)
- **検疫通知:** 次のアクションを使用できます。

    - **レビュー メッセージ**
    - **リリース** ( **制限付きアクセス** 許可との違い)

##### 個別のアクセス許可

###### 送信者のアクセス許可を許可する

**送信者の許可**アクセス許可 (*PermissionToAllowSender*) を使用すると、ユーザーはメールボックスの [差出人セーフ リスト] にメッセージ送信者を追加できます。

**送信者の許可** 権限が有効になっている場合:

- [\[送信者の許可](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#allow-email-senders-from-quarantine) ] は、[検疫] ページと **検疫** のメッセージの詳細で使用できます。

**[送信者の許可]** アクセス許可が無効になっている場合、ユーザーは送信者の検疫を許可できません (アクションは使用できません)。

差出人セーフ リストの詳細については、「差出人セーフ リスト[に電子メール メッセージの受信者を追加する](https://support.microsoft.com/office/be1baea0-beab-4a30-b968-9004332336ce)」および「[Exchange Online PowerShell を使用してメールボックスのセーフリスト コレクションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#use-exchange-online-powershell-to-configure-the-safelist-collection-on-a-mailbox)」を参照してください。

###### 送信者をブロックする権限

**[送信者のブロック**] アクセス許可 (*PermissionToBlockSender*) を使用すると、ユーザーはメールボックスの [ブロックされた送信者] リストにメッセージ送信者を追加できます。

**[送信者のブロック]** アクセス許可が有効になっている場合:

- [\[送信者のブロック](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#block-email-senders-from-quarantine) ] は、[検疫] ページと **検疫** のメッセージの詳細で使用できます。
- **[ブロックされた送信者** ] は、検疫通知で使用できます。

    検疫通知でこのアクセス許可を正しく機能させるには、リモート PowerShell に対してユーザーを有効にする必要があります。 手順については、「[Exchange Online PowerShell へのアクセスを有効または無効にする](https://learn.microsoft.com/ja-jp/powershell/exchange/disable-access-to-exchange-online-powershell)」を参照してください。

**送信者のブロック** 権限が無効になっている場合、ユーザーは検疫内または検疫通知内で送信者をブロックできません（その操作は利用できません）。

受信拒否リストの詳細については、「[ユーザーからのメッセージをブロックする](https://support.microsoft.com/office/274ae301-5db2-4aad-be21-25413cede077#__toc304379667)」と「[PowerShell Exchange Online を使用してメールボックスのセーフリスト コレクションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#use-exchange-online-powershell-to-configure-the-safelist-collection-on-a-mailbox)」を参照してください。

ヒント

organizationは、引き続きブロックされた送信者からメールを受信できます。 [「ユーザーの許可とブロック](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined#user-allows-and-blocks)」で説明されているポリシーの優先順位によって、送信者からのメッセージが迷惑メール Email フォルダーに配信されるか、検疫に配信されるかが決まります。 受信時にブロックされた送信者からメッセージを削除するには、 [メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) (トランスポート ルールとも呼ばれます) を使用して **メッセージをブロック**します。

###### 削除権限

**削除**アクセス許可 (*PermissionToDelete*) により、ユーザーは検疫から自分が受信者であるメッセージを削除できます。

**[削除**] アクセス許可が有効になっている場合:

- [削除](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#delete-email-from-quarantine) は、[検疫] ページと **検疫** のメッセージの詳細で使用できます。
- 検疫通知には影響しません。 検疫通知から検疫済みメッセージを削除することはできません。

**[削除**] アクセス許可が無効になっている場合、ユーザーは検疫から独自のメッセージを削除できません (アクションは使用できません)。

ヒント

管理者は、管理者監査ログを検索することで、検疫されたメッセージを削除したユーザーを確認できます。 手順については、「 [検疫済みメッセージを削除したユーザーを検索する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#find-who-deleted-a-quarantined-message)」を参照してください。 管理者は [、メッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal) を使用して、元の受信者が見つけられない場合にリリースされたメッセージに何が起こったかを調べることができます。

###### プレビューのアクセス許可

**プレビュー**アクセス許可 (*PermissionToPreview*) を使用すると、ユーザーは検疫でメッセージをプレビューできます。

**[プレビュー**] アクセス許可が有効になっている場合:

- [プレビュー メッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#preview-email-from-quarantine) は、[検疫] ページと **検疫** のメッセージの詳細で使用できます。
- 検疫通知には影響しません。 検疫通知から検疫されたメッセージをプレビューすることはできません。 検疫通知の **[メッセージの確認** ] アクションにより、ユーザーは検疫中のメッセージの詳細ポップアップに移動し、そこでメッセージをプレビューできます。

**[プレビュー**] アクセス許可が無効になっている場合、ユーザーは検疫で独自のメッセージをプレビューできません (アクションは使用できません)。

###### 検疫からのメッセージ解放を要求するアクセス許可を受信者に許可する

注:

前に説明したように、検疫ポリシーの構成方法に関係なく、このアクセス許可は次のシナリオでは適用されません。

- マルウェア対策ポリシーによってマルウェアとして検疫されたメッセージ。
- 安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫されたメッセージ。
- スパム対策ポリシーによって高信頼フィッシングとして検疫されたメッセージ。

ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

**[受信者に検疫からのメッセージの解放を許可する**] アクセス許可 (*PermissionToRelease*) を使用すると、ユーザーは管理者の承認なしに独自の検疫済みメッセージを解放できます。

[ **受信者に検疫からのメッセージの解放を許可する** ] アクセス許可が有効になっている場合:

- [リリース](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#release-quarantined-email) は、[検疫] ページと **検疫** のメッセージの詳細で使用できます。
- **リリース** は検疫通知で使用できます。

[ **受信者に検疫からのメッセージの解放を許可する** ] アクセス許可が無効になっている場合、ユーザーは検疫または検疫通知から独自のメッセージを解放できません (アクションは使用できません)。

###### メッセージの検疫からの解放を要求するアクセス許可を受信者に許可する

**受信者がメッセージの隔離からのリリースを要求できるようにする** アクセス許可 (*PermissionToRequestRelease*) により、ユーザーは隔離されたメッセージのリリースを*要求*できます。 メッセージは、管理者が [要求を承認した](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#approve-or-deny-release-requests-from-users-for-quarantined-email)後にのみ解放されます。

[ **受信者に検疫からのメッセージの解放を要求することを許可する** ] アクセス許可が有効になっている場合:

- [リリースの要求](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#request-the-release-of-quarantined-email) は、**Quarantine** ページおよび Quarantine 内のメッセージの詳細に表示されます。
- **要求のリリース**は、検疫通知で使用できます。

[ **受信者が検疫からのメッセージの解放を要求することを許可** する] アクセス許可が無効になっている場合、ユーザーは検疫または検疫通知で自分のメッセージのリリースを要求できません (アクションは使用できません)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-quarantine-notifications"} -->
## Microsoft 365 での検疫通知 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-quarantine-notifications
- Service: defender-office-365
- Article date: 2026-05-13
- Summary: Microsoft 365 の検疫通知について説明します。ユーザーが検疫されたメッセージの確認、リリース、リリースの要求、送信者のブロックを行う方法などです。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織で、検疫は潜在的に危険または望ましくないメッセージを保持します。 詳細については、「 [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about)」を参照してください。

注:

中国の 21Vianet が運営する Microsoft 365 では、検疫は現在、Microsoft Defender ポータルでは使用できません。 検疫は、従来の Exchange 管理センター (クラシック EAC) でのみ使用できます。

[サポートされている保護機能](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)の場合、*検疫ポリシー*では、メッセージが検疫された理由に基づいて、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 既定の検疫ポリシーでは、「検疫されたメッセージを [ユーザーとして検索して解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)する」の表で説明されているように、メッセージを検疫したセキュリティ機能の履歴機能が適用されます。 管理者は、ユーザーの制限が少ない、または制限が厳しい機能を定義するカスタム検疫ポリシーを作成して適用できます。 詳細については、「 [検疫ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

検疫通知は、AdminOnlyAccessPolicy または DefaultFullAccessPolicy という名前の既定の検疫通知ではオンになっていません。 検疫通知は、次の既定の検疫ポリシーで有効になります。

- **既定のセキュリティ ポリシー**で使用される [DefaultFullAccessWithNotificationPolicy](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)。
- **NotificationEnabledPolicy**[組織でこれを使用している場合](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#full-access-permissions-and-quarantine-notifications)。

それ以外の場合、検疫ポリシーで検疫通知をオンにするには、[新しい検疫ポリシーを作成し、構成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)必要があります。

管理者は、検疫ポリシーのグローバル設定を使用して、次の方法で検疫通知をカスタマイズすることもできます。

- 最大 3 つの言語で翻訳を追加します。
- 通知で使用される送信者とロゴをカスタマイズします。
- 通知頻度 (4 時間ごと、毎日、または毎週)。

手順については、「[グローバル検疫通知設定の構成](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#configure-global-quarantine-notification-settings-in-the-microsoft-defender-portal)」を参照してください。

共有メールボックスの場合、検疫通知は、共有メールボックス (直接またはクラウド専用セキュリティ グループを介して割り当てられた) に対する FullAccess アクセス許可が付与されているユーザーに対してのみサポートされます。 詳細については、「[EAC を使用して共有メールボックスの委任を編集する](https://learn.microsoft.com/ja-jp/Exchange/collaboration-exo/shared-mailboxes#use-the-eac-to-edit-shared-mailbox-delegation)」を参照してください。

注:

- 現在、共有メールボックスの検疫管理は、オンプレミスの AD 同期グループではサポートされていません。
- 既定では、スパム対策ポリシー、マルウェア対策ポリシーまたは安全な添付ファイルによるマルウェア、またはメール フロー ルール (トランスポート ルールとも呼ばれます) によって高信頼フィッシングとして検疫されたメッセージは、管理者のみが使用できます。 詳細については、「[ユーザーによる検疫済みメッセージの検索とリリース](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)」の表を参照してください。
- 配信グループまたはメール対応セキュリティ グループに送信されたメッセージの検疫通知は、すべてのグループ メンバーに送信されます。
- Microsoft 365 グループに送信されたメッセージの検疫通知は、「**グループの会話とイベントのコピーをグループ メンバーに送信する**」設定がオンになっている場合のみ、すべてのグループ メンバーに送信されます。

ユーザーが検疫通知を受け取ると、検疫されたメッセージごとに次の情報を使用できます。

- **送信者**: 検疫されたメッセージの送信者の電子メール アドレス。
- **件名**: 検疫されたメッセージの件名行。
- **日付**: メッセージが UTC で検疫された日付/時刻。

検疫通知でメッセージに使用できるアクションは、メッセージが検疫された理由と、関連付けられている検疫ポリシーのアクセス許可によって異なります。 詳細については、「[検疫ポリシーのアクセス許可の詳細](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#quarantine-policy-permission-details)」を参照してください。

- **メッセージを確認**: 隔離通知内のすべてのメッセージで利用できます。

    アクションを選択すると、検疫中のメッセージの詳細ポップアップが表示されます。 これは、 の **隔離** ページで https://security.microsoft.com/quarantine?viewid=Email タブに移動し、最初の列の横のチェック ボックス以外の行内の任意の場所をクリックしてメッセージを選択するのと同じ結果になります。 詳細については、「 [検疫済みメッセージの詳細を表示する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-quarantined-message-details)。

    ヒント

    [検疫ポリシーのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#quarantine-policy-permission-details)を使用して [メッセージの**確認**] ボタンを削除することはできません。
- **リリース**: **[フル アクセス]** アクセス許可グループ、または個別の **[受信者が検疫からメッセージをリリースできるようにする]** (*PermissionToRelease*) アクセス許可が設定された検疫ポリシーを使用する機能によって検疫されたメッセージで利用できます。 たとえば、DefaultFullAccessWithNotificationPolicy、NotificationEnabledPolicy、カスタム検疫ポリシーなどです。

    アクションを選択すると、メッセージが検疫から解放されたことを確認する情報 Web ページが開きます (たとえば、 **スパム メッセージは検疫から解放されました**)。 **検疫**ページの**メール**タブにあるメッセージの**リリース状態**の値は**リリース済み**です。 メッセージは、ユーザーの受信トレイ (またはメールボックス内の [受信トレイルール](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59) に応じて他のフォルダー) に配信されます。

    次のシナリオでは、検疫ポリシーの構成方法に関係なく、受信者は検疫されたメッセージを解放できません。

    - マルウェア対策ポリシーによってマルウェアとして検疫されたメッセージ。
    - 安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫されたメッセージ。
    - スパム対策ポリシーによって高信頼フィッシングとして検疫されたメッセージ。

    検疫ポリシーで受信者がメッセージを解放できる場合、これらの検疫されたメッセージのリリースのみを *要求* できます。
- **リリースの要求**: **[制限付きアクセス]** アクセス許可グループ、または個別の **[受信者が検疫からのメッセージのリリースを要求できるようにする]** (*PermissionToRequestRelease*) アクセス許可が設定された検疫ポリシーを使用する機能によって検疫されたメッセージで利用できます。 たとえば、カスタム検疫ポリシーなどです。

    アクションを選択すると、検疫からメッセージを解放する要求を確認する情報 Web ページが開きます (**メッセージ解放要求が開始されました。テナント管理者は、要求を承認するか拒否するかを決定**します。)。 **検疫** ページの **Email** タブにあるメッセージの **リリース状態** の値は、**リリースが要求されました** です。

    既定では、リリース要求は、Defender ポータル () の [アラート ポリシー] ページにある **[ユーザーが検疫済みメッセージのリリースを要求した]**https://security.microsoft.com/alertpoliciesv2の構成に従って、非表示の TenantAdmins ロール グループのメンバー (管理者特権を持つすべてのユーザー) に送信されます。
- **送信者のブロック**: **[送信者のブロック]** (*PermissionToBlockSender*) アクセス許可が設定されたカスタム検疫ポリシーを使用する機能によって検疫されたメッセージで利用できます。

    このアクションにより、情報 Web ページが開き、メッセージがユーザーのメールボックスの [ブロックされた送信者] リストに追加されたことを確認します (たとえば、 **スパム メッセージ送信者が検疫でブロックされました**)。

    受信拒否リストの詳細については、「[ユーザーからのメッセージをブロックする](https://support.microsoft.com/office/274ae301-5db2-4aad-be21-25413cede077#__toc304379667)」と「[PowerShell Exchange Online を使用してメールボックスのセーフリスト コレクションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#use-exchange-online-powershell-to-configure-the-safelist-collection-on-a-mailbox)」を参照してください。

    ヒント

    organizationは、引き続きブロックされた送信者からメールを受信できます。 送信者からのメッセージは、ユーザーの迷惑メール Email フォルダーまたは検疫に配信されます。 受信時に送信者からメッセージを削除するには、 [メール フロー ルール](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/mail-flow-rules) (トランスポート ルールとも呼ばれます) を使用して **メッセージをブロック**します。

[Image: 検疫通知のサンプルのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/quarantine-shared-mailbox-messages"} -->
## 共有メールボックスから検疫されたメッセージを表示および解放する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-shared-mailbox-messages
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: アクセス許可やアクセス方法など、Office 365のMicrosoft Defenderで共有メールボックスに送信された検疫済みメッセージを表示および管理する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

ユーザーは、[ユーザーとして検疫済みメッセージを検索して解放する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user) で説明されているように、自分が受信者の 1 人である検疫済みメッセージを管理できます。 ただし、「**Exchange Onlineの共有メールボックス**」の説明に従って、ユーザーがメールボックスに対してフル アクセスと送信または代理送信のアクセス許可を持っている[共有メールボックス](https://learn.microsoft.com/ja-jp/exchange/collaboration-exo/shared-mailboxes)はどうでしょうか。

以前は、共有メールボックスに送信された検疫済みメッセージをユーザーが管理するには、管理者が共有メールボックスに対して自動マッピングを有効のままにしておく必要があります (管理者が別のメールボックスにユーザーアクセス権を付与すると、既定で有効になっています)。 ただし、ユーザーがアクセスできるメールボックスのサイズと数によっては、Outlook がユーザーがアクセスできる *すべての* メールボックスを開こうとするため、パフォーマンスが低下する可能性があります。 アクセス可能なすべてのメールボックスを開こうとすると、Outlookのパフォーマンスが低下する可能性があるため、多くの管理者は[共有メールボックスの自動マッピングを削除](https://learn.microsoft.com/ja-jp/outlook/troubleshoot/profiles-and-accounts/remove-automapping-for-shared-mailbox)することを選択します。

これで、共有メールボックスに送信された検疫済みメッセージをユーザーが管理するために、自動マッピングは不要になりました。 共有メールボックスに送信された検疫済みメッセージにアクセスするには、次の 2 つの方法があります。

- 次のステートメントがすべて true の場合:

    - 管理者は [、検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy) 通知 (以前はエンド ユーザースパム通知) を許可するように検疫ポリシーを構成しました。
    - ユーザーは、共有メールボックスの検疫通知にアクセスできます。
    - ユーザーは、共有メールボックスに対するフル アクセス許可を持っています (直接、またはクラウド専用のセキュリティ グループを介して割り当てられます)。

    ユーザーは通知で **[確認**] を選択して、Microsoft Defender ポータルの検疫に移動できます。 検疫通知で **[確認** ] を選択すると、共有メールボックスに送信された検疫済みメッセージへのアクセスのみが許可されます。 共有メールボックス通知で [ **確認** ] を選択して検疫にアクセスすると、ユーザーは独自の検疫メッセージを管理できません。
- ユーザーは、[ [検疫されたメッセージを検索して解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user) する] ページを開き、[ **フィルター]** を選択して **受信者アドレス** (共有メールボックスのメール アドレス) で結果をフィルター処理できます。 メインの **[検疫** ] ページで、ユーザーは **[受信者** ] 列ヘッダーを選択して、共有メールボックスに送信されたメッセージで並べ替えることができます。

### 共有メールボックス検疫アクションの要件と制限事項

- 中国の 21Vianet が運営する Microsoft 365 では、検疫は現在、Microsoft Defender ポータルでは使用できません。 検疫は、従来の Exchange 管理センター (クラシック EAC) でのみ使用できます。
- *検疫ポリシーでは、*[サポートされている機能](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-2-assign-a-quarantine-policy-to-supported-features)に対してメッセージが検疫された理由に基づいて、検疫されたメッセージに対してユーザーが実行できる操作を定義します。 既定の検疫ポリシーでは、[検疫されたメッセージを [ユーザーとして検索して解放](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user#view-your-quarantined-messages)する] の [検疫されたメッセージの表示] テーブルに一覧表示されているように、メッセージを検疫したセキュリティ機能の履歴機能が適用されます。 管理者は、ユーザーの制限が少ない、または制限が厳しい機能を定義するカスタム検疫ポリシーを作成して適用できます。 詳細については、「 [検疫ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。
- 検疫されたメッセージに対して最初に操作するユーザーは、共有メールボックスを使用するすべてのユーザーのメッセージの運命を決定します。 たとえば、共有メールボックスに 10 人のユーザーがアクセスし、ユーザーが検疫メッセージの削除を決定した場合、メッセージは 10 人のユーザーすべてについて削除されます。 同様に、ユーザーがメッセージを解放することを決定した場合、そのメッセージは共有メールボックスに解放され、共有メールボックスの他のすべてのユーザーがアクセスできます。
- 現在、[ **送信者のブロック** ] ボタンは、共有メールボックスに送信された検疫済みメッセージの **[詳細]** ポップアップでは使用できません。
- 入れ子になったセキュリティ グループを使用して共有メールボックスへのアクセスを許可する場合は、入れ子になったグループのレベルを 2 つ以下にすることをお勧めします。 たとえば、グループ A はグループ B のメンバーであり、グループ C のメンバーです。共有メールボックスにアクセス許可を割り当てるには、グループ A にユーザーを追加せず、グループ C を共有メールボックスに割り当てないでください。
- ユーザーは、フル アクセス許可が直接またはクラウド専用セキュリティ グループを介して割り当てられている場合に、共有メールボックスに送信される検疫済みメッセージを管理できます。 現在、共有メールボックスの検疫管理は、オンプレミスの AD 同期グループではサポートされていません。 クラウドに同期されているオンプレミスの Active Directory グループを介してアクセス権が付与されると、ユーザーは "承認されていません" エラーを受け取ります。 サポートされているいずれかの方法を使用して、ユーザーがアクセス権を持っていることを確認します。
- 2022 年 7 月の時点で、ユーザー プリンシパル名 (UPN) とは異なるプライマリ SMTP アドレスを持つユーザーは、共有メールボックスの検疫されたメッセージにアクセスできる必要があります。
- [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で共有メールボックスの検疫済みメッセージを管理するには、[RecipientAddress](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinemessage) パラメーターの値に対して共有メールボックスのメール アドレスを持つ *Get-QuarantineMessage* コマンドレットを使用してメッセージを識別する必要があります。 たとえば、次のコマンドは、解放するメッセージを識別できるように、共有メールボックスの検疫済みメッセージを一覧表示します。

    ```powershell
    Get-QuarantineMessage -RecipientAddress officeparty@contoso.com
    ```

    **Get-QuarantineMessage** を実行した後、ユーザーは返された一覧から検疫されたメッセージを選択して、表示またはアクションを実行できます。

    次の PowerShell の例は、共有メールボックスに送信されたすべての検疫済みメッセージを示し、リスト内の最初のメッセージを検疫から解放します (リスト内の最初のメッセージは 0、2 番目は 1 など)。

    ```powershell
    $SharedMessages = Get-QuarantineMessage -RecipientAddress officeparty@contoso.com | select -ExpandProperty Identity
    $SharedMessages
    Release-QuarantineMessage -Identity $SharedMessages[0]
    ```

    構文とパラメーターの詳細については、次の記事を参照してください。

    - [Get-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinemessage)
    - [Get-QuarantineMessageHeader](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-quarantinemessageheader)
    - [プレビュー - 検疫メッセージ](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/preview-quarantinemessage)
    - [Release-QuarantineMessage](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/release-quarantinemessage)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/recommended-settings-for-eop-and-office365"} -->
## Microsoft 365 セキュリティ設定に関する推奨事項 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365
- Service: defender-office-365
- Article date: 2026-08-10
- Summary: Microsoft 365 の電子メールとコラボレーションのセキュリティ設定のベスト プラクティスは何ですか? 標準保護に関する現在の推奨事項は何ですか? より厳格にするためには何を使用する必要がありますか? また、Office 365にもMicrosoft Defenderを使用すると、どのような追加機能が得られますか?

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織には[組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)が含まれていますが、Office 365のMicrosoft Defenderは、Microsoft 365 の主要な電子メールおよびコラボレーション セキュリティ ソリューションです。

**Standard** と **Strict** の 2 つのセキュリティ レベルをお勧めします。 お客様の環境とニーズは異なりますが、これらのレベルのフィルター処理は、ほとんどの状況で不要なメールをユーザー メールボックスから除外するのに役立ちます。

Standardまたは厳密な設定をユーザーに自動的に適用するには、[事前設定されたセキュリティ ポリシーを使用します](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)。

この記事では、既定の脅威ポリシー設定と、ユーザーを保護するために推奨されるStandardと厳密な設定についても説明します。 テーブルには、Microsoft Defender ポータルと PowerShell Exchange Onlineの設定が含まれています。

注:

- 脅威ポリシーは、organizationのソース メール ドメインが正しく認証されている場合に最適です。 フィッシング対策またはその他の脅威ポリシーを調整する前に、各送信ドメインからの送信メールの [電子メール認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-about) 設定を確認します。

    - [Sender Policy Framework (SPF)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-spf-configure): ドメインに代わってメールを送信することを許可されるサービスを承認します。
    - [DomainKeys Identified Mail (DKIM)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure): メッセージを署名すると、受信者はメッセージが変更されておらず、署名ドメインによって承認されていることを確認できます。
    - [ドメイン ベースのメッセージ認証、レポート、および準拠 (DMARC)](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure): 認証に失敗したメッセージを処理する方法と、認証が表示される From: ドメインと一致するかどうかを受信者システムに伝えます。

    SPF、DKIM、または DMARC が見つからないか、正しく構成されていない場合、推奨される脅威ポリシー設定を使用しても、迷惑メール Email フォルダーまたは検疫に正当なメッセージが配信される可能性があります。 最初に認証を修正してから、ポリシー設定を確認して調整します。
- 構成アナライザーを使用して、カスタム脅威ポリシーの設定を推奨されるStandardまたは Strict 値と比較できます。 詳細については、「 [脅威ポリシーの構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)」を参照してください。
- PowerShell Office 365 高度な脅威保護 Recommended Configuration Analyzer (ORCA) モジュールは、管理者がこれらの設定の現在の値を見つけるのに役立ちます。 具体的には、 **Get-ORCAReport** コマンドレットは、スパム対策、フィッシング対策、およびその他のメッセージの検疫設定の評価を生成します。 ORCA モジュールは、 https://www.powershellgallery.com/packages/ORCA/でダウンロードできます。
- Microsoft 365 からのスパム フィルターの判定で不要な競合 (正と負の両方) を防ぐために、[Outlook の迷惑メール Emailフィルター] を **[自動フィルター処理なし**] に設定したままにすることをお勧めします。 詳細については、次の記事を参照してください。

    - [クラウド メールボックスで迷惑メール設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes)
    - [Outlook の迷惑メール設定について](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes#about-outlook-junk-email-settings)
    - [迷惑メール Email フィルターの保護レベルを変更する](https://support.microsoft.com/office/e89c12d8-9d61-4320-8c57-d982c8d52f6b)
    - [送信者の受信許可一覧を作成する](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)
    - [送信者の受信拒否一覧を作成する](https://learn.microsoft.com/ja-jp/defender-office-365/create-block-sender-lists-in-office-365)

### すべてのクラウド メールボックスの組み込みのセキュリティ機能

このセクション [の組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) は、クラウド メールボックスを持つすべての組織で使用できます。 次のサブセクションの表で説明されているように、Standard構成または Strict 構成をお勧めします。

#### マルウェア対策ポリシー設定

マルウェア対策ポリシーを作成して構成するには、「 [マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)」を参照してください。

検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

AdminOnlyAccessPolicy という名前のポリシーでは、 [この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表で説明されているように、マルウェアとして検疫されたメッセージの履歴機能が適用されます。

検疫ポリシーの構成方法に関係なく、ユーザーはマルウェアとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **保護の設定** |  |
| **一般的な添付ファイル フィルターを有効にする** (*EnableFileFilter*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)^\*^**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: 共通添付ファイル フィルターのファイルの種類の一覧については、「 [マルウェア対策ポリシーの一般的な添付ファイル フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#common-attachments-filter-in-anti-malware-policies)」を参照してください。^\*^ 一般的な添付ファイル フィルターは、Defender ポータルまたは PowerShell で作成する新しいマルウェア対策ポリシーと、2023 年 12 月 1 日以降に作成された組織の既定のマルウェア対策ポリシーで既定で **オン** になっています。 |
| 一般的な添付ファイル フィルター通知: **これらのファイルの種類が見つかった場合** (*FileTypeAction*) | 詳細を表示する<br>**既定値**: **配信不能レポート (NDR) を使用してメッセージを拒否する (**`Reject`)**Standard**: **配信不能レポート (NDR) を使用してメッセージを拒否する (**`Reject`)**Strict**: **配信不能レポート (NDR) を使用してメッセージを拒否する (**`Reject`) |
| **マルウェアの 0 時間自動消去を有効にする** (*ZapEnabled*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **検疫ポリシー** (*QuarantineTag*) | 詳細を表示する<br>**既定値**: AdminOnlyAccessPolicy**標準:**AdminOnlyAccessPolicy**厳格:**AdminOnlyAccessPolicy |
| **管理通知** |  |
| **内部送信者からの配信不能メッセージについて管理者に通知する** (*EnableInternalSenderAdminNotifications* と *InternalSenderAdminAddress*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`)**コメント**: この設定に関する具体的な推奨事項はありません。 |
| **外部送信者からの配信不能メッセージについて管理者に通知する** (*EnableExternalSenderAdminNotifications* と *ExternalSenderAdminAddress*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`)**コメント**: この設定に関する具体的な推奨事項はありません。 |
| **通知をカスタマイズする** | **コメント**: これらの設定に関する具体的な推奨事項はありません。 |
| **カスタマイズされた通知テキストを使用** する (*CustomNotifications*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`) |
| **送信者名** (*CustomFromName*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |
| **差出人アドレス** (*CustomFromAddress*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |
| **内部送信者からのメッセージの通知をカスタマイズする** | 詳細を表示する<br>**コメント**: これらの設定は、 **内部送信者からの未配信メッセージについて管理者に通知** する] が選択されている場合にのみ使用されます。 |
| **主語** (*CustomInternalSubject*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |
| **メッセージ** (*CustomInternalBody*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |
| **外部送信者からのメッセージの通知をカスタマイズする** | **コメント**: これらの設定は、 **外部送信者からの未配信メッセージについて管理者に通知** する] が選択されている場合にのみ使用されます。 |
| **主語** (*CustomExternalSubject*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |
| **メッセージ** (*CustomExternalBody*) | 詳細を表示する<br>**既定値**: 空白**Standard**: 空白**厳格:**空白 |

#### スパム対策ポリシー設定

スパム対策ポリシーを作成して構成するには、「 [スパム対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

スパム フィルター判定のアクションとして **[検疫メッセージ** ] を選択した場合は、[ **検疫ポリシーの選択** ] ボックスを使用できます。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

Defender ポータルでスパム対策ポリシーを作成するときにスパム フィルター判定のアクションを*検疫メッセージ*に**変更**した場合、既定では [**検疫ポリシーの選択**] ボックスは空白になります。 空白の値は、そのスパム フィルター判定の既定の検疫ポリシーが使用されることを意味します。 これらの既定の検疫ポリシーでは、 [この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表で説明されているように、メッセージを検疫したスパム フィルター判定の履歴機能が適用されます。 後でスパム対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。

管理者は、制限の厳しい機能または制限の少ない機能を持つ検疫ポリシーを作成または使用できます。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **一括メールのしきい値 & スパム プロパティ** |  |
| **一括メールのしきい値** (*BulkThreshold*) | 詳細を表示する<br>**既定値**: 7**標準**: 6**厳密**: 5**コメント**: 詳細については、「 [一括苦情レベル (BCL)」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about)を参照してください。 |
| **一括メールのスパム** (*MarkAsSpamBulkMail*) | 詳細を表示する<br>**既定値**: (`On`)**標準**: (`On`)**厳密**: (`On`)**コメント**: この設定は PowerShell でのみ使用できます。 |
| **スパム スコアの設定を増やす** | 詳細を表示する<br>**コメント**: これらの設定はすべて、高度なスパム フィルター (ASF) の一部です。 詳細については、この記事の「 スパム対策ポリシーの ASF 設定 」セクションを参照してください。 |
| **迷惑メールとしてマーク**の設定 | 詳細を表示する<br>**コメント**: これらの設定のほとんどは ASF の一部です。 詳細については、この記事の「 スパム対策ポリシーの ASF 設定 」セクションを参照してください。 |
| **特定の言語が含まれています** (*EnableLanguageBlockList* と *LanguageBlockList*) | 詳細を表示する<br>**既定値**: **オフ** (`$false` と空白)**Standard**: **オフ** (`$false`と空白)**厳密**: **オフ** (`$false` と空白)**コメント**: この設定に関する具体的な推奨事項はありません。 ビジネス ニーズに基づいて、特定の言語でメッセージをブロックできます。 |
| **これらのリージョンから** (*EnableRegionBlockList* と *RegionBlockList*) | 詳細を表示する<br>**既定値**: **オフ** (`$false` と空白)**Standard**: **オフ** (`$false`と空白)**厳密**: **オフ** (`$false` と空白)**コメント**: この設定に関する具体的な推奨事項はありません。 ビジネス ニーズに基づいて、特定のリージョンからのメッセージをブロックできます。 |
| **テスト モード** (*TestModeAction*) | 詳細を表示する<br>**既定値**: **なし** **Standard**: **なし** **厳格:** **なし** **コメント**: この設定は ASF の一部です。 詳細については、この記事の「 スパム対策ポリシーの ASF 設定 」セクションを参照してください。 |
| **アクション** |  |
| **スパム** 検出アクション (*SpamAction*) | 詳細を表示する<br>**既定値**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**Standard**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**厳格**: **隔離メッセージ** (`Quarantine`) |
| **スパム**の**検疫ポリシー** (*SpamQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準:**DefaultFullAccessPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、スパム検出が検疫されている場合にのみ意味があります。 |
| **信頼度の高いスパム** 検出アクション (*HighConfidenceSpamAction*) | 詳細を表示する<br>**既定値**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**標準**: **隔離メッセージ** (`Quarantine`)**厳格**: **隔離メッセージ** (`Quarantine`) |
| **高信頼スパム**の**検疫ポリシー** (*HighConfidenceSpamQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準**: DefaultFullAccessWithNotificationPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、信頼度の高いスパム検出が検疫されている場合にのみ意味があります。 |
| **フィッシング** 検出アクション (*PhishSpamAction*) | 詳細を表示する<br>**既定値**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)^\*^**標準**: **隔離メッセージ** (`Quarantine`)**厳格**: **隔離メッセージ** (`Quarantine`)**コメント**: ^\*^ 既定値は、既定のスパム対策ポリシーと PowerShell で作成した新しいスパム対策ポリシーの **[迷惑**メール Email フォルダーにメッセージを移動する] です。 既定値は、Defender ポータルで作成した新しいスパム対策ポリシーの **検疫メッセージ** です。 |
| **フィッシング**の**隔離ポリシー** (*PhishQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準**: DefaultFullAccessWithNotificationPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、フィッシング検出が検疫されている場合にのみ意味があります。 |
| **高信頼フィッシング** 検出アクション (*HighConfidencePhishAction*) | 詳細を表示する<br>**既定値**: **検疫メッセージ** (`Quarantine`)**標準**: **隔離メッセージ** (`Quarantine`)**厳格**: **隔離メッセージ** (`Quarantine`)**コメント**: 検疫ポリシーの構成方法に関係なく、高信頼フィッシングとして検疫された独自のメッセージをユーザーが解放することはできません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。 |
| **高信頼フィッシング**の**隔離ポリシー** (*HighConfidencePhishQuarantineTag*) | 詳細を表示する<br>**既定値**: AdminOnlyAccessPolicy**標準:**AdminOnlyAccessPolicy**厳格:**AdminOnlyAccessPolicy |
| **一括準拠レベル (BCL) を満たす、またはそれを上回る** (*BulkSpamAction*) | 詳細を表示する<br>**既定値**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**Standard**: **迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**厳格**: **隔離メッセージ** (`Quarantine`) |
| **一括準拠レベル (BCL) を満たす、またはそれを上回る**場合の**隔離ポリシー** (*BulkQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準:**DefaultFullAccessPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、一括検出が検疫されている場合にのみ意味があります。 |
| **一括移動が有効 (** 現在プレビュー中) (*BulkMovesEnabled*) | 詳細を表示する<br>**既定値**: **オフ** (`NotSet`)**Standard**: **オフ** (`NotSet`)**厳格**: **オフ** (`NotSet`)**コメント**: 詳細については、「 [BCL しきい値以下の一括メールをプロモーション フォルダーに配信する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about#deliver-bulk-mail-below-the-bcl-threshold-to-the-promotions-folder)」を参照してください。 |
| **アクションを実行する組織内メッセージ** (*IntraOrgFilterState*) | 詳細を表示する<br>**既定値**: **既定値** (既定値)**Standard**: **既定値** (既定値)**Strict**: **既定値** (既定値)**コメント**: **既定値** は、 **信頼度の高いフィッシング メッセージ**の選択と同じです。 現在、米国政府機関 (Microsoft 365 GCC、GCC High、DoD) では、 **既定値** は **[なし**] を選択した場合と同じです。 |
| **スパムを隔離にこの日数だけ保持する** (*QuarantineRetentionPeriod*) | 詳細を表示する<br>**既定値**: 15 日**Standard**: 30 日**厳格:** 30 日**コメント**: この値は、フィッシング対策ポリシーによって検疫されたメッセージにも影響します。 詳細については、「 [検疫の保持](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-about#quarantine-retention)」を参照してください。 |
| **スパムの安全性に関するヒントを有効にする** (*InlineSafetyTipsEnabled*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| フィッシング メッセージに対して 0 時間の自動消去 (ZAP) を有効にする (*PhishZapEnabled*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| スパム メッセージに対して ZAP を有効にする (*SpamZapEnabled*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **許可リスト & ブロックリスト** |  |
| 許可される送信者 (*AllowedSenders*) | 詳細を表示する<br>**既定値**: なし**Standard**: なし**厳格**: なし |
| 許可される送信者ドメイン (*AllowedSenderDomains*) | 詳細を表示する<br>**既定値**: なし**Standard**: なし**Strict**: なし**コメント**: 許可されたドメインの一覧にドメインを追加するのは不適切な考えです。 攻撃者は、通常ならフィルタで除外されるはずのメールをあなたに送信できるようになります。[スプーフィング インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence)と[テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#spoofed-senders-in-the-tenant-allowblock-list)を使用して、ドメインまたは外部ドメインの送信者のメール アドレスをスプーフィングしているユーザーを確認します。 |
| ブロックされた送信者 (*BlockedSenders*) | 詳細を表示する<br>**既定値**: なし**Standard**: なし**厳格**: なし |
| ブロックされた送信者ドメイン (*BlockedSenderDomains*) | 詳細を表示する<br>**既定値**: なし**Standard**: なし**厳格**: なし |

¹ [フル アクセス許可と検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#full-access-permissions-and-quarantine-notifications)で説明されているように、organizationでは DefaultFullAccessPolicy ではなく NotificationEnabledPolicy を使用する場合があります。 検疫通知は NotificationEnabledPolicy でオンになり、DefaultFullAccessPolicy ではオフになります。

##### スパム対策ポリシーの ASF 設定

スパム対策ポリシーの高度なスパム フィルター (ASF) 設定の詳細については、「スパム対策ポリシー [の高度なスパム フィルター (ASF) 設定」](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about)を参照してください。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **リモート サイトへのイメージ リンク** (*IncreaseScoreWithImageLinks*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **URL 内の数値 IP アドレス** (*IncreaseScoreWithNumericIps*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **URL を別のポートへリダイレクト** (*IncreaseScoreWithRedirectToOtherPort*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **.biz または .info Web サイトへのリンク** (*IncreaseScoreWithBizOrInfoUrls*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **空のメッセージ** (*MarkAsSpamEmptyMessages*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML にタグを埋め込む** (*MarkAsSpamEmbedTagsInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML の JavaScript または VBScript** (*MarkAsSpamJavaScriptInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML のフォーム タグ** (*MarkAsSpamFormTagsInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML のフレームタグまたは iframe タグ** (*MarkAsSpamFramesInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML の Web バグ** (*MarkAsSpamWebBugsInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **HTML のオブジェクト タグ** (*MarkAsSpamObjectTagsInHtml*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **機密性の高い単語** (*MarkAsSpamSensitiveWordList*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **SPF レコード: ハードフェイル** (*MarkAsSpamSpfRecordHardFail*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **送信者 ID フィルター処理のハード失敗** (*MarkAsSpamFromAddressAuthFail*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **バックスキャッター** (*MarkAsSpamNdrBackscatter*) | 詳細を表示する<br>**既定値**: オフ**推奨Standard**: オフ**推奨される厳格度**: オフ |
| **テスト モード** (*TestModeAction*) | 詳細を表示する<br>**既定値**: なし**推奨Standard**: なし**推奨される厳密:** なし**コメント**: アクションとして **テスト** をサポートする ASF 設定の場合、テスト モード アクションを **[なし]**、[ **既定の X ヘッダー テキストの追加]**、または [ **Bcc メッセージの送信** ] (`None`、 `AddXHeader`、または `BccMessage`) に構成できます。 詳細については、「 [ASF 設定を有効、無効、またはテストする](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-asf-settings-about#enable-disable-or-test-asf-settings)」を参照してください。 |

注:

ASF は、Exchange のメール フロー ルール (トランスポート ルールとも呼ばれます) がメッセージを処理した`X-CustomSpam:`*後*に、メッセージに X-header フィールドを追加します。そのため、メール フロー ルールを使用して、ASF によってフィルターされたメッセージを識別したり、それに対してアクションを実行したりすることはできません。

##### 送信スパム ポリシー設定

送信スパム ポリシーを作成して構成するには、「送信 [スパム フィルターの構成](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)」を参照してください。

サービスの既定の送信制限の詳細については、「 [送信制限](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1)」を参照してください。

注:

送信スパム ポリシーは、Standardまたは厳密な事前設定されたセキュリティ ポリシーの一部ではありません。 **[Standard**] と [**Strict**] の値は、作成した既定の送信スパム ポリシーまたはカスタム送信スパム ポリシーで**推奨される**値を示します。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **外部メッセージ制限を設定する** (*RecipientLimitExternalPerHour*) | 詳細を表示する<br>**既定値**: 0**推奨Standard**: 500**推奨される厳密:** 400**コメント**: 既定値 0 は、サービスの既定値を使用します。 |
| **内部メッセージ制限を設定する** (*RecipientLimitInternalPerHour*) | 詳細を表示する<br>**既定値**: 0**推奨Standard**: 1000**推奨される厳密:** 800**コメント**: 既定値 0 は、サービスの既定値を使用します。 |
| **毎日のメッセージ制限を設定** する (*RecipientLimitPerDay*) | 詳細を表示する<br>**既定値**: 0**推奨Standard**: 1000**推奨される厳密:** 800**コメント**: 既定値 0 は、サービスの既定値を使用します。 |
| **メッセージ制限に達したユーザーに対する制限** (*ActionWhenThresholdReached*) | 詳細を表示する<br>**既定値**: **ユーザーが次の日までメールを送信できないように制限する** (`BlockUserForToday`)**推奨Standard**: **ユーザーがメールを送信できないように制限**する (`BlockUser`)**推奨される厳格:** **ユーザーがメールを送信できないように制限** する (`BlockUser`) |
| **自動転送規則** (*AutoForwardingMode*) | 詳細を表示する<br>**既定値**: **自動 - システム制御** (`Automatic`)**推奨標準**:**オフ - 転送が無効(**`Off`)**推奨厳格:** **オフ - 転送が無効(**`Off`)**コメント**: **自動・システム制御** (`Automatic`)の挙動は組織によって異なります。 **オフの設定 - 自動**外部転送を明示的に無効にするために転送を無効にします(`Off`)。 詳細については、「 [外部メールの自動転送を制御する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding)」を参照してください。 |
| **これらの制限を超える送信メッセージのコピーをこれらのユーザーとグループに送信** する (*BccSuspiciousOutboundMail* と *BccSuspiciousOutboundAdditionalRecipients*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false` と空白)**推奨Standard**: 選択されていません (`$false`と空白)**推奨（厳密）:** 未選択（`$false` と空欄）**コメント**: この設定は、既定の送信スパム ポリシーでのみ機能します。 作成したカスタムの送信スパム ポリシーでは機能しません。Microsoft SecureScore の推奨事項:**Exchange Onlineスパム ポリシーが管理者に通知されるように設定されていることを確認し**、この値を構成することを提案します。 |
| **送信スパムの送信が原因で送信者がブロックされている場合は、これらのユーザーとグループに通知** します (*NotifyOutboundSpam* と *NotifyOutboundSpamRecipients*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false` と空白)**推奨Standard**: 選択されていません (`$false`と空白)**推奨（厳密）:** 未選択（`$false` と空欄）**コメント**: [\[メールの送信を制限されたユーザー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)] という名前の既定の**アラート ポリシー**は、ポリシーの制限を超えたためにユーザーがブロックされたときに、**TenantAdmins** グループ (**グローバル管理者**メンバー) のメンバーに既に電子メール通知を送信します。 手順については、「 [制限付きユーザーのアラート設定を確認する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users#verify-the-alert-settings-for-restricted-users)」を参照してください。送信スパム ポリシーのこの設定ではなく、アラート ポリシーを使用して管理者やその他のユーザーに通知することをお勧めしますが、Microsoft SecureScore の推奨事項「**Exchange Onlineスパム ポリシーが管理者に通知するように設定されていることを確認**する」では、この値を構成することを提案しています。 |

#### すべてのクラウド メールボックスのフィッシング対策ポリシー設定

このセクションで説明するフィッシング対策ポリシー設定は、クラウド メールボックスを持つすべての組織に含まれる [組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) の一部です。 これらの設定の詳細については、「 [スプーフィング設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)」を参照してください。 これらの設定を構成するには、「 [すべてのクラウド メールボックスのフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-eop-configure)」を参照してください。

スプーフィング設定は相互に関連していますが、[ **最初の連絡先の安全ヒントを表示** する] 設定には、スプーフィング設定に依存しません。

検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

Defender ポータルでフィッシング対策ポリシーを作成すると、[ **検疫ポリシーの適用** ] の値は選択されていませんが、検疫ポリシーを選択しない場合は DefaultFullAccessPolicy¹ という名前の検疫ポリシーが使用されます。 このポリシーは、 [この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表で説明されているように、スプーフィングとして検疫されたメッセージの履歴機能を適用します。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。

管理者は、制限の厳しい機能または制限の少ない機能を持つ検疫ポリシーを作成または使用できます。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **偽装** |  |
| **スプーフィング インテリジェンス***を有効にする (EnableSpoofIntelligence*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **アクション** |  |
| **メッセージがスプーフィングとして検出されたときに DMARC レコード ポリシー** を適用する (*HonorDmarcPolicy*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: この設定をオンにすると、DMARC TXT レコードのポリシー アクションが  または `p=quarantine` に設定されている場合に、送信者が明示的な `p=reject` チェックに失敗するメッセージの動作を制御します。 詳細については、「 [なりすまし保護と送信者 DMARC ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-protection-and-sender-dmarc-policies)」を参照してください。 |
| **メッセージがなりすましとして検出され、DMARC ポリシーが p=quarantine (***DmarcQuarantineAction*) として設定されている場合 | 詳細を表示する<br>**既定値**: **メッセージを検疫する** (`Quarantine`)**Standard**: **メッセージを検疫する** (`Quarantine`)**Strict**: **メッセージを検疫する** (`Quarantine`)**コメント**: このアクションは、 **スプーフィングがオンになっているときにメッセージが検出されたときに DMARC レコード ポリシーを適用する場合** にのみ意味があります。 |
| **メッセージがスプーフィングとして検出され、DMARC ポリシーが p=reject (***DmarcRejectAction*) として設定されている場合 | 詳細を表示する<br>**既定値**: **メッセージを拒否する** (`Reject`)**Standard**: **メッセージを拒否する** (`Reject`)**Strict**: **メッセージを拒否する** (`Reject`)**コメント**: このアクションは、 **スプーフィングがオンになっているときにメッセージが検出されたときに DMARC レコード ポリシーを適用する場合** にのみ意味があります。 |
| **スプーフィング インテリジェンスによってメッセージがスプーフィングとして検出された場合** (*AuthenticationFailAction*) | 詳細を表示する<br>**既定値**: **受信者の迷惑メール Email フォルダーにメッセージを移動**します (`MoveToJmf`)**Standard**: **受信者の迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**Strict**: **メッセージを検疫する** (`Quarantine`)**コメント**: この設定は、スプーフィング [インテリジェンスの分析情報](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spoofing-spoof-intelligence) に示すように自動的にブロックされた、または [テナント許可/ブロック リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-block-entries-for-spoofed-senders)で手動でブロックされたなりすまし送信者に適用されます。スプーフィング判定のアクションとして **[メッセージの検疫** ] を選択した場合は、[ **検疫ポリシーの適用** ] ボックスを使用できます。 |
| **検疫ポリシー** for **スプーフ** (*SpoofQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準:**DefaultFullAccessPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、なりすまし検出が検疫されている場合にのみ意味があります。 |
| **最初の接触安全ヒントを表示** する (*EnableFirstContactSafetyTips*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: 詳細については、「 [最初の連絡先の安全に関するヒント](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#first-contact-safety-tip)」を参照してください。 |
| **スプーフィングされた認証されていない送信者に対して (?) を表示** (*EnableUnauthenticatedSender*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: 未確認のなりすまし送信者について、Outlook の送信者の写真に疑問符 (?) を追加します。 詳細については、「 [認証されていない送信者インジケーター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#unauthenticated-sender-indicators)」を参照してください。 |
| **"via" タグを表示** する (*EnableViaTag*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: DKIM 署名または `chris@contoso.com via fabrikam.com` アドレスのドメインと異なる場合、From アドレスに via タグ () を追加します。詳細については、「 [認証されていない送信者インジケーター](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#unauthenticated-sender-indicators)」を参照してください。 |

¹ [フル アクセス許可と検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#full-access-permissions-and-quarantine-notifications)で説明されているように、organizationでは DefaultFullAccessPolicy ではなく NotificationEnabledPolicy を使用する場合があります。 検疫通知は NotificationEnabledPolicy でオンになり、DefaultFullAccessPolicy ではオフになります。

### Office 365セキュリティのMicrosoft Defender

Microsoft 365 サブスクリプションに Defender for Office 365が含まれている場合、またはアドオンとして Defender for Office 365を購入した場合は、次のサブセクションで説明するように追加のセキュリティ機能を利用できます。 Defender for Office 365機能に関する最新のニュースと情報については、「[Defender for Office 365の新機能](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new)」を参照してください。

重要

- Defender for Office 365 の既定のフィッシング対策ポリシーは、すべての受信者に対して[スプーフィング保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)とメールボックス インテリジェンスを提供します。 ただし、他の使用可能な 偽装保護 と フィッシングメールのしきい値設定 は、既定のポリシーでは構成されていません。 フィッシング対策保護機能をすべて有効にするには、次の 1 つ以上の手順を実行します。

    - Standard または Strict のいずれか、または両方の[プリセットのセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を有効にして使用し、その中でなりすまし保護を構成します。
    - 既定のフィッシング対策ポリシーを変更します。
    - カスタムフィッシング対策ポリシーを作成します。
- 既定の安全な添付ファイルポリシーや安全なリンクポリシーはありませんが、**組み込みの保護**プリセットセキュリティポリシーは、Standardプリセットセキュリティポリシー、厳密なプリセットセキュリティポリシー、またはカスタムの安全な添付ファイルまたは安全なリンクポリシーで定義されていないすべての受信者に安全な添付ファイル保護と安全なリンク保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。
- [SharePoint、OneDrive、および Microsoft Teams 向け Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) 保護と [Safe Documents](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about) 保護は、Safe Links ポリシーに依存しません。
- Office 365のMicrosoft DefenderのMicrosoft Teams保護設定は、事前設定されたセキュリティ ポリシー、カスタム脅威ポリシー、または既定の脅威ポリシーに依存しません。

次のサブセクションの表で説明されているように、Defender for Office 365のStandard構成または Strict 構成をお勧めします。

#### Office 365のMicrosoft Defenderのフィッシング対策ポリシー設定

クラウド メールボックスを持つすべての Microsoft 365 組織は、 前述のようにフィッシング対策保護を受けます。 ただし、Defender for Office 365には、フィッシング攻撃の防止、検出、修復に役立つより多くの機能と制御が含まれています。 これらのフィッシング対策ポリシーを作成して構成するには、「[defender for Office 365でフィッシング対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)」を参照してください。

##### Microsoft Defender for Office 365 でのフィッシング対策ポリシーのフィッシング メールのしきい値

この設定の詳細については、「Office 365の[Microsoft Defenderのフィッシング対策ポリシーでのフィッシングメールのしきい値](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#phishing-email-thresholds-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。 この設定を構成するには、「[Defender for Office 365でフィッシング対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)する」を参照してください。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **フィッシングメールのしきい値** (*PhishThresholdLevel*) | **既定値**: **1 - Standard** (`1`)**Standard**: **3 - より積極的 (**`3`)**厳密**: **4 - 最も積極的 (**`4`) |

##### Microsoft Defender for Office 365 のフィッシング対策ポリシーにおけるなりすましの設定

これらの設定の詳細については、「[Microsoft Defender for Office 365 のフィッシング対策ポリシーにおけるなりすましの設定](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)」を参照してください。 これらの設定を構成するには、「[Defender for Office 365でフィッシング対策ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure)する」を参照してください。

偽装判定のアクションとして **[メッセージの検疫** ] を選択した場合は、[ **検疫ポリシーの適用** ] ボックスを使用できます。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

Defender ポータルでフィッシング対策ポリシーを作成すると、[ **検疫ポリシーの適用** ] の値は選択されていませんが、検疫ポリシーを選択しない場合は DefaultFullAccessPolicy という名前の検疫ポリシーが使用されます。 このポリシーは、 [この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表で説明されているように、偽装として検疫されたメッセージの履歴機能を適用します。 後でフィッシング詐欺対策ポリシー設定を表示または編集すると、検疫ポリシー名が表示されます。

管理者は、制限の厳しい機能または制限の少ない機能を持つ検疫ポリシーを作成または使用できます。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **偽装** |  |
| ユーザー偽装保護: **ユーザーの保護を有効にする** (*EnableTargetedUserProtection* と *TargetedUsersToProtect*) | 詳細を表示する<br>**既定値**: 選択されていません (`$false` となし)**Standard**: 選択済み (`$true`と&lt;ユーザーのリスト&gt;)**完全一致**: 選択済み (`$true` と &lt; ユーザーの一覧&gt;)**コメント**: キー ロールにユーザー (メッセージ送信者) を追加することをお勧めします。 内部的には、保護された送信者は、CEO、CFO、およびその他の上級リーダーである可能性があります。 外部的には、保護された送信者には、評議会メンバーまたは取締役会が含まれる可能性があります。 |
| ドメイン偽装保護: **ドメインの保護を有効にする** | 詳細を表示する<br>**既定値**: 選択されていません**Standard**: 選択済み**厳密**: 選択済み |
| **所有しているドメインを含める** (*EnableOrganizationDomainsProtection*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **カスタム ドメインを含める** (*EnableTargetedDomainsProtection* と *TargetedDomainsToProtect*) | 詳細を表示する<br>**既定値**: オフ (`$false` なし)**Standard**: 選択済み（`$true`および&lt;ドメインの一覧&gt;）**Strict**: 選択済み (`$true`および&lt;ドメインのリスト&gt;)**コメント**: 所有していないが、頻繁に操作するドメイン (送信者ドメイン) を追加することをお勧めします。 |
| **信頼できる送信者とドメインを追加する** (*ExcludedSenders* と *ExcludedDomains*) | 詳細を表示する<br>**既定値**: なし**Standard**: なし**Strict**: なし**コメント**: 組織に応じて、なりすましの試みであると誤って識別される送信者またはドメインを追加することをお勧めします。 |
| **メールボックス インテリジェンスを有効にする** (*EnableMailboxIntelligence*) | 詳細を表示する<br>**既定値**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **偽装保護のインテリジェンスを有効にする** (*EnableMailboxIntelligenceProtection*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: この設定では、メールボックス インテリジェンスによる偽装検出に対して指定されたアクションを許可します。 |
| **アクション** |  |
| **メッセージがユーザー偽装として検出された場合** (*TargetedUserProtectionAction*) | 詳細を表示する<br>**既定値**: **アクションを適用しない** (`NoAction`)**Standard**: **メッセージを検疫する** (`Quarantine`)**Strict**: **メッセージを検疫する** (`Quarantine`) |
| **ユーザーのなりすましに対する検疫ポリシー** (*TargetedUserQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準**: DefaultFullAccessWithNotificationPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、ユーザー偽装の検出が検疫されている場合にのみ意味があります。 |
| **メッセージがドメイン偽装として検出された場合** (*TargetedDomainProtectionAction*) | 詳細を表示する<br>**既定値**: **アクションを適用しない** (`NoAction`)**Standard**: **メッセージを検疫する** (`Quarantine`)**Strict**: **メッセージを検疫する** (`Quarantine`) |
| **ドメインなりすましの隔離ポリシー** (*TargetedDomainQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準**: DefaultFullAccessWithNotificationPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、ドメイン偽装検出が検疫されている場合にのみ意味があります。 |
| **メールボックス インテリジェンスが偽装ユーザーを検出した場合** (*MailboxIntelligenceProtectionAction*) | 詳細を表示する<br>**既定値**: **アクションを適用しない** (`NoAction`)**Standard**: **受信者の迷惑メール Email フォルダーにメッセージを移動**する (`MoveToJmf`)**Strict**: **メッセージを検疫する** (`Quarantine`) |
| **メールボックス インテリジェンスのなりすまし**の**隔離ポリシー** (*MailboxIntelligenceQuarantineTag*) | 詳細を表示する<br>**既定値**: DefaultFullAccessPolicy¹**標準:**DefaultFullAccessPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**: 検疫ポリシーは、メールボックス インテリジェンス検出が検疫されている場合にのみ意味があります。 |
| **ユーザー偽装の安全ヒントを表示** する (*EnableSimilarUsersSafetyTips*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **ドメイン偽装の安全性ヒントを表示** する (*EnableSimilarDomainsSafetyTips*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **ユーザーのなりすましに含まれる通常とは異なる文字に関する安全性のヒントを表示** (*EnableUnusualCharactersSafetyTips*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |

¹ [フル アクセス許可と検疫通知](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#full-access-permissions-and-quarantine-notifications)で説明されているように、organizationでは DefaultFullAccessPolicy ではなく NotificationEnabledPolicy を使用する場合があります。 検疫通知は NotificationEnabledPolicy でオンになり、DefaultFullAccessPolicy ではオフになります。

##### Defender for Office 365のすべてのクラウド メールボックスのフィッシング対策ポリシー設定

前に説明したすべてのクラウド メールボックスのフィッシング対策ポリシー設定は、Defender for Office 365でも使用できます。

#### 安全な添付ファイルの設定

Defender for Office 365の安全な添付ファイルには、安全な添付ファイル ポリシーとは関係のないグローバル設定と、各安全な添付ファイル ポリシーに固有の設定が含まれます。 詳細については、「Office 365の[Microsoft Defenderの安全な添付ファイル」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)参照してください。

既定の安全な添付ファイル ポリシーはありませんが、**組み込みの保護**プリセット セキュリティ ポリシーは、Standardまたは厳密な事前設定されたセキュリティ ポリシーまたはカスタムの安全な添付ファイル ポリシーで定義されていないすべての受信者に安全な添付ファイル保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

##### 安全な添付ファイルのグローバル設定

注:

安全な添付ファイルのグローバル設定は**、組み込みの保護**プリセット セキュリティ ポリシーによって設定されますが、**Standard**または**厳密な**事前設定されたセキュリティ ポリシーでは設定されません。 いずれの方法でも、管理者は、これらのグローバルな安全な添付ファイル設定をいつでも変更できます。

次の表の **[既定値]** 列には、 **組み込みの保護** プリセット セキュリティ ポリシーが存在する前の値が示されています。 **[組み込みの保護**] 列には、**組み込みの保護**プリセット セキュリティ ポリシーによって設定された値が表示されます。これも推奨値です。

これらの設定を構成するには、「[Microsoft 365 E5で SharePoint、OneDrive、Microsoft Teamsおよび](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)[安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)の安全な添付ファイルを有効にする」を参照してください。

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、[これらの設定に Set-AtpPolicyForO365](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atppolicyforo365) コマンドレットを使用します。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **SharePoint、OneDrive、Microsoft Teamsの Defender for Office 365を有効にする** (*EnableATPForSPOTeamsODB*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**組み込みの保護**: オン (`$true`)**コメント**: ユーザーが悪意のあるファイルをダウンロードできないようにするには、「 [SharePoint Online PowerShell を使用してユーザーが悪意のあるファイルをダウンロードできないようにする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure#step-2-recommended-use-sharepoint-online-powershell-to-prevent-users-from-downloading-malicious-files)」を参照してください。 |
| **Office クライアントの安全なドキュメントを有効にする** (*EnableSafeDocs*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**組み込みの保護**: オン (`$true`)**コメント**: この機能は、Defender for Office 365に含まれていないライセンス (Microsoft 365 A5やMicrosoft Defender スイートなど) でのみ使用でき、意味があります。 詳細については、「[Microsoft 365 A5の安全なドキュメント」または「E5 セキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)」を参照してください。 |
| **安全なドキュメントがファイルを悪意のあるものとして識別した場合でも、保護されたビューをクリックできるようにします** (*AllowSafeDocsOpen*) | 詳細を表示する<br>**既定値**: オフ (`$false`)**組み込みの保護**: オフ (`$false`)**コメント**: この設定は安全なドキュメントに関連しています。 |

##### 安全な添付ファイル ポリシー設定

これらの設定を構成するには、「[Defender for Office 365で安全な添付ファイル ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)」を参照してください。

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、これらの設定に [New-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safeattachmentpolicy) コマンドレットと [Set-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safelinkspolicy) コマンドレットを使用します。

注:

前述のように、既定の安全な添付ファイルポリシーはありませんが、**組み込みの保護**プリセット セキュリティ ポリシーは、Standardの事前設定されたセキュリティ ポリシー、厳密な事前設定されたセキュリティ ポリシー、またはカスタムの安全な添付ファイル ポリシーで定義されていないすべての受信者に安全な添付ファイル保護を提供します。

次 **の表のカスタム列の既定値** は、作成した新しい安全な添付ファイル ポリシーの既定値を参照します。 残りの列は、対応する事前設定されたセキュリティ ポリシーで構成されている値 (特に記載がない限り) を示します。

検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

AdminOnlyAccessPolicy という名前のポリシーでは、 [この記事](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)の表で説明されているように、マルウェアとして検疫されたメッセージの履歴機能が適用されます。

検疫ポリシーの構成方法に関係なく、安全な添付ファイルによってマルウェアまたはフィッシングとして検疫された独自のメッセージをユーザーが解放することはできません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **Safe Attachments の不明なマルウェアへの対応** (*有効* と *アクション*) | 詳細を表示する<br>**カスタムでの既定**: **オフ** (`-Enable $false` と `-Action Block`)**組み込みの保護**: **ブロック** (`-Enable $true` と `-Action Block`)**標準**: **ブロック** (`-Enable $true` と `-Action Block`)**厳格**: **ブロック** (`-Enable $true` と `-Action Block`)**コメント**: *Enable* パラメーターが$falseされている場合、 *Action* パラメーターの値は関係ありません。 |
| **検疫ポリシー** (*QuarantineTag*) | 詳細を表示する<br>**カスタムの既定値**: AdminOnlyAccessPolicy**組み込みの保護機能**: AdminOnlyAccessPolicy**標準:**AdminOnlyAccessPolicy**厳格:**AdminOnlyAccessPolicy |
| **検出された添付ファイルを含む添付ファイルをリダイレクトする** : **リダイレクトを有効にする** (*Redirect* と *RedirectAddress*) | 詳細を表示する<br>**既定のカスタム**: 選択されておらず、電子メール アドレスが指定されていません。 (`-Redirect $false` と *RedirectAddress* が空白)**組み込みの保護**: 選択されておらず、電子メール アドレスが指定されていません。 (`-Redirect $false` と *RedirectAddress* が空白)**Standard**: 選択されておらず、電子メール アドレスが指定されていません。 (`-Redirect $false` と *RedirectAddress* が空白)**厳密**: 選択されておらず、電子メール アドレスが指定されていません。 (`-Redirect $false` と *RedirectAddress* が空白)**コメント**: メッセージのリダイレクトは、 **安全な添付ファイルの不明なマルウェア応答** の値が **Monitor** (`-Enable $true` および `-Action Allow`) の場合にのみ使用できます。 |
| **スキャンできない暗号化された添付ファイルを含むメッセージをブロックする** | このセクションおよび以下の設定は、 **Safe Attachmentsの未知マルウェア応答** 値が **「ブロック** (`-Enable $true` および `-Action Block`)」の場合のみ利用可能です。 |
| **スキャンされていない添付ファイルをブロックする** (*EnableBlockingEncryptedAttachments*) | 詳細を表示する<br>**カスタムでの既定値**: 未選択 (`$false`)**組み込み保護**: 選択されていません (`$false`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`) |
| **これらの添付タイプを除外してください** (*ExcludedTypesFromBlockingEncryptedAttachments*) | 詳細を表示する<br>**カスタムのデフォルト**:選択なし(`{}`)**内蔵保護:**選択なし(`{}`)**標準:**選択なし(`{}`)**厳格**:選択なし(`{}`) |
| **隔離ポリシー** (*QuarantineTagForBlockingEncryptedAttachments*) | 詳細を表示する<br>**カスタムでのデフォルト**:DefaultFullAccessWithNotificationPolicy**組み込み保護**:DefaultFullAccessWithNotificationPolicy**標準**: DefaultFullAccessWithNotificationPolicy**厳格**: DefaultFullAccessWithNotificationPolicy**コメント**:この隔離ポリシーは、スキャンできない暗号化(パスワード保護)添付ファイルを含むため、安全な添付ファイルで隔離されたメッセージにのみ適用されます。 |

#### セーフ リンク ポリシーの設定

安全なリンク保護の詳細については、「[Defender for Office 365の安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)」を参照してください。

既定の安全なリンク ポリシーはありませんが、**組み込みの保護**プリセット セキュリティ ポリシーは、Standardの事前設定されたセキュリティ ポリシー、厳密な事前設定されたセキュリティ ポリシー、またはカスタムの安全なリンク ポリシーで定義されていないすべての受信者に安全なリンク保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

安全なリンクポリシー設定を構成するには、「[Office 365のMicrosoft Defenderで安全なリンク ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)」を参照してください。

[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)では、安全なリンクポリシー設定に [New-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safelinkspolicy) コマンドレットと [Set-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safelinkspolicy) コマンドレットを使用します。

注:

**カスタム列の既定値**は、作成する新しい安全なリンク ポリシーの既定値を参照します。 残りの列は、対応する事前設定されたセキュリティ ポリシーで構成された値を示します。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **URL & クリック保護設定** |  |
| **電子メール** | **コメント**: このセクションの設定は、URL の書き換えと電子メール メッセージのクリック保護の時間に影響します。 |
| **オン: 安全なリンクは、ユーザーがメール内のリンクをクリックしたときに、既知の悪意のあるリンクのリストを確認します URL は既定で書き換えられます。** (*EnableSafeLinksForEmail*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **organization内で送信された電子メール メッセージに安全なリンクを適用**する (*EnableForInternalSenders*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込みの保護**: 選択されていません (`$false`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **ファイルを指す疑わしいリンクとリンクのリアルタイム URL スキャンを適用する** (*ScanUrls*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **メッセージを配信する前に URL スキャンが完了するまで待機** します (*DeliverMessageAfterScan*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **URL を書き換えない、安全なリンク API のみを使用してチェックを行う** (*DisableURLRewrite*) | 詳細を表示する<br>**カスタム内の既定**: 選択済み (`$false`)^\*^**組み込み保護**: 選択 (`$true`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`)**コメント**: ^\*^ Defender ポータルで作成された新しいポリシーでは、この設定が既定で選択されています。 PowerShell で作成された新しいポリシーでは、既定値は `$false`。 |
| **メールで次の URL を書き換えないでください** (*DoNotRewriteUrls*) | 詳細を表示する<br>**カスタムの既定値**: 空白**組み込みの保護**: 空白**Standard**: 空白**厳格:**空白**コメント**: この設定に関する具体的な推奨事項はありません。**注**: 安全なリンクは、メール フロー中に "次の URL を書き換えない" リストのエントリをスキャンまたはラップしません。 **URL がクリーンであることを確認したら**、URL を報告し、[**この URL を許可する**] を選択して、許可エントリをテナント許可/ブロック リストに追加して、メール フロー中*や*クリック時に安全なリンクによって URL がスキャンまたはラップされないようにします。 手順については、「 [Microsoft に適切な URL を報告する」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)参照してください。 |
| **Teams** | **コメント**: このセクションの設定は、Microsoft Teamsでのクリック保護の時間に影響します。 |
| **オン: 安全なリンクは、ユーザーがMicrosoft Teams内のリンクをクリックしたときに、既知の悪意のあるリンクの一覧を確認します。 URL は書き換えされません。** (*EnableSafeLinksForTeams*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **Office 365 アプリ** | **コメント**: このセクションの設定は、Office アプリのクリック保護の時間に影響します。 |
| **オン: 安全なリンクは、ユーザーが Microsoft Office アプリのリンクをクリックしたときに、既知の悪意のあるリンクの一覧を確認します。 URL は書き換えされません。** (*EnableSafeLinksForOffice*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`)**コメント**: サポートされているOffice 365デスクトップおよびモバイル (iOS および Android) アプリで安全なリンクを使用します。 詳細については、「 [Office アプリの安全なリンク設定」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#safe-links-settings-for-office-apps)参照してください。 |
| **クリック保護設定** |  |
| **ユーザーのクリックを追跡する** (*TrackClicks*) | 詳細を表示する<br>**カスタムでの既定**: 選択済み (`$true`)**組み込み保護**: 選択 (`$true`)**Standard**: 選択済み (`$true`)**厳密**: 選択済み (`$true`) |
| **ユーザーが元の URL をクリックできるようにする** (*AllowClickThrough*) | 詳細を表示する<br>**カスタム内の既定**: 選択済み (`$false`)^\*^**組み込み保護**: 選択 (`$true`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`)**コメント**: ^\*^ Defender ポータルで作成された新しいポリシーでは、この設定が既定で選択されています。 PowerShell で作成された新しいポリシーでは、既定値は `$false`。 |
| **通知ページと警告ページに組織のブランドを表示** (*EnableOrganizationBranding*) | 詳細を表示する<br>**カスタムでの既定値**: 未選択 (`$false`)**組み込み保護**: 選択されていません (`$false`)**Standard**: 選択されていません (`$false`)**厳密**: 選択されていません (`$false`)**コメント**: この設定に関する具体的な推奨事項はありません。この設定を有効にする前に、「[organizationの Microsoft 365 テーマをカスタマイズ](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/customize-your-organization-theme)する」の手順に従って会社のロゴをアップロードする必要があります。 |
| **Notification** |  |
| **ユーザーに通知する方法** (*CustomNotificationText* と *UseTranslatedNotificationText*) | 詳細を表示する<br>**既定のカスタム**: **既定の通知テキスト** (空白と `$false`) を使用します**組み込み保護**: **既定の通知テキストを使用**（空欄と `$false`）**Standard**: **既定の通知テキストを使用**する (空白と`$false`)**Strict**: **既定の通知テキストを使用** します (空白と `$false`)**コメント**: この設定に関する具体的な推奨事項はありません。[ **カスタム通知テキストを使用する** (`-CustomNotificationText "<Custom text>"`)] を選択して、カスタマイズされた通知テキストを入力して使用できます。 カスタム テキストを指定する場合は、[ **自動ローカライズに Microsoft 翻訳ツール を使用** する (`-UseTranslatedNotificationText $true`)] を選択して、テキストをユーザーの言語に自動的に翻訳することもできます。 |

#### Microsoft Defender for Office 365 における Microsoft Teams の保護設定

Microsoft Teams保護の詳細については、「[Microsoft TeamsのOffice 365サポートのMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)」を参照してください。

[Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) では、Microsoft Teams の保護設定に [New-TeamsProtectionPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-teamsprotectionpolicy) コマンドレットと [Set-TeamsProtectionPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-teamsprotectionpolicy) コマンドレットを使用します。

注:

Microsoft Teams保護は、Standardまたは厳密な事前設定されたセキュリティ ポリシー、カスタム脅威ポリシー、または既定の脅威ポリシーの一部ではありません。 **Standard**と **Strict** の値は**、推奨される**値を示します。

| セキュリティ機能名 | 詳細 |
| --- | --- |
| **ゼロ時間自動削除 (ZAP)** (*ZapEnabled*) | 詳細を表示する<br>**既定値**: **オン** (`$true`)**Standard**: **オン** (`$true`)**厳格**: **オン** (`$true`) |
| **検疫ポリシー** |  |
| **マルウェア** (*MalwareQuarantineTag*) | 詳細を表示する<br>**既定値**: AdminOnlyAccessPolicy**標準:**AdminOnlyAccessPolicy**厳格:**AdminOnlyAccessPolicy |
| **高信頼フィッシング** (*HighConfidencePhishQuarantineTag*) | 詳細を表示する<br>**既定値**: AdminOnlyAccessPolicy**標準:**AdminOnlyAccessPolicy**厳格:**AdminOnlyAccessPolicy |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/remediate-malicious-email-delivered-office-365"} -->
## Office 365で配信された悪意のあるメールを修復する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/remediate-malicious-email-delivered-office-365
- Service: defender-office-365
- Article date: 2025-09-16
- Summary: 脅威への対処

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

修復とは、脅威に対して所定のアクションを実行することを意味します。 組織に送信された悪意のあるメールは、システムによって[ゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)で削除することも、セキュリティ チームによって[修復アクション](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)（*受信トレイに移動*、*迷惑メールに移動*、*削除済みアイテムに移動*、*ソフト削除*、または*ハード削除* など）で対処することもできます。 Office 365 プラン 2 (Microsoft 365 A5/E5/E5 に含まれる) のMicrosoft Defenderを使用すると、セキュリティ チームは、手動および自動調査を通じて、電子メールとコラボレーション機能の脅威を修復できます。

### 開始する前に知っておくべきこと

- サービスの安定性とパフォーマンスを確保するのに役立つ大規模な修復には調整制限があります。

    - **組織の制限**: アクティブな同時電子メール修復の最大数は 50 です。 制限に達すると、一部のアクションが完了するまで新しい修復はトリガーされません。
    - **Emailメッセージの制限**: アクティブな修復に 100 万を超える電子メール メッセージが含まれる場合、新しい電子メールの修復は許可されません。
    - **修復措置における受信者要件**:
        - 選択した受信者の合計割合は、修復の電子メール メッセージの合計数の少なくとも 40% である必要があります。 修復で 5,000 件の電子メール メッセージを削除する必要がある場合、修復は少なくとも 2,000 人の受信者を対象にする必要があります。 エクスプローラー (脅威エクスプローラー) は、各受信者を一意の電子メール メッセージとしてカウントします。 たとえば、Threat エクスプローラー は、5 つのアドレスに送信されたメッセージを 5 つのメッセージとしてカウントします。
        - 受信者数が電子メール メッセージの合計数の 40% 未満の場合、修復を使用して、1 人の受信者に送信された 1,000 を超えるメッセージを削除することはできません。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 管理者は電子メール メッセージに対して必要なアクションを実行できますが、それらのアクションを承認するには **、検索と消去** の役割が必要です。 **検索および消去**ロールを割り当てるには、次のオプションがあります。

    - [Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ** な場合。Defender ポータルにのみ影響し、PowerShell には影響しません）: **セキュリティ運用/セキュリティ データ/メールとコラボレーションの高度なアクション (管理)**。
    - [Microsoft Defender ポータルでの電子メールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions): **Organization Management** または **Data Investigator** ロール グループのメンバーであること。 または、[検索ロールと消去](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)ロールが割り当てられた**新しいロール グループを作成**し、ユーザーをカスタム ロール グループに追加できます。
- **自動調査** が https://security.microsoft.com/securitysettings/endpoints/integration で有効になっていることを確認します。

### 手動修復と自動修復

*手動ハンティング*は、セキュリティ チームがエクスプローラー [(脅威エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) の検索機能とフィルター処理機能を使用して脅威を手動で特定するときに発生します。 修復が必要な一連のメールを特定した後、電子メール ビュー ([マルウェア](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)、*フィッシング*、または*すべてのメール*) を使用して*、手動*の電子メールの修復をトリガーできます。

[Image: 日付別のエクスプローラー (脅威エクスプローラー) での手動ハンティングのスクリーンショット。]

セキュリティ チームは、[エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用して、いくつかの方法で電子メールを選択できます。

- 手動でメールを選択する: さまざまなビューでフィルターを使用します。 修復するには、最大 100 件のメールを選択します。
- クエリの選択: 上部の [すべて選択] ボタンを使用して、クエリ全体 **を選択** します。 アクション センターのメール送信の詳細にも、同じクエリが表示されます。 顧客は、エクスプローラーから最大 200,000 件のメールを送信できます。
- 除外を含むクエリの選択: セキュリティ運用チームが、クエリ全体を選択し、クエリから特定のメールを手動で除外することで、メールを修復したい場合があります。 これを行うには、管理者は **[すべての**チェックを選択] ボックスを使用し、下にスクロールしてメールを手動で除外できます。 クエリでは、最大 200,000 件のメールを保持できます。

エクスプローラーでメールが選択されたら、直接アクションを実行するか、アクションの電子メールをキューに入れて修復を開始できます。

- 直接承認: 適切なアクセス許可を持つセキュリティ担当者によって *、受信トレイへの移動*、 *迷惑メールへの移動*、 *削除済みアイテムへの移動*、 *論理的な削除*、 *またはハード削除* などのアクションがセキュリティ担当者によって選択され、修復の次の手順に従うと、修復プロセスが選択したアクションの実行を開始します。

    注:

    修復が開始されると、アラートと調査が並列で生成されます。 アラートがアラート キューに表示され、"管理者によって送信された管理アクション" という名前が付けられます。これは、セキュリティ担当者がエンティティを修復するアクションを実行したことを示唆しています。 アクションを実行したユーザーの名前、調査リンクのサポート、時刻などの詳細が表示されます。エンティティに対して修復のような過酷なアクションが実行されるたびに、非常に適切に把握できます。 これらのアクションはすべて、[&gt;&gt;。
- 2 段階認証: 適切なアクセス許可を持っていない管理者、またはアクションの実行を待機する必要がある管理者は、"修復に追加" アクションを実行できます。 この場合、対象となるメールが修復コンテナーに追加されます。 修復を実行する前に承認が必要です。

**[自動調査と応答](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)**アクションは、アラートまたはエクスプローラーからのセキュリティ運用チームによってトリガーされます。 これらの結果には、セキュリティ運用チームによって承認する必要がある推奨される修復アクションが含まれる場合があります。 これらのアクションは、自動調査の [ **アクション** ] タブに含まれます。

[Image: ZAP の実行時刻を示す Zapped ページ上のマルウェア付きメール。]

エクスプローラー、高度なハンティング、または自動調査で作成されたすべての修復 (直接承認) は、Microsoft Defender ポータルのアクション センターの [**アクション & 申請**&gt;**アクション センター**&gt;**History** タブ (https://security.microsoft.com/action-center/history) に表示されます。

2 段階の承認プロセスを使用した承認待ちの手動アクション (1 人のセキュリティ操作チーム メンバーによって修復に追加され、別のセキュリティ操作チーム メンバーによって確認および承認された) は、[ **Actions & Submissions**&gt;**Action center**&gt;**Pending** タブ (https://security.microsoft.com/action-center/pending) に表示されます。 承認後、[ **Actions & Submissions**&gt;**Action center**&gt;**History** タブ (https://security.microsoft.com/action-center/history) に表示されます。

[Image: 統合アクション センターには、30 日間の修復アクションが表示されます。]

[統合アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)には、過去 30 日間の修復アクションが表示されます。 エクスプローラーによって実行されたアクションは、修復の作成時にセキュリティ運用チームが指定した名前と、承認 ID である調査 ID によって一覧表示されます。 自動調査によって実行されるアクションには、 *Zap 電子メール クラスター*など、調査をトリガーした関連アラートで始まるタイトルがあります。

任意の修復項目を開くと、修復名、承認 ID、調査 ID、作成日、説明、状態、アクション ソース、アクションの種類、決定者、状態など、その詳細を確認できます。 また、アクションの詳細、電子メール クラスターの詳細、アラート、インシデントの詳細を含むサイド ウィンドウも開きます。

- **[調査] ページを開く**: より少ない詳細とタブを含む管理者調査を開きます。 関連アラート、修復用に選択されたエンティティ、実行されたアクション、修復状態、エンティティ数、ログ、アクションの承認者などの詳細が表示されます。 管理者が手動で行った調査を追跡し、管理者によって行われた選択の詳細が含まれます。調査とアラートに対処する必要はありません (既に承認済み状態です)。
- **Email数**: エクスプローラー経由で送信された電子メール メッセージの数を表示します。 これらのメッセージは、アクション可能であるか、アクション可能でない場合があります。
- **アクション ログ**: 成功、失敗、既に移行先にある修復状態の詳細が表示されます。

    [Image: [受信トレイに移動] オプションを開いた状態のアクション センター。]

    - **アクション可能**: 次のクラウド メールボックスの場所にあるEmailを操作して移動できます。

        - 受信トレイ
        - 迷惑メール^\*^
        - 削除済みアイテム フォルダー^\*^
        - 回復可能なアイテム\Deletions フォルダー (ソフト削除されたアイテム)^\*^
        - 隔離

        ^\*^ 検疫済みアイテムには使用できません。
    - **操作不可**: 次の場所のEmailは、修復アクションで操作または移動できません。

        - ハード削除されたフォルダー
        - オンプレミス/外部
        - 失敗/ドロップ
        - 不明
    - **サポートされている移動アクションと削除アクションの種類**:

        - **迷惑メール フォルダーに移動**する: ユーザーの迷惑メール Email フォルダーにメッセージを移動します。
        - **受信トレイに移動**する: ユーザーの受信トレイ フォルダーにメッセージを移動します。
        - **削除済みアイテムに移動**する: メッセージをユーザーの [削除済みアイテム] フォルダーに移動します。
        - **論理的な削除**: 削除済みアイテム フォルダーからメッセージを削除します ([回復可能なアイテム]\[削除] フォルダーに移動します)。 メッセージは、ユーザーと管理者が回復できます。

            **送信者のコピーを削除**: 送信者が組織である場合は、送信者の [送信済みアイテム] フォルダーからメッセージをソフト削除することも試みます。
        - **ハード削除**: 削除されたメッセージと、会議出席依頼メッセージの対応する予定表エントリを消去します。 管理者は、単一アイテムの回復を使用して、ハード削除されたアイテムを回復できます。 ハード削除済みアイテムと論理的に削除されたアイテムの詳細については、「 [論理的に削除されたアイテムとハード削除されたアイテム](https://learn.microsoft.com/ja-jp/compliance/assurance/assurance-exchange-online-data-deletion#soft-deleted-and-hard-deleted-items)」を参照してください。 [Microsoft Defender統合ロール ベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を使用する場合は、メッセージをハード削除するための**電子メールとコラボレーションのコンテンツ (読み取り)** アクセス許可も必要です。

    注:

    米国政府機関 (Microsoft 365 GCC、GCC High、DoD) の管理者は、 **論理的な削除**、 **迷惑メール フォルダーへの移動**、 **削除済みアイテムへの移動**、 **ハード削除**、 **および受信トレイへの移動を**実行できます。 [ **送信者のコピーを削除** する] アクションと [検疫フォルダーから **受信トレイに移動** ] は使用できません。 また、アクション ログは、https://security.microsoft.com/threatincidentsの**アクション センター**ではなく、https://security.microsoft.com/action-centerでのみ使用できます。

    疑わしいメッセージは、修復可能または修復不可のいずれかに分類されます。 ほとんどの場合、修復可能なメッセージと修復不可能なメッセージの合計は、送信されたメッセージの合計数と等しくなります。 ただし、システムの遅延、タイムアウト、またはメッセージの期限切れのため、合計が一致しない可能性があります。 メッセージは、organizationのエクスプローラー保有期間に基づいて期限切れになります。

    組織の Explorer の保持期間経過後に古いメッセージの修復対応を行っているのでない限り、件数の不一致が見られる場合は、アイテムの修復対応を再試行することをお勧めします。 システムの遅延の場合、修復の更新は通常、数時間以内に更新されます。

    Explorer での組織のメール保持期間が 30 日で、29～30 日前までさかのぼるメールに対して修正措置を行っている場合、メール送信数の合計が必ずしも一致しないことがあります。 電子メールは、既に保持期間の外に移動し始めている可能性があります。

    修復がしばらく "進行中" 状態で停止している場合は、システムの遅延が原因である可能性があります。 修復には数時間かかる場合があります。 一部のメールは、システムの遅延のために修復の開始時にクエリが含まれていない可能性があるため、メール送信数にバリエーションが表示される場合があります。 このような場合は、修復を再試行することをお勧めします。

    ヒント

    最適な結果を得るには、50,000 以下のバッチで修復を行う必要があります。

    修復中は、修復可能な電子メール メッセージのみが処理されます。 Microsoft 365 では、クラウド メールボックスに保存されていないため、修復できないメールは修復できません。

    管理者は、必要に応じて [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files) 中のメールに対してアクションを実行できますが、手動で消去されていないメールは検疫から期限切れになります。 既定では、悪意のあるコンテンツのために検疫されたメールにはユーザーがアクセスできないため、セキュリティ担当者は検疫の脅威を取り除くためのアクションを実行する必要はありません。 メールがオンプレミスまたは外部の場合は、疑わしいメールに対処するためにユーザーに連絡できます。 または、管理者は、削除のために個別の電子メール サーバー/セキュリティ ツールを使用できます。 これらの電子メールは、*配信場所 = エクスプローラーのオンプレミス*外部フィルターを適用することで識別できます。 失敗または削除されたメール、またはユーザーがアクセスできないメールの場合、これらのメールはメールボックスに到達しないため、軽減するメールはありません。
- **[アクション ログ](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-xdr-auditing)**: 修復されたメッセージ、成功したメッセージ、失敗したメッセージが既に宛先に表示されます。

    状態は次の場合があります。

    - **開始**: 修復がトリガーされます。
        - **キュー済み**: メールのリスク軽減に向けた是正措置がキューに登録されています。
        - **進行中**: 軽減策が進行中です。
        - **完了**: 修復可能なすべてのメールに対する修復が、正常に完了したか、一部失敗して完了しました。
        - **失敗:** 修復が成功しなかった。

    修復可能なメールのみを処理できるため、各メールのクリーンアップは成功または失敗として表示されます。 修復可能な電子メールの合計から、成功した軽減策と失敗した軽減策が報告されます。

    - **成功**: 修復可能なメールに対して必要なアクションが実行されました。 たとえば、管理者はメールボックスからメールを削除する必要があるため、管理者は電子メールを論理的に削除するアクションを実行します。 アクションの実行後に修復可能なメールが元のフォルダーに見つからない場合、状態は正常に表示されます。
    - **失敗**: 修復可能な電子メールに対する必要なアクションが失敗しました。 たとえば、管理者はメールボックスからメールを削除する必要があるため、管理者は電子メールを論理的に削除するアクションを実行します。 アクションの実行後も修復可能なメールがメールボックスに見つかった場合、状態は失敗として表示されます。
    - **[既に宛先]** : 目的のアクションが既にメールに対して実行されているか、メールが宛先の場所に既に存在していました。 たとえば、1 日目にエクスプローラーを通じて管理者によって電子メールが論理的に削除されました。 その後、同様のメールが 2 日目に表示され、管理者によって再び論理的に削除されます。これらのメールを選択すると、管理者は、既に論理的に削除されている 1 日目からいくつかのメールを選択します。 これで、これらのメッセージは処理されません。 代わりに、それらは移動先にすでに存在していたため、何の操作も行われず、「既に移動先にあります」と表示されます。
    - **新機能**: アクションログに*既に宛先に存在*列が追加されました。 この機能では、エクスプローラーの最新の配信場所を使用して、メールが既に修復されているかどうかを通知します。 *宛先に既に存在する* は、セキュリティチームが、まだ対処が必要なメッセージの総数を把握するのに役立ちます。

アクションは、エクスプローラーの受信トレイ、迷惑メール、削除済み、および論理的に削除されたフォルダー内のメッセージに対してのみ実行できます。 新しい列のしくみの例を次に示します。 *論理的な削除アクション*は、受信トレイに存在するメッセージに対して実行され、メッセージはポリシーに従って処理されます。 次回論理削除が実行されると、「すでに宛先に存在している」という列の下にこのメッセージが表示され、再度処理する必要がないことを示します。

アクション ログ内の任意の項目を選択して、修復の詳細を表示します。 詳細に **[メールボックスで成功] または [** **見つからない**] が表示されている場合、そのアイテムはメールボックスから既に削除されています。 修復中にシステム エラーが発生することがあります。 このような場合は、修復アクションを再試行することをお勧めします。

大量のメールを修復する必要がある場合は、メールの送信を介して修復のために送信されたメッセージをエクスポートし、アクション ログを介して修復されたメッセージをエクスポートします。 エクスポート制限は 100,000 レコードに増加します。

管理者は、電子メール メッセージを [迷惑メール]、[受信トレイ]、[削除済みアイテム] フォルダーに移動するなどの修復アクションを実行し、高度なハンティング ページから論理的な削除やハード削除などのアクションを削除できます。

[Image: [高度なハンティング]、[アクションの実行] パネルで、任意のアクションを選択できます。]

修復は、脅威を軽減し、疑わしいメールに対処し、organizationをセキュリティで保護するのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/reports-defender-for-office-365"} -->
## Defender for Office 365 レポートを表示する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365
- Service: defender-office-365
- Article date: 2026-05-21
- Summary: 管理者は、Microsoft Defender ポータルで使用できる Defender for Office 365 レポートを検索して使用する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Microsoft Defender for Office 365 プラン 1またはプラン 2 (Microsoft 365 E3/G3、Microsoft 365 Business Premium、Microsoft 365 E5/A5/G5 など) を持つ組織では、さまざまなセキュリティ関連のレポートを使用できます。 必要なアクセス許可がある場合は、Microsoft Defender ポータルでこれらのレポートを表示およびダウンロードできます。

レポートは、Microsoft Defender ポータルの https://security.microsoft.com の **Email & collaboration reports** ページで利用できます: **Reports**&gt;**Email & collaboration**&gt;**Email & collaboration reports**。 または、[**Email & コラボレーション レポート**] ページに直接移動するには、https://security.microsoft.com/emailandcollabreportを使用します。

各レポートの概要情報は、ページで入手できます。 表示するレポートを特定し、[そのレポートの **詳細の表示** ] を選択します。

この記事の残りの部分では、Defender for Office 365専用のレポートについて説明します。

ヒント

Microsoft 365 の概要ダッシュボードは、**メールとコラボレーション**&gt;**概要** または https://security.microsoft.com/emailandcollaborationoverviewreport から直接利用できます。 詳細については、「[Office 365概要ダッシュボードのMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/reports-mdo-email-collaboration-dashboard)」を参照してください。

Defender for Office 365を必要としないEmailセキュリティ レポートについては、「[Microsoft Defender ポータルで電子メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)」を参照してください。

非推奨または置き換えられたレポートについては、[Microsoft Defender ポータルでの Email セキュリティ レポートの変更](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#email-security-report-changes-in-the-microsoft-defender-portal)の表を参照してください。

メール フローに関連するレポートが Exchange 管理センター (EAC) に追加されました。 これらのレポートの詳細については、「 [新しい Exchange 管理センターのメール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports)」を参照してください。

この短いビデオでは、レポートを使用して、organizationでの Defender for Office 365の効果を理解する方法について説明します。

### 安全な添付ファイルの種類レポート

注:

このレポートは非推奨です。 脅威保護の状態レポートでも同じ情報を確認できます。

### 添付ファイルの安全なメッセージ処理レポート

注:

このレポートは非推奨です。 脅威保護の状態レポートでも同じ情報を確認できます。

### メール遅延レポート

**メール待機時間レポート**には、Defender for Office 365 組織内で発生したメール配信とデトネーションの待機時間の集計ビューが表示されます。 多くの要因がサービスのメール配信時間に影響し、絶対配信時間 (秒単位) は成功や問題を示す適切な指標ではないことがよくあります。 1 日の配送時間が遅い場合は、別の日の平均配送時間と見なされる場合もあれば、その逆の場合もあります。 このレポートは、他のメッセージの観察された配信時間に関する統計データに基づいてメッセージ配信を修飾しようとします。

クライアント側の待機時間とネットワーク待機時間は結果に含まれません。

 の https://security.microsoft.com/emailandcollabreport ページで、**メール遅延レポート** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/mailLatencyReportを使用します。

[Image: [Email & コラボレーション レポート] ページの [メール待機時間レポート] ウィジェット]

[ **メール待機時間レポート** ] ページでは、次のタブを使用できます。

- **第50パーセンタイル**: メッセージ配信時間の中央値。 この値は、平均配信時間と見なすことができます。 このタブは既定で選択されています。
- **90 パーセンタイル**: メッセージ配信の待機時間が長くなることを示します。 メッセージの 10% のみが、この値よりも長く配信されました。
- **99 パーセンタイル**: メッセージ配信の最も長い待機時間を示します。

選択したタブに関係なく、次のカテゴリに分類されたメッセージがグラフに表示されます。

- **全般**
- **デトネーション** (これらの値については、 **Filter** 値で説明されています)

グラフ内のカテゴリにカーソルを合わせると、各カテゴリの待機時間の内訳が表示されます。

[Image: メール待機時間レポートの 50 パーセンタイル ビュー]

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **日付 (UTC)**
- **Latency**
- **メッセージ数**
- **第50パーセンタイル**
- **第90パーセンタイル**
- **第99パーセンタイル**

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**
- **メッセージ ビュー**: 次のいずれかの値を選択します。
    - **すべてのメール**
    - **爆発した電子メール**: この値を選択した後、表示される次のいずれかの値を選択します。
        - **インライン爆発**: 安全なリンクと安全な添付ファイルは、配信前にメッセージ内のリンクと添付ファイルを完全にテストします。
        - **非同期爆発**: 安全な添付ファイルによる添付ファイルの [動的配信と、](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#dynamic-delivery-in-safe-attachments-policies) 配信後に安全なリンクによってテストされた電子メール内のリンク。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **メール待機時間レポート** ] ページで、 **[Export](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#export-report-data)** アクションを使用できます。

### 配信後のアクティビティ レポート

**配信後アクティビティ** レポートには、0 時間の自動消去 (ZAP) による配信後にユーザー メールボックスから削除された電子メール メッセージに関する情報が表示されます。 ZAP の詳細については、[Exchange Onlineの「ゼロ時間自動消去 (ZAP)」](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)を参照してください。

レポートには、更新された脅威情報を含むリアルタイム情報が表示されます。

**メールとコラボレーション レポート**https://security.microsoft.com/emailandcollabreport ページで、**配信後のアクティビティ** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/PostDeliveryActivitiesを使用します。

[Image: [Email & コラボレーション レポート] ページの配信後アクティビティ ウィジェット。]

[ **配信後のアクティビティ** ] ページのグラフには、指定した日付範囲に関する次の情報が表示されます。

- **脅威なし**: ZAP によってスパムと見なされなかった一意の配信メッセージの数。
- **迷惑メール**: 迷惑メールに対して ZAP によってメールボックスから削除された一意のメッセージの数。
- **フィッシング**: フィッシングのために ZAP によってメールボックスから削除された一意のメッセージの数。
- **マルウェア**: フィッシング詐欺のために ZAP によってメールボックスから削除された一意のメッセージの数。

グラフの下の詳細表は、次の情報を示しています。

- **件名**
- **受信時刻**
- **Sender**
- **受信者**
- **ZAPタイム**
- **元の脅威**
- **元の場所**
- **更新された脅威**
- **配信場所を更新しました**
- **検出技術**

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。
- **更新された脅威**: 次の値のうち 1 つ以上を選択します。
    - **脅威なし**
    - **スパム**
    - **フィッシング**
    - **Malware**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[**配信後のアクティビティ**] ページで、[スケジュールの**[作成](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#schedule-recurring-reports)**] アクションと [**[エクスポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#export-report-data)**] アクションを使用できます。

[Image: 配信後アクティビティ レポート。]

### 保護 & 姿勢分析情報レポート

注:

このレポートでは、プラン 2 のOffice 365にMicrosoft Defenderが必要です。

**保護およびポスチャに関する分析情報**レポートは、オンデマンドで提供されるテナント固有のレポートです。 電子メールとコラボレーションのワークロードを対象とする脅威からorganizationがどれだけ効果的に保護されているかを理解するのに役立ちます。 このレポートでは、保護の有効性、セキュリティ体制、脅威アクティビティが 1 つのダウンロード可能なビューにまとめられます。 これを使用して、リスクの評価、構成のギャップの特定、および関係者へのセキュリティの結果の伝達を行うことができます。

 の https://security.microsoft.com/emailandcollabreport ページで、**保護と態勢に関する分析情報** を見つけて、**生成** を選択し、レポートを作成します。 レポートが生成された後、次のアクションを使用できます。

- **レポートのダウンロード**: レポートを HTML ファイルとしてダウンロードします。
- **レポートを開く**: Defender ポータルでレポートを開きます。 レポートは長いので、スクロールしてすべてのセクションを表示するか、ナビゲーション バーを使用してレポート内の関心領域に直接ジャンプします。 **レポートを** 保存または印刷するには、[PDF として印刷] を使用できます。

レポートには過去 30 日間のデータが含まれており、24 時間ごとに新しいバージョンのレポートを生成できます。 レポートの生成が失敗した場合は、60 分後に再試行できます。

[Image: [レポートのダウンロード] と [レポートを開く] が利用可能な状態の、レポート生成後の [保護とポスチャ分析情報] レポート ウィジェットのスクリーンショット。]

#### レポートに含まれる内容

レポートには、次の情報が含まれています。

- Office 365のMicrosoft Defenderからのテナント固有のテレメトリ。
- 脅威の検出、防止、配信の結果、ポリシーカバレッジをカバーするメトリック。
- 種類、信頼度、検出テクノロジ、ユーザーへの影響別の脅威の内訳。

これらの分析情報は、どの脅威が存在したかと、コントロールがそれらをどの程度効果的に処理したかの両方を示します。

#### 推奨処理

レポートを使用して、次の手順を実行します。

- 不完全なポリシー カバレッジや最適でないしきい値設定など、構成のギャップを特定します。
- ポリシーのオーバーライドまたは構成の選択により、脅威が受信トレイまたは迷惑メール Email フォルダーに配信されたシナリオを調査します。
- 優先度アカウント (構成されている場合) が不均衡なターゲットになっているかどうかを理解します。
- リスクの高いユーザーと一般的な脅威の種類の修復に優先順位を付けます。
- 運用上の意思決定、姿勢の改善、利害関係者のコミュニケーションをサポートします。

#### レポートのセクション

- **エグゼクティブの概要**: レポート期間中に検出された脅威と不要なメッセージの数の概要。
- **有効性**: Defender for Office 365メールでブロックされた脅威を完全に可視化します。
- **脅威ランドスケープ**: 脅威インテリジェンスに関する記事に基づく、より広範な攻撃者の動作と手法。
- **脅威の分類**: 大規模言語モデル (LLM) 分析を使用して意図と種類を属性付けする AI によって検出された脅威。
- **ゼロデイ脅威 (爆発)**: サンドボックス化によって検出された脅威。高度な攻撃と回避手法への露出を示します。
- **優先度アカウント**: フィッシングとマルウェアを対象とした優先度アカウントとしてタグ付けされた上位 5 人のユーザー。
- **ポリシー カバレッジ**: ポリシー構成によってすべてのユーザーがキー保護の恩恵を受けるかどうか。
- **配信場所**: 脅威が最終的に発生する場所で、ユーザーの露出を直接反映します。
- **検出の傾向**: 脅威アクティビティと検出量がレポート期間中にどのように変化したか。
- **受信検出テクノロジ**: どの検出レイヤーが作業を行っているかによって、多層防御を評価するのに役立ちます。
- **フィッシングしきい値ポリシー レベル**: 検出の厳しさが検出結果と誤検知リスクにどのように影響するか。
- **検疫統計**: 保護をさらに調整するのに役立つ、最終的にリリースされた (誤検知の可能性がある) 検疫されたメール メッセージの割合。

#### よく寄せられる質問

##### ポリシー カバレッジはどのように計算されますか?

ポリシーカバレッジは、各ユーザーのメッセージが安全な添付ファイルと安全なリンクによって処理された頻度を評価することによって計算されます。

- **保護:** 95% を超えるメッセージがサンドボックス処理のために処理されました。
- **部分的に保護:** メッセージの 10% から 95% の間で処理されました。
- **保護されていない**: 処理されたメッセージの 10% 未満。

ポリシー全体の適用範囲が想定より狭い場合は、適切なユーザー、グループ、ドメインが含まれていることを確認するために、ポリシーを見直してください。

##### 優先度アカウントの分析情報にユーザー名が表示されないのはなぜですか?

ユーザー ID は難読化され、Microsoft Entra アカウント GUID として表示されます。 Microsoft Entra 管理センターに表示されている GUID を検索して、対応するユーザーを識別できます。

##### このレポートは Defender ポータル ダッシュボードとどのように異なりますか?

レポートは、レポートの作成時にテナント テレメトリから直接生成される、結果と姿勢に焦点を当てた統合されたポイントインタイム ビューを提供します。

##### 高度なハンティングを使用してこれらの結果を検証できますか?

はい。 レポートで [ **Go hunt** ] を選択して、関連する高度なハンティング クエリを開きます。 時間の経過と同時に、より多くのクエリと分析情報が追加されます。

##### レポートに関するフィードバックを提供するにはどうすればよいですか?

https://aka.ms/PPIReportFeedbackでフィードバックを送信します。

### 脅威保護の状態レポート

**脅威保護の状態**レポートは、すべてのクラウド メールボックスと [Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)の[組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)によって検出およびブロックされた悪意のあるコンテンツと悪意のあるメールに関する情報をまとめた 1 つのビューです。 詳細については、「 [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)」を参照してください。

### 上位の送信者と受信者のレポート

**[上位の送信者と受信者**] レポートには、メールおよびコラボレーション保護機能の上位の受信者が表示されます。 詳細については、「 [上位の送信者と受信者レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#top-senders-and-recipients-report)」を参照してください。

### URL の保護に関するレポート

**URL 保護レポート**には、検出された脅威と[、安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)の一部として URL クリックに対して実行されたアクションの概要と傾向ビューが表示されます。 有効な安全なリンク ポリシーで **ユーザーのクリックを追跡** するが選択されていない場合、このレポートにはユーザーからのクリック データがありません。

 の https://security.microsoft.com/emailandcollabreport ページで、**URL protection report** を見つけて、**View details** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/URLProtectionActionReportを使用します。

[Image: [Email & コラボレーション レポート] ページの URL 保護レポート ウィジェット]

**URL 脅威保護**レポートで使用可能なビューについては、次のサブセクションで説明します。

#### URL 保護レポートで URL クリック保護アクションでデータを表示する

[Image: URL 保護レポートにおける「URL クリック保護アクション」ビュー]

**URL クリック保護アクション別にデータを表示** ビューには、組織内のユーザーによる URL のクリック回数と、そのクリック結果が表示されます。

- **許可**: クリックが許可されます。
- **テナント管理者が許可**: 安全なリンク ポリシーで許可されているクリック。
- **ブロック**: [ブロック] をクリックします。
- **テナント管理者によってブロックされました**: クリックは Safe Links ポリシーによってブロックされました。
- **ブロックされたがクリックされた**: ユーザーがブロックされた URL をクリックして遷移したクリックをブロックしました。
- **テナント管理者によってブロックされ、クリックスルー:** 管理者はリンクをブロックしましたが、ユーザーはクリックしました。
- **スキャン中に URL に進んだクリック**: ユーザーが「スキャン待ち」ページから URL へクリックして移動した回数。
- **スキャン保留中**: スキャン判定待ちの URL へのクリック。

クリックすると、ユーザーが悪意のある Web サイトにブロック ページをクリックしたことを示します (管理者は、安全なリンク ポリシーでクリックスルーを無効にすることができます)。

グラフの下の詳細テーブルには、過去 30 日間のorganization内で発生したすべてのクリックのほぼリアルタイムビューが表示されます。

- **クリック時間**
- **ユーザー**
- **URL**
- **操作**
- **アプリ**
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。
- **アクション**: 前に説明したのと同じ URL クリック保護アクション。 既定では、**許可** と **テナント管理者によって許可** は選択されていません。
- **評価**: **[はい** ] または [いいえ] を選択 **します**。 詳細については、「[Office 365のMicrosoft Defenderを試す」を](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)参照してください。
- **ドメイン (コンマで区切られた):** レポートの結果に一覧表示される URL ドメイン。
- **受信者 (コンマで区切られた)**
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

**[URL 脅威保護**] ページで、**[スケジュール](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#schedule-recurring-reports)**、**[Request レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#request-on-demand-reports-for-download)**、**[Export](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#export-report-data)** アクションを使用できます。

#### URL保護レポートでアプリケーション別にURLクリックデータを表示する

[Image: URL 保護レポートの URL クリック保護アクション ビュー]

ヒント

ゲストによる URL クリックは、レポートで使用できます。 ゲスト アカウントが侵害されたり、organization内の悪意のあるコンテンツにアクセスされたりする可能性があります。

**アプリケーション別の URL クリック データを表示** ビューには、セーフ リンクをサポートするアプリケーションごとの URL クリック数が表示されます。

- **電子メール クライアント**
- **Teams**
- **Office ドキュメント**

グラフの下の詳細テーブルには、過去 7 日間のorganization内で発生したすべてのクリックのほぼリアルタイム ビューが次に示されています。

- **クリック時間**
- **ユーザー**
- **URL**
- **アクション**: URL クリック保護アクション別データの表示 ビューで前述したものと同じ URL クリック保護アクションです。
- **アプリ**
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。
- **アプリケーション**: 前に説明したのと同じアプリケーション値によるクリック。
- **アクション**: [ URL によるデータの表示] クリック保護アクション ビューに表示されるのと同じ値。 既定では、**許可** と **テナント管理者によって許可** は選択されていません。
- **評価**: **[はい** ] または [いいえ] を選択 **します**。 詳細については、「[Office 365のMicrosoft Defenderを試す」を](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)参照してください。
- **ドメイン (コンマで区切られた):** レポートの結果に一覧表示される URL ドメイン。
- **受信者 (コンマで区切られた)**
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

**[URL 脅威保護**] ページで、**[スケジュール](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#schedule-recurring-reports)**、**[Request レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#request-on-demand-reports-for-download)**、**[Export](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#export-report-data)** アクションを使用できます。

### 表示するその他のレポート

この記事で説明するレポートに加えて、次の表では、使用可能なその他の使用可能なレポートについて説明します。

| レポート | 記事 |
| --- | --- |
| **エクスプローラー** (Microsoft Defender for Office 365 プラン 2) または **リアルタイム検出** (Microsoft Defender for Office 365 プラン 1) | [脅威エクスプローラー (およびリアルタイムの検出)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) |
| Defender for Office 365を必要としないセキュリティ レポートをEmailする | [Microsoft Defender ポータルで電子メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security) |
| Exchange 管理センター (EAC) のメール フロー レポート | [新しい Exchange 管理センターのメール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports) |

PowerShell レポート コマンドレット:

| レポート | 記事 |
| --- | --- |
| 上位送信者および受信者 | [Get-MailTrafficSummaryReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficsummaryreport) |
| 上位マルウェア | [Get-MailTrafficSummaryReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficsummaryreport) |
| 脅威に対する保護の状態 | [Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)<br>[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) |
| 安全なリンク | [Get-SafeLinksAggregateReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinksaggregatereport)<br>[Get-SafeLinksDetailReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinksdetailreport) |
| セキュリティ侵害を受けたユーザー | [Get-CompromisedUserAggregateReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-compromiseduseraggregatereport)<br>[Get-CompromisedUserDetailReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-compromiseduserdetailreport) |
| メール フローの状態 | [Get-MailflowStatusReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailflowstatusreport) |
| なりすましユーザー | [Get-SpoofMailReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-spoofmailreport) |
| 配信後のアクティビティの概要 | [Get-AggregateZapReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-aggregatezapreport) |
| 配信後のアクティビティの詳細 | [Get-DetailZapReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-detailzapreport) |

### Defender for Office 365 レポートを表示するには、どのようなアクセス許可が必要ですか?

[これらのレポートを表示するために必要なアクセス許可を参照してください。](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#what-permissions-are-needed-to-view-these-reports)

### レポートにデータが表示されない場合はどうすればよいですか?

レポートにデータが表示されない場合は、レポート フィルターをチェックし、ポリシーが正しく設定されていることをダブルチェックします。 組み込みの保護、事前設定されたセキュリティ ポリシー、またはカスタム脅威ポリシーからの安全なリンク ポリシーと安全な添付ファイル ポリシーを有効にして、メッセージに対して動作させる必要があります。 詳細については、次の記事を参照してください。

- [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)
- [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)
- [Microsoft Defender for Office 365 で安全なリンク ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)
- [Defender for Office 365 の安全な添付ファイル ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/reports-email-security"} -->
## メール セキュリティ レポートを表示する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、脅威保護の状態レポートなど、Microsoft Defender ポータルで使用できる電子メール セキュリティ レポートを見つけて使用できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

この記事では、Microsoft Defender ポータルで電子メール セキュリティ レポートを表示およびダウンロードして、organizationの電子メール保護機能の有効性を監視する方法について説明します。

すべての Microsoft 365 組織には、電子メール セキュリティ機能がorganizationを保護する方法を示すレポートがあります。 必要なアクセス許可がある場合は、この記事の説明に従ってこれらのレポートを表示およびダウンロードできます。

レポートは、Microsoft Defender ポータルの https://security.microsoft.com の **Email & collaboration reports** ページで利用できます: **Reports**&gt;**Email & collaboration**&gt;**Email & collaboration reports**。 または、[**Email & コラボレーション レポート**] ページに直接移動するには、https://security.microsoft.com/emailandcollabreportを使用します。

各レポートの概要情報は、ページで入手できます。 表示するレポートを特定し、[そのレポートの **詳細の表示** ] を選択します。

次のセクションでは、Exchange Online メールボックスを持つすべてのMicrosoft 365組織で使用できる電子メール セキュリティ レポートについて説明します。

注:

- **[Email & コラボレーション** レポート] ページのレポートの一部は、Office 365のMicrosoft Defender専用です。 これらのレポートの詳細については、「[Microsoft Defender ポータルで Defender for Office 365 レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)」を参照してください。
- メール フローに関連するレポートが Exchange 管理センターに表示されるようになりました。 これらのレポートの詳細については、「 [新しい Exchange 管理センターのメール フロー レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mail-flow-reports)」を参照してください。

    これらのレポートへのリンクは、Defender ポータルの **Reports**&gt;**Email & collaboration**&gt;**Email & collaboration reports**&gt;**Exchange メール フロー レポート** で利用でき、それにより https://admin.exchange.microsoft.com/#/reports/mailflowreportsmain に移動します。

### Microsoft Defender ポータルでのメール セキュリティ レポートの変更

次の表では、置き換えられたレポート、移動されたレポート、または非推奨のレポートについて説明します。

| 非推奨のレポートとコマンドレット | 新しいレポートとコマンドレット | メッセージ センター ID | 日付 |
| --- | --- | --- | --- |
| **URL 追跡** Get-URLTrace | [URL の保護に関するレポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#url-protection-report)[Get-SafeLinksAggregateReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinksaggregatereport)[Get-SafeLinksDetailReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinksdetailreport) | MC239999 | 2021 年 6 月 |
| **送受信された電子メール レポート** Get-MailTrafficReport  Get-MailDetailReport | 脅威保護の状態レポートメールフローの状態レポート[Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport)[Get-MailFlowStatusReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailflowstatusreport) | MC236025 | 2021 年 6 月 |
| **転送レポート** コマンドレットなし | [EAC の自動転送メッセージ レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report) コマンドレットなし | MC250533 | 2021 年 6 月 |
| **安全な添付ファイルの種類レポート** Get-AdvancedThreatProtectionTrafficReport  Get-MailDetailMalwareReport | 脅威保護の状態レポート: Email &gt;マルウェア別にデータを表示する[Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) | MC250532 | 2021 年 6 月 |
| **添付ファイルの安全なメッセージ処理レポート** Get-AdvancedThreatProtectionTrafficReport  Get-MailDetailMalwareReport | 脅威保護の状態レポート: Email &gt;マルウェア別にデータを表示する[Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) | MC250531 | 2021 年 6 月 |
| **電子メール レポートで検出されたマルウェア** Get-MailTrafficReport  Get-MailDetailMalwareReport | 脅威保護の状態レポート: Email &gt;マルウェア別にデータを表示する[Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) | MC250530 | 2021 年 6 月 |
| **スパム検出レポート** Get-MailTrafficReport  Get-MailDetailSpamReport | 脅威保護の状態レポート: Email &gt;スパム別にデータを表示する[Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport)[Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) | MC250529 | 2021 年 10 月 |
| Get-AdvancedThreatProtectionDocumentReport  Get-AdvancedThreatProtectionDocumentDetail | [Get-ContentMalwareMdoAggregateReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-contentmalwaremdoaggregatereport)[Get-ContentMalwareMdoDetailReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-contentmalwaremdodetailreport) | MC343433 | 2022 年 5 月 |
| **Exchange トランスポート ルール レポート**[Get-MailTrafficPolicyReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficpolicyreport)[Get-MailDetailTransportRuleReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailtransportrulereport) | [EAC の Exchange トランスポート ルール レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-exchange-transport-rule-report)[Get-MailTrafficPolicyReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficpolicyreport)[Get-MailDetailTransportRuleReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailtransportrulereport) | MC316157 | 2022 年 4 月 |
| Get-MailTrafficTopReport | [上位の送信者と受信者レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#top-senders-and-recipients-report)[Get-MailTrafficSummaryReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficsummaryreport)[Microsoft Purview レポートの概要](https://learn.microsoft.com/ja-jp/purview/purview-reports) | MC315742 | 2022 年 4 月 |

### 侵害されたユーザー レポート

**[侵害されたユーザー**] レポートには、過去 7 日以内に **[疑わしい]** または [**制限付き**] としてマークされたユーザー アカウントの数が表示されます。 これらの状態のいずれかのアカウントは、問題が発生したり、侵害されたりします。 定期的に利用することで、このレポートを使って、不審または制限付きのアカウントの急増や、さらには傾向も把握できます。 侵害されたユーザーの詳細については、「 [侵害されたメール アカウントへの応答](https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account)」を参照してください。

[Image: [Email & コラボレーション レポート] ページの [侵害されたユーザー] ウィジェットのスクリーンショット。]

集計ビューには過去 90 日間のデータが表示され、詳細ビューには過去 30 日間のデータが表示されます。

 の https://security.microsoft.com/emailandcollabreport ページで、**侵害されたユーザー** を見つけたら、**詳細の表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/CompromisedUsersを使用します。

[ **侵害されたユーザー** ] ページのグラフには、指定した日付範囲に関する次の情報が表示されます。

- **制限:** ユーザー アカウントは、非常に疑わしいパターンのために電子メールの送信が制限されました。
- **疑わしい**: ユーザー アカウントが不審なメールを送信し、電子メールの送信が制限されるリスクがあります。

[Image: [侵害されたユーザー] レポートの [レポート] ビュー]

グラフの下の詳細表は、次の情報を示しています。

- **作成時間**
- **[ユーザー ID]**
- **操作**
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。
- **アクティビティ**: **制限付き** または **疑わしい**
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **侵害されたユーザー** ] ページで、 **スケジュールの作成**、 **Request レポート**、 **Export** アクションを使用できます。

### Exchange トランスポート ルール レポート

注:

**Exchange トランスポート ルール レポート**が EAC で使用できるようになりました。 詳細については、「 [新しい EAC の Exchange トランスポート ルール レポート」を](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-exchange-transport-rule-report)参照してください。

### 転送レポート

注:

**転送レポート**が EAC で使用できるようになりました。 詳細については、「 [新しい EAC での自動転送メッセージ レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report)」を参照してください。

### メールフローの状態レポート

**Mailflow 状態レポート**は、受信メールと送信メール、スパム検出、マルウェア、"良好" と識別された電子メール、およびエッジで許可またはブロックされたメールに関する情報を示すスマート レポートです。 このレポートは、エッジ保護情報を含む唯一のレポートです。 レポートには、Microsoft 365 による審査のためにサービスに入る前にブロックされたメールの量が表示されます。

ヒント

- 1 つのメッセージが 5 人の受信者に送信された場合、1 つのメッセージではなく、5 つの異なるメッセージとしてカウントされます。
- メールフローの状態レポートには、メッセージのブロックまたは検疫を担当する **主な脅威** が表示されます。 [Defender for Office 365 Plan 2 での](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)[脅威のエクスプローラーまたはリアルタイム検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)と高度な検出は、メッセージのブロックまたは検疫を担当する**プライマリおよびセカンダリの脅威**を示します。 同じアイテムを複数回不一致またはカウントしても、これらの他のレポート機能のメッセージ数が増加することはありません。 メッセージ数の増加は、検出されたすべての脅威が同時に表示された結果です。
- また、メール フロー ステータス レポート内のメッセージの合計数は、[ゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) の動作により、次の場所にあるメッセージ数を上回る場合があります。

    - 脅威エクスプローラーまたはリアルタイム検出。
    - 脅威保護の状態レポートの詳細テーブル。
    - Exchange Online PowerShell の [Get-MailDetailATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-maildetailatpreport) コマンドレットまたは [Get-MailTrafficATPReport](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-mailtrafficatpreport) コマンドレットの出力。

    ZAP は配信後にメールボックスからメッセージを削除するため、ZAP アクティビティはメールフロー状態レポートのメッセージ数に影響しません。 ZAP アクティビティは、Threat エクスプローラー またはリアルタイム検出のメッセージ数に影響します。 Defender for Office 365 で、[配信後アクティビティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#post-delivery-activities-report)を使用して、組織内のメッセージに対する ZAP のライフサイクルを把握します。

 の https://security.microsoft.com/emailandcollabreport ページで、**メール フローの状態の概要** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/mailflowStatusReportを使用します。

[Image: [Email & コラボレーション レポート] ページの [メールフローの状態の概要] ウィジェット。]

**メールフロー状態レポート**で使用可能なビューについては、次のサブセクションで説明します。

#### メールフロー状態レポートの種類ビュー

[Image: [メールフローの状態] レポートの [種類] ビュー。]

[ **メールフローの状態レポート** ] ページで、既定で [ **種類** ] タブが選択されています。 グラフには、指定した日付範囲に関する次の情報が表示されます。

- **マルウェア**: Emailさまざまなフィルターによってマルウェアとしてブロックされます。
- **合計**
- **正当なメール**: スパムではない、またはユーザーもしくは組織のポリシーによって許可されていると判断されたメール。
- **フィッシングメール**: Emailさまざまなフィルターによってフィッシングとしてブロックされます。
- **スパム**: Emailさまざまなフィルターによってスパムとしてブロックされます。
- **エッジ保護**: Microsoft 365 による検査前にエッジ/境界で拒否されたメール。
- **ルール メッセージ**: Emailメール フロー ルール (トランスポート ルールとも呼ばれます) によって検疫されます。
- **データ損失防止**: Email[データ損失防止 (DLP) ポリシー](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp)によって検疫されます。

グラフの下の詳細表は、次の情報を示しています。

- **方向**
- **Type**
- **24 時間**
- **3 日間**
- **7 日間**
- **15 日**
- **30 日間**

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。
- **[メールの方向**]: [ **受信]**、[ **送信**]、[ **組織内] を選択します**。
- **型**: 次の値の 1 つ以上を選択します。
    - **良いメール**
    - **Malware**
    - **スパム**
    - **エッジ保護**
    - **ルール メッセージ**
    - **フィッシング詐欺メール**
    - **データ損失防止**
- **[ドメイン**]: [ **すべて]** または [\[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)] を選択します。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **種類** ] タブで、[ **カテゴリの選択** ] を選択して詳細を確認します。

- **フィッシング メール**: このオプションを選択すると、脅威保護の状態レポートの [メール フィッシング別のデータの表示]&gt; [検出テクノロジ別のグラフの内訳] に移動します。
- **電子メール内のマルウェア**: この選択により、[脅威保護の状態] レポートの [Email &gt;マルウェアによるデータの表示] と [検出テクノロジ別のグラフの内訳] に移動します。
- **スパム検出**: この選択により、[脅威保護の状態] レポートの [スパムEmail &gt;データの表示] と [検出テクノロジ別のグラフの内訳] に移動します。

[ **種類** ] タブで、 **スケジュール** と **エクスポート** アクションを使用できます。

#### メールフロー状態レポートの方向ビュー

[Image: メールフロー状態レポートの [方向] ビュー。]

[ **方向** ] タブのグラフには、指定した日付範囲に関する次の情報が表示されます。

- **受信**
- **組織内**
- **送信**

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC):** **開始日** と **終了日**。

    注:

    特定の日付のデータを表示するには、翌日を使用します。 たとえば、1 月 10 日のデータを表示するには、フィルターで 1 月 11 日を使用します。 今日のデータは、明日のフィルター処理に使用できます。

    一部の日のレポート データは継続的に更新されるため、レポートの実行を待つ時間が長いほど、メッセージの数と分類の安定性が高くなります。 たとえば、日曜日の 10 日から 17 日の土曜日までの包括的な毎週のデータを返すには、23 日の金曜日にレポートを実行します。 18 日または 20 日の火曜日の日曜日に実行される同じレポートには、メッセージの数と分類が若干異なる場合があります。
- **[メールの方向**]: [ **受信]**、[ **送信**]、[ **組織内] を選択します**。
- **型**: 次の値の 1 つ以上を選択します。

    - **良いメール**
    - **Malware**
    - **スパム**
    - **エッジ保護**
    - **ルール メッセージ**
    - **フィッシング詐欺メール**
    - **データ損失防止**: Email[データ損失防止 (DLP) ポリシー](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp)によって検疫されます。
- **[ドメイン**]: [ **すべて]** または [\[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)] を選択します。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **方向** ] タブで、[ **カテゴリの選択** ] を選択して詳細を確認します。

- **フィッシング メール**: このオプションを選択すると、脅威保護の状態レポートの [メール フィッシング別のデータの表示]&gt; [検出テクノロジ別のグラフの内訳] に移動します。
- **電子メール内のマルウェア**: この選択により、[脅威保護の状態] レポートの [Email &gt;マルウェアによるデータの表示] と [検出テクノロジ別のグラフの内訳] に移動します。
- **スパム検出**: この選択により、[脅威保護の状態] レポートの [スパムEmail &gt;データの表示] と [検出テクノロジ別のグラフの内訳] に移動します。

[ **方向** ] タブで、[ **スケジュールの作成** ] アクションと [ **エクスポート** ] アクションを使用できます。

#### メールフロー状態レポートのメールフロー ビュー

[**メールフロー**] タブには、Microsoft の電子メール脅威保護機能が、organization内の受信メールと送信メールをフィルター処理する方法が表示されます。 このビューでは、水平方向のフロー図 ( *Sankey* ダイアグラムと呼ばれます) を使用して、電子メールの合計数の詳細と、脅威保護機能がこのカウントに与える影響について説明します。

[Image: [メールフローの状態] レポートの [メールフロー] ビュー。]

集計ビューと詳細テーブル ビューでは、90 日間のフィルター処理が可能です。

この図は、次の水平バンドに編成されています。

- **[合計メール** バンド]: この値は常に最初に表示されます。
- **エッジ ブロック** と **処理された**バンド:
    - **エッジ ブロック**: エッジでフィルター処理され、エッジ保護として識別されるメッセージ。
    - **処理済み**: フィルター 処理スタックによって処理されるメッセージ。
- 結果範囲:
    - **データ損失防止ブロック**
    - **ルール ブロック**: Exchange メール フロー ルール (トランスポート ルール) によって検疫されたメッセージ。
    - **マルウェア ブロック: マルウェア**として識別されるメッセージ。^\*^
    - **フィッシング ブロック**: フィッシングとして識別されるメッセージ。^\*^
    - **スパム ブロック: スパム**として識別されるメッセージ。^\*^
    - **偽装ブロック**: Defender for Office 365でユーザー偽装またはドメイン偽装として検出されたメッセージ。^\*^
    - **爆発ブロック**: Defender for Office 365 の安全な添付ファイル ポリシーまたは安全なリンク ポリシーによって、ファイルまたは URL の爆発中に検出されたメッセージ。^\*^
    - **ZAP が削除されました**: 0 時間自動消去 (ZAP) によって削除されたメッセージ。^\*^
    - **配信済み**: 許可が原因でユーザーに配信されたメッセージ。^\*^

図の水平方向のバンドにカーソルを合わせると、関連するメッセージの数が表示されます。

^\*^ この要素を選択すると、ダイアグラムが展開され、詳細が表示されます。 展開されたノード内の各要素の説明については、「 [検出テクノロジ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#detection-technologies)」を参照してください。

[Image: [メールフローの状態] レポートの [メールフロー] ビューのフィッシング ブロックの詳細。]

Defender for Office 365で、[**フィッシング ブロック**&gt;**全般フィルター**] を選択すると、脅威分類の結果が表示されます。 詳細については、「Office 365の[Microsoft Defenderでの脅威の分類」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-threat-classification)参照してください。

[Image: [メールフローの状態] レポートの [メールフロー] ビューで [フィッシング ブロック]、[全般] フィルターの選択のスクリーンショット。]

図の下の詳細表は、次の情報を示しています。

- **日付 (UTC)**
- **合計メール数**
- **フィルター処理されたエッジ**
- **ルール メッセージ**
- **マルウェア対策エンジン、安全な添付ファイル、フィルター処理されたルール**
- **DMARC により、なりすまし、スプーフィング、フィッシングをフィルター済み**
- **爆発検出**
- **スパム対策フィルター処理**
- **ZAP が削除されました**
- **脅威が検出されなかったメッセージ**

詳細テーブルの行を選択すると、開く詳細ポップアップでメール数の詳細な内訳が表示されます。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC)** **開始日** と **終了日**。
- **[メールの方向**]: [ **受信]**、[ **送信**]、[ **組織内] を選択します**。
- **[ドメイン**]: [ **すべて]** または [\[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)] を選択します。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **メールフロー** ] タブで、[ **傾向の表示** ] を選択して、開いた **[メールフローの傾向** ] ポップアップに傾向グラフを表示します。

[Image: [メールフローの状態] レポートの [メールフロー] ビューの [メールフローの傾向] ポップアップ。]

[ **メールフロー** ] タブで、 **Export** アクションを使用できます。

### マルウェア検出レポート

注:

**マルウェア検出**レポートは非推奨です。 同じ情報を脅威対策の状態レポートでも確認できます。

### メール遅延レポート

Defender for Office 365 の **メール待機時間レポート** には、組織内で発生するメール配信およびデトネーションの遅延時間に関する情報が含まれています。 詳細については、「 [メール待機時間レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#mail-latency-report)」を参照してください。

### 配信後のアクティビティ レポート

**配信後アクティビティ** レポートは、Office 365 プラン 2 のMicrosoft Defenderを持つ組織でのみ使用できます。 レポートの詳細については、「 [配信後アクティビティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#post-delivery-activities-report)」を参照してください。

### スパム検出レポート

注:

**スパム検出**レポートは非推奨です。 同じ情報を脅威対策の状態レポートでも確認できます。

### なりすまし検出レポート

**スプーフィング検出**レポートには、スプーフィングが原因でブロックまたは許可されたメッセージに関する情報が表示されます。 スプーフィングの詳細については、「[スプーフィング対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)」を参照してください。

レポートの集計ビューと詳細ビューでは、90 日間のフィルター処理が可能です。

注:

レポートで利用可能な最新のデータは、3 日から 4 日前です。

 の https://security.microsoft.com/emailandcollabreport ページで、**Spoof detections** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/SpoofMailReportを使用します。

[Image: [Email & コラボレーション レポート] ページの [なりすまし検出] ウィジェット。]

グラフには、次の情報が表示されます。

- **合格**
- **Fail/失敗**
- **SoftPass**
- **なし**
- **その他**

グラフの 1 日 (データ ポイント) にカーソルを合わせると、検出されたなりすましメッセージの数とその理由が表示されます。

グラフの下の詳細表は、次の情報を示しています。

- **Date**
- **なりすましユーザー**
- **送信インフラストラクチャ**
- **スプーフィングの種類**
- **結果**
- **結果コード**
- **SPF**
- **DKIM**
- **DMARC**
- **メッセージ数**

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

複合認証結果コードの詳細については、「 [スパム対策メッセージ ヘッダー](https://learn.microsoft.com/ja-jp/defender-office-365/message-headers-eop-mdo)」を参照してください。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **結果**:
    - **合格**
    - **Fail/失敗**
    - **SoftPass**
    - **なし**
    - **その他**
- **スプーフィングの種類**: **内部** および **外部**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **なりすましメール レポート** ] ページで、 **スケジュールの作成**、 **Request レポート**、および **Export** アクションを使用できます。

[Image: Microsoft Defender ポータルのなりすましメール レポート ページ。]

### 申請レポート

**[申請]** レポートには、管理者が過去 30 日間の分析のために Microsoft に報告したアイテムに関する情報が表示されます。 管理者の申請の詳細については、「[管理申請を使用して、疑わしいスパム、フィッシング、URL、ファイルを Microsoft に送信する」を参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)。

 の https://security.microsoft.com/emailandcollabreport ページで、**送信** を見つけて、**詳細の表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/adminSubmissionReportを使用します。

Defender ポータルの **[申請** ] ページに直接移動するには、[ **申請に移動**] を選択します。

[Image: [Email & コラボレーション レポート] ページの [申請] ウィジェット。]

グラフには、次の情報が表示されます。

- **Pending**
- **Completed**

グラフの下の詳細テーブルには、同じ情報が表示され、の [送信] ページの [**電子メール**] タブと同じ使用可能https://security.microsoft.com/reportsubmission?viewid=emailアクションがあります。

- **列のカスタマイズ**
- **グループ**
- **分析のために Microsoft に送信する**

詳細については、「 [Microsoft へのメール管理者の申請を表示する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#view-email-admin-submissions-to-microsoft)」を参照してください。

[ **フィルター]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択して、レポートと詳細テーブルを変更します。

- **送信日**: **開始日** と **終了日**
- **申請 ID**
- **ネットワーク メッセージ ID**
- **Sender**
- **受信者**
- **申請名**
- **作成者:**
- **送信の理由**:
    - **迷惑メールではない**
    - **クリーンに見えます**
    - **疑わしいと表示される**
    - **フィッシング**
    - **Malware**
    - **スパム**
- **再スキャンの状態**:
    - **Pending**
    - **Completed**
- **タグ**: **すべて** または 1 つ以上の [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[申請] ページ **で** 、[ **エクスポート** ] アクションを使用できます。

[Image: Microsoft Defender ポータルの [申請] レポート ページ。]

### 脅威保護の状態レポート

**脅威保護の状態**レポートは、クラウド メールボックスを持つすべての組織と、Defender for Office 365を持つ Microsoft 365 組織 (アドオン サブスクリプションに含まれているか、またはアドオン サブスクリプションに含まれる) で使用できます。 ただし、レポートには異なるデータが含まれています。 たとえば、Defender for Office 365 を使用しない Microsoft 365 organizationでは、電子メールで検出されたマルウェアに関する情報を表示できますが、[SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)によって検出された悪意のあるファイルに関する情報は表示されません。

レポートには、悪意のあるコンテンツを含む電子メール メッセージの数が表示されます。 例:

- マルウェア対策エンジンによってブロックされたファイルまたは Web サイトのアドレス (URL)。
- [ゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) の影響を受けるファイルまたはメッセージ
- Defender for Office 365 の機能 ([Safe Links](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)、[Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)、およびフィッシング対策ポリシーの[なりすまし防止機能](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#exclusive-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)) によってブロックされたファイルまたはメッセージ。

このレポートの情報を使用して、傾向を特定したり、組織のポリシーを調整する必要があるかどうかを判断したりできます。

ヒント

1 つのメッセージが 5 人の受信者に送信された場合、1 つのメッセージではなく、5 つの異なるメッセージとしてカウントされます。

 の https://security.microsoft.com/emailandcollabreport ページで、**脅威対策の状態** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、次のいずれかの URL を使用します。

- **Defender for Office 365 を導入していない Microsoft 365 組織**: https://security.microsoft.com/reports/TPSAggregateReport
- **Defender for Office 365 が含まれている、またはアドオン サブスクリプションとして利用している Microsoft 365 組織**: https://security.microsoft.com/reports/TPSAggregateReportATP

[Image: [Email & コラボレーション レポート] ページの [脅威保護の状態] ウィジェット。]

既定では、グラフには過去 7 日間のデータが表示されます。 脅威保護の状態レポート ページで [**Filter**] を選択して、90 日間の日付範囲を選択します (試用版サブスクリプションは 30 日に制限される場合があります)。 詳細テーブルでは、30 日間フィルター処理できます。

使用可能なビューについては、次のサブセクションで説明します。

#### 概要でデータを表示する

[Image: 脅威保護の状態レポートの [概要] ビュー。]

[ **概要によるデータの表示]** ビューでは、次の検出情報がグラフに表示されます。

- **メール経由のマルウェア**
- **メール フィッシング**
- **Emailスパム**
- **コンテンツ マルウェア** (Defender for Office 365 のみ: [SharePoint、OneDrive、および Microsoft Teams の組み込みのウイルス対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about) と [SharePoint、OneDrive、および Microsoft Teams 向け Safe Attachments](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) によって検出されたファイル)

グラフの下に詳細テーブルはありません。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**。
- **検出**: グラフと同じ値。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: [ **すべて]**のままにするか、削除し、空のボックスをダブルクリックして、次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

#### メール別データを見る&gt; 検出技術別のフィッシングおよびチャートの内訳。

[Image: 脅威保護の状態レポートのフィッシング メールの検出テクノロジ ビュー。]

注:

2021 年 5 月に、電子メールのフィッシング検出が更新され、フィッシング URL を含む **メッセージの添付ファイル** が含まれます。 この変更により、検出数の一部が **電子メール別データの表示 &gt; マルウェア** ビューから **電子メール別データの表示 &gt; フィッシング** ビューへ移行する可能性があります。 つまり、従来はマルウェアとして識別されたフィッシング URL を含むメッセージ添付ファイルが、代わりにフィッシングとして識別される可能性があります。

**メール フィッシング別のデータを表示&gt;**ビューと**検出テクノロジ別のグラフ内訳**ビューでは、グラフには次の情報が表示されます。

- **高度なフィルター**: 機械学習に基づくフィッシングシグナル。
- **キャンペーン**^\*^: [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)の一部として識別されるメッセージ。
- **ファイルの爆発**^\*^: [安全な添付ファイルは](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) 、爆発分析中に悪意のある添付ファイルを検出しました。
- **ファイルデトネーションの評判**^\*^: 他の Microsoft 365 組織において、[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)の検知機能で以前に検出された添付ファイル。
- **ファイルの評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別されたファイルが含まれています。
- **指紋照合**: メッセージは、以前に検出された悪意のあるメッセージによく似ています。
- **一般的なフィルター**: アナリスト ルールに基づくフィッシングシグナル。
- **偽装ブランド**: 既知のブランドの送信者のなりすまし。
- **偽装ドメイン**^\*^: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)で保護するために所有または指定した送信者ドメインの偽装。
- **偽装ユーザー**^\*^: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365) で指定した、またはメールボックス インテリジェンスを通じて学習した保護された送信者の偽装。
- **LLM コンテンツ分析**: 有害なメールを検出するための Microsoft の専用の大規模言語モデルによる分析。
- **メールボックス インテリジェンス**偽装^\*^: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)でのメールボックス インテリジェンスからの偽装検出。
- **混合分析の検出**: 複数のフィルターがメッセージの判定に貢献しました。
- **DMARC のスプーフィング**: メッセージが [DMARC 認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)に失敗しました。
- **外部ドメインのなりすまし**: 組織外のドメインを使用した送信者メール アドレスのなりすまし。
- **組織内なりすまし**: 組織内のドメインを使用した送信者メール アドレスのスプーフィング。
- **URL の爆発**^\*^: [セーフ リンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about) は、爆発分析中にメッセージ内の悪意のある URL を検出しました。
- **URL デトネーションの評判**^\*^: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)が以前に検出した URL は、他の Microsoft 365 組織でのデトネーションを引き起こしました。
- **URL の悪意のある評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別された URL が含まれています。

^\*^Defender for Office 365 のみ

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出テクノロジ**: グラフの同じ検出テクノロジ値。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC):** **開始日** と **終了日**
- **検出**: グラフと同じ値。
- **優先アカウント保護**: **はい** 、 **いいえ**。 詳細については、「Office 365の[Microsoft Defenderでの優先度アカウント保護の構成と確認](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **評価**: **はい** または **いいえ**。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

Defender for Microsoft 365 では、脅威保護の状態レポートのEmailの概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### メール別データを見る&gt; 検出技術別のスパムおよびチャートの内訳。

[Image: 脅威保護の状態レポートのスパムの検出テクノロジ ビュー。]

**Email &gt;スパム別にデータを表示**ビューおよび**検出テクノロジ別のグラフ内訳**ビューでは、グラフに次の情報が表示されます。

- **高度なフィルター**: 機械学習に基づくフィッシングシグナル。
- **一括**: メッセージの [一括苦情レベル (BCL)](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-bulk-complaint-level-bcl-about) が、スパムに対して定義されたしきい値を超えています。
- **ドメイン評判**: メッセージは、以前に他の Microsoft 365 組織でスパムを送信していると識別されたドメインからのメッセージでした。
- **指紋照合**: メッセージは、以前に検出された悪意のあるメッセージによく似ています。
- **一般的なフィルター**
- **IP 評判**: メッセージは、以前に他の Microsoft 365 組織でスパムを送信していると識別されたソースからのメッセージでした。
- **メール爆弾**: 攻撃者が標的型メール アドレスを大量のメッセージであふれさせる、メール爆弾攻撃の一環として検出されたメッセージ。
- **混合分析検出**: 複数のフィルターがメッセージの判定に貢献しました。
- **URL の悪意のある評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別された URL が含まれています。

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出テクノロジ**: グラフの同じ検出テクノロジ値。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

- Web ブラウザーで水平方向にスクロールします。
- 適切な列の幅を狭くします。
- お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **検出**: グラフと同じ値。
- **一括苦情レベル**: **[検出** ] 値 [ **一括** ] が選択されている場合 (単独または他の値を使用)、スライダーを使用して、選択した BCL 範囲でレポートをフィルター処理できます。 この情報を使用して、スパム対策ポリシーの BCL しきい値を確認または調整して、organizationへの一括メールを多かれ少なかれ許可することができます。

    **[検出**] 値 [**一括**] が選択されていない場合、スライダーは淡色表示され、一括検出はレポートに含まれません。
- **優先アカウント保護**: **はい** 、 **いいえ**。 詳細については、「Office 365の[Microsoft Defenderでの優先度アカウント保護の構成と確認](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]** または次のいずれかの値を選択します。

    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

Defender for Microsoft 365 では、脅威保護の状態レポートのEmailの概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### メール別データを見る&gt; 検出技術別のマルウェアおよびチャートの内訳。

[Image: 脅威保護の状態レポートのマルウェアの検出テクノロジ ビュー。]

注:

2021 年 5 月、メールのマルウェア検出が更新され、 **有害な URL が** メッセージの添付ファイルに含まれるよう変更されました。 この変更により、検出量の一部が**Email &gt; Phish 別にデータを表示**ビューから**Email &gt; Malware 別にデータを表示**ビューに移行する可能性があります。 言い換えると、従来はフィッシングとして識別されたメッセージ添付ファイルの有害な URL が、代わりにマルウェアとして識別される可能性があります。

[**Email &gt;マルウェア別のデータの表示**] ビューと [**検出テクノロジ別のグラフの内訳**] ビューでは、次の情報がグラフに表示されます。

- **マルウェア対策エンジン**^\*^: マルウェア対策からの検出。
- **キャンペーン**^\*^: [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)の一部として識別されるメッセージ。
- **ファイルの爆発**^\*^: [安全な添付ファイルは](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) 、爆発分析中に悪意のある添付ファイルを検出しました。
- **ファイルデトネーションの評判**^\*^: 他の Microsoft 365 組織において、[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)の検知機能で以前に検出された添付ファイル。
- **ファイルの評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別されたファイルが含まれています。
- **URL の爆発**^\*^: [セーフ リンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about) は、爆発分析中にメッセージ内の悪意のある URL を検出しました。
- **URL デトネーションの評判**^\*^: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)が以前に検出した URL は、他の Microsoft 365 組織でのデトネーションを引き起こしました。
- **URL の悪意に関する評価**

^\*^Defender for Office 365 のみ

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出テクノロジ**: グラフの同じ検出テクノロジ値。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **検出**: グラフと同じ値。
- **優先アカウント保護**: **はい** 、 **いいえ**。 詳細については、「Office 365の[Microsoft Defenderの優先度アカウントを構成して確認する](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **評価**: **はい** または **いいえ**。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

Defender for Microsoft 365 では、脅威保護の状態レポートのEmailの概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### ポリシーの種類別のグラフの内訳

[Image: 脅威保護の状態レポートのフィッシングメール、スパムメール、またはマルウェアメールの [ポリシーの種類] ビュー。]

[**Email &gt;フィッシングによるデータの表示**]、[**Email &gt;スパム別のデータの表示**]、または [**Email &gt;マルウェアによるデータの表示]** ビューで、[**ポリシーの種類別のグラフの内訳**] を選択すると、次の情報がグラフに表示されます。

- **マルウェア対策**
- **安全な添付ファイル**^\*^
- **フィッシング対策**
- **スパム対策**
- **メール フロー ルール** (トランスポート ルールとも呼ばれます)
- **Others**

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出技術**: Email 別のデータの表示&gt; Phish 別のデータの表示と、検出技術別のグラフの内訳で説明されているものと同じ検出技術の値です。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **検出**: この記事および [検出テクノロジ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#detection-technologies) で前述したとおりの検出テクノロジの値。
- **優先アカウント保護**: **はい** 、 **いいえ**。 詳細については、「Office 365の[Microsoft Defenderの優先度アカウントを構成して確認する](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **評価**: **はい** または **いいえ**。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

^\*^Defender for Office 365 のみ

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

Defender for Microsoft 365 では、脅威保護の状態レポートのEmailの概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### Email &gt; Phish 別にデータを表示し、脅威分類別のグラフの内訳を表示する (Defender for Office 365)

[Image: 脅威保護の状態レポートのフィッシングメールの脅威分類ビュー。]

Defender for Office 365の脅威分類では、AI を使用して脅威を特定して分類します。 詳細については、「Office 365の[Microsoft Defenderでの脅威の分類」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-threat-classification)参照してください。

**Email &gt; Phish 別にデータを表示** ビューで、**脅威の分類別のグラフの内訳** を選択すると、グラフに次の情報が表示されます。

- **PIIの収集**
- **ビジネス インテリジェンス**
- **Invoice**
- **給与**
- **ギフト カード**
- **連絡先の確立**
- **タスク**
- **なし**

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出技術**: Email 別のデータの表示&gt; Phish 別のデータの表示と、検出技術別のグラフの内訳で説明されているものと同じ検出技術の値です。
- **脅威分類**: グラフに表示され、Office 365の[脅威分類に関するMicrosoft Defenderで](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-threat-classification)説明されているのと同じ脅威分類の値。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **検出**セクション:
    - **URL の悪意のある評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別された URL が含まれています。
    - **高度なフィルター**: 機械学習に基づくフィッシングシグナル。
    - **一般的なフィルター**: アナリスト ルールに基づくフィッシングシグナル。
    - **組織内なりすまし**: 組織内のドメインを使用した送信者メール アドレスのスプーフィング。
    - **外部ドメインのなりすまし**: 組織外のドメインを使用した送信者メール アドレスのなりすまし。
    - **DMARC のスプーフィング**: メッセージが [DMARC 認証](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dmarc-configure)に失敗しました。
    - **偽装ブランド**: 既知のブランドの送信者のなりすまし。
    - **混合分析の検出**: 複数のフィルターがメッセージの判定に貢献しました。
    - **ファイルの評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別されたファイルが含まれています。
    - **指紋照合**: メッセージは、以前に検出された悪意のあるメッセージによく似ています。
    - **URL デトネーションの評判**: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)が以前に検出した URL は、他の Microsoft 365 組織でのデトネーションを引き起こしました。
    - **URL の爆発**: [安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about) は、爆発分析中にメッセージ内の悪意のある URL を検出しました。
    - **偽装ユーザー**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365) で指定した、またはメールボックス インテリジェンスを通じて学習した保護された送信者の偽装。
    - **偽装ドメイン**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)で保護のために所有または指定した送信者ドメインの偽装。
    - **メールボックス インテリジェンス偽装**: [フィッシング対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)でのメールボックス インテリジェンスからの偽装検出。
    - **ファイルの爆発**: [安全な添付ファイルは、](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) 爆発分析中に悪意のある添付ファイルを検出しました。
    - **ファイルデトネーションの評判**: 他の Microsoft 365 組織において、[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)の検知機能で以前に検出された添付ファイル。
    - **キャンペーン**: [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)の一部として識別されるメッセージ。
- **脅威の分類**: 値 **[すべて]** のままにするか削除し、空のボックスをダブルクリックして、使用可能な値を選択します。
- **優先アカウント保護**: **はい** 、 **いいえ**。 詳細については、「Office 365の[Microsoft Defenderでの優先度アカウント保護の構成と確認](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection)」を参照してください。
- **評価**: **はい** または **いいえ**。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

脅威保護の状態レポートのEmail概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### 配送状況別のグラフの内訳

[Image: 脅威保護の状態レポートのフィッシングメールとマルウェアメールの配信状態ビュー。]

[**Email &gt;フィッシングによるデータの表示**]、[**Email &gt;スパムによるデータの表示**]、または [**Email &gt;マルウェアによるデータの表示]** ビューで、[**配信状態別のグラフの内訳**] を選択すると、次の情報がグラフに表示されます。

- **ホスト型メールボックス: 受信トレイ**
- **ホステッド メールボックス: 迷惑メール**
- **ホステッド メールボックス: カスタム フォルダー**
- **ホステッド メールボックス: 削除済みアイテム**
- **転送**
- **オンプレミス サーバー: 配信済み**
- **Quarantine**
- **配信に失敗しました**
- **削除**

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **検出技術**: Email 別のデータの表示&gt; Phish 別のデータの表示と、検出技術別のグラフの内訳で説明されているものと同じ検出技術の値です。
- **配信状態**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

    すべての列を表示するには、次の 1 つ以上の手順を実行する必要があります。

    - Web ブラウザーで水平方向にスクロールします。
    - 適切な列の幅を狭くします。
    - お使いの Web ブラウザーで表示を縮小します。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **検出**: この記事および [検出テクノロジ](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#detection-technologies) で前述したとおりの検出テクノロジの値。
- **保護対象**: **MDO** (Defender for Office 365) と **EOP** ([すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about))。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

^\*^Defender for Office 365 のみ

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

最初の列の横にある [チェック] ボックス以外の行の任意の場所をクリックして、詳細テーブルからエントリを選択すると、電子メールの詳細ポップアップが開きます。 この詳細ポップアップは*、Email概要パネル*と呼ばれ、メッセージの[Office 365の Defender のEmail エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)でも利用できる概要情報が含まれています。 Email概要パネルの情報の詳細については、「Email[概要パネル](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page#the-email-summary-panel)」を参照してください。

Defender for Microsoft 365 では、脅威保護の状態レポートのEmailの概要パネルの上部で、次のアクションを使用できます。

- **電子メール エンティティを開く**: 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。
- **アクションの実行**: 詳細については、「 [脅威ハンティング: アクションの実行ウィザード](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#the-take-action-wizard)」を参照してください。

[ **脅威保護の状態** ] ページで、[ **作成] スケジュール**、 **Request レポート**、および **Export** アクションを使用できます。

#### コンテンツ &gt; マルウェア別にデータを表示する

[Image: 脅威保護の状態レポートの [コンテンツ マルウェア] ビュー。]

**コンテンツ&gt;マルウェア別にデータを表示** ビューでは、Microsoft Defender for Office 365 組織のグラフには次の情報が表示されます。

- **マルウェア対策エンジン**: [Microsoft 365 の組み込みウイルス検出](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about)によって SharePoint、OneDrive、Microsoft Teamsで検出された悪意のあるファイル。
- **MDO 爆発**: [SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)によって検出された悪意のあるファイル。
- **ファイルの評判**: メッセージには、以前に他の Microsoft 365 組織で悪意があると識別されたファイルが含まれています。

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **添付ファイルの名前**
- **ワークロード**
- **検出技術**: Email 別のデータの表示&gt; Phish 別のデータの表示と、検出技術別のグラフの内訳で説明されているものと同じ検出技術の値です。
- **ファイル サイズ**
- **最後にユーザーを変更する**

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**。
- **検出**: グラフと同じ値。
- **ワークロード**: **Teams**、 **SharePoint**、 **OneDrive**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **脅威保護の状態]** ページで、 **Export** アクションを使用できます。

#### システムオーバーライド別にデータを表示し、理由別にグラフの内訳を表示する

[Image: 脅威保護の状態レポート内の [メッセージ オーバーライド] ビューと [理由別グラフ内訳] ビュー。]

[ **システムオーバーライド別のデータの表示** ] ビューと [ **理由別のグラフの内訳** ] ビューでは、次のオーバーライド理由情報がグラフに表示されます。

- **データ損失防止**: [データ損失防止 (DLP) ポリシー](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp)によって隔離された電子メール メッセージ。
- **Exchange トランスポート ルール**
- **排他設定 (Outlook)**
- **IP 許可**
- **オンプレミスのスキップ**
- **組織で許可されているドメイン**: ドメインは [、スパム対策ポリシーの許可されたドメインの一覧で](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#allow-and-block-lists-in-anti-spam-policies)指定されます。
- **組織で許可される送信者**: 送信者は、 [スパム対策ポリシーの許可された送信者の一覧で](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#allow-and-block-lists-in-anti-spam-policies)指定されます。
- **フィッシング シミュレーション**: 詳細については、「 [Microsoft 以外のフィッシング シミュレーションをユーザーに配信し、フィルター処理されていないメッセージを SecOps メールボックスに配信する」を](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)参照してください。
- **送信者ドメイン一覧**
- **TABL - URL とファイルの両方が許可されます**
- **TABL - 許可されるファイル**
- **TABL - ファイルがブロックされました**
- **TABL - 許可される URL**
- **TABL - URL がブロックされました**
- **TABL 送信者の電子メール アドレス許可**
- **TABL 送信者の電子メール アドレス ブロック**
- **TABL スプーフィング ブロック**
- **サード パーティ製フィルター**
- **信頼済み連絡先リスト - アドレス帳に登録されている送信者**
- **信頼された受信者アドレス一覧**
- **信頼された受信者ドメインの一覧**
- **信頼された送信者の一覧 (Outlook)**
- **ユーザー セーフ ドメイン**
- **ユーザーの安全な差出人**
- **ZAP が有効になっていない**

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **システムオーバーライド**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **理由**: グラフと同じ値。
- **配信場所**: **迷惑メール フォルダーが有効になっていない** と **SecOps メールボックス**。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **脅威保護の状態]** ページで、 **Export** アクションを使用できます。

#### システムオーバーライド別にデータを表示し、配信場所別にグラフの内訳を表示する

[Image: 脅威保護の状態レポートの [メッセージ オーバーライド] 表示と [配信場所別グラフ内訳] 表示。]

[ **システムオーバーライド別のデータの表示** ] ビューと [ **配信場所別のグラフの内訳** ] ビューでは、次のオーバーライド理由情報がグラフに表示されます。

- **迷惑メール フォルダーが有効になっていない**
- **SecOps メールボックス**: 詳細については、「 [Microsoft 以外のフィッシング シミュレーションをユーザーに配信し、フィルター処理されていないメッセージを SecOps メールボックスに配信する」](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)を参照してください。

グラフの下の詳細テーブルでは、次の情報を使用できます。

- **Date**
- **件名**
- **Sender**
- **受信者**
- **システムオーバーライド**
- [**Sender IP (送信者の IP)**]
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **理由**: ポリシーの種類別のグラフの内訳と同じ値
- **配信場所**: **迷惑メール フォルダーが有効になっていない** と **SecOps メールボックス**。
- **Direction**: 値を **All** のままにするか削除し、空のボックスをダブルクリックして、**受信**、**送信**、または **組織内** を選択します。
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。
- **[ドメイン**]: [ **すべて]** のままにするか、削除し、空のボックスをダブルクリックして、 [承認済みのドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)を選択します。
- **ポリシーの種類**: **[すべて]**または次のいずれかの値を選択します。
    - **マルウェア対策**
    - **添付ファイル保護**
    - **フィッシング対策**
    - **スパム対策**
    - **メール フロー ルール** (トランスポート ルール)
    - **Others**
- **ポリシー名 (詳細テーブル ビューのみ)**: **[すべて** ] または特定のポリシーを選択します。
- **受信者 (コンマで区切られた)**

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **脅威保護の状態]** ページで、 **Export** アクションを使用できます。

### 上位のマルウェア レポート

**[上位のマルウェア**] レポートには、マルウェア対策保護によって検出されたさまざまな種類[のマルウェア](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)が表示されます。

 の https://security.microsoft.com/emailandcollabreport ページで、**トップ マルウェア** を見つけてください。

円グラフのくさびの上にマウス ポインターを合わせると、マルウェア名と、マルウェアに含まれるメッセージの数が表示されます。

[Image: [Email & コラボレーション レポート] ページの [トップ マルウェア] ウィジェット。]

[ **詳細の表示]** を選択して、[ **上位のマルウェア レポート** ] ページに移動します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/TopMalwareを使用します。

[ **上位マルウェア レポート** ] ページに、より大きなバージョンの円グラフが表示されます。 グラフの下の詳細テーブルは、次の情報を示しています。

- **上位のマルウェア**: マルウェア名
- **カウント**: マルウェアを含むメッセージの数。

[ **Filter]** を選択して、開いたポップアップで **[開始日** ] と [ **終了日** ] の値を選択してレポートを変更します。

[ **Top malware** ]\(トップ マルウェア\) ページで、[ **][スケジュールの作成** ] と [ **エクスポート** ] アクションを使用できます。

[Image: [上位マルウェア レポート] ビュー。]

### 上位の送信者と受信者のレポート

**上位の送信者と受信者**のレポートは、クラウド メールボックスを持つすべての組織と、Defender for Office 365 (アドオン サブスクリプションに含まれるか) を持つ Microsoft 365 組織で使用できます。 ただし、レポートには異なるデータが含まれています。 たとえば、Defender for Office 365を持たない組織は、上位のマルウェア、スパム、フィッシング (なりすまし) 受信者に関する情報を表示できますが、偽装[保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)によって検出された[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)やフィッシングによって検出されたマルウェアに関する情報は表示されません。

**[上位の送信者と受信者**] レポートには、organizationの上位 20 人のメッセージ送信者と、Microsoft 365 保護機能によって検出されたメッセージの上位 20 人の受信者が表示されます。 既定では、レポートには過去 1 週間のデータが表示されますが、過去 90 日間はデータを使用できます。

 の https://security.microsoft.com/emailandcollabreport ページで、**上位の送信者と受信者** を見つけます。

円グラフの楔にカーソルを合わせると、送信者または受信者のメッセージ数が表示されます。

[Image: [レポート] ダッシュボードの [上位の送信者と受信者] ウィジェット。]

[ **詳細の表示** ] を選択して、[ **上位の送信者と受信者** ] ページに移動します。 または、レポートに直接移動するには、次のいずれかの URL を使用します。

- **Defender for Office 365 を導入していない Microsoft 365 組織**: https://security.microsoft.com/reports/TopSenderRecipient
- **Defender for Office 365 が含まれている、またはアドオン サブスクリプションとして利用している Microsoft 365 組織**: https://security.microsoft.com/reports/TopSenderRecipientsATP

[ **上位の送信者と受信者** ] ページに、より大きなバージョンの円グラフが表示されます。 次のグラフを使用できます。

- **上位のメール送信者のデータを表示する** (既定のビュー)
- **上位のメール受信者のデータを表示する**
- **上位のスパム受信者のデータを表示する**
- **上位のマルウェア受信者のデータを表示する**
- **上位のフィッシング受信者のデータを表示する**
- **上位のマルウェア受信者 (MDO) のデータを表示する**
- **上位のフィッシング受信者 (MDO) のデータを表示する**
- **上位 intra.org メール送信者のデータを表示する**
- **上位 intra.org メール受信者のデータを表示する**
- **上位 intra.org スパム受信者のデータを表示する**
- **上位の intra.org マルウェア受信者のデータを表示する**
- **上位 intra.org フィッシング受信者のデータを表示する**
- **上位 intra.org フィッシング受信者 (MDO) のデータを表示する**
- **上位の intra.org マルウェア受信者 (MDO) のデータを表示する**

円グラフのくさびの上にマウス ポインターを合わせると、その特定の送信者または受信者のメッセージ数が表示されます。

グラフごとに、グラフの下の詳細テーブルに次の情報が表示されます。

- **電子メール アドレス**
- **アイテム数**
- **タグ**: ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

[ **Filter]** を選択して、表示されるポップアップで次の値の 1 つ以上を選択してレポートを変更します。

- **日付 (UTC)** **開始日** と **終了日**
- **タグ**: 値 **[すべて]** のままにするか、削除し、空のボックスをダブルクリックして、[アカウントの **優先度**] を選択します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

フィルターの構成が完了したら、[ **適用**]、[ **キャンセル]**、または [ **クリア フィルター**] を選択します。

[ **上位の送信者と受信者** ] ページで、[ **エクスポート** ] アクションを使用できます。

[Image: [上位の送信者と受信者] レポートの [上位のメール送信者のデータを表示する] ビュー。]

### URL の保護に関するレポート

**URL 保護レポート**は、Office 365のMicrosoft Defenderでのみ使用できます。 詳細については、「 [URL 保護レポート」を](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#url-protection-report)参照してください。

### ユーザーが報告したメッセージ レポート

重要

**ユーザーが報告したメッセージ** レポートが正しく機能するためには、Microsoft 365 organizationで**監査ログを有効にする必要があります** (既定ではオンになっています)。 詳細については、「[監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

**[ユーザーが報告したメッセージ**] レポートには、[Outlook の組み込みの \[レポート\] ボタン](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook)を使用して、ユーザーが迷惑メール、フィッシング詐欺、または良好なメールとして報告した電子メール メッセージに関する情報が表示されます。

 にある https://security.microsoft.com/emailandcollabreport ページで、**ユーザーから報告されたメッセージ** を見つけて、**詳細を表示** を選択します。 または、レポートに直接移動するには、 https://security.microsoft.com/reports/userSubmissionReportを使用します。

Defender ポータルの **[申請**] ページの [**ユーザーが報告**した] タブに直接移動するには、[**提出に移動**] を選択します。

[Image: [Email & コラボレーション レポート] ページのユーザーから報告されたメッセージ ウィジェット。]

グラフには、次の情報が表示されます。

- **迷惑メールではない**
- **フィッシング**
- **スパム**

グラフの下の詳細テーブルには同じ情報が表示され、 の **提出** ページにある https://security.microsoft.com/reportsubmission?viewid=user タブで利用できるものと同じアクションがあります:

- **列のカスタマイズ**
- **グループ**
- **フィルター**
- **としてマークして通知する**
- **分析のために Microsoft に送信する**

詳細については、「[Microsoft に対してユーザーが報告したメッセージを表示する」および「ユーザーが報告したメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#view-user-reported-messages-to-microsoft)[に対する管理アクション](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#admin-actions-for-user-reported-messages)」を参照してください。

[Image: ユーザーが報告したメッセージ レポート。]

レポート ページで、 **Export** アクションを使用できます。

### これらのレポートを表示するには、どのようなアクセス許可が必要ですか?

この記事で説明されているレポートを表示して使用するには、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

- [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**Email & collaboration**&gt;**Defender for Office 365** のアクセス許可が**アクティブ**な場合。Defender ポータルにのみ影響し、PowerShell には影響しません）: **承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)** または **承認と設定/システム設定/読み取り専用**。
- [Microsoft Defender ポータルのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions): 次のいずれかの役割グループのメンバーシップ。
    - **組織の管理**¹
    - **セキュリティ管理者**
    - **セキュリティ リーダー**
    - **グローバル リーダー**
- [Microsoft Entraアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **Microsoft Entra IDのグローバル管理者** ¹ ²、**セキュリティ管理者**、**セキュリティ閲覧者**、または**グローバル閲覧者**ロールのメンバーシップは、ユーザーに Microsoft 365 の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

¹ **組織管理** 役割グループまたは **グローバル管理者** ロールのメンバーシップは、レポートの **作成スケジュール** または **Request レポート** アクション (使用可能な場合) を使用するために必要です。

重要

² Microsoft は、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### レポートにデータが表示されない場合はどうすればよいですか?

レポートにデータが表示されない場合は、レポート フィルターをチェックし、メッセージを検出してアクションを実行するように脅威ポリシーが構成されていることをダブルチェックします。 詳細については、次の記事を参照してください。

- [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)
- [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)
- [スパム フィルタリングをオフにする操作方法](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-faq#how-do-i-turn-off-spam-filtering-)

### レポート情報のダウンロードとエクスポート

レポートとレポート内の特定のビューによっては、メイン レポート ページで次の 1 つ以上のアクションを使用できる場合があります。

- **エクスポート**
- **スケジュールの作成**
- **要求レポート**

#### レポート データをエクスポートする

ヒント

- エクスポート時に構成されたフィルターは、エクスポートされたデータに影響します。
- エクスポートされたデータが 150,000 エントリを超える場合、データは複数のファイルに分割されます。

1. レポート ページで、[ **Export**] を選択します。
2. 開いた **[エクスポート条件]** ポップアップで、次の設定を確認して構成します。

    - **エクスポートするビューを選択します**。次のいずれかの値を選択します。
        - **概要**: 過去 90 日間のデータを使用できます。 既定値。
        - **詳細**: 過去 30 日間のデータを使用できます。 1 日の日付範囲がサポートされています。
    - **日付 (UTC)**:
        - **開始日**: 既定値は 3 か月前です。
        - **終了日**: 既定値は今日です。

    **条件のエクスポート** フライアウトでの操作が完了したら、[**エクスポート**] を選択します。

    [ **エクスポート]** ボタンが **[エクスポート** ] に変わり、進行状況バーが表示されます。
3. 開いた [ **名前を付けて保存** ] ダイアログには、.csv ファイルの既定の名前とダウンロード場所 (既定ではローカルダウンロード フォルダー) が表示されますが、これらの値を変更し、[ **保存** ] を選択してエクスポートしたデータをダウンロードできます。

    「security.microsoft.com が複数のファイルをダウンロードしようとしています」というダイアログが表示されたら、[**許可**] を選択します。

#### 定期的なレポートをスケジュールする

スケジュールされたレポートを作成するには、Exchange Onlineの**組織管理**ロールのメンバーであるか、Microsoft Entra IDの**グローバル管理者**^\*^ロールである必要があります。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

1. レポート ページで、[ **スケジュールの作成** ] を選択して、新しいスケジュールされたレポート ウィザードを開始します。
2. [ **スケジュールされたレポートの名前** ] ページで、[ **名前** ] の値を確認またはカスタマイズし、[ **次へ**] を選択します。
3. [ **基本設定の設定** ] ページで、次の設定を確認または構成します。

    - **頻度**: 次のいずれかの値を選択します。
        - **週単位** (既定値)
        - **日単位** (この値ではグラフにデータが表示されません)
        - **毎月**
    - **開始日**: レポートの生成を開始する日付を入力します。 既定値は現在です。
    - **[有効期限]:** レポートの生成が終了する日付を入力します。 既定値は今日から 1 年です。

    [ **基本設定の設定** ] ページが終了したら、[ **次へ**] を選択します。
4. [ **フィルターの選択]** ページで、次の設定を構成します。

    - **方向**: 次のいずれかの値を選択します。
        - **すべて** (既定値)
        - **送信**
        - **受信**
    - **[送信者のアドレス]**
    - **受信者の住所**

    [ **フィルターの選択** ] ページが完了したら、[ **次へ**] を選択します。
5. [受信者] ページ **で** 、[ **メールの送信先** ] ボックスでレポートの受信者を選択します。 既定値はメール アドレスですが、次のいずれかの手順を実行して他のユーザーを追加できます。

    - ボックス内をクリックし、解決するユーザーの一覧を待ってから、ボックスの下の一覧からユーザーを選択します。
    - ボックス内をクリックし、値の入力を開始し、ボックスの下の一覧からユーザーを選択します。

    一覧からエントリを削除するには、エントリの横にある [  ] を選択します。

    [ **受信者]** ページが完了したら、[ **次へ**] を選択します。
6. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー] ページ**が完了したら、[送信] を選択**します**。
7. [ **新しいスケジュールされたレポートが作成されました** ] ページで、リンクを選択してスケジュールされたレポートを表示したり、別のレポートを作成したりできます。

    [ **新しいスケジュールされたレポートの作成** ] ページが完了したら、[完了] を選択 **します**。

レポートは、構成したスケジュールに基づいて、指定した受信者に電子メールで送信されます

スケジュールされたレポート エントリは、次のサブセクションで説明されているように、[ **管理されたスケジュール** ] ページで使用できます。

##### 既存のスケジュールされたレポートを管理する

定期的なレポートのスケジュールに関するページの説明に従ってスケジュールされたレポートを作成すると、スケジュールされたレポート エントリは、Defender ポータルの **[スケジュールの管理**] ページで使用できます。

https://security.microsoft.comのMicrosoft Defender ポータルで、[**レポート**&gt;Email &**コラボレーション**] に移動し&gt;**[スケジュールの管理**] を選択します。 または、[ **スケジュールの管理** ] ページに直接移動するには、 https://security.microsoft.com/ManageSubscriptionを使用します。

[ **スケジュールの管理** ] ページには、スケジュールされたレポート エントリごとに次の情報が表示されます。

- **開始日をスケジュールする**
- **スケジュール名**
- **レポートの種類**
- **Frequency**
- **最後に送信された**

リストを標準間隔からコンパクト間隔に変更するには、[ **リストの間隔をコンパクトまたは標準に変更**する] を選択し、[ **Compact リスト**] を選択します。

[ **検索** ] ボックスを使用して、既存のスケジュールされたレポート エントリを見つけます。

スケジュールされたレポート設定を変更するには、次の手順を実行します。

1. [チェック] ボックス以外の行の任意の場所をクリックして、スケジュールされたレポート エントリを選択します。
2. 開いた詳細ポップアップで、次のいずれかの手順を実行します。

    - [ **編集名]** を選択して、スケジュールされたレポートの名前を変更します。
    - セクションの **[編集]** リンクを選択して、対応する設定を変更します。

    設定と構成手順は、「 定期的なレポートのスケジュール」の説明と同じです。

スケジュールされたレポート エントリを削除するには、次のいずれかの方法を使用します。

- スケジュールされた 1 つ以上のレポートの横にある [チェック] ボックスを選択し、メイン ページに表示される [**削除**] アクションを選択します。
- [チェック] ボックス以外の行の任意の場所をクリックしてスケジュールされたレポートを選択し、開いた詳細ポップアップで [**削除**] を選択します。

開いた警告ダイアログを読み、[OK] **を選択します**。

[スケジュールの **管理** ] ページに戻ると、削除されたスケジュールされたレポート エントリは一覧に表示されなくなり、スケジュールされたレポートの以前のレポートは削除され、ダウンロードできなくなります。

#### オンデマンド レポートのダウンロードを要求する

オンデマンド レポートを作成するには、Exchange Onlineの **Organization 管理**ロールのメンバーであるか、Microsoft Entra IDの**グローバル管理者**^\*^ロールである必要があります。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

1. レポート ページで、 **Request レポート** を選択して、新しいオンデマンド レポート ウィザードを開始します。
2. [ **オンデマンド レポートの名前** ] ページで、[ **名前** ] の値を確認またはカスタマイズし、[ **次へ**] を選択します。
3. [ **基本設定の設定** ] ページで、次の設定を確認または構成します。

    - **開始日**: レポート データの開始日を入力します。 既定値は 1 か月前です。
    - **[有効期限]:** レポート データの終了日を入力します。 既定値は現在です。

    [ **オンデマンド レポートの名前** ] ページが完了したら、[ **次へ**] を選択します。
4. [受信者] ページ **で** 、[ **メールの送信先** ] ボックスでレポートの受信者を選択します。 既定値はメール アドレスですが、次のいずれかの手順を実行して他のユーザーを追加できます。

    - ボックス内をクリックし、解決するユーザーの一覧を待ってから、ボックスの下の一覧からユーザーを選択します。
    - ボックス内をクリックし、値の入力を開始し、ボックスの下の一覧からユーザーを選択します。

    一覧からエントリを削除するには、エントリの横にある [  ] を選択します。

    [ **受信者]** ページが完了したら、[ **次へ**] を選択します。
5. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー] ページ**が完了したら、[送信] を選択**します**。
6. [ **新しいオンデマンド レポートの作成** ] ページで、リンクを選択して別のレポートを作成できます。

    **[新しいオンデマンド レポートの作成**] ページが完了したら、[完了] を選択**します**。

レポート作成タスク (および最終的には完成したレポート) は、次のサブセクションで説明されているように、[ **ダウンロード用レポート]** ページで使用できます。

##### レポートのダウンロード

オンデマンド レポートをダウンロードするには、Exchange Onlineの **Organization 管理**ロールのメンバーであるか、Microsoft Entra IDの**グローバル管理者**^\*^ロールである必要があります。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

「オンデマンド レポートのダウンロードを要求する」の説明に従ってオンデマンド レポートを要求した後、レポートの状態を確認し、最終的に Defender ポータルの**ダウンロード用レポート** ページでレポートをダウンロードします。

https://security.microsoft.comのMicrosoft Defender ポータルで、[**レポート**&gt;Email &**コラボレーション**] に移動し&gt;**ダウンロードするレポート**を選択します。 または、[ **ダウンロード用レポート]** ページに直接移動するには、 https://security.microsoft.com/ReportsForDownloadを使用します。

[ **ダウンロード用レポート]** ページには、使用可能なレポートごとに次の情報が表示されます。

- **開始日**
- **名前**
- **レポートの種類**
- **最後に送信された**
- **状態**:
    - **保留中**: レポートはまだ作成中であり、まだダウンロードできません。
    - **完了 - ダウンロードの準備完了**: レポートの生成が完了し、レポートをダウンロードできます。
    - **完了 - 結果が見つかりません**: レポートの生成は完了しましたが、レポートにはデータが含まれていないため、ダウンロードできません。

レポートをダウンロードするには、レポートの開始日の横にある [チェック] ボックスを選択し、表示される [**レポートのダウンロード**] アクションを選択します。

[ **検索** ] ボックスを使用して、既存のレポートを見つけます。

開いた [ **名前を付けて保存** ] ダイアログには、.csv ファイルの既定の名前とダウンロード場所 (既定ではローカルダウンロード フォルダー) が表示されますが、これらの値を変更し、[ **保存** ] を選択してレポートをダウンロードできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/reports-mdo-email-collaboration-dashboard"} -->
## Defender for Office 365 の概要ダッシュボード - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/reports-mdo-email-collaboration-dashboard
- Service: defender-office-365
- Article date: 2025-08-01
- Summary: 管理者は、Microsoft Defender ポータルの [概要] ダッシュボードOffice 365 Microsoft Defenderに関する情報について学習できます。

Microsoft Defender ポータル内の [Microsoft Defender for Office 365 の概要] ダッシュボードには、Microsoft Defender for Office 365 の有効性が示されます。 [Defender ポータル](https://security.microsoft.com)の**Email & collaboration**&gt;**概要**でダッシュボードを開くか、https://security.microsoft.com/emailandcollaborationoverviewreportで直接開きます。

[ **概要** ] ページの情報は、次の領域に編成されています。

- Defender for Office 365の概要
- セクションを最適化
- Risky によるセクションの許可
- 分析情報のセクション

ダッシュボードとレポートを表示するために必要なアクセス許可については、「これらのレポートを [表示するために必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#what-permissions-are-needed-to-view-these-reports)」を参照してください。

既定では、ページ上のデータは過去 30 日間に表示されます。

[Image: Microsoft Defender ポータルのEmailとコラボレーションの概要レポート ページのスクリーンショット。]

### Defender for Office 365の概要

ページの上部にある **Defender for Office 365**概要の情報については、次のサブセクションで説明します。

#### フィッシング/マルウェア効果カード

**フィッシング/マルウェアの有効性**カード上のグラフは、電子メール メッセージのフィッシングやマルウェアに対するOffice 365に対する Defender によって与えられた保護を視覚的に表しています。

- **配信前**: 受信者のメールボックスに到達する前にアイテムが検出されました。
- **配信後**: アイテムが [0 時間の自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) を使用して受信者のメールボックスに配信された後に削除されたアイテム。
- **キャッチされていない**: ZAP によって識別されたが削除できなかったアイテムが配信されました。 例:
    - 削除または修復を管理します。
    - 特定のメールボックスに対して ZAP が無効になっています。
    - [メッセージを](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)マルウェアまたはフィッシングとして識別する Microsoft への送信を管理します。
    - ユーザーの削除。
    - Microsoft 以外のセキュリティ プロバイダーの削除。

パーセンテージ値は、各カテゴリのメッセージ数を、選択したレビュー期間中の悪意のあるマルウェアとフィッシングメールの合計数で割った値です。

グラフ内のカテゴリにカーソルを合わせると、レビュー期間の各カテゴリのメッセージ数が表示されます。 割合にマウス ポインターを合わせると、メッセージの合計数が表示されます

[Image: Email & コラボレーションの概要レポート ページの Defender for Office 365 セクションのフィッシング/マルウェアの有効性カードのスクリーンショット。]

ヒント

- フィルターを調整し、有効性の値を正しく計算できるように、誤検知と偽陰性を Microsoft に送信することが重要です。
    - Microsoft によって検出されない偽陰性は、有効性の計算には含まれません。 検出されないエンティティを送信すると、これらの数を **キャッチされない** 計算に含めることができます。
    - Microsoft によって検出された誤検知は、有効性の計算から削除されます。

お客様からのフィードバックに基づいて、**配信前**、**配信後**、**未キャッチ**の各コンポーネントが、organizationの保護状態を最も正確に反映するように決定しました。 別の効果レポートを作成するには、「[Microsoft Sentinelのブックを使用してカスタム電子メール セキュリティ レポートとダッシュボードを作成する」](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/build-custom-email-security-reports-and-dashboards-with-workbooks-in-microsoft-s/4352242)または「付録」セクションの高度なハンティング クエリを参照してください。

#### 脅威検出カード

**[脅威**検出] カードのグラフには、選択したレビュー期間中に次のテクノロジによって検出されたメッセージの数が表示されます。

- **マルウェア**: 検出テクノロジの内訳は、[**脅威保護の状態**] レポートの [[Email &gt;マルウェア別のデータの表示\] および \[検出テクノロジ別のグラフの内訳\] で](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)確認できます。
- **フィッシング**: 検出技術別の内訳は、**脅威対策状態**レポート内の [メール別データ表示 &gt; フィッシングと検出技術別の内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)で確認できます。
- **スパム**: 検出テクノロジの内訳は、[**脅威保護の状態**] レポートの [Email &gt;[スパム別のデータの表示\] および \[検出テクノロジ別のグラフの内訳\] で](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--spam-and-chart-breakdown-by-detection-technology)確認できます。
- **偽装**: Email次のいずれかの脅威として検出されます。

    - **偽装ブランド**
    - **偽装ユーザー**
    - **偽装ドメイン**
    - **メールボックス インテリジェンスのなりすまし**

    検知結果の内訳は、**脅威対策状態**レポートの [メール別データ &gt; フィッシングおよび検知技術別の内訳グラフ](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)で確認できます。
- **爆発**: Defender for Office 365 の*安全なリンク*と[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)によって、仮想環境でファイルと URL を開くことによって検出されたメッセージ ([爆発](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about))。 検出テクノロジの内訳は、 **脅威保護の状態** レポートの次の下にあります。

    - [Email &gt;マルウェア別のデータ表示と、検出技術別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)
    - [メール別データを見る &gt; 検出技術別のフィッシングおよびチャートの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)。
- **Zap**: [0 時間自動消去 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge) による配信後に有害な電子メール メッセージが検出され、削除されました。 詳細については、 [配信後アクティビティ レポートを](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#post-delivery-activities-report) 参照してください。
- **Microsoft 以外のソリューション**: Microsoft 以外のソリューションによる検出。

グラフ内のカテゴリにカーソルを合わせると、レビュー期間の各カテゴリのメッセージ数が表示されます。

[Image: [Email & コラボレーションの概要] レポート ページの [Defender for Office 365] セクションにある [脅威検出] カードのスクリーンショット。]

### 最適化セクション

**[最適化**] セクションの情報については、次のサブセクションで説明します。

#### 優先アカウント カード

**[Priority accounts**]\(優先度アカウント\) カードのグラフには、カスタマイズされた保護を受けるために優先度アカウントとして指定したメッセージ送信者の数が表示されます。 優先度アカウントの詳細については、「優先順位アカウントの [管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。

さらにアカウントを指定するには、**従業員の追加** を選択して、 にある Microsoft 365 管理センターの https://admin.cloud.microsoft/?#/priorityaccounts ページに移動します。

グラフ内のカテゴリにカーソルを合わせると、 **オンボードされた** 優先度アカウントと **[開いているスロット**] の数が表示されます。 優先度アカウントの最大数は 250 です。

[Image: [Email & コラボレーションの概要] レポート ページの [最適化] セクションにある [優先度アカウント] カードのスクリーンショット。]

#### 姿勢に関する推奨事項カード

**[ポリシーの推奨事項**] カードのグラフには、[安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)と[安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about) ポリシーによって直接保護されているユーザーの数が、ユーザーの合計数に対する割合として表示されます (値 100% はすべてのユーザーが保護されていることを意味します)。 数値は、 [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) の次の推奨アクションに **[状態]** の値が `Completed`かどうかから取得されます。

- 安全なリンク: **電子メール メッセージの安全なリンク ポリシーを作成する**
- 安全な添付ファイル: **安全な添付ファイル ポリシーが有効になっていることを確認する**

グラフ内のカテゴリにカーソルを合わせると、**影響を受けるユーザー**の数 (organization内のユーザーの合計数) と**保護されたユーザー** (Microsoft セキュア スコア の推奨アクションによって定義されている安全なリンクまたは安全な添付ファイル ポリシーによって保護されたユーザー) が表示されます。

**注**:

- [組み込みの保護](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)プリセット セキュリティ ポリシーは、既定ですべてのユーザーに安全なリンクと安全な添付ファイルの保護の基本的なレベルを提供します ([受信者を除外](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-add-exclusions-to-the-built-in-protection-preset-security-policy)することもできます)。
- ユーザーは、次のいずれかの設定から、より高いレベルの安全なリンクと安全な添付ファイルの保護を取得します。
    - [Standardまたは厳密な事前設定されたセキュリティ ポリシーを有効](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)にし、ユーザーが **Defender for Office 365保護**に含まれていることを確認します。
    - ユーザーをメンバーとして使用 [して、](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure#use-the-microsoft-defender-portal-to-create-safe-links-policies) カスタム [の安全なリンク ポリシーまたは安全な添付ファイル ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure#use-the-microsoft-defender-portal-to-create-safe-attachments-policies) を作成します。

[Image: [電子メールとコラボレーションの概要] レポート ページの [最適化] セクションにある [Posture の推奨事項] カードのスクリーンショット。]

### Risky が許可するセクション

**Risky allows** セクションの情報については、次のサブセクションで説明します。

#### メッセージ送信可能カード

**許可されるメッセージ数**カードには、保護をバイパスするユーザーまたは組織の[許可エントリ](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)によって許可されるメッセージ数が表示されます。

- 許可されるメッセージの合計数。
- **フィッシング** メッセージが許可されます。
- **スパム** メッセージが許可されます。
- **適切な** メッセージが許可されます。

[Image: 「メールとコラボレーションの概要レポート」ページの Risky の許可セクションにある「メッセージ許可カード」のスクリーンショット。]

#### テナント許可タイプのカード

**[テナント許可の種類**] カードには、テナントの許可/ブロック リストに含まれる許可エントリの種類を含むテーブルが表示されます。これにより、ユーザー メールボックスに不適切なメールが配信されます。

- **許可タイプ**列:
    - [URL](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-urls-configure#create-allow-entries-for-urls)
    - [ファイル ハッシュ](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-files-configure#create-allow-entries-for-files)
    - [Sender](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-email-spoof-configure#create-allow-entries-for-domains-and-email-addresses)
    - [IP 許可](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-ip-addresses-configure#create-allow-entries-for-ipv6-addresses)
- **[許可されたメッセージ** ] 列: 選択したレビュー期間に許可されるメッセージの数。

[Image: 「メールとコラボレーションの概要」レポートページの Risky の許可セクションにある「メッセージ許可カード」のスクリーンショット。]

#### Exchange トランスポート ルール カード

**Exchange トランスポート ルール** カードには、それ以外の場合はブロックされるメッセージを許可するメール フロー ルール (トランスポート ルールとも呼ばれます) が表示されます。

- **ルール ID**
- **許可されるメッセージ**: 選択したレビュー期間中に許可されたメッセージの数。

**ルールの確認** を選択して、 にある Exchange 管理センター (EAC) の https://admin.cloud.microsoft/exchange#/transportrules ページに移動します。

[Image: 「メールとコラボレーションの概要」レポートページの Risky の許可セクションにある 「Exchange 転送ルール カード」のスクリーンショット。]

### Insights セクション

**Insights** セクションの情報については、次のサブセクションで説明します。

#### 上位の注目攻撃カード

**[トップ トレンド攻撃**] カードのグラフには、選択したレビュー期間で最も発生したフィッシング攻撃の種類がボリューム別に表示されます。

Defender for Office 365の脅威分類では、大規模言語モデル (LLM)、小規模言語モデル (SLM)、機械学習 (ML) モデルなどの高度なテクノロジを使用して、電子メールベースの脅威を自動的に検出して分類します。

フィッシング攻撃の種類別の内訳は、**脅威保護の状態**レポートの [\[電子メール &gt; フィッシング\] によるデータの表示および \[脅威分類\] によるグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-threat-classification-defender-for-office-365) でも確認できます。

[Image: [Email & コラボレーションの概要] レポート ページの [分析情報] セクションにある [上位のトレンド攻撃] カードのスクリーンショット。]

#### 新たな脅威カード

**新たな脅威**カードは、Microsoft セキュリティ研究者が観察した注目すべきキャンペーンを示しています。

#### Microsoft 365 Secure Email Gateway のパフォーマンス カード

**Microsoft 365 Secure Email Gateway のパフォーマンス** カード上のグラフは、Defender for Office 365の有効性を他のセキュリティで保護された電子メール ゲートウェイと比較しています。 公平性を確保するために、1,000 人のアクティブ ユーザーごとに、見逃したフィッシングメッセージとマルウェア メッセージの数が正規化されます。

[Image: Email &コラボレーションの概要レポート ページの Insights セクションにある Microsoft 365 Secure Email Gateway のパフォーマンス カードのスクリーンショット。]

### 付録: Defender for Office 365 Plan 2 の高度なハンティング効果クエリ

Defender for Office 365 Plan 2 を持つ組織は、[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)で次のクエリを使用して、**フィッシング/マルウェアの有効性**カードで同じデータを生成できます。

注:

高度なハンティングデータとレポートデータの更新と有効期限のレートが異なるため、数値が若干異なる場合があります。

```kusto
let _startTime = ago(30d);
let _endTime = now();
let PreDelivery = toscalar(
    EmailEvents
    | where Timestamp between (_startTime .. _endTime)
        and EmailDirection == "Inbound"
        and (ThreatTypes contains "Phish" or ThreatTypes contains "Malware")
    | where not(DeliveryAction == "Blocked" and DeliveryLocation in ("Dropped","Failed"))
    | extend MDO_detection = parse_json(DetectionMethods)
    | extend FirstDetection = iif(isempty(MDO_detection), "Clean", tostring(bag_keys(MDO_detection)[0]))
    | extend FirstSubcategory = iif(FirstDetection != "Clean" and array_length(MDO_detection[FirstDetection]) > 0, strcat(FirstDetection, ": ", tostring(MDO_detection[FirstDetection][0])), "No Detection (clean)")
    | summarize PreDelivery = count()
);
let PostDelivery = toscalar(
    EmailPostDeliveryEvents
    | where Timestamp between (_startTime .. _endTime)
        and ActionType in ("Malware ZAP","Phish ZAP")
        and ActionResult in ("Success","UserTriaged")
    | summarize PostDelivery = count()
);
let Uncaught = toscalar(
    EmailPostDeliveryEvents
    | where Timestamp between (_startTime .. _endTime)
        and ActionType in ("Malware ZAP","Phish ZAP")
        and ActionResult !in ("Success", "UserTriaged")
    | summarize Uncaught = count()
);
let PreDeliveryReal = toreal(PreDelivery);
let PostDeliveryReal = toreal(PostDelivery);
let UncaughtReal = toreal(Uncaught);
let Effectiveness = round(
    iif(
        (PreDeliveryReal + PostDeliveryReal + UncaughtReal) == 0,
        0.0,
        ((PreDeliveryReal + PostDeliveryReal) / (PreDeliveryReal + PostDeliveryReal + UncaughtReal)) * 100.0
    ), 2
);
union
    (print StatisticName = "Pre-Delivery Catch", Value = PreDeliveryReal),
    (print StatisticName = "Post-Delivery Catch", Value = PostDeliveryReal),
    (print StatisticName = "Failed ZAP / Miss or Uncaught", Value = UncaughtReal),
    (print StatisticName = "Phish / Malware Efficacy", Value = Effectiveness)
| project StatisticName, Value
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/responding-to-a-compromised-email-account"} -->
## Microsoft 365で侵害されたメール アカウントに応答する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/responding-to-a-compromised-email-account
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Microsoft 365 で利用可能なツールを使用して、侵害された電子メール アカウントを認識して対処する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

ユーザー資格情報は、Microsoft Entra ID アカウントへのアクセスを制御します。これは、侵害調査の中心です。 攻撃者は、アカウントにアクセスすると、関連付けられている Microsoft 365 メールボックス、SharePoint フォルダー、またはユーザーの OneDrive 内のファイルにアクセスできます。 侵害されたユーザーの修復と調査では、影響を受けるアカウントとアカウントに関連付けられているサービスに焦点を当てます。

攻撃者は、侵害されたユーザーのメールボックスを使用して、organizationの内外の受信者に送信することがよくあります。 ビジネス Email侵害 (BEC) は、多くの種類の攻撃であり、この記事で説明します。

この記事では、アカウント侵害の症状 (具体的にはメールボックス) と、侵害されたアカウントの制御を回復する方法について説明します。

重要

次のボタンを使用すると、疑わしいアカウント アクティビティをテストして特定できます。 このテストをこの記事のガイダンスと共に使用して、侵害される可能性のあるアカウントに関する分析情報を取得し、必要な修復アクションを決定します。

### 侵害された Microsoft 365 メール アカウントの一般的な症状

次の 1 つ以上のアクティビティは、Microsoft 365 メールボックスに関連付けられているアカウントが侵害されていることを示している可能性があります。

- メールボックスは電子メールの送信をブロックされます。
- 疑わしいアクティビティ。 たとえば、メールが見つからない、削除された場合などです。
- 不審な [受信トレイ ルール](https://support.microsoft.com/office/c24f5dea-9465-4df4-ad17-a50704d66c59)。 例:
    - 不明なアドレスにメールを自動的に転送するルール。
    - **ノート**、**迷惑メール Email**、または **RSS サブスクリプション** フォルダーにメッセージを移動するルール。
- **[送信済みアイテム]** フォルダーまたは **[削除済みアイテム]** フォルダーには、疑わしいメッセージが含まれています。 たとえば、「ロンドンで足止めされている。お金を送って。」
- グローバル アドレス一覧 (GAL) のユーザーの連絡先に対する変更。 たとえば、名前、電話番号、郵便番号などです。
- パスワードの変更や原因不明のアカウントロックアウトが頻繁に発生します。
- 最近追加された [外部メール転送](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding)。
- 疑わしい電子メール メッセージの署名。 たとえば、偽の銀行署名や処方薬の署名などです。

メールボックスにこれらの症状のいずれかが見られる場合は、アカウントの制御を回復するために、侵害された Microsoft 365 のメールが有効なアカウントのメール機能を保護して復元するの手順を使用してください。

### 侵害された Microsoft 365 のメール有効化アカウントのメール機能を保護して復旧する

攻撃者がアカウントにアクセスした後、できるだけ早くアカウントへのアクセスをブロックする必要があります。

次の手順では、攻撃者が永続化を維持し、後でアカウントの制御を取り戻すことのできる既知の方法に対処します。 各手順に必ず対処してください。

#### 手順 1: 影響を受けるユーザー アカウントを無効にする

調査中に影響を受けるユーザー アカウントを無効にするには、次のガイダンスを使用します。

- 侵害されたアカウントを無効にすることをお勧めします。調査を完了するまでは、強くお勧めします。

    1. 必要に応じて、次のコマンドを実行して、PowerShell に Microsoft Graph PowerShell モジュールをインストールします。

        ```powershell
        Install-Module -Name Microsoft.Graph -Scope CurrentUser
        ```
    2. 次のコマンドを実行して、Microsoft Graph に接続します。

        ```powershell
        Connect-MgGraph -Scopes "User.ReadWrite.All"
        ```
    3. ユーザー アカウントの詳細を `$user` という名前の変数に格納するには、 &lt;UPN&gt; をユーザーのアカウント名 (ユーザー プリンシパル名または UPN) に置き換え、次のコマンドを実行します。

        ```powershell
        $user = Get-MgUser -Search UserPrincipalName:'<UPN>' -ConsistencyLevel Eventual
        ```

        例:

        ```powershell
        $user = Get-MgUser -Search UserPrincipalName:'jason@contoso.onmicrosoft.com' -ConsistencyLevel Eventual
        ```
    4. 次のコマンドを実行して、ユーザー アカウントを無効にします。

        ```powershell
        Update-MgUser -UserId $user.Id -AccountEnabled $false
        ```

    構文とパラメーターの詳細については、「[Update-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/update-mguser)」を参照してください。
- アカウントを無効にできない場合は、次にパスワードをリセットすることをお勧めします。 手順については、「 [ビジネス向け Microsoft 365 でパスワードをリセットする」を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/reset-passwords)参照してください。

    - 必ず、大文字と小文字、少なくとも 1 つの数字、少なくとも 1 つの特殊文字という強力なパスワードを使用してください。
    - **この時点で攻撃者がメールボックスにアクセスできる可能性があるため、新しいパスワードを電子メールでユーザーに送信しないでください**。
    - 攻撃者が推測できない一意のパスワードを使用します。 パスワード履歴の要件で許可されている場合でも、最後の 5 つのパスワードを再利用しないでください。
    - アカウントが Active Directory から同期されている場合は、Active Directory でパスワードをリセットし、2 回リセットして [、ハッシュパス](https://en.wikipedia.org/wiki/Pass_the_hash) 攻撃のリスクを軽減します。 手順については、「 [Set-ADAccountPassword](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adaccountpassword)」を参照してください。
    - ユーザーの ID が Microsoft 365 とフェデレーションされている場合は、オンプレミス環境でアカウント パスワードを変更し、管理者に侵害を通知する必要があります。
    - アプリのパスワードは必ず更新してください。 パスワードをリセットしても、アプリ パスワードは自動的に取り消されません。 ユーザーは既存のアプリ パスワードを削除し、新しいパスワードを作成する必要があります。 詳細については、「 [2 段階認証のためのアプリ パスワードの管理](https://support.microsoft.com/account-billing/d6dc8c6d-4bf7-4851-ad95-6d07799387e9)」を参照してください。
- アカウントの多要素認証 (MFA) を有効にして適用することを強くお勧めします。 MFA は、アカウントの侵害から効果的に保護し、管理者特権を持つアカウントに不可欠です。

    詳細については、次の記事を参照してください。

    - [多要素認証を設定する](https://learn.microsoft.com/ja-jp/microsoft-365/admin/security-and-compliance/set-up-multi-factor-authentication)
    - [管理者にフィッシング耐性 MFA を要求する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-admin-phish-resistant-mfa)

#### 手順 2: ユーザー アクセスを取り消す

アクティブなセッションを取り消すことは、盗まれた資格情報を使用してアクティブなアクセスを直ちに無効にし、攻撃者がより機密性の高いデータにアクセスしたり、侵害されたアカウントに対して未承認のアクションを実行したりするのを防ぎます。

1. 環境でローカル スクリプトの実行がブロックされている場合は、必要なMicrosoft Graph モジュールをインストールして実行できるように、PowerShell 実行ポリシーを`RemoteSigned`に設定します。 管理者特権の PowerShell ウィンドウ ([ **管理者として実行**] を選択して開く PowerShell ウィンドウ) で次のコマンドを実行します。

    ```powershell
    Set-ExecutionPolicy RemoteSigned
    ```
2. 必要に応じて、アクティブなユーザー セッションの認証と取り消しに必要な Microsoft Graph PowerShell モジュールをインストールします。

    ```powershell
    Install-Module Microsoft.Graph.Authentication
    
    Install-Module Microsoft.Graph.Users.Actions
    ```
3. ユーザーのアクティブなサインイン セッションを無効にできるように、`User.RevokeSessions.All`アクセス許可スコープを使用してMicrosoft Graphに接続します。

    ```powershell
    Connect-MgGraph -Scopes User.RevokeSessions.All
    ```
4. すべてのアクティブなサインイン セッションを取り消し、影響を受けるユーザーの既存の更新トークンを無効にするには、 &lt;UPN&gt; をユーザーのアカウント (ユーザー プリンシパル名または UPN) に置き換えてから、次のコマンドを実行します。

    ```powershell
    Revoke-MgUserSignInSession -UserId <UPN>
    ```

    たとえば、次のコマンドは、ユーザー `jason@contoso.onmicrosoft.com`のすべてのアクティブなセッションを取り消します。

    ```powershell
    Revoke-MgUserSignInSession -UserId jason@contoso.onmicrosoft.com
    ```

詳細については、「[Microsoft Entra IDの緊急時にユーザー アクセスを取り消す](https://learn.microsoft.com/ja-jp/entra/identity/users/users-revoke-access)」を参照してください。

#### 手順 3: 影響を受けるユーザーの MFA 登録済みデバイスを確認する

攻撃者が追加した疑わしいデバイスを特定して削除します。 また、認識されない MFA メソッドが削除されていることを確認して、ユーザーのアカウントをセキュリティで保護します。

手順については、「 [ユーザー認証オプションの管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userdevicesettings#manage-user-authentication-options)」を参照してください。

#### 手順 4: ユーザーの同意を得てアプリケーションの一覧を確認する

許可すべきではないアプリケーションを削除して取り消します。

手順については、「 [アプリケーションレビュー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-application-permissions?pivots=portal#review-and-revoke-permissions)」を参照してください。

#### 手順 5: ユーザーに割り当てられている管理ロールを確認する

許可すべきではないロールを削除します。

詳細については、次の記事を参照してください。

- [Azure portal を使用して Azure のロールの割り当てを一覧表示する](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-list-portal)
- [Microsoft Entra ロールの割り当てを一覧表示する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/view-assignments?tabs=admin-center#list-role-assignments-for-a-user)
- [Microsoft Purview ポータルのアクセス許可](https://learn.microsoft.com/ja-jp/purview/purview-compliance-portal-permissions)
- [Microsoft Defender ポータルでの Microsoft Defender for Office 365 のアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)

#### 手順 6: メール フォワーダーを確認する

攻撃者が追加した疑わしいメールボックス転送を削除します。

1. [Exchange Online PowerShell に接続します](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)。
2. メールボックスに別の受信者にメッセージをリダイレクトする転送設定 ( *SMTP 転送*とも呼ばれます) があるかどうかを確認するには、 &lt;Identity&gt; をメールボックスの名前、電子メール アドレス、またはアカウント名に置き換えてから、次のコマンドを実行します。

    ```powershell
    Get-Mailbox -Identity \<Identity\> | Format-List Forwarding*Address,DeliverTo*
    ```

    たとえば、次のコマンドは、Jason のメールボックスの転送設定を調べます。

    ```powershell
    Get-Mailbox -Identity jason@contoso.com | Format-List Forwarding*Address,DeliverTo*
    ```

    次のプロパティの値を確認します。

    - *ForwardingAddress*: 非空白値は、指定された内部受信者に電子メールが転送されていることを意味します。
    - *ForwardingSmtpAddress*: 非空白値は、指定された外部受信者に電子メールが転送されていることを意味します。 *ForwardingAddress* と *ForwardingSmtpAddress* の両方が構成されている場合、メールは *ForwardingAddress* 内部受信者にのみ転送されます。
    - *DeliverToMailboxAndForward*: *ForwardingAddress* または *ForwardingSmtpAddress*で指定された受信者にメッセージを配信および転送する方法を制御します。
        - True: メッセージはこのメールボックスに配信され、指定した受信者に転送されます。
        - False: メッセージは、指定した受信者に転送されます。 メッセージはこのメールボックスに配信されません。
3. ユーザーの知らない間にメッセージをリダイレクトまたは転送するルールのすべての受信トレイ ルール (非表示のルールを含む) を確認するには、 &lt;Identity&gt; をメールボックスの名前、メール アドレス、またはアカウント名に置き換えてから、次のコマンドを実行します。

    ```powershell
    Get-InboxRule -Mailbox <Identity> -IncludeHidden | Format-List Name,Enabled,RedirectTo,Forward*,Identity
    ```

    たとえば、次のコマンドは、Jason のメールボックスの受信トレイ ルールで疑わしい転送動作を検査します。

    ```powershell
    Get-InboxRule -Mailbox jason@contoso.com -IncludeHidden | Format-List Name,Enabled,RedirectTo,Forward*,Identity
    ```

    次のプロパティの値を確認します。

    - *有効*: ルールが有効 (True) か無効 (False) か。
    - *RedirectTo*: 非空白値は、電子メールが指定された受信者にリダイレクトされていることを意味します。 メッセージはこのメールボックスに配信されません。
    - *ForwardTo*: 非空白値は、指定した受信者に電子メールが転送されていることを意味します。
    - *ForwardAsAttachmentTo*: 非空白値は、電子メールが電子メールの添付ファイルとして指定された受信者に転送されていることを意味します。
    - *ID*: ルールのグローバルに一意の値。 ルールの詳細を表示するには、 &lt;Identity&gt; を Identity 値に置き換え、次のコマンドを実行します。

        ```powershell
        Get-InboxRule -Identity "<Identity>" -IncludeHidden | Format-List
        ```

        例:

        ```powershell
        Get-InboxRule -Identity "jason\10210541742734704641" -IncludeHidden | Format-List
        ```

詳細については、「 [外部メールの自動転送を制御する](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-external-email-forwarding)」を参照してください。

### 侵害されたアカウントを調査する

ユーザーが異常な症状を報告する場合は、徹底的な調査を行う必要があります。 Microsoft Entra 管理センターとMicrosoft Defender ポータルには、ユーザー アカウントの疑わしいアクティビティを調べるのに役立ついくつかのツールが用意されています。 修復手順を完了するまで、疑わしいアクティビティの開始から監査ログを確認してください。

- **Microsoft Entra 管理センター内の Microsoft Entra サインイン ログとその他のリスク レポート**: これらの列の値を確認します。

    - IP アドレス
    - サインインの場所
    - サインイン時間
    - サインインの成功または失敗

    詳細については、次の記事を参照してください。

    - [Microsoft Entra監査ログとは](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)
    - [Microsoft Entra のサインイン ログとは何ですか?](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)
- **監査ログのAzure**: 詳細については、「[セキュリティ ログと監査のAzure](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/log-audit)」を参照してください。
- **Defender ポータルの監査ログ**: 疑わしいアクティビティが発生する直前に開始される日付範囲を使用して、アクティビティのログをフィルター処理します。 最初の検索中に特定のアクティビティをフィルター処理しないでください。

    詳細については、「[監査ログの検索](https://learn.microsoft.com/ja-jp/defender-office-365/audit-log-search-defender-portal)」を参照してください。

提供されたログを分析することで、さらに注意が必要な特定の時間枠を特定できます。 特定されたら、この期間中にユーザーによって送信されたメッセージを確認して、より多くの洞察を得ることができます。

- **Defender ポータルのメッセージ トレース**: Outlook または Outlook on the web のアカウントの **[送信済みアイテム**] フォルダーの内容を確認します。

    詳細については、「[Microsoft Defender ポータルのメッセージ トレース](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)」を参照してください。

### 調査が完了した後

調査が完了したら、次のタスクを完了します。

1. 調査中にアカウントを無効にした場合は、「 手順 1: 影響を受けるユーザー アカウントを無効にする」の説明に従って、パスワードをリセットしてからアカウントを有効にします。
2. アカウントがスパムまたは大量のメールの送信に使用された場合、メールボックスがメールの送信をブロックされている可能性があります。 「制限付きエンティティ ページからブロックされたユーザーを削除する」の説明に従って、 [制限付きエンティティ ページからユーザーを削除します](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-attachments-about"} -->
## 安全な添付ファイル - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about
- Service: defender-office-365
- Article date: 2026-07-17
- Summary: 管理者は、Office 365のMicrosoft Defenderの安全な添付ファイル機能について学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)の安全な添付ファイルは、[マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)によって既にスキャンされている電子メールの添付ファイルに対する保護の追加レイヤーを提供します。 具体的には、Safe Attachments は、メール メッセージ内の添付ファイルが受信者に配信される前に、仮想環境を使用してそれらに有害な添付ファイル (たとえば、マルウェア、ランサムウェア、フィッシング) が含まれていないかを確認します (このプロセスは *デトネーション* と呼ばれます)。

ヒント

通常、メール添付ファイルのスキャンは 15 分以内に完了します。 場合によっては、再試行の遅延と、仮想環境内のファイルの分析に時間がかかる場合があります。

メール メッセージの安全な添付ファイル保護は、安全な添付ファイル ポリシーで制御されます。 既定の安全な添付ファイル ポリシーはありませんが、**組み込みの保護**プリセット セキュリティ ポリシーは、すべての受信者 (Standardまたは厳密な事前設定されたセキュリティ ポリシーまたはカスタムの安全な添付ファイル ポリシーで定義されていないユーザー) に安全な添付ファイル保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。 また、特定のユーザー、グループ、またはドメインに適用される安全な添付ファイル ポリシーを作成することもできます。 手順については、「[Office 365のMicrosoft Defenderで安全な添付ファイル ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure)」を参照してください。

次の表では、Microsoft Defender for Office 365 を含む Microsoft 365 および Office 365 組織における Safe Attachments のシナリオについて説明します（つまり、どの例でもライセンス不足は問題になりません）。

| シナリオ | 結果 |
| --- | --- |
| Pat の Microsoft 365 E5 組織には、安全な添付ファイル ポリシーが構成されていません。 | Pat は、Safe Attachments ポリシーで別途定義されていないすべての受信者に適用される **組み込みの保護** プリセット セキュリティ ポリシーが適用されるため、Safe Attachments によって保護されます。 |
| Lee の組織には、財務部門の従業員のみに適用される安全な添付ファイル ポリシーがあります。 Lee は、営業部門のメンバーです。 | Lee と営業部門の他のメンバーは、Safe Attachments ポリシーで別途定義されていないすべての受信者に適用される **組み込みの保護** プリセット セキュリティ ポリシーにより、Safe Attachments で保護されています。 |
| 昨日、Jean の組織の管理者が、すべての従業員に適用される安全な添付ファイル ポリシーを作成しました。 本日早く、Jean は添付ファイルが含まれている電子メール メッセージを受信しました。 | そのカスタムの安全な添付ファイル ポリシーにより、Jean は安全な添付ファイルで保護されています。  通常、新しいポリシーが有効になるまで約 30 分かかります。 |
| Chris の組織には、以前から、組織内の全員を対象とした安全な添付ファイル ポリシーがあります。 Chris は、添付ファイルが含まれたメールを受け取り、その後そのメッセージを組織外の受信者に転送しました。 | Chris は安全な添付ファイルによって保護されています。  その外部受信者が Microsoft 365 組織に所属している場合、転送されたメッセージも安全な添付ファイルによって保護されます。 |

Safe Attachments のスキャンは、お客様の Microsoft 365 データが保存されているのと同じリージョンで実行されます。 データセンターの地域の詳細については、「[データの場所](https://products.office.com/where-is-your-data-located?geo=All)」を参照してください。

注:

次の機能は、Microsoft Defender ポータルの安全な添付ファイル ポリシーのグローバル設定にあります。 ただし、これらの設定はグローバルに有効または無効になっており、安全な添付ファイル ポリシーは必要ありません。

- [SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)。
- [Microsoft 365 E5 の安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)

ヒント

この記事のコンパニオンとして、[Office 365セットアップ ガイドのMicrosoft Defender](https://setup.cloud.microsoft/defender/office-365-setup-guide)を参照して、ベスト プラクティスを確認し、電子メール、リンク、コラボレーションの脅威から保護します。 機能には、安全なリンク、安全な添付ファイルなどがあります。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、[Microsoft 365 管理センターの自動セットアップ ガイドOffice 365](https://admin.microsoft.com/Adminportal/Home?Q=ADG#/modernonboarding/office365advancedthreatprotectionadvisor) Microsoft Defenderにアクセスできます。

### 安全な添付ファイル ポリシー設定

このセクションでは、安全な添付ファイル ポリシーの設定について説明します。

- **受信者フィルター**: ポリシーが適用される内部受信者を識別するための条件と例外。 少なくとも 1 つの条件が必要です。 条件と例外には、次の受信者フィルターを使用できます:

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

        そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。
- **安全な添付ファイルの不明なマルウェアの応答**: この設定は、電子メール メッセージでの安全な添付ファイルの脅威スキャンのアクションを制御します。 使用可能なオプションについては、次の表を参照してください。

    | オプション | 効果 | 次の場合に使用します。 |
    | --- | --- | --- |
    | **オフ** | 添付ファイルは、安全な添付ファイル (マルウェア、ランサムウェア、フィッシングなど) によって脅威をスキャンしません。 メッセージはマルウェア [対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)によってスキャンされます。 | 選択した受信者のスキャンをオフにします。  内部メールのルーティングで不要な遅延を防ぎます。 **このオプションは、ほとんどのユーザーには推奨されません。 このオプションは、信頼できる送信者からのメッセージのみを受信する受信者の安全な添付ファイル スキャンをオフにする場合にのみ使用してください。 安全な添付ファイルがオフになっていて、脅威シグナルが受信されない場合、ZAP はメッセージを検疫しません。 詳細については、「[ゼロ時間自動消去](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)」を参照してください。** |
    | **モニター** | 添付ファイルを含むメッセージを配信し、検出された脅威で何が起こるかを追跡します。  安全な添付ファイルのスキャンにより、安全なメッセージの配信が遅れる可能性があります。 | 検出されたメッセージがorganization内のどこに表示されるのかを確認します。 |
    | **ブロック** | 検出された添付ファイルを含むメッセージが配信されないようにします。  メッセージは検疫されます。 既定では、メッセージを確認、解放、または削除できるのは管理者 (ユーザーではない) だけです。¹  メッセージと添付ファイルの今後のインスタンスを自動的にブロックします。  安全な添付ファイルのスキャンにより、安全なメッセージの配信が遅れる可能性があります。 | 同一の添付ファイルを使った繰り返される攻撃から組織を保護します。  この値は既定値であり、Standardおよび厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)で推奨される値です。 |
    | **動的配信** | メッセージはすぐに配信されますが、安全な添付ファイルのスキャンが完了するまで、添付ファイルはプレースホルダーに置き換えられます。  悪意のある添付ファイルを含むメッセージは検疫されます。 既定では、メッセージを確認、解放、または削除できるのは管理者 (ユーザーではない) だけです。¹  詳細については、この記事 の後半の「安全な添付ファイルポリシーでの動的配信 」セクションを参照してください。 | これにより、メッセージの遅延を回避すると同時に、悪意のあるファイルから受信者を保護できるようになります。 |

    ¹ 検疫ポリシーは、ユーザーが検疫されたメッセージに対して実行できる操作と、ユーザーが検疫通知を受信するかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。 検疫ポリシーの構成方法に関係なく、安全な添付ファイルによってマルウェアまたはフィッシングとして検疫された独自のメッセージをユーザーが解放することはできません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。
- **検出された添付ファイルを含むメッセージのリダイレクト**: **リダイレクトを有効に** し、 **監視対象の添付ファイルを含むメッセージを指定したメール アドレスに**送信します。 **[監視** ] アクションの場合のみ、検出された添付ファイルを含むメッセージを、分析と調査のために指定された内部または外部の電子メール アドレスに送信します。

    標準と厳密なポリシー設定の推奨事項は、リダイレクトを有効にすることです。 詳細については、[安全な添付ファイルの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-attachments-settings) を参照してください。
- **スキャンできない暗号化された添付ファイルを含むメッセージをブロックする**:**安全な添付**ファイル不明のマルウェア応答として**「ブロック**」を選択すると、この設定をオンにして暗号化(パスワード保護)の添付ファイルを含むメッセージを隔離できます。 この設定は、例えばパスワードが利用できない場合など、Safe Attachmentsが添付ファイルをスキャンしたり爆発させたりできない場合に適用されます。 影響を受けたメッセージは管理者や受信者が配信するまで、隔離されずに保管されます。 詳細については、この記事後半の 「安全な添付ファイルポリシー」セクションの暗号化(パスワード保護付き)添付ファイル をご覧ください。
- **優先度**: 複数のポリシーを作成する場合は、適用する順序を指定できます。 同じ優先度を持つポリシーは 2 つなく、最初のポリシーが適用された後にポリシー処理が停止します (その受信者の優先度が最も高いポリシー)。

    優先順位と複数のポリシーを評価し適用する方法の詳細については、「[メール保護の優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

#### 安全な添付ファイル ポリシーでの動的な配信

注:

動的配信は、Exchange Onlineメールボックスに対してのみ機能します。

安全な添付ファイルポリシーの動的配信アクションは、安全な添付ファイルのスキャンによって引き起こされる可能性のある電子メール配信の遅延を排除することを目的とします。 電子メール メッセージの本文は、各添付ファイルのプレースホルダーを含む受信者に配信されます。 プレースホルダーは、添付ファイルが安全であることが判明するまで残り、添付ファイルを開いたりダウンロードしたりできるようになります。

悪意のある添付ファイルが見つかった場合、メッセージは検疫されます。

ほとんどの PDF と Officeドキュメントは、安全な添付ファイルのスキャンが進行中の間、セーフ モードでプレビューできます。 添付ファイルが動的配信プレビューアーと互換性がない場合、安全な添付ファイルのスキャンが完了するまで、受信者には添付ファイルのプレースホルダーが表示されます。

モバイル デバイスを使用していて、PDF がモバイル デバイスの動的配信プレビューアーでレンダリングされていない場合は、モバイル ブラウザーを使用して Outlook on the web (旧称 Outlook Web App) でメッセージを開いてみます。

動的配信と転送されたメッセージに関する考慮事項を次に示します。

- 転送された受信者が動的配信オプションを使用する安全な添付ファイル ポリシーによって保護されている場合、受信者にはプレースホルダーが表示され、互換性のあるファイルをプレビューできます。
- 転送された受信者が安全な添付ファイル ポリシーによって保護されていない場合、メッセージと添付ファイルは、安全な添付ファイルのスキャンや添付ファイルのプレースホルダーなしで配信されます。

メッセージ内の添付ファイルを動的配信で置き換えられないシナリオがあります。 これらのシナリオには、次のものがあります。

- パブリック フォルダー内のメッセージ。
- カスタム ルールを使用してユーザーのメールボックスからルーティングされた後、ユーザーのメールボックスに戻されるメッセージ。
- クラウド メールボックスからアーカイブ フォルダーなど、他の場所に移動された (自動的または手動で) メッセージ。
- 受信トレイ ルールは、メッセージを受信トレイから別のフォルダーに移動します。
- 削除されたメッセージ。
- ユーザーのメールボックス検索フォルダーがエラー状態です。
- Exclaimer が有効になっている組織Exchange Online。 この問題を解決するには、「 [KB4014438](https://support.microsoft.com/help/4014438)」を参照してください。
- [S/MIME)](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/smime-exo/smime-exo) 暗号化されたメッセージ。
- 安全な添付ファイル ポリシーで動的配信アクションを構成しましたが、受信者は動的配信をサポートしていません (たとえば、受信者はオンプレミスの Exchange organization内のメールボックスです)。 ただし、[Office 365のMicrosoft Defenderの安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)は、URL を含む Office ファイルの添付ファイルをスキャンできます (該当する安全なリンク ポリシーでサポート Office アプリの安全なリンクスキャンが有効になっている場合)。

### 安全な添付ポリシーにおける暗号化(パスワード保護済み)添付ファイル

注:

ここで *暗号化されている* とは、添付ファイルがパスワードで保護されていることを意味します。 これは、Microsoft Purview Message Encryption(S/MIME)、または権利管理によって保護されているメッセージやファイルを指すものではありません。

暗号化された(パスワード保護済みの)添付ファイルはビジネスのワークフローでは一般的ですが、検査面での課題を引き起こします。 セーフアタッチメントは、メール添付ファイルを仮想環境で開いて悪意のあるコンテンツがないかチェックする( *これをデトネーション*と呼ばれるプロセス)行う。 セーフアタッチメントは、パスワードが入手可能でない限り(例えばスキャン中にメール本文から抽出されたもの)パスワード保護された添付ファイルを完全にスキャンまたは爆発させることはできません。

スキャンや爆発が完了できない場合、パスワード保護された添付ファイルを含むメッセージを隔離するために、安全な添付ファイルポリシーを設定します。 影響を受けたメッセージは配信されるのではなく隔離されます。 彼らは釈放されるまで隔離されます:

- **管理者は** パスワードなしでいつでも完全な権限を持ってメッセージを公開できます。 手順については、[Microsoft Defender for Office 365の管理者として「隔離されたメッセージとファイルを管理者として管理](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)する」をご覧ください。
- 割り当てられた隔離ポリシーで自分のメッセージを公開できる場合、**添**付ファイルのパスワードを入力することで、自分の隔離メッセージを自己で公開できます。 ユーザーはこれらのメッセージを隔離通知メールから直接公開することはできません。 代わりに、通知の「**Review message**」を選択してMicrosoft Defenderポータルでメッセージを開き、「**Release email**」を選択し、添付パスワードを入力します。 手順については、[Microsoft Defender for Office 365で「ユーザーとして隔離されたメッセージを見つけてリリース](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)する」をご覧ください。

Defenderポータルの**隔離**ページでは、これらのメッセージには**パスワード保護されたアイテム**隔離理由値が記載されています。

ユーザーがパスワードを提供すると、Safe Attachmentsはリリース前に添付ファイルのジャストインタイム爆破(新たなスキャン)を実行します。 パスワードは添付ファイルの開封と再スキャンにのみ使われます。 保存されていません。

- 添付ファイルが安全だと判明すれば、メッセージは郵便受けに送信されます。
- 添付ファイルが悪意あるものと判明した場合、またはスキャンできない場合は、管理者が確認するためにメッセージは隔離されます。

現在、隔離されたメッセージごとにパスワードは1回のみ送信可能です。 別のパスワードで再試行はサポートされていません。

デフォルトでは、この設定はすべてのファイルタイプのパスワード保護付き添付ファイルを評価します。 「 **これらの愛着タイプを除外** する」セクションでは、特定の愛着タイプを設定から除外することができます:

- **アクロバット(pdf)**
- **アーカイブ(zip、gzip、7z、rar、tarのみ)**
- **Office(doc、docx、xls、xlsx、ppt、pptxのみ)**
- **その他のファイル形式**

添付ファイルは、ファイル拡張子だけでなく、実際のファイル形式で識別されます。

**隔離ポリシー**の値は、受信者がこれらの隔離されたメッセージに対して何ができるか、また隔離通知を受け取るかどうかを決定します。 デフォルトでは、DefaultFullAccessWithNotificationPolicyという隔離ポリシーが使用されます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

この設定は、1つのパスワードで添付ファイルを解除できるメッセージをサポートしています:

- パスワードで保護された添付ファイルが一つだけあるメッセージ。
- 複数のパスワード保護された添付ファイルがすべて同じパスワードを使っているメッセージです。 ユーザーは一度パスワードを入力し、メッセージを評価し、場合によってはリリースします。

異なるパスワードで保護された複数の添付ファイルを含むメッセージは、この設定では処理されません。 同じ制限は、複数のアイテムが異なるパスワードで保護されている単一のアーカイブ(例えばZIPファイル)にも適用されます。 これらのメッセージは、隔離や自己釈放の経験なしに、現在もそのまま処理され続けています。

Important

ユーザーはリリースビューで添付ファイルのパスワードのみを入力してください。 口座のパスワード、銀行のパスワード、その他無関係な認証情報を入力してはいけません。 ユーザーはメッセージを予想した場合にのみ添付パスワードを提供し、送信者とビジネスの状況を検証できるべきです。 予期しない保護メッセージはセキュリティオペレーション(SecOps)チームに報告してください。

Defender for Office 365 Plan 2では、セキュリティ運用チームは[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を用いてパスワード保護された添付ファイルを持つメッセージを特定できます。

```kusto
EmailAttachmentInfo
| where AdditionalFields contains "IsPasswordProtectedItem"
```

### 分析のためにファイルを送信する

- 分析のために Microsoft に送信するファイルを受け取った場合は、「分析のために [マルウェアとマルウェア以外のファイルを Microsoft に送信する」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-submit-files-to-microsoft)参照してください。
- 分析のために Microsoft に送信する電子メール メッセージ (添付ファイルの有無にかかわらず) を受信する場合は、「メッセージ [とファイルを Microsoft に報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-attachments-for-spo-odfb-teams-about"} -->
## SharePoint、OneDrive、Microsoft Teams 向けの Safe Attachments - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about
- Service: defender-office-365
- Article date: 2026-04-09
- Summary: SharePoint、OneDrive、Microsoft Teams内のファイルのOffice 365のMicrosoft Defenderについて説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365用のMicrosoft Defenderを持つ組織では、SharePoint、OneDrive、Microsoft Teams用の安全な添付ファイルにより、有害なファイルに対する保護の追加レイヤーが提供されます。 [Microsoft 365 の一般的なウイルス検出エンジン](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about)がファイルをスキャンした後、安全な添付ファイルは仮想環境でファイルを開き、何が起こるかを確認します (*爆発*と呼ばれるプロセス)。 爆発の一環として、パスワードで保護されたファイルは、悪意のあるアクターによって通常使用される既知のパスワードまたはパターンの一覧と照合されます。 SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルは、チーム サイトやドキュメント ライブラリで悪意があると識別される既存のファイルを検出してブロックするのにも役立ちます。

SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルは、既定で有効になっています。 有効または無効にするには、「 [SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルを有効にする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)」を参照してください。

### SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルのしくみ

SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルが有効になっていて、悪意のあるファイルとして識別されると、ファイル ストアとの直接統合を使用してファイルがロックされます。 次の画像は、ライブラリで検出された悪意のあるファイルの例を示しています。

[Image: 1 つのファイルが悪意のあるファイルとして検出された OneDrive 内のファイルのスクリーンショット。]

注:

ビジュアル インジケーターは、ファイルが格納されている場所に表示されます。 たとえば、ファイルがMicrosoft Teamsで共有されている場合、ブロックされたファイル インジケーターは、対応する SharePoint ドキュメント ライブラリまたは OneDrive の場所に表示されます。

ブロックされたファイルは、ドキュメント ライブラリおよび Web、モバイル、もしくはデスクトップ アプリケーションにまだ表示されていますが、ファイルを開く、コピー、移動、または共有することはできません。 ただし、ブロックされたファイルは削除できます。

次に、モバイル デバイスでブロックされたファイルがどのように表示されるかという例を示します。

[Image: OneDrive モバイル アプリの OneDrive からブロックされたファイルを削除するオプションのスクリーンショット。]

規定では、ユーザーはブロックされたファイルをダウンロードすることが可能です。 モバイル デバイスでブロックされたファイルをダウンロードする方法を次に示します。

[Image: OneDrive でブロックされたファイルをダウンロードするオプションのスクリーンショット。]

SharePoint 管理者は、悪意のあるファイルをダウンロードできないようにすることができます。 手順については、「 [SharePoint Online PowerShell を使用してユーザーが悪意のあるファイルをダウンロードできないようにする」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure#step-2-recommended-use-sharepoint-online-powershell-to-prevent-users-from-downloading-malicious-files)参照してください。

ファイルが悪意のあるファイルとして識別された場合のユーザー エクスペリエンスの詳細については、「 [SharePoint、OneDrive、またはMicrosoft Teamsで悪意のあるファイルが見つかった場合の操作](https://support.microsoft.com/office/01e902ad-a903-4e0f-b093-1e1ac0c37ad2)」を参照してください。

### SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルによって検出された悪意のあるファイルに関する情報を表示する

SharePoint、OneDrive、Microsoft Teams 向け Safe Attachments によって悪意のあるものとして検出されたファイルは、[Microsoft Defender for Office 365 のレポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)と[Explorer (およびリアルタイム検出)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)に表示されます。

ファイルが SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルによって悪意があると識別された場合、ファイルは検疫でも使用できますが、管理者のみが使用できます。 詳細については、「[Defender for Office 365で検疫されたファイルを管理する」を](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#use-the-microsoft-defender-portal-to-manage-quarantined-files-in-defender-for-office-365)参照してください。

### これらの点に留意してください

- Defender for Office 365では、SharePoint、OneDrive、またはMicrosoft Teams内のすべてのファイルがスキャンされるわけではありません。 この動作は仕様です。 Filesは非同期的にスキャンされます。 このプロセスでは、共有イベントとゲスト アクティビティ イベントと、スマート ヒューリスティックと脅威シグナルを使用して、悪意のあるファイルを識別します。
- [モダン エクスペリエンス](https://learn.microsoft.com/ja-jp/sharepoint/guide-to-sharepoint-modern-experience)を使用するように SharePoint サイトが構成されていることを確認します。 ファイルがブロックされている視覚的なインジケーターは、モダン エクスペリエンスでのみ使用できます。
- SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルは、organizationの全体的な脅威保護戦略の一部です。 その他の機能には、クラウド メールボックスを持つすべての組織の既定のスパム対策とマルウェア対策の保護、Office 365のMicrosoft Defenderの安全なリンクと安全な添付ファイルの保護などがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-attachments-for-spo-odfb-teams-configure"} -->
## SharePoint、OneDrive、Microsoft Teams 用の Safe Attachments を有効にする - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、検出されたファイルのアラートを設定する方法など、SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルを有効にする方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365用のMicrosoft Defenderを持つ組織では、SharePoint、OneDrive、Microsoft TeamsのOffice 365の安全な添付ファイルによって、悪意のあるファイルが誤って共有されないようにorganizationを保護します。 詳細については、「[SharePoint、OneDrive、Microsoft Teams の安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)」を参照してください。

SharePoint、OneDrive、Microsoft Teams 向けの Office 365 の Safe Attachments は、Microsoft Defender ポータルまたは Exchange Online PowerShell で有効または無効にできます。

### はじめに把握しておくべき情報

開始する前に、以下のアクセス権、権限、およびセットアップが完了していることを確認してください。

- Microsoft Defender ポータルでMicrosoft Defender [ポータルを開きます](https://security.microsoft.com)。 **[安全な添付ファイル]** ページに直接移動するには、[[安全な添付ファイル\]](https://security.microsoft.com/safeattachmentv2) を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR 統一ロール ベースのアクセス制御 (RBAC) (Email & collaboration の Defender for Office 365 と Exchange Online permissions の両方のトグルが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外の他のエクスペリエンスには適用されません):

        - *SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイル*: **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)**を有効にします。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):

        - *SharePoint、OneDrive、Microsoft Teams の Safe Attachments を有効にする*: **組織の管理** または **セキュリティ管理者** ロール グループのメンバーであること。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/about-admin-roles): 次のロールのメンバーであることにより、ユーザーには必要なアクセス許可*と*Microsoft 365 の他の機能に対するアクセス許可が付与されます。

        - *SharePoint、OneDrive、Microsoft Teams*: **グローバル管理者**^\*^ 、または **セキュリティ管理者**の安全な添付ファイルを有効にします。
        - *SharePoint Online PowerShell を使用して、ユーザーが悪意のあるファイル (***グローバル管理者**^\*^**SharePoint 管理者**) をダウンロードできないようにします。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- organizationに対して監査ログが有効になっていることを確認します (既定ではオンになっています)。 手順については、「 [監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。
- 設定を有効にするには、最大 30 分かかります。

### 手順 1: Microsoft Defender ポータルを使用して、SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを有効にする

Microsoft Defender ポータルで、SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルを有効にするには、次の手順を実行します。

1. https://security.microsoft.com にある Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**Safe Attachments** に移動します。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
2. [ **安全な添付ファイル]** ページで、[ **グローバル設定**] を選択します。
3. 開いた **[グローバル設定** ] ポップアップ **で、[SharePoint、OneDrive、Microsoft Teams でファイルを保護** する] セクションに移動します。

    **SharePoint、OneDrive、Microsoft Teams 向け Defender for Office 365 を有効にする** トグルを右側に移動して、SharePoint、OneDrive、Microsoft Teams の Safe Attachments を有効にします。

    **[グローバル設定**] ポップアップが完了したら、[保存] を選択**します**。

#### PowerShell Exchange Online使用して、SharePoint、OneDrive、およびMicrosoft Teamsの安全な添付ファイルを有効にする

PowerShell を使用して、SharePoint、OneDrive、およびMicrosoft TeamsのDefender for Office 365保護を有効にして、それらのサービス内の悪意のあるファイルを検出して対処できるようにする場合は、[Exchange Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)します次のコマンドを実行します。

```powershell
Set-AtpPolicyForO365 -EnableATPForSPOTeamsODB $true
```

構文とパラメーターの詳細については、「 [Set-AtpPolicyForO365](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atppolicyforo365)」を参照してください。

### 手順 2: (推奨) SharePoint Online PowerShell を使用して、ユーザーが悪意のあるファイルをダウンロードできないようにする

既定では、ユーザーは SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルによって検出された悪意のあるファイル^\*^ 開いたり、移動したり、コピーしたり、共有したりすることはできません。 ただし、悪意のあるファイルを削除してダウンロードすることはできます。

^\*^ ユーザーが **[アクセスの管理]** に移動した場合、[ **共有** ] オプションは引き続き使用できます。

悪意があると識別されたファイルをユーザーがダウンロードできないようにSharePoint テナントを構成するには、[SharePoint Online PowerShell に接続](https://learn.microsoft.com/ja-jp/powershell/sharepoint/sharepoint-online/connect-sharepoint-online)し、次のコマンドを実行します。

```powershell
Set-SPOTenant -DisallowInfectedFileDownload $true
```

**注**:

- この設定は、ユーザーと管理者の両方に影響します。
- ユーザーは依然として悪意のあるファイルを削除できます。

構文とパラメーターの詳細については、「 [Set-SPOTenant](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.online.sharepoint.powershell/set-spotenant)」を参照してください。

### 手順 3 (推奨) Microsoft Defender ポータルを使用して、検出されたファイルのアラート ポリシーを作成する

SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルが悪意のあるファイルを検出したときに管理者に通知するアラート ポリシーを作成できます。 アラート ポリシーの詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)参照してください。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、**Email &コラボレーション**&gt;**ポリシー & ルール**&gt;**Alert ポリシー**に移動します。 **[通知ポリシー]** ページに直接移動するには、https://security.microsoft.com/alertpolicies を使用します。
2. [ **アラート ポリシー** ] ページで、[ **新しいアラート ポリシー** ] を選択して、新しいアラート ポリシー ウィザードを開始します。
3. **アラートに名前を付け、分類し、重大度を選択する** ページで、次の設定を行います。

    - **[名前**]: 一意でわかりやすい名前を入力します。 たとえば、**ライブラリ内の悪意のあるファイル**。
    - **説明**: 省略可能な説明を入力します。 たとえば、 **SharePoint、OneDrive、またはMicrosoft Teamsで悪意のあるファイルが検出されたときに管理者に通知**します。
    - **重大度**: ドロップダウン リストから [ **低**]、[ **中**]、または **[高** ] を選択します。
    - **カテゴリ**: ドロップダウン リストから [ **脅威の管理** ] を選択します。

    [ **アラートに名前を付け、分類し、重大度] ページを選択** したら、[ **次へ**] を選択します。
4. [ **アクティビティ、条件、およびアラートをトリガーするタイミングの選択]** ページで、次の設定を構成します。

    - **[アラートの対象]** セクション &gt;**アクティビティ **&gt;**[一般的なユーザー アクティビティ]** セクション&gt; ドロップダウン リストから **[ファイルでマルウェアが検出された]** を選択します。
    - **アラートをトリガーする方法** セクション: **アクティビティがルールに一致するたびにを選択します**。

    [ **アクティビティ、条件の選択]、[アラートをトリガーするタイミング** ] ページが完了したら、[ **次へ**] を選択します。
5. [ **このアラートがトリガーされたときにユーザーに通知するかどうかを決定する** ] ページで、次の設定を構成します。

    - **[電子メール通知のオプトイン]** が選択されていることを確認します。 [**Email受信者**] ボックスで、悪意のあるファイルが検出されたときに通知を受け取る 1 人以上の管理者を選択します。
    - **毎日の通知の制限**: 既定値は **[制限なし** ] を選択したままにします。

    [ **このアラートがトリガーされたときにユーザーに通知するかどうかを決定する** ] ページが完了したら、[ **次へ**] を選択します。
6. [設定の確認] ページ **で、設定** を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    [ **ポリシーをすぐに有効にしますか?** ] セクションで、[ **はい、すぐに有効にする**] を選択します。

    [ **設定の確認** ] ページが完了したら、[送信] を選択 **します**。
7. 確認ページでは、読み取り専用モードでアラート ポリシーを確認できます。

    完了したら、[完了] を選択 **します**。

    **[アラート ポリシー**] ページに戻ると、新しいポリシーが一覧表示されます。

#### セキュリティ & コンプライアンス PowerShell を使用して、検出されたファイルのアラート ポリシーを作成する

PowerShell を使用して、SharePoint、OneDrive、またはMicrosoft Teamsライブラリでマルウェアが検出されるたびに管理者に通知するアラート ポリシーを作成する場合は、Security &PowerShell に準拠し、次のコマンドを実行します。

```powershell
New-ProtectionAlert -Name "Malicious Files in Libraries" -Description "Notifies admins when malicious files are detected in SharePoint, OneDrive, or Microsoft Teams" -AggregationType None -Category ThreatManagement -ThreatType Activity -Operation FileMalwareDetected -NotifyUser "admin1@contoso.com","admin2@contoso.com"
```

既定の *[重大度]* の値は [低] です。 [中] または [高] を指定するには、コマンドに *Severity* パラメーターと値を含めます。

構文とパラメーターの詳細については、「 [New-ProtectionAlert](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-protectionalert)」を参照してください。

#### これらの手順が正常に機能したことをどうやって確認できますか？

各手順が正常に完了したことを確認するには、次のメソッドを使用します。

- SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルが正常にオンになっていることを確認するには、次のいずれかの手順を使用します。

    - Microsoft Defender ポータルで、**ポリシー & ルール**&gt;**脅威ポリシー**&gt;**ポリシー** セクションの &gt;**安全な添付ファイル** に移動し、**グローバル設定** を選択して、**SharePoint、OneDrive、Microsoft Teams に対して Microsoft Defender for Office 365 を有効にする** 設定の値を確認します。
    - PowerShell Exchange Onlineで、次のコマンドを実行してプロパティ設定を確認します。

        ```powershell
        Get-AtpPolicyForO365 | Format-List EnableATPForSPOTeamsODB
        ```

        構文とパラメーターの詳細については、「 [Get-AtpPolicyForO365](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-atppolicyforo365)」を参照してください。
- 悪意のあるファイルのダウンロードが正常にブロックされたことを確認するには、Online PowerShell SharePoint開き、次のコマンドを実行して、感染したファイルのダウンロードがブロックされているかどうかを確認します。

    ```powershell
    Get-SPOTenant | Format-List DisallowInfectedFileDownload
    ```

    構文とパラメーターの詳細については、「 [Get-SPOTenant](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.online.sharepoint.powershell/get-spotenant)」を参照してください。
- 検出されたファイルのアラート ポリシーが正常に構成されたことを確認するには、次のいずれかの方法を使用します。

    - https://security.microsoft.com/alertpoliciesのMicrosoft Defender ポータルで、アラート ポリシーを選択し、設定を確認します。
    - セキュリティ & コンプライアンス PowerShell で、 &lt;AlertPolicyName&gt; をアラート ポリシーの名前に置き換え、次のコマンドを実行し、プロパティ値を確認します。

        ```powershell
        Get-ProtectionAlert -Identity "<AlertPolicyName>"
        ```

        構文とパラメーターの詳細については、「 [Get-ProtectionAlert](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-protectionalert)」を参照してください。
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)を使用して、SharePoint、OneDrive、およびMicrosoft Teamsで検出されたファイルに関する情報を表示します。 具体的には、**データの表示方法: コンテンツ &gt; マルウェア** ビューを使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-attachments-policies-configure"} -->
## Office 365のMicrosoft Defenderで安全な添付ファイル ポリシーを設定する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-policies-configure
- Service: defender-office-365
- Article date: 2026-07-17
- Summary: 電子メールの悪意のあるファイルからorganizationを保護するために安全な添付ファイル ポリシーを定義する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

重要

この記事は、[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new) をご利用の法人のお客様を対象としています。 Outlook で添付ファイルのスキャンに関する情報を探しているホーム ユーザーの場合は、「 [高度な Outlook.com セキュリティ](https://support.microsoft.com/office/882d2243-eab9-4545-a58a-b36fee4a46e2)」を参照してください。

Office 365のMicrosoft Defenderを持つ組織では、安全な添付ファイルは、電子メール メッセージ (マルウェア、ランサムウェア、フィッシングなど) 内の有害なファイルに対する保護の追加レイヤーです。 [マルウェア対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)によってメッセージの添付ファイルがスキャンされた後、安全な添付ファイルは仮想環境でファイルを開き、メッセージが受信者に配信される前に添付ファイルが開かれた場合 (*爆発*と呼ばれるプロセス) がどうなるかを確認します。 詳細については、「Office 365の[Microsoft Defenderの安全な添付ファイル」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)参照してください。

既定の安全な添付ファイル ポリシーはありませんが、 **組み込みの保護** プリセット セキュリティ ポリシーでは、既定ですべての受信者に安全な添付ファイル保護が提供されます。 Standardまたは厳密な事前設定されたセキュリティ ポリシーまたはカスタムの安全な添付ファイル ポリシーで指定された受信者は影響を受けません。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

細分性を高めるために、この記事の手順を使用して、特定のユーザー、グループ、またはドメインに適用される安全な添付ファイル ポリシーを作成することもできます。

ヒント

カスタムの安全な添付ファイル ポリシーを作成および管理する代わりに、通常、すべてのユーザーをオンにして、Standardまたは厳密な事前設定されたセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

Office 365のMicrosoft Defenderでの脅威保護のしくみについては、「Office 365の[Microsoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。

通常、メール添付ファイルのスキャンは 15 分以内に完了します。 場合によっては、再試行の遅延と、仮想環境内のファイルの分析に時間がかかる場合があります。

安全な添付ファイル ポリシーは、Microsoft Defender ポータルまたは powerShell Exchange Onlineで構成します。

注:

[安全な添付ファイルの設定] のグローバル設定では、安全な添付ファイル ポリシーに依存しない機能を構成します。 手順については、「[SharePoint、OneDrive、Microsoft Teams の安全な添付ファイルを有効にする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-configure)」および「[Microsoft 365 E5 の安全なドキュメント](https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about)」を参照してください。

### はじめに把握しておくべき情報

安全な添付ファイル ポリシーを構成する前に、次の前提条件を確認します。

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)（Email & collaboration の下にある Defender for Office 365 と Exchange Online permissions の両方のトグルが アクティブ の場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、Microsoft Purview ポータル、Exchange 管理センター、または Defender ポータル外のその他のエクスペリエンスには適用されません）：認証および設定/セキュリティ設定/コア セキュリティ設定 (管理) または 認証および設定/セキュリティ設定/コア セキュリティ設定 (読み取り)。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) と [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの作成、変更、削除*: Email & collaboration のアクセス許可における**Organization Management**または**Security Administrator**ロール グループのメンバーシップと、Exchange Online のアクセス許可における**Organization Management**ロール グループのメンバーシップ。
        - *ポリシーへの読み取り専用アクセス*: 次のいずれかのロール グループのメンバーシップ。
            - Email とコラボレーションの権限の**グローバル閲覧者**または**セキュリティ閲覧者**。
            - Exchange Online のアクセス許可における**表示専用の組織管理**。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- 安全な添付ファイル ポリシーの推奨設定については、「 [安全な添付ファイルの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-attachments-settings)」を参照してください。

    ヒント

    [Safe Attachments の組み込み保護に対する例外](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-add-exclusions-to-the-built-in-protection-preset-security-policy)またはカスタム Safe Attachments ポリシーの設定は、受信者が[Standard または Strict のプリセット セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)にも含まれている場合、無視されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
- 新しいポリシーまたは更新されたポリシーが適用されるまで、最大 30 分かかります。
- ライセンス要件の詳細については、「[ライセンス条項](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description#licensing-terms)」を参照してください。

### Microsoft Defender ポータルを使用して安全な添付ファイル ポリシーを作成する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**[安全な添付ファイル]** に移動します。または、**[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
2. [ **安全な添付ファイル]** ページで、[ **作成** ] を選択して、新しい添付ファイルの安全なポリシー ウィザードを開始します。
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

    [ **ユーザー**]、[ **グループ**]、[ **ドメイン] を** 空白のままにして、すべての受信者に適用されるポリシーを作成します。

    サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

    適正なボックスをクリックし、値の入力を開始し、結果で希望する値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

    ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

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

        ヒント

        organizationのすべてのユーザーが Defender for Office 365 ライセンスを持っているわけではない場合は、**ユーザー**または**グループ**の例外を使用して、安全な添付ファイル保護の対象ではないユーザーを除外できます。

    [ **ユーザーとドメイン** ] ページが完了したら、[ **次へ**] を選択します。
5. [ **設定]** ページで、次の設定を構成します。

    - **Safe Attachments の不明なマルウェアへの対応**: 次のいずれかの値を選択します。

        - **オフ**
        - **モニター**
        - **ブロック**: この値は既定値であり、Standardおよび Strict [の事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)で使用される値です。
        - **動的配信 (プレビュー メッセージ)**

        これらの値については、「 [添付ファイルの安全なポリシー設定」](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#safe-attachments-policy-settings)を参照してください。
    - **検疫ポリシー**: 安全な添付ファイル (**ブロック** または **動的配信**) によって検疫されるメッセージに適用される検疫ポリシーを選択します。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

        既定では、AdminOnlyAccessPolicy という名前の検疫ポリシーは、安全な添付ファイル ポリシーによる検出に使用されます。 この検疫ポリシーの詳細については、「検疫ポリシー [の構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

        注:

        検疫通知は、AdminOnlyAccessPolicy という名前のポリシーで無効になります。 安全な添付ファイルによってメッセージがマルウェアまたはフィッシングとして検疫された受信者に通知するには、検疫通知が有効になっている既存の検疫ポリシーを作成または使用します。 手順については、「[Microsoft Defender ポータルで検疫ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#step-1-create-quarantine-policies-in-the-microsoft-defender-portal)」を参照してください。

        ユーザーは、検疫ポリシーの構成方法に関係なく、安全な添付ファイル ポリシーによってマルウェアまたはフィッシングとして検疫された独自のメッセージを解放できません。 ユーザーがこれらの検疫されたメッセージを解放するようにポリシーが構成されている場合、ユーザーは代わりに、これらの検疫されたメッセージのリリースを *要求* できます。
    - **検出された添付ファイルを含むメッセージをリダイレクト**する: **[リダイレクトを有効にする**] を選択した場合は、[ **監視対象の添付ファイルを含むメッセージを指定したメール アドレスに送信** する] ボックスにメール アドレスを指定して、検出された添付ファイルを含むメッセージを分析および調査のために送信できます。

        注:

        リダイレクトは、[ **監視** ] アクションでのみ使用できます。 詳細については、「 [安全な添付ファイルリダイレクトの変更 (MC424899)](https://admin.microsoft.com/AdminPortal/Home?#/MessageCenter/:/messages/MC424899)」を参照してください。
    - **スキャンできなかった暗号化された添付ファイルを含むメッセージをブロックする**: このセクションは、**Safe Attachments の不明なマルウェア対応** の値として **ブロック** を選択した場合にのみ表示されます。 次の設定を使用できます。

        - **スキャンされていない添付ファイルをブロックする**: このオプションを選択すると、暗号化 (パスワード保護) されている添付ファイルが含まれているメッセージを、Safe Attachments でそれらをスキャンまたはデトネーションできない場合に検疫できます。 詳細については、[Safe Attachments ポリシーの暗号化された（パスワード保護された）添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#encrypted-password-protected-attachments-in-safe-attachments-policies)をご覧ください。

            **「スキャンされていない添付ファイルをブロックする」**を選択すると、以下の設定が表示されます:

            - **これらの添付ファイルの種類を除外する**: この設定から除外する添付ファイルの種類を選択します。

                - **Acrobat (pdf)**
                - **アーカイブ(zip、gzip、7z、rar、tarのみ)**
                - **Office(doc、docx、xls、xlsx、ppt、pptxのみ)**
                - **その他のファイル形式**
            - **隔離ポリシー**:この設定で隔離されたメッセージに適用される隔離ポリシーを選択します。 検疫ポリシーは、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義します。 デフォルトでは、DefaultFullAccessWithNotificationPolicyという隔離ポリシーが使用されます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

    **[設定]** ページが終了したら、[**次へ**] を選択します。
6. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー]** ページが完了したら、**[次へ]** を選択します。
7. [ **新しい安全な添付ファイルポリシーの作成** ] ページで、リンクを選択してポリシーを表示したり、安全な添付ファイルポリシーを表示したり、安全な添付ファイルポリシーの詳細を確認したりできます。

    **[新しい安全な添付ファイルポリシーの作成**] ページが完了したら、[完了] を選択**します**。

    [ **安全な添付ファイル]** ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用して安全な添付ファイル ポリシーの詳細を表示する

https://security.microsoft.com にある Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**Safe Attachments** に移動します。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。

[ **安全な添付ファイル]** ページで、ポリシーの一覧に次のプロパティが表示されます。

- **名前**
- **状態**: 値は **[オン]** または **[オフ] です**。
- **優先度**: 詳細については、「 添付ファイルの安全なポリシーの優先順位を設定する」セクションを 参照してください。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定の添付ファイルの安全なポリシーを見つけます。

**[エクスポート]** を使用して、ポリシーの一覧を CSV ファイルにエクスポートします。

**レポートの表示**を使用して、[脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#threat-protection-status-report)を開きます。

名前の横にあるチェック ボックス以外の行をどこでもクリックしてポリシーを選択し、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを残さずに他の安全な添付ファイル ポリシーの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

### Microsoft Defender ポータルを使用して、安全な添付ファイル ポリシーに対するアクションを実行する

https://security.microsoft.com にある Microsoft Defender ポータルで、**[ポリシー]** セクションの &gt;&gt;&gt;**Safe Attachments** に移動します。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。

[ **安全な添付ファイル]** ページで、次のいずれかの方法を使用して [安全な添付ファイル] ポリシーを選択します。

- 名前の横にあるチェックボックスを選択して、一覧からポリシーを選択します。 表示される **[その他のアクション]** のドロップダウン リストでは、次の操作が使用可能です。

    - **選択したポリシーを有効にします**。
    - **選択したポリシーを無効にします**。
    - **選択したポリシーを削除します**。

    [Image: ポリシーが選択され、[その他のアクション] コントロールが展開された [安全な添付ファイル] ページ。]
- 名前の横にあるチェック ボックス以外の行の任意の場所をクリックして、リストからポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

    - 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
    - **有効にする**、または**無効にする** (カスタム ポリシーのみ)
    - **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
    - **ポリシーを削除する** (カスタム ポリシーのみ)

    [Image: カスタムの安全な添付ファイル ポリシーの詳細ポップアップ。]

これらのアクションについては、「 カスタムの安全な添付ファイルポリシーの変更」、 カスタムの安全な添付ファイルポリシーの有効化または無効化、 カスタムの安全な添付ファイルポリシーの優先度の設定、 およびカスタムの安全な添付ファイルの削除に関するページで説明されています。

#### Microsoft Defender ポータルを使用してカスタムの安全な添付ファイル ポリシーを変更する

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムの安全な添付ファイル ポリシーを選択すると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「 安全な添付ファイルの作成ポリシー」を参照してください。

ポリシーの詳細フライアウトでは、**プリセット セキュリティ ポリシー**に関連付けられている **Standard Preset Security Policy**、**Strict Preset Security Policy**、または [Built-in protection (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Attachments ポリシーを変更することはできません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

#### Microsoft Defender ポータルを使用して、カスタムの安全な添付ファイル ポリシーを有効または無効にする

ここでは、**プリセット セキュリティ ポリシー**に関連付けられている、**標準のプリセット セキュリティ ポリシー**、**厳格なプリセット セキュリティ ポリシー**、または [組み込み保護 (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Attachments ポリシーを有効または無効にすることはできません。 の [事前設定されたセキュリティ ポリシー] ページでhttps://security.microsoft.com/presetSecurityPolicies有効または無効にします。

有効なカスタムの添付ファイルの安全なポリシー ( **[状態]** の値が **[オン**]) を選択した後、次のいずれかの方法を使用して無効にします。

- **[安全な添付ファイル] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを無効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[無効にする]** を選択します。

無効になっているカスタムの添付ファイルの安全なポリシー ( **[状態]** の値が **[オフ**]) を選択した後、次のいずれかの方法を使用して有効にします。

- **[安全な添付ファイル] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを有効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[有効にする]** を選択します。

[**安全な添付ファイル]** ページで、ポリシーの **[状態]** の値が **[オン] または [** **オフ] になりました**。

#### Microsoft Defender ポータルを使用して、カスタムの安全な添付ファイル ポリシーの優先順位を設定する

安全な添付ファイル ポリシーは、[ **安全な添付ファイル** ] ページに表示される順序で処理されます。

- **Strict プリセット セキュリティ ポリシーに関連付けられている Strict Preset Security Policy** という名前の安全な添付ファイル ポリシーは、常に最初に適用されます (Strict プリセット セキュリティ ポリシーが[ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- Standard**の事前設定されたセキュリティ ポリシー**に関連付けられている Standard プリセット セキュリティ ポリシーという名前の安全な添付ファイル ポリシーは、常に次に適用されます (Standardの事前設定されたセキュリティ ポリシーが有効になっている場合)。
- カスタムの安全な添付ファイル ポリシーは、次に優先順位で適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいポリシーは既存のカスタムポリシーの中で最も低い優先度 (最初は 0、次は 1 など) よりも低い優先順位で作成されます。
    - 2 つのポリシーが同じ優先度を持つことはできません。
- **組み込み保護に関連付けられている組み込み保護 (Microsoft)** という名前の安全な添付ファイル ポリシーには、常に優先度の [**最低**] の値があり、変更することはできません。

安全な添付ファイル保護は、最初のポリシー (その受信者の優先度が最も高いポリシー) が適用された後、受信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムの添付ファイルの安全なポリシーを選択した後、表示される詳細ポップアップでポリシーの優先順位を増減できます。

- **安全な添付ファイル** ページで、**優先度** の値が **0** のカスタム ポリシーでは、詳細フライアウトの上部に **優先度を下げる** アクションが表示されます。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

[ **安全な添付ファイル]** ページに戻ると、リスト内のポリシーの順序が更新された **[優先度** ] の値と一致します。

#### Microsoft Defender ポータルを使用してカスタムの安全な添付ファイル ポリシーを削除する

**プリセット セキュリティ ポリシー**に関連付けられている、**Standard Preset Security Policy**、**Strict Preset Security Policy**、または [Built-in protection (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Attachments ポリシーは削除できません。

カスタムの安全な添付ファイル ポリシーを選択した後、次のいずれかの方法を使用して削除します。

- **[安全な添付ファイル] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを削除します**。
- **ポリシーの詳細ポップアップで**: ポップアップの上部にある **[削除ポリシー]** を選択します。

警告ダイアログが開いたら、**[はい]** を選択します。

**[安全な添付ファイル]** ページに戻ると、削除されたポリシーは一覧に表示されなくなります。

### PowerShell Exchange Online使用して安全な添付ファイル ポリシーを構成する

PowerShell では、安全な添付ファイル ポリシーの基本的な要素は次のとおりです。

- **安全な添付ファイル ポリシー**: 検出のアクション、検出された添付ファイルを含むメッセージを指定されたメール アドレスに送信するかどうか、および安全な添付ファイルのスキャンが完了できない場合にメッセージを配信するかどうかを指定します。
- **安全な添付ファイル規則**: 優先度フィルターと受信者フィルター (ポリシーが適用されるユーザー) を指定します。

Microsoft Defender ポータルで安全な添付ファイル ポリシーを管理する場合、これら 2 つの要素の違いは明らかではありません。

- Defender ポータルで安全な添付ファイル ポリシーを作成する場合、実際には、両方に同じ名前を使用して、安全な添付ファイルルールと関連付けられている安全な添付ファイル ポリシーを同時に作成します。
- Defender ポータルで安全な添付ファイル ポリシーを変更すると、名前、優先度、有効または無効、および受信者フィルターに関連する設定によって、安全な添付ファイルルールが変更されます。 その他のすべての設定は、関連付けられている安全な添付ファイル ポリシーを変更します。
- Defender ポータルから安全な添付ファイル ポリシーを削除すると、安全な添付ファイルルールと関連付けられている安全な添付ファイル ポリシーが削除されます。

PowerShell では、安全な添付ファイル ポリシーと安全な添付ファイルルールの違いが明らかです。 安全な添付ファイル ポリシーの管理には **\*-SafeAttachmentPolicy** コマンドレットを使用し、安全な添付ファイル ルールの管理には **\*-SafeAttachmentRule** コマンドレットを使用します。

- PowerShell では、最初に安全な添付ファイル ポリシーを作成してから、安全な添付ファイル ルールを作成します。これにより、ルールが適用される関連付けられているポリシーが識別されます。
- PowerShell では、安全な添付ファイル ポリシーと安全な添付ファイル ルールの設定は別々に変更します。
- PowerShell から安全な添付ファイル ポリシーを削除しても、対応する安全な添付ファイル ルールは自動で削除されず、逆もまた同様です。

#### PowerShell を使用して安全な添付ファイル ポリシーを作成する

PowerShell で安全な添付ファイル ポリシーを作成する手順には、2 つのステップがあります。

1. 安全な添付ファイル ポリシーを作成する。
2. 規則が適用される安全な添付ファイル ポリシーを指定する安全な添付ファイルルールを作成します。

**注**:

- 新しい安全な添付ファイル ルールを作成し、関連付けられていない既存の安全な添付ファイル ポリシーをそれに割り当てることができます。 安全な添付ファイル ルールを複数の安全な添付ファイル ポリシーに関連付けることはできません。
- ポリシーを作成するまで、Microsoft Defender ポータルで使用できない PowerShell の新しい安全な添付ファイル ポリシーに対して、次の設定を構成できます。

    - 新しいポリシーを無効として作成します（*Enabled*`$false` は **New-SafeAttachmentRule** コマンドレットで指定）。
    - *New-SafeAttachmentRule* コマンドレットで、作成時にポリシーの優先度 (&lt;**&gt;Number**) を設定します。
- PowerShell で作成した新しい安全な添付ファイル ポリシーは、安全な添付ファイルルールにポリシーを割り当てるまで、Microsoft Defender ポータルに表示されません。

##### 手順 1: PowerShell を使用して安全な添付ファイル ポリシーを作成する

安全な添付ファイル ポリシーを作成するには、次の構文を使用します。

```powershell
New-SafeAttachmentPolicy -Name "<PolicyName>" -Enable $true [-AdminDisplayName "<Comments>"] [-Action <Allow | Block | DynamicDelivery>] [-Redirect <$true | $false>] [-RedirectAddress <SMTPEmailAddress>] [-QuarantineTag <QuarantinePolicyName>] [-EnableBlockingEncryptedAttachments <$true | $false>] [-ExcludedTypesFromBlockingEncryptedAttachments <FileTypes>] [-QuarantineTagForBlockingEncryptedAttachments <QuarantinePolicyName>]
```

この例では、Contoso All という名前の安全な添付ファイル ポリシーを次の値で作成します。

- 安全な添付ファイルのスキャンによって有害な添付ファイルが含まれていることが検出されたメッセージをブロックします ( *Action* パラメーターは使用せず、既定値は `Block`)。
- *検疫タグ* パラメーターを使用していないため、既定の検疫ポリシー (AdminOnlyAccessPolicy) が使用されます。

```powershell
New-SafeAttachmentPolicy -Name "Contoso All" -Enable $true
```

構文とパラメーターの詳細については、「 [New-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safeattachmentpolicy)」を参照してください。

ヒント

安全な添付ファイル ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「 [PowerShell を使用して安全な添付ファイル ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#safe-attachments-policies-in-powershell)」を参照してください。

##### 手順 2: PowerShell を使用して安全な添付ファイル規則を作成する

安全な添付ファイルルールを作成するには、次の構文を使用します。

```powershell
New-SafeAttachmentRule -Name "<RuleName>" -SafeAttachmentPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"] [-Enabled <$true | $false>]
```

この例では、Contoso All という名前の安全な添付ファイル 規則を次の条件で作成します。

- このルールは、Contoso All という名前の安全な添付ファイル ポリシーに関連付けられています。
- contoso.com ドメイン内の受信者にルールを適用する。
- *優先度*パラメーターを使用していないため、既定の優先順位が使用されます。
- ルールが有効になっています ( *Enabled* パラメーターは使用せず、既定値は `$true`)。

```powershell
New-SafeAttachmentRule -Name "Contoso All" -SafeAttachmentPolicy "Contoso All" -RecipientDomainIs contoso.com
```

構文とパラメーターの詳細については、「 [New-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safeattachmentrule)」を参照してください。

#### PowerShell を使用して安全な添付ファイル ポリシーを表示する

既存の安全な添付ファイル ポリシーを表示するには、次の構文を使用します。

```powershell
Get-SafeAttachmentPolicy [-Identity "<PolicyIdentity>"] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

次の使用例は、すべての安全な添付ファイル ポリシーの概要リストを返します。

```powershell
Get-SafeAttachmentPolicy
```

この例では、Contoso Executives という名前の安全な添付ファイル ポリシーの詳細情報を返します。

```powershell
Get-SafeAttachmentPolicy -Identity "Contoso Executives" | Format-List
```

構文とパラメーターの詳細については、「 [Get-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safeattachmentpolicy)」を参照してください。

#### PowerShell を使用して安全な添付ファイルルールを表示する

既存の安全な添付ファイルルールを表示するには、次の構文を使用します。

```powershell
Get-SafeAttachmentRule [-Identity "<RuleIdentity>"] [-State <Enabled | Disabled>] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

次の使用例は、すべての安全な添付ファイルルールの概要リストを返します。

```powershell
Get-SafeAttachmentRule
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```powershell
Get-SafeAttachmentRule -State Disabled
```

```powershell
Get-SafeAttachmentRule -State Enabled
```

次の使用例は、Contoso Executives という名前の安全な添付ファイル ルールの詳細情報を返します。

```powershell
Get-SafeAttachmentRule -Identity "Contoso Executives" | Format-List
```

構文とパラメーターの詳細については、「 [Get-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safeattachmentrule)」を参照してください。

#### PowerShell を使用して安全な添付ファイル ポリシーを変更する

PowerShell で安全な添付ファイル ポリシーの名前を変更することはできません ( **Set-SafeAttachmentPolicy** コマンドレットに *Name* パラメーターがありません)。 Microsoft Defender ポータルで安全な添付ファイル ポリシーの名前を変更する場合は、安全な添付ファイルルールの名前のみを変更*します*。

それ以外の場合は、「手順 1: PowerShell を使用して安全な添付ファイル ポリシーを作成する」の説明に従って 、安全な添付ファイル ポリシーを作成するときに同じ設定を使用できます。

安全な添付ファイル ポリシーを変更するには、次の構文を使用します。

```powershell
Set-SafeAttachmentPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「 [Set-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safeattachmentpolicy)」を参照してください。

ヒント

安全な添付ファイル ポリシーで使用する検疫ポリシーを指定する詳細な手順については、「 [PowerShell を使用して安全な添付ファイル ポリシーで検疫ポリシーを指定する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#safe-attachments-policies-in-powershell)」を参照してください。

#### PowerShell を使用して安全な添付ファイルルールを変更する

PowerShell で安全な添付ファイル規則を変更するときに使用できない唯一の設定は、無効なルールを作成できる *Enabled* パラメーターです。 既存の安全な添付ファイルルールを有効または無効にするには、次のセクションを参照してください。

それ以外の場合は、「 手順 2: PowerShell を使用して安全な添付ファイルルールを作成する」の説明に従って、ルールを作成するときに同じ設定を使用できます。

安全な添付ファイルルールを変更するには、次の構文を使用します。

```powershell
Set-SafeAttachmentRule -Identity "<RuleName>" <Settings>
```

構文とパラメーターの詳細については、「 [Set-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safeattachmentrule)」を参照してください。

#### PowerShell を使用して安全な添付ファイル規則を有効または無効にする

PowerShell で安全な添付ファイル規則を有効または無効にすると、安全な添付ファイル ポリシー (安全な添付ファイルルールと割り当てられた安全な添付ファイル ポリシー) 全体が有効または無効になります。

PowerShell で安全な添付ファイル規則を有効または無効にするには、次の構文を使用します。

```powershell
<Enable-SafeAttachmentRule | Disable-SafeAttachmentRule> -Identity "<RuleName>"
```

次の使用例は、Marketing Department という名前の安全な添付ファイル規則を無効にします。

```powershell
Disable-SafeAttachmentRule -Identity "Marketing Department"
```

この例では、同じルールを有効化します。

```powershell
Enable-SafeAttachmentRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Enable-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-safeattachmentrule) 」および「 [Disable-SafeAttachmentRule」を参照](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-safeattachmentrule)してください。

#### PowerShell を使用して安全な添付ファイル ルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell で安全な添付ファイル ルールの優先度を設定するには、次の構文を使用します。

```powershell
Set-SafeAttachmentRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```powershell
Set-SafeAttachmentRule -Identity "Marketing Department" -Priority 2
```

**注**: 新しいルールを作成するときに優先順位を設定するには、代わりに *New-SafeAttachmentRule* コマンドレットの **Priority** パラメーターを使用します。

構文とパラメーターの詳細については、「 [Set-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safeattachmentrule)」を参照してください。

#### PowerShell を使用して安全な添付ファイル ポリシーを削除する

PowerShell を使用して安全な添付ファイル ポリシーを削除する場合、対応する安全な添付ファイルルールは削除されません。

PowerShell で安全な添付ファイル ポリシーを削除するには、次の構文を使用します。

```powershell
Remove-SafeAttachmentPolicy -Identity "<PolicyName>"
```

この例では、Marketing Department という名前の安全な添付ファイル ポリシーを削除します。

```powershell
Remove-SafeAttachmentPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-SafeAttachmentPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-safeattachmentpolicy)」を参照してください。

#### PowerShell を使用して安全な添付ファイル規則を削除する

PowerShell を使用して安全な添付ファイル規則を削除する場合、対応する安全な添付ファイル ポリシーは削除されません。

PowerShell で安全な添付ファイル規則を削除するには、次の構文を使用します。

```powershell
Remove-SafeAttachmentRule -Identity "<PolicyName>"
```

次の使用例は、Marketing Department という名前の安全な添付ファイル規則を削除します。

```powershell
Remove-SafeAttachmentRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-SafeAttachmentRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-safeattachmentrule)」を参照してください。

### これらの手順が正常に機能したことをどうやって確認できますか？

安全な添付ファイル ポリシーが正常に作成、変更、または削除されたことを確認するには、次のいずれかの手順を実行します。

- Microsoft Defender ポータルの  にある https://security.microsoft.com/safeattachmentv2 ページで、ポリシーの一覧、その **Status** の値、およびその **Priority** の値を確認します。 詳細を表示するには、名前をクリックして一覧からポリシーを選択し、ポップアップで詳細を表示します。
- PowerShell Exchange Onlineで、&lt;Name&gt; をポリシーまたはルールの名前に置き換え、次のコマンドを実行して、設定を確認します。

    ```powershell
    Get-SafeAttachmentPolicy -Identity "<Name>" | Format-List; Get-SafeAttachmentRule -Identity "<Name>" | Format-List
    ```
- 安全な添付ファイルがメッセージをスキャンしていることを確認するには、使用可能な Defender for Office 365 レポートをチェックします。 詳細については、「[Office 365の Defender のレポートを表示](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)する」と「[Microsoft Defender ポータルでエクスプローラーを使用する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-documents-in-e5-plus-security-about"} -->
## Microsoft 365 A5/E5/G5 またはMicrosoft Defender スイートの安全なドキュメント - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-documents-in-e5-plus-security-about
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: Microsoft Defender for Endpoint クラウド バックエンドを使用して保護ビューまたは Application Guard で開かれた Office ファイルをスキャンするように、安全なドキュメントを有効にして構成します。 Microsoft 365 A5、E5、G5、Microsoft Defender スイートのライセンス要件が含まれます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

安全なドキュメントは、[Microsoft Defender for Endpointのクラウド](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) バックエンドを使用して[、保護ビュー](https://support.microsoft.com/office/d6f09ac7-e6b9-4495-8e43-2bbcdbcb6653)または [Application Guard for](https://learn.microsoft.com/ja-jp/defender-office-365/app-guard-for-office-install) Office で開いている Office ドキュメントをスキャンするプレミアム機能です。

ユーザーは、安全なドキュメント保護を取得するために、ローカル デバイスに Defender for Endpoint をインストールする必要はありません。 次のすべての要件が満たされている場合、ユーザーは安全なドキュメント保護を受けます。

- 安全なドキュメントは、この記事で後述する安全なドキュメントの構成手順を使用して、組織内で有効になります。
- ユーザーには、[Office 365 SafeDocs サービス プランを含むライセンス プランのライセンス](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)が割り当てられます。

    安全なドキュメントは、**Office 365 SafeDocs** (または **SAFEDOCS** または **bf6f5520-59e3-4f82-974b-7dbbc4fd27c7**) サービス プランによって制御されます。 このサービス プランは、次の製品で利用できます。

    - Microsoft 365 A5
    - Microsoft 365 E5
    - Microsoft 365 Government Community Cloud (GCC) G5
    - Microsoft 365 GCC High G5
    - Microsoft Defender スイート

    安全なドキュメントは、Microsoft Defender for Office 365 プラン 1またはプラン 2 には含まれません。
- ユーザーは、Microsoft 365 Apps for enterprise (旧称 Office 365 ProPlus) バージョン 2004 以降を使用しています。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) (**[メールとコラボレーション]**&gt;**[Defender for Office 365]** でアクセス許可が **[アクティブ]** の場合。PowerShell ではなく、Defender ポータルにのみ影響): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *安全なドキュメントの設定を構成する*: **組織の管理** または **セキュリティ管理者** の役割グループのメンバーシップ。
        - *[安全なドキュメント] 設定への読み取り専用アクセス*: **グローバル閲覧者**、 **セキュリティ閲覧者**、または **表示のみの組織管理** 役割グループのメンバーシップ。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

#### Microsoft はデータをどのように処理しますか?

保護を維持するために、安全なドキュメントは分析のためにファイル情報を[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/microsoft-defender-advanced-threat-protection)クラウドに送信します。 Microsoft Defender for Endpoint がお客様のデータをどのように処理するかの詳細については、[Microsoft Defender for Endpoint のデータの保存とプライバシー](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/data-storage-privacy)を参照してください。

安全なドキュメントによって送信されたファイル情報は、分析に必要な時間 (通常は 24 時間未満) を超えて Defender for Endpoint に保持されません。

### Microsoft Defender ポータルを使用して安全なドキュメントを構成する

Microsoft Defender ポータルで安全なドキュメントを構成するには、次の手順に従います。

1. Microsoft Defender ポータルで、 にある https://security.microsoft.com ページに移動します。**ポリシー** セクションで、&gt;&gt;&gt;**安全な添付ファイル** に移動します。 **[安全な添付ファイル]** ページに直接移動するには、https://security.microsoft.com/safeattachmentv2 を使用します。
2. [ **安全な添付ファイル]** ページで、[ **グローバル設定**] を選択します。
3. 開いた **[グローバル設定]** ポップアップで、次の設定を確認または構成します。

    - **Office クライアントの安全なドキュメントを有効にする**: トグルを右に移動して機能を有効にする:  。
    - **安全なドキュメントでファイルが悪意があると特定された場合でも、保護ビューをクリックできるようにします**。このオプションは、  オフのままにすることをお勧めします。

    **[グローバル設定**] ポップアップが完了したら、[保存] を選択**します**。

    [Image: [安全な添付ファイル] ページで [グローバル設定] を選択した後の [安全なドキュメント] 設定]

#### PowerShell Exchange Online使用して安全なドキュメントを構成する

PowerShell を使用して安全なドキュメントを構成する場合は、[PowerShell Exchange Online](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)で次の構文を使用します。

```powershell
Set-AtpPolicyForO365 -EnableSafeDocs <$true | $false> -AllowSafeDocsOpen <$true | $false>
```

- *EnableSafeDocs* パラメーターは、organization全体のセーフ ドキュメントを有効または無効にします。
- *AllowSafeDocsOpen* パラメーターを使用すると、ドキュメントが悪意のあると識別された場合に、ユーザーが保護ビュー (つまりドキュメントを開く) から離れることを許可または禁止できます。

この例では、organization全体の安全なドキュメントを有効にし、ユーザーが保護ビューから悪意があると識別されたドキュメントを開くのを防ぎます。

```powershell
Set-AtpPolicyForO365 -EnableSafeDocs $true -AllowSafeDocsOpen $false
```

構文とパラメーターの詳細については、「 [Set-AtpPolicyForO365](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-atppolicyforo365)」を参照してください。

#### 安全なドキュメントへの個々のアクセスを構成する

安全なドキュメント機能へのアクセスを選択的に許可またはブロックする場合は、次の手順に従います。

1. Microsoft Defender ポータルで Safe Documents を有効にする (「Microsoft Defender ポータルを使用して Safe Documents を構成する」で説明されているとおり) か、Exchange Online PowerShell で有効にします (「Exchange Online PowerShell を使用して Safe Documents を構成する」で説明されているとおり)。
2. 「特定のライセンス プランの特定のユーザーに対して特定の Microsoft 365 サービスを無効にする」の説明に従って、 [特定のユーザーの安全なドキュメントを無効にするには](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/disable-access-to-services-with-microsoft-365-powershell#disable-specific-microsoft-365-services-for-specific-users-for-a-specific-licensing-plan)、Microsoft Graph PowerShell を使用します。

PowerShell で無効にするサービス プランの名前は **SAFEDOCS です**。

詳細については、次の記事を参照してください。

- [PowerShell を使用して Microsoft 365 のライセンスとサービスを表示する](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/view-licenses-and-services-with-microsoft-365-powershell)
- [PowerShell を使用して Microsoft 365 アカウントのライセンスとサービスの詳細を表示する](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/view-account-license-and-service-details-with-microsoft-365-powershell)
- [ライセンスのための製品名とサービス プラン識別子](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)

#### Microsoft Defender for Endpoint サービスにオンボードして監査機能を有効にする

監査機能を有効にするには、ローカル デバイスにMicrosoft Defender for Endpointがインストールされている必要があります。 Microsoft Defender for Endpointをデプロイするには、デプロイのさまざまなフェーズを実行する必要があります。 オンボード後、Microsoft Defender ポータルで監査機能を構成できます。

詳細については、「[Microsoft Defender for Endpoint サービスへのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 サポートが必要な場合は、「[Microsoft Defender for Endpoint のオンボーディングの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding)」を参照してください。

#### この手順がうまくいったかどうかは、どうすればわかりますか？

安全なドキュメントを正常に有効にして構成したことを確認するには、次のいずれかの手順を実行します。

- Microsoft Defender ポータルで、 にある https://security.microsoft.com/safeattachmentv2 ページに移動し、[**グローバル設定**] を選択して、[**Office クライアント向けのセーフ ドキュメントを有効にする**] と [**セーフ ドキュメントでファイルが悪意があると識別された場合でも、保護ビューをクリックして先に進めるようにする**] の設定を確認します。
- Exchange Online PowerShell で次のコマンドを実行し、プロパティ値を確認します。

    ```powershell
    Get-AtpPolicyForO365 | Format-List *SafeDocs*
    ```
- 安全なドキュメント保護をテストするには、次のファイルを使用できます。 これらのファイルは、マルウェア対策およびウイルス対策ソリューションをテストするための EICAR.TXT ファイルに似ています。 ファイルは有害ではありませんが、安全なドキュメント保護をトリガーします。

    - [SafeDocsDemo.docx](https://download.microsoft.com/download/1/9/7/19774467-5ff1-4c4d-9224-27b3751fa58f/SafeDocsDemo.docx)
    - [SafeDocsDemo.pptx](https://download.microsoft.com/download/b/e/f/bef1df26-2c91-45b3-b8d0-348c6fead4af/SafeDocsDemo.pptx)
    - [SafeDocsDemo.xlsx](https://download.microsoft.com/download/d/1/5/d1547fa8-575b-4ae0-969c-0d5265f6d985/SafeDocsDemo.xlsx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-links-about"} -->
## Microsoft Defender for Office 365 の完全な安全なリンクの概要 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about
- Service: defender-office-365
- Article date: 2026-10-14
- Summary: 悪意のある URL を使用するフィッシングやその他の攻撃から組織を保護するための Defender for Office 365 の安全なリンク保護について説明します。 Teams の安全なリンクを見つけ、安全なリンク メッセージのグラフィックを表示します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

重要

この記事は、[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) をご利用の法人のお客様を対象としています。 Outlook.com、Microsoft 365 Family、またはMicrosoft 365 Personalを使用していて、Outlook.com の Safelinks に関する情報を探している場合は、「[Microsoft 365 サブスクライバー向けの高度な Outlook.com セキュリティ](https://support.microsoft.com/office/882d2243-eab9-4545-a58a-b36fee4a46e2)」を参照してください。

Office 365のMicrosoft Defenderを持つ組織では、安全なリンク スキャンによって、フィッシングやその他の攻撃で使用される悪意のあるリンクからorganizationが保護されます。 具体的には、安全なリンクは、メール フロー中の受信電子メール メッセージの URL スキャンと書き換え、電子メール メッセージ、Teams、およびサポートされているOffice 365 アプリ内の URL とリンクのクリック時検証を提供します。 安全なリンクスキャンは、通常の [スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about) と [マルウェア対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about) 保護に加えて行われます。

Microsoft Defender for Office 365 のセーフ リンクを使用して悪意のあるリンクから保護する方法について、この短いビデオをご覧ください。

注:

既定の Safe Links ポリシーはありませんが、**組み込みの保護**プリセット セキュリティ ポリシーでは、少なくとも 1 つの Defender for Office 365 ライセンスを保有するお客様のすべての受信者 (Standard または Strict のプリセット セキュリティ ポリシーやカスタム Safe Links ポリシーで定義されていないユーザー) に対して、電子メール メッセージ、Microsoft Teams、およびサポートされている Office アプリ内のファイルで Safe Links 保護が提供されます。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。 また、特定のユーザー、グループ、またはドメインに適用される安全なリンクポリシーを作成することもできます。 手順については、「[Microsoft Defender for Office 365 で安全なリンク ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)」を参照してください。

特定のアプリ (クラシック Outlook など) から安全なリンク ポリシー構成を読み取るときにシステム エラーが発生した場合、ユーザーは安全なリンク保護を受け取らないので、クリックしたリンクにリダイレクトされます。

安全なリンクによる安全なリンク保護ポリシーは、次の場所で使用できます。

- **Email メッセージ**: 電子メール メッセージ内のリンクに対する安全なリンク保護。

    メール メッセージの安全なリンク保護の詳細については、この記事で後述する「電子メール メッセージの安全なリンク設定」セクションを参照してください。

    注:

    - 安全なリンクは、メールが有効なパブリック フォルダーでは機能しません。
    - 安全なリンクでは、HTTP、HTTPS、FTP のリンク形式のみがサポートされます。
    - 安全なリンクでは、リッチ テキスト形式 (RTF) の電子メール メッセージ (トランスポートニュートラル カプセル化形式または TNEF とも呼ばれます) の URL の保護は提供されません。
    - 安全なリンクは、S/MIME 署名付きメッセージを無視します。
    - 安全なリンクは、SharePoint または OneDrive サイトを指す URL をラップしなくなりましたが、URL は引き続き安全なリンク サービスによって処理されます。 この変更によって保護が低下することはありません。 代わりに、SharePoint または OneDrive URL を読み込むパフォーマンスが向上します。
    - Defender for Office 365 より前に別のサービスでリンクをラップすると、Safe Links がリンクを処理できなくなる可能性があります。 この処理には、リンクの「悪意」を包み込み、展開させ、あるいはその他の方法で検証することが含まれます。
- **Microsoft Teams**: Teams の会話、グループ チャット、またはチャネルからのリンクに対する安全なリンク保護。

    Teams の安全なリンク保護の詳細については、この記事で後述する「Microsoft Teams の安全なリンク設定」セクションを参照してください。
- **Office アプリ**: サポートされている Office デスクトップ、モバイル、Web アプリの安全なリンク保護。

    Office アプリの安全なリンク保護の詳細については、この記事で後述する「Office アプリの安全なリンク設定」セクションを参照してください。

次の表では、Defender for Office 365 を含む Microsoft 365および Office 365 組織の安全なリンクのシナリオについて説明します (ライセンスの不足は、この例では問題になることはありません)。

| シナリオ | 結果 |
| --- | --- |
| Jean は、マーケティング部門のメンバーです。 Office アプリの安全なリンク保護が、マーケティング部門のメンバーに適用される安全なリンク ポリシーで有効になっています。 メール メッセージで [PowerPoint プレゼンテーション] を開き、[プレゼンテーションの URL] をクリックします。 | Jean は Safe Links によって保護されています。  Jean は安全なリンク ポリシーに含まれており、そこでは Office アプリの安全なリンク保護が有効になっています。  Office アプリの安全なリンク保護の要件の詳細については、この記事で後述する「Office アプリの 安全なリンクの設定」セクションを参照してください。 |
| Chris の Microsoft 365 E5 組織には、安全なリンク ポリシーが構成されていません。 Chris は、悪意のある Web サイトへの URL を含む外部送信者から、最終的にクリックしたメールを受信します。 | Chris は安全なリンクによって保護されています。 **組み込みの保護**プリセット セキュリティ ポリシーは、すべての受信者 (Standard または Strict のプリセット セキュリティ ポリシー、またはカスタム Safe Links ポリシーで定義されていないユーザー) にセーフ リンク保護を提供します。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。 |
| Pat の組織では管理者が Pat に適用する安全なリンク ポリシーを作成していますが、Office アプリの安全なリンク保護が無効になっています。 Pat が Word 文書を開き、ファイル内の URL をクリックします。 | Pat は安全なリンクによって保護されていません。  Pat はアクティブな安全なリンク ポリシーに含まれていますが、そのポリシーでは Office アプリの安全なリンク保護が無効になっているため、保護は適用されません。 |
| Jamie と Julia はどちらも contoso.com で働いています。 以前、管理者は Jamie と Julia の両方に適用される安全なリンク ポリシーを構成しました。 Jamie は、メールに悪意のある URL が含まれていることを知らずに、Julia にメールを送信します。 | 自分に適用される安全なリンク ポリシーが、内部受信者間のメッセージに適用されるように構成されている**場合**、Julia は安全なリンクによって保護されています。 詳細については、この記事で後述する「メール メッセージの安全なリンク設定」セクションを参照してください。 |
| Jim の IT 部門は、URL を書き換えず、API 経由でのみチェックするように SafeLinks を構成しました。 Jim は、SafeLinks API をサポートしていない代替メール クライアントのリンクをクリックします。 リンクは配信時に正当であったが、後に武器化された。 | Jim はフィッシング攻撃を受けた。 リンクは配信時に悪意がなかったため、SafeLinks はそれを検出しませんでした。 |

### 安全なリンク ポリシーの受信者フィルター

受信者フィルターでは、条件と例外を使用して、ポリシーが適用される内部受信者を識別します。 少なくとも 1 つの条件が必要です。 条件と例外には、次の受信者フィルターを使用できます:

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

    そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。

### メール メッセージの安全なリンク設定

安全なリンクは、受信メールをスキャンして、悪意のあるハイパーリンクを検出します。 スキャンされた URL は、Microsoft 標準の URL プレフィックス  を使用して書き換えられるか、`https://<DataCenterLocation>.safelinks.protection.outlook.com`されます（たとえば `https://nam01.safelinks.protection.outlook.com`）。 ユーザーが書き換えられたリンクをクリックすると、ユーザーをページに誘導する前に悪意のあるコンテンツがスキャンされます。

メール メッセージのソース コードを表示すると、安全なリンク URL が表示されます。 この動作は、通常の電子メール ビューで読みやすさと整合性を維持しながら、潜在的な脅威から保護します。 ユーザーが URL の上にマウス ポインターを置くと、元の URL がポップアップ ダイアログに表示され、安全なリンクでスキャンされたことを示します。

URL の書き換えが有効になっている場合、メッセージが *手動で* 転送または返信された場合でも、URL が書き換えられます。 ラッピングは、メッセージの受信者単位で行われます（内部受信者と外部受信者の両方を含む）。 転送または返信されたメッセージに追加された追加のリンクも書き換えられます。

受信トレイルールまたは SMTP 転送による *自動* 転送の場合、次のいずれかのステートメントが当てはまる *場合を除き* 、最終的な受信者を対象としたメッセージ内の URL は書き換えられません。

- 受信者は、安全なリンクでも保護されます。
- URL は、以前の通信で既に書き換えられました。

安全なリンク保護が有効になっている限り、URL が書き換えられたかどうかに関係なく、メッセージ配信前にスキャンされます。 書き換えが有効になっている場合は、クリックするとリンクがスキャンされます。 書き換えが無効化されている場合、対応するOutlook(Windows、Mac、iOS、Android、ウェブ版Outlook)では、クリック時にクライアント側のSafe Links API呼び出しでラップされていないURLがチェックされます。

メール メッセージに適用される安全なリンク ポリシーの設定については、次のリストを参照してください。

- **オン: 安全なリンクは、ユーザーがメール内のリンクをクリックしたときに、既知の悪意のあるリンクのリストを確認します URL は既定で書き換えられます。**: 電子メール メッセージの安全なリンクスキャンをオンまたはオフにします。 推奨値は選択 (オン) で、次のアクションが実行されます。

    - Windows の Outlook (C2R) で安全なリンクのスキャンが有効になっています。
    - URL は書き換えられ、ユーザーがメッセージ内の URL をクリックすると、安全なリンク保護によってルーティングされます。
    - クリックすると、既知の悪意のある URL の一覧に対して URL がチェックされます。
    - 有効なレピュテーションがない URL は、バックグラウンドで非同期にデトネーションされます。

    次の設定は、安全なリンクのスキャンがメール メッセージ内で有効になっている場合にのみ使用できます。

    - **組織内で送信されるメール メッセージに安全なリンクを適用します**: 同じ Exchange Online 組織内の内部送信者と内部受信者の間で送信されるメッセージに対する安全なリンクのスキャンを有効または無効にします。 推奨値は選択 (オン) です。
    - **疑わしいリンクやファイルを指すリンクのリアルタイム URL スキャンを適用します**: ダウンロード可能なコンテンツを指しているメール メッセージ内のリンクなど、リンクのリアルタイム スキャンを有効にします。 推奨値は選択 (オン) です。

        - **URL スキャンが完了するまで待ち、その後でメッセージを配信します**:
            - 選択 (オン): URL を含むメッセージは、スキャンが完了するまで保持されます。 メッセージは、URL が安全であることが確認された後にのみ配信されます。 この値は推奨値です。
            - 未選択 (オフ): URL スキャンを完了できない場合には、メッセージが配信されます。
    - **URL を書き換えないでください。SafeLinks API のみを使用してチェックを行います**。この設定がオンの場合、URL の折り返しは行われませんが、URL はメッセージ配信の前にスキャンされます。 対応されているOutlookのバージョン(Windows、Mac、iOS、Android、Outlook on the web)では、追加スキャンのためにURLをクリックした時点でAPIを通じてセーフリンクスが呼び出されます。

    安全なリンク ポリシーの標準および厳格なポリシー設定の推奨値の詳細については、「[セーフ リンク ポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-links-policy-settings)」を参照してください。

#### メール メッセージでの安全なリンクのしくみ

高レベルでは、メール メッセージ内の URL に対する安全なリンク保護は次のように機能します。

1. すべての電子メールは Microsoft 365 フィルター処理を通じて行われます。ここでは、インターネット プロトコル (IP) フィルターとエンベロープ フィルター、署名ベースのマルウェア保護、スパム対策フィルターとマルウェア対策フィルターによって、メッセージが受信者メールボックスに配信される前にメッセージが調べられます。
2. ユーザーはメールボックスでメッセージを開き、メッセージ内の URL をクリックします。
3. 安全なリンクは、Web サイトを開く前に URL をすぐに確認します。

    - URL が悪意のある Web サイトを指している場合、悪意のある Web サイトの警告 ページ (または別の警告ページ) が開きます。
    - URL がダウンロード可能なファイルを指し、**不審なリンクや、ファイルを指しているリンクに対してリアルタイム URL スキャンを適用する** 設定がユーザーに適用されるポリシーで有効になっている場合、ダウンロード可能なファイルがチェックされます。
    - URL が安全であると判断された場合は、その Web サイトが開きます。

### Microsoft Teams の安全なリンク設定

安全なリンク ポリシーで Microsoft Teams の安全なリンク保護を有効または無効にします。 具体的には、[**オン: 安全なリンク] を使用すると、ユーザーがMicrosoft Teams内のリンクをクリックしたときに、既知の悪意のあるリンクの一覧がチェックされます。[Teams] セクションの URL 設定は書き換えされません**。 推奨される値はオン (選択) です。

注:

Teams の安全なリンク保護をオンまたはオフにすると、変更が有効になるまでに最大 24 時間かかる場合があります。

Teams の安全なリンク保護は、Teams デスクトップ、Web、モバイル (android および iOS) アプリでサポートされています。

Teams から開いた Web サイトでは、ターゲット ページによる認証に `SameSite=Strict` Cookie が必要な場合、再認証が必要になる場合があります。 この動作は、安全なリンク検証を行う中間ページがターゲット ページにリダイレクトされるために発生します。これはクロスサイト要求として扱われます。 安全なリンクが無効になっている Teams for Web から開かれたリンクにも同じ問題が適用されます。

Teams の URL は、保護されたユーザーがリンク (クリック時の保護) をクリックすると、既知の悪意のあるリンクの一覧に対してチェックされます。 URL は書き換えられません。 悪意のあるリンクが見つかった場合、ユーザーには次のエクスペリエンスがあります。

- Teams の会話、グループ チャット、またはチャネルからリンクがクリックされた場合、スクリーンショットに示すように警告ページが既定の Web ブラウザーに表示されます。
- ピン留めされたタブからリンクがクリックされた場合は、そのタブ内の Teams インターフェイスに警告ページが表示されます。Web ブラウザーでリンクを開くオプションは、セキュリティ上の理由から無効になっています。
- ポリシーの **[ユーザーが元の URL をクリックできるようにする** ] 設定がどのように構成されているかに応じて、ユーザーは元の URL へのクリックが許可されているか 、許可されていません (スクリーンショットの [**続行] (推奨されません)** )。 ユーザーが元の URL にクリックスルーできないようにするため、**[ユーザーが元の URL へクリック スルーするのを許可する]** 設定は選択しないことをお勧めします。

リンクを送信したユーザーは Teams 保護が有効になっている安全なリンク ポリシーで保護されていない場合、自分のコンピューターまたはデバイス上の元の URL を自由にクリック スルーすることができます。

[Image: 悪意のあるリンクを報告する Teams の [安全なリンク] ページ。]

警告ページの [ **戻る** ] ボタンをクリックすると、ユーザーは元のコンテキストまたは URL の場所に戻ります。 ただし、元のリンクをもう一度クリックすると、安全なリンクが URL を再スキャンするため、警告ページが再び表示されます。

#### Teams での安全なリンクのしくみ

高レベルでは、Microsoft Teams の URL に対する安全なリンク保護は次のように機能します。

1. ユーザーが Teams アプリを起動します。
2. Microsoft 365 は、ユーザーの組織に Microsoft Defender for Office 365 が含まれていること、およびユーザーが Microsoft Teams の保護が有効になっているアクティブな安全なリンク ポリシーに含まれていることを確認します。
3. URL は、チャット、グループ チャット、チャネル、タブでユーザーのクリック時に検証されます。

### Office アプリの安全なリンク設定

Office アプリの安全なリンク保護では、メール メッセージ内のリンクではなく、Office ドキュメント内のリンクがチェックされます。 ただし、ドキュメントを開いた後は、メール メッセージ内の添付 Office ドキュメントのリンクを確認できます。

安全なリンク ポリシーで Office アプリの安全なリンク保護を有効または無効にします。 具体的には、[**オン: 安全なリンク] を使用すると、ユーザーが Microsoft Office アプリのリンクをクリックしたときに既知の悪意のあるリンクの一覧が確認されます。URL は** **、[Office 365 アプリ**] セクションの設定で書き換えられていません。 推奨される値はオン (選択) です。

Office アプリの安全なリンク保護には、次のクライアント要件があります。

- Microsoft 365 AppsまたはMicrosoft 365 Business Premium:

    - Windows、Mac、または Web ブラウザーでの Word、Excel、PowerPoint の現在のバージョン。
    - iOS または Android デバイス上の Office アプリ。
    - Windows 上の Visio。
    - Web ブラウザーでの OneNote。
    - 保存されたEMLまたはMSGファイルを開くときのWindows 用Outlook。
- サポートされている Office アプリと Microsoft 365 サービスは、先進認証を使用するように構成されています。 詳細については、「[Office 2013 クライアント アプリと Office 2016 クライアント アプリでの先進認証のしくみ](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/modern-auth-for-office-2013-and-2016)」を参照してください。
- ユーザーは職場または学校のアカウントを使用してサインインします。 詳細については、「[Office へのサインイン](https://support.microsoft.com/office/b9582171-fd1f-4284-9846-bdd72bb28426)」を参照してください。

Standardと厳密なポリシー設定の推奨値の詳細については、「[安全なリンクのポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-links-policy-settings)」を参照してください。

#### Office アプリでの安全なリンクのしくみ

高レベルでは、Office アプリの URL に対する安全なリンク保護は次のように機能します。 サポートされている Office アプリについては、前のセクションで説明されています。

1. ユーザーは、Microsoft 365 Apps または Microsoft 365 Business Premium を含む組織内の職場または学校アカウントを使用してサインインします。
2. ユーザーは、サポートされている Office アプリで Office ドキュメントのリンクを開いてクリックします。
3. 安全なリンクは、ターゲット Web サイトを開く前に URL をすぐに確認します。

    - URL が悪意のある Web サイトを指している場合、悪意のある Web サイトの警告 ページ (または別の警告ページ) が開きます。
    - URL がダウンロード可能なファイルを指しており、ユーザーに適用される安全なリンク ポリシーがダウンロード可能なコンテンツへのリンクをスキャンするように構成されている場合 (**ファイルを指す疑わしいリンクとリンクをリアルタイムで URL スキャンする**)、ダウンロード可能なファイルがチェックされます。
    - URL が安全と見なされると、Web サイトに移動します。
    - 安全なリンクのスキャンを完了できない場合、安全なリンク保護はトリガーされません。 Office デスクトップ クライアントでは、対象の Web サイトに進む前にユーザーに警告が表示されます。

注:

Office アプリの安全なリンクが利用できることを確認するため、各セッションの開始時で数秒かかる場合があります。

### 安全なリンク ポリシーで保護の設定をクリックする

これらの設定は、メール、Teams、Office アプリの安全なリンクに適用されます。

- **ユーザーのクリックを追跡する**: クリックされた URL の安全なリンク クリック データの保存を有効または無効にします。 この設定はオンのままにすることをお勧めします。

    Office アプリの安全なリンクでは、この設定はデスクトップ バージョンの Word、Excel、PowerPoint、Visio に適用されます。

    ヒント

    [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-urlclickevents-table)では、セーフ リンクでラップされた URL のクリック イベントには、`AppName` テーブルに`Mail``UrlClickEvents`値があります。

    この設定を選択すると、以下の設定が使用できます。

    - **ユーザーが元の URL をクリックできるようにする: URL** が悪意があると検出されたときに、ユーザーが 警告ページ をクリックして元の URL をクリックできるかどうかを制御します。 推奨値が選択されていません (オフ)。

        Office アプリの安全なリンクでは、この設定はデスクトップ バージョンの Word、Excel、PowerPoint、Visio で元の URL に適用されます。
    - **組織のブランディングを通知と警告のページに表示します**: このオプションは、組織のブランドを警告ページに表示します。 ブランド化は、ユーザーが正当な警告を識別するのに役立ちます。これは、既定の Microsoft 警告ページが攻撃者によってよく使用されるためです。 カスタマイズされたブランド化の詳細については、「[組織で使用する Microsoft 365 のテーマをカスタマイズする](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/customize-your-organization-theme)」を参照してください。

### 安全なリンク ポリシーの優先度

複数のポリシーを作成した後、適用する順序を指定できます。 同じ優先度を持つポリシーは 2 つなく、最初のポリシーが適用された後にポリシー処理が停止します (その受信者の優先度が最も高いポリシー)。 **組み込みの保護** ポリシーは常に最後に適用されます。 事前設定された **標準** セキュリティ ポリシーおよび **厳格** セキュリティ ポリシーに関連付けられている安全なリンク ポリシーは、常にカスタムセーフ リンク ポリシーの前に適用されます。

優先順位と複数のポリシーの評価と適用方法の詳細については、「[事前設定されたセキュリティ ポリシーとその他のポリシーの優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)」と「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

### 安全なリンクポリシーの「次の URL を書き換えない」リスト

注:

[次の URL を書き換えないでください] リストのエントリは、メール フロー中に安全なリンクによってスキャンまたはラップされませんが、クリックしてもブロックされる可能性があります。 **URL がクリーンであることを確認したら**、URL を報告し、[**この URL を許可する**] を選択して、許可エントリをテナント許可/ブロック リストに追加して、メール フロー中*や*クリック時に安全なリンクによって URL がスキャンまたはラップされないようにします。 手順については、「 [Microsoft に適切な URL を報告する」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)参照してください。

各安全なリンク ポリシーには、安全なリンクスキャンによって **書き換えられていない URL を** 指定するために使用できる[次の URL を書き換えない] リストが含まれています。 さまざまな安全なリンク ポリシーで、異なるリストを構成できます。 ポリシーの処理は、最初の (最も優先度が高い) ポリシーがユーザーに適用された後に停止します。 そのため、複数のアクティブな安全なリンク ポリシーに含まれているユーザーには、「**次の URL を書き換えない**」リストが 1 つだけ適用されます。

新規または既存の安全なリンク ポリシーのリストにエントリを追加するには、「[安全なリンク ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure#use-the-microsoft-defender-portal-to-create-safe-links-policies)」または「[安全なリンクポリシーの変更](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure#use-the-microsoft-defender-portal-to-modify-custom-safe-links-policies)」を参照してください。

**注意**:

- 次のクライアントは、安全なリンク ポリシーの 「**次の URL を書き換えない**」のリストを認識しません。 ポリシーに含まれるユーザーは、次のクライアントでの安全なリンク スキャンの結果に基づいて、URL へのアクセスをブロックできます。

    - Microsoft Teams
    - Office ウェブ アプリ

    あらゆる場所で許可される URL の真のユニバーサル リストについては「[テナントの許可/禁止リストの管理](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)」を参照してください。 ただし、テナント許可/ブロック リストの URL 許可エントリは、安全なリンクの書き換えから除外されません。
- ユーザー エクスペリエンスを向上させるために、一般的に使用される内部 URL をリストに追加することを検討してください。 たとえば、Skype for Business や SharePoint などのオンプレミス サービスがある場合は、それらの URL を追加してスキャンから除外できます。
- 既に「**安全なリンク ポリシーの次の URL を書き換えない**」エントリがある場合は、必ずリストを確認し、必要に応じてワイルドカードを追加してください。 たとえば、リストに `https://contoso.com/a` のようなエントリがあり、後で `https://contoso.com/a/b` のようなサブパスを含めることにしたとします。 新しいエントリを追加する代わりに、既存のエントリにワイルドカードを追加して、`https://contoso.com/a/*` になるようにします。
- URL エントリごとに最大 3 つのワイルドカード (`*`) を含めることができます。 ワイルドカードには、プレフィックスまたはサブドメインが明示的に含まれます。 たとえば、エントリ `contoso.com` は `*.contoso.com/*`と同じではありません。 `*.contoso.com/*` では、指定したドメイン内のサブドメインとパスにアクセスできるためです。
- URL で HTTP から HTTPS への自動リダイレクト (たとえば、`http://www.contoso.com` から `https://www.contoso.com` への 302 リダイレクト) を使用し、同じ URL の HTTP エントリと HTTPS エントリの両方をリストに入力しようとすると、2 番目の URL エントリが最初の URL エントリに置き換わる場合があります。 この動作は、URL の HTTP バージョンと HTTPS バージョンが完全に分離されている場合には発生しません。
- HTTP バージョンと HTTPS バージョンの両方を除外するために、http:// または https:// (つまり、contoso.com) を指定しないでください。
- `*.contoso.com`は、contoso.com をカバー**しない**ので、指定されたドメインと子ドメインの両方をカバーするには両方を除外する必要があります。
- `contoso.com/*`**のみ** contoso.com をカバーしているため、`contoso.com`と`contoso.com/*`の両方を排除する必要はありません。`contoso.com/*`だけで十分です。
- ドメインのすべてのイテレーションを除外するには、`contoso.com/*` と `*.contoso.com/*`、2 つの除外エントリが必要です。 これらのエントリは、HTTP と HTTPS の両方、メイン ドメイン contoso.com と子ドメイン、および終了部分 (たとえば、contoso.com と contoso.com/vdir1 の両方が対象) を除外するために組み合わされます。

#### 「次の URL を書き換えない」のエントリ構文リスト

入力できる値とその結果の例を次の表に示します。

| 値 | 結果 |
| --- | --- |
| `contoso.com` | `https://contoso.com` へのアクセスを許可しますが、サブドメインやパスにはアクセスできません。 |
| `*.contoso.com/*` | ドメイン、サブドメイン、パスへのアクセスを許可します (例: `https://www.contoso.com`、 `https://www.contoso.com`、`https://maps.contoso.com`、 `https://www.contoso.com/a`)。  このエントリは、`*contoso.com*` よりも本質的に優れています。これは、`https://www.falsecontoso.com` や `https://www.false.contoso.completelyfalse.com` などの不正なサイトを許可しないためです |
| `https://contoso.com/a` | `https://contoso.com/a`へのアクセスは許可されますが、`https://contoso.com/a/b`のようなサブパスは許可されません |
| `https://contoso.com/a/*` | `https://contoso.com/a` などの`https://contoso.com/a/b`やサブパスへのアクセスを許可します |

### 安全なリンクからの警告ページ

このセクションには、URL をクリックしたときに安全なリンク保護によってトリガーされるさまざまな警告ページの例が含まれています。

#### スキャンが進行中の通知

クリックされた URL は、安全なリンクによってスキャンされています。 リンクを再試行する前に、しばらく待つ必要がある場合があります。

[Image: リンクがスキャン中の通知]

#### 疑わしいメッセージの警告

クリックされた URL は、他の疑わしいメッセージに似たメール メッセージに含まれています。 サイトに進む前に、メール メッセージを再確認することをお勧めします。

#### フィッシング詐欺の試行に関する警告

クリックされた URL は、フィッシング攻撃として識別されたメール メッセージに含まれています。 その結果、メール メッセージ内のすべての URL がブロックされます。 サイトに進まないことをお勧めします。

#### 悪意のある Web サイトの警告

クリックされた URL は、悪意のあるサイトを指しています。 サイトに進まないことをお勧めします。

[Image: Web サイトが悪意のあるものとして分類されていることを示す警告]

#### エラー警告

何らかのエラーが発生したため、URL を開くことができません。

[Image: アクセスしようとしているページを読み込めないことを示す警告]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/safe-links-policies-configure"} -->
## Microsoft Defender for Office 365 で安全なリンク ポリシーを設定する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure
- Service: defender-office-365
- Article date: 2026-07-03
- Summary: 管理者は、Office 365のMicrosoft Defenderで安全なリンク ポリシーを表示、作成、変更、削除する方法について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

重要

この記事は、[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) をご利用の法人のお客様を対象としています。 Outlook で Safelinks に関する情報を探しているホーム ユーザーの場合は、「 [高度な Outlook.com セキュリティ](https://support.microsoft.com/office/882d2243-eab9-4545-a58a-b36fee4a46e2)」を参照してください。

Office 365のMicrosoft Defenderを持つ組織では、安全なリンクは、メッセージ、Microsoft Teams、およびサポートされているOffice 365 アプリ内のリンクの URL スキャンを提供します。 詳細については、「Office 365の[Microsoft Defenderの安全なリンク」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)参照してください。

既定の安全なリンク ポリシーはありませんが、 **組み込みの保護** プリセットセキュリティ ポリシーでは、既定ですべての受信者に安全なリンク保護が提供されます。 Standardまたは厳密な事前設定されたセキュリティ ポリシーまたはカスタムの安全なリンク ポリシーで指定された受信者は影響を受けません。 詳細については、「 [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

細分性を高めるために、この記事の手順を使用して、特定のユーザー、グループ、またはドメインに適用される安全なリンク ポリシーを作成することもできます。

ヒント

カスタムの安全なリンク ポリシーを作成および管理する代わりに、通常、すべてのユーザーをオンにして、Standardまたは厳密な事前設定されたセキュリティ ポリシーに追加することをお勧めします。 詳細については、「[脅威ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-threat-policies)」を参照してください。

Office 365のMicrosoft Defenderでの脅威保護のしくみについては、「Office 365の[Microsoft Defenderでの脅威保護のステップ バイ ステップ](https://learn.microsoft.com/ja-jp/defender-office-365/protection-stack-microsoft-defender-for-office365)」を参照してください。

安全なリンク ポリシーは、Microsoft Defender ポータルまたは PowerShell Exchange Onlineで構成します。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[安全なリンク**] ページに直接移動するには、https://security.microsoft.com/safelinksv2を使用します。
- Exchange Online PowerShell へ接続するには、「[Exchange Online PowerShell に接続する](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)」を参照してください。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)**(メールとコラボレーション**の下にある **Defender for Office 365** アクセス許可と **Exchange Online アクセス許可**の両方のトグルが **[アクティブ]** である場合に適用されます。Microsoft Defender ポータルにのみ適用され、PowerShell、[Microsoft Purview ポータル](https://purview.microsoft.com)、[Exchange 管理センター](https://admin.exchange.microsoft.com)、または Defender ポータル外のその他のエクスペリエンスには適用されません): **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)** または**承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) と [Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo):

        - *ポリシーの作成、変更、削除*: Email & collaboration RBAC の **Organization Management** ロール グループまたは **Security Administrator** ロール グループのメンバーであることおよびExchange Online RBAC の **Organization Management** ロール グループのメンバーであること。
        - *ポリシーへの読み取り専用アクセス*: 次のいずれかのロール グループのメンバーシップ。
            - Email & collaboration RBAC の**グローバル リーダー**または**セキュリティ リーダー**。
            - Exchange Online RBAC の**表示専用組織管理**
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

    ヒント

    ポリシーの変更が 403 または**コマンドレットAccessDeniedException** エラーで保存に失敗し、必要なアクセス許可があることを確認した場合、問題はExchange Onlineロールベースのアクセス制御 (RBAC) 構成の問題に関連している可能性があります。 一部の組織では、ポリシーの変更が成功する前にバックエンド RBAC 構成の更新が必要です。 問題が解決しない場合は、[Microsoft サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)に問い合わせて、「RBAC 構成の更新」を参照してください。
- 安全なリンク ポリシーの推奨設定については、「 [安全なリンクのポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-links-policy-settings)」を参照してください。

    ヒント

    次の設定は、[Standardまたは厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)に含まれる受信者には影響しません。

    - 組み込みの保護プリセット セキュリティ ポリシー (安全なリンク保護を含む) のメンバーシップまたは除外。
    - カスタムの安全なリンク ポリシーのメンバーシップまたは除外。

    事前設定されたセキュリティ ポリシーは常に最初に適用されます。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。
- 新しいポリシーまたは更新されたポリシーを適用するには、最大 6 時間を許可します。
- ライセンス要件の詳細については、「[ライセンス条項](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description#licensing-terms)」を参照してください。

### Microsoft Defender ポータルを使用して安全なリンク ポリシーを作成する

1. https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Safe Links** に移動します。 または、[ **安全なリンク** ] ページに直接移動するには、 https://security.microsoft.com/safelinksv2を使用します。
2. [ **安全なリンク** ] ページで、[ **作成** ] を選択して、新しい安全なリンク ポリシー ウィザードを開始します。
3. **［ポリシーの名前を設定する］ ページ**で、以下の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    [ **ポリシーに名前** を付けます] ページが完了したら、[ **次へ**] を選択します。
4. [ **ユーザーとドメイン** ] ページで、ポリシーが適用される内部受信者 (受信者の条件) を特定します。

    - **ユーザー**: 指定されたメールボックス、またはメール ユーザー。
    - **グループ**:
        - 指定した配布グループのメンバー (配布グループ内のメールが有効でないセキュリティ グループを含む) またはメールが有効なセキュリティ グループ (動的配布グループはサポートされていません)。
        - 指定したMicrosoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
    - **ドメイン**: 指定された[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)内のプライマリ メール アドレスを持つ組織内のすべての受信者。

    ヒント

    [ **ユーザー**]、[ **グループ**]、[ **ドメイン] を** 空白のままにして、すべての受信者に適用されるポリシーを作成します。

    サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

    適正なボックスをクリックし、値の入力を開始し、結果で希望する値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、値の横にある  を選択します。

    ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

    条件は一度しか使用できませんが、条件には複数の値を含めることができます。

    - **同じ条件**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーが適用されます。
    - さまざまな**種類の条件**は、AND ロジックを使用します。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

        - ユーザー: `romain@contoso.com`
        - グループ: 役員

        そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。
    - **これらのユーザー、グループ、およびドメインを除外する**: ポリシーが適用される内部の受信者に関する例外 (受信者の例外) を追加するには、このオプションを選択して例外を構成します。 設定と動作は、条件とまったく同じです。

        例外は一度だけ使用できますが、例外には複数の値を含めることができます。

        - **同じ例外**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーは適用されません。
        - 異なる**種類の例外** は OR ロジックを使用します (例: *&lt;recipient1&gt;*、または *&lt;group1 のメンバー&gt;*、または *&lt;domain1 のメンバー&gt;*)。 受信者が指定した例外値の**いずれかに**一致する場合、ポリシーは適用されません。

        ヒント

        organizationのすべてのユーザーが Defender for Office 365 ライセンスを持っているわけではない場合は、**ユーザー**または**グループ**の例外を使用して、安全なリンク保護の対象ではないユーザーを除外できます。

    [ **ユーザーとドメイン** ] ページが完了したら、[ **次へ**] を選択します。
5. **URL とクリック保護の設定** ページで、次の設定を構成します。

    - **Email**セクション:

        - **オン: 安全なリンクは、ユーザーがメール内のリンクをクリックしたときに、既知の悪意のあるリンクのリストを確認します URL は既定で書き換えられます**: 電子メール メッセージ内のリンク (URL の書き換えとクリック保護の時間) に対して安全なリンク保護を有効にするには、このオプションを選択します。 このオプションを選択すると、次の設定を使用できます。

            - **organization内で送信されたメール メッセージに安全なリンクを**適用する: 内部送信者と内部受信者の間のメッセージに安全なリンク ポリシーを適用するには、このオプションを選択します。 この設定をオンにすると、organization内のすべてのメッセージのリンク ラッピングが有効になります。
            - **不審なリンクとファイルを指すリンクに対してリアルタイム URL スキャンを適用する**: 外部送信者からの電子メール メッセージ内のリンクをリアルタイムでスキャンするには、このオプションを選択します。 このオプションを選択すると、次の設定を使用できます。
                - **メッセージを配信する前に URL スキャンが完了するまで待機する**: このオプションを選択すると、リアルタイムの URL スキャンが完了するまで待ってから、外部の送信者からメッセージが配信されます。 推奨される設定は **[オン] です**。
            - **URL を書き換えないでください。SafeLinks API のみを使用してチェックを行う**: URL の折り返しを防ぐが、メッセージ配信前に URL のスキャンを続行するには、このオプションを選択します。 サポートされているバージョンの Outlook (Windows、Mac、Outlook on the web) では、安全なリンクは URL クリック時に API 経由でのみ呼び出されます。
        - **[メール] セクションで次の URL を書き換えないでください** 。 [ **管理 (nn) URL]** リンクを選択して、安全なリンクによってブロックされる特定の URL へのアクセスを許可します。

            注:

            安全なリンクは、メール フロー中に "次の URL を書き換えない" リストの URL をスキャンまたはラップしませんが、クリック時に URL がブロックされる可能性があります。 **URL がクリーンであることを確認したら**、URL を報告し、[**この URL を許可する**] を選択して、許可エントリをテナント許可/ブロック リストに追加して、メール フロー中*や*クリック時に安全なリンクによって URL がスキャンまたはラップされないようにします。 手順については、「 [Microsoft に適切な URL を報告する」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)参照してください。

            1. 開いた**書き換えない URL の管理**フライアウトで、**URL の追加**を選択します。
            2. 開いた [ **URL の追加]** ポップアップで、[ **URL** ] ボックスをクリックして値を入力し、Enter キーを押すか、ボックスの下に表示される完全な値を選択します。 必要な回数だけこの手順を繰り返します。

                URL 構文については、「 [次の URL を書き換えない」リストの「エントリ構文」を](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#entry-syntax-for-the-do-not-rewrite-the-following-urls-list)参照してください。

                エントリを削除するには、エントリの横にある [  ] を選択します。

                [ **URL の追加]** ポップアップが完了したら、[保存] を選択 **します**。
            3. ポップアップを **書き換えないように URL の管理に** 戻ると、追加した URL エントリがポップアップに一覧表示されます。

                URL の一覧を標準間隔からコンパクト間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更**する] を選択し、[**Compact list**] を選択します。

                [ **検索** ] ボックスを使用して、ポップアップ上のエントリを検索します。

                エントリを追加するには、 [**URL の追加] を**選択し、前の手順を繰り返します。

                エントリを削除するには、次のいずれかの手順を実行します。

                - URL 値の横の空白領域に表示されるラウンド チェック ボックスを選択して、1 つ以上のエントリを選択します。
                - [**URL]** 列ヘッダーの横の空白領域に表示されるラウンド チェック ボックスを選択して、すべてのエントリを一度に選択します。

                1 つ以上のエントリを選択した状態で、表示される [ **削除** ] アクションを選択します。

                **書き換えない URL の管理** フライアウトでの作業が完了したら、**URL & クリック保護の設定**ページに戻るには、**完了** を選択します。
    - **Teams** セクション:

        - **オン: 安全なリンクは、ユーザーがMicrosoft Teams内のリンクをクリックしたときに、既知の悪意のあるリンクの一覧を確認します。 URL は書き換えされません。**: Teams のリンクに対して安全なリンク保護を有効にするには、このオプションを選択します。 この設定が有効になるまでに最大 24 時間かかる場合があります。 この設定は、クリック保護の時間に影響します。
    - **[Office 365 アプリ**] セクション:

        - **オン: 安全なリンクは、ユーザーが Microsoft Office アプリのリンクをクリックしたときに、既知の悪意のあるリンクの一覧を確認します。 URL は書き換えされません。**: サポートされている Office デスクトップ、モバイル、Web アプリのファイル内のリンクに対して安全なリンク保護を有効にするには、このオプションを選択します。 この設定は、クリック保護の時間に影響します。
    - **[保護設定] セクションをクリックします** 。

        - **ユーザーのクリックを追跡する**: 追跡ユーザーが URL をクリックできるようにするには、このオプションをオンのままにします。 このオプションを選択すると、次のオプションを使用できます。
            - **ユーザーが元の URL をクリックできるようにする**: このオプションをオフにすると、 [警告ページ](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#warning-pages-from-safe-links)の元の URL へのユーザーのクリックがブロックされます。
            - **通知ページと警告ページにorganizationブランド化を表示**する: カスタマイズされたブランド化の詳細については、「[organizationの Microsoft 365 テーマをカスタマイズする](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/customize-your-organization-theme)」を参照してください。

        ヒント

        [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-urlclickevents-table)では、セーフ リンクでラップされた URL のクリック イベントには、`AppName` テーブルに`Mail``UrlClickEvents`値があります。

    これらの設定の詳細については、次を参照してください。

    - [メール メッセージの安全なリンク設定](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#safe-links-settings-for-email-messages)。
    - [Microsoft Teamsの安全なリンク設定](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#safe-links-settings-for-microsoft-teams)。
    - [Office アプリの安全なリンク設定](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#safe-links-settings-for-office-apps)。
    - [安全なリンク ポリシーで保護の設定をクリックする](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#click-protection-settings-in-safe-links-policies)

    Standardと厳密なポリシー設定の推奨値の詳細については、「[安全なリンクポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365#safe-links-policy-settings)」を参照してください。

    **URL とクリック保護の設定** ページでの作業が完了したら、**次へ** を選択します。
6. [ **通知** ] ページで、[ **ユーザーに通知する方法**] に次のいずれかの値を選択します。

    - **既定の通知テキストを使用する**
    - **カスタム通知テキストを使用**する: この値を選択すると、次の設定が表示されます。
        - **自動ローカライズに Microsoft 翻訳ツール を使用する**
        - **カスタム通知テキスト**: このボックスにカスタム通知テキストを入力します (長さは 200 文字を超えることはできません)。

    **[通知]** ページが完了したら、[**次へ**] を選択します。
7. **[レビュー]** ページで、設定を確認します。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[レビュー]** ページが完了したら、**[次へ]** を選択します。
8. [ **新しい安全なリンク ポリシーが作成されました** ] ページで、リンクを選択してポリシーを表示したり、安全なリンク ポリシーを表示したり、安全なリンク ポリシーの詳細を確認したりできます。

    **[新しい安全なリンク ポリシーの作成**] ページが完了したら、[完了] を選択**します**。

    **[安全なリンク**] ページに戻ると、新しいポリシーが一覧表示されます。

### Microsoft Defender ポータルを使用して安全なリンク ポリシーの詳細を表示する

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Safe Links** に移動します。 **[安全なリンク**] ページに直接移動するには、https://security.microsoft.com/safelinksv2を使用します。

[ **安全なリンク** ] ページで、ポリシーの一覧に次のプロパティが表示されます。

- **名前**
- **状態**: 値は **[オン]** または **[オフ] です**。
- **優先度**: 詳細については、「 安全なリンク ポリシーの優先順位を設定する 」セクションを参照してください。

ポリシーのリストを通常の間隔からコンパクトな間隔に変更するには、**[リストの間隔をコンパクトまたは標準に変更する]** を選択し、**[コンパクト リスト]** を選択します。

[ **検索** ] ボックスと対応する値を使用して、特定の安全なリンク ポリシーを見つけます。

**[エクスポート]** を使用して、ポリシーの一覧を CSV ファイルにエクスポートします。

**レポートの表示**を使用して、[脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#threat-protection-status-report)を開きます。

名前の横にあるチェック ボックス以外の行をどこでもクリックしてポリシーを選択し、ポリシーの詳細ポップアップを開きます。

ヒント

詳細ポップアップを残さずに他の安全なリンク ポリシーの詳細を表示するには、ポップアップの上部にある **Previous 項目** と **次の項目** を使用します。

### Microsoft Defender ポータルを使用して、安全なリンク ポリシーに対するアクションを実行する

Microsoft Defender ポータルでは、既存の安全なリンク ポリシーの優先度を有効、無効、削除、または変更できます。

https://security.microsoft.com の Microsoft Defender ポータルで、**ポリシー** セクションの &gt;&gt;&gt;**Safe Links** に移動します。 **[安全なリンク**] ページに直接移動するには、https://security.microsoft.com/safealinksv2を使用します。

1. [ **安全なリンク** ] ページで、次のいずれかの方法を使用して [安全なリンク] ポリシーを選択します。

    - 名前の横にあるチェックボックスを選択して、一覧からポリシーを選択します。 表示される **[その他のアクション]** のドロップダウン リストでは、次の操作が使用可能です。

        - **選択したポリシーを有効にします**。
        - **選択したポリシーを無効にします**。
        - **選択したポリシーを削除します**。

        [Image: ポリシーが選択され、[その他のアクション] コントロールが展開された [安全なリンク] ページ。]
    - 名前の横にあるチェック ボックス以外の行の任意の場所をクリックして、リストからポリシーを選択します。 次の操作の一部またはすべてが、表示される詳細ポップアップで使用可能です。

        - 各セクションの **[編集]** をクリックしてポリシー設定を変更する (カスタム ポリシーまたは既定のポリシー)
        - **有効にする**、または**無効にする** (カスタム ポリシーのみ)
        - **優先度を上げる**、または**優先度を下げる** (カスタム ポリシーのみ)
        - **ポリシーを削除する** (カスタム ポリシーのみ)

        [Image: カスタムの安全なリンク ポリシーの詳細ポップアップ。]

操作については、次のサブセクションで説明します。

#### Microsoft Defender ポータルを使用してカスタムの安全なリンク ポリシーを変更する

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムの安全なリンク ポリシーを選択すると、開いた詳細ポップアップにポリシー設定が表示されます。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更します。 設定の詳細については、「Microsoft Defender ポータルを使用して安全なリンク ポリシーを作成する」を参照してください。

ポリシーの詳細フライアウトでは、**プリセット セキュリティ ポリシー**に関連付けられている **Standard Preset Security Policy**、**Strict Preset Security Policy**、または [Built-in protection (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Links ポリシーは変更できません。 代わりに、詳細ポップアップで **[既定のセキュリティ ポリシーを表示する]** を選択して、 の https://security.microsoft.com/presetSecurityPolicies ページに移動して、既定のセキュリティ ポリシーを変更します。

#### Microsoft Defender ポータルを使用して、カスタムの安全なリンク ポリシーを有効または無効にする

**プリセット セキュリティ ポリシー**に関連付けられている **Standard Preset Security Policy**、**Strict Preset Security Policy**、または [Built-in protection (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Links ポリシーは、ここで有効または無効にできません。 の [事前設定されたセキュリティ ポリシー] ページでhttps://security.microsoft.com/presetSecurityPolicies有効または無効にします。

有効なカスタム の安全なリンク ポリシー ( **[状態]** の値が **[オン**]) を選択した後、次のいずれかの方法を使用して無効にします。

- **[安全なリンク] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを無効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[無効にする]** を選択します。

無効になっているカスタム の安全なリンク ポリシー ( **[状態]** の値が **[オフ**]) を選択した後、次のいずれかの方法を使用して有効にします。

- **[安全なリンク] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを有効にする] を選択します**。
- **ポリシーの詳細ポップアップ**: ポップアップの上部にある **[有効にする]** を選択します。

[ **安全なリンク** ] ページで、ポリシーの **[状態]** の値が **[オン]** または **[オフ] になりました**。

#### Microsoft Defender ポータルを使用して、カスタムの安全なリンク ポリシーの優先順位を設定する

安全なリンク ポリシーは、[ **安全なリンク** ] ページに表示される順序で処理されます。

- Strict プリセット セキュリティ ポリシーに関連付けられている **Strict Preset Security Policy** という名前の安全なリンク ポリシーは、常に最初に適用されます (Strict プリセット セキュリティ ポリシーが [ユーザーに割り当てられている](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)場合)。
- Standard**プリセットセキュリティポリシーに**関連付けられているStandardプリセットセキュリティポリシーという名前の安全なリンクポリシーは、常に次に適用されます (Standardプリセットセキュリティポリシーが有効になっている場合)。
- カスタム セーフ リンク ポリシーは、次に優先順位で適用されます (有効になっている場合)。
    - 優先順位の値が低いほど、優先順位が高い (0 が最も高い) ことを意味します。
    - 既定では、新しいポリシーは既存のカスタムポリシーの中で最も低い優先度 (最初は 0、次は 1 など) よりも低い優先順位で作成されます。
    - 2 つのポリシーが同じ優先度を持つことはできません。
- **組み込み保護に関連付けられている組み込み保護 (Microsoft)** という名前の安全なリンク ポリシーには常に優先順位の値 **[最低**] があり、変更することはできません。

安全なリンク保護は、最初のポリシー (その受信者の優先度が最も高いポリシー) が適用された後、受信者に対して停止します。 詳細については、「[メール保護の順序と優先順位](https://learn.microsoft.com/ja-jp/defender-office-365/how-policies-and-protections-are-combined)」を参照してください。

名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、カスタムの安全なリンク ポリシーを選択した後、表示される詳細ポップアップでポリシーの優先順位を増減できます。

- **[安全なリンク**] ページの **[優先度**] 値**が 0** のカスタム ポリシーには、詳細ポップアップの上部に **Decrease 優先度**アクションがあります。
- 優先順位が最も低いカスタム ポリシー (最も高い**優先度**の値。たとえば、**3**) には、詳細ポップアップの上部に **[優先度を上げる]** アクションがあります。
- 3 つ以上のポリシーがある場合、**優先度** 0 と最も低い優先度の間のポリシーには、**[優先度を上げる]** と **[優先度を下げる]** アクションの両方が詳細ポップアップの上部に表示されます。

ポリシーの詳細ポップアップが完了したら、**[閉じる]** を選択します。

**[安全なリンク**] ページに戻ると、一覧内のポリシーの順序が更新された **[優先度**] の値と一致します。

#### Microsoft Defender ポータルを使用してカスタムの安全なリンク ポリシーを削除する

**プリセット セキュリティ ポリシー**に関連付けられている、**標準のプリセット セキュリティ ポリシー**、**厳格なプリセット セキュリティ ポリシー**、または [組み込みの保護 (Microsoft)](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) という名前の Safe Links ポリシーは削除できません。

カスタムの安全なリンク ポリシーを選択した後、次のいずれかの方法を使用して削除します。

- **[安全なリンク] ページ**で、[ **その他のアクション**&gt;**選択したポリシーを削除します**。
- **ポリシーの詳細ポップアップで**: ポップアップの上部にある **[削除ポリシー]** を選択します。

警告ダイアログが開いたら、**[はい]** を選択します。

**[安全なリンク**] ページに戻ると、削除されたポリシーは一覧に表示されなくなります。

### PowerShell Exchange Online使用して安全なリンク ポリシーを構成する

PowerShell では、安全なリンク ポリシーの基本的な要素は次のとおりです。

- **安全なリンク ポリシー**: 安全なリンク保護を有効にし、設定を構成します。
- **安全なリンク規則**: 優先度フィルターと受信者フィルター (ポリシーが適用されるユーザー) を指定します。

これらの 2 つの要素の違いは、Microsoft Defender ポータルで安全なリンク ポリシーを管理する場合には明らかではありません。

- Defender ポータルで安全なリンク ポリシーを作成すると、実際には、両方に同じ名前を使用して、安全なリンク ルールと関連付けられている安全なリンク ポリシーが同時に作成されます。
- Defender ポータルで安全なリンク ポリシーを変更すると、名前、優先度、有効または無効、および受信者フィルターに関連する設定によって、安全なリンクルールが変更されます。 他のすべての設定は、関連付けられている安全なリンク ポリシーを変更します。
- Defender ポータルで安全なリンク ポリシーを削除すると、安全なリンクルールと関連付けられている安全なリンク ポリシーが削除されます。

PowerShell では、安全なリンク ポリシーと安全なリンクルールの違いが明らかです。 **\*-SafeLinksPolicy** コマンドレットを使用して安全なリンクに関するポリシーを管理し、**\*-SafeLinksRule** コマンドレットを使用して安全なリンクに関するルールを管理します。

- PowerShell では、最初に安全なリンクに関するポリシーを作成し、それからルールが適用されるポリシーを特定する安全なリンクに関するルールを作成します。
- PowerShell では、安全なリンクに関するポリシーと安全なリンクに関するルールの設定は別々に変更します。
- PowerShell から安全なリンクに関するポリシーを削除しても、対応している安全なリンクに関するルールは自動で削除されず、逆もまた同様です。

#### PowerShell を使用して安全なリンク ポリシーを作成する

PowerShell では、以下の 2 段階の手順でマルウェア対策ポリシーを作成します。

1. 安全なリンクに関するポリシーを作成します。
2. ルールが適用される安全なリンク ポリシーを指定する安全なリンク ルールを作成します。

注:

- 新しい安全なリンクに関するルールを作成し、関連付けられていない既存の安全なリンクに関するポリシーをそれに割り当てることができます。 安全なリンクに関するルールを複数の安全なリンクに関するポリシーに関連付けることはできません。
- ポリシーを作成するまで、Microsoft Defender ポータルで使用できない PowerShell の新しい安全なリンク ポリシーに対して、次の設定を構成できます。

    - 新しいポリシーを無効な状態で作成します (*Enabled*`$false` は **New-SafeLinksRule** コマンドレットで指定)。
    - *New-SafeLinksRule* コマンドレットで、作成時にポリシーの優先順位 (&lt;**&gt;番号**) を設定します。
- PowerShell で作成した新しい安全なリンク ポリシーは、ポリシーを安全なリンク ルールに割り当てるまで、Microsoft Defender ポータルには表示されません。

##### 手順 1: PowerShell を使用して安全なリンク ポリシーを作成する

安全なリンク ポリシーを作成するには、次の構文を使用します。

```powershell
New-SafeLinksPolicy -Name "<PolicyName>" [-AdminDisplayName "<Comments>"] [-EnableSafeLinksForEmail <$true | $false>] [-EnableSafeLinksForOffice <$true | $false>] [-EnableSafeLinksForTeams <$true | $false>] [-ScanUrls <$true | $false>] [-DeliverMessageAfterScan <$true | $false>] [-EnableForInternalSenders <$true | $false>] [-AllowClickThrough <$true | $false>] [-TrackUserClicks <$true | $false>] [-DoNotRewriteUrls "Entry1","Entry2",..."EntryN"]
```

注:

- *DoNotRewriteUrls* パラメーターに使用するエントリ構文の詳細については、「[次の URL を書き換えない」リストのエントリ構文に関するページを](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#entry-syntax-for-the-do-not-rewrite-the-following-urls-list)参照してください。
- *Set-SafeLinksPolicy* コマンドレットを使用して既存の安全なリンク ポリシーを変更するときに **DoNotRewriteUrls** パラメーターに使用できるその他の構文については、「PowerShell を使用して安全なリンク ポリシーを変更する」を参照してください。

この例では、Contoso All という名前の安全なリンク ポリシーを次の値で作成します。

- メール メッセージで URL スキャンと URL 書き換えを有効にします。
    - 内部メッセージの URL スキャンと書き換えを有効にします。
    - クリックした URL (ファイルを指すクリックされたリンクなど) のリアルタイム スキャンを有効にします。
        - URL スキャンが完了するまで待ち、その後でメッセージを配信します。
- Teams で URL スキャンを有効にします。
- サポートされている Office アプリで URL スキャンを有効にします。
- 安全なリンク保護に関連するユーザークリックを追跡します ( *TrackUserClicks* パラメーターは使用せず、既定値は$true)。
- ユーザーが元の URL をクリックできないようにします。

```powershell
New-SafeLinksPolicy -Name "Contoso All" -EnableSafeLinksForEmail $true -EnableSafeLinksForOffice $true -EnableSafeLinksForTeams $true -ScanUrls $true -DeliverMessageAfterScan $true -EnableForInternalSenders $true -AllowClickThrough $false
```

構文とパラメーターの詳細については、「 [New-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safelinkspolicy)」を参照してください。

##### 手順 2: PowerShell を使用して安全なリンクルールを作成する

安全なリンク規則を作成するには、次の構文を使用します。

```powershell
New-SafeLinksRule -Name "<RuleName>" -SafeLinksPolicy "<PolicyName>" <Recipient filters> [<Recipient filter exceptions>] [-Comments "<OptionalComments>"] [-Enabled <$true | $false>]
```

この例では、次の条件で Contoso All という名前の安全なリンク ルールを作成します。

- ルールは、Contoso All という名前の安全なリンクに関するポリシーに関連付けられています。
- contoso.com ドメイン内の受信者にルールを適用する。
- *優先度*パラメーターを使用していないため、既定の優先順位が使用されます。
- ルールが有効になっています ( *Enabled* パラメーターは使用せず、既定値は `$true`)。

```powershell
New-SafeLinksRule -Name "Contoso All" -SafeLinksPolicy "Contoso All" -RecipientDomainIs contoso.com
```

この例では、前の例と同様の安全なリンク規則を作成しますが、この規則は、organization内のすべての承認済みドメインの受信者に適用されます。

```powershell
New-SafeLinksRule -Name "Contoso All" -SafeLinksPolicy "Contoso All" -RecipientDomainIs (Get-AcceptedDomain).Name
```

この例では、前の例に安全なリンク 規則を作成しますが、規則は、.csv ファイルで指定されたドメイン内の受信者に適用されます。

```powershell
$Data = Import-Csv -Path "C:\Data\SafeLinksDomains.csv"

$SLDomains = $Data.Domains

New-SafeLinksRule -Name "Contoso All" -SafeLinksPolicy "Contoso All" -RecipientDomainIs $SLDomains
```

構文とパラメーターの詳細については、「 [New-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/new-safelinksrule)」を参照してください。

#### PowerShell を使用して安全なリンク ポリシーを表示する

既存の安全なリンク ポリシーを表示するには、次の構文を使用します。

```powershell
Get-SafeLinksPolicy [-Identity "<PolicyIdentity>"] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

この例では、すべての安全なリンク ポリシーの概要リストを返します。

```powershell
Get-SafeLinksPolicy | Format-Table Name
```

この例では、Contoso Executives という名前の安全なリンク ポリシーの詳細情報を返します。

```powershell
Get-SafeLinksPolicy -Identity "Contoso Executives"
```

構文とパラメーターの詳細については、「 [Get-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinkspolicy)」を参照してください。

#### PowerShell を使用して安全なリンクルールを表示する

既存の安全なリンクルールを表示するには、次の構文を使用します。

```powershell
Get-SafeLinksRule [-Identity "<RuleIdentity>"] [-State <Enabled | Disabled] [| <Format-Table | Format-List> <Property1,Property2,...>]
```

次の使用例は、すべての安全なリンク 規則の概要リストを返します。

```powershell
Get-SafeLinksRule | Format-Table Name,State
```

ルールを有効または無効にしてリストをフィルター処理するには、次のコマンドを実行します。

```powershell
Get-SafeLinksRule -State Disabled
```

```powershell
Get-SafeLinksRule -State Enabled
```

この例では、Contoso Executives という名前の安全なリンク ルールの詳細情報を返します。

```powershell
Get-SafeLinksRule -Identity "Contoso Executives"
```

構文とパラメーターの詳細については、「 [Get-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-safelinksrule)」を参照してください。

#### PowerShell を使用して安全なリンク ポリシーを変更する

PowerShell で安全なリンク ポリシーの名前を変更することはできません ( **Set-SafeLinksPolicy** コマンドレットに *Name* パラメーターがありません)。 Microsoft Defender ポータルで安全なリンク ポリシーの名前を変更する場合は、安全なリンクルールの名前のみを変更*します*。

PowerShell で安全なリンク ポリシーを変更するための唯一の考慮事項は、 *DoNotRewriteUrls* パラメーター ( ["次の URL を書き換えない" リスト](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about#do-not-rewrite-the-following-urls-lists-in-safe-links-policies)) で使用できる構文です。

- 既存のエントリを置き換える値を追加するには、次の構文を使用します: `"Entry1","Entry2,..."EntryN"`。
- 他の既存のエントリに影響を与えずに値を追加または削除するには、次の構文を使用します。 `@{Add="Entry1","Entry2"...; Remove="Entry3","Entry4"...}`

それ以外の場合は、「 手順 1: PowerShell を使用して安全なリンク ポリシーを作成する」の説明に従って、安全なリンク ポリシーを作成するときに同じ設定を使用できます。

安全なリンク ポリシーを変更するには、次の構文を使用します。

```powershell
Set-SafeLinksPolicy -Identity "<PolicyName>" <Settings>
```

構文とパラメーターの詳細については、「 [Set-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safelinkspolicy)」を参照してください。

#### PowerShell を使用して安全なリンクルールを変更する

PowerShell で安全なリンク規則を変更するときに使用できない唯一の設定は、無効なルールを作成できる *Enabled* パラメーターです。 既存の安全なリンクルールを有効または無効にするには、「 PowerShell を使用して安全なリンクルールを有効または無効にする」を参照してください。

それ以外の場合は、「 手順 2: PowerShell を使用して安全なリンクルールを作成する」の説明に従って、ルールを作成するときに同じ設定を使用できます。

安全なリンク規則を変更するには、次の構文を使用します。

```powershell
Set-SafeLinksRule -Identity "<RuleName>" <Settings>
```

次の使用例は、organization内のすべての承認済みドメインを、Contoso All という名前の安全なリンク 規則に条件として追加します。

```powershell
Set-SafeLinksRule -Identity "Contoso All" -RecipientDomainIs (Get-AcceptedDomain).Name
```

次の使用例は、指定した .csv のドメインを条件として Contoso All という名前の安全なリンク 規則に追加します。

```powershell
$Data = Import-Csv -Path "C:\Data\SafeLinksDomains.csv"

$SLDomains = $Data.Domains

Set-SafeLinksRule -Identity "Contoso All" -RecipientDomainIs $SLDomains
```

構文とパラメーターの詳細については、「 [Set-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safelinksrule)」を参照してください。

#### PowerShell を使用して安全なリンクルールを有効または無効にする

PowerShell で安全なリンク規則を有効または無効にすると、セーフ リンク ポリシー全体 (安全なリンクルールと割り当てられた安全なリンク ポリシー) が有効または無効になります。

PowerShell で既存の安全なリンク規則を有効または無効にするには、次の構文を使用します。

```powershell
<Enable-SafeLinksRule | Disable-SafeLinksRule> -Identity "<RuleName>"
```

次の使用例は、Marketing Department という名前の安全なリンク 規則を無効にします。

```powershell
Disable-SafeLinksRule -Identity "Marketing Department"
```

この例では、同じルールを有効にします。

```powershell
Enable-SafeLinksRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Enable-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/enable-safelinksrule) 」および「 [Disable-SafeLinksRule」を参照](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/disable-safelinksrule)してください。

#### PowerShell を使用して安全なリンクに関するルールの優先度を設定する

ルールに設定できる優先度の最高値値は 0 です。 設定できる最低値はルールの数に依存します。 たとえば、ルールが五つある場合、使用できる優先度の値は 0 から 4 です。 既存の一つのルールの優先度を変更すると、他のルールにも連鎖的な影響が起こりえます。 例として、5 つのカスタム ルール (優先度 0 ~ 4) があり、ルールの優先度を 2 に変更します。 優先度 2 の既存のルールは優先度 3 に変更され、優先度 3 のルールは優先度 4 に変更されます。

PowerShell で安全なリンクに関するルールの優先度を設定するには、次の構文を使用します。

```powershell
Set-SafeLinksRule -Identity "<RuleName>" -Priority <Number>
```

この例では、Marketing Department というルールの優先度を 2 に設定しています。 優先度が 2 以下の既存のルールはすべて 1 ずつ減少します (優先度の数値は 1 ずつ増やされます)。

```powershell
Set-SafeLinksRule -Identity "Marketing Department" -Priority 2
```

注:

新しく作成したルールの優先度を設定するには、代わりに *New-MalwareFilterRule* コマンドレットの **Priority** パラメーターを使用します。

構文とパラメーターの詳細については、「 [Set-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-safelinksrule)」を参照してください。

#### PowerShell を使用して安全なリンク ポリシーを削除する

PowerShell を使用して安全なリンク ポリシーを削除する場合、対応する安全なリンクルールは削除されません。

PowerShell で安全なリンク ポリシーを削除するには、次の構文を使用します。

```powershell
Remove-SafeLinksPolicy -Identity "<PolicyName>"
```

次の使用例は、Marketing Department という名前の安全なリンク ポリシーを削除します。

```powershell
Remove-SafeLinksPolicy -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-SafeLinksPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-safelinkspolicy)」を参照してください。

#### PowerShell を使用して安全なリンクルールを削除する

PowerShell を使用して安全なリンクルールを削除する場合、対応する安全なリンク ポリシーは削除されません。

PowerShell で安全なリンク規則を削除するには、次の構文を使用します。

```powershell
Remove-SafeLinksRule -Identity "<PolicyName>"
```

次の使用例は、Marketing Department という名前の安全なリンク ルールを削除します。

```powershell
Remove-SafeLinksRule -Identity "Marketing Department"
```

構文とパラメーターの詳細については、「 [Remove-SafeLinksRule](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/remove-safelinksrule)」を参照してください。

安全なリンクがメッセージをスキャンしていることを確認するには、Office 365 レポートで使用可能なMicrosoft Defenderをチェックします。 詳細については、「[Office 365の Defender のレポートを表示](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)する」と「[Microsoft Defender ポータルでエクスプローラーを使用する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。

### これらの手順が正常に機能したことをどうやって確認できますか？

安全なリンク ポリシーが正常に作成、変更、または削除されたことを確認するには、次のいずれかの手順を実行します。

- にある Microsoft Defender ポータルの https://security.microsoft.com/safelinksv2 ページで、ポリシーの一覧、その **ステータス** の値、および **優先度** の値を確認します。 詳細を表示するには、一覧からポリシーを選択し、ポップアップで詳細を表示します。
- [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で、&lt;Name&gt;をポリシーまたはルールの名前に置き換え、次のコマンドを実行して、Safe Links ポリシーの現在の構成とそれに対応するルールを確認します。

    ```powershell
    Get-SafeLinksPolicy -Identity "<Name>"; Get-SafeLinksRule -Identity "<Name>"
    ```
- URL `http://spamlink.contoso.com` を使用して、安全なリンク保護をテストします。 この URL は、スパム対策ソリューションをテストするための GTUBE テキスト文字列に似ています。 この URL は有害ではありませんが、安全なリンク保護応答をトリガーします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/scc-permissions"} -->
## Microsoft Defender for Office 365 および Microsoft Purview のロールとロール グループ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions
- Service: defender-office-365
- Article date: 2026-07-10
- Summary: 管理者は、Office 365と Microsoft Purview のMicrosoft Defenderの役割と役割グループについて学習できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

この記事では、Office 365 と Microsoft Purview のMicrosoft Defenderの既定のロールと役割グループの一覧を示します。

これらの製品のアクセス許可は、ロールベースのアクセス制御 (RBAC) に基づいています。 Microsoft Defender ポータルまたは Microsoft Purview ポータルにアクセスするには、グローバル管理者または 1 つ以上のロール グループのメンバーである必要があります。 RBAC は、Exchange Onlineで使用されるのと同じアクセス許可モデルですが、Exchange Onlineのロール グループは、Office 365 または Purview の Defender のロール グループとメンバーシップまたはアクセス許可を共有しません。

`ai.security.microsoft.com`の AI 用セキュリティ ダッシュボードは、対象となるテナントでも使用でき、Microsoft Defender、Microsoft Entra、Microsoft Purview からの AI 関連のリスクシグナルを統合したリアルタイムビューで提供します。

注:

Microsoft Defender統合ロールベースのアクセス制御 (統合 RBAC) は、別のアクセス許可モデルとしても使用できます。 また、Microsoft Defender for Office 365 プラン 2 の推奨されるアクセス許可モデルであり、2026 年 7 月から新しい Defender for Office 365 Plan 2 組織の既定です。 この RBAC モデルのアクセス許可は、この記事で説明するように Defender for Office 365 アクセス許可とは異なります。 詳細については、「[Microsoft Defender XDR のロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

**Email &コラボレーションDefender XDR RBAC をアクティブ化する場合、https://security.microsoft.com/emailandcollabpermissionsのアクセス許可ページは Defender ポータルで使用できなくなります。そのため、Defender 統合 RBAC をアクティブにする*前に*、ロールを構成またはインポートする必要があります。**

[Image: Microsoft Defender ポータルの [アクセス許可] ページのスクリーンショット。Microsoft Defender の統合 RBAC ロールと Email & Collaboration ロールが表示されています。]

アクセス許可の詳細については、次の記事を参照してください。

- [Microsoft Defender ポータルでの電子メールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)
- [Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)
- [Microsoft Purview ポータルのアクセス許可](https://learn.microsoft.com/ja-jp/purview/purview-portal)
- [Microsoft Purview ソリューションのアクセス許可](https://learn.microsoft.com/ja-jp/purview/purview-permissions)
- [Microsoft Purview ガバナンス ポータルでのアクセス許可](https://learn.microsoft.com/ja-jp/purview/roles-permissions)

### Office 365と Microsoft Purview のMicrosoft Defenderの役割グループ

このセクションの表に、Microsoft Defender ポータルと Microsoft Purview ポータルで使用できる既定の役割グループと、既定で役割グループに割り当てられているロールを示します。 Defender for Office 365または Microsoft Purview でタスクを実行するためのアクセス許可をユーザーに付与するには、適切な役割グループに追加します。

Defender for Office 365または Microsoft Purview でアクセス許可を管理すると、ユーザーは、それぞれのポータルで使用できるセキュリティとコンプライアンスとガバナンス機能にアクセスできます。 Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) などの他の機能にアクセス許可を付与するには、Exchange Onlineでアクセス許可を付与する必要があります。 詳細については、「[Exchange Online のアクセス許可](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo)」を参照してください。

注:

この記事の説明に従って [ **アクセス許可** ] タブを表示するには、管理者である必要があります。具体的には、 **ロール管理** ロールを割り当てる必要があり、そのロールは既定で **Organization Management** ロール グループと **Purview Administrators** ロール グループにのみ割り当てられます。 **ロール管理**ロールを使用すると、ロール グループを表示、作成、変更することもできます。

| 役割グループ | 説明 | 既定のロールが割り当てられている |
| --- | --- | --- |
| **AI 管理者** | [Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-administrator)でこのロールに一覧表示されている機能に加えて、このグループを使用して、データ セキュリティ態勢管理のプレビュー バージョンのAI 用データ セキュリティ態勢管理 (クラシック) と AI 関連のデータの読み取り専用アクセス許可をユーザーに割り当てます。 | AI 管理者 |
| **攻撃シミュレーター管理者** | この役割グループは使用しないでください。 Microsoft Entra IDで[攻撃シミュレーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attack-simulation-administrator)ロールを使用します。 | 攻撃シミュレーターの管理 |
| **攻撃シミュレーター ペイロード作成者** | この役割グループは使用しないでください。 Microsoft Entra IDで[攻撃ペイロード作成者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attack-payload-author)ロールを使用します。 | 攻撃シミュレーター ペイロード作成者 |
| **監査マネージャー** | 監査ログの設定を管理し、監査ログの検索、表示、エクスポートを行います。 | 監査ログ  閲覧専用の監査ログ |
| **監査用閲覧者** | 監査ログを検索、表示、エクスポートします。 | 閲覧専用の監査ログ |
| **請求管理者** | 課金機能を構成します。 | 課金管理者 |
| **コミュニケーション コンプライアンス** | すべてのコミュニケーション コンプライアンス ロール (管理者、アナリスト、調査担当者、ビューアー) にアクセス許可を提供します。 | ケース管理  コミュニケーション コンプライアンスの管理者  コミュニケーション コンプライアンスの分析  コミュニケーション コンプライアンス ケース管理  コミュニケーション コンプライアンスの調査  コミュニケーション コンプライアンス ビューアー  データ分類フィードバック プロバイダー  Data Connector 管理者  Purview Copilot ワークスペース共同作成者  スコープ マネージャー 閲覧専用ケース |
| **コミュニケーション コンプライアンス管理者** | ポリシーを作成/編集し、グローバル設定を定義できる通信コンプライアンスの管理者。 | コミュニケーション コンプライアンスの管理者  コミュニケーション コンプライアンス ケース管理  Data Connector 管理者  スコープ マネージャー |
| **コミュニケーション コンプライアンス アナリスト** | ポリシーの一致を調査し、メッセージ メタデータを表示し、修復アクションを実行できるコミュニケーション コンプライアンスのアナリスト。 | コミュニケーション コンプライアンスの分析  コミュニケーション コンプライアンス ケース管理  Purview Copilot ワークスペース共同作成者 |
| **コミュニケーション コンプライアンス調査担当者** | ポリシーの一致を調査し、メッセージ コンテンツを表示し、修復アクションを実行できるコミュニケーション コンプライアンスのアナリスト。 | ケース管理  コミュニケーション コンプライアンスの分析  コミュニケーション コンプライアンス ケース管理  コミュニケーション コンプライアンスの調査  データ分類フィードバック プロバイダー  Purview Copilot ワークスペース共同作成者  閲覧専用ケース |
| **コミュニケーション コンプライアンス ビューアー** | 使用可能なレポートとウィジェットにアクセスできる通信コンプライアンスのビューアー。 | コミュニケーション コンプライアンス ケース管理  コミュニケーション コンプライアンス ビューアー |
| **コンプライアンス管理者**¹ | メンバーは、デバイスの管理、データ損失防止、レポート、および保持の設定を管理できます。 | 管理ユニット拡張機能マネージャー  ケース管理  コミュニケーション コンプライアンスの管理者  コミュニケーション コンプライアンス ケース管理  コンプライアンス管理者  コンプライアンス マネージャー管理  コンプライアンス検索  資格情報閲覧者  資格情報書き込みツール  データ分類フィードバック プロバイダー  データ分類フィードバック レビュー担当者  Data Connector 管理者  データ調査管理  データ マップ リーダー  データ セキュリティ調査の管理  デバイスの管理  処分管理  DLP コンプライアンス管理  保留  IB コンプライアンス管理  情報保護管理者  Information Protection アナリスト  情報保護リーダー  インサイダー リスク管理管理者  分析情報閲覧者  通知の管理  組織の構成  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  RecordManagement  保存管理  スキャンリーダー  スキャン ライター  スコープ マネージャー ソース リーダー  ソース ライター  閲覧専用の監査ログ  閲覧専用ケース  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理  "View-Only Recipients/表示専用受信者"  閲覧専用レコード管理  閲覧限定の保持の管理 |
| **コンプライアンス データ管理者** | メンバーは、デバイス管理、データ保護、データ損失防止、レポート、および保存の設定を管理できます。 | コンプライアンス管理者  コンプライアンス マネージャー管理  コンプライアンス検索  デバイスの管理  処分管理  DLP コンプライアンス管理  IB コンプライアンス管理  情報保護管理者  Information Protection アナリスト  情報保護リーダー  通知の管理  組織の構成  Purview Copilot ワークスペース共同作成者  RecordManagement  保存管理  スコープ マネージャー 秘密度ラベル管理者  閲覧専用の監査ログ  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理  "View-Only Recipients/表示専用受信者"  閲覧専用レコード管理  閲覧限定の保持の管理 |
| **コンプライアンス マネージャー管理者** | テンプレートの作成と変更を管理します。 | コンプライアンス マネージャー管理  コンプライアンス マネージャーの評価  コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  Data Connector 管理者 |
| **Compliance Manager 評価者** | 評価を作成し、改善アクションを実装し、改善アクションのテスト状態を更新します。 | コンプライアンス マネージャーの評価  コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  Data Connector 管理者 |
| **コンプライアンス マネージャー投稿者** | 評価を作成し、改善アクションを実装する作業を実行します。 | コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  Data Connector 管理者 |
| **Compliance Manager 閲覧者** | 管理者機能を除くすべてのコンプライアンス マネージャー コンテンツを表示します。 | Compliance Manager 閲覧者 |
| **コンテンツ エクスプローラー コンテンツ ビューアー** | コンテンツ エクスプローラーでファイルの内容を表示し、プロンプトと応答を AI 用データ セキュリティ態勢管理 (クラシック) とプレビュー バージョンのデータ セキュリティ態勢管理で表示します。 | データ分類コンテンツ ビューアー |
| **コンテンツ エクスプローラー リスト ビューアー** | コンテンツ エクスプローラーのすべての項目をリスト形式でのみ表示します。 | データ分類リスト ビューアー |
| **データカタログ キュレーター** | カタログ データ オブジェクトに対して作成、読み取り、変更、削除の各アクションを実行し、オブジェクト間のリレーションシップを確立します。 | データ マップ リーダー  データ マップ ライター |
| **Data Estate Insights 管理者** | プラットフォームとプロバイダー間のすべての分析情報レポートへの管理者アクセスを提供します。 | データ マップ リーダー  分析情報閲覧者  Insights ライター |
| **Data Estate Insights 閲覧者** | プラットフォームとプロバイダー間のすべての分析情報レポートへの読み取り専用アクセスを提供します。 | データ マップ リーダー  分析情報閲覧者 |
| **データ ガバナンス** | Microsoft Purview 内のデータ ガバナンス ロールへのアクセスを許可します。 | データ ガバナンス管理者 |
| **データ調査員** | メールボックス、SharePoint サイト、OneDrive の場所で検索を実行します。 | コミュニケーション  コンプライアンス検索  カストディアン  データ調査管理  エクスポート  プレビュー  レビュー  RMS の暗号化解除  検索と削除 |
| **Data Security AI 管理者** | このグループを使って、データ損失防止ポリシーの編集機能やデータセキュリティポスチャーマネジメントにおけるAIコンテンツの閲覧を割り当ててください。 アクセスの詳細については、ロールの説明を確認します。 | データ セキュリティ AI 管理者 |
| **データ セキュリティ AI のコンテンツ ビューアー** | このグループを使用して、AI 用データ セキュリティ態勢管理 (クラシック) とプレビュー バージョンのデータ セキュリティ態勢管理内の AI アプリケーション操作で拡張プロンプトと応答の詳細を表示するアクセス許可をユーザーに付与します。 | データ セキュリティ AI コンテンツ ビューアー |
| **データ セキュリティ AI ビューアー** | このグループを使用して、AI 用データ セキュリティ態勢管理 (クラシック) とデータ セキュリティ態勢管理のプレビュー バージョンの読み取り専用アクセス許可をユーザーに割り当てます。 | データ セキュリティ AI ビューアー |
| **データ セキュリティ DLP トリアージ エージェント** | データ損失防止アラートのトリアージと修復を行う非対話型エージェント ユーザー専用です。 | データ分類コンテンツのダウンロード  データ分類コンテンツ ビューアー  Information Protection アナリスト  Purview コンテンツ アナリスト  Purview Copilot ワークスペース共同作成者 |
| **データ セキュリティ DSPM 態勢エージェント** | Posture Management 管理者が指定したスコープに基づいてデータを検索および分類するための、非対話型エージェント ユーザー専用です。 | Purview コンテンツ アナリスト  Purview Copilot ワークスペース共同作成者 |
| **データ セキュリティ調査管理者** | すべての調査、プロセス、設定を作成および管理できるデータ セキュリティ調査の管理者。 | データ セキュリティ調査の管理  データ セキュリティ調査アナリスト  データ セキュリティ調査調査官  データ セキュリティ調査レビュー担当者 |
| **データ セキュリティ調査調査官** | 割り当てられた調査、プロセス、設定を作成および管理できるデータ セキュリティ調査の調査担当者。 | データ セキュリティ調査アナリスト  データ セキュリティ調査調査官  データ セキュリティ調査レビュー担当者 |
| **データ セキュリティ調査レビュー担当者** | 割り当てられたすべての調査を作成および管理できるデータ セキュリティ調査のレビュー担当者。 | データ セキュリティ調査レビュー担当者 |
| **データ セキュリティ IRM トリアージ エージェント** | インサイダー リスク管理アラートのトリアージと修正を行う非対話型エージェント ユーザー専用です。 | インサイダー リスク管理の分析  内部関係者リスク管理調査  Purview Copilot ワークスペース共同作成者 |
| **データ セキュリティ管理** | すべてのデータ セキュリティ態勢管理分析情報を表示し、Security Copilot (AI のセキュリティ ダッシュボード内を含む) を使用して、AI リスクに優先順位を付けて調査し、カスタマイズされた修復候補を表示し、Microsoft Purview データ セキュリティ ソリューション (データ損失防止、Information Protection、インサイダー リスク管理) を管理します。 | ケース管理  カストディアン  データ分類コンテンツのダウンロード  データ分類コンテンツ ビューアー  データ分類リスト ビューアー  Data Connector 管理者  データ マップ リーダー  データ セキュリティ調査の共同作成者  データ セキュリティ ビューアー  情報保護管理者  Information Protection アナリスト  情報保護調査員  情報保護リーダー  インサイダー リスク管理管理者  インサイダー リスク管理の分析  インサイダー リスク管理の承認  インサイダー リスク管理監査  インサイダー リスク管理グラフ閲覧者  内部関係者リスク管理調査  インサイダー リスク管理レポート管理者  インサイダー リスク管理セッション  分析情報閲覧者  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  Purview 評価管理者  レビュー  スキャンリーダー  ソース リーダー  閲覧専用ケース |
| **データ セキュリティ ビューアー** | データセキュリティ・ポスチャー・マネジメント(DSPM)ダッシュボードのインサイトおよびAIのセキュリティダッシュボードへの読み取り専用アクセス。これにはAIリスクスコアカードやAIインベントリ(Microsoft Copilot、Copilot Studioエージェント、Microsoft Foundryアプリケーションおよびエージェント、サードパーティモデルやエージェント)が含まれます。 メンバーは、アンマネージド AI エージェントとシャドウ AI エージェントを表示し、Security Copilotを使用して詳細情報を表示できます。 | データ セキュリティ ビューアー |
| **データ ソース管理者** | データ ソースとデータ スキャンを管理します。 | 資格情報閲覧者  資格情報書き込みツール  スキャンリーダー  スキャン ライター  ソース リーダー  ソース ライター |
| **電子情報開示マネージャー** | メンバーは、メールボックス、SharePoint サイト、OneDrive の場所に対して検索と保留を実行できます。 メンバーは、電子情報開示ケースの作成と管理、ケースへのメンバーの追加と削除、ケースに関連付けられているコンテンツ検索の作成と編集、電子情報開示 (Premium) のケース データへのアクセスを行うこともできます。  電子情報開示管理者は電子情報開示マネージャー役割グループのメンバーで、追加のアクセス許可が割り当てられています。 電子情報開示マネージャーが実行できるタスクに加えて、電子情報開示管理者は次のことができます。<br>- 組織内のすべての電子情報開示ケースの表示。<br>- 自分自身をケースのメンバーとして追加した後、eDiscovery ケースを管理します。<br><br> 電子情報開示マネージャーと電子情報開示管理者の主な違いは、電子情報開示管理者が Microsoft Purview ポータルの **電子情報開示ケース** ページに一覧表示されているすべてのケースにアクセスできることです。 電子情報開示マネージャーは、作成したケースまたはメンバーであるケースにのみアクセスできます。 ユーザーを電子情報開示管理者にする方法の詳細については、「 [Microsoft Purview ポータルで電子情報開示アクセス許可を割り当てる](https://learn.microsoft.com/ja-jp/purview/ediscovery-assign-permissions)」を参照してください。 | ケース管理  コミュニケーション  コンプライアンス検索  カストディアン  エクスポート  保留  レビュー セット タグの管理  プレビュー  レビュー  RMS の暗号化解除 |
| **Exact Data Match アップロード管理者** | Exact Data Match 用のデータをアップロードしてください。 | 完全一致データのアップロード管理 |
| **グローバル リーダー** | メンバーは、レポート、アラートへの読み取り専用アクセス権を持ち、すべての構成と設定を表示できます。  グローバル リーダーとセキュリティ リーダーの主な違いは、グローバル リーダーが **構成と設定**にアクセスできることです。 | Compliance Manager 閲覧者  セキュリティ リーダー  秘密度ラベル閲覧者  サービス保証ビュー  閲覧専用の監査ログ  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理  "View-Only Recipients/表示専用受信者"  閲覧専用レコード管理  閲覧限定の保持の管理 |
| **情報保護** | 秘密度ラベルとそのポリシー、DLP、すべての分類子の種類、アクティビティとコンテンツ エクスプローラー、およびすべての関連レポートを含むすべての情報保護機能を完全に制御します。 | データ分類コンテンツのダウンロード  データ分類コンテンツ ビューアー  データ分類リスト ビューアー  データ マップ リーダー  情報保護管理者  Information Protection アナリスト  情報保護調査員  情報保護リーダー  分析情報閲覧者  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  Purview 評価管理者  スキャンリーダー  ソース リーダー |
| **Information Protection ABAC 属性割り当て管理者²** | ユーザーやサービスプリンシパルなど、サポート対象のM365 Info Protect属性を割り当てたり削除したりします。 | 情報保護 ABAC 属性割り当て管理者 Information Protection ABAC属性定義リーダー |
| **Information Protection ABAC 属性割り当て閲覧者**² | サポートされているオブジェクトのM365 Info Protect属性を読んでください。 | Information Protection ABAC属性割り当てリーダー |
| **Information Protection ABAC 属性定義管理者²** | サポート対象オブジェクトに割り当てられる有効なM365 Info Protect属性セットを定義してください。 これらの属性を有効化・無効化します。 | 情報保護 ABAC 属性定義管理者 |
| **Information Protection ABAC 属性定義リーダー²** | M365 Info Protect 属性の定義を読んでください。 | Information Protection ABAC属性定義リーダー |
| **Information Protection ABAC ポリシー管理者**² | M365 ABAC必須アクセス制御の判定を制御するために、M365 Info Protect ABACポリシーおよびルールを定義します。 これらのポリシーやルールを作成、閲覧、編集、削除、有効化、無効化してください。 | 情報保護 ABAC ポリシー管理者 Information Protection ABAC属性定義リーダー |
| **Information Protection ABAC ポリシーリーダーズ**² | M365 Info Protect ABACのポリシーとルールをご覧ください。 | 情報保護 ABAC ポリシー閲覧者 |
| **情報保護管理者** | DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての分類子の種類を作成、編集、削除します。 自動ラベル付けポリシーのエンドポイント DLP 設定とシミュレーション モードを管理します。 | データ マップ リーダー  情報保護管理者  分析情報閲覧者  Purview Copilot ワークスペース共同作成者  Purview 評価管理者  スキャンリーダー  ソース リーダー |
| **Information Protection アナリスト** | DLP アラートとアクティビティ エクスプローラーにアクセスして管理します。 DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての種類の分類子への閲覧専用アクセス。 | データ分類リスト ビューアー  データ マップ リーダー  Information Protection アナリスト  分析情報閲覧者  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  Purview 評価管理者 |
| **Information Protection 調査担当者** | DLP アラート、アクティビティ エクスプローラー、コンテンツ エクスプローラーにアクセスして管理します。 DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての種類の分類子への閲覧専用アクセス。 | データ分類コンテンツのダウンロード  データ分類コンテンツ ビューアー  データ分類リスト ビューアー  データ マップ リーダー  Information Protection アナリスト  情報保護調査員  分析情報閲覧者  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  Purview 評価管理者  スキャンリーダー  ソース リーダー |
| **情報保護リーダー** | DLP ポリシーと秘密度ラベルとそのポリシーに関するレポートへの表示専用アクセス。 | 情報保護リーダー |
| **インサイダー リスクの管理** | この役割グループを使用して、単一グループで組織のインサイダー リスク管理を管理します。 指定された管理者、アナリスト、および調査担当者のすべてのユーザー アカウントを追加して、インサイダー リスク管理権限を 1 つのグループに構成できます。 この役割グループには、すべてのインサイダー リスク管理権限の役割が含まれています。 この役割グループは、インサイダー リスク管理を迅速に開始する最も簡単な方法であり、個別のユーザー グループに対して個別のアクセス許可を定義する必要がない組織に適しています。 | ケース管理  カストディアン  Data Connector 管理者  データ セキュリティ調査の共同作成者  インサイダー リスク管理管理者  インサイダー リスク管理の分析  インサイダー リスク管理の承認  インサイダー リスク管理監査  インサイダー リスク管理グラフ閲覧者  内部関係者リスク管理調査  インサイダー リスク管理レポート管理者  インサイダー リスク管理セッション  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  レビュー  閲覧専用ケース |
| **Insider Risk Management 管理者** | この役割グループを使用して、最初にインサイダー リスク管理を構成し、後でインサイダー リスク管理者を定義されたグループに分離します。 この役割グループのユーザーは、インサイダー リスク管理ポリシー、グローバル設定、および役割グループの割り当てを作成、読み取り、更新、および削除できます。 | ケース管理  Data Connector 管理者  インサイダー リスク管理管理者  Purview Copilot ワークスペース共同作成者  閲覧専用ケース |
| **インサイダー リスク管理アナリスト** | このグループを使用して、インサイダー リスク ケース アナリストとして機能するユーザーにアクセス許可を割り当てます。 この役割グループのユーザーは、すべてのインサイダー リスク管理アラート、ケース、および通知テンプレートにアクセスできます。 インサイダー リスク コンテンツ エクスプローラーにアクセスすることはできません。 | ケース管理  インサイダー リスク管理の分析  インサイダー リスク管理グラフ閲覧者  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  閲覧専用ケース |
| **インサイダー リスク管理の承認者** | 内部承認用のみ。 | インサイダー リスク管理の承認  Purview Copilot ワークスペース共同作成者 |
| **インサイダーリスク管理監査人** | このグループを使用して、インサイダー リスク管理アクティビティを監査するユーザーにアクセス許可を割り当てます。 この役割グループのユーザーは、インサイダー リスク監査ログにアクセスできます。 | インサイダー リスク管理監査  Purview Copilot ワークスペース共同作成者 |
| **インサイダー リスク管理調査担当者** | このグループを使用して、インサイダー リスク データ調査員として機能するユーザーにアクセス許可を割り当てます。 この役割グループのユーザーは、すべてのケースについて、インサイダー リスク管理アラート、ケース、通知テンプレート、およびコンテンツ エクスプローラーにアクセスできます。 | ケース管理  カストディアン  データ セキュリティ調査の共同作成者  インサイダー リスク管理グラフ閲覧者  内部関係者リスク管理調査  Purview エージェント分析  Purview エージェントのデプロイ  Purview Copilot ワークスペース共同作成者  レビュー  閲覧専用ケース |
| **インサイダー リスク管理セッションの承認者** | 内部承認用のみ。 | インサイダー リスク管理セッション |
| **IRM 貢献者** | この役割グループは表示されますが、バックグラウンド サービスでのみ使用されます。 | Insider Risk Management の永続的な貢献  インサイダー リスク管理の一時共同作成 |
| **ナレッジ管理者** | 知識の構成、学習、トレーニングの割り当て、その他のインテリジェントな機能。 | ナレッジ管理者 |
| **メールフロー管理者** | メンバーは、Defender ポータルでメール フローの分析情報とレポートを監視および表示できます。 グローバル管理者はこのグループに通常のユーザーを追加できますが、ユーザーが Exchange 管理 グループのメンバーでない場合、ユーザーは Exchange 管理者関連のタスクにアクセスできません。 | Exchange 管理者  閲覧専用の受信者 |
| **組織の管理**¹ | メンバーは、これらのポータルの機能にアクセスするためのアクセス許可を制御したり、デバイス管理、データ損失防止、レポート、および保存の設定を管理することもできます。  グローバル管理者ではないユーザーは、Microsoft 365 (旧称 Mobile デバイス管理 または MDM) の基本的なモビリティとセキュリティによって管理されているデバイスを表示してアクションを実行するには、Exchange 管理者である必要があります。  グローバル管理者はこの役割グループのメンバーとして自動的に追加されますが、[セキュリティ & コンプライアンス PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-rolegroupmember) の [Get-RoleGroupMember](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/get-rolegroupmember) コマンドレットの出力には表示されません。 **重要**: Microsoft は、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。 | 管理ユニット拡張機能マネージャー  監査ログ  ケース管理  コミュニケーション コンプライアンスの管理者  コミュニケーション コンプライアンス ケース管理  コンプライアンス管理者  コンプライアンス マネージャー管理  コンプライアンス検索  Data Connector 管理者  データ セキュリティ調査の管理  データ セキュリティ調査の共同作成者  デバイスの管理  DLP コンプライアンス管理  保留  IB コンプライアンス管理  インサイダー リスク管理管理者  ライセンス使用状況閲覧者  通知の管理  組織の構成  優先クリーンアップ管理者  優先度クリーンアップ ビューアー  Purview 使用量管理  Purview Copilot ワークスペース共同作成者  隔離  RecordManagement  保存管理  ロール管理  スコープ マネージャー 検索と削除  セキュリティ管理者  セキュリティ リーダー  秘密度ラベル管理者  秘密度ラベル閲覧者  サービス保証ビュー  タグの投稿者  タグ マネージャー  タグ リーダー  閲覧専用の監査ログ  閲覧専用ケース  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理  "View-Only Recipients/表示専用受信者"  閲覧専用レコード管理  閲覧限定の保持の管理 |
| **プライバシー管理** | Microsoft Purview ポータルでプライバシー管理ソリューションのアクセス制御を管理します。 | ケース管理  コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  データ分類コンテンツ ビューアー  データ分類リスト ビューアー  データ マップ リーダー  エクスポート  分析情報閲覧者  レビュー セット タグの管理  プレビュー  プライバシー管理者  プライバシー管理の分析  プライバシー管理の調査  プライバシー管理の永続的な共同作成  プライバシー管理の一時共同作成  プライバシー管理ビューアー  レビュー  ソース リーダー  サブジェクト権利要求の管理  閲覧専用ケース |
| **プライバシー管理管理者** | ポリシーを作成/編集し、グローバル設定を定義できるプライバシー管理ソリューションの管理者。 | ケース管理  コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  データ マップ リーダー  エクスポート  分析情報閲覧者  レビュー セット タグの管理  プレビュー  プライバシー管理者  レビュー  ソース リーダー  閲覧専用ケース |
| **プライバシー管理アナリスト** | ポリシーの一致を調査し、メッセージメタデータを表示し、修復アクションを実行できるプライバシー管理ソリューションのアナリスト。 | ケース管理  Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  データ分類リスト ビューアー  データ マップ リーダー  エクスポート  分析情報閲覧者  レビュー セット タグの管理  プレビュー  プライバシー管理の分析  レビュー  閲覧専用ケース |
| **プライバシー管理の投稿者** | プライバシー管理ケースの共同作成者アクセスを管理します。 | Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  データ マップ リーダー  エクスポート  レビュー セット タグの管理  プレビュー  プライバシー管理の永続的な共同作成  プライバシー管理の一時共同作成  レビュー |
| **プライバシー管理調査員** | ポリシーの一致を調査し、メッセージ コンテンツを表示し、修復アクションを実行できるプライバシー管理ソリューションの調査担当者。 | ケース管理  Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  データ分類コンテンツ ビューアー  データ分類リスト ビューアー  データ マップ リーダー  エクスポート  分析情報閲覧者  レビュー セット タグの管理  プレビュー  プライバシー管理の調査  レビュー  閲覧専用ケース |
| **プライバシー管理閲覧者** | 使用可能なダッシュボードとウィジェットにアクセスできるプライバシー管理ソリューションのビューアー。 | Compliance Manager 閲覧者  データ分類リスト ビューアー  データ マップ リーダー  エクスポート  分析情報閲覧者  プレビュー  プライバシー管理ビューアー  レビュー |
| **Purview 管理者** | ドメインを作成、編集、削除し、ロールの割り当てを実行します。 | 管理ユニット拡張機能マネージャー  Purview Domain Manager ロール管理 |
| **Purview エージェント管理** | Purview 内で AI エージェントを有効、セットアップ、管理するには | Purview エージェントのデプロイ  Purview コンテンツ アナリスト |
| **Purview 使用量管理** | Purview の従量課金レポートへのアクセス権を割り当てます。 | Purview 使用量管理者 |
| **検疫管理者** | メンバーは、すべての検疫アクションにアクセスできます。 詳細については、「[検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。 | 隔離 |
| **レコード管理** | メンバーは、保持ラベルや廃棄レビューなど、レコード管理のすべての側面を構成できます。 | 処分管理  RecordManagement  保存管理  スコープ マネージャー |
| **レビュー担当者** | メンバーは、 [電子情報開示 (Premium)](https://learn.microsoft.com/ja-jp/purview/ediscovery-overview) ケースでレビュー セットにアクセスできます。 この役割グループのメンバーは、Microsoft Purview ポータルの **電子情報開示 &gt; 詳細** ページで、メンバーであるケースの一覧を表示して開くことができます。 ユーザーが電子情報開示 (Premium) ケースにアクセスした後、[ **レビュー セット** ] を選択してケース データにアクセスできます。 このロールでは、ケースに関連付けられているコレクション検索の結果をプレビューしたり、他の検索タスクやケース管理タスクを実行したりすることはできません。 この役割グループのメンバーは、レビュー セット内のデータにのみアクセスできます。 | レビュー |
| **セキュリティ管理者** | メンバーは、Identity Protection Center、Privileged Identity Management、Microsoft 365 Service Health の監視、Defender およびコンプライアンス ポータルの多くのセキュリティ機能にアクセスできます。  既定では、この役割グループにメンバーが含まれていないように見える場合があります。 ただし、Microsoft Entra IDのセキュリティ管理者ロールはこの役割グループに割り当てられます。 そのため、この役割グループは、セキュリティ管理者ロールの機能とメンバーシップをMicrosoft Entra IDから継承します。  アクセス許可を一元的に管理するには、Microsoft Entra 管理センターでグループ メンバーを追加および削除します。 詳細については、「[Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。 これらのポータル (メンバーシップまたはロール) でこの役割グループを編集した場合、それらの変更はセキュリティとコンプライアンスの領域にのみ適用され、他のサービスには適用されません。  この役割グループには、セキュリティ閲覧者ロールのすべての読み取り専用アクセス許可と、同じサービスに対する多くの追加の管理アクセス許可が含まれています。Azure Information Protection、Identity Protection Center、Privileged Identity Management、Microsoft 365 Service Health の監視、Defender とコンプライアンスポータル。 | 監査ログ  コンプライアンス マネージャー管理  データ セキュリティ調査の共同作成者  デバイスの管理  DLP コンプライアンス管理  IB コンプライアンス管理  通知の管理  Purview Copilot ワークスペース共同作成者  隔離  セキュリティ管理者  秘密度ラベル管理者  タグの投稿者  タグ マネージャー  タグ リーダー  閲覧専用の監査ログ  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理 |
| **セキュリティ オペレーター** | メンバーは、セキュリティ アラートを管理したり、セキュリティ機能のレポートや設定を表示したりできます。 | コンプライアンス検索  データ セキュリティ調査の共同作成者  通知の管理  Purview Copilot ワークスペース共同作成者  セキュリティ リーダー  タグの投稿者  タグ リーダー  テナント許可/ブロック リスト マネージャー  閲覧専用の監査ログ  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理 |
| **セキュリティ リーダー** | メンバーは、Identity Protection Center、Privileged Identity Management、Microsoft 365 Service Health の監視、Defender およびコンプライアンス ポータルの多くのセキュリティ機能への読み取り専用アクセス権を持ちます。  既定では、この役割グループにメンバーが含まれていないように見える場合があります。 ただし、Microsoft Entra IDのセキュリティ閲覧者ロールはこの役割グループに割り当てられます。 そのため、この役割グループは、セキュリティ閲覧者ロールの機能とメンバーシップをMicrosoft Entra IDから継承します。  アクセス許可を一元的に管理するには、Microsoft Entra 管理センターでグループ メンバーを追加および削除します。 詳細については、「[Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。 ポータル (メンバーシップまたはロール) でこの役割グループを編集する場合、これらの変更はセキュリティとコンプライアンスの領域にのみ適用され、他のサービスには適用されません。 | Compliance Manager 閲覧者  セキュリティ リーダー  秘密度ラベル閲覧者  タグ リーダー  閲覧専用デバイス管理  閲覧専用の DLP コンプライアンス管理  閲覧専用 IB コンプライアンス管理  閲覧限定のアラートの管理 |
| **サービス アシュアランス ユーザー** | メンバーは、Microsoft Purview ポータルの [サービス アシュアランス] セクションにアクセスできます。 サービス アシュアランスでは、Microsoft 365 に格納されるお客様のデータに対する Microsoft のセキュリティの取り扱いが記載されたレポートやドキュメントが提供されています。 また、Microsoft 365 に関する独立した Microsoft 以外の監査レポートも提供します。 詳細については、 [Microsoft Purview ポータルのサービス保証に関するページを](https://learn.microsoft.com/ja-jp/purview/service-assurance)参照してください。 | サービス保証ビュー |
| **サブジェクト権限要求管理者** | サブジェクト権限要求を作成します。 | ケース管理  コンプライアンス マネージャーの投稿  Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  エクスポート  レビュー セット タグの管理  プレビュー  レビュー  サブジェクト権利要求の管理  閲覧専用ケース |
| **サブジェクト権利要求の承認者** | データ主体の権利要求を承認できる承認者。 | Compliance Manager 閲覧者  コンプライアンス検索  カストディアン  エクスポート  レビュー セット タグの管理  プレビュー  レビュー  サブジェクト権利要求の承認者 |
| **監督レビュー** | メンバーは、組織で確認の対象となる通信を定義するポリシーを作成および管理できます。 詳細については、「[organizationの通信コンプライアンス ポリシーを構成する](https://learn.microsoft.com/ja-jp/purview/communication-compliance-configure)」を参照してください。 | 監督レビュー管理者 |

注:

¹ この役割グループは、監査ログを検索したり、DLP や Defender for Office 365 レポートなどの Exchange データを含む可能性のあるレポートを使用するために必要なアクセス許可をメンバーに割り当てません。 監査ログを検索したり、すべてのレポートを表示したりするには、ユーザーにExchange Onlineでアクセス許可を割り当てる必要があります。 監査ログの検索に使用される基になるコマンドレットがExchange Onlineコマンドレットであるため、このアクションが必要です。 グローバル管理者は、監査ログを検索し、Exchange Onlineの組織管理役割グループのメンバーとして自動的に追加されるため、すべてのレポートを表示できます。 詳細については、「 [Microsoft Purview ポータルで監査ログを検索する](https://learn.microsoft.com/ja-jp/purview/audit-log-search)」を参照してください。

注:

² この役割または役割グループはプレビュー段階です。 商用Microsoft 365テナントでは確認できるかもしれませんが、サポートされておらず、M365 ABACプライベートプレビュー以外では運用上の影響はありません。 現時点では、サポートはMicrosoftの米国政府クラウド環境(GCC HighおよびDoD、[Microsoft 365およびMicrosoft Copilotの「Understanding Microsoft U.S. U.s Government Cloud environments](https://learn.microsoft.com/ja-jp/microsoft-365/copilot/gov-overview)」を参照)のみが計画されています。

### Office 365と Microsoft Purview のMicrosoft Defenderでのロール

このセクションの表には、使用可能なロールと、既定で割り当てられているロール グループが一覧表示されます。

既定で組織管理役割グループに割り当てられないロールは、 でマークされます ^\*^

| 役割 | 説明 | 既定の役割グループの割り当て |
| --- | --- | --- |
| **管理 ユニット拡張マネージャー** | AUE を使用するためのアクセス許可を割り当てます。 | コンプライアンス管理者  組織の管理  Purview 管理者 |
| ^\*^**AI 管理者** | [Microsoft Entra組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-administrator)でこのロールに記載されている機能に加えて、このロールは、AI 用データ セキュリティ態勢管理 (クラシック) のすべてのページへの読み取り専用アクセスと、データ セキュリティ態勢管理のプレビュー バージョンの AI 関連データへの読み取り専用アクセスに使用します。 このロールは、AI 操作のプロンプトと応答を読み取るアクセス権を持っていません。 | AI 管理者 |
| ^\*^**攻撃シミュレーターの管理** | このロールは使用しないでください。 Microsoft Entra IDで[攻撃シミュレーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attack-simulation-administrator)ロールを使用します。 | 攻撃シミュレーター管理者 |
| ^\*^**攻撃シミュレーター ペイロード作成者** | ポータルではこのロールを使用しないでください。 Microsoft Entra IDで対応するロールを使用します。 | 攻撃シミュレーター ペイロード作成者 |
| **監査ログ** | organizationの監査を有効にして構成し、organizationの監査レポートを表示してから、これらのレポートをファイルにエクスポートします。 | 監査マネージャー  組織の管理  セキュリティ管理者 |
| ^\*^**課金管理** | 選択した機能の課金管理者を許可します。 | 課金管理者 |
| **ケース管理** | 電子情報開示ケースへのアクセスを作成、編集、削除、制御します。 | 通信コンプライアンス  コミュニケーション コンプライアンス調査担当者  コンプライアンス管理者  データ セキュリティ管理  eDiscovery マネージャー  インサイダー リスクの管理  Insider Risk Management 管理者  インサイダー リスク管理アナリスト。  インサイダー リスク管理調査担当者。  組織の管理  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理調査員  データ主体の権利要求管理者 |
| ^\*^**通信** | 電子情報開示 (Premium) ケースで識別されたカストディアンとのすべての通信を管理します。 保留通知の作成、リマインダーの保持、管理へのエスカレーション。 ホールド通知に対するカストディアンの確認状況を追跡し、カストディアンとして特定された各ケースで、各カストディアンがそのケースのやり取りを追跡するために使用するカストディアン ポータルへのアクセスを管理します。 | データ調査員  eDiscovery マネージャー |
| **コミュニケーション コンプライアンス管理者** | コミュニケーション コンプライアンス機能のポリシーを管理するために使用されます。 | 通信コンプライアンス  コミュニケーション コンプライアンス管理者  コンプライアンス管理者  組織の管理 |
| ^\*^**コミュニケーション コンプライアンス分析** | コミュニケーション コンプライアンス機能のメッセージ違反の調査、修復を実行するために使用されます。 メッセージ メタデータのみを表示できます。 | 通信コンプライアンス  コミュニケーション コンプライアンス アナリスト  コミュニケーション コンプライアンス調査担当者 |
| **コミュニケーション コンプライアンス ケース管理** | コミュニケーション コンプライアンス ケースにアクセスするために使用されます。 | 通信コンプライアンス  コミュニケーション コンプライアンス管理者  コミュニケーション コンプライアンス アナリスト  コミュニケーション コンプライアンス調査担当者  コミュニケーション コンプライアンス ビューアー  コンプライアンス管理者  組織の管理 |
| ^\*^**コミュニケーション コンプライアンスの調査** | コミュニケーション コンプライアンス機能の調査、修復、およびメッセージ違反の確認に使用されます。 メッセージ メタデータとメッセージを表示できます。 | 通信コンプライアンス  コミュニケーション コンプライアンス調査担当者 |
| ^\*^**コミュニケーション コンプライアンス ビューアー** | コミュニケーション コンプライアンス機能のレポートとウィジェットにアクセスするために使用されます。 | 通信コンプライアンス  コミュニケーション コンプライアンス閲覧者 |
| **コンプライアンス管理者** | コンプライアンス機能の設定とレポートを表示および編集します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理 |
| **コンプライアンス マネージャー管理** | テンプレートの作成と変更を管理します。 | コンプライアンス管理者  コンプライアンス データ管理者  コンプライアンス マネージャー管理者  組織の管理  セキュリティ管理者 |
| ^\*^**コンプライアンス マネージャーの評価** | 評価を作成し、改善アクションを実装し、改善アクションのテスト状態を更新します。 | コンプライアンス マネージャー管理者  Compliance Manager 評価者 |
| ^\*^**コンプライアンス マネージャーの貢献** | 評価を作成し、改善アクションを実装する作業を実行します。 | コンプライアンス マネージャー管理者  Compliance Manager 評価者  コンプライアンス マネージャー投稿者  プライバシー管理  プライバシー管理管理者  データ主体の権利要求管理者 |
| ^\*^**Compliance Manager 閲覧者** | 管理者機能を除くすべてのコンプライアンス マネージャー コンテンツを表示します。 | コンプライアンス マネージャー管理者  Compliance Manager 評価者  コンプライアンス マネージャー投稿者  Compliance Manager 閲覧者  グローバル リーダー  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  プライバシー管理閲覧者  セキュリティ リーダー  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| **コンプライアンス検索** | メールボックス間で検索を実行し、結果の見積もりを取得します。 | コンプライアンス管理者  コンプライアンス データ管理者  データ調査員  eDiscovery マネージャー  組織の管理  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  セキュリティ オペレーター  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| ^\*^**資格情報リーダー** | テナント内に作成されたさまざまな資格情報を読み取ります。 | コンプライアンス管理者  データ ソース管理者 |
| ^\*^**資格情報書き込みツール** | 資格情報を作成および編集します。 | コンプライアンス管理者  データ ソース管理者 |
| ^\*^**カストディアン** | 電子情報開示 (Premium) ケースのカストディアンを特定して管理し、Microsoft Entra IDやその他のソースの情報を使用して、カストディアンに関連付けられているデータ ソースを検索します。 メールボックス、SharePoint サイト、Teams などの他のデータ ソースを、ケースのカストディアンに関連付けます。 訴訟案件に関連してコンテンツを保全するために、カストディアンに関連付けられたデータ ソースにリーガル ホールドを設定します。 | データ調査員  データ セキュリティ管理  eDiscovery マネージャー  インサイダー リスクの管理  インサイダー リスク管理調査担当者。  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| ^\*^**データ分類コンテンツのダウンロード** | エンドポイント DLP 設定から証拠の収集を有効にすると、管理者はアクティビティ エクスプローラーと DLP アラートからエンドポイント関連の証拠ファイルをダウンロードできます。 | データ セキュリティ DLP トリアージ エージェント  データ セキュリティ管理  情報保護  情報保護調査員 |
| ^\*^**データ分類コンテンツ ビューアー** | コンテンツ エクスプローラーでファイルのインプレース レンダリングを表示します。 | コンテンツ エクスプローラー コンテンツ ビューアー  データ セキュリティ DLP トリアージ エージェント  データ セキュリティ管理  情報保護  情報保護調査員  プライバシー管理  プライバシー管理調査員 |
| ^\*^**データ分類フィードバック プロバイダー** | コンテンツ エクスプローラーで分類子にフィードバックを提供できるようにします。 | 通信コンプライアンス  コミュニケーション コンプライアンス調査担当者  コンプライアンス管理者 |
| ^\*^**データ分類フィードバック レビュー担当者** | フィードバック エクスプローラーで分類子からのフィードバックを確認できます。 | コンプライアンス管理者 |
| ^\*^**データ分類リスト ビューアー** | コンテンツ エクスプローラーでファイルの一覧を表示します。 | コンテンツ エクスプローラー リスト ビューアー  データ セキュリティ管理  情報保護  情報保護アナリスト  情報保護調査員  プライバシー管理  プライバシー管理アナリスト  プライバシー管理調査員  プライバシー管理閲覧者 |
| **データ コネクタ管理者** | Microsoft 365 で Microsoft 以外のデータをインポートおよびアーカイブするためのコネクタを作成および管理します。 | 通信コンプライアンス  コミュニケーション コンプライアンス管理者  コンプライアンス管理者  コンプライアンス マネージャー管理者  Compliance Manager 評価者  コンプライアンス マネージャー投稿者  データ セキュリティ管理  インサイダー リスクの管理  Insider Risk Management 管理者  組織の管理 |
| ^\*^**データ ガバナンス管理者** | ビジネス ドメイン作成者とその他のアプリケーション レベルのアクセス許可の最初のレベルのアクセス権を委任します。 | データ ガバナンス |
| ^\*^**データ調査管理** | データ調査へのアクセスを作成、編集、削除、および制御します。 | コンプライアンス管理者  データ調査員 |
| ^\*^**データ マップ リーダー** | データ マップ オブジェクトに対する読み取りアクション。 | コンプライアンス管理者  Data Catalogキュレーター  Data Estate Insights 管理者  Data Estate Insights の読者  データ セキュリティ管理  情報保護  情報保護管理者  情報保護アナリスト  情報保護調査員  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  プライバシー管理閲覧者 |
| ^\*^**データ マップ ライター** | データ マップ オブジェクトのアクションを作成、読み取り、変更、削除し、オブジェクト間のリレーションシップを確立します。 | Data Catalogキュレーター |
| ^\*^**データ セキュリティ AI 管理者** | データセキュリティ・ポスチャー管理におけるデータ損失防止ポリシーの編集およびAIコンテンツ閲覧の役割。 このロールは、AI 操作のプロンプトと応答を読み取るアクセス権を持っていません。 | データ セキュリティ AI の管理者 |
| ^\*^**データ セキュリティ AI コンテンツ ビューアー** | AI 向けデータ セキュリティ態勢管理 (クラシック) およびデータ セキュリティ態勢管理のプレビュー版における AI インタラクションのプロンプトと応答への読み取り専用アクセスのためのロール。 | データ セキュリティ AI コンテンツ ビューアー |
| ^\*^**データ セキュリティ AI ビューアー** | Data Security Posture Management for AI (クラシック) のすべてのページ、および Data Security Posture Management のプレビュー版における AI 関連データへの読み取り専用アクセス用ロール。 このロールは、AI 操作のプロンプトと応答を読み取るアクセス権を持っていません。 | データ セキュリティ AI ビューアー |
| ^\*^**データ セキュリティ調査の管理** | データ セキュリティ調査で調査、プロセス、設定を作成および管理するために使用されます。 | コンプライアンス管理者  データセキュリティ調査管理者  組織の管理 |
| ^\*^**データ セキュリティ調査アナリスト** | 自分が所有している、またはメンバーとなっている調査内のすべての機能。 コンテンツの消去などのデータ セキュリティ リスクを軽減または含める軽減アクションが含まれます。 | データセキュリティ調査管理者  データ セキュリティ調査調査官 |
| **データ セキュリティ調査の共同作成者** | 調査を作成し、自身が所有している、またはメンバーとして参加している調査を一覧表示または取得します。 | データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理調査担当者。  組織の管理  セキュリティ管理者  セキュリティ オペレーター |
| ^\*^**データ セキュリティ調査調査官** | データ セキュリティ調査で割り当てられた調査、プロセス、設定を作成および管理するために使用されます。 | データセキュリティ調査管理者  データ セキュリティ調査調査官 |
| ^\*^**データ セキュリティ調査レビュー担当者** | データ セキュリティ調査で割り当てられた調査を確認するために使用されます。 | データセキュリティ調査管理者  データ セキュリティ調査調査官  データ セキュリティ調査レビュー担当者 |
| ^\*^**データ セキュリティ ビューアー** | データ セキュリティ体制管理の分析情報および AI 向けセキュリティ ダッシュボード（AI リスク スコアカード、Microsoft Copilot、Copilot Studio、Microsoft Foundry、ならびにサードパーティ製モデルとエージェント向けの AI インベントリ）への閲覧アクセス。 ユーザーがSecurity Copilotを使用して詳細を表示し、プロンプトを実行できるようにします。 プロンプトと応答を表示するには、Data Security AI コンテンツ ビューアー ロールが必要です。 | データ セキュリティ管理  データ セキュリティ ビューアー |
| **デバイス管理** | デバイス管理機能の設定とレポートを表示および編集します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  セキュリティ管理者 |
| ^\*^**廃棄管理** | Defender ポータルとコンプライアンス ポータルで手動処理にアクセスするためのアクセス許可を制御します。 | コンプライアンス管理者  コンプライアンス データ管理者  レコード管理 |
| **DLP コンプライアンス管理** | データ損失防止 (DLP) ポリシーの設定とレポートを表示および編集します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  セキュリティ管理者 |
| ^\*^**正確なデータ一致アップロード 管理** | ユーザーが正確なデータ一致のデータをアップロードできるようにします。 | 完全一致データのアップロード管理者 |
| ^\*^**Exchange 管理者** | Exchange 管理者が選択した機能を許可します。 | メールフロー管理者 |
| ^\*^**エクスポート** | 検索から返されるメールボックスとサイトのコンテンツをエクスポートします。 | データ調査員  eDiscovery マネージャー  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  プライバシー管理閲覧者  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| **Hold** | メールボックス、サイト、パブリック フォルダーにコンテンツを保留にします。 保留中の間は、コンテンツのコピーが安全な場所に保存されます。 コンテンツ所有者は、元のコンテンツを変更または削除できます。 | コンプライアンス管理者  eDiscovery マネージャー  組織の管理 |
| **IB コンプライアンス管理** | Information Barrier ポリシーの表示、作成、削除、変更、テストを行います。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  セキュリティ管理者 |
| ^\*^**情報保護 ABAC 属性割り当て管理者**² | ユーザーやサービスプリンシパルなど、サポート対象のM365 Info Protect属性を割り当てたり削除したりします。 | Information Protection ABAC属性割り当て管理者 |
| ^\*^**Information Protection ABAC 属性割り当てリーダー**² | サポートされているオブジェクトのM365 Info Protect属性を読んでください。 | Information Protection ABAC属性割り当てリーダー |
| ^\*^**Information Protection ABAC 属性定義管理者**² | サポート対象オブジェクトに割り当てられる有効なM365 Info Protect属性セットを定義してください。 これらの属性を有効化・無効化します。 | 情報保護 ABAC 属性定義管理者 |
| ^\*^**Information Protection ABAC 属性定義リーダー**² | M365 Info Protect 属性の定義を読んでください。 | Information Protection ABAC属性割り当て管理者 Information Protection ABAC属性定義リーダー 情報保護 ABAC ポリシー管理者 |
| ^\*^**Information Protection ABAC ポリシー管理者**² | M365 ABAC必須アクセス制御の判定を制御するために、M365 Info Protect ABACポリシーおよびルールを定義します。 これらのポリシーやルールを作成、閲覧、編集、削除、有効化、無効化してください。 | 情報保護 ABAC ポリシー管理者 |
| ^\*^**Information Protection ABAC ポリシーリーダー**² | M365 Info Protect ABACのポリシーとルールをご覧ください。 | 情報保護 ABAC ポリシー閲覧者 |
| ^\*^**情報保護管理者** | DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての分類子の種類を作成、編集、削除します。 自動ラベル付けポリシーのエンドポイント DLP 設定とシミュレーション モードを管理します。 | コンプライアンス管理者  コンプライアンス データ管理者  データ セキュリティ管理  情報保護  情報保護管理者 |
| ^\*^**Information Protection アナリスト** | DLP アラートとアクティビティ エクスプローラーにアクセスして管理します。 DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての種類の分類子への閲覧専用アクセス。 | コンプライアンス管理者  コンプライアンス データ管理者  データ セキュリティ DLP トリアージ エージェント  データ セキュリティ管理  情報保護  情報保護アナリスト  情報保護調査員 |
| ^\*^**情報保護調査員** | DLP アラート、アクティビティ エクスプローラー、コンテンツ エクスプローラーにアクセスして管理します。 DLP ポリシー、秘密度ラベルとそのポリシー、およびすべての種類の分類子への閲覧専用アクセス。 | データ セキュリティ管理  情報保護  情報保護調査員 |
| ^\*^**情報保護リーダー** | DLP ポリシーと秘密度ラベルとそのポリシーに関するレポートへの表示専用アクセス。 | コンプライアンス管理者  コンプライアンス データ管理者  データ セキュリティ管理  情報保護  情報保護リーダー |
| **インサイダー リスク管理管理者** | Insider Risk Management 機能へのアクセスを作成、編集、削除、および制御します。 | コンプライアンス管理者  データ セキュリティ管理  インサイダー リスクの管理  Insider Risk Management 管理者  組織の管理 |
| ^\*^**インサイダー リスク管理の分析** | すべてのインサイダー リスク管理アラート、ケース、通知テンプレートにアクセスします。 | データ セキュリティ IRM トリアージ エージェント  データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理アナリスト。 |
| ^\*^**インサイダー リスク管理の承認** | プライバシー管理ソリューションで、調査、修復、およびメッセージ違反の確認を実行します。 メッセージ メタデータと完全なメッセージを表示できます。 | データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理の承認者 |
| ^\*^**インサイダー リスク管理監査** | Insider Risk 監査証跡の表示を許可します。 | データ セキュリティ管理  インサイダー リスクの管理  インサイダーリスク管理監査人 |
| ^\*^**Insider Risk Management Graph Reader** | アラートのデータ リスク グラフの表示を許可します。 | データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理アナリスト。  インサイダー リスク管理調査担当者。 |
| ^\*^**インサイダー リスク管理の調査** | すべてのケースについて、すべてのインサイダー リスク管理アラート、ケース、通知テンプレート、およびコンテンツ エクスプローラーにアクセスします。 | データ セキュリティ IRM トリアージ エージェント  データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理調査担当者。 |
| ^\*^**Insider Risk Management の永続的な貢献** | この役割グループは表示されますが、バックグラウンド サービスでのみ使用されます。 | IRM 協力者 |
| ^\*^**インサイダー リスク管理レポート管理者** | インサイダー リスク管理のケースとイベントに関連するインサイダー リスク レポートを表示できます。 | データ セキュリティ管理  インサイダー リスクの管理 |
| ^\*^**インサイダー リスク管理セッション** | 調査、アラート、ケース、機密性の高いコンテンツへのアクセスを許可することなく、Microsoft Purview インサイダー リスク管理内のユーザー セッション ベースのアクティビティの承認と監視を制御できます。 | データ セキュリティ管理  インサイダー リスクの管理  インサイダー リスク管理セッションの承認者 |
| ^\*^**インサイダーリスク管理の一時的な貢献** | この役割グループは表示されますが、バックグラウンド サービスでのみ使用されます。 | IRM 協力者 |
| ^\*^**分析情報閲覧者** | Data Estate Insights アプリ内のすべての Insights レポートへの読み取り専用アクセスを提供します。 Insights 閲覧者は、その特定のコレクションに関するレポートを表示するために、少なくともコレクションへのデータ閲覧者ロールのアクセス権を持っている必要があります。 | コンプライアンス管理者  Data Estate Insights 管理者  Data Estate Insights の読者  データ セキュリティ管理  情報保護  情報保護管理者  情報保護アナリスト  情報保護調査員  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理調査員  プライバシー管理閲覧者 |
| ^\*^**インサイト ライター** | Data Estate Insights アプリのすべてのインサイト レポートへの管理者アクセス。 | Data Estate Insights 管理者 |
| ^\*^**ナレッジ管理** | 知識の構成、学習、トレーニングの割り当て、その他のインテリジェントな機能。 | ナレッジ管理者 |
| **ライセンス使用状況閲覧者** | コンプライアンス ソリューションのライセンス使用率レポート ダッシュボードを表示するためのアクセス。 | 組織の管理 |
| **アラートの管理** | アラートの設定とレポートを表示および編集します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  セキュリティ管理者  セキュリティ オペレーター |
| ^\*^**レビューセットタグの管理** | このロールを使用すると、ユーザーがアクセスできるケースのレビュー セット タグを作成、編集、削除できます。 | eDiscovery マネージャー  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| **組織の構成** | 監査レポートを実行、表示、エクスポートし、DLP、デバイス、および保持のコンプライアンス ポリシーを管理します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理 |
| ^\*^**プレビュー** | コンテンツ検索から返された項目の一覧を表示し、リストから各項目を開いて内容を表示します。 | データ調査員  eDiscovery マネージャー  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  プライバシー管理閲覧者  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| **優先クリーンアップ管理者** | [データ ライフサイクル管理] の [優先クリーンアップ] タブにアクセスして、ポリシーを作成、更新、削除し、テナントの優先度クリーンアップ設定を変更します | 組織の管理 |
| **優先度クリーンアップ ビューアー** | データ ライフサイクル管理内の [優先クリーンアップ] タブにアクセスしてポリシーを表示する | 組織の管理 |
| ^\*^**プライバシー管理の管理** | プライバシー管理でポリシーを管理し、ソリューションのすべての機能にアクセスできます。 | プライバシー管理  プライバシー管理管理者 |
| ^\*^**プライバシー管理の分析** | プライバシー管理でメッセージ違反の調査と修復を実行します。 メッセージ メタデータのみを表示できます。 | プライバシー管理  プライバシー管理アナリスト |
| ^\*^**プライバシー管理の調査** | プライバシー管理で、調査、修復、およびメッセージ違反の確認を実行します。 メッセージ メタデータと完全なメッセージを表示できます。 | プライバシー管理  プライバシー管理調査員 |
| ^\*^**プライバシー管理 の永続的な貢献** | 永続的な共同作成者として、プライバシー管理ケースにアクセスします。 | プライバシー管理  プライバシー管理の投稿者 |
| ^\*^**プライバシー管理一時的な貢献** | プライバシー管理ケースに一時的な共同作成者としてアクセスします。 | プライバシー管理  プライバシー管理の投稿者 |
| ^\*^**プライバシー管理ビューアー** | プライバシー管理のダッシュボードとウィジェットにアクセスします。 | プライバシー管理  プライバシー管理閲覧者 |
| ^\*^**Purview エージェント分析** | Purview エージェントのデータと分析の構成、カスタマイズ、表示 | コンプライアンス管理者  データ セキュリティ管理  情報保護  情報保護アナリスト  情報保護調査員  インサイダー リスクの管理  インサイダー リスク管理アナリスト。  インサイダー リスク管理調査担当者。 |
| ^\*^**Purview エージェントの展開** | Purview エージェントを展開する | コンプライアンス管理者  データ セキュリティ管理  情報保護  情報保護アナリスト  情報保護調査員  インサイダー リスクの管理  インサイダー リスク管理アナリスト。  インサイダー リスク管理調査担当者。  Purview エージェント管理 |
| **Purview 使用量管理** | Purview 従量課金の透明性レポートにアクセスする | 組織の管理  Purview 使用量管理 |
| ^\*^**Purview コンテンツ アナリスト** | Purview エージェントを有効にする | データ セキュリティ DLP トリアージ エージェント  データ セキュリティ DSPM 態勢エージェント  Purview エージェント管理 |
| **Purview Copilot ワークスペース共同作成者** | Purview Copilot ワークスペースに共同作成者としてアクセスします。 | 通信コンプライアンス  コミュニケーション コンプライアンス アナリスト  コミュニケーション コンプライアンス調査担当者  コンプライアンス管理者  コンプライアンス データ管理者  データ セキュリティ DLP トリアージ エージェント  データ セキュリティ DSPM 態勢エージェント  データ セキュリティ IRM トリアージ エージェント  データ セキュリティ管理  情報保護  情報保護管理者  情報保護アナリスト  情報保護調査員  インサイダー リスクの管理  Insider Risk Management 管理者  インサイダー リスク管理アナリスト。  インサイダー リスク管理承認者  インサイダーリスク管理監査人  インサイダー リスク管理調査担当者。  組織の管理  セキュリティ管理者  セキュリティ オペレーター |
| ^\*^**Purview ドメインマネージャー** | ドメインを作成、編集、削除し、ロールの割り当てを実行します。 | Purview 管理者 |
| ^\*^**Purview 評価管理者** | Microsoft 365 Purview Evaluation ラボを作成して管理します。 | データ セキュリティ管理  情報保護  情報保護管理者  情報保護アナリスト  情報保護調査員 |
| **Quarantine** | 検疫済みメールの表示と解放を許可します。 | 組織の管理  検疫管理者  セキュリティ管理者 |
| **RecordManagement** | レコード管理機能の構成を表示および編集します。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  レコード管理 |
| **保有管理** | 保持ポリシー、保持ラベル、保持ラベル ポリシーを管理します。 これらのポリシーからアダプティブ スコープを追加および削除したり、アダプティブ スコープを作成、削除、変更したりするためのアクセス許可が含まれています。 | コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  レコード管理 |
| ^\*^**レビュー** | このロールを使用すると、ユーザーは電子情報開示 (Premium) ケースのレビュー セットにアクセスできます。 このロールが割り当てられているユーザーは、自分がメンバーである Microsoft Purview ポータルの **[電子情報開示 &gt; 詳細** ] ページでケースの一覧を表示して開くことができます。 ユーザーが電子情報開示 (Premium) ケースにアクセスした後、[ **レビュー セット** ] を選択してケース データにアクセスできます。 このロールでは、ケースに関連付けられているコレクション検索の結果をプレビューしたり、他の検索タスクやケース管理タスクを実行したりすることはできません。 このロールを持つユーザーは、レビュー セット内のデータにのみアクセスできます。 | データ調査員  データ セキュリティ管理  eDiscovery マネージャー  インサイダー リスクの管理  インサイダー リスク管理調査担当者。  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理の共同担当者  プライバシー管理調査員  プライバシー管理閲覧者  レビュー担当者  サブジェクト権限要求管理者  サブジェクト権利要求の承認者 |
| ^\*^**RMS 復号化** | 検索結果をエクスポートするときに、RMS で保護されたコンテンツの暗号化を解除します。 | データ調査員  eDiscovery マネージャー |
| **ロール管理** | ロール グループ メンバーシップを管理し、カスタム ロール グループを作成または削除します。 | 組織の管理  Purview 管理者 |
| ^\*^**スキャン リーダー** | テナントで作成されたさまざまなスキャンを読み取る。 | コンプライアンス管理者  データ セキュリティ管理  データ ソース管理者  情報保護  情報保護管理者  情報保護調査員 |
| ^\*^**スキャン ライター** | テナントでスキャンを作成、更新、削除します。 | コンプライアンス管理者  データ ソース管理者 |
| **スコープ マネージャー** | 管理者が、organizationのアダプティブ スコープなどのスコープ機能へのアクセスを作成、編集、削除、および制御できるようにします。 | 通信コンプライアンス  コミュニケーション コンプライアンス管理者  コンプライアンス管理者  コンプライアンス データ管理者  組織の管理  レコード管理 |
| **検索と消去** | コンテンツ検索の条件に一致するデータを一括削除できます。 | データ調査員  組織の管理 |
| **セキュリティ管理者** | セキュリティ機能の構成とレポートを表示および編集します。 | 組織の管理  セキュリティ管理者 |
| **セキュリティ リーダー** | セキュリティ機能の構成とレポートを表示します。 | グローバル リーダー  組織の管理  セキュリティ オペレーター  セキュリティ リーダー |
| **秘密度ラベル管理者** | 機密ラベルを表示、作成、編集、削除できます。 | コンプライアンス データ管理者  組織の管理  セキュリティ管理者 |
| **秘密度ラベル閲覧者** | 秘密度ラベルの構成と使用状況を表示します。 | グローバル リーダー  組織の管理  セキュリティ リーダー |
| **サービス アシュアランス ビュー** | [サービス アシュアランス] セクションから使用可能なドキュメントをダウンロードします。 コンテンツには、独立した監査、コンプライアンス に関するドキュメント、および Microsoft 365 機能を使用して規制コンプライアンスとセキュリティ リスクを管理するための信頼関連のガイダンスが含まれています。 | グローバル リーダー  組織の管理  サービス アシュアランス ユーザー |
| ^\*^**ソース リーダー** | テナントで作成されたさまざまなソースを読み取る。 | コンプライアンス管理者  データ セキュリティ管理  データ ソース管理者  情報保護  情報保護管理者  情報保護調査員  プライバシー管理  プライバシー管理管理者 |
| ^\*^**ソース ライター** | テナント内のソースを作成、更新、削除します。 | コンプライアンス管理者  データ ソース管理者 |
| ^\*^**サブジェクト権利要求の管理** | レビュー対象のコミュニケーションやレビューの担当者などを含む、監督レビュー ポリシーを管理します。 | プライバシー管理  データ主体の権利要求管理者 |
| ^\*^**サブジェクト権利要求の承認者** | カストディアンを作成、編集、削除し、カストディアンへのアクセスを制御します。 | サブジェクト権利要求の承認者 |
| ^\*^**監督レビュー管理者** | レビューする通信やレビューを行う必要があるユーザーなど、監督レビュー ポリシーを管理します。 | 監督レビュー |
| **タグ共同作成者** | 既存のタグの表示と更新を有効にします。 | 組織の管理  セキュリティ管理者  セキュリティ オペレーター |
| **タグ マネージャー** | ユーザー タグを表示、更新、作成、削除します。 | 組織の管理  セキュリティ管理者 |
| **タグ リーダー** | 既存のユーザー タグへの読み取り専用アクセス。 | 組織の管理  セキュリティ管理者  セキュリティ オペレーター  セキュリティ リーダー |
| ^\*^**テナント許可/ブロック リスト マネージャー** | テナントの許可/ブロックリスト設定を管理します。 | セキュリティ オペレーター |
| **表示専用の監査ログ** | 監査レポートを表示およびエクスポートします。 これらのレポートには機密情報が含まれている可能性があるため、この情報を表示する必要がある明示的なユーザーにのみこのロールを割り当てる必要があります。 | 監査マネージャー  監査閲覧者  コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理  セキュリティ管理者  セキュリティ オペレーター |
| **閲覧専用の事例** |  | 通信コンプライアンス  コミュニケーション コンプライアンス調査担当者  コンプライアンス管理者  データ セキュリティ管理  インサイダー リスクの管理  Insider Risk Management 管理者  インサイダー リスク管理アナリスト。  インサイダー リスク管理調査担当者。  組織の管理  プライバシー管理  プライバシー管理管理者  プライバシー管理アナリスト  プライバシー管理調査員  データ主体の権利要求管理者 |
| **閲覧専用デバイス管理** | デバイス管理機能の構成とレポートを表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理  セキュリティ管理者  セキュリティ オペレーター  セキュリティ リーダー |
| **閲覧専用の DLP コンプライアンス管理** | データ損失防止 (DLP) ポリシーの設定とレポートを表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理  セキュリティ管理者  セキュリティ オペレーター  セキュリティ リーダー |
| **閲覧専用IBコンプライアンス管理** | 情報バリア機能の構成とレポートを表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理  セキュリティ管理者  セキュリティ オペレーター  セキュリティ リーダー |
| **閲覧専用のアラート管理** | アラートの管理機能の構成とレポートを表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理  セキュリティ管理者  セキュリティ オペレーター  セキュリティ リーダー |
| **表示専用の受信者** | ユーザーとグループに関する情報を表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  メールフロー管理者  組織の管理 |
| **閲覧専用レコード管理** | レコード管理機能の構成を表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理 |
| **閲覧専用の保持管理** | 保持ポリシー、保持ラベル、および保持ラベル ポリシーの構成を表示します。 | コンプライアンス管理者  コンプライアンス データ管理者  グローバル リーダー  組織の管理 |

注:

² この役割または役割グループはプレビュー段階です。 商用Microsoft 365テナントでは確認できるかもしれませんが、サポートされておらず、M365 ABACプライベートプレビュー以外では運用上の影響はありません。 現時点では、サポートはMicrosoftの米国政府クラウド環境(GCC HighおよびDoD、[Microsoft 365およびMicrosoft Copilotの「Understanding Microsoft U.S. U.s Government Cloud environments](https://learn.microsoft.com/ja-jp/microsoft-365/copilot/gov-overview)」を参照)のみが計画されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/secure-by-default"} -->
## Office 365で既定でセキュリティで保護される - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default
- Service: defender-office-365
- Article date: 2026-02-13
- Summary: クラウド メールボックスを持つすべての組織の既定でセキュリティで保護された構成の詳細を確認します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

"既定でセキュリティで保護" は、可能な限り最も安全な既定の設定を定義するために使用される用語です。

ただし、セキュリティは生産性とバランスを取る必要があります。 この残高には、次のものが含まれます。

- **使いやすさ**: 設定はユーザーの生産性の邪魔になりません。
- **リスク**: セキュリティによって重要なアクティビティがブロックされる可能性があります。
- **従来の設定**: 新しい最新の設定が改善された場合でも、ビジネス上の理由から古い製品や機能の一部の構成を維持する必要がある場合があります。

クラウド メールボックスを持つすべての組織は、電子メール保護を自動的に受け取ります。 この保護には、次のものが含まれます。

- マルウェアが疑われるEmailは自動的に検疫されます。 マルウェア対策ポリシーによって使用される検疫ポリシーは、受信者に通知されるかどうかを制御します。 詳細については、「 [マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)」を参照してください。
- 信頼度の高いフィッシングとして識別されるEmailは、既定で検疫されます。

詳細については、「 [すべてのクラウド メールボックスの組み込みのセキュリティ機能」を](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)参照してください。

Microsoft では、既定でお客様を保護するため、マルウェアや高信頼度のフィッシングには、一部の組織によるオーバーライドは適用されません。 これらの上書きには、以下の項目が含まれます。

- スパム対策ポリシーで許可されている送信者リストまたは許可されたドメイン リスト。
- Outlook の信頼できる差出人。
- 既定の接続フィルター ポリシーの IP 許可リスト。
- Exchange メール フロー ルール (トランスポート ルールとも呼ばれます)。

[管理者の申請を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)使用して、Microsoft 365 によってブロックされた特定のメッセージを一時的に許可します。

これらのオーバーライドの詳細については、「 [送信者許可リストの作成](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)」を参照してください。

注:

信頼度の高いフィッシング メッセージに対**して [迷惑メール Email フォルダーにメッセージを移動**する] アクションを使用するスパム対策ポリシーは、[**検疫メッセージ**] アクションに変換されます。 信頼度の高いフィッシング メッセージに対 **する [メール アドレスへの** メッセージのリダイレクト] アクションは影響を受けません。

既定でセキュリティ保護は、オンまたはオフにできる設定ではありません。 フィルター処理によって、危険なメッセージや不要なメッセージがメールボックスから除外される可能性があります。 マルウェアと信頼度の高いフィッシング メッセージは検疫する必要があります。 既定では、管理者のみがマルウェアまたは高信頼フィッシングとして検疫されたメッセージを管理でき、検疫から Microsoft に誤検知を報告することもできます。 詳細については、「 [検疫されたメッセージとファイルを管理者として管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)」を参照してください。

### 詳細情報

「既定で保護」とは、例外構成を行ってメッセージの配信を許可していたとしても、そのメッセージが悪意のあるものであると判明した場合にユーザーが取るであろうのと同じ措置を、システムが自動的に講じることを意味します。 このアプローチは常にマルウェアに対して使用しており、このアプローチを信頼度の高いフィッシング メッセージに拡張しています。

当社のデータによると、ユーザーは隔離された場合と比べて、迷惑メール フォルダー内のメッセージに含まれる悪意のあるリンクをクリックする可能性が 30 倍高いことが示されています。 また、信頼度の高いフィッシング メッセージに対する誤検知率 (不適切とマークされた良好なメッセージ) が低いこともデータによって示されます。 管理者は、管理者の申請で誤検知を解決できます。

また、迷惑メール対策ポリシーで許可されている送信者と許可されるドメイン リストと、Outlook の安全な送信者が広すぎて、良いことよりも多くの損害を引き起こしていると判断しました。

別の言い方をすると、セキュリティ サービスとして、ユーザーが侵害されるのを防ぐために、お客様に代わって行動しています。

### 例外

次のシナリオでのみオーバーライドの使用を検討する必要があります。

- フィッシング シミュレーション: シミュレートされた攻撃は、実際の攻撃がorganizationに影響を与える前に脆弱なユーザーを特定するのに役立ちます。 フィッシング シミュレーション メッセージがフィルター処理されないようにするには、 [高度な配信ポリシーで「Microsoft 以外のフィッシング シミュレーションを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-non-microsoft-phishing-simulations-in-the-advanced-delivery-policy)」を参照してください。
- セキュリティ/SecOps メールボックス: セキュリティ チームがフィルター処理されていないメッセージを取得するために使用する専用メールボックス (良好と悪の両方)。 その後、Teams は、悪意のあるコンテンツが含まれているかどうかを確認できます。 詳細については、「 [高度な配信ポリシーで SecOps メールボックスを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-secops-mailboxes-in-the-advanced-delivery-policy)」を参照してください。
- Microsoft 以外のフィルター: 既定でセキュリティ保護が適用されるのは、ドメインの MX レコードが Microsoft 365 (たとえば、contoso.mail.protection.outlook.com) を指している場合のみです。 ドメインの MX レコードが Microsoft 以外のサービスまたはデバイスを指している場合、次のシナリオを含むがこれに限定されないポリシーにより、スパム対策ポリシーによって高信頼フィッシングとして検出されたメッセージが配信される可能性があります。
    - [メール フロー ルールを交換して、スパム フィルター処理をバイパスします](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl)。
    - ユーザー メールボックスの [差出人 [セーフ リスト\]](https://learn.microsoft.com/ja-jp/defender-office-365/configure-junk-email-settings-on-exo-mailboxes) で識別される送信者。
    - [\[テナントの許可/ブロック\] リストのエントリを許可します](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about#allow-entries-in-the-tenant-allowblock-list)。
    - 許可された送信者 [の一覧で識別された送信者と、スパム対策ポリシーの許可されたドメインの一覧](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#allow-and-block-lists-in-anti-spam-policies)。
    - [接続フィルター ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)によって許可されるソース IP アドレス。
- 誤検知: Microsoft 365 がブロックした特定のメッセージを一時的に許可するには、[管理者による送信](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft)を使用してください。 既定では、ドメインとメール アドレス、ファイル、URL のエントリが 30 日間存在することを許可します。 この 30 日間、Microsoft は許可エントリから学習し、それらを削除するか、自動的に拡張します。 既定では、スプーフィングされた送信者のエントリの有効期限が切れないことを許可します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/security-copilot-in-email-entity"} -->
## メールエンティティのMicrosoft Security Copilotでメール脅威を要約 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/security-copilot-in-email-entity
- Service: defender-office-365
- Article date: 2026-09-15
- Summary: メールエンティティページで利用可能なSecurity Copilot統合により、アナリストは大量のセキュリティシグナルやイベントを手動で確認することなく、なぜメールが配信されたのか、ブロックされたのか、隔離されたのか、または修復された理由を素早く理解できます。

Microsoft Defender for Office 365は、[Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)の機能を活用し、セキュリティオペレーションセンター(SOC)アナリストがメールベースの脅威をより効率的に調査できるようにします。 メールエンティティページで利用可能なSecurity Copilot統合により、アナリストは大量のセキュリティシグナルやイベントを手動で確認することなく、なぜメールが配信されたのか、ブロックされたのか、隔離されたのか、または修復された理由を素早く理解できます。 メール調査では、アナリストが脅威検出、メール配信行動、ユーザーとのやり取り、ポリシー決定、配信後の対応活動を関連付ける必要があります。 Security Copilotは、メールの経過、脅威の状況、セキュリティ判断の背景を説明する文脈的な要約を生成することで、このプロセスを効率化します。 この記事では、メールエンティティページで利用可能なSecurity Copilotの機能について説明し、メールサマリーやデトネーションサマリーの経験も含まれます。

### 前提条件

Security Copilotを初めて使用する場合は、次の記事を参照してください。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilot での認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilot でのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

### メールエンティティページにおけるSecurity Copilot統合

メールエンティティページでは、個々のメールメッセージの詳細情報、配信アクション、検出、ポリシー、URL、添付ファイル、配信後の活動などが掲載されています。 Security Copilotは、アナリストを支援するAI搭載の要約を生成することで、メールエンティティの体験を豊かにします。

- なぜメッセージがブロックされたのか、配信されたのか、隔離されたのか、または修復されたのかを理解する
- 最も重要な脅威指標を迅速に特定しましょう
- メールの脅威の姿勢がどのように変化したかを検証しましょう
- 出産後の行動の影響を理解する
- 悪意のあるURLや添付ファイルの調査
- 利用可能な場合はサンドボックス型爆発の結果を分析してください
- 調査時間を短縮し、アナリストの一貫性を向上させる

メールエンティティページには、以下のSecurity Copilot体験が含まれています:

- メール要約
- 起爆概要

[Image: メールエンティティページのSecurity Copilot統合のスクリーンショットです。]

### メール要約

メールサマリー機能は、配信イベント、脅威検出、ポリシーアクション、URL、添付ファイル、修復活動を分析することで、メール調査のエンドツーエンドのナラティブを提供します。 この要約は、分析者がメールの元の状態と現在の状態、配達後に発生した変更も迅速に理解するのに役立ちます。

#### メールサマリーにはどのような情報が含まれていますか?

データの利用可能性に応じて、概要には以下が含まれます:

**トップレベルの要約:**

メール調査の簡潔な概要を以下以下にまとめます:

- 元の脅威評決と最新の脅威評決
- 現在のメールの場所
- 元の納品結果
- 検出の理由
- オーバーライド アクション
- 政策に基づく意思決定
- メッセージに影響を与えた配信後の変更

要約では、Microsoft Defenderがなぜ特定の措置を取ったのか、メールライフサイクル中に起きた変更点を強調しています。

**メールタイムラインイベント:**

元の配信イベントからすべての配信後の処理に至るまでのメールイベントの時系列要約。 その例は次のとおりです。

- 初回納入
- ゼロ時間自動パージ (ZAP)
- 検疫作戦
- ユーザー報告された行動
- 手動修復

**URL解析:**

Security Copilotは、メッセージ内で最も関連性の高いURLを特定し、要約します。 分析には以下が含まれます:

- 悪意のあるまたは疑わしいURL
- 評判の調査結果
- フィッシング指標
- リダイレクトの動作
- 関連する脅威活動
- URL関連のセキュリティシグナル

**添付ファイルの分析:**

Security Copilotはメッセージ内の高リスクアタッチメントを特定し、要約します。 分析には以下が含まれます:

- 添付ファイルの脅威判定
- マルウェアの指標
- 疑わしいファイルの挙動
- 既知の悪意のある特徴
- ファイル関連のセキュリティシグナル

#### メール要約の作成

メール要約を生成するには、メールエンティティページからメールを開き、Security Copilotのペインの「メール要約」タブで「生成」を選択してください。 利用可能なデータに応じて、要約は重要な調査結果や今後のステップを自動的に強調することができます。

[Image: メールエンティティページにあるメール概要のスクリーンショット1。]

[Image: メールエンティティページにあるメール概要のスクリーンショット2。]

### 起爆概要

デトネーションサマリーは、メールメッセージから抽出されたURLやファイルのサンドボックスデトネーション結果をAI生成で分析します。

Tip

起爆要約は、メール内のURLまたはファイルに関する起爆結果が存在する場合にのみ利用可能です。

#### 起爆概要にはどのような情報が含まれていますか?

データの利用可能性に応じて、概要には以下のセクションが含まれます。

**トップレベルの要約:**

爆発に関する調査結果の概要を簡潔に示します。以下を含みます:

- 脅威の性質(マルウェア、フィッシュ、疑わしい、または無害)
- コアアタックテクニック
- MITRE ATT&CK 技術(利用可能な場合)
- 実行時に観察される主な行動信号

**結論と理由:**

最終評価と説明を提供します。

***結論:*** マルウェア、フィッシュ、またはスパムのいずれか

***理由:***Security Copilotは最も重要な判決理由をまとめています。

- 異なる検出所見
- 高信頼度悪意指標
- 分類に用いられる裏付け証拠

理由は簡潔な結論として提示され、分析者がなぜ判決が下されたのかを迅速に理解できるようにしています。

**実行フローと行動概要:**

爆発経路と観察された挙動について簡略化した説明を提供します。 概要には次のものが含まれます。

- 初期URLまたはファイル実行ポイント
- 重要な中間行動
- 最終目的地またはランディングページ
- リダイレクトの連鎖
- 正当なサービスの乱用
- ページのレンダリング情報（利用可能な場合）

実行フローはわかりやすい形式で提示されています:

初→ インターミディエイト→ファイナル

例えば次が挙げられます。

疑わしいURL →リダイレクトチェーン→認証情報収集ページ

または

添付ファイル実行 →スクリプトダウンロード →マルウェアペイロード配信

**悪意のある指標:**

爆発時に観察された最も関連性が高く実行可能な指標のみを強調表示します。 その例は次のとおりです。

- 無害な評決のカテゴリー
- 類似ドメイン
- タイポスクワッティング指標
- 認証フィッシング手法
- 信頼できるプラットフォームの悪用
- 疑わしいリダイレクト
- 確度の高い悪意のある動作
- 脅威インテリジェンスの発見一般的な観察は省略され、価値の高い調査洞察が重視されます。

**観測されたペイロードとアーティファクト:**

分析中に発見された内容と遺物の概要を提供します。 その例は次のとおりです。

- HTML コンテンツ
- JavaScript ファイル
- PDF ドキュメント
- アーカイブファイル
- 実行可能ファイル
- 脚本の内容

該当する場合、概要は以下の点も特定できます:

- 認証情報収集ページ
- スクリプト重視の挙動
- 悪意のあるダウンロード
- 組み込みペイロード
- マクロ対応ファイル
- その他の怪しい遺物

#### 起爆概要の生成

爆発概要を生成するには、メールエンティティページを開き、Security Copilotペインに移動します。 メールから任意のURLまたは添付ファイルについて爆破結果が得られるたびに、新しい爆破要約カートが提示され、起爆結果のあるURLまたはファイルのリストが記載されます。 任意のURLやファイルを選択し、「生成」ボタンをクリックして要約を生成してください。

[Image: Emailエンティティページにある爆発概要のスクリーンショットです。]

### フィードバックの提供

Microsoftは生成された要約に対してユーザーにフィードバックを提供することを推奨しています。 フィードバックは、Microsoft DefenderにおけるSecurity Copilot体験の関連性、正確性、有用性を向上させるのに役立ちます。 Security Copilotペインにあるフィードバックコントロールを使って、生成された要約が役立つかどうかを示し、追加のコメントを提供してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/siem-integration-with-office-365-ti"} -->
## SIEM と Office 365 のMicrosoft Defenderの統合 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/siem-integration-with-office-365-ti
- Service: defender-office-365
- Article date: 2023-06-20
- Summary: 組織の SIEM サーバーを、Microsoft Defender for Office 365 および Office 365 Activity Management API の関連する脅威イベントと統合します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

organizationでセキュリティ情報とイベント管理 (SIEM) サーバーを使用している場合は、Office 365のMicrosoft Defenderを SIEM サーバーと統合できます。 この統合は、[Office 365 Activity Management API](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-reference) を使用して設定できます。

SIEM 統合を使用すると、Office 365のMicrosoft Defenderによって検出されたマルウェアやフィッシングなどの情報を SIEM サーバー レポートに表示できます。

- Office 365の SIEM とMicrosoft Defenderの統合の例については、[こちらのブログ記事](https://techcommunity.microsoft.com/blog/microsoftsecurityandcompliance/improve-the-effectiveness-of-your-soc-with-office-365-atp-and-the-o365-managemen/1525185)を参照してください。
- Office 365管理 API の詳細については、「[Office 365管理 API の概要」を](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-apis-overview)参照してください。

### SIEM 統合のしくみ

Office 365 Activity Management API は、ユーザー、管理者、システム、ポリシーのアクションとイベントに関する情報を、organizationの Microsoft 365 およびMicrosoft Entra アクティビティ ログから取得します。 organizationにMicrosoft Defender for Office 365 プラン 1または 2、またはOffice 365 E5がある場合は、[Office 365スキーマにMicrosoft Defenderを](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-schema#office-365-advanced-threat-protection-and-threat-investigation-and-response-schema)使用できます。

最近、Office 365 マネージメント アクティビティ API には、[Office 365 プラン 2 のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)の自動調査と対応機能からのイベントが追加されました。 ID、名前、状態などの主要な調査の詳細に関するデータを含めるだけでなく、API には調査アクションとエンティティに関する高レベルの情報も含まれています。

SIEM サーバーまたはその他の同様のシステムは、検出イベントにアクセスするために **audit.general** ワークロードをポーリングします。 詳細については、「[Office 365管理 API の概要」を](https://learn.microsoft.com/ja-jp/office/office-365-management-api/get-started-with-office-365-management-apis)参照してください。

### 列挙値: AuditLogRecordType - 型: Edm.Int32

#### 監査ログ レコードの種類

次の表は、Office 365 イベントのMicrosoft Defenderに関連する **AuditLogRecordType** の値をまとめたものです。

| 値 | メンバ名 | 説明 |
| --- | --- | --- |
| 28 | ThreatIntelligence | [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)と、Office 365のMicrosoft Defenderからのフィッシングおよびマルウェア イベント。 |
| 41 | ThreatIntelligenceUrl | Microsoft Defender for Office 365 の Safe Links のクリック時イベントとブロック オーバーライド イベント。 |
| 47 | ThreatIntelligenceAtpContent | Office 365のMicrosoft Defenderからの SharePoint、OneDrive、およびMicrosoft Teams内のファイルのフィッシングおよびマルウェア イベント。 |
| 64 | AIR 調査 | Microsoft Defender for Office 365 Plan 2 の調査の詳細や関連するアーティファクトなどの自動調査および対応イベント。 |

重要

OFFICE 365の SIEM とMicrosoft Defenderの統合を設定するには、グローバル管理者^\*^またはセキュリティ管理者ロールが割り当てられている必要があります。 詳細については、「[Microsoft Defender ポータルのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)」を参照してください。

^\*^Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

Microsoft 365 環境で監査ログを有効にする必要があります (既定ではオンになっています)。 監査ログが有効になっていることを確認するか、有効にするには、「 [監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。
<!-- /MSL-PAGE -->
