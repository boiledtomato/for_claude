# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Cloud Apps (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 34

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/release-note-archive"} -->
## アーカイブの新機能 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/release-note-archive
- Service: defender-for-cloud-apps
- Article date: 2026-06-14
- Summary: この記事では、6 か月前Microsoft Defender for Cloud Appsリリースされたバージョンと機能のリリース ノートを示します。

この記事は、Defender for Cloud Appsの過去のリリースで行われた更新について説明するアーカイブです。 最新の新機能の一覧については、「[Defender for Cloud Appsの新機能](https://learn.microsoft.com/ja-jp/defender-cloud-apps/release-notes)」を参照してください。

### 2025 年 11 月

#### AI エージェント保護 (プレビュー)

Microsoft Defenderは、プロアクティブな露出管理と高度な脅威検出を組み合わせることで、AI エージェントに包括的な保護を提供します。 これは、Microsoft Copilot Studioで作成された AI エージェントを自動的に検出し、AI Foundry をAzureし、監査ログを収集し、疑わしいアクティビティを継続的に監視し、検出とアラートを専用エージェント エンティティと共に XDR インシデントとアラート エクスペリエンスに統合します。

- **Copilot Studio AI エージェント**

    Defender は、Copilot Studio エージェントから Advanced Hunting にデータを取り込み、カスタム クエリを作成し、脅威を事前に検出できるようにします。 また、エージェントのランタイムを監視し、有害または疑わしいアクションをブロックし、XDR インシデントやアラートと完全に統合することで、リアルタイム保護を提供します。

    - **Azure AI Foundry AI エージェント**

        Defender は、エージェントの構成ミスや脆弱性を監視し、潜在的な攻撃パスを特定し、露出管理を通じて実用的なセキュリティに関する推奨事項を提供して、AI のセキュリティ体制を強化します。

詳細については、「 [AI エージェントの保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory)を参照してください。

### 2025 年 9 月

#### Microsoft Copilot Studio AI エージェントのエージェント実行時のリアルタイム保護 (プレビュー)

Microsoft Defenderは、Microsoft Copilot Studioを使用して構築された AI エージェントの実行時にリアルタイム保護を提供します。 この機能は、プロンプトインジェクション攻撃などの疑わしい動作が検出された場合に、実行時にエージェントの応答を自動的にブロックし、Microsoft Defender ポータルで詳細なアラートをセキュリティ チームに通知します。

詳細については、「[Microsoft Copilot Studio AI エージェントのエージェント実行時のリアルタイム保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection)を参照してください。

### 2025 年 7 月

#### 8 つの新しいリージョンで利用可能なアプリ ガバナンス

アプリ ガバナンスは、ブラジル、スウェーデン、ノルウェー、スイス、南アフリカ、韓国、アラブ首長国連邦、アジア太平洋でも利用できるようになりました。 詳細については、「[Microsoft Defender for Cloud Appsのアプリ ガバナンスを有効にする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started)」を参照してください。

#### GCC および Gov のお客様のネットワーク要件を更新しました

現在進行中のセキュリティ強化をサポートし、サービスの可用性を維持するために、Microsoft Defender for Cloud Apps GCC および Gov 環境のお客様向けのファイアウォール構成を更新する必要があります。

サービスの中断を回避するには、 **2025 年 8 月 25 日**までにアクションを実行し、ファイアウォール構成を次のように更新します。

ポート 443 で次の IP 範囲への送信トラフィックを許可します。

- `51.54.53.136/29`
    - `51.54.114.160/29`
    - `62.11.173.176/29`

Azureサービス タグを使用している場合は、ファイアウォール許可リストに`AzureFrontDoor.MicrosoftSecurity`を追加します。

ポート 443 のファイアウォール許可リストに次のエンドポイントを追加します。

- `discoveryresources-cdn-prod.cloudappsecurity.com`

必要な IP アドレスとエンドポイントの完全な一覧については、「 [ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#portal-access)」を参照してください。

### 2025 年 6 月

#### Microsoft Defender for Cloud Appsの "動作" データ型 - 一般提供

**Behaviors** データ型は、一般的な異常に関するアラートを減らし、観察されたパターンが実際のセキュリティ シナリオと一致する場合にのみアラートを表示することで、全体的な脅威検出の精度を高めます。 **ビヘイビアーを**使用して[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)で調査を行い、行動シグナルに基づいてより良い[カスタム検出](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)を構築し、コンテキスト関連の動作をインシデントに自動的に組み込むことの恩恵を受[けることができます](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)。 これにより、より明確なコンテキストが提供され、セキュリティ運用チームがアラートの疲労を軽減し、優先順位を付け、より効率的に対応できます。

詳細については、以下を参照してください:

- [高度なハンティングを使用して動作を調査します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)。
- [TechCommunity ブログ](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/transform-the-way-you-investigate-by-using-behaviors--new-detections-in-xdr-star/3825154)。

#### 新しい動的脅威検出モデル

Microsoft Defender for Cloud Apps新しい動的脅威検出モデルは、絶えず変化する SaaS アプリの脅威環境に継続的に適応します。 この方法により、手動のポリシー更新や再構成を必要とせずに、organizationが最新の検出ロジックで保護されたままになります。 いくつかの従来の異常検出ポリシーは、既にこのアダプティブ モデルにシームレスに移行されており、よりスマートで応答性の高いセキュリティ カバレッジを実現しています。

詳細については、「[Defender for Cloud Apps異常検出ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

### 2025 年 5 月

#### 改訂された Cloud Discovery エグゼクティブサマリー レポート

Cloud Discovery エグゼクティブ サマリー レポートは、最新化されたデザインと合理化された形式で更新されました。 新しいバージョンでは、読みやすさと使いやすさを向上させながら、最も関連性の高い実用的な分析情報に焦点を当て、レポートを 26 ページから 6 ページに減らします。 詳細については、「 [Cloud Discovery エグゼクティブ レポートを生成する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#generate-a-cloud-discovery-executive-report)」を参照してください。

#### 新しいアプリケーションインベントリページがDefender XDRで利用可能になりました

Microsoft Defender XDRの新しい [アプリケーション] ページには、環境全体のすべての SaaS アプリケーションと接続された OAuth アプリケーションの統合されたインベントリが用意されています。 このビューは、アプリケーションの検出、監視、リスク評価を効率化するのに役立ちます。

詳細については、「 [アプリケーション インベントリの概要](https://learn.microsoft.com/ja-jp/defender-cloud-apps/applications-inventory)」を参照してください。

#### SIEM エージェントの可用性Microsoft Defender for Cloud Apps変更

Microsoft Defender ワークロードにわたる継続的な収束プロセスの一環として、[Microsoft Defender for Cloud Apps SIEM エージェント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)は 2025 年 11 月から非推奨になります。

Microsoft Defender for Cloud Apps SIEM エージェントを通じて現在利用可能なデータへの継続性とアクセスを確保するには、次のサポートされている API に移行することをお勧めします。

- アラートとアクティビティについては、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。
- 保護ログオン イベントMicrosoft Entra IDについては、高度なハンティング スキーマの [IdentityLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitylogonevents-table) テーブルに関するページを参照してください。
- Microsoft Graph セキュリティ アラート API については、「[リスト alerts_v2](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。
- Microsoft Defender XDR インシデント API でMicrosoft Defender for Cloud Appsアラート データを表示するには、「[インシデント API とインシデント リソースの種類をMicrosoft Defender XDRする」を](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)参照してください。

詳細なガイダンスについては、「[Defender for Cloud Apps SIEM エージェントからサポートされている API への移行」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-to-supported-api-solutions)参照してください。

#### 新しく改善された Cloud App Catalog ページ

クラウド アプリ カタログ ページは、セキュリティ標準を満たすように改訂されました。 新しい設計には、ナビゲーションの改善が含まれており、クラウド アプリケーションの検出と管理が容易になります。

詳細については、「 [クラウド アプリを検索し、リスク スコアを計算](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)する」を参照してください。

### 2025 年 4 月

#### 2025 年 4 月 29 日までにファイアウォール構成の更新が必要

最適なサービス品質を確保し、一部のサービスの中断を防ぐために、**2025 年 4 月 29 日までに即時アクションを実行**します。 この変更は、IP アドレスまたはAzureサービス タグに基づいて送信トラフィックを制限するファイアウォール許可リストを使用している場合にのみ、organizationに影響します。 次の IP アドレスに対してポート 443 で送信トラフィックを許可するようにファイアウォール規則を更新します。 13.107.229.0/24、13.107.219.0/24、13.107.227.0/24、150.171.97.0/24。 または、2025 年 4 月 28 日までに上記の範囲を反映するように調整される追加の Azure サービス タグ 'AzureFrontDoor.MicrosoftSecurity' として使用することもできます。

- この更新を完了し、2025 年 4 月 29 日までにファイアウォールの許可リストに IP アドレスまたは新しい Azure サービス タグを追加する必要があります。
- この変更は、Microsoft Defender for Cloud Appsの商用顧客にのみ影響します。 Gov US1 または GCC データセンターに接続しているお客様は影響を受けることはありません。\
- 詳細情報: [ネットワーク要件](https://aka.ms/MDANetworkDocs)。

#### OAuth アプリ情報が攻撃パスで使用できるようになりました (プレビュー)

セキュリティ露出管理 プラットフォームには、攻撃パスと攻撃面マップ エクスペリエンスの一部として OAuth アプリケーションが含まれるようになりました。 この強化により、攻撃者が OAuth アプリを悪用して環境内を横方向に移動し、重要な資産にアクセスする方法を視覚化できます。 これらの攻撃パスを特定し、関連するアクセス許可を調査することで、公開を減らし、Microsoft 365 サービスのセキュリティ態勢を向上させることができます。

詳細については、「[Defender for Cloud Appsでの OAuth アプリケーション攻撃パスの調査 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/attack-paths)を参照してください。

#### 高度なハンティングに追加された OAuthAppInfo テーブルDefender XDR (プレビュー)

[OAuthAppInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-oauthappinfo-table) テーブルは高度なハンティングDefender XDR使用できるようになりました。これにより、セキュリティ チームは、可視性を強化して OAuth アプリ関連のメタデータを探索および分析できます。

この表では、Microsoft Entra IDに登録され、Defender for Cloud Apps アプリ ガバナンス機能を通じてアクセスできる Microsoft 365 接続 OAuth アプリケーションの詳細を示します。

#### Defender XDRの [新しいアプリケーション] ページ (プレビュー)

新しい [アプリケーション] ページでは、すべての SaaS アプリケーションと接続された OAuth アプリケーションが 1 つの統合されたインベントリに統合されます。 この一元化されたビューにより、アプリケーションの検出、監視、管理が合理化され、環境全体の可視性と制御が向上します。

ページには、リスク スコア、使用パターン、発行元の検証状態、特権レベルなどの主要な分析情報が表示されます。 これらの分析情報は、リスクの高いアプリケーションやタグ付けされていないアプリケーションをすばやく特定して対処するのに役立ちます。

詳細については、「[アプリケーション インベントリの概要](https://learn.microsoft.com/ja-jp/defender-cloud-apps/applications-inventory)」を参照してください。

### 2025 年 3 月

#### 拡張 ID インベントリ (プレビュー)

[ *資産* ] の [ID] ページが更新され、環境全体の ID の可視性と管理が向上しました。 更新された [ID インベントリ] ページには、次のタブが含まれるようになりました。

- ID: Active Directory 全体の ID、Entra ID の統合ビュー。 この [ID] タブでは、ID の種類やユーザーの情報など、キーの詳細が強調表示されます。
- クラウド アプリケーション アカウント: Defender for Cloud Appsを介して接続されたアプリケーションからのアカウントに関する分析情報を提供し、アカウントのアクセス許可、グループ メンバーシップ、エイリアス、使用中のアプリケーションを調査できます。

詳細については、「 [ID インベントリの詳細](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)、 [クラウド アプリケーション アカウント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/accounts)」を参照してください。

#### "動作" のスコープを Role-Based Access Control する (プレビュー)

Defender for Cloud Appsお客様は、'Behaviors' の Role-Based Access Control (RBAC) スコープを構成できるようになりました。 この新機能により、管理者はアクセス許可をより正確に定義および管理できます。 管理者は、ユーザーがロールと責任に基づいて特定のアプリケーション データに適切なレベルのアクセス権を持っていることを確認できます。 RBAC スコーピングを使用することで、組織はセキュリティ体制を強化し、運用を合理化し、不正アクセスのリスクを軽減できます。

詳細については、以下を参照してください:

- [管理者アクセスの構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)
- [高度なハンティングを使用して動作を調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)

### 2025 年 2 月

#### Microsoft 365 に接続されている OAuth アプリの可視性の強化 - 一般提供

アプリ ガバナンスを使用するユーザー Defender for Cloud Apps、Microsoft 365 に接続されている OAuth アプリの配信元を可視化できます。 外部の配信元を持つアプリをフィルター処理して監視して、そのようなアプリを事前に確認し、organizationのセキュリティ体制を改善できます。

新しい \*Permissions フィルターおよびエクスポート機能を使用すると、Microsoft 365 にアクセスするための特定のアクセス許可を持つアプリをすばやく識別できます。

Microsoft Graph と共に従来の EWS API を使用して、アプリによってアクセスされるデータに関する詳細な分析情報を取得できるようになりました。 データ使用状況分析情報の強化されたカバレッジにより、従来の EWS API を使用して電子メールにアクセスするアプリをより詳細に把握できます。

また、一般的なすべての Microsoft ファースト パーティ API アクセス許可に対する特権レベル機能の範囲も拡大しています。 特権レベル分類の強化されたカバレッジにより、Microsoft 365 にアクセスできるレガシ API やその他の Graph 以外の API に対する強力なアクセス許可を持つアプリを表示および監視できます。

詳細については、 [OAuth アプリに関する詳細な分析情報に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#getting-detailed-information-on-an-app)参照してください。

#### アラート ソースの精度の向上

Microsoft Defender for Cloud Appsは、より正確な情報を提供するためにアラート ソースを強化しています。 この更新プログラムは、新しいアラートにのみ適用され、Microsoft Defender ポータル、高度なハンティング、Graph APIなど、さまざまなエクスペリエンスと API に反映されます。 Microsoft Defender for Cloud Appsは、より正確な情報を提供するためにアラート ソースを強化しています。 この更新プログラムは、新しいアラートにのみ適用され、Microsoft Defender ポータル、高度なハンティング、Graph APIなど、さまざまなエクスペリエンスと API に反映されます。 目標は、アラートの配信元の精度を向上させ、アラートの識別、管理、応答の向上を促進することです。

Defender XDRのさまざまなアラート ソースの詳細については、「Microsoft Defender XDR [でのアラートの調査 - Microsoft Defender XDR |Microsoft Learn](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts?tabs=settings)

#### ネットワーク要件の更新

Microsoft Defender for Cloud Appsによってセキュリティとパフォーマンスが向上しました。 ファイアウォールおよび追加のサード パーティ サービスのネットワーク情報は、新しい標準に準拠するように更新する必要があります。 サービスへの中断のないアクセスを確保するには、2025 年 3 月 16 日までにこれらの変更を適用する必要があります。 Microsoft Defender for Cloud Appsによってセキュリティとパフォーマンスが向上しました。 ファイアウォールおよび追加のサード パーティ サービスのネットワーク情報は、新しい標準に準拠するように更新する必要があります。 サービスへの中断のないアクセスを確保するには、2025 年 3 月 27 日までにこれらの変更を適用する必要があります。

サード パーティ製アプリに接続し、Defender for Cloud Appsを有効にするには、次の IP アドレスを使用します。

| データ センター | IP アドレス | DNS 名 |
| --- | --- | --- |
| US1 | 13.64.26.88, 13.64.29.32, 13.80.125.22, 13.91.91.243, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62, 23.101.201.123, 20.228.186.154 | \*.us.portal.cloudappsecurity.com |
| US2 | 13.80.125.22, 20.36.222.59, 20.36.222.60, 40.74.1.235, 40.74.6.204, 51.143.58.207, 52.137.89.147, 52.183.75.62, 52.184.165.82, 20.15.114.156, 172.202.90.196 | \*.us2.portal.cloudappsecurity.com |
| US3 | 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.90.218.196, 40.90.218.198, 51.143.58.207, 52.137.89.147, 52.183.75.62, 20.3.226.231, 4.255.218.227 | \*.us3.portal.cloudappsecurity.com |
| EU1 | 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.119.154.72, 51.143.58.207, 52.137.89.147, 52.157.238.58, 52.174.56.180, 52.183.75.62, 20.71.203.39, 137.116.224.49 | \*.eu.portal.cloudappsecurity.com |
| EU2 | 13.80.125.22, 40.74.1.235, 40.74.6.204, 40.81.156.154, 40.81.156.156, 51.143.58.207, 52.137.89.147, 52.183.75.62, 20.0.210.84, 20.90.9.64 | \*.eu2.portal.cloudappsecurity.com |
| Gov US1 | 13.72.19.4, 52.227.143.223 | \*.us1.portal.cloudappsecurity.us |
| GCC | 52.227.23.181, 52.227.180.126 | \*.us1.portal.cloudappsecuritygov.com |

**米国政府 GCC High** のお客様:

| - | IP アドレス | DNS 名 |
| --- | --- | --- |
| **セッション コントロール** | US Gov アリゾナ: 52.244.144.65、 52.244.43.90、52.244.43.225、52.244.215.117、52.235.134.195、52.126.54.167、52.126.55.56 US Gov バージニア: 13.72.27.223、 13.72.27.219、13.72.27.220、13.72.27.222、20.141.230.137、52.235.179.167、52.235.184.12 | \*.mcas-gov.us\*.admin-mcas-gov.us |
| **アクセス制御** | US Gov アリゾナ: 52.244.215.83、52.244.212.197、52.127.2.97、52.126.54.254、52.126.55.65 US Gov バージニア: 13.72.27.216、13.72.27.215、52.127.50.130、 52.235.179.123、52.245.252.18、52.245.252.131、52.245.252.191、52.245.253.12、52.245.253.58、52.245.253.229、52.245.254.39、52.245.254.51、5 2.245.254.212、52.245.254.245、52.235.184.112、52.235.184.112 | \*.access.mcas-gov.us\*.access.cloudappsecurity.us |
| **SAML プロキシ** | US Gov アリゾナ: 20.140.49.129、52.126.55.65US Gov バージニア: 52.227.216.80、52.235.184.112 | \*.saml.cloudappsecurity.us |

**米国政府機関 GCC** のお客様:

| - | IP アドレス | DNS 名 |
| --- | --- | --- |
| **セッション コントロール** | US Gov アリゾナ: 52.235.147.86、52.126.49.55、52.126.48.233  US Gov バージニア: 52.245.225.0、52.245.224.229、52.245.224.234、 52.245.224.228、20.141.230.215、52.227.10.254、52.126.48.233、52.227.3.2077 | \*.mcas-gov.ms\*.admin-mcas-gov.ms |
| **アクセス制御** | US Gov アリゾナ: 52.127.2.97、52.235.143.220、52.126.48.233 US Gov バージニア: 52.245.224.235、52.245.224.227、52.127.50.130、 52.245.222.168、52.245.222.172、52.245.222.180、52.245.222.209、52.245.223.38、52.245.223.72、52.245.223.177、52.245.223.181、52.245.223.182、52.245.223.190、23.97.12.140、52.227.3.207 | \*.access.mcas-gov.ms |
| **SAML プロキシ** | US Gov アリゾナ: 52.126.48.233  US Gov バージニア: 52.227.216.80、52.126.48.233、52.227.3.207 | \*.saml.cloudappsecuritygov.com |

IP 範囲を最新の状態に保つには、Microsoft Defender for Cloud Apps サービスの次のAzure サービス タグを参照することをお勧めします。 最新の IP 範囲は、サービス タグにあります。 詳細については、「[AZURE IP 範囲](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview)」を参照してください。

### 2024 年 11 月

#### 内部セッション制御アプリケーションの通知

Enterprise アプリケーション 'Microsoft Defender for Cloud Apps – セッション制御' は、条件付きアクセス アプリ制御サービスによって内部的に使用されます。 このアプリケーションへのアクセスを制限する CA ポリシーがないことを確認します。 すべてのアプリケーションまたは特定のアプリケーションを制限するポリシーの場合は、このアプリケーションが例外として一覧表示されていることを確認するか、ブロックポリシーが意図的であることを確認します。

詳細については、「[サンプル: Defender for Cloud Appsで使用するMicrosoft Entra ID条件付きアクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#sample-create-microsoft-entra-id-conditional-access-policies-for-use-with-defender-for-cloud-apps)」を参照してください。

#### Graph APIのDefender for Cloud Appsサポート (プレビュー)

Defender for Cloud Appsお客様は、Graph APIを介して検出されたアプリに関するデータを照会できるようになりました。 Graph APIを使用してビューをカスタマイズし、[**検出されたアプリ**] ページでフローを自動化します (フィルターを適用して特定のデータを表示するなど)。 API では [、GET](https://learn.microsoft.com/ja-jp/graph/use-the-api) 機能のみがサポートされています。

詳細については、以下を参照してください:

- [Graph APIを使用して検出されたアプリを操作する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps-api-graph)
- [Microsoft Defender for Cloud Appsの Microsoft Graph API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/security-cloudappdiscovery-overview?view=graph-rest-beta&preserve-view=true)

#### 露出管理の SaaS セキュリティ イニシアチブ

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/)は、セキュリティ イニシアチブを使用して特定のセキュリティ領域での露出を追跡する、焦点を絞ったメトリック駆動型の方法[を提供します](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)。 "SaaS セキュリティ イニシアチブ" は、SaaS セキュリティに関連するすべてのベスト プラクティスを 12 個の測定可能なメトリックに分類するための一元的な場所を提供します。 これらのメトリックは、多数のセキュリティに関する推奨事項を効果的に管理および優先順位付けするために役立ちます。 この機能は General Availability (Worldwide) です - MICROSOFT セキュリティ露出管理のデータと機能は現在、米国政府のクラウドでは使用できません (GCC、GCC High、DoD)

詳細については、「 [SaaS セキュリティ イニシアチブ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/saas-security-initiative)」を参照してください。

#### アプリの配信元の可視性 (プレビュー)

アプリ ガバナンスを使用するユーザー Defender for Cloud Apps、Microsoft 365 に接続されている OAuth アプリの配信元を把握できます。 外部の配信元を持つアプリをフィルター処理して監視して、そのようなアプリを事前に確認し、organizationのセキュリティ体制を改善できます。

詳細については、 [OAuth アプリに関する詳細な分析情報に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#getting-detailed-information-on-an-app)参照してください。

#### アクセス許可フィルターとエクスポート機能 (プレビュー)

アプリ ガバナンスを使用するユーザー Defender for Cloud Apps、新しい*アクセス許可*フィルターとエクスポート機能を利用して、Microsoft 365 にアクセスするための特定のアクセス許可を持つアプリをすばやく識別できます。

詳細については、「 [アプリ ガバナンスに関するフィルター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-overview#view-app-insights)」を参照してください。

#### 一般的な Microsoft ファースト パーティ API の特権レベルの可視性 (プレビュー)

アプリ ガバナンスを使用するユーザー Defender for Cloud Apps、一般的なすべての Microsoft ファースト パーティ API アクセス許可の特権レベルを可視化できるようになりました。 特権レベル分類の強化されたカバレッジにより、Microsoft 365 にアクセスできるレガシ API やその他の Graph 以外の API に対する強力なアクセス許可を持つアプリを表示および監視できます。

詳細については、 [アプリ ガバナンスに関する OAuth アプリのアクセス許可に関連する詳細に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#getting-detailed-information-on-an-app)参照してください。

#### EWS API アクセスに関する詳細なデータ使用状況分析情報 (プレビュー)

アプリ ガバナンスを使用するユーザー Defender for Cloud Apps、Microsoft Graph と共にレガシ EWS API を使用してアプリによってアクセスされるデータに関する詳細な分析情報を取得できるようになりました。 データ使用状況分析情報の強化されたカバレッジにより、従来の EWS API を使用して電子メールにアクセスするアプリをより詳細に把握できます。

詳細については、「 [アプリ ガバナンスに関する OAuth アプリ データ使用状況の分析情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#getting-detailed-information-on-an-app)」を参照してください。

### 2024 年 10 月

#### 高度なハンティング CloudAppEvents テーブルの新しい異常データ

Microsoft Defender ポータルで高度なハンティングを使用するユーザー Defender for Cloud Apps、クエリと検出ルールに新しい *LastSeenForUser* 列と *UncommonForUser* 列を利用できるようになりました。 新しい列は、不審に見える **可能性のある一般的でないアクティビティ** をより適切に特定し、より正確なカスタム検出を作成し、発生した疑わしいアクティビティを調査できるように設計されています。

詳細については、「 [Advanced Hunting "CloudAppEvents" データ スキーマ」](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)を参照してください。

#### 高度なハンティング CloudAppEvents テーブルの新しい条件付きアクセス アプリ制御/インライン データ

Microsoft Defender ポータルで高度なハンティングを使用するユーザー Defender for Cloud Apps、クエリと検出ルールに新しい *AuditSource* 列と *SessionData* 列を使用できるようになりました。 このデータを使用すると、アクセスとセッション制御を含む特定の監査ソースと、特定のインライン セッションによるクエリを考慮したクエリが可能になります。

詳細については、「 [Advanced Hunting "CloudAppEvents" データ スキーマ」](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)を参照してください。

#### 高度なハンティング CloudAppEvents テーブルの新しいデータ - OAuthAppId

Microsoft Defender ポータルで高度なハンティングを使用するユーザー Defender for Cloud Apps、クエリと検出ルールに新しい *OAuthAppId* 列を使用できるようになりました。

*OAuthAppId を*使用すると、特定の OAuth アプリケーションを考慮するクエリを使用して、クエリと検出ルールをより正確にします。

詳細については、「 [Advanced Hunting "CloudAppEvents" データ スキーマ」](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)を参照してください。

### 2024 年 9 月

#### ビジネス アプリにアクセスするときにブラウザー内で Microsoft Edge を適用する

Microsoft Edge のブラウザー内保護の機能を理解している管理者は、企業リソースにアクセスするときにユーザーに Microsoft Edge の使用を要求できるようになりました。

主な理由は、Microsoft Edge を使用してセッション制御を回避するための障壁がリバース プロキシ テクノロジよりも高いため、セキュリティです。

詳細については、「 [ビジネス アプリにアクセスするときに Microsoft Edge のブラウザー内保護を適用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#enforce-microsoft-edge-browser-protection-when-accessing-business-apps)」を参照してください。

#### Mural を Defender for Cloud Apps に接続する (プレビュー)

Defender for Cloud Appsは、アプリ コネクタ API を使用した [Mural](https://www.mural.co/) アカウントへの接続をサポートし、organizationの Mural の使用を可視化して制御できるようになりました。

詳細については、以下を参照してください:

- [壁画環境Defender for Cloud Apps保護する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-mural)
- [Microsoft Defender for Cloud Apps を使用してアプリを接続して可視性と制御を実現する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)
- [壁画ヘルプセンター](https://support.mural.co/s/)

#### ブロックされたアクションに関するエンド ユーザーにメールを送信する機能の削除

2024 年 10 月 1 日より、セッション ポリシーによってアクションがブロックされたときにエンド ユーザーに電子メールで通知する機能を中止します。

このオプションを使用すると、ユーザーのアクションがブロックされると、ブラウザー メッセージと電子メール通知の両方が確実に取得されます。

管理者は、新しいセッション ポリシーを作成するときにこの設定を構成できなくなりました。

この設定の既存のセッション ポリシーでは、ブロック アクションが発生してもエンド ユーザーへの電子メール通知はトリガーされません。

エンド ユーザーは引き続きブラウザー経由でブロック メッセージを直接受信し、電子メールによるブロック通知の受信を停止します。

[メールでエンド ユーザーに通知する] オプションのスクリーンショット:

[Image: エンド ユーザーへの電子メールによる通知をブロックする方法のスクリーンショット。]

### 2024 年 8 月

#### 再構成されたDefender for Cloud Appsドキュメント

主要な製品の柱とユース ケースを強調し、Microsoft Defenderドキュメント全体に合わせて、[Microsoft Defender for Cloud Appsドキュメント](https://learn.microsoft.com/ja-jp/defender-xdr)を再構成しました。

各ドキュメント ページの上部と下部にあるフィードバック メカニズムを使用して、Defender for Cloud Appsドキュメントに関するご意見をお寄せください。

#### アクティビティ ログの大規模なエクスポート (プレビュー)

最大 6 か月間または最大 100,000 イベントまでの "アクティビティ ログ" ページからエクスポートするオプションをユーザーに提供することに特化した新しいユーザー エクスペリエンス。

時間範囲やその他のさまざまなフィルターを使用して結果をフィルター処理し、プライベート アクティビティを非表示にすることもできます。

詳細については、「アクティビティを [6 か月前にエクスポートする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries#export-activities-six-months-back)」を参照してください。

### 2024 年 7 月

#### ブロック ページでのカスタム サポート URL の構成と埋め込み (プレビュー)

Cloud Discovery を使用してブロックされているアプリのMicrosoft Defender for Cloud Apps (MDA) ブロック エクスペリエンスをカスタマイズします。

ブロック ページにカスタム リダイレクト URL を設定できます。

- エンド ユーザーを教育し、許容される使用ポリシー organizationリダイレクトするには
- ブロックの例外をセキュリティで保護するための手順についてエンド ユーザーをガイドするには

詳細については、「 [MDA ブロック ページのカスタム URL を構成する」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern#educate-users-when-accessing-blocked-apps--customize-the-block-page)参照してください。

#### macOS ユーザーと新しくサポートされるポリシーに対するブラウザー内保護 (プレビュー)

セッション ポリシーをスコープとする macOS の Microsoft Edge ブラウザー ユーザーが、ブラウザー内保護で保護されるようになりました。

次のセッション ポリシーがサポートされるようになりました。

- 機密ファイルのアップロードをブロックおよび監視する
- ブロックとモニターの貼り付け
- マルウェアのアップロードをブロックおよび監視する
- マルウェアのダウンロードをブロックおよび監視する

ブラウザー [内保護に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)参照してください。

ブラウザー内保護は、Microsoft Edge の最後の 2 つの安定したバージョンでサポートされています (たとえば、最新の Microsoft Edge が 126 の場合、ブラウザー内保護は v126 と v125 に対して機能します)。

[「Microsoft Edge リリース」を](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-release-schedule#microsoft-edge-releases)参照してください。

### 2024 年 6 月

#### クラシック Defender for Cloud Apps ポータルの自動リダイレクト - 一般提供

クラシック Microsoft Defender for Cloud Apps ポータルのエクスペリエンスと機能は、Microsoft Defender ポータルに集約されています。 2024 年 6 月の時点で、クラシック Defender for Cloud Apps ポータルを使用しているすべてのお客様は自動的にMicrosoft Defender XDRにリダイレクトされ、クラシック ポータルに戻すオプションはありません。

詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps)」を参照してください。

#### アプリが条件付きアクセス アプリ制御用に自動的にオンボードされるMicrosoft Entra ID (プレビュー)

これで、条件付きアクセス アプリ制御を使用してアクセス ポリシーまたはセッション ポリシーを作成すると、Microsoft Entra ID アプリが自動的にオンボードされ、ポリシーで使用できるようになります。

アクセス ポリシーとセッション ポリシーを作成するときは、[**自動Azure AD オンボード**]、[Microsoft Entra ID アプリ]、[Microsoft IdP 以外のアプリの**手動オンボード**] の順にフィルター処理してアプリを選択します。

例:

[Image: アクセス ポリシーとセッション ポリシーの新しいアプリ フィルターのスクリーンショット。]

条件付きアクセス アプリ制御を使用するための追加の手順は次のとおりです。

- 条件付きアクセス アプリ制御を使用して制御するアプリのMicrosoft Entra ID**条件付きアクセス ポリシー Defender for Cloud Apps作成**します。
- **Defender for Cloud Appsで動作するように IdP を構成するなど、Microsoft 以外の IdP アプリをオンボードするための手動手順**。

詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Apps条件付きアクセス アプリ制御を使用してアプリを保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)
- [条件付きアクセス アプリ制御プロセス フロー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/conditional-access-app-control-how-to-overview)
- [アクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)
- [セッション ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)

#### macOS でのDefender for Cloud Apps検出 (プレビュー)

Defender for Cloud Appsでは、macOS デバイスでのクラウド アプリ検出とMicrosoft Defender for Endpoint統合がサポートされるようになりました。 Defender for Cloud Appsと Defender for Endpoint は、シームレスなシャドウ IT 可視性と制御ソリューションを提供します。

この機能強化と共に、[**クラウド検出**] ページの **[Win10 エンドポイント ユーザー**] オプションの名前が **Defender で管理されるエンドポイント**に変更されました。

詳細については、以下を参照してください:

- [Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)
- [Microsoft Defender for Endpointによって検出されたアプリを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-investigation)

#### 自動ログ収集でサポートされる AKS (プレビュー)

Microsoft Defender for Cloud Appsログ コレクターでは、レシーバーの種類がされている場合に`Syslog-tls` がサポートされるようになりました。また、Defender for Cloud Appsを使用して継続的なレポートを行う場合は、AKS の自動ログ収集を構成できます。

詳細については、「[Azure Kubernetes Service (AKS) で Docker を使用してログの自動アップロードを構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-kubernetes)する」を参照してください。

#### 高度なハンティング CloudAppEvents テーブルの新しい条件付きアクセス アプリ制御/インライン データ (プレビュー)

Microsoft Defender ポータルで高度なハンティングを使用するユーザー Defender for Cloud Apps、クエリと検出ルールに新しい *AuditSource* 列と *SessionData* 列を使用できるようになりました。 このデータを使用すると、アクセスとセッション制御を含む特定の監査ソースと、特定のインライン セッションによるクエリを考慮したクエリが可能になります。

詳細については、「 [Advanced Hunting "CloudAppEvents" データ スキーマ」](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)を参照してください。

#### 同じアプリの複数のインスタンスに対する SSPM のサポートは一般公開

Defender for Cloud Appsでは、同じアプリの複数のインスタンス間で SaaS セキュリティポスチャ管理 (SSPM) がサポートされるようになりました。 たとえば、Okta のインスタンスが複数ある場合は、各インスタンスに対してセキュリティ スコアの推奨事項を個別に構成できます。 各インスタンスは、[ **アプリ コネクタ** ] ページに個別の項目として表示されます。 例:

[Image: [セキュリティ スコアの有効化] の推奨事項オプションのスクリーンショット。]

詳細については、「 [SaaS セキュリティ体制管理 (SSPM)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)を参照してください。

### 2024 年 5 月

#### Microsoft Defender ポータルのDefender for Cloud Apps - 一般提供およびリダイレクトに関する事前通知

Microsoft Defender ポータルのDefender for Cloud Appsエクスペリエンスは一般公開されており、クラシック ポータルからの自動リダイレクトはすべての顧客に対して既定でオンになっています。

2024 年 6 月 16 日より、リダイレクトトグルは使用できなくなります。 以降、クラシック Microsoft Defender for Cloud Apps ポータルにアクセスするすべてのユーザーは、オプトアウトするオプションを使用せず、Microsoft Defender ポータルに自動的に再ルーティングされます。

この変更に備えて、クラシック ポータルを引き続き使用しているお客様は、Microsoft Defender ポータルに操作を移動することをお勧めします。 詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-security-center-defender-cloud-apps)」を参照してください。

#### メインのMicrosoft Defender XDR設定でプレビュー オプションを有効にする (プレビュー)

プレビューのお客様は、プレビュー機能の設定を他のMicrosoft Defender XDRプレビュー機能と共に管理できるようになりました。

[**設定] &gt; Microsoft Defender XDR &gt; [全般] &gt; [プレビュー**] を選択して、必要に応じてプレビュー機能のオンとオフを切り替えます。 例:

[Image: [プレビュー機能のMicrosoft Defender XDR設定] ページのスクリーンショット。]

プレビュー機能をまだ使用していないお客様は、[ **設定] &gt; [クラウド アプリ] &gt; [System &gt; Preview 機能]** の下にレガシ設定が引き続き表示されます。

詳細については、「[Microsoft Defender XDR プレビュー機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/preview)」を参照してください。

#### 政府機関向けクラウドで利用できるアプリ ガバナンス

Defender for Cloud Appsのアプリ ガバナンス機能は、政府機関向けクラウドで使用できるようになりました。 詳細については、以下を参照してください:

- [Microsoft Defender for Cloud Appsでのアプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)
- [米国政府機関向けサービスのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-gcc)

### 2024 年 4 月

#### Microsoft Defender ポータルからデータ暗号化を有効にする

これで、Microsoft Defender ポータルの **[設定]** 領域からデータ暗号化を有効にすることで、保存データDefender for Cloud Apps独自のキーで暗号化するプロセスを完了できます。

この機能は、クラシック Microsoft Defender for Cloud Apps ポータルで制限され、Microsoft Defender ポータルからのみ使用できるようになりました。

詳細については、「[保存Defender for Cloud Appsデータを独自のキーで暗号化する (BYOK)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ems-cloud-app-security-govt-service-byok)を参照してください。

### 2024 年 3 月

#### 新しいログ コレクター バージョンがリリースされました

最新の脆弱性修正を含む新しいバージョンのログ コレクターをリリースしました。 新しいバージョンが `columbus-0.272.0-signed.jar`され、イメージ名が `mcaspublic.azurecr.io/public/mcas/logcollector`され、タグが `latest/0.272.0`。

変更には、次のような依存関係のアップグレードが含まれます。

- amazon-corretto
- Ubuntu
- libssl
- oauthlib
- logback
- setuptools

詳細については、「 [高度なログ コレクター管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/log-collector-advanced-management#update-the-log-collector-version)」を参照してください。

#### ポッドマンは自動ログ収集でサポートされています (プレビュー)

ログ コレクター Microsoft Defender for Cloud Apps [Podman](https://docs.podman.io/en/latest/) がサポートされるようになりました。また、Defender for Cloud Appsを使用して継続的なレポートを行う場合は、Podman で自動ログ収集を構成できます。

自動ログ収集は、複数のオペレーティング システムで Docker コンテナーを使用してサポートされます。 RHEL バージョン 7.1 以降を使用する Linux ディストリビューションの場合は、コンテナーのランタイム システムとして Podman を使用する必要があります。

詳細については、「 [Podman を使用してログの自動アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-linux-podman)」を参照してください。

#### 高度なハンティング CloudAppEvents テーブルの新しい異常データ (プレビュー)

Microsoft Defender ポータルで高度なハンティングを使用するユーザー Defender for Cloud Apps、クエリと検出ルールに新しい *LastSeenForUser* 列と*UncommonForUser* 列を使用できるようになりました。 このデータを使用すると、誤検知を除外し、異常を見つけるのに役立ちます。

詳細については、「 [Advanced Hunting "CloudAppEvents" データ スキーマ」](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)を参照してください。

#### Microsoft 365 のMicrosoft Copilotの新しい脅威検出

Defender for Cloud Appsでは、Microsoft 365 コネクタを使用した Microsoft 365 のMicrosoft Copilotでの危険なユーザー アクティビティに対する新しい検出が提供されるようになりました。

- 関連するアラートは、他のMicrosoft Defender XDRアラートと共にMicrosoft Defender ポータルに表示されます。
- Microsoft 365 アクティビティの Copilot は、Defender for Cloud Apps アクティビティ ログで入手できます。
- Microsoft Defender ポータルの **[高度なハンティング**] ページでは、Microsoft 365 の Copilot アクティビティは**、CloudAppEvents** テーブルの **Microsoft 365 アプリケーションのMicrosoft Copilot**にあります。

詳細については、以下を参照してください:

- [Microsoft Copilot for Microsoft 365 の使用を開始](https://learn.microsoft.com/ja-jp/microsoft-365-copilot/microsoft-365-copilot-setup)
- [microsoft 365 環境の保護に役立つDefender for Cloud Apps方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365)
- [Microsoft Defender XDRでアラートを調査する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts)
- [Defender for Cloud Apps アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)
- [高度な追求を使用して脅威を積極的に追求する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)
- [高度なハンティング スキーマの CloudAppEvents テーブル](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)

#### Microsoft Edge for Business ユーザーのモーション保護のデータ (プレビュー)

Microsoft Edge for Businessを使用し、セッション ポリシーの対象となるユーザー Defender for Cloud Apps、ブラウザー内から直接保護されるようになりました。 ブラウザー内保護により、プロキシの必要性が減り、セキュリティと生産性の両方が向上します。

保護されたユーザーは、待機時間やアプリの互換性の問題がなく、より高いレベルのセキュリティ保護を使用して、クラウド アプリでスムーズなエクスペリエンスを実現します。

ブラウザー内保護は既定で有効になり、2024 年 3 月の初めからテナント間で段階的にロールアウトされています。

詳細については、「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」、Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)[条件付きアクセス アプリ制御を使用したアプリの保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)、[およびセッション ポリシーに関する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)ページを参照してください。

#### Microsoft Defender ポータルのDefender for Cloud Appsが、すべてのDefender for Cloud Appsロールで使用できるようになりました

Microsoft Defender ポータルのDefender for Cloud Apps エクスペリエンスは、以前に制限されていた次のロールを含むすべてのDefender for Cloud Appsロールで使用できるようになりました。

- App/Instance 管理者
- ユーザー グループ管理者
- Cloud Discovery グローバル管理者
- Cloud Discovery レポート管理者

詳細については、「[Defender for Cloud Appsの組み込み管理者ロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins#built-in-admin-roles-in-defender-for-cloud-apps)」を参照してください。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急シナリオに限定する必要があります。

### 2024 年 2 月

#### 一般提供における接続アプリの追加に対する SSPM のサポート

Defender for Cloud Appsでは、発生する可能性のあるリスクを防ぐために、SaaS アプリケーションのセキュリティに関する推奨事項が提供されます。 これらの推奨事項は、アプリケーションへのコネクタを使用すると、Microsoft セキュア スコア を介して表示されます。

Defender for Cloud Appsでは、次のアプリを含めることで、SSPM サポートが一般公開されるようになりました。

- [Atlassian](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-atlassian)
- [Dropbox](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-dropbox)
- [Zendesk](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-zendesk)

SSPM は、一般提供で [Google ワークスペース](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-google-workspace) でもサポートされるようになりました。

注:

これらのアプリのいずれかにコネクタが既にある場合は、セキュリティ スコアのスコアがそれに応じて自動的に更新される可能性があります。

詳細については、以下を参照してください:

- [SaaS セキュリティ体制管理 (SSPM)](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [ユーザー、アプリ ガバナンス、セキュリティ構成の可視性](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#user-app-governance-and-security-configuration-visibility)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

#### 資格情報アクセスと横移動に関する新しいアプリ ガバナンス アラート

アプリ ガバナンスのお客様に対して、次の新しいアラートが追加されました。

- [成功しない複数の失敗した KeyVault 読み取りアクティビティを開始するアプリケーション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-anomaly-detection-alerts#application-initiating-multiple-failed-keyvault-read-activity-with-no-success)
- [MS Graph または Exchange Web サービスを主に使用している休止状態の OAuth アプリは、最近、Azure Resource Managerワークロードにアクセスしているのが見られました](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-anomaly-detection-alerts#dormant-oauth-app-predominantly-using-ms-graph-or-exchange-web-services-recently-seen-to-be-accessing-arm-workloads)

詳細については、「[Microsoft Defender for Cloud Appsのアプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)」を参照してください。

### 2024 年 1 月

#### 同じアプリの複数のインスタンスに対する SSPM のサポート (プレビュー)

Defender for Cloud Appsでは、同じアプリの複数のインスタンス間で SaaS セキュリティポスチャ管理 (SSPM) がサポートされるようになりました。 たとえば、AWS のインスタンスが複数ある場合は、各インスタンスに対してセキュリティスコアの推奨事項を個別に構成できます。 各インスタンスは、[ **アプリ コネクタ** ] ページに個別の項目として表示されます。 例:

[Image: [セキュリティ スコアの有効化] の推奨事項オプションのスクリーンショット。]

詳細については、「 [SaaS セキュリティ体制管理 (SSPM)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)を参照してください。

#### セッション ポリシーでのアップロードを制御できるファイルの数に関する制限が削除されました (プレビュー)

セッション ポリシーでは、100 を超えるファイルを含むフォルダーのアップロードに対する制御がサポートされるようになりました。アップロードに含めることができるファイルの数に制限はありません。

詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)」を参照してください。

#### クラシック Defender for Cloud Apps ポータルの自動リダイレクト (プレビュー)

クラシック Microsoft Defender for Cloud Apps ポータルのエクスペリエンスと機能は、Microsoft Defender ポータルに集約されています。 2024 年 1 月 9 日の時点で、プレビュー機能を備えたクラシック Defender for Cloud Apps ポータルを使用しているお客様は自動的にMicrosoft Defender XDRにリダイレクトされ、クラシック ポータルに戻すオプションはありません。

詳細については、以下を参照してください:

- [Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps)
- [Microsoft Defender XDR プレビュー機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/preview)

### 2023 年 12 月

#### ポータル アクセスと SIEM エージェント接続用の新しい IP アドレス

ポータル アクセスと SIEM エージェント接続に使用される IP アドレスが更新されました。 サービスが完全に機能し続けるために、新しい IP をファイアウォールの許可リストに追加してください。 詳細については、以下を参照してください:

- [ポータル アクセス ネットワークの要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#portal-access)
- [SIEM エージェント接続ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#siem-agent-connection)

#### 初期スキャンのバックログ期間のアラインメント

新しいアプリをDefender for Cloud Appsに接続した後、初期スキャンのバックログ期間を調整しました。 次のアプリ コネクタはすべて、最初のスキャン バックログ期間が 7 日間です。

- [Dropbox](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-dropbox)
- [Salesforce](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-salesforce)
- [ServiceNow](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-servicenow)
- [Okta](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-okta)

詳細については、「[アプリを接続して、Microsoft Defender for Cloud Appsで可視性と制御を取得](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)する」を参照してください。

#### より多くの接続済みアプリに対する SSPM のサポート

Defender for Cloud Appsでは、発生する可能性のあるリスクを防ぐために、SaaS アプリケーションのセキュリティに関する推奨事項が提供されます。 これらの推奨事項は、アプリケーションへのコネクタを使用すると [、Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/tvm-security-recommendation) を介して表示されます。

Defender for Cloud Appsでは、次のアプリを含めることで SSPM のサポートが強化されました。(プレビュー)

- [Atlassian](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-atlassian)
- [Dropbox](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-dropbox)
- [NetDocuments](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-netdocuments)
- [職場](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workplace)
- [Zendesk](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-zendesk)

SSPM は、一般提供で [Google ワークスペース](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-google-workspace) でもサポートされるようになりました。

注:

これらのアプリのいずれかにコネクタが既にある場合は、セキュリティ スコアのスコアがそれに応じて自動的に更新される可能性があります。

詳細については、以下を参照してください:

- [SaaS セキュリティ体制管理 (SSPM)](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)
- [ユーザー、アプリ ガバナンス、セキュリティ構成の可視性](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#user-app-governance-and-security-configuration-visibility)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 2023 年 11 月

#### アプリケーション証明書のローテーションをDefender for Cloud Appsする

Defender for Cloud Appsアプリケーション証明書をローテーションする予定です。 以前にレガシ証明書を明示的に信頼していて、現在、新しいバージョンの Java Development Kit (JDK) で SIEM エージェントが実行されている場合は、新しい証明書を信頼して SIEM エージェント サービスを継続する必要があります。 アクションは必要ない可能性もありますが、次のコマンドを実行して検証することをお勧めします。

1. コマンド ライン ウィンドウで、次のように Java インストールの bin フォルダーに切り替えます。

    ```powershell
    cd "C:\Program Files (x86)\Java\jre1.8.0_291\bin"
    ```
2. 次のコマンドを実行します。

    ```powershell
    keytool -list -keystore ..\lib\security\cacerts
    ```
3. 次の 4 つのエイリアスが表示される場合は、以前に証明書を明示的に信頼しており、アクションを実行する必要があることを意味します。 これらのエイリアスが存在しない場合は、アクションは必要ありません。

    - *azuretls01crt*
    - *azuretls02crt*
    - *azuretls05crt*
    - *azuretls06crt*

アクションが必要な場合は、証明書が完全にローテーションされた後に問題を防ぐために、新しい証明書を既に信頼することをお勧めします。

詳細については、 [Java の新しいバージョンに関するトラブルシューティング ガイドに関する記事](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-siem#issue-with-new-versions-of-java) を参照してください。

#### Microsoft Defender for Cloud での CSPM サポート

Microsoft Defender XDRへの継続的なMicrosoft Defender for Cloud Apps収束により、クラウド セキュリティ体制管理 (CSPM) 接続は、Microsoft Defender for Cloud を介して完全にサポートされます。

最新の CSPM 機能を取得するには、Azure、AWS、および Google Cloud Platform (GCP) 環境を cloud のMicrosoft Defenderに接続することをお勧めします。

詳細については、以下を参照してください:

- [Microsoft Defender for Cloud とは](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)
- Defender for [Cloud でのクラウド セキュリティ体制管理 (CSPM)](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-cloud-security-posture-management)
- [Azure サブスクリプションを](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/connect-azure-subscription) Microsoft Defender for Cloud に接続する
- [AWS アカウントを Cloud のMicrosoft Defenderに接続する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-aws)
- [GCP プロジェクトを Microsoft Defender for Cloud に接続する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-gcp)

注:

[従来の Defender for Cloud Apps ポータル](https://learn.microsoft.com/ja-jp/defender-cloud-apps/classic-cas-compliance-trust)を引き続き使用しているお客様には、Azure、AWS、GCP 環境の[セキュリティ構成評価](https://learn.microsoft.com/ja-jp/defender-cloud-apps/classic-security-config)が表示されなくなります。

#### 管理者ユーザーのテスト モード (プレビュー)

管理者ユーザーは、最新のDefender for Cloud Appsリリースがすべてのテナントに完全にロールアウトされる前に、今後のプロキシバグ修正をテストすることをお勧めします。 これを行うために、Defender for Cloud Appsは、**管理表示**ツール バーから使用できるテスト モードを提供するようになりました。

テスト モードの場合、管理者ユーザーのみがバグ修正で提供された変更に公開されます。 他のユーザーに影響はありません。 新しい修正プログラムに関するフィードバックを Microsoft サポート チームに送信して、リリース サイクルを高速化することをお勧めします。

新しい修正プログラムのテストが完了したら、テスト モードをオフにして通常の機能に戻ります。

たとえば、次の図は、ブラウザーで使用されている OneNote の上に配置された**、管理ビュー** ツール バーの新しい **[テスト モード**] ボタンを示しています。

[Image: 新しい [テスト モード] ボタンのスクリーンショット。]

詳細については、「[管理表示ツール バーとテスト モードを使用した診断とトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#diagnose-and-troubleshoot-with-the-admin-view-toolbar)」を参照してください。

#### ジェネレーティブ AI 用の新しいクラウド アプリ カタログ カテゴリ

Defender for Cloud Apps アプリ カタログでは、Microsoft Bing Chat、Google Bard、ChatGPT などの大規模言語モデル (LLM) アプリ用の新しい **Generative AI** カテゴリがサポートされるようになりました。 この新しいカテゴリと共に、Defender for Cloud Appsは何百もの生成 AI 関連アプリをカタログに追加し、organizationで生成 AI アプリがどのように使用されているかを可視化し、安全に管理できるようにします。

[Image: 新しい Generative AI カテゴリのスクリーンショット。]

たとえば、Defender for Cloud Appsの [Defender for Endpoint との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)を使用して、ポリシーに基づいて特定の LLM アプリの使用を承認またはブロックすることができます。

詳細については、「 [クラウド アプリを検索し、リスク スコアを計算](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)する」を参照してください。

#### Defender for Endpoint を使用したシャドウ IT イベントの追加の一般提供

Defender for Cloud Apps、ネットワーク プロキシと同じ環境で動作している Defender for Endpoint デバイスから検出されたシャドウ IT ネットワーク イベントを一般公開で検出できるようになりました。

詳細については、「エンドポイントが[ネットワーク プロキシの背後にあるときに Defender for Endpoint 経由でアプリを検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-investigation#discover-apps-via-defender-for-endpoint-when-the-endpoint-is-behind-a-network-proxy)」と「[Microsoft Defender for Endpointを統合する」を参照](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)してください。

### 2023 年 10 月

#### 一般提供への自動リダイレクトMicrosoft Defender XDR

これで、リダイレクトは一般公開されているため、すべての顧客がクラシック Microsoft Defender for Cloud Apps ポータルからMicrosoft Defender XDRに自動的にリダイレクトされます。 管理者は、クラシック Defender for Cloud Apps ポータルを引き続き使用するために、必要に応じてリダイレクト設定を更新できます。

Microsoft Defender XDR内のDefender for Cloud Appsを統合すると、ユーザー、アプリ、データに対する脅威を検出、調査、軽減するプロセスが合理化され、1 つのウィンドウから 1 つの XDR システムで多くのアラートとインシデントを確認できます。

詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps#redirection-from-the-classic-microsoft-defender-for-cloud-apps-portal-to-microsoft-defender-xdr)」を参照してください。

### 2023 年 9 月

#### シャドウ IT イベントのその他の検出 (プレビュー)

Defender for Cloud Apps、ネットワーク プロキシと同じ環境で動作している Defender for Endpoint デバイスから検出されたシャドウ IT ネットワーク イベントを検出できるようになりました。

詳細については、「[エンドポイントがネットワーク プロキシ (プレビュー) の背後にあるときに Defender for Endpoint 経由でアプリを検出する」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-investigation#discover-apps-via-defender-for-endpoint-when-the-endpoint-is-behind-a-network-proxy)および「[Microsoft Defender for Endpointを統合する」を参照](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)してください。

#### CloudAPPEvents テーブルでサポートされる継続的な NRT 頻度 (プレビュー)

Defender for Cloud Apps[では、CloudAppEvents](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-detection-rules#continuous-nrt-frequency) テーブルを使用した検出ルールの**継続的 (NRT) 頻度**がサポートされるようになりました。

カスタム検出を継続的 (NRT) 頻度で実行するように設定すると、脅威をより迅速に特定するorganizationの能力を向上させることができます。 詳細については、「 [カスタム検出ルールの作成と管理](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-detection-rules)」を参照してください。

### 2023 年 8 月

#### セキュリティ スコア (プレビュー) の新しいセキュリティに関する推奨事項

Microsoft セキュア スコア の改善アクションとして、新しいMicrosoft Defender for Cloud Apps推奨事項が追加されました。 詳細については、「[Microsoft セキュア スコア と Microsoft セキュア スコア の新機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score-whats-new)」を参照してください。

#### Microsoft 365 コネクタの更新プログラム

Defender for Cloud Appsの Microsoft 365 コネクタに対して、次の更新が行われました。

- (プレビュー)新しい [CIS ベンチマーク](https://www.cisecurity.org/cis-benchmarks) のセキュリティに関する推奨事項を使用して SSPM サポートを更新しました。
- CIS ベンチマークと一致するように、既存の推奨事項の名前を調整しました。

関連データを表示するには、Microsoft 365 コネクタが構成されていることを確認します。 詳細については、「[Microsoft 365 をMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-office-365)」を参照してください。

### 2023 年 7 月

#### ログ コレクター バージョン 0.255.0

Defender for Cloud Appsは、*amazon-corretto* と *openssl* の依存関係の更新など、Defender for Cloud Apps ログ コレクター バージョン 0.255.0 をリリースしました。

新しいバージョンのファイル名は`columbus-0.255.0-signed.jar`され、イメージ名は `mcaspublic.azurecr.io/public/mcas/logcollector` タグで`latest/0.255.0`されます。

ログ コレクターを更新するには、環境内のログ コレクターを停止し、現在のイメージを削除し、新しいイメージをインストールし、証明書を更新してください。

詳細については、「 [高度なログ コレクター管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/log-collector-advanced-management)」を参照してください。

#### ServiceNow コネクタでユタバージョンがサポートされるようになりました

Defender for Cloud Apps ServiceNow コネクタで ServiceNow *ユタ*バージョンがサポートされるようになりました。 詳細については、「[ServiceNow をMicrosoft Defender for Cloud Appsに接続する」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)参照してください。

#### Google ワークスペース コネクタの更新

Google ワークスペース コネクタでは、次がサポートされるようになりました。

- (プレビュー)SaaS セキュリティポスチャ管理 (SSPM) ツールを使用すると、理想的なアプリ構成と比較して SaaS アプリの姿勢の構成ミスを可視化できます。 SSPM 機能は、各プラットフォームのセキュリティエキスパートである必要なく、侵害や攻撃のリスクを事前に軽減するのに役立ちます。
- **[多要素認証を有効にする]** コントロール。 関連データを表示するには、Google ワークスペース コネクタが構成されていることを確認します。

詳細については、「[Google ワークスペースをMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-google-workspace)」を参照してください。

#### 開いているアプリ コネクタ プラットフォームを使用したカスタム コネクタ (プレビュー)

Defender for Cloud Appsの新しいコードレスでオープンなアプリ コネクタ プラットフォームは、SaaS ベンダーが SaaS アプリ用のアプリ コネクタを作成するのに役立ちます。

Defender for Cloud Apps コネクタを作成して、顧客の SaaS エコシステム全体でアプリ セキュリティ機能を拡張し、データを保護し、リスクを軽減し、SaaS の全体的なセキュリティ体制を強化します。

詳細については、「[Microsoft Defender for Cloud Apps開いているアプリ コネクタ プラットフォーム](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connector-platform)」を参照してください。

#### Asana と Miro 用の新しいアプリ コネクタ (プレビュー)

Defender for Cloud Appsでは Asana と Miro の組み込みアプリ コネクタがサポートされるようになりました。これはどちらも、organizationに重要なデータを保持する可能性があるため、悪意のあるアクターのターゲットになります。 これらのアプリをDefender for Cloud Appsに接続して、機械学習ベースの異常検出を使用して、ユーザーのアクティビティと脅威検出に関する分析情報を改善します。

詳細については、以下を参照してください:

- [Asana を保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-asana)
- [Miro を保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-miro)

#### セッションとアクセス ポリシーの統合

Defender for Cloud Appsでは、セッション ポリシーとアクセス ポリシーの両方の操作が簡略化されるようになりました。 以前は、Exchange、Teams、Gmail などのホスト アプリのセッションまたはアクセス ポリシーを作成するには、SharePoint、OneDrive、Google ドライブなどの関連リソース アプリに対して別のポリシーを作成する必要があります。 2023 年 7 月 11 日以降、ホストされているアプリに対して 1 つのポリシーのみを作成する必要があります。

詳細については、以下を参照してください:

- [ポリシーを使用したクラウド アプリの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)
- [Microsoft Defender for Cloud Appsのアクセス ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)
- [セッション ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)

#### Microsoft Defender XDR への自動リダイレクト (プレビュー)

プレビュー機能を使用しているお客様は、クラシック Microsoft Defender for Cloud Apps ポータルからMicrosoft Defender XDRに自動的にリダイレクトされるようになりました。 管理者は、クラシック Defender for Cloud Apps ポータルを引き続き使用するために、必要に応じてリダイレクト設定を更新できます。

詳細については、「[アカウントをMicrosoft Defender for Cloud AppsからMicrosoft Defender XDRにリダイレクトする](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-mda-redirection)」を参照してください。

### 2023 年 6 月

注:

2023 年 6 月以降、アプリ ガバナンスの更新プログラムが、クラウド機能の他のMicrosoft Defenderと共に一覧表示されます。 以前のリリースの詳細については、「[Defender for Cloud Appsへのアプリ ガバナンス アドオンの新機能」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-whats-new)参照してください。

#### アクセスとセッション制御用の新しい IP アドレス

アクセスおよびセッション制御サービスに使用される IP アドレスが更新されました。 サービスが完全に機能し続けるために、ファイアウォールの許可リストを適切に更新してください。 新しく追加されたアドレスは次のとおりです。

| データ センター | パブリック IP |
| --- | --- |
| **ブラジル南部** | 191.235.54.192, 191.235.58.85, 191.235.59.0, 191.235.58.255, 191.235.58.203, 191.235.57.180, 191.235.58.56, 191.235.58.201, 20.206.229.223, 191.235.55.73, 20.206.75.66, 20.226.100.200, 20.206.231.146, 104.41.37.185 |
| **米国西部 3** | 20.14.38.222, 20.14.38.249, 20.150.153.126, 20.150.157.146, 20.150.157.211, 20.150.152.101, 20.106.80.235, 20.106.81.123, 20.150.158.183, 20.150.153.110, 20.118.150.70, 20.118.145.8, 20.150.143.88, 20.125.76.39, 20.106.103.34, 20.163.100.176 |
| **北ヨーロッパ** | 20.166.182.165, 20.166.182.171, 20.166.182.163, 20.166.182.193, 4.231.129.248, 20.54.22.195, 4.231.129.246, 20.67.137.212, 40.127.131.206, 20.166.182.159, 20.166.182.182, 68.219.99.39, 20.166.182.204, 68.219.99.63 |
| **カナダ中部** | 20.175.151.201, 20.175.142.34, 20.175.143.233, 4.205.74.15, 20.175.142.19, 20.175.142.143, 20.175.140.191, 20.175.151.166, 20.175.140.185, 20.175.143.220, 20.175.140.128, 20.104.25.35, 4.205.74.7, 20.220.128.26 |
| **東アジア** | 20.195.89.186, 20.195.89.213, 20.195.89.128, 20.195.89.62, 20.195.89.219, 20.239.27.66, 20.239.26.193, 20.195.89.72, 20.195.89.166, 20.195.89.56, 20.187.114.178, 20.239.119.245, 20.205.119.72, 20.187.116.207 |
| **オーストラリア南西部** | 20.211.237.204, 20.92.29.167, 4.198.154.86, 4.198.66.117, 4.198.66.135, 20.11.210.40, 4.198.66.90, 20.92.8.154, 4.198.66.105, 4.198.66.78, 20.190.102.146, 4.198.66.126, 4.198.66.94, 4.198.66.92 |
| **インド中部** | 20.219.226.117, 20.204.235.50, 20.235.81.243, 20.204.235.230, 20.219.226.224, 20.204.236.111, 20.204.236.147, 20.204.236.213, 20.204.236.115, 20.204.236.74, 20.204.236.17, 20.235.115.136, 20.219.218.134, 20.204.251.239, 4.224.61.207 |
| **東南アジア** | 20.24.14.233 |
| **フランス中部** | 20.74.115.131, 20.74.94.109, 20.111.40.153, 20.74.94.42, 20.74.94.220, 51.103.31.141, 20.74.95.102, 20.74.94.113, 51.138.200.138, 20.74.94.139, 20.74.94.136, 51.103.95.227, 20.74.114.253, 20.74.94.73 |
| **西ヨーロッパ** | 20.76.199.12, 20.160.197.20, 20.76.199.126, 20.76.198.169, 20.4.196.150, 20.76.199.32, 13.69.81.118, 20.76.151.201, 20.76.199.49, 20.76.198.36, 20.76.199.14, 20.76.198.91, 20.93.194.151, 20.229.66.63 |
| **英国西部** | 20.90.53.127, 51.142.187.141, 20.68.122.206, 20.90.53.162, 20.90.53.126, 20.90.50.109, 20.90.53.132, 20.90.53.133, 20.68.124.199, 20.90.49.200, 51.142.187.196, 20.254.168.148, 51.137.144.240, 20.90.50.115 |
| **米国東部** | 40.117.113.165, 20.168.249.164, 172.173.135.148, 52.142.27.43, 20.237.22.163, 20.121.150.131, 20.237.18.20, 20.237.16.199, 20.237.16.198, 20.237.23.162, 20.124.59.116, 20.237.18.21, 20.124.59.146, 20.237.22.162 |

詳細については、「[ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements)」を参照してください。

#### Defender for Cloud Apps ライセンスの一部としてアプリ ガバナンスを利用できるようになりました

アプリ ガバナンスは、[Microsoft Defender for Cloud Apps ライセンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started#licensing)の一部として含まれるようになり、アドオン ライセンスは不要になりました。

Microsoft Defender ポータルで、[**設定] &gt; [クラウド アプリ] &gt; [アプリ ガバナンス] &gt; [サービスの状態**] に移動して、使用可能な場合はアプリ ガバナンスを有効にするか、待機リストにサインアップします。

アプリ ガバナンス アドオンの試用版ライセンスの既存の所有者は、切り替えを有効にし、アプリ ガバナンス アクセスを保持するために **、2023 年 7 月 31 日** まで持っています。

詳細については、以下を参照してください:

- [Microsoft Defender XDRでのアプリ ガバナンスのDefender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)
- [Microsoft Defender for Cloud Appsのアプリ ガバナンスを有効にします](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started)。

#### アプリ ガバナンス OAuth の収束

アプリ ガバナンスを有効にしたお客様のために、アプリ ガバナンスのすべての OAuth アプリの監視とポリシー適用機能を統合しました。

Microsoft Defender ポータルでは、もともと **[クラウド アプリ] &gt; [アプリ ガバナンス] で OAuth アプリ**のすべての機能をマージしました。ここでは、すべての OAuth アプリを 1 つのウィンドウで管理できます。

詳細については、「 [アプリを表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)」を参照してください。

#### OAuth アプリ アクティビティのハンティング エクスペリエンスの強化

アプリ ガバナンスにより、より深い OAuth アプリの分析情報を提供し、SOC がアプリのアクティビティとアクセスしたリソースを特定できるようにすることで、アプリ データのハンティングを次のレベルに簡単に進めることができます。

OAuth アプリの分析情報には、次のものが含まれます。

- 調査の効率化に役立つすぐに使用できるクエリ
- 結果ビューを使用してデータを表示する
- リソース、アプリ、ユーザー、アプリ アクティビティの詳細などの OAuth アプリ データをカスタム検出に含める機能。

詳細については、「 [アプリ アクティビティで脅威を探す](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-activity-threat-hunting)」を参照してください。

#### Microsoft Entraを使用したアプリの検疫の更新

2023 年 6 月 1 日から、使用されていないアプリ、未使用の資格情報、および有効期限切れの資格情報の管理は、Microsoft Entra ワークロード ID Premium を持つアプリ ガバナンスのお客様のみが使用できるようになります。

詳細については、「 [アプリの検疫機能を使用したアプリのセキュリティ保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-secure-apps-app-hygiene-features) 」と「 [ワークロード ID とは」を](https://learn.microsoft.com/ja-jp/azure/active-directory/workload-identities/workload-identities-overview)参照してください。

### 2023 年 5 月

- **動作生成ポリシーでアラートが生成されなくなりました** (プレビュー)。 2023 年 5 月 28 日から、高度なハンティングで*動作*を生成するポリシー Microsoft Defender XDRアラートは生成されません。 ポリシーは、テナントの構成で有効または無効にされているかどうかにかかわらず *、引* き続き動作を生成します。

    詳細については、「 [高度なハンティングを使用して動作を調査する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)を参照してください。
- **ブロックできないアプリケーション** (プレビュー): ユーザーが誤ってダウンタイムを引き起こすのを防ぐために、Defender for Cloud Appsではビジネスクリティカルな Microsoft サービスをブロックできなくなります。 詳細については、「 [検出されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#nonblockable-applications)」を参照してください。

### 2023 年 4 月

#### Defender for Cloud Apps リリース 251-252

2023 年 4 月 30 日

- **Microsoft Defender XDR へのMicrosoft Defender for Cloud Apps統合は一般公開 (GA) です**。 詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps)」を参照してください。
- **自動リダイレクト オプションは一般公開 (GA) です**。 管理者は、このオプションを使用して、スタンドアロン Defender for Cloud Apps ポータルからユーザーをMicrosoft Defender XDRにリダイレクトできます。

    既定では、このオプションは **[オフ]** に設定されています。 管理者は、Microsoft Defender XDR エクスペリエンスのみを使用するには、トグルを **[オン]** に切り替えて明示的にオプトインする必要があります。

    詳細については、「[アカウントをMicrosoft Defender for Cloud AppsからMicrosoft Defender XDRにリダイレクトする](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-mda-redirection)」を参照してください。
- **設定ページの更新**:

    次のページの機能は、Microsoft Defender XDRに完全に統合されているため、Microsoft Defender XDRでの独自のスタンドアロン エクスペリエンスはありません。

    - [AD Identity Protection &gt; Azure設定](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts)
    - [アプリ ガバナンス &gt; 設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-get-started)
    - [設定&gt; Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)

    次のページは、Microsoft Defender for Cloud Apps ポータルと共に廃止される予定です。

    - **設定 &gt; 設定のエクスポート**
    - **Web トラフィック ログ &gt; アクティビティ ログ**

#### Defender for Cloud Apps リリース 250

2023 年 4 月 24 日

- SSPM 用 Zoom App コネクタ (パブリック プレビュー)

    Defender for Cloud アプリで SSPM 用の新しい Zoom App コネクタがサポートされるようになりました。 詳細については、「[ズームをMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-zoom)」を参照してください。

2023 年 4 月 2 日

- 高度なハンティングでの新しい "動作" データ型Microsoft Defender XDR (プレビュー) 脅威の保護を強化し、アラートの疲労を軽減するために、高度なハンティングのMicrosoft Defender for Cloud Appsエクスペリエンスに "behaviors" という新しいデータ レイヤー Microsoft Defender XDR追加しました。 この機能は、セキュリティ シナリオに関連する可能性がある異常やその他のアクティビティを特定することで、調査に関連する情報を提供することを目的としていますが、必ずしも悪意のあるアクティビティやセキュリティ インシデントを示すものではありません。 この最初の段階では、Cloud App の異常検出のMicrosoft Defenderの一部も動作として表示されます。 今後のフェーズでは、これらの検出は、アラートではなく動作のみを生成します。 詳細については、「 [高度なハンティングを使用して動作を調査する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)を参照してください。

### 2023 年 3 月

#### Defender for Cloud Apps リリース 249

2023 年 3 月 19 日

- **Microsoft Defender for Cloud AppsからMicrosoft Defender ポータルへの自動リダイレクト (プレビュー)** 新しい自動リダイレクトトグルを使用すると、Microsoft Defender for Cloud AppsからMicrosoft Defender XDRへの自動リダイレクトをトリガーできます。 リダイレクト設定が有効になると、Microsoft Defender for Cloud Apps ポータルにアクセスするユーザーは、Microsoft Defender ポータルに自動的にルーティングされます。 トグルの既定値は **[オフ]** に設定されており、管理者は自動リダイレクトを明示的にオプトインし、Microsoft Defender XDRを排他的に使用する必要があります。 引き続き、Microsoft Defender XDR エクスペリエンスからオプトアウトし、スタンドアロン ポータルMicrosoft Defender for Cloud Apps使用することもできます。 これを行うには、トグルをオフにします。 詳細については、「[アカウントをMicrosoft Defender for Cloud AppsからMicrosoft Defender XDRにリダイレクトする](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-mda-redirection)」を参照してください。

#### アプリ ガバナンス 2023 年 3 月リリース

- **アプリの検疫パブリック プレビュー:** アプリ ガバナンスにより、未使用のアプリ、未使用の資格情報を持つアプリ、および資格情報の有効期限が切れたアプリに対する分析情報とポリシー機能が提供されるようになりました。 これらの各機能には定義済みのポリシーが用意されており、独自のカスタム ポリシーも定義できます。 これらの分析情報をアプリの一覧からエクスポートして、organization全体で簡単にレポートとトリアージを行うことができます。

#### Defender for Cloud Apps リリース 248

2023 年 3 月 5 日

- **保護されたセッションの読み込み時間の短縮** セッション ポリシーによって保護された Web ページの読み込み時間が大幅に改善されました。 デスクトップまたはモバイル デバイスからセッション ポリシーをスコープとするエンド ユーザーは、より高速でシームレスな閲覧エクスペリエンスを利用できるようになりました。 アプリケーション、ネットワーク、Web ページの複雑さに応じて、10% から 40% の間の改善が見られた。
- **Tokyo ServiceNow バージョンのサポート** ServiceNow 用のDefender for Cloud Apps コネクタで、ServiceNow Tokyo バージョンがサポートされるようになりました。 この更新プログラムでは、Defender for Cloud Appsを使用して ServiceNow の最新バージョンを保護できます。 詳細については、「[ServiceNow をMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)」を参照してください。

### 2023 年 2 月

#### アプリ ガバナンス 2023 年 2 月リリース

- **強化されたアラート調査エクスペリエンス:** アプリ ガバナンスにより、管理者がインシデントとアラートを調査して修復するために必要な追加情報が提供されるようになりました。 この機能強化には、アラート ページのアラート ストーリーの **[何が起こった**か**] と [推奨されるアクション**] の詳細Microsoft Defender XDR含まれています。 この情報は、脅威検出ルールによってトリガーされるアラート、定義済みのポリシー、ユーザー定義ポリシーなど、すべてのアプリ ガバナンス アラートで使用できます。 [強化されたアラート エクスペリエンスの詳細については、こちらをご覧ください。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-detect-remediate-detect-threats)
- **アプリ ガバナンス アプリの検疫機能のパブリック プレビュー:** 2023 年 2 月 15 日にパブリック プレビューに開始された、未使用のアプリ、未使用の資格情報を持つアプリ、資格情報が期限切れのアプリに関するアプリ ガバナンスの分析情報と制御。 管理者は、アプリの最終使用日、使用されていない資格情報、および資格情報の有効期限日で並べ替え、フィルター処理、エクスポートできます。 未使用のアプリ、未使用の資格情報を持つアプリ、および有効期限が切れた資格情報を持つアプリに対する定義済みのポリシーがすぐに表示されます。

#### Defender for Cloud Apps リリース 246 および 247

2023 年 2 月 19 日

- **SaaS セキュリティポスチャ管理 (SSPM) 機能の更新のお知らせ (GA およびパブリック プレビュー)** サード パーティのサービスとしてのソフトウェア (SaaS) アプリケーションのガバナンスと保護に重要な改善を加えています。 これらの機能強化には、Microsoft Defender for Cloud Appsを使用して危険なセキュリティ構成を特定するための評価や、Microsoft セキュア スコア エクスペリエンスへのスムーズな統合が含まれます。 Salesforce と ServiceNow は一般提供にリリースされましたが、Okta、GitHub、Citrix ShareFile、DocuSign は現在パブリック プレビュー段階です。 詳細については、「[アプリを接続して、Microsoft Defender for Cloud Appsで可視性と制御を取得](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)する」を参照してください。
- **マルウェア検出ポリシー ガバナンス アクションが利用可能になりました (プレビュー)** マルウェア検出ポリシーによって検出されたファイルの自動アクションが、ポリシー構成の一部として使用できるようになりました。 アクションはアプリごとに異なります。 詳細については、「 [マルウェア ガバナンス アクション (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions#malware-governance-actions-preview)を参照してください。
- **ログ コレクターのバージョンの更新**

    最新の脆弱性が修正された新しいログ コレクター バージョンがリリースされました。

    新しいバージョン: **columbus-0.246.0-signed.jar** イメージ名: **mcaspublic.azurecr.io/public/mcas/logcollector タグ: latest/0.246.0 image id : eeb3c4f1a64c**

    Docker イメージは、次の更新プログラムを使用して再構築されました。

    | 依存関係名 | バージョンから | バージョンへ | 注釈 |
    | --- | --- | --- | --- |
    | amazon-corretto | 8.222.10.1-linux-x64 | 8.352.08.1-linux-x64 |  |
    | openssl 1.1.1 | 1.1.1q | 1.1.1s | 1.1.1 シリーズは利用可能であり、2023 年 9 月 11 日までサポートされています。 |
    | 純粋な ftpd | 1.0.49 | 1.0.50 |  |
    | fasterxml.jackson.core.version | 2.13.3 | 2.14.1 | 2.14 は 2022 年 11 月にリリースされました |
    | org.jacoco | 0.7.9 | 0.8.8 | バージョン 0.8.8 (2022 年 4 月 5 日) |

    新しいバージョンの使用を開始するには、ログ コレクターを停止し、現在のイメージを削除して、新しいイメージをインストールする必要があります。

    新しいバージョンが実行されていることを確認するには、Docker コンテナー内で次のコマンドを実行します。

    `cat /var/adallom/versions | grep columbus-`

### 2023 年 1 月

#### Defender for Cloud Apps リリース 244 および 245

2023 年 1 月 22 日

- **ファイル ポリシー – 複数の SID の探索** Defender for Cloud Appsには、機密情報の種類 (SID) を含むポリシー ファイルの一致を調べる機能が既に含まれています。 Defender for Cloud Appsでは、同じファイルの一致で複数の SID を区別することもできます。 この機能は短い証拠と呼ばれ、Defender for Cloud Apps organizationの機密データをより適切に管理および保護できます。 詳細については、「 [証拠の調査 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection#examine-evidence-preview)を参照してください。

### 2022年に作られたUpdates

注:

2022 年 8 月 28 日の時点で、Azure AD **セキュリティ閲覧者**ロールを割り当てられたユーザーは、Microsoft Defender for Cloud Appsアラートを管理できません。 引き続きアラートを管理するには、ユーザーのロールを Azure AD **セキュリティ オペレーター**に更新する必要があります。

#### Defender for Cloud Apps リリース 240、241、242、および 243

2022 年 12 月 25 日

- **AD ID 保護のAzure** Azure AD ID 保護アラートは、Microsoft Defender XDRに直接到着します。 Microsoft Defender for Cloud Apps ポリシーは、Microsoft Defender ポータルのアラートには影響しません。 Azure AD ID 保護ポリシーは、Microsoft Defender ポータルのクラウド アプリ ポリシーの一覧から徐々に削除されます。 これらのポリシーからアラートを構成するには、「[AD IP アラート サービスAzure構成する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts#configure-aad-ip-alert-service)」を参照してください。

#### Defender for Cloud Apps リリース 237、238、239

2022 年 10 月 30 日

- **Microsoft Defender XDRでのMicrosoft Defender for Cloud Appsのネイティブ統合がパブリック プレビューになりました** Microsoft Defender XDRのDefender for Cloud Appsエクスペリエンス全体をパブリック プレビューで利用できるようになりました。

    SecOps とセキュリティ管理者には、次の主な利点があります。

    - 時間とコストの節約
    - 包括的な調査エクスペリエンス
    - 高度なハンティングでの追加データとシグナル
    - すべてのセキュリティ ワークロードにわたる統合保護

    詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps)」を参照してください。

#### アプリ ガバナンス 2022 年 10 月リリース

- **機密性の高いコンテンツの分析情報と修復を追加しました**:アプリ ガバナンスは、Microsoft Purview Information Protection ラベルを持つコンテンツにアクセスするアプリの定義済みポリシーとカスタム ポリシーを通じて、分析情報と自動修復機能を提供します。 エンタープライズ管理者は、これらのアプリがアクセスするワークロードと、これらのワークロード内の機密データにアクセスするかどうかを可視化できるようになりました。 定義済みのポリシーとカスタム ポリシーを使用すると、管理者は機密データへのアクセスを試みたアプリに関するアラートを受け取ります。 さらに、アプリ ガバナンスは、非準拠アプリを自動的に非アクティブ化できます。
- **すべての非Graph API アプリを含むようにカバレッジを拡張**しました- アプリ ガバナンスによって、テナント内のより多くのアプリをセキュリティで保護するためのカバレッジが拡大されました。 Microsoft Graph APIを使用する OAuth アプリに加えて、アプリ ガバナンスによって、Microsoft Entra IDに登録されているすべての OAuth アプリの可視性と保護が提供されるようになりました。 [アプリ ガバナンスカバレッジの詳細については、こちらをご覧ください。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-secure-apps-access-non-graph-api)

#### Defender for Cloud Apps リリース 236

2022 年 9 月 18 日

- **Egnyte API コネクタの一般公開** Egnyte API コネクタは一般公開されており、organizationの Egnyte アプリの使用状況をより詳細に把握して制御できます。 詳細については、「[Egnyte 環境Defender for Cloud Apps保護する方法」を参照してください](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-egnyte)。

#### Defender for Cloud Apps リリース 235

2022 年 9 月 4 日

- **ログ コレクターのバージョンの更新** 最新の脆弱性が修正された新しいログ コレクター バージョンがリリースされました。

    新しいバージョン: **columbus-0.235.0-signed.jar**

    主な変更点:

    - Docker イメージが最新の更新プログラムで再構築されました
    - Openssl ライブラリが 1.1.1l から 1.1.1q に更新されました
    - fasterxml.jackson.core.version が 2.13.1 から 2.13.3 に更新されました

    バージョンを更新する場合は、ログ コレクターを停止し、現在のイメージを削除して、新しいイメージをインストールします。 バージョンを確認するには、Docker コンテナー内で次のコマンドを実行します。 `cat var/adallom/versions | grep columbus-` 詳細については、「 [継続的レポートの自動ログ アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)」を参照してください。
- **セッション コントロールへのアプリケーションのオンボード (プレビュー)** セッション制御に使用するアプリケーションをオンボードするプロセスが改善され、オンボード プロセスの成功率を高める必要があります。 アプリケーションをオンボードするには:

    1. **[設定**] -&gt;**[条件付きアクセス] アプリ制御**の一覧に移動します。
    2. [ **セッション コントロールでオンボード**] を選択すると、[ **このアプリの編集]** フォームが表示されます。
    3. アプリケーションをセッション コントロールにオンボードするには、[セッション コントロール **でアプリを使用** する] オプションを選択する必要があります。

    詳細については、「[Azure AD を使用してカタログ アプリの条件付きアクセス アプリ制御をデプロイ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-aad)する」を参照してください。

#### Defender for Cloud Apps リリース 234

2022 年 8 月 21 日

- **商用オファリングと政府機関向けオファリング間の機能パリティ** Microsoft Defender for Cloud AppsデータをMicrosoft Defender XDRで使用できるフローを統合しました。 cloud のMicrosoft Defenderでこのデータを使用するには、Microsoft Defender XDRを使用する必要があります。 詳細については、「[Microsoft Defender XDR GCC、GCC High、DoD のお客様に統合された XDR エクスペリエンスを提供する」および](https://techcommunity.microsoft.com/t5/public-sector-blog/microsoft-365-defender-delivers-unified-xdr-experience-to-gcc/ba-p/3263702)「[Microsoft Defender XDR データをMicrosoft Sentinelに接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender?tabs=MDE#connect-to-microsoft-defender-xdr)」を参照してください。
- **セッション制御で非標準ポートを使用するアプリの保護** この機能により、Microsoft Defender for Cloud Appsでは、443 以外のポート番号を使用するアプリケーションにセッション ポリシーを適用できます。 Splunk および 443 以外のポートを使用するその他のアプリケーションは、セッション制御の対象になります。 この機能の構成要件はありません。 この機能は現在プレビュー モードです。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。

#### Defender for Cloud Apps リリース 232 および 233

2022 年 8 月 7 日

- **MITRE の手法** Defender for Cloud Apps脅威保護の異常検出には、既に存在する MITRE 戦術に加えて、関連する MITRE 手法とサブテクニックが含まれるようになります。 このデータは、Microsoft Defender XDRのアラートのサイド ウィンドウでも使用できます。 詳細については、「 [異常検出アラートを調査する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts)」を参照してください。

重要

**セッション 制御の古いプロキシ サフィックス ドメインの非推奨 (段階的なロールアウト)** 2022 年 9 月 15 日から、Defender for Cloud Appsはフォームのサフィックス ドメインをサポートしなくなります`<appName>.<region>.cas.ms.` 2020 年 11 月に、 `<appName>.mcas.ms`の形式でサフィックス ドメインに移行しましたが、古いサフィックスから切り替える猶予期間が提供されました。 エンド ユーザーは、このようなドメインでナビゲーションの問題に遭遇する可能性はほとんどありません。 ただし、ブックマークが古いドメイン フォームに保存されている場合や、古いリンクがどこかに保存されている場合など、問題が発生する可能性があります。

ユーザーに次のメッセージが表示された場合:

**このサイトの接続はセキュリティで保護されていません。** **無効な応答を送信 missing.cert.microsoft.sharepoint.com.us.cas.ms**

URL セクション `.<region>.cas.ms` を手動で `.mcas.us`に置き換える必要があります。

#### アプリ ガバナンス 2022 年 7 月リリース

- **定義済みのポリシーをさらに追加しました**:アプリ ガバナンスは、異常なアプリの動作を検出するために、さらに 5 つの既定のポリシーをリリースしました。 これらのポリシーは既定でアクティブ化されますが、必要に応じて非アクティブ化できます。 [詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-app-policies-overview#predefined-policies)
- **新しいビデオ ライブラリ**: アプリ ガバナンスでは、アプリ ガバナンスの機能、その使用方法、詳細情報に関する情報に関する短いビデオの新しいライブラリが作成されました。 [こちらを参照してください](https://youtube.com/playlist?list=PLyhj1WZ29G66k4F_OZeMkQymRGyqHwZVp)
- **セキュリティ スコア統合 GA**: Microsoft セキュア スコア とアプリ ガバナンス (AppG) アドオンをMicrosoft Defender for Cloud Apps (MDA) に統合すると、一般提供に達しました。 AppG のお客様は Secure Score で推奨事項を受け取り、Microsoft 365 OAuth アプリをセキュリティで保護できるようになりました。 この統合が重要なのはなぜですか? セキュア スコアは、organizationのセキュリティ体制を表し、その姿勢を改善するためのさまざまな機会へのエントリ ポイントです。 セキュリティ スコアに関する推奨事項に従うことで、既知および新たに生じる脅威に対する回復性が向上します。 AppG は、Microsoft 365 データにアクセスする OAuth 対応アプリ向けに設計されたセキュリティおよびポリシー管理機能です。 ワークロードと脅威検出機能への深い統合により、AppG はエンタープライズ アプリ エコシステムの大規模な攻撃対象領域を大幅に削減するのに適しています。 AppG 関連の推奨事項に従い、提案されたポリシー設定を有効にすると、企業はアプリとデータの両方を誤用や実際の不適切なアクター アクティビティから保護できます。

#### Defender for Cloud Apps リリース 231

2022 年 7 月 10 日

- **SharePoint と OneDrive で使用できるマルウェア ハッシュ (プレビュー)** Microsoft 以外のストレージ アプリで検出されたマルウェアに対して使用できるファイル ハッシュに加えて、新しいマルウェア検出アラートによって、SharePoint と OneDrive で検出されたマルウェアのハッシュが提供されるようになりました。 詳細については、「 [マルウェア検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#malware-detection)」を参照してください。

#### Defender for Cloud Apps リリース 230

2022 年 6 月 26 日

- **Salesforce と ServiceNow の SaaS セキュリティ体制管理機能** セキュリティ体制の評価は、Salesforce と ServiceNow で利用できます。 詳細については、「 [SaaS アプリのセキュリティ体制管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-saas)」を参照してください。

#### Defender for Cloud Apps リリース 227、228、および 229

2022 年 6 月 14 日

- **管理監査の機能強化** 追加のDefender for Cloud Apps管理アクティビティが追加されました。

    - ファイル監視の状態 - オン/オフの切り替え
    - ポリシーの作成と削除
    - ポリシーの編集は、より多くのデータで強化されました
    - 管理管理: 管理者の追加と削除

    上記のアクティビティごとに、アクティビティ ログに詳細が表示されます。 詳細については、「[管理 アクティビティの監査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins#admin-activity-auditing)」を参照してください。
- **DocuSign API コネクタの一般公開** DocuSign API コネクタは一般公開されており、organizationの DocuSign アプリの使用状況をより詳細に把握して制御できます。 詳細については、「[DocuSign 環境Defender for Cloud Apps保護する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-docusign)」を参照してください。

#### アプリ ガバナンス 2022 年 5 月リリース

- **定義済みのポリシー GA**: アプリ ガバナンスは、異常なアプリの動作を検出するために、一連の既定のポリシーをリリースしました。 これらのポリシーは既定でアクティブ化されますが、必要に応じて非アクティブ化できます。 [詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-app-policies-overview#predefined-policies)
- **Teams ワークロード GA**: アプリ ガバナンスにより、Teams ワークロードの分析情報、ポリシー機能、ガバナンスが追加されました。 データの使用状況、アクセス許可の使用状況を確認し、Teams のアクセス許可と使用状況に関するポリシーを作成できます。
- **M365D アラートとインシデント キューに統合されたアプリ ガバナンス アラート**: アプリ ガバナンス アラート キューは、Microsoft Defender XDRアラート エクスペリエンスと統合され、インシデントに集約されています。

#### Defender for Cloud Apps リリース 226

2022 年 5 月 1 日

- **Microsoft 以外のストレージ アプリのマルウェア検出の機能強化** Defender for Cloud Appsでは、Microsoft 以外のストレージ アプリ検出メカニズムの大幅な機能強化が導入されています。 これにより、誤検知アラートの数が減ります。

#### Defender for Cloud Apps リリース 225

2022 年 4 月 24 日

- **ローマとサンディエゴの ServiceNow バージョンのサポート** ServiceNow 用のDefender for Cloud Apps コネクタで、ローマとサンディエゴのバージョンの ServiceNow がサポートされるようになりました。 この更新プログラムでは、Defender for Cloud Appsを使用して ServiceNow の最新バージョンを保護できます。 詳細については、「[ServiceNow をMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)」を参照してください。

#### Defender for Cloud Apps リリース 222、223、および 224

2022 年 4 月 3 日

- **Defender for Cloud Apps異常検出の重大度レベルを更新しました** Defender for Cloud Apps組み込みの異常検出アラートの重大度レベルは、真の陽性アラートが発生した場合のリスク レベルをより適切に反映するように変更されています。 新しい重大度レベルは、[ポリシー] ページで確認できます。 https://portal.cloudappsecurity.com/#/policy

#### Defender for Cloud Apps リリース 221

2022 年 2 月 20 日

- **パブリック プレビューで利用可能な Egnyte アプリ コネクタ** Egnyte 用の新しいアプリ コネクタは、パブリック プレビューで利用できます。 Microsoft Defender for Cloud Appsを Atlassian に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「[Egnyte をMicrosoft Defender for Cloud Appsに接続する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-egnyte)を参照してください。

#### Defender for Cloud Apps リリース 220

2022 年 2 月 6 日

- **新しいクラウド検出ログ コレクター** Cloud Discovery ログ コレクターが Ubuntu 20.04 に更新されました。 インストールするには、「 [継続的なレポートの自動ログ アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)」を参照してください。

#### Defender for Cloud Apps リリース 218 および 219

2022 年 1 月 23 日

- **パブリック プレビューで利用可能な Atlassian アプリ コネクタ** Atlassian 用の新しいアプリ コネクタは、パブリック プレビューで利用できます。 Microsoft Defender for Cloud Appsを Atlassian に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「[Atlassian をMicrosoft Defender for Cloud Appsに接続する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-atlassian)を参照してください。

### 2021年に作られたUpdates

#### Defender for Cloud Apps リリース 216 および 217

2021 年 12 月 26 日

- **高度なハンティングにおける Microsoft 以外のアクティビティ** Microsoft 以外のアプリアクティビティが[、高度なハンティング](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table)に [CloudAppEvent テーブル](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)Microsoft Defender XDR含まれるようになりました。 詳細については、[Microsoft Defender XDR Tech Community のブログ投稿](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/cloudappevents-in-advanced-hunting-now-includes-non-microsoft/ba-p/3036692)を参照してください。
- **NetDocuments API コネクタが一般公開されました** NetDocuments API コネクタは一般提供されており、organizationで NetDocument アプリがどのように使用されているかをより詳細に把握し、制御できます。 詳細については、「[NetDocuments の保護Cloud App Security方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-netdocuments)」を参照してください。

#### Defender for Cloud Apps リリース 214 および 215

2021 年 11 月 28 日

- **パブリック プレビューで使用可能な NetDocuments アプリ コネクタ** NetDocuments 用の新しいアプリ コネクタは、パブリック プレビューで利用できます。 Microsoft Defender for Cloud Appsを NetDocuments に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「[NetDocuments をMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-netdocuments#connect-netdocuments-to-microsoft-defender-for-cloud-apps)」を参照してください。

#### Cloud App Security リリース 212 および 213

2021 年 10 月 31 日

- **まれな国/地域からの移動、匿名 IP アドレスからのアクティビティ、疑わしい IP アドレスアラートからのアクティビティは、失敗したログインには適用されません。** セキュリティの徹底的なレビューの後、失敗したログイン処理を上記のアラートから分離することにしました。 今後は、ログインの失敗や攻撃の試行ではなく、成功したログイン ケースによってのみトリガーされます。 ユーザーに対して異常な大量のログイン試行が失敗した場合、大量のログイン失敗アラートは引き続き適用されます。 詳細については、「 [行動分析と異常検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
- **新しい異常検出: OAuth アプリの異常な ISP** 異常検出を拡張し、OAuth アプリへの特権資格情報の疑わしい追加を含めます。 新しい検出がすぐに利用できるようになり、自動的に有効になります。 この検出は、攻撃者がアプリを侵害し、悪意のあるアクティビティに使用していることを示している可能性があります。 詳細については、「 [OAuth アプリの通常とは異なる ISP](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts#unusual-isp-for-an-oauth-app)」を参照してください。
- **新しい検出: パスワード スプレーに関連付けられている IP アドレスからのアクティビティ** この検出は、クラウド アプリケーションで正常なアクティビティを実行している IP アドレスと、最近パスワード スプレー攻撃を実行したとして Microsoft の脅威インテリジェンス ソースによって識別される IP アドレスを比較します。 これは、パスワード スプレー キャンペーンの被害を受け、それらの悪意のある IP からクラウド アプリケーションにアクセスするために管理されたユーザーに関するアラートです。 この新しいアラートは、 **疑わしい IP アドレス ポリシーからの既存のアクティビティ** によって生成されます。 詳細については、「 [疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts#activity-from-suspicious-ip-addresses)」を参照してください。
- **Smartsheet と OneLogin API コネクタが一般提供されるようになりました** Smartsheet と OneLogin API コネクタが一般公開されました。 Microsoft Cloud App Securityを Smartsheet と OneLogin に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「 [Smartsheet の接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-smartsheet) 」と「 [OneLogin の接続」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-onelogin)参照してください。
- **新しい Shadow IT とオープン システムの統合** Open Systems とのネイティブ統合が追加され、アプリの使用とアプリ アクセスの制御に対するシャドウ IT 可視性が提供されます。 詳細については、「[Cloud App Securityと Open Systems の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/open-systems-integration)」を参照してください。

#### Cloud App Security リリース 209、210、および 211

2021 年 10 月 10 日

- **Slack API コネクタが一般提供されるようになりました** Slack API コネクタは一般提供されており、organizationでアプリがどのように使用されているかをより詳細に把握し、制御できます。 詳細については、「[Slack Enterprise を保護Cloud App Security方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-slack)」を参照してください。
- **Microsoft Defender for Endpointを使用した監視対象アプリの新しい警告エクスペリエンスが一般提供されるようになりました** Cloud App Securityは、Microsoft Defender for Endpointとのネイティブ統合を拡張しました。 Microsoft Defender for Endpointのネットワーク保護機能を使用して、監視対象としてマークされたアプリへのアクセスにソフト ブロックを適用できるようになりました。 エンド ユーザーはブロックをバイパスできます。 ブロック バイパス レポートは、Cloud App Securityの検出されたアプリ エクスペリエンスで使用できます。 詳細については、以下を参照してください:

    - [危険なアプリの使用に関するユーザーに警告と教育を行う](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/warn-and-educate-users-on-risky-app-usage/ba-p/2630982)
    - [Microsoft Defender for Endpointを使用して検出されたアプリを管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)
- **一般提供で検出された新しいアプリ エクスペリエンス** エンティティ エクスペリエンスの継続的な改善の一環として、最新化された検出されたアプリ エクスペリエンスを導入して、検出された Web アプリと OAuth アプリをカバーし、アプリケーション エンティティの統一されたビューを提供します。 詳細については、「 [アプリの操作」ページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-app-page)参照してください。

#### Cloud App Security リリース 208

2021 年 8 月 22 日

- **パブリック プレビューで検出された新しいアプリ エクスペリエンス** エンティティ エクスペリエンスの継続的な改善の一環として、最新化された検出されたアプリ エクスペリエンスを導入して、検出された Web アプリと OAuth アプリをカバーし、アプリケーション エンティティの統一されたビューを提供します。 詳細については、「 [アプリの操作」ページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-app-page)参照してください。
- **パブリック プレビューで利用できるCloud App Securityへのアプリ ガバナンス アドオン** Microsoft Cloud App Security のアプリ ガバナンス アドオンは、Microsoft Graph API を介して Microsoft 365 データにアクセスする OAuth 対応アプリ向けに設計されたセキュリティおよびポリシー管理機能です。 アプリ ガバナンスは、実用的な分析情報と自動ポリシーのアラートとアクションを通じて、Microsoft 365 に格納されている機密データへのアクセス、使用、共有に関する完全な可視性、修復、ガバナンスを提供します。 詳細情報:

    - [アプリ ガバナンスの詳細](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/app-governance-manage-app-governance)
    - [顧客の適格性について学習する](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/app-governance-get-started)
    - [無料試用版にサインアップする](https://www.microsoft.com/microsoft-365/try)
- **パブリック プレビューで利用可能な Smartsheet アプリ コネクタ** Smartsheet 用の新しいアプリ コネクタは、パブリック プレビューで利用できます。 Microsoft Cloud App Securityを Smartsheet に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「[Smartsheet を Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-smartsheet)」を参照してください。

#### Cloud App Security リリース 207

2021 年 8 月 8 日

- **Microsoft Defender for Endpointを使用した監視対象アプリの新しい警告エクスペリエンス (パブリック プレビュー)**Cloud App Securityは、Microsoft Defender for Endpoint (MDE) とのネイティブ統合を拡張しました。 Microsoft Defender for Endpointのネットワーク保護機能を使用して、監視対象としてマークされたアプリへのアクセスにソフト ブロックを適用できるようになりました。 エンド ユーザーはブロックをバイパスできます。 ブロック バイパス レポートは、Cloud App Securityの検出されたアプリ エクスペリエンスで使用できます。 詳細については、以下を参照してください:
    - [危険なアプリの使用に関するユーザーに警告と教育を行う](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/warn-and-educate-users-on-risky-app-usage/ba-p/2630982)
    - [Microsoft Defender for Endpointを使用して検出されたアプリを管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)

#### Cloud App Security リリース 206

2021 年 7 月 25 日

- **新しい Cloud Discovery Open Systems ログ パーサー** Cloud App Securityの Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、Open Systems 形式をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。

#### Cloud App Security リリース 205

2021 年 7 月 11 日

- **パブリック プレビューで利用できる Zendesk アプリ コネクタ** Zendesk 用の新しいアプリ コネクタは、パブリック プレビューで利用できます。 Microsoft Cloud App Securityを Zendesk に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「 [Zendesk の接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-zendesk)」を参照してください。
- **Wandera 用の新しい Cloud Discovery パーサー** Cloud App Securityの Cloud Discovery では、さまざまなトラフィック ログを分析してアプリをランク付けしてスコア付けします。 Cloud Discovery には、Wandera 形式をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。

#### Cloud App Security リリース 204

2021 年 6 月 27 日

- **パブリック プレビューで利用可能な Slack および OneLogin アプリ コネクタ** 新しいアプリ コネクタが、パブリック プレビューで Slack と OneLogin で使用できるようになりました。 Microsoft Cloud App Securityを Slack と OneLogin に接続して、ユーザーとアクティビティを監視および保護できるようになりました。 詳細については、「Slack の [接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-slack) 」と「 [OneLogin の接続」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-okta)参照してください。

#### Cloud App Security リリース 203

2021 年 6 月 13 日

- **O365 OAuth アプリで示す検証済み発行元を公開する** Cloud App Security、Microsoft 365 OAuth アプリの発行元が、アプリの信頼を高めるために Microsoft によって検証されているかどうかを示すようになりました。 この機能は段階的なロールアウト中です。 詳細については、「 [OAuth アプリの操作」ページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions#working-with-the-oauth-apps-page)参照してください。
- **Active Directory Cloud App Security 管理者のAzure** Azure Active Directory (Azure AD) にCloud App Security管理者ロールが追加されました。これにより、グローバル管理機能の割り当ては、Azure AD を介して単独でCloud App Securityできます。 詳細については、[Cloud App Securityへのアクセス権を持つ Microsoft 365 ロールと Azure AD ロールに関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins#office-365-and-azure-ad-roles-with-access-to-cloud-app-security)参照してください。

    重要

    Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- **検出されたアプリごとにカスタム タグとアプリ ドメインをエクスポートする** 検出されたアプリ ページの **CSV へのエクスポート**に、アプリケーションのカスタム アプリ タグと関連する Web ドメインが含まれるようになりました。 詳細については、「 [検出されたアプリの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps)」を参照してください。

    重要

    **アクセス制御用の拡張プロキシ URL (段階的なロールアウト)** 2021 年 7 月初めから、アクセス エンドポイントを `<mcas-dc-id>.access-control.cas.ms` から `access.mcas.ms` に変更します。 アクセスの問題が発生する可能性があります。ネットワーク アプライアンスルールは 6 月末までに更新してください。 詳細については、「[アクセスとセッションの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls)」を参照してください。

#### Cloud App Security リリース 200、201、および 202

2021 年 5 月 30 日

- **パブリック プレビューでの認証コンテキスト (ステップアップ認証)** AD の条件付きアクセス ポリシーをセッションで再評価するように Azure要求することで、独自の特権資産を使用するユーザーを保護する機能が追加されました。 たとえば、機密性の高いセッションの従業員がオフィスから階下の喫茶店に移動したために IP アドレスの変更が検出された場合、そのユーザーを再認証するようにステップアップを構成できます。 詳細については、「危険な [アクション時にステップアップ認証 (認証コンテキスト) を要求する」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-step-up-authentication)参照してください。

#### Cloud App Security リリース 199

2021 年 4 月 18 日

- **Service Health ダッシュボードの可用性** サービス正常性ダッシュボードの拡張Cloud App Securityは、[サービス正常性](https://admin.microsoft.com/Adminportal/Home#/servicehealth)の**監視**アクセス許可を持つユーザーに対して、Microsoft 365 管理 ポータル内で使用できるようになりました。 [Microsoft 365 管理ロール](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/about-admin-roles)の詳細については、こちらをご覧ください。 ダッシュボードでは、通知を構成して、関連するユーザーが現在のCloud App Security状態で更新を維持できるようにします。 電子メール通知とダッシュボードに関する追加情報を構成する方法については、「[Microsoft 365 サービスの正常性をチェックする方法](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/view-service-health)」を参照してください。
- **AIP のサポートは非推奨になりました** Azure Information Protection ポータル (クラシック) からのラベル管理は、2021 年 4 月 1 日より非推奨となりました。 AIP 拡張サポートがないお客様は、ラベルを Microsoft Purview Information Protection に移行して、Cloud App Securityで秘密度ラベルを引き続き使用する必要があります。 Microsoft Purview Information Protectionまたは AIP 拡張サポートへの移行がない場合、秘密度ラベルを持つファイル ポリシーは無効になります。 詳細については、「 [統合ラベル付けの移行について](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/understanding-unified-labeling-migration/ba-p/783185)」を参照してください。
- **Dropbox、ServiceNow、AWS、Salesforce の DLP ほぼリアルタイムロールアウトが完了しました** Dropbox、ServiceNow、Salesforce では、ほぼリアルタイムの新しいファイル スキャンを利用できます。 AWS では、ほぼリアルタイムの S3 バケット検出の新しい機能を利用できます。 詳細については、「アプリの [接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。
- **特権秘密度ラベルをオーバーライドするためのパブリック プレビュー** Cloud App Securityでは、Cloud App Securityの外部でラベル付けされたファイルの秘密度ラベルのオーバーライドがサポートされています。 詳細については、「[Microsoft Purview とDefender for Cloud Appsを統合する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration#how-to-integrate-microsoft-purview-with-defender-for-cloud-apps)」を参照してください。
- **拡張された高度なハンティング イベント** Cloud App Securityで使用可能なイベントを拡張しました。 Microsoft Defender XDR Advanced Hunting には、Microsoft OneDrive、SharePoint Online、Microsoft 365、Dynamics 365、Dropbox、Power BI、Yammer、Skype for Business、Power Automate からのテレメトリが含まれるようになり、これまで利用可能だったExchange Onlineと Teams も含まれます。 詳細については、「 [対象となるアプリとサービス](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-cloudappevents-table#apps-and-services-covered)」を参照してください。

#### Cloud App Security リリース 198

リリース日: 2021 年 4 月 4 日

- **Azure Active Directory グループ エンティティの検出からの除外** インポートされたAzure Active Directory グループに基づいて検出されたエンティティを除外する機能が追加されました。 Azure AD グループを除外すると、これらのグループ内のユーザーのすべての検出関連データが非表示になります。 詳細については、「エンティティを [除外する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#exclude-entities)」を参照してください。
- **ServiceNow オーランドとパリバージョンの API コネクタのサポート** ServiceNow API コネクタのサポートがオーランドとパリのバージョンに追加されました。 詳細については、「[ServiceNow を Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)」を参照してください。
- **データをスキャンできない場合でも、選択したアクションを常に適用する** スキャンできないデータをポリシーの一致として扱う新しいチェック ボックスが [セッション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad) ポリシーに追加されました。

    注:

    非推奨のお知らせ: この機能は、新しい機能を追加するだけでなく、 **暗号化されたファイルを一致として扱**う機能と、 **一致としてスキャンできないファイルを扱う**ファイルの両方を置き換えます。 新しいポリシーには、既定でオフにされた新しいチェック ボックスが既定で含まれます。 既存のポリシーは、5 月 30 日に新しいチェック ボックスに移行されます。 いずれかのオプションまたは両方のオプションが選択されているポリシーでは、既定で新しいオプションが選択されます。その他のすべてのポリシーでは、選択が解除されます。

#### Cloud App Security リリース 197

リリース日: 2021 年 3 月 21 日

- **状態ページの非推奨に関する通知** Cloud App Securityは 4 月 29 日にサービス正常性の状態ページを非推奨にし、Microsoft 365 管理 ポータル内の[サービス正常性ダッシュボード](https://admin.microsoft.com/Adminportal/Home?ref=/servicehealth)に置き換えます。 この変更により、Cloud App Securityが他の Microsoft サービスと一致し、強化されたサービスの概要が提供されます。

    注:

    **サービス正常性の監視**アクセス許可を持つユーザーのみがダッシュボードにアクセスできます。 詳細については、「[管理者の役割について](https://learn.microsoft.com/ja-jp/microsoft-365/admin/add-users/about-admin-roles)」を参照してください。

    ダッシュボードでは、通知を構成して、関連するユーザーが現在のCloud App Security状態で更新を維持できるようにします。 電子メール通知とダッシュボードに関する追加情報を構成する方法については、「[Microsoft 365 サービスの正常性をチェックする方法](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/view-service-health)」を参照してください。
- **OAuth アプリの同意リンク** OAuth アプリ ビューから直接、特定の OAuth アプリの同意アクティビティにアクティビティ調査をスコープする機能が追加されました。 詳細については、「 [疑わしい OAuth アプリを調査する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth#how-to-investigate-suspicious-oauth-apps)」を参照してください。

#### Cloud App Security リリース 195 および 196

リリース日: 2021 年 3 月 7 日

- **Microsoft Defender for Endpointを使用したシャドウ IT 検出の強化** Defender エージェントの強化されたシグナルを使用して Defender for Endpoint の統合をさらに改善し、より正確なアプリ検出と組織のユーザー コンテキストを提供しました。

    最新の機能強化を利用するには、組織のエンドポイントが最新のWindows 10更新プログラムで更新されていることを確認します。

    - [KB4601383](https://support.microsoft.com/topic/february-16-2021-kb4601383-os-build-17763-1790-preview-9535653c-8012-47f0-0f90-44cdd57cdc36): Windows 10 Version 1809
    - [KB4601380](https://support.microsoft.com/topic/february-16-2021-kb4601380-os-build-18363-1411-preview-2e3c38e1-a947-1033-8006-a30f3806da18): Windows 10 バージョン 1909
    - [KB4601382](https://support.microsoft.com/topic/february-24-2021-kb4601382-os-builds-19041-844-and-19042-844-preview-1a7ed2b4-017d-2644-a1e8-dd6bf14cba76): Windows 10、バージョン 20H2、バージョン [21H1 Insider](https://blogs.windows.com/windows-insider/2021/02/17/announcing-windows-10-insider-preview-build-19043-844-21h1/)
- **構成可能なセッションの有効期間** お客様が条件付きアクセス アプリ制御のセッション有効期間を短く構成できるようにしています。 既定では、Cloud App Securityによってプロキシされるセッションの有効期間は最大 14 日です。 セッションの有効期間の短縮の詳細については、 mcaspreview@microsoft.comまでお問い合わせください。

#### Cloud App Security リリース 192、193、および 194

リリース日: 2021 年 2 月 7 日

- **[ポリシー] ページへのUpdates** **[ポリシー] ページが**更新され、すべてのポリシー カテゴリのタブが追加されました。 また、[ **すべてのポリシー** ] タブも追加され、すべてのポリシーの完全な一覧が表示されます。 ポリシーの分類の詳細については、「 [ポリシーの種類](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#policy-types)」を参照してください。
- **Microsoft 365 OAuth アプリのエクスポートの強化** Microsoft 365 OAuth アプリアクティビティのエクスポートを、OAuth アプリの *リダイレクト URL で* CSV ファイルに拡張しました。 OAuth アプリ アクティビティのエクスポートの詳細については、「 [OAuth アプリの監査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions#oauth-app-auditing)」を参照してください。
- **ポータル インターフェイスへのUpdates** 今後数か月間、Cloud App Securityはユーザー インターフェイスを更新し、Microsoft 365 セキュリティ ポータル全体でより一貫性のあるエクスペリエンスを提供します。 [詳細情報](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/microsoft-cloud-app-security-user-interface-updates/ba-p/2083113)

#### Cloud App Security リリース 189、190、および 191

リリース日: 2021 年 1 月 10 日

- **新しいログ コレクターのバージョン** シャドウ IT 検出用にアップグレードされたログ コレクターを使用できるようになりました。 これには、次の更新プログラムが含まれています。

    - Pure-FTPd バージョンを最新バージョンの 1.0.49 にアップグレードしました。 TLS &lt; 1.2 が既定で無効になりました。
    - 処理の失敗を防ぐために、RSyslog の "オクテットカウント" フレーム機能を無効にしました。

    詳細については、「 [継続的レポートの自動ログ アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)」を参照してください。
- **新しい異常検出: OAuth アプリへの資格情報の疑わしい追加** 異常検出を拡張し、OAuth アプリへの特権資格情報の疑わしい追加を含めます。 新しい検出がすぐに利用できるようになり、自動的に有効になります。 この検出は、攻撃者がアプリを侵害し、悪意のあるアクティビティに使用していることを示している可能性があります。 詳細については、「 [OAuth アプリへの資格情報の異常な追加](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts#unusual-addition-of-credentials-to-an-oauth-app)」を参照してください。
- **シャドウ IT 検出アクティビティの監査の強化**[シャドウ IT](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-shadow-it) アクティビティの監査を更新し、管理者が実行したアクションを含めます。 次の新しいアクティビティがアクティビティ ログで使用できるようになり、Cloud App Security[調査エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate#use-the-investigation-tools)の一部として使用できます。

    - アプリのタグ付けまたはタグ解除
    - ログ コレクターの作成、更新、または削除
    - データ ソースの作成、更新、または削除
- **新しいデータ エンリッチメント REST API エンドポイント** 次の [データ エンリッチメント API エンドポイント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment) が追加されました。これにより、API を使用して IP アドレス範囲を完全に管理できます。 [サンプル管理スクリプト](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment-manage-script)を使用して、作業を開始します。 範囲の詳細については、「IP 範囲 [とタグの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags)」を参照してください。

    - [IP アドレス範囲を一覧表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment-list)
    - [IP アドレス範囲を更新する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment-update)
    - [IP アドレス範囲を削除する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-data-enrichment-delete)

### 2020年に作られたUpdates

注:

Microsoft からの脅威保護の製品名が変更されています。 Microsoft 365 Defender と他の更新プログラムに関する詳細情報は、[こちら](https://www.microsoft.com/security/blog/?p=91813) をご覧ください。 今後のリリースでは、新しい名前を使用します。

#### Cloud App Security リリース 187 および 188

リリース日: 2020 年 11 月 22 日

- **新しいシャドウ IT と Menlo Security の統合** Menlo Security とのネイティブ統合が追加され、アプリの使用とアプリアクセスの制御に対するシャドウ IT の可視性が提供されます。 詳細については、「[Cloud App Securityと Menlo Security の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/menlo-integration)」を参照してください。
- **新しい Cloud Discovery WatchGuard ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、WatchGuard 形式をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。
- **Cloud Discovery グローバル管理者ロールの新しいアクセス許可** Cloud App Security、Cloud Discovery グローバル管理者ロールを持つユーザーが API トークンを作成し、すべての Cloud Discovery 関連 API を使用できるようになりました。 ロールの詳細については、「[組み込みのCloud App Security管理者ロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins#built-in-cloud-app-security-admin-roles)」を参照してください。

    重要

    Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- **強化された感度スライダー: 不可能な移動** 不可能な移動の秘密度スライダーを更新して、ユーザー スコープごとに異なる秘密度レベルを構成し、ユーザー スコープに対するアラートの忠実性を強化しました。 たとえば、組織内の他のユーザーよりも高い秘密度レベルを管理者に定義できます。この異常検出ポリシーの詳細については、「 [旅行不可](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)」を参照してください。
- **セッション コントロールの拡張プロキシ URL サフィックス (段階的なロールアウト)** 2020 年 6 月 7 日、拡張プロキシ セッション コントロールを段階的にロールアウトし、名前付きリージョンを含まない 1 つの統合サフィックスを使用しました。 たとえば、ユーザーには、`<AppName>.mcas.ms`ではなく`<AppName>.<Region>.cas.ms`サフィックスが表示されます。 ネットワーク アプライアンスまたはゲートウェイ内のドメインを定期的にブロックする場合は、[ [アクセスとセッションの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls)] の下に一覧表示されているすべてのドメインを許可してください。

#### Cloud App Security リリース 184、185、および 186

リリース日: 2020 年 10 月 25 日

- **新しい強化されたアラートの監視と管理エクスペリエンス** アラートの監視と管理に関する継続的な改善の一環として、Cloud App Securityアラート ページはフィードバックに基づいて改善されています。 拡張エクスペリエンスでは、 **解決済** み状態と **無視済** み状態は、解決の種類の **Closed** 状態に置き換えられます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/monitor-alerts#deployment-of-our-enhanced-alert-monitoring-and-management-experience)
- **エンドポイントのMicrosoft Defenderに送信されるシグナルの新しいグローバル重大度設定** Microsoft Defender for Endpointに送信されるシグナルのグローバル重大度設定を設定する機能が追加されました。 詳細については、「[Microsoft Defender for EndpointとCloud App Securityを統合する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)」を参照してください。
- **新しいセキュリティに関する推奨事項レポート** Cloud App Securityでは、Azure、Amazon Web Services (AWS)、Google Cloud Platform (GCP) のセキュリティ構成評価が提供され、マルチクラウド環境でのセキュリティ構成のギャップに関する分析情報が得られます。 これで、詳細なセキュリティレコメンデーション レポートをエクスポートして、クラウド環境を監視、理解、カスタマイズして、organizationをより適切に保護できるようになりました。 レポートのエクスポートの詳細については、「 [セキュリティに関する推奨事項レポート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config#security-recommendations-report)」を参照してください。
- **セッション コントロールの拡張プロキシ URL サフィックス (段階的なロールアウト)** 2020 年 6 月 7 日、拡張プロキシ セッション コントロールを段階的にロールアウトし、名前付きリージョンを含まない 1 つの統合サフィックスを使用しました。 たとえば、ユーザーには、`<AppName>.mcas.ms`ではなく`<AppName>.<Region>.cas.ms`サフィックスが表示されます。 ネットワーク アプライアンスまたはゲートウェイ内のドメインを定期的にブロックする場合は、[ [アクセスとセッションの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls)] の下に一覧表示されているすべてのドメインを許可してください。
- **クラウド アプリ カタログへのUpdates** Cloud App Catalog に対して次の更新が行われました。

    - Teams 管理 センターがスタンドアロン アプリとして更新されました
    - Microsoft 365 管理 センターの名前が Office Portal に変更されました
- **用語の更新** 製品間で用語を調整するための一般的な Microsoft の取り組みの一環として、 **コンピューター** という用語を **デバイス** に更新しました。

#### Cloud App Security リリース 182 および 183

リリース日: 2020 年 9 月 6 日

- **Azure portal GA のアクセスとセッション制御** Azure portalのアプリの条件付きアクセス制御が一般公開されました。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。

#### Cloud App Security リリース 181

リリース日: 2020 年 8 月 9 日

- **新しい Cloud Discovery Menlo セキュリティ ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、Menlo Security CEF 形式をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。
- **Azure Active Directory (AD) Cloud App Discovery の名前がポータルに表示される** AD P1 ライセンスと P2 ライセンスAzure、ポータルの製品名が **Cloud App Discovery** に更新されました。 [Cloud App Discovery](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-aad) の詳細については、こちらをご覧ください。

#### Cloud App Security リリース 179 および 180

リリース日: 2020 年 7 月 26 日

- **新しい異常検出: 疑わしい OAuth アプリ ファイルのダウンロード アクティビティ** 異常検出を拡張し、OAuth アプリによる疑わしいダウンロード アクティビティを含めます。 新しい検出機能がすぐに使用できるようになり、OAuth アプリが Microsoft SharePoint または Microsoft OneDrive からユーザーにとって珍しい方法で複数のファイルをダウンロードしたときに自動的にアラートが表示されるようになりました。
- **セッション制御のプロキシ キャッシュを使用したパフォーマンスの向上 (段階的なロールアウト)** コンテンツ キャッシュ メカニズムを改善することで、セッション コントロールのパフォーマンスが向上しました。 改善されたサービスはさらに合理化され、セッション 制御を使用する際の応答性が向上します。 セッション コントロールはプライベート コンテンツをキャッシュせず、共有 (パブリック) コンテンツのみをキャッシュするように適切な標準に合わせて調整します。 詳細については、「 [セッション制御のしくみ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/classic-proxy-intro-aad#how-session-control-works)」を参照してください。
- **新機能: セキュリティ構成クエリを保存する** Azure、アマゾン ウェブ サービス (AWS)、Google Cloud Platform (GCP) のセキュリティ構成ダッシュボード フィルターのクエリを保存する機能が追加されました。 これにより、一般的なクエリを再利用することで、将来の調査をさらに簡単にすることができます。 [セキュリティ構成に](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config)関する推奨事項の詳細については、こちらをご覧ください。
- **強化された異常検出アラート** 異常検出アラートに提供する情報を拡張し、対応する MITRE ATT&CK 戦術へのマッピングを含めます。 このマッピングは、攻撃のフェーズと影響を理解し、調査を支援するのに役立ちます。 詳細については、「 [異常検出アラートを調査する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts)」を参照してください。
- **強化された検出ロジック: ランサムウェア アクティビティ** ランサムウェア アクティビティの検出ロジックが更新され、精度が向上し、アラート量が減少しました。 この異常検出ポリシーの詳細については、「 [ランサムウェア アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#ransomware-activity)」を参照してください。
- **ID セキュリティ体制レポート: タグの可視性** エンティティに関する追加の分析情報を提供するエンティティ タグを Identity Security Posture レポートに追加しました。 たとえば、 **機密** タグは、危険なユーザーを特定し、調査の優先順位を付けるのに役立ちます。 リスクの高い [ユーザーの調査について](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-ueba)詳しくは、こちらをご覧ください。

#### Cloud App Security リリース 178

リリース日: 2020 年 6 月 28 日

- **Google Cloud Platform の新しいセキュリティ構成 (段階的なロールアウト)** GCP CIS ベンチマークに基づいて、Google Cloud Platform のセキュリティに関する推奨事項を提供するために、マルチクラウド セキュリティ構成を拡張しました。 この新機能により、Cloud App Securityは、[Azureサブスクリプション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config-azure)、[AWS アカウント](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config-aws)、現在[の GCP プロジェクト](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config-gcp)など、すべてのクラウド プラットフォームでコンプライアンスの状態を監視するための単一のビューを組織に提供します。
- **新しいアプリ コネクタ GA** 一般公開されている API コネクタのポートフォリオに次のアプリ コネクタが追加され、organizationでのアプリの使用方法をより可視化して制御できます。

    - [GitHub Enterprise Cloud](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github)
    - [Google Cloud Platform](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-gcp)
    - [WorkDay](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workday)
- **新しいリアルタイムマルウェア検出 GA** ファイルのアップロードまたはダウンロード時に Microsoft Threat Intelligence を使用して潜在的なマルウェアを検出するために、セッション コントロールを拡張しました。 新しい検出は一般公開され、潜在的なマルウェアとして識別されたファイルを自動的にブロックするように構成できます。 詳細については、「 [アップロードまたはダウンロード時にマルウェアをブロックする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#block-malware-on-upload-or-download)」を参照してください。
- **任意の IdP GA を使用したアクセスとセッション制御の強化** 任意の ID プロバイダーで構成された SAML アプリに対するアクセス制御とセッション制御のサポートが一般公開されました。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
- **危険なマシン調査の強化** Cloud App Securityは、シャドウ IT 検出調査の一環として危険なマシンを識別する機能を提供します。 ここでは、Microsoft Defender 高度な脅威保護 **Machine のリスク レベル**を**マシン** ページに追加し、アナリストがorganization内のマシンを調査する際により多くのコンテキストを提供します。 詳細については、「[Cloud App Securityのデバイスを調査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-investigation)する」を参照してください。
- **新機能: セルフサービスによるアプリ コネクタの無効化 (段階的なロールアウト)** Cloud App Securityでアプリ コネクタを直接無効にする機能が追加されました。 詳細については、「 [アプリ コネクタを無効にする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#disable-app-connectors)」を参照してください。

#### Cloud App Security リリース 177

リリース日: 2020 年 6 月 14 日

- **新しいリアルタイムマルウェア検出 (プレビュー、段階的ロールアウト)** ファイルのアップロードまたはダウンロード時に Microsoft Threat Intelligence を使用して潜在的なマルウェアを検出するために、セッション コントロールを拡張しました。 新しい検出はすぐに利用できるようになりました。また、潜在的なマルウェアとして識別されたファイルを自動的にブロックするように構成できます。 詳細については、「 [アップロードまたはダウンロード時にマルウェアをブロックする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#block-malware-on-upload-or-download)」を参照してください。
- **アクセスとセッション制御に対する新しいアクセス トークンのサポート** アプリにアクセスおよびセッション制御をオンボードするときに、アクセス トークンとコード要求をログインとして扱う機能が追加されました。 トークンを使用するには、設定歯車アイコンを選択し、[ **条件付きアクセス アプリ制御**] を選択し、関連するアプリ (3 つのドット メニュー &gt;**アプリの編集**) を編集し、[ **アクセス トークンとコード要求をアプリ ログインとして扱う**] を選択し、[保存] を選択 **します**。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
- **セッション コントロールの拡張プロキシ URL サフィックス (段階的なロールアウト)** 2020 年 6 月 7 日、拡張プロキシ セッション コントロールを段階的にロールアウトし、名前付きリージョンを含まない 1 つの統合サフィックスを使用しました。 たとえば、ユーザーには、`<AppName>.mcas.ms`ではなく`<AppName>.<Region>.cas.ms`サフィックスが表示されます。 ネットワーク アプライアンスまたはゲートウェイ内のドメインを定期的にブロックする場合は、[ [アクセスとセッションの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls)] の下に一覧表示されているすべてのドメインを許可してください。
- **新しいドキュメント** Cloud App Securityドキュメントが拡張され、次の新しいコンテンツが含まれています。

    - **[Cloud App Security REST API の使用](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-introduction)**: API 機能について学習し、アプリケーションとCloud App Securityの統合を開始します。
    - **[異常検出アラートを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts)**: 利用可能な UEBA アラート、その意味、発生するリスクの特定、侵害の範囲の把握、状況を修復できるアクションについて理解します。

#### Cloud App Security リリース 176

リリース日: 2020 年 5 月 31 日

- **新しいアクティビティプライバシー機能** アクティビティを非公開にする機能を使用して、監視するユーザーをきめ細かく判断する機能が強化されました。 この新機能を使用すると、アクティビティが既定で非表示になるグループ メンバーシップに基づいてユーザーを指定できます。 承認された管理者のみが、これらのプライベート アクティビティを表示し、各インスタンスがガバナンス ログで監査されるように選択できます。 詳細については、「 [アクティビティのプライバシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-privacy)」を参照してください。
- **Azure Active Directory (Azure AD) ギャラリーとの新しい統合** Microsoft では、Azure AD とのネイティブ統合を使用して、Cloud App Catalog 内のアプリから対応する Azure AD ギャラリー アプリに直接移動し、ギャラリーで管理する機能を提供しました。 詳細については、「[Azure AD ギャラリーを使用してアプリを管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-shadow-it)する」を参照してください。
- **選択したポリシーで利用可能な新しいフィードバック オプション** フィードバックを受け取り、どのように役立つかを学ぶことに関心があります。 そのため、新しいフィードバック ダイアログを使用すると、ファイル、異常検出、またはセッション ポリシーを作成、変更、または削除するときに、Cloud App Securityの改善に役立つ機会が得られます。
- **セッション コントロールの拡張プロキシ URL サフィックス (段階的なロールアウト)** 2020 年 6 月 7 日から、拡張プロキシ セッション コントロールを段階的にロールアウトし、名前付きリージョンを含まない 1 つの統合サフィックスを使用します。 たとえば、ユーザーには、`<AppName>.mcas.ms`ではなく`<AppName>.<Region>.cas.ms`サフィックスが表示されます。 ネットワーク アプライアンスまたはゲートウェイ内のドメインを定期的にブロックリストする場合は、[ [アクセスとセッションの制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls)] の下に一覧表示されているすべてのドメインを許可してください。
- **セッション制御のパフォーマンスの向上 (段階的なロールアウト)** プロキシ サービスのネットワーク パフォーマンスが大幅に向上しました。 改善されたサービスはさらに合理化され、セッション 制御を使用する際の応答性が向上します。
- **新しい危険なアクティビティ検出: 異常なログオンに失敗しました** 危険な動作を検出するために、現在の機能を拡張しました。 新しい検出がすぐに利用できるようになり、異常な失敗したログイン試行が特定されたときにアラートが自動的に有効になります。 異常なログイン試行の失敗は、 *パスワード スプレー* ブルート フォース攻撃の可能性を示している可能性があります ( *低および低速* の方法とも呼ばれます)。 この検出は、ユーザーの [全体的な調査優先度スコア](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-ueba) に影響します。
- **テーブル エクスペリエンスの強化** テーブルの表示方法をカスタマイズして改善するために、列の幅を拡大または狭くできるように、テーブル列の幅を変更する機能が追加されました。 また、テーブル設定メニューを選択し、[ **既定の幅**] を選択して、元のレイアウトを復元することもできます。

#### Cloud App Security リリース 175

リリース日: 2020 年 5 月 17 日

- **新しい Shadow IT Discovery と Corrata の統合 (プレビュー)** Corrata とのネイティブ統合が追加され、アプリの使用とアプリアクセスの制御に対するシャドウ IT の可視性が提供されます。 詳細については、「[Cloud App Securityと Corrata の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/corrata-integration)」を参照してください。
- **新しい Cloud Discovery ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、FirePOWER 6.4 ログ形式で Corrata と Cisco ASA をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。
- **拡張ダッシュボード (段階的なロールアウト)**ポータルデザインの継続的な改善の一環として、改善されたCloud App Securityダッシュボードを段階的にロールアウトしています。 ダッシュボードはフィードバックに基づいて最新化され、更新されたコンテンツとデータを使用してユーザー エクスペリエンスが強化されます。 詳細については、「 [拡張ダッシュボードの段階的なデプロイ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/classic-daily-activities-to-protect-your-cloud-environment)」を参照してください。
- **強化されたガバナンス: 異常検出のためにユーザーが侵害されたことを確認する** 異常ポリシーに対する現在のガバナンス アクションを拡張し、[ **ユーザーの侵害の確認]** を含め、疑わしいユーザー アクティビティから環境をプロアクティブに保護できるようになりました。 詳細については、「 [アクティビティ ガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions#activity-governance-actions)」を参照してください。

#### Cloud App Security リリース 173 および 174

リリース日: 2020 年 4 月 26 日

- **アラートの新しい SIEM エージェント CEF 形式**汎用 SIEM サーバーで使用される CEF ファイルで提供されるアラート情報を強化する取り組みの一環として、次のクライアント フィールドを含むように形式を拡張しました。
    - IPv4 アドレス
    - IPv6 アドレス
    - IP アドレスの場所

        詳細については、 [CEF ファイル形式に関するページ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem#sample-cloud-app-security-alerts-in-cef-format)を参照してください。
- **強化された検出ロジック: 不可能な移動** 不可能な移動の検出ロジックが更新され、精度が向上し、アラート量が減少しました。 この異常検出ポリシーの詳細については、「 [旅行不可](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)」を参照してください。

##### Cloud App Security リリース 172

リリース日: 2020 年 4 月 5 日

- **任意の IdP を使用したアクセスとセッション制御の強化 (プレビュー)** アクセスとセッションの制御で、任意の ID プロバイダーで構成された SAML アプリがサポートされるようになりました。 この新機能のパブリック プレビューが段階的にロールアウトされるようになりました。詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
- **ユーザーとマシンの新しい一括ディーン化** 調査中の 1 つ以上のユーザーとマシンを学部長化するプロセスを拡張し、簡略化しました。 一括のディーンニミ化の詳細については、「 [データの匿名化のしくみ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-anonymizer#how-data-anonymization-works)」を参照してください。

##### Cloud App Security リリース 170 および 171

リリース日: 2020 年 3 月 22 日

- **新しい異常検出: クラウド リソースの異常なリージョン (プレビュー)** AWS の異常な動作を検出するために、現在の機能を拡張しました。 新しい検出がすぐに利用できるようになりました。アクティビティが通常実行されていない AWS リージョンでリソースが作成されたときに自動的にアラートが表示されるようになりました。 攻撃者は、多くの場合、organizationの AWS クレジットを使用して、暗号マイニングなどの悪意のあるアクティビティを実行します。 このような異常な動作を検出すると、攻撃を軽減するのに役立ちます。
- **Microsoft Teamsの新しいアクティビティ ポリシー テンプレート** Cloud App Securityでは、次の新しいアクティビティ ポリシー テンプレートが提供され、Microsoft Teamsで疑わしい可能性のあるアクティビティを検出できるようになりました。

    - **アクセス レベルの変更 (Teams):** チームのアクセス レベルがプライベートからパブリックに変更されたときのアラート。
    - **外部ユーザーの追加 (Teams):** 外部ユーザーがチームに追加されたときのアラート。
    - **一括削除 (Teams):** ユーザーが多数のチームを削除したときにアラートを生成します。
- **Azure Active Directory (Azure AD) Identity Protection 統合** Cloud App Securityに取り込まれるAZURE AD Identity Protection アラートの重大度を制御できるようになりました。 さらに、**AZURE AD Risky サインイン**検出をまだ有効にしていない場合は、重大度の高いアラートを取り込むための検出が自動的に有効になります。 詳細については、「[Azure Active Directory Identity Protection 統合」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/aadip-integration)参照してください。

##### Cloud App Security リリース 169

リリース日: 2020 年 3 月 1 日

- **Workday の新しい検出** Workday の現在の異常な動作アラートを拡張しました。 新しいアラートには、次のユーザー位置情報検出が含まれます。

    - [匿名 IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-anonymous-ip-addresses)
    - [頻度の低い国/地域からのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)
    - [疑わしい IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)
    - [不可能な移動](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)
- **拡張 Salesforce ログ収集** Cloud App Securityでは、Salesforce の 1 時間ごとのイベント ログがサポートされるようになりました。 時間単位のイベント ログを使用すると、ユーザー アクティビティをほぼリアルタイムで高速で監視できます。 詳細については、「 [Salesforce の接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-salesforce)」を参照してください。
- **マスター アカウントを使用した AWS セキュリティ構成のサポート** Cloud App Securityマスター アカウントの使用がサポートされるようになりました。 マスター アカウントを接続すると、すべてのリージョンのすべてのメンバー アカウントのセキュリティに関する推奨事項を受け取ることができます。 マスター アカウントでの接続の詳細については、「[AWS セキュリティ構成をDefender for Cloud Appsに接続する方法](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-aws)」を参照してください。
- **最新のブラウザーに対するセッション コントロールのサポート** Cloud App Security セッション コントロールには、Chromiumに基づく新しい Microsoft Edge ブラウザーのサポートが含まれるようになりました。 最新バージョンのインターネット エクスプローラーと旧バージョンの Microsoft Edge は引き続きサポートされますが、サポートは制限されており、新しい Microsoft Edge ブラウザーの使用をお勧めします。

##### Cloud App Security リリース 165、166、167、および 168

リリース日: 2020 年 2 月 16 日

- **Microsoft Defender ATP を使用した承認されていないアプリの新しいブロック** Cloud App Securityは、Microsoft Defender 高度な脅威保護 (ATP) とのネイティブ統合を拡張しました。 ATP のネットワーク保護機能を使用して、承認されていないとマークされたアプリへのアクセスMicrosoft Defenderブロックできるようになりました。 詳細については、「 [承認されていないクラウド アプリへのアクセスをブロックする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)」を参照してください。
- **新しい OAuth アプリの異常検出** 悪意のある OAuth アプリの同意を検出するために、現在の機能を拡張しました。 新しい検出がすぐに利用できるようになり、環境内で悪意のある可能性のある OAuth アプリが承認されたときに自動的にアラートが有効になります。 この検出では、Microsoft のセキュリティ調査と脅威インテリジェンスの専門知識を使用して、悪意のあるアプリを識別します。
- **ログ コレクターの更新** Docker ベースのログ コレクターは、次の重要な更新プログラムで強化されました。

    - コンテナー OS バージョンのアップグレード
    - Java セキュリティの脆弱性パッチ
    - Syslog サービスのアップグレード
    - 安定性とパフォーマンスの向上

        環境をこの新しいバージョンにアップグレードすることを強くお勧めします。 詳細については、「 [ログ コレクターのデプロイ モード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker#related-content)」を参照してください。
- **ServiceNow ニューヨークのサポート** Cloud App Security ServiceNow の最新バージョン (ニューヨーク) がサポートされるようになりました。 ServiceNow のセキュリティ保護については、「[ServiceNow を Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)」を参照してください。
- **強化された検出ロジック: 不可能な移動** 不可能な移動の検出ロジックが更新され、カバレッジが強化され、精度が向上しました。 この更新プログラムの一環として、 [企業ネットワークからの移動が不可能](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)な場合の検出ロジックも更新しました。
- **アクティビティ ポリシーの新しいしきい値** アラートの量を管理するのに役立つ [アクティビティ ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-activity-policies) のしきい値が追加されました。 数日間、大量の一致をトリガーするポリシーは自動的に無効になります。 これに関するシステム アラートを受け取った場合は、追加のフィルターを追加してポリシーを調整するか、レポート目的でポリシーを使用している場合は、代わりにクエリとして保存することを検討してください。

### 2019年製Updates

#### Cloud App Security リリース 162、163、および 164

リリース日: 2019 年 12 月 8 日

- **SIEM アクティビティとアラートを CEF 形式で変更する** Cloud App Securityから SIEM に送信されるアクティビティとアラート情報の[ポータル URL 形式 (CS1)](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem#sample-cloud-app-security-alerts-in-cef-format) が`https://<tenant_name>.portal.cloudappsecurity.com`に変更され、データ センターの場所が含まれるようになりました。 ポータル URL にパターン マッチングを使用しているお客様は、この変更を反映するようにパターンを更新する必要があります。

#### Cloud App Security リリース 160 および 161

リリース日: 2019 年 11 月 3 日

- **Azure Sentinelの検出データ (プレビュー)** Cloud App SecurityがAzure Sentinelと統合されるようになりました。 アラートと検出データをAzure Sentinelと共有すると、次の利点があります。

    - より詳細な分析のために、検出データと他のデータ ソースとの相関関係を有効にします。
    - すぐに使えるダッシュボードを使用して Power BI でデータを表示するか、独自の視覚化を構築します。
    - Log Analytics を使用すると、保持期間が長くなります。

    詳細については、「[Azure Sentinel統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)」を参照してください。
- **Google Cloud Platform コネクタ (プレビュー)** Cloud App Securityは、アマゾン ウェブ サービスやAzure以外にも IaaS 監視機能を拡張し、現在は Google Cloud Platform をサポートしています。 これにより、Cloud App Securityを使用して、すべての GCP ワークロードをシームレスに接続して監視できます。 接続により、次のような GCP 環境を保護するための強力なツールセットが提供されます。

    - 管理コンソールと API 呼び出しを通じて実行されたすべてのアクティビティを表示します。
    - カスタム ポリシーを作成し、定義済みのテンプレートを使用して危険なイベントに関するアラートを生成する機能。
    - すべての GCP アクティビティは、異常検出エンジンによってカバーされ、不可能な移動、不審な大量アクティビティ、新しい国/地域からのアクティビティなど、疑わしい動作に対して自動的にアラートを生成します。

    詳細については、「[Google ワークスペースをMicrosoft Defender for Cloud Appsに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-google-workspace#connect-google-workspace-to-microsoft-defender-for-cloud-apps)」を参照してください。
- **新しいポリシー テンプレート** Cloud App Securityには、Google Cloud Platform のセキュリティに関するベスト プラクティス用の新しい組み込みのアクティビティ ポリシー テンプレートが含まれるようになりました。
- **強化された Cloud Discovery ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery の組み込みログ パーサーで、Ironport WSA 10.5.1 ログ形式がサポートされるようになりました。
- **セッション コントロール用のカスタマイズ可能なユーザー ランディング ページ** セッション ポリシーが適用されているアプリに移動するときにユーザーに表示されるランディング ページを管理者がカスタマイズする機能が開始されました。 organizationのロゴを表示し、表示されるメッセージをカスタマイズできるようになりました。 カスタマイズを開始するには **、[設定]** ページに移動し、[ **Cloud Access App Control**] で [ **ユーザーの監視**] を選択します。
- **新しい検出**

    - **疑わしい AWS ログ サービスの変更 (プレビュー)**: ユーザーが CloudTrail ログ サービスに変更を加えたときにアラートが表示されます。 たとえば、攻撃者は多くの場合、CloudTrail で監査をオフにして、攻撃のフットプリントを非表示にします。
    - **複数の VM 作成アクティビティ**: 学習したベースラインと比較して、ユーザーが異常な数の VM 作成アクティビティを実行するとアラートが表示されます。 これで AWS に適用されます。

#### Cloud App Security リリース 159

リリース日: 2019 年 10 月 6 日

- **新しい Cloud Discovery ContentKeeper ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、ContentKeeper ログ形式をサポートする組み込みのログ パーサーが含まれています。 サポートされているログ パーサーの一覧については、「 [サポートされているファイアウォールとプロキシ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery#supported-firewalls-and-proxies)」を参照してください。
- **新しい検出** 次の新しい異常検出ポリシーは、すぐに使用でき、自動的に有効になります。

    - **疑わしいメール削除アクティビティ (プレビュー)** ユーザーが通常とは異なるメール削除アクティビティを実行すると、アラートが表示されます。 このポリシーは、電子メール経由のコマンド アンド コントロール通信 (C&C/C2) などの潜在的な攻撃ベクトルによって侵害される可能性があるユーザー メールボックスを検出するのに役立ちます。
    - **複数の Power BI レポート共有 (プレビュー)** 学習したベースラインと比較して、ユーザーが通常とは異なる数の Power BI レポート共有アクティビティを実行するとアラートが表示されます。
    - **複数の VM 作成アクティビティ (プレビュー)** 学習したベースラインと比較して、ユーザーが通常とは異なる数の VM 作成アクティビティを実行するとアラートが表示されます。 現在、Azureに適用されます。
    - **複数のストレージ削除アクティビティ (プレビュー)** 学習したベースラインと比較して、ユーザーが異常な数のストレージ削除アクティビティを実行するとアラートが表示されます。 現在、Azureに適用されます。

#### Cloud App Security リリース 158

リリース日: 2019 年 9 月 15 日

- **Cloud Discovery エグゼクティブ レポート名をカスタマイズする** Cloud Discovery エグゼクティブ レポートには、organization全体でのシャドウ IT の使用の概要が表示されます。 これで、レポート名を生成する前にカスタマイズすることができます。 詳細については、「 [Cloud Discovery エグゼクティブ レポートの生成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#generate-a-cloud-discovery-executive-report)」を参照してください。
- **新しいポリシーの概要レポート** Cloud App Securityはポリシーの一致を検出し、定義されている場合は、クラウド環境をより深く理解するために使用できるアラートをログに記録します。 これで、ポリシーごとに集計されたアラート メトリックを示すポリシーの概要レポートをエクスポートして、ポリシーを監視、理解、カスタマイズして、organizationをより適切に保護できるようになりました。 レポートのエクスポートの詳細については、「 [ポリシーの概要レポート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies#policies-overview-report)」を参照してください。

#### Cloud App Security リリース 157

リリース日: 2019 年 9 月 1 日

- **リマインダー: 9 月 8 日の TLS 1.0 および 1.1 のサポート終了** Microsoft は、クラス最高の暗号化を提供するために、すべてのオンライン サービスをトランスポート層セキュリティ (TLS) 1.2 以降に移行しています。 そのため、2019 年 9 月 8 日の時点で、Cloud App Securityは TLS 1.0 と 1.1 をサポートしなくなり、これらのプロトコルを使用した接続はサポートされません。 変更がユーザーにどのような影響を与えるかについて詳しくは、 [ブログ記事をご](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/end-of-support-for-tls-1-0-and-1-1-in-microsoft-cloud-app/ba-p/770507)覧ください。
- **新しい検出 – 疑わしいMicrosoft Power BI共有 (プレビュー)** 新しい疑わしい Power BI レポート共有ポリシーがすぐに使用できるようになりました。また、機密性の高い可能性のある Power BI レポートがorganizationの外部で疑わしいと共有されている場合に自動的にアラートを生成できるようになりました。
- **OAuth アプリ監査の新しいエクスポート機能** Cloud App Securityは、すべての OAuth 承認アクティビティを監査して、実行されたアクティビティの包括的な監視と調査を提供します。 これで、特定の OAuth アプリを承認したユーザーの詳細をエクスポートして、ユーザーに関する追加情報を提供し、さらに分析するために使用することもできます。
- **Okta イベント監査の強化** Cloud App Securityでは、Okta によってリリースされた新しいシステム ログ API がサポートされるようになりました。 Okta の接続の詳細については、「 [Okta の接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-okta)」を参照してください。
- **Workday コネクタ (プレビュー)** Workday で新しいアプリ コネクタを使用できるようになりました。 Workday をCloud App Securityに接続してアクティビティを監視し、そのユーザーとアクティビティを保護できるようになりました。 詳細については、「 [Connect Workday](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-workday)」を参照してください。
- **"パスワード ポリシー" リスク要因の強化された評価** Cloud App Catalog では、 **パスワード ポリシー** のリスク要因に関する詳細な評価が提供されるようになりました。 その情報アイコンにマウス ポインターを合わせると、アプリによって適用される特定のポリシーの詳細が表示されます。

#### Cloud App Security リリース 156

リリース日: 2019 年 8 月 18 日

- **新しい Cloud Discovery ログ パーサー** Cloud App Security Cloud Discovery では、さまざまなトラフィック ログが分析され、アプリのランク付けとスコア付けが行われます。 Cloud Discovery には、Stormshield と Forcepoint LEEF のログ形式をサポートする組み込みのログ パーサーが含まれています。
- **アクティビティ ログの機能強化** Cloud App Securityでは、環境内のアプリによって実行される未分類のアクティビティをより可視化できるようになりました。 これらのアクティビティは、アクティビティ ログとアクティビティ ポリシーでも使用できます。 未分類のアクティビティを表示するには、[ **種類** ] フィルターで [ **未指定**] を選択します。 アクティビティ フィルターの詳細については、「アクティビティ フィルター [とクエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries)」を参照してください。
- **危険なユーザー調査の強化** Cloud App Securityは、特定のグループ、アプリ、さらにはロール別に [**ユーザーとアカウント**] ページで危険なユーザーを識別する機能を提供します。 これで、調査の優先度スコアによって、organization内のユーザーを**調査**することもできます。 詳細については、「 [調査の優先順位スコアについて」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-ueba#risk-score)を参照してください。
- **アクティビティ ポリシーの機能強化** アクティビティ オブジェクトに基づいてアクティビティ ポリシー アラートを作成できるようになりました。 たとえば、この機能を使用すると、Azure Active Directory 管理ロールに対する変更に関するアラートを作成できます。 アクティビティ オブジェクトの詳細については、「 [アクティビティ フィルター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries#activity-filters)」を参照してください。

#### Cloud App Security リリース 155

リリース日: 2019 年 8 月 4 日

- **新しいポリシー テンプレート** Cloud App Securityには、AWS セキュリティのベスト プラクティス用の新しい組み込みのアクティビティ ポリシー テンプレートが含まれるようになりました。
- **通知: 9 月 8 日の TLS 1.0 および 1.1 のサポート終了** Microsoft は、クラス最高の暗号化を提供するために、すべてのオンライン サービスをトランスポート層セキュリティ (TLS) 1.2 以降に移行しています。 そのため、2019 年 9 月 8 日の時点で、Cloud App Securityは TLS 1.0 と 1.1 をサポートしなくなり、これらのプロトコルを使用した接続はサポートされません。 変更がユーザーにどのような影響を与えるかについて詳しくは、 [ブログ記事をご](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/end-of-support-for-tls-1-0-and-1-1-in-microsoft-cloud-app/ba-p/770507)覧ください。
- **対話型サインイン アクティビティの強化されたロジック (段階的なロールアウト)** Azure Active Directory サインイン アクティビティが対話型であるかどうかを識別するための新しいロジックを段階的にロールアウトしています。 新しいロジックにより、ユーザーによって開始されたサインイン アクティビティのみを表示するCloud App Securityの機能が強化されます。

#### Cloud App Security リリース 154

リリース日: 2019 年 7 月 21 日

- **任意のアプリの条件付きアクセス アプリ制御のオンボードとデプロイが GA になりました** 先月、任意のアプリの条件付きアクセス アプリ制御をプレビューして以来、途方もないフィードバックを受け取り、GA を発表することに興奮しています。 この新機能を使用すると、セッションとアクセス ポリシーを操作する任意の Web アプリをデプロイし、強力なリアルタイムの監視と制御を実現できます。
- **AWS のセキュリティ構成評価** Cloud App Securityは、CIS コンプライアンスに関する Amazon Web Services 環境のセキュリティ構成評価を取得する機能を段階的にロールアウトし、構成とセキュリティ制御の欠落に関する推奨事項を提供しています。 この機能により、接続されているすべての AWS アカウントのコンプライアンス状態を監視するための 1 つのビューが組織に提供されます。
- **OAuth アプリの異常検出** 疑わしい OAuth アプリを検出するために、現在の機能を拡張しました。 organizationで承認された OAuth アプリのメタデータをプロファイリングして、悪意のある可能性のあるアプリを特定する 4 つの新しい検出がすぐに利用できるようになりました。

#### Cloud App Security リリース 153

リリース日: 2019 年 7 月 7 日

- **Dropbox のサポートの強化** Cloud App Security Dropbox の**ごみ箱**ガバナンス アクションがサポートされるようになりました。このガバナンス アクションは、ファイル ポリシーの一部として手動または自動で使用できます。
- **Cloud Access App Control 用の新しいおすすめのアプリ** 次の注目のアプリの条件付きアクセス アプリ制御が一般公開されました。

    - OneDrive for Business
    - SharePoint オンライン
    - Azure DevOps
    - エクスチェンジ・オンライン
    - Power BI
- **マルウェアとして識別されたファイルを承認する** Cloud App Securityは、接続されているアプリのファイルをスキャンして、DLP の露出とマルウェアを検出します。 これで、マルウェアとして識別されたが、調査後に安全であると確認されたファイルを承認できるようになりました。 ファイルを承認すると、マルウェア検出レポートから削除され、このファイルの将来の一致が抑制されます。 マルウェア検出の詳細については、「[Cloud App Security異常検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

#### Cloud App Security リリース 152

リリース日: 2019 年 6 月 23 日

- **任意のアプリに条件付きアクセス アプリ制御をデプロイする (プレビュー)** 注目のアプリケーションに対して既に提供されている豊富なサポートに加えて、条件付きアクセス アプリ制御のサポートを任意の Web アプリに拡張したことをお知らせ [します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)。 この新機能を使用すると、セッションとアクセス ポリシーを操作する任意の Web アプリをデプロイし、強力なリアルタイムの監視と制御を実現できます。 たとえば、Azure Information Protectionラベルを使用してダウンロードを保護したり、機密性の高いドキュメントのアップロードをブロックしたり、監査を提供したりできます。
- **ポータル アクティビティの監査** Cloud App Securityポータルのすべての管理者アクティビティを監査して、実行されたアクティビティの包括的な監視と調査を提供します。 また、特定のユーザーを調査している管理者の監査や特定のアラートの表示など、さらに調査と分析を行うために、最大 90 日間のアクティビティをエクスポートすることもできます。 ログをエクスポートするには、[ **管理者アクセス** 設定の管理] ページに移動します。
- **カスタム セッションがポータルからサインアウトCloud App Security** 指定した期間を超えてアイドル状態になっているポータルに対して、管理者セッションから自動サインアウトを構成できるようになりました。

#### Cloud App Security リリース 151

リリース日: 2019 年 6 月 9 日

- **ハイブリッド UEBA - Azure ATP とのネイティブ統合 (プレビュー)** Cloud App Security Azure ATP とネイティブに統合され、クラウド アプリとオンプレミス ネットワークの両方で ID アクティビティの単一ビューが提供されるようになりました。 詳細については、「[高度な脅威保護 統合Azure](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mdi-integration)」を参照してください。
- **UEBA の機能強化** レーダーを下回る脅威を特定するために、Cloud App Securityでは独自のプロファイリングを使用して、個々のアクティビティとアラートのリスク スコアを提供できるようになりました。 リスク スコアを使用して、アラートをトリガーするのに十分な疑いがないアクティビティを特定できます。 ただし、リスク スコアをユーザーの**調査優先度スコア**に集計することで、Cloud App Securityは危険な動作を特定し、調査に集中するのに役立ちます。 これらの新機能は、再設計されたユーザー ページで利用できるようになりました。
- **Cloud App Catalog に追加された新しいリスク要因** Cloud App Catalog には、ビジネス継続性のサポートのために Cloud App Catalog のアプリを評価できるようにするためのディザスター リカバリー 計画のリスク要因が含まれるようになりました。
- **Microsoft Flow コネクタ GA** 昨年 Microsoft Cloud App Security の Microsoft Flow コネクタのサポートをプレビューしたので、コネクタは一般公開されました。
- **ファイル ポリシーの自動ガバナンス強化** Cloud App Securityでは、ファイル ポリシーの**ごみ箱**ガバナンス アクションの構成がサポートされるようになりました。このガバナンス アクションを使用すると、ファイルをごみ箱フォルダーに自動的に移動できます。
- **Google ドライブのサポートの強化** Cloud App Securityでは、Google Drive の**ごみ箱**ガバナンス アクションがサポートされるようになりました。このガバナンス アクションを使用すると、Google Drive ファイルをごみ箱フォルダーに移動できます。
- **アプリ管理者ロールとグループ管理者ロールの新しいアクセス許可***アプリ/インスタンス管理者* ロールと *ユーザー グループ管理者* ロールが読み取り専用アクセスをサポートするようになりました。
- **レガシ認証サインイン アクティビティ (段階的なロールアウト)** Cloud App Security、ActiveSync などのレガシ プロトコルを使用する Active Directory サインイン アクティビティAzure表示されるようになりました。 これらのサインイン アクティビティはアクティビティ ログで表示でき、ポリシーを構成するときに使用できます。

#### Cloud App Security リリース 150

リリース日: 2019 年 5 月 26 日

- **アラートのエクスポートの改善** [ **アラート** ] ページからアラートを CSV にエクスポートすると、結果にアラート解決または却下の日付が含まれるようになります。

#### Cloud App Security リリース 148 および 149

リリース日: 2019 年 5 月 12 日

- **利用可能な Webex アプリ コネクタ** パブリック プレビューで Cisco Webex Teams で新しいアプリ コネクタを使用できるようになりました。 Microsoft Cloud App Securityを Cisco Webex Teams に接続して、ユーザー、アクティビティ、ファイルを監視および保護できるようになりました。 詳細については、「Webex の[接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-webex)」を参照してください。
- **Microsoft Data Classification Service の新しい場所**[Microsoft データ分類サービス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection) は、オーストラリア、インド、カナダ、日本の 4 つの新しい場所で利用できるようになりました。 Office テナントがこれらの場所にある場合は、Microsoft Cloud App Security ファイル ポリシーのコンテンツ検査方法として Microsoft Data Classification Service を利用できるようになりました。
- **シャドウ PaaS と IaaS の検出** Microsoft Cloud App Securityはクラウド検出機能を拡張し、現在は、Microsoft Azure、アマゾン ウェブ サービス、Google Cloud Platform などの IaaS および PaaS ソリューションでホストされているリソースにシャドウ IT も提供しています。 Cloud Discovery では、IaaS と PaaS の上で実行されるカスタム アプリ、作成されているストレージ アカウントなどを可視化できるようになりました。 この新しい機能を使用して、存在するリソース、各リソースにアクセスするリソース、および送信されるトラフィックの量を検出します。
- **アプリの構成証明** Microsoft Cloud App Securityコンプライアンスとリスク評価により、クラウド プロバイダーは Cloud App Catalog でアプリを最新の状態に証明できるようになりました。 このパイロットを使用すると、クラウド プロバイダーは、Cloud App Catalog のリスク属性に基づいて自己構成証明アンケートに記入し、Cloud App Securityのリスク評価が正確かつ最新であることを確認できます。 ユーザーは、(Cloud App Security チームによって評価されるのではなく) プロバイダーによって証明されたリスク属性と、各属性がプロバイダーによって送信されたタイミングを示すことができます。 詳細については、「 [アプリの構成証明](https://learn.microsoft.com/ja-jp/defender-cloud-apps/attest-your-app)」を参照してください。
- **Microsoft 365 ワークロードの細分性** Microsoft 365 を Microsoft Cloud App Securityに接続するときに、接続するワークロードを制御できるようになりました。 たとえば、アクティビティ監視のために Microsoft 365 を接続することに関心があるお客様は、接続プロセス中に、または既存の Microsoft 365 コネクタを編集することで、これを行うことができます。 この変更の一環として、OneDrive と SharePoint は別のコネクタとして表示されなくなりますが、Microsoft *365 ファイル ワークロードとして Microsoft 365* コネクタに含まれます。 既存の Microsoft 365 コネクタをお持ちのお客様は、この変更の影響を受けません。
- **Teams のサポートの強化** 機密性の高いコンテンツに基づいてセッション ポリシーを構成することで、Teams Web アプリでのメッセージ送信をリアルタイムで監視およびブロックできるようになりました。

#### Cloud App Security リリース 147

リリース日: 2019 年 4 月 14 日

- **新しい Cloud Discovery ログ パーサー** Cloud App Security Cloud Discovery には、Palo Alto LEEF ログ形式をサポートする組み込みのログ パーサーが含まれるようになりました。
- **セッション ポリシーの更新**

    - **セッション ポリシーの追加コンテンツ検査方法: セッション ポリシー**を設定するときに、ファイルのコンテンツ検査方法として [データ分類サービス] を選択できるようになりました。 データ分類サービスは、機密情報を識別するために使用するさまざまな組み込みの機密性の高い種類をユーザーに提供します。
    - **セッション ポリシーの拡張ファイルアクセス許可制御**: Cloud App Securityを使用してダウンロードを制御するセッション ポリシーを作成する場合、クラウド アプリからダウンロードするときに、読み取り専用などのユーザーごとのアクセス許可をドキュメントに自動的に適用できるようになりました。 これにより、より高い柔軟性と、構成済みの企業ラベルを超えて情報を保護する機能が提供されます。
    - **大きなファイルダウンロード制御**: セッション ポリシーでコンテンツ検査が有効になっている場合、ユーザーが大きなファイルをダウンロードしようとしたときの動作を制御できるようになりました。 ファイルが大きすぎてダウンロード時にスキャンできない場合は、ファイルがブロックされるか許可されるかを選択できます。

#### Cloud App Security リリース 146

リリース日: 2019 年 3 月 31 日

- **不可能な旅行の強化** 近隣の国/地域に対する専用サポートにより、不可能な旅行検出が強化されました。
- **汎用 CEF パーサーの追加属性のサポート** 一般的な CEF 形式に対する Cloud Discovery ログ パーサーのサポートが強化され、追加の属性がサポートされました。
- **Cloud Discovery レポートへのスコープ付きアクセス** 探索管理ロールに加えて、特定の探索レポートへのアクセスのスコープを設定できるようになりました。 この拡張機能を使用すると、特定のサイトと部署のデータに対する特権を構成できます。
- **新しいロールのサポート: グローバル リーダー** Microsoft Cloud App Security では、Azure AD グローバル 閲覧者ロールがサポートされるようになりました。 グローバル リーダーは、Microsoft Cloud App Securityのすべての側面への完全な読み取り専用アクセス権を持っていますが、設定を変更したり、アクションを実行したりすることはできません。

#### Cloud App Security リリース 145

リリース日: 2019 年 3 月 17 日

- **MICROSOFT DEFENDER ATP 統合が GA になりました** 昨年、Organizationでのシャドウ IT の検出を強化し、企業ネットワークを超えて拡張する [Windows Defender 高度な脅威保護 との統合](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/microsoft-cloud-app-security-and-windows-defender-atp-better/ba-p/263265)を発表しました。 1 回のクリックで有効になり、この一意の統合が一般公開されたことをお知らせします。
- **DYNAMICS 365 CRM サポート** Cloud App Security、DYNAMICS 365 CRM のリアルタイム監視と制御を追加し、ビジネス アプリケーションとこれらのアプリに格納されている機密性の高いコンテンツを保護できるようにします。 DYNAMICS 365 CRM で実行できる操作の詳細については、[こちらの記事](https://learn.microsoft.com/ja-jp/defender-cloud-apps/classic-proxy-intro-aad#how-it-works)を参照してください。

#### Cloud App Security リリース 144

リリース日: 2019 年 3 月 3 日

- **ハイブリッド環境の統合 SecOps 調査** 多くの組織にはハイブリッド環境があるため、攻撃はクラウドから開始され、オンプレミスにピボットされます。つまり、SecOps チームは複数の場所からこれらの攻撃を調査する必要があります。 Microsoft Cloud App Security、Azure ATP、Azure AD Identity Protection を含むクラウドとオンプレミスのソースからのシグナルを組み合わせることにより、Microsoft は、統合された ID とユーザー情報を 1 つのコンソールで提供することでセキュリティ アナリストを強化し、セキュリティ ソリューションを切り替える必要がなくなります。 これにより、SecOps チームにより多くの時間と適切な情報が得られ、より良い意思決定を行い、実際の ID の脅威とリスクを積極的に修復できます。 詳細については、「[ハイブリッド環境の統合 SecOps 調査](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/unified-secops-investigation-for-hybrid-environments/ba-p/360850)」を参照してください。
- **マルウェア検出のサンドボックス機能** (段階的なロールアウト) Cloud App Securityのマルウェア検出機能は、高度なサンドボックステクノロジを通じてゼロデイマルウェアを識別する機能を含むように拡張されています。 この機能の一環として、Cloud App Securityは疑わしいファイルを自動的に識別し、不審なファイルの動作と、ファイルに悪意 (マルウェア) があることを示すインジケーターを探すように爆発させます。 この変更の一環として、マルウェア検出ポリシーには、脅威インテリジェンスとサンドボックスでフィルター処理できる [検出の種類] フィールドが含まれるようになりました。
- **条件付きアクセスの更新** 条件付きアクセス アプリ制御では、次のアクティビティを監視およびブロックする機能が追加されました。

    - 任意のアプリでのファイルのアップロード - 既知のマルウェア拡張機能のアップロードの防止や、ユーザーがアップロードする前にAzure Information Protectionでファイルを保護するなどのシナリオを有効にします。
    - 任意のアプリにコピーして貼り付ける - ダウンロード、印刷、共有などのカスタム アクティビティの制御を既に含んでいたデータ流出の堅牢な制御を丸めます。
    - メッセージの送信 - パスワードなどの個人データが、Slack、Salesforce、Workplace などの一般的なコラボレーション ツールで共有されないようにFacebook。
    - セッション ポリシーに組み込みのテンプレートが含まれるようになりました。これにより、organizationは、リアルタイムの**コンテンツ検査に基づくアップロードのブロック**など、承認されたアプリに対する一般的なリアルタイム監視と制御を簡単に有効にすることができます。

#### Cloud App Security リリース 143

リリース日: 2019 年 2 月 17 日

- **アプリ インスタンスのスコープデプロイ** スコープ付きデプロイをアプリ インスタンス レベルで構成できるようになりました。これにより、細分性と制御性が向上します。
- **ロールの機能強化**

    - データ管理者およびセキュリティオペレーターの Microsoft 365 ロールが、Cloud App Securityでサポートされるようになりました。 データ管理者ロールを使用すると、ユーザーは関連するすべてのファイルを管理し、Cloud Discovery レポートを表示できます。 セキュリティオペレーターには、アラートを管理し、ポリシー構成を表示するアクセス許可があります。
    - セキュリティ閲覧者ロールで SIEM エージェントを構成できるようになりました。これにより、アクセス許可のスコープが向上します。
- **Microsoft Flow のサポート** Cloud App Securityは、Microsoft Flow のユーザー アクティビティを監視するようになりました。 サポートされているアクティビティは、Flow によって Microsoft 365 監査ログに報告されるアクティビティです。
- **アラート エンティティのグループ化** [ **アラート]** ページで、調査に役立つアラートに関連するエンティティがグループ化されるようになりました。

#### Cloud App Security リリース 142

リリース日: 2019 年 2 月 3 日

- **Azure AD でのセッション ポリシーの構成** AD 条件付きアクセスで直接、ユーザーを監視したり、ダウンロードをリアルタイムでブロックしたりするようにセッション ポリシー Azure構成できるようになりました。 引き続き、Cloud App Securityで直接高度なセッション ポリシーを構成できます。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
- **OAuth アプリの推奨クエリと保存されたクエリ** 推奨されるクエリが [OAuth アプリ] ページに追加され、OAuth アプリをフィルター処理するためのすぐに使用できる調査テンプレートが提供されています。 推奨されるクエリには、管理者によって承認されたアプリなど、危険なアプリを識別するためのカスタム フィルターが含まれます。 保存されたクエリを使用すると、アクティビティ ログページと検出ページで現在使用できる保存されたクエリと同様に、将来使用するためにカスタム クエリを保存できます。
- **Microsoft 365 監査の既定の構成** Cloud App Securityで Microsoft 365 アクティビティの監視を有効にする場合は、[Office セキュリティおよびコンプライアンス センター](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/turn-audit-log-search-on-or-off#turn-on-audit-log-search)で監査を有効にする必要があります。これは、[Microsoft 365 監査に変更](https://learn.microsoft.com/ja-jp/office/office-365-management-api/troubleshooting-the-office-365-management-activity-api#frequently-asked-questions-about-the-office-365-management-activity-api)が加えた結果です。 この変更は、Cloud App Securityで Microsoft 365 アクティビティの監視をまだ有効にしていない場合にのみ実行する必要があります。
- **拡張 Box のサポート** Cloud App Securityでは、Box の 2 つの新しいガバナンス アクションがサポートされるようになりました。

    - **共有リンクの有効期限** – このガバナンス アクションを使用すると、共有リンクの有効期限を設定でき、その後はアクティブになりません。
    - **共有リンクのアクセス レベルを変更** する – このガバナンス アクションを使用すると、共有リンクのアクセス レベルを会社のみ、コラボレーターのみ、パブリック間で変更できます。
- **OneDrive での複数の場所のサポート** Cloud App Securityでは、複数の地理的な場所に分散している場合でも、OneDrive ファイルを完全に可視化できるようになりました。 保護は、追加の場所とメインの場所にあるファイルで使用できるようになりました。
- **ポータル ナビゲーションの機能強化** Cloud App Security ポータルが強化され、ナビゲーションが向上し、Microsoft の他のセキュリティ サービスとCloud App Securityが適切に調整され、使いやすさが合理化されました。

#### Cloud App Security リリース 141

リリース日: 2019 年 1 月 20 日

- **クラウド リスク評価の機能強化**

    - クラウド アプリのリスク評価は、2 つの新しいエクスペリエンスで強化されました。
        - 新しい **データ型** 属性は、ユーザーがアプリにアップロードできるコンテンツの種類を評価します。 この属性を使用すると、organization内の各データ型の機密性に応じてアプリを評価できます。
        - アプリのより包括的なリスクの概要を取得するために、[ **ホスティング会社** ] 属性をクリックして、アプリのリスク評価からホスティング会社のリスク評価に簡単にピボットできるようになりました。
- **異常検出アラート調査のための拡張ファイル コンテキスト**

    - 異常検出の調査が強化され、アラートに関連するファイルに関連するより多くの分析情報を確認できます。 ファイル関連の異常なアクティビティ アラート (ダウンロード、共有、削除) に対してアラートがトリガーされると、このドリルダウンを使用できます。 たとえば、影響を受けるファイルのほとんどが同じフォルダーにある場合や、同じファイル拡張子を共有している場合は、アラートの [その他のリスク] セクションにこれらの分析情報が表示されます。
- **ファイル調査のためのクエリ**

    - Cloud App Securityカスタム クエリを作成および保存する機能は、[**ファイル**] ページに拡張されました。 **[ファイル**] ページのクエリを使用すると、詳細な調査のために再利用できるクエリ テンプレートを作成できます。

#### Cloud App Security リリース 139、140

リリース日: 2019 年 1 月 6 日

- **ファイル検出の変更** SharePoint と One Drive のすべてのユーザーと共有されているファイルは、[SharePoint と One Drive に加えられた変更により内部ファイルと](https://learn.microsoft.com/ja-jp/office365/troubleshoot/access-management/grant-everyone-claim-to-external-users)見なされるようになりました。 そのため、すべてのユーザーと共有されているファイルが検出された場合、ファイルは内部ファイルとして扱われます。これは、ファイルがポリシーによって処理され、ファイル ページに表示される方法に影響します。
- **ファイル監視の変更** 新規およびアイドル状態のお客様の既定のファイル監視動作が変更されました。 これで、 **設定**&gt;**Files** を使用して、この機能を有効にするには、ファイルの監視を有効にする必要があります。 既存のアクティブな顧客は、この変更の影響を受けることはありません。
- **異常検出ポリシーの高度なチューニング** 異常検出エンジンに影響を与えて、好みに応じてアラートを抑制または表示できるようになりました。

    - Impossible Travel ポリシーでは、秘密度スライダーを設定して、アラートがトリガーされる前に必要な異常な動作のレベルを決定できます。
    - また、頻度の低い国/地域からのアクティビティ、匿名 IP アドレス、疑わしい IP アドレス、および不可能な移動のアラートで、失敗したログインと成功したログインの両方を分析するか、成功したログインのみを分析するかを構成することもできます。
- **複数の信頼チェーンのサポート** 条件付きアクセス アプリ制御では、デバイス管理の一形態として、複数の信頼されたルート証明書または中間証明書の追加と使用がサポートされるようになりました。
- **新しい Cloud Discovery ロール** (段階的なロールアウト) Cloud App Securityでは、Cloud Discovery ユーザーに新しい管理者ロールが提供されるようになりました。 このロールを使用すると、管理者ユーザーのアクセスを、Cloud App Security ポータル内の Cloud Discovery の設定とデータのみにスコープを設定できます。
- **Microsoft Purview Information Protection統合ラベルのサポート** (段階的なロールアウト) Cloud App Securityでは、統合ラベルMicrosoft Purview Information Protectionサポートされるようになりました。 [Microsoft 365 Security and Compliance Center の分類ラベルを既に移行している](https://learn.microsoft.com/ja-jp/azure/information-protection/configure-policy-migrate-labels)お客様については、「Azure Information Protectionとの統合」で説明されているように、Cloud App Securityはこれらのラベル[を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)識別して操作します。

**PDF ファイルのラベル付けのサポート** (段階的なロールアウト) 統合ラベルを使用しているお客様の場合、Cloud App Securityは PDF ファイルの自動ラベル付けをサポートするようになりました。

### 2018年製Updates

#### Cloud App Security リリース 138

リリース日: 2018 年 12 月 9 日

- **Windows 上の Docker を使用したログの自動アップロード** Cloud App Securityでは、Docker for Windows を使用したWindows 10 (秋の作成者の更新) とバージョン 1709 以降のWindows Serverの自動ログ アップロードがサポートされるようになりました。 これを構成する方法の詳細と手順については、「 [Docker on Windows on Windows オンプレミス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker-windows)」を参照してください。
- Cloud App Security[は Microsoft Flow](https://learn.microsoft.com/ja-jp/power-automate/getting-started) と統合され、カスタム アラートの自動化とオーケストレーション プレイブックが提供されます。 詳細と統合手順については、「 [Microsoft Flow との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/flow-integration)」を参照してください。

#### Cloud App Security リリース 137

リリース日: 2018 年 11 月 25 日

- **Dynamics のサポートを追加しました** Cloud App Securityには、Microsoft 365 監査ログでサポートされている Microsoft Dynamics アクティビティのサポートが含まれるようになりました。
- **暗号化されたコンテンツのスキャン (プレビュー)** Cloud App Securityでは、保護ラベルによって保護されているコンテンツAzure Information Protectionスキャンできるようになりました。 これにより、Azure Information Protectionによって既に暗号化されているファイルでも、機密性の高いコンテンツを見つけることができます。
- **頭を上げる - 新しい用語!** 明確にするために、アプリのアクセス許可機能の名前が変更されました。現在は **OAuth アプリ**と呼ばれています。

#### Cloud App Security リリース 136

リリース日: 2018 年 11 月 11 日

- **Cloud Discovery の更新** カスタム ログ パーサーは、より複雑で複雑な Web トラフィック ログ形式をサポートするように強化されました。 これらの拡張機能の一環として、ユーザーはヘッダーレス CSV ログ ファイルのカスタム ヘッダーを入力したり、キー値ファイルに特別な区切り記号を使用したり、Syslog ファイル形式を処理したりできます。
- **新しい異常検出ポリシー** 不審な受信トレイ操作ルール: このポリシーは、環境をプロファイルし、メッセージまたはフォルダーを削除または移動する疑わしいルールがユーザーの受信トレイに設定されている場合にアラートをトリガーします。 これは、ユーザーのアカウントが侵害されていること、メッセージが意図的に非表示になっている、メールボックスを使用してorganizationでスパムやマルウェアを配布していることを示している可能性があります。
- **アプリのアクセス許可ポリシーでのグループのサポート** Cloud App Securityでは、アプリを承認したユーザーのグループ メンバーシップに基づいて、アプリのアクセス許可ポリシーをより詳細に定義できるようになりました。 たとえば、管理者は、アクセス許可を承認したユーザーが管理者グループのメンバーである場合にのみ、高いアクセス許可を求める場合に、一般的でないアプリを取り消すポリシーを設定できます。
- **条件付きアクセス アプリ制御が、Azure Active Directory アプリケーション プロキシを介してオンプレミス アプリと統合されるようになりました**

    - [Azure AD アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/)は、オンプレミスでホストされている Web アプリにシングル サインオンとセキュリティで保護されたリモート アクセスを提供します。
    - これらのオンプレミス Web アプリは、Azure AD 条件付きアクセスを介して Microsoft Cloud App Security にルーティングされ、[アクセス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad) ポリシーと[セッション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad) ポリシーを介してリアルタイムの監視と制御を提供できるようになりました。

#### Cloud App Security リリース 133、134、135

リリース日: 2018 年 10 月

- **新しい異常検出ポリシーが段階的にロールアウトされる**

    - 承認されていないアプリに対する新しいデータ流出ポリシーは、ユーザーまたは IP アドレスが、承認されていないアプリを使用して、organizationから情報を流出させるようなアクティビティを実行する場合にアラートを自動的に有効にします。
        - 新しい [複数の VM の削除アクティビティ] ポリシーは、環境をプロファイルし、ユーザーが 1 つのセッションで複数の VM を削除すると、organizationのベースラインを基準としてアラートをトリガーします。
- **APAC で利用できるデータ分類サービス**

    - APAC のお客様は、データ分類サービスのコンテンツ検査を利用できるようになりました。 完全なリージョン サポートの一覧については、「 [Microsoft Data Classification Services の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)」を参照してください。
- **i-Filter に対する Cloud Discovery のサポート**

    - Cloud App Security Cloud Discovery 機能で、i-Filter syslog パーサーのサポートが強化されました。

#### Cloud App Security リリース 132

リリース日: 2018 年 9 月 25 日

- **Microsoft 365 の条件付きアクセス アプリ制御がパブリック プレビューになりました**

    - 条件付きアクセス アプリ制御では、Microsoft 365 と Open ID Connect で構成されているアプリもサポートされるようになりました。
    - セッション内からフィードバックを提供する: この新しいツールを使用すると、セッション内から直接、セッション制御下のアプリケーションのパフォーマンスに関するフィードバックをCloud App Security チームに提供できます。
- **Microsoft Defender ATP for Shadow IT Discovery とのネイティブ統合**

    - Microsoft Cloud App Securityは、Windows Defender 高度な脅威保護 (ATP) とネイティブに統合され、クラウド アプリのオンとオフの企業ネットワーク使用に対して展開レスのシャドウ IT 検出機能を提供するようになりました。 これにより、企業ネットワーク内にない場合でも、マシンで Cloud Discovery を実行できます。 また、マシンベースの調査も可能になります。リスクの高いユーザーを特定した後、ユーザーがアクセスしたすべてのマシンをチェックして潜在的なリスクを検出できます。危険なマシンを特定した場合は、それを使用したすべてのユーザーをチェックして潜在的なリスクを調査できます。 詳細については、「Windows Defender 高度な脅威保護 と [Microsoft Cloud App Security](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)の統合」を参照してください。
- **暗号化されたファイルのコンテンツ検査**

    - Cloud App Securityでは、Azure Information Protectionを使用して保護された暗号化された保護されたファイルのコンテンツ検査がサポートされるようになりました。 これで、これらの暗号化されたファイルを検査して再分類の提案を行い、追加の DLP 露出とセキュリティ ポリシー違反を特定できるようになりました。

#### Cloud App Security リリース 131

リリース日: 2018 年 9 月 2 日

- **危険な OAuth アプリのアクセス許可を自動的に取り消す** Office、Google、または Salesforce 上の OAuth アプリのアプリアクセス許可を取り消すことで、ユーザーがアクセスできる OAuth アプリを制御できるようになりました。 **アプリのアクセス許可ポリシー**を作成するときに、アプリのアクセス許可を取り消すポリシーを設定できるようになりました。
- **Cloud Discovery の追加の組み込みパーサーがサポートされています** Cloud Discovery で Forcepoint Web Security Cloud ログ形式がサポートされるようになりました。

#### Cloud App Security リリース 130

リリース日: 2018 年 8 月 22 日

- **新しいメニュー バー** Microsoft 365 製品間でより一貫性のある管理者エクスペリエンスを提供し、Microsoft セキュリティ ソリューション間をより簡単にピボットできるようにするために、Cloud App Security ポータル メニュー バーが画面の左側に移動しました。 この一貫性のあるナビゲーション エクスペリエンスは、Microsoft セキュリティ ポータルから別のセキュリティ ポータルに移行するときに、自分の方向を向けるのに役立ちます。
- **OAuth アプリ スコアに影響を与える** これで、Cloud App Security チームのフィードバックを送信して、悪意があると思われる OAuth アプリがorganizationで検出されたかどうかをお知らせできます。 この新機能を使用すると、セキュリティ コミュニティに参加し、OAuth アプリのリスク スコアと分析を強化できます。 詳細については、「 [アプリ permiOAuth アプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)」を参照してください。
- **新しい Cloud Discovery パーサー** Cloud Discovery パーサーでは、iboss Secure Cloud Gateway と Sophos XG がサポートされるようになりました。

#### Cloud App Security リリース 129

リリース日: 2018 年 8 月 5 日

- **新しい異常検出ポリシー - 疑わしい電子メール ルール** 不審なメール転送ルールを検出する新しい異常検出ポリシーが追加されました。たとえば、ユーザーが、すべてのメールのコピーを外部アドレスに転送する受信トレイ ルールを作成した場合などです。
- このリリースには、複数の問題に対する修正と機能強化が含まれています。

#### Cloud App Security リリース 128

リリース日: 2018 年 7 月 22 日

- **複数のアプリにわたる OAuth アプリのアクション** アプリのアクセス許可が付与されている OAuth アプリの場合、1 回のアクションで複数のアプリを禁止または承認できるようになりました。 たとえば、organizationのユーザーからアクセス許可が付与されているすべてのアプリを確認し、禁止するすべてのアプリを選択し、[禁止アプリ] をクリックして付与されたすべての同意を取り消し、ユーザーがそれらのアプリにアクセス許可を付与できないようにすることができます。 詳細については、「 [OAuth アプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)」を参照してください。
- **Azure アプリケーションのサポートの強化** Azureでは、Azure アプリケーション (内部と外部の両方) によって実行されるユーザー アカウント アクティビティとしてアプリケーションを検出する機能を段階的に展開しています。 これにより、アプリケーションが予期しない未承認のアクティビティを実行した場合に警告するポリシーを作成できます。 詳細については、「[Azureを Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-azure)」を参照してください。
- **新しい GDPR 機密型で更新されたデータ分類エンジン**[Cloud App Securityデータ分類サービスは、](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)ファイル内の GDPR 関連コンテンツを検出できるようにするために、データ分類エンジンに新しい GDPR 機密型を追加しました。
- **クラウド アプリ カタログへのUpdates** Cloud App Catalog には、GDPR の準備など、データのプライバシーと所有権のコンプライアンスを管理するのに役立つ法的リスク カテゴリ (一般、セキュリティ、コンプライアンスに加えて) が含まれるようになりました。 各クラウド アプリの GDPR 対応性の評価に役立つ新しいリスク カテゴリには、クラウド サービスの GDPR 対応性に関する声明と、各 GDPR フレームワークコントロールの状態が含まれています。 この改善の一環として、次のリスク属性が他のリスク カテゴリから法的カテゴリに移動されました。

    - Dmca
    - データの所有権
    - データ保持ポリシー

    さらに、新しいリスク カテゴリは個別にスコア付けされるため、好みや優先順位に応じてスコアの重み付けを構成できます。 詳細については、「 [リスク スコア](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)」を参照してください。
- **新しい推奨クエリ: GDPR 対応** GDPR 対応の検出されたアプリを特定するための新しい推奨クエリがあります。 GDPR は最近、セキュリティ管理者にとって最優先事項となったため、このクエリは、GDPR 対応のアプリを簡単に特定し、そうでないアプリのリスクを評価することで脅威を軽減するのに役立ちます。

#### Cloud App Security リリース 127

リリース日: 2018 年 7 月 8 日

- これで、Microsoft 365 の一般的なアクティビティを確認できるようになりました。 **[アクティビティ ログ**] と [**アクティビティ ポリシー**] で、Microsoft 365 アクティビティを **[未指定のアクティビティ] に**フィルター処理できるようになりました。 これらのアクティビティを確認すると、Cloud App Securityの種類によってまだ分類されていないアクティビティに関する情報を調査できます。また、これらのアクティビティを使用して、これらのアクティビティに基づいて新しいアクティビティの種類を作成するために、Cloud App Security チームに要求を送信できます。

#### Cloud App Security リリース 126

リリース日: 2018 年 6 月 24 日

- **条件付きアクセス アプリ制御 GA** Microsoft Cloud App Securityの条件付きアクセス アプリ制御 (リバース プロキシ) は、すべての SAML アプリケーションで一般提供されるようになりました。 条件付きアクセス アプリ制御は、Azure AD 条件付きアクセス ポリシーと直接統合され、**ユーザーのセッションをリアルタイムで監視および制御**しながら、生産性を高めることができます。 最初にこの機能をプレビューして以来、次のような多くの機能と機能強化が行われています。

    - ブラウザー トラフィックのセッション ポリシーを作成するだけでなく、ネイティブ クライアントから同じアプリへのアクセスを管理する [アクセス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad) ポリシーを作成する機能。
    - アプリのオンボード プロセスは、organizationでカスタム SAML アプリケーションをサポートするように合理化されました。
    - 世界中のネットワークAzureの一環として、統合とインターフェイスが改善され、世界中のどこからでもシームレスなエクスペリエンスを実現できます。
- **Microsoft Data Classification Service GA を使用したコンテンツ検査** Microsoft Cloud App Securityと Microsoft Data Classification Services の統合が一般公開されました。 この統合により、Microsoft Data Classification Service をネイティブに利用して、クラウド アプリ内のファイルを分類できます。 詳細については、「 [Microsoft Data Classification Services の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)」を参照してください。 この機能は現在、米国とヨーロッパ (フランスを除く) でのみ使用できます。
- **Cloud Discovery エグゼクティブ レポート** Microsoft Cloud App Securityは、Cloud Discovery エグゼクティブ PDF レポートを生成する機能を段階的にロールアウトしています。 このレポートでは、organizationで識別されたシャドウ IT の使用の概要を示し、全体的および主要なカテゴリで使用されている上位のアプリとユーザーを強調表示し、シャドウ IT がorganizationに与えるリスクに焦点を当てます。 さらに、レポートには、organizationのシャドウ IT の可視性と制御を向上させる方法に関する推奨事項の一覧が表示されます。 このレポートを使用して、潜在的なリスクと脅威が削除され、organizationが安全で安全であることを確認します。
- **マルウェア検出** マルウェア検出機能は、ファイルの種類に関係なく、 **クラウド ストレージ内の悪意のあるファイルを自動的に検出**する段階的にロールアウトされています。 Microsoft Cloud App Securityは、Microsoft の脅威インテリジェンスを使用して、特定のファイルが既知のマルウェア攻撃に関連付けられているか、悪意のある可能性があるかどうかを認識します。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
- **疑わしいアクティビティの自動修復** 異常検出ポリシーによってトリガーされる疑わしいセッションの自動修復アクションを設定できるようになりました。 この拡張機能を使用すると、侵害が発生したときにすぐにアラートを受け取り、一時停止ユーザーなどの **ガバナンス アクションを自動的に適用**できます。 詳細については、「 [異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#enable-automated-governance)」を参照してください。
- **Azureのセキュリティ構成評価** Microsoft Cloud App Securityは、Azure環境のセキュリティ構成評価を取得する機能を段階的にロールアウトし、構成とセキュリティ制御が不足している場合の推奨事項を提供しています。 たとえば、管理者ユーザーの MFA が不足しているかどうかを確認できます。 詳細については、「 [Cloud Security Posture Management の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/security-config)」を参照してください。
- **危険な OAuth アプリの自動検出** お使いの環境に接続されている OAuth アプリの既存の調査に加えて、Microsoft Cloud App Security は、OAuth アプリが特定の条件を満たすタイミングを知らせる自動通知を設定する機能を段階的にロールアウトしています。 たとえば、高いアクセス許可レベルを必要とし、50 人以上のユーザーによって承認されたアプリがある場合、自動的にアラートを受け取ることができます。 詳細については、「 [アプリのアクセス許可ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-permission-policy)」を参照してください。
- **マネージド セキュリティ サービス プロバイダー管理 (MSSP) のサポート** Microsoft Cloud App Securityでは、MSP の管理エクスペリエンスが向上しました。 外部ユーザーを管理者として構成し、[現在 Microsoft Cloud App Securityで使用可能なすべてのロール](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)を割り当てることができるようになりました。 さらに、MSSP が複数の顧客テナント間でサービスを提供できるようにするために、複数のテナントへのアクセス権を持つ管理者は、ポータル内でテナントを簡単に切り替えることができます。 管理者の管理については、「管理者の [管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。
- **外部 DLP GA との統合** Microsoft Cloud App Securityでは、データ損失防止 (DLP) ソリューションなどの[サード パーティの分類システムに対する既存の投資を使用](https://learn.microsoft.com/ja-jp/defender-cloud-apps/icap-stunnel)でき、環境内で実行されている既存のデプロイを使用してクラウド アプリケーションの内容をスキャンできます。 詳細については、「 [外部 DLP 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/icap-stunnel)」を参照してください。

#### Cloud App Security リリース 125

リリース日: 2018 年 6 月 10 日

- **上位ユーザーによる新しい調査機能:** Microsoft Cloud App Securityダッシュボードに新しい調査カードを追加しました。このダッシュボードには、上位のユーザーが開いている脅威検出アラートの数によって表示されます。 この調査カードを使用すると、疑わしいセッションの数が最も多いユーザーに脅威調査を集中できます。
- **AWS S3 バケットのサポート:** Microsoft Cloud App Securityでは、AWS S3 バケットとその共有レベルを検出できるようになりました。 これにより、パブリックにアクセス可能な AWS バケットに対するアラートと可視性が提供されます。 これにより、バケットに基づいてポリシーを作成し、自動ガバナンスを適用することもできます。 さらに、 **パブリックにアクセスできる S3 バケット (AWS)** と呼ばれる新しいポリシー テンプレートを使用して、AWS ストレージを管理するポリシーを簡単に作成できます。 これらの新機能を有効にするには、「AWS の接続」で説明されている新しいアクセス許可を追加して、 [AWS](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-aws) 接続済みアプリを更新してください。
- **ユーザー グループに基づいて特権を管理**します。 ユーザー グループごとに Microsoft Cloud App Security 管理者に管理アクセス許可を設定できるようになりました。 たとえば、ドイツのユーザーに対してのみ、特定のユーザーを管理者として設定できます。 これにより、ユーザーグループ "ドイツ - すべてのユーザー" に対してのみ、Microsoft Cloud App Securityの情報を表示および変更できます。詳細については、「[管理者アクセスの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。

#### Cloud App Security リリース 124

リリース日: 2018 年 5 月 27 日

- **クラウド アプリ カタログに追加された GDPR リスク評価** 13 の新しいリスク要因が Microsoft Cloud App Securityに追加されました。 これらのリスク要因は、GDPR フレームワークのチェックリストに従って、GDPR 規制に従って Cloud App Catalog 内のアプリを評価できるようにします。
- **Microsoft Data Classification Service との統合** Microsoft Cloud App Securityでは、Microsoft Data Classification Service をネイティブに利用して、クラウド アプリ内のファイルを分類できるようになりました。 Microsoft Data Classification Service は、Microsoft 365、Azure Information Protection、および Microsoft Cloud App Security全体で統合された情報保護エクスペリエンスを提供します。 これにより、同じデータ分類フレームワークを、Microsoft Cloud App Securityによって保護されているサード パーティのクラウド アプリに拡張し、さらに多くのアプリに対して既に行った決定を適用できます。
- **Microsoft Azureに接続する** (段階的なロールアウト) Microsoft Cloud App Security では、Amazon Web サービス以外にも IaaS 監視機能が拡張され、Microsoft Azureがサポートされるようになりました。 これにより、Cloud App Securityを使用して、すべてのAzure サブスクリプションをシームレスに接続して監視できます。 この接続により、次のようなAzure環境を保護するための強力なツールセットが提供されます。

    - ポータルを介して実行されたすべてのアクティビティの可視性
    - 不要な動作をアラートするカスタム ポリシーを作成する機能と、リスクの高いユーザーを一時停止または強制的に再びサインインさせることで、リスクの高いユーザーを自動的に保護する機能。
    - すべてのAzureアクティビティは、異常検出エンジンによってカバーされ、不可能な旅行、不審な大量のアクティビティ、新しい国/地域からのアクティビティなど、Azure portal内の不審な動作に対して自動的にアラートを生成します。

    詳細については、「[Azureを Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-azure)」を参照してください。
- **スコープ付きデプロイ** (段階的なロールアウト) Microsoft Cloud App Securityは、グループ メンバーシップに基づいて監視および保護するユーザーをきめ細かく判断する機能を企業に提供します。 この機能を使用すると、保護されたアプリケーションに対してアクティビティが表示されないユーザーを選択できます。 スコープ付き監視機能は、次の場合に特に役立ちます。

    - コンプライアンス – コンプライアンス規制で、地域の規制により特定の国/地域のユーザーの監視を控える必要がある場合。
    - ライセンス – Microsoft Cloud App Security ライセンスの制限内に留まるユーザーを少なく監視する場合。 詳細については、「[スコープ付き展開](https://learn.microsoft.com/ja-jp/defender-cloud-apps/scoped-deployment)」を参照してください。
- **検出されたアプリに対する侵害されたアプリ アラート** これで、テナントの検出されたアプリのいずれかが侵害されたときに通知するアラートが組み込まれています。 このアラートは、ユーザーがアプリを使用した侵害の日時に関する情報を提供し、侵害に関する情報を提供する一般公開されたソースにリンクします。
- **新しいメール サーバー** Cloud App Securityのメール サーバーが変更され、さまざまな IP アドレス範囲が使用されます。 通知を受け取ることができるようにするには、新しい IP アドレスをスパム対策許可リストに追加します。 通知をカスタマイズするユーザーの場合、Microsoft Cloud App Securityは、サード パーティのメール サービスである MailChimp® を使用してこれを有効にします。 メール サーバーの IP アドレスの一覧と MailChimp の操作を有効にする手順については、「 [ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#mail-server) と [メール設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mail-settings)」を参照してください。

#### Cloud App Security リリース 123

リリース日: 2018 年 5 月 13 日

- **異常検出ポリシーのスコープ**: 異常検出ポリシーのスコープを設定できるようになりました。 これにより、特定のユーザーまたはグループのみを含むように各異常検出ポリシーを設定し、特定のユーザーまたはグループを除外できます。 たとえば、ほとんどアクセスがない国からのアクティビティについて、頻繁に旅行する特定のユーザーを無視するよう設定できます。

#### Cloud App Security リリース 122

リリース日: 2018 年 4 月 29 日

- 段階的なロールアウト: **アプリごとに Microsoft Cloud App Security 管理者に管理アクセス許可を設定**できるようになりました。 たとえば、特定のユーザーを G Suite のみの管理者として設定できます。 これにより、ユーザーは、G Suite のみに関連する場合にのみ、Microsoft Cloud App Securityの情報を表示および変更できます。 詳細については、「 [管理者アクセスの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。
- 段階的なロールアウト: **Okta 管理者ロールが** Microsoft Cloud App Securityに表示され、[&gt;] のタグとして各ロールで使用できるようになりました。

#### Cloud App Security リリース 121

リリース日: 2018 年 4 月 22 日

- **条件付きアクセス アプリ制御 (旧称 Cloud App Security プロキシ)** のパブリック プレビューは、さまざまなアプリケーションに対するより深い可視性と制御を容易にする機能で強化されました。 アクティビティ *の種類* フィルターを使用してセッション ポリシーを作成し、さまざまなアプリ固有のアクティビティを監視およびブロックできるようになりました。 この新しいフィルターは、既存のファイルダウンロード制御機能を強化して、organization内のアプリケーションを包括的に制御し、Azure Active Directory 条件付きアクセスと連携して、リスクの高いユーザー セッション (たとえば、B2B コラボレーション ユーザーや管理されていないデバイスからのユーザーとのセッション) をリアルタイムで可視化および制御できるようにします。 詳細については、「 [セッション ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)」を参照してください。
- 段階的なロールアウト: Cloud App Securityの**異常検出ポリシーが改善され**、ランサムウェア アクティビティと終了ユーザー アクティビティという 2 種類の新しい種類の脅威検出が含まれるようになりました。 Cloud App Securityランサムウェア検出機能を異常検出で拡張し、高度なランサムウェア攻撃に対するより包括的なカバレッジを確保します。 セキュリティ調査の専門知識を使用して、ランサムウェア アクティビティを反映する行動パターンを特定Cloud App Security、包括的で堅牢な保護を確保します。 終了したユーザー アクティビティを使用すると、会社のアプリからプロビジョニングを解除された可能性がある、終了したユーザーのアカウントを監視できますが、多くの場合、特定の企業リソースへのアクセスは引き続き保持されます。 詳細については、「 [瞬時の行動分析と異常検出を取得する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。

#### Cloud App Security リリース 120

リリース日: 2018 年 4 月 8 日

- Microsoft 365 および Azure AD の場合、Microsoft 365 および Azure AD アプリケーション (内部と外部の両方) によって実行されるユーザー アカウント アクティビティとして内部アプリケーションを検出する機能を段階的に展開しています。 これにより、アプリケーションが予期しない未承認のアクティビティを実行した場合に警告するポリシーを作成できます。
- アプリのアクセス許可リストを csv にエクスポートする場合、コンプライアンスと調査プロセスを支援するために、発行元、アクセス許可レベル、コミュニティの使用状況などの追加フィールドが含まれます。
- ServiceNow 接続アプリが改善され、内部サービス アクティビティが "ゲスト" によって実行されたこととして登録されなくなり、誤検知アラートがトリガーされなくなりました。 これらのアクティビティは、他のすべての接続済みアプリと同様に N/A として表されるようになりました。

#### Cloud App Security リリース 119

リリース日: 2018 年 3 月 18 日

- [IP アドレス範囲] ページには、Cloud App Securityによって検出された組み込みの IP アドレスが含まれています。 これには、Azureや Microsoft 365 などの特定されたクラウド サービスの IP アドレスと、既知の危険な IP アドレスに関する情報で IP アドレスを自動的にエンリッチする脅威インテリジェンス フィードが含まれます。
- Cloud App Securityがファイルに対してガバナンス アクションを実行しようとしたときに、ファイルがロックされているために失敗すると、ガバナンス アクションが自動的に再試行されるようになります。

#### Cloud App Security リリース 118

リリース日: 2018 年 3 月 4 日

- Microsoft Cloud App Securityのシャドウ IT 検出と監視機能を独自のカスタム アプリで利用できるようになりました。 Cloud Discovery にカスタム アプリを追加する新しい機能により、アプリの使用状況を監視し、使用パターンの変更に関するアラートを受け取ることができます。 詳細については、「 [カスタム アプリの保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-custom-apps)」を参照してください。 この機能は段階的にロールアウトされています。
- Cloud App Security ポータル**の [設定]** ページが再設計されました。 新しいデザインでは、すべての設定ページが統合され、検索機能と改善されたデザインが提供されます。
- Cloud Discovery で Barracuda F シリーズ ファイアウォールと Barracuda F シリーズ ファイアウォール Web ログ ストリーミングがサポートされるようになりました。
- [ユーザーと IP アドレス] ページの検索機能を使用すると、オートコンプリートを使用して、探しているものを簡単に見つけることができます。
- [エンティティの除外] ページと [IP アドレスの除外設定] ページで一括アクションを実行できるようになりました。 これにより、複数のユーザーまたは IP アドレスを選択し、organizationの Cloud Discovery の一部として監視されないように簡単に除外できます。

#### Cloud App Security リリース 117

リリース日: 2018 年 2 月 20 日

- Cloud App Security Azure Information Protectionとの統合を深めることで、G Suite でファイルを保護できるようになりました。 このパブリック プレビュー機能を使用すると、G Suite のファイルをスキャンして分類し、保護のためにAzure情報保護ラベルを自動的に適用できます。 詳細については、「[Azure Information Protection統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。
- Cloud Discovery で [Digital Arts i-FILTER](https://www.daj.jp/en/products/if/) がサポートされるようになりました。
- SIEM エージェント テーブルに、管理を容易にするための詳細が含まれるようになりました。

#### Cloud App Security リリース 116

リリース日: 2018 年 2 月 4 日

- Cloud App Securityの異常検出ポリシーは、不可能な移動、不審な IP アドレスからのアクティビティ、複数の失敗したログイン試行など、新しい**シナリオベースの検出**によって強化されました。 新しいポリシーは自動的に有効にされ、クラウド環境全体ですぐに使用可能な脅威検出が提供されます。 さらに、新しいポリシーでは、調査プロセスを高速化し、進行中の脅威を含めるのに役立つ、Cloud App Security検出エンジンからより多くのデータを公開します。 詳細については、「 [瞬時の行動分析と異常検出を取得する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy)」を参照してください。
- 段階的なロールアウト: Cloud App Securityは、SaaS アプリ全体のユーザーとそのアカウント間で相互に関連付けられます。 これにより、ユーザーが使用したアプリやアカウントに関係なく、さまざまな関連付けられた SaaS アプリ全体で、ユーザーのすべてのアクティビティを簡単に調査できます。
- 段階的ロールアウト: Cloud App Securityは、同じ接続済みアプリの複数のインスタンスをサポートするようになりました。 Salesforce (sales 用、マーケティング用) のインスタンスが複数ある場合は、両方を接続してCloud App Securityし、同じコンソールから管理して、詳細なポリシーとより詳細な調査を作成できます。
- Cloud Discovery パーサーでは、XML と KPC の 2 つの追加のチェックポイント形式がサポートされるようになりました。

#### Cloud App Security リリース 115

リリース日: 2018 年 1 月 21 日

- このリリースでは、ファイル ポリシーで特定のフォルダーを選択するときのエクスペリエンスが向上します。 ポリシーに含める複数のフォルダーを簡単に表示および選択できるようになりました。
- [ **検出されたアプリ] ページで、次の手順を**実行します。
    - 一括タグ付け機能を使用すると、(承認されたタグと承認されていないタグに加えて) カスタム タグを適用できます。
    - **[IP アドレス レポートを生成**する] または **[ユーザーレポートの生成]** に、トラフィックが承認されたアプリと承認されていないアプリのどちらからのトラフィックであるかに関する情報がエクスポートされたレポートに含まれるようになりました。
- ポータルの [アプリの接続] ページから、Microsoft Cloud App Security チームから新しい API **アプリ コネクタを**直接要求できるようになりました。

#### Cloud App Security リリース 114

リリース日: 2018 年 1 月 7 日

- バージョン 114 以降では、カスタム クエリを作成してアクティビティ ログと検出されたアプリ ページに保存する機能を段階的にロールアウトしています。 カスタム クエリを使用すると、詳細な調査のために再利用できるフィルター テンプレートを作成できます。 さらに、アクティビティと検出されたアプリをフィルター処理するためのすぐに使える調査テンプレートを提供するために、 **推奨されるクエリ** が追加されました。 **推奨されるクエリ**には、偽装アクティビティ、管理者アクティビティ、リスクの高い非準拠クラウド ストレージ アプリ、脆弱な暗号化を使用したエンタープライズ アプリ、セキュリティ リスクなどのリスクを特定するためのカスタム フィルターが含まれています。 **推奨されるクエリ**を出発点として使用し、必要に応じて変更し、新しいクエリとして保存できます。 詳細については、「 [アクティビティ フィルターとクエリ」および](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries) 「 [検出されたアプリのフィルターとクエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-app-queries)」を参照してください。
- 現在のCloud App Securityサービスの状態をチェックするには、[[ヘルプ](https://status.cloudappsecurity.com)&gt;] をクリックして status.cloudappsecurity.com するか、ポータル内から直接移動します。

### 2017年製Updates

#### Cloud App Security リリース 113

リリース日: 2017 年 12 月 25 日

- Cloud App SecurityがAzure Information Protectionとの統合の深化をサポートしていることをお知らせします。 このパブリック プレビュー機能を使用すると、クラウド アプリ内のファイルをスキャンして分類し、保護のためにAzure情報保護ラベルを自動的に適用できます。 この機能は、Box、SharePoint、OneDrive で使用できます。 詳細については、「[Azure Information Protection統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。
- Cloud Discovery ログ パーサーでは、LEEF、CEF、W3C という汎用形式がサポートされるようになりました。

#### Cloud App Security リリース 112

リリース日: 2017 年 12 月 10 日

- アクティビティ ログでユーザー名または IP アドレスをクリックして、関連する分析情報ドロワーにアクセスできるようになりました。
- アクティビティを調査するときに、クロック アイコンをクリックすることで、分析情報ドロワー内から同じ期間内のすべてのアクティビティを簡単に表示できるようになりました。 時計アイコンを使用すると、表示しているアクティビティから 48 時間以内に実行されたすべてのアクティビティを表示できます。
- Juniper SRX の Cloud Discovery ログ パーサーが改善されました。
- プロキシによって監視されるアクティビティの場合、 **Activity オブジェクト** が展開され、DLP スキャンに関連する情報が含まれます。 一致したポリシーが展開され、DLP 違反が存在する場合は、DLP 違反が含まれます。

#### Cloud App Security リリース 111

リリース日: 2017 年 11 月 26 日

- 検出ポリシーでは、アプリ タグが条件として、またガバナンス アクションとしてサポートされるようになりました。 この追加により、新しく検出されたアプリに、トレンド アプリなどのカスタム タグを自動的にタグ付け **できます**。 アプリ タグをフィルターとして使用することもできます。 たとえば、"'Watchlist' のアプリに 1 日に 100 人以上のユーザーが含まれている場合にアラートを送信します。
- **時間**フィルターが改善され、使いやすくなっていました。
- コンテンツ検査を使用すると、コンテンツ、メタデータ、ファイル名を区別できるようになり、検査する内容を選択できるようになりました。
- G Suite に新しいガバナンス アクションが追加されました。 共有ファイル **へのパブリック アクセスを減らすことができます** 。 このアクションを使用すると、パブリックに利用可能なファイルを共有リンクでのみ使用できるように設定できます。
- 他のアプリケーションに対するすべての OKTA ログオン アクティビティが、OKTA からのCloud App Securityに表示されるようになります。 アクティビティの **[アクティビティ オブジェクト** ] フィールドで、ログインが実行されたターゲット アプリケーションに基づいて表示およびフィルター処理できます。

#### Cloud App Security リリース 110

リリース日: 2017 年 11 月 12 日

- 一般公開: ログ コレクターの新しいデプロイ モードのロールアウトを開始します。 現在の仮想アプライアンス ベースのデプロイに加えて、新しい Docker (コンテナー) ベースのログ コレクターを、オンプレミスとAzureの両方の [Ubuntu マシン](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)にパッケージとしてインストールできます。 Docker を使用する場合、ホスティング マシンは顧客が所有しており、ユーザーは自由にパッチを適用して監視できます。
- コーナーの新しい青い疑問符を使用して、ポータルのページ内から関連するCloud App Securityドキュメント ページにアクセスできるようになりました。 各リンクは状況依存で、使用しているページに基づいて必要な情報が表示されます。
- Cloud App Security ポータルのすべてのページからフィードバックを送信できるようになりました。 フィードバックを使用すると、バグを報告し、新機能を要求し、Cloud App Security チームと直接エクスペリエンスを共有できます。
- クラウド検出機能が強化され、サブドメインを認識して、organizationのクラウド使用状況に関する詳細な調査が行われました。 詳細については、「 [検出されたアプリの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps)」を参照してください。

#### Cloud App Security リリース 109

リリース日: 2017 年 10 月 29 日

- Microsoft Cloud App Security プロキシ機能のロールアウトが開始されました。 Microsoft Cloud App Security プロキシを使用すると、クラウド環境とその中のアクティビティへのアクセスをリアルタイムで可視化および制御するために必要なツールが提供されます。 例:

    - ダウンロードをブロックして、データ漏洩を未然に防ぐ。
    - 暗号化を使用して保護するために、データをクラウドに保存し、クラウドからダウンロードするように強制するルールを設定する。
    - 保護されていないエンドポイントを可視化し、アンマネージド デバイスで何が行われているかを監視できるようにします。
    - 非法人ネットワークまたは危険な IP アドレスからのアクセスを制御します。

    詳細については、「 [条件付きアクセス アプリ制御を使用してアプリを保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)」を参照してください。
- 特定のサービス アクティビティ名に従ってフィルター処理する機能を段階的にロールアウトしています。 この新しいアクティビティの種類フィルターは、より一般的なアクティビティの種類ではなく、特定のアプリ アクティビティを監視できるように、より詳細です。 たとえば、以前は **、Run コマンド**をフィルター処理して、特定の EXO コマンドレットをフィルター処理できるようになりました。 アクティビティ名は、[ **種類] (アプリ内)** の [アクティビティ] ドロワーにも表示されます。 この機能により、最終的にアクティビティの種類フィルターが置き換えられます。
- Cloud Discovery では、FirePOWER を使用した Cisco ASA がサポートされるようになりました。
- ユーザー エクスペリエンスを向上させるために、検出ユーザーと IP ページにパフォーマンスの強化が行われました。

#### Cloud App Security リリース 105、106、107、108

リリース日: 2017 年 9 月/10 月

- Cloud App Securityには、EU にあるデータ センターが含まれるようになりました。 米国のデータセンターに加えて、EUデータセンターを使用すると、Cloud App Securityのお客様は、新しいヨーロッパの標準化と認定に完全に準拠することができます。
- 新しいフィルターが **[アプリ コネクタ** ] ページに追加されました。このページでは、フィルター処理が簡単になり、さらに分析情報が得られます。
- 宛先 IP 情報のみを持つログ ファイルでのクラウド検出が改善されました。

#### Cloud App Security リリース 104

リリース日: 2017 年 8 月 27 日

- IP アドレス範囲 API を使用してスクリプトを作成することで **、IP 範囲**を一括で追加できるようになりました。 API は、疑問符をクリックし、**API ドキュメント**をクリックすると、Cloud App Security ポータル のメニュー バーから見つけることができます。
- Cloud Discovery では、トランザクションの合計とブロックされたトランザクションの両方を表示することで、ブロックされたトランザクションの可視性が向上しました。
- **ISO 27017** で認定されているかどうかを基に、クラウド アプリケーションをフィルター処理できるようになりました。 この新しい Cloud App Catalog リスク要因は、アプリケーション プロバイダーがこの認定資格を持っているかどうかを判断します。 ISO 27017 では、パブリック クラウド コンピューティング環境でユーザー情報を処理および保護するための一般的に受け入れられるコントロールとガイドラインが確立されています。
- GDPR コンプライアンスに備えるために、クラウド アプリ カタログのクラウド アプリから GDPR 対応性に関する声明を収集しました。 アプリ のリスク スコアにはまだ影響しませんが、アプリ発行元の GDPR 対応ページへのリンクが提供されます(指定されている場合)。 Microsoft はこのコンテンツを検証していないため、その有効性について責任を負いません。

#### Cloud App Security リリース 103

リリース日: 2017 年 8 月 13 日

- Cloud App Security、次Azure Information Protection Office ファイル .docm に対するネイティブ保護のサポートを追加しました。 .docx、.dotm、.dotx、.xlam、.xlsb、.xlsm、.xlsx、.xltx、.xps、.potm、.potx、.ppsx、.ppsm、.pptm、.pptx、.thmx、.vsdx、.vssx、.vssm、.vssm、.vstx、.vstm (汎用保護の代わりに)。
- Azure Active Directory コンプライアンス管理者には、Cloud App Securityで同様のアクセス許可が自動的に付与されます。 アクセス許可には、アラートの読み取りと管理、ファイル ポリシーの作成と変更、ファイル ガバナンス アクションの許可、データ管理のすべての組み込みレポートの表示が含まれます。
- DLP 違反コンテキストを 40 文字から 100 文字に拡張し、違反のコンテキストを理解しやすくしました。
- Cloud Discovery カスタム ログ アップローダーへの詳細なエラー メッセージを使用すると、ログアップロードのエラーを簡単にトラブルシューティングできます。
- Cloud Discovery ブロック スクリプトは、Zscaler 形式をサポートするように拡張されました。
- 新しい Cloud App Catalog リスク要因: アカウント終了後のデータ保持。 これにより、クラウド アプリ内のアカウントを終了した後で、データが確実に削除されます。

#### Cloud App Security リリース 102

リリース日: 2017 年 7 月 30 日

- IP アドレス情報はほぼすべての調査に不可欠であるため、アクティビティ ドロワーで IP アドレスに関する詳細情報を表示できるようになりました。 特定のアクティビティ内から [IP アドレス] タブをクリックして、IP アドレスに関する統合データを表示できるようになりました。 データには、特定の IP アドレスに対する開いているアラートの数、最近のアクティビティの傾向グラフ、位置マップが含まれます。 この機能により、ドリルダウンが簡単になります。 たとえば、不可能な旅行アラートを調査する場合、IP アドレスが使用された場所と、疑わしいアクティビティに関与していたかどうかを簡単に把握できます。 IP アドレス ドロワーで直接アクションを実行して、IP アドレスにリスクのある、VPN、または企業のタグを付けて、将来の調査とポリシーの作成を容易にすることができます。 詳細については、[IP アドレスの分析情報に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters#ip-address-insights)参照してください。
- Cloud Discovery では、[自動ログ アップロード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/custom-log-parser)に[カスタム ログ形式](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)を使用できるようになりました。 カスタム ログ形式を使用すると、Splunk サーバーなどの SIEM からのログアップロードやその他のサポートされていない形式を簡単に自動化できます。
- 新しいユーザー調査アクションを使用すると、ユーザー調査に対して追加レベルのドリルダウンが可能になります。 **[調査**] ページから、アクティビティ、ユーザー、またはアカウントを右クリックし、次のいずれかの新しいフィルターを適用して、高度な調査とフィルター処理を行うことができます。**関連アクティビティ**の**表示、関連するガバナンスの表示**、**関連するアラートの表示**、**所有ファイルの表示**、**このユーザーと共有されているファイルの表示**です。
- Cloud App Catalog に、アカウント終了後のデータ保持用の新しいフィールドが含まれるようになりました。 このリスク要因を使用すると、クラウド アプリ内のアカウントを終了した後にデータが確実に削除されるようにすることができます。
- Cloud App Securityでは、Salesforce オブジェクトに関するアクティビティの可視性が強化されました。 オブジェクトには、潜在顧客、アカウント、キャンペーン、営業案件、プロファイル、ケースが含まれます。 たとえば、アカウント ページへのアクセスを可視化すると、ユーザーが異常に多数のアカウント ページを表示した場合に警告するポリシーを構成できます。 これは、Salesforce で Salesforce イベント監視 (Salesforce Shield の一部) を有効にした場合に、Salesforce App Connector を使用して使用できます。
- プライベート プレビューのお客様が追跡できないようになりました。 これで、処理されるユーザーのアクティビティ データを制御できるようになりました。 この機能を使用すると、Cloud App Securityの特定のグループを "追跡しない" として設定できます。 たとえば、ドイツにいるユーザーや、特定のコンプライアンス法に拘束されない国/地域のアクティビティ データを処理しないことを決定できるようになりました。 これは、Cloud App Securityのすべてのアプリ、特定のアプリ、または特定のサブアプリに対して実装できます。 さらに、この機能を使用して、Cloud App Securityの段階的なロールアウトを容易にすることができます。 詳細については、またはこの機能のプライベート プレビューに参加するには、サポートまたはアカウント担当者にお問い合わせください。

#### Cloud App Security リリース 100

リリース日: 2017 年 7 月 3 日

**新機能**

- **セキュリティ拡張機能:**セキュリティ拡張機能は、すべてのセキュリティ拡張機能をCloud App Securityに一元管理するための新しいダッシュボードです。 拡張機能には、API トークン管理、SIEM エージェント、および外部 DLP コネクタが含まれます。 新しいダッシュボードは、[設定] の下のCloud App Securityで使用できます。

    - API トークン – 独自の [API トークン](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-authentication)を生成して管理し、RESTful API を使用してCloud App Securityをサードパーティ製ソフトウェアと統合します。
    - SIEM エージェント – [SIEM 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem) は、以前は "設定" のすぐ下にあり、セキュリティ拡張機能のタブとして使用できるようになりました。
    - 外部 DLP (プレビュー) – Cloud App Securityでは、データ損失防止 (DLP) ソリューションなどの[サード パーティの分類システムに対する既存の投資を使用](https://learn.microsoft.com/ja-jp/defender-cloud-apps/icap-stunnel)でき、環境内で実行されている既存のデプロイを使用してクラウド アプリケーションの内容をスキャンできます。 プレビューに参加するには、アカウント マネージャーに問い合わせてください。
- **自動的に承認/承認解除:** 新しいアプリ検出ポリシーにより、Cloud Discovery は、承認/承認されていないラベルを使用してアプリを自動的に設定できます。 これにより、organizationのポリシーと規制に違反しているアプリを自動的に識別し、生成されたブロック スクリプトに追加することができます。
- **Cloud App Securityファイル ラベル:** Cloud App Securityファイル ラベルを適用して、スキャンするファイルに関するより多くの分析情報を提供できるようになりました。 CLOUD APP SECURITY DLP によってスキャンされた各ファイルについて、ファイルが暗号化または破損したために検査がブロックされたかどうかを確認できるようになりました。 たとえば、外部で共有されているパスワードで保護されたファイルを警告および検疫するポリシーを設定できます。 この機能は、2017 年 7 月 3 日以降にスキャンされたファイルで使用できます。

    分類**ラベル**&gt;Cloud App Securityフィルターを使用して、これらのファイルをフィルター処理できます。

    - **AZURE RMS 暗号化 – RMS 暗号化**が設定されているためにコンテンツが検査されなかったファイルAzure。
    - **パスワード暗号化** – ユーザーがパスワードで保護されているため、コンテンツが検査されなかったファイル。
    - **破損したファイル** - コンテンツを読み取ることができなかったため、コンテンツが検査されなかったファイル。
- **ユーザー分析情報**: 調査エクスペリエンスがアップグレードされ、操作しているユーザーに関するすぐに使える分析情報が可能になりました。 1 回のクリックで、アクティビティ ドロワーからのユーザーの包括的な概要を確認できるようになりました。Insights には、接続元の場所、関連する開いているアラートの数、およびメタデータ情報が含まれます。
- **アプリ コネクタの分析情報:** [ **App Connectors]\(アプリ コネクタ\**) で、接続されている各アプリのテーブルにアプリ ドロワーが含まれるようになり、その状態にドリルダウンしやすくなります。 提供される詳細には、App コネクタが接続されたときと、コネクタの最後の正常性チェックが含まれます。 また、各アプリで DLP スキャンの状態を監視することもできます。DLP によって検査されたファイルの合計数と、リアルタイム スキャンの状態 (要求されたスキャンと実際のスキャン)。 Cloud App Securityによってリアルタイムでスキャンされたファイルのレートが要求された数より低いかどうか、およびテナントが容量を超え、DLP 結果に遅延が発生している可能性があるかどうかを確認できます。
- **Cloud App Catalog のカスタマイズ:**

    - **アプリ タグ**: アプリのカスタム タグを作成できるようになりました。 これらのタグは、調査する特定の種類のアプリをさらに詳しく調べるフィルターとして使用できます。 たとえば、カスタム ウォッチ リスト、特定の部署への割り当て、"法的に承認された" などのカスタム承認などです。
    - **カスタム ノート**: 環境全体で検出されたさまざまなアプリケーションを確認して評価すると、結論と分析情報をノートに保存できるようになりました。
    - **カスタム リスク スコア**: アプリのリスク スコアをオーバーライドできるようになりました。 たとえば、アプリのリスク スコアが 8 で、organizationの承認されたアプリである場合は、organizationのリスク スコアを 10 に変更できます。 また、メモを追加して、誰かがアプリをレビューしたときに変更の正当な理由を明確にすることもできます。
- **新しいログ コレクターのデプロイ モード:** 新しいデプロイ モードのロールアウトが開始され、ログ コレクターで使用できるようになりました。 現在の仮想アプライアンス ベースのデプロイに加えて、新しい Docker (コンテナー) ベースのログ コレクターは、オンプレミスとAzureの両方の Windows および Ubuntu マシンにパッケージとしてインストールできます。 Docker を使用する場合、ホスティング マシンは顧客が所有しており、ユーザーは自由にパッチを適用して監視できます。

**お 知らせ：**

- Cloud App Catalog では、15,000 を超える検出可能なアプリがサポートされるようになりました
- コンプライアンス: Cloud App Securityは、Azureによって正式に認定された SOC1/2/3 です。 認定資格の完全な一覧については、「[コンプライアンス オファリング](https://www.microsoft.com/trustcenter/compliance/complianceofferings)」を参照し、Cloud App Securityの結果をフィルター処理します。

**その他の機能強化:**

- **解析の改善:** Cloud Discovery ログ解析メカニズムで機能強化が行われました。 内部エラーが発生する可能性は低くなります。
- **予想されるログ形式:** Cloud Discovery ログに想定されるログ形式で、Syslog 形式と FTP 形式の両方の例が提供されるようになりました。
- **ログ コレクターのアップロード状態:** ポータルでログ コレクターの状態を確認し、ポータル内の状態通知とシステム アラートを使用してエラーのトラブルシューティングを迅速に行えるようになりました。

#### Cloud App Security リリース 99

リリース日: 2017 年 6 月 18 日

**新機能**

- ユーザーがすべての Microsoft 365 アプリと Azure AD アプリに再度サインインするように要求できるようになりました。 疑わしいユーザー アクティビティ アラートと侵害されたアカウントの迅速かつ効果的な修復として、もう一度サインインする必要があります。 新しいガバナンスは、[ユーザーの中断] オプションの横にあるポリシー設定とアラート ページにあります。
- アクティビティ ログの [ **偽装ロールの割り当てアクティビティの追加]** でフィルター処理できるようになりました。 このアクティビティを使用すると、管理者がコマンドレット **New-ManagementRoleAssignment** を使用して、アプリケーション**偽装**ロールを任意のユーザーまたはシステム アカウントに付与したタイミングを検出できます。 このロールを使用すると、偽装者のアカウントに関連付けられているアクセス許可ではなく、偽装アカウントに関連付けられているアクセス許可を使用して操作を実行できます。

**クラウド検出の機能強化:**

- Cloud Discovery データを Active Directory ユーザー名データAzure使用してエンリッチできるようになりました。 この機能を有効にすると、検出トラフィック ログで受信したユーザー名が一致し、Azure AD ユーザー名に置き換えられます。 エンリッチ機能を使用すると、次の新機能が有効になります。
    - シャドウ IT の使用状況は、Active Directory ユーザー Azure調査できます。
    - 検出されたクラウド アプリの使用を、API で収集されたアクティビティと関連付けることができます。
    - その後、Azure AD ユーザー グループに基づいてカスタム ログを作成できます。 たとえば、特定のマーケティング部門のシャドウ IT レポートなどです。
- Juniper syslog パーサーが改善されました。 welf 形式と sd-syslog 形式がサポートされるようになりました。
- アプリケーションの検出を向上させるために、Palo Alto パーサーが改善されました。
- ログが正常にアップロードされていることを確認するために、Cloud App Security ポータルでログ コレクターの状態を確認できるようになりました。

**一般的な機能強化:**

- 組み込みの IP アドレス タグとカスタム IP タグは階層的に見なされるようになりました。カスタム IP タグは組み込みの IP タグよりも優先されます。 たとえば、IP アドレスが脅威インテリジェンスに基づいて **Risky** としてタグ付けされているが、 **それを企業**として識別するカスタム IP タグがある場合、カスタム カテゴリとタグが優先されます。

#### Cloud App Security リリース 98

リリース日: 2017 年 6 月 4 日

**Cloud Discovery の更新:**

- ユーザーは、検出されたアプリに対して高度なフィルター処理を実行できるようになりました。 フィルター処理を使用すると、詳細な調査を実行できます。 たとえば、使用状況に基づいてアプリをフィルター処理します。 特定の種類の検出されたアプリからのトラフィックをアップロードしますか? 検出されたアプリの特定のカテゴリを使用したユーザーの数 左側のパネルで複数選択を実行して、複数のカテゴリを選択することもできます。
- "非準拠のクラウド ストレージ アプリ" などの一般的な検索に基づく Cloud Discovery 用の新しいテンプレートのロールアウトを開始しました。 これらの基本的なフィルターは、検出されたアプリに対して分析を実行するためのテンプレートとして使用できます。
- 使いやすいように、複数のアプリ間で承認や承認解除などのアクションを 1 つのアクションで実行できるようになりました。
- 現在、Azure Active Directory ユーザー グループに基づいてカスタム検出レポートを作成する機能をロールアウトしています。 たとえば、マーケティング部門のクラウド使用を確認する場合は、ユーザー グループのインポート機能を使用してマーケティング グループをインポートし、このグループのカスタム レポートを作成できます。

**新機能:**

- セキュリティ リーダーの RBAC のロールアウトが完了しました。この機能を使用すると、Cloud App Security コンソール内で管理者に付与するアクセス許可を管理できます。 既定では、Active Directory 管理者、Microsoft 365 グローバル管理者、およびセキュリティ管理者Azureはすべて、ポータルで完全なアクセス許可を持ちます。 Azure Active Directory および Microsoft 365 のすべてのセキュリティ 閲覧者は、Cloud App Securityで読み取り専用アクセス権を持っています。 [アクセスの管理] オプションを使用して、追加の管理者を追加したり、アクセス許可をオーバーライドしたりできます。 詳細については、「 [管理者アクセス許可の管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。
- Microsoft インテリジェント セキュリティ グラフによって検出された危険な IP アドレスに関する詳細な脅威インテリジェンス レポートをロールアウトします。 ボットネットによってアクティビティが実行されると、ボットネットの名前 (使用可能な場合) が表示され、特定のボットネットに関する詳細なレポートへのリンクが表示されます。

#### Cloud App Security リリース 97

リリース日: 2017 年 5 月 24 日

**新機能:**

- ファイルとポリシー違反を調査する: [ファイル] ページですべてのポリシーの一致を確認できるようになりました。 さらに、[ファイルのアラート] ページが改善され、特定のファイルの [履歴] に別のタブが含まれるようになりました。 この改善により、特定のファイルのすべてのポリシーで違反履歴をドリルダウンできます。 すべての履歴イベントには、アラート時のファイルのスナップショットが含まれます。 ファイルが削除されたか検疫されたかを示す情報が含まれます。
- [管理検疫](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-admin-quarantine)は、Microsoft 365 SharePoint および OneDrive for Business ファイルのプライベート プレビューで使用できるようになりました。 この機能を使用すると、ポリシーに一致するファイルを検疫したり、自動アクションを設定して検疫したりできます。 Quarantining は、ユーザーの SharePoint ディレクトリからファイルを削除し、元のファイルを選択した管理者検疫の場所にコピーします。

**Cloud Discovery の機能強化:**

- Cisco Meraki ログに対するクラウド検出のサポートが改善されました。
- Cloud Discovery の改善を提案するオプションを使用すると、新しいリスク要因を提案できるようになりました。
- カスタム ログ パーサーは、時刻と日付の設定を分離し、タイムスタンプを設定するオプションを提供することで、ログ形式をサポートするように改善されました。
- Azure Active Directory ユーザー グループに基づいてカスタム検出レポートを作成する機能のロールアウトを開始しました。 たとえば、マーケティング部門のクラウド使用を確認する場合は、ユーザー グループのインポート機能を使用してマーケティング グループをインポートし、このグループのカスタム レポートを作成します。

**その他の更新プログラム:**

- Cloud App Securityには、Microsoft 365 監査ログでサポートされているMicrosoft Power BIアクティビティのサポートが含まれるようになりました。 この機能は段階的にロールアウトされています。 [Power BI ポータルでこの機能を](https://learn.microsoft.com/ja-jp/power-bi/admin/service-admin-auditing)有効にする必要があります。
- アクティビティ ポリシーで、接続されているすべてのアプリでユーザーに対して実行される通知アクションと一時停止アクションを設定できるようになりました。 たとえば、ユーザーのマネージャーに常に通知するようにポリシーを設定し、接続されているアプリでユーザーが複数のログインに失敗したときにすぐにユーザーを中断できます。

#### OOB リリース

- 世界中を席巻するランサムウェアに対する迅速な反応の中で、Cloud App Security チームは WannaCrypt の署名拡張機能を含む新しい[潜在的なランサムウェア アクティビティ検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-ransomware) テンプレートをポータルに追加しました。 このポリシーは、今日設定することをお勧めします。

#### Cloud App Security リリース 96

リリース日: 2017 年 5 月 8 日

**新機能:**

- セキュリティ閲覧者のアクセス許可を段階的にロールアウトし続けます。これにより、Cloud App Security コンソール内で管理者に付与するアクセス許可を管理できます。 既定では、Active Directory と Microsoft 365 グローバル管理者とセキュリティ管理者Azureはすべて、ポータルで完全なアクセス許可を持ちます。 Azure Active Directory および Microsoft 365 のすべてのセキュリティ 閲覧者は、Cloud App Securityで読み取り専用アクセス権を持ちます。 詳細については、「 [管理者アクセス許可の管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)」を参照してください。

    重要

    Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- CSV ベースのログに対するユーザー定義ログ パーサーの Cloud Discovery サポートのロールアウトが完了しました。 Cloud App Securityを使用すると、特定のデータに関連付けられている列を示すツールを提供することで、以前にサポートされていないアプライアンスのパーサーを構成できます。 詳細については、「 [カスタム ログ パーサー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/custom-log-parser)」を参照してください。

**改善：**

- Cloud Discovery で Juniper SSG アプライアンスがサポートされるようになりました。
- 可視性を向上させるために、Cisco ASA ログに対するクラウド検出のサポートが改善されました。
- 一括操作をより簡単に実行し、ポータル テーブルで複数のレコードCloud App Security選択できるようになりました。一括操作を改善するためにページの長さが増えました。
- **ドメイン別の送信共有**と、**共有ファイルの所有者**の組み込みレポートを Salesforce データに対して実行できるようになりました。
- 追加の Salesforce アクティビティのロールアウトを開始し、アクティビティ データから抽出された興味深い情報を追跡できるようにします。 これらのアクティビティには、アカウント、潜在顧客、営業案件、その他のさまざまな興味深い Salesforce オブジェクトの表示と編集が含まれます。
- Exchange 用の新しいアクティビティが追加され、ユーザー メールボックスまたはメールボックス フォルダーに付与されたアクセス許可を監視できます。 これらのアクティビティには、次のものが含まれます。

    - 受信者のアクセス許可を追加する
    - 受信者のアクセス許可を削除する
    - メールボックス フォルダーのアクセス許可を追加する
    - メールボックス フォルダーのアクセス許可を削除する
    - メールボックス フォルダーのアクセス許可を設定する

    たとえば、他のユーザーのメールボックスに **SendAs** アクセス許可が付与されたユーザーを監視できるようになり、その結果、自分の名前で電子メールを送信できるようになりました。

#### Cloud App Security リリース 95

リリース日: 2017 年 4 月 24 日

**Updates:**

- **[アカウント]** ページが更新され、リスクの検出が容易になりました。 内部アカウントと外部アカウントをより簡単にフィルター処理できるようになりました。 ユーザーが管理者権限を持っているかどうかを一目で確認します。 アクセス許可の削除、ユーザーのコラボレーションの削除、ユーザーの中断など、アプリごとに各アカウントに対してアクションを実行できます。 さらに、各アカウントのインポートされた [ユーザー グループ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups) が表示されます。
- Microsoft 職場アカウント (Microsoft 365 および Azure Active Directory) の場合、Cloud App Securityは、プロキシ アドレス、エイリアス、SID などのさまざまなユーザー識別子を 1 つのアカウントでグループ化します。 アカウントに関連するすべてのエイリアスは、プライマリ メール アドレスの下に表示されます。 アクターがユーザー識別子であるアクティビティのユーザー識別子の一覧に基づく。 アクターは、プライマリ ユーザー名 UPN (ユーザー プリンシパル名) として表示されます。 UPN に基づいて、グループが割り当てられ、ポリシーが適用されます。 この変更により、アクティビティの調査が向上し、関連するすべてのアクティビティが異常とグループベースのポリシーに対して同じセッションに融合されます。 この機能は、次の月に段階的にロールアウトされます。
- [ブラウザーの使用] 組み込みレポートに、可能なリスク要因として Robot タグが追加されました。 ブラウザーの使用が古いとしてタグ付けされているだけでなく、ロボットによってブラウザーの使用が実行されたタイミングを確認できます。
- コンテンツ検査ファイル ポリシーを作成するときに、50 以上の一致を持つファイルのみを含むようにフィルターを設定できるようになりました。

#### Cloud App Security リリース 94

リリース日: 2017 年 4 月 2 日

**新機能:**

- Cloud App Securityは、Azure RMS と統合されました。 Microsoft 365 OneDrive および Sharepoint Online のファイルは、Cloud App Security ポータルから直接 Microsoft Rights Management で保護できます。 [ **ファイル** ] ページから保護を実行できます。 詳細については、「[Azure Information Protectionとの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。 今後のバージョンでは、追加のアプリケーションのサポートが提供される予定です。
- これまで、ロボットとクローラーのアクティビティがネットワーク上で行われると、アクティビティがネットワーク上のユーザーによって実行されないため、特に識別が困難でした。 知識がないと、ボットとクローラーがコンピューター上で悪意のあるツールを実行する可能性があります。 Cloud App Securityでは、ロボットとクローラーがネットワーク上でアクティビティを実行しているタイミングを確認するためのツールを提供します。 新しいユーザー エージェント タグを使用して、アクティビティ ログ内のアクティビティをフィルター処理できます。 ユーザー エージェント タグを使用すると、ロボットによって実行されたすべてのアクティビティをフィルター処理でき、これを使用して、この種類のアクティビティが検出されるたびにアラートを生成するポリシーを作成できます。 将来のリリースで、この危険なアクティビティが異常検出アラートに埋め込まれている場合に更新されます。
- 新しい統合アプリのアクセス許可ページを使用すると、ユーザーがサード パーティ製アプリに与えたアクセス許可をより簡単に調査できます。 **[調査**&gt;**App のアクセス許可**] をクリックすると、ユーザーがサード パーティ製アプリに与えたすべてのアクセス許可の一覧を表示できるようになりました。 接続されているアプリごとにアプリのアクセス許可のページを使用すると、さまざまなアプリと付与されたアクセス許可をより適切に比較できます。 詳細については、「アプリの [アクセス許可を管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-app-permissions)」を参照してください。
- 調査を容易にするために、テーブル ドロワーから直接データをフィルター処理できます。 **アクティビティ ログ**の **[ファイル**] テーブルと **[アプリのアクセス許可]** ページが、調査プロセスのピボットを大幅に容易にする新しいコンテキスト アクションで強化されるようになりました。 また、構成ページへのクイック リンクと、1 回のクリックでデータをコピーする機能も追加されました。 詳細については、 [ファイルおよびアクティビティ ドロワーの操作に](https://learn.microsoft.com/ja-jp/defender-cloud-apps/file-filters)関する情報を参照してください。
- Microsoft 365 アクティビティ ログとアラートロールアウトへのMicrosoft Teamsのサポートが完了しました。

#### Cloud App Security リリース 93

リリース日: 2017 年 3 月 20 日

**新機能:**

- インポートされたユーザー グループを含めるか除外するようにポリシーを適用できるようになりました。
- 匿名化Cloud App Securityカスタム暗号化キーを構成できるようになりました。 詳細については、「 [Cloud Discovery の匿名化](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-anonymizer)」を参照してください。
- ユーザーとアカウントの管理をより詳細に制御するために、[アカウント**] ページから**各ユーザーとアカウントのAzure AD アカウント設定に直接アクセスできるようになりました。 各ユーザーの横にある歯車をクリックするだけです。 この変更により、高度なユーザー管理機能グループ管理、MFA の構成、ユーザー サインインに関する詳細、サインインをブロックする機能に簡単にアクセスできます。
- Cloud App Security API を使用して、承認されていないアプリのブロック スクリプトをエクスポートできるようになりました。 メニュー バーの疑問符をクリックし、API ドキュメントをクリックして、Cloud App Security ポータルで API について説明**します**。
- ServiceNow 用のCloud App Security アプリ コネクタが拡張され、OAuth トークンのサポートが含まれるようになりました (ジュネーブ、ヘルシンキ、イスタンブールで導入)。 この変更により、デプロイするユーザーに依存しない ServiceNow へのより堅牢な API 接続が提供されます。 詳細については、「[ServiceNow を Microsoft Cloud App Securityに接続する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-servicenow)」を参照してください。 既存のお客様は、ServiceNow App コネクタ ページで設定を更新できます。
- 追加のサードパーティ DLP スキャナーを構成した場合、DLP スキャンの状態に各コネクタの状態が個別に表示され、可視性が向上します。
- Cloud App Securityには、Microsoft 365 監査ログでサポートされているMicrosoft Teams アクティビティのサポートが含まれるようになりました。 この機能は段階的にロールアウトされています。
- 権限借用イベントExchange Online、委任された管理者、管理者、委任された管理者など、使用されているアクセス許可レベルでフィルター処理できるようになりました。**アクティビティ オブジェクト**&gt; を検索することで、**アクティビティ ログ**で関心のある偽装レベルを表示するイベントを検索できます。
- Microsoft 365 アプリの [ **アプリのアクセス許可** ] タブのアプリ ドロワーに、各アプリの **発行元** が表示されるようになりました。 また、同じ発行元からの追加のアプリを調査するためのフィルターとして Publisher を使用することもできます。
- 危険な IP アドレスは、一般的な **場所** リスク要因の下に重み付けされるのではなく、独立したリスク要因として表示されるようになりました。
- Azure Information Protectionラベルがファイルで無効になっている場合、無効になっているラベルはCloud App Securityで無効として表示されます。 削除されたラベルは表示されません。

**Salesforce のその他のサポート:**

- Cloud App Securityで Salesforce ユーザーを一時停止および停止解除できるようになりました。 このアクションは、Salesforce Connector の [ **アカウント** ] タブで実行できます。 特定のユーザーの行の末尾にある歯車をクリックし、[**一時停止]** または **[中断解除**] を選択します。 一時停止と停止解除は、ポリシーの一部としてガバナンス アクションとして適用することもできます。 Cloud App Securityで取得されたすべての一時停止および中断されていないアクティビティは、[ガバナンス ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)に記録されます。
- Salesforce コンテンツ共有の可視性の向上: パブリック共有ファイル、グループと共有されているファイル、Salesforce ドメイン全体で共有されたファイルなど、共有されたファイルを確認できるようになりました。 可視性の向上は、新しい現在の接続済み Salesforce アプリにさかのぼってロールアウトされます。この情報が初めて更新されるまでに時間がかかる場合があります。
- 次の Salesforce イベントのカバレッジを改善し、 **ユーザーの管理**アクティビティから分離しました。
    - アクセス許可の編集
    - ユーザーを作成する
    - ロールの変更
    - パスワードのリセット

#### Cloud App Security リリース 90、91、92

リリース日: 2017 年 2 月

**特別なお知らせ:**

Cloud App Securityは、ISO、HIPAA、CSA STAR、EU モデル条項などの Microsoft コンプライアンスに正式に認定されています。 Cloud App Securityを選択して、[Microsoft コンプライアンス オファリングに関する](https://www.microsoft.com/trustcenter/compliance/complianceofferings)記事の認定資格の完全な一覧を参照してください。

**新機能:**

- **ユーザー グループのインポート (プレビュー)**API コネクタを使用してアプリを接続する場合、Cloud App Securityでは、Microsoft 365 と Active Directory Azureからユーザー グループをインポートできるようになりました。 インポートされたユーザー グループを使用する一般的なシナリオとしては、人事担当者が見るドキュメントの調査や、エグゼクティブ グループで異常なことが発生した場合、または管理者グループの誰かが米国外でアクティビティを実行した場合にチェックできます。 詳細と手順については、「 [ユーザー グループのインポート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups)」を参照してください。
- アクティビティ ログで、グループ内のユーザーとユーザーをフィルター処理して、特定のユーザーによって実行されたアクティビティと、特定のユーザーに対して実行されたアクティビティを表示できるようになりました。 たとえば、ユーザーが他のユーザーを偽装したアクティビティと、他のユーザーがこのユーザーを偽装したアクティビティを調査できます。 詳細については、「 [アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)」を参照してください。
- **[ファイル**] ページでファイルを調査するときに、特定のファイルの**コラボレーター**にドリルダウンすると、コラボレーターに関する詳細情報が表示されるようになります。 この情報には、内部または外部、ライターまたは閲覧者 (ファイルのアクセス許可)、ファイルがグループと共有されている場合、グループのメンバーであるすべてのユーザーを表示できるようになりました。 すべてのユーザーを表示すると、グループ メンバーが外部ユーザーであるかどうかを確認できます。
- IPv6 サポートがすべてのアプライアンスで使用できるようになりました。
- Cloud Discovery で Barracuda アプライアンスがサポートされるようになりました。
- Cloud App Securityシステム アラートで SIEM 接続エラーがカバーされるようになりました。 詳細については、「 [SIEM 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)」を参照してください。
- Cloud App Securityには、次のアクティビティのサポートが含まれるようになりました。

    - **Microsoft 365、SharePoint/OneDrive**: アプリケーション構成の更新、グループから所有者を削除する、サイトを削除する、フォルダーを作成する
    - **Dropbox**: グループにメンバーを追加する,グループからメンバーを削除する,グループを作成する,グループの名前を変更する,チーム メンバー名を変更する
    - **ボックス**: グループからアイテムを削除する,アイテム共有を更新する,グループにユーザーを追加する,グループからユーザーを削除する

#### Cloud App Security リリース 89

リリース日: 2017 年 1 月 22 日

**新機能:**

- Microsoft 365 Security and Compliance Center DLP イベントをCloud App Securityで表示する機能のロールアウトを開始しています。 Microsoft 365 セキュリティおよびコンプライアンス センターで DLP ポリシーを構成した場合、ポリシーの一致が検出されると、Cloud App Securityアクティビティ ログに表示されます。 アクティビティ ログの情報には、一致をトリガーしたファイルまたは電子メールと、一致したポリシーまたはアラートが含まれます。 **セキュリティ イベント** アクティビティを使用すると、Cloud App Security アクティビティ ログで Microsoft 365 DLP ポリシーの一致を表示できます。 この機能を使用すると、次のことができます。

    - Microsoft 365 DLP エンジンからの DLP 一致をすべて表示します。
    - Microsoft 365 DLP ポリシーのアラートは、特定のファイル、SharePoint サイト、またはポリシーと一致します。
    - DLP ポリシーの一致をトリガーしたファイルにアクセスまたはダウンロードした外部ユーザーなど、より広範なコンテキストで DLP の一致を調査します。
- アクティビティの説明は、明確さと一貫性のために改善されました。 各アクティビティにフィードバック ボタンが表示されるようになりました。 わからないことや質問がある場合は、お知らせください。

**改善：**

- Microsoft 365 用に新しいガバナンス アクションが追加されました。これにより、ファイルのすべての外部ユーザーを削除できます。 たとえば、このアクションを使用すると、 **内部のみの分類を持つファイルから外部共有を削除**するポリシーを実装できます。
- SharePoint Online での外部ユーザーの識別が改善されました。 "外部ユーザー" グループをフィルター処理しても、app@"sharepoint" システム アカウントは表示されません。

#### Cloud App Security リリース 88

リリース日: 2017 年 1 月 8 日

**新機能:**

- SIEM をCloud App Securityに接続します。 SIEM エージェントを構成することで、選択した SIEM にアラートとアクティビティを自動的に送信できるようになりました。 パブリック プレビューとして使用できるようになりました。 完全なドキュメントと詳細については、「SIEM との統合」を参照してください。
- Cloud Discovery で IPv6 がサポートされるようになりました。 Palo Alto と Juniper のサポートをロールアウトしました。今後のリリースでは、より多くのアプライアンスが展開される予定です。

**改善：**

- Cloud App Catalog には新しいリスク要因があります。 ユーザー認証が必要かどうかに基づいてアプリを評価できるようになりました。 認証を適用し、匿名使用を許可しないアプリは、より健全なリスク スコアを受け取ります。
- より使いやすく一貫性のある新しいアクティビティの説明を展開しています。 アクティビティの検索は、この変更の影響を受けることはありません。
- ユーザーとデバイスの識別を強化し、Cloud App Securityデバイス情報を使用してより多くのイベントをエンリッチできるようにしました。

### 2016年に作られたUpdates

#### Cloud App Security リリース 87

リリース日: 2016 年 12 月 25 日

**新機能:**

- ユーザーのプライバシーを保護しながら Cloud Discovery を利用できるように、 [データの匿名化](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-anonymizer) をロールアウト中です。 データの匿名化は、ユーザー名情報を暗号化することによって実行されます。
- ブロックスクリプトをCloud App Securityから追加のアプライアンスにエクスポートする機能をロールアウト中です。 このスクリプトを使用すると、承認されていないアプリへのトラフィックをブロックすることで、シャドウ IT を簡単に削減できます。 このオプションは、次の目的で使用できるようになりました。
    - BlueCoat ProxySG
    - Cisco ASA
    - フォーティネット
    - Juniper SRX
    - パロアルト
    - Websense
- 新しいファイル ガバナンス アクションが追加されました。これにより、ファイルを強制的に親からアクセス許可を継承し、ファイルまたはフォルダーに対して設定された一意のアクセス許可を削除できます。 このファイル ガバナンス アクションを使用すると、親フォルダーから継承するファイルまたはフォルダーのアクセス許可を変更できます。
- External という名前の新しいユーザー グループが追加されました。 このグループは、内部ドメインに属していないすべてのユーザーを含めるためにCloud App Securityによって事前構成された既定のユーザー グループです。 このユーザー グループをフィルターとして使用できます。 たとえば、外部ユーザーが実行したアクティビティを見つけることができます。
- Cloud Discovery 機能では、Sophos Cyberoam アプライアンスがサポートされるようになりました。

**バグ修正:**

- SharePoint Online ファイルと One Drive for Business ファイルは、ファイル ポリシー レポートに表示され、[ファイル] ページには [プライベート] ではなく [内部] として表示されました。 このバグは修正されました。

#### Cloud App Security リリース 86

リリース日: 2016 年 12 月 13 日

**新機能:**

- Cloud App Securityスタンドアロン ライセンスはすべて、一般的な設定からAzure Information Protectionスキャンを有効にする機能を提供します (ポリシーを作成する必要はありません)。

**改善：**

- ファイル名のファイル フィルターと、ファイルとポリシーの MIME タイプ フィルターで "または" を使用できるようになりました。 この変更により、個人データのポリシーを作成するときに "passport" または "driver" という単語を入力するなどのシナリオが可能になります。 フィルターは、ファイル名に "passport" または "driver" を含むファイルと一致します。
- 既定では、DLP コンテンツ検査ポリシーが実行されると、結果として得られる違反のデータがマスクされます。 違反の最後の 4 文字のマスクを解除できるようになりました。

**軽微な機能強化:**

- 新しい Microsoft 365 (Exchange) メールボックス関連のイベントは、ルールの転送と代理人メールボックスのアクセス許可の追加と削除に関連します。
- Azure Active Directory の新しいアプリへの同意の付与を監査する新しいイベント。

#### Cloud App Security リリース 85

リリース日: 2016 年 11 月 27 日

**新機能:**

- 承認されたアプリと接続されたアプリの間で区別が行われました。 承認と承認解除は、検出されたアプリとアプリ カタログ内の任意のアプリに適用できるタグになりました。 接続されたアプリは、より詳細な可視性と制御のために API コネクタを使用して接続したアプリです。 アプリに承認済みまたは承認されていないタグを付けるか、アプリ コネクタを使用して接続できるようになりました (使用可能な場合)。
- この変更の一環として、[承認されたアプリ] ページは、コネクタに関する状態データを外部化する再設計された **[接続済みアプリ** ] ページに置き換えられました。
- ログ コレクターは、[**ソース**] の [**設定]** メニューの [独自の行] で簡単にアクセスできます。
- アクティビティ ポリシー フィルターを作成するときに、同じユーザーが同じターゲット オブジェクトに対して繰り返しアクティビティを実行するときに、繰り返されるアクティビティを無視することを選択することで、誤検知を減らすことができます。 たとえば、同じユーザーが同じファイルを複数回ダウンロードしようとすると、アラートはトリガーされません。
- アクティビティ ドロワーが改善されました。 これで、アクティビティ ドロワーでアクティビティ オブジェクトをクリックすると、詳細をドリルダウンできます。

**改善：**

- アラートの説明で IP 情報を利用できるようになった、不可能な移動アラートなど、異常検出エンジンが改善されました。
- フィルター処理された結果を微調整するために、同じフィルターを複数回追加できるように、複雑なフィルターが改善されました。
- Dropbox のファイルとフォルダーのアクティビティは、可視性を向上するために分離されました。

**バグ修正:**

- 誤検知を作成したシステム アラート メカニズムのバグが修正されました。

#### Cloud App Security リリース 84

リリース日: 2016 年 11 月 13 日

**新機能:**

- Cloud App Securityでは、強化された統合と自動プロビジョニングなど、Microsoft Azure Information Protectionがサポートされるようになりました。 [タグセキュリティで保護された分類] を使用してファイルをフィルター処理し、ファイル ポリシーを設定し、表示する分類ラベルを設定できます。 ラベルは、分類がorganizationのユーザーによって設定されたか、別のテナント (外部) のユーザーによって設定されたかも示します。 また、Azure Information Protection分類ラベルに基づいてアクティビティ ポリシーを設定し、Microsoft 365 で分類ラベルの自動スキャンを有効にすることもできます。 この優れた新機能を利用する方法の詳細については、「[Azure Information Protectionとの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。

**改善：**

- Cloud App Security アクティビティ ログが改善されました。
    - セキュリティとコンプライアンス センターの Microsoft 365 イベントがCloud App Securityと統合され、**アクティビティ ログ**に表示されるようになりました。
    - すべてのCloud App Securityアクティビティは、Cloud App Security アクティビティ ログに管理アクティビティとして登録されます。
- ファイル関連のアラートを調査するのに役立つ、ファイル ポリシーに起因する各アラートで、一致したファイルに対して実行されたアクティビティの一覧を表示できるようになりました。
- 異常検出エンジンでは不可能な移動アルゴリズムが改善され、小規模テナントのサポートが向上しました。

**軽微な機能強化:**

- **アクティビティのエクスポート制限**が 10,000 に引き上げられました。
- Cloud Discovery の手動ログ アップロード プロセスで **スナップショット レポート** を作成するときに、ログ処理にかかる時間の正確な見積もりを受け取るようになりました。
- ファイル ポリシーで、 **コラボレーター** ガバナンスの削除アクションがグループに対して機能するようになりました。
- **[アプリのアクセス許可]** ページで軽微な改善が行われました。
- 10,000 人を超えるユーザーが、Microsoft 365 に接続するアプリにアクセス許可を付与すると、リストの読み込みが遅くなります。 この遅さは修正されました。
- 支払いカード業界に関する追加の属性が**アプリ カタログ**に追加されました。

#### Cloud App Security リリース 83

リリース日: 2016 年 10 月 30 日

**新機能:**

- [アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)と[ファイル ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/data-protection-policies)でのフィルター処理を簡略化するために、同様のフィルターが統合されています。 アクティビティ フィルターを使用します。アクティビティ オブジェクト、IP アドレス、ユーザーです。 ファイル フィルターコラボレーターを使用して、必要なものを正確に見つけます。
- アクティビティ ログ ドロワーの [ **ソース**] で、[ **生データの表示**] のリンクをクリックできます。 このアクションでは、アプリ イベントへのドリルダウンを強化するためにアクティビティ ログの生成に使用される生データがダウンロードされます。
- Okta で追加のログイン アクティビティのサポートを追加しました。 [プライベート プレビュー]
- Salesforce で追加のログイン アクティビティのサポートを追加しました。

**改善：**

- Cloud Discovery スナップショットレポートとトラブルシューティングの使いやすさが向上しました。
- 複数のアプリのアラートに対するアラートリストの可視性が向上しました。
- 新しい Cloud Discovery 継続的レポートを作成するときの使いやすさが向上しました。
- ガバナンス ログの使いやすさが向上しました。

#### Cloud App Security リリース 82

リリース日: 2016 年 10 月 9 日

**改善：**

- アクティビティ [ **メールの変更]** と **[パスワードの変更]** は、Salesforce の汎用 [ **ユーザーの管理** ] アクティビティから独立するようになりました。
- SMS の 1 日あたりのアラート制限の明確化を追加しました。 電話番号ごとに 1 日あたり最大 10 件のメッセージが送信されます (UTC)。
- プライバシー シールドの Cloud Discovery 属性に新しい証明書が追加されました。これは、セーフ ハーバー (米国のベンダーにのみ関連) に置き換えられました。
- 問題の修復を容易にするために、API コネクタのエラー メッセージにトラブルシューティングが追加されました。
- Microsoft 365 サード パーティ製アプリ スキャンの更新頻度の向上。
- Cloud Discovery ダッシュボードの機能強化。
- チェックポイント Syslog パーサーが改善されました。
- サードパーティ製アプリを禁止および禁止解除するためのガバナンス ログの機能強化。

**バグ修正:**

- ロゴをアップロードするためのプロセスが改善されました。

#### Cloud App Security リリース 81

リリース日: 2016 年 9 月 18 日

**改善：**

- Cloud App Securityは、Microsoft 365 のファースト パーティ アプリになりました。 以降は、1 回のクリックで Microsoft 365 をCloud App Securityに接続できます。
- ガバナンス ログの新しい外観 - アクティビティ ログとファイル テーブルと同じ明確な外観にアップグレードされました。 新しいフィルターを使用して、必要なものを簡単に見つけ、ガバナンス アクションを監視します。
- 複数の失敗したログインと追加のリスク要因に対して、異常検出エンジンが改善されました。
- Cloud Discovery スナップショット レポートが改善されました。
- アクティビティ ログの管理アクティビティが改善されました。パスワードの変更、ユーザーの更新、パスワードのリセットは、アクティビティが管理アクティビティとして実行されたかどうかを示すようになりました。
- システム アラートのアラート フィルターが改善されました。
- アラート内のポリシーのラベルがポリシー レポートにリンクされるようになりました。
- Dropbox ファイルに所有者が指定されていない場合は、設定した受信者に通知メール メッセージが送信されます。
- Cloud App Securityでは、サポートを合計 41 言語に拡張する追加の 24 の言語がサポートされています。

#### Cloud App Security リリース 80

リリース日: 2016 年 9 月 4 日

**改善：**

- DLP スキャンが失敗すると、Cloud App Securityファイルをスキャンできなかった理由の説明が表示されます。 詳細については、「 [コンテンツ検査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/content-inspection)」を参照してください。
- 異常検出エンジンに対して改善が行われました。これには、不可能な旅行アラートの改善が含まれます。
- アラートの無視エクスペリエンスが改善されました。 また、アラートが興味深かったかどうかと、その理由をCloud App Security チームに知らせることができるように、フィードバックを追加することもできます。 フィードバックは、Cloud App Security検出を改善するために使用されます。
- Cisco ASA Cloud Discovery パーサーが改善されました。
- Cloud Discovery ログの手動アップロードが完了すると、電子メール通知が届きます。

#### Cloud App Security リリース 79

リリース日: 2016 年 8 月 21 日

**新機能:**

- **新しいクラウド検出ダッシュボード** - 新しい Cloud Discovery ダッシュボードを使用できます。これは、organizationでクラウド アプリがどのように使用されているかについてのより多くの洞察を提供するように設計されています。 使用されているアプリの種類、開いているアラート、organization内のアプリのリスク レベルの概要をひとめで確認できます。 また、organization内の上位のアプリ ユーザーを把握し、アプリの本社の場所マップを提供することもできます。 新しいダッシュボードには、データをフィルター処理するためのより多くのオプションがあり、最も関心のある内容に応じて特定のビューを生成したり、わかりやすいグラフィックスを使用して全体像を一目で把握したりできます。
- **新しい Cloud Discovery レポート** - Cloud Discovery の結果を表示するために、スナップショット レポートと継続的レポートという 2 種類のレポートを生成できるようになりました。 スナップショット レポートは、ファイアウォールとプロキシから手動でアップロードする一連のトラフィック ログに対してアドホックな可視性を提供します。 継続的レポートには、Cloud App Securityのログ コレクターを使用してネットワークから転送されたすべてのログの結果が表示されます。 これらの新しいレポートでは、すべてのデータの可視性が向上し、Cloud App Security機械学習異常検出エンジンによって識別される異常な使用の自動識別、堅牢で詳細なポリシー エンジンを使用して定義された異常な使用の識別が提供されます。 詳細については、「 [Cloud Discovery の設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)」を参照してください。

**改善：**

- 次のページの一般的な使いやすさの向上: ポリシー ページ、全般設定、メール設定。
- [アラート] テーブルで、読み取りアラートと未読アラートを区別しやすくなりました。 読み取りアラートの左側には青い線が表示され、既に読み取っていることを示す灰色で表示されます。
- アクティビティ ポリシー **繰り返しアクティビティ** パラメーターが更新されました。
- [アカウント] ページでユーザー **の種類** 列が追加され、各ユーザーが持つユーザー アカウントの種類を確認できるようになりました。 ユーザーの種類はアプリ固有です。
- OneDrive と SharePoint のファイル関連アクティビティに対して、ほぼリアルタイムのサポートが追加されました。 ファイルが変更されると、Cloud App Securityはスキャンをほぼすぐにトリガーします。

#### Cloud App Security リリース 78

リリース日: 2016 年 8 月 7 日

**改善：**

- 特定のファイルから、右クリックして **[関連検索**] を選択できるようになりました。 アクティビティ ログから、ターゲット オブジェクト フィルターを使用し、特定のファイルを選択できます。
- Juniper と Cisco ASA の追加など、クラウド検出ログ ファイル パーサーが改善されました。
- Cloud App Securityでは、アラートを無視したときに、アラートの改善に関するフィードバックを提供できるようになりました。 アラートを無視する理由をお知らせすることで、Cloud App Securityアラート機能の品質を向上させることができます。 たとえば、興味深くはありません。同様のアラートが多すぎるため、実際の重大度は低くなる必要があります。 アラートが正確ではありません。
- [ファイル ポリシー] ビューで、またはファイルを表示するときに、ファイル ドロワーを開くと、[一致したポリシー] への新しいリンクが追加されました。 クリックすると、すべての一致を表示できるようになり、すべて無視できるようになりました。
- ユーザーが属する組織単位が、関連するすべてのアラートに追加されるようになりました。
- 手動でアップロードしたログの処理が完了したときに通知するメール通知が送信されるようになりました。

#### Cloud App Security リリース 77

リリース日: 2016 年 7 月 24 日

**改善：**

- 使いやすさのために[Cloud Discovery Export]\(クラウド検出のエクスポート\) ボタン アイコンが改善されました。
- アクティビティを調査するときに、ユーザー エージェントが解析されなかった場合は、生データを確認できるようになりました。
- 異常検出エンジンには、次の 2 つの新しいリスク要因が追加されました。
    - Cloud App Securityでは、リスクの計算の一環として、ボットネットと匿名 IP アドレスに関連付けられている IP アドレス タグが使用されるようになりました。
    - Microsoft 365 アクティビティが高ダウンロード率で監視されるようになりました。 Microsoft 365 のダウンロードレートがorganizationまたは特定のユーザーの通常のダウンロードレートよりも高い場合は、異常検出アラートがトリガーされます。
- Cloud App Securityは、新しい Dropbox [Secure Sharing 機能](https://blog.dropbox.com/topics/product/new-dropbox-productivity-tools) API と互換性があります。
- 検出ログ解析エラーに詳細を追加する機能強化が行われました。たとえば、クラウド関連のトランザクションなし、すべてのイベントが古い、破損したファイル、ログ形式が一致しません。
- アクティビティ ログの日付フィルターが改善されました。時間でフィルター処理する機能が含まれるようになりました。
- 使いやすさのために [IP アドレス範囲] ページが改善されました。
- Cloud App Securityには、Microsoft Azure Information Protection (プレビュー バージョン) のサポートが含まれるようになりました。 タグセキュリティで保護された分類を使用して、ファイルをフィルター処理し、ファイル ポリシーを設定できます。 次に、表示する分類ラベルのレベルを設定します。 ラベルは、分類がorganizationのユーザーによって設定されたか、別のテナント (外部) のユーザーによって設定されたかも示します。

#### Cloud App Security リリース 76

リリース日: 2016 年 7 月 10 日

**改善：**

- 組み込みのレポート内のユーザーの一覧をエクスポートできるようになりました。
- 集約されたアクティビティ ポリシーの使いやすさが向上しました。
- TMG W3C ファイアウォール ログ メッセージ パーサーのサポートが強化されました。
- ファイル ガバナンス アクションドロップダウンの使いやすさが向上しました。これにより、コラボレーション、セキュリティ、調査アクションに分けられます。
- [メールの送信] のアクティビティExchange Online、不可能な移動検出が改善されました。
- ナビゲーションを容易にするために、[アラート] ページと [ポリシー] ページの上部にタイトル (階層リンク) の新しいリストが追加されました。

**バグ修正:**

- [ファイル ポリシー] の [DLP] 設定の [クレジット カード] のプリセット式が [すべて: 財務: クレジット カード] に変更されました。

#### Cloud App Security リリース 75

リリース日: 2016 年 6 月 27 日

**新機能:**

- サポートされている Salesforce イベントの増え続ける一覧に、新しい追加が追加されました。 イベントには、レポート、共有リンク、コンテンツ配布、偽装ログインなどの分析情報の提供が含まれます。
- Cloud App Security ダッシュボードの接続済みアプリ アイコンは、過去 30 日間を反映するようにダッシュボードに表示されるアプリの状態に合わせて調整されました。
- 全角画面のサポート。

**バグ修正:**

- SMS アラートの電話番号が挿入時に検証されるようになりました。

#### Cloud App Security リリース 74

リリース日: 2016 年 6 月 13 日

- アラート画面が更新され、詳細情報が一目でわかります。 Updatesには、すべてのユーザー アクティビティを一目で確認する機能、アクティビティのマップ、関連するユーザー ガバナンス ログ、アラートがトリガーされた理由の説明、ユーザー ページからの追加のグラフとマップが含まれます。
- Cloud App Securityによって生成されたイベントに、イベントの種類、形式、ポリシー グループ、関連オブジェクト、説明が含まれるようになりました。
- Microsoft 365 Apps for enterprise、OneNote、Office Online、[およびすべてのクラウド メールボックスの組み込みのセキュリティ機能に対して](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)、新しい IP アドレス タグが追加されました。
- これで、メイン検出メニューからログをアップロードするオプションが追加されました。
- IP アドレス カテゴリ フィルターが改善されました。 IP アドレス カテゴリ null は、未分類と呼ばれるようになりました。 IP アドレス データを持たないすべてのアクティビティを含めるために、値なしという新しいカテゴリが追加されました。
- Cloud App Securityのセキュリティ グループは、Active Directory セキュリティ グループとの混乱を避けるために、ユーザー グループと呼ばれるようになりました。
- IP アドレスごとにフィルター処理し、IP アドレスなしでイベントを除外できるようになりました。
- アクティビティ ポリシーとファイル ポリシーで一致が検出されたときに送信される通知メールの設定に変更が加えられました。 通知を使用して CC する受信者のメール アドレスを追加できるようになりました。

#### Cloud App Security リリース 73

リリース日: 2016 年 5 月 29 日

- 更新されたアラート機能: ポリシーごとのアラートを電子メールで送信するか、テキスト メッセージとして送信するように設定できるようになりました。
- [アラート] ページ: 高度な解決オプションとインシデント管理を有効にするための設計が改善されました。
- ポリシーの調整: アラートを使用すると、アラート解決オプションからポリシー設定ページに直接移動できるようになり、アラートに基づく微調整が容易になります。
- 異常検出リスク スコアの計算の改善と、顧客からのフィードバックに基づく誤検知率の削減。
- アクティビティ ログのエクスポートに、イベント ID、イベント カテゴリ、およびイベントの種類名が含まれるようになりました。
- ポリシー作成の外観と使いやすさの向上 ガバナンス アクション。
- Microsoft 365 の調査と制御の簡素化 - Microsoft 365 の選択により、Microsoft 365 Suite に含まれるすべてのアプリが自動的に選択されます。
- これで、接続されているアプリで構成されている電子メール アドレスに通知が送信されるようになりました。
- 接続エラー時に、エラーの詳細な説明がクラウド アプリによって提供されるようになりました。
- ファイルがポリシーと一致すると、ファイルにアクセスするための URL がファイル ドロワーに提供されるようになりました。
- アクティビティ ポリシーまたは異常検出ポリシーによってアラートがトリガーされると、一致に関する情報を提供する新しい詳細な通知が送信されます。
- アプリ コネクタが切断されると、自動システム アラートがトリガーされます。
- アラート ページ内から、1 つのアラートまたはアラートの一括選択を無視して解決できるようになりました。

#### Cloud App Security リリース 72

リリース日: 2016 年 5 月 15 日

- 一般的な外観とインフラストラクチャの機能強化(次を含む):

    - Cloud Discovery の手動ログ アップロード プロセスに関するより多くの支援を提供する新しい図。
    - 認識されない ("その他") ログ ファイルを更新するためのプロセスが改善されました。 このプロセスには、ファイルに追加のレビューが必要であることを知らせるポップアップが含まれています。 データが使用可能になると通知されます。
    - 古いブラウザーとオペレーティング システムのアクティビティとファイル ログを調査するときに、その他のアクティビティとファイル違反が強調表示されます。
- Cisco ASA、Cisco FWSM、Cisco Meraki、W3C の追加など、クラウド検出ログ ファイル パーサーが改善されました。
- Cloud Discovery の既知の問題の改善。
- 所有者のドメインと内部/外部の所属に対して追加された新しいアクティビティ フィルター。
- Microsoft 365 オブジェクト (ファイル、フォルダー、URL) を検索できる新しいフィルターが追加されました。
- 異常検出ポリシーの最小限のリスク スコアを構成する機能が追加されました。
- ポリシーに違反したときにアラートを送信するように設定すると、アラートを送信する最小重大度レベルを設定できるようになりました。 これにはorganizationの既定の設定を使用することも、特定のアラート設定をorganizationの既定値として設定することもできます。

問題が発生した場合は、こちらにお問い合わせください。 製品の問題に関するサポートを受ける場合は、[サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開いてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/release-notes"} -->
## 新機能 |Microsoft Defender for Cloud Apps - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/release-notes
- Service: defender-for-cloud-apps
- Article date: 2026-11-16
- Summary: この記事は、Microsoft Defender for Cloud Appsの最新リリースの新機能を知るために頻繁に更新されます。

>
> *対象: Microsoft Defender for Cloud Apps*

この記事は、Microsoft Defender for Cloud Appsの最新リリースの新機能を知るために頻繁に更新されます。

その他の Microsoft Defender セキュリティ製品の新機能に関する詳細情報は、以下を参照してください。

- [Microsoft Defender XDRの新機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/whats-new)
- [Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender for Identityの新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)

以前のリリースに関するニュースについては、[Microsoft Defender for Cloud Appsの過去の更新プログラムのアーカイブに関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/release-note-archive)参照してください。

### 2026 年 11 月

#### GitHub コネクタの強化(プレビュー)

Microsoft Defender for Cloud Apps の GitHub コネクタは、**組織レベル**と**エンタープライズレベルの**接続の両方をサポートするようになりました。 このアップデートにより、セキュリティチームはオンボーディングを一元化し、GitHub Enterprise環境全体での可視性を向上させます。

**新しいコネクタインスタンス**を作成し、**エンタープライズレベルで**接続することを強く推奨します。 単一のエンタープライズ接続により、その企業内のすべての組織がカバーされ、組織ごとのコネクタ設定を不要にし、管理上の負荷を削減し、防御者が企業全体の GitHub 活動を完全に把握できるようにします。

**エンタープライズレベルで**接続すれば、GitHub Copilot CLIを標的としたデバイスコードフィッシングシナリオを含む、開発者ワークフローにおけるアイデンティティ駆動型攻撃に対する保護も強化されます。

セットアップのガイダンスについては、「[GitHub Enterprise 環境の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github)」を参照してください。 検出および中断のカバーについては、「 [信頼されたID攻撃からAIエージェントを保護する(プレビュー)](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks)」をご覧ください。

### 2026 年 10 月

#### SaaSアカウントのアイデンティティインベントリとの統合の自動有効化

**2026年10月15日より**、Microsoft Defender for Cloud AppsとIdentity Inventory間のSaaSアカウント統合は、オプトインから自動イネーブルメントへと移行します。 この統合は、**User group admin** または **App/instance admin** の役割を使わない対象テナントに対して自動的に有効化されます。 適格な入居者は何の措置も取る必要はありません。

詳細は「 [アイデンティティインベントリ統合](https://aka.ms/saas-accounts-integration)」をご覧ください。

### 2026 年 8 月

#### 新規Defender for Cloud Appsの顧客には、デフォルトでUnified RBACが有効化されています

2026年8月から、Microsoft Defenderの統合ロールベースアクセス制御(RBAC)が**新規**Defender for Cloud Appsの顧客向けに自動的に有効化されます。 手動でのワークロードの有効化は不要です。

Unified RBACは、Microsoft Defender製品全体でロールと権限を管理するための集中的な体験を提供します。 詳細については、[Microsoft Defenderの統一ロールベースアクセス制御](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)および[Defender for Cloud Appsの管理者アクセス構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)をご覧ください。

### 2026 年 6 月

#### 2027 年 1 月 6 日に廃止されるファイル ポリシー

ファイル ベースのデータ保護は、Defender for Cloud AppsからMicrosoft Purviewに移行しています。 ファイル ポリシーは、 **2027 年 1 月 6** 日に廃止されます。 既存のファイル ポリシーを確認し、提供終了日より前Microsoft Purview DLP または自動ラベル付けポリシーとして再作成します。 パリティギャップやガバナンスアクションマッピングなどの詳細なガイダンスについては、「[ファイル ポリシーをMicrosoft Purviewに移行する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)」を参照してください。

#### Salesforce コネクタの機能強化 (プレビュー)

最新の Salesforce 攻撃では、OAuth トークン、接続されたアプリ、セッション、API がますます悪用され、多くの場合、MFA と従来の制御がバイパスされます。 Microsoft Defender for Cloud Apps用 Salesforce コネクタは、これらの攻撃を検出するための装備が強化されました。 コネクタは、Salesforce Real-Time イベント監視データを取り込み、より高度な調査コンテキストで ID と OAuth の脅威をほぼリアルタイムで検出し、Salesforce Connected Apps と External Client Apps (ECA) の OAuth アプリ ガバナンスを追加します。

最適な検出範囲を確保するために、Salesforce 管理者は Salesforce コンソールで Real-Time Event Monitoring を有効にすることをお勧めします。 これを有効にすると、待機時間が短縮され、より堅牢な検出が可能になります。

- **リアルタイムイベント監視**:Salesforce 管理者が Salesforce Event Manager で関連イベント **のデータを保存** を有効にすると、Salesforce コネクターは数分以内に Salesforce Real-Time Event Monitoring データを取り込みます。 これにより、OAuth の不正使用、セッション ハイジャック、資格情報の詰め込み、異常な API アクティビティの検出範囲が向上し、OAuth アプリインベントリには Salesforce Connected Apps と External Client Apps (ECA) が含まれます。 詳細については、「 [Salesforce のリアルタイム イベント監視を有効にする」を参照してください](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-salesforce#enable-salesforce-real-time-event-monitoring-preview)。
- **Salesforce OAuth アプリ向けの高特権および未使用アプリのインサイト**: [アプリケーションインベントリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/applications-inventory) の OAuth apps タブには、Salesforce の実用的なインサイトとして **「高特権アプリ** 」と **「未使用アプリ** 」が含まれています。 これらの分析情報は、**ID インベントリ**の **[非人間 ID**] タブの **[高い特権**と[未使用](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)の統計] にも影響します。
- **Salesforce OAuth アプリの権限**表示:**アプリ ガバナンス** ページの**権限**リストには Salesforce Connected Apps と External Client Apps(ECA)が含まれるようになり、各 Salesforce OAuth アプリに付与された権限を確認できます。 詳細については、「 [アプリガバナンスを使用してアプリの詳細を表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)」を参照してください。

### 2026 年 5 月

#### 承認されていないアプリ アクセスに関する情報アラートを無効にする (プレビュー)

ユーザーが承認されていないアプリにアクセスしたときに生成される情報アラートを無効にできるようになりました。 [Microsoft Defender for Endpoint] 設定の [**ブロックされたアプリ アクセスに対するアラートの生成**] トグルを使用すると、ブロックの適用をアクティブにしたまま、これらのアラートを抑制できます。 詳細については、「 [承認されていないアプリ アクセスの情報アラートを無効にする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern#disable-informational-alerts-for-unsanctioned-app-access-preview)」を参照してください。

### 2026 年 3 月

#### 精度向上のためのセキュア スコア カテゴリの計算の更新

精度を向上させ、組織の ID をより適切に保護するために、 **クラウド アプリ** の推奨事項として分類されたセキュリティに関する推奨事項の一部が ID 関連と見なされ、[ **ID** ] カテゴリにグループ化されるようになりました。 セキュリティ スコアの合計は変更されませんが、個々の ID とアプリのスコアが変更される可能性があります。

### 2026 年 1 月

#### Workday コネクタが最小特権アクセス許可モデルに更新されました

Workday コネクタでは、機能するために "表示" アクセス許可のみが必要になりました。 最小特権の原則により適合させるため、「変更」アクセス許可要件を削除しました。 既存の構成は引き続き機能しますが、管理者は、セキュリティのベスト プラクティスとしてこれらの不要な権限を削除するように Workday アカウント設定を更新することをお勧めします。

詳細については、[Defender for Cloud Apps が Workday 環境の保護にどのように役立つか](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-workday)を参照してください。

### 2025 年 12 月

#### Microsoft Defender for Cloud Apps のアクセス許可が、Microsoft Defender の統合された RBAC と統合されました。

[Microsoft Defender for Cloud Apps の権限と Microsoft Defender unified RBAC との統合](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new-in-microsoft-defender-urbac#microsoft-defender-for-cloud-apps-permissions-are-now-integrated-with-microsoft-defender-xdr-unified-rbac) が世界中で利用可能になりました。 詳細については、「[Microsoft Defender for Cloud Appsアクセス許可をMicrosoft Defender統合 RBAC アクセス許可にマップ](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#map-microsoft-defender-xdr-unified-rbac-permissions-to-existing-rbac-permissions)する」を参照してください。 Defender for Cloud Apps ワークロードをアクティブ化するには、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

#### アプリ ガバナンスの未使用アプリ分析情報機能の可用性の向上 (プレビュー)

Microsoft Defender for Cloud Apps アプリ ガバナンス未使用のアプリ分析情報機能は、管理者が未使用の Microsoft 365 接続 OAuth アプリを特定して管理し、ポリシー ベースのガバナンスを適用し、高度なハンティング クエリを使用してセキュリティを強化するのに役立ちます。 この機能は、ほとんどの商用クラウドのお客様が利用できるようになりました。 詳細については、「 [アプリの検疫機能を使用したアプリのセキュリティ保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-secure-apps-app-hygiene-features)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/risk-score"} -->
## クラウド アプリ カタログとリスク スコア - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud Appsのクラウド アプリ カタログと、クラウド アプリ のリスク スコアを使用してカスタマイズする方法について説明します。

Microsoft Defender for Cloud Apps **クラウド アプリ カタログ** ページには、31,000 を超える検出可能なクラウド アプリの完全な一覧が表示されます。 Defender for Cloud Apps の検出では、トラフィック ログを検出対象のクラウド アプリと照合して分析し、クラウドの利用状況、シャドウ IT、および組織にもたらされるリスクを継続的に可視化します。 **クラウド アプリ カタログ**を使用して、organizationのセキュリティ要件に適合するアプリを特定します。

以下に例を示します。

[Image: クラウド アプリ カタログを示すスクリーンショット]

クラウド アプリ カタログ内のアプリは、90 を超えるリスク要因に基づいてスコア付けされます。 以下のセクションでは、カタログでカバーされているアプリの特定方法や、クラウドアプリのリスクスコアの利用およびカスタマイズ方法について説明します。

ヒント

既定では、Defender for Cloud Appsカタログに含まれていないアプリを検出できません。 現在カタログに含まれていないアプリのDefender for Cloud Appsデータを表示するには、[ID のDefenderのMicrosoft 365ロードマップを確認](https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=Microsoft%20Defender%20for%20Identity)し、クラウド アプリ カタログの変更を提案するか、[カスタム クラウド アプリを作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-custom-apps)することをお勧めします。

### リスク スコアリング プロセス

Defender for Cloud Appsは、規制認定、業界標準、ベスト プラクティスに基づいてリスクを評価します。 このスコアは、各アプリの企業向け利用成熟度を評価したDefender for Cloud Appsの評価を表しています。

任意のアプリの合計スコアは、Defender for Cloud Apps が信頼性を評価する際に考慮する、以下のリスク カテゴリのサブスコアの加重平均です。

| リスク カテゴリ | 説明 |
| --- | --- |
| **全般** | ドメイン、創立年、人気など、アプリを生成する会社に関する基本的な事実。 これらのフィールドは、会社の安定性を最も基本的なレベルで示すものです。 |
| **セキュリティ** | 検出されたアプリで使用されるデータのセキュリティを扱うすべての標準を考慮し、多要素認証、暗号化、データ分類、データ所有権などのフィールドが含まれます。 |
| **コンプライアンス** | アプリを生成する会社によって支持される一般的なベスト プラクティスコンプライアンス基準を説明します。 仕様の一覧には、HIPAA、CSA、PCI-DSS などの標準が含まれています。 |
| **法務** | DMCA、データ保持ポリシーなど、アプリのユーザーのデータ保護とプライバシーを確保するための規制とポリシーをインプレースで説明します。 |

各サブスコアには、さらに多くのプロパティが含まれています。 各プロパティは、値に応じて 0 から 10 の間で予備スコアを受け取ります。

- *True*/*False* の値には、それぞれ 10 または 0 が割り当てられます。
- ドメインの有効期間などの*連続プロパティ*は、スペクトル内の特定の値を受け取ります。

各プロパティのスコアは、カテゴリ内の他のすべての既存のフィールドに対して重み付けされ、カテゴリのサブスコアが作成されます。 スコア未設定のアプリが見つかった場合、通常はそのアプリのプロパティが不明であるため、スコア未設定になっていることを示します。

リスク スコアは、次のソースを使用して最新の状態に保たれます。

- SOC 2 コンプライアンス、サービス条件、サインイン URL、プライバシー ポリシー、HQ の場所などの属性に対して、**クラウド アプリから自動的に抽出されたデータ**。
- HTTP セキュリティ ヘッダーなどの属性**に対して、高度な Defender for Cloud App アルゴリズムを使用してデータが自動的に抽出されます**。
- 保存時の暗号化などの属性に対する**Defender for Cloud Apps分析チームによる継続的分析**。
- **顧客が** クラウド アプリ カタログに対する変更を要求する。 すべての要求は、クラウド分析チームによってレビューされ、その結果に基づいて更新されます。 詳細については、「 リスク スコアの更新を要求する」を参照してください。

### クラウド アプリのセキュリティ リスクを確認する

クラウド アプリ カタログを確認して、organizationによって使用されるアプリがorganizationのセキュリティ要件に適合していることを確認します。 たとえば、組織内で使用されている CRM アプリのセキュリティが十分に確保されていることを定期的に確認したい場合があります。 これらのセキュリティ条件を満たす組織内の CRM アプリを特定するには、次の手順を使用します。

1. Defenderポータルにサインインし、「**クラウドアプリ**&gt;**クラウドアプリカタログ**」を選択してください。
2. [ **カテゴリ別に参照]** ボックスの一覧で、[ **CRM**] を選択します。 必要に応じて、検索ボックスを使用してカテゴリを検索します。
3. [ **詳細フィルター** ] トグルを選択して、次の高度なフィルターを構成します。

    - **コンプライアンス リスク要因**&gt;**SOC 2**&gt;**equals**&gt;**はい**
    - **コンプライアンス リスク要因**&gt;**ISO 27001**&gt;**equals**&gt;**はい**
    - **セキュリティ リスク要素**&gt;**保存データの暗号化方式**&gt;**一致しない**&gt;**サポートされていない、該当なし**
    - **セキュリティ リスク要因**&gt;**管理者監査証跡**&gt;**次と等しい**&gt;**はい**
    - **セキュリティ リスク要因**&gt;**ユーザー監査証跡**&gt;**equals**&gt;**はい**

    以下に例を示します。

    [Image: コンプライアンスリスク要因を示すスクリーンショット]

    [Image: セキュリティ リスクファクター フィルターを示すスクリーンショット]
4. グリッドに表示されているフィルターされたアプリを確認し、組織で使用しているアプリに組織に適したリスク スコアが付いていることを確かめます。 詳細については、アプリを選択して展開します。

    特定のアプリをスコア付けするときに、リスク要因とリスク カテゴリに与えられる重みを確認することをお勧めします。 展開されたアプリの詳細で、下にスクロールし、各リスク要因名の横にある **i** ボタンをポイントして詳細を確認します。 以下に例を示します。

    [Image: リスク計算スコアを使用したディザスター リカバリー 計画に関する詳細情報を示すスクリーンショット]

### リスク スコアをカスタマイズする

既定では、評価されたすべてのさまざまなパラメーターに等しい重みが与えられます。 組織にとって重要または重要でないパラメータがある場合は、必要に応じてパラメータの重みを変更することが重要です。

以下に例を示します。

1. Microsoft Defender XDRにサインインし、[&gt;&gt;&gt;] を選択します。
2. 各フィールドまたはリスク カテゴリの **[重要度** ] スライドをスライドして、フィールドまたはリスク カテゴリの重みを変更します。 重要度は、 **無視**、 **低**、 **中**、 **高**、または **非常に高に**設定できます。
3. [ **N/A 値** ] チェック ボックスをオンにして、スコア計算で値を使用できないか適用できないかを定義します。 N/A 値をスコア計算に含めると、計算されたスコアに負の影響が与えられます。

### リスク スコアをオーバーライドする

重み付けの方法を変更せずに特定のアプリのリスク スコアを上書きして、組織ですぐに結果を得られるようにしたい場合があります。 たとえば、リスク スコアが 8 であるアプリがあり、アプリが承認され、organizationによって推奨されている場合は、選択したアプリに対してのみリスク スコアを 10 に変更できます。

**特定のアプリのリスク スコアをオーバーライドするには**:

1. Defenderポータルにサインインしてください。 [ **クラウド検出** ] または [ **クラウド アプリ カタログ** ] ページで、オーバーライドするアプリを見つけます。
2. 3 つのドット メニューを選択し、[ **アプリ スコアのオーバーライド**] を選択します。
3. [ **オーバーライド スコア** ] ダイアログで、適用するリスク スコアを選択し、[保存] を選択 **します**。

    ビジネス上の正当な理由の詳細を含む **アプリ メモ** を追加して、他の管理者への変更を明確にします。

### リスク スコアの更新を要求する

新しいリスク要因、スコアの更新、または古くなったアプリ データについて、Defender for Cloud Appsセキュリティ分析チームによるレビューを要求できます。

**リスク スコアの変更を要求するには**:

1. Microsoft Defender XDRにサインインし、[**クラウド アプリ**&gt;**Cloud アプリ カタログ**] を選択し、更新するアプリを見つけます。
2. [ **クラウド アプリ カタログ** ] ページで、更新するアプリ行をクリックし、[ **スコア更新の要求**] を選択します。 以下に例を示します。

    [Image: リスク スコアの更新を要求する方法のスクリーンショット。]
3. [ **改善候補** ] ダイアログで、スコアの更新を要求するか、新しいリスク要因を提案するか、アプリ データを更新するかを選択します。
4. 分析が完了した際にお知らせできるようにし、またチームがさらに詳しい情報を必要とする場合に備えて、**この件について連絡を受けてもよい**オプションを選択することをお勧めします。

### クラウド アプリ カタログの変更を提案する

環境内で、Defender for Cloud Appsによってスコア付けされていない新しいアプリが見つかる場合は、セキュリティ分析チームからアプリのレビューを依頼してください。 また、新しいリスク要因、スコアの更新、または古くなったアプリ データのレビューを要求することもできます。

**新しいアプリを提案するには:**

1. [ **Cloud Discovery** ] ページの [ **検出されたアプリ** ] タブで、[ **アクション** ] を選択し、[ **新しいアプリの提案**] を選択します。

    [Image: Defender for Cloud Appsの [アプリの提案] メニュー項目を示すスクリーンショット。]
2. [ **新しいクラウド アプリの提案** ] ポップアップで、新しいアプリの詳細を入力します。 アプリの名前とドメインを含めます。

    [Image: 新しいアプリのポップアップ候補を示すスクリーンショット]
3. アプリに関する追加情報が必要な場合に備えて、Defender for Cloud Apps アナリストから連絡を受け取るために、このチェック ボックスをオンにすることをお勧めします。

注:

organizationで Defender for Endpoint と Defender for Cloud Apps の統合が有効になっている場合、承認されていないすべてのクラウド アプリケーションのブロック インジケーターが Defender for Endpoint で作成されます。 Microsoft は、アプリの URL またはインジケーターの一覧を最新の状態に保つために最善を尽くしますが、アプリ ベンダーが Web、デスクトップ、モバイルなどのアプリの種類ごとに異なる URL を追加、変更、使用することは制御できません。これにより、カタログ内の URL やインジケーターがないため、アプリまたはアプリの種類に対して一貫性のない動作が発生します。 アプリ ベンダーが、カタログにまだ表されていない追加または変更された URL を使用している場合は、クラウド アプリ カタログに変更を提案して、それらの URL を追加します。

### サポートされているフィルターとカテゴリ

**[クラウド アプリ カタログ**] ページでは、ページの上部に一覧表示されているドロップダウンから使用できる基本的なフィルターがサポートされています。 高度なフィルターを使用するには、右上の **[詳細フィルター** ] オプションをオンに切り替えます。

高度なフィルターには、次のものが含まれます。

| フィルター | 説明 |
| --- | --- |
| **アプリ タグ** | カスタマイズ **した**フィルターで使用するカスタム タグを [承認済み]、[ **承認なし**] の順に選択するか、カスタム タグを作成します。 |
| **アプリとドメイン** | 特定のドメインで使用される特定のアプリまたはアプリをフィルター処理します。 |
| **Categories** | **[クラウド アプリ カタログ**] ページの左側に表示されるアプリ カテゴリに従ってフィルター処理します。 詳細については、「 サポートされているクラウド アプリ カタログ カテゴリ」を参照してください。 |
| **コンプライアンス リスク要因** | アプリが準拠している可能性がある特定の標準、認定、コンプライアンスをフィルター処理します。 例として、HIPAA、ISO 27001、SOC 2、PCI-DSS などが挙げられます。 |
| **一般的なリスク要因** | コンシューマーの人気、データ センターのロケールなど、一般的なリスク要因をフィルター処理します。 |
| **法的リスク要因** | すべての法的規制とポリシーに基づいてフィルター処理し、ユーザーのプライバシーをデータ保護します。 たとえば、DMCA、データ保持ポリシーなどです。 |
| **リスク スコア** | リスクの高いアプリのみを表示するなど、特定のリスク スコアでフィルター処理します。 |
| **セキュリティ リスク要因** | 保存時の暗号化、多要素認証など、特定のセキュリティ対策に基づいてフィルター処理します。 |

#### サポートされているクラウド アプリ カタログ カテゴリ

次の表は、クラウド アプリ カタログでサポートされているカテゴリの一覧です。

| カテゴリ | 説明 |
| --- | --- |
| **会計と財務** | 保険サービス、銀行、株式などの金融サービスを提供するクラウド アプリ。 |
| **広告** | 広告ツールと広告プラットフォームを提供するクラウド アプリ。 |
| **AI – MCP サーバー**。 | AI エージェントとシステム間の相互作用を調整するためのモデル コンテキスト プロトコル (MCP) を実装するパブリック クラウド サービス。 |
| **AI – モデル プロバイダー**。 | 基盤モデルまたは大規模な言語モデルへのアクセスを提供し、高度な AI アプリケーションとの統合を可能にするクラウドベースのプラットフォームまたは API。 |
| **ビジネス インテリジェンス** | 組織がデータ駆動型のビジネス上の意思決定を行い、データベースのレポートとダッシュボードを作成するのに役立つクラウド アプリ。 |
| **ビジネス管理** | エンタープライズ リソース 計画 (ERP) に基づいてビジネス管理ソリューションを提供するクラウド アプリ。 |
| **CRM** | 顧客関係管理ツールを提供するクラウド アプリは、組織が顧客とのより強力な関係を構築し、会話を促進し、収益を向上させるのに役立ちます。 |
| **クラウド コンピューティング プラットフォーム** | クラウド ストレージ、仮想コンピューティング、ネットワーク、分析などに使用されるクラウド コンピューティング プラットフォームを提供するクラウド アプリ。 |
| **クラウド ストレージ** | アップロード、ダウンロード、共有などのデータ ストレージを提供するクラウド アプリ。 |
| **コード管理** | 開発者がコード プロジェクトを作成、実行、保存、編集、共有できるようにするクラウド アプリ。 |
| **コラボレーション** | 複数のユーザーまたは組織が共有データと共有アクティビティを行うことができるクラウド アプリ。 |
| **コミュニケーション** | 通信サービスを含む通信サービスを提供するクラウド アプリ。 |
| **コンテンツ管理** | 組織がコンテンツを整理、検索、分析するのに役立つツールを提供するクラウド アプリ。 |
| **[コンテンツの共有]** | ユーザーが他のユーザーとコンテンツをアップロード、ダウンロード、パブリックに共有できるようにするクラウド アプリ。 |
| **カスタマー サポート** | 顧客の問題追跡、ヘルプデスク、および製品ユーザーのライブ チャット用のツールを提供するクラウド アプリ。 |
| **データ分析** | データを操作および変換するためのツールを提供し、その上に複雑なアルゴリズムとロジックを実行するクラウド アプリ。 |
| **開発ツール** | 個人が新しいアプリ、Web サイト、オンライン サービスを作成するのに役立つツールを提供するクラウド アプリ。 |
| **電子商取引** | 製品を購入または販売するための e コマース プラットフォームとツールを提供するクラウド アプリ。 |
| **教育** | 個人や組織の学習プロセスのトレーニング、テスト、サポート情報、知識チェック、管理などの教育ツールとプラットフォームを提供するクラウド アプリ。 |
| **フォーラム** | フォーラムやブログを提供し、知識の共有とコミュニティの維持に役立つクラウド アプリ。 |
| **正常** | フィットネス製品、医療保険、医師の予定スケジュール、検査サービスなどの医療サービスを提供するクラウド アプリ。 |
| **ホスティング サービス** | ホストしているサーバーや Web サイトなどのホスティング サービスを提供するクラウド アプリ。 |
| **人事管理** | 人事およびビジネス プロセス関連データの処理と管理に使用されるクラウド アプリ。 |
| **ジェネレーティブ AI** | ジェネレーティブ AI モデルを使用して、テキスト、画像、ビデオなどのデジタル メディア コンテンツを生成できるクラウド アプリ。 |
| **IT サービス** | ORGANIZATION IT の手順と操作を管理するために使用されるクラウド アプリ。 |
| **モノのインターネット** | インターネットに接続されたスマート物理デバイスのデータを収集および管理するために使用されるクラウド アプリ。 |
| **マーケティング** | 企業が製品マーケティング戦略と運用を管理するために使用するクラウド アプリ。 |
| **ニュースとエンターテイメント** | ニュースやエンターテイメント情報を提供するクラウド アプリ。 |
| **オンライン会議** | オンラインの音声およびビデオ会議に使用されるクラウド アプリ。 |
| **運用管理** | organizationの内部フローと手順のビジネス プラクティスを管理するために使用されるクラウド アプリ。 |
| **個人用インスタント メッセージング** | オンライン チャットを使用してビジネス以外のリアルタイム テキスト対応を提供するクラウド アプリ。 |
| **製品設計** | 製品のスケッチとプロトタイプ作成ツールを提供するクラウド アプリ。 |
| **生産性** | 情報とメディアの作成、生成、変更に使用されるクラウド アプリ。 |
| **プロジェクト管理** | プロジェクト計画、プロジェクト スケジューリング、プロジェクト リソース管理に使用されるクラウド アプリ。 |
| **プロパティ管理** | ビジネス物理リソースとインベントリの管理に使用されるクラウド アプリ。 |
| **売上** | ビジネス製品の販売ライフサイクルを追跡、最適化、合理化するために使用されるクラウド アプリ。 |
| **セキュリティ** | ネットワークまたはエンドポイント デバイス上の他のユーザーによる損害の特定、防止、停止、修復に使用されるクラウド アプリ。 |
| **ソーシャル ネットワーク** | 同様の関心を持つユーザーが情報、コメント、メッセージ、メディアを投稿して共有することで、相互に通信できるようにするクラウド アプリ。 |
| **サプライチェーンと物流** | サプライ チェーン操作を実行し、サプライヤー関係を管理するために使用されるクラウド アプリ。 |
| **交通機関と旅行** | 個人または出張、輸送に関する問い合わせや注文を作成、追跡、管理するために使用されるクラウド アプリ。 |
| **ベンダー管理システム** | 企業がスタッフや配置サービスを管理および調達できるクラウド アプリと、外部の契約または不測の労働。 |
| **ウェブ解析** | Web サイトへの訪問者の使用パターンと動作を分析するために使用されるクラウド アプリ。 このようなアプリを使用すると、より多くの訪問者を引き付け、Web サイトのエクスペリエンスを向上させるために、最適化して洞察を得ることができます。 |
| **Webmail** | Web ブラウザー経由で電子メールにアクセスするために使用されるクラウド アプリ。 |
| **Web サイトの監視** | Web サイトの訪問者、パフォーマンス、操作の追跡に使用されるクラウド アプリと、Web サイトが期待どおりに実行され、問題が処理および解決されているクラウド アプリ |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/saas-security-initiative"} -->
## Microsoft Defender XDRの SaaS セキュリティ イニシアチブ - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/saas-security-initiative
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender XDRのSaaSセキュリティイニシアティブにある12の指標を用いて、SaaSセキュリティ態勢管理(SSPM)の推奨事項を閲覧し優先順位付けできます。

この記事では、SaaSセキュリティイニシアチブを利用してMicrosoft Defender XDRにおけるSaaSセキュリティ推奨事項の閲覧と優先順位付けの方法を紹介します。 始める前に、前提 条件を満たしていることを確認してください。

### SaaS セキュリティ イニシアチブの概要

SaaSセキュリティイニシアティブは、SaaSセキュリティ態勢管理(SSPM)の主要なハブです。 ソフトウェア・アズ・ア・サービス(SaaS)のセキュリティベストプラクティスを管理するための中央の場を提供します。

このイニシアチブはベストプラクティスのヒントを12の指標にまとめています。 これらの指標を使って、セキュリティタスクをランク付けし、対応することができます。 SaaSのセキュリティ体制を改善するために、最も影響を与える指標に注目しましょう。

### SaaS セキュリティ イニシアチブの使用方法

SaaS セキュリティ イニシアチブの使用方法の概要については、次のビデオをご覧ください。

### 前提条件

これらの推奨事項を見る前に、以下の要件を満たしているか確認してください:

- 組織には Microsoft Defender for Cloud Apps のライセンスが必要です。
- 確認したいアプリはDefender for Cloud Appsに接続されている必要があります。 アプリの接続方法やどのコネクタがセキュリティのヒントを提供するかについては、「[Microsoft Defender for Cloud Appsで可視性とコントロールを得るためのConnect apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」をご覧ください。

### SaaS セキュリティ イニシアチブの推奨事項を表示する

SaaS セキュリティ イニシアチブの推奨事項を表示するには、次の手順に従います。

1. Defenderポータルで**「Exposure Management**」に行き、「**Initiatives**」を選択してください。
2. **[SaaS セキュリティ**] イニシアチブを選択し、[**イニシアティブ ページを開く**] を選択します。

表示されるページには、何百ものベスト プラクティスの推奨事項を分類する 12 のメトリックが一覧表示されます。

[Image: SaaS セキュリティ イニシアチブのホーム ページのスクリーンショット。]

まずは **イニシアチブスコアレベルに最も大きな影響** を与える指標から始めましょう。 このスコアは各項目の **重み** と **非準拠** 項目の割合を合計したものです。

進捗を追跡するには、セキュリティ体制の **目標スコア** を設定しましょう。 この目標を基準にして、時間をかけた成果を測りましょう。

例えば、SaaSアプリにおける特権アクセスのヒントを確認するには、「 **SaaSアプリにおける特権アクセスの安全に関する欠落しているベストプラクティス**」を選択してください。 次に、非 **準拠** 項目を選択して修正ステップを確認します。

### SaaS セキュリティ イニシアチブの関連リソース

以下のリソースを使って、イニシアチブの成果を理解し、それを発展させましょう:

- 各指標はリンクされたアプリコネクターを一覧にしています。 より多くのコネクターを有効にして、より広いカバレッジを得る。 特定のアプリのヒントを見るには、「 **セキュリティ推奨** 」タブに行き、そのアプリで絞り込みます。
- Microsoft セキュリティ露出管理イニシアティブの詳細については、「セキュリティ イニシアチブを[確認](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/scoped-deployment"} -->
## ユーザーとグループ別にDefender for Cloud Apps展開のスコープを設定する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/scoped-deployment
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: スコープ付き展開の包含と除外を構成して、Defender for Cloud Appsで監視するユーザーとグループを制御します。

Microsoft Defender for Cloud Appsを使用すると、デプロイのスコープを設定できます。 スコープを使用すると、アプリの監視または監視から除外する特定のユーザー グループを選択できます。

注:

スコープデプロイでは、スキャンされるファイル、OAuth アプリケーション、またはユーザー アカウントの数は減 **りません** 。 選択したユーザー グループに基づいて **ユーザー アクティビティ** の数が減るだけです。

注:

Microsoft Defender完全に統合された ID プラットフォームに移行するにつれて、一部のDefender for Cloud Apps データ パイプラインは分離されたままです。 スコープ付きデプロイでは、 [ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)とまだ統合されていない別のデータ パイプラインが使用されます。 ID インベントリで定義されている相関関係は、スコープ付きデプロイには影響しません。 影響を受ける機能の完全な一覧については、「 [ID インベントリ統合を有効にする」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/general-setup#enable-identity-inventory-integration)参照してください。

### ユーザー グループを含めるまたは除外する

organizationのすべてのユーザーにMicrosoft Defender for Cloud Appsを使用したくない場合があります。 スコープは、ライセンス制限のためにデプロイを制限する場合に特に便利です。 また、特定の国/地域のユーザーを監視しないことを要求するコンプライアンス規制のために、制限が必要になる場合もあります。 たとえば、スコープ付きデプロイを使用して、米国ベースの従業員のみを監視します。 または、ドイツに拠点を置くユーザーのアクティビティを表示しないようにすることもできます。

- デプロイのスコープを設定するには、まず[ユーザー グループ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups)をMicrosoft Defender for Cloud Appsにインポートする必要があります。 既定では、次のグループが表示されます。

    - **アプリケーション** ユーザー グループ - Microsoft 365 および Microsoft Entra アプリケーションによって実行されたアクティビティを表示するために使用できる組み込みのグループ。
    - **外部ユーザー** グループ - organization用に構成したマネージド ドメインのメンバーではないすべてのユーザー。
- インクルード ルールを設定すると、含まれているグループ内にないすべてのグループが自動的に除外されます。 例えば、米国オフィスグループのすべてのメンバーを含めるルールを設定した場合、米国オフィスグループに含まれていないグループは監視されません。
- 除外されたユーザー グループは、含まれているユーザー グループをオーバーライドします。 ユーザー グループ**に UK 従業員**を含め、**マーケティング**を除外した場合、Microsoft Defender for Cloud Appsは、英国の従業員グループのメンバーであっても**、英国**のマーケティング メンバーを監視しません。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **システム**] で、[ **スコープ付きデプロイとプライバシー**] を選択します。
2. 特定のグループを含めるか除外するようにデプロイのスコープを設定するには、[ユーザー グループ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups)をMicrosoft Defender for Cloud Appsにインポートします。
3. Microsoft Defender for Cloud Appsで監視する特定のグループを設定するには、[**含める**] タブで [**+ルールの追加]** を選択します。
4. [ **新しいインクルード ルールの作成** ] ダイアログで、次の手順を実行します。

    1. [ **Type rule name]\(ルール名の種類**\) に、ルールのわかりやすい名前を入力します。
        1. [**ユーザー グループの選択]** で、Microsoft Defender for Cloud Appsを使用して監視するすべてのグループを選択します。
    2. このルールを接続されているすべてのアプリに適用するか、特定のアプリにのみ適用するかを選択 **します**。 **[特定のアプリ**] を選択した場合、ルールは選択したアプリの監視にのみ影響します。 たとえば、**グループ UI チーム ユーザー**と **Box** を選択した場合、Defender for Cloud Appsは、UI チーム ユーザー グループ内のユーザーと他のすべてのアプリの Box アクティビティのみを監視し、Defender for Cloud Appsはすべてのユーザーのすべてのアクティビティを監視します。

    [Image: 新しいインクルード ルールを作成する方法を示すスクリーンショット。]
5. 監視から除外する特定のグループを設定するには、[ **除外** ] タブで [ **+ルールの追加]** を選択します。
6. [ **新しい除外ルールの作成** ] ダイアログで、次のパラメーターを設定します。

    1. [ **Type rule name]\(ルール名の種類**\) に、ルールのわかりやすい名前を入力します。
    2. **ユーザー グループの選択** で、Microsoft Defender for Cloud Apps が監視しないすべてのグループを選択します。

        1. このルールを接続されているすべてのアプリに適用するか、特定のアプリにのみ適用するかを選択 **します**。 **特定のアプリ** を選択した場合、Microsoft Defender for Cloud Apps は、選択したアプリについてのみ、選択したグループの監視を停止します。 グループ **UI チーム ユーザー**と **Active Directory** を選択した場合、Microsoft Defender for Cloud Appsは、UI チーム ユーザーによって実行される Active Directory アクティビティを除くすべてのユーザー アクティビティを監視します。

        [Image: 新しい除外ルールを作成する方法を示すスクリーンショット。]

### インクルードルールと除外ルールの結果の例

作成するインクルードルールと除外ルールは連携して、Microsoft Defender for Cloud Appsが実行する全体的な監視のスコープを設定します。 次に、作成できる含めるルールと除外ルールの例、およびこれらの含めるルールと除外ルールを適用した後に Microsoft Defender for Cloud Apps が最終的に監視する内容を示します。

次の規則を作成する場合:

- ユーザー グループ "ドイツのすべてのユーザー" を除外する
- ユーザー グループ "グローバル売上" の場合は Microsoft 365 アクティビティのみを含める
- ユーザー グループ "Sales Manager" の場合は Power BI アクティビティのみを含める
- Salesforce はMicrosoft Defender for Cloud Appsに接続されており、ルールは設定されていません

次のユーザー アクティビティが監視されます。

| ユーザー | グループ メンバーシップ | 監視されるアクティビティ |
| --- | --- | --- |
| アドリアーナ | ドイツのすべてのユーザーグローバル販売セールス マネージャー | なし |
| アラン | グローバル販売 | Microsoft 365 および Power BI を除くすべてのサブアプリ |
| コーネル | グローバル販売セールス マネージャー | Microsoft 365 とすべてのサブアプリ |
| レイモンド | セールス マネージャー | Power BI のみ |

注:

例のグループスコープは、他のアプリには影響しません。 この例では、Salesforce の場合、監視にはすべてのユーザー グループのすべてのアクティビティが含まれます。

### スコープ付きデプロイを確認する

スコープ付きデプロイを構成した後、**アクティビティ ログ**または **CloudAppEvents** テーブル内の新しいイベントをチェックします。

新しいイベントが表示されない場合、または除外されたアカウントのイベントが表示される場合、スコープ付きユーザー アカウントがアプリケーションのアカウント識別子と正しく関連付けられない可能性があります。 この問題は、あるアプリケーションがアカウント ID として UPN を使用し、別のアプリケーションが別のアカウント ID 形式または UPN 以外の値を使用している場合に発生する可能性があります。 このアカウント相関の問題を解決するために、アカウントID形式が他の接続アプリと異なるアプリに対して追加のスコープ付きデプロイメントグループを作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/session-policy-aad"} -->
## セッション ポリシーの作成 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad
- Service: defender-for-cloud-apps
- Article date: 2026-06-16
- Summary: 条件付きアクセス アプリ制御を使用してMicrosoft Defender for Cloud Apps セッション ポリシーを構成して、ユーザー セッション アクティビティを可視化し、ダウンロードをブロックする方法について説明します。

Microsoft Defender for Cloud Appsセッション ポリシーを使用すると、リアルタイムのセッション レベルの監視を使用して、クラウド アプリをきめ細かく可視化できます。 ユーザー セッションに設定したポリシーに応じて、セッション ポリシーを使用してさまざまなアクションを実行します。

アクセスを完全に許可またはブロックする [アクセス ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)とは対照的に、セッション ポリシーはセッションの監視中にアクセスを許可します。 条件付きアクセス アプリ制御をセッション ポリシーに追加して、特定のセッション アクティビティを制限します。

たとえば、ユーザーがアンマネージド デバイスから、または特定の場所からアプリにアクセスできるようにする場合があります。 ただし、これらのセッション中の機密性の高いファイルのダウンロードを制限したり、アプリを終了するときに特定のドキュメントをダウンロード、アップロード、またはコピーから保護することを要求することができます。

ホスト アプリ用に作成されたポリシーは、関連するリソース アプリには接続されません。 たとえば、Teams、Exchange、Gmail 用に作成したアクセス ポリシーは、SharePoint、OneDrive、または Google ドライブに接続されていません。 ホスト アプリに加えてリソース アプリのポリシーが必要な場合は、別のポリシーを作成します。

適用できるポリシーの数に制限はありません。

### 前提条件

開始する前に、次の前提条件があることを確認してください。

- スタンドアロン ライセンスとして、または別のライセンスの一部として、Defender for Cloud Apps ライセンス
- スタンドアロン ライセンスまたは別のライセンスの一部として、Microsoft Entra ID P1 のライセンス。
- Microsoft 以外の IdP を使用している場合は、ID プロバイダー (IdP) ソリューションで必要なライセンス。
- 条件付きアクセス アプリ制御にオンボードされている関連アプリ。 Microsoft Entra IDアプリは自動的にオンボードされますが、Microsoft IdP 以外のアプリは手動でオンボードする必要があります。

    Microsoft 以外の IdP を使用している場合は、Microsoft Defender for Cloud Appsで動作するように IdP も構成されていることを確認してください。 詳細については、以下を参照してください:

    - [条件付きアクセス アプリ制御用に Microsoft 以外の IdP カタログ アプリをオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp)
    - [条件付きアクセス アプリ制御用に Microsoft IdP 以外のカスタム アプリをオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)

セッション ポリシーを機能させるには、トラフィックを制御するためのアクセス許可を作成するMicrosoft Entra ID条件付きアクセス ポリシーも必要です。

#### サンプル: Defender for Cloud Appsで使用するMicrosoft Entra ID条件付きアクセス ポリシーを作成する

この手順では、Defender for Cloud Appsで使用する条件付きアクセス ポリシーを作成する方法の概要を示します。

1. 少なくとも[条件付きアクセス管理者](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. **Entra ID**&gt;**条件付きアクセス**&gt;**ポリシー**に移動します。
3. [ **新しいポリシー**] を選択します。
4. ポリシーに名前を付けてください。 組織は、ポリシーの名前に意味のある標準を作成することをお勧めします。
5. [ **割り当て]** で、[ **ユーザーまたはワークロード ID] を選択します**。
    1. [**含める**] で、[**すべてのユーザー**] を選択します
    2. **除外** で、**ユーザーとグループ** を選択し、組織の緊急アクセス アカウントまたはブレークグラス アカウントを選択します。
6. [ **ターゲット リソース**&gt;**リソース (旧称クラウド アプリ) で**、次のオプションを選択します。
    1. [ **含める**] で、[リソースの選択] を **選択します**。
    2. ポリシーに含めるクライアント アプリを選択します。
7. [ **条件]** で、ポリシーに含める条件を選択します。
8. [ **アクセス制御**&gt;**Session**] で、[ **条件付きアクセス アプリ制御を使用**する] を選択し、[選択] を **選択します**。
9. 設定を確認し、[ **ポリシーの有効化] を** **[レポートのみ**] に設定します。
10. [ **作成** ] を選択して作成し、ポリシーを有効にします。

[ポリシーへの影響またはレポート専用モード](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-report-only#reviewing-results)を使用して設定を確認したら、[**ポリシーを有効にする]** トグルを **[レポートのみ**] から **[オン]** に移動します。

詳細については、「[条件付きアクセス ポリシー」および「条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/overview)[の構築」](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-policies)を参照してください。

注:

Microsoft Defender for Cloud Appsは、条件付きアクセスアプリコントロール(Conditional Access App Control)を通じたユーザーのサインインに**Microsoft Defender for Cloud Apps - Session Control**というエンタープライズアプリケーションを使用しています。 セッション制御を備えたソフトウェア・アズ・ア・サービス(SaaS)アプリケーションを保護するために、このアプリケーションへのアクセスを許可してください。

Microsoft Entra 条件付きアクセスの**Grant**でアクセス**ブロック**を選択し、このアプリケーションを対象とするポリシーにより、セッションコントロールを通じて保護されたアプリケーションへのアクセスが制限されています。 すべてのまたは選択されたアプリケーションをブロックするポリシーについては、意図的でなければ **Targetリソース** のセッション制御アプリケーションを除外してください。

```powershell
# Connect with the appropriate scopes to create service principal
Connect-MgGraph -Scopes "Application.ReadWrite.All"

# Create service principal for the service **Microsoft Defender for Cloud Apps - Session Controls**
New-MgServicePrincipal -AppId 8a0c2593-9cbc-4f86-a247-beb7aab00d83
```

**Microsoft Defender for Cloud Apps - Session Control**アプリケーションを位置情報型条件付きアクセスポリシーに組み込み、ポリシーが正しく動作するようにしましょう。

### Defender for Cloud Apps セッション ポリシーを作成する

この手順では、Defender for Cloud Appsで新しいセッション ポリシーを作成する方法について説明します。

1. Defender ポータルで、[**Cloud Apps &gt; ポリシー] &gt; [ポリシー管理] &gt; [条件付きアクセス**] タブを選択します。
2. **ポリシーの作成**&gt;**セッション ポリシー** を選択します。 例:

    [Image: [条件付きアクセス ポリシーの作成] ページのスクリーンショット。]
3. [ **セッション ポリシーの作成** ] ページで、[ **ポリシー** テンプレート] ドロップダウンからテンプレートを選択するか、すべての詳細を手動で入力します。
4. ポリシーの次の基本情報を入力します。 テンプレートを使用している場合は、コンテンツの多くが既に入力されています。

    | 名前 | 説明 |
    | --- | --- |
    | **[ポリシー名]** | *Box for Marketing Users の機密ドキュメントのダウンロードをブロック*するなど、ポリシーのわかりやすい名前 |
    | **ポリシーの重要度** | ポリシーに適用する重大度を選択します。 |
    | **[カテゴリ]** | 適用するカテゴリを選択します。 |
    | **説明** | チームがその目的を理解するのに役立つ、ポリシーの省略可能でわかりやすい説明を入力します。 |
    | **セッション 制御の種類** | 以下のいずれかのオプションを選択します。  - **監視のみ**。 ユーザー アクティビティのみを監視し、選択したアプリの *モニターのみの* ポリシーを作成します。  - **アクティビティをブロックします**。 [ **アクティビティの種類** ] フィルターで定義されている特定のアクティビティをブロックします。 選択したアプリのすべてのアクティビティが監視され、アクティビティ ログに報告されます。  - **ファイルのダウンロード (検査あり) を制御**します。 ファイルのダウンロードを監視し、ダウンロードのブロックや保護などの他のアクションと組み合わせることができます。  - **ファイルのアップロード (検査あり) を制御**します。 ファイルのアップロードを監視し、アップロードのブロックや保護などの他のアクションと組み合わせることができます。  詳細については、「 セッション ポリシーでサポートされるアクティビティ」を参照してください。 |
5. **[次のすべてのアクティビティに一致するアクティビティ**] 領域で、ポリシーに適用する追加のアクティビティ フィルターを選択します。 フィルターには、次のオプションが含まれます。

    | 名前 | 説明 |
    | --- | --- |
    | **アクティビティの種類** | 次のように、適用するアクティビティの種類を選択します。 -印刷 - 切り取り、コピー、貼り付けなどのクリップボードアクション - サポートされているアプリのアイテムの送信、共有、共有解除、または編集。 たとえば、条件で *アイテムの送信* アクティビティを使用して、Teams チャットや Slack チャネルで情報を送信しようとしているユーザーをキャッチし、パスワードやその他の資格情報などの機密情報が含まれている場合はメッセージをブロックします。 |
    | **アプリ** | ポリシーに含める特定のアプリのフィルター。 最初に、**自動Azure AD オンボード**を使用するか、Microsoft Entra ID アプリに使用するか、Microsoft IdP 以外のアプリの**場合は手動オンボードを**使用するかを選択して、アプリを選択します。 次に、フィルターに含めるアプリを一覧から選択します。 Microsoft 以外の IdP アプリが一覧に表示されない場合は、完全にオンボードされていることを確認してください。 詳細については、以下を参照してください:  - [条件付きアクセス アプリ制御用に Microsoft IdP 以外のカタログ アプリをオンボード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp)する。 - [条件付きアクセス アプリ制御用に Microsoft IdP 以外のカスタム アプリをオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)**アプリ** フィルターを使用しない場合、ポリシーは、 ページで &gt; としてマークされているすべてのアプリケーションに適用されます。 **注**: オンボードされているアプリと、手動オンボードが必要なアプリの間に重複が発生する場合があります。 アプリ間でフィルターが競合する場合は、手動でオンボードされたアプリが優先されます。 |
    | **デバイス** | 特定のデバイス管理方法やデバイスの種類 (PC、モバイル、タブレットなど) の場合など、デバイス タグをフィルター処理します。 |
    | **IP アドレス** | IP アドレスごとにフィルター処理するか、以前に割り当てられた IP アドレス タグを使用します。 |
    | **Location** | 地域で絞り込む。 明確に定義された場所がない場合、危険なアクティビティが特定される可能性があります。 |
    | **登録された ISP** | 特定の ISP からのアクティビティをフィルター処理します。 |
    | **ユーザー** | 特定のユーザーまたはユーザーのグループをフィルター処理します。 |
    | **[ユーザ エージェント文字列]** | 特定のユーザー エージェント文字列をフィルター処理します。 |
    | **ユーザー エージェント タグ** | 古いブラウザーやオペレーティング システムなど、ユーザー エージェント タグをフィルター処理します。 |

    例:

    [Image: セッション ポリシー用に構成されたアクティビティ フィルター オプションを含む、次のすべてのセクションに一致するアクティビティのスクリーンショット。]

    [ **結果の編集とプレビュー]** を選択して、現在の選択内容で返されるアクティビティの種類のプレビューを取得します。
6. 特定のセッション コントロールの種類で使用できる追加オプションを構成します。

    たとえば、[ **アクティビティのブロック**] を選択した場合は、[ **コンテンツ検査を使用して** アクティビティ コンテンツを検査する] を選択し、必要に応じて設定を構成します。 この場合、社会保障番号など、特定の式を含むテキストを調べることができます。
7. [ファイルの**ダウンロードの制御 (検査あり)]** または [**ファイルのアップロードの制御 (検査あり)]** を選択した場合は、**次のすべての設定に一致するFilesを**構成します。

    1. 次のいずれかのファイル フィルターを構成します。

        | 名前 | 説明 |
        | --- | --- |
        | **機密ラベル** | Microsoft Purview も使用していて、データがその秘密度ラベルで保護されている場合は、[Microsoft Purview Information Protection](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration) の秘密度ラベルでフィルター処理します。 |
        | **ファイル名** | 特定のファイルをフィルター処理します。 |
        | **Extension** | たとえば、すべての .xls ファイルのダウンロードをブロックするなど、特定のファイルの種類をフィルター処理します。 |
        | **ファイルのサイズ (MB)** | 大きいファイルや小さいファイルなど、特定のファイル サイズをフィルター処理します。 |
    2. **適用先** セクション内 (プレビュー):

        - データ分類サービスやマルウェアなど、使用する検査方法を選択します。 詳細については、「 [Microsoft Data Classification Services の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)」を参照してください。
        - 指紋やトレーニング可能な分類子などの要素に基づくシナリオなど、ポリシーのより詳細なオプションを構成します。
8. [ **アクション]** 領域で、次のいずれかのオプションを選択します。

    | 名前 | 説明 |
    | --- | --- |
    | **監査** | すべてのアクティビティを監視します。 設定したポリシー フィルターに従ってダウンロードを明示的に許可する場合に選択します。 |
    | **ブロック** | ファイルのダウンロードをブロックし、すべてのアクティビティを監視します。 設定したポリシー フィルターに従ってダウンロードを明示的にブロックする場合に選択します。 ブロック ポリシーを使用すると、メールでユーザーに通知したり、ブロック メッセージをカスタマイズしたりすることもできます。 |
    | **保護** | ダウンロードに秘密度ラベルを適用し、すべてのアクティビティを監視します。 [ファイルのダウンロードを制御する **(検査あり)]** を選択した場合にのみ使用できます。Microsoft Purview Information Protectionを使用する場合は、一致するファイルに秘密度ラベルを適用したり、ファイルをダウンロードするユーザーにカスタム アクセス許可を適用したり、特定のファイルのダウンロードをブロックしたりすることもできます。 Microsoft Entra ID条件付きアクセス ポリシーがある場合は、ステップアップ認証 (プレビュー) を要求するように選択することもできます。 |

    必要に応じて、ポリシーに必要に応じて [ **データをスキャンできない場合でも常に選択したアクションを適用** する] オプションを選択します。
9. [アラート] 領域 **で** 、必要に応じて次のいずれかのアクションを構成します。

    - **ポリシーの重大度を持つ一致するイベントごとにアラートを作成する**
    - **電子メールとしてアラートを送信する**
    - **ポリシーごとの 1 日あたりのアラートの制限**
    - **Power Automate にアラートを送信する**
10. 完了したら、[ **作成**] を選択します。

### ポリシーをテストする

セッション ポリシーを作成したら、ポリシーで構成されている各アプリに対して再認証し、ポリシーで構成したシナリオをテストしてテストします。

以下のことをお勧めします。

- アプリに再認証する前に、既存のすべてのセッションからサインアウトします。
- マネージド デバイスとアンマネージド デバイスの両方からモバイル アプリとデスクトップ アプリにサインインして、アクティビティがアクティビティ ログに完全にキャプチャされるようにします。

ポリシーに一致するユーザーでサインインしてください。

**アプリでポリシーをテストするには**:

- ブラウザーにロック  アイコンが表示されるかどうかを確認するか、Microsoft Edge 以外のブラウザーで作業している場合は、アプリの URL に `.mcas` サフィックスが含まれていることをチェックします。 詳細については、「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。
- ユーザーの作業プロセスの一部であるアプリ内のすべてのページにアクセスし、ページが正しくレンダリングされることを確認します。
- ファイルのダウンロードやアップロードなどの一般的なアクションを実行することで、アプリの動作と機能が悪影響を受けないことを確認します。
- Microsoft以外のカスタム IdP アプリを使用している場合は、「アプリのドメインの追加」に一覧表示されている各[ドメインを確認します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#add-domains-for-your-app)。

エラーや問題が発生した場合は、管理ツール バーを使用して、 `.har` ファイルや記録されたセッションなどのリソースを収集して、サポート チケットを提出します。

**Microsoft Defender XDRの更新プログラムをチェックするには**:

1. [Microsoft Defender ポータル](https://security.microsoft.com)の **[Cloud Apps] で**、[**ポリシー]** に移動し、[**ポリシー管理**] を選択します。
2. 作成したポリシーを選択して、ポリシー レポートを表示します。 セッション ポリシーの一致がすぐに表示されます。

ポリシー レポートには、セッション制御のためにMicrosoft Defender for Cloud Appsにリダイレクトされたサインインと、監視対象のセッションからダウンロードまたはブロックされたファイルなどのその他のアクションが表示されます。

### ユーザー通知設定をオフにする

既定では、セッションの監視時にユーザーに通知されます。 ユーザーに通知されない場合、または通知メッセージをカスタマイズする場合は、通知設定を構成します。

Microsoft Defender XDRで、[**設定] &gt; [クラウド アプリ] &gt; [条件付きアクセス アプリ制御] &gt; [ユーザーの監視**] を選択します。

[ **ユーザー監視** ] ページで、次のいずれかの通知設定を選択します。

- [ **アクティビティが監視されていることをユーザーに通知** する] オプションを完全にオフにする
- 選択したままにして、既定のメッセージを使用するか、メッセージをカスタマイズするかを選択します。

[ **プレビュー** ] リンクを選択して、構成されたメッセージの例を新しいブラウザー タブに表示します。

#### クラウド検出ログをエクスポートする

条件付きアクセス アプリ制御は、それを介してルーティングされるすべてのユーザー セッションのトラフィック ログを記録します。 トラフィック ログには、アクセスした時間、IP、ユーザー エージェント、URL、アップロードおよびダウンロードされたバイト数が含まれます。 これらのログが分析され、継続的なレポート **(条件付きアクセス アプリ制御Defender for Cloud Apps**) がクラウド検出ダッシュボードのクラウド検出レポートの一覧に追加されます。

クラウド検出ダッシュボードからクラウド検出ログをエクスポートするには:

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御**] を選択します。
2. 表の上にある [エクスポート] ボタンを選択します。 例:

    [Image: クラウド検出ダッシュボードからアプリ制御の条件付きアクセス のトラフィック ログをダウンロードするためのエクスポート ボタンを示すスクリーンショット。]
3. レポートの範囲を選択し、[エクスポート] を選択 **します**。 レポートのエクスポートには時間がかかる場合があります。
4. レポートの準備ができたらエクスポートしたログをダウンロードするには、Microsoft Defender ポータルで **[レポート**] -&gt;**[クラウド アプリ**] に移動し、[**エクスポートされたレポート]** に移動します。
5. テーブルで、 **条件付きアクセス アプリ制御のトラフィック ログ** の一覧から関連するレポートを選択し、[ **ダウンロード**] を選択します。 例:

    [Image: ツール バーの [ダウンロード] ボタンのスクリーンショット。]

### セッション ポリシーでサポートされているアクティビティ

Defender for Cloud Appsセッション ポリシーでは、監視のみ、すべてのダウンロードのブロック、ステップアップ認証の要求、特定のアクティビティのブロック、ダウンロード時のファイルの保護、機密ファイルのアップロードの保護、アップロードまたはダウンロード時のマルウェアのブロック、機密性の高いファイルの保護に関するユーザーの教育などのアクティビティがサポートされます。

#### 監視のみ

**[モニターのみ**] セッション コントロールの種類では、*ログイン* アクティビティのみが監視されます。

他のアクティビティを監視するには、[ **アクティビティのブロック**]、[ **ファイルのダウンロードの制御 (検査あり)]**、または [ファイルの **アップロードの制御 (検査あり)]** をセッション制御の種類として選択し、[ **監査**] アクションを使用します。

ダウンロードとアップロード以外のアクティビティを監視するには、モニター ポリシーに アクティビティ ポリシーごとに 少なくとも 1 つのブロックが必要です。

#### すべてのダウンロードをブロックする

**コントロール ファイルのダウンロード (検査あり)** がセッション制御の種類として設定され、[**ブロック]** がアクションとして設定されている場合、条件付きアクセス アプリ制御では、ユーザーがポリシー ファイル フィルターに従ってファイルをダウンロードできなくなります。

ユーザーがダウンロードを開始すると、ユーザーの **ダウンロード制限付** きメッセージが表示され、ダウンロードしたファイルがテキスト ファイルに置き換えられます。 必要に応じて、組織向けにテキスト ファイルのユーザーへのメッセージを設定します。

#### ステップアップ認証が必要

[ **ステップアップ認証を要求する]**アクション は、 セッション制御の種類 が **[アクティビティのブロック]**、[ **ファイルのダウンロードの制御 (検査あり)]**、または [ **ファイルのアップロードの制御 (検査あり)]** に設定されている場合に使用できます。

このアクションを選択すると、Defender for Cloud Appsは、選択したアクティビティが発生するたびに、ポリシーの再評価のために条件付きアクセスをMicrosoft Entraにセッションをリダイレクトします。

このオプションを使用して、Microsoft Entra IDで構成された認証コンテキストに基づいて、セッション中に多要素認証やデバイス コンプライアンスなどの要求をチェックします。

### 特定のアクティビティをブロックする

**[アクティビティのブロック]** がセッション コントロールの種類として設定されている場合は、特定のアプリでブロックする特定のアクティビティを選択します。

- 構成されたアプリのすべてのアクティビティが監視され、 **アクティビティ ログ &gt; クラウド アプリ**で報告されます。
- 特定のアクティビティをブロックするには、[**ブロック**] アクションをさらに選択し、ブロックするアクティビティを選択します。
- 特定のアクティビティに対してアラートを生成するには、[**監査**] アクションを選択し、アラート設定を構成します。

たとえば、次のアクティビティをブロックできます。

- **Teams メッセージを送信しました**。 ユーザーがMicrosoft Teamsからメッセージを送信できないようにするか、特定のコンテンツを含む Teams メッセージをブロックします。
- [**印刷**] を選択します。 すべての印刷アクションをブロックします。
- **コピー**します。 クリップボードへのすべてのコピーアクションをブロックするか、特定のコンテンツについてのみコピーをブロックします。

### ダウンロード時にファイルを保護する

**アクティビティをブロック**セッション制御タイプを選択すると、**アクティビティの種類**フィルターを使用して定義した特定のアクティビティをブロックできます。

構成されたアプリのすべてのアクティビティが監視され、 **アクティビティ ログ &gt; クラウド アプリ**で報告されます。

- [**ブロック**] アクションを選択して特定のアクティビティをブロックするか、[**監査**] アクションを選択し、特定のアクティビティに対してアラートを生成するアラート設定を定義します。
- [**保護**] アクションを選択して、ポリシーのファイル フィルターに従って機密ラベル付けやその他の保護を使用してファイルを保護します。

    秘密度ラベルは Microsoft Purview で構成され、Defender for Cloud Apps セッション ポリシーのオプションとして表示されるように暗号化を適用するように構成する必要があります。

    セッション ポリシーを特定のラベルで構成し、ユーザーがポリシーの条件を満たすファイルをダウンロードすると、ラベルとそれに対応する保護とアクセス許可がファイルに適用されます。

    ダウンロードしたファイルが保護されている間、元のファイルはクラウド アプリにそのまま残ります。 ダウンロードしたファイルにアクセスしようとするユーザーは、適用される保護によって決定されるアクセス許可要件を満たす必要があります。

Defender for Cloud Appsでは、現在、次のファイルの種類[にMicrosoft Purview Information Protectionからの秘密度ラベル](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)の適用がサポートされています。

- **Word**: docm、docx、dotm、dotx
- **Excel**: xlam、xlsm、xlsx、xltx
- **PowerPoint**: potm、potx、ppsx、ppsm、pptm、pptx
- **PDF**

注:

PDF ファイルには、統合ラベルでラベルを付ける必要があります。

[ **保護** ] オプションでは、セッション ポリシー内の既存のラベルを使用したファイルの上書きはサポートされていません。

#### 機密ファイルのアップロードを保護する

ポリシーのファイル フィルターに従ってユーザーがファイルをアップロードできないようにするには、[ファイルのアップロードの制御 **(検査あり)]**セッションコントロールの種類を選択します。

アップロードするファイルに機密データがあり、適切なラベルがない場合、ファイルのアップロードはブロックされます。

たとえば、ファイルのコンテンツをスキャンして、社会保障番号などの機密性の高いコンテンツの一致が含まれているかどうかを判断するポリシーを作成します。 機密性の高いコンテンツが含まれており、Microsoft Purview Information Protection *Confidential* ラベルでラベル付けされていない場合、ファイルのアップロードはブロックされます。

ヒント

ファイルがブロックされたときにユーザーにカスタム メッセージを構成し、ファイルをアップロードするためにファイルにラベルを付ける方法を指示し、クラウド アプリに格納されているファイルがポリシーに準拠していることを確認するのに役立ちます。

詳細については、「 機密ファイルを保護するためのユーザーの教育」を参照してください。

#### アップロードまたはダウンロード時にマルウェアをブロックする

ユーザーがマルウェアを含むファイルをアップロードまたはダウンロードできないようにするには、[コントロール **ファイルのアップロード (検査あり)]** または [**コントロール ファイルのダウンロード (検査あり)]** を選択し、**検査方法**として [マルウェア検出] を選択します。 Filesは、Microsoft 脅威インテリジェンス エンジンを使用してマルウェアをスキャンします。

潜在的なマルウェアが検出された項目をフィルター処理して、 **クラウド アプリ &gt; アクティビティ ログ** に潜在的 **なマルウェア** としてフラグが設定されたファイルを表示します。 詳細については、「 [アクティビティ フィルターとクエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries)」を参照してください。

#### 機密性の高いファイルを保護するためにユーザーを教育する

ユーザーがポリシーに違反している場合は、そのユーザーを教育し、組織の要件に準拠する方法を学べるようにすることをお勧めします。

すべての企業に固有のニーズとポリシーがあるため、Defender for Cloud Appsでは、ポリシーのフィルターと、違反が検出されたときにユーザーに表示されるメッセージをカスタマイズできます。

ファイルに適切なラベルを付ける方法や、ファイルが正常にアップロードされるようにアンマネージド デバイスを登録する方法など、ユーザーに特定のガイダンスを提供します。

たとえば、ユーザーが秘密度ラベルのないファイルをアップロードする場合は、表示するメッセージを構成し、ファイルに機密性の高いコンテンツが含まれており、適切なラベルが必要であることを説明します。 同様に、ユーザーがアンマネージド デバイスからドキュメントをアップロードしようとすると、そのデバイスを登録する方法に関する手順や、デバイスを登録する必要がある理由の詳細を示すメッセージが表示されるように構成します。

### セッション ポリシーのアクセス制御

クラウド アプリのセッション制御を使用してセッション内アクティビティを制御することを選択する多くの組織では、アクセス制御を適用して、同じ組み込みのモバイル クライアント アプリとデスクトップ クライアント アプリのセットをブロックすることで、アプリの包括的なセキュリティを提供します。

[クライアント アプリ] フィルターを [モバイルとデスクトップ] に設定して、アクセス ポリシーを使用して組み込みの**モバイル およびデスクトップ** **クライアント アプリ**へのアクセスをブロックします。 一部の組み込みクライアント アプリは個別に認識できますが、アプリスイートの一部であるアプリは最上位のアプリとしてのみ識別できます。 たとえば、SharePoint Online などのアプリは、Microsoft 365 アプリに適用されるアクセス ポリシーを作成することによってのみ認識できます。

注:

**クライアント アプリ** フィルターが**モバイルとデスクトップ**に特に設定されていない限り、結果のアクセス ポリシーはブラウザー セッションにのみ適用されます。 これは、ユーザー セッションを誤ってプロキシすることを防ぐことを目的としています。

ほとんどの主要なブラウザーではクライアント証明書チェックの実行がサポートされていますが、一部のモバイル およびデスクトップ アプリでは、このチェックをサポートしていない組み込みのブラウザーが使用されます。 そのため、このフィルターを使用すると、これらのアプリの認証に影響を与える可能性があります。

### ポリシー間の競合

2 つのセッション ポリシー間で競合が発生すると、制限の厳しいポリシーが優先されます。

例:

- ユーザー セッションが、ダウンロードがブロックされている両方のポリシーと一致する場合
- ファイルがダウンロード時にラベル付けされるか、ダウンロードが監査されるポリシー。
- より制限の厳しいポリシーに準拠するため、ファイルのダウンロード オプションはブロックされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/set-up-cloud-discovery"} -->
## クラウド アプリ検出の概要 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery
- Service: defender-for-cloud-apps
- Article date: 2023-12-20
- Summary: この記事では、クラウド アプリ検出Microsoft Defender for Cloud Appsサポートについて説明します。

クラウド検出では、31,000 を超えるクラウド アプリのMicrosoft Defender for Cloud Apps カタログに対してトラフィック ログが分析されます。 アプリは、クラウドの使用、シャドウ IT、シャドウ IT がorganizationに与えるリスクを継続的に可視化するために、90 を超えるリスク要因に基づいてランク付けされ、スコア付けされます。

ヒント

既定では、Defender for Cloud Appsはカタログに含まれていないアプリを検出できません。

現在カタログに含まれていないアプリのDefender for Cloud Appsデータを表示するには、[ロードマップをチェック](https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=Microsoft%20Defender%20for%20Cloud%20Apps)するか、[カスタム アプリを作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-custom-apps)することをお勧めします。

### スナップショットと継続的なリスク評価レポート

次の種類のレポートを生成できます。

- **スナップショット レポート** - ファイアウォールとプロキシから手動でアップロードするトラフィック ログに対するセットのアドホックな可視性を提供します。
- **継続的レポート** - Defender for Cloud Appsを使用してネットワークから転送されたすべてのログを分析します。 これらはすべてのデータの可視性を向上させ、機械学習異常検出エンジンまたは定義したカスタム ポリシーを使用して、異常な使用を自動的に識別します。 これらのレポートは、次の方法で接続して作成できます。

    - [**Microsoft Defender for Endpoint統合**](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration): Defender for Cloud Appsは Defender for Endpoint とネイティブに統合され、クラウド検出のロールアウトを簡素化し、企業ネットワークを超えてクラウド検出機能を拡張し、マシンベースの調査を可能にします。
    - [**ログ コレクター**](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker): ログ コレクターを使用すると、ネットワークからのログのアップロードを簡単に自動化できます。 ログ コレクターはネットワーク上で実行され、Syslog または FTP を使用してログを受信します。
    - **Secure Web Gateway (SWG)**: Defender for Cloud Appsと次のいずれかの SWG の両方で作業する場合は、製品を統合してセキュリティ クラウド検出エクスペリエンスを強化できます。 Defender for Cloud Appsと SWG を組み合わせることで、クラウド検出のシームレスなデプロイ、承認されていないアプリの自動ブロック、SWG のポータルでのリスク評価を直接行うことができます。
        - [Zscaler の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration)
        - [iboss の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/iboss-integration)
        - [Corrata の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/corrata-integration)
        - [Menlo セキュリティの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/menlo-integration)
- **[クラウド検出 API](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-discovery)** – Defender for Cloud Apps クラウド検出 API を使用して、トラフィック ログのアップロードを自動化し、クラウド検出レポートとリスク評価を自動化します。 また、API を使用して、[ブロック スクリプトを生成し](https://learn.microsoft.com/ja-jp/defender-cloud-apps/api-discovery-script)、アプリ コントロールをネットワーク アプライアンスに直接合理化することもできます。

### ログ プロセス フロー: 生データからリスク評価まで

リスク評価を生成するプロセスは、次の手順で構成されます。 このプロセスには、処理されるデータの量に応じて数分から数時間かかります。

- **アップロード** – ネットワークからの Web トラフィック ログがポータルにアップロードされます。
- **解析** – Defender for Cloud Appsは、各データ ソースの専用パーサーを使用して、トラフィック ログからトラフィック データを解析して抽出します。
- **分析** – トラフィック データはクラウド アプリ カタログに対して分析され、31,000 を超えるクラウド アプリを特定し、リスク スコアを評価します。 アクティブなユーザーと IP アドレスも分析の一部として識別されます。
- **レポートの生成** - ログ ファイルから抽出されたデータのリスク評価レポートが生成されます。

注:

検出データは、1 日に 4 回分析され、更新されます。

### サポートされているファイアウォールとプロキシ

- Barracuda - Web App Firewall (W3C)
- ブルー コート プロキシ SG - アクセス ログ (W3C)
- Check Point
- FirePOWER を使用した Cisco ASA
- Cisco ASA ファイアウォール (Cisco ASA ファイアウォールの場合は、情報レベルを 6 に設定する必要があります)
- Cisco Cloud Web セキュリティ
- Cisco FWSM
- Cisco IronPort WSA
- Cisco Meraki - URL ログ
- Clavister NGFW (Syslog)
- ContentKeeper
- Corrata
- デジタルアート i-FILTER
- Forcepoint
- Fortinet FortiGate
- iboss Secure Cloud Gateway
- Juniper SRX
- Juniper SSG
- McAfee Secure Web Gateway
- Menlo Security (CEF)
- Microsoft Forefront Threat Management Gateway (W3C)
- Open Systems セキュアWebゲートウェイ
- Palo Alto シリーズ ファイアウォール
- Sonicwall (旧 Dell)
- Sophos Cyberoam
- Sophos SG
- Sophos XG
- イカ (共通)
- Squid (ネイティブ)
- Stormshield
- Wandera
- WatchGuard
- Websense - Web セキュリティ ソリューション - インターネット アクティビティ ログ (CEF)
- Websense - Web セキュリティ ソリューション - 調査詳細レポート (CSV)
- Zscaler

注:

クラウド検出では、IPv4 アドレスと IPv6 アドレスの両方がサポートされます。

ログがサポートされていない場合、または、サポートされているいずれかのデータ ソースから新しくリリースされたログ形式を使用していて、アップロードが失敗している場合は、**データ ソース**として **[その他**] を選択し、アップロードしようとしているアプライアンスとログを指定します。 ログは、Defender for Cloud Apps クラウド アナリスト チームによって確認され、ログの種類のサポートが追加された場合に通知されます。 または、自分の形式に一致するカスタム パーサーを定義することもできます。 詳細については、「 [カスタム ログ パーサーを使用する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/custom-log-parser)」を参照してください。

注:

次のサポートされているアプライアンスの一覧は、新しくリリースされたログ形式では機能しない可能性があります。 新しくリリースされた形式を使用していて、アップロードが失敗している場合は、 [カスタム ログ パーサーを使用](https://learn.microsoft.com/ja-jp/defender-cloud-apps/custom-log-parser) し、必要に応じてサポート ケースを開きます。 サポート ケースを開く場合は、ケースに関連するファイアウォールドキュメントを必ず提供してください。

データ属性 (ベンダーのドキュメントに従います):

| データ ソース | ターゲット アプリ URL | ターゲット アプリ IP | Username | 接続元 IP | トラフィックの合計 | アップロードされたバイト数 |
| --- | --- | --- | --- | --- | --- | --- |
| バラクーダ | **○** | **○** | **○** | **○** | いいえ | いいえ |
| ブルーコート | **○** | いいえ | **○** | **○** | **○** | **○** |
| Check Point | いいえ | **○** | いいえ | **○** | いいえ | いいえ |
| Cisco ASA (Syslog) | いいえ | **○** | いいえ | **○** | **○** | いいえ |
| FirePOWER を使用した Cisco ASA | **○** | **○** | **○** | **○** | **○** | **○** |
| Cisco Cloud Web セキュリティ | **○** | **○** | **○** | **○** | **○** | **○** |
| Cisco FWSM | いいえ | **○** | いいえ | **○** | **○** | いいえ |
| Cisco Ironport WSA | **○** | **○** | **○** | **○** | **○** | **○** |
| Cisco Meraki | **○** | **○** | いいえ | **○** | いいえ | いいえ |
| Clavister NGFW (Syslog) | **○** | **○** | **○** | **○** | **○** | **○** |
| ContentKeeper | **○** | **○** | **○** | **○** | **○** | **○** |
| Corrata | **○** | **○** | **○** | **○** | **○** | **○** |
| デジタルアート i-FILTER | **○** | **○** | **○** | **○** | **○** | **○** |
| ForcePoint LEEF | **○** | **○** | **○** | **○** | **○** | **○** |
| ForcePoint Web セキュリティ クラウド\* | **○** | **○** | **○** | **○** | **○** | **○** |
| Fortinet FortiGate | いいえ | **○** | **○** | **○** | **○** | **○** |
| FortiOS | **○** | **○** | いいえ | **○** | **○** | **○** |
| iboss | **○** | **○** | **○** | **○** | **○** | **○** |
| Juniper SRX | いいえ | **○** | いいえ | **○** | **○** | **○** |
| Juniper SSG | いいえ | **○** | **○** | **○** | **○** | **○** |
| McAfee SWG | **○** | いいえ | いいえ | **○** | **○** | **○** |
| Menlo Security (CEF) | **○** | **○** | **○** | **○** | **○** | **○** |
| MS TMG | **○** | いいえ | **○** | **○** | **○** | **○** |
| Open Systems セキュアWebゲートウェイ | **○** | **○** | **○** | **○** | **○** | **○** |
| Palo Alto Networks | いいえ | **○** | **○** | **○** | **○** | **○** |
| SonicWall (旧 Dell) | **○** | **○** | いいえ | **○** | **○** | **○** |
| Sophos | **○** | **○** | **○** | **○** | **○** | いいえ |
| イカ (共通) | **○** | いいえ | **○** | **○** | **○** | いいえ |
| Squid (ネイティブ) | **○** | いいえ | **○** | **○** | いいえ | いいえ |
| Stormshield | いいえ | **○** | **○** | **○** | **○** | **○** |
| Wandera | **○** | **○** | **○** | **○** | **○** | **○** |
| WatchGuard | **○** | **○** | **○** | **○** | **○** | **○** |
| Websense - インターネット アクティビティ ログ (CEF) | **○** | **○** | **○** | **○** | **○** | **○** |
| Websense - 調査詳細レポート (CSV) | **○** | **○** | **○** | **○** | **○** | **○** |
| Zscaler | **○** | **○** | **○** | **○** | **○** | **○** |

\* ForcePoint Web Security Cloud のバージョン 8.5 以降はサポートされていません
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/siem"} -->
## 一般的な SIEM 統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: SIEM エージェントの非推奨の詳細やサポートされている API の代替手段など、Microsoft Defender for Cloud Appsとの一般的な SIEM 統合を設定する方法について説明します。

重要

**非推奨のお知らせ: Microsoft Defender for Cloud Apps SIEM エージェント**

Microsoft Defender ワークロードにわたる継続的な収束プロセスの一環として、Microsoft Defender for Cloud Apps SIEM エージェントは **2025 年 11 月**から非推奨になります。

既存の Microsoft Defender for Cloud Apps SIEM エージェントは、2025 年 11 月まで引き続き機能します。 2025 年 6 月 19 日の時点で、 **新しい SIEM エージェントは構成できません**が、 [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel) エージェント統合 (プレビュー) は引き続きサポートされ、引き続き追加できます。

複数のワークロードからのアクティビティとアラート データの管理をサポートする API に移行することをお勧めします。 これらの API は、セキュリティの監視と管理を強化し、複数のMicrosoft Defender ワークロードのデータを使用して追加の機能を提供します。

Microsoft Defender for Cloud Apps SIEM エージェントを通じて現在利用可能なデータへの継続性とアクセスを確保するには、次のサポートされている API に移行することをお勧めします。

- アラートとアクティビティについては、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。
- Microsoft Entra ID 保護 のログオン イベントについては、高度なハンティング スキーマの [IdentityLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitylogonevents-table) テーブルを参照してください。
- Microsoft Graph セキュリティ アラート API については、「[リスト alerts_v2](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。
- Microsoft Defender XDR インシデント API で Microsoft Defender for Cloud Apps のアラート データを表示するには、「[Microsoft Defender XDR インシデント API とインシデント リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。

Microsoft Defender for Cloud Appsを汎用 SIEM サーバーと統合して、接続されたアプリからのアラートとアクティビティを一元的に監視できます。 新しいアクティビティやイベントが接続されたアプリでサポートされると、それらのアクティビティやイベントの可視化がMicrosoft Defender for Cloud Appsに展開されます。 SIEM サービスと統合すると、通常のセキュリティ ワークフローを維持しながら、クラウド アプリケーションをより適切に保護し、セキュリティ手順を自動化し、クラウドベースとオンプレミスのイベント間の関連付けを行うことができます。 Microsoft Defender for Cloud Apps SIEM エージェントは、サーバー上で実行され、Microsoft Defender for Cloud Appsからアラートとアクティビティをプルして SIEM サーバーにストリーム配信します。

SIEM をDefender for Cloud Appsと初めて統合すると、過去 2 日間のアクティビティとアラートが SIEM に転送され、その後のすべてのアクティビティとアラートが (SIEM セットアップ時に構成したアラートとアクティビティ フィルターに基づいて) 転送されます。 SIEM統合を長期間無効にしてから再度有効にすると、過去2日間分のアラートやアクティビティが転送され、その後はすべてのアラートやアクティビティが転送されます。

その他の統合ソリューションは次のとおりです。

- **Microsoft Sentinel** - ネイティブ統合のためのスケーラブルなクラウドネイティブ SIEM と SOAR。 Microsoft Sentinel との統合の詳細については、「Microsoft [Sentinel の統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)」を参照してください。
- **Microsoft セキュリティ グラフ API** - 複数のセキュリティ プロバイダーを接続するための 1 つのプログラム インターフェイスを提供する中間サービス (またはブローカー)。 詳細については、「[Microsoft Graph Security APIを使用したセキュリティ ソリューションの統合](https://learn.microsoft.com/ja-jp/graph/security-integration#list-of-connectors-from-microsoft)」を参照してください。

### 汎用 SIEM 統合アーキテクチャ

SIEM エージェントは、organizationのネットワークにデプロイされます。 展開・設定後、SIEMエージェントはDefender for Cloud AppsのRESTful APIを使って設定されたデータ型(アラートやアクティビティ)を取得します。 SIEMエージェントは、ポート443の暗号化されたHTTPSチャネルを通じてアラートやアクティビティデータを送信します。

SIEM エージェントは、Defender for Cloud Appsからデータを取得すると、Syslog メッセージをローカル SIEM に送信します。 Defender for Cloud Appsでは、セットアップ中に指定したネットワーク構成 (カスタム ポートを使用した TCP または UDP) が使用されます。

[Image: SIEM エージェントおよび SIEM サーバーにデータDefender for Cloud Apps送信する方法を示す SIEM 統合アーキテクチャの図。]

### サポートされている SIEM

Defender for Cloud Appsは現在、Micro Focus ArcSight と汎用 CEF をサポートしています。

### SIEM を Defender for Cloud Apps と統合する方法

SIEM との統合は、次の 3 つの手順で行います。

1. Defender for Cloud Appsで設定します。
2. JAR ファイルをダウンロードし、サーバーで実行します。
3. SIEM エージェントが動作していることを検証します。

#### 前提条件

- 標準の Windows または Linux サーバー (仮想マシンを使用できます)。
- OS: Windows または Linux
- CPU:2
- ディスク領域: 20 GB
- RAM:2GB
- サーバーは Java 8 を実行している必要があります。 以前のバージョンはサポートされていません。
- トランスポート層セキュリティ (TLS) 1.2 以降。 以前のバージョンはサポートされていません。
- [「ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements)」の説明に従ってファイアウォールを設定する

### SIEM との統合

#### 手順 1: Defender for Cloud Appsでセットアップする

Defender for Cloud Appsで SIEM エージェントを作成して構成するには、次の手順を実行します。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **SIEM エージェント**] を選択します。 [ **SIEM エージェントの追加]** を選択し、[ **汎用 SIEM**] を選択します。

    [Image: 新しい接続を構成するために汎用 SIEM を選択する [SIEM 統合の追加] ページのスクリーンショット。]
3. ウィザードで、[ウィザードの **開始**] を選択します。
4. ウィザードで名前を入力し、 **SIEM 形式を選択** し、その形式に関連する **詳細設定** を設定します。 **[次へ]** を選択します。

    [Image: 名前、SIEM 形式、および高度な構成のフィールドを含む [全般 SIEM 設定] ページのスクリーンショット。]
5. **リモート syslog ホスト**の IP アドレスまたはホスト名と **Syslog ポート番号**を入力します。 リモート Syslog プロトコルとして [TCP] または [UDP] を選択します。 セキュリティ管理者と協力して、これらの詳細がない場合は、これらの詳細を取得できます。 **[次へ]** を選択します。

    [Image: SIEM 転送用のホスト、ポート、プロトコルのフィールドを含む [リモート Syslog 設定] ページのスクリーンショット。]
6. アラートと**アクティビティ**のために SIEM サーバーにエクスポートするデータ型**を**選択します。 スライダーを使用して有効または無効にします。既定では、すべてが選択されています。 [適用] ドロップダウン **を使用して** 、特定のアラートとアクティビティのみを SIEM サーバーに送信するフィルターを設定できます。 [**結果の編集とプレビュー]** を選択して、フィルターが期待どおりに動作することをチェックします。 **[次へ]** を選択します。

    [Image: SIEM サーバーにエクスポートできるアラートとアクティビティのデータを示す [データ型の設定] ページのスクリーンショット。]
7. トークンをコピーし、後で保存します。 [ **完了] を選択** し、ウィザードを終了します。 [SIEM] ページに戻り、表で追加した SIEM エージェントを確認します。 SIEM エージェントは、エージェントがDefender for Cloud Appsに接続するまで、状態が **[作成済み**] のテーブルに表示されます。

注:

作成したトークンは、作成した管理者にバインドされます。 つまり、管理者ユーザーがDefender for Cloud Appsから削除された場合、トークンは無効になります。 汎用 SIEM トークンは、必要なリソースにのみ読み取り専用アクセス許可を提供します。 このトークンの一部には、他のアクセス許可は付与されません。

#### 手順 2: JAR ファイルをダウンロードし、サーバーで実行する

1. [Microsoft ダウンロード センター](https://go.microsoft.com/fwlink/?linkid=838596)で、ソフトウェア ライセンス条項に同意した後、.zip ファイルをダウンロードして解凍します。
2. 抽出したファイルをサーバーで実行します。

    `java -jar mcas-siemagent-0.87.20-signed.jar [--logsDirectory DIRNAME] [--proxy ADDRESS[:PORT]] --token TOKEN`

注:

- ファイル名は、SIEM エージェントのバージョンによって異なる場合があります。
- 角かっこ [ ] のパラメーターは省略可能であり、関連する場合にのみ使用する必要があります。
- サーバーの起動時に JAR を実行することをお勧めします。
    - Windows: スケジュールされたタスクとして実行し、[ **ユーザーがログオンしているかどうかに関係なく実行** する] にタスクを構成し、[実行時間が **長い場合はタスクを停止** する] チェック ボックスをオフにします。
    - Linux: **&** を含む run コマンドを rc.local ファイルに追加します。 例: `java -jar mcas-siemagent-0.87.20-signed.jar [--logsDirectory DIRNAME] [--proxy ADDRESS[:PORT]] --token TOKEN &`

次の変数が使用されます。

- DIRNAME は、ローカル エージェントのデバッグ ログに使用するディレクトリのパスです。
- ADDRESS[:PORT] は、サーバーがインターネットに接続するために使用するプロキシサーバーのアドレスとポートです。
- TOKEN は、Defender for Cloud Appsでの SIEM エージェントの作成が完了したときにコピーした SIEM エージェント トークンです。

ヘルプを表示するには、いつでも -h と入力できます。

##### サンプル アクティビティ ログ

SIEM に送信されるサンプル アクティビティ ログを次に示します。

>
> `2017-11-22T17:50:04.000Z CEF:0|MCAS|SIEM_Agent|0.111.85|EVENT_CATEGORY_LOGOUT|Log out|0|externalId=1511373015679_167ae3eb-ed33-454a-b548-c2ed6cea6ef0 rt=1511373004000 start=1511373004000 end=1511373004000 msg=Log out suser=admin@contoso.com destinationServiceName=ServiceNow dvc=13.82.149.151 requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511373015679_167ae3eb-ed33-454a-b548-c2ed6cea6ef0,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`
>
> `2017-11-28T19:40:15.000Z CEF:0|MCAS|SIEM_Agent|0.112.68|EVENT_CATEGORY_VIEW_REPORT|View report|0|externalId=1511898027370_e272cd5f-31a3-48e3-8a6a-0490c042950a rt=1511898015000 start=1511898015000 end=1511898015000 msg=View report: ServiceNow Report 23 suser=admin@contoso.com destinationServiceName=ServiceNow dvc= requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511898027370_e272cd5f-31a3-48e3-8a6a-0490c042950a,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=23,sys_report,admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`
>
> `2017-11-28T19:25:34.000Z CEF:0|MCAS|SIEM_Agent|0.112.68|EVENT_CATEGORY_DELETE_OBJECT|Delete object|0|externalId=1511897141625_7558b33f-218c-40ff-be5d-47d2bdd6b798 rt=1511897134000 start=1511897134000 end=1511897134000 msg=Delete object: ServiceNow Object f5122008db360300906ff34ebf96198a suser=admin@contoso.com destinationServiceName=ServiceNow dvc= requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511897141625_7558b33f-218c-40ff-be5d-47d2bdd6b798,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=,,admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`
>
> `2017-11-27T20:40:14.000Z CEF:0|MCAS|SIEM_Agent|0.112.49|EVENT_CATEGORY_CREATE_USER|Create user|0|externalId=1511815215873_824f8f8d-2ecd-439b-98b1-99a1adf7ba1c rt=1511815214000 start=1511815214000 end=1511815214000 msg=Create user: user 747518c0db360300906ff34ebf96197c suser=admin@contoso.com destinationServiceName=ServiceNow dvc= requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511815215873_824f8f8d-2ecd-439b-98b1-99a1adf7ba1c,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=,747518c0db360300906ff34ebf96197c,sys_user,admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`
>
> `2017-11-27T20:41:20.000Z CEF:0|MCAS|SIEM_Agent|0.112.49|EVENT_CATEGORY_DELETE_USER|Delete user|0|externalId=1511815287798_bcf60601-ecef-4207-beda-3d2b8d87d383 rt=1511815280000 start=1511815280000 end=1511815280000 msg=Delete user: user 233490c0db360300906ff34ebf9619ef suser=admin@contoso.com destinationServiceName=ServiceNow dvc= requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511815287798_bcf60601-ecef-4207-beda-3d2b8d87d383,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=,233490c0db360300906ff34ebf9619ef,,admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`
>
> `2017-11-28T19:24:55.000Z LAB-EUW-ARCTEST CEF:0|MCAS|SIEM_Agent|0.112.68|EVENT_CATEGORY_DELETE_OBJECT|Delete object|0|externalId=1511897117617_5be018ee-f676-4473-a9b5-5982527409be rt=1511897095000 start=1511897095000 end=1511897095000 msg=Delete object: ServiceNow Object b1709c40db360300906ff34ebf961923 suser=admin@contoso.com destinationServiceName=ServiceNow dvc= requestClientApplication= cs1Label=portalURL cs1=https://contoso.portal.cloudappsecurity.com/#/audits?activity.id\=eq(1511897117617_5be018ee-f676-4473-a9b5-5982527409be,) cs2Label=uniqueServiceAppIds cs2=APPID_SERVICENOW cs3Label=targetObjects cs3=,,admin@contoso.com,admin@contoso.com,admin@contoso.com cs4Label=policyIDs cs4= c6a1Label="Device IPv6 Address" c6a1=`

次のテキストは、アラート ログ ファイルの例です。

>
> `2017-07-15T20:42:30.531Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|myPolicy|3|externalId=596a7e360c204203a335a3fb start=1500151350531 end=1500151350531 msg=Activity policy ''myPolicy'' was triggered by ''admin@box-contoso.com'' suser=admin@box-contoso.com destinationServiceName=Box cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596a7e360c204203a335a3fb cs2Label=uniqueServiceAppIds cs2=APPID_BOX cs3Label=relatedAudits cs3=1500151288183_acc891bf-33e1-424b-a021-0d4370789660 cs4Label=policyIDs cs4=59f0ab82f797fa0681e9b1c7`
>
> `2017-07-16T09:36:26.550Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|test-activity-policy|3|externalId=596b339b0c204203a33a51ae start=1500197786550 end=1500197786550 msg=Activity policy ''test-activity-policy'' was triggered by ''user@contoso.com'' suser=user@contoso.com destinationServiceName=Salesforce cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596b339b0c204203a33a51ae cs2Label=uniqueServiceAppIds cs2=APPID_SALESFORCE cs3Label=relatedAudits cs3=1500197720691_b7f6317c-b8de-476a-bc8f-dfa570e00349 cs4Label=policyIDs cs4=`
>
> `2017-07-16T09:17:03.361Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|test-activity-policy3|3|externalId=596b2fd70c204203a33a3eeb start=1500196623361 end=1500196623361 msg=Activity policy ''test-activity-policy3'' was triggered by ''admin@contoso.com'' suser=admin@contoso.com destinationServiceName=Microsoft 365 cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596b2fd70c204203a33a3eeb cs2Label=uniqueServiceAppIds cs2=APPID_O365 cs3Label=relatedAudits cs3=1500196549157_a0e01f8a-e29a-43ae-8599-783c1c11597d cs4Label=policyIDs cs4=`
>
> `2017-07-16T09:17:15.426Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|test-activity-policy|3|externalId=596b2fd70c204203a33a3eec start=1500196635426 end=1500196635426 msg=Activity policy ''test-activity-policy'' was triggered by ''admin@contoso.com'' suser=admin@contoso.com destinationServiceName=Microsoft 365 admin center cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596b2fd70c204203a33a3eec cs2Label=uniqueServiceAppIds cs2=APPID_O365_PORTAL cs3Label=relatedAudits cs3=1500196557398_3e102b20-d9fa-4f66-b550-8c7a403bb4d8 cs4Label=policyIDs cs4=59f0ab35f797fa9811e9b1c7`
>
> `2017-07-16T09:17:46.290Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|test-activity-policy4|3|externalId=596b30200c204203a33a4765 start=1500196666290 end=1500196666290 msg=Activity policy ''test-activity-policy4'' was triggered by ''admin@contoso.com'' suser=admin@contoso.com destinationServiceName=Microsoft Exchange Online cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596b30200c204203a33a4765 cs2Label=uniqueServiceAppIds cs2=APPID_OUTLOOK cs3Label=relatedAudits cs3=1500196587034_a8673602-7e95-46d6-a1fe-c156c4709c5d cs4Label=policyIDs cs4=`
>
> `2017-07-16T09:41:04.369Z CEF:0|MCAS|SIEM_Agent|0.102.17|ALERT_CABINET_EVENT_MATCH_AUDIT|test-activity-policy2|3|externalId=596b34b10c204203a33a5240 start=1500198064369 end=1500198064369 msg=Activity policy ''test-activity-policy2'' was triggered by ''user2@test15-adallom.com'' suser=user2@test15-adallom.com destinationServiceName=Google cn1Label=riskScore cn1= cs1Label=portalURL cs1=https://cloud-app-security.com/#/alerts/596b34b10c204203a33a5240 cs2Label=uniqueServiceAppIds cs2=APPID_33626 cs3Label=relatedAudits cs3=1500197996117_fd71f265-1e46-4f04-b372-2e32ec874cd3 cs4Label=policyIDs cs4=`

##### CEF 形式の Defender for Cloud Apps アラートのサンプル

次の表では、Defender for Cloud Appsアラートとアクティビティで使用される CEF フィールドについて説明します。

| 次に対して適用可能 | CEF フィールド名 | 説明 |
| --- | --- | --- |
| アクティビティ/アラート | 開始 | アクティビティまたはアラートのタイムスタンプ |
| アクティビティ/アラート | 終了 | アクティビティまたはアラートのタイムスタンプ |
| アクティビティ/アラート | rt | アクティビティまたはアラートのタイムスタンプ |
| アクティビティ/アラート | msg | ポータルに表示されるアクティビティまたはアラートの説明 |
| アクティビティ/アラート | suser | アクティビティまたはアラートの対象ユーザー |
| アクティビティ/アラート | destinationServiceName | アクティビティまたはアラートの発生元アプリ (Microsoft 365、Sharepoint、Box など)。 |
| アクティビティ/アラート | cs&lt;X&gt;ラベル | 各ラベルの意味は異なりますが、ラベル自体では targetObjects などと説明されます。 |
| アクティビティ/アラート | cs&lt;X&gt; | ラベルに対応する情報 (ラベルの例に従ってアクティビティまたはアラートのターゲット ユーザー)。 |
| アクティビティ | EVENT\_CATEGORY\_\* | アクティビティの大まかなカテゴリ |
| アクティビティ | &lt;アクション&gt; | ポータルに表示されるアクティビティの種類 |
| アクティビティ | 外部ID | イベント ID |
| アクティビティ | dvc | クライアント デバイスの IP |
| アクティビティ | requestClientApplication | クライアント デバイスのユーザー エージェント |
| アラート | &lt;アラートの種類&gt; | たとえば、"ALERT\_CABINET\_EVENT\_MATCH\_AUDIT" |
| アラート | &lt;名前&gt; | 一致するポリシー名 |
| アラート | 外部ID | アラートID |
| アラート | src | クライアント デバイスの IPv4 アドレス |
| アラート | c6a1 | クライアント デバイスの IPv6 アドレス |

#### 手順 3: SIEM エージェントが動作していることを検証する

1. ポータルの SIEM エージェントの状態が **[接続エラー** ] または [ **切断済み** ] ではなく、エージェント通知がないことを確認します。 接続が 2 時間以上停止している場合、状態は **[接続エラー]** に変更されます。 接続が 12 時間以上停止している場合、状態は **[切断済み]** に変更されます。

    [Image: エージェント接続が切断されていることを示す SIEM 統合状態のスクリーンショット。]

    代わりに、ここに示すように、状態は「接続済み」である必要があります。

    [Image: エージェント接続が接続されていることを示す SIEM 統合状態のスクリーンショット。]
2. Syslog/SIEM サーバーで、Defender for Cloud Appsから到着するアクティビティとアラートが表示されていることを確認します。

### トークンを再生

トークンを失った場合は、テーブル内の SIEM エージェントの行の末尾にある 3 つのドットを選択することで、常に再生成できます。 [ **トークンの再生成]** を選択して、新しいトークンを取得します。

[Image: エージェント トークンを再生成するための SIEM 設定オプションのスクリーンショット。]

### SIEMエージェントを編集してください

SIEM エージェントを編集するには、テーブル内の SIEM エージェントの行の末尾にある 3 つのドットを選択し、[編集] を選択 **します**。 SIEM エージェントを編集する場合は、.jar ファイルを再実行する必要はありません。自動的に更新されます。

[Image: 統合構成を編集するための SIEM 設定オプションのスクリーンショット。]

### SIEMエージェントを削除してください

SIEM エージェントを削除するには、テーブル内の SIEM エージェントの行の末尾にある 3 つのドットを選択し、[削除] を選択 **します**。

[Image: 統合を削除する SIEM 設定オプションのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/siem-sentinel"} -->
## Microsoft Sentinel を Microsoft Defender for Cloud Apps と統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud AppsのMicrosoft Sentinel連携を設定し、アラートや発見データを監視する方法を学びましょう。 SIEMエージェントは推奨されていません。Microsoft Sentinel連携(プレビュー版)は依然としてサポートされています。

### Microsoft Defender for Cloud Apps を Microsoft Sentinel と統合

重要

**非推奨のお知らせ: Microsoft Defender for Cloud Apps SIEM エージェント**

Microsoft Defender ワークロードにわたる継続的な収束プロセスの一環として、Microsoft Defender for Cloud Apps SIEM エージェントは **2025 年 11 月**から非推奨になります。

既存の Microsoft Defender for Cloud Apps SIEM エージェントは、2025 年 11 月まで引き続き機能します。 2025 年 6 月 19 日の時点で、**新しい SIEM エージェントは構成できません**が、[Microsoft Sentinel](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel) エージェント統合 (プレビュー) はサポートされたままになり、引き続き追加できます。

複数のワークロードからのアクティビティとアラート データの管理をサポートする API に移行することをお勧めします。 これらの API は、セキュリティの監視と管理を強化し、複数のMicrosoft Defender ワークロードのデータを使用して追加の機能を提供します。

Microsoft Defender for Cloud Apps SIEM エージェントを通じて現在使用可能なデータへの継続性とアクセスを確保するには、Microsoft Defender XDR Streaming API、IdentityLogonEvents、Microsoft Graph セキュリティ アラート API、
- アラートとアクティビティについては、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。
- Microsoft Entra ID 保護 のログオン イベントについては、高度なハンティング スキーマの [IdentityLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitylogonevents-table) テーブルを参照してください。
- Microsoft Graph セキュリティ アラート API については、「[リスト alerts_v2](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。
- Microsoft Defender XDR インシデント API で Microsoft Defender for Cloud Apps のアラート データを表示するには、「[Microsoft Defender XDR インシデント API とインシデント リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/security-list-alerts_v2?view=graph-rest-1.0&tabs=http&preserve-view=true)」を参照してください。

Microsoft Defender for Cloud AppsをMicrosoft Sentinel (スケーラブルなクラウドネイティブ SIEM および SOAR) と統合して、アラートと検出データを一元的に監視できます。 Microsoft Sentinelとの統合により、通常のセキュリティ ワークフローを維持しながら、クラウド アプリケーションをより適切に保護し、セキュリティ手順を自動化し、クラウドベースとオンプレミスのイベント間の関連付けを行うことができます。

Microsoft Sentinelを使用する利点は次のとおりです。

- Log Analytics によって提供されるデータ保持期間が長くなります。
- 標準搭載の可視化機能。
- Microsoft Power BI や Microsoft Sentinel のブックを使用して、組織のニーズに合わせた独自の検出データの可視化を作成できます。

Defender for Cloud Appsでサポートされているその他の統合ソリューションは次のとおりです。

- **汎用 SIEM** - Defender for Cloud Appsを汎用 SIEM サーバーと統合します。 汎用 SIEM との統合の詳細については、「 [汎用 SIEM 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)」を参照してください。
- **Microsoft セキュリティ グラフ API** - 複数のセキュリティ プロバイダーを接続するための 1 つのプログラム インターフェイスを提供する中間サービス (またはブローカー)。 詳細については、「[Microsoft Graph Security APIを使用したセキュリティ ソリューションの統合](https://learn.microsoft.com/ja-jp/graph/security-integration#list-of-connectors-from-microsoft)」を参照してください。

Microsoft Sentinelとの統合には、Defender for Cloud AppsとMicrosoft Sentinelの両方で構成が含まれます。

### 前提条件

Microsoft Sentinelと統合するには:

- 有効なMicrosoft Sentinel ライセンスが必要です
- お使いのテナント内で、少なくともセキュリティ管理者以上の権限が必要です。

#### 米国政府のサポート

Defender for Cloud Apps と Microsoft Sentinel の直接統合は、商用のお客様にのみ提供されています。

ただし、すべてのDefender for Cloud AppsデータはMicrosoft Defender XDRで使用できるため、Microsoft Defender XDR コネクタを介してMicrosoft Sentinelで使用できます。

Microsoft Sentinel で Defender for Cloud Apps のデータを表示したい GCC、GCC High、DoD のお客様には、Microsoft Defender XDR ソリューションをインストールすることをお勧めします。

詳細については、以下を参照してください:

- [Microsoft Defender XDRとMicrosoft Sentinelの統合](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)
- [米国政府機関向けサービスのMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-gcc)

#### Microsoft Sentinelとの統合

以下の手順を使って、Defender for Cloud AppsをMicrosoft Sentinelと統合してください。

1. Microsoft Defender ポータルで、[**設定] &gt; [Cloud Apps]** を選択します。
2. [**システム**] で、[**SIEM エージェント] &gt; [SIEM エージェント &gt; Sentinelの追加]** を選択します。 例:

    [Image: Sentinel が選択された [SIEM エージェントの追加] オプションを示すDefender for Cloud Appsの [SIEM エージェント] ページのスクリーンショット。]

    注:

    Microsoft Sentinelを追加するオプションは、以前に統合を実行した場合は使用できません。
3. ウィザードで、Microsoft Sentinelに転送するデータ型を選択します。 統合は、次のように構成できます。

    - **アラート: Microsoft Sentinel**が有効になると、アラートが自動的にオンになります。
    - **検出ログ**: スライダーを使用して有効または無効にします。既定では、すべてが選択され、[適用] ドロップダウン**を**使用して、Microsoft Sentinelに送信される検出ログをフィルター処理します。

    例:

    [Image: 転送するアラートと検出ログのデータの種類を選択するMicrosoft Sentinel統合の構成ウィザードのスクリーンショット。]
4. **次へ** を選択し、Microsoft Sentinel に進んで統合を完了します。 Microsoft Sentinelの構成の詳細については、[Defender for Cloud Appsのデータ コネクタMicrosoft Sentinel参照](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors-reference#microsoft-defender-for-cloud-apps)してください。 例:

    [Image: Microsoft Sentinel統合のセットアップが完了し、Microsoft Sentinelで完了する準備ができていることを確認する完了ページのスクリーンショット。]

注:

新しい検出ログは、通常、Defender for Cloud Appsで構成してから 15 分以内にMicrosoft Sentinelに表示されます。 ただし、システム環境の状況によっては、時間がかかる場合があります。 詳細については、「 [分析ルールでのインジェスト遅延の処理](https://learn.microsoft.com/ja-jp/azure/sentinel/ingestion-delay)」を参照してください。

### Microsoft Sentinelのアラートと検出ログ

統合が完了すると、Microsoft SentinelでDefender for Cloud Appsアラートと検出ログを表示できます。

Microsoft Sentinelの [**ログ**] の **[Security Insights**] で、Defender for Cloud Appsデータ型のログを次のように確認できます。

| データ型 | テーブル |
| --- | --- |
| 検出ログ | McasShadowItReporting |
| アラート | セキュリティ アラート |

次の表では、 **McasShadowItReporting** スキーマの各フィールドについて説明します。

| フィールド | タイプ | 説明 | 例 |
| --- | --- | --- | --- |
| **TenantId** | 文字列 | ワークスペース ID | aaaabbbb-0000-cccc-1111-dddd2222eeee |
| **SourceSystem** | 文字列 | ソース システム – 静的な値 | Azure |
| **時間生成 [UTC]** | 日付と時刻 | 検出データの日付 | 2019-07-23T11:00:35.858Z |
| **StreamName** | 文字列 | 特定のストリームの名前 | マーケティング部 |
| **TotalEvents** | 整数 | セッションあたりのイベントの合計数 | 122 |
| **ブロックされたイベント** | 整数 | ブロックされたイベントの数 | 0 |
| **UploadedBytes** | 整数 | アップロードされたデータの量 | 1,514,874 |
| **TotalBytes** | 整数 | データの総量 | 4,067,785 |
| **DownloadedBytes** | 整数 | ダウンロードされたデータの量 | 2,552,911 |
| **IpAddress** | 文字列 | 送信元 IP アドレス | 127.0.0.0 |
| **UserName** | 文字列 | ユーザー名 | `Raegan@contoso.com` |
| **EnrichedUserName** | 文字列 | Microsoft Entra のユーザー名で強化されたユーザー名 | `Raegan@contoso.com` |
| **AppName** | 文字列 | クラウド アプリの名前 | Microsoft OneDrive for Business |
| **Appid** | 整数 | クラウド アプリ識別子 | 15600 |
| **AppCategory** | 文字列 | クラウド アプリのカテゴリ | クラウド ストレージ |
| **AppTags** | 文字列配列 | アプリ用に定義された組み込みタグとカスタム タグ | 承認済み |
| **AppScore** | 整数 | 0 から 10 のスケールでのアプリのリスク スコア。10 はリスクのないアプリのスコアです | 10 |
| **Type** | 文字列 | ログの種類 – 静的な値 | McasShadowItReporting |

### Microsoft SentinelのDefender for Cloud Apps データで Power BI を使用する

統合が完了したら、他のツールでMicrosoft Sentinelに格納されているDefender for Cloud Apps データを使用することもできます。

Microsoft Sentinel内のDefender for Cloud Apps データと共にMicrosoft Power BIを使用して、データを整形および結合し、組織のニーズを満たすレポートとダッシュボードを作成できます。

次の手順をお試しください。

1. Power BI で、Defender for Cloud Apps データのクエリをMicrosoft Sentinelからインポートします。 詳細については、「[Azure Monitor ログ データを Power BI にインポートする](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/log-powerbi)」を参照してください。
2. [Defender for Cloud Apps Shadow IT Discovery アプリをインストール](https://aka.ms/MCASShadowITReporting)し、それを探索ログ データに接続して、組み込みの Shadow IT Discovery ダッシュボードを表示します。 アプリを接続するには、Power BIで開き、[**接続**] を選択し、Microsoft Sentinelワークスペース ID を入力してサインインします。 詳細な手順については、「Connect the Defender for Cloud Apps Shadow IT Discovery app」をご覧ください。

    注:

    現在、アプリは Microsoft AppSource では公開されていません。 そのため、アプリをインストールするためのアクセス許可については、Power BI 管理者に問い合わせる必要がある場合があります。

    例:

    [Image: Defender for Cloud Appsから検出されたクラウド アプリの使用状況とアクティビティ メトリックを示すPower BIのシャドウ IT 検出ダッシュボードのスクリーンショット。]
3. 必要に応じて、Power BI Desktopでカスタム ダッシュボードを構築し、organizationのビジュアル分析とレポートの要件に合わせて調整します。

#### Defender for Cloud Apps アプリを接続する

Power BIで Defender for Cloud Apps Shadow IT Discovery アプリを接続するには、次の手順に従います。

1. Power BI で、[ **アプリ] &gt; [シャドウ IT 検出** アプリ] を選択します。
2. **新しいアプリの使用を開始する**ページで、**接続**を選択します。 例:

    [Image: Shadow IT Discovery アプリを Microsoft Sentinel のデータにリンクするために [接続] を選択する、Power BI の [新しいアプリの使用を開始する] ページのスクリーンショット。]
3. [ワークスペース ID] ページで、ログ分析の概要ページに表示されているMicrosoft Sentinelワークスペース ID を入力し、[**次へ**] を選択します。 例:

    [Image: Shadow IT Discovery アプリに接続するためのMicrosoft Sentinel ワークスペース ID を入力するPower BI プロンプトのスクリーンショット。]
4. 認証ページで、認証方法とプライバシー レベルを指定し、[サインイン] を選択 **します**。 例:

    [Image: Power BI Shadow IT Discovery アプリをMicrosoft Sentinel データに接続するためにサインインするための認証ページのスクリーンショット。]
5. データを接続したら、ワークスペースの **[データセット** ] タブに移動し、[ **最新の情報に更新**] を選択します。 これにより、独自のデータでレポートが更新されます。

問題が発生した場合は、こちらにお問い合わせください。 製品の問題に関するサポートを受ける場合は、[サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開いてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/submit-app-catalog-update-request"} -->
## アプリ カタログの更新要求を送信する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/submit-app-catalog-update-request
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: アプリ所有者と非アプリ所有者が、Defender for Cloud Apps カタログ内のアプリの更新要求を送信する方法について説明します。

Microsoft Defender for Cloud Apps (MDA) カタログを正確に保つために、ロールと必要な更新プログラムの種類に合った申請方法を使用します。 アプリの所有者は自己証明アンケートを通じて更新プログラムを送信できますが、他のユーザーはリスク スコアの変更を要求したり、カタログの修正を提案したりできます。 この記事では、各送信パスと、処理中に想定される内容について説明します。

### アプリの所有者または認証ベンダーとしてアップデートを送信してください

認証済みのアプリベンダーまたは開発者の場合は、次の目的のために [自己証明アンケート](https://forms.office.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR4CRHM-U7CtKpJma_QJAnSlUMEpLQzBaQ1hWNDMxUEhRNFI3Q0FZUkdWRC4u) に回答してください:

- カタログに新しいアプリを追加します。
- リスク属性を更新します。

**お客様の要求を確認している間:**

- アプリがカタログにない場合は、Cloud Discovery で [カスタム アプリとして追加](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-custom-apps) して、環境内での使用状況を監視できます。
- アプリが一覧表示されていても、そのリスク スコアにorganizationのセキュリティ体制が反映されていない場合は、[アプリのリスク スコアを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score#override-the-risk-score)手動でオーバーライドできます。

### 非所有者として更新をリクエストする

アプリの所有者ではない場合でも、アプリ カタログの精度を向上させることができます。

- organizationで使用中のアプリの[リスク スコアの更新を要求](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score#customize-the-risk-score)できます。
- Defender for Cloud Appsによってスコア付けされていない新しいアプリが環境内にある場合、または新しいリスク要因、スコアの更新、または古いアプリ データのレビューを要求する場合は、[クラウド アプリ カタログの変更を提案](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score#suggest-a-change-to-the-cloud-app-catalog)できます。

### 検証と処理のタイムライン

正確さと関連性を確保するために、すべてのカタログ更新要求を徹底的に検証します。 すべてのアプリ カタログ要求は、次の条件を満たす必要があります。

- 送信されたドメインは、既知のアプリケーションにマップする必要があります。
- アプリは SaaS 製品として適格である必要があります。
- 要求には、完全で検証可能な情報が含まれている必要があります。

要求を検証して受け入れた後、カタログ更新の標準応答時間は約 7 週間です。

### 他のカタログ更新リクエストを送信

一般的な問い合わせ、メタデータの訂正、自己申告やリスクスコア更新以外のリクエストについては [、サポートチケットを開設](https://learn.microsoft.com/ja-jp/defender-cloud-apps/support-and-ts)してください。

注:

サポートチケットは個別に確認します。 カタログ更新の速いルートではありませんが、エッジケースやルーティングの問題を見つけるのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshoot-policies"} -->
## トラブルシューティング ポリシー - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshoot-policies
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: この記事では、Defender for Cloud Appsでのポリシー作成のトラブルシューティングプロセスについて説明します。

この記事では、Defender for Cloud Appsでのポリシー作成のトラブルシューティングプロセスについて説明します。

### トラブルシューティング

次のグラフには、ポリシーに関して表示される可能性があるエラーの説明と解決策が示されています。

| エラー | 説明 | 解決策 |
| --- | --- | --- |
| **ポリシー &lt;*名*&gt; は、構成エラーが原因で自動的に無効になりました** | Microsoft Defender for Cloud Appsでこのエラーが発生した場合は、指定されたポリシーの構成を修正する必要があることを意味します。 Microsoft Defender for Cloud Apps ポリシーを作成する場合、多くの場合、Defender for Cloud Apps内に作成された他のオブジェクトや、IP タグやカスタム機密の種類などのセキュリティとコンプライアンス センターを使用します。 ポリシーで使用した IP タグまたはカスタム機密の種類が削除されると、ポリシーは自動的に無効になり、このエラーが発生します。 このメッセージは、フィルターが複雑すぎるなど、より一般的な構成エラーを示している場合もあります。 | ポリシーを復元するには、ポリシーを編集し、記載されているすべての構成エラーを修正します。 通常、このエラーは、削除されたオブジェクトをポリシー フィルターから削除し、ポリシーを保存する必要があります。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-api-connectors-errors"} -->
## アプリ コネクタエラーのトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-api-connectors-errors
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: この記事では、API App コネクタのエラー メッセージの一覧と、それぞれの解決方法に関する推奨事項について説明します。

この記事では、API App コネクタのエラー メッセージと各エラーの解決方法の一覧を示します。

### 一般的なエラー メッセージと解決策

アプリ コネクタのエラーは、API アプリ コネクタを使用してクラウド アプリを接続しようとした後、アプリ コネクタ ダイアログで確認できます。

注:

コネクタで障害または切断が発生した場合は、システム アラートが生成されます。 通常の操作を再開し、接続を維持するには、コネクタ ページでコネクタを再接続します。

| エラー メッセージ | 関連アプリ | 説明 | 解決策 |
| --- | --- | --- | --- |
| HttpRequestFailure: サーバーが返しました: 500 内部サーバー エラー | すべてのアプリ | アプリにエラーが発生しました。 | アプリの状態を確認する |
| サービス のタイムアウト | すべてのアプリ | Defender for Cloud Appsとアプリの間の接続でタイムアウトが検出されました。 これは、アプリの問題が原因である可能性があります。 | 後でもう一度お試しください。 |
| イベントの取得: 状態コード 402 で要求が失敗しました。 支払いが必要です。 監査ログの利用資格の検証に失敗しました | Atlassian | Atlassian サブスクリプションには、イベントを監視するために必要な "Atlassian Access" プランがありません。 | Atlassian サブスクリプションで "Atlassian Access" プランを有効にしてください。 |
| NullPointerException | AWS | 内部エラーです | サポートに連絡 |
| AuthFatalFailureException: com.box.boxjavalibv2.exceptions.BoxServerException: {"error":"invalid\_grant","error\_description":"更新トークンが無効です"} | ボックス | Box 更新トークンが無効です | Box を Defender for Cloud Apps に再接続するには、この手順に従ってください。 |
| BoxRestException: 応答の解析に失敗しました。 | ボックス | 内部エラーです | [今すぐテスト] リンクをもう一度クリックして、Box への接続をテストします。 |
| ContextManagerServiceException: com.adallom.adalib.httputils.exceptions.TokenRefreshException: {"error":"invalid\_grant","error\_description":"Invalid refresh token"}' | ボックス | Box 更新トークンが無効です | Box を Defender for Cloud Apps に再接続するには、この手順に従ってください。 |
| BoxServerException: ユーザーはエンタープライズを使用せずにこの機能にアクセスできません | ボックス | Box アカウントは Enterprise アカウントではありません。 | Box ライセンスを Enterprise バージョンの Box にアップグレードし、プロセスに従って Box を再度Defender for Cloud Appsに接続します。 |
| BoxServerException: 未承認 - このサービスで承認できません | ボックス | Box 管理者は Box のDefender for Cloud Apps アプリケーションを削除しました。 | Box を Defender for Cloud Apps に再接続するには、この手順に従ってください。 |
| HttpRequestFailure: サーバーから返されました: 401 認証されていません | エクスチェンジ・オンライン | ユーザーまたはパスワードが正しくありません | ユーザー名とパスワードが正しいことを確認し、プロセスに従ってExchange Onlineを再度Defender for Cloud Appsに接続します。 |
| HttpRequestFailure: サーバーから返されました: 404 Not Found | エクスチェンジ・オンライン | Exchange Online へのログインに使用しているユーザーには、Exchange Online のプライマリ メールボックスがありません（たとえば、Microsoft Entra ID に存在しないユーザーや、Microsoft Entra ID には存在するが、Exchange Online ライセンスを持っていないユーザーなど）。 | 新しい管理者アカウントを使用して Exchange Online を Defender for Cloud Apps に再度接続するには、以下の手順に従ってください。 |
| GoogleJsonResponseException: 401 認証されていません | Google ワークスペース | アクセスが拒否されました。 アクティビティ レコードを読み取る権限がありません。 Google ワークスペースにログインするユーザーは、管理者ユーザーである必要があります。 | プロセスに従って、管理者アカウントを使用して Google ワークスペースをDefender for Cloud Appsに接続します。 |
| GoogleJsonResponseException: 403 Forbidden | Google ワークスペース |  |  |
| Google ワークスペース API の実行に関する問題。 | Defender for Cloud Apps App Connector for Google Workspace をデプロイしたばかりの場合は、次のチェック: [無制限] をクリックした場合は、Google ワークスペース アカウントが本当に無制限であることを確認してください。 そうでない場合は、App Connector をもう一度実行し、無制限のアカウントのオプションを選択解除します。 セットアップ中に定義したスコープが正しいことを確認します。 これが新しいデプロイではなく、このエラーが発生した場合は、今日の API 制限に達し、Google ワークスペース イベントが明日更新される可能性があります。 |  |  |
| TokenResponseException: 400 不正なリクエスト | Google ワークスペース | Google ワークスペースへの接続が完了していないか、有効期限が切れています。 | プロセスに従って、Google ワークスペースを再度Defender for Cloud Appsに接続します。 |
| HttpRequestFailure: サーバーから返されました: 401 認証されていません | Okta | Okta トークンが無効です。 | 次の手順に従って、Okta を Defender for Cloud Apps に再度接続します。 |
| Ioexception： | Okta | 内部エラーです | サポートに連絡 |
| HttpRequestFailure: サーバーから返されました: 404 Not Found | Okta | 内部エラーです | サポートに連絡 |
| HttpRequestFailure: サーバーが返しました: 400 無効な要求: {"error":{"code":"AF20012","message":"指定されたテナント ID (Tenant\_IDここに行きます) がシステムで正しく構成されていません。 | Microsoft 365 | 割り当てられた Microsoft 365 ライセンスが見つかりませんでした。 | テナントに少なくとも 1 つの Microsoft 365 ライセンスを割り当てます。 |
| Microsoft.Office.Compliance.Audit.DataServiceException: テナント 998cea7e-35cd-46a5-ab3c-8ec88a45d7d5 が存在しないか、{"error":"code":"AF20023","message":"サブスクリプションが無効になりました" | Microsoft 365 | Microsoft 365 で監査ログが有効になっていません | Microsoft 365 で監査ログを有効にします。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-office-365#how-to-connect-microsoft-365-to-defender-for-cloud-apps) |
| HttpRequestFailure: サーバーから返されました: 401 認証されていません | Microsoft 365 | 内部的な問題 | [今すぐテスト] リンクをもう一度クリックします |
| TokenRefreshException: {"error":"invalid\_grant","error\_description":"AADSTS70002: 資格情報の検証中にエラーが発生しました。 AADSTS70008: 指定された承認コードまたは更新トークンの有効期限が切れています。 このユーザーとリソースに対して新しい対話型承認要求を送信します。 | Microsoft 365 | トークンの有効期限が切れています | プロセスに従って、Microsoft 365 を再度Defender for Cloud Appsに接続します。 |
| SocketTimeoutException: 読み取りがタイムアウトしました | Microsoft 365 | 内部エラーです | [今すぐテスト] リンクをもう一度クリックします |
| NullPointerException | Microsoft 365 | 内部エラーです | サポートに連絡 |
| IgniteException | Microsoft 365 | ドメインまたはユーザーが無効です | 設定をリセットし、プロセスに従って Microsoft 365 を再度Defender for Cloud Appsに接続します。 |
| ContextManagerServiceException: com.adallom.adalib.httputils.exceptions.TokenRefreshException: {"error":"invalid\_grant","error\_description":"AADSTS70002: 資格情報の検証中にエラーが発生しました。 AADSTS70008: 指定された承認コードまたは更新トークンの有効期限が切れています。 このユーザーとリソースに対して新しい対話型承認要求を送信します。 | Microsoft 365 | ドメインまたはユーザーが無効です | 設定をリセットし、プロセスに従って Microsoft 365 を再度Defender for Cloud Appsに接続します。 |
| HttpRequestFailure: サーバーから返されました: 400 不正なリクエスト | Microsoft 365 | 内部エラーです | 数分待ってから、もう一度 [今すぐテスト] リンクをクリックしてください。それでも機能しない場合は、Microsoft 365 を Defender for Cloud Apps に再度接続する手順に従ってください。 |
| SocketTimeoutException: 読み取りがタイムアウトしました | Salesforce | 内部エラーです | もう一度 [今すぐテスト] リンクをクリックして、Salesforce への接続をテストします。 |
| HttpRequestFailure: サーバーから返されました: 400 不正なリクエスト | Salesforce | Salesforce への接続が完了していないか、有効期限が切れています。 | Salesforce を Defender for Cloud Apps に再度接続するには、次の手順に従ってください。 |
| アクセス許可の取得: NoHttpResponseException: `*******.salesforce.com:443` 応答に失敗しました | Salesforce | 顧客の ENV に対する IP 制限。 | Salesforce ポータルの **［設定］**&gt;**［セッション設定］** で、**［セッションの開始元の IP アドレスにセッションを固定する］** チェック ボックスをオフにします。 |
| team\_not\_authorized | Slack | Slack Discovery API が有効になっていません。 | Slack サポートに問い合わせて、Discovery API を有効にするように依頼してください。 |
| RuntimeException: com.adallom.adalib.httputils.exceptions.HttpRequestFailure: サーバーが返しました: 403 Forbidden | ServiceNow | アクセス許可が正しくありません | プロセスに従って、管理者アカウントを使用してServiceNowを再度Defender for Cloud Appsに接続します。 |
| 実行しようとしている操作は、プランでサポートされていません | Smartsheet | Smartsheet プランが正しくない場合は、プラチナ パッケージを含むエンタープライズ ライセンスが必要です | Smartsheet ライセンスをアップグレードします。 |
| イベントの取得: {"code":403,"serverResponse"ユーザーを取得: {"code":403,"serverResponse"…"body":"{"error":"権限がありません"}" | Workday | 監査ログやユーザー エンドポイントにアクセスするためのアクセス許可が不十分 | すべてのアクセス許可が設定されていることを確認します。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-workday#prerequisites) |
| "code":400,"serverResponse"…body":"{"error":"invalid\_grant"} | Workday | 認証の問題 | インスタンスの設定に使用するアカウントがロックされているか無効になっている可能性があります。 確認するには、Workday アカウントを表示し、[ **サインオン履歴の表示**] を選択します。 システム アカウントが無効になっていることを示す認証エラー メッセージがレポートに表示される場合があります。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-workday#how-to-connect-workday-to-defender-for-cloud-apps-using-oauth) |
| "code":401,"serverResponse":…body":"{"error":"invalid\_client"}" | Workday | クライアント トークンの有効性の問題 | OAuth 2.0 REST API クライアント トークンが無効です。 トークンの有効期限が切れているか、正しくない可能性があります。 別のトークンを生成し、接続されたインスタンスに割り当てます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-workday#how-to-connect-workday-to-defender-for-cloud-apps-using-oauth) |
| ユーザーの取得: 成功 イベントの取得: 状態コード 403 で要求が失敗しました | Zendesk | 統合を構成している Zendesk ユーザーが Zendesk 管理者でなくなったか、Zendesk ライセンスがサポートされていません。 | コネクタを管理者 (Zendesk 管理ポータルから) に構成した Zendesk ユーザーをアップグレードするか、[ここで](https://learn.microsoft.com/ja-jp/defender-cloud-apps/connect-zendesk#prerequisites)チェックして、Zendesk ライセンスがサポートされているかどうかを確認します。 |

### アプリを接続した後に不足しているアクティビティのトラブルシューティング

アプリを接続した後に期待されるアクティビティが表示されない場合は、次のチェックを使用して、データを使用できる場所と追加の構成が必要かどうかを判断します。

**1. コネクタが正常であることを確認** する アプリ コネクタが正常に接続されていること、および構成の警告やアクセス許可の問題がないことを確認します。

**2. インジェスト遅延の期待を確認する** 一部のコネクタでは、アクティビティが表示されるまでの待機時間が予想されます。 不足しているアクティビティを問題として扱う前に、コネクタに文書化されたインジェスト遅延があるかどうかを検証します。

**3. コネクタがアクティビティ インジェストをサポートしていることを確認** する コネクタがアクティビティ収集をサポートしているかどうかを確認します。 コネクタごとにサポートされているアクティビティの一覧については、「 [アプリを接続して可視性と制御を取得する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#users-and-activities)」を参照してください。

**4. コネクタ固有のアクティビティ オプションを確認** する 選択可能なアクティビティの種類をサポートするコネクタについては、必要なオプションが有効になっていることを確認します。 たとえば、サインイン アクティビティを調査している場合は、関連するサインイン データを収集するようにコネクタが構成されていることを確認します。

**5. スコープ付き展開の設定を確認する** スコープ付きデプロイが有効になっている場合は、アクティビティを実行しているアカウントが現在のスコープの展開規則に含まれていることを確認します。 除外されたユーザー、グループ、またはアプリによって生成されたアクティビティは取り込まれません。 また、特に異なる識別子形式が使用されている場合に、接続されたアプリケーションでアカウント識別子が正しく一致しているかどうかを確認します。

**6. 予想されるログ記録画面を検証**する アクティビティの種類に応じて、次の表に示す適切なソースにイベントが表示されるかどうかをチェックします。

| イベント | ソース |
| --- | --- |
| Defender for Cloud Apps のポリシー管理の変更 | Microsoft Defender for Cloud Apps アクティビティ ログ |
| Microsoft Entra のサインイン イベント | Microsoft Entra のサインイン ログ |
| ID 関連の調査データ | Advanced Hunting の ID 情報テーブル |

**7. データが見つからないと結論する前にフィルターを適用** する 次のようなフィルターを使用します。

- 時間範囲
- ユーザーまたは管理者
- アクティビティの種類
- アプリまたはワークロード

**8. 既知のスコープの制限事項を確認** します。一部のアクティビティは、すべてのログ画面で完全に表されていない可能性があります。 あるソースからイベントが見つからない場合は、そのアクティビティが別のソースで使用可能として文書化されているかどうかを確認します。

重要

アクティビティがないからといって、必ずしもコネクタの障害を意味するわけではありません。 まず、アクティビティがDefender for Cloud Apps、Microsoft Entra ログ、Microsoft 365 監査ログ、または高度なハンティングで想定されているかどうかを確認します。

#### さらに調査する

次の場合にさらに調査します。

- コネクタは正常な状態を示しますが、サポートされているログ記録画面に予期されるデータは表示されません。
- 必須のアクティビティ オプションはオンになっていますが、妥当な検証期間が経過してもイベントは存在しません。
- 同じアクティビティの種類は、複数のチェックで一貫して使用できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-cloud-discovery"} -->
## クラウド検出エラーのトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-cloud-discovery
- Service: defender-for-cloud-apps
- Article date: 2025-02-19
- Summary: この記事では、クラウド検出で頻繁に発生するエラーと、それぞれの解決策に関する推奨事項の一覧を示します。

この記事では、それぞれのクラウド検出エラーと解決に関する推奨事項の一覧を示します。

検出を設定した後でも、お客様はコンプライアンス標準を満たすためにオペレーティング システムを強化し続ける可能性があります。 ただし、このアクションにより、コンテナー化サービス自体に干渉する可能性があります。

### Microsoft Defender for Endpoint の統合エラー

Microsoft Defender for EndpointをDefender for Cloud Appsと統合し、統合の結果が表示されない場合。

| 問題 | 解決策 |
| --- | --- |
| **Defender で管理されるエンドポイント レポートが** 一覧に表示されない | 接続しているデバイスがバージョン 1809 以降Windows 10であり、データにアクセスできるようになるまでに必要な 2 時間待っていることを確認します。 |
| **検出レポートが空である** | エンドポイント デバイスが転送プロキシの背後にある場合は、ログ コレクターを使用して転送プロキシからログを送信できます |

### ログ解析エラー

ガバナンス ログを使用して、クラウド検出ログの処理を追跡できます。 この記事では、そこで表示できるエラーごとに実行される解決アクションについて説明します。

#### ガバナンス ログ エラー

| エラー | 説明 | 解決策 |
| --- | --- | --- |
| サポートされていないファイルの種類 | アップロードされたファイルは有効なログ ファイルではありません (画像ファイルなど)。 | ファイアウォールまたはプロキシから直接エクスポートされた **テキスト**、 **zip**、または **gzip** ファイルをアップロードします。 |
| ログ形式が一致しない | アップロードしたログ形式は、このデータ ソースの予想されるログ形式と一致しませんでした。 | 1. ログが破損していないことを確認します。  2. ログをアップロード ページに表示されているサンプル形式と比較して一致させます。 |
| トランザクションが 90 日を超えています | すべてのトランザクションは 90 日以上経過しており、無視されています。 | 最近のイベントを含む新しいログをエクスポートし、再アップロードします。 |
| カタログ化されたクラウド アプリへのトランザクションなし | 認識されたクラウド アプリへのトランザクションはログに見つかりません。 | ログに送信トラフィック情報が含まれていることを確認します。 |
| サポートされていないログの種類 | **Data source = Other (unsupported)** を選択すると、ログは解析されません。 代わりに、レビューのためにDefender for Cloud Apps技術チームに送信されます。 | Defender for Cloud Apps技術チームは、各データ ソースごとに専用のパーサーを構築します。 最も一般的なデータ ソースは [既にサポートされています](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)。 サポートされていないデータ ソースの各アップロードはレビューされ、新しいデータ ソース パーサーのパイプラインに追加されます。 新しいパーサー通知は、Defender for Cloud Apps [リリース ノート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/release-notes)の一部として発行されます。 |

### ログ コレクターのエラー

[ログ コレクター診断スクリプト](https://github.com/microsoft/Microsoft-Defender-for-Cloud-Apps/tree/main/Sample%20scripts/Log-Collector-Diag-Script)を使用すると、ログと診断データの収集と圧縮が自動化され、Linux (Docker/Podman) 上のログ コレクター コンテナーのトラブルシューティングが行われ、ワークフローの効率が向上します。 サポートに問い合わせる必要がある場合は、スクリプトを実行し、生成されたログ バンドルを共有して、ケースの解決を高速化します。

| 問題 | 解決策 |
| --- | --- |
| FTP 経由でログ コレクターに接続できませんでした | 1. SSH 資格情報ではなく、FTP 資格情報を使用していることを確認します。 2. 使用している FTP クライアントが SFTP (セキュア ファイル転送プロトコル) に設定されていないことを確認します。 |
| コレクター構成の更新に失敗しました | 1. 最新のアクセス トークンを入力したことを確認します。 2. ファイアウォールで、ログ コレクターがポート 443 で送信トラフィックを開始することを許可されていることを確認します。 |
| コレクターに送信されたログがポータルに表示されない | 1. Governance ログに失敗した解析タスクがあるかどうかを確認します。  その場合は、上記のログ解析エラー テーブルでエラーのトラブルシューティングを行います。 2. そうでない場合は、ポータルでデータ ソースとログ コレクターの構成をチェックします。  a. [ログ コレクタ] ページで、データ ソースが正しいログ コレクタにリンクされていることを確認します。  3. オンプレミスのログ コレクター マシンのローカル構成を確認します。  a. SSH 経由でログ コレクターにログインし、collector\_config ユーティリティを実行します。 b. ファイアウォールまたはプロキシが、定義したプロトコル (Syslog/TCP、Syslog/UDP、または FTP) を使用してログ コレクターにログを送信していること、および正しいポートとディレクトリに送信していることを確認します。 c. マシンで netstat を実行し、ファイアウォールまたはプロキシからの着信接続を受け取っていることを確認します  4. ログ コレクターがポート 443 で送信トラフィックを開始することを許可されていることを確認します。 |
| ログ コレクターの状態: 作成済み | ログ コレクターの展開が完了していません。 デプロイ ガイドに従って、オンプレミスのデプロイ手順を完了します。 |
| ログ コレクターの状態: 切断済み | この問題が発生した場合は、リンクされたデータ ソースから過去 24 時間以内にデータが受信されていないことを意味します。 Microsoft Defender for Cloud Appsサポートに問い合わせ、調査のためにログ ファイルを提供してください。 チームはログを分析して、最後の同期が発生したタイミングと切断の原因を特定します。 |
| 最新のコレクターイメージの取得に失敗しました | Docker のデプロイ中にこのエラーが発生した場合は、ホストに十分なメモリがない可能性があります。 これをチェックするには、ホストで次のコマンドを実行します: `docker pull mcr.microsoft.com/mcas/logcollector`。 このエラーが返された場合: `failed to register layer: Error processing tar file(exist status 1): write /opt/jdk/jdk1.8.0_152/src.zip: no space left on device` ホスト コンピューター管理者に連絡して、空き領域を増やしてください。 |

### Discovery ダッシュボードのエラー

| 問題 | 解決策 |
| --- | --- |
| 検出データがアップロードされ、正常に解析されましたが、クラウド検出ダッシュボードは空に見えます | ダッシュボードは、ログに含まれていないデータでフィルター処理されるため、表示するデータがない可能性があります。 クラウド検出ダッシュボードでフィルターを変更して、さまざまな種類のデータを表示して結果を表示してみてください。 |

[ログ コレクター診断スクリプト](https://github.com/microsoft/Microsoft-Defender-for-Cloud-Apps/tree/main/Sample%20scripts/Log-Collector-Diag-Script)を使用すると、ログと診断データの収集と圧縮が自動化され、Linux (Docker/Podman) 上のログ コレクター コンテナーのトラブルシューティングが行われ、ワークフローの効率が向上します。 サポートに問い合わせる必要がある場合は、スクリプトを実行し、生成されたログ バンドルを共有して、ケースの解決を高速化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-content-inspection"} -->
## コンテンツ検査エラーのトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-content-inspection
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: この記事では、コンテンツ検査の状態とその意味の一覧を示します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

この記事では、コンテンツ検査の状態とその意味の一覧を示します。

### コンテンツ検査の状態

テーブルには、各コンテンツ検査の状態とその説明が一覧表示されます。

| コンテンツ検査の状態 | 説明 |
| --- | --- |
| 完了 | コンテンツ検査が正常に完了しました。 |
| 該当なし | コンテンツの検査は、このファイルには適用されませんでした。 この状態は、ポリシーがこのファイルのコンテンツ検査を必要としないか、ファイルの種類がサポートされていないために表示される可能性があります。 |
| 保留中 | ファイルは現在、コンテンツ検査キューにあります。 |
| 失敗: ダウンロード エラー | Microsoft Defender for Cloud Apps検査のためにファイルをダウンロードできませんでした。 |
| 失敗: ファイルが暗号化されている | ファイルの暗号化を解除できませんでした。 [ [保護されたファイルの検査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/content-inspection#content-inspection-for-protected-files) ] 設定がアクティブで、ファイル ポリシーで [ **保護されたファイルの検査** ] チェック ボックスがオンになっている場合、この状態は予期され、無視しても問題ありません。 |
| 失敗: ファイルが破損しています | ファイルは何らかの方法で破損しており、検査できませんでした。 |
| 失敗: 内部エラー | ファイルを検査しようとしたときに、不明な問題が発生しました。 |
| 失敗: ファイル サイズを超えました | ファイルの最大ファイル サイズが 30 MB を超えました。 |
| 失敗: ファイルが長すぎて部分的にスキャンされました | ファイルが最大 100 万文字を超えました。 スキャンされたコンテンツの部分では、関連するポリシーの一致が適用されました。 |
| 失敗: ファイル アクセスが拒否されました | ファイルはクラウドの外部にあり、Defender for Cloud Appsからアクセスできませんでした。 |
| 失敗: ファイルが削除されました | ファイルがクラウドに存在しなくなり、検査できませんでした。 |
| 失敗: サポートされていないファイルの種類 | Defender for Cloud Appsは、このファイルの種類に対してコンテンツ検査を実行できません。 この状態は、ファイルの種類がサポートされていないか、ファイルが実際に想定されるファイルの種類の形式でないために表示される場合があります。 |

注:

スキャン状態にダッシュが表示される場合は、ファイルがスキャン対象のキューに登録されていないことを意味します。 コンテンツ検査 [ポリシーの](https://learn.microsoft.com/ja-jp/defender-cloud-apps/data-protection-policies) 設定については、「ファイル ポリシー」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-proxy"} -->
## 管理者のアクセスとセッション制御のトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy
- Service: defender-for-cloud-apps
- Article date: 2026-08-07
- Summary: この記事では、管理者がMicrosoft Defender for Cloud Appsで発生する一般的なアクセスとセッション制御の問題をトラブルシューティングする方法について説明します。

この記事では、Microsoft Defender for Cloud Apps管理者が経験した一般的なアクセスとセッション制御の問題を調査して解決する方法に関するガイダンスを提供します。

注:

プロキシ機能に関連するトラブルシューティングは、 [Microsoft Edge でブラウザー内保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)用に構成されていないセッションにのみ関連します。

### 最小要件を確認する

トラブルシューティングを開始する前に、環境がアクセスとセッション制御に関する次の最小一般的な要件を満たしていることを確認してください。

| 要件 | 説明 |
| --- | --- |
| **ライセンス** | Microsoft Defender for Cloud Appsの有効な[ライセンス](https://aka.ms/M365EnterprisePlans)があることを確認します。 |
| **シングル サインオン (SSO)** | アプリは、サポートされている SSO ソリューションのいずれかで構成する必要があります。  - SAML 2.0 または OpenID Connect 2.0 を使用する Microsoft Entra ID - SAML 2.0 を使用した Microsoft 以外の IdP |
| **ブラウザのサポート** | セッション コントロールは、次のブラウザーの最新バージョンのブラウザー ベースのセッションで使用できます。 - Microsoft Edge- グーグルクローム- Mozilla Firefox- アップルサファリ Microsoft Edge のブラウザー内保護には、仕事用プロファイルでサインインしたユーザーなど、特定の要件もあります。 詳細については、「 [ブラウザー内保護の要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#in-browser-protection-requirements)」を参照してください。 |
| **ダウンタイム** | Defender for Cloud Appsでは、コンポーネントが正しく機能していないなど、サービスの中断が発生した場合に適用する既定の動作を定義できます。 たとえば、通常のポリシー制御を適用できない場合は、機密性の高いコンテンツに対してユーザーがアクションを実行できないように (ブロック) するか、バイパス (許可) するかを選択できます。 システムのダウンタイム時の既定の動作を構成するには、Microsoft Defender XDR で **[設定]**&gt;**[条件付きアクセス アプリ制御]**&gt;**[既定の動作]**&gt;**[アクセスを許可]** または **[アクセスをブロック]** の順に移動します。 |

#### ブラウザー内保護の要件

[Microsoft Edge でブラウザー内保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を使用していて、リバース プロキシによって引き続き提供されている場合は、次の追加要件を満たしていることを確認してください。

- **この機能は、Defender設定で有効になっています**。 詳細については、「 [ブラウザー内の保護設定を構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#configure-in-browser-protection-settings)」を参照してください。
- **ユーザーが対象とするすべてのポリシーは、Microsoft Edge for Businessでサポートされています**。 ユーザーが、Microsoft Edge for Businessでサポート*されていない*別のポリシーによって提供される場合は、常にリバース プロキシによって処理されます。 詳細については、「 [ブラウザー内保護の要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#in-browser-protection-requirements)」を参照してください。
- **サポートされている**オペレーティング システム、ID プラットフォーム、Edge バージョンなど、サポートされているプラットフォームを使用しています。 詳細については、「 [ブラウザー内保護の要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#in-browser-protection-requirements)」を参照してください。

### 管理者のトラブルシューティングに関する問題のリファレンス

次の表を使用して、トラブルシューティングしようとしている問題を見つけます。

| 案件の種類 | 問題 |
| --- | --- |
| 予期せぬウェブサイトブロック | アクセスをブロックしたポリシーやコントロールを特定しましょう |
| ネットワーク条件の問題 | ブラウザー ページに移動するときのネットワーク エラーサインインが遅いネットワーク条件に関するその他の考慮事項 |
| デバイス識別の問題 | Intune 準拠デバイスまたは Microsoft Entra ハイブリッド参加デバイスの誤認識クライアント証明書が想定どおりに表示されないクライアント証明書が想定どおりに表示されないサインインのたびにクライアント証明書の選択画面が表示されるデバイス識別に関するその他の考慮事項 |
| アプリのオンボード時の問題 | アプリが条件付きアクセス アプリ制御アプリ ページに表示されないアプリの状態: セットアップを続行ネイティブ アプリのコントロールを構成できない要求セッション制御オプションが表示される |
| アクセス ポリシーとセッション ポリシーを作成するときの問題 | 条件付きアクセス ポリシーでは、条件付きアクセス アプリ制御オプションが表示されませんポリシーを作成するときのエラー メッセージ: アプリが条件付きアクセス アプリ制御でデプロイされていませんアプリのセッション ポリシーを作成できない検査方法: データ分類サービスを選択できない[アクション: 保護] を選択できないアプリのオンボードに関するその他の考慮事項 |
| 管理表示ツール バーを使用して診断とトラブルシューティングを行う | プロキシ セッションをバイパスするセッションを記録するアプリのドメインを追加する |

### 予期しないウェブサイトブロックのトラブルシューティング

ユーザーが「 **このウェブサイトがあなたの組織によってブロックされている」**と表示された場合、まず条件付きアクセスアプリコントロールがそのブロックを強制したかどうかを確認しましょう:

- リバースプロキシセッションでは、アプリのURLに `*.mcas.ms`、 `*.mcas-gov.us`、または `*.mcas-gov.ms` の接尾辞が付けられます。 詳細は「 [プロキシURLのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy-url)」をご覧ください。
- ブラウザ内保護機能により、Microsoft EdgeはURLを変更する代わりにアドレスバーにロックアイコンを表示します。 詳細については、[Microsoft Edge for Businessのブラウザ内保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)をご覧ください。

もしどちらの指標も存在せず、ウェブサイトやドメイン全体がブロックされている場合、ブロックは非**承認**とマークされ、Defender for Endpointによって強制されているアプリから起因している可能性があります。 詳細については、[Defender for Endpointを使ったGovern発見アプリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)をご覧ください。

ブロックを引き起こした条件付きアクセスアプリコントロールポリシーを特定するには:

1. Microsoft Entraのサインインログで、影響を受けたサインインを開いて条件**付きアクセス**の詳細を確認してください。 条件付きアクセスポリシーを特定し、 **条件付きアクセスアプリコントロールのセッション** コントロールを適用します。 詳細については、「 [サインインログで適用された条件付きアクセスポリシーを見る](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/how-to-view-applied-conditional-access-policies)」をご覧ください。
2. https://security.microsoft.com/cloudapps/activity-logの Microsoft Defender ポータルの**アクティビティログ**ページで、影響を受けたユーザー、アプリ、ブロックの時間で絞り込みます。 ブロックされたアクティビティを開いて、一致するアクセスまたはセッションポリシーを特定してください。 詳細については、「[Defender for Cloud Appsのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)調査」をご覧ください。
3. マッチしたポリシーのユーザー、アプリ、デバイスタグ、位置情報、その他の条件を確認してください。 条件付きアクセスアプリ制御が有効なすべてのアプリには、アクセスまたはセッションポリシー(アプリフィルターなし)が適用されます。
4. もしブロックの説明が見当たらないポリシーがあれば、サービス中断の **デフォルト挙動** 設定を確認してください。 ブロック **アクセス** の設定で、通常のポリシー強制ができない場合にセッションをブロックできます。
5. プロキシが問題を引き起こしているか確認するには、 管理者ビューのツールバー で「 **Bypass experience**」を選択してください。 バイパスでアクセスが回復する場合は、執行を再有効にする前にポリシー条件を確認してください。 また、セッションを録画してMicrosoft サポートに診断情報を提供することも可能です。

### ネットワーク条件の問題

ネットワーク条件に関する一般的な問題は次のとおりです。

- ブラウザー ページに移動するときのネットワーク エラー
- サインインが遅い
- その他の考慮事項

#### ブラウザー ページに移動するときのネットワーク エラー

アプリのDefender for Cloud Appsアクセスとセッション制御を最初に設定する場合、発生する可能性のある一般的なネットワーク エラーは次のとおりです。*このサイトはセキュリティで保護されておらず*、*インターネット接続がありません*。 これらのメッセージは、一般的なネットワーク構成エラーを示している可能性があります。

**推奨される手順**

1. 環境に関連するAzure IP アドレスと DNS 名を使用して、Defender for Cloud Appsで動作するようにファイアウォールを構成します。

    1. **Defender for Cloud Apps データ センター**の次の IP アドレスと DNS 名に[送信ポート 443](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements#access-and-session-controls) を追加します。
    2. デバイスとブラウザー セッションを再起動する
    3. サインインが期待どおりに機能していることを確認する
2. ブラウザーのインターネット オプションで TLS 1.2 を有効にします。 以下に例を示します。

    | ブラウザー | 手順 |
    | --- | --- |
    | **Microsoft Internet エクスプローラー** | 1. インターネットエクスプローラーを開く2. **[ツール**&gt;**Internet Options**&gt;**Advance** タブを選択します3. [**セキュリティ**] で、[**TLS 1.2**] を選択します4. [ **適用**] を選択し、[ **OK] を選択します**5. ブラウザーを再起動し、アプリにアクセスできることを確認する |
    | **Microsoft Edge/Edge Chromium** | 1. タスク バーから検索を開き、[インターネット オプション] を検索します2. **[インターネット オプション] を選択します**3. [**セキュリティ**] で、[**TLS 1.2**] を選択します4. [ **適用**] を選択し、[ **OK] を選択します**5. ブラウザーを再起動し、アプリにアクセスできることを確認する |
    | **Google Chrome** | 1. Google Chrome を開く2. 右上の [**その他**] (3 つの垂直ドット) &gt;**Settings** を選択します3. 下部にある [詳細設定] を選択**します**。4. [**システム] で**、[**プロキシ設定を開く**] を選択します5. [**詳細設定**] タブの [**セキュリティ**] で、[**TLS 1.2**] を選択します6. **[OK] を選択します**7. ブラウザーを再起動し、アプリにアクセスできることを確認する |
    | **Mozilla Firefox** | 1. Mozilla Firefox を開く2. アドレス バーで、"about:config" を検索します3. [検索] ボックスで、"TLS" を検索します4. **security.tls.version.min** のエントリをダブルクリックします5. 整数値を 3 に設定して、TLS 1.2 を必須の最小バージョンとして強制します6. **[保存] を選択します** (値ボックスの右側にマークチェック)7. ブラウザーを再起動し、アプリにアクセスできることを確認する |
    | **Safari** | Safari バージョン 7 以降を使用している場合、TLS 1.2 は自動的に有効になります |

Defender for Cloud Appsは、トランスポート層セキュリティ (TLS) プロトコル 1.2 以降を使用して、クラス最高の暗号化を提供します。

- TLS 1.2 以降をサポートしていないネイティブ クライアント アプリとブラウザーは、セッション制御で構成されている場合はアクセスできません。
- TLS 1.1 以降を使用する SaaS アプリは、Defender for Cloud Appsで構成されている場合、TLS 1.2 以降を使用するようにブラウザーに表示されます。

ヒント

セッション コントロールは、任意のオペレーティング システム上の任意の主要なプラットフォーム上の任意のブラウザーで動作するように構築されていますが、Microsoft Edge、Google Chrome、Mozilla Firefox、または Apple Safari の最新バージョンをサポートしています。 モバイル アプリまたはデスクトップ アプリに対するアクセスをブロックまたは許可したい場合があります。

#### サインインが遅い

プロキシ チェーンと nonce の処理は、サインインのパフォーマンス低下を招く可能性がある一般的な問題です。

**推奨される手順**

サインイン中に速度低下の原因となっている可能性のある要因を削除するように環境を構成します。 たとえば、ファイアウォールまたは転送プロキシ チェーンが構成されている場合、2 つ以上のプロキシ サーバーを接続して目的のページに移動します。 また、速度低下に影響を与えるその他の外部要因もあります。

1. 環境内でプロキシ チェーンが発生しているかどうかを特定します。
2. 可能な限り、転送プロキシを削除します。

一部のアプリでは、再生攻撃を防ぐために、認証中に nonce ハッシュを使用します。 既定では、Defender for Cloud Appsは、アプリが nonce を使用することを前提としています。 使用しているアプリで nonce が使用されていない場合は、Defender for Cloud Appsでこのアプリの nonce 処理を無効にします。

1. Defender ポータルで、[**設定]**&gt;**[クラウド アプリ**] を選択します。
2. [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
3. アプリの一覧で、構成しているアプリが表示される行で、行の末尾にある 3 つのドットを選択し、アプリの **[編集** ] を選択します。
4. **Nonce-handling** を選択してセクションを展開し、次に **Enable nonce handling** をオフにします。
5. アプリからサインアウトし、すべてのブラウザー セッションを閉じます。
6. ブラウザーを再起動し、もう一度アプリにサインインします。 サインインが期待どおりに機能していることを確認します。

#### ネットワーク条件に関するその他の考慮事項

ネットワーク条件のトラブルシューティング中に、Defender for Cloud Apps プロキシに関する次の注意事項も考慮してください。

- **セッションが別のデータ センターにルーティングされているかどうかを確認**します。Defender for Cloud Appsは、位置情報を使用してパフォーマンスを最適化するために世界中Azureデータ センターを使用します。

    つまり、トラフィック パターンとその場所に応じて、ユーザーのセッションがリージョン外でホストされる可能性があります。 ただし、プライバシーを保護するために、セッション データはこれらのデータ センターに格納されません。
- **プロキシ のパフォーマンス**: パフォーマンス ベースラインの派生は、Defender for Cloud Apps プロキシの外部にある次のような多くの要因によって異なります。

    - このプロキシと直列に接続されている他のプロキシまたはゲートウェイは何ですか
    - ユーザーがどこから来ているか
    - ターゲット リソースが存在する場所
    - ページ上の特定の要求

    一般に、どのプロキシでも待機時間が追加されます。 Defender for Cloud Apps プロキシの利点は次のとおりです。

    - Azure ドメイン コントローラーのグローバル可用性を使用して、ユーザーを最も近いノードに地理的に移動し、ラウンドトリップ距離を短縮します。 Azure のドメイン コントローラーは、世界でもほとんど類を見ない規模で地理的に展開されています。
    - Microsoft Entra の条件付きアクセスとの統合により、すべてのユーザーのすべてのセッションを対象にするのではなく、プロキシする必要があるセッションだけを当社のサービスにルーティングできます。

### デバイス識別の問題

Defender for Cloud Appsには、デバイスの管理状態を識別するための次のオプションが用意されています。

- Microsoft Intune コンプライアンス
- ドメイン参加済みのハイブリッド Microsoft Entra
- クライアント証明書

詳細については、「 [条件付きアクセス アプリ制御を使用した ID で管理されるデバイス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/conditional-access-app-control-identity)」を参照してください。

一般的なデバイス識別に関する問題は次のとおりです。

- Intune 準拠デバイスまたは Microsoft Entra ハイブリッド参加デバイスの誤認識
- クライアント証明書が想定どおりに表示されない
- サインインのたびにクライアント証明書の選択画面が表示される
- その他の考慮事項

#### 誤って識別された Intune 準拠デバイスまたは Microsoft Entra ハイブリッド参加済みデバイス

Microsoft Entra条件付きアクセスを使用すると、Intune 準拠の Microsoft Entraハイブリッド参加済みデバイス情報をDefender for Cloud Appsに直接渡すことができます。 Defender for Cloud Appsで、アクセス ポリシーまたはセッション ポリシーのフィルターとしてデバイスの状態を使用します。

詳細については、「[Microsoft Entra ID でのデバイス管理の概要](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/overview)」を参照してください。

**推奨される手順**

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。
2. [ **条件付きアクセス アプリ制御**] で、[ **デバイス ID**] を選択します。 このページには、Defender for Cloud Appsで使用できるデバイス識別オプションが表示されます。
3. **Intune 準拠のデバイス ID** と**ハイブリッド参加済み ID Microsoft Entra**それぞれについては、[**構成の表示**] を選択し、サービスが設定されていることを確認します。 サービスはそれぞれMicrosoft Entra ID と Intune から自動的に同期されます。
4. **デバイス タグ** フィルターが**ハイブリッド Azure AD 参加**済み、**Intune 準拠**、またはその両方と等しいアクセスポリシーまたはセッション ポリシーを作成します。
5. ブラウザーで、ポリシー フィルターに応じて、Microsoft Entra ハイブリッド参加済みまたは Intune 準拠のデバイスにサインインします。
6. これらのデバイスのアクティビティがログに記録されていることを確認してください。 Defender for Cloud Apps の **[アクティビティ ログ]** ページで、ポリシー フィルターに基づく [\[Hybrid Azure AD Join を使用した\]](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters) または **[Intune に準拠している]**、あるいは両方に等しい **[デバイス タグ]** を**フィルター処理**します。
7. アクティビティがDefender for Cloud Appsアクティビティ ログに入力されていない場合は、Microsoft Entra ID に移動し、次の手順を実行します。

    1. **監視**&gt;**サインイン**で、ログにサインイン アクティビティが記録されていることを確認します。
    2. ログインしたデバイスに関連するログ エントリを選択します。
    3. [**詳細**] ウィンドウの [**デバイス情報**] タブで、デバイスが**マネージド** (ハイブリッド Azure AD 参加済み) または **[準拠** (Intune 準拠)] であることを確認します。

        どちらの状態も確認できない場合は、別のログ エントリを試すか、デバイス データが Microsoft Entra ID で正しく構成されていることを確認します。
    4. 条件付きアクセスの場合、一部のブラウザーでは拡張機能のインストールなど、追加の構成が必要になる場合があります。 詳細については、「 [条件付きアクセス ブラウザーのサポート](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-conditional-access-conditions#supported-browsers)」を参照してください。
    5. それでも **[サインイン**] ページにデバイス情報が表示されない場合は、Microsoft Entra ID のサポート チケットを開きます。

#### クライアント証明書の要求が想定通りに表示されない

デバイス識別メカニズムは、クライアント証明書を使用して関連するデバイスからの認証を要求できます。 PEM 証明書形式でフォーマットされた X.509 ルート証明機関または中間証明機関 (CA) 証明書をアップロードできます。

証明書には CA の公開キーが含まれている必要があります。この公開キーは、セッション中に提示されたクライアント証明書の署名に使用されます。 詳細については、「[Microsoft Entraを使用せずにデバイス管理を確認する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/conditional-access-app-control-identity#check-for-device-management-without-microsoft-entra)」を参照してください。

**推奨される手順**

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。
2. [ **条件付きアクセス アプリ制御**] で、[ **デバイス ID**] を選択します。 このページには、Defender for Cloud Appsで使用できるデバイス識別オプションが表示されます。
3. X.509 ルートまたは中間 CA 証明書をアップロードしたことを確認します。 証明機関の署名に使用する CA 証明書をアップロードする必要があります。
4. **[デバイス タグ]** フィルターが **[有効なクライアント証明書**] と等しいアクセスポリシーまたはセッション ポリシーを作成します。
5. クライアント証明書が次の条件を満たしていることを確認してください。

    - PKCS #12 ファイル形式 (通常は *.p12* または *.pfx* ファイル拡張子) を使用してデプロイされます
    - テストに使用しているデバイスのデバイス ストアではなく、ユーザー ストアにインストールされている
6. ブラウザー セッションを再起動します。
7. 保護されたアプリにログインする場合:

    - 次の URL 構文にリダイレクトされていることを確認します。 `<https://*.managed.access-control.cas.ms/aad_login>`
    - iOS を使用している場合は、Safari ブラウザーを使用していることを確認してください。
    - Firefox を使用している場合は、 [Firefox 独自の証明書ストアにも証明書を追加する](https://www.jscape.com/blog/firefox-client-certificate)必要があります。 他のすべてのブラウザーでは、同じ既定の証明書ストアが使用されます。
8. ブラウザーでクライアント証明書のプロンプトが表示されることを検証します。

    表示されない場合は、別のブラウザーを試してください。 ほとんどの主要なブラウザーでは、クライアント証明書のチェックの実行がサポートされています。 ただし、モバイル アプリとデスクトップ アプリでは、多くの場合、このチェックをサポートしていないため、これらのアプリの認証に影響を与える可能性がある組み込みのブラウザーが使用されます。
9. これらのデバイスのアクティビティがログに記録されていることを確認してください。 Defender for Cloud Appsの **[アクティビティ ログ**] ページで、[[デバイス タグ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)] に **[有効なクライアント証明書**] と等しい**フィルター**を追加します。
10. それでもプロンプトが表示されない場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support) を開き、次の情報を含めます。

    - 問題が発生したブラウザーまたはネイティブ アプリの詳細
    - オペレーティング システムのバージョン (iOS/Android/Windows 10 など)
    - プロンプトが Microsoft Edge Chromiumで動作しているかどうかを説明する

#### サインインのたびにクライアント証明書の確認を求められる

新しいタブを開いた後にクライアント証明書がポップアップ表示される場合は、 **インターネット オプション**内に非表示になっている設定が原因である可能性があります。 ブラウザーで設定を確認します。 以下に例を示します。

**Microsoft Internet Explorer 内**:

1. [インターネット エクスプローラー] を開き、[**ツール**] &gt;**[インターネット オプション]**&gt; [**Advanced**] タブを選択します。
2. [**セキュリティ**] で、[**証明書が 1 つだけ存在する場合はクライアント証明書の選択を求めない**] を選択&gt; [**適用**&gt;OK] を選択**します**。
3. ブラウザーを再起動し、追加のプロンプトなしでアプリにアクセスできることを確認します。

**Microsoft Edge / Edge Chromium では**:

1. タスク バーから検索を開き、 *インターネット オプション*を検索します。
2. [**インターネット オプション**&gt;**セキュリティ**&gt;**ローカル イントラネット**&gt;**レベルのカスタマイズ**] を選択します。
3. **その他**&gt;**証明書が 1 つしか存在しない場合はクライアント証明書の選択を求めない** で、**無効** を選択します。
4. **OK**&gt;**適用**&gt;**OK** を選択します。
5. ブラウザーを再起動し、追加のプロンプトなしでアプリにアクセスできることを確認します。

#### デバイス識別に関するその他の考慮事項

デバイス識別のトラブルシューティング中に、クライアント証明書の証明書失効を要求できます。

CA によって失効した証明書は、信頼されなくなりました。 このオプションを選択すると、すべての証明書が CRL プロトコルを渡す必要があります。 クライアント証明書に CRL エンドポイントが含まれていない場合は、マネージド デバイスから接続できません。

### アプリのオンボード時の問題

Microsoft Entra ID アプリは、条件付きアクセスとセッション制御のDefender for Cloud Appsに自動的にオンボードされます。 カタログ アプリとカスタム アプリの両方を含め、Microsoft 以外の IdP アプリを手動でオンボードする必要があります。

詳細については、以下を参照してください:

- [Microsoft IdP 以外のカタログ アプリの条件付きアクセス アプリ制御を展開する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp)
- [Microsoft IdP 以外のカスタム アプリの条件付きアクセス アプリ制御をデプロイする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)

アプリのオンボード中に発生する可能性がある一般的なシナリオは次のとおりです。

- アプリが **[アプリの条件付きアクセス制御アプリ** ] ページに表示されない
- アプリの状態: セットアップを続行する
- 組み込みアプリのコントロールを構成できない
- **要求セッション制御** オプションが表示される

#### アプリが条件付きアクセス アプリ制御アプリ ページに表示されない

Microsoft IdP 以外のアプリを条件付きアクセス アプリ制御にオンボードする場合、最終的なデプロイ手順は、エンド ユーザーがアプリに移動することです。 アプリが [設定] &gt;**[クラウド アプリ] &gt; [接続済みアプリ] &gt; [条件付きアクセス アプリ制御アプリ**] ページに表示されない場合は、このセクションの手順を実行します。

**推奨される手順**

1. アプリが次の条件付きアクセス アプリ制御の前提条件を満たしていることを確認します。

    - 有効なDefender for Cloud Apps ライセンスがあることを確認します。
    - 重複するアプリを作成します。
    - アプリで SAML プロトコルが使用されていることを確認します。
    - アプリが完全にオンボードされていることと、アプリの状態が **[接続済み**] であることを確認します。
2. 新しいシークレット モードを使用するか、もう一度サインインして、新しいブラウザー セッションでアプリに移動してください。

注:

Entra IDアプリは、アプリが少なくとも 1 つのポリシーで構成された後、またはアプリの仕様なしでユーザーがアプリにサインインした場合にのみ、**アプリの条件付きアクセス制御**アプリ ページに表示されます。

#### アプリの状態: セットアップを続行する

アプリの状態はさまざまであり、[ **設定の続行]**、[ **接続済**み]、[ **アクティビティなし]** を含めることができます。

Microsoft 以外の ID プロバイダー (IdP) 経由で接続されているアプリの場合、セットアップが完了していない場合は、アプリにアクセスすると、[ **セットアップの続行**] の状態のページが表示されます。 セットアップを完了するには、次の手順に従います。

**推奨される手順**

1. [ **セットアップの続行] を選択します**。
2. 次の記事を確認し、必要なすべての手順が完了していることを確認します。

    - [Microsoft IdP 以外のカタログ アプリの条件付きアクセス アプリ制御を展開する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp)
    - [Microsoft IdP 以外のカスタム アプリの条件付きアクセス アプリ制御をデプロイする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)

    次の手順に特に注意してください。

    1. 新しいカスタム SAML アプリを作成してください。 ギャラリー アプリでは使用できない可能性がある URL と SAML 属性を変更するには、このアプリが必要です。
    2. ID プロバイダーで、 *エンティティ ID* または *対象ユーザー*とも呼ばれる同じ識別子の再利用が許可されていない場合は、元のアプリの識別子を変更します。

#### 組み込みアプリのコントロールを構成できない

組み込みのアプリはヒューリスティックに検出でき、アクセス ポリシーを使用して監視またはブロックできます。 ネイティブ アプリのコントロールを構成するには、次の手順に従います。

**推奨される手順**

1. [アクセス ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)で、**クライアント アプリ** フィルターを追加し、**モバイルとデスクトップ**に等しく設定します。
2. **アクション** で、**ブロック** を選択します。
3. 必要に応じて、ユーザーがファイルをダウンロードできないときに受け取るブロック メッセージをカスタマイズします。 たとえば、このメッセージを [ *Web ブラウザーを使用してこのアプリにアクセスする必要があります] に*カスタマイズします。
4. コントロールが期待どおりに動作していることをテストして検証します。

#### *アプリが認識されないページが* 表示される

Defender for Cloud Appsは、クラウド アプリ カタログを通じて 31,000 を超えるアプリを認識できます。

Microsoft Entra SSO を使用して構成され、サポートされているアプリの 1 つではないカスタム アプリを使用している場合**は、アプリが認識されないページが表示されます**。 この問題を解決するには、アプリを条件付きアクセス アプリ制御で構成する必要があります。

**推奨される手順**

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。 [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
2. バナーで、[ **新しいアプリの表示**] を選択します。
3. 新しいアプリの一覧で、オンボードするアプリを見つけて、 **+** 記号を選択し、[ **追加**] を選択します。

    1. アプリが **カスタム** アプリか **標準** アプリかを選択します。
    2. ウィザードを続行し、構成するアプリに対して指定した **ユーザー定義ドメイン** が正しいことを確認します。
4. アプリが **[アプリの条件付きアクセス制御アプリ** ] ページに表示されることを確認します。

#### 要求セッション制御オプションが表示される

Microsoft IdP 以外のアプリをオンボードすると、[ **セッション制御の要求** ] オプションが表示される場合があります。 これは、カタログ アプリにのみすぐに使えるセッション コントロールがあるために発生します。 他のアプリの場合は、セルフオンボード プロセスを実行する必要があります。

[「Microsoft IdP 以外のカスタム アプリの条件付きアクセス アプリ制御を展開する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)」の手順に従います。

**推奨される手順**

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。
2. [ **アプリの条件付きアクセス制御**] で、[ **アプリのオンボード/メンテナンス**] を選択します。
3. アプリをオンボードするユーザーのプリンシパル名またはメールを入力し、[保存] を選択 **します**。
4. デプロイするアプリに移動します。 表示されるページは、アプリが認識されているかどうかによって異なります。 表示されるページに応じて、次のいずれかの操作を行います。

    - **認識されません**。 アプリを構成するように求める [アプリ *が認識されない* ] ページが表示されます。 次の手順を実行します。

        1. アプリを条件付きアクセス アプリ制御用にオンボードします。
        2. アプリのドメインを追加します。
        3. アプリの証明書をインストールします。
    - **認識済み**。 アプリが認識された場合は、アプリ構成プロセスを続行するように求めるオンボード ページが表示されます。

        アプリが正しく機能するために必要なすべてのドメインでアプリが構成されていることを確認し、アプリ ページに戻ります。

#### アプリのオンボードに関するその他の考慮事項

オンボーディング アプリのトラブルシューティングを行う際には、追加で考慮すべき点がいくつかあります。

- **Microsoft Entra条件付きアクセス ポリシー設定の違いを理解する: "監視のみ"、"ダウンロードをブロック"、および "カスタム ポリシーを使用する"**

    条件付きアクセス ポリシー Microsoft Entraでは、次の組み込みのDefender for Cloud Apps コントロールを構成できます。**監視のみ**および**ダウンロードをブロック**します。 これらの設定は、Microsoft Entra ID で構成されたクラウド アプリと条件に対して、Defender for Cloud Apps のプロキシ機能を適用し、強制します。

    より複雑なポリシーの場合は、[**カスタム ポリシーを使用**する] を選択します。これにより、Defender for Cloud Appsでアクセス ポリシーとセッション ポリシーを構成できます。
- **アクセス ポリシーの [モバイルとデスクトップ] クライアント アプリ フィルター オプションについて**

    Defender for Cloud Appsアクセス ポリシーでは、**クライアント アプリ** フィルターが **[モバイルとデスクトップ**] に設定されていない限り、結果のアクセス ポリシーはブラウザー セッションに適用されます。

    その理由は、誤ってユーザー セッションをプロキシすることを防ぐためです。これは、このフィルターを使用する副産物である可能性があります。

### アクセス ポリシーとセッション ポリシーを作成するときの問題

Defender for Cloud Appsでは、次の構成可能なポリシーが提供されます。

- [アクセス ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad): ブラウザー、モバイル、デスクトップ アプリへのアクセスを監視またはブロックするために使用されます。
- [セッション ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)。 ブラウザーでデータの侵入と流出のシナリオを防ぐための特定のアクションを監視、ブロック、および実行するために使用されます。

Defender for Cloud Appsでこれらのポリシーを使用するには、まず、Microsoft Entra条件付きアクセスでポリシーを構成してセッション制御を拡張する必要があります。

1. Microsoft Entra ポリシーの [**アクセス制御**] で、[**セッション**&gt;**条件付きアクセス アプリ制御を使用**する] を選択します。
2. 組み込みのポリシー (**[監視のみ]** または **[ダウンロードをブロックする**]) または [**カスタム ポリシーを使用して**Defender for Cloud Appsで高度なポリシーを設定する] を選択します。
3. 続行するには、**選択**を選択します。

これらのポリシーの構成中に発生する可能性がある一般的なシナリオは次のとおりです。

- 条件付きアクセス ポリシーでは、条件付きアクセス アプリ制御オプションが表示されません
- ポリシーを作成するときのエラー メッセージ: アプリが条件付きアクセス アプリ制御でデプロイされていません
- アプリのセッション ポリシーを作成できない
- **検査方法**: **データ分類サービス**を選択できない
- **[アクション**: **保護**] を選択できない

#### 条件付きアクセス ポリシーでは、条件付きアクセス アプリ制御オプションが表示されません

セッションを Defender for Cloud Apps にルーティングするには、Microsoft Entra の条件付きアクセス ポリシーを、条件付きアクセスのアプリ制御のセッション制御を含むように構成する必要があります。

**推奨される手順**

条件付きアクセス ポリシーに **Conditional Access App Control** オプションが表示されない場合は、Microsoft Entra ID P1 の有効なライセンスと、有効な Defender for Cloud Apps ライセンスがあることを確認してください。

#### ポリシーを作成するときのエラー メッセージ: アプリが条件付きアクセス アプリ制御でデプロイされていません

アクセス ポリシーまたはセッション ポリシーを作成するときに、次のエラー メッセージが表示される場合があります。 *アプリは条件付きアクセス アプリ制御でデプロイされていません*。 このエラーは、アプリが、条件付きアクセス アプリ制御用にオンボードされていない Microsoft 以外の IdP アプリであることを示します。

**推奨される手順**

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。 [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
2. [ **アプリが接続されていない**] というメッセージが表示される場合は、次のガイドを使用してアプリをデプロイします。

    - [条件付きアクセス アプリ制御用に Microsoft 以外の IdP カタログ アプリをオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp)
    - [条件付きアクセス アプリ制御用に Microsoft IdP 以外のカスタム アプリをオンボードする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)

アプリのデプロイ中に問題が発生した場合は、「アプリの オンボード時の問題」を参照してください。

#### アプリのセッション ポリシーを作成できない

条件付きアクセス アプリ制御用に Microsoft 以外の IdP アプリをオンボードした後、[ **条件付きアクセス アプリ制御アプリ** ] ページに、[ **セッション制御の要求**] オプションが表示される場合があります。

注:

[カタログ アプリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-featured-idp) には、すぐに使えるセッション コントロールがあります。 他の Microsoft IdP 以外のアプリの場合は、自己オンボード プロセスを実行する必要があります。 **推奨される手順**

1. アプリをセッション コントロールにデプロイします。 詳細については、「 [条件付きアクセス アプリ制御用の Microsoft IdP 以外のカスタム アプリのオンボード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-any-app-idp)」を参照してください。
2. セッション ポリシーを作成し、[ **アプリ** ] フィルターを選択します。
3. アプリがドロップダウン リストに表示されていることを確認します。

#### 検査方法: データ分類サービスを選択できない

セッション ポリシーでは、 **コントロール ファイルのダウンロード (検査あり)** セッション制御の種類を使用する場合、 **データ分類サービス** の検査方法を使用して、ファイルをリアルタイムでスキャンし、構成した条件のいずれかに一致する機密性の高いコンテンツを検出できます。

**データ分類サービス**の検査方法を使用できない場合は、次の手順を使用して問題を調査します。

**推奨される手順**

1. **[セッション コントロールの種類**] が [**ファイルのダウンロードを制御する (検査あり)]** に設定されていることを確認します。

    注:

    **データ分類サービス**の検査方法は、**コントロール ファイルのダウンロード (検査あり)** オプションでのみ使用できます。
2. **データ分類サービス**機能が[リージョン](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)で使用できるかどうかを判断します。

    - この機能がリージョンで使用できない場合は、 **組み込みの DLP** 検査方法を使用します。
    - この機能が地域で利用可能であっても、 **データ分類サービス** の検査方法が表示されない場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開きます。

#### [アクション: 保護] を選択できない

セッション ポリシーでは、 **コントロール ファイルのダウンロード (検査あり)** セッション制御の種類を使用する場合、[ **監視** ] アクションと [ **ブロック** ] アクションに加えて、[ **保護** ] アクションを指定できます。 このアクションを使用すると、条件、コンテンツ検査、またはその両方に基づいてファイルにアクセス許可を暗号化または適用するオプションを使用して、ファイルのダウンロードを許可できます。

**[保護**] アクションを使用できない場合は、次の手順を使用して問題を調査します。

**推奨される手順**

1. **[保護**] アクションが使用できない場合、または灰色表示されている場合は、Microsoft Purview ライセンスがあることを確認します。 詳細については、「[Microsoft Purview Information Protection統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。
2. **Protect** アクションは利用可能なのに、適切なラベルが表示されない場合。

    1. Defender for Cloud Appsで、メニュー バーの [設定] アイコン &gt;**Microsoft Information Protection**を選択し、統合が有効になっていることを確認します。
    2. Office ラベルの場合、Microsoft Purview ポータルで、[ **統合ラベル付け** ] が選択されていることを確認します。

### 管理表示ツール バーを使用して診断とトラブルシューティングを行う

**管理表示**ツール バーは画面の下部にあり、管理者ユーザーが条件付きアクセス アプリ制御に関する問題を診断してトラブルシューティングするためのツールを提供します。

**[管理ビュー**] ツール バーを表示するには、Defender ポータル設定の **[アプリのオンボーディング/ メンテナンス**] リストに特定の管理者ユーザー アカウントを追加する必要があります。

**アプリのオンボード/メンテナンスの一覧にユーザーを追加するには**:

1. Microsoft Defender XDR で、**設定**&gt;**クラウド アプリ**を選択します。
2. 下にスクロールし、[ **アプリの条件付きアクセス制御**] で [ **アプリのオンボード/メンテナンス**] を選択します。
3. 追加する管理者ユーザーのプリンシパル名またはメール アドレスを入力します。
4. [ **これらのユーザーがプロキシされたセッション内からアプリの条件付きアクセス制御をバイパスできるようにする** ] オプションを選択し、[保存] を選択 **します**。

    以下に例を示します。

    [Image: アプリのオンボード/メンテナンス設定のスクリーンショット。]

次に、一覧に表示されているユーザーの 1 人が、管理者であるサポートされているアプリで新しいセッションを開始すると、ブラウザーの下部に **[管理 表示**] ツール バーが表示されます。

たとえば、次の図は、ブラウザーで OneNote を使用しているときに、ブラウザー ウィンドウの下部に **管理者ビュー** ツール バーが表示されていることを示しています。

[Image: 管理 ビュー ツール バーのスクリーンショット。]

次のセクションでは、**管理表示**ツール バーを使用してテストとトラブルシューティングを行う方法について説明します。

#### テスト モード

管理者ユーザーは、最新のリリースがすべてのテナントに完全にロールアウトされる前に、今後のプロキシバグ修正をテストすることをお勧めします。 リリース サイクルを高速化するために、Microsoft サポート チームにバグ修正に関するフィードバックを提供してください。

テスト モードの場合、バグ修正で提供されるすべての変更に対して、管理者ユーザーのみが公開されます。 他のユーザーに影響はありません。

- テスト モードを有効にするには、[**管理 表示**] ツール バーで [**テスト モード**] を選択します。
- テストが完了したら、[ **テスト モードの終了** ] を選択して通常の機能に戻ります。

#### プロキシ セッションをバイパスする

Edge 以外のブラウザーを使用していて、アプリケーションへのアクセスまたは読み込みが困難な場合は、プロキシなしでアプリケーションを実行して、条件付きアクセス プロキシに問題があるかどうかを確認できます。

プロキシをバイパスするには、**管理ビュー** ツール バーで[**バイパス エクスペリエンス**]を選択します。 URL にサフィックスが付いていないことにメモして、セッションがバイパスされていることを確認します。

条件付きアクセス プロキシは、次のセッションで再び使用されます。

詳細については、「[条件付きアクセス アプリ制御のMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)」と「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。

#### 2 番目のサインイン ("2 番目のログイン" とも呼ばれます)

一部のアプリケーションには、サインインするための複数のディープ リンクがあります。 アプリ設定でサインイン リンクを定義しない限り、ユーザーはサインイン時に認識されないページにリダイレクトされ、アクセスがブロックされる可能性があります。

Microsoft Entra ID などの IdP 間の統合は、アプリのサインインを傍受してリダイレクトすることに基づいています。 つまり、2 回目のサインインをトリガーしないと、ブラウザーのサインインを直接制御することはできません。 2 回目のサインインをトリガーするには、その目的に特化した 2 つ目のサインイン URL を使用する必要があります。

アプリが nonce を使用する場合、2 回目のサインインはユーザーに意識されない形で行われるか、または再度サインインするよう求められます。

エンド ユーザーに対して透過的でない場合は、2 番目のサインイン URL をアプリ設定に追加します。

**[設定] &gt; [クラウド アプリ] &gt; [接続済みアプリ&gt;条件付きアクセス アプリ制御アプリ**] に移動します

関連するアプリを選択し、3 つのドットを選択します。

[ **アプリの編集] \[詳細なログイン構成] を選択します**。

エラー ページで説明されているように、2 つ目のサインイン URL を追加します。

アプリで nonce が使用されていないと確信している場合は、「 [サインインの速度が低下](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy)する」で説明されているようにアプリの設定を編集することで、これを無効にすることができます。

#### セッションを記録する

セッション記録を Microsoft サポート エンジニアに送信することで、問題の根本原因分析を支援することができます。 **管理表示**ツール バーを使用して、セッションを記録します。

注:

すべての個人データは記録から削除されます。

**セッションを記録するには**:

1. **[管理表示**] ツール バーで、[**セッションの記録**] を選択します。 メッセージが表示されたら、[ **続行** ] を選択して条項に同意します。 以下に例を示します。

    [Image: セッション記録のプライバシーに関する声明ダイアログのスクリーンショット。]
2. セッションのシミュレートを開始するために必要な場合は、アプリにサインインします。
3. シナリオの記録を完了したら、**管理表示**ツール バーで [**記録の停止**] を選択してください。

**記録されたセッションを表示するには**:

記録が完了したら、管理表示ツール バーから [**セッションの記録**] を選択して、記録されたセッション**を表示**します。 過去 48 時間の記録されたセッションの一覧が表示されます。 以下に例を示します。

[Image: セッション記録のスクリーンショット。]

録音を管理するには、ファイルを選択し、必要に応じて **[削除** ] または [ **ダウンロード** ] を選択します。 以下に例を示します。

[Image: 記録のダウンロードまたは削除のスクリーンショット。]

#### アプリのドメインを追加する

適切なドメインをアプリに関連付けると、Defender for Cloud Appsはポリシーと監査アクティビティを適用できます。

たとえば、関連付けられているドメインのファイルのダウンロードをブロックするポリシーを構成した場合、そのドメインからのアプリによるファイルのダウンロードはブロックされます。 ただし、アプリに関連付けられていないドメインからのアプリによるファイルのダウンロードはブロックされず、アクティビティ ログでアクションは監査されません。

管理者がプロキシされたアプリで認識されないドメインを参照した場合、そのDefender for Cloud Appsは同じアプリやその他のアプリの一部とは見なされません。**認識されないドメイン** メッセージが表示され、次回保護されるようにドメインを追加するよう管理者に求められます。 このような場合、管理者がドメインを追加したくない場合は、アクションは必要ありません。

注:

Defender for Cloud Appsは、シームレスなユーザー エクスペリエンスを確保するために、アプリに関連付けられていないドメインにサフィックスを追加します。

**アプリのドメインを追加するには**:

1. ブラウザーでアプリを開き、Defender for Cloud Apps **管理 [表示] ツール バー**が画面に表示されます。
2. **[管理 ビュー] ツール バーで**、[**検出されたドメイン**] を選択します。
3. [ **検出されたドメイン** ] ウィンドウで、一覧表示されているドメイン名をメモするか、一覧を .csv ファイルとしてエクスポートします。

    [ **検出されたドメイン** ] ウィンドウには、アプリに関連付けられていないすべてのドメインの一覧が表示されます。 ドメイン名は完全修飾ドメイン名です。
4. Microsoft Defender XDR で、 **設定**&gt;**クラウド アプリ**&gt;**接続されたアプリ**&gt;**条件付きアクセス アプリ制御アプリ**を選択します。
5. 一覧内でアプリを探します。 右側のオプション メニューを選択し、[アプリの **編集**] を選択します。
6. [ **ユーザー定義ドメイン** ] フィールドに、このアプリに関連付けるドメインを入力します。

    - アプリで既に構成されているドメインの一覧を表示するには、[アプリ **ドメインの表示** ] リンクを選択します。
    - ドメインを追加する場合は、特定のドメインを追加するか、アスタリスク (\*\*\*\*\*ワイルドカードを使用して複数のドメインを一度に使用するかを検討してください。

        たとえば、 `sub1.contoso.com`、`sub2.contoso.com` は、特定のドメインの例です。 これらのドメインと他の兄弟ドメインの両方を一度に追加するには、 `*.contoso.com`を使用します。

詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-proxy-end-users"} -->
## エンド ユーザーのアクセスとセッション制御のトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy-end-users
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: この記事では、エンド ユーザーがMicrosoft Defender for Cloud Appsで発生する一般的なアクセスとセッション制御の問題をトラブルシューティングする方法について説明します。

この記事では、Microsoft Defender for Cloud Apps管理者に、エンド ユーザーが経験する一般的なアクセスとセッション制御の問題を調査して解決する方法に関するガイダンスを提供します。

### 最小要件を確認する

トラブルシューティングを開始する前に、環境がアクセスとセッション制御に関する次の最小一般的な要件を満たしていることを確認してください。

| 要件 | 説明 |
| --- | --- |
| **ライセンス** | Microsoft Defender for Cloud Appsの有効な[ライセンス](https://aka.ms/M365EnterprisePlans)があることを確認します。 |
| **シングル サインオン (SSO)** | アプリは、サポートされているシングル サインオン (SSO) ソリューションのいずれかで構成する必要があります。  - SAML 2.0 または OpenID Connect 2.0 を使用する Microsoft Entra ID - SAML 2.0 を使用した Microsoft 以外の IdP |
| **ブラウザのサポート** | セッション コントロールは、次のブラウザーの最新バージョンのブラウザー ベースのセッションで使用できます。 - Microsoft Edge- グーグルクローム- Mozilla Firefox- Apple Safari Microsoft Edge のブラウザー内保護には、仕事用プロファイルでサインインしたユーザーなど、特定の要件もあります。 詳細については、「 [ブラウザー内保護の要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection#in-browser-protection-requirements)」を参照してください。 |
| **ダウンタイム** | Defender for Cloud Appsでは、コンポーネントが正しく機能していないなど、サービスの中断が発生した場合に適用する既定の動作を定義できます。 たとえば、通常のポリシー制御を適用できない場合に、機密性の高い可能性があるコンテンツに対してユーザーがアクションを実行することを強化 (ブロック) またはバイパス (許可) することを選択できます。 システムのダウンタイム時の既定の動作を構成するには、Microsoft Defender XDR で **[設定]**&gt;**[条件付きアクセス アプリ制御]**&gt;**[既定の動作]**&gt;**[アクセスを許可]** または **[アクセスをブロック]** の順に移動します。 |

### ユーザー監視ページが表示されない

Defender for Cloud Appsを介してユーザーをルーティングする場合は、セッションが監視されていることをユーザーに通知できます。 既定では、ユーザー監視ページが有効になっています。

このセクションでは、ユーザー監視ページが有効になっていても期待どおりに表示されない場合に実行することをお勧めするトラブルシューティング手順について説明します。

**推奨される手順**

1. Microsoft Defender ポータルで、**設定**&gt;**Cloud Apps** を選択します。
2. [ **条件付きアクセス アプリの制御**] で、[ **ユーザーの監視**] を選択します。 このページには、Defender for Cloud Appsで使用できるユーザー監視オプションが表示されます。 以下に例を示します。

    [Image: ユーザー監視オプションのスクリーンショット。]
3. [アクティビティが **監視されていることをユーザーに通知** する] オプションが選択されていることを確認します。
4. 既定のメッセージを使用するか、カスタム メッセージを指定するかを選択します。

    | メッセージの種類 | 詳細 |
    | --- | --- |
    | **Default** | **ヘッダー**:[アプリ名がここに表示されます] へのアクセスが監視されます**本文**:セキュリティ強化のため、お客様の組織では、[アプリ名がここに表示されます] に監視モードでアクセスできます。 アクセスは Web ブラウザーからのみ使用できます。 |
    | **Custom** | **ヘッダー**:このボックスを使用して、監視対象のユーザーに通知するカスタム見出しを指定します。**本文**:このボックスを使用して、質問に問い合わせるユーザーなど、ユーザーのその他のカスタム情報を追加し、プレーン テキスト、リッチ テキスト、ハイパーリンクなどの入力をサポートします。 |
5. [ **プレビュー** ] を選択して、アプリにアクセスする前に表示されるユーザー監視ページを確認します。
6. [**保存**] を選択します。

### Microsoft 以外の ID プロバイダーからアプリにアクセスできない

Microsoft 以外の ID プロバイダーからアプリにサインインした後にエンド ユーザーが一般的なエラーを受け取った場合は、Microsoft IdP 以外の構成を検証します。

**推奨される手順**

1. Microsoft Defender ポータルで、**設定**&gt;**Cloud Apps** を選択します。
2. [ **接続済みアプリ**] で、[ **条件付きアクセス アプリ制御アプリ**] を選択します。
3. アプリの一覧で、アクセスできないアプリが表示される行で、行の末尾にある 3 つのドットを選択し、[ **アプリの編集**] を選択します。
4. アップロードされた SAML 証明書が正しいことを検証します。

    1. アプリ構成で有効な SSO URL が提供されていることを確認します。
    2. カスタム アプリの属性と値が ID プロバイダー設定に反映されていることを検証します。

    以下に例を示します。

    [Image: [SAML 情報] ページのスクリーンショット] 。.
5. それでもアプリにアクセスできない場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開きます。

### [問題が発生しました] ページが表示される

プロキシセッション中に、[ **問題が発生** しました] ページが表示されることがあります。 これは、次の場合に発生する可能性があります。

- ユーザーがしばらく操作しなかった後にログインする
- ブラウザーの更新とページの読み込みに予想より長い時間がかかる
- Microsoft 以外の IdP アプリが正しく構成されていません

**推奨される手順**

1. エンド ユーザーが Microsoft IdP 以外を使用して構成されているアプリにアクセスしようとしている場合は、「 Microsoft 以外の IdP からアプリにアクセスできない 」と「 [アプリの状態: セットアップを続行](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#app-status-continue-setup)する」を参照してください。
2. エンド ユーザーがこのページに予期せず到達した場合は、次の操作を行います。

    1. ブラウザー セッションを再起動します。
    2. ブラウザーから履歴、Cookie、キャッシュをクリアします。

### クリップボードのアクションまたはファイル コントロールがブロックされていない

データ流出や侵入のシナリオを防ぐために、切り取り、コピー、貼り付け、ダウンロード、アップロード、印刷などのファイル コントロールなどのクリップボード操作をブロックする機能が必要です。

この機能により、企業はエンド ユーザーのセキュリティと生産性のバランスを取ります。 これらの機能で問題が発生している場合は、次の手順を使用して問題を調査します。

**推奨される手順**

セッションがプロキシされている場合は、次の手順を使用してポリシーを確認します。

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**アクティビティ ログ**] を選択します。
2. 詳細フィルターを使用し、[ **適用されたアクション** ] を選択し、その値を **[ブロック]** に設定します。
3. ブロックされたファイル アクティビティがあることを確認します。

    1. アクティビティがある場合は、アクティビティをクリックしてアクティビティ ドロワーを展開します。
    2. アクティビティ ドロワーの [ **全般** ] タブで、[一致するポリシー] リンクを選択して、適用したポリシーが存在することを確認します。
    3. ポリシーが表示されない場合は、「 [アクセス ポリシーとセッション ポリシーを作成するときの問題](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#issues-when-creating-access-and-session-policies)」を参照してください。
    4. **既定の動作が原因でアクセスがブロック/許可**されている場合、これはシステムがダウンしており、既定の動作が適用されたことを示します。

        1. 既定の動作を変更するには、Microsoft Defender ポータルで **[設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 次**に、[条件付きアクセス アプリ制御**] で [**既定の動作**] を選択し、既定の動作を **[アクセスの許可] または [** **ブロック]** に設定します。
        2. [Microsoft 365 管理ポータル](https://admin.microsoft.com/AdminPortal/Home?#/servicehealth)に移動し、システムのダウンタイムに関する通知を監視します。
4. ブロックされたアクティビティが表示されない場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開きます。

### ダウンロードが保護されていない

エンド ユーザーとして、アンマネージド デバイスに機密データをダウンロードすることが必要になる場合があります。 これらのシナリオでは、Microsoft Purview Information Protectionを使用してドキュメントを保護できます。

エンド ユーザーがドキュメントを正常に暗号化できない場合は、次の手順を使用して問題を調査します。

**推奨される手順**

1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**アクティビティ ログ**] を選択します。
2. 高度なフィルターを使用し、[ **適用されたアクション** ] を選択し、その値を **Protected** に設定します。
3. ブロックされたファイル アクティビティがあることを確認します。

    1. アクティビティがある場合は、アクティビティをクリックしてアクティビティ ドロワーを展開します
    2. アクティビティ ドロワーの [ **全般** ] タブで、[一致するポリシー] リンクを選択して、適用したポリシーが存在することを確認します。
    3. ポリシーが表示されない場合は、「 [アクセス ポリシーとセッション ポリシーを作成するときの問題](https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy#issues-when-creating-access-and-session-policies)」を参照してください。
    4. **既定の動作が原因でアクセスがブロック/許可**されている場合、これはシステムがダウンしており、既定の動作が適用されたことを示します。

        1. 既定の動作を変更するには、Microsoft Defender ポータルで **[設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 次**に、[条件付きアクセス アプリ制御**] で [**既定の動作**] を選択し、既定の動作を **[アクセスの許可] または [** **ブロック]** に設定します。
        2. [Microsoft 365 Service Health ダッシュボード](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/health-dashboard-overview)に移動し、システムのダウンタイムに関する通知を監視します。
    5. 秘密度ラベルまたはカスタムアクセス許可を使用してファイルを保護する場合は、アクティビティの **説明**で、ファイル拡張子が次のサポートされているファイルの種類のいずれかであることを確認します。

        - **Word**: docm、docx、dotm、dotx
        - **Excel**: xlam、xlsm、xlsx、xltx
        - **PowerPoint**: potm、potx、ppsx、ppsm、pptm、pptx
        - **PDF**（統合ラベルが有効な場合）

    ファイルの種類がサポートされていない場合は、セッション ポリシーで、 **ネイティブ保護でサポートされていないファイル、またはネイティブ保護が失敗したファイルのダウンロードをブロックする**を選択できます。
4. ブロックされたアクティビティが表示されない場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開きます。

### サフィックス付きアプリの特定の URL に移動し、汎用ページにランディングする

一部のシナリオでは、リンクに移動すると、ユーザーがリンクの完全なパスではなく、アプリのホーム ページにランディングする可能性があります。

ヒント

Defender for Cloud Appsは、コンテキストの損失を受けることがわかっているアプリの一覧を保持します。 詳細については、「 [コンテキスト損失の制限事項](https://learn.microsoft.com/ja-jp/defender-cloud-apps/caac-known-issues#context-loss-limitations)」を参照してください。

**推奨される手順**

Microsoft Edge 以外のブラウザーを使用していて、ユーザーがリンクの完全なパスではなくアプリのホーム ページに移動する場合は、元の URL に `.mcas.ms` を追加して問題を解決します。

たとえば、元の URL が次の場合です。

`https://www.github.com/organization/threads/threadnumber`に変更します。 `https://www.github.com.mcas.ms/organization/threads/threadnumber`

Microsoft Edge ユーザーはブラウザー内保護の恩恵を受け、リバース プロキシにリダイレクトされず、 `.mcas.ms` サフィックスを追加する必要はありません。 コンテキストの損失が発生しているアプリの場合は、 [サポート チケット](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開きます。

### ダウンロードをブロックすると、PDF プレビューがブロックされます

PDF ファイルをプレビューまたは印刷するときに、アプリによってファイルのダウンロードが開始される場合があります。 これにより、ダウンロードがブロックされ、環境からデータが漏洩しないように、Defender for Cloud Appsが介入します。

たとえば、Outlook Web Access (OWA) のダウンロードをブロックするセッション ポリシーを作成した場合、PDF ファイルのプレビューまたは印刷がブロックされ、次のようなメッセージが表示されることがあります。

[Image: [ブロックされたダウンロード] メッセージのスクリーンショット。]

プレビューを許可するには、Exchange 管理者が次の手順を実行する必要があります。

1. [Exchange Online PowerShell モジュールをダウンロードします](https://www.powershellgallery.com/packages/ExchangeOnlineManagement/2.0.4)。
2. モジュールに接続します。 詳細については、「[Exchange Online PowerShell への接続](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell#connect-to-exchange-online-powershell-using-mfa-and-modern-authentication)」を参照してください。
3. Exchange Online PowerShell に接続したら、[Set-OwaMailboxPolicy](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-owamailboxpolicy) コマンドレットを使用して、ポリシーのパラメーターを更新します。

    ```powershell
    Set-OwaMailboxPolicy -Identity OwaMailboxPolicy-Default -DirectFileAccessOnPrivateComputersEnabled $false -DirectFileAccessOnPublicComputersEnabled $false
    ```

    注:

    **OwaMailboxPolicy-Default** ポリシーは、Exchange Onlineの既定の OWA ポリシー名です。 一部のお客様は、別の名前で追加の OWA ポリシーを展開したり、カスタム OWA ポリシーを作成したりしている可能性があります。 複数の OWA ポリシーがある場合は、特定のユーザーに適用される可能性があります。 したがって、完全に網羅されるように、それらも更新する必要があります。
4. これらのパラメーターが設定されたら、PDF ファイルと、ダウンロードをブロックするように構成されたセッション ポリシーを使用して、OWA でテストを実行します。 [ **ダウンロード** ] オプションはドロップダウンから削除され、ファイルをプレビューできます。 以下に例を示します。

    [Image: PDF プレビューがブロックされていないスクリーンショット。]

### 同様のサイト警告が表示される

悪意のあるアクターは、他のサイトの URL に似た URL を作成して、ユーザーを偽装し、別のサイトを閲覧していると思い込ますことができます。 一部のブラウザーでは、この動作を検出しようとして、URL にアクセスする前またはアクセスをブロックする前にユーザーに警告します。

まれに、セッション制御下のユーザーは、疑わしいサイト アクセスを示すメッセージをブラウザーから受信します。 その理由は、ブラウザーがサフィックス付きドメイン (例: `.mcas.ms`) を疑わしいものとして扱うことです。

このメッセージは Chrome ユーザーに対してのみ表示されます。Microsoft Edge ユーザーは、リバース プロキシ アーキテクチャを使用せずにブラウザー内保護を利用できます。 以下に例を示します。

[Image: Chrome での同様のサイト警告のスクリーンショット。]

このようなメッセージが表示される場合は、Microsoft のサポートに問い合わせて、関連するブラウザー ベンダーに対処してください。

### ユーザーが mcas.ms リンクをクリックすると、Entra ID のログイン画面が表示される

攻撃者は、信頼されたドメインにつながるように見える URL を作成できますが、実際にはユーザーを悪意のあるサイトにリダイレクトできます。 セッション/サフィックス ベースのソリューションによって保護されているユーザーの場合、攻撃者は、mcas.ms サフィックスを悪意のある URL に追加し、そのような URL が安全であるという前提を利用して、コントロールをバイパスしようとする可能性があります。

これを軽減するために、Microsoft Defender for Cloud Appsは、有効なセッション コンテキストがない mcas.ms URL を認証のためにEntra IDにリダイレクトし、このような悪用を効果的にブロックします。

ただし、コンテキストのない正当な mcas.ms URL が存在する可能性があります。たとえば、ユーザーが古いブラウザー ブックマークをクリックした場合などです。 このような場合、ユーザーは最初にEntra IDにリダイレクトされます。 ID プロバイダー (IdP) がEntra IDされていない場合は、続行するには、mcas.ms サフィックスを手動で削除する必要があります。

### アプリのトラブルシューティングに関するその他の考慮事項

アプリのトラブルシューティングを行う場合は、次の点を考慮する必要があります。

- **最新のブラウザーのセッション コントロールのサポート**Defender for Cloud Appsセッション コントロールには、Chromiumに基づく新しい Microsoft Edge ブラウザーのサポートが含まれるようになりました。 最新バージョンのインターネット エクスプローラーと旧バージョンの Microsoft Edge は引き続きサポートされますが、サポートは制限されており、新しい Microsoft Edge ブラウザーの使用をお勧めします。
- **セッション コントロールでの保護の制限** **"protect"** アクションでの Co-Auth ラベル付けは、Defender for Cloud Apps のセッション コントロールではサポートされていません。 詳細については、「 [秘密度ラベルで暗号化されたファイルの共同編集を有効にする](https://learn.microsoft.com/ja-jp/purview/sensitivity-labels-coauthoring#if-you-need-to-disable-this-feature)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-proxy-url"} -->
## トラブルシューティング - mcas.ms、mcas-gov.us、または mcas-gov.ms とは - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-proxy-url
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: Microsoft Defender for Cloud Appsおよび条件付きアクセス アプリ制御で使用される 'mcas.ms'、'mcas-gov.us'、および 'mcas-gov.ms' URL サフィックスについて説明します。

この記事では、Microsoft Defender for Cloud Appsおよび条件付きアクセス アプリ制御で使用される`mcas.ms`、`mcas-gov.us`、`mcas-gov.ms` URL サフィックスについて説明します。

### システムは、`*.mcas.ms`、`*.mcas-gov.us`、または `*.mcas-gov.ms` の新しいドメイン ネーム システム (DNS) エントリ、または証明書が生成されたことを検出しましたが、Defender for Cloud Apps は使用していません

これは通常の動作であり、Microsoft Edge 以外のブラウザーで Defender for Cloud Apps がご利用の環境を保護していることに起因するものです。 organizationがDefender for Cloud Appsを使用していない場合でも、ある環境からサイトまたはサービスにアクセスし、Microsoft Edge 以外のブラウザーを使用すると、アクセスを保護するために URL が書き換えられます。

たとえば、Contoso は、Defender for Cloud Appsによって提供される条件付きアクセス アプリ制御を使用してその環境を保護します。 Contoso ユーザーが Google Chrome から `fabrikam.com` にアクセスすると、ユーザーは自動的に `fabrikam.com.mcas.ms`にリダイレクトされます。 その結果、Fabrikam のフィッシング チームには、 `fabrikam.com.mcas.ms`の新しい DNS エントリと証明書が表示されます。

そのため、Fabrikam は実際にはDefender for Cloud Appsを使用していませんが、Contoso が行うため、DNS エントリまたは証明書が表示されます。

注:

透明度ログには、次のドメインも表示される場合があります。

- `*.admin-rs-mcas.ms`
- `*.rs-mcas.ms`
- `*.admin-rs-mcas-df.ms`
- `*.rs-mcas-df.ms`
- `*.admin-mcas.ms`
- `*.mcas.ms`
- `*.admin-mcas-df.ms`
- `*.mcas-df.ms`
- `*.admin-mcas-gov.us`
- `*.mcas-gov.us`
- `*.admin-mcas-gov-df.us`
- `*.mcas-gov-df.us`
- `*.admin-mcas-gov.ms`
- `*.mcas-gov.ms`
- `*.admin-mcas-gov-df.ms`
- `*.mcas-gov-df.ms`

### URL に `*.mcas.ms`、 `*.mcas-gov.us`、または `*.mcas-gov.ms` が表示される理由は次のとおりです。

この種の URL は想定されており、organizationがビジネス クリティカルなデータを保護するために追加のセキュリティ制御を適用することを示します。

これを行うには、organizationのクラウド環境を保護するためのソリューションであるDefender for Cloud Appsを使用して、関連するすべての URL と、使用するクラウド アプリに関連する Cookie を置き換えます。

そのため、Salesforce、SharePoint Online、AWS などのクラウド アプリにアクセスしようとすると、その URL のサフィックスに `.mcas.ms`、 `.mcas-gov.us`、または `.mcas-gov.ms` が付いていることがわかります。 たとえば、XYZ アプリを使用する場合、 `XYZ.com` から `XYZ.com.mcas.ms`への変更を表示するために使用する URL。

URL が置換パターンのいずれか 1 つと完全に一致しない場合（たとえば、`<app_site>.com` が `<app_site>.com.mcas.ms` に置き換えられない場合）や、そのほか懸念事項がある場合は、IT 部門にお問い合わせください。

**myurl.com.mcas.ms** など、ビジネス アプリに関連付けられている URL の残りの部分が認識されない場合は、問題をさらに調査し、潜在的なセキュリティ リスクを回避するために URL のブロックを検討することをお勧めします。

注:

Microsoft Edge ユーザーはブラウザー内保護の恩恵を受け、リバース プロキシにリダイレクトされません。 アクセスとセッションがDefender for Cloud Appsによって保護されている場合でも、URL は Microsoft Edge で元の構文を保持します。 詳細については、「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/troubleshooting-siem"} -->
## SIEM 統合のトラブルシューティング - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/troubleshooting-siem
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: この記事では、SIEM をDefender for Cloud Appsに接続するときに発生する可能性のある問題の一覧を示し、それぞれの解決策を示します。

この記事では、SIEM をDefender for Cloud Appsに接続するときに発生する可能性のある問題の一覧と、考えられる解決策について説明します。

### Defender for Cloud Apps SIEM エージェントで欠落しているアクティビティ イベントを復元する

続行する前に、[Defender for Cloud Apps ライセンス](https://aka.ms/M365EnterprisePlans)で構成しようとしている SIEM 統合がサポートされていることをチェックします。

SIEM エージェントを介したアクティビティ配信に関する問題に関するシステム アラートを受け取った場合は、次の手順に従って、問題の期間内にアクティビティ イベントを回復します。 これらの手順では、並列で実行され、アクティビティ イベントを SIEM に再送信する新しい Recovery SIEM エージェントを設定する方法について説明します。

注:

復旧プロセスは、システム アラートで説明されている期間内にすべてのアクティビティ イベントを再送信します。 SIEM にこの期間のアクティビティ イベントが既に含まれている場合は、この復旧後に重複したイベントが発生します。

#### 手順 1 – 既存のエージェントと並行して新しい SIEM エージェントを構成する

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **SIEM エージェント**] を選択します。 次 [に、\[新しい SIEM エージェントの追加](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)] を選択し、ウィザードを使用して SIEM への接続の詳細を構成します。 たとえば、次の構成で新しい SIEM エージェントを作成できます。

    - **プロトコル**:TCP
    - **リモート ホスト**: ポートをリッスンできる任意のデバイス。 たとえば、簡単な解決策は、エージェントと同じデバイスを使用し、リモート ホスト IP アドレスを 127.0.0.1 に設定することです。
    - **ポート**: リモート ホスト デバイスでリッスンできる任意のポート

    注:

    このエージェントは既存のエージェントと並行して実行する必要があるため、ネットワーク構成が同一ではない可能性があります。
3. ウィザードで、 **アクティビティのみを** 含むようにデータ型を構成し、元の SIEM エージェントで使用されたのと同じアクティビティ フィルターを適用します (存在する場合)。
4. 設定を保存します。
5. 生成されたトークンを使用して新しいエージェントを実行します。

#### 手順 2 – SIEM への正常なデータ配信を検証する

構成を検証するには、次の手順に従います。

1. SIEM に接続し、構成した新しい SIEM エージェントから新しいデータが受信されたことをチェックします。

    注:

    エージェントは、アラートが発生した問題の期間内にのみアクティビティを送信します。
2. SIEM によってデータが受信されない場合は、新しい SIEM エージェント デバイスで、アクティビティを転送するように構成したポートをリッスンして、エージェントから SIEM にデータが送信されているかどうかを確認してください。 たとえば、 `netcat -l <port>` を実行します。ここで、 `<port>` は前に構成したポート番号です。

    注:

    `ncat`を使用している場合は、必ず ipv4 フラグ `-4`を指定してください。
3. エージェントによってデータが送信されていても SIEM によって受信されない場合は、SIEM エージェント ログをチェックします。 "接続拒否" メッセージが表示される場合は、SIEM エージェントが TLS 1.2 以降を使用するように構成されていることを確認してください。

#### 手順 3 – Recovery SIEM エージェントを削除する

1. 復旧 SIEM エージェントは、データの送信を自動的に停止し、終了日に達すると無効になります。
2. 復旧 SIEM エージェントによって新しいデータが送信されていないことを SIEM で検証します。
3. デバイスでのエージェントの実行を停止します。
4. ポータルで、[SIEM エージェント] ページに移動し、復旧 SIEM エージェントを削除します。
5. 元の SIEM エージェントがまだ正常に実行されていることを確認します。

### 一般的なトラブルシューティング

Microsoft Defender for Cloud Appsの SIEM エージェントの状態が**接続エラー**または**切断**されていないことを確認し、エージェント通知がないことを確認します。 接続が 2 時間以上停止している場合、状態は接続エラーとして表示 **されます** 。 接続が 12 時間以上停止している場合、状態は **[切断** ] に変わります。

エージェントの実行中に cmd プロンプトに次のいずれかのエラーが表示される場合は、次の手順を使用して問題を修復します。

| エラー | 説明 | 解決策 |
| --- | --- | --- |
| ブートストラップ中の一般的なエラー | エージェントのブートストラップ中に予期しないエラーが発生しました。 | サポートに問い合わせてください。 |
| 重大なエラーが多すぎます | コンソールの接続中に発生した重大なエラーが多すぎます。 シャットダウンしています。 | サポートに問い合わせてください。 |
| 無効なトークン | 指定されたトークンが無効です。 | 適切なトークンをコピーしていることを確認します。 上記のプロセスを使用してトークンを再生成できます。 |
| 無効なプロキシ アドレス | 指定されたプロキシ アドレスが無効です。 | 適切なプロキシとポートを入力したことを確認します。 |

エージェントを作成したら、Defender for Cloud Appsの SIEM エージェント ページをチェックします。 次のいずれかの **エージェント通知**が表示される場合は、次の手順を使用して問題を修復します。

| エラー | 説明 | 解決策 |
| --- | --- | --- |
| **内部エラーです** | SIEM エージェントで不明な問題が発生しました。 | サポートに問い合わせてください。 |
| **データ サーバー送信エラー** | TCP 経由で Syslog サーバーを使用している場合は、このエラーが発生する可能性があります。 SIEM エージェントは Syslog サーバーに接続できません。 このエラーが発生した場合、エージェントは修正されるまで新しいアクティビティのプルを停止します。 エラーが表示されなくなるまで、必ず修復手順に従ってください。 | 1. Syslog サーバーが適切に定義されていることを確認します。Defender for Cloud Apps UI で、前述のように SIEM エージェントを編集します。 サーバーの名前を正しく記述し、適切なポートを設定していることを確認します。 2. Syslog サーバーへの接続を確認する: ファイアウォールが通信をブロックしていないことを確認します。 |
| **データ サーバー接続エラー** | TCP 経由で Syslog サーバーを使用している場合は、このエラーが発生する可能性があります。 SIEM エージェントは Syslog サーバーに接続できません。 このエラーが発生した場合、エージェントは修正されるまで新しいアクティビティのプルを停止します。 エラーが表示されなくなるまで、必ず修復手順に従ってください。 | 1. Syslog サーバーが適切に定義されていることを確認します。Defender for Cloud Apps UI で、前述のように SIEM エージェントを編集します。 サーバーの名前を正しく記述し、適切なポートを設定していることを確認します。 2. Syslog サーバーへの接続を確認する: ファイアウォールが通信をブロックしていないことを確認します。 |
| **SIEM エージェント エラー** | SIEM エージェントが X 時間以上切断されている | Defender for Cloud Appsで SIEM 構成を変更していないことを確認します。 そうしないと、このエラーは、Defender for Cloud Appsと SIEM エージェントを実行しているコンピューターの間の接続の問題を示している可能性があります。 |
| **SIEM エージェント通知エラー** | SIEM エージェント通知転送エラーが SIEM エージェントから受信されました。 | このエラーは、SIEM エージェントと SIEM サーバー間の接続に関するエラーを受け取ったことを示します。 SIEM サーバーまたは SIEM エージェントを実行しているコンピューターをブロックするファイアウォールがないことを確認します。 また、SIEM サーバーの IP アドレスが変更されなかったことをチェックします。 Java ランタイム エンジン (JRE) 更新プログラム 291 以降をインストールしている場合は、「 新しいバージョンの Java に関する問題」の手順に従ってください。 |

### Java の新しいバージョンに関する問題

新しいバージョンの Java では、SIEM エージェントに問題が発生する可能性があります。 Java ランタイム エンジン (JRE) 更新プログラム 291 以降をインストールした場合は、次の手順に従います。

1. 管理者権限で開いた PowerShell プロンプトで、Java のインストール先の bin フォルダーに切り替えます。

    ```powershell
    cd "C:\Program Files (x86)\Java\jre1.8.0_291\bin"
    ```
2. 次の各Azure TLS 発行元 CA 証明書をダウンロードします。

    ```powershell
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2001%20-%20xsign.crt" -OutFile "$env:temp\azuretls01.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2002%20-%20xsign.crt" -OutFile "$env:temp\azuretls02.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2005%20-%20xsign.crt" -OutFile "$env:temp\azuretls05.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2006%20-%20xsign.crt" -OutFile "$env:temp\azuretls06.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2003%20-%20xsign.crt" -OutFile "$env:temp\azuretls03.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2004%20-%20xsign.crt" -OutFile "$env:temp\azuretls04.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2007%20-%20xsign.crt" -OutFile "$env:temp\azuretls07.crt"
        Invoke-WebRequest -Uri "https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2008%20-%20xsign.crt" -OutFile "$env:temp\azuretls08.crt"
    ```

    ```bash
        cd /tmp
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2001%20-%20xsign.crt -O azuretls01.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2002%20-%20xsign.crt -O azuretls02.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2005%20-%20xsign.crt -O azuretls05.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20TLS%20Issuing%20CA%2006%20-%20xsign.crt -O azuretls06.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2003%20-%20xsign.crt -O azuretls03.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2004%20-%20xsign.crt -O azuretls04.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2007%20-%20xsign.crt -O azuretls07.crt
        wget https://www.microsoft.com/pkiops/certs/Microsoft%20Azure%20RSA%20TLS%20Issuing%20CA%2008%20-%20xsign.crt -O azuretls08.crt
    ```
3. 既定のキーストア パスワード *変更を*使用して、各 CA 証明書 CRT ファイルを Java キーストアにインポートします。

    ```powershell
        keytool -importcert -file "$env:temp\azuretls01.crt" -keystore ..\lib\security\cacerts -alias azuretls01crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls02.crt" -keystore ..\lib\security\cacerts -alias azuretls02crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls05.crt" -keystore ..\lib\security\cacerts -alias azuretls05crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls06.crt" -keystore ..\lib\security\cacerts -alias azuretls06crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls03.crt" -keystore ..\lib\security\cacerts -alias azuretls03crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls04.crt" -keystore ..\lib\security\cacerts -alias azuretls04crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls07.crt" -keystore ..\lib\security\cacerts -alias azuretls07crt -storepass changeit
        keytool -importcert -file "$env:temp\azuretls08.crt" -keystore ..\lib\security\cacerts -alias azuretls08crt -storepass changeit
    ```

    ```bash
        keytool -importcert -file "\tmp\azuretls01.crt" -keystore ..\lib\security\cacerts -alias azuretls01crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls02.crt" -keystore ..\lib\security\cacerts -alias azuretls02crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls05.crt" -keystore ..\lib\security\cacerts -alias azuretls05crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls06.crt" -keystore ..\lib\security\cacerts -alias azuretls06crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls03.crt" -keystore ..\lib\security\cacerts -alias azuretls03crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls04.crt" -keystore ..\lib\security\cacerts -alias azuretls04crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls07.crt" -keystore ..\lib\security\cacerts -alias azuretls07crt -storepass changeit
        keytool -importcert -file "\tmp\azuretls08.crt" -keystore ..\lib\security\cacerts -alias azuretls08crt -storepass changeit
    ```
4. 確認するには、上記に記載されている Azure TLS の発行 CA 証明書エイリアスについて、Java キーストアを表示します。

    ```
        keytool -list -keystore ..\lib\security\cacerts
    ```
5. SIEM エージェントを起動し、新しいトレース ログ ファイルを確認して、接続が成功したことを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-dlp"} -->
## organization内の機密情報を検出して保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-dlp
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: このチュートリアルでは、Microsoft Defender for Cloud Appsで機密情報を検出して保護するプロセスについて説明します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

完璧な世界では、すべての従業員が情報保護の重要性を理解し、ポリシー内で作業します。 実際には、会計情報を頻繁に処理する忙しいパートナーが、不適切なアクセス許可を持つ機密性の高いドキュメントを誤って Box リポジトリにアップロードする可能性があります。 1 週間後に、企業の機密情報が競合企業に漏洩したことを認識します。

これを防ぐために、Microsoft Defender for Cloud Appsは、組織に存在するさまざまなデータ リーク ポイントをカバーする広範な DLP 機能を提供します。

このチュートリアルでは、Defender for Cloud Appsを使用して、公開される可能性のある機密データを検出し、その漏洩を防ぐためにコントロールを適用する方法について説明します。

- データを把握する
- 機密情報を分類する
- データの保護
- データの監視とレポート

### 組織内の機密情報を特定して保護する方法

情報保護に対するアプローチは、複数の場所とデバイスにわたって、完全なライフサイクルを通じてデータを保護できるようにする次のフェーズに分割できます。

[Image: シャドーITライフサイクル。]

#### フェーズ 1: データを検出する

1. **アプリの接続**: organizationで使用されているデータを検出する最初の手順は、organizationで使用されているクラウド アプリをDefender for Cloud Appsに接続することです。 接続後、Defender for Cloud Appsはデータのスキャン、分類の追加、ポリシーと制御の適用を行うことができます。 アプリの接続方法に応じて、スキャンとコントロールの適用方法とタイミングに影響します。 次のいずれかの方法でアプリを接続できます。

    - **アプリ コネクタを使用する**: アプリ コネクタでは、アプリ プロバイダーによって提供される API が使用されます。 これらにより、組織内で使用されるアプリについて、より高い可視性と制御性が得られます。 スキャンは定期的 (12 時間ごと) に実行され、リアルタイムで実行されます (変更が検出されるたびにトリガーされます)。 アプリを追加する方法の詳細と手順については、「アプリの [接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。
    - **条件付きアクセス アプリ制御を使用**する: 条件付きアクセス アプリ制御ソリューションでは、Microsoft Entra条件付きアクセスと一意に統合されたリバース プロキシ アーキテクチャを使用し、任意のアプリに制御を適用できます。

        Microsoft Edge ユーザーは、ブラウザー内の直接的な保護の恩恵を受けることができます。 条件付きアクセス アプリ制御は、リバース プロキシ アーキテクチャを使用して他のブラウザーで適用されます。 詳細については、「[Microsoft Defender for Cloud Apps条件付きアクセス アプリ制御を使用してアプリを保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」および「[Microsoft Edge for Businessによるブラウザー内保護 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/in-browser-protection)を参照してください。
2. **調査**: API コネクタを使用してアプリをDefender for Cloud Appsに接続した後、Defender for Cloud Appsは使用するすべてのファイルをスキャンします。 Microsoft Defender ポータルの **[Cloud Apps**] で、[**ファイル]** に移動して、クラウド アプリで共有されているファイルの概要、アクセシビリティ、および状態を確認します。 詳細については、[ファイルを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/file-filters)を参照してください。

#### フェーズ 2: 機密情報の分類

1. **機密性の高い情報を定義する**: ファイル内の機密情報を探す前に、まず、organizationの機密性としてカウントされる内容を定義する必要があります。 [Microsoft のデータ分類サービス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)の一環として、100 種類を超える機密情報を提供しています。または、会社のポリシーに合わせて独自の機密情報を[作成](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/create-a-custom-sensitive-information-type)することもできます。 **Defender for Cloud AppsはMicrosoft Purview Information Protectionとネイティブに統合されており**、両方のサービスで同じ機密性の高い種類とラベルを使用できます。 そのため、機密情報を定義する場合は、Microsoft Purview Information Protection ポータルにアクセスして作成し、定義すると、Defender for Cloud Appsで使用できるようになります。 指紋や正確なデータ一致 (EDM) などの高度な分類の種類を使用することもできます。

    機密情報を特定し、適切な秘密度ラベルを適用するというハードワークを既に行っているユーザーは、コンテンツを再度スキャンすることなく、ポリシーでこれらのラベルを使用できます。
2. **Microsoft Information Protection 統合を有効にする**

    1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
    2. [**Information Protection**] の [**Microsoft Information Protection**] に移動します。 [**Microsoft Information Protection秘密度ラベルとコンテンツ検査警告の新しいファイルを自動的にスキャン**する] を選択します。

    詳細については、「[Microsoft Purview Information Protection統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。
3. **ファイル内の機密情報を識別するためのポリシーを作成**する: 保護する情報の種類がわかったら、それらを検出するポリシーを作成します。 まず、次のポリシーを作成します。

    **ファイル ポリシー** このタイプのポリシーを使用して、API に接続されたクラウド アプリに保存されているファイルのコンテンツと保存データをほぼリアルタイムでスキャンします。 ファイルは、**Defender for Cloud Appsとのネイティブな統合**により、**Microsoft Purview Information Protection暗号化されたコンテンツ**を含む、サポートされている検査方法のいずれかを使用してスキャンされます。

    1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**ポリシー**] -&gt;**[ポリシー管理]** を選択します。
    2. [ **ポリシーの作成**] を選択し、[ **ファイル ポリシー**] を選択します。
    3. [ **検査方法**] で、次のいずれかの分類サービスを選択して構成します。

        - **[データ分類サービス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)**: Microsoft 365、Microsoft Purview Information Protection、Defender for Cloud Apps全体で行った分類の決定を使用して、統一されたラベル付けエクスペリエンスを提供します。 これは、Microsoft 製品全体で一貫した統一されたエクスペリエンスを提供する、推奨されるコンテンツ検査方法です。
    4. 機密性の高いファイルの場合は、[**一致するファイルごとにアラートを作成**する] を選択し、必要なアラートを選択して、保護されていない機密情報を含むファイルがorganizationに表示されるようにします。
    5. **[作成]** を選択します。

    **セッション ポリシー** 次の種類のポリシーを使用して、アクセス時にファイルをリアルタイムでスキャンおよび保護します。

    - **データ流出防止**: 管理されていないデバイスなどでの機密文書のダウンロード、切り取り、コピー、印刷などをブロックします。
    - **ダウンロード時にファイルを保護**する: ドキュメントにラベルを付け、Microsoft Purview Information Protectionで保護する必要があります。 このアクションにより、ドキュメントが保護され、危険な可能性のあるセッションでユーザーのアクセスが制限されます。
    - **ラベル付けされていないファイルのアップロードを禁止**する: 機密ファイルがアップロード、配布、および他のユーザーによって使用される前に、ファイルに適切なラベルと保護が必要です。 このアクションを使用すると、機密性の高いコンテンツを含むラベル付けされていないファイルが、ユーザーがコンテンツを分類するまでアップロードされないようにすることができます。

    1. Microsoft Defender ポータルの [**Cloud Apps**] で、[**ポリシー**] -&gt;**[ポリシー管理]** を選択します。
    2. [ **ポリシーの作成**] を選択し、[ **セッション ポリシー**] を選択します。
    3. [ **セッション制御の種類**] で、DLP を使用していずれかのオプションを選択します。
    4. [ **検査方法**] で、次のいずれかの分類サービスを選択して構成します。

        - **[データ分類サービス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/dcs-inspection)**: Microsoft 365、Microsoft Purview Information Protection、Defender for Cloud Apps全体で行った分類の決定を使用して、統一されたラベル付けエクスペリエンスを提供します。 これは、Microsoft 製品全体で一貫した統一されたエクスペリエンスを提供する、推奨されるコンテンツ検査方法です。
    5. 機密性の高いファイルの場合は、**アラートの作成** を選択し、必要なアラートを選択して、組織内に保護されていない機密情報を含むファイルがある場合に通知を受け取れるようにします。
    6. **[作成]** を選択します。

会社のポリシーに準拠して機密データを検出するには、必要な数のポリシーを作成する必要があります。

#### フェーズ 3: データを保護する

これで、機密情報を含むファイルを検出できますが、実際に行いたいのは、その情報を潜在的な脅威から保護することです。 インシデントを認識したら、状況を手動で修復するか、Defender for Cloud Appsによって提供される自動ガバナンス アクションのいずれかを使用してファイルをセキュリティで保護できます。 アクションには、ネイティブ コントロール、API によって提供されるアクション、リアルタイム監視Microsoft Purview Information Protectionが含まれますが、これらに限定されません。 適用できるガバナンスの種類は、次のように構成するポリシーの種類によって異なります。

1. **[ファイル ポリシー ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions#file-governance-actions) アクション**: クラウド アプリ プロバイダーの API とネイティブ統合を使用して、次のようなファイルをセキュリティで保護します。

    - アラートをトリガーし、インシデントに関する電子メール通知を送信する
    - ネイティブ Microsoft Purview Information Protection コントロールを適用するためにファイルに適用されるラベルを管理する
    - ファイルへの共有アクセス権を変更する
    - ファイルを隔離
    - Microsoft 365 で特定のファイルまたはフォルダーのアクセス許可を削除する
    - ファイルをごみ箱フォルダーに移動する
2. **セッション ポリシー制御**: リバース プロキシ機能を使用して、次のようなファイルを保護します。

    - アラートをトリガーし、インシデントに関する電子メール通知を送信する
    - ファイルのダウンロードまたはアップロードを明示的に許可し、関連するすべてのアクティビティを監視します。
    - ファイルのダウンロードまたはアップロードを明示的にブロックします。 このオプションを使用して、アンマネージド デバイスを含む任意のデバイスからの流出または侵入からorganizationの機密ファイルを保護します。
    - ポリシーのファイル フィルターに一致するファイルに秘密度ラベルを自動的に適用します。 機密ファイルのダウンロードを保護するには、このオプションを使用します。

    詳細については、「[Microsoft Defender for Cloud Apps セッション ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)」を参照してください。

#### フェーズ 4: データの監視とレポート

ポリシーはすべて、データを検査して保護するために用意されています。 次に、ダッシュボードを毎日[チェック](https://learn.microsoft.com/ja-jp/defender-cloud-apps/daily-activities-to-protect-your-cloud-environment#check-the-dashboard)して、トリガーされた新しいアラートを確認します。 クラウド環境の正常性を監視するのに適した場所です。 ダッシュボードは、何が起こっているかを把握し、必要に応じて [調査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate)を開始するのに役立ちます。

機密性の高いファイル インシデントを監視する最も効果的な方法の 1 つは、[ **ポリシー]** ページに移動し、構成したポリシーの一致を確認することです。 さらに、アラートを構成した場合は、[アラート **] ページに** 移動し、カテゴリを **DLP** として指定し、トリガーされるファイル関連のポリシーを確認して、ファイル アラートを定期的に監視することも検討する必要があります。 これらのインシデントを確認することで、組織にとって重要な脅威に焦点を当てられるように、ポリシーを微調整できます。

結論として、このように機密情報を管理することで、クラウドに保存されたデータは、悪意のある流出や侵入から最大限に保護されます。 また、ファイルが共有または失われた場合は、承認されたユーザーのみがアクセスできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-flow"} -->
## ガバナンスをエンドポイントの修復に拡張する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-flow
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: このチュートリアルでは、Microsoft Defender for Cloud Apps のポリシー アラートが Microsoft Power Automate ワークフローをトリガーし、Microsoft Defender for Endpoint の修復アクションを実行するように構成する手順について説明します。

Defender for Cloud Appsには、ユーザーの一時停止やファイルのプライベート化など、ポリシーに対する定義済みのガバナンス オプションが用意されています。 Microsoft Power Automate とのネイティブ統合を使用すると、サービスとしてのソフトウェア (SaaS) コネクタの大規模なエコシステムを使用して、修復を含むプロセスを自動化するためのワークフローを構築できます。

たとえば、マルウェアの脅威の可能性を検出する場合は、ワークフローを使用して、ウイルス対策スキャンの実行やエンドポイントの分離などの修復アクションMicrosoft Defender for Endpoint開始できます。

このチュートリアルでは、ワークフローを使用して、ユーザーが疑わしい動作の兆候を示すエンドポイントでウイルス対策スキャンを実行するようにポリシー ガバナンス アクションを構成する方法について説明します。

- 1: Defender for Cloud Apps API トークンを生成する
- 2: ウイルス対策スキャンを実行するフローを作成する
- 3: フローを構成する
- 4: フローを実行するようにポリシーを構成する

注:

これらのワークフローは、ユーザー アクティビティを含むポリシーにのみ関連します。 たとえば、これらのワークフローを検出ポリシーまたは OAuth ポリシーで使用することはできません。

Power Automate プランをお持ちでない場合は、 [無料試用版アカウントにサインアップしてください](https://flow.microsoft.com/pricing/)。

### 前提条件

- 有効な [Microsoft Power Automate プラン](https://flow.microsoft.com/pricing/)が必要です
- 有効なMicrosoft Defender for Endpoint プランが必要です
- Power Automate 環境は、Microsoft Entra ID と同期され、Microsoft Defender for Endpoint によって監視され、ドメイン参加している必要があります

### フェーズ 1: Defender for Cloud Apps API トークンを生成する

注:

以前にDefender for Cloud Apps コネクタを使用してワークフローを作成した場合、Power Automate によってトークンが自動的に再利用され、この手順はスキップできます。

1. Microsoft Defender ポータルで、[**設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。
2. [ **システム] で**、[ **API トークン**] を選択します。
3. [ **+ トークンの追加]** を選択して、新しい API トークンを生成します。
4. [ **新しいトークンの生成** ] ポップアップで、トークン名 ("Flow-Token" など) を入力し、[ **生成**] を選択します。

    [Image: 名前の入力と生成ボタンを示すトークン ウィンドウのスクリーンショット。]
5. トークンが生成されたら、生成されたトークンの右側にあるコピー アイコンを選択し、[ **閉じる**] を選択します。 トークンは後で必要になります。

    [Image: トークンとコピー プロセスを示すトークン ウィンドウのスクリーンショット。]

### フェーズ 2: ウイルス対策スキャンを実行するフローを作成する

注:

以前に Defender for Endpoint コネクタを使用してフローを作成した場合、Power Automate によってコネクタが自動的に再利用され、[ **サインイン** ] 手順をスキップできます。

1. [Power Automate ポータル](https://flow.microsoft.com/)に移動し、[テンプレート] を選択**します**。

    [Image: メイン Power Automate ページのスクリーンショット。テンプレートの選択が示されています。]
2. *Defender for Cloud Apps*を検索し、[**Defender for Cloud Apps アラートで Windows Defender を使用してウイルス対策スキャンを実行**する] を選択します。

    [Image: テンプレートの [Power Automate] ページのスクリーンショット。検索結果が表示されています。]
3. アプリの一覧で、**コネクタMicrosoft Defender for Endpoint**表示される行**で、[サインイン**] を選択します。

    [Image: サインイン プロセスを示すテンプレートの [Power Automate] ページのスクリーンショット。]

### フェーズ 3: フローを構成する

注:

以前にMicrosoft Entra コネクタを使用してフローを作成した場合、Power Automate によってトークンが自動的に再利用され、この手順はスキップできます。

1. アプリの一覧で、**Defender for Cloud Apps**が表示される行で、[**作成**] を選択します。

    [Image: Defender for Cloud Apps の [作成] ボタンが表示されている、Power Automate のテンプレート ページのスクリーンショット。]
2. **[Defender for Cloud Apps**] ポップアップで、接続名 ("Defender for Cloud Apps トークン" など) を入力し、コピーした API トークンを貼り付けて、[**作成**] を選択します。

    [Image: 名前とキーエントリと作成ボタンを示すDefender for Cloud Apps ウィンドウのスクリーンショット。]
3. アプリの一覧で、 **Azure AD を使用した HTTP** が表示される行で、[ **サインイン**] を選択します。
4. **Azure AD を使用した HTTP ポップアップで**、[**基本リソース URL]** フィールドと [**Azure AD リソース URI**] フィールドの両方に「`https://graph.microsoft.com`」と入力し、[**サインイン**] を選択し、Azure AD コネクタで HTTP で使用する管理者資格情報を入力します。

    [Image: [リソース] フィールドと [サインイン] ボタンを示す [HTTP with Azure AD] ウィンドウのスクリーンショット。]
5. **[続行]** を選択します。

    [Image: 完了したアクションと続行ボタンを示すテンプレートの [Power Automate] ウィンドウのスクリーンショット。]
6. すべての接続者が正常に接続されたら、フローの [ **各デバイスに適用**] のページで、必要に応じてコメントとスキャンの種類を変更し、[ **保存**] を選択します。

    [Image: [スキャン設定] セクションを示すフロー ページのスクリーンショット。]

### フェーズ 4: フローを実行するようにポリシーを構成する

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。
2. ポリシーの一覧で、関連するポリシーが表示される行で、行の末尾にある 3 つのドットを選択し、[ **ポリシーの編集**] を選択します。
3. [**アラート**] で[**Power Automate にアラートを送信**する] を選択し、[**Defender for Cloud Appsアラート時に Windows Defender を使用してウイルス対策スキャンを実行**する] を選択します。

    [Image: [アラートの設定] セクションを示すポリシー ページのスクリーンショット。]

これで、このポリシーに対して発生したすべてのアラートによって、ウイルス対策スキャンを実行するためのフローが開始されます。

このチュートリアルの手順を使用して、さまざまなワークフロー ベースのアクションを作成して、他の Defender for Endpoint アクションを含むDefender for Cloud Apps修復機能を拡張できます。 定義済みのDefender for Cloud Apps ワークフローの一覧を表示するには、Power Automate で ["Defender for Cloud Apps" を検索](https://go.microsoft.com/fwlink/?linkid=2102574)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-proxy"} -->
## organizationで使用されているアプリをリアルタイムで保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-proxy
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: このチュートリアルでは、アクセス制御とセッション制御を使用して、アプリとそのデータへのアクセスを監視および制御する手順について説明します。

従業員が使用することを承認するアプリは、多くの場合、最も機密性の高い企業データとシークレットの一部を格納します。 最新の職場では、ユーザーは多くの危険な状況でこれらのアプリにアクセスします。 これらのユーザーは、組織内の、把握がほとんどできていないパートナーである場合もあれば、管理されていないデバイスを使用している従業員や、パブリック IP アドレスからアクセスしている従業員である場合もあります。 この状況では幅広いリスクがあるため、ゼロトラスト戦略を採用する必要があります。 多くの場合、事実の後にこれらのアプリの侵害やデータ損失について知るだけでは十分ではありません。そのため、多くの情報保護とサイバー脅威のシナリオにリアルタイムで対処または防止する必要があります。

このチュートリアルでは、アクセス制御とセッション制御を使用して、アプリとそのデータへのアクセスを監視および制御する方法について説明します。 データへのアクセスを適応的に管理し、脅威から軽減することで、Defender for Cloud Appsは最も機密性の高い資産を保護できます。 具体的には、次のシナリオについて説明します。

- 異常がないかユーザー アクティビティを監視する
- データが流出したときにデータを保護する
- 保護されていないデータがアプリにアップロードされないようにする

### リアルタイムでどのアプリからでも組織を保護する方法

このプロセスを使用して、組織にリアルタイム コントロールを展開します。

#### フェーズ 1: 異常がないかユーザー アクティビティを監視する

Microsoft Entra IDアプリは、条件付きアクセス アプリ制御用に自動的にデプロイされ、アクティビティと関連情報に関する即時の分析情報がリアルタイムで監視されます。 この情報を使用して、異常な動作を特定します。

Defender for Cloud Appsアクティビティ [ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)を使用して、環境内でのアプリの使用を監視および特徴付けし、そのリスクを理解します。 [検索、フィルター、クエリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries)を使用して一覧表示されるアクティビティの範囲を絞り込み、危険なアクティビティをすばやく特定します。

#### フェーズ 2: データが流出したときにデータを保護する

多くの組織にとっての主な関心事は、データ流出が発生する前にデータ流出を防ぐ方法です。 最大のリスクの 2 つとして、管理されていないデバイス (ピンで保護されていないか、悪意のあるアプリが含まれている可能性があります) と、IT 部門の可視性と制御がほとんどないゲスト ユーザーがあります。

アプリがデプロイされたので、デバイス管理、ユーザー グループのMicrosoft Entra ID、データ保護のMicrosoft Purview Information ProtectionにMicrosoft Intuneとのネイティブ統合を活用することで、これらの両方のリスクを軽減するポリシーを簡単に構成できます。

- **管理されていないデバイスを軽減する**: organization内のユーザー専用の機密性の高いファイル[にラベルを付](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#create-a-defender-for-cloud-apps-session-policy)けて保護するセッション ポリシーを作成します。
- **ゲスト ユーザーを軽減する: ゲスト ユーザー**によってダウンロードされたすべてのファイル [にカスタム アクセス許可を適用するセッション ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#protect-download) を作成します。 たとえば、ゲスト ユーザーが保護されたファイルにのみアクセスできるように、アクセス許可を設定できます。

#### フェーズ 3: 保護されていないデータがアプリにアップロードされないようにする

組織は、データ流出を防ぐだけでなく、クラウド アプリに侵入したデータもセキュリティで保護することを望んでいることがよくあります。 一般的なユース ケースは、ユーザーが正しくラベル付けされていないファイルをアップロードしようとしたときです。

上記で構成したアプリでは、次のように、正しくラベル付けされていないファイルのアップロードを防ぐためにセッション ポリシーを構成できます。

1. [ラベルが正しくないファイルのアップロードをブロックする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#protect-upload)セッション ポリシーを作成します。
2. [ラベルを修正してやり直す方法を説明したブロック メッセージを表示するようにポリシーを構成します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad#educate-users-to-protect-sensitive-files)。

このようにファイルのアップロードを保護すると、クラウドに保存されたデータに適切なアクセス許可が適用されます。 ファイルが共有または失われた場合は、承認されたユーザーのみがアクセスできます。

### 詳細情報

- 対話型ガイドを試す: [Microsoft Defender for Cloud Appsを使用して情報を保護および制御](https://mslearn.cloudguides.com/guides/Protect%20and%20control%20information%20with%20Microsoft%20Cloud%20App%20Security)する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-shadow-it"} -->
## シャドウ IT の検出と管理 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-shadow-it
- Service: defender-for-cloud-apps
- Article date: 2023-01-29
- Summary: このチュートリアルでは、Microsoft Defender for Cloud Appsでシャドウ IT を検出して管理するプロセスについて説明します。

IT 管理者が従業員が使用していると思うクラウド アプリの数を尋ねられると、実際には平均で 1,000 を超えるアプリがorganizationで従業員によって使用されていると言われます。 シャドウ IT は、使用されているアプリとリスク レベルを把握し、特定するのに役立ちます。従業員の 80% は、誰もレビューしていない承認されていないアプリを使用しており、セキュリティとコンプライアンス ポリシーに準拠していない可能性があります。 また、従業員は企業ネットワークの外部からリソースやアプリにアクセスできるため、ファイアウォールにルールとポリシーを設定するだけでは十分ではありません。

このチュートリアルでは、クラウド検出を使用して、使用されているアプリを検出する方法、これらのアプリのリスクを調べる方法、使用されている新しい危険なアプリを特定するポリシーを構成する方法、プロキシまたはファイアウォールを使用してネイティブにブロックするためにこれらのアプリを承認解除する方法について説明しますアプライアンス

- シャドウ IT を検出して特定する
- 評価と分析
- アプリを管理する
- 高度なシャドー IT 検出レポート
- 承認されたアプリを制御する

ヒント

既定では、Defender for Cloud Appsカタログに含まれていないアプリを検出できません。

現在カタログに含まれていないアプリのDefender for Cloud Appsデータを表示するには、[ロードマップをチェック](https://www.microsoft.com/en-us/microsoft-365/roadmap?filters=Microsoft%20Defender%20for%20Identity)するか、[カスタム アプリを作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-custom-apps)することをお勧めします。

### ネットワーク内のシャドウ IT を検出して管理する方法

このプロセスを使用して、組織でシャドウ IT のクラウド検出を展開してください。

[Image: シャドーITライフサイクル。]

#### フェーズ 1: シャドウ IT を検出して特定する

1. **シャドウ IT の検出**: organizationでクラウド検出を実行して、ネットワーク内で実際に何が起こっているかを確認することで、organizationのセキュリティ体制を特定します。 詳細については、「 [クラウド検出を設定する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)」を参照してください。 これは、次のいずれかの方法を使用して実行できます。

    - [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)と統合することで、クラウド検出を使用してすばやく起動して実行できます。 このネイティブ統合を使用すると、ネットワーク上およびネットワーク外のWindows 10デバイスとWindows 11デバイス間のクラウド トラフィックに関するデータの収集をすぐに開始できます。
    - ネットワークに接続されているすべてのデバイスでカバレッジを実現するには、ファイアウォールやその他のプロキシに[Defender for Cloud Apps ログ コレクター](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)をデプロイしてエンドポイントからデータを収集し、分析のためにDefender for Cloud Appsに送信することが重要です。
    - Defender for Cloud Appsをプロキシと統合します。 Defender for Cloud Apps[は、Zscaler](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration) を含む一部のサードパーティ プロキシとネイティブに統合されます。

    ポリシーはユーザー グループ、リージョン、ビジネス グループによって異なるため、これらのユニットごとに専用のシャドウ IT レポートを作成することをお勧めします。 詳細については、「 [カスタム連続レポートを作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker-windows#optional---create-custom-continuous-reports)する」を参照してください。

    クラウド検出がネットワーク上で実行されたら、生成された継続的なレポートを確認し、[クラウド検出ダッシュボード](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)を確認して、organizationで使用されているアプリの全体像を確認します。 承認されていないアプリは、承認されたアプリによって対処されなかった正当な仕事関連の目的で使用されていることが多いため、カテゴリ別に表示することをお勧めします。
2. **アプリのリスク レベルを特定**する: Defender for Cloud Apps カタログを使用して、検出された各アプリに関連するリスクについて詳しく調べる。 Defender for cloud アプリ カタログには、90 を超えるリスク要因を使用して評価される 31,000 を超えるアプリが含まれています。 リスク要因は、アプリに関する一般的な情報 (アプリの本社、発行元) から始まり、セキュリティ対策と制御 (保存時の暗号化のサポート) を通じて、ユーザー アクティビティの監査ログを提供します。 詳細については、「 [リスク スコアの操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)」を参照してください。

    - [Microsoft Defender ポータル](https://security.microsoft.com/)の [**Cloud Apps**] で、[**Cloud Discovery**] を選択します。 次に、[**検出されたアプリ**] タブに移動します。organizationで検出されたアプリの一覧を、懸念するリスク要因でフィルター処理します。 たとえば、 **高度なフィルター** を使用して、リスク スコアが 8 未満のすべてのアプリを検索できます。
    - アプリ名を選択し、[ **情報** ] タブを選択してアプリのセキュリティ リスク要因の詳細を表示することで、アプリにドリルダウンしてコンプライアンスの詳細を理解できます。

#### フェーズ 2: 評価と分析

1. **コンプライアンスを評価**する: アプリが HIPAA や SOC2 などのorganizationの標準に準拠していることを確認します。

    - [Microsoft Defender ポータル](https://security.microsoft.com/)の [**Cloud Apps**] で、[**Cloud Discovery**] を選択します。 次に、[**検出されたアプリ**] タブに移動します。organizationで検出されたアプリの一覧を、懸念するコンプライアンス リスク要因でフィルター処理します。 たとえば、推奨されるクエリを使用して、準拠していないアプリを除外します。
    - アプリ名を選択し、[ **情報** ] タブを選択してアプリのコンプライアンス リスク要因の詳細を表示することで、アプリにドリルダウンしてコンプライアンスの詳細を理解できます。
2. **使用状況を分析する**: 組織内でそのアプリを使用するかどうかを判断したら、次に、どのように、また誰がそのアプリを使用しているのかを調査する必要があります。 organizationで限られた方法でのみ使用される場合は問題ありませんが、使用が増加している場合は、アプリをブロックするかどうかを決定できるように、その情報を通知する必要があります。

    - [Microsoft Defender ポータル](https://security.microsoft.com/)の [**Cloud Apps**] で、[**Cloud Discovery**] を選択します。 次に、[ **検出されたアプリ** ] タブに移動し、調査する特定のアプリを選択してドリルダウンします。 [ **使用状況]** タブでは、アプリを使用しているアクティブなユーザーの数と、そのユーザーが生成しているトラフィックの量を確認できます。 これにより、アプリで何が起こっているかの良い画像が既に得られます。 次に、アプリを使用しているユーザーを具体的に確認する場合は、[ **アクティブなユーザーの総数**] を選択してさらにドリルダウンできます。 この重要なステップにより、関連する情報を得られることがあります。たとえば、特定のアプリのユーザーがすべてマーケティング部門に所属していることがわかった場合、そのアプリが業務上必要とされている可能性があります。したがって、そのアプリにリスクがある場合は、ブロックする前に、その部門のユーザーと代替手段について話し合うべきです。
    - 検出されたアプリの使用状況を調査する際に、さらに深く掘り下げることができます。 サブドメインとリソースを表示して、クラウド サービスの特定のアクティビティ、データ アクセス、およびリソースの使用状況について学習します。 詳細については、「 [検出されたアプリの詳細](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#deep-dive-into-discovered-apps) 」と「 [リソースとカスタム アプリの検出](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps#discover-resources-and-custom-apps)」を参照してください。
3. **代替アプリの識別**: クラウド アプリ カタログを使用して、検出された危険なアプリと同様のビジネス機能を実現するが、organizationのポリシーに準拠している、より安全なアプリを特定します。 これを行うには、高度なフィルターを使用して、異なるセキュリティコントロールと一致する同じカテゴリ内のアプリを検索します。

#### フェーズ 3: アプリを管理する

- **クラウド アプリの管理**: Defender for Cloud Appsは、organizationでアプリの使用を管理するプロセスに役立ちます。 organizationで使用されるさまざまなパターンと動作を特定したら、新しいカスタム アプリ タグを作成して、ビジネスの状態または正当な理由に従って各アプリを分類できます。 これらのタグは、特定の監視目的で使用できます。たとえば、リスクの高いクラウド ストレージ アプリとしてタグ付けされたアプリに送信される高トラフィックを特定できます。 アプリ タグは **、設定**&gt;**Cloud Apps**&gt;**Cloud Discovery**&gt;**App タグ**で管理できます。 これらのタグは、後でクラウド検出ページでフィルター処理し、それらを使用してポリシーを作成するために使用できます。
- **Microsoft Entra ギャラリーを使用して検出されたアプリを管理**する: Defender for Cloud Appsは、Microsoft Entra ID とのネイティブ統合を使用して、検出されたアプリをMicrosoft Entra ギャラリーで管理できるようにします。 Microsoft Entra ギャラリーに既に表示されているアプリの場合は、シングル サインオンを適用し、Microsoft Entra ID でアプリを管理できます。 これを行うには、関連するアプリが表示される行で、行の末尾にある 3 つのドットを選択し、[**Microsoft Entra ID を持つアプリの管理**] を選択します。

    [Image: Microsoft Entra ギャラリーでアプリを管理します。]
- **継続的な監視**: アプリを徹底的に調査したので、アプリを監視し、必要に応じて制御を提供するポリシーを設定できます。

次は、懸念する何かが発生したときに自動的にアラートを受け取ることができるように、ポリシーを作成します。 たとえば、懸念しているアプリからのダウンロードやトラフィックが急増した場合に知ることができるアプリ **検出ポリシー** を作成できます。 これを実現するには、**検出されたユーザー ポリシー**、**クラウド ストレージ アプリコンプライアンス チェック**、**および新しい危険なアプリ**で異常な動作を有効にする必要があります。 また、メールで通知するようにポリシーを設定する必要もあります。 詳細については、「 [ポリシー テンプレートリファレンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/policy-template-reference)」、 [クラウド検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies) の詳細、および [アプリ検出ポリシーの構成に関するページを](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies)参照してください。

[アラート] ページを確認し、[ **ポリシーの種類** ] フィルターを使用してアプリ検出アラートを確認します。 アプリ検出ポリシーで一致したアプリの場合は、アプリのユーザーに連絡するなどして、アプリを使用するためのビジネス上の正当な理由の詳細を確認するために高度な調査を行うことをお勧めします。 次に、フェーズ 2 の手順を繰り返して、アプリのリスクを評価します。 次に、アプリケーションの次の手順を決定します。今後の使用を承認するか、ユーザーが次回アクセスするときにブロックするかを決定します。その場合は、ファイアウォール、プロキシ、またはセキュリティで保護された Web ゲートウェイを使用してブロックできるように、承認されていないものとしてタグ付けする必要があります。 詳細については、「[Microsoft Defender for Endpointとの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)」、「[Zscaler との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration)」、「[iboss との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/iboss-integration)」、および[「ブロック スクリプトをエクスポートしてアプリをブロック](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#block-apps-by-exporting-a-block-script)する」を参照してください。

#### フェーズ 4: 高度なシャドウ IT 検出レポート

Defender for Cloud Appsで使用できるレポート オプションに加えて、クラウド検出ログを Microsoft Sentinel に統合して、さらに調査と分析を行うことができます。 データが Microsoft Sentinel に入ったら、ダッシュボードで表示したり、Kusto クエリ言語を使用してクエリを実行したり、クエリをMicrosoft Power BIにエクスポートしたり、他のソースと統合したり、カスタム アラートを作成したりできます。 詳細については、「 [Microsoft Sentinel 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)」を参照してください。

#### フェーズ 5: 承認されたアプリを制御する

1. API を使用してアプリ制御を有効にするには、 [API を介してアプリを接続して](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps) 継続的な監視を行います。
2. [条件付きアクセス アプリ制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)を使用してアプリを保護します。

クラウド アプリの性質は、毎日更新され、新しいアプリが常に表示されることを意味します。 このため、従業員は継続的に新しいアプリを使用しているため、ポリシーの追跡と確認と更新、ユーザーが使用しているアプリの確認、および使用状況と動作パターンを確認することが重要です。 常にクラウド検出ダッシュボードに移動し、使用されている新しいアプリを確認し、この記事の指示に従って、organizationとデータが保護されていることを確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-step-up-authentication"} -->
## 危険なアクション時にステップアップ認証 (認証コンテキスト) を要求する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-step-up-authentication
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: このチュートリアルでは、危険なアクション時にステップアップ認証 (認証コンテキスト) を要求する手順について説明します。

今日のIT管理者は、板挟みになっています。 従業員の生産性を高めたいと考えています。 つまり、従業員は、任意のデバイスからいつでも作業できるようにアプリにアクセスできます。 ただし、独自の情報や特権情報を含む会社の資産を保護する必要があります。 従業員がデータを保護しながらクラウド アプリにアクセスできるようにする方法

このチュートリアルでは、ユーザーがセッション中に機密性の高いアクションを実行するときにMicrosoft Entra条件付きアクセス ポリシーを再評価できます。

### 脅威

会社のオフィスから SharePoint Online にログインした従業員。 同じセッション中に、その IP アドレスが企業ネットワークの外部に登録されます。 たぶん、彼らは階下のコーヒーショップに行ったり、悪意のある攻撃者によってトークンが侵害されたり盗まれたりしたかもしれません。

### 解決策

Defender for Cloud Apps の条件付きアクセス アプリ制御における機密性の高いセッション アクション時に Microsoft Entra 条件付きアクセス ポリシーが再評価されるよう要求することで、組織を保護します。

### 前提条件

- Microsoft Entra ID P1 ライセンスの有効なライセンス
- クラウド アプリ (この場合は SharePoint Online) は、Microsoft Entra ID アプリとして構成され、SAML 2.0 または OpenID Connect 経由の SSO を使用します
- [アプリが Defender for Cloud Apps にデプロイ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-deployment-aad)されていることを確認する

### ステップアップ認証を適用するポリシーを作成する

Defender for Cloud Appsセッション ポリシーを使用すると、デバイスの状態に基づいてセッションを制限できます。 デバイスを条件として使用してセッションの制御を実現するには、条件付きアクセス ポリシー **と** セッション ポリシーの両方を作成します。

**ポリシーを作成するには**:

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**[ポリシー管理]** に移動します。
2. [ポリシー] ページ**で、[ポリシーの** **作成**]、[**セッション ポリシー**] の順に選択します。
3. [ **セッション ポリシーの作成** ] ページで、ポリシーに名前と説明を付けます。 たとえば、 **非管理対象デバイスからの SharePoint Online からのダウンロード時にステップアップ認証を要求**します。
4. **ポリシーの重大度**と**カテゴリ**を割り当てます。
5. **[セッション制御の種類**] で、[**アクティビティのブロック]、[** **ファイルのアップロードの制御 (検査あり)]、[** **ファイルのダウンロードの制御 (検査あり)] の順に選択します**。
6. [ **アクティビティ ソース** ] の [ **次のセクションすべてに一致するアクティビティ** ] で、フィルターを選択します。

    - **デバイス タグ**: [**等しくない**] を選択し、[**Intune 準拠**]、[**ハイブリッド参加済みMicrosoft Entra**]、または **[有効なクライアント証明書**] を選択します。 選択は、管理対象デバイスを識別するためにorganizationで使用される方法によって異なります。
    - **アプリ**: [**自動Azure AD オンボード**] を選択し、一覧から **[SharePoint Online**] を選択します。
    - **[ユーザー**]: 監視するユーザーを選択します。
7. [次**のセクションすべてに一致するファイル**] の [**アクティビティ ソース**] で、次のフィルターを設定します。

    - **秘密度ラベル**: Microsoft Purview Information Protectionの秘密度ラベルを使用する場合は、特定のMicrosoft Purview Information Protection秘密度ラベルに基づいてファイルをフィルター処理します。
    - **[ファイル名**] または [**ファイルの種類] を**選択して、ファイル名または種類に基づいて制限を適用します。
8. **コンテンツ検査**を有効にして、内部 DLP が機密コンテンツのファイルをスキャンできるようにします。
9. [ **アクション] で**、[ **ステップアップ認証が必要]** を選択します。

    注:

    これには、[Microsoft Entra ID で認証コンテキストを作成](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ConditionalAccessBlade/StepUpTags)する必要があります。
10. ポリシーが一致したときに受信するアラートを設定します。 アラートが多くなりすぎないように制限を設定できます。 アラートを電子メール メッセージとして取得するかどうかを選択します。
11. **[作成]** を選択します。

### ポリシーを検証する

1. このポリシーをシミュレートするには、アンマネージド デバイスまたは企業以外のネットワークの場所からアプリにサインインします。 次に、ファイルをダウンロードしてみてください。
2. 認証コンテキスト ポリシーで構成されたアクションを実行する必要があります。
3. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**[ポリシー管理]** に移動します。 次に、作成したポリシーを選択してポリシー レポートを表示します。 セッション ポリシーの一致がすぐに表示されます。
4. ポリシー レポートでは、セッション制御のためにMicrosoft Defender for Cloud Appsにリダイレクトされたログインと、監視対象のセッションからダウンロードまたはブロックされたファイルを確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/tutorial-suspicious-activity"} -->
## UEBA を使用して疑わしいユーザー アクティビティを検出する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-suspicious-activity
- Service: defender-for-cloud-apps
- Article date: 2026-02-05
- Summary: このチュートリアルでは、Microsoft Defender for Cloud Appsでユーザー アクティビティ検出を調整するプロセスについて説明します。

Microsoft Defender for Cloud Appsには、侵害されたユーザー、インサイダーの脅威、データ流出、ランサムウェア アクティビティの検出が含まれます。 このサービスでは、異常検出、ユーザーとエンティティの動作分析 (UEBA)、ルールベースのアクティビティ検出を使用して、接続されたアプリ全体のユーザー アクティビティを分析します。

クラウド環境で未承認または予期しない変更を行うと、セキュリティと運用上のリスクが発生する可能性があります。 たとえば、パブリック Web サイトや顧客に提供しているサービスを実行しているサーバーなどの主要な企業リソースに対する変更が侵害される可能性があります。

Defender for Cloud Appsは、複数のソースからデータをキャプチャして分析し、organization内のアプリとユーザーのアクティビティを識別します。 この分析により、セキュリティ アナリストはクラウドの使用を可視化できます。 収集されたデータは、脅威インテリジェンスと場所の詳細と関連付け、標準化、強化され、疑わしいアクティビティの正確で一貫性のあるビューを提供します。

検出をチューニングする前に、次のデータ ソースを構成します。

| ソース | 説明 |
| --- | --- |
| **[アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)** | [API に接続されたアプリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)からのアクティビティ。 |
| **[検出ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-shadow-it)** | Defender for Cloud Appsに転送するファイアウォールとプロキシ トラフィック ログから抽出されたアクティビティ。 ログは [、クラウド アプリ カタログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)に対して分析され、ランク付けされ、90 を超えるリスク要因に基づいてスコア付けされます。 |
| **[プロキシ ログ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)** | [条件付きアクセス アプリ制御アプリ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-proxy#phase-1-monitor-user-activities-for-anomalies)からのアクティビティ。 |

フィルターと動的しきい値 (UEBA) を設定して、検出モデルをトレーニングすることで、次のポリシーを微調整します。 抑制を設定して、一般的な誤検知検出を減らすこともできます。

- 異常検出
- クラウド探索の異常検出
- ルールベースのアクティビティ検出

ユーザー アクティビティ検出を調整して、真の侵害を特定し、大量の誤検知検出の結果として発生する不要なアラートを減らす方法について説明します。

- IP アドレス範囲を構成する
- 異常検出ポリシーを調整する
- クラウド検出の異常検出ポリシーを調整する
- ルールベースの検出ポリシーを調整する
- アラートを構成する
- 調査と修復

### フェーズ 1: IP アドレス範囲を構成する

- IP 範囲を設定して、任意の種類の不審なユーザー アクティビティ検出ポリシーを微調整します。

[既知の IP アドレスを設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/ip-tags) すると、機械学習アルゴリズムは既知の場所を識別し、機械学習モデルの一部として考慮するのに役立ちます。 たとえば、VPN の IP アドレス範囲を追加すると、モデルはこの IP 範囲を正しく分類し、VPN の場所がそのユーザーの真の場所を表していないため、不可能な旅行検出から自動的に除外するのに役立ちます。

注:

Defender for Cloud Appsは、検出だけでなく、サービス全体の IP 範囲を使用します。 IP 範囲は、アクティビティ ログ、条件付きアクセスなどで使用されます。 たとえば、物理オフィスの IP アドレスを識別すると、ログとアラートを表示および調査する方法をカスタマイズできます。

#### 異常検出アラートを確認する

Defender for Cloud Appsには、さまざまなセキュリティ シナリオを識別するための一連の異常検出アラートが含まれています。 ユーザー アクティビティのプロファイリングを開始し、関連する [アプリ コネクタ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)を接続するとすぐにアラートが生成されます。

まず、 [さまざまな検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)について理解します。 organizationに最も関連性が高いと思われる上位のシナリオに優先順位を付け、それに応じてポリシーを調整します。

### フェーズ 2: 異常検出ポリシーを調整する

Defender for Cloud Appsには、一般的なセキュリティ ユース ケース用に事前構成されたいくつかの組み込みの[異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#anomaly-detection-policies)が含まれています。 一般的な検出には、次のものが含まれます。

| 検出 | 説明 |
| --- | --- |
| **不可能な旅行** | 同じユーザーにより、異なる場所で、2 つの場所の間の予想される移動時間よりも短い期間内に発生したアクティビティ。 |
| **頻度の低い国からのアクティビティ** | 最近、またはユーザーがアクセスしたことがない場所からのアクティビティ。 |
| **マルウェア検出** | クラウド アプリ内のファイルをスキャンし、Microsoft の脅威インテリジェンス エンジンを介して疑わしいファイルを実行して、既知のマルウェアに関連付けられているかどうかをチェックします。 |
| **ランサムウェア アクティビティ** | ランサムウェアに感染している可能性のあるファイルのクラウドへのアップロード。 |
| **疑わしい IP アドレスからのアクティビティ** | Microsoft 脅威インテリジェンスが危険と識別した IP アドレスからのアクティビティ。 |
| **受信トレイからの疑わしい転送** | ユーザーの受信トレイに設定された疑わしい受信トレイ転送ルールを検出します。 |
| **通常とは異なる複数のファイルダウンロード アクティビティ** | 学習したベースラインについて、単一のセッションにおける複数のファイル ダウンロード アクティビティを検出します。これは、侵害が試行されたことを示す可能性があります。 |
| **通常とは異なる管理アクティビティ** | 学習したベースラインについて、単一のセッションにおける複数の管理アクティビティを検出します。これは、侵害が試行されたことを示す可能性があります。 |

注:

異常検出の中には、問題のあるセキュリティ シナリオの検出に重点を置くものもあれば、必ずしも侵害を示していない可能性がある異常なユーザーの動作を特定して調査するのに役立つものもあります。 このような検出では、Microsoft Defender高度なハンティング エクスペリエンスで使用できる[ビヘイビアー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)を使用できます。

1. **特定のユーザーまたはグループにポリシーをスコープする**

    特定のユーザーに対するスコーピング ポリシーは、organizationに関連しないアラートからのノイズを減らすのに役立ちます。 次の例のように、 [特定のユーザーとグループを含めたり除外したりするように各ポリシーを構成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#scope-anomaly-detection-policies)できます。

    - **攻撃シミュレーション** 多くの組織では、ユーザーまたはグループを使用して、攻撃を常にシミュレートしています。 これらのユーザーのアクティビティから常にアラートを受信すると、不要なノイズが発生します。 これらのユーザーまたはグループを除外するようにポリシーを設定します。 このアクションは、機械学習モデルがこれらのユーザーを識別し、動的しきい値を微調整するのに役立ちます。
    - **ターゲット検出** 管理者または最高エクスペリエンス責任者 (CXO) グループのメンバーのような VIP ユーザーの特定のグループを調査する場合があります。 この場合は、検出するアクティビティのポリシーを作成し、関心のあるユーザーまたはグループのセットのみを含むように選択します。
2. **異常なサインイン検出を調整する**

    [サインイン アクティビティの失敗に起因する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#multiple-failed-login-attempts)アラートは、誰かが 1 つ以上のユーザー アカウントをターゲットにしようとしていることを示している可能性があります。

    資格情報の侵害は、アカウントの引き継ぎと未承認のアクティビティの一般的な原因です。 [不可能な旅行](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel)、[不審な IP アドレスからのアクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-suspicious-ip-addresses)、および[まれな国または地域の](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#activity-from-infrequent-country)検出アラートは、アカウントが侵害される可能性を示唆するアクティビティを検出するのに役立ちます。
3. **[インポッシブル トラベル](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#impossible-travel) の感度を調整**[感度スライダーを設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/anomaly-detection-policy#tune-anomaly-detection-policies)して、インポッシブル トラベル アラートがトリガーされる前に異常な動作に適用される抑制のレベルを決定します。 高い再現性に関心を持つ組織は、感度レベルを上げることを検討する必要があります。 組織内に移動の多いユーザーが多い場合は、感度レベルを下げることで、過去のアクティビティから学習したユーザーの通常の場所でのアクティビティを抑制することを検討してください。 次の秘密度レベルから選択できます。

    - **低**: システム、テナント、ユーザーの抑制
    - **中**: システムとユーザーの抑制
    - **高**: システム抑制のみ

    ここで:

    | 抑制の種類 | 説明 |
    | --- | --- |
    | **システム** | 常に抑制される組み込み検出。 |
    | **テナント** | テナント内の以前のアクティビティに基づく一般的なアクティビティ。 たとえば、組織で以前にアラート対象となった ISP からのアクティビティを抑制すること。 |
    | **ユーザー** | 特定のユーザーの以前のアクティビティに基づく一般的なアクティビティ。 たとえば、ユーザーが一般的に使用する場所からのアクティビティを抑制します。 |

### フェーズ 3: クラウド検出の異常検出ポリシーを調整する

いくつかの組み込みの [クラウド検出異常検出ポリシー](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies#cloud-discovery-anomaly-detection) を微調整したり、独自のポリシーを作成して、調査する価値のある他のシナリオを特定することができます。 これらのポリシーでは、クラウド検出ログを使用し、異常なアプリの動作とデータ流出に焦点を当てた [チューニング機能](https://learn.microsoft.com/ja-jp/defender-cloud-apps/cloud-discovery-policies#cloud-discovery-anomaly-detection) を使用します。

**使用状況の監視を調整する**

使用フィルターを設定して、スコープと、異常な動作を検出するためのアクティビティ期間を制御します。 たとえば、エグゼクティブ レベルの従業員から異常なアクティビティに関するアラートを受け取ります。

**アラートの感度を調整する**

不要なアラートを減らすには、アラートの機密性を設定します。 感度スライダーを使用して、1 週間に 1,000 人のユーザーごとに送信されるリスクの高いアラートの数を制御します。 感度が高いほど、異常と見なされる分散が少なくなり、より多くのアラートが生成されます。 一般に、機密データにアクセスできないユーザーには低い感度を設定します。

### フェーズ 4: ルール ベースの検出 (アクティビティ) ポリシーを調整する

[ルールベースの検出ポリシーは、](https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-activity-policies)organization固有の要件を持つ異常検出ポリシーを補完します。 アクティビティ ポリシー テンプレートのいずれかを使用して、ルールベースのポリシーを作成します。

organizationが特定の国または地域に存在しない場合は、その場所から異常なアクティビティを検出するポリシーを作成します。 その国または地域に大規模なブランチを持つ組織の場合、このようなアクティビティは正常であり、そのようなアクティビティを検出しても意味がありません。

1. **[ポリシー**&gt;**ポリシー テンプレート]** に移動し、[**種類**] フィルターを **[アクティビティ ポリシー**] に設定します。 [アクティビティ フィルターを設定](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries) して、環境に対して正常ではない動作を検出します。
2. **アクティビティボリュームを調整する** 検出がアラートを発生させる前に必要なアクティビティの量を選択します。 組織がその国または地域に拠点を持たない場合は、1 件のアクティビティでも重要な意味を持つため、アラートの対象となります。 シングル サインインの失敗は人為的なエラーであり、短期間に多数の障害が発生した場合にのみ重要です。
3. **[アクティビティ フィルターを調整する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries)** アラートするアクティビティの種類を検出するために必要なフィルターを設定します。 たとえば、国または地域からのアクティビティを検出するには、 **Location** パラメーターを使用します。
4. **アラートを調整する** 不要なアラートを減らすには、 **1 日あたりのアラート制限**を設定します。

### フェーズ 5: アラートを構成する

注:

Microsoft は、2022 年 12 月 15 日にアラート/SMS (テキスト メッセージ) 機能を非推奨としました。 テキスト アラートを受信する場合は、カスタム アラートの自動化にMicrosoft Power Automateを使用します。 詳細については、「[カスタム アラートの自動化のためのMicrosoft Power Automateとの統合」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/flow-integration)参照してください。

1 日の任意の時点ですぐにアラートを取得するには、メールで受信することを選択します。

また、organization内の他の製品によってトリガーされる他のアラートのコンテキストでアラートを分析することもできます。 この分析により、潜在的な脅威の全体像が得られます。 たとえば、クラウドベースのイベントとオンプレミスのイベントを関連付けて、攻撃を確認するその他の軽減的な証拠があるかどうかを確認できます。

[Microsoft Power Automate](https://learn.microsoft.com/ja-jp/defender-cloud-apps/flow-integration)を使用して、カスタム アラートの自動化をトリガーできます。 アラートがトリガーされると、次のことができます。

- プレイブックを設定する
- [ServiceNow](https://learn.microsoft.com/ja-jp/connectors/service-now/)で問題を作成する
- アラートがトリガーされたときにカスタム ガバナンス アクションを実行する承認メールを送信する

アラートを構成するには、次のガイドラインを使用します。

1. **電子メール** 電子メールでアラートを受信するには、このオプションを選択します。
2. **SIEM**[Microsoft Sentinel](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)、[Microsoft Graph Security API](https://learn.microsoft.com/ja-jp/graph/security-integration#list-of-connectors-from-microsoft)、その他の[汎用 SIEM](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem) など、いくつかの SIEM 統合オプションが存在します。 要件に最適な統合を選択します。
3. **Power Automate の自動化** 必要な自動化プレイブックを作成し、ポリシーのアラートとして Power Automate アクションに設定します。

### フェーズ 6: 調査と修復

保護を最適化するには、自動修復アクションを設定して、組織に対するリスクを最小限に抑えます。 ポリシーを使用すると、調査を開始する前でもorganizationに対するリスクが軽減されるように、アラートに[ガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)を適用できます。 ポリシーの種類によって、ユーザーの一時停止や要求されたリソースへのアクセスのブロックなどのアクションなど、使用可能なアクションが決まります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/use-case-admin-quarantine"} -->
## 管理者検疫でファイルを保護する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-admin-quarantine
- Service: defender-for-cloud-apps
- Article date: 2025-08-20
- Summary: このチュートリアルでは、管理者検疫を使用してデータ侵害を制御するシナリオについて説明します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

[ファイル ポリシーは、](https://learn.microsoft.com/ja-jp/defender-cloud-apps/data-protection-policies) 情報保護ポリシーに対する脅威を見つけるための優れたツールです。 たとえば、ユーザーが機密情報、クレジット カード番号、およびサードパーティの ICAP ファイルをクラウドに保存した場所を検索するファイル ポリシーを作成します。

このチュートリアルでは、Microsoft Defender for Cloud Appsを使用して、脆弱なままのクラウドに保存されている不要なファイルを検出する方法と、脅威を引き起こすファイルを直ちに停止し、管理**検疫**を使用してクラウド内のファイルを保護し、問題を修復し、将来のリークが発生するのを防ぐ方法について説明します。

- 検疫のしくみを理解する
- 管理者検疫を設定する

### 検疫のしくみを理解する

注:

- 管理者検疫をサポートするアプリの一覧については、 [ガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)の一覧を参照してください。
- Defender for Cloud Appsによってラベル付けされたファイルは検疫できません。
- Defender for Cloud Apps管理者検疫アクションは、1 日あたり 100 アクションに制限されます。
- 直接またはドメイン名の一部として名前が変更された Sharepoint サイトは、管理者検疫のフォルダーの場所として使用できません。

1. ファイルがポリシーと一致すると、**ファイルに対して管理検疫**オプションを使用できます。
2. ポリシーで自動検疫アクションを設定します。

    [Image: 自動検疫。]
3. **検疫管理**適用すると、バックグラウンドで次のことが発生します。

    1. 元のファイルは、設定した管理者検疫フォルダーに移動されます。
    2. 元のファイルが削除されます。
    3. トゥームストーン ファイルが元のファイルの場所にアップロードされます。

        [Image: 検疫の廃棄標識。]
    4. ユーザーはトゥームストーン ファイルにしかアクセスできません。 ファイルでは、IT によって提供されるカスタム ガイドラインと関連付け ID を読み取り、IT にファイルをリリースさせることができます。
4. ファイルが検疫されたことを示すアラートを受け取ったら、 **ポリシー** -&gt;**Policy Management** に移動します。 次に、[**Information Protection**] タブを選択します。ファイル ポリシーを含む行で、行の末尾にある 3 つのドットを選択し、[**すべての一致を表示**] を選択します。 これにより、一致レポートが表示され、一致したファイルと検疫されたファイルを確認できます。

    [Image: 検疫されたファイル。]
5. ファイルが検疫されたら、次のプロセスを使用して脅威の状況を修復します。

    1. SharePoint Online の検疫済みフォルダー内のファイルを検査します。
    2. また、監査ログを確認して、ファイルのプロパティを詳しく調べることができます。
    3. ファイルが企業ポリシーに反している場合は、organizationのインシデント対応 (IR) プロセスを実行します。
    4. ファイルが無害である場合は、検疫からファイルを復元できます。 その時点で、元のファイルが解放され、元の場所にコピーされます。 トゥームストーンが削除され、ユーザーはファイルにアクセスできます。

        [Image: 検疫の復元。]
6. ポリシーがスムーズに実行されることを検証します。 その後、ポリシーの自動ガバナンス アクションを使用して、さらにリークを防ぎ、ポリシーが一致したときに管理検疫を自動的に適用できます。

注:

ファイルを復元する場合:

- 元の共有は復元されず、既定のフォルダー継承が適用されます。
- 復元されたファイルには、最新バージョンのみが含まれています。
- 検疫フォルダーのサイト アクセス管理は、お客様の責任です。

### 管理者検疫を設定する

1. 侵害を検出するファイル ポリシーを設定します。 これらの種類のポリシーの例を次に示します。

    - SharePoint Online の秘密度ラベルなどのメタデータのみのポリシー
    - クレジット カード番号を検索するポリシーなどのネイティブ データ損失防止 (DLP) ポリシー
    - Vontu を検索するポリシーなどの ICAP サードパーティ ポリシー
2. 検疫の場所を設定します。

    1. Microsoft 365 SharePoint または OneDrive for Businessの場合、次のように設定するまで、ポリシーの一部として管理者検疫にファイルを配置することはできません。

        [Image: 検疫の警告。]

        管理者検疫設定を設定するには、Microsoft Defender ポータルで **[設定]** を選択します。 次に、[ **Cloud Apps**] を選択します。 [**Information Protection**] で、[**検疫の管理**] を選択します。 検疫フォルダーの場所のサイトと、ファイルが検疫されたときにユーザーが受け取るユーザー通知を指定します。

        [Image: 検疫設定。]

        注:

        Defender for Cloud Apps選択したサイトに検疫フォルダーを作成します。
    2. Box の場合、検疫フォルダーの場所とユーザー メッセージはカスタマイズできません。 フォルダーの場所は、Box をDefender for Cloud Appsに接続した管理者のドライブであり、ユーザー メッセージは次のとおりです。このファイルは、会社のセキュリティとコンプライアンス ポリシーに違反する可能性があるため、管理者のドライブに検疫されました。 IT 管理者にお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/use-case-information-protection"} -->
## Microsoft Purview Information Protectionから秘密度ラベルを自動的に適用する - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-information-protection
- Service: defender-for-cloud-apps
- Article date: 2023-08-08
- Summary: このチュートリアルでは、Microsoft Defender for Cloud AppsのMicrosoft Purview Information Protectionから秘密度ラベルを自動的に適用する方法について説明します。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

完璧な世界では、すべての従業員が情報保護の重要性を理解し、ポリシー内で作業します。 しかし、実際には、会計に取り組むパートナーが、間違ったアクセス許可を持つドキュメントをOneDrive for Businessリポジトリにアップロードする可能性があります。 1 週間後に、企業の機密情報が競合企業に漏洩したことを認識します。 Microsoft Defender for Cloud Appsは、この種の災害が発生する前に防止するのに役立ちます。 この機能は、Box、SharePoint、OneDrive for Businessで使用できます。 秘密度ラベルの適用は、使用可能な [ガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)の長い一覧の 1 つです。

このチュートリアルでは、クラウド ストレージに保存されているドキュメントに設定されているパブリック アクセス許可を特定する方法について説明します。これにより、侵害が発生したときにアラートが表示されます。 さらに、Microsoft Purview Information Protection**機密**機密ラベルを自動的に適用して、ファイルに追加の暗号化を提供できます。

- データ保護を設定する
- ポリシーを検証する

### 強化されたデータ レベルの暗号化保護

Microsoft Purview Information Protectionとの統合Defender for Cloud Apps、ファイルを自動的に暗号化することで、追加レベルの保護が可能になります。 Microsoft Purview Information Protectionがファイルを暗号化すると、Microsoft 365 などのMicrosoft Purview Information Protectionをサポートするアプリケーションは、ファイルを開く方法を知り、秘密度ラベルに設定されているアクセス許可を受け入れられます。 ラベルを使用して、特定の保護規則を適用します。 たとえば、開くことができるが、共有、印刷、転送、または編集できないファイルを設定します。

この強力なレベルの保護は、ファイルと共に移動します。 ファイルを送信、コピー、またはオンライン ストレージ アプリに保存した場合、ファイルは引き続き保護されます。 従業員の 1 人が、そのファイルを含むサム ドライブを失った場合、ファイルはロックされます。 誰かがファイルを開こうとすると、ファイル所有者はアラートを受け取ります。 Defender for Cloud Appsを使用すると、保護を自動的に適用できます。 たとえば、クレジットカード番号を持つファイル、または財務部門によってアップロードされ、外部で共有されているすべてのファイルを、秘密度ラベルで自動的に保護するように設定します。

### 脅威

organizationのユーザーは、顧客の機密情報ファイルをOneDrive for Businessに保存し、organizationのすべてのユーザーと共有するように設定します。 ユーザーは、直属のチームだけでなく、サポート スタッフ全体がそのOneDrive for Business アカウントにアクセスできる点に気付いていません。 このアクセスには、時折オフィスに立ち寄るベンダー、パートナー、訪問者が含まれます。 organizationのOneDrive for Business アカウントにアクセスできるユーザーは、その情報にアクセスできるようになりました。 アクセスがorganizationにとって危険であるだけでなく、多くの国/地域の個人情報規制に反して法的な問題が発生する可能性があります。

### 解決策

Defender for Cloud AppsとMicrosoft Purview Information Protectionを使用して、データに続く永続的な保護の分類と保護情報を埋め込むため、保存場所や共有相手に関係なく保護された状態を維持します。 この保護により、同僚、顧客、パートナーとデータを安全に共有できます。 データにアクセスできるユーザーと、データに対して何ができるかを定義します。 たとえば、ユーザーはファイルの表示と編集を許可しますが、印刷や転送はできません。 また、コラボレーターの削除や共有機能の削除など、Defender for Cloud Appsでサポートされている他の[ガバナンス アクション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-actions)をファイルに追加することもできます。

### 前提条件

- テナント[のDefender for Cloud AppsとMicrosoft Purview Information Protectionを有効にします](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)。

### データ保護を設定する

OneDrive for Business アカウントに保存されているファイルでクレジット カード番号を検索するポリシーを設定しましょう。 ファイルが見つかったら、秘密度ラベルを自動的に適用し、そのラベルを持つすべてのファイルに対する動作を制御します。

1. 特定のOneDrive for Business フォルダーに格納されている機密データを暗号化するポリシーを設定して、OneDrive for Businessに格納するデータの保護を開始します。

    1. Microsoft Defender ポータルの **[Cloud Apps**] で、[[**ポリシー**](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)] -&gt;**[ポリシー管理]** を選択します。
    2. [ **ポリシーの作成**&gt;**ファイル ポリシー] を選択します**。
    3. [**ファイル ポリシーの作成**] ページで、[*ポリシー名*] ボックスに**「OneDrive データ保護**」と入力します。
    4. **次のすべての領域に一致するファイル**で、独自の機密データを対象とするフィルターを作成します。 以下に例を示します。

        1. **[フィルターの追加]** を選択し、**[フィルターの選択]** オプション &gt;** [親フォルダー] **&gt;** [等しい] **&gt;** [フォルダーの選択]** を選択します。
        2. [ **フォルダーの選択** ] ダイアログで、 **Sales West** などの監視するフォルダーを選択し、[完了] を選択 **します**。
        3. もう一度 **[フィルターの追加]** を選択し、**[コラボレーター]**&gt;**[グループ]**&gt;**[含む]**&gt;**[財務]** を選択します。
    5. 信用カード情報を含むファイルを検索する検査方法を定義します。

        1. [ **検査方法** ] ドロップダウンから、[ **データ分類サービス**] を選択します。
        2. **検査の種類**&gt;**機密情報の種類**&gt;**クレジット カード番号**&gt;**完了** を選択します。 機密情報の種類を選択するときは、[**検索**] ボックスに**「クレジット**」と入力し、**Enter キー**を押して一覧表示されている種類をフィルター処理します。
    6. [**ガバナンス アクション**] 領域で、[**Microsoft OneDrive for Business**] ドロップダウンを展開し、[**秘密度ラベルの適用**] を選択します。 適用するラベル ( **Confidential - Finance など)** を選択します。

        [Defender for Cloud AppsはMicrosoft Purview Information Protectionと統合されているため](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)、データの保護に使用する秘密度ラベルの既存の一覧から選択できます。
    7. **[作成]** を選択します。

### 一致を調査する

選択したフォルダー内のクレジット カード情報を監視するようにポリシーを設定した後、次の手順を実行して、一致が見つかった場合は調査します。

1. [クラウド **アプリ**のMicrosoft Defender XDR] ナビゲーション メニューで、[ポリシー] **&gt; [ポリシー管理**] を選択します。
2. 前に作成したポリシーを選択し、[**ポリシーの一致の表示**] を選択します。
3. そのポリシーに対してトリガーされた一致を確認します。 展開する特定のファイルを選択して、選択したファイルと一致するその他のポリシーなど、詳細を確認します。

### ポリシーを検証する

1. アラートをシミュレートするには、ポリシーで定義したOneDrive for Business フォルダーにシミュレートされたクレジット カード番号を含むファイルを作成します。
2. 新しい一致がすぐに表示されるポリシー レポートに移動します。
3. 一致するものを選択して、保護されたファイルを確認できます。 一致自体は、機密データを保護するようにマスクされます。

注:

- Defender for Cloud Appsでは、現在、Box、GSuite、SharePoint、OneDrive for business での秘密度ラベルの自動適用がサポートされています。
- ドキュメントにDefender for Cloud Appsラベルが付いている場合、ヘッダー、フッター、透かしなどの視覚的なマーキングは適用されません。 詳細については、「[秘密度ラベルについて](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/sensitivity-labels)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/use-case-proxy-block-session-aad"} -->
## 条件付きアクセス アプリ制御を使用して機密情報のダウンロードをブロックする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-proxy-block-session-aad
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: このチュートリアルでは、Microsoft Entra ID の条件付きアクセス アプリ制御を使用して、アンマネージド デバイスによる機密データのダウンロードからorganizationを保護するシナリオについて説明します。

今日のIT管理者は板挟みになっています。 従業員の生産性を高めたいと考えています。 つまり、従業員は、任意のデバイスからいつでも作業できるようにアプリにアクセスできます。 ただし、独自の情報や特権情報を含む会社の資産を保護する必要があります。 従業員がデータを保護しながらクラウド アプリにアクセスできるようにする方法 **このチュートリアルでは、管理されていないデバイスまたは会社外のネットワークの場所からエンタープライズ クラウド アプリの機密データにアクセスできるユーザーによるダウンロードをブロックできます。**

このチュートリアルでは、次の方法について学ぶことができます。

- 管理されていないデバイスのブロック ダウンロード ポリシーを作成する
- ポリシーを検証する

### 脅威

organizationのアカウント マネージャーは、週末に自宅から Salesforce で個人用ノート PC に何かをチェックしたいと考えています。 Salesforce データには、クライアントクレジットカード情報や個人情報が含まれる場合があります。 ホーム PC は管理対象外です。 Salesforce から PC にドキュメントをダウンロードすると、マルウェアに感染している可能性があります。 デバイスを紛失したり盗難に遭ったりした場合、パスワードで保護されていない可能性があり、拾った人なら誰でも機密情報にアクセスできてしまうおそれがあります。

この場合、ユーザーは、Microsoft Entra ID を使用して、会社の資格情報を使用して Salesforce にサインインします。

### 解決策

Defender for Cloud Apps の条件付きアクセス アプリ制御を使用してクラウド アプリの使用を監視および制御し、組織を保護します。

### 前提条件

- Microsoft Entra ID P1 ライセンスの有効なライセンス、または ID プロバイダー (IdP) ソリューションで必要なライセンス
- Salesforce のMicrosoft Entra条件付きアクセス ポリシー
- Microsoft Entra ID アプリとして構成された Salesforce

### 管理されていないデバイスのブロック ダウンロード ポリシーを作成する

この手順では、デバイスの状態に基づいてセッションを制限できる、Defender for Cloud Apps セッション ポリシーのみを作成する方法について説明します。

*デバイスを条件*として使用してセッションを制御するには、Defender for Cloud Appsアクセス ポリシーも作成する必要があります。 詳細については、「[Microsoft Defender for Cloud Apps アクセス ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/access-policy-aad)」を参照してください。

**セッション ポリシーを作成するには**

1. [Microsoft Defender ポータル](https://security.microsoft.com)の **[Cloud Apps**] で、[**ポリシー**&gt;**ポリシー管理]** を選択します。
2. [ポリシー] ページ **で** 、[ **ポリシーの作成**&gt;**Session ポリシー**] を選択します。
3. [ **セッション ポリシーの作成** ] ページで、ポリシーに名前と説明を付けます。 たとえば、 **管理されていないデバイスの Salesforce からのダウンロードをブロックします**。
4. **ポリシーの重大度**と**カテゴリ**を割り当てます。
5. [ **セッション制御の種類**] で、[ **ファイルのダウンロードの制御 (検査あり)]** を選択します。 この設定を使用すると、Salesforce セッション内でユーザーが行うすべての操作を監視し、ダウンロードをリアルタイムでブロックおよび保護することができます。
6. [ **アクティビティ ソース** ] の [ **次のセクションすべてに一致するアクティビティ** ] で、フィルターを選択します。

    - **デバイス タグ**: **[等しくない**] を選択します。 [**Intune 準拠**]、[**ハイブリッド Azure AD 参加済み**]、または **[有効なクライアント証明書**] を選択します。 選択は、管理対象デバイスを識別するためにorganizationで使用される方法によって異なります。
    - **アプリ**: **自動 Azure AD オンボーディング**&gt;**等しい**&gt;**Salesforce**を選択します。
7. または、企業ネットワークに含まれていない場所のダウンロードをブロックすることもできます。 次のすべてのセクションに**一致するアクティビティ**の [**アクティビティ ソース**] で、次のフィルターを設定します。

    - **IP アドレス** または **場所**: これら 2 つのパラメーターのいずれかを使用して、企業以外の場所または不明な場所を特定し、そこからユーザーが機密データにアクセスしようとしている可能性があります。

    注:

    アンマネージド デバイスと企業以外の場所の両方からのダウンロードをブロックする場合は、2 つのセッション ポリシーを作成する必要があります。 1 つのポリシーは、場所を使用して **アクティビティ ソース** を設定します。 もう 1 つのポリシーは、 **アクティビティ ソース** を非管理対象デバイスに設定します。

    - **アプリ**: **自動 Azure AD オンボーディング**&gt;**等しい**&gt;**Salesforce**を選択します。
8. [次**のセクションすべてに一致するファイル**] の [**アクティビティ ソース**] で、次のフィルターを設定します。

    - **秘密度ラベル**: Microsoft Purview Information Protectionの秘密度ラベルを使用する場合は、特定のMicrosoft Purview Information Protection秘密度ラベルに基づいてファイルをフィルター処理します。
    - **[ファイル名**] または [**ファイルの種類] を**選択して、ファイル名または種類に基づいて制限を適用します。
9. **コンテンツ検査**を有効にして、内部 DLP が機密コンテンツのファイルをスキャンできるようにします。
10. **アクション**で、**ブロック**を選択します。 ファイルをダウンロードできないときにユーザーが受け取るブロック メッセージをカスタマイズします。
11. ポリシーが一致したときに受信するアラートを構成します。たとえば、アラートが多くなりすぎないように制限や、アラートを電子メールとして取得するかどうかを指定します。
12. **[作成]** を選択します。

### ポリシーを検証する

1. アンマネージド デバイスまたは企業以外のネットワークの場所から、ブロックされたファイルのダウンロードをシミュレートするには、アプリにサインインします。 次に、ファイルをダウンロードしてみてください。
2. ファイルはブロックする必要があり、前に定義したメッセージを受信する必要があります。[ **ブロック メッセージのカスタマイズ**] の下にあります。
3. [Microsoft Defender ポータル](https://security.microsoft.com)の **[Cloud Apps] で**、[**ポリシー]** に移動し、[**ポリシー管理**] を選択します。 次に、作成したポリシーを選択してポリシー レポートを表示します。 セッション ポリシーの一致がすぐに表示されます。
4. ポリシー レポートでは、セッション制御のためにMicrosoft Defender for Cloud Appsにリダイレクトされたサインインと、監視対象のセッションからダウンロードまたはブロックされたファイルを確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/user-activity-policies"} -->
## アクティビティ ポリシーの作成 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-activity-policies
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud Appsでアクティビティ ポリシーを作成および管理し、ユーザーアクションの監視、強制の自動化、疑わしいアクティビティのアラートの生成を行います。

アクティビティ ポリシーを使用すると、アプリ プロバイダーの API を使用して、さまざまな自動プロセスを適用できます。 これらのポリシーを使用すると、さまざまなユーザーによって実行される特定のアクティビティを監視したり、特定の種類のアクティビティの予期しない高いレートに従ったりすることができます。

アクティビティ検出ポリシーを設定すると、アラートの生成が開始されます。アラートは、ポリシーの作成後に発生するアクティビティでのみ生成されます。

注:

- 1 日あたり 200,000 件を超える一致をトリガーするポリシー、または 3 時間あたり 100,000 件の一致をトリガーするポリシーは、自動的に無効になる場合があります。 追加のフィルターを追加してポリシーを絞り込んだり、レポート目的でポリシーを使用している場合は、 [代わりにアクティビティ フィルターをクエリとして保存](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters-queries#activity-queries) することを検討してください。
- 新しいポリシーの設定からデプロイまで、最大で 15 分かかる場合があります。

### アクティビティポリシーのカスタムアラートを作成する

アクティビティ ポリシーを使用すると、ユーザー アクティビティが検出されたときにカスタム アラートを送信したり、アクションを実行したりできます。 たとえば、次のように毎回知りたいとします。

- ユーザーがサインインしようとして、1 分で 70 回失敗する
- ユーザーが 7,000 個のファイルをダウンロードする
- ユーザーがなじみのない国/地域からログインしている

ポリシーで定義されたアクティビティが検出された際に、自分またはユーザーにアラートを送信するように設定できます。 調査が完了するまで、影響を受けたユーザーを停止することも可能です。

新しいアクティビティ ポリシーを作成するには、次の手順に従います。

1. Microsoft Defender ポータルの **[Cloud Apps]** で、[**ポリシー**] -&gt;**Policy 管理**に移動します。 次に、[ **脅威の検出** ] タブを選択します。
2. [ **ポリシーの作成** ] を選択し、[ **アクティビティ ポリシー**] を選択します。

    [Image: [アクティビティ ポリシー] オプションを含む [ポリシーの作成] メニューを示す [脅威の検出] タブのスクリーンショット。]
3. ポリシーテンプレートの詳細については、「ポリシーを使用して [クラウド アプリを制御](https://learn.microsoft.com/ja-jp/defender-cloud-apps/control-cloud-apps-with-policies)する」を参照してください。テンプレートに基づく場合は、ポリシーに名前と説明を付けます。
4. このポリシーをトリガーするアクションまたはその他のメトリックを設定するには、 **アクティビティ フィルター**を使用します。

    指定したフィルター フィールドに値がある結果のみを含めるために、 **is set** テストを使用して同じフィールドをもう一度追加することをお勧めします。 たとえば、指定した国やリージョンの一覧を **[場所]***[次の値と等しくない]* でフィルター処理する場合、**[場所]***[が設定されている]* のフィルターも追加します。 [ **結果の編集とプレビュー**] を選択して、フィルターの結果をプレビューすることもできます。 以下に例を示します。

    [Image: 「場所が一致しない」フィルターと「場所が設定されている」フィルターを併用したアクティビティ フィルター構成のスクリーンショット。]

    フィルターが *次と等しくない* に設定され、属性がイベントに存在しない場合、イベントはフィルター処理されません。たとえば、**デバイス タグが Microsoft Entra ハイブリッド参加済みと等しくない**でフィルター処理した場合、デバイスが Microsoft Entra 参加済みであっても、**デバイス タグ**を含まないイベントは除外されません。

    ゲスト ユーザーの場合、グループ **からユーザー** フィルターがドメインによってアカウントを認識しない場合があります。 すべてのゲスト ユーザーが確実に含まれるようにするには、ポリシーのニーズを満たす場合は、 **外部ユーザー** をグループとして使用します。
5. [ **ポリシーのフィルターの作成**] で、ポリシー違反がトリガーされるタイミングを選択します。 **単一アクティビティ**がフィルターと一致する場合、または指定した数の**繰り返しアクティビティ**が検出された場合にのみトリガーするように選択します。

    - **[繰り返しアクティビティ**] を選択した場合は、[**1 つのアプリで] を**設定できます。 この設定は、同じアプリで繰り返しアクティビティが発生した場合にのみ、ポリシーの一致をトリガーします。 たとえば、Box から 30 分で 5 回ダウンロードすると、ポリシーの一致がトリガーされます。
6. [アラート] セクション **で** 、必要に応じて次のいずれかのアクションを構成します。

    - **ポリシーの重大度を持つ一致するイベントごとにアラートを作成する**
    - **電子メールとしてアラートを送信する**
    - **ポリシーごとの 1 日あたりのアラートの制限**。 ガバナンス アクションは、1 日のアラート制限の影響を受けないことを確認してください。
    - **Power Automate にアラートを送信する**
7. 一致が見つかったときに実行するアクションを構成 **します** 。

次の例を見てみましょう。

- 失敗した複数のログイン

    短時間で多数の失敗したログインが発生したときにアラートを受け取るようにポリシーを設定できます。 この種のポリシーを構成するには、[新しいアクティビティ ポリシー] ページで適切な **アクティビティ フィルター** を選択します。

    [ **アクティビティ フィルター** ] フィールドの下で、アラートをトリガーするパラメーターを構成します。

    [Image: 設定された期間内に失敗した複数のサインイン試行を検出するように構成されたポリシーのスクリーンショット。]
- ダウンロード率が高い

    予期しないレベルまたは非特徴的なレベルのダウンロード アクティビティがあった場合にアラートを受け取るようにポリシーを設定できます。 この種のポリシーを構成するには、[ **レート** パラメーター] で、アラートをトリガーするパラメーターを選択します。

    [Image: 高いダウンロードレートを検出するように構成されたポリシーの例のスクリーンショット。]

### アクティビティ ポリシーリファレンス

このセクションでは、アクティビティポリシーの種類、その構成要素、各ポリシーで設定可能なフィールドについて説明します。

**アクティビティ ポリシー**は API ベースのポリシーであり、クラウドでorganizationのアクティビティを監視できます。 ポリシーでは、デバイスの種類と場所を含む 20 を超えるファイル メタデータ フィルターが考慮されます。 ポリシーの結果に基づいて通知を生成し、ユーザーをクラウド アプリから中断できます。 各ポリシーは、次の部分で構成されます。

- アクティビティ フィルター – メタデータに基づいて詳細な条件を作成できます。
- アクティビティの一致パラメーター – アクティビティがポリシーと一致すると見なされる回数のしきい値を設定できます。 ポリシーに一致するために必要な繰り返しアクティビティの数を指定します。 たとえば、ユーザーが 2 分間にログイン試行に 10 回失敗した場合に警告するようにポリシーを設定します。 既定では、 **アクティビティの一致パラメーター** は、すべてのアクティビティ フィルターを満たす 1 つのアクティビティごとに一致を発生させます。

    - **繰り返しアクティビティ**を使用すると、繰り返されるアクティビティの数、アクティビティがカウントされる期間の期間を設定できます。 また、すべてのアクティビティを同じユーザーと同じクラウド アプリで実行することを指定することもできます。
- アクション – ポリシーは、違反が検出されたときに自動的に適用できる一連のガバナンス アクションを提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/user-groups"} -->
## 接続されているアプリからユーザー グループをインポートする - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/user-groups
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、接続されているアプリからDefender for Cloud Appsにユーザー グループをインポートする手順について説明します。

API コネクタを使用してアプリを接続する場合、Microsoft Defender for Cloud Appsを使用すると、ユーザー グループ (Microsoft 365 や Microsoft Entra ID など) をインポートできます。 ユーザー グループには、次の 2 種類があります。

- **自動グループ:**自動グループは、既定でMicrosoft Defender for Cloud Appsによって作成されます。 たとえば、**外部**と呼ばれる自動ユーザー グループがあり、organizationの外部にあるすべてのアプリのすべてのユーザーを結合し、ファイルにアクセスしたり、テナント内のユーザー アクティビティに参加していたりします。 Defender for Cloud Appsには、次の自動グループが存在します。

    - 外部
    - Dropbox 管理者
    - Microsoft 365 管理者
    - Google ワークスペース管理者
    - Box 管理者
    - Salesforce システム管理者など、すべての Salesforce 標準プロファイルとカスタム プロファイル。 [Salesforce標準プロファイル](https://help.salesforce.com/s/articleView?id=sf.standard_profiles.htm)の全リストをご覧ください。
- **インポートされたグループ:** 接続されているアプリから任意のグループをインポートできます。 たとえば、Microsoft 365 (Active Directory) やその他の接続済みアプリからユーザー グループをインポートできます。 これらのグループを使用すると、組織全体や特定のユーザーを調べることではなく、特定のグループを調べることによって、組織内の脅威を検索できます。

    インポートされたユーザー グループを使用する一般的なシナリオは次のとおりです。

    - 人事担当者が見るドキュメントの調査。
    - エグゼクティブ グループで異常なことが発生しているかどうかを確認します。
    - 管理者グループのユーザーが米国外でアクティビティを実行したかどうかを確認します。

### 接続されたアプリからユーザーグループをインポートする

1. Defender ポータルで、[**Cloud Apps &gt; System &gt; ユーザー グループ&gt; + ユーザー グループのインポート&gt;設定]** を選択します。
2. [ **ユーザー グループのインポート** ] ウィンドウで、ユーザー グループをインポートするアプリを選択します。 表示されるアプリは、デプロイしたコネクタによって異なります。
3. インポートするグループを選択します。 このリストには、アプリ内の既存のユーザー グループの最初の 50 グループが含まれています。 グループが表示されない場合は、リストの上の検索フィールドに検索テキストを入力します。

    新しいグループを一覧に追加するには、アプリ自体で追加し、Microsoft Defender ポータルに戻って新しいグループを一覧に表示します。
4. (省略可能)インポート プロセスが完了したときに電子メールで通知されるように選択します。
5. **[インポート]** を選択します。

    インポートが完了したら、[ **ユーザー グループ** ] ページからグループを選択して、すべてのグループ メンバーの一覧を表示します。 使用されているアプリやアカウント アクティビティの概要など、詳細については、グループ メンバーを選択してさらにドリルダウンします。 インポートされたグループは、 **アクティビティ ログ** で調査するときやポリシーを作成するときにフィルターとして選択することもできます。 グループ メンバーは、Active Directory Connect の場合と同様に、インポートされたグループに対して自動的に同期されます。

注:

- インポートされるユーザー グループの最大数は 500 です。
- アクティブなユーザーのみが、インポートされたグループの一部としてインポートされます。 中断、削除、または無効になっているユーザーは無視されます。
- インポートされたユーザー グループがフィルターで使用できるようになるまで、短い遅延が発生する可能性があります。
- ユーザー グループをインポートした後に実行されたアクティビティのみが、ユーザー グループのメンバーによって実行されたものとしてタグ付けされます。
- 最初の同期後、通常、グループは 1 時間ごとに更新されます。 ただし、さまざまな要因により、数時間かかる場合があります。
- ユーザー名には、標準の英数字 (a~ z、A ~ Z、0 ~ 9) のみを含める必要があります。 ~ や # などの特殊文字を持つユーザー名はサポートされていません。

ユーザー グループ フィルターの使用方法の詳細については、「 [アクティビティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/activity-filters)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/what-is-defender-for-cloud-apps"} -->
## 概要 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps
- Service: defender-for-cloud-apps
- Article date: 2024-06-14
- Summary: この記事では、Microsoft Defender for Cloud Appsとそのしくみについて説明します。

ヒント

Microsoft 365 Cloud App Securityをお探しの場合があります。 詳細については、「[Microsoft Defender for Cloud Appsと Microsoft 365 Cloud App Securityの違いについて」](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-o365)を参照してください。

サービスとしてのソフトウェア (SaaS) アプリは、ハイブリッド作業環境全体でユビキタスであり、SaaS アプリとそれらが格納する重要なデータを保護することは、組織にとって大きな課題です。 アプリの使用の増加と、会社の境界外の会社のリソースにアクセスする従業員との組み合わせにより、新しい攻撃ベクトルも導入されました。 これらの攻撃に効果的に対処するには、セキュリティ チームには、クラウド アクセス セキュリティ ブローカー (CASB) の従来のスコープを超えて、クラウド アプリ内のデータを保護するアプローチが必要です。

[Image: Defender for Cloud アプリの柱の図。]

Microsoft Defender for Cloud Appsは、SaaS アプリケーションに対して完全な保護を提供し、次の機能領域でクラウド アプリ データを監視および保護するのに役立ちます。

- シャドウ IT 検出、クラウド アプリの使用状況の可視化、クラウド内のどこからでもアプリベースの脅威に対する保護、情報保護とコンプライアンス評価など、**クラウド アクセス セキュリティ ブローカー (CASB) の基本的な機能**。
- **SaaS セキュリティ体制管理 (SSPM) 機能**により、セキュリティ チームはorganizationのセキュリティ体制を改善できます
- Microsoft の拡張検出と応答 (XDR) ソリューションの一環として、高度な攻撃の完全なキル チェーン全体でシグナルと可視性の強力な相関関係を実現する**高度な脅威保護**
- **アプリ間の保護**。重要なデータとリソースに対するアクセス許可と特権を持つ OAuth 対応アプリにコア脅威シナリオを拡張します。

### SaaS アプリケーションの検出

Defender for Cloud Appsは、SaaS アプリの使用状況とリソースから環境に対するリスクの全体像を示し、使用されている内容とタイミングを制御できます。

- **識別**: Defender for Cloud アプリは、ネットワーク トラフィックの評価と広範なアプリ カタログに基づくデータを使用して、organization全体でユーザーがアクセスするアプリを識別します。 Defender for Cloud Appsでは、企業ネットワーク上と社外の両方で実際に使用されているアプリの詳細が提供されます。

    Defender for Cloud Appsは、すべてのクラウド サービスを検出し、それぞれにリスク ランクを割り当て、サインインできるすべてのユーザーとサードパーティ製アプリも識別します。
- **評価**: 検出されたアプリを 90 を超えるリスク インジケーターを評価し、検出されたアプリを並べ替え、組織のセキュリティとコンプライアンス体制を評価できるようにします。
- **管理**: 24 時間体制でアプリを監視するポリシーを設定します。 たとえば、異常な動作が発生した場合 (異常な使用量の急増など)、自動的にアラートが表示され、アクションに誘導されます。

詳細については、「 [クラウド検出を設定する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)」を参照してください。

### SaaS セキュリティ体制管理 (SSPM)

organizationのセキュリティ体制を最適化することは重要な重点領域ですが、セキュリティ チームは、各アプリのベスト プラクティスを個別に調査する必要があります。 Defender for Cloud Appsは、構成の誤りを確認し、接続されている各アプリのセキュリティ体制を強化するための特定のアクションを推奨することで役立ちます。 推奨事項は、インターネット セキュリティセンターなどの業界標準に基づいており、特定のアプリ プロバイダーによって設定されたベスト プラクティスに従います。

Defender for Cloud Appsは、サポートされている接続されているアプリに対して、Microsoft セキュア スコア の SSPM データを自動的に提供します。 詳細については、「 [ユーザー、アプリ ガバナンス、およびセキュリティ構成の可視性](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#user-app-governance-and-security-configuration-visibility)」を参照してください。

### 情報保護

Defender for Cloud Appsは、データ損失防止 (DLP) 機能を使用して機密情報を識別して制御するのに役立ち、検出されたコンテンツの秘密度ラベルに対応するのに役立ちます。

Microsoft Purview とのDefender for Cloud Apps統合により、セキュリティ チームは、情報保護ポリシーですぐに使用できるデータ分類の種類を利用することもできます。 Microsoft は、データがアクセスされている場所に関係なく、データが確実に保護されるように、広範なデータ損失保護機能を提供します。

Defender for Cloud Apps SaaS アプリに接続して、機密データを含むファイルをスキャンし、どのデータがどこに格納され、誰がアクセスするかを明らかにします。 このデータを保護するために、組織は次のようなコントロールを実装できます。

- 秘密度ラベルを適用する
- アンマネージド デバイスへのダウンロードをブロックする
- 機密ファイルの外部コラボレーターを削除する

詳細については、「[Microsoft Purview Information Protectionの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration)」を参照してください。

### 拡張検出と対応（XDR）における継続的な脅威保護

クラウド アプリは引き続き企業データを流出させようとする敵対者のターゲットですが、高度な攻撃は多くの場合、モダリティを越え、最も一般的なエントリ ポイントとしてメールから横方向に移動し、エンドポイントと ID を侵害してから、最終的にアプリ内データにアクセスします。

Defender for Cloud Appsは、組み込みのアダプティブ アクセス制御 (AAC) を提供し、ユーザーとエンティティの動作分析 (UEBA) を提供し、マルウェアの軽減に役立ちます。

Defender for Cloud Appsは、Microsoft Defenderに直接統合され、Microsoft Defender スイートからのクロスドメイン信号を関連付け、インシデント レベルの検出、調査、強力な応答機能を提供します。 SaaS セキュリティをMicrosoftの統合されたセキュリティ エクスペリエンスに統合することで、SOC チームは完全なキル チェーンの可視性を実現し、運用効率と有効性を向上させることができます。

詳細については、[Microsoft DefenderのMicrosoft Defender for Cloud Appsを](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-defender-cloud-apps)参照してください。

### アプリ ガバナンスによるアプリ間保護

OAuth アプリは、多くの場合、気付かれない動作をしますが、従業員の代わりに他のアプリのデータにアクセスするための広範なアクセス許可を持ち、OAuth アプリが侵害を受けやすくなります。

Defender for Cloud Appsは、OAuth アプリのセキュリティのギャップを埋め、アプリケーション ガバナンスを使用してアプリ間データ交換を保護するのに役立ちます。 未使用のアプリを把握し、有効な資格情報と期限切れの資格情報の両方を監視して、組織で使用されるアプリを適切に管理し、アプリの健全性を維持します。

詳細については、「[Microsoft Defender for Cloud Appsのアプリ ガバナンス](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-manage-app-governance)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/working-with-app-page"} -->
## アプリ ページの操作 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-app-page
- Service: defender-for-cloud-apps
- Article date: 2024-05-15
- Summary: この記事では、Defender for Cloud Appsでのアプリ ページの動作について説明します。

クラウド アプリケーションは、組織内の重要なエンティティとなり、生産性が向上し、リモート作業が可能になりました。 これらのアプリケーションの導入が増加するにつれて、セキュリティとコンプライアンスの管理者は、クラウド アプリケーションの使用によってorganizationが公開される可能性があるリスクに対処する必要があります。

純粋な Web アプリ全体でも、毎日追加される OAuth アプリでも、シャドウ IT は非常に重要であり、organizationでこのような種類のエンティティを処理するための専用のエクスペリエンスが必要です。

管理者は、organizationに最適な意思決定を行うために、使用中のアプリケーションに関するすべてのリスクと使用状況に関する情報を取得できる必要があります。

Microsoft Defender for Cloud Appsのアプリ エクスペリエンスは、organizationでのアプリの使用状況の必要な概要と、アプリがorganizationを公開する可能性があるリスクを組み合わせて提供します。 1 つのエクスペリエンスですべてのアプリのシャドウの使用状況とリスクを確認できるようにすることで、管理者は、organizationでのアプリの使用状況に関するコンテキスト内の迅速な決定を行うことができます。

このエクスペリエンスでは、Defender for Cloud Appsの純粋なシャドウ IT 検出機能の一部として検出されたアプリと、Microsoft 365 アプリの OAuth アプリ検出の一環として検出された OAuth アプリの両方について説明します。

### 検出されたクラウド アプリ

ここでは、アプリの高レベルの使用状況の統計を確認し、organizationでアプリを使用して上位のエンティティを理解し、使用状況の傾向を特定し、organizationの潜在的なリスクを確認できます。

[Image: [アプリ] ページの [概要] タブ。]

[[情報](https://learn.microsoft.com/ja-jp/defender-cloud-apps/risk-score)] タブでアプリのリスクに影響を与える 90 を超えるリスク インジケーターについて理解することで**、アプリのリスクの**調査を続けます。

[Image: [アプリ] ページの [情報] タブ。]

アプリの使用状況の傾向を詳しく調べ、使用状況の急増、データのアップロード、トランザクション、トラフィックの合計など、さまざまなディメンションにわたる上位エンティティを特定します。

上位 100 人のユーザー、ソース IP、デバイス ( [Defender for Endpoint 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration) が有効な場合) を表示して調査を続行し、追加のエンティティ コンテキストで調査を続行できるようにします。

[Image: [アプリ] ページの [Cloud Apps の使用状況] タブ。]

[Image: [アプリ] ページの [Cloud Apps の使用状況] タブでユーザーを調査します。]

[Image: [アプリ] ページの [Cloud Apps の使用状況] タブでデバイスを調査します。]

リスクとアプリケーションの使用状況を分析した後、管理者はアプリ アクションを使用して、このアプリケーションに適用するアプリ コントロールを決定できます。 管理者は、次の方法でクラウド アプリケーションを制御できます。

- 組み込みのタグを使用してアプリにタグを付け、ネットワーク 層 (エンドポイントまたは統合されたサード パーティ製ネットワーク アプライアンス) にさらにアクセス制御を適用します。 詳細については、「 [検出されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery)」を参照してください。
- ログインを管理し、必要に応じてユーザーを管理するために、アプリを Microsoft Entra ID に登録します。 詳細については、「 [テナントにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/azure/active-directory/manage-apps/add-application-portal)」を参照してください。
- 条件付きアクセス アプリ制御を使用して、ユーザー セッションを監視および制御し、危険なアクションを防ぎ、潜在的なデータ流出を回避します。 詳細については、「[条件付きアクセス アプリ制御を使用してアプリMicrosoft Defender for Cloud Apps保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)する」を参照してください。
- 該当する場合は、Defender for Cloud Appsのアプリ コネクタを介してアプリを接続します。 詳細については、「アプリの [接続](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)」を参照してください。

### 検出された OAuth アプリ

OAuth アプリの特権レベル、付与されたアクセス許可の量と種類、organization全体の同意されたユーザー、組織の資産全体でのアプリの同意と監査アクティビティの傾向を検出して確認します。

[Image: [アプリ] ページの OAuth アプリの詳細。]

ドリルダウンして OAuth アプリに関するより多くのメタデータを取得し、アプリのアクティビティとアプリの同意を調査するためにピボットし、このアプリが引き続き組織の資産にアクセスできるようにするか、アプリ アクションを使用して禁止するかを決定します。

[Image: [アプリ] ページの OAuth アプリ情報と使用状況。]

### クライアント アプリ コンテキスト (プレビュー)

注:

これはプレビュー機能であり、クラウド アプリとクライアント アプリ間の完全なマッピングを保証するものではありません。 既知のクライアント アプリが検出されたクラウド アプリにマップされていない場合は、 [サポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-cloud-apps/support-and-ts)。 クライアント アプリ コンテキストは、検出されたクラウド アプリでのみ使用できます。 organizationで検出されたクライアント アプリの完全な一覧を表示するには、Microsoft Defender for Endpoint[の脅威の脆弱性管理に関する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/next-gen-threat-and-vuln-mgt)ページを参照してください。

Microsoft Defender for Endpointの脅威の脆弱性管理ソリューションを使用しているお客様の場合は、organizationでアプリの完全な使用コンテキストをよりよく理解するために、エクスペリエンスの一部としてクライアント アプリ コンテキストを利用できます。 たとえば、WhatsApp Web アプリが検出され、WhatsApp クライアントがorganization全体にインストールされている場合、WhatsApp クライアントのインストールとバージョンの弱点に関する情報がクラウド アプリの [概要] タブに表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/working-with-the-regex-engine"} -->
## Defender for Cloud Appsの正規表現エンジンを使って作業してください - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-the-regex-engine
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: Microsoft Defender for Cloud Appsのポリシーで正規表現を使い、テキストパターンを照合し、構文の制限を理解し、コンテンツ検査条件を細かくします。

重要

ファイル ポリシーは、2027 年 1 月 6 日に廃止されます。 ファイル ベースのデータ保護を維持するには、[Microsoft Purview DLP または自動ラベル付けポリシーに移行します](https://learn.microsoft.com/ja-jp/defender-cloud-apps/migrate-file-policies-to-purview)。

Microsoft Defender for Cloud Appsは、コンテンツ検査やファイルポリシーのパターンマッチングに正規表現(RegEx)をサポートしています。 この記事では、サポートされているRegEx構文、既知の制限事項、そしてポリシーの効果的な式構築に役立つ例を紹介します。

### Defender for Cloud Appsの正規表現

Microsoft Defender for Cloud Appsコンテンツ検査ポリシーでは、パターン マッチングに RegEx が使用されます。 コンテンツ検査は、ファイル ポリシーの一部として適用される場合があります。

#### 正規表現のテスト

正規表現をテストするには、次の Web サイトを使用します。

- [RegexPal正規表現テスター](https://www.regexpal.com/) - 必ず **大文字非表示**を選択してください。
- [Regex101正規表現テスター - RegEx](https://regex101.com/) の詳細な解析を提供します。

#### Defender for Cloud Appsでの正規表現の制限事項

カスタム正規表現には、次の制限事項が課されます。

- 検索は常に大文字と小文字が区別されません
- 許可される量指定子: {n,m} (n、m &lt; 10)
- すべてのグループは非キャプチャである必要があります。例: (?: xxx)

    (グループ) の代わりに (?:group) を使用します
- 許可されていない量指定子: \*、+、{n,}

    \* の代わりに を使用します {0,9}

    + を使用する代わりに {1,9}
- 許可されていないバック参照: \&lt;number&gt; または \k&lt;name&gt;

#### 正規表現の例

次の表では、式の例と、一致するかどうかについて説明します。

| 正規表現 | データ | 次と一致する |
| --- | --- | --- |
| `Colou?r (?:black&#124;blue&#124;white)` | 黒の色 白の色 赤の色 | はい はい 不要 |
| `[a-z0-9]{1,9}@[a-z0-9]{1,9}\\.[a-z]{2,}` | Some1@abc.com user@host.org @bad.com | はい はい 不要 |
| `20\d{2}-(?:0[1-9]|1[0-2])-(?:[0-2][0-9]|30|31)` | 2015-12-31 2015-01-09 1999-12-31 | はい はい 不要 |
| `d.n't\s{0,10}c.r.` | 気にしない D!n'tcor0 気にしない | はい はい 不要 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/zero-trust"} -->
## ゼロ トラストとMicrosoft Defender for Cloud Apps - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/zero-trust
- Service: defender-for-cloud-apps
- Article date: 2024-05-12
- Summary: この記事では、Microsoft Defender for Cloud Apps が Microsoft Defender XDR と共に展開された場合に、ゼロ トラスト セキュリティ戦略全体にどのように適合するかについて説明します。

[ゼロ トラスト](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-overview)は、次のセキュリティ原則のセットを設計および実装するためのセキュリティ戦略です。

| 明確に確認する | 最小限の特権アクセスを使用する | 侵害を前提とする |
| --- | --- | --- |
| 使用可能なすべてのデータ ポイントに基づいて、常に認証と承認を行います。 | Just-In-Time と Just-Enough-Access (JIT/JEA)、リスクベースのアダプティブ ポリシー、およびデータ保護を使用して、ユーザー アクセスを制限します。 | 被害範囲を最小限に抑え、アクセスを分割する。 エンドツーエンドの暗号化を確認し、分析を使用して可視性を高め、脅威検出を推進し、防御を強化します。 |

Microsoft Defender for Cloud アプリは、ゼロ トラスト戦略とMicrosoft Defenderを使用したデプロイの主要なコンポーネントです。 Microsoft Defender for Cloud Appsは、organizationによるクラウド アプリの使用からシグナルを収集し、承認されたクラウド アプリと承認されていないクラウド アプリの両方を含め、環境とこれらのアプリの間を流れるデータを保護します。 たとえば、Microsoft Defender for Cloud Appsは、旅行不可能、資格情報へのアクセス、異常なダウンロード、ファイル共有、メール転送アクティビティなどの異常な動作に気付き、セキュリティ チームに報告して軽減策を提供します。

### ゼロ トラストの監視

ゼロ トラストを監視する場合は、Defender for Cloud Appsを使用して、organizationで使用されている SaaS アプリを[検出してセキュリティで保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/best-practices#discover-and-assess-cloud-apps)し、ユーザーがクラウドでどのように動作するかを定義するポリシーをデプロイします。

Defender for Cloud Appsのユーザーとエンティティの行動分析 (UEBA) と異常検出、マルウェア保護、OAuth アプリ保護、インシデント調査、修復を使用して脅威に対応します。 不可能な移動、疑わしい受信トレイ ルール、ランサムウェアなど、 [セキュリティの異常アラート](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-anomaly-alerts)を監視します。 アプリの使用パターンの特定、アプリのリスク レベルとビジネスの準備状況の評価、非準拠アプリへのデータ リークの防止、規制対象データへのアクセスの制限に重点を置きます。

Defender for Cloud Appsを使用して、トークンを認証して受信した後にユーザーに何が起こったかについてMicrosoft Entra IDに通知します。 ユーザー が OneDrive からギガバイトのデータをダウンロードし始めたり、Exchange Onlineでスパム メールを送信したりした場合など、ユーザー パターンが疑わしいと思われる場合は、ユーザーが侵害されたと思われるかリスクが高いように見えるMicrosoft Entra IDに通知します。 このユーザーからの次のアクセス要求で、Microsoft Entra IDユーザーを確認したりブロックしたりするためのアクションを正しく実行できます。

#### IaaS と PaaS のセキュリティ

SaaS アプリケーション以外にも、Defender for Cloud Appsは、パブリック クラウド プラットフォーム全体のセキュリティ構成とコンプライアンスの状態を可視化することで、IaaS および PaaS サービスのセキュリティ体制を強化するのに役立ちます。 これにより、プラットフォーム構成状態全体のリスクベースの調査が可能になります。 [Microsoft Purview をDefender for Cloud Appsと統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/azip-integration#how-to-integrate-microsoft-purview-with-defender-for-cloud-apps)してアプリにラベルを付け、アプリ全体のデータを保護し、機密情報への不注意な露出を防ぎます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-cloud-apps/zscaler-integration"} -->
## Zscaler との統合 - Microsoft Defender for Cloud Apps

- Source: https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration
- Service: defender-for-cloud-apps
- Article date: 2026-07-03
- Summary: この記事では、シームレスなクラウド検出と承認されていないアプリの自動ブロックのために、Microsoft Defender for Cloud Appsを Zscaler と統合する方法について説明します。

この記事では、Microsoft Defender for Cloud AppsとZscalerの統合設定方法、前提条件やセットアップ手順について説明します。 Microsoft Defender for Cloud Appsと [Zscaler](https://www.zscaler.com/) の両方で作業する場合は、2 つを統合してクラウド検出エクスペリエンスを強化します。 Zscaler は、スタンドアロン クラウド プロキシとして、organizationのトラフィックを監視し、トランザクションをブロックするためのポリシーを設定できるようにします。 Defender for Cloud Appsと Zscaler を組み合わせると、次の機能が提供されます。

- **シームレスなクラウド検出**: Zscaler を使用してトラフィックをプロキシし、Defender for Cloud Appsに送信します。 2 つのサービスを統合すると、クラウド検出を有効にするために、ネットワーク エンドポイントにログ コレクターをインストールする必要がなくなります。
- **自動ブロック**: 統合を構成すると、Zscaler のブロック機能は、Defender for Cloud Appsで*承認されていない*と設定したアプリに自動的に適用されます。
- **拡張された Zscalar データ**: Zscaler ポータルで直接表示できる主要なクラウド アプリ向けの Defender for Cloud Apps のリスク評価により、Zscaler ポータルを強化できます。

### 前提条件

Zscaler統合を導入する前に、以下の前提条件を満たしていることを確認してください。

- Microsoft Defender for Cloud Appsの有効なライセンス、または Microsoft Entra ID P1 の有効なライセンス
- Zscaler Cloud 5.6 の有効なライセンス
- アクティブな Zscaler NSS サブスクリプション

### Zscaler 統合をデプロイする

Zscaler統合を展開し完了するために、以下のステップを実行してください:

1. Zscalar ポータルで、Defender for Cloud Appsの Zscaler 統合を構成します。 詳細については、 [Zscaler のドキュメントを参照してください](https://help.zscaler.com/zia/configuring-mcas-integration)。
2. [Microsoft Defender XDR](https://security.microsoft.com/)で、次の手順との統合を完了します。

    1. **設定**&gt;**クラウド アプリ**&gt;**クラウド検出**&gt;**自動ログ アップロード**&gt;**+データ ソースの追加** を選択します。
    2. [ **データ ソースの追加]** ページで、次の設定を入力します。

        - **名称** = NSS
        - **ソース元** = Zscaler QRadar LEEF
        - **受信側の種類** = Syslog - UDP

        以下に例を示します。

        [Image: Zscaler データ ソースの追加のスクリーンショット。]

        注:

        データ ソースの名前が **NSS** であることを確認します。NSS フィードの設定の詳細については、「Defender for Cloud Apps [NSS フィードの追加](https://help.zscaler.com/zia/adding-mcas-nss-feeds)」を参照してください。
    3. サンプル検出ログを表示するには、[ **View sample of expected log file**&gt;**Download sample log**]\(サンプル ログのダウンロード\) を選択します。 ダウンロードしたサンプル ログがログ ファイルと一致していることを確認します。

統合ステップを完了すると、Defender for Cloud Appsで非*承認*アプリとして設定したアプリは2時間ごとにZscalerによってpingが届き、その後Zscalerポータルで設定されたブロック設定に従ってブロックされます。 詳細については、「 [アプリの承認/承認解除」を](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery#sanctioningunsanctioning-an-app)参照してください。

引き続き、ネットワーク上で検出されたクラウド アプリを調査します。 詳細と調査手順については、「 [クラウド検出の操作](https://learn.microsoft.com/ja-jp/defender-cloud-apps/working-with-cloud-discovery-data)」を参照してください。
<!-- /MSL-PAGE -->
