# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 7)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 48

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-linux"} -->
## Linux 用 Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux
- Summary: 次世代のウイルス対策、EDR、脆弱性管理を使用して、Linux上のMicrosoft Defender for Endpointがサーバーを保護する方法について説明します。

LinuxのMicrosoft Defender for Endpointは、オンプレミス、クラウド、およびハイブリッド環境Linuxサーバー ワークロードを保護します。 これにより、Microsoft Defender ポータルを通じて、高度な脅威を防止、検出、調査、対応し、統合された可視性を実現できます。

Defender は、カーネル モジュールを使用しない軽量 [の eBPF ベースの](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-ebpf) センサー アーキテクチャを使用し、リソースに制約のあるシステムでのオーバーヘッドを最小限に抑え、ワークロードの中断をゼロにする保護を提供します。

Linux脅威が従来のマルウェアを超えてファイルレス攻撃やメモリ内攻撃に発展するにつれて、Defender は[次世代のウイルス対策保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)、AI 主導の[エンドポイント検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) (EDR)、行動分析、Microsoft 脅威インテリジェンスを組み合わせて、攻撃者の手法を検出して中断します。 これらの手法には、ランサムウェア、メモリインジェクション、横移動、高度な永続化の脅威が含まれます。

広範なLinux配布サポートとMicrosoft Defenderエコシステムとの深い統合により、セキュリティ運用を標準化し、エンドツーエンドの可視性を確保し、統合プラットフォームを通じて脅威への対応を促進できます。

### Linux サーバー環境のセキュリティ機能

次の表では、LinuxでMicrosoft Defender for Endpointによって提供される主要なセキュリティ機能について説明します。

| 能力 | 説明 |
| --- | --- |
| **次世代の保護** | 実行パターンを分析し、悪意のあるアクティビティをブロックすることで、マルウェアや新たな脅威に対するリアルタイムの防止を提供します。 |
| **エンドポイントの検出と対応（EDR）** | エンドポイント アクティビティを詳細に把握し、高度な攻撃に対する迅速な調査と対応を可能にします。 |
| **[脆弱性管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)** | セキュリティギャップを特定し、修復アクションを優先して、リスクにさらされるリスクを継続的に軽減します。 |
| **管理と運用の効率化** | 大規模なLinux環境での Defender のオンボード、構成、監視、管理を簡素化します。 |
| **シームレスな統合と拡張性** | セキュリティ ツール、API、および広範な Defender プラットフォームとのシームレスな接続により、可視性と応答を拡張します。 |

#### 次世代の保護

Linuxエンドポイントをマルウェアや高度な脅威から保護するには、リアルタイム、動作ベース、クラウドベースの保護機能を使用します。

| 能力 | 説明 |
| --- | --- |
| **リアルタイム保護** | 動作ベース、クラウド配信、機械学習の手法を使用したウイルス対策とマルウェア対策の保護。 |
| **行動モニタリング** | プロセスの動作をリアルタイムで監視し、実行パターンと意図に基づいて悪意のあるアクティビティを検出およびブロックします。 |
| **パッシブモード** | 完全な EDR 可視性を維持しながら、自動修復を行わずにパッシブ状態でウイルス対策保護を提供します。 他のサード パーティ製ウイルス対策ソリューションとの共存を許可します。 |
| **クラウドによる保護** | 機械学習と脅威インテリジェンスを使用して、新たな脅威をすばやく検出します。 |
| **[スケジュールスキャンおよびオンデマンドスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-anti-virus-scans-linux)** | 運用要件に基づいて、エンドポイントで迅速、完全、またはカスタム スキャンを柔軟に実行できます。 |

#### エンドポイントでの検出と応答 (EDR)

AI 主導の分析、行動検出、Microsoft 脅威インテリジェンスを利用した高度な攻撃を検出、調査、対応します。

| 機能 | 説明 |
| --- | --- |
| **行動ベースの検出** | AI 主導の行動分析を使用して高度な脅威を検出します。 |
| **MITRE ATT&CKに整合した検出** | 調査を改善するために、検出を攻撃者の手法にマップします。 |
| **アラート相関** | 関連するアラートをインシデントにグループ化して、効率的な調査を行います。 |
| **デバイスタイムライン** | エンドポイントでのアクティビティの詳細ビューを提供します。 |
| **[高度な検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)** | クエリベースの分析を使用して、プロアクティブな脅威ハンティングを有効にします。 |
| **[ライブレスポンス](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)** | ファイルの削除、プロセスの終了、証拠の収集などのリモート調査、スクリプトの実行、修復を許可します。 |
| **ファイルインジケーターを使用してファイルをブロックする** | カスタム インジケーターを使用してエンドポイント上のファイルをブロックまたは許可し、既知の悪意のあるファイルの実行を防ぎます。 |
| **[デバイス隔離](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)** | 侵害されたデバイスのラテラルムーブメントを封じ込めるのに役立ちます。 |
| **調査パッケージの収集** | フォレンジック データを収集して、より詳細な分析を行います。 |
| **リモートスキャン** | ウイルス対策スキャンを開始して、脅威を特定して修復します。 |

#### 脆弱性管理

脆弱性、構成の誤り、セキュリティ態勢を継続的に評価し、リスクにさらされるリスクを減らし、修復の優先順位を付けます。

| 能力 | 説明 |
| --- | --- |
| **脆弱性評価** | デバイス上のソフトウェアの脆弱性と構成の誤りを識別します。 |
| **[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)** | エンドポイント リスクを軽減するための実用的なガイダンスを提供します。 |
| **[修復の追跡](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)** | 修復アクティビティと露出の削減を追跡します。 |
| **Secure Scoreとの統合** | セキュリティ体制を評価し、全体的なセキュリティを向上させるためのアクションを提供します。 |

### 管理と運用の合理化

LinuxのMicrosoft Defender for Endpointは、Linux サーバー環境の他のセキュリティ ツールとのデプロイ、構成、監視、統合を簡素化するように設計された Defender ポータルを介して、柔軟なオンボードと一元化された管理機能を提供します。

#### 大規模なデプロイ

LinuxのMicrosoft Defender for Endpointでは、複数のデプロイ方法がサポートされているため、大規模で多様な環境で効率的なオンボードと管理が可能になります。

| 能力 | 説明 |
| --- | --- |
| **スクリプトベースの展開** | Defender ポータルの Defender 展開ツールを使用して、1 つのスクリプトを使用してインストールとオンボードを簡略化します。 |
| **Defender for Cloud の展開** | クラウドとハイブリッドのデプロイを合理化するために、Defender for Cloud を使用してLinux サーバーを自動的にオンボードおよび管理します。 |
| **サードパーティ管理ツール** | 自動で大規模なデプロイには、Ansible、Chef、Puppet などのツールを使用します。 |
| **ゴールデン イメージのデプロイ** | 一貫性のある繰り返し可能なデプロイのために、基本イメージで Defender を事前に構成します。 |
| **手動デプロイ** | テストまたは限定的なシナリオに対して CLI を使用して手動で Defender をインストールします。 |

Defender は、x64 アーキテクチャと ARM64 アーキテクチャの両方でエンタープライズ レベルのLinuxディストリビューションをサポートし、異種環境で一貫性のある保護を実現します。 サポート マトリックスと展開のガイダンスについては、「[Linuxでの Defender for Endpoint の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)」を参照してください。

#### 大規模な管理

Defender ポータルを使用した一元化された管理機能により、組織は運用オーバーヘッドを削減しながら、Linuxサーバー環境を一貫して構成、保守、監視できます。

| 能力 | 説明 |
| --- | --- |
| **[セキュリティ設定の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)** | [Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences) または [Intune](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management) ポータルを介してウイルス対策設定を一元的に管理し、除外を含むLinux環境で一貫した構成[を適用します](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)。 |
| **ソフトウェアアップデート** | **[プラットフォームアップデート](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-updates)** - 月次アップデートではセキュリティ強化や新機能が提供されます。 各リリースは 9 か月後に期限切れになります。最新の 3 つのバージョン内に留まることをお勧めします。 **自動セキュリティインテリジェンス更新** - 最新の脅威インテリジェンスおよびセキュリティ定義で保護を最新の状態に保ちます。 **オフラインのセキュリティインテリジェンス更新** - インターネット接続のない環境でのセキュリティインテリジェンスの更新をサポートします。 |
| **デバイスの健康状態監視** | ポータルと API を使用して、ウイルス対策態勢、スキャン結果、プラットフォーム、エンジン、インテリジェンスのバージョンを可視化します。 |

### シームレスな統合と拡張性

Microsoft Defenderは、オンボードされているすべてのプラットフォームに適用されるクラウド レベルの機能を通じて、既存のセキュリティ ツールとワークフローと統合されます。 これにより、[API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)、[Power BI](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)、SIEM/SOAR ソリューションを介した統合が可能になり、監視と自動応答を一元化しながら、Microsoft Defender XDRとサードパーティのエコシステムに拡張して、統合された可視性と調整されたセキュリティ運用を実現できます。

| 能力 | 説明 |
| --- | --- |
| **[管理および自動化API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis)** | ワークフローを自動化し、Defender for Endpoint を既存のプロセスに統合します。 |
| **[パートナー連携](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-integration)** | Microsoft および Microsoft 以外のセキュリティ ソリューションと統合します。 |

### 最新リリースの新機能

エンドポイント セキュリティの新機能については、「[Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」の最新の更新プログラムを参照してください。

Microsoftには、月次リリースのセキュリティ修正プログラムが含まれています。 しかし、リリースノートには必ずしもこれらの修正が別個のセキュリティパッチセクションとして記載されているわけではありません。 詳細については、「[Microsoft Defender for Endpoint on Linux の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux-releases)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-mac"} -->
## macOS 用 Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac
- Summary: macOS上のMicrosoft Defender for Endpointの機能について学び、管理型または手動設定型のMacデバイス向けの展開方法を選択してください。

macOS版のMicrosoft Defender for Endpointは、組織がMacデバイス上の脅威を防止、検出、調査、対応するのに役立ちます。 Appleのシステム拡張アーキテクチャを採用し、Microsoft Defenderポータルと統合して集中型セキュリティ運用を行っています。 デバイスを設置・オンボードする前に、機能、要件、展開方法を確認しましょう。

macOS版Defender for Endpointには、以下のコアセキュリティ機能が含まれています:

- **次世代保護**:クラウドベースの機械学習、行動監視、ヒューリスティックを用いてマルウェアや新興脅威に対するリアルタイムの予防を提供します。
    - **リアルタイム保護**: [次世代のウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)、ローカルおよびクラウドベースの機械学習、行動監視、ヒューリスティックを活用します。
    - **クラウド提供型保護**:インフォスティーラーやサプライチェーン攻撃を含む新たな脅威を検出・ブロックします。
    - **[セキュリティ設定の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)**:ウイルス対策、クラウド保護、スキャンオプションの設定、 [望ましくないアプリケーションの検出とブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-pua)、IPアドレスやURLのカスタム [侵害指標](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain) の定義。
    - **[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos) と [ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)**:悪意のあるサイトや望ましくないサイトへの接続を制御することで、Macデバイスをウェブベースの脅威から守る手助けをします。
    - **[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)**: セキュリティ設定を不正な変更から保護します。
    - **[デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview)**:USBストレージ、Bluetooth、その他の周辺機器を含むリムーバブルメディアへのアクセスを監視・制限します。 [Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#deploy-the-policy-by-using-microsoft-intune)や[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-configure#deploy-the-policy-by-using-jamf-pro)を通じて細かいポリシーを展開しましょう。
- **エンドポイント検出・応答(EDR):**高度な攻撃を調査・対応するためのエンドポイント活動の可視化を提供します。
    - **AI駆動の検知**:AIと高度な分析を用いて、ほぼリアルタイムで [脅威を検出・対応](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) します。
    - **集中管理**:https://security.microsoft.comのMicrosoft Defenderポータルを使って検出情報を確認し、デバイスを管理できます。
    - **[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)**:生のイベントデータをクエリし、Macデバイス上で積極的に脅威を探す。
    - **[対応行動](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)**:ウイルス対策を実行し、デバイスを隔離し、調査パッケージを収集し、分析用のファイルを収集します。
    - **[ライブレスポンス](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)**:macOSデバイスでの調査と対応にはリモートシェル接続を使用します。
- **状況管理**:リスクベースの脆弱性管理、是正、追跡を提供します。
    - **[脆弱性管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)**:Macデバイスの脆弱性を優先順位付け、修復、追跡します。
    - **[曝露スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)**:管理型Macデバイスのリスク露出を組織の確認できます。
    - **[セキュリティ提言](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)**:エンドポイントリスクを軽減するための推奨された行動を見直す。
    - **[修復](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)**追跡:修復活動と曝露削減の追跡。
    - **[ソフトウェアインベントリ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory)**:管理されたMacデバイスにインストールされたソフトウェアを閲覧できます。
- **管理と運用の効率化**:MDMツールおよびMicrosoft Defenderポータルを通じた展開、設定、管理をサポートします。
    - **MDM統合**:[Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)、[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)、[または他のMDMソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)を使ってDefender for Endpointを展開・管理しましょう。
    - **[セキュリティ設定の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)**:セキュリティ設定を中央で設定してください。 [セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)は、完全なIntune登録なしでMicrosoft Defenderポータルからサポートされるセキュリティポリシーを管理することも可能です。
    - **[ソフトウェアアップデート](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-updates)**:Microsoft AutoUpdate(MAU)を使ってDefender for Endpointを最新に保ちましょう。
    - **[管理API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis)**:APIを使ってデバイス管理、脆弱性管理、脅威インテリジェンスを他のシステムと統合します。
- **統合性と拡張性**:Defender for EndpointをAPI、セキュリティ情報およびイベント管理(SIEM)ソリューション、その他のMicrosoft Defender製品と接続します。
    - **[システム拡張:](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)**対応するIntelおよびAppleシリコンプロセッサでAppleのシステム拡張アーキテクチャを使用。
    - **[API統合](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)**:Defender for Endpointのデータやアクションを他のシステムと統合します。
    - **SIEMコネクタ**ー:セキュリティデータをSIEMソリューションに接続し、集中監視と自動応答を実現します。
    - **[Power BIサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)**:Defender for Endpointデータおよびロールベースアクセス制御(RBAC)を用いたPower BIレポートを作成できます。

### 最新リリースの新機能

一般的なアップデートについては、「[Microsoft Defender for Endpointの新しさ](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」をご覧ください。 macOSの製品ビルドや変更については、「Mac版の[Microsoft Defender for Endpointの新要素](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos-releases)」をご覧ください。

製品のフィードバックを送信するには、MacデバイスでMicrosoft Defenderを開き、「**ヘルプ**&gt;**フィードバックを送信**」を選択してください。 プレビュー機能を評価するには、かつて `InsiderFast`と呼ばれていたベータアップデートチャネルを使用するように設定してください。

### macOS に Defender for Endpoint をデプロイする

組織がMacデバイスを管理している方法に基づいて展開方法を選択してください。 各方法はMicrosoft Defenderアプリをインストールし、必要なmacOS権限と設定を提供し、デバイスをオンボーディングし、Defender for Endpointサービスへの接続性を確認します。

始める前に、macOS[版のDefender for Endpointの前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)(ライセンス、対応OS、権限、ネットワーク接続性など)をよく確認してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

| デプロイ方法 | このメソッドは、次の場合に使用します。 | Considerations |
| --- | --- | --- |
| [Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune) | あなたの組織はIntuneでMacデバイスを管理しています。 | IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、別途購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。 |
| [ジャムフプロ](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf) | 御社はJamf ProでAppleデバイスを管理しています。 | Jamf Proは独立したサードパーティ製品で、独自のサブスクリプションが必要です。 Jamfのデプロイメントでは、グループ、プロファイルやポリシー、パッケージ、デバイス登録ごとに別々の記事が使われています。 |
| [別のモバイルデバイス管理ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm) | 御社はIntuneやJamf Pro以外のMDMソリューションを使用しています。 | MDMソリューションはパッケージ展開およびデバイスレベルのApple構成プロファイルをサポートしなければなりません。 Microsoftのサポートはサードパーティ製品の挙動をカバーしていません。 |
| [手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually) | MDMを使わずに、個別の評価またはテストデバイスにDefender for Endpointをインストールする必要があります。 | ローカル管理者がアプリをインストールし、デバイス上で必要なmacOS権限を承認しなければなりません。 中央管理型の本番環境展開にはMDMソリューションを活用しましょう。 |

具体的な手順は選択された展開方法によって異なりますが、すべての展開には以下の段階があります:

1. ネットワークを準備し、デバイスが [システム要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements)を満たしているか確認してください。
2. 必要なシステム拡張やmacOS権限を承認または事前承認してください。
3. Microsoft Defenderアプリケーションパッケージをインストールしてください。
4. オンボーディングパッケージを適用して、デバイスを組織に関連付けてください。
5. オンボーディング、接続性、ウイルス対策、エンドポイント検出・対応(EDR)の検証を行います。

#### デプロイメントを確認する

インストールおよびオンボーディング後、デバイスが組織識別子を報告し、Defender for Endpointサービスに接続できるか確認してください:

- 組織識別子を確認してください:

    ```bash
    mdatp health --field org_id
    ```
- サービス接続をテストする:

    ```bash
    mdatp connectivity test
    ```

アン[チウイルス検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/validate-antimalware)と[EDR検出テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection)を実行し、デバイスがMicrosoft Defenderポータルに検出やアラートを報告しているか確認してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-mac-prerequisites"} -->
## macOS でのMicrosoft Defender for Endpointの前提条件 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites
- Summary: macOS上のMicrosoft Defender for Endpointのライセンス、対応macOSバージョン、権限、管理、ネットワーク要件を確認してください。

[macOSでMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)を展開する前に、これらの要件を必ず確認してください。 セキュリティおよびIT管理者は、この記事を使って対応macOSデバイス、必要な権限、デバイス管理、ライセンス、ネットワーク接続の準備が可能です。

>
> 重要
>
> 複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。
>
> 既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 製品および管理者要件

- Defender for Endpointのサブスクリプションです。
- https://security.microsoft.comのMicrosoft Defenderポータルへのアクセス。
- システム要件を満たす対応MacOSデバイス。
- Defender for Endpointサービスへのネットワーク接続。
- マネージド展開の場合、モバイルデバイス管理(MDM)ソリューションへのアクセスとアプリおよびデバイス設定プロファイルの展開権限が必要です。
- 手動で展開する場合は、macOSデバイスにローカル管理者権限を割り当てます。

### システム要件

Defender for Endpointは、最新の3つの主要なmacOSリリースをサポートしています:

- 27(ゴールデンゲート)。
- 26(タホ)。
- 15(セコイア)。

注:

macOS のベータ版はサポートされていません。 新しい主要なmacOSリリースは、Appleがリリースを一般公開した初日からサポートされます。

macOSデバイスは以下のハードウェア要件を満たす必要があります:

- **プロセッサー:**Intel 64ビット(x64)またはAppleシリコン(ARM64)。
- **ディスク容量**:1GB。

重要

[システム完全性保護](https://support.apple.com/HT204899)(SIP)を有効にしておきましょう。 SIPはデフォルトで有効化されており、macOSへの低レベルの変更を防ぐのに役立ちます。

### システム拡張機能とmacOS権限

Defender for Endpointは以下のシステム拡張を使用しています:

| 拡張機能 | バンドル識別子 | 機能 |
| --- | --- | --- |
| エンドポイントセキュリティ拡張 | `com.microsoft.wdav.epsext` | ファイル、プロセス、システムイベントをリアルタイムで監視し、保護します。 |
| ネットワーク拡張機能 | `com.microsoft.wdav.netext` | ネットワークトラフィックの検査、ネットワーク保護、ウェブコンテンツフィルタリング、カスタムインジケーターを行います。 |

macOS 11(Big Sur)以降では、システム拡張は実行前に承認が必要です。 マネージド展開では、デバイスレベルのMDM設定プロファイルを使って拡張機能や必要な権限を事前承認してください。 手動展開の場合は、macOSでローカル管理者がリクエストを承認します。

システム拡張承認に加え、Defender for Endpointの展開には以下のプロファイルやローカル承認が含まれています:

- ネットワークコンテンツフィルタリング。
- フルディスクアクセス。
- 該当するmacOSバージョンのバックグラウンドサービス。
- 通知。

Microsoft Purviewの機能は、以下のような権限を必要とする場合があります:

- アクセシビリティ。
- Bluetoothベースのデバイスコントロールポリシーを使用した場合のBluetoothアクセス。

トラブルシューティングについては、「 [システム拡張機能の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-support-sys-ext)」を参照してください。

### 展開方法の要件

[macOSのDeploy Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac#deploy-defender-for-endpoint-on-macos)でメソッドを選択します。 具体的な要件は、MDMを使うかDefender for Endpointを手動でインストールするかによって異なります。

#### マネージド展開要件

マネージド展開の場合、MDMソリューションは以下の機能をサポートする必要があります:

- Endpointのインストールパッケージ`.pkg`再パッケージ化せずに署名済みDefenderをデプロイしてください。
- 管理されたmacOSデバイスにデバイスレベルのApple設定プロファイルを展開します。
- デバイスを組織に関連付けるオンボーディングプロファイルを展開してください。
- アプリとプロファイルを必要なデバイスグループに割り当ててください。

管理者が設定したスクリプトやコマンドの実行をサポートし、ステータスの収集やメンテナンス・削除作業の自動化に推奨されます。

マネージド展開には[Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune)、[Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)、[または他のMDMソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm)を使用してください。 [セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)はオンボーディングデバイスのサポートセキュリティ設定を管理できますが、Defender for Endpointアプリをインストールしたり、初期のオンボーディングプロセスを置き換えたりするものではありません。

#### 手動デプロイの要件

手動展開では、アプリのインストール、オンボーディング設定プロファイルのインストール、macOSのシステム拡張や権限の承認にローカル管理者権限が必要です。 個別の評価やテスト機器には [手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually) を用いてください。 MDMを使って、中央管理の本番環境デバイスに設定を適用・維持しましょう。

### ライセンスの要件

利用可能な機能は、Defender for Endpointのサブスクリプションによって異なります。 この記事は記事メタデータに記載されている購読者に適用されます。 現在の製品権利およびデバイス制限については、[Microsoft Defenderのライセンスガイダンス](https://www.microsoft.com/licensing/guidance/microsoft-defender)をご覧ください。

注:

ユーザーサブスクリプションライセンスを使えば、組織はライセンスユーザーに割り当てられた最大5台のクライアントまたはモバイルデバイスを保護できます。 サーバーオペレーティングシステムはサーバーベースのライセンスが必要です。

Microsoft 365 E3でDefender for Endpoint Plan 1の利用可能性を導入した発表については、「[Microsoft Defender for Endpoint Plan 1の提供](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/microsoft-defender-for-endpoint-plan-1-now-included-in-m365-e3/ba-p/3060639)可能性」をご覧ください。 購入や展開の判断をする前に、最新のライセンスガイダンスを確認してください。

### ネットワーク接続

macOSデバイスはDefender for Endpointクラウドサービスに接続する必要があります。 オンボーディング前に、[Defender for Endpointの接続性のためにネットワーク環境を設定し](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)てください。 接続性を効率化するために、 `*.endpoint.security.microsoft.com`、対応するURLリスト内のサービス依存関係、およびSSL/TLS検査の除外を許可してください。

macOSでの効率的な接続性には、エンドポイントバージョン`101.23102.*`(2023年11月)以降のDefenderが必要です。

macOS版Defender for Endpointは以下のプロキシ構成をサポートしています:

- プロキシ自動設定(PAC)。
- ウェブプロキシ自動発見プロトコル(WPAD)。
- 手動の静的プロキシ設定。

Defender for EndpointサービスのURLへの接続は、オペレーティングシステムまたはDefenderサービスから発信されます。 プロキシを設定して、認証なしでこれらの接続を許可してください。

警告

認証済みのプロキシはサポートされていません。 SSL/TLSの検査や傍受プロキシもサポートされていません。 プロキシまたはネットワークセキュリティ製品を設定し、Defender for Endpointのトラフィックを検査なしで必要なサービスURLに直接渡すようにしてください。

#### 展開前のネットワーク接続テスト

オンボーディング前に、[Defender for Endpoint Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を実行し、デバイスの前提条件とネットワーク接続性を評価してください。 アナライザーは、オンボーディング前後に対応可能なmacOSデバイス上で動作可能です。

補足として、`https://x.cp.wd.microsoft.com/api/report` と `https://cdn.x.cp.wd.microsoft.com/ping` をブラウザで開いてください。 これらのエンドポイントは、標準接続やストリームライン接続に必要な完全なリストを表していません。

Terminalで同じ2つのエンドポイントをテストするには、以下のコマンドを実行します:

```bash
curl -w ' %{url_effective}\n' 'https://x.cp.wd.microsoft.com/api/report' 'https://cdn.x.cp.wd.microsoft.com/ping'
```

コマンドは以下の結果を返すはずです:

```console
OK https://x.cp.wd.microsoft.com/api/report
OK https://cdn.x.cp.wd.microsoft.com/ping
```

#### 設置後の接続テスト

Defender for Endpointをインストールした後、ターミナルで以下のコマンドを実行し、すべての設定済みサービス接続をテストしてください:

```bash
mdatp connectivity test
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode"} -->
## 共有モバイル デバイス向け Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode
- Summary: 共有 Android および iOS デバイスに対する Microsoft Defender for Endpoint のサポートについて説明します。前提条件、サポートされるシナリオ、最小バージョン、プラットフォーム固有の展開ガイダンスへのリンクについて紹介します。

*`In Preview`*

この記事では、Android および iOS/iPadOS における共有デバイス モード (SDM) での Microsoft Defender for Endpoint のサポートについて、前提条件、サポートされるシナリオ、プラットフォーム固有の展開ガイダンスへの参照と併せて説明します。

共有モバイル デバイスは、小売、医療、物流、製造業の現場スタッフによって広く利用されています。 これらの組織所有デバイスは、支払い、患者受付、在庫管理、運用ワークフローなど、業務遂行に不可欠なタスクのために、複数の担当者がシフトをまたいで使用できます。 Microsoft Defender for Endpoint は、デバイスが Microsoft Entra の共有デバイス モードに設定され、Microsoft Intune に登録されている場合に、共有デバイスのシナリオをサポートします。 この記事では、前提条件、サポートされている構成、展開リソース、アプリの使用感、および Microsoft Defender ポータルで共有デバイスを確認する手順について説明します。

### 始める前の準備

Microsoft Defender for Endpoint を展開する前に、次の前提条件を満たしてください。

- Microsoft Entra 共有デバイスモード用にデバイスを登録または構成します。
- Microsoft Intune を使用してデバイスを登録および管理します。
- 共有デバイスグループに Microsoft Authenticator、Microsoft Defender、および必要な Microsoft 365 アプリを割り当てます。

アイデンティティ体験の詳細については、「[共有デバイスモードの概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-shared-devices)」を参照してください。

### 最小バージョン

Android の共有デバイスには、以下の最小バージョンを使用してください。

| Platform | コンポーネント | 最小バージョン |
| --- | --- | --- |
| Android | Microsoft Defender for Endpoint アプリ | 1.0.9428.0102 |
| Android | OS | Android 11 |
| Android | Microsoft Authenticator | 6.2609.6214 |
| Android | Microsoft Intune アプリ | 2026.10.01 |
| Android | Intune 会社ポータル | 5.0.7136.0 |
| iOS | Microsoft Defender for Endpoint アプリ | 1.1.82260102 |
| iOS | OS | iOS 17.0 |
| iOS | Microsoft Authenticator | 6.8.57 |

### サポートされているシナリオとサポートされていないシナリオ

#### Supported

| Platform | Scenario |
| --- | --- |
| Android | Microsoft Entra 共有デバイスモード、Intune 登録済み |
| iOS | Microsoft Entra 共有デバイスモード、Intune 登録済み |

#### サポートされていません

| Platform | Scenario |
| --- | --- |
| Android | 単一用途専用デバイス (キオスク) |
| iOS | Microsoft Entra 共有デバイスモード、Intune 登録:「User Affinity なし」および「ユーザー アフィニティあり」 |
| iOS | Apple Shared iPad: Apple フェデレーション対応のマルチユーザー |

### 共有デバイス上で Defender をセットアップおよび展開する

Microsoft Defender for Endpoint を展開する前に、デバイスを Microsoft Entra 共有デバイス用に設定してください

モードを選び、Microsoft Intuneに登録します。

詳細な展開および構成手順については、適切なプラットフォームガイドを使用してください:

- [Android の共有デバイスに Microsoft Defender for Endpoint を展開する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-android)
- [iOS/iPadOS共有デバイスにMicrosoft Defender for Endpointを展開する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-ios)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-android"} -->
## 共有デバイスモードでの Android 版 Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-android
- Summary: 共有デバイスモードで Android デバイスに Microsoft Defender for Endpoint を展開および構成する方法を学びます。

*`In Preview`*

この記事では、共有デバイスモード(SDM)に設定されたAndroidデバイスでMicrosoft Defender for Endpointを展開および構成する方法について説明します。

### 始める前の準備

- Intune テナントが Microsoft Defender for Endpoint に接続されていること、および必要な Intune および Defender ライセンスが利用可能であることを確認してください。
- Android デバイス専用のパイロットデバイスグループを作成し、初期割り当てをそれらのグループに限定します。

### 1. 共有デバイスモードを設定する

[Android Enterprise 専用デバイスの Intune 登録を設定する](https://learn.microsoft.com/ja-jp/intune/device-enrollment/android/setup-dedicated)に従ってください。 企業所有の専用デバイス登録プロファイルを作成し、Microsoft Entra 共有デバイスモード用に Microsoft Authenticator を自動的に構成するオプションを選択します。 プロファイルを Android パイロットデバイスグループに割り当て、その後プロファイルトークンまたは QR コードを使用してデバイスを工場出荷時設定にリセットして登録します。

#### Defender の前提条件を確認する

- **Android OSと登録:** デバイスがサポートされているAndroidバージョンを実行し、サポートされているAndroid Enterpriseの登録モードを使用していることを確認してください。 現在の最低 OS および登録要件については、「[Android 上の Microsoft Defender for Endpoint の展開および構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/deploy-android)」を参照してください。
- **Intune–Defender 接続:** Microsoft Intune 管理センターで、Microsoft Defender for Endpoint 接続の状態が有効になっていることを確認します。 「[Microsoft Defender for Endpoint を Intune で構成し、デバイスをオンボードする](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」に従ってください。
- **マネージド Google Play:**Intune がマネージド Google Play に接続されていること、そして Microsoft Defender が承認され、Intune に同期されていることを確認します。 「 [Android Enterprise デバイスにマネージド Google Play アプリを追加する](https://learn.microsoft.com/ja-jp/intune/app-management/deployment/add-managed-google-play)」に従ってください。

### 2. Defenderの展開と設定

現在の Microsoft Intune の展開、アプリの構成、権限設定、オンボーディングのガイダンスについては、「[Android 版 Microsoft Defender for Endpoint の展開および構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/deploy-android)」を参照してください。 Defender アプリケーションおよび関連する構成割り当てには、同じ Android パイロットデバイスグループを使用してください。

- ユーザー認証情報の入力を求められない状態で Defender アプリを起動し、オンボーディングを開始します。
- Defender アプリのホーム画面にアクセスするためのオンボーディング手順の一環として、該当する権限を付与します。
- デバイスのDefenderアプリで、ログインしたデバイスの詳細が`Shared_<8-digit Entra GUID>`として表示されていることを確認してください。
- Microsoft Defender ポータルで、デバイスがインベントリに表示されていること、そしてその ID が Microsoft Entra デバイス ID および Intune デバイスレコードと一致していることを確認します。 デバイス名は `Shared_<8-digit Entra GUID>_Android`として表示されます。
- SDM 対応アプリ(例:Teams)にサインインしてサインアウトし、その後 Defender がアクティブであり、Frontline ユーザーセッションに紐づいていないことを確認します。
- オンボーディングが完了しない場合は、アプリのインストール、アプリの構成、権限、ネットワーク接続、Intune割り当ての状態を確認し、その後 Defender 診断ログを収集してください。

### 3. サイレント通知モードの設定(オプション)

- Android 版 Microsoft Defender 用の [Intune マネージドデバイスアプリ構成ポリシー](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-android#use-the-configuration-designer)を作成し、Android パイロットデバイスグループを対象にします。
- 構成デザイナーを使用して以下を追加します:

| 構成キー | 値タイプ | 設定値 | Description |
| --- | --- | --- | --- |
| **[プレビュー]サイレントランニングモード** | Integer | 1 | 1 - 有効、0 - 無効化(デフォルト);この設定は、共有デバイスモードでサイレント実行モードを有効または無効にするためにIT管理者によって管理されます。 |

- デバイスを引き渡す前に、Microsoft Defender が必須アプリとしてインストールされていること、およびアプリ構成ポリシーが正常に適用されていることを確認してください。

#### サイレント通知モードの仕組み

- サイレント実行モードを1に設定すると、Defenderは共有デバイスモードを検出すると(「デバイス保護が有効です」を除く)デバイス内のアプリ通知を抑制します。
- 0に設定するか、設定を省略しても、Defenderアプリによる通常の通知配信が維持されます。

### 4. Android共有デバイスにおけるDefenderの機能

本ガイドに登録されている企業所有のAndroidデバイスは、ライセンス、登録モード、権限、および機能固有の設定に応じて、以下のMicrosoft Defender for Endpoint機能を利用できます。 以下のすべての機能構成については、Intune ポータル上で管理対象デバイスのアプリ構成ポリシーを引き続き使用してください -

| Capability | 提供される内容 | 有効化と設定 |
| --- | --- | --- |
| **ウェブ保護** | フィッシング対策を提供し、安全でないウェブサイトをブロックします。 Android のウェブ保護は、ローカル VPN 方式またはアクセシビリティサービス方式のいずれかを使用できます。 カスタム URL をブロックするにはカスタムインジケーターを使用します。 | Intuneを通じて必要なウェブ保護モードと権限を設定します。 「[Android で Microsoft Defender for Endpoint 機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)」を参照してください。 |
| **ネットワーク保護** | 安全でない WiFi ネットワークや証明書からの脅威を検出し、信頼されたネットワークおよび証明書の設定をサポートします。 | ポリシーで無効化されていない限り、デフォルトで有効になっています。 管理対象デバイスのアプリの構成を通じてこれを有効化または構成するには、「 [Android でネットワーク保護を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-network-protection)」を参照してください。 |
| **統合アラート** | 統合された Microsoft Defender ポータル内のデバイスセキュリティアラート。 | オンボーディングと報告が成功した後に利用可能。 デバイスの可視性とポータルへのアクセスを確認します。 [モバイル脅威防御の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd)をご覧ください。 |
| **Microsoft Defender 脆弱性の管理** | オンボーディングされたAndroidデバイスのオペレーティングシステムおよびインストール済みアプリケーションの脆弱性を評価し、その結果をMicrosoft Defenderポータルで報告します。 | Androidアプリの脆弱性評価を有効にし、アプリケーション詳細をポータルに送信できるかどうかを設定します。 「 [アプリの脆弱性評価](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#privacy-controls-overview)」を参照してください。 |
| **マルウェア対策** | 悪意のあるインストール済みアプリケーションやAPKファイルを検出し、サポートされている非APKファイル(ドキュメント、アーカイブ、スクリプトなど)もスキャンできます。 | APK保護はオンボーディング後、必要な権限が付与された後に利用可能です。 非 APK ファイルスキャンは、管理者が Defender マネージドデバイスアプリ構成ポリシーを通じて設定可能であり、該当するファイルアクセス権限が必要です。 「 [Androidで非APKファイルスキャンを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-non-apk-file-scanning)」を参照してください。 |
| **デバイスタグ付け** | Android デバイスに管理者定義のタグを追加し、Microsoft Defender for Endpoint でグループ化、フィルタリング、ターゲット化できるようにします。 | Defenderのマネージドデバイスアプリ構成ポリシーを通じてデバイスタグを設定し、Android共有デバイスグループに割り当てます。 「 [Androidでデバイスタグ付けを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-device-tagging)」を参照してください。 |

Note

共有デバイスモードはループバックVPNのみをサポートしています。 GSAとトンネルVPNはサポートされていません。

### 5. 展開の検証

- 最新の Authenticator、Intune、および Defender アプリバージョンがインストールされています。
- Defender は正常にオンボーディングされ、保護が有効になっています。
- **SDM デバイスの識別子を確認します:**デバイスは Microsoft Defender デバイスインベントリに表示されており、Microsoft Entra デバイス ID および Intune デバイスレコードと関連付けることができます。
- シングルサインオンおよびグローバルサインアウトは、参加している共有デバイス モード アプリケーション間で機能します（ユーザー セッションをまたいで維持される Defender を除く）。
- Defender の保護と報告は、グローバルサインアウトおよびデバイスの再起動後も継続されます。
- **[プレビュー]サイレント実行モード**を1に設定すると、保護と報告が有効な間、Defender 通知は抑制されます。
- SDMのフィードバックや診断は、フロントラインユーザーのメールアドレスを必要とせずに提出できます。

検証に失敗した場合は、再試行前に Defender アプリのバージョン、ライセンス、共有デバイスモードの検出、ネットワーク接続、付与された Android 権限、および Intune 割り当て結果を確認してください。 通知の問題がある場合は、[ **プレビュー] サイレント実行モード** が値 1 の整 **数** として構成されていること、および管理対象デバイスアプリの構成が正常に配信されていることを確認してください。

### 6. 問題を報告する

前提条件およびポリシーの配信を確認した後も問題が解決しない場合は:

1. 再現手順、期待される挙動、実際の挙動、表示されているエラーを記録してください。 問題が発生した時期、タイムゾーン、登録、グローバルサインアウト、デバイスの再起動、Defenderの再起動、またはポリシー変更の後かどうかを含めてください。
2. Defenderのアプリ内フィードバックフローを使って問題を説明し、診断データを含めてください。 SDMフィードバックフローは、フロントラインユーザーのメールアドレスを要求すべきではありません。 また、Microsoft Authenticator 診断ログも送信してください。
3. Defender および Authenticator のフィードバックインシデント ID 参照を保持し、承認済みのサポートチャネルを通じて組織のサポートチームまたは Microsoft サポート窓口に共有してください。 レポートに以下の情報を含めてください:
    - Android OS バージョン、デバイスモデル、および Defender アプリのバージョン。
    - Microsoft EntraデバイスID、利用可能な場合はDefenderデバイスID、およびDefenderインベントリ(`Shared_<8-digit Entra GUID>_Android`)に表示されるSDMデバイス名。
    - 関連するタイムスタンプ、編集済みスクリーンショット、DefenderおよびAuthenticatorアプリの両方の診断ログ。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-ios"} -->
## 共有デバイスモードでの iOS/iPadOS 上の Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mobile-shared-device-mode-ios
- Summary: 共有デバイスモードで iOS/iPadOS デバイス上で Microsoft Defender for Endpoint を展開および構成する方法を学びます。

*`In Preview`*

この記事では、共有デバイスモード(SDM)に設定されたiOS/iPadOSデバイス上でMicrosoft Defender for Endpointを展開および構成する方法について説明します。

### 1. 共有デバイスモードを設定する

「 [共有デバイスモードで自動登録を設定する](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/setup-automated-shared-device-mode)」リンクで、そのリンクにリンクされたApple ADEの前提条件、登録、割り当て、共有デバイスモードの設定など、前提条件ガイドをご参照ください。

#### Defender の前提条件を確認する

- このデバイスは対応しているiOS/iPadOSバージョンを実行しています。 サポートされているiOSの最低バージョンは17.0です。
- 有効な Microsoft Defender for Endpoint および Intune ライセンスに加え、動的デバイスメンバーシップに必要な Microsoft Entra ライセンスも利用可能です。
- Intune–Defender 接続: Microsoft Intune 管理センターで、Microsoft Defender for Endpoint 接続の状態が有効になっていることを確認します。 「[Microsoft Defender for Endpoint を Intune で構成し、デバイスをオンボードする](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」に従ってください。
- このデバイスは、ポリシー配信、認証、および Microsoft Defender サービスとの通信のためのインターネット接続を備えています。

### 2. Microsoft Defender を展開する

Microsoft Defender を Intune に追加するには、「[iOS ストアアプリの追加](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#add-ios-store-app)」に従ってください。 共有デバイス動的グループに最新の App Store バージョンを **必須** として割り当てます。

Defenderとその構成には動的デバイスグループ割り当てを使用します。

デバイスに Defender アプリをインストールしたら、アプリを開き、「サインイン」ボタンをタップしてログインします。 問題が発生した場合は、このページの末尾にある「問題を報告する」セクションの手順に従ってください。

### 3. コントロールフィルターの設定

コントロールフィルターでは、Web Protection はデフォルトで有効になっています。 監視付きデバイスでは、コントロールフィルターの使用を推奨します。

1. [デバイス構成プロファイル (Control Filter)](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#device-configuration-profile-control-filter) を開き、Control Filter プロファイルをデプロイする手順に従ってください。
2. [ **割り当て &gt; 含める**]で、セクション1で確認済みの **共有デバイス動的デバイスグループ** を選択します。
3. デバイスへの配信が正常であることを確認してください。 配信に失敗した場合は、除外項目、割り当てフィルター、および競合するプロファイルを確認してください。

アップロードワークフローについては、「 [Apple デバイス用のカスタム設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-apple)」を参照してください。

### 4. Defenderのサイレント通知モードを設定する(必要に応じて)

**アプリ構成ポリシー**に従って、**管理対象デバイス**向けの iOS/iPadOS ポリシーを作成し、[管理対象アプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#app-configuration-policy)ではなく、対象アプリとして Microsoft Defender を選択してください。

構成デザイナーを使用して以下を追加します:

| 構成キー | 値タイプ | 設定値 | Purpose |
| --- | --- | --- | --- |
| **SilentRunMode** | String | true | SDMデバイス上のDefenderアプリの通知を抑制する |

[**割り当て &gt; 含める**] で、同じ **共有デバイス動的デバイス グループ**を選択します。

#### サイレント通知モードの仕組み

- SilentRunMode を true に設定すると、Defender は共有デバイスモードを検出するとアプリ通知を抑制します。
- false に設定するか、設定を省略した場合も、Defenderアプリによる通常の通知配信が維持されます。

Control Filter ペイロードと SilentRunMode は異なる目的を持っています。 ペイロードはコントロールフィルターを設定します。アプリの構成はDefender通知を制御します。

### 5. 監督型共有デバイスにおける Defender 機能

本ガイドでADEを通じて登録されている企業所有デバイスは監視対象デバイスです。 監督付きデバイス向けに Microsoft Defender がサポートする iOS/iPadOS 機能は、ライセンス取得および各機能ごとに必要な設定を条件として利用可能です。

以下の表には、共有モードデバイスにおける Defender アプリが提供する機能が含まれています:

| Capability | 提供される内容 | 有効化と設定 |
| --- | --- | --- |
| **ウェブ保護** | フィッシング対策を提供し、安全でないウェブサイトをブロックします。 カスタム URL をブロックするにはカスタムインジケーターを使用します。 | Control filter では既定で有効です。 [デバイス構成プロファイル (コントロール フィルター)](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#device-configuration-profile-control-filter) を通じて必要なコントロール フィルターを構成します。 |
| **ネットワーク保護** | 安全でない Wi-Fi ネットワークからの脅威を検出し、信頼されたネットワーク構成をサポートします。 | ポリシーで無効化されていない限り、デフォルトで有効になっています。 管理対象デバイスアプリの構成を通じて有効化または設定するには、「 [ネットワーク保護」](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-network-protection-using-mdm)を参照してください。 共有デバイス動的デバイスグループに設定を割り当てます。 |
| **脱獄検出** | 脱獄したiOS/iPadOSデバイスの定期的な検出。 | Defender により提供されます。公開ガイドでは、検出を有効にするための別個の設定を必須としていません。 動作とガイダンスについては「 [Jailbreak detection](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#jailbreak-detection) 」を参照してください。 |
| **統合アラート** | 統合された Microsoft Defender ポータル内のデバイスセキュリティアラート。 | オンボーディングと報告が成功した後に利用可能。 デバイスの可視性とポータルへのアクセスを確認します。 [モバイル脅威防御の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd)をご覧ください。 |
| **Microsoft Defender 脆弱性の管理(MDVM)** | オンボーディングされた iOS デバイスのオペレーティングシステムおよびインストール済みアプリケーションの脆弱性を評価し、その結果を Microsoft Defender ポータルで報告します。 | iOSアプリの脆弱性評価を有効にし、アプリケーション詳細をポータルに送信できるかどうかを設定します。 [アプリの脆弱性評価を構成する方法](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-vulnerability-assessment-of-apps)を参照してください。 |
| **デバイスタグ付け** | iOS デバイスに管理者定義のタグを追加し、Microsoft Defender for Endpoint でグループ化、フィルタリング、ターゲット化できるようにします。 | Defenderのマネージドデバイスアプリ構成ポリシーを通じてデバイスタグを設定し、iOS共有デバイスグループに割り当てます。 「[iOS でデバイスタグを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-device-tags-on-ios)」を参照してください |
|  |  |  |

Note

共有デバイスモードはループバックVPNのみをサポートしています。 GSAとトンネルVPNはサポートされていません。

### 6. 展開の検証

- Intune は、Defender、Control Filter、および管理対象デバイスのアプリ構成が正常に配信されたと報告しています。
- Defender アプリを開き、サインインが正常であることを確認してください。
- Defender 保護は有効であり、継続的な Frontline ユーザーのサインインを必要としません。
- **SDMデバイス名を確認してください:**デバイスはMicrosoft DefenderデバイスインベントリにShared\_&lt;GUID&gt;\_iOSという名前で表示されます。 すべてのSDMデバイスはこの命名形式を使用し、 &lt;GUID&gt; はデバイス固有の識別子を表します。 検証とサポートのためにこの名前を記録してください。
- SSOおよびグローバルサインアウトは、参加するSDMアプリ間で動作します(ただし、ユーザーセッション間で永続的に保持されるDefenderアプリは除きます)。
- Defender の保護と報告は、グローバルサインアウトおよびデバイスの再起動後も継続されます。
- SilentRunMode=true の場合、保護と報告が有効なまま、Defender 通知は抑制されます。
- SDMのフィードバックや診断は、フロントラインユーザーのメールアドレスを必要とせずに提出できます。

検証に失敗した場合は、再試行前にアプリのバージョン、ライセンス、共有モード検出、接続性、およびポリシー割り当ての結果を確認してください。 通知の問題がある場合は、SilentRunMode の正確なスペル、文字列の値が true、構成の配信が正常であることを確認してください。

### 7. 問題を報告する

前提条件およびポリシーの配信を確認した後も問題が解決しない場合は:

1. 診断を有効にするトグル:iOS 設定アプリにアクセスし、検索&gt;Defender &gt; MS defender をタップします。&gt; 診断トグルを有効にする(ページの最後にそのトグルが表示されます)。 問題を再現します。
2. 再現手順、期待される挙動、実際の挙動、表示されているエラーを記録してください。 問題が発生した時期、タイムゾーン、登録、サインアウト、またはデバイスの再起動後に発生したかどうかを含めてください。
3. Defenderのアプリ内フィードバックフローを使って問題を説明し、診断データを含めてください。 SDM フィードバックフローは、フロントラインユーザーのメールアドレスを要求しません。
4. サインインページで問題が発生しサインインできない場合は、デバイスを揺らし、「ヘルプとフィードバック」をタップし、問題を説明してフィードバックを共有してください。
5. Microsoft Defender および Microsoft Authenticator アプリのフィードバック インシデント参照を保持し、承認済みのサポート チャネルを通じて組織のサポート チームまたは Microsoft サポート担当者に共有してください。

レポートに以下の情報を含めてください:

- iOS/iPadOSバージョン、デバイスモデル、Defenderアプリバージョン。
- Microsoft EntraデバイスID、利用可能な場合はDefenderデバイスID、およびDefenderインベントリ(`Shared_<GUID>_iOS`)に表示されるSDMデバイス名。
- 関連するタイムスタンプ、編集済みスクリーンショット、DefenderおよびAuthenticatorアプリの両方の診断ログ。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-releases"} -->
## Microsoft Defender for Endpoint のリリース ノート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases
- Summary: 過去6か月間、Windows、macOS、Linux、Android、iOS向けのMicrosoft Defender for Endpointのリリース情報をご覧ください。

過去6か月間、Windows、macOS、Linux、Android、iOS向けのMicrosoft Defender for Endpointのリリース情報をご覧ください。

バージョン固有ではないMicrosoft Defender for Endpoint機能の詳細については、「[Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」を参照してください。

注:

Microsoft Defender for Endpointは、許可されている URL の一覧を随時更新する必要があります。 許可されている URL のリストの最近の変更を確認するには、[Microsoft Defender for Endpoint の簡素化された接続 URL - 商用](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial#change-log)を参照してください。

### 日付別にサポートされているすべてのリリース

この表には、過去 6 か月間にサポートされているすべてのプラットフォームでサポートされているリリースが含まれています。 各リリースには、完全なリリースの詳細セクションへのリンクが含まれています。

| OS | ビルド | リリースされた月 | 詳細 | 詳細情報 |
| --- | --- | --- | --- | --- |
| Windows ウイルス対策 | プラットフォーム 4.18.26110.10 / エンジン 1.1.26110.12 | 2026 年 11 月 | - プラットフォーム: 4.18.26110.10- エンジン: 1.1.26110.12- セキュリティインテリジェンス:1.469.1.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9603.0104 | 2026 年 12 月 | - ビルド: 1.0.9603.0104- リリース: 2026年12月9日 | リリースの詳細と更新プログラム |
| macOS | 101.26102.0009 | 2026 年 12 月 | - リリースバージョン:20.126102.9.0- エンジンバージョン:1.1.26100.9000- シグネチャーバージョン: 1.463.291.0 | リリースの詳細と更新プログラム |
| Linux | 101.26102.0001 | 2026 年 12 月 | - リリースバージョン: 30.126102.0001.0- エンジンバージョン:1.1.26100.2000- シグネチャーバージョン: 1.461.37.0 | リリースの詳細と更新プログラム |
| Windows | 10.8845 | 2026 年 11 月 | OSデカップリングEDRセンサーアップデート - 該当するWindowsパッケージ | KB と更新プログラムをリリースする |
| iOS | 1.1.83250101 | 2026 年 11 月 | - ビルド: 1.1.83250101- リリース: 2026年11月30日 | リリースの詳細と更新プログラム |
| Android | 1.0.9511.0102 | 2026 年 11 月 | - ビルド: 1.0.9511.0102- リリース日:2026年11月13日 | リリースの詳細と更新プログラム |
| iOS | 1.1.83150101 | 2026 年 11 月 | - ビルド: 1.1.83150101- リリース日:2026年11月18日 | リリースの詳細と更新プログラム |
| iOS | 1.1.82260102 | 2026 年 11 月 | - ビルド: 1.1.82260102- リリース日:2026年11月3日 | リリースの詳細と更新プログラム |
| Android | 1.0.9428.0102 | 2026 年 10 月 | - ビルド: 1.0.9428.0102- リリース日:2026年10月30日 | リリースの詳細と更新プログラム |
| macOS | 101.26092.0012 | 2026 年 11 月 | - リリースバージョン:20.126092.12.0- エンジンバージョン:1.1.26100.3000- シグネチャーバージョン:1.463.110.0 | リリースの詳細と更新プログラム |
| Linux | 101.26101.0000 | 2026 年 11 月 | - リリースバージョン:30.126101.0000.0- エンジンバージョン:1.1.26090.3000- シグネチャーバージョン:1.459.148.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26100.4 / エンジン 1.1.26100.4 | 2026 年 10 月 | - プラットフォーム: 4.18.26100.4- エンジン: 1.1.26100.4- セキュリティインテリジェンス:1.463.1.0 | リリースの詳細と更新プログラム |
| macOS | 101.26092.0009 | 2026 年 10 月 | - リリースバージョン:20.126092.9.0- エンジンバージョン:1.1.26060.12000- 署名バージョン: 1.453.151.0 | リリースの詳細と更新プログラム |
| Linux | 101.26091.0004 | 2026 年 10 月 | - リリースバージョン:30.126091.0004.0- エンジンバージョン:1.1.26070.5001- 署名バージョン:1.457.364.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9406.0102 | 2026 年 10 月 | - ビルド: 1.0.9406.0102- リリース日:2026年10月23日 | リリースの詳細と更新プログラム |
| iOS | 1.1.82230103 | 2026 年 10 月 | - ビルド: 1.1.82230103- リリース日:2026年10月24日 | リリースの詳細と更新プログラム |
| macOS | 101.26082.0012 | 2026 年 10 月 | - リリースバージョン:20.126082.12.0- エンジンバージョン:1.1.26100.3000- 署名バージョン:1.461.61.0 | リリースの詳細と更新プログラム |
| Linux | 101.26091.0003 | 2026 年 10 月 | - リリースバージョン:30.126091.0003.0- エンジンバージョン:1.1.26090.3000- シグネチャーバージョン:1.461.35.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26090.9 / エンジン 1.1.26090.9 | 2026 年 9 月 | - プラットフォーム: 4.18.26090.9- エンジン: 1.1.26090.9- セキュリティインテリジェンス:1.461.1.0 | リリースの詳細と更新プログラム |
| Windows | 10.8839 | 2026 年 9 月 | OSデカップリングEDRセンサーアップデート - 適用可能なWindowsパッケージ | KB と更新プログラムをリリースする |
| Windows ウイルス対策 | プラットフォーム 4.18.26080.4 / エンジン 1.1.26080.3 | 2026 年 8 月 | - プラットフォーム:4.18.26080.4- エンジン:1.1.26080.3- セキュリティインテリジェンス:1.159.11.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9330.0101 | 2026 年 9 月 | - ビルド: 1.0.9330.0101- リリース日:2026年9月30日 | リリースの詳細と更新プログラム |
| iOS | 1.1.81160103 | 2026 年 9 月 | - ビルド:1.81160103- リリース日:2026年9月24日 | リリースの詳細と更新プログラム |
| Linux | 101.26081.0010 | 2026 年 9 月 | - リリースバージョン:30.126081.0010.0- エンジンバージョン:1.1.26090.3000- シグネチャーバージョン:1.459.287.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.81140101 | 2026 年 9 月 | - ビルド:1.1.81140101- リリース日:2026年9月15日 | リリースの詳細と更新プログラム |
| iOS | 1.1.81120108 | 2026 年 9 月 | - ビルド:1.1.81120108- リリース日:2026年9月14日 | リリースの詳細と更新プログラム |
| Linux | 101.26072.0005 | 2026 年 9 月 | - リリースバージョン: 30.126072.0005.0- エンジンバージョン:1.1.26070.5001- シグネチャーバージョン: 1.459.239.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9309.0102 | 2026 年 9 月 | - ビルド:1.0.9309.0102- リリース日:2026年9月11日 | リリースの詳細と更新プログラム |
| macOS | 101.26072.0017 | 2026 年 9 月 | - リリースバージョン:20.126072.17.0- エンジンバージョン:1.1.26060.12000- シグネチャーバージョン:1.459.146.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.80270104 | 2026 年 9 月 | - ビルド:1.80270104- リリース日:2026年9月7日 | リリースの詳細と更新プログラム |
| Linux | 101.26072.0004 | 2026 年 9 月 | - リリースバージョン:30.126072.0004.0- エンジンバージョン:1.1.26070.5001- シグネチャーバージョン:1.459.28.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9228.0101 | 2026 年 8 月 | - ビルド:1.0.9228.0101- リリース日:2026年8月31日 | リリースの詳細と更新プログラム |
| Windows | 10.8837 | 2026 年 8 月 | OSデカップル版: 10.8838。 該当する Windows バージョンのリリース詳細をご覧ください。 | KB と更新プログラムをリリースする |
| Windows ウイルス対策 | プラットフォーム 4.18.26080.3 / エンジン 1.1.26080.3 | 2026 年 8 月 | - プラットフォーム:4.18.26080.3- エンジン:1.1.26080.3- セキュリティインテリジェンス:1.159.11.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9212.0102 | 2026 年 8 月 | - ビルド:1.0.9212.0102- リリース日:2026年8月20日 | リリースの詳細と更新プログラム |
| iOS | 1.1.80120102 | 2026 年 8 月 | - ビルド:1.1.80120102- リリース日:2026年8月20日 | リリースの詳細と更新プログラム |
| macOS | 101.26062.0012 | 2026 年 8 月 | - リリースバージョン:20.126062.12.0- エンジンバージョン:1.1.26060.12000- シグネチャーバージョン:1.457.164.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9129.0101 | 2026 年 8 月 | - ビルド:1.0.9129.0101- リリース日:2026年8月11日 | リリースの詳細と更新プログラム |
| iOS | 1.1.79210103 | 2026 年 8 月 | - ビルド:1.1.79210103- リリース日:2026年8月4日 | リリースの詳細と更新プログラム |
| macOS | 101.26062.0011 | 2026 年 8 月 | - リリースバージョン:20.126062.11.0- エンジンのバージョン: 1.1.26040.3000- シグネチャーバージョン:1.449.26.0 | リリースの詳細と更新プログラム |
| Linux | 101.26062.0007 | 2026 年 8 月 | - リリース バージョン: 30.126052.0012.0- エンジン バージョン: 1.1.26040.3001- 署名バージョン: 1.449.136.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26070.9 / エンジン 1.1.26070.7 | 2026 年 7 月 | - プラットフォーム:4.18.26070.9- エンジン:1.1.26070.7- セキュリティインテリジェンス:1.457.11.0 | リリースの詳細と更新プログラム |
| macOS | 101.26062.0009 | 2026 年 7 月 | - リリース バージョン: 20.126062.9.0- エンジンのバージョン: 1.1.26050.3000- 署名バージョン: 1.455.265.0 | リリースの詳細と更新プログラム |
| Android | 1.0.9107.0101 | 2026 年 7 月 | - ビルド: 1.0.9107.0101- リリース: 2026 年 7 月 21 日 | リリースの詳細と更新プログラム |
| iOS | 1.1.79080103 | 2026 年 7 月 | - ビルド: 1.1.79080103- リリース: 2026 年 7 月 20 日 | リリースの詳細と更新プログラム |
| Linux | 101.26052.0012 | 2026 年 7 月 | - リリース バージョン: 30.126052.0012.0- エンジン バージョン: 1.1.26040.3001- 署名バージョン: 1.449.136.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26060.3008 / エンジン 1.1.26060.3008 | 2026 年 6 月 | - プラットフォーム: 4.18.26060.3008- エンジン: 1.1.26060.3008- セキュリティ インテリジェンス: 1.455.25.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.78290102 | 2026 年 7 月 | - ビルド: 1.1.78290102- リリース: 2026 年 7 月 3 日 | リリースの詳細と更新プログラム |
| Android | 1.0.9029.0101 | 2026 年 6 月 | - ビルド: 1.0.9029.0101- リリース: 2026 年 6 月 30 日 | リリースの詳細と更新プログラム |
| macOS | 101.26042.0020 | 2026 年 6 月 | - リリース バージョン: 20.126042.20.0- エンジンのバージョン: 1.1.26040.3000- 署名バージョン: 1.453.151.0 | リリースの詳細と更新プログラム |
| Linux | 101.26042.0011 | 2026 年 6 月 | - リリース バージョン: 30.126042.0011.0- エンジン バージョン: 1.1.26040.3001- 署名バージョン: 1.449.136.0 | リリースの詳細と更新プログラム。 |
| Android | 1.0.9014.0101 | 2026 年 6 月 | - ビルド: 1.0.9014.0101- リリース: 2026 年 6 月 19 日 | リリースの詳細と更新プログラム |
| iOS | 1.1.78020101 | 2026 年 6 月 | - ビルド: 1.1.78020101- リリース: 2026 年 6 月 11 日 | リリースの詳細と更新プログラム |
| Android | 1.0.9003.0101 | 2026 年 6 月 | - ビルド: 1.0.9003.0101- リリース: 2026 年 6 月 8 日 | リリースの詳細と更新プログラム |
| iOS | 1.1.77280101 | 2026 年 6 月 | - ビルド: 1.1.77280101- リリース: 2026 年 6 月 1 日 | リリースの詳細と更新プログラム |
| iOS | 1.1.77130101 | 2026 年 5 月 | - ビルド: 1.1.77130101- リリース: 2026 年 5 月 15 日 | リリースの詳細と更新プログラム |
| Windows | 10.8830 | 2026 年 5 月 | OS分離版: 10.8831。 該当する Windows バージョンのリリース詳細をご覧ください。 | KB と更新プログラムをリリースする |
| Android | 1.0.8913.0101 | 2026 年 5 月 | - ビルド: 1.0.8913.0101- リリース日: 2026 年 5 月 18 日 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26050.15 / エンジン 1.1.26050.11 | 2026 年 5 月 | - プラットフォーム: 4.18.26050.15- エンジン: 1.1.26050.11- セキュリティ インテリジェンス: 1.453.4.0 | リリースの詳細と更新プログラム |
| Linux | 101.26032.0000 | 2026 年 4 月 | - リリース バージョン: 30.126032.0000.0- エンジンのバージョン: 1.1.26010.1004- 署名バージョン: 1.445.617.0 | リリースの詳細と更新プログラム |
| macOS | 101.26032.0016 | 2026 年 4 月 | - リリース バージョン: 20.126032.16.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| macOS | 4.18.25040.1 | 2026 年 4 月 | - リリース バージョン: 4.18.25040.1- エンジンのバージョン: 1.1.25030.1- 署名バージョン: 1.421.40.0 | リリースの詳細と更新プログラム |
| macOS | 101.26022.0020 | 2026 年 4 月 | - リリース バージョン: 20.126022.20.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| macOS | 101.26022.0018 | 2026 年 4 月 | - リリース バージョン: 20.126022.18.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| Android | 1.0.8805.0103 | 2026 年 4 月 | - ビルド: 1.0.8805.0103- リリース日: 2025 年 4 月 7 日 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26040.7 / エンジン 1.1.26040.8 | 2026 年 4 月 | - プラットフォーム: 4.18.26040.7- エンジン: 1.1.26040.8- セキュリティ インテリジェンス: 1.451.6.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26030.3011 / エンジン 1.1.26030.3008 | 2026 年 3 月 | - プラットフォーム: 4.18.26030.3011- エンジン: 1.1.26030.3008- セキュリティ インテリジェンス: 1.449.16.0 | リリースの詳細と更新プログラム |
| Linux | 101.26021.0002 | 2026 年 3 月 | - リリース バージョン: 30.126021.0002.0- エンジンのバージョン: 1.1.26010.1003- 署名バージョン: 1.445.553.0 | リリースの詳細と更新プログラム |
| macOS | 101.26012.0017 | 2026 年 3 月 | - リリース バージョン: 20.126012.17.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| macOS | 101.26012.0015 | 2026 年 3 月 | - リリース バージョン: 20.126012.15.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| Linux | 101.26012.0007 | 2026 年 3 月 | - リリース バージョン: 30.126012.0007.0- エンジンのバージョン: 1.1.25110.3002- 署名バージョン: 1.443.508.0 | リリースの詳細と更新プログラム |
| Windows | 10.8821 | 2026 年 2 月 | サポート対象: Windows Server 2025、Windows Server 2022、Windows Server 2019、Windows 11 26H1、Windows 11 24H2、Windows 11 25H2、Windows 11 23H2、Windows 1021H2、Windows 10 22H2 | KB と更新プログラムをリリースする |
| Windows ウイルス対策 | プラットフォーム 4.18.26020.6 / エンジン 1.1.26020.3 | 2026 年 2 月 | - プラットフォーム: 4.18.26020.6- エンジン: 1.1.26020.3- セキュリティ インテリジェンス: 1.447.2.0 | [リリースの詳細と更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#february-2026-platform-418260206--engine-11260203) |
| macOS | 101.26012.0012 | 2026 年 2 月 | - リリース バージョン: 20.126012.12.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| macOS | 101.25122.0008 | 2026 年 2 月 | - リリース バージョン: 20.125122.8.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| Linux | 101.25122.0004 | 2026 年 2 月 | - リリース バージョン: 30.125122.0004.0- エンジンのバージョン: 1.1.25110.3002- 署名バージョン: 1.443.508.0 | リリースの詳細と更新プログラム |
| macOS | 101.25122.0007 | 2026 年 1 月 | - リリース バージョン: 20.125122.7.0- エンジン バージョン: 1.1.25100.3000- 署名バージョン: 1.443.820.0 | リリースの詳細と更新プログラム |
| macOS | 101.25122.0006 | 2026 年 1 月 | - リリース バージョン: 20.125122.6.0- エンジンのバージョン: 1.1.25100.4000- 署名バージョン: 1.439.74.0 | リリースの詳細と更新プログラム |
| Windows ウイルス対策 | プラットフォーム 4.18.26010.5 / エンジン 1.1.26010.1 | 2026 年 1 月 | - プラットフォーム: 4.18.26010.5- エンジン: 1.1.26010.1- セキュリティ インテリジェンス: 1.443.820.0 | [リリースの詳細と更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#january-2026-platform-418260105--engine-11260101) |
| Linux | 101.25102.0005 | 2026 年 1 月 | - リリース バージョン: 30.125102.0005.0- エンジンのバージョン: 1.1.25090.6000- 署名バージョン: 1.439.338.0 | リリースの詳細と更新プログラム |
| Linux | 101.25092.0005 | 2025 年 12 月 | - リリース バージョン: 30.125092.0005.0- エンジンのバージョン: 1.1.25090.4000- 署名バージョン: 1.437.18.0 | リリースの詳細と更新プログラム |
| Linux | 101.25092.0002 | 2025 年 12 月 | - リリース バージョン: 30.125092.0002.0- エンジンのバージョン: 1.1.25090.4000- 署名バージョン: 1.437.18.0 | リリースの詳細と更新プログラム |
| Android | 1.0.8412.0101 | 2025 年 12 月 | - ビルド: 1.0.8412.0101- リリース日: 2025 年 12 月 15 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8321.0101 | 2025 年 12 月 | - ビルド: 1.0.8321.0101- リリース日: 2025 年 12 月 2 日 | リリースの詳細と更新プログラム |
| macOS | 101.25102.0019 | 2025 年 12 月 | - リリース バージョン: 20.125102.19.0- エンジンのバージョン: 1.1.25090.2000- 署名バージョン: 1.435.600.0 | リリースの詳細と更新プログラム |
| Linux | 101.25102.0003 | 2025 年 11 月 | - リリース バージョン: 30.125102.0003.0- エンジンのバージョン: 1.1.25090.6000- 署名バージョン: 1.439.338.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.70290103 | 2025 年 11 月 | - ビルド: 1.1.70290103- リリース日: 2025 年 11 月 6 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8315.0101 | 2025 年 11 月 | - ビルド: 1.0.8315.0101- リリース日: 2025 年 11 月 17 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8303.0101 | 2025 年 11 月 | - ビルド: 1.0.8303.0101- リリース日: 2025 年 11 月 4 日 | リリースの詳細と更新プログラム |
| macOS | 101.25102.0016 | 2025 年 11 月 | - リリース バージョン: 20.125102.16.0- エンジンのバージョン: 1.1.25090.2000- 署名バージョン: 1.435.600.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.70230101 | 2025 年 10 月 | - ビルド: 1.1.70230101- リリース日: 2025 年 10 月 26 日 | リリースの詳細と更新プログラム |
| iOS | 1.1.69250104 | 2025 年 10 月 | - ビルド: 1.1.69250104- リリース日: 2025 年 10 月 7 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8217.0101 | 2025 年 10 月 | - ビルド: 1.0.8217.0101- リリース日: 2025 年 10 月 28 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8201.0101 | 2025 年 10 月 | - ビルド: 1.0.8201.0101- リリース日: 2025 年 10 月 2 日 | リリースの詳細と更新プログラム |
| macOS | 101.25082.0006 | 2025 年 10 月 | - リリース バージョン: 20.125082.6.0- エンジン バージョン: 1.1.25070.3000- 署名バージョン: 1.437.276.0 | リリースの詳細と更新プログラム |
| Linux | 101.25092.0001 | 2025 年 10 月 | - リリース バージョン: 30.125092.0001.0- エンジンのバージョン: 1.1.25090.6000- 署名バージョン: 1.439.558.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.68200103 | 2025 年 9 月 | - ビルド: 1.1.68200103- リリース日: 2025 年 9 月 4 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8102.0101 | 2025 年 9 月 | - ビルド: 1.0.8102.0101- リリース日: 2025 年 9 月 4 日 | リリースの詳細と更新プログラム |
| Linux | 101.25082.0003 | 2025 年 9 月 | - リリース バージョン: 30.125082.0003.0- エンジンのバージョン: 1.1.25070.4000- 署名バージョン: 1.435.242.0 | リリースの詳細と更新プログラム |
| Linux | 101.25072.0003 | 2025 年 9 月 | - リリース バージョン: 30.125072.0003.0- エンジン バージョン: 1.1.25060.4000- 署名バージョン: 1.431.4.0 | リリースの詳細と更新プログラム |
| macOS | 101.25072.0011 | 2025 年 9 月 | - リリース バージョン: 20.125072.11.0- エンジンのバージョン: 1.1.25060.3000- 署名バージョン: 1.429.309.0 | リリースの詳細と更新プログラム |
| Windows | 10.8804 | 2025 年 9 月 | サポート対象: Windows Server 2025、Windows Server 2022、Windows Server 2019、Windows 10 1809、Windows 11 24H2、Windows 11 25H2、Windows 11 23H2、Windows 1021H2、Windows 10 22H2 | KB と更新プログラムをリリースする |
| iOS | 1.1.68140102 | 2025 年 8 月 | - ビルド: 1.1.68140102- リリース日: 2025 年 8 月 19 日 | リリースの詳細と更新プログラム |
| Android | 1.0.8018.0103 | 2025 年 8 月 | - ビルド: 1.0.8018.0103- リリース日: 2025 年 8 月 19 日 | リリースの詳細と更新プログラム |
| Linux | 101.25062.0003 | 2025 年 8 月 | - リリース バージョン: 30.125062.0003.0- エンジンのバージョン: 1.1.25040.4000- 署名バージョン: 1.429.442.0 | リリースの詳細と更新プログラム |
| iOS | 1.1.67040101 | 2025 年 7 月 | - ビルド: 1.1.67040101- リリース日: 2025 年 7 月 8 日 | リリースの詳細と更新プログラム |
| Android | 1.0.7901.0101 | 2025 年 7 月 | - ビルド: 1.0.7901.0101- リリース日: 2025 年 7 月 10 日 | リリースの詳細と更新プログラム |
| Windows | 10.8798 | 2025 年 7 月 | サポート対象: Windows Server 2025、Windows Server 2022、Windows Server 2019、Windows 11 24H2、Windows 11 23H2、Windows 11 25H2、Windows 10 21H2、Windows 10 22H2 | KB と更新プログラムをリリースする |
| Windows | 10.8760.27617.1006 | 2024 年 7 月 | サポート対象: Windows 11 24H2、Windows 11 23H2、Windows 10 22/H2 | KB と更新プログラムをリリースする |
| Windows | 10.8797.25857.1000 | 2025 年 5 月 | サポート対象: Windows 11 24H2、Windows 11 23H2、Windows 10 22/H2 | KB と更新プログラムをリリースする |

### Windows リリース

このセクションでは、Microsoft Defender for Endpoint EDR `MsSense.exe` バージョンについて説明します。 以下の記事にある月例の累積ロールアップ更新プログラムのファイル情報のセクションを確認することもできます。

- [Windows 11 のリリース情報](https://learn.microsoft.com/ja-jp/windows/release-health/windows11-release-information)
- [Windows 10 の更新プログラム](https://support.microsoft.com/servicing/os/windows-10/2022/09/windows-10-update-history)
- [Windows Server 2022 更新プログラム](https://support.microsoft.com/servicing/os/windows-server/2021/07/windows-server-2022-update-history)
- [Windows Server 2019 更新プログラム](https://support.microsoft.com/servicing/os/windows-10/2020/11/windows-10-and-windows-server-2019-update-history)
- [Windows Server 2025 更新プログラム](https://support.microsoft.com/servicing/os/windows-server/2024/10/windows-server-2025-update-history)

#### Windows |2026年11月 |プラットフォーム: 10.8845

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| OS 分離型 EDR センサー アップデート - 該当する Windows パッケージ | [KB5005292](https://support.microsoft.com/help/5005292) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | ブラウザ貼り付けおよびAIエージェントとのやり取りにおけるインメモリ分類性能が向上しました。 |
| データ損失防止 (DLP) | バックグラウンド処理により、大規模ファイルの分類カバー範囲を64MBから256MBへ拡大。 |
| データ損失防止 (DLP) | 光学文字認識(OCR)および文書解析のカバー範囲の拡大、Arm64デバイスでのサポート強化。 |
| エンドポイントの検出および応答 | エンドポイント調査のための証拠収集の拡充。 |
| カスタムデータ収集 | プロセス、アカウント、リモート セッション コンテキストを含む、ファイル作成イベントのフィルター オプションの拡充。 |
| センサーの構成 | 排除パスにおける環境変数の部分的なサポートを追加しました。 |
| 全般 | センサーの健康状態監視の向上、大規模なプロセッサグループ構成のデバイスにおけるCPU使用率測定精度、および一時的な通信障害時のウイルスステート収集のレジリエンス強化。 |
| 入社手続き | 必要なポリシー設定がまだ存在しないとオンボーディングが妨げられる問題を修正しました。 |
| センサーの信頼性 | ワイルドカードパターンによるレジストリ収集時に過度なメモリ消費を引き起こす可能性のある問題を修正しました。 |

#### Windows |2026年9月 |プラットフォーム: 10.8839

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| OS分離型EDRセンサーアップデート - 該当するWindowsパッケージ | [KB5005292](https://support.microsoft.com/help/5005292) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| タスク マネージャ | サポート対象Defenderプロセスのタスクマネージャー名、実行ファイルの説明、アイコンを更新しました。 サポートされている DLP ワーカープロセスは Microsoft Purview データ損失防止 として表示されます。 利用可能性は、機能設定、Windows のバージョンとアーキテクチャ、プラットフォームコンポーネント、タスクマネージャーのサポートによって異なります。 |
| 展開方針 | 構成された Microsoft Defender 展開チャネルとの機能有効化の調整サポートを追加しました。 個々の機能は引き続きポリシー設定およびデバイス機能に左右されます。 |
| サポート診断 | サポート対象となる場合、リモート サポート ログ収集では、進捗、完了、エラーが報告されます。 |
| センサーの更新 | オンボーディングおよび最小限のWindowsバージョンチェックを維持しつつ、センサー更新の対象範囲を拡大。 更新がブロックされた際の診断機能が改善されました。 |
| センサーの更新と信頼性 | 古い Windows バージョンでの更新インストーラーの名前変更および Defender プロセス起動の問題を修正しました。 シャットダウンの信頼性が向上しました。 |
| サポート診断 | Windows Server 2012 R2 およびそれ以前のシステムにおけるサポートログ収集の問題を修正しました。 |
| ブランディングとローカライズ | 翻訳が欠落しているか古くなっている場合の、ブランディング互換性と英語の使用の向上。 |

#### Windows |2026年8月 |プラットフォーム: 10.8837

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows 11 26H1 | [KB5120996](https://support.microsoft.com/help/5120996) - 2026年8月27日 |
| Windows 11 24H2 / 25H2 | [KB5120998](https://support.microsoft.com/help/5120998) - 2026年8月27日 |
| Windows 11 23H2 | [KB5122880](https://support.microsoft.com/help/5122880) - 2026年9月8日 |
| Windows Server 2022 | [KB5122882](https://support.microsoft.com/help/5122882) - 2026年9月8日 |
| Windows Server 2025 | [KB5122871](https://support.microsoft.com/help/5122871) - 2026年9月8日 |
| Windows 10 1809 LTSC / Windows Server 2019 | [KB5122876](https://support.microsoft.com/help/5122876) - 2026年9月8日 |
| Windows 10 22H2 / 該当する21H2 LTSCエディション | [KB5122878](https://support.microsoft.com/help/5122878) - 2026年9月8日 |
| OSデカップルEDRセンサーアップデート - バージョン10.8838、該当Windowsパッケージ | [KB5005292](https://support.microsoft.com/help/5005292) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | 画像テキスト抽出、分類処理、コールドデータスキャン性能の向上。 DLPコンポーネントのメモリ消費量を削減しました。 |
| ライブ応答 | コマンドステータスレポートを改善し、実行ステップの詳細を提供。 |
| 脆弱性の管理 | JSON ベースのマニフェストに対するインベントリカバレッジの拡大と、大規模なマニフェストファイルからの開発ライブラリのコレクションの改善。 |
| デバイスの検出 | ネットワークデバイス検出のカバー範囲を拡大し、到達不能なデバイスのスキャン時間を短縮します。 |
| 全般 | ネットワーク検査コンポーネントのメモリ消費削減とセンサー信頼性の向上。 |
| センサーの信頼性 | センサーテレメトリーストレージによるディスク過剰使用を引き起こす可能性のある問題を修正しました。 |
| ライブ応答 | サイズチェックやタイムアウトによりプロセスダンプ収集の信頼性が向上し、プロセスが無期限に一時停止されるのを防ぎました。 |
| カスタムデータ収集 | ファイルオープンイベントコレクションに関する問題を修正しました。 |
| アイデンティティ | プロキシ関連のエラーを修正し、小文字名を持つチャンネルからの Windows イベントの収集を改善しました。 |
| 脆弱性の管理 | データの鮮度を向上させるために、インベントリ報告の頻度を修正しました。 |

#### Windows |2026年5月 |プラットフォーム: 10.8830

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows 11 26H1 | [KB5095051](https://support.microsoft.com/help/5095051) - 2026年6月9日 |
| Windows 11 24H2 / 25H2 | [KB5089573](https://support.microsoft.com/en-us/servicing/os/windows-11/2026/05/may-26-2026-kb5089573-os-builds-26200-8524-and-26100-8524-preview) - 2026年5月26日 |
| Windows 11 23H2 | [KB5099414](https://support.microsoft.com/help/5099414) - 2026年7月14日 |
| Windows Server 2022 | [KB5099540](https://support.microsoft.com/help/5099540) - 2026年7月14日 |
| Windows 10 22H2 / 該当する21H2 LTSCエディション | [KB5099539](https://support.microsoft.com/help/5099539) - 2026年7月14日 |
| Windows 10 1809 LTSC / Windows Server 2019 | [KB5099538](https://support.microsoft.com/help/5099538) - 2026年7月14日 |
| Windows Server 2025 | [KB5099536](https://support.microsoft.com/help/5099536) - 2026年7月14日 |
| OSデカップルEDRセンサーアップデート - バージョン10.8831、該当Windowsパッケージ | [KB5005292](https://support.microsoft.com/help/5005292) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | オンデマンド分類時にコールドデータスキャンの結果を再利用することで分類性能を向上させました。 アーカイブ処理の改善。 |
| ライブ応答 | 暗号化されたプロセスダンプアップロードのサポートを追加し、レスポンスアクションのエラー報告機能を改善しました。 |
| カスタムデータ収集 | レジストリ監視およびファイルオープンイベントコレクションのための拡張された構成サポート。 |
| 脆弱性の管理 | ソフトウェアインベントリのカバー範囲の拡大とファイルシステム変更への応答性の向上。 |
| アイデンティティ | Microsoft Entra Connect、Active Directory Certificate Services、および Active Directory フェデレーション サービス (AD FS) の統合におけるデータ収集、監査、およびエンティティ同期が改善されました。 |
| デバイスの検出 | ネットワークデバイス検出のカバー範囲を拡大。 |
| 対応アクション | 最終的な修復状態の報告を改善しました。 |
| 全般 | バグ修正と安定性の改善を行いました。 |

#### Windows |2026 年 2 月 |プラットフォーム: 10.8821

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows Server 2025 年、すべてのエディション | [KB5078740](https://support.microsoft.com/servicing/os/windows-server/2026/03/march-10-2026-kb5078740-os-build-26100-32522) |
| Windows Server 2022 | [KB5078766](https://support.microsoft.com/servicing/os/windows-server/2026/03/march-10-2026-kb5078766-os-build-20348-4893) |
| Windows Server 2019、Windows 10 1809 | [KB5078752](https://support.microsoft.com/servicing/os/windows-10/2026/03/march-10-2026-kb5078752-os-build-17763-8511) |
| Windows 11 26H1 | [KB5077239](https://support.microsoft.com/servicing/os/windows-11/2026/02/february-24-2026-kb5077239-os-build-28000-1643-preview) |
| Windows 11 24H2、Windows 11 25H2 | [KB5077241](https://support.microsoft.com/servicing/os/windows-11/2026/02/february-24-2026-kb5077241-os-builds-26200-7922-and-26100-7922-preview) |
| Windows 11 23H2 | [KB5078883](https://support.microsoft.com/servicing/os/windows-11/2026/03/march-10-2026-kb5078883-os-build-22631-6783) |
| Windows 10 21H2、Windows 10 22H2 | [KB5078885](https://support.microsoft.com/topic/march-10-2026-kb5078885-os-builds-19045-7058-and-19044-7058-5738282d-0b7f-426e-a42b-bd7698ab6dbb) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | - 高度な分類の安定性を強化し、潜在的な障害とタイムアウトを減らします。- 画像内のテキストに対する OCR サポートが改善されました。- プロセスと Web ソースのファイル配信元の追跡を追加しました。- リコール機能の信頼性とパフォーマンスが向上しました。- メタデータを抽出し、より詳細な分類を有効にすることで、アーカイブされたファイルカバレッジが向上しました。- Arm64 デバイスへの拡張 DLP 保護。- エンドポイント DLP の信頼性と運用準備が向上しました。 |
| 脅威と脆弱性の管理 (TVM) | 簡単な構成変更と、ソフトウェア構成分析 (SCA) の検出と推奨事項の改善を通じて、ファイル ベースのプログラムのサポートを有効にしました。 |
| アイデンティティ | Windows イベント ログを送信することで可視性を向上し、Active Directory (AD) エンティティの同期を改善するとともに、ドメイン コントローラー マシンにおける Active Directory Certificate Services (AD CS) および Active Directory フェデレーション サービス (AD FS) (AD FS) の統合に対する保護を拡張しました。 |

#### Windows |2025 年 9 月 |プラットフォーム: 10.8804

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows Server 2025 年、すべてのエディション | [KB5066835](https://support.microsoft.com/servicing/os/windows-11/2025/10/october-14-2025-kb5066835-os-builds-26200-6899-and-26100-6899) |
| Windows Server 2022 | [KB5066782](https://support.microsoft.com/topic/october-14-2025-kb5066782-os-build-20348-4294-f4af3c9e-7a60-4d17-a964-cfe1f1dd15f6) |
| Windows Server 2019、Windows 10 1809 | [KB5066586](https://support.microsoft.com/servicing/os/windows-10/2025/10/october-14-2025-kb5066586-os-build-17763-7919) |
| Windows 11 24H2、Windows 11 25H2 | [KB5065789](https://support.microsoft.com/servicing/os/windows-11/2025/09/september-29-2025-kb5065789-os-builds-26200-6725-and-26100-6725-preview) |
| Windows 11 23H2 | [KB5065790](https://support.microsoft.com/servicing/os/windows-11/2025/09/september-23-2025-kb5065790-os-build-22631-5984-preview) |
| Windows 10 21H2、Windows 10 22H2 | [KB5066791](https://support.microsoft.com/servicing/os/windows-10/2025/10/october-14-2025-kb5066791-os-builds-19044-6456-and-19045-6456) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | 誤検知を減らすための検出ロジックが改善されました。 |
| データ損失防止 (DLP) | イメージ ベースのファイルの OCR サポートの拡張、ポリシー評価が失敗したときのエンドポイント DLP 保護の回復性の向上、コールド データ スキャンのカバレッジと機能の向上、機密ラベルを使用した Office 以外のファイルの保護の強化。 |
| SOC エクスペリエンス | Windows Defender アプリケーション制御 (WDAC) ポリシーを使用した環境での署名済み PowerShell スクリプトの実行を有効にしました。 |
| アイデンティティ | デプロイと管理の簡素化、クラシック センサーとの機能パリティの実現、Active Directoryの変更が適用または失われない場合の回復性の向上、グループ ポリシーアラートと ID セキュリティ体制管理 (ISPM) 機能の強化に関する手動構成要件が削減されました。 |

#### Windows |2025 年 7 月 |プラットフォーム: 10.8798

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows Server 2025 年、すべてのエディション | [KB5063878](https://support.microsoft.com/topic/august-12-2025-kb5063878-os-build-26100-4946-e4b87262-75c8-4fef-9df7-4a18099ee294) |
| Windows Server 2022 | [KB5063880](https://support.microsoft.com/servicing/os/windows-server/2025/08/august-12-2025-kb5063880-os-build-20348-4052) |
| Windows Server 2019 | [KB5063877](https://support.microsoft.com/servicing/os/windows-10/2025/08/august-12-2025-kb5063877-os-build-17763-7678) |
| Windows 11 24H2 | [KB5062660](https://support.microsoft.com/servicing/os/windows-11/2025/07/july-22-2025-kb5062660-os-build-26100-4770-preview) |
| Windows 11 23H2 | [KB5062663](https://support.microsoft.com/servicing/os/windows-11/2025/07/july-22-2025-kb5062663-os-builds-22631-5699-preview) |
| Windows 11 25H2 | [KB5063875](https://support.microsoft.com/servicing/os/windows-11/2025/08/august-12-2025-kb5063875-os-builds-22621-5768-and-22631-5768) |
| Windows 10 21H2、Windows 10 22H2 | [KB5063709](https://support.microsoft.com/servicing/os/windows-10/2025/08/august-12-2025-kb5063709-os-builds-19044-6216-and-19045-6216) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| プラットフォーム | エンドポイント エージェントのDefenderの更新エクスペリエンスが簡略化され、統一されました。 このリリースは、Microsoft Update を使用して EDR 更新プログラムを有効にするための最初のステップです。これにより、Windows 10およびWindows 11 デバイス上の OS 更新プログラムとは別に EDR コンポーネントを配信できます。 |
| SOC エクスペリエンス | オンボーディング中の応答アクションの詳細な制御が追加され、有効または無効にするアクションを定義できるようになりました。 |

#### Windows |2025 年 5 月 |プラットフォーム: 10.8797.25857.1000

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows 11 24H2 | [KB5058499](https://support.microsoft.com/servicing/os/windows-11/2025/05/may-28-2025-kb5058499-os-build-26100-4202-preview) |
| Windows 11 23H2 | [KB5058502](https://support.microsoft.com/servicing/os/windows-11/2025/05/may-27-2025-kb5058502-os-builds-22621-5413-and-22631-5413-preview) |
| Windows 10 22/H2 | [KB5058481](https://support.microsoft.com/servicing/os/windows-10/2025/05/may-28-2025-kb5058481-os-build-19045-5917-preview) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | コールド データ スキャンのパフォーマンスと信頼性の向上。一般的な安定性の強化。 |
| アイデンティティ | 拡張された AD エンティティ同期。より多くのエンティティ型と属性が表示されます。 |
| 脅威に対する保護 | ユーザー向け汚染物質関連の改善。 |
| ネットワーク検出 & 応答 (NDR) | より良い分析情報を得るための強化されたデータ テレメトリ。 |
| SOC エクスペリエンス | より速く、より完全なデータ収集と検出。オフライン環境の処理が改善されました。 |

#### Windows |2024 年 7 月 |プラットフォーム: 10.8760.27617.1006

##### リリースの詳細

| OS | サポート情報 |
| --- | --- |
| Windows 11 24H2 | [KB5041865](https://support.microsoft.com/servicing/os/windows-11/2024/08/august-27-2024-kb5041865-os-build-26100-1591-preview) |
| Windows 11 23H2、Windows 11 22H | [KB5041587](https://support.microsoft.com/servicing/os/windows-11/2024/08/august-27-2024-kb5041587-os-builds-22621-4112-and-22631-4112-preview) |
| Windows 11 21H2 | [KB5043067](https://support.microsoft.com/servicing/os/windows-11/2024/09/september-10-2024-kb5043067-os-build-22000-3197) |
| Windows 10 22H2 | [KB5041582](https://support.microsoft.com/servicing/os/windows-10/2024/08/august-29-2024-kb5041582-os-build-19045-4842-preview) |
| Windows Server 2022 以降 | [KB5042881](https://support.microsoft.com/servicing/os/windows-server/2024/09/september-10-2024-kb5042881-os-build-20348-2700) |
| Windows Server 2019 | [KB5043050](https://support.microsoft.com/servicing/os/windows-10/2024/09/september-10-2024-kb5043050-os-build-17763-6293-expired) |
| Windows Server 2016、Windows Server 2012 R2 | [KB5005292](https://support.microsoft.com/servicing/Management-Tools/microsoft-defender/update/microsoft-defender-for-endpoint-update-for-edr-sensor) |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| データ損失防止 (DLP) | スコープ分類 (データ ポリシーを把握する) とワークロード間のアクティビティ イベント。カスタム ポリシーのデバイス グループの検出とスコープ。画像分類のパフォーマンスを向上させる OCR URL キャッシュ。 |

### macOS リリース

Defender for Endpoint では、macOS バージョン 14 (Sonoma) 以降がサポートされています。 macOS 11 (Big Sur)、12 (モントレー)、13 (ベンチュラ) はサポートされなくなりました。

フィードバックを共有するには、macOS で Defender for Endpoint を開き、[ **ヘルプ] &gt; [フィードバックの送信]** に移動します。

最新の機能を取得するには、ベータ チャネル (旧称 Insider-Fast) デバイス用にデバイスを構成します。

既知の問題については、「 macOS の既知の問題」を参照してください。

#### macOS |2026年12月 |101.26102.0009

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126102.9.0 | 1.1.26100.9000 | 1.463.291.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | アンチウイルス:動作監視と管理対象エージェントスキャン機能の拡張、シナリオスコープによるプロセス除外のサポートの追加、スキャン性能と信頼性の向上。 |
| 全般 | EDR:エージェントのヘルスレポーティング、ネットワーク検査カバレッジ、プロセスアトリビューション、サービス信頼性の向上。 |
| 全般 | TVM: Node.js インストール向けのソフトウェア インベントリの対象範囲を拡大。 |
| AI のセキュリティ | 構成可能なネットワーク検査制御とポリシー適用の信頼性向上により、AIエージェントの実行時保護を強化します。 |
| 全般 | 管理: ドット区切りの管理対象設定キーのサポートを追加し、管理者が複数の MDM プロファイルで Microsoft Defender の設定を配布できるようにしました。 |
| 全般 | ネットワーク保護: ローカル ネットワーク接続の信頼性を改善。 |
| UX | Microsoft Defender アプリにおけるキーボードのアクセス性と UI の信頼性が向上しました。 |
| 診断 | サポート ユーティリティおよび自動診断アーカイブのクリーンアップについて、Appleシリコンとの互換性が向上しました。 |
| 全般 | バグとパフォーマンスの修正。 |

#### macOS | 2026年11月 | 101.26092.0012

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126092.12.0 | 1.1.26100.3000 | 1.463.110.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026年10月 |101.26092.0009

##### バージョン

| リリース バージョン | エンジンバージョンc | 署名バージョン |
| --- | --- | --- |
| 20.126092.9.0 | 1.1.26060.12000 | 1.453.151.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | ウイルス対策: 高ボリュームのファイル アクティビティ時の CPU 使用率を削減。 |
| 全般 | ウイルス対策:サービスの信頼性向上。 |
| 全般 | アンチウイルス: 保護エンジンに接続できない場合を示す正常性レポートを改善。 |
| 全般 | ウイルス対策: 管理者が Microsoft Defender システム拡張機能の管理された構成プロファイルが正しく設定されていることを確認できるように、正常性レポートを追加しました。 |
| 全般 | ウイルス対策:最近のパフォーマンスプロファイルの提案を確認し、Defenderアプリ内で対象となるプロファイルを直接適用または削除してください。 |
| 全般 | デバイス制御:レガシーデバイス制御v1は廃止されました。 |
| 全般 | デバイス制御:デバイス健康報告でBluetooth権限の状態が表示され、管理者がデバイスコントロールの設定が正しくなっているか確認できます。 |
| 全般 | EDR:起動後およびスリープ解除後の認証信頼性向上。 |
| 全般 | EDR: macOS デバイスの分離を改善。 |
| 全般 | GUI: アクセシビリティの向上 |
| 全般 | TVM:標準的なディスプレイ名メタデータを提供しないmacOSアプリケーション向けのソフトウェア在庫報告の改善。 |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026年10月 |101.26082.0012

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126082.12.0 | 1.1.26100.3000 | 1.461.61.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | デバイス制御:デバイス健康報告にBluetooth権限の状態が表示されるようになりました。 |
| 全般 | UI:フォーカスをオープンペインに移し、タブナビゲーションをコントロール内に保持することで、サイドペインのキーボードの使いやすさを向上させました。 |
| 全般 | UI: フィードバック評価コントロールのアクセシビリティが向上し、個々のスターが追加のグループ フォーカス ターゲットなしでフォーカスを受けられるようになった。 |
| 全般 | アンチウイルス: 保護エンジンに接続できない場合を示す正常性レポートを改善。 |
| 全般 | アンチウイルス:まれなサービスクラッシュを防ぐことで信頼性を向上させます。 |
| 全般 | EDR:macOS上でAIエージェントランタイム保護の設定をサポートしました。 |
| 全般 | EDR: 起動後およびスリープ解除後の認証信頼性を向上させるため、ネットワーク接続の回復を待ってからクラウド通信を再開します。 |
| 全般 | バグとパフォーマンスの修正。 |

#### macOS |2026年9月 |101.26072.0017

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126072.17.0 | 1.1.26060.12000 | 1.459.146.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| エンドポイントでの検出と対応 (EDR) | 信頼性と性能の向上。 |
| データ損失防止(DLP)およびデバイス制御 | 信頼性、パフォーマンス、健康報告の向上。 |
| セキュリティ | セキュリティ修正と強化。 |
| 全般 | その他の品質や安定性の向上。 |

#### macOS |2026年8月 |101.26062.0012

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126062.12.0 | 1.1.26060.12000 | 1.457.164.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026年8月 |101.26062.0011

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126062.11.0 | 1.1.26040.3000 | 1.449.26.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| AI のセキュリティ | macOS上で [ローカルAIエージェント発見(プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview) を拡張し、モデルコンテキストプロトコル(MCP)サーバー構成への可視化を可能にしました。 |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### macOS |2026 年 7 月 |101.26062.0009

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126062.9.0 | 1.1.26050.3000 | 1.455.265.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正 |
| 全般 | を使用してネットワーク診断を拡張する `mdatp health --details network_configuration` |

#### macOS |2026 年 7 月 |101.26052.0016

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126052.16.0 | 1.1.26060.12000 | 1.455.47.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | セキュリティと重要な更新プログラム |

#### macOS |2026 年 6 月 |101.26042.0020

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126042.20.0 | 1.1.26040.3000 | 1.453.151.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | セキュリティと重要な更新プログラム |

#### macOS |2026 年 4 月 |101.26032.0016

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126032.16.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026 年 4 月 |4.18.25040.1

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 4.18.25040.1 | 1.1.25030.1 | 1.421.40.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ルート検出 | Microsoft Defenderのネイティブ ルート検出が GA になりました。 |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### macOS |2026 年 4 月 |101.26022.0020

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126022.20.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | 高負荷条件下で応答性と安定性が低下するパフォーマンス低下を解決しました。 |

#### macOS |2026 年 4 月 |101.26022.0018

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126022.18.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | [packaging] macOS &gt;= 14 のみサポート |
| 全般 | CVE-2025-68664/5 LangGrinch (langchain の脆弱性) |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026 年 3 月 |101.26012.0017

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126012.17.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグ修正 |

#### macOS |2026 年 3 月 |101.26012.0015

##### バージョン

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 20.126012.15.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | 一部の Mac で黒い画面が表示される可能性がある epsext クラッシュを修正しました。 |

#### macOS |2026 年 2 月 |101.26012.0012

##### バージョン

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.26012.0012 | 20.126012.12.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | CVE-2025-68664/5 LangGrinch (langchain の脆弱性) |
| 全般 | MDM プロファイルの動作に関連する EDLP パフォーマンスの問題の軽減策 |
| 全般 | デバイス制御 - セキュリティで保護されたデジタル カードの詳細に対するポリシーの条件付き |
| ドキュメント | Microsoft CDN のエンドポイント URL を、Microsoft AutoUpdate (MAU) 製品ドキュメントへの参照に置き換えられました。 詳細については、「 [カスタム チャネルと ManifestServer を使用した更新の制御」を](https://learn.microsoft.com/ja-jp/microsoft-365-apps/mac/mau-configure-organization-specific-updates)参照してください。 必要な URL の完全な一覧については、「[Standard接続 URL」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/standard-device-connectivity-urls-commercial)。 |
| 全般 | バグとパフォーマンスの修正 |

#### macOS |2026 年 2 月 |プラットフォーム: 101.25122.0008

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25122.0008 | 20.125122.8.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

バグとパフォーマンスの修正

#### macOS |2026 年 1 月 |プラットフォーム: 101.25122.0007

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25122.0007 | 20.125122.7.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

バグとパフォーマンスの修正

#### macOS |2026 年 1 月 |プラットフォーム: 101.25122.0006

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25122.0006 | 20.125122.6.0 | 1.1.25100.4000 | 1.439.74.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正。 |

#### macOS |2025 年 12 月 |プラットフォーム: 101.25102.0019

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25102.0019 | 20.125102.19.0 | 1.1.25090.2000 | 1.435.600.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 脆弱性管理 | [CVE-2025-55182 (React2Shell)](https://www.microsoft.com/security/blog/2025/12/15/defending-against-the-cve-2025-55182-react2shell-vulnerability-in-react-server-components/?msockid=30fe85b32a9c6d12269c90ef2e9c6f88) - Microsoft Defender 脆弱性の管理 (MDVM) によって、この脆弱性が影響を受ける可能性のあるデバイスを表示できるようになりました。 |

#### macOS |2025 年 11 月 |プラットフォーム: 101.25102.0016

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25102.0016 | 20.125102.16.0 | 1.1.25090.2000 | 1.435.600.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正。 |

#### macOS |2025 年 10 月 |プラットフォーム: 101.25082.0006

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25082.0006 | 20.125082.6.0 | 1.1.25070.3000 | 1.437.276.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | バグとパフォーマンスの修正。 |

#### macOS |2025 年 9 月 |プラットフォーム: 101.25072.0011

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25072.0011 | 20.125072.11.0 | 1.1.25060.3000 | 1.429.309.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| マルウェアの検出 | 検出タイミングの強化とアーカイブ スキャンの改善。 |
| 診断 | 診断機能とエラー報告の強化。 |
| データ損失防止 (DLP) | エンドポイント DLP のパフォーマンスと診断の向上。 |
| 全般 | バグ修正。 |

#### macOS の既知の問題

- Microsoft Defender for Endpoint は、macOS 上で問題が発生する可能性があります (ビルド 101.26012.0015、Production リング)。 影響を受けるデバイスでは、パフォーマンスの低下、Defender プロセスのクラッシュの繰り返し、スリープから復帰していないデバイスが発生する可能性があります。 この問題を解決するには、次のいずれかの更新プログラムをデプロイします。

    - 修正プログラム (運用): バージョン 101.26012.0017 に更新します。
    - Insider Fast (2602): バージョン 101.26022.0015 に更新します。
- バージョン 2506 (101.25062.0005) では、macOS でのMicrosoft Defender for Endpointのアップグレードが一貫して失敗しました。 その他のバージョンの Defender は影響を受けません。 この問題を解決するには、サポートされている macOS バージョンと macOS 26 のベータ版に対してサポートされている回避策があります。 回避策の手順については、 [こちらを参照してください](https://github.com/microsoft/mdatp-xplat/tree/master/macos/upgrade_from_2506_helper)。
- Apple は、最新の OS 更新プログラムを使用した macOS [Ventura のアップグレード](https://developer.apple.com/documentation/macos-release-notes/macos-13_1-release-notes) と macOS [Sonoma のアップグレード](https://developer.apple.com/documentation/macos-release-notes/macos-14-release-notes) に関する問題を修正しました。 この問題は Defender for Endpoint セキュリティ拡張機能に影響し、完全なディスク アクセスの承認が失われ、Defender for Endpoint が正常に機能する機能に影響を与える可能性があります。
- [macOS Sonoma 14.3.1](https://developer.apple.com/documentation/macos-release-notes/macos-14_3-release-notes) では、Bluetooth デバイスへのアクセスを傍受およびブロックする Defender for Endpoint デバイス コントロールの機能に影響を与えるBluetooth デバイスの処理に変更を加えた。 現時点で推奨される軽減策は、14.3.1 より前のバージョンの macOS を使用する方法です。
- macOS Sequoia (バージョン 15.0) で Network Protection を有効にしている場合は、ネットワーク拡張子 (NetExt) がクラッシュしている可能性があります。 この問題により、エンド ユーザーのネットワーク接続に関する問題が断続的に発生します。 macOS Sequoia バージョン 15.1 以降にアップグレードします。
- macOS Sequoia (バージョン 15.0 - 15.1.1) では、ネイティブ ファイアウォールがアクティブな場合に、アプリケーションからの受信ネットワーク接続に関するプロンプトが表示される場合があります。

    [Image: 受信ネットワーク接続に関するプロンプトを示すスクリーンショット。]

エンド ユーザーが、 `wdavdaemon_enterprise` や `Microsoft Defender Helper`などの macOS プロセスで Defender for Endpoint のプロンプトを表示した場合、エンド ユーザーは [ **拒否** ] オプションを安全に選択できます。 この選択は、Defender for Endpoint の機能には影響しません。 企業は、*受信接続*を許可する[Microsoft Defender](https://support.apple.com/en-ca/guide/deployment/dep8d306275f/web)を追加することもできます。 この問題は、macOS Sequoia 15.2 で修正されています。

### Linux リリース

Linuxの Defender for Endpoint は定期的に更新されます。 セキュリティ修正プログラムは毎月のリリースの一部として含まれていますが、これらのノートには必ずしも別の **セキュリティ パッチ** 項目として一覧表示されるとは限りません。 リリースにセキュリティ関連の更新プログラムが含まれている場合は、この記事の特定のバージョン セクションに更新プログラムが記載されています。

Microsoft セキュリティ更新プログラムの詳細については、 [Microsoft セキュリティ更新プログラム ガイド](https://msrc.microsoft.com/update-guide)を参照してください。

注:

Linux 上のエンドポイントの各Defenderは、9 か月後に自動的に期限切れになります。 期限切れのバージョンは引き続きセキュリティ インテリジェンス更新プログラムを受け取りますが、利用可能なすべての修正プログラムと拡張機能を受け取るために最新バージョンをインストールする必要があります。

クライアントの有効期限を確認するには、次のコマンドを実行します。

`mdatp health --field product_expiration`

>
> この移行中に懸念がある場合やサポートが必要な場合は、サポートにお問い合わせください。

#### Linux の既知の問題

- **プロセススキャン中の断続的な問題**:バージョン `101.26072.0004`では、実行中のプロセスのスキャン中に稀に再起動 `wdavdaemon` ことがあります。 プロセスは自動的に回復し、何の操作も必要ありません。 修正は今後のリリースで提供される予定です。 **解決:**プラットフォームバージョン101.26072.0005以降にアップグレードしてください。

#### Linux |2026年12月 |101.26102.0001

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126102.0001.0 | 1.1.26100.2000 | 1.461.37.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ネットワーク可視化 | アウトバウンド接続イベントには、高度なハンティングで`DeviceNetworkEvents`テーブルの`RemoteUrl`列に宛先ドメイン名が含まれるようになりました。 |
| 脆弱性の管理 | Defender for Endpoint は、Linux デバイス上の Magento オープンソースのインストールを検出するようになりました。 |
| セキュリティ | 監査モードでのタンパー保護は現在一般に利用可能になりました(GA)。 このリリースからは監査モードがデフォルトで有効となり、2026年12月初旬から段階的に展開されます。 |
| バグの修正 | Debian のパッケージアップグレードが中断された際に Defender for Endpoint がアンインストールされる可能性がある問題を修正しました。 |
| 全般 | 信頼性と品質の向上。 |

#### Linux |2026年11月12日 |バージョン101.26091.0003のアップデート:新しいパッケージ依存関係

バージョン 101.26091.0003 以降、Linux 上の Defender for Endpoint パッケージには `iptables` が必要となり、これはデバイス分離で使用されます。 RPMパッケージには `libacl`も必要です。 インストーラースクリプトと Defender 展開ツールは、これらの依存関係を自動的にインストールします。 `rpm`または`dpkg`で直接インストールする場合は、まずこれらの依存関係をインストールしてください。そうでないと、インストールまたはアップグレードが失敗します。 詳細については、「[Linux 上の Microsoft Defender for Endpoint の前提](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)条件」を参照してください。

#### Linux |2026年11月 |101.26101.0000

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126101.0000.0 | 1.1.26090.3000 | 1.459.148.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| セキュリティ | OpenSSLバージョンを3.6.4にアップグレードしました |
| バグの修正 | DefenderポータルでCentOSの不足していたマイナーパッチバージョンを修正しました |
| 全般 | パッケージスキャン時のメモリ使用の最適化 |

#### Linux |2026年10月 |101.26091.0004

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126091.0004.0 | 1.1.26070.5001 | 1.457.364.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 対応プラットフォーム | Azure Linux 4 のサポートが追加されました。 |
| 視程 | TCPソケットバインドテレメトリが追加され、ローカルネットワークアドレスやポートにバインドするプロセスの可視性が向上しました。この機能は今後1か月かけて徐々に顧客に展開されます。 有効化されると、これらのイベントは `DeviceNetworkEvents` テーブルのアドバンスドハンティングで `ActionType` が `ListeningConnectionCreated`に設定されて利用可能になります。 |

#### Linux |2026年10月 |101.26091.0003

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126091.0003.0 | 1.1.26090.3000 | 1.461.35.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| セキュリティ | CVE-2026-9546に対応するため、libcurlをバージョン8.22.0にアップグレードしました。 |
| セキュリティ | 認可チェックを強制し、権限昇格につながる可能性のあるファイルパス操作から保護することで、隔離操作を強化しました。 |

#### Linux |2026年9月 |101.26081.0010

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126081.0010.0 | 1.1.26090.3000 | 1.459.287.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| デバイス ID | クローンされたLinux仮想マシンがソースイメージのマシン識別子を保持し、複数のエンドポイントが同じMicrosoft Defender for EndpointデバイスIDで表示される問題を修正しました。各クローンエンドポイントは一意のデバイスとして正しく識別されます。 |
| バグの修正 | SSE4.1 をサポートしていないプロセッサを搭載したシステムで発生する `SIGILL` のクラッシュを修正しました。 |
| 全般 | 信頼性と品質の向上。 |

#### Linux |2026年9月 |101.26072.0005

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126072.0005.0 | 1.1.26070.5001 | 1.459.239.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| セキュリティ | [メモリスキャン(プレビュー)は](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint#september-2026) 、既知の悪意ある行動やメモリ上に残る脅威を検出するためのプロセスメモリスキャンを追加し、インメモリ攻撃からの保護を強化します。 |
| プラットフォーム サポート | Ubuntu 26.04、openSUSE Leap 16、Fedora 44のサポートを追加しました。 |
| 全般 | 信頼性と品質の向上。 |
| バグの修正 | 実行中のプロセスをスキャン中に `wdavdaemon` プロセスが稀に再起動する問題を修正しました。 |
| 脆弱性管理 | Microsoft Defender 脆弱性の管理(MDVM)はLinux上の脆弱性検出機能を拡大し、Node.js、Python、Javaの重要なサードパーティソフトウェアライブラリをカバーし、一般的に使われるソフトウェアコンポーネントの脆弱性をより明確に把握しています。 |

#### Linux |2026年8月 |101.26062.0007

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126052.0012.0 | 1.1.26040.3001 | 1.449.136.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| バグの修正 | オンデマンドのアンチウイルススキャン(クイック、フル、カスタム)が予想より時間がかかったり、特定の環境で反応がなかったりする問題を解決しました。 スキャン中は防護能力に影響を受けなかった。 |
| セキュリティ | 新規インストールやアップグレードでは、エンジン署名認証がデフォルトで有効化されています。 Defender for Endpointはエンジンのデジタル署名を読み込む前に検証し、検証に失敗したエンジンは読み込みません。 レガシーエンジンのシグネチャ検証設定は推奨されていません。 |
| セキュリティ | CVE-2026-7168に対応するため、libcurlをバージョン8.20.0にアップグレードしました。 |
| 視程 | デバイスをオフボード後に `mdatp health` ステータスが誤って正常と表示される問題を解決しました。 |
| 全般 | 信頼性と品質の向上。 |
| 構成 | スケジュールされたアンチウイルススキャン(GA):顧客はDefender Portalを通じて、管理されたJSONとポリシー設定を使ってLinux上でアンチウイルススキャンを集中的にスケジュールできます。 詳細については、「[AV スキャンのスケジュール」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux)を参照してください。 |

#### Linux |2026 年 7 月 |101.26052.0012

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126052.0012.0 | 1.1.26040.3001 | 1.449.136.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 視程 | **ウイルス対策の適用の可視性が向上しました。**`mdatp health` コマンドには、ウイルス対策が`antivirus_enforcement_level`、`real_time`、`passive`、または`on_demand`モードで実行されているかどうかを示す新しい`audit` フィールドが含まれるようになりました。 これにより、管理者は追加のチェックを行うことなく、デバイス保護の状態をすばやく確認できます。 |
| 視程 | **より正確で有益な接続テスト。** 接続テストでは、サポートされている x64 および ARM64 プラットフォームでオフライン セキュリティ インテリジェンス更新プログラムに使用されるのと同じ更新パスが検証され、チェックが失敗したときにインライン診断 (エラーの種類、影響を受ける機能、プロキシ検出状態) が表示されるようになりました。 誤った失敗判定を引き起こす可能性のあった URL 検証の不一致を修正しました。 |
| バグの修正 | 101.26042.x に更新できなかった FIPS 対応 RHEL 8/9 デバイスが正常にインストールされるようになりました。 |
| バグの修正 | WordPress Core のインストールが Linux デバイス ソフトウェア インベントリに反映されない問題を修正しました。 |

#### Linux |2026 年 6 月 |101.26042.0011

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126042.0011.0 | 1.1.26040.3001 | 1.449.136.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 解決されたビルドのイシュー | このリリースには、アップグレードまたは再インストールのシナリオの後にシステムの再起動後に Linux 上のMicrosoft Defender for Endpointが無効になる可能性がある、以前に報告された問題の修正プログラムが含まれています。 影響を受けるプラットフォームビルド 101.26042.0000–101.26042.0009。 影響を受けるビルドまたはサポートされている以前のバージョンを実行しているお客様は、101.26042.0011 に直接アップグレードして修正プログラムを受け取ることができます。 詳細については、Linux の既知の問題 に関するドキュメントを参照してください。 |
| 視程 | セキュリティ イベントでのユーザー属性の向上: [ファイル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicefileevents-table)、 [プロセス](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceprocessevents-table)、 [ネットワーク](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkevents-table) のセキュリティ イベントには、sudo または root の下でアクションが実行された場合でも、元のログイン ユーザーの ID が含まれるようになりました。 この情報は Advanced Hunting で公開されているため、昇格されたアクションを実際のユーザーのセッションに簡単にトレースして、インサイダーの脅威の検出と調査を強化できます。 古いリモート IP データが異なるログイン イベントの種類で再利用されないようにすることで、ログイン イベントの精度が向上しました。 |
| 構成 | - オフライン セキュリティ インテリジェンス更新プログラム (GA): お客様は、Defender ポータルでセキュリティ設定管理ポリシーを使用して、Linuxのオフライン セキュリティ インテリジェンス更新プログラムを構成できるようになりました。 詳細については、「[オフライン SIU 更新プログラムの構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-support-offline-security-intelligence-update?tabs=portal)」を参照してください。- スケジュールされたウイルス対策スキャン (パブリック プレビュー): お客様は、Defender ポータルを使用して、マネージド JSON とポリシー設定を使用して、Linuxでウイルス対策スキャンを一元的にスケジュールできます。 詳細については、「[AV スキャンのスケジュール」](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans-linux)を参照してください。 |
| プラットフォーム サポート | Fedora 43、RockyLinux 10、AlmaLinux 10、SUSE Linux Enterprise Server 16 などの新しい Linux ディストリビューションのパッケージ発行サポートを追加しました |
| Performance | 脅威の修復の高速化: マルウェアがより迅速に検疫およびクリーンアップされ、脅威が検出されたときの応答時間が短縮されました。 |
| 安定性 | このリリースには、EDR SDK の更新プログラムと安定性の向上が含まれており、Defender エージェントは継続的な保護を使用してより確実に実行できます。 |

#### Linux |2026 年 4 月 |101.26032.0000

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126032.0000.0 | 1.1.26010.1004 | 1.445.617.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 視程 | Linuxカーネル モジュール (.ko) ファイル アクティビティの可視性を拡張しました (作成、名前の変更、削除など)。 |
| 構成 | オフライン セキュリティ インテリジェンスの更新プログラムは、構成された更新間隔ごとに最大 1 回実行されるようになりました。これにより、クラウドベースの更新プログラムは変更されず、サービスの再起動中の冗長ダウンロードが減ります。 |
| バグ修正 | 一部の RHEL ベースのLinux システムでのアップグレードに影響する SELinux ポリシー クリーンアップの問題を解決しました。 バージョン 101.26032.0000 にアップグレードすると、お客様が定義したポリシーを維持しながら、従来の SELinux モジュールを安全に削除できます。 |

#### Linux |2026 年 3 月 24 日 |更新: リリース後の修正

2026 年 1 月のリリースで、/dev/watchdog デバイスをリアルタイムでスキャンすると、ハードウェア ウォッチドッグが有効になっているシステムで予期しないシステム再起動がトリガーされる問題を修正しました。 詳細については、「Linux |2026 年 1 月 |プラットフォーム: 101.25102.0005。

#### Linux |2026 年 3 月 |101.26021.0002

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126021.0002.0 | 1.1.26010.1003 | 1.445.553.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| パフォーマンスと安定性 | 持続的で高スループットのワークロードでのエージェントのパフォーマンスと安定性が向上しました。 |

#### Linux |2026 年 3 月 |101.26012.0007

##### リリースの詳細

| リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- |
| 30.126012.0007.0 | 1.1.25110.3002 | 1.443.508.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 脆弱性検出 | システム、ユーザー、仮想環境間の脆弱性検出を改善し、CVE-2025-68664/5 LangGrinch (ラングチェーンの脆弱性) のカバレッジを拡大することで、Python ワークロードのLinuxセキュリティ カバレッジを強化しました。 |
| 全般 | バグとパフォーマンスの修正。  リアルタイム保護統計の収集が、パフォーマンスの最適化として既定で無効になりました。`mdatp config real-time-protection-statistics --value enabled`を使用した診断に必要なときにオンデマンドで有効にします。 |

##### 既知の問題

##### バージョン 101.26042.0000 – 101.26042.0009 で問題が見つかりました

バージョン [101.26042.0000 ~ 101.26042.0009](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#linux--june-2026--101260420009) で問題が見つかりました。アップグレードおよび再起動された一部のデバイスでDefender サービスが無効になる可能性があります。 サポートされているすべての Linux オペレーティング システムについて、影響を受けるバージョンが実稼働チャネルから削除され、インストールできなくなります。

Defender for Cloudで Defender for Servers (プラン 1 または 2) を使用し、MDE 統合を有効にしている場合は、MDE の自動更新が行われます。Linux 拡張機能は既定で有効になっています。つまり、影響を受けるバージョンをマシンが自動的に受け取っている可能性があります。 影響を受けるバージョンがインストールされている場合、修復手順が実行されるまで、再起動されたデバイスのアクティブな保護に問題が影響を与える可能性があります。

**解決方法:**

- まだアップグレードしていない場合は、ビルド バージョン 101.26042.0011 にアップグレードすることをお勧めします。

##### FIPS 対応 RHEL 8/9 デバイスで更新が失敗する可能性がある

FipS モードが有効になっている Red Hat Enterprise Linux (RHEL) 8 または 9 を実行している一部のデバイスが Linux プラットフォーム バージョン 101.26042.x にMicrosoft Defender for Endpointをインストールできない可能性がある問題を調査しています。

**影響**

影響を受けるデバイスは、プラットフォームの更新プログラムを完了できず、修正されたパッケージが利用可能になるまで、以前にインストールされたプラットフォーム バージョンのままである可能性があります。

**現在の状況**

プラットフォーム バージョン 101.26052.0011 以降で修正されました。 この問題の影響を受けた FIPS 対応 RHEL 8/9 デバイスは、101.26052.0011 以降に正常にインストール/更新できるようになりました。

#### Linux |2026 年 2 月 |101.25122.0004

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25122.0004 | 20.125122.0004 | 1.1.25110.3002 | 1.443.508.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ネットワーク構成 | Linux エンドポイントで Defender がクラウドから内部構成を受信できるようにするには、次の URL を許可する必要があります。商用のお客様の場合:`https://config.edge.skype.com/config/v1` (既定値)**注**: この URL の "skype" 文字列は、従来の成果物であり、Skype とは無関係であり、下位互換性のみを目的として保持されます。DoD のお客様の場合:`https://config.ecs.dod.teams.microsoft.us/config/v1`GCC High のお客様:`https://config.ecs.gov.teams.microsoft.us/config/v1`GCC Mod のお客様:`https://gccmod.ecs.office.com/config/v1`**注**:- 許可する必要がある URL は、テナントの種類に基づいています (これらの URL をすべて許可する必要はありません)。- `skype`/`teams`/`office` を含む URL は共有 URL であり、これらの製品の実際の使用には関連しません。Linux サーバー エンドポイントがアクセスできる必要があるすべての URL については、次を参照してください。 - [Microsoft Defender for Endpoint の簡素化された接続 URL - 商用向け](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial) (商用のお客様向け) - [Microsoft Defender for Endpoint の簡素化された接続 URL - 米国政府環境](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-gov) (米国政府のお客様)。 |
| アイデンティティ | 存在しないユーザーを含むログイン イベントに対して、ユーザー名情報が保持されるようになりました。 |
| 診断 | ログ ファイルのアクセス許可の検証ロジックが強化され、より正確な `mdatp health` 状態レポートが提供されます。 |

#### Linux |2026 年 1 月 |プラットフォーム: 101.25102.0005

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25102.0005 | 30.125102.0005.0 | 1.1.25090.6000 | 1.439.338.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 脆弱性検出 | テレメトリの改善を通じて、React コンポーネントの脆弱性検出が強化されました。 この機能には、識別 [(CVE-2025-55182) の](https://github.com/advisories/GHSA-fv66-9v8q-g76r)サポートが含まれており、React ベースのアプリケーションに対してより包括的なセキュリティ カバレッジを提供します。 |
| エージェントの最適化 | telemetryd\_v2への依存関係を削除することで、エージェント プロセスの処理が合理化され、より効率的で一貫性のあるテレメトリ収集が可能になりました。 この変更はビルド 101.24062.0001 以降に適用され、機能、データ収集、または顧客の構成には影響しません。 すべての機能はそのまま残り、顧客の操作は必要ありません。 |
| プラットフォーム サポート | Debian 13 のサポートを追加しました。 |
| 重要な修正 | /dev/watchdog をスキャンすると、ウォッチドッグが有効になっているLinuxシステムで予期しないシステム再起動がトリガーされる問題を修正しました。 |

#### Linux |2025 年 12 月 |プラットフォーム: 101.25092.0005

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25092.0005 | 30.125092.0005.0 | 1.1.25090.4000 | 1.437.18.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 脆弱性検出 | より深いコンポーネント分析と強化されたテレメトリを使用して、脆弱なReact コンポーネントの脆弱性検出を強化しました。 これには、識別 [(CVE-2025-55182) の](https://github.com/advisories/GHSA-fv66-9v8q-g76r)サポートが含まれており、React ベースのアプリケーションに対してより完全なセキュリティ カバレッジが提供されます。 |

#### Linux |2025 年 12 月 |プラットフォーム: 101.25092.0002

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25092.0002 | 30.125092.0002.0 | 1.1.25090.4000 | 1.437.18.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 重要な修正 | すべてのエンドポイントが一意のデバイスとして正確に識別されるように、マシン識別子に関連する重要な修正が含まれています。 |

#### Linux |2025 年 11 月 |プラットフォーム: 101.25102.0003

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25102.0003 | 30.125102.0003.0 | 1.1.25090.6000 | 1.439.338.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ライブラリの更新 | Openssl ライブラリがバージョン 3.6.0 にアップグレードされました |
| ライブラリの更新 | Libcurl ライブラリがバージョン 8.16.0 にアップグレードされました |
| エンジンの更新 | 既定のエンジン バージョンが 1.1.25090.6000 に更新され、既定の署名バージョンが 1.439.338.0 に更新されるようになりました。 |

#### Linux |2025 年 10 月 |プラットフォーム: 101.25092.0001

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25092.0001 | 30.125092.0001.0 | 1.1.25090.6000 | 1.439.558.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| プラットフォーム サポート | RHEL 10 のサポートを追加しました。 |
| エンジンの回復性 | 自動エラー復旧によるエンジンの回復性が強化され、過剰なログ記録を防ぎ、ダウンタイムを最小限に抑えて全体的な信頼性を向上させます。 |
| 全般 | その他の品質と安定性の修正。 |

#### Linux |2025 年 9 月 |プラットフォーム: 101.25082.0003 (ビルド 1)

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25082.0003 | 30.125082.0003.0 | 1.1.25070.4000 | 1.435.242.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 脆弱性検出 | AI ワークフローとエージェントを構築するためのオープンソースの Python フレームワークである Langflow の脆弱性検出が、高度なテレメトリと Python パッケージ スキャンを使用した動的検出によって強化されるようになりました。 この機能には、CVSS スコアが 9.8 の CVE-2025-3248 の検出が含まれます。 |
| 診断 | クライアント アナライザーがMDE パッケージ内に直接バンドルされ、個別のダウンロードが不要になりました。 バイナリバージョンと Python バージョンの両方が既定で含まれており、/opt/microsoft/mdatp/tools/client\_analyzer/にあります。 |
| 全般 | その他の品質と安定性の修正。 |

#### Linux |2025 年 9 月 |プラットフォーム: 101.25072.0003 (ビルド 2)

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25072.0003 | 30.125072.0003.0 | 1.1.25060.4000 | 1.431.4.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| デバイスの管理 | 各オンボーディング済みデバイスで一意のマシン識別子を生成できるよう修正しました—特に Golden イメージ経由で Microsoft Defender を展開する際に有用です。 |
| 全般 | その他の安定性の強化とバグ修正。 |

#### Linux |2025 年 8 月 |プラットフォーム: 101.25062.0003

##### リリースの詳細

| プラットフォームのバージョン | リリース バージョン | エンジンのバージョン | 署名バージョン |
| --- | --- | --- | --- |
| 101.25062.0003 | 30.125062.0003.0 | 1.1.25040.4000 | 1.429.442.0 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| インストール | Linuxの Defender for Endpoint で、カスタムの場所 (プレビュー) へのインストールがサポートされるようになりました。 この機能のサポートがインストーラー スクリプトに追加されています。 |
| セキュリティ | `mdatp threat quarantine add` コマンドにスーパーユーザー (ルート) 特権が必要になりました。 |
| 構成 | Defender for Endpoint を停止せずにカスタム定義パスを更新できるようになりました。これにより、運用効率が向上し、ダウンタイムが短縮されます。 |
| 互換性 | fapolicyd と共にLinuxでの Defender for Endpoint の実行が RHEL および Fedora ベースのディストリビューションでサポートされるようになりました。これにより、ウイルス対策と EDR の両方の機能が競合することなく動作できるようになりました。 |
| 全般 | その他の安定性の強化とバグ修正。 |

### Android リリース

[Android UX の機能強化](https://learn.microsoft.com/ja-jp/defender-endpoint/android-new-ux)の完全な一覧を参照してください。

#### Android | 2026年12月 | プラットフォーム: 1.0.9603.0104

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9603.0104 | 2026年12月9日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| バグの修正 | 1. 位置情報許可が付与されない場合の信頼済みWi-Fi/証明書管理を修正しました。 2. オプション権限に対する誤った「デバイスリスク」通知を修正しました。 3. インターネットが利用できない場合に現在のネットワーク(SSID/BSSID)を表示する Wi-Fi 詳細を修正しました。 4. Android 版 Microsoft Defender で繰り返しサインイン指示が表示されていた問題を修正しました。 5. マルウェアスキャンが%0のまま停滞し、スキャン進行が妨げられる問題を修正しました。 |

#### Android |2026年11月 |プラットフォーム: 1.0.9511.0102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9511.0102 | 2026年11月13日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |
| ネットワーク保護 | Androidの「近隣デバイス」権限のサポートを追加し、この権限を付与したユーザーは wi-fi 脅威検出の恩恵を受けられるようにすることで、Android上のネットワーク保護が改善されました。 |

#### Android | 2026年10月 | プラットフォーム: 1.0.9428.0102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9428.0102 | 2026年10月30日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 軽微なアプリクラッシュの修正も含みます。これはアプリの初期化時に並列プロセス間の競合条件が原因でした。 これは発生確率が極めて低いクラッシュであり、デバイスの 0.02 ％で発生する場合があります。 アクセシビリティ権限に関するUIのバグが修正されました:コードの誤った処理により、アクセシビリティダイアログがオンボーディングフローで2回表示されていました。 |
| 接続状況の更新 | ネットワーク保護通知があれば、Wi‑Fiの問題数が増加する原因となるネットワーク変更のたびに更新されます。 従来の動作では、ネットワーク変更時に通知が更新されず、デバイスの現在のネットワーク状態についてユーザーに誤った情報が表示されていました。 |

#### Android |2026年10月 |プラットフォーム: 1.0.9406.0102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9406.0102 | 2026年10月23日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 共有デバイス管理 | 共有デバイスの管理構成として **[プレビュー]サイレントランニングモード** を追加しました。 管理者は `SilentRunMode` を使って設定を有効に(`1`)または無効化(`0`、デフォルト)することができます。 |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |
| 接続状況の更新 | 必要なMicrosoft Defender for EndpointのURLがファイアウォールおよびプロキシサーバーを通じて許可されているか確認し、デバイスのオンボーディングと継続的な運用をサポートします。 必要なURLのリストについては [標準デバイス接続URL](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd#standard-device-connectivity-urls) を参照してください。 |

#### Android |2026年9月 |プラットフォーム: 1.0.9330.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9330.0101 | 2026年9月30日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026年9月 |プラットフォーム: 1.0.9309.0102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9309.0102 | 2026 年 9 月 11 日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 機能拡張 | コンプライアンスフロー中は、ユーザーがDefenderにオンボーディングした後、自動的に会社ポータルへ戻ります。 ウェブ保護のトグルやフィードバックフォームでのアクセシビリティ体験が向上しました。 動的プレビューリングおよび非apkスキャン機能のために、管理者ポータルの管理者設定文字列から「[Preview]」タグを削除しました。 |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026年8月 |プラットフォーム: 1.0.9228.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9228.0101 | 2026年8月31日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 機能拡張 | トークン期限切れのブローカー失敗時に不要なインタラクティブ認証プロンプトを抑制することで認証耐性を向上させました。 プラットフォーム互換性とコンプライアンスのために更新されたターゲットSDKとともにAndroid 17のサポートを追加しました。 |
| 非推奨 | GPコンソール内の以下のトラックを非推奨します: 1. エンタープライズ・セルフホスト(閉鎖テストトラック) 2. プライベートプレビュー(クローズドテストトラック) |

#### Android |2026年8月 |プラットフォーム: 1.0.9212.0102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9212.0102 | 2026年8月20日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 機能拡張 | マルウェア保護カードは最新のスキャン時間を示し、デバイスの保護状況を一目で確認しやすくなっています。 |

#### Android |2026年8月 |プラットフォーム: 1.0.9129.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9129.0101 | 2026年8月11日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 7 月 |プラットフォーム: 1.0.9107.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9107.0101 | 2026 年 7 月 21 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 6 月 |プラットフォーム: 1.0.9029.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9029.0101 | 2026 年 6 月 30 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 6 月 |プラットフォーム: 1.0.9014.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9014.0101 | 2026 年 6 月 19 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 6 月 |プラットフォーム: 1.0.9003.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.9003.0101 | 2026 年 6 月 8 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 機能拡張 | [このネットワークを信頼する] オプションは、セキュリティで保護されていないネットワークにのみ適用できるようになりました。 不審/不正なネットワークをユーザーが信頼することはできません。 |
| 修正 | デバイスで Wi-Fi がオフになっている場合、脅威 Wi-Fi スキャンする場合は、[スキャンの実行] ボタンが無効になります |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 5 月 |プラットフォーム: 1.0.8913.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8913.0101 | 2026 年 5 月 18 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 機能拡張 | Android マルウェア スキャンでは、インストールされているアプリの既存のサポートと共に、システム アプリが対象になりました。 |
| 全般 | パフォーマンスの向上と一般的なバグ修正。 |

#### Android |2026 年 4 月 |プラットフォーム: 1.0.8805.0103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8805.0103 | 2025 年 4 月 7 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 12 月 |プラットフォーム: 1.0.8412.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8412.0101 | 2025 年 12 月 15 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 12 月 |プラットフォーム: 1.0.8321.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8321.0101 | 2025 年 12 月 2 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ルート検出 | Microsoft Defenderのネイティブ ルート検出が GA になりました。 |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 11 月 |プラットフォーム: 1.0.8315.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8315.0101 | 2025 年 11 月 17 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ルート検出 | Microsoft Defenderのネイティブ ルート検出がプレビュー段階になりました。 |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 11 月 |プラットフォーム: 1.0.8303.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8303.0101 | 2025 年 11 月 4 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ユーザー エクスペリエンス | ユーザー フィードバック エクスペリエンスが向上し、Defender アプリの横モード UI サポートが追加されました。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-endpoint/android-new-ux#november-2025) |
| テレメトリ | テレメトリ機能を使用して、アプリのパフォーマンス監視を向上させ、横モードや無効な認証試行などの特定のシナリオを検出します。 |
| 構成 | Intune のアプリ構成で 'Control Feedback Sending' キーが無効（0 に設定）になっているにもかかわらず、Defender アプリでフィードバック送信が無効化されない不具合を修正しました。 |

#### Android |2025 年 10 月 |プラットフォーム: 1.0.8217.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8217.0101 | 2025 年 10 月 28 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ユーザー インターフェイス | 新しいアイコンで Defender アプリを更新しました。 |

#### Android |2025 年 10 月 |プラットフォーム: 1.0.8201.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8201.0101 | 2025 年 10 月 2 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ユーザー エクスペリエンス | オンボード画面の UX エクスペリエンスが向上しました。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-endpoint/android-new-ux#october-2025) |
| グローバル セキュリティで保護されたアクセス | Android での Kerberos SSO のサポート (GA): グローバル セキュリティで保護されたアクセス権を持つ Android デバイス上のユーザーに対する Kerberos SSO エクスペリエンスがサポートされるようになりました。 ユーザーは、サード パーティの SSO クライアントをインストールして構成する必要があります。 |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 9 月 |プラットフォーム: 1.0.8102.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8102.0101 | 2025 年 9 月 4 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 認証 | 共有デバイス モードのサインイン ループの問題を解決しました。 ユーザーがモバイルで Defender for Endpoint をサポートしていない共有デバイスにサインインしようとすると、ユーザーはサインイン ページにリダイレクトされます。 |
| アクセシビリティ | その他のアクセシビリティバグの修正とパフォーマンスの向上。 |

#### Android |2025 年 8 月 |プラットフォーム: 1.0.8018.0103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.8018.0103 | 2025 年 8 月 19 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 全般 | パフォーマンスの向上とバグ修正。 |

#### Android |2025 年 7 月 |プラットフォーム: 1.0.7901.0101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.0.7901.0101 | 2025 年 7 月 10 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| ユーザー エクスペリエンス | ホーム ページとタイル画面の UX 改善。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-endpoint/android-new-ux#march-2025) |

### iOS リリース

最新の UX の機能強化については、「 [iOS UX の機能強化](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-new-ux)」を参照してください。

#### iOS |2026年11月 |プラットフォームバージョン: 1.1.83250101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.83250101 | 2026年11月30日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| バグの修正 | ロード中にThird-Party Noticesを繰り返しタップすると複数の画面が開く問題を修正しました。 |

#### iOS |2026年11月 |プラットフォームバージョン: 1.1.83150101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.83150101 | 2026年11月18日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026年11月 |プラットフォームバージョン:1.1.82260102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.82260102 | 2026年11月3日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| Connectivity | 遅いまたは低帯域幅のネットワーク上でリダイレクトされたネットワーク接続の信頼性を向上させ、より一貫した接続体験を実現しています。 |
| ローカリゼーション | 対応言語間でオプションとその説明をより明確にするため、高度な診断設定用の翻訳を更新しました。 |

#### iOS |2026年10月 |プラットフォームバージョン: 1.1.82230103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.82230103 | 2026年10月24日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |
| 接続状況の更新 | 必要なMicrosoft Defender for EndpointのURLがファイアウォールおよびプロキシサーバーを通じて許可されているか確認し、デバイスのオンボーディングと継続的な運用をサポートします。 必要なURLのリストについては [標準デバイス接続URL](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd#standard-device-connectivity-urls) を参照してください。 |

#### iOS |2026年9月 |プラットフォームバージョン: 1.1.81160103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.81160103 | 2026年9月24日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026年9月 |プラットフォームバージョン: 1.1.81140101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.81140101 | 2026年9月15日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026年9月 |プラットフォームバージョン:1.1.81120108

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.81120108 | 2026年9月14日 |

##### 改良と新機能

| 機能領域 | 概要の更新 |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026年9月 |プラットフォームバージョン:1.1.80270104

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.80270104 | 2026年9月7日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| [機能強化] | iOS 27のサポートを追加・強化。 |
| バグ修正と改善 | iOS 27のフィードバックフローのUIバグを修正しました。 GSAの方針にチャンネルやルールがなければ、GSAタイルは表示されません。 |

#### iOS |2026年8月 |プラットフォームバージョン:1.1.80120102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.80120102 | 2026年8月20日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 新機能と機能強化 | Dynamic Preview Rings機能を導入し、組織がターゲットユーザー群を対象に新しいMicrosoft Defender for Endpointのモバイル機能を安全に評価し、その後環境全体に展開を拡大できるようにします。 詳細[はこちらで](https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-dynamic-preview-rings-configure)読むことができます |
| セキュリティ更新プログラム | アプリ内のOSアップデート推奨は廃止し、MAM / MDMポリシーによる強制に切り替えました |

#### iOS |2026年8月 |プラットフォームバージョン:1.1.79210103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.79210103 | 2026年8月4日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026 年 7 月 |プラットフォーム バージョン: 1.1.79080103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.79080103 | 2026 年 7 月 20 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026 年 7 月 |プラットフォーム バージョン: 1.1.78290102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.78290102 | 2026 年 7 月 3 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |
| 特徴 | コンプライアンス フローの改善。 |

#### iOS |2026 年 6 月 |プラットフォーム バージョン: 1.1.78020101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.78020101 | 2026 年 6 月 11 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026 年 6 月 |プラットフォーム バージョン: 1.1.77280101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.77280101 | 2026 年 6 月 1 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 機能拡張 | [このネットワークを信頼する] オプションは、セキュリティで保護されていないネットワークにのみ適用できるようになりました。 不審/不正なネットワークをユーザーが信頼することはできません。 |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |

#### iOS |2026 年 5 月 |プラットフォーム バージョン: 1.1.77130101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.77130101 | 2026 年 5 月 15 日 |

##### 改良と新機能

| **機能領域** | **更新の概要** |
| --- | --- |
| 修正 | コントロール フィルターの予期しないハングを修正しました。 |
| 改善 | パフォーマンスの向上と一般的なバグ修正。 |
| テレメトリ | オンボーディング イベント向けに強化されたテレメトリ。 |

#### iOS |2025 年 11 月 |プラットフォーム: 1.1.70290103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.70290103 | 2025 年 11 月 6 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| テレメトリ & ユーザー フィードバック | 改善されたユーザー フィードバック エクスペリエンス: 詳細については、「 [主な変更 - 2025 年 11 月](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-new-ux#key-changes---november-2025) 」を参照してください。 Defender アプリの横モード UI のサポートを追加しました。 アプリのパフォーマンス監視を向上させ、横モードや無効な認証試行などの特定のシナリオを検出するためのテレメトリ機能を追加しました。 |

#### iOS |2025 年 10 月 |プラットフォーム: 1.1.70230101、1.1.69250104

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.70230101 | 2025 年 10 月 26 日 |
| 1.1.69250104 | 2025 年 10 月 7 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| コンプライアンス & UX | iOS/iPadOS でのコンプライアンス エクスペリエンスへの復帰を簡略化しました。 詳細については、 [ブログ](https://techcommunity.microsoft.com/blog/intunecustomersuccess/simplifying-compliance-remediation-with-microsoft-intune-and-defender-on-iosipad/4465293) を参照してください。 新しいアイコンで Defender アプリを更新しました。 |
| Kerberos SSO & パフォーマンス | iOS でのグローバル Secure Access Kerberos SSO のサポート (プレビュー): グローバル セキュア アクセスを使用した iOS デバイス上のユーザーに対する Kerberos SSO エクスペリエンスがサポートされるようになりました。 iOS では、プロファイルを作成して展開します。 [「シングル サインオン アプリ拡張機能」を](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/ios-device-features-settings)参照してください。 パフォーマンスの向上とバグの修正。 |

#### iOS |2025 年 9 月 |プラットフォーム: 1.1.68200103

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.68200103 | 2025 年 9 月 4 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| セキュリティで保護された Web ゲートウェイ | [グローバル セキュア アクセス インターネット プロファイル iOS のサポート](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-install-ios-client) (プレビュー) - 組織は、ID ベースの Secure Web Gateway を使用してインターネットと SaaS アプリへのアクセスを保護し、iPhone と iPad からの脅威、安全でないコンテンツ、悪意のあるトラフィックをブロックできるようにします。 |

#### iOS |2025 年 8 月 |プラットフォーム: 1.1.68140102

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.68140102 | 2025 年 8 月 19 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| 通知とパフォーマンス | ハートビート信号が確実に送信されるようにプッシュ通知のバグを修正しました。 パフォーマンスの向上とバグ修正。 |

#### iOS |2025 年 7 月 |プラットフォーム: 1.1.67040101

##### リリースの詳細

| プラットフォームのバージョン | リリース日 |
| --- | --- |
| 1.1.67040101 | 2025 年 7 月 8 日 |

##### 改良と新機能

| 機能領域 | 更新の概要 |
| --- | --- |
| UX | UX の向上。 詳細については、「 [iOS UX エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-new-ux)」を参照してください。 |

### Microsoft Defender ウイルス対策のリリース

Microsoft Defenderウイルス対策の更新プログラムの詳細については、「[ウイルス対策セキュリティ インテリジェンス製品の更新プログラムとサポートMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

#### Windows アンチウイルス |2026年11月 |プラットフォーム 4.18.26110.10 |エンジン 1.1.26110.12

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26110.10 | 2026 年 12 月 14 日 |
| エンジン | 1.1.26110.12 | 2026年12月27日 |
| セキュリティ インテリジェンス^1^ | 1.469.1.0 | 2026年12月27日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- フルキャッチアップスキャンが無効でクイックキャッチアップスキャンが有効のままの場合のキャッチアップスキャンロジックを修正します。
- 認証局の更新後に発生していた有効な証明書許可インジケーターの障害を修正しました。
- 攻撃Surface削減警告の解除に管理者が設定可能な承認要件を追加しました。
- 標準ユーザーがAttack Surface Reductionの警告のブロックを解除できる設定(`AttackSurfaceReductionRequireAdminToUnblock`)を追加しました。 デフォルトは管理者権限のままです。
- エンジンのネットワークリソースプラグインによって増幅された過剰な同期AMSIクラウドクエリに対応しました。
- 管理対象デバイスのセキュリティインテリジェンス更新後に一時的にアンチウイルス除外が消えてしまう問題を修正しました。
- 初期起動時に制御されたフォルダーアクセスでアプリケーションを評価する際の誤ったブロックを軽減しました。
- トラブルシューティングモードの1日制限がシステムクロックを後退させた後にリセットされない問題を修正しました。
- グループポリシー刷新時のデバイスコントロールポリシーの保持および回復が改善されました。
- 過大なネットワーク通知によって繰り返し再処理が発生する問題を修正しました。
- 管理者認証情報を使ったオーバーザショルダーUAC昇格後のASR警告モードの障害解除を修正しました。
- ポータルで監査とブロックを区別できなくなったAI保護アクションの詳細が欠落していた問題を修正しました。
- 組織で設定された地理的範囲外に接続していた Defender Antivirus の構成サービスのフォールバックを修正しました。
- Device Control は、[ドキュメントに記載された XML ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#define-device-control-groups-in-group-policy)のルート要素（`PolicyGroups` および `PolicyRules`）を適用するようになりました。誤った形式のポリシーを使用しているお客様は、構成を更新する必要があります。
- Defenderがパッシブモードにあったときに、DLPポリシーがChromeの貼り付け操作をブロックしなかった問題を修正しました。

#### Windowsアンチウイルス |2026年10月 |プラットフォーム 4.18.26100.4 |エンジン 1.1.26100.4

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26100.4 | 2026 年 10 月 27 日 |
| エンジン | 1.1.26100.4 | 2026 年 10 月 27 日 |
| セキュリティ インテリジェンス^1^ | 1.463.1.0 | 2026 年 10 月 27 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

#### 改良と新機能

- Windowsイメージアーカイブ(WIM)の繰り返しの解凍を避けることで、フルスキャン時のCPU使用率を削減しました。
- Defender for Endpoint Security 設定管理で設定したデバイスを管理デバイスとして認識します。
- Microsoft Defenderクリップボード保護の展開完了 - DefenderSessionHelper.exe。

#### Windowsアンチウイルス |2026年9月 |プラットフォーム 4.18.26090.9 |エンジン 1.1.26090.9

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26090.9 | 2026 年 10 月 12 日 |
| エンジン | 1.1.26090.9 | 2026 年 10 月 12 日 |
| セキュリティ インテリジェンス^1^ | 1.461.1.0 | 2026 年 10 月 12 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

#### 改良と新機能

- デバイスの確定済みライセンス レベルが変更された際に、保護エンジンを自動的に更新する機能を追加しました。
- すべての後続アップデートをブロックする可能性のあるセキュリティインテリジェンスアップデートワーカーが停止していた問題を修正しました。
- プラットフォーム更新後にDisableBmNetworkSensor = 1のままになる可能性のあるアップデート設定の問題を解決しました。
- PowerShellのconfiguration-protectionプロパティをControlledConfigurationStateからConfigurationProtectionに改名しました。
- キャッシュされた設定を更新ライフサイクル全体で保持するため、シグネチャ更新中も機能制御キャッシュを保持しました。
- Attack Surface Reductionルールの経路正規化処理の改善。
- 複数のポリシーが同じルールを対象とする場合に、攻撃面の縮小の除外が削除される不具合を修正しました。

#### Windows アンチウイルス |2026年8月-2日 |プラットフォーム 4.18.26080.4 |エンジン 1.1.26080.3

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26080.4 | 2026 年 9 月 17 日 |
| エンジン | 1.1.26080.3 | 2026 年 9 月 1 日 |
| セキュリティ インテリジェンス^1^ | 1.159.11.0 | 2026 年 9 月 1 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

#### 改良と新機能

- Windows の起動時やその後断続的に、「Microsoft Defender Antivirus がオフになっています」という通知が誤って表示される問題を修正しました。Defender Antivirus は引き続き有効で正常に機能していたにもかかわらずです。 詳細については、「[Microsoft Defender Antivirusがオフになっているという誤った通知](https://learn.microsoft.com/ja-jp/windows/release-health/status-windows-11-25h2#4956msgdesc)」をご覧ください。

#### Windows アンチウイルス |2026年8月 |プラットフォーム 4.18.26080.3 |エンジン 1.1.26080.3

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26080.3 | 2026 年 9 月 1 日 |
| エンジン | 1.1.26080.3 | 2026 年 9 月 1 日 |
| セキュリティ インテリジェンス^1^ | 1.159.11.0 | 2026 年 9 月 1 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- Cisco Umbrellaがネットワーク保護に影響を与える環境向けの健康監視を追加しました。
- 不正なネットワーク認証認証情報の露出に対する強化されたDefender Antivirus。
- 暗号化されたボリュームにドライブレターがない場合のBitLocker暗号化状態検出を固定します。
- 更新用のステージング フォルダーが削除されていた場合に、プラットフォームの更新が停止したままになることがある問題を修正しました。
- 共有署名ルート位置に空白が含まれていたため、クリーンアップが失敗したディスクI/Oの増加問題を解決しました。
- ローカルメモリスキャン例外が有効化された場合のAMSIスキャンの固定パス除外。
- 管理者 [承認](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)を求めなかったASR警告解除オプションの問題を修正しました。

#### Windows アンチウイルス |2026年7月 |プラットフォーム 4.18.26070.9 |エンジン 1.1.26070.7

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26070.9 | 2026 年 8 月 5 日 |
| エンジン | 1.1.26070.7 | 2026 年 8 月 5 日 |
| セキュリティ インテリジェンス^1^ | 1.457.11.0 | 2026 年 8 月 5 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- 論理コア数に基づいてサービスメモリの制限を動的にスケールできるアーカイブスキャン性能の向上。
- Lunar Lake CPUを搭載したデバイスでは `TrustedImageIdentifier`を用いてキャッシュが強化されます。
- すでに除外されたファイルがクラウドプロテクションサービスに再スキャンされていたにもかかわらず、同じ結果が返ってくる問題を修正しました。
- TCP FINセグメントの切断によりネットワーク保護ブロックモードでHTTPS接続が停止する修正。

#### Windowsウイルス対策 |2026 年 6 月 |Platform 4.18.26060.3008 |Engine 1.1.26060.3008

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26060.3008 | 2026 年 6 月 30 日 |
| エンジン | 1.1.26060.3008 | 2026 年 6 月 30 日 |
| セキュリティ インテリジェンス^1^ | 1.455.25.0 | 2026 年 6 月 30 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- 保護されたプロセスへの AMD ドライバーの挿入により、C: ドライブに対してフォルダー アクセスの制御トースト通知が継続的に表示される問題を解決しました。そのため、ユーザーは CFA の "保護されたメモリ" プロンプトが繰り返し表示されなくなります。
- Chrome の Google ドライブへのアップロードに対するエンドポイント DLP 強制の信頼性が向上し、一括ファイル転送中にポリシーベースのブロックが一貫して適用されるようにしました。
- Chrome と Firefox のアップロードで、タイミング関連の競合状態が原因で、組織が構成したカスタム メッセージではなく、既定の Just-In-Time (JIT) 通知が表示される場合があるエンドポイント DLP の問題を修正しました。
- Microsoft Defender特権の昇格の脆弱性 CVE-2026-50656 に対処し、Microsoft マルウェア対策エンジンのローカル特権エスカレーション シナリオに対する保護を強化しました

#### Windowsウイルス対策 |2026 年 5 月 |Platform 4.18.26050.15 |エンジン 1.1.26050.11

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26050.15 | 2026 年 6 月 9 日 |
| エンジン | 1.1.26050.11 | 2026 年 6 月 9 日 |
| セキュリティ インテリジェンス^1^ | 1.453.4.0 | 2026 年 6 月 9 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- シンボリックリンク経由でファイルにアクセスした場合に、リモート共有ファイルのスキャンで検出漏れが発生する問題を修正しました。
- ローカライズされたパスと脅威の名前に ASCII 以外の文字が正しく表示されない `mpcmdrun -scan` 出力が修正されました。
- 固定ネットワーク保護用のウォッチドッグ タイマーが、警告を出さずに作動しない問題を修正しました。

#### Windows ウイルス対策 |2026 年 4 月 |プラットフォーム 4.18.26040.7 |エンジン 1.1.26040.8

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26040.7 | 2026 年 5 月 12 日 |
| エンジン | 1.1.26040.8 | 2026 年 5 月 5 日 |
| セキュリティ インテリジェンス^1^ | 1.451.6.0 | 2026 年 5 月 12 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- エンジンの再読み込み中の SFC キャッシュ ビルドのパフォーマンスの向上。
- Entra のスロットリングを防ぐため、デバイス制御の API 呼び出しを削減し、ログを改善しました。
- TVM ブロック ロジックの処理が改善されました。
- 「Tamper Protection Exclusions」と「Disable Local Admin Merge (DLAM)」が有効になっている場合、TVM Warn の一時パス除外に関する問題を修正しました。
- 共同管理から Intune に移行する際の Defender の管理タイプを修正しました。
- 3 つの CVEs を修正しました。
    - [CVE-2026-41091](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-41091): Microsoft Defender の特権昇格の脆弱性 — ファイル アクセス前の不適切なリンク解決 (重要; Engine 1.1.26040.8 で修正)。
    - [CVE-2026-45498](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45498): Microsoft Defender のサービス拒否の脆弱性 (低。Platform 4.18.26040.7 で修正)。
    - [CVE-2026-45584](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45584): Microsoft Defenderリモート コード実行の脆弱性 — ヒープ ベースのバッファー オーバーフロー (重大。エンジン 1.1.26040.8 で修正)。

#### Windows ウイルス対策 |2026 年 3 月 |プラットフォーム 4.18.26030.3011 |エンジン 1.1.26030.3008

##### リリースの詳細

| コンポーネント | バージョン | 日付 |
| --- | --- | --- |
| プラットフォーム | 4.18.26030.3011 | 2026 年 4 月 14 日 |
| エンジン | 1.1.26030.3008 | 2026 年 4 月 8 日 |
| セキュリティ インテリジェンス^1^ | 1.449.16.0 | 2026 年 4 月 14 日 |
| サポート フェーズ | セキュリティと重要なUpdates | - |

^1^ここに記載されているセキュリティ インテリジェンス バージョンは、一覧表示されているエンジン リリースに関連しています。 新しいバージョンのセキュリティ インテリジェンスは定期的にリリースされます。 詳細については、「[Microsoft Defenderウイルス対策およびその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)」を参照してください。

##### 改良と新機能

- マルウェア対策スキャン インターフェイス (AMSI) スキャン呼び出しがスキャン構成で除外を渡せず、除外されたコンテンツで不要なスキャンが発生するバグを修正しました。
- リモート プロシージャ呼び出し (RPC) 中に発生するプラットフォームのデッドロックを修正しました。
- Microsoft マルウェア プロテクション センター (MMPC) から直接更新用にダウンロードされた Microsoft Protection マルウェア対策 (MPAM) パッケージが、更新が失敗したときにクリーンアップされず、時間の経過に伴う不要なディスク使用量が発生するバグを修正しました。
- ユーザー レジストリ ハイブの破損によるスキャン中断を回避するために、クイック スキャン エラー処理ロジックが改善されました。
- 共同管理から完全なIntune管理に既存のデバイスを移行した後に、改ざん防止の除外がアクティブ化されない問題を修正しました。
- リモート デスクトップ プロトコル (RDP) セッションに影響する、サービスの停止時のブロックを回避するように、ネットワーク検査サービス (NisSrv) の ESP レピュテーション モードのチェックを修正しました。
- Windows サービス コンソールの Defender Core Service の表示名を修正しました。
- サービスがメモリしきい値を超えたときの NisSrv 自己修復を修正しました。
- 暗号化された PDF スキャンが改善されました。
- JSON 解析エラー `Get-MpPerformanceReport` 修正しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-endpoint-windows"} -->
## Windows でのMicrosoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-windows
- Summary: 脅威保護、EDR、攻撃面の縮小、脆弱性管理、展開オプションなど、Windows 機能のMicrosoft Defender for Endpointについて説明します。

Windows 上のMicrosoft Defender for Endpointは、Windows エンドポイントの予防保護、侵害後の検出、自動調査、応答を提供します。

### Windows環境のセキュリティ機能

次の表では、WindowsでMicrosoft Defender for Endpointによって提供される主要なセキュリティ機能について説明します。

| Capability | 説明 |
| --- | --- |
| **自律型保護** | AI 主導の自動化を使用してアクティブな攻撃を中断し、価値の高い資産を積極的に保護します。 |
| **次世代の保護** | 攻撃面を減らすことで、動作ベースのクラウドベースの機械学習を利用したウイルス対策保護を提供します。 |
| **エンドポイント検出および応答(EDR)** | エンドポイント アクティビティを詳細に把握し、高度な攻撃に対する迅速な調査と対応を可能にします。 |
| **脆弱性管理** | セキュリティギャップを特定し、修復アクションを優先して、リスクにさらされるリスクを継続的に軽減します。 |
| **自動化された調査と対応** | 自動プレイブックを使用してアラートを調査し、手動による介入なしで修復アクションを適用します。 |
| **管理と運用の効率化** | 既存のツールとDefender ポータルを使用して、デプロイ、構成、管理を簡略化します。 |
| **シームレスな統合と拡張性** | SIEM ソリューション、Power BI、およびより広範なDefender スイートと接続して、統一された可視性を実現します。 |
| **デバイスおよびネットワークの検出** | アンマネージド エンドポイントとネットワーク デバイスを検索して、可視性のギャップを埋めます。 |

#### 自律保護

次の機能では、AI を使用して、アナリストのアクションを待たずに攻撃を検出して停止します。

| Capability | 説明 |
| --- | --- |
| **[自動攻撃妨害](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)** | 侵害されたデバイスを自動的に分離し、侵害されたユーザー アカウントを無効にして、人間の介入が必要となる前に横移動を停止することで、アクティブな攻撃をリアルタイムで識別して含めます。 |
| **[予測防御](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats)** | AI を使用して脅威を予測し、攻撃に到達する前に価値の高い資産を事前にシールドします。 |

#### 次世代の保護

リアルタイム、動作ベース、クラウドを利用した保護機能を使用して、Windowsエンドポイントをマルウェアや高度な脅威から保護します。

| Capability | 説明 |
| --- | --- |
| **[次世代アンチウイルス](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)** | 動作ベースのクラウドベースの機械学習手法を使用して、脅威を検出してブロックします。 |
| **[動作ブロックと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)** | 悪意のある挙動を検出してブロックし、侵害されたデバイスの封じ込めを支援します。 |
| **[ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)** | 悪意のある Web サイト、フィッシング詐欺、Web ベースの脅威から保護します。 |
| **[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)** | 悪意のあるネットワーク宛先への接続をブロックします。 |
| **[攻撃面削減](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-attack-surface-reduction)** | 資格情報の盗難、マルウェアの実行、リムーバブル 記憶域の不正使用 ( [ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction) や [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview)など) などの一般的な攻撃手法への露出を軽減します。 |
| **[タンパー保護](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)** | 承認されていない変更から重要なセキュリティ設定を保護します。 |
| **[ファイアウォール](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)** | 構成により、エンドポイント サービス接続のDefenderが有効になります。 |

#### エンドポイントでの検出と応答 (EDR)

AI 主導の分析、行動検出、Microsoft 脅威インテリジェンスを利用した高度な攻撃を検出、調査、対応します。

| Capability | 説明 |
| --- | --- |
| **AI による検出** | AI と高度な分析を使用して、リアルタイムに近い [脅威を検出して対応](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) します。 |
| **集中管理** | https://security.microsoft.com の Microsoft Defender ポータルは、検出結果を確認し、組織のデバイスを管理するための一元的な場所です。 |
| **[高度な検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)** | 生のイベント データに対してクエリを実行して、ネットワーク イベントに対するより深い分析情報を得ることで、プロアクティブな脅威ハンティングを有効にします。 |
| **[脅威分析](https://learn.microsoft.com/ja-jp/defender-endpoint/threat-analytics)** | アクティブな脅威と新たな脅威に関する精選されたインテリジェンス レポートを提供します。 |
| **[ブロックモードのEDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)** | Defender for Endpoint で、Microsoft Defenderウイルス対策がパッシブ モードで実行されている場合でも、脅威をブロックして修復できるようにします。 |
| **[対応アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)** | ウイルス対策スキャンの実行、デバイスの分離、調査パッケージの収集、詳細な分析のためのファイルの収集が含まれます。 |
| **[ライブレスポンス](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)** | 詳細な調査を実行するためのリモート シェル接続を提供します。 |
| **[エンドポイント攻撃通知](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications)** | 最も重大な脅威の特定と対応に役立つ積極的なハンティングと優先順位付けを提供します。 |

#### 脆弱性の管理

脆弱性、構成の誤り、セキュリティ態勢を継続的に評価し、リスクにさらされるリスクを減らし、修復の優先順位を付けます。

| Capability | 説明 |
| --- | --- |
| **[脆弱性管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)** | インテリジェントな優先順位付け、修復、追跡によるリスクベースの脆弱性管理を提供し、Windows デバイスの管理とセキュリティ保護に役立ちます。 |
| **[エクスポージャー スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)** | 組織のリスク エクスポージャーを包括的に把握できます。 |
| **[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)** | エンドポイント リスクを軽減するための実用的なガイダンスを提供します。 |
| **[修復の追跡](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)** | 修復アクティビティと露出の削減を追跡します。 |
| **[ソフトウェアインベントリ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory)** | Windows デバイスにインストールされているソフトウェアを可視化します。 |
| **[Microsoft セキュア スコア for Devices](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-microsoft-secure-score-devices)** | セキュリティ体制を評価し、全体的なセキュリティを向上させるためのアクションを提供します。 |

#### 自動調査および対応

アラートが発生すると、自動調査と応答 (AIR) によって自動プレイブックが実行され、スコープの決定、証拠の収集、修復アクションの適用が行われます。

| Capability | 説明 |
| --- | --- |
| **[自動調査・対応(AIR)](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)** | アラートをインシデントに関連付け、調査プレイブックを実行し、ファイルの検疫やデバイスの分離などの修復アクションを適用します。 |

#### デバイスとネットワークの検出

アンマネージド デバイスは、攻撃者が悪用できる死角を表します。 検出は、それらを識別し、管理下に置くのに役立ちます。

| Capability | 説明 |
| --- | --- |
| **[エンドポイントおよびネットワークデバイスの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)** | パッシブ ネットワーク監視とアクティブ プローブを使用して、企業ネットワーク上のアンマネージド エンドポイント、ネットワーク デバイス、IoT デバイスを識別します。 |

### 管理と運用の合理化

WindowsのMicrosoft Defender for Endpointは、Windows環境の他のセキュリティ ツールとの構成、監視、統合を簡素化するように設計された柔軟な展開と一元化された管理機能を提供します。

| Capability | 説明 |
| --- | --- |
| **[Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/protect/advanced-threat-protection) 連携** | Intune や [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp)など、既存の管理ツールと統合します。 |
| **[セキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)** | Microsoft Defender ポータルから直接セキュリティ ポリシーを管理できます。 |
| **[管理API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis)** | デバイスの管理、ポリシーの構成、脆弱性データの照会、脅威インテリジェンスの大規模な取得を行うためのプログラムによるアクセスを提供します。 |
| **[パートナー連携](https://learn.microsoft.com/ja-jp/defender-endpoint/partner-integration)** | MicrosoftおよびMicrosoft以外のセキュリティ ソリューションとの統合を可能にします。 |

### シームレスな統合と拡張性

Windowsに関するMicrosoft Defender for Endpointは、既存のセキュリティ ツールやワークフローと統合され、より広範なMicrosoft Defender エコシステムに拡張され、統一された可視性と調整されたセキュリティ運用を実現します。

| Capability | 説明 |
| --- | --- |
| **軽量の行動センサー** | オペレーティング システムに組み込まれており、安定した耐久性のあるパフォーマンスを保証します。 |
| **[API統合](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)** | Defender API を介したカスタム統合、自動化ワークフロー、およびサード パーティ製ツールの接続を有効にします。 |
| **SIEMコネクタ** | SIEM ソリューションとの接続を有効にして、一元的な監視と自動応答を実現します。 |
| **[Power BIのサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)** | Power BIレポートとロールベースのアクセス制御 (RBAC) を使用して可視性を拡張します。 |

ヒント

すべての Defender for Endpoint プラットフォーム (Windows、macOS、Linux) でサポートされている機能の詳細な比較については、「[Defender for Endpoint 機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint#defender-for-endpoint-capabilities)」を参照してください。

### ウイルス対策ソリューションの互換性

Microsoft Defender for Endpoint エージェントは、ファイル スキャンなどの一部の機能Microsoft Defenderウイルス対策に依存します。 最適な保護を実現するには、ウイルス対策がアクティブなマルウェア対策ソリューションであるかどうかに関係なく、オンボードデバイスの[セキュリティ インテリジェンス](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#security-intelligence-updates)[更新プログラムとプラットフォーム更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)Microsoft Defender構成します。

重要

Microsoft Defender for Endpointのエンドポイント検出と応答 (EDR) は、Microsoft Defenderウイルス対策の除外設定に準拠していません。

オンボードされたデバイスが非Microsoftマルウェア対策クライアントを使用している場合、Microsoft Defenderウイルス対策は[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)で実行され、更新プログラムの受信が続き、`msmpeng.exe`は実行されたままです。 パッシブ モードでは、Microsoft Defender ウイルス対策はリアルタイム保護スキャン、スケジュールされたスキャン、またはオンデマンド スキャンを実行せず、Microsoft以外のマルウェア対策クライアントを置き換えません。 Microsoft Defender ウイルス対策ユーザー インターフェイスが無効になっており、ユーザーはオンデマンド スキャンを実行したり、ほとんどのオプション (攻撃Surface削減 (ASR) ルール、ネットワーク保護、インジケーター、Web コンテンツ フィルタリング、フォルダー アクセスの制御など) を構成したりすることはできません。

詳細については、「[Microsoft Defenderウイルス対策の更新プログラムを管理し、ベースラインと](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)[Microsoft Defenderウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)を適用する」を参照してください。

### 最新リリースの新機能

エンドポイント セキュリティの新機能については、「[Microsoft Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)」の最新情報をご覧ください。

最新のWindows更新プログラムについては、Windows[のMicrosoft Defender for Endpointの新機能に関する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#windows-releases)ページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-offline"} -->
## Windows での Microsoft Defender オフライン スキャン - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-offline
- Summary: Microsoft Defender ウイルス対策アプリから直接オフライン スキャンMicrosoft Defender使用できます。 ネットワークに展開する方法を管理することもできます。

| 適用対象 | タイプ |
| --- | --- |
| **プラットフォーム** | Windows |
| **保護の種類** | ハードウェア |
| **ファームウェア/ルートキット** | オペレーティング システム  ドライバー  メモリ (ヒープ)  アプリケーション  アイデンティティ  クラウド |

注:

Microsoft Defenderオフライン スキャンの保護は、ファームウェアとルートキットに重点を置いています。

Microsoft Defenderオフラインは、信頼された環境からスキャンを起動して実行できるマルウェア対策スキャン ツールです。 スキャンは通常の Windows カーネルの外部から実行されるため、マスター ブート レコード (MBR) に感染または上書きするウイルスやルートキットなど、Windows シェルをバイパスしようとするマルウェアを対象にすることができます。

Microsoft Defenderオフライン スキャンは、マルウェア感染が疑われる場合、またはマルウェアの発生後にエンドポイントの完全なクリーンを確認する場合に使用できます。

### 前提条件と要件

Windows でオフライン スキャンをMicrosoft Defenderするためのハードウェア要件を次に示します。

- x64 Windows 11
- x64/x86 Windows 10
- x64/x86 Windows 8.1
- x64/x86 Windows 7 サービスパック1

注意

オフライン スキャンMicrosoft Defenderは、次の場合には適用されません。

- ARM Windows 11
- ARM 版 Windows 10
- Windows Server 在庫保管単位 (SKU)

Windows 10とWindows 11の要件の詳細については、[ハードウェアの最小要件](https://learn.microsoft.com/ja-jp/windows-hardware/design/minimum/minimum-hardware-requirements-overview)と[ハードウェア コンポーネントのガイドライン](https://learn.microsoft.com/ja-jp/windows-hardware/design/component-guidelines/components)を参照してください。

重要

システム ドライブで BitLocker が有効になっている場合は、オフラインMicrosoft Defender実行する前に BitLocker 保護を一時停止します。 それ以外の場合は、システムがオフライン環境に再起動したときに BitLocker 回復キーを入力するように求められる場合があります。 手順については、「 [BitLocker 保護の中断](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-security/suspend-bitlocker-protection-non-microsoft-updates)」を参照してください。

### Microsoft Defender Offline の更新プログラム

Microsoft Defender Offline Scan の更新プログラムを受信するには:

- Microsoft Defenderウイルス対策は、(パッシブ モードではなく) プライマリ ウイルス対策ソフトウェアである必要があります。
- Microsoft Defenderウイルス対策を更新します。通常はエンドポイントに更新プログラムをデプロイする方法です。 サポートされているバージョンを使用してください:

    - [プラットフォーム更新プログラム](https://www.microsoft.com/wdsi/defenderupdates)
    - [エンジンの更新](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)
    - セキュリティ インテリジェンスの更新情報

        - Microsoft マルウェア プロテクション センターから最新の保護更新[プログラムを手動](https://www.microsoft.com/wdsi/defenderupdates)でダウンロードしてインストールできます
        - 詳細については、「[Microsoft Defenderウイルス対策セキュリティ インテリジェンス更新プログラムの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」の記事を参照してください。
- ユーザーはローカル管理者特権でサインインする必要があります。
- Windows Recovery Environment (WinRE) を有効にする必要があります。

注:

WinRE が無効になっている場合、Windows Defender オフライン スキャンは実行されません。エラー メッセージは表示されません。 マシンを手動で再起動しても何も起こりません。 この問題を解決するには、WinRE を有効にします。

- WinRE 状態をチェックするには、次のコマンド ライン: `reagentc /info`を実行します。
- 状態が [無効] の場合は、次のコマンド ラインを実行して有効にすることができます: `reagentc /enable`。

### 使用シナリオ

Microsoft Defender オフライン スキャンを実行する必要性:

Microsoft Defenderウイルス対策によって、オフラインMicrosoft Defender実行する必要があると判断された場合は、デバイス上のユーザーにメッセージが表示されます。 プロンプトは、次のような通知を介して発生する可能性があります。

[Image: Microsoft Defender Offline を実行するための通知]

ユーザーには、Microsoft Defender ウイルス対策クライアント内にも通知されます。 Intuneを使用してデバイスを管理している場合は、Intuneに通知を表示できます。

- Windows 10 バージョン 1607 以降および Windows 11 に組み込まれているオフライン スキャンを、手動で強制実行できます。 または、Windows 7 SP1 や Windows 8.1 などの古いオペレーティング システムでは、起動可能なメディアを作成してオフライン スキャンを実行できます (「In Windows 7 Service Pack 1 と Windows 8.1」セクションを参照してください)。

Configuration Managerで、[監視] &gt; [概要] &gt; [**セキュリティ] &gt; [エンドポイント保護の状態] &gt; System Center Endpoint Protection状態] に移動して、エンドポイントの状態を**特定できます。

Microsoft Defenderオフライン スキャンは、[**マルウェアの修復状態**] の下に **[オフライン スキャンが必要**] として示されます。

[Image: オフラインMicrosoft Defenderスキャンのインジケーター]

### 通知を構成する

Microsoft Defenderオフライン通知は、他のMicrosoft Defenderウイルス対策通知と同じポリシー設定で構成されます。

Windows Defender での通知の詳細については、「 [エンドポイントに表示される通知を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus)」を参照してください。

### スキャンを実行する

重要

オフライン スキャンMicrosoft Defender使用する前に、**ファイルを保存**し、実行中のプログラムをシャットダウンしてください。 Microsoft Defenderオフライン スキャンの実行には約 15 分かかります。 スキャンが完了すると、エンドポイントが再起動されます。 スキャンは、通常の Windows オペレーティング環境の外部で実行されます。 ユーザー インターフェイスは、Windows Defender によって実行される通常のスキャンとは異なって表示されます。 スキャンが完了すると、エンドポイントが再起動され、Windows が正常に読み込まれます。

Microsoft Defenderオフライン スキャンは、次の方法で実行できます。

- Windows セキュリティ アプリ
- PowerShell
- Windows管理インストゥルメンテーション(WMI)

#### Windows Defender セキュリティ アプリを使用してオフライン スキャンを実行する

Windows 10、バージョン 1607 以降、およびWindows 11以降、Microsoft Defenderオフライン スキャンは、[Windows セキュリティ アプリから 1](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus) 回のクリックで直接実行できます。 以前のバージョンの Windows では、ユーザーは、Microsoft Defenderオフライン スキャンを起動可能なメディアにインストールし、エンドポイントを再起動し、起動可能なメディアを読み込む必要がありました。

注:

Windows 10 バージョン 1607 では、オフライン スキャンは **Windows の設定 &gt; 更新とセキュリティ &gt; Windows Defender** または Windows Defender クライアントから実行できます。

1. Windows デバイスで、**Windows セキュリティ** アプリを開きます。 [ **ウイルス & 脅威保護**] を選択し、[ **スキャン オプション**] を選択します。
2. [**オフライン スキャン] Microsoft Defender**ラジオ ボタンを選択し、[**今すぐスキャン**] を選択します。

    オフライン スキャン プロセスは、 `C:\ProgramData\Microsoft\Windows Defender\Offline Scanner`から開始されます。
3. 次の図のように、作業を続行する前に保存するように求めるメッセージが表示されます。

    [Image: 続行する前にすべての作業を保存するための画面プロンプトのスクリーンショット。]

    作業を保存したら、[スキャン] を選択 **します**。
4. **[スキャン**] を選択すると、次の図のように、デバイスに変更を加えるアクセス許可を要求する別のプロンプトが表示されます。

    [Image: 適用するアクセス許可を要求する画面プロンプトのスクリーンショット。]

    [**はい**] を選択します。
5. 次の図のように、別のプロンプトが表示され、サインアウトされ、Windows が 1 分以内にシャットダウンされることを通知します。

    [Image: サインアウトについて通知する画面プロンプトのスクリーンショット。]
6. Microsoft Defenderウイルス対策スキャン (オフライン スキャン) が進行中であることがわかります。

    [Image: Microsoft Defenderウイルス対策スキャンのスクリーンショット。]

    次の画像が表示されます。

    [Image: 実行が進行中のダイアログのスクリーンショット。]

#### PowerShell コマンドレットを使用してオフライン スキャンを実行する

次のコマンドレットを実行して、Microsoft Defenderオフライン スキャンを開始します。このスキャンにより、デバイスが分離された環境に再起動され、永続的なマルウェアが検出されます。

```PowerShell
Start-MpWDOScan
```

Microsoft Defender ウイルス対策で PowerShell を使用する方法の詳細については、[「PowerShell コマンドレットを使用して Microsoft Defender ウイルス対策を構成および実行する」](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)および[「Defender ウイルス対策のコマンドレット」](https://learn.microsoft.com/ja-jp/powershell/module/defender/)を参照してください。

#### Windows Management Instrumentation (WMI) を使用してオフライン スキャンを実行する

オフライン スキャンを実行するには [**、MSFT\_MpWDOScan**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/legacy/dn455323%28v=vs.85%29) クラスを使用します。

重要

このコマンドを実行すると、エンドポイントが直ちに再起動され、オフライン スキャンが開始されます。 続行する前にすべてのファイルを保存し、アプリケーションを閉じます。

次の WMI コマンドは、Microsoft Defenderオフライン スキャンをトリガーします。これにより、エンドポイントが再起動され、オフライン スキャンが実行され、Windowsに戻ります。

```console
wmic /namespace:\\root\Microsoft\Windows\Defender path MSFT_MpWDOScan call Start
```

Windows Defender WMI API の詳細については、「[Windows Defender WMIv2 API](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)」を参照してください。

##### Windows 7 Service Pack 1 と Windows 8.1:

Windows 7 SP1 または Windows 8.1 でオフラインMicrosoft Defender実行するには、起動可能なメディアを作成し、それを使用してエンドポイントをスキャンします。

1. Windows Defender オフラインをダウンロードし、次のリンクを使用して CD、DVD、または USB フラッシュ ドライブにインストールします。

    - [64 ビット バージョンをダウンロードする (msstool64.exe)](https://go.microsoft.com/fwlink/?LinkID=234124)
    - [32 ビット バージョンをダウンロードする (msstool32.exe)](https://go.microsoft.com/fwlink/?LinkID=234123)

    ダウンロードするバージョンがわからない場合は、「 [PC で 32 ビット版または 64 ビット 版の Windows を実行していますか?](https://support.microsoft.com/Windows/Experience/Compatibility/32-bit-and-64-bit-windows-frequently-asked-questions)」を参照してください。
2. 開始するには、少なくとも 250 MB の空き領域がある空き CD、DVD、または USB フラッシュ ドライブを見つけて、ツールを実行します。 リムーバブル メディアを作成する手順について説明します。

    ヒント

    Windows Defender オフラインをダウンロードするときは、次の操作を行うことをお勧めします。

    - Windows Defender オフラインをダウンロードし、マルウェアがメディアの作成に干渉する可能性があるので、マルウェアに感染していない PC に CD、DVD、または USB フラッシュ ドライブを作成します。
    - USB ドライブを使用すると、ドライブが再フォーマットされ、そのドライブ上のデータが消去されます。 最初にドライブから重要なデータをバックアップしてください。

    [Image: PC でスキャンするためのダイアログのスクリーンショット。]
3. PC でウイルスやその他のマルウェアをスキャンします。

    1. USB ドライブ、CD、または DVD を作成したら、現在のコンピューターから削除し、スキャンするコンピューターに取り込みます。 USB ドライブまたはディスクを他のコンピューターに挿入し、コンピューターを再起動します。
    2. USB ドライブ、CD、または DVD から起動してスキャンを実行します。 コンピューターの設定によっては、再起動後にメディアから自動的に起動する場合や、キーを押して [ブート デバイス] メニューを入力したり、コンピューターの UEFI ファームウェアまたは BIOS で起動順序を変更したりする必要がある場合があります。
    3. デバイスを起動すると、コンピューターを自動的にスキャンしてマルウェアを削除するMicrosoft Defender ツールが表示されます。
    4. スキャンが完了し、ツールが完了したら、コンピューターを再起動し、Microsoft Defenderオフライン メディアを削除して Windows に戻すことができます。
4. お使いの PC から見つかったマルウェアを削除します。

    オフライン スキャンの実行時にブルー スクリーンで Stop エラーが発生した場合は、デバイスを再起動し、Microsoft Defenderオフライン スキャンをもう一度実行してみてください。 ブルー スクリーン エラーが再び発生した場合は、[Microsoft サポート](https://support.microsoft.com/)にお問い合わせください。

#### スキャン結果はどこで確認できますか?

Windows 10とWindows 11でMicrosoft Defenderオフライン スキャンの結果を表示するには:

1. **スタート** を選択し、**設定**&gt;**更新とセキュリティ**&gt;**Windows セキュリティ**&gt;**ウイルスと脅威の防止** を選択します。
2. [ **ウイルス & 脅威保護** ] 画面 **の [現在の脅威**] で、[ **スキャン オプション**] を選択し、[ **保護の履歴**] を選択します。 詳細については、「[Windows セキュリティ アプリの脅威検出履歴を確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus)」を参照してください。

#### オフライン スキャンMicrosoft Defender開始されたかどうかを確認するにはどうすればよいですか?

**イベント ビューアー**で、[**アプリケーションとサービス ログ] &gt; [Microsoft &gt; Windows &gt; Windows Defender &gt; Operational]** に移動します。 今にわかります：

- ログ名: Microsoft-Windows-Windows Defender/Operational
- ソース: Microsoft-Windows-Windows Defender
- イベント ID: 2030
- レベル: 情報
- 説明: Microsoft Defender ウイルス対策により、次回の再起動時に実行されるように Microsoft Defender ウイルス対策 (オフライン スキャン) がダウンロードされ、構成されました。

2004 年Windows 10より古いバージョンでは、次の情報が表示されます。

Windows Defender ウイルス対策ダウンロードし、次の再起動時に実行するように Windows Defender オフラインを構成しました。

- ログ名: `Microsoft-Windows-Windows Defender/Operational`
- ソース： `Microsoft-Windows-Windows Defender`
- イベント ID: `5007`
- レベル： `Information`
- 説明： `Microsoft Defender Antivirus Configuration has changed. If this is an unexpected event, you should review the settings as this may be the result of malware.`
- 古い値: `N/A\Scan\OfflineScanRun =`
- 新しい値: `HKLM\SOFTWARE\Microsoft\Windows Defender\Scan\OfflineScanRun = 0x0`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-passive-mode"} -->
## パッシブ モードのDefender ウイルス対策を使用した Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-passive-mode
- Summary: パッシブ モードでのDefender ウイルス対策のしくみと、それを使用するタイミングについて説明します。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

Microsoft Defender for Endpointは、進化する脅威からデバイスを保護するように設計された包括的なセキュリティ ソリューションです。 その主な機能の 1 つを使用すると、Microsoft Defenderウイルス対策は Microsoft 以外のマルウェア対策ソリューションと共存しながら、価値のあるエンドポイント検出と応答機能を提供できます。

パッシブ モードでのDefender ウイルス対策の主な利点は次のとおりです。

- **EDR ブロック モード** - アクティブなマルウェア対策ソリューションによって見逃された脅威を検出して修復することで、侵害後の保護
- **セキュリティ インテリジェンスの更新 -** Microsoft Defenderウイルス対策は、最新の脅威を把握するための更新プログラムを引き続き受け取ります。
- **データ損失防止 (DLP)** - エンドポイント DLP 機能は正常に動作し、機密データが確実に保護されます。

詳細については、「[Microsoft Defender ウイルス対策が Defender for Endpoint 機能に与える影響](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#how-microsoft-defender-antivirus-affects-defender-for-endpoint-functionality)」を参照してください。

注:

パッシブ モードでは、特定の構成が適用されている場合を除き、Microsoft Defender ウイルス対策のスケジュールされたスキャンは無効になります。

### 前提条件

- オペレーティング システム

    - Windows 10 以降
    - Windows Server 2012 R2 以降
- デバイスをMicrosoft Defender for Endpointにオンボードする必要があります
- Microsoft Defenderウイルス対策をインストールして有効にする必要がある

### パッシブ モードを構成する

Windows 10以降では、microsoft 以外のマルウェア対策ソリューションがインストールされて登録されると、Defender ウイルス対策は自動的にパッシブ モードになります。

オペレーティング システムWindows Serverについては、このセクションの手順に従って、Microsoft Defender for Endpointのパッシブ モードを構成します。

#### レジストリ キーを設定する

Microsoft Defender Antivirus とサードパーティ製のウイルス対策ソリューションの競合を回避するため、Windows Server を使用している場合は、デバイスを Microsoft Defender for Endpoint にオンボードする前に、次のレジストリ キーを設定してください。

- **パス** - HKLM\SOFTWARE\Policies\Microsoft\Windows 高度な脅威保護
- **名前** - ForceDefenderPassiveMode
- **種類** - REG\_DWORD
- **値** - 1

#### ブロック モードで EDR を有効にする

Microsoft Defenderウイルス対策がパッシブ モードの場合、ブロック モードの EDR は、脅威を検出して修復することで、侵害後の保護を提供できます。 Defender for Endpoint でこの機能が有効になっていることを確認します。

#### サービスの変更を避ける

`wscsvc`、`WinDefend`、`MsMpEng`などの関連サービスを無効にしたり、停止したり、変更したりしないでください。 これらのサービスを停止すると、不安定になり、デバイスが脅威に対して脆弱になる可能性があります。

#### サード パーティ製ウイルス対策で Defender バイナリを除外する

パフォーマンスの問題や競合を防ぐには、Microsoft Defender Antivirus のバイナリと Defender for Endpoint のバイナリを、サードパーティ製ウイルス対策ソリューションの除外リストに追加してください。

### パッシブ モードが有効になっていることを確認する

このセクションでは、Microsoft Defenderウイルス対策がパッシブ モードであるかどうかを確認する方法について説明します。

#### PowerShell のWindows

次の PowerShell コマンドレットを実行します。

```powershell
Get-MpComputerStatus | select AMRunningMode
```

`AMRunningMode`値は、現在のDefender ウイルス対策状態を示します。

- **標準** - アクティブ モード
- **パッシブ** - パッシブ モード
- **EDR ブロック モード** - EDR はブロック モードで動作しています

#### Windows セキュリティ アプリ

次の手順に従って、Microsoft Defenderウイルス対策がパッシブ モードであることを確認します (Windows 10 以降のみ)。

1. Windows セキュリティ アプリを開きます。
2. **[ウイルスと脅威の防止]** を選択します。
3. **誰が保護していますか?** の下で、**プロバイダーの管理** を選択します。
4. [ *セキュリティ プロバイダー* ] ページで、ウイルス対策プロバイダーと状態を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/microsoft-defender-security-center-antivirus"} -->
## Windows セキュリティ アプリ内の Microsoft Defender Antivirus - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-security-center-antivirus
- Summary: スキャンの実行、セキュリティ インテリジェンスの更新、除外の構成、ランサムウェア保護の設定など、Windows セキュリティ アプリでMicrosoft Defenderウイルス対策設定を表示および管理する方法について説明します。

この記事では、Windows セキュリティ アプリを使用して Microsoft Defender ウイルス対策を管理する方法について説明します。 スキャンの実行、セキュリティ インテリジェンスの更新の確認、リアルタイム保護の検証、除外の追加、脅威検出履歴の確認、ランサムウェア保護の構成を行うことができます。 これらの機能は、Windows 10 バージョン 1703 以降で使用できます。 組み込みのセキュリティ機能の詳細については、[Windows セキュリティ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/windows-defender-security-center/windows-defender-security-center)を参照してください。

重要

Windows セキュリティ アプリを無効にしても、ウイルス対策または [Windows ファイアウォール](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall)Microsoft Defender無効になりません。 これらの機能は、Microsoft 以外のウイルス対策/マルウェア対策ソフトウェアがデバイスにインストールされ、最新の状態に保たれている場合、無効またはパッシブ モードに設定されます。 Windows セキュリティ アプリを無効にするか、関連付けられているグループ ポリシー設定を構成して起動または実行できないようにすると、Windows セキュリティ アプリにデバイスにインストールされているウイルス対策製品またはファイアウォール製品に関する古い情報や不正確な情報が表示される可能性があります。 また、Microsoft 以外のウイルス対策/マルウェア対策ソフトウェアをアンインストールするときに、Microsoft Defenderウイルス対策を再度有効にできなくなる可能性もあります。 Windows セキュリティアプリを無効にすると、デバイスの保護レベルが大幅に低下し、マルウェアの感染につながる可能性があります。

### Windows セキュリティ アプリでウイルスと脅威の保護の設定を確認する

Windows セキュリティ アプリでウイルスと脅威の防止の設定を開くには、次の手順を実行します。

1. Windows セキュリティのスタート メニューを検索して、**Windows セキュリティ** アプリを開きます。
2. **[ウイルスと脅威の防止]** を選択します。
3. **ウイルスと脅威の防止**から、次のセクションで説明するように、スキャンの実行、保護の更新の確認、リアルタイム保護の確認、除外の追加、保護履歴の確認、ランサムウェア保護の構成を行うことができます。

注:

これらの設定がグループ ポリシーを使用して構成および展開されている場合、この手順で説明するウイルスと脅威の防止の設定は淡色表示され、個々のエンドポイントで使用できません。 グループ ポリシー オブジェクトを介して行われた変更は、Windows 設定で設定が更新される前に、最初に個々のエンドポイントに展開する必要があります。 「[Microsoft Defenderウイルス対策とエンド ユーザーの対話を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus)する」トピックでは、ローカル ポリシーのオーバーライド設定を構成する方法について説明します。

### Windows セキュリティ アプリでスキャンを実行する

Windows セキュリティ アプリでマルウェア スキャンを実行するには、次の手順に従います。

1. [**セキュリティ**] のスタート メニューを検索し、[Windows セキュリティ] を選択して、**Windows セキュリティ** アプリを開きます。
2. [ **ウイルス & 脅威保護** ] タイル (または左側のメニュー バーのシールド アイコン) を選択します。
3. [ **クイック スキャン] を選択します**。 または、フル スキャンを実行するには、[ **スキャン オプション**] を選択し、 **フル スキャン**などのオプションを選択します。

### セキュリティ インテリジェンスの更新プログラムのバージョンを確認し、Windows セキュリティ アプリで最新の更新プログラムをダウンロードする

このセクションを使用して、現在のセキュリティ インテリジェンス バージョンを確認し、新しい保護の更新プログラムを確認します。

[Image: セキュリティ インテリジェンスのバージョン番号]

注:

*セキュリティ インテリジェンス バージョン* (以前は*定義バージョン*と呼ばれる) は、ウイルス対策で使用Microsoft Defenderマルウェア対策定義のバージョン番号です。 バージョンを確認するには、次の手順に従います。

1. [*セキュリティ*] のスタート メニューを検索し、[Windows セキュリティ] を選択して、**Windows セキュリティ** アプリを開きます。
2. [ **ウイルス & 脅威保護** ] タイル (または左側のメニュー バーのシールド アイコン) を選択します。
3. [ **ウイルス & 脅威保護の更新プログラム**] を選択します。 インストールされているバージョンとそのダウンロード日が表示されます。 手動でダウンロードできる最新バージョンと比較するか、変更ログを確認できます。 詳細については、「[Microsoft Defender ウイルス対策とその他の Microsoft マルウェア対策のセキュリティ インテリジェンスの更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。
4. [ **更新プログラムの確認] を選択** して、新しい保護更新プログラムをダウンロードします (存在する場合)。

ヒント

Microsoft Defenderウイルス対策の更新プログラム (セキュリティ インテリジェンス、エンジン、プラットフォーム) がある場合、[WSUS](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus) または[ソフトウェアの更新ポイント](https://learn.microsoft.com/ja-jp/intune/configmgr/sum/get-started/prepare-for-software-updates-management)を指し示し、Windows Update ポリシーが [3 - 自動ダウンロードとインストールの通知](https://learn.microsoft.com/ja-jp/windows/deployment/update/waas-wu-settings)に設定されている場合は、[**更新プログラムの確認**] を選択すると、使用可能なすべてのMicrosoft Defenderウイルス対策の更新プログラムがインストールされています。

### Windows セキュリティ アプリMicrosoft Defenderウイルス対策が有効になっていることを確認する

次の手順を使用して、Microsoft Defenderウイルス対策のリアルタイム保護が有効になっていることを確認します。

1. [*セキュリティ*] のスタート メニューを検索し、[Windows セキュリティ] を選択して、**Windows セキュリティ** アプリを開きます。
2. [ **ウイルス & 脅威保護** ] タイル (または左側のメニュー バーのシールド アイコン) を選択します。
3. [ **ウイルス & 脅威保護の設定] を選択します**。
4. **[リアルタイム保護**] スイッチを **[オン]** に切り替えます。

    注:

    **リアルタイム保護**をオフにすると、少し遅れた後に自動的にオンになります。 この自動有効化は、マルウェアや脅威から保護することです。 別のウイルス対策製品をインストールした場合、Microsoft Defenderウイルス対策は自動的に無効になり、Windows セキュリティ アプリに そのように示されます。 [制限付き定期スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus)を有効にできる設定が表示されます。

### Windows セキュリティ アプリでMicrosoft Defenderウイルス対策の除外を追加する

Windows セキュリティ アプリで Microsoft Defender ウイルス対策の除外を追加するには、次の手順に従います。 詳細については、「[Microsoft Defender ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)」を参照してください。

1. デバイス上の**Windowsセキュリティ** アプリで、[**ウイルスと脅威の防止**] に移動します。
2. [ **ウイルスと脅威の保護** ] ウィンドウの [ **ウイルスと脅威の保護の設定** ] セクションで、[ **設定の管理**] を選択します。
3. [ **ウイルスと脅威の防止の設定** ] ウィンドウの [ **除外** ] セクションで、[ **除外の追加または削除**] を選択します。
4. [ **除外** ] ウィンドウで、[ **+ 除外の追加]**を選択し、表示される次のいずれかの値を選択します。
    - **ファイル** または **フォルダー**: *パスの除外*とも呼ばれます。 詳細については、「 [ファイルとフォルダーの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-and-folder-exclusions)を参照してください。
    - **ファイルの種類**: ファイルの種類の拡張子による除外。 除外は、場所に関係なく、その拡張子を持つすべてのファイルに適用されます。 詳細については、「 [ファイル拡張子の除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#file-extension-exclusions)を参照してください。
    - **プロセス**: 指定されたプロセスによって開かれたファイルの除外。 プロセス自体は除外されません。 プロセスを除外するには、 **ファイル** またはフォルダーの除外を使用 **します** 。 詳細については、「 [プロセスの除外」](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#process-exclusions)を参照してください。

### Windows セキュリティ アプリで脅威検出履歴を確認する

Windows セキュリティ アプリの脅威検出履歴を確認するには、次の手順に従います。

1. [*セキュリティ*] のスタート メニューを検索し、[Windows セキュリティ] を選択して、**Windows セキュリティ** アプリを開きます。
2. [ **ウイルス & 脅威保護** ] タイル (または左側のメニュー バーのシールド アイコン) を選択します。
3. [ **保護の履歴**] を選択します。 最近の項目が一覧表示されます。

### ランサムウェア保護と回復オプションを設定する

Windows セキュリティ アプリでランサムウェアの保護と回復のオプションを構成するには、次の手順に従います。

1. [*セキュリティ*] のスタート メニューを検索し、[Windows セキュリティ] を選択して、**Windows セキュリティ** アプリを開きます。
2. [ **ウイルス & 脅威保護** ] タイル (または左側のメニュー バーのシールド アイコン) を選択します。
3. [ **ランサムウェア保護**] で、[ **ランサムウェア保護の管理**] を選択します。
4. **フォルダー アクセスの制御** (CFA) 設定を変更するには、「[フォルダー アクセスの制御 (CFA) を構成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure)参照してください。
5. ランサムウェアの回復オプションを設定するには、[**ランサムウェア データ復旧**] で **[セットアップ**] を選択し、ランサムウェア攻撃から簡単に回復できるように、OneDrive アカウントをリンクまたは設定する手順に従います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/migrate-devices-streamlined"} -->
## 合理化された接続方法を使用するようにデバイスを移行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/migrate-devices-streamlined
- Summary: 合理化された接続方法を使用して、デバイスを Defender for Endpoint に移行する方法について説明します。

この記事を使って、既存のMicrosoft Defender for Endpointデバイスを簡素化された接続パッケージで再オンボードしてください。 効率的な接続性により、コアとなるDefender for Endpointのサービストラフィックは、より小さなネットワーク宛先に統合されます。 デバイスを移行する前に、必要なネットワーク宛先を設定し、デバイスが [効率化された接続](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)要件を満たしているか確認してください。

ほとんどの場合、デバイスを再オンボーディングする前にオフボードする必要はありません。 簡素化されたオンボーディングパッケージを適用し、その後、macOSおよびLinuxデバイスでWindowsデバイスを再起動するか、Defender for Endpointサービスを再起動してください。

重要

デバイスを移行する前に以下の制限を確認してください:

- スムーズな接続に切り替えるためにオフボーディングは必須ではありません。 更新されたオンボーディングパッケージを適用した後は、macOSおよびLinuxデバイスでWindowsデバイスを再起動するか、Defender for Endpointサービスを再起動してください。
- Windows 10バージョン 1607、1703、1709、および 1803 では、再オンボードはサポートされていません。 最初にオフボードしてから、更新されたパッケージを使用してオンボードします。 これらのバージョンでは、より長い URL リストも必要です。
- Microsoft Monitoring Agent(MMA)を搭載したデバイスは、効率化された接続をサポートしておらず、標準接続を継続しなければなりません。

>
> 注:
>
> Defender 展開ツールを使用して、Windows および Linux デバイスに Defender エンドポイント セキュリティを展開できます。 このツールは、デプロイ プロセスを合理化する軽量で自己更新型のアプリケーションです。 詳細については、「[Defender 展開ツールを使用して Windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」および「Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)[(プレビュー)を使用してLinux デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)を参照してください。

### デバイスを効率的な接続へ移行する

このセクションのプラットフォーム固有の手順を用いて、既存デバイスを標準接続から効率化された接続へ移行します。

#### 移行の計画

デバイスを移行する前に:

- **段階的な展開を計画しましょう**:まずは少数のデバイスから始めましょう。 テストデバイスが効率的な接続を使用していることを確認する後に、展開範囲を拡大してください。
- **対応管理ツールの使用**:管理デバイスについては、Intune、Configuration Manager、グループポリシー、Jamf Pro、または他の対応管理ツールなどの展開方法を使用してください。
- **クラウド接続テスト**:デバイスがDefender for Endpointサービスと通信可能か確認してください。 詳細については、「[Microsoft Defender for Endpoint service URLsへのクライアント接続性の確認](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)」をご覧ください。
- **ロールバック計画を準備する**:移行中は標準接続先を利用可能にしておく。 問題が発生した場合は、標準接続オンボーディングパッケージを再適用してください。
- **移行の成功を確認する**:ファイアウォールやプロキシ設定から標準的なコアサービス宛先を削除する前に、デバイスが効率的な接続性を使用しているか確認してください。 オペレーティングシステムに必要なサポートサービス先、アップデート、証明書検証、デプロイメントおよびセキュリティ機能の許可を継続してください。 詳細については、[簡素化された接続を使用したデバイスの登録](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity)をご覧ください。

#### 再オンボーディング後にデバイスやサービスを再起動する

簡略化されたオンボーディングパッケージを適用した後、デバイスOSのアクションを実行します:

- **Windows**:デバイスを再起動してください。
- **macOS:**デバイスを再起動するか、Defender for Endpointサービスを再起動してください:

    ```bash
    sudo launchctl unload /Library/LaunchDaemons/com.microsoft.fresno.plist
    sudo launchctl load /Library/LaunchDaemons/com.microsoft.fresno.plist
    ```
- **Linux**:デバイスを再起動するか、Defender for Endpointサービスを再起動してください:

    ```bash
    sudo systemctl restart mdatp
    ```

## [Windows 10 と Windows 11](#tab/windows10and11)
次のオプションを使用して、Windows 10およびWindows 11デバイスを合理化された接続方法に移行します。

#### Windows 10デバイスとWindows 11 デバイスを移行する

重要

Windows 10バージョン 1607、1703、1709、および 1803 では、再オンボードはサポートされていません。 既存のデバイスを移行するには、完全にオフボードしたうえで、簡素化されたオンボード パッケージを使用してオンボードする必要があります。

一般的な情報については、[オンボードWindowsクライアントデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)をご覧ください。

デバイスが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているか確認してください。

#### ローカル スクリプトを使用してデバイスを移行する

簡素化されたオンボーディング パッケージを使用して、[ローカル スクリプトを使用して Windows デバイスをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script) のガイダンスに従ってください。 パッケージを適用した後、デバイスを再起動してください。

#### グループ ポリシーを使用してデバイスを移行する

簡素化されたオンボード パッケージを使用して、[グループ ポリシーを使用して Windows デバイスをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp) のガイダンスに従ってください。 ポリシーを適用したら、デバイスを再起動してください。

#### Microsoft Intuneを使用してデバイスを移行する

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

「簡素化されたオンボーディングパッケージを備えた[Windowsデバイスのオンボーディング状態を更新](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-edr-policy#updating-the-onboarding-state-for-a-device)する」のガイダンスに従ってください。 **「Auto from connector**」オプションは既存のデバイスにオンボーディングパッケージを自動的に再適用するわけではありません。 新しいオンボーディングポリシーを作成し、テストグループに割り当て、デバイスがポリシーを受け取っていることを確認します。 ポリシーを適用した後、デバイスを再起動してください。

#### Microsoft Configuration Managerを使用してデバイスを移行する

既 [存デバイスのオンボーディング情報を更新](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/defender-advanced-threat-protection#bkmk_updateatp) するガイダンスに従って、効率化されたオンボーディングパッケージを展開してください。

#### 合理化された方法を使用して VDI デバイスを移行する

簡素化されたオンボーディング パッケージを使用して、[非永続的な仮想デスクトップ インフラストラクチャ (VDI) デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi) のガイダンスに従ってください。 パッケージを適用した後、デバイスを再起動してください。

## [Windows Server](#tab/Windowsserver)
次のオプションを使用して、Windows Serverデバイスを合理化された接続方法に移行します。

#### Windows Server デバイスを移行する

Windows サーバー デバイスのオンボードに関する一般的な情報については、「[Microsoft Defender for Endpoint サービスへの Windows サーバーのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)」を参照してください。

デバイスが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているか確認してください。

#### Microsoft Defender for Cloudを使用してデバイスを移行する

すでにMicrosoft Defender for Cloudでオンボーディング済みのデバイスは自動的に再オンボードされません。 既存サーバーを移行するには、サーバーOS対応の方法で簡素化されたオンボーディングパッケージを展開してください。 詳細については、「[Windows サーバーを Microsoft Defender for Endpoint サービスにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)」を参照してください。

#### Microsoft Configuration Managerを使用してWindows Serverデバイスを移行する

既 [存デバイスのオンボーディング情報更新](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/defender-advanced-threat-protection#bkmk_updateatp) のガイダンスに従い、簡素化されたオンボーディングパッケージを含むポリシーを展開してください。

#### グループ ポリシーを使用してデバイスWindows Server移行する

簡略化されたオンボーディング パッケージを使用して、[グループ ポリシーを使用して Windows デバイスをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp) のガイダンスに従ってください。 ポリシーを適用した後、サーバーを再起動してください。

#### Windows Server VDI デバイスを移行する

簡素化されたオンボーディング パッケージを使用して、[非永続的な仮想デスクトップ インフラストラクチャ (VDI) デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi) のガイダンスに従ってください。 パッケージを適用した後、サーバーを再起動してください。

## [macOS](#tab/macOS)
次のオプションを使用して、macOS デバイスを合理化された接続方法に移行します。

#### macOS デバイスを移行する

macOS デバイスのオンボードに関する一般的な情報については、「[macOS でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)」を参照してください。

デバイスが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているか確認してください。

#### macOSデバイスの手動移行

簡素化された手動オンボーディング パッケージ`WindowsDefenderATPOnboardingPackage.zip`をダウンロードしてください。 `WindowsDefenderATPOnboarding.mobileconfig`を抽出し、[macOSのDeploy Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually)のオンボーディング手順を手動で実行してください。

更新された設定プロファイルをインストールしたら、デバイスを再起動するかDefender for Endpointサービスを再起動してください。

#### Microsoft Intuneを使用して macOS デバイスを移行する

MacOSデバイスをIntuneで移行するには:

1. `GatewayWindowsDefenderATPOnboardingPackage.zip`をダウンロードして、`intune/WindowsDefenderATPOnboarding.xml`を抽出してください。
2. 新しい [カスタム設定プロファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune#step-14-deploy-the-microsoft-defender-for-endpoint-onboarding-package-for-macos)を作成し、 `WindowsDefenderATPOnboarding.xml`をアップロードしてください。 まだプロファイルを割り当てないでください。
3. 既存の標準接続オンボーディングプロファイルの割り当てからテストデバイスを除外します。 詳細については、「 [ポリシー割り当てからグループを除外する](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-profile-assign#exclude-groups-from-a-policy-assignment)」をご覧ください。
4. 新しい簡略化された接続オンボーディングプロファイルをテストデバイスに割り当て、Intuneが成功した展開を報告しているか確認してください。
5. デバイスを再起動するか、Defender for Endpointサービスを再起動してください。

#### Jamf ProでmacOSデバイスを移行する方法

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

Jamf ProでmacOSデバイスを移行するには:

1. `GatewayWindowsDefenderATPOnboardingPackage.zip`をダウンロードして、`jamf/WindowsDefenderATPOnboarding.plist`を抽出してください。
2. [Jamf Proで設定プロファイルを作成し](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-jamfpro-policies#step-2-create-a-configuration-profile-in-jamf-pro-using-the-onboarding-package)、 `WindowsDefenderATPOnboarding.plist` を `com.microsoft.wdav.atp` の優先ドメインにアップロードします。 まだプロファイルを割り当てないでください。
3. テスト機器を既存の標準接続オンボーディングプロファイルの範囲から除外します。
4. テストデバイスを新しい簡素化された接続オンボーディングプロファイルの対象に追加し、Jamf Proでデプロイが成功と報告されていることを確認してください。
5. デバイスを再起動するか、Defender for Endpointサービスを再起動してください。

Jamf Proに関するさらなるガイダンスについては、「[Deploy Microsoft Defender for Endpoint on macOS with Jamf Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf)」をご覧ください。

## [Linux](#tab/linux)
#### Linux デバイスの移行

Linuxデバイスのオンボードに関する一般的な情報については、「[LinuxのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)」を参照してください。

デバイスが [効率的な接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)を満たしているか確認してください。

#### ローカル スクリプトを使用して Linux デバイスを移行する

[簡略化されたオンボーディング パッケージを使用した Linux への Microsoft Defender for Endpoint の手動展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually) のガイダンスに従ってください。 パッケージを適用した後、デバイスを再起動するかDefender for Endpointサービスを再起動してください。

#### サード パーティ製のLinux展開ツール (Puppet、Ansible、Chef)

既存のPuppet、Ansible、またはChefの導入設定におけるオンボーディングパッケージを、簡素化されたオンボーディングパッケージに置き換えましょう。 パッケージを展開したら、デバイスを再起動するかDefender for Endpointサービスを再起動してください。

---

### 移行したデバイスの接続性を確認してください

以下の方法で、移行したデバイスが効率的な接続性を使用しているか確認してください。

#### Windowsのクライアントアナライザーを使いましょう

移行したWindowsデバイスでMicrosoft Defender for Endpoint Client Analyzerを実行し、デバイスが効率化された目的地に接続されているか確認してください。 アナライザーはデバイス上で設定されたオンボーディングパッケージを自動的に使用します。 手順については、「[Windowsでクライアントアナライザーを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)およびクライアント[接続をMicrosoft Defender for EndpointサービスURLに確認](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)する」をご覧ください。

#### 高度なハンティング機能による接続タイプの追跡

Microsoft Defenderポータルの高度なハンティングを使って、デバイスが`DeviceInfo`表で報告する接続タイプを確認できます:

- **列名**: `ConnectivityType`。
- **可能な値**:空欄、 `Streamlined`、または `Standard`。
- **データ型**:文字列。
- **説明**:デバイスからDefender for Endpointクラウドサービスへの接続の種類。

移行したデバイスがEDRコマンド&コントロールチャネルと通信を確立すると、値は されます。 標準オンボーディングパッケージを再適用すると、値は `Standard`に変わります。 再接続を試みていないデバイスについては、値が空白のままです。

この記事後半の 高度なハンティングクエリ を使って、個々のデバイスや展開総数を確認できます。 スキーマについては [DeviceInfoの表](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceinfo-table)を参照してください。

#### Windows イベント ビューアーのローカル接続性を追跡

Windows イベント ビューアーのSENSE運用ログを使って、Windowsデバイスが効率的な宛先に接続されていることを確認します。

1. **「スタート**」を選択し、`イベント ビューアー`と入力して**Enter**キーを押します。
2. **ログサマリー**の「**Microsoft-Windows-SENSE/Operational**」をダブルクリックします。

    [Image: イベント ビューアー内のSENSE運用ログのスクリーンショット。]

    また、&gt;**Microsoft**&gt;**Windows**&gt;**SENSE** を展開し、**Operational** を選択することもできます。
3. イベントID 4を見つけてください。これはDefender for Endpointの処理サーバーへの成功した接続を記録します。 連絡したサーバーがそのドメインを使用しているか `endpoint.security.microsoft.com` 確認してください。 例:

    ```xml
    Contacted server 6 times, all succeeded, URI: <region>.<geo>.endpoint.security.microsoft.com.
    <EventData>
     <Data Name="UInt1">6</Data>
     <Data Name="Message1">https://<region>.<geo>.endpoint.security.microsoft.com>
    </EventData>
    ```
4. 接続エラーがないかイベントID 5を確認してください。

注:

SENSEは、Defender for Endpointを駆動する行動センサーの内部名称です。 サービスが記録するイベントの詳細については、「[イベント ビューアー を使ったイベントとエラーのレビュー](https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes)」をご覧ください。

#### オプションのWindows機能テストを実行する

移行後、デバイスが同じデバイスIDでデバイスインベントリに表示され続けているか確認してください。 デバイスのタイムラインを確認し、イベントが継続的に発生しているか確認してください。

##### ライブ応答の接続をテストする

テストデバイスで [ライブレスポンスセッション](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#initiate-live-response-session) を開始し、セッションが応答しているかを確認するための基本的なコマンドを実行します。 詳細については、「 [ライブ応答を使用してデバイス上のエンティティを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)」を参照してください。

##### 自動調査と応答の接続をテストする

機器が自動調査および対応の要件を満たしていることを確認しましょう。 詳細については、「 [自動調査および対応機能の設定](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response)」をご覧ください。

##### クラウドによる保護接続をテストする

Windowsテストデバイスでクラウド配信の保護接続性を確認してください。

管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

ヒント

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -ValidateMapsConnection
```

MpCmdRun の詳細については、「[MpCmdRun コマンド ライン ツールを使用してMicrosoft Defenderウイルス対策を構成および管理する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)してください。

##### ぱっと見のテストブロック

[Defender for Endpoint のデモンストレーション](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstrations)に記載されている「初見時ブロック (BAFS)」のデモ手順に従ってください。

##### SmartScreen をテストする

[Microsoft Defender SmartScreen デモ (msft.net)](https://demo.smartscreen.msft.net/) ページの SmartScreen デモの手順に従います。

#### PowerShell 検出テスト

1. Windows デバイスで、フォルダーを作成します: `C:\test-MDATP-test`。
2. 管理者としてコマンド プロンプト ウィンドウを開きます。
3. コマンド プロンプト ウィンドウで、次の PowerShell コマンドを実行します:

    ```powershell
    powershell.exe -NoExit -ExecutionPolicy Bypass -WindowStyle Hidden $ErrorActionPreference = 'silentlycontinue';(New-Object System.Net.WebClient).DownloadFile('http://127.0.0.1/1.exe', 'C:\\test-MDATP-test\\invoice.exe');Start-Process 'C:\\test-MDATP-test\\invoice.exe'
    ```

コマンドが正常に実行されテストファイルが実行されると、Windows EDR検出テストは完了し、数分以内にMicrosoft Defenderポータルに新しいアラートが表示されます。 詳細については、「 [EDR検出テストを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection)」をご覧ください。

#### macOSとLinuxでの接続テスト

以下のコマンドを実行して、 `edr_partner_geo_location` が利用可能か確認してください。 価値は組織の地理的所在地である `<geo>``GW_<geo>` の形式を用いるべきです。

```bash
mdatp health --details edr
```

接続性テストを実行し、結果に `endpoint.security.microsoft.com` ドメインが含まれていることを確認します。

```bash
mdatp connectivity test
```

`/storage`は2つ、`/mdav`、`/xplat`、`/packages`はそれぞれ1つの結果が出ることを期待してください。 たとえば、 `https://mdav.us.endpoint.security.microsoft.com/storage`と指定します。

#### 移行デバイスのクエリ接続タイプ

以下のクエリを実行して、オンボーディング済みデバイスをリストアップし、各デバイスで報告された最新の接続タイプを示します:

```kusto
DeviceInfo
| where OnboardingStatus == "Onboarded"
| summarize arg_max(Timestamp, ConnectivityType) by DeviceName
```

オペレーティングシステムおよび接続タイプごとにオンボーディングされたデバイスをカウントするために、以下のクエリを実行します:

```kusto
DeviceInfo
| where OnboardingStatus == "Onboarded"
| summarize arg_max(Timestamp, ConnectivityType, OSPlatform) by DeviceName
| summarize count() by OSPlatform, ConnectivityType
| render columnchart
```

#### macOSとLinuxでクライアントアナライザーを使いましょう

XMDEクライアントアナライザーを実行し、接続性および健康診断を収集します。 デバイスOSの手順を以下に使います:

- [macOSでクライアントアナライザーを実行してください](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-macos)。
- [Linuxでクライアントアナライザーを実行してください](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/migrating-asr-rules"} -->
## Microsoft 以外の HIPS から攻撃面の縮小ルールへの移行 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/migrating-asr-rules
- Summary: Microsoft 以外のホスト侵入防止システム (HIPS) ソリューションからルールをマップして、Microsoft Defender for Endpointの表面の縮小ルールを攻撃する方法について説明します。

この記事では、一般的なルールをMicrosoft Defender for Endpointにマップするのに役立ちます。 ASR ルールの詳細については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

### Microsoft HIPS 以外の製品から攻撃面の縮小ルールに移行するときのシナリオ

#### 特定のファイルの作成をブロックする

- **適用対象**: すべてのプロセス
- **プロセス**: N/A
- **操作**: ファイルの作成
- **ファイル/フォルダー、レジストリ キー/値、プロセス、サービスの例**:
    - `.jaff`
    - `.krab`
    - `.locky`
    - `.lukitus`
    - `.odin`
    - `.wnry`
    - `.zepto`
- **攻撃面の縮小ルール**:
    - ASR ルールは、侵害のインジケーター (IOC) ではなく、攻撃手法をブロックします。
    - 特定のファイル拡張子をブロックすることは、デバイスの侵害を防ぐことがないため、常に役立つわけではありません。 攻撃者がペイロードの新しい種類の拡張機能を作成するまで、攻撃を部分的に阻止するだけです。
- **その他の推奨機能**:
    - Microsoft では、ウイルス対策、[クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)、[動作ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/client-behavioral-blocking)Microsoft Defender有効にすることを強くお勧めします。
    - Microsoft では、ランサムウェア攻撃に対するより高いレベルの保護を提供する、ASR ルール 「 [ランサムウェアに対する高度な保護を使用](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#use-advanced-protection-against-ransomware) する (`c1db55ab-c21a-4637-bb3f-a12568109d35`)」などの他の防止対策を推奨しています。
    - Microsoft Defender for Endpointは、特定のアラートをトリガーする自動開始拡張機能ポイント (ASEP) 手法など、これらのレジストリ キーの多くを監視します。 使用されるレジストリ キーには、最小限のローカル 管理または信頼されたインストーラー特権が必要です。 Microsoft では、最小限の管理アカウントまたは権限を持つロックダウン環境を使用することをお勧めします。 セキュリティに関するより広範な推奨事項の一部として `SeDebugPrivilege` を無効にするなど、他のシステム構成を有効にすることができます。

#### 特定のレジストリ キーの作成をブロックする

- **適用対象**: すべてのプロセス
- **プロセス**: N/A
- **操作**: レジストリの変更
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `HKCU\Environment\UserInitMprLogonScript`
    - `HKCU\Software\Microsoft\HtmlHelp Author\location`
    - `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Accessibility\ATs*\StartExe`
    - `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options*\Debugger`
    - `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\SilentProcessExit*\MonitorProcess`
- **攻撃面の縮小ルール**:
    - ASR ルールは、侵害のインジケーター (IOC) ではなく、攻撃手法をブロックします。
    - 特定のファイル拡張子をブロックすることは、デバイスの侵害を防ぐことがないため、常に役立つわけではありません。 攻撃者がペイロードの新しい種類の拡張機能を作成するまで、攻撃を部分的に阻止するだけです。
- **その他の推奨機能**:
    - Microsoft では、ウイルス対策、[クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)、[動作ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/client-behavioral-blocking)Microsoft Defender有効にすることを強くお勧めします。
    - Microsoft では、ランサムウェア攻撃に対するより高いレベルの保護を提供する、 [ランサムウェアに対する高度な保護](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#use-advanced-protection-against-ransomware) (`c1db55ab-c21a-4637-bb3f-a12568109d35`) を使用する ASR ルールなど、その他の防止対策をお勧めします。
    - Microsoft Defender for Endpointは、特定のアラートをトリガーする自動開始拡張機能ポイント (ASEP) 手法など、これらのレジストリ キーの多くを監視します。 使用されるレジストリ キーには、最小限のローカル 管理または信頼されたインストーラー特権が必要です。 Microsoft では、最小限の管理アカウントまたは権限を持つロックダウン環境を使用することをお勧めします。 セキュリティに関するより広範な推奨事項の一部として `SeDebugPrivilege` を無効にするなど、他のシステム構成を有効にすることができます。

#### 信頼されていないプログラムがリムーバブル ドライブから実行されないようにブロックする

- **適用対象**: USB からの信頼されていないプログラム
- **プロセス**:
    - `*`
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
- **攻撃面の縮小ルール**:
    - [USB から実行される信頼されていないプロセスと署名されていないプロセスをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-untrusted-and-unsigned-processes-that-run-from-usb) (`b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4`) という名前の ASR 規則を使用する
- **その他の推奨機能**:
    - Defender for Endpoint を使用した USB デバイスやその他のリムーバブル メディアのコントロールの詳細については、「[Microsoft Defender for Endpointのデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview)」を参照してください。

#### Mshta が特定の子プロセスを起動できないようにブロックする

- **適用対象**: Mshta
- **プロセス**:
    - `mshta.exe`
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `cmd.exe`
    - `powershell.exe`
    - `regsvr32.exe`
- **攻撃面の縮小ルール**: 子プロセスの mshta.exe を防ぐための特定の ASR 規則はありません。 この種類のコントロールは、 [Windows のエクスプロイト保護](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection) または [アプリケーションコントロール](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)で使用できます。
- **その他の推奨機能**:
    - アプリケーション制御を有効にして、mshta.exe がまったく実行されないようにします。 organizationで基幹業務アプリの *mshta.exeが*必要な場合は、mshta.exe が子プロセスを起動できないように特定のエクスプロイト保護規則を構成します。

#### 子プロセスの起動から Outlook をブロックする

- **適用対象**: Outlook
- **プロセス**:
    - `outlook.exe`
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `powershell.exe`
- **攻撃面の縮小ルール**:
    - ASR ルール [\[Office 通信アプリケーションの子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-communication-application-from-creating-child-processes) (`26190899-1602-49e8-8b27-eb1d0a1ce869`)] では、Office 通信アプリ (Outlook、Skype、Teams) が子プロセスを起動できなくなります。
- **その他の推奨機能**:
    - Microsoft では、PowerShell からの攻撃対象を最小限に抑えるために、 [PowerShell の制約付き言語モード](https://devblogs.microsoft.com/powershell/powershell-constrained-language-mode/) を有効にすることをお勧めします。

#### Office アプリが子プロセスを起動できないようにブロックする

- **適用対象**: Office
- **プロセス**:
    - `excel.exe`
    - `powerpnt.exe`
    - `winword.exe`
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `EQNEDT32.EXE`
    - `cmd.exe`
    - `mshta.exe`
    - `powershell.exe`
    - `regsrv32.exe`
    - `wscript.exe`
- **攻撃面の縮小ルール**:
    - ASR ルール [\[すべての Office アプリケーションで子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes) (`d4f940ab-401b-4efc-aadc-ad5f3c50688a`)] により、Office アプリが子プロセスを起動できなくなります。
- **その他の推奨機能**: N/A

#### Office アプリによる実行可能コンテンツの作成をブロックする

- **適用対象**: Office
- **プロセス**:
    - `winword.exe`
    - `powerpnt.exe`
    - `excel.exe`
- **操作**: ファイルの作成
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `C:\ProgramData**.com`
    - `C:\ProgramData**.exe`
    - `C:\ProgramData**.scf`
    - `C:\Users*AppData\Local\Temp**.com`
    - `C:\Users*\AppData**.exe`
    - `C:\Users*\AppData**.scf`
    - `C:\Users*\Desktop**.exe`
    - `C:\Users*\Downloads**.exe`
    - `C:\Users\Public**.exe`
- **攻撃面の縮小ルール**:
    - ASR ルール [\[Office アプリケーションによる実行可能コンテンツの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-creating-executable-content) (`3b576869-a4ec-4529-8536-b80a7769e899`)] では、Office アプリが悪意のある実行可能ファイルコンテンツをディスクに保存できないようにします。

#### 特定の種類のファイルの読み取りから Wscript をブロックする

- **適用対象**: Wscript
- **プロセス**:
    - `wscript.exe`
- **操作**: ファイルの読み取り
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
- `C:\Users*\AppData**.js`
- `C:\Users*\Downloads**.js`
- **攻撃面の縮小ルール**:
    - 信頼性とパフォーマンスの問題により、ASR ルールはプロセスが特定の種類のスクリプト ファイルを読み取るのを妨げることはできません。 ただし、次の ASR ルールは、これらのシナリオから発生する可能性がある攻撃ベクトルを防ぐのに役立ちます。
        - [ダウンロードした実行可能コンテンツの起動を JavaScript または VBScript でブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-javascript-or-vbscript-from-launching-downloaded-executable-content) (`d3e037e1-3eb8-44c8-a917-57927947596d`)
        - [難読化される可能性のあるスクリプトの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-execution-of-potentially-obfuscated-scripts) (`5beb7efe-fd9a-4556-801d-275e5ffc04cc`)
- **その他の推奨機能**:
    - 既定では、マルウェア対策スキャン インターフェイス (AMSI) では、さまざまなスクリプト (PowerShell、Windows スクリプト ホスト、JavaScript、VBScript など) をリアルタイムで検査できます。 詳細については、「 [マルウェア対策スキャン インターフェイス (AMSI)」](https://learn.microsoft.com/ja-jp/windows/win32/amsi/antimalware-scan-interface-portal)を参照してください。

#### 子プロセスの起動をブロックする

- **適用対象**: Adobe Acrobat
- **プロセス**:
    - `AcroRd32.exe`
    - `Acrobat.exe`
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセスまたはサービスの例**:
    - `cmd.exe`
    - `powershell.exe`
    - `wscript.exe`
- **攻撃面の縮小ルール**:
    - ASR ルール [\[Adobe Reader の子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-adobe-reader-from-creating-child-processes) (`7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c`)] では、Adobe Reader が子プロセスを起動できなくなります。
- **その他の推奨機能**: N/A

#### 実行可能コンテンツのダウンロードまたは作成をブロックする

- **適用対象**: CertUtil
- **プロセス**:
    - `certutil.exe`
- **操作**: ファイルの作成
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `*.exe`
- **攻撃面の縮小ルール**:
    - ASR ルールは、これらのシナリオをサポートしていません。これは、Microsoft Defenderウイルス対策保護に含まれているためです。
- **その他の推奨機能**:
    - Microsoft Defenderウイルス対策では、CertUtil が実行可能なコンテンツを作成またはダウンロードできなくなります。

#### プロセスによって重要なシステム コンポーネントが停止されないようにする

- **適用対象**: すべてのプロセス
- **プロセス**:
    - `*`
- **操作**: プロセスの終了
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `MsMpEng.exe`
    - `MsSense.exe`
    - `NisSrv.exe`
    - `csrss.exe`
    - `services.exe`
    - `smss.exe`
    - `svchost.exe`
    - `wininit.exe`
    - その他
- **攻撃面の縮小ルール**: ASR ルールは、Windows 組み込みのセキュリティ保護に含まれているため、これらのシナリオをサポートしていません。
- **その他の推奨機能**:
    - [早期起動マルウェア対策 (ELAM)](https://learn.microsoft.com/ja-jp/defender-endpoint/elam-on-mdav)
    - [保護プロセス ライト (PPL) と PPL マルウェア対策ライト](https://learn.microsoft.com/ja-jp/windows/win32/services/protecting-anti-malware-services-)
    - [システムガード](https://learn.microsoft.com/ja-jp/windows/security/hardware-security/how-hardware-based-root-of-trust-helps-protect-windows)

#### 特定の起動プロセスの試行をブロックする

- **適用対象**: 特定のプロセス
- **プロセス**: 特定のプロセス
- **操作**: プロセスの実行
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `tor.exe`
    - `bittorrent.exe`
    - `cmd.exe`
    - `powershell.exe`
    - その他
- **攻撃面の縮小ルール**:
    - 全体的に、ASR ルールはアプリケーション マネージャーとして機能するように設計されていません。
- **その他の推奨機能**:
    - ユーザーが特定のプロセスやプログラムを起動できないようにするには、 [Windows 用アプリケーションコントロールを使用します](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)。
    - アプリケーション制御メカニズムではありませんが、インシデント対応シナリオでは、[ファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)と[証明書](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)にMicrosoft Defender for Endpointの侵害インジケーター (IOC) を使用できます。

#### Microsoft Defenderウイルス対策構成に対する未承認の変更をブロックする

- **適用対象**: すべてのプロセス
- **プロセス**:
    - `*`
- **操作**: レジストリの変更
- **ファイル/フォルダー、レジストリ キー/値、プロセス、またはサービスの例**:
    - `HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\DisableAntiSpyware`
    - `HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\Policy Manager\AllowRealTimeMonitoring`
    - その他
- **攻撃面の縮小ルール**: ASR ルールは、これらのシナリオが Microsoft Defender for Endpoint の組み込み保護に含まれているため、対応していません。
- **その他の推奨機能**:
    - [Microsoft Defender for Endpointの改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)は、Microsoft Defenderウイルス対策に関連付けられているレジストリ キーに対する未承認の変更を防ぎます。 例:
    - ウイルス対策機能を無効にする
    - DisableAntiSpyware
    - リアルタイム監視を無効にする
    - オンアクセス保護を無効にする
    - 動作監視を無効にする
    - IOAV 保護を無効にする
    - その他
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/migrating-mde-server-to-cloud"} -->
## サーバーをMicrosoft Defender for EndpointからサーバーのMicrosoft Defenderに移行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/migrating-mde-server-to-cloud
- Summary: サーバーのMicrosoft Defender for EndpointからサーバーのMicrosoft Defenderにサーバーを移行する方法について説明します。

この記事では、サーバーを Defender for Endpoint から Defender for Servers に移行する方法について説明します。 開始する前に、サーバーの種類の 前提条件 と移行手順を確認してください。

[エンドポイントのDefender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)は、エンドポイント セキュリティ プラットフォームです。 これは、組織が高度な脅威を防ぎ、検出し、対応するのに役立ちます。 サーバーのエンドポイントライセンスのDefenderを使用すると、エンドポイントのDefenderにサーバーをオンボードできます。

[サーバーのDefender](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)は、Microsoft Defender for Cloudの一部[です](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)。 Defender for Cloudは、クラウド セキュリティ体制管理 (CSPM) とクラウド ワークロード保護 (CWP) を提供します。 クラウドセットアップの弱点を見つけ、マルチクラウド環境とハイブリッド環境全体のワークロードを保護するのに役立ちます。

どちらの製品もサーバー保護を提供しますが、サーバーのDefenderは、サーバーを保護するための主要なソリューションです。

### サーバーを Defender for Endpoint から Defender for Cloud に移行するにはどうすればよいですか?

エンドポイントのDefenderにサーバーがオンボードされている場合、移行手順はマシンの種類によって異なります。 ただし、すべてのマシンで一連の前提条件が共有されます。 Defender for Cloud は、[Microsoft Azure portal](https://portal.azure.com)のサブスクリプション ベースのサービスです。 Azure サブスクリプションで、Defender for Cloudとサーバープラン (プラン 1 またはプラン 2) のDefenderを有効にする必要があります。

#### Defender for Cloud を有効にする前に

Defender for Cloud を有効にする前に、ウイルス対策ポリシーを管理し、必要な除外を定義する方法を理解しておくことが重要です。 次の記事をご覧ください。

- [Microsoft Defender for Endpoint のセキュリティ設定管理を使用して Microsoft Defender Antivirus を管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)
- [ビジネスでMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/configuration-management-reference-microsoft-defender-antivirus)
- [Defender for Endpoint の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)
- [除外リファレンスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-configuration-reference)
- [リアルタイム保護に関連するパフォーマンスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-performance-issues)
- [Microsoft Defender ウイルス対策ソフトウェアの問題をトラブルシューティングするため、イベント ログとエラー コードをレビューする](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)

#### Azure VM とAzure以外のマシンに対して Defender for Servers を有効にする

Azure VM と [Azure Arc 対応サーバー](https://learn.microsoft.com/ja-jp/azure/azure-arc/servers/overview) を介して接続された Azure 以外のサーバーに対して Defender for Servers を有効にするには、次のガイダンスに従ってください。

1. Azureをまだ使用していない場合は、[Azure Well-Architected Framework](https://learn.microsoft.com/ja-jp/azure/architecture/framework/) に従って環境を計画してください。
2. サブスクリプションで [Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/get-started) を有効にします。
3. [サブスクリプションで Defender for Servers プランを有効にします](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/enable-enhanced-security)。 Defender for Servers プラン 2 を使用している場合は、マシンが接続されている Log Analytics ワークスペースでも有効にしてください。 Log Analytics ワークスペースでサーバー プラン 2 のDefenderを有効にすると、[ファイルの整合性の監視](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/file-integrity-monitoring-overview)などのオプション機能を使用できます。
4. サブスクリプションで [Defender for Endpoint 統合](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/integration-defender-for-endpoint) が有効になっていることを確認してください。 既存のAzure サブスクリプションがある場合は、次の図に示すように、**EWACS データへの MDE アクセスを許可し、EWACS** **の MDE 統合エージェントを許可**するための 1 つまたは両方のオプトイン ボタンが表示されることがあります。

    [Image: Defender for Endpoint 統合を有効にする方法を示すスクリーンショット。]

    環境内にこれらのオプトイン ボタンのいずれかが表示される場合は、両方の統合を有効にしてください。 新しいサブスクリプションでは、両方のオプションが既定で有効になり、ボタンは表示されません。
5. Azure Arcを使用する場合は、接続要件が満たされていることを確認します。 Defender for Cloudでは、オンプレミスおよび非AzureのすべてのマシンがAzure Arc エージェント経由で接続する必要があります。 Azure Arcでは、エンドポイントDefenderがサポートするすべてのオペレーティング システムがサポートされるわけではありません。 計画に関する詳細については、[Azure Arc のデプロイ](https://learn.microsoft.com/ja-jp/azure/azure-arc/servers/plan-at-scale-deployment)を参照してください。
6. (*推奨*)Defender for Cloud で脆弱性の結果を確認する場合は、Defender for Cloud で [脆弱性評価](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/monitoring-components?tabs=autoprovision-va#vulnerability-assessment) を有効にしてください。

    [Image: 脆弱性管理を有効にする方法を示すスクリーンショット。]

### 既存のAzure VM を Defender for Cloud に移行操作方法

Azure VM の場合、追加の手順は必要ありません。 これらのデバイスは、Azure プラットフォームと Defender for Cloud の間のネイティブ統合により、Defender for Cloud に自動的にオンボードされます。

「[Defender for Endpoint を使用して、Azure以外のマシンを Microsoft Defender for Cloud に接続する」を参照](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)してください。

### 操作方法オンプレミスのマシンを Defender for Servers に移行しますか?

オンプレミスのマシンの場合、いくつかのオンボード オプションがあります。

- Defender for Cloud で直接オンボード機能を使用する。 「[Defender for Endpoint を使用して、Azure以外のマシンを Microsoft Defender for Cloud に接続する」を参照](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)してください。
- Azure Arc を使用してAzureへの接続を作成します。「[Azure以外のマシンをクラウドのMicrosoft Defenderに接続する」を参照してください](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-machines)。

### AWS または GCP 環境から VM を移行操作方法

Amazon Web Services (AWS) または Google Cloud Platform (GCP) を使用している場合は、次の手順に従って VM を移行します。

1. サブスクリプションにマルチクラウド コネクタを作成します。 詳細については、 [AWS アカウント](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-aws?pivots=env-settings) または [GCP プロジェクト](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-gcp?pivots=env-settings)を参照してください。
2. コネクタで、[AWS コネクタ](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-aws?pivots=env-settings#prerequisites)または [GCP コネクタ](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-gcp?pivots=env-settings#configure-the-servers-plan)のサーバーのDefenderをオンにします。
3. Azure Arc エージェントのコネクタ、エンドポイント拡張機能のDefender、脆弱性評価の自動プロビジョニングを有効にします。 サーバー プラン 2 のDefenderを使用する場合は、エージェントレス コンピューターのスキャンも有効にします。

    [Image: Azure Arc エージェントの自動プロビジョニングを有効にする方法を示すスクリーンショット。]

マルチクラウドサポートと非Azureマシンのオンボードの詳細については、[Defender for Cloudのマルチクラウド機能](https://aka.ms/mdcmc)と[、Azure以外のマシンをMicrosoft Defender for Cloudに接続する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-machines)方法に関するページを参照してください。

### すべての移行手順が完了するとどうなりますか?

移行手順を完了すると、Defender for Cloud Windows (`MDE.Windows`) または Linux (`MDE.Linux`) のエンドポイント拡張機能のDefenderを、Azure VM と Arc に接続されたAzure以外のマシンにデプロイします。 これには、AWS と GCP の VM が含まれます。

拡張機能は管理インターフェイスとして機能します。 オペレーティング システム内の Endpoint インストール スクリプトのDefenderをラップし、その状態をAzure管理プレーンに報告します。 Defender for Endpoint がすでにインストールされている場合、プロセスによってそれが検出され、Defender for Endpoint サービス タグを追加することで Defender for Cloud に接続されます。

一部のデバイスでは、従来の Log Analytics ベースの Defender for Endpoint ソリューションで Windows Server 2012 R2 または Windows Server 2016 を実行している可能性があります。 これらのデバイスの場合、Defender for Cloudはエンドポイント[統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)のDefenderをデプロイします。 その後、それらのマシンでレガシ プロセス (`MsSense.exe`) を停止して無効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/migration-guides"} -->
## Microsoft Defender for Endpointに移行するための移行とセットアップ ガイド - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/migration-guides
- Summary: Microsoft Defender XDR以外のソリューションからMicrosoft Defender for Endpointに切り替える方法について説明します

### 移行とセットアップ ガイド

Defender for Endpoint への移行を検討している場合は、役立つガイダンスがあります。 次の表で、シナリオを確認します。 状況を最も適切に表すシナリオを選択し、推奨されるガイダンスを参照してください。

| シナリオ | ガイダンス |
| --- | --- |
| Microsoft 以外のエンドポイント保護ソリューションを使用しており、既存のソリューションと共に Defender for Endpoint を試す必要があります。 | [Microsoft Defender for Endpoint を他のセキュリティ ソリューションと併用する](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side) |
| エンドポイント保護ソリューションがまだ用意されておらず、Defender for Endpoint の詳細を知りたい場合。 環境で展開する前に、Defender for Endpoint のしくみを確認する必要があります。 | [Microsoft Defender for Endpoint 評価ラボ](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus) |
| デプロイを開始したばかりですが、使用するガイダンスが不明であり、適切なデプロイの決定を行うのに役立つウィザード主導のアプローチが必要です。 | [Microsoft 365 および Office 365 製品の高度な展開ガイド](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/setup-guides-for-microsoft-365) |
| 既に Defender for Endpoint があり、すべてを設定して構成するためのヘルプが必要です。 | [Microsoft Defender for Endpoint 展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide) |
| Microsoft 以外のエンドポイント保護ソリューションから Defender for Endpoint に切り替える予定です。これには、Microsoft Defenderウイルス対策が含まれます。 移行プロセスの概要と切り替え方法を確認する必要があります。 | [Microsoft Defender for Endpointに切り替える](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-overview) |
| Defender for Endpoint に既に移行またはオンボードされています。 セキュリティ設定の管理、より多くの機能の構成、セキュリティ ポリシーの微調整など、次の手順に関するヘルプが必要です。 | [Defender for Endpoint の一般的な設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/preferences-setup) |
| 以前は Microsoft Defender for Endpoint Server を使用していましたが、現在はサーバーを Microsoft Defender for Cloud に移動しています。 | [Microsoft Defender for Endpoint から Microsoft Defender for Cloud へのサーバーの移行](https://learn.microsoft.com/ja-jp/defender-endpoint/migrating-mde-server-to-cloud) |

### フィードバックはありますか?

ご意見をお寄せください。 ページの下部にフィードバックを送信します。 引き続き改善し、移行ガイダンスに追加するため、フィードバックを考慮に入れます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/minimum-requirements"} -->
## Microsoft Defender for Endpoint の最小要件 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements
- Summary: Defender for Endpoint へのデバイスのオンボードに関するライセンスとその他の要件について理解する

Defender for Endpoint へのデバイスのオンボードには、いくつかの最小要件があります。 この記事では、ライセンス、ハードウェアとソフトウェアの要件、およびデバイスのオンボードに必要なその他の構成設定について説明します。

ヒント

- Defender for Endpoint の最新の機能強化については、「 [Defender for Endpoint Tech Community](https://techcommunity.microsoft.com/t5/Windows-Defender-Advanced-Threat/ct-p/WindowsDefenderAdvanced)」を参照してください。
- Defender for Endpoint が業界をリードする光学機能と検出機能を示す方法については、「 [MITRE ATT からの分析情報」&CK ベースの評価に関](https://cloudblogs.microsoft.com/microsoftsecure/2018/12/03/insights-from-the-mitre-attack-based-evaluation-of-windows-defender-atp/)するページを参照してください。
- 中小企業向けのエンドポイント保護をお探しの場合は、「[Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)と[Defender for Business要件](https://learn.microsoft.com/ja-jp/defender-business/mdb-requirements)」を参照してください。

#### ライセンスの要件

- Defender for Endpoint に [サーバーをオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-windows-server) するには、サーバー ライセンスが必要です。 次の項目から選択できます。

    - [Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) の一部として提供される Microsoft Defender for Servers Plan 1 または Plan 2
    - Microsoft Defender for Endpoint Server
    - [Microsoft Defender for Business servers](https://learn.microsoft.com/ja-jp/defender-business/get-defender-business) (中小企業のみ)

Microsoft Defender for Endpointのライセンス要件の詳細については、「[Microsoft Defender for Endpoint ライセンス情報](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance#microsoft-defender-for-endpoint)」を参照してください。

詳細なライセンス情報については、[製品条項サイト](https://www.microsoft.com/licensing/terms/)を参照し、アカウント チームと協力して使用条件の詳細を確認してください。

### ブラウザー要件

Microsoft Edge、インターネット エクスプローラー 11、または HTML 5 準拠の Web ブラウザーを使用して、Microsoft Defender ポータルでMicrosoft Defender for Endpoint[やその他の](https://learn.microsoft.com/ja-jp/defender-xdr/)Microsoft Defender XDRエクスペリエンスにアクセスします。

### ハードウェア要件とソフトウェア要件

ネットワーク上のデバイスは、この記事に記載されているオペレーティング システムのいずれかを実行している必要があります。 新しい機能は、通常、ベンダーがサポートするオペレーティング システムでのみ提供されます。 詳細については、「[プラットフォーム別のサポートされているMicrosoft Defender for Endpoint機能](https://learn.microsoft.com/ja-jp/defender-endpoint/supported-capabilities-by-platform)」を参照してください。 Microsoft では、任意のオペレーティング システムで利用可能な最新のセキュリティ パッチをインストールすることをお勧めします。

#### Defender for Endpoint でサポートされている Windows バージョン

重要

OS のサポートが終了した後も、Microsoft Windows を引き続き使用できます。ただし、オペレーティング システム自体の品質更新プログラム、新機能または更新された機能、またはセキュリティ更新プログラムは受け取らなくなります。 ただし、Microsoft Defender for Endpointによって保護されたデバイスは、検出と保護機能を最新の状態に保ち、既存のチャネルを通じて定期的な製品更新プログラムを受け取り続けます。

- Windows 10および 11 Enterprise、IoT Enterprise、Education、Pro、Pro Education ([Windows on Arm を](https://learn.microsoft.com/ja-jp/windows/arm/overview)含む)
- [Windows Enterprise LTSC 2016 (以降)](https://learn.microsoft.com/ja-jp/windows/whats-new/ltsc/)
- [Windows Enterprise マルチセッション](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/windows-multisession-faq)
- [Defender デプロイ ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用してオンボードする場合は、Windows 7 SP1 Pro および Enterprise が対象です。
- Windows 8.1 Pro、Enterprise では、[Log Analytics](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/log-analytics-agent) / [Microsoft Monitoring Agent](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows) (MMA) を使用してオンボードする必要があります。
- Windows Server

    - Windows Server 2012 R2 以降 (Core インストールの種類を含む)
    - Windows Server 半期チャネル、バージョン 1803 以降
    - Windows Server 2008 R2 SP1。[Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用してオンボードする場合。
- [Windows 365](https://learn.microsoft.com/ja-jp/windows-365/)クラウド PC と、前述のオペレーティング システム/バージョンのいずれかを実行している[サポートされているAzure (Windows) Virtual Desktop](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/) マシン
- [Azure Local](https://learn.microsoft.com/ja-jp/azure/azure-local) Azure Stack HCI OS バージョン 23H2 以降を実行しているノード

注:

サービスの中断を回避するには、[Microsoft Monitoring Agent](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows) (MMA、Log Analytics または Azure Monitor エージェントとも呼ばれます) を最新の状態に保ってください。

これらの古いオペレーティング システムにマルウェア対策保護を追加するには、[System Center Endpoint Protection](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel#configure-and-update-system-center-endpoint-protection-clients)を使用できます。

#### Defender for Endpoint でサポートされているその他のオペレーティング システム

- [Mac](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac) (クライアント デバイス)
- [Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Linux 用 Windows サブシステム](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-plugin-wsl)
- [Android](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)
- [iOS](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios)

注:

- Android、iOS、macOS のLinuxディストリビューションとバージョンが Defender for Endpoint と互換性があることを確認してください。
- Windows 10 IoT EnterpriseはMicrosoft Defender for Endpointでサポートされている OS であり、OEM/ODM が製品またはソリューションの一部として配布できるようにしますが、お客様はホスト ベースのインストール済みソフトウェアとサポート可能性に関する OEM/ODM のガイダンスに従う必要があります。
- Windows のモバイル バージョン (Windows CEやWindows 10 Mobileなど) を実行するエンドポイントはサポートされていません。
- Windows 10 Enterprise 2016 LTSBを実行Virtual Machines、Microsoft 以外の仮想化プラットフォームで使用するとパフォーマンスの問題が発生する可能性があります。
- 仮想環境の場合は、Windows 10 Enterprise LTSC 2019 以降を使用することをお勧めします。
- [Defender for Endpoint プラン 1 とプラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) には、サーバー ライセンスは含まれていません。 これらのプランにサーバーをオンボードするには、サーバー プラン 1 のMicrosoft Defenderやプラン 2 ([Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) オファリングの一部) などの別のライセンスが必要です。 詳細を見る。 「[Microsoft Defender for Endpoint のオンボード エクスペリエンスを使用してサーバーをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-windows-server)」を参照してください。
- organizationが中小企業の場合は、「[Microsoft Defender for Business要件](https://learn.microsoft.com/ja-jp/defender-business/mdb-requirements)」を参照してください。
- サポートされているエディションにアップグレードされた Windows 11 24H2 Home デバイスでは、オンボードする前に次のコマンドの実行が必要になる場合があります: `DISM /online /Add-Capability /CapabilityName:Microsoft.Windows.Sense.Client~~~~`。 エディションのアップグレードと機能の詳細については、「 [Windows の機能](https://learn.microsoft.com/ja-jp/windows-hardware/manufacture/desktop/windows-features?view=windows-11&preserve-view=true)」を参照してください。

#### ハードウェア要件

Windows デバイス上の Defender for Endpoint の最小ハードウェア要件は、オペレーティング システム自体の要件と同じです (つまり、オペレーティング システムの要件に加えて要件はありません)。

- コア数: 最小 2 個、優先 4 個
- メモリ: 最小 1 GB、推奨される 4 GB

#### ネットワークとデータ ストレージと構成の要件

オンボード ウィザードを初めて実行する場合は、Microsoft Defender for Endpoint 関連の情報を保存する場所 (欧州連合、英国、または米国のデータセンター) を選択する必要があります。

注:

- 初回セットアップ後にデータ ストレージの場所を変更することはできません。
- Microsoft がデータを保存する場所と方法の詳細については、「[Microsoft Defender for Endpoint のデータ ストレージとプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を確認してください。

##### IP スタック

Defender for Endpoint クラウド サービスへの通信が期待どおりに機能するには、デバイスでインターネット プロトコル バージョン 4 (IPv4) スタックを有効にする必要があります。

または、インターネット プロトコル バージョン 6 (IPv6) のみの構成を使用する必要がある場合は、DNS64/NAT64 などの動的 IPv6/IPv4 移行メカニズムを追加して、他のネットワーク再構成なしで Microsoft 365 へのエンドツーエンドの IPv6 接続を確保することを検討してください。

##### インターネット接続

デバイス上のインターネット接続は、直接またはプロキシ経由で行う必要があります。

その他のプロキシ構成設定の詳細については、「 [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)」を参照してください。

### Microsoft Defender ウイルス対策の構成要件

Defender for Endpoint エージェントは、Microsoft Defenderウイルス対策によってファイルをスキャンし、それらに関する情報を提供します。

Microsoft Defenderウイルス対策がアクティブなマルウェア対策ソリューションであるかどうかに関係なく、Defender for Endpoint デバイスでセキュリティ インテリジェンス更新プログラムを構成します。 詳細については、「[Microsoft Defender ウイルス対策の更新プログラムを管理してベースラインを適用する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

組織で Microsoft Defender Antivirus がアクティブなマルウェア対策ソフトウェアではなく、Microsoft Defender for Endpoint サービスを使用している場合、Microsoft Defender Antivirus はパッシブ モードになります。

組織でグループ ポリシーまたはその他の方法を使用して Microsoft Defender Antivirus を無効にしている場合は、オンボードされたデバイスをそのグループ ポリシーの適用対象から除外する必要があります。

サーバーをオンボードする場合、Microsoft Defender Antivirus がサーバーでアクティブなマルウェア対策ソフトウェアではない場合は、Microsoft Defender Antivirus がパッシブ モードで実行されるように構成するか、アンインストールしてください。 構成はサーバーのバージョンによって異なります。 詳細については、「[Microsoft Defender ウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

注:

通常のグループ ポリシーは改ざん防止には適用されません。改ざん防止がオンの場合、Microsoft Defenderウイルス対策設定の変更は無視されます。 [「改ざん防止を有効にするとどうなる](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#what-happens-when-tamper-protection-is-turned-on)か」を参照してください。

### Microsoft Defender ウイルス対策の起動時マルウェア対策 (ELAM) ドライバーが有効になっている

デバイスでプライマリマルウェア対策製品としてMicrosoft Defenderウイルス対策を実行している場合は、Defender for Endpoint エージェントが正常にオンボードされます。

Microsoft 以外のマルウェア対策クライアントを実行していて、Mobile デバイス管理 ソリューションまたは Microsoft Configuration Manager (現在のブランチ) を使用している場合は、Microsoft Defenderウイルス対策 ELAM ドライバーが有効になっていることを確認する必要があります。 詳細については、「[Microsoft Defenderウイルス対策がポリシーによって無効になっていないことを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mobile-dynamic-preview-rings-configure"} -->
## モバイルでMicrosoft Defenderの動的プレビュー リングを構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-dynamic-preview-rings-configure
- Summary: 動的プレビュー リングを使用して、Android および iOS で選択したユーザー グループの運用Microsoft Defenderモバイル アプリでプレビュー機能を有効にする方法について説明します。

多くの場合、組織は、新しいエクスペリエンスと機能を広範に展開する前に検証する必要があります。 従来、この検証では、アプリの個別のプレビュー ビルドを配布し、より多くの登録または配布プロセスを管理する必要があります。

ダイナミックプレビューリングは、別々のプレビュービルドを配布することなく、AndroidおよびiOSデバイスで今後のMicrosoft Defenderモバイル体験を評価できます。 管理デバイスや管理アプリに対して、Microsoft Intuneの[アプリ設定ポリシー](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/overview)を使用して、パイロットグループのプレビュー機能をMicrosoft Defenderの本番版で有効化します。 パイロットグループ以外のユーザーは引き続き一般利用可能な機能のみを受け取ります。 Microsoft Defenderアプリの上部にある黄色いバナーはプレビュー機能が有効であることを示しており、これは非本番版の動作と一致しています。

Intuneはアプリの設定ポリシーからMicrosoft Defenderアプリに`DefenderPreview`設定を提供します。 `1`の値は動的プレビューを可能にします。 `0`の値、つまりポリシーからキーを削除すると、アプリは本番機能に戻されます。

ダイナミックプレビューリングの利点は以下の通りです:

- プレビューテストのためにMicrosoft Defenderモバイルアプリの非本番ビルドを配布する必要がなくなります。
- プライバシーの問題に対処する MDM 以外のシナリオで Android テスト用の個人用 Gmail ID を収集する必要がなくなります。
- 既存の構成ポリシー ワークフローを使用してテストを高速化します。

動的プレビューリングの制限は以下の通りです:

- 現在、動的プレビューリングは個別のプレビュー機能を独立して有効・無効にすることはできません。 プレビュー参加は、プレビュー対象ユーザー レベルで割り当てられます。
- Androidでは、[Microsoftのトンネル](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-tunnel/overview)機能(専用またはMicrosoft Defenderとの両方で)を使うと動的プレビューリングは動作しません。

Important

動的プレビューでは、一般公開前にプレビュー機能に早期にアクセスできます。 プレビュー機能は評価目的で提供され、既知または不明な問題、制限事項、不完全な機能が含まれている可能性があります。 他のプレビュー プログラムと同様に、プレビュー機能は運用環境での使用を目的とせず、一般公開前に変更される可能性があります。

プレビュー機能でのみ発生する問題のサポートおよび対応プロセスは、一般公開されている機能のプロセスとは異なる場合があります。 一般公開 (運用) 機能で問題が再現可能でない限り、標準インシデント管理 (ICM) サービス レベル アグリーメント (SLA) コミットメントは適用されない場合があります。

プレビュー機能のセットは時間とともに変化します。

### Requirements

- Microsoft Defender for Endpointは、マネージド モバイル デバイスに展開する必要があります。

    IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、単独のサブスクリプションやアドオンとしてIntuneを購入することも可能です。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。
- Microsoft Intuneアプリケーション[マネージャーの役割](https://learn.microsoft.com/ja-jp/intune/fundamentals/role-based-access-control/ref-built-in-roles#application-manager)、または同等の**マネージドアプリ**および**モバイルアプリの**権限を持つカスタムIntune役割に割り当てられたアカウントです。
- プレビュー検証に参加するユーザーやグループを特定します。 既存グループにポリシーを割り当てるためにMicrosoft Entraの役割は必要ありません。 グループを作成したりメンバーシップを管理したりするには、Microsoft Entraの適切な権限(例えば**グループ管理者**ロール)が必要で、またはグループの所有者である必要があります。

#### サポートされているプラットフォーム

- Android
- iOS/iPadOS

両方のプラットフォームで、マネージドデバイスやマネージドアプリに対してMicrosoft Intuneアプリ設定ポリシーを使って`DefenderPreview`設定を提供してください。

### Android で動的プレビュー リングを構成する

Android の `DefenderPreview` キーは、マネージド デバイス ポリシーまたはマネージド アプリ ポリシーを使用して構成します。

#### MDM を使用して Android で構成する

Note

ポリシーを作成する前に、管理されたGoogle Playから**Defender: Antivirus**を追加・承認し、それをIntuneと同期してください。 同期後、アプリはIntune上で**Microsoft Defender: Antivirus**として表示されます。 マネージドGoogle PlayからAndroidアプリが同期されていない場合、ターゲットアプリリストは空で、「マネージドされたGoogle PlayストアからAndroidアプリを追加していません」というメッセージが表示されます。デプロイ手順については、「[Microsoft IntuneでAndroidでMicrosoft Defender for Endpointをデプロイ](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/deploy-android)する」をご覧ください。

登録済みAndroidデバイスでは、 **管理デバイス** アプリの設定ポリシーを使ってダイナミックプレビューを有効にすることができます。 詳細な手順については、「 [App Configuration Policyを作成](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-android#create-an-app-configuration-policy) 」または [「Update a app configuration policy](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/overview) 」(リンクは Intune ドキュメント内の新しいタブを開く)を参照してください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**アプリ |Microsoft Intune**管理センターの設定ページ[https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/~/appConfigurationPolicies](https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/%7E/appConfigurationPolicies)で、「**デバイスを作成**&gt;**管理**」を選択します。
- **[プラットフォーム]**: **[Android エンタープライズ]** を選択します。
- **プロファイルの種類**: 次のいずれかの値を選択します。
    - **すべてのプロファイルの種類**: サポートされているすべての登録の種類にポリシーを適用します。
    - **フルマネージド、専用、および企業所有の仕事用プロファイル専用**: 企業所有の個人利用可能 (COPE) デバイス、および企業所有のビジネス専用 (COBO) デバイスの場合。
    - **個人所有の仕事用プロファイルのみ**: 私物デバイスの持ち込み（BYOD）デバイス向け。
- **ターゲットアプリ** **:選択アプリ**を選択し、**Microsoft Defender: Antivirus**を見つけて選択し**、OK**を選択します。

ポリシーを作成または修正する際は、 **設定** セクションの以下の特定設定をご利用ください。

1. **構成設定の形式**: [ **構成デザイナーの使用**] を選択し、[ **追加**] を選択します。
2. 表示されたポップアップで、検索ボックスを使用して**Defenderプレビュー**を検索し、結果から **[プレビュー] Defenderプレビュー**を選択し、[**OK] を選択します**。
3. **プレビュー Defender**プレビュー項目で、**設定値を**`1`に設定します(デフォルト値は`0`)。

ポリシーが適用されていることを確認するには、 **DefenderPreview** が存在し、ターゲット デバイスで `1` に設定されていることを確認します。

#### MAM を使用して Android で構成する

管理アプリ設定ポリシーを使って、登録済みまたは非登録のAndroidデバイスで動的プレビューを有効にすることができます。 詳細な手順については、「 [管理アプリのためのアプリ構成ポリシーを追加](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-apps#add-an-app-configuration-policy-for-managed-apps-on-iosipados-and-android-devices) 」または [「App Configuration Policyの更新](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/overview) 」(Intuneドキュメント内の新しいタブを開くリンク)を参照してください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**アプリ |Microsoft Intune**管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/~/appConfigurationPolicies](https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/%7E/appConfigurationPolicies)設定ページで、「**アプリを作成**&gt;**管理アプリ**」を選択します。
- **ターゲット ポリシー:** **選択したアプリ** が選択されていることを確認します。
- **パブリック アプリ**: [**パブリック アプリの選択**] を選択し、[**エンドポイント Android] Microsoft Defender**検索して選択し、[選択] を**選択します**。

ポリシーを作成または修正する際は、 **一般的な設定** セクションで以下の特定設定を使用してください。

- **[名前**]: 「 `DefenderPreview`」と入力します。
- **値**:「`1`」と入力します。

### iOS で動的プレビュー リングを構成する

管理対象デバイス ポリシーまたはマネージド アプリ ポリシーを使用して、iOS の `DefenderPreview` キーを構成します。

#### MDM を使用して iOS で構成する

Note

ポリシーを作成する前に、Apple App Store から Intune にMicrosoft Defender アプリを追加して、ターゲット アプリの一覧に表示されるようにします。 iOS ストア アプリが Intune に追加されていない場合、ターゲット アプリの一覧は空になり、アプリを選択できません。 デプロイ手順については、「Microsoft Intuneを使用[して iOS にMicrosoft Defender for Endpointをデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install)する」を参照してください。

登録済みiOSデバイスで **Managed Devices** アプリの設定ポリシーを使って動的プレビューを有効にすることができます。 詳細な手順については、「 [App Configuration Policyを作成](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-ios#create-an-app-configuration-policy) 」または [「Update a app configuration policy](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/overview) 」(リンクは Intune ドキュメント内の新しいタブを開く)を参照してください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**アプリ |Microsoft Intune**管理センターの設定ページ[https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/~/appConfigurationPolicies](https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/%7E/appConfigurationPolicies)で、「**デバイスを作成**&gt;**管理**」を選択します。
- **プラットフォーム**: **[iOS/iPadOS]** を選択します。
- **ターゲット アプリ**: [**アプリの選択] を選択**し、[**Microsoft Defender: セキュリティ**] を見つけて選択し、[**OK] を選択します**。

ポリシーを作成または変更する際は、以下の特定の設定をご利用ください:

- **構成設定の形式**: [ **構成デザイナーを使用する**] を選択します。
- **構成キー**: 「 `DefenderPreview`」と入力します。
- **値の種類**: **整数**を選択します。
- **構成値**: `1`を入力します。

ポリシーが適用されていることを確認するには、 **DefenderPreview** が存在し、ターゲット デバイスで `1` に設定されていることを確認します。

#### MAM を使用して iOS で構成する

登録済みまたは未登録のiOSデバイスで、 **管理アプリ** 設定ポリシーを使って動的プレビューを有効にすることができます。 詳細な手順については、「 [管理アプリのためのアプリ構成ポリシーを追加](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-apps#add-an-app-configuration-policy-for-managed-apps-on-iosipados-and-android-devices) 」または [「App Configuration Policyの更新](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/overview) 」(Intuneドキュメント内の新しいタブを開くリンク)を参照してください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**アプリ |Microsoft Intune**管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/~/appConfigurationPolicies](https://intune.microsoft.com/#view/Microsoft_Intune_Apps/ConfigPoliciesMenu/%7E/appConfigurationPolicies)設定ページで、「**アプリを作成**&gt;**管理アプリ**」を選択します。
- **ターゲット ポリシー:** **選択したアプリ** が選択されていることを確認します。
- **パブリック アプリ**: [**パブリック アプリの選択**] を選択し、**エンドポイント iOS/iPadOS Microsoft Defender**検索して選択し、[**選択**] を選択します。

ポリシーを作成または修正する際は、 **一般的な設定** セクションで以下の特定設定を使用してください。

- **[名前**]: 「 `DefenderPreview`」と入力します。
- **値**:「`1`」と入力します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mobile-pretest-android"} -->
## Google Play のプレプロダクション トラックを使用して、Android デバイスに Microsoft Defender for Endpoint のプレリリース ビルドをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-pretest-android
- Summary: Google Play 実稼働前トラックを使用して、Android 上のMicrosoft Defender for Endpoint用のセキュリティで保護されたプレリリース テスト環境を設定します。 Android Enterprise および MAM シナリオでの制限付きユーザー ロールアウトとカスタム APK 展開の手順が含まれています。

Google Play の実稼働前トラックを使用して、Android 上の Microsoft Defender for Endpoint のプレリリース バージョンを安全にテストするために、セキュリティで保護された環境をセットアップする方法について説明します。 このガイドは、組織内のすべてのユーザーに完全に展開する前に、エンドポイント Android パッケージ キット (APK) ファイルのプレリリース ビルドまたはカスタム Defenderを限られた数のユーザーに展開する場合に役立ちます。

次の手順では、プレリリース テストまたはカスタム APK デプロイ用に環境を設定する方法について説明します。 これらの手順は、次の方法でMicrosoft Defender for Endpointにオンボードされている Android デバイス用です。

- Android Enterprise シナリオ
- モバイル アプリケーション管理 (MAM) 登録シナリオ

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### Android Enterprise シナリオでテスト環境を設定する

プレリリース テスト用に環境を設定するには、次の手順に従います。

1. Microsoft サポートに問い合わせて、所属組織の Google Play ストアの組織 ID を伝え、確認を待ってください。 ID は、情報を包含リストに追加し、プレリリース ビルドをテストに使用できるようにするために必要です。 組織 ID は、Microsoft Intune 管理 センターの [**アプリ] &gt; [Android &gt;追加] - [アプリの種類] &gt;&gt; [マネージド Google Play] の下**にある [アプリの種類] で確認し、右上隅にあるアイコンを選択します。 次のスクリーンショットは、Microsoft Intune管理センターで組織 ID アイコンを見つける場所を示しています。

    [Image: 組織 ID を強調表示Microsoft Intune管理センターのスクリーンショット]
2. マネージド Google Play アプリをIntuneと同期します。 詳細については、「[マネージド Google Play アプリをIntuneと同期](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/apps-add-android-for-work#sync-a-managed-google-play-app-with-intune)する」を参照してください。 次のスクリーンショットは、Microsoft Intune管理センターの同期プロセスを示しています。

    [Image: Microsoft Intune管理センターでマネージド Play 用のアプリを選択するスクリーンショット]

    [Image: マネージド プレイ ストアの [同期] オプションを強調表示しているスクリーンショット]
3. [Microsoft Intune 管理 センター](https://intune.microsoft.com/)でグループを作成します。
4. Microsoft Intune管理センターで、[**アプリ] &gt; [すべてのアプリ]** に移動し、*Microsoft Defender: ウイルス対策*を検索します。
5. [**プロパティ**] ウィンドウで、[**割り当て]** の横にある **[編集]** を選択し、[*登録済みデバイスで使用可能]* の下にユーザー グループを追加します。

    [Image: Microsoft Defenderウイルス対策プロパティを強調表示しているスクリーンショット]
6. [ **アプリケーションの編集** ] の一覧で、追加したグループを選択して [ **割り当ての編集** ] ウィンドウを開きます。
7. [割り当ての編集] ウィンドウで、モードとして [ **インクルード** ] を選択します。 次に、[トラック] ドロップダウン リストで [**カスタム テスト トラック (数値)]** を選択します。 次に、[ **Update priority]\(優先度の更新\**) で [既定値] を選択します。

    [Image: 必要な[割り当て設定の編集]のスクリーンショット]
8. [ **確認と保存]** を選択して、詳細を確認して保存します。

アプリを同期してユーザー グループに割り当てた後、ユーザー グループのメンバーが Android デバイスでプレリリース ビルドをテストするには、次の手順が必要です。

1. Android デバイスでMicrosoft Intune ポータル サイトを開き、プレリリース ビルドに割り当てられているユーザー グループの一部であるユーザー アカウントでサインインします。
2. デバイスのマネージド セクションで、**Play ストア** アプリを開き、*Microsoft Defender: ウイルス対策*を検索します。
3. アプリを選択し、[ **インストール] を選択** して、プレリリース ビルドをデバイスにインストールします。
4. アプリを開き、プレリリース ビルドに割り当てられたユーザー グループの一部であるユーザー アカウントでサインインします。
5. プロンプトに従ってオンボード プロセスを完了します。

### MAM 登録シナリオでテスト環境を設定する

プレリリース テスト用に環境を設定するには、次の手順に従います。

1. organizationの Google グループを作成します。これは、情報を包含リストに追加し、プレリリース ビルドをグループで使用できるようにするために必要です。 Google グループを作成するには、「グループを [作成してグループ設定を選択](https://support.google.com/groups/answer/2464926)する」を参照してください。 作成したグループが Google グループの一覧に表示されます。 次のスクリーンショットは、Google グループリストの Google グループを示しています。

    [Image: リストに追加された Google グループを強調表示しているスクリーンショット]
2. Microsoft サポートに連絡して、organizationの Google グループ名を指定し、確認を待ちます。 次に、 [Google Play プレリリース テスト ページのリンク](https://play.google.com/apps/testing/com.microsoft.scmx?pli=1) を Google グループのメンバーに送信して、プレリリース ビルドをダウンロードできるようにします。
3. プレリリース ビルドをテストしているユーザーは、Google グループの一部である Google アカウントを使用して Google Play ストアにサインインする必要があります。
4. [Google Play プレリリース テスト ページ](https://play.google.com/apps/testing/com.microsoft.scmx?pli=1)からプレリリース ビルドを検索してダウンロードします。 その後、ユーザーは *[テスト プログラムへようこそ*] ページにリダイレクトされ、Microsoft Defender: ウイルス対策のインストール ページにリダイレクトされます。 次のスクリーンショットは、テスト プログラムのウェルカム ページと Microsoft Defender: ウイルス対策のインストール ページを示しています。

    [Image: Microsoft Defender ウイルス対策のプレリリース ビルドをテストするためのウェルカム ページのスクリーンショット]

    [Image: Google Play ストアの Microsoft Defender ウイルス対策のプレリリース バージョンのスクリーンショット]
5. 職場または会社のアカウントを使用して Defender アプリにサインインします。 次に、プロンプトに従ってオンボード プロセスを完了します。

    [Image: [Microsoft Defender ウイルス対策サインイン] ページのスクリーンショット]
6. 正常にオンボードされると、アプリの上部にラベルが表示され、プレリリース バージョンが実行されていることを示します。 次のスクリーンショットは、プレリリース バージョンが実行されていることを示すラベルを示しています。

    [Image: デバイスにインストールされている Microsoft Defender ウイルス対策のプレリリース バージョンのスクリーンショット]

ヒント

Google グループのユーザーが正しいプレリリース ビルドを表示またはダウンロードできない場合は、そのユーザーがプレリリース ビルドに割り当てられている Google グループのメンバーであることを確認してください。 また、Microsoft Intune 管理 センターから Google Play アプリを同期することもできます。 ユーザーは、Android デバイス上の Google Play ストア アプリのキャッシュとデータをクリアすることもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mobile-resources-defender-endpoint"} -->
## モバイル デバイス用のMicrosoft Defender for Endpoint用リソース - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-resources-defender-endpoint
- Summary: モバイル デバイス上の Defender for Endpoint のすべての機能の構成とプライバシー設定について説明します。

Microsoft Defender for Endpointは、モバイル デバイスで複数の機能を提供します。 これらの機能の一部は既定に設定されており、管理者の構成が必要な機能もあります。 次の表は、Android と iOS でMicrosoft Defender for Endpointに関連するリソースを構成する方法を示しています。

### 機能の構成

| 構成 | 説明 | Android AE 構成キー | Android MAM | iOS |
| --- | --- | --- | --- | --- |
| Web 保護 | 管理者はこの設定を使用して、Web 保護機能を変更できます。 無効にすると、エンド ユーザーは VPN アクセス許可の要求を受け取りません | アンチフィッシング = 0/1 (既定値)、VPN = 0 または 1(既定値) | アンチフィッシング = 0 または 1(既定値)、VPN = 0 または 1(既定値) | WebProtection = true (既定値) または false |
| ネットワーク保護 | ネットワーク保護は既定で無効になっています。 管理者は、不正な WiFi と証明書検出 (Android でのみ利用可能) をモバイルに含めることができます。 | Microsoft Defender = 0 または 1 でネットワーク保護を有効にする (既定値) | DefenderNetworkProtectionEnable = 0 または 1 (既定値) | DefenderNetworkProtectionEnable = 0 または 1(既定値) |

### プライバシーの構成

| 構成 | 説明 | Android AE 構成キー | Android MAM | iOS |
| --- | --- | --- | --- | --- |
| フィッシング アラート レポートのプライバシー | プライバシーが有効になっている場合、Defender for Endpoint はドメイン名と Web サイトの詳細を送信しません | レポートの URL を非表示にする=0(既定値)/1 | DefenderExcludeURLInReport = 0（既定値）/1 | DefenderExcludeURLInReport = 0（既定値）/1 |
| マルウェア脅威レポートのプライバシーを構成する | 脅威レポートのアプリの詳細 (名前、パッケージ情報) のコレクションを制御する | レポートでアプリの詳細を非表示にする= 0(既定値)/1 | DefenderExcludeAppInReport = 0（既定値）/1 |  |
| アプリの脆弱性評価でプライバシーを構成する | Defender for Vulnerability Management が有効になっている場合にセキュリティ ポータルに表示されるアプリ データを制御する | 脆弱性管理のプライバシーを有効にする= 0(既定値)/1 | DefenderTVMPrivacyMode = 0（既定値）/1 | DefenderTVMPrivacyMode = 0（既定値）/1 |
| ネットワーク保護 | アラート レポートでネットワークと証明書の詳細のコレクションを制御する | ネットワーク保護のプライバシーを有効にする = 1/0 | DefenderNetworkProtectionPrivacy = 1/0 | Defender のネットワーク保護のプライバシー |

### その他の構成

| 構成 | 説明 | Android AE 構成キー | Android MAM | iOS |
| --- | --- | --- | --- | --- |
| サインアウトを無効または有効にする | エンド ユーザーに対してサインアウト オプションを無効にすることができます。 これにより、デバイスの改ざんを防ぐことができます。 | サインアウトを無効にする = 1(既定値)/0 | DisableSignOut = 1/0 | DisableSignOut = 1/0 |
| デバイスのタグ付け | Defender for Endpoint では、オンボード中にモバイル デバイスの一括タグ付けを有効にします。 管理者は、Intuneを使用して、この構成を使用してタグを設定できます。 | デバイス タグ (文字列としての値) | DefenderDeviceTag (文字列としての値) | DefenderDeviceTag (文字列としての値) |
| 任意の権限 | 管理者は、Defender for Endpoint のオンボード中にエンド ユーザーに対していくつかのアクセス許可を省略可能にすることができます。 ユーザーには、後でこれらのアクセス許可を付与するオプションが表示されます。 | 該当なし | DefenderOptionalVPN = 0(デフォルト)/1、DefenderOptionalAccessibility = 0(デフォルト)/1 | DefenderOptionalVPN = 0(デフォルト)/1、DefenderOptionalAccessibility = 0(デフォルト)/1 |
| [ダイナミック プレビューリング](https://learn.microsoft.com/ja-jp/defender-endpoint/mobile-dynamic-preview-rings-configure) | 管理者は、選択したユーザー グループの運用Defender アプリでプレビュー機能を有効にすることができます。 | DefenderPreview = 0(既定値)/1 | DefenderPreview = 0(既定値)/1 | DefenderPreview = 0(既定値)/1 |

### アラートの重大度とプライバシー情報

| アラートの種類 | 重大度 | プライバシー情報 (Android) | プライバシー情報 (iOS) |
| --- | --- | --- | --- |
| フィッシング詐欺対策 (Defender の警告) | Informational | 悪意のある接続の URL、接続情報、プロトコルの種類。[詳細については、以下を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/android-privacy#web-page--network-information)。 | ドメイン名、悪意のある Web サイトの IP アドレス。[詳細については、以下を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-privacy#web-page-or-network-information)。 |
| フィッシング対策 (Defender の警告が見落とされました) | 低 |  |  |
| マルウェア対策 | 中程度 | インストール ソース、ストレージの場所、インストール時刻など、悪意のある API に関する情報。[詳細については、以下を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/android-privacy#app-information)。 |  |
|  |  |  |  |
| ルート検出 | 高 | 該当なし | 該当なし |
| ジェイルブレイクの検出 | 高 | 該当なし | 該当なし |
| 不正なWi‑Fi | 低 |  |  |
| ネットワーク検出を開く (アラートからデバイス タイムラインのイベントに移行) | NA (イベント) |  |  |
| 不審な証明書のダウンロード/インストール (デバイス タイムラインのアラートからイベントに移行) | NA (イベント) |  |  |

[Android の完全なプライバシー情報](https://learn.microsoft.com/ja-jp/defender-endpoint/android-privacy)

[iOS の完全なプライバシー情報](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-privacy)

### 条件付きアクセス (CA) ポリシーからの Microsoft Defender モバイル アプリの除外

Microsoft Defender モバイル アプリは、デバイスのセキュリティ体制を報告するために、バックグラウンドで常に実行する必要があるセキュリティ アプリです。 このセキュリティ体制は、マネージド アプリをセキュリティで保護し、企業データがセキュリティで保護されたデバイスでのみアクセスされるようにするために、コンプライアンスポリシーとアプリ保護ポリシーで使用されます。 ただし、特定の場所に基づいてブロック ポリシーを設定する、頻繁にサインインを強制するなど、制限の厳しい条件付きアクセス ポリシーを使用すると、Defender がレポートの態勢からブロックされる可能性があります。 Defender アプリがデバイスの状態を報告できない場合、デバイスが脅威にさらされている状況が発生し、デバイス上の企業データの脆弱性が発生する可能性があります。 シームレスな保護を確保するために、Defender アプリをブロックする条件付きアクセス ポリシーから除外することをお勧めします。

#### 除外するために必要なアプリ

1. **MicrosoftDefenderATP XPlat アプリ (a0e84e36-b067-4d5c-ab4a-3db38e598ae2)**: MicrosoftDefenderATP XPlat アプリは、Defender リスクシグナルを Defender バックエンドに転送するアプリケーションです。 ただし、制限の厳しい CA ポリシーが存在すると、Defender がレポートシグナルからブロックされる可能性があります。 これらのシナリオでは、MicrosoftDefenderATP XPlat アプリを除外することをお勧めします。 **MicrosoftDefenderATP XPlat アプリ**は、Mac や Linux などの他のプラットフォームでも使用されることに注意してください。 そのため、これらのプラットフォームでポリシーが同じ場合は、Mobile 用に別の条件付きアクセス ポリシーを作成することをお勧めします。
2. **Microsoft Defender for Mobile TVMアプリ(e724aa31-0f56-4018-b8be-f8cb82ca1196):**このサービスはMicrosoft Defenderクライアントで複数のユースケースで使用されています。

- Android と iOS 向けの新しいデバイスを対応させる
- AndroidおよびiOS向けに定期的にセキュリティアラート、イベント、その他の情報を報告します
- iOS に TVM (脅威と脆弱性管理) 機能を実装する

    しかし、制限的なCAポリシーの存在により、Defenderクライアントがこのサービスと通信できなくなり、上記のフローに支障が生じる可能性があります。 したがって、CAポリシーから除外することを推奨します。

#### 除外する手順

1. 除外する必要があるアプリのサービス プリンシパルを作成します。 [サービス プリンシパルを作成する手順。](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-post-serviceprincipals?view=graph-rest-1.0&tabs=powershell#request&preserve-view=true)
2. 上記のサービス プリンシパル オブジェクトを作成する際は、次のアプリ ID を使用します: **MicrosoftDefenderATP XPlat アプリ (a0e84e36-b067-4d5c-ab4a-3db38e598ae2)、Microsoft Defender for Mobile TVM アプリ (e724aa31-0f56-4018-b8be-f8cb82ca1196)**。
3. オブジェクトが正常に作成されると、2 つのアプリが CA 画面に表示され、除外できます。

    [Image: アプリケーションの除外を表示している画像。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/msda-updates-previous-versions-technical-upgrade-support"} -->
## Microsoft Defender ウイルス対策の更新プログラム - 技術アップグレード サポートの以前のバージョン - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support
- Summary: 以前のバージョンの Microsoft Defender ウイルス対策で提供されるテクニカル サポートの種類を理解する

Microsoft は、[Microsoft Defender ウイルス対策のセキュリティ インテリジェンス更新プログラムと製品更新プログラムを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)定期的にリリースします。 ウイルス対策Microsoft Defender最新の状態に保つことが重要です。 新しいパッケージ バージョンがリリースされると、以前の 2 つのバージョンのサポートがテクニカル サポートのみに減ります。 前の 2 つのバージョンより古いバージョンは、この記事に記載されており、テクニカル アップグレードのサポートでのみ提供されています。

### エンジンとプラットフォームの更新

#### 2026 年 2 月 (プラットフォーム: 4.18.26020.6 |エンジン: 1.1.26020.3)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.447.2.0**
- リリース日: **2026 年 3 月 25 日 (エンジン) / 2026 年 3 月 25 日 (プラットフォーム)**
- プラットフォーム: **4.18.26020.6**
- エンジン: **1.1.26020.3**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

- **ネットワーク保護**: ネットワーク保護機能を改善し、閉じた接続を迅速に解放し、不要なメモリ使用量を削減しました。
- **PowerShell**: `Get-MpComputerStatus` PowerShell コマンドレットが構成の不一致のために更新後に失敗する可能性がある問題を修正しました。
- **パフォーマンス**: 大量の非同期メッセージ処理中の CPU 使用率を減らすことで、ネットワーク応答インテリジェンス (NRI) のパフォーマンスが向上しました。
- **AMSI**: Exchange Serverの AMSI パス除外のサポートが追加されました。そのため、構成されたパスの除外は、Exchangeワークロードの AMSI スキャン中に正しく評価されるようになりました。
- **デバイス制御**: 既定のポリシーを更新し、AD 更新間隔をAzureして再試行頻度を減らすことで、デバイス制御のポリシー更新動作を改善しました。

#### 2026 年 1 月 (プラットフォーム: 4.18.26010.5 |エンジン: 1.1.26010.1)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.445.6.0**
- リリース日: **2026 年 2 月 3 日 (エンジン) / 2026 年 2 月 9 日 (プラットフォーム)**
- プラットフォーム: **4.18.26010.5**
- エンジン: **1.1.26010.1**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

- **パフォーマンス**: 保護されたフォルダーにネットワーク フォルダーが含まれていない場合のフォルダー アクセス制御 (CFA) のパフォーマンスが向上しました。
- **診断**: MDEClientAnalyzer サポート ツールの MdeNpDiag ユーティリティのプロキシの問題を修正しました。
- **エンジンの安定性**: コンテキスト除外の構文エラーによってエンジンがクラッシュする可能性がある問題を修正しました。
- **ポリシー管理**: エンジンの更新のブロックを解除できないポリシーの非互換性を修正しました。
- **サービス構成**: Core サービスのレジストリ サービス パスの回帰を修正しました。
- **検出**: OLEstream オブジェクトの検出が改善されました。
- **改ざん防止**: サービスの初期化中の競合状態を修正し、改ざん防止の状態を読み取ります。

#### 2025 年 11 月 (プラットフォーム: 4.18.25110.6 |エンジン: 1.1.25110.1)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.443.6.0**
- リリース日: **2025 年 12 月 11 日 (エンジン) / 2025 年 12 月 17 日 (プラットフォーム)**
- プラットフォーム: **4.18.25110.6**
- エンジン: **1.1.25110.1**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

- **パフォーマンス**: 動作モニターの検出に起因する WMI のクエリを実行するときのパフォーマンスの向上。
- **PowerShell 互換性**: Defender フィルター ドライバーが原因で、サーバー 2016 の PowerShell でハングする可能性がある問題を修正しました。
- **アプリケーションの互換性**: SMB1 が有効になっているループバックによるアプリケーション互換性の問題を解決しました。
- **攻撃面の縮小**: ASR パスの除外に関する問題を修正しました。適切に機能するために余分な "" 文字が必要です。
- **ネットワーク検査**: 大量のネットワーク ログ イベントが原因で、NisSrv.exe に関する高い I/O の問題を解決しました。
- **脅威の列挙**: SCCMで 15 分ごとに繰り返しエラー通知が発生する脅威列挙のエラーを修正しました。
- **ドライブ マッピング**: 多くのドライブを持つデバイスのドライブ マッピング列挙が改善され、ASR ルールの誤検知が発生しました。
- **サービスの安定性**: 2019 年Windows Serverにサービスがハングする原因となる長いスキャン時間に関連する Defender のクラッシュを修正しました。

#### 2025 年 10 月 (プラットフォーム: 4.18.25100.9008 |エンジン: 1.1.25100.9002)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.441.131.0**
- リリース日: **2025 年 11 月 6 日 (エンジン) / 2025 年 11 月 17 日 (プラットフォーム)**
- プラットフォーム: **4.18.25100.9008**
- エンジン: **1.1.25100.9002**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

- **ネットワーク検査サービス**: ネットワーク検査サービスの安定性の問題を修正しました。メモリ使用量がしきい値を超えるとサービスが正しく再起動されるようになりました。これにより、サービスが障害状態または保留中の状態でスタックするのを防ぎます。
- **マルウェア対策サービス**: マルウェア対策サービスの起動遅延を短縮: コア サービスの起動に対する依存関係を削除することで、Defender サービスの起動時間を短縮しました。 この変更により、システムの全体的な起動パフォーマンスが向上します。
- **x86 互換性: x86** デバイスでの Defender 設定のクラッシュを修正しました:32 ビット コンピューターで Defender 構成設定を適用するときにシステムがクラッシュする原因となった問題を修正しました。
- **サービスの起動**: Defender の起動に関する問題を修正しました。無効な攻撃面の縮小ルールの除外を処理するときにプラットフォームがクラッシュしなくなりました。
- **システム リソース**: システム リソースの使用量が削減されました。Defender では、ディスク アクティビティが高い原因となった過剰なデータ損失防止 (DLP) ログが生成されなくなり、全体的なパフォーマンスと安定性が向上します。

#### 2025 年 9 月 (プラットフォーム: 4.18.25090.3009 |エンジン: 1.1.25090.3001)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.439.345.0**
- リリース日: **2025 年 10 月 8 日 (エンジン) / 2025 年 10 月 21 日 (プラットフォーム)**
- プラットフォーム: **4.18.25090.3009**
- エンジン: **1.1.25090.3001**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

- **サービスの起動動作の改善**: コア サービスは、プラットフォームの正常な更新時など、必要なときにのみ再起動されるようになりました。 この変更により、organizationは、サービスが既に正しく実行されているときに不要な再起動を回避できます。
- **RPC サービスの安定性の向上**: 複数の RPC エンドポイント間で入力検証を追加し、報告されたセキュリティの脆弱性に対処する形式の正しくないデータによるクラッシュを防ぎます。
- **脅威の除外処理を修正**しました:重大度ベースの除外によってエンジンが脅威を誤って識別し、重大度の高い検出がスキップされる可能性がある問題を解決しました。
- **ネットワーク ファイル アクセスのパフォーマンス最適化の復元**: robocopy からネットワーク共有へのファイル操作中に速度低下が発生する回帰を修正しました。 修正には、フォルダー アクセスの制御が有効になっているときに、ローカル以外のファイルに対する不要なチェックをスキップするロジックの再導入が含まれていました。

#### 2025 年 8 月 (プラットフォーム: 4.18.25080.5 |エンジン: 1.1.25080.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.437.1.0**
- リリース日: **2025 年 9 月 16 日 (エンジン) / 2025 年 9 月 17 日 (プラットフォーム)**
- プラットフォーム: **4.18.25080.5**
- エンジン: **1.1.25080.5**
- サポート フェーズ: **セキュリティと重要な更新プログラム**

##### 新機能

管理者以外のプロセスが共有署名の更新をトリガーできるようにすることで、Defender の更新の信頼性が向上し、不要な特権の要件が減ります。

#### 2025 年 7 月 (プラットフォーム: 4.18.25070.5 |エンジン: 1.1.25070.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.435.11.0**
- リリース日: **2025 年 8 月 5 日 (エンジン) / 2025 年 8 月 6 日 (プラットフォーム)**
- プラットフォーム: **4.18.25070.5**
- エンジン: **1.1.25070.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

新機能

- 拡張パッシブ モードスキャン動作 Microsoft Defenderがパッシブ モードの場合、ポリシー設定 DisableScanOnUpdate で特に設定されていない限り、署名の更新後にウイルス対策スキャンは実行されません。
- 改ざん防止処理の強化 マルチスレッド環境での改ざん防止の構成プロセスを最適化し、より信頼性の高い動作を実現しました。
- デジタル署名検証のパフォーマンス向上 デジタル署名検証の効率が向上し、システム全体のパフォーマンスが向上しました。
- 洗練された ASR ルールの除外処理 強化された除外処理と、攻撃表面の縮小 (ASR) ルールの誤検知を解決しました:Office アプリケーションがコードを他のプロセスに挿入するのをブロックします。

#### June-2025 (プラットフォーム: 4.18.25060.7 |エンジン: 1.1.25060.6)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.433.2.0**
- リリース日: **2025 年 7 月 22 日 (エンジン)** / **2025 年 7 月 22 日 (プラットフォーム)**
- プラットフォーム: **4.18.25060.7**
- エンジン: **1.1.25060.6**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

新機能

- スキャンの安定性を向上させ、エンジンのクラッシュを防ぐためのフィルター処理を追加しました
- 同時スキャンを防ぐためのパフォーマンスの向上。 この変更により、クイック スキャンまたはフル スキャンが既に実行されている場合、 `MpCmdRun` または PowerShell (`Start-Scan`) から追加のクイック スキャンまたはフル スキャンスキャンが開始されなくなります。
- Microsoft SIEM 以外のソリューションに関連するMicrosoft Defenderウイルス対策スキャンでサブフォルダーの除外が適用されない問題を解決しました。 この修正により、指定したサブフォルダーがスキャンから正しく除外され、不要な検出を防ぎ、システム全体のパフォーマンスが向上します。

#### 2025 年 5 月 (プラットフォーム: 4.18.25050.5 |エンジン: 1.1.25050.6)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.431.19.0**
- リリース日: **2025 年 6 月 13 日 (エンジン)** / **2025 年 6 月 13 日 (プラットフォーム)**
- プラットフォーム: **4.18.25050.5**
- エンジン: **1.1.25050.6**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

新機能

- Windows multisession SKU が、署名バージョン管理のクライアント SKU として適切に分類されるようになりました
- `EnableDynamicSignatureDroppedEventReporting`構成がIntuneで使用できるようになりました ([「イベント ID 2011](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus#event-id-2011)」を参照)
- Windows サービスの [デバイス コントロール](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) フィルター ドライバーの表示名と説明が正しく表示されるようになりました
- カーネル ドライバーのパフォーマンスの向上
- ネットワーク使用率が高い場合のパケット損失に関連するネットワーク [保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#overview-of-network-protection) パフォーマンスの向上
- サービスのシャットダウン中のネットワーク保護の信頼性の向上
- とスキャンの優先順位を含むエンリッチされた`ScanOnlyIfIdle`
- エクスプローラーでのデバイス制御 Windows Portal デバイス (WPD) デバイス検出の強化。 (デバイス制御の詳細については、「 [デバイス制御ポリシーのサンプルとシナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview#device-control-policy-samples-and-scenarios)」を参照してください)。
- 署名の発行と署名のインストール日時の [デバイス正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports) の不一致を解決しました
- 拡張属性を使用してファイル/フォルダーをスキャンするときのパフォーマンスの向上
- ディスクの入出力が過剰な場合にクラッシュを回避するための Defender カーネル ドライバーの信頼性の向上
- メモリ使用量と DNS フラッディングの問題に対処するために、Core Service 1DS Manager テレメトリ モジュールに指数バックオフサポートを追加しました

#### April-2025 (プラットフォーム: 4.18.25040.2 |エンジン: 1.1.25040.1)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.429.3.0**
- リリース日: **2025 年 5 月 14 日 (エンジン)** / **2025 年 5 月 22 日 (プラットフォーム)**
- プラットフォーム: **4.18.25040.2**
- エンジン: **1.1.25040.1**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

新機能

- 信頼されたファイルをブロックできなかった TVM ブロックを修正しました
- プラットフォーム更新Microsoft Defenderタイムスタンプを修正し、実際の更新時刻を反映しました。
- [1002 イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus#event-id-1002) (マルウェア対策スキャンが完了する前に停止されました) には、停止理由の詳細が含まれるようになりました。
- スキャン トリガーやアイドル時のスキャンなど、 [1000 イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus#event-id-1000) (スキャン開始) に詳細を追加しました。
- ["許可" 侵害インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) (IoC) を正しく処理するように、攻撃面の縮小ファイル処理が改善されました。
- 再起動または休止状態のマシンの正常性レポートの改善。
- [Smart App Control](https://learn.microsoft.com/ja-jp/windows/apps/develop/smart-app-control/overview) (SAC) の信頼されたファイル処理のパフォーマンスが向上しました。
- オフライン プリンターの [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) ロジックが改善されました。

#### 2025 年 3 月 (プラットフォーム: 4.18.25030.2 |エンジン 1.1.25030.1)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.427.3.0**
- リリース日: **2025 年 4 月 1** 日 (エンジン) / **2025 年 4 月 9** 日 (プラットフォーム)
- プラットフォーム: **4.18.25030.2**
- エンジン: **1.1.25030.1**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [デバイス制御設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)のキャッシュが改善され、接続される環境での信頼性が向上しました。
- ネットワーク上の場所にあるファイルのオンアクセス スキャンのパフォーマンスの向上。
- インストールされている最新バージョンと一致するように Defender サービスの説明を修正しました。
- 更新プログラムがカスタム イメージに含まれている場合の Defender エンジンの更新ロジックが改善されました。
- 署名の更新データが正しくない可能性がある正常性レポートの修正。
- CFA が無効になっている場合に PowerShell コマンドレット [Get-MpPreference](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview) を使用して、[フォルダー アクセス](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)制御 (CFA) で保護されたフォルダーに関するレポートの問題を修正しました。
- UPX でパックされたファイル (eXecutables 用の Ultimate Packer) をスキャンするときのパフォーマンスが向上し、パックされたファイル自体の整合性を確認するように検証プロセスが更新されました。
- [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) (ASR) で、通常のクラウド許可署名とクリーン[侵害インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) (IoC) を区別するためのサポートが追加されました。

#### 2025 年 2 月 (プラットフォーム 4.18.25020.1009 |エンジン: 1.1.25020.1007)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.425.1.0**
- リリース日: **2025 年 3 月 12** 日 (エンジン) / **2025 年 3 月 31 日** (プラットフォーム)
- プラットフォーム: **4.18.25020.1009**
- エンジン: **1.1.25020.1007**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- UNC 共有から破損した更新ファイルを読み込むときに発生する [VDI](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus) のデッドロックの問題を修正しました。
- `SharedSignatureRoot`によって制御されるシステムは、署名更新コマンドを実行することで更新できます。
- 現在、共有署名パスを使用して VDI 環境を更新している場合は、 [MpCmdRun](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)、PowerShell、およびユーザー インターフェイスを使用して署名更新コマンドを使用して、署名更新共有の最新のドロップに更新できるようになりました。
- 共有ルート署名設定の更新が、システムの再起動を必要とせずに適用されるようになりました。 (この設定をオフにして複数回オンにする場合は、システムの再起動が必要です)。
- [検疫からの復元](https://learn.microsoft.com/ja-jp/defender-endpoint/restore-quarantined-files-microsoft-defender-antivirus)を処理するためのロジックが改善されました。
- [Update-MpSignature の](https://learn.microsoft.com/ja-jp/powershell/module/defender/update-mpsignature)フォールバックの問題を修正しました。
- [デバイス制御ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)の制限の引き上げ。
- Defender 更新プロセスのセキュリティ回復性が向上しました。

#### 2025 年 1 月 (プラットフォーム: 4.18.25010.11 |エンジン: 1.1.25010.7)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.423.21.0**
- リリース日: **2025 年 2 月 20** 日 (エンジン) / **2025 年 3 月 5** 日 (プラットフォーム)
- プラットフォーム: **4.18.25010.11**
- エンジン: **1.1.25010.7**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)の除外の処理を改善しました。
- 除外処理の変更により、AMSI スキャンのパフォーマンスが向上しました。
- バックアップが有効になっている場合の OneDrive の [フォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview) 制御 (CFA) 保護を修正しました。
- Microsoft Defender ポータルから開始された場合の[フル スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)に関するパフォーマンスの問題を修正しました。
- ブロック解除オプションが選択されている場合に、コンテナー化されたオブジェクト (Office ファイルなど) に対する攻撃面縮小警告モード処理を修正しました。
- 除外が適用された場合の攻撃面の縮小警告モード処理を修正しました。
- Mark of the Web (MoTW) が設定されたファイル転送でのパフォーマンス処理を修正しました。
- `AzureAd`を使用してオフライン環境を処理するための キャッシュを実装しました。
- Microsoft Defender プラットフォームの更新後にリセットされる`TrustLabelProtectionStatus`に関する問題を解決しました。
- System Center Configuration Managerによって除外ポリシーが処理された除外に[対する改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-antivirus-exclusions)に関する問題を解決しました。
- リムーバブル メディアのデバイス制御監査に関する問題を修正しました。
- Azure Virtual Desktop での MDM ポリシー管理に関する問題を修正しました。
- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)の信頼されたプロセスでワイルドカードのサポートが追加されました。
- オフライン環境でのデバイス制御ポリシーの適用が強化されました。
- シャットダウン中にシステムがハングする原因となった `WDNisDrv.sys` ドライバーの問題を修正しました。

#### 2024 年 9 月 (プラットフォーム: 4.18.24090.11 |エンジン 1.1.24090.11)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.421.12.0**
- リリース日: **2024 年 10 月 30** 日 (エンジンとプラットフォーム)
- プラットフォーム: **4.18.24090.11**
- エンジン: **1.1.24090.11**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Azure Site Recovery ルールに関連する誤検知を減らすための検出ロジックの改善、[Office アプリケーションによるコードの他のプロセスへの挿入のブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes)
- Microsoft Defenderウイルス対策の起動時に、Windows デバイスが[Intuneで非準拠](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/reports#device-compliance-reports)としてマークされる可能性がある問題を解決しました。
- [DaysUntilAggressiveCatchupQuickScan](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdaysuntilaggressivecatchupquickscan) ポリシー設定が受け入れられなかったキャッチアップ スキャン構成に関する問題を解決しました。
- 空 `SharedSignatureRoot` 値が設定された場合の処理を修正しました。
- ブロック規則が定義されたときにボリューム情報が表示される特定のファイル システム (、`FAT`、`FAT32`など) の`exFAT`に関する問題を修正しました。
- ネットワーク ファイルにアクセスした特定のシナリオでのパフォーマンスが向上しました。
- Intune ポリシーが受け入れられなかった[仮想デスクトップ](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/overview)Azure問題を修正しました。
- Windows クライアントでの [カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules) のデッドロックの可能性を修正しました
- [AMSI](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) で[ウイルス対策の除外](https://learn.microsoft.com/ja-jp/windows/win32/amsi/antimalware-scan-interface-portal)が受け入れられない問題を解決しました。
- [SCCMによって構成されたウイルス対策除外](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies#exclusion-settings)が適用されなかったデバイスのサブセットに影響する問題を修正しました

重要

Windows Server 2019 以降では、今後のサービスの改善 (詳細に従う) をサポートするために、新しいバイナリ (`MpDefenderCoreService.exe`) が更新パッケージに含まれます。

#### 2024 年 8 月 (プラットフォーム: 4.18.24080.9 |エンジン: 1.1.24080.9)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.419.1.0**
- リリース日: **2024 年 9 月 17** 日 (エンジンとプラットフォーム)
- プラットフォーム: **4.18.24080.9**
- エンジン: **1.1.24080.9**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- `ControlledFolderAccessDefaultProtectedFolders` コマンドレットに新しいパラメーター () を追加し、[制御されたフォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure)用の既定の保護されたフォルダーを表示しました。
- プリンターのセキュリティ チェックに関するデバイス制御に関する問題を修正しました。
- Windows 10 から Windows 11 へのアップグレード後のプラットフォーム ロールバックに関する問題を解決しました。
- OOBE の完了後に、リアルタイム保護でボリュームの除外が適切に適用されない問題を修正しました。
- 32 ビット ARM プロセッサを使用し、サービス終了日に達した Surface RT などのWindows RT デバイスのサポートが削除されました。

#### 2024 年 7 月 (プラットフォーム: 4.18.24070.5 |エンジン: 1.1.24070.3)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.417.14.0**
- リリース日: **2024 年 8 月 7** 日 (エンジンとプラットフォーム)
- プラットフォーム: **4.18.24070.5**
- エンジン: **1.1.24070.3**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 誤検知検出は、Microsoft Defender ポータルで`ThreatNotFound`として報告されなくなりました。
- 疑わしい接続チェックの結果として発生するバックエンドへの [最適化されたネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) 呼び出し。
- コンソールでこの値を変更するとエンドポイントで有効になるように[、Defender CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationperformancemodestatus) の [PerformanceModeStatus](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp) 構成キーが修正されました。
- リモートの場所にアクセスできないシナリオで、ファイルの証拠の場所が常にキャプチャされない問題を解決しました。
- シャットダウン中にデッドロックが検出されたときにウイルス対策の自己修復Microsoft Defender報告する新しいイベント ログ (`5016`) が追加されました。
- ポータルから開始された [フル スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/mdav-scan-best-practices) の優先順位付けの問題を修正しました。その結果、完全スキャン期間が予想よりも長くなります。

#### June-2024 (プラットフォーム: 4.18.24060.7 |エンジン: 1.1.24060.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.415.1.0**
- リリース日: **2024 年 7 月 9** 日 (エンジン) / **2024 年 7 月 15** 日 (プラットフォーム)
- プラットフォーム: **4.18.24060.7**
- エンジン: **1.1.24060.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft 以外のウイルス対策/マルウェア対策ソフトウェアがインストールされ、[インテリジェント セキュリティ グラフ](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)を使用した [Windows Defender アプリケーション制御](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/use-appcontrol-with-intelligent-security-graph) (WDAC) が有効になっている場合に、Microsoft Defenderウイルス対策が正しく変更されない問題を修正しました。
- UNC 共有から破損した更新ファイルを読み込むときに発生する [VDI](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus) のデッドロックの問題を修正しました。
- [Start-MpScan](https://learn.microsoft.com/ja-jp/powershell/module/defender/start-mpscan) で開始されたカスタム スキャンがイベント ログに報告されるようになりました。
- ボリューム マウント スキャンで発生する可能性があるデッドロックを修正しました。
- Microsoft Defenderウイルス対策でアプリケーションが一時ファイルをクリーンできない問題を修正しました。
- デッドロックにつながる可能性がある [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) のシャットダウンによるパケット損失の可能性を修正しました。
- インテリジェント セキュリティ グラフで WDAC が有効になっているシナリオに対してパフォーマンスの向上を実装しました。
- ASR ルールの Outlook の除外により、 [Office アプリケーションが他のプロセスにコードを挿入](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes) できないようにする問題が修正されました。
- 特定の環境では、一部のシステム ファイルが破損する可能性がある、 [エンドポイント データ損失防止](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-getting-started) の起動時の競合状態を修正しました。

#### 2024 年 5 月 (エンジン: 1.1.24050.5 |プラットフォーム: 4.18.24050.7)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.413.1.0**
- リリース日: **2024 年 5 月 30** 日 (エンジン) / **2024 年 6 月 4 日** (プラットフォーム)
- エンジン: **1.1.24050.5**
- プラットフォーム: **4.18.24050.7**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 構成クエリを実行するときのパフォーマンスが向上しました。
- スキャンの優先順位付け方法を最適化しました。
- デバイス コントロール ドライバーの競合状態によって発生するクラッシュを修正しました。
- スキャンイベント ビューアー PowerShell から開始されたスキャン開始イベントのログ記録を追加しました。

#### April-2024 (エンジン: 1.1.24040.1 |プラットフォーム: 4.18.24040.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.411.7.0**
- リリース日: **2024 年 5 月 7** 日 (エンジン) / **2024 年 5 月 16** 日 (プラットフォーム)
- エンジン: **1.1.24040.1**
- プラットフォーム: **4.18.24040.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Core Service で、試験的構成サービス (ECS) と One コレクターのオプトアウト機能を追加しました。
- 改ざん防止が有効になっているときに、Intune経由で展開された除外が受け入れられなかった問題を修正しました。
- 新しいエンジン バージョンがリリースされると、以前のバージョン (N-2) のサポートがテクニカル サポートのみに減ります。 N-2 より前のエンジン バージョンはサポートされなくなりました。
- [攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)の除外に対する正常性の監視とテレメトリの向上。
- コンテキストによる除外によるワイルドカードの使用に関する [Microsoft Defender ウイルス対策の](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)除外に関する不正確な情報を更新しました。

#### 2024 年 3 月 (エンジン: 1.1.24030.4 |プラットフォーム: 4.18.24030.9)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.409.1.0**
- リリース日: **2024 年 4 月 2 日** (エンジン) / **2024 年 4 月 9 日** (プラットフォーム)
- エンジン: **1.1.24030.4**
- プラットフォーム: **4.18.24030.9**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- One Collector テレメトリ チャネルと実験および構成サービス (ECS) をオプトアウトするための管理容易性設定を追加しました。
- Microsoft Defender Core Service は、サード パーティ製ウイルス対策がインストールされている場合 (Defender for Endpoint がパッシブ モードで実行されている場合を除く) に無効になります。
- [4.18.24020.7](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#february-2024-engine-11240209--platform-418240207) の既知の問題では、デバイス レベルのアクセス ポリシーの適用が期待どおりに機能しなくなりました。
- Sense が発生したスキャン中に行われた再検出によって発生する CPU 使用率の高い問題を修正しました。
- セキュリティ インテリジェンス更新プログラムのディスク クリーンアップに関する問題を修正しました。
- Security Health レポートの署名日付情報が正確でない問題を修正しました。
- 除外のパスを処理するときのパフォーマンスの向上が導入されました。
- 誤って追加された [侵害インジケーター (IoC)](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) からの復旧を可能にする機能強化が追加されました。
- マルウェア対策スキャン インターフェイス (AMSI) スキャンの [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) 除外を処理する際の回復性が向上しました。
- MAPS が無効になっているときに発生した [動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) キューに関連するメモリの高い問題を修正しました。
- [Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)から[改ざん防止](https://security.microsoft.com)の構成の変更を受け取ったときに発生する可能性のあるデッドロックが発生しなくなりました。

#### 2024 年 2 月 (エンジン: 1.1.24020.9 |プラットフォーム: 4.18.24020.7)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.407.46.0**
- リリース日: **2024 年 3 月 6** 日 (エンジン) / **2024 年 3 月 12** 日 (プラットフォーム)
- エンジン: **1.1.24020.9**
- プラットフォーム: **4.18.24020.7**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- zip ファイルの圧縮または圧縮解除中の仮想化のサポートが強化されました
- ブロックのみの修復のMicrosoft Defender ポータル (https://security.microsoft.com) でのレポートの改善
- 既知の信頼されたプロセスの [攻撃面の減少ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) に対する誤検知の数を減らしました
- プロキシ バイパス設定 [の Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) ロジックの改善
- 侵害のインジケーター (IoC) 検出 [に対する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview#indicator-of-compromise-ioc-overview) トースト通知のサポートを拡張しました

##### 既知の問題

- ディスク/デバイス レベルのアクセス権のみを持つリムーバブル メディア ポリシー (値 1、2、3、4、7 を含むマスク) を使用している [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) のお客様の場合、適用が期待どおりに機能しない可能性があります。 このような場合は、以前のバージョンの Defender プラットフォームにロールバックすることをお勧めします。

#### 2024 年 1 月 (プラットフォーム: 4.18.24010.12 |エンジン: 1.1.24010.10)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.405.702.0**
- リリース日: **2024 年 2 月 27 日**
- プラットフォーム: **4.18.24010.12**
- エンジン: **1.1.24010.10**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defenderウイルス対策では、スキャン中のパフォーマンスを向上させるために、Web のマーク (MoTW) 代替データ Stream (ADS) がキャッシュされるようになりました。
- リアルタイム保護キャッシュからスキャン結果を削除するときに、警告モードで [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference) で発生する問題を修正しました。
- `OneNote.exe`にパフォーマンスの向上が追加されました。
- クラウド ベースのエントリは、Windows Defender の永続的なユーザー モード キャッシュから定期的に削除され、その証明書を含むファイルが既にクラウド署名を介して追加された後に、ユーザーがセキュリティ侵害のインジケーター (IoC) に基づいて証明書をキャッシュに追加するという一般的でない問題を防ぐことができます。
- Sense オンボード イベントが、古い Sense クライアントを使用するオペレーティング システムのパッシブ モードで送信されるようになりました。
- powershell によって作成/アクセスされたログのパフォーマンスが向上しました。
- ネットワーク ファイルに [アクセスするときのフォルダー アクセス制御 (CFA)](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview) に含まれるフォルダーのパフォーマンスが向上しました。
- データ損失防止 (DLP) が有効なデバイスのシャットダウン時に発生するデッドロックを修正しました。
- Microsoft Defender Core サービスの脆弱性を削除する問題を修正しました。
- Unified Agent インストール スクリプト [install.ps1](https://github.com/microsoft/mdefordownlevelserver)でのオンボードの問題を修正しました。
- プラットフォームの更新プログラムを受け取った一部のデバイスに影響を与えたメモリ リークを修正しました `4.18.24010.7`

#### 2023 年 11 月 (プラットフォーム: 4.18.23110.3 |エンジン: 1.1.23110.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.403.7.0**
- リリース日: **2023 年 12 月 5 日 (プラットフォーム)** / **2023 年 12 月 6 日 (エンジン)**
- プラットフォーム: **4.18.23110.3**
- エンジン: **1.1.23110.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- PowerShell コマンドレット [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) が正しい日付/時刻を表示するように修正しました `AntivirusSignatureLastUpdated`
- ファイルのコピー時に複数のフィルター ドライバーがファイルを読み取るシステムで発生したデッドロックの問題を解決しました
- `InitializationProgress` 出力に  フィールドを追加しました
- 既存の Defender EventLog レジストリ キーが原因でWindows Server 2016でのインストール エラーが修正されました
- [クイック スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)でMicrosoft Defenderウイルス対策の除外を無視する機能を追加しました
- サービスが再起動された可能性がある、実行時間の長い [オンデマンド スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/run-scan-microsoft-defender-antivirus) の修復を修正しました
- [警告オプション](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-block-vuln-apps)が選択されているときに[ブロックされたアプリケーション](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-block-vuln-apps#block-or-warn-mitigation-action)の実行を許可するMicrosoft Defender 脆弱性の管理に関する問題を修正しました
- Intuneおよび [Defender for Endpoint セキュリティ設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-windows#updates)管理[で署名更新](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)のスケジュールの日/時刻を管理するためのサポートを追加しました
- プラットフォーム ([Windows](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)、[Mac](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)、[Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)、[Android](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)、[iOS](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios)) 間での標準以外の署名パスの読み込みを修正しました
- [攻撃面の縮小](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)機能におけるキャッシュされた検出の処理の改善
- 仮想メモリ範囲を列挙するためのパフォーマンスの向上

##### 既知の問題

- なし

#### 2023 年 10 月 (プラットフォーム: 4.18.23100.2009 |エンジン: 1.1.23100.2009)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.401.3.0**
- リリース日: **2023 年 11 月 3 日 (エンジン) / 2023 年 11 月 6 日 (プラットフォーム)**
- プラットフォーム: **4.18.23100.2009**
- エンジン: **1.1.23100.2009**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [制御されたフォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)に対する保護されたフォルダー リスト内の環境変数の処理の改善
- Mark of the Web (MoTW) を使用したファイルの [オンアクセス スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus) のパフォーマンスの向上
- [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview)を使用した Active Directory デバイス グループのサポートを追加しました
- エンジンの再起動中 [に ASROnlyPerRuleExclusions](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationasronlyperruleexclusions) が適用されない問題を修正しました
- [Microsoft Defender Core サービスの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-core-service-overview)はコンシューマー デバイス向けに一般提供されており、ビジネスのお客様向けに近日公開予定です。
- プラットフォームの更新で再起動が必要な場合にデバイス制御ポリシーが適用されたままになるように、デバイス制御に関する問題を修正しました
- [印刷シナリオでのデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)のパフォーマンスの向上
- [MpCmdRun.exe -Scan](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) (Unicode 文字の処理) の出力での切り捨ての問題を修正しました

##### 既知の問題

- なし

#### 2023 年 9 月 (プラットフォーム: 4.18.23090.2008 |エンジン: 1.1.23090.2007)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.399.44.0**
- リリース日: **2023 年 10 月 3 日 (エンジン) |2023 年 10 月 4 日 (プラットフォーム)**
- プラットフォーム: **4.18.23090.2008**
- エンジン: **1.1.23090.2007**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 複数の脅威を含むアーカイブを含むオンデマンド スキャン中の自動修復を修正しました
- ネットワーク上の場所でファイルをスキャンするパフォーマンスが向上しました
- デバイス制御ポリシーのドメイン コンピューター SID のサポートを追加しました
- Windows Server 2012のレガシ バージョンを含むように統合エージェントのインストーラーを改善しました (6.3.9600.17735)
- グループ メンバーシップMicrosoft Entraクエリを実行するときのデバイス制御の問題を修正しました。その結果、ネットワーク トラフィックが増加しました。
- マルウェア対策エンジンでの攻撃面の削減除外の解析の改善
- PE ファイルのスキャンの信頼性の向上
- セキュリティ インテリジェンス更新プログラムの強化されたデプロイセーフガード

##### 既知の問題

- なし

#### 2023 年 8 月 (プラットフォーム: 4.18.23080.2006 |エンジン: 1.1.23080.2005)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.397.59.0**
- リリース日: **2023 年 8 月 30 日 (プラットフォームとエンジン)**
- プラットフォーム: **4.18.23080.2006**
- エンジン: **1.1.23080.2005**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defenderウイルス対策が、Windows Server 2016の更新後[にパッシブ モードからアクティブ モードに](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows#comparing-active-mode-passive-mode-and-disabled-mode)切り替え[、最新の統合クライアントを使用してオンボードされた](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2) R2 Windows Server 2012問題を修正しました
- グループ ポリシー オブジェクトが変更されなかった場合でも、レジストリ ポリシー処理が処理に設定されている場合に [gpupdate](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview) を使用して[除外](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/gpupdate)が正しく適用されない問題を修正しました
- 除外された IP アドレスを、[Intune](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationexcludedipaddresses)を使用して構成できるようになりました
- Windows Server 2016での[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)の強化
- [DisableFtpParsing](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationdisableftpparsing) を [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) を使用して構成できるようになりました
- 製品の更新後に再起動しないと [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) ポリシーが正しく適用されない問題を修正しました
- 攻撃面の縮小ルールの問題を修正しました。 [Office マクロからの Win32 API 呼び出しをブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-win32-api-calls-from-office-macros)します。警告モードで構成され、次のデバイスの再起動まで除外されたファイルが誤ってブロックされました

##### 既知の問題

- なし

#### 2023 年 7 月 (プラットフォーム: 4.18.23070.1004 |エンジン: 1.1.23070.1005)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.395.30.0**
- リリース日: **2023 年 8 月 9 日 (エンジンとプラットフォーム)**
- プラットフォーム: **4.18.23070.1004**
- エンジン: **1.1.23070.1005**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- スキャン結果の取得に失敗した場合 [の Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) の出力の改善
- Intune、グループ ポリシー、PowerShell を使用してセキュリティ インテリジェンス更新プログラムを構成するための拡張管理オプション
- Intune、グループ ポリシー、PowerShell を使用してネットワーク経由の IOAV スキャンを無効にするための拡張管理オプション。 `ApplyDisableNetworkScanningToIOAV` の新しい設定がされます。
- [デバッガー拡張機能](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-scenarios#scenario-2-high-cpu-usage-due-to-windows-defender-msmpengexe)が存在する場合MsMpEng.exe処理するように統合エージェントのインストール プロセスを改善しました
- Intuneによって管理されているシステムで PowerShell [Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) で除外リストを表示することに関する問題を修正しました
- 2 つの攻撃面の縮小ルールに対する警告通知を修正しました ([Office アプリケーションがコードを他のプロセスに挿入するのをブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes) し、 [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗み取りをブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem)する)
- nonelevated PowerShell コンソールを使用する場合の `Update-MpSignature -UpdateSource:MMPC` の実行に関する問題を修正しました ( [「Update-MpSignature](https://learn.microsoft.com/ja-jp/powershell/module/defender/update-mpsignature)」を参照)
- Microsoft Defender ポータルに正確に表示するために[Intune経由で展開される ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-microsoft-intune)に関する問題を修正しました
- Microsoft 365 E3または [Defender for Endpoint Plan 1](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) を使用しているお客様の[改ざん防止管理](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1)を修正しました
- 最新の統合エージェントを使用したサーバー SKU でのインストールとアンインストール のロジックの改善 ([「Defender for Endpoint オンボード Windows Server](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-windows-server)」を参照)
- `AntivirusSignatureLastUpdated` の実行時にが正しくない問題を修正しました
- まれにMicrosoft Defenderウイルス対策によって引き起こされるデッドロックに対処しました
- `ProcessId`のMicrosoft Defender ポータルのセキュリティ レポート ページの **ASR ルール構成**の概要カードの ASR 警告除外イベントにhttps://security.microsoft.com/reportsを追加しました。
- [ThreatSeverityDefaultAction](https://learn.microsoft.com/ja-jp/windows-hardware/customize/desktop/unattend/security-malware-windows-defender-threatseveritydefaultaction) で指定された値が断続的に受け入れられない問題を修正しました
- [最新の統合エージェント インストーラー](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)でのエラー報告の改善
- 警告モードで構成された [子プロセスの作成からすべての Office アプリケーションをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes) ASR ルールのオーバーライド ロジックを修正しました
- Zstandard (Zstd) コンテナー/アーカイブのスキャンのサポートを追加しました

##### 既知の問題

- なし

#### 2023 年 5 月 *の更新プログラム* (プラットフォーム: 4.18.23050.9)

*Microsoft は、2023 年 5 月リリースのプラットフォーム更新プログラム (**4.18.23050.9**) をリリースしました。*

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.393.1315.0**
- リリース日: **2023 年 7 月 24 日 (プラットフォームのみ)**
- プラットフォーム: **4.18.23050.9**
- エンジン: **1.1.23060.1005**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- HTTP 要求が順番に処理され、 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) シナリオの待機時間が長くなる回帰を修正しました
- 権限レコードが空の DNS 要求が不適切に解析されていたバグを修正しました

#### June-2023 (エンジン: 1.1.23060.1005)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.393.71.0**
- リリース日: **2023 年 7 月 10 日 (エンジンのみ)**
- エンジン: **1.1.23060.1005**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defender ポータルに正確に表示するために[Intune経由で展開される ASR ルール](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-asr-policy)に関する問題を修正しました
- Microsoft Defender ウイルス対策キャッシュをビルドして検証するときのパフォーマンスの問題を修正しました
- 冗長除外チェックを削除することでパフォーマンスを向上

##### 既知の問題

- 2023 年 5 月*の更新プログラム* (プラットフォーム: 4.18.23050.9) を参照してください。 |エンジン: プラットフォーム更新プログラムの場合は 1.1.23060.1005)。

#### May-2023 *UPDATE* (プラットフォーム: 4.18.23050.5 |エンジン: 1.1.23050.2)

*Microsoft は、2023 年 5 月リリースのプラットフォーム更新プログラム (**4.18.23050.5**) をリリースし、その後に 追加の更新プログラムをリリースしました。*

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.391.860.0**
- リリース日: **2023 年 6 月 12 日**
- プラットフォーム: **4.18.23050.5**
- エンジン: **1.1.23050.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 正しくないサービス エンドポイントの解決につながる可能性がある問題を修正しました

##### 既知の問題

- Web [コンテンツ フィルタリング](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) が有効になっている Microsoft 以外の Web ブラウザーで Web ページの読み込みが遅くなる

#### 2023 年 5 月 (プラットフォーム: 4.18.23050.3 |エンジン: 1.1.23050.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.391.64.0**
- リリース日: **2023 年 5 月 31 日**
- プラットフォーム: **4.18.23050.3**
- エンジン: **1.1.23050.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- プラットフォームとエンジンの新しいバージョン形式 ( 2023 年 4 月の更新プログラムを参照)
- SmartLockerMode の処理の改善
- [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) の DefinitionUpdateChannel コマンドレットの入力パラメーターを修正しました
- [Windows Server 2012 R2 とWindows Server 2016](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure)のインストール エクスペリエンスの向上
- Defender タスクメンテナンス タスクをプログラムで無効にする機能を追加しました
- WDFilter 0x50バグのチェックを修正しました
- デバイス制御の印刷の適用に関する問題を修正しました
- ポリシーを設定するときのスキャンのランダム化の問題Intune修正しました
- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)が有効になっている場合のWindows Server 2016でのセンスオフボードを修正しました
- 内部 Defender ファイル キャッシュを使用してファイルをキャッシュする一貫性のない結果を修正しました
- ASR 検出に関連するより多くのデータを含む拡張攻撃面の削減テレメトリ
- インストール中にイメージ ファイル実行オプション (IFEO) デバッガー値を削除しました。これは、サービスの開始を防ぐために使用できます
- ASR ロジックでリークされたメモリを修正しました
- 悪意のあるソフトウェア削除ツール (MSRT) リリースの検証ガード レールの強化

##### 既知の問題

- 不適切なサービス エンドポイントの解決につながる可能性がある潜在的な問題

#### April-2023 (プラットフォーム: 4.18.2304.8 |エンジン: 1.1.20300.3)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.387.2997.0**
- リリース日: **2023 年 5 月 2 日 (エンジン) / 2023 年 5 月 2 日 (プラットフォーム)**
- プラットフォーム: **4.18.2304.8**
- エンジン: **1.1.20300.3**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- **2023 年 5 月以降、プラットフォームとエンジンのバージョン スキーマに新しい形式が追加**されました。 新しいバージョン形式は次のようになります。
    - プラットフォーム： `4.18.23050.1`
    - エンジン： `1.1.23050.63000`
- 動作監視のメモリ リークを修正しました
- 署名の読み込みとプラットフォーム更新プログラムの回復性の向上
- [WMI](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus) の検疫と復元のサポート
- [Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) を使用した攻撃面の縮小ルールの出力を修正しました
- リリース エンジン バージョンのみを使用するように MSERT を修正しました
- 除外の適用を改善しました
- OOBE 中にリアルタイムの保護と署名の更新を有効にするサポートを追加しました
- Defender イベントのローカライズを修正しました
- 非推奨のリアルタイム署名配信設定
- MpCmdRun.exeの不足している設定 (ValidateMapsConnection) が更新 [されました](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)
- Windows セキュリティ アプリで破棄された脅威を修正しました
- [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) に無効な出力が表示される原因となったサービスハングの問題を修正しました

##### 既知の問題

- なし

#### 2023 年 3 月 (プラットフォーム: 4.18.2303.8 |エンジン: 1.1.20200.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.387.695.0**
- リリース日: **2023 年 4 月 4 日 (エンジン) / 2023 年 4 月 11 日 (プラットフォーム)**
- プラットフォーム: **4.18.2303.8**
- エンジン: **1.1.20200.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 2023 年 4 月以降、毎月のプラットフォームとエンジンバージョンのリリース情報 (この記事では) には、エンジンとプラットフォームの 2 つの日付が含まれるようになりました
- ファイル ハッシュのサポートの強化
- 親キーの悪用からレジストリ キーを保護するためのサポートを追加しました
- 親キーの悪用に対するレジストリ キーの改ざん防止の強化
- DLP とデバイス制御のログ処理の改善
- 開発者ドライブのパフォーマンスの向上

##### 既知の問題

- なし

#### 2023 年 2 月 (プラットフォーム: 4.18.2302.7 |エンジン: 1.1.20100.6)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.385.68.0**
- リリース日: **2023 年 3 月 27 日**
- プラットフォーム: **4.18.2302.7**
- エンジン: **1.1.20100.6**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference) を使用した攻撃面の縮小ルールの出力を修正しました
- Get-MpPreference での脅威の DefaultAction 出力を修正しました
- .NET アプリケーションのファイル コピー操作中の Defender パフォーマンスの向上
- アプリ ブロック[警告機能Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)修正
- ユーザーに除外の表示を許可するオプトイン機能を追加しました
- [修正された ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)の警告ポリシー
- 検疫アーカイブ ファイルの最大サイズを 4 GB に増やしました
- 脅威の修復ロジックの機能強化
- 一時的な除外に対する [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) の強化
- [Defender PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/defender) モジュールでのタイム ゾーンの計算を修正しました
- Defender PowerShell モジュールでの除外のマージ ロジックを修正しました
- コンテキスト除外構文 [の](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions) 機能強化
- スケジュールされたスキャンの堅牢性の向上
- 内部データベース ファイルの保守性の向上
- 拡張証明書インジケーターの決定ロジック
- メモリ使用量の拡張

##### 既知の問題

- なし

#### 2023 年 1 月 (プラットフォーム: 4.18.2301.6 |エンジン: 1.1.20000.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.383.26.0**
- リリース日: **2023 年 2 月 14 日**
- プラットフォーム: **4.18.2301.6**
- エンジン: **1.1.20000.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)処理ロジックの改善
- Sense トークンのセキュリティ強化を更新しました
- [Defender CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp) モジュールの更新チャネル ロジックの改善

##### 既知の問題

- なし

#### 2022 年 11 月 (プラットフォーム: 4.18.2211.5 |エンジン: 1.1.19900.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.381.144.0**
- リリース日: **2022 年 12 月 8 日**
- プラットフォーム: **4.18.2211.5**
- エンジン: **1.1.19900.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 強化された脅威保護機能
- 強化された [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) 機能
- 新しくオンボードされたデバイスの改ざん防止の強化
- [クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)のためのレポートの改善
- [フォルダー アクセスの制御](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)通知の強化
- ネットワーク共有のスキャンの改善
- 野生のカードを含むホスト ファイルの処理の強化
- [スキャン イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/customize-run-review-remediate-scans-microsoft-defender-antivirus)のパフォーマンスの向上

##### 既知の問題

- なし

#### 2022 年 10 月 (プラットフォーム: 4.18.2210.6 |エンジン: 1.1.19800.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.379.4.0**
- リリース日: **2022 年 11 月 10 日**
- プラットフォーム: **4.18.2210.6**
- エンジン: **1.1.19800.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 応答性/使いやすさが低下する可能性がある品質の問題に対処しました
- ウイルス対策エンジンでのハング検出の改善
- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)機能の強化
- Intuneのレポートを解決するためにブロックするように、脅威 & 脆弱性管理 (TVM)-warn アクションと TVM ブロック アクションを変更しました
- のポリシーからクリーン アクションIntune削除されました`ThreadSeverityDefaultAction`
- スケジュールされたタスク時間の構成をランダム化Intuneポリシーに追加しました
- `DisableSMTPParsing`ネットワーク保護の管理性を追加しました
- 動作監視の改善を追加しました
- Windows Defender のイベント 1151 の正規化された日付形式
- 特定の条件下で cdrom ドライブをマウントするときの `\device\cdrom*` 除外の更新に関連するデッドロックを修正しました
- 脅威検出のための PID 情報の改善

##### 既知の問題

- なし

#### 2022 年 9 月 (プラットフォーム: 4.18.2209.7 |エンジン: 1.1.19700.3)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.377.8.0**
- リリース日: **2022 年 10 月 10 日**
- プラットフォーム: **4.18.2209.7**
- エンジン: **1.1.19700.3**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- サーバー SKU での Defender フォールバック順序の処理の改善
- OOBE プロセス中の Defender 更新プログラムを修正しました
- 信頼されたインストーラーのセキュリティ記述子の脆弱性を修正しました
- [Microsoft Defenderウイルス対策の除外の可視性を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)修正しました
- PowerShell コマンドレットのフォールバック順序の出力を修正しました
- Server Core 2019 SKU での Defender プラットフォーム更新プログラムの失敗を修正しました
- サーバー SKU での Defender 無効化構成の強化サポートの強化
- サーバーでの [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) のための Defender 構成ロジックの改善
- [ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)の WARN モードが改善されました
- OSX の証明書処理の改善
- FilesStash の場所をスキャンするためのログ記録の改善
- プラットフォーム バージョン 4.18.2208.0 以降: サーバーがMicrosoft Defender for Endpointにオンボードされている場合、"Windows Defender をオフにする" [グループ ポリシー設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#update-endpoint-protection-configuration)は、Windows Server 2012 R2 以降のオペレーティング システムで Windows Defender ウイルス対策を完全に無効にしなくなります。 代わりに、無視されるか ([ForceDefenderPassiveMode](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#manually-set-microsoft-defender-antivirus-to-passive-mode-on-windows-server) が明示的に構成されている場合)、ウイルス対策Microsoft Defender[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows#comparing-active-mode-passive-mode-and-disabled-mode) (`ForceDefenderPassiveMode`が構成されていない場合) に配置されます。 さらに、 [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) を使用すると、 `ForceDefenderPassiveMode` を `0`に変更してアクティブ モードに切り替えることができますが、パッシブ モードには切り替えできません。 これらの変更は、Microsoft Defender for Endpointにオンボードされているサーバーにのみ適用されます。 詳細については、「[Microsoft Defenderウイルス対策と他のセキュリティ製品との互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#microsoft-defender-antivirus-and-non-microsoft-antivirusantimalware-solutions)」を参照してください

##### 既知の問題

- 一部のお客様は、プレビューからプラットフォーム更新プログラム 4.18.2209.2 を受け取った可能性があります。 これにより、更新後にサービスが開始状態でスタックする可能性があります。

#### 2022 年 8 月 (プラットフォーム: 4.18.2207.7 |エンジン: 1.1.19600.3)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.373.1647.0**
- リリース日: **2022 年 9 月 6** 日
- プラットフォーム: **4.18.2207.7**
- エンジン: **1.1.19600.3**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- プラットフォーム バージョン 4.18.2207.7 以降では、動的署名の有効期限レポートの既定の動作が変更され、潜在的な 2011 イベント通知のフラッディングが減ります。 「イベント ログとエラー コードを確認する」の「**イベント ID: 2011**」を参照[して、Microsoft Defender ウイルス対策に関する問題をトラブルシューティングする](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
- WS2012R2 Server と Windows Server 2016 での統合エージェント インストーラーの問題を修正しました
- カスタム検出の修復の問題を修正しました
- 動作監視に関連する競合状態を修正しました
- Defender dlls で複数のデッドロック シナリオを解決しました
- ASR ルールに対する Windows トースト通知の頻度の向上

##### 既知の問題

- なし

#### 2022 年 7 月 (プラットフォーム: 4.18.2207.5 |エンジン: 1.1.19500.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.373.219.0**
- リリース日: **2022 年 8 月 15 日**
- プラットフォーム: **4.18.2207.5**
- エンジン: **1.1.19500.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defender ウイルス対策がアクティブな場合の[ハイブリッド スリープ](https://learn.microsoft.com/ja-jp/windows-hardware/customize/power-settings/sleep-settings-hybrid-sleep)遅延のパフォーマンスの向上
- [侵害の指標をブロックするカスタム証明書](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)に関連するクライアント検出動作を修正しました
- [AntiMalware Scan Interface (AMSI)](https://learn.microsoft.com/ja-jp/windows/win32/amsi/antimalware-scan-interface-portal) キャッシュのパフォーマンスの向上
- [Microsoft Visual Basic for Applications](https://learn.microsoft.com/ja-jp/office/vba/language/concepts/getting-started/64-bit-visual-basic-for-applications-overview) (VBA) 関連のマクロの検出と修復の改善
- AMSI 除外の処理の改善
- Host Intrusion Prevention System (HIPS) ルール処理でのデッドロック検出が修正されました。 (HIPS と Defender for Endpoint の詳細については、「 [サードパーティの HIPS から ASR ルールへの移行](https://learn.microsoft.com/ja-jp/defender-endpoint/migrating-asr-rules)」を参照してください)。
- `MsMpEng.exe` がプライベート バイトを消費していたメモリ リークを修正しました。 (高い CPU 使用率も問題である場合は、「[Microsoft Defender ウイルス対策による高い CPU 使用率](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-scenarios)」を参照してください)
- [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)によるデッドロックを修正しました
- 信頼検証の改善
- レガシ オペレーティング プラットフォームでのエンジン クラッシュの問題を修正しました
- パフォーマンス アナライザー v3 の更新プログラム: トップ パス サポート、スキャン スキップ情報、OnDemand スキャン サポートを追加しました。 「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
- ファイル コピー操作中の Defender パフォーマンスの向上
- [トラブルシューティング モード](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable)の機能強化を追加しました
- 更新/再起動の間で Defender WINEVT チャネルの修正が追加されました。 (WINEVT の詳細については、「 [Windows イベント ログ](https://learn.microsoft.com/ja-jp/windows/win32/api/_wes/)」を参照してください)。
- 起動時/更新時の [Defender WMI 管理](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus) バグの修正を追加しました
- [Windows イベント ビューアー Operational イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)で重複した 2010/2011 の修正プログラムを追加しました
- [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) スタック プロセストークンの強化のサポートを追加しました

##### 既知の問題

- プラットフォーム更新プログラム 4.18.2207.5 をデプロイしているお客様は、アプリケーションに影響を与える可能性のあるネットワーク パフォーマンスの低下が発生する可能性があります。

#### 2022 年 5 月 (プラットフォーム: 4.18.2205.7 | エンジン: 1.1.19300.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.369.88.0**
- リリース日: **2022 年 6 月 22 日**
- プラットフォーム: **4.18.2205.7**
- エンジン: **1.1.19300.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 更新プログラムの ETW チャネル構成の修正プログラムを追加しました
- より具体的な除外ターゲット設定を可能にする、コンテキストの除外に関するサポートを追加しました
- 固定コンテキストの最大サイズ
- [ASR LSASS 検出](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)の修正プログラムを追加しました
- SHSetKnownFolder にルール除外ロジックの修正プログラムを追加しました
- 履歴ストアの AMSI ディスク使用制限を追加しました
- 署名の更新を受け入れることを拒否する Defender サービスの修正を追加しました

##### 既知の問題

- なし

#### 2022 年 3 月 *の更新プログラム* (プラットフォーム: 4.18.2203.5 |エンジン: 1.1.19200.5)

*2022 年 3 月の Microsoft Defender エンジン更新プログラム (**1.1.19100.5**) を適用したお客様は、高いリソース使用率 (CPU またはメモリ) が発生した可能性があります。 Microsoft は、以前のバージョンで導入されたバグを解決する更新プログラム (**1.1.19200.5**) をリリースしました。 お客様は、ウイルス対策エンジン (**1.1.19200.5**) のこの新しいエンジン ビルド以上に更新することをお勧めします。 パフォーマンスの問題が完全に修正されるようにするには、更新プログラムを適用した後にマシンを再起動することをお勧めします。*

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.363.817.0**
- リリース日: **2022 年 4 月 22 日**
- プラットフォーム: **4.18.2203.5**
- エンジン: **1.1.19200.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

#### 新機能

- 2022 年 3 月以前の Microsoft Defender エンジン更新プログラム (1.1.19100.5) に関連する高いリソース使用率 (CPU またはメモリ) に関する問題を解決します

##### 既知の問題

- なし

#### 2022 年 3 月 (プラットフォーム: 4.18.2203.5 |エンジン: 1.1.19100.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.361.1449.0**
- リリース日: **2022 年 4 月 7 日**
- プラットフォーム: **4.18.2203.5**
- エンジン: **1.1.19100.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Outlook アドインをブロックした [attack surface reduction rule](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) の修正プログラムを追加しました
- [behavior monitoring](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus) の短いライブ プロセスに関連するパフォーマンスの問題の修正プログラムを追加しました
- [AMSI](https://learn.microsoft.com/ja-jp/windows/win32/amsi/antimalware-scan-interface-portal) 除外の修正プログラムを追加しました
- 強化された [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) 機能
- 構成を使用する場合に、場合によっては`SharedSignaturesPath`が無効になる修正プログラムを追加しました。`SharedSignaturesPath` パラメーターの詳細については、「[Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)」を参照してください。

##### 既知の問題

- リソース使用率 (CPU またはメモリ) が高くなる可能性があります。 2022 年 3 月のプラットフォーム 4.18.2203.5 およびエンジン 1.1.19200.5 の更新プログラムを参照してください。

#### 2022 年 2 月 (プラットフォーム: 4.18.2202.4 | エンジン: 1.1.19000.8)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.361.14.0**
- リリース日: **2022 年 3 月 14 日**
- プラットフォーム: **4.18.2202.4**
- エンジン: **1.1.19000.8**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 検出と動作監視ロジックの改善
- 攻撃面の減少検出をトリガーする誤検知を修正しました
- EDR と高度な追求検出アラートの忠実性を向上する修正を追加しました
- Defender では、トースト ポップアップのカスタム通知がサポートされなくなりました。 この変更を反映するように GPO/Intune/SCCM とドキュメントを変更しました。
- リムーバブル ストレージに書き込まれたファイルの情報とコピーの両方をキャプチャするための改善。
- SmartScreen サービスに到達できない場合のトラフィック出力の改善
- 認証要件を持つプロキシを使用しているお客様の接続性の改善
- ネットワーク FileShares の VDI デバイス更新のバグを修正しました
- ブロック モードの EDR では、新しい CSP を使用した きめ細かいデバイス ターゲット設定がサポートされるようになりました。 「[ブロック モードのエンドポイントでの検出と対応 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)」を参照してください。

##### 既知の問題

- なし

#### 2022 年 1 月 (プラットフォーム: 4.18.2201.10 | エンジン: 1.1.18900.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.357.8.0**
- リリース日: **2022 年 2 月 9 日**
- プラットフォーム: **4.18.2201.10**
- エンジン: **1.1.18900.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- フィルター処理のパフォーマンスにおける動作監視の改善
- TrustedInstaller のセキュリティ強化
- 改ざん防止の改善
- `ScanScheduleTime` の `ScanScheduleOffest` を新しい  コマンドレットに置き換えました。 このポリシーは、スケジュールされたスキャンを実行するための、午前 0 時以降の分数を構成します。
- `-ServiceHealthReportInterval` 設定を [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) に追加しました。 このポリシーは、スケジュールされたスキャンを実行するための時間間隔 (分単位) を構成します。
- `AllowSwitchToAsyncInspection` 設定を [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) に追加しました。 このポリシーを使用すると、同期的に検査されたネットワーク フローが、確認および検証された後に非同期検査に切り替えることができます。
- パフォーマンス アナライザー v2 の更新プログラム: リモート PowerShell と PowerShell 7.x のサポートを追加しました。 「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
- Microsoft Defender ウイルス対策ネットワーク検査システム ドライバーの重複する可能性があるパケットバグを修正しました。

##### 既知の問題

- なし

#### 2021 年 11 月 (プラットフォーム: 4.18.2111.5 | エンジン: 1.1.18800.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.355.2.0**
- リリース日: **2021 年 12 月 9 日**
- プラットフォーム: **4.18.2111.5**
- エンジン: **1.1.18800.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Exchange サーバーでの特定の集中的なシナリオの CPU 使用効率の改善
- Defender PowerShell モジュールの Get-MpComputerStatus の下に新しいデバイス制御の状態フィールドを追加しました。
- PowerShell で設定したときに `SharedSignatureRoot` 値を削除できないバグを修正しました
- Microsoft Defender for Endpoint で改ざん防止が有効になっていると示されていても、[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)が有効にならなかったバグを修正しました
- Microsoft Defender ウイルス対策用パフォーマンス アナライザー ツールにサポートとバグ修正を追加しました。 詳細については、「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
    - `New-MpPerformanceRecording` に PowerShell ISE のサポートを追加しました
    - `Get-MpPerformanceReport -TopFilesPerProcess` のバグ エラーを修正しました
    - PowerShell 7.x、リモート セッション、PowerShell ISE で `New-MpPerformanceRecording` を使用する場合のパフォーマンス記録セッション リークを修正しました

##### 既知の問題

- なし

#### 2021 年 10 月 (プラットフォーム: 4.18.2110.6 | エンジン: 1.1.18700.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.353.3.0**
- リリース日: **2021 年 10 月 28 日**
- プラットフォーム: **4.18.2110.6**
- エンジン: **1.1.18700.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- ファイル転送プロトコル (FTP) ネットワーク トラフィック カバレッジの改善
- Windows Server 2016 で実行されている Exchange Server での Microsoft Defender の CPU 使用率を低減するための修正
- スキャンの中断の修正
- ブロックされた改ざんの試行がセキュリティ センターに表示されない場合のアラートの修正
- Microsoft Defender サービスの改ざん防御の改善

##### 既知の問題

- なし

#### 2021 年 9 月 (プラットフォーム: 4.18.2109.6 | エンジン: 1.1.18600.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.351.7.0**
- リリース日: **2021 年 10 月 7 日**
- プラットフォーム: **4.18.2109.6**
- エンジン: **1.1.18600.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defender ウイルス対策のエンジンとプラットフォームの更新プログラムの新しい遅延リング。 このリングをオプトインするデバイスは、48 時間の遅延で更新プログラムを受け取ります。 新しい遅延リングは、重要な環境にのみ推奨されます。 「[Microsoft Defender 更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。
- Microsoft Defender 更新プログラムの段階的なロールアウト プロセスの改善

##### 既知の問題

- なし

#### 2021 年 8 月 (プラットフォーム: 4.18.2108.7 | エンジン: 1.1.18500.10)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.349.22.0**
- リリース日: **2021 年 9 月 2 日**
- プラットフォーム: **4.18.2108.7**
- エンジン: **1.1.18500.10**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 動作監視エンジンの改善
- 新しい [Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)をリリースしました
- 悪意のある DLL の読み込みに対する Microsoft Defender ウイルス対策の強化
- TrustedInstaller バイパスに対する Microsoft Defender ウイルス対策の強化
- 人手によるランサムウェア (HumOR) に関するより多くのデータを含めるためのファイル変更通知の拡張

##### 既知の問題

- なし

#### 2021 年 7 月 (プラットフォーム: 4.18.2107.4 | エンジン: 1.1.18400.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.345.13.0**
- リリース日: **2021 年 8 月 5 日**
- プラットフォーム: **4.18.2107.4**
- エンジン: **1.1.18400.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Windows ポータブル デバイスのデバイス制御のサポートを追加しました
- 望ましくない可能性のあるアプリケーション (PUA) 保護は、コンシューマーに対して既定でオンになっています (「[Microsoft Defender ウイルス対策で望ましくない可能性のあるアプリケーションをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus)」を参照してください。)
- グループ ポリシー オブジェクト管理システムのスケジュールされたスキャンは、ユーザーが構成したスキャン時間に従います
- 動作監視エンジンの改善

##### 既知の問題

- なし

#### 2021 年 6 月 (プラットフォーム: 4.18.2106.5 | エンジン: 1.1.18300.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.343.17.0**
- リリース日: **2021 年 6 月 28 日**
- プラットフォーム: **4.18.2106.5**
- エンジン: **1.1.18300.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Microsoft Defender 更新プログラムの段階的なロールアウト プロセスを管理するための新しいコントロール。 「[Microsoft Defender 更新プログラムの段階的なロールアウト プロセスを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)」を参照してください。
- 動作監視エンジンの改善
- マルウェア対策定義のロールアウトの改善
- Microsoft Edge ネットワーク イベントの拡張検査

##### 既知の問題

- なし

#### 2021 年 5 月 (プラットフォーム: 4.18.2105.4 | エンジン: 1.1.18200.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.341.8.0**
- リリース日: **2021 年 6 月 3 日**
- プラットフォーム: **4.18.2105.4**
- エンジン: **1.1.18200.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/client-behavioral-blocking)の改善
- [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)の通知フィルター機能を修正しました

##### 既知の問題

- なし

#### 2021 年 4 月 (プラットフォーム: 4.18.2104.14 | エンジン: 1.1.18100.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.337.2.0**
- リリース日: **2021 年 4 月 26 日 (エンジン: 2021** 年 5 月 5 日リリースの 1.1.18100.6)
- プラットフォーム: **4.18.2104.14**
- エンジン: **1.1.18100.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- その他の動作監視ロジック
- カーネル モードのキー ロガー検出を改善しました
- [Microsoft Defender 更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-gradual-rollout)の段階的なロールアウト プロセスを管理するための新しいコントロールを追加しました

##### 既知の問題

- なし

#### 2021 年 3 月 (プラットフォーム: 4.18.2103.7 | エンジン: 1.1.18000.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.335.36.0**
- リリース日: **2021 年 4 月 2 日**
- プラットフォーム: **4.18.2103.7**
- エンジン: **1.1.18000.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 動作監視エンジンの改善
- ネットワーク ブルートフォース攻撃の軽減策の拡張
- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)が有効になっているときの改ざん試行イベント生成の失敗が増えました

##### 既知の問題

- なし

#### 2021 年 2 月 (プラットフォーム: 4.18.2102.3 | エンジン: 1.1.17900.7)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.333.7.0**
- リリース日: **2021 年 3 月 9 日**
- プラットフォーム: **4.18.2102.3**
- エンジン: **1.1.17900.7**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)によるサービスの回復を改善しました
- 改ざん防止の範囲を拡張します

##### 既知の問題

- なし

#### 2021 年 1 月 (プラットフォーム: 4.18.2101.9 | エンジン: 1.1.17800.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.327.1854.0**
- リリース日: **2021 年 2 月 2 日**
- プラットフォーム: **4.18.2101.9**
- エンジン: **1.1.17800.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- シェルコードのエクスプロイト検出の改善
- 資格情報の盗用の試行の可視性の向上
- Microsoft Defender ウイルス対策サービスの改ざん対策機能の改善
- ARM x64 エミュレーションのサポートの改善
- 修正: リアルタイム保護で最初の検出が実行された後も、EDR ブロック通知が脅威の履歴に残る

##### 既知の問題

- なし

#### 2020 年 11 月 (プラットフォーム: 4.18.2011.6 | エンジン: 1.1.17700.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.327.1854.0**
- リリース日: **2020 年 12 月 3 日**
- プラットフォーム: **4.18.2011.6**
- エンジン: **1.1.17700.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [SmartScreen](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/) の状態サポート ログの改善

##### 既知の問題

- なし

#### 2020 年 10 月 (プラットフォーム: 4.18.2010.7 | エンジン: 1.1.17600.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.327.7.0**
- リリース日: **2020 年 10 月 29 日**
- プラットフォーム: **4.18.2010.7**
- エンジン: **1.1.17600.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 特別な脅威カテゴリの新しい説明
- エミュレーション機能の改善
- ホスト アドレスの許可/ブロック機能の改善
- ローカル ユーザー除外のマージを無視するための Defender CSP の新しいオプション

##### 既知の問題

- なし

#### 2020 年 9 月 (プラットフォーム: 4.18.2009.7 | エンジン: 1.1.17500.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.325.10.0**
- リリース日: **2020 年 10 月 1 日**
- プラットフォーム: **4.18.2009.7**
- エンジン: **1.1.17500.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- 検疫内のファイルを復元するには、管理者のアクセス許可が必要になります
- XML 形式のイベントがサポートされるようになりました
- 除外マージを無視する CSP のサポート
- 以下の新しい管理インターフェイス
    - UDP 検査
    - Server 2019 のネットワーク保護
    - ネットワーク保護の IP アドレスの除外
- TPM 測定値の可視性を改善しました
- Office VBA モジュールのスキャンを改善しました

##### 既知の問題

- なし

#### 2020 年 8 月 (プラットフォーム: 4.18.2008.9 | エンジン: 1.1.17400.5)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.323.9.0**
- リリース日: **2020 年 8 月 27 日**
- プラットフォーム: **4.18.2008.9**
- エンジン: **1.1.17400.5**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- より多くのテレメトリ イベントの追加
- スキャン イベント テレメトリの改善
- メモリ スキャンの動作監視の改善
- マクロ ストリームのスキャンの改善
- `AMRunningMode` を Get-MpComputerStatus PowerShell コマンドレットに追加しました
- [DisableAntiSpyware](https://learn.microsoft.com/ja-jp/windows-hardware/customize/desktop/unattend/security-malware-windows-defender-disableantispyware) は無視されます。 Microsoft Defender ウイルス対策は、別のウイルス対策プログラムを検出すると自動的にオフになります。

##### 既知の問題

- なし

#### 2020 年 7 月 (プラットフォーム: 4.18.2007.8 | エンジン: 1.1.17300.4)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.321.30.0**
- リリース日: **2020 年 7 月 28 日**
- プラットフォーム: **4.18.2007.8**
- エンジン: **1.1.17300.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- BITS のテレメトリの改善
- Authenticode コード署名証明書の検証の改善

#### 既知の問題

- なし

#### 2020 年 6 月 (プラットフォーム: 4.18.2006.10 | エンジン: 1.1.17200.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.319.20.0**
- リリース日: **2020 年 6 月 22 日**
- プラットフォーム: **4.18.2006.10**
- エンジン: **1.1.17200.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [サポート ログの場所](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data)を指定する可能性
- パッシブ モードでの積極的なキャッチアップ スキャンのスキップ。
- 従量制課金接続で Defender を更新できます
- キャッシュが無効な場合のパフォーマンス調整を修正しました
- レジストリ クエリを修正しました
- ADMX でのスキャン時間のランダム化を修正しました

##### 既知の問題

- なし

#### 2020 年 5 月 (プラットフォーム: 4.18.2005.4 | エンジン: 1.1.17100.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.317.20.0**
- リリース日: **2020 年 5 月 26 日**
- プラットフォーム: **4.18.2005.4**
- エンジン: **1.1.17100.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- スキャン イベントのログ記録を改善しました
- ユーザー モードのクラッシュ処理を改善しました。
- 改ざん防止用のイベント トレースを追加しました
- AMSI サンプルの送信を修正しました
- AMSI クラウドのブロックを修正しました
- セキュリティ更新プログラムのインストール ログを修正しました

##### 既知の問題

- なし

#### 2020 年 4 月 (プラットフォーム: 4.18.2004.6 | エンジン: 1.1.17000.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.315.12.0**
- リリース日: **2020 年 4 月 30 日**
- プラットフォーム: **4.18.2004.6**
- エンジン: **1.1.17000.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- WDfilter の改善
- 攻撃面の減少検出イベントに、よりアクション可能なイベント データを追加します
- 診断データと WMI のバージョン情報を修正しました
- プラットフォーム更新後の UI の間違ったプラットフォームのバージョンを修正しました
- ファイルレス脅威保護用の動的 URL インテリジェンス
- UEFI スキャン機能
- 更新プログラムのログ記録を拡張します

##### 既知の問題

- なし

#### 2020 年 3 月 (プラットフォーム: 4.18.2003.8 | エンジン: 1.1.16900.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.313.8.0**
- リリース日: **2020 年 3 月 24 日**
- プラットフォーム: **4.18.2003.8**
- エンジン: **1.1.16900.4**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- [MPCmdRun](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) に CPU 調整オプションを追加しました
- 診断機能の改善
- セキュリティ インテリジェンスのタイムアウトを減らします (5 分)
- AMSI エンジンの内部ログ機能を拡張します
- プロセスのブロックに関する通知を改善します

##### 既知の問題

- [**修正済み**] Microsoft Defender ウイルス対策実行時にファイルをスキップする。

#### 2020 年 2 月 (プラットフォーム: - | エンジン: 1.1.16800.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.311.4.0**
- リリース日: **2020 年 2 月 25 日**
- プラットフォーム/クライアント: **-**
- エンジン: **1.1.16800.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- なし

##### 既知の問題

- なし

#### 2020 年 1 月 (プラットフォーム: 4.18.2001.10 | エンジン: 1.1.16700.2)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.309.32.0**
- リリース日: **2020 年 1 月 30 日**
- プラットフォーム/クライアント: **4.18.2001.10**
- エンジン: **1.1.16700.2**
- サポート フェーズ: **テクニカル アップグレード サポート (のみ)**

##### 新機能

- Exchange を実行している WS2016 での BSOD を修正しました
- TMP がネットワーク パスにリダイレクトされたときにプラットフォームの更新をサポートします
- プラットフォームとエンジンのバージョンが [WDSI](https://www.microsoft.com/en-us/wdsi/defenderupdates) に追加される
- 緊急署名の更新を[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)に拡張します
- 4.18.1911.3 ハングの修正

##### 既知の問題

- [**修正済み**] [モダン スタンバイ モード](https://learn.microsoft.com/ja-jp/windows-hardware/design/device-experiences/modern-standby)を使用しているデバイスでは、フィルター ドライバーでハングが発生し、保護のギャップが発生する可能性があります。 顧客には、影響を受けるコンピューターが最新のマルウェア対策プラットフォームに更新されていないように見えます。

重要

この更新プログラムの説明:

- SHA2 をサポートするために、より下位のバージョンのプラットフォームを実行している RS1 デバイスで必要になります。
- ハングの問題があるシステムの再起動フラグがあります。
- 2020 年 4 月に再リリースされ、将来の可用性を維持するために新しい更新プログラムに置き換えられる予定はありません。
- 再起動の要件により更新プログラムとして分類されます。
- [Windows Update](https://support.microsoft.com/Windows/Deployment/Updates-Lifecycle/install-windows-updates) でのみ提供されます。

#### 2019 年 11 月 (プラットフォーム: 4.18.1911.3 | エンジン: 1.1.16600.7)

- セキュリティ インテリジェンス更新プログラムのバージョン: **1.307.13.0**
- リリース日: **2019 年 12 月 7 日**
- プラットフォーム: **4.18.1911.3**
- エンジン: **1.1.17000.7**
- サポート フェーズ: **サポートなし**

##### 新機能

- MpCmdRun のトレース レベルを修正しました
- WDFilter のバージョン情報を修正しました
- 通知の改善 (PUA)
- MRT ログをサポート ファイルに追加します

##### 既知の問題

- この更新プログラムがインストールされると、デバイスはジャンプ パッケージ `4.18.2001.10` が最新のプラットフォーム バージョンに更新できる必要があります。

### 以前の DISM 更新プログラム (サポートされなくなりました)

このセクションに記載されているバージョンはサポートされなくなりました。 現在のバージョンを表示するには、「[展開イメージのサービスと管理 (DISM)のUpdates](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#updates-for-deployment-image-servicing-and-management-dism)」を参照してください。

#### 1.427.707.0

- Defender パッケージのバージョン: `1.427.707.0`
- プラットフォームのバージョン: `4.18.25030.2`
- エンジンのバージョン: `1.25030.1`
- セキュリティ インテリジェンスのバージョン: `1.427.707.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.423.282.0

- Defender パッケージのバージョン: `1.423.282.0`
- プラットフォームのバージョン: `4.18.25010.11`
- エンジンのバージョン: `1.25010.7`
- セキュリティ インテリジェンスのバージョン: `1.423.282.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.423.160.0

- Defender パッケージのバージョン: `1.423.160.0`
- プラットフォームのバージョン: `4.18.25010.11`
- エンジンのバージョン: `1.25010.7`
- セキュリティ インテリジェンスのバージョン: `1.423.160.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.423.227.0

- Defender パッケージのバージョン: `1.423.227.0`
- プラットフォームのバージョン: `4.18.25010.11`
- エンジンのバージョン: `1.25010.7`
- セキュリティ インテリジェンスのバージョン: `1.423.227.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.421.1259.0

- Defender パッケージのバージョン: `1.421.1259.0`
- プラットフォームのバージョン: `4.18.24090.11`
- エンジンのバージョン: `1.24090.11`
- セキュリティ インテリジェンスのバージョン: `1.421.1259.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.421.825.0

- Defender パッケージのバージョン: `1.421.825.0`
- プラットフォームのバージョン: `4.18.24120.1`
- エンジンのバージョン: `1.24120.1`
- セキュリティ インテリジェンスのバージョン: `1.421.825.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.419.396.0

- Defender パッケージのバージョン: `1.419.396.0`
- プラットフォームのバージョン: `4.18.24090.11`
- エンジンのバージョン: `1.24090.2`
- セキュリティ インテリジェンスのバージョン: `1.419.396.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.419.12.0

- Defender パッケージのバージョン: `1.419.12.0`
- プラットフォームのバージョン: `4.18.24090.2`
- エンジンのバージョン: `1.24090.2`
- セキュリティ インテリジェンスのバージョン: `1.419.12.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.417.472.0

- Defender パッケージのバージョン: `1.417.472.0`
- セキュリティ インテリジェンスのバージョン: `1.417.472.0`
- エンジンのバージョン: `1.24080.9`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.415.295.0

- Defender パッケージのバージョン: `1.415.295.0`
- セキュリティ インテリジェンスのバージョン: `1.415.295.0`
- エンジンのバージョン: `1.24070.1`
- プラットフォームのバージョン: `4.18.24070.5`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.415.235.0

- Defender パッケージのバージョン: `1.415.235.0`
- セキュリティ インテリジェンスのバージョン: `1.415.235.0`
- エンジンのバージョン: `1.24070.1`
- プラットフォームのバージョン: `4.18.24070.5`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.411.111.0

- Defender パッケージのバージョン: `1.411.111.0`
- セキュリティ インテリジェンスのバージョン: `1.411.111.0`
- エンジンのバージョン: `1.24050.2`
- プラットフォームのバージョン: `4.18.24050.7`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.411.9.0

- Defender パッケージのバージョン: `1.411.9.0`
- セキュリティ インテリジェンスのバージョン: `1.411.9.0`
- エンジンのバージョン: `1.24040.1`
- プラットフォームのバージョン: `4.18.24040.4`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20230809.1

- Defender パッケージのバージョン: `20230809.1`
- セキュリティ インテリジェンスのバージョン: `1.395.68.0`
- エンジンのバージョン: `1.1.23070.1005`
- プラットフォームのバージョン: `4.18.23070.1004`

##### 修正プログラム

- なし

#### 20230604.1

- Defender パッケージのバージョン: `20230604.1`
- セキュリティ インテリジェンスのバージョン: `1.391.476.0`
- エンジンのバージョン: `1.1.23050.3`
- プラットフォームのバージョン: `4.18.23050.3`

##### 修正プログラム

- なし

#### 20230503.1

- Defender パッケージのバージョン: `20230503.1`
- セキュリティ インテリジェンスのバージョン: `1.389.44.0`
- エンジンのバージョン: `1.1.20300.3`
- プラットフォームのバージョン: `4.18.2304.8`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20230330.2

- Defender パッケージのバージョン: `20230330.2`
- セキュリティ インテリジェンスのバージョン: `1.385.1537.0`
- エンジンのバージョン: `1.1.20100.6`
- プラットフォームのバージョン: `4.18.2302.7`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20230308.1

- Defender パッケージのバージョン: `20230308.1`
- セキュリティ インテリジェンスのバージョン: `1.383.1321.0`
- エンジンのバージョン: `1.1.20000.2`
- プラットフォームのバージョン: `4.18.2301.6`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20230215.1

- Defender パッケージのバージョン: `20230215.1`
- セキュリティ インテリジェンスのバージョン: `1.383.51.0`
- エンジンのバージョン: `1.1.20000.2`
- プラットフォームのバージョン: `4.18.2301.6`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20230118.1

- Defender パッケージのバージョン: `20230118.1`
- セキュリティ インテリジェンスのバージョン: `1.381.2404.0`
- エンジンのバージョン: `1.1.19900.2`
- プラットフォームのバージョン: `4.18.2211.5`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20221209.1

- Defender パッケージのバージョン: `20221209.1`
- セキュリティ インテリジェンスのバージョン: `1.381.144.0`
- エンジンのバージョン: `1.1.19900.2`
- プラットフォームのバージョン: `4.18.2211.5`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20221102.3

- Defender パッケージのバージョン: `20221102.3`
- セキュリティ インテリジェンスのバージョン: `1.377.1180.0`
- エンジンのバージョン: `1.1.19700.3`
- プラットフォームのバージョン: `4.18.2210.4`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20221014.1

- パッケージのバージョン: `20221014.1`
- プラットフォームのバージョン: `4.18.2209.7`
- エンジンのバージョン: `1.1.19700.3`
- セキュリティ インテリジェンスのバージョン: `1.373.208.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220929.1

- パッケージのバージョン: `20220929.1`
- プラットフォームのバージョン: `4.18.2207.7`
- エンジンのバージョン: `1.1.19600.3`
- セキュリティ インテリジェンスのバージョン: `1.373.1243.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220925.2

- パッケージのバージョン: `20220925.2`
- プラットフォームのバージョン: `4.18.2207.7`
- エンジンのバージョン: `1.1.19600.3`
- セキュリティ インテリジェンスのバージョン: `1.373.1371.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220901.4

- パッケージのバージョン: `20220901.4`
- プラットフォームのバージョン: `4.18.2205.7`
- エンジンのバージョン: `1.1.19500.2`
- セキュリティ インテリジェンスのバージョン: `1.373.1371.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220802.1

- パッケージのバージョン: `20220802.1`
- プラットフォームのバージョン: `4.18.2205.7`
- エンジンのバージョン: `1.1.19400.3`
- セキュリティ インテリジェンスのバージョン: `1.371.1205.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220629.5

- パッケージのバージョン: `20220629.5`
- プラットフォームのバージョン: `4.18.2205.7`
- エンジンのバージョン: `1.1.19300.2`
- セキュリティ インテリジェンスのバージョン: `1.369.220.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220603.3

- パッケージのバージョン: `20220603.3`
- プラットフォームのバージョン: `4.18.2203.5`
- エンジンのバージョン: `1.1.19200.6`
- セキュリティ インテリジェンスのバージョン: `1.367.1009.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220506.6

- パッケージのバージョン: `20220506.6`
- プラットフォームのバージョン: `4.18.2203.5`
- エンジンのバージョン: `1.1.19200.5`
- セキュリティ インテリジェンスのバージョン: `1.363.1436.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220321.1

- パッケージのバージョン: `20220321.1`
- プラットフォームのバージョン: `4.18.2202.4`
- エンジンのバージョン: `1.1.19000.8`
- セキュリティ インテリジェンスのバージョン: `1.351.337.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220305.1

- パッケージのバージョン: `20220305.1`
- プラットフォームのバージョン: `4.18.2201.10`
- エンジンのバージョン: `1.1.18900.3`
- セキュリティ インテリジェンスのバージョン: `1.359.1405.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220203.1

- パッケージのバージョン: `20220203.1`
- プラットフォームのバージョン: `4.18.2111.5`
- エンジンのバージョン: `1.1.18900.2`
- セキュリティ インテリジェンスのバージョン: `1.357.32.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 20220105.1

- パッケージのバージョン: `20220105.1`
- プラットフォームのバージョン: `4.18.2111.5`
- エンジンのバージョン: `1.1.18800.4`
- セキュリティ インテリジェンスのバージョン: `1.355.1482.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2112.01

- パッケージのバージョン: `1.1.2112.01`
- プラットフォームのバージョン: `4.18.2110.6`
- エンジンのバージョン: `1.1.18700.4`
- セキュリティ インテリジェンスのバージョン: `1.353.2283.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2111.02

- パッケージのバージョン: `1.1.2111.02`
- プラットフォームのバージョン: `4.18.2110.6`
- エンジンのバージョン: `1.1.18700.4`
- セキュリティ インテリジェンスのバージョン: `1.353.613.0`

##### 修正プログラム

- ローカライズ ファイルに関する問題を修正しました

##### その他の情報

- なし

#### 1.1.2110.01

- パッケージのバージョン: `1.1.2110.01`
- プラットフォームのバージョン: `4.18.2109.6`
- エンジンのバージョン: `1.1.18500.10`
- セキュリティ インテリジェンスのバージョン: `1.349.2103.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2109.01

- パッケージのバージョン: `1.1.2109.01`
- プラットフォームのバージョン: `4.18.2107.4`
- エンジンのバージョン: `1.1.18400.5`
- セキュリティ インテリジェンスのバージョン: `1.347.891.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2108.01

- パッケージのバージョン: `1.1.2108.01`
- プラットフォームのバージョン: `4.18.2107.4`
- エンジンのバージョン: `1.1.18300.4`
- セキュリティ インテリジェンスのバージョン: `1.343.2244.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2107.02

- パッケージのバージョン: `1.1.2107.02`
- プラットフォームのバージョン: `4.18.2105.5`
- エンジンのバージョン: `1.1.18300.4`
- セキュリティ インテリジェンスのバージョン: `1.343.658.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2106.01

- パッケージのバージョン: `1.1.2106.01`
- プラットフォームのバージョン: `4.18.2104.14`
- エンジンのバージョン: `1.1.18100.6`
- セキュリティ インテリジェンスのバージョン: `1.339.1923.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2105.01

- パッケージのバージョン: `1.1.2105.01`
- プラットフォームのバージョン: `4.18.2103.7`
- エンジンのバージョン: `1.1.18100.6`
- セキュリティ インテリジェンスのバージョン: `1.339.42.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2104.01

- パッケージのバージョン: `1.1.2104.01`
- プラットフォームのバージョン: `4.18.2102.4`
- エンジンのバージョン: `1.1.18000.5`
- セキュリティ インテリジェンスのバージョン: `1.335.232.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2103.01

- パッケージのバージョン: `1.1.2103.01`
- プラットフォームのバージョン: `4.18.2101.9`
- エンジンのバージョン: `1.1.17800.5`
- セキュリティ インテリジェンスのバージョン: `1.331.2302.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2102.03

- パッケージのバージョン: `1.1.2102.03`
- プラットフォームのバージョン: `4.18.2011.6`
- エンジンのバージョン: `1.1.17800.5`
- セキュリティ インテリジェンスのバージョン: `1.331.174.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2101.02

- パッケージのバージョン: `1.1.2101.02`
- プラットフォームのバージョン: `4.18.2011.6`
- エンジンのバージョン: `1.1.17700.4`
- セキュリティ インテリジェンスのバージョン: `1.329.1796.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2012.01

- パッケージのバージョン: `1.1.2012.01`
- プラットフォームのバージョン: `4.18.2010.7`
- エンジンのバージョン: `1.1.17600.5`
- セキュリティ インテリジェンスのバージョン: `1.327.1991.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2011.02

- パッケージのバージョン: `1.1.2011.02`
- プラットフォームのバージョン: `4.18.2010.7`
- エンジンのバージョン: `1.1.17600.5`
- セキュリティ インテリジェンスのバージョン: `1.327.658.0`

##### 修正プログラム

- なし

##### その他の情報

- Microsoft Defender ウイルス対策の署名を更新しました

#### 1.1.2011.01

- パッケージのバージョン: `1.1.2011.01`
- プラットフォームのバージョン: `4.18.2009.7`
- エンジンのバージョン: `1.1.17600.5`
- セキュリティ インテリジェンスのバージョン: `1.327.344.0`

##### 修正プログラム

- なし

##### その他の情報

- なし

#### 1.1.2009.10

- パッケージのバージョン: `1.1.2011.01`
- プラットフォームのバージョン: `4.18.2008.9`
- エンジンのバージョン: `1.1.17400.5`
- セキュリティ インテリジェンスのバージョン: `1.327.2216.0`

##### 修正プログラム

- なし

##### その他の情報

- Windows 10 RS1 以降の OS インストール イメージのサポートを追加しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/mtd"} -->
## Microsoft Defender for Endpoint - モバイル脅威防御 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/mtd
- Summary: Microsoft Defender for Endpointモバイル脅威防御ソリューションが、Web、ネットワーク、アプリベースの脅威から Android および iOS デバイスを保護する方法について説明します。

Android と iOS のMicrosoft Defender for Endpointは、**モバイル脅威防御 (MTD)** ソリューションです。 多くの場合、企業は脆弱性や攻撃からコンピューターを保護することに積極的ですが、モバイル デバイスは監視されておらず、保護されていません。 モバイル プラットフォームには、いくつかの組み込みの保護 (アプリの分離や審査済みのコンシューマー アプリ ストアなど) がありますが、これらのプラットフォームは、Web ベースやその他の高度な攻撃に対して脆弱なままです。 機密性の高い作業情報にアクセスするためにデバイスを使用するユーザーが増えるにつれて、企業はデバイスとリソースを保護するために MTD ソリューションをデプロイすることが不可欠です。

注:

この概要では、モバイル脅威防御ソリューションMicrosoft Defender for Endpointについて説明します。 Android Mobile Threat Defense (MTD) ロールと混同しないでください。これは、追加のプラットフォーム レベルの保護のためにエンドポイントのDefenderに割り当てる Android Enterprise プラットフォームロールです。 詳細については、「[Microsoft Defender for Endpointの Android Mobile Threat Defense (MTD) ロール」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/android-mobile-threat-defense-role)。

Android と iOS のMicrosoft Defender for Endpointには、次の主要な機能があります。

| 機能 | 説明 |
| --- | --- |
| Web 保護 | フィッシング対策、安全でないネットワーク接続のブロック、URL とドメインのカスタム インジケーターのサポート。 (ファイルインジケーターと IP インジケーターは現在サポートされていません)。 |
| マルウェア対策 (Android のみ) | 悪意のあるアプリ、APK ファイル、および APK 以外のファイル (ドキュメント、アーカイブ、スクリプトなど) のスキャン。 詳細については、「 [APK 以外のファイル スキャンを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-non-apk-file-scanning)」を参照してください。 |
| 脱獄検出 (iOS のみ) | 脱獄されたデバイスの検出。 |
| ルート検出 (Android - プレビュー) | ルート化されたデバイスの検出。 |
| Microsoft Defender 脆弱性の管理 (MDVM) | オンボードされたモバイル デバイスの脆弱性評価。 Android と iOS の両方に対する OS とアプリの脆弱性評価が含まれます。 詳細については、「[Microsoft Defender 脆弱性の管理とは](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)」を参照してください。 |
| ネットワーク保護 | 不正な Wi-Fi 関連する脅威と不正な証明書に対する保護。"許可" に追加する機能は、Intuneのルート CA 証明書とプライベート ルート CA 証明書を一覧表示し、エンドポイントとの信頼を確立します。 |
| 統合アラート | 統合Microsoft Defender ポータル内のすべてのプラットフォームからのアラート。 |
| 条件付きアクセス、条件付き起動 | リスクの高いデバイスが企業リソースにアクセスできないようにブロックする。 Defender for Endpoint リスクシグナルは、アプリ保護ポリシー (MAM) にも追加できます。 |
| プライバシーコントロール | Microsoft Defender for Endpointによって送信されるデータを制御することで、脅威レポートのプライバシーを構成します。 プライバシー制御は、管理者とエンド ユーザーが使用できます。 登録済みデバイスと登録解除済みデバイス用にも存在します。 |
| Microsoft Tunnel との統合 | 1 つのアプリでセキュリティと接続を有効にする VPN ゲートウェイ ソリューションである Microsoft Tunnel との統合。 Android と iOS の両方で使用できます。 |

これらの機能は、Microsoft Defender for Endpointライセンス所有者が利用できます。 詳細については、「 [ライセンス要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

最新の機能と利点については、お [知らせ](https://aka.ms/mdeblog)をお読みください。

### 概要とデプロイ

この記事の手順にはMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

MTD の機能とデプロイの概要については、次のビデオをご覧ください。

#### Intune に既に登録されているデバイスのオンボーディング

Microsoft Intuneに既に登録されているデバイスは、再登録を必要とせずにMicrosoft Defender for Endpointにオンボードできます。 Defender アプリをインストールし、必要な構成プロファイルを割り当てると、デバイスは自動的にオンボードを完了します。

##### Android (Intune登録済みデバイス)

1. サポートされている Android Enterprise シナリオの 1 つで、デバイスが既にIntuneに登録されていることを確認します。
2. Intuneを使用してMicrosoft Defender for Endpoint アプリをデプロイします。
3. Microsoft Defender for Endpoint構成プロファイルを割り当てます。

    - Web 保護
    - ネットワーク保護
    - アプリ保護 (該当する場合)

    Defender アプリが構成を受け取ると、デバイスは自動的にオンボードされます。
4. 条件付きアクセスを使用して、必要に応じてユーザーのオンボードを適用します。

##### iOS/iPadOS (Intune登録済みデバイス)

1. デバイスが ADE、^\*^、Apple Configurator、^\*^、デバイス登録、またはユーザー登録を使用して登録されていることを確認します。
2. Intuneを使用してMicrosoft Defender for Endpointをデプロイします。
3. 以下の対象に Defender for Endpoint 構成ポリシーを割り当てる:
    - Web 保護
    - ネットワーク保護
    - ゼロタッチ オンボード (監視対象デバイスの場合)

^\*^ ポリシーが配信されると、アプリはユーザー操作なしでデバイスを自動的に構成してオンボードします。

注:

既存のIntune登録済みデバイスを再登録する必要はありません。 オンボードは、Defender アプリと MTD 構成ポリシーがデバイスに配信された後に自動的に行われます。

#### デプロイ

次の表は、Android と iOS にMicrosoft Defender for Endpointをデプロイする方法をまとめたものです。 詳細なドキュメントについては、次の記事を参照してください。

- [Android でのMicrosoft Defender for Endpointの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)と
- [iOS 用 Microsoft Defender for Endpoint の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios)

### サポートされている Android 登録シナリオ

| シナリオ | デバイスでポータル サイト アプリが必要ですか? | 保護プロファイル/前提条件 | デプロイ方法 |
| --- | --- | --- | --- |
| 仕事用プロファイルを使用する Android Enterprise の個人所有デバイス | はい | 作業プロファイル セクションのみを保護します。 [仕事用プロファイルの詳細をご覧ください](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/android-deployment-scenarios-app-protection-work-profiles) | [Microsoft Intune: Android でMicrosoft Defender for Endpointをデプロイして構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |
| 個人プロファイルを使用する Android Enterprise の個人所有デバイス | はい | 個人プロファイルを保護します。 顧客も仕事用プロファイルを持っている場合は、デバイス全体を保護します。 <br>- 個人用プロファイルでポータル サイト アプリを有効にする必要があります。<br>- 個人用プロファイルでMicrosoft Defenderを有効にするには、Microsoft Defenderが作業プロファイルに既にインストールされ、アクティブになっている必要があります。 | [Microsoft Intune: Android でMicrosoft Defender for Endpointをデプロイして構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |
| Android Enterprise の企業所有の仕事用プロファイル (COPE) | はい | 作業プロファイル セクションのみを保護します。 ポータル サイト アプリとMicrosoft Intune アプリの両方が自動的にインストールされます。 | [Microsoft Intune: Android でMicrosoft Defender for Endpointをデプロイして構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |
| Android Enterprise 企業所有のフル マネージド - 仕事用プロファイルなし (COBO) | はい | デバイス全体を保護します。 ポータル サイト アプリとMicrosoft Intune アプリの両方が自動的にインストールされます。 | [Microsoft Intune: Android でMicrosoft Defender for Endpointをデプロイして構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |
| MAM | はい (インストール済み、セットアップは必要ありません) | 登録済みのアプリのみを保護します。 MAM は、デバイス登録の有無にかかわらず、また Microsoft 以外の Enterprise Mobility Management に登録されているデバイスもサポートしています。 | [アプリ保護ポリシー (MAM) を使用して Android リスクシグナルに対するMicrosoft Defender for Endpointを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure-mam) |
| デバイス管理者 (2024 年 12 月 31 日非推奨) | はい | Intuneと Defender for Endpoint は、2024 年 12 月に Google Mobile Services (GMS) にアクセスできるデバイスでの Android デバイス管理者管理のサポートを終了しました。 | [Microsoft Intune: Android でMicrosoft Defender for Endpointをデプロイして構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |

#### サポートされていない Android 登録シナリオ

現在、次のシナリオはサポートされていません。

- **Android Enterprise 企業所有の個人プロファイル**
- **Android Enterprise 企業所有の専用端末 (COSU) (キオスク/共有)**
- **Android Open-Source プロジェクト (AOSP)**

#### Android の低タッチ オンボードでサポートされているシナリオ

- ワーク プロファイルを使用する個人所有の Android Enterprise デバイス。
- Android Enterprise の会社所有端末向け仕事用プロファイル (COPE)。
- Android Enterprise 企業所有の完全管理 - 仕事用プロファイルなし (COBO)。

### サポートされている iOS 登録シナリオ

| シナリオ | デバイスでポータル サイト アプリが必要ですか? | 保護プロファイル/前提条件 | デプロイ方法 |
| --- | --- | --- | --- |
| 監視対象デバイス (ADE と Apple Configurator の登録) | はい | デバイス全体を保護します。 ADE の場合、Just in Time (JIT) 登録を使用するユーザーの場合、ポータル サイト アプリは必要ありません。これは、アプリがサーバーに接続してデバイスを自動的に登録するためですIntune | [Microsoft Intuneを使用して iOS にMicrosoft Defender for Endpointをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#deployment-steps-applicable-for-both-supervised-and-unsupervised-devices) |
| 管理対象外デバイス (デバイス登録) | はい | デバイス全体を保護します。 Web ベースのデバイス登録の場合、管理されたアプリがサインインした後、ポータル サイト アプリではなく構成ポリシーが直接ダウンロードされるため、ポータル サイト アプリは必要ありません | [Microsoft Intuneを使用して iOS にMicrosoft Defender for Endpointをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#deployment-steps-applicable-for-both-supervised-and-unsupervised-devices) |
| 非監視デバイス（ユーザー登録） | はい | デバイス全体を保護します。 例外は TVM 機能であり、管理者によってプッシュされた作業アプリのみが保護されます。 Web 保護はデバイス レベルで機能し、すべてのアプリからのネットワーク トラフィックをスキャンします。 | [Microsoft Intuneを使用して iOS にMicrosoft Defender for Endpointをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#user-enrollment-setup-only-for-intune-user-enrolled-devices) |
| MAM | 不要 | 登録済みのアプリのみを保護します。 VPN はデバイス全体にアクセスでき、すべてのアプリ トラフィックをスキャンできます | [モバイル アプリケーション管理を使用して iOS にMicrosoft Defender for Endpointをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install-unmanaged) |

#### サポートされていない iOS 登録シナリオ

iOS 専用/共有/キオスク デバイス登録はサポートされていません。

#### iOS ゼロタッチ オンボーディングでサポートされるシナリオ

- 監視対象デバイス (ADE と Apple Configurator の登録)
- 未管理デバイス (デバイス登録)

#### エンドユーザーのオンボーディング

- [iOS 登録済みデバイスに対してゼロタッチ オンボードを構成](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#zero-touch-silent-onboarding-to-defender-for-endpoint)する: 管理者は、登録された iOS デバイスのMicrosoft Defender for Endpointを、ユーザーがアプリを開かなくても自動的にオンボードするようにゼロタッチ インストールを構成できます。
- [条件付きアクセスを構成してユーザーオンボードを適用する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#conditional-access-with-defender-for-endpoint-on-android): 条件付きアクセスを適用すると、デプロイ後にユーザーがMicrosoft Defender for Endpoint アプリにオンボードされるようにすることができます。 Defender for Endpoint リスク シグナルを使用した条件付きアクセスの構成に関する簡単なデモについては、このビデオをご覧ください。

#### 導入を簡素化

- [iOS - ゼロタッチ登録](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#zero-touch-silent-onboarding-to-defender-for-endpoint)
- [Microsoft Intune: Android Enterprise - Always-on VPN のセットアップ](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android#set-up-always-on-vpn)
- [iOS - VPN プロファイルの自動セットアップ](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#auto-onboarding-of-vpn-profile-simplified-onboarding)

### 標準デバイス接続URL

本記事では、AndroidおよびiOS上のMicrosoft Defender for Endpointでのデバイスのオンボーディングおよび保守に関する標準的な接続要件を提供します。 ネットワークおよびセキュリティ管理者は、デバイスが Microsoft Defender for Endpoint サービスとオンボーディング時および継続的な運用時に通信できるようにするため、以下の URL への通信をファイアウォールとプロキシ サーバーで許可する必要があります。

- **商用クラウド環境：**

    - \*.securitycenter.windows.com
    - \*.endpoint.security.microsoft.com
- **米国政府のクラウド環境(Government Community Cloud(GCC)、Government Community Cloud High(GCC High)、米国 Department of Defense (DoD)):**

    - \*.securitycenter.windows.us
    - \*.endpoint.security.microsoft.us

### パイロット評価

Microsoft Defender for Endpointを使用したモバイル脅威防御の評価中に、より大きなデバイスセットにサービスをデプロイする前に、特定の条件が満たされていることを確認できます。 終了条件を定義し、広くデプロイする前にそれらが満たされていることを確認できます。

この方法は、サービスのロールアウト中に発生する可能性がある潜在的な問題を減らすのに役立ちます。 役立つテストと終了条件を次に示します。

- デバイスインベントリ一覧にデバイスが表示される: モバイル デバイスで Defender for Endpoint のオンボードが正常に完了したら、[Microsoft Defender ポータル](https://security.microsoft.com)のデバイス インベントリにデバイスが一覧表示されていることを確認します。

- フィッシング テストを実行する: `https://smartscreentestratings2.net`を参照し、Microsoft Defender for Endpointによってブロックされていることを確認します。 仕事用プロファイルを持つ Android Enterprise では、仕事用プロファイルのみがサポートされています。
- アラートがダッシュボードに表示される: 前述の検出テストのアラートが[Microsoft Defender ポータル](https://security.microsoft.com)に表示されることを確認します。

Android & iOS での Defender for Endpoint の展開または構成に関するヘルプが必要ですか? 製品のライセンスが 150 以上ある場合は、 [FastTrack 特典](https://learn.microsoft.com/ja-jp/microsoft-365/fasttrack/introduction)を使用してください。 FastTrack の詳細については[、Microsoft FastTrackをご覧](https://fasttrack.microsoft.com/)ください。

### 構成

- [Android の機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
- [監視対象の iOS デバイス用に VPN なしで Web Protection を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#complete-deployment-for-supervised-devices)

### リソース

- [Microsoft Defender for Endpoint 向け Android Mobile Threat Defense (MTD) の役割](https://learn.microsoft.com/ja-jp/defender-endpoint/android-mobile-threat-defense-role)
- [Android 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-android)
- [iOS 上の Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-ios)
- 今後のリリースについては、お [知らせ](https://aka.ms/mdeblog)をお読みください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/network-devices"} -->
## Microsoft Defender for Endpointで認証済みネットワーク スキャンを設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices
- Summary: 認証されたネットワーク スキャンを設定して、Microsoft Defender for Endpoint内のネットワーク デバイスを検出します。

### Overview

認証されたネットワーク スキャンを使用すると、スイッチ、ルーター、WLAN コントローラー、ファイアウォール、VPN ゲートウェイなどのネットワーク インフラストラクチャ デバイスを検出して評価するためのエージェントレスの方法が提供されます。 この記事では、前提条件、スキャナーのインストールと登録、および認証されたネットワーク スキャンを設定し、デバイス インベントリで検出されたデバイスを表示するために必要な構成手順について説明します。

詳細については、「 [認証済みネットワーク スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#authenticated-network-scans)」を参照してください。

注:

Windows 認証済みスキャンは、2025 年 12 月 18 日から非推奨になりました。 詳細については、「 [Windows 認証済みスキャンの非推奨に関する FAQ」を参照してください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management-faq#windows-authenticated-scan-deprecation-faqs)。

### 前提条件

スキャン ジョブを構成するには、Defender の **[セキュリティ設定の管理** ] アクセス許可が必要です。 詳細については、「[ロールベースのアクセス制御のロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

#### サポート対象のデバイス

SNMPv2 または SNMPv3 クエリに応答するネットワーク デバイスは、認証されたネットワーク スキャンによって検出できます。 ベンダーやオペレーティング システムに関係なく、スキャン用にすべてのネットワーク デバイスを構成することをお勧めします。

#### スキャナーでサポートされている Windows バージョン

スキャナーは、Windows 10バージョン 1903 および Windows Server バージョン 1903 以降でサポートされています。 詳細については、「[Windows 10バージョン 1903 および Windows Server バージョン 1903](https://support.microsoft.com/servicing/os/windows-10/2020/11/windows-10-update-history-4)」を参照してください。

注:

テナントごとに最大 40 個のスキャナーをインストールできます。

### スキャナー デバイスを選択する

認証されたネットワーク スキャンを実行するデバイスを選択するには:

- スキャンを計画しているネットワーク デバイスの管理ポートへのネットワーク接続を持つ Defender for Endpoint オンボード デバイス (クライアントまたはサーバー) を決定します。
- Defender for Endpoint スキャン デバイスとターゲット ネットワーク デバイス (ファイアウォールなど) 間の SNMP トラフィックを許可します。
- 脆弱性を評価するネットワーク デバイスを決定します (たとえば、Cisco スイッチや Palo Alto Networks ファイアウォールなど)。
- すべての構成済みネットワーク デバイスで SNMP の読み取り専用が有効になっていることを確認して、Defender for Endpoint スキャン デバイスが構成されたネットワーク デバイスに対してクエリを実行できるようにします。 `SNMP write` は、この機能の適切な機能には必要ありません。
- スキャンするネットワーク デバイス (またはこれらのデバイスが展開されているサブネット) の IP アドレスを取得します。
- ネットワーク デバイスの SNMP 資格情報 (コミュニティ文字列、noAuthNoPriv、authNoPriv、authPriv など) を取得します。 新しいスキャン ジョブを構成するときに資格情報を指定する必要があります。
- プロキシ クライアントの構成: Defender for Endpoint デバイス プロキシ要件以外の追加構成は必要ありません。
- スキャナーの認証と正常な動作を許可するには、次のドメイン/URL を追加します。

    - `*.security.microsoft.com`
    - `*.mdiot.microsoft.com`
    - `login.microsoftonline.com`
    - `*.blob.core.windows.net/networkscannerstable/*`

    注:

    許可されるデータ収集の Defender for Endpoint ドキュメントリストに、すべての URL が指定されているわけではありません。

### スキャナーをインストールする

指定されたデバイスにスキャナーをインストールするには:

1. Microsoft Defender ポータルで、**設定**&gt;**デバイス検出**&gt;**認証済みスキャン**を選択します。
2. スキャナーをダウンロードし、指定された Defender for Endpoint スキャン デバイスにインストールします。

    [Image: 新しい認証済みスキャンの追加画面のスクリーンショット。]

### スキャナーを登録する

指定されたスキャン デバイスまたはその他のデバイス (個人用クライアント デバイスなど) で登録を完了できます。

ユーザーがサインインするアカウントと、サインイン プロセスを完了するために使用するデバイスは、デバイスがMicrosoft Defender for Endpointにオンボードされているのと同じテナントに存在する必要があります。

スキャナーの登録プロセスを完了するには:

1. コマンド ラインに表示される URL をコピーして従い、指定されたインストール コードを使用して登録プロセスを完了します。 URL をコピーするには、コマンド プロンプトの設定を変更する必要がある場合があります。
2. コードを入力し、 **Defender の [セキュリティ設定の管理** ] アクセス許可を持つ Microsoft アカウントを使用してサインインします。

完了すると、サインインしたことを確認するメッセージが表示されます。

注:

更新プログラムを検索するスケジュールされたタスクは、定期的に実行されます。 タスクを実行すると、クライアント デバイス上のスキャナーのバージョンが、更新場所のエージェントのバージョンと比較されます。 更新プログラムの場所は、ネットワーク共有やインターネットなど、Windows が更新プログラムを検索する場所です。

2 つのバージョン間に違いがある場合は、更新プロセスによって、違いがあり更新する必要がある、ローカル コンピューター上のファイルが特定されます。 必要な更新が決定されると、スケジュールされたタスクによって更新プログラムのダウンロードが開始されます。

### 新しい認証済みネットワーク スキャンを構成する

新しい認証済みネットワーク スキャンを構成するには、次の手順を実行します。

1. Microsoft Defender ポータルで、**設定**&gt;**デバイス検出**&gt;**認証済みスキャン**を選択します。
2. [ **新しいスキャンの追加]** を選択し、[ **ネットワーク デバイス認証スキャン** ] を選択し、[ **次へ**] を選択します。

    [Image: 新しいネットワーク デバイス認証スキャンの追加画面のスクリーンショット。]
3. **スキャンをアクティブ化**するかどうかを選択します。
4. **[スキャン名]** を入力します。
5. [ **スキャン デバイス]: ネットワーク デバイスの** スキャンに使用するオンボード デバイスを選択します。
6. **ターゲット (範囲):** スキャンする IP アドレス範囲またはホスト名を入力します。 アドレスを入力するか、CSV ファイルをインポートできます。 ファイルをインポートすると、手動で追加されたアドレスがオーバーライドされます。
7. [ **スキャン間隔]:** 既定では、スキャンは 4 時間ごとに実行されます。 [ **繰り返さない**] を選択して、スキャン間隔を変更することも、1 回だけ実行することもできます。
8. **認証方法**を選択します。

    [**資格情報の提供に Azure KeyVault を使用:**] を選択できます。Azure KeyVault で資格情報を管理している場合は、Azure KeyVault の URL と、スキャン デバイスがアクセスする Azure KeyVault シークレット名を入力して、資格情報を提供できます。 シークレットの値は、次の表に示すように、選択した認証方法によって異なります。

    | 認証方法 | Azure Key Vault のシークレット値 |
    | --- | --- |
    | `AuthPriv` | ユーザー名;AuthPassword;PrivPassword |
    | `AuthNoPriv` | ユーザー名;AuthPassword |
    | `CommunityString` | CommunityString |
9. [ **次へ** ] を選択して、テスト スキャンを実行またはスキップします。
10. **「次へ**」を選択して設定を確認し、次に**「送信**」を選択して新しいネットワークデバイス認証スキャンを作成します。

注:

ネットワーク デバイス インベントリ内のデバイスの重複を防ぐには、各 IP アドレスが複数のスキャン デバイスで 1 回だけ構成されていることを確認します。

#### ネットワーク デバイスをスキャンして追加する

セットアップ プロセス中に、1 回限りのテスト スキャンを実行して、次のことを確認できます。

- Defender for Endpoint スキャン デバイスと構成されたターゲット ネットワーク デバイスの間に接続があります。
- 構成された SNMP 資格情報が正しい。

各スキャン デバイスは、最大 1,500 個の正常な IP アドレス スキャンをサポートできます。 たとえば、100 個の IP アドレスのみが正常な結果を返す 10 の異なるサブネットをスキャンする場合、同じスキャン デバイス上の他のサブネットからさらに 1,400 個の IP アドレスをスキャンできます。

スキャンする IP アドレス範囲/サブネットが複数ある場合、テスト スキャンの結果が表示されるまで数分かかります。 テスト スキャンは、最大 1,024 個のアドレスで使用できます。

テスト スキャンの結果が表示されたら、定期的なスキャンに含めるデバイスを選択できます。 スキャン結果の表示をスキップすると、構成されているすべての IP アドレスがネットワーク デバイス認証スキャンに追加されます (デバイスの応答に関係なく)。 スキャン結果をエクスポートすることもできます。

### デバイス インベントリ内のネットワーク デバイスを表示する

新しく検出されたデバイスは、新しい [ **ネットワーク デバイス** ] タブの [デバイス インベントリ] の下に表示されます。デバイスが更新されるまで、スキャン ジョブを追加してから最大 2 時間かかる場合があります。

[Image: デバイス インベントリの [ネットワーク デバイス] タブのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/network-isolation-exclusions"} -->
## Microsoft Defender for Endpointでのネットワーク分離の除外 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/network-isolation-exclusions
- Summary: 選択的分離アクションをデバイスに適用するときに、特定のプロセス、IP アドレス、またはサービスをネットワーク分離から除外する方法について説明します。

分離の除外を使用すると、選択的分離応答アクションをデバイスに適用することで、特定のプロセス、IP アドレス、またはサービスをネットワーク分離から除外できます。

Microsoft Defender for Endpointでのネットワーク分離により、侵害されたデバイスの通信が制限され、脅威の拡散を防ぐことができます。 ただし、管理ツールやセキュリティ ソリューションなど、特定の重要なサービスを運用したままにする必要がある場合があります。

分離の除外を使用すると、指定されたプロセスまたはエンドポイントがネットワーク分離の制限をバイパスし、ネットワークの広範な露出を制限しながら、重要な機能 (リモート修復や監視など) を継続できます。

### 前提条件

分離の除外を使用する前に、次の前提条件が満たされていることを確認します。

- 分離の除外を有効にする必要があります。
- 分離除外を有効にするには、Security Admin または Manage Security settings の権限、もしくはそれ以上の権限が必要です。

#### サポートされるオペレーティング システム

分離の除外は、次のオペレーティング システムでサポートされています。

- 分離の除外は、Windows 11 バージョン 1703 以降、Windows 10 Windows Server 2016 以降、Windows Server 2012 R2、macOS、Azure Stack HCI OS バージョン 23H2 以降で使用できます。

Warning

**除外すると、デバイスの分離が弱まり、セキュリティ リスクが高まります。 リスクを最小限に抑えるには、厳密に必要な場合にのみ除外を構成します**.

セキュリティ ポリシーに合わせて除外を定期的に確認および更新します。

### 分離モード

分離には、完全分離と**選択的** **分離**の 2 つのモードがあります。

- **完全分離**: 完全分離モードでは、デバイスはネットワークから完全に分離され、例外は許可されません。 Defender エージェントとの重要な通信を除き、すべてのトラフィックがブロックされます。 除外は、完全分離モードでは適用されません。

    完全分離モードは最も安全なオプションであり、高レベルの封じ込めが必要なシナリオに適しています。 完全分離モードの詳細については、「 [ネットワークからデバイスを分離する](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-devices-from-the-network)」を参照してください。
- **選択的分離**: 選択的分離モードを使用すると、管理者は除外を適用して、デバイスの分離状態を維持しながら、重要なツールとネットワーク通信を引き続き機能させることができます。

### 分離除外の使用方法

分離除外を使用するには、分離除外ルールを定義し、デバイスに分離除外を適用する 2 つの手順があります。

[Image: 分離の除外を有効にする方法を示すスクリーンショット。]

Note

分離除外機能が有効になると、以前に埋め込まれたMicrosoft Teams、Outlook、Skypeの除外は適用されなくなり、除外リストはすべてのプラットフォームで空になります。 Microsoft Teams、Outlook、Skype で引き続き分離中にアクセスが必要な場合は、それらの新しい除外規則を手動で定義する必要があります。

Skypeは非推奨となり、既定の除外には含まれません。

#### 手順 1: 設定でグローバル除外を定義する

グローバル分離除外規則を定義するには、次の手順を実行します。

1. [Microsoft Defender portal](https://security.microsoft.com) で、**Settings**&gt;**Endpoints**&gt;**Advanced features**&gt;**Isolation Exclusion Rules** に移動します。
2. 関連する [OS] タブ (Windows ルールまたは Mac ルール) を選択します。
3. [ **+ 除外規則の追加] を選択します**

    [Image: 新しい分離除外ルールを追加する方法を示すスクリーンショット。]
4. [ **新しい除外ルールの追加]** ダイアログが表示されます。

    [Image: 分離除外ルールを定義するために必要なフィールドを示すスクリーンショット。]

    分離除外パラメーターを入力します。 赤いアスタリスクは、必要なパラメーターを示します。 パラメーターとその有効な値は次のとおりです。

    - **[ルール名**]: ルールの名前を指定します。
    - **ルールの説明**: ルールの目的について説明します。
    - **プロセス パス** (Windowsのみ): 実行可能ファイルのファイル パスは、エンドポイント上の場所です。 各ルールで使用する実行可能ファイルを 1 つ定義できます。

        例:

        - `C:\Windows\System\Notepad.exe`
        - `%WINDIR%\Notepad.exe`

        注:

        - 分離が適用されている場合は実行可能ファイルが存在する必要があります。それ以外の場合、除外規則は無視されます。
        - 除外は、指定されたプロセスによって作成された子プロセスには適用されません。
    - **サービス名** (Windowsのみ): Windowsサービスの短い名前は、トラフィックを送受信している (アプリケーションではなく) サービスを除外する場合に使用できます。 サービスの短い名前は、PowerShell から **Get-Service** コマンドを実行することで取得できます。 各ルールで使用するサービスを 1 つ定義できます。

        例: termservice
    - **パッケージ ファミリ名** (Windowsのみ): パッケージ ファミリ名 (PFN) は、Windows アプリ パッケージに割り当てられた一意の識別子です。 PFN 形式は、次の構造に従います: `<Name>_<PublisherId>`。

        パッケージ ファミリ名は、PowerShell から **Get-AppxPackage** コマンドを実行することで取得できます。 たとえば、新しい Microsoft Teams PFN を取得するには、 `Get-AppxPackage MSTeams`を実行し、 **PackageFamilyName** プロパティの値を探します。

        サポート対象:

        - Windows 11バージョン 22H2 以降 (バージョン 23H2 にはKB5050092が必要)
        - Windows 10バージョン 22H2 以降 (KB5050081が必要)
        - Windows Server 2025 以降
        - Windows Serverバージョン 23H2 以降
        - Azure Stack HCI OS バージョン 23H2 以降
    - **方向**: 接続の方向 (受信/送信)。 例:

        - **送信接続**: デバイスがリモート バックエンド サーバーへの HTTPS 接続など、接続を開始する場合は、送信規則のみを定義します。 例: デバイスは 1.1.1.1 (送信) に要求を送信します。 この場合、サーバーからの応答は接続の一部として自動的に受け入れられるので、受信規則は必要ありません。
        - **着信接続**: デバイスが着信接続を待ち受けている場合は、**受信ルール**を定義します。
    - **リモート IP**: デバイスがネットワークから分離されている間に通信が許可される IP (または IP)。

        サポートされている IP 形式:

        - オプションの CIDR 表記を使用した IPv4/IPv6
        - 有効な IP のコンマ区切りの一覧

        ルールごとに最大 20 個の IP アドレスを定義できます。

        有効な入力例:

        - 単一 IP アドレス: `1.1.1.1`
        - IPV6 アドレス: `2001:db8:85a3::8a2e:370:7334`
        - CIDR 表記 (IPv4 または IPv6) の IP アドレス: `1.1.1.1/24`。 この例では、IP アドレスの範囲を定義します。 この場合、1.1.1.0 から 1.1.1.255 までのすべての IP が含まれます。 /24 はサブネット マスクを表し、アドレスの最初の 24 ビットを固定し、残りの 8 ビットはアドレス範囲を定義します。
5. 変更を保存して適用します。

ポータルで定義するグローバル分離除外規則は、デバイスで選択的分離が有効になっているたびに適用されます。

#### 手順 2: 特定のデバイスに選択的分離を適用する

1. ポータルの [デバイス] ページに移動します。
2. [ **デバイスの分離]** を選択し、[ **選択的分離**] を選択します。
3. **[分離の除外を使用する] をオンにして、デバイスが分離されている間に特定の通信を許可**し、コメントを入力します。

    [Image: 除外ルールをデバイスに適用する方法を示すスクリーンショット。]
4. **確認**を選択します。

特定のデバイスに適用された除外は、アクション センターの履歴で確認できます。

[Image: アクション センター履歴の除外を示すスクリーンショット。]

##### API を使用して選択的分離を適用する

または、API を使用して選択的分離を適用することもできます。 これを行うには、 **IsolationType** パラメーターを *選択的*に設定します。 詳細については、「 [マシン API の分離](https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine)」を参照してください。

### 除外ロジック

分離の除外は、次のロジックに従って評価されます。

- 一致するすべてのルールが適用されます。
- 1 つのルール内で、条件では AND ロジックが使用されます (すべて一致する必要があります)。
- ルール内の未定義の条件は、"any" (つまり、そのパラメーターに対して無制限) として扱われます。

たとえば、次の規則が定義されている場合は、次のようになります。

```text
Rule 1:

   Process path = c:\example.exe
   Remote IP = 1.1.1.1
   Direction = Outbound

Rule 2:

   Process path = c:\example_2.exe
   Direction = Outbound

Rule 3:

   Remote IP = 18.18.18.18
   Direction = Inbound
```

- *example.exe* は、リモート IP 1.1.1.1 へのネットワーク接続のみを開始できます。
- *example\_2.exe* は、すべての IP アドレスへのネットワーク接続を開始できます。
- デバイスは、IP アドレス 18.18.18.18 から受信接続を受信できます。

### 考慮事項と制限事項

除外規則の変更は、新しい分離要求にのみ影響します。 既に分離されたデバイスは、適用時に定義された除外に残ります。 隔離されたデバイスに更新された除外規則を適用するには、それらのデバイスの隔離を解除してから、再度隔離します。

既に分離されているデバイスに対して既存の除外を変更しないようにすることで、アクティブな分離セッションの期間中、分離規則の一貫性が維持されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/network-protection"} -->
## ネットワーク保護を使用して、悪意のあるサイトや疑わしいサイトへの接続を防ぐ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection
- Summary: ユーザーが既知の悪意や疑わしいネットワークアドレスにアクセスするのを防ぐことでネットワークを守りましょう。

Microsoft Defender for Endpoint を試してみませんか? [無料試用版にサインアップ](https://go.microsoft.com/fwlink/p/?linkid=2225630&amp;clcid=0x409&amp;culture=en-us&amp;country=us)します。

### ネットワーク保護の概要

ネットワーク保護は、悪意のあるサイトや疑わしいサイトへの接続を防ぐことで、デバイスを保護するのに役立ちます。 危険なドメインの例としては、フィッシング詐欺、悪意のあるダウンロード、技術詐欺、またはその他の悪意のあるコンテンツをホストするドメインがあります。 ネットワーク保護により[、Microsoft Defender SmartScreen](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/) の範囲が拡張され、評判の悪いソースへの接続を試みるすべての送信 HTTP (S) トラフィックがブロックされます (ドメインまたはホスト名に基づきます)。

ネットワーク保護は [、Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview) の保護をオペレーティング システム レベルに拡張し、 [Web コンテンツ フィルター](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) 処理 (WCF) のコア コンポーネントです。 Microsoft Edge で見つかった Web 保護機能は、サポートされている他のブラウザーと非ブラウザー アプリケーションに提供されます。 また、ネットワーク保護は、 [エンドポイントの検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)で使用する場合に、侵害のインジケーター (IOC) の可視性とブロックも提供します。 たとえば、ネットワーク保護は [カスタム インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) と連携して、特定のドメインやホスト名をブロックします。

このビデオでは、ネットワーク保護によって、フィッシング詐欺、悪用、その他の悪意のあるコンテンツからデバイスの攻撃対象を減らす方法について説明します。

ヒント

ネットワーク保護を有効にするには、「ネットワーク保護 [を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- macOS
- Linux

#### ネットワーク保護の対象範囲

次の表は、ネットワーク保護の対象範囲をまとめたものです。

| 機能 | Microsoft Edge | Microsoft 以外のブラウザー | ブラウザー以外のプロセス(PowerShell など) |
| --- | --- | --- | --- |
| [ウェブ脅威保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection) | SmartScreen を有効にする必要があります | ネットワーク保護はブロック モードである必要があります | ネットワーク保護はブロック モードである必要があります |
| [カスタム インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview) | SmartScreen を有効にする必要があります | ネットワーク保護はブロック モードである必要があります | ネットワーク保護はブロック モードである必要があります |
| [Web コンテンツ のフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering) | SmartScreen を有効にする必要があります | ネットワーク保護はブロック モードである必要があります | サポート対象外 |

Microsoft Edge で SmartScreen が有効になっていることを確認するには、 [Edge Policy: SmartScreen Enabled](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#smartscreenenabled) を使用します。

注:

Windows では、ネットワーク保護は Microsoft Edge を監視しません。 Microsoft Edge およびインターネット エクスプローラー以外のプロセスの場合、Web 保護シナリオでは、検査と適用のためにネットワーク保護を利用します。 Mac とLinuxでは、Microsoft Edge ブラウザーは Web Threat Protection のみを統合します。 Edge やその他のブラウザーでカスタム インジケーターと Web コンテンツ フィルター処理をサポートするには、ネットワーク保護をブロック モードで有効にする必要があります。

#### 既知の問題 & 制限事項

- IP アドレスは、3 つのプロトコルすべて (TCP、HTTP、HTTPS (TLS) でサポートされています)
- カスタム インジケーターでサポートされている IP アドレスは 1 つだけ (CIDR ブロックまたは IP 範囲なし)
- HTTP URL (完全な URL パスを含む) は、任意のブラウザーまたはプロセスでブロックできます
- HTTPS 完全修飾ドメイン名 (FQDN) は、Microsoft 以外のブラウザーでブロックできます (完全な URL パスを指定するインジケーターは Microsoft Edge でのみブロックできます)
- Microsoft 以外のブラウザーで FQDN をブロックするには、これらのブラウザーで QUIC と暗号化されたクライアント Hello を無効にする必要があります
- HTTP2 接続の結合を介して読み込まれた FQDN は、Microsoft Edge でのみブロックできます
- Network Protection では、(80 および 443 だけでなく) すべてのポートでの接続がブロックされます。

インジケーター/ポリシーが追加され、一致する URL/IP がブロックされてから最大 2 時間の待機時間 (通常は短い) が発生する可能性があります。

### ネットワーク保護の要件

ネットワーク保護には、次のいずれかのオペレーティング システムを実行しているデバイスが必要です。

- Windows 10または 11 (Pro または Enterprise) ([サポートされている Windows バージョンを](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements#windows-versions-supported-by-defender-for-endpoint)参照)
- Windows Server 2012 R2、Windows Server 2016、またはバージョン 1803 以降Windows Server ([「サポートされている Windows バージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements#windows-versions-supported-by-defender-for-endpoint)」を参照)
- macOS バージョン 12 (モントレー) 以降 ([Mac でのMicrosoft Defender for Endpointを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)参照)
- サポートされているLinuxバージョン ([LinuxのMicrosoft Defender for Endpointを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)参照)

ネットワーク保護では、リアルタイム保護が有効になっているMicrosoft Defenderウイルス対策も必要です。

| Windows バージョン | Microsoft Defender ウイルス対策 |
| --- | --- |
| Windows 10 バージョン 1709 以降、Windows 11、Windows Server 1803 以降 | [Microsoft Defenderウイルス対策リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)、[動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor)、[クラウド配信保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)が有効になっていることを確認します (アクティブ) |
| [最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用する Windows Server 2012 R2 および Windows Server 2016 | プラットフォーム更新プログラムのバージョン `4.18.2001.x.x` 以降 |

### ネットワーク保護が重要な理由

ネットワーク保護は、Microsoft Defender for Endpointのソリューションの[攻撃面削減](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)グループの一部です。 ネットワーク保護を使用すると、ネットワークレイヤーはドメインと IP アドレスへの接続をブロックできます。 既定では、ネットワーク保護は SmartScreen フィードを使用して既知の悪意のあるドメインからコンピューターを保護します。これにより、Microsoft Edge ブラウザーの SmartScreen のような方法で悪意のある URL がブロックされます。 ネットワーク保護機能は、次の機能に拡張できます。

- 独自の脅威インテリジェンス (インジケーター) から IP/URL アドレスをブロック[する](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)
- 承認されていないサービスを[Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)からブロックする
- カテゴリに基づいて Web サイトへのブラウザー アクセスをブロックする ([Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering))

ヒント

Windows Server、Linux、macOS、Mobile Threat Defense (MTD) のネットワーク保護の詳細については、「[高度なハンティングを使用して脅威を事前に検出する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。

#### コマンド攻撃と制御攻撃をブロックする

コマンドと制御 (C2) サーバーは、以前にマルウェアによって侵害されたシステムにコマンドを送信するために使用されます。

C2 サーバーを使用して、次のコマンドを開始できます。

- データを盗む
- ボットネットで侵害されたコンピューターを制御する
- 正当なアプリケーションを中断する
- ランサムウェアなどのマルウェアを拡散する

Defender for Endpoint のネットワーク保護コンポーネントは、機械学習やインテリジェントな侵害インジケーター (IoC) 識別などの手法を使用して、人間が操作するランサムウェア攻撃で使用される C2 サーバーへの接続を識別およびブロックします。

##### ネットワーク保護: C2 の検出と修復

ランサムウェアは、人間主導の適応型の高度な脅威へと進化し、organizationの資産全体や身代金のデータを保持するなどの大規模な結果に焦点を当てています。

コマンドおよび制御サーバー (C2) のサポートは、このランサムウェアの進化の重要な部分であり、これらの攻撃がターゲット環境に適応できるようにします。 コマンド アンド コントロール インフラストラクチャへのリンクを解除すると、次のステージへの攻撃の進行が停止します。 C2 の検出と修復の詳細については、「 [Tech Community ブログ: ネットワーク レイヤーでのコマンド攻撃と制御攻撃の検出と修復」を](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/detecting-and-remediating-command-and-control-attacks-at-the/ba-p/3650607)参照してください。

##### ネットワーク保護: 新しいトースト通知

| 新しいマッピング | 応答カテゴリ | 参照元 |
| --- | --- | --- |
| `phishing` | `Phishing` | `SmartScreen` |
| `malicious` | `Malicious` | `SmartScreen` |
| `command and control` | `C2` | `SmartScreen` |
| `command and control` | `COCO` | `SmartScreen` |
| `malicious` | `Untrusted` | `SmartScreen` |
| `by your IT admin` | `CustomBlockList` |  |
| `by your IT admin` | `CustomPolicy` |  |

注:

`customAllowList` はエンドポイントで通知を生成しません。

#### ネットワーク保護の決定に関する新しい通知

エンド ユーザーがネットワーク保護が有効になっている環境の Web サイトにアクセスしようとすると、次の表に示すように、3 つのシナリオが可能になります。

| シナリオ | 何が起こるか |
| --- | --- |
| URL には既知の評判があります | ユーザーは障害物なしでアクセスが許可され、エンドポイントにトースト通知は表示されません。 実際には、ドメインまたは URL が *[許可]* に設定されます。 |
| URL に不明または不確実な評判がある | ユーザーのアクセスはブロックされますが、ブロックを回避 (ブロック解除) する機能があります。 実際には、ドメインまたは URL が *[監査]* に設定されます。 |
| この URL は既知の不正な URL として認識されています | ユーザーはアクセスできなくなります。 実際には、ドメインまたは URL は *[ブロック*] に設定されます。 |

##### 警告エクスペリエンス

ユーザーが Web サイトにアクセスする。 URL に不明または不確実な評判がある場合は、トースト通知によってユーザーに次のオプションが表示されます。

- **Ok**: トースト通知が解除 (削除) され、サイトへのアクセス試行が終了します。
- **ブロック解除**: ユーザーは 24 時間サイトにアクセスできます。その時点でブロックが再び有効になります。 ユーザーは、管理者がサイトを禁止 (ブロック) するまで、 **ブロック解除** を使用してサイトにアクセスし続けることができるため、[ **ブロック解除**] オプションを削除できます。
- **フィードバック**: トースト通知により、チケットを送信するためのリンクがユーザーに表示されます。このリンクを使用すると、ユーザーはサイトへのアクセスを正当化するために管理者にフィードバックを送信できます。

[Image: ネットワーク保護フィッシング コンテンツ警告通知を表示します。]

注:

- `warn` エクスペリエンスと `block` エクスペリエンスの両方について、この記事に示す画像では、プレースホルダー テキストの例として "ブロックされた url" を使用します。 機能している環境では、実際の URL またはドメインが一覧表示されます。
- このトースト通知を受け取るには、対応するレジストリ キーを設定して、**ウイルスと脅威の防止の通知** で **ファイルまたはアクティビティがブロックされる** オプションが有効になっていることを確認してください。

    `HKEY_LOCAL_MACHINE\Software\Microsoft\Windows Defender Security Center\Virus and threat protection\FilesBlockedNotificationDisabled = 0`

    詳細については、「[アプリ設定のWindows セキュリティ](https://support.microsoft.com/Windows/Security/Windows-Security/windows-security-app-settings#bkmk_notifications)」を参照してください。

##### CSP を使用して有効にする `Convert warn verdict to block`

既定では、悪意のあるサイトに対する SmartScreen の判定により、ユーザーがオーバーライドできる警告が発生します。 警告をブロックに変換するようにポリシーを設定すると、このようなオーバーライドを回避できます。

エッジ以外のブラウザーについては、「 [Defender CSP: 構成/EnableConvertWarnToBlock](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationenableconvertwarntoblock)」を参照してください。

Edge ブラウザーについては、「 [Edge Policy: Prevent SmartScreen Prompt Override](https://learn.microsoft.com/ja-jp/deployedge/microsoft-edge-policies#preventsmartscreenpromptoverride)」を参照してください。

##### グループ ポリシーを使用して [警告判定をブロックに変換] を有効にする

この設定を有効にすると、ネットワーク保護によって、警告が表示されるのではなく、ネットワーク トラフィックがブロックされます。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**ネットワーク検査システム**に移動します。
5. **ネットワーク検査システムの**詳細パネルで、「**警告判定をブロック設定に変換**」を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路へ移動してください:**コンピュータ設定**&gt;**管理テンプレート**&gt;**Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**ネットワーク検査システム**。

##### エクスペリエンスをブロックする

URL の評判が悪い Web サイトにユーザーがアクセスすると、トースト通知によってユーザーに次のオプションが表示されます。

- **Ok**: トースト通知が解除 (削除) され、サイトへのアクセス試行が終了します。
- **フィードバック**: トースト通知により、チケットを送信するためのリンクがユーザーに表示されます。このリンクを使用すると、ユーザーはサイトへのアクセスを正当化するために管理者にフィードバックを送信できます。

[Image: ネットワーク保護の既知のフィッシング コンテンツブロック通知を表示します。]

セキュリティ運用チームは、organizationの詳細と連絡先情報を使用して、ブロックされた接続に対して表示される[通知をカスタマイズ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#notifications-and-alerts-for-asr-rules)できます。

### SmartScreen のブロック解除

Defender for Endpoint のインジケーターを使用すると、管理者はエンド ユーザーが一部の URL と IP に対して生成された警告をバイパスできます。 URL がブロックされる理由に応じて、SmartScreen ブロックが検出されると、ユーザーは最大 24 時間サイトのブロックを解除できます。 このような場合は、Windows セキュリティトースト通知が表示され、ユーザーが **[ブロック解除**] を選択できるようになります。 このような場合、URL または IP は指定された期間ブロック解除されます。

[Image: ネットワーク保護のWindows セキュリティ通知。]

Microsoft Defender for Endpoint管理者は、IP、URL、ドメインの許可インジケーターを使用して、[Microsoft Defender ポータル](https://security.microsoft.com)内の任意の URL のブロックを解除できます。

[Image: ネットワーク保護 SmartScreen による URL と IP アドレスの構成。]

[「IP と URL/ドメインのインジケーターを作成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)参照してください。

### ネットワーク保護の使用

ネットワーク保護はデバイスごとに有効になります。これは通常、管理インフラストラクチャを使用して行われます。 サポートされている方法については、「 [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

注:

Microsoft Defenderネットワーク保護を有効にするには、ウイルス対策がアクティブ モードである必要があります。

`audit` モードまたは`block` モードでネットワーク保護を有効にすることができます。 IP アドレスまたは URL を実際にブロックする前にネットワーク保護を有効にすることの影響を評価する場合は、 [監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview#audit-mode)でネットワーク保護を有効にすることができます。 エンド ユーザーがネットワーク保護によってブロックされるアドレスまたはサイトに接続するたびに、監査モードのログが記録されます。 カスタム インジケーターまたは Web コンテンツ フィルタリング カテゴリのブロックを適用するには、ネットワーク保護を `block` モードにする必要があります。

Linuxと macOS のネットワーク保護の詳細については、次の記事を参照してください。

- [Linux のネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux)
- [macOS のネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos)

### 高度なハンティング

高度なハンティングを使用して監査イベントを特定する場合は、コンソールから最大 30 日間の履歴を使用できます。 [詳細なハンティングに関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)参照してください。

監査イベントは、Defender for Endpoint ポータル (https://security.microsoft.com) の **高度な追求** で確認できます。

監査イベントは、ActionType が `ExploitGuardNetworkProtectionAudited` の DeviceEvents にあります。 ブロックは、 `ExploitGuardNetworkProtectionBlocked` の ActionType で表示されます。

Microsoft 以外のブラウザーの Network Protection イベントを表示するためのクエリの例を次に示します。

```kusto
DeviceEvents
|where ActionType in ('ExploitGuardNetworkProtectionAudited','ExploitGuardNetworkProtectionBlocked')
```

[Image: イベントの監査と識別のための高度なハンティング。]

ヒント

これらのエントリの **AdditionalFields** 列には、 **IsAudit**、 **ResponseCategory**、 **DisplayName** などのフィールドなど、アクションに関する詳細情報を提供するデータがあります。

別の例を次に示します。

```kusto
DeviceEvents
|where ActionType contains "ExploitGuardNetworkProtection"
|extend ParsedFields=parse_json(AdditionalFields)
|project DeviceName, ActionType, Timestamp, RemoteUrl, InitiatingProcessFileName, IsAudit=tostring(ParsedFields.IsAudit), ResponseCategory=tostring(ParsedFields.ResponseCategory), DisplayName=tostring(ParsedFields.DisplayName)
|sort by Timestamp desc
```

応答カテゴリは、次の例のように、イベントの原因を示します。

| 応答カテゴリ | イベントを担当する機能 |
| --- | --- |
| `CustomPolicy` | WCF |
| `CustomBlockList` | カスタム インジケーター |
| `CasbPolicy` | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| `Malicious` | Web 脅威 |
| `Phishing` | Web 脅威 |

詳細については、「 [エンドポイント ブロックのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview#troubleshoot-endpoint-blocks)」を参照してください。

Microsoft Edge ブラウザーを使用している場合は、Microsoft Defender SmartScreen イベントには次のクエリを使用します。

```kusto
DeviceEvents
| where ActionType == "SmartScreenUrlWarning"
| extend ParsedFields=parse_json(AdditionalFields)
| project DeviceName, ActionType, Timestamp, RemoteUrl, InitiatingProcessFileName 
```

結果として得られる URL と IP の一覧を使用して、ネットワーク保護がデバイスのブロック モードに設定されている場合にブロックされる内容を決定できます。 URL と IP をブロックする機能も確認できます。 一覧を確認して、環境に必要な URL または IP を特定します。 その後、それらの URL または IP アドレスの許可インジケーターを作成できます。 許可インジケーターは、任意のブロックよりも優先されます。 [「ネットワーク保護ブロックの優先順位」を](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview#order-of-precedence)参照してください。

サイトのブロックを解除するための許可インジケーターを作成した後、次のように元のブロックの解決を試みることがあります。

- **SmartScreen**: 必要に応じて、誤検知を報告します
- **インジケーター**: 既存のインジケーターを変更する
- **MCA**: 承認されていないアプリを確認する
- **WCF**: 要求の再分類

SmartScreen データで誤検知を報告する方法については、「 [誤検知を報告する](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview#report-false-positives)」を参照してください。

独自の Power BI レポートを作成する方法の詳細については、「Power BI を [使用してカスタム レポートを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/api/api-power-bi)する」を参照してください。

### ネットワーク保護の構成

ネットワーク保護を有効にする方法の詳細については、「ネットワーク保護を **[有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)**」を参照してください。 グループ ポリシー、PowerShell、または MDM CSP を使用して、ネットワーク内のネットワーク保護を有効および管理します。

ネットワーク保護を有効にした後、エンドポイント デバイスと Web サービス間の接続を許可するようにネットワークまたはファイアウォールを構成する必要がある場合があります。

- `.smartscreen.microsoft.com`
- `.smartscreen-prod.microsoft.com`

### 必要なブラウザー構成

Microsoft Edge 以外のプロセスでは、ネットワーク保護は、TCP/IP ハンドシェイクの後に発生する TLS ハンドシェイクの内容を調べることによって、各 HTTPS 接続の完全修飾ドメイン名を決定します。 これには、HTTPS 接続で TCP/IP (UDP/QUIC ではなく) を使用し、ClientHello メッセージが暗号化されていないことが必要です。 Google Chrome で QUIC と Encrypted Client Hello を無効にするには、「 [QuicAllowed](https://chromeenterprise.google/policies/#QuicAllowed) と [EncryptedClientHelloEnabled](https://chromeenterprise.google/policies/#EncryptedClientHelloEnabled)」を参照してください。 Mozilla Firefox については、「 [EncryptedClientHello](https://mozilla.github.io/policy-templates/#disableencryptedclienthello) と [network.http.http3.enable](https://support.mozilla.org/ml/questions/1408003#answer-1571474) を無効にする」を参照してください。

### ネットワーク保護イベントの表示

ネットワーク保護は、[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) と組み合わせることで最も効果を発揮します。これにより、[アラート調査シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts)の一環として詳細なレポートが提供されます。

### Microsoft Defender ポータルでネットワーク保護イベントを確認する

Defender for Endpoint では、 [アラート調査シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts)の一部として、イベントとブロックに関する詳細なレポートが提供されます。 これらの詳細は、Microsoft Defender ポータル (https://security.microsoft.com) の [アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/review-alerts) で、または [高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) を使用して表示できます。 [監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview#audit-mode)を使用している場合は、高度なハンティングを使用して、ネットワーク保護設定が有効になっている場合の環境への影響を確認できます。

### Windows イベント ビューアーのネットワーク保護イベントを確認する

Windows イベント ログを確認して、ネットワーク保護が悪意のある IP またはドメインへのアクセスをブロック (または監査) したときに作成されるイベントを確認できます。

1. [XML クエリを作成します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events#copy-the-xml-directly)。
2. [**OK**] を選択します。

    この手順では、ネットワーク保護に関連する次のイベントのみを表示するようにフィルター処理するカスタム ビューを作成します。

    | イベント ID | 説明 |
    | --- | --- |
    | `5007` | 設定が変更されたときのイベント |
    | `1125` | 監査モードでネットワーク保護が作動した際のイベント |
    | `1126` | ブロック モードでネットワーク保護が作動したときのイベント |

### ネットワーク保護と TCP スリーウェイハンドシェイク

ネットワーク保護では、 [TCP/IP 経由の 3 方向ハンドシェイク](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/three-way-handshake-via-tcpip)が完了した後に、サイトへのアクセスを許可するかブロックするかを決定します。 そのため、ネットワーク保護によってサイトがブロックされると、サイトがブロックされていても、Microsoft Defender ポータルの`ConnectionSuccess`の下にアクションの種類の[`DeviceNetworkEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkevents-table)が表示されることがあります。 `DeviceNetworkEvents` は TCP 層から報告され、ネットワーク保護からは報告されません。 TCP/IP ハンドシェイクと TLS ハンドシェイクが完了すると、サイトへのアクセスはネットワーク保護によって許可またはブロックされます。

その動作の例を次に示します。

1. ユーザーが Web サイトにアクセスしようとするとします。 サイトは危険なドメインでホストされ、ネットワーク保護によってブロックする必要があります。
2. TCP/IP 経由の 3 方向ハンドシェイクが開始されます。 完了する前に、 `DeviceNetworkEvents` アクションがログに記録され、その `ActionType` が `ConnectionSuccess`として一覧表示されます。 ただし、3 方向ハンドシェイク プロセスが完了するとすぐに、ネットワーク保護によってサイトへのアクセスがブロックされます。 このすべてがすぐに発生します。
3. Microsoft Defender ポータルでは、アラートが[アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)に一覧表示されます。 そのアラートの詳細には、 `DeviceNetworkEvents` と [`AlertEvidence`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertevidence-table)の両方が含まれます。 ActionType が`DeviceNetworkEvents`の`ConnectionSuccess`項目がある場合でも、サイトがブロックされていることがわかります。

### マルチセッションを実行している Windows 仮想デスクトップWindows 10 Enterprise関する考慮事項

Windows 10 Enterpriseのマルチユーザーの性質上、次の点に注意してください。

- ネットワーク保護はデバイス全体の機能であり、特定のユーザー セッションを対象にすることはできません。
- ユーザー グループを区別する必要がある場合は、個別の Windows Virtual Desktop ホスト プールと割り当てを作成することを検討してください。
- ロールアウトする前に、監査モードでネットワーク保護をテストし、その動作を評価します。
- 多数のユーザーまたは多数のマルチユーザー セッションがある場合は、デプロイのサイズを変更することを検討してください。

#### ネットワーク保護の代替オプション

[モダン統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用する Windows Server 2012 R2 および Windows Server 2016、Windows Server version 1803 以降、ならびに Azure 上の Windows Virtual Desktop で使用される Windows 10 Enterprise Multi-Session 1909 以降では、次の方法でネットワーク保護を有効にできます。

1. [\[ネットワーク保護を有効にする\] を](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)使用し、指示に従ってポリシーを適用します。
2. 次の PowerShell コマンドを実行します。

    ```powershell
    Set-MpPreference -EnableNetworkProtection Enabled
    
    Set-MpPreference -AllowNetworkProtectionOnWinServer 1
    
    Set-MpPreference -AllowNetworkProtectionDownLevel 1
    
    Set-MpPreference -AllowDatagramProcessingOnWinServer 1
    ```

    注:

    インフラストラクチャ、トラフィックの量、その他の条件によっては、 `Set-MpPreference -AllowDatagramProcessingOnWinServer 1` がネットワーク パフォーマンスに影響を与える可能性があります。

#### Windows サーバーのネットワーク保護

次の情報は、Windows サーバーに固有です。

##### ネットワーク保護が有効になっていることを確認する

レジストリ エディターを使用して、ローカル デバイスでネットワーク保護が有効になっているかどうかを確認します。

1. タスク バーの **[スタート** ] ボタンを選択し、「 `regedit` 」と入力してレジストリ エディターを開きます。
2. サイド メニューから **[HKEY\_LOCAL\_MACHINE** ] を選択します。
3. 入れ子になったメニューから **SOFTWARE**&gt;**Policies**&gt;**Microsoft**&gt;**Windows Defender**&gt;**Windows Defender Exploit Guard**&gt;**Network Protection** に移動します。

    キーが存在しない場合は、[ **SOFTWARE**&gt;**Microsoft**&gt;**Windows Defender**&gt;**Windows Defender Exploit Guard**&gt;**Network Protection**] に移動します。
4. **[EnableNetworkProtection] を**選択して、デバイスのネットワーク保護の現在の状態を確認します。

    - `0` = オフ
    - `1` = オン (有効)
    - `2` = 監査モード

詳細については、「 [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

##### ネットワーク保護レジストリ キー

[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用する Windows Server 2012 R2 および Windows Server 2016、Windows Server バージョン 1803 以降、ならびに Windows 10 Enterprise Multi-Session 1909 以降 (Azure 上の Windows Virtual Desktop で使用) では、次のように他のレジストリ キーを有効にします。

1. **[HKEY\_LOCAL\_MACHINE**&gt;**SOFTWARE**&gt;**Microsoft**&gt;**Windows Defender**&gt;**Windows Defender Exploit Guard**&gt;**Network Protection**] に移動します。
2. 次のキーを構成します。

    - `AllowNetworkProtectionOnWinServer` (DWORD) を `1` (16進数) に設定
    - `EnableNetworkProtection` (DWORD) を `1` (16進数) に設定
    - (Windows Server 2012 R2 および Windows Server 2016 のみ) `AllowNetworkProtectionDownLevel` (DWORD) を `1` (16 進) に設定します

    注:

    お使いのインフラストラクチャ、トラフィック量、その他の条件によっては、**HKEY\_LOCAL\_MACHINE**&gt;**SOFTWARE**&gt;**Policies**&gt;**Microsoft**&gt;**Windows Defender**&gt;**NIS**&gt;**Consumers**&gt;**IPS**AllowDatagramProcessingOnWinServer (dword) 1 (16 進数) がネットワーク パフォーマンスに影響を及ぼす可能性があります。

    詳細については、「 [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

##### Windows サーバーと Windows マルチセッション構成には PowerShell が必要です

Windows サーバーと Windows マルチセッションの場合、PowerShell コマンドレットを使用して有効にする必要があるその他の項目があります。 [モダン統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用する Windows Server 2012 R2 および Windows Server 2016、Windows Server バージョン 1803 以降、ならびに Azure 上の Windows Virtual Desktop で使用される Windows 10 Enterprise Multi-Session 1909 以降では、次の PowerShell コマンドを実行してください。

```powershell
Set-MpPreference -EnableNetworkProtection Enabled

Set-MpPreference -AllowNetworkProtectionOnWinServer 1

Set-MpPreference -AllowNetworkProtectionDownLevel 1

Set-MpPreference -AllowDatagramProcessingOnWinServer 1
```

注:

インフラストラクチャ、トラフィックの量、その他の条件によっては、 `Set-MpPreference -AllowDatagramProcessingOnWinServer 1` がネットワーク パフォーマンスに影響する可能性があります。

### ネットワーク保護のトラブルシューティング

ネットワーク保護が実行される環境により、この機能でオペレーティング システム プロキシ設定を検出できない場合があります。 場合によっては、ネットワーク保護クライアントがクラウド サービスに到達できない場合があります。 接続の問題を解決するには、[Microsoft Defenderウイルス対策用の静的プロキシを構成します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet#configure-a-static-proxy-for-microsoft-defender-antivirus)。

注:

暗号化されたクライアント Hello と QUIC プロトコルは、ネットワーク保護機能ではサポートされていません。 上記の **「必須** のブラウザー構成」で説明されているように、これらのプロトコルがブラウザーで無効になっていることを確認します。

すべてのクライアントで QUIC を無効にするには、Windows ファイアウォール経由で QUIC トラフィックをブロックできます。

#### Windows ファイアウォールで QUIC を無効にする

このメソッドは、ブラウザーやクライアント アプリ (Microsoft Office など) を含むすべてのアプリケーションに影響します。 PowerShell で、 `New-NetFirewallRule` コマンドレットを実行して、ポート 443 へのすべての送信トラフィック UDP トラフィックをブロックすることで QUIC を無効にする新しいファイアウォール規則を追加します。

```powershell
Copy
$ruleParams = @{
    DisplayName = "Block QUIC"
    Direction = "Outbound"
    Action = "Block"
    RemoteAddress = "0.0.0.0/0"
    Protocol = "UDP"
    RemotePort = 443
}
New-NetFirewallRule @ruleParams
```

### ネットワーク保護のパフォーマンスの最適化

ネットワーク保護には、 `block` モードで有効期間の長い接続を非同期的に検査できるパフォーマンスの最適化が含まれています。これにより、パフォーマンスが向上する可能性があります。 この最適化は、アプリの互換性の問題にも役立ちます。 この機能は既定でオンになっています。

#### CSP を使用して AllowSwitchToAsyncInspection を有効にする

[Defender CSP: 構成/AllowSwitchToAsyncInspection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp#configurationallowswitchtoasyncinspection)

#### グループ ポリシーを使用して非同期検査を有効にする

この手順により、ネットワーク保護を使用して、リアルタイム検査から非同期検査に切り替えることで、パフォーマンスを向上させることができます。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**ネットワーク検査システム**に移動します。
5. **ネットワーク検査システムの**詳細パネルで「**非同期検査をオンに**する」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路へ移動してください:**コンピュータ設定**&gt;**管理テンプレート**&gt;**Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**ネットワーク検査システム**。

1. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

#### Microsoft Defenderウイルス対策 PowerShell を使用して非同期検査を有効にする

この機能を有効にするには、次の PowerShell コマンドを使用します。

```powershell
Set-MpPreference -AllowSwitchToAsyncInspection $true
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/network-protection-linux"} -->
## ネットワーク保護を使用して、不適切なサイトへのLinux接続を防ぐ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux
- Summary: Linuxユーザーが既知の悪意のある疑わしいネットワーク アドレスにアクセスできないようにしてネットワークを保護する

### 概要

Linux 上のネットワーク保護は Microsoft Defender for Endpoint on Linux 保護スタックの一部であり、デフォルトでオンで、構成は不要です。 eBPFを使用して、出力ネットワーク接続やDNSクエリ、それぞれを開始したプロセスも収集し、リソースへの影響を最小限に抑えます。 Microsoft の検出は、このアクティビティを利用して、コマンド&コントロール(C2)通信、DNS トンネリング、データ流出などの不審な行動に対するアラートやインシデントを発生させます。 セキュリティチームは、高度なハンティングにおいて、その基礎となる活動を直接調査することもできます。

Defender の新しいネットワーク保護スタックは、不審なネットワーク通信を可視化し、EDR、ウイルス対策、行動監視機能により、リバースシェルやコマンド&コントロールなどのポストエクスプロイテーション技術を含む高度な脅威を検出・防止できます

注:

Linux 向けのレガシー ネットワーク保護機能（プレビュー）は、Defender for Endpoint on Linux バージョン 101.27012.\* 以降ではサポートされません。 ディープ パケット インスペクションに依存しているため、サーバーにパフォーマンス上のオーバーヘッドを生じさせる可能性があり、この記事で説明する新しいネットワーク保護スタックによって段階的に置き換えられています。 詳細については、「レガシー ネットワーク保護機能の非推奨」を参照してください。

### サポートされている機能

Linux 上の新しいネットワーク保護スタックは、以下の機能を最初から提供します。

| 能力 | Description | Status |
| --- | --- | --- |
| **不審な送信接続を検出する** | 不審なアウトバウンド接続に関するアラートやインシデントを受け取り、どのプロセスがどの外部ドメインや IP アドレスと通信しているかを確認できるため、C2 アクティビティやツールの転送の可能性を迅速に調査できます。 | 一般提供 **(バージョン 101.26072.0004 以降で利用可能)** |
| **悪意のある IP アドレスやドメインとの過去の通信を調査する** | 高度なハンティングで履歴データを使用して、脅威インテリジェンスがアクティビティの発生後に到着した場合でも、悪意のあるドメインまたは IP アドレスとの通信をさかのぼって調査できます。 | 一般提供 **(バージョン 101.26072.0004 以降で利用可能)** |
| **不審なDNSアクティビティを検出する** | DNS ベースの C2、DNS トンネリング、データ流出の可能性などの不審な DNS アクティビティに関するアラートやインシデントを確認し、各 DNS クエリを実行したプロセスを把握できるため、迅速に調査できます。 | パブリックプレビュー **(バージョン101.26072.0004以降でInsiders-slow/Insiders-fastチャネルで利用可能)** |

### 前提条件

新しいネットワーク保護機能を使用するには、Defender for Endpoint バージョン **101.26072.0004** 以降をインストールしてください。 一般利用可能な機能はすべてのリリースチャネルでサポートされています。 疑わしい DNS 活動の検出はパブリックプレビュー中であり、Insiders-slow/Insiders-fast リリースチャネルのデバイスが必要です。

### Microsoft Defender ポータルでのネットワーク アクティビティを調査する

Microsoft の検出は、Linux デバイスからのネットワークおよび DNS 活動を利用して不審な行動を特定し、Defender ポータル上でアラートやインシデントを発生させます。 アクティビティを直接調査するには、既定で最大 30 日分の生データをサポートする高度なハンティングを使用します:

- ネットワーク接続は DeviceNetworkEvents テーブルに表示され、リモート ドメイン (RemoteUrl)、IP アドレス、ポート、実行元プロセスが表示されます。
- DNS レスポンス(プレビュー)は DeviceEvents テーブルにあり、ここで ActionType は DnsQueryResponse です。 DnsQueryString、ResponseCode、ClientProcessName、ClientProcessId などのクエリの詳細は、AdditionalFields 列にあります。

#### サンプル シナリオ

脅威インテリジェンスレポートでは、Linuxサーバーを標的とするキャンペーンでC2インフラとして使用されたドメインとIPアドレスが特定されています。 以下のクエリを使用して、サーバーのいずれかがこのインフラストラクチャと通信したか、どのプロセスが関与したか、どのプロセスがドメインを検索したかを判断します。 例の値を調査したいインジケーターに置き換えます。

##### 既知の悪意あるドメインやIPアドレスと通信したデバイスやプロセスを見つける

このクエリは、ドメインまたはIPアドレスに接続したLinuxデバイスおよびプロセスを、いつ接続したかとともに返します。

```kusto
let IocDomains = dynamic(["malicious-domain.example"]);
let IocIPs = dynamic(["203.0.113.10"]);
let LinuxDevices = DeviceInfo
    | where Timestamp > ago(30d)
    | where OSPlatform == "Linux"
    | distinct DeviceId;
DeviceNetworkEvents
| where Timestamp > ago(30d)
| where DeviceId in (LinuxDevices)
| where RemoteIP in (IocIPs) or RemoteUrl has_any (IocDomains)
| summarize FirstSeen = min(Timestamp), LastSeen = max(Timestamp),
    Connections = count()
    by DeviceName, InitiatingProcessFileName, InitiatingProcessCommandLine,
    RemoteUrl, RemoteIP, RemotePort
| order by LastSeen desc
```

##### プロセスコンテキストでDNSクエリを表示

このクエリは、ドメインおよびそのサブドメインに対する DNS クエリと、それぞれのクエリを送信したプロセスを返します。 ドメイン内の多数のユニークなサブドメインをクエリするプロセスは、C2やデータ外出にDNSを使用している場合があります。 すべての DNS クエリを表示するには、DnsQueryString フィルターを削除してください。

```kusto
let IocDomains = dynamic(["malicious-domain.example"]);
let LinuxDevices = DeviceInfo
    | where Timestamp > ago(30d)
    | where OSPlatform == "Linux"
    | distinct DeviceId;
DeviceEvents
| where Timestamp > ago(30d)
| where DeviceId in (LinuxDevices)
| where ActionType == "DnsQueryResponse"
| extend Dns = parse_json(AdditionalFields)
| extend DnsQueryString = tostring(Dns.DnsQueryString)
| where DnsQueryString has_any (IocDomains)
| project Timestamp, DeviceName, DnsQueryString,
    QueryTypeId = toint(Dns.QueryTypeId),
    ResponseCode = tostring(Dns.ResponseCode),
    ClientProcessName = tostring(Dns.ClientProcessName),
    ClientProcessId = tolong(Dns.ClientProcessId)
| order by Timestamp desc
```

### レガシーネットワーク保護機能の廃止

Linux向けのレガシーネットワーク保護機能(プレビュー)はディープパケットインスペクションに依存しており、これがサーバーのパフォーマンス負荷を増やすことがあります。 本記事で説明するネットワーク保護スタックは、段階的にこれに取って代わりつつあります。 新しいスタックは軽量で、標準化からネットワークの可視性を提供し、パフォーマンスへの影響も最小限で、設定も不要です。

重要

Linux 版 Defender for Endpoint バージョン 101.27012.\* 以降では、レガシー ネットワーク保護はサポートされません。

#### レガシーネットワーク保護を使用する場合の意味

受ける影響は、レガシー ネットワーク保護がどのように有効化されたかによって異なります:

- **Microsoft Defender ポータルのポリシーにより有効化され、バック** **エンドから Microsoft** によって有効化されました。Microsoft は **2027 年 1 月 31 日**までにこれらのデバイスに対するレガシーネットワーク保護を無効化します。 Linuxデバイスではこの設定が適用されないため、影響はありません。 ポータルの設定を「 **未設定**」に変更する必要があります。
- **マネージド構成(JSON)で有効化:** バージョン 101.27012.\* 以降、レガシーネットワーク保護はサポートされません。 このバージョンにアップグレードする前に、管理対象構成からネットワーク保護設定を削除してください。
- **Microsoft Defender ポータルのポリシーで有効化(バックエンドから Microsoft から有効化されていない場合):**Linux デバイスではこの設定が適用されないため、現時点では効果がありません。 設定を **「未構成」** に変更します。

注:

新しいネットワーク保護機能はレガシー設定に依存しないため、それを解除しても新しいネットワーク保護機能には影響しません。 Microsoft Defender ポータルおよび管理された構成の両方から、レガシーネットワーク保護設定を削除することをお勧めします。

### よく寄せられる質問

**Q**. 新しい機能を使用するにはネットワーク保護設定を構成する必要がありますか?**A**. No. これらの機能は標準で利用可能であり、ネットワーク保護設定に依存しません。 レガシー設定を解除しても、それらには影響しません。

**Q**. Linuxの新しいネットワーク保護は接続をブロックできますか**A**. 現時点ではまだできません。 Linux上のネットワーク保護は可視性と検出を提供します。 カスタムIPアドレスやドメインインジケーターのブロックなど、顧客が制御するブロック機能は今後のリリースで予定されています。 その間も、Defender for Endpoint EDR、アンチウイルス、および行動監視は、リバースシェルやC2活動などの脅威を引き続き検出・防止しています。

### トラブルシューティング

高度なハンティングでネットワークイベントや DNS イベントが表示されない場合は、トラブルシューティングのために次の手順を実行してください。

1. デバイスが前提条件を満たしていることを確認してください。 以下のコマンドを実行し、バージョンが 101.26072.0004 以降であること、そして healthy が true であることを確認してください。 不審な DNS アクティビティを検出するには、デバイスが Insiders-Slow チャネルに設定されている必要があります。

    ```
    mdatp health --field app_version
    mdatp health --field release_ring
    mdatp health --field healthy
    ```
2. DNS クエリの場合、ActionType が DnsQueryResponse の DeviceEvents テーブルを使用していることを確認してください。 DNSクエリの詳細はDeviceNetworkEventsテーブルに含まれていません。

問題が続く場合は、sudo mdatp diagnostic create を実行して診断情報を取得し、その後 Microsoft サポート に連絡してください
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/network-protection-macos"} -->
## Microsoft Defender for Endpoint の macOS 向けネットワーク保護 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos
- Summary: macOSデバイスでMicrosoft Defender for Endpointのネットワーク保護を設定し、悪意ある接続をブロックし、ウェブ保護ポリシーを強制する方法を学びましょう。

Microsoft Defender for Endpointのネットワーク保護は、macOSデバイス上のアプリケーションや非ブラウザプロセスが危険なドメインに接続するのを防ぐのに役立ちます。 Microsoft EdgeのMicrosoft Defender [SmartScreen](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/)を超え、対応ブラウザやその他のプロセスにもウェブ保護を拡張します。

この記事を使って要件を確認し、執行レベルを選択し、ネットワーク保護を展開し、サポートされているウェブ保護やMicrosoft Defender for Cloud Appsのシナリオを理解しましょう。

注:

- macOSのシステム設定からネットワーク保護を制御することは推奨しません。 代わりに、この記事で説明されている構成方法を用いてください。
- macOSにおけるウェブ脅威防御の効果を評価するには、Microsoft Edge for macOS以外のブラウザ(例えばSafari)でテストしてください。 Microsoft Edge for macOSは、ネットワーク保護の状態に関わらずSmartScreenを通じてウェブ脅威保護機能を内蔵しています。
- VMware **Per-App Tunnel** 機能との既知のアプリケーション互換性の不具合があります。 この互換性の欠如により、ネットワーク保護がトンネルを通過するトラフィックをブロックするのを防ぐ可能性があります。
- Blue Coat Proxyとのアプリケーション互換性の問題が知られています。 この互換性の欠如は、Blue Coat Proxyやネットワーク保護が有効化された場合、関連のないアプリケーションでネットワーク層のクラッシュを引き起こす可能性があります。

### 前提条件

ネットワーク保護を設定する前に、環境が以下の要件を満たしているか確認してください:

- Microsoft Defender for Endpoint プラン1、Microsoft Defender for Endpoint Plan 2、トライアル、またはMicrosoft Defender for Businessライセンスのいずれかです。
- [対応するmacOSバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements)とエンドポイントバージョン`101.94.13`(2023年1月)以降のDefenderを動作させるオンボーディングデバイス。
- 対応ブラウザ:
    - Brave、Chrome、Firefox、Opera、SafariなどのMicrosoft以外のブラウザです。
    - macOS用のMicrosoft Edge。

注:

MacOS 用 Microsoft Edge の SmartScreen では、現在、Web コンテンツのフィルター処理、カスタム インジケーター、またはその他のエンタープライズ機能はサポートされていません。 ただし、ネットワーク保護が有効になっている場合、ネットワーク保護は macOS 用の Microsoft Edge にこの保護を提供します。

#### ブラウザの設定要件

Microsoft Edge以外のプロセスでは、ネットワーク保護はTCP/IPハンドシェイク後に発生するトランスポート層セキュリティ(TLS)ハンドシェイクを調べることで、各HTTPS接続の完全資格ドメイン名を特定します。 HTTPS接続はユーザーデータグラムプロトコル(UDP)やクイックUDPインターネット接続(QUIC)ではなくTCP/IPを使用し、ClientHelloメッセージは暗号化されてはなりません。 QUICおよびEncrypted Client Helloを無効にするには、以下の記事をご覧ください:

- **Google Chrome**: [QuicAllowed](https://chromeenterprise.google/policies/#QuicAllowed) と [EncryptedClientHelloEnabled](https://chromeenterprise.google/policies/#EncryptedClientHelloEnabled)。
- **Mozilla Firefox**: [EncryptedClientHello を無効](https://mozilla.github.io/policy-templates/#disableencryptedclienthello) にし、 [network.http.http3.enable](https://support.mozilla.org/en-US/questions/1408003#answer-1571474)。

### ロールアウトを計画する

macOSのネットワーク保護は、最低要件を満たすすべてのオンボーディング済みDefender for Endpointデバイスで利用可能です。 macOSのネットワーク保護は、以下のセキュリティ、調査、アプリケーション制御機能をサポートしています:

- ドメインやIPアドレスのカスタム侵害インジケーター。
- 対応ブラウザ(macOS版Microsoft Edgeを含む)でデバイスグループのウェブサイトカテゴリをブロックするウェブコンテンツフィルタリングポリシーです。
- [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) や [デバイスタイムライン](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-device-timeline)は、セキュリティ調査のための [ネットワークイベント](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkevents-table) データを提供します。
- Microsoft Defender for Cloud Appsは、クラウドアプリの利用を検出し、**監視されている**アプリについてユーザーに警告し、**非公認アプリを**ブロックするコントロールです。 これらのシナリオはより多くのライセンス要件や製品要件があります。
- 企業向け仮想プライベートネットワーク(VPN)の利用。 現時点では、VPN の競合は特定されません。 競合が発生した場合は、[Microsoft 365 管理センターを通じてMicrosoft サポートに連絡](https://learn.microsoft.com/ja-jp/microsoft-365/admin/get-help-support)してください。

すべての設定済みネットワーク保護およびウェブ脅威保護ポリシーは、ネットワーク保護がブロックモードのmacOSデバイス上で強制されます。 展開リスクを減らすために:

- ネットワーク保護をテストするために、少数のデバイスでデバイスグループを作成しましょう。
- ウェブ脅威保護、カスタムインジケーター、ウェブコンテンツフィルタリング、Defender for Cloud Appsの強制ポリシーがブロックモードのmacOSデバイスにどのように影響するかを評価してください。
- 監査モードまたはブロックモードのポリシーをデバイスグループに展開し、そのポリシーがワークフローを妨げていないか確認してください。
- 徐々にネットワーク保護を大規模なデバイスグループに展開します。

### ネットワーク保護を構成する

Microsoft AutoUpdate を使用して最新の製品バージョンをインストールします。 Microsoft AutoUpdateを開くには、ターミナルで以下のコマンドを実行します:

```bash
open /Library/Application\ Support/Microsoft/MAU2.0/Microsoft\ AutoUpdate.app
```

ネットワーク保護は既定で無効になっています。 以下のいずれかの執行レベルを設定することができます:

- **監査**:ネットワーク保護が事業ラインアプリケーションにどのような影響を与えるか、またブロックが発生する頻度を評価します。
- **ブロック**:悪意のあるウェブサイトへの接続を防ごう。
- **無効化**:すべてのネットワーク保護コンポーネントを無効にしてください。

ネットワーク保護は手動で、Jamf Pro、Microsoft Intune、または`.mobileconfig`ファイルで展開できます。

#### ネットワーク保護を手動で設定してください

強制レベルを設定するには、ターミナルで以下のコマンドを実行します:

```bash
mdatp config network-protection enforcement-level --value <disabled | audit | block>
```

例えば、以下のコマンドはブロックモードでネットワーク保護を設定するものです:

```bash
mdatp config network-protection enforcement-level --value block
```

ネットワーク保護が正常に開始されたかを確認するために、ターミナルで以下のコマンドを実行し、返 `started`を確認します。

```bash
mdatp health --field network_protection_status
```

#### Jamf Proでネットワーク保護を設定する

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

Jamf Proの導入には、ネットワーク保護の強制レベルを設定する設定プロファイルが必要です。

この構成プロファイルを作成した後、ネットワーク保護を有効にするデバイスに割り当てます。

注:

もしすでにmacOSでプロパティリスト(plist)ファイルを使ってDefender for Endpointを設定している場合は、このセクションの内容でデプロイ済みファイルを更新し、その後Jamf Proから再デプロイしてください。

Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 **プリファレンスドメインを**`com.microsoft.wdav`に設定し、以下のプロパティリストをアップロードしてブロックモードでネットワーク保護を設定してください:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>networkProtection</key>
    <dict>
        <key>enforcementLevel</key>
        <string>block</string>
    </dict>
</dict>
</plist>
```

#### Microsoft Intuneでネットワーク保護を設定する

注:

以前XMLファイルを使ってmacOSでDefender for Endpointを設定している場合は、設定カタログポリシーを作成して割り当て、正常に適用されているか確認し、その後以前のカスタム設定ポリシーを削除してください。

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneでネットワーク保護を設定するには、設定カタログポリシーを作成または変更してください。 詳細な手順については、[Microsoft Intuneの設定カタログを使ってポリシーを作成する](https://learn.microsoft.com/ja-jp/intune/device-configuration/settings-catalog/)方法をご覧ください。

**デバイス |**Microsoft Intune管理センターの設定ページで[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)、**ポリシー**タブを選択し、**作成**。 **新しいポリシー**を選択し、以下の設定をご利用ください:

- **プラットフォーム**: **macOS** を選択します。
- **プロファイルの種類**: **[設定カタログ] を選択します**。

ポリシーを作成または修正する際は、 **設定** タブで以下の特定の設定を設定してください:

- **Microsoft Defender**&gt;**ネットワーク保護**&gt;**執行レベル**:**ブロック**を選択します。

#### モバイル構成プロファイルを展開する

`.mobileconfig`ファイルで構成を展開するには、非Microsoftモバイルデバイス管理(MDM)ソリューションを使用するか、ファイルを直接デバイスに配布してください:

1. 次のペイロードを `com.microsoft.wdav.mobileconfig`として保存します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1">
        <dict>
            <key>PayloadUUID</key>
            <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
            <key>PayloadType</key>
            <string>Configuration</string>
            <key>PayloadOrganization</key>
            <string>Microsoft</string>
            <key>PayloadIdentifier</key>
            <string>com.microsoft.wdav</string>
            <key>PayloadDisplayName</key>
            <string>Microsoft Defender ATP settings</string>
            <key>PayloadDescription</key>
            <string>Microsoft Defender ATP configuration settings</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadEnabled</key>
            <true/>
            <key>PayloadRemovalDisallowed</key>
            <true/>
            <key>PayloadScope</key>
            <string>System</string>
            <key>PayloadContent</key>
            <array>
                <dict>
                    <key>PayloadUUID</key>
                    <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
                    <key>PayloadType</key>
                    <string>com.microsoft.wdav</string>
                    <key>PayloadOrganization</key>
                    <string>Microsoft</string>
                    <key>PayloadIdentifier</key>
                    <string>com.microsoft.wdav</string>
                    <key>PayloadDisplayName</key>
                    <string>Microsoft Defender ATP configuration settings</string>
                    <key>PayloadDescription</key>
                    <string/>
                    <key>PayloadVersion</key>
                    <integer>1</integer>
                    <key>PayloadEnabled</key>
                    <true/>
                    <key>networkProtection</key>
                    <dict>
                        <key>enforcementLevel</key>
                        <string>block</string>
                    </dict>
                </dict>
            </array>
        </dict>
    </plist>
    ```
2. ファイルが正しくコピーされているか確認してください。 ターミナルで以下のコマンドを実行し、返 `OK`を確認します:

    ```bash
    plutil -lint com.microsoft.wdav.mobileconfig
    ```

### ネットワーク保護シナリオ

次のシナリオがサポートされています。

#### Web の脅威に対する保護

ウェブ脅威保護は、Defender for Endpointのウェブ保護の一部です。 Microsoft Edge for macOSおよびBrave、Chrome、Firefox、Opera、Safariなどの非Microsoftブラウザで、ネットワーク保護を用いてデバイスをウェブ脅威から守ります。 ウェブプロキシを必要とせず、オンプレミスのデバイスを組織から遠ざけて保護します。 ブラウザの要件については「 Prerequisites」を参照してください。

Web 脅威保護は、次の種類のサイトへのアクセスを停止します。

- フィッシングサイト。
- マルウェアのベクター。
- サイトを探索します。
- 信頼できない、または評判の低いサイト。
- カスタムインジケーターでブロックされたサイト。

[Image: ウェブ脅威検出を示すウェブ保護レポートのスクリーンショット。]

詳細については、「 [ウェブ脅威から組織を守る」](https://learn.microsoft.com/ja-jp/defender-endpoint/web-threat-protection)をご覧ください。

#### 侵害のカスタム インジケーター

侵害の指標(IoC)マッチングは、セキュリティ運用(SecOps)チームが検出やブロックのための指標のリストを作成することを可能にします。

エンティティの検出、防止、除外を定義するインジケーターを作成します。 各指標ごとに、アクションを定義し、アクションを適用する時間、デバイスグループの範囲を定義します。

現在サポートされているソースは、Defender for Endpoint のクラウド検出エンジン、自動調査と修復エンジン、エンドポイント防止エンジン (Microsoft Defender ウィルス対策) です。

[Image: URLやドメインインジケーターの追加設定のスクリーンショットです。]

詳細については、「 [IPアドレス、URL、ドメインのインジケーター作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)」をご覧ください。

#### Web コンテンツ フィルタリング

ウェブコンテンツフィルタリングは、Defender for EndpointおよびMicrosoft Defender for Businessの[ウェブ保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)の一部です。 これは、組織がコンテンツカテゴリに基づいてウェブサイトへのアクセスを追跡・管理するのに役立ちます。 悪意のないウェブサイトでも、コンプライアンス要件や帯域幅の使用、その他の懸念で問題が生じることがあります。

デバイスグループごとに特定のカテゴリをブロックするポリシーを設定しましょう。 カテゴリーをブロックすると、そのグループのユーザーが関連するURLにアクセスできなくなります。 ブロックされていないカテゴリのURLは自動的に監査されます。 ユーザーは中断なくURLにアクセスでき、アクセス統計を使ってポリシーを調整できます。 ユーザーは、ウェブページの要素がブロックされたリソースを呼び出すと通知を受け取ります。

ウェブコンテンツフィルタリングは、Brave、Chrome、Firefox、Opera、Safariなどの主要なウェブブラウザに対応しています。 ネットワーク保護がブロックを強制します。

ブラウザーのサポートの詳細については、「 前提条件」を参照してください。

注:

- デバイスグループを変更しながらポリシーを削除すると、ポリシー展開が遅れる可能性があります。
- デバイスグループのカテゴリを選ばずにポリシーを展開できます。 この設定は監査専用のポリシーを作成し、ブロックポリシーを作成する前にユーザーの行動を理解するのに役立ちます。
- デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

[Image: ウェブコンテンツフィルタリングポリシーの追加設定のスクリーンショットです。]

レポートの詳細については、「 [Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)」を参照してください。

#### Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）

Microsoft Defender for Cloud Appsは、**監視対象**とタグ付けされたアプリにアクセスしたユーザーに警告し、**非認可**タグのアプリをブロックすることができます。 このセクションでは、監視対象アプリの警告体験に焦点を当てています。 両方のコントロールの詳細については、[Microsoft Defender for Endpoint を使用して検出されたアプリを管理する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)を参照してください。

Important

Defender for Cloud Appsの統合にはDefender for Cloud Appsのライセンスと、Defender for Endpoint Plan 2またはMicrosoft Defender for Businessのいずれかが必要です。 macOSの検出および強制のためには、デバイスがエンドポイントバージョン`20.123072.25.0`以降のDefenderで動作し、ネットワーク保護を有効にしている必要があります。 ディスカバリーはTCP接続終了イベントを対象とします。 UDPトラフィックはカバーされていません。

Cloud App Catalogで、ユーザーがアクセスしたときに警告が表示されるべきアプリを特定し、そのアプリを **「監視中**」とマークしてください。 監視対象アプリのドメインはDefender for Endpointと同期されます。

[Image: Cloud App Catalogでアプリを監視対象とマークするための設定のスクリーンショットです。]

通常、数分以内にドメインはMicrosoft Defenderポータルの**指標ページに**https://security.microsoft.com/securitysettings/endpoints/custom_ti_indicatorsに現れます。 **URLs/Domains**タブでは、**アクション**値が**警告**されています。 執行サービスレベル協定(SLA)では、ユーザーはドメインにアクセスしようとすると警告を受けます。

[Image: インジケーターリストに警告アクションがある監視ドメインのスクリーンショットです。]

ユーザーが監視対象ドメインにアクセスしようとすると、Defender for Endpointは一時的にアクセスをブロックし、警告を表示します。 オペレーティングシステムの通知には、影響を受けたアプリケーション名が含まれています。 例えば、通知が Blogger.com を特定することがあります。

[Image: ブロックされたウェブコンテンツを特定するmacOS通知のスクリーンショットです。]

ユーザーは警告を回避したり、教育用ウェブページを開くことができます。

##### ユーザーバイパス

通知で「 **ブロック解除**」を選択し、ウェブページを読み込み直してください。 ユーザーはDefender for Cloud Appsで設定されたバイパス期間中、クラウドアプリにアクセスできます。 使用時間が終了すると、ユーザーが次にアプリにアクセスする際に警告が表示されます。

##### ユーザー教育

通知を選択して、Defender for Cloud Appsでグローバルに設定されたカスタムリダイレクトURLを開きます。

注:

Defender for Cloud Appsの**アプリケーション**ページで、各アプリの警告を回避したユーザー数を追跡できます。

[Image: 警告バイパスを示すDefender for Cloud Appsの概要のスクリーンショットです。]

##### エンドユーザー教育センターを設立する

必要に応じて制限を設定し、ユーザーに以下のことを教育するために、Defender for Cloud Appsのクラウドコントロールを活用してください。

- 具体的な出来事について。
- なぜこの事件が起きたのか。
- その決定の理由です。
- ユーザーがブロックされたサイトを回避する方法。

ユーザーが何が起こったのか理解し、次にクラウドアプリを選ぶ際に十分な情報を提供しましょう。 例えば、以下を含みます:

- あなたの組織のインターネットおよびクラウド利用に関するセキュリティおよびコンプライアンスポリシー。
- 承認または推奨されているクラウドアプリ。
- 制限されたりブロックされたクラウドアプリ。

##### 展開のタイミングと制限を理解する

- アプリを **監視**中としてマークした後、エンドポイントデバイスへのドメイン伝播に最大2時間かかることがあります。
- スコーププロファイルを適用しない限り、このアクションは組織内のすべてのオンボーディングエンドポイントで **監視** されているすべてのアプリとドメインに適用されます。
- 現在、フルURLはサポートされておらず、Defender for Cloud AppsからDefender for Endpointへの送信もされていません。 監視対象のアプリに完全なURLが含まれている場合、ユーザーはサイトにアクセスしようとした際に警告されません。 例えば、 `google.com/drive` はサポートされていませんが、 `drive.google.com` はサポートされています。
- テスト時には、暗号化されたクライアントHelloとQUICを無効にしてサイトを正しくブロックしてください。 ブラウザの設定手順については 、ブラウザ設定要件を参照してください。

ヒント

Microsoft以外のブラウザで通知が表示されない場合は、macOS**のシステム設定**の**通知**ページでMicrosoft Defenderからの通知を許可してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/next-generation-protection"} -->
## Microsoft Defender for Endpoint の次世代保護の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection
- Summary: Microsoft Defender for Endpoint の次世代保護の概要をご覧ください。 あらゆる種類の新たな脅威を捕らえるように設計された次世代保護を使用して、ネットワークのセキュリティ境界を強化します。

Microsoft Defender for Endpointには、あらゆる種類の新たな脅威をキャッチしてブロックするための次世代の保護が含まれています。 最新のマルウェアの大部分はポリモーフィックであり、検出を回避するために絶えず変化します。 あるバリアントが特定されるとすぐに、別のバリアントが発生します。 この急速な進化は、アジャイルで革新的なセキュリティ ソリューションの必要性を強調しています。

[Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)などの次世代の保護は、ローカルおよびクラウドベースの機械学習モデル、動作分析、ヒューリスティックを使用してマルウェアをブロックします。 Microsoft Defenderウイルス対策では、予測テクノロジ、機械学習、応用科学、人工知能を使用して、異常な動作の最初の兆候でマルウェアを検出してブロックします。

Microsoft Defender ウイルス対策に加えて、次世代保護サービスには以下の機能が含まれています。

- [挙動ベースおよびヒューリスティックのリアルタイム ウイルス対策保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus)。これには、ファイルとプロセスの動作監視およびその他のヒューリスティックを使用した常時オンのスキャンが含まれています (「*リアルタイム保護*」とも呼ばれています)。 安全ではないと見なされているもののマルウェアとして検出されない可能性のあるアプリの検出とブロックも含まれています。
- [クラウドによる保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)。これには、新たに出現する脅威のほぼ瞬時の検出とブロックが含まれています。
- エージェント ループ内のアクティビティを監視し、デバイスで実行されているローカル AI エージェントを対象とする攻撃をブロックする [AI エージェント ランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview)。
- [専用の保護および製品の更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)。これには、Microsoft Defender ウイルス対策を最新状態に維持することに関連する更新プログラムが含まれています。

次世代の保護は、 [Defender for Endpoint Plan 1 とプラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) の両方に含まれています。 次世代の保護は、[Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)と[Microsoft 365 Business Premium](https://learn.microsoft.com/ja-jp/microsoft-365/business-premium/m365bp-overview)にも含まれています。

次世代の保護サービスを構成するには、「[Microsoft Defenderウイルス対策機能の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-microsoft-defender-antivirus-features)」を参照してください。

他のプラットフォームのウイルス対策関連の情報Microsoft Defender探している場合は、次のいずれかの記事を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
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
    - ファイルあたりの上位スキャン数
    - プロセスごとのファイルあたりの上位スキャン数

パフォーマンス アナライザーを使用して収集した情報を使用して、パフォーマンスの問題をより適切に評価し、修復アクションを適用できます。 「[Microsoft Defender ウイルス対策用のパフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/offboard-machines"} -->
## オフボードデバイス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines
- Summary: Microsoft Defender for EndpointからWindowsデバイス、サーバー、非Windowsデバイスのオフボード方法を学びましょう。

Defender for Endpoint からデバイスをオフボードすると、新たな検出情報、脆弱性情報、またはセキュリティ データは Microsoft Defender ポータルに送信されません。 デバイスのオフボードから 7 日後に、その状態が [非アクティブ](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors#inactive-devices)に変わります。 過去 30 日以内にアクティブになっていないデバイスは、organizationの[露出スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)には考慮されません。

オフボード デバイスのアラート、脆弱性、デバイス タイムラインなどの過去のデータは、[構成された保持期間](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy#data-retention)が期限切れになるまで、Microsoft Defender ポータルに表示されます。 また、デバイス インベントリにデバイス プロファイル (データなし) が最大 180 日間表示されます。 アクティブなデバイスのデータのみを表示するには、 [センサーの正常性状態](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview#apply-filters)、 [デバイス タグ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)、 [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)などのフィルターを使用できます。

### 前提条件

オフボーディングは、以下のオペレーティングシステムを搭載したデバイスでサポートされています:

- Windows クライアント オペレーティング システム
- Windows Server 2012 R2 以降
- Linux(クライアントおよびサーバー)
- macOS
- Android および iOS
- Azure Stack HCI OS バージョン 23H2 以降

### クライアント デバイスのオフボード

#### Windows クライアント デバイスをオフボードする

[Microsoft Defenderポータル](https://security.microsoft.com)に移動し、ナビゲーションペインで**設定**&gt;**オフボード**を選択し、オペレーティング システムを選択してオフボーディング プロセスを開始します。

次のような他のメソッドを使用することもできます。

- [ローカル スクリプトを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script#offboard-devices-using-a-local-script)
- [グループ ポリシーを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#offboard-devices-using-group-policy)
- [モバイル デバイス管理ツールを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm#offboard-devices-using-mobile-device-management-tools)
- [APIを利用するオフボードデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/api/offboard-machine-api)

#### Linux クライアント デバイスのオフボード

LinuxクライアントでのMicrosoft Defender for Endpointのオフボーディングおよびアンインストールに関する情報は、「[Offboard Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-off-board-endpoints)」をご覧ください。

#### MacOS デバイスのオフボード

以下の手順では、これらのデバイスが180日間「デバイスインベントリ」で退役として表示されるのを避けたい場合は、ステップ1と2は任意です。

1. [デバイス タグ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)を作成し、タグに`decommissioned`という名前を付けます。 Defender for Endpoint からオフボードする Mac デバイスにタグを割り当てます。
2. [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)を作成し、`Decommissioned Mac`のような名前を付けます。 このタグを適切なユーザー グループに割り当てます。
3. [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-macos-configure)のポリシーを削除します。 Mac [の設定設定:タンパー保護](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#tamper-protection)、または [ローカル設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-macos-configure#configure-tamper-protection-locally)で改ざん防止をオフにする設定を参照してください。
4. [Microsoft Defender ポータル](https://security.microsoft.com)で、**System**&gt;**Settings**&gt;**Endpoints**&gt;**Device management**&gt;**Offboarding** に移動します。 手順 1 で **macOS** を選択し、好みの展開方法を選択し、[ **パッケージのダウンロード** ] を選択してオフボード パッケージをダウンロードします。

    または、Microsoft 以外のデバイス管理ソリューションを使用している場合は、Defender for Endpoint との統合を無効にします。
5. Mac デバイスで Defender for Endpoint アプリをアンインストールします。
6. MDM を使用して設定した場合は、システム拡張機能ポリシーの Mac デバイスをグループから削除します。

#### Android または iOS デバイスを管理対象から外す

Android または iOS デバイスのオフボードを行うには、そのデバイスにインストールされている Microsoft Defender アプリをアンインストールします。

### クラウドおよびオンプレミス サーバーをオフボードする

サブスクリプションに対して Defender for Servers をオフにすることで、1 つの手順で Azure 環境をオフボードできます。 対象となるサーバーは自動的にオフボーディングされ、各サーバーでオフボーディング パッケージを実行せずに済みます。 特定のサーバーのみをオフボードするには、手動のオフボーディングを使いましょう。

#### オフボードの経路を選択する

Azure サブスクリプション全体でサーバーをオフボードするか、選択したサーバーのみをオフボードするかに応じて、パスを選びましょう。

| 結果 | 何をすべきか |
| --- | --- |
| Azureサブスクリプションとその中のすべてのサーバーをオフボードする | サブスクリプションの Defender for Servers を無効にしてください。 Azure の自動オフボーディングに従ってください。 |
| 個別サーバーのオフボード | ご利用のオペレーティング システムでサポートされている方法に従って、マニュアルによるエンドポイントのオフボードを行ってください。 |

Note

- **現在アクティブなDefender for Serversプランの変更:**[プラン変更手順](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/tutorial-enable-servers-plan#disable-defender-for-servers-on-a-subscription)に従ってください。 変更を行う前に、購読とリソースの設定を確認しましょう。
- **Microsoft Defender for Endpointをアンインストールする:** サーバーのオペレーティングシステム向けのアンインストール手順に従ってください。 オフボーディングはソフトウェアをアンインストールしません。

#### サーバーのオフボーディング準備をしてください

1. 影響を受けたサーバー、既存のカバレッジ、展開ポリシーを記録してください。
2. 進行中の調査、証拠保持の必要性、サーバーの再オンボーディングやエンドポイントソフトウェアの再インストール計画を確認しましょう。
3. オンボーディング割り当ての競合を排除し、デプロイツールが変更を元に戻さないようにしましょう。
4. ダイレクトオンボーディングの場合は、共有設定を変更する前に [誰が影響を受ける](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint#who-is-affected) かを確認しましょう。

#### Azure サブスクリプション内のサーバーをオフボードする

Azure環境をオフボードするには、AzureポータルでサブスクリプションのDefender for Serversをオフにしてください。 これにより、Defender for Endpointから対象となるサーバーが自動的にオフボードされます。 各サーバーでオフボーディングパッケージを実行する必要はありません。

- Azure 環境コネクタを削除するのではなく、サブスクリプションの Defender for Servers プラン設定を使用してください。
- プラン 2 からプラン 1 への変更や、サブスクリプション間でのサーバーの移動では、自動オフボーディングはトリガーされません。

オフボーディングを始めて結果を確認するには:

1. **Microsoft Defender for Cloud**のAzureポータルで、Defender for Serversをオフにしたいサブスクリプションを特定してください。
2. [プラン変更の手順](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/tutorial-enable-servers-plan#disable-defender-for-servers-on-a-subscription)に従って、プランを無効にしてください。 これがオフボーディングを開始するために必要な唯一の操作です。 このソフトウェアは意図の検証、MDE拡張の削除、エンドポイントのオフボーディングを自動的に処理します。
3. 処理が完了し、 各結果を検証します。 大規模なサブスクリプションの場合、オフボーディングに最大1時間かかることもあります。 マシンの電源が切られている場合、ソフトウェアは後で再試行します。

Azure 環境への接続を削除するのではなく、サブスクリプションのプラン管理機能を使用してオフボーディングを開始してください。

自動オフボーディングはエンドポイントを現在のDefender for Endpoint組織から切り離し、その組織へのEDRレポート送信を停止させます。 エンドポイントのソフトウェアをアンインストールしたり、過去のデバイスレコードを削除したりすることはありません。 ソフトウェアや記録の存在だけでは失敗を示すものではなく、プラン設定だけではオフボーディングが完了したとは限りません。 自動フローの一部として、エンドポイントの手動のオフボーディングやアンインストールは必須ではありません。

Note

オフボーディングが完了する前にプランを再度オンにすると、オフボーディングとオンボーディングのアクションは非同期で動作します。 数時間後、Defender for Endpoint が再びオンボードされます。 プランを再開してもすぐにオフボーディングがキャンセルされるわけではありません。

#### 個別サーバーのオフボード

手動によるオフボーディングを使用して、選択したサーバーが Defender for Endpoint への報告を行わないようにします。 オペレーティングシステムと管理ツールについては以下の方法に従ってください。

**必要に応じてオフボーディングパッケージをダウンロードしてください**

[Microsoft Defender ポータル](https://security.microsoft.com)にアクセスし、ナビゲーション ペインで **設定**&gt;**クラウド セキュリティ**&gt;**サーバー セキュリティ - オンボードと管理**&gt;**オフボードの管理** の順に選択し、オペレーティング システムを選択してオフボードのプロセスを開始します。

Note

パッケージをダウンロードするために認可されたアカウントを使用し、該当するメソッドのオペレーティングシステムおよびパッケージの指示に従ってください。

正しいテナントの現在のパッケージをダウンロードし、有効期限を確認して安全に保管してください。 パッケージのフォーマットや有効期間は方法によって異なります。

ローカルスクリプトまたはConfiguration Managerでのオフボーディングでは、そのメソッドの指示で指定されたWindowsバージョングループを選択します。 汎用**Windows**オプションは、バージョン固有のパッケージワークフローではなく、別のDefenderデプロイメントツールのワークフローを開きます。

お使いのオペレーティングシステムと管理ツールに対応する方法を選びましょう。 選択した手続きで必要な場合のみ、オフボーディングパッケージをダウンロードしてください。

| Method | Procedure |
| --- | --- |
| Linuxスクリプト、JSONファイル、API、またはアンインストール | [Linux でオフボードするかアンインストールします](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-off-board-endpoints) |
| Windows Configuration Manager | [Configuration Managerでのオフボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-sccm#offboard-devices-using-configuration-manager) |
| Windowsローカルスクリプト | [ローカルスクリプトでオフボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script#offboard-devices-using-a-local-script) |
| Windows グループ ポリシー | [グループポリシーのオフボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#offboard-devices-using-group-policy) |
| モバイル デバイス管理 | [Mobile デバイス管理のオフボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm#offboard-devices-using-mobile-device-management-tools) |
| API自動化 | [オフボードマシンAPI](https://learn.microsoft.com/ja-jp/defender-endpoint/api/offboard-machine-api) |

#### サーバーのオフボードを確認する

| 意図された変更 | チェック |
| --- | --- |
| プランの対象範囲 | Defender for Cloudで意図したプランの状態を確認してください。 |
| エンドポイントのオフボーディング | メソッド固有の手順でローカルのオフボーディング状態を確認し、その後、新しいエンドポイントデータの受信が停止することを確認します。 非アクティブであることだけではオフボーディングの証拠にはなりません。 |
| ソフトウェアの削除 | オペレーティングシステムツールを使って、関連するアプリケーション、パッケージ、またはサービスが存在しないことを確認します。 |
| 自動返却はありません | デプロイシステムのポリシー更新後に再確認してください。 |

#### 履歴レコードと保存

過去のエンドポイントデータは、設定された保持ポリシーに基づいて表示されたままになる場合があります。 デバイス記録を保持しているからといって、保護や報告がまだ有効であることは証明できません。 データ [保持について](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy#data-retention)ご参照ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/office-365-microsoft-defender-antivirus"} -->
## ウイルス対策とOffice 365 (OneDrive を含む) のMicrosoft Defender - ランサムウェアやサイバー脅威からの保護を強化 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/office-365-microsoft-defender-antivirus
- Summary: OneDrive を含むOffice 365は、Microsoft Defender ウイルス対策と素晴らしく連携します。 詳細については、この記事を参照してください。

次のことが既にわかっている場合があります。

- **Microsoft Defender ウイルス対策は、ウイルス、マルウェア、スパイウェアなどのソフトウェアの脅威から Windows デバイスを保護します**。 Microsoft Defenderウイルス対策は、Windows 10とWindows 11に組み込まれており、準備ができている、完全で継続的な保護です。 [Microsoft Defenderウイルス対策は、次世代の保護です](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)。
- **Office 365には、マルウェア対策、スパム対策、フィッシング対策の保護が含まれます**。 Office 365 サブスクリプションでは、プレミアムメールとカレンダー、Office アプリ、1 TB のクラウド ストレージ (OneDrive 経由)、およびすべてのデバイスの高度なセキュリティを取得できます。 これは、ホーム ユーザーとビジネス ユーザーに当てはまります。 また、ビジネス ユーザーであり、organizationがOffice 365 E5を使用している場合は、Office 365のMicrosoft Defenderを通じてさらに保護を受けます。 [Office 365セキュリティ製品の概要に関するMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)。
- **Office 365に含まれる OneDrive を使用すると、ファイルとフォルダーをオンラインで保存し、必要に応じて共有**できます。 OneDrive に格納されている (仕事や楽しみのために) ユーザーや共同編集ファイルと連携できます。 また、すべてのデバイス (PC、電話、タブレット) でファイルにアクセスすることもできます。 [OneDrive で共有を管理します](https://learn.microsoft.com/ja-jp/OneDrive/manage-sharing)。

**しかし、あなたはOffice 365と一緒にMicrosoft Defenderウイルス対策を使用するための良いセキュリティ上の理由があることを知っていました**か? 2 つを以下に示します。

1. ランサムウェアの保護と回復が得られます。
2. 統合は、より優れた保護を意味します。

詳細については、次のセクションを参照してください。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### ランサムウェアの保護と回復

[ファイルを OneDrive](https://learn.microsoft.com/ja-jp/onedrive) に保存し、[Microsoft Defenderウイルス対策によって](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)デバイス上のランサムウェアの脅威が検出されると、次のことが発生します。

1. **あなたは脅威について話されます**。 (organizationが[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)を使用している場合は、セキュリティ運用チームにも通知されます)。
2. **Microsoft Defenderウイルス対策は、デバイスからランサムウェアを削除するのに役立ちます (および、organizationのセキュリティ チーム**)。 (organizationがMicrosoft Defender for Endpointを使用している場合、セキュリティ運用チームは、他のデバイスが感染しているかどうかを判断し、適切なアクションを実行することもできます)。
3. **OneDrive でファイルを回復するオプションが表示されます**。 OneDrive Files 復元機能を使用すると、ランサムウェア攻撃が発生する前の状態に OneDrive 内のファイルを回復できます。 [ランサムウェアの検出とファイルの回復に関するページを参照してください](https://support.office.com/article/0d90ec50-6bfd-40f4-acc7-b8c12c73637f)。

時間と手間を省くことができると考えてください。

### 統合により、保護が向上します

Microsoft Defender for Endpointと統合されたOffice 365のためのMicrosoft Defenderは、あなたのorganizationのためのより良い保護を意味します。 次の操作を実行してください。

- [Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)は、Office ドキュメントの電子メール メッセージ、電子メールの添付ファイル、リンク (URL) に対する悪意のある脅威からorganizationを保護します。

    AND
- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)は、サイバー脅威からデバイスを保護し、高度な攻撃とデータ侵害を検出し、セキュリティ インシデントを自動化し、セキュリティ体制を改善します。

    だから
- セキュリティ運用チームは、検出された URL または電子メール メッセージの受信者が使用するデバイスの一覧と、それらのデバイスの最近のアラートを[Microsoft Defender ポータル](https://security.microsoft.com)で確認できます。

### OneDrive を使用するその他の理由

ランサムウェアからの保護は、ファイルを OneDrive に配置する大きな理由の 1 つです。 さらにいくつかの正当な理由があります。このビデオにまとめられています。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)

### 詳細な情報をご希望ですか? 次のリソースを参照してください。

- [OneDrive](https://learn.microsoft.com/ja-jp/onedrive)
- [Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)
- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboard-client"} -->
## Windows クライアント デバイスをMicrosoft Defender for Endpointにオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client
- Summary: Windows クライアント デバイスを Defender for Endpoint にオンボードする方法について説明します。

### クライアント デバイスのオンボードの概要

注:

Defender 展開ツールを使用して、Windows および Linux デバイスに Defender エンドポイント セキュリティを展開できます。 このツールは、デプロイ プロセスを合理化する軽量で自己更新型のアプリケーションです。 詳細については、「[Defender 展開ツールを使用して Windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」および「Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)[(プレビュー)を使用してLinux デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)を参照してください。

Windows クライアント デバイスをオンボードするには、次の一般的なプロセスに従います。

1. [Defender for Endpoint の最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を確認してください。
2. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**System**&gt;**Settings**&gt;**Endpoints**] に移動し、[**デバイス管理**] で [**オンボード**] を選択します。

    [Image: Defender for Endpoint のMicrosoft Defender ポータルでのデバイスのオンボードを示すスクリーンショット。]
3. [ **オンボーディング プロセスを開始するオペレーティング システムの**選択] で、デバイスのオペレーティング システムを選択します。
4. [**接続の種類**] で、[**合理化]** または **[Standard**] を選択します。 ( [合理化された接続の前提条件に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)参照してください)。
5. [ **デプロイ方法]** で、オプションを選択します。 次に、オンボード パッケージ (使用可能な場合はインストール パッケージ) をダウンロードします。 指示に従ってデバイスをオンボードします。 次の表に、使用可能なデプロイ方法の一覧を示します。

    | オペレーティング システム | 展開方法 |
    | --- | --- |
    | ウィンドウズ11Windows 10 Windows 365 | [ローカル スクリプト (最大 10 台のデバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script)[Microsoft Intune/モバイル デバイス管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm)[Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-sccm)[グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp)[VDI スクリプト](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi) |
    | Windows 8.1 Enterpriseまたは ProWindows 7 SP1 Enterprise または Pro | [Microsoft監視エージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows) |

警告

Defender for Endpoint インストール パッケージの再パッケージ化は、サポートされているシナリオではありません。 これにより、製品の整合性に悪影響を及ぼし、改ざんアラートや更新プログラムの適用に失敗したトリガーなど、悪影響を及ぼす可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboard-configure"} -->
## デバイスにオンボードして、Microsoft Defender for Endpoint 機能 を構成します - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure
- Summary: Windows 10とWindows 11デバイス、サーバー、Windows 以外のデバイスをオンボードし、検出テストを実行する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

この手順では、Microsoft Defender for Endpoint機能を構成する準備ができました。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### 機能の構成

多くの場合、組織には既存のエンドポイント セキュリティ製品が用意されています。 最小限はウイルス対策ソリューションですが、場合によっては、organizationに既存のエンドポイント検出と応答ソリューションが存在する場合があります。

Defender for Endpoint は、これらの既存のエンドポイント セキュリティ製品と共に無期限またはカットオーバー期間中に存在する必要があるのが一般的です。 幸いなことに、Defender for Endpoint とエンドポイント セキュリティ スイートはモジュール式であり、体系的なアプローチで採用できます。

オンボード デバイスを使用すると、Microsoft Defender for Endpointのエンドポイント検出と応答機能が効果的に有効になります。 デバイスをオンボードした後、サービスの他の機能を構成する必要があります。 次の表に、環境に最適な保護を実現するために構成できる機能と、エンドポイント セキュリティ スイートを有効にする方法について Microsoft が推奨する順序を示します。

| 機能 | 説明 | 導入順序のランク |
| --- | --- | --- |
| [エンドポイント検出 & 応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) | Defender for Endpoint エンドポイントの検出と応答機能は、ほぼリアルタイムで実用的な高度な攻撃検出を提供します。 セキュリティ アナリストは、効率的にアラートの優先順位を設定し、違反の全容を可視化して、脅威に対処する対応策を講じることができます。 | 1 |
| [Microsoft Defender 脆弱性の管理の構成](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-prerequisites) | Defender 脆弱性の管理はMicrosoft Defender for Endpointのコンポーネントであり、セキュリティ管理者とセキュリティ運用チームの両方に、次のような一意の価値を提供します。  - エンドポイントの脆弱性と相関するリアルタイムエンドポイント検出と応答 (EDR) 分析情報。  - インシデント調査中の非常に貴重なデバイス脆弱性コンテキスト。  - Microsoft Intuneと Microsoft System Center Configuration Managerによる組み込みの修復プロセス。 | 2 |
| [次世代保護 (NGP) を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-microsoft-defender-antivirus-features) | Microsoft Defenderウイルス対策は、デスクトップ、ポータブル コンピューター、およびサーバーに次世代の保護を提供する組み込みのマルウェア対策ソリューションです。 Microsoft Defender ウイルス対策には、次のものが含まれます。-クラウドで提供される保護により、新しい脅威と新たに生じる脅威のほぼ瞬時の検出とブロックを実現します。 機械学習やインテリジェント セキュリティ グラフに加えて、クラウドによる保護は Microsoft Defender ウイルス対策を強化する次世代テクノロジの一部です。 - 高度なファイルとプロセスの動作の監視とその他のヒューリスティック ("リアルタイム保護" とも呼ばれます) を使用した Always-on スキャン。 - 機械学習、人間および自動化されたビッグ データ分析、および詳細な脅威耐性調査に基づく専用の保護更新。 | 3 |
| [攻撃面の減少を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview) | Microsoft Defender for Endpointの攻撃面の縮小機能は、organization内のデバイスとアプリケーションを新たな脅威や新たな脅威から保護するのに役立ちます。 | 4 |
| [自動調査 & 修復 (AIR) 機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation) | Microsoft Defender for Endpointでは、自動調査を使用して、個別に調査する必要があるアラートの量を大幅に削減します。 自動調査機能では、さまざまな検査アルゴリズムと、アナリスト (プレイブックなど) によって使用されるプロセスを使用してアラートを調査し、侵害を解決するための即時修復アクションを実行します。 AIR によってアラート量が大幅に削減され、セキュリティ運用の専門家は、より高度な脅威やその他の価値の高いイニシアチブに焦点を当てることができます。 | 該当なし |
| [ドメイン コントローラーでMicrosoft Defender for Identity機能を直接アクティブ化する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-capabilities) | ドメイン コントローラーを Defender for Endpoint に既にオンボードしているMicrosoft Defender for Identity顧客は、Microsoft Defender for Identityを使用するのではなく、ドメイン コントローラーで直接Microsoft Defender for Identity機能をアクティブ化できます。センサー。 | 該当なし |
| [Microsoft Defender Experts 機能を構成する](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts-for-hunting) | Microsoft Experts は、セキュリティ オペレーション センター (SOC) にエキスパート レベルの監視と分析を提供し、固有の環境の重大な脅威が見逃されないように支援する管理されたハンティング サービスです。 | 該当なし |

詳細については、「[プラットフォーム別のサポートされているMicrosoft Defender for Endpoint機能](https://learn.microsoft.com/ja-jp/defender-endpoint/supported-capabilities-by-platform)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboard-downlevel"} -->
## Microsoft Defender for Endpointで以前のバージョンの Windows をオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel
- Summary: サポートされている以前のバージョンの Windows デバイスをオンボードして、センサー データを Microsoft Defender for Endpoint センサーに送信できるようにします

Microsoft Defender for Endpointは、ダウンレベルのオペレーティング システムをサポートし、サポートされている Windows バージョンで高度な攻撃検出と調査機能を提供します。

ダウンレベルの Windows クライアント エンドポイントを Defender for endpoint セキュリティ ソリューションにオンボードするには:

- ダウンレベルの Windows クライアントが次のいずれかのオペレーティング システムを実行している場合は、Defender 展開ツールを使用します。

    - Windows 7 SP1 Pro
    - WINDOWS 7 SP1 Enterprise
    - Windows Server 2008 R2 SP1

    Defender デプロイ ツールは、適切な Defender エンドポイント セキュリティ ソリューションをインストールします。 このソリューションの詳細については、「 Defender デプロイ ツールを使用して Defender エンドポイント セキュリティを展開する」を参照してください。 Microsoft Monitoring Agent (MMA) を使用してデバイスが既にオンボードされている場合は、このツールを使用して [アップグレードを実行](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows)できます。
- ダウンレベルの Windows クライアントがWindows 8.1またはWindows 8.1 Proを実行している場合は、Microsoft Monitoring Agent (MMA) をインストールして構成します。

ヒント

デバイスをオンボードした後、検出テストを実行して、サービスに適切にオンボードされていることを確認できます。 詳細については、「 [新しくオンボードされた Defender for Endpoint エンドポイントで検出テストを実行する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)してください。

### Defender 展開ツールを使用して Defender エンドポイント セキュリティを展開する

エンドポイント セキュリティ ソリューションのMicrosoft Defenderは、Windows 7 SP1 および Windows Server 2008 R2 SP1 デバイスで使用できます。 このソリューションは、他のソリューションと比較して、これらのデバイスの高度な保護機能と改善された機能を提供します。 次の表は、ソリューションの現在サポートされている機能の概要を示しています。

| 機能 | 機能 |
| --- | --- |
| 高度なハンティング | Kusto 照会言語を使用してイベント間でハントする |
| パッシブ モードでのウイルス対策 | Microsoft 以外のマルウェア対策ソリューションとの共存を可能にします。 |
| カスタム ファイル インジケーター | ハッシュまたは証明書の情報に基づいてファイルを許可、ブロック、検疫する |
| デバイスとファイルの応答機能 | デバイスの分離、ファイルのブロックと取得、調査パッケージの収集、ウイルス対策スキャンの実行注: その他の応答機能はサポートされていません |
| 次世代の保護 | リアルタイムの動作監視、クラウド配信、定義ベースのマルウェアのブロックと修復を使用したDefender ウイルス対策。 スケジュールされたスキャンと手動でトリガーされたスキャン。注: ネットワーク保護、攻撃面縮小ルール、フォルダー アクセスの制御、および IP および URL インジケーターなどの関連機能はサポートされていません。 |
| オペレーティング システムとソフトウェアの脆弱性評価 | Defender 脆弱性の管理は、Windows とインストールされているソフトウェアの脆弱性に関する分析情報を提供します。注: Windows 7 SP1 および Windows Server 2008 R2 では、次の機能を使用できません。- セキュリティ構成評価- 「再起動が保留中」のエクスペリエンス- Premium 機能: セキュリティ ベースライン評価、ブラウザー拡張機能、証明書、アプリケーションのブロック |
| セキュリティ設定の管理 | Defender ウイルス対策機能に対するポリシーの適用。 使用可能な機能の設定のみが有効になります。 |
| 検知センサー | デバイスのタイムライン、ハンティングで使用し、侵害と攻撃のインジケーターに基づいてアラートを生成するための豊富な検出イベント。 |
| 攻撃の遮断: デバイス/IP を封じ込める | 横移動を利用して攻撃をシャットダウンするための自動攻撃中断。 |
| (自動更新) | マルウェア対策と検出コンポーネントの定期的な更新。 |

このソリューションは、Defender for Endpoint でサポートされているすべての Windows バージョンのオンボードを効率化する軽量の自己更新アプリケーションである Defender [デプロイ ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用してダウンロードしてインストールできます。 デプロイ ツールは前提条件の処理を行い、古いソリューションからの移行を自動化し、複雑なオンボード スクリプト、個別のダウンロード、手動インストールの必要性を排除します。 ツールとその使用方法については、「[Defender 展開ツールを使用して windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)」を参照してください。

### Microsoft Monitoring Agent のインストールと構成 (Windows 8.1のみ)

クライアントが Windows 8.1 または 8.1 Pro を実行している**場合にのみ**、MMA と SCEP 経由でダウンレベルの Windows クライアントをオンボードすることをお勧めします。 その他のすべての Windows オペレーティング システムの場合は、 [Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)を使用します。

#### 開始する前に

最小システム要件を確認するには、次の詳細を確認します。

- [2018 年 2 月の月次更新プログラムのロールアップ](https://support.microsoft.com/servicing/os/windows-7/2018/02/february-13-2018-kb4074598-monthly-rollup)をインストールする - Windows Update カタログからの直接ダウンロード リンクはこちら
- [2019 年 3 月 12 日以降のサービス スタック更新プログラムをインストールする](https://support.microsoft.com/topic/servicing-stack-update-for-windows-7-sp1-and-windows-server-2008-r2-sp1-march-12-2019-b4dc0cff-d4f2-a408-0cb1-cb8e918feeba) - Windows Update カタログからの直接ダウンロード リンク[はこちら](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4490628)
- [カスタマー エクスペリエンスと診断テレメトリの更新プログラムをインストールする](https://support.microsoft.com/servicing/os/windows/2019/11/update-for-customer-experience-and-diagnostic-telemetry)
- [Microsoft .NET Framework 4.5.2 以降を](https://learn.microsoft.com/ja-jp/dotnet/framework/install/guide-for-developers)インストールする

    注:

    .NET 4.5 のインストールでは、インストール後にコンピューターの再起動が必要になる場合があります。
- Azure Log Analytics エージェントの最小システム要件を満たす。 詳細については、「[Log Analytics を使用して環境内のコンピューターからデータを収集する](https://learn.microsoft.com/ja-jp/azure/log-analytics/log-analytics-concept-hybrid#prerequisites)」を参照してください。

#### インストールの手順

1. エージェントセットアップ ファイル ( [Windows 64 ビット エージェント](https://go.microsoft.com/fwlink/?LinkId=828603) または [Windows 32 ビット エージェント) をダウンロードします](https://go.microsoft.com/fwlink/?LinkId=828604)。

    注:

    [MMA エージェントによる SHA-1 サポートの廃止により、MMA エージェント](https://learn.microsoft.com/ja-jp/azure/azure-monitor/agents/agent-windows#sha-2-code-signing-support-requirement)はバージョン 10.20.18029 以降である必要があります。
2. ワークスペース ID を取得します。

    - Defender for Endpoint のナビゲーション ペインで、**[設定] &gt; [デバイス管理] &gt; [オンボーディング]** を選択します。
    - オペレーティング システムを選択します。
    - ワークスペース ID とワークスペース キーをコピーします。
3. ワークスペース ID とワークスペース キーを使用して、エージェントをインストールするには、次のいずれかのインストール方法を選択します。

    - [セットアップを使用してエージェントを手動でインストールします](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-monitor/agents/agent-windows?tabs=setup-wizard#install-the-agent)。

        [**エージェントのセットアップ オプション]** ページで、[**エージェントを Log Analytics (OMS) Azureに接続する]** を選択します。
    - [コマンド ラインを使用してエージェントをインストールします](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-monitor/agents/agent-windows?tabs=command-line#install-the-agent)。
    - [スクリプトを使用してエージェントを構成](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-monitor/agents/agent-windows?tabs=azure-automation#install-the-agent)します。

    注:

    [米国政府機関のお客様](https://learn.microsoft.com/ja-jp/defender-endpoint/gov)の場合は、[Azure クラウド] で、セットアップ ウィザードを使用する場合、またはコマンド ラインまたはスクリプトを使用する場合は 、[OPINSIGHTS\_WORKSPACE\_AZURE\_CLOUD\_TYPE] パラメーターを 1 に設定する場合は、[Azure 米国政府機関] を選択する必要があります。
4. プロキシを使用してインターネットに接続する場合は、「プロキシとインターネット接続の設定を構成する」セクションを参照してください。

完了すると、オンボードされたエンドポイントがポータルに 1 時間以内に表示されます。

#### System Center Endpoint Protection クライアントの構成と更新

Defender for Endpoint は、System Center Endpoint Protectionと統合して、マルウェア検出を可視化し、悪意のある可能性のあるファイルや疑わしいマルウェアを禁止することで、organization内の攻撃の伝達を停止します。

この統合を有効にするには、次の手順が必要です。

- [Endpoint Protection クライアント用の 2017 年 1 月のマルウェア対策プラットフォーム更新プログラムを](https://support.microsoft.com/servicing/management-tools/configuration-manager/update/2020/08/january-2017-anti-malware-platform-update-for-endpoint-protection-clients)インストールする
- SCEP クライアント Cloud Protection Service メンバーシップを **[詳細設定** ] に構成する
- Microsoft Defender ウイルス対策クラウドへの接続を許可するようにネットワークを構成します。 詳細については、「[Microsoft Defender ウイルス対策のネットワーク接続を構成して検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)」を参照してください。

#### プロキシとインターネット接続の設定を構成する

サーバーでプロキシを使用して Defender for Endpoint と通信する必要がある場合は、次のいずれかの方法を使用して、プロキシ サーバーを使用するように MMA を構成します。

- [プロキシ サーバーを使用するように MMA を構成する](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-monitor/agents/agent-windows?tabs=setup-wizard#install-the-agent)
- [すべての接続にプロキシ サーバーを使用するように Windows を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)

プロキシまたはファイアウォールが使用されている場合は、サーバーが SSL インターセプトなしで、すべてのMicrosoft Defender for Endpoint サービス URL に直接アクセスできることを確認します。 詳細については、「[Microsoft Defender for Endpoint サービス URL へのアクセスを有効にする」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server)。 SSL インターセプトを使用すると、システムが Defender for Endpoint サービスと通信できなくなります。

完了すると、オンボードされた Windows サーバーがポータルに 1 時間以内に表示されます。

#### オフボード エンドポイント

サービスから Windows エンドポイントをオフボードするには、次の 2 つのオプションがあります。

- MMA エージェントをアンインストールする
- Defender for Endpoint ワークスペースの構成を削除する

注:

オフボードにより、Windows エンドポイントはポータルへのセンサー データの送信を停止しますが、エンドポイントからのデータ (以前のアラートへの参照を含む) は最大 6 か月間保持されます。

##### オプション 1: MMA エージェントをアンインストールする

Windows エンドポイントをオフボードするには、MMA エージェントをアンインストールするか、Defender for Endpoint ワークスペースへの報告対象から切り離します。 エージェントのオフボード後、エンドポイントはセンサー データを Defender for Endpoint に送信しなくなります。 詳細については、「 [エージェントを無効にするには](https://learn.microsoft.com/ja-jp/azure/log-analytics/log-analytics-windows-agents#to-disable-an-agent)」を参照してください。

##### オプション 2: Defender for Endpoint ワークスペース構成を削除する

次のいずれかの方法を使用できます。

- MMA エージェントから Defender for Endpoint ワークスペース構成を削除する
- PowerShell コマンドを実行して構成を削除する

##### MMA エージェントから Defender for Endpoint ワークスペース構成を削除する

1. **[Microsoft Monitoring Agent Properties]\(Microsoft 監視エージェントのプロパティ**\) で、[**Azure Log Analytics (OMS)** タブを選択します。
2. [Defender for Endpoint] ワークスペースを選択し、[削除] を選択 **します**。

    [Image: [ワークスペース] ペインのスクリーンショット。]

##### PowerShell コマンドを実行して構成を削除する

1. ワークスペース ID を取得します。

    1. ナビゲーション ウィンドウで、[**設定]**&gt;**[オンボーディング**] を選択します。
    2. 関連するオペレーティング システムを選択し、ワークスペース ID を取得します。
2. 管理者特権の PowerShell を開き、次のコマンドを実行します。 取得したワークスペース ID を使用し、 `WorkspaceID`を置き換えます。

    ```powershell
    $AgentCfg = New-Object -ComObject AgentConfigManager.MgmtSvcCfg
    
    # Remove OMS Workspace
    $AgentCfg.RemoveCloudWorkspace("WorkspaceID")
    
    # Reload the configuration and apply changes
    $AgentCfg.ReloadConfiguration()
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboard-server"} -->
## サーバーを Microsoft Defender にオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server
- Summary: 自動または手動のエンドポイント展開を選択し、サーバーオンボーディングを確認してください。

このガイドを参考にして、新しいサーバーの準備と導入を行ってください。 Defender for Endpointは、ポスチャー管理、脅威保護、エンドポイント検知・対応、Defender for Serversとの統合などの機能により、貴組織のサーバー保護を支援します。

すでにDefender for Endpointを実行しているサーバーについては、「[既存のデプロイメント」](https://learn.microsoft.com/ja-jp/defender-endpoint/azure-server-integration#servers-already-running-defender-for-endpoint)をご覧ください。 これらのサーバーでは、既存の Defender for Endpoint による保護を維持するために、オンボーディング、再インストール、または移行を行う必要はありません。

ヒント

環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの [Security Analyzer 自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268615)にアクセスできます。

### 展開方法を選択する

| Server | Method |
| --- | --- |
| 有効なサブスクリプション内のサポート対象 Azure VM または Azure Arc 対応サーバー | 自動オンボーディング |
| エンドポイント展開ツールで管理するサーバー | 手動展開 |
| サーバーはすでに Defender for Endpoint に情報を送信しています | [デプロイの変更は不要です](https://learn.microsoft.com/ja-jp/defender-endpoint/azure-server-integration#servers-already-running-defender-for-endpoint) |

### Prerequisites

- [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements) の最低要件と [接続要件](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity) を満たしてください。
- 自動または手動の導入前に、ウイルス対策ソフトの[共存](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)や、他のウイルス対策ソフトがインストールされている場合の[Windows Serverのパッシブモード要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#windows-server-and-passive-mode)を確認してください。
- デプロイ方法で必要な権限を確認してください。
- 既存のエージェントと展開ポリシーを特定し、競合する割り当てを避けましょう。

#### ロールアウトを準備する

- 対象サーバー、オペレーティングシステム、責任ある所有者、必要な保護機能を記録してください。
- 変更の実施期間、および必要に応じてエンドポイント ソフトウェアを[オフボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)または再インストールする方法について合意しておきます。
- パイロット運用に対応している手法については、代表的なサーバーから開始してください。 オンボーディング チェックと[アクセスチェック](https://learn.microsoft.com/ja-jp/defender-endpoint/azure-server-integration#verify-rbac-and-server-access)が完了したら、展開してください。

ダイレクトオンボーディングを選ぶ前に、 [そのテナント全体の範囲](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint#who-is-affected)をよくご確認ください。 ダイレクトオンボーディングをパイロットグループに限定することはできません。

### サーバー プラン

Defender for Endpoint にサーバーをオンボードするには、 [サーバー ライセンス](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance#microsoft-defender-for-endpoint) が必要です。 次のオプションから選択できます。

- [Microsoft Defender for Servers Plan 1 または Plan 2](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview)（Defender for Cloud の一部として提供される）オファー
- サーバー向け Microsoft Defender for Endpoint
- [Microsoft Defender for Business servers](https://learn.microsoft.com/ja-jp/defender-business/get-defender-business#how-to-get-microsoft-defender-for-business-servers) (中小企業のみ)

ヒント

ほとんどの組織において、MicrosoftはMicrosoft Defender [for](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview) Cloudの一部として、**Microsoft Defender for Servers Plan 2**を通じたオンボーディングサーバーを推奨しています。 プラン2には、Defender for Endpointのサーバー保護およびサーバーワークロード特有の機能が含まれます:

- エージェントレスマシンによる脆弱性、マルウェア、秘密のスキャン
- ファイルの整合性の監視
- ジャストインタイム仮想マシンアクセス
- 規制遵守評価
- プレミアム Microsoft Defender 脆弱性の管理 機能
- Microsoft Cloudセキュリティベンチマークに基づくオペレーティングシステム構成評価
- 保護されたマシンごとに1日あたり500MBのデータ取り込み効果があります

Defender for Cloudは、対応するAzure仮想マシンやAzure Arc対応マシンに自動的にDefender for Endpoint拡張機能をオンボーディングするため、各マシンごとのオンボーディングスクリプトは不要です。 機能比較については、[Defender for Serversプランの特徴](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview#plan-protection-features)をご覧ください。

もしあなたの組織がDefender for Cloudを使っていない場合は、スタンドアロンのMicrosoft Defender for Endpoint for serversやMicrosoft Defender for Business serversライセンスが代替手段となります。

### サーバーのMicrosoft Defenderとの統合

Defender for Endpoint は、 [Defender for Servers (Defender for](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-servers-overview) Cloud 内) とシームレスに統合されます。 サブスクリプションに Defender for Servers プラン 1 またはプラン 2 が含まれている場合は、次のことができます。

- サーバーを自動的にオンボードする
- Defender for Cloud によって監視されているサーバーが、Microsoft Defender ポータルのデバイス インベントリに表示されるようにする
- Defender for Cloud のお客様として詳細な調査を行う

留意すべき点を次に示します。

- Defender for Cloud を使用してサーバーを監視すると、Defender for Endpoint テナントが自動的に作成されます。 Defender for Endpoint によって収集されたデータは、プロビジョニング中に識別されるテナントの地理的な場所に格納されます。
- Defender for Cloud を使用する前に Defender for Endpoint を使用する場合、後で Defender for Cloud と統合した場合でも、テナントの作成時に指定した場所にデータが格納されます。
- 構成後、データが格納されている場所を変更することはできません。 データを別の場所に移動するには、 [サポートに問い合わせて](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support) テナントをリセットします。
- このインテグレーションを使用するサーバー エンドポイントの監視は、現在、Office 365 GCC のお客様にはご利用いただけません。
- Defender for Cloud を介してオンボードされたLinuxサーバーには、[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#microsoft-defender-antivirus-and-non-microsoft-antivirusantimalware-solutions)で Microsoft Defender ウイルス対策を実行するように初期構成が設定されています。 Linux サーバーに Defender for Endpoint を展開する方法については、「Linux[でのMicrosoft Defender for Endpointの前提条件」](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)を参照してください。

詳細については、「 [Defender for Endpoint と Defender for Cloud の統合を使用してエンドポイントを保護する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/integration-defender-for-endpoint)」を参照してください。

### 自動でオンボーディング

1. Azure VMまたはAzure Arcリソースを含むサブスクリプションで[Defender for Serversを有効にしてください](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/tutorial-enable-servers-plan)。
2. [Defender for Endpointの統合設定と前提条件](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/enable-defender-for-endpoint)を確認してください。
3. 展開が完了するまで待ち、その後 オンボーディングチェックを行います。

### Microsoft 以外のウイルス対策/マルウェア対策ソリューションの重要な情報

Microsoft 以外のマルウェア対策ソリューションを使用する場合は、パッシブ モードでMicrosoft Defenderウイルス対策を実行する必要があります。 インストールおよびオンボード プロセス中にパッシブ モードを設定してください。 詳細については、「[Windows Serverおよびパッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#windows-server-and-passive-mode)」を参照してください。

重要

McAfee Endpoint Security または VirusScan Enterprise を実行しているサーバーに Defender for Endpoint をインストールする場合は、Microsoft Defenderウイルス対策が削除または無効になっていないことを確認するために、McAfee プラットフォームのバージョンを更新する必要がある場合があります。 必要な特定のバージョン番号の詳細については、 [McAfee サポート技術情報の記事](https://kcm.trellix.com/corporate/index?page=content&amp;id=KB88214)を参照してください。

### Defender for Endpointを手動でデプロイしてください

サーバーや管理のアプローチに合った展開方法を選びましょう。 必要なインストールやオンボーディングパッケージのダウンロードを含め、以下の表にリンクされた手順に従ってデプロイを完了してください。

| オペレーティング システム | 展開方法 |
| --- | --- |
| Windows Server 2012 R2 以降、Windows Server バージョン 1803、Azure Stack HCI OS バージョン 23H2 以降 | [ローカル スクリプト](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script) (オンボード パッケージを使用)[Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/defender-advanced-threat-protection)[グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp)[VDI スクリプト](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi)Windows Server 2016および 2012 R2 用の最新の統合ソリューション |
| Linux | [インストーラースクリプトベースのデプロイメント](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)[Ansible ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-ansible)[Chefベースのデプロイメント](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef)[Puppet ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-puppet)[SaltStackベースのデプロイメント](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-saltack)[手動デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually) (ローカル スクリプトを使用)[LINUX for SAP での Defender for Endpoint のデプロイ ガイダンス](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap) |

#### Windows Server バージョン 1803、Windows Server 2019 以降、Azure Stack HCI OS のオンボード

1. [Defender for Endpointの最低要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を確認してください。
2. デプロイ方法の選択を使用して、サーバーに適したオンボーディング方法を選択してください。
3. Defender for Endpoint を手動でデプロイする場合は、選択した方法については Defender for Endpoint を手動でデプロイする を参照してください。
4. 展開後に オンボーディングチェック を完了してください。

#### Windows Server 2016 と Windows Server 2012 R2 をオンボードする

1. [Defender for Endpointの最低要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)とWindows Server 2016およびWindows Server 2012 R2の前提条件を確認してください。
2. デプロイ方法の選択を使用して、サーバーに適したオンボーディング方法を選択してください。
3. Defender for Endpoint を手動でデプロイする場合は、選択した方法については Defender for Endpoint を手動でデプロイする を参照してください。
4. 展開後に オンボーディングチェック を完了してください。

注:

Windows Server 2016およびWindows Server 2012 R2のインストールパッケージは毎月更新されています。 展開方法でインストールパッケージが必要な場合は、展開前に最新のパッケージをダウンロードしてください。 インストール後に更新するには、インストーラー パッケージをもう一度実行する必要はありません。 その場合、インストーラーからオフボードを求められます。これは、アンインストールにはオフボードが必須であるためです。 「Windows Server 2012 R2 および 2016 の Defender for Endpoint のパッケージを更新する」を参照してください。

以前のMicrosoft Monitoring Agent(MMA)ベースのソリューションから移行する場合は、「[Microsoft Monitoring Agentからモダン統合ソリューションへのサーバー移行](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration)」を参照してください。

##### Windows Server 2016 と 2012 R2 の前提条件

- 利用可能な最新のサービス スタック更新プログラム (SSU) と最新の累積的な更新プログラム (LCU) をサーバーにインストールすることをお勧めします。
- 2021 年 9 月 14 日以降の SSU をインストールする必要があります。
- 2018 年 9 月 20 日以降の LCU をインストールする必要があります。
- Microsoft Defenderウイルス対策機能を有効にし、最新の状態であることを確認します。 Windows ServerでDefender ウイルス対策を有効にする方法の詳細については、「Windows ServerでDefender ウイルス対策を[無効にした場合は再度有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-update-mdav-to-latest-ws#re-enable-microsoft-defender-antivirus-on-windows-server-if-it-was-disabled)」と「Windows Server[でDefender ウイルス対策を再度有効にする」を参照してください。アンインストールされた場合。](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-update-mdav-to-latest-ws#re-enable-microsoft-defender-antivirus-on-windows-server-if-it-was-uninstalled)
- Windows Updateを使用して、最新のプラットフォーム バージョンをダウンロードしてインストールします。 または、[Microsoft Update カタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623) もしくは [MMPC](https://go.microsoft.com/fwlink/?linkid=870379&amp;arch=x64) から手動で更新プログラム パッケージをダウンロードします。
- Windows Server 2016では、Microsoft Defenderウイルス対策を機能としてインストールし、インストール前に完全に更新する必要があります。

##### Windows Server 2016 または Windows Server 2012 R2 のパッケージを更新する

Defender for Endpoint コンポーネントの定期的な製品の機能強化と修正プログラムを受け取るために、[Windows Update KB5005292](https://go.microsoft.com/fwlink/?linkid=2168277)が適用または承認されていることを確認します。 さらに、保護コンポーネントを最新の状態に保つには、「[Microsoft Defender ウイルス対策更新プログラムの管理とベースラインの適用](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)」 を参照してください。

Windows Server Update Services (WSUS) または [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/core/understand/introduction) を使用している場合、この新しい "EDR センサー向け Microsoft Defender for Endpoint 更新プログラム" は、"Microsoft Defender for Endpoint" カテゴリで利用できます。

#### Windows Server 2016とWindows Server 2012 R2 用の最新の統合ソリューションの機能

Windows Server 2016 および Windows Server 2012 R2 をオンボードする以前の実装 (2022 年 4 月以前) では、Microsoft Monitoring Agent (MMA) を使用する必要がありました。 最新の統合ソリューション パッケージを使用すると、依存関係とインストール手順を削除することで、サーバーのオンボードが容易になります。 また、大幅に拡張された機能セットも提供されます。 詳細については、次のリソースを参照してください。

- [以前の MMA ベースのMicrosoft Defender for Endpoint ソリューションからのサーバー移行シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration)
- [Tech Community ブログ: Windows Server 2012 R2 と 2016 の防御](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/defending-windows-server-2012-r2-and-2016/ba-p/2783292)

オンボードしているサーバーに応じて、統合ソリューションによって Defender for Endpoint または EDR センサーがサーバーにインストールされます。 次の表は、インストールされているコンポーネントと、既定で組み込まれているコンポーネントを示しています。

| サーバーのバージョン | Microsoft Defender ウイルス対策 | EDR センサー |
| --- | --- | --- |
| Windows Server 2012 R2 | [Image: はい] | [Image: はい] |
| Windows Server 2016 | 組み込み | [Image: はい] |
| Windows Server 2019 以降 | 組み込み | 組み込み |

##### 最新の統合ソリューションの既知の問題と制限事項

R2 のWindows Server 2016とWindows Server 2012には、次の点が適用されます。

- 新しいインストールを実行する前に、常にMicrosoft Defender ポータル (https://security.microsoft.com) から最新のインストーラー パッケージをダウンロードし、前提条件が満たされていることを確認します。 インストール後は、「Windows Server 2012 R2 および 2016 の Defender for Endpoint のパッケージを更新する」セクションで説明されているコンポーネント更新プログラムを使用して定期的に更新してください。
- オペレーティング システムの更新プログラムでは、サービスのインストールがタイムアウトするため、ディスクの速度が低下しているマシンでのインストールの問題が発生する可能性があります。 メッセージ `Couldn't find c:\program files\windows defender\mpasdesc.dll, - 310 WinDefend`でインストールが失敗します。 必要に応じて、失敗したインストールをクリアするには、最新のインストール パッケージと最新の [install.ps1](https://github.com/microsoft/mdefordownlevelserver) スクリプトを使用します。
- Windows Server 2016 および Windows Server 2012 R2 のユーザー インターフェイスでは、基本的な操作のみが許可されます。 デバイスの操作をローカルで実行するには、「 [PowerShell、WMI、および MPCmdRun.exeを使用して Defender for Endpoint を管理](https://learn.microsoft.com/ja-jp/defender-endpoint/preferences-setup)する」を参照してください。 その結果、ユーザーが決定を下すか、特定のタスクを実行するように求められる場所など、ユーザーの操作に特に依存する機能が期待どおりに機能しない可能性があります。 保護機能に影響を与える可能性があるため、ユーザー インターフェイスを無効にするか、有効にしないか、マネージド サーバーでユーザー操作を必要としないことをお勧めします。
- すべての攻撃面の縮小ルールがすべてのオペレーティング システムに適用されるわけではありません。 [「攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)」を参照してください。
- オペレーティング システムのアップグレードは、Windows 10 と 11、および Windows Server 2019 以降でサポートされます。 これらのバージョンには、必要な Defender for Endpoint コンポーネントが含まれます。 Windows Server 2016以前の場合は、OS をアップグレードする前に Defender for Endpoint からオフボードし、Defender for Endpoint をアンインストールする必要があります。
- Microsoft Configuration Managerを使用して新しいソリューションを自動的にデプロイしてオンボードするには、[バージョン 2207 以降](https://learn.microsoft.com/ja-jp/intune/configmgr/core/plan-design/changes/whats-new-in-version-2207#improved-microsoft-defender-for-endpoint-mde-onboarding-for-windows-server-2012-r2-and-windows-server-2016)である必要があります。 修正プログラムロールアップを使用してバージョン 2107 を使用して構成および展開することはできますが、これには追加の展開手順が必要です。 詳細については[、「Microsoft Configuration Manager移行シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration#microsoft-endpoint-configuration-manager-migration-scenarios)」を参照してください。

### Linux サーバーをオンボードする

Linuxを実行しているサーバーをオンボードするには、次の手順に従います。

1. Linuxの[Microsoft Defender for Endpointの前提条件を](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)確認してください。
2. デプロイ方法を選択します。 特定の環境に応じて、いくつかのオプションから選択できます。

    - [インストーラー スクリプト ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-installer-script)
    - [Ansible ベースの展開](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-ansible)
    - [Chef ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-deploy-defender-for-endpoint-with-chef)
    - [Puppet ベースのデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-puppet)
    - [Saltstack を使用したデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-saltack)
    - [手動デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-manually) (ローカル スクリプトを使用)
    - [Defender for Cloud を使用した直接オンボード](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)
    - [Defender for Endpoint を使用して、Azure以外のマシンを Microsoft Defender for Cloud に接続する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-machines)
    - [LINUX for SAP での Defender for Endpoint のデプロイ ガイダンス](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-deployment-on-sap)
3. 機能を設定する。 「[LinuxのMicrosoft Defender for Endpointでセキュリティ設定を構成する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)してください。

### ダイレクト オンボードを使用して、Azure 以外のサーバーを関連付ける

手動オンボーディングのオンプレミスサーバーがDefender for Serversカバレッジを必要とする場合は、[ダイレクトオンボーディング](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint)に従ってください。 有効化する前に [、誰が影響を受けるか](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/onboard-machines-with-defender-for-endpoint#who-is-affected) を確認してください。

既存のDefender for Endpointの展開の稼働を継続するためだけに、直接オンボーディングが必要なわけではありません。

### オンボーディングを確認する

1. 選択した方法の指示を使って、ローカル エージェントの正常性を確認してください。
2. Microsoft Defenderデバイスインベントリでサーバーを見つけてください。 その識別、センサーの健康状態、最近の活動を確認してください。
3. 承認された [検知テスト](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test) を実行し、アラートが届いたことを確認します。
4. Defender for Serversが必要な場合は、Defender for Cloudでプランとサブスクリプションの関連付けを確認してください。

    注:

    Microsoft Defenderウイルス対策の実行は必要ありませんが、推奨されます。 別のウイルス対策ベンダー製品が主要なエンドポイント保護ソリューションである場合は、パッシブ モードで Defender ウイルス対策を実行できます。 パッシブ モードがオンになっていることを確認できるのは、Defender for Endpoint センサー (SENSE) が実行されていることを確認した後のみです。
5. Microsoft Defenderウイルス対策がアクティブ モードでインストールされている必要があるデバイスWindows Serverで、次のコマンドを実行します。

    ```cmd
    sc.exe query Windefend
    ```

    結果が "指定されたサービスがインストール済みサービスとして存在しない" 場合は、ウイルス対策Microsoft Defenderインストールする必要があります。
6. 次のコマンドを実行して、Defender for Endpoint が実行されていることを確認します。

    ```cmd
    sc.exe query sense
    ```

    結果には、実行中が表示されます。 オンボーディングで問題が発生した場合は、「[オンボードのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding)」 を参照してください。

### Windows サーバーの登録解除

自動Azureオフボーディング、手動エンドポイントオフボーディング、そして別々のソフトウェア削除チェックについては、[Microsoft Defender からサーバーをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)を参照してください。

Windowsクライアントデバイスで利用可能なのと同じ方法を使って、手動でWindowsサーバーをオフボードできます:

- [構成マネージャーを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-sccm#offboard-devices-using-configuration-manager)
- [モバイル デバイス管理ツールを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm#offboard-devices-using-mobile-device-management-tools)
- [グループ ポリシーを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#offboard-devices-using-group-policy)
- [ローカル スクリプトを使用してデバイスをオフボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script#offboard-devices-using-a-local-script)

オフボード後、Windows Server 2016と R2 Windows Server 2012統合ソリューション パッケージのアンインストールに進むことができます。 以前のバージョンのWindows Serverでは、サービスから Windows サーバーをオフボードするには、次の 2 つのオプションがあります。

- MMA エージェントをアンインストールする
- Defender for Endpoint ワークスペースの構成を削除する

注:

他の Windows Server バージョン向けのこれらのオフボード手順は、MMA を必要とする以前の Defender for Endpoint for Windows Server 2016 および Windows Server 2012 R2 を実行している場合にも適用されます。 新しい統合ソリューションに移行する手順については、「 [Defender for Endpoint のサーバー移行シナリオ」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboard-windows-multi-session-device"} -->
## Azure Virtual Desktop で Windows デバイスを登録する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-windows-multi-session-device
- Summary: Azure Virtual Desktop での Defender for Endpoint への Windows デバイスのオンボードについて説明します

6 分で読めます

Microsoft Defender for Endpointでは、VDI セッションと Azure Virtual Desktop セッションの両方の監視がサポートされています。 organizationのニーズに応じて、VDI または Azure Virtual Desktop セッションを実装して、従業員が管理されていないデバイス、リモートの場所、または同様のシナリオから企業データやアプリにアクセスできるようにする必要がある場合があります。 Microsoft Defender for Endpointを使用すると、これらの仮想マシンで異常なアクティビティを監視できます。

注:

Defender 展開ツールを使用して、Windows および Linux デバイスに Defender エンドポイント セキュリティを展開できます。 このツールは、デプロイ プロセスを合理化する軽量で自己更新型のアプリケーションです。 詳細については、「[Defender 展開ツールを使用して Windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」および「Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)[(プレビュー)を使用してLinux デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)を参照してください。

### 開始する前に

[非永続的 VDI に関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi#onboarding-non-persistent-virtual-desktop-infrastructure-vdi-devices)について理解します。 [Azure Virtual Desktop](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/overview) では非永続化オプションは提供されませんが、新しいホストのプロビジョニングやマシンの再デプロイに使用できるゴールデン Windows イメージを使用する方法が提供されます。 これにより、環境の変動が増加するため、Microsoft Defender for Endpoint ポータルで作成および管理されるエントリに影響を与え、セキュリティ アナリストの可視性が低下する可能性があります。

注:

オンボーディング方法の選択に応じて、デバイスは Microsoft Defender for Endpoint ポータルに次のいずれかとして表示されます。

- 仮想デスクトップごとに 1 つのエントリ
- 仮想デスクトップごとに複数のエントリ

Microsoft では、Azure Virtual Desktop を仮想デスクトップごとに 1 つのエントリとしてオンボードすることをお勧めします。 これにより、Microsoft Defender for Endpoint ポータルでの調査エクスペリエンスが、コンピューター名に基づいて 1 台のデバイスのコンテキストで表示されます。 AVD ホストを頻繁に削除および再デプロイする組織では、同じコンピューターの複数のオブジェクトがMicrosoft Defender for Endpoint ポータルで作成されるのを防ぐため、この方法の使用を強くお勧めします。 これは、インシデントを調査するときに混乱を招く可能性があります。 テスト環境や、変動の少ない環境では、別の方法を選択することもできます。 仮想デスクトップごとに 1 つのエントリを使用する方法を使用する場合は、仮想デスクトップをオフボードする必要はありません。

Microsoft では、Microsoft Defender for Endpoint オンボード スクリプトを AVD ゴールデン イメージに追加することをお勧めします。 これにより、このオンボード スクリプトが最初の起動時にすぐに実行されることを確認できます。 これは、AVD ゴールデン イメージからプロビジョニングされたすべての AVD マシンで、最初の起動時にスタートアップ スクリプトとして実行されます。 ただし、いずれかのギャラリー イメージを変更せずに使用している場合は、スクリプトを共有の場所に配置し、ローカルまたはドメイン グループ ポリシーから呼び出します。

注

AVD ゴールデン イメージ上に VDI オンボード スタートアップ スクリプトを配置して構成することで、そのスクリプトは AVD の起動時に実行されるスタートアップ スクリプトとして構成されます。 実際の AVD ゴールデン イメージをオンボードすることは **お勧めしません**。 もう 1 つの考慮事項は、スクリプトの実行に使用されるメソッドです。 スタートアップ/プロビジョニング プロセスの早い段階で実行して、マシンがセッションを受信できる時間と、サービスへのデバイス オンボードまでの時間を短縮する必要があります。 以下のシナリオ 1 と 2 では、この点を考慮しています。

#### シナリオ

AVD ホスト マシンをオンボードするには、いくつかの方法があります。

- 起動時に、ゴールデンイメージ内 (または共有場所から) でスクリプトを実行します。
- 管理ツールを使用してスクリプトを実行します。
- [Microsoft Defender for Cloud との統合](https://learn.microsoft.com/ja-jp/defender-endpoint/azure-server-integration)を通じて

##### *シナリオ 1: ローカルグループポリシーの使用*

このシナリオでは、スクリプトをゴールデン イメージに配置し、ローカル グループ ポリシーを使用してブート プロセスの早い段階で実行する必要があります。

[「非永続的仮想デスクトップ インフラストラクチャ (VDI) デバイスのオンボード」](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi)の手順を使用します。

各デバイスにつき 1 つのエントリーを作成する手順に従ってください

##### *シナリオ 2: ドメイングループポリシーの使用*

このシナリオでは、中央に配置されたスクリプトを使用し、ドメイン ベースのグループ ポリシーを使用して実行します。 また、スクリプトをゴールデン イメージに配置し、同じ方法で実行することもできます。

###### Microsoft Defender ポータルから WindowsDefenderATPOnboardingPackage.zip ファイルをダウンロードする

1. VDI 構成パッケージ .zip ファイルを開きます (WindowsDefenderATPOnboardingPackage.zip)

    1. Microsoft Defender ポータルのナビゲーション ペインで、**設定**&gt;**エンドポイント**&gt;**オンボーディング** (**デバイス管理**の配下) を選択します。
    2. オペレーティング システムとして [Windows 10] または [Windows 11] を選択します。
    3. [ **デプロイ方法** ] フィールドで、非永続的エンドポイントの VDI オンボード スクリプトを選択します。
    4. [ **パッケージのダウンロード** ] をクリックし、.zip ファイルを保存します。
2. デバイスからアクセスできる共有の読み取り専用の場所に、.zip ファイルの内容を抽出します。 **OptionalParamsPolicy** という名前のフォルダーと、**WindowsDefenderATPOnboardingScript.cmd** および **Onboard-NonPersistentMachine.ps1** というファイルがあるはずです。

###### グループ ポリシー 管理コンソールを使用して、仮想マシンの起動時にスクリプトを実行する

1. グループ ポリシー管理コンソール (GPMC) を開き、構成するグループ ポリシー オブジェクト (GPO) を右クリックし、**［編集］** をクリックします。
2. グループ ポリシー管理エディターで、**コンピューターの構成**&gt;**基本設定**&gt;**コントロール パネルの設定**に移動します。
3. **スケジュールされたタスク**を右クリックし、**新規**をクリックしてから、**即時タスク**をクリックします (Windows 7 以降)。
4. 開いた [タスク] ウィンドウで、[ **全般** ] タブに移動します。[ **セキュリティ オプション** ] の [ **ユーザーまたはグループの変更** ] をクリックし、「SYSTEM」と入力します。 [ **名前の確認** ] をクリックし、[OK] をクリックします。 NT AUTHORITY\SYSTEM は、タスクを実行するユーザー アカウントとして表示されます。
5. **［ユーザーがログオンしているかどうかに関係なく実行する］** を選択し、**［最高の権限で実行する］** チェックボックスをオンにします。
6. [ **アクション** ] タブに移動し、[ **新規**] をクリックします。 [アクション] フィールドで **[プログラムの開始]** が選択されていることを確認します。 次のように入力します。 `Action = "Start a program"`

    `Program/Script = C:\WINDOWS\system32\WindowsPowerShell\v1.0\powershell.exe`

    `Add Arguments (optional) = -ExecutionPolicy Bypass -command "& \\Path\To\Onboard-NonPersistentMachine.ps1"`

    次に、**OK** を選択し、開いている GPMC ウィンドウを閉じます。

##### *シナリオ3:管理ツールを使ったオンボーディング*

管理ツールを使用してマシンを管理する場合は、Microsoft Configuration Managerを使用してデバイスをオンボードできます。

詳細については、「[Configuration Managerを使用した Windows デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-sccm)」を参照してください。

注:

[攻撃面縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)を使用する予定の場合は、[PSExec および WMI コマンドルールから生成されたプロセスの作成をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands)するルールを使用しないでください。 Configuration Manager クライアントは WMI に大きく依存しています。

デバイスのオンボード後、検出テストを実行して、デバイスがサービスに適切にオンボードされていることを確認できます。 詳細については、「[新しくオンボードされた Microsoft Defender for Endpoint デバイスで検出テストを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)」 を参照してください。

##### ゴールデン イメージを構築するときにマシンにタグを付ける

オンボードの一環として、Microsoft Security Center で AVD マシンをより簡単に区別するようにマシン タグを設定することを検討してください。 詳細については、「 [レジストリ キー値を設定してデバイス タグを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags#create-tags)」を参照してください。

##### その他の推奨構成設定

ゴールデン イメージをビルドするときは、初期保護設定も構成できます。 詳細については、「 [その他の推奨構成設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp#other-recommended-configuration-settings)」を参照してください。

また、FSlogix ユーザー プロファイルを使用している場合は、「 [FSLogix ウイルス対策の除外](https://learn.microsoft.com/ja-jp/fslogix/overview-prerequisites#configure-antivirus-file-and-folder-exclusions)」で説明されているガイダンスに従うことをお勧めします。

##### ライセンスの要件

Windows Enterprise と Microsoft Defender for Endpoint のマルチセッションを使用する場合、Azure Virtual Desktop 仮想マシンにアクセスするすべてのユーザーは、以下のいずれかのライセンスでカバーされている必要があります:

- プラン 1 またはプラン 2 のMicrosoft Defender for Endpoint (ユーザーごと)
- Windows エンタープライズ E3
- Windows Enterprise E5
- Microsoft 365 E3
- Microsoft Defender スイート
- Microsoft 365 E5

Microsoft Defender for Endpointのライセンス要件については、「[ライセンス要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

##### 関連リンク

[PowerShell を使用して Defender for Endpoint の除外を追加する](https://learn.microsoft.com/ja-jp/azure/architecture/example-scenario/wvd/windows-virtual-desktop-fslogix#add-exclusions-for-microsoft-defender-for-cloud-by-using-powershell)

[FSLogixアンチマルウェアの除外](https://learn.microsoft.com/ja-jp/fslogix/overview-prerequisites#configure-antivirus-file-and-folder-exclusions)

[リモートデスクトップまたは仮想デスクトップインフラストラクチャ環境で Microsoft Defender Antivirus を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-vdi-microsoft-defender-antivirus)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboarding"} -->
## デバイスを Microsoft Defender for Endpoint にオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding
- Summary: エンドポイントをサービスにオンボードする方法Microsoft Defender for Endpoint説明します。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### サポートされている管理ツールのいずれかを使用してデバイスをオンボードする

使用するデプロイ ツールは、エンドポイントをサービスにオンボードする方法に影響します。 選択した [デプロイ方法](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy#step-2-select-your-deployment-method)を参照してください。

Microsoft Defender ポータルでデバイスをオンボードする場合は、次の手順に従います。

1. [Defender for Endpoint の最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を確認してください。
2. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**System**&gt;**Settings**&gt;**Endpoints**] に移動し、[**デバイス管理**] で [**オンボード**] を選択します。

    [Image: Defender for Endpoint のMicrosoft Defender ポータルでのデバイスのオンボードを示すスクリーンショット。]
3. [ **オンボーディング プロセスを開始するオペレーティング システムの**選択] で、デバイスのオペレーティング システムを選択します。
4. [**接続の種類**] で、[**合理化]** または **[Standard**] を選択します。 ( [合理化された接続の前提条件に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#prerequisites)参照してください)。
5. [ **デプロイ方法]** で、オプションを選択します。 次に、オンボード パッケージ (および必要に応じてインストール パッケージ) をダウンロードします。 詳細については、次の記事を参照してください。

    - [Windows または macOS を実行しているクライアント デバイスをMicrosoft Defender for Endpointにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)
    - [Microsoft Defender for Endpointのオンボード エクスペリエンスを使用してサーバーをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)

### ビデオ: デバイスのオンボード

次のビデオでは、オンボード プロセスとさまざまなツールと方法の概要を示します。

### リングベースのアプローチを使用してデプロイする

#### 新しいデプロイ

リング ベースのアプローチは、オンボードする一連のエンドポイントを識別し、特定の条件が満たされていることを確認してから、より大きな一連のデバイスにサービスをデプロイする方法です。 各リングの終了条件を定義し、次のリングに進む前にそれらが満たされていることを確認できます。 リングベースのデプロイを採用すると、サービスのロールアウト中に発生する可能性のある潜在的な問題を減らすことができます。

次の表に、使用できるデプロイ リングの例を示します。

| 展開リング | 説明 |
| --- | --- |
| 評価 | リング 1: テストのためにサービスにオンボードする 50 台のデバイスを特定します。 |
| パイロット | リング 2: 運用環境で次の 50 から 100 個のエンドポイントを特定してオンボードします。 Microsoft Defender for Endpointでは、サービスにオンボードできるさまざまなエンドポイントがサポートされています。 詳細については、「 [デプロイ方法の選択](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy#step-2-select-your-deployment-method)」を参照してください。 |
| 完全な展開 | リング 3: サービスを環境の残りの部分に大きな増分でロールアウトします。 詳細については、「[Microsoft Defender for Endpointデプロイの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-planning-guide)」を参照してください。 |

#### 終了条件

リングごとの終了条件の例は次のとおりです。

- デバイス インベントリの一覧にデバイスが表示される
- アラートがダッシュボードに表示される
- [検出テストの実行](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)
- [デバイスでシミュレートされた攻撃を実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-simulations)

### 既存のデプロイ

#### Windows エンドポイント

Windows または Windows サーバーの場合は、 **セキュリティ更新プログラム (SUVP**) を使用して、(パッチ火曜日の前に) 事前にテストする複数のマシンを選択します。

詳細については、以下を参照してください:

- [セキュリティ更新プログラムの検証プログラムとは](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/what-is-the-security-update-validation-program/ba-p/275767)
- [ソフトウェア更新プログラムとMicrosoft マルウェア プロテクション センターの確立 - TwC 対話型タイムライン パート 4](https://www.microsoft.com/security/blog/2012/03/28/software-update-validation-program-and-microsoft-malware-protection-center-establishment-twc-interactive-timeline-part-4/)

#### Windows 以外のエンドポイント

macOS とLinuxでは、いくつかのシステムを使用してベータ チャネルで実行できます。

注:

ビルドが現在のチャネルに入る前に互換性、パフォーマンス、信頼性の問題を見つけられるように、少なくとも 1 人のセキュリティ管理者と 1 人の開発者が理想的です。

チャネルの選択により、デバイスに提供される更新プログラムの種類と頻度が決まります。 ベータ版のデバイスは、更新プログラムと新機能を受け取る最初のデバイスで、その後にプレビュー、最後に Current が続きます。

[Image: インサイダー リング。]

新機能をプレビューし、早期フィードバックを提供するには、ベータ版またはプレビュー版を使用するように社内の一部のデバイスを構成することをお勧めします。

警告

初期インストール後にチャネルを切り替えるには、製品を再インストールする必要があります。 製品チャネルを切り替えるには: 既存のパッケージをアンインストールし、新しいチャネルを使用するようにデバイスを再構成し、このドキュメントの手順に従って新しい場所からパッケージをインストールします。

### デプロイの例

デプロイに関するいくつかのガイダンスを提供するために、このセクションでは、2 つのデプロイ ツールを使用してエンドポイントをオンボードする方法について説明します。

デプロイ例のツールは次のとおりです。

- [Microsoft Configuration Managerを使用したオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding-endpoint-configuration-manager)
- [Intuneを使用してエンドポイント検出と応答ポリシーをデプロイします](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/deploy-edr)。

詳細とガイダンスについては、[PDF](https://download.microsoft.com/download/5/6/0/5609001f-b8ae-412f-89eb-643976f6b79c/mde-deployment-strategy.pdf) または [Visio](https://download.microsoft.com/download/5/6/0/5609001f-b8ae-412f-89eb-643976f6b79c/mde-deployment-strategy.vsdx) をチェックして、Defender for Endpoint を展開するためのさまざまなパスを確認してください。

デプロイ例では、Defender for Endpoint 機能の一部を構成する方法について説明しますが、 次の手順で Defender for Endpoint 機能を構成する方法について詳しく説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboarding-endpoint-configuration-manager"} -->
## Microsoft Configuration Manager を使用したオンボーディング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding-endpoint-configuration-manager
- Summary: Microsoft Configuration Managerを使用してMicrosoft Defender for Endpointにオンボードする方法について説明します

この記事は、オンボード 方法の例として機能します。

[計画](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)に関する記事では、デバイスをサービスにオンボードするための方法がいくつか用意されています。 この記事では、共同管理アーキテクチャについて説明します。

[Image: クラウドネイティブ アーキテクチャ]*環境アーキテクチャの図*

Defender for Endpoint ではさまざまなエンドポイントとツールのオンボードがサポートされていますが、この記事では取り上げません。 他のサポートされているデプロイ ツールや方法を使用する一般的なオンボーディングの詳細については、「[オンボーディングの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。

この記事では、次の方法について説明します。

- 手順 1: Windows デバイスをサービスにオンボードする
- 手順 2: Defender for Endpoint 機能の構成

このオンボード ガイダンスでは、Microsoft Configuration Managerを使用するときに実行する必要がある次の基本的な手順について説明します。

- **Microsoft Configuration Managerでのコレクションの作成**
- **Microsoft Configuration Managerを使用したMicrosoft Defender for Endpoint機能の構成**

注:

この展開例では、Windows デバイスのみが対象となります。

### 手順 1: Microsoft Configuration Managerを使用して Windows デバイスをオンボードする

#### コレクションの作成

Microsoft Configuration Managerを使用して Windows デバイスをオンボードするには、展開で既存のコレクションをターゲットにすることも、テスト用に新しいコレクションを作成することもできます。

グループ ポリシーや手動方法などのツールを使用したオンボードでは、システムにエージェントはインストールされません。

Microsoft Configuration Manager内では、コンソール内のコンプライアンス設定の一部としてオンボード プロセスが構成されます。

この必要な構成を受け取るシステムは、Configuration Manager クライアントが管理ポイントからこのポリシーを受け取り続ける限り、その構成を維持します。

Microsoft Configuration Managerを使用してエンドポイントをオンボードするには、次の手順に従います。

1. コンソールMicrosoft Configuration Manager、[**資産とコンプライアンス] &gt; [概要] &gt; [デバイス コレクション**] に移動します。

    [Image: Microsoft Configuration Manager ウィザード1]
2. [ **デバイス コレクション** ] を右選択し、[ **デバイス コレクションの作成**] を選択します。

    [Image: Microsoft Configuration Manager ウィザード2]
3. **[名前] と [** **コレクションの制限] を**指定し、[**次へ**] を選択します。

    [Image: Microsoft Configuration Manager ウィザード3]
4. [ **ルールの追加]** を選択し、[ **クエリ ルール**] を選択します。

    [Image: Microsoft Configuration Manager ウィザード4]
5. **ダイレクト メンバーシップ ウィザード**で [**次へ**] を選択し、[**クエリ ステートメントの編集**] を選択します。 [Image: Microsoft Configuration Manager ウィザード5]
6. [ **条件]** を選択し、星のアイコンを選択します。

    [Image: Microsoft Configuration Manager ウィザード6]
7. 条件の種類は **単純な値** のままにし、**オペレーティング システム - ビルド番号** を選択し、演算子を **以上**、値を **14393** に設定して、[**OK**] を選択します。 [Image: Microsoft Configuration Manager ウィザード7]
8. [ **次へ]** と [ **閉じる] を選択します**。

    [Image: Microsoft Configuration Manager ウィザード8]
9. [**次へ**] を選択します。

    [Image: Microsoft Configuration Manager ウィザード9]

このタスクを完了すると、環境内のすべての Windows エンドポイントを含むデバイス コレクションが作成されます。

### 手順 2: Microsoft Defender for Endpoint機能を構成する

このセクションでは、Windows デバイスでMicrosoft Configuration Managerを使用して次の機能を構成する方法について説明します。

- **エンドポイントでの検出と対応**
- **次世代の保護**
- **攻撃面の減少**

#### エンドポイントの検出および応答

##### Windows 10 と Windows 11

Microsoft Defender ポータル内から、System Center Configuration Manager でポリシーを作成し、そのポリシーをWindows 10およびWindows 11デバイスに展開するために使用できる`.onboarding` ポリシーをダウンロードできます。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[設定] を選択[し、\[オンボード\] を選択します](https://security.microsoft.com/preferences2/onboarding)。
2. [デプロイ方法] で、サポートされているバージョンの**Microsoft Configuration Manager**を選択します。

    [Image: Microsoft Configuration Manager のウィザード10]
3. **ダウンロード パッケージ** を選択します。

    [Image: Microsoft Configuration Manager ウィザード11]
4. アクセス可能な場所にパッケージを保存します。
5. [Microsoft Configuration Manager] で、[**資産とコンプライアンス] &gt; [概要] &gt; [Endpoint Protection &gt; Microsoft Defender ATP ポリシー]** に移動します。
6. **Microsoft Defender ATP Policies** を右クリックし、**Microsoft Defender ATP ポリシーの作成** を選択します。

    [Image: Microsoft Configuration Manager ウィザード12]
7. 名前と説明を入力し、[ **オンボード]** が選択されていることを確認し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager のウィザード13]
8. **参照** を選択します。
9. 上記の手順 4 からダウンロードしたファイルの場所に移動します。
10. [**次へ**] を選択します。
11. 適切なサンプル (**[なし]** または [ **すべてのファイルの種類**]) でエージェントを構成します。

    [Image: 構成設定1]
12. 適切なテレメトリ (**標準** または **迅速**) を選択し、[ **次へ**] を選択します。

    [Image: 構成設定2]
13. 構成を確認し、[ **次へ**] を選択します。

    [Image: 構成設定3]
14. ウィザードが完了したら、[ **閉じる]** を選択します。
15. Microsoft Configuration Manager コンソールで、作成した Defender for Endpoint ポリシーを右クリックし、[デプロイ] を選択**します**。

    [Image: 構成設定4]
16. 右側のパネルで、前に作成したコレクションを選択し、[ **OK] を選択します**。

    [Image: 構成設定5]

##### 以前のバージョンの Windows クライアント (Windows 7 および Windows 8.1)

次の手順に従って、以前のバージョンの Windows のオンボードに必要な Defender for Endpoint ワークスペース ID とワークスペース キーを特定します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**設定**&gt;**エンドポイント**&gt;**オンボード**（デバイスの管理 の下）を選択します。
2. [オペレーティング システム] で、[ **Windows 7 SP1] と [8.1**] を選択します。
3. **ワークスペース ID** と**ワークスペース キー**をコピーして保存します。 これらは、プロセスの後半で使用されます。

    [Image: オンボーディング プロセス]
4. Microsoft Monitoring Agent (MMA) をインストールします。

    MMA は現在、次の Windows オペレーティング システムでサポートされています (2019 年 1 月現在)。

    - サーバー SKU: Windows Server 2008 SP1 以降
    - クライアント SKU: Windows 7 SP1 以降

    MMA エージェントを Windows デバイスにインストールする必要があります。 エージェントをインストールするには、MMA でデータを収集するために、一部のシステムで [カスタマー エクスペリエンスと診断テレメトリの更新プログラム](https://support.microsoft.com/servicing/os/windows/2019/11/update-for-customer-experience-and-diagnostic-telemetry) をダウンロードする必要があります。 これらのシステム バージョンには、次のものが含まれますが、これらに限定されない場合があります。

    - Windows 8.1
    - Windows 7
    - Windows Server 2016
    - Windows Server 2012 R2
    - Windows Server 2008 R2

    具体的には、Windows 7 SP1 の場合、次のパッチをインストールする必要があります。

    - [KB4074598の](https://support.microsoft.com/servicing/os/windows-7/2018/02/february-13-2018-kb4074598-monthly-rollup)インストール
    - [.NET Framework 4.5 以降](https://learn.microsoft.com/ja-jp/dotnet/framework/install/guide-for-developers)**または**[KB3154518](https://support.microsoft.com/topic/support-for-tls-system-default-versions-included-in-the-net-framework-3-5-1-on-windows-7-sp1-and-server-2008-r2-sp1-5ef38dda-8e6c-65dc-c395-62d2df58715a)をインストールしてください。 両方を同じシステムにインストールしないでください。
5. プロキシを使用してインターネットに接続する場合は、「プロキシ設定の構成」セクションを参照してください。

完了すると、オンボードされたエンドポイントがポータルに 1 時間以内に表示されます。

#### 次世代の保護

Microsoft Defenderウイルス対策は、デスクトップ、ポータブル コンピューター、およびサーバーに次世代の保護を提供する組み込みのマルウェア対策ソリューションです。

1. Microsoft Configuration Manager コンソールで、[**資産とコンプライアンス] &gt; [概要] &gt; [Endpoint Protection &gt;マルウェア対策ポリシー**] に移動し、[**マルウェア対策ポリシーの作成**] を選択します。

    [Image: マルウェア対策ポリシー]
2. [**スケジュールされたスキャン**]、[**スキャン設定]**、[**既定のアクション]**、[**リアルタイム保護** **]、[除外設定]**、[**詳細設定**]、[**脅威のオーバーライド**]、[**Cloud Protection Service** と**セキュリティ インテリジェンスの更新プログラム**] の順に選択し、[**OK] を選択します**。

    [Image: 次世代の保護ウィンドウ1]

    特定の業界や一部の企業のお客様には、ウイルス対策の構成方法に関する特定のニーズが必要な場合があります。

    [クイック スキャンとフル スキャンとカスタム スキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans#comparing-the-quick-scan-full-scan-and-custom-scan)

    詳細については、「[Windows セキュリティ構成フレームワーク](https://github.com/microsoft/SecCon-Framework/blob/master/windows-security-configuration-framework.md)」を参照してください。

    [Image: 次世代の保護ウィンドウ 2]

    [Image: 次世代の保護ウィンドウ3]

    [Image: 次世代保護ウィンドウ 4]

    [Image: 次世代保護ウィンドウ 5]

    [Image: 次世代保護ウィンドウ6]

    [Image: 次世代保護ウィンドウ 7]

    [Image: 次世代の保護ウィンドウ8]

    [Image: 次世代保護ウィンドウ9]
3. 新しく作成したマルウェア対策ポリシーを右クリックし、[展開] を選択 **します**。

    [Image: 次世代の保護ウィンドウ10]
4. 新しいマルウェア対策ポリシーを Windows コレクションにターゲットし、[ **OK] を選択します**。

    [Image: 次世代の保護ウィンドウ11]

このタスクを完了すると、ウイルス対策Microsoft Defender正常に構成されました。

#### 攻撃面の縮小

Defender for Endpoint の攻撃面の縮小の柱には、Exploit Guard で使用できる機能セットが含まれています。 攻撃面の縮小 (ASR) ルール、フォルダー アクセスの制御、ネットワーク保護、および Exploit Protection。

これらすべての機能は、テスト モードとブロック モードを提供します。 テスト モードでは、エンド ユーザーに影響はありません。 他のテレメトリを収集し、Microsoft Defender ポータルで利用できるようにします。 デプロイの目標は、セキュリティ コントロールをブロック モードに段階的に移動することです。

テスト モードで攻撃面の縮小ルールを設定するには:

1. Microsoft Configuration Manager コンソールで、[**資産とコンプライアンス] &gt; [概要] &gt; [Endpoint Protection &gt; Windows Defender Exploit Guard**] に移動し、[**Exploit Guard ポリシーの作成**] を選択します。

    [Image: Microsoft Configuration Manager のコンソール0]
2. [ **攻撃面の縮小] を選択します**。
3. ルールを **[監査]** に設定し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager コンソール1]
4. **[次へ**] を選択して、新しい Exploit Guard ポリシーを確認します。

    [Image: Microsoft Configuration Manager コンソール2]
5. ポリシーが作成されたら、[ **閉じる**] を選択します。

    [Image: Microsoft Configuration Manager コンソール3]
6. 新しく作成したポリシーを右クリックし、[ **デプロイ**] を選択します。

    [Image: Microsoft Configuration Manager のコンソール4]
7. 新しく作成した Windows コレクションをポリシーの対象にして、[ **OK] を選択します**。

    [Image: Microsoft Configuration Manager コンソール5]

このタスクを完了すると、テスト モードで攻撃面の縮小ルールが正常に構成されました。

攻撃面の縮小ルールがエンドポイントに正しく適用されているかどうかを確認する手順を次に示します。 (これには数分かかる場合があります)

1. Web ブラウザーから、[[Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)] に移動します。
2. 左側のメニューから [ **構成管理] を** 選択します。
3. [ **攻撃対象領域の管理** ] パネルの [攻撃対象領域の管理に移動] を選択します。

    [Image: 攻撃面の管理]
4. [攻撃面の縮小ルール] レポートの [ **構成** ] タブを選択します。 各デバイスの攻撃面の縮小ルールの構成の概要と攻撃面の縮小ルールの状態が表示されます。

    [Image: 攻撃面の縮小ルールレポート 1]
5. 各デバイスを選択すると、攻撃面の縮小ルールの構成の詳細が表示されます。

    [Image: 攻撃面の縮小ルールレポート 2]

詳細については、「 [ASR ルール アクティビティの監視](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor) 」を参照してください。

##### テスト モードでネットワーク保護ルールを設定する

1. Microsoft Configuration Manager コンソールで、[**資産とコンプライアンス] &gt; [概要] &gt; [Endpoint Protection &gt; Windows Defender Exploit Guard**] に移動し、[**Exploit Guard ポリシーの作成**] を選択します。

    [Image: The System Center Configuration Manager1]
2. [ **ネットワーク保護**] を選択します。
3. 設定を **[監査]** に設定し、[ **次へ**] を選択します。

    [Image: The System Center Configuration Manager2]
4. **[次へ**] を選択して、新しい Exploit Guard ポリシーを確認します。 [Image: Exploit Guard ポリシー 1]
5. ポリシーが作成されたら、[ **閉じる**] を選択します。

    [Image: Exploit Guard ポリシー 2]
6. 新しく作成したポリシーを右クリックし、[ **デプロイ**] を選択します。 [Image: Microsoft Configuration Manager-1]
7. 新しく作成した Windows コレクションのポリシーを選択し、[ **OK] を選択します**。

    [Image: Microsoft Configuration Manager-2]

このタスクを完了すると、テスト モードで Network Protection が正常に構成されました。

##### フォルダー アクセス制御ルールをテスト モードで設定するには

1. Microsoft Configuration Manager コンソールで、**資産とコンプライアンス**&gt;**Overview**&gt;**Endpoint Protection**&gt;**Windows Defender Exploit Guard** に移動し、[**Exploit Guard ポリシーの作成**] を選択します。

    [Image: Microsoft Configuration Manager-3]
2. [ **フォルダー アクセスの制御] を選択します**。
3. 構成を **[監査** ] に設定し、[ **次へ**] を選択します。

    [Image: Microsoft Configuration Manager-4]
4. **[次へ**] を選択して、新しい Exploit Guard ポリシーを確認します。 [Image: Microsoft Configuration Manager-5]
5. ポリシーが作成されたら、[ **閉じる**] を選択します。

    [Image: Microsoft Configuration Manager-6]
6. 新しく作成したポリシーを右クリックし、[ **デプロイ**] を選択します。 [Image: Microsoft Configuration Manager-7]
7. 新しく作成した Windows コレクションをポリシーの対象にして、[ **OK] を選択します**。

[Image: Microsoft Configuration Manager-8]

これで、テスト モードでフォルダー アクセスの制御が正常に構成されました。

### 関連記事

- [Microsoft Intune を使用して Windows デバイスを Microsoft Defender for Endpoint に登録する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding-endpoint-manager)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboarding-endpoint-manager"} -->
## Microsoft Intune を使用して Windows デバイスを Microsoft Defender for Endpoint にオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding-endpoint-manager
- Summary: Microsoft Intuneを使ってWindowsデバイスをMicrosoft Defender for Endpointにオンボードし、セキュリティポリシーを設定し、展開を検証します。

Microsoft Intuneを使って、WindowsデバイスのテストグループをMicrosoft Defender for Endpointにオンボーディングします。 その後、Microsoft Defenderのウイルス対策、ネットワーク保護、攻撃面削減(ASR)ルールを設定し、各ポリシーを検証します。

本記事では[、Identify Defender for Endpointのアーキテクチャと展開方法](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)で説明された展開プロセスを継続し、Microsoft Intuneを用いたクラウドネイティブアーキテクチャについても解説します。

[Image: Microsoft Defender for Endpointのクラウドネイティブアーキテクチャの図。]

*クラウドネイティブアーキテクチャです。*

### Prerequisites

- Microsoft Intune サブスクリプション。 IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、単独のサブスクリプションやアドオンとして別途購入することも可能です。 ライセンスの詳細については、[Microsoft Intuneライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)をご覧ください。
- Intuneに登録されたWindowsデバイス。 詳細は「[Microsoft Intuneにおけるデバイス登録](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/deployment-guide-enrollment)」をご覧ください。
- Intune **Endpoint Security Manager** の役割または同等の権限を持つアカウントです。
- IntuneとDefender for Endpointの接続。 手順および必要な権限については、「[IntuneおよびオンボードデバイスでMicrosoft Defender for Endpointを構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」をご覧ください。
- [Microsoft Intune管理センター](https://aka.ms/memac)および[Microsoft Defenderポータル](https://security.microsoft.com)へのアクセス。

この手順は [、Intuneのセキュリティベースライン](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/security-baseline-settings-defender)の代わりにターゲットを絞ったエンドポイントセキュリティポリシーを使用します。 Intuneの概要については、「[What is Microsoft Intune?」をご覧ください。](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/what-is-intune) Configuration Managerに関する情報は、[Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr)を参照してください。

Intuneを持っていない場合は、[Identify Defender for Endpointのアーキテクチャと展開方法](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)、オン[ボーディングの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)で他のアーキテクチャやオンボーディング方法を確認してください。

### ステップ1:テストデバイスグループの作成

Defender for Endpointの設定を評価するWindowsデバイスを含むMicrosoft Entraデバイスグループを作成しましょう。 グループ作成やメンバー追加の手順については、「 [グループを追加してユーザーやデバイスを整理する](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/groups-add)」をご覧ください。

### ステップ2:Defender for Endpointポリシーの作成と割り当て

エンドポイントの検出・応答(EDR)、次世代保護、ASRルールのために別々のエンドポイントセキュリティポリシーを作成・割り当てます。

#### エンドポイントの検出および応答

デバイスをオンボーディングするためのエンドポイント検出・応答(EDR)ポリシーを作成しましょう。 詳細な手順については、「[Microsoft Intune を使用して Windows デバイスを Microsoft Defender for Endpoint にオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm#onboard-devices-using-microsoft-intune)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **エンドポイント検出および応答**を選択します。

**割り当て**ページで、作成したテストグループを「テストデバイスグループ作成」に含めてください。

#### 次世代の保護

Microsoft Defender Antivirusを設定するためのエンドポイントセキュリティアン**チ**ウイルスポリシーを作成しましょう。 詳細な手順や利用可能な設定の説明については[、「Microsoft Intune を使ったMicrosoft Defender Antivirusの設定](https://learn.microsoft.com/ja-jp/defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus#configure-microsoft-defender-antivirus-settings-in-intune)」をご覧ください。

この評価では、以下の特定の設定をご利用ください:

- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。
- **設定**設定:組織が必要とするクラウド保護、除外、リアルタイム保護、修復設定を設定しましょう。 **クラウド配信保護を有効にする** と **リアルタイム監視を許可する** を **許可** に設定します。

同じポリシー内で **、ネットワーク保護を有効にする** ことを「 **Enabled(監査モード)**」に設定します。 Microsoftは、ブロックモードを有効にする前にテスト環境で監査モードを使用することを推奨しています。 詳細な手順については、「 [エンドポイントセキュリティポリシーを使ったIntuneのネットワーク保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection#configure-network-protection-in-intune-using-endpoint-security-policies)」をご覧ください。

**割り当て**ページで、作成したテストグループを「テストデバイスグループ作成」に含めてください。

#### 攻撃表面の縮小ルール

エンドポイントセキュリティ **の攻撃面削減** ポリシーを作成しましょう。 詳細な手順については、「 [エンドポイントセキュリティポリシーを使ってIntuneでASRルールと除外事項を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)」をご覧ください。

この評価では、執行前にテストが必要なルールについては **監査** モードを使いましょう。 [標準的な保護ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)は**、テスト**なしでブロックまたは**警告**モードで有効にできます。 利用可能なルールやモードについては、 [Attack surface reduction rules reference](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)を参照してください。

**割り当て**ページで、作成したテストグループを「テストデバイスグループ作成」に含めてください。

### 手順 3: 構成を検証する

#### ポリシー割り当ての状況を確認する

ポリシーを割り当てた後、デバイスは次にIntuneにチェックインしたときにそのポリシーを受け取ります。 ポリシーの更新間隔に関する情報については、「[Microsoft Intuneのデバイスポリシーおよびプロファイルに関するよくある質問と回答](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-profile-troubleshoot#how-long-does-it-take-for-devices-to-get-a-policy-profile-or-app-after-they-are-assigned)」をご覧ください。

各ポリシーについて、Intune管理センターのポリシーレポートを使って **、デバイスおよびユーザーのチェックイン状況**、 **デバイス割り当てのステータス**、 **設定ごとのステータス**を確認してください。 テスト機器が **「成功** 」ステータスであることを確認してください。 詳細な指示については、「 [ポリシーの詳細を見る](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-profile-monitor#view-details-on-a-policy)」をご覧ください。

「 **Per setting status** 」を使って、他のポリシーと競合する設定を特定してください。

#### エンドポイントの検出と応答を確認する

1. まだDefender for Endpointにオンボーディングされていないテストデバイスでは、以下のPowerShellコマンドを実行してサービスの状態を確認してください:

    ```powershell
    Get-Service "Sense" | Format-List Status,Name,DisplayName
    ```

    以下の出力に示されているように、Microsoft Defender for Endpointサービスは実行されていないはずです。

    ```console
    Status      : Stopped
    Name        : Sense
    DisplayName : Windows Defender Advanced Threat Protection Service
    ```
2. IntuneがEDRポリシーが正常に適用されたと報告した後、同じPowerShellコマンドをデバイス上で実行します。

    ```powershell
    Get-Service "Sense" | Format-List Status,Name,DisplayName
    ```

    Microsoft Defender for Endpointサービスは、以下の出力に示されているように実行されているはずです:

    ```console
    Status      : Running
    Name        : Sense
    DisplayName : Windows Defender Advanced Threat Protection Service
    ```
3. https://security.microsoft.com/machinesの Microsoft Defender ポータルの**デバイスインベントリ**ページで、デバイスが表示されているか確認してください。 新たにオンボーディングされたデバイスは通常、15分から30分以内に現れます。

[Image: Microsoft Defenderポータルのスクリーンショットで、デバイスインベントリにオンボーディング済みデバイスが表示されています。]

#### 次世代の保護を確認する

1. テストデバイスにポリシーを適用する前に、クラウド提供の保護とリアルタイム保護を手動で管理できるか確認してください:

[Image: Microsoft Defender Antivirusポリシー管理前のWindows セキュリティ設定のスクリーンショット。]
2. ポリシー適用後、 **クラウド配信保護** をオンにし、リアルタイム **保護** を有効にしてローカル変更時に利用できないか確認してください。

[Image: Microsoft Defenderのアンチウイルスポリシーで管理されているWindows セキュリティ設定のスクリーンショットです。]

#### 攻撃面削減ルールを確認する

1. 既存のASRルール設定がないテストデバイスでは、昇格されたPowerShellセッションで以下のコマンドを実行してASRの設定を確認します。

    ```powershell
    Get-MpPreference | Select-Object AttackSurfaceReduction*
    ```

    結果はASRルールのプロパティの空の値を示すはずです:

    ```console
    AttackSurfaceReductionOnlyExclusions                  :
    AttackSurfaceReductionRules_Actions                   :
    AttackSurfaceReductionRules_Ids                       :
    AttackSurfaceReductionRules_RuleSpecificExclusions    :
    AttackSurfaceReductionRules_RuleSpecificExclusions_Id :
    ```
2. IntuneがASRポリシーの適用が正常であると報告した後、昇格されたPowerShellセッションで以下のコマンドを実行し、すべての設定済みASRルール値を確認してください:

    ```powershell
    $FormatEnumerationLimit = -1; Get-MpPreference | Format-List AttackSurfaceReduction*
    ```

    出力には設定されたルールIDと対応するアクションが記載されるべきです。 正確な値は設定したルールやモードによって異なります。 次の出力は例です。

    ```console
    AttackSurfaceReductionOnlyExclusions                  :
    AttackSurfaceReductionRules_Actions                   : {1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 1, 1, 1, 1, 1, 1}
    AttackSurfaceReductionRules_Ids                       : {26190899-1602-49e8-8b27-eb1d0a1ce869,
                                                            33ddedf1-c6e0-47cb-833e-de6133960387,
                                                            3B576869-A4EC-4529-8536-B80A7769E899,
                                                            56a863a9-875e-4185-98a7-b882c64b5ce5,
                                                            5BEB7EFE-FD9A-4556-801D-275E5FFC04CC,
                                                            75668C1F-73B5-4CF0-BB93-3ECF5CB7CC84,
                                                            7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c,
                                                            92E97FA1-2EDF-4476-BDD6-9DD0B4DDDC7B,
                                                            9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2,
                                                            a8f5898e-1dc8-49a9-9878-85004b8a61e6,
                                                            b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4,
                                                            BE9BA2D9-53EA-4CDC-84E5-9B1EEEE46550,
                                                            c1db55ab-c21a-4637-bb3f-a12568109d35,
                                                            D3E037E1-3EB8-44C8-A917-57927947596D,
                                                            D4F940AB-401B-4EFC-AADC-AD5F3C50688A,
                                                            e6db77e5-3df2-4cf1-b95a-636979351e5b}
    AttackSurfaceReductionRules_RuleSpecificExclusions    :
    AttackSurfaceReductionRules_RuleSpecificExclusions_Id :
    ```

#### ネットワーク保護を確認してください

1. ネットワーク保護がまだ設定されていないテストデバイスでは、以下のPowerShellコマンドを実行してその状態を確認してください:

    ```powershell
    (Get-MpPreference).EnableNetworkProtection
    ```

    その結果、ネットワーク保護がオフになっていることを示す値 `0`となります。
2. Intuneがアンチウイルスポリシーが正常に適用されたと報告した後、同じPowerShellコマンドを実行してください:

    ```powershell
    (Get-MpPreference).EnableNetworkProtection
    ```

    その結果、 `2`値が出るはずで、これはネットワーク保護が監査モードでオンになっていることを示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/onboarding-notification"} -->
## オンボーディングまたはオフボーディングの通知ルールを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding-notification
- Summary: ローカル オンボードまたはオフボード スクリプトが使用されたときに通知を受け取ります。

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

ローカル オンボードまたはオフボード スクリプトを使用すると通知されるように通知ルールを作成します。

### 開始する前に

次の項目にアクセスできる必要があります:

- Power Automate (少なくともユーザーごとのプラン)。 詳細については、「 [Power Automate の価格」ページ](https://make.powerautomate.com/pricing/)を参照してください。
- Azureテーブルまたは SharePoint リストまたはライブラリ/SQL DB。

### 通知フローを作成する

Power Automateで通知フローを作成するには、次の手順を実行します。

1. [Power Automate ポータル](https://make.powerautomate.com/)に移動し、サインインします。
2. [ **マイ フロー] &gt; [New &gt; Scheduled - from blank**] に移動します。

    [Image: フロー]
3. スケジュールされたフローを構築します。

    1. フロー名を入力します。
    2. 開始時刻と時刻を指定します。
    3. 頻度を指定します。 たとえば、5 分ごとです。

    [Image: 通知フロー]
4. [+] ボタンを選択して、新しいアクションを追加します。 このアクションにより、エンドポイント デバイス API のDefenderに HTTP 要求が追加されます。 また、すぐに使用できる **WDATP コネクタ** (アクション: **マシン - マシンの一覧を取得**) に置き換えることもできます。

    [Image: 繰り返しと追加アクション]
5. 次の HTTP フィールドを入力します。

    - メソッド: **デバイス** の一覧を取得する値として GET します。
    - URI: 「 `https://api.securitycenter.microsoft.com/api/machines`」と入力します。
    - 認証: **[Active Directory OAuth**] を選択します。
    - テナント: https://portal.azure.comにサインインし、[**Microsoft Entra ID &gt; アプリの登録**] に移動し、[テナント ID] の値を取得します。
    - 対象者: `https://securitycenter.onmicrosoft.com/windowsatpservice\`
    - クライアント ID: https://portal.azure.comにサインインし、[**Microsoft Entra ID &gt; アプリの登録**] に移動し、[クライアント ID] の値を取得します。
    - 資格情報の種類: [シークレット] を選択 **します**。
    - シークレット: https://portal.azure.comにサインインし、[**Microsoft Entra ID &gt; アプリの登録**] に移動し、[テナント ID] の値を取得します。

    [Image: HTTP 条件]
6. [新しいアクションの追加] を選択し、[**データ操作**] を検索して [**JSON の解析**] を選択して、**新しい**手順を追加します。

    [Image: データ操作エントリ]
7. **[コンテンツ**] フィールドに [本文] を追加します。

    [Image: JSON の解析セクション]
8. [ **サンプル ペイロードを使用してスキーマを生成する** ] リンクを選択します。 [Image: ペイロードを使用した JSON の解析]
9. 次の JSON スニペットをコピーして貼り付けます。

    ```json
    {
        "type": "object",
        "properties": {
            "@@odata.context": {
                "type": "string"
            },
            "value": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {
                            "type": "string"
                        },
                        "computerDnsName": {
                            "type": "string"
                        },
                        "firstSeen": {
                            "type": "string"
                        },
                        "lastSeen": {
                            "type": "string"
                        },
                        "osPlatform": {
                            "type": "string"
                        },
                        "osVersion": {},
                        "lastIpAddress": {
                            "type": "string"
                        },
                        "lastExternalIpAddress": {
                            "type": "string"
                        },
                        "agentVersion": {
                            "type": "string"
                        },
                        "osBuild": {
                            "type": "integer"
                        },
                        "healthStatus": {
                            "type": "string"
                        },
                        "riskScore": {
                            "type": "string"
                        },
                        "exposureScore": {
                            "type": "string"
                        },
                        "aadDeviceId": {},
                        "machineTags": {
                            "type": "array"
                        }
                    },
                    "required": [
                        "id",
                        "computerDnsName",
                        "firstSeen",
                        "lastSeen",
                        "osPlatform",
                        "osVersion",
                        "lastIpAddress",
                        "lastExternalIpAddress",
                        "agentVersion",
                        "osBuild",
                        "healthStatus",
                        "rbacGroupId",
                        "rbacGroupName",
                        "riskScore",
                        "exposureScore",
                        "aadDeviceId",
                        "machineTags"
                    ]
                }
            }
        }
    }
    
    ```
10. JSON 呼び出しから値を抽出し、例えば、オンボード済みのデバイスが SharePoint リストに既に登録されているかどうかを確認します。

    - はいの場合、通知はトリガーされません
    - ない場合、新しくオンボードされたデバイスが SharePoint リストに登録され、Defender for Endpoint 管理者に通知が送信されます

    [Image: 各要素へのフローの適用]

    [Image: Get items 要素へのフローのアプリケーション]
11. **条件** で、次の式 `"length(body('Get_items')?['value'])"` を追加し、条件が 0 と等しくなるように設定します。

    [Image: 各条件へのフローの適用][Image: 条件-1][Image: 条件-2][Image: [メールの送信] セクション]

### アラート通知メールを確認する

次の図は、電子メール通知の例です。

[Image: 電子メール通知画面]

### 重複するアラートのフィルター処理と削減に関するヒント

通知フローを構成するときは、次のヒントを使用します。

- デバイス クエリでは、lastSeen プロパティのみを使用してフィルター処理できます。

    - 60 分ごとに:
        - 過去7日以内に最後に確認されたデバイスをすべて取得します。
- デバイスごとに:

    - 最終確認プロパティが [-7 日、-7 日 + 60 分] の 1 時間区間にある場合、-&gt; オフボーディングの可能性に関するアラート。
    - 初回検出が過去1時間以内である場合 -&gt; オンボーディング用のアラート。

このフィルター処理アプローチでは、重複するアラートは生成されません。

多数のデバイスを持つテナントがあります。 これらのデバイスをすべて取得するには、ページングが必要になる場合があります。

デバイス参照は、次の 2 つのクエリに分割できます。

1. オフボーディングの場合は、OData $filter を使用して [-7 日、-7 日 + 60 分] の 1時間の範囲のみを対象とし、条件を満たす場合にのみ通知します。
2. 過去 1 時間に最後に表示されたすべてのデバイスを取得し、最初に表示されたプロパティを確認します (最初に表示されたプロパティが過去 1 時間以内の場合は、最後に表示されたデバイスも同じ過去 1 時間以内に存在する必要があります)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/overview-client-analyzer"} -->
## Microsoft Defender for Endpoint Client Analyzer を使用してセンサーの正常性のトラブルシューティングを行う - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer
- Summary: デバイスのセンサー正常性のトラブルシューティングを行い、センサー データまたは機能に影響を与える可能性のある構成、環境、接続、またはテレメトリの問題を特定します。

[Microsoft Defender for Endpoint クライアント アナライザー](https://aka.ms/MDEClientAnalyzer) (MDECA) は、Windows、Linux、または macOS を実行している[オンボード デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)でセンサーの正常性または信頼性の問題を診断するときに役立ちます。 たとえば、セキュリティ ポータルに表示されている [センサーの正常性状態](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors) (非アクティブ、センサー データなし、または通信障害) に応じて異常と思われるコンピューターでアナライザーを実行できます。

明らかなセンサー正常性の問題に加えて、MDECA は、次のような複雑なシナリオのトラブルシューティングのために、他のトレース、ログ、診断情報を収集できます。

- アプリケーション互換性 (AppCompat)、パフォーマンス、ネットワーク接続、または
- [エンドポイント データ損失防止](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about)に関連する予期しない動作。

### Windows、Linux、または macOS を実行しているデバイスでクライアント アナライザーを使用する

- [Windows でのクライアント アナライザーの実行](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)
- [Linuxでクライアント アナライザーを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)
- [macOS でクライアント アナライザーを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-macos)

ヒント

クライアント アナライザーの概要については、次のビデオをご覧ください。 [Defender for Endpoint クライアント アナライザーの概要](https://www.youtube.com/watch?v=GnqDsvYYL6w)

### プライバシーに関する声明

- Microsoft Defender for Endpoint クライアント アナライザー ツールは、Microsoft カスタマー サポート サービス (CSS) によって定期的に使用され、Microsoft Defender for Endpointで発生する可能性がある問題のトラブルシューティングに役立つ情報を収集します。
- 収集されたデータには、IP アドレス、PC 名、ユーザー名など、個人を特定できる情報 (PII) や機密データ (ただし、これらに限定されない) が含まれる場合があります。
- データ収集が完了すると、ツールはサブフォルダーと圧縮 zip ファイル内のコンピューターにデータをローカルに保存します。
- データは自動的に Microsoft に送信されません。 サポートの問題に関するコラボレーション中にツールを使用している場合は、問題の調査を容易にするために、Secure File Exchange を使用して圧縮されたデータを Microsoft CSS に送信するように求められる場合があります。

Secure File Exchange の詳細については、「[Secure File Exchange を使用してMicrosoft サポートとファイルを交換する方法](https://learn.microsoft.com/ja-jp/troubleshoot/azure/general/secure-file-exchange-transfer-files)」を参照してください。

プライバシーに関する声明の詳細については、「 [Microsoft のプライバシーに](https://privacy.microsoft.com/privacystatement)関する声明」を参照してください。

### 要件

- アナライザーを実行する前に、プロキシまたはファイアウォールの構成で [Microsoft Defender for Endpoint のサービス URL](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server) へのアクセスが許可されていることを確認することをお勧めします。
- アナライザーは、Microsoft Defender for Endpointにオンボードした後、サポートされている[エディションの Windows](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements#windows-versions-supported-by-defender-for-endpoint)、[Linux](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)、または [macOS](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites#system-requirements) で実行できます。
- Windows デバイスの場合、特定のマシンで直接アナライザーを実行していて、 [ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-collect-support-log)を介してリモートで実行していない場合は、SysInternals [PsExec.exe](https://learn.microsoft.com/ja-jp/sysinternals/downloads/psexec) を (少なくとも一時的に) 実行できるようにする必要があります。 アナライザーは PsExec.exe ツールを呼び出して、クラウド接続チェックをローカル システムとして実行し、SENSE サービスの動作をエミュレートします。

    注:

    Windows デバイスで、攻撃面縮小 (ASR) ルール [\[PSExec と WMI コマンドから発生するプロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands)] を使用する場合は、次のいずれかのアクションを実行して、アナライザーがブロックされずにクラウド接続チェックを一時的に実行できるようにする場合があります。

    - [ASR 規則への除外を構成します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)。
    - ルールを **監査** モードに設定します。
    - ルールを無効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/overview-endpoint-detection-response"} -->
## エンドポイントの検出と応答の機能の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response
- Summary: Microsoft Defender for Endpointのエンドポイント検出と応答の機能について説明します

**適用対象:**

- [Microsoft Defender for Endpoint プラン 1 と 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr)

Defender for Endpoint のエンドポイント検出と応答機能は、ほぼリアルタイムで実用的な高度な攻撃検出を提供します。 セキュリティ アナリストは、効率的にアラートの優先順位を設定し、違反の全容を可視化して、脅威に対処する対応策を講じることができます。

脅威が検出されると、システムでアラートが生成され、アナリストが調査します。 同じ攻撃技法のアラートや同じ攻撃者によるアラートは、*incident* と呼ばれるエンティティに集約されます。 この方法でアラートを集約すると、アナリストは脅威への総合的な調査や対応が簡単にできるようになります。

注:

Defender for Endpoint 検出は、特定のエンドポイントで発生するすべての操作またはアクティビティを記録する監査またはログ記録ソリューションを意図したものではありません。 センサーには内部調整メカニズムがあるため、同じイベントを繰り返す頻度が高い場合でもログがあふれません。

重要

[Defender for Endpoint Plan 1](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-plan-1) と [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview) には、次の手動対応アクションのみが含まれます:

- ウイルス対策スキャンの実行
- デバイスの分離
- ファイルの停止と検疫。
- ファイルのブロックまたは許可するインジケーターの追加

Defender for Endpoint は、"侵害を想定する" 考え方に触発され、行動サイバー テレメトリを継続的に収集します。 これには、プロセス情報、ネットワーク活動、カーネルおよびメモリ マネージャーの詳細分析、ユーザー ログイン活動、レジストリとファイル システムの変更内容などが含まれます。 この情報は 6 か月間保存されるため、アナリストは攻撃の開始時点まで時間を遡ることができます。 そのアナリストは各種ビューをピボットして、複数のベクトルから調査に取り組むことができます。

対応機能により、影響を受けているエンティティに対策を講じることで、すばやく脅威に対処できるようになります。

### 自動攻撃の中断

Defender for Endpoint シグナルは、Microsoft Defender XDRでの[自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)に貢献します。 攻撃の中断では、シグナル相関と AI を使用して、ランサムウェア、ビジネス メールの侵害、敵対者の中間攻撃など、進行中のアクティブな攻撃を自動的に含め、横移動を制限し、全体的な影響を軽減します。 自動攻撃の中断は、侵害されたユーザー アカウントの自動無効化や影響を受けるデバイスの分離など、侵害された資産を含む他のDefender XDR ソースと連携します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/partner-applications"} -->
## Microsoft Defender for Endpointのパートナー アプリケーション - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/partner-applications
- Summary: サポートされているパートナー アプリケーションを表示して、プラットフォームの検出、調査、脅威インテリジェンス機能を強化する

Defender for Endpoint では、プラットフォームの検出、調査、脅威インテリジェンス機能の強化に役立つサード パーティ製アプリケーションがサポートされています。

サード パーティ製ソリューションのサポートは、他のベンダーからの防御をさらに合理化、統合、調整し、Microsoft Defender for Endpointし、セキュリティ チームが最新の脅威に効果的に対応できるようにするのに役立ちます。

Microsoft Defender for Endpointは、既存のセキュリティ ソリューションとシームレスに統合されます。 統合により、次のようなソリューションとの統合が提供されます。

- SIEM
- チケット発行と IT サービス管理ソリューション
- IoC インジケーターのインジェストと照合
- 外部アラートに基づく自動デバイスの調査と修復
- セキュリティ オーケストレーションおよびオートメーション応答 (SOAR) システムとの統合
- Windows以外のプラットフォームのサポート

サポートされているパートナー アプリケーションと統合の完全な一覧については、[Microsoft Marketplace](https://marketplace.microsoft.com) を参照してください。

### SIEM 統合

Defender for Endpoint では、さまざまな方法による SIEM 統合がサポートされています。 これには、標準コネクタを備えた特殊な SIEM システム インターフェイス、カスタム実装を有効にする汎用アラート API、アラート状態管理を有効にするアクション API が含まれます。

### チケット作成と IT サービス管理

チケット作成ソリューション統合は、手動および自動応答プロセスを実装するのに役立ちます。 Defender for Endpoint は、アラートが生成されたときにチケットを自動的に作成し、アラート API を使用してチケットが閉じられたときにアラートを解決するのに役立ちます。

### インジケーターの一致

プロバイダーとアグリゲーターの脅威インテリジェンスを使用して、侵害のインジケーター (IOC) を維持および使用できます。

Defender for Endpoint を使用すると、これらのソリューションと統合し、豊富なテレメトリを関連付けてアラートを作成することで IoC に対処できます。 防止機能と自動応答機能を使用して実行をブロックし、一致する場合に修復アクションを実行することもできます。

Defender for Endpoint では、ファイルインジケーターとネットワーク インジケーターの IOC 照合と修復がサポートされています。 ファイル インジケーターでは、ブロックがサポートされています。

### 外部アラートの関連付けと自動調査と修復

Defender for Endpoint には、インシデント対応を大規模に推進するための独自の自動調査と修復機能が用意されています。

自動調査と応答機能を IDS やファイアウォールなどの他のソリューションと統合すると、アラートに対処し、ネットワークとデバイスの信号の相関関係を取り巻く複雑さを最小限に抑え、デバイスの調査と脅威の修復アクションを効果的に合理化できます。

外部アラートは Defender for Endpoint にプッシュできます。 これらのアラートは、Defender for Endpoint からの追加のデバイス ベースのアラートと並べて表示されます。 このビューは、アラートの完全なコンテキストを提供し、攻撃の完全なストーリーを明らかにすることができます。

### セキュリティ オーケストレーションと自動化応答 (SOAR) の統合

オーケストレーション ソリューションは、プレイブックを構築し、Defender for Endpoint API が公開する豊富なデータ モデルとアクションを統合して、デバイス データのクエリ、デバイスの分離のトリガー、ブロック/許可、アラートの解決などの応答を調整するのに役立ちます。

### Windows 以外のプラットフォームのサポート

Defender for Endpoint は、Windows および Windows 以外のプラットフォーム (モバイル デバイスを含む) の一元化されたセキュリティ操作エクスペリエンスを提供します。 ポータルでサポートされているさまざまなオペレーティング システム (OS) からのアラートを表示し、organizationのネットワークをより適切に保護できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/partner-integration"} -->
## パートナーの機会とシナリオをMicrosoft Defender for Endpointする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/partner-integration
- Summary: オープン フレームワークと豊富な API のセットに基づいて既存のセキュリティ オファリングを拡張して、Microsoft Defender for Endpointとの拡張機能と統合を構築する方法について説明します。

パートナーは、オープン フレームワークと豊富で完全な API のセットに基づいて既存のセキュリティ オファリングを簡単に拡張して、Defender for Endpoint との拡張機能と統合を構築できます。

API は、検出、管理、対応、脆弱性、インテリジェンスの広範なユース ケースを含む機能領域にまたがっています。 パートナーは、ユース ケースとニーズに基づいて、Defender for Endpoint からデータをストリーミングまたはクエリできます。

次のシナリオは、プラットフォームの拡張性の例として機能します。 例に限定されるものではなく、オープン フレームワークを使用して他のシナリオを検出して探索することをお勧めします。

ソリューションを Defender for Endpoint に統合するMicrosoft Defender for Endpoint パートナーになる方法については、[Microsoft Partner Center](https://partner.microsoft.com)を参照してください。

Microsoft Defender XDRでサポートされているプロフェッショナル サービスを見つけるには、[Microsoft Marketplace](https://marketplace.microsoft.com) を参照してください。

### シナリオ 1: 外部アラートの関連付けと自動調査と修復

Defender for Endpoint には、インシデント対応を大規模に推進するための独自の自動調査と修復機能が用意されています。

自動調査と対応機能を、ネットワーク セキュリティ製品や他のエンドポイント セキュリティ製品などの他のソリューションと統合すると、アラートに対処するのに役立ちます。 統合により、ネットワークとデバイスの信号の相関関係を取り巻く複雑さを最小限に抑え、デバイスの調査と脅威の修復アクションを効果的に合理化します。

Defender for Endpoint では、次の形式でこのシナリオのサポートが追加されます。

- 外部アラートを Defender for Endpoint にプッシュし、Defender for Endpoint からの追加のデバイス ベースのアラートと並べて表示できます。 このビューでは、アラートの完全なコンテキストと、実際のプロセスと攻撃の完全なストーリーが提供されます。
- アラートが生成されると、シグナルは、エンタープライズ内のすべての Defender for Endpoint で保護されたエンドポイント間で共有されます。 Defender for Endpoint は、アラートに対処するために、すぐに自動化された応答またはオペレーター支援応答を受け取ります。

### シナリオ 2: セキュリティ オーケストレーションと自動化応答 (SOAR) の統合

オーケストレーション ソリューションは、プレイブックを構築し、Defender for Endpoint API が公開する豊富なデータ モデルとアクションを統合して、デバイス データのクエリ、デバイスの分離のトリガー、ブロック/許可、アラートの解決などの応答を調整するのに役立ちます。

### シナリオ 3: インジケーターの一致

侵害インジケーター (IoCs) マッチングは、すべてのエンドポイント保護ソリューションで不可欠な機能です。 この機能は Defender for Endpoint で使用でき、エンティティの防止、検出、除外に関するインジケーターの一覧を設定できます。 実行するアクションと、アクションを適用する期間を定義できます。

### 関連記事

- [管理と API の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/performance-analyzer-reference"} -->
## Microsoft Defender ウイルス対策のパフォーマンス アナライザーリファレンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/performance-analyzer-reference
- Summary: Microsoft Defender ウイルス対策のパフォーマンス アナライザーリファレンス

### PowerShell リファレンス

次の新しい PowerShell コマンドレットを使用して、Microsoft Defender ウイルス対策のパフォーマンスを調整できます。

- New-MpPerformanceRecording
- Get-MpPerformanceReport

### 前提条件

#### サポートされるオペレーティング システム

Windows バージョン 10 以降。

注:

この機能は、プラットフォーム バージョン `4.18.2108.X` 以降で使用できます。

#### New-MpPerformanceRecording

次のセクションでは、新しい PowerShell コマンドレット `New-MpPerformanceRecording`のリファレンスについて説明します。 このコマンドレットは、Microsoft Defenderウイルス対策スキャンのパフォーマンス記録を収集します。

##### 構文: New-MpPerformanceRecording

```powershell
New-MpPerformanceRecording -RecordTo <String>
```

##### 説明: New-MpPerformanceRecording

`New-MpPerformanceRecording` コマンドレットは、Microsoft Defenderウイルス対策スキャンのパフォーマンス記録を収集します。 これらのパフォーマンス記録には、Microsoft-マルウェア対策エンジンと NT カーネル プロセス イベントが含まれており、 Get-MpPerformanceReport コマンドレットを使用して収集後に分析できます。

この`New-MpPerformanceRecording`コマンドレットは、Microsoft Defender Antivirus のパフォーマンス低下を引き起こす可能性がある問題のあるファイルに関する分析情報を提供します。 このツールは現状のまま提供され、 [除外](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview)に関する提案を提供するためのものではありません。 除外により、エンドポイントの保護レベルが低下する可能性があります。 除外がある場合は、慎重に定義する必要があります。

パフォーマンス アナライザーの詳細については、「[パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/windows-hardware/test/wpt/windows-performance-analyzer) ドキュメント」を参照してください。

重要

このコマンドレットには管理者特権が必要です。

##### 例: New-MpPerformanceRecording

###### 例 1: パフォーマンス記録を収集して保存する

```powershell
New-MpPerformanceRecording -RecordTo .\Defender-scans.etl
```

コマンドは、パフォーマンス記録を収集し、指定されたパス ( `.\Defender-scans.etl`) に保存します。

###### 例 2: リモート PowerShell セッションのパフォーマンス記録を収集する

```powershell
$s = New-PSSession -ComputerName Server02 -Credential Domain01\User01
New-MpPerformanceRecording -RecordTo C:\LocalPathOnServer02\trace.etl -Session $s
```

コマンドは、(パラメーター Session の引数$sで指定された) `Server02`のパフォーマンス記録を収集し、指定されたパス (`C:\LocalPathOnServer02\trace.etl`の`Server02`) に保存します。

##### パラメーター: New-MpPerformanceRecording

###### -RecordTo

Microsoft Defenderマルウェア対策のパフォーマンス記録を保存する場所を指定します。

```yaml
Type: String
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -セッション

Microsoft Defenderウイルス対策のパフォーマンス記録を作成して保存する`PSSession` オブジェクトを指定します。 このコマンドを使用すると、 `RecordTo` パラメーターはリモート コンピューター上のローカル パスを参照します。 Defender プラットフォーム バージョン `4.18.2201.10` 以降で使用できます。

```yaml
Type: PSSession[]
Position: 0
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

#### Get-MpPerformanceReport

次のセクションでは、 `Get-MpPerformanceReport` PowerShell コマンドレットについて説明します。 Microsoft Defenderウイルス対策のパフォーマンス記録に関する分析とレポート。

##### 構文: Get-MpPerformanceReport

```output
    Get-MpPerformanceReport [-Path] <String> [-TopFiles <Int32>] [-TopScansPerFile <Int32>] [-TopProcessesPerFile 
<Int32>] [-TopScansPerProcessPerFile <Int32>] [-TopPaths <Int32>] [-TopPathsDepth <Int32>] [-TopScansPerPath 
<Int32>] [-TopFilesPerPath <Int32>] [-TopScansPerFilePerPath <Int32>] [-TopExtensionsPerPath <Int32>] 
    [-TopScansPerExtensionPerPath <Int32>] [-TopProcessesPerPath <Int32>] [-TopScansPerProcessPerPath <Int32>] 
    [-TopExtensions <Int32>] [-TopScansPerExtension <Int32>] [-TopPathsPerExtension <Int32>] 
    [-TopScansPerPathPerExtension <Int32>] [-TopFilesPerExtension <Int32>] [-TopScansPerFilePerExtension <Int32>] 
    [-TopProcessesPerExtension <Int32>] [-TopScansPerProcessPerExtension <Int32>] [-TopProcesses <Int32>] 
    [-TopScansPerProcess <Int32>] [-TopFilesPerProcess <Int32>] [-TopScansPerFilePerProcess <Int32>] 
    [-TopExtensionsPerProcess <Int32>] [-TopScansPerExtensionPerProcess <Int32>] [-TopPathsPerProcess <Int32>] 
    [-TopScansPerPathPerProcess <Int32>] [-TopScans <Int32>] [-MinDuration <String>] [-MinStartTime <DateTime>] 
    [-MinEndTime <DateTime>] [-MaxStartTime <DateTime>] [-MaxEndTime <DateTime>] [-Overview] [-Raw] 
    [<CommonParameters>]
```

##### 説明: Get-MpPerformanceReport

`Get-MpPerformanceReport` コマンドレットは、以前に収集した Microsoft Defender Antivirus のパフォーマンス記録 (New-MpPerformanceRecording) を分析し、Microsoft Defender Antivirus のスキャンに最も大きな影響を与えるファイル パス、ファイル拡張子、およびプロセスを報告します。

パフォーマンス アナライザーは、Microsoft Defenderウイルス対策のパフォーマンスの低下を引き起こす可能性がある問題のあるファイルに関する分析情報を提供します。 このツールは "現状のまま" で提供され、除外に関する提案を提供するものではありません。 除外により、エンドポイントの保護レベルが低下する可能性があります。 除外がある場合は、慎重に定義する必要があります。

パフォーマンス アナライザーの詳細については、「[パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/windows-hardware/test/wpt/windows-performance-analyzer) ドキュメント」を参照してください。

##### 例: Get-MpPerformanceReport

###### 例 1: 単一クエリ

```powershell
Get-MpPerformanceReport -Path .\Defender-scans.etl -TopScans 20
```

###### 例 2: 複数のクエリ

```powershell
Get-MpPerformanceReport -Path .\Defender-scans.etl -TopFiles 10 -TopExtensions 10 -TopProcesses 10 -TopScans 10
```

###### 例 3: 入れ子になったクエリ

```powershell
Get-MpPerformanceReport -Path .\Defender-scans.etl -TopProcesses 10 -TopExtensionsPerProcess 3 -TopScansPerExtensionPerProcess 3
```

###### 例 4: -MinDuration パラメーターの使用

```powershell
Get-MpPerformanceReport -Path .\Defender-scans.etl -TopScans 100 -MinDuration 100ms
```

###### 例 5: -Raw パラメーターの使用

```powershell
Get-MpPerformanceReport -Path .\Defender-scans.etl -TopFiles 10 -TopExtensions 10 -TopProcesses 10 -TopScans 10 -Raw | ConvertTo-Json
```

コマンドで `-Raw` を使用すると、出力をマシンが読み取り可能で、JSON などのシリアル化形式にすぐに変換できる必要があることを指定します。

##### パラメーター: Get-MpPerformanceReport

###### -TopPaths

上位パス レポートを要求し、出力する上位パスの数を期間で並べ替えて指定します。 パスとディレクトリに基づいてスキャンを集計します。 ユーザーは、各レベルに表示するディレクトリの数と選択範囲の深さを指定できます。

```yaml
- Type: Int32
- Position: Named
- Default value: None
- Accept pipeline input: False
- Accept wildcard characters: False
```

###### -TopPathsDepth

集計されたパスの結果をグループ化して表示するために使用される再帰的な深さを指定します。 たとえば、 `C:\` は深さ 1 に対応し、 `C:\Users\Foo` は深さ 3 に対応します。

このフラグは、他のすべてのトップ パス オプションと共に使用できます。 存在しない場合、既定値は 3 と見なされます。 値を 0 にすることはできません。

```yaml
- Type: Int32
- Position: Named
- Default value: 3
- Accept pipeline input: False
- Accept wildcard characters: False
```

| フラグ | 定義 |
| --- | --- |
| `-TopScansPerPath` | 各上位パスに対して指定する上位スキャンの数を指定します。 |
| `-TopFilesPerPath` | 各トップ パスに指定する上位ファイルの数を指定します。 |
| `-TopScansPerFilePerPath` | 上位パスごとに上位ファイルごとに出力する上位スキャンの数を、"期間" で並べ替えて指定します。 |
| `-TopExtensionsPerPath` | 上位パスごとに出力する上位拡張機能の数を指定します |
| `-TopScansPerExtensionPerPath` | 各トップ パスの上位拡張機能ごとに出力する上位スキャンの数を指定します |
| `-TopProcessesPerPath` | 上位パスごとに出力する上位プロセスの数を指定します |
| `-TopScansPerProcessPerPath` | 上位パスごとに上位プロセスごとに出力する上位スキャンの数を指定します |
| `-TopPathsPerExtension` | 上位の拡張機能ごとに出力する上位パスの数を指定します |
| `-TopScansPerPathPerExtension` | 上位の拡張子ごとに上位パスごとに出力する上位スキャンの数を指定します |
| `-TopPathsPerProcess` | 上位プロセスごとに出力する上位パスの数を指定します |
| `-TopScansPerPathPerProcess` | 各上位プロセスの上位パスごとに出力する上位スキャンの数を指定します |

###### -MinDuration

レポートに含まれるファイル、拡張機能、プロセスのスキャンまたはスキャンの合計期間の最小期間を指定します。は、 `0.1234567sec`、 `0.1234ms`、 `0.1us`、または有効な TimeSpan などの値を受け取ります。

```yaml
Type: String
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -パス

1 つ以上の場所へのパスを指定します。

```yaml
Type: String
Position: 0
Default value: None
Accept pipeline input: True
Accept wildcard characters: False
```

###### -Raw

パフォーマンス記録の出力をマシンで読み取り可能で、JSON などのシリアル化形式にすぐに変換できるようにする必要があることを指定します (たとえば、Convert-to-JSON コマンドを使用)。 この構成は、他のデータ処理システムとのバッチ処理に関心があるユーザーに推奨されます。

```yaml
Type: <SwitchParameter>
Position: Named
Default value: False
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopExtensions

出力する上位の拡張機能の数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopExtensionsPerProcess

各上位プロセスに出力する上位の拡張機能の数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopFiles

上位ファイル レポートを要求し、出力する上位ファイルの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopFilesPerExtension

上位の拡張子ごとに出力する上位ファイルの数を、期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopFilesPerProcess

各上位プロセスに出力する上位ファイルの数を、期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopProcesses

上位プロセス レポートを要求し、出力する上位プロセスの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopProcessesPerExtension

上位の拡張機能ごとに出力する上位プロセスの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopProcessesPerFile

上位ファイルごとに出力する上位プロセスの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScans

上位スキャン レポートを要求し、出力する上位スキャンの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerExtension

上位の拡張機能ごとに出力する上位スキャンの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerExtensionPerProcess

各上位プロセスの上位拡張機能ごとに出力する上位スキャンの数を、期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerFile

各上位ファイルに対して出力する上位スキャンの数を、期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerFilePerExtension

上位の拡張子ごとに上位ファイルごとに出力する上位スキャンの数を、期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerFilePerProcess

継続時間順に並べ替えられた、各上位プロセスの各上位ファイルについて出力する上位スキャン数を指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerProcess

上位プロセス レポートの上位プロセスごとに出力する上位スキャンの数を期間で並べ替えて指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerProcessPerExtension

期間で並べ替えた、各上位拡張機能の各上位プロセスについて、出力する上位スキャンの数を指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```

###### -TopScansPerProcessPerFile

期間で並べ替えた、各上位ファイルの各上位プロセスについて、出力する上位スキャンの数を指定します。

```yaml
Type: Int32
Position: Named
Default value: None
Accept pipeline input: False
Accept wildcard characters: False
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/preferences-setup"} -->
## Defender for Endpoint の一般的な設定を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/preferences-setup
- Summary: [設定] ページを使用して、一般的な設定、アクセス許可、API、ルールを構成します。

[ **システム &gt; 設定] &gt; [エンドポイント** ] メニューを使用して、一般的な設定、高度な機能を変更し、プレビュー エクスペリエンス、電子メール通知、およびカスタム脅威インテリジェンス機能を有効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/prepare-deployment"} -->
## ロールとアクセス許可を割り当てる - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/prepare-deployment
- Summary: Microsoft Defender for Endpointをデプロイするアクセス許可を構成する

Defender for Endpoint を展開する次の手順は、Defender for Endpoint 展開のロールとアクセス許可を割り当てることです。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### 役割ベースのアクセス制御

Microsoft では、最小限の特権の概念を使用することをお勧めします。 Defender for Endpoint は、Microsoft Entra ID内の組み込みロールを適用します。 [使用可能なさまざまなロールを確認](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference) し、このアプリケーションの各ペルソナのニーズを解決するための適切なロールを選択します。 デプロイが完了した後、一部のロールを一時的に適用して削除する必要がある場合があります。

Microsoft では[、Privileged Identity Management](https://learn.microsoft.com/ja-jp/azure/active-directory/active-directory-privileged-identity-management-configure)を使用してロールを管理し、ディレクトリアクセス許可を持つユーザーに対してより多くの監査、制御、アクセス レビューを提供することをお勧めします。

Defender for Endpoint では、アクセス許可を管理する 2 つの方法がサポートされています。

- **基本的なアクセス許可の管理**: アクセス許可をフル アクセスまたは読み取り専用に設定します。 Microsoft Entra IDのセキュリティ管理者などのロールを持つユーザーは、フル アクセス権を持ちます。 セキュリティ閲覧者ロールには読み取り専用アクセス権があり、マシン/デバイス インベントリの表示アクセス権は付与されません。
- **ロールベースのアクセス制御 (RBAC)**: ロールを定義し、Microsoft Entraユーザー グループをロールに割り当て、ユーザー グループにデバイス グループへのアクセス権を付与することで、きめ細かいアクセス許可を設定します。 詳細はこちら。 [「ロールベースのアクセス制御を使用してポータル アクセスを管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)する」を参照してください。

Microsoft では、ビジネス上の正当な理由を持つユーザーのみが Defender for Endpoint にアクセスできるように RBAC を適用することをお勧めします。

アクセス許可のガイドラインの詳細については、ロールの[作成とMicrosoft Entra グループへのロールの割り当てに関する](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles#create-roles-and-assign-the-role-to-an-azure-active-directory-group)ページを参照してください。

重要

2025 年 2 月 16 日から、新しいMicrosoft Defender for Endpointのお客様は統合 Role-Based Access Control (URBAC) にのみアクセスできます。 既存のお客様は、現在のロールとアクセス許可を保持します。 詳細については、「URBAC [Unified Role-Based Access Control (URBAC) for Microsoft Defender for Endpoint」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

次の表の例は、環境に必要な RBAC 構造を決定するのに役立つ、環境内のサイバー防御オペレーション センターの構造を特定するのに役立ちます。

| 階層 | 説明 | 必要なアクセス許可 |
| --- | --- | --- |
| 階層 1 | **ローカル セキュリティ運用チーム / IT チーム** このチームは通常、位置情報に含まれるアラートをトリアージして調査し、アクティブな修復が必要な場合は階層 2 にエスカレートします。 | データを表示 |
| 階層 2 | **地域のセキュリティ運用チーム** このチームは、リージョンのすべてのデバイスを確認し、修復アクションを実行できます。 | データを表示  アラートの調査  アクティブ修復アクション |
| 階層 3 | **グローバル セキュリティ運用チーム** このチームはセキュリティの専門家で構成され、ポータルからすべてのアクションを表示および実行する権限を持ちます。 | データを表示  アラートの調査  アクティブ修復アクション  ポータル システム設定を管理する  セキュリティ設定の管理 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/prevent-end-user-interaction-microsoft-defender-antivirus"} -->
## Microsoft Defenderウイルス対策インターフェイスを非表示にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/prevent-end-user-interaction-microsoft-defender-antivirus
- Summary: グループ ポリシーを使用して、Windows セキュリティ アプリの Microsoft Defender ウイルス対策インターフェイスを非表示にし、ユーザーがスキャンを一時停止できないようにします。

グループ ポリシーを使用して、エンドポイント上のユーザーに Microsoft Defender ウイルス対策インターフェイスが表示されないようにすることができます。 スキャンを一時停止しないようにすることもできます。

### 前提条件

#### サポートされるオペレーティング システム

この機能は、次のオペレーティング システムでサポートされています。

- Windows

### Microsoft Defenderウイルス対策インターフェイスを非表示にする

Windows 10バージョン 1703 では、インターフェイスを非表示にすると、ウイルス対策通知Microsoft Defender非表示になり、ウイルス & 脅威保護タイルがWindows セキュリティ アプリに表示されなくなります。

設定が **[有効]** に設定されている場合:

[Image: シールド アイコンとウイルスと脅威の保護セクションのないWindows セキュリティ]

設定が **[無効] または [** 未構成] に設定されている場合:

[Image: シールド アイコンと脅威保護セクションを含むWindows セキュリティ]

注:

インターフェイスを非表示にすると、Microsoft Defenderウイルス対策通知がエンドポイントに表示されなくなります。 Microsoft Defender for Endpoint通知は引き続き表示されます。 [エンドポイントに表示される通知を個別に構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus)することもできます

以前のバージョンのWindows 10では、[**ヘッドレス UI モードを有効にする]** 設定では、Windows Defenderクライアント インターフェイスが非表示になります。 ユーザーが Windows Defender クライアント インターフェイスを開こうとすると、"システム管理者がこのアプリへのアクセスを制限しています" という警告が表示されます。

[Image: 1703 より前のバージョンのWindows 10でヘッドレス モードが有効になっている場合の警告メッセージ]

### グループ ポリシーを使用して、Microsoft Defender ウイルス対策インターフェイスをユーザーから非表示にする

グループ ポリシーを使用して Microsoft Defender ウイルス対策インターフェイスを非表示にするには、次の手順を実行します。

1. グループ ポリシー管理マシンで、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開き、構成するグループ ポリシー オブジェクトを右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**を使用して**、[コンピューターの構成]** に移動します。
3. [ **管理用テンプレート] を選択します**。
4. **ウイルス対策&gt;クライアント インターフェイス&gt; Microsoft Defender Windows コンポーネント**にツリーを展開します。
5. [ **ヘッドレス UI モードを有効にする]** 設定をダブルクリックし、オプションを **[有効]** に設定します。 [**OK**] を選択します。

PC 上の保護をユーザーが変更できないようにする他の Microsoft Defender Antivirus のポリシー設定については、[ユーザーがポリシー設定をローカルで変更できないようにする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-local-policy-overrides-microsoft-defender-antivirus) を参照してください。

### ユーザーがスキャンを一時停止できないようにする

ユーザーがスキャンを一時停止できないようにすることができます。これは、スケジュールされたスキャンやオンデマンドスキャンがユーザーによって中断されないようにするのに役立ちます。

注:

Windows 10では**、[ユーザーによるスキャンの一時停止を許可**する] 設定はサポートされていません。

#### グループ ポリシーを使用して、ユーザーがスキャンを一時停止できないようにする

ユーザーがグループ ポリシーを使用してスキャンを一時停止できないようにするには、次の手順を実行します。

1. グループ ポリシー管理マシンで、[グループ ポリシー管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開き、構成するグループ ポリシー オブジェクトを右クリックし、[編集] を選択**します**。
2. **グループ ポリシー管理エディター**を使用して**、[コンピューターの構成]** に移動します。
3. [ **管理用テンプレート] を選択します**。
4. ツリーで **Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**スキャン** まで展開します。
5. [ **ユーザーによるスキャンの一時停止を許可する** ] 設定をダブルクリックし、オプションを **[無効]** に設定します。 [**OK**] を選択します。

### PowerShell を使用して UI ロックダウン モードを構成する

`UILockdown` パラメーターは、UI ロックダウン モードを無効にするかどうかを示します。 `$True`の値を指定すると、ウイルス対策Microsoft Defender UI ロックダウン モードが無効になります。 `$False`の値を指定した場合、または値を指定しない場合は、UI ロックダウン モードが有効になります。

```powershell
PS C:\>Set-MpPreference -UILockdown $true
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/production-deployment"} -->
## Microsoft Defender for Endpointのデプロイを準備する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/production-deployment
- Summary: Microsoft Defender for Endpointのデプロイを設定する方法について説明します。

Microsoft Defender for Endpointをデプロイする最初の手順は、Defender for Endpoint 環境を設定することです。

このMicrosoft Defender for Endpointデプロイ ガイドでは、次の手順について説明します。

- ライセンスの検証
- テナント構成
- ネットワーク構成

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

この Defender for Endpoint デプロイ ガイドでは、Microsoft Configuration Managerを使用するデプロイについてのみ説明します。 Defender for Endpoint では、他のオンボード ツールの使用がサポートされていますが、このデプロイ ガイドでは、これらのオンボード ツールのシナリオについては説明しません。 詳細については、「 [Defender for Endpoint のアーキテクチャとデプロイ方法を識別する](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)」を参照してください。

ヒント

この記事のコンパニオンとして、「[Microsoft Defender for Endpoint セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268087)」を参照してベスト プラクティスを確認し、攻撃面の減少や次世代保護などの重要なツールについて学習します。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268088)」にアクセスできます。

### ライセンスの状態を確認する

ライセンスの状態と、ライセンスが適切にプロビジョニングされたかどうかを確認するには、Microsoft 365 管理センターまたは**Microsoft Azure portal**を使用します。

- [Microsoft 365 管理センター](https://admin.microsoft.com/Adminportal/)で、ナビゲーション ウィンドウで [**課金**] を展開し、[**製品**] を選択します。
- [Microsoft Azure ポータル](https://portal.azure.com/#home) の **Microsoft Entra ID の管理** で、**[表示]** を選択します。 次に、[ **管理**] で [ライセンス] を選択 **します**。

### クラウド ソリューション プロバイダーセットアップを検証する

顧客テナントを管理しているクラウド サービス プロバイダー (CSP) パートナーの場合は、プロビジョニングされているライセンスを確認し、Microsoft 365 管理センターを使用してその状態を確認できます。

1. **パートナー ポータル**で、[サービスの**管理**&gt;**Office 365**] を選択します。
2. **[パートナー ポータル**] リンクを選択すると、**代わりに管理オプションが**開き、顧客管理センターにアクセスできるようになります。

    [Image: Office 365管理ポータル]

### テナント設定を構成する

テナントで Defender for Endpoint をプロビジョニングするには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. ナビゲーション ウィンドウで、次のいずれかの項目を選択します。

    - [ **資産] で**、[ **デバイス**] を選択します。
    - [ **エンドポイント**] で、 **ダッシュボード** や **エンドポイント セキュリティ ポリシー**などの項目を選択します。

### データ センターの場所の要件を確認する

Microsoft Defender for Endpointは、Microsoft Defender XDR[で使用されるのと同じ場所](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)にデータを格納および処理します。 Microsoft Defender XDRがまだオンになっていない場合は、Defender for Endpoint へのオンボードもDefender XDRオンになり、アクティブな Microsoft 365 セキュリティ サービスの場所に基づいて新しいデータ センターの場所が自動的に選択されます。 選択したデータ センターの場所がMicrosoft Defender ポータルに表示されます。

### デプロイ用にネットワーク アクセスを構成する

デバイスが Defender for Endpoint クラウド サービスに接続できることを確認します。 プロキシの使用をお勧めします。 ネットワークを構成するには、次の記事を参照してください。

1. [Defender for Endpoint サービスとの接続を確保するようにネットワーク環境を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)します。
2. [プロキシを使用して Defender for Endpoint サービスに接続するようにデバイスを構成します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)。
3. [Microsoft Defender for Endpointサービス URL へのクライアント接続を確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)。

送信 URL ベースのフィルター処理を制限する環境では、特定の IP アドレスへのトラフィックを許可できます。 すべてのサービスが特定の IP アドレスを介してアクセスできるわけではないので、環境内でこの潜在的な問題に対処する方法を評価する必要があります。 たとえば、更新プログラムを中央の場所にダウンロードしてから配布する必要がある場合があります。 詳細については、「 [静的 IP 範囲を使用して接続を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity#option-2-configure-connectivity-using-static-ip-ranges)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/rbac"} -->
## ロールベースのアクセス制御を使用して、Microsoft Defender ポータルへのきめ細かなアクセス権を付与する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/rbac
- Summary: セキュリティ操作内にロールとグループを作成して、ポータルへのアクセスを許可します。

重要

2025 年 2 月 16 日から、新しいMicrosoft Defender for Endpointのお客様は統合 Role-Based Access Control (URBAC) にのみアクセスできます。 既存のお客様は、現在のロールとアクセス許可を保持します。 詳細については、「URBAC [Unified Role-Based Access Control (URBAC) for Microsoft Defender for Endpoint」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

ロールベースのアクセス制御 (RBAC) を使用すると、セキュリティ運用チーム内にロールとグループを作成して、Microsoft Defender ポータルへの適切なアクセス権を付与できます。 作成したロールとグループに基づいて、Microsoft Defender ポータルにアクセスできるユーザーが表示および実行できる内容をきめ細かく制御できます。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

大規模な geo 分散セキュリティ運用チームは、通常、セキュリティ ポータルへのアクセスを割り当てて承認するために、階層ベースのモデルを採用します。 一般的なレベルには、次の 3 つのレベルがあります。

| 階層 | 説明 |
| --- | --- |
| 階層 1 | **ローカル セキュリティ運用チーム / IT チーム** このチームは通常、位置情報に含まれるアラートをトリアージして調査し、アクティブな修復が必要な場合は階層 2 にエスカレートします。 |
| 階層 2 | **地域のセキュリティ運用チーム**このチームは、リージョンのすべてのデバイスを確認し、修復アクションを実行できます。 |
| 階層 3 | **グローバル セキュリティ運用チーム**このチームはセキュリティの専門家で構成され、Microsoft Defender ポータルからすべてのアクションを表示して実行する権限を与えられます。 |

注:

階層 0 の資産については、セキュリティ管理者が[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/azure/active-directory/privileged-identity-management/pim-configure)とMicrosoft Defenderをより細かく制御するためのPrivileged Identity Managementを参照してください。

Defender for Endpoint RBAC は、選択した階層またはロールベースのモデルをサポートするように設計されており、表示できるロール、アクセスできるデバイス、実行できるアクションをきめ細かく制御できます。 RBAC フレームワークは、次のコントロールを中心としています。

- **特定のアクションを実行できるユーザーを制御する**
    - カスタム ロールを作成し、アクセスできる Defender for Endpoint 機能を細分性で制御します。
- **特定のデバイス グループまたはグループに関する情報を表示できるユーザーを制御する**
    - 名前、タグ、ドメインなどの特定の条件で[デバイス グループを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)し、特定のMicrosoft Entraユーザー グループを使用してそれらにロール アクセス権を付与します。

        注:

        デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

ロールベースのアクセスを実装するには、管理者ロールを定義し、対応するアクセス許可を割り当て、ロールに割り当てられたユーザー グループMicrosoft Entra割り当てる必要があります。

### 開始する前に

RBAC を使用する前に、エンドポイントのアクセス許可にDefenderを付与できるMicrosoft Entraロールと、RBAC を有効にした場合の結果を理解しておくことが重要です。

警告

RBAC を有効にする前に、Microsoft Entra IDで割り当てられたセキュリティ管理者などの適切なロールを持っていることと、Microsoft Defender ポータルからロックアウトされるリスクを軽減するMicrosoft Entra グループを用意することが重要です。

Microsoft Defender ポータルに初めてサインインすると、フル アクセスまたは読み取り専用アクセス権が付与されます。 フル アクセス権は、Microsoft Entra IDのセキュリティ管理者ロールを持つユーザーに付与されます。 読み取り専用アクセス権は、Microsoft Entra IDのセキュリティ閲覧者ロールを持つユーザーに付与されます。

Defender for Endpoint グローバル管理者ロールを持つユーザーは、デバイス グループの関連付けとMicrosoft Entraユーザー グループの割り当てに関係なく、すべてのデバイスに無制限にアクセスできます。

警告

最初は、Microsoft Entraグローバル管理者またはセキュリティ管理者権限を持つユーザーのみが、Microsoft Defender ポータルでロールを作成して割り当てることができます。そのため、Microsoft Entra IDで適切なグループを準備することが重要です。

**ロールベースのアクセス制御を有効にすると、読み取り専用アクセス許可を持つユーザー (たとえば、Microsoft Entraセキュリティ閲覧者ロールに割り当てられているユーザー) は、ロールに割り当てられるまでアクセスが失われます。**

管理者権限を持つユーザーには、完全なアクセス許可を持つ既定の組み込み Defender for Endpoint グローバル管理者ロールが自動的に割り当てられます。 RBAC の使用を有効にすると、Microsoft Entra のグローバル管理者またはセキュリティ管理者ではない追加のユーザーを、Defender for Endpoint のグローバル管理者ロールに割り当てることができます。

RBAC の使用をオプトインした後は、ポータルに初めてログインしたときと同様に、初期ロールに戻すことはできません。
<!-- /MSL-PAGE -->
