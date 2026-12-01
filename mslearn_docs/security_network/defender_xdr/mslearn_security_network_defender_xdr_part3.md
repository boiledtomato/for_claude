# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender XDR・Exposure Management (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 85

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-servers-get-started"} -->
## クラウド ワークロードのMicrosoft Defenderエキスパートの使用を開始する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-get-started
- Service: defender-experts-for-xdr
- Article date: 2026-06-16
- Summary: Defender ポータルで、クラウド リソースのオンボード、アクセス許可の付与、通知の構成、環境の準備を行って、Microsoft Defender Experts for Servers を設定します。

**適用対象:**

- [サーバーのMicrosoft Defenderエキスパート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)

Microsoft Defender ポータルで Defender Experts for Servers を設定するには、クラウド リソースのオンボード、アクセス許可の付与、通知の構成、環境の準備を行います。

### 価格情報を確認する

Defender Experts for Servers では、 **従量課金制の従量課金制メーターが使用されます**。 価格の詳細については、「クラウド価格の[Microsoft Defender」ページ](https://azure.microsoft.com/pricing/details/defender-for-cloud/)を参照するか、Microsoft の担当者にお問い合わせください。

### 前提条件

開始する前に、次の内容を確認します。

- Microsoft Defender for Cloud で有効化されている [Microsoft Defender for Servers プラン 1 またはプラン 2](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)
- Microsoft Entra ID プラン 2

クラウド ワークロードをオンボードするために、Microsoft Defender ポータルで少なくとも**セキュリティ管理者**ロールが割り当てられていることを確認します。

### オンボード手順を完了する

クラウド ワークロードを Defender Experts サービスにオンボードするには、次の手順を実行します。

#### オンボードするクラウド リソースを選択する

Defender Experts でカバーするクラウド リソースの種類を選択します。 Defender Experts サービスはテナント レベルで有効になっています。

Note

Defender Experts では、サーバーのMicrosoft Defenderのマネージド クラウド セキュリティのみがサポートされます。

カバレッジオプションを選択するには:

1. Microsoft Defender ポータルで、**設定**&gt;**Defender Experts**&gt;**クラウド ワークロード** に移動します。
2. [サポートされているクラウド カバレッジ オプション] で、[ **Defender Experts for Servers**] を選択します。

    [Image: Defender ポータルの [Defender Experts 設定] ページのスクリーンショット。[Defender Experts for Servers] オプションが強調表示されています。]
3. **保存**を選びます。

    - 既存の Defender Experts MDR のお客様は、追加のアクションは必要ありません (プロビジョニング スクリプト、アクセス許可、セットアップ手順は適用されません)、サーバーカバレッジはすぐに開始されます。
    - 新しい Defender Experts のお客様の場合は、選択内容を保存すると、Defender Experts オンボード ウィザードが開きます。
4. [ **続行]** を選択してオンボード ウィザードに進み、次の手順を完了するか、[ **キャンセル** ] を選択して戻ります。

#### プロビジョニング スクリプトを実行する

マネージド クラウド セキュリティ サービスを開始するには、PowerShell 7 または Azure Cloud Shellを使用して、任意のマネージド デバイスで署名された PowerShell スクリプトをダウンロードして実行します。 このスクリプトは、Defender Experts が環境に安全にアクセスして管理するために依存している必要なファースト パーティ アプリケーションをプロビジョニングして登録します。

Note

このオンボード 手順を実行するには、*少なくとも***アプリケーション 管理** ロールが割り当てられていることを確認します。

プロビジョニング スクリプトを実行するには:

1. Defender Experts オンボード ウィザードの [**サービスのセットアップ**] で、署名された PowerShell スクリプトのコピーをダウンロードし、PowerShell 7 または Azure Cloud Shellを使用してローカル デバイスで実行します。

    [Image: [スクリプトのダウンロード] ボタンと [検証] ボタンを使用したプロビジョニング スクリプトステップの実行を示す Defender Experts オンボード ウィザードのスクリーンショット。]
2. スクリプトを実行した後、処理に時間がかかる場合があります。 スクリプトの処理中にウィザードを閉じないでください。 [**検証**] を選択してコネクタ アクセスをチェックし、必要なコンポーネントがプロビジョニングされていることを確認できます。

#### エキスパートにアクセス許可を付与する

Defender Experts for Servers では、エキスパートがテナントにサインインし、割り当てられたセキュリティ ロールに基づいてサービスを提供するために使用する **サービス プロバイダー アクセス** が必要です。 詳細については、「[Cross-tenant access の概要](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-overview)を参照してください。

エキスパートに次のアクセス許可の 1 つまたは両方を付与します。

- **インシデントを調査し、対応をガイド** する (既定値): 専門家はインシデントを事前に監視して調査し、対応アクションをガイドします。 (アクセス レベル: セキュリティ閲覧者)
- **アクティブな脅威に直接対応する** (推奨): 専門家は、調査中にアクティブな脅威をすぐに含めて修復し、脅威の影響を減らし、対応効率を向上させます。 (アクセス レベル: セキュリティ オペレーター)

アクセス許可を付与するには:

1. オンボード ウィザードの [ **アクセス許可**] で、エキスパートに付与する 1 つ以上のアクセス レベルを選択します。

    [Image: [インシデントの調査] と [アクティブな脅威に直接対応する] オプションを使用した Defender Experts オンボードアクセス許可ステップのスクリーンショット。]
2. **[次へ]** を選択して続行します。

#### セットアップを完了し、環境を準備する

セットアップを完了するには:

1. オンボード ウィザードに進み、次の構成を設定します。

    - [通知の連絡窓口](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#tell-us-who-to-contact-for-important-matters)
    - [Microsoft Teams通知](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-get-started#receive-managed-response-notifications-and-updates-in-microsoft-teams)
2. 設定を確認して送信します。 オンボード ウィザードの初期セットアップが完了します。

### オンボード手順を完了した後

クラウド ワークロードをオンボードしたら、次の情報に注意してください。

- **請求:**オンボーディングが完了すると請求が開始されます。
    - **Microsoft Cost Management** で請求書を表示します。 詳細については、「 [Microsoft Cost Management とは](https://learn.microsoft.com/ja-jp/azure/cost-management-billing/costs/overview-cost-management)」を参照してください。
    - 課金サイクルの最後に、**サーバーのコストに関するMicrosoft Defenderエキスパート**を探します。
- **エンドポイント保護:**Microsoft Defender for Endpoint拡張機能は、Microsoft Defender for Cloud に接続されているすべてのサポートされているデバイスに自動的にインストールされます。 Defender for Endpoint センサーの自動プロビジョニングが有効になっていることを確認します。

### Defender Experts for Servers サービスをオフにする

サービスを無効にするには、 [Service Delivery Expert に問い合わせてください](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication)。

Note

料金は、サービスが 48 時間以内に完全にオフになるまで続きます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-servers-overview"} -->
## サーバーのMicrosoft Defenderエキスパートの概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview
- Service: defender-experts-for-xdr
- Article date: 2026-05-18
- Summary: オンプレミスおよびマルチクラウド サーバー ワークロード用のマネージド検出および応答サービスであるサーバーのエキスパートMicrosoft Defenderについて説明します。

**適用対象:**

- [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)

Important

サーバーのMicrosoft Defenderエキスパートは、他のMicrosoft Defender製品とは別に販売され、**従量課金制の従量課金制メーターを使用します**。 Defender Experts for Servers の購入に関心がある場合は、Microsoft アカウントの担当者にお問い合わせください。 [クラウドの価格のMicrosoft Defenderについて詳しくは、こちらをご覧ください](https://azure.microsoft.com/pricing/details/defender-for-cloud/)。

Note

Defender Experts によって提供されるインシデント対応サービスは、Defender Experts サービス利用規約に基づき提供されます。

**Microsoft Defender Experts for Servers** は、Microsoft Defender [for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) によって保護されたオンプレミスおよびマルチクラウド サーバーに対してエキスパート主導のカバレッジを提供する、マネージド拡張検出および応答サービスです。 自動化と Microsoft のセキュリティ アナリストの専門知識を組み合わせることで、Microsoft Azure、アマゾン ウェブ サービス (AWS)、Google Cloud Platform (GCP) 全体のサーバー インフラストラクチャを対象とする脅威を検出して対応するのに役立ちます。

Defender Experts for Servers は、セキュリティ オペレーション センター (SOC) を脅威インテリジェンスと専用アナリスト サポートで強化し、次の作業を支援します。

- **重要なインシデントに焦点を当てます。** 専門家は、サーバー ワークロードに関連するインシデントとアラートに優先順位を付け、アラートの疲労を軽減し、チームの SOC 効率を高めます。
- **応答を自分の方法で管理します。** エキスパートは、インシデントに対応するための実用的でステップ バイ ステップのガイダンスを提供し、ユーザーに代わって行動するオプションを提供します。
- **必要なときに専門知識にアクセスします。** 調査を支援するために、Defender Experts にアクセスしてチームの容量を拡張します。
- **新たな脅威を先取りします。** 専門家は、比類のない脅威インテリジェンスと可視性によって知らされ、サーバー環境内の新たな脅威を積極的に探します。

### 前提条件とライセンス

Defender Experts for Servers は、個別に購入できるスタンドアロン サービスです。 [Microsoft Defender Experts MDR 登録は](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)必要ありません。 このサービスは個別に購入して使用できます。

組織にもエキスパート MDR Defenderがある場合、2 つのサービスは相互に補完します。 Defender Experts MDR は、より広範なMicrosoft Defender環境 (エンドポイント、電子メール、ID、クラウド アプリ) を対象としていますが、Defender Experts for Servers は、Defender for Cloudによって保護されたサーバー インフラストラクチャに対して専用のカバレッジを提供します。

この Defender Experts for Servers の使用を開始するには、次のものが必要です。

- **Microsoft Defender for Cloud の Defender for Servers プラン 1 またはプラン 2** を有効にする必要があります。
- Microsoft Entra ID P2

探しているカバレッジに応じて、Azure サブスクリプション、AWS アカウント、または GCP プロジェクトの Defender for Servers プランを有効にすることができます。

詳細については、「[Defender Experts の使用を開始する前](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-prerequisites)に」を参照してください。

### サービス機能

Defender Experts for Servers は、自動化と人間の専門知識を組み合わせて、サーバー ワークロードのマネージド セキュリティ操作を提供します。 このサービスには、次の機能が含まれています。

- **マネージド検出と応答:**エキスパート アナリストは、Microsoft Defender インシデント キューでサーバー関連のインシデントを管理し、お客様に代わってトリアージと調査を処理し、チームと協力してアクションを実行したり、対応を案内したりします。 詳細については、「 [マネージド検出と応答](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-managed-response)」を参照してください。
- **プロアクティブな脅威ハンティング:**[Microsoft Defenderエキスパートハンティング - サーバー](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)は、チームの脅威ハンティング機能を拡張し、サーバーを対象とする重大な脅威に優先順位を付けるために組み込まれています。

    Note

    Defenderエキスパートハンティング - サーバーはスタンドアロンのサービスオファリングとしても利用できます。 詳細については、Microsoft アカウントの担当者にお問い合わせください。
- **Defender エキスパートに質問する:**Microsoft Defender ポータルで [\[Defender Experts に問い合わせ](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-ask-experts)] を選択して、organizationが直面している脅威に関する専門家のアドバイスを得ます。
- **ライブ ダッシュボードとレポート:** 詳細な分析と組み合わせて、ユーザーに代わって操作を透過的に表示し、ノイズフリーで実用的な分析情報を得ることができます。 詳細については、「 [Defender Experts レポート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports)」を参照してください。
- **サード パーティ製ネットワーク信号エンリッチメント:** Palo Alto Networks、Fortinet、Zscaler からのサードパーティ製ネットワーク 信号を使用して Defender Experts のエクスペリエンスを強化し、攻撃のパスをより包括的に把握できます。 詳細については、「 [サードパーティのネットワーク信号エンリッチメント](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-third-party-enrichment)」を参照してください。

### サーバーとクラウドのワークロードカバレッジ

Defender Experts for Servers では、Defender for Servers 保護が Defender **for** Cloud で有効になっているテナント[内のすべての](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)サーバーが対象となります。 このカバレッジには、Defender for Endpoint がサーバーにインストールされている場合、Azure、AWS、GCP 全体のマルチクラウド サーバーが含まれます。

Defender for Servers プラン 1 とプラン 2 のすべてのアラートはスコープ内にあります。 調査に使用できるデータが限られているため、[DNS アラート](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/alerts-dns)はカバレッジから除外されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-experts/defender-experts-teams-app-permissions"} -->
## Teams での Microsoft Defender Experts アプリの構成 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-teams-app-permissions
- Service: defender-experts-for-xdr
- Article date: 2026-04-21
- Summary: Microsoft Defender Experts Teams のトラブルシューティング: アプリのインストール、アクセス許可、チャネルの可用性に関する問題をすばやく解決します。

**適用対象:**

- [Microsoft Defender エキスパート MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview)
- [Microsoft Defenderエキスパートハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)

Microsoft TeamsでMicrosoft Defender Experts アプリを設定または使用するときに問題が発生する可能性があります。 診断して解決するには、次のガイダンスを使用します。

### アプリ ポリシーのアクセス許可

Note

一部のスクリーンショットでは、例として Defender Experts MDR が使用されています。 特に明記されていない限り、Teams アプリのセットアップとトラブルシューティングの手順は、Defender Experts Hunting でも同じです。

Microsoft Defender Experts アプリは、既定でMicrosoft Teamsに使用できます。 ただし、一部の環境では、Teams のアプリ ポリシーのアクセス許可のためにアプリのインストールをブロックする制限がある場合があります。 Teams アプリのアクセス許可ポリシーをチェックする方法について説明します。

[Image: Defender Experts チャネルの通信制限の通知が表示された Teams のスクリーンショット。]

Defender Experts Teams チャネルに参加すると、*@Defender Experts* と入力して、チャネル内で Defender Experts ボットをメンションまたはタグ付けできます。 ボットが候補の一覧に表示されない場合、Teams のアクセス許可ポリシーによってアプリが機能しなくなる可能性があります。 詳細については、「[Defender Experts MDR との通信](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-communication)」を参照してください。

次のスクリーンショットは、不足しているボットの例です。

[Image: Defender Experts ボットのない Teams メンション リストのスクリーンショット。]

#### Teams アプリのアクセス許可ポリシーを確認する

**Teams のアクセス許可ポリシーが Defender Experts アプリの動作を妨げているかどうかを確認するには、次の手順に従います。**

1. Microsoft Teamsで、Teams ワークスペースで **[アプリ** ] を選択します。

    [Image: Teams ワークスペース ナビゲーションの [アプリ] アイコンのスクリーンショット。]
2. 検索ウィンドウに **「Defender Experts** 」と入力して、Defender Experts アプリを表示します。
3. [ **要求]** を選択して Defender Experts サービスを要求します。

    [Image: Microsoft Teamsの Defender Experts アプリ要求ページのスクリーンショット。]

**Teams アプリが既にインストールされていて、ポリシーの問題が発生した場合は、次の手順に従います。**

- Defender Experts **アプリの [アプリの管理** ] ページに移動し、[ **ユーザー要求** ] タブに移動します。詳細については、「 [アプリの管理 - Microsoft Teams管理センター](https://admin.teams.microsoft.com/policies/manage-apps/81769126-d9ed-4a77-a1e8-2ab8107adf03/user-requests)」を参照してください。

次の通知が表示された場合、Teams アプリのアクセス許可ポリシーを使用すると、Defender Experts アプリを使用できなくなります。

```text
This app is blocked in app permission policies. To approve a user's app request, review the app permission policies assigned to them and allow the app in any policies where it's blocked.
```

[Image: Teams でブロックされたアプリのアクセス許可ポリシー通知を示す Defender Experts アプリのスクリーンショット。]

#### Teams アプリのアクセス許可ポリシーを修正する

Defender Experts アプリの実行を停止する Teams アプリのアクセス許可ポリシーを修正するには、次のいずれかのオプションを使用します。

- Defender Experts アプリの実行をブロックするポリシーを変更する
- Defender Experts アプリを実行できる新しいポリシーを追加する

##### Defender Experts アプリの実行をブロックするポリシーを変更する

Defender Experts アプリをブロックするポリシーを変更するには、次の手順に従います。

1. [\[アプリのアクセス許可ポリシー\] ページに移動します](https://admin.teams.microsoft.com/policies/app-permission)。 詳細については、「 [アプリのアクセス許可ポリシー - 管理センター Microsoft Teams](https://learn.microsoft.com/ja-jp/microsoftteams/teams-app-permission-policies)」を参照してください。
2. 各ポリシーを確認して、 **Microsoft アプリ** が [特定のアプリを **許可し、他のすべてのアプリをブロックする]** に設定されているかどうかを確認します。

    [Image: [特定のアプリを許可し、他のすべてのアプリをブロックする] に設定されている Microsoft アプリ ポリシーのスクリーンショット。]
3. [ **アプリの追加] を選択します**。 パネルで Defender **Experts** を探し、[許可] を選択 **します**。

    [Image: Defender Experts アプリが [許可] に設定されている [アプリの追加] パネルのスクリーンショット。]

変更は 24 時間以内に有効になります。

##### Defender Experts アプリを実行できる新しいポリシーを追加する

新しいアプリアクセス許可ポリシーを追加するには、次の手順に従います。

1. **[アプリのアクセス許可ポリシー**] ページに移動し、[**追加**] を選択します。
2. パネルで、 **Defender Experts** を検索して選択し、[許可] を選択 **します**。

    [Image: Defender Experts が [許可] に設定されているアプリアクセス許可ポリシーのポップアップ パネルのスクリーンショット。]
3. 必要に応じて残りのフィールドに入力し、[保存] を選択 **します**。 このポリシーがユーザーのグループに対する場合は、チャネル内のすべてのメンバーがポリシーに割り当てられていることを確認します。 変更は 24 時間以内に有効になります。

### Teams チャネルを使用できない

管理応答またはハンティング通知チャネルがアーカイブまたは削除されている場合、更新プログラムを受信したり、Defender Experts とチャットしたりすることはできません。 詳細については、[削除されたチャネル](https://support.microsoft.com/office/archive-or-restore-a-channel-53c46491-a265-4391-a2a7-001c5026c9e5)を[アーカイブ](https://support.microsoft.com/office/delete-a-channel-in-microsoft-teams-973f9014-53db-4165-8ab4-365021fe36b7)または復元する方法に関するページを参照してください。

Teams アプリが削除された場合は、[&gt;&gt;] に移動して、Defender ポータルでもう一度再構成できます。

### 統合グループの作成を無効にする

organizationで Microsoft 365 統合グループの作成が無効になっている場合、Teams チャネルの作成が失敗する可能性があります。

Defender Experts チームのオンボード フローでは、オンボードを実行するユーザーに代わって Teams プロビジョニング中に Microsoft 365 統合グループを作成する必要があります。 統合グループの作成 (`EnableGroupCreation`) がテナントで無効になっている場合、Teams チームを作成することはできません。

組織のグループ設定を確認するには、次のいずれかの方法を使用します。

- **Graph エクスプローラーの使用:**[Graph APIリスト グループ設定](https://developer.microsoft.com/en-us/graph/graph-explorer?request=groupSettings&amp;method=GET&amp;version=v1.0&amp;GraphUrl=https://graph.microsoft.com)を使用して Microsoft 365 グループの設定を確認し、`EnableGroupCreation`設定が`false`に設定されているかどうかを判断します。
- **PowerShell の使用:**[Microsoft Graph PowerShell モジュール](https://learn.microsoft.com/ja-jp/previous-versions/microsoft-365/solutions/manage-creation-of-groups#step-2-run-powershell-commands)を使用して、テナント構成を表示および更新し、オンボード ユーザーがセットアップを再試行する前に統合グループを作成できるようにします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-threat-intelligence"} -->
## Microsoft Defenderにおける脅威インテリジェンス - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence
- Service: defender-xdr
- Article date: 2026-08-31
- Summary: Microsoft Defenderにおける脅威インテリジェンス体験について学びましょう。概要、インテルエクスプローラー、脅威分析レポート、エンティティページの脅威インテリジェンスなどが含まれます。

重要

一部の情報は、市販される前に大幅に変更される可能性があるリリース済み製品に関連しています。 Microsoft はここに示されている情報について、明示か黙示かを問わず、一切保証しません。

Microsoft Defenderポータルの脅威インテリジェンスは、Microsoftの脅威調査、組織からの脅威インテリジェンス、そしてMicrosoft Defender全体のセキュリティコンテキストを統合します。 脅威インテリジェンスを活用して新興の脅威を理解し、脅威アクターとそのインフラを調査し、組織への脅威の影響を評価し、脅威ハンティングやインシデント対応を支援しましょう。

### ISOCによる脅威インテリジェンス

統合セキュリティ運用センター (ISOC) を利用するお客様には、脅威インテリジェンス機能を使用するために [ISOCワークスペース](https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace) が必要です。

ISOCの適格要件については、[Microsoft DefenderのISOC](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)を参照してください。

このワークスペース要件はISOCにのみ適用され、ISOC体験以外の脅威インテリジェンス能力の要件については説明していません。

### Defender ポータルでの脅威インテリジェンス エクスペリエンス

脅威インテリジェンスは主に2つの体験、 **概要** と **インテルエクスプローラー**に分類されます。

#### [概要] ページ

**概要**を使って、組織に関連する脅威をレビューしてください。

[Image: 脅威インテリジェンスの概要とエグゼクティブサマリー、最新脅威、および高インパクトの脅威を示すスクリーンショット。]

概要には以下が含まれます:

- **エグゼクティブサマリー** - 脅威インテリジェンスブリーフィングエージェントによって生成された要約を確認します。
- **最新の脅威** - 最近公開および更新された脅威をレビューしてください。
- **高インパクトの脅威** - 組織に最も大きな影響を与える脅威を特定します。
- **最も露出度の高い脅威** - 組織が最も大きなリスクにさらされている脅威を特定します。
- **脅威記事** - 攻撃パターン、脅威アクター、キャンペーン、ツール、脆弱性、レポートなど、Microsoft の脅威インテリジェンスコンテンツを閲覧できます。

また、最新の脅威インテリジェンスに関する情報を得るためにメール通知を設定することも可能です。

#### Intel エクスプローラー

**Intel Explorer**を使って、Microsoftや貴組織の脅威インテリジェンスソースからの脅威インテリジェンスを検索、フィルタリング、調査しましょう。

[Image: Intelエクスプローラーの脅威インテリジェンス検索、フィルター、カテゴリ、結果のスクリーンショット。]

脅威インテリジェンスは以下のタイプで閲覧できます:

- Campaigns
- インジケーター
- 攻撃パターン
- アイデンティティーズ
- 脅威主体
- ツール
- 脆弱性
- レポート

キーワード検索や、ターゲット産業、ターゲット地域、ソースなどのフィルターを使って結果を絞り込みましょう。 また、選択した脅威インテリジェンスの種類に特化したフィルターを適用することも可能です。

脅威分析レポートはIntelエクスプローラーで直接利用可能です。

詳細については [、「Intel Explorerで脅威インテリジェンスを探る」](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intelligence-explorer)をご覧ください。

### エンティティページにおける脅威インテリジェンスを調査する

IPアドレス、ドメイン、URL、ファイルのエンティティページは**、Threat Intelligence Insights**タブを通じてMicrosoft Threat Intelligenceのデータで強化されます。これらのエンリッチメントは、評判データ、帰属された脅威レポート、サンドボックス分析結果、インフラストラクチャ関係データをエンティティページに直接表示します。

詳細については、「 [エンティティ ページで脅威インテリジェンスを表示する](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-threat-intelligence)」を参照してください。

### 脅威分析レポート

脅威分析レポートは、Microsoftのセキュリティ研究者による新興脅威、脅威アクターやキャンペーン、攻撃手法、脆弱性、マルウェアおよびその他のセキュリティ脅威に関する研究と分析を提供します。

レポートには環境データも組み込まれ、脅威が組織に影響を及ぼしているか、適切な保護措置が整っているかを理解するのに役立ちます。

詳細については、[Microsoft Defenderの脅威分析レポート](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)をご覧ください。

### DefenderでMicrosoft Copilotを脅威インテリジェンスに使う

Microsoft Copilot in Microsoft Defenderは、Microsoft Security [Copilot](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot)の機能をDefenderポータルのサポート脅威インテリジェンス体験に取り入れます。 Copilotを使って脅威インテリジェンスを要約し、組織の露出度に基づいて脅威の優先順位をつけ、脅威アクター、ツール、脆弱性、その他の脅威についてさらに学びましょう。

詳細は「[脅威インテリジェンスのためのMicrosoft Security Copilot」](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-and-defender-threat-intelligence)をご覧ください。

### 脅威インテリジェンスにはProject Perceptionを活用してください

もし組織がProject Perceptionにアクセスできるなら、Threat Intelligence Agentを使って脅威インテリジェンスを分析し、それを環境にとって実践的な洞察に変えましょう。 エージェントは指標や脅威アクター情報を抽出し、手法をMITRE AT&CKにマッピングし、組織への脅威関連性を評価し、KQLハンティングクエリを生成します。

詳細は「 [脅威インテリジェンスエージェント](https://learn.microsoft.com/ja-jp/security/agentic-security/threat-intelligence-agent)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/defender-xdr-custom-reports"} -->
## Microsoft Graph セキュリティ API と Power BI を使用してカスタム Microsoft Defender XDR レポートを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/defender-xdr-custom-reports
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Graphセキュリティ API データを使用して、Power BIでカスタム Microsoft Defender XDR レポートを作成します。 セキュリティ データをインポート、フィルター処理、パラメーター化して SOC 効率ダッシュボードを作成する方法について説明します。

セキュリティプロフェッショナルがデータを視覚化できるようにすると、ノイズの下に潜んでいる可能性のある複雑なパターン、異常、傾向をすばやく認識できます。 視覚化により、SOC チームは脅威を迅速に特定し、情報に基づいた意思決定を行い、organization全体で分析情報を効果的に伝えることができます。

Microsoft Defenderセキュリティ データを視覚化するには、複数の方法があります。

- Microsoft Defender ポータルでの組み込みレポートの移動。
- すべての Defender 製品向けの事前構築済みテンプレートを使用して Microsoft Sentinel のワークブックを使用する（Microsoft Sentinel との統合が必要）。
- 高度なハンティングでレンダー関数を適用する。
- Power BI を使用して既存のレポート機能を拡張する。

この記事では、Microsoft Graph セキュリティ API を使用して、Power BI でサンプルの Security Operations Center (SOC) 効率ダッシュボードを作成します。 私たちはユーザーコンテキストでMicrosoft GraphセキュリティAPIにアクセスするため、アラートやインシデントデータを閲覧するには[必要なRBAC権限](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)が必要です。

注:

**次の例は、新しい MS Graph セキュリティ API に基づいています**。 詳細については、「 [Microsoft Graph セキュリティ API を使用する」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

### Power BI へのデータのインポート

次の手順では、アラート データMicrosoft Defender Power BIに取り込む方法を示します。

1. Microsoft Power BI Desktopを開きます。
2. **データを取得 &gt; 空白のクエリ** を選択します。
3. [**詳細エディター**] を選択します。

    [Image: Power BI Desktopで新しいデータ クエリを作成する方法を示すスクリーンショット。]
4. クエリに貼り付ける:

    ```console
    let
        Source = OData.Feed("https://graph.microsoft.com/v1.0/security/alerts_v2", null, [Implementation="2.0"])
    in
        Source
    ```
5. **[完了]** を選択します。
6. 資格情報の入力を求められたら、[ **資格情報の編集**] を選択します。

    [Image: API 接続の資格情報を編集する方法のスクリーンショット。]
7. [ **組織アカウント] &gt; [サインイン] を選択します**。

    [Image: 組織アカウント認証ウィンドウのスクリーンショット。]
8. Microsoft Defender XDRインシデント データへのアクセス権を持つアカウントの資格情報を入力します。
9. **[接続]** を選択します。

これで、クエリの結果がテーブルとして表示され、その上に視覚化の構築を開始できます。

ヒント

インシデント、高度なハンティング、セキュリティ スコアなど、他の形式の Microsoft Graph セキュリティ データを視覚化する場合は、「 [Microsoft Graph セキュリティ API の概要](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)」を参照してください。

### Power BI Microsoft Defender XDRレポート データをフィルター処理する

Microsoft Graph APIは、フィルタリングやページ付けのためのOpen Data Protocol(OData)クエリプロトコルをサポートしているため、ユーザーはページ化や次のページへの要求を気にする必要がありません。 ただし、高負荷環境では、読み込み時間を短縮するためにデータをフィルタリングすることが不可欠です。

Microsoft Graph APIでは[、クエリ パラメーター](https://learn.microsoft.com/ja-jp/graph/filter-query-parameter)がサポートされています。 レポートで使用されるフィルターの例を次に示します。

- 以下のクエリは相対的なルックバック日を計算し、過去3日間のMicrosoft Graphからの最近のアラートを取得します。 大量のデータを持つ環境でこのクエリを使用すると、数百メガバイトのデータが読み込まれる可能性があります。 このハードコーディングされたアプローチを使用すると、レポートを開くとすぐに、過去 3 日間の最新のアラートをすばやく表示できます。

    ```console
    let
        AlertDays = "3",
        TIME = "" & Date.ToText(Date.AddDays(Date.From(DateTime.LocalNow()), -AlertDays), "yyyy-MM-dd") & "",
        Source = OData.Feed("https://graph.microsoft.com/v1.0/security/alerts_v2?$filter=createdDateTime ge " & TIME & "", null, [Implementation="2.0"])
    in
        Source
    ```
- 日付範囲にわたってデータを収集する代わりに、YYYY-MM-DD 形式を使用して日付を入力することで、より正確な日付にわたってアラートを収集できます。

    ```console
    let
        StartDate = "YYYY-MM-DD",
        EndDate = "YYYY-MM-DD",
        Source = OData.Feed("https://graph.microsoft.com/v1.0/security/ alerts_v2?$filter=createdDateTime ge " & StartDate & " and createdDateTime lt " & EndDate & "", null, [Implementation="2.0"])
    in
        Source
    ```
- 履歴データが必要な場合 (たとえば、1 か月あたりのインシデント数を比較するなど)、日付によるフィルター処理はオプションではありません (可能な限り前に戻る必要があるため)。 この場合、以下のクエリは日付パラメータを用いてMicrosoft Graphからアラートを取得し、id、title、severity、createdDateTimeなどのキーフィールドのみを選択してデータ量を減らします。

    ```console
    let
        Source = OData.Feed("https://graph.microsoft.com/v1.0/security/alerts_v2?$filter=createdDateTime ge " & StartLookbackDate & " and createdDateTime lt " & EndLookbackDate &
    "&$select=id,title,severity,createdDateTime", null, [Implementation="2.0"])
    in
        Source
    ```

### Power BIでレポート パラメーターを作成する

コードに対して常にクエリを実行して時間枠を調整する代わりに、パラメーターを使用して、レポートを開くたびに開始日と終了日を設定します。

1. **[クエリ エディター**] に移動します。
2. **パラメーターの管理**&gt;**新規パラメーター**を選択します。
3. 目的のパラメーターを設定します。

    次の例では、開始日と終了日の 2 つの異なる時間枠を使用します。

    [Image: Power BI でパラメーターを管理する方法のスクリーンショット。]
4. クエリからハードコーディングされた値を削除し、StartDateとEndDateの変数名がパラメータ名に対応していることを確認してください。 以下のパラメータ化されたクエリは、StartDateおよびEndDateパラメータで定義された日付範囲内で作成されたインシデントを取得します。

    ```console
    let
        Source = OData.Feed("https://graph.microsoft.com/v1.0/security/incidents?$filter=createdDateTime ge " & StartDate & " and createdDateTime lt " & EndDate & "", null, [Implementation="2.0"])
    in
        Source
    ```

### カスタム Microsoft Defender XDR レポートを確認する

Microsoft Defenderのアラートおよびインシデントデータが照会されパラメータが設定されたら、レポートを確認できます。 Power BI テンプレート (.pbit) ファイルの最初の起動時に、StartDate パラメーターと EndDate パラメーターを指定するように求められます。

[Image: Power BI テンプレート パラメーター プロンプト ウィンドウのスクリーンショット。]

ダッシュボードには、SOC 分析情報を提供するための 3 つのタブが用意されています。 最初のタブには、(選択した期間に応じて) すべての最近のアラートの概要が表示されます。 最初のタブは、検出源、重大度、総アラート数、平均解決時間ごとに分解されたアラート詳細を用いて、アナリストが環境のセキュリティ状態を明確に理解するのに役立ちます。

[Image: 結果の Power BI レポートの [アラート] タブのスクリーンショット。]

2 番目のタブでは、インシデントとアラート全体で収集された攻撃データに関するより多くの分析情報が提供されます。 2つ目のタブは、実行される攻撃の種類と、それが敵対者の戦術や手法を分類する知識ベースである [MITRE AT&CKフレームワーク](https://attack.mitre.org/)への対応について、より広い視点を提供します。

[Image: 結果の Power BI レポートの [分析情報] タブのスクリーンショット。]

### Power BI ダッシュボードのサンプル

詳細については、 [Power BI レポート テンプレートのサンプル ファイルに関するページを](https://download.microsoft.com/download/0/1/6/01686830-b4e4-4cc1-af5b-7e07eab3ff55/defender-xdr-soc-overview.zip)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/deploy-configure-m365-defender"} -->
## Microsoft Defender XDR のセットアップ ガイド - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/deploy-configure-m365-defender
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: オンライン セットアップ ガイドを使用してMicrosoft Defender XDRをデプロイして構成する方法について説明します

Microsoft Defender XDR展開のセットアップ ガイドでは、テナント、アプリ、サービスのセキュリティ制御を計画および展開するためのカスタマイズされたガイダンスとリソースが提供されます。

すべてのセットアップ ガイドは、[Microsoft 365 管理センター](https://go.microsoft.com/fwlink/?linkid=2224913)と [Microsoft 365 セットアップ ポータル](https://go.microsoft.com/fwlink/?linkid=2230646)で使用できます。

### セットアップ ガイド

管理センターのセットアップ ガイドでは、管理者または管理センターへのアクセス権を持つ他のロールとして Microsoft 365 テナントへの認証が必要ですが、Microsoft 365 セットアップ ポータルのガイドには誰でもアクセスできます。 次の表に、各ガイドの両方の場所へのリンクを示します (使用可能な場合)。

| Defender | デプロイ ガイドの説明 | [セットアップ ポータル](https://go.microsoft.com/fwlink/?linkid=2220880)のリンク | [管理 センター](https://go.microsoft.com/fwlink/?linkid=2224913)のリンク |
| --- | --- | --- | --- |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | エンタープライズ ネットワークが高度な脅威を防止、検出、調査、対応するのに役立つ手順を提供します。 組織の脆弱性について十分な情報に基づいて評価し、どの展開パッケージと構成方法が最適かを判断します。 **注**: Microsoft Defender for Endpointには Microsoft ボリューム ライセンスが必要です。 | [リンク](https://go.microsoft.com/fwlink/?linkid=2223155) | [リンク](https://go.microsoft.com/fwlink/?linkid=2224785) (サインインが必要な場合があります) |
| Microsoft Defender for Office 365 | organizationのニーズに合わせて Defender for Office 365計画を準備して特定するのに役立つリソースと情報を提供します。 | [リンク](https://go.microsoft.com/fwlink/?linkid=2222971) | [リンク](https://go.microsoft.com/fwlink/?linkid=2224784) (サインインが必要な場合があります) |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | デプロイと管理に関するガイダンスに従って、Cloud Discovery ソリューションを簡単に設定できます。 Cloud Discovery を使用すると、サポートされているセキュリティ アプリを統合し、トラフィック ログを使用して、organizationが使用するクラウド アプリを動的に検出して分析します。 また、リスクの高い使用を識別するための脅威検出ポリシー、アクセスを定義するための情報保護ポリシー、アクティビティを監視するためのリアルタイム セッション制御など、Defender for Cloud Apps ソリューションで使用できる機能を設定します。 これらの機能を使用すると、環境の可視性が強化され、データの移動を制御し、分析を行って、すべての Microsoft およびサード パーティのクラウド サービスにわたるサイバー脅威を特定して対処できます。 | [リンク](https://go.microsoft.com/fwlink/?linkid=2222969) | [リンク](https://go.microsoft.com/fwlink/?linkid=2224814) (サインインが必要な場合があります) |
| Microsoft Defender for Identity | オンプレミスのユーザー ID を侵害する可能性がある高度な脅威を特定、検出、調査するためのセキュリティ ソリューションのセットアップ ガイダンスを提供します。 これには、不審なユーザー アクティビティの検出や、organizationに対する悪意のあるインサイダー アクションの検出が含まれます。 Defender for Identity インスタンスを作成し、organizationのオンプレミスの Active Directoryに接続し、センサー、アラート、通知を設定し、独自のポータル設定を構成します。 | [リンク](https://go.microsoft.com/fwlink/?linkid=2222970) | [リンク](https://go.microsoft.com/fwlink/?linkid=2224783) (サインインが必要な場合があります) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/deploy-content-integrated-security-operations"} -->
## Microsoft Defender で ISOC を使って、コンテンツをコードとしてデプロイする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/deploy-content-integrated-security-operations
- Service: microsoft-sentinel
- Article date: 2026-11-15
- Summary: CI/CD を使用して、リポジトリ接続を使用し、セキュリティ コンテンツをワークスペースまたはテナント スコープの Microsoft Defender XDR にデプロイする方法について説明します。

Microsoft Defender の統合セキュリティ運用センター(ISOC)でリポジトリを使用し、継続的インテグレーションおよび継続的デリバリー(CI/CD)を用いてセキュリティコンテンツを管理・展開します。

リポジトリ接続はターゲットベースのデプロイ モデルをサポートしています。 テナント構成に応じて、コンテンツをワークスペース (ISOC または Microsoft Sentinel) にデプロイするか、サポートされている Defender レベルのコンテンツをテナント範囲で Microsoft Defender XDR にデプロイできます。

ワークスペースターゲット接続は既存のワークスペースコンテンツタイプおよびサポートされているDefenderレベルのコンテンツをサポートします。 テナントターゲット接続は Defender ワークブックとカスタム検出をサポートしています。

Microsoft Defender ポータルまたは対応している外部ソース コントロール リポジトリからコンテンツを管理できます。 リポジトリで行われた更新は、選択したターゲットに自動的に展開されます。

### 前提条件

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- ワークスペースターゲット接続の場合、リソース グループ内にある[ISOC ワークスペース](https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace)または既存のMicrosoft Sentinelワークスペースがあり、そのリソース グループで**Owner**ロールを持っている必要があります。 テナントターゲット接続には、ワークスペースは必要ありません。
- 初期のCI/CD設定では、Microsoft Entra IDで**グローバル管理者**の役割があります。
- デプロイするカスタム コンテンツ ファイルは、選択したデプロイ ターゲットでサポートされている形式です。 サポートされている形式については、「 [リポジトリのコンテンツを計画する」を参照してください](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-content#plan-your-repository-content)。
- 接続の作成に使用するアカウントは、ホーム テナントにあります。 B2Bゲストアカウントや委任アクセスなどの外部アイデンティティはサポートされていません。
- **(カスタム検出および Defender ワークブック)**あなたは ISOC 適格ライセンス、または Microsoft Defender XDR を含む同等のライセンスを持っています。 詳細については、「 [カスタム検出ルールをコードとしてデプロイする](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-content#deploy-custom-detection-rules-as-code-preview)」を参照してください。

#### GitHub の前提条件

GitHubに接続する前に、以下のことを確認してください:

- あなたはGitHubリポジトリに**Collaborator**アクセス権を持っています。
- GitHub Actionsは有効です。

#### Azure DevOps の前提条件（ワークスペースのみ）

Azure DevOpsに接続する前に、以下のことを確認してください:

- **Project管理者**はAzure DevOpsリポジトリへのアクセス権を持っています。
- Azure DevOpsの[アプリケーション接続ポリシー](https://learn.microsoft.com/ja-jp/azure/devops/organizations/accounts/change-application-access-policies#manage-a-policy)では、OAuthを通じたサードパーティのアプリケーションアクセスが有効になっています。
- Azure DevOps接続はISOCワークスペースと同じテナント内にあります。

展開可能なコンテンツタイプの詳細については、「 [リポジトリコンテンツの計画](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-content#plan-your-repository-content)」をご覧ください。

### サポートされている展開対象とコンテンツタイプ

リポジトリ接続を作成する際は、コンテンツを展開したいターゲットを選択します。

| 展開ターゲット | サポートされているコンテンツ |
| --- | --- |
| **Workspace** | 既にサポートされている Microsoft Sentinel ワークスペースコンテンツ、カスタム検出、および Defender ワークブック |
| **Defender XDR** | カスタム検出と Defender ワークブック |

利用可能なコンテンツタイプは、選択した展開ターゲットおよびテナントの適格性に基づいてフィルタリングされます。

#### ワークスペースターゲット接続

ワークスペースターゲット接続を使用して、ISOC ワークスペースまたは既存の Microsoft Sentinel ワークスペースにコンテンツを展開します。

ワークスペースターゲット接続は、既存の Microsoft Sentinel リポジトリ コンテンツのタイプおよび Defender レベルのコンテンツをサポートします。

#### テナントを対象とした接続

Defender XDR ターゲットを使用して、テナントスコープでサポートされているコンテンツを展開します。

テナントターゲット接続は Defender ワークブックやカスタム検出をサポートします。 この展開対象には ISOC または Microsoft Sentinel ワークスペースは必要ありません。

ワークスペースを持たない対象テナントの場合、Defender XDR のみが利用可能な展開ターゲットです。

### リポジトリを接続する

この手順を使用して、ワークスペースまたは Microsoft Defender XDR の展開ターゲット用のリポジトリ接続を作成します。 利用可能なターゲットは、テナント構成によって異なります。

各接続は、選択したターゲットがサポートするコンテンツのタイプをデプロイできます。 ワークスペースターゲット接続は、分析ルール、オートメーションルール、カスタム検出ルール、ハンティングクエリ、パーサー、プレイブック、ワークブックなど、既存のワークスペースコンテンツタイプをサポートします。 テナントターゲット接続は Defender ワークブックやカスタム検出をサポートします。

詳細については、「[Microsoft Sentinelのコンテンツとソリューションについて](https://learn.microsoft.com/ja-jp/azure/sentinel/sentinel-solutions)」を参照してください。

同じリポジトリとブランチで重複した接続を単一のワークスペース内で作成することはできません。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. 接続に使う資格情報でソース管理アプリケーションにサインインしていることを確認してください。
3. Defender ポータルで、**[コンテンツ管理]**&gt;**[リポジトリ]** を選択します。
4. **[新規追加]** を選択します。
5. 「 **新しいデプロイメント接続を作成** 」ページで、接続名を入力してください。
6. 接続の説明を入力します。
7. **ソースコントロール**から、接続したいリポジトリタイプを選択します。
8. **[承認]** を選択します。
9. ソース コントロール プロバイダーについて、次の手順を完了してください:

## [GitHub](#tab/github)
1. 入力を求められたら、GitHub 資格情報を入力します。

        接続を初めて追加すると、Microsoft Sentinel への接続を承認するように求められます。 同じブラウザですでにGitHubアカウントにサインインしている場合、GitHubの認証情報は自動的に入力されます。
    2. **リポジトリ**で接続したいリポジトリを選択します。
    3. [ **リポジトリの追加] を選択します**。

        リポジトリに初めて接続すると、新しいブラウザウィンドウやタブが開き、**Azure-Sentinel**アプリのインストールを促します。
    4. GitHubで**Azure-Sentinel**アプリをインストールしたいリポジトリを選択します。
    5. **Azure-Sentinel**アプリをインストールしてください。
    6. 「 **新しいデプロイメント接続を作成** 」ページに戻る。
    7. **[ブランチ]**から、接続したいブランチを選択します。
    8. **Target** から、デプロイ先を選択します：

        - ISOC または Microsoft Sentinel のワークスペースにコンテンツをデプロイするための**ワークスペース**。
        - **Defender XDR** を使用して、テナントスコープでサポートされている Defender レベルのコンテンツを展開します。

        テナントに ISOC または Microsoft Sentinel ワークスペースがない場合、テナントが ISOC の対象であれば、利用可能なのは Defender XDR ターゲットのみです。
    9. **コンテンツタイプ**から、展開したいコンテンツの種類を選択します。 利用可能なコンテンツタイプは、選択したターゲットに基づいてフィルタリングされます。

        パーサーもハンティングクエリも、 **保存** 検索APIを使ってコンテンツを展開します。 これらのコンテンツタイプのうち1つを選択し、ブランチにもう1つのタイプが含まれている場合、両方のコンテンツタイプが展開されます。

        その他のコンテンツタイプについては、選択したコンテンツタイプのみが展開されます。
    10. **を選択して**を作成します。

        例えば次が挙げられます。

        [Image: 新しい GitHub リポジトリ接続のスクリーンショット。]

## [Azure DevOps (ワークスペースのみ)](#tab/azure-devops)
Azure DevOpsは現在のAzure認証情報を使って自動的に認証します。

    1. Microsoft Defenderから接続している同じAzure DevOpsテナントに承認されていることを確認してください。
    2. 組織**から、**Azure DevOps組織を選択します。
    3. **Project**から、あなたのprojectを選択します。
    4. **リポジトリ**からリポジトリを選択してください。
    5. **Branch**から、ISOCワークスペースに接続したいブランチを選択します。
    6. コンテンツ **タイプ**から、展開したいコンテンツを選択します。

        パーサーもハンティングクエリも、 **保存** 検索APIを使ってコンテンツを展開します。 これらのコンテンツタイプのうち1つを選択し、ブランチにもう1つのタイプが含まれている場合、両方のコンテンツタイプが展開されます。

        その他のコンテンツタイプについては、選択したコンテンツタイプのみが展開されます。
    7. **を選択して**を作成します。

        例えば次が挙げられます。

        [Image: 新しい Azure DevOps リポジトリ接続のスクリーンショット。]

---

接続を作成すると、リポジトリに新しいワークフローまたはパイプラインが生成されます。 リポジトリからサポートされているコンテンツは、選択したワークスペースまたは Defender XDR テナントレベルのターゲットに展開されます。

展開時間は、展開するコンテンツの量によって異なる場合があります。

### デプロイの状態を表示する

GitHubでデプロイ状況を見るには:

1. GitHubでリポジトリを開きます。
2. **[Actions](https://learn.microsoft.com/ja-jp/defender-xdr/アクション)** タブを選択します。
3. ワークフロー `.yaml` ファイルを選択して、デプロイログやエラーメッセージを表示してください。

Azure DevOpsのデプロイメントステータスを見るには:

1. Azure DevOpsでリポジトリを開きます。
2. **パイプライン** タブを選択してください。

展開完了後:

- ワークスペースレベルのコンテンツは、Defender ポータル内の対応する Microsoft Sentinel エクスペリエンスに表示されます。
- Defender レベルのコンテンツは対応する Microsoft Defender エクスペリエンスに表示されます。
- **リポジトリ** ページの接続の詳細には、接続の状態、前回のデプロイ時刻、デプロイ ログへのリンクが表示されます。

リポジトリ ページには、アクセスできるワークスペースに関するリポジトリのデプロイ状態をまとめて表示できるビューがあります。 各ワークスペースを個別に選択せずにデプロイ状態を確認できます。

例えば次が挙げられます。

[Image: デプロイ ログと状態を示したリポジトリ接続のスクリーンショット。]

デフォルトでは、ワークフローは前回のデプロイ以降に修正されたコンテンツのみをデプロイします。 この動作は、デプロイメントトリガーを変更したり、スマートデプロイメントをオフにしたり、特定のルートフォルダにデプロイを制限したりすることでカスタマイズできます。

詳細については、「 [リポジトリ展開のカスタマイズ](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-deploy)」をご覧ください。

### コンテンツの編集

リポジトリ接続を作成した後は、Microsoft Defenderで直接編集するのではなく、リポジトリ内の関連コンテンツを編集してください。

Microsoft Defenderでデプロイされたコンテンツを編集した場合、更新されたコンテンツをソース管理リポジトリにエクスポートしてください。 そうでなければ、次にリポジトリからコンテンツがデプロイされた際に変更が上書きされる可能性があります。

### コンテンツを削除する

リポジトリからコンテンツを削除しても、選択したターゲットに以前に展開されたコンテンツが自動的に削除されるわけではありません。

リポジトリを通じて展開されたコンテンツを削除するには:

1. リポジトリからコンテンツを削除してください。
2. 対応するデプロイ済みコンテンツを、関連する Microsoft Sentinel または Microsoft Defender のエクスペリエンスから削除します。

ソース名でフィルタリングすることで、リポジトリから配布されたコンテンツを特定できます。

[Image: リポジトリのソース名でフィルタリングされた分析ルールのスクリーンショット。]

### リポジトリ接続を削除する

リポジトリ接続を削除すると、選択したターゲットへの今後のコンテンツ展開が停止されます。 以前に展開されたコンテンツは、展開対象のまま残ります。

Bicepファイルを使用するには、リポジトリ接続が2024年11月1日より新しいものでなければなりません。 古い接続を削除して再作成し、更新してください。

リポジトリ接続を削除するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **コンテンツ管理**&gt;**リポジトリ**を選択します。
3. 削除したい接続を選択してください。
4. **を選択して、**を削除します。
5. **[はい]** を選択して、削除を確認します。

接続を削除した後も、以前に展開したコンテンツは対応するワークスペースまたは Microsoft Defender エクスペリエンスに残ります。 接続を解除した後に追加されたコンテンツはデプロイされません。

接続を解除した際にエラーが発生した場合は、ソース管理リポジトリを確認し、関連するGitHubワークフローやAzure DevOpsパイプラインが削除されているか確認してください。

#### GitHub リポジトリからMicrosoft Sentinel アプリを削除する

GitHubリポジトリからMicrosoft Sentinelアプリを削除する前に、Microsoft Defenderの**リポジトリ**ページから関連するすべての接続を削除してください。

各Microsoft Sentinelアプリのインストールには、接続の追加・削除時に使われる固有のIDがあります。 IDが欠落または変更されている場合は、リポジトリページから接続を削除し、ワークフローをGitHubリポジトリから手動で削除して、今後のコンテンツ展開を防ぎましょう。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/deploy-supported-services"} -->
## Microsoft Defender XDRでサポートされているサービスをデプロイする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/deploy-supported-services
- Service: defender-xdr
- Article date: 2025-04-25
- Summary: Microsoft Defender XDRと統合される Microsoft セキュリティ サービス、そのライセンス要件、展開手順について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)は、さまざまな Microsoft セキュリティ サービスを統合して、高度な攻撃に対して一元的な検出、防止、調査機能を提供します。 この記事では、サポートされているサービス、そのライセンス要件、1 つ以上のサービスの展開に関連する利点と制限事項、およびそれらを個別に完全に展開する方法へのリンクについて説明します。

### サポートされているサービス

Microsoft 365 E5、E5 セキュリティ、A5、または A5 セキュリティ ライセンス、または有効なライセンスの組み合わせにより、サポートされている次のサービスにアクセスでき、Microsoft Defenderを使用できます。 [ライセンス要件を確認する](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)

| サポートされているサービス | 説明 |
| --- | --- |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | 強力な行動センサー、クラウド分析、脅威インテリジェンスを中心に構築されたエンドポイント保護スイート |
| Microsoft Defender for Office 365 | メールやその他のコラボレーション ツールを含む、Office 365のアプリとデータの高度な保護 |
| Microsoft Defender for Identity | 相関 Active Directory シグナルを使用して、高度な脅威、侵害された ID、悪意のあるインサイダーから防御する |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | Microsoft および Microsoft 以外のクラウド サービス全体のサイバー脅威を特定して対処する |

### デプロイされたサービスと機能

Microsoft Defenderでは、サポートされるサービスをデプロイする際の可視性、相関関係、修復が向上します。

#### 完全展開の利点

Microsoft Defenderの完全な利点を得るには、サポートされているすべてのサービスをデプロイすることをお勧めします。 ここでは、完全な展開の主なメリットをご紹介します。

- インシデントは、使用可能なすべてのセンサーとサービス固有の分析機能からのアラートとイベント信号に基づいて識別され、関連付けられます
- 自動調査と修復 (AIR) プレイブックは、デバイス、メールボックス、ユーザー アカウントなど、さまざまな種類のエンティティに適用されます
- より包括的な高度なハンティング スキーマを、デバイス、メールボックス、およびその他のエンティティからのイベントデータとエンティティ データに対して照会できます

#### 限定的なデプロイ シナリオ

デプロイするサポートされている各サービスは、非常に豊富な生信号と相関情報のセットを提供します。 デプロイが制限されている場合でも、Microsoft Defender機能がオフになるわけではありませんが、エンドポイント、アプリ、データ、ID 全体で包括的な可視性を提供する機能が影響を受けています。 同時に、修復機能は、デプロイしたサービスによって管理されるエンティティにのみ適用されます。

次の表に、サポートされている各サービスが追加のデータを提供する方法、データを関連付けることで追加の分析情報を取得する機会、改善された修復と応答の機能を示します。

| サービス | データ (相関情報 & シグナル) | 修正 & 対応範囲 |
| --- | --- | --- |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | - エンドポイントの状態と生のイベント- ウイルス対策、EDR、攻撃面の削減など、エンドポイントの検出とアラート- エンドポイントで観察されるファイルやその他のエンティティに関する情報 | エンドポイント |
| Microsoft Defender for Office 365 | - メールとメールボックスの状態および未加工のイベント- Email、添付ファイル、リンクの検出 | -メールボックス- Microsoft 365 アカウント |
| Microsoft Defender for Identity | - 認証イベントを含む Active Directory シグナル- ID 関連の動作検出 | ID 情報 |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | - 承認されていないクラウド アプリとサービスの検出 (シャドウ IT)- クラウド アプリへのデータの公開- クラウド アプリに関連付けられている脅威アクティビティ | クラウド アプリ |

### サービスの展開

各サービスを展開するには、通常、テナントへの事前設定といくつかの初期構成が必要です。 これらのサービスを展開する方法については、次のテーブルを参照してください。

| サービス | プロビジョニング手順 | 初期構成 |
| --- | --- | --- |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | [Microsoft Defender for Endpoint 展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide) | *事前設定の手順を確認する* |
| Microsoft Defender for Office 365 | *なし、Office 365 で事前設定済み* | [Office 365保護ポリシーの Defender を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-protection-policies) |
| Microsoft Defender for Identity | [クイックスタート: Microsoft Defender for Identity インスタンスを作成する](https://learn.microsoft.com/ja-jp/azure-advanced-threat-protection/install-atp-step1) | *事前設定の手順を確認する* |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | *なし* | [クイックスタート: Microsoft Defender for Cloud Apps の使用を開始する](https://learn.microsoft.com/ja-jp/cloud-app-security/getting-started-with-cloud-app-security) |

サポートされているサービスをデプロイしたら、[Microsoft Defender XDRを有効にします](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/developer-faq"} -->
## ソフトウェア開発者の FAQ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/developer-faq
- Service: defender-xdr
- Article date: 2022-03-18
- Summary: このページでは、ソフトウェア開発者から受け取る一般的な質問に対する回答を提供します。

このページでは、ソフトウェア開発者から受け取る一般的な質問に対する回答を提供します。 マルウェアまたは誤って検出されたファイルの送信に関する一般的なガイダンスについては、提出ガイドを参照してください。

### Microsoft は既知のリストまたは誤検知防止プログラムのファイルを受け入れますか?

いいえ。 ソフトウェア開発者からのこれらの要求は受け入れられません。 信頼されたルート機関によって発行されたデジタル証明書を使用して、一貫した方法でプログラムのファイルに署名する開発者は、研究チームがプログラムのソースをすばやく特定し、以前に得た知識を適用するのに役立ちます。 場合によっては、プログラムが既知のリストにすばやく追加される可能性があります。 信頼性の高い発行元の一覧にデジタル証明書を追加する頻度ははるかに低くなります。

### 自分のプログラムが検出されたことに異議を申し立てるにはどうすればよいですか?

問題のファイルをソフトウェア開発者として送信します。 提出が最終的に決定されるまで待ちます。

提出の決定に満足していない場合は、提出結果に記載されている開発者連絡先フォームを使用して Microsoft にアクセスしてください。 お客様が提供した情報は、必要に応じてさらに調査するために使用されます。

Microsoft が [マルウェアと望ましくない可能性のあるアプリケーション (PUA) を識別する方法](https://learn.microsoft.com/ja-jp/defender-xdr/criteria)について、すべてのソフトウェア ベンダーと開発者に読んでもらうようお勧めします。

### Microsoft がプログラムのコピーを求めているのはなぜですか?

コピーの提供は、分析に役立ちます。 [Microsoft Active Protection Service (MAPS)](https://www.microsoft.com/msrc/mapp) の参加者は、これらの要求を受け取る場合があります。 システムがファイルを受信して処理した後、要求は停止します。

### Microsoft がインストーラーをソフトウェア バンドルとして分類する理由

不要なソフトウェアとして分類されたプログラムを提供する手順が含まれています。 不要と見なされる動作のアプリケーションをチェックするために使用する[条件](https://learn.microsoft.com/ja-jp/defender-xdr/criteria)を確認できます。

### Windows ファイアウォールによってプログラムがブロックされるのはなぜですか?

ファイアウォール ブロックは、Microsoft Defenderウイルス対策やその他の Microsoft マルウェア対策とは関係ありません。 [Windows ファイアウォールについて説明します](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-firewall/windows-firewall-with-advanced-security)。

### Microsoft Defender SmartScreen でプログラムが一般的にダウンロードされていないと言われるのはなぜですか?

Microsoft Defender SmartScreen は、Microsoft Defenderウイルス対策やその他の Microsoft マルウェア対策とは関係ありません。 [Microsoft Defender SmartScreen について学ぶ](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-smartscreen/microsoft-defender-smartscreen-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/dlp-investigate-alerts-defender"} -->
## Microsoft Defender XDRを使用してデータ損失アラートを調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/dlp-investigate-alerts-defender
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender XDRのMicrosoft Purview データ損失防止 (DLP) アラートとインシデントを調査します。 関連するインシデントを表示し、コンプライアンスとセキュリティ データを検出し、修復アクションを実行する方法について説明します。

注:

DLP信号用の組み込みアラートチューニングルールは2026年10月初旬に有効になりました。 Microsoft Defender XDRでは、これらのシグナルをアラートではなく振る舞いとして設定するため、アラートを発生させたりインシデントキューに表示したりしません。 信号は [`BehaviorInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table) 表や [`BehaviorEntities`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorentities-table) 表で高度な狩猟のために引き続き利用可能です。 Microsoft Defender XDRでDLP信号をアラートとして表示し続けるには、**設定** **&gt;Microsoft Defender XDR**&gt;**アラートチューニング**のルールを無効にしてください。 詳細は「 [組み込みアラートチューニングルール](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#built-in-alert-tuning-rules)」をご覧ください。

組み込みのDLPアラートチューニングルールが無効化されている場合、Microsoft Purview データ損失防止(DLP)のアラートやインシデントをMicrosoft Defenderポータルで管理・対応できます。 **インシデントとアラート**&gt;**インシデント** を [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139) のクイック起動で開きます。 このページでは、次のことができます。

- Microsoft Defender XDR インシデント キュー内のインシデントでグループ化されたすべての DLP アラートを表示します。
- 1 つのインシデントの下で、他の DLP アラートと関連付けられた DLP アラート、または他のソリューション (Defender for Endpoint、Defender for Office 365、Microsoft Sentinel など) からのアラートを表示します。
- 高度なハンティングの下で、コンプライアンス ログとセキュリティ ログを組み合わせたクエリを使用して、セキュリティ上の脅威を検出します。
- ユーザー、ファイル、デバイスに対する修復アクションをその場で実行します。
- カスタム タグを DLP インシデントに関連付け、フィルター処理します。
- DLP ポリシー名、タグ、日付、サービス ソース、インシデントの状態、ユーザーで統合インシデント キューをフィルター処理します。

### 前提条件

DLP アラートを調査する前に、次のライセンス、ロール、セットアップの要件を確認してください。

#### ライセンスの要件

Microsoft Defender ポータルでMicrosoft Purview データ損失防止 インシデントを調査するには、次のいずれかのサブスクリプションのライセンスが必要です。

- Microsoft Office 365 E5/A5
- Microsoft 365 E5/A5
- Microsoft 365 E5/A5 コンプライアンス
- Microsoft 365 E5/A5 情報の保護とガバナンス

#### 役割

Microsoft Defender ポータルでアラートに最小限のアクセス許可のみを付与することをお勧めします。 これらのロールを使用してカスタム ロールを作成し、DLP アラートを調査する必要があるユーザーに割り当てることができます。

| 許可 | Defender アラートへのアクセス |
| --- | --- |
| 通知の管理 | DLP + セキュリティ |
| 閲覧専用のアラート管理 | DLP + セキュリティ |
| Information Protection アナリスト | DLP のみ |
| DLP コンプライアンス管理 | DLP のみ |
| 閲覧専用 DLP コンプライアンス管理 | DLP のみ |

### DLP アラートの調査を準備する

[Microsoft Purview ポータル](https://learn.microsoft.com/ja-jp/purview/dlp-create-deploy-policy)[ですべての DLP ポリシーのアラートを有効にします](https://purview.microsoft.com)。

注:

[管理単位](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/microsoft-365-compliance-center-permissions#administrative-units) の制限は、データ損失防止 (DLP) から Defender ポータルに流れ込みます。 管理単位が制限された管理者の場合は、割り当てられた管理単位の DLP アラートのみが表示されます。

### Microsoft Defender ポータルで DLP アラートを調査する

Microsoft Defender ポータルで DLP アラートを検索して確認するには、次の手順を実行します。

1. Microsoft Defender ポータルに移動し、左側のナビゲーション メニューで [**インシデント**] を選択してインシデント ページを開きます。
2. ツール バーの [ **フィルターの追加]** を選択し、[ **サービス/検出ソース** ] フィルターを選択します。 次に、[**サービス/検出ソース**] フィルターを選択し**、[データ損失防止Microsoft**選択して、DLP アラートを含むすべてのインシデントを表示します。 また、ユーザー名とデバイス名 ( **エンティティ** フィルターを使用) とポリシーでキューをフィルター処理することもできます。 **ポリシー/ポリシー ルール** フィルターを使用して、ファイル名、ユーザー、デバイス名、およびファイル パスを検索できます。

    1. （プレビュー中）**インシデント** キューで &gt;**アラート ポリシー**&gt; アラート ポリシーのタイトル。 DLP ポリシー名を検索できます。
3. 関心のあるアラートとインシデントの DLP ポリシー名を検索します。
4. インシデントの概要ページを表示するには、キューからインシデントを選択します。 同様に、アラートを選択して DLP アラート ページを表示します。 アラートの概要を生成するには、Security Copilotの [**集計** (プレビュー)] を選択します。 Security Copilot生成されたアラートの概要には、次のものが含まれます。

- アラートの重大度
- アラート タイトル
- 一致したポリシーの名前
- 関連する名前ファイルとファイルへのリンク
- アラートの状態
- ポリシーに一致するアクションを実行したユーザーの電子メール アドレス

1. ポリシーと **アラート** で検出された機密情報の種類の詳細については、アラート ストーリーを参照してください。 [関連イベント] セクションで **イベント** を選択して、ユーザー アクティビティの詳細を表示します。
2. 必要な権限があれば、マッチした機密情報 **タイプ** タブで、ファイル内容は **ソース** タブで閲覧できます( [必要な役割と権限](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/dlp-alerts-dashboard-get-started#roles)を参照)。

#### 高度なハンティングで DLP アラートの調査を拡張する

高度なハンティングは、ユーザー、ファイル、サイトの場所の監査ログを最大 30 日間探索して調査を支援するクエリ ベースの脅威ハンティング ツールです。 ネットワーク内のイベントを事前に検査して、脅威インジケーターとエンティティを見つけることができます。 データへの柔軟なアクセスにより、既知の脅威と潜在的な脅威の両方を無制限に捜索できます。

**CloudAppEvents** テーブルには、SharePoint、OneDrive、Exchange、デバイスなど、すべての場所のすべての監査ログが含まれています。

##### 開始する前に

Microsoft Defenderのアドバンスドハンティングが初めての方は、まず「[アドバンストハンティングを始めましょう](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」をご確認ください。

高度なハンティングを使用するには、Microsoft Purview の DLP 監査データを含む [**CloudAppEvents** テーブルへのアクセス権](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365#connect-microsoft-365-to-microsoft-defender-for-cloud-apps)が必要です。

##### DLP 調査に組み込みの高度なハンティング クエリを使用する

重要

この機能はプレビュー段階です。 プレビュー機能は運用環境向けではなく、機能が制限されている可能性があります。 これらの機能は正式リリース前に利用できるため、お客様は早期にアクセスしてフィードバックを提供できます。

Defender ポータルには、DLP アラートの調査に役立つ複数の組み込みクエリが用意されています。

1. Microsoft Defender ポータルに移動し、左側のナビゲーション メニューで **[インシデント & アラート**] を選択してインシデント ページを開きます。 **インシデント** を選択します。
2. 右上の **[フィルター]** を選択し、[ **サービス ソース: データ損失防止** ] を選択して、DLP アラートを含むすべてのインシデントを表示します。
3. DLP インシデントを開く。
4. アラートを選択して、関連するイベントを表示します。
5. イベントを選択します。
6. イベントの詳細ウィンドウで、 **Go Hunt**コントロールを選択します。
    1. Defender には、イベントのソースの場所に関連する組み込みクエリの一覧が表示されます。 たとえば、イベントが SharePoint からである場合は、次のように表示されます。
        1. **共有先のファイル**
        2. **ファイルのアクティビティ**
        3. **サイト アクティビティ**
        4. **過去 30 日間のユーザー DLP 違反**
7. [クエリをすぐに **実行** する] を選択し、時間範囲を変更し、後で使用できるようにクエリを編集または保存できます。
8. クエリを実行したら、[ **結果** ] タブで結果を表示します。

アラートが電子メール メッセージに関するものである場合は、**アクション**&gt;**電子メールのダウンロード** を選択してメッセージをダウンロードできます。

アラートが SharePoint Online または One Drive for Business のファイルの場合は、次の修復アクションを実行できます。

- 保持ラベルを適用する
- 共有を解除
- 削除
- 秘密度ラベルを適用する
- ダウンロード (このアクションには[データ分類コンテンツ ビューアーロール](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions#role-groups-in-microsoft-defender-for-office-365-and-microsoft-purview-compliance) が必要です)
- フィードバックの取り消し

アラートに関連付けられたユーザーに対して修復措置を講じるには、アラートページの上部にある **ユーザーカード** を選択してユーザー詳細を開きます。

デバイスDLPアラートについては、アラートページ上部のデバイスカードを選択して、アラートに関連するデバイスの詳細を確認し、修復措置を取ることができます。

インシデントの概要ページに移動し、[ **インシデントの管理** ] を選択してインシデント タグの追加、割り当て、またはインシデントの解決を行います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/dlp-investigate-alerts-sentinel"} -->
## Microsoft Sentinel を使用してデータ損失防止アラートを調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/dlp-investigate-alerts-sentinel
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Sentinelで Microsoft Defender XDR コネクタを使用して、データ ソース間でデータ損失防止 (DLP) アラートをインポート、関連付け、調査する方法について説明します。

**適用対象:**

- Microsoft Defender
- Microsoft Sentinel

この記事では、Microsoft SentinelのMicrosoft Defender XDRコネクタを使って、データ損失防止(DLP)アラートをインポート、相関、調査する方法を他のデータソースと組み合わせて解説します。 コネクタの設定方法、SentinelでのDLPインシデントの表示、特定のアラートに関連するユーザー活動のクエリ方法を学びます。

### Microsoft Sentinelで DLP アラートを調査する準備をする

詳細については、「[Microsoft Defenderを使用してデータ損失防止アラートを調査](https://learn.microsoft.com/ja-jp/defender-xdr/dlp-investigate-alerts-defender)する」を参照してください。

### Microsoft Sentinelでの DLP 調査エクスペリエンス

Microsoft SentinelのMicrosoft Defender XDRコネクタを使って、すべてのDLPインシデントをSentinelにインポートし、他のデータソース間での相関、検出、調査を拡張し、Sentinelのネイティブセキュリティオーケストレーション、自動化、応答(SOAR)機能を使って自動化オーケストレーションのフローを拡張できます。

1. [Microsoft Defender XDRからMicrosoft SentinelへのConnect](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender)データ内の指示に従い、DLPインシデントやアラートを含むすべてのインシデントをSentinelにインポートしてください。 Office 365 の監査ログ イベントを Microsoft Sentinel にインポートする `CloudAppEvents` イベント コネクタを有効にして、すべての Office 365 監査ログを Sentinel に取り込みます。

    Microsoft Defender XDR コネクタと `CloudAppEvents` イベント コネクタが設定されると、Sentinel で DLP インシデントを確認できます。
2. **[アラート] を**選択して、アラート ページを表示します。
3. **AlertType**、**startTime**、**endTime** を使用して **CloudAppEvents** テーブルに対してクエリを実行して、アラートに貢献したすべてのユーザー アクティビティを取得できます。 このクエリを使用して、基になるアクティビティを識別します。 クエリは、 `SystemAlertId`によって特定のセキュリティ アラートを取得し、それを `CloudAppEvents` に関連付けて、アラート時間枠内に発生したユーザー アクティビティを返します。 空の `SystemAlertId` 値を、調査するアラートの ID に置き換えます。

    以下のKQLクエリを使って、過去30日間の特定のアラートを `SystemAlertId` で特定し、 `CloudAppEvents`のユーザー活動と関連付けてください。

```kusto
let Alert = SecurityAlert
| where TimeGenerated > ago(30d)
| where SystemAlertId == ""; // insert the systemAlertID here
CloudAppEvents
| extend correlationId1 = parse_json(tostring(RawEventData.Data)).cid
| extend correlationId = tostring(correlationId1)
| join kind=inner Alert on $left.correlationId == $right.AlertType
| where RawEventData.CreationTime > StartTime and RawEventData.CreationTime < EndTime
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/dynamic-threat-detection-agent"} -->
## Microsoft Security Copilot の動的脅威検出エージェント - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/dynamic-threat-detection-agent
- Service: defender-xdr
- Article date: 2025-12-22
- Summary: Microsoft Defender ポータルの動的脅威検出エージェントMicrosoft Security Copilot使用してインシデントとアラートを調査します。

注:

動的脅威検出エージェントMicrosoft Security Copilot現在パブリック プレビュー中です。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

[Microsoft DefenderのMicrosoft Security Copilot](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)には、Defender 環境とMicrosoft Sentinel環境全体で隠された脅威を検出する、常時オンのアダプティブ バックエンド サービスである動的脅威検出エージェントが含まれています。 この記事では、インシデントとアラートを調査するときにエージェントを使用する手順など、エージェントの概要について説明します。

### 概要

セキュリティ チームは、多くの場合、偽陰性 (従来のルールベースの検出システムによって検出されない脅威) のリスクに直面します。 動的脅威検出エージェントは、AI を使用して、アラート、イベント、異常、脅威インテリジェンスを関連付けることでギャップを特定し、偽の陰性を明らかにします。 エージェントがギャップを識別すると、自然言語の説明、 [マップされた MITRE ATT&CK 手法](https://attack.mitre.org/)、調整された修復手順など、アラートの詳細に完全なコンテキストを含む動的アラートが生成されます。

動的脅威検出エージェントは常にオンであり、Defender バックエンドでシームレスに動作し、セットアップやオンボードは必要ありません。 これらの機能により、組織は脅威を検出し、より速く、正確に、自信を持って対応できます。

#### 主な利点

- **従来の検出ルールが見逃しているものを見つける** - エージェントのアダプティブ AI 駆動検出は、Defender とMicrosoft Sentinelシグナル全体で継続的に調査し、偽陰性や死角を明らかにします。
- **ノイズを減らし、信頼度を高める** - エージェントは、セキュリティ オペレーション センター (SOC) のノイズを最小限に抑え、顧客が検証した精度でアナリストの信頼度を高め、アラートの詳細に明確なリスク コンテキストと具体的な次の手順を提供します。
- **常にオンおよびゼロタッチ** - エージェントは Defender バックエンドで実行されるため、チューニングやオンボードを必要とせず、既存の Defender ワークフローにアラートを自動的に生成します。
- **Microsoft セキュリティ エコシステム全体の詳細な統合** - エージェントは、Security Copilot、Defender、およびMicrosoft Sentinelと連携し、ネイティブとサードパーティのシグナルを、見逃した動作に関連付け、SOC ワークフロー全体で豊富なコンテキストを提供します。

### アクセス権を取得する

Security Copilotへのアクセス権を持つユーザーは、動的脅威検出エージェントを使用できます。

### 動的脅威検出エージェントの使用を開始する

調査と対応のために Defender ポータルで [利用できる他のツールや方法と](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview#tools-and-methods-for-investigation-and-response) 同様に、脅威検出エージェントはインシデントのトリアージ、調査、解決に役立ちます。

動的脅威検出エージェントはバックグラウンドで自動的に実行されます。 アラートが生成されると、アラートはインシデントに表示され、アラート キューには**検出ソース**として**Security Copilot**が表示されます。

[Image: Defender ポータルの動的脅威検出エージェントによって生成されたアラートのスクリーンショット。]

アラートの詳細を表示するには、アラート タイトルを選択します。 動的脅威検出エージェントは、アラート ページに概要と推奨されるアクションを提供します。

[Image: 動的脅威検出エージェントによって生成されたアラートの詳細のスクリーンショット。]

重要

- 動的脅威検出エージェントは、パブリック プレビュー中に自由に使用できます。 一般公開されると、 [セキュリティ コンピューティング ユニット (SKU) の](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot#security-compute-units) 使用が開始されます。
- 概要と推奨されるアクションは AI によって生成されるため、正確かどうかを確認して確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/edit-delete-rbac-roles"} -->
## Microsoft Defender統合ロールベースのアクセス制御 (RBAC) でロールを編集または削除する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/edit-delete-rbac-roles
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: ロールベースのアクセス制御 (RBAC) を使用してMicrosoft Defenderセキュリティ ポータル エクスペリエンスのロールを編集または削除する

この記事では、Microsoft Defenderの統一ロールベースアクセス制御(RBAC)におけるロールの編集、削除、エクスポート方法を解説します。 これらのタスクは、統合RBACで作成したカスタムロールや、Defender for Endpoint、Defender for Identity、またはDefender for Office 365からインポートしたロールに適用されます。 各セクションには、ステップの前に必要な権限が記載されています。

### ロールの編集

Microsoft Defender unified RBACでロールを編集するには、以下の手順に従ってください:

重要

Microsoft Entra IDでセキュリティ管理者以上の資格が必要です。 また、Microsoft Defender Unified RBACですべての認可権限を持っている場合もこの作業を行うことができます。 詳細については、「 [許可の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac#permissions-prerequisites)」をご覧ください。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にセキュリティ管理者以上としてサインインします。
2. ナビゲーション ウィンドウで、[ **アクセス許可**] を選択します。
3. [Microsoft Defender XDR] の [**ロール**] を選択して、[**アクセス許可とロール]** ページに移動します。
4. 編集するロールを選択します。 一度に編集できるロールは 1 つだけです。
5. 選択すると、ロールを編集できるポップアップ ウィンドウが開きます。

    [Image: ロールの編集ポップアップ ページのスクリーンショット]

注:

インポートされたロールを編集した後、Microsoft Defender の統合 RBAC で行われた変更が、個々の製品の RBAC モデルに反映されることはありません。

### ロールの削除

Microsoft Defender unified RBACでロールを削除するには:

1. 削除したいロールを選択してください。
2. 「 **役割を削除」**を選択します。

Warnung

役割を使用するMicrosoft Defenderワークロードがアクティブであれば、役割を削除すると割り当てられたすべてのユーザー権限も失われます。

注:

インポートされたロールが削除された場合、ロールは個々の製品 RBAC モデルから削除されません。 必要に応じて、それを Microsoft Defender の統合 RBAC ロール一覧に再度インポートできます。

### ロールをエクスポート

重要

2025年からは、Microsoft Defender unified RBACが新しいDefender for EndpointおよびDefender for Identityテナントのデフォルトモデルとなっています。 これらのテナントは旧モデルからの役割をエクスポートできません。 2025年以前にロールが割り当てられたりエクスポートされたテナントは、以前のロール設定を維持します。

エクスポート機能では、以下の役割データをエクスポートできます:

- ロール名
- 役割の説明
- 役割における許可
- 割り当て名
- 割り当てられたデータソース
- 割り当てられたユーザーまたはユーザーグループ

複数の割り当てがある役割の場合、各割り当てはCSVファイル内で別々の行として表示されます。

CSVにはテナントの各ワークロードに対するDefender統一RBACアクティベーションステータスも含まれています。

Microsoft Defender Unified RBACでロールをエクスポートするには、以下の手順に従ってください:

注:

ロールをエクスポートするには、Microsoft Entra IDでセキュリティ管理者以上の資格である必要があります。 または、Microsoft Defender Unified RBACのすべてのデータソースに対して認可**(管理)**権限を持ち、少なくとも1つのワークロードが有効化されている必要があります。

詳細については、「 [許可の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac#permissions-prerequisites)」をご覧ください。

1. 必要なロールまたはアクセス許可を[使用して、Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、[ **アクセス許可**] を選択します。
3. [Microsoft Defender XDR] の [**ロール**] を選択して、[アクセス許可とロール] ページに移動します。
4. [ **エクスポート** ] ボタンを選択します。

    [Image: [ロールのエクスポート] ページのスクリーンショット]

すべてのロール データを含む CSV ファイルが生成され、ローカル コンピューターにダウンロードされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/entity-page-device"} -->
## Microsoft Defenderの [デバイス エンティティ] ページ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-device
- Service: defender-xdr
- Article date: 2024-03-27
- Summary: Microsoft Defender ポータルの [デバイス エンティティ] ページは、デバイス エンティティの調査に役立ちます。 ページには、各エンティティに関するすべての重要な情報があります。 アラートまたはインシデントが、デバイスが侵害された可能性がある、または疑わしい動作をしていることを示す場合は、デバイス エンティティをチェックして調査します。

Microsoft Defender ポータルの [デバイス エンティティ] ページは、デバイス エンティティの調査に役立ちます。 ページには、特定のデバイス エンティティに関するすべての重要な情報が含まれています。 アラートまたはインシデントが、デバイスが疑わしい動作をしている、または侵害される可能性があることを示している場合は、デバイスの詳細を調査して、アラートまたはインシデントに関連する可能性のある他の動作やイベントを特定し、侵害の潜在的な範囲を検出します。 デバイス エンティティ ページを使用して、一般的なセキュリティ タスクや、セキュリティ上の脅威を軽減または修復するための応答アクションを実行することもできます。

重要

デバイス エンティティ ページに表示されるコンテンツ セットは、Microsoft Defender for EndpointとMicrosoft Defender for Identityでのデバイスの登録によって若干異なる場合があります。

organizationオンボードされたMicrosoft Sentinelが Defender ポータルに表示される場合は、追加情報が表示されます。

Microsoft Sentinelでは、デバイス エンティティは**ホスト** エンティティとも呼ばれます。 [詳細情報](https://learn.microsoft.com/ja-jp/azure/sentinel/entities-reference) を参照してください。

Microsoft Sentinelは、Microsoft Defender XDRまたは E5 ライセンスの有無にかかわらず、Microsoft Defender ポータルで一般公開されています。 詳細については、[Microsoft Defender ポータルの「Microsoft Sentinel」を](https://go.microsoft.com/fwlink/p/?linkid=2263690)参照してください。

**2027 年 3 月 31 日以降、**Microsoft SentinelはAzure portalでサポートされなくなり、Microsoft Defender ポータルでのみ使用できるようになります。

現在、Azure portalでMicrosoft Sentinelを使用している場合は、スムーズな移行を確保し、Microsoft Defender[によって提供される統合セキュリティ操作エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)を最大限に活用するために、今すぐ Defender ポータルへの移行の計画を開始することをお勧めします。 詳細については、「[Microsoft Sentinel環境を Defender ポータルに移行する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)」および「[すべてのMicrosoft Sentinelユーザー向けのMicrosoft Defender ポータルへの移行の計画](https://techcommunity.microsoft.com/blog/microsoft-security-blog/planning-your-move-to-microsoft-defender-portal-for-all-microsoft-sentinel-custo/4428613) (ブログ)」を参照してください。

デバイス エンティティは、次の領域にあります。

- **資産** 配下のデバイス一覧
- アラート キュー
- 個々のアラート/インシデント
- 個々のユーザー エンティティ ページ
- 個々のファイルの詳細ビュー
- 任意の IP アドレスまたはドメインの詳細ビュー
- アクティビティ ログ
- 高度なハンティング クエリ
- アクション センター

ポータルでデバイスを表示するたびにデバイスを選択してデバイスのエンティティ ページを開き、デバイスの詳細を表示できます。 たとえば、インシデントのアラートに一覧表示されているデバイスの詳細は、Microsoft Defender ポータルの **調査と対応 &gt; インシデントとアラート &gt; インシデント &gt;*incident*&gt; 資産 &gt; デバイス** で確認できます。

[Image: Microsoft Defender ポータルのインシデントの [ユーザー] ページのスクリーンショット。]

デバイス エンティティ ページには、その情報がタブ付き形式で表示されます。 この記事では、各タブで使用できる情報の種類と、特定のデバイスで実行できるアクションについて説明します。

デバイス エンティティ ページには、次のタブが表示されます。

- 概要
- インシデントと警告
- Timeline
- 構成管理
- セキュリティに関する推奨事項
- インベントリ
- 検出された脆弱性
- 不足している KB
- セキュリティ基本計画
- セキュリティ ポリシー
- センチネル イベント

### エンティティ ページ ヘッダー

エンティティ ページの一番上のセクションには、次の詳細が含まれています。

- **エンティティ名**
- **リスク重大度**、 **重要度**、 **およびデバイス値** インジケーター
- デバイスを分類できる**タグ**。 Defender for Endpoint、Defender for Identity、またはユーザーによって追加できます。 Microsoft Defender for Identityからのタグは編集できません。
- **応答アクション** もこちらにあります。 詳細については、以下を参照してください。

### *[概要* ] タブ

既定のタブは **[概要]** です。 デバイスに関する最も重要なセキュリティの事実を簡単に見てみましょう。 [ **概要** ] タブには、 デバイスの詳細 サイドバーと ダッシュボード が含まれており、一部のカードには大まかな情報が表示されます。

#### デバイスの詳細

サイドバーには、デバイスのフル ネームと露出レベルが一覧表示されます。 また、小さなサブセクションで重要な基本情報も提供します。この情報は、次のように展開または折りたたむことができます。

| セクション | 含まれる情報 |
| --- | --- |
| **VM の詳細** | マシン名、ドメイン名、ID、正常性やオンボーディングの状態、初回確認時刻と最終確認時刻のタイムスタンプ、IP アドレスなど |
| **DLP ポリシー同期の詳細** | 関連する場合 |
| **構成の状態** | Microsoft Defender for Endpoint構成に関する詳細 |
| **クラウド リソースの詳細** | クラウド プラットフォーム、リソース ID、サブスクリプション情報など |
| **ハードウェアとファームウェア** | VM、プロセッサ、BIOS の情報など |
| **デバイスの管理** | Microsoft Defender for Endpoint の登録状態と管理情報 |
| **ディレクトリ データ** | [UAC](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/user-account-control/user-account-control-overview) フラグ、 [SPN](https://learn.microsoft.com/ja-jp/windows/win32/ad/service-principal-names)、およびグループ メンバーシップ。 |

#### ダッシュボード

[ **概要** ] タブのメイン部分には、いくつかのダッシュボードタイプの表示カードが表示されます。

- 過去 6 か月間のデバイスに関連する**アクティブなアラート**とリスク レベル (重大度別にグループ化)
- デバイス**のセキュリティ評価**と公開レベル
- 過去 30 日間にデバイスに**ログオンしたユーザー**
- **デバイスの正常性状態** と、デバイスの最新のスキャンに関するその他の情報。

ヒント

公開レベルは、デバイスがセキュリティに関する推奨事項にどの程度準拠しているかに関連しますが、リスク レベルは、アクティブなアラートの種類や重大度など、さまざまな要因に基づいて計算されます。

[Image: Microsoft Defender ポータルのデバイス エンティティ ページの [概要] タブのスクリーンショット。]

### *[インシデントとアラート* ] タブ

**インシデントとアラート** タブには、デバイスで生成されたアラートを含むインシデントの一覧が表示されます。これらのアラートは、オンボードされている場合は Microsoft Sentinel を含む、各種 Microsoft Defender の検出ソースから生成されます。 この一覧は [、インシデント キュー](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)のフィルター処理されたバージョンであり、インシデントまたはアラートの簡単な説明、重大度 (高、中、低、情報)、キュー内の状態 (新規、進行中、解決済み)、その分類 (設定されていない、誤ったアラート、真のアラート)、調査状態、カテゴリ、それに対処するために割り当てられているユーザー、最後に観察されたアクティビティを示します。

各項目に表示する列をカスタマイズできます。 アラートは、重大度、状態、またはディスプレイ内の他の列でフィルター処理することもできます。

*影響を受けるエンティティ*列は、インシデントまたはアラートで参照されるすべてのデバイスエンティティとユーザー エンティティを参照します。

インシデントまたはアラートが選択されると、ポップアップが表示されます。 このパネルでは、インシデントまたはアラートを管理し、インシデント/アラート番号や関連デバイスなどの詳細を表示できます。 一度に複数のアラートを選択できます。

インシデントまたはアラートの完全なページ ビューを表示するには、そのタイトルを選択します。

[Image: Microsoft Defender ポータルのデバイス エンティティ ページの [インシデントとアラート] タブのスクリーンショット。]

### *[タイムライン* ] タブ

[ **タイムライン** ] タブには、デバイスで観察されたすべてのイベントの時系列ビューが表示されます。 これは、デバイスに関連するすべてのイベント、ファイル、IP アドレスを関連付けるのに役立ちます。

一覧に表示される列の選択は、どちらもカスタマイズできます。 既定の列には、イベント時間、アクティブ ユーザー、アクションの種類、関連付けられているエンティティ (プロセス、ファイル、IP アドレス)、およびイベントに関する追加情報が一覧表示されます。

ページ上部のタイムライングラフ全体に沿って期間の境界線をスライドすることで、イベントを表示する期間を管理できます。 一覧の上部にあるドロップダウンから期間を選択することもできます (既定値は 30 日)。 ビューをさらに制御するには、イベント グループでフィルター処理するか、列をカスタマイズします。

最大 7 日間分のイベントを CSV ファイルにエクスポートしてダウンロードできます。

イベントを選択し、表示されるフライアウト パネルでその詳細を確認することで、個々のイベントの詳細を詳しく調べることができます。 以下の 「イベントの詳細」を参照 してください。

##### 統合タイムライン (プレビュー)

**2025 年 1 月時点で**、Microsoft Sentinel を Defender ポータルにオンボードしている場合、*Sentinel イベント タブ*の Sentinel タイムライン に*表示される*デバイス アクティビティも、メインの *タイムライン* タブに表示されるため、他の Microsoft Defender サービスによって記録されたイベントとあわせて単一のコンテキストで表示できます。 この統合されたタイムラインは、デバイス アクティビティの統一されたビューを提供し、画面を切り替える必要がなく、迅速な意思決定を可能にすることで、調査を簡素化するのに役立ちます。

[Image: 統合デバイスのタイムラインのスクリーンショット。]

メイン タイムラインのMicrosoft Sentinelからイベントを表示しないように選択し、代わりに [*Sentinel イベント*] タブでのみ、以前と同様にイベントを表示し続けることができます。これを行うには、[**タイムラインの設定**] を選択し、**Stream イベントMicrosoft Sentinelクエリトグルから**オフに移動**します**。 [ **適用] を** 選択して設定を保存します。

[Image: エンティティ デバイスのタイムライン設定トグルのスクリーンショット。]

これらのアクティビティ イベントの詳細については、「[Microsoft Sentinelのエンティティ ページ」](https://learn.microsoft.com/ja-jp/azure/sentinel/entity-pages?tabs=defender-portal#entity-pages)を参照してください。

注:

ファイアウォール イベントを表示するには、監査ポリシーを有効にする必要があります。 手順については、「 [監査フィルター プラットフォーム接続](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-filtering-platform-connection)」を参照してください。

ファイアウォールでは、次のイベントについて説明します。

- [5025](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-5025) - ファイアウォール サービスが停止しました
- [5031](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-5031) - アプリケーションがネットワーク上の受信接続を受け入れることをブロックしました
- [5157](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-5157) - 接続がブロックされました

[Image: Microsoft Defender ポータルのデバイス エンティティ ページの [タイムライン] タブのスクリーンショット。]

##### イベントの詳細

イベントを選択すると、そのイベントに関する関連する詳細が表示されます。 ポップアップ パネルが表示され、イベントに関する詳細情報が表示されます。 表示される情報の種類は、イベントの種類によって異なります。 該当するデータが使用可能な場合は、関連するエンティティとそのリレーションシップ (ファイルやプロセスのチェーンなど) を示すグラフが表示される場合があります。 また、イベントに適用可能な MITRE ATT&CK 戦術と手法の概要説明が表示される場合もあります。

イベントと関連イベントをさらに調べるには、[関連イベントの[検索](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] を選択して**、高度なハンティング** クエリをすばやく実行できます。 クエリは、選択したイベントと、同じエンドポイントで同時に発生した他のイベントの一覧を返します。

[Image: イベントの詳細パネルのスクリーンショット。]

### *[構成管理* ] タブ

#### セキュリティ ポリシー

[ **セキュリティ ポリシー** ] タブには、デバイスに適用されるエンドポイント セキュリティ ポリシーが表示されます。 ポリシー、種類、状態、最後のチェック時刻の一覧が表示されます。 ポリシーの名前を選択すると、ポリシー設定の状態、適用されたデバイス、割り当てられたグループを確認できるポリシーの詳細ページが表示されます。

[Image: [セキュリティ ポリシー] タブを示すスクリーンショット。]

#### 有効な設定

[ **有効な設定** ] タブでは、各セキュリティ設定の実際の値が表示され、構成されたソースが識別されます。 設定名、ポリシーの種類、有効な値、各有効な値のソース、最後のレポート時刻が一覧表示されます。

構成ソースには、Microsoft Defender for Endpoint、グループ ポリシー、Intune、既定の設定などのツールを含めることができます。 また、MDM やグループ ポリシー Hive などの特定のレジストリ パスを指定することもできます。 ソースがレジストリの場所である場合、[構成済み] フィールドには、レジストリ パスと共に **[不明]** と表示されます。

詳細を表示するサイド パネルを開く設定を選択します。 現在の値、有効にされなかったその他の構成試行、および ASR ルールや AV の除外などの複雑な設定の場合は、構成されているすべてのルール、そのソース、除外の内訳が表示されます。

注:

表示される設定は、Windows プラットフォームの AV セキュリティ設定、攻撃表面の縮小ルール、および除外です。

[Image: [有効な設定] タブを示すスクリーンショット。]

[Image: 開いている [有効な設定] の値タブを示すスクリーンショット。]

### *[セキュリティに関する推奨事項* ] タブ

[ **セキュリティに関する推奨事項** ] タブには、デバイスを保護するために実行できるアクションが一覧表示されます。 この一覧で項目を選択するとポップアップが開き、推奨事項を適用する方法の手順を確認できます。

前のタブと同様に、表示される列の選択をカスタマイズできます。

既定のビューには、対処されたセキュリティの弱点、関連する脅威、脅威の影響を受ける関連コンポーネントまたはソフトウェアなどを詳細に示す列が含まれています。 項目は、推奨事項のステータスで絞り込むことができます。

[セキュリティに](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)関する推奨事項の詳細については、こちらをご覧ください。

[Image: デバイス エンティティ ページの [セキュリティに関する推奨事項] タブのスクリーンショット。]

### *[インベントリ* ] タブ

このタブには、ソフトウェア、脆弱なコンポーネント、ブラウザー拡張機能、証明書の 4 種類のコンポーネントのインベントリが表示されます。

#### ソフトウェア インベントリ

このカードには、デバイスにインストールされているソフトウェアが一覧表示されます。

既定のビューには、ソフトウェア ベンダー、インストールされているバージョン番号、既知のソフトウェアの弱点の数、脅威の分析情報、製品コード、タグが表示されます。 表示される項目の数と表示される列の両方をカスタマイズできます。

この一覧から項目を選択すると、選択したソフトウェアの詳細と、ソフトウェアが最後に見つかった時点のパスとタイムスタンプを含むポップアップが開きます。

この一覧は、製品コード、弱点、脅威の存在によってフィルター処理できます。

[Image: Microsoft Defender ポータルのデバイス プロファイルの [ソフトウェア インベントリ] タブのスクリーンショット]

#### 脆弱なコンポーネント

このカードには、脆弱性を含むソフトウェア コンポーネントが一覧表示されます。

既定のビューとフィルターオプションは、ソフトウェアの場合と同じです。

項目を選択すると、ポップアップに詳細情報が表示されます。

#### ブラウザー拡張機能

このカードには、デバイスにインストールされているブラウザー拡張機能が表示されます。 表示される既定のフィールドは、拡張機能名、インストールされているブラウザー、バージョン、アクセス許可リスク (拡張機能によって要求されたデバイスまたはサイトへのアクセスの種類に基づく)、および状態です。 必要に応じて、仕入先を表示することもできます。

項目を選択すると、ポップアップに詳細情報が表示されます。

#### 証明書

このカードには、デバイスにインストールされているすべての証明書が表示されます。

既定で表示されるフィールドは、証明書名、発行日、有効期限、キー サイズ、発行者、署名アルゴリズム、キー使用法、インスタンス数です。

リストは、状態、自己署名かどうか、キー サイズ、署名ハッシュ、およびキーの使用状況でフィルター処理できます。

ポップアップに詳細情報を表示する証明書を選択します。

### *[検出された脆弱性* ] タブ

このタブには、デバイスに影響を与える可能性がある一般的な脆弱性と悪用 (CVEs) が一覧表示されます。

既定のビューには、CVE の重大度、共通脆弱性スコア (CVSS)、CVE に関連するソフトウェア、CVE が発行されたとき、CVE が最初に検出され、最後に更新されたとき、および CVE に関連付けられている脅威が一覧表示されます。

前のタブと同様に、表示する列の選択をカスタマイズできます。 一覧は、重大度、脅威の状態、デバイスの公開、タグでフィルター処理できます。

この一覧から項目を選択すると、CVE を説明するポップアップが開きます。

[Image: Microsoft Defender ポータルのデバイス プロファイルの [検出された脆弱性] タブのスクリーンショット]

### *KB タブがありません*

[**未適用の KB**] タブには、デバイスにまだ適用されていない Microsoft の更新プログラムが一覧表示されます。 問題の "KB" は、これらの更新プログラムについて説明する [サポート技術情報の記事](https://support.microsoft.com/help/242450/how-to-query-the-microsoft-knowledge-base-by-using-keywords-and-query)です。たとえば、 [KB4551762](https://support.microsoft.com/help/4551762/windows-10-update-kb4551762)。

既定のビューには、更新内容、OS バージョン、KB ID 番号、影響を受ける製品、対処された CVE、タグを含むセキュリティ情報が一覧表示されます。

表示する列の選択をカスタマイズできます。

アイテムを選択すると、更新プログラムにリンクするポップアップが開きます。

### *センチネル イベント* タブ

組織で Microsoft Sentinel を Defender ポータルにオンボードしている場合、この追加のタブはデバイス エンティティ ページに表示されます。 このタブでは、[Microsoft Sentinelから \[ホスト エンティティ\] ページ](https://learn.microsoft.com/ja-jp/azure/sentinel/entity-pages)をインポートし、次のセクションを表示します。

#### Sentinel タイムライン

このタイムラインには、デバイス エンティティに関連付けられている 4 種類のメッセージが表示されます。これは、Microsoft Sentinel*でホスト* エンティティと呼ばれ、デバイスの[Microsoft Sentinel エンティティ ページ](https://learn.microsoft.com/ja-jp/azure/sentinel/entity-pages?tabs=defender-portal#the-timeline)にあります。 4 つのメッセージの種類は次のとおりです。

- Azure サービスと Microsoft 以外のデータ ソースからMicrosoft Sentinel**分析ルール**によって作成された[アラート](https://learn.microsoft.com/ja-jp/azure/sentinel/threat-detection)。

    これらのアラートはメインの [インシデントとアラート] タブにも表示されるため、他のMicrosoft Defender サービスによって生成されたアラートと共に 1 つのコンテキストで表示できます。
- [このデバイス エンティティを参照している、他の Microsoft Sentinel 調査における脅威の**ブックマーク**](https://learn.microsoft.com/ja-jp/azure/sentinel/bookmarks)。
- **異常**、つまり、Microsoft Sentinelの[異常ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/soc-ml-anomalies)によって検出された異常な動作。
- Azure サービスと Microsoft 以外のデータ ソースから収集された**デバイス アクティビティ**。 アクティビティは、Microsoft セキュリティ調査チームによって開発されたクエリによって収集された注目すべきイベントの集計です。 [独自のカスタム アクティビティを追加](https://learn.microsoft.com/ja-jp/azure/sentinel/customize-entity-activities?tabs=defender)することもできます。

    **2025 年 1 月時点:**

    - デバイス アクティビティには、業界をリードするネットワーク デバイス ログから収集されたデータに基づいて、特定のデバイスから発信されたネットワーク トラフィックのドロップ、ブロック、拒否が含まれます。 これらのログは、潜在的な脅威をすばやく特定して対処するための重要な情報をセキュリティ チームに提供します。
    - デバイス アクティビティが、他の Defender ポータル ソースからのデバイス イベントと共**に統合デバイス タイムライン**に表示されるようになりました。 詳細については、「統合タイムライン (プレビュー)」を参照してください。

#### インサイト

エンティティ分析情報は、より効率的かつ効果的に調査するのに役立つ、Microsoft セキュリティ研究者によって定義されたクエリです。 これらの分析情報は、デバイス エンティティに関する大きな質問を自動的に行い、表形式のデータとグラフの形式で貴重なセキュリティ情報を提供します。 分析情報には、サインイン、グループの追加、プロセスの実行、異常なイベントなどのデータが含まれており、異常な動作を検出するための高度な機械学習アルゴリズムが含まれます。

次に示す分析情報の一部を示します。

- ホストで撮影されたスクリーンショット。
- Microsoft によって署名されていないプロセスが検出されました。
- Windows プロセスの実行情報。
- Windows サインイン アクティビティ。
- アカウントに対するアクション。
- ホストでイベントログがクリアされました。
- グループの追加。
- ホスト、ユーザー、ホスト上のグループの列挙。
- Microsoft Defender アプリケーション コントロール
- エントロピ計算を使用して希少性を処理します。
- 異常に多くのセキュリティ イベント。
- ウォッチリストの分析情報 (プレビュー)。
- Windows Defender ウイルス対策 イベント。

分析情報は、次のデータ ソースに基づいています。

- Syslog(Linux)
- SecurityEvent（セキュリティイベント）(Windows)
- AuditLogs (Microsoft Entra ID)
- SigninLogs (Microsoft Entra ID)
- OfficeActivity(Office 365)
- BehaviorAnalytics (Microsoft Sentinel UEBA)
- ハートビート (Azure モニター エージェント)
- CommonSecurityLog (Microsoft Sentinel)

[Image: ユーザー エンティティ ページの [Sentinel イベント] タブのスクリーンショット。]

このパネルのいずれかの分析情報をさらに調べる場合は、分析情報に付随するリンクを選択します。 リンクをクリックすると、[ **高度なハンティング** ] ページが表示され、分析情報の基になるクエリとその生の結果が表示されます。 クエリを変更したり、結果をドリルダウンして調査を拡大したり、好奇心を満たしたりできます。

[Image: 分析情報クエリを含む高度なハンティング画面のスクリーンショット。]

### 応答アクション

応答アクションには、脅威を分析、調査、防御するためのショートカットが用意されています。

[Image: Microsoft Defender ポータルの [デバイス エンティティ] ページのアクション バーのスクリーンショット。]

重要

- [応答アクション](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/respond-machine-alerts)は、デバイスがMicrosoft Defender for Endpointに登録されている場合にのみ使用できます。

- Microsoft Defender for Endpointに登録されているデバイスには、デバイスの OS とバージョン番号に基づいて、さまざまな数の応答アクションが表示される場合があります。

応答アクションは、特定のデバイス ページの上部に沿って実行され、次のものが含まれます。

| アクション | 説明 |
| --- | --- |
| **デバイス値** |  |
| **重要度を設定する** |  |
| **タグの管理** | このデバイスに適用したカスタム タグをUpdatesします。 |
| **デバイスの不具合を報告** |  |
| **ウイルス対策スキャンを実行する** | Microsoft Defender Antivirus の定義ファイルを更新し、直ちにウイルス対策スキャンを実行します。 クイック スキャンまたはフル スキャンを選択します。 |
| **調査パッケージを収集** | デバイスに関する情報を収集します。 調査が完了したら、ダウンロードできます。 |
| **アプリの実行を制限する** | Microsoft によって署名されていないアプリケーションが実行されないようにします。 |
| **自動調査を開始する** | [脅威を自動的に調査して修復します](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)。 このページから自動調査を手動でトリガーして実行することもできますが、 [特定のアラート ポリシー](https://learn.microsoft.com/ja-jp/Microsoft-365/compliance/alert-policies#default-alert-policies) では、独自に自動調査がトリガーされます。 |
| **ライブ応答セッションを開始する** | [詳細なセキュリティ調査](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)のために、デバイスにリモート シェルを読み込みます。 |
| **デバイスの分離** | Microsoft Defenderに接続したまま、デバイスをorganizationのネットワークから分離します。 通信目的で、デバイスが分離されている間に Outlook、Teams、Skype for Businessの実行を許可するように選択できます。 |
| **Defender エキスパートに質問する** |  |
| **アクション センター** | 現在実行されている応答アクションに関する情報を表示します。 別のアクションが既に選択されている場合にのみ使用できます。 |
| **分離スクリプトから強制解放をダウンロードする** |  |
| **除外** |  |
| **探しに行く** |  |
| **トラブルシューティング モードを有効にする** |  |
| **ポリシー同期** |  |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/entity-page-ip"} -->
## Microsoft Defenderの IP アドレス エンティティ ページ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-ip
- Service: defender-xdr
- Article date: 2026-06-12
- Summary: Microsoft Defender ポータルの [IP アドレス エンティティ] ページは、インシデントとアラートに表示される IP アドレス エンティティの調査に役立ちます。 ページには、各エンティティに関するすべての重要な情報があります。 アラートまたはインシデントが、IP アドレスが疑わしい動作のソースまたはターゲットであることを示す場合は、IP アドレスをチェックして調査します。

Microsoft Defender ポータルの [IP アドレス エンティティ] ページは、デバイスと外部インターネット プロトコル (IP) アドレス間の通信の可能性を調べるのに役立ちます。

コマンド アンド コントロール (C2) サーバーなど、疑わしいまたは既知の悪意のある IP アドレスと通信したorganization内のすべてのデバイスを識別すると、侵害の可能性のある範囲、関連ファイル、感染したデバイスを特定するのに役立ちます。

IP アドレス エンティティ ページでは、次のセクションから情報を確認できます。

- 概要
- インシデントと警告
- 組織内で確認
- 脅威インテリジェンスの分析情報
- センチネル イベント

重要

Microsoft Sentinelは、Microsoft Defender XDRまたは E5 ライセンスの有無にかかわらず、Microsoft Defender ポータルで一般公開されています。 詳細については、[Microsoft Defender ポータルの「Microsoft Sentinel」を](https://go.microsoft.com/fwlink/p/?linkid=2263690)参照してください。

**2027 年 3 月 31 日以降、**Microsoft SentinelはAzure portalでサポートされなくなり、Microsoft Defender ポータルでのみ使用できるようになります。

現在、Azure portalでMicrosoft Sentinelを使用している場合は、スムーズな移行を確保し、Microsoft Defender[によって提供される統合セキュリティ操作エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)を最大限に活用するために、今すぐ Defender ポータルへの移行の計画を開始することをお勧めします。 詳細については、「[Microsoft Sentinel環境を Defender ポータルに移行する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)」および「[すべてのMicrosoft Sentinelユーザー向けのMicrosoft Defender ポータルへの移行の計画](https://techcommunity.microsoft.com/blog/microsoft-security-blog/planning-your-move-to-microsoft-defender-portal-for-all-microsoft-sentinel-custo/4428613) (ブログ)」を参照してください。

### 概要

左側のウィンドウの [ **概要** ] ページには、IP の詳細の概要 (使用可能な場合) が表示されます。

| セクション | 詳細 |
| --- | --- |
| セキュリティ情報 | - 未解決のインシデント<br>- アクティブなアラート |
| IP の詳細 | - 組織 (ISP)<br>- AS 番号<br>- 国/地域、都道府県、市区町村<br>- キャリア<br>- 緯度と経度<br>- 郵便番号 |

左側には、複数のログ ソースから収集されたログ アクティビティ（初回確認時刻/最終確認時刻、データ ソース）を示すパネルと、Azure Monitor エージェントのハートビート テーブルから収集された、ログに記録されたホストの一覧を示す別のパネルもあります。

**[概要**] ページの本体には、IP アドレスを含むインシデントとアラートの数 (重大度別にグループ化) と、指定された期間のorganizationの IP アドレスの普及率のグラフを示すダッシュボード カードが含まれています。

### インシデントと警告

[ **インシデントとアラート** ] ページには、ストーリーの一部として IP アドレスを含むインシデントとアラートの一覧が表示されます。 これらのインシデントとアラートは、オンボードされている場合、Microsoft Sentinelなど、多数のMicrosoft Defender検出ソースから取得されます。 この一覧は [、インシデント キュー](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)のフィルター処理されたバージョンであり、インシデントまたはアラートの簡単な説明、重大度 (高、中、低、情報)、キュー内の状態 (新規、進行中、解決済み)、その分類 (設定されていない、誤ったアラート、真のアラート)、調査状態、カテゴリ、それに対処するために割り当てられているユーザー、最後に観察されたアクティビティを示します。

各項目に表示する列をカスタマイズできます。 アラートは、重大度、状態、またはディスプレイ内の他の列でフィルター処理することもできます。

*影響を受ける資産*列は、インシデントまたはアラートで参照されるすべてのユーザー、アプリケーション、およびその他のエンティティを参照します。

インシデントまたはアラートが選択されると、ポップアップが表示されます。 このパネルでは、インシデントまたはアラートを管理し、インシデント/アラート番号や関連デバイスなどの詳細を表示できます。 一度に複数のアラートを選択できます。

インシデントまたはアラートの完全なページ ビューを表示するには、そのタイトルを選択します。

### 組織内で確認

**組織内で観測**セクションには、この IP との接続があるデバイスの一覧と、各デバイスの最新イベントの詳細が表示されます（一覧は 100 台のデバイスに制限されています）。

### 脅威インテリジェンスの分析情報

**[Threat Intelligence Insights**] タブには、[Microsoft脅威インテリジェンス](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence)からのエンリッチメント データが IP アドレス エンティティ ページに直接表示されます。 これらのエンリッチメントは、調査中に IP アドレスのリスクを評価するのに役立つ、グローバルに監視されるインテリジェンスを提供します。

エンティティ エンリッチメントの一般的な概要については、 [エンティティ ページでの脅威インテリジェンスの表示に関するページ](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-threat-intelligence)を参照してください。

#### 評価

評判セクションには、Microsoftの検出規則とインテリジェンスに基づいて、IP アドレスのリスク評価が表示されます。 評判スコアは、IP アドレスが悪意のある、疑わしい、または無害であることがわかっているかどうかを示し、アナリストが迅速に調査の優先順位を付けるのに役立ちます。

#### 属性付き脅威レポート

Microsoftが既知の脅威アクターまたはキャンペーンに IP アドレスをリンクしている場合、このセクションには関連する脅威分析レポートが表示されます。 これらのレポートは、脅威アクターの戦術、手法、手順 (TCP) に関するコンテキストを提供します。

#### インフラストラクチャの関係

インフラストラクチャのリレーションシップ セクションには、IP アドレスに関する詳細なデータが表示されます。これには、次のものが含まれます。

| データ セット | 説明 |
| --- | --- |
| **DNS レコード** | IP アドレスに関連付けられている DNS 解決データの履歴と現在のデータ。 |
| **WHOIS 情報** | IP アドレスの登録の詳細 (登録者、日付、レジストラーを含む)。 |
| **ホストペア** | Web コンテンツ内の観察された接続に基づくホスト間のリレーションシップ。 |
| **サブドメイン** | その IP アドレスに解決される既知のサブドメイン。 |
| **TLS/SSL 証明書** | 発行者、有効性、サブジェクトの別名などの証明書の詳細。 |
| **サービス** | IP アドレスで実行されているネットワーク サービスが検出されました。 |
| **コンポーネント** | IP アドレスで識別される Web テクノロジとフレームワーク。 |
| **トラッカー** | IP アドレスで観察される Web 分析と追跡コード。 |
| **Cookies** | IP アドレスからの応答で観察された Cookie 名。 |

### Sentinel イベント

組織で Microsoft Sentinel を Defender ポータルにオンボードしている場合、この追加のタブは IP アドレス エンティティ ページに表示されます。 このタブは、[Microsoft Sentinelから IP エンティティ ページを](https://learn.microsoft.com/ja-jp/azure/sentinel/entity-pages)インポートします。

#### Sentinel タイムライン

このタイムラインには、IP アドレス エンティティに関連付けられているアラートが表示されます。 これらのアラートには、[**インシデントとアラート**] タブに表示されるアラートと、サード パーティの Microsoft 以外のデータ ソースからMicrosoft Sentinelによって作成されたものが含まれます。

このタイムラインには、この IP エンティティを参照する他の調査からの[ブックマークされたハント](https://learn.microsoft.com/ja-jp/azure/sentinel/bookmarks)、外部データ ソースからの IP アクティビティ イベント、Microsoft Sentinelの[異常ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/soc-ml-anomalies)によって検出された異常な動作も表示されます。

#### インサイト

エンティティ分析情報は、より効率的かつ効果的に調査するのに役立つ、Microsoft セキュリティ研究者によって定義されたクエリです。 これらの分析情報は、IP エンティティに関する大きな質問を自動的に行い、表形式のデータとグラフの形式で貴重なセキュリティ情報を提供します。 分析情報には、さまざまな IP 脅威インテリジェンス ソースからのデータ、ネットワーク トラフィックの検査などが含まれます。また、異常な動作を検出するための高度な機械学習アルゴリズムが含まれます。

次に示す分析情報の一部を示します。

- Microsoft Defender 脅威インテリジェンス のレピュテーション。
- ウイルスの合計 IP アドレス。
- 将来の IP アドレスを記録しました。
- Anomali IP アドレス
- AbuseIPDB。
- 異常は IP アドレス別にカウントされます。
- ネットワーク トラフィック検査。
- TI との IP アドレス リモート接続が一致します。
- IPアドレスによるリモート接続。
- この IP には TI 一致があります。
- ウォッチリストの分析情報 (プレビュー)。

分析情報は、次のデータ ソースに基づいています。

- Syslog(Linux)
- SecurityEvent（セキュリティイベント）(Windows)
- AuditLogs (Microsoft Entra ID)
- SigninLogs (Microsoft Entra ID)
- OfficeActivity(Office 365)
- BehaviorAnalytics (Microsoft Sentinel UEBA)
- ハートビート (Azure モニター エージェント)
- CommonSecurityLog (Microsoft Sentinel)

このパネルのいずれかの分析情報をさらに調べる場合は、分析情報に付随するリンクを選択します。 リンクをクリックすると、[ **高度なハンティング** ] ページが表示され、分析情報の基になるクエリとその生の結果が表示されます。 クエリを変更したり、結果をドリルダウンして調査を拡大したり、好奇心を満たしたりできます。

### 応答アクション

応答アクションには、脅威を分析、調査、防御するためのショートカットが用意されています。

応答アクションは、特定の IP エンティティ ページの上部に沿って実行され、次のものが含まれます。

| アクション | 説明 |
| --- | --- |
| **インジケーターの追加** | ウィザードを開き、この IP アドレスを侵害インジケーター (IoC) として脅威インテリジェンス ナレッジ ベースに追加します。 |
| **クラウド アプリの IP 設定を開く** | IP アドレスを追加するために、IP アドレス範囲の設定画面を開きます。 |
| **アクティビティ ログで調査する** | 他のログの IP アドレスを探すために、Microsoft 365 アクティビティ ログ画面を開きます。 |
| **探しに行く** | この IP アドレスのインスタンスを検索するための組み込みのハンティング クエリを含む **[高度な** ハンティング] ページを開きます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/entity-page-threat-intelligence"} -->
## Microsoft Defenderのエンティティ ページで脅威インテリジェンスを表示する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-threat-intelligence
- Service: defender-xdr
- Article date: 2026-07-30
- Summary: Microsoft Defender ポータルの IP、ドメイン、URL、およびファイル エンティティ ページで、Microsoft脅威インテリジェンスから脅威インテリジェンスを表示する方法について説明します。

Important

一部の情報は、市販される前に大幅に変更される可能性があるリリース済み製品に関連しています。 Microsoft はここに示されている情報について、明示か黙示かを問わず、一切保証しません。

Microsoft Defenderは、Microsoft脅威インテリジェンスからの脅威インテリジェンス データを使用してエンティティ ページを強化するため、アナリストは調査中にコンテキスト内インテリジェンスを取得します。 個別のツールを切り替える代わりに、Microsoft Defender ポータルのエンティティ ページで、評判データ、脅威アクターの属性、インフラストラクチャリレーションシップ、およびその他のインテリジェンスに直接アクセスできます。

エンティティ エンリッチメントは、グローバルに観察された脅威インテリジェンスを調査ワークフローに取り込みます。 インシデント内の IP アドレス、ドメイン、URL、またはファイルを調査すると、エンティティ ページには関連するインテリジェンスが表示されます。これにより、リスクを評価し、より迅速かつ情報に基づいた意思決定を行うことができます。

### 前提条件

すべてのMicrosoft Defender XDRのお客様は、追加コストなしで、パブリックに利用可能なMicrosoft脅威インテリジェンス データを使用してエンティティ エンリッチメントにアクセスできます。

### サポートされているエンティティ型

次のエンティティ型のエンティティ エンリッチメントを取得できます。 エンティティの種類ごとに、関連性に応じて異なるインテリジェンス データが表示されます。

| エンティティタイプ | 利用可能なエンリッチメント データ |
| --- | --- |
| [IPアドレス](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-ip) | 評判、属性付き脅威レポート、インフラストラクチャの関係 (DNS、WHOIS、ホスト ペア、サブドメイン)、サービス、TLS/SSL 証明書、コンポーネント、トラッカー、Cookie |
| Domain | 評判、属性付き脅威レポート、インフラストラクチャの関係 (DNS、WHOIS、ホスト ペア、サブドメイン)、サービス、TLS/SSL 証明書、コンポーネント、トラッカー、Cookie |
| URL | 評判、属性付き脅威レポート、サンドボックス分析 |
| File | 評判、属性付き脅威レポート、サンドボックス分析 |

注

IP アドレスとドメインは、これらのエンティティ型で使用できる追加のインフラストラクチャ関係データのために、より広範なエンリッチメント データのセットを提供します。

### エンティティ エンリッチメントにアクセスする方法

強化されたエンティティ ページには、Microsoft Defender ポータル内のいくつかのエントリ ポイントからアクセスできます。

- **インシデント調査 - インシデント** の証拠またはアラートの詳細からエンティティ (IP、ドメイン、URL、またはファイル) を選択して、エンリッチされたエンティティ ページを開きます。
- **グローバル検索** - Defender ポータルの検索バーで IP アドレス、ドメイン、URL、またはファイル ハッシュを検索して、エンティティ ページに直接移動します。
- **高度なハンティング** - 高度なハンティング クエリの結果でエンティティ値を選択して、エンティティ ページを開きます。
- **直接ナビゲーション** - ポータル内の任意のリンクからエンティティ ページに直接移動します。

### 脅威インテリジェンス分析情報タブ

エンティティ ページ **の [Threat Intelligence Insights** ] タブは、エンリッチメント データの主要な画面です。 このタブでは、Microsoft脅威インテリジェンスからの脅威インテリジェンスを 1 つのビューに統合します。エンティティの種類に応じて、次のセクションにまとめられます。

[Image: [Threat Intelligence Insights] タブと [評判] セクションが強調表示されているDefenderポータル エンティティ ページのスクリーンショット。]

#### 評価

評判セクションでは、Microsoftの検出ルールとインテリジェンスに基づいてエンティティのリスク評価を行います。 評判スコアは、企業が悪意、疑わしい、中立、未知のいずれかに分類され、過去に悪意のある活動があったかどうかを迅速に判断するのに役立ちます。

評判は0から100までの数値スコアとして表示されます。 Microsoftは、トップレベルドメイン、ホスティングプロバイダー、ネームサーバー、レジストラ、TLS証明書の特徴などの要素を評価する独自のデータおよび機械学習ルール(それぞれに高、中、低の重度が割り当てられています)からスコアを導き出しています。 これらの要因を全体的に評価してください。単一の指標ではなく、複数の指標の組み合わせが、企業が悪意を持っている可能性を予測します。 ホスト、ドメイン、IPアドレスは、そのスコアに基づいて以下のカテゴリに分類されます。

| スコア | Category | Description |
| --- | --- | --- |
| 75–100 | 悪意がある | Microsoftのブロックリストにある既知の悪意あるインフラとの関連が確認され、疑わしい活動を検出する機械学習ルールとの一致も確認されました。 |
| 50–74 | 疑わしい | 3つ以上の機械学習ルールとの一致に基づく疑わしいインフラと関連している可能性が高いです。 |
| 25–49 | ニュートラル | 少なくとも2つの機械学習ルールにマッチしています。 |
| 0–24 | Unknown | 一致したルールは 1 件または 0 件でした。 |

#### 属性付き脅威レポート

Microsoftエンティティを既知の脅威アクターまたはキャンペーンにリンクすると、属性付き脅威レポート セクションに関連する脅威分析レポートが表示されます。 これらのレポートは、脅威アクターの戦術、手法、手順 (TCP) に関するコンテキストを提供し、アナリストが広範な脅威の状況を理解するのに役立ちます。

#### インフラストラクチャの関係 (IP アドレスとドメイン)

IPアドレスおよびドメインエンティティについては、インフラ関係セクションでは、パッシブDNS(PDNS)、ポートスキャン、ウェブクロールインフラを通じて収集されたMicrosoftのインターネットデータを利用して、接続されたインフラを明らかにし、インフラ解析を支援します。 このセクションには、次が含まれます。

- **DNSレコード** - 過去および現在のDNS解決データ(リバースDNSを含む)で、どのドメインがIPアドレスに解決されたか、またその逆が時間経過で示されます。
- **WHOIS 情報** - 登録者、日付、レジストラーを含むドメイン登録の詳細。
- **ホスト ペア** - Web コンテンツ内の観察された接続に基づくホスト間のリレーションシップ。
- **サブドメイン** - ドメインに関連付けられている既知のサブドメイン。
- **TLS/SSL 証明書** - 発行者、有効性、サブジェクトの別名などの証明書の詳細。
- **サービス** - インフラストラクチャで実行されているネットワーク サービスが検出されました。
- **コンポーネント** - インフラストラクチャで識別される Web テクノロジとフレームワーク。
- **トラッカー** - インフラストラクチャで観察された Web 分析と追跡コード。
- **Cookie** - インフラストラクチャからの応答で観察された Cookie 名。

#### サンドボックス分析 (URL とファイル)

URL およびファイル エンティティの場合、サンドボックス分析では、エンティティが制御された環境で実行されたときに観察された動作インジケーターを示すデトネーション結果が提供されます。

### 調査ワークフロー

エンティティ エンリッチメントは、Microsoft Defenderのインシデント調査ワークフローに直接統合されます。 一般的な調査フローには、次のものが含まれます。

- Microsoft Defender ポータルでインシデントを開き、インシデントの証拠を確認します。
- エンティティ (IP アドレス、ドメイン、URL、またはファイル) を選択して、エンティティ ページを開きます。
- エンティティに関する重要な詳細については、[ **概要** ] タブを確認します。
- Microsoft Threat Intelligence からのエンリッチメント データを表示するには、**Threat Intelligence Insights** タブを選択します。
- インテリジェンスを使用してリスクを評価し、脅威アクターの属性を特定し、インフラストラクチャの関係を理解します。
- 関連するエンティティやレポートに切り替えて、調査を続行してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/exclude-analytics-rules-correlation"} -->
## Microsoft Defender XDRにおける検出ルールの相関設定を管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/exclude-analytics-rules-correlation
- Service: defender-xdr
- Article date: 2026-10-04
- Summary: Microsoft Defender XDR の相関に分析ルールやカスタム検出を含めるか除外するかを設定して、インシデント作成の動作を制御する方法について説明します。

セキュリティ管理者は、分析ルールやカスタム検出によって生成されるアラートがMicrosoft Defender XDRの相関分析に参加するかどうかを制御できます。 相関設定を使って、推奨される相関インシデントの使用感を維持したり、特定の検知シナリオに対して予測可能なインシデントの動作を設定したりします。

### 概要

Microsoft Defenderは、複数のアラートとインシデントを統合*された攻撃ストーリー*にグループ化します。 この機能は強力なセキュリティ分析情報を提供しますが、インシデントが静的であり、分析ルールの構成によってのみ決定されるMicrosoft Sentinelから移行する組織にとって予期しない動作につながる可能性があります。

既定では、最初にMicrosoft Defenderにオンボードすると、すべての分析ルールがテナント レベルで除外されます。 organizationのニーズに応じて、この設定を変更して、すべての分析ルールの関連付けを有効にしたり、特定のルールのみを除外したり、すべての分析ルールを除外したり、関連付けに特定のルールを追加したりできます。

分析ルールを関連付けから除外することで、これらのルールによって生成されたアラートが関連付けエンジンをバイパスし、分析ルールのグループ化構成のみに基づいて、Microsoft Sentinelとまったく同じようにインシデントにグループ化できます。

Microsoft Defenderでの相関関係のしくみの詳細については、[Microsoft Defender ポータルでのアラートの関連付けとインシデントのマージに関する説明を](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation)参照してください。

### 前提条件

相関設定を管理するには、検出ルールの種類について以下の権限が必要です:

- **アナリティクス ルール** - **Microsoft Sentinel Contributor**[Azure ロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/security#microsoft-sentinel-contributor)では、アラートや検出を含む Microsoft Sentinel ワークスペースのデータを管理できます。
- **カスタム検出** - カスタム検出ルールを管理するには権限が必要です。 詳細については、「 [カスタム検出を管理するために必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#required-permissions-for-managing-custom-detections)」を参照してください。

### カスタム検出相関の設定(公開プレビュー)

各カスタム検出を相関に含めるか除外するか。 既存および新しいカスタム検出ルールはデフォルトで相関に含まれています。 [含める] は、関連するアクティビティをより広範なインシデント ストーリーにまとめるのに役立つため、推奨される設定です。

カスタム検出ルールの詳細ページで、「**相関に含めるか除外するか**」を使って、以下のいずれかの設定を選択してください:

- **相関に含める** - アラートはMicrosoft Defender XDRの相関に参加します。
- **相関から除外する** - アラートは標準的なMicrosoft Defender XDR相関を回避し、一致するインシデントアラートグループ化ルールが適用されない場合、予測可能な単一のアラートインシデントを作成します。

排除は、予測可能なインシデント生成を必要とする検知シナリオにおいて役立ちます。 例えば、次の目的で除外を使用します:

- インシデントが作成された際に自動化やプレイブックをトリガーします。
- 検出結果に基づいて特定のチームに案件を振り分けます。
- 独立したインシデントを必要とするコンプライアンスやエスカレーションのワークフローをサポートします。

カスタム検出相関はルールごとに設定されます。 カスタム検出にはテナントレベルの相関設定は利用できません。

重要

インシデントアラートのグループ化ルールが最終的な判断基準のままである。 一致するアラートグルーピングルールが適用されると、最終的なインシデントグルーピング動作が決定されます。

### アナリティクス ルール除外の仕組み

テナントの設定に応じて、関連付けからすべての分析ルールまたは特定の分析ルールのみを除外できます。

分析ルールを関連付けから除外する場合:

- そのルールによって生成されたアラートは、相関エンジンをバイパスします。
- アラートは、分析ルールのグループ化構成のみに基づいてインシデントにグループ化されます。
- 動作は、Microsoft Sentinelでのインシデントの作成方法と一致します。
- ルールは、通常攻撃ストーリーを作成する相関ロジックとは無関係に動作します。

### インシデント相関関係の動作の既定の設定を構成する

テナント全体の分析ルールによって生成されるアラートとインシデントの既定のインシデント相関動作を設定します。 テナントの既定のインシデント関連付け設定は、Microsoft Defender関連付けエンジンに、インシデントの関連付け動作が明示的に構成されていないすべての分析ルールを含めるかどうかを決定します。

テナントの既定のインシデント相関関係の動作を構成するには、Defender ポータルのナビゲーション メニューで、**System**&gt;**Settings**&gt;**Microsoft Defender XDR**&gt;**Rules**&gt;**Incident correlation** に移動し、**Incident correlation default setting** をオンまたはオフに切り替えます。

[Image: インシデント相関の既定の設定トグル スイッチのスクリーンショット。]

重要

**インシデント相関のデフォルト設定**はデフォルトでオフになっています。

個々のルールについて、説明タグを追加することでデフォルトの動作を上書きできます。 インシデント相関動作の既定の設定をオフにすると、Microsoft Defender は、ルールの説明に `#INC_CORR#`（相関を含める）タグを追加して明示的にルールを含めない限り、すべての分析ルールを相関から除外します。 **インシデント相関の既定の設定**をオンにすると、`#DONT_CORR#`タグを追加して明示的に除外するように設定しない限り、Defender はすべての分析ルールを相関付けます。

### UI を使用してルールの相関関係の動作を管理する

分析ルール ウィザードを使用して、特定の分析ルールを関連付けから含めたり除外したりできます。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. [分析ルール ウィザード](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-defender-use-custom-rules#analytics-rules)に移動します。
3. ルール ウィザードの [ **全般** ] タブで、名前と説明を入力します。
4. [ **ルール ロジックの設定** ] タブで、必要に応じてルール ロジックを構成します。
5. [ **インシデント** 設定] タブの [ **インシデントの関連付け** ] ドロップダウン ボックスで、次のいずれかの設定を選択します。

    - **テナントの既定値** - テナント レベルのインシデント相関関係の動作設定を使用する
    - **有効** - 相関関係の分析ルールを含める
    - **無効** - 分析ルールを関連付けから除外する

    [Image: [関連付けを有効にする] トグルが [無効] に設定されているインシデント設定 UI のスクリーンショット。]

UI トグルを使用してルールを含めたり除外したりすると、ルールの説明の先頭に `#INC_CORR#` タグまたは `#DONT_CORR#` タグが自動的に追加されます。

分析ルール ビューに関連付け状態の列が含まれるようになりました。これにより、含まれているルールまたは除外されているルールを簡単に確認し、リストをフィルター処理して特定の状態のルールを表示できるようになりました。

[Image: [相関状態] 列を含む分析ルール ビューのスクリーンショット。]

### ルールの相関関係の動作を手動で管理する

`#INC_CORR#`タグと`#DONT_CORR#`タグを手動で追加または削除して、分析ルールの相関状態を制御できます。

#### タグを手動で追加する

ルールの関連付けの状態を手動で設定するには、ルールの説明の先頭に適切なタグを追加します。

1. 編集モードで分析ルールを開きます。
2. ルールの **[説明** ] フィールドで、テキストの先頭に `#INC_CORR#` または `#DONT_CORR#` を追加します。
3. ルールを保存します。

### API を使用して相関関係の動作を管理する

分析 API を使用して、 `#INC_CORR#` または `#DONT_CORR#` タグを追加または削除することで、分析ルールの除外状態をプログラムで制御できます。

ルールの相関状態を変更するには:

1. Microsoft Defender XDR API を使用して、ルールの現在の構成を取得します。
2. ルールの説明フィールドの先頭にある `#INC_CORR#` タグまたは `#DONT_CORR#` タグを追加または削除します。
3. API を使用してルールを更新します。

Microsoft Defender API の使用方法の詳細については、「[Microsoft Defender API の概要」を](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview)参照してください。

### 分析ルールの関連付け設定に関する重要な考慮事項

相関関係の除外を使用する場合は、次の点に注意してください。

- 関連付けの状態は常にタグと一致します。 たとえば、UI トグルを使用してルールを除外し、説明から `#DONT_CORR#` タグを手動で削除すると、ルールの相関状態は *[関連付け] に*戻ります。
- 相関からルールを除外した場合でも、動的タイトルを使用して分析ルールを定義すると、Defender ポータルのインシデント タイトルがMicrosoft Sentinelのタイトルとは異なる場合があります。 Microsoft Sentinel のタイトルは最初のアラートのタイトルであり、Defender ではすべてのアラートに共通する MITRE 戦術が使用されます。
- ルールの相関状態を変更しても、変更前に作成されたアラートには影響しません。 アラートは、作成時に関連付けの状態を受け取り、この状態は静的なままです。
- 相関エンジンは、完全な攻撃ストーリーを構築するように設計されており、セキュリティ オペレーション センター (SOC) アナリストが攻撃を理解し、効率的に対応するのに大きく役立ちます。 特定のビジネス要件または運用要件に必要な場合にのみ、相関関係からルールを除外します。
- タグの書式設定ルール:

    - **大文字と小文字を区別しない** - 大文字と小文字の任意の組み合わせを使用できます (たとえば、 `#dont_corr#` や `#DONT_CORR#`)。
    - **間隔は柔軟です** - タグと説明の残りの部分の間に任意の数のスペースを追加することも、スペースをまったく追加することもできません。
    - **先頭にする必要があります** - タグは説明フィールドの先頭に表示する必要があります。

    たとえば、次の説明はすべて有効です。

    - #DONT\_CORR# このルールは、不審なサインイン試行を検出します
    - #dont\_corr# このルールは、ファイルの変更を監視します
    - #DONT\_CORR#This ルールにはタグの後にスペースがありません
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/extend-ueba"} -->
## Microsoft 365 E5でUEBAにデータソースを接続する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/extend-ueba
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-20
- Summary: サポートされているMicrosoft Defender XDRおよびサードパーティのデータソースを、Microsoft 365 E5でユーザーおよびエンティティの行動分析に接続する方法を学びましょう。

ユーザーおよびエンティティ行動分析(UEBA)は、ユーザーやその他のエンティティの活動を分析し、異常な行動を特定し、セキュリティ調査のための追加の文脈を提供します。

UEBAはオプションの有料Microsoft Sentinel機能であり、Microsoft 365 E5には含まれていません。 Microsoft 365 E5では、対応するMicrosoft Defender XDRのデータソースをUEBAに接続し、同じファーストパーティデータをMicrosoft Sentinelに取り込む必要はありません。 また、対象となる第三者データをMicrosoft Sentinelワークスペースに取り込み接続することも可能です。

UEBAの出力は対応するLog Analyticsワークスペースに書き込まれているため、Microsoft Sentinelワークスペースが必要です。 Log Analyticsの料金が発生します。

Important

この機能は新規および既存の UEBA デプロイで利用できます。

すでにMicrosoft SentinelのデータでUEBAを使用している場合は、Microsoft Defender XDRのデータソースに接続する前に、プライマリのMicrosoft Sentinel WorkspaceからUEBAを再オンボードする必要があります。

### UEBAが提供するもの

サポートされているデータソースを接続した後、UEBAの結果を使って以下に利用できます:

- Microsoft Defender XDRデータにおける異常や異常な活動を特定しましょう。
- ユーザーや他の組織の異常コンテキストを確認しましょう。
- エンティティページから異常を調査しましょう。
- 怪しい動きを探す。
- UEBAの結果に基づいて分析ルールを作成しましょう。
- ワークブックでUEBAのインサイトを復習しましょう。
- 適格な第三者データやその他の非XDRデータから生成された行動を分析します。

### 前提条件

開始する前に次の点を確認します。

- あなたはMicrosoft Defender XDR E5のテナントを持っています。
- あなたはMicrosoft Sentinelをオンボーディングしました。 Microsoft Defender XDRのデータソースを接続するには、プライマリのMicrosoft Sentinelワークスペースを選択する必要があります。
- すでにMicrosoft SentinelのデータでUEBAを使っている場合、メインのMicrosoft SentinelワークスペースからUEBAを再オンボードしたことになります。
- Microsoft Entra IDではグローバル管理者またはセキュリティ管理者の役割があります。
- 少なくとも1つのディレクトリサービスの同期はActive DirectoryまたはMicrosoft Entra IDで有効になっています。
- サードパーティやその他の非XDRデータについては、UEBAを有効にしたいMicrosoft Sentinel workspace内の対象テーブルに取り込みます。

サポートされているMicrosoft Defender XDRデータをMicrosoft Sentinel Workspaceに取り込む必要はありません。

サードパーティデータは、対応可能な任意の方法で取り込み可能です。 Microsoft Sentinelのデータコネクタは、対象テーブルにすでにデータが存在している場合は必須ではありません。

### 対応するMicrosoft Defender XDRのデータソース

以下のMicrosoft Defender XDRデータソースをUEBAに接続できます:

| UEBAに示されたデータソース | Microsoft Defender XDR テーブル |
| --- | --- |
| AAD サービス プリンシパル サインイン ログ | `EntraIdSpnSignInEvents` |
| [監査ログ] | `EntraIdDirectoryAuditEvents` |
| デバイス ログオン イベント | `DeviceLogonEvents` |
| セキュリティ イベント | `DeviceLogonEvents` |
| サインイン ログ | `EntraIdSignInEvents` |

**Microsoft XDRのデータソース**セクションでは、貴組織で利用可能なソースが表示されます。

### プライマリのMicrosoft Sentinelワークスペースを選択します

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **設定→設定** **&gt;に**行ってください。
3. **Microsoft Sentinel**を選択してください。
4. **UEBA** を選択します。
5. **現在選択されたワークスペース**で、プライマリのMicrosoft Sentinelワークスペースを選択します。
6. **を選択して**を適用します。

### UEBAを有効にし、ディレクトリサービスの同期を設定してください

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **設定→設定** **&gt;に**行ってください。
3. **Microsoft Sentinel**を選択してください。
4. **UEBA** を選択します。
5. 「 **UEBAをオンにする」機能を**切り替えてください。
6. **ディレクトリサービスの同期**設定で、以下のいずれかのディレクトリサービスのいずれかを有効にしてください:

    - **Active Directory**
    - **Microsoft Entra ID**
7. 選択したディレクトリサービスが同期 **が有効になっている**か確認してください。

Microsoft Defender XDRやMicrosoft SentinelのデータソースをUEBAに接続するには、少なくとも1つのディレクトリサービスの同期を有効にする必要があります。 Microsoft Defender XDRのデータソースを接続するには、プライマリワークスペースを選択する必要があります。

### Microsoft Defender XDR データソースに接続する

Tip

現在対象となるすべてのデータソースを自動的に選択・接続するには、「**推奨設定**」の「**利用可能なデータソースを接続**」を選択してください。 Microsoft Sentinel **Data Connectors**ページで追加設定が必要なデータソースはリストにマークされています。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **設定→設定** **&gt;に**行ってください。
3. **Microsoft Sentinel**を選択してください。
4. **UEBA** を選択します。
5. **ディレクトリサービスの同期**で、少なくとも1つのディレクトリサービスが同期**が有効になっている**か確認してください。
6. **Microsoft XDRのデータソース**で、UEBAに解析させたいデータソースを選択してください。

    利用可能なすべてのソースを選択するには、テーブルヘッダーのチェックボックスを選択してください。
7. **接続**を選択します。
8. 選択した各ソースのステータスが **「接続済み**」であることを確認してください。

    [Image: 主な Microsoft Sentinel ワークスペースが選択され、Microsoft XDR データソースが利用可能になった UEBA 設定のスクリーンショット。]

Note

Microsoft Defender XDRのソースはあなたのプライマリワークスペースに関連付けられています。 別のワークスペースを選択すると、**Microsoft XDRのデータソース**セクションが無効化され、プライマリワークスペースへの切り替えが促されます。

[Image: UEBA設定のスクリーンショットで、セカンダリのMicrosoft Sentinelワークスペースが選択され、Microsoft XDRのデータソースが無効化された状態。]

このセクションは、少なくとも1つのディレクトリサービスの同期を有効にするまで無効にします。

### Microsoft Defender XDRのデータソースを切断する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **設定→設定** **&gt;に**行ってください。
3. **Microsoft Sentinel**を選択してください。
4. **UEBA** を選択します。
5. **Microsoft XDRのデータソース**で、UEBAに分析してもらいたくない接続されたデータソースを選択します。
6. **切断**を選択します。
7. 選択した各ソースが「 **切断」**の状態であることを確認してください。

### サードパーティのデータソースを接続する

対象となる第三者データやその他の非XDRデータをMicrosoft Sentinelワークスペース内の対象テーブルに接続することができます。

Note

**Microsoft Defender XDR のソース**は、あなたの Microsoft 365 E5 の資格に基づいて利用可能です。 UEBAに分析してもらいたいソースを選択し、接続しなければなりません。

 対象となるデータが選択した Microsoft Sentinel ワークスペースに取り込まれた後、**サードパーティやその他の非 XDR ソース**が利用可能になります。 これらのソースは別々に繋げなければなりません。 データはサポートされているどの方法でも取り込み可能です。Microsoft Sentinelのデータコネクタは必須ではありません。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **設定→設定** **&gt;に**行ってください。
3. **Microsoft Sentinel**を選択してください。
4. **UEBA** を選択します。
5. **ディレクトリサービスの同期**で、少なくとも1つのディレクトリサービスが同期**が有効になっている**か確認してください。
6. **Microsoft Sentinelのデータソース**で、接続したいソースを見つけてください。
7. ソースが利用できない場合は、選択したワークスペース内の適格なテーブルにデータが取り込まれているか確認してください。
8. ソースを選択し、次に **「接続**」を選択します。
9. ソースが **接続**済みの状態であることを確認してください。

選択したワークスペース内の適格なテーブルにデータが取り込まれていない場合、ソースは利用できません。

### UEBAの結果をレビュー

UEBAが接続されたソースからのデータの処理を開始後、Microsoft Defenderポータルで得られたインサイトを確認できます。

接続されたMicrosoft Defender XDRソースに対して、UEBAはユーザーや他のエンティティに追加のコンテキストを提供する異常を生成します。 狩猟や調査には以下の表を利用できます:

- `BehaviorAnalytics`
- `Anomalies`

対象となる第三者およびその他の非XDRデータソースについては、行動記録は以下の場所で利用可能です:

- `BehaviorInfo`
- `BehaviorEntities`

これらの結果を使って、疑わしい活動の調査、エンティティの文脈の確認、脅威の探索、分析ルールの作成に活用してください。

UEBAの出力は、UEBAが有効になっているMicrosoft Sentinelワークスペースに関連付けられたLog Analyticsワークスペースに書き込まれます。 Log Analyticsの料金が発生します。

### Limitations

次の制限事項が適用されます。

- Microsoft Defender XDRのデータソースは、プライマリのMicrosoft Sentinel Workspaceからのみ接続可能です。
- **Microsoft XDRのデータソース**セクションは、別のワークスペースを選択すると無効化されます。
- Active DirectoryまたはMicrosoft Entra IDのディレクトリサービスの同期が少なくとも1つ有効化されている必要があります。
- この記事で挙げたサポートされているMicrosoft Defender XDRのデータソースのみが、この体験を通じて直接接続可能です。
- UEBAの出力はLog Analyticsに書き込み、Log Analyticsの料金が発生します。
- サポートされたMicrosoft Defender XDRテーブルから利用できないファーストパーティデータは、Microsoft Sentinelに取り込まれる必要があります。
- サードパーティやその他のXDR以外のデータは、UEBAに接続する前に対象テーブルに取り込みなければなりません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/fetch-incidents"} -->
## Microsoft Defender XDR インシデントを取得する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/fetch-incidents
- Service: defender-xdr
- Article date: 2021-10-25
- Summary: 顧客テナントからMicrosoft Defender XDRインシデントをフェッチする方法について説明します

**適用対象:**

- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

注:

このアクションは MSSP によって実行されます。

アラートを取得する方法は 2 つあります。

- SIEM メソッドの使用
- API の使用

### SIEM にインシデントをフェッチする

SIEM システムにインシデントをフェッチするには、次の手順を実行する必要があります。

- 手順 1: サード パーティ製アプリケーションを作成する
- 手順 2: 顧客のテナントからアクセス トークンと更新トークンを取得する
- 手順 3: Microsoft Defenderでアプリケーションを許可する

#### 手順 1: Microsoft Entra IDでアプリケーションを作成する

アプリケーションを作成し、顧客のMicrosoft Defender テナントからアラートを取得するためのアクセス許可を付与する必要があります。

1. [Microsoft Entra 管理センター](https://aad.portal.azure.com/)にサインインします。
2. **[Microsoft Entra ID**&gt;アプリの登録] を選択**します**。
3. [ **新しい登録**] をクリックします。
4. 次の値を指定します。

    - 名前: SIEM MSSP コネクタ &lt;Tenant\_name&gt; (Tenant\_nameをテナントの表示名に置き換えます)
    - サポートされているアカウントの種類: この組織のディレクトリ内のアカウントのみ
    - リダイレクト URI: [Web] を選択し、「 `https://<domain_name>/SiemMsspConnector`」と入力します( &lt;domain\_name&gt; をテナント名に置き換えます)
5. **[登録]** をクリックします。 アプリケーションは、所有しているアプリケーションの一覧に表示されます。
6. アプリケーションを選択し、[ **概要**] をクリックします。
7. **[アプリケーション (クライアント) ID**] フィールドの値を安全な場所にコピーします。これは次の手順で必要になります。
8. 新しいアプリケーション パネル **で [証明書 & シークレット** ] を選択します。
9. [ **新しいクライアント シークレット**] をクリックします。

    - 説明: キーの説明を入力します。
    - 期限切れ: **[1 年で**] を選択します
10. [ **追加]** をクリックし、クライアント シークレットの値を安全な場所にコピーします。これは次の手順で必要になります。

#### 手順 2: 顧客のテナントからアクセス トークンと更新トークンを取得する

このセクションでは、PowerShell スクリプトを使用して顧客のテナントからトークンを取得する方法について説明します。 このスクリプトでは、前の手順のアプリケーションを使用して、OAuth 承認コード フローを使用してアクセス トークンと更新トークンを取得します。

資格情報を指定したら、アプリケーションが顧客のテナントでプロビジョニングされるように、アプリケーションに同意を付与する必要があります。

1. 新しいフォルダーを作成し、 `MsspTokensAcquisition`という名前を付けます。
2. [LoginBrowser.psm1 モジュールを](https://github.com/shawntabrizi/Microsoft-Authentication-with-PowerShell-and-MSAL/blob/master/Authorization%20Code%20Grant%20Flow/LoginBrowser.psm1)ダウンロードし、`MsspTokensAcquisition` フォルダーに保存します。

    注:

    30 行目で、 `authorzationUrl` を `authorizationUrl` に置き換えます。
3. 次の内容のファイルを作成し、フォルダーに `MsspTokensAcquisition.ps1` という名前で保存します。

    ```powershell
    param (
        [Parameter(Mandatory=$true)][string]$clientId,
        [Parameter(Mandatory=$true)][string]$secret,
        [Parameter(Mandatory=$true)][string]$tenantId
    )
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    
    # Load our Login Browser Function
    Import-Module .\LoginBrowser.psm1
    
    # Configuration parameters
    $login = "https://login.microsoftonline.com"
    $redirectUri = "https://SiemMsspConnector"
    $resourceId = "https://graph.windows.net"
    
    Write-Host 'Prompt the user for his credentials, to get an authorization code'
    $authorizationUrl = ("{0}/{1}/oauth2/authorize?prompt=select_account&response_type=code&client_id={2}&redirect_uri={3}&resource={4}" -f
                        $login, $tenantId, $clientId, $redirectUri, $resourceId)
    Write-Host "authorzationUrl: $authorizationUrl"
    
    # Fake a proper endpoint for the Redirect URI
    $code = LoginBrowser $authorizationUrl $redirectUri
    
    # Acquire token using the authorization code
    
    $Body = @{
        grant_type = 'authorization_code'
        client_id = $clientId
        code = $code
        redirect_uri = $redirectUri
        resource = $resourceId
        client_secret = $secret
    }
    
    $tokenEndpoint = "$login/$tenantId/oauth2/token?"
    $Response = Invoke-RestMethod -Method Post -Uri $tokenEndpoint -Body $Body
    $token = $Response.access_token
    $refreshToken= $Response.refresh_token
    
    Write-Host " ----------------------------------- TOKEN ---------------------------------- "
    Write-Host $token
    
    Write-Host " ----------------------------------- REFRESH TOKEN ---------------------------------- "
    Write-Host $refreshToken
    ```
4. `MsspTokensAcquisition` フォルダーで管理者特権の PowerShell コマンド プロンプトを開きます。
5. 次のコマンドを実行します。`Set-ExecutionPolicy -ExecutionPolicy Bypass`
6. 次のコマンドを入力します。 `.\MsspTokensAcquisition.ps1 -clientId <client_id> -secret <app_key> -tenantId <customer_tenant_id>`

    - &lt;client\_id&gt;を、前の手順で取得した**アプリケーション (クライアント) ID** に置き換えます。
    - &lt;app\_key&gt;を、前の手順で作成した**クライアント シークレット**に置き換えます。
    - &lt;customer\_tenant\_id&gt;を顧客の**テナント ID に**置き換えます。
7. 資格情報と同意の入力を求められます。 ページ リダイレクトを無視します。
8. PowerShell ウィンドウで、アクセス トークンと更新トークンを受け取ります。 更新トークンを保存して SIEM コネクタを構成します。

#### 手順 3: Microsoft Defenderでアプリケーションを許可する

Microsoft Defenderで作成したアプリケーションを許可する必要があります。

アプリケーションを許可するには、 **ポータル システム設定の管理** アクセス許可が必要です。 それ以外の場合は、アプリケーションを許可するように顧客に要求する必要があります。

1. `https://security.microsoft.com?tid=<customer_tenant_id>`に移動します (&lt;customer\_tenant\_id&gt;を顧客のテナント ID に置き換えます。
2. [&gt;API&gt;] &gt;クリックします。
3. [ **MSSP** ] タブを選択します。
4. 最初の手順の **アプリケーション ID** と **テナント ID を**入力します。
5. [ **アプリケーションの承認]** をクリックします。

SIEM に関連する構成ファイルをダウンロードし、Microsoft Defender XDR API に接続できるようになりました。 詳細については、「 [SIEM ツールにアラートをプルする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。

- ArcSight 構成ファイル/Splunk Authentication Properties ファイルで、シークレット値を設定してアプリケーション キーを手動で書き込みます。
- ポータルで更新トークンを取得する代わりに、前の手順のスクリプトを使用して更新トークンを取得します (または他の方法で取得します)。

### API を使用して MSSP 顧客のテナントからアラートを取得する

REST API を使用してアラートをフェッチする方法については、「REST API を [使用してアラートをプルする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/gathering-threat-intelligence-and-infrastructure-chaining"} -->
## チュートリアル:Microsoft Defenderで脅威インテリジェンスを収集し、インフラチェインを行う - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/gathering-threat-intelligence-and-infrastructure-chaining
- Service: defender-xdr
- Article date: 2026-07-30
- Summary: Microsoft DefenderポータルでMicrosoft Threat Intelligenceを使って、脅威インテリジェンスを収集し、侵害の指標を連結する方法を学びましょう。 MyPillowに対するMagecart侵害の経緯を詳しく見ていきましょう。

このチュートリアルでは、Microsoft Defenderポータル内のMicrosoft Threat Intelligenceを使って、さまざまな種類のインジケーター検索や脅威・敵対者インテリジェンスを収集する方法を案内します。

### Prerequisites

- [Microsoft Defender ポータル](https://security.microsoft.com/)にアクセスします。 [Defender ポータルの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)

### 免責事項

Microsoft脅威インテリジェンスには、リアルタイムの観測データや脅威指標、悪意あるインフラや敵対者脅威ツールを含む場合があります。 Defenderポータル内のIPアドレスやドメイン検索は安全に検索できます。 Microsoftは、明確かつ差し迫った危険をもたらす実際の脅威とみなされるオンラインリソース(例えばIPアドレスやドメイン名)を共有しています。 このチュートリアルを行う際は、悪意のあるシステムとやり取りする際には、最善の判断を下し、不要なリスクを最小限に抑えてください。 Microsoft は、悪意のある IP アドレス、ホスト、ドメインを解放することでリスクを最小限に抑えます。

### 始める前の準備

前述の免責事項にあるとおり、安全のため、不審または悪意のある指標は無害化されています。 検索時にはIPアドレス、ドメイン、ホストの括弧を削除してください。 ブラウザーでこれらのインジケーターを直接検索しないでください。

### インジケーター検索を実行し、脅威と敵対的インテリジェンスを収集する

このチュートリアルでは、Magecartの侵害に関連するインジケーターオブコンプレッショナー(IOC)を用いたインフラのチェーン化を行い、その過程で脅威や敵対者の情報収集方法を解説します。

インフラストラクチャ チェーンでは、インターネットの高度に接続された性質を使用して、重複する詳細または共有特性に基づいて 1 つの IOC を多数に拡張します。 インフラストラクチャ チェーンを構築すると、脅威ハンターまたはインシデント対応者は敵対者のデジタルプレゼンスをプロファイリングし、これらのデータ セット間をすばやくピボットして、インシデントまたは調査に関するコンテキストを作成できます。 インフラストラクチャ チェーンを使用すると、organization内でより効果的なインシデントトリアージ、アラート、アクションを行うこともできます。

**関連するペルソナ:** 脅威インテリジェンス アナリスト、脅威ハンター、インシデント レスポンダー、セキュリティ運用アナリスト

#### Magecart漏水事件の背景

Microsoft は、オンライン小売プラットフォームの何百もの侵害の背後にあるサイバー犯罪グループのシンジケートである Magecart のアクティビティをプロファイリングしてフォローしてきました。 Magecart は、オンライン支払いフォームに入る機密データを盗むスクリプトを、e コマース Web サイトで直接、または侵害されたサプライヤーを通じて挿入します。

2018年10月、Magecart は MyPillow のWebサイト *mypillow[.]com* に侵入し、同社のWebストアにスクリプトを挿入して決済情報を盗み出しました。 スクリプトは、タイポスクワットされたドメイン *mypiltow[.]com* でホストされていました。

MyPillowへの侵害は二段階の攻撃で、最初のスキマーは不正なものと判明して削除されるまでの短時間しか活動していませんでした。 しかし、攻撃者は依然として MyPillow のネットワークにアクセスでき、2018 年 10 月 26 日、Microsoft は新しいドメイン *livechatinc を登録したことを確認しました。org*.

通常、Magecart アクターは、正当なドメインと可能な限り類似したドメインを登録します。 したがって、アナリストが JavaScript コードを見ると、クレジットカード支払い情報をキャプチャし、それを Magecart 独自のインフラストラクチャにプッシュする Magecart の挿入されたスクリプトが見逃される可能性があります。 ただし、Microsoft の仮想ユーザーはドキュメント オブジェクト モデル (DOM) をキャプチャし、バックエンド上のクロールから JavaScript によって行われたすべての動的リンクと変更を見つけます。 その活動を検出し、注入されたスクリプトをMyPillowのウェブストアにホストしていた偽のドメインを特定することができます。

#### Magecartの侵害脅威情報を集める

Defender ポータルの **Intel explorer** ページで、*mypillow[.]com* に対してインフラストラクチャ チェーンを実行するには、次の手順を実行します。

1. [Defender ポータル](https://security.microsoft.com/)にアクセスし、Microsoft 認証プロセスを完了します。 [Defender ポータルの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)
2. &gt;Intel エクスプローラー に移動します。
3. **Intel explorer**の検索バーで*mypillow[.]com*を検索してください。 このドメインに関連付けられた記事 *消費者が眠れなくなる可能性がある 2 件の Magecart 侵害事件* が表示されるはずです。
4. 記事を選択します。 この関連キャンペーンについては、次の情報を入手できます。

    - この記事は 2019 年 3 月 20 日に公開されました。
    - これは、2018 年 10 月に Magecart 脅威アクター グループが MyPillow に違反した方法に関する分析情報を提供します。
5. 記事の [ **パブリック インジケーター** ] タブを選択します。 次の IOC を一覧表示する必要があります。

    - *amerisleep.github[.]io*
    - *cmytuok[.]ページのトップへ*
    - *livechatinc[.]org*
    - *mypiltow[.]com*
6. **Intel explorer** の検索バーに戻り、ドロップダウンで **すべて** を選択し、*mypillow[.]com* をもう一度検索します。
7. 検索結果の [ **ホスト ペア** ] タブを選択します。 ホスト ペアは、パッシブ ドメイン ネーム システム (pDNS) や WHOIS などの従来のデータ ソースが表示されない Web サイト間の接続を明らかにします。 また、リソースが使用されている場所と、その逆の場所も確認できます。
8. ホスト ペアを **First seen** で並べ替え、 *script.src* で **[原因**] としてフィルター処理します。 ページを順に進め、2018 年 10 月に確認されたホスト ペア間の関係を探します。 *mypillow[.]com* が、2018年10月3日から5日にかけて、スクリプトを通じてタイポスクワットされたドメイン *mypiltow[.]com* からコンテンツを取得していることに注意してください。
9. **[Resolutions]** タブを選択し、2018 年 10 月に *mypiltow[.]com* の名前解決先となっていた IP アドレスを軸に、関連情報を調べます。

    *mypillow[.]com* に対してもこの手順を繰り返します。 2018 年 10 月の 2 つのドメインの IP アドレスの違いは次のとおりです。

    - *mypiltow[.]com* が解決された IP アドレス 195.161.41[.]65 は、ロシアでホストされていました。
    - 2つのIPアドレスは異なる自律システム番号(ASN)を使用していました。
10. [ **概要** ] タブを選択し、[ **アーティクル** ] セクションまで下にスクロールします。 *mypiltow[.]com* に関連する次の公開済みの記事が表示されるはずです:

    - *RiskIQ: Magecart によって挿入された URL と C2 ドメイン、2022 年 6 月 3 日から 14 日*
    - *RiskIQ: Magecart によって挿入された URL と C2 ドメイン、2022 年 5 月 20 日から 27 日*
    - *2022年第1四半期のコモディティ・スキミング & マジェカートの動向*
    - *RiskIQ: 2022 年初頭のマジェカート グループ 8 の活動*
    - *マジェカートグループ8不動産:スキミンググループに関連するホスティングパターン*
    - *ホモグリフ攻撃で使用されるインタースキミングキット*
    - *Magecartグループ8がNutriBullet.comに潜り込み、増え続ける被害者リストに追加*

    これらの記事を一つ一つ確認し、Magecart脅威アクターグループについて見つけられる追加情報（標的、戦術・技術・手順（TTP）、その他のIOCなど）を記録してください。
11. **WHOIS** タブを選択し、*mypillow[.]com* と *mypiltow[.]com* の WHOIS 情報を比較します。 次の詳細に注意してください。

    - *mypillow の WHOIS レコード[.]* 2011 年 10 月の com は、My Pillow Inc. がドメインを明確に所有していることを示しています。
    - 2018年10月時点の*mypiltow[.]com*のWHOISレコードによると、このドメインは香港特別行政区で登録されており、Domain ID Shield Service CO によってプライバシー保護されています。
    - *mypiltow[.]com*のレジストラはOnlineNIC, Inc.です。

    これまでに分析された住所レコードと WHOIS の詳細を考えると、アナリストは、中国のプライバシー サービスが主に米国に拠点を置く企業のロシアの IP アドレスを保護しているのが奇妙だと思うはずです。
12. **Intel Explorer** の検索バーに戻り、*livechatinc[.]org* を検索します。これで、「*Magecart Group 8 Blends into NutriBullet.com Adding To Their Growing List of Victims*」という記事が検索結果に表示されます。
13. 記事を選択します。 この関連キャンペーンについては、次の情報を入手できます。

    - 記事は 2020 年 3 月 18 日に公開されました。
    - この記事は、Nutribullet、Amerisleep、ABS-CBN も、Magecart 脅威アクター グループの犠牲者であることを示しています。
14. [ **パブリック インジケーター** ] タブを選択します。次の IOC が一覧表示されます。

    - **URL:** hxxps://coffemokko[.]com/tr/, hxxps://freshdepor[.]com/tr/, hxxps://prodealscenter[.]c4m/tr/, hxxps://scriptoscript[.]com/tr/, hxxps://swappastore[.]com/tr/
    - **ドメイン:** 3lift[.]org, abtasty[.]net, adaptivecss[.]org, adorebeauty[.]org, all-about-sneakers[.]org, amerisleep.github[.]io, ar500arnor[.]com, authorizecdn[.]com, bannerbuzz[.]info, battery-force[.]org, batterynart[.]com, blackriverimaging[.]org, braincdn[.]org, btosports[.]net, cdnassels[.]com, cdnmage[.]com, chicksaddlery[.]net, childsplayclothing[.]org, christohperward[.]org, citywlnery[.]org, closetlondon[.]org, cmytuok[.]top, coffemokko[.]com, coffetea[.]org, configsysrc[.]info, dahlie[.]org, davidsfootwear[.]org, dobell[.]su, elegrina[.]com, energycoffe[.]org, energytea[.]org, etradesupply[.]org, exrpesso[.]org, foodandcot[.]com, freshchat[.]info, freshdepor[.]com, greatfurnituretradingco[.]org, info-js[.]link, jewsondirect[.]com, js-cloud[.]com, kandypens[.]net, kikvape[.]org, labbe[.]biz, lamoodbighats[.]net, link js[.]link, livechatinc[.]org, londontea[.]net, mage-checkout[.]org, magejavascripts[.]com, magescripts[.]pw, magesecuritys[.]com, majsurplus[.]com, map-js[.]link, mcloudjs[.]com, mechat[.]info, melbounestorm[.]com, misshaus[.]org, mylrendyphone[.]com, mypiltow[.]com, nililotan[.]org, oakandfort[.]org, ottocap[.]org, parks[.]su, paypaypay[.]org, pmtonline[.]su, prodealscenter[.]com, replacemyremote[.]org, sagecdn[.]org, scriptoscript[.]com, security-payment[.]su, shop-rnib[.]org, slickjs[.]org, slickmin[.]com, smart-js[.]link, swappastore[.]com, teacoffe[.]net, top5value[.]com, track-js[.]link, ukcoffe[.]com, verywellfitnesse[.]com, walletgear[.]org, webanalyzer[.]net, zapaljs[.]com, zoplm[.]com
15. **Intel エクスプローラー**の検索バーに戻り、*mypillow を検索します。com*. 次に、[ **ホスト ペア** ] タブに移動し、[ **最初に表示**] でホスト ペアを並べ替え、2018 年 10 月に発生したホスト ペアの関係を探します。

    *www.mypillow[.]com* から *secure.livechatinc[.]org* への通信が 2018 年 10 月 26 日に初めて観測されたことに注目してください。これは、*www.mypillow[.]com* から *secure.livechatinc[.]org* へのスクリプトの GET リクエストが観測されたためです。この関係性は 2018 年 11 月 19 日まで続きました。

    さらに、*secure.livechatinc[.]org* は後者のサーバーにアクセスするため、*www.mypillow[.]com* に接続しました（*xmlhttprequest*）。
16. *mypillow[.]com* のホスト ペアの関係をさらに確認します。 *mypillow[.]com* には、次のドメインとのホスト ペア関係があります。これは、*ドメイン名 secure.livechatinc と似ています。org*:

    - *cdn.livechatinc[.]com*
    - *secure.livechatinc[.]com*
    - *api.livechatinc[.]com*

    リレーションシップの原因は次のとおりです。

    - script.src
    - iframe.src
    - 不明
    - topLevelRedirect
    - img.src
    - xmlhttprequest

    Livechat は、オンライン小売業者がパートナー リソースとして Web サイトに追加できるライブ サポート チャット サービスです。 MyPillow を含む複数の e コマース プラットフォームで使用されます。 ライブチャットの公式サイトは実際に livechatinc であるため、この偽のドメインは興味深いです *[.]com*. したがって、この場合、脅威アクターはトップレベル ドメインの入力ミスを使用して、MyPillow Web サイトに 2 番目のスキマーを配置したという事実を隠しました。
17. 戻って、*secure.livechatinc[.]org* とのホストペアの関係を見つけ、そのホスト名を起点に調査を進めます。 **[Resolutions]** タブで、2018 年 10 月にこのホストの名前解決先が 212.109.222[.]230 であったことを確認できます。

    この IP アドレスはロシアでもホストされており、ASN organizationは JSC IOT であることに注意してください。
18. **Intel エクスプローラー**の検索バーに戻り、*secure.livechatinc を検索します。org*.次に、[**WHOIS**] タブに移動し、2018 年 12 月 25 日からレコードを選択します。

    このレコードに使用されているレジストラは OnlineNIC Inc. で、これは同じキャンペーン中に *mypiltow[.]com* の登録にも使用されたものです。 2018 年 12 月 25 日の記録に基づいて、ドメインで mypiltow と同じ中国のプライバシー保護サービス Domain ID Shield Service も使用されていることに注目 *してください。com*.

    12月の記録では以下のネームサーバーを使用しており、これは2018年10月1日のmypiltow[.]の記録と同じものでした *。com*。

    - ns1.jino.ru
    - ns2.jino.ru
    - ns3.jino.ru
    - ns4.jino.ru
19. [ **ホスト ペア** ] タブを選択します。2018 年 10 月から 11 月までのホスト ペアの関係は次のとおりです。

    - *secure.livechatinc[.]org* は、2022 年 11 月 19 日にユーザーを *secure.livechatinc.com* にリダイレクトしました。 このリダイレクトは、検出を回避するための難読化手法である可能性が高くなります。
    - *www.mypillow[.]com* は、2018 年 10 月 26 日から 2022 年 11 月 19 日までの間、*secure.livechatinc[.]org*（偽の LiveChat サイト）でホストされているスクリプトを読み込んでいました。 この期間中、 *www.mypillow[.]com* のユーザー購入が侵害される可能性があります。
    - *secure.livechatinc[.]org* は、実際の MyPillow ウェブサイトをホストしているサーバー *www.mypillow[.]com* に対して、2018年10月27日から29日にかけてデータ（*xmlhttprequest*）をリクエストしていました。

### リソースをクリーンアップする

このセクションにはクリーンアップするリソースはありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/gathering-vulnerability-intelligence"} -->
## チュートリアル:Microsoft Defenderで脆弱性インテリジェンスを収集する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/gathering-vulnerability-intelligence
- Service: defender-xdr
- Article date: 2026-07-30
- Summary: Microsoft DefenderポータルでMicrosoft Threat Intelligenceを使って脆弱性インテリジェンスを収集する練習をしましょう。

このチュートリアルでは、Microsoft Defenderポータル内のMicrosoft Threat Intelligenceを使って脆弱性インテリジェンスを収集するための複数の指標検索方法を解説します。

### Prerequisites

- [Microsoft Defender ポータル](https://security.microsoft.com/)にアクセスします。 [Defender ポータルの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)

### 免責事項

Microsoft脅威インテリジェンスには、リアルタイムの観測データや脅威指標、悪意あるインフラや敵対者脅威ツールを含む場合があります。 Defenderポータル内のIPアドレスやドメイン検索は安全に検索できます。 Microsoftは、明確かつ差し迫った危険をもたらす実際の脅威とみなされるオンラインリソース(例えばIPアドレスやドメイン名)を共有しています。 このチュートリアルを行う際は、悪意のあるシステムとやり取りする際には、最善の判断を下し、不要なリスクを最小限に抑えてください。 Microsoft は、悪意のある IP アドレス、ホスト、ドメインを解放することでリスクを最小限に抑えます。

### 始める前の準備

免責事項が以前に述べていたように、不審なインジケーターと悪意のあるインジケーターは、あなたの安全のために恨まれます。 検索時にはIPアドレス、ドメイン、ホストの括弧を削除してください。 ブラウザーでこれらのインジケーターを直接検索しないでください。

### Microsoft DefenderポータルでIntel エクスプローラーを開く

1. [Defender ポータル](https://security.microsoft.com/)にアクセスし、Microsoft 認証プロセスを完了します。 [Defender ポータルの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)
2. &gt;] に移動します。

### Intel Explorer のホーム ページの機能について説明します

1. ドロップダウン メニューを選択して、Intel エクスプローラーの検索バー のオプションを確認します。
2. 下にスクロールして、それぞれのセクションの注目記事と最近の記事を確認します。

### インジケーター検索を実行し、脆弱性インテリジェンスを収集する

1. *Intelエクスプローラー*の検索バーで**CVE-2020-1472**を検索し、関連するIntelプロファイルの*CVE-2020-1472 - Netlogonの権限昇格*脆弱性を選択して確認してください。
2. プロファイルの [ **関連記事** ] タブを選択し、 *記事「グラフィック: ナイロン台風 (NICKEL) Use New Backdoor in Attacks Targeting Foreign Ministr ministries*」を選択します。
3. この新しく開いた記事の **パブリック インジケーターを選択します**。 IP アドレス 50.116.3 が表示されます。一覧表示された指標の中で164。
4. **Intel エクスプローラー**の検索バーに戻り、*50.116.3 を検索します。164*。
5. [概要] タブで次の結果を **確認** します。

    - 評価
    - Articles
    - Services
    - 解決策
    - 証明 書

    また、対応するタブで情報を選択して確認することもできます。
6. [解像度] タブ **を** 選択し、[ *piwik.enpers] を選択します。com*.
7. このドメインの解決策、WHOIS、証明書、サブドメイン、トラッカー、コンポーネント、Cookie、DNS、逆引き DNS データ セットを確認します。
8. 前の手順の各成果物検索を実行します。 **Intelエクスプローラー**の検索バーのドロップダウンメニューで、さまざまな検索オプションを参照して活用することができます。

### リソースをクリーンアップする

このセクションにはクリーンアップするリソースはありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/get-started"} -->
## Microsoft Defender XDR の使用を開始する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/get-started
- Service: defender-xdr
- Article date: 2024-04-10
- Summary: Microsoft Defender XDRの使用を開始するために必要な手順について説明します

**適用対象:**

- Microsoft Defender XDR

Microsoft Defenderは、企業全体のセキュリティを監視および管理できる統合されたエクスペリエンスです。 ID、エンドポイント、データ、アプリ、電子メール、コラボレーション ツール間で統合されたアラートを使用して、脅威の調査と対応が中央の場所で行われるようになりました。

この短いビデオでは、Microsoft Defender XDRが Microsoft 365 全体の脅威の防止、検出、調査、修復にどのように役立つかについて説明します。

Microsoft のセキュリティ製品スイートを初めて使用する場合でも、個々のワークフローに慣れている場合でも、このトピックでは、Microsoft Defender XDRの使用を開始するために必要な簡単な手順について説明します。

[Image: Microsoft Defender ポータルの使用を開始する手順]

一般に、開始するには次の手順を実行する必要があります。

- **[手順 1: Microsoft Defender XDRを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)** まず、適切なライセンスが設定されていて、ポータルにアクセスできるようにロールが割り当てられていることを確認して、サービスを有効にする必要があります。

    その後、いくつかの簡単な設定を実行し、サービスがオンになっていることを確認できます。
- **[手順 2: サポートされているサービスをデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-supported-services)** 最初の手順を完了したら、Microsoft Defenderに付属するサポートされているサービスをデプロイする必要があります。 サービスをデプロイすると、ネットワーク全体の資産からのシグナルの可視性が効果的に向上します。

### 主な機能

Microsoft Defenderを有効にしてサービスをデプロイすると、次の主要な機能にアクセスできます。

| 能力 | 説明 |
| --- | --- |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | 強力な行動センサー、クラウド分析、脅威インテリジェンスを中心に構築されたエンドポイント保護スイート |
| Microsoft Defender for Office 365 | メールやその他のコラボレーション ツールを含む、Office 365のアプリとデータの高度な保護 |
| Microsoft Defender for Identity | 相関 Active Directory シグナルを使用して、高度な脅威、侵害された ID、悪意のあるインサイダーから防御する |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | Microsoft およびサード パーティのクラウド サービス全体のサイバー脅威を特定して対処する |

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/governance-relationships"} -->
## マルチテナント組織のガバナンス関係を使用して委任されたアクセスを構成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/governance-relationships
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: Microsoft Defenderポータルでガバナンス関係を設定し、マルチテナント組織やMSSP向けに顧客または組織のテナント間でアクセスを委任できます。

この記事では、マルチテナント組織とマネージド セキュリティ サービス プロバイダー (MSSP) のガバナンス関係を構成して、Microsoft Defender ポータルを介して顧客テナントへの委任されたアクセスを管理する方法について説明します。

### Overview

ガバナンス関係とは、2つのMicrosoft Entraテナント間の指向的な接続であり、アクセスを管理するホームテナントが複数の顧客テナント(権限を委譲するテナント)間で細かい役割割り当てを用いてセキュリティ運用を管理できるようにします。 この機能は、複数のMicrosoft Entra テナントにわたってセキュリティ サービスを提供する必要があるマルチテナント組織 (MTO) とマネージド セキュリティ サービス プロバイダー (MSP) をサポートします。

Microsoft Defenderのガバナンス関係は、管理権限の委任に[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)と同じモデルを使用していますが、[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)(クロスドメイン脅威検知・対応)ワークロードをサポートするために拡張されています。 Microsoft Defenderのガバナンス関係を構成することで、管理テナント内のグループに特定のセキュリティ ロールを割り当てることができます。これにより、完全な管理アクセス権を付与することなく、管理テナントのセキュリティ インシデント、アラート、構成を管理できます。

管理者は引き続き管理テナント内でアカウントを使用しています。 テナントガバナンスは、ガバナンスされたテナント内でローカル管理者アカウントやMicrosoft EntraのB2Bゲストアカウントを作成することはありません。 代わりに、ガバナンスポリシーテンプレートで選択されたセキュリティグループは、ガバナントされたテナント内でリモートテナントグループとして表現されます。 [Microsoft GraphのテナントガバナンスAPI](https://learn.microsoft.com/ja-jp/graph/api/resources/tenantgovernanceservices-tenantgovernance-overview)を使えば、ガバナンス関係やテンプレートの自動化が可能です。

#### 主な概念

この記事では、次の用語を使用します。

- **管理テナント**: 他のテナントへのアクセスを管理するホーム テナント ( *ホーム テナント* または *テナントの管理*とも呼ばれます)
- **管理テナント**: 管理テナントへのアクセスを許可する顧客テナント ( *ターゲット テナント* または *マネージド テナント*とも呼ばれます)
- **ガバナンス関係**: 2 つの Microsoft Entra テナント間の一方向の接続。 1 つのテナントが *管理* テナントとして機能し、もう 1 つのテナント *が管理テナント* として機能します。
- **CSP**: クラウド ソリューション プロバイダー - クラウド サービスを販売する Microsoft パートナー

### Prerequisites

委任されたアクセスを構成する前に、次の要件を満たしていることを確認してください。

ライセンス：

- どちらのテナントでも、少なくとも 1 つの Microsoft Entra ID P1 ライセンスが必要です。
- どちらのテナントでも、Microsoft Defenderで少なくとも 1 つのMicrosoft 365 E5 ライセンスまたはMicrosoft Sentinelが有効になっている必要があります。

権限：

- 管理テナント内で [テナント ガバナンス関係管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#tenant-governance-relationship-administrator) ロールを持つユーザー。
- 管理されたテナントから招待を送信するには、ユーザーに [テナント ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#tenant-governance-administrator) ロールが必要です。
- リモート テナント グループにアクセス許可を割り当てるには、ユーザーは Azure RBAC の [ユーザー アクセス管理者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/privileged#user-access-administrator) ロールと、Entra RBAC の少なくとも [ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator) ロールを持っている必要があります。

### テナント ガバナンス設定を有効にする

委任されたアクセスを構成する前に、ガバナンスの招待を受け取るために、管理されたテナントを有効にする必要があります。 招待 **を有効にする** 設定はデフォルトで無効です。

Microsoft Defender ポータルの管理されたテナントで、**System**&gt;**Permissions**&gt;**Delegated Access** に移動し、[**招待を有効にする**] トグルをオンにします。

[Image: テナント設定で有効になっているガバナンスの招待を示すスクリーンショット。]

### 委任されたアクセスを設定する

テナント ガバナンスのセットアップ プロセスには、3 つの手順が含まれます。管理テナントは招待を送信し、管理テナントはアクセス要求を作成して送信し、管理されたテナントは要求を承認します。

#### 手順 1: 管理されたテナントから招待を送信する

管理されたテナントは、管理テナントに招待を送信することで関係を開始します。

1. 管理されたテナントで、Microsoft Defender ポータルにサインインします。
2. **[System**&gt;**Permissions**&gt;**Delegated Access**] に移動します。
3. **[Send invitation] (招待状の送信)** を選択します。

    [Image: 招待の送信オプションを持つ委任されたアクセス インターフェイスのスクリーンショット。]
4. 招待する管理テナントのテナント ID を入力します。

    [Image: 招待のテナント ID を入力する場所を示すスクリーンショット。]
5. [ **送信] を** 選択して招待を送信します。

#### 手順 2: 管理テナントからアクセス要求を作成して送信する

統治テナントが招待を受け取った後、委任されたアクセス権限を定義する関係テンプレートが作成されます。

1. 管理テナントで、Microsoft Defender MTO ポータルにサインインします。
2. **[System**&gt;**Delegated Access**] に移動します。
3. [ **アクセス テンプレートの作成] を選択します**。

    [Image: アクセス テンプレート インターフェイスの作成のスクリーンショット。]
4. 次の情報を使用してアクセス テンプレートを定義します。

    - **テンプレート名**: このアクセス テンプレートのわかりやすい名前
    - **Microsoft Entra の組み込みロール**: 割り当てるロールを 1 つ以上選択してください
    - **セキュリティ グループ**: 割り当てられたロールを受け取る管理テナントからセキュリティ グループを選択します

    [Image: アクセス テンプレートを定義するためのフィールドを示すスクリーンショット。]
5. [ **関係要求の送信] を選択します**。

    [Image: リレーションシップ要求の送信オプションのスクリーンショット。]
6. 招待した管理されたテナントを選択し、[送信] を選択 **します**。

    [Image: ガバナンス関係要求の送信を示すスクリーンショット。]

#### 手順 3: 管理されたテナントでアクセス要求を承認する

管理されるテナント管理者は、委任されたアクセス要求を確認して承認します。

1. 管理されたテナントで、Microsoft Defender ポータルにサインインします。
2. **[System**&gt;**Permissions**&gt;**Microsoft XDR アクセス許可**] に移動します。
3. 保留中のアクセス要求を確認し、[ **承認]** または [拒否] を選択 **します**。

    [Image: アクセス要求を承認または拒否するオプションを示すスクリーンショット。]
4. 承認後、確認メッセージが表示されます。

承認が完了すると、指定したセキュリティ グループのユーザーは、定義されたロールに基づいて管理されたテナントのアクセス許可を受け取ります。

### Microsoft Sentinelのテナント ガバナンスアクセス許可を構成する

リレーションシップ テンプレートで使用されるセキュリティ グループは、管理されるテナントに "リモート テナント グループ" として同期されます。これらのグループを管理テナントのMicrosoft Sentinelロールに割り当てて、マルチテナント管理機能を有効にすることができます。 これらのグループをDefender URBACやAzure Resource Manager(ARM)リソースに割り当てることで、Microsoft Sentinelの管理機能を有効にすることができます。

Microsoft Sentinelロールを割り当てると、次のようなマルチテナント管理機能が有効になります。

- アラートとインシデント管理
- 脅威情報
- 狩猟
- コンテンツの配布
- Defender ポータルを使用した直接管理

#### オプション1 - URBACで権限を割り当てる

Microsoft Defender の統合 RBAC でカスタム ロールを作成するには、次のいずれかのロールまたはアクセス許可が割り当てられている必要があります。

- Microsoft Entra ID で、少なくとも「セキュリティ管理者」の権限がある。
- Microsoft Defender Unified RBAC で割り当てられたすべての承認のアクセス許可。

以下の手順に従って、委任されたリモートテナントグループにMicrosoft Sentinelの権限を付与してください。

1. 管理されたテナントで[Defender Portal](https://security.microsoft.com)にサインインしてください
2. **セットアップ&設定**&gt;**権限**へ移動してください。
3. 役割を選択してください。
4. 割り当てたいロールを選択するか作成してください([Sentinel のロールを Defender URBAC にマッピング](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles))。
5. 新しい課題を作成したり、既存の課題を編集したりしてください。

    [Image: URBAC Sentinel の Contributor ロールのスクリーンショットで、[Assignments] セクションの [Add new assignment] がハイライトされています。]
6. Sentinel へのアクセスを許可するリモート テナント グループを追加してください。
7. **データ コレクション**で、対象となるワークスペースを選択します。

    [Image: 割り当て追加ペインのスクリーンショットで、割り当て名、選択したリモートテナントグループ、Microsoft Sentinelのデータコレクションがハイライトされています。]
8. 割り当てを完了するには、**Add** を選択してください。

#### オプション2 - リソースグループに権限を割り当てる

本節で説明するMicrosoft Sentinel Azure RBAC割り当ては、選択したリソースへの管理プレーンアクセス権を付与します。 Azure Storageのブロブデータを読み取る権限やAzure Key Vaultの秘密など、データプレーンへのアクセスを自動的に付与するわけではありません。 必要なデータプレーン役割は別途割り当て、最小権限原則に従ってください。

アクセス許可を割り当てる前に、Azure RBAC に[ユーザー アクセス管理者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/privileged#user-access-administrator)ロールがあり、少なくとも Entra RBAC の[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)ロールがあることを確認します。

以下の手順に従って、委任されたリモートテナントグループにMicrosoft Sentinelの権限を付与してください。

1. 管理されるテナントで、[Azure portal](https://portal.azure.com)にサインインします。
2. リソース グループに移動します。
3. **Access Control (IAM)** を選択します。
4. [**追加**]&gt;[**役割の割り当ての追加**] を選択します。
5. 割り当てる Microsoft Sentinel ロールを選択します (たとえば、Microsoft Sentinel 共同作成者)。

    [Image: ロールの割り当てを示すAccess Control パネルのスクリーンショット。]
6. [ **メンバー** ] タブの [ **アクセスの割り当て先**] で、[ **リモート テナント グループ**] を選択します。
7. ガバナンス テナントから同期されたセキュリティ グループを選択します。

    [Image: リモート テナント グループへのロールの割り当てを示すスクリーンショット。]
8. **確認 + 割り当て** を選択して割り当てを完了します。

### Troubleshooting

ガバナンス関係を構成するときの一般的な問題を解決するには、次のガイダンスを使用します。

#### テンプレートの作成時にセキュリティ グループが表示されない

**現象**: リレーションシップ テンプレートを作成するときに、セキュリティ グループが一覧に表示されません。

**原因**: ガバナンス関係の委任では、特定の条件を満たすセキュリティ グループのみがサポートされます。

**解決策**: セキュリティ グループが次の要件を満たしていることを確認します。

- SecurityEnabled プロパティが true に設定されている
- IsAssignableToRole プロパティが true に設定されている
- Microsoft 365 グループ (統合グループ) ではない

これらの条件を満たしていないセキュリティ グループは、ガバナンス関係の委任ではサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/hunting-overview"} -->
## Microsoft Defenderポータルにおける脅威ハンティング機能 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/hunting-overview
- Service: defender-xdr
- Article date: 2026-08-19
- Summary: Microsoft Defenderポータルの脅威ハンティング機能について学びましょう。

セキュリティ脅威のハンティングは、脅威ハンティングのあらゆる段階(先手、受動、事後)で最も効果的な、高度にカスタマイズ可能な活動です。 Defenderポータルは、Microsoft Defender XDRやMicrosoft Sentinelのハンティングツールを各段階で提供しています。 これらのツールは、キャリアを始めたばかりのアナリストや、高度な狩猟手法を使う経験豊富な脅威ハンターに適しています。 あらゆるレベルの脅威ハンターは、技術やクエリ、発見をチームと共有できる機能の恩恵を受けています。

### ハンティング ツール

Defender ポータルでのハンティング クエリの基盤は、Kusto 照会言語 (KQL) にあります。 KQL は、クラウド環境のビッグ データ ストアを検索するために最適化された強力で柔軟な言語です。 ただし、複雑なクエリを作成することは、脅威を探す唯一の方法ではありません。 Defender ポータル内のハンティング ツールとリソースを次に示します。これは、ハンティングを手の届くところに持ち込むよう設計されています。

- [**高度なハンティングにおけるMicrosoft Security Copilot**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot)は、会話型ハンティング用のThreat Hunting Assistantや自然言語からKQLを生成するQuery Assistantなどのプレリリース機能を提供しています。
- [**ガイドモード**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-builder) は、KQLやデータスキーマを知らなくても意味のあるハンティングクエリを作成するためにクエリビルダーを使用します。
- autosuggest、スキーマ ツリー、サンプル クエリなどの機能を使用して[**クエリを記述する際に役立ちます**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language#get-help-as-you-write-queries)。
- [**コンテンツ ハブ**](https://learn.microsoft.com/ja-jp/azure/sentinel/sentinel-solutions-deploy?tabs=defender-portal#hunting-query)は、Microsoft Sentinelのすぐに使用できるソリューションに一致するエキスパート クエリを提供します。
- [**Microsoft Defender Experts Hunting**](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview)は、支援を必要とするセキュリティオペレーションチームを補完する、別途販売される管理型脅威ハンティングサービスです。

Defender ポータルの次のハンティング ツールを使用して、チームのハンティングの長所を最大限に引き出します。

| ハンティング ツール | Description |
| --- | --- |
| [**高度なハンティング**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) | Defender ポータル サービスから利用できるデータ ソースを表示およびクエリし、チームとクエリを共有します。 Microsoft Sentinelワークスペースをオンボーディングした後は、クエリや機能を含むコンテンツを使用してください。 |
| [**Microsoft Sentinel の探索**](https://learn.microsoft.com/ja-jp/azure/sentinel/hunting) | データソースのセキュリティ脅威を探す。 **ハント**や**ブックマーク**などの専門的な検索・クエリツールを活用しましょう。 |
| [**探しに行く**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-go-hunt) | インシデント内で見つかったエンティティに調査対象をすばやく切り替えます。 |
| [**ハンツ(プレビュー)**](https://learn.microsoft.com/ja-jp/azure/sentinel/hunts) | コラボレーション機能を備えたエンドツーエンドのプロアクティブな脅威ハンティング プロセス。 |
| [**ブックマーク**](https://learn.microsoft.com/ja-jp/azure/sentinel/bookmarks) | クエリとその結果を保存し、注釈や文脈的な観察を追加しましょう。 Defenderポータルでは既存のMicrosoft Sentinelブックマークを見ることはできますが、作成はできません。 上級狩猟ではブックマークは利用できません。 |
| [**概要ルールを使用したハンティング**](https://learn.microsoft.com/ja-jp/azure/sentinel/summary-rules#quickly-find-a-malicious-ip-address-in-your-network-traffic) | 集約ルールを使用して、冗長なログで脅威をハンティングするコストを削減します。 |
| [**MITRE AT&CKマップ(プレビュー)**](https://learn.microsoft.com/ja-jp/azure/sentinel/mitre-coverage#use-the-mitre-attck-framework-in-analytics-rules-and-incidents) | 新しいハンティング クエリを作成するときは、適用する特定の戦術と手法を選択します。 |
| [**履歴データを復元する**](https://learn.microsoft.com/ja-jp/azure/sentinel/restore) | アーカイブされたログからデータを復元し、高性能クエリに活用します。 |
| [**大規模なデータ セットを検索する**](https://learn.microsoft.com/ja-jp/azure/sentinel/search-jobs?tabs=defender-portal) | KQLを使って最大1年分のデータ内の特定のイベントをテーブルで検索できます。 |
| [**脅威分析**](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics) | 新たな脅威を追跡し、Microsoftの脅威調査やインサイトをレビューしましょう。 |
| [**脅威エクスプローラー**](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting) | 電子メールに関連する特殊な脅威を探します。 |

### ハンティング ステージ

以下の表は、脅威ハンティングのすべての段階でDefenderポータルのハンティングツールを最大限に活用する方法を説明しています。

| 狩猟段階 | ハンティング ツール |
| --- | --- |
| **プロアクティブ** - 脅威アクターが実行する前に、環境内の脆弱な領域を見つけます。 不審なアクティビティを早期に検出します。 | - 定期的にエンドツーエンド [のハント(プレビュー)](https://learn.microsoft.com/ja-jp/azure/sentinel/hunts) を実施し、未検出の脅威や悪意ある行動を積極的に探し出し、仮説を検証し、新たな検出、インシデント、脅威インテリジェンスを作成して結果を基に行動します。 - [MITRE ATT&CK マップ(プレビュー)](https://learn.microsoft.com/ja-jp/azure/sentinel/mitre-coverage#use-the-mitre-attck-framework-in-analytics-rules-and-incidents) を使って検出ギャップを特定し、ハイライトされた手法のためにあらかじめ定義されたハンティングクエリを実行します。 - 検証済みのクエリに新しい脅威インテリジェンスを組み込んで検出を調整し、侵害が進行中かどうかを確認します。 - 新しいソースまたは更新されたソースのデータに対してクエリを構築およびテストするためのプロアクティブな手順を実行します。 - [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) を使用して、アラートのない初期段階の攻撃や脅威を見つけます。 |
| **反応型** - アクティブな調査中にハンティング ツールを使用します。 | - [ [**Go hunt**](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-go-hunt) ] ボタンを使用してインシデントをすばやくピボットし、調査中に見つかった疑わしいエンティティを幅広く検索します。 - [脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics) を活用して新たな脅威を調査し、その潜在的な影響を評価すること。 - [高度なハンティングにおいて、プレリリースのMicrosoft Security Copilot機能を](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot)活用して脅威を調査したりクエリを生成したりする。 |
| **インシデント発生後** - 同様のインシデントの再発を防ぐため、対応範囲と知見を向上させます。 | - 成功したハンティング クエリを新しい [分析と検出ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/threat-detection)に変換するか、既存のクエリを絞り込みます。 - [完全な](https://learn.microsoft.com/ja-jp/azure/sentinel/restore) インシデント調査の一環として、履歴データを復元し [、大規模なデータセットを検索](https://learn.microsoft.com/ja-jp/azure/sentinel/search-jobs?tabs=defender-portal) して特殊なハンティングを行います。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/identity-security/coverage-maturity"} -->
## ID カバレッジと成熟度を表示する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity
- Service: defender-xdr
- Article date: 2026-09-16
- Summary: Microsoft Defenderの [カバレッジと成熟度] ページを使用して、ID 保護の状態をチェックし、環境のカバレッジ ギャップを埋める方法について説明します。

[Microsoft Defender**カバレッジと成熟度**] ページには、オンプレミス、クラウド、SaaS、パートナー環境で ID がどれだけ保護されているかが表示されます。

このページを使用すると、次のことができます。

- **保護状況を確認する**: ID 保護の適用範囲がどの程度完全かをすばやく大まかに把握し、時間の経過に伴う進捗を追跡できます。
- **保護のギャップを埋める**: どこに保護範囲が足りないのか、それにどう対処すべきかを見極めましょう。 タスクはセキュリティへの影響と労力によって優先されるため、最初に最も重要な修正に焦点を当てることができます。

注:

**カバレッジと成熟度** ページはお客様に段階的に展開されており、お使いの組織ではまだ利用できない場合があります。

### 前提条件

**Coverage and maturity** ページを利用するには、次のものが必要です。

- Microsoft Defender for Cloud AppsまたはMicrosoft Defender for Identity ライセンス。
- 少なくとも [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-reader) のアクセス許可を持つユーザー ロール。

### **カバレッジと成熟度ページに**アクセスする

**[カバレッジと満期日**] ページにアクセスするには、[Microsoft Defender ポータル](https://security.microsoft.com)にサインインし、[**ID] &gt; [カバレッジと満期日**] を選択します。

[Image: Microsoft Defender の [Coverage and maturity] ページを示すスクリーンショット。]

### 成熟度レベルを理解する

成熟度レベルは、ID 保護が全体的にどのように完了しているかを示します。 これは、接続、監視、セキュリティ保護されている ID 環境の量を反映します。 このレベルは、Defender が検出する ID ソースに基づいて環境に合わせて調整されるため、特定のカバレッジの状態が反映されます。

成熟度レベルは次のとおりです。

| 階層 | 説明 |
| --- | --- |
| **接続済み** | 少なくとも 1 つの環境を接続し、最初の可視性を得ましたが、保護は部分的です。 |
| **保護済み** | センサーと SaaS コネクタをデプロイしました。 主要な資産はカバーされていますが、一部のギャップが残っています。 |
| **強化済み** | ハイブリッド環境とマルチクラウド環境では、人間以外の ID を含め、幅広い範囲をカバーできます。 |
| **レジリエント** | すべての環境で、すべての ID タイプを完全にカバーしました。 |

#### 成熟度レベルの計算

成熟度レベルは、組織内で検出された ID ソースの合算カバレッジ スコアに基づく、0 ～ 100 のスコアに基づいて決まります。 環境内に存在しないソースは、計算に含まれません。 スコアが上がるにつれて、成熟度ティアは **接続済み** から **保護済み**、**強化済み** を経て **レジリエント** へと進みます。

### 主要なセットアップ作業をレビューしてカバレッジを向上させる

[ **トップ セットアップ タスク** ] セクションには、ページの上部に最大 5 枚のカードが表示され、カバレッジを向上させるために実行できる最も重要な操作が示されます。 各カードにはタスク名、ソースタイプ(Identity providerやSaaSなど)、および2つのランキングフィールド( **インパクト** (タスク完了によるセキュリティ上のメリット)と **推定作業** 量(完了に必要な作業量)が示されています。 タスクは、影響の大きい低作業項目が最初に表示されるようにランク付けされます。

1. オンプレミス センサーのデプロイ、Microsoft Entra ID コネクタ、アプリ ガバナンス
2. SaaS アプリ コネクタ
3. ID プロバイダー、PAM、IGA の統合

カードを選択して、ポータルのセットアップ ページに直接移動します。 タスクを完了すると、カードが削除され、次の優先度に置き換えられます。

既定では、環境内で検出されたコンポーネントのみが表示されます。 現在使用されていない他のサポートされている統合も表示するには、[レビュー] でフィルターを変更 **し、カバレッジ** のサイド パネルを改善します。 詳細については、カバレッジを見直して改善するを参照してください。

### ID カバレッジのソースを確認する

このページには、ID **プロバイダー**、**SaaS ID**、**オンプレミス ID**、**PAM & IGA ID** など、ID ソースごとに 1 つのカードが表示されます。 表示されるカードは、環境とライセンスによって異なります。

[Image: Microsoft Defender の「カバレッジと成熟度」ページのカバレッジソースセクションを示すスクリーンショット。]

各カードには、次の情報が表示されます。

- **アイデンティティ数**: 保護されたアイデンティティの数。 件数を選択すると、ID 情報のインベントリで表示できます。
- **カバレッジスコア**:このソースで完了したセットアップタスクの割合。
- **アクティブな接続:**検出された総数のうち接続されたソースの数(例:「接続中のアプリ12件/使用中のアプリ36件」)。
- **必要な対応**: 未解決のギャップの数。
- **カバレッジのレビューと改善**:この情報源の具体的なギャップを表示するには選択してください。

サーバーまたはアプリ コネクタに正常性の問題がある場合は、影響を受ける ID ソース カードに、[ **正常性の問題** ] ページにリンクする通知が表示されます。

#### ID プロバイダー カードを確認する

**ID プロバイダー** カードには、Microsoft Entra IDおよびその他の接続されている ID プロバイダーからの ID が表示されます。 Microsoft Entra IDを接続すると、リスク分析情報、サインイン イベントハンティング、環境間の ID のリンク、セキュリティに関する推奨事項が可能になります。

| アイテム | 説明 |
| --- | --- |
| 保護された人間の ID | 接続された ID プロバイダーによって保護される人間の ID。 |
| 保護された非人間 ID | 接続された ID プロバイダーによって保護される非人間 ID。 |
| 網羅率スコア | ID プロバイダーに対して完了したセットアップ タスクの割合。 |
| 必要なアクション | 未解決のギャップの数。 |

#### オンプレミス ID カードを確認する

**オンプレミス ID** カードには、オンプレミスの Active Directoryからの ID が表示されます。 センサーをデプロイすると、脅威の検出、セキュリティに関する推奨事項、自動攻撃の中断、AD ID の修復アクションが可能になります。

| アイテム | 説明 |
| --- | --- |
| 網羅率スコア | 検出されたセンサーのうちアクティブなセンサーの割合。 |
| アクティブ センサー | 総サーバー数のうち有効化されているセンサー。 |
| 必要なアクション | 未解決のギャップの数。 |

注:

**「カバレッジと成熟度**」ページには、MDIセンサーを持たないすべてのサーバーが一覧表示されます。 センサー バージョン 3 では、エンドポイントにDefenderが必要です。 サーバーで Defender for Endpoint が有効になっている場合は、**センサーのアクティブ化** ページ（**設定**&gt;**ID**&gt;**センサー**）からセンサー バージョン 3 をインストールできます。 サーバーに Defender for Endpoint がない場合は、[センサーのアクティブ化] ページには表示されません。 これらのサーバーの場合は、代わりに [センサー バージョン 2](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor) をデプロイします。

#### SaaS ID カードを確認する

**SaaS ID** カードには、接続された SaaS アプリケーションからの ID が表示されます。 SaaS アプリを接続すると、ユーザーの追跡、アクティビティハンティング、セキュリティに関する推奨事項、OAuth アプリの脅威検出が可能になります。

| アイテム | 説明 |
| --- | --- |
| 網羅率スコア | 検出されたアプリのうち、接続された SaaS アプリの割合。 |
| アクティブ なコネクタ | サポートされているアプリの合計のうち、接続されているアプリ。 |
| 必要なアクション | 未解決のギャップの数。 |

#### PAM と IGA の ID カードを確認する

**PAM および IGA ID** カードには、特権アクセス管理 (PAM) ソリューションと ID ガバナンスおよび管理 (IGA) ソリューションのパートナー統合が表示されます。 パートナーのギャップは、成熟度スコアにカウントされます。 それらを解決すると、スコアが増加します。

| アイテム | 説明 |
| --- | --- |
| 網羅率スコア | 検出されたソリューションのうち、接続された PAM および IGA ソリューションの割合。 |
| アクティブ なコネクタ | サポートされているソリューションの合計のうち、接続されたソリューション。 |
| 必要なアクション | 未解決のギャップの数。 |

### 対象範囲を見直して改善する

カバレッジ ソースの特定のセットアップ アクションを表示するには、[カードの **カバレッジを確認して改善** する] を選択します。 サイド パネルが開き、ソース名と次の情報が表示されます。

- そのソースの対象範囲を拡大する利点の概要。
- 接続数。 たとえば、ID プロバイダー、オンプレミス、PAM および IGA ソースの場合は **2/2** 、SaaS アプリの **場合は 6/21 のアクティブ コネクタ** などです。
- そのソースに対して利用可能なセットアップ操作の**カバレッジの進行状況**の一覧。
- 関連する設定ページを開くパネルの下部にある構成ボタン (たとえば、 **オンプレミス センサーの構成** や **クラウド アプリ コネクタの構成**)。

次のスクリーンショットは、ID プロバイダーのサイド パネルを例として示しています。

[Image: Microsoft Defender の Identity providers サイドパネルを示すスクリーンショット。]

**カバレッジの進行状況**の一覧には、次の列が含まれています。 アクションの横にあるチェックボックスをオンにして、完了をマークします。

| Column | 説明 |
| --- | --- |
| **操作名** | 特定のアプリ、センサー、パートナー ソリューションの接続などのセットアップ タスク。 |
| **検出済み** | アプリケーションや統合が環境で検出されるかどうか。 この列は、**オンプレミス ID** のサイド パネルでは使用できません。 |
| **影響** | アクションを完了した場合のセキュリティへの影響。 |
| **努力** | アクションを完了するために必要と見積もられる工数。 |

ほとんどのサイドパネルには **「観察のみのアプリケーション表示** 」トグル機能があります。 デフォルトでは、観察されたアプリケーションと統合のみが表示されます。 トグルをオフにすると、現在確認されていない他のサポートされているアプリケーションや統合も確認できます。

#### オンプレミス識別パネル

オンプレミス識別パネルでは、検出したサーバーのセンサーオンボーディングと移行進捗が示されています。

[Image: Microsoft Defender のオンプレミス ID サイドパネルを示すスクリーンショット。]

パネルには以下の指標が含まれています:

| メトリック | 説明 |
| --- | --- |
| **手動でオンボード済み** | センサーバージョン2を搭載したサーバー。 |
| **アクティブ化済み** | サーバーはワンクリックでセンサーバージョン3の起動準備ができています。 |
| **移行済み** | バージョン2で動作しているセンサーで、センサーバージョン3に移行できる場合。 |

**カバレッジ進捗**リストには、以下のアクション名を含めることができます:

| アクション名 | 説明 |
| --- | --- |
| **V3を有効化する** | サーバーはワンクリックでセンサーバージョン3の起動準備ができています。 |
| **手動でのオンボーディング** | アクティベーション対象外のサーバーはセンサーバージョン2でオンボーディングすべきです。 |
| **移行** | バージョン2で動作しているセンサーで、センサーバージョン3に移行できる場合。 |

#### SaaS ID パネル

SaaSアイデンティティパネルには、観察されたSaaSアプリケーションや接続可能な他のサポートされているSaaSアプリが表示されます。

[Image: Microsoft Defender の Sas IDs サイドパネルのスクリーンショットで、[観察済み]列と、[観察済みアプリケーションのみを表示する]トグルが表示されています。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/identity-security/identity-security-overview"} -->
## Microsoft Defender ID セキュリティの概要 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-overview
- Service: defender-xdr
- Article date: 2026-02-18
- Summary: Microsoft Defenderの統合 ID セキュリティ ソリューションを使用して、id ベースの脅威からorganizationを保護します。 環境全体の攻撃を検出、調査、対応します。

Microsoft Defender ID セキュリティは、デジタル ID を対象とする脅威を検出、調査、対応します。 ID はエンタープライズ侵害の主要な攻撃ベクトルであるため、ID セキュリティは最新のセキュリティ アーキテクチャの中核となる部分です。 Defender は ID アクティビティを監視し、動作を分析し、悪意のあるアクティビティを示す異常を検出します。 脅威が特定されると、アカウントの分離、認証制御の適用、自動修復のトリガーなどの迅速な対応アクションがサポートされます。

Defender は、ポスチャ管理、脅威検出、応答を 1 つのプラットフォームに導入する、統合された単一の ID セキュリティ ソリューションを通じて、organization全体の ID を保護します。 カバレッジには、オンプレミスの Active Directory、Microsoft Entra ID、SaaS アプリケーション、サポートされているサード パーティ ID プロバイダーなどのクラウド ID プロバイダーが含まれます。 サービス アカウント、サービス プリンシパル、OAuth アプリケーションなど、人間の ID と非人間 ID (NHI) の両方が保護されます。 これらの ID ソースを接続すると、エンドツーエンドの可視性が提供され、ID ベースの攻撃に対する以前の応答が可能になります。

### ID セキュリティ機能

Defender ID セキュリティは、高度なポスチャ管理と詳細な脅威調査の両方に対応する一連の機能を提供します。

#### すべての ID の種類に対する ID 保護

ID セキュリティは、アプリケーションや自動エージェントによって使用される ID を含め、Microsoft および Microsoft 以外のシステム全体で人間と非人間の ID を保護します。

- **非人間およびアプリケーション ID の保護**: サービス アカウント、サービス プリンシパル、OAuth アプリケーション、クラウド アプリ ID、エージェント ID を検出して保護します。
- **統合シグナル インジェスト**: Microsoft および Microsoft 以外のソースからの ID シグナルを統合 ID インベントリに取り込み、すべての ID の種類で一貫性のある可視性を提供します。
- **Microsoft 以外の ID と PAM の統合**: 外部 ID プロバイダーと特権アクセス管理 (PAM) ソリューションへの保護を拡張します。

#### ID の適用範囲と成熟度に関する分析情報

カバレッジと成熟度ページは、環境全体の ID 保護を評価および改善するのに役立ちます。

- **成熟度とカバレッジ スコアリング**: 進行状況を追跡し、改善をガイドするための単純なスコアとして ID 保護の成熟度を示します。
- **デプロイとカバレッジの分析情報**: 接続されている ID ソース、どの保護が有効になっているか、Active Directory、Entra ID、SaaS アプリケーション、非人間 ID、サード パーティ プロバイダー間のギャップが存在する場所を示します。
- **推奨されるアクション**: 最適な ID 保護を提供するために、ID ソース、Entra条件付きアクセス (CA) ポリシー、SaaS アプリケーション、および NHI 間のデプロイギャップと次のアクションを識別します。

#### 統合された調査と対応の機能

ID セキュリティは、ID ベースの脅威を検出して対応するための統合された機能を提供します。

- **統合 ID インベントリ**: 統合 ID インベントリは、オンプレミスの ACTIVE DIRECTORY、Entra ID、SaaS アプリケーション、およびサード パーティの ID プロバイダー間の ID アカウントとリレーションシップを統合します。

    - ユーザーと人間以外の ID を含むすべての ID の種類を 1 つのビューで表示します。
    - ポスチャ管理、脅威検出、および調査のためのコンテキストを提供します。
    - アナリストがインシデントやアラートから ID 関係、アクセス許可、アクティビティにピボットできるようにします。
- **脅威検出とハンティング**: ID 検出は Defender 全体で統合され、高度なハンティングで ID に焦点を当てたクエリを使用できます。
- **攻撃中断アクション**: 侵害されたアカウントを無効化し、セッションを失効させ、デバイスを隔離し、資格情報をリセットすることで、進行中の攻撃を封じ込めることができます。

#### ID リスクと条件付きアクセスに関する分析情報

Defender はMicrosoft Entraと統合して ID 保護を強化します。

- **ID リスク スコア**: Defender for Identity と Entra ID Protection からのシグナルを集計して、調査の優先順位を付け、自動適用を推進します。
- **条件付きアクセス カバレッジの分析情報**: 不足しているか弱い CA ポリシー カバレッジを識別し、オンボード中に推奨事項を提供します。
- **Security Copilot統合**: ID 分析情報はSecurity Copilotに流れ込み、より迅速なトリアージと調査をサポートします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/identity-security/identity-security-recommendations"} -->
## 統合 ID のセキュリティに関する推奨事項 (プレビュー) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-recommendations
- Service: defender-xdr
- Article date: 2026-03-17
- Summary: Active Directory、SaaS アプリ、Microsoft 以外の ID プロバイダーなど、Microsoft Defenderのセキュリティに関する推奨事項の対象となる ID ソースとアプリケーションについて説明します。

Microsoft Defenderは、ID ソース全体の構成の弱点を特定して修正するのに役立つセキュリティに関する推奨事項を提供します。 これらの推奨事項は、Active Directory、SaaS アプリケーション、および Microsoft 以外の ID プロバイダー (IdP) に対応しており、[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)と [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) に表示されます。

セキュリティに関する推奨事項は、次の 2 つの機能から得ます。

- **ID セキュリティ体制管理 (ISPM)**: Active Directory と Microsoft 以外の ID プロバイダーに関する推奨事項を提供します。 これらの推奨事項を表示して操作する方法については、「 [ID セキュリティ イニシアチブ (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-security-initiative)を参照してください。
- **SaaS セキュリティ体制管理 (SSPM)**: SaaS アプリケーション構成に関する推奨事項を提供します。 SSPM のしくみと推奨事項を有効にする方法については、「 [SaaS セキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/posture-overview)」を参照してください。

### サポートされている ID ソース

次のセクションでは、Microsoft Defenderで現在セキュリティに関する推奨事項がある ID ソースとアプリケーションの一覧を示します。

#### Active Directory

Microsoft Defender for Identityでは、オンプレミスの Active Directory環境のセキュリティに関する推奨事項が提供されます。 推奨事項の完全な一覧については、「 [セキュリティ体制の評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。

#### SaaS アプリケーション

Microsoft Defender for Cloud Appsでは、SSPM を介した SaaS アプリケーション構成のセキュリティに関する推奨事項が提供されます。 アプリの接続と推奨事項の有効化については、「 [SaaS セキュリティ体制の管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/posture-overview)」を参照してください。

セキュリティに関する推奨事項は、次の SaaS アプリケーションで使用できます。

- すべての Microsoft アプリ
- Atlassian
- Citrix ShareFile
- DocuSign
- Dropbox
- GitHub
- Google ワークスペース
- NetDocuments
- Salesforce
- ServiceNow
- Metaの職場
- Zendesk
- ズーム

#### Microsoft 以外の ID プロバイダー

セキュリティに関する推奨事項は、次の Microsoft 以外の ID プロバイダーで使用できます。

- Okta
- PingOne
- CyberArk (プレビュー)
- SailPoint (プレビュー)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/import-rbac-roles"} -->
## ロールをMicrosoft Defender統合ロールベースのアクセス制御 (RBAC) にインポートする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/import-rbac-roles
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルで、個々の Microsoft Defender RBAC モデルから統合 RBAC に既存のロールをインポートします。

### 個別の RBAC モデルから Microsoft Defender の統合 RBAC にロールをインポートする

Microsoft Defenderでサポートされている個々の製品の一部として保持されている既存のロール (Microsoft Defender for Endpointなど) を、Microsoft Defender統合 RBAC モデルにインポートできます。

ロールをインポートすると、Microsoft Defender統合 RBAC モデルでのアクセス許可とユーザー割り当てに関連して、完全なパリティを持つロールが移行され、維持されます。

注:

ロールが移行されたら、インポートされたロールを変更し、必要に応じてアクセス許可のレベルを変更できます。

次の手順では、Microsoft Defender統合 RBAC にロールをインポートする方法について説明します。

重要

このタスクを実行するには、Microsoft Entra IDのセキュリティ管理者以上であるか、Microsoft Defender統合 RBAC にすべての**承認**アクセス許可が割り当てられている必要があります。 権限の詳細については、「[Defender unified RBACの権限の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac#permissions-prerequisites)」をご覧ください。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、[ **アクセス許可**] を選択します。
3. [Microsoft Defender XDR] の [**ロール**] を選択して、[アクセス許可とロール] ページに移動します。
4. **ロールのインポート** を選択します。
5. ロールをインポートする製品を選択します。

    [Image: [ワークロードのインポート] ページのスクリーンショット]
6. [ **次へ** ] を選択して、インポートするロールを選択します。 すべてのロールを選択することも、一覧から特定のロールを選択することもできます。 ロール名を選択して、その特定のロールのアクセス許可と割り当てられたユーザーまたはグループを確認します。
7. インポートするロールを選択し、[ **次へ**] を選択します。

    注:

    インポートするロールが [**インポートの対象ではないロール**] リストに表示される場合は、Entra ID に存在しなくなったユーザーまたはユーザー グループの割り当てが含まれます。

    このロールを統合 RBAC Microsoft Defenderインポートするには、元の RBAC モデルのロールからユーザーまたはユーザー グループを削除します。 ロールを選択すると、そのロールにまだ存在するユーザーの一覧が表示され、削除するユーザーまたはグループが決定されます。
8. **[送信]** を選択します。
9. 確認 ページで、[**完了**] を選択します。

ロールをインポートした後、[Defenderの統一RBACロールを表示・編集](https://learn.microsoft.com/ja-jp/defender-xdr/edit-delete-rbac-roles)し、ワークロードを有効化できます。

新しい Defender 統合 RBAC モデルをアクティブ化して、Microsoft Defender ポータル内の新しいロールまたはインポートされたロールで構成されたアクセス許可と割り当ての適用を開始する必要があります。 詳細については、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

インポートされたロールは、作成したカスタム **ロールと共に [アクセス許可とロール]** の一覧に表示されます。 インポートされたすべてのロールは、説明で **[インポート済み** ] としてマークされます。 インポートされたロールを編集すると、 **インポート**済みとしてマークされなくなります。

注:

ロールは、必要に応じて頻繁にインポートできます。 インポートしたロールを編集した後は、その変更は元のRBACモデルのソースロールには影響しません。 インポートしたロールの変更はソースロールに影響しないため、必要に応じてインポートしたロールを削除し、元のRBACモデルから再インポートできます。 同じロールを 2 回インポートする場合は、重複するロールを作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/incident-queue"} -->
## Microsoft Defenderポータル(Legacy)でインシデントを優先順位付け - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue
- Service: defender-xdr
- Article date: 2025-10-26
- Summary: organizationのセキュリティ対応を向上させるために、Microsoft Defender ポータルでインシデントの優先順位付けとフィルター処理を行う方法について説明します。 インシデントを効果的に管理するための実用的な手順を見つけ出します。

注:

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースの体験については、[Microsoft Defenderポータルの「インシデントケースの優先順位](https://learn.microsoft.com/ja-jp/defender-xdr/prioritize-incident-cases)付け」をご覧ください。

Microsoft Defender ポータルは、関連付け分析を適用し、関連するアラートと、さまざまな製品からの自動調査をインシデントに集計します。 Microsoft SentinelとDefenderは、製品スイート全体にわたる統合プラットフォームでのエンドツーエンドの可視性を考えると、悪意のあるアクティビティとしてのみ識別できるアクティビティに対する一意のアラートもトリガーします。 このビューは、セキュリティ アナリストに広範な攻撃ストーリーを提供します。これにより、organization全体の複雑な脅威をより適切に理解し、対処するのに役立ちます。

重要

Microsoft Sentinelは、Microsoft Defender XDRまたは E5 ライセンスの有無にかかわらず、Microsoft Defender ポータルで一般公開されています。 詳細については、[Microsoft Defender ポータルの「Microsoft Sentinel」を](https://go.microsoft.com/fwlink/p/?linkid=2263690)参照してください。

**2027 年 3 月 31 日以降、**Microsoft SentinelはAzure portalでサポートされなくなり、Microsoft Defender ポータルでのみ使用できるようになります。

現在、Azure portalでMicrosoft Sentinelを使用している場合は、スムーズな移行を確保し、Microsoft Defender[によって提供される統合セキュリティ操作エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)を最大限に活用するために、今すぐ Defender ポータルへの移行の計画を開始することをお勧めします。 詳細については、「[Microsoft Sentinel環境を Defender ポータルに移行する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)」および「[すべてのMicrosoft Sentinelユーザー向けのMicrosoft Defender ポータルへの移行の計画](https://techcommunity.microsoft.com/blog/microsoft-security-blog/planning-your-move-to-microsoft-defender-portal-for-all-microsoft-sentinel-custo/4428613) (ブログ)」を参照してください。

### インシデント キュー

**[インシデント キュー**] には、デバイス、ユーザー、メールボックス、およびその他のリソース間で作成されたインシデントのキューが表示されます。 これにより、インシデントのトリアージ、情報に基づくサイバーセキュリティ対応の決定の優先順位付け、作成に役立ちます。

インシデント キューは、&gt;のクイック起動にある [インシデントとアラート  インシデント](https://go.microsoft.com/fwlink/p/?linkid=2077139) にあります。

[**最新のインシデントとアラート**] を選択して、受信したアラートの数と過去 24 時間以内に作成されたインシデントのタイムライングラフを切り替えます。

[Image: 24 時間インシデント グラフのスクリーンショット。]

インシデント キューには、セキュリティ チームが多数のインシデントを削減し、最も重要なインシデントに焦点を当てるのに役立つ Defender Queue Assistant が含まれています。 機械学習の優先順位付けアルゴリズムを使用して、キュー アシスタントは最も優先度の高いインシデントを表示し、優先順位付けの背後にある理由を説明し、インシデント キューを並べ替えてフィルター処理するための直感的なツールを提供します。 このアルゴリズムは、すべてのアラート、Microsoft ネイティブ アラート、カスタム検出、またはサード パーティ製シグナルに対して実行されます。 アルゴリズムは、実際の匿名化されたデータに対してトレーニングされ、優先順位スコアを計算するときに、特に次のデータ ポイントを考慮します。

- 攻撃中断シグナル
- 脅威の分析
- 重大度
- SnR
- MITRE の手法
- 資産の重要度
- アラートの種類とレアリティ
- ランサムウェアや国家国家攻撃などの高プロファイルの脅威。

インシデントには 0 から 100 までの優先度スコアが自動的に割り当てられ、100 が最も優先度が高くなります。 スコア範囲は、次のように色分けされます。

- 赤: 最優先事項 (スコア &gt; 85)
- オレンジ: 優先度が中程度 (15 から 85)
- 灰色: 優先度が低い (&lt;15)

[Image: Microsoft Defender ポータルの Incidents キューのスクリーンショット。]

インシデント名以外の任意の場所でインシデント行を選択して、インシデントに関する重要な情報を含む概要ウィンドウを表示します。 このウィンドウには、優先度評価、優先度スコアに影響を与える要因、インシデントの詳細、推奨されるアクション、および関連する脅威が含まれます。 ペインの上部にある上矢印と下矢印を使用して、インシデント キュー内の前または次のインシデントに移動します。 インシデントの調査の詳細については、「インシデントの [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。

[Image: Microsoft Defender ポータルでのインシデントの選択]

既定では、インシデント キューには、過去 1 週間に作成されたインシデントが表示されます。 キューの上にある [タイム セレクター] ドロップダウンを選択して、別の時間枠を選択します。

[Image: インシデント キューの時間セレクターのスクリーンショット。]

キュー **内のインシデントの合計数** は、タイム セレクターの横に表示されます。 インシデントの数は、使用中のフィルターによって異なります。 名前またはインシデント ID でインシデントを検索できます

[ **列のカスタマイズ** ] を選択して、キューに表示される列を選択します。 インシデント キューに表示する列をオンまたはオフにします。 列を上下にドラッグして、列の順序を調整します。

[Image: [インシデント] ページのフィルターおよび列コントロールのスクリーンショット。]

[ **エクスポート]** ボタンを使用すると、インシデント キュー内のフィルター処理されたデータを CSV ファイルにエクスポートできます。 CSV ファイルにエクスポートできるレコードの最大数は 10,000 です。

#### インシデント名

一目で見やすくするために、Microsoft Defenderは、影響を受けるエンドポイントの数、影響を受けるユーザー、検出ソース、カテゴリなどのアラート属性に基づいて、インシデント名を自動的に生成します。 この特定の名前付けにより、インシデントのスコープをすばやく理解できます。

たとえば、 *複数のソースによって報告された複数のエンドポイントに対するマルチステージ インシデント。*

Defender ポータルにMicrosoft Sentinelオンボードした場合、Microsoft Sentinelから発生したアラートやインシデントは、(オンボードの前後に作成されたかどうかに関係なく) 名前が変更される可能性があります。

[自動化ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/automate-incident-handling-with-automation-rules)をトリガーするための条件としてインシデント名を使用しないことをお勧めします。 インシデント名が条件であり、インシデント名が変更された場合、ルールはトリガーされません。

### フィルター

インシデント キューには複数のフィルターオプションも用意されています。このオプションを適用すると、環境内のすべての既存のインシデントを広範に実行したり、特定のシナリオや脅威に焦点を当てることを決定したりできます。 インシデント キューにフィルターを適用すると、すぐに注意が必要なインシデントを特定できます。

[Image: インシデント キュー フィルターの一覧。]

インシデント キューの上にある **[フィルター]** リストには、現在キューに適用されている現在のフィルターが表示されます。 [ **フィルターの追加]** を選択して、表示されるインシデントのセットを制限するためにさらにフィルターを適用します。

[Image: Microsoft Defender ポータルのインシデント キューの [フィルター] ウィンドウ。]

使用するフィルターを選択し、[ **追加**] を選択します。 選択したフィルターが、既存の適用されたフィルターと共に表示されます。 新しいフィルターを選択して、条件を指定します。 たとえば、"サービス/検出ソース" フィルターを選択した場合は、そのフィルターを選択して、一覧をフィルター処理するソースを選択します。

フィルターを削除する場合は、フィルターの一覧でフィルター名の **[X** ] を選択します。

次の表に、使用可能なフィルターの一覧を示します。

| フィルター名 | 説明/条件 |
| --- | --- |
| **状態** | [ **新規**]、[ **進行中]**、または **[解決済み] を選択します**。 |
| ** アラートの重大度インシデントの重大度** | アラートまたはインシデントの重大度は、資産に与える可能性がある影響を示します。 重大度が高いほど影響が大きくなり、通常は最も迅速な注意が必要です。 [ **高]**、[ **中]**、[ **低**]、または [ **情報]** を選択します。 |
| **インシデントの割り当て** | 割り当てられたユーザーまたはユーザーを選択します。 |
| **複数のサービス ソース** | フィルターが複数のサービス ソース用かどうかを指定します。 |
| **サービス/検出ソース** | 次の 1 つ以上のアラートを含むインシデントを指定します。- Microsoft Defender for Identity<br>- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）<br>- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）<br>- Microsoft Defender XDR<br>- Microsoft Defender for Office 365<br>- アプリ ガバナンス<br>- Microsoft Entra ID 保護<br>- Microsoft データ損失防止<br>- Microsoft Defender for Cloud<br>- Microsoft Sentinel<br>- Microsoft Purview インサイダー リスク管理これらのサービスの多くは、メニューで展開して、特定のサービス内の検出ソースの選択肢をさらに明らかにすることができます。 |
| **Tags** | 一覧から 1 つまたは複数のタグ名を選択します。 |
| **複数のカテゴリ** | フィルターが複数のカテゴリ用かどうかを指定します。 |
| **Categories** | カテゴリを選択して、表示される特定の戦術、手法、または攻撃コンポーネントに焦点を当てます。 |
| **Entities** | ユーザー、デバイス、メールボックス、アプリケーション名などの資産の名前を指定します。 |
| **機密ラベル** | データに適用された秘密度ラベルに基づいてインシデントをフィルター処理します。 一部の攻撃では、機密データや貴重なデータの流出に焦点を当てています。 特定の秘密度ラベルにフィルターを適用することで、機密情報が侵害される可能性があるかどうかを迅速に判断し、それらのインシデントへの対処に優先順位を付けることができます。 |
| **デバイス グループ** | [デバイス グループ](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/machine-groups)名を指定します。 |
| **OS プラットフォーム** | デバイス オペレーティング システムを指定します。 |
| **分類** | 関連するアラートの分類のセットを指定します。 |
| **自動調査の状態** | 自動調査の状態を指定します。 |
| **関連する脅威** | 名前付き脅威を指定します。 |
| **ポリシー/ポリシー ルール** | ポリシーまたはポリシー ルールに基づいてインシデントをフィルター処理します。 |
| **製品名** | 製品名に基づいてインシデントをフィルター処理します。 |
| **データ ストリーム** | 場所またはワークロードに基づいてインシデントをフィルター処理します。 |

注:

Microsoft Purview インサイダー リスク管理へのアクセスをプロビジョニングしている場合は、Microsoft Defender ポータルでインサイダー リスク管理アラートを表示および管理し、インサイダー リスク管理イベントを探すことができます。 詳細については、「[Microsoft Defender ポータルでインサイダー リスクの脅威を調査する](https://learn.microsoft.com/ja-jp/defender-xdr/irm-investigate-alerts-defender)」を参照してください。

既定のフィルターでは、すべてのアラートとインシデントが表示され、状態が **[新規** ] と **[進行中]** で、重大度が **[高**]、[ **中**]、または [ **低] になります**。

[保存されたフィルター クエリ] &gt; [フィルター セットの作成] を選択して、インシデント ページ内**にフィルター セットを作成**することもできます。 フィルター セットが作成されていない場合は、[ **保存]** を選択して作成します。

[Image: Microsoft Defender ポータルのインシデント キューの [フィルターの作成] オプションが設定されます。]

注:

Microsoft Defender XDR のお客様は、[Microsoft Defender for IoT と Microsoft Defender for Endpoint のデバイス検出統合](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#device-discovery-integration)により、侵害されたデバイスが企業ネットワークに接続された運用テクノロジ (OT) デバイスと通信したアラートを含むインシデントをフィルターできるようになりました。 これらのインシデントをフィルター処理するには、サービス/検出ソースで **[任意**] を選択し、[製品名] で **[IoT のMicrosoft Defender**] を選択するか、[Defender ポータルの 「Microsoft Defender for IoT のインシデントとアラートを調査](https://learn.microsoft.com/ja-jp/defender-for-iot/investigate-threats/)する」を参照してください。 デバイス グループを使用して、サイト固有のアラートをフィルター処理することもできます。 Defender for IoT の前提条件の詳細については、「[Microsoft Defender XDRでのエンタープライズ IoT 監視の概要](https://learn.microsoft.com/ja-jp/azure/defender-for-iot/organizations/eiot-defender-for-endpoint/)」を参照してください。

#### カスタム フィルターを URL として保存する

インシデント キューで便利なフィルターを構成したら、ブラウザー タブの URL をブックマークするか、Web ページ、Word ドキュメント、または任意の場所にリンクとして保存できます。 ブックマークを使用すると、次のようなインシデント キューのキー ビューにシングル クリックでアクセスできます。

- 新しいインシデント
- 重大度の高いインシデント
- 割り当てられていないインシデント
- 重大度が高く、割り当てられていないインシデント
- 自分に割り当てられたインシデント
- 自分とMicrosoft Defender for Endpointに割り当てられたインシデント
- 特定のタグまたはタグを持つインシデント
- 特定の脅威カテゴリを持つインシデント
- 特定の脅威が関連付けられたインシデント
- 特定のアクターを含むインシデント

便利なフィルター ビューの一覧を URL としてコンパイルして保存したら、それを使用して、キュー内のインシデントをすばやく処理して優先順位を付け、後続の割り当てと分析のために [それらを管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents) します。

### Search

インシデントの一覧の上にある [ **名前または ID の検索** ] ボックスから、さまざまな方法でインシデントを検索して、探しているものをすばやく見つけることができます。

#### インシデント名または ID で検索する

インシデント ID またはインシデント名を入力して、インシデントを直接検索します。 検索結果の一覧からインシデントを選択すると、Microsoft Defender ポータルにインシデントのプロパティが表示された新しいタブが開き、そこから[調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)を開始できます。

#### 影響を受けた資産で検索する

ユーザー、デバイス、メールボックス、アプリケーション名、クラウド リソースなどの資産に名前を付け、その資産に関連するすべてのインシデントを見つけることができます。

### 時間範囲を指定する

デフォルトの事件リストは、直近1週間に発生したものです。 予定表アイコンの横にあるドロップダウン ボックスから、次のように選択して、新しい時間範囲を指定できます。

- 1 日
- 3 日間
- 1 週間
- 30 日間
- 6 か月
- 日付と時刻の両方を指定できるカスタム範囲
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/incidents-overview"} -->
## Microsoft Defender ポータルでのインシデントとアラート - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview
- Service: defender-xdr
- Article date: 2026-11-26
- Summary: Microsoft Defender ポータルでのインシデントとアラートの概要とそれらの違い。

Microsoft Defender ポータルには、セキュリティの脅威に対する露出を減らし、組織のセキュリティ体制を改善し、セキュリティ上の脅威を検出し、侵害に対する調査と対応を行う、統合されたセキュリティ サービスのセットがまとめられます。 これらのサービスは、ポータルに表示されるシグナルを収集して生成します。 信号の 2 つの主な種類は次のとおりです。

**アラート**: さまざまな脅威検知活動から得られるシグナル。 これらのシグナルは、環境内で悪意のあるイベントまたは疑わしいイベントが発生したことを示します。

**インシデント**:関連するアラートのコレクションを収め、攻撃の全貌を伝えるコンテナ。 1 つのインシデントのアラートは、Microsoft のすべてのセキュリティとコンプライアンス ソリューションからだけでなく、Microsoft SentinelとクラウドのMicrosoft Defenderを通じて収集された膨大な数の外部ソリューションから発生する可能性があります。

注

インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨される経験については、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。

### 相関関係と調査のためのインシデント

個々のアラートが注意を引く脅威を調査して軽減できますが、これらの脅威は、より広範で複雑な攻撃ストーリーについて何も伝えない分離された発生です。 1 つの攻撃ストーリーに一緒に属するアラートのグループを検索、調査、調査、関連付けることができますが、多くの時間、労力、エネルギーがかかります。

代わりに、Microsoft Defender ポータルの相関エンジンとアルゴリズムは、関連するアラートを自動的に集計して関連付け、これらの大規模な攻撃ストーリーを表すインシデントを形成します。 Defender は、AI を使用してテレメトリ ソースを継続的に監視し、既に開いているインシデントにさらに証拠を追加して、複数のシグナルを同じ攻撃ストーリーに属していると識別します。 インシデントには、相互に関連していると見なされるすべてのアラートと全体的な攻撃ストーリーが含まれており、さまざまな形式でストーリーを提示します。

- アラートのタイムラインと、アラートの基になっている生のイベント
- 使用された戦術の一覧
- 関連するすべての影響を受けたユーザー、デバイス、およびその他のリソースの一覧
- ストーリー内のすべてのプレイヤーが対話する方法の視覚的表現
- Defender が開始して完了した自動調査および応答プロセスのログ
- 攻撃ストーリーをサポートする証拠のコレクション: 悪意のあるアクターのユーザー アカウントとデバイスの情報とアドレス、悪意のあるファイルとプロセス、関連する脅威インテリジェンスなど
- 攻撃ストーリーのテキストの概要

インシデントには、調査と脅威対応を管理および文書化するためのフレームワークも用意されています。 推奨される経験については、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。 レガシーインシデント体験については、「[Microsoft Defenderのインシデント管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents)」をご覧ください。

### アラート ソースと脅威検出

Microsoft Defender ポータルのアラートは、多くのソースから取得されます。 これらのソースには、Microsoft Defenderの一部である多くのサービスと、Microsoft Defender ポータルとの統合の程度が異なるその他のサービスが含まれます。

たとえば、Microsoft SentinelがMicrosoft Defender ポータルに[オンボードされている](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)場合、Defender ポータルの関連付けエンジンは、Microsoft Sentinelによって取り込まれるすべての生データにアクセスできます。これは Defender の**高度なハンティング** テーブルにあります。

- Defender ポータルを使用している Microsoft Sentinel のお客様、または Azure ポータルで [Microsoft Sentinel Defender XDR data connector](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender) を使用しているお客様は、ランサムウェア キャンペーンや詐欺活動など、国家支援型アクターによる活動を強調表示する Microsoft Threat Intelligence アラートのメリットも得られます。 E5 ライセンスまたはMicrosoft Sentinelをお持ちでないお客様の場合、これらのアラートはMicrosoft 365 管理 センター (MAC) でのみ使用できます。 これらの Nation-State Notification (NSN) アラートへのアクセスを制御するには、[Microsoft Defender の統合ロールベース アクセス制御 (RBAC) のロール割り当て](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#control-access-to-microsoft-threat-intelligence-alerts)で **Microsoft Threat Intelligence** データ ソースを設定します。
- Microsoft Defender XDR自体もアラートを作成します。 Defender XDR独自の相関機能により、デジタル資産内のすべての Microsoft 以外のソリューションに対して、データ分析と脅威検出の別のレイヤーが提供されます。 これらの検出により、Microsoft Sentinelの分析ルールによって既に提供されているアラートに加えて、Defender XDRアラートが生成されます。

これらの各ソース内には、各メカニズムで定義されているルールに基づいてアラートを生成する 1 つ以上の脅威検出メカニズムがあります。 たとえば、Microsoft Sentinelには、それぞれ独自のルールを持つ、異なる種類のアラートを生成する少なくとも 4 つの異なるエンジンがあります。

### 調査と対応のためのツールと方法

Microsoft Defender ポータルには、インシデントのトリアージ、調査、解決を自動化または支援するためのツールと方法が含まれています。 これらのツールを次の表に示します。

| ツール/メソッド | 説明 |
| --- | --- |
| ** インシデント事例[を管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)・[調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)する** | 重大度に応じてインシデントケースを優先順位付けし、それに伴う脅威を理解し対応するために調査を行いましょう。 レガシーインシデント体験については、「 [インシデント管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents) 」および [「インシデント調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」をご覧ください。 |
| **[インシデント ケースのタスクの管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-tasks)** | Microsoft Defenderポータルのタスクを使って、オペレーションチーム全体で協力してインシデントケースを調査・解決しましょう。 インシデントケースをタスクで管理することで、インシデント対応の効率が向上し、調査結果に対する説明責任が確保されます。 レガシーインシデント体験については、「 [インシデントワークフローを処理するためにタスクを使う](https://learn.microsoft.com/ja-jp/defender-xdr/split-incidents-into-tasks)」をご覧ください。 |
| **[アラートを自動的に調査し解決する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)** | これを有効にした場合、Microsoft Defenderは、自動化と人工知能を使用して、Microsoft 365およびEntra IDソースからのアラートを自動的に調査して解決できます。 |
| **[自動攻撃阻止アクションを構成する](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)** | Microsoft Defender XDR と Microsoft Sentinel から収集された信頼性の高いシグナルを使用して、マシン スピードで進行中の攻撃を自動的に阻止し、脅威を封じ込めて影響を限定します。 |
| **[Microsoft Sentinel の自動化ルールを構成する](https://learn.microsoft.com/ja-jp/azure/sentinel/automate-incident-handling-with-automation-rules)** | 自動化ルールを使用して、ソースに関係なく、インシデントのトリアージ、割り当て、管理を自動化します。 コンテンツに基づいてインシデントにタグを適用するルールを構成し、ノイズの多い (誤検知) インシデントを抑制し、適切な条件を満たす解決済みインシデントを閉じ、理由を指定してコメントを追加することで、チームの効率をさらに向上させます。 |
| **[高度なハンティングを使用してプロアクティブに調査する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)** | Kusto 照会言語 (KQL) を使用して、Defender ポータルで収集されたログに対してクエリを実行して、ネットワーク内のイベントを事前に検査します。 高度なハンティングでは、クエリ ビルダーの利便性を求めるユーザー向けのガイド付きモードがサポートされています。 |
| **[Microsoft Security Copilot を使用して AI を活用する](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)** | AI を追加して、複雑で時間のかかる毎日のワークフローでアナリストをサポートします。 たとえば、Microsoft Security Copilotは、明確に説明された攻撃ストーリー、ステップ バイ ステップのアクション可能な修復ガイダンス、インシデント アクティビティの概要レポート、自然言語の KQL ハンティング、エキスパート コード分析を提供することで、エンドツーエンドのインシデント調査と対応に役立ちます。すべてのソースからのデータ全体で SOC 効率を最適化します。 この機能は、ユーザーとエンティティの動作分析、異常検出、多段階の脅威検出などの分野で、統合プラットフォームにMicrosoft Sentinel他の AI ベースの機能に加えて機能します。 |

ヒント

**Defender Boxed** は、過去6か月間または1年間における組織のセキュリティ上の成功、改善、対応状況を紹介するカード シリーズで、毎年1月と7月の期間限定で表示されます。 [Defender Boxed](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#defender-boxed) のハイライトを共有する方法について説明します。

### 関連項目

- [Microsoft Defender ポータルでインシデントケースを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)
- [Microsoft Defender でのアラート、インシデント、および相関](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation).
- [Microsoft Defender (レガシー) でインシデントを管理します](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops"} -->
## Microsoft Defender XDRをセキュリティ操作に統合する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops
- Service: defender-xdr
- Article date: 2021-07-15
- Summary: Microsoft Defender XDRをセキュリティ操作に統合するための基本。

**適用対象:**

- Microsoft Defender XDR

最新の Security Operations Center (SOC) は、セキュリティが組み込まれるように、デプロイ プロセスの前にセキュリティ プロセスを移動するという脅威防御戦略を採用する、インテリジェンス主導のアダプティブ organizationです。 つまり、分離されたテクノロジとプロセスを単一のセキュリティ アナリストに割り当てた従来の割り当てでは、複数のソースからのデータの膨大な増加はサポートされなくなりました。 セキュリティ アナリストやエンジニアは、より包括的なアプローチを取り、さまざまなプラットフォームや規範間で共有された分析情報を使用して効果的なアクションを実行するように求められます。

このため、Microsoft Defender XDR プラットフォームのデプロイと実装では、Microsoft Defender XDR サービス自体の日常的な運用とライフサイクル管理を最適化するために、SOC チームと慎重に計画する必要があります。 このコンテンツでは、最新のセキュリティ運用の基礎となる新規または既存のユーザー、プロセス、テクノロジとMicrosoft Defender XDRを運用化して統合する方法について、いくつかの概念について説明します。

Microsoft Defender XDRにまだ詳しくない場合は、次の記事を参照してください。

- [Microsoft Defender XDRの概要](https://learn.microsoft.com/ja-jp/defender-xdr/get-started)
- [Microsoft Defender XDRを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)

organizationが既にMicrosoft Defender XDRのいくつかの側面を実装している場合、これらの記事は、既存のアーキテクチャとプロセスを肯定または改善するのに役立ちます。

注:

Microsoft のパートナーである Protiviti は、この記事のために情報や重要なフィードバックを提供してくれました。

### 対象となる読者

このコンテンツは、次の目的で設計されています。

- DevOps とセキュリティ運用 (SecOps) チーム
- セキュリティ エンジニアリング チーム
- IT チーム
- CISO と CTO の方々
- 赤、青、紫のチーム
- CSIRT & フォレンジック チーム
- Microsoft 365 管理者
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-plan"} -->
## 手順 1. Microsoft Defender XDR操作の準備を計画する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-plan
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender XDRをセキュリティ操作に統合するときのMicrosoft Defender XDR操作の準備の計画の基本。

**適用対象:**

- Microsoft Defender XDR

セキュリティ操作の現在の成熟度に関係なく、セキュリティ オペレーション センター (SOC) に合わせることが重要です。 すべてのorganizationに適合する単一のモデルはありませんが、他のモデルよりも一般的な特定の側面があります。

以降のセクションでは、SOC のコア機能について説明します。

### 最新の脅威に対する状況認識を提供する

SOCチームは、新たな脅威や新規に発生する脅威に備えてそれらを探索し、組織と連携して対策と対応策を策定します。 SOC チームには、最新の攻撃方法と手法で高度なトレーニングを受け、脅威アクターを理解する担当者が必要です。 [サイバー キル チェーン](https://www.microsoft.com/security/blog/2016/11/28/disrupting-the-kill-chain/)や [MITRE ATT&CK フレームワーク](https://attack.mitre.org/)などの共有脅威インテリジェンスとフレームワークは、脅威アナリストや脅威ハンターのスタッフを支援できます。

### サイバー インシデントとイベントに対する第 1、第 2、および可能性のある第 3 レベルの対応を提供する

SOC は、セキュリティ イベントとインシデントに対する防御の最前線です。 イベント、脅威、攻撃、ポリシー違反、または監査所見によってアラートや対応要請がトリガーされると、SOC チームはそれを評価し、トリアージして封じ込めるか、調査のためにエスカレーションします。 したがって、SOC ファースト ライン レスポンダーは、セキュリティ イベントとインジケーターに関する広範な技術的知識を持っている必要があります。

### organizationのセキュリティ ソースの監視とログ記録を一元化する

通常、SOCチームの中核的な役割は、すべてのセキュリティ機器が正しく動作し、監視されていることを確認することです。 これらのデバイスにはファイアウォール、侵入防止システム、データ損失防止システム、脆弱性管理システム、アイデンティティシステムが含まれます。 SOCチームは、アイデンティティ、DevOps、クラウド、アプリケーション、データサイエンス、その他のビジネスチームなど、より広範なネットワーク運用チームと連携しています。 彼らは協力して、セキュリティ情報分析を中央集権化し、安全に管理しています。 SOCチームはまた、使用可能で読みやすい形式のログも管理しています。 この作業には、異なるデータフォーマットの解析や正規化が含まれます。

### Red、Blue、Purple の各チームの運用準備を確立する

すべての SOC チームは、サイバー インシデントに対応するための準備をテストする必要があります。 テストは、テーブルトップなどのトレーニング演習や、IT、セキュリティ、ビジネス レベルのさまざまな個人との練習実行を通じて行うことができます。 個々のトレーニング 演習チームは、代表的な役割に基づいて作成されます。 各チームは、防御者 (ブルー チーム)、攻撃者 (レッド チーム)、オブザーバー (パープル チーム) という特定の役割を果たします。 パープルチームは、演習中に発見された長所と短所を見直すことで、青と赤の両方のチームの方法を改善することを目指しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-readiness"} -->
## 手順 2. ゼロ トラスト Framework を使用して SOC 統合の準備状況評価を実行する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-readiness
- Service: defender-xdr
- Article date: 2026-06-15
- Summary: Microsoft Defender XDRをセキュリティ操作に統合するときに、ゼロ トラスト Framework を使用して SOC 統合準備評価を実行する際の基本。

**適用対象:**

- Microsoft Defender XDR

Microsoft Defender XDR導入に備えるために、組織は[ゼロ トラストアプローチ](https://learn.microsoft.com/ja-jp/security/zero-trust/)を使用して準備状況を評価する必要があります。 導入は、最新の業界をリードするプラクティスを使用してMicrosoft Defender XDRをデプロイするために必要な要件を判断し、環境に対するMicrosoft Defender XDRの機能を評価するのに役立ちます。

ゼロ トラストアプローチは、保護の強力な基盤に基づいており、ID、エンドポイント (デバイス)、データ、アプリ、インフラストラクチャ、ネットワークなどの主要な領域が含まれます。 準備評価チームは、Microsoft Defender XDRを有効にするための基本的な要件がまだ満たされていない領域と、修復が必要な領域を決定します。

次の一覧では、SOC が SOC 内のプロセスを完全に最適化するために修復する必要があるいくつかの例を示します。

- **ID 管理:** 従来型のオンプレミス Active Directory Domain Services (AD DS) ドメイン、MFA の計画がない、特権アカウントの一覧がない、など。
- **エンドポイント (デバイス):** 多数のレガシ オペレーティング システム、制限されたデバイス インベントリなど。
- **データとアプリ:** データ ガバナンス標準がない、または統合されないカスタム アプリのインベントリがない。
- **インフラストラクチャ：** 承認されていない SaaS ライセンスの数が多く、コンテナー のセキュリティなどはありません。
- **ネットワーク：** 低帯域幅、フラット ネットワーク、ワイヤレス セキュリティの問題などによるパフォーマンスの問題。

[Microsoft Defender XDRをオンに](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)して、構成要件のベースライン セットをキャプチャする場合のガイダンスを使用します。 ベースライン構成要件をキャプチャすると、SOC チームがユース ケースを効果的に開発するために実行する必要がある修復アクティビティを決定するのに役立ちます。

次の手順については、「[サービスの SOC カタログとのMicrosoft Defender XDR統合の計画](https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-services)」および「[SOC でのMicrosoft Defender XDRインシデント対応の使用」を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-use-cases)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-roles"} -->
## 手順 4. Microsoft Defender XDR の役割、責任、監督を定義する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-roles
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: セキュリティ運用統合の一環として、Microsoft Defender XDRライセンス、構成、管理に関する所有権、アカウンタビリティ、SOC チームの監視を確立します。

**適用対象:**

- Microsoft Defender XDR

この記事では、Security Operations Center (SOC) チームの役割と責任をMicrosoft Defender XDRタスクにマップして、サービスを既存のセキュリティ運用構造に統合できるようにします。

組織では、運用ロールを定義する前の最初のタスクとして、Microsoft Defender XDR のライセンス、構成、および管理に関する責任の所在と説明責任を明確にする必要があります。 通常、ライセンスの所有権、サブスクリプションのコスト、Microsoft 365および Enterprise Security + Mobility (EMS) サービス (Microsoft Defender XDRを含む可能性があります) の管理は、SOC チームの外部に含まれます。 SOC チームは、これらの個人と協力して、Microsoft Defender XDRの適切な監督を確保する必要があります。

多くの最新の SOC では、スキルセットと機能に基づいてチーム メンバーがカテゴリに割り当てられます。 例:

- 脅威と分析機能のライフサイクル管理に関連するタスクに割り当てられた脅威インテリジェンス チーム。
- ログ、アラート、イベント、監視機能の管理を担当する SOC アナリストで構成される監視チーム。
- セキュリティ デバイスの設計と最適化に割り当てられたエンジニアリング & 運用チーム。

Microsoft Defender XDRのSOCチームの役割と責任は、自然に脅威インテリジェンス、モニタリング、エンジニアリング&オペレーションチームに統合されます。

次の表は、各 SOC チームの役割と責任、およびそれらの役割がMicrosoft Defender XDRとどのように統合されているかを示しています。

| SOC チーム | 役割と責任 | Microsoft Defender XDR タスク |
| --- | --- | --- |
| SOC の監視 | - SOC ガバナンスを実行します<br>- 毎日、毎週、毎月のプロセスを確立する<br>- トレーニングと認識を提供します<br>- スタッフを雇用し、ピア グループや会議に参加する<br>- 青、赤、紫のチーム演習を実施 | - Microsoft Defender ポータルのアクセス制御<br>- 機能/URL とライセンス更新プログラムの登録を維持します<br>- IT、法律、コンプライアンス、プライバシーの利害関係者とのコミュニケーションを維持する<br>- 新しい Microsoft 365 または Microsoft Azure イニシアチブの変更管理会議に参加する |
| 脅威インテリジェンス & アナリティクス | - 脅威 Intel フィード管理<br>- ウイルスとマルウェアの属性<br>- 脅威のモデリング & 脅威イベントの分類<br>- 内部脅威の属性開発<br>- Threat Intel と Risk Management プログラムの統合<br>- 人事、法務、IT、およびセキュリティ チーム全体でデータ 分析情報をデータ サイエンス、BI、分析と統合する | - Microsoft Defender for Identity の脅威モデリングを維持する<br>- Microsoft Defender for Office 365 の脅威モデリングを維持する<br>- Microsoft Defender for Endpoint の脅威モデリングを維持する |
| 監視 | - 階層 1、2、3 アナリスト<br>- ログ ソースのメンテナンスとエンジニアリング<br>- データ ソースの取り込み<br>- SIEM 解析、アラート、相関関係、最適化<br>- イベントとアラートの生成<br>- イベントとアラートの分析<br>- イベントとアラートのレポート<br>- チケットシステムメンテナンス | 用途: <br>- セキュリティ/コンプライアンス センター<br>- Microsoft Defender ポータル |
| エンジニアリング & SecOps | - アプリ、システム、エンドポイントの脆弱性管理<br>- XDR/SOAR オートメーション<br>- コンプライアンス テスト<br>- フィッシングと DLP エンジニアリング<br>- エンジニアリング<br>- 座標変更コントロール<br>- Runbook の更新を調整する<br>- 侵入テスト | - Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）<br>- Defender for Endpoint（ディフェンダー フォー エンドポイント）<br>- アイデンティティ ディフェンダー |
| コンピューター セキュリティ インシデント対応チーム (CSIRT) | - サイバー インシデントの調査と対応<br>- フォレンジックを実行します<br>- **多くの場合、SOC から分離される場合があります** | Microsoft Defender XDR のインシデント対応プレイブックを共同で作成および保守する |
|  |  |  |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-services"} -->
## 手順 3. サービスの SOC カタログとのMicrosoft Defender XDR統合を計画する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-services
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: サービスの SOC カタログを評価し、Microsoft Defender XDR コンポーネントが脅威インテリジェンス、インシデント対応、エンドポイント検出などのサービス領域にどのようにマップされるかを学習します。

**適用対象:**

- Microsoft Defender XDR

### SOC サービスとMicrosoft Defender XDR コンポーネント

このセクションでは、一般的な SOC サービス領域の一覧を示し、それらの機能にマップされるMicrosoft Defender XDRコンポーネントについて説明します。これにより、チームは統合を計画し、責任を割り当てることができます。

確立された Security Operations Center (SOC) には、次のようなサービスのカタログが必要です。

- 侵入 & マルウェア分析
- 帰属 & リバースエンジニアリング
- 脅威インテリジェンス
- Analytics
- ハンティング調査
- フォレンジクス
- インシデント対応
- コンピューター セキュリティ インシデント対応チーム (CSIRT) (SOC から分離される可能性があります)
- コンプライアンス テスト
- インサイダー脅威 & 不正行為の監視
- セキュリティ インシデント & イベント監視
- 脆弱性スキャン
- 拡張検出と応答 (XDR)/セキュリティ オーケストレーション、自動化、応答 (SOAR)
- フィッシング詐欺
- データ損失防止
- ブランドの監視

Microsoft Defender XDRのコンポーネントは次のとおりです。

- **Microsoft Defender for Identity** (旧称Azure 高度な脅威保護 (Azure ATP とも呼ばれます) は、Active Directory Domain Servicesを使用するクラウドベースのセキュリティ ソリューションです。(AD DS) は、高度な脅威、侵害された ID、組織に向けられた悪意のあるインサイダー アクションを特定、検出、調査するためのシグナルです。
- **Microsoft Defender for Endpoint**は、リスクベースの脆弱性管理と評価、攻撃面の縮小、行動ベースとクラウドベースの次世代保護、エンドポイント検出と対応 (EDR)、自動調査と修復、管理されたハンティング サービス、豊富な API、統合セキュリティ管理を含むデバイス向けの包括的なクラウド提供エンドポイント セキュリティ ソリューションです。
- **Office 365のMicrosoft Defender**は、堅牢なゼロデイ保護を提供することで、未知のマルウェアやウイルスから組織を保護するのに役立つクラウドベースの電子メール フィルタリング サービスであり、有害なリンクから組織をリアルタイムで保護する機能が含まれています。 また、調査と脅威ハンティング、対応と修復、セキュリティ意識向上とトレーニング、ならびにセキュアな態勢を維持するための幅広い機能も提供します。
- **Microsoft Defender for Cloud Apps**は、ログ収集、API コネクタ、リバース プロキシなど、さまざまなデプロイ モードをサポートするクラウド アクセス セキュリティ ブローカー (CASB) です。 豊富な可視性、データ移動の制御、高度な分析を提供し、すべての Microsoft およびサード パーティのクラウド サービス全体のサイバー脅威を特定して対処します。

Microsoft Defender XDRコンポーネントとテクノロジはさまざまな機能にまたがるため、SOC チームは、Microsoft Defender XDRの各コンポーネントを管理し、サービス機能に合わせて調整するのに最適な役割と責任を決定する必要があります。

Microsoft Defender XDRの機能を統合するには、サービスの SOC カタログを調整する必要があります。 Microsoft Defender XDRの機能の詳細については、次の記事を参照してください。

- [Microsoft Defender for Endpoint とは](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Identity とは?](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)
- [Defender for Office 365 とは](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)
- [Microsoft Defender for Cloud Apps とは](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-tasks"} -->
## 手順 6. SOC メンテナンス タスクを特定する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-tasks
- Service: defender-xdr
- Article date: 2026-06-15
- Summary: Microsoft Defender XDRをセキュリティ操作に統合するときに、SOC メンテナンス タスクを特定します。

**適用対象:**

- Microsoft Defender XDR

### MICROSOFT DEFENDER XDRの SOC を維持する

Microsoft Defender XDRの SOC を維持するために必要な定期的または必要なタスクを次に示します。 次の表は、各定期的なアクティビティ、その推奨される周期、および通常は担当するチームの概要を示しています。 これらのタスクを使用して、セキュリティ オペレーション センターがMicrosoft Defender XDR機能に準拠していることを確認します。

| アクティビティ | 説明 | 頻度 | チームが割り当てられている |
| --- | --- | --- | --- |
| SOC Teams とのサービス管理コラボレーション | 資産追跡（CMDB）、アプリケーション ライセンス管理（新規 SaaS ライセンス）、デバイス購入（アップグレードやデバイス展開の更新）、および Microsoft Defender XDR 製品の展開に影響を及ぼす可能性のあるその他の Microsoft 365 テナント全体の変更（Intune、Microsoft 365 など）といった周辺サービスの管理業務。 | 週単位と必要に応じて | エンジニアリング & SecOps |
| フィッシング対策とデータ損失防止キャンペーンを更新する | HR、法務、トレーニングなどの関連部門を含む組織全体で、SOC のユースケースと得られた知見を取り入れます。 | 月単位と必要に応じて | SOC の監視 |
| 必要に応じて自動化スクリプトとサービスをデプロイする | 承認された Microsoft サイトから自動化スクリプトと構成ファイルをダウンロードしてテストし、Microsoft Defender XDR操作を改善します。 | 週単位と必要に応じて | エンジニアリングとセキュリティ運用 |
| ポータルまたはライセンス管理 | Microsoft の更新プログラムと新機能に基づいて、Microsoft Defender ポータルまたはライセンスのニーズに関するお知らせとMicrosoft メッセージング センターを確認します。 | 毎週 | SOC の監視 |
| SOC エスカレーション チケットを更新する | すべての SOC チームは、割り当てられたエスカレーション チケット (Sentinel、ServiceNow チケットなど) を更新します。 | 毎日 | すべての SOC チーム |
| Microsoft Defender 脆弱性の管理 (MDVM) 修復アクティビティを追跡する | MDVM Secure Score 修復アクティビティを生成し、イントラネット ポータルを介して資産所有者に報告します。 | 毎日 | 監視 |
| セキュリティ スコア レポートを生成する | 監視チームは、セキュリティ スコアの向上を追跡して報告します。 | 週次 SOC | 監視 |
| IR テーブル トップ演習を実行する | テーブルトップ演習で SOC チームプレイブックをテストします。 | 必要に応じて | すべての SOC チーム |

これらのタスクを現在の SOC プロセスに統合します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrate-microsoft-365-defender-secops-use-cases"} -->
## 手順 5. ユース ケースの開発とテスト - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrate-microsoft-365-defender-secops-use-cases
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: フィッシング対策や脆弱性管理のシナリオなど、Microsoft Defender XDR展開の SOC ユース ケースを定義、優先順位付け、テストする方法について説明します。

**適用対象:**

- Microsoft Defender XDR

Security Operations Center (SOC) にMicrosoft Defender XDRをデプロイするための推奨される方法は、SOC チームの現在のツール、プロセス、スキル セットのセットによって異なります。 プラットフォーム間でのサイバー衛生の維持は、数百のセキュリティ ソースではないにしても数十からの膨大なデータが存在するため、困難になる可能性があります。

セキュリティ ツールは相互に関連しています。 セキュリティ テクノロジで 1 つの機能をオンにしたり、プロセスを変更したりすると、別の機能が壊れる可能性があります。 このため、Microsoft では、SOC チームがユース ケースを定義して優先順位を付ける方法を正式化することをお勧めします。 ユース ケースは、さまざまなチーム間で SOC 操作の要件とテスト プロセスを定義するのに役立ちます。 形式化されたユースケース手法は、適切な役割やタスクの組み合わせが適切なチームとスキルセットに適合しているかどうかを判断するための指標を捉える手法を作り出します。

### ユース ケース プロセスの開発と正式化

SOCは、SOC標準の管理と部門横断的な調整を担当するSOC監督チームによって規制される、ユースケース開発のための高水準標準とプロセスを定義すべきです。 SOC 監視チームは、ビジネス、IT、法務、人事などのグループと協力して、SOC チームの Runbook やプレイブックに最終的に移行する SOC のユース ケースに優先順位を付ける必要があります。 ユース ケースの優先順位は、コンプライアンスやプライバシーなどの目的に基づいています。

ユース ケース開発に関連する SOC 監視アクティビティには、次のものが含まれます。

- 要件
- スタッフ配置またはトレーニングのニーズ
- ソフトウェア ライセンス
- 仕入先契約
- プランの管理
- ユース ケース レジストリの維持
- テンプレートの保守/更新

Runbook とプレイブックの作成プロセスを容易にするには、ユース ケースデシジョン ツリーを作成します。 次の図は、ユース ケース デシジョン ツリーの例を示しています。

[Image: ユース ケースの決定プロセス]

高度なユース ケース標準が定義され、承認されたら、次の手順では、実際のユース ケースを作成してテストします。 新しいフィッシングバリアントや脅威・脆弱性スキャンの例は、ユースケースの作成とテストのプロセスを示しています。

### ユース ケースの例 1: 新しいフィッシングバリアント

ユース ケースを作成する最初の手順は、ストーリー ボードを使用してワークフローの概要を説明することです。 脅威インテリジェンス チームへの新しいフィッシング悪用通知の概要のストーリー ボードの例を次に示します。

[Image: フィッシング対策キャンペーンのユース ケースのワークフロー]

#### ユース ケース ワークフローを呼び出す (例 1)

ストーリーボードが承認されたら、ユースケースワークフローを呼び出します。 フィッシング対策キャンペーンのプロセス例を次に示します。

[Image: フィッシング対策キャンペーンの詳細なユース ケース ワークフロー]

### ユース ケースの例 2: 脅威と脆弱性のスキャン

ユース ケースを使用できるもう 1 つのシナリオは、脅威と脆弱性のスキャンです。 この例では、SOC では、資産のスキャンを含む承認されたプロセスを介して、資産に対する脅威と脆弱性を修復する必要があります。

以下に、アセット向け Microsoft Defender 脆弱性の管理 のハイレベルなストーリーボードの例を示します。

[Image: 脅威と脆弱性の管理のユース ケース ワークフロー]

#### 脅威と脆弱性スキャンのユース ケース ワークフローを呼び出す

脅威と脆弱性のスキャンのプロセス例を次に示します。

[Image: 脅威と脆弱性の管理の詳細なユース ケース ワークフロー]

#### ユースケースの出力結果と得られた教訓を分析する

ユース ケースが承認され、テストされた後、関係するユーザー、プロセス、Microsoft Defender XDR テクノロジと共に、セキュリティ チーム間のギャップを特定する必要があります。 Microsoft Defender XDRテクノロジを分析して、望ましい結果を達成できるかどうかを判断する必要があります。 これらは、チェックリストまたはマトリックスを使用して追跡できます。

たとえば、フィッシング対策シナリオの例では、SOC チームがこの表で検出を行っている可能性があります。

| SOC チーム | 要件 | 要件を満たす人々 | 要件を満たすプロセス | 関連テクノロジ | ギャップが特定されました | ユースケースの変更履歴 | 適用除外 (Y/N) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 脅威インテリジェンスと分析チーム | データ ソースは、脅威インテリジェンス エンジンを適切に供給しています。 | 脅威インテリジェンス アナリスト/エンジニア | データフィード要件を確立し、承認済みソースから脅威インテリジェンストリガーを取得する | Microsoft Defender for Identity、Microsoft Defender for Endpoint | 脅威インテリジェンス チームは、自動化スクリプトを使用して、Microsoft Defender XDR API と脅威 intel エンジンをリンクしませんでした | 脅威エンジンにデータ ソースとしてMicrosoft Defender XDRを追加する <br> ユースケースのランブックを更新する | N |
| 監視チーム | データ ソースが監視ダッシュボードに適切にフィードされている | SOCアナリスト（Tier 1/2）–監視&アラート対応 | セキュリティ & コンプライアンス センターのセキュリティ スコアを報告するためのワークフロー | [Microsoft Defender XDRでアラートを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)<br> Secure Score の監視 | SOC アナリストが、セキュリティ スコアを向上させるための新しいフィッシングバリアント検出の成功を報告するメカニズムはありません <br>[Microsoft Defender ポータルで電子メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security) | レポート ワークフローにセキュリティ スコアの向上を追跡するためのプロセスを追加する | N |
| エンジニアリングと SecOps チーム | 変更管理の更新は、SOCチームのランブック内で行われます | 第2レベルSOCエンジニア | SOC チーム Runbook の制御通知手順を変更する | セキュリティ デバイスに対する承認された変更 | SOC セキュリティ テクノロジへのMicrosoft Defender XDR接続の変更には、承認が必要です | MICROSOFT DEFENDER FOR CLOUD APPS、Defender for Identity、Defender for Endpoint、Security & Compliance Center を SOC Runbook に追加する | Y |

さらに、SOC チームは、Defender 脆弱性の管理シナリオに対して次の検出を行う可能性があります。

| SOC チーム | 要件 | 要件を満たす人々 | 要件を満たすプロセス | 関連テクノロジ | ギャップが特定されました | ユースケースの変更履歴 | 適用除外 (Y/N) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOC の監視 | 承認済みネットワークに接続されているすべての資産が識別され、分類されます | SOC 監視、BU 所有者、アプリケーション所有者、IT 資産所有者など。 | リスクに基づいて資産カテゴリと属性を検出して一覧表示するための一元化された資産管理システム。 | ServiceNowまたはその他の資産。 [Microsoft 365 デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery) | 検出された資産の 70% のみです。 Microsoft Defender XDR の修復の追跡は、既知の資産に対してのみ有効です | Microsoft Defender XDR のカバレッジを 100% にするための成熟度の高い資産ライフサイクル管理サービス | N |
| 開発チームとSecOpsチーム | 資産の高い影響と重大な脆弱性は、ポリシーに従って修復されます | SecOps エンジニア、SOC アナリスト: 脆弱性 & コンプライアンス、セキュリティ エンジニアリング | 危険度の高い脆弱性と重大な脆弱性を分類するための定義されたプロセス | [Microsoft Defender 脆弱性の管理 ダッシュボード](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) | Defender for Endpoint では、修復計画や Microsoft 推奨アクティビティの実装がない、影響の大きいアラートの高いデバイスが特定されました | ポリシーごとに 30 日以内に修復アクティビティが必要な場合に資産所有者に通知するためのワークフローを追加します。資産所有者に修復手順を通知するチケット システムを実装します。 | N |
| 監視チーム | 脅威と脆弱性の状態は、会社のイントラネット ポータルを介して報告されます | 階層 2 SOC アナリスト | 資産の修復の進行状況を示すMicrosoft Defender XDRからの自動生成されたレポート | [Microsoft Defender XDRでアラートを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)<br> Secure Score の監視 | 資産の脅威と脆弱性の状態に関して資産所有者に伝達されるビューやダッシュボード レポートはありません。 | 組織向けに高リスクおよび重大な資産脆弱性の修正状況を反映する自動化スクリプトを作成します。 | N |

これらのユースケースでは、ユースケーステストにより、SOCチームの要件にいくつかのギャップがあり、それが各チームの責任の基準として確立されました。 ユース ケースのチェックリストは、SOC チームが新しいまたは既存の SOC 要件とのMicrosoft Defender XDR統合のために準備されるように、必要に応じて包括的にすることができます。 これは反復的なプロセスであるため、ユース ケース開発プロセスとユース ケースの出力コンテンツは、学習したレッスンを使用して SOC の Runbook を更新および成熟させるために自然に役立ちます。

### 本番運用のランブックとプレイブックを更新する

ユース ケース テストがすべてのギャップに対して修復されると、学習した教訓とテスト中に収集されたメトリックを、SOC チームの運用 Runbook (運用プロセス) とプレイブック (インシデント対応とエスカレーション手順) に組み込むことができます。

SOC チームのランブックとプレイブックの保守は、多様な方法で整理できます。 各 SOC チームは、独自の責任を負うか、すべてのチームが中央リポジトリで共有するための 1 つの一元化されたバージョンがある場合があります。 各組織におけるランブックとプレイブックの管理は、組織の規模、スキル構成、役割、職務の分離に基づいています。 データの検証 ランブックが更新された後はプレイブックの更新プロセスを実行する必要があります。高度なハンティングテーブル

### エスカレーションに標準フレームワークを使用する

プレイブックは、ユース ケースの統合とテストの成功に基づいて、SOC チームが実際のイベントが発生したときに従う必要がある手順です。 したがって、SOC は、インシデント対応の主要な業界標準の 1 つとなっている [国立標準技術研究所 (NIST) インシデント対応標準](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r2.pdf) など、インシデント対応に対する正式なアプローチに従うことが不可欠です。

NIST の 4 つのステップインシデント対応プロセスには、次の 4 つのフェーズが含まれています。

1. 準備
2. 検出と分析
3. 封じ込め、根絶、復旧
4. インシデント後のアクティビティ

#### 例: 準備フェーズ アクティビティの追跡

エスカレーションプレイブックの中核的な基盤の一つは、イベントまたはインシデントの発生前、発生中、発生後に、各 SOC チームが何をすべきかについて曖昧さがほとんどないようにすることです。 そのため、ステップ バイ ステップの手順を一覧表示することをお勧めします。

たとえば、準備フェーズには、if/then または XoR マトリックスのタスクを含めることができます。 新しいフィッシングバリアントのユース ケースの場合、このようなマトリックスは次のようになります。

| エスカレーションが保証される理由 | 次のステップ |
| --- | --- |
| SOC Monitoring で**クリティカル**と評価されたアラートが&gt;**1時間あたり500件**トリガーされました | プレイブック A、セクション 2、アクティビティ 5 に移動します (プレイブック セクションへのリンク付き) |
| e コマースが DDoS 攻撃の可能性を報告しました | プレイブック B セクション C、アクティビティ 19 を呼び出す (プレイブック セクションへのリンク付き) |
| エグゼクティブは、スピア フィッシングの試みとして疑わしい電子メールを報告しました | プレイブック 5、セクション 2、アクティビティ 5 に移動します (プレイブック セクションへのリンク付き) |

準備フェーズを実行した後、組織は NIST で説明されているように残りのフェーズを呼び出す必要があります。

- 検出と分析
- 封じ込め、根絶、復旧
- インシデント後のアクティビティ
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/integrated-security-operations-data-billing-retention"} -->
## Microsoft Defender における ISOC のデータ取り込み、保持、および請求 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/integrated-security-operations-data-billing-retention
- Service: microsoft-sentinel
- Article date: 2026-11-24
- Summary: Microsoft セキュリティデータおよび追加の Microsoft および非 Microsoft セキュリティデータが、Microsoft Defender の ISOC でどのように処理、保持、請求されているかを学びます。

Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)は、Microsoftのセキュリティデータおよび追加のMicrosoftおよび非Microsoftのセキュリティデータをサポートします。

### データの取り扱い方法

ネイティブのMicrosoft DefenderデータはMicrosoft Defenderの体験内で直接利用可能であり、ISOCワークスペースに別途取り込みする必要はありません。

サポートされる他の Microsoft および非 Microsoft データは、[データコネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-data-sources?tabs=defender-portal)を使用して ISOC ワークスペース経由で接続できます。

### Microsoftセキュリティデータ

ISOCは以下のソースからMicrosoftのセキュリティデータをサポートしています:

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Office 365
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender for Cloud
- Microsoft Entra

Microsoft Defender スイート、Microsoft 365 E5、またはMicrosoft 365 E7の対象顧客は、サポートされているMicrosoft DefenderセキュリティデータをISOC体験の一部として利用できます。

Microsoft 365 E5プランの詳細と料金については、[Microsoft 365 E5 for Enterprise](https://www.microsoft.com/microsoft-365/enterprise/e5#Pricing)をご覧ください。

Microsoft 365エンタープライズプランに含まれるセキュリティ機能を比較するには、「[Microsoft 365 Security Enterprise Plans](https://www.microsoft.com/security/pricing/enterprise-plans)」をご覧ください。

#### 90日間の保持

2026年11月15日以降、対象となる顧客はサポート対象Microsoft Defenderデータについて最大90日間の保持期間を受け取ります。

保持のメリットは、保持の例外に記載されているテーブルを除き、ワークロード レベルで適用されます。 追加のサポート対象テーブルが含まれるワークロードに対して利用可能になると、特に記載がない限りそれらも保持特典に含まれます。

現在、以下の表およびデータソースが含まれています:

- **アラート**

    - `AlertEvidence`
    - `AlertInfo`
- **動作**

    保持期間は、基盤となるソースによって異なります。90日間の保持は、サポートされ有効化されたソースにのみ適用されます。

    - `BehaviorEntities` (プレビュー)
    - `BehaviorInfo` (プレビュー)
- **Microsoft Defender for Cloud**

    現在のロールアウトでカバーされるデータについては、2027 年 1 月 3 日までに過去 90 日分の完全な履歴が利用可能になる見込みです。

    - `CloudPolicyEnforcementEvents`
    - `CloudKeyVaultEvents` (プレビュー)
    - `CloudProcessEvents`
    - `CloudStorageAggregatedEvents` (プレビュー)
    - `CloudAuditEvents`
    - `CloudDnsEvents`
- **Microsoft Defender for Cloud Apps**

    - `CloudAppEvents`
    - `OAuthAppInfo` (プレビュー)
- **Microsoft Defender for Endpoint**

    - `DeviceEvents`
    - `DeviceFileEvents`
    - `DeviceImageLoadEvents`
    - `DeviceLogonEvents`
    - `DeviceNetworkEvents`
    - `DeviceProcessEvents`
    - `DeviceRegistryEvents`
    - `DisruptionAndResponseEvents`
- **Microsoft Defender for Identity**

    - `IdentityDirectoryEvents`
    - `IdentityEvents` (プレビュー)
    - `IdentityLogonEvents`
    - `IdentityQueryEvents`
- **Microsoft Defender for Office 365**

    - `CallActivityEvents`
    - `CampaignInfo` (プレビュー)
    - `EmailAttachmentInfo`
    - `EmailEvents`
    - `EmailPostDeliveryEvents`
    - `EmailUrlInfo`
    - `FileMaliciousContentInfo` (プレビュー)
    - `MessageEvents`
    - `MessagePostDeliveryEvents`
    - `MessageUrlInfo`
    - `UrlClickEvents`
- **Microsoft Entra**

    - `EntraIdSignInEvents`
    - `EntraIdSpnSignInEvents`
    - `GraphAPIAuditEvents`

#### Microsoft Defender のデータ保持を延長する

サポートされている Microsoft Defender データのストリーミングを有効にすると、保持期間は 180 日になります。

延長保持は、有効化後に新しいデータに適用されます。 拡張保持を有効にする前に収集されたデータはバックフィルされません。

ISOCに含まれる保持期間を超えて保持を延長すると、追加料金が発生します。

#### 保持期間の例外

以下の表は90日間の保持特典の対象外です。 XDRで30日間保存されます。 他のサポートされているテーブルと同様に、延長保存期間は180日から利用できます。

| テーブル | XDRにおける保持 | 保有延長は次から始まる |
| --- | --- | --- |
| `AgentsInfo` | 30日。 | 180 日。 |
| `IdentityAccountInfo` | 30日。 | 180 日。 |

### 追加のMicrosoftおよび非Microsoftセキュリティデータ

[500以上のデータコネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors-reference)を通じて、Microsoftおよび非Microsoftのセキュリティデータをさらに取り込むためには、ISOCワークスペースが必要です。

脅威インテリジェンスの取り込みを除き、追加の Microsoft および非 Microsoft セキュリティデータは、ISOC 特典に含まれる Microsoft セキュリティデータとは別途請求されます。 取り込みされたデータは、ISOCの取り込み体験の一環として最大90日間保持できます。

取り込むデータの種類や保持期間に応じて、追加の取り込み料金と保持料金が適用されます。

### 脅威インテリジェンスの取り込み

TAXII、アップロードAPI、STIX API、脅威インテリジェンスベンダーコネクターなど、すべての取り込み方法を通じて、ISOC顧客には脅威インテリジェンスの取り込みが無料です。

### 保持オプションを選択する

データを使用する予定に合った保持オプションを使用してください:

- 調査、ハンティング、継続的なセキュリティ運用のためにアナリストが必要とするデータに対して、対話型の保持を使用します。
- 主に長期的な分析、監査、またはコンプライアンスのシナリオのために保持するデータにはデータレイク保持を使用してください。

ISOCに含まれる保持期間を超えて保持を延長すると、追加料金が発生します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-alerts"} -->
## Microsoft Defender XDRでアラートを調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts
- Service: defender-xdr
- Article date: 2026-11-09
- Summary: デバイス、ユーザー、メールボックス間で表示されるアラートを調査します。

注:

この記事では、Microsoft Defender XDRのセキュリティ アラートについて説明します。 ただし、アラート ポリシーを使用すると、ユーザーが Microsoft 365 で特定のアクティビティを実行するときに、自分または他の管理者に電子メール通知を送信できます。 詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)参照してください。

注:

この記事はDefender XDRに固有のものですが、これらのアラートにアクセスするために必ずしも XDR ライセンスは必要ありません。 たとえば、Microsoft Defender for Office 365がある場合は、この記事で説明されている場所にアラートが表示されます。 ライセンス レベルに応じて、Defender設定カタログの一部のDefender XDR設定にアクセスできます。 365 のDefenderの詳細については、[Microsoft Defender for Office 365ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/defender-office-365/)。

アラートは、さまざまな脅威検出アクティビティに起因するシグナルです。 これらのシグナルは、Microsoft Defender ポータルに存在する多数のセキュリティ サービスによって生成され、環境内で悪意のあるイベントまたは疑わしいイベントが発生したことを示します。

通常、これらの疑わしいイベントは、より広範な攻撃ストーリーの一部です。 Microsoft Defender ポータルでは、アラートは、Defender XDRがインシデントを形成するために相互に関連付けられる個々の証拠を表します ([インシデントの概要](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)を参照)。 インシデントは、攻撃のストーリー全体を伝えます。ただし、より詳細な分析が必要な場合は、アラートの分析が重要な場合があります。

**[アラート] キュー**には、現在のアラート のセットが表示されます。 &gt; のクイック起動にある [\[インシデントとアラート\]  \[アラート\]](https://go.microsoft.com/fwlink/p/?linkid=2077139) から、アラート キュー全体を表示できます。 インシデント [キュー](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)と個々のインシデントのページの [アラート] タブで、各インシデントの **アラートを** 確認することもできます。

[Image: Microsoft Defender ポータルの [アラート] セクション]

Microsoft Defender for Endpoint、Defender for Office 365、Microsoft Sentinel、Defender for Cloudなど、さまざまなMicrosoftのセキュリティソリューションからのアラートDefender for Identity、Defender for Cloud Apps、Defender XDR、App Governance、Microsoft Entra ID 保護、Microsoft Data Loss Prevention がアラートキューに表示されます。

既定では、Microsoft Defender ポータルのアラート キューには、過去 7 日間の新しい進行中のアラートが表示されます。 最新のアラートは一覧の一番上に表示されるため、最初に目に入ります。 検索バーの横に示されているキュー内 **のアラートの合計数** も確認できます。 アラートの合計数は、キューで使用されるフィルターによって異なります。

既定のアラート キューから[ **フィルター]** を選択すると、使用可能なすべてのフィルターを表示し、そこからアラートのサブセットを指定できます。 次に例を示します。

[Image: Microsoft Defender ポータルの [アラート] キューで使用できるすべてのフィルター]

アラートは、以下の条件についてフィルター処理できます。

- 重大度
- 状態
- カテゴリ
- サービス/検出ソース
- タグ
- ポリシー/ポリシールール
- アラートの種類
- 製品名
- アラート サブスクリプション ID
- エンティティ (影響を受けたアセット)
- 自動調査の状態
- ワークスペース
- データ ストリーム (ワークロードまたは場所)
- 機密ラベル

注:

Microsoft Defender XDR のお客様は、[Microsoft Defender for IoT と Microsoft Defender for Endpoint のデバイス検出統合](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#device-discovery-integration)を通じて、侵害されたデバイスがエンタープライズ ネットワークに接続された運用テクノロジ (OT) デバイスと通信したことを示すアラートを含むインシデントをフィルターできるようになりました。 これらのインシデントをフィルター処理するには、サービス/検出ソースで **[任意**] を選択し、[製品名] で **[IoT のMicrosoft Defender**] を選択するか、[Defender ポータルの 「Microsoft Defender for IoT のインシデントとアラートを調査](https://learn.microsoft.com/ja-jp/defender-for-iot/investigate-threats/)する」を参照してください。 デバイス グループを使用して、サイト固有のアラートをフィルター処理することもできます。 Defender for IoT の前提条件の詳細については、「[Microsoft Defender XDRでのエンタープライズ IoT 監視の概要](https://learn.microsoft.com/ja-jp/azure/defender-for-iot/organizations/eiot-defender-for-endpoint/)」を参照してください。

アラートはシステムタグや、白、赤、黒の背景を持つカスタムタグを持つことができます。 カスタム タグでは白の背景が使用され、システム タグでは通常、赤または黒の背景色が使用されます。 システム タグは、インシデント内の次の情報を識別します。

- ランサムウェアや資格情報フィッシングなどの**攻撃の種類**
- **自動**調査や対応、自動攻撃の中断などの自動アクション
- インシデント**を処理する Defender エキスパート**
- インシデント**に関連する重要な資産**

ヒント

Microsoft のセキュリティ露出管理は、定義済みの分類に基づいて、デバイス、ID、クラウド リソースを**重要な資産**として自動的にタグ付けします。 このすぐに使える機能により、organizationの貴重で最も重要な資産を確実に保護できます。 また、セキュリティ運用チームが調査と修復の優先順位を付けるのにも役立ちます。 [重要な資産管理](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)について詳しく知る。

重要

この記事の一部の情報は、リリース前の製品に関連しており、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここで提供される情報に関して、明示または黙示を問わず一切保証しません。

カスタムの日付と時刻の範囲を使用するか、検索バーを使用して特定のアラートを検索することで、アラートを検索できます。 特定の日付または時刻範囲内のアラートを検索するには、日付ピッカーで **[カスタム範囲** ] を選択し、開始日と終了日の日付と時刻を指定します。

[Image: [アラート] キューの日付と時刻の選択でカスタム範囲オプションを強調表示します。]

特定のアラートを検索するには、検索バーに検索用語を入力します。 アラートのタイトルまたはアラート ID に基づいてアラートを検索できます。

[Image: アラート キュー内の検索バーの強調表示]

### アラート調査に必要な権限

Microsoft Defender ポータルでのアラートへのアクセスは、Microsoft Defenderのアクセス許可とロールの割り当てによって制御されます。

#### 必要なロールの割り当て

次のロールの割り当てを使用して、アラートを表示するために必要なアクセス許可を受け取ることができます。

- セキュリティ閲覧者、セキュリティ オペレーター、セキュリティ管理者などの Microsoft Entra ロール。
- Security data basics (read) などのセキュリティ データへのアクセス許可を含む Microsoft Defender のカスタム ロール

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

注:

Microsoft Sentinel データでは、引き続き Microsoft Sentinel ワークスペースのアクセス許可が使用されます。 Microsoft Sentinelデータを含むアラートを表示するには、対応する Sentinel ワークスペースに対する適切なAzure RBAC アクセス許可が必要です。 詳細については、「[Microsoft Defender ポータルに Microsoft Sentinel を接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)」を参照してください。

### アラートを分析する

アラートのメイン ページを表示するには、アラートの名前を選択します。 次に例を示します。

[Image: Microsoft Defender ポータルでのアラートの詳細を示すスクリーンショット]

[**アラートの管理**] ウィンドウから [**メインのアラート ページを開く**] アクションを選択することもできます。

アラート ページは、次のセクションで構成されています。

- アラート ストーリー。これは、このアラートに関連するイベントとアラートのチェーンを時系列で示します
- 概要の詳細

アラート ページ全体で、任意のエンティティの横にある省略記号 (**...**) を選択して、アラートを別のインシデントにリンクするなど、使用可能なアクションを表示できます。 利用可能なアクションのリストは、選択したアラートの種類によって異なります。

#### アラート ソース

Microsoft Defender XDRアラートは、Microsoft Defender for Endpoint、Defender for Office 365、Defender for Identity、Defender for Cloud Apps、アプリ ガバナンス アドオンなどのソリューションから発生します。Microsoft Defender for Cloud Apps、Microsoft Entra ID保護、Microsoft データ損失防止。 アラートIDに前置文字が付いているのに気づくかもしれません。 次の表は、アラートの先頭に追加された文字に基づくアラート ソースのマッピングを理解するのに役立つガイダンスです。

注:

- 先頭に追加される GUID は、統合アラート キュー、統合アラート ページ、統合調査、統合インシデントなど、統合エクスペリエンスにのみ固有のものです。
- 先頭に追加された文字によって、アラートの GUID が変更されることはありません。 GUID に対する唯一の変更は、先頭に追加されるコンポーネントです。

| アラート ソース | 先頭に文字が付加されたアラート ID |
| --- | --- |
| Microsoft Defender XDR | `ra{GUID}``ta{GUID}` ThreatExperts からのアラート向け `ea{GUID}` カスタム検出からのアラートの場合 |
| Microsoft Defender for Office 365 | `fa{GUID}` 例: `fa123a456b-c789-1d2e-12f1g33h445h6i` |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | `da{GUID}``ed{GUID}` カスタム検出からのアラートの場合 |
| Microsoft Defender for Identity | `aa{GUID}``ri{GUID}` XDR 検出エンジンからのアラートの場合  例: `aa123a456b-c789-1d2e-12f1g33h445h6i`、 `ri001122334455667788_-0123456789` |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | `ca{GUID}``ma{GUID}` App Governance の検出とポリシーのアラート用 `rm{GUID}` XDR 検出エンジンからのアラートの場合  例: `ca123a456b-c789-1d2e-12f1g33h445h6i` |
| Microsoft Entra ID 保護 | `ad{GUID}` |
| アプリ ガバナンス | `ma{GUID}` |
| Microsoft データ損失防止 | `dl{GUID}` |
| Microsoft Defender for Cloud | `dc{GUID}` |
| Microsoft Sentinel | `sn{GUID}` |
| Microsoft Purview インサイダー リスク管理 | `ir{GUID}` |
| Microsoft Security Copilot | `sc{GUID}` |

注:

Microsoft Purview インサイダー リスク管理へのアクセスをプロビジョニングしている場合は、Microsoft Defender ポータルでインサイダー リスク管理アラートを表示および管理し、インサイダー リスク管理イベントを探すことができます。 詳細については、「[Microsoft Defender ポータルでインサイダー リスクの脅威を調査する](https://learn.microsoft.com/ja-jp/defender-xdr/irm-investigate-alerts-defender)」を参照してください。

#### アラートプロモーション(プレビュー)

アラートプロモーションは、サポートされているサードパーティのセキュリティ製品から取り込まれたアラートから自動的にMicrosoft Defender XDRアラートを作成します。 プロモーションには[Microsoft Defenderポータルにオンボーディングされた](https://learn.microsoft.com/ja-jp/unified-secops/microsoft-sentinel-onboard)Microsoft Sentinelワークスペースが必要です。

対応する情報源は以下の表に記載されています。 各ソースに記載されているコネクタからデータを取り込みます。

| Source | アラートのプロモーション | Connector |
| --- | --- | --- |
| CrowdStrike | ハイ、クリティカル、クラウドストライクのオーバーウォッチ警報。 | [CrowdStrike API Data Connector (コードレス コネクタ フレームワーク経由)](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors-reference#crowdstrike-api-data-connector-via-codeless-connector-framework) |

プロモートアラートには抽出されたエンティティやエンリッチメントが含まれ、他のアラートとのインシデントと関連付けることができます。 プロモーションされたアラートとそのインシデントを探すには、**CrowdStrike**などのソース製品で**アラートや** **インシデント**ページを絞り込みます。

同じデータからアラートを作成するためにすでに分析ルールを使っている場合、重複するアラートが見られることがあります。 ルールを変更する前に、重複しているルールを見直しましょう。 不要なプロモートアラートを管理するには、 アラートチューニングをご利用ください。

#### アラート サービスの設定を構成する

Microsoft Defender XDRでアラート サービス設定を構成するには:

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、**設定**&gt;**Microsoft Defender XDR** を選択します。
2. 一覧から [ **アラート サービスの設定**] を選択し、サービスのアラート設定を構成します。

    重要

    2025 年 12 月 11 日から、Microsoft Defender XDRはパブリック プレビューでEntra ID Protection アラートの拡張構成オプションを展開しています。 これらの更新により、リスクベースのアラートをより詳細に制御できます。 新しい既定の設定は、 **高リスク検出のみです**。 organizationのニーズに基づいて、既定の設定を **[高 + 中**] または [**すべての検出**] に変更します。

    [Image: Microsoft Defender ポータルの [Microsoft Entra ID 保護 アラート] 設定のスクリーンショット。]

アラート**サービスの設定**は、Microsoft Defenderポータルの**インシデン**トページからアクセスできます。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

#### 影響を受けたアセットを分析する

アラートの詳細ページの [ **アクションの実行** ] セクションには、影響を受けた資産 (メールボックス、デバイス、アラートの影響を受けるユーザーなど) が一覧表示されます。

[**アクション センターで表示**] を選択して、Microsoft Defender ポータルの**アクション センター**の [**履歴**] タブを表示することもできます。

#### アラート ストーリーにおけるアラートの役割をたどる

アラート ストーリーには、アラートに関連するすべてのアセットまたはエンティティがプロセス ツリー ビューで表示されます。 アラートの詳細ページでは、ページ タイトルに名前が付けられたアラートが最初にフォーカスされているアラートです。 アラート ストーリー内の資産は、展開およびクリック可能です。 そこでは追加情報が提供されるとともに、アラート ページのコンテキスト内から直接アクションを行うことができるため、対応を迅速化します。

注:

アラート ストーリー セクションには複数のアラートが含まれている場合があり、同じ実行ツリーに関連する追加のアラートは、選択したアラートの前後に表示されます。

#### 詳細ページでアラートの詳細情報を表示する

[詳細] ページには、選択したアラートの詳細と、それに関連する詳細とアクションが表示されます。 アラート ストーリーで影響を受けたアセットまたはエンティティのいずれかを選択すると、詳細ページが変更され、選択したオブジェクトのコンテキスト情報とアクションが提供されます。

関心のあるエンティティを選択すると、詳細ページが変更され、選択したエンティティの種類に関する情報、使用可能な場合の履歴情報、アラート ページから直接このエンティティに対してアクションを実行するためのオプションが表示されます。

### アラートの状態と分類管理

アラートを管理するには、アラート ページの概要の詳細セクションで **[アラートの管理]** を選択します。 アラートが 1 つの場合の **[アラートの管理]** ウィンドウの例を下に示します。

[Image: Microsoft Defender ポータルの [アラートの管理] セクションのスクリーンショット]

[ **アラートの管理** ] ウィンドウでは、次の情報を表示または指定できます。

- アラートの状態 (新規、解決済み、進行中)。
- アラートが割り当てられたユーザー アカウント。
- アラートの分類:
    - **[未設定]** (既定値)。
    - **脅威の種類を伴う真陽性** この分類は、実際の脅威を正確に示すアラートに使用します。 この脅威の種類を指定すると、セキュリティ チームに警告が送られ、脅威のパターンを把握して、組織をそれらの脅威から守るための対策を講じることができます。
    - **情報提供用の、想定されるアクティビティ**で、アクティビティの種類を伴うもの。 このオプションは、技術的には正確ですが、通常の動作またはシミュレートされた脅威アクティビティを表すアラートに使用します。 通常、これらのアラートは無視する必要がありますが、実際の攻撃者やマルウェアによってアクティビティがトリガーされる将来、同様のアクティビティを想定しています。 このカテゴリのオプションを使用して、セキュリティ テスト、赤いチーム アクティビティ、および信頼できるアプリとユーザーからの予期される異常な動作に関するアラートを分類します。
    - 悪意のあるアクティビティがないにもかかわらず生成されたアラート、または誤報であるアラートの種類に該当する**偽陽性**。 このカテゴリのオプションを使用して、通常のイベントまたはアクティビティとして誤って特定されたアラートを悪意のある、または疑わしいと分類します。 実際の脅威をキャッチするのにも役立つ可能性がある "Informational, expected activity"のアラートとは異なり、通常、これらのアラートを再び表示する必要はありません。 アラートを誤検知として分類すると、Microsoft Defender XDR の検出品質の向上に役立ちます。
- アラートに関するコメント。

注:

- 2022 年 8 月には、以前にサポートされていたアラート判定値 (`Apt` と `SecurityPersonnel`) は非推奨となり、API を介して使用できなくなります。
- アラートを管理する一つの方法はタグの使用です。 Office 365のMicrosoft Defenderのタグ付け機能は現在プレビュー段階であり、段階的にロールアウトされています。

現在、変更されたタグ名は、更新 *後* に作成されたアラートにのみ適用されます。 変更前に生成されたアラートには、更新されたタグ名は反映されません。

*特定のアラートに似た一連のアラートを*管理するには、アラート ページの [概要の詳細] セクションの **[分析情報**] ボックスで [**同様のアラートを表示**する] を選択します。

[Image: Microsoft Defender ポータルでアラートを選択するスクリーンショット]

**[アラートの管理]** ウィンドウで、関連するすべてのアラートを同時に分類できます。 次に例を示します。

[Image: Microsoft Defender ポータルでの関連アラートの管理のスクリーンショット]

過去に同様のアラートがすでに機密扱いされていた場合は、Microsoft Defender XDRの推奨を活用して、以前に機密扱いされていた類似アラートがどのように解決されたかを学ぶことで時間を節約できます。 概要の詳細セクションで、**[推奨事項]** を選択します。

[Image: アラートの推奨事項を選択する例のスクリーンショット]

**[推奨事項**] タブには、次のステップのアクションと調査、修復、防止に関するアドバイスが表示されます。 次に例を示します。

[Image: アラートの推奨事項の例のスクリーンショット]

### 組み込みのアラート チューニング ルール

Microsoft Defenderには、一般的な無害な活動からの報告ノイズを減らすのに役立つ組み込みのアラートチューニングルールが含まれています。 これらの組み込みルールは、AIR 調査や電子メール通知などの他の機能に影響を与えずにアラートを抑制します。 AIR 調査で悪意のあるアクティビティまたは疑わしいアクティビティが検出された場合は、新しいアラートが再アクティブ化されます。

[Microsoft Defender portal](https://security.microsoft.com) で組み込みのアラート チューニング ルールを確認するには、**System**&gt;**Settings**&gt;**Microsoft Defender XDR**&gt;**Rules** セクションの &gt;**Alert tuning** に移動するか、 の https://security.microsoft.com/securitysettings/defender/alert_suppression ページに直接移動します。

これらのルールを確認して、Microsoft Defender ポータルに表示されるアラートに与える影響を理解してください。

重要

組み込みのアラートチューニングルールは [、カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview) や [カスタムTI](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)のアラートには適用されません。

注:

[Microsoft Security Copilotフィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)は、[アラートチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)によって抑制されたアラートを分類しません。 **自動解決 - ユーザーによってマルウェアまたはフィッシングとして報告されたメール** の組み込みアラート チューニング ルールと、このアラートを抑制するカスタム チューニング ルールを必ず無効にしてください。

#### 内蔵のアラートチューニングルールを無効にしてください

組み込みのアラートチューニングルールを無効にするには、以下の手順に従ってください:

1. **アラートチューニング**ページで、組み込みルールを選択してください。
2. ルールの詳細ウィンドウで、**[無効にする]** を選択します。

    [Image: 無効化アクションのある組み込みアラートチューニングルールの詳細ペインのスクリーンショットです。]

### アラートを調整する

セキュリティ オペレーション センター (SOC) アナリストとして、一番の問題の 1 つは、毎日トリガーされる膨大な数のアラートをトリアージすることです。 重大度の高いアラートと優先度の高いアラートのみに焦点を当てる必要がある一方で、アナリストは手動プロセスになる傾向がある優先順位の低いアラートをトリアージして解決する必要もあります。 アラートのチューニング (以前は *アラート抑制*) を使用すると、想定される組織の動作が発生し、ルール条件が満たされたときにアラートを自動的に非表示または解決できます。 これにより、アラート キューが合理化され、トリアージ時間が節約されます。

アラート チューニング ルールでは、ファイル、プロセス、スケジュールされた *タスク、アラート* をトリガーするその他の種類の証拠などの証拠の種類に基づく条件がサポートされます。 各アラートチューニングルールには **最大200** の条件を追加できます。 アラートチューニングルールを作成したら、選択したアラートまたは定義された条件を満たすアラートの種類に適用してアラートを調整します。

Microsoft Defender XDRには、一般的な良性アクティビティからのレポート ノイズを減らすのに役立つ組み込みのアラート チューニング ルールが含まれています。 これらの組み込みルールは、AIR 調査や電子メール通知などの他の機能に影響を与えずにアラートを抑制します。 AIR 調査で悪意のある、または疑わしいアクティビティが検出された場合、Defender XDR が抑制されたアラートを再アクティブ化します。

また、特定の条件が満たされたときに次のいずれかのアクションを実行する独自のカスタム アラート チューニング ルールを作成することもできます。

- **アラートを非表示にする: アラート**を抑制し、インシデントの作成を防ぎます。 非表示のアラートは *、AlertInfo* テーブルと *AlertEvidence* テーブルに残ります。 アラート**を非表示**するアクションは、Defender for Endpointのアラートにのみ適用されます。
- **アラートを解決**する: アラートと関連するインシデントを自動的に解決します。 一致するアラートとそれに関連するインシデントは、解決された状態でトリガーされます。
- **動作として設定**: 一致するシグナルを動作に変換します。 アラート キューに表示されず、インシデントも生成しません。 データは、ハンティングのために *BehaviorInfo* テーブルと *BehaviorEntities* テーブルに残ります。 このアクションは、Defender for Cloud やOffice 365アラートのMicrosoft Defenderではサポートされていません。

注意

既知の内部ビジネス アプリケーションまたはセキュリティ テストによって予期されるアクティビティがトリガーされるシナリオでは、注意してアラート チューニングを使用します。

#### ルール条件を作成してアラートを調整する

[Microsoft Defender XDR**設定]** 領域またはアラートの詳細ページからアラート チューニング ルールを作成します。 次のいずれかのタブを選択して続行します。

注:

**プレビューで利用可能な検出ソース選択機能により、各サービスソース内で特定の検出源を選択して** より正確なアラートチューニングが可能です。 サービスソース全体を選択すると、そのサービスソースの下にあるすべての検出ソース( **カスタム検出も含**む)にルールが適用されます。

## [[設定] ページからルールを作成する](#tab/settings)
[設定] ページからアラート チューニング ルールを作成するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**設定] &gt; Microsoft Defender XDR &gt; [アラートのチューニング]** を選択します。

    [Image: Microsoft Defender XDRの [設定] ページの [アラートチューニング] オプションのスクリーンショット。]
2. [ **新しいルールの追加]** を選択して新しいアラートを調整するか、既存のルール行を選択して変更を加えます。 ルール タイトルを選択すると、ルールの詳細ページが開き、関連付けられているアラートの一覧を表示したり、条件を編集したり、ルールのオンとオフを切り替えたりできます。
3. **Tune alert** ペインで、「**サービス ソースの選択**」の下で、ルールを適用したいサービス ソースと検出ソースを選択します。 アクセス許可を持つサービスのみが一覧に表示されます。 例:

    [Image: Tuneアラートペインで検出源が展開されたサービス/検出源エリアのスクリーンショット。]
4. [ **条件]** 領域に、アラートのトリガーの条件を追加します。 たとえば、特定のファイルの作成時にアラートがトリガーされないようにするには、 **File:Custom** トリガーの条件を定義し、ファイルの詳細を定義します。

    [Image: [アラートの調整] ページの IOC メニューのスクリーンショット。]

    - 一覧表示されるトリガーは、選択したサービス ソースによって異なります。 トリガーは、マルウェア対策スキャン インターフェイス (AMSI) スクリプト、Windows Management Instrumentation (WMI) イベント、スケジュールされたタスクなど、アラートをトリガーする可能性があるファイル、プロセス、スケジュールされたタスク、その他の証拠の種類など、すべての侵害 (IOC) のインジケーターです。
    - 複数のルール条件を設定するには、[**フィルターの追加**と使用**] および [** **OR**] オプション、およびグループ化オプションを選択して、アラートをトリガーする複数の証拠の種類間のリレーションシップを定義します。 追加の証拠プロパティは、条件値を定義できる新しいサブグループとして自動的に設定されます。 条件値では大文字と小文字は区別されず、一部のプロパティではワイルドカードがサポートされています。
5. [**アラートの調整**] ウィンドウの **[アクション**] 領域で、ルールで実行する関連アクションを選択します。 [ **アラートの非表示]**、[ **アラートの解決]**、または **[動作として設定]** から選択します。
6. アラートのわかりやすい名前と、アラートを説明するコメントを入力し、[保存] を選択 **します**。

## [[アラート] ページからルールを作成する](#tab/alerts)
アラートの詳細ページからアラート チューニング ルールを作成するには、次の手順に従います。

1. Microsoft Defender ポータルで、[アラート] ページまたは**アラート**の詳細ページに移動します。 **[アラート**] ページにいる場合は、まず調整するアラートを選択し、[**アラートの調整**] を選択します。 画面の解像度によっては、省略記号 (**...**) を選択して [ **アラートの調整]** オプションを表示する必要がある場合があります。 例:

    [Image: アラートの詳細ペインの [Tune alert] オプションのスクリーンショット。]

    横に **[アラートの調整]** ウィンドウが開き、アラートの条件を定義できます。 例:

    [Image: [アラート] ページにある [Tune alert] ペインのスクリーンショット。]
2. [ **アラートの種類** ] 領域で、選択した種類のアラート、または同じ条件に基づくアラートの種類にのみアラートチューニング ルールを適用するように選択します。 **特定の条件に基づく任意のアラートタイプ**を選択する場合は、ルールを適用したいサービスソースと検出ソースも選択してください。 アクセス許可を持つサービスのみが一覧に表示されます。 例:

    [Image: Tuneアラートペインで検出ソースを展開した、サービス/検出ソース領域のスクリーンショット]
3. [ **条件]** 領域に、アラートのトリガーの条件を追加します。 たとえば、特定のファイルの作成時にアラートがトリガーされないようにするには、 **File:Custom** トリガーの条件を定義し、ファイルの詳細を定義します。

    [Image: [アラートのチューニング] ウィンドウの [条件] 領域のスクリーンショット。]

    - 一覧表示されるトリガーは、選択したサービス ソースによって異なります。 トリガーは、マルウェア対策スキャン インターフェイス (AMSI) スクリプト、Windows Management Instrumentation (WMI) イベント、スケジュールされたタスクなど、アラートをトリガーする可能性があるファイル、プロセス、スケジュールされたタスク、その他の証拠の種類など、すべての侵害 (IOC) のインジケーターです。
    - 複数のルール条件を設定するには、[**フィルターの追加**と使用**] および [** **OR**] オプション、およびグループ化オプションを選択して、アラートをトリガーする複数の証拠の種類間のリレーションシップを定義します。 追加の証拠プロパティは、条件値を定義できる新しいサブグループとして自動的に設定されます。 条件値では大文字と小文字は区別されず、一部のプロパティではワイルドカードがサポートされています。
4. [**アラートの調整**] ウィンドウの **[アクション**] 領域で、ルールで実行する関連アクションを選択します。 [ **アラートの非表示]**、[ **アラートの解決]**、または **[動作として設定]** から選択します。
5. アラートのわかりやすい名前と、アラートを説明するコメントを入力します。
6. **[保存]** を選びます。

---

注:

**アラート タイトル (名前)** は、**アラート の種類 (IoaDefinitionId)** に基づいており、アラート タイトルを決定します。 同じアラートの種類を持つ 2 つのアラートが、別のアラート タイトルに変更される可能性があります。 *[アラートの非表示]* 機能は、Defender for Endpoint アラートでのみ使用できます。

アラートの詳細ページからアラート調整ルールを作成した後、表示される **[成功したルールの作成** ] ページで、アラート関連の IOC のいずれかをインジケーターとして *許可リスト* に追加して、今後ブロックされないようにします。 アラート チューニング ルールの一部として構成されている IOC は、既定で選択されます。 例:

1. **[証拠 (IOC) の選択] の許可リスト**にファイルを追加します。 既定では、アラートをトリガーしたファイルは既に選択されています。
2. **[適用先のスコープを選択]** の値として、スコープを定義します。 既定では、アラートに適用されるスコープが選択されています。
3. [ **保存] を** 選択して、許可リストにファイルを追加し、ブロックされないようにします。

### アラートを解決する

アラートの分析が完了し、解決可能な場合は、そのアラートまたは類似のアラートの **Manage alert** ペインに移動し、状態を **Resolved** に設定してから、脅威の種類を指定した **真陽性**、アクティビティの種類を指定した **情報提供、想定されたアクティビティ**、または **偽陽性** として分類します。

アラートを分類すると、検出品質Microsoft Defender XDR向上させることができます。

### Power Automate を使用してアラートをトリアージする

最新のセキュリティ運用 (SecOps) チームは、効果的に機能するための自動化を必要とします。 SecOps チームは、実際の脅威のハンティングと調査に集中するために、Power Automate を使用してアラートの一覧をトリアージし、脅威ではないアラートを排除します。

#### アラートを解決するための条件

このPower Automate例では、フローは次の条件をチェックして、アラートを自動的に解決するかどうかを決定します。

- ユーザーが不在時メッセージを有効にしている
- ユーザーが高リスクとしてタグ付けされていない

ユーザーが不在時のメッセージを有効にしていて、高リスクとしてタグ付けされていない場合、SecOps はアラートを正当な移動としてマークし、解決します。 通知は、アラートが解決された後、Microsoft Teamsに投稿されます。

#### Power Automate をMicrosoft Defender for Cloud Appsに接続する

自動化を作成するには、Power Automate をMicrosoft Defender for Cloud Appsに接続する前に API トークンが必要です。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)を開き**、設定**&gt;**Cloud Apps**&gt;**API トークン**を選択し、[**API トークン**] タブで [**トークンの追加**] を選択します。
2. トークンの名前を指定し、[ **生成**] を選択します。 後で必要に応じてトークンを保存します。

#### 自動フローを作成する

Power AutomateをDefender for Cloud Appsに接続し、自動アラート トリアージ ワークフローを作成する方法については、次のビデオをご覧ください。

### 動的脅威検出エージェントを使用してアラートをトリアージする

[Microsoft DefenderのMicrosoft Security Copilot](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)には、Defender 環境とMicrosoft Sentinel環境全体で隠された脅威を検出する、常時オンのアダプティブ バックエンド サービスである動的脅威検出エージェントが含まれています。 AI を使用して、アラート、イベント、異常、脅威インテリジェンスを関連付けることで、ギャップを特定し、偽陰性を明らかにします。 エージェントがギャップを識別すると、自然言語の説明、 [マップされた MITRE ATT&CK 手法](https://attack.mitre.org/)、調整された修復手順など、アラートの詳細に完全なコンテキストを含む動的アラートが生成されます。

詳細については、「[動的脅威検出エージェントMicrosoft Security Copilot](https://learn.microsoft.com/ja-jp/defender-xdr/dynamic-threat-detection-agent)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-incident-cases"} -->
## Microsoft Defenderポータルでインシデントケースを調査 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-11-04
- Summary: Microsoft Defenderポータルでインシデントケースの調査方法を学び、要約、攻撃ストーリー、アラート、資産、証拠、活動、関連アーティファクトを確認しましょう。

Microsoft Defenderポータル内のインシデントケースを調査するためにインシデントケースを活用しましょう。 インシデントケースは、調査の文脈、関連アラート、影響を受けた資産、証拠、活動、添付ファイルをまとめ、分析者が何が起こったのかを理解し、対応行動を取ることができます。

所有権の割り当て、ステータス更新、コメントの追加、タスク管理、インシデントケースの解決やクローズなどのケース管理タスクについては、[Microsoft Defenderポータルの「Manage incident cases](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

### 前提条件

開始する前に次の点を確認します。

- テナントはMicrosoft Defenderポータルにオンボーディングされています。
- Defenderポータルでインシデントケースにアクセスできます。
- あなたは以下のいずれかのMicrosoft Defender統一RBAC権限を持っています:
    - **セキュリティデータ読み取り** により、インシデントケースを表示・調査します。
    - インシデント ケースを表示、調査、管理するための**セキュリティ データ管理**。

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。 特定のレスポンスアクションの権限は、アクションやワークロードによって異なる場合があります。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### 事件の概要を見直す

より深い調査を始める前に、事件の主な詳細を確認するために **要約** ページを使用してください。

要約を使ってレビューをしてください:

- 優先度評価
- Copilot による要約（利用可能な場合）
- ケースの詳細
- ケースの説明
- ケースID
- 作成および更新された詳細

事件概要を確認するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Overview**&gt;**Summary by Copilot** に移動します。
6. ケースの文脈、優先事項、重要な詳細を確認しましょう。

    [Image: Microsoft Defender ポータルにあるインシデントケースの「Copilot による概要」セクションのスクリーンショット。]

### 攻撃の話をレビューする

**攻撃ストーリー**ページを使って、インシデントグラフ、関連するアラート、影響を受けたエンティティ、攻撃の文脈を確認しましょう。

攻撃の話を使ってレビューを行ってください:

- インシデント グラフ
- 関連するアラート
- 影響を受けるエンティティ
- 検出およびカテゴリの詳細
- 最初と最後の活動時間
- [アラートの詳細]
- 実行されたアクション
- 関連イベント

攻撃の話を振り返ると:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **概要**&gt;**攻撃グラフ**に移動します。

    [Image: Microsoft Defender ポータルにあるインシデントケースの攻撃グラフビューのスクリーンショット。]
6. 検知およびカテゴリの詳細、アラートリスト、インシデントグラフを確認しましょう。
7. アラートを選択して詳細を確認してください。
8. 選択したアラートの **行動** および **関連イベント** を確認してください。

#### インシデントグラフをフィルタリングし、フォーカスします

フィルターやグラフコントロールを使ってインシデントグラフを簡素化し、最も重要なアラートやエンティティに集中しましょう。

インシデントグラフをフィルタリングし、フォーカスする方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **概要**&gt;**攻撃グラフ**に移動します。
6. 利用可能なフィルターを使って、攻撃の深刻度、ステータス、サービスソース、その他の利用可能な基準で攻撃のストーリーを集中させてください。
7. フィルターを追加する場合は「 **フィルターを追加** 」を選択してください。
8. フィルターをクリアするには **「すべてリセット** 」を選択してください。
9. **Layout**を使ってグラフのレイアウトを変更してください。
10. **類似したノードをグループ**化してオンまたはオフにして、類似したエンティティをグループ化または分離します。
11. エンティティタイプでフィルタリングするには **エンティティタイプ** を選択し、すべてのエンティティタイプを表示するには「 **全て表示** 」を選択してください。

#### 影響範囲分析を確認

爆風半径分析を用いて、侵入したエンティティからインシデントグラフ内のターゲット資産への潜在的な経路を探ります。 爆風半径分析は、影響の可能性を理解し、調査や対応行動の優先順位を決めるのに役立ちます。

爆風半径解析の復習:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **概要**&gt;**攻撃グラフ**に移動します。
6. インシデントグラフでエンティティを選択します。
7. 爆風半径解析が可能であれば、爆風半径経路および関連するターゲット資産を確認しましょう。

Note

爆風半径分析の利用可能性は、環境、利用可能なデータ、権限によって異なります。

### アラートを確認する

インシデントケースに関連するアラートを確認するには **、アラート** ページを使用してください。

アラートを使ってレビューを行ってください:

- アラートの重大度
- 調査の状態
- アラートの状態
- Category
- 影響を受ける資産
- 相関理由
- 検出ソース
- 製品名
- 最初と最後の活動時間

アラートを確認するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Artifacts**&gt;**Alerts**へ行ってください。

    [Image: Microsoft Defender ポータルにあるインシデントケースのアラートページを示すスクリーンショット。]
6. アラートテーブルは必要に応じてフィルター、検索、カスタマイズが可能です。
7. アラートを選択して詳細を確認してください。

アラートの詳細には、アラート状態、分類、割り当てユーザー、MITRE AT&CK技術、検出ソース、サービスソース、証拠、アラート説明、関連イベント、影響を受ける資産などが含まれます。

アラートを別のインシデントケースに移動するには、[Microsoft Defenderポータルの「アラートを1つのインシデントケースから別のケースへ移動](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case)する」をご覧ください。

### 資産を確認する

インシデントケースに関連する資産を確認するには、 **資産** ページを使用してください。

資産には以下が含まれます:

- Devices
- ユーザー
- メールボックス
- Apps
- クラウド リソース
- AI エージェント

資産を確認するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Artifacts**&gt;**Assets**にアクセスしてください。

    [Image: Microsoft Defender ポータルにあるインシデントケースのアセットページを示すスクリーンショット。]
6. 資産タイプを選択します。
7. 必要に応じてアセットテーブルをフィルタリング、エクスポート、カスタマイズできます。
8. 詳細を確認するにはアセットを選択してください。

アセット詳細パネルでは、選択したアセットについてより詳しい文脈が提供されます。 詳細は資産タイプによって異なり、関連するアラート、リスクやエクスポージャー情報、アクティビティの詳細、メタデータ、資産ページを開くためのリンクなどが含まれます。

利用可能なアクションは資産の種類や権限によって異なります。 例えば、アセットページを開き、アセットを要約し、地図でアセットを表示、タグ管理、自動調査を開始し、ユーザーを侵害者としてマークしたり、デバイスの操作を確認したりすることができます。

### 調査の検証

調査 **ページを利用して** 、利用可能な場合はインシデントケースに関連する自動調査を確認しましょう。

調査を活用してレビュー:

- 自動調査状況
- 調査の詳細
- 修復の状態
- 保留中のアクション（利用可能な場合）

調査内容の確認:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Artifacts**&gt;**Investigations**へ行け。
6. 事件事件に関連する調査内容を確認しましょう。
7. 利用可能な場合は、詳細を確認するために調査を選択してください。

### 証拠のレビュー

証拠 **ページを使って** 、事故事件に関連する証拠を確認してください。

証拠としては以下が含まれます:

- IP アドレス
- Email クラスター
- 電子メール
- クラウドログオンセッション
- その他の支援団体や不審な活動

証拠を用いてレビューする:

- 初回確認時刻
- 事業体または事業体の種類
- 判決
- 修復の状態
- 影響を受ける資産
- 検出起源
- 脅威

証拠を確認するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Artifacts**&gt;**Evidence**(遺物証拠)へ行ってください。
6. 証拠の種類を選択するか、 **すべての証拠**を選択します。
7. 必要に応じて証拠表をフィルタリングまたはカスタマイズできます。
8. 証拠項目を選択して詳細を確認しましょう。

### 活動履歴を確認する

インシデントケースに関連する手動および自動化された活動を確認するには **、アクティビティ** ページを使用してください。 活動には、ケースの更新、重大度の変更、自動化アクション、その他のケース管理イベントが含まれます。

アクティビティ履歴を使って確認してください:

- ケース作成
- 配属変更
- 状態の変更
- 重症度や優先度の変更
- 分類または判定の変更
- タスクの更新
- コメント
- 自動化のアップデート
- その他のワークフローの変更点

活動履歴を確認するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **Artifacts**&gt;**Activities**へ行ってください。
6. 必要に応じてアクティビティ履歴をフィルタリングしてください。
7. 詳細を確認するには活動項目を選択してください。

### 類似の事例を確認する

**類似ケース** ページを利用して、類似のアラートやエンティティに基づく現在のケースに似た他のインシデントケースを閲覧してください。 これらのケースは、調査の方向付けに役立つより広い背景を提供します。 似たようなケースがどのように扱われたかを見直したり、繰り返されるパターンを探したりすることができます。

**類似性理由**欄は、各ケースがリストに表示される理由を示し、共有されたアラート数やエンティティ数も含まれます。

未解決のインシデント ケースから類似するケースを確認するには:

1. **成果物**&gt;**類似ケース**をご覧ください。
2. **類似性理由**欄を確認して、各ケースに共有アラート、共有エンティティ、またはその両方があるかどうかを確認してください。
3. 類似理由にカーソルを合わせると、共有されたアラートやエンティティが表示されます。

### 添付ファイルを確認

添 **付** タブを使って、インシデントケースに追加されたファイルを確認してください。 添付ファイルは、調査、引き継ぎ、または事後のレビューのための支援文脈を提供します。

添付ファイルの確認:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **コメントと添付ファイル**を選択してください。
6. **添付**タブを選択してください。
7. 事件事件に添付されたファイルを確認してください。
8. 添付ファイルを選択して詳細をご覧ください。

さらに詳しく確認するために添付ファイルをダウンロードすることも可能です。

添付ファイルの追加または削除に関する情報は、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases#add-comments-and-attachments)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-incidents"} -->
## Microsoft Defenderポータル(Legacy)でのインシデントを調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents
- Service: defender-xdr
- Article date: 2026-11-04
- Summary: さまざまな Defender サービスやその他の Microsoft セキュリティ製品 (Microsoft Sentinel など) の相関シグナルから、さまざまな資産に関するインシデントを調査します。

重要

この記事の一部の情報は、プレリリースされた製品に関連しており、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

注:

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨される調査体験については、[Microsoft Defenderポータルの「インシデントケースを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)する」をご覧ください。

Microsoft Defender ポータルでは、すべての資産からインシデントに関連するアラート、資産、調査、証拠が表示され、攻撃の幅全体を包括的に確認できます。

インシデント内では、アラートを分析し、その意味を理解し、効果的な修復計画を作成できるように証拠を収集します。

### 初期調査

詳細を確認する前に、プロパティとインシデントの攻撃ストーリー全体を見てみましょう。

まず、インシデント行を選択しますが、インシデント名は選択しません。 優先度評価、優先度スコアに影響する要因、インシデントの詳細、推奨されるアクション、関連する脅威など、インシデントに関する重要な情報が表示された概要ウィンドウが開きます。 ペインの上部にある上矢印と下矢印を使用して、インシデント キュー内の前または次のインシデントに移動します。

[Image: Microsoft Defender ポータルでのインシデントの選択]

ここから、[ **インシデント ページを開く**] を選択できます。 これにより、アラート、デバイス、ユーザー、調査、証拠の完全な攻撃ストーリー情報とタブが表示されるインシデントのメイン ページが開きます。 インシデント キューからインシデント名を選択して、インシデントのメイン ページを開くこともできます。

### 攻撃シナリオ

攻撃ストーリーは、同じタブで攻撃の完全なストーリーを表示しながら、攻撃をすばやく確認、調査、修復するのに役立ちます。攻撃ストーリーを使用すると、エンティティの詳細を確認し、コンテキストを失うことなくファイルの削除やデバイスの分離などの修復アクションを実行できます。

次のビデオでは、攻撃のストーリーについて簡単に説明します。

攻撃ストーリー内で、アラート ページとインシデント グラフを見つけることができます。

インシデント アラート ページには、次のセクションがあります。

- アラート ストーリー。次のものが含まれます。

    - どうしたのですか
    - 実行された処理
    - 関連イベント
- 右側のウィンドウのアラート プロパティ (状態、詳細、説明など)

すべてのアラートに、[ **アラート ストーリー** ] セクションに一覧表示されているすべてのサブセクションがあるわけではありません。

このグラフは、攻撃の完全な範囲、攻撃が時間の経過と同時にネットワークを通じてどのように広がっているか、攻撃が開始された場所、攻撃者がどれだけ遠くまで行ったかを示しています。 攻撃の一部であるさまざまな疑わしいエンティティを、ユーザー、デバイス、メールボックスなどの関連資産に接続します。

グラフから、次のことができます。

- アラートとグラフ上のノードを、時間の経過に沿って発生した順に再生し、攻撃の時系列を把握します。

    [Image: 攻撃ストーリー グラフ ページのアラートとノードの再生を示すスクリーンショット。]
- エンティティ ウィンドウを開き、エンティティの詳細を確認し、ファイルの削除やデバイスの分離などの修復アクションに対処できます。

    [Image: 攻撃ストーリー グラフ ページのエンティティの詳細のレビューを示すスクリーンショット。]
- 関連するエンティティに基づいてアラートを強調表示します。
- デバイス、ファイル、IP アドレス、URL、ユーザー、電子メール、メールボックス、またはクラウド リソースのエンティティ情報を検索します。

#### 探しに行く

***go hunt*** アクションでは[、高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-go-hunt)機能を使用して、エンティティに関する関連情報を検索します。 *go hunt* クエリは、調査中の特定のエンティティに関連するすべてのイベントまたはアラートについて、関連するスキーマ テーブルをチェックします。 エンティティに関する関連情報を見つけるには、次のいずれかのオプションを選択します。

- 使用可能なすべてのクエリを表示する - 調査中のエンティティの種類に対して使用可能なすべてのクエリを返します。
- [すべてのアクティビティ] – エンティティに関連付けられているすべてのアクティビティを返し、インシデントのコンテキストを包括的に表示します。
- 関連アラート – 特定のエンティティに関連するすべてのセキュリティ アラートを検索して返します。そのため、情報を見逃す必要はありません。
- すべてのユーザーの異常 (プレビュー) – 過去 30 日間のユーザーに関連付けられているすべての異常を返し、インシデントに関連する可能性がある異常な動作を特定するのに役立ちます。 このオプションは、[Microsoft Sentinel User and Entity Behavior Analytics (UEBA)](https://learn.microsoft.com/ja-jp/azure/sentinel/identify-threats-with-entity-behavior-analytics) を有効にした場合に限り、ユーザー エンティティでのみ利用できます。

[Image: 攻撃ストーリーのデバイスで Go Hunt オプションが選択されているスクリーンショット。]

結果を選択し、[インシデントにリンク] を選択すると、結果のログまたはアラート *をインシデントに*リンクできます。

[Image: Go ハント クエリの結果でインシデント へのリンクオプションを強調表示する]

設定した分析ルールによってインシデントまたは関連するアラートが作成された場合は、[ ***クエリの実行*** ] を選択して、他の関連する結果を表示することもできます。

#### 影響範囲分析

ブラスト半径分析は、インシデント調査エクスペリエンスに統合された高度なグラフ視覚化です。 Microsoft Sentinel データ レイクとグラフ インフラストラクチャに基づいて構築され、選択したノードから定義済みの重要なターゲットへの伝達パスを示す対話型グラフが生成され、ユーザーのアクセス許可にスコープが設定されます。

注:

爆発半径解析は、攻撃パス分析を拡張し、置き換えます。

ブラスト半径グラフは、インシデント ページのプリブリーチ情報と侵害後情報の両方の一意の統合ビューを提供します。 インシデント調査中に、アナリストは侵害の現在の影響と、1 つの統合グラフで将来の影響を確認できます。 インシデント グラフに統合されているため、ブラスト半径グラフを使用すると、セキュリティ チームはセキュリティ インシデントの範囲をより迅速に理解し、防御対策を強化して広範な被害の可能性を減らすことができます。 ブラスト半径分析は、アナリストが高い評価を受けたターゲットに対するリスクをより適切に評価し、ビジネスへの影響を理解するのに役立ちます。

ブラスト半径グラフを使用するには、次の前提条件が必要です。

- Microsoft Sentinel Data Lake にオンボードする必要があります。 この機能は、2026年9月23日以前にSentinelデータレイクにオンボーディングした顧客に利用可能です。
- 露出管理 (読み取り) のアクセス許可以上。 詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC) を使用してアクセス許可を管理する](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#manage-permissions-with-microsoft-defender-xdr-unified-role-based-access-control-rbac)」を参照してください。

重要

攻撃パスと爆発半径の特徴は、organizationの利用可能な環境データに基づいて計算されます。 グラフの値は、計算に使用できるデータが増えるにつれて増加します。 それ以上のワークロードを有効にしたり、重要な資産を完全に定義したりしない場合、ブラスト半径グラフは環境リスクを完全に表しません。 重要な資産の定義の詳細については、「重要な資産の [確認と分類](https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets)」を参照してください。

次の表は、さまざまなユーザー ロールのブラスト半径分析のユース ケースをまとめたものです。

| ユーザー ロール | ユースケース |
| --- | --- |
| セキュリティ アナリスト | 爆発半径分析を使用してインシデントを調査します。 侵害されたコンポーネントがグラフの中央に表示され、侵害された可能性のあるターゲットへのパスがすぐに表示されます。 このグラフは、インシデントの視覚的な直感的な理解を提供し、侵害の潜在的な範囲をすばやく学習するのに役立ちます。 ターゲットとパスに基づいて、対応をエスカレーションし、ターゲットに至るパス上のノードでインシデントを阻止、隔離、および封じ込めるためのアクションを実行できます。 |
| IT 管理者と SOC エンジニア | ブラスト半径分析を使用して、ビジネスへの影響と潜在的な損傷推定に基づいてリソースを動員します。 エンジニアは、直ちに注意を払う必要がある最も重大な脆弱性に優先順位を付けることができます。 エンジニアは、マップ上の脆弱性でマークされた複数のノードを調べることで、ブラスト半径の到達に基づいて必要なリソースをorganizationの重要なターゲットに事前に割り当てることができます。 エンジニアは、保護された内容と影響を明確に伝え、将来の潜在的な攻撃の影響をさらに軽減するために必要な追加の防御とネットワークセグメント化を計画し、優先順位を付けることができます。 |
| インシデント対応チーム | 動的なビジュアル インシデント マップを使用して、インシデントの範囲をすばやく特定し、グラフに示されているシステムに対してターゲットアクションを実行できるようにします。 |
| CISO またはセキュリティ リーダー | ブラスト半径機能を使用して、現在の状態を示し、目標とメトリック インジケーターを設定し、これを使用してコンプライアンス上の理由からレポートと監査を行います。 この機能を使用して、防御アクションと保護対策の投資の進行状況を追跡できます。 |

##### ブラスト半径グラフを表示する

[インシデント] ページの一覧からインシデントを選択すると、 **インシデント** に関連するエンティティと資産がグラフ ビューに表示されます。

コンテキスト メニューを開くノードを選択し、[ **ブラスト半径の表示**] を選択します。 ブラスト半径パスが見つからない場合は、メニュー項目に[ **ブラスト半径が見つかりません]と表示されます**。

グループ内の 1 つのノードのブラスト半径を表示するには、グリッドの上にある **[グループ解除** ] トグルを使用して、すべてのノードを表示します。

[Image: ブラスト半径のコンテキスト メニュー項目を示すスクリーンショット。]

8 つの最上位の攻撃パスを示す新しいグラフ ビューが読み込まれます。 グラフの上にある [完全なブラスト半径リストを表示] を選択すると、右側のパネルにパス **の完全な一覧** が表示されます。 到達可能なターゲットの一覧から、一覧表示されているターゲットのいずれかを選択して、パスをさらに探索できます。 右側のパネルには、エントリ ポイントからこのターゲットへの潜在的なパスが表示されます。 一部のノードには、パスが関連付けられていない場合があります。

[Image: ブラスト半径グラフを示すスクリーンショット。]

ブラスト半径グラフのノードとエッジに使用されるアイコンの説明については、「[Microsoft Defenderのグラフと視覚化](https://learn.microsoft.com/ja-jp/defender-xdr/understand-graph-icons)について」を参照してください。

[ **ブラスト半径の一覧を表示** ] を選択すると、ターゲット アセットの一覧が表示されます。 一覧からターゲット 資産を選択して、その詳細と潜在的な攻撃パスを表示します。 接続でバッジを選択すると、接続の詳細が表示されます。

パスが同じ種類のグループ化されたターゲットにつながる場合は、ターゲットへの個別のパスを表示するには、グループ化されたアイコンを選択します。 右側のパネルが開き、グループ内のすべてのターゲットが表示されます。 左側の [チェック] ボックスを選択し、上部の **[展開**] ボタンを選択すると、各ターゲットとそのパスが個別に表示されます。

[Image: ブラスト半径の一覧を示すスクリーンショット。]

ブラスト半径グラフを非表示にし、ノードを選択し、[ **ブラスト半径を非表示]** を選択して元のインシデント グラフに戻ります。

##### 制限事項

ブラスト半径グラフには、次の制限事項が適用されます。

- **パスの長さの制限事項 (分析の範囲):** ブラスト半径グラフの長さの計算は、ソース ノードから最大 7 ホップにバインドされます。 爆発半径は、完全な攻撃範囲の近似値です。 ホップの最大数は、環境によって異なります。

    - クラウドの 5 ホップ
    - オンプレミス向けの 5 ホップ
    - ハイブリッドの 3 ホップ
- **データの鮮度:** 組織の環境で発生した変更がブラスト半径グラフに反映されるまでに、遅延が生じる可能性があります。 この間、モデルが不完全である可能性があります。
- **使用可能なパス:** ブラスト半径グラフには、可能なパスが表示されます。 攻撃者が表示されたすべての経路をたどることを保証するものではありません。
- **既知の攻撃ベクトル:** グラフは既知の攻撃ベクトルに依存しています。 攻撃者がまだモデル化されていない新しい横移動や新しい手法を見つけた場合、ブラスト半径グラフには表示されません。
- **ユーザー スコープ:** 表示されるグラフは、表示ユーザーに許可されているスコープに基づいています。 グラフには、定義された RBAC とスコープ設定に基づいてユーザーのスコープが設定されているノードとエッジのみが表示されます。 スコープ外のノードまたはエッジを含むパスは表示されません。
- **アイランド ノード:** データが収集されてからブラスト半径の計算までの間に発生する変更により、接続されていないノードがグラフに表示される場合があります。

#### インシデントの詳細

インシデントの詳細は、インシデント ページの右側のウィンドウで表示できます。 インシデントの詳細には、インシデントの割り当て、ID、分類、カテゴリ、および最初と最後のアクティビティの日時が含まれます。 また、インシデント、影響を受けた資産、アクティブなアラート、および該当する場合は関連する脅威、推奨事項、中断の概要と影響の説明も含まれます。 インシデントの説明が強調表示されているインシデントの詳細の例を次に示します。

[Image: 説明が強調表示されているインシデントの詳細の例。]

インシデントの概要については、インシデントの説明を参照してください。 場合によっては、インシデントの最初のアラートがインシデントの説明として使用されます。 この場合、説明はポータルにのみ表示され、アクティビティ ログ、高度なハンティング テーブル、またはAzure portalのMicrosoft Sentinelには格納されません。

ヒント

Microsoft Sentinel顧客は、API または自動化を使用してインシデントの説明を設定することで、Azure portalで同じインシデントの説明を表示および上書きすることもできます。

#### インシデントグラフをフィルタリングし、フォーカスします

多数のアラートやエンティティを含む非常に大規模なインシデントに対してフィルターを使用するか、特定のエンティティを非表示にして複雑なインシデント グラフを簡略化します。 グラフを簡略化することで、最も重要なことに調査を集中できます。

**インシデント グラフをフィルター処理するには:**

1. インシデント グラフの上にある [ **フィルターの追加]** を選択します。
2. 次のいずれかの使用可能なフィルター条件を選択し、[ **追加**] を選択します。

    - **重大 度：** 重大度の高、中、または低のアラートを表示します。
    - **ステータス：** 新しい、進行中、または解決されたアラートを表示します。
    - **サービス ソース:**Microsoft Defender for Endpoint、Microsoft Defender for Identity、Office 365のMicrosoft Defenderなど、特定のサービスからのアラートを表示します。

    [Image: [フィルターの追加] オプションが強調表示されている Defender ポータルのインシデント グラフのスクリーンショット。]
3. 追加されたフィルター条件ごとに、フィルターする項目を選択し、[ **適用**] を選択します。

    [Image: Defender ポータルのインシデント グラフのスクリーンショット。重大度フィルターの追加が強調表示されています。]

    注:

    すべてのエンティティがフィルター処理されると、空の状態メッセージが表示されます。 関連するエンティティを表示するようにフィルターを調整します。

**特定のエンティティ型を非表示にするには:**

1. インシデント グラフの上にある **[エンティティの種類]** を選択します。
2. 非表示にするエンティティの種類 (ファイルやユーザーなど) をオフにします。 グラフは、これらのエンティティなしで再描画されます。

    [Image: [エンティティの種類] オプションが強調表示されている Defender ポータルのインシデント グラフのスクリーンショット。]

### アラート

[ **アラート** ] タブでは、インシデントに関連するアラートとその他の情報 (次の詳細など) のアラート キューを表示できます。

- アラートの重大度。
- アラートに関与したエンティティ。
- アラートのソース (Defender for Identity、Defender for Endpoint、Defender for Office 365、Microsoft Defender for Cloud Apps、アプリ ガバナンス アドオン)。
- アラートがリンクする理由。

[Image: Microsoft Defender ポータルのインシデントの [アラート] ウィンドウ]

既定では、アラートは時系列で表示されるため、時間の経過に伴う攻撃の再生方法を確認できます。 インシデント内でアラートを選択すると、Microsoft Defender XDRはインシデント全体のコンテキストに固有のアラート情報を表示します。

アラートのイベントを確認できます。その他のトリガーされたアラートが現在のアラートの原因となったもの、影響を受けるすべてのエンティティとアクティビティ (デバイス、ファイル、ユーザー、クラウド アプリ、メールボックスなど)。

[Image: Microsoft Defender ポータルのインシデント内のアラートの詳細。]

詳細については、「[アラートを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)」を参照してください。

注:

Microsoft Purview インサイダー リスク管理へのアクセスをプロビジョニングしている場合は、Microsoft Defender ポータルでインサイダー リスク管理アラートを表示および管理し、インサイダー リスク管理イベントを探すことができます。 詳細については、「[Microsoft Defender ポータルでインサイダー リスクの脅威を調査する](https://learn.microsoft.com/ja-jp/defender-xdr/irm-investigate-alerts-defender)」を参照してください。

### アクティビティ

[**アクティビティ**] タブには、インシデント内で発生するすべての手動および自動アクションの統合されたタイムラインが表示されます。 *配信元*、*カテゴリ*、*プロバイダー*、*トリガー*、*アクティビティの状態*、ポリシーの*状態*、*種類*、*ターゲット名*、*ターゲットの種類*、または*によって実行して*フィルター処理できます。 この情報には、 [アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#view-the-activity-log-of-an-incident)のサイド パネルとしてアクセスすることもできます。

[アクティビティ] タブを使用すると、アナリストはインシデントをトリアージして調査できます。 このプロセスには、人間と自動化されたシステムによって実行された主要な手順の特定、最近の変更 (タグ、マージ、重大度の更新など) の確認、コメントと引き継ぎの確認、サイド パネルでの詳細なメタデータの検査、自動化ルール、プレイブック、またはエージェントによって起動された自動化されたワークフローのフォローが含まれます。

[Image: [アクティビティ] タブが開いているインシデントのスクリーンショット。]

### 資産

[ **アセット** ] タブを使用して、すべての資産を 1 か所で簡単に表示および管理できます。この統合ビューには、デバイス、ユーザー、メールボックス、アプリが含まれます。

[資産] タブには、その名前の横に資産の合計数が表示されます。 [資産] タブを選択すると、各カテゴリ内の資産の数を含むさまざまなカテゴリの一覧が表示されます。

[Image: Microsoft Defender ポータルのインシデントに関する [資産] ページ]

#### デバイス

[ **デバイス]** ビューには、インシデントに関連するすべてのデバイスが一覧表示されます。

[Image: Microsoft Defender ポータルのインシデントの [デバイス] ページ]

一覧からデバイスを選択すると、選択したデバイスの管理に使用できるバーが開きます。 すばやくエクスポートしたり、タグを管理したり、自動調査を開始したりできます。

デバイスのチェックマークを選択すると、デバイス、ディレクトリ データ、アクティブなアラート、ログオンしているユーザーの詳細を表示できます。 デバイスの名前を選択して、Defender for Endpoint デバイス インベントリにデバイスの詳細を表示します。

[Image: Microsoft Defender ポータルの [資産] ページの [デバイス] オプション。]

デバイス ページから、すべてのアラート、タイムライン、セキュリティに関する推奨事項など、デバイスに関する追加情報を収集できます。 たとえば、[**タイムライン**] タブから、デバイスタイムラインをスクロールし、発生したアラートに散在する、コンピューターで観察されたすべてのイベントと動作を時系列で表示できます。

#### ユーザー

[ **ユーザー** ] ビューには、インシデントの一部またはインシデントに関連していると特定されたすべてのユーザーが一覧表示されます。

[Image: Microsoft Defender ポータルの [ユーザー] ページ。]

ユーザーのチェックマークを選択して、ユーザー アカウントの脅威、公開、連絡先情報の詳細を表示します。 ユーザー名を選択すると、追加のユーザー アカウントの詳細が表示されます。

追加のユーザー情報を表示し、インシデントのユーザーを管理する方法については、「 [ユーザーを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)する」を参照してください。

#### メールボックス

**[メールボックス]** ビューには、インシデントの一部またはインシデントに関連していると特定されたすべてのメールボックスが一覧表示されます。

[Image: Microsoft Defender ポータルのインシデントの [メールボックス] ページ。]

アクティブなアラートの一覧を表示するには、メールボックスのチェックマークを選択します。 メールボックス名を選択すると、Defender for Office 365の [エクスプローラー] ページに追加のメールボックスの詳細が表示されます。

#### アプリ

**[アプリ]** ビューには、インシデントの一部またはインシデントに関連すると特定されたすべてのアプリが一覧表示されます。

[Image: Microsoft Defender ポータルのインシデントの [アプリ] ページ。]

アプリのチェックマークを選択して、アクティブなアラートの一覧を表示します。 アプリ名を選択すると、Defender for Cloud Appsの [エクスプローラー] ページに追加の詳細が表示されます。

#### クラウド リソース

[ **クラウド リソース** ] ビューには、インシデントの一部またはインシデントに関連するすべてのクラウド リソースが一覧表示されます。

[Image: Microsoft Defender ポータルのインシデントの [クラウド リソース] ページ。]

クラウド リソースのチェックマークを選択して、リソースの詳細とアクティブなアラートの一覧を表示します。 [*クラウド リソース ページを開く*] を選択すると、追加の詳細が表示され、その詳細が Microsoft Defender for Cloud に表示されます。

### 調査

**調査**タブには、インシデント内のアラートによってトリガーされた[自動調査が](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)一覧化されています。 Microsoft Defender for Office 365 のアラートに関連付けられたインシデントについては、仕様により、このタブには Defender for Office 365 の調査が 0 件と表示されます。 他のワークロードからの調査も現れることがあります。

[Image: 調査タブのインシデントのスクリーンショットで、調査はゼロと表示されています。]

この変更は自動調査処理には影響しません。 Defender for Office 365アラートに関連する調査にアクセスするには、関連するアラートを選択してアラート詳細ペインを開き、その後調査リンクを選択してください。 調査証拠や団体は **「証拠と対応** 」タブに表示されます。保留中のアクションは **「推奨行動** 」タブに表示されます。

調査タブに調査が表示された場合は、詳細ページを開き、調査および是正状況を確認するために選択してください。

[ **調査グラフ** ] タブには、次の情報が表示されます。

- 組織内の影響を受ける資産へのアラートの関連付け。
- どのエンティティがどのアラートに関連し、それらが攻撃のストーリーの一部であるかを示します。
- インシデントに関するアラート。

調査グラフは、攻撃の一部であるさまざまな疑わしいエンティティを、ユーザー、デバイス、メールボックスなどの関連資産と接続することで、攻撃の完全な範囲をすばやく理解するのに役立ちます。

詳細については、「[Microsoft Defender XDRでの自動調査と対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)」を参照してください。

### 証拠と対応

[ **証拠と応答** ] タブには、インシデント内のアラートでサポートされているすべてのイベントと疑わしいエンティティが表示されます。

[Image: Microsoft Defender ポータルのインシデントの [証拠と応答] ページ]

Microsoft Defender XDRは、アラート内のすべてのインシデントでサポートされているイベントと疑わしいエンティティを自動的に調査し、重要なメール、ファイル、プロセス、サービス、IP アドレスなどに関する情報を提供します。 これにより、インシデント内の潜在的な脅威をすばやく検出してブロックできます。

分析された各エンティティは、判定 (悪意のある、疑わしい、クリーン) と修復状態でマークされます。 この情報は、インシデント全体の修復状態と、次に実行できる手順を理解するのに役立ちます。

#### 修復アクションの承認または拒否

修復状態が **[承認待ち]** のインシデントの場合は、修復アクションを承認または拒否したり、エクスプローラーで開いたり、[証拠と応答] タブからハントを実行したりできます。

[Image: Microsoft Defender ポータルのインシデントの [証拠と応答] 管理ウィンドウの [承認]\[拒否] オプション。]

### まとめ

[ **概要** ] ページを使用してインシデントの相対的な重要性を評価し、関連するアラートと影響を受けるエンティティにすばやくアクセスします。 [**概要]** ページでは、インシデントに関して注目すべき上位の点をスナップショット一目で確認できます。

[Image: Microsoft Defender ポータルのインシデントの概要情報を示すスクリーンショット。]

情報は、これらのセクションに編成されています。

| セクション | 説明 |
| --- | --- |
| アラートとカテゴリ | キル チェーンに対して攻撃がどのように進行したかを視覚的および数値的に表示します。 他の Microsoft セキュリティ製品と同様に、Microsoft Defender XDRは [MITRE ATT&CK™](https://attack.mitre.org/) フレームワークに合わせて調整されます。 アラートタイムラインには、アラートが発生した時系列の順序と、それぞれの状態と名前が表示されます。 |
| Scope | 影響を受けたデバイス、ユーザー、メールボックスの数を表示します。 リスク レベルと調査の優先順位の順にエンティティが一覧表示されます。 |
| アラート | インシデントに関連するアラートを表示します。 |
| 証拠 | インシデントの影響を受けるエンティティの数を表示します。 |
| インシデント情報 | タグ、状態、重大度など、インシデントのプロパティを表示します。 |

### 類似のインシデント

**類似インシデント**ページを利用して、類似のアラートやエンティティに基づいて現在のインシデントに似た他のインシデントを閲覧できます。 これらの事件は、調査の方向付けに役立つ、より大きな文脈を提供します。 同様の事例がどのように処理されたかを見直したり、繰り返されるパターンを探したりすることができます。

**類似の理由**欄は、各インシデントがリストに表示される理由を示しています。 類似理由にカーソルを合わせると、共有されたアラートやエンティティが表示されます。

[Image: Microsoft Defender ポータルのインシデントの [類似インシデント] タブを示すスクリーンショット。]

ヒント

**Defender Boxed** は、過去 6 か月間または 1 年間のorganizationのセキュリティの成功、改善、対応アクションを示す一連のカードで、毎年 1 月と 7 月の期間限定で表示されます。 [Defender Boxed](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#defender-boxed) のハイライトを共有する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-non-human-identities"} -->
## Microsoft Defenderにおける非人間アイデンティティ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities
- Service: microsoft-defender-for-identity
- Article date: 2026-09-28
- Summary: Microsoft Defenderにおける非人間のアイデンティティについて学びましょう。OAuthアプリ、サービスアカウント、SaaSアプリ、アイデンティティタイプ、そしてそれらの調査方法などです。

人間以外の ID は、直接的な人間の相互作用なしで動作するアカウントとアプリケーションです。 Microsoft Defenderでは、人間以外の ID には、Microsoft Entra IDに登録されているサービス プリンシパル、Active Directory サービス アカウント、および Google ワークスペースと Salesforce に接続されている OAuth アプリが含まれます。 多くの場合、これらの ID には特権が昇格され、機密性の高いリソースにアクセスするため、セキュリティ監視の優先順位になります。

Microsoft Defender ポータルの ID インベントリから、人間以外の [ID を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)表示および調査できます。

[Image: Defender ポータルの [人間以外の ID] ページを示すスクリーンショット。]

### 行動につながるインサイト

実行可能なインサイトは、非人間アイデンティティのインベントリの上部に表示されます。 インサイトを選択して、確認が必要なアイデンティティに絞り込みます。

| インサイト | Description | 利用可能対象 |
| --- | --- | --- |
| **新しいアイデンティティ** | 過去30日以内に追加された身分。 | Microsoft 365 |
| **高い特権を持つ ID** | データへのアクセスや重要な設定の変更を可能にする強力な権限を持つアイデンティティ。 Salesforce の場合は、許可されたアクセス許可が **[高**] に分類されている接続済みアプリと外部クライアント アプリ (ECA) が含まれます。 | Microsoft 365、Google ワークスペース、Salesforce |
| **リスクの高いアイデンティティ** | リスク スコアの高い ID | Microsoft 365、Google ワークスペース、Salesforce |
| **未使用のID** | 過去90日間以内にサインインしていないIDです。 Salesforce の場合は、最後に使用した日付に基づいて 90 日を超えて使用されていない接続済みアプリと ECA が含まれます。 | Microsoft 365、Google ワークスペース、Salesforce |
| **過剰な特権的アイデンティティ** | 未使用の権限を持つアイデンティティ。 | Microsoft 365 |
| **外部の未検証出版社からのアイデンティティ** | 外部の未認証パブリッシャーテナントから生まれたアイデンティティ。 | Microsoft 365 |
| **AIエージェントによる使用** | AIエージェントプラットフォームによって使用されていると特定されたアイデンティティ。 | Microsoft 365 |

### 非人間 ID の種類

Microsoft Defenderは、非人間 ID を次のカテゴリに整理し、それぞれが ID インベントリのタブとして表示されます。

- **Entra ID**: Microsoft Entra ID に登録されているサービス プリンシパル。 これらのアプリは、OAuth を使用して認証し、Microsoft Graph やその他の API を介してリソースにアクセスします。
- **Active Directory**: オンプレミスの Active Directoryからのサービス アカウント。 これらの特殊なアカウントは、アプリケーション、サービス、自動化されたタスクを実行し、多くの場合、昇格された特権を持ちます。
- **Google ワークスペース: Google ワークスペース**を介して接続された OAuth アプリ。 ユーザーは、Google ワークスペース リソースへのさまざまなレベルのアクセス権を持つこれらのアプリを承認します。
- **Salesforce: Salesforce** を介して接続された OAuth アプリ。 インベントリには、接続アプリと外部クライアントアプリ(ECA)の両方が含まれています。

### ID の詳細を調査する

ID の種類ごとに、インベントリに異なる列、フィルター、および詳細タブが表示されます。 インベントリ フィールドと ID の詳細については、次の記事を参照してください。

- **Entra ID、Google ワークスペース、Salesforce OAuth アプリ**: インベントリ列、フィルター オプション、ID の詳細については、「[アプリ ガバナンスを使用してアプリの詳細を表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)」を参照してください。
- **Active Directory サービス アカウント**: インベントリ列、接続、分類ルールについては、「 [サービス アカウントの調査と保護](https://learn.microsoft.com/ja-jp/defender-for-identity/service-account-discovery)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-respond-container-threats"} -->
## Microsoft Defender ポータルでコンテナーの脅威を調査して対応する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-respond-container-threats
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルのクラウド調査と対応アクションを使用して、コンテナーの攻撃と脅威を調査して対応します。

重要

この記事の一部の情報は、リリース前の製品に関連しており、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここに提供される情報に関して、明示または黙示を問わず一切の保証を行いません

Microsoft Defenderポータルは、セキュリティチームがコンテナ脅威をほぼリアルタイムで調査し対応するのを支援します。 クラウドネイティブの対応アクション、調査ログ、攻撃経路解析を一か所に統合しています。

組織はAzure Kubernetes Service (AKS)、Google Kubernetes Engine(GKE)、Amazon Elastic Kubernetes Service(EKS)などのプラットフォーム上でコンテナとKubernetesを使用しています。 採用が進むにつれて、攻撃対象面も拡大します。 脅威アクターは悪意のある目的でコンテナを標的にすることができます。

セキュリティオペレーションセンター(SOC)アナリストは、ほぼリアルタイムのアラートでコンテナ脅威を追跡できます。 彼らはワンクリックでコンテナポッドを隔離または終了させることが可能です。

アナリストはインシデントグラフ内で関連活動を探し出し、攻撃の全容を把握することもできます。 インシデントグラフ上の攻撃経路は、セキュリティチームが脆弱な経路を特定し、侵害を防ぐのに役立ちます。 脅威分析レポートは、アクティブなコンテナ脅威をカバーし、対応や予防のステップを提供します。

### 前提条件

AKS、EKS、GKEプラットフォームのユーザーは、Microsoft Defenderポータルでクラウド対応アクション、調査ログ、攻撃経路を利用するために以下のライセンスが必要です。

| 必要なライセンス | アクション |
| --- | --- |
| [コンテナーのMicrosoft Defender](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-containers-introduction) | コンテナー関連のアラートを表示する 高度なハンティングでの調査用にコンテナー関連データを表示する ポッドを隔離する ポッドを終了するポッドのアクセスを制限する |
| [クラウド セキュリティ体制管理のMicrosoft Defender](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-cloud-security-posture-management) | インシデント グラフで攻撃パスを表示する |
| [Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot) | ガイド付き応答を表示して適用し、コンテナーの脅威を調査して修復する |

Microsoft Defender ポータルのクラウド応答アクションには、コンテナー コンポーネントに対して次のMicrosoft Defenderが必要です。

- Defender センサー
- Kubernetes API アクセス

詳細については、「[コンテナー コンポーネントのMicrosoft Defenderを構成する」](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-containers-enable)を参照してください。

#### ネットワーク ポリシーの要件

**ポッドの分離**と**ポッドアクセスの制限**応答アクションでは、Kubernetes クラスター バージョン 1.27 以降がサポートされています。 次のネットワーク プラグインも必要です。

| ネットワーク プラグイン | 最小バージョンが必要 |
| --- | --- |
| Azure-NPM | 1.5.34 |
| Calico | 3.24.1 |
| 繊毛 | 1.13.1 |
| AWS-node | 1.15.1 |

**ポッドの分離**と**ポッドアクセスの制限**の応答アクションには、Kubernetes クラスターのネットワーク ポリシー強制機能が必要です。 次のドキュメントでは、プラットフォームに応じてネットワーク ポリシーをインストールしてチェックする方法に関する具体的な手順を示します。

- Azure Kubernetes Service: [AKS のネットワーク ポリシーを使用してポッド間のトラフィックをセキュリティで保護する](https://learn.microsoft.com/ja-jp/azure/aks/use-network-policies)
- Google Kubernetes Engine: [ネットワーク ポリシーを使用してポッドとサービス間の通信を制御する](https://cloud.google.com/kubernetes-engine/docs/how-to/network-policy)
- Amazon Kubernetes エンジン: [Kubernetes ネットワーク ポリシーを使用してポッド トラフィックを制限する](https://docs.aws.amazon.com/eks/latest/userguide/cni-network-policy.html)

ネットワークプラグインがサポートされているかを確認するには、プラットフォームのCloud Shellにアクセスしてネットワークプラグインチェックコマンドを実行してください。 詳細な手順については、この記事の後半にある 「問題のトラブルシューティング 」をご覧ください。

**ポッドの終了**対応アクションは、ネットワーク ポリシーの有無に関係なく機能します。

### 必要なアクセス許可

レスポンスアクションを使用するには、Microsoft Defender unified RBAC内の以下のMicrosoft Defender for Cloud権限が必要です:

| 権限名 | レベル |
| --- | --- |
| アラート | 管理 |
| 応答 | 管理 |

これらのアクセス許可の詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)」を参照してください。

### コンテナーの脅威を調査する

Microsoft Defender ポータルでコンテナーの脅威を調査するには:

1. 左側のナビゲーション メニューの **[インシデントとアラート &gt; 調査 & 応答** ] を選択して、インシデントまたはアラート キューを開きます。
2. キューで **フィルター** を選択し、サービス ソースで **Microsoft Defender for Cloud &gt; Microsoft Defender for Containers** を選択します。 [Image: コンテナー関連のインシデントを表示するようにフィルター処理されたインシデント キュー。]
3. インシデント グラフで、調査する必要があるポッド/サービス/クラスター エンティティを選択します。 **Kubernetes サービスの詳細**、**Kubernetes ポッドの詳細**、**Kubernetes クラスターの詳細**、または**コンテナー レジストリの詳細**を選択して、サービス、ポッド、またはレジストリに関する関連情報を表示します。

[脅威分析レポートは](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics) 、コンテナを標的としたアクティブな脅威アクター、新しい攻撃手法、一般的なコンテナ脅威についてアナリストが理解するのに役立ちます。 これらのレポートは、Microsoftのセキュリティ研究者による脅威インテリジェンスを使用しています。

これらのレポートにアクセスするには、 **Threat Intelligence &gt; Threat analytics** にアクセスしてください。 また、インシデントページから報告書を開くこともできます。 インシデント側の**「関連脅威**」の「**脅威分析レポート**を見る」を選択します。

[Image: インシデント ページから脅威分析レポートを表示する方法を強調表示します。]

各報告書には、緩和、回復、予防のためのステップが含まれています。 SOCチームはこの情報を活用してコンテナ攻撃から環境を守ることができます。 こちらはコンテナ攻撃に関する報告の例です。

[Image: コンテナー攻撃の脅威分析レポートのサンプル ページ。]

### コンテナーの脅威に対応する

ポッドが侵害または悪意があると判断したら、ポッドの **分離**、 **アクセスの制限**、または **終了** を行うことができます。 インシデント グラフでポッドを選択し、[ **アクション]** に移動して、使用可能な応答アクションを表示します。 これらの応答アクションは、エンティティ側ペインにも表示されます。

[Image: インシデント内のクラウド応答アクションを強調表示する。]

調査が完了したら、分離からの解放アクションを使用して **ポッドを分離から解放** できます。 このオプションは、分離ポッドのサイド ウィンドウに表示されます。

すべての対応 [アクションはアクションセンター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)で確認できます。 反応アクションを選択すると、影響を受ける主体、アクションの時刻、コメントなどの詳細が表示されます。 分離ポッドの場合、 **分離からの解放** アクションは、[アクション センターの詳細] ウィンドウでも使用できます。

[Image: アクション センターに一覧表示されているクラウド応答アクションのサンプル。]

### コンテナー関連のアクティビティを探す

インシデントグラフの **Go hunt** アクションを使ってコンテナ攻撃の全範囲を見つけてください。 このアクションは、インシデントに関連するすべてのプロセスイベントや活動を表示します。

[Image: インシデント グラフで Go ハント アクションを強調表示します。]

[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)ページで、**CloudProcessEvents**と**CloudAuditEvents**のテーブルを使ってコンテナアクティビティを検索してください。

[CloudProcessEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudprocessevents-table)テーブルは、Azure Kubernetes Service、Amazon Elastic Kubernetes Service、Google Kubernetes Engineなどのマルチクラウドプラットフォームからのプロセスイベントを一覧にしています。

[CloudAuditEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudauditevents-table)のテーブルは、Microsoft Defender for Cloudが保護するプラットフォームからのクラウド監査イベントを一覧にしています。 また、Kubernetesイベントの詳細を含むKubeauditのログも含まれています。

### 問題を診断して解決する

以下のトラブルシューティングガイドは、コンテナ脅威の調査や対応時に直面する可能性のある問題に対応します。

#### ポッドの分離またはポッドアクセスの制限の応答アクションは使用できません

ポッドの分離またはポッドのアクセスの制限アクションが淡色表示されている場合は、選択したアクションを実行するために必要なアクセス許可があることを確認します。 正しい権限を持っているかを確認するために、「 応答アクションの必要権限 」を参照してください。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC) のアクセス許可」](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)を参照してください。

#### ポッドの分離またはポッドアクセスの制限アクションが失敗しました

分離ポッドやポッドアクセス制限の操作が失敗した場合は、以下の点検を行います。

1. Kubernetes クラスターのバージョンを確認します。 ポッドの分離とポッドアクセスの制限アクションでは、バージョン 1.27 以降の Kubernetes クラスターがサポートされています。
2. 必要なネットワーク プラグインを使用していること、およびサポートされている最小バージョンと一致していることを確認します。 プラグインをチェックするには、プラットフォームのCloud Shellにアクセスし、コマンドを実行してネットワーク プラグインをチェックします。
3. ターゲット ポッドが有効またはアクティブな状態であることを確認します。

プラットフォームに基づいて次の手順に従って、Cloud Shellにアクセスし、ネットワーク プラグインをチェックする方法について説明します。

*Microsoft Azure 上の*

1. Azure portalにサインインし、クラスターに移動します。
2. [ **重要な** 情報] の上にある [ **接続** ] ボタンを選択し、指示に従います。
3. ブラウザーの下部にCloud Shellが開きます。 コマンド ライン インターフェイスで、次のコマンドを実行して、ネットワーク プラグインをチェックします。

>
> kubectl get pods --all-namespaces -o json |jq -r '.items[].metadata.labels["k8s-app"]' |uniq |grep -E 'azure-npm|calico-node|cilium|aws-node' |head -n 1

結果は、ネットワーク ポリシー要件で指定されたプラグインのいずれかをメンションする必要があります。 空の行は、サポートされているプラグインがインストールされていないことを意味します。

*Google クラウド プラットフォームで*

1. Google Cloud Portal でクラスターを移動します。
2. クラスターの名前の上にある [ **接続** ] を選択します。 表示される小さなウィンドウで、次のコマンドをコピーし、ローカル ターミナルで実行します。

>
> kubectl get pods --all-namespaces -o json |jq -r '.items[].metadata.labels["k8s-app"]' |uniq |grep -E 'azure-npm|calico-node|cilium|aws-node' |head -n 1
3. [**Cloud Shellで実行**] を選択して、ブラウザーの下部で開くシェル セッションを実行することもできます。 インターフェイスのコマンドをコピーして、ネットワーク プラグインをチェックできます。

結果は、ネットワーク ポリシー要件で指定されたプラグインのいずれかをメンションする必要があります。 空の行は、サポートされているプラグインがインストールされていないことを意味します。

*アマゾン ウェブ サービス*

1. AWS Cloud Portal でクラスターに移動します。
2. 右上隅にある **[CloudShell** ] を選択します。 ブラウザーの下部にCloud Shell セッションが開きます。これにより、AWS リソースを管理するためのコマンドライン インターフェイスが提供されます。
3. 次のコマンドを実行して、クラスターに接続します。

>
> aws eks --region &lt;クラスターリージョン&gt; update-kubeconfig --name &lt;クラスター名&gt;\*\*

    注:

    Calico プラグインと Cilium プラグインに対して aws-node が削除または無効になっていることを確認します。

#### ポッドの終了アクションが失敗しました

ターゲット ポッドの状態がアクティブまたは有効であることを確認する必要があります。 ポッドがアクティブかどうかをチェックするには、Cloud Shellで次のコマンドを実行します。

>
> kubectl get pod &lt;pod-name&gt;
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/investigate-users"} -->
## ID を調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users
- Service: microsoft-defender
- Article date: 2026-11-09
- Summary: Microsoft Defenderの [ID] ページを使用する方法について説明します。 ユーザー ID を調査し、アラートを確認し、アクティビティのタイムラインを分析し、リンクされたアカウント全体のセキュリティ リスクを評価します。

Microsoft Defenderでは、**ID** はorganization内の人物またはエンティティを表します。 多くの場合、ユーザーは、オンプレミスの Active Directory、Microsoft Entra ID、SaaS アプリケーション、その他の IDP などのプロバイダー間で複数のアカウントを持っています。 Defender は、これらのアカウントを 1 つの ID に関連付ける。

各 ID にはプライマリ アカウントがあります。 複数のアカウントが ID に関連付けられている場合、Microsoft Defenderは 1 つのアカウントをプライマリとして指定し、ID レベルのプロファイルの詳細に使用します。

**[ID]** ページには、リンクされたアカウント間の ID の詳細、監視されたアクティビティ、アラート、公開が統合されているため、セキュリティ チームはリスクをすばやく評価し、侵害の可能性を判断し、環境全体の ID のアクセスを理解し、修復アクションで対応できます。 **[ID**] ページを開くには、Microsoft Defender ポータルの複数の領域から ID を選択します。

- ID インベントリ
- アラート キュー
- 個々のアラート ページ
- インシデントまたはデバイス
- 高度なハンティング結果
- アクティビティ ログ
- アクション センター

[ID] ページは、上部のセクションと一連のタブに編成されています。 上部のセクションには、組織の情報やタグなどの ID コンテキストが表示され、[ **アクション]** メニューが含まれています。 タブを使用して、概要の詳細、関連するアラート、およびより詳細な調査ビューを確認します。

- 組織情報: ID の役職、部署など。
- アカウント タグ: ID に関連付けられている Active Directory タグ

[Image: Microsoft Defender ポータルの Identity ページのスクリーンショット。]

### ID アクション

[ **概要** ] ページで、[ **アクション]** メニューを使用して、ID に対する修復アクションをトリガーします。 アクションは、ID に関連付けられているアカウントに適用され、オンプレミスの Active Directory、Microsoft Entra ID、ID およびアクセス管理 (IAM) システム、SaaS アプリにまたがる、有効になっているコネクタによって異なります。 使用可能なアクションには、アカウントの無効化または有効化、セッションの取り消し、パスワードの変更の強制、ユーザーの侵害のマークなどがあります。 その ID のアカウント設定を表示することもできます。

修復アクションの完全な一覧と、それをサポートする ID プロバイダーおよび接続されたアプリについては、「[Microsoft Defender の ID 修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#supported-actions)」を参照してください。

[Image: アイデンティティ操作メニューが表示されているアイデンティティページのスクリーンショット。]

### [概要] タブ

[**概要**] タブには、アナリストがリスクをすばやく評価し、より深い調査が必要かどうかを判断するのに役立つ高度なスナップショットが用意されています。

[概要] タブには、次のセクションが含まれています。

- エンティティの詳細
- インシデントと警告
- 関連付けられている対話型ログオン デバイス

##### エンティティの詳細

[エンティティの詳細] パネルには、次のような主要な ID 情報と調査シグナルが要約されています。

- Microsoft Entra ID属性と連絡先情報
- 保護とユーザーの脅威の兆候
- 最初に表示されたタイムスタンプと最後に表示されたタイムスタンプ
- ID がサインインしたデバイスの数
- リンクされたユーザー アカウント、デバイス、およびグループ メンバーシップ
- 重大度別にグループ化された関連アラートとインシデント

その他の詳細は、有効なサービスと機能に応じて表示されます。 例:

- Microsoft Defender でアイデンティティセキュリティ機能を持つ環境では、以下を確認できます:
    - Active Directory アカウント制御フラグ (パスワードの有効期限切れなし、アカウント ロック状態など)
    - ID の報告階層における位置を示す組織ツリー。
- (プレビュー)[Microsoft Purview インサイダー リスク管理](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-solution-overview)環境では、ユーザーのインサイダー リスクの重大度を確認し、ユーザー ページでユーザーの疑わしいアクティビティに関する分析情報を得ることができます。 **インサイダー リスクの重大度**を選択して、ユーザーに関するリスク分析情報を表示します。
- (プレビュー)[Microsoft Sentinel User and Entity Behavior Analytics (UEBA)](https://learn.microsoft.com/ja-jp/azure/sentinel/identify-threats-with-entity-behavior-analytics)を備えた環境では、次を確認できます:
    - 過去 30 日間のユーザーの上位 3 つの UEBA 異常。
    - 事前構築された高度なハンティング クエリを起動し、[Microsoft Sentinel イベント] タブでユーザーに関連するすべての異常な動作を表示するためのリンク。

### [インシデントとアラート] タブ

[ **インシデントとアラート** ] タブには、サポートされている保持期間内に ID に関連するすべてのアラートとインシデントが一覧表示されます。 特定のアイテムの詳細な説明については、インシデント ページまたはアラート ページを参照してください。

[Image: Microsoft Defender の Identity ページの [インシデントとアラート] タブのスクリーンショット。]

### 組織タブで確認できます

**組織内での観測** タブには、環境全体のどこにどのように ID が現れるかが表示され、アナリストが影響範囲と潜在的なラテラル ムーブメントを把握するのに役立ちます。

[Image: Microsoft Defender の ID ページの「組織内で観察」タブのスクリーンショット。]

このタブには、次のものが含まれます。

| セクション | 説明 |
| --- | --- |
| アカウント | ID システム間で ID に関連付けられているすべてのアカウント (自動および手動で関連付けられたアカウントを含む)。 アナリストは、 [他の関連するアカウントを手動でリンク](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts)できます。 インジケーターは、どのアカウントがプライマリ アカウントであるかを示します。 |
| デバイス | その ID でサインインしているデバイス。 これは通常、最近のアクティビティを示しています。 |
| 場所 | サインインで確認された場所 |
| グループ | ID に関連付けられているグループ (使用可能な場合) |

#### プライマリ アカウント

各 ID には、異なる ID プロバイダーの複数の関連アカウントを含めることができます。 Microsoft Defenderは、1 つのアカウントをプライマリ アカウントとして識別し、そのアカウントのプロファイル値を表示名や役職などの ID レベルのフィールドに使用します。

Microsoft Defenderでは、内部相関ロジックを使用してプライマリ アカウントを決定します。

**アカウント**テーブルでは、プライマリアカウントは表示名の隣にあるプライマリアカウントのアイコンで識別されます。

### [リスク スコア] タブ

[ **リスク スコア** ] タブには、アラート アクティビティと、ロールの割り当てや秘密度分類などの ID 属性を組み合わせることで、ID のリスク レベルが要約されます。 このタブを使用して、ID のリスク スコアを理解し、要因を特定し、調査の優先順位を付けます。

| セクション | 説明 |
| --- | --- |
| **リスク概要** | 表示： <br>- ID の全体的なリスク スコア (0 から 100)<br>- その ID が組織内の他の ID と比べてどのパーセンタイルに位置するか<br>- ID に関連付けられている勘定科目セット<br>- 各Microsoft Entra アカウントのMicrosoft Entra IDリスク レベル (最終更新時刻を含む)。 Microsoft Entra ID リスク レベルを選択して、タイムラインの詳細を表示します<br>- 侵害される可能性<br>- 侵害を受けた場合の影響 |
| **侵害の可能性** | 確率重大度レベルを示し、各アカウント セットの MITRE ATT&CK キル チェーン ステージ (初期アクセス、永続化、特権エスカレーションなど) によるアラートを分解します。 |
| **侵害の影響** | ID の重要度レベル、分類 (グローバル管理者など)、Microsoft Entra Privileged Identity Management (PIM) ロールの割り当てに基づいて、潜在的な影響レベルを示します。 |
| **リスクトレンド** | 構成可能な期間 (30 日など) に対してリスク スコアがどのように変化したかを示す折れ線グラフ。 [**タイムラインに移動] を**選択して、アクティビティの完全なタイムラインを表示します。 |
| **侵害の可能性の詳細** | フィルター可能なアラート テーブルを含む MITRE ATT&CK カテゴリ間のアラート分布を示す棒グラフ。 **[アクティブなアラートのみ**] トグルを使用して、未解決のアラートに焦点を当てます。 アカウント セット、状態、またはキル チェーン ステージでフィルター処理します。 |

アクションを取って、そのアイデンティティのリスクをリセットすることができます。 詳細については、[Microsoft Defenderのアイデンティティ修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#supported-actions)をご覧ください。

注:

Microsoft Defender の ID リスクは、自動減衰ロジックを使用して SOC の優先順位付けを可能にします。 新しいリスク要因が検出されない場合、ID リスク スコアは時間の経過と同時に減少します。 Microsoft Entra IDは、独自のリスク レベルを個別に維持し、減衰を適用しません。 その結果、Entra リスクの更新時間が 30 日を超えると、対応する ID リスク スコアのない Entra リスク レベルが表示されることがあります。

### [タイムライン] タブ

**タイムライン**タブは、環境全体でIDに関連する活動やアラートを時系列で、オンプレミスの Active Directory、Microsoft Entra ID、IAMやその他のアイデンティティプロバイダー、SaaSアプリケーション、クラウド、エンドポイントなどで、アイデンティティ中心の活動やアラートを時系列で提供します。 Microsoft Defender に統合された Microsoft セキュリティツール(アイデンティティセキュリティ、エンドポイントセキュリティ、SaaS セキュリティ、Microsoft Sentinel など)からデータを集約します。

タイムラインはサインイン、監査イベント、リスクシグナル、適用された管理、条件付きアクセス評価とすべての作業負荷活動をまとめており、調査中の活動の順序を再構築し、イベントを関連付けることができます。 活動はアイデンティティレベルで相関しているため、タイムラインにはアイデンティティがアクターまたはターゲットであるイベントも含まれます。 これは、手動アカウントやポリシーベースの(カスタム)相関アカウントを含む、アイデンティティに紐づくすべてのアカウントをカバーしています。 重複イベントは削除されるため、同じ活動が二度表示されないようにします。例えば、サインインがEntra IDとクラウドアプリの両方のデータに表示されている場合、タイムラインはEntra IDのソースを優先します。

[Image: Microsoft Defender の Identity ページのタイムラインタブのスクリーンショット。]

#### タイムラインに表示されるアクティビティの種類

タイムラインでは、次のデータ型を使用できます。

- ユーザーが影響を受けたアラート
- Active Directory および Microsoft Entra ID のアクティビティ（Microsoft Entra へのサインインや Microsoft Graph のアクティビティ（監査）イベントを含む）
- Microsoft Entra IDのリスクシグナルと条件付きアクセス評価結果(インライン内)
- クラウド アプリ イベント
- デバイス ログオン イベント
- ディレクトリ サービスの変更
- 手動またはポリシーベースでカスタム関連付けされたアカウントに関連するアクティビティ

#### タイムラインに集約されたテーブル

このタイムラインは複数の高度な狩猟テーブルから引き出し、それらを一つのスキーマに正規化しています。 以下の表が識別式タイムラインの作成に用いられます。

- AlertInfo
- IdentityLogonEvents
- IdentityQueryEvents
- IdentityDirectoryEvents
- CloudAppEvents
- DeviceLogonEvents
- EntraIdSignInEvents
- GraphAPIAuditEvents

#### タイムラインスキーマ

タイムラインは異なるソーステーブルのイベントを統一されたスキーマに正規化します。 一部の列はデフォルトで表示されます。その他は **カスタマイズ列**から追加できます。 次の列を使用できます。

注:

フィールドは、そのイベントのソーステーブルに存在する場合のみ入力されます。 ソーステーブルにカラムの値が提供されていなければ、そのカラムはイベントの空となります。

| Column | タイプ | デフォルトで表示 | デフォルトでフィルタリング可能です |
| --- | --- | --- | --- |
| 時間 | 日時 | はい | はい |
| タイプ | エヌム(イベントまたはアラート) | はい | はい |
| Title | String | はい | はい |
| ソースプロバイダーアカウントID | String | はい | はい |
| アカウントの表示名 | String | はい | はい |
| ソース提供者 | String | はい | はい |
| IP アドレス | String | はい | はい |
| デバイス | String | はい | はい |
| リスク/重症度 | String | はい | はい |
| 場所 | String | はい | はい |
| 条件付きアクセス ポリシー | Dynamic | はい | いいえ |
| ソーステーブル | String | はい | いいえ |
| Sentinel ワークスペース | String | いいえ | いいえ |
| ターゲット | Dynamic | いいえ | 絞り込み不可 |
| セッション ID | String | いいえ | いいえ |
| 一意のトークン識別子 | String | いいえ | いいえ |
| 追加情報 | Dynamic | いいえ | 絞り込み不可 |
| ReportId | String | いいえ | いいえ |

#### イベント詳細ペイン

タイムラインでイベントを選択すると、イベントの詳細が表示されたサイドペインを開きます。 このパネルは情報をタブに整理します。 Microsoft Entra IDのサインインイベントでは、サインイン時に評価された条件付きアクセスポリシー(各ポリシー名、付与コントロール、結果(例:**成功**、**未適用**、**ブロック**)を表示する条件**付きアクセス**タブがあります。 これらの評価結果を確認することで、調査中に適用される管理策を理解するのに役立ちます。

[Image: Identity タイムライン上のサインインイベント詳細ペインのスクリーンショットで、条件付きアクセスポリシーの評価結果が表示されます。]

### [セキュリティに関する推奨事項] タブ

**セキュリティ推奨**タブには、アイデンティティセキュリティポスチャー管理(ISPM)によって特定されたアイデンティティ関連のポスチャー評価が表示されます。 これらの推奨事項では、ID のアカウント全体の構成ミスや危険な設定が強調表示され、推奨事項を選択すると、修復ガイダンスの Microsoft セキュア スコア の詳細が開きます。

[Image: Microsoft Defender の Identity ページの [セキュリティ推奨] タブのスクリーンショット。]

### [攻撃パス] タブ

**攻撃経路** タブでは、その ID が関与する、あるいはその ID につながる可能性のある横方向の移動経路を視覚化します。 これらの分析情報は、セキュリティ チームが悪用可能な関係を理解し、ID ベースの攻撃対象領域を減らすのに役立ちます。

### [ポリシー] タブ

[ **ポリシー]** タブには、ID に関連する ID 関連のセキュリティ ポリシーが、その属性、ロール、および監視されるアクティビティに基づいて表示されます。

このビューでは、ID に適用されるポリシーと、それらがアクセスまたはリスク評価にどのように影響するかを示すことで、調査コンテキストを提供します。 ポリシーは他の場所で管理されます。このタブは、アナリストがポリシーの適用をサインイン、アラート、調査結果と関連付けるのに役立ちます。

### Identity Explorer タブ

注:

[Id エクスプローラー] タブには、Microsoft Sentinel Data Lake ライセンスが必要です。

[**ID エクスプローラー**] タブでは[、ハンティング グラフ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph)を使用して、ID 攻撃パスと公開シナリオを対話型グラフとして視覚化します。 グラフには現在の ID が事前にシードされているため、ID が環境内の他のエンティティとどのように関連しているかをすぐに確認できます。

ID エクスプローラーを使用して、ID に関連する横移動パス、特権エスカレーション ルート、資格情報アクセス リスクを検出します。

[Image: アイデンティティ ページの Identity Explorer タブのスクリーンショット。そこには、アイデンティティノードと接続を含むエンティティリレーションシップマップが表示されています。]

#### 定義済みのシナリオを使用した検索

[ **定義済みのシナリオで検索** ] を選択して、ID に焦点を当てたクエリを実行します。 各シナリオは、1 つ以上の [MITRE ATT&CK](https://attack.mitre.org/) 手法に対応付けられており、特定の種類の ID リスクに焦点を当てています。

[Image: Identity Explorerの事前定義されたアイデンティティシナリオパネルのスクリーンショット。]

次の表では、ID エクスプローラーで使用できる定義済みの ID シナリオについて説明します。

| シナリオ | 説明 | MITRE テクニック |
| --- | --- | --- |
| **OAuth アプリケーションに対する権限を持つ同期済みの Entra ユーザー。これにより、特権サービス プリンシパルとしての認証が可能になる** | ユーザー操作なしでリソースにアクセスできる特権サービス プリンシパルとして機能する OAuth アプリケーション。 | 特権昇格、ラテラルムーブメント |
| **非特権ユーザーはセンシティブなユーザー/グループ(オンプレミス/クラウド)へ続くパスを持っています** | 機密性の高い ID へのパスを持ち、特権エスカレーションの可能性を示す特権のないユーザー。 | 特権昇格、ラテラルムーブメント |
| **重要デバイスへのRDPアクセスを持つサービスアカウント** | RDP 経由で重要なデバイスにリモートでアクセスできるサービス アカウント。侵害された場合に永続的なアクセス リスクが発生します。 | ラテラルムーブメント |
| **重要な資産への経路を持つKerberoast可能なユーザー** | 重要な資産への攻撃パスを持つ Kerberoastable ユーザーは、特権のエスカレーションにつながる可能性のあるオフライン パスワード攻撃を許可します。 | 特権のエスカレーション、資格情報へのアクセス |
| **クラウドリソースへの直接権限を持つ同期されたEntraユーザー** | 複数のクラウド リソースに対するハイブリッド アクセス許可を持ち、セキュリティ境界を破り、最小権限の原則に違反する Microsoft Entra ユーザー | ラテラルムーブメント |
| **クラウドリソースに直接アクセス権限を持つ外部 Entra ユーザー** | クラウド リソースに直接アクセスできる外部 ID。サードパーティのリスクとデータ公開の可能性を表します。 | ラテラルムーブメント |
| **ADドメインを侵害できる経路を持つ非特権ユーザー(DCSync)** | DCSync を介して Active Directory ドメインの完全な侵害を有効にするパスを持つ特権のないユーザー。 | 特権のエスカレーション、資格情報へのアクセス |
| **ドメイン管理者グループに到達できる非特権ユーザー(&lt;5ホップ)** | 5 つ未満の手順で Domain Admins グループにアクセスできる特権のないユーザー。 | 特権昇格、ラテラルムーブメント |
| **重要資産への経路を持つAS-REPロースト可能なユーザー** | AS-REP のロースト可能なアカウントには、オフラインでのパスワード解読を通じて攻撃可能な重要資産へのパスが含まれている。 | 特権のエスカレーション、資格情報へのアクセス |
| **複数のデバイスで公開されている非特権ユーザーアカウントは、重要な資産(オンプレミス/クラウド)に対してRDPログイン権限を持っています。** | RDP 経由で重要な資産にリモートでアクセスできる複数のデバイスで公開されている特権のないユーザー。 | 資格情報へのアクセス |

ハンティング グラフとその機能の詳細については、「ハンティング グラフを [使用して脅威を探す](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph)」を参照してください。

### [Microsoft Sentinel イベント] タブ

Microsoft Sentinelが Defender ポータルに接続されている場合、このタブには ID のMicrosoft Sentinel タイムラインが表示されます。 タイムラインには、ID に関連付けられたアラートが含まれます。これには、[**インシデントとアラート**] タブにもアラートが表示され、Microsoft Sentinelによって作成されたアラートも含まれます。 また、ID 情報、外部データ ソースからのアクティビティ イベント、Microsoft Sentinel の異常ルールによって検出された異常な動作を参照する、ブックマーク済みのハントも表示されます。

[Image: Microsoft Defender の Identity ページにある Microsoft Sentinel イベントタブのスクリーンショット。]

#### インサイト

**[分析情報**] セクションには、アナリストがより効率的に ID を調査できるように Microsoft セキュリティ研究者によって定義された調査クエリであるエンティティ分析情報が表示されます。 これらの分析情報は、サインイン アクティビティ、グループの変更、異常な動作などの主要なセキュリティ信号を自動的に強調表示し、結果をテーブルやグラフとして表示します。 インサイトは、Microsoft Sentinel と、それに接続されたデータ ソース（Microsoft Entra ID ログや、有効になっている場合は Microsoft Sentinel UEBA を含む）によって提供されます。

##### 分析情報の種類

次に示す分析情報の一部を示します。

- セキュリティ グループ メンバーシップに基づくユーザー ピア
- アカウント別のアクション
- アカウントに対するアクション
- ユーザーがクリアしたイベント ログ
- グループの追加
- Office の操作回数が異常に多い
- リソース アクセス
- 異常に高いAzureサインイン結果の数
- UEBA 分析情報
- Azure サブスクリプションに対するユーザー アクセス許可
- ユーザーに関連する脅威インジケーター
- ウォッチリストの分析情報 (プレビュー)
- Windows サインイン アクティビティ

##### 分析情報のデータ ソース

分析情報は、次のデータ ソースに基づいています。

- Syslog(Linux)
- SecurityEvent（セキュリティイベント）(Windows)
- AuditLogs (Microsoft Entra ID)
- SigninLogs (Microsoft Entra ID)
- OfficeActivity(Office 365)
- BehaviorAnalytics (Microsoft Sentinel UEBA)
- ハートビート (Azure モニター エージェント)
- CommonSecurityLog (Microsoft Sentinel)

##### 高度なハンティングの分析情報を調べる

分析情報をさらに調べるには、分析情報に付随するリンクを選択します。 リンクは、分析情報とその生の結果の基になるクエリを含む **[高度なハンティング** ] ページを開きます。 クエリを変更したり、結果をドリルダウンして調査を拡張したりできます。

[Image: インサイトクエリ付きの詳細ハンティング画面のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/irm-investigate-alerts-defender"} -->
## Microsoft Purview インサイダー リスク管理からの分析情報を使用して、Microsoft Defender ポータルでインサイダー リスクの脅威を調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/irm-investigate-alerts-defender
- Service: defender-xdr
- Article date: 2025-02-17
- Summary: Microsoft Purview インサイダー リスク管理からの分析情報を使用して、Microsoft Defender ポータルでインサイダー リスクの脅威を調査します。

重要

この記事の一部の情報は、リリース前の製品に関連しており、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここで提供される情報に関して、明示または黙示を問わず一切保証しません。

Microsoft Defender ポータルの[Microsoft Purview インサイダー リスク管理アラート](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-activities#alert-dashboard)は、organizationの機密情報を保護し、セキュリティを維持するために不可欠です。 これらのアラートとMicrosoft Purview インサイダー リスク管理からの分析情報は、従業員や請負業者によるデータ漏洩や知的財産の盗難などの内部の脅威を特定して軽減するのに役立ちます。 これらのアラートを監視することで、組織はセキュリティ インシデントに積極的に対処し、機密データを保護したままにし、コンプライアンス要件を満たすことができます。

インサイダー リスク アラートを監視する主な利点の 1 つは、ユーザーに関連するすべてのアラートの統合ビューであり、セキュリティ オペレーション センター (SOC) アナリストは[、Microsoft Purview インサイダー リスク管理](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-solution-overview)からのアラートを他の Microsoft セキュリティ ソリューションと関連付けることができます。 さらに、Microsoft Defender ポータルでこれらのアラートを使用すると、高度なハンティング機能とのシームレスな統合が可能になり、インシデントを効果的に調査して対応する機能が強化されます。

もう 1 つの利点は、 [Microsoft Purview](https://learn.microsoft.com/ja-jp/purview/purview-portal) と Defender ポータルの間でアラート更新プログラムを自動同期することで、リアルタイムの可視性を確保し、監視の可能性を減らすことです。 この統合により、内部の脅威を検出、調査、対応するorganizationの能力が強化され、全体的なセキュリティ体制が強化されます。

Microsoft Defender ポータルでインサイダー リスク管理アラートを管理するには、[**インシデント] & アラート**に移動します。ここで、次のことができます。

- Microsoft Defender ポータル インシデント キュー内のインシデントの下にグループ化されたすべてのインサイダー リスク アラートを表示[します](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#incident-queue)。
- 1 つのインシデントの下で、[Microsoft Purview データ損失防止やMicrosoft Entra ID](https://learn.microsoft.com/ja-jp/purview/dlp-learn-about-dlp)など、他[の](https://learn.microsoft.com/ja-jp/entra/fundamentals/whatis) Microsoft ソリューションと関連付けられたインサイダー リスク アラートを表示します。
- [アラート キュー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)内の個々のインサイダー リスク アラートを表示します。
- インシデントキューとアラートキューで、サービスソースによる絞り込みを行います。
- インサイダー リスク アラートで、ユーザーに関連するすべてのアクティビティとすべてのアラートを検索します。
- ユーザー エンティティ ページで、ユーザーのインサイダー リスク アクティビティの概要とリスク レベルを表示します。

### 始める前に知っておくこと

Microsoft Purview とインサイダー リスク管理を初めて使用する場合は、次の記事を読むことを検討してください。

- [Microsoft Purview の詳細](https://learn.microsoft.com/ja-jp/purview/purview)
- [Microsoft Purview インサイダー リスク管理について学習する](https://learn.microsoft.com/ja-jp/purview/insider-risk-management)
- [Microsoft Purview データ セキュリティ ソリューション](https://learn.microsoft.com/ja-jp/purview/purview-security)

### 前提条件

Microsoft Defender ポータルでインサイダー リスク管理アラートを調査するには、次の操作を行う必要があります。

- Microsoft 365 サブスクリプションがインサイダー リスク管理アクセスをサポートしていることを確認します。 [サブスクリプションとライセンス](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-configure#subscriptions-and-licensing)の詳細を確認してください。
- Microsoft Defender XDRへのアクセスを確認します。 [「Microsoft Defender XDR ライセンス要件」を](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)参照してください。

他のセキュリティ ソリューションとのデータ共有は、Microsoft Purview インサイダー リスク管理の **[データ共有**] 設定で有効にする必要があります。 Microsoft Purview ポータルで [**ユーザー リスクの詳細を他のセキュリティ ソリューションと共有**する] をオンにすると、適切なアクセス許可を持つユーザーは、Microsoft Defender ポータルのユーザー エンティティ ページでユーザー リスクの詳細を確認できます。

詳細については、「 [アラートの重大度レベルを他の Microsoft セキュリティ ソリューションと共有](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-settings-dlp-sync#share-alert-severity-levels-with-other-microsoft-security-solutions) する」を参照してください。

[Image: Defender XDRにインサイダー リスク アラートを表示するために必要な Microsoft Purview ポータルの設定を強調表示します。]

### アクセス許可と役割

#### Microsoft Defender XDR のロール

Microsoft Defender ポータルでインサイダー リスク管理アラートにアクセスするには、次のアクセス許可が不可欠です。

- セキュリティ オペレーター
- セキュリティ リーダー

Microsoft Defender XDR ロールの詳細については、「[Microsoft Entra のグローバル ロールを使用して Microsoft Defender XDR へのアクセスを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)」を参照してください。

#### Microsoft Purview インサイダー リスク管理のロール

また、Microsoft Defender ポータルでインサイダー リスク管理アラートを表示および管理するには、次のいずれかのインサイダー リスク管理役割グループのメンバーである必要があります。

- インサイダー リスクの管理
- インサイダー リスク管理アナリスト。
- インサイダー リスク管理調査担当者。

これらの役割グループの詳細については、「 [インサイダー リスク管理のアクセス許可を有効にする](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-configure#step-1-required-enable-permissions-for-insider-risk-management)」を参照してください。

#### Microsoft Graph API のロール

Microsoft Graph セキュリティ API を使用してインサイダー リスク管理アラートを他のセキュリティ情報およびイベント管理 (SIEM) ツールと統合するお客様は、API を介して関連するMicrosoft Defender データに正常にアクセスするには、次のアクセス許可を持っている必要があります。

| アプリのアクセス許可 | インシデント | アラート | 動作 & イベント | 高度なハンティング |
| --- | --- | --- | --- | --- |
| SecurityIncident.Read.All | 読む | 読む | 読む |  |
| SecurityIncident.ReadWrite.All | 読み取り/書き込み | 読み取り/書き込み | 読む |  |
| SecurityIAlert.Read.All |  | 読む | 読む |  |
| SecurityAlert.ReadWrite.All |  | 読み取り/書き込み | 読む |  |
| SecurityEvents.Read.All |  |  | 読む |  |
| SecurityEvents.ReadWrite.All |  |  | 読む |  |
| ThreatHunting.Read.All |  |  |  | 読む |

Microsoft Graph セキュリティ API を使用したデータの統合の詳細については、「 インサイダー リスク管理データと Microsoft Graph セキュリティ API の統合」を参照してください。

### Microsoft Defender ポータルでの調査エクスペリエンス

#### インシデント

ユーザーに関連するインサイダー リスク管理アラートは、インシデント対応に対する包括的なアプローチを確保するために、1 つのインシデントに関連付けられます。 この相関関係により、SOC アナリストは、Microsoft Purview インサイダー リスク管理およびさまざまな Defender 製品からユーザーに関するすべてのアラートを一元的に表示できます。 すべてのアラートを統合すると、SOC アナリストはアラートに関連するデバイスの詳細を表示することもできます。

[Image: Microsoft Purview インサイダー リスク管理からのインサイダー リスク アラートを含むインシデントのサンプル。]

インシデントをフィルター処理するには、[**サービス ソース**] で [Microsoft Purview インサイダー リスク管理] を選択します。

#### アラート

すべてのインサイダー リスク管理アラートは、Microsoft Defender ポータルのアラート キューにも表示されます。 [**サービス ソース**] で [Microsoft Purview インサイダー リスク管理] を選択して、これらのアラートをフィルター処理します。

Microsoft Defender ポータルでのインサイダー リスク管理アラートの例を次に示します。

[Image: Microsoft Purview インサイダー リスク管理からのインサイダー リスク アラートのサンプル。]

Microsoft Defender XDRとMicrosoft Purview インサイダー リスク管理は、さまざまなアラートの状態と分類フレームワークに従います。 次のアラート マッピングは、2 つのソリューション間でアラートの状態を同期するために使用されます。

| Microsoft Defender のアラート状態 | Microsoft Purview インサイダー リスク管理 のアラートの状態 |
| --- | --- |
| 新規 | 要確認 |
| 処理中 | 要確認 |
| 解決済み | 分類に依存します。 分類が使用できない場合、アラートの状態は既定で *[無視]* に設定されます。 |

次のアラート分類マッピングは、2 つのソリューション間でアラート分類を同期するために使用されます。

| Microsoft Defender のアラート分類 | Microsoft Purview インサイダー リスク管理 のアラート分類 |
| --- | --- |
| 真陽性  多段階攻撃、フィッシングなどを含む。 | 承認済み |
| 情報、予想されるアクティビティ (良性陽性)  セキュリティ テスト、確認されたアクティビティなどが含まれます。 | 閉じられました |
| 誤検知  悪意のあるものではないもの、検証に十分なデータがないものなどを含みます。 | 閉じられました |

Microsoft Defender XDRでのアラートの状態と分類の詳細については、「Microsoft Defender[でのアラートの管理](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts)」を参照してください。

Microsoft Purview または Microsoft Defender ポータルでインサイダー リスク管理アラートに加えられた更新は、両方のポータルに自動的に反映されます。 これらの更新プログラムには、次のものが含まれる場合があります。

- アラートの状態
- 重大度
- アラートを生成したアクティビティ
- トリガー情報
- 分類

更新プログラムは、アラートの生成または更新から 30 分以内に両方のポータルに反映されます。

注:

カスタム検出から作成されたアラート、またはクエリ結果をインシデントにリンクするアラートは、Microsoft Purview ポータルでは使用できません。

この統合では、次のインサイダー リスク管理データはまだ使用できません。

- 電子メール イベントによる流出
- 危険な AI 使用状況イベント
- サード パーティのクラウド アプリ イベント
- アラートが生成される前に発生したイベント
- 管理者によって定義されたイベントに対する除外
- インサイダー リスク管理のインシデントには現在アラートが含まれておらず、Microsoft Sentinel ユーザーに影響を与えています。 詳細については、「Microsoft Sentinel ユーザーへの影響」を参照してください。

#### 高度なハンティング

高度なハンティングを使用して、インサイダー リスク イベントと行動をさらに調査します。 高度なハンティングで利用できるインサイダー リスク管理データの概要については、次の表を参照してください。

| テーブル名 | 説明 |
| --- | --- |
| [AlertInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertinfo-table) | インサイダー リスク管理アラートは、さまざまな Microsoft セキュリティ ソリューションからのアラートに関する情報を含む AlertInfo テーブルの一部として使用できます。 |
| [AlertEvidence](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertevidence-table) | インサイダー リスク管理アラートは、AlertEvidence テーブルの一部として使用できます。このテーブルには、さまざまな Microsoft セキュリティ ソリューションからのアラートに関連付けられているエンティティに関する情報が含まれています。 |
| [DataSecurityBehaviors](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-datasecuritybehaviors-table) | この表には、Microsoft Purview の既定または顧客定義のポリシーに違反する疑わしいユーザーの動作に関する分析情報が含まれています。 |
| [DataSecurityEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-datasecurityevents-table) | この表には、Microsoft Purview の既定または顧客定義のポリシーに違反するユーザー アクティビティに関するエンリッチされたイベントが含まれています。 |

次の例では、 **DataSecurityEvents** テーブルを使用して、疑わしい可能性のあるユーザーの動作を調査します。 この場合、ユーザーは Google ドライブにファイルをアップロードしました。これは、会社が Google ドライブへのファイルのアップロードをサポートしていない場合に疑わしい動作と見なすことができます。

[Image: インサイダー リスク行動とイベントに関連するテーブルを使用したクエリを表示した高度なハンティング ページ。]

高度なハンティングでインサイダー リスク データにアクセスするには、ユーザーに次のMicrosoft Purview インサイダー リスク管理ロールが必要です。

- インサイダー リスク管理アナリスト
- インサイダーリスク管理調査官

### インサイダー リスク管理データを Microsoft Graph セキュリティ API と統合する

[Microsoft Graph セキュリティ API](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview) を使用して、インサイダー リスク管理アラート、分析情報、インジケーターを、Microsoft Sentinel、ServiceNow、Splunk などの他の SIEM ツールと統合します。 セキュリティ API を使用して、インサイダー リスク管理データをデータ レイク、チケット システムなどと統合することもできます。

Microsoft Graph APIを設定する方法については、「Microsoft [Graph APIを使用する](https://learn.microsoft.com/ja-jp/graph/use-the-api)」を参照してください。

特定の API でインサイダー リスク管理データを見つけるには、次の表を参照してください。

| テーブル名 | 説明 | モード |
| --- | --- | --- |
| [インシデント](https://learn.microsoft.com/ja-jp/graph/api/resources/security-incident) | Defender XDR統合インシデント キューにすべてのインサイダー リスク インシデントが含まれます | 読み取り/書き込み |
| [アラート](https://learn.microsoft.com/ja-jp/graph/api/resources/security-alert) | Defender XDR の統合アラート キューと共有されるすべてのインサイダー リスク アラートが含まれます | 読み取り/書き込み |
| [高度なハンティング](https://learn.microsoft.com/ja-jp/graph/api/security-security-runhuntingquery) | アラート、行動、イベントなど、高度なハンティングのすべてのインサイダー リスク管理データを含む | 読む |

インサイダー リスク アラート メタデータは、Microsoft Graph セキュリティ API のアラート リソースの種類の一部です。 [アラート リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/security-alert)に関する完全な情報を参照してください。

注:

インサイダー リスク アラート情報には、アラートと高度なハンティング グラフ名前空間の両方でアクセスできます。 アラート名前空間は、より多くのメタデータを提供します。

高度なハンティングでのインサイダー リスクの動作とイベントは、[API で KQL クエリを渡](https://learn.microsoft.com/ja-jp/graph/api/security-security-runhuntingquery)すことによって、Graph APIでアクセスできます。 特定のアラートや調査に関する関連データを取得するには、このメソッドを使用します。

[Office 365 マネージメント アクティビティ API](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-reference) を使用しているお客様の場合は、IRM データのメタデータと双方向のサポートを強化するために、Microsoft Security Graph APIに移行することをお勧めします。

### Microsoft Sentinel ユーザーへの影響

お客様Microsoft Sentinel[、Microsoft Purview インサイダー リスク管理 - Microsoft Sentinel データ コネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-services-api-based)を使用して、Microsoft Sentinelのインサイダー リスク管理アラートを取得することをお勧めします。

Microsoft Sentinelインシデントに対して自動化を使用している場合は、インサイダー リスク管理インシデントにアラート コンテンツがないために自動化が失敗するリスクがあることに注意してください。 これを軽減するには、 [インサイダー リスク管理設定でデータ共有をオフにします](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-settings-share-data#use-the-apis-to-review-insider-risk-alert-information)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/isoc-overview"} -->
## Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview
- Service: defender-xdr
- Article date: 2026-10-22
- Summary: Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)がXDR、SIEM、脅威インテリジェンス、自動化、AIをどのように統合し、適格性やワークスペース要件も含めて学びましょう。

Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)は、先進的なXDRおよびSIEM機能、脅威インテリジェンス、自動化、AIをMicrosoft Defenderポータルに統合しています。 ISOCはセキュリティチームが共有されるセキュリティ信号、コンテキスト、ワークフローを提供し、一つの統合された体験から脅威を検出、調査、迅速に対応できるようにします。

[Image: 統合セキュリティ オペレーション センターの機能を示すバナーが表示された Microsoft Defender のホーム ページのスクリーンショット。]

### ISOCの利点

ISOCはセキュリティチームを支援します:

- **統合されたセキュリティ運用** - Microsoft Defender では、業界をリードするSIEM機能を最初から利用できるため、従来型のSIEM導入を前提とせずに、初日からセキュリティ運用の価値をすぐに実現できます。
- **Microsoft 365への投資による価値** - 対象顧客は、プレビューのこのフェーズでDefenderデータについて30日間の保持期間を受け取ります。 より広い可視性のために、500以上の[データコネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-data-sources?tabs=defender-portal)を通じてMicrosoftおよび非Microsoftのデータを追加で取り入れましょう。 取り込むデータによっては追加の摂取料金が発生する場合があります。
- **エージェントセキュリティへの道筋** - セキュリティチームとPerceptionエージェントは共通のシグナル、コンテキスト、ワークフローで連携し、迅速な調査、協調した対応、そしてセキュリティ成果の向上を可能にします。

### 誰がISOCを使えますか?

ISOCは、Microsoft Defender スイート、Microsoft 365 E5、またはMicrosoft 365 E7を使用している対象顧客に利用可能です。

既存の Microsoft Sentinel を導入していない対象のお客様は、Microsoft Defender ポータルから直接 ISOC の利用を開始できます。

既存の Microsoft Sentinel デプロイを持っている対象顧客は、デプロイを ISOC に移行することができます。 既存の Microsoft Sentinel 顧客は自動的に ISOC に移行されません。

### 前提条件

ISOCを利用するには、有効で適格なMicrosoft Defender スイート、Microsoft 365 E5、またはMicrosoft 365 E7ライセンスが必要です。

ISOCワークスペースを作成し、ワークスペース依存の機能を使うには、[必要な権限](https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace)を持つAzureサブスクリプションも必要です。

### ライセンスと価格

Microsoft 365 E5プランの詳細と料金については、[Microsoft 365 E5 for Enterprise](https://www.microsoft.com/microsoft-365/enterprise/e5#Pricing)をご覧ください。

Microsoft 365エンタープライズプランに含まれるセキュリティ機能を比較するには、「[Microsoft 365 Security Enterprise Plans](https://www.microsoft.com/security/pricing/enterprise-plans)」をご覧ください。

### ISOCの機能

ISOCは、対象となる顧客がMicrosoft Defenderに組み込まれたセキュリティ運用機能を開始し、必要に応じて追加データや機能を拡張できるようにします。

- ケース管理、ブック、自然言語によるプレイブック生成、SOC 最適化をすぐに開始します。
- [コンテンツハブ](https://learn.microsoft.com/ja-jp/defender-xdr/content-hub-defender)およびリポジトリ接続(CI/CD)を使用して、ISOCワークスペースなしでテナントスコープでサポートされているDefenderレベルのコンテンツを展開します。
- 追加の Microsoft および非 Microsoft のデータ取り込み、UEBA、脅威インテリジェンス、その他ワークスペース依存機能が必要な場合は、ISOC ワークスペースを追加します。

以下の表は、ISOC機能のためのワークスペース要件を要約したものです。

| Capability | ISOCワークスペースが必要です | 詳細情報 |
| --- | --- | --- |
| ケース管理 | いいえ | [Microsoft Defender ポータルでのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management) |
| 自然言語プレイブック生成 | いいえ | [ISOCを使ってAIを使ってプレイブックを生成する](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-generate-playbooks) |
| 強化された自動化ルール | いいえ | [Microsoft Defender で ISOC を使って自動化ルールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-create-automation-rules) |
| SOC の最適化 | いいえ | [SOC最適化の推奨事項を確認する](https://learn.microsoft.com/ja-jp/azure/sentinel/transition-soc-optimization-recommendations) |
| ユーザーとエンティティの動作分析 (UEBA) | はい | [UEBAをMicrosoft 365 E5データに追加する](https://learn.microsoft.com/ja-jp/defender-xdr/extend-ueba) |
| コンテンツ ハブ | 展開対象によります | [Microsoft Defender で ISOC と共にコンテンツ ハブを使用する](https://learn.microsoft.com/ja-jp/defender-xdr/content-hub-defender) |
| CI/CD | 展開対象によります | [Microsoft Defender で ISOC を使ってコンテンツをコードとして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-content-integrated-security-operations) |
| 脅威情報 | はい | [Microsoft Defender における脅威インテリジェンス](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence) |
| Azureおよびサードパーティのセキュリティデータ | はい | [ISOCのデータ取り込み、保持、および請求](https://learn.microsoft.com/ja-jp/defender-xdr/integrated-security-operations-data-billing-retention) |

Note

この表は、各機能に対して ISOC ワークスペースが必要かどうかを示しています。 Content hub および CI/CD の場合、ワークスペースレベルの展開には ISOC または Microsoft Sentinel ワークスペースが必要です。 サポートされている Defender レベルのコンテンツは、ワークスペースなしでテナントスコープで展開できます。 この表は、他の Microsoft セキュリティ エクスペリエンスにおける同じ機能のライセンスや可用性を示していません。

### 概要

サポートされている Defender レベルのコンテンツをテナント スコープで展開するには、ISOC ワークスペースを作成せずに、[Content hub](https://learn.microsoft.com/ja-jp/defender-xdr/content-hub-defender) または [repository connections](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-content-integrated-security-operations) を使用します。

ISOC ワークスペースが必要な機能を使用するには、[Microsoft Defender ポータルで ISOC ワークスペースを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace)を参照してください。

セキュリティデータ、含まれる保持量、および追加の取り込みおよび保持料金については、「 [ISOCのデータ取り込み、保持、および課金](https://learn.microsoft.com/ja-jp/defender-xdr/integrated-security-operations-data-billing-retention)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-action-center"} -->
## アクション センターに移動して、自動化された調査および修復タスクを表示および承認する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: アクション センターを使用して、自動調査の詳細を表示し、保留中のアクションを承認する

重要

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defender for Endpointアラートと修復で手動でトリガーできるようになります。

- エンドポイントのDefenderの AIR 検出と応答機能は、Microsoft Defender for Endpointの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。
- この変更は、Microsoft Defender for Endpointにのみ適用されます。 Defender for Office 365の AIR 機能は引き続き使用できます。

アクション センターでは、インシデントタスクやアラート タスクに対して次のような "単一ウィンドウ" エクスペリエンスが提供されます。

- 保留中の修復アクションを承認する。
- 既に承認されている修復アクションの監査ログを表示する。
- 完了した修復アクションを確認する。

アクション センターでは、職場のMicrosoft Defender XDRの包括的なビューが提供されるため、セキュリティ運用チームはより効果的かつ効率的に運用できます。

### 統合アクション センターのしくみ

統合アクション センター ([アクション センター](https://security.microsoft.com/action-center)) には、デバイス、電子メールとコラボレーション コンテンツ、ID の保留中および完了した修復アクションが 1 か所に一覧表示されます。

[Image: Microsoft Defender ポータルの統合アクション センター。]

統合アクション センターは、Microsoft Defender for EndpointとOffice 365のMicrosoft Defender全体で修復アクションをまとめます。 すべての修復アクションの共通言語を定義し、統合された調査エクスペリエンスを提供します。 セキュリティ運用チームには、修復アクションを表示および管理するための "1 つのウィンドウ" エクスペリエンスがあります。

適切なアクセス許可と次のサブスクリプションの 1 つ以上がある場合は、統合アクション センターを使用できます。

- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

ヒント

詳細については、[Microsoft Defender XDRの前提条件に関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites)参照してください。

承認待ちのアクションの一覧には、次の 2 つの異なる方法で移動できます。

- [Microsoft Defender ポータルでアクション センターに](https://security.microsoft.com/action-center)移動します。
- [Microsoft Defender ポータル](https://security.microsoft.com)のホームページの [自動調査と応答] カードで、[**保留中のアクションの表示**] を選択します。

### アクション センターを使用する

以下の手順を使ってアクションセンターを開設し、連携してください:

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)移動し、サインインします。
2. ナビゲーション ウィンドウの [ **アクションと申請]** で、[ **アクション センター**] を選択します。 または、ホームページの自動調査 & 応答カードで、[**保留中のアクションの表示**] を選択します。
3. **[保留中のアクション]** タブと **[履歴] タブを**使用します。 次の表は、各タブに表示される内容をまとめたものです。

    | タブ | 説明 |
    | --- | --- |
    | **Pending** | 注意が必要なアクションの一覧を表示します。 アクションを一度に 1 つずつ承認または拒否したり、同じ種類のアクション (検疫ファイルなど) がある場合は複数のアクションを選択したりできます。  自動調査をタイムリーに完了できるように、保留中のアクションをできるだけ早く確認して承認 (または拒否) してください。 |
    | **履歴** | 次のような、実行されたアクションの監査ログとして機能します。<br>    - 自動調査の結果として実行された修復アクション<br>    - 疑わしいメール メッセージ、ファイル、または URL に対して実行された修復アクション<br>    - セキュリティ運用チームによって承認された修復アクション<br>    - 実行されたコマンドと、ライブ応答セッション中に適用された修復アクション<br>    - ウイルス対策保護によって実行された修復アクション<br><br> 特定のアクションを元に戻す方法を提供します (「 [完了した操作を元に戻す](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions#undo-completed-actions)」を参照)。 |
4. アクション センターでは、データのカスタマイズ、並べ替え、フィルター処理、エクスポートを行うことができます。

    [Image: アクション センターの並べ替え、フィルター、カスタマイズ機能を示すスクリーンショット。]

    - 列見出しを選択して、項目を昇順または降順で並べ替えます。
    - 期間フィルターを使用して、過去 1 日、週、30 日、または 6 か月のデータを表示します。
    - 表示する列を選択します。
    - データの各ページに含める項目の数を指定します。
    - フィルターを使用して、表示する項目のみを表示します。
    - [ **エクスポート]** を選択して、結果を .csv ファイルにエクスポートします。

### アクション センターで追跡されるアクション

すべてのアクションは、承認待ちであっても、すでに実行されていても、アクション センターで追跡されます。 使用可能なアクションは次のとおりです。

- 調査パッケージを取得
- デバイスの分離 (この操作は元に戻すことができます)
- コンピューターのオフロード
- リリース コードの実行
- 検疫からの解放
- サンプルの要求
- コードの実行を制限する (このアクションは元に戻すことができます)
- ウイルス対策スキャンの実行
- 停止して隔離
- ネットワークからデバイスを格納する

アクション センターでは、[自動調査](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)の結果として自動的に実行される修復アクションに加えて、検出された脅威に対処するためにセキュリティ チームが実行したアクションと、Microsoft Defender XDRの脅威保護機能の結果として実行されたアクションも追跡します。 自動修復アクションと手動修復アクションの詳細については、「 [修復アクション](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-remediation-actions)」を参照してください。

### アクションソースの詳細を見る

アクション センターには、各 **アクション** の送信元を示すアクション ソース列が含まれています。 次の表では、 **考えられるアクション ソース** 値について説明します。

| アクション ソースの値 | 説明 |
| --- | --- |
| **デバイスの手動操作** | デバイスで手動で実行されるアクション。 たとえば、 [デバイスの分離](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-devices-from-the-network) や [ファイル検疫](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts#stop-and-quarantine-files)などがあります。 |
| **手動の電子メール アクション** | 電子メールで実行された手動アクション。 たとえば、電子メール メッセージの論理的な削除や [電子メール メッセージの修復が含まれます](https://learn.microsoft.com/ja-jp/defender-office-365/remediate-malicious-email-delivered-office-365)。 |
| **自動デバイス アクション** | ファイルやプロセスなど、エンティティに対して実行される自動アクション。 自動アクションの例としては、検疫へのファイルの送信、プロセスの停止、レジストリ キーの削除などがあります。 (「[Microsoft Defender for Endpointの修復アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation#remediation-actions)」を参照してください)。 |
| **自動メール アクション** | 電子メール メッセージ、添付ファイル、URL など、電子メール コンテンツに対して実行される自動アクション。 自動アクションの例としては、電子メール メッセージの論理的な削除、URL のブロック、外部メール転送のオフなどがあります。 (Office 365については、「[Microsoft Defenderの修復アクション」を](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions)参照してください)。 |
| **高度なハンティング アクション** | [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)でデバイスまたはメールに対して実行されたアクション。 |
| **エクスプローラーアクション** | [エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用して電子メール コンテンツに対して実行されたアクション。 |
| **手動ライブ応答アクション** | [ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)を使用してデバイスで実行されたアクション。 たとえば、ファイルの削除、プロセスの停止、スケジュールされたタスクの削除などがあります。 |
| **ライブ応答アクション** | [Microsoft Defender for Endpoint API を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis#microsoft-defender-for-endpoint-apis)使用してデバイスで実行されるアクション。 アクションの例としては、デバイスの分離、ウイルス対策スキャンの実行、ファイルに関する情報の取得などがあります。 |

### アクション センター タスクに必要なアクセス許可

アクション センターで保留中のアクションの承認や拒否などのタスクを実行するには、特定のアクセス許可が必要です。 以下のオプションがあります。

- [Microsoft Entraアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): 次のMicrosoft Entra ロールのメンバーシップは、Microsoft 365の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

    - *Microsoft Defender for Endpoint の修復 (デバイス)*: **セキュリティ管理者**ロールのメンバーシップ。
    - *Microsoft Defender for Office 365 の修復対応 (Office コンテンツおよび電子メール)*:

        - **セキュリティ管理者**ロールのメンバーシップ。

        *および*

        - [Email & collaboration permissions](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) のうち、**Search and Purge** ロールが割り当てられているロール グループのメンバーシップ。 既定では、このロールは、Email &コラボレーションアクセス許可の **Data Investigator** ロール グループと **Organization Management** ロール グループにのみ割り当てられます。 これらのロール グループにユーザーを追加することも、[Email & collaboration permissions で新しいロール グループを作成し](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)、**Search and Purge** ロールを割り当てて、それらのユーザーをカスタム ロール グループに追加することもできます。
- [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):

    - *Microsoft Defender for Office 365 の修復対応 (Office コンテンツおよび電子メール)*:

        - **セキュリティ管理者**ロール グループのメンバーシップ

        *および*

        - [Email & collaboration permissions](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) のうち、**Search and Purge** ロールが割り当てられているロール グループのメンバーシップ。 既定では、このロールは、Email &コラボレーションアクセス許可の **Data Investigator** ロール グループと **Organization Management** ロール グループにのみ割り当てられます。 これらのロール グループにユーザーを追加することも、[Email & collaboration permissions で新しいロール グループを作成し](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)、**Search and Purge** ロールを割り当てて、それらのユーザーをカスタム ロール グループに追加することもできます。
- [Microsoft Defender XDR統合ロール ベースのアクセス制御 (URBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)

    - *Microsoft Defender for Endpoint の修復*: **セキュリティ運用 \ セキュリティ データ \ 対応 (管理)**。
    - *Microsoft Defender for Office 365 の修復*（Office コンテンツとメール。**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ**な場合。Defender ポータルにのみ影響し、PowerShell には影響しません）
        - *電子メールと Teams メッセージ ヘッダーの読み取りアクセス*: **セキュリティ操作/未加工データ (電子メール & コラボレーション)/Email &コラボレーション メタデータ (読み取り)**。
        - *悪意のあるメールを修復*する: **セキュリティ操作/セキュリティ データ/Email &コラボレーションの高度なアクション (管理)**。

    ヒント

    **セキュリティ管理者** ロール グループのメンバーシップまたは Email & collaboration のアクセス許可では、アクション センターや Microsoft Defender XDR の機能へのアクセスは付与されません。 これらの場合は、**Microsoft Entraアクセス許可**の[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)ロールのメンバーである必要があります。
- [Defender for Endpoint のアクセス許可](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac):

    - *Microsoft Defender for Endpoint の修復 (デバイス)***: アクティブな修復アクション** ロールのメンバーシップ。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-autoir"} -->
## Microsoft Defender XDRでの自動調査と対応 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir
- Service: defender-xdr
- Article date: 2025-04-28
- Summary: Microsoft Defender XDR における自動調査および対応機能 (自己修復とも呼ばれます) の概要を確認する

organizationが[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)を使用している場合、セキュリティ運用チームは、悪意のあるアクティビティまたは疑わしいアクティビティまたはアーティファクトが検出されるたびに、Microsoft Defender ポータル内でアラートを受け取ります。 一見終わりのない脅威の流れを考えると、セキュリティ チームは多くの場合、大量のアラートに対処するという課題に直面します。 幸いなことに、Microsoft Defender XDRには、セキュリティ運用チームがより効率的かつ効果的に脅威に対処するのに役立つ自動調査と対応 (AIR) 機能が含まれています。

この記事では、AIR の概要について説明し、次の手順とその他のリソースへのリンクを示します。

### 自動調査と自己修復の仕組み

セキュリティ アラートがトリガーされた場合、セキュリティ オペレーション チームはそれらのアラートを調査して、組織を保護するための手順を実行する必要があります。 警告の優先順位付けと調査には、多くの時間がかかる場合があります。調査実行中に新しい警告が出されるような状況では、この傾向が特に強くなります。 セキュリティ運用チームは、監視および保護を必要とする脅威の膨大さに圧倒されてしまう可能性があります。 自動調査と応答の機能は、Microsoft Defender XDRで自己修復機能を備えた場合に役立ちます。

次のビデオを見て、自己修復のしくみを確認してください。

Microsoft Defender XDRでは、自己修復機能を使用した自動調査と応答は、デバイス、電子メール & コンテンツ、ID 全体で機能します。

ヒント

この記事では、自動調査と応答のしくみについて説明します。 これらの機能を構成するには、「[Microsoft Defender XDRでの自動調査と応答機能の構成](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)」を参照してください。

### 独自の仮想アナリスト

階層 1 または階層 2 のセキュリティ運用チームに仮想アナリストがいるとします。 仮想アナリストは、セキュリティ運用チームであれば実行するであろう脅威の調査と修復の最適な手順を模倣して実行します。 仮想アナリストは、無制限の容量で 24 時間 365 日作業し、調査と脅威の修復のかなりの負荷を引き受ける可能性があります。 このような仮想アナリストは、対応する時間を大幅に短縮し、セキュリティ運用チームが他の重要な脅威や戦略的プロジェクトを解放する可能性があります。 このシナリオが SF のように聞こえる場合は、そうではありません。 このような仮想アナリストは、Microsoft Defender XDR スイートの一部であり、その名前は*自動調査と応答*です。

自動調査と対応機能により、セキュリティ運用チームは、セキュリティ アラートやインシデントに対処するorganizationの容量を大幅に増やします。 自動調査と対応により、調査と対応アクティビティの処理コストを削減し、脅威保護スイートを最大限に活用できます。 自動調査と対応の機能は、セキュリティ運用チームに次の方法で役立ちます。

1. 脅威に対してアクションを実行する必要があるかどうかの判断。
2. 必要な修復アクションの実行 (または推奨)。
3. 他の調査を行うべきかどうか、どのような調査を行うべきかの決定。
4. 必要に応じた、他の警告に対するプロセスの反復。

### 自動調査のプロセス

アラートによってインシデントが作成され、これによって自動調査を開始できるようになります。 自動調査では、最終的にそれぞれの証拠に対する判定が行われます。 判定は次のとおりです:

- *悪意*
- *疑わしい*
- *脅威なし*

悪意のあるエンティティや疑わしいエンティティに対する修復アクションが特定されます。 修復アクションの例には、以下が含まれます:

- 検疫へのファイルの送信
- プロセスの停止
- デバイスの分離
- URL のブロック
- その他の操作

詳細については、「[Microsoft Defender XDRの修復アクション](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-remediation-actions)」を参照してください。

organizationに対して[自動調査と対応の機能がどのように構成されているか](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)に応じて、修復アクションは自動的に実行されるか、セキュリティ運用チームの承認時にのみ実行されます。 保留中か完了かに関係なく、すべてのアクションが [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)に一覧表示されます。

調査の実行中にその他の関連する警告が発生した場合は、それらの警告は調査が完了するまで調査に追加され続けます。 影響を受けるエンティティが他の場所で見られる場合、自動調査はそのエンティティを含むようにその範囲を拡大し、調査プロセスが繰り返されます。

Microsoft Defender XDR では、次の表に要約されているように、各自動調査によって Microsoft Defender for Identity、Microsoft Defender for Endpoint、Microsoft Defender for Office 365 全体のシグナルが関連付けられます。

| エンティティ | 脅威対策サービス |
| --- | --- |
| デバイス (エンドポイントまたはマシンとも呼ばれます) | [エンドポイント用 Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations) |
| オンプレミスの Active Directory ユーザー、エンティティの動作、アクティビティ | [ID のDefender](https://learn.microsoft.com/ja-jp/azure-advanced-threat-protection/what-is-atp) |
| Emailコンテンツ (ファイルと URL を含めることができる電子メール メッセージ) | [Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) |

注:

すべてのアラートが自動調査をトリガーするとは限らず、また、すべての調査が自動化された修復アクションにつながるわけでもありません。 これは、組織で自動調査と応答がどのように構成されているかによって決まります。 「[自動調査と応答機能を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)」を参照してください。

### 調査の一覧を表示する

調査を表示するには、[ **インシデント** ] ページに移動します。 インシデントを選択し、[調査] タブ **を** 選択します。詳細については、「 [自動調査の詳細と結果](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-results)」を参照してください。

### 自動調査 & 応答カード

自動調査 & 応答カードは、Microsoft Defender ポータル (https://security.microsoft.com) ホームページで入手できます。 このカードは、使用可能な修復アクションの合計数を表示します。 カードでは、すべてのアラートの概要と、各アラートに必要な承認時間も示されます。

[Image: 自動調査 & 応答カードを示すスクリーンショット。]

自動調査 & 応答カードを使用して、セキュリティ運用チームは、[**保留中のアクションの表示**] リンクを選択し、適切なアクションを実行することで、アクション センターにすばやく移動できます。 カードを使用すると、セキュリティ運用チームは承認待ちのアクションをより効果的に管理できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-autoir-actions"} -->
## アクション センターでアクションを表示および管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルのアクション センターを使用して、影響を受ける資産の修復アクションを表示および管理します。

重要

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defender for Endpointアラートと修復で手動でトリガーできるようになります。

- エンドポイントのDefenderの AIR 検出と応答機能は、Microsoft Defender for Endpointの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。
- この変更は、Microsoft Defender for Endpointにのみ適用されます。 Defender for Office 365の AIR 機能は引き続き使用できます。

Microsoft Defender XDRの脅威保護機能により、特定の修復アクションが発生する可能性があります。 次に、いくつかの例を示します:

- [自動調査](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir) を行うと、修復アクションが自動的に実行されたり、承認待ちになったりする可能性があります。
- ウイルス対策、マルウェア対策、およびその他の脅威保護機能により、ファイル、URL、またはプロセスをブロックしたり、成果物を検疫に送信したりするなどの修復アクションが発生する可能性があります。
- セキュリティ運用チームは、[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)中やアラートや[インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)の調査中など、手動で修復アクション[を](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)実行できます。

注:

修復アクションを承認または拒否するには [、アクション センター タスクに必要なアクセス許可が必要](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks) です。 詳細については、 [自動調査と対応の前提条件を](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response#prerequisites-for-automated-investigation-and-response-in-microsoft-365-defender)参照してください。

アクション センターに移動するには、次のいずれかの手順を実行します。

- [Microsoft Defender アクション センター](https://security.microsoft.com/action-center)に移動します。
- [Microsoft Defender ポータル](https://security.microsoft.com)の [自動調査と応答] カード**で、[アクション センターで承認**] を選択します。

### 保留中のアクションをアクション センターで確認する

自動調査を続行し適時完了できるよう、保留中のアクションはできるだけ早く承認 (または拒否) することが重要です。

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)移動し、サインインします。
2. ナビゲーション ウィンドウの [アクションと申請] で、[ **アクション センター**] を選択します。
3. アクション センターの [ **保留中** ] タブで、一覧から項目を選択します。 アイテムのポップアップ ウィンドウが開きます。 次に例を示します。

    [Image: アクションを承認または拒否するオプション]
4. ポップアップ ウィンドウで情報を確認し、次のいずれかの手順を実行します。

    - [**調査ページを開く**] を選択して、調査に関する詳細情報を表示します。
    - [**承認する**] を選択して、保留中のアクションを開始します。
    - [**拒否する**] を選択して、保留中のアクションが実行されないようにします。
    - [**追求する**] を選択して [[高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] に移動します。

ヒント

これで、修復アクションを確認および承認/拒否するためのオプションがさらに追加されました。 アクション センターの使用に加えて、インシデントの確認中に修復アクションを承認または拒否することもできます。 詳細については、「 [修復アクションを承認または拒否](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#approve-or-reject-remediation-actions)する」を参照してください。

### 完了したアクションを元に戻す

デバイスまたはファイルが脅威ではないと判断した場合は、実行された修復アクションを元に戻すことができます。 アクションは、自動的に実行されたか手動で実行されたかに関係なく元に戻すことができます。 [アクション センター] の [**履歴**] タブでは、次のいずれかの操作を元に戻すことができます。

| アクションのソース | サポートされているアクション |
| --- | --- |
| - 自動調査 - Microsoft Defender ウイルス対策 - 手動応答アクション | - デバイスの分離 - デバイスを含む - ユーザーを含む - コードの実行を制限する - ファイルを隔離する - レジストリ キーの削除 - サービスの停止 - ドライバーの無効化 - スケジュールされたタスクを削除 |

注:

ファイル検疫などの元に戻す操作にアクセスできるのは、セキュリティ管理者以上のみです。

#### 1 つの修復アクションを元に戻す

1 つの修復アクションを取り消すには:

1. [Microsoft Defender アクション センター](https://security.microsoft.com/action-center)に移動し、サインインします。
2. **[履歴]** タブで、元に戻す処理を選択します。
3. 画面の右側のウィンドウで、**[元に戻す]** を選択します。

#### 複数の修復操作を元に戻す

複数の修復アクションを一度に取り消すには:

1. [Microsoft Defender アクション センター](https://security.microsoft.com/action-center)に移動し、サインインします。
2. **[履歴]** タブで、元に戻す処理を選択します。 必ず、同じアクションの種類を持つ項目を選択してください。 ポップアップ ウィンドウが開きます。
3. ポップアップ ウィンドウで **[元に戻す]** を選択します。

#### 複数のデバイスにわたって検疫からファイルを削除する

複数のデバイスから隔離されたファイルを削除するには、以下の手順を実行してください:

1. [アクション センター] (https://security.microsoft.com/action-center) に移動してサインインします。
2. **履歴** タブで、アクションの種類が **隔離ファイル** であるファイルを選択します。
3. 画面右側のペインで **「選択した隔離ファイルのX個体に適用**」を選択し、「 **取り消**し」を選択してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-autoir-report-false-positives-negatives"} -->
## Microsoft Defender XDRで誤検知または偽陰性に対処する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-report-false-positives-negatives
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender XDRで AIR によって何かが見逃されたか、間違って検出されましたか? 分析のために、誤検知または偽陰性を Microsoft に送信する方法について説明します。

重要

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defender for Endpointアラートと修復で手動でトリガーできるようになります。

- エンドポイントのDefenderの AIR 検出と応答機能は、Microsoft Defender for Endpointの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。
- この変更は、Microsoft Defender for Endpointにのみ適用されます。 Defender for Office 365の AIR 機能は引き続き使用できます。

偽陽性または陰性は、脅威保護ソリューションで発生する場合があります。 Microsoft Defender XDRの[自動調査と対応の機能](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)が何かを見逃したか間違って検出された場合、セキュリティ運用チームが実行できる手順は次のとおりです。

- 誤検知/陰性を Microsoft に報告する
- アラートを調整する (必要な場合)
- デバイスで実行された修復アクションを元に戻す

次のセクションでは、これらのタスクを実行する方法について説明します。

### 分析のために誤検知/陰性を Microsoft に報告する

次の表を使用して、分析のために偽陽性または偽陰性を送信する場所を決定します。

| アイテムが見つからなかったか、誤って検出されました | Service | 対処方法 |
| --- | --- | --- |
| - Email メッセージ - メールの添付ファイル - 電子メール メッセージの URL- Office ファイルの URL | [Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) | [疑わしいスパム、フィッシング、URL、ファイルを Microsoft に送信してスキャンする](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin) |
| デバイス上のファイルまたはアプリ | [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows/security/threat-protection) | [マルウェア分析のためにファイルを Microsoft に送信する](https://www.microsoft.com/wdsi/filesubmission) |

### 誤検知が繰り返されないようにアラートを調整する

次の表を使用して、同様の誤検知が繰り返されないようにするための適切な方法を選択します。

| シナリオ | Service | 対処方法 |
| --- | --- | --- |
| - アラートは正当な使用によってトリガーされます - アラートが不正確です | [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/cloud-app-security) または [Azure 脅威保護](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/threat-detection) | [Defender for Cloud Appsでアラートを管理する](https://learn.microsoft.com/ja-jp/cloud-app-security/managing-alerts) |
| ファイル、IP アドレス、URL、またはドメインは、安全であっても、デバイス上のマルウェアとして扱われます | [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows/security/threat-protection) | ["許可" アクションを使用してカスタム インジケーターを作成する](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/manage-indicators) |

### デバイスで実行された修復アクションを元に戻す

エンティティ (デバイスや電子メール メッセージなど) に対して修復アクションが実行され、影響を受けるエンティティが実際には脅威ではない場合、セキュリティ運用チームは [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)で修復アクションを元に戻すことができます。

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)移動し、サインインします。
2. ナビゲーション ウィンドウで、[**アクション センター**] を選択します。
3. **[履歴]** タブで、元に戻す処理を選択します。 ポップアップ ウィンドウが開きます。
4. ポップアップ ウィンドウで **[元に戻す]** を選択します。

ヒント

「 [完了した操作を元に戻す」を](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions#undo-completed-actions)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-autoir-results"} -->
## 自動調査の詳細と結果 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-results
- Service: defender-xdr
- Article date: 2025-04-28
- Summary: Microsoft Defender XDRでの自動調査の結果と主要な結果を表示する

重要

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defender for Endpointアラートと修復で手動でトリガーできるようになります。

- エンドポイントのDefenderの AIR 検出と応答機能は、Microsoft Defender for Endpointの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。
- この変更は、Microsoft Defender for Endpointにのみ適用されます。 Defender for Office 365の AIR 機能は引き続き使用できます。

Microsoft Defender XDRでは、[自動調査](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)が実行されると、その調査に関する詳細は、自動調査プロセスの実行中と後の両方で利用できます。 [必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks)がある場合は、最新の状態と保留中のアクションを承認する機能を提供する調査の詳細ビューでそれらの詳細を表示できます。

### 統合調査ページ

調査ページには、デバイス、電子メール、コラボレーション コンテンツ全体の情報が含まれています。 統合調査ページでは、共通言語を定義し、[Office 365のMicrosoft Defender for EndpointとMicrosoft Defender](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/microsoft-defender-advanced-threat-protection)にわたる自動調査のための統合されたエクスペリエンス[を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)提供します。 統合調査ページにアクセスするには、黄色のバナーに表示されるリンクを選択します。

- [Microsoft Purview ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077149)内のいずれかの調査ページ
- Microsoft Defender ポータル内の任意の調査ページ (https://security.microsoft.com)
- [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)でのインシデントまたはアクション センターのエクスペリエンス

### 調査の詳細ビューを開く

調査の詳細ビューを開くには、次のいずれかの方法を使用できます。

- アクション センターでアイテムを選択する
- インシデントの詳細ページから調査を選択する

#### アクション センターでアイテムを選択する

[アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center) (https://security.microsoft.com/action-center) では、デバイス全体の[修復アクション](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-remediation-actions)、メール & コラボレーション コンテンツ、ID がまとめられます。 一覧表示されたアクションには、自動または手動で実行された修復アクションが含まれます。 アクション センターでは、承認待ちのアクションと、既に承認または完了したアクションを表示できます。 また、調査ページなどの詳細情報に移動することもできます。

ヒント

アクションを承認、拒否、または元に戻すには、 [特定のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks) が必要です。

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)移動し、サインインします。
2. ナビゲーション ウィンドウで、[**アクション センター**] を選択します。
3. [**保留中**] タブまたは [**履歴**] タブのいずれかでアイテムを選択します。 ポップアップ ウィンドウが開きます。
4. ポップアップ ウィンドウで情報を確認し、次のいずれかの手順を実行します。

    - [**調査ページを開く**] を選択して、調査に関する詳細情報を表示します。
    - [**承認する**] を選択して、保留中のアクションを開始します。
    - [**拒否する**] を選択して、保留中のアクションが実行されないようにします。
    - [**追求する**] を選択して [[高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] に移動します。

#### インシデント ページから調査を開く

インシデント ページを使用して、影響を受けるデバイス、ユーザー アカウント、またはメールボックスに関する情報がトリガーされたアラートなど、インシデントに関する詳細情報を表示します。

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)移動し、サインインします。
2. ナビゲーション ペインで、**インシデント & アラート**&gt;**インシデント** を選択します。
3. 一覧で項目を選択し、[ **インシデント ページを開く**] を選択します。
4. [**調査**] タブを選択してから、一覧で調査を選択します。 ポップアップ ウィンドウが開きます。
5. [ **調査ページを開く]** を選択します。

### 調査の詳細

調査の詳細ビューを使用して、調査に関連する過去、現在、保留中のアクティビティを表示します。 次に例を示します。

[Image: Microsoft Defender ポータルの調査の詳細ページ]

[調査の詳細] ビューでは、次の表で説明する [ **調査] グラフ**、[ **アラート**]、[ **メールボックス**]、[ **デバイス**]、[ **ユーザー**]、[ **証拠**]、[ **エンティティ**]、[ **ログ**]、[ **保留中のアクション** ] タブに関する情報を確認できます。

注:

調査の詳細ページに表示される特定のタブは、サブスクリプションの内容によって異なります。 たとえば、サブスクリプションにプラン 2 のMicrosoft Defender Office 365含まれていない場合、[**メールボックス**] タブは表示されません。

| タブ | 説明 |
| --- | --- |
| **Investigation graph (調査グラフ)** | 調査を視覚的に表します。 エンティティを表示し、検出された脅威を一覧表示するとともに、アラートや承認待ちのアクションの有無も示します。グラフ上のアイテムを選択すると、詳細が表示されます。 たとえば、[ **証拠** ] アイコンを選択すると、[ **証拠** ] タブに移動し、検出されたエンティティとその判定を確認できます。 |
| **アラート** | 調査に関連する警告を一覧表示します。 アラートは、ユーザーのデバイス上の脅威保護機能、Office アプリ、Microsoft Defender for Cloud Apps、その他のMicrosoft Defender XDR機能から発生する可能性があります。  [ *サポートされていないアラートの種類]* と表示される場合は、自動調査機能がそのアラートを受け取って自動調査を実行できないことを意味します。 ただし、 [これらのアラートは手動で調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#alerts)できます。 |
| **デバイス** | 調査に含まれるデバイスとその修復レベルを一覧表示します。 (修復レベルは [、デバイス グループの自動化レベルに](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response#review-or-change-the-automation-level-for-device-groups)対応します)。 |
| **メールボックス** | 検出された脅威の影響を受けたメールボックスを一覧表示します。 |
| **Users** | 検出された脅威の影響を受けたユーザー アカウントを一覧表示します。 |
| **証拠** | アラートまたは調査によって発生した証拠の一部を一覧表示します。 判定 (*悪意がある*、*疑わしい*、*不明*、*脅威なし*) と修復状態が含まれます。 |
| **Entities** | それぞれのエンティティの種類に対する判定 (*悪意がある*、*疑わしい*、*脅威なし*) など、分析された各エンティティに関する詳細を提示します。 |
| **Log** | アラートがトリガーされた後に実行されたすべての調査のアクションを時系列で詳細に表示します。 |
| **保留中のアクションの履歴** | 続けるには承認を必要とするアイテムを一覧表示します。 アクション センター (https://security.microsoft.com/action-center) に移動して、保留中のアクションを承認します。 |

### 調査状態

次の表に、調査の状態とそれらが示す内容を示します。

| 調査の状態 | 定義 |
| --- | --- |
| 良性 | アーティファクトが調査され、脅威が見つからなかったと判断されました。 |
| PendingResource | 修復アクションが承認待ちであるか、成果物が見つかったデバイスが一時的に使用できないため、自動調査が一時停止されます。 |
| サポートされていないアラートの種類 | この種類のアラートでは、自動調査を使用できません。 詳細な調査は、高度なハンティングを使用して手動で行うことができます。 |
| 失敗 | 少なくとも 1 つの調査アナライザーで、調査を完了できない問題が発生しました。 修復アクションが承認された後に調査が失敗した場合、修復アクションは引き続き成功している可能性があります。 |
| 修復に成功しました | 自動調査が完了し、すべての修復アクションが完了または承認されました。 |

調査状態の表示方法に関する詳細なコンテキストを提供するために、次の表に、アラートとそれに対応する自動調査の状態を示します。 この表は、セキュリティ運用チームがMicrosoft Defender ポータルに表示する可能性がある内容の例として含まれています。

| アラート名 | 重大度 | 調査の状態 | 状態 | カテゴリ |
| --- | --- | --- | --- | --- |
| Wim ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | 良性 | 解決済み | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| Wpakill hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| GendowsBatch hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| Keygen hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| iso ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| iso ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| pst outlook データ ファイルでマルウェアが検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| pst outlook データ ファイルでマルウェアが検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| MediaGet が検出されました | 中 | 部分的に調査済み | 新規 | マルウェア |
| TrojanEmailFile | 中 | 正常に修復済み | 解決済み | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 良性 | 解決済み | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 良性 | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | PendingResource | 新規 | マルウェア |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-configure-auto-investigation-response"} -->
## Microsoft Defender XDRで自動調査と対応機能を構成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 前提条件を確認し、デバイス グループの自動化レベルを構成し、セキュリティポリシーとアラート ポリシーをチェックして自己復旧ワークフローを有効にすることで、Microsoft Defender XDRでの自動調査と対応を設定します。

Microsoft Defender XDRには、セキュリティ運用チームに多くの時間と労力を節約できる強力な[自動調査と対応機能](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)が含まれています。 [自己修復](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir#how-automated-investigation-and-self-healing-works)機能を使用すると、これらの機能は、セキュリティ アナリストが脅威を調査して対応するために実行する手順を模倣し、より迅速かつより多くのスケーリング機能を備えています。

この記事では、次の手順を使用して[、Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)で自動調査と応答を構成する方法について説明します。

1. 前提条件を確認します。
2. デバイス グループの自動化レベルを確認または変更します。
3. Office 365でセキュリティとアラートのポリシーを確認します。

自動調査と対応を設定した後、 [アクションセンターで修復アクションを閲覧・管理](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions) し、必要に応じて 自動調査設定を更新 できます。

### Microsoft Defender XDRでの自動調査と対応の前提条件

次の表に、Microsoft Defender XDRでの自動調査と対応の要件を示します。

| 要件 | 詳細 |
| --- | --- |
| サブスクリプションの要件 | 次のいずれかのサブスクリプション: <br>- Microsoft 365 E5<br>- Microsoft 365 A5<br>- Microsoft Defender スイート アドオンを使用したMicrosoft 365 E3<br>- Microsoft 365 A5 セキュリティ アドオンを使用したMicrosoft 365 A3<br>- Office 365 E5 プラス Enterprise Mobility + Security E5 + Windows E5<br><br>[「Microsoft Defender XDR ライセンス要件」を](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)参照してください。 |
| ネットワーク要件 | - [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/azure-advanced-threat-protection/what-is-atp) が有効<br>- [Microsoft Defender for Cloud Apps構成済み](https://learn.microsoft.com/ja-jp/cloud-app-security/what-is-cloud-app-security)<br>- [Microsoft Defender for Identity との統合](https://learn.microsoft.com/ja-jp/cloud-app-security/mdi-integration) |
| Windows デバイスの要件 | - ウィンドウズ11<br>- バージョン 1709 以降がインストールされているWindows 10 ([Windows リリース情報](https://learn.microsoft.com/ja-jp/windows/release-information/)を参照)<br>- 次の脅威保護サービスが構成されています。<br>    - [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-windows-client)<br>    - [Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-defender-antivirus/configure-windows-defender-antivirus-features) |
| メール コンテンツと Office ファイルの保護 | - [Office 365のMicrosoft Defenderが構成されている](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-protection-policies)<br>- [Defender for Endpoint の自動調査と修復機能が構成されている](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation) (デバイス上の電子メール メッセージの削除など、手動による応答アクションに必要) |
| アクセス許可 | 自動調査と応答の機能を構成するには、Microsoft Entra ID (https://portal.azure.com) またはMicrosoft 365 管理センター (https://admin.microsoft.com) のいずれかで、次のいずれかのロールが割り当てられている必要があります。 <br>- セキュリティ管理者以上<br><br>保留中のアクションを確認、承認、拒否するなど、自動調査と対応の機能を使用するには、「 [アクション センター タスクに必要なアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks)」を参照してください。 |

### デバイス グループの自動化レベルを確認または変更する

自動調査が実行されているかどうか、および修復アクションが自動的に実行されるか、デバイスの承認時にのみ実行されるかは、organizationのデバイス グループ ポリシーなどの特定の設定によって異なります。 デバイス グループ ポリシーの構成済みの自動化レベルを確認します。 次の手順を実行するには、少なくともセキュリティ管理者である必要があります。

1. https://security.microsoft.comでMicrosoft Defender ポータルに移動し、サインインします。
2. **アクセス許可** の &gt;&gt;&gt;**デバイス グループ** に移動します。
3. デバイス グループ ポリシーを確認します。 特に、[ **修復レベル** ] 列を参照してください。 **完全 - 脅威を自動的に修復** を使用することをお勧めします。 必要な自動化のレベルを取得するには、デバイス グループを作成または編集する必要がある場合があります。 デバイスグループの作成や編集の助けを得るには、以下の記事をご覧ください。

    - [脅威の修復方法](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations#how-threats-are-remediated)
    - [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)

### Office 365でセキュリティとアラート のポリシーを確認する

Microsoft には、特定のリスクを特定するのに役立つ組み込みの [アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies) が用意されています。 これらのリスクには、Exchange 管理者のアクセス許可の乱用、マルウェア アクティビティ、潜在的な外部および内部の脅威、データ ライフサイクル管理リスクなどがあります。 一部のアラートでは、[Office 365で自動調査と応答を](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)トリガーできます。 [Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)機能が正しく構成されていることを確認します。

特定のアラートとセキュリティ ポリシーは自動調査をトリガーできますが、 *電子メールとコンテンツに対して修復アクションは自動的に実行されません*。 代わりに、電子メールと電子メール コンテンツに対するすべての修復アクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)でセキュリティ運用チームによる承認を待っています。

すべてのクラウド メールボックスと Defender for Office 365[の組み込みのセキュリティ機能は](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)、メールとコンテンツの保護に役立ちます。 ユーザーに保護を割り当てるには、Standardと厳密な[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#preset-security-policies-in-eop-and-microsoft-defender-for-office-365)を使用することをお勧めします。

カスタム ポリシーを使用している場合は、[構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して、ポリシー設定をStandardと厳密に事前設定されたセキュリティ ポリシー設定と比較します。 すべてのポリシー設定の詳細な一覧については、「 [クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の表を参照してください。

[アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/alert-policies-defender-portal)は、Defender ポータルの https://security.microsoft.com&gt;**Policies & ルール**&gt;**Alert ポリシー**で確認することも、https://security.microsoft.com/alertpoliciesv2で直接確認することもできます。 [ **脅威管理** ] カテゴリには、いくつかの既定のアラート ポリシーがあります。 **脅威管理**カテゴリのアラート ポリシーの一部では、自動調査と応答をトリガーできます。 詳細については、「 [脅威管理アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#threat-management-alert-policies)」を参照してください。

### 自動調査設定の変更

自動調査および応答機能の設定を変更するには、いくつかのオプションから選択できます。 一部のオプションを次の表に示します。

| これを行うには | 次の手順に従います |
| --- | --- |
| デバイスのグループのオートメーション レベルを指定する | 1. 1 つ以上のデバイス グループを設定します。 「 [デバイス グループの作成と管理」を](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)参照してください。<br>2. Microsoft Defender ポータルで、**アクセス許可**&gt;**エンドポイントのロールとグループ**&gt;**デバイス グループ**に移動します。<br>3. デバイス グループを選択し、その **Automation レベル** の設定を確認します。 （**完全 - 脅威を自動的に修正** を使用することをお勧めします。） [自動調査と修復機能の自動化レベルに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)参照してください。<br>4. すべてのデバイス グループに対して、必要に応じて手順 2 と 3 を繰り返します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-enable"} -->
## Microsoft Defender XDRを有効にする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable
- Service: defender-xdr
- Article date: 2024-08-12
- Summary: Microsoft Defender XDRを有効にし、セキュリティ インシデントと対応の統合を開始する方法について説明します。

**適用対象:**

- Microsoft Defender XDR

[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)は、Office 365のMicrosoft Defender、Microsoft Defender for Endpoint全体で主要な機能を統合することで、インシデント対応プロセスを統合します。Microsoft Defender for Cloud Apps、およびMicrosoft Defender for Identity。 この統合されたエクスペリエンスにより、Microsoft Defender ポータルでアクセスできる強力な機能が追加されます。

Microsoft Defender XDR必要なアクセス許可を持つ対象のお客様がポータルMicrosoft Defenderアクセスすると、自動的にオンになります。 さまざまな前提条件とMicrosoft Defender XDRのプロビジョニング方法については、この記事を参照してください。

### ライセンスの適格性と必要なアクセス許可を確認する

一般に、Microsoft 365 セキュリティ製品のライセンスは、追加のライセンス コストなしでMicrosoft Defender XDRを使用できます。 Microsoft 365 E5、E5 Security、A5、または A5 Security ライセンス、またはサポートされているすべてのサービスへのアクセスを提供するライセンスの有効な組み合わせを取得することをお勧めします。

ライセンス情報に関する詳細については、[ライセンス要件をお読みください](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)。

#### ロールを確認する

Microsoft Defender XDRを有効にするには、次のいずれかのロールが必要です。

- グローバル管理者
- セキュリティ管理者
- セキュリティ オペレーター
- グローバルリーダー
- セキュリティ リーダー
- コンプライアンス管理者
- コンプライアンス データ管理者
- アプリケーション管理者
- クラウド アプリケーション管理者

[Microsoft Entra IDでロールを表示する](https://learn.microsoft.com/ja-jp/azure/active-directory/users-groups-roles/directory-manage-roles-portal)

### ネットワーク ファイアウォールを構成する

ネットワーク ファイアウォールを構成すると、Microsoft Defender ポータル https://security.microsoft.com内を移動しながらスムーズなエクスペリエンスが確保されます。

ファイアウォールの許可リストに、次のページの送信 IP アドレスを追加します。

- [Azure Monitor で使用される IP アドレス](https://learn.microsoft.com/ja-jp/azure/azure-monitor/ip-addresses#outgoing-ports)

さらに、他の Defender サービスが適切に構成されていることを確認します。 構成情報については、次のページを参照してください。

- [プロキシ サーバー Microsoft Defender for Endpointサービスへのアクセスを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server)
- [Microsoft Defender for Office 365 の使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide)
- [Microsoft Defender for Identityのエンドポイント プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)
- [Microsoft Defender for Cloud Appsのポータル アクセスを確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#portal-access)

### サポートされているサービス

Microsoft Defender XDRは、既にデプロイ済みのさまざまなサポートされているサービスのデータを集計します。 データは一元的に処理および保存され、新しい分析情報が特定され、一元化された応答ワークフローが可能になります。 これは、既存の展開、設定、統合されたサービスに関連するデータに影響を与えることなく実行されます。

最適な保護を取得し、Microsoft Defender XDRを最適化するには、サポートされているすべてのサービスをネットワークにデプロイすることをお勧めします。 詳細については、 [サポートされているサービスのデプロイに関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-supported-services)。

### サービスの利用を開始する

Microsoft Defender XDRへのオンボードは簡単です。 ナビゲーション メニューから、 **インシデント & アラート**、 **ハンティング**、 **アクション センター**、 **脅威分析** などの項目を選択して、オンボード プロセスを開始します。

#### データ センターの場所

Microsoft Defender XDRは、Microsoft Defender for Endpoint[で使用されるのと同じ場所](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/data-storage-privacy)にデータを格納して処理します。 Microsoft Defender for Endpointがない場合は、アクティブな Microsoft 365 セキュリティ サービスの場所に基づいて、新しいデータ センターの場所が自動的に選択されます。 選択したデータ センターの場所が画面に表示されます。

Microsoft Defender ポータルで [**ヘルプが必要ですか?**] を選択して、別のデータ センターの場所でのMicrosoft Defender XDRのプロビジョニングに関する Microsoft サポートにお問い合わせください。

注:

以前は、Microsoft Defender for Endpoint は、Microsoft Defender for Cloud を通じて有効にすると、欧州連合 (EU) のデータセンターに自動的にプロビジョニングされていました。 Microsoft Defender XDRは、過去に Defender for Endpoint をプロビジョニングした顧客に対して、同じ EU データ センターで自動的にプロビジョニングされます。

#### サービスが有効になっていることを確認する

サービスがプロビジョニングされると、次の機能が追加されます。

- [イベント管理](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)
- [アラート キュー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)
- [自動化された調査と対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)を管理するアクション センター
- [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) 機能
- 脅威の分析

[Image: Microsoft Defender XDR機能を備えたMicrosoft Defender ポータルのナビゲーション ウィンドウ]*Microsoft Defenderインシデント管理やその他の機能を備えたポータル*

#### Microsoft Defender for Identity データの取得

Microsoft Defender for Cloud Appsとの統合を有効にするには、少なくとも 1 回はMicrosoft Defender for Cloud Appsにログインする必要があります。

### サポートを利用する

Microsoft Defender XDRのオンに関してよく寄せられる質問に対する回答を得るには、[FAQ を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable-faq)。

Microsoft サポート スタッフは、テナントでサービスと関連リソースのプロビジョニングまたはプロビジョニング解除を行うことができます。 詳細については、Microsoft Defender ポータルで [**ヘルプが必要ですか?** ] を選択します。 サポートに問い合わせる際は、Microsoft Defender XDR についてお伝えください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-enable-faq"} -->
## Microsoft Defender XDR のよく寄せられる質問 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable-faq
- Service: defender-xdr
- Article date: 2025-01-17
- Summary: Microsoft Defender XDRに関連するトピックと問題に関してよく寄せられる質問に対する回答を取得します。

必要なライセンスとアクセス許可、サポート サービスの展開、初期設定、フィードバックなど、[Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)に関してよく寄せられる質問に対する回答をお読みください。

サービスを有効にする方法については、「[Microsoft Defender XDRを有効にする」を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)。

### Microsoft 365 E5 ライセンスがありません。 Microsoft Defender XDRを引き続き使用できますか?

次の E5 以外のライセンスをお持ちのお客様は、Microsoft Defender XDRを使用できます。

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Defender for Office 365 (プラン 2)

サポートされているライセンスの完全な一覧については、 [ライセンス要件に関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)。

### Microsoft Defender XDRの使用を開始するには、何かをインストールまたはデプロイする必要がありますか?

いいえ。Microsoft Defender XDRは、既にデプロイした Microsoft 365 セキュリティ サービスのデータを統合します。 オンにすると、インシデント、自動化、ハンティング エクスペリエンスが、デプロイされた製品のスコープ内で動作し始めます。 これらの製品が適切に展開されていない場合、Microsoft Defender XDRはデータを表示せず、何もアクションを実行できません。

Microsoft Defender XDR エクスペリエンスを最適化するには、サポート*されているすべての*[Microsoft 365 セキュリティ製品とサービス](https://learn.microsoft.com/ja-jp/defender-xdr/deploy-supported-services)を展開することをお勧めします。

### Microsoft Defender XDRはどこでデータを処理して格納しますか?

Microsoft Defender XDRは、統合されたデータが処理および格納されるデータ センターに最適な場所を自動的に選択します。 Microsoft Defender for Endpointがある場合は、Defender for Endpoint で使用されているのと同じ場所が選択されます。

注:

Microsoft Defender for Endpoint、Microsoft Defender for Cloud を介してオンにすると、欧州連合 (EU) データ センターで自動的にプロビジョニングされます。 Microsoft Defender XDRは、この方法でMicrosoft Defender for Endpointをプロビジョニングした顧客に対して、同じ EU データ センターで自動的にプロビジョニングされます。

データ センターの場所は、Microsoft Defender XDRの設定ページ (**[設定] &gt; Microsoft Defender XDR**) にサービスがプロビジョニングされる前後に表示されます。 別のデータ センターの場所を使用する場合は、Microsoft Defender ポータルで [**ヘルプが必要ですか?**] を選択して、Microsoft サポートに問い合わせてください。

### Microsoft Defender XDRにアクセスできる場所

Microsoft Defender XDRは https://security.microsoft.com にあります。

### Microsoft Defender XDRにアクセスするには、どのようなアクセス許可が必要ですか?

次のMicrosoft Entraロールが割り当てられているアカウントは、Microsoft Defender XDRの機能とデータにアクセスできます。

- [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)
- [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)
- [セキュリティ オペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-operator)
- [グローバル リーダー](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-reader)
- [セキュリティ リーダー](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader)
- [コンプライアンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#compliance-administrator)
- [コンプライアンス データ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#compliance-data-administrator)
- [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)
- [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)

注:

Microsoft Defender for Endpoint でのロールベースのアクセス制御設定は、データへのアクセスに影響を与えます。 詳細については、[Microsoft Defender XDRへのアクセスの管理に関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)。

Microsoft Defender XDR プレビュー プログラムを実行している場合は、新しい Microsoft Defender 365 ロールベースのアクセス制御 (RBAC) モデルも体験できます。 詳細については、「[ロールベースのアクセス制御 (RBAC) モデルMicrosoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

### Microsoft Defender XDRの既定のタイム ゾーンは何ですか?

既定では、Microsoft Defender XDRは UTC タイム ゾーンに時刻情報を表示します。 この設定を変更して、ローカル タイム ゾーンを使用することもできます。

タイム ゾーンを変更するには、Microsoft Defender ポータルにサインインし**、[システム &gt;設定] &gt; Microsoft Defenderポータル**に移動し、目的のタイム ゾーンを選択します。 ブラウザーを更新して、変更がすぐに適用されるようにします。

タイム ゾーンの設定は、インシデントに表示される日付と時刻、自動調査と修復、高度なハンティングに適用されます。

### 新しいMicrosoft Defender XDR機能と UI の更新プログラムについて学習するにはどうすればよいですか?

Microsoft では、次のようなさまざまなチャネルを通じて、定期的に情報を提供しています。

- [Microsoft Defender XDR Blog](https://techcommunity.microsoft.com/category/microsoft-defender-xdr/blog/microsoftthreatprotectionblog) のブログ投稿
- [Defender の月次ニュース](https://aka.ms/defendernews)に移動する
- Microsoft 365 管理センターの[メッセージ センター](https://learn.microsoft.com/ja-jp/Microsoft-365/admin/manage/message-center)

[プレビュー機能](https://learn.microsoft.com/ja-jp/defender-xdr/preview)を有効にして、一般公開されている最新のエクスペリエンスを取得します。

### Microsoft Defender XDRに関するフィードバックや提案を提供するにはどうすればよいですか?

お客様のフィードバックは、高度な攻撃から環境を保護するのに役立ちます。 フィードバックを提供することで、エクスペリエンス、印象、要求を共有します。

Microsoft Defender ポータルで、右上にあるフィードバック アイコンを選択し、フィードバックを提供します。

[Image: フィードバック アイコンが強調表示されているポータル メニューのスクリーンショット]

エクスペリエンスを評価し、気に入った内容や改善が可能な場所の詳細を提供します。 フィードバックに関する問い合わせを選択することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-notifications-incidents"} -->
## 電子メールでインシデント通知を取得する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-notifications-incidents
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルで、新しいインシデントまたはインシデントの更新に関する通知を受け取る電子メール通知を設定します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

スタッフにメール通知を設定して、新しいインシデントや既存のインシデントの更新に関する通知を受け取ることができます。 以下に基づいてメール通知を受け取ることを選択できます:

- アラートの重大度
- アラート ソース
- デバイス グループ

**特定のサービス ソースに対してのみ電子メール通知を受信することを選択**する: 電子メール通知を取得する特定のサービス ソースを簡単に選択できます。

**特定の検出源でより細かく表示**される:特定の検出源に対してのみメール通知を受け取ることができます。

**検出またはサービスソースごとに重度を設定する**:各サービスソースまたは検出元ごとに特定の重大度のみメール通知を受け取ることが可能です。 たとえば、EDR の中および高レベルのアラートと、Microsoft Defender Experts のすべての重大度のアラートについて通知を受信できます。

電子メール通知には、インシデント名、重大度、カテゴリなどのインシデントに関する重要な詳細が含まれています。 インシデントに直接移動し、すぐに分析を開始することもできます。 詳細については、「 [インシデントの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。

電子メール通知で受信者を追加または削除できます。 新しい受信者は、追加後にインシデントに関する通知を受け取ります。

注:

電子メール通知 **の設定** を構成するには、[セキュリティ設定の管理] アクセス許可が必要です。 基本的なアクセス許可管理を使用することを選択した場合、セキュリティ管理者以上のロールを持つユーザーは電子メール通知を構成できます。  同様に、organizationがロールベースのアクセス制御 (RBAC) を使用している場合は、管理が許可されているデバイス グループに基づいて通知を作成、編集、削除、および受信することしかできません。

### 電子メール通知のルールを作成する

次の手順に従って新しいルールを作成し、メール通知設定をカスタマイズします。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動します。 ナビゲーション ウィンドウで、[**設定] &gt; Microsoft Defender XDR**を選択し、[全般] **で [Email通知**] を選択します。
2. [インシデント] タブ **で** 、[ **インシデント通知ルールの追加]** を選択します。
3. [ **基本** ] ページで、ルール名と説明を入力し、[ **次へ**] を選択します。
4. [ **通知の設定]** ページで、次の構成を行います。

    - **アラートの重大度** - インシデント通知をトリガーするアラートの重大度を選択します。 たとえば、重大度の高いインシデントについてのみ通知する場合は、[ **高**] を選択します。
    - **デバイス グループ スコープ** - すべてのデバイス グループを指定するか、テナント内のデバイス グループの一覧から選択できます。
    - **インシデントごとに 1 つの通知のみを送信する - インシデントごとに** 1 つの通知を必要とするかどうかを選択します。
    - [**メールに組織名を含める**] - 組織名をメール通知に表示する場合に選択します。
    - [**テナント固有のポータル リンクを含める**] - 特定の Microsoft 365 テナントにアクセスするため、メール通知にテナント ID を含むリンクを追加する場合、選択してください。

    [Image: Microsoft Defender ポータルのインシデント電子メール通知の [通知設定] ページのスクリーンショット。]
5. [**次へ**] を選択します。 [ **受信者** ] ページで、インシデント通知を送信するメール アドレスを追加します。 新しいメール アドレスを入力した後、[ **追加] を** 選択します。 通知をテストし、受信者が受信トレイで受信することを確認するには、[ **テストメールの送信**] を選択します。
6. [**次へ**] を選択します。 [ **ルールの確認** ] ページで、ルールの設定を確認し、[ **ルールの作成**] を選択します。 受信者は設定したルール設定に基づいてメールでインシデント通知を受け取り始めます。

既存のルールを編集するには、ルールの一覧から選択します。 ルール名が表示されたウィンドウで、[ **ルールの編集** ] を選択し、[ **基本**]、[ **通知設定**]、[ **受信者]** ページで変更を行います。

Warning

通知ルールを削除すると、その通知ルールは完全に削除され、元に戻すことはできません。

ルールを削除するには、ルールの一覧からルールを選択します。 ルール名が表示されたウィンドウで、[削除] を選択 **します**。

インシデントのメール通知を受け取ったら、すぐにインシデントの現場に行き調査を始めることができます。 インシデントの調査の詳細については、「インシデントの [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-permissions"} -->
## Microsoft Entra のグローバル ロールを使用して Microsoft Defender XDR へのアクセスを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions
- Service: defender-xdr
- Article date: 2024-05-08
- Summary: グローバル ロールを使用してMicrosoft Defender XDR機能へのアクセスMicrosoft Entra管理する方法について説明します。

注:

Microsoft Defender XDRユーザーは、一元化されたアクセス許可管理ソリューションを利用して、さまざまな Microsoft セキュリティ ソリューション全体でユーザーのアクセスとアクセス許可を制御できるようになりました。 [Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) の詳細について説明します。

Microsoft Defender XDRへのアクセスを管理するには、次の 2 つの方法があります。

- **グローバル Microsoft Entra ロール**
- **カスタム ロールへのアクセス**

次の**グローバル Microsoft Entra ロール**が割り当てられているアカウントは、Microsoft Defender XDR機能とデータにアクセスできます。

- グローバル管理者
- セキュリティ管理者
- セキュリティ オペレーター
- グローバルリーダー
- セキュリティ リーダー

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

これらのロールを持つアカウントを確認するには、[Microsoft Defender ポータルで \[アクセス許可\] を表示します](https://security.microsoft.com/permissions)。

**カスタム ロール** アクセスは、Microsoft Defender XDRの機能であり、Microsoft Defender XDR内の特定のデータ、タスク、および機能へのアクセスを管理できます。 カスタム ロールは、グローバル Microsoft Entra ロールよりも制御性が高く、必要な最小限のロールで必要なアクセスのみをユーザーに提供します。 カスタム ロールは、グローバル Microsoft Entra ロールに加えて作成できます。 [カスタム ロールの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles)。

注:

この記事は、グローバル Microsoft Entra ロールの管理にのみ適用されます。 カスタム ロールベースのアクセス制御の使用の詳細については、「ロールベースのアクセス[制御のカスタム ロール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles)」を参照してください。

### 機能へのアクセス

特定の機能へのアクセスは、[Microsoft Entraロール](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference)によって決まります。 自分またはユーザー グループに新しいロールを割り当てる必要がある特定の機能にアクセスする必要がある場合は、グローバル管理者に問い合わせてください。

#### 保留中の自動化タスクを承認する

「[調査と修復の自動化](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions)」 は、調査中に見つかったメール、転送ルール、ファイル、持続性機構など、その他の成果物に対処できます。 明示的な承認が必要な保留中のアクションを承認または拒否するには、Microsoft 365 に特定の役割が割り当てられている必要があります。 詳細については、「[アクションセンターの権限](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center#required-permissions-for-action-center-tasks)」をご覧ください。

### データへのアクセス

Microsoft Defender XDR データへのアクセスは、Microsoft Defender for Endpoint のロールベースのアクセス制御 (RBAC) でユーザー グループに割り当てられたスコープを使用して制御できます。 アクセスのスコープが Defender for Endpoint 内の特定のデバイス セットに限定されていない場合は、Microsoft Defender XDR内のデータにフル アクセスできます。 ただし、アカウントの範囲が設定されると、範囲内のデバイスに関するデータのみが表示されます。

たとえば、Microsoft Defender for Endpointロールを持つ 1 つのユーザー グループにのみ属していて、そのユーザー グループに販売デバイスのみにアクセス権が付与されている場合、Microsoft Defender XDRの販売デバイスに関するデータのみが表示されます。 [Microsoft Defender for Endpointの RBAC 設定の詳細](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/rbac)

#### Microsoft Defender for Cloud Apps のアクセス制御

プレビュー中、Microsoft Defender XDRでは、Defender for Cloud Apps設定に基づくアクセス制御は適用されません。 Microsoft Defender XDRデータへのアクセスは、これらの設定の影響を受けません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-remediation-actions"} -->
## 修復アクションに関する通知を受け取る - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-remediation-actions
- Service: defender-xdr
- Article date: 2025-04-28
- Summary: Microsoft Defender ポータルで自動調査に従う修復アクションの概要を取得する

重要

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defender for Endpointアラートと修復で手動でトリガーできるようになります。

- エンドポイントのDefenderの AIR 検出と応答機能は、Microsoft Defender for Endpointの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。
- この変更は、Microsoft Defender for Endpointにのみ適用されます。 Defender for Office 365の AIR 機能は引き続き使用できます。

自動調査中と自動調査後に、悪意のあるアイテムまたは疑わしいアイテムに対する修復アクションが特定されます。 一部の種類の修復アクションは、エンドポイントとも呼ばれるデバイスで実行されます。 その他の修復アクションは、ID、アカウント、および電子メール コンテンツに対して実行されます。 さらに、一部の種類の修復アクションは自動的に実行されますが、他の種類の修復アクションはorganizationのセキュリティ チームによって手動で実行されます。 自動調査によって 1 つ以上の修復アクションが実行されると、修復アクションが実行、承認、または拒否された場合にのみ調査が完了します。

重要

修復アクションが自動的に実行されるか、承認にのみ実行されるかは、自動化レベルなどの特定の設定によって異なります。 詳細については、次の記事を参照してください。

- [Microsoft Defender XDRで自動調査と対応機能を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)
- [Microsoft Defender for Identityでアクション アカウントを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-action-accounts)
- [デバイスでの脅威の修復方法](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)
- [電子メール & コラボレーション コンテンツに対する脅威と修復アクション](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions#threats-and-remediation-actions)

次の表は、Microsoft Defender XDRで現在サポートされている修復アクションをまとめたものです。

| デバイス (エンドポイント) 修復アクション | メールの修復アクション | ユーザー (アカウント) |
| --- | --- | --- |
| - 調査パッケージを収集 - デバイスを分離する (この操作は元に戻すことができます)- コンピューターのオフボード - コードの実行を解放する - 検疫からの解放 - 要求サンプル - コードの実行を制限する (このアクションは元に戻すことができます) - ウイルス対策スキャンの実行 - 停止して隔離 - ネットワークからのデバイスを含む | - URL をブロック (クリック時)- 電子メール メッセージまたはクラスターを論理的に削除する- 検疫メール- メールの添付ファイルを検疫する- 外部メール転送をオフにする | - ユーザーを無効にする- ユーザー パスワードをリセットする- ユーザーが侵害されたことを確認する |

修復アクションは、保留中の承認または既に完了しているかどうかに関係なく、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)で表示できます。

### 自動調査に従う修復アクション

自動調査が完了すると、関係するすべての証拠に対して評決が下されます。 判定に応じて、修復アクションが特定されます。 修復アクションが自動的に実行される場合もあれば、修復アクションが承認を待機する場合もあります。 すべて [、自動調査と応答の構成](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)方法によって異なります。

考えられる判定と結果を次の表に示します。

| 判定 | 影響を受けるエンティティ | 結果 |
| --- | --- | --- |
| Malicious (悪意のある) | デバイス (エンドポイント) | 修復アクションは自動的に実行されます（組織の[デバイス グループ](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response#review-or-change-the-automation-level-for-device-groups)が**フル - 脅威を自動的に修復**に設定されている場合） |
| 危害を受けた | ユーザー | 修復アクションが自動的に実行されます |
| Malicious (悪意のある) | メールのコンテンツ (URL または添付ファイル) | 推奨される修復アクションが承認待ちになります |
| 疑わしい | デバイスまたはメールのコンテンツ | 推奨される修復アクションが承認待ちになります |
| 脅威なし | デバイスまたはメールのコンテンツ | 必要な修復アクションはありません |

### 手動で実行される修復アクション

自動調査に従う修復アクションに加えて、セキュリティ運用チームは特定の修復アクションを手動で実行できます。 それらの操作を次に示します。

- デバイスの分離やファイル検疫などの手動デバイス アクション
- メール メッセージのソフト削除などの手動メール操作
- ユーザーパスワードの無効化やリセットなど、ユーザーの手動操作
- デバイス、ユーザー、またはメールに対する[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) アクション
- メールコンテンツに対する[エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)アクション (メールを迷惑メールに移動する、電子メールを論理的に削除する、メールをハード削除するなど)
- ファイルの削除、プロセスの停止、スケジュールされたタスクの削除など、手動 [のライブ応答](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/live-response) アクション
- デバイスの分離、ウイルス対策スキャンの実行、ファイルに関する情報の取得など、Microsoft Defender for Endpoint [API を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis#microsoft-defender-for-endpoint-apis)使用したライブ応答アクション
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-response-actions-notifications"} -->
## 応答アクションの電子メール通知を取得する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-response-actions-notifications
- Service: defender-xdr
- Article date: 2026-06-15
- Summary: Microsoft Defender XDRで手動および自動応答アクションの通知を受け取る電子メール通知を設定します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Defender ポータルで電子メール通知を設定して、手動または自動応答アクションについて通知できます。

手動対応アクションは、セキュリティ チームが脅威を阻止したり、攻撃の調査を支援したりするために使用できるアクションです。 これらのアクションは、環境内で有効になっている Defender ワークロードによって異なります。

自動応答アクションとは、Microsoft Defenderにおける脅威への調査と解決を自動的にスケールさせる機能です。 自動修復機能は、 [自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption) と [自動調査と対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)で構成されます。

注:

電子メール通知 **の設定** を構成するには、[セキュリティ設定の管理] アクセス許可が必要です。 基本的なアクセス許可管理を使用する場合、セキュリティ管理者以上のロールを持つユーザーは、電子メール通知を構成できます。 同様に、organizationが[ロールベースのアクセス制御 (RBAC) を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)使用している場合は、管理が許可されているデバイス グループに基づく通知のみを作成、編集、削除、および受信できます。

### 電子メール通知のルールを作成する

注:

応答アクションの電子メール通知では、現在、応答アクションを含むカスタム検出はサポートされていません。

電子メール通知のルールを作成するには、次の手順を実行します。

1. Microsoft Defender ポータルのナビゲーション ウィンドウで、[**設定] &gt; Microsoft Defender XDR**を選択します。 [**全般**] で、[**通知のEmail**] を選択します。 [ **アクション]** タブに移動します。

    [Image: [Microsoft Defender XDR設定] ページの [アクション] タブ]
2. [ **通知ルールの追加] を選択します**。 [基本] の下にルール名と説明を追加します。 Name フィールドと Description フィールドはどちらも、文字、数字、およびスペースのみを受け入れます。

    [Image: 通知ルールの追加の [基本] セクション]
3. ウィンドウの下部にある [**次へ**] を選択して、[**通知設定**] セクションに進みます。
4. [ **通知設定** ] セクションで、アクションの種類、状態、アクションのソースを選択できます。

    [Image: 通知ルールの追加の [通知設定] セクション]
5. [ **アクション ソース**] で、手動または自動応答アクションの通知を受け取るかどうかを選択します。 両方のオプションを選択できます。
6. [アクション] の下に表示されるチェックリストで、特定の応答アクションを選択 **します**。 チェックリストで使用できる複数のアクションを選択できます。 応答アクションは、環境内で有効になっている Defender ワークロードによって異なります。 選択したすべてのアクションは、完了時に [アクション] フィールドに表示されます。

    [Image: 通知ルールの追加の [通知設定] セクションの [アクション] フィールドを強調表示する]
7. [ **デバイス グループ] スコープ**で応答アクションが適用されるデバイス グループに基づいて通知を受け取ることができます。 現在および将来のすべてのデバイス グループで実行された応答アクションを通知するには、[ **すべてのデバイス** グループ] を選択します。 選択したデバイス グループに属するデバイスで実行された応答アクションが通知されるようにするには、[ **選択したデバイス グループ**] を選択します。

    [Image: 通知の追加規則の [通知設定] セクションで [デバイス グループ] スコープを強調表示する]
8. **アクションの状態** フィールドで、アクションが完了した場合または失敗した場合に通知を受け取る場合は選択します。 使用可能なすべてのオプションを選択できます。
9. ウィンドウの下部にある [ **次へ** ] を選択して、[ **受信者** ] セクションに進みます。 または、[基本] セクションに戻るには、[ **戻る**] を選択します。
10. [ **受信者** ] セクションでは、通知を受信する 1 つ以上のメール アドレスを追加できます。 各アドレスの末尾にコンマを追加して、複数のアドレスを区切ります。 [ **追加] を** 選択して受信者を追加します。 アドレスを正常に追加すると、ウィンドウの下部に受信者が表示されます。

    [Image: 通知ルールの [受信者] セクションに複数のアドレスを追加する]
11. [ **テスト メールの送信**] を選択して、通知をテストします。 ウィンドウの下部にある [ **次へ** ] を選択して、[ **ルールの確認** ] セクションに進みます。
12. [ **ルールの確認** ] セクションでルールの詳細を確認します。 各セクションの詳細の下にある **[編集]** を選択すると、詳細を編集できます。

    [Image: [ルールの確認] セクションで [編集] オプションを強調表示する]
13. ウィンドウの下部にある [ **送信]** を選択して、ルールの作成を完了します。 受信者は、構成した通知ルールの設定に基づいて、電子メールで通知の受信を開始します。 新しいルールは、[アクション] タブの [通知ルール] の一覧に表示されます。
14. 通知ルールを編集または削除するには、一覧からルールを選択します。 [ **編集] を** 選択して、ルールの詳細を変更します。

    Warning

    通知ルールの削除は永続的であり、元に戻すことはできません。

    [ **削除] を選択** してルールを削除します。

    [Image: ルール リスト ビューでの [編集] オプションと [削除] オプションの強調表示]

メール通知を受け取ったら、通知で参照されている応答アクションに直接移動して、通知を確認または修復できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/m365d-threat-analytics-notifications"} -->
## 脅威分析の更新に関する電子メール通知を取得する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/m365d-threat-analytics-notifications
- Service: defender-xdr
- Article date: 2026-06-16
- Summary: 電子メール通知を設定して、Microsoft Defender XDRの新しい脅威分析レポートの通知を受け取ります。

[脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)レポートで更新プログラムを送信する電子メール通知を設定できます。 これらの通知は、新しい脅威分析レポートが発行されたとき、または既存のレポートがMicrosoft Defender XDRで更新されたときに、セキュリティ管理者とアナリストに警告します。 この記事では、通知ルールの作成、追跡するレポートの種類またはタグの選択、受信者の追加について説明します。

### レポートの更新に関する電子メール通知を設定する

脅威分析レポートの電子メール通知を設定するには、次の手順を実行します。

1. Microsoft Defender ポータルのナビゲーション ウィンドウで、[**設定] &gt; Microsoft Defender XDR**を選択します。 [**全般**] で、[**通知のEmail**] を選択します。
2. [ **脅威分析** ] タブで、[ **+ 通知ルールの作成**] を選択します。 フライアウトが表示されます。
3. ポップアップに記載されている手順に従います。 まず、新しいルールに名前を付けます。 説明フィールドは省略可能ですが、名前が必要です。 説明フィールドのチェックボックスを使用して、ルールのオン/オフを切り替えることができます。

    注:

    新しい通知ルールの名前と説明フィールドは、英語の文字と数字のみを受け入れます。 スペース、ダッシュ、アンダースコアなどの句読点はサポートされていません。

    [Image: ルールの詳細が入力され、ルールが有効になっている通知ルールの名前付け手順のスクリーンショット]
4. 通知を受け取るレポートを選択します。 新しく発行または更新されたすべてのレポート、または特定の種類のレポート、または特定のタグを持つレポートについてのみ更新することができます。

    [Image: ランサムウェア タグが選択され、通知の種類が選択可能な通知構成手順のスクリーンショット]
5. 通知メールを受信する受信者を少なくとも 1 人追加します。 この画面を使用して、通知設定をチェックするテストメールを送信することもできます。

    [Image: 3 人の受信者とテストメールが送信されたことを確認する受信者ステップのスクリーンショット]
6. 新しいルールを確認します。 各サブセクションの最後にある **[編集]** を選択して、設定を変更します。 レビューが完了したら、[ルールの **作成**] を選択します。

    [Image: 作成前に通知ルールを編集するオプションを示すレビュー手順のスクリーンショット]
7. [ **完了] を選択** してプロセスを完了し、ポップアップを閉じます。

    [Image: サイドバーに沿って緑色のチェックマークが表示され、メイン領域に緑色のチェック マークが表示されているルール作成画面のスクリーンショット]

新しいルールが脅威分析メール通知の一覧に表示されるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/malware-naming"} -->
## Microsoft がマルウェアに名前を付けする方法 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/malware-naming
- Service: defender-xdr
- Article date: 2025-05-09
- Summary: Microsoft Defender ウイルス対策およびその他の Microsoft マルウェア対策で使用されるマルウェアの名前付け規則について説明します。

コンピューターウイルス対策研究所 (CARO) マルウェアの名前付けスキームに従って検出するマルウェアと不要なソフトウェアに名前を付けます。 スキームでは、次の形式が使用されます。

[Image: Microsoft がマルウェアの名前を特定する方法]

アナリストは、特定の脅威を調査するときに、各コンポーネント名が何であるかを判断します。

### タイプ

種類は、マルウェアがコンピューターで実行する内容を表します。 Microsoft 製品で検出されるさまざまな種類のマルウェアを次に示します。

#### マルウェア

Microsoft が検出するマルウェアの種類を次に示します。 Microsoft がマルウェアを定義する方法の詳細については、「 [Microsoft がマルウェアと望ましくない可能性のあるアプリケーション - マルウェアを識別する方法](https://learn.microsoft.com/ja-jp/defender-xdr/criteria#malware)」を参照してください。

```
* Backdoor
* Constructor
* DDoS
* Exploit
* HackTool
* Joke
* Password Stealer (PWS)
* Ransom
* Rogue
* Spammer
* Spoofer
* Trojan
* TrojanClicker
* TrojanDownloader
* TrojanNotifier
* TrojanProxy
* TrojanSpy
* VirTool
* Virus
* Worm
```

#### 望ましくないソフトウェア

Microsoft 製品が検出する望ましくないソフトウェアの種類を次に示します。 不要なソフトウェアとは何か、不要なソフトウェアとして分類されるものの詳細については、「 [不要なソフトウェア](https://learn.microsoft.com/ja-jp/defender-xdr/criteria#unwanted-software)」を参照してください。

```
* Adware
* BrowserModifier
* Misleading
* MonitoringTool
* Program
* SoftwareBundler
* UwS
```

#### 望ましくない可能性のあるアプリケーション

Microsoft 製品が検出する望ましくない可能性のあるアプリケーション (PUA) の種類を次に示します。 PUA とは何かを知るために、「 [望ましくない可能性のあるアプリケーション (PUA)」](https://learn.microsoft.com/ja-jp/defender-xdr/criteria#potentially-unwanted-application-pua)を参照してください。

```
* PUA
* App
* PUAAdvertising
* PUATorrent
* PUAMiner
* PUAMarketing
* PUABundler
* PUADlManager
```

#### 改ざんソフトウェア

\*改ざんとして検出された**改ざん** ソフトウェアは、デバイスのセキュリティを低下させる可能性のあるツールです。 詳細については、「 [改ざんソフトウェア](https://learn.microsoft.com/ja-jp/defender-xdr/criteria#tampering-software)」を参照してください。

#### 脆弱なソフトウェア

Microsoft 製品が検出する脆弱なソフトウェアの種類を次に示します。 [脆弱性のあるソフトウェア](https://learn.microsoft.com/ja-jp/defender-xdr/criteria#vulnerable-software)でこの検出について詳しく知る。

```
* Vulnerable
* VulnerableDriver
```

#### その他のマルウェアの種類

Microsoft では、\***Behavior** と \***Tool** の種類のマルウェアも検出します。

### Platforms

プラットフォームは、マルウェアを互換性のあるオペレーティング システム (Windows、macOS、Android など) に誘導します。 プラットフォームのガイダンスは、プログラミング言語とファイル形式にも使用されます。

#### オペレーティング システム

```
* AndroidOS: Android operating system
* DOS: MS-DOS platform
* EPOC: Psion devices
* FreeBSD: FreeBSD platform
* iOS: iPhone operating system
* Linux: Linux platform
* macOS: MAC 9.x platform or earlier
* macOS_X: macOS X or later
* OS2: OS2 platform
* Palm: Palm operating system
* Solaris: System V-based Unix platforms
* SunOS: Unix platforms 4.1.3 or lower
* SymbOS: Symbian operating system
* Unix: general Unix platforms
* Win16: Win16 (3.1) platform
* Win2K: Windows 2000 platform
* Win32: Windows 32-bit platform
* Win64: Windows 64-bit platform
* Win95: Windows 95, 98 and ME platforms
* Win98: Windows 98 platform only
* WinCE: Windows CE platform
* WinNT: WinNT
```

#### スクリプト言語

```
* ABAP: Advanced Business Application Programming scripts
* ALisp: ALisp scripts
* AmiPro: AmiPro script
* ANSI: American National Standards Institute scripts
* AppleScript: compiled Apple scripts
* ASP: Active Server Pages scripts
* AutoIt: AutoIT scripts
* BAS: Basic scripts
* BAT: Basic scripts
* CorelScript: Corelscript scripts
* HTA: HTML Application scripts
* HTML: HTML Application scripts
* INF: Install scripts
* IRC: mIRC/pIRC scripts
* Java: Java binaries (classes)
* JS: JavaScript scripts
* LOGO: LOGO scripts
* MPB: MapBasic scripts
* MSH: Monad shell scripts
* MSIL: .NET intermediate language scripts
* Perl: Perl scripts
* PHP: Hypertext Preprocessor scripts
* Python: Python scripts
* SAP: SAP platform scripts
* SH: Shell scripts
* VBA: Visual Basic for Applications scripts
* VBS: Visual Basic scripts
* WinBAT: Winbatch scripts
* WinHlp: Windows Help scripts
* WinREG: Windows registry scripts
```

#### マクロ

```
* A97M: Access 97, 2000, XP, 2003, 2007, and 2010 macros
* HE: macro scripting
* O97M: Office 97, 2000, XP, 2003, 2007, and 2010 macros - those that affect Word, Excel, and PowerPoint
* PP97M: PowerPoint 97, 2000, XP, 2003, 2007, and 2010 macros
* V5M: Visio5 macros
* W1M: Word1Macro
* W2M: Word2Macro
* W97M: Word 97, 2000, XP, 2003, 2007, and 2010 macros
* WM: Word 95 macros
* X97M: Excel 97, 2000, XP, 2003, 2007, and 2010 macros
* XF: Excel formulas
* XM: Excel 95 macros
```

#### その他のファイルの種類

```
* ASX: XML metafile of Windows Media .asf files
* HC: HyperCard Apple scripts
* MIME: MIME packets
* Netware: Novell Netware files
* QT: Quicktime files
* SB: StarBasic (StarOffice XML) files
* SWF: Shockwave Flash files
* TSQL: MS SQL server files
* XML: XML files
```

### ファミリ

同じ作成者への属性など、一般的な特性に基づくマルウェアのグループ化。 セキュリティ ソフトウェア プロバイダーは、同じマルウェア ファミリに異なる名前を使用する場合があります。

### バリアント文字

マルウェア ファミリの個別のバージョンごとに順番に使用されます。 たとえば、バリアント **".AF"** の検出は、バリアント " の検出後に作成されます **。AE"**。

### サフィックス

**で**始まるサフィックスは、Microsoft が内部的に使用するインジケーターです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-case-templates"} -->
## Microsoft Defenderポータルでケーステンプレートを設定する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルでサポートされるケースタイプごとにカスタムフィールド、カスタムステータス、SLAポリシーの設定方法を学びましょう。

Microsoft Defenderポータルで対応するケースタイプのケース管理設定を設定するためにケーステンプレートを使用します。 ケーステンプレートは、管理者が組織のSecOpsワークフロー向けにカスタムフィールド、カスタムステータス、SLAポリシーを標準化するのに役立ちます。

ケース管理の概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### カスタムフィールドの設定

カスタムフィールドを使って組織固有のケース情報を取得できます。 カスタムフィールドは、トリアージ、調査、修復、引き継ぎ、報告のためにセキュリティオペレーションセンターが必要とする情報を分析するのに役立ちます。

#### カスタム フィールドを作成する

ユーザー設定フィールドを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **カスタムフィールド**を選択します。
6. **を選択して**を作成します。

    [Image: カスタムフィールド作成ペインのスクリーンショットで、フィールド名、タイプ、必要なオプション、デフォルト値設定が入っています。]
7. **フィールド名**にカスタムフィールドの名前を入力します。
8. **フィールド説明**欄に説明を入力します。
9. **フィールドタイプ**でフィールドタイプを選択します。
10. フィールドオプションを設定しましょう。

    Note

    利用可能な選択肢は、分野の種類によって異なります。
11. アナリストにフィールドの記入を求めるには **、「Field required**」を選択してください。
12. 必要に応じてデフォルト値を設定してください。
13. **保存**を選びます。

#### カスタムフィールドを編集する

カスタムフィールドを編集するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **カスタムフィールド**を選択します。
6. 編集したいカスタムフィールドを選択してください。
7. **[編集]** を選択します。
8. フィールドの設定を更新します。
9. **保存**を選びます。

#### カスタムフィールドを無効にする

カスタムフィールドを無効にするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **カスタムフィールド**を選択します。
6. 無効にしたいカスタムフィールドを選択してください。
7. **無効にする**を選択します。

#### ユーザー設定フィールドを削除する

カスタムフィールドを削除するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **カスタムフィールド**を選択します。
6. 削除したいカスタムフィールドを選択してください。
7. **を選択して、**を削除します。
8. **確認**を選択します。

### カスタムステータスの設定

カスタムステータスを使って、組織固有のステータスをケースライフサイクルに追加しましょう。 カスタムステータスは **新規**、 **オープン**、 **クローズ** のライフサイクルカテゴリーにまとめられています。

デフォルトステータスは削除できません。

#### カスタムステータスの作成

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **カスタムステータス**を選択します。

    [Image: 新規、オープン、クローズのライフサイクルカテゴリーにまとめられたカスタムケースの状態を示すスクリーンショット。]
6. ステータスを追加したいライフサイクルカテゴリで「 **追加**」を選択してください。
7. カスタムステータスのために名前を入力してください。
8. ステータスを追加するにはチェックマークを選択してください。
9. **保存**を選びます。

#### カスタムステータスを編集する

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **「ケーステンプレート管理**」を選択してください。
4. **インシデント**を選択してください。
5. **カスタムステータス**を選択します。
6. 変更したいカスタムステータスを見つけてください。
7. **[編集]** を選択します。
8. ステータス名を更新してください。
9. チェックマークを選んでください。
10. **保存**を選びます。

#### カスタムステータスを並べ替える

ライフサイクルカテゴリ内でカスタムステータスの順序を変更することができます。

1. **カスタムステータス**ページで、移動したいカスタムステータスを見つけてください。
2. **[その他のオプション** (...)] を選択します。
3. 「 **上に移動** 」または **「下に移動**する」を選択してください。
4. **保存**を選びます。

#### カスタムステータスを削除してください

1. **カスタムステータス**ページで、削除したいカスタムステータスを見つけてください。
2. **[その他のオプション** (...)] を選択します。
3. **を選択して、**を削除します。
4. **保存**を選びます。

### SLAポリシーの設定

SLAポリシーを使ってケースの応答時間の期待値を定義し追跡しましょう。 SLAポリシーは、チームがケースが一定期間内に処理されているかを監視し、リスクのあるケースや違反されたケースを特定するのに役立ちます。

SLAポリシーの仕組みについては、[Microsoft DefenderポータルのケースSLAポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/case-sla-policies)をご覧ください。

#### SLAポリシーを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **SLA管理**を選択します。
6. **を選択して**を作成します。

    [Image: SLAポリシー作成ウィザードのポリシー名ステップを示すスクリーンショットです。]
7. **ポリシー名**のステップで、ポリシー名と説明を入力します。
8. **次へ**を選択します。
9. **開始・終了基準**のステップで、SLAタイマーがいつ開始・いつ停止するかを定義します。

    [Image: SLAポリシー作成ウィザードの開始と終了の条件ステップを示すスクリーンショットです。]
10. **次へ**を選択します。
11. **一時停止基準**のステップで、SLAタイマーがいつ停止するかを定義します。
12. **次へ**を選択します。
13. **タイマー**のステップで、SLAの時間制限を定義します。

    [Image: 超過およびリスクのあるSLA時間制限を設定するためのタイマーステップのスクリーンショットです。]
14. SLAを超えた時間制限を設定してください。
15. 必要に応じて、SLAがリスクとみなされた時点で設定してください。
16. **次へ**を選択します。
17. **再計算**ステップでは、タイマー条件で使用されるケースの性質が変化した際のSLAタイマーの応答を選択します。

    - **再計算しないでください**:タイマーは元の制限時間で継続します。
    - **再計算して継続**:タイマーは新しい制限時間に切り替わり、経過した時間を保持します。
    - **再計算とリセット**:タイマーは新しい制限時間に切り替わり、ゼロから再スタートします。
18. **次へ**を選択します。
19. ポリシー設定を確認します。
20. **「適用対象**」の欄で、SLAポリシーが評価するケースの種類を確認してください。
21. 新規案件の作成直後に評価を開始するには、ポリシーを **アクティブ**に設定してください。
22. **を選択して**を作成します。

#### SLAポリシーを編集

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **SLA管理**を選択します。
6. 編集したいSLAポリシーを選択してください。
7. **[編集]** を選択します。
8. ポリシー設定を更新してください。
9. **保存**を選びます。

#### SLAポリシーを削除してください

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **ケース管理設定**を選択してください。
4. 設定したいケースタイプを選択してください:

    - **インシデント**
    - **ジェネリック**
5. **SLA管理**を選択します。
6. 削除したいSLAポリシーを選択してください。
7. **を選択して、**を削除します。
8. **確認**を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-cases"} -->
## Microsoft Defenderポータルで一般的なケースを管理 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-cases
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルで一般的なケースの作成、割り当て、更新、レビュー、管理方法を学びましょう。

一般的なケースは、単一のインシデントに縛られないセキュリティ運用業務をアナリストが追跡・管理するのに役立ちます。 汎用ケースを使用して、担当者、優先度、ステータス、タスク、コメント、アクティビティ履歴、添付ファイル、関連オブジェクト、カスタムフィールド、期限日、期限時刻を追跡できます。

ケース管理の概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### 前提条件

始める前に、以下のいずれかのMicrosoft Defender統一RBAC権限を持っていることを確認してください:

- 一般的なケースを見るには、**セキュリティオペレーション**グループ内の**セキュリティデータ基礎(読め)**を参照してください。
- 汎用ケースの作成および管理には、**セキュリティオペレーション**グループ内の**アラート(管理)を行**ってください。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### 一般的なケースを作成する

インシデントケースやエクスポージャーケースとして管理されないセキュリティオペレーション業務を追跡するための汎用ケースを作成します。

一般的なケースを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. **を選択して**を作成します。
5. 必要なケースの詳細を入力してください。

    [Image: Microsoft Defender ポータルの「汎用ケース」ページと「ケース作成」ペインのスクリーンショット。]
6. **保存**を選びます。

利用可能なフィールドはテナント構成によって異なる場合があります。

### ケース管理パネルへのアクセス

ほとんどの一般的なケース管理タスクは **「ケース管理** 」ペインから利用可能です。

ケース **管理** パネルにアクセスするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 一般的なケースを選びましょう。
5. **「ケース管理**」を選択します。
6. 必要なフィールドを更新してください。

    [Image: Microsoft Defender ポータルの「ケース管理」ペインと汎用ケースを示すスクリーンショット。]
7. **保存**を選びます。

利用可能なフィールドはテナント構成によって異なる場合があります。

### ジェネリックケースの名前を変更する

事件名を使って分析官が事件の目的を理解するのを助けます。

一般的なケースの名前を変更する場合:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **ケース名**に更新名を入力してください。
7. **保存**を選びます。

### 所有者に一般的なケースを割り当てる

責任を追跡し、アナリストやチーム間の引き継ぎを支援するために、オーナーに汎用ケースを割り当てます。

所有者を割り当てる方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **「割り当て先**」欄で、汎用ケースを割り当てたいユーザーまたはグループを選択します。
7. 既存の割り当てを削除するには、現在の値を消去してください。
8. **保存**を選びます。

### 一般的な事件の優先順位を変更する

優先度は、チームが最も即時対応が必要な一般的な症例を決定するのに役立ちます。

優先順位を変更するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. 優先 **度**で優先度値を選択します。
7. **保存**を選びます。

### ジェネリックケースステータスの変更

ステータスを使って、一般的なケースがレスポンスライフサイクルのどこにあるかを追跡します。

ステータスを変更するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **ステータス**でステータス値を選択してください。
7. **保存**を選びます。

### カスタムフィールドの追加または更新

カスタムフィールドは管理者がケーステンプレートで設定します。 カスタムフィールドを使って、セキュリティ運用プロセスで必要とされる組織固有の情報を取得しましょう。

カスタムフィールドを更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. ワークフローに適用されるカスタムフィールドを更新してください。
7. **保存**を選びます。

カスタムフィールドの設定の詳細については、[Microsoft Defenderポータルのケーステンプレート](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)の設定をご覧ください。

### 締め切り日と締め切りの時間を設定するか更新してください

ジェネリックケースの回答期待を追跡するために、締め切りと期限を活用してください。

締め切り日と締め切り時刻を更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **「Due Date**」で必要な日付を選択してください。
7. **適切な時期**に、必要な時間を選択します。
8. **保存**を選びます。

もし組織がSLAポリシーを使用している場合、ジェネリックケースに設定されたSLAポリシーによって期限や期限が影響を受ける可能性があります。

詳細については、[Microsoft Defenderポータルの「ケーステンプレートの設定](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)」をご覧ください。

### タグの追加または更新

タグを使って一般的なケースに文脈を加え、アナリストが関連する作業をフィルタリング、グループ化、特定するのに役立ちます。

タグの追加や更新:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **タグ**では必要に応じてタグを追加または削除できます。
7. **保存**を選びます。

### 電子メール通知を送信する

一般的なケースの更新情報をユーザーやグループに通知するためにメール通知を活用しましょう。

メール通知を送信するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **「ケース管理**」を選択します。
6. **メール通知**を送信で、通知したいユーザーやグループを入力または選択してください。
7. 必要なフィールドを更新してください。
8. **保存**を選びます。

### 添付ファイルを追加する

添付ファイルを使ってレポートやその他の関連ファイルを一か所にまとめて保管しましょう。

添付資料を追加します:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. [ **添付ファイル] を選択します**。
6. **アップロード**を選択します。
7. アップロードするファイルを選択します。

アップロードされたファイルは一般的なケース添付ファイルリストに追加されます。 添 **付** タブからは、添付ファイルをダウンロードまたは削除することも可能です。 コメント付きで追加されたファイルについては、「 **最後のコメントを探す** 」を使って関連するコメントを見つけることができます。

### オブジェクトを一般的なケースにリンクする

リンクされたオブジェクトを使用して、関連するセキュリティ情報を汎用ケースに関連付けます。

一般的なケースには、以下のようなリンクされたオブジェクトが含まれます。

- Incidents
- インジケーター
- 推奨事項

オブジェクトをリンクするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. リンクされた **オブジェクト**を選択します。
6. **インシデント**を選択します。

    [Image: Microsoft Defender ポータルの汎用ケースのリンクされたインシデントが表示されたリンクされたオブジェクトタブのスクリーンショット。]
7. **リンクのインシデント**を選択します。
8. リンクしたいオブジェクトを選択します。
9. **保存**を選びます。

#### リンク インジケーター (プレビュー)

Important

Microsoft Defender 脅威インテリジェンスのプロジェクトは推奨されていません。 脅威指標を整理・調査するには、Microsoft Defenderポータル内のケースに指標をリンクしてください。

関連する侵害指標(IoC)を一般的な事例にリンクさせ、調査のための追加の文脈を提供します。

一般的なケースから指示符をリンクするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. リンクされた **オブジェクト**を選択します。
6. **インジケーター**を選択してください。

    [Image: Microsoft Defender ポータルの汎用ケースのリンクされたインジケーターが表示された「リンクされたオブジェクト」のスクリーンショット。]
7. [**] を選択し、[**] を追加します。
8. インジケーターを含むワークスペースを選択します。
9. リンクしたいインジケーターを選択してください。
10. **リンク**を選択します。

また、インテル管理の詳細ページからインジケーターへのリンクも可能です。 インジケーターを選択し、 **次にリンクケース**を選択します。

### 一般的なケースからオブジェクトのリンクを解除する

一般的なケースに適用されなくなったオブジェクトはリンクを解除します。

オブジェクトのリンクを解除するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. リンクされた **オブジェクト**を選択します。
6. オブジェクトタイプを選択します。
7. リンクを解除したいオブジェクトを選択します。
8. **[リンク解除]** を選択します。

### コメントを追加する

コメントを使って調査の進捗、決定、引き継ぎ、解決の詳細を記録しましょう。 コメントを追加する際に関連ファイルを添付することもできます。

コメントを追加します:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **サマリー**タブのコメント欄にコメントを入力してください。
6. 必要に応じてフォーマットオプションを使いましょう。
7. コメントにファイルを添付するには、添付アイコンを選択し、その後ファイルを選択します。
8. **送信**を選択します。

コメントはケースのアクティビティに追加されます。 コメントに添付されたファイルも添 **付** タブから利用可能です。

### レビュー活動履歴

活動履歴には、一般的なケースで変更や実行された操作が表示されます。

アクティビティ履歴を使って確認してください:

- ケース作成
- 配属変更
- 状態の変更
- 優先順位の変更
- 期日の変更
- タスクの更新
- コメント
- 自動化のアップデート
- その他のワークフローの変更点

活動履歴を確認するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. 関連する一般的なケースを選択します。
5. **要約**へ。

    [Image: Microsoft Defender ポータルの汎用ケースの「要約」ページを示すスクリーンショット。]
6. アクティビティフィードを見直してください。
7. 必要に応じて給餌をろ過してください。
8. 詳細を確認するには活動項目を選択してください。

### 一般的なケースで絞り込む

ケースの詳細、所有権、日付、タグ、カスタムフィールドごとに一般的なケースを検索するにはフィルターを使えます。

一般的なケースを絞り込む方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. **[フィルターの追加]** を選択します。
5. 適用したいフィルターを選びましょう。
6. フィルターの値を選びます。

一般的なケースフィルターは、テナントの設定、ケーステンプレート、カスタムフィールドによって異なる場合があります。

### 一般的なケースタスクの管理

タスクを使って一般的なケース業務を小さなアクション項目に分解し、責任を割り当て、進捗を追跡し、成果を記録しましょう。

ステップバイステップのガイダンスについては、[Microsoft Defenderポータルの「一般的なケースタスクの管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-generic-case-tasks)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-generic-case-tasks"} -->
## Microsoft Defenderポータルでケースタスクを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-generic-case-tasks
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルでインシデントケースや一般的なケースのタスク作成と管理方法を学びましょう。

Microsoft Defenderポータルのタスクを使って、ケース作業を実行可能な項目に分割し、所有権を割り当て、進捗を追跡し、成果を記録しましょう。

インシデントケースやジェネリックケースを含むサポートケースタイプごとにタスクが利用可能です。 タスクを使って、セキュリティオペレーションチーム全体で調査、対応、修復、引き継ぎ、見直しの作業を調整しましょう。

ケース管理の概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### タスクのしくみ

タスクは分析者がケース作業を小さなステップに整理するのに役立ちます。 各タスクには、ステータス、優先度、割り当てられたユーザー、期限、説明、クロージングノートなどの詳細を含めることができます。

タスクの活用は以下の点で有用です:

- 調査や対応の行動を特定のアナリストに割り当てること
- シフトやチームをまたいで作業を追跡する
- ジュニアアナリストの受け入れ
- マネージドセキュリティサービスプロバイダーとの連携
- 調査結果の記録
- インシデント後のレビューおよび監査要件の支援

タスクを終了するときは、何をしたか、結果がどうだったかを記録したクロージングノートを追加しましょう。

### 前提条件

始める前に、以下のいずれかのMicrosoft Defender統一RBAC権限を持っていることを確認してください:

- 一般的なケースタスクを見るには、**セキュリティオペレーション**グループ内の**セキュリティデータ基礎(読み込み)**を参照してください。
- 汎用ケースタスクの作成および管理には、**セキュリティオペレーション**グループ内の**アラート(管理)**を行ってください。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### タスクの表示

ケースのタスクを表示するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **汎用** を選択
4. **[タスク]** を選択します。

    [Image: Microsoft Defenderポータルの一般的なケースのタスクペインを示すスクリーンショットです。]

### タスクを作成する

タスクを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択します。
4. **[タスク]** を選択します。
5. [ **タスクの追加**] を選択します。
6. タスクの名前を入力します。

    [Image: Microsoft Defender ポータルの一般的なケース向けの [タスクの追加] ペインを示すスクリーンショット。]
7. タスクステータスを選択してください。
8. タスクの優先度を選択します。
9. タスクの期限日と時刻を選択します。
10. タスクのカテゴリを選択してください。
11. タスクの説明を追加しましょう。
12. タスクをクローズする場合は、「 **クロージングノート** 」欄に記入してください。
13. **保存**を選びます。

### タスクを更新する

タスクを更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択
4. 更新したいタスクが入っているケースを開きます。
5. **[タスク]** を選択します。
6. 更新したいタスクを選択してください。
7. 編集アイコンを選択します。
8. タスクの詳細を更新してください。
9. **保存**を選びます。

### タスクを閉じる

タスクを閉じるには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **汎用** を選択
4. 閉じたいタスクが入っているケースを開いてください。
5. **[タスク]** を選択します。
6. 閉じたいタスクを選択してください。
7. タスクのステータスを **「閉じた」**に変更してください。
8. 結果を記録するためのクロージングノートを加えましょう。
9. **保存**を選びます。

### タスクを削除する

タスクは必要がないと確信できる場合にのみ削除してください。

タスクを削除するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **Generic** を選択
4. 削除したいタスクが入っているケースを開いてください。
5. **[タスク]** を選択します。
6. 削除したいタスクを選択してください。
7. 削除アイコンを選択してください。
8. **[はい]** を選択して確定します。

### Microsoft Sentinelで作成されたタスクの自動化と同期

Microsoft SentinelをDefenderポータルにオンボードすると、DefenderポータルはMicrosoft Sentinelで作成されたインシデントタスクをAzureポータルに同期できます。

Important

同期は一方向です。 Defenderポータルで作成されたタスクは、Azureポータル内のMicrosoft Sentinelと同期されません。

Defenderポータルは現在自動タスク作成をサポートしていません。 Microsoft Sentinelのタスク自動化ルール、Logic Appのプレイブック、またはAzureのIncident Tasks REST APIを使って、Microsoft Sentinelインシデント用のタスクを作成できます。 これらのタスクはDefenderポータルと同期しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-incident-case-merging"} -->
## Microsoft Defenderポータルでのインシデントケースの統合および分割 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-merging
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルでインシデントケースを統合したり、アラートを移動させたりするタイミングを学びましょう。

Microsoft Defenderポータル内のインシデントケースは、セキュリティ運用チームが関連するアラートを調査し、単一のケース管理ワークフローで対応するのに役立ちます。 調査が進むにつれて、調査範囲を正確に保つために関連するインシデントケースを統合したり、アラートをシシデント間で移動させる必要があるかもしれません。

マージングとアラート移動を活用して重複作業を減らし、関連する調査コンテキストをグループ化し、アナリストが適切なアラート、資産、証拠、活動に対応できるようにしましょう。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

インシデントケースの概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

既存のインシデント体験におけるアラート相関およびインシデント統合に関する一般的な情報については、[Microsoft Defenderポータルの「アラート相関およびインシデントマージ](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation)」をご覧ください。

### 事件範囲の統合または分割

以下のガイダンスを使って、インシデントケースを統合するか、アラートをインシデントケース間で移動させるかを判断してください。

| Action | 次の場合に使用します。 |
| --- | --- |
| インシデント ケースをマージする | 複数のインシデントケースは同じ攻撃、調査、または関連活動を表しており、同時に処理されるべきです。 |
| インシデントケース間のアラート移動 | 1つ以上のアラートは現在のインシデントケースに属さず、別のインシデントケースの一部として調査されるべきです。 |

### 事件事例の相関

Microsoft Defenderは、関連するアラートや調査コンテキストを自動的にインシデントケースに関連付けます。 相関は共通の存在、タイミング、攻撃行動、サービス信号、検出源、その他関連活動に基づいています。

自動相関は重複した調査作業を減らし、関連するアラート、資産、証拠、対応活動に関する単一のインシデントケースを分析者に提供します。

相関ロジックはMicrosoft Defenderによって管理されています。

### インシデントケースを統合するタイミング

複数の事件が同一捜査の一部であり、一緒に扱うべき場合はインシデントケースを統合しましょう。

例えば、以下を含むインシデントケースを統合します:

- 同じ攻撃やキャンペーンからの関連警報
- 関連するユーザー、デバイス、メールボックス、クラウドリソース、またはその他の資産
- ファイル、IPアドレス、送信者、プロセスなどの共有インジケーター
- 類似の戦術、技術、手順
- 同じ期間に起こった活動
- 単一の多段階攻撃を表す活動

手動の統合は、関連するインシデントケースが自動的に統合されなかった場合や、調査中にアナリストが個別のインシデントケースを一つのケースとして扱うべきだと判断した場合に有用です。

事件事件が統合されると、1つのケースIDが保持され、ケースデータは保持されたケースに統合され、他のケースIDは削除されます。

Note

解決済みのインシデントケースは統合できません。

ステップバイステップのガイダンスについては、[Microsoft Defenderポータルの「インシデントケースを手動で統合](https://learn.microsoft.com/ja-jp/defender-xdr/merge-incident-cases-manually)する」をご覧ください。

### インシデントケース間でアラートを移動させるタイミング

アラートが現在のケースに属さない、または別のケースで調査すべき場合、インシデントケース間でアラートを移動させてください。

例えば、次の時にアラートを移動します:

- そのアラートは誤った事件と関連付けられていました。
- この警報は現在の事件の他の部分とは無関係です。
- この警報は別の進行中の捜査に属しています。
- アラートの移動は調査の所有権、範囲、対応の精度を向上させます。

すべてのアラートはインシデントケースに属さなければなりません。 アラートを移動すると、そのアラートが調査・管理されるインシデントケースが変わります。

ステップバイステップのガイダンスについては、[Microsoft Defenderポータルの「アラートを一つのインシデントケースから別のケースへ移動](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case)する」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-incident-case-tasks"} -->
## Microsoft Defenderポータルでインシデントケースタスクを管理 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-tasks
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルでインシデントケースのタスク作成と管理方法を学びましょう。

Microsoft Defenderポータルのタスクを使って、インシデント対応作業を実行可能な項目に分割し、所有権を割り当て、進捗を追跡し、成果を記録します。

インシデントケースタスクは、セキュリティオペレーションチームが調査、対応、修復、引き継ぎ、レビュー作業を調整します。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

ケース管理の概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### インシデントケースタスクの仕組み

タスクはアナリストがインシデント対応作業を小さなステップに整理するのに役立ちます。 各タスクには、ステータス、優先度、割り当てられたユーザー、期限、説明、クロージングノートなどの詳細を含めることができます。

タスクの活用は以下の点で有用です:

- 調査や対応の行動を特定のアナリストに割り当てること
- シフトやチームをまたいで作業を追跡する
- アナリスト間の引き継ぎを調整する
- ジュニアアナリストの受け入れ
- マネージドセキュリティサービスプロバイダーとの連携
- 調査結果の記録
- インシデント後のレビューおよび監査要件の支援

タスクを終了するときは、何をしたか、結果がどうだったかを記録したクロージングノートを追加しましょう。

### 前提条件

始める前に、以下のいずれかのMicrosoft Defender統一RBAC権限を取得していることを確認してください。

- インシデント ケースのタスクを表示するには、**Security operations** グループの **読み取り専用** または **セキュリティ データの基本事項 (読み取り)** の権限が必要です。
- インシデント ケース タスクを作成および管理するには、**Security operations** グループの **All read and manage permissions** または **Response (manage)** が必要です。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### インシデントケースタスクの表示

インシデントケースのタスクを見るには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。

**タスク**からは、タスクの状態を確認したり、タスクを追加したり、既存のタスクを編集したり、タスクを削除したりできます。

### インシデントケースタスクを作成する

インシデントケースのタスクを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。
6. [ **タスクの追加**] を選択します。
7. タスクの名前を入力します。

    [Image: Microsoft Defender ポータルのインシデントケースの追加タスクペインのスクリーンショット。]
8. タスクステータスを選択してください。
9. タスクの優先度を選択します。
10. 必要に応じてユーザーにタスクを割り当ててください。
11. 必要に応じて、期限日と期限時刻を選択してください。
12. タスクの説明を追加してください。
13. タスクを終了する場合は、結果を記録するためのクロージングノートを追加しましょう。
14. **保存**を選びます。

### インシデントケースタスクの更新

インシデント ケースのタスクを更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。
6. 更新したいタスクの編集アイコンを選択します。
7. タスクの詳細を更新してください。
8. **保存**を選びます。

### タスクステータスの変更

インシデントケースタスクのステータスを変更するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。
6. タスクステータスを選択します。
7. 新しいステータスを選択してください。

タスクのステータスは **タスクで更新**されます。

### インシデントケースタスクを終了する

インシデントケースタスクを終了するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。
6. 閉じたいタスクの編集アイコンを選択してください。
7. タスクのステータスを **「閉じた」**に変更してください。
8. 結果を記録するためのクロージングノートを加えましょう。
9. **保存**を選びます。

### インシデントケースタスクを削除する

タスクは必要がないと確信できる場合にのみ削除してください。

インシデントケースタスクを削除するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **[タスク]** に移動します。
6. 削除したいタスクの削除アイコンを選択してください。
7. **[はい]** を選択して確定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-incident-cases"} -->
## Microsoft Defenderポータルでインシデントケースを管理 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-08-19
- Summary: Microsoft Defenderポータルでインシデントケースの割り当て、更新、解決、レビュー方法を学びましょう。

インシデントケースを使って、インシデントの所有権、重大度、ステータス、分類、タスク、コメント、アクティビティ履歴、カスタムフィールド、解決の詳細を追跡できます。

[Image: Microsoft Defender ポータルにあるインシデントケースの「ケース管理」ペインのスクリーンショット。]

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

ケース管理の概要については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### Prerequisites

始める前に、以下のいずれかのMicrosoft Defender統一RBAC権限を取得していることを確認してください。

- インシデントケースを見るには: **セキュリティデータ閲覧**。
- インシデントケースの閲覧と管理には、 **Security Data Manage**。

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### ケース管理パネルへのアクセス

ほとんどのインシデントケース管理タスクは **「ケース管理** ペイン」から利用可能です。

ケース **管理** パネルにアクセスするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. 三点メニューを選択してください。
6. **「ケース管理**」を選択します。

[Image: 管理メニューが開いている Microsoft Defender ポータルのインシデントケースページのスクリーンショット。]

1. 必要なフィールドを更新してください。
2. **保存**を選びます。

利用可能なフィールドはテナント構成によって異なる場合があります。

### インシデントのケースを所有者に割り当てる

インシデントケースをオーナーに割り当て、責任を追跡し、アナリストやチーム間の引き継ぎをサポートします。

所有者を割り当てる方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. **「割り当て先**」欄で、インシデントケースを割り当てたいユーザーまたはグループを選択します。
7. 既存の割り当てを削除するには、現在の値を消去してください。
8. **保存**を選びます。

インシデントケースの所有権を割り当てることは、関連するインシデントワークフローにも所有権を適用します。

### インシデント案件の重大度の変更

Severityは、アナリストがインシデントケースの影響を理解し、対応の優先順位をつけるのに役立ちます。

重症度を変える方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. 「 **重症度**」で「重症度」の値を選びます。
7. **保存**を選びます。

### インシデントケースの状況変更

ステータスを使ってインシデントケースがレスポンスライフサイクルのどこにあるかを追跡します。

ステータスを変更するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. **ステータス**でステータス値を選択してください。
7. **保存**を選びます。

### カスタムフィールドの追加または更新

カスタムフィールドは管理者がケーステンプレートで設定します。 カスタムフィールドを使って、セキュリティ運用プロセスで必要とされる組織固有の情報を取得しましょう。

カスタムフィールドを更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. ワークフローに適用されるカスタムフィールドを更新してください。
7. **保存**を選びます。

カスタムフィールドの設定の詳細については、[Microsoft Defenderポータルのケーステンプレート](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)の設定をご覧ください。

### 締め切りと時間の設定または更新

期限と時間を使って、インシデントケースの対応期待を追跡しましょう。

締め切りと時刻を更新するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. **「Due Date**」で必要な日付を選択してください。
7. **適切な時期**に、必要な時間を選択します。
8. **保存**を選びます。

組織がSLAポリシーを使用している場合、インシデントケースに設定されたSLAポリシーによって期限や時刻が影響を受ける可能性があります。

詳細については、[Microsoft Defenderポータルの「ケーステンプレートの設定](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)」をご覧ください。

### タグの追加または更新

タグを使ってインシデントケースに文脈を加え、アナリストが関連作業をフィルタリング、グループ化、特定するのに役立ちます。

インシデントケースはシステムタグとカスタムタグの両方をサポートします。 アナリストはインシデントケースUIからカスタムタグを作成できます。

インシデントケースでタグが追加されたり削除されたり更新されたりすると、そのタグの変更は関連するインシデントと同期されます。

タグの追加や更新:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. **タグ**では必要に応じてタグを追加または削除できます。
7. **保存**を選びます。

### 事件の解決または終了

調査および対応作業が完了したら、インシデントケースを解決または終了します。

事件の解決または終了:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. ステータスを組織で使用している解決済みまたはクローズステータスに変更してください。
7. 必要に応じて **分類フィールドを** 更新してください。
8. 結果を記録するために決意メモや締めくくりメモを追加しましょう。
9. **保存**を選びます。

インシデントケースを解決または終了すると、ステータス変更は関連するインシデントと同期されます。 関連するアラートは独自のステータスを維持し、インシデントケースが解決または終了しても自動的に解決されるわけではありません。

分類、判断、終了ノートは、事件ケースおよび関連事件の両方に保存されます。

### 分類または決定を指定してください

分類と決定を用いて調査結果を記録しましょう。

分類または決定を指定するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **「ケース管理**」を選択します。
6. 分類 **で適切な**分類を選択します。
7. 決定フィールドがあれば、適切な決定を選択してください。
8. **保存**を選びます。

インシデントケースを分類することで、チームが調査結果を記録し、将来の検知・対応プロセスを改善するのに役立ちます。

### コメントや添付ファイルを追加してください

コメントを使って調査の進捗、決定、引き継ぎ、解決の詳細を記録しましょう。 コメントを追加する際に関連ファイルを添付することもできます。

コメントを追加します:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. **コメントと添付ファイル**を選択してください。
6. **コメント**タブにコメントを入力してください。
7. 必要に応じてフォーマットオプションを使いましょう。
8. ファイルを添付するには、添付アイコンを選択し、その後ファイルを選択します。
9. **送信**を選択します。

コメントはインシデントケースの活動履歴に追加されます。 添付したファイルも添 **付** タブから閲覧可能です。

同じ名前のファイルがすでにケースに存在する場合は、別ファイルとして追加するために **Rename** を選択し、すでに添付されているファイルを使うには **「Link existing** 」を選択してください。

#### コメントなしで添付ファイルを追加してください

コメントを付けずにファイルを追加するには:

1. **コメントと添付ファイル**を選択してください。
2. **添付**タブを選択してください。
3. **アップロード**を選択します。
4. 添付したいファイルを選択してください。

ファイルは事件事件添付リストに追加されます。 添 **付** タブからは、添付ファイルの詳細表示、ファイルのダウンロード、添付ファイルの削除も可能です。

### インシデントケースタスクの管理

タスクを使ってインシデント対応の作業を小さなアクション項目に分割し、責任を割り当て、進捗を追跡し、成果を記録しましょう。

ステップバイステップのガイダンスについては、[Microsoft Defenderポータルの「インシデントケースタスク管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-tasks)」をご覧ください。

### インシデント ケースでエージェント型セッションを使用する

インシデント ケースから、サポートされているエージェント型プレイブックを実行できます。 エージェントプレイブックを運用すると、ケースに関連付けられたエージェントセッションが作成され、エージェントの進捗を追跡し、ケース体験のセッション出力を確認できます。

エージェント型セッションは、Project Perception にアクセスできる顧客のみ利用できます。 詳細については、「[What is Project Perception?」をご覧ください。](https://learn.microsoft.com/ja-jp/security/agentic-security/agentic-security-overview)

#### エージェント型セッションを開始

インシデントケースからエージェントセッションを開始するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. 三点メニューを選択してください。
6. **アクション**の「**エージェントプレイブックを実行する**」を選択してください。
7. 実行するエージェント型プレイブックを選択してください。
8. 必要な入力内容を確認しましょう。
9. [ **セッションの開始] を選択します**。

エージェントセッションはインシデントケースに関連付けられており、そのステータスはケース経験から確認されます。

#### エージェントのセッション状況を追跡

インシデント事件に関連するエージェントセッションを追跡するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. もしまだ表示されていなければ、 **エージェントセッションのステータス** 欄をケースリストに追加してください。
5. 関連するインシデントケースの **エージェントセッションの状況** を確認してください。

また、 **エージェントセッションのステータス** をフィルターとして使え、関連するエージェントセッションに基づいてインシデントケースを探すこともできます。

インシデントケースのセッション状況を見るには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. ケースサイドペインでエージェントのセッション状況を確認してください。
6. 「 **セッション表示** 」を選択して、関連するエージェントセッションを開きます。

#### インシデント ケースのエージェント セッションを確認する

インシデント事件に関連するエージェントセッションはケースエクスペリエンスから提供されます。 エージェントが生成した調査ノート、要約、レポートなどの出力を確認するセッションを選択できます。

エージェント セッションを確認するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 関連するインシデントケースを選択します。
5. 該当するエージェントセッションを選択します。
6. セッションの出力を見直しましょう。
7. **オープンセッション**を選択します。

エージェントセッションはケース体験の上に重ねて表示されます。 セッションからは、セッションの要約、エージェントの活動、入力、出力、セッションの詳細、会話を確認できます。

### インシデント案件の調査

インシデントケースには、攻撃のストーリー、アラート、資産、調査、証拠、活動、対応アクションなどのインシデント調査の文脈が含まれます。

詳細な調査ガイダンスについては、[Microsoft Defenderポータルの「インシデントケースの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)」をご覧ください。

### インシデント ケースをマージする

複数のインシデントケースが同じ攻撃、調査、または関連活動を表す場合、インシデントケースは統合され、同時に処理されるべきです。

詳細については、[Microsoft Defenderポータルの「インシデントケースの統合および分割](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-merging)」をご覧ください。

ステップバイステップのガイダンスについては、[Microsoft Defenderポータルの「インシデントケースを手動で統合](https://learn.microsoft.com/ja-jp/defender-xdr/merge-incident-cases-manually)する」をご覧ください。

### インシデント ケースの通知

既存のインシデントメール通知ルールがインシデントケースに適用されます。 通知は、割り当て、ステータス変更、重大度変更、解決などのインシデントケースの更新によってトリガーされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-incidents"} -->
## Microsoft Defenderポータル(レガシー)でインシデントを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defenderでインシデントを割り当て、タグ付け、解決する方法について説明します。 実用的な分析情報と合理化されたプロセスを使用して、セキュリティ操作を改善します。

インシデント管理は、インシデントの名前付け、割り当て、タグ付けを行い、インシデント ワークフローの時間を最適化し、脅威をより迅速に含めて対処するために重要です。 これらの作業を行うには、[Microsoft Defender XDRロールベースアクセス制御(RBAC)](https://security.microsoft.com)を通じて適切な役割を割り当てた[Microsoft Defenderポータル](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)にアクセスする必要があります。

[Microsoft Defender ポータル](https://security.microsoft.com)でインシデントを管理するには、クイック起動を使用し、**インシデントとアラート&gt;インシデントとアラート&gt;調査と対応**に移動します。

[Image: Microsoft Defender ポータルのインシデント キューとクイック起動ウィンドウを示すスクリーンショット。]

このセクションでは、インシデントライフサイクル全体を通じてMicrosoft Defenderでインシデント管理タスクを実行する方法について説明します。

注:

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースの体験については、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。

調査または運用ワークフローの必要に応じてインシデントまたはアラートを開くには、「[Microsoft Defenderでインシデントまたはアラートを手動で作成する](https://learn.microsoft.com/ja-jp/defender-xdr/manually-create-incident)」を参照してください。

**インシデントトリアージ:**

- 所有者にインシデントを割り当てる
- 重大度の割り当てまたは変更
- インシデント タグを追加する
- インシデントの状態を変更する

**インシデントの調査と解決:**

- インシデントを解決する
- インシデントの分類を指定する
- インシデントにコメントを追加する

**インシデントログとレポート:**

- インシデント名を編集します。
- アクティビティ監査を評価し、 アクティビティ ログにコメントを追加します。
- インシデントの調査と分析の概要を生成します。
- インシデント データを PDF にエクスポートします。

ヒント

**Defender Boxed** は、過去 6 か月間のorganizationのセキュリティの成功、改善、対応アクションを示す一連のカードで、毎年 1 月と 7 月の期間限定で表示されます。 [Defender Boxed](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#defender-boxed) のハイライトを共有する方法について説明します。

### [ *インシデントの管理* ] ウィンドウにアクセスする

これらのタスクのほとんどは、インシデントの [インシデントの **管理** ] ウィンドウからアクセスできます。 このウィンドウには、複数の場所からアクセスできます。

Microsoft Defender ポータルのクイック起動で、**インシデントとアラート &gt; インシデント** を選択します。

## [インシデントキューから](#tab/queue)
インシデント キューから [**インシデントの管理**] ウィンドウにアクセスするには、インシデントの [チェック] ボックスを選択し、フィルターの上にあるツール バーから [**インシデントの管理**] を選択します。 複数のチェック ボックスを選択して、多数のインシデントを一度に管理します。

または、インシデントの行 (インシデント名を選択せずに) を選択してインシデントの詳細ウィンドウを表示し、インシデントの詳細ウィンドウから [ **インシデントの管理** ] を選択することもできます。

[Image: Microsoft Defender ポータルでインシデント キューからインシデントを管理する方法を示すスクリーンショット。]

## [インシデント ページから](#tab/incident-page)
インシデント ページから [ **インシデントの管理** ] ウィンドウにアクセスするには、次の手順に従います。

1. キューからインシデント名を選択してください。 または、キュー内のインシデントの行を選択し、インシデントの詳細ウィンドウから [ **インシデント ページを開く** ] を選択します。
2. インシデント ページで、上部のパネルから [ **インシデントの管理** ] を選択します。

    [ **インシデントの管理** ] が表示されない場合は、右上隅にある 3 つのドットを選択し、表示されるメニューから選択します。

    [Image: Microsoft Defender ポータルのインシデント ページからインシデントを管理する方法を示すスクリーンショット。]

---

### インシデント トリアージ

次の管理タスクはインシデントトリアージと密接に関連付けられていますが、いつでも実行できます。

- 所有者にインシデントを割り当てる
- 重大度の割り当てまたは変更
- インシデント タグを追加する
- インシデントの状態を変更する

#### 所有者へのインシデントの割り当て

既定では、所有者なしで新しいインシデントが作成されます。 SecOps チームには、所有者にインシデントを自動的に割り当てるためのメカニズムと手順が用意されているのが理想的です。 エスカレーションや誤った元の割り当ての場合は、インシデントの再割り当てが必要になる場合があります。

##### インシデント ウィンドウから所有者を割り当てる

インシデントに新しい所有者を手動で割り当てるには、次の手順を実行します。

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. [ **割り当て先** ] ボックスを選択します。 提案された担当者のドロップダウン リストが表示されます。
3. インシデントを割り当てるユーザーまたはグループ アカウントが表示される場合は、それを選択します。

    それ以外の場合は、リストの上部にあるテキスト ボックスに目的のユーザーまたはグループの名前またはアカウント ID を入力します。 リストは動的に更新され、入力内容によってフィルター処理されます。 目的のユーザーまたはグループが表示されたら、それを選択します。
4. 追加した割り当てを含む既存の割り当てを削除するには、アカウント名の横にある **[X** ] を選択します。 次に、別の割り当てを追加する場合は、**割り当て先**ボックスを選択します。

    インシデントに割り当てることができるユーザーまたはグループ アカウントは 1 つだけです。
5. [**保存**] を選択します。

インシデントの所有権を割り当てると、インシデントに関連付けられているすべてのアラートに同じ所有権が割り当てられます。

[Image: Microsoft Defender ポータルの [インシデントの管理] ウィンドウで所有者を割り当てる方法を示すスクリーンショット。]

##### 特定の所有者に割り当てられたインシデントを表示する

特定のユーザーまたはグループに割り当てられているインシデントの一覧を表示するには、インシデント キューをフィルター処理します。

1. インシデント キューから、[ **インシデント割り当て** ] フィルターを選択します。 提案された担当者のドロップダウン リストが表示されます。

    フィルターの間に **インシデント割り当てが** 表示されない場合は、[ **フィルターの追加**] を選択し、ドロップダウン リストから **[インシデントの割り当て** ] を選択し、[ **追加**] を選択します。
2. 割り当てられたインシデントを表示するユーザー アカウントが表示される場合は、それを選択します。

    それ以外の場合は、リストの上部にあるテキスト ボックスに目的のユーザーまたはグループの名前またはアカウント ID を入力します。 リストは動的に更新され、入力内容によってフィルター処理されます。 目的のユーザーまたはグループが表示されたら、それを選択します。

    インシデントの割り当てとは異なり、ここでは複数の担当者を選択してリストをフィルター処理できます。 別のユーザーまたはグループ アカウントをフィルターに追加するには、テキスト ボックス (フィルター内の既存のアカウントの横) を選択すると、提案された担当者の一覧が再び表示されます。
3. **[適用]** を選択します。

    [Image: Microsoft Defender ポータルのインシデント キュー ページで所有者に割り当てられたインシデントを表示する方法を示すスクリーンショット。]

現在のフィルターが適用されたインシデント キューへのリンクを保存するには、インシデント キュー ページのツール バーから [ **リスト リンクのコピー** ] を選択します。 お気に入りまたはデスクトップにショートカットを作成し、リンクを貼り付けます。

#### インシデントの重大度の割り当てまたは変更

インシデントの重大度は、インシデントに関連付けられているアラートの最も高い重大度に設定されます。 インシデントの重大度は、 *高*、 *中*、 *低*、または *情報*に設定できます。

インシデントの重大度を手動で割り当てるか変更するには、次の手順を実行します。

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. [**インシデントの管理**] ウィンドウの [重大度] ドロップダウンから、適用する**重大度**の値を選択します。
3. [**保存**] を選択します。

#### インシデント タグを追加する

カスタム タグは、インシデントにコンテキストを貸す情報を追加します。 たとえば、タグは、共通の特性を持つインシデントのグループにラベルを付けることができます。 タグはフィルター処理の基準であるため、後で特定のタグを含むすべてのインシデントのインシデント キューをフィルター処理できます。 インシデントにタグを適用するには:

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. [ **インシデント タグ** ] フィールドで、適用するタグの名前の入力を開始します。 入力すると、以前に使用したタグと選択したタグの一覧が表示されます。 一覧に適用するタグが表示されたら、それを選択します。

    [Image: [インシデントの管理] ウィンドウでインシデント タグを作成する方法を示すスクリーンショット。]

    以前に使用したことがないタグ名を入力する場合は、一覧の最後のエントリを選択します。これは、入力したテキストの後に "(新規作成)" が続きます。

    [Image: [インシデントの管理] ウィンドウでインシデントに適用するタグを選択する方法を示すスクリーンショット。]

    その後、タグは [インシデント タグ] フィールド内にラベルとして表示されます。 この手順を繰り返して、必要に応じてタグを追加します。

    [Image: [インシデント タグ] フィールドに選択したタグがどのように表示されるかを示すスクリーンショット。]
3. [**保存**] を選択します。

インシデントには、特定の色の背景を持つシステム タグやカスタム タグを含めることができます。 カスタム タグでは白の背景が使用され、システム タグでは通常、赤または黒の背景色が使用されます。 システム タグは、次の情報を識別します。

- 資格情報フィッシングや BEC 詐欺などの**攻撃の種類**
- **自動**調査や対応、自動攻撃の中断などの自動アクション
- インシデント**を処理する Defender エキスパート**
- インシデント**に関連する重要な資産**

ヒント

Microsoft のセキュリティ露出管理は、定義済みの分類に基づいて、デバイス、ID、クラウド リソースを**重要な資産**として自動的にタグ付けします。 このすぐに使える機能により、organizationの貴重で最も重要な資産を確実に保護できます。 また、セキュリティ運用チームが調査と修復の優先順位を付けるのにも役立ちます。 [重要な資産管理](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)について詳しく知る。

#### インシデントの状態を変更する

インシデントは、初期状態ではステータスが**アクティブ**です。 インシデントに取り組んでいる場合は、[ **状態]** を **[進行中**] に変更します。

### インシデントの調査と解決

次の管理タスクは、インシデントの調査と解決に密接に関連付けられていますが、いつでも実行できます。

- インシデントを解決する
- インシデントの分類を指定する
- インシデントにコメントを追加する

#### インシデントを解決する

インシデントが修復されて解決されたら、次のアクションを実行して解決を記録します。

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. 状態を変更します。 [**状態]** ドロップダウン リストから [**解決済み**] を選択します。 インシデントの状態を **解決済**みに変更すると、[ **状態** ] フィールドの直後に新しいフィールドが表示されます。
3. インシデントが解決されたと考える理由を説明するメモをこのフィールドに入力します。 このメモは、インシデントの解決を記録するエントリの近くにある、インシデントのアクティビティ ログに表示されます。

    [Image: インシデントの解決に関するメモを含むインシデント管理パネルのスクリーンショット。]

    解決メモは、インシデント キュー ページと解決されたインシデントのインシデント ページの両方の [インシデントの *詳細* ] パネルにも表示されます。

    [Image: インシデントの詳細パネルでの解決メモの外観のスクリーンショット。]
4. [**保存**] を選択します。

インシデントを解決すると、インシデントに関連するすべてのリンクされたアクティブなアラートも解決されます。 解決されていないインシデントは、 **アクティブ**として表示されます。

#### インシデントの分類を指定する

インシデントを解決するとき、またはインシデントの調査の任意の時点で、インシデントの分類方法が認識されたらすぐに、それに応じて **[分類** ] フィールドを設定します。

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. [ **分類** ] ドロップダウン リストから適切な値を選択します。

    - **設定されていません** (既定値)。
    - 脅威の種類を含む、**真陽性**。 この分類は、実際の脅威を正確に示すインシデントに使用します。 脅威の種類を指定すると、セキュリティ チームは脅威パターンを確認し、組織を防御するために行動できます。
    - アクティビティの種類を含む、**情報提供用、想定されるアクティビティ**。 **[情報]、[予期されるアクティビティ**] カテゴリのオプションを使用して、セキュリティ テストのインシデント、赤いチーム アクティビティ、信頼できるアプリとユーザーからの予期される異常な動作を分類します。
    - 特定したインシデントの種類に対する**誤検知**は、技術的に不正確または誤解を招くため無視できます。

    [ **分類** ] ドロップダウン リストには、分類ごとに使用可能なアクティビティと脅威の種類が表示されます。
3. [**保存**] を選択します。

    [Image: インシデントの分類オプションを示すスクリーンショット。]

インシデントを分類し、その状態と種類を指定すると、Microsoft Defenderの調整に役立ち、時間の経過に伴う検出の判断が向上します。

#### インシデントにコメントを追加する

調査とインシデントの過程で、アクティビティ、分析情報、結論を記録するコメントを追加します。

1. インシデントのアクティビティ ログを開きます。インシデント ページから、またはインシデント キュー ページのインシデントの詳細パネルから右上隅にある 3 つのドットを選択し、結果のメニューから [ **アクティビティ**] を選択します。

    [Image: インシデントのアクティビティ ログにアクセスする方法を示すスクリーンショット。]
2. [アクティビティ] ウィンドウの上部にある [ **コメントの追加]** を選択します。 テキスト フィールドにコメントを入力します。 コメント フィールドは、テキストと書式設定、リンク、および画像をサポートします。 各コメントは 30,000 文字に制限されています。

    [Image: インシデントにコメントを追加する方法を示すスクリーンショット。]
3. [**保存**] を選択します。

すべてのコメントは、インシデントの履歴イベントに追加されます。 インシデントのコメントと履歴は、[**概要**] ページの **[コメントと履歴**] リンクから確認できます。

### インシデントログとレポート

次の管理タスクは、インシデント調査に関する監査とレポートに関連付けることができますが、いつでも実行できます。

- インシデント名を編集する
- アクティビティ監査を評価し、アクティビティ ログにコメントを追加する
- インシデント データを PDF にエクスポートする

#### インシデント名を編集する

Microsoft Defenderは、影響を受けるエンドポイントの数、影響を受けるユーザー、検出ソース、カテゴリなどのアラート属性に基づいて、自動的に名前を割り当てます。 インシデント名を使用すると、インシデントのスコープをすばやく理解できます。 たとえば、 *複数のソースによって報告された複数のエンドポイントに対するマルチステージ インシデント。*

インシデント名を編集するには、次の手順を実行します。

1. [*インシデントの管理*] ウィンドウにアクセスするには、開くセクションの指示に従います。
2. [**インシデントの管理**] ウィンドウの [**インシデント名**] フィールドに新しい名前を入力します。
3. [**保存**] を選択します。

注:

- インシデントの自動名前付け機能のロールアウト前に存在していたインシデントは、その名前を保持します。
- 別のインシデントが名前が変更されたインシデントにマージされた場合、Defender はインシデントに新しい名前を付け、事前に指定したカスタム名を上書きします。

#### インシデントのアクティビティ ログを表示する

インシデントの事後処理を行う場合は、インシデントの **アクティビティ ログ** を表示して、インシデントに対して実行されたアクションの履歴 ("監査" と呼ばれます) と記録されたすべてのコメントを確認します。 インシデントに加えられたすべての変更は、ユーザーまたはシステムによって行われ、アクティビティ ログに記録されます。 すべてのアクティビティのより詳細なビューを表示するには、インシデント ページの [\[アクティビティ\] タブ](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#activities) を選択します。

##### インシデントのアクティビティ ログを開く

インシデントのアクティビティ ログを開くには、次の手順に従います。

1. インシデント ページまたはインシデント キュー ページのインシデントの詳細パネルから、右上隅にある 3 つのドットを選択し、結果のメニューから [ **アクティビティ**] を選択します。

    [Image: Microsoft Defender ポータルの [インシデント] ページの 3 つのドット メニューから [アクティビティ] オプションを選択しているスクリーンショット。]
2. アクティビティ ログ内のアクティビティを、配信元、カテゴリ、プロバイダー、トリガー、アクティビティの状態、ポリシーの状態、種類、ターゲット名、ターゲットの種類、またはによって実行してフィルター処理できます。 [ **フィルターの追加]** に移動し、目的のフィルターを選択し、[ **追加**] を選択します。

    [Image: Microsoft Defender ポータルのインシデント ページからアクティビティ ログ ウィンドウ内のフィルター オプションを強調表示しているスクリーンショット。]
3. 各フィルターのドロップダウンに移動し、[フィルター条件] を選択し、[ **適用**] を選択します。

    [Image: フィルターのドロップダウン メニューの選択、条件の選択、適用の例。]

[アクティビティ] パネルの上部にある [コメントの追加] を選択して、独自のコメントを**追加**することもできます。 コメント ボックスは、テキストと書式設定、リンク、および画像を受け入れます。

### AI によって生成されたアナリスト ノート

インシデントの調査を完了すると、調査の自動概要と分析を生成できます。

分析には、次のような詳細が含まれます。

- アナリストが行ったアクションとアクティビティを含む、インシデントと調査プロセスの概要。
- 調査プロセス中には詳細なステップバイステップログとKustoクエリ言語(KQL)クエリが実行されます。

生成されたアナリスト ノートを使用して、新しいアナリストのトレーニング、監査の実施、調査のサポート、チームメイトへの作業の引き渡し、AI モデルとツールの提供を行います。

#### アナリスト ノートを生成するための前提条件

アナリスト ノートを生成するには、次の前提条件が満たされていることを確認します。

- テナントに対して*アナリスト ノート*が有効になっています。 セキュリティ管理者は、次の手順に従ってアナリスト ノートを有効にすることができます。

    1. Microsoft Defender ポータルから、**System**&gt;**Settings** に移動します
    2. **[Microsoft Defender XDR] を選択します**
    3. **高度な機能を**開く
    4. *アナリストノートへのオプトイン機能を*見つけて、**オン**に切り替える

    [Image: Microsoft Defender ポータルのアナリスト ノートへのオプトイン機能トグルを示すスクリーンショット。]
- Security Copilot ライセンス
- 次のいずれかのアクセス許可 ([RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)) があります。

    - セキュリティ データの読み取り
    - セキュリティ データ管理

#### アナリスト ノートを生成する

調査が完了した後にアナリスト ノートを生成するには、次の手順を実行します。

1. インシデント ページで、右上の 3 つのドットに移動し、[ **アナリスト ノートの生成**] を選択します。

    [Image: Microsoft Defender ポータルのインシデント ページの [アナリスト ノートの生成] オプションを強調表示しているスクリーンショット。]

    アナリスト ノートの生成が開始された日付と時刻がバナーに表示されます。 準備プロセスには最大 20 分かかることがあります。 ページを離れて、他の場所で作業を続けることができます。 完了すると通知が届きます。

    [Image: アナリスト ノートが [アクティビティ] タブへのリンクで準備完了であることを示す通知を示すスクリーンショット。]
2. [ **アクティビティ** ] タブには、生成が進行中であることを示す新しい行がアクティビティ ログに表示されます。 それを表示するには、画面を更新する必要がある場合があります。 ラインを選択して、世代の状態を示すサイド パネルを開きます。 必要に応じて、[生成の停止] を選択してアナリスト ノートの **生成を停止**できます。

    [Image: アナリスト ノートの生成中のサイド パネルを示すスクリーンショット。[生成の停止] ボタンが表示されます。]
3. 生成が完了したら、[ **アクティビティ** ] タブに移動します。アナリスト ノートは、アクティビティ ログに新しい行として表示されます。 この行には、ノートが生成された日付と時刻、および誰がノートを生成したかが含まれます。

    [Image: Microsoft Defender ポータルのインシデント ページの [アクティビティ] タブの最前線にあるアナリスト ノートを強調表示しているスクリーンショット。]

    ラインを選択して、生成されたアナリスト ノートを含むサイド パネルを開きます。

    生成されたログには、AI によって生成されたという免責事項があります。 [ **Copilot で生成されたコンテンツの編集]** を選択して、必要に応じてノートを確認および変更します。 編集したノートを保存すると、免責事項が削除されます。

    [Image: Microsoft Defender ポータルのインシデント ページから生成されたアナリスト ノートのスクリーンショット。]

    また、生成されたノートに関するフィードバックを提供して、機能の改善に役立てることもできます。

    [Image: Microsoft Defender ポータルで生成されたアナリスト ノートのフィードバック オプションを示すスクリーンショット。]

- ノートを生成したアナリストが表示および編集できるのは、少なくとも同じアクセス許可とスコープを持つユーザーのみです。

### インシデント データを PDF にエクスポートする

インシデントのデータを PDF 形式でエクスポートするには、[インシデントを **PDF としてエクスポート** ] 関数を使用して PDF に保存します。 この関数を使用すると、セキュリティ チームは、インシデントの詳細をいつでもオフラインで確認できます。

エクスポートされたインシデント データには、次の情報が含まれます。

- インシデントの詳細を含む概要
- [攻撃ストーリー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#attack-story) グラフと脅威カテゴリ
- 影響を受ける [資産](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#assets)は、資産の種類ごとに最大 10 個の資産をカバーします
- 最大 100 項目をカバーする[証拠リスト](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#evidence-and-response)
- [アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#alerts)に記録されたすべてのアクティビティと関連アラートを含む、関連データ

エクスポートされた PDF の例を次に示します。

[Image: エクスポートされた PDF の最初のページのスクリーンショット。]

[Copilot for Security](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot) ライセンスをお持ちの場合、エクスポートされた PDF には次のインシデント データも含まれます。

- [インシデントの概要](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary)
- [インシデント レポート](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report)

PDF へのエクスポート機能は、Copilot サイド パネルでも使用できます。 Copilot サイド パネルの **Incident report** の結果カードの右上隅にある **その他のアクション** の省略記号 (...) を選択すると、**インシデントを PDF としてエクスポート** を選択できます。

[Image: インシデント レポート結果カード内の追加アクションのスクリーンショット。]

PDF を生成するには、次の手順を実行します。

1. インシデント ページを開きます。 右上隅にある [ **その他のアクション** ] 省略記号 (...) を選択し、[ **インシデントを PDF としてエクスポート]** を選択します。

    [Image: [インシデント] ページの [その他のアクション] 省略記号を強調表示しているスクリーンショット。]
2. 次に表示されるダイアログ ボックスで、PDF に含めるか除外するインシデント情報を確認します。 既定では、すべてのインシデント情報が選択されています。 [ **PDF のエクスポート]** を選択して続行します。

    [Image: [インシデントを PDF にエクスポート] オプションを強調表示しているスクリーンショット。]
3. ダウンロードの現在の状態を示すステータス メッセージがインシデント タイトルの下に表示されます。 エクスポート プロセスは、インシデントの複雑さとエクスポートするデータの量によっては数分かかる場合があります。

    [Image: ダウンロード前にエクスポート メッセージと状態が強調表示されているスクリーンショット。]
4. PDF の準備ができていることを示す別のダイアログ ボックスが表示されます。 ダイアログ ボックスから [ **ダウンロード** ] を選択して、PDF をデバイスに保存します。 インシデント タイトルの下のステータス メッセージも更新され、ダウンロードが利用可能であることを示します。

    [Image: ダウンロードが利用可能な場合のエクスポート メッセージと状態を強調表示しているスクリーンショット。]

レポートは数分キャッシュされます。 短い期間内に同じインシデントを再度エクスポートしようとすると、以前に生成された PDF が提供されます。 新しいバージョンの PDF を生成するには、キャッシュの有効期限が切れるまで数分待ちます。

### インシデントの電子メール通知を設定する

Microsoft Defender ポータルを設定して、新しいインシデントや既存のインシデントの更新に関するメールをスタッフに通知することができます。 次の情報に基づいて通知を取得できます。

- アラートの重大度
- アラート ソース
- デバイス グループ

インシデントの電子メール通知を設定するには、「インシデント [に関する電子メール通知を取得する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-notifications-incidents)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manage-rbac"} -->
## Microsoft Defender統合ロールベースのアクセス制御 (RBAC) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac
- Service: defender-xdr
- Article date: 2026-11-26
- Summary: 統合ロールベースのアクセス制御 (RBAC) を使用して、Microsoft Defender ポータル エクスペリエンスへのアクセス許可とアクセスを管理します。

**適用対象:**

- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)
- [Microsoft Defender for Identity](https://go.microsoft.com/fwlink/?LinkID=2198108)
- [Microsoft Defender for Office 365 P2](https://go.microsoft.com/fwlink/?LinkID=2158212)
- [Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)
- [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)
- [Microsoft Securityエクスポージャー管理](https://learn.microsoft.com/ja-jp/security-exposure-management/)
- [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)
- [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/sentinel-overview)

Microsoft Defenderは、エンドポイント、メール、アイデンティティ、アプリケーション、データ間で統合された脅威保護、検出、対応を単一のポータル内で提供します。 ユーザーのアクセスに関するアクセス許可を制御してデータを表示したり、タスクを完了したりすることは、組織が未承認のアクセスに関連するリスクを最小限に抑えるために不可欠です。

Microsoft Defender統合ロールベースのアクセス制御 (RBAC) モデルは、管理者がさまざまなセキュリティ ソリューション全体でユーザーのアクセス許可を制御するための 1 つの中心的な場所を提供する 1 つのアクセス許可管理エクスペリエンスを提供します。

重要

2025 年より、Microsoft Defender統合 RBAC モデルは、新しい Microsoft Defender エンドポイント テナントとMicrosoft Defender for Identity テナントの既定のアクセス許可モデルです。 これらのテナントは、古いモデルからロールとアクセス許可をエクスポートできません。 この日付より前に割り当てまたはエクスポートされたロールとアクセス許可を持つ Defender for Endpoint または Defender for Identity テナントは、古いロールとアクセス許可の構成を維持します。

2026 年 7 月以降、Microsoft Defender統合 RBAC モデルは、新しい Microsoft Defender for Office 365 Plan 2 組織の既定のアクセス許可モデルでもあります。 詳細については、 [MC1246006](https://admin.microsoft.com/Adminportal/Home#/MessageCenter/:/messages/MC1246006)を参照してください。

### Microsoft Defender統合 RBAC モデルでサポートされる内容

一元化されたアクセス許可管理は、次のサービスでサポートされています。

| サービス名 | 統合 RBAC のサポート |
| --- | --- |
| **Microsoft Defender** | Microsoft Defender体験のための集中権限管理。 |
| **Microsoft Defender for Endpoint** | すべてのエンドポイント データとアクションの完全なサポート。 すべてのロールは、デバイス グループ ページで定義されているデバイス グループのスコープと互換性があります。 さまざまなデバイス グループへのアクセス許可の制限は、[デバイス グループ] ページで行います。 |
| **Microsoft Defender 脆弱性の管理** | すべてのDefender 脆弱性の管理機能の一元化されたアクセス許可管理。 |
| **Microsoft Defender for Office 365** | すべてのデータとアクションの完全なサポート。 **注**: <br>- 当初、Microsoft Defender RBACモデルはMicrosoft Defender for Office 365 Plan 2ライセンスを持つ組織のみで利用可能で、トライアルライセンスはサポートされていません。<br>- Exchange Online PowerShell とセキュリティ & コンプライアンス PowerShell では、引き続き[Exchange Onlineロール](https://learn.microsoft.com/ja-jp/exchange/permissions-exo/permissions-exo)と[Email &コラボレーション ロールが](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)使用されます。 Microsoft Defender の統合 RBAC は、Exchange Online PowerShell または Security & Compliance PowerShell には影響しません。 |
| **Microsoft Defender for Identity** | すべての ID データとアクションの完全なサポート。 すべてのロールは、[Microsoft Defender for Identity のスコープ付きアクセス](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)と互換性があります。**注:** Defender for Identity のエクスペリエンスは、[Microsoft Defender for Cloud Apps](https://security.microsoft.com/cloudapps/permissions/roles) から付与されたアクセス許可にも従います。 詳細については、「[Microsoft Defender for Identity役割グループ](https://go.microsoft.com/fwlink/?linkid=2202729)」を参照してください。 |
| **Microsoft Defender for Cloud** | Microsoft Defender ポータルで利用可能な Defender for Cloud のすべてのデータのアクセス管理をサポートします。 |
| **Microsoft Securityエクスポージャー管理** | Microsoft セキュア スコア データを含むすべての Exposure Management データとアクションを完全にサポートします。 |
| **Microsoft Defender for Cloud Apps (プレビュー)** | **注意:** Unified RBAC が有効化されると、一部の組み込みスコープ付きロールはサポートされなくなります。 詳細については、「[Microsoft Defender for Cloud Appsアクセス許可をMicrosoft Defender統合 RBAC アクセス許可にマップ](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#microsoft-defender-for-cloud-apps)する」を参照してください。 |
| **Microsoft Threat Intelligence** | Microsoft Defender ポータルで Nation-State Notification (NSN) アラートへのアクセスを制御します。 ロール割り当てで **Microsoft Threat Intelligence** をデータソースとして選択し、これらのアラートにロールの権限を適用します。 |
| **Microsoft Sentinel** | Defender ポータルにオンボードされているすべてのMicrosoft Sentinel ワークスペースの統合アクセス管理をサポートします。 Sentinel の Unified RBAC で作成されたロール割り当ては、Azure RBAC と同期され、Azure RBAC に表示されます。 ただし、統合 RBAC は、有効になるとアクセス許可のソースになります。 統合 RBAC でSentinelをアクティブ化すると、有効なワークスペース内の MTP 統合 RBAC アプリに*ユーザー アクセス管理者*ロールが割り当てられます。Microsoft SentinelにおけるGDAPユーザーグループへの権限割り当ては、統一RBACでサポートされています。 詳細については、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。サービスプリンシパルへの権限割り当ては統一RBACではサポートされていません。 この機能が必要なら、Microsoft Sentinel用のAzure RBACを使い続けてください。 詳細については、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。 Defender ポータルのSentinelエクスペリエンスは、URBAC に加えて ARM の役割とアクセス許可を引き続き尊重します。 そのため、ARM で URBAC よりも多くのアクセス許可を持つユーザーは、URBAC アクセス許可で構成されているデータよりも、Defender ポータルのSentinel ページに多くのデータが表示される場合があります。 Microsoft Sentinelが Defender ポータルとMicrosoft Sentinel データ レイクの両方にオンボードされている場合は、Microsoft Sentinel データ レイクの既定のワークスペースのアクセス許可管理をサポートします。 ワークスペースに対して組み込みの Azure RBAC ロールが付与されている Microsoft Sentinel ユーザーには、レイク エクスプローラーやノートブックなどの Microsoft Sentinel のデータ レイク エクスペリエンスでも、対応する権限が付与されます。 詳細については、「[Microsoft Sentinel データ レイクのロールとアクセス許可](https://learn.microsoft.com/ja-jp/azure/sentinel/roles#roles-and-permissions-for-the-microsoft-sentinel-data-lake)」を参照してください。 再利用可能なスコープタグを用いて行レベルでSentinelデータにアクセスするには、「[Microsoft Sentinelのスコーピング設定](https://learn.microsoft.com/ja-jp/defender-xdr/scoping)」を参照してください。 サポートされているロールを確認するには、[統合 RBAC ロール マッピング](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#microsoft-sentinel)をチェックします。 |

注:

コンプライアンスアクセス許可によって制御されるシナリオとエクスペリエンスは、Microsoft Purview ポータルで管理されます。 具体的には、Defender ポータルからアクセスできるデータ損失防止 (DLP) と Insider Risk Management のエクスペリエンスは、Microsoft Defender の統合 RBAC ではなく、Microsoft Purview RBAC によって管理されます。 これらのエクスペリエンスのアクセス許可を管理するには、 [Microsoft Purview ポータルのアクセス許可に関するページを](https://learn.microsoft.com/ja-jp/purview/purview-permissions)参照してください。

### 始める前に

このセクションでは、Microsoft Defender の統合 RBAC の使用を開始する前に知っておくべき役立つ情報を提供します。

#### アクセス許可の前提条件

- 以下を行うには、少なくともMicrosoft Entra IDのセキュリティ管理者である必要があります。

    - Microsoft Defender ポータルで[アクセス許可とロール](https://security.microsoft.com/mtp_roles)への初期アクセス権を取得します。
    - Microsoft Defender統合 RBAC でロールとアクセス許可を管理します。
    - Microsoft Defender 統合 RBAC で、セキュリティ グループまたは個別のユーザーに、ロールとアクセス許可を管理するためのアクセス権を付与できるカスタム ロールを作成します。 これにより、アクセス許可の管理に Microsoft Entra のグローバル ロールが不要になります。 これを行うには、Microsoft Defender の統合 RBAC で **認可** アクセス許可を割り当てる必要があります。 承認アクセス許可を割り当てる方法の詳細については、「 [ロールとアクセス許可にアクセスして管理するロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#create-a-role-to-access-and-manage-roles-and-permissions)」を参照してください。
- Microsoft Defenderのセキュリティソリューションは、Microsoft Defenderの統合RBACモデルを一部のまたは全部のワークロードで有効化する際、既存のMicrosoft Entraグローバル役割を尊重し続けます。つまり、セキュリティ管理者は割り当てられた管理者権限を保持します。
- 統合 RBAC でMicrosoft Sentinel ワークスペースをアクティブ化するには、次のものが必要です。

    - Microsoft Entra IDのセキュリティ管理者ロール
    - および次のいずれか:
        - サブスクリプション所有者(OR)
        - ワークスペース上のユーザー アクセス管理者 + Sentinel 共同作成者
- 統合 RBAC では、グローバル管理者はワークスペースに対する自動アクセス許可を付与しません。 これにより、自分自身に対するものを含め、アクセス許可を割り当てる権限が付与されます。

#### 既存のロールとアクセス許可の移行

新しいMicrosoft Defender統合 RBAC モデルを使用すると、サポートされている個々の統合 RBAC モデル内の既存のアクセス許可を新しい RBAC モデルに簡単に移行できます。

Defender for Endpoint Devices グループは、インターフェイスのデバイス グループ側を使用して、適切なデバイス グループにアクセスできるグループを定義するようになりました。

Microsoft Defender統合 RBAC モデル内に一覧表示されているすべてのアクセス許可は、下位互換性を確保するために、個々の RBAC モデルのアクセス許可に合わせて調整されます。 アクセス許可の調整方法の詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC) でのアクセス許可のマップ](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles)」を参照してください。

#### Microsoft Defender統合 RBAC モデルのアクティブ化

Microsoft Defenderの統一RBACモデルを使用するには、ワークロードをMicrosoft Defenderでアクティベートする必要があります。 有効化されるまでは、Microsoft Defenderは既存のRBACモデルを引き続き尊重しています。 Microsoft Sentinelは、ワークスペースごとにアクティブ化する必要があります。 詳細については、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

新しいアクセス許可モデルを使用するためにワークロードの一部またはすべてをアクティブ化すると、これらのワークロードのロールとアクセス許可は、Microsoft Defender ポータルのMicrosoft Defender統合 RBAC モデルによって完全に制御されます。

### Microsoft Defender の統合 RBAC モデルの使用を開始する

Microsoft Defender統合 RBAC モデルの使用を開始するには、次の手順をガイドとして使用します。

1. **カスタムロールの作成と既存のRBACロールモデルからのロールインポートを始めましょう**

    - [カスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)
    - [既存のRBACロールをインポートする](https://learn.microsoft.com/ja-jp/defender-xdr/import-rbac-roles)
    - [RBACロールの表示、編集、削除](https://learn.microsoft.com/ja-jp/defender-xdr/edit-delete-rbac-roles)
2. **Microsoft Defender の統合 RBAC モデルで役割を有効化し管理する**

    - [Microsoft Defender の統合 RBAC を有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)
3. **Microsoft Defender の統合 RBAC モデルについて詳しく知る**

    - [Microsoft Defender 統一 RBAC 権限](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)
    - [既存の RBAC ロールを Microsoft Defender の統合 RBAC ロールにマッピングする](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles)
4. **Microsoft Defender for Identity のスコープ付きアクセスについて詳しくはこちらをご覧ください**

    - [Microsoft Defender for Identity でスコープ付きアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)。
5. **複数のテナントにまたがる統一RBACを管理する**

    - [マルチテナント管理における統合ロールベースのアクセス制御を管理する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-urbac)

前の手順の動作を確認するには、次のビデオをご覧ください。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/manually-create-incident"} -->
## Microsoft Defenderポータル(Legacy)でインシデントまたはアラートを手動で作成してください - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/manually-create-incident
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 調査と運用ワークフローのために、Microsoft Defender ポータルでオンデマンドでインシデントとアラートを手動で作成する方法について説明します。

Important

この機能は プレビュー段階です。 プレビュー機能は運用環境での使用を想定しておらず、機能が制限されている可能性があります。 これらの機能は、お客様が早期にアクセスしてフィードバックを提供できるように、公式リリースの前に利用できます。

注

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケース体験について知りたい方は、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。

インシデントとアラートを手動で作成すると、セキュリティ オペレーション センター (SOC) チームは[、Microsoft Defender ポータル](https://security.microsoft.com)で必要に応じてインシデントとアラートを作成できます。 これを使用して、自動検出がトリガーされていない場合でも、調査、他のチームからのヒント、または統合インシデント キュー内の運用作業を追跡します。

この記事では、Defender ポータルからインシデントまたはアラートを手動で作成する方法について説明します。 インシデントを作成した後は、キュー内の他のインシデントと同様に [管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents) してください。

### 手動作成でできること

マニュアル作成は以下の機能をサポートしています:

- 初期アラートを使用して新しいインシデントを作成するか、既存のインシデントにアラートをアタッチします。
- タイトル、説明、重大度、カテゴリ、MITRE ATT&CK 手法、影響を受ける資産、証拠など、完全なインシデント メタデータを提供します。
- インシデントが相関関係に参加するか、スタンドアロンのままにするかを決定します。
- インシデントとアラートのデータは、自動的に生成されたインシデントと同じポータル ページ、高度なハンティング テーブル、API を介して送信されるため、既存の IT サービス管理 (ITSM) とレポート統合で使用できます。

### 前提条件

インシデントまたはアラートを手動で作成する前に、次の点を確認してください。

- テナントがMicrosoft Defenderにオンボードされます。
- 次のいずれかのMicrosoft Defender統合ロールベースのアクセス制御 (RBAC) ロールまたは同等のアクセス許可があります。
    - [**検出のチューニング – 管理**](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#authorization-and-settings)
    - [**Microsoft Sentinel レスポンダー**](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#microsoft-sentinel-responder) (Microsoft Sentinel のお客様向け)
    - [**Microsoft Sentinel共同作成者**](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#microsoft-sentinel-contributor) (Microsoft Sentinelのお客様向け)
- 割り当てられた RBAC スコープ内にある資産のアラートのみを作成できます。 スコープ外のアセットは、影響を受けたアセット ピッカーでは使用できません。

ロールの詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

### ポータルからインシデントまたはアラートを作成する

**Microsoft Defender ポータル**のインシデント キューから[インシデント](https://security.microsoft.com)またはアラートを手動で作成します。

#### 手順 1: インシデントまたはアラートを作成する

1. Microsoft Defender ポータルで、**調査と応答**&gt;**Incidents とアラート**に移動します。
2. 作成する内容に応じて、[ **インシデント** ] タブまたは [ **アラート** ] タブを選択します。
3. キュー のツール バーで、[ **作成**] を選択します。

    [Image: Microsoft Defender ポータルの [インシデント キュー] ツール バーの [作成] ボタンのスクリーンショット。]

    **新規作成**ウィザードが開きます。

#### 手順 2: ワークスペースを選択する (Microsoft Sentinelのみ)

**準備**手順で、Microsoft Sentinelお客様はこのインシデントのワークスペース スコープを選択します。 目的のワークスペースが表示されない場合は、[ワークスペースの追加] を選択して **追加**できます。

[Image: Microsoft Defender ポータルの [新規作成] ウィザードの [準備] ステップのスクリーンショット。ワークスペースの選択ドロップダウンが表示されています。]

#### 手順 3: アラートの詳細を指定する

[ **アラートの詳細** ] ステップで、新しいインシデントを作成するか、既存のインシデントにアラートをアタッチするかを選択し、関連付けの動作を設定して、アラート メタデータを入力します。

[Image: Microsoft Defender ポータルの [新しい作成] ウィザードの [アラートの詳細] ステップのスクリーンショット。]

| フィールド | 必須 | Notes |
| --- | --- | --- |
| 新しいインシデントを作成するか、アラートを既存のインシデントと関連付ける | Yes | [ **新しいインシデントの作成** ] を選択して、新しいインシデントを開きます。 [ **アラートを既存のインシデントと関連付ける** ] を選択し、インシデント ID を指定して、そのインシデントにアラートをアタッチします。 |
| このアラートのインシデント相関関係を有効にする | No | 選択すると、インシデントは標準のDefender関連付けロジックに参加し、関連するインシデントとマージされる可能性があります。 インシデントをスタンドアロンのままにするには、チェック ボックスをオフにします。 |
| アラート のタイトル | Yes | アラートの短いわかりやすい名前。 |
| Severity | Yes | 高、中、低、または情報レベル。 |
| Category | Yes | Defender アラート カテゴリの分類体系へのマッピング。 |
| MITRE ATT&CK の手法 | No | アクティビティを記述する 1 つ以上の手法 ID。 |
| Description | Yes | アラートが表す内容の説明。 新しいインシデントの場合、最初にアタッチされたアラートの説明が既定のインシデントの説明になります。 |
| 推奨アクション | No | レスポンダー向けのフリー テキスト ガイダンス。 |
| Sentinel ワークスペース | はい (Microsoft Sentinelのお客様のみ) | アラートとインシデントを受信するMicrosoft Sentinel ワークスペース。 |

注

手動で作成されたアラートには**、サービス ソース (Microsoft Defender XDR**、**検出ソース: 手動**、**製品名: Microsoft Defender XDR**) のタグが付けられます。そのため、アラート キューと高度なハンティングでフィルター処理できます。

**[次へ]** を選択して続行します。

#### 手順 4: エンティティを選択する

[ **エンティティの選択** ] ステップで、資産をアタッチし、アラートが適用される証拠を示します。

[Image: [新しい作成] ウィザードの [エンティティの選択] ステップのスクリーンショット。影響を受けた資産ピッカーが開いています。]

- **影響を受けた資産** (必須): 少なくとも 1 つの資産を追加します。 検索とオートコンプリートを使用して、デバイス、ID、メールボックス、IP アドレス、またはその他のサポートされているエンティティの種類を名前または一意の識別子で検索します。 影響を受ける資産は、インシデント コンテキストに対して優先順位が付けられます。
- **関連する証拠** (省略可能): ファイル、プロセス、URL、IP アドレス、またはその他の補足証拠を追加します。

追加できるのは、RBAC スコープ内の資産のみです。

**[次へ]** を選択して続行します。

#### ステップ5:アラートを関連するインシデントにリンクさせる

**関連インシデント**ステップで、新しいインシデントを作成するか、既存のインシデントとアラートを関連付けるかを選択します。 既存のインシデントと関連付ける場合は、インシデント ID を指定します。

[Image: [新しい作成] ウィザードの [関連インシデント] ステップのスクリーンショット。既存のインシデントと関連付けるオプションとインシデント ID の入力フィールドが表示されています。]

**[次へ]** を選択して続行します。

#### 手順 6: 確認と作成

[ **確認と作成** ] 手順で、アラートとインシデントの詳細を確認し、[ **作成**] を選択します。

インシデントを作成すると、ウィザードによって作成が確認され、新しいインシデントとアラートへのリンクが表示されます。

インシデントが作成されたら、[ [インシデントの管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents) ] ウィンドウから所有者フィールドとタグ フィールドを設定できます。

### 手動で作成されたインシデントとアラートが表示される場所

作成後、手動で生成されたコンテンツは、自動的に生成されたコンテンツと同じサーフェスを通過します。

- **インシデント キューとアラート キュー**（インシデントの詳細、アラート ページ、アクティビティ ログを含む）を Microsoft Defender ポータルで確認できます。
- 影響を受けた資産と関連する証拠の**エンティティ ページ**。
- **高度なハンティング** テーブル ( [`AlertInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertinfo-table)、 [`AlertEvidence`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertevidence-table)、 `SecurityAlert`、 `SecurityIncident`など)。
- MICROSOFT GRAPH セキュリティ インシデントやアラート API、ITSM とレポート統合で使用される Azure Resource Manager (ARM) API を含む API。

手動で生成されたインシデントに対するすべての作成および更新アクションは、インシデント **アクティビティ ログ**、アラートのコメントと履歴、Microsoft 365監査ログに表示されるため、だれがいつ何をしたかを監査できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/merge-incident-cases-manually"} -->
## Microsoft Defenderポータルでインシデントケースを手動で統合する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/merge-incident-cases-manually
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: 関連するインシデントケースを単一のケースとして調査すべき場合、Microsoft Defenderポータルでインシデントケースを手動で統合する方法を学びましょう。

不審な活動が検出されると、インシデントケースが自動的に作成され、Microsoft Defenderポータルで関連付けられます。 関連するインシデントケースが自動的に統合されなかったり、複数のインシデントケースを一つのケースとして調査すべきだと判断した場合もあります。

手動マージを使って関連するインシデントケースを統合してください。 事件事件が統合されると、1つのケースIDが保持され、ケースデータは保持されたケースに統合され、他のケースIDは削除されます。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

Note

解決済みのインシデントケースは統合できません。

### 前提条件

開始する前に次の点を確認します。

- テナントはMicrosoft Defenderポータルにオンボーディングされています。
- Defenderポータルでインシデントケースにアクセスできます。
- **Security Data Manage** の Microsoft Defender 統合 RBAC アクセス許可を所有しています。
- 統合したいすべてのインシデントケースにアクセスできます。

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。 割り当てられたデータソースとスコープに含まれるインシデントケースのみをマージできます。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### ケースページからインシデントケースを統合してください

**ケース**ページからインシデントケースを統合するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 統合したいインシデントケースを選択してください。
5. **ケースの統合**を選択します。

    [Image: Microsoft Defender ポータルの ［ケース］ ページで複数のインシデント ケースが選択され、［ケースの管理］ と ［ケースのマージ］ のアクションが利用可能になっている状態を示すスクリーンショット。]
6. 「 **ケースを統合** 」のパネルで、選択したケースを確認してください。
7. **コメント**欄に、なぜケースを統合するのかを説明するコメントを入力してください。
8. この **合併の理由**の一覧では、合併の理由を1つ以上選択します。

    次のような理由が考えられます。

    - 同じ脅威源です
    - 類似のTTPや行動
    - 同じ俳優
    - 同じキャンペーン
    - 共有指標
    - 同じ資産
    - ネットワーク近接性
    - 事象の因果順序
    - 時間的近接性
    - 横方向移動経路
9. **ケースの統合**を選択します。

### 事件ページからインシデントケースを統合する

未解決のインシデントケースからインシデントケースを統合するには:

インシデントケースページから統合するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 統合したいインシデントケースを開きます。
5. 三点メニューを選択してください。
6. **ケースの統合**を選択します。
7. ケース **を統合** するペインで、統合したいケースを検索してください。
8. ケースを選んでください。
9. **コメント**欄に、なぜケースを統合するのかを説明するコメントを入力してください。
10. この **合併の理由**の一覧では、合併の理由を1つ以上選択します。

    次のような理由が考えられます。

    - 同じ脅威源です
    - 類似のTTPや行動
    - 同じ俳優
    - 同じキャンペーン
    - 共有指標
    - 同じ資産
    - ネットワーク近接性
    - 事象の因果順序
    - 時間的近接性
    - 横方向移動経路
11. **ケースの統合**を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/merge-incidents-manually"} -->
## Microsoft Defenderポータル(Legacy)でインシデントを手動でマージする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/merge-incidents-manually
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルで 2 つ以上のインシデントを 1 つのインシデントにマージして、インシデントをより効率的かつ効果的に調査し、より迅速かつ正確に解決する方法について説明します。

Note

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースの体験については、[Microsoft Defenderポータルの「インシデントケースを手動で統合](https://learn.microsoft.com/ja-jp/defender-xdr/merge-incident-cases-manually)する」をご覧ください。

不審なアクティビティが検出されると、Microsoft Defender ポータルでインシデントが自動的に作成されます。 2 つのインシデントが同じ攻撃ストーリーの一部を記述する場合、Defender は通常、インシデントを 1 つのインシデントに自動的にマージして、インシデントをより効率的かつ効果的に調査し、より迅速かつ正確に解決するのに役立ちます。

ただし、インシデントのマージを妨げる特定の条件が原因で、インシデントの自動マージが行われない場合があります。 インシデントがいつマージされるか、マージされないかについて詳しくは、「 [インシデントの関連付けとマージ](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation#incident-correlation-and-merging)」をご覧ください。 インシデントの自動マージが発生しない場合、または 2 つの (結合されていない) インシデントが関連しており、1 つのユニットとして調査する必要があると個別に判断した場合は、それらを手動でマージできます。 以下のセクションでは、インシデントを手動で統合する方法について説明します。

### 前提条件

- ユーザーには、インシデント キューを表示するためのアクセス許可が必要です。
- ユーザーは、マージするすべてのインシデントに対する読み取りと書き込みのアクセス許可を持っている必要があります。 異なるソースからのインシデントには、異なる RBAC ロールが定義されています。
- マージの候補となるインシデントは、[ **割り当て**先]、[ **分類**]、および **[決定]** フィールドに対して、互いに同じ値または null 値を持つ必要があります。

### インシデント キュー ページからインシデントをマージする

インシデント キュー ページからインシデントをマージするには、次の手順に従います。

1. インシデント キューを開きます。 Microsoft Defender ポータルのクイック起動メニューから、**調査と対応&gt;インシデントとアラート&gt;インシデント** を選択します。
2. キュー内の行の先頭にあるチェック ボックスをオンにして、マージする 2 つのインシデントを選択します。 2 つのインシデントがマークされると、ツール バーに [ **インシデントのマージ** ] ボタンが表示されます。

    [Image: キューからインシデントを選択してマージするスクリーンショット。]
3. ツールバーから**インシデントをマージ**を選択します。 **[インシデントのマージ]** ポップアップが開きます。
4. [ **マージ理由** ] テキスト ボックスに、インシデントをマージする理由の説明を入力します。
5. 定義済みのオプションのいずれかを選択して、インシデントをマージする理由を説明するフィードバックを提供します。 このフィードバックを提供することで、Microsoftは将来的にアラートの相関性を向上させることができます。
6. フライアウトの下部にある**インシデントのマージ**を選択して、マージを実行します。

    [Image: キュー内のインシデントをマージする画面のスクリーンショット。]
7. 表示される確認ダイアログで、[マージ] を選択 **します**。 マージが完了すると、"成功" 通知が表示され、マージされた (ターゲット) インシデントに移動するためのリンクが表示されます。

    マージが失敗した場合は、インシデントがマージに失敗したことを示すメッセージが表示されるダイアログ ボックスが表示されます。 両方のインシデントが同じ値を持っていること、または [ **割り当て**先]、[ **分類**]、[決定] の少なくとも 1 つのインシデントに null 値があることを確認 **します**。

### インシデント ページ内からインシデントをマージする

インシデント ページ内からインシデントをマージするには、次の手順に従います。

1. インシデント キューからマージする 2 つのインシデントの 1 つを選択します。 これは、Microsoft Defender がどちらに該当するかを判断するため、ソース インシデントまたはターゲット インシデントのいずれかである可能性があります。 詳細については、「 [マージ プロセスの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation#details-of-the-merge-process)」を参照してください。
2. インシデント ページが表示されます。 インシデント ページの **[アクション** ] メニュー (右上隅にある 3 つのドット) から、[ **インシデントのマージ**] を選択します。

    [Image: インシデント ページでインシデントをマージする画面のスクリーンショット。]
3. **[インシデントのマージ]** ポップアップが表示されます。 [ **その他のインシデント名または ID** ] フィールドで、開いているインシデントとマージするインシデントの名前または ID の入力を開始します。 使用可能なインシデントの一覧は、入力時に動的に表示され、フィルター処理されます。 一覧に目的のファイルが表示されたら、それを選択します。

    [Image: インシデント ページのインシデント マージ パネルのスクリーンショット。]
4. [ **コメント** ] テキスト ボックスに、インシデントをマージする理由の説明を入力します。
5. フライアウトの下部にある**インシデントのマージ**を選択して、マージを実行します。
6. 表示される確認ダイアログで、[マージ] を選択 **します**。 マージが完了すると、"成功" 通知が表示され、開いているインシデントが閉じられ、マージされた (ターゲット) インシデントにリダイレクトされます。

    マージが失敗した場合は、インシデントがマージに失敗したことを示すメッセージが表示されるダイアログ ボックスが表示されます。 マージを成功させるには、両方のインシデントが同じ値を持っている必要があります。または、 **割り当て先**、 **分類**、 **および決定**に対して、少なくとも 1 つのインシデントに null 値が必要です。

### 備考

インシデントをマージするときは、次の動作に注意してください。

- インシデントがマージ処理中の場合、どちらのインシデントにも表示または変更を加えることはできません。
- インシデントのマージは、ターゲット インシデントのアクティビティ ログに記録されます。 ログ メッセージには、オープン (ターゲット) インシデントにマージされたソース インシデントの名前と ID が表示されます。
- ソース インシデントからのアクティビティ ログ エントリは、ターゲット インシデントのアクティビティ ログにコピーされます。 エントリは、ソース インシデントからマージされたことを示す表示付きで表示されます。 アクティビティ ログをフィルター処理して、ソース インシデントまたはターゲット インシデント、またはその両方のエントリを表示できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-365-defender"} -->
## Microsoft Defender XDRとは - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender
- Service: defender-xdr
- Article date: 2026-08-07
- Summary: Microsoft Defender XDRは、デバイス、ID、データ、アプリケーションを保護するために設計された協調型の脅威保護ソリューションです。

Microsoft Defender XDRは、エンドポイント、ID、電子メール、アプリケーション全体で検出、防止、調査、応答をネイティブに調整し、高度な攻撃に対する統合された保護を提供する、侵害前および侵害後の統合されたエンタープライズ防御スイートです。

Microsoft Defenderは、他のMicrosoftセキュリティ製品からの情報を活用し、セキュリティチームが組織を守り、脅威を検出するのを支援します。以下は以下の製品です。

- [**Microsoft Defender for Endpoint**](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [**Microsoft Defender for Office 365**](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)
- [**Microsoft Defender for Identity**](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)
- [**Microsoft Defender for Cloud Apps**](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)
- [**Microsoft Defender 脆弱性の管理**](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)
- [**Microsoft Defender for Cloud**](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)
- [**Microsoft Entra ID保護**](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection)
- [**Microsoft データ損失防止**](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/dlp-learn-about-dlp)
- [**アプリ ガバナンス**](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)
- [**Microsoft Purview インサイダー リスク管理**](https://learn.microsoft.com/ja-jp/purview/insider-risk-management-solution-overview)
- [**Microsoft セキュリティ露出管理**](https://learn.microsoft.com/ja-jp/security-exposure-management)

統合されたMicrosoft Defenderソリューションにより、セキュリティ専門家はこれらの製品が受け取る脅威シグナルをつなぎ合わせ、脅威の全範囲と影響を把握できます。つまり、どのように環境に侵入し、何に影響を与え、現在組織にどのような影響を与えているかを把握できます。 Microsoft Defenderは攻撃を防止または停止するための自動対応を行い、影響を受けたメールボックス、エンドポイント、ユーザーIDを自己修復します。

注:

Microsoft Defender、ライセンスを取得しプロビジョニングしたMicrosoftセキュリティ製品からの信号を相関させます。

### Microsoft Defender 保護

Microsoft Defenderサービスは以下を保護します:

- **Defender for Endpoint を使用したエンドポイント** - Microsoft Defender for Endpointは、予防保護、侵害後の検出、自動調査、対応のための統合エンドポイント プラットフォームです。
- **Defender 脆弱性管理を使用した資産** - Microsoft Defender の脆弱性管理は、継続的な資産の可視性、インテリジェントなリスクベースの評価、組み込みの修復ツールを提供し、セキュリティと IT チームが組織全体の重大な脆弱性や不適切な構成に優先順位を付けて対処するのに役立ちます。
- **電子メールと Defender for Office 365 との協働** - Defender for Office 365 は、電子メール メッセージ、リンク (URL)、およびコラボレーション ツールによって引き起こされる悪意のある脅威から組織を保護します。
- **Defender for Identity と Microsoft Entra ID 保護 による ID** - Microsoft Defender for Identity は、オンプレミスの Active Directory からのシグナル情報を使用して、組織を標的とする高度な脅威、侵害された ID、悪意のある内部関係者の活動を特定、検出、調査するクラウドベースのセキュリティ ソリューションです。 Microsoft Entra ID 保護 では、Microsoft がMicrosoft Entra IDを持つ組織、Microsoft アカウントを使用したコンシューマースペース、Xbox でのゲームで得た学習を使用して、ユーザーを保護します。
- **Defender for Cloud Appsを使用するアプリケーション** - Microsoft Defender for Cloud Appsは、深い可視性、強力なデータ制御、および強化された脅威保護をクラウド アプリに提供する包括的なクロス SaaS ソリューションです。

Microsoft Defenderの独自のクロスプロダクト層は、個々のサービスコンポーネントを以下のように拡張します:

- シグナル共有と自動化されたアクションを通じて、攻撃から保護し、サービス全体の防御的な対応を調整します。
- アラート、疑わしいイベント、影響を受けた資産に関するデータをインシデントに結合することで、セキュリティ チームの製品アラート、動作、コンテキスト全体にわたる攻撃の完全なストーリーを説明します。
- 自動修復によって影響を受ける資産の自己復旧をトリガーすることで、侵害への対応を自動化します。
- セキュリティ チームがエンドポイント、ID、電子メール、クラウド アプリのデータに対して詳細で効果的な脅威ハンティングを実行できるようにします。

製品間機能Microsoft Defender XDR次のとおりです。

- **Microsoft Defender ポータルにおけるクロス製品の単一の統合ビュー** - [Microsoft Defender portal](https://go.microsoft.com/fwlink/p/?linkid=2077139) 内の 1 つのキューと 1 つのペインで、検出、影響を受けた資産、実行された自動アクション、関連する証拠に関するすべての情報を一元的に表示します。
- **複合インシデント キュー** - セキュリティ担当者が、攻撃範囲全体、影響を受ける資産、自動修復アクションをグループ化し、適切なタイミングで表示できるようにすることで、重要な情報に集中できるようにします。
- **[自動攻撃妨害](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)** - Microsoft Defender XDRは複数のワークロードからの高信頼度シグナルを相関し、進行中の攻撃を阻止し横方向の動きを制限するために自動的にコンテインメントアクションを適用します。

    例えば、Defender for Endpointで保護されているエンドポイントで悪意のあるファイルが検出された場合、Defender for Office 365にそのファイルをスキャンし、すべてのメールメッセージから削除するよう指示します。 ファイルは、Microsoft 365 セキュリティ スイート全体によってブロックされます。
- **侵害されたデバイス、ユーザーID、メールボックスの自己修復** - Microsoft DefenderはAI搭載の自動アクションとプレイブックを用いて、影響を受けた資産を安全な状態に修復します。 Microsoft Defenderはスイート製品の自動修復機能を活用し、インシデントに関連するすべての影響を受けた資産が可能な限り自動的に修復されることを保証します。
- **製品間脅威ハンティング** - セキュリティ チームは、組織的知識を活用して、さまざまな保護製品によって収集された生データに対して独自のカスタム クエリを作成することで、侵害の兆候を探し出すことができます。 Microsoft Defender XDR は、Defender for Endpoint、Defender for Office 365、Defender for Identity、Defender for Cloud Apps からの過去 30 日間の生シグナルとアラート データへのクエリベースのアクセスを提供します。

### 概要

https://security.microsoft.comのMicrosoft Defender ポータルでサービスを有効にするには、Microsoft Defender XDRライセンス要件を満たす必要があります。 詳細については、以下を参照してください:

- [ライセンス要件](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)
- [Microsoft Defender XDRを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)
- [Microsoft Defender ポータルでのMicrosoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal)

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-365-defender-portal"} -->
## Microsoft Defender ポータルでのMicrosoft Defender XDR - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal
- Service: defender-xdr
- Article date: 2025-10-31
- Summary: Microsoft Defender ポータルで、Microsoft Defender XDRとその他のサービスがどのように補完されるかについて説明します。

https://security.microsoft.comのMicrosoft Defender ポータルは、organization全体とそのすべてのコンポーネントにわたる脅威に対する保護、検出、調査、対応を中央の場所に組み合わせています。 Defender ポータルでは、簡単に使用できるように、情報への迅速なアクセス、よりシンプルなレイアウト、関連情報のまとめが強調されています。 これには、Microsoft Defender XDR と、アクセスがプロビジョニングされている他の Microsoft セキュリティ ソリューションの機能と機能性が含まれます。

Microsoft Defender ポータルに含まれるサービスの詳細については、次のリソースを参照してください。

- **[Microsoft Defender ポータルでのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mde)**
- **[Microsoft Defender ポータルでのOffice 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mdo)**
- **[Microsoft Defender ポータルでのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/microsoft-365-security-center-mdi)**
- **[Microsoft Defender ポータルでのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/microsoft-365-security-center-defender-cloud-apps)**
- **[Microsoft Defender for Cloud と Microsoft Defender の統合](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-integration-365)**
- **[Microsoft Defender ポータルでの Microsoft Purview データ損失防止アラート](https://learn.microsoft.com/ja-jp/defender-xdr/dlp-investigate-alerts-defender)**
- **[Microsoft Defender ポータルでのMicrosoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)**
- **[Microsoft Defender ポータルに組み込まれた Microsoft Security Copilot エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)**
- **[Microsoft Defender ポータルでの IoT エンタープライズ監視のMicrosoft Defender](https://learn.microsoft.com/ja-jp/azure/defender-for-iot/organizations/eiot-defender-for-endpoint)**
- **[Microsoft Defender ポータルの Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-defender-portal)**
- **[Microsoft Defender ポータルでの Microsoft Purview インサイダー リスク管理 アラート](https://learn.microsoft.com/ja-jp/defender-xdr/irm-investigate-alerts-defender)**

重要

Microsoft Sentinelは、Microsoft Defender XDRまたは E5 ライセンスの有無にかかわらず、Microsoft Defender ポータルで一般公開されています。 詳細については、[Microsoft Defender ポータルの「Microsoft Sentinel」を](https://go.microsoft.com/fwlink/p/?linkid=2263690)参照してください。

**2027 年 3 月 31 日以降、**Microsoft SentinelはAzure portalでサポートされなくなり、Microsoft Defender ポータルでのみ使用できるようになります。

現在、Azure portalでMicrosoft Sentinelを使用している場合は、スムーズな移行を確保し、Microsoft Defender[によって提供される統合セキュリティ操作エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)を最大限に活用するために、今すぐ Defender ポータルへの移行の計画を開始することをお勧めします。 詳細については、「[Microsoft Sentinel環境を Defender ポータルに移行する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)」および「[すべてのMicrosoft Sentinelユーザー向けのMicrosoft Defender ポータルへの移行の計画](https://techcommunity.microsoft.com/blog/microsoft-security-blog/planning-your-move-to-microsoft-defender-portal-for-all-microsoft-sentinel-custo/4428613) (ブログ)」を参照してください。

Defender ポータルの詳細については、この短いビデオをご覧ください。

### 想定される変化

Microsoft Defenderは、Microsoft Defenderポータル内でさまざまなMicrosoftセキュリティソリューションからの信号を関連付け、セキュリティチームが攻撃を調査・対応する際に、以下の統一体験群にまとめています:

- インシデントとアラート
- 狩猟
- 申請とアクション
- 脅威の分析

Microsoft Defender ポータルでは*、統一性、明確さ、および一般的な目標が強調されています*。 エンティティと通知の検索もポータルで統合されます。

注:

Microsoft Defender ポータルでは、サブスクリプションに含まれるセキュリティ機能のみが表示されます。 たとえば、Defender for Office 365があり、Defender for Endpoint ではない場合、Defender for Office 365 の機能は表示されますが、デバイス保護の機能は表示されません。

### インシデントとアラートの調査

Microsoft Defenderは、組織内のすべてのMicrosoftセキュリティソリューションからの[アラートやイベント](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation)をインシデントに関連付けます。 **インシデント** は、1 つの脅威または攻撃に関連するアラートのコレクションです。 インシデントは、脅威の重大度と、organizationへの潜在的な影響に基づいて優先順位が付けられます。

[Image: Microsoft Defender ポータルの [インシデント] ページ。]

インシデント名を選択すると、セキュリティ情報を一元化する価値を示すページが表示され、電子メールから ID、エンドポイントまで、脅威の完全な拡張に関するより良い分析情報が得られます。

[Image: Microsoft Defender ポータルのインシデントの攻撃ストーリー ページを示すスクリーンショット。]

時間をかけて環境内のインシデントを確認し、各アラートをドリルダウンし、情報にアクセスして分析の次の手順を決定する方法についての理解を深める練習をします。

詳細については、「[Microsoft Defender ポータルのインシデント](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)」を参照してください。

### 狩猟

カスタム検出ルールを構築し、環境内の特定の脅威を検出できます。 **ハンティング**では、クエリ ベースの脅威ハンティング ツールを使用します。これにより、organization内のイベントを事前に検査して脅威インジケーターとエンティティを見つけることができます。 これらのルールは自動的に実行され、侵害の疑いのあるアクティビティ、マシンの構成ミス、その他の結果をチェックし、それに対応します。

詳細については、「Microsoft Defenderの[高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。

### アクションと申請

**アクション**は、Microsoft Defender ポータルのエンティティに対して実行されるタスクです。 アクションは、デバイスやユーザーなどの資産に対して実行でき、1 つのエンティティまたは複数のエンティティに対して一度に実行でき、手動または自動で実行できます。

自動アクションは、Microsoft Defender内の機能で、アラートやインシデントに対して攻撃に対して自動的かつ迅速に対応するのに役立ちます。 自動アクションには、次のものが含まれます。

- [自動調査および対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)
- [攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)

これらのアクションは、Microsoft Defender ポータルの [**\[アクション センター**](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)] ページで確認および管理できます。

ファイル、電子メール、電子メールの添付ファイル、URL、または Teams メッセージは、[ **提出]** ページで Microsoft に送信して、詳細な分析を行うことができます。 詳細については、 [提出ガイド](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)を参照してください。

### 脅威の分析

[**Threat analytics**](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)は、専門のMicrosoftセキュリティ研究者によるMicrosoft Defenderの脅威インテリジェンスソリューションです。 これは、次のような新たな脅威に直面しながら、セキュリティ チームが可能な限り効率的に対応できるように設計されています。

- アクティブな脅威アクターとその攻撃活動
- 人気のある新しい攻撃手法
- 重大な脆弱性
- 一般的な攻撃対象領域
- 流行しているマルウェア

### Microsoft Defender の設定

Microsoft Defenderの設定はMicrosoft Defenderポータルの**設定&gt; Microsoft Defender XDR**ページで管理できます。 [設定] ページでは、次の構成を行うことができます。

- [インシデント](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-notifications-incidents)、[対応アクション](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-response-actions-notifications)、[脅威分析レポート](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-threat-analytics-notifications)の通知をEmailします。
- [アクセス許可とロール](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)
- [ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)
- [資産ルールの管理](https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules)
- [アラートのチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#tune-an-alert)
- 重要な資産管理

### 統合された検索と通知

#### グローバル検索

Microsoft Defender ポータルの検索機能は、ページの上部にあります。 入力すると、エンティティを見つけやすくするための提案が提供されます。 強化された検索結果ページでは、すべてのエンティティからの結果が一元化されます。

[Image: Microsoft Defender ポータルの検索バーのスクリーンショット。]

検索結果は、検索語句に関連するセクションによって分類されます。 Microsoft Defender ポータルでは、次のエンティティを検索できます。

- **デバイス** - Defender for Endpoint、Defender for Identity、Defender for Cloud、Microsoft Sentinelでサポートされます。
- **ユーザー** - Defender for Endpoint、Defender for Identity、Defender for Cloud Apps、Microsoft Sentinelでサポートされます。
- **ファイル、IP、URL** - Defender for Endpoint と同じ機能。
    注:

    IP と URL の検索は完全一致に基づいており、検索結果ページには表示されません。エンティティ ページに直接移動します。
- **Microsoft Defender 脆弱性の管理** - Defender for Endpoint と同じ機能 (脆弱性、ソフトウェア、推奨事項)。

検索では、Microsoft Tech Community ポータルの関連リンク、Microsoft Learn の関連ドキュメント、ポータル内のナビゲーション アイテム、フィードバックを提供できるリンクからの結果も提供されます。 検索履歴はブラウザーに保存され、今後 30 日間アクセスできます。

#### 通知

通知は、Defender ポータルで重要なイベントや更新プログラムについて通知するメッセージです。 セキュリティ タスクとアラートを確認するのに役立ちます。

[Image: Microsoft Defender ポータルの通知アイコンのスクリーンショット。]

通知は、ポータルのユーザー インターフェイスの上部バーにあります。 通知アイコンをクリックすると、ベルのように表示されます。 アイコンの番号は、その数の未読通知があることを示します。

通知では、さまざまな種類のイベントまたは更新プログラムについて通知できます。

- 成功: デバイスのスキャンやポリシーの適用など、アクションまたはタスクが正常に完了した場合。
- 進行中: アクションが進行中の場合。
- 情報: 役に立つ情報がある場合。
- 警告: コンプライアンス違反のデバイスや更新する必要があるポリシーなど、潜在的な問題やリスクがある場合。
- エラー: インシデントが削除またはマージされた、スキャンが失敗した、ポリシーを適用できなかったなど、確認や対応が必要なエラーや障害が発生した場合。

各通知には、イベントまたは更新に関する関連情報を提供するタイトルとコンテンツがあります。 各通知には、通知が生成されたタイミングを示すタイムスタンプもあります。

ビューから通知を非表示にすることができます。 通知の右側にある *x* アイコンをクリックすると、1 つの通知を無視できます。 通知パネルの上部にある [すべて閉じる] を使用して、1 回のクリックでリスト内のすべての通知を *無視* することもできます。

通知を無視しても、ポータルから削除されることはありません。 通知パネルの下部にある [無視された表示] を選択すると、無視 *された* 通知を常に表示できます。

通知は、通知パネルで生成された時間で並べ替えられます。最新の通知が最初に表示されます。 通知の一覧をスクロールして、古い通知を表示できます。

### セキュリティ アナリスト向けトレーニング

Microsoft Learnのこの学習パスを通じて、Microsoft Defenderを理解し、セキュリティ脅威の特定、制御、修復にどのように役立てるかを理解できます。

| トレーニング: | Microsoft Defender XDRを使用して脅威を軽減する |
| --- | --- |
| [Image: Microsoft Defender XDRトレーニング アイコン。] | ドメイン間で脅威データを分析し、Microsoft Defender XDRの組み込みのオーケストレーションと自動化を使用して脅威を迅速に修復します。 このラーニング パスは、試験 SC-200: Microsoft Security Operations Analyst と一致します。<br> 9 時間 31 分 - ラーニング パス - 11 モジュール |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-365-defender-train-security-staff"} -->
## Microsoft Defender XDRのセキュリティ スタッフをトレーニングする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-train-security-staff
- Service: defender-xdr
- Article date: 2024-07-09
- Summary: セキュリティ スタッフの迅速な立ち上げのための主要なトレーニング リソースにアクセスします。

**適用対象:**

- Microsoft Defender XDR

組織とそのデータを攻撃者から守る緊急性を考えると、セキュリティスタッフを迅速にMicrosoft Defenderに導入する必要があります。 Microsoftは、Microsoft Defenderおよび関連サービス向けに、さまざまな学習および自己学習リソースを提供しています。

### Microsoft Defender XDR忍者トレーニング

[Microsoft Defender XDR Ninja トレーニング](https://techcommunity.microsoft.com/t5/microsoft-365-defender/become-a-microsoft-365-defender-ninja/ba-p/1789376)は、Microsoft Defender XDRの機能をステップ実行するための一連の編成されたセクションとモジュールです。 トレーニングは、Microsoft Defender for Endpointなどの脅威シグナル ソース全体を対象としますが、個々のソース自体はカバーしていません。

コンテンツは、基礎、中間、エキスパートの 3 つの異なる知識レベルに構成されています。 各レベルには、資料の理解をテストするための知識チェックが含まれています。

### 学習パス

これらの学習パスとそのモジュールを活用し、Microsoft DefenderおよびMicrosoft Defender for Endpointの理解を、モジュールとユニットごとに深めましょう。

- [Microsoft Defenderでサイバー攻撃を検知し、対応する](https://learn.microsoft.com/ja-jp/training/paths/defender-detect-respond/)
- [Microsoft Defender for Endpoint で組織を保護する](https://learn.microsoft.com/ja-jp/training/paths/defender-endpoint-fundamentals/)

### Microsoft Defender ポータルラーニング ハブのラーニング パス

ラーニング パスとトレーニング モジュールは、 [learn.microsoft.com](https://go.microsoft.com/fwlink/?linkid=2273118) で利用できます。 次のようなリソースにアクセスできます。

- Defender XDR の学習パス
- Microsoft Defender XDR忍者トレーニング
- 仮想トレーニング セッション
- Microsoft 技術コミュニティ
- Microsoft Copilot for Security

[ラーニング パスの一覧](https://learn.microsoft.com/ja-jp/training/browse/?products=m365-ems-cloud-app-security%2Cdefender-for-cloud-apps%2Cdefender-identity%2Cm365-information-protection%2Cm365-threat-protection%2Cmdatp%2Cdefender-office365&expanded=m365%2Coffice-365)を参照し、製品/サービス、ロール、レベルなどをフィルター処理します。

### 試用環境でのハンズオン

学習の最良の方法の一つは、Microsoft Defenderおよび関連サービスを試験環境で設定・テストすることです。 詳細は「[Microsoft Defenderのパイロットおよびデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview)」をご覧ください。

### 攻撃のシミュレート

セキュリティ スタッフがサイバー攻撃を検出して対応する能力をテストするには、シミュレートされた攻撃を使用します。 詳細については、「[Microsoft Defender ポータルで攻撃をシミュレート](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond#simulate-attacks-with-the-microsoft-365-defender-portal)する」を参照してください。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-365-security-center-mde"} -->
## Microsoft Defender ポータルでのMicrosoft Defender for Endpoint - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mde
- Service: defender-xdr
- Article date: 2024-10-16
- Summary: Microsoft Defender ポータルでMicrosoft Defender for Endpointを実行する場合に必要な内容の概要を確認する

[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)は、Microsoft Defender ポータルの一部であり、セキュリティ チームがインシデントとアラートを管理し、脅威を検出し、調査と対応を自動化するための統合されたエクスペリエンスを提供します。 Microsoft Defender ポータル (https://security.microsoft.com) には、資産を保護し、脅威を検出、調査、対応するセキュリティ機能が組み合わされています。

ノート PC、電話、タブレット、ルーター、ファイアウォールなどのエンドポイントは、ネットワークへのエントリ ポイントです。 Microsoft Defender for Endpointは、ネットワーク上のアクティビティを可視化し、高度な脅威を検出して対応することで、これらのエンドポイントをセキュリティで保護するのに役立ちます。

このガイドでは、Microsoft Defender ポータルでMicrosoft Defender for Endpointを実行する場合の想定内容について説明します。

### 始める前に知っておくこと

Microsoft Defender ポータルでMicrosoft Defender for Endpointを使用するには、Microsoft Defender for Endpoint ライセンスが必要です。 詳細については、「[Microsoft Defender for Endpoint ライセンス](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements#licensing-requirements)」を参照してください。

さらに、ハードウェアとソフトウェア、ブラウザー、ネットワーク接続、および Microsoft Defender ウイルス対策との互換性に関する要件があることを確認します。 詳細については、「[最小要件Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

また、Microsoft Defender ポータルにアクセスするために必要なアクセス許可も必要です。 詳細については、「 [基本的なアクセス許可を使用してポータルにアクセスする](https://learn.microsoft.com/ja-jp/defender-endpoint/basic-permissions)」を参照してください。

### 想定される変化

#### 調査と対応

Microsoft Defender ポータルの調査と対応機能は、インシデントとアラートの調査と対応に役立ちます。 インシデントは、相互に関連するアラートのグループです。

##### インシデントと警告

インシデントに関係するデバイスは、インシデントのページ [攻撃ストーリー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#attack-story)、インシデント グラフ、 [資産タブに](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#assets) 表示されます。関連するデバイス、インシデントをトリガーしたアラート、実行されたアクションなど、インシデントの詳細を表示できます。 デバイスの分離、調査パッケージの収集など、インシデントにアクションを適用できます。

[Image: インシデントに関連するデバイスが強調表示されている [資産] タブのスクリーンショット。]

[アラート] ページに個々のアラートが表示されます。 関連するデバイス、アラートの一部であるインシデント、実行されたアクションなど、アラートの詳細を表示できます。 アラート ページでアラートにアクションを適用することもできます。

##### 狩猟

エンドポイント、Office 365 メールボックスなどに対する脅威、マルウェア、悪意のあるアクティビティを積極的に検索するために、[高度な検索クエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使用します。 これらの強力なクエリを使用して、既知の脅威と潜在的な脅威の両方の脅威インジケーターとエンティティを見つけて確認できます。

高度なハンティング クエリから[カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)を構築すると、侵害アクティビティやデバイスの構成ミスを示す可能性のあるイベントを事前に監視するのに役立ちます。

##### アクション センターと申請

[アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)には、自動調査と対応機能によって作成された調査が表示されます。 Microsoft Defender ポータルのこの自動自己修復は、セキュリティ チームが特定のイベントに自動的に応答するのに役立ちます。 デバイスに適用されたアクション、アクションの状態を表示し、自動アクションを承認または拒否できます。 **[調査と対応] &gt; [アクションと申請] &gt; [アクション センター]** の [アクション センター] ページに移動します。

[Image: Microsoft Defender ポータルのアクション センターのスクリーンショット。]

[提出ポータル](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)で、ファイル、メールの添付ファイル、URL を Microsoft Defender に送信して分析を依頼できます。 また、提出の状態と分析の結果を表示することもできます。 [ **調査] & [応答] &gt; [アクション] & [申請] &gt; [申請] の下の [申請**] ページに移動します。

#### 脅威インテリジェンス

脅威 **インテリジェンス** ページでは、新たな脅威、新しい攻撃手法、一般的なマルウェア、脅威アクターとキャンペーンに関する情報を表示できます。 [脅威分析](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)ダッシュボードにアクセスして、最新の脅威インテリジェンスと分析情報を表示します。 アナリスト [レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics-analyst-reports)を使用して、特定の脅威から保護する方法を読み取り、理解することもできます。

[脅威インテリジェンス] &gt; [脅威分析] の下にある **[脅威分析**] ページに移動します。

#### デバイス一覧

[**資産&gt;デバイス**] ページには、アラートが生成されたorganization内のすべてのデバイスが一覧表示される[デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)が含まれています。 IP アドレス、重要度レベル、デバイス カテゴリ、デバイスの種類など、デバイスの詳細を表示できます。

[Image: Microsoft Defender ポータルの [デバイス インベントリ] ページのスクリーンショット。]

#### 脆弱性管理とエンドポイント構成管理のMicrosoft Defender

[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) ダッシュボードは、[**エンドポイント] &gt; [脆弱性管理]** にあります。 Defender for Vulnerability Management は、ネットワーク内の脆弱性の検出、優先順位付け、修復に役立ちます。 [前提条件とアクセス許可の詳細と](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-prerequisites)、デバイスを[Defender 脆弱性の管理にオンボードする](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/mdvm-onboard-devices)方法について説明します。

デバイス構成ダッシュボードは、[ **エンドポイント] &gt; [構成管理] &gt; [ダッシュボード] にあります**。 デバイスのセキュリティ、Microsoft IntuneとMicrosoft Defender for Endpointによるオンボード、Web 保護範囲、攻撃面管理をひと目で確認できます。

セキュリティ管理者は、[エンドポイント] &gt; [構成管理] &gt; [エンドポイント セキュリティ ポリシー] の下の**organization内のデバイスにエンドポイント セキュリティ ポリシーを**展開できます。 [エンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)の詳細を確認してください。

#### レポート

[ **レポート]** ページでは、デバイスの正常性、脆弱なデバイス、毎月のセキュリティの概要、Web 保護、ファイアウォール、デバイス制御、攻撃面の削減ルールのレポートを表示できます。

[Image: Microsoft Defender ポータルのエンドポイント関連レポートが強調表示されている [レポート] ページのスクリーンショット。]

#### 全般設定

##### デバイス検出

[ **設定] &gt; [デバイス検出]** ページでは、検出方法、除外、Enterprise IOT の有効化 (アクセスに依存) などのデバイス検出設定を構成し、認証されたスキャン スケジュールを構成できます。 詳細については、「 [デバイスの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)」を参照してください。

[Image: Microsoft Defender ポータルの [デバイス検出] ページのスクリーンショット。]

##### エンドポイント設定

**[設定] &gt; [エンドポイント]** ページに移動して、[高度な機能](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)、電子メール通知、アクセス許可など、Microsoft Defender for Endpointの設定を構成します。

[Image: エンドポイント設定が強調表示されているMicrosoft Defender ポータルの [設定] ページのスクリーンショット。]

##### メール通知

特定のデバイス、アラートの重大度、脆弱性のルールを作成して、特定のユーザーまたはグループに電子メール通知を送信できます。 詳細については、次の情報を参照してください。

- [アラートの電子メール通知を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/configure-email-notifications)
- [脆弱性の電子メール通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-vulnerability-email-notifications)

##### アクセス許可と役割

エンドポイントのロール、アクセス許可、デバイス グループを管理するには、 の下にある &gt; に移動します。 [ロール *] でロール* を作成および定義し、アクセス許可を割り当て、[ *デバイス グループ*] でデバイスをグループに作成および整理できます。

または、ページの&gt;に移動できます。

##### API と MSSP

Microsoft Defender XDRアラートAPIは、顧客がすべてのDefender製品間でアラートを一つの統合で操作できるようにする公式APIです。 詳細については、「[MDE SIEM API から Microsoft Defender XDR アラート API に移行する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。

マネージド セキュリティ サービス プロバイダー (MSSP) がアラートの受信にアクセスすることを承認するには、MSSP のアプリケーション ID とテナント ID を指定する必要があります。 詳細については、「 [MSSP 統合](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-mssp-support#mssp-integration)」を参照してください。

##### ルール

インジケーターの管理、Web コンテンツのフィルター処理、自動化アップロードと自動化フォルダーの除外の管理などのルールとポリシーを作成できます。 これらのルールを作成するには、の下にある&gt;に移動します。 これらのルールの管理の詳細については、次のリンクを参照してください。

- [インジケーターの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-manage)
- [自動化のアップロードを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-automation-file-uploads)
- [自動化フォルダーの除外を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-folder-exclusions-configure)
- [Web コンテンツをフィルター処理する](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)

##### セキュリティ設定の管理

**[設定] &gt; [エンドポイント] &gt; [構成管理] &gt; [適用] スコープ**で、Microsoft Defender for EndpointによってMicrosoft Intuneセキュリティ設定を適用できます。 詳細については、「[Microsoft Intuneを使用してウイルス対策Microsoft Defender構成および管理](https://learn.microsoft.com/ja-jp/defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus)する」を参照してください。

##### デバイス管理

デバイスをオンボードまたはオフボードし、[ **設定] &gt; [エンドポイント] &gt; [デバイス管理]** ページでデバイス検出テストを実行できます。 デバイス[のオンボード手順](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)については、「Microsoft Defender for Endpointへのオンボード」を参照してください。 オフボード デバイスについては、「 [オフボード デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)」を参照してください。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-365-security-center-mdo"} -->
## Microsoft Defender ポータルでのOffice 365のMicrosoft Defender - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-mdo
- Service: defender-xdr
- Article date: 2024-09-11
- Summary: Microsoft Defender ポータルでのOffice 365のMicrosoft Defenderのしくみについて説明します。

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)
- [Microsoft Defender for Office 365 プラン 1 およびプラン 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)

この記事では、https://security.microsoft.comのMicrosoft Defender ポータルでのOffice 365エクスペリエンスのMicrosoft Defenderについて説明します。 以前は、Defender for Office 365のお客様は、https://protection.office.comでOffice 365 セキュリティ & コンプライアンス センターを使用しましたが、そのポータルへのアクセスは 2022 年に終了しました。

Defender ポータルは、既存の Microsoft 365 セキュリティ ポータルのセキュリティ機能を組み合わせています。 この改善されたポータルは、セキュリティ チームが脅威からorganizationをより効果的かつ効率的に保護するのに役立ちます。

Microsoft Defenderの利点についての詳細は、「[Defenderの概要](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)」をご覧ください。

コンプライアンス関連の項目をお探しの場合は、「 [Microsoft Purview ポータル](https://learn.microsoft.com/ja-jp/purview/purview-compliance-portal)」を参照してください。

### 機能

統合Defender XDRソリューションを使用すると、脅威シグナルをつなぎ合わせ、脅威の完全な範囲と、それが現在organizationにどのような影響を与えているかを判断できます。

[Image: Microsoft 365 Defender ポータルの左側のナビゲーション ウィンドウのスクリーンショット。]

Defender for Office 365は、メール メッセージ、リンク (URL)、コラボレーション ツールによってもたらされる悪意のある脅威からorganizationを保護します。 ほとんどの Defender for Office 365固有の機能は、「**Email & コラボレーション**」セクションで説明されているように、Email & コラボレーション ノードで使用できます。

[Image: Defender ポータルで展開されたEmail &コラボレーション ノードを示すスクリーンショット。]

ヒント

- Defender for Office 365には、すべてのクラウド メールボックスの組み込みのセキュリティ機能が含まれています。 詳細については、「 [すべてのクラウド メールボックスの組み込みのセキュリティ機能」を](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)参照してください。
- Defender ポータルに表示される内容または表示されない内容は、サブスクリプションによって異なります (たとえば、Microsoft 365 E5とアドオンまたはスタンドアロン Defender for Office 365 Plan 2 サブスクリプション)。

    Defender for Office 365 プラン 1 とプラン 2 の違いの詳細については、「[Defender for Office 365 Plan 1 と Plan 2 のチート シート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)」を参照してください。

#### ホーム

Defender ポータルの **[ホーム** ] ページには、Microsoft 365 環境のセキュリティ状態に関する重要な概要情報 (カード) が表示されます。

- **ガイド付きツアー**を使用して、以下のクイック ツアーを行います。
    - メールと共同作業
    - 攻撃シミュレーション トレーニング (Defender for Office 365 Plan 2 のみ)
- Microsoft Defender XDRブログに移動するには、**What's New** を使用[します](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/bg-p/MicrosoftThreatProtectionBlog)。
- **Community** を使用して[、セキュリティ、コンプライアンス、ID の各コミュニティにアクセスします](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/ct-p/MicrosoftSecurityandCompliance)。
- **カードの追加**を使用して、ページ上の情報をカスタマイズします。

#### 調査 & 対応

次のサブセクションでは、Defender ポータルの **[調査 & 応答** ] ノードで使用できる機能について説明します。

[Image: Defender ポータルで展開された [調査] & 応答ノードを示すスクリーンショット。]

##### インシデントとアラート

メール、デバイス、ID 全体でインシデントと通知の管理を 1 か所で行います。 現在、警告が [調査] ノードの下に表示されており、攻撃のより広範なビューを提供しています。 警告ページには、攻撃シグナルを組み合わせて詳細なストーリーを構築することで、アラートの完全なコンテキストが提供されます。 以前は、アラートはさまざまなワークロードに特有のものでした。 新しく統合されたエクスペリエンスにより、さまざまなワークロード全体で一貫した警告が表示されます。 トリアージ、調査、効果的なアクションをすばやく実行できます。 詳細については、次の記事を参照してください。

- [Microsoft Defender ポータルでのインシデント対応](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)
- [Microsoft Defender XDR内のアラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue-endpoint-detection-response)

ヒント

**メールとコラボレーションのアラート** (https://security.microsoft.com/viewalertsv2) は、Defender for Office 365 Plan 1 でのみ利用できます。

##### 狩猟

[高度なハンティング クエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使用して、エンドポイント、Microsoft 365 メールボックスなどの脅威、マルウェア、および悪意のあるアクティビティを事前に検索します。 これらの強力なクエリを使用して、既知および潜在的な脅威の脅威インジケーターとエンティティを見つけて確認できます。

高度なハンティング クエリから [カスタム検出ルール](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/custom-detection-rules) を構築して、侵害アクティビティやデバイスの構成ミスを示す可能性のあるイベントを事前に監視できます。

#### 申請とアクション

**アクション センター** には、自動調査と対応機能によって作成された調査が表示されます。 Defender ポータルのこの自動自己修復機能は、セキュリティ チームが特定のイベントに自動的に応答するのに役立ちます。

詳細については、「 [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

管理者は、[ **申請] ページを** 使用して、分析のために電子メール メッセージ、電子メールの添付ファイル、URL を Microsoft に送信できます。 Outlook のユーザーによる **迷惑メール**、 **迷惑メールではない**、または \*\*フィッシングとして報告されたメッセージは、Microsoft にレビューまたは再送信することもできます。

詳細については、「[管理申請](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)」を参照してください。

#### Defender for Office 365 Plan 2 における脅威インテリジェンス

次のサブセクションでは、Defender for Office 365 Plan 2 の組織の Defender ポータルの **[脅威インテリジェンス**] ノードで使用できる機能について説明します。

[Image: Defender ポータルで展開された脅威インテリジェンス ノードを示すスクリーンショット。]

##### 脅威の分析

専門家の Microsoft セキュリティ調査員から脅威インテリジェンスを取得します。 脅威の分析は、新たな脅威に直面している場合に、セキュリティ チームの効率を向上するのに役立ちます。 脅威の分析には以下が含まれます。

- Microsoft Defender for Office 365 におけるメール関連の検出と緩和策。
- 脅威に関連するインシデントが表示されます。
- レポート内のアクション可能な情報をすばやく認識して使用するための強化されたエクスペリエンス。

脅威分析には、Defender ポータルの左側のナビゲーション ウィンドウから、またはorganizationの上位の脅威を示す専用のダッシュボード カードからアクセスできます。

詳細は「[Microsoft Defenderの脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)」をご覧ください。

#### メールと共同作業

**Email & コラボレーション** ノードには、Defender for Office 365に固有の機能が含まれています。

- **調査**: Defender for Office 365 Plan 2 のみ。 詳細については、「 [自動調査と応答 (AIR)」](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)を参照してください。
- **エクスプローラー (脅威エクスプローラー)**: Defender for Office 365 Plan 2 でのみ利用可能です。 Defender for Office 365 プラン 1 には、代わりに**リアルタイム検出があります**。 詳細については、「[脅威のエクスプローラーとリアルタイム検出について](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。
- の https://security.microsoft.com/threatreviewには、次の機能があります。
    - [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center): Defender for Office 365 Plan 2 のみ。
    - **隔離**対象の[ユーザー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-end-user)と[管理者](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files)
    - **制限付きエンティティ**: [制限付きユーザー](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-restore-restricted-users) と [制限付きコネクタが含まれます](https://learn.microsoft.com/ja-jp/defender-office-365/connectors-detect-respond-to-compromise)。
    - **マルウェアの傾向**
- [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns): Defender for Office 365 プラン 2 のみ。
- [脅威トラッカー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-trackers): Defender for Office 365 Plan 2 のみ。
- [Exchange メッセージ追跡](https://learn.microsoft.com/ja-jp/defender-office-365/message-trace-defender-portal)
- [攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started): Defender for Office 365 Plan 2 のみ。
- の https://security.microsoft.com/securitypoliciesandrulesには、次の機能が含まれています。
    - **脅威ポリシー**:
        - **[テンプレート ポリシー**] セクション:
            - [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)
            - [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)
        - **[ポリシー]**セクション:
            - [フィッシング詐欺対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about)
            - **スパム対策**: [受信スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about#anti-spam-policies)、 [送信スパム対策](https://learn.microsoft.com/ja-jp/defender-office-365/outbound-spam-policies-configure)、 [接続フィルタリングが](https://learn.microsoft.com/ja-jp/defender-office-365/connection-filter-policies-configure)含まれます。
            - [マルウェア対策](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about#anti-malware-policies)
            - [添付ファイル保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)
            - [リンク保護](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)
        - **[ルール**] セクション:
            - [テナントの許可/禁止リスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)
            - **Email認証設定**: [信頼できる ARC シーラー](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-arc-configure)と [DKIM](https://learn.microsoft.com/ja-jp/defender-office-365/email-authentication-dkim-configure) の設定。
            - [高度な配信](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure)
            - [強化されたフィルター処理](https://learn.microsoft.com/ja-jp/Exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)
            - [検疫ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies)
    - [通知ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)

[Image: Email &コラボレーションに焦点を当てた Defender ポータルの左側のナビゲーション ウィンドウを示すスクリーンショット。]

ヒント

Defender for Office 365 プラン 1 とプラン 2 の違いの詳細については、「[Defender for Office 365 Plan 1 と Plan 2 のチート シート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)」を参照してください。

Defender ポータルの左側のナビゲーション ウィンドウから直接アクセスすることはできませんが、Defender for **Office 365のEmail エンティティ ページ**では、電子メール情報を*統合*して*一元化*して、管理者とセキュリティ運用 (SecOps) チームが電子メールの脅威をすばやく理解して対処できるようにします。 詳細については、「[Email エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)」を参照してください。

#### SOC の最適化

詳細については、「 [推奨事項の SOC 最適化リファレンス」を参照](https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-reference)してください。

#### レポート

Defender for Office 365 レポートは、[**レポート]** ページの [https://security.microsoft.com/securityreports&gt;**Email &コラボレーション**] セクション&gt;**Email &コラボレーション レポート**で使用できます。

詳細については、次の記事を参照してください。

- [Email セキュリティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)
- [Defender for Office 365 レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365)

#### ラーニング ハブ

[Microsoft Defenderの学習パス](https://learn.microsoft.com/ja-jp/training/defender/)にリダイレクトされます。

#### 試験

対象となる Defender セキュリティ製品と Microsoft Purview コンプライアンス製品の試用版を開始します。

Defender for Office 365 プラン 1 を持つ組織は、Defender for Office 365 Plan 2 の試用版を開始できます。 詳細については、「[試用版ユーザー ガイド: Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/trial-user-guide-defender-for-office-365)」を参照してください。

#### システム

次のサブセクションでは、Defender ポータルの **[システム** ] ノードで使用できる機能について説明します。

[Image: Defender ポータルで展開された [システム] ノードを示すスクリーンショット。]

##### 監査

[監査ログ検索](https://learn.microsoft.com/en-us/purview/audit-search) と [監査ログ保持ポリシー](https://learn.microsoft.com/ja-jp/purview/audit-log-retention-policies)。

##### アクセス許可

- [Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)
- **Microsoft Entra ID**。 表示されるロールに関する情報は表示できますが、ここではロール メンバーシップを管理できません。 各ロールの詳細ポップアップには、**ロールにユーザー**を追加できるMicrosoft Entraの [ユーザー] ページへのリンクが含まれています。
- [メールとコラボレーションのロール](https://learn.microsoft.com/ja-jp/defender-office-365/scc-permissions)

##### 健康

- **サービス正常性**: 会社のサブスクリプションに含まれている Microsoft 365 サービスの正常性状態を表示します。
- **メッセージ センター**: Microsoft 365 管理センターの [Microsoft 365 メッセージ センター](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)。

##### 設定

**Email &コラボレーション**には、次の Defender for Office 365機能が含まれています。

- [ユーザーから報告された設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)
- [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)
- [重要アカウントの保護](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection) (Defender for Office 365 Plan 2 のみ)
- [Microsoft Teams の保護](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about#configure-zap-for-teams-protection-in-defender-for-office-365-plan-2) (Defender for Office 365 Plan 2 のみ)

### 関連情報

- [アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)
- [メールと共同作業の通知](https://learn.microsoft.com/ja-jp/Microsoft-365/compliance/alert-policies#default-alert-policies)
- [カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)
- [フィッシング攻撃のシミュレーションを作成](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)して[従業員をトレーニングするためのペイロードを作成する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads)

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-secure-score"} -->
## Microsoft セキュア スコア - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score
- Service: defender-xdr
- Article date: 2026-03-07
- Summary: Microsoft Defender ポータルでの Microsoft セキュア スコア、セキュリティ体制の改善方法、およびセキュリティ管理者が期待できる内容について説明します。

Microsoft セキュア スコア は、組織のセキュリティ体制を測定する指標であり、スコアが高いほど、推奨される対策がより多く実施されていることを示します。 これは、Microsoft Defender ポータルの [Microsoft セキュア スコア](https://security.microsoft.com/securescore) で確認できます。

セキュリティ スコアの推奨事項を実行することにより、組織を脅威から保護できます。 組織は、Microsoft Defender ポータルの一元化されたダッシュボードから、Microsoft 365 の ID、アプリ、デバイスのセキュリティを監視および操作できます。

セキュア スコアは、次のような方法で組織の役に立ちます。

- 組織のセキュリティ体制の現在の状態について報告します。
- 検出可能性、可視性、ガイダンス、制御機能を提供して、セキュリティ体制を改善します。
- ベンチマークと比較し、主要業績評価指標 (KPI) を確立します。

セキュア スコアの概要については、このビデオをご覧ください。

指標と傾向の堅牢な視覚化、他の Microsoft 製品との統合、類似組織とのスコア比較などを、組織で利用することができます。 スコアは、Microsoft 以外のソリューションが推奨されるアクションに対処した場合にも反映されます。

[Image: Microsoft Defender ポータルの Microsoft セキュア スコア ホームページを示すスクリーンショット]

### メカニズム

次のアクションのポイントを取得します。

- 推奨されるセキュリティ機能の構成
- セキュリティ関連のタスクの実行
- Microsoft 以外のアプリケーションまたはソフトウェア、または代替の軽減策を使用して推奨されるアクションに対処する

推奨されるアクションの中には、完全に完了した時点でのみポイントが与えられます。 一部のデバイスまたはユーザーのタスクが完了すると、一部のアクションによって部分的なポイントが発生します。 推奨されるアクションの 1 つを適用できない場合、または実行したくない場合は、リスクを受け入れるか、残りのリスクを受け入れることを選択できます。

サポートされている Microsoft 製品のいずれかのライセンスをお持ちの場合は、それらの製品に関する推奨事項が表示されます。 ライセンス エディション、サブスクリプション、プランに関係なく、製品に関して考えられる推奨事項の完全なセットが表示されます。 これにより、セキュリティのベスト プラクティスを理解し、スコアを向上させることができます。 セキュリティ スコアで表される絶対的なセキュリティ体制は、organizationが特定の製品に対して所有しているライセンスに関係なく同じままです。 セキュリティは使いやすさとバランスが取れている必要があり、すべての推奨事項がご使用の環境に適しているわけではないことを覚えておいてください。

スコアはリアルタイムで更新され、視覚化と推奨されるアクション ページに表示される情報が反映されます。 またセキュア スコアは毎日同期を行い、各アクションで達成されたポイントに関するシステム データを受信します。

注:

Microsoft TeamsおよびMicrosoft Entra関連する推奨事項の場合、構成状態で変更が発生すると推奨事項の状態が更新されます。 さらに、推奨事項の状態は、それぞれ月に 1 回または週に 1 回更新されます。

#### 推奨されるアクションのスコア付け方法

推奨される各アクションは 10 ポイント以下の価値があり、そのほとんどはバイナリ形式でスコア付けされます。 新しいポリシーの作成や特定の設定の有効化など、推奨されるアクションを実装すると、ポイントの 100% が得られます。 その他の推奨されるアクションの場合、ポイントは構成全体に対する割合として指定されます。

たとえば、推奨されるアクションでは、多要素認証を使用してすべてのユーザーを保護することで 10 ポイントを取得するとします。 保護されているユーザーの総数は 100 人のうち 50 人だけなので、5 ポイントの部分スコア (50 個の保護されたポイント/ 100 個の合計 \* 10 個の最大 pts = 5 pts) が得られます。

#### Microsoft セキュア スコア の使用を開始する

- [現在のスコアを確認する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions#check-your-current-score)
- [推奨されるアクションを表示し、アクション プランを決定する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions#take-action-to-improve-your-score)
- [調査または実装する作業フローを開始する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions#view-recommended-action-details)
- [スコアを自分のような組織と比較する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-history-metrics-trends#compare-your-score-to-organizations-like-yours)

#### セキュア スコアに含まれる製品

現在、次の製品に関する推奨事項があります。

- アプリ ガバナンス
- Microsoft Entra ID
- Citrix ShareFile
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Identity
- Office のMicrosoft Defender
- DocuSign
- エクスチェンジ・オンライン
- GitHub
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Purview 情報保護
- Microsoft Teams
- Okta
- Salesforce
- ServiceNow
- SharePoint オンライン
- ズーム

その他のセキュリティ製品の推奨事項は近日リリース予定です。 推奨事項は、各製品に関連付けられているすべての攻撃対象領域をカバーしているわけではありませんが、適切なベースラインです。 推奨されるアクションを、Microsoft 以外のソリューションまたは代替の軽減策の対象としてマークすることもできます。

#### セキュリティの既定値

Microsoft セキュア スコア には、一般的な攻撃に対する事前構成済みのセキュリティ設定を使用してorganizationを保護しやすくするために、Microsoft Entra IDのセキュリティ[の既定値](https://learn.microsoft.com/ja-jp/entra/fundamentals/security-defaults)をサポートするための推奨されるアクションが更新されました。

セキュリティの既定値をオンにすると、次の推奨されるアクションの完全なポイントが付与されます。

- すべてのユーザーがセキュリティで保護されたアクセス (9 ポイント) の多要素認証を完了できることを確認する
- 管理ロールに MFA を要求する (10 ポイント)
- レガシ認証をブロックするポリシーを有効にする (7 つのポイント)

重要

セキュリティの既定値には、サインイン リスク ポリシーと同様のセキュリティを提供するセキュリティ機能と、ユーザー リスク ポリシーの推奨アクションが含まれます。 セキュリティの既定値に加えてこれらのポリシーを設定する代わりに、状態を `Resolved through alternative mitigation`に更新することをお勧めします。

### Secure Score のアクセス許可

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。

#### Microsoft Defender Unified role based access control(RBAC)で権限管理

[Microsoft Defender Unified Role-based Access Control(RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)では、Secure Scoreに特定の権限を持つカスタムロールを作成できます。 これらの権限はDefender Unified RBAC権限モデルの**セキュリティ・ポスチャー**カテゴリにあり、読み取り専用アクセスでは**Exposure Management(read**)、Secure Score推奨を管理するユーザー向けには**Exposure Management(管理**)と呼ばれています。

ユーザーがSecure Scoreデータにアクセスするためには、**Microsoft Security Exposure Management**のデータソースにDefender Unified RBACのカスタムロールが割り当てられます。

Microsoft Defender Unified RBACを使ってSecure Score権限を管理する方法を始めるには、[Microsoft Defender Unified Role-based Access Control(RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)をご覧ください。

注:

Defender Unified RBACはSecure Scoreアクセスのために自動的に有効です。 いずれかのアクセス許可を持つカスタム ロールが作成されると、割り当てられたユーザーに即座に影響します。 アクティブ化する必要はありません。

現在、モデルはMicrosoft Defender ポータルでのみサポートされています。 GraphAPI (内部ダッシュボードや Defender for Identity Secure Score など) を使用する場合は、引き続きMicrosoft Entraロールを使用する必要があります。 GraphAPI のサポートは後日対応予定です。

#### Microsoft Entra グローバル ロールのアクセス許可

Microsoft Entraグローバル ロール (セキュリティ管理者など) は、引き続きセキュリティ スコアにアクセスするために使用できます。 サポートされているMicrosoft Entraグローバルロールを持つが、Microsoft Defender Unified RBACでカスタムロールに割り当てられていないユーザーは、以下のようにSecure Scoreデータを閲覧(および許可される範囲で管理)できます。

次のロールは、読み取りおよび書き込みアクセス権を持ち、変更を加え、Secure Score と直接対話し、他のユーザーに読み取り専用アクセスを割り当てることができます。

- セキュリティ管理者以上
- Exchange 管理者
- SharePoint 管理者

次のロールには読み取り専用アクセス権があり、推奨されるアクションの状態やメモの編集、スコア ゾーンの編集、カスタム比較の編集はできません。

- ヘルプデスク管理者
- ユーザー管理者
- サービス サポート管理者
- セキュリティ リーダー
- セキュリティ オペレーター
- グローバルリーダー

注:

最小特権アクセスの原則に従う場合（ユーザーやグループには、その職務の遂行に必要なアクセス許可のみを付与するという原則）、Microsoft では、Secure Score のアクセス許可を持つカスタム ロールが割り当てられているユーザーまたはセキュリティ グループから、既存の特権レベルの高い Microsoft Entra グローバル ロールを削除することを推奨しています。 これにより、カスタムのMicrosoft Defender Unified RBACロールが有効に機能します。

### リスク認識

Microsoft セキュア スコアは、システム構成、ユーザーの行動、その他セキュリティ関連の測定に基づいて、セキュリティ体制の概要を数値的に表したものです。 これは、システムまたはデータが侵害される可能性を絶対的に測定することではありません。 代わりに、Microsoft 環境でセキュリティ制御を使用している範囲を表します。これは、侵害のリスクを相殺するのに役立ちます。 オンライン サービスはセキュリティ侵害から免除されません。セキュリティ スコアは、セキュリティ侵害に対する保証として解釈しないでください。

### ご意見をお聞かせください。

問題がある場合は、[Defender XDR コミュニティ](https://techcommunity.microsoft.com/category/microsoft-defender-xdr/discussions/microsoftthreatprotection)に投稿して、お知らせください。

### 関連リソース

- [セキュリティ体制を評価し、推奨事項を確認する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions)
- [Microsoft セキュア スコア の履歴を追跡し、目標を達成する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-history-metrics-trends)
- [今後の予定](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- [新機能](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-whats-new)

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-secure-score-history-metrics-trends"} -->
## Microsoft セキュア スコア の履歴を追跡し、目標を達成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-history-metrics-trends
- Service: defender-xdr
- Article date: 2025-04-28
- Summary: Microsoft セキュア スコア に影響を与えたアクティビティに関する分析情報を取得します。 傾向を発見し、目標を設定します。

[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) は、organizationのセキュリティ体制の測定値であり、より多くの数値で推奨されるアクションが実行されることを示します。 https://security.microsoft.com/securescoreのにあります。

### スコアに影響を与えたアクティビティに関する分析情報を得る

**履歴** タブで、組織のスコアの時間の経過に伴うグラフを表示できます。

グラフの下には、選択した時間範囲内に実行されたすべてのアクションとその属性 (得られたポイント、カテゴリなど) が一覧表示されます。 日付範囲をカスタマイズし、カテゴリ別にフィルター処理できます。

[Image: Microsoft Defender ポータルのアクティビティ履歴を説明するページの例]

アクティビティに関連付けられている推奨アクションを選択すると、推奨されるアクションのポップアップ全体が表示されます。

その特定の推奨アクションのすべての履歴を表示するには、ポップアップの [履歴] リンクを選択します。

[Image: Microsoft Defender ポータルでの推奨されるアクションに関する [履歴] ウィンドウ]

### 傾向を発見し、目標を設定する

[ **メトリック & 傾向** ] タブには、傾向をより可視化し、目標を設定するためのグラフとグラフがいくつかあります。 視覚化のページ全体の日付範囲を設定できます。 視覚化には次のものが含まれます。

- **セキュア スコア ゾーン** - 組織の目標と、良好、許容範囲、低いスコア範囲の定義に合わせてカスタマイズされます。
- **比較の推移** - 組織の Secure Score が、時間の経過とともに他の組織と比べてどのように推移しているか。 このビューには、類似のシート数を持つ組織のスコア平均を表す行と、設定できるカスタム比較ビューを含めることができます。
- **スコアの変更** - 達成されたポイントの数、後退したポイント、および指定した日付範囲内のスコアの変更。
- **回帰傾向** - 構成、ユーザー、またはデバイスの変更により後退したポイントのタイムライン。
- **リスク受け入れ傾向** - "リスク受け入れ済み" としてマークされた推奨アクションのタイムライン。

#### スコアを自分のような組織と比較する

スコアが自分と似た組織とどのように比較されるかを確認するには、2 つの場所があります。

##### 比較棒グラフ

比較棒グラフは、**概要**タブに表示されます。グラフにカーソルを合わせると、スコアとスコア向上の機会を確認できます。

[Image: Microsoft Defender ポータルでの同様のorganizationのスコアの棒グラフの例]

比較データは匿名化されているため、他のどのテナントが混在しているかは正確にはわかりません。

[Image: 類似したorganizationのスコアの棒グラフ。]

##### 比較傾向

[**メトリック & 傾向**] タブで、organizationのセキュア スコアが時間の経過と同時に他のユーザーとどのように比較されているかを確認します。

[Image: Microsoft Defender ポータルでの時間の経過に伴う類似organizationのスコアの線グラフの例]

### ご意見をお聞かせください。

問題がある場合は、[Defender XDR コミュニティ](https://techcommunity.microsoft.com/category/microsoft-defender-xdr/discussions/microsoftthreatprotection)に投稿して、お知らせください。 コミュニティを監視しているので、問題に対応します。

### 関連リソース

- [Microsoft セキュア スコア の概要](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)
- [セキュリティ態勢を評価する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions)
- [今後の予定](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- [新機能](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-whats-new)

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-secure-score-improvement-actions"} -->
## Microsoft セキュア スコア を使用してセキュリティ体制を評価する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions
- Service: defender-xdr
- Article date: 2025-04-28
- Summary: Microsoft Defender ポータルで Microsoft セキュア スコア を向上させるためのアクションを実行する方法について説明します。

Microsoft セキュア スコア は、組織のセキュリティ体制を測定する指標であり、スコアが高いほど、推奨される対策がより多く実施されていることを示します。

Microsoft セキュリティ スコアを見つけるには:

1. [Defender ポータル](https://security.microsoft.com)にサインインしていることを確認します。
2. https://security.microsoft.com/securescoreに移動します。

[Image: Microsoft Defender ポータルの Secure Score ホームページ]

必要な情報をより迅速に見つけられるように、Microsoft 推奨アクションはグループにまとめられています。

- ID (Microsoft Entra アカウント & ロール)
- デバイス ([Microsoft セキュア スコア for Devices](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/tvm-microsoft-secure-score-devices) として知られる Microsoft Defender for Endpoint)
- アプリ (Office 365やMicrosoft Defender for Cloud Appsを含むメールアプリとクラウド アプリ)
- データ (Microsoft Information Protection を通じて)

Microsoft セキュア スコア の概要ページで、これらのグループ間でのポイントの分割方法と使用可能なポイントを確認します。 また、スコアの合計、ベンチマーク比較を使用したセキュリティ スコアの履歴傾向、スコアを向上させるために実行できる推奨される優先順位付けされたアクションのすべて表示を取得することもできます。

### 現在のスコアを確認する

[(Microsoft セキュリティ スコア] ページ)[https://security.microsoft.com/securescore]で、[ **セキュリティ スコア**] というタイルを探します。 スコアはパーセンテージで表示され、可能な合計ポイントのうち達成したポイントの数が表示されます。

さらに、スコアの横にある **[含める** ] ボタンを選択すると、スコアのさまざまなビューを選択できます。 これらの異なるスコア ビューは、スコア タイルとポイント内訳グラフのグラフに表示されます。

以下は、総合スコアの表示に追加できるスコアで、総合スコアをより詳しく把握するのに役立ちます。

- **計画されたスコア: 計画**されたアクションが完了したときに投影されたスコアを表示する
- **現在のライセンス スコア**: 現在の Microsoft ライセンスで達成できるスコアを表示する
- **達成可能なスコア**: Microsoft ライセンスと現在のリスク受け入れで達成できるスコアを表示する

可能なすべてのスコア ビューを含めた場合、このビューは次のようになります。

[Image: Microsoft Defender ポータルで計画されたスコア、現在のライセンス スコア、達成可能なスコアを含むセキュリティ スコア]

### スコアを上げるための対策

Microsoft セキュリティ スコアを向上させるために推奨されるアクションにアクセスするには、次の手順を実行します。

1. [Defender ポータル](https://security.microsoft.com)にサインインしていることを確認します。
2. https://security.microsoft.com/securescoreに移動します。
3. [ **推奨されるアクション** ] タブを選択します。

[Image: Microsoft セキュア スコア ページの [推奨されるアクション] タブを示すスクリーンショット。]

[ **推奨されるアクション** ] タブには、考えられる攻撃対象領域に対処するセキュリティに関する推奨事項が一覧表示されます。 また、それらのステータス（要対応、対応予定、リスク受容済み、第三者を通じて解決、代替の緩和策によって解決、完了）も含まれます。 推奨されるすべてのアクションを検索、フィルター処理、グループ化できます。

順位付けは、達成するために残されたポイントの数、実装の難しさ、ユーザーへの影響、複雑さに基づいています。 最もランクの高い推奨アクションには、難易度、ユーザーへの影響、複雑さの少ないポイントが多数残っています。 アクションを完了すると、変更がセキュリティ スコアに反映されるまでに 24 から 48 時間かかることがあります。 [推奨事項のスコア付け方法について説明します](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score#how-recommended-actions-are-scored)。

#### 推奨されるアクションの詳細を表示する

特定の推奨アクションを選択すると、ページ全体のポップアップが表示されます。

[Image: Microsoft Defender ポータルで推奨されるアクションのポップアップを示すスクリーンショット。]

この操作を完了するには、いくつかの選択肢があります。

- Microsoft Defender XDR**で [管理**] を選択して構成画面に移動し、変更を行います。 その後、フライアウトに表示されている、そのアクションに相当するポイントを獲得できます。 ポイントの更新には通常約 24 時間かかります。
- [ **共有]** を選択して、推奨されるアクションに直接リンクをコピーします。 メール、Microsoft Teams、Microsoft Plannerなど、リンクを共有するプラットフォームを選択することもできます。

**ノート**を追加して、進行状況やコメントするその他の内容を追跡します。 推奨されるアクションに独自の **タグ** を追加する場合は、それらのタグでフィルター処理できます。

#### 推奨されるアクションの状態を選択する

推奨されるアクションに固有の状態を選択し、メモを記録します。

- **対処する** - 推奨されるアクションが必要であることを認識し、将来のある時点で対処する予定です。 この状態は、部分的に検出されたが完全には完了していないアクションにも適用されます。
- **計画済み** - 推奨されるアクションを完了するための具体的な計画があります。
- **受け入れられるリスク** - セキュリティは常に使いやすさとバランスを取る必要があり、すべての推奨事項が環境に適しているわけではありません。 その場合は、リスクまたは残りのリスクを受け入れ、推奨されるアクションを適用しないことを選択できます。 この状態のポイントは与えられません。 このアクションは履歴で表示したり、いつでも元に戻したりできます。
- **サード パーティを通じて解決** され、 **代替の軽減策を通じて解決された** - 推奨されるアクションは、既にサード パーティのアプリケーションまたはソフトウェア、または内部ツールによって対処されています。 アクションが価値のあるポイントを得るので、スコアは全体的なセキュリティ体制をより適切に反映します。 サード パーティまたは内部ツールがコントロールをカバーしなくなった場合は、別の状態を選択できます。 推奨されるアクションがこれらの状態のいずれかとしてマークされている場合、Microsoft は実装の完全性を把握できません。

##### デバイスに推奨されるアクションの状態

[デバイス] カテゴリでセキュリティ スコアの推奨アクションの状態を選択することはできません。代わりに、関連付けられている[Microsoft Defender 脆弱性の管理セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/tvm-security-recommendation)に指示され、アクションを実行します。

注:

Defender 脆弱性管理のセキュリティに関する推奨事項で "グローバル例外" を作成する場合は、Microsoft セキュア スコア 推奨アクションの状態が例外の正当な理由で更新されます。 Updatesは最大で 2 時間かかる場合があります。

Defender 脆弱性管理のセキュリティに関する推奨事項で "デバイス グループごとの例外" を作成する場合、セキュリティ スコアは更新されず、推奨されるアクションは "宛先" のままです。

##### 推奨されるアクションの完了

推奨されるアクションに対して可能なすべてのポイントが達成されると、推奨されるアクションの状態は "完了" になります。 完了した推奨アクションは Microsoft データを通じて確認され、状態を変更することはできません。

#### 情報を評価し、ユーザーへの影響を確認する

[ **ひとめで]** というセクションでは、カテゴリ、保護できる攻撃、および製品が表示されます。

**ユーザーへの影響** は、推奨されるアクションが実施され、 **影響を受けるユーザー** が影響を受けるユーザーである場合にユーザーに発生する影響です。

#### 推奨されるアクションを実装する

[ **実装]** セクションには、推奨されるアクションを完了するための前提条件、ステップ バイ ステップの次の手順、推奨されるアクションの現在の実装状態、その他のリンクが表示されます。

前提条件には、必要なライセンスや、推奨されるアクションに対処する前に完了するアクションが含まれます。 推奨される対応を完了できるだけの十分なライセンス数があること、およびそれらのライセンスが必要なユーザーに割り当てられていることを確認してください。

### ご意見をお聞かせください。

問題がある場合は、[Defender XDR コミュニティ](https://techcommunity.microsoft.com/category/microsoft-defender-xdr/discussions/microsoftthreatprotection)に投稿して、お知らせください。 コミュニティを監視しているので、問題に対応します。

### 関連リソース

- [Microsoft セキュア スコア の概要](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)
- [Microsoft セキュア スコア の履歴を追跡し、目標を達成する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-history-metrics-trends)
- [今後の予定](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- [新機能](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-whats-new)

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-secure-score-whats-new"} -->
## Microsoft セキュア スコア の新機能 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-whats-new
- Service: defender-xdr
- Article date: 2024-02-19
- Summary: Microsoft Defender ポータルでの Microsoft セキュア スコア の変更について説明します。

Microsoft セキュア スコア をセキュリティ体制をより適切に表すために、引き続き新機能と改善アクションを追加します。

改善アクションが多いほど、セキュリティ スコアが高くなります。 詳細については、「 [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)」を参照してください。

Microsoft セキュア スコア は、https://security.microsoft.com/securescoreの  にあります。

### 2024 年 2 月

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されます。

**Microsoft Defender for Identity:**

- 安全でない ADCS 証明書登録 IIS エンドポイントを編集する (ESC11)

### 2024 年 1 月

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されました。

**Microsoft Entra (AAD):**

- 管理者には "フィッシング耐性 MFA 強度" が必要であることを確認します。
- カスタム禁止パスワード リストが使用されていることを確認します。
- "Windows Azure Service Management API" が管理ロールに制限されていることを確認します。

**管理 センター:**

- "ユーザー所有のアプリとサービス" が制限されていることを確認します。

**Microsoft Forms:**

- Forms の内部フィッシング保護が有効になっていることを確認します。

**Microsoft共有ポイント:**

- SharePoint ゲストが所有していないアイテムを共有できないようにします。

#### Defender for Cloud Appsアプリの複数のインスタンスのサポート

Microsoft Defender for Cloud Appsでは、同じアプリの複数のインスタンス間でセキュリティ スコアの推奨事項がサポートされるようになりました。 たとえば、AWS のインスタンスが複数ある場合は、各インスタンスのセキュリティ スコアに関する推奨事項を個別に構成してフィルター処理できます。

詳細については、「 [SaaS セキュリティ体制管理 (SSPM) を有効にして管理する」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)を参照してください。

### 2023 年 12 月

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されました。

**Microsoft Entra (AAD):**

- "Microsoft Azure Management" が管理ロールに制限されていることを確認します。

**Microsoft Sway:**

- organization以外のユーザーと Sways を共有できないようにします。

**Microsoft Exchange Online:**

- Outlook アドインをインストールするユーザーが許可されていないことを確認します。

**Zendesk:**

- 2 要素認証 (2FA) を有効にして採用します。
- 管理者、エージェント、エンド ユーザーのパスワード変更に関する通知を送信します。
- IP 制限を有効にします。
- IP 制限をバイパスするように顧客をブロックします。
- Zendesk サポート モバイル アプリ (管理者とエージェント) を使用します。
- Zendesk 認証を有効にします。
- ユーザーのセッション タイムアウトを有効にします。
- アカウント引き受けをブロック
- 管理者がパスワードを設定することをブロックします。
- 自動墨消しを有効にする。

**Net ドキュメント:**

- netDocument でシングル サインオン (SSO) を採用します。

**Meta Workplace:**

- Workplace by Meta でシングル サインオン (SSO) を採用します。

**Dropbox：**

- Web ユーザーの Web セッション タイムアウトを有効にします。

**アトラシアン：**

- 多要素認証 (MFA) を有効にします。
- シングル サインオン (SSO) を有効にします。
- 強力なパスワード ポリシーを有効にします。
- Web ユーザーのセッション タイムアウトを有効にします。
- [パスワードの有効期限ポリシー] を有効にします。
- Atlassian モバイル アプリのセキュリティ - ポリシーの影響を受けるユーザー。
- Atlassian モバイル アプリのセキュリティ - アプリ データ保護。
- Atlassian モバイル アプリのセキュリティ - アプリ アクセス要件。

**Microsoft Defender for Identity: Active Directory Certificate Services (ADCS) に関する新たな推奨事項:**

- **証明書テンプレートで推奨されるアクション**:
    - [ユーザーが証明書テンプレートに基づいて任意のユーザーに有効な証明書を要求できないようにする (ESC1)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-prevent-users-request-certificate)
    - [特権 EKU (Any purpose EKU または No EKU) を使用して過度に制限された証明書テンプレートを編集する (ESC2)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-overly-permissive-template)
    - [正しく構成されていない登録エージェント証明書テンプレート (ESC3)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-misconfigured-enrollment-agent)
    - [正しく構成されていない証明書テンプレート ACL を編集する (ESC4)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-misconfigured-acl)
    - [正しく構成されていない証明書テンプレートの所有者を編集する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-misconfigured-owner)
- **証明機関で推奨されるアクション**:
    - [脆弱な証明機関の設定を編集する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-vulnerable-ca-setting)
    - [正しく構成されていない証明機関 ACL の編集 (ESC7)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-edit-misconfigured-ca-acl)
    - [RPC 証明書登録インターフェイスに暗号化を適用する (ESC8)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-enforce-encryption-rpc)

詳細については、「[Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。

### 2023 年 10 月:

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されました。

**Microsoft Entra (AAD):**

- 管理者には "フィッシング耐性 MFA 強度" が必要であることを確認します。
- カスタム禁止パスワード リストが使用されていることを確認します。

**Microsoft Sway:**

- organization以外のユーザーと Sways を共有できないようにします。

**アトラシアン：**

- 多要素認証 (MFA) を有効にします。
- シングル サインオン (SSO) を有効にします。
- 強力なパスワード ポリシーを有効にします。
- Web ユーザーのセッション タイムアウトを有効にします。
- [パスワードの有効期限ポリシー] を有効にします。
- Atlassian モバイル アプリのセキュリティ - ポリシーの影響を受けるユーザー。
- Atlassian モバイル アプリのセキュリティ - アプリ データ保護。
- Atlassian モバイル アプリのセキュリティ - アプリ アクセス要件。

### 2023 年 9 月:

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されました。

**Microsoft Information Protection:**

- Microsoft 365 監査ログ検索が有効になっていることを確認します。
- DLP ポリシーがMicrosoft Teamsに対して有効になっていることを確認します。

**Exchange Online:**

- すべての Exchange ドメインに対して SPF レコードが発行されていることを確認します。
- Exchange Onlineの先進認証が有効になっていることを確認します。
- エンドユーザー向けに MailTips が有効になっていることを確認してください。
- すべてのユーザーのメールボックス監査が有効になっていることを確認します。
- 他のストレージ プロバイダーがOutlook on the webで制限されていることを確認します。

**Microsoft Defender for Cloud Apps:**

- Microsoft Defender for Cloud Appsが有効になっていることを確認します。

**Office のMicrosoft Defender:**

- Exchange Onlineスパム ポリシーが管理者に通知するように設定されていることを確認します。
- すべての形式のメール転送がブロックまたは無効になっていることを確認します。
- Office アプリケーションの安全なリンクが有効になっていることを確認します。
- 安全な添付ファイル ポリシーが有効になっていることを確認します。
- フィッシング対策ポリシーが作成されていることを確認します。

### 2023 年 8 月

Microsoft セキュア スコア の改善アクションとして、次の推奨事項が追加されました。

**Microsoft Information Protection:**

- Microsoft 365 監査ログ検索が有効になっていることを確認します。

**Microsoft Exchange Online:**

- Exchange Onlineの先進認証が有効になっていることを確認します。
- Exchange Onlineスパム ポリシーが管理者に通知するように設定されていることを確認します。
- すべての形式のメール転送がブロックまたは無効になっていることを確認します。
- エンドユーザー向けに MailTips が有効になっていることを確認してください。
- すべてのユーザーのメールボックス監査が有効になっていることを確認します。
- 他のストレージ プロバイダーがOutlook on the webで制限されていることを確認します。

**Microsoft Entra ID:**

Office 365 コネクタで次の新しいMicrosoft Entra コントロールを表示するには、[アプリ コネクタの設定] ページでMicrosoft Defender for Cloud Appsを有効にする必要があります。

- オンプレミスの Active Directoryに対してパスワード保護が有効になっていることを確認します。
- "LinkedIn アカウント接続" が無効になっていることを確認します。

**Sharepoint：**

- Office アプリケーションの安全なリンクが有効になっていることを確認します。
- SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイルが有効になっていることを確認します。
- フィッシング対策ポリシーが作成されていることを確認します。

Office 365 コネクタで次の新しい SharePoint コントロールを表示するには、[アプリ コネクタの設定] ページでMicrosoft Defender for Cloud Appsを有効にする必要があります。

- SharePoint 外部共有がドメイン許可リスト/ブロックリストを通じて管理されていることを確認します。
- 非管理対象デバイスからのOneDrive for Business同期をブロックします。

#### Microsoft セキュア スコア と Microsoft Lighthouse 365 の統合

Microsoft 365 Lighthouseは、マネージド サービス プロバイダー (MSP) がビジネスを成長させ、1 つのポータルから大規模なサービスを顧客に提供するのに役立ちます。 Lighthouse を使用すると、構成の標準化、リスクの管理、人工知能 (AI) 主導の販売機会の特定、Microsoft 365 への投資の最大化に役立つ顧客とのエンゲージメントを実現できます。

Microsoft セキュア スコア をMicrosoft 365 Lighthouseに統合しました。 この統合により、すべてのマネージド テナントにわたるセキュリティ スコアの集計ビューと、個々のテナントのセキュリティ スコアの詳細が提供されます。 Secure Score へのアクセスは、Lighthouse ホームページの新しいカードから、または Lighthouse テナント ページでテナントを選択することで利用できます。

注:

Microsoft Lighthouse 365 との統合は、クラウド ソリューション プロバイダー (CSP) プログラムを使用して顧客テナントを管理する Microsoft パートナーが利用できます。

#### Microsoft セキュア スコア のアクセス許可とMicrosoft Defender統合ロールベースのアクセス制御 (RBAC) の統合がパブリック プレビューになりました

以前は、グローバル ロールMicrosoft Entraのみが Microsoft セキュア スコア にアクセスできました。 これで、Microsoft Defender XDR統合 RBAC モデルの一部として、アクセスを制御し、Microsoft セキュア スコア エクスペリエンスの詳細なアクセス許可を付与できます。

ロールの作成時に [ **セキュリティ体制** のアクセス許可] グループを選択することで、新しいアクセス許可を追加し、ユーザーがアクセスできるデータ ソースを選択できます。 詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」を参照してください。 ユーザーには、アクセス許可を持つデータ ソースのセキュア スコア データが表示されます。

新しいデータ ソース **Secure Score – Additional data source** も利用できます。 このデータ ソースに対するアクセス許可を持つユーザーは、セキュリティ スコア ダッシュボード内の追加データにアクセスできます。 その他のデータ ソースの詳細については、「 [Secure Score に含まれる製品](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score#products-included-in-secure-score)」を参照してください。

### 2023 年 7 月

Microsoft セキュア スコア の改善アクションとして、次のMicrosoft Defender for Identity推奨事項が追加されました。

- ドメイン内のアカウントから属性 "password never expires" を削除します。
- 管理 SDHolder アクセス許可を使用して、疑わしいアカウントのアクセス権を削除します。
- 180 日を超えるパスワードでアカウントを管理します。
- ID 資産のローカル管理者を削除します。
- DCSync アクセス許可を持つ管理者以外のアカウントを削除します。
- Defender for Identity の展開を開始し、ドメイン コントローラーやその他の適格なサーバーにセンサーをインストールします。

Microsoft セキュア スコア の改善アクションとして、次の Google ワークスペースの推奨事項が追加されました。

- 多要素認証を有効にする (MFA)

この新しいコントロールを表示するには、Microsoft Defender for Cloud Appsの Google ワークスペース コネクタを [アプリ コネクタの設定] ページで構成する必要があります。

### 2023 年 5 月

新しいMicrosoft Exchange Onlineレコメンデーションが、セキュリティ スコア改善アクションとして使用できるようになりました。

- メール トランスポート ルールで特定のドメインが許可されないようにします。

新しい Microsoft SharePoint の推奨事項は、セキュリティ スコアの改善アクションとして使用できるようになりました。

- SharePoint アプリケーションの先進認証が必要であることを確認します。
- 外部ユーザーが所有していないファイル、フォルダー、サイトを共有できないようにします。

### 2023 年 4 月

アクティブなMicrosoft Defender for Cloud Apps ライセンスをお持ちのお客様向けに、Microsoft セキュア スコア で新しい推奨事項を利用できるようになりました。

- 組織で管理または承認されたパブリック グループのみが存在することを確認します。
- サインイン頻度が有効になっており、管理ユーザーのブラウザー セッションが永続的ではないことを確認します。
- 管理アカウントが個別、割り当て解除、クラウド専用であることを確認します。
- サード パーティの統合アプリケーションが許可されていないことを確認します。
- 管理者の同意ワークフローが有効になっていることを確認します。
- DLP ポリシーがMicrosoft Teamsに対して有効になっていることを確認します。
- すべての Exchange ドメインに対して SPF レコードが発行されていることを確認します。
- Microsoft Defender for Cloud Appsが有効になっていることを確認します。
- モバイル デバイス管理ポリシーが、基本的なインターネット攻撃から保護するために高度なセキュリティ構成を必要とするように設定されていることを確認します。
- モバイル デバイスのパスワードの再利用が禁止されていることを確認します。
- モバイル デバイスがパスワードの有効期限切れにならないように設定されていることを確認します。
- 脱獄またはルート化されたデバイスからユーザーが接続できないようにします。
- ブルート フォース侵害を防ぐために、複数のサインイン エラーでモバイル デバイスがワイプされるように設定されていることを確認します。
- ブルート フォース攻撃を防ぐために、モバイル デバイスでパスワードの最小長が必要であることを確認します。
- 一定の非アクティブ期間が経過した後にデバイスがロックされていることを確認して、不正なアクセスを防ぎます。
- モバイル データへの不正アクセスを防ぐために、モバイル デバイスの暗号化が有効になっていることを確認します。
- モバイル デバイスで複雑なパスワードが必要であることを確認します (型 = 英数字)。
- モバイル デバイスで複雑なパスワードが必要であることを確認します (簡易パスワード = ブロック)。
- 接続しているデバイスで AV とローカル ファイアウォールが有効になっていることを確認します。
- 電子メール プロファイルにモバイル デバイス管理ポリシーが必要であることを確認します。
- モバイル デバイスでパスワードを使用する必要があることを確認します。

注:

新しいDefender for Cloud Appsの推奨事項を表示するには、Microsoft Defender for Cloud AppsのOffice 365 コネクタを [アプリ コネクタの設定] ページでオンに切り替える必要があります。 詳細については、「[Office 365をDefender for Cloud Appsに接続する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-office-365#how-to-connect-office-365-to-defender-for-cloud-apps)」を参照してください。

### 2022 年 9 月

フィッシング対策ポリシーのOffice 365推奨事項に関する新しいMicrosoft Defenderが、Secure Score 改善アクションとして使用できるようになりました。

- フィッシング メール レベルのしきい値を 2 以上に設定します。
- 偽装されたユーザー保護を有効にします。
- 偽装されたドメイン保護を有効にします。
- メールボックス インテリジェンスが有効になっていることを確認します。
- 偽装保護のインテリジェンスが有効になっていることを確認します。
- 偽装されたユーザーから検出されたメッセージを検疫します。
- 偽装されたドメインから検出されたメッセージを検疫します。
- メールボックス インテリジェンスによって偽装ユーザーとして検出されたメッセージを移動します。
- [最初の連絡先の安全ヒントを表示する] オプションを有効にします。
- ユーザーのなりすましに関するセキュリティのヒントを有効にする。
- ドメイン偽装の安全性に関するヒントを有効にします。
- 「ユーザーのなりすましの特殊文字に関するセキュリティ上のヒント」を有効にします。

新しい SharePoint Online の推奨事項は、セキュリティ スコアの改善アクションとして使用できるようになりました。

- SharePoint Online で非アクティブなユーザーをサインアウトします。

### 2022 年 8 月

新しいMicrosoft Purview Information Protection推奨事項は、セキュリティ スコアの改善アクションとして使用できるようになりました。

- **ラベル付け**
    - Microsoft 365 の秘密度ラベルを Azure Purview データ マップ内のアセットに拡張する。
    - 自動ラベル付けデータ分類ポリシーが設定され、使用されていることを確認します。
    - Microsoft 365 の機密ラベルのデータ分類ポリシーを公開する。
    - データ損失防止 (DLP) ポリシーを作成します。

Office 365レコメンデーションの新しいMicrosoft Defenderは、Secure Score の改善アクションとして使用できるようになりました。

- **スパム対策 - 受信ポリシー**

    - 電子メールの一括苦情レベル (BCL) のしきい値を 6 以下に設定します。
    - スパム検出に対して実行するアクションを設定します。
    - 信頼度の高いスパム検出に対して実行するアクションを設定します。
    - フィッシング検出に対して実行するアクションを設定します。
    - 信頼度の高いフィッシング検出に対して実行するアクションを設定します。
    - 一括スパム検出に対して実行するアクションを設定します。
    - スパムを隔離して 30 日間保持します。
    - スパムの安全性に関するヒントが有効になっていることを確認します。
    - スパム対策ポリシーの許可されるドメインの一覧に送信者ドメインがないことを確認します ("スパム対策ポリシーで許可されている送信者ドメインがないことを確認する" に置き換えて、特定の送信者についても機能を拡張します)。
- **スパム対策 - 送信ポリシー**

    - ユーザーが 1 時間あたりにメールを送信できる外部受信者の最大数を設定します。
    - ユーザーが 1 時間以内に送信できる内部受信者の最大数を設定します。
    - 1 日のメッセージの上限を設定します。
    - メッセージ制限に達したユーザーをブロックします。
    - 自動メール転送ルールをシステム制御に設定します。
- **スパム対策 - 接続フィルター**

    - 接続フィルター ポリシーに許可される IP アドレスを追加しないでください。

### 2022 年 6 月

- 新しいMicrosoft Defender for EndpointとMicrosoft Defender 脆弱性の管理の推奨事項は、セキュリティ スコア改善アクションとして使用できるようになりました。

    - 共有へのオフライン アクセスを禁止します。
    - **Everyone** に設定されている共有の書き込み権限を削除します。
    - ルート フォルダーから共有を削除します。
    - 共有のフォルダー アクセス ベースの列挙を設定します。
    - Microsoft Defender for Endpoint のコア コンポーネントを更新する
- セキュリティ スコアの改善アクションとして、新しいMicrosoft Defender for Identityの推奨事項を使用できます。

    - セキュリティで保護されていないドメイン構成を解決します。
- セキュリティ スコアの改善アクションとして、新しい [アプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance) の推奨事項を使用できるようになりました。

    - 優先度アカウントからの同意を得てアプリを規制する。
- 新しい Salesforce とServiceNowの推奨事項は、Microsoft Defender for Cloud Appsのお客様向けのセキュリティ スコア改善アクションとして利用できるようになりました。 詳細については、「 [SaaS セキュリティ体制管理の概要](https://aka.ms/saas_security_posture_management)」を参照してください。

注:

Salesforce コントロールと ServiceNow コントロールがパブリック プレビューで使用できるようになりました。

### 2022 年 4 月

- リモート接続のユーザー認証を有効にします。

### 2021 年 12 月

- ブロック モードで安全な添付ファイルを有効にします。
- 予定表の詳細Exchange Online外部ユーザーと共有しないようにします。
- Office クライアントの安全なドキュメントを有効にします。
- マルウェア対策ポリシーの一般的な添付ファイル フィルター設定を有効にします。
- スパム対策ポリシーに許可されている送信者ドメインがないことを確認します。
- 電子メール メッセージの安全なリンク ポリシーを作成します。
- マルウェアの自動消去ポリシーを 0 時間で作成します。
- SharePoint、OneDrive、Microsoft TeamsでOffice 365のMicrosoft Defenderを有効にします。
- フィッシング メッセージの自動消去ポリシーを 0 時間で作成します。
- スパム メッセージに対して 0 時間の自動消去ポリシーを作成します。
- 悪用される脆弱な署名済みドライバーをブロックします。
- フル スキャン中にリムーバブル ドライブのスキャンを有効にします。

### ご意見をお聞かせください。

問題がある場合は、[Defender XDR コミュニティ](https://techcommunity.microsoft.com/category/microsoft-defender-xdr/discussions/microsoftthreatprotection)に投稿して、お知らせください。 コミュニティを監視して支援を提供しています。

### 関連リソース

- [セキュリティ体制を評価する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-improvement-actions)
- [Microsoft セキュア スコア の履歴を追跡し、目標を達成する](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score-history-metrics-trends)
- [今後の予定](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)

ヒント

もっと詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-threat-actor-naming"} -->
## Microsoft が脅威アクターに名前を付けする方法 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-threat-actor-naming
- Service: defender-xdr
- Article date: 2026-11-12
- Summary: Microsoft が気象ベースの分類を使用して脅威アクターに名前を付ける方法について説明します。 前の名前と配信元の詳細を含む追跡対象アクターの完全な一覧を見つけます。

Microsoft では、脅威アクターに対して気象ベースの名前付け分類を使用します。 この分類は、組織がより優先順位を付けて保護できるように、脅威アクターを参照するためのより整理された明確な方法を提供し、セキュリティ研究者が既に膨大な量の脅威インテリジェンス データに直面しているため、脅威をより簡単に特定して追跡できます。

[Image: Microsoft の脅威アクター命名カテゴリを天候ファミリー名にマッピングした図。]

Microsoft では、脅威アクターを 5 つのキー グループに分類します。

**国家主体:** スパイ活動、金銭的利益、報復のいずれであっても、国家/国家に連動するプログラムの代理または指示を受けるサイバーオペレーター。 Microsoft は、ほとんどの国の州のアクターが、政府機関、政府間組織、非政府組織、伝統的なスパイや監視の目的のためのシンク タンクに対する運用と攻撃に焦点を当て続けていると観察しました。

**金銭的動機を持つ主体:** 金銭的利益を目的とする犯罪組織や個人が主導し、既知の非国家主体または営利団体との関連性が高い確度で認められないサイバーキャンペーンやグループ。 このカテゴリには、ランサムウェアオペレーター、ビジネスメールの侵害、フィッシング、純粋な金銭的または強要的な動機を持つその他のグループが含まれます。

**民間セクターの攻撃アクター(PSOA):** 既知または正当な法人である商業主体が主導し、サイバー兵器を作成・顧客に販売し、顧客が標的を選定して運用するサイバー活動。 これらのツールは、反体制派、人権擁護者、ジャーナリスト、市民社会の支持者、その他の民間人を標的にして監視され、多くの世界的な人権活動を脅かしていました。

**影響力作戦:** オンラインまたはオフラインで操作的に伝達され、対象層の認識、行動、意思決定をグループや国家の利益や目標のために変える情報キャンペーン。

**開発中のグループ:** 未知、新たに出現、または進行中の脅威活動に一時的に与えられる名称。 この指定により、Microsoft は、操作の背後にあるアクターの配信元または ID に関する高い信頼度に達するまで、グループを個別の情報セットとして追跡できます。 条件が満たされると、開発中のグループが名前付きアクターに変換されるか、既存の名前にマージされます。

この分類では、気象イベントまたは *ファミリ名* は、上記のカテゴリのいずれかを表します。 国家アクターの場合、姓は属性に関連付けられた原産国/地域に割り当てられます。 たとえば、台風は中国への起源または属性を示します。 他のアクターの場合、ファミリ名は動機を表します。 たとえば、Tempest は、財務上動機付けられたアクターを示します。

同じ気象ファミリ内の脅威アクターには、異なる戦術、手法、手順 (TCP)、インフラストラクチャ、目的、またはその他の識別されたパターンを持つアクター グループを区別するための形容詞が与えられる。 発展段階にあるグループについては、新たに発見された、正体不明の、出現しつつある、または発展途上の脅威アクティビティのクラスターがある場合、Storm に4桁の数字を組み合わせた一時的な呼称が使用されます。

次の表は、ファミリ名が追跡する脅威アクターにどのようにマップされるかを示しています。

| 脅威アクターのカテゴリ | 出典/種類 | 名字 |
| --- | --- | --- |
| 国民国家 | オーストラリアCanada中国Germanyインドイランイスラエルニュージーランド北朝鮮レバノンパキスタンパレスチナ自治政府ロシアシンガポール韓国Spainシリアトルコウクライナアラブ首長国連邦イギリス米国ベトナム | WaterspoutFreeze台風ゲイルモンスーン砂嵐熱波うねり霙雨渦雷ブリザードスコール雹Derechoヘイズ塵霜突風霧竜巻サイクロン |
| 財務上の動機付け | 財務上の動機付け | 嵐 |
| 民間部門の攻撃的アクター | PSOAs | 津波 |
| 影響操作 | 影響操作 | 洪水 |
| 開発中のグループ | 開発中のグループ | 嵐 |

次の表に、公開されている脅威アクター名とその配信元または脅威アクター カテゴリ、以前の名前、および他のセキュリティ ベンダーが使用する対応する名前 (使用可能な場合) を示します。 このページは、他のベンダーの名前に関する詳細情報が利用可能になると更新されます。

| 脅威アクター名 | 発信元/脅威アクターのカテゴリ | その他の名前 |
| --- | --- | --- |
| アメジスト雨 | レバノン | ヴォルカニックティンバー、揮発性杉 |
| [アンティーク・タイフーン](https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/) | 中国 | Storm-0558 |
| [アクアブリザード](https://www.microsoft.com/en-us/security/blog/2022/02/04/actinium-targets-ukrainian-organizations/) | ロシア | ACTINIUM、PRIMITIVE BEAR、Gamaredon、Armageddon、UNC530、shuckworm、SectorC08 |
| ベリーサンドストーム | イラン | Storm-0852 |
| 青い津波 | イスラエル、民間部門の攻撃的アクター |  |
| 真鍮台風 | 中国 | BARIUM, 邪悪なパンダ, APT41 |
| ブロケード台風 | 中国 | ボロン、ゴシックパンダ、UPS、APT3、OLDCARP、TG-0110、レッドシルバン、CYBRAN |
| バーガンディ・サンドストーム | イラン | リミックス・キトゥン、カデル、チェーファー |
| [カデット・ブリザード](https://www.microsoft.com/en-us/security/blog/2023/06/14/cadet-blizzard-emerges-as-a-novel-and-distinct-russian-threat-actor/) | ロシア | DEV-0586、EMBER BEAR |
| カナリア台風 | 中国 | CIRCUIT PANDA、APT24、Palmerworm、BlackTech |
| キャンバス サイクロン | ベトナム | BISMUTH、オーシャンバッファロー、オーシャンロタス、APT32 |
| キャラメル津波 | イスラエル、民間部門の攻撃的アクター | DEV-0236 |
| [Carmine Tsunami](https://www.microsoft.com/en-us/security/blog/2023/04/11/dev-0196-quadreams-kingspawn-malware-used-to-target-civil-society-in-europe-north-america-the-middle-east-and-southeast-asia/) | 民間部門の攻撃的なアクター |  |
| 炭台風 | 中国 | CHROMIUM、アクアティック パンダ、ControlX、RedHotel、ブロンズ大学 |
| チェッカー台風 | 中国 | 塩素、ディープパンダ、ATG50、APT19、TG-3551、レッドガーゴイル |
| シナモン テンペスト | 中国、金銭目的の | DEV-0401、HighGround |
| 円台風 | 中国 | DEV-0322、EMISSARY PANDA、APT6、APT27 |
| [シトリネ・スリート](https://www.microsoft.com/en-us/security/blog/2024/08/30/north-korean-threat-actor-citrine-sleet-exploiting-chromium-zero-day/) | 北朝鮮 | Storm-0139、Storm-1222、LABYRINTH CHOLLIMA、HIDDEN COBRA、AppleJeus、UNC4736 |
| 粘土台風 | 中国 | Storm-2416 |
| 銅台風 | 中国 | トント・チーム、アース・アフルート、Sharp-R |
| [サンゴみぞれ](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | Storm-1877 |
| コットンサンドストーム | イラン | ネプチュニウム、ヘイワイヤー・キトゥン、ヴァイス・リーカー |
| [CovertNetwork-1658](https://www.microsoft.com/en-us/security/blog/2024/10/31/chinese-threat-actor-storm-0940-uses-credentials-from-password-spray-attacks-from-a-covert-network/) | 隠密ネットワーク | ORB07 |
| クレセント台風 | 中国 | セシウム |
| 真紅の砂嵐 | イラン | キュリウム、インペリアル子猫、トータスシェル、ハウスブレンド、TA456 |
| クリスタル・タイフーン | 中国 | Storm-1849, UAT4356 |
| 直方体砂嵐 | イラン | DEV-0228, 帝国の子猫 |
| ダフォディルガスト | アラブ首長国連邦 | ステルスファルコン、フルーティアーマー、プロジェクトレイヴン |
| [Denim Tsunami](https://www.microsoft.com/en-us/security/blog/2022/07/27/untangling-knotweed-european-private-sector-offensive-actor-using-0-day-exploits/) | オーストリア、民間部門の攻撃的アクター | DEV-0291 |
| [ダイヤモンド・スリート](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | ジンク、ラビリンス・チョルリマ、ブラック・アルテミス、ラザロ |
| [エメラルド・スリート](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | THALLIUM、VELVET CHOLLIMA、RGB-D5、Black Banshee、Kimsuky、Greendinosa |
| ファロー・スコール | シンガポール | プラチナ、パラサイト、ルビビン、ジンジャースナップ |
| [フラックス・タイフーン](https://www.microsoft.com/en-us/security/blog/2023/08/24/flax-typhoon-using-legitimate-software-to-quietly-access-taiwanese-organizations/) | 中国 | Storm-0919、ETHEREAL PANDA |
| [フォレストブリザード](https://www.microsoft.com/en-us/security/blog/tag/forest-blizzard-strontium/) | ロシア | STRONTIUM、ファンシーベア、セドニット、ATG2、ソファシー、ブルーアテナ、Z-ロムチーム、ポーンストーム、ツァルチーム、CrisisFour、HELLFIRE、APT28 |
| [フォックス・テンペスト](https://aka.ms/Fox-Tempest-MSaaS) | 財務上の動機付け |  |
| フロンティア・ブリザード | ロシア | UNC5792 |
| ゴースト ブリザード | ロシア | BROMINE、BERSERK BEAR、TG-4192、コアラチーム、ブルークラーケン、クラウチン・イエティ、トンボ |
| ギンガム台風 | 中国 | GADOLINIUM, KRYPTONITE PANDA, TEMP.Periscope、Leviathan、JJDoor、APT40、Feverdream |
| 花崗岩台風 | 中国 | ガリウム、ファントムパンダ |
| グレー サンドストーム | イラン | DEV-0343 |
| ヘーゼル サンドストーム | イラン | EUROPIUM、ヘリックス・キトゥン、コバルト・ジプシー、クランバス、OilRig、APT34 |
| ハート台風 | 中国 | HELIUM、AURORA PANDA、APT17、Hidden Lynx、ATG3、Red Typhoon、KAOS、TG-8153、SportsFans、DeputyDog、Tailgater |
| 六角形台風 | 中国 | 水素、番号付き PANDA、Calc チーム、Red Anubis、APT12、DNS-Calc、HORDE |
| ハウンドトゥース・タイフーン | 中国 | HASSIUM、DRAGNET PANDA、isoon、deepclif |
| [ジェイド・スリート](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | Storm-0954, ラビリンス・チョリマ |
| [ジャスパー・スリート](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | Storm-0287 |
| レーステンペスト | 財務上の動機付け | DEV-0950 |
| レモン サンドストーム | イラン | ルビジウム、パイオニア・キトゥン |
| レオパード台風 | 中国 | LEAD、WICKED PANDA、TG-2633、TG-3279、マナ、KAOS、レッド ディアブロ、Winnti グループ |
| ライラック台風 | 中国 | DEV-0234 |
| [リネン・タイフーン](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/) | 中国 | IODINE, EMISSARY PANDA, Red Phoenix, ヒポ, ラッキー マウス, BOWSER, APT27, Wekby2, UNC215, TG-3390 |
| ルナ・テンペスト | 財務上の動機付け |  |
| マゼンタダスト | トルコ | PROMETHIUM、StrongPity、SmallPity |
| マナティ・テンペスト | ロシア | DEV-0243、 INDRIK SPIDER |
| [マンゴー・サンドストーム](https://www.microsoft.com/en-us/security/blog/2023/04/07/mercury-and-dev-1084-destructive-attack-on-hybrid-environment/) | イラン | MERCURY、STATIC KITTEN、SeedWorm、TEMP.Zagros、MuddyWater |
| [マーブルドダスト](https://www.microsoft.com/en-us/security/blog/2025/05/12/marbled-dust-leverages-zero-day-in-output-messenger-for-regional-espionage/) | トルコ | シリコン、コズミックオオカミ、ウミガメ、UNC1326 |
| マリーゴールド・サンズストーム | イラン | DEV-500, ベンジフル子猫 |
| [ミッドナイト・ブリザード](https://www.microsoft.com/en-us/security/blog/tag/midnight-blizzard-nobelium/) | ロシア | NOBELIUM、COZY BEAR、UNC2452、APT29、The Dukes、Dark Halo |
| [ミント・サンドストーム](https://www.microsoft.com/en-us/security/blog/tag/mint-sandstorm-phosphorus/) | イラン | PHOSPHORUS、CHARMING KITTEN、パラストゥ、Newscaster、APT35 |
| [ムーンストーン・スリート](https://www.microsoft.com/en-us/security/blog/2024/05/28/moonstone-sleet-emerges-as-new-north-korean-threat-actor-with-new-bag-of-tricks/) | 北朝鮮 | Storm-1789 ラビリンス・チョリマ |
| マルベリー台風 | 中国 | MANGANESE、KEYHOLE PANDA、Backdoor-DPD、COVENANT、CYSERVICE、Bottle、Red Horus、Red Naga、Auriga、APT5、ATG48、TG-2754、tabcteng |
| マスタードの嵐 | 財務上の動機付け | DEV-0206、 INDRIK SPIDER |
| [ネバ・フラッド](https://blogs.microsoft.com/on-the-issues/2024/09/17/russian-election-interference-efforts-focus-on-the-harris-walz-campaign/) | ロシア、影響工作 | Storm-1516、CopyCop |
| 夜間津波 | イスラエル | DEV-0336 |
| ナイロン台風 | 中国 | ニッケル、VIXEN PANDA、遊び心のあるドラゴン、RedRiver、ke3chang、APT15、ミラージュ |
| 黒曜石砂嵐 | イラン |  |
| [オクト・テンペスト](https://www.microsoft.com/en-us/security/blog/2023/10/25/octo-tempest-crosses-boundaries-to-facilitate-extortion-encryption-and-destruction/) | 財務上の動機付け | スキャッタースパイダー、0ktapus |
| [Oka Flood](https://blogs.microsoft.com/on-the-issues/2024/09/17/russian-election-interference-efforts-focus-on-the-harris-walz-campaign/) | ロシア、影響工作 | Storm-1679 |
| [オニキス・スリート](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | PLUTONIUM、SILENT CHOLLIMA、StoneFly、Tdrop2 キャンペーン、DarkSeoul、Black Chollima、Andariel、APT45 |
| オパール スリート | 北朝鮮 | OSMIUM、 VELVET CHOLLIMA、Planedown、Konni、APT43 |
| パッチを適用した Lightning |  | Storm-0113 |
| [ピーチ・サンドストーム](https://www.microsoft.com/en-us/security/blog/2024/08/28/peach-sandstorm-deploys-new-custom-tickler-malware-in-long-running-intelligence-gathering-operations/) | イラン | ホルミウム、リファイン子猫、APT33、エルフィン |
| [Pearl Sleet](https://www.microsoft.com/en-us/security/blog/2026/10/29/tracking-ai-adoption-in-north-korean-threat-actor-tradecraft/) | 北朝鮮 | ローレンシウム |
| ペッパータイフーン | 中国 | リミナルパンダ、CL-STA-0969 |
| ペリウィンクルの嵐 | ロシア | DEV-0193、 WIZARD SPIDER |
| フロックス テンペスト | イスラエル、財政的動機 | DEV-0796 |
| ピンク サンドストーム | イラン | AMERICIUM、SPECTRAL KITTEN、Agrius、Deadwood、BlackShadow、SharpBoys、FireAnt、Justice Blade |
| ピンストライプライトニング |  | NIOBIUM、RENEGADE JACKAL、デザートファルコンズ、シミタル、乾燥したバイパー |
| ピスタチオテンペスト | 財務上の動機付け | DEV-0237 |
| [Plaid Rain](https://www.microsoft.com/en-us/security/blog/2022/06/02/exposing-polonium-activity-and-infrastructure-targeting-israeli-organizations/) | レバノン | ポロニウム、インセンディアル ジャッカル |
| かぼちゃ砂嵐 | イラン | DEV-0146 |
| 紫台風 | 中国 | カリウム、ストーンパンダ、GOLEM、Evilgrab、AEON、LIVESAFE、ChChes、APT10、Haymaker、Webmonder、Foxtrot、Foxmail、MenuPass、Red Apollo |
| ラズベリータイフーン | 中国 | RADIUM、LOTUS PANDA、LotusBlossom、APT30 |
| レッド サンドストーム | イラン | Storm-0842、BANISHED KITTEN、Void Manticore |
| ルビー・スリート | 北朝鮮 | セリウム,ベルベットチョリマ |
| ルザフラッド | ロシア、影響工作 |  |
| サーモン台風 | 中国 | ナトリウム,マベリックパンダ,APT4 |
| 塩台風 | 中国 | オペレーター PANDA、GhostEmperor、FamousSparrow |
| サングリア テンペスト | ウクライナ、金銭目的 | ELBRUS、カーボンスパイダー |
| [サファイア・スリート](https://www.microsoft.com/en-us/security/blog/tag/sapphire-sleet/) | 北朝鮮 | COPERNICIUM、UNC1069、STARDUST CHOLLIMA、Alluring Pisces、BlueNoroff、CageyChameleon、CryptoCore |
| サテン台風 | 中国 | SCANDIUM、DYNAMITE PANDA、COMBINE、TG-0416、SILVERVIPER、Red Wraith、APT18、Elderwood Group、Wekby |
| [貝殻吹雪](https://www.microsoft.com/en-us/security/blog/2025/02/12/the-badpilot-campaign-seashell-blizzard-subgroup-conducts-multiyear-global-access-operation/) | ロシア | IRIDIUM、VOODOO BEAR、BE2、UAC-0113、Blue Echidna、Sandworm、PHANTOM、BlackEnergy Lite、APT44 |
| [シークレットブリザード](https://www.microsoft.com/en-us/security/blog/tag/secret-blizzard/) | ロシア | KRYPTON、VENOMOUS BEAR、Uroburos、Snake、Blue Python、Turla、WRAITH、ATG26 |
| セフィド洪水 | イラン、影響工作 |  |
| 影台風 | 中国 | Storm-0062、DarkShadow、Oro0lxy |
| シルク台風 | 中国 | ハフニウム、マーキーパンダ、ティミー |
| 煙砂嵐 | イラン | インペリアル・キテン、UNC1549、パルサー・キテン |
| スパンデックステンペスト | 財務上の動機付け | MONTY SPIDER、TA505 |
| [スター・ブリザード](https://www.microsoft.com/en-us/security/blog/tag/star-blizzard-seaborgium/) | ロシア | SEABORGIUM、COLDRIVER、Callisto Group、BlueCharlie、TA446 |
| Storm-0133 | イラン | ヘキサン、ライセウム、サイアムキットン、スピルリン |
| Storm-0216 | 財務上の動機付け | TUNNEL SPIDER、UNC2198、TWISTED SPIDER |
| Storm-0230 | 開発中のグループ | WIZARD SPIDER、Conti Team 1 |
| Storm-0247 | 中国 | ToddyCat、Websiic |
| [Storm-0249](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/) | 開発中のグループ |  |
| Storm-0252 | 開発中のグループ | チャッティ・スパイダー |
| [Storm-0259](https://www.microsoft.com/en-us/security/blog/2026/01/14/inside-redvds-how-a-single-virtual-desktop-provider-fueled-worldwide-cybercriminal-operations/) | 開発中のグループ |  |
| Storm-0288 | 開発中のグループ | FIN8 |
| Storm-0302 | 開発中のグループ | NARWHAL SPIDER、TA544 |
| [Storm-0408](https://www.microsoft.com/en-us/security/blog/2025/03/06/malvertising-campaign-leads-to-info-stealers-hosted-on-github/) | 開発中のグループ |  |
| [Storm-0485](https://www.microsoft.com/en-us/security/blog/2025/05/29/defending-against-evolving-identity-attack-techniques/) | 開発中のグループ |  |
| [Storm-0501](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/) | 財務上の動機付け |  |
| Storm-0538 | 開発中のグループ | スケルトンスパイダー、FIN6 |
| [Storm-0539](https://www.microsoft.com/en-us/security/blog/2024/05/23/cyber-signals-inside-the-growing-risk-of-gift-card-fraud/) | 財務上の動機付け |  |
| [Storm-0569](https://www.microsoft.com/en-us/security/blog/2022/11/17/dev-0569-finds-new-ways-to-deliver-royal-ransomware-various-payloads/) | 財務上の動機付け |  |
| Storm-0593 | ロシア | InvisiMole |
| Storm-0671 | 開発中のグループ | UNC2596,トロピカルスコーピウス |
| [ストーム-0940](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/) | 中国 |  |
| [Storm-0978](https://www.microsoft.com/en-us/security/blog/2023/07/11/storm-0978-attacks-reveal-financial-and-espionage-motives/) | ロシア | ロムコム地下チーム |
| [Storm-1101](https://www.microsoft.com/en-us/security/blog/2023/03/13/dev-1101-enables-high-volume-aitm-campaigns-with-open-source-phishing-kit/) | 開発中のグループ |  |
| [ストーム-1113](https://www.microsoft.com/en-us/security/blog/2023/12/28/financially-motivated-threat-actors-misusing-app-installer/) | 財務上の動機付け | アポセカリースパイダー |
| Storm-1125 | Belarus | MoustachedBouncer |
| [ストーム-1152](https://blogs.microsoft.com/on-the-issues/2023/12/13/cybercrime-cybersecurity-storm-1152-fraudulent-accounts/) | 財務上の動機付け |  |
| [ストーム-1175](https://www.microsoft.com/en-us/security/blog/2026/04/06/storm-1175-focuses-gaze-on-vulnerable-web-facing-assets-in-high-tempo-medusa-ransomware-operations/) | 中国、金銭目的の |  |
| Storm-1194 | 開発中のグループ | モンティ |
| [ストーム-1249](https://www.microsoft.com/en-us/security/blog/2025/05/29/defending-against-evolving-identity-attack-techniques/) | 中国 |  |
| [ストーム-1567](https://www.microsoft.com/en-us/security/blog/2023/10/11/automatic-disruption-of-human-operated-attacks-through-containment-of-compromised-user-accounts/) | 財務上の動機付け | パンクスパイダー |
| [ストーム-1575](https://www.microsoft.com/en-us/security/blog/2026/01/14/inside-redvds-how-a-single-virtual-desktop-provider-fueled-worldwide-cybercriminal-operations/) | 開発中のグループ |  |
| [ストーム-1607](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/) | 開発中のグループ |  |
| [ストーム-1674](https://www.microsoft.com/en-us/security/blog/2023/12/28/financially-motivated-threat-actors-misusing-app-installer/) | 財務上の動機付け |  |
| [ストーム-1747](https://www.microsoft.com/en-us/security/blog/2026/03/04/inside-tycoon2fa-how-a-leading-aitm-phishing-kit-operated-at-scale/) | 開発中のグループ |  |
| [ストーム-1811](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/) | 財務上の動機付け | カーリースパイダー |
| [ストーム-1865](https://www.microsoft.com/en-us/security/blog/2025/03/13/phishing-campaign-impersonates-booking-com-delivers-a-suite-of-credential-stealing-malware/) | 開発中のグループ |  |
| Storm-1982 | 中国 | スニーキーシェフ、UNK\_SweetSpecter |
| [Storm-2035](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/5bc57431-a7a9-49ad-944d-b93b7d35d0fc.pdf) | イラン、影響工作 |  |
| [Storm-2077](https://www.microsoft.com/en-us/security/blog/2024/11/22/microsoft-shares-latest-intelligence-on-north-korean-and-chinese-threat-actors-at-cyberwarcon/#storm-2077) | 中国 | TAG-100 |
| Storm-2195 | 開発中のグループ | Hive0163 |
| [Storm-2227](https://www.microsoft.com/en-us/security/blog/2026/01/14/inside-redvds-how-a-single-virtual-desktop-provider-fueled-worldwide-cybercriminal-operations/) | アラブ首長国連邦 |  |
| [ストーム-2246](https://blogs.microsoft.com/on-the-issues/2025/09/16/microsoft-seizes-338-websites-to-disrupt-rapidly-growing-raccoono365-phishing-service/) | 開発中のグループ |  |
| [Storm-2372](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/) | 開発中のグループ |  |
| ストーム-2380 | 開発中のグループ | ドラゴンフォース、ハックルドーブ |
| [Storm-2460](https://www.microsoft.com/en-us/security/blog/2025/08/18/dissecting-pipemagic-inside-the-architecture-of-a-modular-backdoor-framework/) | 開発中のグループ |  |
| [Storm-2470](https://www.microsoft.com/en-us/security/blog/2026/01/14/inside-redvds-how-a-single-virtual-desktop-provider-fueled-worldwide-cybercriminal-operations/) | 開発中のグループ |  |
| [Storm-2477](https://www.microsoft.com/en-us/security/blog/2025/05/21/lumma-stealer-breaking-down-the-delivery-techniques-and-capabilities-of-a-prolific-infostealer/) | 開発中のグループ | ルマ・スティーラー |
| [Storm-2561](https://www.microsoft.com/en-us/security/blog/2026/03/12/storm-2561-uses-seo-poisoning-to-distribute-fake-vpn-clients-for-credential-theft/) | 開発中のグループ |  |
| [Storm-2570](https://www.microsoft.com/en-us/security/blog/2026/09/24/beyond-ransomware-tracking-storm-2570-consistent-tradecraft-across-deployments/) | 財務上の動機付け |  |
| ストーム-2581 | 財務上の動機付け | UNC6040 |
| [Storm-2603](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/) | 中国 | GOLD SALEM |
| ストーム-2634 | 中国 | GTG-1002 |
| [Storm-2657](https://www.microsoft.com/en-us/security/blog/2025/05/21/lumma-stealer-breaking-down-the-delivery-techniques-and-capabilities-of-a-prolific-infostealer/) | 米国、金銭目的 | 給与パイレーツ |
| [Storm-2697](https://www.microsoft.com/en-us/security/blog/2026/05/28/the-gentlemen-ransomware-dissecting-a-self-propagating-go-encryptor/) | 財務上の動機付け | ジェントルメンランサムウェア |
| [Storm-2755](https://www.microsoft.com/en-us/security/blog/2026/04/09/investigating-storm-2755-payroll-pirate-attacks-targeting-canadian-employees/) | 財務上の動機付け |  |
| [Storm-2945](https://www.microsoft.com/en-us/security/blog/2026/07/31/captivecrunch-midnight-blizzard-targets-travelers-worldwide-for-malware-delivery-and-credential-theft/) | 開発中のグループ |  |
| [ストーム-2949](https://www.microsoft.com/en-us/security/blog/2026/05/18/storm-2949-turned-compromised-identity-into-cloud-wide-breach/) | 開発中のグループ |  |
| Storm-2981 | 財務上の動機付け | コインベース・カルテル |
| [Storm-2990](https://www.microsoft.com/en-us/security/blog/2026/10/14/the-hidden-network-inside-the-phishing-infrastructure-ecosystem-powering-global-cybercrime/) | 開発中のグループ |  |
| [Storm-2992](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing/) | 開発中のグループ |  |
| Storm-2999 | 財務上の動機付け | TeamPCP |
| [Storm-3069](https://www.microsoft.com/en-us/security/blog/2026/09/28/needymantis-unpacking-a-post-compromise-malware-family-used-in-targeted-operations/) | 中国 |  |
| [Storm-3075](https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/) | 財務上の動機付け |  |
| [Storm-3119](https://www.microsoft.com/en-us/security/blog/2026/10/14/the-hidden-network-inside-the-phishing-infrastructure-ecosystem-powering-global-cybercrime/) | 中国 | ヤムストア |
| ストーム-3127 | 財務上の動機付け | UNC6240 |
| [Storm-3168](https://www.microsoft.com/en-us/security/blog/2026/09/25/storm-3168-agentic-driven-cloud-attacks-using-compromised-service-principals/) | 開発中のグループ | JADEPUFFER |
| ストーム-3189 | 開発中のグループ | エクスフィルスクワッド |
| ストーム-3202 | 開発中のグループ | ReDact、UNC6671 |
| [Storm-3358](https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/) | 財務上の動機付け |  |
| ストロベリーテンペスト | 財務上の動機付け | DEV-0537、スリッピースパイダー、LAPSUS$ |
| サングロウ・ブリザード | ロシア | DEV-0665 |
| スワール台風 | 中国 | TELLURIUM、ストーカーパンダ、ティック、ブロンズバトラー、REDBALDKNIGHT |
| タフタ台風 | 中国 | TECHNETIUM、TURBINE PANDA、TG-0055、Red Kobold、JerseyMikes、APT26、BEARCLAW |
| 太子洪水 | 中国、影響力の運用 | Dragonbridge、Spamouflage |
| タンブルウィード台風 | 中国 | THORIUM、Karst |
| ツイル台風 | 中国 | タンタルム、マスタングパンダ、ブロンズ社長、ルミナスモス |
| [バニラ・テンペスト](https://www.microsoft.com/en-us/security/blog/2022/10/25/dev-0832-vice-society-opportunistic-ransomware-campaigns-impacting-us-education-sector/) | 財務上の動機付け | DEV-0832, バイス・スパイダー, バイス・ソサエティ |
| ベルベット テンペスト | 財務上の動機付け | DEV-0504、アルファ スパイダー |
| [バイオレット・タイフーン](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/) | 中国 | ジルコニウム、判定パンダ、カメレオン、APT31、WebFans |
| ヴィリディアンボルテックス | パキスタン | Storm-0156、MYTHIC LEOPARD、APT36、SideCopy、Transparent Tribe |
| [ヴォイド・ブリザード](https://www.microsoft.com/en-us/security/blog/2025/05/27/new-russia-affiliated-actor-void-blizzard-targets-critical-sectors-for-espionage/) | ロシア | ストーム-1957、ランドリーベア |
| ボルガ洪水 | ロシア、影響工作 | Storm-1841、Rybar |
| [ボルト・タイフーン](https://www.microsoft.com/security/blog/2023/05/24/volt-typhoon-targets-us-critical-infrastructure-with-living-off-the-land-techniques) | 中国 | ヴァンガードパンダ、ブロンズシルエット |
| 小麦テンペスト | 財務上の動機付け | GOLD、Gatak |
| 藤の津波 | インド、民間部門の攻撃的アクター | DEV-0605、MintedSoil |
| 玉龍洪水 | 中国、影響力の運用 | Storm-1852 |
| ジグザグ雹 | 韓国 | DUBNIUM、SHADOW CRANE、Nemim、TEMPLAR、TieOnJoe、Fallout Team、Purple Pygmy、Dark Hotel、Egobot、Tapaoux、PALADIN、APT-C-60 |

詳細については、 [脅威アクターの名前付け分類に関するお知らせ](https://aka.ms/threatactorsblog) を参照してください。

### セキュリティプロフェッショナルの手にインテリジェンスを取り入れる

[Microsoft Defender XDR の脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)は、脅威アクターに関する重要な洞察をもたらします。 これらの分析情報を使用すると、セキュリティ チームは、脅威に備えて対応する際に必要なコンテキストを取得できます。

さらに、[Microsoft Graph の Microsoft Threat Intelligence API](https://learn.microsoft.com/ja-jp/graph/api/resources/security-threatintelligence-overview) は、現在、業界で最も最新の脅威アクターのインフラに関する可視性を提供しています。 最新の情報は、脅威インテリジェンスとセキュリティ運用 (SecOps) チームが高度な脅威ハンティングと分析ワークフローを合理化するために重要です。

### リソース

Kusto クエリ言語 (KQL) をサポートするMicrosoft Defender XDRおよびその他の Microsoft セキュリティ製品に関する次のクエリを使用して、古い名前、新しい名前、または業界名を使用して脅威アクターに関する情報を取得します。

```kusto
let TANames = externaldata(PreviousName: string, NewName: string, Origin: string, OtherNames: dynamic)[@"https://raw.githubusercontent.com/microsoft/mstic/master/PublicFeeds/ThreatActorNaming/MicrosoftMapping.json"] with(format="multijson", ingestionMapping='[{"Column":"PreviousName","Properties":{"Path":"$.Previous name"}},{"Column":"NewName","Properties":{"Path":"$.New name"}},{"Column":"Origin","Properties":{"Path":"$.Origin/Threat"}},{"Column":"OtherNames","Properties":{"Path":"$.Other names"}}]'); 
let GetThreatActorAlias = (Name: string) { 
TANames 
| where Name =~ NewName or Name =~ PreviousName or OtherNames has Name 
}; 
GetThreatActorAlias("ZINC")
```

古い脅威アクター名と新しい名前の包括的なマッピングを含む次のファイルも使用できます。

- [JSON 形式](https://github.com/microsoft/mstic/blob/master/PublicFeeds/ThreatActorNaming/MicrosoftMapping.json)
- [ダウンロード可能なExcel](https://download.microsoft.com/download/4/5/2/45208247-c1e9-432d-a9a2-1554d81074d9/Microsoft-threat-actor-list.xlsx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-xdr-auditing"} -->
## Microsoft Defender XDRのイベントの監査ログを検索する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-xdr-auditing
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: 監査ログを使用して、調査に役立つMicrosoft Defender XDRアクティビティを検索する方法について説明します。

監査ログは、Microsoft 365 サービス全体の特定のアクティビティを調査するのに役立ちます。 Microsoft Defender ポータルでは、Microsoft Defender XDRアクティビティとMicrosoft Defender for Endpointアクティビティが監査されます。

監査対象の活動の一部は以下の通りです:

- データ保持設定の変更
- 高度な機能の変更
- 侵害のインジケーターの作成
- デバイスの分離
- セキュリティ ロールの追加/編集/削除
- カスタム検出ルールの作成と編集
- インシデントにユーザーを割り当てる

監査対象となるMicrosoft Defender活動の完全なリストについては、「Microsoft Defender アクティビティ」および「Microsoft Defender for Endpoint アクティビティ」をご覧ください。

Microsoft Defenderの監査は自動的に有効になります。 監査された機能は、監査ログに自動的に記録されます。 監査では、GCC 環境から監査ログを収集することもできます。

### 前提条件

監査ログにアクセスするには、Exchange Onlineの **[監査ログの表示のみ]** または **[監査ログ]** ロールが必要です。 既定では、これらのロールはコンプライアンス管理ロール グループと組織管理ロール グループに割り当てられます。

注:

Office 365 および Microsoft 365 のグローバル管理者は自動的に、組織管理役割グループのメンバーとして Exchange Online に追加されます。

Microsoft Defenderは[Microsoft Purview監査ソリューション](https://learn.microsoft.com/ja-jp/purview/audit-solutions-overview)を使用しています。 Microsoft Defender ポータルで監査データを確認するには、Microsoft Purview ポータルで監査を有効にする必要があります。 詳細については、「[監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

重要

グローバル管理者は高い特権を持つロールであり、既存のロールを使用できないシナリオに限定する必要があります。 Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 アクセス許可が低いアカウントを使用すると、organizationのセキュリティが向上します。

### 監査ログの検索

監査ログはMicrosoft DefenderポータルやMicrosoft Purview コンプライアンス ポータルから検索できます。 コンプライアンスポータルの詳細な手順については、 [コンプライアンスポータル内の監査ログ](https://learn.microsoft.com/ja-jp/purview/audit-new-search)検索をご覧ください。 監査ログ レコードの保持は、Microsoft Purview の保持ポリシーに基づいています。 詳細については、「[監査ログ保持ポリシーを管理する](https://learn.microsoft.com/ja-jp/purview/audit-log-retention-policies)」を参照してください。

監査ログを検索するには、次の手順に従います。

1. [Microsoft Defenderポータルの監査ページ](https://security.microsoft.com/auditlogsearch)にアクセスしてください。 また、 [Purviewコンプライアンスポータル](https://purview.microsoft.com) を開き「 **監査**」を選択することもできます。

    [Image: Microsoft Defender XDRの統合監査ログ ページのスクリーンショット]
2. [ **新しい検索** ] ページで、監査するアクティビティ、日付、ユーザーをフィルター処理します。
3. [**検索**] を選択します

    [Image: Microsoft Defender XDRの統合監査ログ検索オプションのスクリーンショット]
4. さらに詳しく分析するために、結果を Excel にエクスポートします。

詳細な手順については、「 [コンプライアンス ポータルで監査ログを検索する」を](https://learn.microsoft.com/ja-jp/purview/audit-new-search)参照してください。

監査ログの記録がどれくらいの期間保持されるかは、Microsoft Purviewの保持ポリシーによって異なります。 詳細は [「監査ログ保持ポリシーの管理](https://learn.microsoft.com/ja-jp/purview/audit-log-retention-policies)」をご覧ください。

### Microsoft Defender XDR の監査ログ アクティビティ リファレンス

Microsoft 365監査ログでMicrosoft Defenderのユーザーおよび管理者の活動に記録されているすべてのイベント一覧は、以下をご覧ください:

- [監査ログにおけるMicrosoft Defenderのカスタム検出活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-custom-detection-activities)
- [監査ログにおけるMicrosoft Defenderのインシデント活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-custom-detection-activities)
- [監査ログにおけるMicrosoft Defenderの抑制ルール活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-suppression-rule-activities)

### Microsoft Defender for Endpoint の監査ログ アクティビティ リファレンス

Microsoft 365の監査ログは、Defender for Endpointにおけるユーザーおよび管理者の活動を記録します。 詳細については、以下を参照してください。

- [監査ログの Defender for Endpoint の全般設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-general-settings-activities)
- [監査ログの Defender for Endpoint のインジケーター設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-indicator-settings-activities)
- [監査ログの Defender for Endpoint での応答アクション アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-reponse-actions-activities)
- [監査ログ内の Defender for Endpoint におけるロール設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-roles-settings-activities)

### PowerShell スクリプトを使用してイベントを検索する

以下のPowerShellコードスニペットを使ってMicrosoft Defender XDRイベントの検索をOffice 365管理APIに検索できます。 スクリプトはExchange Online PowerShellに接続し、リモートセッションを確立し、統一監査ログで指定されたレコードタイプと日付範囲を検索します。

注:

このスクリプトを実行する前に、必要なレコードタイプの値を特定してください。 レコードの種類の値については、 [監査ログ アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities) の API 列を参照してください。

```PowerShell
$cred = Get-Credential
$s = New-PSSession -ConfigurationName microsoft.exchange -ConnectionUri https://outlook.office365.com/powershell-liveid/ -Credential $cred -Authentication Basic -AllowRedirection 
Import-PSSession $s
Search-UnifiedAuditLog -StartDate 2023/03/12 -EndDate 2023/03/20 -RecordType <ID>
```

注:

レコードの種類の値については、 [監査ログ アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities) の API 列を参照してください。

詳細については、「[PowerShell スクリプトを使用して監査ログを検索する」を](https://learn.microsoft.com/ja-jp/purview/audit-log-search-script)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/move-alert-to-another-incident"} -->
## Microsoft Defenderポータル(Legacy)でアラートをインシデントから別のインシデントへ移動させる - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルでインシデントからアラートをデタッチし、誤った相関関係や見逃した相関関係を修正し、別の (新規または既存の) インシデントにアラートをアタッチして、セキュリティ上の脅威をより効果的に調査および修復する方法について説明します。

Note

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースの体験については、[Microsoft Defenderポータルの「アラートをあるインシデントケースから別の](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case)ケースへ移動する」をご覧ください。

Microsoft Defenderは既に高度な相関メカニズムを使用していますが、特定のアラートが特定のインシデントに属しているかどうかを異なる方法で決定する必要がある場合があります。 このような場合は、あるインシデントからアラートをデタッチし、別のインシデントにアタッチできます。 すべてのアラートはインシデントに属している必要があるため、アラートを別の既存のインシデントにアタッチするか、その場で作成した新しいインシデントにアタッチする必要があります。

この記事では、あるインシデントから別のインシデントにアラートを移動する方法について説明します。

### 前提条件

インシデント間でアラートを移動する前に、以下の権限を持っていることを確認してください:

- ユーザーには、インシデント キューを表示するためのアクセス許可が必要です。
- ユーザーは、インシデント間で移動するすべてのアラートに対する読み取りと書き込みのアクセス許可を持っている必要があります。

### パネルにアクセスしてアラートを移動する

**移動アラートを別のインシデントパネルに**開く方法はたくさんあります。 アラートに対して選択またはアクションを実行できる任意の場所からアクセスできます。 例:

次のいずれかの場所で、行の先頭にあるチェック ボックスをオンにして、1 つ以上のアラートを選択します。 1 つ以上のアラートがマークされると、ツール バー **に [アラートを別のインシデントに移動** ] ボタンが表示されます。

- **インシデント** キュー。 特定のインシデントを展開して、含まれるアラートを表示します。
- インシデント詳細ページの**アラート**タブ。
- **アラート** キュー

また、アラートの詳細ページの詳細パネルには、[アラートを **別のインシデントに移動** する] ボタンが常に表示されます。

### 移動するアラートを選択します

移動したいアラートを選択し、移動パネルを開くには、以下の手順に従ってください:

1. インシデント キュー、 **インシデント** の詳細ページの [ **アラート** ] タブ、 **アラート** キュー、またはアラートの詳細ページを開きます。
2. キュー内の各行の先頭にあるチェックボックスをオンにして、移動する 1 つ以上のアラートを選択します。 1 つ以上のアラートがマークされると、ツール バー **に [アラートを別のインシデントに移動** ] ボタンが表示されます。

    [Image: キューからアラートを選択して別のインシデントに移動するスクリーンショット。]
3. ツール バーから [ **アラートを別のインシデントに移動** する] を選択します。 ポップアップ パネルが開きます。 1 つのアラートのみを選択した場合、パネルには [ **アラートを別のインシデントに移動する**] というラベルが付きます。 2 つ以上のアラートを選択した場合は、[ **複数のアラートを別のインシデントに移動する**] というラベルが付きます。 それ以外の点では、フライアウトパネルは同じです。
4. アラートまたはアラートが別の既存のインシデントに属している場合は、[ **既存のインシデントにリンク**する] を選択します。 それ以外の場合は、[ **新しいインシデントの作成**] を選択します。 アラートはインシデントに属している必要があります。

#### 1 件または複数のアラートを既存のインシデントに移動する

選択したアラートを既存のインシデントに移動するには、次の手順を実行します。

1. [ **既存のインシデントにリンク]** を選択した場合は、選択した直後に新しいテキスト フィールド [ **インシデント名] または [ID**] が表示されます。 アラートを関連付けるインシデントの名前または ID 番号を入力します。 入力すると、使用可能なインシデントの一覧が動的に表示され、入力内容によってフィルター処理されます。 一覧に目的のファイルが表示されたら、それを選択します。

    [Image: アラートを移動する既存のインシデントを選択するスクリーンショット。]
2. [ **コメント** ] フィールドに、アラートを移動する理由を説明するコメントを入力します。

    [Image: アラートを移動する理由を説明するコメントを追加したスクリーンショット。]
3. 事前定義されたオプションのいずれかを選択して、アラートを移動する理由についてフィードバックを入力してください。 フィードバックを提供することは、Microsoftが将来的にアラートの相関性を向上させるのに役立ちます。
4. パネルの下部にある **[保存] を** 選択して移動を実行します。

#### 1 件または複数のアラートを新しいインシデントに移動する

選択したアラートの新しいインシデントを作成するには、次の手順に従います。

1. [ **新しいインシデントの作成**] を選択した場合は、アラートを移動する理由を説明するコメントを入力します。
2. 事前定義されたオプションのいずれかを選択して、アラートを移動する理由についてフィードバックを入力してください。 フィードバックを提供することは、Microsoftが将来的にアラートの相関性を向上させるのに役立ちます。
3. パネルの下部にある **[保存] を** 選択して移動を実行します。

    [Image: アラートを移動する新しいインシデントを選択するスクリーンショット。]

    移動が保存されると、移動したアラートを含む新しいインシデントが作成されます。 インシデントには、アラートまたはアラートの名前に基づいて自動的に名前が付けられます。

### 移動されたアラートのアクティビティ ログ エントリを確認する

アラートがインシデントと関連付けられると、アラートと関連付けられたことを証明するメッセージがインシデントのアクティビティ ログに書き込まれます。 このメッセージは、次のいずれかの状況で書き込まれます。

- アラートが作成され、新しいインシデントまたは既存のインシデントと自動的に関連付けられます。
- アラートは、あるインシデントから別のインシデントに移動されます。 宛先インシデントのログにメッセージが表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/move-alert-to-another-incident-case"} -->
## Microsoft Defenderポータルでアラートを一つのインシデントケースから別のケースへ移動させる - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case
- Service: microsoft-defender / unified-security-operations
- Article date: 2026-07-15
- Summary: Microsoft Defenderポータルでアラートを一つのインシデントケースから別のケースへ移動させ、アラートの相関を修正する方法を学びましょう。

インシデントケースは、アラートの相関をグループ関連アラートの一つのケースにまとめて用います。 アラートが誤ったインシデントケースに関連している場合は、そのアラートを別のインシデントケースに移動させ、分析者が正しい文脈で調査し対応できるようにします。

アラートを移動する際は、その変更を説明するコメントを追加しなければなりません。 また、誤った相関タイプや無関係なエンティティについてMicrosoftにフィードバックを提出することで、アラートの相関性を改善することもできます。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

### Prerequisites

開始する前に次の点を確認します。

- テナントはMicrosoft Defenderポータルにオンボーディングされています。
- Defenderポータルでインシデントケースにアクセスできます。
- **Security Data Manage** の Microsoft Defender 統合 RBAC アクセス許可を所有しています。
- 移動したいアラートと、現在および目的地のインシデントケースの両方にアクセスできます。

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。 アラートは割り当てられたデータソースと範囲に含まれるインシデントケース間でのみ移動可能です。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### アラートを別の事件ケースに移動させる

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 移動したいアラートを含むインシデントケースを開きます。
5. **アーティファクト**の中で**アラート**を選択してください。
6. 移動したいアラートを選択します。
7. 別の **インシデントへの移動**アラートを選択してください。

    [Image: 選択したアラートと、Microsoft Defender ポータル内の別のインシデント アクションへの移動アラートを示すスクリーンショット。]
8. アラートを移動させたいインシデントケースを検索して選択してください。

    [Image: Microsoft Defender ポータル内の別のインシデント ペインへの移動アラートを示すスクリーンショット。]
9. **コメント**欄に、なぜアラートを移動させるのかを説明するコメントを入力してください。
10. 「**この相関変更についてMicrosoftにフィードバックを提出**する」欄で、相関変化に関するフィードバックを提供してください。

    選択できるオプションは次のとおりです。

    - 誤った相関タイプ。
    - 現在の相関関係とは無関係なエンティティたち。
11. **保存**を選びます。

アラートは選択したインシデントケースに移動します。 アラートは元のインシデントケースから削除され、宛先インシデントケース調査コンテキストの一部となります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mssp-access"} -->
## マネージド セキュリティ サービス プロバイダー (MSSP) アクセスを提供する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mssp-access
- Service: defender-xdr
- Article date: 2026-07-02
- Summary: ロールベースのアクセス制御とMicrosoft Entra ID ガバナンスを使用して、マネージド セキュリティ サービス プロバイダー (MSSP) にMicrosoft Defenderへの委任されたアクセス権を付与する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

重要

この記事の手順では、[管理のスコープ内のユーザーごとに](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#how-can-i-license-usage-of-microsoft-entra-id-governance-features-for-business-guests)少なくとも Microsoft Entra ID P2 を必要とする機能を使用します。

マルチテナント委任アクセス ソリューションを実装するには、次の手順を実行します。

1. Microsoft Defender ポータルを使用して Defender for Endpoint の[ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)を有効にし、Microsoft Entra グループに接続します。
2. Microsoft Entra ID ガバナンス内[の外部ユーザーのエンタイトルメント管理](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-external-users)を構成して、アクセス要求とプロビジョニングを有効にします。
3. [Microsoft Myaccess](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-request-approve) でアクセス要求と監査を管理します。

### Microsoft Defender ポータルでMicrosoft Defender for Endpointでロールベースのアクセス制御を有効にする {#enable-role-based-access-controls-in-microsoft-defender-for-endpoint-in-microsoft-365-defender-portal}

1. **顧客Microsoft Entra ID: グループで MSSP リソースのアクセス グループを作成する**

    これらのグループは、Microsoft Defender ポータルの Defender for Endpoint で作成するロールにリンクされています。 これらのアクセスグループを作成するには、顧客のADテナント内で3つのグループを作成します。 この例のアプローチでは、次のグループを作成します。

    - 階層 1 アナリスト
    - 階層 2 アナリスト
    - MSSP アナリスト承認担当者
2. Microsoft Defender ポータルのロールとグループにある Customer Defender for Endpoint で、適切なアクセス レベル用の Defender for Endpoint ロールを作成します。

    顧客向け Microsoft Defender ポータルで RBAC を有効にするには、セキュリティ管理者権限を持つユーザー アカウントで、**アクセス許可 &gt; エンドポイントのロール & グループ &gt; ロール** に移動します。

    [Image: Microsoft Defender ポータルでの MSSP アクセスの詳細]

    次に、MSSP SOC レベルのニーズを満たす RBAC ロールを作成します。 "割り当てられたユーザー グループ" を使用して、作成されたユーザー グループにこれらのロールをリンクします。

    次の 2 つのロールが考えられます。

    - **階層 1 アナリスト** ライブ応答を除くすべてのアクションを実行し、セキュリティ設定を管理します。
    - **階層 2 アナリスト**[ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)に追加された階層 1 の機能。

    詳細については、「 [ロールベースのアクセス制御を使用したポータル アクセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。

### ガバナンス アクセス パッケージを構成する

1. **顧客の Microsoft Entra ID: Identity Governance で MSSP を接続済み組織に追加する**

    MSSP を接続された組織として追加すると、MSSP はアクセスを要求し、そのプロビジョニングを受けることができます。

    MSSPを接続組織として追加するには、顧客ADテナントでIdentity Governance: Connected organizationにアクセスしてください。 新しい組織を追加し、テナント ID またはドメインで MSSP Analyst テナントを検索します。 MSSP アナリスト用に別の AD テナントを作成することをお勧めします。
2. **Customer Microsoft Entra ID: Identity Governance でリソース カタログを作成する**

    リソース カタログは、顧客 AD テナントで作成されたアクセス パッケージの論理コレクションです。

    リソースカタログを作成するには、顧客のADテナントでIdentity Governance: Catalogsにアクセスし、 **新しいカタログ**を追加してください。 この例では、 **MSSP Accesses** と呼びます。

    [Image: Microsoft Defender ポータルの新しいカタログ]

    詳細については、「 [リソースのカタログを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-catalog-create)」を参照してください。
3. **MSSP リソース用のアクセス パッケージを作成する 顧客の Microsoft Entra ID: ID 管理**

    アクセス パッケージは、要求者が承認時に付与する権限とアクセスのコレクションです。

    アクセスパッケージを作成するには、カスタマーADテナントでIdentity Governance: Access Packagesにアクセスし、 **New Access Package**を追加してください。 MSSP 承認者と各アナリスト層のアクセス パッケージを作成します。 たとえば、次の階層 1 アナリスト構成では、次のようなアクセス パッケージが作成されます。

    - 新しい要求を承認するには、AD グループ **MSSP アナリスト承認者** のメンバーが必要です
    - SOC アナリストがアクセス拡張機能を要求できる年次アクセス レビューがある
    - MSSP SOC テナント内のユーザーのみが要求できます
    - アクセスの自動有効期限は 365 日後です

    [Image: Microsoft Defender ポータルの新しいアクセス パッケージの詳細]

    詳細については、「 [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-access-package-create)」を参照してください。
4. **顧客のMicrosoft Entra IDから MSSP リソースへのアクセス要求リンクを提供する: ID ガバナンス**

    マイ アクセス ポータル のリンクは、MSSP SOC アナリストが MSSP アクセス パッケージ経由でアクセスを要求するために使用します。 [マイ アクセス要求] リンクは永続的です。つまり、新しいアナリストのために時間の経過と同時に再利用できます。 アナリストのリクエストは、**MSSPアナリスト承認担当者**の承認待ちキューに追加されます。

    [Image: Microsoft Defender ポータルのアクセス プロパティ]

    [マイ アクセス要求] リンクは、各アクセス パッケージの概要ページにあります。

### MSSP アクセス要求を管理する

1. 顧客または MSSP myaccess でアクセス要求を確認および承認します。

    アクセス要求は、MSSP アナリスト承認者グループのメンバーによって、顧客のマイ アクセスで管理されます。

    アクセスリクエストを確認し承認するには、 `https://myaccess.microsoft.com/@<Customer Domain>`を使ってお客様のmyaccessにアクセスしてください。

    例: `https://myaccess.microsoft.com/@M365x440XXX.onmicrosoft.com#/`
2. UI の [承認] セクションで要求 **を承認** または拒否します。

    この時点で、アナリスト アクセスがプロビジョニングされ、各アナリストは顧客のMicrosoft Defender ポータルにアクセスできる必要があります。

    `https://security.microsoft.com/?tid=<CustomerTenantId>` には、割り当てられたアクセス許可とロールがあります。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->
