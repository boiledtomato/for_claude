# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 9)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 51

---

<!-- MSL-PAGE {"url":"defender-endpoint/tamper-resiliency"} -->
## Microsoft Defender for Endpointによる改ざんの回復性 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-resiliency
- Summary: Microsoft Defender for Endpointの改ざん耐性を強化し、集中管理、デバイス保護、ドライバー制御、検出機能を強化しましょう。

タンパリングとは、攻撃者がMicrosoft Defender for Endpointを弱体化させようとする試みを指します。 攻撃者は、ランサムウェアの展開など、より大きな目的の一環として個々のデバイスのセキュリティ管理を標的にすることがあります。 タンパー耐性は、デバイスレベルの保護、集中管理、検知を組み合わせて、これらの変化を防ぎ、影響を軽減します。

改ざん防止モード、保護された設定、要件、除外事項、および調査に関するガイダンスについては、[改ざん防止の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)を参照してください。

[ゼロ トラスト](https://learn.microsoft.com/ja-jp/windows/security/book/security-foundation)モデルに基づく組織全体の改ざん耐性を構築する:

- 最小特権のベスト プラクティスに従ってください。 [「Windows のアクセス制御の概要」を](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/access-control/access-control)参照してください。
- ユーザーおよびデバイス信号に基づくアクセス制御を適用する [条件付きアクセスポリシー](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/overview) を設定しましょう。

デバイスを健全かつ中央管理に保つ:

- [デバイスを Defender for Endpoint にオンボードします](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)。
- [セキュリティ インテリジェンスとウイルス対策の更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)がインストールされていることを確認します。
- [Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection-configure)、[Microsoft Defender for Endpointのセキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)、または[Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-protection-configure)を使って、デバイスを中央管理できます。

注:

Windowsデバイスでは、グループポリシー、Windows管理インストゥルメンテーション(WMI)、PowerShellコマンドレットを使ってMicrosoft Defenderのウイルス対策を管理できます。 これらの方法は、Intune、Configuration Manager、またはDefender for Endpointのセキュリティ設定管理による集中管理よりも改ざんされやすいです。

グループ ポリシーを使用している場合は、[Microsoft Defenderウイルス対策設定のローカルオーバーライドを無効](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus#configure-local-overrides-for-microsoft-defender-antivirus-settings-using-group-policy)にし、[ローカル リストのマージを無効](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus#configure-how-locally-and-globally-defined-threat-remediation-and-exclusions-lists-are-merged)にすることをお勧めします。

[Microsoft Defender for Endpointのデバイス健康レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)を使って、[Microsoft Defender Antivirus](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health)および[Defender for Endpointセンサー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os)の健康状態を確認してください。

### 個々のデバイスでの改ざん防止

異なる操作方法が異なる改ざん技術から保護されます:

| コントロール | Platform | 改ざん技術 |
| --- | --- | --- |
| [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) | Windows | プロセスを終了または停止、サービスを停止、レジストリ設定や除外の変更、DLLのハイジャック、ファイルシステムの変更、エージェントの整合性の損なうなど。 |
| [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-macos-configure) | macOS | プロセスを終了または停止したり、Defender for Endpointファイルを修正したり、エージェントの整合性を損なったりします。 |
| [攻撃面の減少 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) | Windows | アプリが悪用された脆弱な署名済みドライバーをディスクに書き込むのを防ぎます。 詳細は [「脆弱性の署名ドライバ(デバイス)の悪用](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers-device)ブロック」を参照してください。 |
| [ビジネス用アプリコントロール](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/operations/appcontrol-operational-guide)(旧称:Windows Defender Application Control(WDAC) | Windows | 脆弱なカーネルドライバーの読み込みを防ぎましょう。 [「Microsoft の脆弱なドライバー ブロックリスト](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules)」を参照してください。 |

### Windowsでのドライバーベースの改ざんから守る

攻撃者は署名済みドライバの脆弱性を悪用してカーネルアクセスを得たり、セキュリティ制御を無効化または回避したりすることができます。 Microsoftの脆弱性ドライバーブロックリスト、ASRルール、App Control for Businessのポリシーを利用して、このリスクを軽減しましょう。

#### Microsoftの脆弱性ドライバーブロックリストを活用してください

Windows 11 2022アップデート以降、脆弱性のあるドライバーブロックリストはデフォルトで有効化されています。 Windows Server 2016を除き、メモリ整合性(ハイパーバイザー保護コード整合性(HVCI)、スマートアプリコントロール、Sモードが有効である場合にもブロックリストが強制されます。 ブロックリストは四半期ごとに更新され、更新は毎月のWindowsアップデートを通じて提供されます。

[「Microsoft の脆弱なドライバー ブロックリスト](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules#microsoft-vulnerable-driver-blocklist)」を参照してください。

最新の推奨ブロックリストをApp Control for Businessポリシーを通じて展開するには、 [VulnerableドライバーのブロックリストXML](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules#microsoft-vulnerable-driver-blocklist)を参照してください。

#### 脆弱性の署名ドライバーASRルールをご利用ください

脆弱性の **署名ドライバの悪用をブロック** するASRルールは、アプリが脆弱な署名ドライバをデバイスに保存するのを防ぎます。 既存のドライバーの読み込みを妨げるわけではありません。 **ブロック**モードを使う前に、**Audit**モードでルールを実行して効果を評価してください。 詳細については、「 [悪用された脆弱な署名されたドライバー (デバイス)の悪用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers)」を参照してください。

#### ビジネス用アプリコントロールを使ってドライバーをブロックしてください

[App Control for Businessの運用ガイダンス](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/operations/appcontrol-operational-guide) では、どのドライバーを実行できるかを制御するポリシーの作成方法が説明されています。 App Controlポリシーを強制する前に、監査モードを使って互換性を評価してください。

### Windows で Microsoft Defender Antivirus の除外設定を保護する

攻撃者はスキャンを避けるためにMicrosoft Defenderのウイルス対策を追加または修正することがあります。 タンパー保護は、デバイスがプラットフォーム、管理、センサー、およびポリシーの要件を満たしている場合に、組織で管理される除外リストを保護できます。 要件および検証手順の詳細については、「[改ざん防止付きでMicrosoft Defender Antivirusの除外事項を保護](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-antivirus-exclusions)」をご覧ください。

`DisableLocalAdminMerge`設定は排除保護要件の一つです。 設定情報については、「 [ローカルリストのマージを無効に](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus#use-microsoft-intune-to-disable-local-list-merging)する」をご覧ください。

別の保護として、 [HideExclusionsFromLocalAdmin](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationhideexclusionsfromlocaladmins) を有効にして、ローカル管理者がレジストリエディターや **Get-MpPreference** のPowerShellコマンドレットを通じて既存の除外を閲覧できないようにしてください。 この設定では除外事項は削除されません。

### Microsoft Defender ポータルでの潜在的な改ざんアクティビティの検出

改ざんの可能性があると、Microsoft Defenderポータルにアラートが発生します。 不要なアラートノイズを減らすために、疑わしい行動と関連しない活動は単独のアラートを生成しないことがあります。 この活動はデバイスのタイムラインと高度な狩猟で引き続き利用可能です。 調査の指針については、「 [改ざん未遂に関する情報を見る](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#view-information-about-tampering-attempts)」をご覧ください。

改ざん警告タイトルには以下が含まれます:

- Microsoft Defender for Endpoint のクライアント保護の回避を試みる
- Microsoft Defender for Endpoint センサーの停止を試行する
- 複数のデバイスでMicrosoft Defenderの改ざんを試みる
- Microsoft Defender Antivirus の保護を無効にしようとする
- Defender の検出を回避
- ドライバーベースの改ざんの試行がブロックされました
- 改ざんのために設定されたイメージ ファイルの実行オプション
- Microsoft Defenderウイルス対策保護がオフになっている
- Microsoft Defenderウイルス対策の改ざん
- Microsoft Defender Antivirus の除外リストの変更の試行
- 改ざんを目的としたファイル操作の保留処理メカニズムの悪用
- マルウェア対策スキャン インターフェイス (AMSI) の改ざんの可能性
- リモート改ざんの可能性
- メモリ内のセンサー改ざんの可能性
- ドライバーを介してMDEを改ざんしようとする可能性がある
- セキュリティ ソフトウェアの改ざん
- 疑わしいMicrosoft Defenderウイルス対策の除外
- 改ざん防止機能の回避
- ランサムウェア攻撃に典型的な改ざんアクティビティ
- Microsoft Defender for Endpoint のセンサー通信への改ざん
- Microsoft Defender for Endpoint センサー設定の改ざん
- Microsoft Defender for Endpoint センサーの改ざん

ASR ルール [悪用された脆弱な署名済みドライバーをブロックする (デバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers) がトリガーされた場合は、そのイベントを [攻撃面の縮小ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report) または [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor#asr-rule-events-in-advanced-hunting) で確認できます。

[App Control for Business](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/deployment/appcontrol-deployment-guide) が有効になっている場合、[高度なハンティング機能でブロックの状況や監査ログ](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/operations/querying-application-control-events-centrally-using-advanced-hunting)を確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/technological-partners"} -->
## Microsoft Defender XDR の技術パートナー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/technological-partners
- Summary: Microsoft Defender XDRの技術パートナーを表示して、プラットフォームの検出、調査、脅威インテリジェンス機能を強化します。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

Microsoft Defenderでは、エンドポイント、脆弱性管理、電子メール、ID、クラウド アプリのさまざまなセキュリティ分野で、効果的な脅威保護、検出、調査、対応を使用してユーザーをセキュリティで保護するために、Microsoft以外のソフトウェア統合がサポートされています。

ソリューションのカテゴリを次に示します。

- セキュリティ情報とイベント管理 (SIEM)
- セキュリティ オーケストレーション、自動化、応答 (SOAR)
- 侵害と攻撃のシミュレーション (BAS)
- 脅威インテリジェンス
- ネットワーク セキュリティ/DNS セキュリティ
- ID セキュリティ
- クロス プラットフォーム
- ビジネス クラウド アプリケーション
- 脅威と脆弱性の管理
- セキュリティで保護されたサービス エッジ
- その他の統合

### サポートされている統合とパートナー

#### セキュリティ情報とイベント管理 (SIEM)

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration) | Microsoft | Microsoft Sentinelは、スケーラブルなクラウドネイティブ、セキュリティ情報、およびイベント管理 (SIEM) とセキュリティ オーケストレーション、自動化、応答 (SOAR) ソリューションです。 Microsoft Sentinelは、インテリジェントなセキュリティ分析と脅威インテリジェンスを企業全体に提供し、攻撃検出、脅威の可視性、プロアクティブハンティング、脅威対応のための単一のソリューションを提供します。 |
| [Splunk](https://go.microsoft.com/fwlink/?linkid=2201963) | Splunk | Microsoft Defender for Endpoint アドオンを使用すると、Splunk ユーザーは、すべてのアラートとサポート情報を Splunk に取り込むことができます。 |
| [ArcSight](https://go.microsoft.com/fwlink/?linkid=2202142) | Micro Focus | ArcSight を使用すると、相関、検索、UEBA、拡張および自動応答、ログ管理のための複数の分析機能を使用できます。 |
| [エラスティック セキュリティ](https://go.microsoft.com/fwlink/?linkid=2201772) | 弾性 | Elastic Security は、SIEM の脅威検出機能とエンドポイントの防止と対応機能を 1 つのソリューションに組み合わせたものです。 |
| [IBM Security QRadar SIEM](https://go.microsoft.com/fwlink/?linkid=2201876) | Ibm | IBM Security QRadar SIEM を使用すると、一元的な可視性とインテリジェントなセキュリティ分析を使用して、重要なサイバーセキュリティの脅威を検出、調査、対応できます。 |
| [AttackIQ プラットフォーム](https://go.microsoft.com/fwlink/?linkid=2201971) | AttackIQ | AttackIQ Platform は、運用資産に対して安全に継続的な攻撃を実行することで、MDEが適切に構成されているかどうかを検証します。 |

#### セキュリティ オーケストレーション、自動化、応答 (SOAR)

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Microsoft Sentinel](https://go.microsoft.com/fwlink/?linkid=2201962) | Microsoft | Microsoft Sentinelは、スケーラブルなクラウドネイティブ、セキュリティ情報、およびイベント管理 (SIEM) とセキュリティ オーケストレーション、自動化、応答 (SOAR) ソリューションです。 Microsoft Sentinelは、インテリジェントなセキュリティ分析と脅威インテリジェンスを企業全体に提供し、攻撃検出、脅威の可視性、プロアクティブハンティング、脅威対応のための単一のソリューションを提供します。 |
| [ArcSight](https://go.microsoft.com/fwlink/?linkid=2202142) | Micro Focus | ArcSight には、関連付け、検索、UEBA、拡張および自動応答、ログ管理のための複数の分析機能が用意されています。 |
| [Splunk SOAR](https://go.microsoft.com/fwlink/?linkid=2201773) | Splunk | Splunk SOAR はワークフローを調整し、数秒でタスクを自動化して、よりスマートに作業し、迅速に対応します。 |
| [セキュリティ インシデント対応](https://go.microsoft.com/fwlink/?linkid=2201874) | ServiceNow | ServiceNow ®セキュリティ インシデント対応アプリケーションは、検出と初期分析、封じ込め、根絶、回復、インシデント後の最終レビュー、サポート情報記事の作成、終了までのセキュリティ インシデントの進行状況を追跡します。 |
| [スイムレーン](https://go.microsoft.com/fwlink/?linkid=2202140) | Swimlane Inc | Swimlane (SOAR) とMicrosoft Defenderを使用してインシデント対応機能を自動化します。 |
| [InsightConnect](https://go.microsoft.com/fwlink/?linkid=2201877) | Rapid7 | InsightConnect は、インシデント対応と脆弱性管理プロセスを高速化するセキュリティ オーケストレーション、自動化、対応ソリューションを提供します。 |
| [パロアルトネットワークスのデミスト](https://go.microsoft.com/fwlink/?linkid=2201777) | Palo Alto Networks | Demisto は、Microsoft Defender for Endpointと統合して、セキュリティ チームがエンドポイントのセキュリティ監視、エンリッチメント、応答を調整および自動化できるようにします。 |

#### 侵害と攻撃のシミュレーション (BAS)

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [SafeBreach](https://go.microsoft.com/fwlink/?linkid=2201775) | SafeBreach | SafeBreach は継続的に攻撃を実行し、結果を関連付けてセキュリティ ギャップを視覚化し、コンテキスト分析情報を使用して修復作業を強調します。 SafeBreach は、最先端の脅威インテリジェンス調査によって可能になる業界で最も広範な攻撃データの収集であるハッカーのプレイブック™を使用して、組織がセキュリティに積極的に取り組むよう支援します。これは、希望をデータに置き換えるシンプルなアプローチです。 |
| [拡張セキュリティ体制管理 (XSPM)](https://go.microsoft.com/fwlink/?linkid=2201771) | Cymulate | Cymulate の拡張セキュリティ体制管理を使用すると、企業はサイバーセキュリティ体制に異議を唱え、評価し、最適化することができます。 |
| [脆弱性制御](https://go.microsoft.com/fwlink/?linkid=2201967) | スカイ | ハイブリッド攻撃領域全体の露出リスクを正確に分析し、修復の優先順位を付ける脆弱性プログラム戦略を開発します。 |
| [攻撃パスの管理](https://go.microsoft.com/fwlink/?linkid=2201774) | XM Cyber | 攻撃パス管理は、組織がサイバー リスクにアプローチする方法を変更する攻撃パス管理を提供するハイブリッド クラウド セキュリティ企業です。 |
| [モバイル セキュリティ プラットフォームの向上](https://go.microsoft.com/fwlink/?linkid=2202043) | Better Mobile Security Inc. | 脅威、フィッシング、プライバシー保護とシミュレーションのソリューションを提供します。 |

#### 脅威インテリジェンス

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [ArcSight](https://go.microsoft.com/fwlink/?linkid=2202142) | Micro Focus | 関連付け、検索、UEBA、拡張および自動応答、ログ管理のための複数の分析機能を提供します。 |
| [MineMeld](https://go.microsoft.com/fwlink/?linkid=2202044) | Palo Alto Networks | MineMeld を使用して Autofocus やその他の脅威フィードをMicrosoft Defender for Endpointに拡張することで、エンドポイント保護を強化します。 |
| [MISP (マルウェア情報共有プラットフォーム)](https://go.microsoft.com/fwlink/?linkid=2202247) | MISP | オープンソース脅威インテリジェンス共有プラットフォームの脅威インジケーターをMicrosoft Defender for Endpoint環境に統合します。 |
| [ThreatConnect](https://go.microsoft.com/fwlink/?linkid=2202246) | ThreatConnect | Microsoft Defender for Endpoint インジケーターを使用した ThreatConnect プレイブックからのカスタム脅威インテリジェンスに関するアラートまたはブロック。 |

#### ネットワーク セキュリティ/DNS セキュリティ

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Aruba ClearPass Policy Manager](https://go.microsoft.com/fwlink/?linkid=2201878) | ヒューレット・パッカード・エンタープライズのアルバ | ネットワーク Access Controlは、有線ネットワークとワイヤレス ネットワークに一貫性のあるポリシーと詳細なセキュリティ制御を適用します |
| [Vectra ネットワークの検出と応答 (NDR)](https://go.microsoft.com/fwlink/?linkid=2201969) | ベクトラ | Vectra は、AI & セキュリティ調査を適用して、サイバー攻撃をリアルタイムで検出して対応します。 |
| ネットワーク用の青い六角形 | 青い六角形 | Blue Hexagon は、ネットワーク脅威保護のための業界初のリアルタイムディープ ラーニング プラットフォームを構築しました。 |
| CyberMDX | CyberMDX | サイバー MDX は、包括的な医療資産の可視性、脅威の防止、対応をMicrosoft Defender for Endpoint環境に統合します。 |
| [HYAS Protect](https://www.hyas.com/hyas-protect) | HYAS | HYAS Protect は、攻撃者インフラストラクチャに関する権限のある知識を利用して、MDEエンドポイントをサイバー攻撃からプロアクティブに保護します。 |
| [モバイル セキュリティ プラットフォームの向上](https://go.microsoft.com/fwlink/?linkid=2202043) | Better Mobile Security Inc. | 脅威、フィッシング、プライバシー保護とシミュレーションのソリューションを提供します。 |
| [脆弱性制御](https://go.microsoft.com/fwlink/?linkid=2201965) | Skybox のセキュリティ | 脆弱性管理とネットワーク セキュリティ ポリシー管理のためのソリューションを持つグローバル セキュリティ体制管理リーダー。 |

#### ID セキュリティ

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Illusive Platform](https://go.microsoft.com/fwlink/?linkid=2201778) | イリュージブ・ネットワークス | Illusive は、ID の脆弱性を継続的に検出して自動的に修復し、欺瞞的な制御を使用して攻撃を検出します。 |
| [シルバーフォール](https://go.microsoft.com/fwlink/?linkid=2201873) | シルバーフォール | Microsoft Entra条件付きアクセスと MFA を、オンプレミスおよびクラウド内の任意のユーザー システムと環境に適用します。 |

#### クロス プラットフォーム

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Corrata Mobile Security](https://go.microsoft.com/fwlink/?linkid=2201879) | Corrata | Corrata は、フィッシング、マルウェア、中間者攻撃、データ損失など、さまざまなセキュリティ脅威からモバイル デバイスを保護 & 検出するモバイル デバイスおよびタブレット向けの免疫システムです。 |
| [モバイル セキュリティ プラットフォームの向上](https://go.microsoft.com/fwlink/?linkid=2202043) | Better Mobile Security Inc. | 脅威、フィッシング、プライバシー保護とシミュレーションのソリューションを提供します。 |
| [Zimperium モバイル脅威防御](https://go.microsoft.com/fwlink/?linkid=2202141) | Zimperium | Machine Learning ベースの Mobile Threat Defense を使用して、Microsoft Defender for Endpointを iOS と Android に拡張します。 |
| [Bitdefender](https://go.microsoft.com/fwlink/?linkid=2201968) | Bitdefender | Bitdefender GravityZone は、高度なサイバー脅威に対する包括的な保護を提供する階層化された次世代エンドポイント保護プラットフォームです。 |

#### ビジネス クラウド アプリケーション

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Atlassian](https://go.microsoft.com/fwlink/?linkid=2202039) | Atlassian | Atlassian は、チーム向けのコラボレーション、開発、および問題追跡ソフトウェアを提供します。 |
| [Azure](https://go.microsoft.com/fwlink/?linkid=2202040) | Microsoft | Microsoft Azure には、クラウド ゲーム サービスを使用して世界中のユーザーにリーチしてスケーリングするためのツールとサービスが用意されています。 |
| [AWS](https://go.microsoft.com/fwlink/?linkid=2202041) | Amazon | アマゾン ウェブ サービスは、Web サービスの形で情報技術インフラストラクチャ サービスを企業に提供します。 |
| [Box](https://go.microsoft.com/fwlink/?linkid=2202042) | Box | Box は、無制限のストレージ、カスタム ブランド、管理コントロールを提供するオンライン ファイル共有およびクラウド コンテンツ管理サービスです。 |
| [DocuSign](https://go.microsoft.com/fwlink/?linkid=2201767) | DocuSign | DocuSign は、従業員が契約を安全に送信、署名、管理できるようにする電子署名および契約クラウドです。 |
| [Dropbox](https://go.microsoft.com/fwlink/?linkid=2202139) | Dropbox | Dropbox は、安全なファイル共有、コラボレーション、ストレージ ソリューションを提供するスマート ワークスペース企業です。 |
| [Egnyte](https://go.microsoft.com/fwlink/?linkid=2201956) | Egnyte | Egnyte は、セキュリティで保護されたコンテンツ コラボレーション、準拠したデータ保護、シンプルなインフラストラクチャの最新化を実現します。 |
| [Github](https://go.microsoft.com/fwlink/?linkid=2201957) | Microsoft | GitHub は、コラボレーションとバージョン管理のためのコード ホスティング プラットフォームです。 これにより、開発者は、計画とコーディングからソフトウェアの出荷まで、プロジェクトで共同作業を行うことができます。 |
| [Google ワークスペース](https://go.microsoft.com/fwlink/?linkid=2201958) | アルファベット | Google ワークスペース プランには、ビジネス向けのカスタム メールが用意されており、Gmail、Calendar、Meet、Chat、Drive、Docs、スプレッドシート、スライド、フォーム、サイトなどのコラボレーション ツールが含まれています。 |
| [Google Cloud Platform](https://go.microsoft.com/fwlink/?linkid=2202244) | アルファベット | Google Cloud Platform は、シンプルな Web サイトから複雑なアプリケーションまで、あらゆるものを作成できる、一連のモジュラー クラウドベースサービスです。 |
| [NetDocuments](https://go.microsoft.com/fwlink/?linkid=2201768) | NetDocuments | NetDocuments を使用すると、あらゆる規模の企業が、ドキュメントやメールを作成、セキュリティで保護、管理、アクセス、共同作業をいつでもどこでも行うことができます。 |
| [Office 365](https://go.microsoft.com/fwlink/?linkid=2201959) | Microsoft | Microsoft Office 365は、サブスクリプション ベースのオンライン オフィスおよびソフトウェア サービス スイートであり、Microsoft Office プラットフォームを中心に構築されたさまざまなサービスとソフトウェアへのアクセスを提供します。 |
| [OKTA](https://go.microsoft.com/fwlink/?linkid=2201867) | OKTA | Okta は、従業員と顧客にとって重要なリソースをクラウドから地上にセキュリティで保護する管理プラットフォームです。 |
| [OneLogin](https://go.microsoft.com/fwlink/?linkid=2201868) | OneLogin | OneLogin は、企業がすべてのデバイスでユーザーのすべてのアプリをセキュリティで保護できるようにするクラウド ID とアクセス管理ソリューションです。 |
| [Salesforce](https://go.microsoft.com/fwlink/?linkid=2201869) | Salesforce | Salesforce は、あらゆる規模の企業向けに顧客関係管理 (CRM) ソフトウェア & クラウド コンピューティングを提供するグローバル クラウド コンピューティング企業です。 |
| [ServiceNow](https://go.microsoft.com/fwlink/?linkid=2201769) | ServiceNow | ServiceNowは、エンタープライズ運用のサービスを定義、構造化、管理、自動化するクラウドベースのソリューションを提供します。 |
| [Slack](https://go.microsoft.com/fwlink/?linkid=2201870) | Slack | Slack は、あらゆる規模のチームや企業が効果的にコミュニケーションを取れるエンタープライズ ソフトウェア プラットフォームです。 |
| [Smartsheet](https://go.microsoft.com/fwlink/?linkid=2201871) | Smartsheet | Smartsheet は、コラボレーションの強化、意思決定の向上、イノベーションの促進を実現するクラウドベースの作業管理プラットフォームです。 |
| [Webex](https://go.microsoft.com/fwlink/?linkid=2201872) | Cisco | Cisco 企業である Webex は、企業が Web 会議、テレワーク、およびアプリケーション リモート コントロールを実行するためのオンデマンド アプリケーションを提供します。 |
| [WorkDay](https://go.microsoft.com/fwlink/?linkid=2201960) | Workday | Workday は、人事管理と財務管理のためのエンタープライズ レベルのソフトウェア ソリューションを提供します。 |
| [Zendesk](https://go.microsoft.com/fwlink/?linkid=2201961) | Zendesk | Zendesk は、organizationと顧客関係を強化するためのソフトウェアを開発するカスタマー サービス プラットフォームです。 |

#### 脅威と脆弱性の管理

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [攻撃パスの管理](https://go.microsoft.com/fwlink/?linkid=2201774) | XM Cyber | 組織がサイバー リスクにアプローチする方法を変更する攻撃パス管理を提供するハイブリッド クラウド セキュリティ企業。 |
| [Corrata Mobile Security](https://go.microsoft.com/fwlink/?linkid=2201879) | Corrata | Corrata は、フィッシング、マルウェア、中間者攻撃、データ損失など、さまざまなセキュリティ脅威からモバイル デバイスを保護 & 検出するモバイル デバイスおよびタブレット向けの免疫システムです。 |
| [Zimperium モバイル脅威防御](https://go.microsoft.com/fwlink/?linkid=2202141) | Zimperium | Machine Learning ベースの Mobile Threat Defense を使用して、Microsoft Defender for Endpointを iOS と Android に拡張します。 |
| [RiskAnalyzer](https://go.microsoft.com/fwlink/?linkid=2202245) | DeepSurface セキュリティ | DeepSurface RiskAnalyzer は、サイバーセキュリティ リスクを迅速かつ効率的に検出、分析、優先順位付けするのに役立ちます。 |
| [脆弱性制御](https://go.microsoft.com/fwlink/?linkid=2201965) | Skybox のセキュリティ | 脆弱性管理とネットワーク セキュリティ ポリシー管理のためのソリューションを持つグローバル セキュリティ体制管理リーダー。 |
| [バルカン サイバー リスク管理プラットフォーム](https://go.microsoft.com/fwlink/?linkid=2201770) | バルカン サイバー | バルカン サイバーは、アプリケーション、クラウド、インフラストラクチャなど、すべてのサイバー資産の脆弱性とリスク ライフサイクルを効果的に管理するためのツールを提供します。 |
| [拡張セキュリティ体制管理 (XSPM)](https://go.microsoft.com/fwlink/?linkid=2201771) | Cymulate | Cymulate の拡張セキュリティ体制管理を使用すると、企業はサイバーセキュリティ体制に異議を唱え、評価し、最適化することができます。 |
| [Illusive Platform](https://go.microsoft.com/fwlink/?linkid=2201778) | イリュージブ・ネットワークス | Illusive は、ID の脆弱性を継続的に検出して自動的に修復し、欺瞞的な制御を使用して攻撃を検出します。 |
| [ServiceNow脆弱性対応](https://go.microsoft.com/fwlink/?linkid=2243580) | ServiceNow | Microsoft 脅威と脆弱性管理の統合を使用して、資産と脆弱性に関する Microsoft 以外のスキャナー データをインポートします。 脆弱性と脆弱な項目に関するレポートは、脆弱性応答ダッシュボードで表示できます。 |

#### セキュリティで保護されたサービス エッジ

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Zscaler インターネット アクセス](https://go.microsoft.com/fwlink/?linkid=2201779) | Zscaler | Zscaler Internet Access は、10 年間のセキュリティで保護された Web ゲートウェイ リーダーシップに基づいて構築されたクラウド ネイティブ セキュリティ サービス エッジ (SSE) ソリューションです。 世界最大のセキュリティ クラウドからスケーラブルな SaaS プラットフォームとして提供されるこのプラットフォームは、従来のネットワーク セキュリティ ソリューションを置き換えて、高度な攻撃を阻止し、データ損失を防ぎ、包括的なゼロ トラストアプローチで実現します。 |

#### その他の統合

| 製品名 | ベンダー | 説明 |
| --- | --- | --- |
| [Morphisec](https://go.microsoft.com/fwlink/?linkid=2201966) | Morphisec | 移動ターゲット防御機能を備える高度な脅威防止を提供し、フォレンジック データをMicrosoft Defender XDR ダッシュボードに直接統合して、アラートの優先順位付け、デバイスのリスクスコアの決定、内部メモリ情報を含む完全な攻撃タイムラインの視覚化に役立ちます。 |
| [THOR Cloud](https://go.microsoft.com/fwlink/?linkid=2201875) | Nextron システム | 永続的な脅威に焦点を当てた署名ベースを使用して、オンデマンドのライブ フォレンジック スキャンを提供します。 |

### 推奨されるコンテンツ

- [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)
- [アプリを接続して可視性と制御を取得する|Microsoft Docs](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)
- [Microsoft Defender for Endpoint|Microsoft Docsのパートナー アプリケーション](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-applications)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/threat-indicator-concepts"} -->
## Microsoft Defender for Endpointでの脅威インテリジェンスの概念を理解する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/threat-indicator-concepts
- Summary: organizationのカスタム脅威アラートを作成し、脅威インテリジェンスに関する概念をMicrosoft Defender for Endpoint

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

複数の複雑な悪意のあるイベント、属性、コンテキスト情報は、高度なサイバーセキュリティ攻撃を構成します。 これらのアクティビティのうち、疑わしいと見なされるアクティビティを特定して決定することは、困難な作業になる可能性があります。 業界固有の既知の属性と異常なアクティビティに関する知識は、監視された動作を疑わしいと呼ぶタイミングを知る上で基本的です。

Microsoft Defenderを使用すると、組織内で発生する可能性のある攻撃アクティビティを追跡するのに役立つカスタム脅威アラートを作成できます。 不審なイベントにフラグを設定して、手がかりをまとめ、攻撃チェーンを停止することができます。 これらのカスタム脅威アラートは、organizationにのみ表示され、追跡するように設定したイベントにフラグを設定します。

カスタム脅威アラートを作成する前に、アラート定義の背後にある概念と侵害のインジケーター (IOC) とその間の関係を把握することが重要です。

### アラート定義

アラート定義はコンテキスト属性であり、サイバーセキュリティ攻撃の可能性に関する早期の手掛かりを特定するためにまとめて使用できます。 通常、これらのインジケーターは、攻撃の目的を達成するために攻撃者が実行したアクティビティ、特性、アクションの組み合わせです。 これらの属性の組み合わせを監視することは、攻撃に対する見晴らしのポイントを得る上で重要であり、攻撃者の目的に達する前にイベントのチェーンを妨害する可能性があります。

### 侵害のインジケーター (IOC)

IOC は、ネットワークまたはデバイスが既に侵害されていることを示す個別に既知の悪意のあるイベントです。 アラート定義とは異なり、これらのインジケーターは侵害の証拠と見なされます。 攻撃が既に実行され、流出などの目的に達した後によく見られます。 また、フォレンジック調査中に IOC を追跡することも重要です。 攻撃チェーンに介入できない可能性がありますが、これらのインジケーターを収集すると、将来の攻撃に対してより良い防御を作成するのに役立ちます。

### アラート定義と IOC の関係

Microsoft DefenderとMicrosoft Defender for Endpointのコンテキストでは、アラート定義は IOC のコンテナーであり、特定の IOC 一致に対して発生するメタデータを含むアラートを定義します。 アラート定義の一部として、さまざまなメタデータが提供されます。 攻撃のアラート定義名、重大度、説明などのメタデータは、他のオプションと共に提供されます。

各 IOC は、その種類、値、およびアクションに基づいて具体的な検出ロジックを定義します。これにより、その検出ロジックの一致方法が決まります。 Defender ポータルで検出をアラートとして表示する方法を定義する特定のアラート定義にバインドされます。

IOC の例を次に示します。

- 型: Sha1
- 値: 92cfceb39d57d914ed8b14d0e37643de0797ae56
- アクション: 等しい

IOC は、アラート定義と多対一の関係を持ち、アラート定義に対応する多数の IOC を持つことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/threat-protection-integration"} -->
## Microsoft Defender for Endpointを他の Microsoft ソリューションと統合する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-integration
- Summary: Microsoft Defender for Endpointが他の Microsoft ソリューション (Microsoft Defender for Identityや Microsoft Defender for Cloud など) と統合する方法について説明します。

### 他の Microsoft ソリューションとの統合

Microsoft Defender for Endpointは、さまざまな Microsoft ソリューションと直接統合されます。

#### Microsoft Defender for Cloud

Microsoft Defender for Cloud は、Windows Server 上のエンドポイント検出と応答 (EDR) 機能を含む包括的なサーバー保護ソリューションを提供します。

#### Microsoft Sentinel

Microsoft Defender for Endpoint コネクタを使用すると、アラートをMicrosoft Defender for EndpointからMicrosoft Sentinelにストリーミングできます。 これにより、organization全体のセキュリティ イベントをより包括的に分析し、プレイブックを構築して効果的かつ迅速な対応を行うことができます。

#### Azure Information Protection

エンドポイント DLP 機能には、ソリューション間の可視性と統合を容易にするエンドポイント デバイスに格納されている機密データに対する改善された検出と保護ソリューションが組み込まれているため、Azure Information Protection統合は最近非推奨になりました。 これは次の [ブログ](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/protecting-sensitive-information-on-devices/ba-p/2143555)で発表されました。 お客様は、エンドポイント DLP を使用してに移行することをお勧めします。

#### 条件付きアクセス

Microsoft Defender for Endpointの動的デバイス リスク スコアは条件付きアクセス評価に統合され、セキュリティで保護されたデバイスのみがリソースにアクセスできるようにします。

#### Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）

Microsoft Defender for Cloud Appsでは、Microsoft Defender for Endpoint信号を利用して、サポートされていないクラウド サービス (シャドウ IT) の使用など、クラウド アプリケーションの使用状況を直接可視化できます。監視対象のデバイスをMicrosoft Defender for Endpointします。

#### Microsoft Defender for Identity

疑わしいアクティビティは、ユーザー コンテキストで実行されているプロセスです。 Microsoft Defender for EndpointとMicrosoft Defender for Identityの統合により、アクティビティと ID 全体でサイバー セキュリティ調査を柔軟に実施できます。

#### Office のMicrosoft Defender

[Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)は、安全なリンク、安全な添付ファイル、高度なフィッシング対策、なりすましインテリジェンス機能を使用して、電子メール メッセージやファイルのマルウェアからorganizationを保護するのに役立ちます。 Office 365とMicrosoft Defender for EndpointのMicrosoft Defenderの統合により、セキュリティ アナリストは上流に移動して攻撃のエントリ ポイントを調査できます。 脅威インテリジェンス共有を通じて、攻撃を封じ込め、ブロックすることができます。

注:

Defender for Office 365 データは、過去 30 日以内のイベントに対して表示されます。 アラートの場合、Defender for Office 365 データは、最初のアクティビティ時刻に基づいて表示されます。 その後、データは Defender for Office 365で使用できなくなります。

#### Skype for Business

Skype for Business統合により、アナリストはポータルの単純なボタンを使用して、侵害される可能性のあるユーザーまたはデバイス所有者と通信できます。

### Microsoft Defender

Microsoft Defender XDR、Microsoft Defender for Endpoint、およびさまざまな Microsoft セキュリティ ソリューションにより、統合された侵害前および侵害後のエンタープライズ防御スイートが形成されます。これは、エンドポイント、ID、電子メール、アプリケーション間でネイティブに統合され、高度な攻撃を検出、防止、調査、および自動的に対応します。

[Microsoft Defender XDRの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/threat-protection-reports"} -->
## レポートのMicrosoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports
- Summary: Microsoft Defender for Endpointでは、デバイス、保護機能などのさまざまなレポートにアクセスできます。

この記事では、Microsoft Defender for Endpoint ユーザーが使用できるレポートの概要について説明します。 データの収集、結果の要約、および該当する場合の推奨アクションの取得に使用できるさまざまなレポートに関する情報が提供されます。

### 毎月のセキュリティの概要

**毎月のセキュリティ概要**レポートは、組織が過去 30 日間または 90 日間に完了したorganizationの全体的なセキュリティ体制を強化するために行われた主要な調査結果と全体的な予防措置の視覚的な概要を取得するのに役立ちます。 これは、強度と改善の領域を特定し、時間の経過に伴う進行状況を追跡し、リスクと影響に基づいてアクションの優先順位を付けるのに役立ちます。

このレポートにアクセスするには、[ **レポート] &gt; [エンドポイント] &gt; [月次セキュリティの概要]** に移動します。 毎月のセキュリティ概要レポートには、次のセクションが含まれています。

| Section | 説明 |
| --- | --- |
| [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) | Microsoft セキュア スコア は、organizationのセキュリティ体制を測定し、organization内のデバイス全体にセキュリティのベスト プラクティスと推奨事項を実装した方法を示します。 セキュリティ スコア カードは、過去 1 か月間にorganizationの全体的なサイバーセキュリティの強度がどのように向上したか、および同様の数の管理対象デバイスを持つ他の企業と比較する方法を示しています。 |
| 他の組織と比較してスコアをセキュリティで保護する | このスコアは、同様のサイズの組織に関連するorganizationのセキュリティ スコアの評価です。 これは、同等の規模の他の組織と比較して、セキュリティ対策を実装する際のorganizationのパフォーマンスをベンチマークする方法です。 |
| オンボードされたデバイス | カードデバイスは、先月にオンボードされたデバイスの数と、まだオンボードされていないデバイスに関する情報を提供します。 オンボード デバイスは、保護と検出機能を有効にするために不可欠です。 |
| 特定の脅威に対する保護 | このカードは、フィッシングやランサムウェアなどの一般的な攻撃ベクトルに対する防御の効果を示します。 数値が大きいほど、フィッシングやランサムウェアに対する防御が強化されたことを示します。 レポートには、過去 1 か月間にブロックまたは軽減された脅威の数と、保護レベルがどのように向上したかが表示されます。 |
| Web コンテンツの監視とフィルター処理 | 過去 1 か月にMicrosoft Defender for Endpointによってブロックされた悪意のある URL の数を示します。 レポートには、ブロックされた URL のカテゴリと、各カテゴリのクリック数も表示されます。 |
| 疑わしいアクティビティまたは悪意のあるアクティビティ | インシデント カードを使用して、過去 1 か月間に解決されたインシデントとアラートの数を追跡します。 カードには、注意が必要なすべてのアクティブなインシデントとアラートも表示されます。 また、上位 10 件の重大インシデント、その状態、アラートの数、影響を受けるデバイスとユーザーの一覧を表示することもできます。 |

[PDF レポートの生成] を選択すると、概要の **PDF レポートを生成**できます。 生成されたレポートは、過去 30 日間の概要です。

### 脅威に対する保護のレポート

Defender for Endpoint の脅威保護情報でデータを収集するには、Microsoft Defender ポータルのアラート キューを使用するか、高度なハンティング クエリを作成します。 次のセクションでは、これらのツールを使用して必要な情報を見つける方法に関するガイダンスを提供します。

#### Microsoft Defender ポータルでアラート キュー フィルターを使用する

**検出ソース**として Defender for Endpoint を使用して、Microsoft Defender ポータルのアラート ビューを使用して、保護されたデバイスのアラートの現在の状態を確認できます。 **[状態**] フィルターを使用して、*新規*、*進行中*、解決*済みの*アラートを表示します。 [アラート キューの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)。

#### 高度なハンティング クエリを使用する

高度なハンティング クエリを使用して、Defender for Endpoint の脅威保護情報を見つけることもできます。 [詳細については、Defender XDRの高度なハンティングに関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)。 次の高度なハンティング クエリの例では、アラートに関連する情報が表示されます。

##### 重大度、検出ソース、カテゴリ別のアラート情報

```kusto
// Severity
AlertInfo
| where Timestamp > startofday(now()) // Today
| summarize count() by Severity
| render columnchart

// Detection source
AlertInfo
| where Timestamp > startofday(now()) // Today
| summarize count() by DetectionSource
| render columnchart

// Detection category
AlertInfo
| where Timestamp > startofday(now()) // Today
| summarize count() by Category
| render columnchart
```

##### 重大度、検出ソース、カテゴリ別のアラートの傾向

```kusto
// Severity
AlertInfo
| where Timestamp > ago(30d)
| summarize count() by Severity , bin(Timestamp, 1d)
| render timechart

// Detection source
AlertInfo
| where Timestamp > ago(30d)
| summarize count() by DetectionSource , bin(Timestamp, 1d)
| render timechart

// Detection category
AlertInfo
| where Timestamp > ago(30d)
| summarize count() by Category , bin(Timestamp, 1d)
| render timechart
```

### Defender for Endpoint 機能に関するレポート

次のレポートは、Defender for Endpoint 機能に関連するイベントとアクションに関する詳細な情報を提供します。

- [デバイスの正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)
    - [Microsoft Defender ウイルス対策の正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health)
    - [センサー正常性 & OS レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os)
- [ホスト ファイアウォールレポート](https://learn.microsoft.com/ja-jp/defender-endpoint/host-firewall-reporting)
- [Web 保護の監視レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-monitoring)
- [攻撃面の縮小 (ASR) ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)
- [デバイスコントロールレポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report)

### Power BI を使用してカスタム レポートを作成する

Power BI を使用してカスタマイズされたレポートを作成することもできます。 独自のレポートを作成するには、「 [Power BI を使用してカスタム レポートを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)する」を参照してください。

### 集計レポート

集約されたレポートを有効にすることで、Defender for Endpoint によって収集されたすべてのシグナルを確認できます。

集計レポートを有効にするには、[ **設定] &gt; [エンドポイント] &gt; [高度な機能]** に移動します。 **集計レポート機能を**切り替えます。 [Defender for Endpoint での集計レポートの](https://learn.microsoft.com/ja-jp/defender-endpoint/aggregated-reporting)詳細については、こちらをご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/time-settings"} -->
## タイム ゾーンの設定をMicrosoft Defender XDRする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/time-settings
- Summary: ここに記載されている情報を使用して、Microsoft Defender XDRタイム ゾーンの設定を構成します。

この記事では、タイム ゾーンの設定とオプションを構成する方法について説明します。

注:

[Microsoft Defender ポータル](https://security.microsoft.com)でタイム ゾーンの設定を変更すると、時刻の表示方法にのみ影響します。 構成方法に応じて、ローカル システム時刻や UTC 設定に従い続けるウイルス対策スキャンなど、操作の実際のスケジュール設定には影響しません。

### タイム ゾーンの設定

時間の側面は、認識されたサイバー攻撃と実際のサイバー攻撃の評価と分析において重要です。 サイバーforensic調査は、多くの場合、イベントのシーケンスをまとめるためにタイムスタンプに依存しています。 システムに正しいタイム ゾーン設定が反映されていることが重要です。 Defender for Endpoint では、協定世界時 (UTC) または現地時刻を表示できます。

#### UTC タイム ゾーン

Defender for Endpoint では、既定で UTC 時刻が使用されます。 このタイム ゾーンを保持すると、すべてのユーザーのすべてのシステム タイムスタンプ (アラート、イベントなど) が UTC で表示されます。 この構成は、世界中のさまざまな場所で作業するセキュリティ アナリストが、イベントの調査中に同じタイム スタンプを使用するのに役立ちます。

#### ローカル タイム ゾーン

Defender for Endpoint で UTC ではなくローカル タイム ゾーン設定を使用するように選択できます。 この場合、すべてのアラートとイベントがローカル タイム ゾーンを使用して表示されます。 この設定を選択すると、Microsoft Defender ポータルに表示されるタイムスタンプは、すべての Defender for Endpoint ユーザーのローカル時刻に合わせて調整されます。 さまざまなグローバルな場所にあるアナリストは、地域の設定に従ってタイムスタンプ付きのアラートを表示します。

アナリストが 1 つの場所に配置されている場合は、現地時刻を使用することを選択すると便利です。 この場合、ローカル ユーザーが疑わしいメール リンクをクリックした場合など、イベントをローカル時刻に関連付ける方が簡単な場合があります。

ローカル タイム ゾーンは、デバイスのリージョン設定に基づいています。 リージョン設定を変更すると、Defender for Endpoint に使用されるタイム ゾーンも変更されます。

#### タイム ゾーンを設定する

Defender for Endpoint タイム ゾーンは既定で UTC に設定されています。 タイム ゾーンを設定すると、すべての Defender for Endpoint ビューの時刻も変更されます。

タイム ゾーンを設定するには:

1. Microsoft Defender ポータルで、[**System**&gt;**Settings**&gt;&gt;に移動します。
2. [ **タイム ゾーン** ] ドロップダウン メニューで、UTC またはローカル タイム ゾーンを選択します。

#### 地域の設定

Defender for Endpoint に異なる日付形式を適用するには、Microsoft Edge ブラウザーのリージョン設定を使用します。 Google Chrome などの別のブラウザーを使用している場合は、必要な手順に従って、そのブラウザーの時刻と日付の設定を変更します。

##### Microsoft Edge ブラウザー

Microsoft Edge **では、コントロール** パネルの **[クロック]、[言語]、[リージョン** ] オプションで構成されたリージョン設定が使用されます。

##### 地域形式に関する既知の問題

###### 日付と時刻の形式

時刻と日付の形式に関する既知の問題がいくつかあります。 サポートされている形式以外の地域設定を構成した場合、Microsoft Defender ポータルに設定が正しく反映されていない可能性があります。

次の日付と時刻の形式がサポートされています。

- 日付形式 `MM/dd/yyyy`
- 日付形式 `dd/MM/yyyy`
- 時刻形式 `hh:mm:ss` (12 時間形式)

現在、次の日付と時刻の形式はサポートされていません。

- 日付形式 `yyyy-MM-dd`
- 日付形式 `dd-MMM-yy`
- 日付形式 `dd/MM/yy`
- 日付形式 `MM/dd/yy`
- `yy`の日付形式には、`yyyy`のみが表示されます。
- 時刻形式 `HH:mm:ss` (24 時間形式)

###### 数値で使用される 10 進記号

使用される 10 進記号は、**地域**設定の **[数値**形式] 設定でコンマが選択されている場合でも、常にドットです。 たとえば、 `15,5K` は `15.5K`として表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-asr"} -->
## ASR ルールのトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-asr
- Summary: Microsoft Defender ウイルス対策の攻撃面の縮小 (ASR) ルールにおける誤検知、偽陰性、その他の問題のトラブルシューティングを行います。 セルフサービス診断手順と、サポート ケースを開く前にデータを収集するためのガイダンスが含まれています。

[攻撃面縮小 (ASR) ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)に注意深く従った後でも、Microsoft Defender ウイルス対策で ASR ルールに関する問題が発生する可能性があります。 例:

- ASR ルールは、ファイルまたはプロセスをブロックするか、(誤検知) してはならない他のアクションを実行します。
- ASR ルールが説明どおりに動作しない、または本来ブロックすべきファイルやプロセスをブロックしません (誤検知なし)。

この記事では、問題を自分で解決できない場合に Microsoft でサポート ケースを開くためのデータの収集など、問題のトラブルシューティングに役立つ手順について説明します。 ASR ルールの詳細については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

### ASR ルールの前提条件を確認する

ASR ルールの要件については、「 [ASR ルールの要件](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#requirements-for-asr-rules)」を参照してください。

### デバイス上のアクティブな ASR ルールとアクションを確認する

デバイスの PowerShell で次のコマンドを実行して、構成済みの ASR ルール ID とその現在のアクション値を一覧表示します。 出力は、アクティブなルールと、それらが **ブロック**、 **監査**、または別のモードに設定されているかどうかを識別するのに役立ちます。

```powershell
$p = Get-MpPreference;0..([math]::Min($p.AttackSurfaceReductionRules_Ids.Count,$p.AttackSurfaceReductionRules_Actions.Count)-1) | % {[pscustomobject]@{Id=$p.AttackSurfaceReductionRules_Ids[$_];Action=$p.AttackSurfaceReductionRules_Actions[$_]}} | Format-Table -AutoSize
```

次の出力例は、[ **ID** ] 列の ASR ルール GUID と、[アクション] 列で構成されたアクション **値を示** しています。 この出力を使用して、 **ブロック モード (** アクション値 1) または **監査** モード (アクション値 2) に設定されているルールを確認します。

```powershell
Id                                   Action
--                                   ------
01443614-cd74-433a-b99e-2ecdc07bfc25      2
26190899-1602-49e8-8b27-eb1d0a1ce869      1
3b576869-a4ec-4529-8536-b80a7769e899      1
5beb7efe-fd9a-4556-801d-275e5ffc04cc      1
75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84      1
7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c      1
92e97fa1-2edf-4476-bdd6-9dd0b4dddc7b      1
9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2      2
b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4      1
be9ba2d9-53ea-4cdc-84e5-9b1eeee46550      1
c1db55ab-c21a-4637-bb3f-a12568109d35      2
d1e49aac-8f56-4280-b9ba-993a6d77406c      1
d3e037e1-3eb8-44c8-a917-57927947596d      2
d4f940ab-401b-4efc-aadc-ad5f3c50688a      2
e6db77e5-3df2-4cf1-b95a-636979351e5b      1
```

この例では、 [概要に示されている ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules) は、デバイスのさまざまな [ASR ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules) (2 = **監査** モード、1 = **ブロック** モード) でアクティブになっています。

注:

[グループ ポリシーを使用して ASR ルールを構成](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-group-policy)した場合は、ASR ルール GUID 値に引用符やスペースなどの余分な文字がないことを確認します。

ヒント

デバイス上の各 ASR ルール設定の実際の値と、それを構成したソースを表示するには、デバイス ページの [ **有効な設定** ] タブを使用します。 詳細については、「 [構成管理 - 有効な設定」を](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#configuration-management---effective-settings)参照してください。

### 不適切な ASR ルールをテスト用の監査モードに切り替える

**監査モード**の ASR ルールはファイルやプロセスをブロックしませんが、**ブロック**モードまたは**警告**モードでルールが実行したアクションは記録されます。

ASR ルールをデバイス (グループ ポリシー、Intune、PowerShell など) に配布するために使用したのと同じ方法を使用して、問題のあるルールを **監査** モードに設定します。 手順については、「 [攻撃面の縮小ルールを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)」を参照してください。

ヒント

ASR ルールが既に **監査** モードであった場合は、ブロックする必要があるファイルまたはプロセスをブロックしなかった理由を説明します (false negative)。 ASR ルールは、次のシナリオで誤って **監査** モードになる可能性があります。

- 別の機能をテストしていて、ASR ルールを **ブロック** モードまたは **警告** モードに戻すのを忘れました。
- 自動化された PowerShell スクリプトによってルール モードが変更されました。

**監査**モードでルールを構成した後、次の手順を実行します。

1. 問題の原因となるデバイスでアクションを実行します。 たとえば、ファイルを開くか、ブロックされていないがブロックする必要があるプロセス (false negative) を実行します。
2. [ASR ルール アクティビティを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)。

    具体的には、Windows イベント ビューアーの **イベント ID** の値を **、Applications and Services ログ**&gt;**Microsoft**&gt;**Windows**&gt;**Windows Defender**&gt;**Operational** ログの次の値でフィルター処理します。

    - **ブロック イベント**: 1121
    - **監査イベント**: 1122
    - **警告モードのユーザーオーバーライドイベント**: 1129
    - **構成の変更**: 5007

    詳細については、「[Windows イベント ビューアーで攻撃面の縮小イベントを表示する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events#browse-attack-surface-reduction-events-in-windows-event-viewer)」を参照してください。

    [Image: [イベント ビューアー] ページのスクリーンショット。]

### ASR ルールが期待どおりに機能しない場合に実行する手順

ASR ルールが引き続き期待どおりに動作しない場合は、次のいずれかの手順を実行します。

- 誤検知の場合は、ASR 規則の除外としてファイルまたはパスを追加します。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- ASR ルールの偽陰性または誤検知を報告するには、[Microsoft セキュリティ インテリジェンス Web ベースの申請フォーム](https://www.microsoft.com/wdsi/support/report-exploit-guard)を使用します。 Windows E5 サブスクリプションでは、[アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)から関連するアラートへのリンクを提供することもできます。
- MICROSOFTする ASR ルールに関連する問題を報告する場合は、問題のトラブルシューティングに役立つ診断データを収集して送信する必要があります。 MDE クライアント アナライザーまたは MpCmdRun の使用方法については、次の診断データ収集セクションを参照してください。

### Microsoft サポートの診断データを収集する

ASR ルールの問題のMicrosoftでサポート ケースを開く場合は、影響を受けるデバイスから診断データを収集する必要があります。 MDE クライアント アナライザーまたは MpCmdRun コマンド ライン ツールを使用して、必要な診断ファイルを生成できます。

#### MDE クライアント アナライザーを使用して診断データを収集する

MDE クライアント アナライザーを使用して診断データを収集するには、次の手順に従います。

1. [MDE クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)をダウンロードします。
2. 問題の再現に不可欠ではないデバイス上のアプリをすべて閉じます。
3. 詳細モードで MDE クライアント アナライザーを実行し、ASR 関連の動作をトラブルシューティングするための詳細な診断データを収集します。 `-v` スイッチを使用すると、詳細ログ記録が有効になり、Microsoft サポートが ASR ルールの問題を診断するために必要とする追加の詳細情報が記録されます。 アナライザーは [ローカルで実行することも、ライブ応答を使用して](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)実行することもできます。

    ```dos
    C:\Work\tools\MDEClientAnalyzer\MDEClientAnalyzer.cmd -v
    ```

    ヒント

    複製の試行中にログ収集が行われるようにします。

#### MpCmdRun を使用して診断データを収集する

`MpCmdRun.exe -GetFiles` を使用して `C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab` に診断ログ ファイルを手動で生成するには、[Microsoft Defender Antivirus の診断データを収集する](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data) の手順を参照してください。

`MpSupportFiles.cab` ファイルでは、次のファイルが最も関連します。

- `MPOperationalEvents.txt`: Microsoft Defenderウイルス対策操作ログのイベント ビューアーにあるのと同じレベルの情報が含まれます。
- `MPRegistry.txt`: .cab ファイルを生成したときの現在のMicrosoft Defenderウイルス対策構成をすべて分析します。
- `MPLog.txt`: Microsoft Defender ウイルス対策のすべてのアクションおよび操作に関する詳細情報。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-av-performance-issues-with-procmon"} -->
## プロセス モニター Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon
- Summary: プロセス モニター Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング

ヒント

まず、CPU 使用率の高いなど、パフォーマンスの問題の一般的な理由を確認します。 **[Microsoft Defender Antivirus のリアルタイム保護機能 (RTP) またはスキャン (定期またはオンデマンド) に関連するパフォーマンスの問題のトラブルシューティングを](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-performance-issues)**参照してください。 次に、[Microsoft Defenderウイルス対策パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)を実行します。 このツールは、マルウェア対策サービス実行可能ファイル、Microsoft Defenderウイルス対策サービス、MsMpEng.exe など、Microsoft Defenderウイルス対策の CPU 使用率が高い原因を特定するのに役立ちます。 Microsoft Defenderウイルス対策パフォーマンス アナライザーで CPU 使用率が高い根本原因が特定されない場合は、**[プロセッサ モニター](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon)**の実行に進みます。 実行するツールキットの最後のツールは、 [Windows パフォーマンス レコーダー UI (WPRUI) または Windows Performance Recorded (WPR コマンド ライン) です](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-wprui)。

### プロセス モニターを使用してプロセス ログをキャプチャする

プロセス モニター (ProcMon) は、プロセスのリアルタイム データを提供する高度な監視ツールです。 CPU 使用率の高いなどのパフォーマンスの問題をキャプチャし、発生したアプリケーション互換性シナリオを監視するために使用できます。

プロセス モニター (ProcMon) トレースをキャプチャするには、MDE クライアント アナライザーを使用するか、手動プロセスを使用します。

#### MDE クライアント アナライザーの使用

1. [MDE クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)をダウンロードします。
2. [ライブ応答またはローカル](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)を使用して、MDE クライアント アナライザーを実行します。

    ヒント

    トレースを開始する前に、問題が再現可能であることを確認してください。 さらに、問題の再現に貢献しないアプリケーションを閉じます。
3. `-c` スイッチと`-v` スイッチを使用して、MDE クライアント アナライザーを実行します。

    ```powershell
    C:\Work\tools\MDEClientAnalyzer\MDEClientAnalyzer.cmd -c -v
    ```

#### 手動プロセス

1. [プロセス モニター v4.01](https://learn.microsoft.com/ja-jp/sysinternals/downloads/procmon) を `C:\temp` などのフォルダーにダウンロードします。
2. ファイルの Web マークを削除するには:

    1. **ProcessMonitor.zip** を右クリックし、[プロパティ] を選択**します**。
    2. *全般* タブで、*セキュリティ* を探してください。
    3. **[ブロック解除**] の横にあるチェック ボックスをオンにします。
    4. **[適用]** を選択します。

    [Image: ProcessMonitor.zip ファイルから]
3. フォルダー パスが`C:\temp`されるように、`C:\temp\ProcessMonitor`でファイルを解凍します。
4. トラブルシューティング  **を**  行っている Windows クライアントまたは Windows サーバーにProcmon.exeをコピーします。

    ヒント

    ProcMon を実行する前に、CPU 使用率の高い問題に関連しない他のすべてのアプリケーションが閉じられていることを確認してください。 この手順を実行すると、チェックするプロセスの数を最小限に抑えることができます。
5. ProcMon は、Procmon.exe またはコマンド ラインを使用する 2 つの方法で起動できます。

    - [Procmon.exe](https://learn.microsoft.com/ja-jp/sysinternals/downloads/procmon)を使用するには、ダウンロードして管理者として開きます。

        1. ProcMon を初めて使用する場合は、[ **同意** する] をクリックしてプロセス モニターライセンス契約に同意します。

            [Image: プロセス モニターライセンス契約を示すスクリーンショット。]
        2. ログ記録が自動的に開始されるので、[キャプチャ] ボタンを選択するか**、Ctrl + E キー**を押して**キャプチャ**を停止します。

            [Image: ProcMon キャプチャを停止するボタンを示すスクリーンショット。]
        3. キャプチャが停止したことを確認するには、[ **キャプチャ** ] ボタンで一時停止アイコンを探し、[ **クリア** ] ボタンを選択するか **Ctrl + X キー**を押して、ログに記録されたエントリを削除します。

            [Image: ProcMon キャプチャを開始するボタンを示すスクリーンショット。]

            [Image: ProcMon エントリをクリアするボタンを示すスクリーンショット。]
    - コマンド ラインを使用するには、管理者としてコマンド プロンプトを開きます。 次に、次のコマンドを実行します。

        [Image: Procmon.exe を実行する管理者特権のコマンド プロンプト ウィンドウを示すスクリーンショット。]

    ヒント

    データをキャプチャするときに ProcMon ウィンドウをできるだけ小さくして、トレースを簡単に開始および停止できるように[Image: 、Procmon を最小化したデスクトップを示すスクリーンショット。]
6. [フィルター] アイコンを選択して **フィルター** を設定します。 Standardフィルターは既定で設定されます。 キャプチャが完了した後で結果をフィルター処理することもできます。 フィルターを適用した場合は、[ **適用** ] をクリックし、[ **OK] をクリックします**。

    [Image: [フィルター] ウィンドウを開く方法を示すスクリーンショット。]

    [Image: [フィルター] ウィンドウを示すスクリーンショット。]
7. キャプチャを開始するには、もう一度 [ **キャプチャ** ] ボタンを選択します。
8. 問題を再現します。

    ヒント

    問題が再現されるまで待ってから、トレースの開始時にタイムスタンプをメモします。
9. CPU 使用率が高い間に 2 分から 4 分のプロセス アクティビティをキャプチャした後、[キャプチャ] ボタンをクリックして **キャプチャ** を停止します。
10. `.pml`形式の一意の名前でキャプチャを保存するには、[**ファイル**] に移動し、[**保存**]をクリックします。ラジオ ボタン [**すべてのイベント**] と **[ネイティブ プロセス モニター形式 (PML)]** を選択していることを確認します。

    [Image: [設定の保存] ページを示すスクリーンショット。]
11. 追跡を向上させるために、既定のパスを `C:\temp\ProcessMonitor\LogFile.PML` から `C:\temp\ProcessMonitor\%ComputerName%_LogFile_MMDDYEAR_Repro_of_issue.PML` 場所に変更します。

    - `%ComputerName%` はデバイス名です
    - `MMDDYEAR` は月、日、年です
    - `Repro_of_issue` は、再現しようとしている問題の名前です

    ヒント

    正常に動作しているシステムがある場合は、比較のためにサンプル ログを取得するとよいでしょう。
12. `.pml` ファイルを圧縮し、Microsoft サポートに送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-av-performance-issues-with-wprui"} -->
## WPRUI Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-wprui
- Summary: WPRUI Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング

ヒント

まず、「[Microsoft Defenderウイルス対策リアルタイム保護 (RTP) またはスキャン (スケジュール済みまたはオンデマンド) に関連するパフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-performance-issues)」で、CPU 使用率の高いなどのパフォーマンスの問題の一般的な理由を確認します。 次に、[Microsoft Defenderウイルス対策パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)を実行して、Microsoft Defender ウイルス対策 (マルウェア対策サービス実行可能ファイル、Microsoft Defenderウイルス対策サービス、または MsMpEng.exe) で CPU 使用率が高い原因を分析します。 Microsoft Defenderウイルス対策パフォーマンス アナライザーで CPU 使用率が高い根本原因が特定されない場合は、[プロセッサ モニター](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon)を実行して、Microsoft Defender ウイルス対策の CPU 使用率が高い原因を絞り込むか、特定します。 ツールキットの最後のツールは、この記事で説明するように、Windows パフォーマンス レコーダー UI (WPRUI) または Windows Performance Recorder (WPR コマンド ライン) を実行することです。

### Windows パフォーマンス レコーダーを使用してパフォーマンス ログをキャプチャする

Windows パフォーマンス レコーダー (WPR) は、Windows 記録用のイベント トレースを作成する強力な記録ツールであり、Microsoft サポートへの提出に追加情報を含めることができます。

WPR は Windows Assessment and Deployment Kit (Windows ADK) の一部であり、 [Windows ADK のダウンロードとインストール](https://learn.microsoft.com/ja-jp/windows-hardware/get-started/adk-install)からダウンロードできます。 Windows 10 [SDK](https://developer.microsoft.com/windows/downloads/windows-10-sdk/) のWindows 10 ソフトウェア開発キットの一部としてダウンロードすることもできます。

または、「 [WPR UI を使用してパフォーマンス ログをキャプチャする](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-wprui)」の手順に従うか、コマンド ライン ツールを使用 *wpr.exe*[WPR CLI を使用してパフォーマンス ログをキャプチャ](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-wprui)します。 どちらも、Windows 8以降のバージョンで使用できます。

Windows パフォーマンス レコーダー (WPRUI) トレースをキャプチャするには、次の 2 つの方法があります。

1. MDE クライアント アナライザーの使用
2. 手動

### MDE クライアント アナライザーの使用

1. [MDE クライアント アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)をダウンロードします。
2. [ライブ応答またはローカル](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)を使用して、MDE クライアント アナライザーを実行します。

    ヒント

    トレースを開始する前に、問題が再現可能であることを確認してください。 さらに、問題の再現に貢献しないアプリケーションを閉じます。
3. `-a` スイッチと `-v` スイッチを使用して、MDE クライアント アナライザーを実行します。

    PowerShellCopy

    ```
    C:\Work\tools\MDEClientAnalyzer\MDEClientAnalyzer.cmd -a -v
    ```

### 手動

#### WPR UI を使用してパフォーマンス ログをキャプチャする

ヒント

複数のデバイスでこの問題が発生している場合は、RAM が最も多いデバイスを使用します。

1. WPR をダウンロードしてインストールします。
2. [ *Windows キット] で*、[ **Windows パフォーマンス レコーダー**] を右クリックします。

    [Image: [スタート] メニューを示すスクリーンショット]
3. [ **その他]** を選択します。 [ **管理者として実行]** を選択します。
4. [ユーザー アカウント制御] ダイアログ ボックスが表示されたら、[ **はい** ] を右クリックします。

    [Image: UAC ページを示すスクリーンショット。]
5. 次に、[Microsoft Defender for Endpoint の分析](https://github.com/YongRhee-MDE/Scripts/blob/master/MDAV.wprp)プロファイルをダウンロードし、`MDAV.wprp` などのフォルダーに `C:\temp` として保存します。
6. [WPR] ダイアログ ボックスで、[ **その他のオプション**] を選択します。

    [Image: その他のオプションを選択できるページを示すスクリーンショット]
7. [ **プロファイルの追加]を** 選択し、 `MDAV.wprp` ファイルのパスを参照します。
8. [カスタム測定値] の下に、Microsoft Defender for Endpoint analysis という新しいプロファイルが表示されるはずです。

    [Image: ファイル内を示すスクリーンショット。]

    警告

    Windows Serverに 64 GB 以上の RAM がある場合は、`Microsoft Defender for Endpoint analysis for large servers`ではなくカスタム測定`Microsoft Defender for Endpoint analysis`を使用します。 そうしないと、システムが大量の非ページ プール メモリまたはバッファーを消費し、システムが不安定になる可能性があります。 これに対処するには、 **リソース分析** を調べて、追加するプロファイルを選択します。 このカスタム プロファイルは、詳細なパフォーマンス分析に必要なコンテキストを提供します。
9. WPR UI で Microsoft Defender for Endpoint の詳細分析プロファイル用カスタム測定を使用するには:

    1. *第 1 レベルのトリアージ*、*リソース分析*、*シナリオ分析*グループの下でプロファイルが選択されていないことを確認します。
    2. [ **カスタム測定値] を選択します**。
    3. **Microsoft Defender for Endpoint 分析** を選択します。
    4. **Detail** レベルで *Verbose* を選択します。
    5. [ログ モード] で [ **ファイル** ] または [ **メモリ** ] を選択します。

    重要

    パフォーマンスの **問題を直接** 再現できる場合は、[ファイル] を選択してファイル ログ モードを使用します。 ほとんどの問題はこのカテゴリに該当します。 ただし、問題を直接再現できない場合は、[ **メモリ** ] を選択してメモリ ログ モードを使用します。 これにより、実行時間が長いため、トレース ログが過度に膨らむのを防ぎます。
10. これで、データを収集する準備ができました。 不要なアプリケーションをすべて閉じます。 [ **オプションの非表示]** を選択して、WPR ウィンドウが占有する領域を小さくします。

    [Image: [非表示] オプションを示すスクリーンショット。]
11. [**スタート**] を選択します。

    [Image: [システム情報の記録] ページを示すスクリーンショット。]
12. 問題を再現します。

    ヒント

    データ収集を最大 5 分に制限します。 大量のデータが収集されるため、理想的には 2 分から 3 分を目指します。
13. [**保存**] を選択します。

    [Image: [保存] オプションを示すスクリーンショット。]
14. 問題の **詳細な説明を入力します。問題** に関する情報と問題の再現方法を入力します。

    [Image: 入力したウィンドウを示すスクリーンショット。]
15. [ **ファイル名]:** を選択して、トレース ファイルを保存する場所を決定します。 既定では、 `%user%\Documents\WPR Files\`に保存されます。
16. [**保存**] を選択します。

    [Image: WPR で一般トレースを収集していることを示すスクリーンショット。]
17. トレースがマージされて保存されたら、[ **フォルダーを開く**] を右クリックします。

    [Image: WPR トレースが保存されたことを示す通知を表示するスクリーンショット。]
18. Microsoft サポートへの提出物に、ファイルとフォルダーの両方を含めてください。

    [Image: ファイルとフォルダーの詳細を示すスクリーンショット。]

#### WPR CLI を使用してパフォーマンス ログをキャプチャする

コマンド ライン ツール wpr.exe を使用して WPR トレースを収集するには:

1. **[Microsoft Defender for Endpoint 分析](https://github.com/YongRhee-MDE/Scripts/blob/master/MDAV.wprp)** のパフォーマンス トレース プロファイルを、`MDAV.wprp` などのローカル ディレクトリに `C:\traces` としてダウンロードします。
2. **[スタート メニュー**] アイコンを右クリックし、[**Windows PowerShell (管理)]** または **[コマンド プロンプト (管理)]** を選択して、管理 コマンド プロンプト ウィンドウを開きます。
3. [ユーザー アカウント制御] ダイアログ ボックスで [ **はい** ] を選択します。
4. **コマンド プロンプト (管理)** で、次のコマンドを実行して、Microsoft Defender for Endpointパフォーマンス トレースを開始します。

    ```console
    
    wpr.exe -start C:\traces\MDAV.wprp!WD.Verbose -filemode
    
    ```

    警告

    Windows Serverに 64 GB 以上の RAM がある場合は、プロファイルの`WDForLargeServers.Light`と`WDForLargeServers.Verbose`の代わりに、プロファイル`WD.Light`と`WD.Verbose`をそれぞれ使用します。 そうしないと、システムが大量の非ページ プール メモリまたはバッファーを消費し、システムが不安定になります。
5. 問題を再現します。

    ヒント

    データ収集を最大 5 分に制限します。 大量のデータが収集されるため、理想的には 2 分から 3 分を目指します。
6. **コマンド プロンプト (管理)** で、次のコマンドを実行して、Microsoft Defender for Endpointパフォーマンス トレースを開始します。

    ```console
    wpr.exe -stop merged.etl "Timestamp when the issue was reproduced, in HH:MM:SS format" "Description of the issue" "Any error that popped up"
    ```
7. トレースがマージされるまで待ちます。
8. Microsoft サポートへの提出物に、ファイルとフォルダーの両方を含めてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-cloud-connect-mdemac"} -->
## macOS でのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-cloud-connect-mdemac
- Summary: この記事では、macOS でのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティング方法について説明します

**プラットフォーム** macOS

この記事では、macOS でのMicrosoft Defender for Endpointのクラウド接続に関する問題のトラブルシューティングを行う方法について説明します。

### 接続テストを実行する

macOS 上の Defender for Endpoint が現在のネットワーク設定でクラウドと通信できるかどうかをテストするには、コマンド ラインから接続テストを実行します。

```Bash
mdatp connectivity test
```

予期される出力:

```Bash
Testing connection with https://cdn.x.cp.wd.microsoft.com/ping ... [OK]
Testing connection with https://eu-cdn.x.cp.wd.microsoft.com/ping ... [OK]
Testing connection with https://wu-cdn.x.cp.wd.microsoft.com/ping ... [OK]
Testing connection with https://x.cp.wd.microsoft.com/api/report ... [OK]
Testing connection with https://winatp-gw-cus.microsoft.com/test ... [OK]
Testing connection with https://winatp-gw-eus.microsoft.com/test ... [OK]
Testing connection with https://winatp-gw-weu.microsoft.com/test ... [OK]
Testing connection with https://winatp-gw-neu.microsoft.com/test ... [OK]
Testing connection with https://winatp-gw-ukw.microsoft.com/test ... [OK]
Testing connection with https://winatp-gw-uks.microsoft.com/test ... [OK]
Testing connection with https://eu-v20.events.data.microsoft.com/ping ... [OK]
Testing connection with https://us-v20.events.data.microsoft.com/ping ... [OK]
Testing connection with https://uk-v20.events.data.microsoft.com/ping ... [OK]
Testing connection with https://v20.events.data.microsoft.com/ping ... [OK]
```

接続テストに失敗した場合は、デバイスにインターネット アクセスがあるかどうか、および[製品に必要なエンドポイントのいずれかが](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#network-connectivity)プロキシまたはファイアウォールによってブロックされているかどうかをチェックします。

curl エラー 35 または 60 のエラーは、SSL または HTTPS 検査の潜在的な問題を示す証明書のピン留め拒否を示します。 SSL 検査の構成に関する手順を参照してください。

### プロキシを使用しない環境、またはプロキシ自動構成 (PAC) または Web プロキシ自動検出プロトコル (WPAD) を使用した環境のトラブルシューティング手順

プロキシがない環境、またはプロキシ自動構成 (PAC) または Web プロキシ自動検出プロトコル (WPAD) を使用して、接続がブロックされていないことをテストするには、次の手順を使用します。

プロキシまたはファイアウォールが匿名トラフィックをブロックしている場合は、前に一覧表示した URL で匿名トラフィックが許可されていることを確認します。

警告

認証済みのプロキシはサポートされていません。 PAC、WPAD、または静的プロキシのみが使用されていることを確認します。 セキュリティ上の理由から、SSL 検査とプロキシのインターセプトもサポートされていません。 macOS 上のMicrosoft Defender for Endpointからインターセプトなしで関連する URL にデータを直接パススルーするように、SSL 検査とプロキシ サーバーの例外を構成します。 インターセプト証明書をグローバル ストアに追加しても、インターセプトは許可されません。 接続がブロックされていないことをテストするには: Microsoft Edge for macOS や Safari などのブラウザーで、 https://x.cp.wd.microsoft.com/api/report と https://cdn.x.cp.wd.microsoft.com/pingを開きます。

必要に応じて、ターミナルで次のコマンドを実行します。

```Bash
curl -w ' %{url_effective}\n' 'https://x.cp.wd.microsoft.com/api/report' 'https://cdn.x.cp.wd.microsoft.com/ping' 
```

このコマンドの出力は次のようになります。

```bash
OK https://x.cp.wd.microsoft.com/api/report
OK https://cdn.x.cp.wd.microsoft.com/ping
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-collect-support-log"} -->
## ライブ応答を使用してMicrosoft Defender for Endpointでサポート ログを収集する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-collect-support-log
- Summary: ライブ応答を使用してログを収集し、Microsoft Defender for Endpointの問題をトラブルシューティングする方法について説明します

サポートに問い合わせるときに、Microsoft Defender for Endpoint Client Analyzer ツールの出力パッケージを提供するように求められる場合があります。

この記事では、Windows および Linux マシンで Live Response を使用してツールを実行する方法について説明します。

### Windows

1. [Microsoft Defender for Endpoint Client Analyzer](https://aka.ms/MDEClientAnalyzerPreview) の **Tools** サブディレクトリ内にある必要なスクリプトをダウンロードして取得します。

    たとえば、基本的なセンサーとデバイスの正常性ログを取得するには、 `..\Tools\MDELiveAnalyzer.ps1`をフェッチします。

    - Microsoft Defenderウイルス対策に関連する追加のログが必要な場合は、`..\Tools\MDELiveAnalyzerAV.ps1`を使用してください。
    - [Microsoft Endpoint Data Loss Prevention](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about) 関連のログが必要な場合は、`..\Tools\MDELiveAnalyzerDLP.ps1`を使用してください。
    - ネットワークと [Windows フィルター プラットフォーム](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/windows-filtering-platform-architecture-overview) に関連するログが必要な場合は、`..\Tools\MDELiveAnalyzerNet.ps1` を使用してください。
    - [プロセス モニター](https://learn.microsoft.com/ja-jp/sysinternals/downloads/procmon) ログが必要な場合は、`..\Tools\MDELiveAnalyzerAppCompat.ps1`を使用してください。
2. 調査する必要があるマシンで [ライブ応答セッション](https://learn.microsoft.com/defender-endpoint/live-response#initiate-a-live-response-session-on-a-device) を開始してください。
3. [**ファイルをライブラリにアップロード**] を選択します。

    [Image: アップロードするファイル]
4. **ファイルの選択**を選びます。 [Image: 「ファイルを選択」ボタン-1]
5. `MDELiveAnalyzer.ps1`という名前のダウンロードしたファイルを選択し、[**確認**] を選択します。

    [Image: 「ファイルの選択」ボタン-2]

    `MDEClientAnalyzerPreview.zip` ファイルでもこの手順を繰り返します。
6. LiveResponse セッションでは引き続き、次のコマンドを使用してアナライザーを実行し、結果のファイルを収集します。

    ```console
    Putfile MDEClientAnalyzerPreview.zip
    Run MDELiveAnalyzer.ps1
    GetFile "C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\MDECA\MDEClientAnalyzerResult.zip"
    ```

    [Image: コマンドの画像。]

#### 追加情報

- MDE クライアント アナライザーの最新の*プレビュー* バージョンは、https://aka.ms/MDEClientAnalyzerPreviewでダウンロードできます。
- マシンが Microsoft Defender for Endpoint クラウド サービスと通信していない場合、または期待どおりに Microsoft Defender for Endpoint ポータルに表示されない場合に、マシン上でデータをローカルに収集する方法の詳細については、[Microsoft Defender for Endpoint サービス URL へのクライアント接続を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity) を参照してください。
- [ライブ応答コマンドの例](https://learn.microsoft.com/defender-endpoint/live-response-command-examples)で説明されているように、コマンドの末尾に `&` 記号を指定することで、バックグラウンド処理としてログを収集することもできます。

    ```console
    Run MDELiveAnalyzer.ps1&
    ```

### Linux

Pythonを必要としないバイナリのライブレスポンスアクションペアか、Pythonアクションペアのいずれかを使いましょう。 各インストーラーはデバイス上で必要なClient Analyzerパッケージをダウンロードし、検証します。

#### 前提条件

- バイナリ操作には `curl`、`find`、`mktemp`、`od`、`sha256sum`、`stat`、`unzip`、および標準的なPOSIXシェルユーティリティが必要です。 彼らは `python3`を必要としません。
- Pythonアクションには、一般的な前提条件に加えて`python3`が必要です。
- デバイスはHTTPS経由でMicrosoftのダウンロードエンドポイントに到達できなければなりません。 これができない場合は、[Linux でクライアント アナライザーを実行する](https://learn.microsoft.com/defender-endpoint/run-analyzer-linux)の手順に従い、デバイスがアクセス可能なパッケージの場所を指定して、ローカル ワークフローを使用してください。

コレクション用に、以下のワークフローのいずれか1つを選んでください。

#### オプション1: バイナリクライアントアナライザー

##### バイナリクライアントアナライザーをインストールする

1. 2つのバイナリアクションファイルをダウンロードしてください:

    - [InstallXMDEClientAnalyzer.sh](https://github.com/microsoft/mdatp-xplat/blob/master/linux/LiveResponse/ClientAnalyzer/InstallXMDEClientAnalyzer.sh)
    - [MDESupportTool.sh](https://github.com/microsoft/mdatp-xplat/blob/master/linux/LiveResponse/ClientAnalyzer/MDESupportTool.sh)
2. Windowsでアクションファイルを準備する場合は、Unixの行末に変換してください。
3. 両方のファイルをライブレスポンスライブラリにアップロードしてください。 各アクションは自己完結型です。
4. [ライブレスポンスセッション](https://learn.microsoft.com/defender-endpoint/live-response#initiate-a-live-response-session-on-a-device)を開始し、パラメータなしでインストーラーを実行してください：

    ```console
    run InstallXMDEClientAnalyzer.sh
    ```
5. インストーラーに表示されたワークスペースIDをコピーしてください。 `mde-client-analyzer-binary-`に続いて、16個の小文字の16進文字が続く形式です。

##### バイナリ Client Analyzer を実行します

インストーラーのものと完全に一致するワークスペースIDでマッチングサポートアクションを実行してください:

```console
run MDESupportTool.sh -parameters "mde-client-analyzer-binary-<workspace-id>"
```

アクションは適切なamd64またはarm64パッケージを選択し、診断収集を開始します。

#### オプション2:Pythonクライアントアナライザー

##### Pythonクライアントアナライザーをインストールする

1. 2つのPythonアクションファイルをダウンロードしてください:

    - [InstallXMDEPythonClientAnalyzer.sh](https://github.com/microsoft/mdatp-xplat/blob/master/linux/LiveResponse/ClientAnalyzer/InstallXMDEPythonClientAnalyzer.sh)
    - [MDEPythonSupportTool.sh](https://github.com/microsoft/mdatp-xplat/blob/master/linux/LiveResponse/ClientAnalyzer/MDEPythonSupportTool.sh)
2. Windowsでアクションファイルを準備する場合は、Unixの行末に変換してください。
3. 両方のファイルをライブレスポンスライブラリにアップロードしてください。 各アクションは自己完結型です。
4. [ライブレスポンスセッション](https://learn.microsoft.com/defender-endpoint/live-response#initiate-a-live-response-session-on-a-device)を開始し、パラメータなしでインストーラーを実行します:

    ```console
    run InstallXMDEPythonClientAnalyzer.sh
    ```
5. インストーラーに表示されたワークスペースIDをコピーしてください。 形式は`mde-client-analyzer-python-`で、その後に16個の小文字の16進文字が続きます。

##### Pythonクライアントアナライザーを実行してください

インストーラーから取得したワークスペース ID と完全に一致するサポート アクションを実行します:

```console
run MDEPythonSupportTool.sh -parameters "mde-client-analyzer-python-<workspace-id>"
```

この操作により、診断情報の収集が開始されます。

#### 診断パッケージを取得してください

ランナーはクライアントアナライザーを起動する前に、プライベートの実行ディレクトリのパスを出力します。 アクションが終わったら、そのディレクトリから生成された診断アーカイブを取得してください。 アナライザーが報告したアーカイブファイル名を使いましょう。

```output
Client Analyzer run directory: /var/tmp/<workspace-id>/runs/run-<run-id>
```

```console
GetFile "<run-directory>/<diagnostic-archive>.zip"
```

成功したワークスペースがこれらのアクションによって自動的に削除されることはなく、これらのアクションが固定されたクリーンアップ間隔を定義するわけでもありません。 アーカイブを迅速に取得し、組織の `/var/tmp` 保持およびクリーンアップポリシーを遵守してください。 アナライザーがエラーを報告した場合は、エラー出力と[「Linux でクライアント アナライザーを実行する」](https://learn.microsoft.com/defender-endpoint/run-analyzer-linux)ガイダンスを使ってデバイスのトラブルシューティングを行ってください。

#### セキュリティとライフサイクル

- インストーラーは `/var/tmp`の下にランダム化されたプライベートワークスペースを作成し、ダウンロードしたパッケージとエントリーポイントを検証し、セットアップが成功した後にのみ完了レコードを書き込みます。
- ランナーは実行直前にワークスペース、完了記録、所有権、権限、エントリーポイントダイジェストを再検証します。
- ローカルクリーンアップポリシーでワークスペースが削除されたり、ランナーが検証失敗を報告した場合は、インストーラーを再実行してください。
- 新しいバージョンが公開された際、Live Responseライブラリで、選択したパッケージの両方のアクションファイルを置き換えてください。 以前にアップロードしたファイルやダウンロード済みのパッケージは自動で更新されません。

このガイダンスはLinuxのライブレスポンスアクションにのみ適用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-device-discovery-network-scans"} -->
## Microsoft Defender for Endpointでのデバイス検出と認証されたネットワーク スキャンのトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-device-discovery-network-scans
- Summary: Microsoft Defender for Endpointでデバイス検出と認証済みネットワーク スキャンのトラブルシューティングを行う方法について説明します。

[デバイス検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery) を使用すると、管理されていないデバイスの可視性を向上させ、そのセキュリティ体制を評価し、適切なアクションを実行してセキュリティを保護できます。

[認証されたネットワーク スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#authenticated-network-scans) を使用すると、特に特定のサブネットをスキャンするシナリオで、特定のネットワーク デバイスをスキャンできます。

この記事には、デバイス検出と認証済みネットワーク スキャンのトラブルシューティング情報が含まれています。

### セキュリティ ツールは、セキュリティ ツールによって開始された UnicastScanner.ps1/PSScript\_{GUID}.ps1 またはポート スキャン アクティビティに対してアラートを生成します

アクティブなプローブ スクリプトは Microsoft によって署名され、安全です。 除外リストには、次のパスを追加できます。

`C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\*.ps1`

### スキャナーのインストールに失敗しました

ファイアウォール設定で、必要な URL が許可されているドメインに追加されていることを確認します。 また、「 [デバイス プロキシとインターネット接続の設定を構成する」](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)の説明に従ってプロキシ設定が構成されていることを確認します。

### Microsoft.com/devicelogin Web ページが表示されませんでした

ファイアウォールで許可されているドメインに必要な URL が追加されていることを確認します。 また、「 [デバイス プロキシとインターネット接続の設定を構成する」](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)の説明に従ってプロキシ設定が構成されていることを確認します。

### 数時間後にネットワーク デバイスがデバイス インベントリに表示されない

スキャン結果は、ネットワーク デバイスの認証済みスキャン構成を完了した後に行われた最初のスキャンの数時間後に更新する必要があります。

デバイスがまだ表示されない場合は、スキャン中のデバイスでサービス `MdatpNetworkScanService` が実行されていることを確認し、スキャナーをインストールし、関連するネットワーク デバイス認証スキャン構成で "スキャンの実行" を実行します。

5 分経っても結果が表示されない場合は、 `MdatpNetworkScanService` サービスを再起動します。

### デバイスの最終表示時間が 24 時間を超えています

スキャナーが正しく実行されていることを確認します。 次に、スキャン定義 (スキャンの保存された設定) に移動し、[テストの実行] を選択します。関連する IP アドレスから返されるエラー メッセージを確認します。

### スキャナーが構成されているが、スキャンが実行されていない

認証スキャナーは現在、[連邦情報処理標準 (FIPS)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/system-cryptography-use-fips-compliant-algorithms-for-encryption-hashing-and-signing) に準拠していない暗号化アルゴリズムを使用するため、organizationが FIPS 準拠アルゴリズムの使用を強制している場合、スキャナーは動作できません。

FIPS に準拠していないアルゴリズムを許可するには、スキャナーが実行されるデバイスのレジストリで次の値を設定します。

DWORD 値の名前が `Enabled` で、値が `0x0` であるコンピューター `\HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\FipsAlgorithmPolicy`。

FIPS 準拠のアルゴリズムは、米国連邦政府の部門と機関に関連してのみ使用されます。

### 登録エラー: 新しいエージェントを追加するためのアクセス許可が不足しています

登録はエラーで完了しました: 「新しいエージェントを追加するための十分な権限がないようです。」 必要なアクセス許可は"Defenderでセキュリティ設定を管理する" です。任意のキーを押して終了します。

この問題を解決するには、次のいずれかのアクションを実行します。

- システム管理者に、必要なアクセス許可を割り当ててもらいます。
- 別の関連するメンバーにサインイン コードとリンクを提供して、サインイン プロセスの支援を依頼します。

### 登録プロセスで、コマンドラインで指定されたリンクを使用すると登録が失敗する

別のブラウザーを試すか、サインイン リンクとコードを別のデバイスにコピーします。

### テキストが小さすぎるか、コマンド ラインからテキストをコピーできない

デバイスのコマンド ライン設定を変更して、テキスト サイズのコピーと変更を許可します。

### アンマネージド デバイスの正常性状態は常に "アクティブ" です。

一時的に、デバイスの実際の状態に関係なく、デバイス インベントリの標準保有期間中、アンマネージド デバイスの正常性状態は "アクティブ" になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-exploit-protection-mitigations"} -->
## Exploit Protection の軽減策のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-exploit-protection-mitigations
- Summary: すべての軽減策を削除し、代わりにベースライン構成ファイルをインポートするプロセスなど、Windows セキュリティで不要な軽減策に対処する方法について説明します。

一連の Exploit Protection の軽減策 (構成と呼ばれます) を作成すると、構成のエクスポートとインポートのプロセスによって不要な軽減策がすべて削除されない場合があります。

Windows セキュリティで不要な軽減策を手動で削除することも、次のプロセスを使用して、すべての軽減策を削除し、代わりにベースライン構成ファイルをインポートすることもできます。

1. 次の PowerShell スクリプトを使用して、すべてのプロセス軽減策を削除します。

    ```PowerShell
    # Check if Admin-Privileges are available
    function Test-IsAdmin {
        ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")
    }
    
    # Delete ExploitGuard ProcessMitigations for a given key in the registry. If no other settings exist under the specified key,
    # the key is deleted as well
    function Remove-ProcessMitigations([Object] $Key, [string] $Name) {
        Try {
            if ($Key.GetValue("MitigationOptions")) {
                Write-Host "Removing MitigationOptions for:      " $Name
                Remove-ItemProperty -Path $Key.PSPath -Name "MitigationOptions" -ErrorAction Stop;
            }
            if ($Key.GetValue("MitigationAuditOptions")) {
                Write-Host "Removing MitigationAuditOptions for: " $Name
                Remove-ItemProperty -Path $Key.PSPath -Name "MitigationAuditOptions" -ErrorAction Stop;
            }
            if ($Key.GetValue("EAFModules")) {
                Write-Host "Removing EAFModules for: " $Name
                Remove-ItemProperty -Path $Key.PSPath -Name "EAFModules" -ErrorAction Stop;
            }
    
            # Remove the FilterFullPath value if there is nothing else
            if (($Key.SubKeyCount -eq 0) -and ($Key.ValueCount -eq 1) -and ($Key.GetValue("FilterFullPath"))) {
                Remove-ItemProperty -Path $Key.PSPath -Name "FilterFullPath" -ErrorAction Stop;
            }
    
            # If the key is empty now, delete it
            if (($Key.SubKeyCount -eq 0) -and ($Key.ValueCount -eq 0)) {
                Write-Host "Removing empty Entry:                " $Name
                Remove-Item -Path $Key.PSPath -ErrorAction Stop
            }
        }
        Catch {
            Write-Host "ERROR:" $_.Exception.Message "- at ($MitigationItemName)"
        }
    }
    
    # Delete all ExploitGuard ProcessMitigations
    function Remove-All-ProcessMitigations {
        if (!(Test-IsAdmin)) {
            throw "ERROR: No Administrator-Privileges detected!"; return
        }
    
        Get-ChildItem -Path "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options" | ForEach-Object {
            $MitigationItem = $_;
            $MitigationItemName = $MitigationItem.PSChildName
    
            Try {
                Remove-ProcessMitigations $MitigationItem $MitigationItemName
    
                # "UseFilter" indicate full path filters may be present
                if ($MitigationItem.GetValue("UseFilter")) {
                    Get-ChildItem -Path $MitigationItem.PSPath | ForEach-Object {
                        $FullPathItem = $_
                        if ($FullPathItem.GetValue("FilterFullPath")) {
                            $Name = $MitigationItemName + "-" + $FullPathItem.GetValue("FilterFullPath")
                            Write-Host "Removing FullPathEntry:              " $Name
                            Remove-ProcessMitigations $FullPathItem $Name
                        }
    
                        # If there are no subkeys now, we can delete the "UseFilter" value
                        if ($MitigationItem.SubKeyCount -eq 0) {
                            Remove-ItemProperty -Path $MitigationItem.PSPath -Name "UseFilter" -ErrorAction Stop
                        }
                    }
                }
                if (($MitigationItem.SubKeyCount -eq 0) -and ($MitigationItem.ValueCount -eq 0)) {
                    Write-Host "Removing empty Entry:                " $MitigationItemName
                    Remove-Item -Path $MitigationItem.PSPath -ErrorAction Stop
                }
            }
            Catch {
                Write-Host "ERROR:" $_.Exception.Message "- at ($MitigationItemName)"
            }
        }
    }
    
    # Delete all ExploitGuard System-wide Mitigations
    function Remove-All-SystemMitigations {
    
        if (!(Test-IsAdmin)) {
            throw "ERROR: No Administrator-Privileges detected!"; return
        }
    
        $Kernel = Get-Item -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\kernel"
    
        Try {
            if ($Kernel.GetValue("MitigationOptions"))
                { Write-Host "Removing System MitigationOptions"
                    Remove-ItemProperty -Path $Kernel.PSPath -Name "MitigationOptions" -ErrorAction Stop;
                }
            if ($Kernel.GetValue("MitigationAuditOptions"))
                { Write-Host "Removing System MitigationAuditOptions"
                    Remove-ItemProperty -Path $Kernel.PSPath -Name "MitigationAuditOptions" -ErrorAction Stop;
                }
        } Catch {
            Write-Host "ERROR:" $_.Exception.Message "- System"
        }
    }
    
    Remove-All-ProcessMitigations
    Remove-All-SystemMitigations
    ```
2. Exploit Protection 構成のインポート、エクスポート、および展開の説明に従って、次の既定の軽減策を含む XML 構成ファイルを作成してインポートします。

    ```xml
     <?xml version="1.0" encoding="UTF-8"?>
     <root>
        <SystemConfig/>
        <AppConfig Executable="ExtExport.exe">
           <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
        <AppConfig Executable="ie4uinit.exe">
          <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
        <AppConfig Executable="ieinstal.exe">
       <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
        <AppConfig Executable="ielowutil.exe">
          <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
       <AppConfig Executable="ieUnatt.exe">
          <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
       <AppConfig Executable="iexplore.exe">
          <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
       <AppConfig Executable="mscorsvw.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
        <AppConfig Executable="msfeedssync.exe">
           <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
        <AppConfig Executable="mshta.exe">
           <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true"/>
        </AppConfig>
        <AppConfig Executable="ngen.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
        <AppConfig Executable="ngentask.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
        <AppConfig Executable="PresentationHost.exe">
           <DEP Enable="true" OverrideDEP="false" EmulateAtlThunks="false"/>
           <ASLR OverrideForceRelocateImages="false" ForceRelocateImages="false" Enable="true" OverrideBottomUp="false" HighEntropy="true" BottomUp="true"/>
           <SEHOP Enable="true" OverrideSEHOP="false" TelemetryOnly="false"/>
           <Heap OverrideHeap="false" TerminateOnError="true"/>
        </AppConfig>
        <AppConfig Executable="PrintDialog.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
        <AppConfig Executable="PrintIsolationHost.exe"/>
        <AppConfig Executable="runtimebroker.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
            <AppConfig Executable="splwow64.exe"/>
        <AppConfig Executable="spoolsv.exe"/>
        <AppConfig Executable="svchost.exe"/>
        <AppConfig Executable="SystemSettings.exe">
           <ExtensionPoints OverrideExtensionPoint="false" DisableExtensionPoints="true"/>
        </AppConfig>
    </root>
    ```

まだ行っていない場合は、[Windows セキュリティ ベースライン](https://learn.microsoft.com/ja-jp/windows/device-security/windows-security-baselines)をダウンロードして使用し、Exploit Protection のカスタマイズを完了することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-live-response"} -->
## Microsoft Defender for Endpoint のライブ応答に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-live-response
- Summary: Microsoft Defender for Endpointでライブ応答を使用するときに発生する可能性がある問題のトラブルシューティング。

このページでは、ライブ応答の問題をトラブルシューティングするための詳細な手順について説明します。

### ライブ応答セッション中にファイルにアクセスできない

ライブ応答セッション中にアクションを実行しようとすると、ファイルにアクセスできないことを示すエラー メッセージが表示される場合は、次の手順を実行して問題に対処します。

1. 次のスクリプト コード スニペットをコピーし、PS1 ファイルとして保存します。

    ```powershell
    $copied_file_path=$args[0]
    $action=Copy-Item $copied_file_path -Destination $env:TEMP -PassThru -ErrorAction silentlyContinue
    
    if ($action){
         Write-Host "You copied the file specified in $copied_file_path to $env:TEMP Successfully"
    }
    
    else{
        Write-Output "Error occurred while trying to copy a file, details:"
        Write-Output  $error[0].exception.message
    
    }
    ```
2. スクリプトをライブ応答ライブラリに追加します。
3. コピーするファイルのファイル パスという 1 つのパラメーターでスクリプトを実行します。
4. TEMP フォルダーに移動します。
5. コピーしたファイルに対して実行するアクションを実行します。

### ライブ応答セッションが遅い、または初期接続中の遅延

ライブ応答では、Windows の WNS サービスへの Defender for Endpoint センサーの登録が使用されます。 ライブ応答に接続の問題がある場合は、次の詳細を確認します。

1. WpnService (Windows プッシュ通知システム サービス) は無効になっていません。
2. グループ ポリシーまたは MDM 設定を使用して、WNS クラウドとの WpnService 接続が無効になっていません。 ["ネットワーク使用状況の通知をオフにする" は](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-notifications) 、 `1`に設定しないでください。

WpnService サービスの動作と要件を完全に理解するには、次の記事を参照してください。

- [Windows プッシュ通知サービス (WNS) の概要](https://learn.microsoft.com/ja-jp/windows/apps/develop/notifications/push-notifications/wns-overview)
- [WNSトラフィックをサポートするエンタープライズファイアウォール構成](https://learn.microsoft.com/ja-jp/windows/apps/develop/notifications/push-notifications/firewall-allowlist-config)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-mdatp"} -->
## Microsoft Defender for Endpoint サービスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-mdatp
- Summary: サービスにアクセスしようとしたときのサーバー エラーなどの既知の問題に対する解決策と回避策を見つけます。

このセクションでは、Microsoft Defender for Endpoint サービスを使用するときに発生する可能性がある問題に対処します。

### サーバー エラー - 無効な資格情報が原因でアクセスが拒否される

サービスにアクセスしようとしたときにサーバー エラーが発生した場合は、ブラウザーの Cookie 設定を変更する必要があります。 Cookie を許可するようにブラウザーを構成します。

### ポータルに存在しない要素またはデータ

Defender ポータルで一部の要素またはデータが見つからない場合は、プロキシ設定によってブロックされている可能性があります。

プロキシ許可リストに `*.security.microsoft.com` が含まれていることを確認します。

注:

次のエンドポイントを追加するときは、HTTPS プロトコルを使用する必要があります。

### Microsoft Defender for Endpoint サービスでは、イベント ビューアーにイベント ログまたはエラー ログが表示されます

Microsoft Defender for Endpoint サービスによって報告されるイベント ID の一覧については、「[イベント ビューアーを使用してイベントとエラーを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)する」を参照してください。 この記事には、イベント エラーのトラブルシューティング手順も含まれています。

### 再起動後にサービスMicrosoft Defender for Endpoint開始に失敗し、エラー 577 が表示される

デバイスのオンボードが正常に完了したが、再起動後にMicrosoft Defender for Endpointが開始せず、エラー 577 が表示される場合は、Windows Defender がポリシーによって無効になっていないことをチェックします。

詳細については、「[Microsoft Defenderウイルス対策がポリシーによって無効になっていないことを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)する」を参照してください。

### 地域形式に関する既知の問題

#### 日付と時刻の形式

時刻と日付の形式に関する既知の問題がいくつかあります。

次の日付形式がサポートされています。

- MM/dd/yyyy
- dd/MM/yyyy

現在、次の日付と時刻の形式はサポートされていません。

- 日付形式 yyyy/MM/dd
- 日付形式 dd/MM/yy
- yy の日付形式。 yyyy のみが表示されます。
- 時間形式 HH:mm:ss はサポートされていません (午前/午後 12 時形式はサポートされていません)。 24 時間形式のみがサポートされています。

#### コンマを使用して 1000 を示す

数字の区切り記号としてのコンマの使用のサポートはサポートされていません。 数値が 1000 を示すコンマで区切られたリージョンでは、区切り記号としてドットのみが使用されます。 たとえば、15,5 K は 15.5 K と表示されます。

### Microsoft Defender for Endpointテナントがヨーロッパで自動的に作成されました

Microsoft Defender for Cloud を使用してサーバーを監視すると、Microsoft Defender for Endpoint テナントが自動的に作成されます。 Microsoft Defender for Endpoint データは既定でヨーロッパに格納されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-mdav-scan-issues"} -->
## Microsoft Defenderウイルス対策スキャンの問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-mdav-scan-issues
- Summary: スキャンが完了しない、デバイスのパフォーマンスに影響するスキャンなど、ウイルス対策スキャンの問題のトラブルシューティングを行います。

スキャンが完了していない、スキャンが原因でデバイスでパフォーマンスの問題が発生しているなど、Microsoft Defenderウイルス対策スキャンに関する問題が発生している場合は、スキャン プロセスのトラブルシューティングが必要になる場合があります。 この記事では、Microsoft Defenderウイルス対策スキャンに関する問題に対処するための情報を特定する方法について説明します。 スキャンの起動方法、スキャンに適用されるポリシー、スキャンが終了した理由、スキャンのパフォーマンスに影響を与える内容について説明します。

注:

ウイルス対策スキャンの種類の違いについては、「 [クイック スキャン、フル スキャン、およびカスタム スキャンの比較](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)」を参照してください。

### スキャンの起動方法

スキャンが起動される理由を理解することは、スキャンに適用される設定と調整できる内容を特定するのに役立ちます。 Microsoft Defender for Endpointでは、ウイルス対策スキャンはいくつかの方法で起動できます。 次の表は、これらのオプションをまとめたものです。

| メソッド | 説明 |
| --- | --- |
| スケジュール | ポリシーテーブルに従ってポリシーによって定義される |
| 更新後のスキャン | ポリシーで定義 (Intuneの設定カタログ) |
| キャッチ アップ スキャン | スケジュールされたスキャンが 2 回実行されなかったときに起動されます |
| 手動で起動 | スキャンは、次のいずれかの方法を使用して手動で起動されます。 <br>- [MpCmdRun コマンド ライン ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus): `MpCmdRun.exe -Scan -ScanType <value>`<br>- Microsoft Defender ポータルで[デバイスで応答アクションを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#run-microsoft-defender-antivirus-scan-on-devices)する。<br>- デバイスでWindows セキュリティ アプリまたはMicrosoft Defender アプリを使用する |

### Microsoft Defender ウイルス対策での CPU パフォーマンスとスキャン調整

Microsoft Defenderウイルス対策には、スキャン中の CPU 使用率を管理するための構成可能な設定がいくつか含まれています。 これらの設定は、Defender がシステム リソースを積極的に使用する方法を制御することで、システムのパフォーマンスとセキュリティのバランスを取るのに役立ちます。 グループ ポリシーを使用する場合、これらの設定は `Computer Configuration > Administrative Templates > Windows Components > Microsoft Defender Antivirus > Scan` にあります。 コンピューターでこれらの設定の現在の値をチェックするには、`Get-MpPreference` PowerShell コマンドを使用します。

注意すべき重要な設定を次の表に示します。

| 設定 | 詳細 |
| --- | --- |
| `ScanOnlyIfIdle` | **説明**: 有効にすると、Microsoft Defenderウイルス対策は、システムがアイドル状態のときにのみスキャンを実行します。**目的**: これにより、システムが使用されないまでスキャンを延期することで、アクティブな使用中のパフォーマンスへの影響を最小限に抑えることができます。**一般的なユース ケース**: ユーザー エクスペリエンスが優先され、セキュリティを損なうことなくスキャンが遅延する可能性がある環境に最適です。**ポリシー名**:**グループ ポリシー**: 使用できません。  - **Intune**:`./Device/Vendor/MSFT/Defender/Configuration/ScanOnlyIfIdleEnabled`**既定値**: True (有効) |
| `DisableCpuThrottleOnIdleScans` | **説明**: `true`に設定すると、アイドル時間スキャン中の CPU 調整が無効になります。**目的**: システムがアイドル状態の場合に、Defender がより多くの CPU リソースを使用できるようになり、スキャンが迅速に完了する可能性があります。**他の設定との対話**: `ScanOnlyIfIdle`で動作します。 両方が有効になっている場合、スキャンはアイドル状態のときにのみ実行され、スロットルされません。**ポリシー名**: - **グループ ポリシー**: 使用できません。 - **Intune**:`./Device/Vendor/MSFT/Defender/Configuration/DisableCpuThrottleOnIdleScans`**既定値**: True (有効) |
| `AvgCPULoadFactor` | **説明**: スキャン中にウイルス対策Microsoft Defender超過してはならない平均 CPU 負荷 (パーセンテージ) を指定します。 この設定は、リアルタイム保護スキャンには適用されません。**目的**: Defender の CPU 使用率を制限することで、システム全体の応答性を維持するのに役立ちます。**例**: `50` の値は、スキャン中Microsoft Defenderウイルス対策が CPU 使用率を 50% 未満に抑えようとすることを意味します。**他の設定との相互作用**: この設定は `DisableCpuThrottleOnIdleScans` と `ThrottleForScheduledScanOnly` の影響を受けます。これらの設定により、スロットリングが適用されるタイミングが上書きまたは制限される場合があります。**ポリシー名**:  - **グループ ポリシー**:`Specify the maximum percentage of CPU utilization during a scan` - **Intune**:`./Device/Vendor/MSFT/Policy/Config/Defender/AvgCPULoadFactor` |
| `ThrottleForScheduledScanOnly` | **説明**: 有効にすると、CPU 調整は手動スキャンではなく、スケジュールされたスキャンにのみ適用されます。**目的**: スケジュールされたスキャンの侵入を減らし、必要に応じて手動スキャンを全速力で実行できるようにします。**他の設定との対話**: `AvgCPULoadFactor`で使用する場合、調整制限はスケジュールされたスキャンにのみ適用されます。 手動スキャンでは CPU 負荷率が無視され、より多くのリソースが使用される場合があります。**ポリシー名**: - **グループ ポリシー**:`Cpu throttling type` - **Intune**:`./Device/Vendor/MSFT/Policy/Config/Defender/ThrottleForScheduledScanOnly`**既定値**: True (有効) |
| `EnableLowCpuPriority` | **説明**: このポリシー設定を使用すると、スケジュールされたスキャンの CPU 優先度を低く設定できます。**目的**: 他のプロセスが Microsoft Defender Antivirus のスキャン タスクよりも優先されるようにすることで、スキャンがシステム パフォーマンスに与える影響を軽減するのに役立ちます。**その他の設定との連携**: `AvgCPULoadFactor` および `ThrottleForScheduledScanOnly` を補完し、Microsoft Defender Antivirus の CPU 使用の優先度をさらに下げます。 これは、スキャン中の応答性の維持が重要な環境で特に便利です。**ポリシー名**:  - **グループ ポリシー**:`Configure low CPU priority for scheduled scans` - **Intune**:`./Device/Vendor/MSFT/Policy/Config/Defender/EnableLowCPUPriority`**既定値**: False (無効) |

### スキャンに影響を与えるポリシー

スキャンに適用されるポリシーを理解すると、スキャンの動作と、スキャンの課題を修復するために調整できる内容を理解できます。

次の表は、Windows デバイスのMicrosoft Intuneのウイルス対策設定をまとめたものです。

| グループ | 設定 | 説明 |
| --- | --- | --- |
| スキャン | マップされたネットワーク ドライブでフル スキャンを許可する | このポリシー設定を使用すると、マップされたネットワーク ドライブのスキャンを構成できます。 この設定を構成すると、フル スキャンのパフォーマンスが低下する可能性があることに注意してください。 |
| スキャン | リムーバブル ドライブのスキャンのフル スキャンを許可する | このポリシー設定を使用すると、フル スキャンを実行するときに、USB フラッシュ ドライブなどのリムーバブル ドライブの内容で悪意のあるソフトウェアと不要なソフトウェアをスキャンするかどうかを管理できます。 |
| スキャン | ネットワークFilesのスキャンを許可する | このポリシー設定を使用すると、ネットワーク経由でアクセスされるファイルのスケジュールされたスキャンとオンデマンド (手動で開始) スキャンを構成できます。 この設定を有効にすることをお勧めします。 |
| スキャン | 平均 CPU 負荷率 | このポリシー設定を使用すると、スキャン中に許可される最大 CPU 使用率を構成できます。 この設定の有効な値は、5 から 100 の整数で表されるパーセンテージです。 値 0 は、CPU 使用率の調整を行う必要がないことを示します。 既定値は 50 です。 |
| スキャン | アーカイブスキャンを許可する | このポリシー設定を使用すると、.ZIP ファイルや .CAB ファイルなどのアーカイブ ファイル内の悪意のあるソフトウェアと不要なソフトウェアのスキャンを構成できます。 この設定を構成すると、スキャンのパフォーマンスが低下する可能性があることに注意してください。 |
| スキャン | 最大深度をアーカイブする |  |
| スキャン | アーカイブ最大サイズ |  |
| スキャン | スキャンを実行する前に署名を確認する | このポリシー設定を使用すると、スキャンを実行する前に、新しいウイルスとスパイウェアのセキュリティ インテリジェンスのチェックが発生するかどうかを管理できます。 スケジュールされたスキャンに適用されますが、ユーザー インターフェイスから手動で開始されたスキャンや [コマンド プロンプト](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)からスキャンした場合、 `MpCmdrun.exe -Scan [Options]`には影響しません。 |
| スキャン | キャッチアップ フル スキャンを無効にする | このポリシー設定は、予定されていた定期フル スキャンが実行されなかった場合に、その後キャッチアップ スキャンを実行するかどうかを制御します。 設定名が *Disable* で始まるため、**有効** にするとキャッチアップ フル スキャンは無効になり、**無効** にすると有効になります。 この設定を無効にして、デバイスが連続して2回のスケジュールされたフルスキャンを逃した場合、次に誰かがサインインした際にキャッチアップスキャンが始まります。 キャッチアップスキャンには設定されたスケジュールスキャンが必要です。 この設定を設定していない場合、クライアントのデフォルトが適用され、キャッチアップのフルスキャンは無効になります。 |
| スキャン | 低 CPU 優先度を有効にする | このポリシー設定を使用すると、スケジュールされたスキャンの CPU 優先度を低く設定できます。 - この設定を有効にすると、スケジュールされたスキャン中に低い CPU 優先度が使用されます。 - この設定を無効にした場合、または構成しなかった場合、スケジュールされたスキャンの CPU 優先度は変更されません。 |
| 全般 | 除外された拡張機能 |  |
| 全般 | 対象外のパス |  |
| 全般 | 除外されたプロセス |  |
| スキャン スケジュール | スキャン パラメーター | このポリシー設定を使用すると、スケジュールされたスキャン中に使用するスキャンの種類を指定できます。 スキャンの種類のオプションは次のとおりです。 - 1 = クイック スキャン (既定値) - 2 = フル スキャン この設定を有効にすると、スキャンの種類が指定した値に設定されます。 この設定を無効にするか、構成しない場合は、既定のスキャンの種類が使用されます。 |
| スキャン スケジュール | クイック スキャン時間をスケジュールする | このポリシー設定を使用すると、毎日のクイック スキャンを実行する時刻を指定できます。 時刻の値は、午前 0 時 (00:00) を過ぎた分数として表されます。 たとえば、120 (0x78) は午前 2 時 00 分と同じです。 既定では、この設定は無効に設定されています。 スケジュールは、スキャンが実行されているコンピューターのローカル時刻に基づいています。 この設定を有効にすると、指定した時刻に毎日のクイック スキャンが実行されます。 この設定を無効にするか、構成しない場合、この構成によって制御される毎日のクイック スキャンは実行されません。 |
| スキャン スケジュール | スキャン日のスケジュール | このポリシー設定では、スケジュールされたスキャンを実行する曜日を指定できます。 スキャンは、毎日実行するように、またはまったく実行されないように構成することもできます。 この設定は、次の序数の値で構成できます。 - (0x0) 毎日 - (0x1) 日曜日 - (0x2) 月曜日 - (0x3) 火曜日 - (0x4) 水曜日 - (0x5) 木曜日 - (0x6) 金曜日 - (0x7) 土曜日 - (0x8) なし (*既定値*) この設定を有効にすると、指定した頻度でスケジュールされたスキャンが実行されます。 この設定を無効にするか、構成しなかった場合、スケジュールされたスキャンは既定の頻度で実行されます。 |
| スキャン スケジュール | スキャン時間をスケジュールする | このポリシー設定では、スケジュールされたスキャンを実行する時刻を指定できます。 時刻の値は、午前 0 時 (00:00) を過ぎた分数として表されます。 たとえば、120 (0x78) は午前 2 時 00 分と同じです。 既定では、この設定は午前 2:00 の時刻値に設定されます。 スケジュールは、スキャンが実行されているコンピューターのローカル時刻に基づいています。 この設定を有効にすると、指定した時刻にスケジュールされたスキャンが実行されます。 この設定を無効にするか、構成しない場合、スケジュールされたスキャンは既定の時刻に実行されます。 |
| スキャン スケジュール | タスク時間のスケジュールをランダム化する | スケジュールされたスキャンのランダム化期間を拡大または縮小します。 設定 `SchedulerRandomizationTime`を使用して、1 から 23 時間のランダム化ウィンドウを指定します。 |
| スキャン スケジュール | スケジューラのランダム化時間 |  |
| スキャン スケジュール | セキュリティ インテリジェンスの更新後にスキャンを有効にする | セキュリティ インテリジェンスの更新後にスキャンを有効にします。 この設定は、[設定カタログ] でのみ使用できます。 |

Intune ポリシーと [Defender for Endpoint Security Settings Management](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration) では、次の 2 つのスキャン スケジュールを構成できます。

- **毎日のクイック スキャン**: 毎日のクイック スキャンの実行時間を構成できます。 無効にするか未構成のままにすると、毎日のクイック スキャンは無効になります。

    設定：`Schedule Quick Scan Time`
- **スケジュールされたスキャン**: スケジュールされたスキャンを実行するときに、スキャンの種類と実行タイミングを選択できます。

    設定: `Scan Parameter`、 `Schedule Scan Day`、および `Schedule Scan Time`

グループ ポリシーを使用してデバイスを管理する場合は、「[グループ ポリシーを使用してMicrosoft Defenderウイルス対策を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus#group-policy-settings-and-resources)する」を参照してください。

ウイルス対策設定のトラブルシューティングの詳細については、「Microsoft Defender[ウイルス対策設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings)」を参照してください。

Microsoft Defenderウイルス対策がパッシブ モードの場合のスキャン動作の詳細については、「Microsoft Defender[ウイルス対策と他のセキュリティ製品との互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#notes-about-protection-states)」を参照してください。

### スキャンに関してよく寄せられる質問

- **質問**: クイック スキャンは月曜日にスケジュールされていますが、毎日行われます。 理由を教えてください。

    **回答**: スケジュールされたスキャンを唯一のスキャンにする場合は、 `ScheduleQuickScanTime` を `0`に設定します。
- **質問**: `DisableCatchupQuickScan` が `0` に設定されていても、キャッチアップ スキャンがマシンで実行されないのはなぜですか?

    **回答**: デバイスがバッテリで実行されている場合、キャッチアップ スキャンは実行されません。
- **質問**: スケジュールしたにもかかわらず、毎日のクイック スキャンがマシンで実行されないのはなぜですか?

    **回答**: マシンで毎日のクイック スキャンが構成されているかどうかを確認します。 `ScanParameters`が`2`に設定されている場合、既定のスケジュールされたスキャンの種類は`Full Scan`。 `ScheduledQuickScanTime`が`0`に設定されている場合、毎日のクイック スキャンは設定されません。
- **質問**: メモリの問題 (メモリ消費/制約超過) が原因でフル スキャンが失敗するのはなぜですか?

    **回答**: マシンに多数の cab/zip ファイルがある可能性があります。 サイズの大きいフォルダーを使用し、未使用のファイルをクリーンアップまたは削除するか、特定のケース ( `C:\Windows`下のファイルなど) の除外を実装することをお勧めします。 [Configuration Managerの推奨されるウイルス対策の除外に関するページを](https://learn.microsoft.com/ja-jp/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions)参照してください。

### スキャンの状態を確認する方法

スキャンが取り消されたか正常に完了したかどうかを確認すると、スキャンに失敗したデバイスをターゲットにできます。 何が起こったかを調べるには、Windows のイベント ビューアー、レポート、高度なハンティング、Microsoft Defender ポータルの [デバイス] ページ、または API を使用できます。

#### イベント ビューアー

次のイベント ID は、デバイスでのスキャン操作に関連しています。

- イベント ID 1000 - マルウェア対策スキャンが開始されました。
- イベント ID 1001 - マルウェア対策スキャンが完了しました。
- イベント ID 1002 - マルウェア対策スキャンが完了する前に停止しました。

詳細については、「[ウイルス対策イベント ID とエラー コードMicrosoft Defender」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)してください。

イベント ビューアーは、アプリケーションまたは PowerShell によってマシン上でアクセスできます。 詳細については、「イベント ビューアーのログを確認する(この記事)」を参照してください。

#### Microsoft Defender ポータルのレポート

現在のスキャン状態を含むレポートを使用できます。 ビューを展開し、詳細をエクスポートできます。 詳細については、「 [デバイス正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health)」を参照してください。

#### 高度なハンティング

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)でスキャンの完了とキャンセルに関する情報を見つけることもできます。 高度なハンティングの詳細については、次の記事を参照してください。

- [Microsoft Defenderで高度なハンティングを使用して脅威を積極的に探す](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)
- [Microsoft Defender XDRで狩りをするガイド付きモードと高度なモードを選択する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-modes)
- [高度な捜索のクエリ言語について学習する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language)

#### Microsoft Defender ポータルの [デバイス] ページ

Microsoft Defender ポータルでは、デバイス ページでスキャンに関する情報を表示できます。 詳細については、次の記事を参照してください。

- [Microsoft Defender for Endpointのデバイス正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)
- [デバイス一覧](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)

#### API

スキャン状態に関するデータは、次のように、エクスポート正常性レポート API を使用してエクスポートできます。

```console
"quickScanResult": "Completed",
"quickScanError": "",
"quickScanTime": "2202-08-02T18:40:15.882Z",
"fullScanResult": "",
"fullScanError": "",
"fullScanTime": null,
```

詳細については、「 [デバイス ウイルス対策の正常性レポートをエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-export-antivirus-health-report-api)」を参照してください。

### スキャンがキャンセルまたは終了する理由

スキャンが取り消された理由を特定すると、スキャンを正常に完了するために確認する必要がある内容を特定できます。 次の表に、スキャンが完了しなかった理由を示します。

| 理由 | 詳細 |
| --- | --- |
| デバイスが再起動する | デバイスの再起動の詳細は、デバイスのイベント ビューアーを使用して確認できます。 <br>- イベント ログ: システム<br>- イベント ID: 6005、6006、6007、6008 |
| スキャンがタイムアウトします | スケジュールされたスキャンでは `MpCmdRun`が使用されますが、 `MpCmdRun` を使用してオンデマンド スキャンを実行する場合、タイマーは引き続き適用されます。 Windows セキュリティ アプリ (ローカル) とMicrosoft Defender ポータルによって起動されたウイルス対策スキャンでは、`MpCmdRun`は使用されません。 各メソッドは、 `mpclient`を使用して直接スキャンを開始します。 <br>,li&gt;Microsoft Defender ポータルまたは Windows セキュリティ アプリで開始されたスキャン（クイックまたはフル）: 時間制限なし- スケジュールされたフル スキャンまたは [MpCmd 完全スキャンの実行](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus): 7 日間の制限<br>- スケジュールされたクイック スキャンまたは [MpCmd クイック スキャンの実行](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus): 1 日の制限 |
| デバイスはバッテリーで動作しています | スケジュールされたフル スキャン中にデバイスが取り外され、バッテリで実行されている場合、スケジュールされたスキャンはイベント 1002 で停止し、完了前にスキャンが停止したことを示します。 Microsoft Defenderウイルス対策は、次にスケジュールされた時刻にフル スキャンを実行します。 詳細については、「 [ウイルス対策スキャンのスケジュール: 留意すべき重要なポイント](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#important-points-to-keep-in-mind)」を参照してください。 |
| その他の電源関連イベント | 次のイベント ID (Kernel-Power から) は、デバイスの電源状態の変更を示しています。これは、スキャンの仕上げにタイムリーに影響を与える可能性があります。 - 107: システムがスリープ状態から再開しました。- 42: システムがスリープ状態に入ります。 スリープの理由: スリープから休止状態へ移行 - スタンバイ時のバッテリー許容量を超過しました- 507: システムがモダン スタンバイを終了しています。 理由: スリープ、休止状態、またはシャットダウン。- 506: システムがモダン スタンバイに入ります。 理由: Lid。- 105: 電源の変更。 |

### デバイスでパフォーマンス アナライザーを使用する

この記事のガイダンスに従った後で、デバイスの構成ミスの問題を特定していない場合は、 `New-MpPerformanceRecording` コマンドを使用して、デバイス上の問題を特定するためのトレースを生成できます。 このパフォーマンス アナライザーは、次の情報を提供します。

- スキャン時間に影響を与える上位パス
- スキャン時間に影響を与える上位のファイル
- スキャン時間に影響を与える上位のプロセス
- スキャン時間に影響を与える上位のファイル拡張子
- 次のような組み合わせ:
    - 拡張子あたりの上位ファイル数
    - 拡張機能ごとの上位パス
    - パスあたりの上位プロセス - ファイルごとの上位スキャン
- プロセスごとのファイルあたりの上位スキャン数

詳細については、「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。

このプロセスの結果の 1 つは、パフォーマンスを向上させるためにウイルス対策スキャンから除外するファイルまたはパスを特定することです。 次の記事を必ず確認してください。

- [除外の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)
- [コンテキスト ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions)

### イベント ログの確認

ローカル イベント ログは、イベント ビューアー アプリケーションを使用するか、PowerShell を使用して確認できます。

#### イベント ビューアーのログを確認する

Windows デバイスでは、Microsoft Defender ウイルス対策のログは **アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**Windows**&gt;**Windows Defender**&gt;**Operational** にあります。

次のスクリーンショットは、イベント ビューアーのスキャン ログを示しています。

[Image: Windows イベント ビューアーのウイルス対策スキャン ログを示すスクリーンショット。]

イベント ビューアーのイベント 1000 の例を次に示します。

[Image: Windows デバイス上のイベント ビューアーのイベント 1000 を示すスクリーンショット。]

#### PowerShell を使用してイベントを確認する

この情報には、 [Get-WinEvent](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-7.4&preserve-view=true) コマンドレットを使用して PowerShell を使用してアクセスすることもできます。

たとえば、すべてのイベントを取得するには、次のコマンドを使用します。

```powershell
Get-WinEvent -LogName 'Microsoft-Windows-Windows Defender/Operational'
```

スキャン イベントを表示するには、次のコマンドを使用します。

```powershell
Get-WinEvent -LogName 'Microsoft-Windows-Windows Defender/Operational' | where id -eq '1000'
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策イベントの ID とエラー コード - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus
- Summary: Microsoft Defenderウイルス対策イベント ID とエラーの原因と解決策を確認します。

Microsoft Defenderウイルス対策で問題が発生した場合は、この記事の以下のセクションを検索して、一致する問題と潜在的な解決策を見つけることができます。

**適用対象:**

- [Microsoft Defender for Endpoint プラン 1](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- Microsoft Defender ウイルス対策

### Microsoft Defenderウイルス対策イベントを表示操作方法

イベントは、イベント ビューアーの**アプリケーションおよびサービス ログ**で &gt;**Operational** **で使用**できます。

1. Windows ロゴ キー + R キーを押し」と入力し、[`eventvwr.msc`選択して、イベント ビューアーを開きます。
2. **[アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**Windows**&gt;**Windows Defender**&gt;**Operational**] に移動します。
3. 一覧でイベントを見つけます。 **検索** と \*\*フィルターは、[ **操作** ] ウィンドウで使用できます。
4. 一覧からイベントを選択します。 詳細ウィンドウには、[ **全般** ] タブと [ **詳細** ] タブが表示されます。

### イベント ID 1000

シンボリック名: `MALWAREPROTECTION_SCAN_STARTED`

メッセージ: マルウェア対策スキャンが開始されました。

説明:

- スキャン ID: 関連するスキャンの ID 番号。
- スキャンの種類: スキャンの種類。 例: ウイルス対策、スパイウェア対策、またはマルウェア対策
- スキャン パラメーター: スキャン パラメーター。 例: フル スキャン、クイック スキャン、または顧客スキャン
- リソースのスキャン: スキャンされたリソース (ファイル/ディレクトリ/BHO など)。
- ユーザー: Domain\User

### イベント ID 1001

シンボリック名: `MALWAREPROTECTION_SCAN_COMPLETED`

メッセージ: マルウェア対策スキャンが完了しました。

説明:

- スキャン ID: 関連するスキャンの ID 番号。
- スキャンの種類: スキャンの種類。 例: ウイルス対策、スパイウェア対策、またはマルウェア対策
- スキャン パラメーター: スキャン パラメーター。 例: フル スキャン、クイック スキャン、または顧客スキャン
- ユーザー: Domain\User
- スキャン時間: スキャンの期間。

### イベント ID 1002

シンボリック名: `MALWAREPROTECTION_SCAN_CANCELLED`

メッセージ: マルウェア対策スキャンが完了する前に停止しました。

説明:

- スキャン ID: 関連するスキャンの ID 番号。
- スキャンの種類: スキャンの種類。 例: ウイルス対策、スパイウェア対策、またはマルウェア対策
- スキャン パラメーター: スキャン パラメーター。 例: フル スキャン、クイック スキャン、または顧客スキャン
- ユーザー: Domain\User
- スキャン時間: スキャンの期間。

### イベント ID 1006

シンボリック名: `MALWAREPROTECTION_MALWARE_DETECTED`

メッセージ: マルウェア対策エンジンがマルウェアやその他の望ましくない可能性のあるソフトウェアを検出しました。

説明: 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。 例: 脅威またはマルウェアの種類。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;これにより、悪意のある Web ページコントロールから保護されます。
    - 早期起動マルウェア対策 (ELAM)。 このソースには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 Uac。
- 状態: 状態
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1007

シンボリック名: `MALWAREPROTECTION_MALWARE_ACTION_TAKEN`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアからシステムを保護するためのアクションを実行しました。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアからこのマシンを保護するためのアクションを実行しました。 詳細については、次の詳細を参照してください。

- ユーザー: Domain\User
- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- アクション: アクション。 例:

    - クリーン: リソースがクリーンアップされました。
    - 検疫: リソースが検疫されました。
    - 削除: リソースが削除されました。
    - 許可: リソースの実行/存在が許可されました。
    - ユーザー定義: 通常、ユーザーによって指定されたアクションの一覧から取得されるユーザー定義アクション。
    - No action: アクションなし
    - ブロック: リソースの実行がブロックされました。
- 状態: 状態
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1008

シンボリック名: `MALWAREPROTECTION_MALWARE_ACTION_FAILED`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアからシステムを保護するためのアクションを実行しようとしましたが、アクションは失敗しました。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアに対してアクションを実行するときにエラーが発生しました。 詳細については、次の詳細を参照してください。

- ユーザー: Domain\User
- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- アクション: アクション。 例:

    - クリーン: リソースがクリーンアップされました。
    - 検疫: リソースが検疫されました。
    - 削除: リソースが削除されました。
    - 許可: リソースの実行/存在が許可されました。
    - ユーザー定義: 通常、ユーザーによって指定されたアクションの一覧から取得されるユーザー定義アクション。
    - No action: アクションなし
    - ブロック: リソースの実行がブロックされました。
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 状態: 状態
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1009

シンボリック名: `MALWAREPROTECTION_QUARANTINE_RESTORE`

メッセージ: マルウェア対策プラットフォームが検疫からアイテムを復元しました。

説明: ウイルス対策Microsoft Defender検疫からアイテムを復元しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- ユーザー: Domain\User
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1010

シンボリック名: `MALWAREPROTECTION_QUARANTINE_RESTORE_FAILED`

メッセージ: マルウェア対策プラットフォームが検疫からアイテムを復元できませんでした。

説明: Microsoft Defenderウイルス対策で、検疫からアイテムを復元しようとしてエラーが発生しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- ユーザー: Domain\User
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1011

シンボリック名: `MALWAREPROTECTION_QUARANTINE_DELETE`

メッセージ: マルウェア対策プラットフォームは、検疫からアイテムを削除しました。

説明: Microsoft Defenderウイルス対策によって検疫からアイテムが削除されました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- ユーザー: Domain\User
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1012

シンボリック名: `MALWAREPROTECTION_QUARANTINE_DELETE_FAILED`

メッセージ: マルウェア対策プラットフォームで検疫からアイテムを削除できませんでした。

説明: Microsoft Defenderウイルス対策で、検疫からアイテムを削除しようとしてエラーが発生しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- ユーザー: Domain\User
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

### イベント ID 1013

シンボリック名: `MALWAREPROTECTION_MALWARE_HISTORY_DELETE`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアの履歴を削除しました。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアの履歴を削除しました。

- 時間: イベントが発生した時刻 (履歴が消去されたときなど)。 このパラメーターは脅威イベントでは使用されないため、修復時間か感染時間かに関する混乱はありません。 このようなイベントでは、具体的にはアクション時間または検出時間として呼び出します。
- ユーザー: Domain\User

### イベント ID 1014

シンボリック名: `MALWAREPROTECTION_MALWARE_HISTORY_DELETE_FAILED`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアの履歴を削除できませんでした。

説明: Microsoft Defenderウイルス対策で、マルウェアやその他の望ましくない可能性のあるソフトウェアの履歴を削除しようとしてエラーが発生しました。

- 時間: イベントが発生した時刻 (履歴が消去されたときなど)。 このパラメーターは脅威イベントでは使用されないため、修復時間か感染時間かに関する混乱はありません。 このようなイベントでは、具体的にはアクション時間または検出時間として呼び出します。
- ユーザー: Domain\User
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

### イベント ID 1015

シンボリック名: `MALWAREPROTECTION_BEHAVIOR_DETECTED`

メッセージ: マルウェア対策プラットフォームで疑わしい動作が検出されました。

説明: Microsoft Defenderウイルス対策によって疑わしい動作が検出されました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;このソースは、悪意のある Web ページコントロールから保護します。
    - 早期起動マルウェア対策 (ELAM)。 このソースには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 UAC
- 状態: 状態
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- 署名 ID: 重大度に一致する列挙体。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン
- 再現性ラベル:
- ターゲット ファイル名: ファイル名 ファイルの名前。

### イベント ID 1116

シンボリック名: `MALWAREPROTECTION_STATE_MALWARE_DETECTED`

メッセージ: マルウェア対策プラットフォームは、マルウェアまたはその他の望ましくない可能性のあるソフトウェアを検出しました。

説明: ウイルス対策によって検出されたマルウェアまたはその他の望ましくない可能性のあるソフトウェアをMicrosoft Defenderします。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;これにより、悪意のある Web ページコントロールから保護されます。
    - 早期起動マルウェア対策 (ELAM)。 これには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 UAC
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策は、この脅威に対して一時停止し、ルーティン アクションを実行できます。 脅威を手動で削除する場合は、Microsoft Defenderウイルス対策インターフェイスで [**コンピューターのクリーンアップ**] を選択します。

### イベント ID 1117

シンボリック名: `MALWAREPROTECTION_STATE_MALWARE_ACTION_TAKEN`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアからシステムを保護するためのアクションを実行しました。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアからこのマシンを保護するためのアクションを実行しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;このソースは、悪意のある Web ページコントロールから保護します。
    - 早期起動マルウェア対策 (ELAM)。 これには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 UAC
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- アクション: アクション。 例:

    - クリーン: リソースがクリーンアップされました。
    - 検疫: リソースが検疫されました。
    - 削除: リソースが削除されました。
    - 許可: リソースの実行/存在が許可されました。
    - ユーザー定義: 通常、ユーザーによって指定されたアクションの一覧から取得されるユーザー定義アクション。
    - No action: アクションなし
    - ブロック: リソースの実行がブロックされました。

警告

**修復されていない脅威アクション:** **[許可]**、[**いいえ] アクション**、および **[なし]** アクションは、検出された脅威を修復しません。 **[許可] は** 継続的な検出イベントを抑制し、 **None は** アラートと保護履歴エントリを生成し続けます。 これらのアクションは、改ざん防止が有効になっている場合は構成できません。 これらの設定は、自動修復が運用に適していない特殊な環境 (産業用制御システムや重要なインフラストラクチャなど) でのみ使用します。検出された脅威に対応するための他の手順が存在し、セキュリティ制御の補正が展開されます。 他のすべての環境で標準の修復アクション (クリーン、検疫、または削除) を使用します。

`ThreatSeverityDefaultAction`が **[なし]** に設定され、脅威が検出されると、ウイルス対策Microsoft Defender検出テレメトリの 1116 イベントが生成されます。 **許可**アクションを含む次の 1117 イベントは、構成されたセキュリティ設定に基づいて脅威が検出されたが修復されなかったことを示します。

- アクションの状態: その他のアクションの説明
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

注: ウイルス対策、悪意のあるソフトウェア削除ツール、またはSystem Center Endpoint Protection Microsoft Defenderマルウェアが検出されると、マルウェアによって変更された可能性がある次のシステム設定とサービスが復元されます。

```
- Default Internet Explorer or Microsoft Edge setting

- User Access Control settings

- Chrome settings

- Boot Control Data

- Regedit and Task Manager registry settings

- Windows Update, Background Intelligent Transfer Service, and Remote Procedure Call service

- Windows Operating System files
```

上記のコンテキストは、次のクライアントとサーバーのバージョンに適用されます:

```
- Operating system: Client Operating System

  Operating system version: Windows Vista (Service Pack 1, or Service Pack 2), Windows 7 and later

- Operating system: Server Operating System

  Operating system version: Windows Server 2008, Windows Server 2008 R2, Windows Server 2012, and Windows Server 2016
```

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策が脅威を削除または検疫しました。

### イベント ID 1118

シンボリック名: `MALWAREPROTECTION_STATE_MALWARE_ACTION_FAILED`

メッセージ: マルウェア対策プラットフォームは、マルウェアやその他の望ましくない可能性のあるソフトウェアからシステムを保護するためのアクションを実行しようとしましたが、アクションは失敗しました。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアに対してアクションを実行するときに、重要でないエラーが発生しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;これにより、悪意のある Web ページコントロールから保護されます。
    - 早期起動マルウェア対策 (ELAM)。 これには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 UAC
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- アクション: アクション。 例:

    - クリーン: リソースがクリーンアップされました。
    - 検疫: リソースが検疫されました。
    - 削除: リソースが削除されました。
    - Allow: リソースの実行/存在が許可されました
    - ユーザー定義: 通常、ユーザーによって指定されたアクションの一覧から取得されるユーザー定義アクション。
    - No action: アクションなし
    - Block: リソースの実行がブロックされました

警告

**修復されていない脅威アクション:** **[許可]**、[**いいえ] アクション**、および **[なし]** アクションは、検出された脅威を修復しません。 **[許可] は** 継続的な検出イベントを抑制し、 **None は** アラートと保護履歴エントリを生成し続けます。 これらのアクションは、改ざん防止が有効になっている場合は構成できません。 これらの設定は、自動修復が運用に適していない特殊な環境 (産業用制御システムや重要なインフラストラクチャなど) でのみ使用します。検出された脅威に対応するための他の手順が存在し、セキュリティ制御の補正が展開されます。 他のすべての環境で標準の修復アクション (クリーン、検疫、または削除) を使用します。

`ThreatSeverityDefaultAction`が **[なし]** に設定され、脅威が検出されると、ウイルス対策Microsoft Defender検出テレメトリの 1116 イベントが生成されます。 **許可**アクションを含む次の 1117 イベントは、構成されたセキュリティ設定に基づいて脅威が検出されたが修復されなかったことを示します。

- アクションの状態: 追加アクションの説明
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策は、マルウェアの修復に関連するタスクを完了できませんでした。 これは重大な障害ではありません。

### イベント ID 1119

シンボリック名: `MALWAREPROTECTION_STATE_MALWARE_ACTION_CRITICALLY_FAILED`

メッセージ: マルウェア対策プラットフォームで、マルウェアやその他の望ましくない可能性のあるソフトウェアに対してアクションを実行しようとすると、重大なエラーが発生しました。 イベント メッセージに詳細が表示されます。

説明: Microsoft Defenderウイルス対策は、マルウェアやその他の望ましくない可能性のあるソフトウェアに対してアクションを実行するときに重大なエラーが発生しました。 詳細については、次の詳細を参照してください。

- 名前: 脅威名
- ID: 脅威 ID
- 重大度: 重大度。 例: 低、中、高、または重大
- カテゴリ: カテゴリの説明。たとえば、脅威やマルウェアの種類などです。
- パス: ファイル パス
- 検出元: 検出元。 例: 不明、ローカル コンピューター、ネットワーク共有、インターネット、受信トラフィック、または送信トラフィック
- 検出の種類: 検出の種類。 例: ヒューリスティック、ジェネリック、具象、または動的シグネチャ
- Detection Source: 検出ソース、例:

    - ユーザー: ユーザー始動
    - システム: システム始動
    - リアルタイム: リアルタイム コンポーネント始動
    - IOAV: IE のダウンロードと Outlook Express の添付ファイル始動
    - NIS: ネットワーク検査システム
    - IEPROTECT: IE - IExtensionValidation;これにより、悪意のある Web ページコントロールから保護されます。
    - 早期起動マルウェア対策 (ELAM)。 これには、ブート シーケンスによって検出されたマルウェアが含まれます。
    - リモート構成証明
- マルウェア対策スキャン インターフェイス (AMSI)。 主にスクリプト (PowerShell、VBS) を保護するために使用しますが、サード パーティでも呼び出すことができます。 UAC
- ユーザー: Domain\User
- プロセス名: PID のプロセス
- アクション: アクション。 例:

    - Clean: リソースがクリーンアップされました
    - 検疫: リソースが検疫されました。
    - 削除: リソースが削除されました。
    - 許可: リソースの実行/存在が許可されました。
    - ユーザー定義: 通常、ユーザーによって指定されたアクションの一覧から取得されるユーザー定義アクション。
    - No action: アクションなし
    - ブロック: リソースの実行がブロックされました。

警告

**修復されていない脅威アクション:** **[許可]**、[**いいえ] アクション**、および **[なし]** アクションは、検出された脅威を修復しません。 **[許可] は** 継続的な検出イベントを抑制し、 **None は** アラートと保護履歴エントリを生成し続けます。 これらのアクションは、改ざん防止が有効になっている場合は構成できません。 これらの設定は、自動修復が運用に適していない特殊な環境 (産業用制御システムや重要なインフラストラクチャなど) でのみ使用します。検出された脅威に対応するための他の手順が存在し、セキュリティ制御の補正が展開されます。 他のすべての環境で標準の修復アクション (クリーン、検疫、または削除) を使用します。

`ThreatSeverityDefaultAction`が **[なし]** に設定され、脅威が検出されると、ウイルス対策Microsoft Defender検出テレメトリの 1116 イベントが生成されます。 **許可**アクションを含む次の 1117 イベントは、構成されたセキュリティ設定に基づいて脅威が検出されたが修復されなかったことを示します。

- アクションの状態: その他のアクションの説明
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

ユーザー アクション: Microsoft Defenderウイルス対策クライアントで、重大な問題が原因でこのエラーが発生しました。 エンドポイントが保護されていない可能性があります。 エラーの説明を確認し、関連する **ユーザー アクション** の手順に従います。

- アクション: [ユーザーの削除] アクション: 定義を更新し、削除が成功したことを確認します。
- アクション: クリーン ユーザー アクション: 定義を更新し、修復が成功したことを確認します。
- アクション: ユーザーの検疫アクション: 定義を更新し、ユーザーが必要なリソースにアクセスするためのアクセス許可を持っていることを確認します。
- アクション: ユーザーアクションを許可する: ユーザーが必要なリソースにアクセスするためのアクセス許可を持っていることを確認します。

このイベントが続く場合は、次の処理を行います:

- スキャンを再度実行します。
- 同じ方法で失敗した場合は、[Microsoft サポートサイト](https://support.microsoft.com/)に移動し、[**検索**] ボックスにエラー番号を入力してエラー コードを探します。
- [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 1120

シンボリック名: `MALWAREPROTECTION_THREAT_HASH`

メッセージ: Microsoft Defenderウイルス対策によって、脅威リソースのハッシュが推定されました。

説明: ウイルス対策クライアントMicrosoft Defender正常な状態で稼働しています。

- Current Platform Version: 現在のプラットフォームのバージョン
- 脅威リソース パス: パス
- ハッシュ: ハッシュ

注: このイベントは、次のポリシーが設定されている場合にのみログに記録されます: ThreatFileHashLogging unsigned。

### イベント ID 1121

メッセージ: 攻撃面の縮小ルールがブロック モードで発生した場合のイベント。

説明:

- Current Platform Version: 現在のプラットフォームのバージョン
- 脅威リソース パス: パス
- ハッシュ: ハッシュ

### イベント ID 1127

シンボリック名: `MALWAREPROTECTION_FOLDER_GUARD_SECTOR_BLOCK`

メッセージ: フォルダー アクセス制御 (CFA) は、信頼されていないプロセスがメモリに変更を加えるのをブロックしました。

説明: フォルダー アクセスの制御によって、信頼されていないプロセスがディスク セクターを変更する可能性がブロックされました。 イベント レコードの詳細については、次の詳細を参照してください。

- EventID: EventID。 例: 1127
- バージョン: バージョン。 例: 0
- レベル: レベル。 例: win: 警告
- TimeCreated: SystemTime、イベントが作成された時刻。
- EventRecordID: EventRecordID、イベント ログ内のイベントのインデックス番号
- 実行 ProcessID: イベントを生成したプロセスの実行 ProcessID
- チャネル: イベント チャネル。 例: Microsoft-Windows-Windows Defender/Operational
- コンピューター: コンピューター名
- セキュリティ UserID: セキュリティ UserID
- 製品名: 製品名。 例: Microsoft Defender ウイルス対策
- 製品バージョン: 製品バージョン
- 検出時間: 検出時間、CFA が信頼されていないプロセスをブロックした時刻
- ユーザー: Domain\User
- パス: 変更のために信頼されていないプロセスがアクセスしたデバイス名、デバイスまたはディスクの名前
- プロセス名: プロセス パス、CFA が変更のためにデバイスまたはディスクへのアクセスをブロックしたプロセス パス名
- セキュリティ インテリジェンスのバージョン: セキュリティ インテリジェンスのバージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

ユーザー アクション: ユーザーは、PowerShell または Windows セキュリティ センターを使用して、CFA の [許可されたプロセス] リストにブロックされたプロセスを追加できます。

### イベント ID 1150

シンボリック名: `MALWAREPROTECTION_SERVICE_HEALTHY`

メッセージ: マルウェア対策プラットフォームが状態を監視プラットフォームに報告する場合、このイベントは、マルウェア対策プラットフォームが実行中で正常な状態であることを示します。

説明: ウイルス対策クライアントMicrosoft Defender正常な状態で稼働しています。

- プラットフォーム バージョン: 現在のプラットフォーム バージョン
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策クライアントは正常な状態です。 このイベントは、1 時間単位で報告されます。

### イベント ID 1151

シンボリック名: `MALWAREPROTECTION_SERVICE_HEALTH_REPORT`

メッセージ: Endpoint Protection クライアント正常性レポート (UTC 時刻)

説明: ウイルス対策クライアント正常性レポート。

- プラットフォーム バージョン: 現在のプラットフォーム バージョン
- エンジンのバージョン: マルウェア対策エンジン バージョン
- ネットワークリアルタイム検査エンジンバージョン:ネットワークリアルタイム検査エンジンバージョン
- ウイルス対策署名のバージョン: ウイルス対策署名のバージョン
- スパイウェア対策の署名バージョン: スパイウェア対策の署名バージョン
- ネットワーク リアルタイム検査署名バージョン: ネットワーク リアルタイム検査署名バージョン
- RTP 状態: リアルタイム保護状態 (有効または無効)
- OA 状態: アクセス状態 (有効または無効)
- IOAV 状態: IE のダウンロードと Outlook Express 添付ファイルの状態 (有効または無効)
- BM 状態: 動作監視状態 (有効または無効)
- ウイルス対策署名の年齢: ウイルス対策署名の年齢 (日数)。 セキュリティ インテリジェンス更新プログラム (SIU) リリース日から現在の日付までの時間として計算されます。 署名が初めて更新される前に、65535 日の年齢が表示されます。
- スパイウェア対策署名の年齢: スパイウェア対策署名の年齢 (日数)。 セキュリティ インテリジェンス更新プログラム (SIU) のリリース日を反映したタイムスタンプ (ローカル インストール時刻ではありません)。 タイムスタンプが初めて更新される前の値は null です。
- 最終クイック スキャン期間: 最後のクイック スキャン期間 (日数)
- 最終フル スキャン期間: 最後のフル スキャンの有効期間 (日数)
- ウイルス対策署名の作成時刻: ウイルス対策署名の作成時刻
- スパイウェア対策署名の作成時間: スパイウェア対策署名の作成時刻
- 最終クイック スキャン開始時刻: 前回のクイック スキャン開始時刻
- 最終クイック スキャンの終了時刻: 最後のクイック スキャンの終了時刻
- 最後のクイック スキャン ソース: 最後のクイック スキャン ソース (0 = スキャンが実行されませんでした、1 = ユーザーが開始、2 = システムが開始)
- 最終フル スキャン開始時刻: 最後のフル スキャン開始時刻
- 最終フル スキャンの終了時刻: 最後のフル スキャンの終了時刻
- 最後のフル スキャン ソース: 最後のフル スキャン ソース (0 = スキャンが実行されませんでした、1 = ユーザーが開始、2 = システムが開始)
- 製品の状態: 内部トラブルシューティング用

### イベント ID 2000

シンボリック名: `MALWAREPROTECTION_SIGNATURE_UPDATED`

メッセージ: マルウェア対策の定義が正常に更新されました。

説明: ウイルス対策署名のバージョンが更新されました。

- Current Signature Version: 現在の署名バージョン
- 以前の署名バージョン: 以前の署名バージョン
- 署名の種類: 署名の種類。 例: ウイルス対策、スパイウェア対策、マルウェア対策、またはネットワーク検査システム
- 更新の種類: 更新の種類 (Full または Delta)。
- ユーザー: Domain\User
- 現在のエンジン バージョン: 現在のエンジン バージョン
- 以前のエンジン バージョン: 以前のエンジン バージョン

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策クライアントは正常な状態です。 このイベントは、署名が正常に更新されると報告されます。

### イベント ID 2001

シンボリック名: `MALWAREPROTECTION_SIGNATURE_UPDATE_FAILED`

メッセージ: セキュリティ インテリジェンスの更新に失敗しました。

説明: Microsoft Defenderウイルス対策で署名の更新中にエラーが発生しました。

- 新しいセキュリティ インテリジェンス バージョン: 新しいバージョン番号
- 以前のセキュリティ インテリジェンス バージョン: 以前のバージョン
- [ソースの更新]: ソースを更新します。 例:

    - セキュリティ インテリジェンス更新プログラムのフォルダー
    - 内部セキュリティ インテリジェンス更新サーバー
    - Microsoft Update Services
    - ファイル共有
    - Microsoft マルウェア対策センター (MMPC)
- [ステージの更新]: ステージを更新します。 例: 検索、ダウンロード、またはインストール
- ソース パス: 汎用名前付け規則 (UNC) のファイル共有名、Windows Server Update Services (WSUS)/Microsoft Update/ADL のサーバー名。
- 署名の種類: 署名の種類。 例: ウイルス対策、スパイウェア対策、マルウェア対策、またはネットワーク検査システム
- 更新の種類: 更新の種類 (Full または Delta)。
- ユーザー: Domain\User
- 現在のエンジン バージョン: 現在のエンジン バージョン
- 以前のエンジン バージョン: 以前のエンジン バージョン
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

ユーザー アクション: このエラーは、定義の更新に問題がある場合に発生します。 このイベントをトラブルシューティングするには:

- [定義を更新し](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)、エンドポイントで直接再スキャンを強制します。
- このエラーの詳細については、%Windir%\WindowsUpdate.log ファイルのエントリを確認します。
- [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 2002

シンボリック名: `MALWAREPROTECTION_ENGINE_UPDATED`

メッセージ: マルウェア対策エンジンが正常に更新されました。

説明: Microsoft Defenderウイルス対策エンジンのバージョンが更新されました。

- 現在のエンジン バージョン: 現在のエンジン バージョン
- 以前のエンジン バージョン: 以前のエンジン バージョン
- エンジンの種類: エンジンの種類。マルウェア対策エンジンまたはネットワーク検査システム エンジン。
- ユーザー: Domain\User

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策クライアントは正常な状態です。 このイベントは、マルウェア対策エンジンが正常に更新されると報告されます。

### イベント ID 2003

シンボリック名: `MALWAREPROTECTION_ENGINE_UPDATE_FAILED`

メッセージ: マルウェア対策エンジンの更新に失敗しました。

説明: Microsoft Defenderウイルス対策で、エンジンの更新中にエラーが発生しました。

- 新しいエンジン バージョン:
- 以前のエンジン バージョン: 以前のエンジン バージョン
- エンジンの種類: エンジンの種類。マルウェア対策エンジンまたはネットワーク検査システム エンジン。
- ユーザー: Domain\User
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

ユーザー アクション: Microsoft Defender ウイルス対策クライアントの更新に失敗しました。 このイベントは、クライアントが更新自体に失敗した場合に発生します。 このイベントは、更新中のネットワーク接続の中断が原因です。 このイベントをトラブルシューティングするには:

- [定義を更新し](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)、エンドポイントで直接再スキャンを強制します。
- [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 2004

シンボリック名: `MALWAREPROTECTION_SIGNATURE_REVERSION`

メッセージ: マルウェア対策定義の読み込みに問題が発生しました。 マルウェア対策エンジンは、最後に既知の適切な定義セットを読み込もうとします。

説明: Microsoft Defenderウイルス対策で署名の読み込み中にエラーが発生し、既知の適切なシグネチャセットに戻そうとします。

- 署名の試行:
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 署名バージョン: 定義バージョン
- エンジンのバージョン: マルウェア対策エンジンのバージョン

ユーザー アクション: Microsoft Defenderウイルス対策クライアントが最新の定義ファイルをダウンロードしてインストールしようとしましたが、失敗しました。 このエラーは、定義の読み込み中にクライアントでエラーが発生した場合、またはファイルが破損している場合に発生する可能性があります。 Microsoft Defenderウイルス対策は、既知の適切な定義セットに戻そうとします。 このイベントをトラブルシューティングするには:

- コンピューターを再起動して、もう一度やり直してください。
- [Microsoft セキュリティ インテリジェンス サイト](https://www.microsoft.com/wdsi)から最新の定義をダウンロードします。

    注: サイトからダウンロードした定義ファイルのサイズは 60 MB を超える可能性があり、定義を更新するための長期的なソリューションとして使用しないでください。
- [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 2005

シンボリック名: `MALWAREPROTECTION_ENGINE_UPDATE_PLATFORMOUTOFDATE`

メッセージ: マルウェア対策プラットフォームが古いため、マルウェア対策エンジンの読み込みに失敗しました。 マルウェア対策プラットフォームは、最新の既知の適切なマルウェア対策エンジンを読み込み、更新を試みます。

説明: Microsoft Defender現在のプラットフォーム バージョンがサポートされていないため、ウイルス対策エンジンを読み込めませんでした。 Microsoft Defenderウイルス対策は、最後の既知の正常なエンジンに戻り、プラットフォームの更新が試行されます。

- Current Platform Version: 現在のプラットフォームのバージョン

### イベント ID 2006

シンボリック名: `MALWAREPROTECTION_PLATFORM_UPDATE_FAILED`

メッセージ: プラットフォームの更新に失敗しました。

説明: Microsoft Defenderウイルス対策で、プラットフォームの更新中にエラーが発生しました。

- Current Platform Version: 現在のプラットフォームのバージョン
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

### イベント ID 2007

シンボリック名: `MALWAREPROTECTION_PLATFORM_ALMOSTOUTOFDATE`

メッセージ: プラットフォームは間もなく古くなります。 最新のプラットフォームをダウンロードして、最新の保護を維持します。

説明: Microsoft Defenderウイルス対策では、マルウェア対策エンジンの将来のバージョンをサポートするために、間もなく新しいプラットフォーム バージョンが必要になります。 最新のセキュリティ Microsoft Defender ウイルス対策をダウンロードして、利用可能な最高レベルの保護を維持しましょう。

- Current Platform Version: 現在のプラットフォームのバージョン

### イベント ID 2010

シンボリック名: `MALWAREPROTECTION_SIGNATURE_FASTPATH_UPDATED`

メッセージ: Microsoft Defenderウイルス対策では、追加のセキュリティ インテリジェンスを取得するために、以前は動的署名サービスと呼ばられていたクラウド保護 (クラウド配信保護) が使用されました。

説明: Microsoft Defenderウイルス対策では、デバイスの保護に役立つ追加のセキュリティ インテリジェンスを取得するために、以前は動的署名サービスと呼ばられていたクラウド保護 (クラウド配信保護) が使用されました。

- 現在のセキュリティ インテリジェンス バージョン: 現在のセキュリティ インテリジェンス バージョン
- セキュリティ インテリジェンスの種類: セキュリティ インテリジェンスの種類。 例: ウイルス対策、スパイウェア対策、マルウェア対策、またはネットワーク検査システム
- 現在のエンジン バージョン: 現在のエンジン バージョン
- クラウド保護インテリジェンスの種類。 例: バージョン、タイムスタンプ、制限なし、または期間
- 永続化パス: パス
- Cloud Protection Intelligence のバージョン: バージョン番号
- Cloud Protection Intelligence のコンパイル タイムスタンプ: タイムスタンプ
- 永続化の制限の種類: 永続化の制限の種類。 例: VDM バージョン、タイムスタンプ、または制限なし
- Persistence Limit: 高速パス署名の永続性の制限。

### イベント ID 2011

シンボリック名: `MALWAREPROTECTION_SIGNATURE_FASTPATH_DELETED`

メッセージ: 動的署名サービスは、古い動的定義を削除しました。

既定の動作に変更する: 動的署名イベント レポートの既定の動作に変更します。

Defender for Endpoint によって動的署名が受信されると、2010 イベントが報告されます。 ただし、動的署名の有効期限が切れるか、手動で削除されると、2011 イベントが報告されます。 場合によっては、新しい署名が Defender for Endpoint に配信されると、数百の動的署名が同時に期限切れになり、2011 年の数百のイベントが報告されることがあります。 非常に多くの 2011 イベントが生成されると、セキュリティ情報およびイベント管理 (SIEM) サーバーがフラッディングされる可能性があります。

プラットフォーム [バージョン 4.18.2207.7](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#august-2022-platform-41822077--engine-11196003) 以降では、このシトゥテーションを回避するために、既定では Defender for Endpoint では 2011 イベントは報告されません。 次の点に注意してください。

- この新しい既定の動作は、次のレジストリ エントリによって制御されます。 `HKLM\SOFTWARE\Microsoft\Windows Defender\Reporting\EnableDynamicSignatureDroppedEventReporting`
- `EnableDynamicSignatureDroppedEventReporting`の既定値は`false`です。つまり、2011 イベントは報告されません。 `true`に設定されている場合、2011 イベントが報告されます。

2010 署名イベントは散発的にタイムリーに分散されるため、この構成ではスパイクは発生せず、2010 署名イベントの動作は変更されません。

説明: Microsoft Defenderウイルス対策では、Dynamic Signature Service を使用して古い署名を破棄しました。

- Current Signature Version: 現在の署名バージョン
- 署名の種類: 署名の種類。 例: ウイルス対策、スパイウェア対策、マルウェア対策、またはネットワーク検査システム
- 現在のエンジン バージョン: 現在のエンジン バージョン
- 動的署名の種類: 動的署名の種類。 例: バージョン、タイムスタンプ、制限なし、または期間
- 永続化パス: パス
- 動的署名バージョン: バージョン番号
- 動的署名のコンパイル タイムスタンプ: タイムスタンプ
- 削除理由:
- 永続化の制限の種類: 永続化の制限の種類。 例: VDM バージョン、タイムスタンプ、または制限なし
- Persistence Limit: 高速パス署名の永続性の制限。

ユーザー アクション: アクションは必要ありません。 Microsoft Defender ウイルス対策クライアントは正常な状態です。 このイベントは、動的署名サービスが古い動的定義を正常に削除すると報告されます。

### イベント ID 2012

シンボリック名: `MALWAREPROTECTION_SIGNATURE_FASTPATH_UPDATE_FAILED`

メッセージ: マルウェア対策エンジンで、動的署名サービスを使用しようとしたときにエラーが発生しました。

説明: Microsoft Defenderウイルス対策で、動的署名サービスの使用中にエラーが発生しました。

- Current Signature Version: 現在の署名バージョン
- 署名の種類: 署名の種類。 例: ウイルス対策、スパイウェア対策、マルウェア対策、またはネットワーク検査システム
- 現在のエンジン バージョン: 現在のエンジン バージョン
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 動的署名の種類: 動的署名の種類。 例: バージョン、タイムスタンプ、制限なし、または期間
- 永続化パス: パス
- 動的署名バージョン: バージョン番号
- 動的署名のコンパイル タイムスタンプ: タイムスタンプ
- 永続化の制限の種類: 永続化の制限の種類。 例: VDM バージョン、タイムスタンプ、または制限なし
- Persistence Limit: 高速パス署名の永続性の制限。

ユーザー アクション: インターネット接続の設定を確認します。

### イベント ID 2013

シンボリック名: `MALWAREPROTECTION_SIGNATURE_FASTPATH_DELETED_ALL`

メッセージ: 動的署名サービスは、すべての動的定義を削除しました。

説明: Microsoft Defenderウイルス対策では、*すべての動的署名サービス*署名が破棄されました。

- Current Signature Version: 現在の署名バージョン

### イベント ID 2020

シンボリック名: `MALWAREPROTECTION_CLOUD_CLEAN_RESTORE_FILE_DOWNLOADED`

メッセージ: マルウェア対策エンジンがクリーン ファイルをダウンロードしました。

説明: Microsoft Defenderウイルス対策は、クリーン ファイルをダウンロードしました。

- ファイル名: ファイル名 ファイルの名前。
- Current Signature Version: 現在の署名バージョン
- 現在のエンジン バージョン: 現在のエンジン バージョン

### イベント ID 2021

シンボリック名: `MALWAREPROTECTION_CLOUD_CLEAN_RESTORE_FILE_DOWNLOAD_FAILED`

メッセージ: マルウェア対策エンジンがクリーン ファイルをダウンロードできませんでした。

説明: Microsoft Defenderウイルス対策で、クリーン ファイルのダウンロード中にエラーが発生しました。

- ファイル名: ファイル名 ファイルの名前。
- Current Signature Version: 現在の署名バージョン
- 現在のエンジン バージョン: 現在のエンジン バージョン
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

ユーザー アクション: インターネット接続の設定を確認します。 Microsoft Defender ウイルス対策クライアントが、動的署名サービスを使用して最新の定義を特定の脅威に対してダウンロードするときにエラーが発生しました。 このエラーは、ネットワーク接続の問題が原因である可能性があります。

### イベント ID 2030

シンボリック名: `MALWAREPROTECTION_OFFLINE_SCAN_INSTALLED`

メッセージ: マルウェア対策エンジンがダウンロードされ、次のシステム再起動時にオフラインで実行されるように構成されています。

説明: Microsoft Defenderウイルス対策は、次の再起動時に実行するようにオフライン ウイルス対策をダウンロードして構成しました。

### イベント ID 2031

シンボリック名: `MALWAREPROTECTION_OFFLINE_SCAN_INSTALL_FAILED`

メッセージ: マルウェア対策エンジンがオフライン スキャンをダウンロードして構成できませんでした。

説明: Microsoft Defenderウイルス対策で、オフライン ウイルス対策をダウンロードして構成しようとしてエラーが発生しました。

- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

### イベント ID 2040

シンボリック名: `MALWAREPROTECTION_OS_EXPIRING`

メッセージ: このオペレーティング システム バージョンのマルウェア対策のサポートは間もなく終了します。

説明: オペレーティング システムのサポートはまもなく期限切れになります。 サポート対象外のオペレーティング システムでMicrosoft Defenderウイルス対策を実行することは、脅威から保護するための適切なソリューションではありません。

### イベント ID 2041

シンボリック名: `MALWAREPROTECTION_OS_EOL`

メッセージ: このオペレーティング システムのマルウェア対策のサポートは終了しました。 継続的なサポートを行うには、オペレーティング システムをアップグレードする必要があります。

説明: オペレーティング システムのサポートの有効期限が切れています。 サポート対象外のオペレーティング システムでMicrosoft Defenderウイルス対策を実行することは、脅威から保護するための適切なソリューションではありません。

### イベント ID 2042

シンボリック名: `MALWAREPROTECTION_PROTECTION_EOL`

メッセージ: マルウェア対策エンジンは、このオペレーティング システムをサポートしなくなり、マルウェアからシステムを保護しなくなりました。

説明: オペレーティング システムのサポートの有効期限が切れています。 Microsoft Defenderウイルス対策は、オペレーティング システムでサポートされなくなり、機能を停止し、マルウェアの脅威から保護していません。

### イベント ID 2050

シンボリック名: `MALWAREPROTECTION_SAMPLESUBMISSION_UPLOADED`

メッセージ: マルウェア対策プラットフォームによって、サンプル分析用のファイルが送信されました。

説明: 自動サンプル送信機能の一部として、さらなる分析のためにファイルがクラウドに送信されました。

- ファイル名: 分析のために送信されたファイルの完全パス。
- SHA-256 ハッシュ: 送信されたファイルの SHA-256 ハッシュ。

ユーザー アクション: アクションは必要ありません。 このイベントは情報提供です。 サンプル送信同意構成に基づいてファイルが送信されました。 既定では、Microsoft Defenderウイルス対策は、個人を特定できる情報 (PII) を含まないファイルを自動的に送信します。 サンプルの送信設定の詳細については、「[Microsoft Defender ウイルス対策」の「クラウド保護とサンプルの送信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)」を参照してください。

### イベント ID 3002

シンボリック名: `MALWAREPROTECTION_RTP_FEATURE_FAILURE`

メッセージ: リアルタイム保護でエラーが発生し、失敗しました。

説明: Microsoft Defenderウイルス対策 Real-Time 保護機能でエラーが発生し、失敗しました。

- 機能: 機能。 例: Access、インターネット エクスプローラーダウンロード、Microsoft Outlook Express 添付ファイル、動作監視、またはネットワーク検査システム。
- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。
- 理由: ウイルス対策リアルタイム保護Microsoft Defender理由は、機能を再起動しました。

ユーザー アクション: システムがしばらくの間保護されていなかった可能性があるため、システムを再起動してからフル スキャンを実行する必要があります。 Microsoft Defender ウイルス対策クライアントのリアルタイム保護機能で、サービスの 1 つを開始できなかったためエラーが発生しました。 その後に 3007 イベント ID が続く場合、エラーは一時的であり、マルウェア対策クライアントはエラーから回復しました。

### イベント ID 3007

シンボリック名: `MALWAREPROTECTION_RTP_FEATURE_RECOVERED`

メッセージ: エラーから回復されたリアルタイム保護。 このエラーが表示されたら、フル システム スキャンを実行することをお勧めします。

説明: Microsoft Defenderウイルス対策リアルタイム保護によって機能が再起動されました。 完全なシステム スキャンを実行して、このエージェントがダウンしている間に見逃された可能性がある項目を検出することをお勧めします。

- 機能: 機能。 例: Access、IE のダウンロード、Outlook Express の添付ファイル、動作監視、またはネットワーク検査システム
- 理由: ウイルス対策リアルタイム保護Microsoft Defender理由は、機能を再起動しました。

ユーザー アクション: リアルタイム保護機能が再起動されました。 このイベントが再度発生した場合は、 [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 5000

シンボリック名: `MALWAREPROTECTION_RTP_ENABLED`

メッセージ: リアルタイム保護が有効になっています。

説明: Microsoft Defenderウイルス対策のリアルタイム保護スキャンで、マルウェアやその他の望ましくない可能性のあるソフトウェアが有効になりました。

### イベント ID 5001

シンボリック名: `MALWAREPROTECTION_RTP_DISABLED`

メッセージ: リアルタイム保護が無効になっています。

説明: Microsoft Defenderウイルス対策のリアルタイム保護スキャンで、マルウェアやその他の望ましくない可能性のあるソフトウェアが無効になりました。

### イベント ID 5004

シンボリック名: `MALWAREPROTECTION_RTP_FEATURE_CONFIGURED`

メッセージ: リアルタイム保護の構成が変更されました。

説明: Microsoft Defenderウイルス対策リアルタイム保護機能の構成が変更されました。

- 機能: 機能。 例: Access、IE のダウンロード、Outlook Express の添付ファイル、動作監視、またはネットワーク検査システム
- 構成：

### イベント ID 5007

シンボリック名: `MALWAREPROTECTION_CONFIG_CHANGED`

メッセージ: マルウェア対策プラットフォームの構成が変更されました。

説明: Microsoft Defenderウイルス対策の構成が変更されました。 このイベントが予期しない場合は、イベントがマルウェアの結果である可能性があるため、設定を確認する必要があります。

- 古い値: 古い値番号古いウイルス対策構成の値。
- 新しい値: 新しい値番号 新しいウイルス対策構成値。

### イベント ID 5008

シンボリック名: `MALWAREPROTECTION_ENGINE_FAILURE`

メッセージ: マルウェア対策エンジンでエラーが発生し、失敗しました。

説明: Microsoft Defenderウイルス対策エンジンは、予期しないエラーが原因で終了しました。

- エラーの種類: エラーの種類。 例: クラッシュまたはハング
- 例外コード: エラー コード
- リソース: リソース

ユーザー アクション: このイベントをトラブルシューティングするには:

- サービスを再起動してみてください。

    - マルウェア対策、ウイルス対策、スパイウェアの場合は、管理者特権でコマンド プロンプトに「**net stop msmpsvc**」と入力し、「**net start msmpsvc**」と入力してマルウェア対策エンジンを再起動します。
    - *ネットワーク検査システム*の場合は、管理者特権でのコマンド プロンプトに「*net start nissrv*」、さらに「*net start nissrv*」と入力して、NiSSRV.exe ファイルを使用して*ネットワーク検査システム* エンジンを再起動します。
- 同じ方法で失敗した場合は、[Microsoft サポート サイト](https://support.microsoft.com/)にアクセスし、[検索] ボックスにエラー番号を入力してエラー コードを検索し、[Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

ユーザー アクション: Microsoft Defenderウイルス対策クライアント エンジンが、予期しないエラーのために停止しました。 このイベントをトラブルシューティングするには:

- スキャンを再度実行します。
- 同じ方法で失敗した場合は、[Microsoft サポートサイト](https://support.microsoft.com/)に移動し、[**検索**] ボックスにエラー番号を入力してエラー コードを探します。
- [Microsoft テクニカル サポート](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)にお問い合わせください。

### イベント ID 5009

シンボリック名: `MALWAREPROTECTION_ANTISPYWARE_ENABLED`

メッセージ: マルウェアやその他の望ましくない可能性のあるソフトウェアのスキャンが有効になっています。

説明: Microsoft Defenderウイルス対策が有効なマルウェアやその他の望ましくない可能性のあるソフトウェアのスキャン。

### イベント ID 5010

シンボリック名: `MALWAREPROTECTION_ANTISPYWARE_DISABLED`

メッセージ: マルウェアやその他の望ましくない可能性のあるソフトウェアのスキャンが無効になっています。

説明: Microsoft Defenderマルウェアやその他の望ましくない可能性のあるソフトウェアのウイルス対策スキャンが無効になっています。

### イベント ID 5011

シンボリック名: `MALWAREPROTECTION_ANTIVIRUS_ENABLED`

メッセージ: ウイルスのスキャンが有効になっています。

説明: Microsoft Defenderウイルス対策が有効なウイルススキャン。

### イベント ID 5012

シンボリック名: `MALWAREPROTECTION_ANTIVIRUS_DISABLED`

メッセージ: ウイルスのスキャンが無効になっています。

説明: Microsoft Defenderウイルス対策スキャンが無効になっています。

### イベント ID 5013

シンボリック名: `MALWAREPROTECTION_SCAN_CANCELLED`

メッセージ: 改ざん防止によって、Microsoft Defenderウイルス対策への変更がブロックされました。

説明: 改ざん防止が有効になっている場合、Defender の設定を変更しようとするとブロックされます。 イベント ID 5013 が生成され、どの設定変更がブロックされたかが示されます。

### イベント ID 5100

シンボリック名: `MALWAREPROTECTION_EXPIRATION_WARNING_STATE`

メッセージ: マルウェア対策プラットフォームは間もなく期限切れになります。

説明: Microsoft Defenderウイルス対策は猶予期間に入り、間もなく期限切れになります。 有効期限が切れると、このプログラムによるウイルス、スパイウェアやその他の望ましくない可能性のあるソフトウェアに対する保護が無効になります。

- 有効期限の理由: ウイルス対策Microsoft Defender有効期限が切れる理由。
- 有効期限: ウイルス対策Microsoft Defender有効期限が切れる日付。

### イベント ID 5101

シンボリック名: `MALWAREPROTECTION_DISABLED_EXPIRED_STATE`

メッセージ: マルウェア対策プラットフォームの有効期限が切れています。

説明: Microsoft Defenderウイルス対策の猶予期間が期限切れになりました。 ウイルス、スパイウェア、その他の望ましくない可能性のあるソフトウェアに対する保護が無効です。

- エラー コード: エラー コード 脅威の状態に関連付けられた結果コード。 HRESULT 値をStandardします。
- エラーの説明: エラーの説明 エラーの説明。

### Microsoft Defender ウイルス対策エラー コード

Microsoft Defenderウイルス対策で問題が発生した場合は、通常、問題のトラブルシューティングに役立つエラー コードが表示されます。 ほとんどの場合、エラーは更新プログラムのインストールに問題が発生したという意味です。 このセクションでは、Microsoft Defender ウイルス対策 クライアント エラーに関する次の情報を提供します。

- エラー コード
- エラーの考えられる理由
- 今何をすべきかについてのアドバイス

次の情報を使用して、Microsoft Defenderウイルス対策エラー コードのトラブルシューティングに役立ちます。

### エラー コードの0x80508007

メッセージ： `ERR_MP_NO_MEMORY`

考えられる理由: このエラーは、メモリが不足している可能性があることを示します。

解決方法:

- デバイスで使用可能なメモリを確認します。
- 実行中の未使用のアプリケーションを閉じて、デバイス上のメモリを解放します。
- デバイスを再起動し、スキャンを再度実行します。

### エラー コード 0x8050800C

メッセージ： `ERR_MP_BAD_INPUT_DATA`

考えられる理由: このエラーは、セキュリティ製品に問題がある可能性があることを示しています。

解決方法:

- 定義を更新します。 次のいずれかを行います:

    - Windows セキュリティ アプリでセキュリティ インテリジェンスの更新プログラムを取得します。

        [Image: Microsoft Defenderウイルス対策の定義を更新する]
    - [Microsoft セキュリティ インテリジェンス サイト](https://www.microsoft.com/wdsi)から最新の定義をダウンロードします。

    [!注] サイトからダウンロードした定義ファイルのサイズは 60 MB を超える可能性があり、定義を更新するための長期的なソリューションとして使用しないでください。
- フル スキャンを実行します。
- デバイスを再起動して、もう一度やり直します。

### エラー コードの0x80508020

メッセージ： `ERR_MP_BAD_CONFIGURATION`

考えられる理由: このエラーは、エンジン構成エラーが発生している可能性があることを示します。 一般的に、このエラーは、エンジンが正しく機能することを許可しない入力データに関連しています。

### エラー コード 0x805080211

メッセージ： `ERR_MP_QUARANTINE_FAILED`

考えられる理由: このエラーは、ウイルス対策Microsoft Defender脅威の検疫に失敗したことを示します。

### エラー コード 0x80508022

メッセージ： `ERR_MP_REBOOT_REQUIRED`

考えられる理由: このエラーは、脅威の削除を完了するために再起動が必要であることを示します。

### エラー コード 0x80508023

メッセージ： `ERR_MP_THREAT_NOT_FOUND`

考えられる理由: このエラーは、脅威がメディアに存在しなくなったか、マルウェアがデバイスのスキャンを停止している可能性があることを示します。

解決策: [Microsoft Safety Scanner](https://learn.microsoft.com/ja-jp/defender-endpoint/safety-scanner-download)を実行し、セキュリティ ソフトウェアを更新して、もう一度やり直してください。

### エラー コードの0x80508024

メッセージ： `ERR_MP_FULL_SCAN_REQUIRED`

考えられる理由: このエラーは、完全なシステム スキャンが必要になる可能性があることを示します。

解決策: フル システム スキャンを実行します。

### エラー コード 0x80508025

メッセージ： `ERR_MP_MANUAL_STEPS_REQUIRED`

考えられる理由: このエラーは、脅威の削除を完了するために手動の手順が必要であることを示します。

解決策: [Microsoft マルウェア保護の百科事典](https://www.microsoft.com/wdsi/threats)に記載されている手動修復手順に従います。 イベント履歴には、脅威に特化したリンクがあります。

### エラー コード 0x80508026

メッセージ： `ERR_MP_REMOVE_NOT_SUPPORTED`

考えられる理由: このエラーは、コンテナーの種類内の削除がサポートされていない可能性があることを示します。

解決策: Microsoft Defenderウイルス対策では、アーカイブ内で検出された脅威を修復できません。 検出されたリソースを手動で削除する方法を検討してください。

### エラー コードの0x80508027

メッセージ： `ERR_MP_REMOVE_LOW_MEDIUM_DISABLED`

考えられる理由: このエラーは、低および中の脅威の削除が無効になっている可能性があることを示します。

解決策: 検出された脅威を確認し、必要に応じて解決します。

### エラー コードの0x80508029

メッセージ： `ERROR_MP_RESCAN_REQUIRED`

考えられる理由: このエラーは、脅威の再スキャンが必要であることを示します。

解決策: フル システム スキャンを実行します。

### エラー コードの0x80508030

メッセージ： `ERROR_MP_CALLISTO_REQUIRED`

考えられる理由: このエラーは、オフライン スキャンが必要であることを示します。

解決策: オフラインMicrosoft Defenderウイルス対策を実行します。 詳細については、「[Microsoft Defender オフラインで PC を保護する」](https://support.microsoft.com/windows/help-protect-my-pc-with-microsoft-defender-offline-9306d528-64bf-4668-5b80-ff533f183d6c)を参照してください。

### エラー コードの0x80508031

メッセージ： `ERROR_MP_PLATFORM_OUTDATED`

考えられる理由: このエラーは、Microsoft Defenderウイルス対策が現在のバージョンのプラットフォームをサポートしていないため、新しいバージョンのプラットフォームが必要であることを示します。

解決策: Microsoft Defenderウイルス対策は、Windows 10とWindows 11でのみ使用できます。 Windows 8、Windows 7、および Windows Vista では、System Center Endpoint Protection を使用できます。

### 内部エラー コード

次のエラー コードは、Microsoft Defender ウイルス対策の内部テスト中に使用されます。

これらのエラーが表示された場合は、定義を更新し、エンドポイントで直接再スキャンを実行できます。

### エラー コード 0x80501004

表示されるメッセージ: `ERROR_MP_NO_INTERNET_CONN`

エラーと解決の考えられる理由: インターネット接続を確認してから、スキャンをもう一度実行します。

### エラー コードの0x80501000

表示されるメッセージ: `ERROR_MP_UI_CONSOLIDATION_BASE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80501001

表示されるメッセージ: `ERROR_MP_ACTIONS_FAILED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501002

表示されるメッセージ: `ERROR_MP_NOENGINE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80501003

表示されるメッセージ: `ERROR_MP_ACTIVE_THREATS`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x805011011

表示されるメッセージ: `MP_ERROR_CODE_LUA_CANCELLED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501101

表示されるメッセージ: `ERROR_LUA_CANCELLATION`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80501102

表示されるメッセージ: `MP_ERROR_CODE_ALREADY_SHUTDOWN`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501103

表示されるメッセージ: `MP_ERROR_CODE_RDEVICE_S_ASYNC_CALL_PENDING`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80501104

表示されるメッセージ: `MP_ERROR_CODE_CANCELLED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501105

表示されるメッセージ: `MP_ERROR_CODE_NO_TARGETOS`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80501106

表示されるメッセージ: `MP_ERROR_CODE_BAD_REGEXP`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501107

表示されるメッセージ: `MP_ERROR_TEST_INDUCED_ERROR`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80501108

表示されるメッセージ: `MP_ERROR_SIG_BACKUP_DISABLED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508001

表示されるメッセージ: `ERR_MP_BAD_INIT_MODULES`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508002

表示されるメッセージ: `ERR_MP_BAD_DATABASE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80508004

表示されるメッセージ: `ERR_MP_BAD_UFS`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x8050800C

表示されるメッセージ: `ERR_MP_BAD_INPUT_DATA`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050800D

表示されるメッセージ: `ERR_MP_BAD_GLOBAL_STORAGE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x8050800E

表示されるメッセージ: `ERR_MP_OBSOLETE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050800F

表示されるメッセージ: `ERR_MP_NOT_SUPPORTED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050800F

表示されるメッセージ: `ERR_MP_NO_MORE_ITEMS`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508010

表示されるメッセージ: `ERR_MP_NO_MORE_ITEMS`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80508011

表示されるメッセージ: `ERR_MP_DUPLICATE_SCANID`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508012

表示されるメッセージ: `ERR_MP_BAD_SCANID`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508013

表示されるメッセージ: `ERR_MP_BAD_USERDB_VERSION`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508014

表示されるメッセージ: `ERR_MP_RESTORE_FAILED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x80508016

表示されるメッセージ: `ERR_MP_BAD_ACTION`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80508019

表示されるメッセージ: `ERR_MP_NOT_FOUND`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80509001

表示されるメッセージ: `ERR_RELO_BAD_EHANDLE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x80509003

表示されるメッセージ: `ERR_RELO_KERNEL_NOT_LOADED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x8050A001

表示されるメッセージ: `ERR_MP_BADDB_OPEN`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050A002

表示されるメッセージ: `ERR_MP_BADDB_HEADER`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050A003

表示されるメッセージ: `ERR_MP_BADDB_OLDENGINE`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050A004

表示されるメッセージ: `ERR_MP_BADDB_CONTENT`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コード 0x8050A005

表示されるメッセージ: `ERR_MP_BADDB_NOTSIGNED`

エラーと解決の考えられる理由: このエラーは内部です。 原因が明確に定義されていません。

### エラー コードの0x8050801

表示されるメッセージ: `ERR_MP_REMOVE_FAILED`

エラーと解決の考えられる理由: このエラーは内部です。 マルウェアの削除が成功しなかった場合にトリガーされる可能性があります。

### エラー コードの0x80508018

表示されるメッセージ: `ERR_MP_SCAN_ABORTED`

エラーと解決の考えられる理由: このエラーは内部です。 スキャンの完了に失敗したときにトリガーされた可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-microsoft-defender-antivirus-when-migrating"} -->
## Microsoft 以外のソリューションからの移行中Microsoft Defenderウイルス対策のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus-when-migrating
- Summary: Microsoft Defender ウイルス対策に移行するときの一般的なエラーのトラブルシューティング。

**適用対象:**

- [Microsoft Defender for Endpoint プラン 1](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender ウイルス対策](https://www.microsoft.com/windows/comprehensive-security)

**プラットフォーム**

- Windows

この記事を使用して、Microsoft 以外のセキュリティ ソリューションから Microsoft Defender ウイルス対策への移行中の問題を解決します。

### イベント ログを確認する

1. タスク バーの [検索] アイコンを選択し、イベント ビューアーを検索して、 *イベント ビューアー* アプリを開きます。

    Microsoft Defenderウイルス対策に関する情報は、「**アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**Windows**&gt;**Windows Defender**」で確認できます。
2. そこから、[**操作]** の下にある [**開く**] を選択します。

    詳細ウィンドウからイベントを選択すると、[ **全般** ] タブと [ **詳細** ] タブの下のウィンドウでイベントに関する詳細情報が表示されます。

### Microsoft Defenderウイルス対策が開始されません。

この問題は、複数の異なるイベント ID の形式で発生する可能性があります。これらはすべて、基になる原因が同じです。

#### 関連付けられているイベント ID

##### イベント ID 15

- **ログ名**: アプリケーション
- **説明**: Windows Defender の状態がSECURITY\_PRODUCT\_STATE\_OFFに正常に更新されました。
- **ソース**: Security Center

##### イベント ID 5007

- **ログ名**: Microsoft-Windows-Windows Defender/Operational
- **説明**: Microsoft Defenderウイルス対策の構成が変更されました。 これが予期しないイベントである場合は、この問題がマルウェアが原因である可能性があるため、設定を確認する必要があります。 **古い値:** Default\IsServiceRunning = 0x0 **新しい値:** HKLM\SOFTWARE\Microsoft\Windows Defender\IsServiceRunning = 0x1
- **ソース**: Windows Defender

##### イベント ID 5010

- **ログ名**: Microsoft-Windows-Windows Defender/Operational
- **説明**: Microsoft Defenderスパイウェアやその他の望ましくない可能性のあるソフトウェアのウイルス対策スキャンが無効になっています。
- **ソース**: Windows Defender

#### Microsoft 以外のウイルス対策がインストールされているため、Microsoft Defenderウイルス対策が開始されないかどうかを確認する方法。

Windows 10またはWindows 11 デバイスで、Microsoft Defender for Endpointを使用していない場合、Microsoft 以外のウイルス対策がインストールされている場合は、Microsoft Defenderウイルス対策が自動的にオフになります。 Microsoft 以外のウイルス対策がインストールされているMicrosoft Defender for Endpointを使用している場合、Microsoft Defenderウイルス対策はパッシブ モードで開始され、機能が低下します。

ヒント

前述のシナリオは、Windows 10とWindows 11にのみ適用されます。 他のバージョンの Windows では、Microsoft 以外のセキュリティ ソフトウェアと共に実行されているMicrosoft Defenderウイルス対策に[対する応答が異なります](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)。

##### Microsoft Defenderウイルス対策がオフになっている場合は、サービス アプリを使用してチェックします。

サービス アプリを開くには、タスク バーから [検索] アイコンを選択し、 *サービス*を検索します。 *service.msc* と入力して、コマンド ラインからアプリを開くこともできます。

Microsoft Defenderウイルス対策に関する情報は、**Windows Defender**&gt;**Operational** のサービス アプリ内に表示されます。 ウイルス対策サービス名は、*ウイルス対策サービスMicrosoft Defender*。

アプリの確認中に、*Microsoft Defenderウイルス対策サービス*が手動に設定されていることがわかりますが、このサービスを手動で開始しようとすると、警告が表示されます。 警告には、*ローカル コンピューター上の Microsoft Defender ウイルス対策サービスが開始され、停止したと表示される場合があります。一部のサービスは、他のサービスやプログラムで使用されていない場合、自動的に停止します。*

この問題は、microsoft 以外のウイルス対策との互換性を維持するために、Microsoft Defenderウイルス対策が自動的にオフになっていることを示します。

##### 詳細なレポートを生成する

現在アクティブなグループ ポリシーに関する詳細なレポートを生成するには、コマンド プロンプトを [ **管理者として実行** ] モードで開き、次のコマンドを入力します。

```console
GPresult.exe /h gpresult.html
```

このコマンドは、 *./gpresult.html*にあるレポートを生成します。 このファイルを開くと、ウイルス対策がオフになっている方法に応じて、次Microsoft Defender結果が表示される場合があります。

###### グループ ポリシーの結果

###### グループ ポリシー (GPO) を使用してドメインまたはローカル レベルでセキュリティ設定を実装する場合、または System Center Configuration Manager (SCCM) を使用してセキュリティ設定を実装する場合

GPResults レポート内の [*Windows コンポーネント/Microsoft Defender ウイルス対策*] という見出しの下に、Microsoft Defenderウイルス対策がオフになっていることを示す次のエントリが表示される場合があります。

- **ポリシー**: Microsoft Defenderウイルス対策をオフにする
- **設定**: 有効
- **GPO の獲得**: Win10-Workstations

###### グループ ポリシー基本設定 (GPP) を使用してセキュリティ設定が実装されている場合

見出しの下にある*レジストリ項目 (キー パス: HKEY\_LOCAL\_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender、値名: DisableAntiSpyware)*、次のようなエントリが表示され、ウイルス対策Microsoft Defenderオフになっていることを示します。

- **DisableAntiSpyware**
- GPO を獲得: Win10-Workstations
- 結果: 成功
- **全般**
- アクション: 更新
- **Properties**
- ハイブ: HKEY\_LOCAL\_MACHINE
- キー パス: SOFTWARE\Policies\Microsoft\Windows Defender
- 値名: DisableAntiSpyware
- 値の種類: REG\_DWORD
- 値データ: 0x1 (1)

###### レジストリ キーを使用してセキュリティ設定が実装されている場合

レポートには、Microsoft Defenderウイルス対策がオフになっていることを示す次のテキストが含まれている場合があります。

>
> レジストリ (regedit.exe)
>
> HKEY\_LOCAL\_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender DisableAntiSpyware (dword) 1 (16 進数)

###### Windows または Windows Server イメージでセキュリティ設定が設定されている場合

想像中の管理者は、セキュリティ ポリシー [DisableAntiSpyware](https://learn.microsoft.com/ja-jp/windows-hardware/customize/desktop/unattend/security-malware-windows-defender-disableantispyware) を、 *GPEdit.exe*、 *LGPO.exe*、またはタスク シーケンス内のレジストリを変更してローカルに設定している可能性があります。 Microsoft Defender ウイルス対策の[信頼されたイメージ識別子を構成](https://learn.microsoft.com/ja-jp/windows-hardware/manufacture/desktop/configure-a-trusted-image-identifier-for-windows-defender)できます。

#### ウイルス対策Microsoft Defender再度有効にする

Microsoft Defenderウイルス対策は、現在アクティブな他のウイルス対策がない場合に自動的にオンになります。 Microsoft 以外のウイルス対策をオフにして、Microsoft Defenderウイルス対策を完全な機能で実行できるようにする必要があります。

警告

`wdboot`の`wdfilter`、`wdnisdrv`、`wdnissvc`、`windefend`、および`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services`の Windows Defender の開始値を編集することを提案するソリューションはサポートされていないため、システムの再イメージ化が強制される可能性があります。

パッシブ モードは、Microsoft Defender for Endpointと Microsoft 以外のウイルス対策を Microsoft Defender ウイルス対策と共に使用する場合に使用できます。 パッシブ モードでは、ウイルス対策Microsoft Defenderファイルをスキャンし、それ自体を更新できますが、パッシブ モードでは脅威を修復しません。 さらに、[エンドポイント データ損失防止 (DLP)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) がデプロイされていない限り、[リアルタイム保護](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-getting-started)による動作監視はパッシブ モードでは使用できません。

[制限付き定期的スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus)と呼ばれるもう 1 つの機能は、Microsoft Defenderウイルス対策が自動的にオフに設定されている場合にエンド ユーザーが使用できます。 この機能を使用すると、Microsoft Defenderウイルス対策は、限られた数の検出を使用して、Microsoft 以外のウイルス対策と共にファイルを定期的にスキャンできます。

重要

限定された定期的なスキャンは、エンタープライズ環境では推奨されません。 このモードでMicrosoft Defenderウイルス対策を実行するときに使用できる検出、管理、およびレポート機能は、アクティブ モードと比較して削減されます。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-np"} -->
## ネットワーク保護に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-np
- Summary: Microsoft Defender for Endpoint のネットワーク保護で発生する誤検知、誤検出漏れ、ネットワーク パフォーマンスの問題をトラブルシューティングします。

この記事では、次のような場合に [、ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)のトラブルシューティング情報を提供します。

- ネットワーク保護は、安全な (誤検知) Web サイトをブロックします
- ネットワーク保護が疑わしいまたは既知の悪意のある Web サイトをブロックできない (偽陰性)

ネットワーク保護で誤検知と偽陰性をトラブルシューティングするには、次の 4 つの手順があります。

1. 前提条件を確認する
2. 監査モードを使用してルールをテストする
3. 指定したルールの除外を追加する (誤検知の場合)
4. サポート ログを送信する

### 前提条件を確認する

ネットワーク保護は、次の条件を持つデバイスで動作します。

- エンドポイントは、バージョン 1709 以降Windows 10 Proまたは Enterprise エディションで実行されています。
- エンドポイントでは、Microsoft Defenderウイルス対策を唯一のウイルス対策保護アプリとして使用しています。 [Microsoft 以外のウイルス対策ソリューションを使用している場合の動作を確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)。
- [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) が有効になっています。
- [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) が有効になっています。
- [クラウド配信の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) が有効になっています。
- [Cloud Protection ネットワーク接続](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus) は機能します。
- 監査モードが有効になっていません。 [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection#group-policy)を使用して、ルールを**無効** (値: **0**) に設定します。

### 監査モードを使用する

監査モードでネットワーク保護を有効にしてから、 [ネットワーク保護デモ サイト](https://smartscreentestratings2.net) にアクセスして機能をテストできます。 すべての Web サイト接続はネットワーク保護によって許可されますが、ネットワーク保護が有効になっている場合にブロックされる接続を示すイベントがログに記録されます。

1. [ネットワーク保護] を **[監査モード]** に設定します。 監査モードではすべての接続が許可されますが、ブロックされるすべての接続がログに記録されるため、ブロックによって問題が発生しているかどうかをテストできます。

    ```PowerShell
    Set-MpPreference -EnableNetworkProtection AuditMode
    ```
2. 問題の原因となっている接続アクティビティを実行します (たとえば、サイトにアクセスしようとしたり、ブロックする IP アドレスに接続したりします)。
3. [ネットワーク保護イベント ログを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#review-network-protection-events-in-windows-event-viewer) して、機能が **[有効]** に設定されている場合に接続がブロックされるかどうかを確認します。

    ネットワーク保護がブロックする必要がある接続をブロックしていない場合は、次のコマンドを実行して、ブロック モードでネットワーク保護を再度有効にし、強制を復元します。

    ```PowerShell
    Set-MpPreference -EnableNetworkProtection Enabled
    ```

### 誤検知または偽陰性を報告する

デモ サイトと監査モードで機能をテストした場合、ネットワーク保護は事前設定されたシナリオでは機能する可能性がありますが、特定の接続では機能しない可能性があります。 この問題を報告するには、[Windows Defender セキュリティ インテリジェンスの Web ベースの送信フォーム](https://www.microsoft.com/wdsi/filesubmission)を使用して、見逃しまたは誤検知を報告してください。 E5 サブスクリプションでは、 [アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)から関連するアラートにリンクすることもできます。

[Microsoft Defender for Endpoint での誤検知と見逃しへの対処](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)を参照してください。

### 除外を追加する

現在の除外オプションは次のとおりです。

1. カスタム許可インジケーターを設定する。
2. IP 除外の使用: `Add-MpPreference -ExclusionIpAddress 192.168.1.1`。
3. プロセス全体を除外します。 詳細については、「[Microsoft Defenderウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」を参照してください。

### ネットワーク パフォーマンスの問題のトラブルシューティング

ネットワーク保護コンポーネントにより、ドメイン コントローラーまたはExchange サーバーへの接続が遅くなる可能性があります。 イベント ID 5783 NETLOGON エラーが表示される場合もあります。 これらのエラーは、デバイスがドメイン コントローラーに接続できないことを意味します。

低速なネットワーク接続またはイベント ID 5783 NETLOGON エラーを修正するには、ネットワーク保護を "ブロック モード" から "[監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-np)" または "無効" に切り替えます。 問題が解決する場合は、ネットワーク保護コンポーネントを一度に 1 つずつ無効にして、問題の原因となるコンポーネントを特定します。

次のコンポーネントを一度に 1 つずつ無効にし、変更後にネットワーク速度をテストします。

1. [Windows Serverでデータグラム処理を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
2. [ネットワーク保護 Perf テレメトリを無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
3. [FTP 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
4. [SSH 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
5. [RDP 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
6. [HTTP 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
7. [SMTP 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
8. [TCP 解析で DNS を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
9. [DNS 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
10. [受信接続のフィルター処理を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)
11. [TLS 解析を無効にする](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference?view=windowsserver2022-ps&preserve-view=true)

前述の各ネットワーク保護コンポーネントを無効にした後もネットワーク パフォーマンスの問題が解決しない場合、問題はネットワーク保護に関連していない可能性があります。 ネットワーク パフォーマンスの問題のその他の原因を探します。

### ファイル送信の診断データを収集する

ネットワーク保護に関する問題を報告すると、問題のトラブルシューティングに役立つ Microsoft サポートチームとエンジニアリング チームの診断データを収集して送信するように求められます。 `MpCmdrun.exe -GetFiles`を実行して診断データを収集して送信すると、`C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab`にデータが保存されます。

詳細な手順については、「[Microsoft Defender ウイルス対策の診断データを収集する](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data)」を参照してください。

### ネットワーク保護に関する接続の問題を解決する (E5 のお客様向け)

ネットワーク保護ではオペレーティング システムのプロキシ設定が表示されないため、ネットワーク保護クライアントが一部の環境でクラウド サービスに到達できない可能性があります。 これらの接続の問題を解決するには、ネットワーク保護がプロキシ構成を認識するように、次のいずれかのレジストリ キーを構成します。 レジストリ キーは、PowerShell、Microsoft Configuration Manager、またはグループ ポリシーを使用して構成できます。

環境で固定プロキシ エンドポイントを使用する場合は、アドレスとポートを設定して、そのプロキシ サーバー経由でトラフィックをルーティングするようにMicrosoft Defenderを構成します。

```powershell
Set-MpPreference -ProxyServer <proxy IP address: Port>
```

---または---

ネットワークが静的プロキシではなく PAC ファイルを介してトラフィックを動的にルーティングする場合は、次のコマンドを使用して、その PAC URL を使用するようにMicrosoft Defenderを構成します。

```powershell
Set-MpPreference -ProxyPacUrl <Proxy PAC url>
```

レジストリ キーは、PowerShell、Microsoft Configuration Manager、またはグループ ポリシーを使用して構成できます。 役立つリソースを次に示します。

- [レジストリ キーの操作](https://learn.microsoft.com/ja-jp/powershell/scripting/samples/working-with-registry-keys)
- [Endpoint Protection 向けカスタム クライアント設定の構成](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-protection-configure-client)
- [グループ ポリシー設定を使用して Endpoint Protection を管理する](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-protection-group-policies)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-onboarding"} -->
## Microsoft Defender for Endpoint の問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding
- Summary: デバイスのオンボード中またはMicrosoft Defender for Endpoint サービスに発生する可能性がある問題のトラブルシューティングを行います。

問題が発生した場合は、Microsoft Defender for Endpointオンボード プロセスのトラブルシューティングが必要になる場合があります。 この記事では、展開ツールの 1 つを使用してデプロイするときに発生する可能性があるオンボードの問題と、デバイスで発生する可能性がある一般的なエラーをトラブルシューティングする詳細な手順について説明します。

オンボード ツールに関する問題のトラブルシューティングを開始する前に、デバイスをサービスにオンボードするための最小要件が満たされているかどうかをチェックすることが重要です。 [デバイスをサービスにオンボードするためのライセンス、ハードウェア、ソフトウェアの要件について説明します](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)。

ヒント

この記事のコンパニオンとして、「[Microsoft Defender for Endpoint セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268087)」を参照してベスト プラクティスを確認し、攻撃面の減少や次世代保護などの重要なツールについて学習します。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268088)」にアクセスできます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows Server 2012 R2 以降

### オンボード ツールに関する問題のトラブルシューティング

オンボード プロセスを完了し、1 時間後に [デバイスの一覧](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines) にデバイスが表示されない場合は、オンボードまたは接続の問題を示している可能性があります。

#### グループ ポリシーを使用してデプロイするときのオンボードのトラブルシューティング

グループ ポリシーを使用したデプロイは、デバイスでオンボード スクリプトを実行することによって行われます。 グループ ポリシー コンソールは、デプロイが成功したかどうかを示しません。

オンボード プロセスを完了し、1 時間後に [\[デバイス\] リスト](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)にデバイスが表示されない場合は、デバイスにスクリプトの出力をチェックできます。 詳細については、「 スクリプトを使用してデプロイするときのオンボードのトラブルシューティング」を参照してください。

スクリプトが正常に完了した場合は、発生する可能性がある追加のエラーに 関するデバイスでのオンボードの問題のトラブルシューティングに 関するページを参照してください。

#### Microsoft Configuration Managerを使用してデプロイするときのオンボードの問題のトラブルシューティング

#### スクリプトを使用してデプロイするときのオンボードのトラブルシューティング

ヒント

Microsoft Configuration Manager バージョン 1606 (2016 年 7 月) 以降では、ローカル スクリプトを使用してデバイスをオンボードする必要がなくなりました。 代わりに、アプリケーションまたはエンドポイント保護ポリシーを使用してオンボード構成ファイルをデプロイできます。 ローカル スクリプトは、少数のデバイスの手動デバイス オンボードに引き続き使用できます。

デプロイは、Configuration Manager コンソールで追跡できます。 デプロイが失敗した場合は、デバイス上のスクリプトの出力をチェックできます。

オンボードが正常に完了したが、1 時間後にデバイスが **[デバイス] リスト** に表示されない場合は、「デバイス のオンボードの問題のトラブルシューティング 」を参照して、発生する可能性のある追加のエラーを確認してください。

**デバイス上のスクリプトの結果を確認します。**

1. [**スタート]** をクリック**し、「イベント ビューアー**」と入力し、**Enter** キーを押します。
2. **Windows ログ**&gt;**Application** に移動します。
3. **WDATPOnboarding** イベント ソースからイベントを探します。

スクリプトが失敗し、イベントがエラーである場合は、次の表のイベント ID をチェックして、問題のトラブルシューティングに役立てることができます。

注:

次のイベント ID は、オンボード スクリプトにのみ固有です。

| イベント ID | エラーの種類 | 解決手順 |
| --- | --- | --- |
| `5` | オフボード データが見つかりましたが、削除できませんでした | レジストリに対するアクセス許可を確認します。具体的には <br>`HKLM\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護`。 |
| `10` | オンボード データをレジストリに書き込むことができませんでした | レジストリに対するアクセス許可を確認します。具体的には <br>`HKLM\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護`。 <br><br> スクリプトが管理者として実行されていることを確認します。 |
| `15` | SENSE サービスを開始できませんでした | サービスの正常性を確認します (`sc query sense` コマンド)。 中間状態 (*'Pending\_Stopped'*, *'Pending\_Running*' ではないことを確認し、(管理者権限で) スクリプトをもう一度実行してみてください。 <br> デバイスがWindows 10実行されていて、バージョン 1607 でコマンドを実行`sc query sense``START_PENDING`が返される場合は、デバイスを再起動します。 デバイスを再起動しても問題が解決しない場合は、KB4015217にアップグレードして、オンボードをもう一度試してください。 |
| `15` | SENSE サービスを開始できませんでした | エラーのメッセージがシステム エラー 577 またはエラー 1058 が発生した場合は、Microsoft Defenderウイルス対策 ELAM ドライバーを有効にする必要があります。手順については、「Microsoft Defenderウイルス対策がポリシーによって無効にされていないことを確認する」を参照してください。 |
| `15` | SENSE サービスを開始できませんでした | SENSE 機能オンデマンド (FoD) がインストールされていない可能性があります。 インストールされているかどうかを判断するには、管理 CMD/PowerShell プロンプトから次のコマンドを入力します。`DISM.EXE /Online /Get-CapabilityInfo /CapabilityName:Microsoft.Windows.Sense.Client~~~~`エラーが返された場合、または状態が "インストール済み" でない場合は、SENSE FoD をインストールする必要があります。 インストール手順については、「[オンデマンドで使用可能な機能: SENSE Client for Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows-hardware/manufacture/desktop/features-on-demand-non-language-fod?view=windows-11&preserve-view=true)」を参照してください。 |
| `30` | スクリプトがサービスの実行を開始するまで待機できませんでした | サービスの起動に時間がかかったか、開始中にエラーが発生した可能性があります。 SENSE に関連するイベントとエラーの詳細については、「 [イベント ビューアーを使用してイベントとエラーを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)する」を参照してください。 |
| `35` | スクリプトが必要なオンボード状態レジストリ値を見つけることができません | SENSE サービスが初めて開始されると、オンボード状態がレジストリの場所に書き込まれます <br>`HKLM\SOFTWARE\Microsoft\Windows 高度な脅威保護\Status`。 <br><br> 数秒後にスクリプトを見つけることができませんでした。 手動でテストし、存在する場合はチェックできます。 SENSE に関連するイベントとエラーの詳細については、「 [イベント ビューアーを使用してイベントとエラーを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)する」を参照してください。 |
| `40` | SENSE サービスのオンボード状態が **1** に設定されていません | SENSE サービスが正しくオンボードできませんでした。 SENSE に関連するイベントとエラーの詳細については、「 [イベント ビューアーを使用してイベントとエラーを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)する」を参照してください。 |
| `65` | 特権が不十分 | 管理者特権でスクリプトをもう一度実行します。 |
| `70` | オフボード スクリプトは、別のorganization用です | SENSE サービスがオンボードされている正しいorganizationのオフボード スクリプトを取得します。 |

#### Microsoft Intuneを使用したオンボードの問題のトラブルシューティング

Microsoft Intuneを使用してエラー コードをチェックし、問題の原因のトラブルシューティングを試みることができます。

Intuneでポリシーを構成していて、デバイスに反映されない場合は、MDM の自動登録を構成する必要がある場合があります。

オンボード中の問題の考えられる原因を理解するには、次の表を使用します。

- エラー コードと OMA-URIs テーブルのMicrosoft Intune
- コンプライアンス違反に関する既知の問題の表
- モバイル デバイス管理 (MDM) イベント ログ テーブル

イベント ログとトラブルシューティング手順が機能しない場合は、ポータルの **[デバイス管理** ] セクションからローカル スクリプトをダウンロードし、管理者特権のコマンド プロンプトで実行します。

##### エラー コードと OMA-URIs をMicrosoft Intuneする

| エラー コード 16 進 | エラー コード 12 月 | エラーの説明 | OMA-URI | 考えられる原因とトラブルシューティングの手順 |
| --- | --- | --- | --- | --- |
| 0x87D1FDE8 | -2016281112 | 修復に失敗しました | オンボード <br> オフボーディング | **考えられる原因:** 間違った BLOB でオンボードまたはオフボードが失敗しました。間違った署名または PreviousOrgIds フィールドがありません。 <br>**トラブルシューティングの手順:**<br><br> [デバイス イベント ログ] セクションの [エージェントのオンボード エラーの表示] セクションでイベント ID を 確認します。 <br><br> 次の表の MDM イベント ログを確認するか、「 [Windows での MDM エラーの診断](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/diagnose-mdm-failures-in-windows-10)」の手順に従います。 |
|  |  |  | オンボード <br> オフボーディング <br><br> SampleSharing | **考えられる原因:** Microsoft Defender for Endpointポリシー レジストリ キーが存在しないか、OMA DM クライアントに書き込むアクセス許可がありません。 <br>**トラブルシューティングの手順:** 次のレジストリ キーが存在することを確認します。 `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護`<br><br> 存在しない場合は、管理者特権でコマンドを開き、キーを追加します。 |
|  |  |  | SenseIsRunning <br> OnboardingState <br><br> Orgid | **考えられる原因:** 読み取り専用プロパティによる修復の試行。 オンボードに失敗しました。 <br>**トラブルシューティングの手順:** 「 デバイスでのオンボードの問題のトラブルシューティング」のトラブルシューティング手順を確認します。 <br><br> 次の表の MDM イベント ログを確認するか、「 [Windows での MDM エラーの診断](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/diagnose-mdm-failures-in-windows-10)」の手順に従います。 |
|  |  |  | すべて | **考えられる原因:**サポートされていない SKU/プラットフォーム (特に Holographic SKU) にMicrosoft Defender for Endpointをデプロイしようとします。 <br> 現在サポートされているプラットフォーム: <br><br> Enterprise、Education、Professional。<br><br> サーバーはサポートされていません。 |
| 0x87D101A9 | -2016345687 | SyncML(425): 送信者が受信者に対して適切なアクセス制御アクセス許可 (ACL) を持っていないため、要求されたコマンドが失敗しました。 | すべて | **考えられる原因:**サポートされていない SKU/プラットフォーム (特に Holographic SKU) にMicrosoft Defender for Endpointをデプロイしようとします。<br> 現在サポートされているプラットフォーム: <br><br> Enterprise、Education、Professional。 |

##### コンプライアンス違反に関する既知の問題

次の表に、コンプライアンス違反の問題と、問題に対処する方法について説明します。

| ケース | 現象 | 考えられる原因とトラブルシューティングの手順 |
| --- | --- | --- |
| `1` | デバイスは SenseIsRunning OMA-URI に準拠しています。 ただし、OrgId、Onboarding、OnboardingState OMA-URI では準拠していません。 | **考えられる原因:** Windows のインストールまたはアップグレード後にユーザーが OOBE に合格したことを確認します。 OOBE オンボード中に完了できませんでしたが、SENSE は既に実行されています。 <br>**トラブルシューティングの手順:** OOBE が完了するまで待ちます。 |
| `2` | デバイスは OrgId、Onboarding、OnboardingState OMA-URI によって準拠していますが、SenseIsRunning OMA-URI では準拠していません。 | **考えられる原因:** Sense サービスのスタートアップの種類が "遅延開始" に設定されています。 これにより、システム起動時に DM セッションが発生したときに、Microsoft Intune サーバーが SenseIsRunning によってデバイスを非準拠として報告することがあります。 <br>**トラブルシューティングの手順:** 問題は 24 時間以内に自動的に修正されます。 |
| `3` | デバイスが非準拠 | **トラブルシューティングの手順:** オンボード ポリシーとオフボード ポリシーが同じデバイスに同時にデプロイされていないことを確認します。 |

##### モバイル デバイス管理 (MDM) イベント ログ

MDM イベント ログを表示して、オンボード中に発生する可能性のある問題のトラブルシューティングを行います。

ログ名: Microsoft\Windows\DeviceManagement-EnterpriseDiagnostics-Provider

チャネル名: 管理

| ID | 重要度 | イベントの説明 | トラブルシューティングの手順 |
| --- | --- | --- | --- |
| 1819 | エラー | Microsoft Defender for Endpoint CSP: ノードの値の設定に失敗しました。 NodeId: (%1)、TokenName: (%2)、結果: (%3)。 | [Windows 10用の累積的な更新プログラム (1607](https://go.microsoft.com/fwlink/?linkid=829760)) をダウンロードします。 |

### デバイスでのオンボードの問題のトラブルシューティング

使用する展開ツールがオンボード プロセスでエラーを示していないが、デバイスが 1 時間以内にデバイスの一覧に表示されない場合は、次の検証トピックを参照して、Microsoft Defender for Endpoint エージェントでエラーが発生した場合にチェックします。

- デバイス イベント ログでエージェントのオンボード エラーを表示する
- 診断データ サービスが有効になっていることを確認する
- サービスが開始するように設定されていることを確認する
- デバイスにインターネット接続があることを確認する
- Microsoft Defenderウイルス対策がポリシーによって無効にされていないことを確認する

#### デバイス イベント ログでエージェントのオンボード エラーを表示する

1. [**スタート]** をクリック**し、「イベント ビューアー**」と入力し、**Enter** キーを押します。
2. **[イベント ビューアー (ローカル)]** ウィンドウで、[**アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**Windows**&gt;**SENSE**] を展開します。

    注:

    SENSE は、Microsoft Defender for Endpoint を動作させる動作センサーを指して使用される内部名です。
3. [ **操作]** を選択してログを読み込みます。
4. [ **操作** ] ウィンドウで、[ **現在のログのフィルター]** をクリックします。
5. [ **フィルター** ] タブの [ **イベント レベル]:** [ **重大]**、[ **警告**]、および **[エラー**] を選択し、[OK] をクリック **します**。

    [Image: イベント ビューアー ログ フィルター]
6. 問題を示すイベントが [ **操作]** ウィンドウに表示されます。 次の表の解決策に基づいて、トラブルシューティングを試みることができます。

    | イベント ID | メッセージ | 解決手順 |
    | --- | --- | --- |
    | `5` | Microsoft Defender for Endpointサービスが*変数*でサーバーに接続できませんでした | デバイスにインターネット アクセスがあることを確認します。 |
    | `6` | Microsoft Defender for Endpoint サービスはオンボードされておらず、オンボード パラメーターが見つかりませんでした。 エラー コード: *変数* | [オンボード スクリプトをもう一度実行します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script)。 |
    | `7` | Microsoft Defender for Endpoint サービスがオンボード パラメーターを読み取れませんでした。 エラー コード: *変数* | デバイスにインターネット アクセスがあることを確認してから、オンボード プロセス全体をもう一度実行します。 |
    | `9` | Microsoft Defender for Endpoint サービスが開始の種類を変更できませんでした。 エラー コード: 変数 | オンボード中にイベントが発生した場合は、再起動してオンボード スクリプトの実行を再試行します。 詳細については、「 [オンボード スクリプトをもう一度実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script)」を参照してください。 オフボード中にイベントが発生した場合は、サポートにお問い合わせください。 |
    | `10` | Microsoft Defender for Endpoint サービスがオンボーディング情報を保持できませんでした。 エラー コード: 変数 | オンボード中にイベントが発生した場合は、オンボード スクリプトの実行を再試行します。 詳細については、「 [オンボード スクリプトをもう一度実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script)」を参照してください。 問題が解決しない場合は、サポートにお問い合わせください。 |
    | `15` | URL: *変数*を使用してコマンド チャネルを開始できないMicrosoft Defender for Endpoint | デバイスにインターネット アクセスがあることを確認します。 |
    | `17` | Microsoft Defender for Endpoint サービスが接続ユーザー エクスペリエンスとテレメトリ サービスの場所を変更できませんでした。 エラー コード: 変数 | [オンボード スクリプトをもう一度実行します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script)。 問題が解決しない場合は、サポートにお問い合わせください。 |
    | `25` | Microsoft Defender for Endpoint サービスがレジストリ内の正常性状態をリセットできませんでした。 エラー コード: *変数* | サポートに問い合わせてください。 |
    | `27` | Windows Defender でMicrosoft Defender for Endpoint モードを有効にできませんでした。 オンボーディング プロセスに失敗しました。 エラー コード: 変数 | サポートに問い合わせてください。 |
    | `29` | オフボーディング パラメーターを読み取れませんでした。 エラーの種類: %1、エラー コード: %2、説明: %3 | デバイスにインターネット アクセスがあることを確認し、オフボーディング プロセス全体をもう一度実行してください。 |
    | `30` | Microsoft Defender for Endpointで $(build.sense.productDisplayName) モードを無効にできませんでした。 エラー コード: %1 | サポートに問い合わせてください。 |
    | `32` | $(build.sense.productDisplayName) サービスは、オフボード プロセス後にそれ自体を停止するように要求できませんでした。 エラー コード: %1 | サービスの開始の種類が手動であることを確認し、デバイスを再起動します。 |
    | `55` | セキュリティで保護された ETW 自動ロガーの作成に失敗しました。 エラー コード: %1 | デバイスを再起動します。 |
    | `63` | 外部サービスの開始の種類を更新しています。 名前: %1、実際の開始の種類: %2、予期される開始の種類: %3、終了コード: %4 | 前述のサービスの開始の種類の変更の原因を特定します。 終了コードが 0 でない場合は、開始の種類を想定した開始型に手動で修正します。 |
    | `64` | 停止した外部サービスを開始します。 名前: %1、終了コード: %2 | イベントが再び表示され続ける場合は、サポートにお問い合わせください。 |
    | `68` | 予期しないサービスの開始の種類です。 サービス名: %1、実際の開始の種類: %2、予期される開始の種類: %3 | 開始の種類の変更の原因を特定します。 前述のサービス開始の種類を修正しました。 |
    | `69` | サービスが停止しています。 サービス名: %1 | 前述のサービスを開始します。 問題が解決しない場合は、サポートにお問い合わせください。 |

デバイスには、Microsoft Defender for Endpoint エージェントが正常に機能するために依存する追加のコンポーネントがあります。 Microsoft Defender for Endpoint エージェント イベント ログにオンボード関連のエラーがない場合は、次の手順に進み、追加のコンポーネントが正しく構成されていることを確認します。

#### 診断データ サービスが有効になっていることを確認する

注:

ビルド 1809 以降Windows 10、Defender for Endpoint EDR サービスは DiagTrack サービスに直接依存しなくなりました。 このサービスが実行されていない場合でも、EDR サイバー証拠をアップロードできます。

デバイスが正しく報告されていない場合は、Windows 診断データ サービスが自動的に開始され、デバイスで実行されていることをチェックする必要がある場合があります。 サービスが他のプログラムまたはユーザー構成の変更によって無効になっている可能性があります。

まず、Windows の起動時にサービスが自動的に開始されるように設定されていることをチェックしてから、サービスが現在実行されていることをチェックする必要があります (そうでない場合は開始します)。

#### サービスが開始するように設定されていることを確認する

**コマンド ラインを使用して、Windows 診断データ サービスのスタートアップの種類をチェックします**。

1. デバイスで管理者特権のコマンド ライン プロンプトを開きます。

    a. [ **スタート]** をクリックし、「 **cmd」**と入力し、 **Enter** キーを押します。

    b. **[コマンド プロンプト]** を右クリックして **[管理者として実行]** を選択します。
2. 次のコマンドを入力して、**Enter キー**を押します。

    ```console
    sc qc diagtrack
    ```

    サービスが有効になっている場合、結果は次のスクリーンショットのようになります。

    [Image: diagtrack の sc クエリ コマンドの結果]

    `START_TYPE`が`AUTO_START`に設定されていない場合は、サービスを自動的に開始するように設定する必要があります。

**コマンド ラインを使用して、Windows 診断データ サービスを自動的に開始するように設定します。**

1. デバイスで管理者特権のコマンド ライン プロンプトを開きます。

    a. [ **スタート]** をクリックし、「 **cmd」**と入力し、 **Enter** キーを押します。

    b. **[コマンド プロンプト]** を右クリックして **[管理者として実行]** を選択します。
2. 次のコマンドを入力して、**Enter キー**を押します。

    ```console
    sc config diagtrack start=auto
    ```
3. 成功のメッセージが表示されます。 次のコマンドを入力して変更を確認し、**Enter キー**を押します。

    ```console
    sc qc diagtrack
    ```
4. サービスを開始します。 コマンド プロンプトで、次のコマンドを入力し、 **Enter** キーを押します。

    ```console
    sc start diagtrack
    ```

#### デバイスにインターネット接続があることを確認する

Microsoft Defender ATP センサーでは、センサー データをレポートし、Microsoft Defender for Endpoint service サービスと通信するために、Microsoft Windows HTTP (WinHTTP) が必要になります。

WinHTTP は、インターネット閲覧プロキシ設定やその他のユーザー コンテキスト アプリケーションとは独立しており、特定の環境で使用できるプロキシ サーバーを検出できる必要があります。

センサーにサービス接続があることを確認するには、「サービス [URL へのクライアント接続の確認](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)」で説明されている手順Microsoft Defender for Endpoint従います。

検証が失敗し、環境でプロキシを使用してインターネットに接続している場合は、「 [プロキシとインターネット接続の設定を構成する」](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet) トピックで説明されている手順に従います。

#### Microsoft Defenderウイルス対策がポリシーによって無効にされていないことを確認する

重要

以下は、2020 年 8 月 (バージョン 4.18.2007.8) 更新プログラムをまだ受け取**っていない**デバイスMicrosoft Defenderウイルス対策に適用されます。

この更新プログラムにより、Microsoft Defender ウイルス対策をシステム ポリシーを使用してクライアント デバイスでオフにすることはできません。

**問題**: Microsoft Defender for Endpoint サービスはオンボード後に開始されません。

**症状**: オンボードは正常に完了しましたが、サービスを開始しようとするとエラー 577 またはエラー 1058 が表示されます。

**解決策**: デバイスがサード パーティのマルウェア対策クライアントを実行している場合、Microsoft Defender for Endpoint エージェントでは、早期起動マルウェア対策 (ELAM) ドライバーを有効にする必要があります。 システム ポリシーによってオフになっていないことを確認する必要があります。

- ポリシーの実装に使用するツールに応じて、次の Windows Defender ポリシーがクリアされていることを確認する必要があります。

    - DisableAntiSpyware
    - DisableAntiVirus

    たとえば、グループ ポリシーでは、次の値のようなエントリは存在しません。

    - `<Key Path="SOFTWARE\Policies\Microsoft\Windows Defender"><KeyValue Value="0" ValueKind="DWord" Name="DisableAntiSpyware"/></Key>`
    - `<Key Path="SOFTWARE\Policies\Microsoft\Windows Defender"><KeyValue Value="0" ValueKind="DWord" Name="DisableAntiVirus"/></Key>`

重要

`disableAntiSpyware`設定は廃止され、2020 年 8 月 (バージョン 4.18.2007.8) 更新プログラムの時点で、Microsoft Defenderウイルス対策のすべてのWindows 10 デバイスでは無視されます。

- ポリシーをクリアした後、オンボード手順をもう一度実行します。
- 前のレジストリ キーの値をチェックして、レジストリ キー `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender`を開くことによって、ポリシーが無効になっていることを確認することもできます。

    [Image: Microsoft Defender ウイルス対策のレジストリ キー]

    注:

    すべての Windows Defender サービス (`wdboot`、 `wdfilter`、 `wdnisdrv`、 `wdnissvc`、 `windefend`) は既定の状態である必要があります。 これらのサービスの起動を変更することはサポートされていないため、システムの再イメージ化が強制される可能性があります。 `WdBoot`と`WdFilter`の既定の構成の例:

    - `<Key Path="SYSTEM\CurrentControlSet\Services\WdBoot"><KeyValue Value="0" ValueKind="DWord" Name="Start"/></Key>`
    - `<Key Path="SYSTEM\CurrentControlSet\Services\WdFilter"><KeyValue Value="0" ValueKind="DWord" Name="Start"/></Key>`

    Microsoft Defenderウイルス対策がパッシブ モードの場合、これらのドライバーは手動 (`0`) に設定されます。

### Windows Server 2016以前のバージョンのWindows Serverでのオンボードの問題のトラブルシューティング。

サーバーのオンボード中に問題が発生した場合は、次の検証手順に従って、考えられる問題に対処してください。

- センサー データをサービスに報告するように Microsoft Monitoring Agent (MMA) がインストールされ、構成されていることを確認する
- サーバー プロキシとインターネット接続の設定が正しく構成されていることを確認する
- [「Windows Server 2016のオンボードと R2 のWindows Server 2012](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#onboard-windows-server-2016-and-windows-server-2012-r2)」を参照してください

また、次のチェックが必要になる場合もあります。

- **タスク マネージャー**の [**プロセス**] タブでMicrosoft Defender for Endpoint サービスが実行されていることを確認します。 例:

    [Image: Microsoft Defender for Endpoint サービスが実行されているプロセス ビュー]
- **イベント ビューアー**&gt;**Applications とサービス ログ**&gt;**Operation Manager** を確認して、エラーがあるかどうかを確認します。
- **[サービス]** で、**Microsoft 監視エージェント**がサーバー上で実行されているかどうかをチェックします。 例えば、

    [Image: サービス]
- **Microsoft Monitoring Agent**&gt;**Azure Log Analytics (OMS)** で、ワークスペースをチェックし、状態が実行中であることを確認します。

    [Image: Microsoft Monitoring Agent のプロパティ]
- ポータルの [デバイス] **リストにデバイス** が反映されていることを確認します。

### 新しく構築されたデバイスのオンボードの確認

オンボードが新しくビルドされたデバイスにデプロイされていても完了していない場合があります。

この記事の手順では、次のシナリオのガイダンスを提供します。

- オンボード パッケージが新しく構築されたデバイスにデプロイされる
- すぐに使用できないエクスペリエンス (OOBE) または最初のユーザー ログオンが完了していないため、センサーが起動しない
- エンド ユーザーが最初のログオンを実行する前にデバイスがオフまたは再起動される
- このシナリオでは、オンボード パッケージがデプロイされていても SENSE サービスは自動的に開始されません

注:

SENSE サービスを次のバージョン以上の Windows バージョンで開始するために、OOBE 後のユーザー ログオンが不要になりました。

- バージョン 1809 以降Windows 10。
- Windows Server 2019 以降。
- Azure Stack HCI OS バージョン 23H2 以降。

 &lt;a name="troubleshoot-onboarding-with-microsoft-endpoint-configuration-manager"

### Microsoft Configuration Managerを使用したオンボードのトラブルシューティング

注:

次の手順は、Microsoft Configuration Managerを使用する場合にのみ関連します。 Microsoft Configuration Managerを使用したオンボードの詳細については、「[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/windows-defender-advanced-threat-protection)」を参照してください。

1. Microsoft Configuration Managerでアプリケーションを作成します。

    [Image: Microsoft Configuration Manager構成-1]
2. [ **アプリケーション情報を手動で指定する] を選択します**。

    [Image: Microsoft Configuration Manager構成-2]
3. アプリケーションに関する情報を指定し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-3]
4. ソフトウェア センターに関する情報を指定し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-4]
5. [ **デプロイの種類]** で、[追加] を選択 **します**。

    [Image: Microsoft Configuration Manager構成-5]
6. [ **デプロイの種類の情報を手動で指定する**] を選択し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-6]
7. デプロイの種類に関する情報を指定し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-7]
8. [ **コンテンツ**&gt;**インストール プログラム** で、 コマンドを指定します: `net start sense`。

    [Image: Microsoft Configuration Manager構成-8]
9. [ **検出方法**] で、[ **規則の構成] を選択してこの展開の種類の存在を検出**し、[ **句の追加**] を選択します。

    [Image: Microsoft Configuration Manager構成-9]
10. 次の検出ルールの詳細を指定し、[ **OK] を選択します**。

    [Image: Microsoft Configuration Manager構成-10]
11. [ **検出方法** ] で[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-11]
12. **[ユーザー エクスペリエンス**] で、次の情報を指定し、[**次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-12]
13. [ **要件]** で、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-13]
14. [ **依存関係]** で、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-14]
15. [ **概要]** で、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-15]
16. [ **完了]** で、[ **閉じる**] を選択します。

    [Image: Microsoft Configuration Manager構成-16]
17. [ **デプロイの種類] で**、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-17]
18. [ **概要]** で、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-18]

    その後、状態が表示されます: [Image: Microsoft Configuration Manager構成-19]
19. [ **完了]** で、[ **閉じる**] を選択します。

    [Image: Microsoft Configuration Manager構成-20]
20. アプリを右クリックして [デプロイ] を選択して、アプリケーションを **デプロイ**できるようになりました。

    [Image: Microsoft Configuration Manager構成-21]
21. [ **全般** ] で、[ **依存関係のコンテンツを自動的に配布する** ] と [ **参照] を選択します**。

    [Image: Microsoft Configuration Manager構成-22]
22. [ **コンテンツ]** で、[ **次へ**] を選択します。 [Image: Microsoft Configuration Manager構成-23]
23. [ **デプロイ設定]** で、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-24]
24. [ **スケジュール]** で、 **使用可能な時間が経過したらできるだけ早く**を選択し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-25]
25. **[ユーザー エクスペリエンス**] **で、[期限またはメンテナンス期間中に変更をコミットする (再起動が必要)]** を選択し、[**次へ**] を選択します。 [Image: Microsoft Configuration Manager構成-26]
26. [ **アラート] で** [ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager構成-27]
27. [ **概要]** で、[ **次へ**] を選択します。 [Image: Microsoft Configuration Manager構成-28]

    その後、状態が表示されます[Image: 。Microsoft Configuration Manager構成-29]
28. [ **完了]** で、[ **閉じる**] を選択します。

    [Image: Microsoft Configuration Manager構成-30]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-onboarding-error-messages"} -->
## オンボーディングの問題とエラーメッセージを解決する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding-error-messages
- Summary: Microsoft Defender for Endpointのセットアップを完了しているときに、オンボードの問題とエラー メッセージのトラブルシューティングを行います。

このページでは、Microsoft Defender for Endpoint サービスの設定時に発生する可能性がある問題のトラブルシューティングの詳細な手順について説明します。

エラー メッセージが表示された場合は、Defender ポータルに問題の詳細な説明が表示され、関連するリンクが提供されます。

### サブスクリプションが見つかりません

Defender ポータルにアクセスしているときに、"サブスクリプションが見つかりません" というエラー メッセージが表示される場合は、Microsoft Defender ポータルへのサインインに使用したMicrosoft Entra IDにエンドポイントのDefenderのライセンスがないことを意味します。

考えられる理由:

- Windows E5 ライセンスと Office E5 ライセンスは、別のライセンスです。
- ライセンスは購入されましたが、このMicrosoft Entra インスタンスにプロビジョニングされていません。
    - ライセンス プロビジョニングの問題である可能性があります。
    - サービスへの認証に使用されたものとは異なるMicrosoft Entra IDに、誤ってライセンスをプロビジョニングした可能性があります。

どちらの場合も、Microsoftのサポートには[General Microsoft Defender for Endpoint Support](https://engagecenter.microsoft.com/)または[Volume Licensing support](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/licenses/contact-vl-support)に連絡してください。

[Image: [サブスクリプションが見つかりません] ページ]

### サブスクリプションの有効期限が切れています

Defender ポータルにアクセスしているときに、**サブスクリプションの有効期限が切れた**というメッセージが表示された場合は、オンライン サービス サブスクリプションの有効期限が切れています。 Microsoft Defender for Endpointサブスクリプションは、他のオンライン サービス サブスクリプションと同様に有効期限があります。

ライセンスの更新または延長は、いつでも選択できます。 有効期限が切れた後にポータルにアクセスすると、"サブスクリプションの有効期限が切れています" というメッセージが表示されます。メッセージには、サブスクリプションを更新しないことを選択した場合に備えて、デバイスのオフボード パッケージをダウンロードするオプションが含まれています。

注:

セキュリティ上の理由から、Offboard デバイスに使用されるパッケージは、ダウンロード日の 7 日後に期限切れになります。 デバイスに送信された期限切れのオフボーディング パッケージは拒否されます。 オフボーディング パッケージをダウンロードすると、パッケージの有効期限が通知され、その有効期限はパッケージ名にも含まれます。

[Image: サブスクリプションの有効期限が切れた通知メッセージ]

### ポータルにアクセスする権限がありません

"ポータルにアクセスする権限がありません" というメッセージが表示される場合は、Microsoft Defender ポータルへのアクセス権が付与されていない可能性が最も高くなります。 Defender for Endpoint は、セキュリティ監視、インシデント調査、対応製品であり、そのため、organizationのセキュリティ チームによってアクセスが制限され、制御されます。 詳細については、「 [**ポータルへのユーザー アクセスの割り当て**](https://learn.microsoft.com/ja-jp/windows/threat-protection/windows-defender-atp/assign-portal-access-windows-defender-advanced-threat-protection)」を参照してください。

[Image: アクセスが許可されていない通知メッセージ]

### 現在、ポータルの一部のセクションではデータを使用できません

ポータル ダッシュボードやその他のセクションに "データは現在使用できません" などのエラー メッセージが表示される場合は、サブドメインを許可する必要がある場合があります。

[Image: データ利用不可の通知メッセージ]

Web ブラウザーで、 `security.windows.com` とその下にあるすべてのサブドメインを許可する必要があります。 たとえば、「 `*.security.windows.com` 」のように入力します。

### ポータル通信に関する問題

ポータルへのアクセス、データの不足、またはポータルの一部へのアクセスの制限に関する問題が発生した場合は、承認されたユーザーのブラウザーから次の URL にアクセスできることを確認する必要があります。

- `*.blob.core.windows.net`
- `crl.microsoft.com`
- `https://*.microsoftonline-p.com`
- `https://*.security.microsoft.com`
- `https://automatediracs-eus-prd.security.microsoft.com`
- `https://login.microsoftonline.com`
- `https://login.windows.net`
- `https://onboardingpackagescusprd.blob.core.windows.net`
- `https://secure.aadcdn.microsoftonline-p.com`
- `https://security.microsoft.com`
- `https://static2.sharepointonline.com`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-performance-issues"} -->
## パフォーマンスに関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-performance-issues
- Summary: Microsoft Defender for Endpointのリアルタイム保護サービスに関連する CPU 使用率の高いトラブルシューティング。

お使いのシステムで、Microsoft Defender ウイルス対策 (マルウェア対策サービス実行可能ファイル、MsMpEng.exe、Microsoft Defenderウイルス対策) に関連する CPU 使用率またはパフォーマンスの問題が高い場合。

管理者は、これらの問題を自分でトラブルシューティングすることもできます。

まず、他のソフトウェアが問題を引き起こしている場合は、チェックすることをお勧めします。 ウイルス対策の除外に関する既知の問題については、「ベンダーに問い合わせてください」を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

### Microsoft Defender ウイルス対策による CPU 使用率が高くなる一般的な理由

| 理由 | ソリューション |
| --- | --- |
| 1. **署名されていないバイナリ** (`.exe`、 `.dll`など) バイナリ（`.exe`、`.dll`など）が起動されるたびに、そのバイナリにデジタル署名がない場合、Microsoft Defender Antivirus はリアルタイム保護スキャンを開始します。また、スケジュールされたスキャンまたはオンデマンド スキャンの実行時にもスキャンが開始されます。 | 内部 PKI を使用してバイナリに署名することを検討する必要があります。 および/または、ベンダーに連絡してバイナリに署名してもらえるようにする。 そして、インジケーターに証明書を追加 [する – 証明書 - 許可](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)ソフトウェア ベンダーは、 [誤検知を最小限に抑えるために、業界との提携](https://www.microsoft.com/security/blog/2018/08/16/partnering-with-the-industry-to-minimize-false-positives/)に関するさまざまなガイドラインに従うことをお勧めします。 ソフトウェア ベンダーまたはソフトウェア開発者は、[Microsoft セキュリティ インテリジェンス ポータル](https://www.microsoft.com/wdsi/filesubmission?persona=SoftwareDeveloper)でアプリケーション、サービス、またはスクリプトを送信できます。回避策として、次の手順を実行できます。 1. (推奨) .exe と dll には [指標 - ファイル ハッシュ - 許可](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file) を使用します 2. (代替) [ウイルス対策の除外を追加する (プロセス+パス)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)。 |
| 2. **HTA、CHM、およびさまざまなファイルをデータベースとして使用する**。 ウイルス対策Microsoft Defender複雑なファイル形式を抽出またはスキャンする必要がある場合は、CPU 使用率が高くなる可能性があります。 | 情報を保存してクエリを実行する必要がある場合は、実際のデータベースの使用に切り替えることを検討してください。 回避策として、 [ウイルス対策の除外 (プロセス +パス)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) を追加します。 |
| 3. **スクリプトでの難読化の使用**。 スクリプトを難読化する場合は、スクリプトに悪意のあるペイロードが含まれているかどうかをチェックするために、ウイルス対策Microsoft Defender、スキャン中に CPU 使用率を増やすことができます。 | スクリプトの難読化は、必要な場合にのみ使用します。回避策として、 [ウイルス対策の除外 (プロセス +パス)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) を追加します。 |
| 4. **イメージをシールする前に、Microsoft Defenderウイルス対策キャッシュの終了を許可しません**。 | 非永続的イメージの場合など、VDI イメージを作成する場合は、イメージがシールされる前にキャッシュメンテナンスが完了していることを確認してください。  詳細については、「[リモート デスクトップまたは仮想デスクトップ インフラストラクチャ環境でMicrosoft Defenderウイルス対策を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus)」を参照してください。 |
| 5. **スペルミスのある除外項目**。 | パスベースの除外を検証するには、 `MpCmdRun.exe -CheckExclusion -Path <PathAndFile or Path>` を使用します。 詳細については、「 [MpCmdRun を使用してファイルまたはフォルダーが除外されているかどうかを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure#verify-whether-a-file-or-folder-is-excluded-by-using-mpcmdrun)する」を参照してください。 |
| 6. **パス除外が追加されると、フローのスキャンに機能します**。 動作監視 (BM) とネットワーク リアルタイム検査 (NRI) は、引き続きパフォーマンスの問題を引き起こす可能性があります。 | 回避策として、次の手順を実行します。 1. (推奨) .exe ファイルおよび .dll ファイルには、[インジケーター - ファイル ハッシュ - 許可](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file) または [インジケーター - 証明書 - 許可](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates) を使用します。 2. (代替) [ウイルス対策の除外を追加する (プロセス+パス)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)。 |
| 7. **ファイル ハッシュ計算**。 ファイル [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)に使用されるファイル ハッシュ計算を有効にすると、パフォーマンスのオーバーヘッドが増えます。 たとえば、ネットワーク共有からローカル デバイス (特に VPN 接続経由) に大きなファイルをコピーすると、デバイスのパフォーマンスに影響する可能性があります。 | ここで、セキュリティを強化するか、CPU 使用率を減らすかをリーダーシップ チームが決定する必要があります。 考えられる解決策の 1 つは、ファイル ハッシュ計算機能を無効にすることです。 **コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;&gt; に移動し、ファイル ハッシュ計算機能を有効にします。 **注**: インジケーター - ファイル ハッシュ機能を有効にするには、この機能をアクティブにする必要があります。 |

#### どのコンポーネントが CPU 使用率の向上に寄与している可能性があるかを判断するのに役立ちます

| コンポーネント | ソリューション |
| --- | --- |
| リアルタイム保護（RTP）のスキャン | [トラブルシューティング モードを](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)使用して[、改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-troubleshoot)をオフにすることができます。 改ざん防止がオフになると、"リアルタイム保護" を一時的にオフにして除外することができます。前のセクション「Microsoft Defender ウイルス対策による CPU 使用率が向上する一般的な理由」を参照してください。 |
| スケジュールされたスキャン | 既定のスケジュールされたスキャン設定を確認する**一般的なスケジュールされたスキャン設定**。- スケジュールされたスキャンの CPU 優先度を低く構成します (スケジュールされたスキャンに低い CPU 優先度を使用します)。 通常のスキャンの Windows のスレッド優先度には、 `8` (下位) と `9` (高) の 2 つの値があります。 これを `enabled` に設定すると、スケジュールされたスキャン スレッドの優先順位を `9` から `8` に下げ、他のアプリケーション スレッドをより高い優先順位で実行できるため、ウイルス対策Microsoft Defenderよりも CPU 時間が長くなります。 - スキャン中の CPU 使用率の最大割合 (スキャンあたりの CPU 使用率の制限) を指定します。 `50` は既定の設定です。 `20` または `30`に下げることが可能です。 変更制御ウィンドウがある場合、使用できる CPU の量を変更すると、スキャンに時間がかかります。 - スケジュールされたスキャンは、コンピューターがオンになっているが、 `ScanOnlyIfIdle` を `Not configured` に設定して使用していない場合にのみ開始します (既定で有効になっています)。 マシンがアイドル状態である必要があります。つまり、デバイス全体の CPU 使用率が 80% を下回る必要があります。 **毎日のクイック スキャン設定**- `Specify the interval to run quick scans per day` を `Not configured` に設定します (次のクイック スキャンが実行されるまでの経過時間 - 0 から 24 時間)- `Specify the time for a daily quick scan (Run daily quick scan at)` を `12 PM`に設定します。 **週単位のスケジュールされたスキャン (クイックまたはフル) 設定を実行する**- スケジュールされたスキャンに使用するスキャンの種類を指定します ( `Scan type` を `Not configured`に設定します)。 - スケジュールされたスキャンを実行する時刻を指定します ( `Day of week to run scheduled scan` を `Not configured`に設定します)。 - スケジュールされたスキャンを実行する曜日を指定します ( `Time of day to run a scheduled scan` を `Not configured`に設定します)。 |
| セキュリティ インテリジェンスの更新後にスキャンします。 | 既定では、Microsoft Defenderウイルス対策は、最適な保護のためにセキュリティ インテリジェンスの更新後にスキャンされます。 スケジュールされたスキャンが有効になっている場合は、スケジュール外で実行されるスキャンがあると考える場合があります。 ここで、セキュリティを強化するか、CPU 使用率を減らすかをリーダーシップ チームが決定する必要があります。 回避策として、グループ ポリシー (または MDM などの別の管理ツール) で、**[コンピューターの構成]**&gt;\**[管理用テンプレート]**&gt;\**[Microsoft Defender Antivirus]**&gt;\**[セキュリティ インテリジェンスの更新]** に移動し、**[セキュリティ インテリジェンスの更新後にスキャンを有効にする]** を `Disabled` に設定します。 |
| 他のセキュリティ ソフトウェアとの競合 | ウイルス対策、EDR、DLP、エンドポイント特権管理、VPN などの Microsoft 以外のセキュリティ ソフトウェアがある場合は、そのソフトウェアを Microsoft Defender ウイルス対策の除外 (パス + プロセス) に追加します。その逆も同様です。 Microsoft Defenderウイルス対策バイナリの一覧を取得するには、「[Defender for Endpoint サービスとの接続を確保するようにネットワーク環境を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)」を参照してください。 |
| 多数のファイルまたはフォルダーをスキャンする | .iso、.vhdx などの大きなファイルがあり、ユーザー プロファイル (デスクトップ、ダウンロード、ドキュメントなど) に配置されていて、そのプロファイルがオフライン Files (CSC) や OneDrive (または同様の製品) などのネットワーク共有にリダイレクトされている場合、スキャンの実行に時間がかかる場合があります。 これは、デバイスにローカルに保存されているファイルよりも待機時間が長いネットワークをスキャンしているためです。プロファイルに.iso/.vhd/.vhdx などが必要ない場合は、ネットワーク共有 (マップされたドライブ、UNC 共有、smb 共有) に配置されていない別のフォルダーに移動します。 |

### Microsoft Defender ウイルス対策で CPU 使用率が高くなる原因

proa\ctive の手順が完了したら、何がトリガーされ、CPU 使用率が高くなっているかを特定できます。

| # | CPU 使用率の高いトリガーとなるものを絞り込むのに役立つツール | 注釈 |
| --- | --- | --- |
| 1 | [Microsoft Defender Antivirus の診断データを収集する](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data) | Microsoft Defender ウイルス対策の問題をトラブルシューティングする際に常に含める Microsoft Defender ウイルス対策の診断データ |
| 2 | [Microsoft Defender ウイルス対策のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus) | Microsoft Defenderウイルス対策に関連するパフォーマンス固有の問題については、「Microsoft Defender ウイルス対策のパフォーマンス アナライザー」を参照してください。 これにより、データ収集を実行し、データを解析することができます。この場合は理解が容易です。 **注**: このデータを収集するときに、問題が再現されていることを確認してください。 |
| 3 | [プロセス モニター Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon) | 何らかの理由で、Microsoft Defenderウイルス対策パフォーマンス アナライザーで CPU 使用率が高くなる原因を絞り込む必要がある詳細が提供されない場合は、Process Monitor (ProcMon) を使用できます。 ヒント: 5 ~ 10 分間収集できます。 **注**: このデータを収集するときに、問題が再現されていることを確認してください。 |
| 4 | [WPRUI Microsoft Defenderウイルス対策のパフォーマンスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-wprui) | より高度なトラブルシューティングを行うには、Windows パフォーマンス レコーダー UI (WPRUI) または Windows パフォーマンス レコーダー (WPR) を利用できます。 このトレースの詳細のため、最大 3 分から 5 分に制限する必要があることに注意してください。 このデータを収集するときに、問題がアクティブに発生していることを確認します。 |

### ウイルス対策製品に関する既知の問題をベンダーに確認する

システムのパフォーマンスに影響を与えるソフトウェアを簡単に特定できる場合は、ソフトウェア ベンダーのサポート情報またはサポート センターにアクセスしてください。 ウイルス対策製品に関する既知の問題があるかどうかを確認します。 必要に応じて、サポート チケットを開き、発行するように依頼できます。

ソフトウェア ベンダーは、 [誤検知を最小限に抑えるために、業界との提携](https://www.microsoft.com/security/blog/2018/08/16/partnering-with-the-industry-to-minimize-false-positives/)に関するさまざまなガイドラインに従うことをお勧めします。 ベンダーは、[Microsoft セキュリティ インテリジェンス ポータル](https://www.microsoft.com/wdsi/filesubmission?persona=SoftwareDeveloper)からソフトウェアを送信できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-remotely-with-client-analyzer"} -->
## ライブ応答を使用してリモート MDE クライアント アナライザー トレースを実行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-remotely-with-client-analyzer
- Summary: ライブ応答を介して Windows デバイス上MDEクライアント アナライザー トレースを開始および停止するための詳細なガイドライン。

[ライブ応答をサポートする Windows デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#supported-operating-systems)では、デバイスにサインインせずにリモート トレース収集を開始および停止できます。 この機能は、次のシナリオで使用できます。

- 問題は、ユーザーがサインアウトされている場合にのみ発生します。
- 問題が発生する特定の環境は制限されています。 ログ収集の直接ユーザー操作はできません。

この記事の残りの部分では、ライブ応答を使用して、サポートされているデバイスでMDE Client Analyzer をリモートで実行する方法について説明します。

### 前提条件

- Microsoft Defender for Endpointでライブ応答が有効になっていることを確認します。 手順については、「 [ライブ応答のその他の要件](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#other-requirements)」を参照してください。
- https://aka.ms/BetamdeanalyzerからMDE Client Analyzer の最新バージョンをダウンロードします。

### 手順 1: ライブ応答ライブラリにFilesをアップロードする

[次の必須ファイルをライブ応答ライブラリにアップロード](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#to-upload-a-file-in-the-library)します。

- `MDEClientAnalyzerPreview.zip`
- `Tools` の`MDEClientAnalyzerPreview.zip`フォルダーから抽出された次のファイル。
    - `MDELiveAnalyzer.ps1`
    - `MDELiveAnalyzerPerf.ps1`

シナリオ固有のトラブルシューティング用のその他のスクリプトは、 `Tools` フォルダーでも使用できます。

- `MDELiveAnalyzerAppCompat.ps1`
- `MDELiveAnalyzerAV.psl`
- `MDELiveAnalyzerNet.ps1`

### 手順 2: MDE クライアント アナライザーをデバイスにデプロイする

[デバイスでライブ応答セッションを開始](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response#initiate-a-live-response-session-on-a-device) し、セッションで次のコマンドを実行します。

```dos
putfile MDEClientAnalyzerPreview.zip
```

コマンド出力は次のようになります。

```dos
The file was uploaded to the device.
Path: C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\MDEClientAnalyzerPreview.zip
```

ヒント

新しいバージョンのパッケージをアップロードする場合は、 `-overwrite` スイッチを `putfile` コマンドに追加します。

### 手順 3: デバイスでトレース収集を開始する

ライブ応答セッションで、次のコマンドを実行してバックグラウンド トレースを開始します。

```dos
run MDELiveAnalyzerPerf.ps1&
```

コマンド出力は次のようになります。

```dos
[afb7f18a-8ad2-3b95-8eb3-6819159e253d]   (Just created)   Run MDELiveAnalyzerPerf.ps1&
```

重要

- セッション管理のために返された GUID 値を記録します。 この値は、後の手順で使用します。 この値は、 `&` 命令でスクリプトを呼び出すときに返されます。
- 特定のシナリオに合わせてスクリプト名を調整します。 たとえば、ネットワーク関連のトラブルシューティング シナリオに `MDELiveAnalyzerNet.ps1` を使用します。
- 次の手順に進む前に、アナライザーがトレースを開始したことを確認するため、数分待ってください。

トレースが正常に開始されたことを確認するには、次のいずれかの手順を実行します。

- 次の`WPR_initiated_sense_sense.etl` コマンドを使用して、ライブ応答セッションに`fileinfo` ファイルが存在することを確認します。

    ```dos
    fileinfo C:\Windows\Temp\WPR_initiated_Sense_Sense.etl
    ```

    出力は次のようになります。

    ```dos
    {
      "C:\Windows\Temp\WPR_initiated_Sense_Sense.etl": {
        "error": O
        "path": "C:\Windows\Temp\WPR_initiated Sense Sense.etl",
        "size": 5373952,
        "downloaded" : false,
        "created": "2021-11-30 19:36:59",
        "modified": "2021-11-30 19:39:40",
        "mime type" : "application/octet-stream
        "compressed" : false,
        "executable_type": 0,
        "vendor": "",
        "directory_types": [
          "Temporary",
          "System"
        ],
        "read only": false,
        "hidden" : false,
        "3ha256": "f5ede3a2d3af8e125f8d238c4b3de80baa1ec4629887ef84e3e5b94b6925f9f9",
        "sha1": "50ff8c34e526b37e7c46c47b730e1dc29f23b9e5"
        "md5": "7def8ffbe58d6fcafb91a91fe2c338fa"
        "packed" : null,
        "ms verified" : false,
        "last access error": O,
        "last raw access error
        "file state": O,
        "file state display": [
          "Default"
        ],
        "digital signature" : null
    ...
    ```
- 次のスクリーンショットに示すように、 **パフォーマンス モニター** ( `perfmon.exe`を実行) を使用して **WPR\_initiated\_Sense\_Senseがデバイス** 上の **データ コレクター セット**&gt;**Event Trace セッション** で実行されていることを確認します。

    [Image: パフォーマンス モニターで実行されているWPR_initiated_Sense_Senseのスクリーンショット。]

### 手順 4: デバイスで問題を再現する

トレースの実行中にデバイスで問題をトリガーする手順を実行します。

### 手順 5: デバイスでのトレース収集を停止する

問題を再現した後、ライブ セッションで次のコマンドを実行して、デバイス上のトレース収集を停止します。

```dos
Run MDELiveAnalyzer.ps1
```

出力は次のようになります。

```dos
Transcript started, output file is C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Temp\PSScriptOutputs\PSScript_Transcript_{0D5EC-4812-2A6A-81EC-C369F458}.txt
MDEClientAnalyzer EULA Accepted
Another non-interactive trace is already running... stopping log collection and exiting.
```

次の コマンドの`fg` の GUID 値を使用して、手順 3 の前のトレース 収集スクリプトをライブ セッションのフォアグラウンドに移動します。 例:

```dos
fg afb7f18a-8ad2-3b95-8eb3-6819159e253d
```

出力は次のようになります。

```dos
Transcript started, output file is C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Temp\PSScriptOutputs\PSScript_Transcript_{afb7f18a-8ad2-3b95-8eb3-6819159e253d}.txt
MDEClientAnalyzer EULA Accepted
2025-11-30 21:36:21Z [Informational] EDRCloud CnC 130017: Test connection to the Microsoft Defender for (CnC) cloud service URLs completed successfully. N/A
2025-11-30 21:36:21Z [Informational] EDRCloud Cyber 130018: Test connection to the Microsoft Defender for Endpoint (Cyber) cloud service URLs completed successfully. N/A
2025-11-30 21:36:21Z [Informational] EDRCloud AutoIR 130019: Test connection to the Microsoft Defender for Endpoint (AutoIR) cloud service URLs completed successfully. N/A
2025-11-30 21:36:21Z [Informational] AVCloud SampleUpload 130020: Test connection to the Microsoft Defender for Endpoint (SampleUpload) cloud service URLs completed successfully. N/A
2025-11-30 21:36:21Z [Informational] EDRCloud MdeConfigMgr 130021: Test connection to the Microsoft Defender for Endpoint (MdeConfigMgr) cloud service URLs completed successfully. N/A
2025-11-30 21:36:22Z [Informational] AVCloud 130011: Test connection to the Microsoft Defender Antivirus cloud service completed successfully. N/A
2025-11-30 21:36:22Z [Informational] AVCloud 130012: Current network connection is not metered. N/A
Running MpCmdRun -GetFiles...
Stopping any running WPR trace profiles
Stopping any running perfmon trace profiles
WARNING: Trace started... Note that you can stop this non-interactive mode by running 'MDEClientAnalyzer.cmd' from another window or session
Remaining seconds: 3599
Remaining seconds: 3272
Remaining seconds: 3271
Stop event was triggered!
Remaining seconds: 3270
Stopping any running trace profiles
Stopping and merging Defender Antivirus traces if running
Running MpCmdRun -GetFiles...
VERBOSE: Performing the operation "Copy File" on target "Item: C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab Destination: C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\MDEClientAnalyzerResult\DefenderAV\MpSupportFiles.cab".
2025-11-30 21:46:29Z [Informational] CertRevocation 130010: Certificate validation for the Defender for Endpoint cloud service completed successfully. N/A
Evaluating cloud platform metadata...
Evaluating sensor condition...
Compressing results directory...
Result is available at C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\MDEClientAnalyzerResult.zip".
```

### 手順 6: デバイスからトレース結果をダウンロードする

デバイスから結果を取得するには、ライブ セッションで次の `getfile` コマンドを実行します。

```dos
getfile "C:\ProgramData\Microsoft\Windows Defender Advanced Threat Protection\Downloads\MDECA\MDEClientAnalyzerResult.zip"
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-security-config-mgt"} -->
## Microsoft Defender for Endpoint のセキュリティ管理に関連するオンボーディングの問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-security-config-mgt
- Summary: Microsoft Defender for Endpointの Security Management を使用したデバイスのオンボード中に発生する可能性がある問題のトラブルシューティングを行います。

Microsoft Defender for Endpointのセキュリティ管理は、Microsoft Intuneによって管理されていないデバイスがセキュリティ構成を受け取る機能です。

- Microsoft Defender for Endpointのセキュリティ管理の詳細については、「Microsoft Intune[を使用してデバイスのMicrosoft Defender for Endpointを管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)」を参照してください。
- Microsoft Defender for Endpoint のセキュリティ管理のオンボード手順については、[Microsoft Defender for Endpoint のセキュリティ構成管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)を参照してください。
- クライアント アナライザーの詳細については、「Microsoft Defender for Endpoint [Client Analyzer を使用したセンサーの正常性のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)」を参照してください。

### Windows でクライアント アナライザー Microsoft Defender for Endpoint実行する

オンボーディング フローのセキュリティ管理を完了できないエンドポイントでクライアント アナライザー Microsoft Defender for Endpoint実行することを検討してください。 クライアント アナライザーの詳細については、「Microsoft Defender for Endpoint [Client Analyzer を使用したセンサーの正常性のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)」を参照してください。

Client Analyzer 出力ファイル (MDE Client Analyzer Results.htm) では、主要なトラブルシューティング情報を提供できます。

- **一般的なデバイスの詳細** セクションで、デバイス OS が Microsoft Defender for Endpoint のオンボーディング フローにおけるセキュリティ管理の対象範囲に含まれていることを確認します
- デバイス**構成管理の詳細**のMicrosoft Entra IDにデバイスが表示されることを確認します

    [Image: クライアント アナライザーの結果]

レポートの **[詳細な結果** ] セクションでは、クライアント アナライザーも実用的なガイダンスを提供します。

ヒント

レポートの [詳細な結果] セクションに "エラー" が含まれていないことを確認し、すべての "警告" メッセージを確認してください。

### 一般的なトラブルシューティング

Microsoft Entra IDまたはIntune管理センターでオンボードされたデバイスを特定できず、登録中にエラーが発生しなかった場合は、レジストリ キーを確認`Computer\\HKEY\_LOCAL\_MACHINE\\SOFTWARE\\Microsoft\\SenseCM\\EnrollmentStatus`、追加のトラブルシューティング情報を提供できます。

[Image: 登録状態を表示するページ]

次の表に、エラーに対処するために試す/チェックする方法に関するエラーと指示を示します。 エラーのリストは完全なものではなく、過去に顧客が遭遇した典型的なエラーやよくあるエラーに基づいている点にご注意ください。

| エラー コード | 登録の状態 | 管理者アクション |
| --- | --- | --- |
| `5-7`、`9`、`11-12`、`26-33` | 一般的なエラー | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、セキュリティ構成管理フローにエラーが発生しました。 これは、デバイスが[Microsoft Defender for Endpoint管理チャネルの前提条件を](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)満たしていない可能性があります。 デバイスで [MDE Client Analyzer (プレビュー)](https://aka.ms/MDEClientAnalyzerPreview) を実行すると、問題の根本原因を特定するのに役立ちます。 それでも問題が解決しない場合は、サポートにお問い合わせください。 |
| `8`、`44` | Microsoft Intune構成の問題 | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、Microsoft Intuneは、Microsoft Defender for Endpointセキュリティ構成を許可するように管理 センターを介して構成されていません。 [Microsoft Intune テナントが構成されていて、機能がオン](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration#configure-your-tenant-to-support-microsoft-defender-for-endpoint-security-configuration-management)になっていることを確認します。 |
| `13-14`、`20`、`24`、`25` | 接続の問題 | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、セキュリティ構成管理フローにエラーが発生しました。これは、接続の問題が原因である可能性があります。 [Microsoft Entra IDエンドポイントとMicrosoft Intune エンドポイント](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration#connectivity-requirements)がファイアウォールで開かれていることを確認します。 |
| `10`、`42` | 一般的なハイブリッド結合エラー | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、セキュリティ構成管理フローにエラーが発生し、OS がハイブリッド参加を実行できませんでした。 OS レベルのハイブリッド参加の失敗のトラブルシューティングについては、[Microsoft Entra ハイブリッド参加済みデバイスのトラブルシューティング](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/troubleshoot-hybrid-join-windows-current)を参照してください。 |
| `15` | テナントの不一致 | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、Microsoft Defender for Endpoint のテナント ID が Microsoft Entra テナント ID と一致しないため、セキュリティ構成管理フローでエラーが発生しました。 Defender for Endpoint テナントのMicrosoft Entraテナント ID が、ドメインの SCP エントリのテナント ID と一致していることを確認します。 詳細については、「[Microsoft Defender for Endpointのセキュリティ管理に関連するオンボードの問題のトラブルシューティング」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-security-config-mgt)。 |
| `16`、`17` | ハイブリッド エラー - サービス接続ポイント | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、サービス接続ポイント (SCP) レコードが正しく構成されておらず、デバイスをMicrosoft Entra IDに参加できませんでした。 これは、エンタープライズ DRS に参加するように SCP が構成されていることが原因である可能性があります。 SCP レコードが Microsoft Entra ID を指し、SCP がベスト プラクティスに従って構成されていることを確認します。 詳細については、「 [サービス接続ポイントの構成](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/hybrid-azuread-join-manual#configure-a-service-connection-point)」を参照してください。 |
| `18` | 証明書エラー | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、デバイス証明書エラーのため、セキュリティ構成管理フローにエラーが発生しました。 デバイス証明書は、別のテナントに属しています。 [信頼された証明書プロファイル](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/certificates-trusted-root#create-trusted-certificate-profiles)を作成するときにベスト プラクティスに従っていることを確認します。 |
| `36` , `37` | Microsoft Entra Connect の構成ミス | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、Microsoft Entra Connect の構成ミスが原因で、セキュリティ構成管理フローにエラーが発生しました。 デバイスがMicrosoft Entra IDへの登録を妨げているものを特定するには、[デバイス登録トラブルシューティング ツール](https://github.com/Azure-Samples/DSRegTool)の実行を検討してください。 R2 Windows Server 2012については、[専用のトラブルシューティング手順を実行します](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/troubleshoot-hybrid-join-windows-legacy)。 |
| `38`、`41` | DNS エラー | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、DNS エラーのため、セキュリティ構成管理フローにエラーが発生しました。 デバイスのインターネット接続や DNS 設定を確認します。 無効な DNS 設定がワークステーション側にある可能性があります。 Active Directory では、ドメイン DNS を使用して (ルーターのアドレスではなく) 正常に動作する必要があります。 詳細については、「[Microsoft Defender for Endpointのセキュリティ管理に関連するオンボードの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-security-config-mgt)」を参照してください。 |
| `40` | クロック同期の問題 | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、セキュリティ構成管理フローにエラーが発生しました。 クロックが正しく設定され、エラーが発生したデバイスで同期されていることを確認します。 |
| `43` | MDEとConfigMgr | デバイスは、Configuration ManagerとMicrosoft Defender for Endpointを使用して管理されます。 両方のチャネルを介してポリシーを制御すると、競合や望ましくない結果が発生する可能性があります。 これを回避するには、エンドポイント セキュリティ ポリシーを 1 つのコントロール プレーンに分離する必要があります。 |
| `2` | デバイスは登録されておらず、一度も登録されたことがありません | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、Defender for Endpoint によって管理されるように登録されていません。 詳細については、「[Microsoft Defender for Endpointの構成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration?pivots=mdssc-preview)」を参照してください。 |
| `4` | デバイスは SCCM エージェントによって管理されています | デバイスがMicrosoft Defender for Endpointに正常にオンボードされました。 ただし、SCCMによって管理されるように構成されています。 コンピューターをMDEで管理するには、[設定] &gt; [エンドポイント] &gt; [構成管理] &gt; [適用スコープ] に移動し、[Configuration Managerを使用してセキュリティ設定を管理する] トグルをオフにします。 Configuration Managerとの共存の詳細については、「[Defender for Endpoint とConfiguration Managerの統合](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration#co-existence-with-microsoft-endpoint-configuration-manager)」を参照してください。 |

### 関連トピック

- [Microsoft Intuneを使用してデバイスのMicrosoft Defender for Endpointを管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-security-intelligence-not-updated"} -->
## Microsoft Defender Antivirus のセキュリティ インテリジェンスが更新されない問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-security-intelligence-not-updated
- Summary: ウイルス対策セキュリティ インテリジェンスが更新されないMicrosoft Defenderトラブルシューティングする方法について説明します。

### 症状

ウイルス対策セキュリティ インテリジェンスMicrosoft Defender更新すると、保護**定義の更新に失敗した**というエラーが表示される場合があります。

[Image: 保護定義の更新に失敗したスクリーンショット。]

次のエラー コードも表示される場合があります。

- 0x8024402c
- 0x80240022
- 0X80004002
- 0x80070422
- 0x80072efd
- 0x80070005
- 0x80072f78
- 0x80072ee2
- 0x8007001B

次のスクリーンショットは、 **署名の更新に失敗した**エラーを示しています。

[Image: 署名の更新に失敗したことを示すスクリーンショット。]

### ソリューション

1. セキュリティ インテリジェンスの更新に必要な URL を確認します。 ファイアウォールやプロキシを使用して取得できます。 [Defender for Endpoint サービスとの接続を確保するためのネットワーク環境の構成に関するページ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)を参照してください。
2. Microsoft Defenderウイルス対策がプライマリ ウイルス対策であることを確認します。 Windows セキュリティ センター (WSC) API を使用する Microsoft 以外のウイルス対策ソリューションがある場合、ウイルス対策Microsoft Defender無効になります。 Microsoft Defenderウイルス対策が無効になっている場合、更新プログラムは発生しません。
3. Microsoft Defenderウイルス対策がプライマリ ウイルス対策であり、サービスが実行されている場合は、次の手順に従います。

    1. https://www.microsoft.com/wdsi/defenderupdatesから更新プログラムをダウンロードしてインストールすることで、セキュリティ インテリジェンスを手動で更新できることを確認します。
    2. 手動更新が機能する場合は、Microsoft マルウェア プロテクション センター (MMPC) を使用して更新してみてください。

        1. 管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

            ヒント

            最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Microsoft Defender`に移動します。

            ```dos
            (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
            
            MpCmdRun.exe -SignatureUpdate -MMPC
            ```

            詳細については、「[Microsoft Defender ウイルス対策保護更新プログラムのソースを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。
    3. MpCmdRun コマンドが機能する場合、次のいずれかの問題が原因で問題が発生する可能性があります。

        - セキュリティ インテリジェンス [フォールバック順序](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus#fallback-order) は、 **セキュリティ インテリジェンス** が承認された更新プログラムを含まない WSUS サーバーに設定されます。

            `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\WUServer (REG_SZ)`を確認します。 WUServer が見つかると、WSUS サーバーに MDAV セキュリティ インテリジェンス (MDAV [用KB2267602と SCEP 用KB2461484)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#security-intelligence-updates) が承認されていることを確認します。
        - 指定された UNC 共有が古くなっている可能性があります。

            「[Microsoft Defenderウイルス対策が更新プログラムを受け取る方法と場所を管理する」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus#create-a-unc-share-for-security-intelligence)。
        - Windows Update サービスに問題があります。

            [「Windows Updateの問題のトラブルシューティングに関するガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/installing-updates-features-roles/troubleshoot-windows-update-issues)」と「[Windows の更新に関する問題のトラブルシューティング」を参照してください](https://support.microsoft.com/Windows/Deployment/Updates-Lifecycle/troubleshoot-problems-updating-windows)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-service-startup-problems"} -->
## Microsoft Defender ウイルス対策サービスの起動に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-service-startup-problems
- Summary: Microsoft Defender Antivirus サービスの起動の問題をトラブルシューティングする方法について説明します。

次のスクリーンショットでは、 **ウイルス & 脅威保護** に赤い十字が表示 **され、脅威サービスが停止したことが示されています。今すぐ再起動します**。

[Image: ウイルスと脅威保護の通知のスクリーンショット。]

**セキュリティ プロバイダー**内では、次の結果を確認できます。

**Microsoft Defenderウイルス対策がオフになっています**。

[Image: セキュリティ プロバイダーのスクリーンショット。]

次のスクリーンショットは、「 **脅威サービスが停止しました」というメッセージを表示しています。今すぐ再起動します。**

[Image: 脅威サービスが停止したスクリーンショット。]

次のスクリーンショットでは、 **"予期しないエラー" というメッセージが表示されます。申し訳ございません。問題が発生しました。もう一度お試しください。**

[**閉じる**] を選択します。

[Image: 予期しないエラーのスクリーンショット。]

### イベント

*Windows Defender – 運用*イベント ログには、次のイベントが表示される場合があります。

#### イベント 5007

Microsoft Defenderウイルス対策の構成が変更されました。 このイベントが予想される場合は、マルウェアの結果である可能性があるため、設定を確認します。

| 以前の値 | 新しい値 |
| --- | --- |
| `HKLM\SOFTWARE\Microsoft\Windows Defender\Diagnostics\RolledbackPlatformHealthData = <OVERALL>:<BAD>, <AGE>:<36>, <DIRTY_SHUTDOWNS>:<22>` | `Default\Diagnostics\RolledbackPlatformHealthData = 0` |
| `Default\ServiceStartStates = 0x0` | `HKLM\SOFTWARE\Microsoft\Windows Defender\ServiceStartStates = 0x1` |
| `HKLM\SOFTWARE\Microsoft\Windows Defender\ServiceStartStates = 0x1` | `Default\ServiceStartStates = 0x0` |
| `Default\ProductAppDataPath = C:\ProgramData\Microsoft\Windows Defender` | `HKLM\SOFTWARE\Microsoft\Windows Defender\ProductAppDataPath = C:\ProgramData\Microsft\Windows Defender` |
| `Default\IsServiceRunning = 0x0` | `HKLM\SOFTWARE\Microsoft\Windows Defender\IsServiceRunning = 0x1` |
| `Default\ProductAppDataPath = C:\ProgramData\Microsoft\Windows Defender` | `HKLM\SOFTWARE\Microsoft\Windows Defender\ProductAppDataPath = C:\ProgramData\Microsoft\Windows Defender` |
| `Default\IsServiceRunning = 0x0` | `HKLM\SOFTWARE\Microsoft\Windows Defender\IsServiceRunning = 0x1` |

#### イベント 5001

Microsoft Defenderウイルス対策リアルタイム保護スキャンで、マルウェアやその他の望ましくない可能性のあるソフトウェアが無効になりました。

### 解決策

この問題を解決するには、次の手順を実行します。

1. Microsoft Defender ウイルス対策のサービスとフィルター ドライバーを確認します。

    管理者特権の PowerShell ウィンドウ ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) で次のコマンドを実行します。

    ```powershell
    Get-Service WinDefend, WdBoot, WdFilter, WdNisSvc, WdNisDrv, SecurityHealthService, wscsvc | Format-Table -Auto DisplayName, Name, StartType, Status
    ```

    | 表示名 | 名前 | StartType | 状態 | 注釈 |
    | --- | --- | --- | --- | --- |
    | Windows セキュリティ サービス | SecurityHealthService | マニュアル | 実行中 |  |
    | Microsoft Defender ウイルス対策ブート ドライバー | WdBoot | ブート | 停止済み | 起動後に停止するのは通常です。 |
    | Microsoft Defender ウイルス対策ミニフィルター ドライバー | WdFilter | ブート | 実行中 | 停止した場合は、手順 3、6、7 をチェックします。 |
    | Microsoft Defenderウイルス対策ネットワーク検査システム ドライバー | WdNisDrv | マニュアル | 実行中 | 停止した場合は、手順 3、6、7 をチェックします。 |
    | Microsoft Defenderウイルス対策ネットワーク検査サービス | WdNisSvc | マニュアル | 実行中 | 停止した場合は、手順 3、6、7 をチェックします。 |
    | Microsoft Defender ウイルス対策サービス | WinDefend | 自動 | 実行中 | 停止した場合は、手順 3、6、7 をチェックします。 |
    | wscsvc | Security Center | 自動 | 実行中 |  |
2. [Microsoft Safety Scanner](https://learn.microsoft.com/ja-jp/defender-endpoint/safety-scanner-download)をダウンロードして実行して、マルウェアを除外します。
3. プライマリ ウイルス対策としてMicrosoft Defenderウイルス対策を使用している場合は、必ず Microsoft 以外のウイルス対策ソフトウェアをアンインストールしてください。
4. セキュリティ インテリジェンスとエンジンを削除し、プラットフォームをリセットします。

    1. 管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

        ヒント

        このコマンドは、ディレクトリを&lt;の&gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`の最新バージョンに変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Microsoft Defender`に移動します。

        ```dos
        (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
        ```
    2. **セキュリティ インテリジェンス**と**エンジン**を削除します。

        ```dos
        MpCmdRun.exe -RemoveDefinitions -All
        ```
    3. **プラットフォーム**をリセットします。

        ```dos
        MpCmdRun.exe -ResetPlatform
        ```

    詳細については、「[Microsoft Defender ウイルス対策保護更新プログラムのソースを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。
5. Microsoft Defender Antivirus のポリシーをバックアップする。

    管理者特権の PowerShell セッション ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) で、次のコマンドを実行します。

    ```powershell
    New-Item -Path "C:\DefenderTemp" -ItemType Directory; Invoke-Command {reg export 'HKLM\SOFTWARE\Policies\Microsoft\Windows Defender' C:\DefenderTemp\_DefenderAVBackup.reg}
    ```
6. Microsoft Defenderウイルス対策に設定されているポリシーをすべて削除します。

    管理者特権の PowerShell セッションで次のコマンドを実行します。

    ```powershell
    Remove-Item -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows Defender' -Force
    ```

    詳細については、「[Microsoft Defenderウイルス対策設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings)」を参照してください。
7. ウイルス対策Microsoft Defender再度有効にします。

    管理者特権のコマンド プロンプトで次のコマンドを実行します。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    
    MpCmdRun.exe" -WdEnable
    ```
8. セキュリティ インテリジェンスを更新します。

    管理者特権のコマンド プロンプトで次のコマンドを実行します。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    
    MpCmdRun.exe -SignatureUpdate -MMPC
    ```
9. **改ざん防止**が有効になっていることを確認します。

    [Image: 改ざん防止が有効になっているスクリーンショット。]
10. **Microsoft Update** を実行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-settings"} -->
## Microsoft Defenderウイルス対策設定のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings
- Summary: Microsoft Defenderウイルス対策の設定のソースを確認します。

Microsoft Defenderウイルス対策は、製品を管理するためのさまざまな方法を提供します。これにより、中小企業やエンタープライズ組織は、既に持っている管理ツールを使用して柔軟性を提供します。

- Microsoft Defender for Endpoint のセキュリティ設定の管理
- Microsoft Intune (MDM)
- テナントアタッチを使用したMicrosoft Configuration Manager
- Microsoft Configuration Manager の共同管理
- Microsoft Configuration Manager (スタンドアロン)
- グループ ポリシー (GPO)
- PowerShell
- Windows管理インストゥルメンテーション(WMI)
- レジストリ

ヒント

最適な結果を得るには、ウイルス対策Microsoft Defender管理する 1 つの方法を使用します。

### Microsoft Defender Antivirus 設定のトラブルシューティング

Microsoft 以外のウイルス対策製品から移行し、ウイルス対策Microsoft Defender有効にしようとすると、起動しないとします。 ポリシーの競合が発生している可能性があります。

ポリシーの競合を削除するには、現在推奨されているプロセスを次に示します。

1. 優先順位を理解する。
2. Microsoft Defender Antivirus の設定がどこで構成されているかを確認します。
3. ポリシーと設定を特定します。
4. セキュリティ チームと協力して、競合するポリシーを削除または修正します。

ヒント

4.18.2108.4 (2021 年 9 月) より前のMicrosoft Defenderマルウェア対策プラットフォームのバージョンでは、dword レジストリ キーの値が 1 の`DisableAntispyware``HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows Defender`、Microsoft Defenderウイルス対策の開始を妨げる可能性もあります。

### 手順 1: 優先順位を理解する

注:

Microsoft Defender for Endpoint のアタッチ構成設定は、同じレジストリの場所に書き込む他の構成ツールによって上書きされることがあります。

2026 年 2 月以降、組織で Microsoft Defender for Endpoint の構成管理が有効になっている場合、Windows 上の Microsoft Defender ウイルス対策では、ウイルス対策の設定 (除外など) の保存方法が変更されます。 4.18.25110.6 リリース以降、Microsoft Defender for Endpoint構成管理を使用している組織は、ローカル デバイス レジストリから除外値を直接読み取ることができなくなりました。 代わりに、PowerShell コマンドレットでサポートされているMicrosoft Defenderを使用して、設定の構成を取得する必要があります。 Defender for Endpoint 構成管理を使用している組織では、サポートされている Defender PowerShell コマンドレット (Get-MpPreference など) を使用する必要があります。

ポリシーと設定が複数のツールで構成されている場合の一般的な優先順位は次のとおりです。

1. Microsoft Defender for Endpoint のセキュリティ設定の管理
2. グループ ポリシー (GPO)
3. Microsoft Configuration Manager の共同管理
4. Microsoft Configuration Manager (スタンドアロン)
5. Microsoft Intune (MDM)
6. テナントアタッチを使用したMicrosoft Configuration Manager
7. PowerShell ([Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference))、 [MpCmdRun コマンド ライン ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)、または [Windows Management Instrumentation](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus) (WMI)。

警告

[MDMWinsOverGP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-controlpolicyconflict) は、Windows 10の[攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)など、すべての設定に適用されないポリシー CSP 設定です。

### 手順 2: Microsoft Defender Antivirus の設定がどこで構成されているかを特定する

Microsoft Defenderウイルス対策設定がポリシー、MDM、またはローカル設定のいずれを使用しているかを確認します。 次の表では、ポリシー、設定、および関連するツールについて説明します。

| ポリシーまたは設定 | レジストリの場所 | ツール |
| --- | --- | --- |
| Policy | `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender` | - Microsoft Defender for Endpoint のセキュリティ設定の管理<br>- Microsoft Configuration Manager の共同管理<br>- Microsoft 構成マネージャー<br>- GPO |
| MDM | `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Policy Manager` | - Microsoft Intune (MDM)<br>- テナントアタッチを使用したMicrosoft Configuration Manager |
| ローカル設定 | `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows Defender` | - PowerShell (Set-MpPreference)<br>- MpCmdRun コマンド ライン ツール<br>- Windows管理インストゥルメンテーション(WMI) |

ヒント

デバイスの各セキュリティ設定の実際の値と、デバイスを構成したソースを確認するには、デバイス ページの [ **有効な設定** ] タブを使用します。 詳細については、「 [構成管理 - 有効な設定」を](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#configuration-management---effective-settings)参照してください。

### 手順 3: ポリシーまたは設定を特定する

次の表では、ポリシーと設定を識別する方法について説明します。

| 使用されるメソッド | チェックポイント |
| --- | --- |
| Policy | - **GPO を使用している場合**: 管理者特権のコマンド プロンプト ([ **管理者として**実行] を選択して開いたコマンド プロンプト ウィンドウ) で次のコマンドを実行します。 `GpResult.exe /h C:\temp\GpResult_output.html`。<br>- Microsoft Configuration Manager の共同管理または Microsoft Configuration Manager（スタンドアロン）を使用している場合は、`C:\Windows\CCM\Logs` に移動してください。 |
| MDM | Intuneを使用している場合は、デバイスで **[スタート**] を選択し、管理者としてコマンド プロンプトを開き、コマンド `mdmdiagnosticstool.exe -out "c:\temp\MDMDiagReport.zip"`を実行します。 詳細については、「 [MDM ログの収集 - Windows クライアント管理](https://learn.microsoft.com/ja-jp/windows/client-management/mdm-collect-logs)」を参照してください。 |
| ローカル設定 | ポリシーまたは設定がイメージング中 (sysprep)、PowerShell (Set-MpPreference など)、Windows Management Instrumentation (WMI)、またはレジストリへの直接変更によって展開されたかどうかを判断します。 |

### 手順 4: 競合するポリシーを削除または修正する

競合するポリシーを特定したら、セキュリティ管理者と協力して、デバイスが適切なMicrosoft Defenderウイルス対策設定を受け取るようにデバイスのターゲット設定を変更します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshoot-siem"} -->
## Microsoft Defender for Endpointでの SIEM ツール統合に関する問題のトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-siem
- Summary: Microsoft Defender for Endpointで SIEM ツールを使用するときに発生する可能性がある問題のトラブルシューティングを行います。

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

MS Graph でパブリック プレビューにリリースされた新しいMicrosoft Defender XDRアラート API は、SIEM API から移行するお客様向けの公式かつ推奨される API です。 [「MDE SIEM API から Microsoft Defender XDR アラート API に移行する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。

SIEM ツールで検出をプルするときに、問題のトラブルシューティングが必要になる場合があります。

このページでは、発生する可能性がある問題をトラブルシューティングするための詳細な手順について説明します。

### 新しいクライアント シークレットを取得する方法について説明します

クライアント シークレットの有効期限が切れた場合、または SIEM ツール アプリケーションを有効にしたときに指定されたコピーを誤って配置した場合は、新しいシークレットを取得する必要があります。

1. [Azure管理ポータル](https://portal.azure.com)にログインします。
2. [**Microsoft Entra ID**] を選択します。
3. テナントを選択します。
4. [**アプリの登録**] をクリックします。 次に、アプリケーションの一覧でアプリケーションを選択します。
5. [ **証明書 & シークレット** ] セクションを選択し、[新しいクライアント シークレット] をクリックして説明を入力し、有効期間を指定します。
6. [**保存**] をクリックします。 キー値が表示されます。
7. 値をコピーし、安全な場所に保存します。

### 更新アクセス トークンを取得するときのエラー

脅威インテリジェンス API または SIEM ツールを使用しているときに更新トークンを取得しようとしたときにエラーが発生した場合は、関連するアプリケーションの応答 URL をMicrosoft Entra IDに追加する必要があります。

1. [Azure管理ポータル](https://ms.portal.azure.com)にログインします。
2. [**Microsoft Entra ID**] を選択します。
3. テナントを選択します。
4. [ **アプリの登録**] をクリックします。 次に、アプリケーションの一覧でアプリケーションを選択します。
5. 次の URL を追加します。

    - 欧州連合の場合: `https://winatpmanagement-eu.securitycenter.windows.com/UserAuthenticationCallback`
    - 英国の場合: `https://winatpmanagement-uk.securitycenter.windows.com/UserAuthenticationCallback`
    - 米国の場合: `https://winatpmanagement-us.securitycenter.windows.com/UserAuthenticationCallback`。
6. [**保存**] をクリックします。

### SIEM コネクタ アプリケーションの有効化中にエラーが発生しました

SIEM コネクタ アプリケーションを有効にしようとしたときにエラーが発生した場合は、ブラウザーのポップアップ ブロック設定をチェックします。 機能を有効にすると、開いている新しいウィンドウがブロックされている可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshooting-mode-enable"} -->
## Microsoft Defender for Endpointでトラブルシューティングモードを有効にして活用してください - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable
- Summary: Microsoft Defender for Endpointでトラブルシューティングモードを有効にする方法や、WindowsデバイスでMicrosoft Defenderのウイルス対策設定を一時的に変更する方法を学びましょう。

Windowsデバイスでは、Microsoft Defender for Endpointのトラブルシューティングモードで、ポリシー管理のMicrosoft Defenderアンチウイルス設定を一時的に変更できます。 トラブルシューティング モードを使用して、パフォーマンス、アプリケーションの互換性、誤検知、その他のウイルス対策に関する問題（[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)によって[保護された設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#what-happens-when-tamper-protection-is-turned-on)を変更できない場合を含む）を診断してください。

トラブルシューティングモードは、WindowsまたはmacOSを搭載したDefender for Endpointに登録されているデバイスに対して利用可能です。 現在、Linuxデバイス向けのトラブルシューティングモードは利用できません。 macOSではトラブルシューティングモードで改ざん防止を解除できません。 macOSの要件と手順については、[macOSのMicrosoft Defender for Endpointのトラブルシューティングモード](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-troubleshoot-mode)をご覧ください。

トラブルシューティングモードが有効な間、ローカル管理者は通常ポリシーでロックされている個々のデバイスの設定を変更できます。 ローカル管理者はMicrosoft Defender Antivirusをオフにしたりアンインストールしたりすることはできませんが、クラウド保護や改ざん防止など、他のMicrosoft Defender Antivirusのセキュリティ設定を変更することは可能です。

トラブルシューティングモードは開始に最大15分かかることがあり、4時間後に自動的に終了します。 1台あたり8時間までに制限されており、トラブルシューティングモードが初めて有効になってから24時間でノルマがリセットされます。 トラブルシューティングモードが終了すると、ポリシー管理設定は読み取り専用となり、元の値に戻ります。 デバイスユーザーはトラブルシューティングモードが開始されるとき、終了間近、終了時に通知を受け取ります。

改ざん防止を一時的に無効にすると、セキュリティリスクが高まります。 改ざん防止を一時的に無効にする際には、デバイスがオンラインになっている必要があります。

トラブルシューティングモードが有効な間に管理方針を通じて行われる変更は、トラブルシューティングモードが終了するまで有効になりません。 トラブルシューティングモードが有効な間は、Microsoft Defenderのアンチウイルスプラットフォームのアップデートも適用されません。 プラットフォームアップデートは、トラブルシューティングモード終了後にWindows Updateが実行されたときに適用されます。

### 前提条件

トラブルシューティングモードを有効にする前に、以下の要件を確認してください:

- Microsoft Entra**セキュリティ管理者**の役割。 最小権限アクセスを実現するには、**Authorization and settings \ Security settings \ Core security settings (manage)** および **Authorization and settings \ Security settings \ Detection tuning (manage)** のアクセス許可を持つカスタム Microsoft Defender 統一ロールベースのアクセス制御 (RBAC) ロールを使用します。 詳細については、「[Microsoft Defender の統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。
- Defender for Endpointに登録され、アクティブなデバイスです。
- Microsoft Defender アンチウイルスプラットフォームのバージョン`4.18.2203`(2022年3月)以降、デバイス上でアクティブに動作しています。
- 以下のいずれかのオペレーティングシステムおよび最小バージョンまたはビルド:
    - **Windows 10**:

        - **21H2(2021年11月):**ビルド `19044.1618` (2022年3月)以降。
        - **21H1(2021年5月):**`19043.1620`(2022年3月)以降にビルド。
        - **20H2（2020年10月）**: ビルド `19042.1620`（2022年3月）以降。
        - **20H1(2020年5月):**`19041.1620`(2022年3月)以降にビルド。

        アップデートについては、[KB5011543: Microsoft Update Catalog( アップデートカタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5011543))をご覧ください。
    - **Windows 11**:対応バージョン。

        - **21H2(2021年10月):**2022年3月 `22000.593` 以降のビルドが必要です。 更新については、[KB5011563: Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5011563)(更新カタログ)をご覧ください。
    - **Windows Server 2019**: ビルド `17763.2746`（2022 年 3 月）以降。 最新情報については、[KB5011551: Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5011551)(更新カタログ)をご覧ください。
    - **Windows Server 2022**: ビルド `20348.617`（2022 年 3 月）以降。 更新については、[KB5011558: Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5011558) をご覧ください。
    - 後のWindows Serverバージョン。
    - **Azure Stack HCI**: バージョン 23H2(2023年11月)以降。
    - **Windows Server 2012 R2またはWindows Server 2016**:以下の最低コンポーネントバージョンすべてを備えた[モダンな統一ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2):

        - Microsoft Defender for Endpoint センサー バージョン `10.8049.22439.1084`（2022 年 9 月）以降。 更新については、[KB5005292: Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5005292) をご覧ください。
        - Microsoft Defender アンチウイルスプラットフォームのバージョン`4.18.2207.7`(2022年8月)以降。 アップデートについては、[KB4052623: Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623)(更新カタログ)をご覧ください。
        - Microsoft Defender アンチウイルスエンジンのバージョン`1.1.19500.2`(2022年7月)以降。 最新情報については、[Microsoft Defender Antivirusのセキュリティインテリジェンスアップデート](https://www.microsoft.com/wdsi/defenderupdates)をご覧ください。

### Microsoft Defenderポータルでトラブルシューティングモードを有効にしてください

Microsoft Defender Antivirus設定の一時的な変更を行う前に、デバイスでトラブルシューティングモードを有効にしてください:

1. Microsoft Defenderポータルのhttps://security.microsoft.com/machinesの**デバイスインベントリ**ページで、デバイス行のチェックボックス以外のどこかを選択します。
2. デバイス詳細ページで「 **その他のオプション** (**...**)」を選択し、「 **トラブルシューティングモードをオンに**する」を選択してください。

    [Image: トラブルシューティングモードをオンにしたデバイスアクションメニューのスクリーンショットです。]

    Note

    「 **トラブルシューティングモード** をオンにするモード」は、前提条件を満たしていなくてもすべてのデバイスに表示されます。
3. 確認フラインアウトで「 **送信**」を選択してください。

    [Image: トラブルシューティングモードをオンにするための確認フラインアウトのスクリーンショットです。]
4. デバイス詳細ページでトラブルシューティングモードが有効になっているのを待ちましょう。 起動には最大15分かかることがあります。

### 改ざん防止を一時的に無効にする

トラブルシューティングモードが有効な後は、対応するWindowsデバイスでPowerShellを、または対応するWindowsクライアントデバイスでWindows セキュリティアプリを使って[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)を一時的に無効化します。

#### PowerShellを使って一時的に改ざん防止を無効にする

デバイスがトラブルシューティングモードに入っている間、改ざん防止を一時的に無効にするには、昇格されたPowerShellセッション(**管理者として実行**を選択して開いたPowerShellウィンドウ)で以下の**Set-MpPreference**コマンドを実行してください。

```powershell
Set-MPPreference -DisableTamperProtection $true
```

デバイスの改ざん防止の状態を確認するには、以下のコマンドを実行します。

```powershell
Get-MpComputerStatus | Select-Object IsTamperProtected
```

値 `False` は、改ざん防止がオフであることを示しています。

#### Windows セキュリティアプリを使って一時的に改ざん防止を無効にしてください

改ざん防止をオフにするには、[Windows セキュリティアプリで「改ざん防止の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-windows-configure#configure-tamper-protection-using-the-windows-security-app)」の手順に従ってください。

Note

手動で改ざん防止をオンにする必要はない。 トラブルシューティングモードが終了すると、一時的な変更は破棄され、改ざん保護は以前のポリシー管理状態に戻ります。 以前に改ざん防止がオンになっていれば、またオンになります。 以前にオフだった場合は、そのままオフのままです。

### トラブルシューティングモードの結果を確認

Defender for Endpointはトラブルシューティングの過程でログと調査データを収集します:

- トラブルシューティング モードが開始される前に、`MpPreference`のスナップショットが実行されます。
- トラブルシューティング モードの有効期限が切れる直前に、2 つ目のスナップショットが実行されます。
- トラブルシューティングモードが有効な間に運用ログが収集されます。

トラブルシューティングモードの情報をレビューまたは収集するには、以下の方法をご利用ください。

- **Microsoft Defenderポータル**:トラブルシューティングモードの開始と終了をデバイスページのタイム**ライン**で確認してください。
- **イベント ビューアー**:**アプリケーションおよびサービスログ**&gt;**Microsoft**&gt;**Windows** **&gt;Windows Defender**展開し、運用**を選択します**。 イベントIDは5000、5001、5004、5007などがあります。 詳細については、「[イベント ログとエラー コードを確認して、Microsoft Defenderウイルス対策に関する問題のトラブルシューティングを行う](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus#event-id-5000)」を参照してください。
- **調査パッケージ**:デバイスページで「 [調査パッケージの収集](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices) 」を使ってログとスナップショットを収集します。 データは管理者が回収するまでデバイスに残ります。
- **高度な狩猟**: 高度な狩猟クエリ を使ってトラブルシューティングモードのイベントを確認できます。

### 高度なハンティング クエリ

以下の高度なハンティングクエリを使って、環境内のトラブルシューティングモードのイベントを確認できます。 また、クエリを使って、デバイスがトラブルシューティングモードに入ったときにアラートを発生させる [検出ルールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#create-a-custom-detection-rule) こともできます。

#### 特定のデバイスのトラブルシューティング イベントを取得する

使用しない行をコメントアウトして、`deviceId` または `deviceName` で検索します。

```kusto
//let deviceName = "<deviceName>";   // update with device name
let deviceId = "<deviceID>";   // update with device id
DeviceEvents
| where DeviceId == deviceId
//| where DeviceName  == deviceName
| where ActionType == "AntivirusTroubleshootModeEvent"
| extend _tsmodeproperties = parse_json(AdditionalFields)
| project Timestamp,DeviceId, DeviceName, _tsmodeproperties,
 _tsmodeproperties.TroubleshootingState, _tsmodeproperties.TroubleshootingPreviousState, _tsmodeproperties.TroubleshootingStartTime,
 _tsmodeproperties.TroubleshootingStateExpiry, _tsmodeproperties.TroubleshootingStateRemainingMinutes,
 _tsmodeproperties.TroubleshootingStateChangeReason, _tsmodeproperties.TroubleshootingStateChangeSource
```

#### 現在トラブルシューティング モードのデバイス

```kusto
DeviceEvents
| where Timestamp > ago(3h) // troubleshooting mode automatically disables after 4 hours
| where ActionType == "AntivirusTroubleshootModeEvent"
| extend _tsmodeproperties = parse_json(AdditionalFields)
| where _tsmodeproperties.TroubleshootingStateChangeReason contains "started"
|summarize (Timestamp, ReportId)=arg_max(Timestamp, ReportId), count() by DeviceId
| order by Timestamp desc
```

#### デバイス別のトラブルシューティング モード インスタンスの数

```kusto
DeviceEvents
| where ActionType == "AntivirusTroubleshootModeEvent"
| extend _tsmodeproperties = parse_json(AdditionalFields)
| where Timestamp > ago(30d)  // choose the date range you want
| where _tsmodeproperties.TroubleshootingStateChangeReason contains "started"
| summarize (Timestamp, ReportId)=arg_max(Timestamp, ReportId), count() by DeviceId
| sort by count_
```

#### トラブルシューティングモードのインスタンスを一定時間帯で数えましょう

```kusto
DeviceEvents
| where ActionType == "AntivirusTroubleshootModeEvent"
| extend _tsmodeproperties = parse_json(AdditionalFields)
| where Timestamp > ago(2d) //beginning of time range
| where Timestamp < ago(1d) //end of time range
| where _tsmodeproperties.TroubleshootingStateChangeReason contains "started"
| summarize (Timestamp, ReportId)=arg_max(Timestamp, ReportId), count()
| where count_ > 5          // choose your max # of TS mode instances for your time range
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/troubleshooting-mode-scenarios"} -->
## Microsoft Defender for Endpointでのモードシナリオのトラブルシューティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-scenarios
- Summary: Microsoft Defender for Endpointのトラブルシューティングモードを使って、アプリケーション、パフォーマンス、攻撃面の削減、ネットワーク保護の問題を診断してください。

Microsoft Defender for Endpointのトラブルシューティングモードでは、ローカル管理者が個別のWindowsデバイス上で特定のポリシー管理型Microsoft Defenderアンチウイルス設定を一時的にテストできます。 この記事のシナリオを使って、アンチウイルススキャン、除外、攻撃面削減(ASR)ルール、ネットワーク保護が問題の原因に寄与しているかどうかを判断してください。

シナリオをテストする前に、要件を確認し、[Microsoft Defenderポータルでトラブルシューティングモードを有効にし](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#enable-troubleshooting-mode-in-the-microsoft-defender-portal)てください。 トラブルシューティングモード中の変更は一時的なものです。 トラブルシューティングモードが終了すると、ポリシー管理設定は以前の値に戻ります。

Microsoft Defender Antivirusのパフォーマンス調査では、まず[Microsoft Defender Antivirusパフォーマンスアナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)から始めましょう。

ヒント

- 改ざん防止で一時的な設定変更が阻まれる場合は、PowerShell手順に従って [改ざん保護を一時的に無効化し、解除されているか確認](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#temporarily-disable-tamper-protection-using-powershell)してください。

### シナリオ1:ブロックされたアプリケーションインストールのトラブルシューティング

このシナリオは、Microsoft Defender Antivirusが安全だと思うアプリケーションのインストールをブロックした場合に適用してください。

1. [Process Monitorを使ってプロセスログを取得し](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon#capture-process-logs-using-process-monitor) 、 [リアルタイム保護に関連するパフォーマンス問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-performance-issues)に関するガイダンスを確認してください。
2. 調査の結果、リアルタイム保護がインストールを妨げていると判断された場合は、トラブルシューティングモードを有効にし、 [改ざん保護を一時的に無効に](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#temporarily-disable-tamper-protection)してください。
3. 昇格されたPowerShellセッションで次のコマンドを実行し、リアルタイム保護を一時的に無効化します:

    ```powershell
    Set-MpPreference -DisableRealtimeMonitoring $true
    ```
4. インストールを再試行します。 組織が独立して安全と検証したアプリケーションのみをテストしてください。
5. インストールがリアルタイム保護がオフのまま成功する場合、診断結果を使って[Microsoft Defenderのウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)除外を限定するかどうか判断してください。
6. トラブルシューティングモードが終了するのを待つ代わりに、即時にリアルタイム保護を回復するには、昇格されたPowerShellセッションで以下のコマンドを実行してください。

    ```powershell
    Set-MpPreference -DisableRealtimeMonitoring $false
    ```

### シナリオ2:MsMpEng.exe の高いCPU使用率を調査する

このシナリオは、Microsoft Defenderアンチウイルスプロセスがスキャン中やアプリケーション実行中にCPUを高く`MsMpEng.exe`う場合に適用してください。

1. [Microsoft Defenderのウイルス対策パフォーマンスアナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus#run-the-microsoft-defender-antivirus-performance-analyzer)を使って、スキャン時間に最も影響するファイル、ファイル拡張子、プロセスを特定しましょう。
2. より詳細なプロセスレベルの情報が必要な場合は、 [Process Monitorを使ってプロセスログを取得し](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-av-performance-issues-with-procmon#capture-process-logs-using-process-monitor)てください。
3. 原因を特定したら、 [トラブルシューティングモードを有効にし](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#enable-troubleshooting-mode-in-the-microsoft-defender-portal) 、最小の [適切なファイル、フォルダ、ファイル形式、またはプロセス除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)をテストしてください。 既存の除外を上書きせずに一時的な除外を作成するには、[PowerShellの「Microsoft Defender Antivirus 除外設定](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure#configure-microsoft-defender-antivirus-exclusions-in-powershell)」に従ってください。
4. 検査で除外が必要だと確認された場合のみ除外を残してください。 除外を広く適用する前に、除外定義 [時に避けるべき一般的な誤り](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-common-mistakes)をよく確認してください。

### シナリオ3:アプリケーションパフォーマンスの遅さを調査する

アプリケーションがファイルの開封、データの保存、コードのコンパイル、または他のファイル集約的な操作の完了に予想以上に時間がかかる場合にこのシナリオを活用してください。

1. [Microsoft Defenderのアンチウイルス性能分析ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus#record-and-analyze-events-with-the-microsoft-defender-antivirus-performance-analyzer)を使って、影響を受ける経路やプロセスを特定してください。
2. 結果がリアルタイムスキャンが遅延の一因と示唆される場合は、 [トラブルシューティングモードを有効にし](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#enable-troubleshooting-mode-in-the-microsoft-defender-portal) 、 [改ざん防止を一時的に無効](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#temporarily-disable-tamper-protection)にしてください。
3. 昇格されたPowerShellセッションで次のコマンドを実行し、リアルタイム保護を一時的に無効化します:

    ```powershell
    Set-MpPreference -DisableRealtimeMonitoring $true
    ```
4. 影響を受けたアプリケーションアクションを繰り返します。
5. パフォーマンスが向上した場合は、アナライザーの結果を使ってリアルタイム保護を無効にする代わりに狭い除外範囲を評価してください。 設定のガイダンスについては[、「Microsoft Defender Antivirus 除外事項の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」をご覧ください。
6. トラブルシューティングモードが終了するのを待つ代わりに、即時にリアルタイム保護を回復するには、昇格されたPowerShellセッションで以下のコマンドを実行してください。

    ```powershell
    Set-MpPreference -DisableRealtimeMonitoring $false
    ```

### シナリオ4:ASRルールでブロックされたOfficeアドインを調査する

このシナリオは、すべての [Officeアプリケーションが子プロセスを作成することをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes) ASRルールが信頼されたOfficeアドインの動作を妨げている場合に用いてください。

1. [トラブルシューティングモードを有効にしてください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#enable-troubleshooting-mode-in-the-microsoft-defender-portal)。
2. [PowerShellのConfigure ASRルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-powershell)を使って、影響を受けたルールを一時的に`Disabled`に設定してください。
3. ルールが問題を引き起こすかどうかを判断するために、再度アドインをテストしてください。
4. ルールを無効にすれば問題が解決するなら、ルールを無効にしておく必要はありません。 `Warn`モード、`Audit`モード、またはスコープド排除が組織のセキュリティおよびビジネス要件を満たしているかを評価してください。 計画およびテストのガイダンスについては、「 [攻撃面削減ルールの運用化」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-operationalize)を参照してください。

### シナリオ5:ネットワーク保護でブロックされたドメインを調査する

ネットワーク保護が組織が許可を期待しているドメインへのアクセスをブロックした場合にこのシナリオを活用してください。

1. Microsoft Defenderポータルや[Windows イベント ビューアー](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#review-network-protection-events-in-windows-event-viewer)[でネットワーク保護イベントを確認し](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#review-network-protection-events-in-the-microsoft-defender-portal)、ネットワーク保護がブロックを生み出したか確認してください。
2. [トラブルシューティングモードを有効にしてください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#enable-troubleshooting-mode-in-the-microsoft-defender-portal)。
3. `Disabled` に従って、ネットワーク保護を一時的に  に設定してください。
4. ドメインへのアクセスをもう一度テストしてください。
5. ネットワーク保護を無効にすれば問題が解決する場合は、ネットワーク保護を再度オンにし、「 [ネットワーク保護のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-np) 」に従って監査イベントの評価、誤検出の報告、適切な除外の設定を行います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/tune-performance-defender-antivirus"} -->
## Microsoft Defender ウイルス対策のパフォーマンス アナライザー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus
- Summary: Microsoft Defender ウイルス対策のパフォーマンスを調整する手順について説明します。

### Microsoft Defenderウイルス対策パフォーマンス アナライザーとは

Microsoft Defenderウイルス対策を実行しているデバイスでパフォーマンスの問題が発生している場合は、パフォーマンス アナライザーを使用して、Microsoft Defender ウイルス対策のパフォーマンスを向上させることができます。 パフォーマンス アナライザーは、ウイルス対策スキャン中に個々のエンドポイントでパフォーマンスの問題を引き起こす可能性があるファイル、ファイル拡張子、プロセスを特定するのに役立つ PowerShell コマンド ライン ツールです。 パフォーマンス アナライザーによって収集された情報を使用して、パフォーマンスの問題を評価し、修復アクションを適用できます。

パフォーマンスアナライザーは、パフォーマンスの問題がある車両で診断とサービスを実行する方法と同様に、ウイルス対策のパフォーマンスMicrosoft Defender向上させるのに役立ちます。

[Image: Microsoft Defender ウイルス対策の概念パフォーマンス アナライザー イメージ。]

分析するオプションには、次のようなものがあります。

- スキャン時間に影響を与える上位パス
- スキャン時間に影響を与える上位のファイル
- スキャン時間に影響を与える上位のプロセス
- スキャン時間に影響を与える上位のファイル拡張子
- 組み合わせ – 例:
    - 拡張子ごとに上位のファイル
    - 拡張機能ごとの上位パス
    - パスあたりの上位プロセス数
    - ファイルあたりの最多スキャン数
    - プロセスごとのファイルあたりの上位スキャン数

### 前提条件

パフォーマンス アナライザーを実行する前に、デバイスが次のバージョンとオペレーティング システムの要件を満たしていることを確認します。

#### 必要なバージョン

パフォーマンス アナライザーには、次のプラットフォームと PowerShell バージョンが必要です。

- プラットフォーム バージョン: `4.18.2108.7` 以降
- PowerShell バージョン: PowerShell バージョン 5.1、PowerShell ISE、リモート PowerShell (4.18.2201.10 以降)、PowerShell 7.x (4.18.2201.10 以降)
- R2 Windows Server 2012には、Windows ADK (Windows パフォーマンス ツールキット) が必要です。 [Windows ADK をダウンロードしてインストールする](https://learn.microsoft.com/ja-jp/windows-hardware/get-started/adk-install)

#### サポートされるオペレーティング システム

パフォーマンス アナライザーは、次のオペレーティング システムでサポートされています。

- ウィンドウズ10
- ウィンドウズ11
- Windows Server 2016 以降
- Windows Server 2012 R2 (Windows Server 2016[および Windows Server 2012 R2 用の最新の統合ソリューションの機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してオンボードする場合)

### Microsoft Defender ウイルス対策パフォーマンス アナライザーを実行する

パフォーマンス アナライザーを実行するための大まかなプロセスには、次の手順が含まれます。

1. パフォーマンス アナライザーを実行して、エンドポイントでMicrosoft Defenderウイルス対策イベントのパフォーマンス記録を収集します。

    注:

    `Microsoft-Antimalware-Engine`の種類のMicrosoft Defenderウイルス対策イベントのパフォーマンスは、パフォーマンス アナライザーを使用して記録されます。
2. さまざまな記録レポートを使用してスキャン結果を分析します。

### Microsoft Defender ウイルス対策パフォーマンス アナライザーを使用してイベントを記録および分析する

システム イベントの記録を開始するには、管理者モードで PowerShell を開き、次の手順を実行します。

1. 次のコマンドを実行して、記録を開始します。

    ```powershell
    New-MpPerformanceRecording -RecordTo <recording.etl>
    ```

    ここで、 `-RecordTo` パラメーターは、トレース ファイルを保存する完全なパスの場所を指定します。 コマンドレットの詳細については、「[Microsoft Defender Antivirus コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender)」を参照してください。
2. パフォーマンスに影響を与えると考えられるプロセスまたはサービスがある場合は、関連するタスクを実行して状況を再現します。
3. **Enter キー**を押して記録を停止して保存するか、**Ctrl + C キーを押**して記録を取り消します。
4. パフォーマンス アナライザーの `Get-MpPerformanceReport` パラメーターを使用して結果を分析します。 たとえば、コマンド `Get-MpPerformanceReport -Path <recording.etl> -TopFiles 3 -TopScansPerFile 10`を実行すると、パフォーマンスに影響を与える上位 3 つのファイルの上位 10 個のスキャンの一覧がユーザーに提供されます。

    コマンド ライン パラメーターとオプションの詳細については、 [New-MpPerformanceRecording](https://learn.microsoft.com/ja-jp/powershell/module/defenderperformance/new-mpperformancerecording) と [Get-MpPerformanceReport](https://learn.microsoft.com/ja-jp/powershell/module/defenderperformance/get-mpperformancereport) を参照してください。

注:

記録を実行するときに、"Windows パフォーマンス レコーダーが既に記録されているため、パフォーマンス記録を開始できません" というエラーが発生した場合は、次のコマンドを実行して、新しいコマンドを使用して既存のトレースを停止します: `wpr -cancel -instancename MSFT_MpPerformanceRecording`。

### パフォーマンス チューニング データと情報

クエリに基づいて、ユーザーはスキャン数、期間 (total/min/average/max/median)、パス、プロセス、およびスキャン理由のデータを表示できます。 次の図は、スキャンの影響を受ける上位 10 個のファイルの単純なクエリの出力例を示しています。

[Image: 基本的な TopFiles クエリの出力例]

### CSV と JSON へのエクスポートと変換

パフォーマンス アナライザーの結果は、CSV または JSON ファイルにエクスポートして変換することもできます。 次の例では、サンプル コードを使用してパフォーマンス アナライザーの結果をエクスポートおよび変換する方法について説明します。

Defender バージョンの `4.18.2206.X`以降、ユーザーは[ `SkipReason` ] 列でスキャンスキップの理由情報を表示できます。 `SkipReason`列に使用できる値は次のとおりです。

- スキップされない
- 最適化 (通常はパフォーマンス上の理由による)
- ユーザーはスキップされました（通常はユーザー設定の除外によるものです）

#### パフォーマンス アナライザーの結果を CSV にエクスポートまたは変換する

次のコマンドを使用して、パフォーマンス アナライザーの結果を CSV にエクスポートまたは変換します。

- **エクスポートするには**:

    ```powershell
    (Get-MpPerformanceReport -Path .\Repro-Install.etl -Topscans 1000).TopScans | Export-CSV -Path .\Repro-Install-Scans.csv -Encoding UTF8 -NoTypeInformation
    ```
- **変換するには**:

    ```powershell
    (Get-MpPerformanceReport -Path .\Repro-Install.etl -Topscans 100).TopScans | ConvertTo-Csv -NoTypeInformation
    ```

#### パフォーマンス アナライザーの結果を JSON に変換する

パフォーマンス アナライザーの結果を JSON に変換するには、次のコマンドを使用します。

- **上位 1000 件のスキャンを 1 レベルの深度で JSON に変換**します。

    ```powershell
    (Get-MpPerformanceReport -Path .\Repro-Install.etl -Topscans 1000).TopScans | ConvertTo-Json -Depth 1
    ```

他のデータ処理システムと共にエクスポートするためのマシン読み取り可能な出力を確保するには、`-Raw`に `Get-MpPerformanceReport` パラメーターを使用することをお勧めします。 詳細については、このセクションの「 結果を CSV にエクスポートまたは変換する」 および 「結果を JSON に変換する 」を参照してください。

### パフォーマンス アナライザーリファレンス

パフォーマンス アナライザーのコマンドレット パラメーター、オプション、および出力フィールドの詳細については、[Microsoft Defender Antivirus パフォーマンス アナライザー reference](https://learn.microsoft.com/ja-jp/defender-endpoint/performance-analyzer-reference) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/uefi-scanning-in-defender-for-endpoint"} -->
## Defender for Endpoint でのファームウェア (UEFI) スキャン - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/uefi-scanning-in-defender-for-endpoint
- Summary: 新しい Unified Extensible Firmware Interface (UEFI) スキャナーを使用して、Microsoft Defender for Endpointの保護機能をファームウェア レベルに拡張する方法について説明します。

最近では、Microsoft Defender for Endpoint新しい [Unified Extensible Firmware Interface (UEFI)](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/bringup/unified-extensible-firmware-interface) スキャナーを使用して、保護機能をファームウェア レベルに拡張しました。

最新のセキュリティ ソリューションにより、オペレーティング システムの永続化と検出回避が困難になったので、ハードウェアとファームウェアレベルの攻撃は近年増加し続けています。 攻撃者はブート フローを侵害して、検出が困難な低レベルのマルウェアの動作を実現し、organizationのセキュリティ体制に重大なリスクを与えます。

[Windows Defender System Guard](https://learn.microsoft.com/ja-jp/windows/security/hardware-security/how-hardware-based-root-of-trust-helps-protect-windows) は、セキュリティで保護された[コア PC](https://www.microsoft.com/security/blog/2018/04/19/introducing-windows-defender-system-guard-runtime-attestation/) で既定で有効になっている[、ハイパーバイザー レベルの構成証明](https://learn.microsoft.com/ja-jp/windows/security/hardware-security/how-hardware-based-root-of-trust-helps-protect-windows)や[セキュリティで保護された起動](https://www.microsoft.com/windows/business/windows-11-secured-core-computers) (動的な信頼のルート (DRTM) とも呼ばれる) などのハードウェアによってサポートされるセキュリティ機能を通じて、セキュリティで保護されたブートの保証を提供することで、ファームウェア攻撃から防御するのに役立ちます。 Defender for Endpoint の新しい UEFI スキャン エンジンは、ファームウェア スキャンを広く利用できるようにすることで、これらの保護を強化します。

UEFI スキャナーは、Windows 10以降のバージョンの[組み込みウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)ソリューションの新しいコンポーネントであり、Defender for Endpoint にファームウェア ファイルシステム内をスキャンしてセキュリティ評価を実行する独自の機能を提供します。 パートナーチップセットメーカーの分析情報を統合し、Defender for Endpoint によって提供される包括的なエンドポイント保護をさらに強化します。

### 前提条件

- [Microsoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)をプライマリ ウイルス対策製品として、アクティブ モードで使用します。 UEFI スキャナーは[ブロック モードの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)では動作しません（Microsoft Defender Antivirus がパッシブ モードの場合）。
- [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus) が有効になっている
- [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) が有効になっている
- デバイスが現在の[Microsoft Defenderウイルス対策プラットフォーム バージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)を実行している
- デバイスは、次のいずれかのバージョンの Windows を実行しています。
    - クライアント デバイスでのWindows 10、Windows 11以降
    - Windows Server 2019、Windows Server 2022 以降のバージョン
    - [Defender for Endpoint の統合クライアント](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)がインストールされている [Windows Server 2012 R2 および Windows Server 2016](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/defending-windows-server-2012-r2-and-2016/ba-p/2783292)

### UEFI スキャナーとは

統合拡張ファームウェア インターフェイス (UEFI) は、 [従来の BIOS](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/bringup/smbios) に代わるものです。 チップセットが正しく構成されていて ([UEFI](https://uefi.org/sites/default/files/resources/UEFI%20Spec%202_6.pdf) & チップセット構成自体)、 [セキュア ブート](https://learn.microsoft.com/ja-jp/windows-hardware/design/device-experiences/oem-secure-boot) が有効になっている場合、ファームウェアは合理的に安全です。 ハードウェアベースの攻撃を実行するために、攻撃者は脆弱なファームウェアまたは正しく構成されていないマシンを悪用して [ルートキット](https://www.microsoft.com/microsoft-365-life-hacks/privacy-and-safety/what-is-a-rootkit)をデプロイします。これにより、攻撃者はマシンに足がかりを得ることができます。

[Image: 予想されるブート フローと侵害されたブート フローを示すスクリーンショット]

図に示すように、 [正しく構成されている](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/bringup/secure-boot-and-device-encryption-overview)デバイスの場合、電源投入から OS の初期化までのブート パスは信頼できます。 セキュア ブートが無効になっている場合、またはマザーボード チップセットが正しく構成されていない場合、攻撃者はファームウェアで署名されていない、または改ざんされた UEFI ドライバーの内容を変更できます。 これにより、攻撃者がデバイスの制御を引き継ぎ、オペレーティング システムのカーネルまたはウイルス対策を奪ってファームウェアのセキュリティを再構成する機能を提供する可能性があります。

[Image: UEFI プラットフォームの初期化]

[シリアル周辺機器インターフェイス (SPI)](https://en.wikipedia.org/wiki/Serial_Peripheral_Interface) フラッシュには、重要な情報が格納されます。 その構造は OEM の設計に依存し、一般にプロセッサ マイクロコード更新プログラム、Intel Management Engine (ME)、ブート イメージ (UEFI 実行可能ファイル) が含まれます。 コンピューターを実行すると、プロセッサは UEFI の SEC フェーズ中に SPI フラッシュからファームウェア コードを実行します。 メモリの代わりに、フラッシュはx86リセットベクトル(物理アドレス0xFFFF\_FFF0)に永続的にマップされます。 ただし、攻撃者は、ソフトウェアによってベクターをリセットするためのメモリ アクセスを妨げる可能性があります。 これを行うには、誤って構成されたデバイスで BIOS コントロール レジスタを再プログラミングし、セキュリティ ソフトウェアがブート中に実行される内容を正確に判断することがさらに困難になります。

インプラントがデプロイされると、検出するのが難しくなります。 このレベルの脅威をキャッチするために、OS レベルのセキュリティ ソリューションはファームウェアからの情報に依存しますが、信頼のチェーンは弱体化しています。

技術的には、ファームウェアは格納されておらず、メイン メモリからはアクセスできません。 他のソフトウェアとは対照的に、SPI フラッシュ ストレージに格納されるため、新しい UEFI スキャナーはハードウェア製造元が提供するハードウェア プロトコルに従う必要があります。 互換性があり、すべてのプラットフォームで最新の状態にするには、プロトコルの違いを考慮する必要があります。

[Image: UEFI スキャナーの内部の概要を示すスクリーンショット]

UEFI スキャナーは、ハードウェア フラッシュ ストレージから取得したファームウェアに対して動的分析を実行します。 ファームウェアを取得することで、スキャナーはファームウェアを解析し、Defender for Endpoint が実行時にファームウェア コンテンツを検査できるようにします。

### UEFI スキャナーを有効にする方法

新しい UEFI スキャナーは、Microsoft Defenderウイルス対策のコンポーネントであるため、プライマリ AV である限り、UEFI ファームウェアをスキャンしてアクセスするこの機能が含まれています。

### UEFI スキャナーの管理方法

これは、Microsoft Defenderウイルス対策の組み込み機能です。 そのため、追加の管理はありません。

### Defender for Endpoint の UEFI スキャナーのしくみ

新しい UEFI スキャナーは、マザーボード チップセットと対話することで、実行時にファームウェア ファイル システムを読み取ります。 脅威を検出するために、次のような複数の新しいソリューション コンポーネントを使用して動的分析を実行します。

- シリアル周辺機器インターフェイス (SPI) を介してファームウェアに到達する UEFI 反ルートキット
- ファームウェア内のコンテンツを分析するフル ファイルシステム スキャナー
- エクスプロイトや悪意のある動作を特定する検出エンジン

ファームウェア スキャンは、不審なドライバーの読み込みなどのランタイム イベントや定期的なシステム スキャンによって調整されます。 検出は、[保護履歴] の下のWindows セキュリティで報告されます。

[Image: NVRAM の悪意のあるコンテンツのWindows セキュリティ通知を示すスクリーンショット]

Defender for Endpoint のお客様は、[Microsoft Defender ポータル](https://security.microsoft.com/)でアラートとして発生した検出を確認できるため、セキュリティ運用チームは、環境のファームウェア レベルでファームウェア攻撃や疑わしいアクティビティを調査して対応できます。

[Image: 悪意のあるコードを検出する Defender for Endpoint アラートを示すスクリーンショット]

SPI フラッシュで未知の脅威を検出するために、UEFI スキャナーからの信号を分析して、異常と実行された場所を特定します。 異常は、調査のためにMicrosoft Defender ポータルに報告されます。

[Image: UEFI のマルウェア インプラントに対する Defender for Endpoint アラートを示すスクリーンショット]

以下に示すように、これらのイベントも高度なハンティングでクエリできます。

```kusto
let AlertStats = AlertInfo
| where Timestamp > ago(30d)
| where ServiceSource == "Microsoft Defender for Endpoint"
| where DetectionSource == "Antivirus"
| where Title has "UEFI"
| join AlertEvidence on AlertId;
AlertStats
| join DeviceInfo on DeviceId
| distinct DeviceName, DeviceId, AlertId, Title, Severity, DetectionSource, Timestamp
| summarize Titles=makeset(Title) by DeviceName, DeviceId, bin(Timestamp, 1d)
```

### 低レベルの保護による包括的なセキュリティ レベルアップ

新しい UEFI スキャナーは、信頼の強いハードウェア ルートから OS レベルのクラウドを利用したセキュリティ ソリューションまで、チップからクラウドへのセキュリティを提供するために統合される豊富な Microsoft テクノロジのセットに追加されます。

セキュア起動やデバイス構成証明などのハードウェアによってサポートされるセキュリティ機能は、ファームウェア攻撃を阻止するのに役立ちます。 これらの機能は、 [セキュリティで保護されたコア PC](https://www.microsoft.com/windows/business/windows-11-secured-core-computers) で既定で有効になっており、Defender for Endpoint とシームレスに統合され、包括的なエンドポイント保護を提供します。

UEFI スキャナーを使用すると、 [Defender for Endpoint](https://www.microsoft.com/microsoft-365/windows/microsoft-defender-atp) は、攻撃者が取り組みにますます集中しているファームウェア レベルで、脅威をより詳細に可視化します。 セキュリティ運用チームは、この新しいレベルの可視性と、Defender for Endpoint の豊富な検出と対応機能を使用して、このような高度な攻撃を調査して含めることができます。

このレベルの可視性は、[Microsoft Defender ポータル](https://www.microsoft.com/security/technology/threat-protection)でも使用できます。これにより、エンドポイント、ID、電子メール、アプリ間の保護を調整する、より広範なクロスドメイン防御が実現されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/update-agent-mma-windows"} -->
## Microsoft Defender for Endpointのデバイスでエージェントを更新する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows
- Summary: Defender for Endpoint 用の Windows デバイスで MMA エージェントを更新または置き換えるオプションについて説明します。

重要

[Microsoft Defender ポータル](https://security.microsoft.com)で通知をクリックした結果、このページに到着した場合は、古いエージェントが含まれる環境内のデバイスがあり、サービスの中断を回避するために (この記事で説明する) アクションを実行する必要があります。 詳細については、メッセージセンターの投稿MC1465767( [メッセージセンター](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)へのアクセスが必要)をご参照ください。

Windows デバイスで Microsoft Monitoring Agent (MMA) を使用している場合は、このエージェントを更新しておくことが重要です。 Microsoft では、最新バージョンの Defender for Endpoint にアップグレードすることをお勧めします。 この記事では、以下の手順について説明します。

- **デバイス上の MMA を更新します** (Windows 8.1 Pro または Enterprise を実行しているデバイスの場合)。
- Defender for Endpoint 用の新しいエージェントにアップグレードします (Windows 7 SP1 Enterprise、Windows 7 SP1 Pro、Windows Server 2008 R2 SP1、Windows Server 2012 R2、Windows Server 2016を実行しているデバイスの場合)。

### デバイスで MMA を更新する

*このオプションは、Windows 8.1 ProとWindows 8.1 Enterpriseを実行しているデバイスに適用されます。*

- [サポート終了ソフトウェアとソフトウェア バージョンの計画](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-end-of-support-software) の指示に従って、Microsoft Defender for Endpoint 内の脆弱性管理機能を使用して修復を追跡してください。
- Azure Automationを使用してエージェントをアップグレードする方法や、さまざまなデプロイ ツールや方法で使用するコマンド ライン アプローチの手順については、「[Windows 用 Log Analytics エージェントの管理と管理](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/agent-manage?tabs=PowerShellLinux)」と「Linux」を参照してください。
- [Windows Server Update Services](https://learn.microsoft.com/ja-jp/windows/deployment/update/how-windows-update-works)または[Configuration Manager](https://learn.microsoft.com/ja-jp/windows/deployment/update/waas-manage-updates-wsus)を使用して、[Microsoft Update](https://learn.microsoft.com/ja-jp/intune/configmgr/osd/deploy-use/manage-windows-as-a-service) を使用して MMA を更新します。 MMA がデバイスに最初にインストールされたときに構成された方法を使用します。
- MMA セットアップ ファイルをダウンロードします。

    - **Windows 64 ビット エージェント**: [Windows 64 ビット エージェントをダウンロード](https://go.microsoft.com/fwlink/?LinkId=828603)する
    - **Windows 32 ビット エージェント**: [Windows 32 ビット エージェントをダウンロード](https://go.microsoft.com/fwlink/?LinkId=828604)する

### Defender for Endpoint 用の新しいエージェントにアップグレードする

*このオプションは、Windows 7 SP1 Enterprise、Windows 7 SP1 Pro、Windows Server 2008 R2 SP1、Windows Server 2012 R2、Windows Server 2016を実行しているデバイスに適用されます。*

新しいエージェントは、Windows Server 2012 R2 とWindows Server 2016用の 2022 年 4 月にリリースされ、2026 年 5 月には Windows 7 SP1 と Windows Server 2008 R2 SP1 がリリースされました。 新しいエージェントは MMA に依存しません。 この新しいエージェントに移行するには、大幅に拡張された機能セットなど、大きな利点があります。

- Microsoft Defender 脆弱性管理では、「Microsoft Defender for Endpoint のコア コンポーネントを更新する」という評価 (SCID-2030) を提供しており、これにより、まだアップグレードされていない Windows Server 2012 R2 または Windows Server 2016 マシンを追跡できます。
- Defender 展開ツールを使用してアップグレードを実行します。 [Defender 展開ツールを使用して Microsoft Defender エンドポイント セキュリティを Windows デバイスに展開する](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を参照してください。
- Windows Server 2012 R2 または Windows Server 2016 を実行しているサーバーを管理するために Microsoft Configuration Manager バージョン 2107 (2021 年 8 月) 以降を使用している場合は、[Microsoft Monitoring Agent から統合ソリューションへのサーバーの移行](https://learn.microsoft.com/ja-jp/defender-endpoint/application-deployment-via-mecm) を参照して、**オーケストレーションされた**アップグレードを実行してください。
- Windows Server 2012 R2 または Windows Server 2016 を実行しているサーバーを管理するために Microsoft Configuration Manager 2207（2022 年 8 月）以降を使用している場合は、自動[アップグレード](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/defender-advanced-threat-protection)を実行する方法について、**Configuration Manager 2207 以降を使用した Microsoft Defender for Endpoint へのオンボード**を参照してください。
- R2 または Windows Server 2016 Windows Server 2012 を実行しているサーバーで Microsoft Defender for Cloud を使用している場合は、[**統合ソリューションを有効にする**] を選択してアップグレードを自動化できます。 [Defender for Servers が有効になっており、Microsoft Defender for Endpoint が展開されているユーザー](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/integration-defender-for-endpoint?tabs=windows)を参照してください。

### MMA に関する重要な情報

- MMA for Defender for Endpoint を使用していないと判断した場合、またはエージェントを既に更新している場合は、他の手順は必要ありません。

重要

Windows 8.1を実行している Defender for Endpoint デバイスは引き続きサポートされ、MMA に依存したままです。

[Azure Monitor Agent](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/agents-overview) は、Defender for Endpoint の代わりに使用できません。

- ただし、他の目的 (Log Analytics など) で MMA を引き続き使用している場合、MMA は廃止されました。 「[2024 年 8 月 31 日に Azure Monitor で Log Analytics エージェントを廃止](https://azure.microsoft.com/updates/were-retiring-the-log-analytics-agent-in-azure-monitor-on-31-august-2024/)する」を参照してください。 特定のシナリオによっては、[MMA の後継Azure監視エージェント](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/azure-monitor-agent-migration)にアップグレードすることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/use-client-analyzer"} -->
## クライアント アナライザーで Defender for Endpoint の問題を診断する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/use-client-analyzer
- Summary: トラブルシューティングのために適切なデータを Microsoft サポートに送信できるように、Client Analyzer で Defender for Endpoint の問題を診断する方法について説明します。

Microsoft Defender for Endpointのトラブルシューティングを行う場合、問題の解決には診断データの収集が重要です。 パフォーマンス、接続、検出に関連する問題など、さまざまな問題にはさまざまなテレメトリが必要です。 これらの問題を調査しているセキュリティエキスパートとして、[Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer) ツールを使用して、organizationの Defender for Endpoint の問題に関するデータを収集できます。 このデータを使用すると、organizationの Defender for Endpoint の問題のトラブルシューティングを行うことができます。必要に応じて [Microsoft サポートと連携](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)して問題を解決できます

この記事では、さまざまな種類の問題と、クライアント アナライザー ツールを使用してデータを収集する方法について説明します。 ツールのフラグは、 [Windows での高度なトラブルシューティングのためにデータ収集に](https://learn.microsoft.com/ja-jp/defender-endpoint/data-collection-analyzer)記載されています。

### 問題を分類する

表に一覧表示されているカテゴリを使用して、発生している問題の種類を特定します。 データを収集するときに、適切なフラグを使用してクライアント アナライザー ツールを実行します。

| 問題 | 説明と例 | フラグ |
| --- | --- | --- |
| 再現できない問題 | 散発的に発生する問題、または自動化されたプロセスによってトリガーされ、再現できない問題。 これには、自動更新やスキャンなどのスケジュールされたタスクに関連する問題や、予期しないトリガーされた攻撃サーフェスリダクション (ASR) ルールが含まれます。 | フラグなしで実行する |
| 再現できるパフォーマンス上の問題 | CPU 使用率の高い、メモリ消費の問題、応答時間の遅いなどが含まれます。 | `-a` と `-v` |
| 全般 | オンデマンド スキャン、手動更新、センサー ポータルとアラートの問題、コマンドでトリガーできる攻撃サーフェスリダクション (ASR) の問題、アプリの互換性の問題。 | `-e` と `-v` |
| 吊り下げシステム | 応答しないシステムとフリーズ。 メモリ ダンプやクラッシュ分析などの高度なデバッグ手法が必要です。 | `-z` |
| 互換性 | サード パーティ製アプリケーション、その他のセキュリティ ソリューション、システム ソフトウェア、パフォーマンスの問題、および機能の問題に関する問題。 | `-c`、 `-e` 、 `-v` |
| フォルダー アクセスの制御 (CFA) | ブロックされたアプリケーション、予期しないアクセス許可、保護されたフォルダーの構成に関連する問題を含めます。 | 再現可能: `-cfa`、 `-e` 、 `-v`Nonreproducible: `-cfa` |
| データ損失防止 (DLP) | ポリシーの適用の問題、コンテンツ検出の誤検知と否定的な問題、DLP クライアントの正常性と接続の問題が含まれます。 | 再現可能: `-e`、 `-t` 、 `-v`Nonreproducible: `-t` |
| インジケーター | 予期したとおりに適用されない URL、ドメイン、IP アドレス、ファイル、証明書に関する問題を含めます。 | ファースト パーティ製ブラウザーの URL、IP、ドメイン: `-a`、 `-i` 、 `-v`File インジケーター: `-v` |
| Web コンテンツ フィルター処理 (WCF) | ファースト パーティとサード パーティのブラウザーを使用して Web コンテンツにアクセスするときに、WCF ポリシーを適用解除します。 | `-a`、 `-i` 、 `-v` |
| ネットワーク保護 | ネットワーク保護では、URL、ドメイン、IP にサード パーティ製ブラウザーからアクセスする場合、構成済みのポリシーはトリガーされません。 | `-i` と `-v` |

### クライアント アナライザー ツールを実行する

このセクションの手順に従って、特定した問題のデータを収集します。 必要に応じて、適切なフラグを使用します。 作業条件と非稼働条件の両方に関連するシナリオがある場合は、シナリオごとに個別のログ パッケージを収集し、各コレクションに明確にラベルを付けます。 比較は、パフォーマンスの問題の原因となる違いを特定するのに役立ちます。

1. ログ収集の実行を開始します。

    ```powershell
    
    MDEClientAnalyzer.cmd
    
    ```

    `-a`、`-e`、`-v`などの期間を含むフラグを使用した場合は、ログ コレクションの期間を指定するように求められます。
2. ログ収集が開始されたら、ログの収集中に問題のデータがキャプチャされるように、問題を再現します。
3. ログ収集を停止するには、 `q`を押します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/use-group-policy-microsoft-defender-antivirus"} -->
## グループ ポリシー Microsoft Defenderウイルス対策を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus
- Summary: グループ ポリシーを使用して、Microsoft Defender for EndpointのエンドポイントでMicrosoft Defenderウイルス対策を構成および管理する方法について説明します。

### Overview

この記事では、[グループ ポリシー](https://learn.microsoft.com/ja-jp/windows/win32/srvnodes/group-policy)を使用して、Microsoft Defenderウイルス対策の設定を構成および管理する方法について説明します。詳細な手順や、一般的に使用されるグループ ポリシー設定のリファレンス テーブルなどです。 開始する前に、前提条件を確認 してください。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/what-is-intune)ウイルス対策の設定を管理するMicrosoft Intuneをお勧めします。 グループ ポリシーを使用して、これらの設定の一部を設定および管理することもできます。

重要

組織で [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)を使用している場合、 [改ざんで保護された設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#what-happens-when-tamper-protection-is-turned-on) の変更は無視されます。 グループ ポリシーを使用して改ざん防止を無効にすることもできません。

改ざん防止によってデバイスの変更がブロックされる場合は、 [トラブルシューティング モードを](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable) 使用してそのデバイスで無効にします。 トラブルシューティング モードが終了すると、改ざんで保護された設定は設定値に戻ります。

### 前提条件

グループ ポリシーを使用してウイルス対策Microsoft Defender設定するには、環境がこれらの要件を満たしていることを確認します。

#### サポートされるオペレーティング システム

グループ ポリシーを使用して、次のオペレーティング システムで Microsoft Defender ウイルス対策を設定できます。

- Windows
- Windows Server

### グループ ポリシーを使用してMicrosoft Defenderウイルス対策を構成する

一般に、次の手順を使用して、Microsoft Defender ウイルス対策の一部の設定を構成または変更できます。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、[**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **Microsoft Defender Antivirus**の詳細パネルで、変更したい設定のセクションを見つけてください。 これらのセクションは、**グループ ポリシーの設定とリソース**の表の場所として一覧表示されます。
6. 選択したセクションの詳細パネルで設定を開きます。 設定を開いて構成するには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
7. 開いた設定ウィンドウで設定を設定し、 **OK**を選択してください。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**。

### グループ ポリシーの設定とリソース

次の表は、Windows 10 以降および Windows Server 2016 以降で利用できる、一般的によく使用されるグループ ポリシー設定の一覧です。これには、統合版 Microsoft Defender for Endpoint クライアントを実行している Windows Server 2012 R2 の場合も含まれます。

ヒント

最新の設定については、中央ストアの最新の ADMX ファイルを取得して、正しいポリシー オプションにアクセスします。 [「Windows で管理用テンプレートをグループ ポリシー中央ストアを作成および管理](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store)し、最新のファイルをダウンロードする方法」を参照してください。

| 場所 | 設定 | 記事 |
| --- | --- | --- |
| クライアント インターフェイス | ヘッドレス UI モードを有効にする | [ユーザーが Microsoft Defender ウイルス対策ユーザー インターフェイスを表示または操作できないようにする](https://learn.microsoft.com/ja-jp/defender-endpoint/prevent-end-user-interaction-microsoft-defender-antivirus) |
| クライアント インターフェイス | アクションを実行する必要があるときに、より多くのテキストをクライアントに表示する | [エンドポイントに表示される通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| クライアント インターフェイス | すべての通知を抑制する | [エンドポイントに表示される通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| クライアント インターフェイス | 再起動通知を抑制する | [エンドポイントに表示される通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| 除外 | 拡張機能の除外 | [Microsoft Defenderウイルス対策スキャンで除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) |
| 除外 | IP アドレスの除外 | [ネットワーク保護の除外を追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-np#add-exclusions) |
| 除外 | パスの除外 | [Microsoft Defenderウイルス対策スキャンで除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) |
| 除外 | プロセスの除外 | [Microsoft Defenderウイルス対策スキャンで除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) |
| 除外 | 自動除外をオフにする | [Microsoft Defenderウイルス対策スキャンで除外を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) |
| 機能 | デバイス コントロール | [Microsoft Defender for Endpointでグループポリシーを使ってデバイス制御を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-group-policy) |
| 機能 | ブロック モードで EDR を有効にする | [ブロック モードの EDR: グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode#group-policy) |
| マップ | "一目でブロック" 機能を構成する | [一目でブロックを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus) |
| マップ | Microsoft MAPS に参加する | [クラウドによる保護の有効化](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) |
| マップ | 詳細な分析が必要な場合にファイル サンプルを送信する | [クラウドによる保護の有効化](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) |
| マップ | Microsoft MAPS へのレポートのローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| MpEngine | 拡張クラウド チェックを構成する | [クラウド ブロックのタイムアウト期間を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-cloud-block-timeout-period-microsoft-defender-antivirus) |
| MpEngine | Microsoft Defender更新プログラムの段階的なロールアウトを無効にする | [更新プログラムの構成: グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-updates#group-policy) |
| MpEngine | ファイル ハッシュ計算機能を有効にする | [ファイルのインジケーターを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file#windows-prerequisites)これにより、Defender for Endpoint Plan 1 と Plan 2、および Defender for Business で利用できるファイル ハッシュの許可/ブロック インジケーターを使用して、侵害のインジケーター (IoC) を適用できるようになります。 Microsoft Defenderウイルス対策ではマルウェア対策エンジンのハッシュ ベースの計算が自動的に行われるので、[VDI 非永続的なイメージ](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus)でない限り、余分な操作を行う必要はありません。 |
| MpEngine | クラウド保護レベルを選択する | [クラウドによる保護レベルを指定する](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure#specify-the-cloud-protection-level) |
| ネットワーク検査システム | 警告判定をブロックに変換する | [ネットワーク保護: 警告エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#warn-experience) |
| ネットワーク検査システム | ネットワーク トラフィック検査用にさらに定義セットを指定する | 使用されていません (非推奨) |
| ネットワーク検査システム | 非同期検査を有効にする | [ネットワーク保護のパフォーマンスの最適化](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#optimizing-network-protection-performance) |
| ネットワーク検査システム | 定義の廃止を有効にする | 使用されていません (非推奨) |
| ネットワーク検査システム | プロトコル認識を有効にする | 使用されていません (非推奨) |
| 隔離 | 検疫フォルダーから項目を削除するためのローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| 隔離 | 検疫フォルダーからの項目の削除を構成する | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| リアルタイム保護 | コンピューター上のファイルとプログラムのアクティビティを監視するためのローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| リアルタイム保護 | 受信および送信ファイルのアクティビティ監視のローカル設定の上書きを設定する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| リアルタイム保護 | ダウンロードしたすべてのファイルと添付ファイルをスキャンするためのローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| リアルタイム保護 | 動作監視を有効にするようにローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| リアルタイム保護 | リアルタイム保護を有効にするようにローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| リアルタイム保護 | スキャンするダウンロードしたファイルと添付ファイルの最大サイズを定義する | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | パフォーマンス モードの状態を構成する | [パフォーマンス モード: グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-antivirus-performance-mode#group-policy) |
| リアルタイム保護 | OOBE 中にリアルタイムの保護とセキュリティ インテリジェンス Updatesを構成する | [ウイルス対策の常時オン保護Microsoft Defender有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | コンピューター上のファイルとプログラムのアクティビティを監視する | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | ダウンロードしたすべてのファイルと添付ファイルをスキャンする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | リアルタイム保護をオフにする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | 動作の監視を有効にする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | リアルタイム保護が有効になっている場合は常にプロセス スキャンを有効にする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | RAW ボリューム書き込み通知を有効にする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| リアルタイム保護 | 受信および送信ファイルとプログラムのアクティビティの監視を構成する | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| 修復 | 修復を完了するためにスケジュールされたフル スキャンを実行する時刻のローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| 修復 | 修復を完了するためにスケジュールされたフル スキャンを実行する曜日を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| 修復 | 修復を完了するためにスケジュールされたフル スキャンを実行する時刻を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| レポート | サービス正常性レポートの時間間隔を構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 重大に失敗した状態の検出のタイムアウトを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 重要でない失敗状態での検出のタイムアウトを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 最近修復された状態の検出のタイムアウトを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 追加のアクションを必要とする検出のタイムアウトを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | Watson イベントを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 動的署名の削除イベントを報告するかどうかを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | Windows ソフトウェア トレース プリプロセッサ コンポーネントを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | WPP トレース レベルを構成する | [エンドポイントに表示されるMicrosoft Defenderウイルス対策通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| レポート | 拡張通知をオフにする | [エンドポイントに表示される通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus) |
| ルート | ウイルス対策Microsoft Defenderオフにする | 不使用。 Microsoft 以外のウイルス対策製品を使用または使用する予定の場合は、「Microsoft Defender[ウイルス対策と他のセキュリティ製品との互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。 |
| ルート | プロキシ サーバーをバイパスするアドレスを定義する | [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet#configure-a-static-proxy-for-microsoft-defender-antivirus) |
| ルート | ネットワークに接続するためのプロキシ自動構成 (.pac) を定義する | [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet#configure-a-static-proxy-for-microsoft-defender-antivirus) |
| ルート | ネットワークに接続するためのプロキシ サーバーを定義する | [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet#configure-a-static-proxy-for-microsoft-defender-antivirus) |
| ルート | サポート ログ ファイルをコピーするディレクトリ パスを定義する | [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet) |
| ルート | リストのローカル管理者のマージ動作を構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| ルート | マルウェア対策サービスを通常の優先順位で起動できるようにする | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| ルート | マルウェア対策サービスを常に実行し続けることを許可する | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| ルート | 定期的な修復をオフにする | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| ルート | スケジュールされたタスク時間をランダム化する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| ルート | Microsoft Defender の日次セキュリティ インテリジェンス更新プログラムのチャネルを選択する | [セキュリティ インテリジェンス更新プログラムの更新チャネル](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout#update-channels-for-security-intelligence-updates) |
| ルート | Microsoft Defender の月次エンジン更新プログラム用のチャネルを選択します | [月次更新用の更新チャネル](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout#update-channels-for-monthly-updates) |
| ルート | Microsoft Defender の毎月のプラットフォーム更新プログラム用チャネルを選択する | [月次更新用の更新チャネル](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout#update-channels-for-monthly-updates) |
| スキャン | ユーザーによるスキャンの一時停止を許可する | [ユーザーが Microsoft Defender ウイルス対策ユーザー インターフェイスを表示または操作できないように](https://learn.microsoft.com/ja-jp/defender-endpoint/prevent-end-user-interaction-microsoft-defender-antivirus)する (Windows 10 以降ではサポートされていない、以降のWindows Server 2016) |
| スキャン | スケジュールされたスキャンを実行する前に、最新のウイルスとスパイウェアの定義を確認する | [イベントベースの強制更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus) |
| スキャン | キャッチアップ スキャンが強制されるまでの日数を定義する | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| スキャン | キャッチアップ フルスキャンを有効にする | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| スキャン | キャッチアップ クイック スキャンを有効にする | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| スキャン | CPU 使用率の最大割合に対してローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| スキャン | スケジュールされたスキャンの実行日に対してローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| スキャン | スケジュールされたクイック スキャン時間のローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| スキャン | スケジュールされたスキャン時間のローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| スキャン | スケジュールされたスキャンに使用するスキャンの種類のローカル設定のオーバーライドを構成する | [ユーザーによるポリシー設定のローカル変更を禁止または許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) |
| スキャン | スケジュールされたスキャンの CPU 優先度を低く構成する | [Microsoft Defender ウイルス対策スキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | ネットワーク ファイルのスキャンを構成する | [Microsoft Defender ウイルス対策スキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | CPUスロットリングの種類 | [Microsoft Defender ウイルス対策スキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | システム復元ポイントを作成する | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| スキャン | スキャン履歴フォルダーからの項目の削除を有効にする | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| スキャン | ヒューリスティックを有効にする | [Microsoft Defenderウイルス対策の常時オンの保護と監視を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) |
| スキャン | 電子メールスキャンを有効にする | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | 再解析ポイントのスキャンを有効にする | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | マップされたネットワーク ドライブでフル スキャンを実行する | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | アーカイブ ファイルのスキャン | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | クイック スキャン中に除外されたファイルとディレクトリをスキャンする | [スキャン オプションの構成: 設定と場所](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus#settings-and-locations) |
| スキャン | パックされた実行可能ファイルをスキャンする | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | スキャン スクリプト | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)<br>[「Defender/AllowScriptScanning](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender)」も参照してください。 |
| スキャン | リムーバブル ドライブをスキャンする | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | アーカイブ ファイルをスキャンする最大深度を指定する | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | スキャン中の CPU 使用率の最大割合を指定する | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | スキャンするアーカイブ ファイルの最大サイズを指定する | [Microsoft Defender ウイルス対策でスキャン オプションを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) |
| スキャン | スケジュールされたスキャンを実行する曜日を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | 1 日あたりのクイック スキャンを実行する間隔を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | スケジュールされたスキャンに使用するスキャンの種類を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | 毎日のクイック スキャンの時間を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | スケジュールされたスキャンを実行する時刻を指定する | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | スケジュールされたスキャンは、コンピューターがオンになっているが使用中ではない場合にのみ開始します | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| スキャン | スキャンを行わずに X 日後にクイック スキャンをトリガーする | [スキャン オプションの構成: 設定と場所](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus#settings-and-locations) |
| セキュリティ インテリジェンスの更新プログラム | Microsoft Update からのセキュリティ インテリジェンス更新プログラムを許可する | [モバイル デバイスと仮想マシン (VM) の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-updates-mobile-devices-vms-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | バッテリー電源で実行するときにセキュリティ インテリジェンスの更新を許可する | [モバイル デバイスと仮想マシン (VM) の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-updates-mobile-devices-vms-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | Microsoft Defenderウイルス対策による従量制課金接続経由での更新と通信を許可する | [Microsoft Defender ウイルス対策の更新プログラムを管理し、古くなったエンドポイントをスキャンする](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | Microsoft MAPS への定義ベースのレポートを無効にする通知を許可する | [イベントベースの強制更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | Microsoft MAPS へのレポートに基づいてリアルタイムのセキュリティ インテリジェンス更新プログラムを許可する | [イベントベースの強制更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | 起動時に最新のウイルスとスパイウェアのセキュリティ インテリジェンスを確認する | [イベントベースの強制更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンス更新プログラムをダウンロードするためのファイル共有を定義する | [Microsoft Defenderウイルス対策保護とセキュリティ インテリジェンスの更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | VDI クライアントのセキュリティ インテリジェンスの場所を定義する | [リモート デスクトップまたは VDI でMicrosoft Defenderウイルス対策を構成する: グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus#group-policy) |
| セキュリティ インテリジェンスの更新プログラム | キャッチアップ セキュリティ インテリジェンスの更新が必要になるまでの日数を定義する | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | スパイウェア セキュリティ インテリジェンスが古いと見なされるまでの日数を定義する | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | ウイルス セキュリティ インテリジェンスが古いと見なされるまでの日数を定義する | [最新でないエンドポイント用の更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-outdated-endpoints-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する | [Microsoft Defenderウイルス対策保護とセキュリティ インテリジェンスの更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | 起動時にセキュリティ インテリジェンス更新プログラムを開始する | [イベントベースの強制更新プログラムを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンス更新を確認する曜日を指定する | [保護更新プログラムをダウンロードして適用するタイミングを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンス更新プログラムのチェック間隔を指定する | [保護更新プログラムをダウンロードして適用するタイミングを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンス更新プログラムのチェック時間を指定する | [保護更新プログラムをダウンロードして適用するタイミングを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-update-schedule-microsoft-defender-antivirus) |
| セキュリティ インテリジェンスの更新プログラム | セキュリティ インテリジェンスの更新後にスキャンを有効にする | [スケジュールされたクイックスキャンまたはフルMicrosoft Defenderウイルス対策スキャンについて](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans) |
| 脅威 | 検出されたときに既定のアクションを実行しない脅威アラート レベルを指定する | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |
| 脅威 | 検出されたときに既定のアクションを実行しない脅威を指定する | [Microsoft Defenderウイルス対策スキャンの修復を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-remediation-microsoft-defender-antivirus) |

ヒント

"マップされたネットワーク ドライブでフル スキャンを実行する" を使用する代わりに、Network-Attached ストレージ (NAS) または記憶域ネットワーク (SAN) がある場合は、Microsoft Defender ウイルス対策エンジンでインターネット コンテンツ 適応プロトコル (ICAP) スキャンを使用できます。 詳細については、「**[Tech Community Blog: MetaDefender ICAP with Windows Defender ウイルス対策: ハイブリッド環境の世界クラスのセキュリティ](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/metadefender-icap-with-windows-defender-antivirus-world-class/ba-p/800234)**」を参照してください。

**パフォーマンスのヒント**:さまざまな要因により、Microsoft Defender Antivirusは他のウイルスソフトと同様にエンドポイントデバイスでパフォーマンスの問題を引き起こすことがあります。 場合によっては、これらのパフォーマンスの問題を軽減するために、Microsoft Defenderウイルス対策のパフォーマンスを調整する必要がある場合があります。 Microsoft の **パフォーマンス アナライザー** は、パフォーマンスの問題を引き起こしている可能性があるファイル、ファイル パス、プロセス、およびファイル拡張子を判断するのに役立つ PowerShell コマンド ライン ツールです。 パフォーマンス アナライザーを使用して収集した情報を使用して、パフォーマンスの問題をより適切に評価し、修復アクションを適用できます。 詳細については、「[Microsoft Defender ウイルス対策のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus"} -->
## Microsoft Intuneを使用してMicrosoft Defenderウイルス対策を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus
- Summary: マネージドWindowsデバイス上でMicrosoft Defenderアンチウイルスポリシーの設定方法を学び、キャッチアップスキャンの動作も含めてMicrosoft Intuneを活用する方法を学びましょう。

管理されたWindowsデバイスでMicrosoft Defender Antivirusを設定するには、Microsoft Intuneを使用してください。 利用可能なポリシー設定、値、デフォルト、推奨設定を確認してください。

### サポートされているプラットフォームと Intune の互換性

以下のプラットフォームでIntuneを通じてMicrosoft Defender Antivirusを管理できます:

- Intune に登録されている Windows デバイス
- Windows Serverデバイスは[Microsoft Defender for Endpointセキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)で管理されています

Microsoft Defenderのウイルス対策設定は[、Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/what-is-intune)または[Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/core/understand/introduction)を使って設定できます。

重要

[Windows 10](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-end-of-support)は2025年10月14日にサポート終了となりました。 Windows 10デバイスは引き続きIntuneに登録し、適格な機能を利用できますが、機能は保証されておらず、変動することがあります。

注:

Microsoft IntuneはMicrosoft Defender for Endpointとは別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、Intuneを単独のサブスクリプションやアドオンとして購入することもできます。 ライセンスの詳細については、[Microsoft Intuneライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)をご覧ください。 Intuneを使わない場合は、Microsoft Defender Antivirusの他の設定方法については、[管理および設定ツールに関する参考文献](https://learn.microsoft.com/ja-jp/defender-endpoint/configuration-management-reference-microsoft-defender-antivirus)をご覧ください。

### IntuneでMicrosoft Defenderウイルス対策設定を構成する

Microsoft IntuneでMicrosoft Defender Antivirusを設定するには、エンドポイントセキュリティの**アンチウイルス**ポリシーを使用してください。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

ポリシーを作成または修正する際は、この記事の **設定** タブにある設定をご利用ください。利用可能な設定やオプションの説明については 、「ポリシーと設定」をご覧ください。

詳細については、「[Intuneのエンドポイント セキュリティのウイルス対策ポリシー](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-antivirus-policy)」を参照してください。

### ポリシーと設定

以下のセクションでは、Intuneで設定可能なMicrosoft Defenderのウイルス対策ポリシー設定を一覧にしています。 各エントリには構成サービスプロバイダー(CSP)の参照と利用可能なオプションが含まれています。

#### アーカイブスキャンを許可する

CSP: [アーカイブ スキャンを許可する](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowarchivescanning)

この設定を使って、ZIPやCABファイルなどのアーカイブファイル内の悪意のあるソフトウェアのスキャンを設定できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはアーカイブファイルをスキャンします。 デバイスユーザーはアーカイブスキャンを無効にできます。
- **禁止**:アーカイブファイルは通常のスキャンではスキャンされませんが、指向スキャンではスキャンされます。
- **許可**:アーカイブファイルはスキャンされます。 このオプションをお勧めします。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### 動作の監視を許可する

CSP: [AllowBehaviorMonitoring](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowbehaviormonitoring)

この設定を使って行動モニタリングの設定をしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはリアルタイムの行動監視を可能にします。
- **禁止**:行動監視は無効です。
- **許可**:リアルタイムの行動監視が有効です。 このオプションをお勧めします。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### クラウドによる保護を有効にする

CSP: [AllowCloudProtection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowcloudprotection)

重要

Microsoftは、クラウド[保護を有効にしておく](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)ことを推奨しています。なぜなら、Microsoft Defender for Endpointの特定の機能はクラウド保護を有効にしている場合にのみ機能するためです。

この設定はMicrosoftアクティブプロテクションサービス(MAPS)へのメンバーシップを制御します。 MAPSは潜在的な脅威への対応方法や新たなマルウェアの拡散を防ぐ方法を決定するオンラインサービスです。

デバイス上で検出されたアイテムに関する情報は自動的に収集され、Microsoftに送信されます。

検出されたマルウェア、スパイウェア、および望ましくない可能性のあるソフトウェアについて、以下の情報が収集されています。

- ソフトウェアのソース。
- あなたやMicrosoft Defender Antivirusが適用するアクションと、そのアクションが成功するかどうか。
- ソフトウェアの場所。
- ファイル名。
- ソフトウェアの動作方法。
- ソフトウェアがデバイスに与える影響。

##### クラウドによる保護オプション

クラウドによる保護には、次のオプションを使用できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはクラウド配信による保護機能を有効にします。
- **禁止**:クラウド配信による保護はオフにされています。
- **許可:**クラウド配信の保護が有効です。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### メールスキャンを許可する

CSP: [AllowEmailScanning](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowemailscanning)

この設定を使ってメールスキャンの設定をしてください。 メールスキャンを有効にすると、Microsoft Defender Antivirusはオンデマンドおよびスケジュールスキャン中に対応メールボックスやメールファイルを解析します。 対応フォーマットにはDBX、MBX、MIMEがあります。 Outlook 2003以前の非UnicodeのPSTファイルもスキャン可能ですが、PSTファイル内の検出された脅威は修復できません。 現代のメールクライアントはメールスキャンに対応していません。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはメールスキャンをオフにします。
- **禁止**:メールスキャンはオフです。
- **許可**:メールスキャンが有効です。 このオプションをお勧めします。

#### マップされたネットワーク ドライブでフル スキャンを許可する

CSP: [マップされたネットワーク ドライブで完全スキャンを許可する](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowfullscanonmappednetworkdrives)

この設定を使ってマッピングされたネットワークドライブのスキャンを設定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはマッピングされたネットワークドライブをスキャンしません。
- **許可されていません**:マッピングされたネットワークドライブはスキャンされません。
- **許可:**マッピングされたネットワークドライブがスキャンされます。

#### リムーバブル ドライブのスキャンのフル スキャンを許可する

CSP: [リムーバブル ドライブのフル スキャンを許可](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowfullscanremovabledrivescanning)

この設定を使って、USBフラッシュドライブなどのリムーバブルドライブにマルウェアや不要なソフトウェアがないかフルスキャンでチェックするかどうかを制御できます。 この設定に関係なく、取り付けられた取り外し可能なドライブを素早くスキャンしてください。 カスタムスキャンは、スキャン対象として指定すると取り外し可能なドライブをチェックします。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはフルスキャン中に取り外し可能なドライブをチェックしません。
- **禁止**:フルスキャンでは取り外し可能なドライブはチェックされません。
- **許可:**フルスキャン、取り外し可能なドライブの確認。 このオプションをお勧めします。

#### ダウンロードしたすべてのファイルと添付ファイルのスキャンを許可する

CSP: [AllowIOAVProtection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowioavprotection)

この設定を使ってダウンロードしたファイルや添付ファイルのスキャンを設定できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはダウンロードされたすべてのファイルと添付ファイルをスキャンします。
- **禁止**:ダウンロードしたファイルや添付ファイルはスキャンされません。
- **許可**:ダウンロードしたファイルや添付ファイルはスキャンされます。 このオプションをお勧めします。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### Real-Time 監視を許可する

CSP: [AllowRealtimeMonitoring](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowrealtimemonitoring)

この設定を使ってMicrosoft Defender Antivirusのリアルタイム監視を有効または無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusがリアルタイム監視サービスを実行します。
- **禁止**:リアルタイム監視サービスはオフです。
- **許可:**リアルタイム監視サービスが有効になっています。 このオプションをお勧めします。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### ネットワークFilesのスキャンを許可する

CSP: [ネットワーク ファイルのスキャンを許可する](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowscanningnetworkfiles)

この設定を使って、ネットワーク経由でアクセスされるファイルのスケジュールスキャンやオンデマンドスキャンを設定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはネットワークファイルをスキャンします。
- **禁止**:ネットワークファイルはスキャンされません。
- **許可:**ネットワークファイルがスキャンされます。 このオプションをお勧めします。

#### スクリプトスキャンを許可する

CSP: [AllowScriptScanning](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowscriptscanning)

この設定を使ってMicrosoft Defenderのアンチウイルススクリプトスキャンを有効または無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはスクリプトスキャンを許可しています。
- **禁止**:スクリプトスキャンは無効化されています。
- **許可**:スクリプトスキャンおよび [アンチマルウェアスキャンインターフェース](https://learn.microsoft.com/ja-jp/defender-endpoint/amsi-on-mdav) が有効化されています。 このオプションをお勧めします。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### ユーザー UI アクセスを許可する

CSP: [AllowUserUIAccess](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowuseruiaccess)

この設定を使って、デバイスユーザーがMicrosoft Defenderのユーザーインターフェースや通知にアクセスできるかどうかを制御できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはユーザーインターフェースや通知へのアクセスを許可しています。
- **禁止**:デバイスユーザーはユーザーインターフェースにアクセスできず、通知も抑制されます。
- **許可**:デバイスユーザーはユーザーインターフェースにアクセスし、通知を受け取ることができます。 このオプションをお勧めします。

#### 平均 CPU 負荷率

CSP: [AvgCPULoadFactor](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#avgcpuloadfactor)

この設定を使って、Microsoft Defender Antivirusスキャンの最大CPU負荷率を指定してください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defenderウイルス対策スキャンの目標平均CPU使用量は50%です。
- **[0-100]**:スキャンの目標最大平均CPU使用量を設定します。 この価値はスキャンエンジンの指針であり、厳密な制限ではありません。 0または100の値はCPUのスロットリングを無効にします。 手動スキャンではこの設定は無視されます。

#### 最大深度をアーカイブする

CSP: [ArchiveMaxDepth](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationarchivemaxdepth)

この設定を使って、スキャンのためにアーカイブファイルから抽出する最大フォルダ深度を指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはスキャン時のアーカイブ抽出深度を制限しません。
- **[0-4294967295]**: アーカイブはポリシーで指定されたフォルダ深度まで解凍されます。

#### アーカイブ最大サイズ

CSP: [アーカイブマックスサイズ](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationarchivemaxsize)

この設定を使って、抽出およびスキャンするアーカイブファイルの最大サイズ(KB)を指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはスキャンにアーカイブサイズの制限を適用していません。
- **[0-4294967295]**:指定された最大サイズより小さいアーカイブは抽出・スキャンされます。

#### スキャンを実行する前に署名を確認する

CSP: [スキャンを実行する前にシグネチャを確認する](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#checkforsignaturesbeforerunningscan)

この設定を使って、Microsoft Defender Antivirusが新しいセキュリティインテリジェンスをスケジュールされたスキャン前にチェックするかどうかを制御できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは既存のセキュリティインテリジェンスを使ってスキャンを開始します。
- **無効:**スキャンは既存のセキュリティインテリジェンスから始まります。
- **有効:**Microsoft Defender Antivirusはスキャン開始前に新しいセキュリティインテリジェンスをチェックします。 このオプションをお勧めします。

#### クラウド ブロックのレベル

CSP: [CloudBlockLevel](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#cloudblocklevel)

重要

この設定を設定する前に **「クラウド保護を許可** 」を有効にしてください。

このポリシー設定は、疑わしいファイルをブロックおよびスキャンするときにウイルス対策Microsoft Defender使用する強度のレベルを制御します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defenderウイルスブロックレベルは`0x0`です。
- **(0x0) デフォルト状態**:デフォルトのMicrosoft Defenderウイルスブロックレベルを使用。
- **(0x2)ハイ**:クライアントのパフォーマンスを最適化しながら、未知のファイルを積極的にブロックする。 この方法は偽陽性のリスクを増やし、推奨されます。
- **(0x4)ハイプラス**:未知ファイルを積極的にブロックし、より強化した保護措置を適用。 このオプションはクライアントのパフォーマンスに影響を与える可能性があります。
- **(0x6)ゼロトレランス**:未知の実行ファイルはすべてブロックせよ。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### クラウド延長タイムアウト

CSP: [CloudExtendedTimeout](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#cloudextendedtimeout)

この設定を使って、Microsoft Defender Antivirusがクラウド上でスキャン中に疑わしいファイルをブロックする時間を延長してください。 デフォルトのクラウドチェックタイムアウトは10秒です。 最大50秒まで加算でき、最大60秒のタイムアウトが可能です。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusのクラウドチェックタイムアウトは10秒です。
- **[0-50]**: 指定された秒数をデフォルトのタイムアウトに加えます。 推奨値は 50 です。

#### クリーニングされたマルウェアを保持する日数

CSP: [DaysToRetainCleanedMalware](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#daystoretaincleanedmalware)

この設定を使って、アイテムを隔離してから取り出すまでに何日保存するかを指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはアイテムを90日間隔離します。
- **0**:アイテムは無期限に隔離されたままで、自動的に削除されません。
- **[1-90]**:指定された日数を過ぎると、品目は隔離から撤去されます。

#### キャッチアップ フル スキャンを無効にする

CSP: [DisableCatchupFullScan](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#disablecatchupfullscan)

この設定を使って、スケジュールされたフルスキャンの遅れた後にキャッチアップのフルスキャンが実行されるかどうかを制御できます。 設定名が **Disable**で始まるため、設定を有効にするとキャッチアップフルスキャンが無効になり、無効化するとフルスキャンが可能になります。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはキャッチアップのフルスキャンを無効にします。
- **無効**: キャッチアップのフルスキャンは有効です。 デバイスが連続して予定されたフルスキャンを2回逃した場合、次にサインインした際にキャッチアップフルスキャンが始まります。 キャッチアップスキャンには設定されたスケジュールスキャンが必要です。
- **有効(デフォルト):**キャッチアップのフルスキャンは無効です。

#### キャッチアップ クイック スキャンを無効にする

CSP: [DisableCatchupQuickScan](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#disablecatchupquickscan)

この設定を使って、スケジュールされたクイックスキャンを逃した後にキャッチアップクイックスキャンが実行されるかどうかを制御できます。 設定名が **Disable**で始まるため、設定を有効にするとキャッチアップクイックスキャンが無効になり、無効化するとクイックスキャンが可能になります。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはキャッチアップクイックスキャンを無効にします。
- **無効:**追いつきクイックスキャンが有効です。 デバイスが連続して2回のスケジュールされたクイックスキャンを逃した場合、次にデバイスの電源オンまたはスリープや休止状態から再開した際にキャッチアップクイックスキャンが開始されます。 キャッチアップスキャンには設定されたスケジュールスキャンが必要です。
- **有効(デフォルト):**キャッチアップクイックスキャンは無効です。

#### 低 CPU 優先度を有効にする

CSP: [EnableLowCPUPriority](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#enablelowcpupriority)

この設定を使って、スケジュールスキャンが低いCPU優先度を使うかどうかを制御できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはスケジュールスキャンのCPU優先度を変更しません。
- **無効**:スケジュールスキャンのCPU優先度は変更されていません。
- **有効:**スケジュールスキャンはCPU優先度が低いです。

#### ネットワーク保護を有効にする

CSP: [EnableNetworkProtection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#enablenetworkprotection)

この設定を使ってネットワーク保護を設定し、フィッシング詐欺やエクスプロイト、その他の悪意のあるコンテンツをホストする可能性のある危険なドメインへのアクセスを防ぎます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはユーザーやアプリケーションが危険なドメインに接続するのをブロックしません。
- **無効化**:ユーザーやアプリケーションは危険なドメインへの接続をブロックされません。
- **有効(ブロックモード):**ユーザーやアプリケーションは危険なドメインへのアクセスをブロックします。 このオプションをお勧めします。
- **有効(監査モード):**ユーザーやアプリケーションは危険なドメインにアクセスできます。 ブロックモードでネットワーク保護がブロックするイベントはイベントログに記録されます。

#### 除外された拡張機能

CSP: [除外される拡張機能](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedextensions)

この設定を使って、スキャンから除外するファイル拡張子を指定します。 詳細については、「 [ファイル拡張子およびフォルダの場所に基づく除外事項](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」をご覧ください。

#### 対象外のパス

CSP: [除外パス](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedpaths)

この設定を使って、スキャンから除外するディレクトリパスを指定します。 詳細については、「 [ファイル拡張子およびフォルダの場所に基づく除外事項](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」をご覧ください。

#### 除外されたプロセス

CSP: [ExcludedProcesses](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#excludedprocesses)

この設定を使って、プロセスがスキャンされずに開けるファイルを指定します。 詳細については、「 [ファイル拡張子およびフォルダの場所に基づく除外事項](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」をご覧ください。

注:

改ざん防止を有効にすると、既存の除外事項は変更できず、新しい除外事項は改 [ざん防止の条件を満たし](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-antivirus-exclusions)ない限り追加できません。

重要

除外を定義すると、Microsoft Defenderウイルス対策によって提供される保護が減ります。 除外を作成する前にリスクを評価し、必要なデバイスにのみ適用してください。 すべてのデバイスで除外が必要なわけではない場合は、**Microsoft DefenderのAntivirus exclusions**ポリシータイプを使い、除外が必要な特定のグループにのみ割り当ててください。

#### PUA保護

CSP: [PUAProtection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#puaprotection)

この設定を使って、潜在的に不要なアプリケーション(PUA)の検出を設定しましょう。 ダウンロードされたりインストールしようとした際に、不要なソフトウェアをブロック、監査、または許可することができます。

- **設定されていない**場合:ポリシーは値を設定しません。 Microsoft Defenderのアンチウイルスのデフォルトは、Windowsバージョン、セキュリティインテリジェンスバージョン、Smart App Controlの利用可能性、そしてデバイスがDefender for Endpointにオンボーディングされているかどうかに依存します。 詳細は「 [デフォルトPUA保護設定](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus#microsoft-defender-antivirus-and-pua-protection)」をご覧ください。
- **無効:**PUA保護をオフにし、望ましくないソフトウェアはブロックされません。
- **ブロック**:PUA保護をオンにし、不要なソフトウェアをブロックします。 このオプションをお勧めします。
- **監査モード**:不要なソフトウェアはブロックされません。 PUA保護がブロックモードでブロックするイベントはイベントログに記録されます。

#### リアルタイム スキャン方向

CSP: [リアルタイムスキャンディレクション](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#realtimescandirection)

この設定を使って、監視を完全に無効にせずに受信・送信ファイルの監視を設定することができます。 この設定は、パフォーマンスを維持するために一方向のスキャンを無効にしなければならない場合、ファイル活動量が多いサーバーに有用です。 サーバーロールに基づいて適切な構成を評価してください。

この構成はNTFSボリュームにのみ適用されます。 Microsoft Defender Antivirusは、他のファイルシステムタイプにおけるファイルやプログラムの活動を完全に監視します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは受信ファイルと送信ファイルを監視します。
- **すべてのファイルを監視する(双方向):**受信・送信ファイルをスキャンする。 このオプションが既定値です。
- **受信ファイルを監視する**:受信ファイルのみをスキャンする。
- **送信ファイルの監視:**送信ファイルのみをスキャンします。

#### スキャン パラメーター

CSP: [スキャンパラメータ](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#scanparameter)

この設定を使って、スケジュールされたスキャンのスキャンタイプを指定します。 この設定は **スケジュールスキャンデイ** および **スケジュールスキャン時間**と連携しています。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはクイックスキャンを使用します。
- **クイックスキャン(デフォルト):**Microsoft Defender Antivirusはスケジュールされたクイックスキャンを実行します。
- **フルスキャン**:Microsoft Defender Antivirusはスケジュールされたフルスキャンを実行します。

#### クイック スキャン時間をスケジュールする

CSP: [ScheduleQuickScanTime](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#schedulequickscantime)

この設定を使って、1日のクイックスキャンの時間を指定します。 午前0時からの経過分数を入力してください。 この設定はスキャン **パラメータ**、スキャン日の **スケジュール**、スキャン **のスケジュール**とは連携しません。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはこの設定で制御される日次クイックスキャンを実行しません。
- **[0-1380]**:毎日のクイックスキャンは指定された時間に実行されます。

#### スキャン日のスケジュール

CSP: [ScheduleScanDay](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#schedulescanday)

この設定を使って、スケジュールされたスキャンの曜日を指定します。 スキャンを毎日実行するか、実行しないかも設定できます。 この設定はスキャンの種類を制御する **スキャンパラメータ**や **スケジュールスキャン時間**と連携します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは毎日スケジュールされたスキャンを実行します。
- **毎日(デフォルト):**毎日スケジュールされたスキャンが行われます。
- **日曜・月・火・水・木・金・土曜**:週に一度、指定された日に定期スキャンが行われます。
- **スケジュールスキャンなし**:スケジュールされたスキャンは実行されません。

#### スキャン時間をスケジュールする

CSP: [ScheduleScanTime](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#schedulescantime)

この設定を使って、スケジュールされたスキャンの時間を指定します。 午前0時からの経過分数を入力してください。 デフォルト値は120分で、午前2時に対応します。 この設定は **スキャンパラメータ** および **スケジュースキャンデイ**と連動します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトで、Microsoft Defender Antivirusのスキャン時間は午前2時です。
- **[0-1380]**:指定された時間に予定されたスキャンが実行されます。

#### 署名の更新フォールバック順序

CSP: [SignatureUpdateFallbackOrder](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#signatureupdatefallbackorder)

この設定を使って、セキュリティインテリジェンスの更新情報源に連絡する順序を指定してください。 パイプ分離された文字列を入力し、希望の順序でソースをリストアップします。 利用可能な値は `InternalDefinitionUpdateServer`、 `MicrosoftUpdateServer`、 `MMPC`、 `FileShares`があります。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはセキュリティインテリジェンスの更新ソースにデフォルトの順序で連絡します。
- **有効**:セキュリティインテリジェンスの更新情報源は指定された順序で連絡を取る。

#### 署名更新ファイル共有ソース

CSP: [署名更新ファイル共有ソース](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#signatureupdatefilesharessources)

この設定を使って、セキュリティインテリジェンスの更新用にユニバーサルネーミングコンベンション(UNC)ファイル共有ソースを設定します。 Microsoft Defender Antivirus が参照する順序でソースを列挙したパイプ区切りの文字列を入力してください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusのソースリストは空で、ファイル共有のソースには連絡されません。
- **有効:**指定されたファイル共有ソースに順番に連絡します。

#### 署名の更新間隔

CSP: [SignatureUpdateInterval](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#signatureupdateinterval)

この設定を使って、セキュリティインテリジェンスの更新チェック間の時間を指定します。 デフォルトの間隔は8時間です。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは8時間ごとにアップデートをチェックします。
- **0**: Microsoft Defender Antivirusは新しいセキュリティインテリジェンスのためのスケジュールチェックを実行しません。
- **[1-24]**: Microsoft Defender Antivirusは指定された間隔でアップデートをチェックします。 推奨される値は 4 です。

#### サンプルの送信同意

CSP: [SubmitSamplesConsent](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#submitsamplesconsent)

MAPSテレメトリが有効になった場合、この設定を使ってサンプル提出の設定をしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは安全なサンプルを自動的に送信します。
- **常にプロンプト:**ファイル提出前にデバイスユーザーに同意を求めるよう促されます。
- **安全なサンプルを自動的に送信する**:通常、個人識別情報(PII)を含まないファイル、例えば `.bat`、 `.scr`、 `.dll`、 `.exe` ファイルは自動的に送信されます。 デバイスのユーザーは、PIIを含む可能性のあるファイルが送信される前に、確認を求められます。
- **送信しない**:ファイルのサンプルは送信されません。 このオプションはファイルサンプル解析に基づく一目でブロックを防ぎます。 検出メタデータは送信されます。
- **すべてのサンプルを自動的に送信する**:すべてのサンプルは自動的に送信されます。 このオプションをお勧めします。

#### ローカル 管理マージを無効にする

CSP: [DisableLocalAdminMerge](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablelocaladminmerge)

この設定が無効になると、ローカル管理者はWindows セキュリティアプリ、ローカルグループポリシーエディター、またはサポートされているPowerShellコマンドレットを使って[Microsoft Defender Antivirusのローカルポリシーオーバーライドを設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus)できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはローカル管理者の統合を可能にします。
- **ローカル管理者のマージを有効にする(デフォルト):**ローカル管理者が設定したユニークな優先項目は有効なポリシーに統合されます。 設定が衝突する場合は、管理されたIntuneのポリシー設定がローカルの設定を上書きします。
- **ローカル管理者の統合を無効に**する:有効なポリシーには管理が定義した設定のみが使用されます。 管理された設定はローカルの設定を上書きします。 このオプションをお勧めします。

#### アクセス保護の許可

CSP:[AllowOnAccessProtection(アクセス保護許可](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowonaccessprotection))

この設定を使ってファイルやプログラムの活動監視を設定しましょう。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはファイルやプログラムの活動を監視します。
- **許可:**ファイルおよびプログラムの活動が監視されます。
- **許可されていません**:ファイルやプログラムの活動は監視されません。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### 脅威重大度の既定のアクション

CSP: [ThreatSeverityDefaultAction](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#threatseveritydefaultaction)

この設定を使って、各脅威アラートレベルごとに自動修復アクションをカスタマイズできます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはセキュリティインテリジェンスアップデートで指定されたアクションを適用します。
- **クリーン**:ファイルの復元と消毒を試みます。
- **隔離:**ファイルを隔離に移動します。
- **削除**:デバイスからファイルを削除してください。
- **許可**:追加の行動を取らずにファイルを許可する。
- **ユーザー定義**:デバイスユーザーがアクションを選択できるようにします。
- **ブロック**:ブロックファイルの実行。

この設定の変更は、改ざん防止が有効になっている場合は適用されません。

#### ネットワーク保護のダウン レベルを許可する

CSP: [AllowNetworkProtectionDownLevel](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationallownetworkprotectiondownlevel)

この設定を使って、RS3以前のWindowsバージョンでネットワーク保護がブロックモードか監査モードを使用できるかを制御できます。 この設定が無効になると **、「ネットワーク保護を有効にする** 」値は無視されます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは以前のWindowsバージョンでネットワーク保護を無効化します。
- **有効:**以前のWindowsバージョンではネットワーク保護が有効です。
- **無効:**以前のWindowsバージョンではネットワーク保護が無効になっています。

#### Win Server でデータグラム処理を許可する

CSP: [AllowDatagramProcessingOnWinServer](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationallowdatagramprocessingonwinserver)

この設定を使って、ネットワーク保護がWindows Serverでデータグラム処理を有効にできるかどうかを制御できます。 この設定が無効になると **、「データグラム処理を無効に** する」値は無視され、データグラム検査も無効になります。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはWindows Serverのデータグラム処理を無効にします。
- **有効:**Windows Serverでデータグラム処理が有効です。
- **無効:**Windows Serverでデータグラム処理が無効化されています。

#### Dns over Tcp 解析を無効にする

CSP: [DisableDnsOverTcpParsing](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablednsovertcpparsing)

この設定を使って、ネットワーク保護のためにDNS over TCP解析を無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはDNSをTCPによる解析を可能にします。
- **有効:**DNSオーバーTCP解析は無効です。
- **無効:**DNSオーバーTCP解析が有効です。

#### Http 解析を無効にする

CSP: [DisableHttpParsing](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablehttpparsing)

この設定を使ってネットワーク保護のためにHTTP解析を無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはHTTPパーシングを有効にします。
- **有効:**HTTP解析は無効です。
- **無効:**HTTP解析が有効です。

#### Ssh 解析を無効にする

CSP: [DisableSshParsing](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablesshparsing)

この設定を使って、ネットワーク保護のためにSecure Shell(SSH)解析を無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはSSHパーシングを有効にします。
- **有効:**SSH解析は無効です。
- **無効:**SSHパーシングが有効です。

#### Tls 解析を無効にする

CSP: [DisableTlsParsing](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisabletlsparsing)

この設定を使って、ネットワーク保護のためにトランスポート層セキュリティ(TLS)解析を無効にしてください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender AntivirusはTLS解析を有効にします。
- **有効:**TLS解析は無効です。
- **無効:**TLS解析が有効です。

#### エンジン更新チャネル

CSP: [エンジンアップデートチャンネル](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationengineupdateschannel)

この設定を使って、月次段階的な展開中にデバイスがMicrosoft Defender Antivirusエンジンのアップデートを受け取るタイミングを指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは段階的な展開中にデバイスを自動的に最新の状態に保ちます。 このオプションはほとんどのデバイスに適しています。
- **ベータチャンネル**:デバイスが最初にアップデートを受け取ります。 限られた数のテストデバイスでこのチャネルを使って、問題を特定しMicrosoftに報告してください。 Windows Insider Program内のデバイスはデフォルトでこのチャネルを使用します。
- **現在のチャネル(プレビュー):**デバイスは月次段階的な展開の初期段階でアップデートを受け取ります。 このチャンネルは、プリプロダクションや検証環境に推奨されます。
- **現在のチャネル(ステージング):**デバイスは初期の展開段階後にアップデートを受け取ります。 このチャネルを、10%のような少数の代表的な生産機器群に適用します。
- **現行チャネル(広域):**段階的な展開が完了した後、デバイスはアップデートを受け取ります。 このチャンネルを生産機器に広く適用してください。
- **クリティカル - 時間遅延**:デバイスは48時間の遅延後にアップデートを受け取ります。 このチャンネルは重要な環境でのみご利用ください。

#### 従量制課金接続の更新

CSP: [MeteredConnectionUpdates](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationmeteredconnectionupdates)

この設定を使って、管理デバイスがメーター接続を通じてアップデートを受けられるかどうかを制御してください。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは通信回線を通じたアップデートを許可していません。
- **許可されている**:管理デバイスはメーター接続を通じてアップデートを受けられます。
- **許可されていません**:管理デバイスはメーター接続を通じてアップデートを受け取れません。

#### プラットフォーム更新チャネル

CSP: [プラットフォームアップデートチャンネル](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationplatformupdateschannel)

この設定を使って、月次段階的な展開中にデバイスがMicrosoft Defender Antivirusプラットフォームのアップデートを受け取るタイミングを指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusは段階的な展開中にデバイスを自動的に最新の状態に保ちます。 このオプションはほとんどのデバイスに適しています。
- **ベータチャンネル**:デバイスが最初にアップデートを受け取ります。 限られた数のテストデバイスでこのチャネルを使って、問題を特定しMicrosoftに報告してください。 Windows Insider Program内のデバイスはデフォルトでこのチャネルを使用します。
- **現在のチャネル(プレビュー):**デバイスは月次段階的な展開の初期段階でアップデートを受け取ります。 このチャンネルは、プリプロダクションや検証環境に推奨されます。
- **現在のチャネル(ステージング):**デバイスは初期の展開段階後にアップデートを受け取ります。 このチャネルを、10%のような少数の代表的な生産機器群に適用します。
- **現行チャネル(広域):**段階的な展開が完了した後、デバイスはアップデートを受け取ります。 このチャンネルを生産機器に広く適用してください。
- **クリティカル - 時間遅延**:デバイスは48時間の遅延後にアップデートを受け取ります。 このチャンネルは重要な環境でのみご利用ください。

#### セキュリティ インテリジェンス更新チャネル

CSP: [セキュリティインテリジェンスアップデートチャンネル](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationsecurityintelligenceupdateschannel)

この設定を使って、日々の段階的な展開中にデバイスがMicrosoft Defender Antivirusセキュリティインテリジェンスアップデートを受け取るタイミングを指定します。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoftは段階的な展開中にデバイスをチャネルに割り当てます。 割り当てられたチャネルは早期にアップデートを受け取ることがあり、これは本番環境や重要なデバイスには適さない場合があります。
- **現在のチャネル (ステージング)**: **現在のチャネル (ブロード)**と同じタイミングでロールアウトします。
- **現行チャネル(広域):**段階的な展開が完了した後、デバイスはアップデートを受け取ります。 このチャネルは、生産機器にも広く適用してください。

#### タスク時間のスケジュールをランダム化する

CSP: [スケジュールされたタスクの時刻をランダム化](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationrandomizescheduletasktimes)

この設定を使ってスケジュールされたタスクのランダム化をオンまたはオフにしてください。 ランダム化は、仮想マシンや仮想デスクトップインフラ(VDI)展開におけるリソース使用の分散に役立ちます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusはスケジュールされたタスクをランダム化します。
- **スケジュールされたスキャンのランダム化期間を拡大または狭める(デフォルト):** **スケジューラランダム化時間**を使って1時間から23時間までのランダム化ウィンドウを指定してください。
- **スケジュールされたタスクはランダム化されません**:スケジュールされたタスクはランダム化なしで実行されます。

#### スケジューラのランダム化時間

CSP: [スケジューラーランダム化時間](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationschedulerrandomizationtime)

この設定を使ってスケジューラのランダム化間隔を時間単位で設定できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、Microsoft Defender Antivirusのランダム化間隔は4時間です。
- **[1-23]**: 指定された時間数内でスケジュールされたタスクがランダム化されます。

#### Core Service ECS 統合を無効にする

CSP: [DisableCoreServiceECSIntegration](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablecoreserviceecsintegration)

この設定を使って、Defenderコアサービスの実験・構成サービス(ECS)統合を制御できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、DefenderコアサービスはECSを使用しています。
- **Defenderのコアサービスは、Experimentation and Configuration Service(ECS)を用いて組織固有の重要な修正を迅速に提供**します。ECS統合は有効化されています。
- **Defender コア サービスは、実験および構成サービス (ECS) の使用を停止します。 修正プログラムは、セキュリティ インテリジェンスの更新プログラムを通じて引き続き配信されます。**: ECS統合は無効です。

#### コア サービス テレメトリを無効にする

CSP: [DisableCoreServiceTelemetry](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisablecoreservicetelemetry)

この設定を使って、DefenderコアサービスのOneDsCollectorテレメトリーを制御できます。

- **設定されていない**場合:ポリシーは値を設定しません。 デフォルトでは、DefenderコアサービスはOneDsCollectorフレームワークを使用しています。
- **DefenderコアサービスはOneDsCollectorフレームワークを用いてテレメトリを迅速に収集します**。OneDsCollectorテレメトリは有効化されています。
- **DefenderコアサービスはOneDsCollectorフレームワークを使わず、テレメトリの迅速な収集を停止し、低パフォーマンスや誤検知などの問題を迅速に認識・対処するMicrosoftの能力に影響を及ぼしています**。OneDsCollectorのテレメトリは無効化されています。

ヒント

- エンドポイントセキュリティポリシーの管理については、「[Microsoft Intuneのエンドポイントセキュリティ管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security)」をご覧ください。
- 他のプラットフォーム向けのMicrosoft Defender Antivirus情報については、以下をご覧ください:

    - [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
    - [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
    - [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
    - [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
    - [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
    - [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
    - [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
- Microsoft Defender Antivirusは他のウイルス対策ソフトと同様に、エンドポイントのパフォーマンスに影響を与えることがあります。 Microsoft Defender Antivirusパフォーマンスアナライザーを使って、パフォーマンス問題を引き起こす可能性のあるファイル、パス、プロセス、ファイル拡張子を特定しましょう。 分析ツールの報告は以下の通りです。

    - スキャン時間に影響する上位パス
    - スキャン時間に影響する上位のファイル
    - スキャン時間に影響を与える上位プロセス
    - スキャン時間に影響を与える上位のファイル拡張子
    - 例えば、組み合わせ:
        - 拡張子あたりの上位ファイル数
        - 拡張機能ごとの上位パス
        - パスあたりの上位プロセス数
        - ファイルあたりの上位スキャン数
        - プロセスごとのファイルあたりの上位スキャン数

    その結果をもとにパフォーマンスの問題を評価し、是正措置を選択してください。 詳細については、「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus"} -->
## PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus
- Summary: Windows 10とWindows 11では、PowerShell コマンドレットを使用して、スキャンの実行、セキュリティ インテリジェンスの更新、Microsoft Defenderウイルス対策の設定の変更を行うことができます。

PowerShell を使用して、Microsoft Defender ウイルス対策のさまざまな機能を実行できます。 コマンド プロンプトやコマンド ラインと同様に、PowerShell はタスク ベースのコマンド ライン シェルであり、特にシステム管理用に設計されたスクリプト言語です。 詳細については、 [PowerShell のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/powershell/scripting/overview)。

コマンドレットとその関数と使用可能なパラメーターの一覧については、「[Microsoft Defenderウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender)」トピックを参照してください。

PowerShell コマンドレットは、ソフトウェアを構成するためにグラフィカル ユーザー インターフェイス (GUI) に依存しないWindows Server環境で最も便利です。

注:

PowerShell コマンドレットは、Microsoft Configuration Manager、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/intune/configmgr)、[MICROSOFT DEFENDER](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus)[ウイルス対策グループ ポリシー ADMX テンプレート](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store)などの完全なネットワーク ポリシー管理インフラストラクチャの代わりに使用しないでください。

PowerShell で行われた変更は、変更がデプロイまたは行われるエンドポイントのローカル設定に影響します。 PowerShell ではエンドポイント上のローカル設定のみが変更されるため、Microsoft Defender for Endpoint セキュリティ設定の管理、Microsoft Intune、Microsoft Configuration Manager テナント アタッチ、またはグループ ポリシーを使用したポリシーの展開によって、PowerShell による変更が上書きされる可能性があります。

[ローカル ポリシーのオーバーライドを使用してローカルでオーバーライドできる設定を構成できます](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus)。

PowerShell は通常、フォルダー `%SystemRoot%\system32\WindowsPowerShell`の下にインストールされます。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

### Microsoft Defenderウイルス対策 PowerShell コマンドレットを使用する

ウイルス対策 PowerShell コマンドレットMicrosoft Defender実行するには、次の手順に従います。

1. Windows 検索バーに「 **powershell**」と入力します。
2. 結果から **[Windows PowerShell**] を選択してインターフェイスを開きます。
3. PowerShell コマンドとパラメーターを入力します。

注:

管理者モードで PowerShell を開く必要がある場合があります。 [スタート] メニューの項目を右クリックし、[ **管理者として実行** ] をクリックし、アクセス許可プロンプトで [ **はい** ] をクリックします。

追加のパラメーターや例など、Defender PowerShell コマンドレットの完全なオンライン ドキュメントを表示するには、次のコマンドを使用します。

```PowerShell
Get-Help <cmdlet> -Online
```

ローカルにキャッシュされたヘルプを取得するには、 `-online` パラメーターを省略します。

#### 一般的なMicrosoft Defenderウイルス対策 PowerShell コマンドレット

Microsoft Defenderウイルス対策は、PowerShell コマンドレットを使用して構成できます。 これらは、構成と管理のためのタスク ベースのコマンドです。 一般的なコマンドレットは次のとおりです。

- [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus): ウイルス対策Microsoft Defender状態と保護設定を確認します。
- [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference): 除外、スキャン スケジュール、クラウド配信保護などの基本設定を構成します。
- [Update-MpSignature](https://learn.microsoft.com/ja-jp/powershell/module/defender/update-mpsignature): セキュリティ インテリジェンスを更新します。
- [Start-MpScan](https://learn.microsoft.com/ja-jp/powershell/module/defender/start-mpscan): クイック スキャン、フル スキャン、またはカスタム スキャンをトリガーします。
- [Get-MpThreat](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpthreat) または [Get-MpThreatDetection](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpthreatdetection): 検出された脅威と修復された脅威を確認します。

構文とパラメーターの完全なオプションについては、「[Microsoft Defenderウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender)」を参照してください。

ヒント

- 他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

    - [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
    - [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
    - [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
    - [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
    - [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
    - [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
    - [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
- **パフォーマンスのヒント**: さまざまな要因により、ウイルス対策ソフトウェア (Microsoft Defenderウイルス対策を含む) によって、エンドポイント デバイスでパフォーマンスの問題が発生する可能性があります。 場合によっては、これらのパフォーマンスの問題を軽減するために、Microsoft Defenderウイルス対策のパフォーマンスを調整する必要がある場合があります。 Microsoft の **パフォーマンス アナライザー** は、パフォーマンスの問題を引き起こしている可能性があるファイル、ファイル パス、プロセス、およびファイル拡張子を判断するのに役立つ PowerShell コマンド ライン ツールです。 例:

    - スキャン時間に影響を与える上位のパス。
    - スキャン時間に影響を与える上位のファイル。
    - スキャン時間に影響を与える上位のプロセス。
    - スキャン時間に影響を与える上位のファイル拡張子。
    - 組み合わせ。 例:
        - 拡張子ごとの上位のファイル。
        - 拡張機能ごとの主要なパス。
        - パスごとの上位プロセス。
        - ファイルごとの上位スキャン。
        - ファイル別・プロセス別のスキャン数上位

    この情報を使用して、パフォーマンスの問題をより適切に評価し、修復アクションを適用できます。 詳細については、「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/use-wmi-microsoft-defender-antivirus"} -->
## WMI を使用してMicrosoft Defenderウイルス対策を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus
- Summary: WMI クラスとスクリプトを使用して、ローカルの Microsoft Defender ウイルス対策設定を取得、変更、更新します。 WMI がグループ ポリシー、Configuration Manager、Intune と共に適合する場所について説明します。

この記事では、Windows Management Instrumentation (WMI) のクラスとスクリプトを使用して、ローカル Windows エンドポイントMicrosoft Defenderウイルス対策設定を構成および管理する方法について説明します。

WMI は、設定を取得、変更、更新できるスクリプト インターフェイスです。

WMI の詳細については、 [Microsoft Developer Network System Administration ライブラリ](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/wmi-start-page)を参照してください。

Microsoft Defenderウイルス対策には、グループ ポリシーや他の管理ツールと同じ機能の大部分を実行するために使用できる特定の WMI クラスが多数用意されています。 多くのクラスは、 [Defender for Cloud PowerShell コマンドレット](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)に似ています。

[MSDN Windows Defender WMIv2 プロバイダーリファレンス ライブラリ](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)には、Microsoft Defender ウイルス対策に使用できる WMI クラスが一覧表示され、スクリプトの例が含まれています。

WMI で行われた変更は、変更が展開または行われるエンドポイントのローカル設定にのみ影響します。 WMI の変更はローカル設定にのみ影響するため、グループ ポリシー、Microsoft Configuration Manager、またはMicrosoft Intuneを使用したポリシーの展開では、WMI で行われた変更を上書きできます。

[ローカル ポリシーのオーバーライドを使用してローカルでオーバーライドできる設定を構成できます](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus)。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムがサポートされています。

- Windows

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)

ヒント

**パフォーマンスのヒント**他のウイルス対策ソフトウェアと同様に、ウイルス対策Microsoft Defenderさまざまな要因 (以下に示す例) が原因で、エンドポイント デバイスでパフォーマンスの問題が発生する可能性があります。 場合によっては、これらのパフォーマンスの問題を軽減するために、Microsoft Defenderウイルス対策のパフォーマンスを調整する必要がある場合があります。 Microsoft の **パフォーマンス アナライザー** は、パフォーマンスの問題を引き起こしている可能性のあるファイル、ファイル パス、プロセス、およびファイル拡張子を判断するのに役立つ PowerShell コマンド ライン ツールです。いくつかの例を次に示します。

- スキャン時間に影響を与える上位パス
- スキャン時間に影響を与える上位のファイル
- スキャン時間に影響を与える上位のプロセス
- スキャン時間に影響を与える上位のファイル拡張子
- 組み合わせ – 例:
    - 拡張子ごとに上位のファイル
    - 拡張機能ごとの上位パス
    - パスあたりの上位プロセス数
    - ファイルあたりの最多スキャン数
    - プロセスごとのファイルあたりの上位スキャン数

パフォーマンス アナライザーを使用して収集した情報を使用して、パフォーマンスの問題をより適切に評価し、修復アクションを適用できます。 「[Microsoft Defender ウイルス対策のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/user-roles"} -->
## ロールベースのアクセス制御のロールを作成および管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles
- Summary: ロールを作成し、ロールベースのアクセス制御実装の一部としてロールに割り当てられたアクセス許可を定義Microsoft Defender XDR

この記事では、Microsoft Defender for Endpointでロールベースのアクセス制御 (RBAC) のカスタム ロールを作成、編集、削除する方法について説明します。 各ロールのアクセス許可を定義し、そのロールをMicrosoft Entraセキュリティ グループに割り当てて、ポータル機能へのユーザー アクセスを制御できます。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

重要

2025 年 2 月 16 日から、新しいMicrosoft Defender for Endpointのお客様は統合 Role-Based Access Control (URBAC) にのみアクセスできます。 既存のお客様は、現在のロールとアクセス許可を保持します。 詳細については、「URBAC [Unified Role-Based Access Control (URBAC) for Microsoft Defender for Endpoint」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### ロールを作成し、ロールをMicrosoft Entra グループに割り当てる

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

次の手順では、Microsoft Defender ポータルでロールを作成する方法について説明します。 ユーザー グループMicrosoft Entra作成済みであることを前提としています。

1. セキュリティ管理者ロールが割り当てられているアカウントを使用して、[Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. [ **ロールの追加] を選択します**。
4. ロールに割り当てるロール名、説明、アクセス許可を入力します。
5. [**次へ**] を選択して、Microsoft Entraセキュリティ グループにロールを割り当てます。
6. フィルターを使用して、このロールに追加するMicrosoft Entra グループを選択します。
7. **保存して閉じます**。
8. ロールとグループの割り当ての設定を適用します。

重要

ロールを作成したら、デバイス グループを作成し、作成したロールに割り当てることでデバイス グループへのアクセスを提供する必要があります。

注:

デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

#### アクセス許可オプション

ロールを構成するときに、次のアクセス許可を使用できます。

- **データを表示**

    - **セキュリティ操作** - ポータルのすべてのセキュリティ操作データを表示する
    - **Defender 脆弱性の管理** - ポータルでDefender 脆弱性の管理データを表示する
- **アクティブ修復アクション**

    - **セキュリティ操作** - 応答アクションの実行、保留中の修復アクションの承認または却下、自動化とインジケーターの許可/ブロックリストの管理
    - **Defender 脆弱性の管理 - 例外処理** - 新しい例外を作成し、アクティブな例外を管理する
    - **Defender 脆弱性の管理 - 修復処理 -** 新しい修復要求の送信、チケットの作成、既存の修復アクティビティの管理
    - **Defender 脆弱性の管理 - アプリケーションの処理 -** 修復アクティビティの一部として脆弱なアプリケーションをブロックし、ブロックされたアプリを管理し、ブロック解除アクションを実行することで、直ちに軽減アクションを適用する
- **セキュリティ基本計画**

    - **Defender 脆弱性の管理 – セキュリティ ベースライン評価プロファイルを管理する - プロファイル**を作成および管理して、デバイスがセキュリティ業界のベースラインに準拠しているかどうかを評価できるようにします。
- **アラート調査 - アラート** の管理、自動調査の開始、スキャンの実行、調査パッケージの収集、デバイス タグの管理、ポータブル実行可能ファイル (PE) ファイルのみのダウンロード
- **ポータル システム設定の管理** - ストレージ設定、SIEM、脅威の Intel API 設定 (グローバルに適用)、詳細設定、自動ファイル アップロード、ロール、デバイス グループを構成する

    注:

    この設定は、Microsoft Defender for Endpoint管理者 (既定) ロールでのみ使用できます。
- **Security Center でセキュリティ設定を管理** する - アラート抑制設定の構成、自動化のフォルダー除外の管理、オンボードとオフボードデバイス、電子メール通知の管理、評価ラボの管理、インジケーターの許可/ブロックリストの管理
- **ライブ応答機能**

    - **基本的な**コマンド:
        - ライブ応答セッションを開始する
        - リモート デバイスで読み取り専用のライブ応答コマンドを実行する (ファイルのコピーと実行を除く)
        - ライブ応答を使用してリモート デバイスからファイルをダウンロードする
    - **高度な**コマンド:
        - ファイル ページから PE ファイルと PE 以外のファイルをダウンロードする
        - リモート デバイスにファイルをアップロードする
        - ファイル ライブラリからスクリプトを表示する
        - ファイル ライブラリからリモート デバイスでスクリプトを実行する

使用可能なコマンドの詳細については、「 [Live 応答を使用してデバイスを調査](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)する」を参照してください。

### ロールの編集

既存のロールを編集するには、次の手順を実行します。

1. セキュリティ管理者ロールが割り当てられているアカウントを使用して[、Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. 編集するロールを選択します。
4. **[編集]** を選択します。
5. ロールに割り当てられている詳細またはグループを変更します。
6. [ **保存して閉じる] を選択します**。

### ロールの削除

不要になったロールを削除するには、次の手順に従います。

1. セキュリティ管理者ロールが割り当てられているアカウントを使用して、[Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. 削除するロールを選択します。
4. ドロップダウン ボタンを選択し、[ロールの **削除**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/validate-antimalware"} -->
## デバイスのオンボードおよびレポート サービスを検証するためのウイルス対策検出テスト - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/validate-antimalware
- Summary: ウイルス対策検出テストを実行して、デバイスの適切なオンボードとサービスへのレポートを確認します。

### 前提条件

- [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) が有効になっています。

#### サポートされるオペレーティング システム

- Windows 11、Windows 10、Windows 8.1、Windows 7 SP1
- Windows Server 2016 以降
- Windows Server 2012、Windows Server 2008 R2
- Azure Stack HCI OS バージョン 23H2 以降
- Linux
- macOS

### マルウェアをシミュレートする EICAR テスト ファイル

Defender for Endpoint、Microsoft Defender for Business、または Microsoft Defender ウイルス対策を有効にした後、EICAR テスト ファイルを使用してサービスをテストできます。 このような概念実証を実行すると、機能を理解し、実際のセキュリティ アラートを生成してデバイスを保護する高度なセキュリティ機能を検証するのに役立ちます。

ウイルス対策検出テストを実行して、デバイスが適切にオンボードされ、サービスに報告されていることを確認できます。

#### Windows

1. EICAR テスト ファイルの準備をします。 損傷を引き起こさないように、実際のマルウェアの代わりに EICAR テスト ファイルを使用します。 Microsoft Defender ウイルス対策では、EICAR テスト ファイルがマルウェアとして扱われます。
2. 次の手順に従って EICAR テスト ファイルを作成します。

    1. 次の文字列をコピーします: `X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*`。
    2. 文字列を `.TXT` ファイルに貼り付け、 `EICAR.txt`として保存します。
3. コマンド プロンプトを開き、実行: `type EICAR.txt`。

#### Linux/macOS

1. リアルタイム保護が有効になっていることを確認します。 次のコマンドを実行し、出力が `"true"`されていることを確認します。

    ```
    mdatp health --field real_time_protection_enabled
    ```
2. EICAR テスト ファイルをダウンロードします。 ターミナル ウィンドウを開き、オペレーティング システムに適したコマンドを実行します。

    Linux:

    ```
    curl -o eicar.com.txt https://secure.eicar.org/eicar.com.txt
    ```

    macOS:

    ```
    curl -o ~/Downloads/eicar.com.txt https://secure.eicar.org/eicar.com.txt
    ```
3. ファイルが検疫されていることを確認します。 次のコマンドを実行して、検出されたすべての脅威を一覧表示します。

    ```
    mdatp threat list
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/verify-connectivity"} -->
## Microsoft Defender for Endpoint サービス URL へのクライアント接続を確認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity
- Summary: Defender for Endpoint サービス URL へのクライアント接続を確認する方法について説明します

クライアントが Defender for Endpoint クライアント アナライザーを使用して Defender for Endpoint サービス URL に接続できることを確認して、エンドポイントがサービスにテレメトリを通信できることを確認します。

Defender for Endpoint Client Analyzer の詳細については、「Microsoft Defender for Endpoint [Client Analyzer を使用したセンサー正常性のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)」を参照してください。

注:

オンボード前とオンボード後に、デバイスで Defender for Endpoint Client Analyzer を実行できます。

- Defender for Endpoint にオンボードされているデバイスでテストする場合、ツールはオンボード パラメーターを使用します。
- Defender for Endpoint にまだオンボードされていないデバイスでテストする場合、このツールでは、米国、英国、EU の既定値が使用されます。 合理化された接続によって提供される統合サービス URL (新しいテナントの既定値) の場合、Defender for Endpoint にまだオンボードされていないデバイスをテストする場合は、`mdeclientanalyzer.cmd`で`-o <path to MDE onboarding package >`を実行します。 このコマンドでは、オンボード スクリプトの geo パラメーターを使用して接続をテストします。 それ以外の場合、既定のオンボード前テストは標準 URL セットに対して実行されます。 詳細については、 合理化されたオンボード方法への接続のテストを参照してください。

プロキシ構成が正常に完了したことを確認します。 その後、WinHTTP は環境内のプロキシ サーバーを介して検出して通信でき、プロキシ サーバーは Defender for Endpoint サービス URL へのトラフィックを許可します。

1. Defender for Endpoint センサーが実行されているデバイスに、[Microsoft Defender for Endpoint Client Analyzer tool](https://aka.ms/mdeanalyzer) をダウンロードします。
2. デバイス上の MDEClientAnalyzer.zip の内容を抽出します。
3. 管理者特権でコマンド プロンプトを開きます。

    1. **[スタート]** をクリックし、「**cmd**」と入力します。
    2. **[コマンド プロンプト]** を右クリックして **[管理者として実行]** を選択します。
4. 次のコマンドを入力して、**Enter** キーを押します。

    ```command
    HardDrivePath\MDEClientAnalyzer.cmd
    ```

    *HardDrivePath* は、MDEClientAnalyzer ツールがダウンロードされたパスに置き換えます。 例:

    ```command
    C:\Work\tools\MDEClientAnalyzer\MDEClientAnalyzer.cmd
    ```
5. このツールは、*HardDrivePath* で指定されたフォルダーに *MDEClientAnalyzerResult.zip* ファイルを作成して抽出します。
6. *MDATPClientAnalyzerResult.txt* を開き、プロキシ構成の手順を実行して、サーバーの検出とサービス URL へのアクセスを有効にしたことを確認します。

    このツールは、Defender for Endpoint サービス URL の接続を確認します。 Defender for Endpoint クライアントが対話するように構成されていることを確認します。 このツールは、Defender for Endpoint サービスとの通信に使用できる可能性がある各 URL の *MDEClientAnalyzerResult.txtファイルに*  結果を出力します。 例:

    ```text
    Testing URL : https://xxx.microsoft.com/xxx
    1 - Default proxy: Succeeded (200)
    2 - Proxy auto discovery (WPAD): Succeeded (200)
    3 - Proxy disabled: Succeeded (200)
    4 - Named proxy: Doesn't exist
    5 - Command line proxy: Doesn't exist
    ```

少なくとも 1 つの接続オプションが (200) 状態を返した場合、Defender for Endpoint クライアントはこの接続方法を使用してテスト済み URL と正しく通信できます。

ただし、接続チェック結果にエラーが示されている場合は、HTTP エラーが表示されます (「[HTTP 状態コード](https://learn.microsoft.com/ja-jp/troubleshoot/developer/webapps/iis/www-administration-management/http-status-code)」を参照してください)。 その後、「[プロキシ サーバーのエンドポイント サービス URL のDefenderへのアクセスを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server)」に記載されている URL を使用できます。これにより、プロキシ サーバー経由で許可するために必要なサービス URL が提供されます。 使用できる URL は、エンドポイント オンボード パッケージのDefenderで選択されているリージョンまたはデバイスに使用されるオンボード スクリプトによって異なります。

注:

- Connectivity Analyzer ツールのクラウド接続チェックは、攻撃面の縮小 (ASR) ルール [PSExec および WMI コマンドに起因するプロセス作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands)には対応していません。 接続ツールを実行するには、次のいずれかの手順を実行する必要があります。
    - **PSExec および WMI コマンドから発生するプロセスの作成をブロックするルールを**一時的に無効にします。
    - アナライザーのグローバルまたはルールごとの ASR 除外を一時的に追加します。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- TelemetryProxyServer がレジストリまたはグループ ポリシーを使用して設定されている場合、エンドポイントのDefenderが定義されたプロキシにアクセスできない場合、エンドポイントのDefenderは直接接続にフォールバックします。

### 簡素化されたオンボーディング方法への接続テスト

簡素化されたデバイス接続を使用して、まだ Defender for Endpoint にオンボードされていないデバイスで接続をテストする場合（新規デバイスと移行中のデバイスの両方が該当）:

1. 該当する OS 用の簡易オンボーディング パッケージをダウンロードしてください。
2. オンボード パッケージから.cmdを抽出します。
3. [Microsoft Defender for Endpoint Client Analyzer ツール](https://aka.ms/mdeanalyzer)をダウンロードし、デバイス上の MDEClientAnalyzer.zip の内容を抽出します。
4. MDEClientAnalyzer フォルダー内から `mdeclientanalyzer.cmd -o <path to onboarding cmd file>` を実行します。 このコマンドでは、オンボード スクリプトの geo パラメーターを使用して接続をテストします。

合理化されたオンボード パッケージを使用して Defender for Endpoint にオンボードされているデバイスで接続をテストする場合は、通常どおり Defender for Endpoint Client Analyzer を実行します。 このツールでは、構成されたオンボード パラメーターを使用して接続をテストします。

合理化されたオンボード パッケージと接続スクリプトにアクセスする方法の詳細については、「合理化されたデバイス接続 [を使用したデバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity)」を参照してください。

### Microsoft Monitoring Agent (MMA) サービス URL 接続

以前のバージョンの Windows で Microsoft Monitoring Agent (MMA) を使用する場合に、特定の環境でワイルドカード (\*) の要件を排除するには、次のガイダンスを参照してください。

1. Microsoft Monitoring Agent (MMA) で以前のオペレーティング システムを Defender for Endpoint にオンボードします。 詳細については、「[Windows Server 2016のオンボード」および「Windows Server 2012 R2](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#onboard-windows-server-2016-and-windows-server-2012-r2)」を参照してください。
2. コンピューターがMicrosoft Defender ポータルに正常にレポートされていることを確認します。
3. `C:\Program Files\Microsoft Monitoring Agent\Agent`から TestCloudConnection.exe ツールを実行して接続を検証し、特定のワークスペースに必要な URL を取得します。
4. リージョンの要件の完全な一覧については、Microsoft Defender for Endpoint URL の一覧を確認します ([Microsoft Defender for Endpoint サービス URL スプレッドシート](https://go.microsoft.com/fwlink/?linkid=2247417)を参照してください)。

[Image: これは管理者 PowerShell です。]

`*.ods.opinsights.azure.com`、`*.oms.opinsights.azure.com`、`*.agentsvc.azure-automation.net` URL エンドポイントで使用されるワイルドカード (\*) は、特定のワークスペース ID に置き換えることができます。 ワークスペース ID は、お客様の環境とワークスペースに固有です。 これは、Microsoft Defender ポータル内のテナントの [オンボード] セクションにあります。

`*.blob.core.windows.net` URL エンドポイントは、テスト結果の [ファイアウォール規則: \*.blob.core.windows.net] セクションに示されている URL に置き換えることができます。

注:

Microsoft Defender for Cloud 経由でオンボードする場合は、複数のワークスペースを使用できます。 各ワークスペースからオンボードされたマシンで TestCloudConnection.exe プロシージャを実行する必要があります (ワークスペース間で \*.blob.core.windows.net URL に変更があるかどうかを判断するため)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/view-incidents-queue"} -->
## インシデント キューを表示および整理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue
- Summary: インシデントの一覧を参照し、フィルターを適用してリストを制限し、より焦点を絞ったビューを取得する方法について説明します。

**[インシデント] キュー**には、ネットワーク内のデバイスからフラグが設定されたインシデントのコレクションが表示されます。 これにより、インシデントを分類して優先順位を付け、情報に基づいたサイバーセキュリティ対応の決定を作成できます。

デフォルトでは、キューには直近1週間に発生したインシデントが表示され、最新のインシデントがリストの上部に表示されるため、直近のインシデントを優先的に確認できます。

[Incidents queue]\(インシデント キュー\) ビューをカスタマイズするために選択できるオプションがいくつかあります。

上部のナビゲーションでは、次の操作が可能です。

- 列をカスタマイズして列を追加または削除する
- ページごとに表示する項目の数を変更する
- ページごとに表示する項目を選択する
- 割り当てるインシデントをバッチ選択する
- ページ間を移動する
- フィルターの適用
- 日付範囲をカスタマイズして適用する

[Image: Incidents キュー]

ヒント

**Defender Boxed** は、過去 6 か月間のorganizationのセキュリティの成功、改善、対応アクションを示す一連のカードで、毎年 1 月と 7 月の期間限定で表示されます。 [Defender Boxed](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#defender-boxed) のハイライトを共有する方法について説明します。

### インシデント キューの並べ替えとフィルター処理

次のフィルターを適用してインシデントの一覧を制限し、より焦点を絞ったビューを取得できます。

#### 重要度

| インシデントの重大度 | 説明 |
| --- | --- |
| 高い (赤) | 多くの場合、脅威は高度な永続的な脅威 (APT) に関連付けられています。 これらのインシデントは、デバイスに与える可能性のある損害の重大度により高リスクであることを示します。 |
| 中 (オレンジ) | 異常なレジストリの変更、疑わしいファイルの実行、攻撃段階の一般的な動作など、organizationではほとんど脅威が観察されません。 |
| 低 (黄) | 一般的なマルウェアやハッキング ツールに関連する脅威。必ずしも、organizationを対象とする高度な脅威を示しているとは限りません。 |
| Informational (Gray) | 情報インシデントは、ネットワークに有害であるとは見なされませんが、追跡に適している可能性があります。 |

### 割り当て先

ユーザー割り当てられているものまたは自分に割り当てられているものを選択することで、リストをフィルター処理することを選択できます。

#### カテゴリ

インシデントは、サイバーセキュリティ キル チェーンが存在するステージの説明に基づいて分類されます。 このビューは、脅威アナリストが、コンテキストに基づいてデプロイする優先順位、緊急性、対応する対応戦略を決定するのに役立ちます。

#### 状態

状態に基づいて表示されるインシデントのリストを制限して、アクティブなインシデントまたは解決されたインシデントを確認できます。

#### データの機密性

秘密度ラベルを含むインシデントを表示するには、このフィルターを使用します。

### インシデントの名前付け

インシデントのスコープを一目で把握するために、インシデント名は、影響を受けるエンドポイントの数、影響を受けるユーザー、検出ソース、カテゴリなどのアラート属性に基づいて自動的に生成されます。

たとえば、 *複数のソースによって報告された複数のエンドポイントに対するマルチステージ インシデント。*

注:

インシデントの自動名前付けのロールアウトの前に存在していたインシデントは、元の名前を保持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/web-content-filtering"} -->
## Microsoft Defender for Endpointでの Web コンテンツのフィルター処理 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering
- Summary: Microsoft Defender for Endpointの Web コンテンツ フィルタリングを使用して、コンテンツ カテゴリに基づいて Web サイトへのアクセスを追跡および規制します。

ウェブコンテンツフィルタリングは、Microsoft Defender for EndpointおよびMicrosoft Defender for Businessにおける[ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)の一部です。 ウェブコンテンツフィルタリングを使って、コンテンツカテゴリに基づいてウェブサイトへのアクセスを追跡・規制しましょう。 悪意のないウェブサイトでも、コンプライアンス要件や帯域幅使用、その他の懸念により不適切な場合があります。

Web コンテンツのフィルター処理には、次の利点があります。

- ネットワーク上でも外出中でも、管理されたデバイス上でのウェブサイトカテゴリへのアクセスをブロックしてください。
- ブロックやウェブ利用状況を中央レポートで確認しましょう。
- Defender for Endpointでは、[デバイスグループ](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)に異なるポリシーを割り当てます。
- Defender for Businessでは、すべてのユーザーに適用される1つのウェブコンテンツフィルタリングポリシーを定義します。

デバイスグループごとに特定のカテゴリをブロックするポリシーを設定してください。 カテゴリをブロックすると、そのグループのデバイス上のユーザーがカテゴリに関連付けられたURLにアクセスできなくなります。 ブロックしていないカテゴリのURLは監査されます。 ユーザーは監査済みのURLに途切れなくアクセスでき、アクセス統計を活用して情報に基づいたポリシー決定を下すことができます。 ユーザーは、ウェブページがブロックされたリソースを読み込もうとすると通知を受け取ります。

Windowsでは、Microsoft Defender SmartScreenはMicrosoft EdgeおよびサポートされているOS上のInternet Explorer 11でウェブコンテンツフィルタリングを強制します。 ネットワーク保護はGoogle Chrome、Mozilla Firefox、Brave、Operaでウェブコンテンツフィルタリングを強制します。 macOSおよびLinuxでは、ネットワーク保護により対応ブラウザでウェブコンテンツフィルタリングが強制されます。 すべての要件については、 前提条件を参照してください。

### 前提条件

環境が以下の要件を満たしているか確認してください:

- **サブスクリプション**:サブスクリプションには以下のいずれかのプランが含まれている必要があります:
    - [Windows 10/11 Enterprise E5](https://learn.microsoft.com/ja-jp/windows/deployment/deploy-enterprise-licenses)
    - [Microsoft 365 E5](https://www.microsoft.com/microsoft-365/enterprise/e5?activetab=pivot%3aoverviewtab)
    - Microsoft 365 A5
    - Microsoft Defender スイート
    - [Microsoft 365 E3](https://www.microsoft.com/microsoft-365/enterprise/e3?activetab=pivot%3aoverviewtab)
    - [Microsoft Defender for Endpoint プラン 1 またはプラン 2](https://learn.microsoft.com/ja-jp/defender-xdr/eval-defender-endpoint-overview)
    - [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)
    - [Microsoft 365 Business Premium](https://www.microsoft.com/microsoft-365/business/microsoft-365-business-premium)
- **ポータルアクセスと権限**:[Microsoft Defenderポータル](https://security.microsoft.com)へのアクセス権と、実行するタスクの権限が必要です:
    - [Microsoft Defender 統一ロールベースアクセス制御(RBAC):](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)
        - ポリシーおよびレポートの表示: **セキュリティオペレーション \ セキュリティデータ \ セキュリティデータの基本(リード)**。
        - ポリシーの作成、更新、削除とインジケーターの許可: **セキュリティオペレーション \ セキュリティデータ \ レスポンス(管理)**。
        - ウェブコンテンツフィルタリングをオンにしてください: **認証と設定 \ セキュリティ設定 \ コアセキュリティ設定(管理)**。
    - [Defender for Endpoint RBAC](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)、統合RBACを有効にしていない組織向け:
        - ポリシーとレポートの表示: **データ \ セキュリティ運用の表示**。
        - ポリシーの作成、更新、削除とインジケーターの許可: **アクティブ修復アクション \ セキュリティオペレーション**。
        - ウェブコンテンツフィルタリングをオンにする: **セキュリティセンターでセキュリティ設定を管理**してください。
    - 管理者が管理するデバイスグループに役割を割り当てます。
- **オペレーティングシステム**:デバイスは以下のいずれかのオペレーティングシステムを実行しなければなりません:
    - Windows 11、Windows 10 バージョン1607(2016年8月)以降、またはWindows Server 2019以降、[最新のMicrosoft Defender Antivirusアップデート](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)が適用されました
    - [macOSのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos)でサポートされているmacOSバージョン
    - Linux向けの[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux)に対応したLinuxバージョン
- **ブラウザ**:デバイスはMicrosoft Edge、Google Chrome、Mozilla Firefox、Brave、またはOperaを使用しなければなりません。 Internet Explorer 11は、サポートされているWindowsコンポーネントとして扱われるオペレーティングシステムでのみサポートされています。
- **保護構成**:
    - Windowsでは、Microsoft Edge用の[Microsoft Defender SmartScreen](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/)を有効にしてください。
    - Windowsでは、対応している非Microsoftブラウザに対してブロックモードで[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)を有効にしてください。
    - macOSおよびLinuxでは、Microsoft Edgeを含むすべての対応ブラウザでブロックモードでネットワーク保護を有効にしてください。

### データ ストレージとプライバシーをフィルター処理する Web コンテンツ

Defender for Endpointがウェブコンテンツフィルタリングデータの保存、処理、保護方法については、「[Microsoft Defender for Endpointのデータ保存とプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」をご覧ください。

### 複数のアクティブなポリシーの優先順位

複数の異なる Web コンテンツ フィルター ポリシーを同じデバイスに適用すると、カテゴリごとにより制限の厳しいポリシーが適用されます。 次のシナリオを考えてみましょう:

- **ポリシー 1**: カテゴリ 1 と 2 をブロックし、残りの部分を監査する
- **ポリシー 2**: カテゴリ 3 と 4 をブロックし、残りの部分を監査する

その結果、カテゴリー1から4まではすべてブロックされており、以下の図に示されています。

[Image: ウェブコンテンツフィルタリングポリシーにおいて、監査モードよりもブロックモードが優先されることを示す図。]

### Web コンテンツ のフィルター処理を有効にする

https://security.microsoft.com/securitysettings/endpoints/integrationのMicrosoft Defenderポータルの**オプション機能**ページで、**ウェブコンテンツフィルタリング**設定が**On**になっているか確認してください。 必要に応じて、トグルを **On**にスライドさせてから **「保存設定**」を選択してください。

### Web コンテンツのフィルター処理ポリシーを作成する

ウェブコンテンツフィルタリングポリシーは、各デバイスグループごとに以下の親カテゴリと子カテゴリのうち、どのカテゴリをブロックするかを指定します。

- **成人向けコンテンツ**:
    - **カルト**:一般的に受け入れられている信念とは異なる信念体系に情熱を示すグループや運動に関連するサイト。
    - **ギャンブル**:オンラインギャンブルとギャンブルを促進するサイト。
    - **ヌード:**通常は芸術的な形でフルフロントまたは部分的にヌードの画像や動画を提供し、これらの資料のダウンロードや販売が可能であるサイト。
    - **ポルノ/性的露骨**:性的に露骨なコンテンツやその他の性的指向のある内容を含むサイト。
    - **性教育**:人間の生殖、避妊、性感染症の予防、性の健康など、性と性について議論するサイト。
    - **品位に欠ける**: 子どもには不向き、または職場には不適切である可能性があるものの、必ずしも暴力的またはポルノに該当するわけではない内容を含むサイト。
    - **暴力**:人間や動物に対する暴力を表示または促進するサイト。
- **高帯域幅**:
    - **ダウンロードサイト**:メディアやソフトウェアのダウンロードを主な目的とするサイト。
    - **画像共有**:主に写真の検索や共有に使われるサイトで、ソーシャル機能のあるサイトも含まれます。
    - **ピアツーピア**:ピアツーピア(P2P)ソフトウェアをホストしたり、P2Pファイル共有を促進するサイト。
    - **ストリーミングメディアとダウンロード**:主にストリーミングメディアの配信、検索、視聴、聴取に使われるサイト。
- **法的責任**:
    - **児童虐待画像**:児童虐待に関するコンテンツを含むサイト。
    - **犯罪行為**:違法行為を指導、助言、または促進するサイト。
    - **ハッキング**:ソフトウェアやハードウェアの違法または疑わしい利用、クラックされた著作権保護された素材のためのリソースを提供するサイト。
    - **憎悪と不寛容**:人種、宗教、性別、年齢、国籍、障害、経済状況、性的指向、ライフスタイルなどの特徴によって識別されるグループに対して攻撃的、侮辱的、または虐待的な意見を広めるサイト。
    - **違法薬物**:違法または規制薬物を販売し、薬物乱用を助長するサイト、または関連関連の器具を販売するサイト。
    - **違法ソフトウェア**:マルウェア、スパイウェア、ボットネット、フィッシング詐欺、海賊版、著作権盗難を含み、または広めるサイト。
    - **学校カンニング**:盗作や学校カンニングに関連するサイト。
    - **自傷**行為:自傷行為を促進するサイトで、虐待的または脅迫的なメッセージを含むサイバーブリンサイトも含まれます。
    - **武器**:銃、ナイフ、弾薬などの武器を販売または使用を推奨するサイト。
- **レジャー:**
    - **チャット**:主にウェブベースのチャットルームとして使われるサイトです。
    - **ゲーム**:ビデオやコンピューターゲームに関連するサイトで、ゲームをホストしたりゲーム情報を提供したりするサイトが含まれます。
    - **インスタントメッセージング**:インスタントメッセージングソフトウェアをダウンロードまたはアクセスするためのサイトです。
    - **プロフェッショナルネットワーク**:プロフェッショナルなネットワーキングサービスを提供するサイトです。
    - **ソーシャルネットワーキング**:ソーシャルネットワーキングサービスを提供するサイト。
    - **ウェブベースのメール**:ウェブベースのメールサービスを提供するサイト。
- **分類されていない**:
    - **新規登録ドメイン**:過去30日以内に登録され、他のカテゴリに割り当てられていないサイト。
    - **パークドメイン**:コンテンツが存在しないか、後で利用するために予約されているサイト。

注:

**未分類** には新たに登録されたドメインとパーキングドメインのみが含まれています。 他のカテゴリー外のサイトはすべて含まれているわけではありません。

*リモートプロキシサイト* は違法 **ソフトウェア** に分類されます。なぜなら、不要、悪意のある、または違法なコンテンツを含むあらゆる目的地へトラフィックをルーティングできるからです。 特定のサイトでカテゴリブロックを上書きするには、許可インジケーターを作成してください。

#### ポリシーを作成する

注:

- ポリシーが作成されてからデバイスに適用されてから最大 2 時間の待機時間が発生する可能性があります。
- ブロックするカテゴリを選択せずにポリシーをデプロイできます。 このアクションは、ブロック ポリシーを作成する前にユーザーの動作を理解するのに役立つ監査専用ポリシーを作成します。
- ポリシーを削除する場合、またはデバイス グループを同時に変更する場合は、ポリシーの展開に遅延が発生する可能性があります。
- **未分類**カテゴリーをブロックすると、予期せぬ望ましくない結果が起こる可能性があります。

ウェブコンテンツフィルタリングポリシーを作成するには、以下の手順に従ってください:

1. https://security.microsoft.com/securitysettings/endpoints/web_content_filtering_policyのMicrosoft Defenderポータルの**ウェブコンテンツフィルタリング**ページで、**ポリシーを追加**。
2. ポリシー **を追加** ウィザードが開きます。 [ **全般** ] ページで、ポリシーの一意のわかりやすい名前を指定し、[ **次へ**] を選択します。
3. **ブロックされたカテゴリ**ページで、ブロックするウェブコンテンツカテゴリを1つ以上選択し、「**次」**を選択します。
4. **スコープ**ページで、ポリシーが適用されるデバイスグループを選択します。 **マシングループの**デフォルト値は**「すべて選択**」です。 [**次へ**] を選択します。

    ヒント

    Microsoft 365 Business PremiumまたはMicrosoft Defender for Businessを使用している場合、Web コンテンツ フィルタリング ポリシーは既定ですべてのユーザーに適用されます。 スコープ設定は適用されません。
5. **[概要]** ページで、設定を確認します。 変更を行うには **「戻る** 」を選択し、「ポリシーを作成するには **提出** 」を選択してください。

### エンドユーザーのエクスペリエンス

対応されている非Microsoftブラウザでは、ネットワーク保護が接続をブロックするとシステム通知が表示されます。 Microsoft Edgeはブラウザ内のブロックページを提供しています。

Microsoft Edge バージョン124以降、すべてのウェブコンテンツフィルタリングブロックに関する次のページが表示されます。

[Image: コンテンツがブロックされていることを示す通知のスクリーンショット。]

#### 特定の Web サイトを許可する

特定のサイトでウェブコンテンツフィルタリングのカテゴリブロックを上書きするには、 [カスタム許可インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)を作成してください。 インジケーターをウェブコンテンツフィルタリングポリシーより優先させること。

許可インジケーターを定義するには、以下の手順に従ってください:

1. https://security.microsoft.com/securitysettings/endpoints/custom_ti_indicatorsのMicrosoft Defenderポータルの**指標**ページで、「**URL/ドメイン」**タブを選択し、「**追加アイテム**」を選択します。
2. **追加インジケーター**ウィザードが起動します。 [ **インジケーター** ] タブで、次の情報を入力します。

    - **URL/ドメイン**
    - **タイトル**: 一意のわかりやすい名前を入力します。
    - **有効期限 (UTC): 有効期限**を入力するには、[ **なし** ] (既定値) または **[カスタム]** を選択します。

    [ **統計** ] セクションで、[統計の **表示** ] を選択して、このカスタム インジケーターを追加する効果を理解できます。

    **[インジケーター**] ページが終了したら、[**次へ**] を選択します。
3. [ **アクション** ] ページで、[ **許可**] を選択し、[ **次へ**] を選択します。
4. [ **組織のスコープ** ] ページで、デバイス グループ スコープを選択します。 既定値は、**organization内のすべてのデバイス**です。 [**次へ**] を選択します。
5. **[概要]** ページで、設定を確認します。 変更を行うには**「戻る」**を選択し、インジケーターを作成するには**「送信」**を選択してください。

#### 紛争カテゴリ

正しく分類されていないドメインが発生した場合は、Microsoft Defender ポータルでカテゴリに直接異議を唱えることができます。

https://security.microsoft.com/reports/webprotectionのMicrosoft Defenderポータルの**ウェブ保護**ページで、**ウェブコンテンツフィルタリングカテゴリの詳細**を選択し、次に**ドメインタブ**を選択します。ドメインを見つけ、省略記号(**...**)を選択し、その後**異議申し立てカテゴリ**を選択します。

開くペインで優先順位を選択し、推奨カテゴリなどの詳細を入力します。 **送信**を選択します。 Microsoftは1営業日以内にこの要請を確認します。 リクエストがレビューされている間にドメインのブロックを解除するには、 [カスタム許可インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)を作成してください。

### Web コンテンツ フィルター レポートを監視する

https://security.microsoft.com/reports/webprotectionのMicrosoft Defenderポータルの**ウェブ保護**ページで、コンテンツフィルタリングとウェブ脅威保護のカードを確認してください。 以下のカードはコンテンツフィルタリングの活動をまとめています。

#### カテゴリ別の Web アクティビティ

**カテゴリ別ウェブ活動**カードには、アクセス試行数が最も増減した親カテゴリが一覧化されています。 過去30日、3ヶ月、または6か月の活動を見直しましょう。 詳細を見るにはカテゴリを選択してください。

Web コンテンツ のフィルター処理を使用した最初の 30 日間は、カテゴリ カードで Web アクティビティを表示するのに十分なデータが組織にない可能性があります。

[Image: カテゴリ別ウェブ活動カードのスクリーンショットで、カテゴリアクセスの傾向を示しています。]

#### Web コンテンツ フィルターの概要カード

**Web コンテンツ フィルタリングの概要**カードには、さまざまな親 Web コンテンツ カテゴリにわたるブロックされたアクセス試行の分布が表示されます。 色付きのバーの 1 つを選択すると、特定の親 Web カテゴリに関する詳細情報が表示されます。

[Image: カテゴリごとのブロックされたアクセス試行を示すウェブコンテンツフィルタリングの要約カードのスクリーンショット。]

#### Web アクティビティの概要カード

**Web アクティビティの概要**カードには、すべての URL にわたる Web コンテンツに対する要求の合計数が表示されます。

[Image: ウェブ活動サマリーカードのスクリーンショットで、ウェブコンテンツの総リクエスト数を示しています。]

#### カードの詳細を表示する

カードの **レポート詳細** を開くには、チャート内のテーブルの行またはバーを選択します。 詳細にはウェブコンテンツカテゴリ、ドメイン、デバイスグループの統計が含まれています。

[Image: ウェブ保護レポートの詳細のスクリーンショットで、ウェブカテゴリ、ドメイン、デバイスグループが示されています。]

- **Web カテゴリ**: organizationでアクセス試行があった Web コンテンツ カテゴリを一覧表示します。 特定のカテゴリを選択して、概要ポップアップを開きます。
- **ドメイン**: organizationでアクセスまたはブロックされた Web ドメインを一覧表示します。
- **デバイスグループ**:組織内でウェブ活動を生み出したすべてのデバイスグループを一覧にします。

ページの左上にある時間範囲フィルターを使用して、期間を選択します。 また、情報をフィルター処理したり、列をカスタマイズしたりすることもできます。 行を選択すると、選択した項目に関する詳細情報が表示されたポップアップ ウィンドウが開きます。

### 既知の問題と制限事項

- ウェブコンテンツフィルタリングは、プロセス名で対応ブラウザを識別します。 Fiddlerのようなローカルプロキシアプリケーションが発信プロセス名をマスクしている場合には機能しません。 また、Microsoft Defender Application Guardのような孤立したブラウザセッションではウェブコンテンツフィルタリングも機能しません。
- ウェブコンテンツフィルタリングは、Microsoft以外のブラウザでネットワーク保護を利用します。 これらのブラウザでのブロックには [、コンテンツ検査のためのブラウザ設定](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#required-browser-configuration)が必要です。 HTTPSトラフィックの場合、完全なURLパスはMicrosoft Edgeでのみブロック可能です。 他のブラウザで特定のウェブアプリケーションをブロックするには、そのアプリケーションのサインインドメインにカスタムのブロックインジケーターを作成する必要があるかもしれません。 このインジケーターは、同じドメインを使用する他のサービスもブロックする可能性があります。
- ウェブコンテンツフィルタリングは数十億のURLを分類しますが、新しいサイトはすぐに分類されないことがあります。 サイトのコンテンツやカテゴリも変わることがあります。 サイトへのアクセスをよりコントロールしたい場合は、許可またはブロックするカスタムインジケーターを作成しましょう。
- Microsoft 365 Business PremiumやMicrosoft Defender for Businessを使用している場合、環境ごとに1つのウェブコンテンツフィルタリングポリシーのみを定義できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/web-protection-monitoring"} -->
## Microsoft Defender for Endpointでの Web 閲覧のセキュリティの監視 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-monitoring
- Summary: Microsoft Defender ポータルで Web 保護レポートを使用して、Microsoft Defender for Endpointで Web 閲覧のセキュリティを監視します。 使用可能な脅威検出メトリックと概要ビューについて説明します。

Web 保護を使用すると、Microsoft Defender ポータルの [**レポート] &gt; Web 保護**の下にあるレポートを使用して、organizationの Web 閲覧のセキュリティを監視できます。 レポートには、Web 脅威検出の統計情報を提供するカードが含まれています。

- **時間の経過に伴う Web 脅威保護の検出** - このトレンド カードでは、選択した期間 (過去 30 日間、過去 3 か月間、過去 6 か月間) に、種類によって検出された Web 脅威の数が表示されます。

    [Image: 時間の経過に伴う Web 脅威保護の検出を示すカード]
- **Web 脅威保護の概要** - このカードには、過去 30 日間の Web 脅威検出の合計が表示され、さまざまな種類の Web 脅威全体の分布が表示されます。 スライスを選択すると、悪意のある Web サイトまたは不要な Web サイトで検出されたドメインの一覧が開きます。

    [Image: Web 脅威保護の概要を示すカード]

注:

ブロックがカードまたはドメイン リストに反映されるまでに最大で 12 時間かかることがあります。

### Web 脅威の種類

Web 保護は、悪意のある Web サイトと不要な Web サイトを次のように分類します。

- **フィッシング** - ユーザーをだまして資格情報やその他の機密情報を漏らすために設計されたなりすまし Web フォームやその他のフィッシング メカニズムを含む Web サイト
- **悪意のある** - マルウェアをホストし、コードを悪用する Web サイト
- **カスタム インジケーター** - ブロック用の [カスタム インジケーター リスト](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) に追加した URL またはドメインを持つ Web サイト

### ドメインの一覧を表示する

[Web 脅威保護の概要] カードで特定の **Web 脅威**カテゴリを選択して、[ドメイン] ページ**を**開きます。 [ **ドメイン]** ページには、その脅威カテゴリの下にあるドメインの一覧が表示されます。 [ **ドメイン]** ページには、各ドメインに関する次の情報が表示されます。

- **アクセス数** - ドメイン内の URL に対する要求の数
- **ブロック** - 要求がブロックされた回数
- **アクセスの傾向 - アクセス** 試行回数の変化
- **脅威カテゴリ** - Web 脅威の種類
- **デバイス** - アクセス試行があるデバイスの数

ドメインを選択して、そのドメイン内の URL にアクセスしようとしたデバイスの一覧と URL の一覧を表示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/web-protection-overview"} -->
## Microsoft Defender for Endpointでの Web 保護 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview
- Summary: ブラウザーのサポート、優先順位ルール、高度なハンティング クエリなど、Microsoft Defender for Endpointでの Web 脅威保護、Web コンテンツ のフィルター処理、カスタム インジケーターの概要。

この記事では、Microsoft Defender for Endpointの Web 保護が、Web の脅威からデバイスをセキュリティで保護し、不要なコンテンツを規制する方法について説明します。 Web 脅威の防止、Web コンテンツのフィルター処理、カスタム インジケーターなどの主要な機能と、ブラウザーのサポート、ポリシーの優先順位ルール、トラブルシューティング、高度なハンティング クエリについて説明します。 この情報は、エンドポイントのDefenderを管理するセキュリティ管理者と IT プロフェッショナルを対象としています。

### Overview

Microsoft Defender for Endpointの Web 保護は、[Web 脅威保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection)、[Web コンテンツ のフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)、[カスタム インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)で構成される機能です。 Web 保護を使用すると、Web の脅威からデバイスを保護し、不要なコンテンツを規制できます。 Web 保護レポートは、Microsoft Defender ポータルで [**レポート] &gt; [Web 保護]** に移動して確認できます。

[Image: ウェブ保護カード]

#### Web の脅威に対する保護

Web 脅威保護を構成するカードは、 **時間の経過に伴う Web 脅威検出** と **Web 脅威の概要です**。

Web 脅威保護には、次のものが含まれます。

- organizationに影響を与える Web 脅威を包括的に可視化します。
- アラートと、これらの URL にアクセスする URL とデバイスの包括的なプロファイルを通じて、Web 関連の脅威アクティビティに対する調査機能。
- 悪意のある Web サイトや不要な Web サイトへの一般的なアクセス傾向を追跡する完全なセキュリティ機能のセット。

注:

Microsoft Edge およびインターネット エクスプローラー以外のプロセスの場合、Web 保護シナリオでは、検査と適用のために Network Protection を利用します。

- IP アドレスは、3 つのプロトコル (TCP、HTTP、HTTPS (TLS)) すべてでサポートされています。
- カスタム インジケーターでサポートされている IP アドレスは 1 つだけ (CIDR ブロックまたは IP 範囲なし)。
- HTTP URL (完全な URL パスを含む) は、任意のブラウザーまたはプロセスでブロックできます
- HTTPS 完全修飾ドメイン名 (FQDN) は、Microsoft 以外のブラウザーでブロックできます (完全な URL パスを指定するインジケーターは Microsoft Edge でのみブロックできます)
- Microsoft 以外のブラウザーで FQDN をブロックするには、これらのブラウザーで QUIC と暗号化されたクライアント Hello を無効にする必要があります
- HTTP2 接続の結合を介して読み込まれた FQDN は、Microsoft Edge でのみブロックできます。
- Network Protection では、(80 および 443 だけでなく) すべてのポートでの接続がブロックされます。

Microsoft Edge 以外のプロセスでは、ネットワーク保護は、TCP/IP ハンドシェイクの後に発生する TLS ハンドシェイクの内容を調べることによって、各 HTTPS 接続の完全修飾ドメイン名を決定します。 これには、HTTPS 接続で TCP/IP (UDP/QUIC ではなく) を使用し、ClientHello メッセージが暗号化されていないことが必要です。 Google Chrome で QUIC と Encrypted Client Hello を無効にするには、「 [QuicAllowed](https://chromeenterprise.google/policies/#QuicAllowed) と [EncryptedClientHelloEnabled](https://chromeenterprise.google/policies/#EncryptedClientHelloEnabled)」を参照してください。 Mozilla Firefox については、「 [EncryptedClientHello](https://mozilla.github.io/policy-templates/#disableencryptedclienthello) と [network.http.http3.enable](https://support.mozilla.org/ml/questions/1408003#answer-1571474) を無効にする」を参照してください。

インジケーターが追加されてからクライアントに適用されるまでに、最大 2 時間の待機時間 (通常は短い) が発生する可能性があります。 詳細については、「 [Web 脅威保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection)」を参照してください。

#### カスタム インジケーター

カスタム インジケーターの検出は、Web 脅威レポート内の **Web threat detections over time** セクションおよび **Web threat summary** セクションにまとめられます。

カスタム インジケーターには、次の機能があります。

- IP および URL ベースの侵害インジケーターを作成して、脅威からorganizationを保護する機能。
- 許可、ブロック、または警告の動作を指定する機能。
- カスタム IP/URL インジケーターと、これらの URL にアクセスするデバイスに関連するアクティビティに関する調査機能。

詳細については、「[IP と URL/ドメインのインジケーターを作成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)参照してください。

#### Web コンテンツ フィルタリング

Web コンテンツ フィルター ブロックは、 **カテゴリ別の Web アクティビティ**、 **Web コンテンツ フィルターの概要、および Web アクティビティの概要**の下に **要約されます**。

Web コンテンツ フィルター処理では、次の機能が提供されます。

- ユーザーがオンプレミスを閲覧しているか離れているかに関係なく、ブロックされたカテゴリの Web サイトへのアクセスをブロックする機能。
- [Microsoft Defender for Endpoint のロールベースのアクセス制御設定](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)で定義された異なるデバイス グループごとに、異なるポリシーを対象として指定する機能のサポート。
    注:

    デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。
- 同じ一元的な場所で、ブロックとWeb利用状況の両方を可視化するWebレポート。

詳細については、「 [Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)」を参照してください。

### 優先順位

同じ URL または IP 要求に複数の Web 保護ポリシーを適用できる場合、優先順位によってどのポリシーが優先されるかが決まります。 Web 保護は、次のコンポーネントで構成され、優先順位の順に一覧表示されます。 これらの各コンポーネントは、Microsoft Edge の SmartScreen クライアントと、他のすべてのブラウザーとプロセスの Network Protection クライアントによって適用されます。

- カスタム インジケーター (IP/URL、Microsoft Defender for Cloud Apps ポリシー)

    - 許可
    - 警告
    - ブロック
- Web 脅威 (マルウェア、フィッシング)

    - SmartScreen Intel
- Web コンテンツ フィルター処理 (WCF)

注:

Microsoft Defender for Cloud Appsは現在、ブロックされた URL に対してのみインジケーターを生成します。

優先順位は、Web 保護コンポーネント (カスタム インジケーター、Web 脅威保護、および Web コンテンツ フィルタリング) が URL または IP を評価する順序を表します。 たとえば、Web コンテンツ フィルタリング ポリシーがある場合は、カスタム IP/URL インジケーターを使用して除外を作成できます。 カスタム 侵害インジケーター (IoC) は、WCF ブロックよりも優先順位が高くなります。

同様に、インジケーター間で競合が発生した場合、許可ルールはブロックより常に優先されます（上書きロジック）。 つまり、許可インジケーターは、存在するブロック インジケーターよりも優先されます。

次の表は、Web 保護スタック内で競合が発生する一般的な構成をまとめたものです。 また、Web 保護コンポーネントの優先順位に基づいて、結果としての決定事項も特定します。

| カスタム インジケーター ポリシー | ウェブ脅威ポリシー | WCF ポリシー | Defender for Cloud Apps ポリシー | 結果 |
| --- | --- | --- | --- | --- |
| 許可 | ブロック | ブロック | ブロック | 許可 (Web 保護のオーバーライド) |
| 許可 | 許可 | ブロック | ブロック | 許可 (WCF の例外) |
| 警告 | ブロック | ブロック | ブロック | 警告（オーバーライド） |

内部 IP アドレスは、カスタム インジケーターではサポートされていません。 エンド ユーザーによってバイパスされた場合の警告ポリシーの場合、サイトは既定でそのユーザーに対して 24 時間ブロック解除されます。 この時間枠は、管理によって変更でき、SmartScreen クラウド サービスによって渡されます。 また、Web 脅威ブロック (マルウェア/フィッシング) に CSP を使用して、Microsoft Edge で警告をバイパスする機能を無効にすることもできます。 詳細については、「 [Microsoft Edge SmartScreen の設定](https://learn.microsoft.com/ja-jp/DeployEdge/microsoft-edge-policies#smartscreen-settings-policies)」を参照してください。

### ブラウザーを保護する

すべての Web 保護シナリオでは、SmartScreen とネットワーク保護を組み合わせて使用して、Microsoft と Microsoft 以外の両方のブラウザーとプロセスの両方で保護を確保できます。 SmartScreen は Microsoft Edge に直接組み込まれていますが、Network Protection は Microsoft 以外のブラウザーとプロセスでトラフィックを監視します。 次の図は、SmartScreen とネットワーク保護が、MicrosoftとMicrosoft以外のブラウザーとプロセス間でどのように連携するかを示しています。 複数のブラウザー/アプリカバレッジを提供するために連携する 2 つのクライアントのこの図は、Web Protection のすべての機能 (インジケーター、Web 脅威、コンテンツ フィルタリング) に対して正確です。

>
> [Image: smartScreen とネットワーク保護の併用]

### エンドポイント ブロックのトラブルシューティング

SmartScreen クラウドからの応答は標準化されています。 Telerik Fiddler などのツールを使用して、クラウド サービスからの応答を検査できます。これは、ブロックのソースを特定するのに役立ちます。

SmartScreen クラウド サービスが許可、ブロック、または警告応答で応答すると、応答カテゴリとサーバー コンテキストがクライアントに中継されます。 Microsoft Edge では、応答カテゴリは、表示する適切なブロック ページ (悪意のある、フィッシング、組織のポリシー) を決定するために使用されます。

次の表は、応答とその相関機能を示しています。

| 応答カテゴリ | ブロックの原因となっている機能 |
| --- | --- |
| CustomPolicy | WCF |
| CustomBlockList | カスタム インジケーター |
| CasbPolicy | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 悪意がある | Web 脅威 |
| フィッシング詐欺 | Web 脅威 |

### Web の保護のための高度なハンティング

高度なハンティングの Kusto クエリを使用すると、組織内の Web 保護によるブロックを最大 30 日分まで集計できます。 これらのクエリでは、[ エンドポイント ブロックのトラブルシューティング ] テーブルの応答カテゴリを使用して、ブロックのさまざまなソースを区別し、わかりやすくまとめます。 たとえば、Microsoft Edgeで SmartScreen によって検出された Web コンテンツ フィルタリング (WCF) ブロックを検索するには、次のクエリを実行します。 このクエリでは、SmartScreen URL 警告アクションの `DeviceEvents` をフィルター処理し、デバイス名、タイムスタンプ、URL、エクスペリエンス カテゴリなどのキー フィールドを抽出して、Web コンテンツ フィルター ブロックを識別します。

```kusto
DeviceEvents
| where ActionType == "SmartScreenUrlWarning"
| extend ParsedFields=parse_json(AdditionalFields)
| project DeviceName, ActionType, Timestamp, RemoteUrl, InitiatingProcessFileName, Experience=tostring(ParsedFields.Experience)
| where Experience == "CustomPolicy"
```

Microsoft以外のブラウザーでネットワーク保護によって適用される WCF ブロックを識別するには、次のクエリを使用します。 このクエリでは、`ActionType`が`ExploitGuardNetworkProtectionBlocked`され、フィルター フィールドが`ResponseCategory`ではなく`Experience`されます。

```kusto
DeviceEvents
| where ActionType == "ExploitGuardNetworkProtectionBlocked"
| extend ParsedFields=parse_json(AdditionalFields)
| project DeviceName, ActionType, Timestamp, RemoteUrl, InitiatingProcessFileName, ResponseCategory=tostring(ParsedFields.ResponseCategory)
| where ResponseCategory == "CustomPolicy"
```

他の機能 (カスタム インジケーターなど) に起因するブロックを一覧表示するには、 ResponseCategory テーブルを参照してください。 ResponseCategory テーブルには、各機能とその対応カテゴリの概要が示されています。 これらのクエリは、organization内の特定のマシンに関連するテレメトリを検索するように変更できます。 各クエリに表示される ActionType には、Web Protection 機能によってブロックされた接続のみが表示され、すべてのネットワーク トラフィックが表示されるわけではありません。

### Web 保護でコンテンツがブロックされたときにユーザーに表示される内容

ユーザーがマルウェア、フィッシング、またはその他の Web 脅威のリスクを引き起こした Web ページにアクセスすると、Microsoft Edge は次の画像のようなブロック ページを表示します。

[Image: Web サイトの新しいブロック通知を示すスクリーンショット。]

Microsoft Edge 124 以降では、すべての Web コンテンツ フィルター カテゴリ ブロックに対して次のブロック ページが表示されます。

[Image: コンテンツがブロックされていることを示すスクリーンショット。]

いずれの場合も、Microsoft 以外のブラウザーではブロック ページは表示されません。代わりに、ユーザーには Windows トースト通知と共に [セキュリティで保護された接続に失敗しました] ページが表示されます。 ブロックを担当するポリシーに応じて、ユーザーはトースト通知に別のメッセージを表示します。 たとえば、Web コンテンツ フィルター処理では、"このコンテンツはブロックされています" というメッセージが表示されます。

### 誤検知を報告する

SmartScreen によって危険と見なされたサイトの誤検知を報告するには、Microsoft Edgeブロック ページに表示されるリンクを使用します。

Web コンテンツ フィルタリング (WCF) では、許可インジケーターを使用してブロックをオーバーライドし、必要に応じてドメインのカテゴリに異議を申し込むことができます。 WCF レポートの [ **ドメイン** ] タブに移動します。 各ドメインの横に省略記号が表示されます。 この省略記号にマウス ポインターを合わせ、[ **紛争カテゴリ**] を選択します。 フライアウトが開きます。 インシデントの優先順位を設定し、推奨されるカテゴリなど、他のいくつかの詳細を指定します。 WCF を有効にする方法とカテゴリに異議を唱える方法の詳細については、「 [Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)」を参照してください。

誤検知/陰性を送信する方法の詳細については、「[Microsoft Defender for Endpointでの誤検知/負のアドレス](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)指定」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/web-protection-response"} -->
## Microsoft Defender for Endpointでの Web 脅威への対応 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-response
- Summary: 悪意のある Web サイトや不要な Web サイトに関連するアラートに対応します。 Web 脅威保護がエンド ユーザーに Web ブラウザーと Windows 通知を通じて通知する方法を理解する

Microsoft Defender for Endpointの Web 保護を使用すると、カスタム インジケーター リスト内の悪意のある Web サイトや Web サイトに関連するアラートを効率的に調査して対応できます。

### Web 脅威アラートを表示する

Microsoft Defender for Endpointは、悪意のある Web アクティビティまたは疑わしい Web アクティビティに対して次の[アラート](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts)を生成します。

- **ネットワーク保護によってブロックされた疑わしい接続**: このアラートは、ネットワーク保護 (ブロック モード) が、カスタム インジケーター リスト内の悪意のある Web サイトまたは Web サイトへのアクセスを停止したときに生成されます。
- **ネットワーク保護によって検出された疑わしい接続**: このアラートは、ネットワーク保護 (監査モード) が、カスタム インジケーター リスト内の悪意のある Web サイトまたは Web サイトへのアクセス試行を検出したときに生成されます。

各アラートは、次の情報を提供します。

- ブロックされた Web サイトにアクセスしようとしたデバイス
- Web 要求の送信に使用されるアプリケーションまたはプログラム
- カスタム インジケーター リスト内の悪意のある URL または URL
- レスポンダーに推奨されるアクション

[Image: Web 脅威保護に関連するアラート]

注:

アラートの量を減らすために、Microsoft Defender for Endpointは、同じデバイス上の同じドメインの Web 脅威検出を毎日 1 つのアラートに統合します。 生成され、 [Web 保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-monitoring)にカウントされるアラートは 1 つだけです。

### Web サイトの詳細を検査する

詳細については、アラートで Web サイトの URL またはドメインを選択します。 これにより、その特定の URL またはドメインに関するページが開き、次のようなさまざまな情報が表示されます。

- Web サイトにアクセスしようとしたデバイス
- Web サイトに関連するインシデントとアラート
- organizationのイベントで Web サイトが表示された頻度

    [Image: ドメインまたは URL エンティティの詳細ページ]

詳細については、「 [URL またはドメイン エンティティ ページについて」を](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-domain)参照してください。

### デバイスを検査する

ブロックされた URL にアクセスしようとしたデバイスをチェックすることもできます。 アラート ページでデバイスの名前を選択すると、デバイスに関する包括的な情報を含むページが開きます。

詳細については、「 [デバイス エンティティ ページについて](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)」を参照してください。

### エンド ユーザー向けの Web ブラウザーと Windows 通知

Defender for Endpoint の Web 保護により、エンド ユーザーは Microsoft Edge やその他のブラウザーを使用して悪意のある Web サイトや不要な Web サイトにアクセスできなくなります。 ブロックは Web ブラウザーではなく [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) によって行われるため、ユーザーには Web ブラウザーから一般的なエラーが表示されます。 Windows からの通知も表示されます。

[Image: 403 エラーを示す Microsoft Edge と Windows 通知]

*Microsoft Edge でブロックされた Web 脅威*

[Image: セキュリティで保護された接続の警告を示す Chrome Web ブラウザーと、]*Chrome でブロックされた Windows 通知 Web 脅威*
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/web-threat-protection"} -->
## Web 脅威から組織を保護する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection
- Summary: Microsoft Defender for Endpoint の Web 保護と、組織を保護する方法について説明します。

Web の脅威に対する保護は、Defender for Endpoint の [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)の一部です。 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)を使用して、Web の脅威からデバイスを保護します。 Microsoft Edge や Chrome、Firefox などの一般的なサード パーティのブラウザーと統合することで、Web の脅威に対する保護は Web プロキシなしで Web の脅威を防止し、外出先や施設内のデバイスを保護できます。 Web 脅威保護は、フィッシング サイト、マルウェア ベクトル、悪用サイト、信頼されていないサイトまたは低評価サイト、および [カスタム インジケーター リスト](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)に含まれているためにブロックしたサイトへのアクセスを停止します。

Web 脅威保護を構成する前に、「前提条件」セクションを確認してください。これには、ネットワーク保護またはMicrosoft Defender SmartScreenを有効にする必要があります。

注:

デバイスが新しいカスタム インジケーターを受け取るまでに最大 2 時間かかる場合があります。

### 前提条件

Web 脅威保護は、ネットワーク保護を使用して、Edge (Windows デバイスを除く)、Microsoft 以外の Web ブラウザー、および非ブラウザー プロセスで Web 閲覧のセキュリティを提供します。 Windows デバイスでは、Edge の Web 脅威保護で SmartScreen Microsoft Defender使用され、ネットワーク保護を有効にする必要はありません。

Edge で Microsoft Defender SmartScreen を有効にするには: [Microsoft Defender SmartScreen を構成](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#smartscreenenabled)します。

デバイスでネットワーク保護を有効にするには、次を実施してください。

- デプロイまたは再デプロイする前に、**[Web とネットワーク保護]** で Defender for Endpoint のセキュリティ ベースラインを編集して、ネットワーク保護を有効にします。 [Defender for Endpoint のセキュリティ ベースラインの確認と割り当てについて説明します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-machines-security-baseline#review-and-assign-the-microsoft-defender-for-endpoint-security-baseline)
- Intune デバイス構成、SCCM、グループ ポリシー、または MDM ソリューションを使用して、ネットワーク保護を有効にします。 [ネットワーク保護の有効化に関する詳細情報](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)

注:

ネットワーク保護を **[監査のみ]** に設定した場合、ブロックは使用できません。 また、Microsoft Edge 上の悪意のある Web サイトや不要な Web サイトへのアクセス試行を検出してログに記録することもできます。

### Web の脅威に対する保護を構成する

Intune の従来の **Web 保護**ポリシーは非推奨となり、デバイスで[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)または[Microsoft Defender SmartScreen](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#smartscreenenabled)が有効になっている場合、Web 脅威保護が有効になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/whats-new-in-microsoft-defender-endpoint"} -->
## Microsoft Defender for Endpointの新機能 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint
- Summary: この記事では、Windows とクロスプラットフォームの両方の更新プログラムなど、Microsoft Defender for Endpointで使用できる新機能について説明します。

この記事では、過去 6 か月間にリリースされたプレビューまたは一般公開 (GA) のMicrosoft Defender for Endpoint機能について説明します。

ビルド番号、機能強化、修正プログラムなど、Microsoft Defender for Endpointの最近のリリースについては、[リリース ノートMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases)参照してください。

[プレビュー機能](https://learn.microsoft.com/ja-jp/defender-xdr/preview)の詳細については、こちらをご覧ください。

### 2026 年 12 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | [リモートレジストリのハードニング](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#remote-registry-hardening) | プレビュー | 予測シールドは、認証情報盗難のリスクがあるWindowsデバイスでのリモートレジストリ保存操作をブロックできるようになりました。 ローカル レジストリ操作には影響がありません。 |
| 機能 | [Linux 上の Microsoft Defender for Endpoint の新しいネットワーク保護機能](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux) | プレビュー | Linuxの新しいネットワーク保護機能は、送信ネットワーク接続やDNSの活動、それぞれの背後にあるプロセスを含め、最小限のリソース負荷ですぐに使える可視性を提供します。 コマンド&コントロール(C2)通信やデータ流出などの不審な活動が、アラートやインシデントとして表れ、セキュリティチームは攻撃に迅速に対応できるようになっています。 高度なハンティングを使えば、悪意のあるIPやドメインへの過去の接続を追跡し、攻撃の全範囲を理解することもできます。**Defender for Endpoint on Linux バージョン 101.26072.0004 以上で、Insiders-Slow チャンネルで利用可能です。 新しいネットワーク保護機能の導入により、Linux(プレビュー)用のレガシーネットワーク保護機能はバージョン101.27012\*からサポートされなくなります。** 詳細については、「[レガシー ネットワーク保護機能の非推奨](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux#deprecation-of-the-legacy-network-protection-feature)」を参照してください。 |
| 機能 | [LinuxおよびWSLでのローカルAIエージェント検出](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview) | プレビュー | オンボーディングされたLinux上でサポートされているローカルAIエージェントとその構成済みMCPサーバーを発見し、AIエージェントのインベントリや高度なハンティングでそれらを調査します。 LinuxにはMicrosoft Defenderバージョン101.26102.0001以降が必要です。 LinuxでのMCPサーバー構成検出には、デバイスが Insiders-Slow 更新チャネル内にいる必要があります。 MCPサーバー構成検出は現在WSLではサポートされていません。 [ディスカバリーの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)と[サポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix)をご覧ください。 |
| リリース - macOS | ビルド 101.26102.0009 | GA | リリース バージョン 20.126102.9.0 リリース: [このリリースの機能強化と機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--december-2026--101261020009)を参照してください。 |
| 機能 | Linuxデスクトップ向けのMicrosoft Defenderサポート | GA | **Microsoft Defender for Endpoint は現在、Linux デスクトップにもサポートを拡大しています。** 現在サーバーでサポートされているすべてのLinuxディストリビューションは、Linuxデスクトップでもサポートされています。 展開方法やセキュリティ機能は、Linuxサーバーとデスクトップの両方で一貫しています。 ライセンスおよびサポートされているディストリビューションの詳細については、「[Microsoft Defender on Linux の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#license-requirements)」を参照してください**Linux 上の Microsoft Defender for Endpoint バージョン 101.26102.0001 以降で利用可能** |
| 機能 | [Linuxの監査モードでの改ざん保護](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-linux-audit-mode) | GA | Defenderの設定、ファイル、ディレクトリ、プロセス、サービスへの不正な変更、rootユーザーによる試みを検出し警告します。 改ざん活動は、アラート、デバイスタイムライン、アドバンスドハンティングを通じて検出されますが、その活動はブロックされません**Linuxバージョン101.26102.0001以降でMicrosoft Defender for Endpoint利用可能です。監査モードでの改ざん保護はデフォルトで有効化され、2026年12月初旬から段階的に展開されます。** |
| 機能 | [Linux用メモリスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#advanced-scan-options) | GA | メモリスキャンは、既知の悪意ある行動やメモリ常駐する脅威の検査を可能にし、Linux上のMicrosoft Defender for Endpointの保護機能を拡張し、高度な攻撃に対する追加の保護層を提供します。 メモリ常駐の脅威は、ディスク上でほとんどフットプリントを使わず直接メモリ上で実行できるため、従来のファイルベースのスキャン技術では検出が困難になるため、セキュリティチームにとってますます困難になっています。 メモリスキャンはこれらの脅威の可視化を高め、インメモリマルウェアや悪意のあるコード注入などの高度な攻撃手法に対する防御を強化します。**Defender バージョン 101.26071.0005 以降で利用可能。** |

### 2026 年 11 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | デバイスインベントリポータルのドメインフィルター | GA | デバイスインベントリでデバイスを Active Directory ドメインでフィルタリングできるようになりました。 これにより、調査やデバイス管理のために特定のドメインに属するデバイスにインベントリを絞り込みやすくなります。 詳細については、「 [デバイスインベントリフィールドおよびフィルター参照](https://learn.microsoft.com/ja-jp/defender-endpoint/device-inventory-field-reference#filters-reference)」を参照してください。 |
| 機能 | [エクスポート評価APIのためのサーバーサイドフィルタリング](https://learn.microsoft.com/ja-jp/defender-endpoint/api/export-assessment-server-side-filtering) | プレビュー | エクスポート評価APIは、取得前にデバイスグループやサポートされているプロパティでレコードを絞り込む `$filter` クエリパラメーターをサポートし、転送および処理するデータを削減します。 |
| 機能 | 機能プレビューページ | プレビュー | 各機能ごとに特定の Defender for Endpoint パブリックプレビュー機能をオンまたはオフに切り替えます。 詳細については、「[Microsoft Defender for Endpoint における個別プレビュー機能の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-preview-features)」を参照してください。 |
| 機能 | Windows向けDefender展開ツールによる組み込み型オフボーディング | プレビュー | 組み込み型オンボーディングと同様に、ツールを実行するにはキーが必要で、パッケージの有効期限を設定でき、.exe または .zip ファイルとしてダウンロードできます。 **[展開パッケージ]**ページで作成したオフボーディングパッケージを追跡します。 詳細については、「[Defender 展開ツールを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows#offboard-by-using-embedded-offboarding-preview)」を参照してください。 |
| リリース - macOS | ビルド101.26092.0012 | GA | リリースバージョン20.126092.12.0がリリースされました: [このリリースの強化および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--november-2026--101260920012)をご覧ください。 |

### 2026 年 10 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | [未発見のデバイスのIPアドレスを含みます](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-ip-addresses-of-undiscovered-devices) | GA | IP containment（Contain IP）は一般提供になりました。 自動攻撃中断の一環として、Defender for Endpoint は未検出またはオンボードされていないデバイスに関連付けられた IP アドレスを封じ込めます。 オンボード済みデバイスは、封じ込め対象の IP アドレスとの受信および送信トラフィックをブロックし、攻撃者が他のデバイスに攻撃を拡散するのを防ぐのに役立ちます。 |
| 機能 | [WindowsおよびmacOSでのローカルAIエージェント検出](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview) | GA | オンボーディングされたWindowsおよびmacOSデバイス上でサポートされているローカルAIエージェントとそれらに構成されたMCPサーバーを検出し、AIエージェントのインベントリや高度なハンティングで調査します。 WindowsはMicrosoft Defender Antivirusプラットフォームのバージョン4.18.26090.9(2609)以降が必要です。 macOSはMicrosoft Defender for Endpointバージョン101.26072.0017以降が必要です。 WSLでのディスカバリーはまだプレビュー段階です。 [ディスカバリーの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)と[サポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix)をご覧ください。 |
| 機能 | [Linux向けアンチウイルス監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#antivirus-antimalware-and-edr-settings-in-defender-for-endpoint-on-linux) | GA | ファイルの自動隔離やプロセスを終了することなく、リアルタイムのマルウェア検出と警告を提供します。 これにより、組織はDefenderの検出効果と性能を、機密ワークロードに対して評価してから強制を開始できます。**Linux 版 Microsoft Defender for Endpoint バージョン 101.26062.0007 以降で利用可能です。** |
| リリース - macOS | ビルド 101.26092.0009 | GA | リリース バージョン 20.126092.9.0 がリリースされました: [このリリースの拡張および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--october-2026--101260920009)をご覧ください。 |
| リリース - macOS | ビルド101.26082.0012 | GA | リリースバージョン20.126082.12.0がリリースされました: [このリリースの拡張機能および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--october-2026--101260820012)をご覧ください。 |
| 機能 | [Microsoft Store アプリケーションの脆弱性評価](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory#microsoft-store-applications) | GA | Microsoft Store経由でインストールされたアプリケーションの脆弱性評価が一般に提供されています。 Defender 脆弱性の管理は、サポートされているMicrosoft Storeアプリケーションを検出し、ソフトウェアインベントリに追加し、脆弱性の有無を評価します。 現在、カバレッジは一般的に使われる一部のアプリケーションに限定されています。 ソフトウェアページの **「ソフトウェア エビデンス」** 欄を使って、脆弱なアプリケーションのファイルパスと、脆弱性のあるアプリ、バージョン、ファイル位置を示す提案クエリを表示してください。 |

### 2026 年 9 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | [WSLコンテナ(WSLc)向けのMicrosoft Defender for Endpointプラグインサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-plugin-wsl) | GA | Microsoft Defender for Endpoint保護をWSLコンテナ(WSLc)で動作するワークロードに拡張します。 デバイスインベントリ、アラート、インシデント、デバイスタイムライン、Advanced Huntingを通じてWSLコンテナの活動を可視化し、セキュリティチームがWindowsおよびLinuxのワークロード全体で脅威を調査・対応できるようにします。 MDEプラグインバージョン2.26.921.1。 |
| 機能 | Linuxデスクトップ向けのMicrosoft Defenderサポート | プレビュー | **Microsoft Defender for Endpointは現在、Linuxデスクトップへのサポートを拡大しています(パブリックプレビュー)。** 現在サーバーでサポートされているすべてのLinuxディストリビューションは、Linuxデスクトップでもサポートされています。 展開方法やセキュリティ機能は、Linuxサーバーとデスクトップの両方で一貫しています。 ライセンスおよび対応ディストリビューションの詳細については、[Linux版Microsoft Defenderの前提](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#license-requirements)条件をご覧ください。 |
| リリース - macOS | ビルド 101.26072.0017 | GA | リリースバージョン20.126072.17.0がリリースされました: [このリリースの拡張機能および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--september-2026--101260720017)をご覧ください。 |
| 機能 | AI 対応に向けた Microsoft セキュア スコア の新しい推奨事項 | GA | Microsoft Defender現在、組織がAIによるサイバー攻撃に対してエンドポイントの信頼を強化するための6 AI-Readiness つのセキュリティ提言をまとめています。 これらの推奨事項は、外部からの可視化エントリポイントを減らし、デバイス起動時にハードウェアによる信頼を確立し、重要なWindowsセキュリティ機能を隔離し、カーネルコードの整合性を保護し、ローカル管理者の情報の横移動の再利用を制限する多層的なセキュリティベースラインを提供します。Microsoft Defenderポータルでは**、Exposure Management**&gt;**Recommendations**&gt;**Devices** **&gt;Misconfigurationsにアクセスし**、**AI-Readiness**タグで絞り込みを行うと、推奨セット全体、影響を受けたデバイス、露出した重要なデバイス、達成したポイント、デバイス安全スコアへの潜在的影響を確認できます。 このビューを使って、修復の優先順位付け、所有権の割り当て、例外の追跡、デバイス資産全体の導入監視に使えます。AI準備に関しては、4つの新しい推奨事項が用意されています。 - **TPM 2.0でハードウェアの信頼ルートを確立**:ハードウェアを基盤としたセキュリティにより暗号鍵、デバイス識別、ブート測定を保護します。 - **VBSで重要なセキュリティ機能を隔離**:オペレーティングシステムのカーネルとは分離された隔離環境で重要なセキュリティ機能を保護します。 - **HVCIでカーネルコードの整合性を強制**する:カーネルモードコードの検証、信頼できないコードをブロックし、実行可能なカーネルメモリの書き込み防止を支援します。 - **Windows LAPSで横移動を制限**:各デバイスごとに固有のパスワードを管理することで、ローカル管理者認証情報の再利用を防ぎます。AI-Readiness コレクションには既存の2つの勧告も含まれています。 - **インターネットに公開されているデバイスでの不要なインターネットへの露出を減らす**: 公共インターネットから不必要にアクセス可能なデバイスの特定と修正を支援します。 - **Secure Bootで起動プロセスを保護**:デバイスが信頼できるファームウェアとソフトウェアを使用して起動できるようにします。 |
| 機能 | [Linux用メモリスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#advanced-scan-options) | プレビュー | メモリスキャンは、既知の悪意ある行動やメモリ常駐する脅威の検査を可能にし、Linux上のMicrosoft Defender for Endpointの保護機能を拡張し、高度な攻撃に対する追加の保護層を提供します。 メモリ常駐の脅威は、ディスク上でほとんどフットプリントを使わず直接メモリ上で実行できるため、従来のファイルベースのスキャン技術では検出が困難になるため、セキュリティチームにとってますます困難になっています。 メモリスキャンはこれらの脅威の可視化を高め、インメモリマルウェアや悪意のあるコード注入などの高度な攻撃手法に対する防御を強化します。**Defender バージョン 101.26071.0005 以降の Insiders-slow チャネルで利用可能です。** |
| 機能 | [WSLコンテナ(WSLc)向けのMicrosoft Defender for Endpointプラグインサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-plugin-wsl) | プレビュー | Microsoft Defender for Endpoint保護をWSLコンテナ(WSLc)で動作するワークロードに拡張します。 デバイスインベントリ、アラート、インシデント、デバイスタイムライン、Advanced Huntingを通じてWSLコンテナの活動を可視化し、セキュリティチームがWindowsおよびLinuxのワークロード全体で脅威を調査・対応できるようにします。**パブリック プレビューで使用できます。 登録するには、 [登録フォーム](https://aka.ms/WSLcpublicpreviewregistration)にご記入ください。** |

### 2026 年 8 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | [Linuxの監査モードでの改ざん保護](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-linux-audit-mode) | プレビュー | Defenderの設定、ファイル、ディレクトリ、プロセス、サービスへの不正な変更、rootユーザーによる試みを検出し警告します。 改ざん活動はアラート、デバイスのタイムライン、Advanced Huntingを通じて検出されますが、その活動はブロックされません。**Linux版Microsoft Defender for Endpoint バージョン101.26072.0004以降のInsiders-slowチャネルで利用可能です。** |
| 機能 | [Linux向けアンチウイルス監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#antivirus-antimalware-and-edr-settings-in-defender-for-endpoint-on-linux) | プレビュー | ファイルの自動隔離やプロセスを終了することなく、リアルタイムのマルウェア検出と警告を提供します。 これにより、組織はDefenderの検出効果と性能を、機密ワークロードに対して評価してから強制を開始できます。**Linux 版 Microsoft Defender for Endpoint バージョン 101.26062.0007 以降で利用可能です。** |
| 機能 | [Linux向けオフボーディングAPIサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/offboard-machine-api) | GA | 組織がMicrosoft Defender for EndpointからOffboard machine APIを通じてLinuxサーバーのオフボーディングを自動化し、大規模にデバイスライフサイクル管理を簡素化できるようにします。**Linux 版 Microsoft Defender for Endpoint バージョン 101.26062.0007 以降で利用可能です。** |
| リリース - macOS | ビルド 101.26062.0012 | GA | リリースバージョン20.126062.12.0がリリースされました: [このリリースの拡張機能および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--august-2026--101260620012)をご覧ください。 |
| リリース - macOS | ビルド 101.26062.0011 | GA | リリースバージョン20.126062.11.0がリリースされました: [このリリースの強化および機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--august-2026--101260620011)をご覧ください。 |

### 2026 年 7 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - macOS | ビルド 101.26062.0009 | GA | リリース バージョン 20.126062.9.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--july-2026--101260620009)参照してください。 |
| リリース - iOS | ビルド 1.1.78290102 | GA | リリース バージョン 1.1.78290102 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios--july-2026--platform-version-1178290102)参照してください。 |
| 機能 | [AIエージェントのランタイム保護アップデート](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview) | プレビュー | AI エージェントのランタイム保護には、次の機能強化が含まれています。- ベンダーがサポートするエージェント イベント インターフェイスが標準のプラットフォームとエンジンの更新チャネルで動作するようになりました。そのため、ベータ チャネルの構成は必要ありません。 エージェントネイティブのイベント検査で、Codex CLI と GitHub Copilot アプリがサポートされるようになりました。- OpenClaw や同様の Node.jsベースのクロー エージェントなど、ベンダーがサポートするイベント インターフェイスを公開していないエージェントで、ネットワーク検査がサポートされるようになりました。詳細については、「[Microsoft Defender for Endpointを使用した AI エージェントのランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview)」を参照してください。 |
| リリース - macOS | ビルド 101.26052.0016 | GA | リリース バージョン 20.126052.16.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--july-2026--101260520016)参照してください。 |
| 機能 | [Linux用Defender展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool) | GA | Defender for Endpoint on Linux バージョン 101.26042.0011 以降から使用できます。 Defender Deployment Tool for Linux は、インストール、オンボード、アップグレード、アンインストールを 1 つのワークフローに組み合わせることで、デプロイを簡略化します。 このツールは、前提条件の検証を自動化し、カスタム インストール パスをサポートし、優先する更新チャネルから特定のDefender バージョンをデプロイできるようにし、ローカル リポジトリを使用する環境でシームレスに動作します。  デプロイエクスペリエンスの簡素化に加えて、お客様は Device Timeline の統合を通じてデプロイの進行状況を完全に把握できるようになりました。これにより、インストール、アップグレード、オンボードの状態のステップ バイ ステップ、フリート全体のデプロイ監視のための高度なハンティング クエリ、デプロイ ステージ、状態、終了コード、トラブルシューティングを簡略化する失敗理由などの詳細なエラーレポートを提供できるようになりました。 これらの機能は、管理者がデプロイの問題をすばやく特定し、オンボードの進行状況を追跡し、Linux 資産全体のデプロイの結果を理解するのに役立ちます。 Defender バージョン 101.26042.0011 以降から使用できます。 |

### 2026 年 6 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - Android | ビルド 1.0.9029.0101 | GA | リリース バージョン 1.0.9029.0101 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--june-2026--platform-1090030101)参照してください。 |
| リリース - macOS | ビルド 101.26042.0020 | GA | リリース バージョン 20.126042.20.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--june-2026--101260420020)参照してください。 |
| 機能 | [ローカルAIエージェント検出 — macOSサポートと新しいエージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview#supported-local-ai-agents-and-mcp-server-configurations) | プレビュー | ローカル AI エージェント検出では、Windowsに加えて macOS エンドポイントもサポートされるようになりました。 この更新プログラムでは、Junie CLI、Kiro CLI、Warp、Hermes Agent、Goose Desktop、Perplexity Desktop、Kiro IDE、Devin Desktop（旧称 Windsurf）、QClaw を含む新しいエージェントの検出サポートも追加します。 詳細については、「 [ローカル AI エージェントの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)」を参照してください。 |
| 機能 | [Windows向け強化版Defender展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows) | GA | このツールの新しいバージョンでは、オンボードが効率化され、次の方法でセキュリティが強化されます。- オンボード パッケージをツールの実行可能ファイルに直接バンドルします。- ツールの実行に必要なデプロイ パッケージの作成時にキーを生成する。- 承認されていない使用のリスクを軽減するために、ユーザーがパッケージの有効期限を構成できるようにします。さらに:- パッケージは、組織のニーズに最も適した形式として、*.exe* ファイルまたは *.zip* ファイルのいずれかでダウンロードできます。- Defender ポータルの新しい [展開パッケージ] ページでは、すべてのパッケージとその現在の状態を一元的に把握できるため、ダウンロードしたパッケージの管理が容易になります。 |
| 機能 | [選択的応答アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/restrict-response-actions-high-value-assets) | GA | 選択的応答アクションを使用すると、組織はオンボード中にデバイスに対する影響の大きいセキュリティ操作を調整できます。 階層 0 システムやその他の価値の高い資産に対する応答アクションの適用方法を正確に制御でき、強力な保護を提供しながら運用の安定性を維持するのに役立ちます。 |
| 機能 | [Defender 脆弱性の管理 における強化された露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score#transition-to-the-new-exposure-score-preview) | GA | Defender 脆弱性の管理の新しい露出スコア モデルが一般公開されました。 このモデルでは、悪用予測データ (EPSS) と、インターネットに接続する状態や重要度などの資産コンテキスト要因を組み込むことで、リスクの優先順位付けと推奨事項の影響の精度が向上します。 詳細については、「Defender 脆弱性の管理と[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)[」の「露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)」を参照してください。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.26050.15 / エンジン 1.1.26050.11 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-antivirus--may-2026--platform-4182605015--engine-112605011)参照してください。 |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、 **インターネットに接続しているデバイスで不要な受信インターネットの露出を減らす** に関する推奨事項が含まれるようになりました。これは、パブリック インターネットからアクセス可能で、不要な攻撃面を表す可能性があるデバイスを識別するのに役立ちます。インターネットに公開されたデバイスは、攻撃者や自動スキャナーにとって主要な侵入口であり、認証情報に対する総当たり攻撃、未修正の脆弱性の悪用、さらにランサムウェア攻撃や攻撃者による手動操作型侵入の初期アクセスの格好の標的となります。この推奨事項により、環境全体でインターネットに接続されているデバイスが一元的に可視化され、組織は露出が予想されるかどうかを検証し、意図しない露出の修復に優先順位を付け、大規模な外部攻撃対象領域を減らすことができます。 |
| 機能 | [ローカルAIエージェント検出](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory#discover-local-ai-coding-agents-on-endpoints-preview) | プレビュー | Microsoft Defender for Endpoint、オンボードされた Windows デバイスで実行されているサポートされているローカル AI エージェント (コーディング エージェントと IDE 拡張機能、デスクトップ AI アシスタント、ローカル AI ランタイム、エージェント プラットフォームなど) が自動的に検出されるようになりました。 検出されたエージェントは、AI エージェント インベントリ、露出マップ、高度なハンティングに資産として表示され、セキュリティ チームは、organization全体のローカル AI エージェントの使用状況を可視化できます。 詳細については、「 [ローカル AI エージェントの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)」を参照してください。 |
| 機能 | [ローカルAIエージェントランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection) | プレビュー | Windows エンドポイントでサポートされているローカル AI エージェントのランタイム保護をパブリック プレビューで利用できるようになりました。 Microsoft Defenderは、エージェント ループ (ユーザー プロンプト、ツール呼び出し、ツール応答) を検査し、実行前に危険なアクティビティをブロックできるため、デバイス レベルでプロンプトの挿入と安全でないエージェントアクションを停止できます。 ブロックされたイベントと監査されたイベントは、インシデントの相関関係と調査ワークフローをサポートするために、Microsoft Defenderにアラートとして表示されます。 詳細については、「 [AI エージェントランタイム保護を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)」を参照してください。 |
| リリース - Linux | ビルド 101.26042.0009 | GA | リリース バージョン 30.126042.0009.0 - [このリリースの考慮事項と更新プログラムを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux-known-issues)参照してください。 |

### 2026 年 5 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | [Windows 7 SP1 および Windows Server 2008 R2 SP1 向け Defender エンドポイントセキュリティソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel#use-the-defender-deployment-tool-to-deploy-defender-endpoint-security) | GA | 従来の Windows 7 SP1 および Windows Server 2008 R2 SP1 デバイス用の Defender for endpoint セキュリティ ソリューションが一般公開されました。 このソリューションは、他のソリューションと比較して、これらのデバイスの高度な保護機能と改善された機能を提供します。 このソリューションは、 [Defender デプロイ ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用して使用できます。 |
| 機能 | [Defender 脆弱性の管理 における強化された露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score#transition-to-the-new-exposure-score-preview) | プレビュー | Defender 脆弱性の管理の新しい露出スコア モデルがプレビューで利用可能になりました。 このモデルでは、悪用予測データ (EPSS) と、インターネットに接続する状態や重要度などの資産コンテキスト要因を組み込むことで、リスクの優先順位付けと推奨事項の影響の精度が向上します。 詳細については、「Defender 脆弱性の管理と[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)[」の「露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)」を参照してください。 |
| 機能 | [Linuxでアンチウイルススキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux) | プレビュー | LinuxのMicrosoft Defender for Endpointでスケジュールされたウイルス対策スキャンを構成できるようになりました。 スケジュールされたスキャンでは、時間単位のクイック スキャン、間隔ベースのクイック スキャン、毎週のフル スキャンがサポートされ、優先順位の低い実行、アイドル時間のスケジュール設定、ランダム化された開始時刻のオプションが用意されています。 マネージド JSON、Microsoft Defender ポータル、または mdatp CLI を使用してスキャンを構成します。 |
| 機能 | [自動デバイス隔離(自動攻撃中断)](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-device-automatic-attack-disruption) | プレビュー | Microsoft Defender for Endpointは、[自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)の一環として、侵害されたデバイスを自動的に分離できるようになりました。 分離は、デバイスをセキュリティ サービスに接続したまま、ほとんどのネットワーク トラフィックをブロックします。 アクションは時間制限があり、インシデントにスコープが設定されており、セキュリティオペレーターはいつでも分離を解放できます。 |
| 機能 | [カスタムデータ収集](https://learn.microsoft.com/ja-jp/defender-endpoint/custom-data-collection) | GA | カスタム データ収集が一般公開されました。 この機能を使用すると、組織は、エンドポイント デバイスからの特定のイベントに対するルールベースのフィルター処理を使用して、既定の構成を超えてテレメトリ コレクションを拡張およびカスタマイズできます。 ルールごとの最大イベント制限は、24 時間のローリング 期間内にデバイスごとに 25,000 イベントから 75,000 イベントに更新されました。 |
| 機能 | [Defender および Intune ポータルから Linux のオフライン セキュリティ インテリジェンス更新設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-offline-security-intelligence-update#configure-the-endpoints) | GA | Defender ポータルとIntune ポータルから直接、Linuxのオフライン セキュリティ インテリジェンスの更新設定を構成できるようになりました。 |
| 機能 | [選択的応答アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/restrict-response-actions-high-value-assets) | プレビュー | 選択的応答アクションを使用すると、組織はオンボード中にデバイスに対する影響の大きいセキュリティ操作を調整できます。 階層 0 システムやその他の価値の高い資産に対する応答アクションの適用方法を正確に制御でき、強力な保護を提供しながら運用の安定性を維持するのに役立ちます。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.26040.7 / エンジン 1.1.26040.8 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-antivirus--april-2026--platform-418260407--engine-11260408)参照してください。 |

### 2026 年 4 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | プレビュー | Microsoft セキュア スコア には、 **セキュア ブート 2023 証明書とブート マネージャーにデバイスが更新されていることを確認**する機能が含まれるようになりました。これにより、2026 年 6 月の有効期限より前に必要な新しい Secure Boot 2023 証明書にまだ移行されていないデバイスを特定できます。古いセキュア ブート証明書に残っているデバイスは、証明書が 2026 年 6 月の有効期限に近づくと、早期ブート プロセスの新しいセキュリティ保護を受け取れなくなる可能性があります。この推奨事項では、環境全体の展開状態を一元的に把握できるため、組織は露出を特定し、修復の優先順位を付け、大規模なロールアウトの進行状況を追跡できます。 推奨事項の詳細については、「[Microsoft Defenderを使用してセキュア ブートの状態を評価する (ブログ)」](https://aka.ms/secureboot-mde)を参照してください。 |
| 機能 | [アクティビティタブ(プレビュー)でアクションの状態を表示](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results#track-the-action-status-in-the-activities-tab-preview) | プレビュー | 特定のインシデントに関連する自動攻撃の中断と予測シールド アクションの現在の状態を表示できるようになりました。 このデータは、インシデント ページの [ **アクティビティ** ] タブで表示します。 データは、ユーザーの [格納](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-user-from-the-network)、 [GPO の強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#gpo-hardening-preview)、 [セーフブートのセキュリティ強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#safeboot-hardening-preview) の応答アクションに適用されます。 |
| リリース - Linux | ビルド 101.26032.0000 | GA | リリース バージョン 30.126032.0000.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--april-2026--101260320000)参照してください。 |
| リリース - macOS | ビルド 101.26032.0016 | GA | リリース バージョン 20.126032.16.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--april-2026--101260320016)参照してください。 |
| リリース - macOS | ビルド 4.18.25040.1 | GA | リリース バージョン 4.18.25040.1 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--april-2026--418250401)参照してください。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.26030.3011 / エンジン 1.1.26030.3008 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-antivirus--march-2026--platform-418260303011--engine-11260303008)参照してください。 |
| リリース - macOS | ビルド 101.26022.0020 | GA | リリース バージョン 20.126022.20.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--april-2026--101260220020)参照してください。 |
| リリース - macOS | ビルド 101.26022.0018 | GA | リリース バージョン 20.126022.18.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--april-2026--101260220018)参照してください。 |
| リリース - Android | ビルド 1.0.8805.0103 | GA | リリースされたビルド 1.0.8805.0103: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--april-2026--platform-1088050103)参照してください。 |

### 2026 年 3 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、組織が一般的なエンドポイント攻撃手法を事前に防ぐのに役立つ新しい推奨事項が含まれるようになりました。  Microsoft HTML アプリケーション ホスト (mshta.exe) からの送信ネットワーク接続をブロックする: mshta.exe (信頼された Windows バイナリ) を悪用して悪意のあるスクリプトを実行し、外部のコマンド アンド コントロール (C2) インフラストラクチャと通信する攻撃を軽減するのに役立ちます。 mshta.exe からの送信接続をブロックすると、一般的な攻撃チェーンが中断され、ペイロードのダウンロードとデータ流出が防止され、陸上以外の攻撃のリスクが軽減されます。 これは、ユーザーの操作を通じて配信される悪意のあるコンテンツを実行するために、攻撃者が mshta.exe などの正当なツールを悪用する ClickFix キャンペーンなど、新興の攻撃キャンペーンに関連します。 |
| リリース - Linux | ビルド 101.26021.0002 | GA | リリース バージョン 30.126021.0002.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--march-2026--101260210002)参照してください。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.26020.6 / エンジン 1.1.26020.3 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#february-2026-platform-418260206--engine-11260203)参照してください。 |
| 機能 | [ライブレスポンスのためのライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) | GA | ライブ応答のライブラリ管理が一般公開されました。 この機能は、ライブ応答セッション中に使用されるファイルとスクリプトを管理するための一元的なビューを提供します。 |
| リリース - macOS | ビルド 101.26012.0017 | GA | リリース バージョン 20.126012.17.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--march-2026--101260120017)参照してください。 |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、組織がリモート アクセスと認証リレー攻撃に関連する一般的な攻撃手法への露出を減らすのに役立つ新しい推奨事項が含まれるようになりました。 - **RDP経由のファイル転送をブロック**:リモート デスクトップ Protocol(RDP)セッションにおけるファイル転送機能を制限します。 これにより、攻撃者が RDP セッションを使用して悪意のあるファイルを環境に転送したり、機密データを流出させたりするのを防ぐことができます。 - **認証リレー攻撃に対するSMBサーバーのセキュリティ強化:** 拡張保護 (EPA)、SMB 署名、SMB 暗号化の適用を含む Server Message Block (SMB) 認証保護を強化することで、資格情報リレー攻撃からサーバーを保護するのに役立ち、認証の完全性を確保するとともに、SMB トラフィックを改ざんや傍受から保護します。 |
| リリース - macOS | ビルド 101.26012.0015 | GA | リリース バージョン 20.126012.15.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--march-2026--101260120015)参照してください。 |
| リリース - Linux | ビルド 101.26012.0007 | GA | リリース バージョン 30.126012.0007.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--march-2026--101260120007)参照してください。 |
| 機能 | [プロアクティブ ユーザー封じ込め (ユーザーを封じ込める)](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-user-from-the-network) | GA | 予測シールド機能の一部であるプロアクティブ ユーザー封じ込め（ユーザーの封じ込め）アクションは、正式に一般提供されました。 このアクションでは、アクティビティ データに露出データを取り込み、侵害されるリスクがある公開された資格情報を特定し、悪意のあるアクティビティを実行するために再利用します。 |

### 2026 年 2 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | 新機能とリリース ノートドキュメントの更新 | GA | 新機能と OS 固有のリリース ノート ページが更新され、新機能、機能強化、修正プログラムへの可視性とアクセスが向上します。- 新しいページ (このページ) は、**Microsoft Defender for Endpointの新機能**という名前になり、最新のリリース ノートへの機能とリンクの両方が含まれています。- [\[リリース ノート\] ページ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases) で、Windows ウイルス対策など、サポートされているすべてのオペレーティング システムのリリースの詳細が統合されるようになりました。 新しいページでは、プラットフォームと日付によって更新プログラムがグループ化されるため、特定の情報を簡単に見つけることができます。- 以前のすべてのリリース ノート ページは、統合リリース ノート ページにリダイレクトされます。 |
| 機能 | Windows 7 でのソフトウェア製品の脆弱性データのサポート | GA | サポートされているすべての Windows バージョンで包括的な脆弱性管理機能を提供するために、Microsoft Defender 脆弱性の管理は Windows 7 デバイス上のソフトウェア製品の脆弱性データを収集するようになりました。 |
| 機能 | [ライブレスポンスのためのライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response) | プレビュー | Microsoft Defender ポータルで、ライブ応答セッション中に使用されるファイルとスクリプトを表示および管理できるようになりました。 この機能強化により、アップロードされたすべてのファイルとそのプロパティを一元的に表示でき、ライブ応答セッションの外部でファイルをアップロード、表示、削除できます。 |
| 機能 | [\[有効な設定\] タブ](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#configuration-management---effective-settings) | GA | デバイス インベントリの [**構成管理**] タブの [**有効な設定**] タブが一般公開されました。 このタブでは、デバイス上の各セキュリティ設定の実際の値と構成ソースを表示できます。 これにより、有効にならない構成の試行を特定し、意図した保護が適用されないギャップを排除できます。 |
| 機能 | ソフトウェア コンポーネントに名前が変更された脆弱な[コンポーネント](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-vulnerable-components) ページ | GA | organizationで識別されたすべてのソフトウェア コンポーネントに対するDefender 脆弱性の管理の可視性を反映するために、[**脆弱なコンポーネント]** ページにソフトウェア **コンポーネント**という名前が付けられます。 |
| 機能 | デバイスの脆弱性レポートエクスペリエンスの向上 | GA | [デバイス脆弱性レポート](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-vulnerable-devices-report)のエクスペリエンスを簡素化および合理化するために、脆弱なデバイス レポートには次の変更と機能強化が含まれるようになりました。- **Windows 10/11 バージョン別の脆弱なデバイスに関する**セクションが削除されました。- レポートのフィルターには **、デバイス グループ** フィルターのみが含まれます。- レポートの履歴が過去 30 日間に制限されるようになりました。- レポートの履歴が過去 30 日間に制限されるようになりました。**注:**これらの変更は現在、政府クラウドのお客様には表示されますが、エアギャップ環境ではまだ表示されません。 この可視性は、今後数か月以内に追加されます。 |
| 機能 | Windows 用 Defender 展開ツールの強化版 | プレビュー | このツールの新しいバージョンでは、オンボードが効率化され、次の方法でセキュリティが強化されます。- オンボード パッケージをツールの実行可能ファイルに直接バンドルします。- ツールの実行に必要なデプロイ パッケージの作成時にキーを生成する。- 承認されていない使用のリスクを軽減するために、ユーザーがパッケージの有効期限を構成できるようにします。さらに、Defender ポータルの新しい [展開パッケージ] ページでは、ダウンロードしたパッケージの管理が容易になり、すべてのパッケージとその現在の状態が一元的に可視化されます。 |
| リリース - macOS | ビルド 101.26012.0012 | GA | リリース バージョン 20.126012.12.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--february-2026--101260120012)参照してください。 |
| リリース - Windows | Sense バージョン 10.8821 | GA | リリースの詳細が利用可能になりました。 [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows--february-2026--platform-108821)参照してください。 |
| リリース - macOS | ビルド 101.25122.0008 | GA | リリース バージョン 20.125122.8.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--february-2026--platform-101251220008)参照してください。 |
| リリース - Linux | ビルド 101.25122.0004 | GA | リリース バージョン 30.125122.0004.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--february-2026--101251220004)参照してください。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.26010.5 / エンジン 1.1.26010.1 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#january-2026-platform-418260105--engine-11260101)参照してください。 |

### 2026 年 1 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - Linux | ビルド 101.25102.0005 | GA | リリース バージョン 30.125102.0005.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--january-2026--platform-101251020005)参照してください。 |
| リリース - macOS | ビルド 101.25122.0007 | GA | リリース バージョン 20.125122.7.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--january-2026--platform-101251220007)参照してください。 |
| リリース - macOS | ビルド 101.25122.0006 | GA | リリース バージョン 20.125122.6.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--january-2026--platform-101251220006)参照してください。 |
| 機能 | [デバイス脆弱性レポート](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-vulnerable-devices-report) の強化 | プレビュー | デバイス脆弱性レポートのエクスペリエンスを簡素化および合理化するために、脆弱なデバイス レポートにいくつかの変更と機能強化が含まれるようになりました (詳細については、こちらをご覧ください)。**注意**: ここでの変更は、政府機関向けクラウドの顧客からはまだ見えません。 |

### 2025 年 12 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - Linux | ビルド 101.25092.0005 | GA | リリース バージョン 30.125092.0005.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--december-2025--platform-101250920005)参照してください。 |
| リリース - Linux | ビルド 101.25092.0002 | GA | リリース バージョン 30.125092.0002.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--december-2025--platform-101250920002)参照してください。 |
| リリース - Android | ビルド 1.0.8412.0101 | GA | リリースされたビルド 1.0.8412.0101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--december-2025--platform-1084120101)参照してください。 |
| リリース - Android | ビルド 1.0.8321.0101 | GA | リリースされたビルド 1.0.8321.0101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--december-2025--platform-1083210101)参照してください。 |
| リリース - macOS | ビルド 101.25102.0019 | GA | リリース バージョン 20.125102.19.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--december-2025--platform-101251020019)参照してください。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.25110.6 / エンジン 1.1.25110.1 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#november-2025-platform-418251106--engine-11251101)参照してください。 |
| 機能 | [トリアージ コレクション](https://learn.microsoft.com/ja-jp/azure/sentinel/datalake/sentinel-mcp-triage-tool) | プレビュー | トリアージ コレクションを使用して、Sentinel モデル コンテキスト プロトコル (MCP) サーバーを使用してインシデントに優先順位を付け、脅威を検出します。 |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、組織が一般的なエンドポイント攻撃手法を事前に防ぐのに役立つ新しい推奨事項が含まれるようになりました。 - **Windows のリモート レジストリ サービスを無効にする**: Windows レジストリへのリモート アクセスを防ぎ、攻撃対象領域を縮小し、不正な構成変更、権限昇格、横移動をブロックします。 - **WindowsワークステーションのNTLM認証を無効にする**: 古く安全性の低いプロトコルのサポートを解除することで、認証情報盗難や横移動攻撃を防ぐのに役立ちます。 |
| 機能 | [CVE例外](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception-overview#types-of-exceptions) | GA | CVE 例外は一般提供となり、 リクエストへの応答の一部として、`status` の理由と `GET /api/vulnerabilities` フィールドもサポートするようになりました。 [詳細はこちら](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-all-vulnerabilities)。 |

### 2025 年 11 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| 機能 | 新しい予測シールド応答アクション | プレビュー | Defender for Endpoint に [、GPO の強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#gpo-hardening-preview) と [セーフブートの強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#safeboot-hardening-preview) 応答アクションが含まれるようになりました。 これらのアクションは [予測シールド](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats) 機能の一部であり、潜在的な脅威を予測して軽減してから具体化します。 |
| 機能 | [カスタムデータ収集](https://learn.microsoft.com/ja-jp/defender-endpoint/custom-data-collection) | プレビュー | カスタム データ収集を使用すると、組織は、特殊な脅威ハンティングとセキュリティ監視のニーズをサポートするために、既定の構成を超えてテレメトリ収集を拡張およびカスタマイズできます。 |
| 機能 | 脆弱性管理が露出管理の下で動く | プレビュー | Microsoft Defender ポータルの **[脆弱性の管理**] セクションが **[露出管理**] の下に表示されるようになりました。 この変更は、Microsoft セキュリティ露出管理への脆弱性管理統合の一部であり、プラットフォームのスコープと機能が大幅に拡張されます。 [詳細はこちら](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/microsoft-defender-vulnerability-management-exposure-management)。 |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、組織が一般的なエンドポイント攻撃手法を事前に防ぐのに役立つ新しい推奨事項が含まれるようになりました。 - **LDAPクライアント署名を必須または** **LDAPサーバー署名を義務付け**る:ディレクトリ要求の整合性を確保し、攻撃者が転送中にグループメンバーシップや権限を改ざんしたり操作できないようにします。 - **LDAPクライアントトラフィックを暗号化**:平文LDAPの代わりに暗号化された通信を強制することで、認証情報や機密ユーザー情報の露出を防ぎます。 - **LDAPチャネルバインディングの強制**:NTLM認証を安全なTLSチャネルにバインドすることで、敵対者が認証セッションをハイジャックしたりリレーしたりするのを防ぎます。 |
| 機能 | Defender 展開ツール - [Windowsデバイス用](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows) - [Linuxデバイス用](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool) | プレビュー | 新しい Defender デプロイ ツールは、Defender エンドポイント セキュリティ ソリューションへのデバイスのオンボードを効率化する軽量の自己更新アプリケーションです。 このツールは前提条件の処理を行い、古いソリューションからの移行を自動化し、複雑なオンボード スクリプト、個別のダウンロード、手動インストールの必要性を排除します。 Windows および Linux デバイスをサポートします。 |
| 機能 | [Windows 7 SP1 および Windows Server 2008 R2 SP1 向け Defender エンドポイントセキュリティソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel#use-the-defender-deployment-tool-to-deploy-defender-endpoint-security) | プレビュー | Defender for endpoint セキュリティ ソリューションは、従来の Windows 7 SP1 および Windows Server 2008 R2 SP1 デバイスで使用できるようになりました。 このソリューションは、他のソリューションと比較して、これらのデバイスの高度な保護機能と改善された機能を提供します。 新しいソリューションは、新しい [Defender デプロイ ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用して使用できます。 |
| リリース - Windows | Windows Defender ウイルス対策: プラットフォーム 4.18.25100.9008 / エンジン 1.1.25100.9002 | GA | [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#october-2025-platform-418251009008--engine-11251009002)参照してください。 |

### 2025 年 10 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - Android | ビルド 1.0.8217.0101 | GA | リリースされたビルド 1.0.8217.0101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--october-2025--platform-1082170101)参照してください。 |
| リリース - Android | ビルド 1.0.8201.0101 | GA | リリースされたビルド 1.0.8201.0101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--october-2025--platform-1082010101)参照してください。 |
| リリース - macOS | ビルド 101.25082.0006 | GA | リリース バージョン 20.125082.6.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--october-2025--platform-101250820006)参照してください。 |
| リリース - iOS | ビルド 1.1.70230101 | GA | リリースされたビルド 1.1.70230101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios--october-2025--platform-1170230101-1169250104)参照してください。 |
| リリース - iOS | ビルド 1.1.69250104 | GA | リリースされたビルド 1.1.69250104: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios--october-2025--platform-1170230101-1169250104)参照してください。 |
| リリース - Windows 用ウイルス対策 | プラットフォーム 4.18.25100.9008 / エンジン 1.1.25100.9002 | GA | プラットフォーム 4.18.25100.9008 およびエンジン 1.1.25100.9002 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#october-2025-platform-418251009008--engine-11251009002)参照してください。 |
| 機能 | [米国政府環境向けの効率的な接続サポート](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity) | プレビュー | Defender for Endpoint では、米国政府機関向けクラウド環境の合理化された接続がサポートされるようになりました。 この機能強化により、必要なサービス エンドポイントの数を減らすことでオンボードが簡素化され、制限されたネットワーク全体の信頼性が向上します。 詳細については、 [必要な接続設定に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#required-connectivity-settings)参照してください。 |
| 機能 | 隔離の除外項目 | GA | [分離除外](https://learn.microsoft.com/ja-jp/defender-endpoint/network-isolation-exclusions)機能が一般公開されました。 分離の除外を使用すると、指定されたプロセスまたはエンドポイントがネットワーク分離の制限をバイパスできます。 これにより、ネットワークの広範な露出が制限されている間、重要な機能を継続できます。 |
| リリース - Linux | ビルド 101.25092.0001 | GA | リリース バージョン 30.125092.0001.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--october-2025--platform-101250920001)参照してください。 |
| 機能 | [CVE例外](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception-overview#types-of-exceptions) | プレビュー | **CVE 例外**を使用して、環境内の分析から特定の一般的な脆弱性と公開 (CVEs) を除外できるようになりました。 CVE 例外を使用すると、organizationに関連するデータの種類を制御したり、特定のデータを修復作業から選択的に除外したりできます。 詳細については、「[Microsoft Defender 脆弱性の管理の例外](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception-overview)」および「例外の[作成、表示、管理」を参照してください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception)。 |
| 機能 | 新しい Microsoft セキュリティ スコアの推奨事項 | GA | Microsoft セキュア スコア には、組織が一般的なエンドポイント攻撃手法を事前に防ぐのに役立つ新しい推奨事項が含まれるようになりました。 - **サーバー上でのウェブ シェルの作成をブロック** (ウェブベースの永続化やリモート コード実行攻撃のリスクを低減) - **コピーまたはなりすまされたシステムツールの使用をブロック** する(攻撃者が正当な管理ユーティリティを横移動や権限昇格のために悪用するのを防ぐため) - **セーフモードでのマシンの再起動をブロック**: エンドポイント保護を無効化しようとしたり、再起動後も活動を持続させようとしたりする攻撃者に対する防御に役立ちます。 |

### 2025 年 9 月

| タイプ | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| リリース - Android | ビルド 1.0.8102.0101 | GA | リリースされたビルド 1.0.8102.0101: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--september-2025--platform-1081020101)参照してください。 |
| リリース - macOS | ビルド 101.25072.0011 | GA | リリース バージョン 20.125072.11.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos--september-2025--platform-101250720011)参照してください。 |
| リリース - macOS | [macOS 上の Microsoft Defender for Endpoint のオフラインセキュリティインテリジェンス更新を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-offline-security-intelligence-update) | GA | 組織がローカル ミラー サーバーからオフラインで macOS エンドポイントのセキュリティ インテリジェンス (ウイルス対策定義/署名) を更新できるようにします。 |
| リリース - Linux | ビルド 101.25082.0003 | GA | リリース バージョン 30.125082.0003.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--september-2025--platform-101250820003-build-1)参照してください。 |
| リリース - Linux | ビルド 101.25072.0003 | GA | リリース バージョン 30.125072.0003.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--september-2025--platform-101250720003-build-2)参照してください。 |
| リリース - iOS | ビルド 1.1.68200103 | GA | リリースされたビルド 1.1.68200103: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios--september-2025--platform-1168200103)参照してください。 |
| リリース - Windows | Sense バージョン 10.8804 | GA | リリースの詳細が利用可能になりました。 [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows--september-2025--platform-108804)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/whats-new-mde-archive"} -->
## Microsoft Defender for Endpoint の新機能アーカイブ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-mde-archive
- Summary: 過去のリリースでMicrosoft Defender for Endpointで利用できた機能を確認してください。

次の機能は、過去のリリースのMicrosoft Defender for Endpointでプレビューまたは一般公開 (GA) でした。

プレビュー機能の詳細については、「 [プレビュー](https://learn.microsoft.com/ja-jp/defender-xdr/preview)機能」を参照してください。

Windows でのMicrosoft Defender for Endpointの新機能の詳細については、「Windows での[Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-releases)」を参照してください。

その他の Microsoft Defender セキュリティ製品の新機能に関する詳細情報は、以下を参照してください。

- [Microsoft Defender XDR の新機能](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- [Microsoft Defender for Office 365 の新機能](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new)
- [Microsoft Defender for Identity の新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)
- [Microsoft Defender for Cloud Apps の新機能](https://learn.microsoft.com/ja-jp/cloud-app-security/release-notes)

特定のオペレーティング システムのMicrosoft Defender for Endpointの詳細については、「[Microsoft Defender for Endpointリリース ノート](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases)」を参照してください。

### 2025 年 8 月

| プラットフォーム | 機能 | プレビュー/GA | 説明 |
| --- | --- | --- | --- |
| Android | ビルド 1.0.8018.0103 | GA | リリースされたビルド 1.0.8018.0103: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android--august-2025--platform-1080180103)参照してください。 |
| macOS | ビルド 101.25062.0006 | GA | リリース バージョン 20.125062.6.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/release-notes-mde-archive#macos--august-2025--101250620006)参照してください。 |
| macOS | [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor-macos) | GA | Defender for Endpoint でプロセスの動作を監視し、システム内のアプリケーション、デーモン、ファイルの動作に基づいて潜在的な脅威を検出および分析できるようになりました。 詳細情報: [macOS 上の Microsoft Defender for Endpoint における動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor-macos) と [動作監視の一般提供開始のお知らせブログ](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/behavior-monitoring-is-now-generally-available-for-microsoft-defender-for-endpoi/4415697)。 |
| Linux | ビルド 101.25062.0003 | GA | リリース バージョン 30.125062.0003.0 リリース: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--august-2025--platform-101250620003)参照してください。 |
| iOS | ビルド 1.1.68140102 | GA | リリースされたビルド 1.1.68140102: [このリリースの拡張機能と機能を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios--august-2025--platform-1168140102)参照してください。 |

### 2025 年 7 月

- Azure Stack HCI OS のサポート (バージョン 23H2 以降) - プレビュー。 Azure Stack HCI OS バージョン 23H2 以降のサポートが追加されました。 Azure Stack HCI OS のサポートは、商用クラウドと政府機関向けクラウド間で展開されています。
- [Microsoft Defender Core サービス](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-overview) - GA。 Microsoft Defender Core サービスは、Microsoft Defender ウイルス対策の安定性とパフォーマンスに役立ちます。
- **(Windows)** Sense バージョン 10.8798 - GA。 エンドポイント エージェントのDefenderの更新エクスペリエンスが簡略化され、統一されました。 このリリースは、Microsoft Update を使用して EDR 更新プログラムを有効にするための最初のステップです。これにより、Windows 10およびWindows 11 デバイス上の OS 更新プログラムとは別に EDR コンポーネントを配信できます。 オンボーディング中の応答アクションの詳細な制御が追加され、有効または無効にするアクションを定義できるようになりました。 [このリリースの拡張機能と機能に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows--july-2025--platform-108798)参照してください。

### 2025 年 5 月

- **(Android)** 開いているワイヤレス接続と証明書に関連するアクティビティのアラートがイベントとして検出されるようになりました。 2025 年 5 月 19 日から、ワイヤレス ネットワークを開くために接続または切断し、自己署名証明書のダウンロード/インストール/削除は、アラートの代わりに [タイムライン] タブにイベントとして表示されます。 詳細については、「 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-network-protection)」を参照してください。
- **(iOS)** オープン ワイヤレス接続に関連するアクティビティのアラートがイベントとして検出されるようになりました。 2025 年 5 月 19 日から、ユーザーがモバイル デバイス上の開いているワイヤレス ネットワークに接続すると、Microsoft Defender ポータルでアラートが生成されなくなります。 代わりに、このアクティビティはイベントとして追加され、デバイス タイムラインの下で表示できます。 詳細については、「 [ネットワーク保護の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-network-protection)」を参照してください。

### 2025 年 4 月

- [検出されていないデバイスの IP アドレスを含む](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-ip-addresses-of-undiscovered-devices) - プレビュー。 IP アドレスを含む場合、攻撃者は他の妥協のないデバイスに攻撃を拡散できなくなります。
- 攻撃面の縮小 (ASR) ルール - 一般提供。 2 つの新しい ASR ルールが一般公開されました。セーフ モードでのマシンの再起動をブロックします。コピーまたは偽装されたシステム ツールの使用をブロックします。
- **(Linux)** ARM64 ベースのLinux サーバーのサポート - GA。 Defender for Endpoint では、Ubuntu、RHEL、Debian、SUSE Linux、Amazon Linux、Oracle Linux上の ARM64 ベースのLinux サーバーがサポートされるようになりました。 詳細については、「[LinuxのMicrosoft Defender for Endpoint」を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)参照してください。
- **(Android)** Google Play の実稼働前トラックを使用して、Android デバイスに Defender for Endpoint プレリリース ビルドをデプロイします。 詳細については、「 [Android デバイスに Defender for Endpoint プレリリース ビルドをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-pretest-android)」を参照してください。

### 2025 年 3 月

- **(iOS)**使いやすさの向上: iOS 上のMicrosoft Defender アプリ インターフェイスの主要な更新。 エンタープライズ ユーザー向けの新しい **Device Protection** 機能カードには、推奨事項カードとタイル ビューを備えた Web Protection、Device Health、脱獄機能が含まれています。 詳細については、「[iOS でのMicrosoft Defender for Endpointのユーザー エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-new-ux)」を参照してください。

### 2025 年 2 月

- Microsoft Defender for Endpoint - GA [での集計レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/aggregated-reporting)。 集約されたレポートでは、重要なイベント プロパティを保持しながら、報告されるイベントのサイズを大幅に削減するために、シグナル レポート間隔が拡張されます。
- **(Android)** Android 上の Defender for Endpoint で、Android 10 が最小バージョンとしてサポートされるようになりました。 Android 8、8.1、9 のサポートは、2025 年 4 月 30 日に終了します。 今後は、Android 10 以降を実行しているデバイスのみがサポートされています。
- **(Android)** Open Wi-Fi Detection update: キャッシュ動作が実装され、ユーザーが 7 日以内に同じ開いている Wi-Fi ネットワークに再接続しても、別のアラートは発生しません。 異なるオープン Wi-Fi ネットワークに対するアラートは、引き続きすぐに生成されます。
- **(iOS)** Open Wi-Fi Detection update: キャッシュ動作が実装され、ユーザーが 7 日以内に同じ開いている Wi-Fi ネットワークに再接続しても、別のアラートは発生しません。 異なるオープン Wi-Fi ネットワークに対するアラートは、引き続きすぐに生成されます。

### 2025 年 1 月

- **(Android)** アラートと機能タイルのレコメンデーション カードを含む新しいダッシュボード。 更新されたダッシュボードでは、アクティブなアラートが目立つように表示され、ナビゲーションを容易にするためにタイル フォームに機能が表示されます。 詳細については、「 [Android 上の Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#android-releases)」を参照してください。
- **(iOS)** アラートと機能タイルのレコメンデーション カードを含む新しいダッシュボード。 更新されたダッシュボードでは、アクティブなアラートが目立つように表示され、ナビゲーションを容易にするためにタイル フォームに機能が表示されます。 詳細については、「 [iOS 上の Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#ios-releases)」を参照してください。
- **(iOS)** iOS 上の Defender for Endpoint で、最小バージョンとして iOS/iPadOS 16.x がサポートされるようになりました。 iOS/iPadOS 15 のサポートは、2025 年 1 月 31 日に終了します。
- **(iOS)** ユーザー登録のサポート。 iOS 版 Microsoft Defender for Endpoint を Intune のユーザー登録済みデバイスに展開できるようになりました。 詳細については、「 [ユーザー登録のセットアップ](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#user-enrollment-setup-only-for-intune-user-enrolled-devices)」を参照してください。

### 2024年11月～12月

- 新しいデモ シナリオ - GA。 [AMSI デモ](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-demonstration-amsi)、[クラウド保護デモ](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-cloud-delivered-protection)、[フォルダー アクセス制御 (ブロック ランサムウェア) デモ](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-controlled-folder-access-ransomware)、[エンドポイント検出と応答 (EDR) 検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection)、[URL 評判 (SmartScreen) デモ](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-smartscreen-url-reputation)の 5 つの新しいデモ シナリオを利用できます。

### 2024 年 12 月

- **(Android)** Android のロータッチ オンボードが一般公開されました。 ロータッチ オンボードでは、サイレント サインオンをサポートし、特定のアクセス許可を自動適用することで、Android デバイスでのセットアップが簡素化されるため、ユーザーはオンボードに必要なアクセス許可のみを付与する必要があります。 Android Enterprise BYOD、COPE、フル マネージド プロファイルをサポートしています。 構成の詳細については、「 [Android のロータッチ オンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/android-intune)」を参照してください。

重要

**デバイス管理者登録済みデバイスのサポート終了**: Microsoft Intuneと Defender for Endpoint は、2024 年 12 月 31 日から[、Google Mobile Services](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/manage-without-gms) (GMS) へのアクセス権を持つデバイス管理者登録済みデバイスのサポートを終了します。 サポートが終了すると、Intuneと Defender for Endpoint は、GMS にアクセスできるデバイスの Android デバイス管理者管理に変更や更新を加えることはありません。また、テクニカル サポートは利用できなくなります。 詳細については、「[Tech Community ブログ: Intune 2024 年 12 月に GMS を使用したデバイスでの Android デバイス管理者のサポートを終了](https://techcommunity.microsoft.com/blog/intunecustomersuccess/intune-ending-support-for-android-device-administrator-on-devices-with-gms-in-de/3915443)する」を参照してください。

### 2024 年 8 月

- **(Android)** ネットワーク保護が一般公開され、すべてのユーザー (バージョン 1.0.6812.0101) に対して既定で有効になりました。 ネットワーク保護は、不正な Wi-Fi 関連する脅威、パイナップル デバイスなどの不正なハードウェア、不正な証明書に対する保護を提供します。 ユーザーは Defender for Endpoint アプリにネットワーク保護カードを表示し、セットアップを完了するために場所のアクセス許可を提供する必要があります。 管理者は、Intune App Configuration ポリシーを使用して既定値を変更できます。 詳細については、「 [Android でのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)」を参照してください。

### 2024 年 7 月

- デバイス インベントリの OT デバイスを監視する - プレビュー。 Defender ポータルで ioT 用のMicrosoft Defenderとの統合の一環として、デバイス インベントリ内の IoT デバイスに加えて [OT デバイスを](https://learn.microsoft.com/ja-jp/defender-for-iot/device-discovery)監視できるようになりました。 詳細については、「[インベントリの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)」を参照してください。
- ラーニング ハブ リソースの移動 - GA。 ラーニング ハブ リソースは、Microsoft Defender ポータルから [learn.microsoft.com](https://go.microsoft.com/fwlink/?linkid=2273118) に移動しました。
- **(iOS)** デバイスのタグ付けが一般公開されました。 管理者は、構成ポリシーを使用してIntuneを使用してデバイス タグを構成し、ユーザーのデバイスにプッシュできます。 詳細については、「 [デバイスのタグ付けを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#device-tagging)」を参照してください。
- **(iOS)** iOS 上のアプリの脆弱性評価が、登録済み (MDM) デバイスで一般提供されるようになりました。 詳細については、「 [アプリの脆弱性評価を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-vulnerability-assessment-of-apps)」を参照してください。
- **(iOS)** iOS のネットワーク保護が一般公開され、すべてのユーザーに対して既定で有効になりました。 ユーザーには、Defender for Endpoint iOS アプリにネットワーク保護カードが表示されます。 管理者は、Intune App Configuration ポリシーを使用して既定値を変更できます。 詳細については、「 [ネットワーク保護の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-network-protection)」を参照してください。
- **(iOS)** 登録済み (MDM) デバイスと登録されていない (MAM) デバイスで、管理者とエンド ユーザーの両方でプライバシー制御を使用できるようになりました。 管理者は Phish Alert Report のプライバシー設定を構成でき、エンドユーザーは自分の組織と共有する情報を設定できます。
- **(iOS)** オプションのアクセス許可と Web 保護を無効にする機能を利用できるようになりました。 管理者は、オンボード中に必須の VPN アクセス許可を適用することなく、BYOD デバイスに Defender for Endpoint を展開できます。 エンド ユーザーは、必須のアクセス許可なしでオンボードし、後で確認できます。 VPN を設定したくないお客様は、Web 保護を無効にして、その機能なしで Defender for Endpoint を展開できます。
- **(iOS)** Microsoft Tunnel との統合。 iOS 上の Defender for Endpoint を、VPN ゲートウェイ ソリューションである Microsoft Tunnel と統合して、1 つのアプリでセキュリティと接続を有効にできるようになりました。
- **(iOS)** 監視対象の iOS デバイスでのエクスペリエンスが向上しました。 iOS 上の Defender for Endpoint には監視対象デバイスに特化した機能があり、デバイスにローカル VPN を設定せずに Web Protection を提供できます。 詳細については、「 [監視対象デバイスの完全な展開](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#complete-deployment-for-supervised-devices)」を参照してください。
- **(iOS)**Microsoft Defender for Endpoint アプリは、**App StoreでMicrosoft Defender**として使用できるようになりました。 この更新プログラムでは、アプリは米国リージョンのコンシューマー向けのプレビューとして利用できます。
- **(iOS)** Android と iOS の脆弱性管理が一般公開されました。 詳細については、「 [脆弱性管理の一般提供の発表](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-general-availability-of-vulnerability-management/ba-p/3071663)」を参照してください。

### 2022 年 12 月

- Microsoft Defender for Endpoint のデバイス コントロールにおけるリムーバブル ストレージのアクセス制御の更新:

    1. Microsoft Intuneリムーバブル 記憶域アクセス制御のサポートが利用可能になりました。 「[Microsoft Intuneでデバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-microsoft-intune)」を参照してください。
    2. リムーバブル ストレージ アクセス制御の新しい既定の適用ポリシーは、すべてのデバイス制御機能用に設計されています。 このポリシーでは、プリンター保護を使用できるようになりました。 既定の拒否ポリシーを作成した場合、組織内でプリンターがブロックされます。

        - Intune: *./Vendor/MSFT/Defender/Configuration/DefaultEnforcement* 詳細は[「Microsoft Intuneでデバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-microsoft-intune)」をご覧ください。
        - グループ ポリシー: *[コンピューターの構成] &gt; [管理用テンプレート] &gt; [Windows コンポーネント] &gt; Microsoft Defender [ウイルス対策] &gt;機能&gt; [デバイス制御] &gt; [既定の適用] の選択* 「[グループポリシーでデバイス制御を設定する」](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-group-policy)を参照してください
- Microsoft Defender for Endpoint のデバイス制御で、プリンター管理用の新しいプリンター保護ソリューションが利用可能になりました。 詳細については、「 [デバイス制御ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)」を参照してください。
- **(Android)** モバイル デバイスのタグ付けが一般公開されました。 この機能により、管理者は Intune の構成ポリシーを使用してタグを設定し、それらをユーザーのデバイスにプッシュできるため、モバイル デバイスの一括タグ付けが可能になります。 ユーザーが Defender をインストールしてアクティブ化すると、クライアント アプリはデバイス タグをセキュリティ ポータルに渡し、デバイス インベントリに表示されます。 この構成は、登録済み (MDM) デバイスと登録解除 (MAM) デバイスの両方で使用できます。 詳細については、「 [デバイスのタグ付け (MDM)」](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-device-tagging) と「 [デバイスのタグ付け (MAM)」](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure-mam#device-tagging)を参照してください。
- **(Android)**Microsoft Defender for Endpoint アプリは Play ストアで**Microsoft Defender**として使用できるようになりました。 この更新プログラムでは、アプリは米国リージョンのコンシューマー向けのプレビューとして利用できます。 職場または個人用アカウントでサインインする方法に基づいて、Microsoft Defender for Endpointまたは個人のMicrosoft Defenderの機能にアクセスできます。 詳細については、「[個人向けのMicrosoft Defender」を](https://www.microsoft.com/microsoft-365/microsoft-defender-for-individuals)参照してください。
- **(Android)** Microsoft Defenderは、バージョン 1.0.3011.0302 以前ではサポートされなくなりました。 ユーザーは、デバイスをセキュリティで保護するために、最新バージョンにアップグレードする必要があります。

### 2022 年 11 月

- [組み込みの保護](https://learn.microsoft.com/ja-jp/defender-endpoint/built-in-protection) が一般公開されました。 組み込みの保護は、ランサムウェアやその他の脅威からorganizationを保護するのに役立ちます。既定の設定を使用すると、デバイスが確実に保護されます。

### 2022 年 10 月

[ネットワーク保護 C2 の検出と修復が一般公開されました](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#block-command-and-control-attacks)。 攻撃者は、多くの場合、既存のインターネットに接続されたサーバーを侵害して、コマンド サーバーと制御サーバーになります。 攻撃者は、侵害されたサーバーを使用して悪意のあるトラフィックを非表示にし、エンドポイントに感染するために使用される悪意のあるボットをデプロイできます。 ネットワーク保護の検出と修復は、セキュリティ操作 (SecOps) チームがエンドポイントを侵害しようとしている悪意のあるネットワークの脅威を特定して対応するのにかかる時間を短縮するのに役立ちます。

- **(Android)** Defender for Endpoint は、Android Enterprise COPE (会社所有の個人が有効) デバイスで一般提供されるようになりました。 企業は、COPE デバイスをオンボードし、[Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)を介して Defender for Endpoint をユーザーのデバイスにプッシュできます。 COPE デバイスは、フィッシングや Web 保護、マルウェア スキャン、ネットワーク保護 (プレビュー)、Microsoft Intuneや条件付きアクセスとの統合による侵害防止など、完全な機能を備えています。 詳細については、「 [Tech Community ブログ: Defender for Endpoint が Android 企業所有の個人所有デバイスで利用できるようになりました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/microsoft-defender-for-endpoint-is-now-available-on-android/ba-p/3626100)」を参照してください。

### 2022 年 9 月

- [Microsoft Defender ポータルで攻撃面の縮小ルール レポートを使用できるようになりました](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)。 Microsoft Defender ポータルで攻撃面の縮小ルール レポートを使用できるようになりました。 この ASR ルール レポートは、デバイスに適用される ASR ルールに関する情報を提供し、脅威の検出、潜在的な脅威のブロック、ASR とデバイスの構成の可視化に役立ちます。
- [組み込みの保護](https://learn.microsoft.com/ja-jp/defender-endpoint/built-in-protection) (プレビュー) がロールアウトされています。組み込みの保護は、ランサムウェアやその他の脅威からデバイスを保護するのに役立つ、改ざん防止などの既定の設定のセットです。
- [デバイス正常性レポートが一般公開されました](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)。 デバイス正常性レポートには、エンドポイントの正常性とセキュリティに関する情報が表示されます。 このレポートには、センサーの正常性状態、ウイルス対策の状態、OS プラットフォーム、Windows 10バージョン、Microsoft Defenderウイルス対策更新プログラムのバージョンを示すトレンド情報が含まれています。
- [Defender for Endpoint を使用している米国政府機関のお客様は、デバイス正常性レポートを利用できるようになりました](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)。 GCC、GCC High、DoD のお客様がデバイス正常性レポートを利用できるようになりました。
- [トラブルシューティング モード](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)は、Windows Server 2012 R2 以降など、より多くの Windows オペレーティング システムで使用できるようになりました。 必要な更新プログラムの詳細については、「 [トラブルシューティング モード](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)」を参照してください。
- **(Android)** 登録済み (MDM) デバイスと登録されていない (MAM) デバイスで、管理者とエンド ユーザーの両方でプライバシー制御を使用できるようになりました。 管理者はアラート レポートでプライバシーを構成でき、エンド ユーザーはorganizationに共有される情報を構成できます。 詳細については、「 [プライバシー制御 (MDM)」](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#privacy-controls-overview) および「 [プライバシー制御 (MAM)」](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure-mam#configure-privacy-controls)を参照してください。
- **(Android)** 登録解除 (MAM) デバイスのオンボード フローで、オプションのアクセス許可を使用できるようになりました。 管理者は、オンボード中に必須の VPN とアクセシビリティのアクセス許可を適用することなく、Defender for Endpoint をデプロイできます。 エンド ユーザーは、これらのアクセス許可なしでオンボードし、後で確認できます。 詳細については、「オプションの [アクセス許可](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure-mam#optional-permissions)」を参照してください。

### 2022 年 8 月

- [デバイスの正常性の状態](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#device-health-status)[デバイスの正常性状態] カードには、特定のデバイスの概要を示す正常性レポートが表示されます。
- [デバイス正常性レポート (プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports) デバイスの状態レポートには、organization内のデバイスに関する概要情報が表示されます。 このレポートには、センサーの正常性状態、ウイルス対策の状態、OS プラットフォーム、Windows 10バージョンを示すトレンド情報が含まれています。
- [macOS での改ざん防止が一般公開されました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/tamper-protection-on-macOS-is-now-generally-available/ba-p/3595422) この機能は、監査モードが既定で有効になっている状態でリリースされ、機能を強制 (ブロック) するかオフにするかを決定できます。 今年後半には、エンドポイントを "ブロック" モードに自動的に切り替える段階的なロールアウト メカニズムが提供されます。このメカニズムは、("ブロック" モード) を有効にするか、機能を無効にするかを選択していない場合にのみ適用されます。
- [macOS とLinuxのネットワーク保護と Web Protection がパブリック プレビューになりました。](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/network-protection-and-web-protection-for-macOS-and-linux-is-now/ba-p/3601576)ネットワーク保護は、インターネット ベースのイベントからデバイスの攻撃面を減らすのに役立ちます。 これにより、従業員がアプリケーションを使用して、インターネット上でフィッシング詐欺、悪用、その他の悪意のあるコンテンツをホストする可能性のある危険なドメインにアクセスできなくなります。 これは、Web Protection for Microsoft Defender for Endpointが構築される基盤です。 これらの機能には、Web 脅威の保護、Web コンテンツのフィルター処理、IP/URL カスタム インジケーターが含まれます。 Web 保護を使用すると、Web の脅威からデバイスを保護し、不要なコンテンツを規制するのに役立ちます。
- [Windows Server 2012 R2 および Windows Server 2016 における Microsoft Defender for Endpoint の導入プロセスの改善](https://learn.microsoft.com/ja-jp/intune/configmgr/core/plan-design/changes/whats-new-in-version-2207#improved-microsoft-defender-for-endpoint-mde-onboarding-for-windows-server-2012-r2-and-windows-server-2016)Configuration Manager バージョン 2207 では、Windows Server 2012 R2 & 2016 の最新の統合Microsoft Defender for Endpointの自動デプロイがサポートされるようになりました。 Defender for Endpoint オンボード ポリシーの対象Windows Server 2012 R2 または Windows Server 2016を実行しているデバイスでは、クライアント設定を使用して構成されている場合、Microsoft Monitoring Agent ベースのソリューションではなく統合エージェントが使用されるようになりました。

### 2022 年 7 月

- [ドメイン コントローラー デバイスの追加 - 評価ラボの機能強化](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus)一般公開 - ドメイン コントローラーを追加して、複数のデバイス間で横移動やマルチステージ攻撃などの複雑なシナリオを実行します。
- [Microsoft Defender for Endpointでのファイル ページの機能強化の発表](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-file-page-enhancements-in-microsoft-defender-for/ba-p/3584004)Microsoft Defender for Endpoint内のファイルを調査したことはありますか? [ファイル] ページとサイド パネルの機能強化に関する最近の発表により、さらに簡単になりました。 ユーザーは、この情報をすべて 1 か所でホストする、より効率的なナビゲーション エクスペリエンスを提供することで、プロセスを合理化できるようになりました。
- [新しいアラート抑制エクスペリエンスの概要](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/introducing-the-new-alert-suppression-experience/ba-p/3562719)新しく高度なアラート抑制エクスペリエンスが一般公開されたことを共有することに興奮しています。 新しいエクスペリエンスにより、細分性と制御性が高まり、ユーザーはMicrosoft Defender for Endpointアラートを調整できます。
- ["Contain" を使用して、侵害された未管理デバイスが組織内でラテラル ムーブメントを行うのを防止します。](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/prevent-compromised-unmanaged-devices-from-moving-laterally-in/ba-p/3482134)今日から、Microsoft Defender for Endpointに登録されていないデバイスが侵害されたと疑われる場合は、SOC アナリストとして"含める" ことが可能になります。 その結果、Microsoft Defender for Endpointに登録されているデバイスは、疑わしいデバイスとの受信/送信通信をブロックするようになりました。
- [米国政府機関のお客様が Defender for Endpoint を使用してモバイル デバイスのサポートを利用できるようになりました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/mobile-device-support-is-now-available-for-us-government/ba-p/3472590)米国政府機関のお客様向けのMicrosoft Defender for Endpointは、Azure米国政府環境に組み込まれており、Azure Commercial で Defender と同じ基盤となるテクノロジを使用します。 このオファリングは、GCC、GCC High、DoD のお客様が利用でき、Windows、macOS、Linuxから Android および iOS デバイスまでプラットフォームの可用性をさらに拡張します。

### 2022 年 6 月

- [Defender for Servers プラン 2 が MDE 統合ソリューションと統合されるようになりました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-cloud/defender-for-servers-plan-2-now-integrates-with-mde-unified/ba-p/3527534)1 つのボタンを使用して、Windows Server 2012 R2 と 2016 の最新の統合ソリューションを Defender for Servers プラン 2 の対象サーバーに展開できるようになりました。
- [Android & iOS のMicrosoft Defender for Endpointのモバイル ネットワーク保護がパブリック プレビューになりました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/mobile-network-protection-in-microsoft-defender-for-endpoint-on/ba-p/3559121)Microsoft では、堅牢な脅威インテリジェンスを使用して、組織がエンドポイントの弱点を特定、評価、修復するのに役立つモバイル ネットワーク保護機能を Defender for Endpoint で提供しています。 Microsoft Defender for Endpointを持つ Android プラットフォームと iOS プラットフォームの両方で、ユーザーがこの新機能を利用できるようになったことをお知らせします。
- **(Android)** Microsoft Defender for Endpointは、マルウェア スキャン、フィッシング リンクからの保護、ネットワーク保護、脆弱性管理、個人プロファイルのユーザー プライバシーを確保するための[プライバシー制御](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#privacy-controls-overview)と組み合わせて、Android Enterprise 個人用プロファイル (BYOD のみ) でサポートされるようになりました。 詳細については、 [お知らせ](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-the-public-preview-of-defender-for-endpoint-personal/ba-p/3370979) と [デプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/android-intune#set-up-microsoft-defender-in-personal-profile-on-android-enterprise-in-byod-mode)を参照してください。

### 2022 年 1 月

- **(Android)** Android と iOS の脆弱性管理が一般公開されました。 詳細については、「 [Android と iOS での脆弱性管理の一般提供の発表](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-general-availability-of-vulnerability-management/ba-p/3071663)」を参照してください。

### 2021 年 11 月

- **(Android)**Android 11 以降 (ビルド 1.0.3501.0301) のMicrosoft Defender for Endpointのアクセス許可の変更。 Microsoft Defender for Endpointには、[Google API レベル 30](https://developer.android.com/training/data-storage/manage-all-files#all-files-access-google-play) で必要に応じて、Android 11 以降を実行しているデバイスに対する[新しいストレージアクセス許可](https://developer.android.com/distribute/play-policies#APILevel30)が必要です。 ユーザーは、ビルド 1.0.3501.0301 以降に更新した後にこのアクセス許可を受け入れる必要があります。これにより、アプリのセキュリティ機能が中断されずに継続されます。 アクセス許可が拒否された場合、デバイスでアプリのセキュリティがオフになります。 詳細については、「[Android でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)」を参照してください。

### 2021 年 10 月

- [Windows Server 2012 R2 と Windows Server 2016 向けのオンボーディングと機能の同等性が更新されました (プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server) 新しい統合ソリューション パッケージでは、依存関係とインストール手順を削除することで、サーバーのオンボードが容易になります。 さらに、この統合ソリューション パッケージには、多くの新機能の機能強化が付属しています。
- Windows 11サポートがMicrosoft Defender for Endpointと Microsoft 365 Defender に追加されました。

### 2021 年 9 月

- [Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) 。 Microsoft Defender for Endpointの Web 保護機能の一部として、Web コンテンツ フィルターを使用すると、organizationのセキュリティ チームは、コンテンツ カテゴリに基づいて Web サイトへのアクセスを追跡および規制できます。 カテゴリには、成人コンテンツ、高帯域幅、法的責任、レジャー、未分類が含まれます。 これらのカテゴリの 1 つ以上に分類される多くの Web サイトは悪意がない可能性がありますが、コンプライアンス規制、帯域幅の使用、またはその他の懸念のために問題になる可能性があります。 [Web コンテンツのフィルター処理について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)。

### 2021 年 8 月

- [Microsoft Defender for Endpoint Plan 1](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1)（プレビュー）。 Defender for Endpoint Plan 1 (プレビュー) は、次世代の保護、攻撃面の削減、一元的な管理とレポート、API を含むエンドポイント保護ソリューションです。 Defender for Endpoint Plan 1 (プレビュー) は、次のようなお客様向けの新しい提供内容です:

    - エンドポイント保護機能を試す
    - Microsoft 365 E3 を利用しており、
    - まだMicrosoft 365 E5を持っていない

    Defender for Endpoint Plan 1 (プレビュー) の詳細については、[Microsoft Defender for Endpoint Plan 1 (プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1) を参照してください。

    既存 [の Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) 機能は、Defender for Endpoint Plan 2 と呼ばれます。
- (プレビュー) [Web コンテンツ のフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) Web コンテンツのフィルター処理は、Microsoft Defender for Endpointの Web 保護機能の一部です。 これにより、organizationはコンテンツ カテゴリに基づいて Web サイトへのアクセスを追跡および規制できます。 これらの Web サイトの多くは、悪意はありませんが、コンプライアンス規制、帯域幅の使用、またはその他の懸念のために問題になる可能性があります。

### 2021 年 6 月

- [デルタ エクスポート ソフトウェアの脆弱性評価](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties#31-methods) API [脆弱性と安全な構成の評価をエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties) API コレクションへの追加。  デバイス別のorganizationのソフトウェア脆弱性評価のスナップショット全体を取得するために使用される完全なソフトウェア脆弱性評価 (JSON 応答) とは異なり、デルタ エクスポート API 呼び出しは、選択した日付から現在の日付 ("delta" API 呼び出し) の間に発生した変更のみをフェッチするために使用されます。 毎回大量のデータを含む完全なエクスポートを取得する代わりに、新しい、修正された、更新された脆弱性に関する特定の情報のみを取得します。 デルタ エクスポート API 呼び出しを使用して、"修正された脆弱性の数" や "organizationに追加された新しい脆弱性の数" などのさまざまな KPI を計算することもできます。
- [脆弱性とセキュリティで保護された構成の評価をエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-assessment-methods-properties) Api  デバイスごとに脅威と脆弱性の管理データをプルする API のコレクションを追加します。 セキュリティで保護された構成評価、ソフトウェア インベントリ評価、ソフトウェア脆弱性評価など、さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。
- [修復アクティビティ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-methods-properties) Api  テナント内で作成された脅威と脆弱性の管理の修復アクティビティを含む応答を返す API のコレクションを追加します。 応答情報の種類には、ID ごとの 1 つの修復アクティビティ、すべての修復アクティビティ、および 1 つの修復アクティビティの公開デバイスが含まれます。
- [デバイス検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery) 余分なアプライアンスや面倒なプロセスの変更を必要とせずに、会社のネットワークに接続されている管理されていないデバイスを見つけるのに役立ちます。 オンボードデバイスを使用すると、ネットワーク内のアンマネージド デバイスを見つけ、脆弱性とリスクを評価できます。 その後、検出されたデバイスをオンボードして、ネットワーク内にアンマネージド エンドポイントを持つことに関連するリスクを軽減できます。

    重要

    標準検出は、2021年7月19日より、すべてのお客様向けの既定モードになります。 [ **設定]** ページから "基本モード" を保持することを選択できます。
- [デバイス グループ定義に、](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) 条件ごとに複数の値を含めることができるようになりました。 複数のタグ、デバイス名、ドメインを 1 つのデバイス グループの定義に設定できます。
- [モバイル アプリケーション管理のサポート](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-new-capabilities-on-android-and-ios/ba-p/2442730) この機能強化により、Intune を使用してモバイル アプリケーションを管理している場合に、Microsoft Defender for Endpoint でマネージド アプリ内の組織のデータを保護できるようになります。 モバイル アプリケーション管理の詳細については、 [こちらのドキュメント](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/mam-faq)を参照してください。
- [Microsoft Tunnel VPN の統合](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/announcing-new-capabilities-on-android-and-ios/ba-p/2442730) Microsoft Tunnel VPN 機能が Android 用アプリMicrosoft Defender for Endpoint統合されました。 この統合により、組織は、モバイル脅威防御とモバイル デバイスからオンプレミス リソースにアクセスする機能の両方を提供する 1 つのセキュリティ アプリで、シンプルなエンド ユーザー エクスペリエンスを提供できます。一方、セキュリティチームと IT チームは、使い慣れているのと同じ管理者エクスペリエンスを維持できます。
- [iOS での脱獄検出](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#conditional-access-with-defender-for-endpoint-on-ios) iOS 上のMicrosoft Defender for Endpointでの脱獄検出機能が一般公開されました。 これにより、既に存在するフィッシング保護が強化されます。 詳細については、「 [デバイス リスク信号に基づく条件付きアクセス ポリシーの設定](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#conditional-access-with-defender-for-endpoint-on-ios)」を参照してください。

### 2021 年 3 月

[Microsoft Defenderポータルで改ざん防止の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-windows-configure#manage-tamper-protection-for-your-organization-using-microsoft-defender-portal)*テナントアタッチ*というメソッドを使用して、Windows 10、Windows Server 2016、Windows Server 2019、Windows Server 2022 で改ざん防止設定を管理できます。

### 2021 年 1 月

- [Windows Virtual Desktop](https://azure.microsoft.com/services/virtual-desktop/) Microsoft Defender for Endpoint、Windows Virtual Desktop のサポートが追加されました。

### 2020 年 12 月

- [iOS 向け Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios) Microsoft Defender for Endpoint iOS のサポートが追加されました。 iOS 用のMicrosoft Defender for Endpointをインストール、構成、更新、および使用する方法について説明します。

### 2020 年 9 月

- [Android 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android) Microsoft Defender for Endpoint Android のサポートが追加されました。 Android 用のMicrosoft Defender for Endpointをインストール、構成、使用するためのプロビジョニング (2020 年 8 月の前のスプリントで導入) に加えて、このスプリントでは、Android 用のMicrosoft Defender for Endpointを "更新" するためのプロビジョニングが導入されています。
- [脅威と脆弱性の管理 macOS のサポート](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) macOS の脅威と脆弱性の管理は現在パブリック プレビュー段階にあり、macOS デバイスの脆弱性を継続的に検出して、リスクに焦点を当てて修復の優先順位を付けるのに役立ちます。 詳細については、[ブログ投稿Microsoft Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/microsoft-defender-for-endpoint-adds-depth-and-breadth-to-threat/ba-p/1695824)参照してください。

### 2020 年 8 月

- [Android 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android) Microsoft Defender for Endpoint Android のサポートが追加されました。 記事 [Microsoft Defender for Endpoint Android 用の](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)Microsoft Defender for Endpointをインストール、構成、および使用する方法の詳細。

### 2020 年 7 月

- [証明書のインジケーターを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) 証明書を許可またはブロックするインジケーターを作成します。

### 2020 年 6 月

- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) Microsoft Defender for Endpointでは、Linuxのサポートが追加されました。 この記事[Microsoft Defender for Endpoint Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) LinuxにMicrosoft Defender for Endpointをインストール、構成、更新、および使用する方法の詳細について説明します。
- [評価ラボの攻撃シミュレーター](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus) Microsoft Defender for Endpointさまざまな脅威シミュレーション プラットフォームと提携して、ポータル内からプラットフォームの機能をテストするための便利なアクセスを提供します。

### 2020 年 4 月

- [脅威 & 脆弱性管理 API のサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)Organizationの脅威にさらされたスコアやデバイスのセキュリティ スコア、ソフトウェアとデバイスの脆弱性インベントリ、ソフトウェア バージョンの配布、デバイスの脆弱性情報、セキュリティに関する推奨事項情報を取得するなど、脅威 & 脆弱性管理関連の API 呼び出しを実行します。 詳細については、[ブログ投稿Microsoft Tech Community](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/threat-amp-vulnerability-management-apis-are-now-generally/ba-p/1304615)参照してください。

### 2019年11月～12月

- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac) Microsoft Defender for Endpoint for Mac は、次世代の保護を Mac デバイスに提供します。 統合エンドポイント セキュリティ プラットフォームのコア コンポーネントは、 [エンドポイントの検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)など、Mac デバイスで使用できるようになります。
- [Threat & Vulnerability Management アプリケーションとアプリケーション バージョンの終了情報](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)有効期間が終了したアプリケーションとアプリケーションのバージョン (EOL) は、そのようにタグ付けまたはラベル付けされます。そのため、サポートされなくなり、アンインストールまたは置き換えるアクションを実行できます。 これにより、パッチが適用されていないアプリケーションによるさまざまな脆弱性の暴露に関連するリスクを軽減できます。
- [脅威 & 脆弱性管理の高度なハンティング スキーマ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)高度なハンティング スキーマの Threat & Vulnerability Management テーブルを使用して、ソフトウェア インベントリ、脆弱性ナレッジ ベース、セキュリティ構成評価、およびセキュリティ構成ナレッジベースについてクエリを実行します。
- [脅威 & 脆弱性管理ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)新しいアクセス許可を使用して、SecOps 指向のロール、脅威 & 脆弱性管理指向のロール、またはハイブリッド ロールを作成する柔軟性を最大限に高め、承認されたユーザーのみが特定のデータにアクセスしてタスクを実行できるようにします。 また、脅威 & 脆弱性管理ロールが脆弱性関連のデータのみを表示できるか、修復と例外を作成および管理できるかを指定することで、さらに細分性を実現することもできます。

### 2019 年 10 月

- [IP アドレス、URL、ドメインのインジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) 独自の脅威インテリジェンスを使用して URL/ドメインを許可またはブロックできるようになりました。
- [Microsoft 脅威エキスパート - エキスパート オンデマンド](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications) これで、ポータル内のいくつかの場所からMicrosoft 脅威エキスパートに相談して、調査のコンテキストで役立つオプションが提供されました。
- [接続された Azure AD アプリケーション](https://learn.microsoft.com/ja-jp/defender-endpoint/connected-applications) [**接続済みアプリケーション]** ページには、organizationのMicrosoft Defender for Endpointに接続されているAzure AD アプリケーションに関する情報が表示されます。
- [API エクスプローラー](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-explorer) API エクスプローラーを使用すると、API クエリを構築して実行したり、使用可能な Microsoft Defender for Endpoint API エンドポイントの要求をテストして送信したりできます。

### 2019 年 9 月

- [Intuneを使用した改ざん防止の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-windows-configure#configure-tamper-protection-in-microsoft-intune)Microsoft 365 デバイス管理 ポータル (Intune) で、organizationの改ざん防止 (またはオフ) を有効にできるようになりました。
- [ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response) リモート シェル接続を使用して、デバイスへの即時アクセスを取得します。 詳細な調査作業を行い、すぐに対応アクションを実行して、特定された脅威をリアルタイムで迅速に封じ込めます。
- [評価ラボ](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus) Microsoft Defender for Endpoint評価ラボは、プラットフォームの機能の評価、シミュレーションの実行、予防、検出、修復機能の動作の確認に集中できるように、デバイスと環境の構成の複雑さを排除するように設計されています。
- [Windows Server 2008 R2 SP1](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server) Windows Server 2008 R2 SP1 をオンボードできるようになりました。

### 2019 年 6 月

- [脅威 & 脆弱性管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) エンドポイントの脆弱性と構成ミスの検出、優先順位付け、修復にリスクベースのアプローチを使用する新しい組み込み機能。
- [デバイスの正常性とコンプライアンス レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)デバイスの正常性とコンプライアンス レポートには、organization内のデバイスに関する高レベルの情報が表示されます。

### 2019 年 5 月

- [脅威に対する保護のレポート](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-protection-reports)脅威保護レポートでは、組織内で生成されたアラートに関する概要が提供されます。
- [Microsoft 脅威エキスパート](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications) Microsoft 脅威エキスパートは、プロアクティブなハンティング、優先順位付け、追加のコンテキストと分析情報を提供する、Microsoft Defender for Endpointの新しいマネージド脅威ハンティング サービスであり、セキュリティ オペレーション センター (SOC) が脅威を迅速かつ正確に特定して対応する権限をさらに強化します。 Microsoft のお客様が Microsoft 365 の一部としてセキュリティ操作機能を強化するために利用できる、追加の専門知識と光学層が提供されます。
- [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) インジケーターの API が一般公開されました。
- [相互運用性](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-applications) Microsoft Defender for Endpointは、プラットフォームの検出、調査、脅威インテリジェンス機能の強化に役立つサード パーティ製アプリケーションをサポートします。

### 2019 年 4 月

- [Microsoft 脅威エキスパート の標的型攻撃通知機能](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications) Microsoft 脅威エキスパートの標的型攻撃通知アラートは、組織が、タイムライン、侵害の範囲、侵入方法など、できるだけ多くの情報を迅速に提供できるように調整されているため、ネットワーク内の重大な脅威に注意を向けることができます。
- [Microsoft Defender for Endpoint API](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-supported-os) Microsoft Defender for Endpointは、一連のプログラム API を通じて、そのデータとアクションの多くを公開します。 これらの API を使用すると、ワークフローを自動化し、Microsoft Defender for Endpoint機能に基づいてイノベーションを行うことができます。

### 2019 年 2 月

- [インシデント](https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue) インシデントはMicrosoft Defender for Endpointの新しいエンティティであり、関連するすべてのアラートと関連エンティティをまとめ、より広範な攻撃のストーリーを語り、アナリストは複雑な脅威の観点からより優れた視点を得ることができます。
- [以前のバージョンの Windows をオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel) サポートされているバージョンの Windows デバイスをオンボードして、センサー データを Microsoft Defender for Endpoint センサーに送信できるようにします。

### 2018 年 10 月

- [攻撃面の減少 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)Windows Server 2019 では、すべての ASR ルールがサポートされるようになりました。
- [フォルダー アクセスの制御 (CFA)](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure) Windows Server 2019で CFA がサポートされるようになりました。
- [カスタム検出](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)カスタム検出を使用すると、不審な脅威や新たな脅威など、あらゆる種類の動作のイベントを監視するカスタム クエリを作成できます。 これは、カスタム検出ルールの作成を通じて高度なハンティングの機能を使用して行うことができます。
- [Azure Security Centerとの統合](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server) Microsoft Defender for Endpoint Azure Security Centerと統合され、包括的なサーバー保護ソリューションが提供されます。 この統合により、Azure Security CenterはMicrosoft Defender for Endpointの機能を活用して、Windows Server の脅威検出を強化できます。
- [マネージド セキュリティ サービス プロバイダー](https://learn.microsoft.com/ja-jp/defender-endpoint/mssp-support) (MSSP) のサポート Microsoft Defender for Endpointは、MSSP 統合を提供することで、このシナリオのサポートを追加します。 この統合により、MSSP は、MSSP のお客様のMicrosoft Defender セキュリティ センター ポータルにアクセスし、電子メール通知をフェッチし、セキュリティ情報とイベント管理 (SIEM) ツールを使用してアラートを取得するアクションを実行できます。
- [リムーバブル デバイスコントロール](https://cloudblogs.microsoft.com/microsoftsecure/2018/12/19/windows-defender-atp-has-protections-for-usb-and-removable-devices/)Microsoft Defender for Endpointには、特定のハードウェア ID を許可またはブロックするための新しい設定など、リムーバブル デバイスからの脅威を防ぐのに役立つ複数の監視および制御機能が用意されています。
- iOS および Android デバイスのサポート iOS および Android デバイスがサポートされ、サービスにオンボードできるようになりました。
- [脅威の分析](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics) Threat Analytics は、新たな脅威と発生が特定されるとすぐに、Microsoft Defender for Endpoint研究チームによって公開される一連の対話型レポートです。 レポートは、セキュリティ運用チームが環境への影響を評価し、影響を含め、組織の回復性を高め、特定の脅威を防ぐための推奨アクションを提供するのに役立ちます。
- Windows 10 バージョン 1809 には、2 つの新しい攻撃面削減ルールがあります。

    - [Adobe Reader による子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-adobe-reader-from-creating-child-processes)
    - [Office の通信アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes)
- [Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)
- マルウェア対策スキャン インターフェイス (AMSI) も Office VBA マクロをカバーするように拡張されました。 [Office VBA + AMSI: 悪意のあるマクロの実態を解き明かす](https://cloudblogs.microsoft.com/microsoftsecure/2018/09/12/office-vba-amsi-parting-the-veil-on-malicious-macros/)。

    - Microsoft Defenderウイルス対策 (Windows 10 バージョン 1809 の新機能) をサンドボックス (プレビュー) [内で実行](https://www.microsoft.com/security/blog/2018/10/26/windows-defender-antivirus-can-now-run-in-a-sandbox)できるようになり、セキュリティが強化されました。
    - Microsoft Defenderウイルス対策スキャンの [CPU 優先度設定を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus)します。

### 2018 年 3 月

- [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language)Microsoft Defender for Endpointで高度なハンティングを使用してデータにクエリを実行します。
- [攻撃面の減少 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)新しく導入された ASR ルールは次のとおりです。

    - [ランサムウェアに対する高度な保護を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#use-advanced-protection-against-ransomware)
    - [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem)
    - [PSExec コマンドと WMI コマンドから発生するプロセス作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands)
    - [USB から実行される信頼されていない、署名されていないプロセスをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-untrusted-and-unsigned-processes-that-run-from-usb)
    - [メール クライアントと Web メールからの実行可能なコンテンツをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-content-from-email-client-and-webmail)
- [調査と修復の自動化](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations) 自動調査を使用して、脅威を調査して修復します。

    注:

    Windows 10バージョン 1803 以降から使用できます。
- [条件付きアクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/conditional-access) 条件付きアクセスを有効にして、ユーザー、デバイス、データをより適切に保護します。
- [Microsoft Defender for Endpoint コミュニティ センター](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/bd-p/MicrosoftDefenderATP)Microsoft Defender for Endpointコミュニティセンターは、コミュニティメンバーが製品に関する経験を学び、共同作業し、共有できる場所です。
- [制御されたフォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure)フォルダー アクセスの制御を使用して、信頼されていないプロセスがディスク セクターへの書き込みをブロックできるようになりました。
- [Windows および Mac クライアント デバイスをMicrosoft Defender for Endpointにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)Microsoft Defender for Endpoint は、Windows および Windows 以外のプラットフォームに一元化されたセキュリティ運用エクスペリエンスを提供します。 サポートされているさまざまなオペレーティング システム (OS) からのアラートをMicrosoft Defender セキュリティ センターに表示し、organizationのネットワークをより適切に保護できます。
- [役割ベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)ロールベースのアクセス制御 (RBAC) を使用して、セキュリティ運用チーム内にロールとグループを作成して、ポータルへの適切なアクセス権を付与できます。
- [Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)Microsoft Defenderウイルス対策は、Microsoft 365 サービス間で検出状態を共有し、Microsoft Defender for Endpointとの相互運用を行うようになりました。 詳細については、「[クラウド提供の保護を通じてMicrosoft Defenderウイルス対策で次世代テクノロジを使用](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)する」を参照してください。
- 一目でブロックすると、非ポート可能な実行可能ファイル (JS、VBS、マクロなど) と実行可能ファイルをブロックできるようになりました。 詳細については、「 [一目でブロックを有効にする」を](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)参照してください。

### リリース ノート アーカイブ

アーカイブされたプラットフォーム固有のビルドとバージョンの履歴 (macOS、Linux、Windows EDR) については、「[Microsoft Defender for Endpointリリース ノート - アーカイブ](https://learn.microsoft.com/ja-jp/defender-endpoint/release-notes-mde-archive)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/why-use-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策をMicrosoft Defender for Endpointと共に使用する必要がある理由 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/why-use-microsoft-defender-antivirus
- Summary: 最適な結果を得るには、Microsoft Defenderウイルス対策を他の Microsoft オファリングと共に使用します。

Microsoft Defenderウイルス対策は、[Microsoft Defender for Endpoint (Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)) の次世代の保護コンポーネントです。

Microsoft Defender for Endpointでは Microsoft 以外のウイルス対策ソリューションを使用できますが、Defender for Endpoint と共に Microsoft Defender ウイルス対策を使用する利点があります。 Microsoft Defenderウイルス対策は優れた次世代ウイルス対策ソリューションであるだけでなく、[エンドポイントの検出と対応](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)、[自動調査や修復](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)など、他の Defender for Endpoint 機能と組み合わせることで、製品やサービス間で調整されるより優れた保護を得ることができます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### Microsoft Defenderウイルス対策をMicrosoft Defender for Endpointと共に使用する 13 の理由

| # | メリット | 共同作業の重要性 |
| --- | --- | --- |
| 1 | ウイルス対策信号の共有 | Microsoft のアプリケーションとサービスは、エンタープライズ organization全体でシグナルを共有し、より強力な単一プラットフォームを提供します。 [Microsoft Defender for Endpoint の MITRE ATT&CK ベースの評価から得られた分析情報](https://www.microsoft.com/security/blog/2018/12/03/insights-from-the-mitre-attack-based-evaluation-of-windows-defender-atp/)を参照してください。 |
| 2 | 脅威分析とデバイスのスコア | Microsoft Defender ウイルス対策は、[脅威分析](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)と [Microsoft セキュア スコア for Devices](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-microsoft-secure-score-devices) によって使用される基になるシステム データを収集します。 これにより、organizationのセキュリティ チームに、organizationのセキュリティ体制を改善するための推奨事項や機会など、より意味のある情報が提供されます。 |
| 3 | パフォーマンス | Microsoft Defender for Endpointは、Microsoft Defenderウイルス対策を使用するように設計されているため、これらのオファリングを一緒に使用するとパフォーマンスが向上します。 [Microsoft Defender Antivirus を評価する](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus)と[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-mde)。 |
| 4 | ブロックされたマルウェアの詳細 | ブロックされたマルウェアの詳細とアクションは、Microsoft Defenderウイルス対策とMicrosoft Defender for Endpointで利用できます。 [マルウェア & 他の脅威について理解する](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/understanding-malware)。 |
| 5 | 攻撃面の縮小 | organizationのセキュリティ チームは、脆弱性 (攻撃対象領域) を減らし、攻撃者が攻撃を実行する方法を減らすことができます。 攻撃面の縮小では、さまざまなルールにクラウド保護が使用されます。 [攻撃面の縮小の概要を確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)。 |
| 6 | ネットワーク保護 | organizationのセキュリティ チームは、特定の URL と IP アドレスをブロックすることでネットワークを保護できます。 [ネットワークを保護します](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)。 |
| 7 | ファイル、IP アドレス、URL、証明書の許可またはブロックインジケーターなどのインジケーター | 組織のセキュリティ チームは、既知の侵害インジケーター (IoC) をブロックする脅威インテリジェンスをインポートできます。[侵害インジケーター (IoC) の概要を見る](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) |
| 8 | ファイルのブロック | organizationのセキュリティ チームは、特定のファイルをブロックできます。 [ネットワーク内のファイルを停止して検疫します](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts#stop-and-quarantine-files-in-your-network)。 |
| 9 | イベントの監査 | 監査イベント信号は、 [エンドポイントの検出と応答の機能](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)で使用できます。 (これらのシグナルは、Microsoft 以外のウイルス対策ソリューションでは使用できません)。 |
| 10 | OneDrive を使用したファイルの回復 | Microsoft Defenderウイルス対策を[Office 365](https://learn.microsoft.com/ja-jp/Office365/Enterprise)と共に使用していて、デバイスがランサムウェアによって攻撃された場合、ファイルは保護され、回復可能です。 [OneDrive Files Restore と Windows Defender はランサムウェア保護をさらに 1 歩進めます](https://techcommunity.microsoft.com/t5/Microsoft-OneDrive-Blog/OneDrive-Files-Restore-and-Windows-Defender-takes-ransomware/ba-p/188001)。 |
| 11 | フォルダー アクセスの制御 (CFA) | organizationのセキュリティ チームは、不明なアプリケーションやサービスが保護されたフォルダーに書き込むのを防ぐことで、マルウェアがエンド ユーザー データを暗号化できないようにすることができます。 [制御されたフォルダー アクセスの概要を取得します](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure)。 |
| 12 | 地理データ | ISO 270001とデータ保持に準拠した地理的データは、organizationの選択した地理的主権に従って提供されます。 [「コンプライアンス オファリング: ISO/IEC 27001:2013 Information Security Management Standards](https://learn.microsoft.com/ja-jp/compliance/regulatory/offering-ISO-27001)」を参照してください。 |
| 13 | テクニカル サポート | Microsoft Defender for EndpointをMicrosoft Defenderウイルス対策と共に使用することで、テクニカル サポートを呼び出す会社が 1 つ存在します。 [Microsoft Defender ウイルス対策を使用して、サービスの問題のトラブルシューティングを行い、イベント ログとエラー コードを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)。 |

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)

### さらに詳しくは

[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)

[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/zero-trust-with-microsoft-defender-endpoint"} -->
## Microsoft Defender for Endpointを使用したゼロ トラスト - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/zero-trust-with-microsoft-defender-endpoint
- Summary: Microsoft Defender for Endpointは、強力なゼロ トラスト戦略とアーキテクチャに貢献します。

**適用対象:**

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）

EndPoint 向け Microsoft Defender は、エンタープライズネットワークによる高度な脅威の防止、検出、調査、および応答を支援するために設計されたエンタープライズエンドポイントセキュリティプラットフォームです。

[ゼロ トラスト](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-overview)は、次のセキュリティ原則のセットを設計および実装するためのセキュリティ戦略です。

| 明確に確認する | 最小限の特権アクセスを使用する | 侵害を想定する |
| --- | --- | --- |
| 使用可能なすべてのデータ ポイントに基づいて、常に認証と承認を行います。 | Just-In-Time と Just-Enough-Access (JIT/JEA)、リスクベースのアダプティブ ポリシー、およびデータ保護を使用して、ユーザー アクセスを制限します。 | 影響範囲とセグメント アクセスを最小限に抑えます。 エンドツーエンドの暗号化を確認し、分析を使用して可視性を高め、脅威検出を推進し、防御を強化します。 |

Defender for Endpoint は、**侵害を想定**する原則の主要なコンポーネントであり、Microsoft Defender XDRを使用した拡張検出と応答 (XDR) デプロイの重要な要素です。

Defender for Endpoint では、Windows 10 と 11 と Microsoft の堅牢なクラウド サービスに組み込まれている次のテクノロジの組み合わせを使用します。

- **エンドポイント動作センサー:**Windows 10と 11 に埋め込まれたセンサーは、オペレーティング システムから動作信号を収集して処理し、このセンサー データをMicrosoft Defender for Endpointのプライベートで分離されたクラウド インスタンスに送信します。
- **クラウド セキュリティ分析:** Defender for Endpoint は、行動シグナルを分析情報、検出、および高度な脅威に対する推奨応答に変換します。 Defender for Endpoint では、Windows エコシステムと Microsoft 365 などのエンタープライズ クラウド製品全体で、ビッグ データ、デバイス学習、および一意の Microsoft 光学を使用します。
- **脅威インテリジェンス:** Microsoft ハンター、セキュリティ チーム、パートナーによって生成されたデータを使用すると、脅威インテリジェンスを使用すると、Defender for Endpoint は攻撃者のツール、手法、手順を特定し、収集されたセンサー データで観察されるアラートを生成できます。

エンドポイントやその他のMicrosoftセキュリティ ソリューションのDefenderは、侵害前と侵害後の統合されたエンタープライズ防御スイートを形成Microsoft Defender。 エンドポイント、ID、電子メール、アプリケーション間のこのネイティブ統合により、高度な攻撃を検出、防止、調査し、自動的に対応できます。

### ゼロ トラストの脅威保護

Defender for Endpoint では、次の脅威保護が提供されます。

- コア Defender 脆弱性の管理。エンドポイントの脆弱性と構成ミスの検出、評価、優先順位付け、修復に最新のリスクベースのアプローチを使用します。
- 攻撃面の縮小は、スタック内の防御の最初の行を提供します。 構成が正しく設定されていることを確認して悪用に対する修復テクニックを適用することにより、機能は攻撃と悪用に対抗します。
- 次世代保護は、あらゆる種類の新たな脅威をキャッチするように設計されています。
- エンドポイントの検出と応答は、最初の 2 つのセキュリティの柱を超えた可能性がある高度な脅威を検出、調査、対応します。 高度な捜索 ではクエリベースの脅威捜索ツールが提供され、これにより侵入を予防的に発見し、カスタム検出を作成することができます。
- 自動調査と修復は、大規模なアラートの量を数分で減らすのに役立ちます。
- Microsoft セキュア スコア for Devices は、エンタープライズ ネットワークのセキュリティ状態を動的に評価し、保護されていないシステムを特定し、organizationの全体的なセキュリティを向上させるために推奨されるアクションを実行するのに役立ちます。
- Microsoft 脅威エキスパートは、プロアクティブなハンティング、優先順位付け、追加のコンテキストと分析情報を提供し、セキュリティ 運用センター (SOC) が脅威を迅速かつ正確に特定して対応できるようにする支援を提供します。
<!-- /MSL-PAGE -->
